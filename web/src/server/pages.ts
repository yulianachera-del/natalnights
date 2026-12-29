/** Усі сторінки сайту: які вони є, їхні адреси обома мовами й назви в меню. */
import { ASPECT_ORDER, POINT_ORDER, RETRO_ORDER, PLANET_ORDER, SIGN_ELEMENT } from '../lib/astrology.ts';
import { glyph } from '../lib/glyphs.ts';
import {
  type AspectKey, type CalcKey, HOUSES, type House, LANGS, type Lang, type PlanetKey, type PointKey, type RetroKey, SIGNS,
  type Sign, type Texts, cap, fill, texts,
} from '../lib/texts.ts';
import { words } from '../lib/words.ts';
import { APP_URL, CALENDAR_YEARS, MENU_YEAR, SITE_URL } from './settings.ts';

export type Page =
  | { kind: 'home' | 'today' | 'syzygy' | 'privacy' | 'terms' | 'library' | 'retroIndex' }
  | { kind: 'calc'; body: CalcKey }
  | { kind: 'angle'; index: number }
  | { kind: 'moonCalendar' | 'mercury' | 'retro' | 'eclipses'; year: number }
  | { kind: 'sign'; sign: Sign }
  | { kind: 'planet'; planet: PlanetKey }
  | { kind: 'house'; house: House }
  | { kind: 'planetInHouse'; planet: PlanetKey; house: House }
  | { kind: 'houseInSign'; house: House; sign: Sign }
  | { kind: 'point'; point: PointKey }
  | { kind: 'aspect'; aspect: AspectKey }
  | { kind: 'retroPlanet'; planet: RetroKey };

const CALENDARS = { moonCalendar: 'MOONCAL', mercury: 'RETRO_MERCURY', retro: 'RETRO_ALL', eclipses: 'ECLIPSES' } as const;
const calendarText = (t: Texts, kind: keyof typeof CALENDARS) => t.seo[CALENDARS[kind]];

/** Адреса сторінки без похилих по краях: «biblioteka/znaky/oven», головна — «» або «en». */
export function slug(t: Texts, page: Page): string {
  const { seo, library, dirs, points } = t;
  const houseDir = (n: House) => fill(library.HOUSE_SLUG, { n });
  switch (page.kind) {
    case 'home': return t.home;
    case 'today': return seo.TODAY.slug;
    case 'syzygy': return seo.SYZYGY.slug;
    case 'privacy': case 'terms': return t.legal[page.kind].slug;
    case 'calc': return seo.CALCS[page.body].slug;
    case 'angle': return seo.ANGLES[page.index]!.slug;
    case 'moonCalendar': case 'mercury': case 'retro': case 'eclipses':
      return fill(calendarText(t, page.kind).slug, { year: page.year });
    case 'library': return library.SLUG;
    case 'sign': return `${library.SLUG}/${dirs.signs}/${library.SIGNS[page.sign].slug}`;
    case 'planet': return `${library.SLUG}/${dirs.planets}/${library.PLANETS[page.planet].slug}`;
    case 'house': return `${library.SLUG}/${dirs.houses}/${houseDir(page.house)}`;
    case 'planetInHouse': return `${slug(t, { kind: 'planet', planet: page.planet })}/${houseDir(page.house)}`;
    case 'houseInSign': return `${slug(t, { kind: 'house', house: page.house })}/${library.SIGNS[page.sign].slug}`;
    case 'point': return `${library.SLUG}/${dirs.points}/${points.POINTS[page.point].slug}`;
    case 'aspect': return `${library.SLUG}/${dirs.aspects}/${library.ASPECTS[page.aspect].slug}`;
    case 'retroIndex': return `${library.SLUG}/${library.RETRO_SLUG}`;
    case 'retroPlanet': return `${library.SLUG}/${library.RETRO_SLUG}/${library.RETRO_PLANETS[page.planet].slug}`;
  }
}

