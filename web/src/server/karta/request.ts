/** Запити екранів карти: нічого з того, що прийшло, не беремо на віру. */
import { FIRST_DATE, LAST_DATE, isDate } from '../../lib/dates.ts';
import { FIRST_BIRTH, HOUSE_SYSTEMS, LAST_BIRTH, type Birth, type BirthPlace, type HouseSystem } from '../../lib/person.ts';
import { LANGS, type Lang } from '../../lib/texts.ts';
import { type BirthTime, type TimeChoice, birthTime, cleanTimeChoice, localSeconds } from '../natal/birth-time.ts';
import { type Chart, buildChart } from '../natal/chart.ts';
import { type Place, allPlaces, placeAt } from '../natal/places.ts';
import { isZone } from '../natal/timezones.ts';
import { type Span, type UnknownTime, unknownTime } from '../natal/unknown-time.ts';
import { type NatalView, natalView } from '../reading/facts.ts';
import { viewsWithoutTime } from '../reading/no-time.ts';

export class BadRequest extends Error {}
export type Raw = Record<string, unknown>;

const TIME = /^([01]\d|2[0-3]):[0-5]\d$/;
const MAX_NAME = 80;
export const record = (value: unknown): Raw => (value && typeof value === 'object' ? value : {}) as Raw;
export const text = (value: unknown, max = MAX_NAME) => (typeof value === 'string' ? value.trim().slice(0, max) : '');

export function dateIn(value: unknown, first = FIRST_DATE, last = LAST_DATE): string {
  const date = text(value);
  if (!isDate(date) || date < first || date > last) throw new BadRequest(`Потрібна дата РРРР-ММ-ДД від ${first} до ${last}`);
  return date;
}
export function timeIn(value: unknown): string {
  if (!TIME.test(text(value))) throw new BadRequest('Потрібен час ГГ:ХХ');
  return text(value);
}
export function spanIn(value: unknown): Span {
  const { kind, time, start, end } = record(value);
  if (kind === 'day') return { kind };
  if (kind === 'before' || kind === 'after') return { kind, time: timeIn(time) };
  if (kind !== 'range') throw new BadRequest('Невідомий проміжок часу');
  const range = { kind, start: timeIn(start), end: timeIn(end) } as const;
  if (range.start >= range.end) throw new BadRequest('Кінець проміжку має бути пізніше за початок');
  return range;
}

let cities: Map<string, Place[]> | undefined;
const spot = ({ lat, lng }: { lat: number; lng: number }) => `${lat} ${lng}`;
export interface Named { place: Place; name: string }
/** Місто бази з цими самими координатами; інакше — місце за координатами. Назва — така, як її ввели. */
export function placeIn(value: unknown): Named {
  const { lat, lng, name, custom } = record(value) as Partial<BirthPlace>;
  if (typeof lat !== 'number' || typeof lng !== 'number' || !(Math.abs(lat) <= 90) || !(Math.abs(lng) <= 180)) throw new BadRequest('Потрібні координати місця');
  const label = text(name);
  cities ??= Map.groupBy(allPlaces(), spot);
  const known = custom ? undefined : cities.get(spot({ lat, lng }));
  const place = known?.find(({ names }) => names.includes(label)) ?? known?.[0] ?? placeAt(lat, lng, label);
  return { place, name: label || place.name };
}

export interface Settings { lang: Lang; houses: HouseSystem; zone: string }
export function settingsIn({ lang, houses, zone }: Raw): Settings {
  return {
    lang: LANGS.find(({ code }) => code === lang)?.code ?? 'uk',
    houses: HOUSE_SYSTEMS.find((system) => system === houses) ?? 'P',
    zone: typeof zone === 'string' && isZone(zone) ? zone : 'UTC',
  };
}

/** Карта людини: точна або, без часу народження, лише спільне для всього проміжку. */
export interface Natal extends Named {
  date: string;
  time: string | Span;
  choice: TimeChoice;
  moment: BirthTime & { offset: number };
  chart: Chart;
  view: NatalView;
  day: UnknownTime | null;
}
export function natalOf(value: unknown, houses: HouseSystem): Natal {
  const { date: rawDate, time: rawTime, place: rawPlace, zone } = record(value) as { [Key in keyof Birth]?: unknown };
  const date = dateIn(rawDate, FIRST_BIRTH, LAST_BIRTH);
  const time = typeof rawTime === 'string' ? timeIn(rawTime) : spanIn(rawTime);
  const named = placeIn(rawPlace);
  const { place } = named;
  const choice = cleanTimeChoice(zone);
  // без точного часу зсув — один на весь день, полуденний
  const clock = typeof time === 'string' ? time : '12:00';
  const found = birthTime(place, date, clock, { second: false, ...choice });
  if (found.offset === undefined) throw new BadRequest('Такого часу того дня не було');
  const moment = { ...found, offset: found.offset };
  if (typeof time !== 'string') {
    const day = unknownTime(date, time, moment.offset, place);
    return { ...named, date, time, choice, moment, day, chart: day.charts[1], view: viewsWithoutTime(day)[1] };
  }
  const chart = buildChart((localSeconds(date, time) - moment.offset) * 1000, place.lat, place.lng, houses);
  return { ...named, date, time, choice, moment, chart, view: natalView(chart), day: null };
}
