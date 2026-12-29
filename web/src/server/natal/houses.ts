/** Дім точки за куспідами. Звичайний випадок простий; решта — для полярних широт, де куспіди йдуть навпаки або плутано. */
import { norm360 } from '../../lib/zodiac.ts';
import type { House } from '../../lib/texts.ts';

const ON_CUSP = 1e-9;
const FULL_CIRCLE = 1e-4;
const distance = (a: number, b: number) => { const d = norm360(a - b); return Math.min(d, 360 - d); };

export function houseOf(longitude: number, cusps: readonly number[]): House {
  const near = cusps.map((cusp) => distance(longitude, cusp));
  const closest = Math.min(...near);
  if (closest < ON_CUSP) return (near.indexOf(closest) + 1) as House;

  const next = (i: number) => cusps[(i + 1) % 12]!;
  for (const direction of [1, -1]) {
    const spans = cusps.map((cusp, i) => norm360(direction * (next(i) - cusp)));
    if (Math.abs(spans.reduce((a, b) => a + b) - 360) > FULL_CIRCLE) continue;
    const i = spans.findIndex((span, k) => norm360(direction * (longitude - cusps[k]!)) < span);
    if (i >= 0) return (i + 1) as House;
  }
  // куспіди не утворюють кола: найвужча дуга між сусідніми, у якій лежить точка
  const arcs = cusps.map((cusp, i) => {
    const forward = norm360(next(i) - cusp);
    const direction = forward <= 180 ? 1 : -1;
    const span = direction > 0 ? forward : 360 - forward;
    return { i, span, inside: forward > 0 && norm360(direction * (longitude - cusp)) < span };
  }).filter(({ inside }) => inside).sort((a, b) => a.span - b.span);
  if (!arcs[0]) throw new Error(`Не вдалося визначити дім для ${longitude}`);
  return (arcs[0].i + 1) as House;
}