/** Посилання в межах сайту; anchor — розділ на сторінці. */
export function href(t: Texts, page: Page, anchor = ''): string {
  const path = slug(t, page);
  return (path ? `/${path}/` : '/') + (anchor && `#${anchor}`);
}
export const absolute = (path: string) => SITE_URL + path;
/** Застосунок мовою сторінки. */
export const appUrl = (t: Texts) => (t.lang === 'uk' ? APP_URL : `${APP_URL}${APP_URL.includes('?') ? '&' : '?'}lang=${t.lang}`);

/** Коротка назва сторінки: у меню, крихтах і посиланнях «попередній — наступний». */
export function pageName(t: Texts, page: Page): string {
  const { seo, library: L, points } = t;
  const w = words(t.lang);
  switch (page.kind) {
    case 'home': return seo.CRUMB_HOME;
    case 'today': return seo.TODAY.nav;
    case 'syzygy': return seo.SYZYGY.nav;
    case 'privacy': case 'terms': return t.legal[page.kind].title;
    case 'calc': return seo.CALCS[page.body].nav;
    case 'angle': return seo.ANGLES[page.index]!.nav;
    case 'moonCalendar': case 'mercury': case 'retro': case 'eclipses':
      return fill(calendarText(t, page.kind).nav, { year: page.year });
    case 'library': return L.MENU_TITLE;
    case 'sign': return t.sign.nom[page.sign];
    case 'planet': return t.planet[page.planet];
    case 'house': return fill(L.HOUSE_NAME, { n: page.house, nth: w.ordinal(page.house) });
    case 'planetInHouse':
      return fill(t.planetHouses.PH_H1, {
        planet: t.planet[page.planet], prep: w.inHouse(page.planet, page.house), n: page.house, nth: w.ordinal(page.house),
      });
    case 'houseInSign':
      return fill(t.houseSigns.HS_H1, { n: page.house, nth: w.ordinal(page.house), loc: t.sign.loc[page.sign] });
    case 'point': return points.POINTS[page.point].name;
    case 'aspect': return cap(t.aspect[page.aspect]);
    case 'retroIndex': return L.RETRO_BACK;
    case 'retroPlanet': return `${retroAdjective(t, page.planet)} ${t.planet[page.planet]}`;
  }
}
/** Сторінки між головною й цією — для крихт. */
export function parents(page: Page): Page[] {
  const library: Page = { kind: 'library' };
  switch (page.kind) {
    case 'sign': case 'planet': case 'house': case 'point': case 'aspect': case 'retroIndex': return [library];
    case 'planetInHouse': return [library, { kind: 'planet', planet: page.planet }];
    case 'houseInSign': return [library, { kind: 'house', house: page.house }];
    case 'retroPlanet': return [library, { kind: 'retroIndex' }];
    default: return [];
  }
}
export const retroAdjective = (t: Texts, planet: RetroKey) => t.library.RETRO_ADJ[planet === 'Venus' ? 'f' : 'm'];

const CALCS = Object.keys(texts('uk').seo.CALCS) as CalcKey[];
const calculators: Page[] = [
  ...CALCS.map((body): Page => ({ kind: 'calc', body })),
  ...texts('uk').seo.ANGLES.map((_, index): Page => ({ kind: 'angle', index })),
];
const calendarsOf = (year: number): Page[] =>
  (['moonCalendar', 'mercury', 'retro', 'eclipses'] as const).map((kind) => ({ kind, year }));

export const CALCULATORS = calculators;
export const MENU_CALENDARS: Page[] = [{ kind: 'today' }, { kind: 'syzygy' }, ...calendarsOf(MENU_YEAR)];
export const FOOTER_CALENDARS: Page[] = [{ kind: 'today' }, ...CALENDAR_YEARS.flatMap(calendarsOf)];

export interface MenuGroup { title: string; class?: string; items: { page: Page; label: string }[] }

