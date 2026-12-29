/** Транзити: коли планети неба стають в аспект до точок карти народження. */
import { DAY_MS, addDays, isoDate } from '../../lib/dates.ts';
import type { AspectKey } from '../../lib/texts.ts';
import { angleDiff } from '../../lib/zodiac.ts';
import { position } from '../ephemeris.ts';
import { PREDICTIVE, PREDICTIVE_ORB, aspectsBetween } from '../natal/aspects.ts';
import type { ChartKey } from '../natal/chart.ts';
import { localDay } from '../natal/timezones.ts';
import { CORE, type CorePoint, type NatalView, type Nature, natureOf } from '../reading/facts.ts';
import { approaches } from '../search.ts';

export const TRANSITING = ['mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'] as const;
export type Transiting = (typeof TRANSITING)[number];
/** Скільки днів до й після вибраної дати переглядаємо. */
export const BACK = 400;
export const AHEAD = 365;
/** Аспект точний, якщо найменше відхилення не більше цього; інакше планета лише підходила близько. */
export const EXACT_ORB = 0.1;
/** Найменше відхилення впритул до межі перегляду — ще не наближення: справжнє буде за межею. */
const EDGE = 2 * DAY_MS;

/** Порядок для двох одночасних аспектів тієї самої пари точок. */
const ASPECTS = PREDICTIVE.toSorted(([a], [b]) => (a < b ? -1 : 1));

/** Найбільше зближення; через ретроградність їх буває кілька. День — за поясом відвідувача. */
export interface Pass { day: string; orb: number; exact: boolean }
export interface Period {
  planet: Transiting;
  point: CorePoint;
  aspect: AspectKey;
  nature: Nature;
  /** Перший і останній дні в межах 3° (за всесвітнім часом); порожньо, якщо це поза проміжком перегляду. */
  start: string | null;
  end: string | null;
  passes: Pass[];
  /** Мить першого зближення, навіть якщо воно впритул до межі перегляду. */
  peak: number;
}

/** Без часу народження знак Місяця й кути ненадійні: транзитів до них немає. */
export const targets = ({ cusps }: NatalView): readonly CorePoint[] =>
  cusps ? CORE : CORE.filter((p) => p !== 'moon' && p !== 'ascendant' && p !== 'medium_coeli');

const midnight = (date: string) => Date.parse(`${date}T00:00:00Z`);
const skies = new Map<string, Record<Transiting, Float64Array>>();
/** Довготи опівночі за всесвітнім часом: однакові для всіх карт, тож останні проміжки тримаємо напоготові. */
function sky(first: number, count: number): Record<Transiting, Float64Array> {
  const key = `${first} ${count}`;
  let found = skies.get(key);
  if (!found) {
    const days = (planet: Transiting) => Float64Array.from({ length: count }, (_, i) => position(planet, first + i * DAY_MS).longitude);
    found = Object.fromEntries(TRANSITING.map((planet) => [planet, days(planet)])) as Record<Transiting, Float64Array>;
    if (skies.size >= 8) skies.delete(skies.keys().next().value!);
    skies.set(key, found);
  }
  return found;
}

/** Періоди транзитів від дня from до дня to. */
export function transitPeriods(view: NatalView, from: string, to: string, zone = 'UTC'): Period[] {
  const first = midnight(from);
  const end = (midnight(to) - first) / DAY_MS;
  const longitudes = sky(first, end + 1);
  const at = (i: number) => first + i * DAY_MS;
  const periods: Period[] = [];
  for (const planet of TRANSITING) {
    const days = longitudes[planet];
    for (const point of targets(view)) {
      const natal = view.points[point]!.longitude;
      for (const [aspect, angle] of ASPECTS) {
        const orbOf = (longitude: number) => Math.abs(Math.abs(angleDiff(longitude, natal)) - angle);
        const orbs = Array.from(days, orbOf);
        for (let i = 0; i <= end; i++) {
          if (orbs[i]! > PREDICTIVE_ORB) continue;
          const start = i;
          while (i < end && orbs[i + 1]! <= PREDICTIVE_ORB) i++;
          const period: Period = { planet, point, aspect, nature: natureOf(aspect), start: start ? isoDate(at(start)) : null, end: i < end ? isoDate(at(i)) : null, passes: [], peak: 0 };
          for (const { utc, orb } of approaches((t) => orbOf(position(planet, t).longitude), orbs, at, start, i)) {
            period.peak ||= utc;
            const exact = orb <= EXACT_ORB;
            const cut = (period.end === null && at(end) - utc <= EDGE) || (period.start === null && utc - first <= EDGE);
            if (exact || !cut) period.passes.push({ day: localDay(zone, utc), orb, exact });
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
