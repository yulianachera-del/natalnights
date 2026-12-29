/** Події місяця для карти: точні аспекти швидких планет, молодик і повня, розвороти, перехід Сонця в наступний дім. */
import { DAY_MS, isoDate } from '../../lib/dates.ts';
import { type AspectKey, type House, type Sign, SIGNS } from '../../lib/texts.ts';
import { angleDiff, norm360 } from '../../lib/zodiac.ts';
import { type Point, position } from '../ephemeris.ts';
import { PREDICTIVE } from '../natal/aspects.ts';
import { localDay } from '../natal/timezones.ts';
import { type CorePoint, type NatalView, type Nature, houseAt, natureOf } from '../reading/facts.ts';
import { approaches, zeros } from '../search.ts';
import { EXACT_ORB, targets } from './transits.ts';

export const MONTH_DAYS = 30;
export const FAST = ['sun', 'mercury', 'venus', 'mars'] as const;
export type Fast = (typeof FAST)[number];
const TURNING = ['mercury', 'venus', 'mars', 'jupiter', 'saturn'] as const;
export type Turning = (typeof TURNING)[number];

const signAt = (longitude: number): Sign => SIGNS[Math.floor(norm360(longitude) / 30)]!;

export interface Turn<P extends Point = Point> { utc: number; planet: P; turn: 'retro' | 'direct'; longitude: number }
/** Розвороти планет за час, охоплений пробами. */
export const turns = <P extends Point>(planets: readonly P[], samples: number[]): Turn<P>[] => planets.flatMap((planet) =>
  zeros((t) => position(planet, t).speed, samples).map(({ utc, rising }): Turn<P> => ({ utc, planet, turn: rising ? 'direct' : 'retro', longitude: position(planet, utc).longitude })))
  .sort((a, b) => a.utc - b.utc);

export interface ExactTransit { kind: 'transit'; day: string; utc: number; planet: Fast; point: CorePoint; aspect: AspectKey; nature: Nature }
export interface Lunation { kind: 'lunation'; day: string; utc: number; phase: 'new' | 'full'; sign: Sign; house: House | null }
export interface Station { kind: 'station'; day: string; utc: number; planet: Turning; turn: 'retro' | 'direct'; house: House | null }
export interface Ingress { kind: 'ingress'; day: string; house: House }
export type MonthEvent = ExactTransit | Lunation | Station | Ingress;
export interface MonthDay { day: string; moonSign: Sign; moonHouse: House | null; events: MonthEvent[] }

/**
 * Події 30 днів від start. День події — за поясом zone; доми Місяця й Сонця — на полудень за всесвітнім часом.
 * Події дня стоять так: молодик чи повня, розворот, перехід Сонця, аспекти.
 */
export function monthDays(view: NatalView, start: string, zone = 'UTC', length = MONTH_DAYS): MonthDay[] {
  const noon = Date.parse(`${start}T12:00:00Z`);
  const at = (i: number) => noon + (i - 2) * DAY_MS;                 // два дні запасу з обох боків
  const samples = Array.from({ length: length + 4 }, (_, i) => at(i));
  const dayOf = (utc: number) => localDay(zone, utc);
  const longitude = (point: Fast | Turning | 'moon', utc: number) => position(point, utc).longitude;

  const days = Array.from({ length }, (_, i): MonthDay => {
    const moon = longitude('moon', noon + i * DAY_MS);
    return { day: isoDate(noon + i * DAY_MS), moonSign: signAt(moon), moonHouse: houseAt(view, moon), events: [] };
  });
  const known = new Map(days.map((day) => [day.day, day]));
  const add = (event: MonthEvent) => known.get(event.day)?.events.push(event);

  const elongation = (utc: number) => longitude('moon', utc) - longitude('sun', utc);
  for (const [phase, angle] of [['new', 0], ['full', 180]] as const) {
    for (const { utc } of zeros((t) => angleDiff(elongation(t), angle), samples, 90)) {
      const moon = longitude('moon', utc);
      add({ kind: 'lunation', day: dayOf(utc), utc, phase, sign: signAt(moon), house: houseAt(view, moon) });
    }
  }
  for (const { utc, planet, turn, longitude } of turns(TURNING, samples)) add({ kind: 'station', day: dayOf(utc), utc, planet, turn, house: houseAt(view, longitude) });
  if (view.cusps) {
    const houses = [-1, ...days.keys()].map((i) => houseAt(view, longitude('sun', noon + i * DAY_MS))!);
    days.forEach(({ day }, i) => houses[i + 1] !== houses[i] && add({ kind: 'ingress', day, house: houses[i + 1]! }));
  }

  for (const planet of FAST) {
    const track = samples.map((utc) => longitude(planet, utc));
    for (const point of targets(view)) {
      const natal = view.points[point]!.longitude;
      for (const [aspect, angle] of PREDICTIVE) {
        const orb = (x: number) => Math.abs(Math.abs(angleDiff(x, natal)) - angle);
        const orbs = track.map(orb);
        if (Math.min(...orbs) > 3) continue;
        for (const found of approaches((t) => orb(longitude(planet, t)), orbs, at)) {
          if (found.orb <= EXACT_ORB) add({ kind: 'transit', day: dayOf(found.utc), utc: found.utc, planet, point, aspect, nature: natureOf(aspect) });
        }
      }
    }
  }
  return days;
}
