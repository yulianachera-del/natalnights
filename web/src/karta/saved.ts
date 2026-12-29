/** Карти, розрахунки, обране й налаштування відвідувача — лише в його браузері. */
import { isDate } from '../lib/dates.ts';
import { type Birth, type BirthPlace, HOUSE_SYSTEMS, type HouseSystem, type TimeWords, timeText } from '../lib/person.ts';
import { LANGS, type Lang } from '../lib/text.ts';
import type { WheelTheme } from '../wheel/themes.ts';
import { stored } from './stored.ts';

export interface SavedChart {
  id: string;
  /** Порожнє — людина його не вказала. */
  name: string;
  /** Ім'я у формі «кого?»; порожнє — людина його стерла, тож не вгадуємо. */
  genitive?: string;
  birth: Birth;
}
export type CalcKind = 'transits' | 'month' | 'retro' | 'year' | 'synastry';
/** Порахований прогноз: щоб відкрити його знову. */
export interface Calc { id: string; chart: string; kind: CalcKind; day?: string; place?: BirthPlace; years?: string; other?: string }
/** Умови прогнозу, у якому є пункт: інша дата — інший пункт. */
export interface Context { day?: string; year?: number; place?: BirthPlace; other?: string }
export interface Favorite {
  id: string;
  chart: string;
  view: string;
  /** Ключ пункту; у записів зі старого сайту його немає, пункт шукаємо за назвою. */
  item?: string;
  context: Context;
  section: string;
  title: string;
  excerpt: string;
}
export const WHEEL_THEMES = ['site', 'classic', 'dark', 'black-and-white'] as const satisfies WheelTheme[];
export interface Settings { houses: HouseSystem; wheel: WheelTheme; wheelLang: Lang; short: boolean }

export const CHART_LIMIT = 20;
const CALC_LIMIT = 30;
const FAVORITE_LIMIT = 200;

const isObject = (x: unknown): x is Record<string, unknown> => typeof x === 'object' && x !== null;
const list = <T>(isOne: (x: Record<string, unknown>) => boolean) => (raw: unknown) => (Array.isArray(raw) ? raw.filter((x) => isObject(x) && isOne(x)) : []) as T[];
const isBirth = (x: unknown) => isObject(x) && typeof x.date === 'string' && isDate(x.date) && (typeof x.time === 'string' || isObject(x.time))
  && isObject(x.place) && typeof x.place.lat === 'number' && typeof x.place.lng === 'number' && typeof x.place.name === 'string';
const oneOf = <T>(all: readonly T[], value: unknown, fallback: T) => (all.includes(value as T) ? (value as T) : fallback);

export const SETTINGS: Settings = { houses: 'P', wheel: 'site', wheelLang: 'uk', short: false };
export const charts = stored<SavedChart[]>('charts', [], list((x) => typeof x.id === 'string' && typeof x.name === 'string' && isBirth(x.birth)));
export const calcs = stored<Calc[]>('calcs', [], list((x) => typeof x.id === 'string' && typeof x.chart === 'string' && typeof x.kind === 'string'));
export const favorites = stored<Favorite[]>('favorites', [], list((x) => typeof x.id === 'string' && typeof x.view === 'string' && typeof x.title === 'string' && isObject(x.context)));
export const settings = stored<Settings>('settings', SETTINGS, (raw) => {
  const x = isObject(raw) ? raw : {};
  return {
    houses: oneOf(HOUSE_SYSTEMS, x.houses, SETTINGS.houses), wheel: oneOf(WHEEL_THEMES, x.wheel, SETTINGS.wheel),
    wheelLang: oneOf(LANGS.map(({ code }) => code), x.wheelLang, SETTINGS.wheelLang), short: x.short === true,
  };
});

export const newId = () => crypto.getRandomValues(new Uint32Array(2)).reduce((id, x) => id + x.toString(36), '');
/** «05.03.1990». */
export const shortDate = (date: string) => date.split('-').reverse().join('.');
/** «Олена · 05.03.1990 11:30 · Київ». */
export const chartLabel = ({ name, birth }: Pick<SavedChart, 'name' | 'birth'>, { form, noTime }: { form: { noName: string }; noTime: TimeWords }) =>
  `${name || form.noName} · ${shortDate(birth.date)} ${timeText(birth.time, noTime)} · ${birth.place.name}`;

