/** Вторинні прогресії: небо через стільки днів після народження, скільки минуло років життя. */
import { DAY_MS } from '../../lib/dates.ts';
import { SIGNS, type Sign } from '../../lib/texts.ts';
import { angleDiff, norm360 } from '../../lib/zodiac.ts';
import { position } from '../ephemeris.ts';
import { crossings } from '../events.ts';
import { type Chart, type Planet, TEN } from '../natal/chart.ts';
import { houseAt, nextHouse } from '../reading/facts.ts';
import { root } from '../search.ts';

/** Скільки діб життя відповідають одній добі неба: тропічний рік. */
const DAYS_IN_YEAR = 365.24219;
const LIFE_YEARS = 100;
/** Скільки років уперед називаємо зміни прогресивного Місяця. */
const MOON_AHEAD = 6;
/** Скільки градусів за добу в середньому проходить Місяць і кут від Сонця до нього. */
const MOON_SPEED = 13.18;
const PHASE_SPEED = 12.19;

export type Mover = Exclude<Planet, 'moon'>;
export const MOVERS = TEN.filter((planet): planet is Mover => planet !== 'moon');

/** Від якої миті життя й до якої щось триває; since: null — від народження, until: null — довше за шість років. */
export interface Stay { since: number | null; until: number | null }
export interface SignChange { planet: Mover; when: number; from: Sign; to: Sign; back: boolean }

/** Полудень обраного дня за всесвітнім часом. */
export const lifeMoment = (date: string) => Date.parse(`${date}T12:00:00Z`);
/** Мить неба, що відповідає миті життя, — «день за рік». */
export const skyMoment = (birth: number, life: number) => birth + (life - birth) / DAYS_IN_YEAR;

const moon = (utc: number) => position('moon', utc).longitude;
const elongation = (utc: number) => norm360(moon(utc) - position('sun', utc).longitude);

export function progressions({ utc: birth, cusps }: Pick<Chart, 'utc' | 'cusps'>, date: string) {
  const now = lifeMoment(date);
  const sky = skyMoment(birth, now);
  const life = (utc: number) => birth + (utc - birth) * DAYS_IN_YEAR;
  const horizon = now + Math.trunc(365.25 * MOON_AHEAD) * DAY_MS;

  /** Коли величина, що лише зростає, пройшла кут востаннє (back) або пройде його вперше; значення — у часі життя. */
  function passing(f: (utc: number) => number, speed: number, angle: number, back: boolean): number | null {
    const left = norm360(angle - f(sky));
    const near = sky + ((back ? left - 360 : left) / speed) * DAY_MS;
    const when = life(root((t) => angleDiff(f(t), angle), near - 2 * DAY_MS, near + 2 * DAY_MS));
    return when < birth || when > horizon ? null : when;
  }
  const stay = (f: (utc: number) => number, speed: number, from: number, to: number): Stay => ({ since: passing(f, speed, from, true), until: passing(f, speed, to, false) });

  const longitude = moon(sky);
  const angle = elongation(sky);
  const [sign, phase] = [Math.floor(longitude / 30), Math.floor(angle / 45)];
  const house = houseAt({ cusps }, longitude)!;
  const next = nextHouse(house);

  const changes = MOVERS.flatMap((planet) => crossings(planet, birth, birth + LIFE_YEARS * DAY_MS).map((x): SignChange => ({
    planet, when: life(x.utc), from: SIGNS[x.from]!, to: SIGNS[x.sign]!, back: (x.sign + 1) % 12 === x.from,
  }))).sort((a, b) => a.when - b.when);
  return {
    birth, now, sky, longitude: { ...Object.fromEntries(MOVERS.map((p) => [p, position(p, sky).longitude])) as Record<Mover, number>, moon: longitude },
    sign: { is: SIGNS[sign]!, next: SIGNS[(sign + 1) % 12]!, ...stay(moon, MOON_SPEED, sign * 30, (sign + 1) * 30) },
    house: { is: house, next, ...stay(moon, MOON_SPEED, cusps[house - 1]!.longitude, cusps[next - 1]!.longitude) },
    phase: { is: phase, next: (phase + 1) % 8, angle, ...stay(elongation, PHASE_SPEED, phase * 45, (phase + 1) * 45) },
    /** Прогресивний молодик, з якого почався нинішній цикл, і найближчий наступний. */
    cycle: { start: passing(elongation, PHASE_SPEED, 0, true), next: passing(elongation, PHASE_SPEED, 0, false) },
    changes, age: (moment: number) => Math.floor((moment - birth) / DAY_MS / DAYS_IN_YEAR),
  };
}
export type Progressions = ReturnType<typeof progressions>;
