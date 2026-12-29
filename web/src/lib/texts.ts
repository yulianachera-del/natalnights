/** Тексти сторінок двома мовами. Відмінності між мовами зведено тут і в words.ts: решта коду мови не розрізняє. */
import enHouseSigns from '../texts/en/library_house_signs.json' with { type: 'json' };
import enHouses from '../texts/en/library_houses.json' with { type: 'json' };
import enLegal from '../texts/en/legal.json' with { type: 'json' };
import enLibrary from '../texts/en/library.json' with { type: 'json' };
import enPoints from '../texts/en/library_points.json' with { type: 'json' };
import enSeo from '../texts/en/seo.json' with { type: 'json' };
import enSigns from '../texts/en/signs.json' with { type: 'json' };
import ukCore from '../texts/uk/core.json' with { type: 'json' };
import ukHouseSigns from '../texts/uk/library_house_signs.json' with { type: 'json' };
import ukHouses from '../texts/uk/library_houses.json' with { type: 'json' };
import ukLegal from '../texts/uk/legal.json' with { type: 'json' };
import ukLibrary from '../texts/uk/library.json' with { type: 'json' };
import ukNames from '../texts/uk/names.json' with { type: 'json' };
import ukPoints from '../texts/uk/library_points.json' with { type: 'json' };
import ukRetro from '../texts/uk/retro.json' with { type: 'json' };
import ukSeo from '../texts/uk/seo.json' with { type: 'json' };
import ukMoons from '../texts/uk/points.json' with { type: 'json' };

export type Lang = 'uk' | 'en';
export const LANGS = [
  { code: 'uk', short: 'UA', name: 'Українська' },
  { code: 'en', short: 'EN', name: 'English' },
] as const;

export const SIGNS = ['Ari', 'Tau', 'Gem', 'Can', 'Leo', 'Vir', 'Lib', 'Sco', 'Sag', 'Cap', 'Aqu', 'Pis'] as const;
export type Sign = (typeof SIGNS)[number];
export const HOUSES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] as const;
export type House = (typeof HOUSES)[number];
export type PlanetKey = keyof typeof ukLibrary.PLANETS;
export type PointKey = keyof typeof ukPoints.POINTS;
export type AspectKey = keyof typeof ukLibrary.ASPECTS;
export type RetroKey = keyof typeof ukLibrary.RETRO_PLANETS;
export type CalcKey = keyof typeof ukSeo.CALCS;

export type Dict<T = string> = Record<string, T>;
type BySign = Record<Sign, string>;
type Faq = [string, string][];

export interface CalendarText {
  slug: string; title: string; h1: string; description: string; nav: string; lead: string; faq: Faq;
}
export interface CalcText extends CalendarText {
  planet: string; list_title: string; south?: string;
  dates_title?: string; dates_note?: string; dates_head?: string[];
}
export interface AngleText extends CalendarText {
  key: 'Asc' | 'MC' | 'Dsc'; point: string; how_title: string; how: string; list_title: string; item: string; more: string;
  ic?: { title: string; lead: string; more: string; result: string; list_title: string };
}

