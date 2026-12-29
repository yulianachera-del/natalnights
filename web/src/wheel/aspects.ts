/** Середина кола: лінії аспектів зі значками. */
import type { Aspect } from '../server/natal/aspects.ts';
import { type Spot, at, circle, glyph, line } from './geometry.ts';
import { ASPECTS } from './glyphs.ts';
import type { Palette } from './themes.ts';

export type WheelAspect = Pick<Aspect, 'a' | 'b' | 'aspect'>;

const SCALE = 0.37;
/** Ближче значки однакових аспектів зливалися б: другий не малюємо. */
const NEAR = 8 * SCALE;

/** angles — кути кінців лінії. */
export function aspectCore(aspects: readonly (WheelAspect & { angles: readonly [number, number] })[], radius: number, palette: Palette): string {
  const placed: { aspect: string; spot: Spot }[] = [];
  return circle(radius, `fill="${palette.paper}"`) + aspects.map(({ a, b, aspect, angles }) => {
    const [from, to] = [at(angles[0], radius), at(angles[1], radius)];
    const spot: Spot = [(from[0] + to[0]) / 2, (from[1] + to[1]) / 2];
    const crowded = placed.some((other) => other.aspect === aspect && Math.hypot(other.spot[0] - spot[0], other.spot[1] - spot[1]) < NEAR);
    if (!crowded) placed.push({ aspect, spot });
    const color = palette.aspects[aspect];
    return `<g data-aspect="${a}-${aspect}-${b}">${line(from, to, color, 0.32 * SCALE)}${crowded ? '' : glyph(ASPECTS[aspect], spot, 0.58 * SCALE, color, 0.622)}</g>`;
  }).join('');
}
