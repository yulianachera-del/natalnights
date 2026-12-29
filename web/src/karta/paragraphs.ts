/** Короткий і повний вигляд тексту. */
import type { Paragraph, Piece } from '../server/karta/view.ts';

/** Речення абзацу для повного або короткого вигляду. */
export function sentencesOf({ sentences, mode }: Paragraph, short: boolean) {
  if (mode && mode !== (short ? 'short' : 'full')) return [];
  return short ? sentences.filter(({ rest }) => !rest) : sentences;
}
export const plain = (pieces: readonly Piece[]) => pieces.map((x) => (typeof x === 'string' ? x : x.text)).join('');
