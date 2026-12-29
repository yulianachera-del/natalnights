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
