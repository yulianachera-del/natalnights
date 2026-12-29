/** Доми на колі: лінії, номери й середнє кільце. */
import { angleDiff, norm360 } from '../lib/zodiac.ts';
import { ringDirection } from '../server/natal/houses.ts';
import { at, degrees, label, line, ring, sector } from './geometry.ts';
import type { Turn } from './rim.ts';
import { spread } from './spread.ts';
import type { Palette } from './themes.ts';

export interface Houses {
  longitudes: number[];
  angles: number[];
  /** Ширина дому; від'ємна, коли доми йдуть проти порядку знаків (полярні широти). */
  spans: number[];
}
export function housesOf(cusps: readonly { longitude: number }[], turn: Turn): Houses {
  const longitudes = cusps.map((cusp) => cusp.longitude);
  const direction = longitudes.length ? ringDirection(longitudes) : 0;
  const spans = longitudes.map((cusp, i) => {
    const next = longitudes[(i + 1) % 12]!;
    return direction ? direction * norm360(direction * (next - cusp)) : angleDiff(next, cusp);
  });
  return { longitudes, angles: longitudes.map(turn), spans };
}

/** Куспіди 1, 4, 7 і 10 домів — товстою лінією. */
export const cuspWidth = (index: number) => (index % 3 ? 0.07 : 0.6);

const FONT = 2.5;

export function houseRing({ angles, spans }: Houses, outer: number, inner: number, palette: Palette): string {
  const radius = (outer + inner) / 2;
  const apart = degrees(1.12 * FONT + 0.3, radius);
  const middles = spread(angles.map((angle, i) => norm360(angle + spans[i]! / 2)), () => apart);
  const lines = angles.map((angle, i) => line(at(angle, outer), at(angle, inner), palette.cusp, cuspWidth(i)));
  const houses = angles.map((angle, i) => `<g data-house="${i + 1}">${sector(angle, spans[i]!, outer, inner, 'fill="transparent"')}`
    + `${label(at(middles[i]!, radius), FONT, palette.houseNumber, String(i + 1), 700)}</g>`);
  return ring(outer, inner, palette.houseRing) + lines.join('') + houses.join('');
}
