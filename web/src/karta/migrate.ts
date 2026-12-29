/** Дані зі старого сайту: карти, розрахунки, обране й налаштування. Старі записи лишаються на місці. */
import { type Birth, type BirthPlace, HOUSE_SYSTEMS, type TimeChoice, type TimeWords } from '../lib/person.ts';
import type { Lang } from '../lib/text.ts';
import { parseCoordinates } from '../server/natal/coordinates.ts';
import type { FoundPlace } from '../server/karta/places.ts';
import { type Calc, type Favorite, SETTINGS, type SavedChart, type Settings, WHEEL_THEMES, calcs, charts, favorites, newId, settings, shortDate } from './saved.ts';
import { readJson } from './stored.ts';

type Fields = Record<string, unknown>;
export type FindPlaces = (query: string, lang: Lang) => Promise<FoundPlace[]>;
export interface OldData { history?: unknown; calcs?: unknown; favorites?: unknown; settings?: unknown }

const rows = (raw: unknown): Fields[] => (Array.isArray(raw) ? raw.filter((x): x is Fields => typeof x === 'object' && x !== null) : []);
const fields = (x: unknown) => (typeof x === 'object' && x !== null ? x : {}) as Fields;
const text = (x: unknown) => (typeof x === 'string' ? x : '');
const number = (x: unknown) => (typeof x === 'number' && Number.isFinite(x) ? x : undefined);

/** Старий сайт записував приблизний час словами, і завжди українською. */
const WORDS: TimeWords = { UNKNOWN: 'час невідомий', BEFORE: 'до {time}', AFTER: 'після {time}', RANGE_VALUE: 'між {start} і {end}' };
function timeOf(saved: string): Birth['time'] | null {
  if (/^\d\d:\d\d$/.test(saved)) return saved;
  if (saved === WORDS.UNKNOWN) return { kind: 'day' };
  const found = (template: string) => new RegExp(`^${template.replace(/\{\w+\}/g, '(\\d\\d:\\d\\d)')}$`).exec(saved);
  const range = found(WORDS.RANGE_VALUE);
  if (range) return { kind: 'range', start: range[1]!, end: range[2]! };
  const before = found(WORDS.BEFORE);
  if (before) return { kind: 'before', time: before[1]! };
  const after = found(WORDS.AFTER);
  return after ? { kind: 'after', time: after[1]! } : null;
}

/** Старі записи зберігали напис «Київ, Україна (50.45, 30.52)», а не саме місто. */
async function placeOf(row: Fields, find: FindPlaces): Promise<BirthPlace | null> {
  if (row.place_mode === 'Координати вручну') {
    const at = parseCoordinates(text(row.coords));
    return 'error' in at ? null : { ...at, name: text(row.place_label) || text(row.coords), custom: true };
  }
  const name = text(row.query);
  const near = /\((-?[\d.]+), (-?[\d.]+)\)$/.exec(text(row.city_label));
  const all = await find(name, 'uk').catch(() => []);
  const [lat, lng] = [Number(near?.[1]), Number(near?.[2])];
  const city = near ? all.find((x) => Math.abs(x.lat - lat) < .006 && Math.abs(x.lng - lng) < .006) : all[0];
  if (city) return { lat: city.lat, lng: city.lng, name };
  return near ? { lat, lng, name, custom: true } : null;
}

const oldLabel = (row: Fields) => {
  const place = row.place_mode === 'Місто з бази' ? row.query : row.place_label || row.coords;
  return `${text(row.name)} · ${shortDate(text(row.date))} ${text(row.time)} · ${text(place)}`;
};
/** Старий сайт рахував номер карти з її підпису: посилання «?c=…» мають працювати й далі. */
async function idOf(label: string): Promise<string> {
  if (!globalThis.crypto?.subtle) return newId();
  const hash = await crypto.subtle.digest('SHA-1', new TextEncoder().encode(label));
  return [...new Uint8Array(hash)].map((x) => x.toString(16).padStart(2, '0')).join('').slice(0, 10);
}

