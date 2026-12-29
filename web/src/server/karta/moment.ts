/** Форма: що означають введені дата, час і місце — пояс, попередження, питання про переведення годинника й перехід знака. */
import en from '../../texts/en/app.json' with { type: 'json' };
import enNoTime from '../../texts/en/notime.json' with { type: 'json' };
import enReport from '../../texts/en/report.json' with { type: 'json' };
import uk from '../../texts/uk/app.json' with { type: 'json' };
import ukNoTime from '../../texts/uk/notime.json' with { type: 'json' };
import ukReport from '../../texts/uk/report.json' with { type: 'json' };
import { FIRST_BIRTH, LAST_BIRTH, type BirthPlace, type HouseSystem } from '../../lib/person.ts';
import { type Lang, cap, fill } from '../../lib/text.ts';
import { type BirthTime, birthTime, cleanTimeChoice, offsetText, oldStyleUntil } from '../natal/birth-time.ts';
import { isPolarFallback } from '../natal/chart.ts';
import { parseCoordinates } from '../natal/coordinates.ts';
import { type CustomPlace, NEAR_REGION_KM, type Place, countryName, placeAt, placeLabel } from '../natal/places.ts';
import { type Span, spanLimits, unknownTime } from '../natal/unknown-time.ts';
import { voice } from '../reading/say.ts';
import { type Named, type Raw, dateIn, placeIn, record, settingsIn, spanIn, text, timeIn } from './request.ts';

export const ui = (lang: Lang) => ({ uk, en })[lang];
export const reportTexts = (lang: Lang) => ({ uk: ukReport, en: enReport })[lang];
export const noTimeTexts = (lang: Lang) => ({ uk: ukNoTime, en: enNoTime })[lang];

export interface Note { kind: 'info' | 'warning' | 'error'; text: string }
export interface Moment {
  place: BirthPlace;
  /** Пояс і зсув; зсуву немає, коли такого часу не було. */
  zone: string;
  offset?: string;
  coordinates: string;
  notes: Note[];
  /** Час був двічі: зсуви першого й другого разу. */
  fold?: [first: string, second: string];
  /** Того дня Місяць чи Сонце перейшли в інший знак. */
  change?: { question: string; before: string; after: string; spans: { before: Span; after: Span } };
  canBuild: boolean;
}

const isCustom = (place: Place): place is CustomPlace => place.near !== undefined;
export const coordinates = ({ lat, lng }: Place) => `${lat.toFixed(4)}, ${lng.toFixed(4)}`;
export function placeText({ place, name }: Named, lang: Lang): string {
  if (!isCustom(place)) return placeLabel(place, lang, name);
  const label = [name, countryName(place.country, lang)].filter(Boolean).join(', ');
  return fill(ui(lang).notes.nearest, { place: label, near: place.near.name, km: Math.round(place.near.km) });
}

export function zoneText({ source, zone, cityZone, offset }: BirthTime, isOffset: boolean, lang: Lang): string {
  const { notes: T } = ui(lang);
  if (source === 'solar') return T.solarTime;
  if (isOffset) return fill(T.manualLabel, { offset: offsetText(offset!) });
  return source === 'history' ? fill(T.historyLabel, { zone }) : zone || cityZone;
}
/** Чому взято не сучасний пояс міста. */
export function historyNote({ source, zone, cityZone, note, offset }: BirthTime, lang: Lang): string {
  const { notes: T } = ui(lang);
  if (source === 'solar') return fill(T.solar, { offset: offsetText(offset!) });
  return source === 'history' && note ? fill(T.history, { base: cityZone, note: note[lang], zone }) : '';
}
export function oldStyleNote(place: Place, date: string, lang: Lang): string {
  const until = oldStyleUntil(place, date);
  return until ? fill(ui(lang).notes.oldStyle, { date: voice(lang).date(until) }) : '';
}