/** Однакова будова текстів для обох мов; типи полів — з української. */
type Library = Omit<typeof ukLibrary, 'SIGNS' | 'PLANETS' | 'ASPECTS' | 'RETRO_PLANETS' | 'PLANET_IN_SIGN'
  | 'PLANET_IN_HOUSE' | 'HOUSE_IN_SIGN' | 'HOUSES' | 'RETRO_SECTIONS' | 'RULERS_TRAD' | 'JOY'> & {
  SIGNS: Record<Sign, { slug: string; dates: string; element: string; cross: string; keywords: string; essence: string; myth: string[] }>;
  PLANETS: Record<PlanetKey, { slug: string; influence: string; about: string; facts: string[] }>;
  ASPECTS: Record<AspectKey, {
    slug: string; kind: string; nick: string; keywords: string; essence: string; how: string; plus: string; minus: string; facts: string[];
  }>;
  RETRO_PLANETS: Record<RetroKey, {
    slug: string; nick: string; keywords: string; essence: string; how: string; plus: string; minus: string; facts: string[];
  }>;
  PLANET_IN_SIGN: Record<PlanetKey, Record<Sign, Position>>;
  PLANET_IN_HOUSE: Record<PlanetKey, Record<House, Position>>;
  HOUSE_IN_SIGN: Record<House, Record<Sign, { text: string; feature: string }>>;
  HOUSES: Record<House, { nick: string; spheres: string; text: string }>;
  RETRO_SECTIONS: [string, string][];
  RULERS_TRAD: Partial<Record<Sign, PlanetKey>>;
  JOY: Partial<Record<PlanetKey, number>>;
};
export interface Position { how: string; plus: string; minus: string }
type PlanetHouses = Omit<typeof ukHouses, 'PH' | 'PH_PREP'> & {
  /** Суть, як це в житті, зрілий прояв, що допомагає. */
  PH: Record<PlanetKey, Record<House, [string, string[], string, string[]]>>;
};
type HouseSigns = Omit<typeof ukHouseSigns, 'HS' | 'MYTH' | 'HOUSE_HISTORY'> & {
  /** Суть, як це в житті, що допомагає. */
  HS: Record<House, Record<Sign, [string, string[], string[]]>>;
  MYTH: Dict;
  HOUSE_HISTORY: Partial<Record<House, string>>;
};
type Points = Omit<typeof ukPoints, 'POINTS'> & {
  POINTS: Record<PointKey, {
    slug: string; name: string; mark: string; nick: string; keywords: string; lead: string; menu?: string;
    sections: [string, (string | string[])[]][]; chart: string[];
  }>;
};
type Seo = Omit<typeof ukSeo, 'CALCS' | 'ANGLES' | 'ASC' | 'MC' | 'DSC' | 'NAV' | 'MENU_MARKS' | 'CARD_BLURB' | 'ZONES'
  | 'ECLIPSE_TYPE' | 'ECLIPSE_FIG_KIND' | 'CHANGE' | 'RETRO_COUNT'> & {
  CALCS: Record<CalcKey, CalcText>;
  ANGLES: AngleText[];
  MENU_MARKS: Dict; CARD_BLURB: Dict; ZONES: [string, string][];
  ECLIPSE_TYPE: Dict; ECLIPSE_FIG_KIND: Dict; CHANGE: Record<CalcKey, string>; RETRO_COUNT: Dict;
};
/** Розділ «Ретроградні планети»: назви й опис для кожної планети. */
interface RetroTexts {
  NAME: Record<RetroKey, string>; FREQ: Record<RetroKey, string>; GOOD: Record<RetroKey, string>; CAREFUL: Record<RetroKey, string>;
  SHADOW_ABOUT: string; GOOD_LABEL: string; CAREFUL_LABEL: string;
}
interface LegalPage { slug: string; title: string; description: string }

export interface Texts {
  lang: Lang;
  locale: string; ogLocale: string; currency: string;
  /** Адреса головної цієї мови: "" або "en". */
  home: string;
  labels: {
    language: string; breadcrumbs: string; theme: string; light: string; dark: string; faq: string; ad: string;
    traditionally: string; inHouse: string; houseLink: string; dignity: Dict;
  };
  /** Калькулятор одразу обирає часовий пояс пристрою (англійська: відвідувачі з будь-яких країн). */
  pickLocalZone: boolean;
  /** Часовий пояс дат на сторінках. */
  zone: 'Europe/Kiev' | 'UTC';
  sign: { nom: BySign; gen: BySign; loc: BySign };
  planet: Record<PlanetKey, string>;
  aspect: Record<AspectKey, string>;
  months: string[];
  phases: string[]; phaseMood: string[]; moonMood: BySign;
  countries: Dict;
  dirs: { signs: string; planets: string; houses: string; aspects: string; points: string };
  seo: Seo;
  library: Library;
  planetHouses: PlanetHouses;
  houseSigns: HouseSigns;
  points: Points;
  retro: RetroTexts;
  /** Тлумачення знаків для калькуляторів і молодиків: SUN_IN, ASC_IN, NEW_MOON, … */
  signTexts: Dict<BySign>;
  moons: { NEW_FACT: string; FULL_FACT: string; FULL_LEAD: string; NEW_MOON: Record<Sign, [string, string]>; FULL_MOON: Record<Sign, [string, string]> };
  legal: { plain: { privacy: string; terms: string }; ads: { privacy: string; terms: string }; privacy: LegalPage; terms: LegalPage };
  og: { siteLine: string; calcLine: string; kicker: string; button: string; tagline: string; altSite: string };
}

const form = (index: number) =>
  Object.fromEntries(SIGNS.map((s) => [s, ukNames.SIGN_FORMS[s][index]!])) as BySign;
const as = <T>(value: unknown) => value as T;

