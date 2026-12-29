/** Правила астрології, з яких складаються сторінки бібліотеки: стихії, управителі, гідності, аспекти. */
import { type AspectKey, HOUSES, type House, type PlanetKey, type PointKey, type RetroKey, SIGNS, type Sign, texts } from './texts.ts';

const L = texts('uk').library;
export const PLANET_ORDER = L.PLANET_ORDER as PlanetKey[];
export const ASPECT_ORDER = L.ASPECT_ORDER as AspectKey[];
export const RETRO_ORDER = L.RETRO_ORDER as RetroKey[];
export const POINT_ORDER = texts('uk').points.ORDER as PointKey[];

const ELEMENTS = ['fire', 'earth', 'air', 'water'] as const;
export type Element = (typeof ELEMENTS)[number];
export const SIGN_ELEMENT = Object.fromEntries(SIGNS.map((s, i) => [s, ELEMENTS[i % 4]!])) as Record<Sign, Element>;

export const signAhead = (sign: Sign, steps: number) => SIGNS[(SIGNS.indexOf(sign) + steps + 12) % 12]!;
export const opposite = (sign: Sign) => signAhead(sign, 6);

/** Сучасний управитель знака, а за ним традиційний, якщо він інший. */
export function rulers(sign: Sign): [PlanetKey, ...PlanetKey[]] {
  const old = L.RULERS_TRAD[sign];
  return old ? [L.RULERS[sign] as PlanetKey, old] : [L.RULERS[sign] as PlanetKey];
}

type Classic = 'Sun' | 'Moon' | 'Mercury' | 'Venus' | 'Mars' | 'Jupiter' | 'Saturn';
const DOMICILE: Record<Classic, Sign[]> = {
  Sun: ['Leo'], Moon: ['Can'], Mercury: ['Gem', 'Vir'], Venus: ['Tau', 'Lib'], Mars: ['Ari', 'Sco'], Jupiter: ['Sag', 'Pis'],
  Saturn: ['Cap', 'Aqu'],
};
const EXALTATION: Record<Classic, Sign> = {
  Sun: 'Ari', Moon: 'Tau', Mercury: 'Vir', Venus: 'Pis', Mars: 'Cap', Jupiter: 'Can', Saturn: 'Lib',
};
export const DIGNITIES = ['обитель', 'екзальтація', 'вигнання', 'падіння'] as const;
export type Dignity = (typeof DIGNITIES)[number];
const isClassic = (planet: PlanetKey): planet is Classic => planet in DOMICILE;

/** Гідність планети в знаку; є лише в семи класичних планет. */
export function dignity(planet: PlanetKey, sign: Sign): Dignity | null {
  if (!isClassic(planet)) return null;
  if (DOMICILE[planet].includes(sign)) return 'обитель';
  if (EXALTATION[planet] === sign) return 'екзальтація';
  if (DOMICILE[planet].includes(opposite(sign))) return 'вигнання';
  return EXALTATION[planet] === opposite(sign) ? 'падіння' : null;
}
export const hasDignities = isClassic;

export const houseKind = (house: House) => (['cadent', 'angular', 'succedent'] as const)[house % 3]!;
/** Знак того самого номера, що й дім: 1-й дім — Овен. */
export const naturalSign = (house: House) => SIGNS[HOUSES.indexOf(house)]!;

export const ASPECT_ANGLE: Record<AspectKey, number> = {
  conjunction: 0, sextile: 60, square: 90, trine: 120, opposition: 180, 'semi-sextile': 30, quintile: 72, quincunx: 150,
};
/** Допустиме відхилення від точного кута, градуси: у карті народження й у транзитах. */
export const ASPECT_ORB = {
  natal: { conjunction: 6, sextile: 5, square: 6, trine: 6, opposition: 6 } as Partial<Record<AspectKey, number>>,
  transit: 3, minor: 1.5, yod: 3,
};
