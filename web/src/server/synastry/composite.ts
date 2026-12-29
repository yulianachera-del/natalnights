/** Композит: карта з середніх точок двох карт. */
import { angleDiff, norm360 } from '../../lib/zodiac.ts';
import { CHART_KEYS, type Chart, type ChartKey, type ChartPoint, isPolarFallback, zodiac } from '../natal/chart.ts';
import { houseOf, ringDirection } from '../natal/houses.ts';
import { type NatalView, natalView } from '../reading/facts.ts';

/** Куспіди, які мають стояти навпроти: 1-й і 7-й дім тощо. */
const AXES = [[0, 6], [9, 3], [1, 7], [2, 8], [4, 10], [5, 11]] as const;
const CLOSE = 1e-9;
const between = (a: number, b: number) => Math.abs(angleDiff(a, b));
const areOpposite = (a: number, b: number) => 180 - between(a, b) < CLOSE;

/** Середина коротшої дуги; для точок навпроти коротшої немає — беремо середнє чисел. */
const middle = (a: number, b: number) => (areOpposite(a, b) ? (a + b) / 2 : norm360(a + angleDiff(b, a) / 2));

type Pair = readonly [number, number];
interface Houses { cusps: number[]; ascendant: number; medium_coeli: number }

/**
 * Середини куспідів беруться окремо, тож частина може стати не з того боку кола. Тоді всі куспіди відкладаються від одного кута —
 * того з двох (Асцендент чи MC), що в обох карт ближчий, — і за потреби повертаються на пів кола, щоб збігтися з кутами.
 */
function compositeHouses(first: Chart, second: Chart): Houses {
  const [a, b] = [first, second].map(({ cusps }) => cusps.map((cusp) => cusp.longitude)) as [number[], number[]];
  const angle = (key: 'ascendant' | 'medium_coeli'): Pair => [first.points[key].longitude, second.points[key].longitude];
  const angles = [{ cusp: 0, at: angle('ascendant') }, { cusp: 9, at: angle('medium_coeli') }] as const;
  const held = between(...angles[0].at) <= between(...angles[1].at) ? angles[0] : angles[1];
  const pair = (i: number): Pair => [a[i]!, b[i]!];
  const from = (origin: Pair) => ([x, y]: Pair) => norm360(middle(...origin) + (norm360(x - origin[0]) + norm360(y - origin[1])) / 2);

  let cusps = a.map((_, i) => middle(...pair(i)));
  for (const [i, opposite] of AXES) {
    if (areOpposite(a[i]!, a[opposite]!) && areOpposite(b[i]!, b[opposite]!)) cusps[opposite] = norm360(cusps[i]! + 180);
  }
  let common = ringDirection(a) !== 0 && ringDirection(a) === ringDirection(b);
  if (common && !ringDirection(cusps)) {
    const placed = a.map((_, i) => from(pair(held.cusp))(pair(i)));
    common = ringDirection(placed) !== 0;
    if (common) cusps = placed;
  }
  if (!common) return { cusps, ascendant: middle(...angles[0].at), medium_coeli: middle(...angles[1].at) };

  const place = from(held.at);
  const checks = angles.map(({ cusp, at }) => {
    const [x, y] = pair(cusp);
    const expected = place(at) - middle(norm360(at[0] - x), norm360(at[1] - y));
    return { held: cusp === held.cusp, exact: between(at[0], x) < CLOSE && between(at[1], y) < CLOSE, flipped: between(cusps[cusp]!, expected) > 90 };
  });
  const judge = checks.find(({ exact }) => exact) ?? checks.find((check) => check.held)!;
  if (judge.flipped) cusps = cusps.map((cusp) => norm360(cusp + 180));
  return { cusps, ascendant: place(angles[0].at), medium_coeli: place(angles[1].at) };
}

/** Система, за якою доми справді пораховано: за полярним колом Плацидус і Кох замінює Порфирій. */
const system = ({ lat, houseSystem }: Chart) => (isPolarFallback(lat, houseSystem) ? 'O' : houseSystem);

/** Доми двох карт за різними системами не усереднити — тоді композиту немає. */
export function compositeOf(first: Chart, second: Chart): NatalView | null {
  if (system(first) !== system(second)) return null;
  const { cusps, ascendant, medium_coeli } = compositeHouses(first, second);
  const angles: Partial<Record<ChartKey, number>> = { ascendant, medium_coeli, descendant: norm360(ascendant + 180), imum_coeli: norm360(medium_coeli + 180) };
  const points = Object.fromEntries(CHART_KEYS.map((key): [ChartKey, ChartPoint] => {
    const longitude = angles[key] ?? middle(first.points[key].longitude, second.points[key].longitude);
    return [key, { key, ...zodiac(longitude), house: houseOf(longitude, cusps), speed: 0, retrograde: false }];
  })) as Chart['points'];
  return natalView({ points, cusps: cusps.map(zodiac) });
}
