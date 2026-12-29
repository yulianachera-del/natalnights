/** Будова тлумачення, однакова для обох мов і всіх розділів. */
import type { Element } from '../../lib/astrology.ts';
import type { AspectKey, House, Sign } from '../../lib/texts.ts';
import type { ChartKey } from '../natal/chart.ts';
import type { Hemisphere, Modality } from './facts.ts';

export type Step = [label: string, text: string];
export interface Link { text: string; section: SectionKey; item?: string }
export type SectionKey = 'base' | 'big-three' | 'balance' | 'planets' | 'houses' | 'aspects';

export interface ReadingItem {
  key: string;
  title: string;
  paragraphs: string[];
  /** Абзаци, які видно лише в повному чи лише в стислому вигляді. */
  modes?: ('full' | 'short' | '')[];
  steps: Step[];
  /** Образ і малюнок до нього (ключ у data/emblems.json). */
  image?: string;
  picture?: string;
  /** «Чому так?»: дані карти й правило, за яким складено пункт. */
  why: string[];
  rule?: string;
  links?: Link[];
}
export interface HouseItem extends ReadingItem { house: House; sign: Sign; planets: ChartKey[]; rulers: ChartKey[]; strong: boolean }
export interface MinorItem extends ReadingItem { aspect: AspectKey; points: [ChartKey, ChartKey]; orb: number }

export interface Balance { elements: Record<Element, number>; modalities: Record<Modality, number> }
export interface ReadingSection<Item extends ReadingItem = ReadingItem> {
  key: SectionKey | 'minor';
  title: string;
  intro: string;
  items: Item[];
  /** Скільки пунктів видно одразу. */
  showFirst?: number;
  balance?: Balance;
  minor?: ReadingSection<MinorItem>;
}
export interface Support { symbol: string; name: string; text: string; count: number }
export interface Portrait {
  keywords: string[];
  supports: Support[];
  bigThree: { point: 'sun' | 'moon' | 'ascendant'; sign: Sign; image: string; picture: string }[];
  /** Порожньо, коли без часу народження підрахунок неоднозначний. */
  balance: Balance | null;
  hemispheres: Record<Hemisphere, number> | null;
  summary: string;
}
export interface Reading {
  summary: string;
  portrait: Portrait;
  disclaimer: string;
  /** Пояснення, чого немає без часу народження. */
  noTime: string;
  sections: ReadingSection[];
}
