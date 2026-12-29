/** Дім точки за куспідами. Звичайний випадок простий; решта — для полярних широт, де куспіди йдуть навпаки або плутано. */
import { norm360 } from '../../lib/zodiac.ts';
import type { House } from '../../lib/texts.ts';

const ON_CUSP = 1e-9;
const FULL_CIRCLE = 1e-4;
const distance = (a: number, b: number) => { const d = norm360(a - b); return Math.min(d, 360 - d); };

const sum = (spans: number[]) => spans.reduce((a, b) => a + b);
const spansOf = (cusps: readonly number[], direction: 1 | -1) => cusps.map((cusp, i) => norm360(direction * (cusps[(i + 1) % 12]! - cusp)));

/** Куди йдуть доми: 1 — за порядком знаків, −1 — проти нього, 0 — куспіди не ділять кола на дванадцять частин. */
export function ringDirection(cusps: readonly number[]): 1 | -1 | 0 {
  const direction = ([1, -1] as const).find((d) => Math.abs(sum(spansOf(cusps, d)) - 360) <= FULL_CIRCLE);
  return direction && spansOf(cusps, direction).every((span) => span > ON_CUSP) ? direction : 0;
}

export function houseOf(longitude: number, cusps: readonly number[]): House {
  const near = cusps.map((cusp) => distance(longitude, cusp));
  const closest = Math.min(...near);
  if (closest < ON_CUSP) return (near.indexOf(closest) + 1) as House;

  const next = (i: number) => cusps[(i + 1) % 12]!;
  for (const direction of [1, -1] as const) {
    const spans = spansOf(cusps, direction);
    if (Math.abs(sum(spans) - 360) > FULL_CIRCLE) continue;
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
  if (arcs[0]) return (arcs[0].i + 1) as House;
  // точка в проміжку між домами: рахуємо її за куспідом, який вона минула останнім
  const passed = cusps.map((cusp) => norm360(longitude - cusp));
  return (passed.indexOf(Math.min(...passed)) + 1) as House;
}