const uk: Texts = {
  lang: 'uk', locale: 'uk-UA', ogLocale: 'uk_UA', currency: 'UAH', home: '',
  labels: {
    language: 'Мова', breadcrumbs: 'Навігація', theme: 'Тема сайту', light: 'Світла тема', dark: 'Темна тема',
    faq: 'Часті запитання', ad: 'Реклама', traditionally: 'традиційно', inHouse: 'у {n}-му домі', houseLink: '{n}-му домі',
    dignity: { обитель: 'Обитель', екзальтація: 'Екзальтація', вигнання: 'Вигнання', падіння: 'Падіння' },
  },
  pickLocalZone: false,
  zone: 'Europe/Kiev',
  sign: { nom: form(0), gen: form(2), loc: ukNames.SIGN_LOC },
  planet: ukNames.PLANET,
  aspect: ukNames.ASPECT,
  months: ukNames.MONTHS_GEN,
  phases: ukNames.PHASES, phaseMood: ukNames.PHASE_MOOD, moonMood: ukNames.MOON_MOOD,
  countries: ukNames.COUNTRY,
  dirs: { signs: 'znaky', planets: 'planety', houses: 'domy', aspects: 'aspekty', points: 'tochky' },
  seo: as(ukSeo), library: as(ukLibrary), planetHouses: as(ukHouses), houseSigns: as(ukHouseSigns), points: as(ukPoints),
  retro: ukRetro,
  signTexts: as({ ...ukCore, ...ukMoons }), moons: as(ukMoons),
  legal: ukLegal,
  og: {
    siteLine: 'Побудуйте свою карту — безкоштовно й без реєстрації',
    calcLine: 'Дізнайтеся за хвилину — і побудуйте повну карту', kicker: 'Калькулятор', button: 'Побудувати карту →',
    tagline: 'тлумачення натальної карти', altSite: 'натальна карта з тлумаченням українською',
  },
};

const en: Texts = {
  lang: 'en', locale: 'en-US', ogLocale: enSeo.OG_LOCALE, currency: enSeo.CURRENCY, home: enSeo.HOME_SLUG,
  labels: {
    language: enSeo.LANG_LABEL, breadcrumbs: enSeo.CRUMB_LABEL, theme: enSeo.THEME_GROUP, light: enSeo.THEME_LABELS.light,
    dark: enSeo.THEME_LABELS.dark, faq: enSeo.FAQ_TITLE, ad: enSeo.ADS_LABEL, traditionally: enLibrary.TRADITIONALLY,
    inHouse: enLibrary.IN_HOUSE_LINE, houseLink: enLibrary.HOUSE_LOC_LINK, dignity: enLibrary.DIGNITY_LABEL,
  },
  pickLocalZone: true,
  zone: 'UTC',
  sign: { nom: enSeo.SIGN_NOM, gen: enSeo.SIGN_NOM, loc: enSeo.SIGN_LOC },
  planet: enLibrary.PLANET_NAME,
  aspect: enLibrary.ASPECT_NAME,
  months: enSeo.MONTHS_NOM,
  phases: enSeo.PHASES, phaseMood: enSeo.PHASE_MOOD, moonMood: enSeo.MOON_MOOD,
  countries: {},
  dirs: {
    signs: enLibrary.SIGN_SLUG, planets: enLibrary.PLANET_SLUG, houses: enLibrary.HOUSE_DIR, aspects: enLibrary.ASPECT_DIR,
    points: enPoints.DIR,
  },
  seo: as(enSeo), library: as(enLibrary), planetHouses: as(enHouses), houseSigns: as(enHouseSigns), points: as(enPoints),
  retro: {
    NAME: enSeo.RETRO_NAME, FREQ: enSeo.RETRO_FREQ, GOOD: enSeo.RETRO_GOOD, CAREFUL: enSeo.RETRO_CAREFUL,
    SHADOW_ABOUT: enSeo.RETRO_SHADOW_ABOUT, GOOD_LABEL: enSeo.RETRO_GOOD_LABEL, CAREFUL_LABEL: enSeo.RETRO_CAREFUL_LABEL,
  },
  signTexts: as(enSigns), moons: as(enSigns),
  legal: enLegal,
  og: {
    siteLine: enSeo.OG_SITE_LINE, calcLine: enSeo.OG_CALC_LINE, kicker: enSeo.OG_CALC_KICKER, button: enSeo.OG_BUTTON,
    tagline: enSeo.OG_TAGLINE, altSite: enSeo.OG_ALT_SITE,
  },
};

const TEXTS: Record<Lang, Texts> = { uk, en };
export const texts = (lang: Lang): Texts => TEXTS[lang];

/** Підставляє значення в шаблон: fill('{name} у {n}-му домі', { name, n }). */
export function fill(template: string, values: Record<string, string | number>): string {
  return template.replace(/\{(\w+)\}/g, (whole, key: string) => (key in values ? String(values[key]) : whole));
}

/** Перша літера велика. */
export const cap = (text: string) => text.slice(0, 1).toUpperCase() + text.slice(1);
