/** Розсування підписів по колу: кожен лишається якнайближче до свого місця, порядок не змінюється. */
import { norm360 } from '../lib/zodiac.ts';

/** Найближча (за сумою квадратів) неспадна послідовність: сусіди, що порушують порядок, отримують спільне середнє. */
function nonDecreasing(values: readonly number[]): number[] {
  const groups: { mean: number; size: number }[] = [];
  for (const value of values) {
    let group = { mean: value, size: 1 };
    while (groups.length && groups.at(-1)!.mean > group.mean) {
      const { mean, size } = groups.pop()!;
      group = { mean: (mean * size + group.mean * group.size) / (size + group.size), size: size + group.size };
    }
    groups.push(group);
  }
  return groups.flatMap(({ mean, size }) => Array<number>(size).fill(mean));
}

const ROUNDS = 32;
const SETTLED = 1e-3;

/** need — скільки градусів потрібно сусідам a і b, якщо середина між ними стоїть на куті middle. */
export function spread(angles: readonly number[], need: (a: number, b: number, middle: number) => number): number[] {
  // коло розрізаємо в найширшому проміжку: там сусіди одне одному не заважають
  const order = angles.map((_, i) => i).sort((i, j) => angles[i]! - angles[j]!);
  const before = order.map((i, k) => norm360(angles[i]! - angles[order.at(k - 1)!]!));
  const cut = before.indexOf(Math.max(...before));
  const row = [...order.slice(cut), ...order.slice(0, cut)];
  const wanted = row.map((i) => angles[row[0]!]! + norm360(angles[i]! - angles[row[0]!]!));

  const needs = (places: readonly number[]) => row.slice(1).map((b, k) => need(row[k]!, b, (places[k]! + places[k + 1]!) / 2));
  let places = wanted;
  let gaps = needs(places);
  // потрібна відстань залежить від місця на колі, тож після розсування перевіряємо її знову
  for (let round = 0; round < ROUNDS; round++) {
    const reserved = gaps.reduce((sums, gap) => [...sums, sums.at(-1)! + gap], [0]);
    places = nonDecreasing(wanted.map((x, k) => x - reserved[k]!)).map((x, k) => x + reserved[k]!);
    const current = gaps;
    gaps = needs(places).map((gap, k) => Math.max(gap, current[k]!));
    if (gaps.every((gap, k) => gap <= current[k]! + SETTLED)) break;
  }
  const result = [...angles];
  row.forEach((i, k) => { result[i] = norm360(places[k]!); });
  return result;
}
