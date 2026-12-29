/** Будова прогнозів, однакова для обох мов і всіх розділів. */
import type { AspectKey, House, Sign } from '../../lib/texts.ts';
import type { Chart, ChartKey } from '../natal/chart.ts';
import type { Nature } from '../reading/facts.ts';
import type { ReadingItem } from '../reading/types.ts';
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
}
/** Слова в тексті, що ведуть до іншого розділу або його пункту. */
export interface ForecastLink { text: string; section: string; item?: string }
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