/** Ім'я; якщо імена збігаються — ще й дата, якщо й дата — повний підпис. */
export function shortNames(all: SavedChart[], ui: Parameters<typeof chartLabel>[1]): string[] {
  const names = all.map(({ name }) => name || ui.form.noName);
  const dated = all.map(({ birth }, i) => `${names[i]} · ${shortDate(birth.date)}`);
  const isOnly = (list: string[], i: number) => list.filter((x) => x === list[i]).length === 1;
  return all.map((x, i) => (isOnly(names, i) ? names[i]! : isOnly(dated, i) ? dated[i]! : chartLabel(x, ui)));
}

/** Порядок полів однаковий: дані складає той самий код. */
const same = (a: unknown, b: unknown) => JSON.stringify(a) === JSON.stringify(b);
const isTwin = (a: SavedChart, b: Omit<SavedChart, 'id'>) => a.name === b.name && same(a.birth, b.birth);

/** Зайві — найдавніші; keep не витісняємо. */
function trimmed(all: SavedChart[], keep?: string): SavedChart[] {
  const left = [...all];
  while (left.length > CHART_LIMIT) {
    const last = left.findLastIndex((x, i) => i > 0 && x.id !== keep);
    left.splice(last, 1);
  }
  return left;
}
/** Карти, які зникнуть зі списку, якщо зберегти ще одну. */
export function wouldDrop(chart: Omit<SavedChart, 'id'>, keep?: string): SavedChart[] {
  const all = charts.get();
  if (all.some((x) => isTwin(x, chart))) return [];
  const left = trimmed([{ ...chart, id: '' }, ...all], keep);
  return all.filter((x) => !left.includes(x));
}
/** Зберігає карту першою в списку; карту з тими самими даними не дублює. */
export function saveChart(chart: Omit<SavedChart, 'id'> & { id?: string }, keep?: string): SavedChart {
  const all = charts.get();
  const twin = all.find((x) => x.id === chart.id) ?? all.find((x) => isTwin(x, chart));
  const saved: SavedChart = { ...twin, ...chart, id: twin?.id ?? chart.id ?? newId() };
  charts.set(trimmed([saved, ...all.filter((x) => x !== twin)], keep));
  return saved;
}
/** Змінює карту на її місці в списку. */
export const editChart = (id: string, change: Partial<SavedChart>) => charts.set(charts.get().map((x) => (x.id === id ? { ...x, ...change } : x)));
export function removeChart(id: string) {
  charts.set(charts.get().filter((x) => x.id !== id));
  calcs.set(calcs.get().filter((x) => x.chart !== id && x.other !== id));
  favorites.set(favorites.get().filter((x) => x.chart !== id && x.context.other !== id));
}
export function clearCharts() {
  charts.set([]);
  calcs.set([]);
  favorites.set([]);
}

export function saveCalc(calc: Omit<Calc, 'id'>) {
  const { years: _, ...key } = calc;
  const rest = calcs.get().filter(({ id: __, years: ___, ...x }) => !same(Object.entries(x).sort(), Object.entries(key).sort()));
  calcs.set([{ ...calc, id: newId() }, ...rest].slice(0, CALC_LIMIT));
}

/** «transits.today» → «transits»; розділи тлумачення — одне ціле. */
const kindOf = (view: string) => (/^(transits|solar|progressions|synastry|retro|month|year)(?=\.|$)/.exec(view)?.[0] ?? 'reading');
/** Соляр той самий увесь рік, решта — того самого дня. */
const sameContext = (a: Context, b: Context) => a.other === b.other && (a.year && b.year ? a.year === b.year && a.place?.name === b.place?.name : a.day === b.day);
const isSame = (a: Omit<Favorite, 'id'>, b: Omit<Favorite, 'id'>) => a.chart === b.chart && sameContext(a.context, b.context)
  && (a.item && b.item ? a.view === b.view && a.item === b.item : kindOf(a.view) === kindOf(b.view) && a.title === b.title);
export const findFavorite = (all: Favorite[], one: Omit<Favorite, 'id'>) => all.find((x) => isSame(x, one));
export function toggleFavorite(one: Omit<Favorite, 'id'>) {
  const all = favorites.get();
  const found = findFavorite(all, one);
  favorites.set(found ? all.filter((x) => x !== found) : [{ ...one, id: newId() }, ...all].slice(0, FAVORITE_LIMIT));
}
