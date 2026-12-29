/** Будова прогнозів, однакова для обох мов і всіх розділів. */
import type { AspectKey, House, Sign } from '../../lib/texts.ts';
import type { Chart, ChartKey, Planet } from '../natal/chart.ts';
import type { Nature } from '../reading/facts.ts';
import type { RetroPlanet } from '../events.ts';
import type { ReadingItem, Step } from '../reading/types.ts';
import type { RetroPhase } from './retro-report.ts';
import type { Period } from './transits.ts';

export interface ForecastItem extends Omit<ReadingItem, 'links'> {
  /** Рядок фактів над текстом: коли діє, який орб. */
  position?: string;
  planet?: ChartKey;
  point?: ChartKey;
  aspect?: AspectKey;
  nature?: Nature;
  house?: House;
  period?: Period;
  links?: ForecastLink[];
  /** Абзаци — рядки переліку. */
  list?: true;
}
/** Слова в тексті, що ведуть до іншого розділу, його пункту або до іншого прогнозу. */
export type ForecastLink = { text: string; section: string; item?: string } | { text: string; step: 'transits' | 'solar' | 'month' | 'retro' };
export interface ForecastSection {
  key: string;
  title: string;
  intro: string;
  items: ForecastItem[];
  /** Текст замість пунктів, коли їх немає. */
  empty?: string;
  links?: ForecastLink[];
}
/** Плитка вгорі прогнозу: підпис, значення й розділ, який вона відкриває. */
export interface Tile { label: string; text: string; section: string }
export interface Forecast { title: string; summary: string; sections: ForecastSection[]; glance: Tile[] }
export interface TransitForecast extends Forecast {
  date: string;
  dateText: string;
  /** Пояснення, чого немає без часу народження. */
  noTime: string;
}
export interface SolarForecast extends Forecast {
  /** «з 5 березня 2027 до 4 березня 2028». */
  period: string;
  /** Дні повернення Сонця за місцевим часом. */
  start: string;
  end: string;
  moment: string;
  placeNote: string;
  chart: Chart;
}
export interface MonthItem extends ForecastItem {
  kind: 'lunation' | 'station' | 'ingress' | 'transit';
  lunation?: 'new' | 'full';
  station?: 'retro' | 'direct';
}
export interface MonthForecast {
  title: string;
  /** Перший і останній день календаря. */
  start: string;
  end: string;
  dateText: string;
  noTime: string;
  days: { day: string; moonSign: Sign; moonHouse: House | null; moon: string; events: MonthItem[] }[];
}
export interface YearMonth extends ForecastItem {
  /** Перший і останній день. */
  start: string;
  end: string;
  past: boolean;
  now: boolean;
  /** Місяць без нових довгих транзитів і точних дат повільних планет. */
  quiet: boolean;
  /** Головна подія й усі точні дати коротко — для стрічки місяців. */
  headline: string;
  events: string[];
}
export interface YearForecast {
  title: string;
  /** «з 5 березня 2027 до 4 березня 2028». */
  period: string;
  place: string;
  intro: string;
  months: YearMonth[];
  /** Поточний місяць без зв'язків із соляром: зразок для безкоштовної версії. */
  sample: YearMonth;
  start: string;
  end: string;
  /** Асцендент соляра, його дім у карті народження й управитель року. */
  tone: { sign: Sign; house: House; ruler: Planet } | null;
  noTime: string;
}
export interface ProgressionForecast extends Forecast {
  date: string;
  dateText: string;
  accuracy: string;
  /** Мить, на яку береться небо прогресивної карти; без часу народження її немає. */
  sky: number | null;
}
export interface RetroItem {
  key: string;
  planet: RetroPlanet;
  title: string;
  /** Що з планетою на обрану дату; null — ні ретроградності, ні тіні. */
  state: { phase: RetroPhase; text: string } | null;
  /** Чотири дати циклу: тінь перед, розворот назад, розворот уперед, кінець тіні. */
  facts: string[];
  paragraphs: string[];
  steps: Step[];
  /** Відрізки на смузі року. */
  spans: { phase: RetroPhase; start: string; end: string; label: string }[];
}
export interface RetroCalendar {
  title: string;
  start: string;
  end: string;
  dateText: string;
  items: RetroItem[];
  /** Підписи смуги: перші дні місяців. */
  months: { day: string; label: string }[];
}
/** Картка панелі неба; у рядках **…** — виділене. */
export interface SkyBlock { key: 'sky' | 'day' | 'moon' | 'retro'; title: string; sub: string; lines: string[]; note?: string; links?: ForecastLink[] }
export interface SkyPanel {
  date: string;
  weekday: string;
  dayText: string;
  phase: string;
  moon: { longitude: number; text: string };
  sun: { longitude: number; text: string };
  thought: string;
  blocks: SkyBlock[];
  note: string;
  links: ForecastLink[];
}
export interface TodayCard {
  title: string;
  dayText: string;
  main: { label: string; text: string; tip: string };
  mood: { label: string; text: string };
  pace: { label: string; text: string };
  more: string;
  links: ForecastLink[];
  why: string[];
}
