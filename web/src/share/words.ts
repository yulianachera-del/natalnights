/** Місця для опорних рис навколо кола: без накладань одна на одну й на коло. */
import { randomOf, seedOf } from './random.ts';

/** x, y — центр слова в зоні. */
export interface Word { text: string; x: number; y: number; size: number }
interface Zone { width: number; height: number; /** Радіус кола посередині зони. */ radius: number }

/** Перші риси — найважливіші, тож і найбільші. */
const SIZES = [46, 42, 40, 37, 35, 34, 33, 32];
const TRIES = 500;
const SHRINKS = 6;
/** Найменша відстань слова від кола. */
const GAP = 8;

/** widthOf — ширина слова кеглем size. */
export function placeWords(words: readonly string[], { width, height, radius }: Zone, widthOf: (text: string, size: number) => number): Word[] {
  const random = randomOf(seedOf(words.join('|')));
  const [cx, cy] = [width / 2, height / 2];
  const boxes: { x: number; y: number; w: number; h: number }[] = [];
  const placed = new Map<string, Word>();
  /** Чим більше, тим краще: слова врозкид, але ближче до кола. */
  const scoreOf = (x: number, y: number, w: number, h: number) => {
    const aside = Math.hypot(Math.max(Math.abs(x - cx) - w / 2, 0), Math.max(Math.abs(y - cy) - h / 2, 0)) - radius;
    if (aside < GAP || boxes.some((b) => Math.abs(x - b.x) < (w + b.w) / 2 && Math.abs(y - b.y) < (h + b.h) / 2)) return -Infinity;
    return Math.min(260, ...boxes.map((b) => Math.hypot(x - b.x, y - b.y))) - 0.6 * aside;
  };
  // довгі — першими, поки є місце
  const order = words.map((text, i) => ({ text, size: SIZES[Math.min(i, SIZES.length - 1)]! })).sort((a, b) => b.text.length - a.text.length);
  for (const { text, size: wanted } of order) {
    let size = wanted;
    // місця не знайшлося навіть дрібним кеглем — під колом, щоб слово не зникло
    let best = { x: cx, y: height - size, w: 0, h: 0, score: -Infinity };
    for (let shrink = 0; shrink < SHRINKS && best.score === -Infinity; shrink++) {
      if (shrink) size *= 0.9;
      const [w, h] = [widthOf(text, size) + 16, size * 1.35 + 8];
      for (let i = 0; i < TRIES; i++) {
        const [x, y] = [random(w / 2, width - w / 2), random(h / 2, height - h / 2)];
        const score = scoreOf(x, y, w, h);
        if (score > best.score) best = { x, y, w, h, score };
      }
    }
    boxes.push(best);
    placed.set(text, { text, x: best.x, y: best.y, size: Math.round(size) });
  }
  return words.map((text) => placed.get(text)!);
}