/** Місце з форми: місто бази або координати, набрані від руки. */
function placeFrom(value: unknown, lang: Lang): Named | { error: string } {
  const typed = record(value).coordinates;
  if (typeof typed !== 'string') return placeIn(value);
  const found = parseCoordinates(typed);
  if ('error' in found) return { error: fill(ui(lang).coordinateError[found.error], { value: found.value ?? '' }) };
  const place = placeAt(found.lat, found.lng, text(record(value).name));
  return { place, name: place.name };
}

/** Проміжки до і після переходу Місяця (або Сонця) в інший знак. */
function signChange(date: string, span: Span, offset: number, place: Place, lang: Lang): Moment['change'] {
  const { changes } = unknownTime(date, span, offset, place);
  const change = changes.find(({ planet }) => planet === 'moon') ?? changes.find(({ planet }) => planet === 'sun');
  if (!change) return undefined;
  const T = noTimeTexts(lang);
  const { loc, short } = voice(lang);
  const { planet, time } = change;
  const label = (template: string, sign: typeof change.before) => fill(template, { time, body: short(planet), loc: loc[sign] });
  const [start, end] = spanLimits(span);
  const last = new Date(Date.parse(`${date}T${time}Z`) - 6e4).toISOString().slice(11, 16);
  return {
    question: fill(T.HALF_LABEL, { time, gen: ui(lang).form.body[planet as 'moon' | 'sun'] }),
    before: label(T.HALF_BEFORE, change.before), after: label(T.HALF_AFTER, change.after),
    spans: span.kind === 'day' ? { before: { kind: 'before', time }, after: { kind: 'after', time } }
      : { before: { kind: 'range', start, end: last }, after: { kind: 'range', start: time, end } },
  };
}

export function moment(raw: Raw): Moment | { error: string } {
  const { lang, houses } = settingsIn(raw);
  const { notes: T, form, houseSystems } = ui(lang);
  const named = placeFrom(raw.place, lang);
  if ('error' in named) return named;
  const { place } = named;
  const date = dateIn(raw.date, FIRST_BIRTH, LAST_BIRTH);
  const time = typeof raw.time === 'string' ? timeIn(raw.time) : spanIn(raw.time);
  const known = typeof time === 'string';
  const choice = cleanTimeChoice(raw.zone);
  const found = birthTime(place, date, known ? time : '12:00', known ? choice : { second: false, ...choice });
  const offset = found.offset ?? found.offsets?.[0];
  const shown = offset === undefined ? '' : offsetText(offset);
  const manual = found.source === 'manual';
  const note = (kind: Note['kind'], line: string | false | undefined): Note[] => (line ? [{ kind, text: line }] : []);
  const custom = isCustom(place);
  const history = historyNote(found, lang);
  const oldStyle = oldStyleNote(place, date, lang);
  return {
    place: { lat: place.lat, lng: place.lng, name: named.name, ...(custom && { custom }) },
    zone: zoneText(found, choice.offset !== undefined, lang), ...(shown && { offset: shown }), coordinates: coordinates(place),
    notes: [
      ...note('info', custom && fill(T.near, { lat: place.lat.toFixed(4), lng: place.lng.toFixed(4), near: fill(T.km, { place: [place.near.name, countryName(place.near.country, lang)].filter(Boolean).join(', '), km: Math.round(place.near.km) }) })),
      ...note('warning', custom && place.near.km > NEAR_REGION_KM && T.far),
      ...note('info', manual && fill(T.zoneManual, { shown: [choice.zone, shown].filter(Boolean).join(', ') })),
      ...note('error', found.status === 'gap' && T.gap),
      ...note('info', history && `🕰️ ${history}`),
      ...note('warning', found.approximate && T.approximate),
      ...note('warning', oldStyle && `📅 ${oldStyle}`),
      ...note('warning', known && isPolarFallback(place.lat, houses) && fill(T.polar, { houses: houseSystems[houses].name })),
      ...note('info', known && date < '1970' && !manual && T.before1970),
    ],
    ...(known && found.offsets && { fold: found.offsets.map((x) => offsetText(x)) as [string, string] }),
    ...(!known && offset !== undefined && time.kind !== 'before' && time.kind !== 'after' && { change: signChange(date, time, offset, place, lang) }),
    canBuild: offset !== undefined,
  };
}