/** Так старий сайт записував карту без імені. */
const NO_NAME = 'Без імені';
const placeIn = (raw: unknown, name = ''): BirthPlace | undefined => {
  const { lat, lng, ...city } = fields(raw);
  const at = { lat: number(lat), lng: number(lng) };
  return at.lat === undefined || at.lng === undefined ? undefined : { lat: at.lat, lng: at.lng, name: text(city.name) || text(city.display) || name };
};
const KINDS: readonly string[] = ['transits', 'month', 'retro', 'year', 'synastry'] satisfies Calc['kind'][];
const OLD_HOUSES = ['Плацидус', 'Кох', 'Рівнодомна (Equal)', 'Цілі знаки (Whole Sign)', 'Регіомонтан', 'Кампанус'];

export async function convert(old: OldData, find: FindPlaces) {
  const byLabel = new Map<string, string>();
  const people = await Promise.all(rows(old.history).map(async (row): Promise<SavedChart | null> => {
    const time = timeOf(text(row.time));
    const place = await placeOf(row, find);
    if (!time || !place) return null;
    const label = oldLabel(row);
    const id = await idOf(label);
    byLabel.set(label, id);
    const zone = fields(row.tz) as TimeChoice;       // хибні значення відсіює сервер
    return {
      id, name: text(row.name) === NO_NAME ? '' : text(row.name), ...(typeof row.name_gen === 'string' && { genitive: row.name_gen }),
      birth: { date: text(row.date), time, place, ...(Object.keys(zone).length > 0 && { zone }) },
    };
  }));
  const chartOf = (label: unknown) => byLabel.get(text(label));
  /** Розрахунки й обране карт, яких уже немає, не переносимо. */
  const known = <T>(raw: unknown, one: (row: Fields, chart: string, other: string | undefined) => T | null): T[] => rows(raw).flatMap((row) => {
    const chart = chartOf(row.chart);
    const other = chartOf(fields(row.ctx ?? row).other);
    const made = chart && (row.kind !== 'synastry' || other) ? one(row, chart, other) : null;
    return made ? [made] : [];
  });
  const { house_system, wheel_theme, wheel_lang, short_default } = fields(old.settings);
  return {
    charts: people.filter((x) => x !== null),
    calcs: known(old.calcs, (row, chart, other): Calc | null => {
      if (!KINDS.includes(text(row.kind))) return null;
      const kind = row.kind as Calc['kind'];
      if (kind === 'synastry') return { id: newId(), chart, kind, other: other! };
      const place = kind === 'year' ? placeIn(row.city, text(row.place)) : undefined;
      return { id: newId(), chart, kind, day: text(row.day), ...(place && { place }), ...(row.years ? { years: text(row.years) } : {}) };
    }),
    favorites: known(old.favorites, (row, chart, other): Favorite => {
      const ctx = fields(row.ctx);
      const place = placeIn(ctx.city ?? ctx);
      return {
        id: newId(), chart, view: text(row.kind), section: text(row.section), title: text(row.title), excerpt: text(row.excerpt),
        context: { ...(ctx.day ? { day: text(ctx.day) } : {}), ...(number(ctx.year) && { year: number(ctx.year)! }), ...(place && { place }), ...(other && { other }) },
      };
    }),
    settings: {
      houses: HOUSE_SYSTEMS[OLD_HOUSES.indexOf(text(house_system))] ?? SETTINGS.houses, wheel: WHEEL_THEMES.find((x) => x === wheel_theme) ?? SETTINGS.wheel,
      wheelLang: wheel_lang === 'EN' ? 'en' : 'uk', short: short_default === true,
    } satisfies Settings,
  };
}

const OLD = 'zirnyk:';
const isNew = () => ![charts, calcs, favorites, settings].some((x) => x.isSaved());
/** Чи є що переносити: людина користувалася старим сайтом, а на новому ще нічого не зберегла. */
export const canMigrate = () => isNew() && ['history', 'settings'].some((name) => readJson(OLD + name) !== null);
export async function migrate(find: FindPlaces) {
  const read = (name: string) => readJson(OLD + name);
  const found = await convert({ history: read('history'), calcs: read('calcs'), favorites: read('favorites'), settings: read('settings') }, find);
  if (!isNew()) return;
  settings.set(found.settings);
  charts.set(found.charts);
  calcs.set(found.calcs);
  favorites.set(found.favorites);
}