export function calculatorMenu(t: Texts): MenuGroup[] {
  const named = (page: Page) => ({ page, label: pageName(t, page) });
  return [
    { title: t.seo.MENU_GROUP_CALCS, class: 'calc-grid', items: CALCULATORS.map(named) },
    { title: t.seo.MENU_GROUP_CALS, class: 'calc-grid', items: MENU_CALENDARS.map(named) },
  ];
}
export function libraryMenu(t: Texts): MenuGroup[] {
  const { library: L, points } = t;
  const named = (page: Page) => ({ page, label: pageName(t, page) });
  return [
    { title: L.GROUP_SIGNS, items: SIGNS.map((sign) => named({ kind: 'sign', sign })) },
    { title: L.GROUP_PLANETS, items: PLANET_ORDER.map((planet) => named({ kind: 'planet', planet })) },
    { title: points.GROUP, class: 'lib-grid-3', items: POINT_ORDER.map((point) => ({
      page: { kind: 'point', point }, label: points.POINTS[point].menu ?? points.POINTS[point].name })) },
    { title: L.GROUP_HOUSES, items: HOUSES.map((house) => named({ kind: 'house', house })) },
    { title: L.GROUP_ASPECTS, class: 'lib-grid-asp', items: ASPECT_ORDER.map((aspect) => named({ kind: 'aspect', aspect })) },
    { title: L.GROUP_RETRO, class: 'lib-grid-retro', items: [
      { page: { kind: 'retroIndex' }, label: L.RETRO_MENU_ALL },
      ...RETRO_ORDER.map((planet) => ({ page: { kind: 'retroPlanet', planet } as const, label: t.planet[planet] }))] },
  ];
}

/** Значок плитки в меню і її колір. */
export function mark(page: Page): { mark: string; tone: string } {
  switch (page.kind) {
    case 'sign': return { mark: glyph(page.sign), tone: SIGN_ELEMENT[page.sign] };
    case 'planet': return { mark: glyph(page.planet), tone: 'planet' };
    case 'house': return { mark: String(page.house), tone: 'house' };
    case 'aspect': return { mark: glyph(page.aspect), tone: 'aspect' };
    case 'point': return { mark: glyph(page.point), tone: 'point' };
    case 'retroIndex': return { mark: '℞', tone: 'retro' };
    case 'retroPlanet': return { mark: `${glyph(page.planet)}℞`, tone: 'retro' };
    case 'calc': return { mark: glyph(page.body), tone: 'calc' };
    case 'angle': return { mark: glyph(([ 'Ascendant', 'Medium_Coeli', 'Descendant' ] as const)[page.index]!), tone: 'calc' };
    case 'today': return { mark: glyph('phase'), tone: 'cal' };
    case 'syzygy': return { mark: glyph('full'), tone: 'cal' };
    case 'moonCalendar': return { mark: glyph('crescent'), tone: 'cal' };
    case 'mercury': case 'retro': return { mark: glyph('retro'), tone: 'cal' };
    case 'eclipses': return { mark: glyph('eclipse'), tone: 'cal' };
    default: throw new Error(`Сторінки «${page.kind}» немає серед плиток меню`);
  }
}

const PAGES: Page[] = [
  { kind: 'home' }, ...calculators, { kind: 'today' }, { kind: 'syzygy' }, { kind: 'library' },
  ...SIGNS.map((sign): Page => ({ kind: 'sign', sign })),
  ...PLANET_ORDER.map((planet): Page => ({ kind: 'planet', planet })),
  ...HOUSES.map((house): Page => ({ kind: 'house', house })),
  ...PLANET_ORDER.flatMap((planet) => HOUSES.map((house): Page => ({ kind: 'planetInHouse', planet, house }))),
  ...HOUSES.flatMap((house) => SIGNS.map((sign): Page => ({ kind: 'houseInSign', house, sign }))),
  ...ASPECT_ORDER.map((aspect): Page => ({ kind: 'aspect', aspect })),
  { kind: 'retroIndex' }, ...RETRO_ORDER.map((planet): Page => ({ kind: 'retroPlanet', planet })),
  ...POINT_ORDER.map((point): Page => ({ kind: 'point', point })),
  ...CALENDAR_YEARS.flatMap(calendarsOf), { kind: 'privacy' }, { kind: 'terms' },
];
export const allPages = (): { lang: Lang; page: Page }[] =>
  LANGS.flatMap(({ code }) => PAGES.map((page) => ({ lang: code, page })));
