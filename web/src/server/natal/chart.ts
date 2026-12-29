/** Карта: положення точок, куспіди домів і дім кожної точки. */
import type { HouseSystem } from '../../lib/person.ts';
import type { House, Sign } from '../../lib/texts.ts';
import { SIGNS } from '../../lib/texts.ts';
import { norm360 } from '../../lib/zodiac.ts';
import { type Point, houseCusps, position } from '../ephemeris.ts';
import { houseOf } from './houses.ts';

export const TEN = ['sun', 'moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'] as const;
export type Planet = (typeof TEN)[number];
export type Angle = 'ascendant' | 'medium_coeli' | 'descendant' | 'imum_coeli';
export type ChartKey = Planet | 'mean_node' | 'chiron' | Angle | 'mean_lilith';
/** Порядок точок у таблицях і парах аспектів. */
export const CHART_KEYS: ChartKey[] = [...TEN, 'mean_node', 'chiron', 'ascendant', 'medium_coeli', 'descendant', 'imum_coeli', 'mean_lilith'];
export const ANGLES: Angle[] = ['ascendant', 'medium_coeli', 'descendant', 'imum_coeli'];
export const isAngle = (key: ChartKey): key is Angle => (ANGLES as string[]).includes(key);

export interface ChartPoint {
  key: ChartKey;
  /** Довгота від 0° Овна, знак і градус у знаку. */
  longitude: number;
  sign: Sign;
  degree: number;
  house: House;
  /** Градусів за добу. */
  speed: number;
  retrograde: boolean;
}
export interface Cusp { longitude: number; sign: Sign; degree: number }
export interface Chart {
  /** Мить UTC у мілісекундах. */
  utc: number;
  lat: number;
  lng: number;
  houseSystem: HouseSystem;
  points: Record<ChartKey, ChartPoint>;
  cusps: Cusp[];
}

/** Знак і градус у знаку за довготою. */
export const zodiac = (longitude: number): Cusp => {
  const sign = Math.floor(longitude / 30) % 12;
  return { longitude, sign: SIGNS[sign]!, degree: longitude - sign * 30 };
};

export function buildChart(utc: number, lat: number, lng: number, houseSystem: HouseSystem = 'P'): Chart {
  const { cusps, ascendant, mc } = houseCusps(utc, lat, lng, houseSystem);
  const opposite = (p: typeof mc) => ({ longitude: norm360(p.longitude + 180), speed: p.speed });
  const angles: Record<Angle, typeof mc> = { ascendant, medium_coeli: mc, descendant: opposite(ascendant), imum_coeli: opposite(mc) };
  const points = Object.fromEntries(CHART_KEYS.map((key): [ChartKey, ChartPoint] => {
    const { longitude, speed } = isAngle(key) ? angles[key] : position(key as Point, utc);
    return [key, { key, ...zodiac(longitude), house: houseOf(longitude, cusps), speed, retrograde: !isAngle(key) && speed < 0 }];
  })) as Record<ChartKey, ChartPoint>;
  return { utc, lat, lng, houseSystem, points, cusps: cusps.map(zodiac) };
}

const POLAR_CIRCLE = 66.56;
/** За полярним колом Плацидуса й Коха не існує — замість них доми Порфирія. */
export const isPolarFallback = (lat: number, system: HouseSystem) => Math.abs(lat) > POLAR_CIRCLE && 'PK'.includes(system);
/** Система, за якою справді пораховано доми: O — Порфирій. */
export const usedSystem = ({ lat, houseSystem }: Pick<Chart, 'lat' | 'houseSystem'>) => (isPolarFallback(lat, houseSystem) ? 'O' : houseSystem);
