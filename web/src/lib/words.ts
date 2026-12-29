/** Граматика двох мов: дати, тривалості, відмінювання. Самі тексти — у texts.ts. */
import type { Clock } from './dates.ts';
import { type House, type Lang, type PlanetKey, type Sign, texts } from './texts.ts';

const DAYS_IN_MONTH = 30.44;
const DAYS_IN_YEAR = 365.25;
const toHalf = (x: number) => Math.round(x * 2) / 2;

/** «один», «кілька», «багато»: 1 тиждень, 3 тижні, 5 тижнів. */
export function plural(n: number, one: string, few: string, many: string): string {
  if (n % 10 === 1 && n % 100 !== 11) return one;
  return n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 12 || n % 100 > 14) ? few : many;
}

export interface Words {
  /** «5 березня» / «March 5»; рік — лише коли він інший, ніж year. */
  day(date: Pick<Clock, 'day' | 'month' | 'year'>, year: number): string;
  /** «12° Лева» / «12° Leo»; градус відкидає частку. */
  place(longitude: number): string;
  number(x: number | string): string;
  /** Тривалість після «від» і «до». */
  span(days: number): string;
  years(years: number): string;
  /** Скільки триває ретроградність. */
  duration(days: number): string;
  periods(count: number): string;
  /** «1st»; в українській — просто число. */
  ordinal(n: number): string;
  /** Прийменник перед «7-му домі»: залежить від числа й назви планети. */
  inHouse(planet: PlanetKey, house: House): string;
  /** Милозвучність у реченнях, складених із частин. */
  smooth(text: string): string;
}

const SIGN_ORDER = Object.keys(texts('uk').sign.nom) as Sign[];
const signAt = (longitude: number) => SIGN_ORDER[Math.floor(longitude / 30) % 12]!;

const uk: Words = {
  day: ({ day, month, year }, base) => `${day} ${texts('uk').months[month - 1]}${year === base ? '' : ` ${year}`}`,
  place: (longitude) => `${Math.floor(longitude % 30)}° ${texts('uk').sign.gen[signAt(longitude)]}`,
  number: (x) => String(x).replace('.', ','),
  span(days) {
    if (days >= 730) {
      const years = toHalf(days / DAYS_IN_YEAR);
      return `${uk.number(years)} ${Number.isInteger(years) ? plural(years, 'року', 'років', 'років') : 'року'}`;
    }
    if (days < 56) {
      const weeks = Math.max(1, Math.round(days / 7));
      return `${weeks} ${weeks === 1 ? 'тижня' : 'тижнів'}`;
    }
    const months = toHalf(days / DAYS_IN_MONTH);
    return `${uk.number(months)} ${Number.isInteger(months) ? plural(months, 'місяця', 'місяців', 'місяців') : 'місяця'}`;
  },
  years(years) {
    const value = Math.round(years * 10) / 10;
    return `${uk.number(value)} ${Number.isInteger(value) ? plural(value, 'року', 'років', 'років') : 'року'}`;
  },
  duration(days) {
    if (days < 45) {
      const weeks = Math.max(1, Math.round(days / 7));
      return `${weeks} ${plural(weeks, 'тиждень', 'тижні', 'тижнів')}`;
    }
    const months = toHalf(days / DAYS_IN_MONTH);
    return `${uk.number(months)} ${Number.isInteger(months) ? plural(months, 'місяць', 'місяці', 'місяців') : 'місяця'}`;
  },
  periods: (count) => `${count} ${plural(count, 'період', 'періоди', 'періодів')}`,
  ordinal: String,
  inHouse: (planet, house) =>
    house === 8 ? 'у' : house === 11 || /[аеєиіїоуюя]$/.test(texts('uk').planet[planet]) ? 'в' : 'у',
  // після голосного — «в», а не «у»; перед в, ф і сполученнями св, тв, хв, льв лишається «у»
  smooth: (text) => text.replace(/(?<=[аеєиіїоуюя]) у (?=[^вфуВФУ\d])(?!(?:[сСтТхХдД]в|[лЛ]ьв|[сС]ф))/g, ' в '),
};

const s = (n: number) => (n === 1 ? '' : 's');
const en: Words = {
  day: ({ day, month, year }, base) => `${texts('en').months[month - 1]} ${day}${year === base ? '' : `, ${year}`}`,
  place: (longitude) => `${Math.floor(longitude % 30)}° ${texts('en').sign.nom[signAt(longitude)]}`,
  number: String,
  span(days) {
    if (days >= 730) return `${toHalf(days / DAYS_IN_YEAR)} years`;
    if (days >= 56) return en.duration(days);
    const weeks = Math.max(1, Math.round(days / 7));
    return `${weeks} week${s(weeks)}`;
  },
  years(years) {
    const value = Math.round(years * 10) / 10;
    return `${value} year${s(value)}`;
  },
  duration(days) {
    const weeks = Math.max(1, Math.round(days / 7));
    if (days < 45) return `${weeks} week${s(weeks)}`;
    const months = toHalf(days / DAYS_IN_MONTH);
    return `${months} month${s(months)}`;
  },
  periods: (count) => `${count} period${s(count)}`,
  ordinal: (n) => `${n}${['th', 'st', 'nd', 'rd'][n % 100 > 10 && n % 100 < 14 ? 0 : n % 10] ?? 'th'}`,
  inHouse: () => 'in the',
  smooth: (text) => text,
};

export const words = (lang: Lang): Words => (lang === 'uk' ? uk : en);
