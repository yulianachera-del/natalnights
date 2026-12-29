/** Точний розрахунок — Swiss Ephemeris. Лише для сервера: модуль важить 5,4 МБ. */
import initSwe3 from 'swe3wasm';
import { kyivNoon } from '../lib/dates.ts';
import type { SkyDay } from '../lib/sky.ts';
import { PLANETS, type Planet } from '../lib/zodiac.ts';

export type Point = Planet | 'chiron' | 'mean_node' | 'mean_lilith';

const swe = await initSwe3();
const BODY: Record<Point, number> = {
  sun: swe.SE_SUN, moon: swe.SE_MOON, mercury: swe.SE_MERCURY, venus: swe.SE_VENUS, mars: swe.SE_MARS,
  jupiter: swe.SE_JUPITER, saturn: swe.SE_SATURN, uranus: swe.SE_URANUS, neptune: swe.SE_NEPTUNE,
  pluto: swe.SE_PLUTO, chiron: swe.SE_CHIRON, mean_node: swe.SE_MEAN_NODE, mean_lilith: swe.SE_MEAN_APOG,
};

/** Екліптична довгота (градуси) і швидкість (градуси за добу) точки в мить UTC. */
export function position(point: Point, utc: number): { longitude: number; speed: number } {
  const julianDay = utc / 864e5 + 2440587.5;
  const { retflag, xx, serr } = swe.calc_ut(julianDay, BODY[point], swe.SEFLG_SWIEPH | swe.SEFLG_SPEED);
  if (retflag === swe.ERR) throw new Error(`Swiss Ephemeris, ${point}: ${serr}`);
  return { longitude: xx[0]!, speed: xx[3]! };
}

/** Системи домів: Плацидус, Кох, рівнодомна, цілі знаки, Регіомонтан, Кампанус. */
export const HOUSE_SYSTEMS = ['P', 'K', 'A', 'W', 'R', 'C'] as const;
export type HouseSystem = (typeof HOUSE_SYSTEMS)[number];

/** Куспіди 12 домів, Асцендент і MC. Де система на цій широті не існує, бібліотека дає доми Порфирія. */
export function houseCusps(utc: number, lat: number, lng: number, system: HouseSystem) {
  const { cusps, ascmc, ascmc_speed: speeds } = swe.houses_ex2(utc / 864e5 + 2440587.5, 0, lat, lng, system);
  return {
    cusps: cusps.slice(1, 13), ascendant: { longitude: ascmc[0]!, speed: speeds[0]! }, mc: { longitude: ascmc[1]!, speed: speeds[1]! },
  };
}

export function skyOn(date: string): SkyDay {
  const utc = kyivNoon(date);
  return {
    date,
    utc: new Date(utc).toISOString(),
    points: PLANETS.map((id) => {
      const { longitude, speed } = position(id, utc);
      return { id, longitude, retrograde: speed < 0 };
    }),
  };
}

const ECLIPSE_TYPES = [
  [swe.SE_ECL_TOTAL, 'total'], [swe.SE_ECL_ANNULAR_TOTAL, 'annular-total'], [swe.SE_ECL_ANNULAR, 'annular'],
  [swe.SE_ECL_PARTIAL, 'partial'], [swe.SE_ECL_PENUMBRAL, 'penumbral'],
] as const;

/** Затемнення будь-де на Землі між двома митями UTC: вид і мить найбільшої фази. */
export function eclipsesFrom(from: number, to: number) {
  const found: { kind: 'solar' | 'lunar'; type: (typeof ECLIPSE_TYPES)[number][1]; utc: number }[] = [];
  for (const kind of ['solar', 'lunar'] as const) {
    let utc = from;
    for (;;) {
      const julianDay = utc / 864e5 + 2440587.5;
      const { retflag, tret, serr } = kind === 'solar'
        ? swe.sol_eclipse_when_glob(julianDay, swe.SEFLG_SWIEPH, 0, false)
        : swe.lun_eclipse_when(julianDay, swe.SEFLG_SWIEPH, 0, false);
      if (retflag === swe.ERR) throw new Error(`Swiss Ephemeris, ${kind}: ${serr}`);
      utc = (tret[0]! - 2440587.5) * 864e5;
      if (utc >= to) break;
      found.push({ kind, type: ECLIPSE_TYPES.find(([bit]) => retflag & bit)![1], utc });
      utc += 864e5;
    }
  }
  return found;
}
