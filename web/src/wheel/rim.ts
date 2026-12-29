/** Зовнішній край кола: знаки зодіаку, підписи куспідів і лінійка градусів. */
import { zodiacPlace } from '../lib/zodiac.ts';
import type { Houses } from './houses.ts';
import { at, circle, degrees, glyph, label, ring, sector } from './geometry.ts';
import { SIGNS } from './glyphs.ts';
import type { Palette } from './themes.ts';

/** turn — кут кола для довготи. */
export type Turn = (longitude: number) => number;

export function zodiacRing(turn: Turn, palette: Palette): string {
  const signs = SIGNS.map((shape, i) => sector(turn(i * 30), 30, 50, 46, `fill="${palette.sectors[i % 4]}" fill-opacity="${palette.sectorOpacity}"`)
    + glyph(shape, at(turn(i * 30 + 15), 48), 0.09, palette.signs[i % 4]!));
  const border = `fill="none" stroke="${palette.border}" stroke-width=".15"`;
  return signs.join('') + circle(46, border) + circle(50, border);
}

const INNER = 45.652;
const MIDDLE = 47.826;
const FONT = 1.9;
/** Градуси й мінути стоять обабіч знака на такій відстані. */
const SIDE = 4;
/** Скільки градусів кола займає підпис куспіда. */
const width = (scale: number) => 2 * SIDE * scale + degrees(1.32 * FONT * scale + 0.4, 47.25);
/** У вузьких домах підписи меншають, а коли й цього мало — стають у два ряди: через один вище й нижче середини. */
const TWO_ROWS = 0.85576;
const SMALLEST = 0.62;
const ROW = 1.04566;

function labelScale(spans: readonly number[]): number {
  const one = Math.min(...spans) / width(1);
  if (one >= TWO_ROWS) return Math.min(one, 1);
  const two = Math.min(...spans.map((span, i) => span + spans[(i + 1) % 12]!)) / width(1);
  return Math.min(TWO_ROWS, Math.max(SMALLEST, two));
}

/** 1 — зовнішній ряд, −1 — внутрішній, 0 — посередині. */
function rows(spans: readonly number[], room: number): number[] {
  const tight = spans.map((span) => span < room);
  const start = tight.indexOf(false) + 1;
  const result = Array<number>(12).fill(0);
  for (let k = start; k < start + 12; k++) result[k % 12] = tight[(k + 11) % 12] ? -result[(k + 11) % 12]! : tight[k % 12] ? 1 : 0;
  return result;
}

export function cuspRing({ longitudes, angles, spans }: Houses, palette: Palette): string {
  const sizes = spans.map(Math.abs);
  const scale = longitudes.length ? labelScale(sizes) : 1;
  const row = longitudes.length ? rows(sizes, width(scale)) : [];
  return longitudes.map((longitude, i) => {
    const { sign, degree, minute } = zodiacPlace(longitude);
    const [angle, radius] = [angles[i]!, MIDDLE + row[i]! * ROW];
    // градуси завжди ліворуч від знака, а на самій горизонталі — над ним
    const side = (angle < 180 - 1e-6 ? -SIDE : SIDE) * scale;
    return label(at(angle + side, radius), FONT * scale, palette.ink, `${degree}º`)
      + glyph(SIGNS[sign]!, at(angle, radius), 0.0765 * scale, palette.signs[sign % 4]!)
      + label(at(angle - side, radius), FONT * scale, palette.ink, `${minute}'`);
  }).join('');
}

/** Поділки через 1°, 5° і 10°. */
export function ruler(palette: Palette): string {
  const marks = ([[0.15, 0.0975, 360, 0.3], [0.35, 0.13, 72, 0.7], [0.5, 0.26, 36, 1]] as const).map(([height, dash, count, size]) => {
    const radius = INNER - 1 + height;
    return circle(radius, `fill="none" stroke="${palette.border}" stroke-width="${size}" stroke-dasharray="${dash} ${(2 * Math.PI * radius / count - dash).toFixed(6)}"`);
  });
  return ring(INNER, INNER - 1, palette.paper, ` stroke="${palette.border}" stroke-width=".2"`) + marks.join('');
}
