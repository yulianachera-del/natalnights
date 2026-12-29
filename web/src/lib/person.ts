/** Дані народження: такими їх зберігає браузер і отримує сервер. */
import type { TimeChoice } from '../server/natal/birth-time.ts';
import type { Span } from '../server/natal/unknown-time.ts';
import { fill } from './text.ts';

export type { Span, TimeChoice };
export interface BirthPlace {
  lat: number;
  lng: number;
  /** Назва для підписів: така, як її ввели. */
  name: string;
  /** Місце за координатами, а не місто з бази. */
  custom?: true;
}
/** Час «ГГ:ХХ» або проміжок, коли точний невідомий. */
export interface Birth { date: string; time: string | Span; place: BirthPlace; zone?: TimeChoice }

export const FIRST_BIRTH = '1850-01-01';
export const LAST_BIRTH = '2100-12-31';
/** Плацидус, Кох, рівнодомна, цілі знаки, Регіомонтан, Кампанус. */
export const HOUSE_SYSTEMS = ['P', 'K', 'A', 'W', 'R', 'C'] as const;
export type HouseSystem = (typeof HOUSE_SYSTEMS)[number];

export interface TimeWords { UNKNOWN: string; BEFORE: string; AFTER: string; RANGE_VALUE: string }
/** «11:30», «час невідомий», «до 13:20», «між 06:00 і 11:59». */
export function timeText(time: string | Span, words: TimeWords): string {
  if (typeof time === 'string') return time;
  if (time.kind === 'day') return words.UNKNOWN;
  if (time.kind === 'range') return fill(words.RANGE_VALUE, time);
  return fill(time.kind === 'before' ? words.BEFORE : words.AFTER, time);
}
