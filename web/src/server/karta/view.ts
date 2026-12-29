/** Те, що сервер віддає екранам карти: тексти вже поділено на виділене й другорядне, терміни й посилання позначено. */
import type { Sign } from '../../lib/text.ts';
import type { AspectKey } from '../../lib/texts.ts';
import type { WheelAspect, WheelChart } from '../../wheel/wheel.ts';
import type { SkyBlock } from '../forecast/types.ts';
import type { ChartKey } from '../natal/chart.ts';
import type { Nature } from '../reading/facts.ts';
import type { Element } from '../../lib/astrology.ts';
import type { Hemisphere, Modality } from '../reading/facts.ts';
import type { Balance as Counts } from '../reading/types.ts';

/** Куди веде посилання: екран і, якщо треба, пункт на ньому. */
export interface Target { view: string; item?: string }
/** Шматок тексту: звичайний або зі значком перед назвою, жирний, термін словника (номер), посилання. */
export type Piece = string | { text: string; glyph?: string; bold?: true; term?: number; link?: Target };
/** bold — головна думка; rest — речення, якого немає в короткому вигляді. */
export interface Sentence { pieces: Piece[]; bold?: true; rest?: true }
export interface Paragraph { sentences: Sentence[]; mode?: 'full' | 'short' }
export interface Why { facts: Piece[][]; rule?: string }

export interface Item {
  key: string;
  title: string;
  heading: Piece[];
  badge?: string;
  strong?: true;
  position?: Piece[];
  paragraphs: Paragraph[];
  /** Абзаци — рядки переліку. */
  list?: true;
  /** Образ і малюнок до нього — вміст <svg>. */
  image?: { text: string; art?: string };
  steps: { label: string; pieces: Piece[] }[];
  why?: Why;
}
export interface Section {
  key: string;
  title: string;
  intro: string;
  items: Item[];
  /** Скільки пунктів видно одразу. */
  showFirst?: number;
  /** Текст замість пунктів, коли їх немає. */
  empty?: Piece[];
  /** Рядок після пунктів, коли показано не всі. */
  more?: Piece[];
  minor?: Section;
  balance?: Balance;
}
/** Десять планет за стихіями й хрестами. */
export interface Balance { elements: Record<Element, ChartKey[]>; modalities: Record<Modality, number> }
/** Картка портрета: образ точки або опора особистості. */
export interface Card { title: Piece[]; text: string; art?: string }
export interface Portrait {
  summary: string;
  keywords: string[];
  /** Заголовок над картками: які з трьох головних точок відомі. */
  bigThreeTitle: string;
  bigThree: (Card & { point: 'sun' | 'moon' | 'ascendant'; sign: Sign })[];
  /** count — скільки разів образ є в карті. */
  supports: (Card & { name: string; count: number })[];
  balance: Counts | null;
  hemispheres: Record<Hemisphere, number> | null;
}
export interface Tile { label: string; value: Piece[]; target: Target }
export interface Reading { summary: Piece[]; portrait: Portrait; disclaimer: string; noTime: string; sections: Section[] }
/** Коло карти або подвійне: outer — зовнішня карта; from — чия точка a в аспектах. */
export interface Wheel { chart: WheelChart; outer?: WheelChart; from?: 'inner' | 'outer'; aspects: WheelAspect[] }
/** Смуга транзиту на графіку року; дні — від обраної дати. */
export interface Bar { from: number; to: number; exact: number[]; aspect: AspectKey; nature: Nature; tip: string; target: Target }
export interface Timeline { rows: { planet: ChartKey; point: ChartKey; names: [string, string]; bars: Bar[] }[]; months: { day: number; label: string }[]; length: number; start: string }
/** Підрозділ прогнозу — окремий екран «прогноз.ключ». */
export type Part = { key: string; title: string } & (
  | { kind: 'wheel'; wheel: Wheel; note: string }
  | { kind: 'timeline'; note: string; timelines: { title: string; timeline: Timeline }[] }
  | { kind: 'text'; sections: Section[] });
/** Транзити, соляр, прогресії й сумісність: заголовок, плитки, підсумок і підрозділи. */
export interface ForecastPage {
  title: string;
  /** Пояснення, чого немає без часу народження. */
  noTime?: string;
  /** Рік, у якому починається соляр. */
  year?: number;
  tiles: Tile[];
  lead?: Piece[];
  note: string;
  parts: Part[];
}
export interface Block extends Omit<SkyBlock, 'links' | 'lines'> { lines: Piece[][] }
