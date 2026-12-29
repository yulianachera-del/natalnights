/**
 * Налаштування збірки зі змінних середовища ZIRNYK_…: їх запам'ятовує astro.config.mjs. Тож сторінка, яку складає сервер,
 * має ту саму адресу сайту й ті самі календарі в меню, що й готові сторінки, з якими би змінними його не запустили.
 */
import { kyivDate } from '../lib/dates.ts';

declare const BUILD_ENV: Record<string, string>;
const env = typeof BUILD_ENV === 'undefined' ? process.env : BUILD_ENV;       // поза збіркою (тести) — без astro.config

export const PLACEHOLDER_SITE = 'https://zirnyk.example';
export const SITE_URL = (env.ZIRNYK_SITE_URL ?? PLACEHOLDER_SITE).replace(/\/+$/, '');
export const APP_PATH = '/karta/';
export const APP_URL = env.ZIRNYK_APP_URL ?? APP_PATH;
export const SOURCE_URL = 'https://github.com/yulianachera-del/natalnights';     // вимога AGPL: посилання на код

/** День збирання; ZIRNYK_TODAY — щоб зібрати сайт таким, яким він був іншого дня. */
export const TODAY = env.ZIRNYK_TODAY ?? kyivDate(Date.now());
const [year, month] = TODAY.split('-').map(Number) as [number, number];
const FIRST_CALENDAR = 2026;                // старі календарі не прибираємо
export const CALENDAR_YEARS = Array.from({ length: year + 2 - FIRST_CALENDAR }, (_, i) => FIRST_CALENDAR + i);
export const IS_DECEMBER = month === 12;
/** Рік, на який ведуть меню й посилання: у грудні — вже наступний. */
export const MENU_YEAR = year + (IS_DECEMBER ? 1 : 0);

function checked(name: string, shape: RegExp, hint: string): string {
  const value = (env[name] ?? '').trim();
  if (value && !shape.test(value)) throw new Error(`${name} — ${hint}, а задано: ${value}`);
  return value;
}
/** Google AdSense: доки номера видавця немає, на сайті немає ні реклами, ні сторонніх скриптів. */
export const AD_CLIENT = checked('ZIRNYK_ADSENSE_CLIENT', /^ca-pub-\d{16}$/, 'це ca-pub- і 16 цифр');
export const AD_SLOT = AD_CLIENT && checked('ZIRNYK_ADSENSE_SLOT', /^\d{6,12}$/, 'це лише цифри');
