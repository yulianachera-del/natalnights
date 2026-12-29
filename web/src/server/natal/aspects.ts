/** Аспекти: основні й мінорні в одній карті, основні — між двома картами (транзити, сумісність, повернення). */
import { angleDiff } from '../../lib/zodiac.ts';
import type { AspectKey } from '../../lib/texts.ts';
import { type Chart, type ChartKey, type ChartPoint, CHART_KEYS, TEN, isAngle } from './chart.ts';

export type Movement = 'applying' | 'separating' | 'static';
export interface Aspect {
  a: ChartKey;
  b: ChartKey;
  aspect: AspectKey;
  /** Відхилення від точного кута. */
  orb: number;
  movement: Movement;
}
export type Orbs = readonly (readonly [AspectKey, angle: number, orb: number])[];

/** Аспекти прогнозів: ті самі п'ять кутів, але орб — 3°. */
export const PREDICTIVE_ORB = 3;
export const MAJOR: Orbs = [['conjunction', 0, 6], ['sextile', 60, 5], ['square', 90, 6], ['trine', 120, 6], ['opposition', 180, 6]];
export const PREDICTIVE: Orbs = MAJOR.map(([aspect, angle]) => [aspect, angle, PREDICTIVE_ORB]);
const MINOR: Orbs = [['semi-sextile', 30, 1.5], ['quintile', 72, 1.5]];
/** Пари, що завжди навпроти, — не аспект. */
const OPPOSITE: Partial<Record<ChartKey, ChartKey>> = { ascendant: 'descendant', medium_coeli: 'imum_coeli' };

/** Точка, що рухається: решта карти для аспекту не потрібна. */
export type Moving = Pick<ChartPoint, 'key' | 'longitude' | 'speed'>;
type Points = Partial<Record<ChartKey, Moving>>;

/** Сходиться аспект чи розходиться: порівнюємо відхилення зараз і трохи згодом. */
function movement(a: Moving, b: Moving, angle: number, speedA: number, speedB: number): Movement {
  const relative = Math.abs(speedA - speedB);
  if (relative < 1e-9 || (isAngle(a.key) && isAngle(b.key))) return 'static';
  const orb = (days: number) => Math.abs(Math.abs(angleDiff(a.longitude + speedA * days, b.longitude + speedB * days)) - angle);
  const now = orb(0);
  const change = orb(Math.min(0.001, (now <= 1e-6 ? 0.001 : Math.min(now, 0.5)) / relative)) - now;
  return Math.abs(change) < 1e-6 ? 'static' : change < 0 ? 'applying' : 'separating';
}

function aspectOf(a: Moving, b: Moving, orbs: Orbs, speedA = a.speed, speedB = b.speed): Aspect | undefined {
  const distance = Math.abs(angleDiff(a.longitude, b.longitude));
  const found = orbs.find(([, angle, orb]) => Math.abs(distance - angle) <= orb);
  if (!found) return undefined;
  const [aspect, angle] = found;
  return { a: a.key, b: b.key, aspect, orb: Math.abs(distance - angle), movement: movement(a, b, angle, speedA, speedB) };
}

function within(chart: Pick<Chart, 'points'>, keys: readonly ChartKey[], orbs: Orbs): Aspect[] {
  return keys.flatMap((a, i) => keys.slice(i + 1).filter((b) => OPPOSITE[a] !== b)
    .flatMap((b) => aspectOf(chart.points[a], chart.points[b], orbs) ?? []));
}
/** П'ять основних аспектів між усіма точками карти. */
export const majorAspects = (chart: Pick<Chart, 'points'>): Aspect[] => within(chart, CHART_KEYS, MAJOR);

/** Квінтилі й напівсекстилі між планетами, Асцендентом і MC (без пари Асцендент–MC), від найточнішого. */
export const minorAspects = (chart: Pick<Chart, 'points'>): Aspect[] => within(chart, [...TEN, 'ascendant', 'medium_coeli'], MINOR)
  .filter(({ a, b }) => !(isAngle(a) && isAngle(b))).sort((x, y) => x.orb - y.orb);

/** Аспекти між двома картами; у нерухомої карти (натальної) швидкості вважаємо нульовими. */
export function aspectsBetween(
  first: { points: Points }, second: { points: Points },
  { firstKeys = CHART_KEYS, secondKeys = CHART_KEYS, firstFixed = false, secondFixed = false, orbs = MAJOR }: {
    firstKeys?: readonly ChartKey[]; secondKeys?: readonly ChartKey[]; firstFixed?: boolean; secondFixed?: boolean; orbs?: Orbs;
  } = {},
): Aspect[] {
  return firstKeys.flatMap((a) => secondKeys.flatMap((b) => {
    const [p, q] = [first.points[a], second.points[b]];
    return p && q && aspectOf(p, q, orbs, firstFixed ? 0 : p.speed, secondFixed ? 0 : q.speed) || [];
  }));
}
