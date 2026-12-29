/** Транзити: коли планети неба стають в аспект до точок карти народження. */
import { DAY_MS, addDays } from '../../lib/dates.ts';
import type { AspectKey } from '../../lib/texts.ts';
import { angleDiff } from '../../lib/zodiac.ts';
import { position } from '../ephemeris.ts';
import { PREDICTIVE, PREDICTIVE_ORB, aspectsBetween } from '../natal/aspects.ts';
import type { ChartKey } from '../natal/chart.ts';
import { CORE, type CorePoint, type NatalView, type Nature, natureOf } from '../reading/facts.ts';

export const TRANSITING = ['mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'] as const;
export type Transiting = (typeof TRANSITING)[number];
/** Скільки днів до й після вибраної дати переглядаємо. */
const BACK = 400;
export const AHEAD = 365;
/** Аспект точний, якщо найменше відхилення не більше цього; інакше планета лише підходила близько. */
const EXACT_ORB = 0.1;
/** Найменше відхилення впритул до межі перегляду — ще не наближення: справжнє буде за межею. */
const EDGE = 2 * DAY_MS;

/** Порядок для двох одночасних аспектів тієї самої пари точок. */
const ASPECTS = PREDICTIVE.toSorted(([a], [b]) => (a < b ? -1 : 1));

/** Найбільше зближення; через ретроградність їх буває кілька. Дні — за всесвітнім часом. */
export interface Pass { day: string; orb: number; exact: boolean }
export interface Period {
  planet: Transiting;
  point: CorePoint;
  aspect: AspectKey;
  nature: Nature;
  /** Перший і останній дні в межах 3°; порожньо, якщо це поза проміжком перегляду. */
  start: string | null;
  end: string | null;
  passes: Pass[];
  /** Мить першого зближення, навіть якщо воно впритул до межі перегляду. */
  peak: number;
}

/** Без часу народження знак Місяця й кути ненадійні: транзитів до них немає. */
export const targets = ({ cusps }: NatalView): readonly CorePoint[] =>
  cusps ? CORE : CORE.filter((p) => p !== 'moon' && p !== 'ascendant' && p !== 'medium_coeli');

const isoDay = (utc: number) => new Date(utc).toISOString().slice(0, 10);
const midnight = (date: string) => Date.parse(`${date}T00:00:00Z`);
const skies = new Map<string, Record<Transiting, Float64Array>>();
/** Довготи опівночі за всесвітнім часом: однакові для всіх карт, тож останні дати тримаємо напоготові. */
function sky(date: string): Record<Transiting, Float64Array> {
  let found = skies.get(date);
  if (!found) {
    const from = midnight(date) - BACK * DAY_MS;
    const days = (planet: Transiting) => Float64Array.from({ length: BACK + AHEAD + 2 }, (_, i) => position(planet, from + i * DAY_MS).longitude);
    found = Object.fromEntries(TRANSITING.map((planet) => [planet, days(planet)])) as Record<Transiting, Float64Array>;
    if (skies.size >= 8) skies.delete(skies.keys().next().value!);
    skies.set(date, found);
  }
  return found;
}

/** Мить найменшого відхилення між a і b: щоразу відкидаємо гіршу третину. */
export function closest(orb: (utc: number) => number, a: number, b: number): { utc: number; orb: number } {
  while (b - a > 20_000) {
    const third = (b - a) / 3;
    if (orb(a + third) < orb(b - third)) b -= third;
    else a += third;
  }
  const utc = (a + b) / 2;
  return { utc, orb: orb(utc) };
}

/** Періоди транзитів від 400 днів до дати до року після неї. */
export function transitPeriods(view: NatalView, date: string): Period[] {
  const longitudes = sky(date);
  const first = midnight(date) - BACK * DAY_MS;
  const at = (i: number) => first + i * DAY_MS;
  const end = BACK + AHEAD + 1;
  const periods: Period[] = [];
  for (const planet of TRANSITING) {
    const days = longitudes[planet];
    for (const point of targets(view)) {
      const natal = view.points[point]!.longitude;
      for (const [aspect, angle] of ASPECTS) {
        const from = (longitude: number) => Math.abs(Math.abs(angleDiff(longitude, natal)) - angle);
        const orbs = Array.from(days, from);
        for (let i = 0; i <= end; i++) {
          if (orbs[i]! > PREDICTIVE_ORB) continue;
          const start = i;
          while (i < end && orbs[i + 1]! <= PREDICTIVE_ORB) i++;
          const period: Period = { planet, point, aspect, nature: natureOf(aspect), start: start ? isoDay(at(start)) : null, end: i < end ? isoDay(at(i)) : null, passes: [], peak: 0 };
          for (let k = start; k <= i; k++) {
            if ((k > start && orbs[k - 1]! <= orbs[k]!) || (k < i && orbs[k + 1]! < orbs[k]!)) continue;
            const found = closest((utc) => from(position(planet, utc).longitude), at(Math.max(0, k - 1)), at(Math.min(end, k + 1)));
            const pass = found.orb < orbs[k]! ? found : { utc: at(k), orb: orbs[k]! };
            period.peak ||= pass.utc;
            const exact = pass.orb <= EXACT_ORB;
            const cut = (period.end === null && at(end) - pass.utc <= EDGE) || (period.start === null && pass.utc - first <= EDGE);
            if (exact || !cut) period.passes.push({ day: isoDay(pass.utc), orb: pass.orb, exact });
          }
          periods.push(period);
        }
      }
    }
  }
  return periods;
}

export interface TransitNow { planet: Transiting; point: CorePoint; aspect: AspectKey; nature: Nature; orb: number; movement: 'applying' | 'separating' | 'static' }
/** Аспекти планет неба до карти в мить utc: спершу найповільніші планети. */
export function transitsAt(view: NatalView, utc: number): TransitNow[] {
  const points = Object.fromEntries(TRANSITING.map((key) => [key, { key, ...position(key, utc) }]));
  return aspectsBetween({ points }, view, { firstKeys: TRANSITING, secondKeys: targets(view) as readonly ChartKey[], secondFixed: true, orbs: PREDICTIVE })
    .map(({ a, b, aspect, orb, movement }) => ({ planet: a as Transiting, point: b as CorePoint, aspect, nature: natureOf(aspect), orb, movement }))
    .sort((x, y) => TRANSITING.indexOf(y.planet) - TRANSITING.indexOf(x.planet) || x.orb - y.orb);
}

export const isActive = ({ start, end }: Period, day: string) => (!start || start <= day) && (!end || end >= day);
/** Періоди, що діють у найближчі 12 місяців, за часом початку. */
export const periodsAhead = (periods: Period[], day: string) => periods
  .filter(({ start, end }) => (!end || end >= day) && (!start || start <= addDays(day, AHEAD)))
  .sort((a, b) => ((a.start ?? '') < (b.start ?? '') ? -1 : (a.start ?? '') > (b.start ?? '') ? 1 : a.peak - b.peak));
