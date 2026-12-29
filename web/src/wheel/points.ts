/** Кільце планет: значок, градуси, знак і мінути кожної точки одне під одним; тісні сусіди розсунуті. */
import { angleDiff, zodiacPlace } from '../lib/zodiac.ts';
import type { ChartKey } from '../server/natal/chart.ts';
import { at, degrees, glyph, label, line, n, ring, xy } from './geometry.ts';
import { POINTS, SIGNS } from './glyphs.ts';
import { type Houses, cuspWidth } from './houses.ts';
import { type Ink, POINT_INK, SIGN_INK, degreesInk, inkOf, lift, markInk, minutesInk } from './ink.ts';
import type { Turn } from './rim.ts';
import { spread } from './spread.ts';
import type { Palette } from './themes.ts';

export interface Band {
  outer: number;
  inner: number;
  /** Радіуси рядків: значок, градуси, знак, мінути, позначка ретроградності. */
  rows: readonly [number, number, number, number, number];
  /** Масштаб значків точки й знака, розміри шрифту градусів, мінут і позначки. */
  sizes: { point: number; sign: number; degrees: number; minutes: number; mark: number };
  /** Стільки градусів вистачає сусідам за будь-яких підписів. */
  enough: number;
  /** Довжина риски біля справжнього місця планети й радіус дуги до розсунутого значка. */
  tick: number;
  arc: number;
}
export const SINGLE: Band = {
  outer: 44.652, inner: 22, rows: [39.78, 35.79, 32.11, 28.11, 24.75], enough: 7.75, tick: 1.075, arc: 43.652,
  sizes: { point: 0.18144, sign: 0.09484 * 0.9, degrees: 2.24, minutes: 2.072, mark: 1.792 },
};
const SMALL: Band['sizes'] = { point: 0.132, sign: 0.05704 * 0.9, degrees: 2.12, minutes: 1.22, mark: 1.02 };
export const OUTER: Band = { outer: 44.652, inner: 29.5, rows: [41.62, 38.18, 35.24, 32.63, 30.46], enough: 5.75, tick: 0.7, arc: 43.952, sizes: SMALL };
export const INNER: Band = { outer: 29.5, inner: 15.5, rows: [27.32, 23.88, 20.94, 18.33, 16.16], enough: 9, tick: 0.3, arc: 29.2, sizes: SMALL };

export interface WheelPoint { longitude: number; retrograde: boolean }
interface Cluster {
  key: ChartKey;
  angle: number;
  sign: number;
  degree: number;
  minute: number;
  retrograde: boolean;
  /** Розміри рядків у тому самому порядку, що й rows. */
  ink: Ink[];
}
/** place — кут, на якому стоять підписи після розсування. */
type Placed = Cluster & { place: number };

const GAP = 0.45;
const sine = (angle: number) => Math.abs(Math.sin(angle * Math.PI / 180));

function clustersOf(points: Partial<Record<ChartKey, WheelPoint>>, turn: Turn, { rows, sizes, enough }: Band): Placed[] {
  const clusters = (Object.entries(points) as [ChartKey, WheelPoint][]).map(([key, { longitude, retrograde }]): Cluster => {
    const { sign, degree, minute } = zodiacPlace(longitude);
    const { half, scale } = POINT_INK[key];
    const ink = [inkOf(half, sizes.point * scale), degreesInk(degree, sizes.degrees), inkOf(SIGN_INK[sign]!, sizes.sign), minutesInk(minute, sizes.minutes)];
    if (retrograde) ink.push(markInk(sizes.mark));
    return { key, angle: turn(longitude), sign, degree, minute, retrograde, ink };
  });
  // підписи завжди стоять рівно: збоку кола сусідам досить розійтися по висоті, угорі та внизу — по ширині
  const need = (a: number, b: number, middle: number) => Math.min(enough, Math.max(...rows.flatMap((radius, i) => {
    const [first, second] = [clusters[a]!.ink[i], clusters[b]!.ink[i]];
    if (!first || !second) return [];
    const across = (first.width + second.width + GAP) / sine(middle);
    const along = (first.height + second.height + GAP) / sine(middle + 90);
    return degrees(Math.min(across, along), radius);
  })));
  const places = spread(clusters.map((cluster) => cluster.angle), need);
  return clusters.map((cluster, i) => ({ ...cluster, place: places[i]! }));
}

function cluster({ key, place, sign, degree, minute, retrograde }: Placed, { rows, sizes }: Band, palette: Palette): string {
  const color = palette.points[key];
  const row = (content: string, i: number, font: number): string => {
    const [x, y] = at(place, rows[i]!);
    return label([x, y + lift(content) * font], font, retrograde ? palette.retrograde : color, content);
  };
  return glyph(POINTS[key], at(place, rows[0]), sizes.point * POINT_INK[key].scale, color)
    + row(`${degree}º`, 1, sizes.degrees)
    + glyph(SIGNS[sign]!, at(place, rows[2]), sizes.sign, palette.signs[sign % 4]!)
    + row(`${minute}'`, 3, sizes.minutes)
    + (retrograde ? row('RX', 4, sizes.mark) : '');
}

/** Риска на справжньому місці планети, а якщо підписи відсунуто — і дуга до них. */
function tether({ angle, place }: Placed, { outer, tick, arc }: Band, palette: Palette): string {
  const moved = angleDiff(place, angle);
  const path = `M${xy(at(angle, outer))}L${xy(at(angle, outer - tick))}`
    + (Math.abs(moved) < 0.5 ? '' : `A${n(arc)} ${n(arc)} 0 0 ${moved > 0 ? 0 : 1} ${xy(at(place, arc))}L${xy(at(place, arc - tick))}`);
  return `<path d="${path}" fill="none" stroke="${palette.tether}" stroke-width=".1"/>`;
}

/** Відрізок лінії дому, на якому стоять підписи планет: [ближчий до краю, ближчий до центра]. */
function covered(angle: number, clusters: readonly Placed[], { rows, outer, inner }: Band): [number, number] | null {
  const under = clusters.filter(({ place, ink }) => {
    const apart = Math.abs(angleDiff(angle, place));
    return apart < 90 && ink.some(({ width, height }, i) => rows[i]! * sine(apart) <= width * sine(place) + height * sine(place + 90) + 0.1);
  });
  if (!under.length) return null;
  const from = Math.max(...under.map(({ ink }) => rows[0] + ink[0]!.height));
  const to = Math.min(...under.map(({ ink }) => rows[ink.length - 1]! - ink.at(-1)!.height));
  return [Math.min(outer, from + GAP), Math.max(inner, to - GAP)];
}

export function pointsRing(points: Partial<Record<ChartKey, WheelPoint>>, houses: Houses, turn: Turn, band: Band, palette: Palette): string {
  const { outer, inner } = band;
  const side = band === OUTER ? 1 : 0;
  const clusters = clustersOf(points, turn, band);
  const cusps = houses.angles.map((angle, i) => {
    const [from, to] = covered(angle, clusters, band) ?? [inner, inner];
    const piece = (start: number, end: number, color: string) => (start - end > 0.05 ? line(at(angle, start), at(angle, end), color, cuspWidth(i)) : '');
    return piece(outer, from, palette.cusp) + piece(from, to, palette.cuspBehind[side]) + piece(to, inner, palette.cusp);
  });
  const marked = clusters.map((x) => `<g data-point="${x.key}"${side ? ' data-outer=""' : ''}>${cluster(x, band, palette)}${tether(x, band, palette)}</g>`);
  return ring(outer, inner, palette.rings[side], ` stroke="${palette.border}" stroke-width=".25"`) + cusps.join('') + marked.join('');
}
