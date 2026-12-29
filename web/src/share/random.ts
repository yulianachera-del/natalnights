/** Випадкові числа, однакові для того самого зерна: той самий портрет — та сама картинка. */
export type Random = (from: number, to: number) => number;

/** Алгоритм Mulberry32. */
export function randomOf(seed: number): Random {
  let state = seed;
  return (from, to) => {
    state = (state + 0x6d2b79f5) | 0;
    let x = Math.imul(state ^ (state >>> 15), 1 | state);
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
    return from + ((x ^ (x >>> 14)) >>> 0) / 2 ** 32 * (to - from);
  };
}
export const oneOf = <T>(all: readonly T[], random: Random) => all[Math.floor(random(0, all.length))]!;
/** Зерно з тексту (FNV-1a). */
export const seedOf = (text: string) => [...text].reduce((hash, letter) => Math.imul(hash ^ letter.codePointAt(0)!, 0x01000193), 0x811c9dc5);
