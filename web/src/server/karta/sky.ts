/** Небо сьогодні: ліва панель і картка дня для карти. */
import { skyPanel, todayCard } from '../forecast/sky-report.ts';
import type { SkyPanel, TodayCard } from '../forecast/types.ts';
import { marker } from './mark.ts';
import { type Raw, dateIn, natalOf, settingsIn } from './request.ts';
import type { Block, Piece } from './view.ts';

export type SkyPage = Omit<SkyPanel, 'blocks' | 'note' | 'links'> & { blocks: Block[]; note: Piece[] };
/** Без карти — те, що однакове для всіх. */
export function sky(raw: Raw): SkyPage {
  const { lang, zone, houses } = settingsIn(raw);
  const { blocks, note, links, ...rest } = skyPanel(raw.person ? natalOf(raw.person, houses).view : null, dateIn(raw.date), lang, zone);
  const { withBold } = marker(lang);
  return { ...rest, note: withBold(note, links), blocks: blocks.map(({ lines, links: inside = [], ...block }) => ({ ...block, lines: lines.map((line) => withBold(line, inside)) })) };
}

export type TodayPage = Omit<TodayCard, 'more' | 'links' | 'why'> & { more: Piece[]; why: Piece[][] };
export function today(raw: Raw): TodayPage {
  const { lang, zone, houses } = settingsIn(raw);
  const { more, links, why, ...card } = todayCard(natalOf(raw.person, houses).view, dateIn(raw.date), lang, zone);
  const { withBold, withGlyphs } = marker(lang);
  return { ...card, more: withBold(more, links), why: why.map((line) => withGlyphs(line)) };
}
