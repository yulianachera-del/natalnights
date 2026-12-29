/** Форма народження: стартова, нова карта, зміна даних і «Додати людину». */
import { type FormEvent, type ReactNode, useEffect, useId, useState } from 'react';
import { isDate } from '../lib/dates.ts';
import { type Birth, type BirthPlace, FIRST_BIRTH, LAST_BIRTH, type Span, type TimeChoice } from '../lib/person.ts';
import { fill } from '../lib/text.ts';
import type { Moment } from '../server/karta/moment.ts';
import { useAnswer } from './api.ts';
import { Help, near, usePlaces } from './Controls.tsx';
import { useUi } from './context.ts';
import { Notice } from './Page.tsx';
import { type SavedChart, chartLabel, charts, settings } from './saved.ts';

export type Person = Pick<SavedChart, 'name' | 'birth' | 'genitive'>;
const PRESETS = { night: ['00:00', '05:59'], morning: ['06:00', '11:59'], afternoon: ['12:00', '17:59'], evening: ['18:00', '23:59'] } as const;
type Preset = keyof typeof PRESETS;
type Half = 'unknown' | 'before' | 'after';

/** Поля форми такими, як їх видно. */
interface Fields {
  name: string;
  date: string;
  time: string;
  noTime: boolean;
  range: 'day' | Preset | 'custom';
  from: string;
  to: string;
  half: Half;
  manual: boolean;
  query: string;
  /** Місто, вибране зі списку «Уточніть місто». */
  city?: BirthPlace;
  coordinates: string;
  placeName: string;
  zoneMode: 'auto' | 'zone' | 'offset';
  zone: string;
  sign: 1 | -1;
  hours: number;
  minutes: number;
  second: boolean;
}
const EMPTY: Fields = {
  name: '', date: '', time: '', noTime: false, range: 'day', from: '09:00', to: '12:00', half: 'unknown', manual: false, query: '', coordinates: '', placeName: '',
  zoneMode: 'auto', zone: '', sign: 1, hours: 2, minutes: 0, second: false,
};
function fieldsOf({ name, birth: { date, time, place, zone = {} } }: Person): Fields {
  const span: Partial<Fields> = typeof time === 'string' ? { time } : { noTime: true };
  if (typeof time !== 'string' && (time.kind === 'before' || time.kind === 'after')) span.half = time.kind;
  if (typeof time !== 'string' && time.kind === 'range') {
    const preset = (Object.keys(PRESETS) as Preset[]).find((x) => PRESETS[x][0] === time.start && PRESETS[x][1] === time.end);
    Object.assign(span, { range: preset ?? 'custom', from: time.start, to: time.end });
  }
  const { offset } = zone;
  return {
    ...EMPTY, name, date, ...span,
    ...(place.custom ? { manual: true, coordinates: `${place.lat}, ${place.lng}`, placeName: place.name } : { query: place.name, city: place }),
    ...(offset !== undefined ? { zoneMode: 'offset', sign: offset < 0 ? -1 : 1, hours: Math.floor(Math.abs(offset) / 60), minutes: Math.abs(offset) % 60 } : zone.zone && { zoneMode: 'zone', zone: zone.zone }),
    second: zone.second === true,
  };
}
const isTime = (time: string) => /^([01]\d|2[0-3]):[0-5]\d$/.test(time);
/** «1130» → «11:30». */
const typedTime = (text: string) => {
  const digits = text.replace(/[^\d:]/g, '');
  return /^\d{3,4}$/.test(digits) ? `${digits.slice(0, 2)}:${digits.slice(2)}` : digits.slice(0, 5);
};
const isBirthDate = (date: string) => isDate(date) && date >= FIRST_BIRTH && date <= LAST_BIRTH;
const isRange = ({ from, to }: Fields) => isTime(from) && isTime(to) && from < to;
function spanOf(fields: Fields): Span | null {
  if (fields.range === 'day') return { kind: 'day' };
  if (fields.range !== 'custom') return { kind: 'range', start: PRESETS[fields.range][0], end: PRESETS[fields.range][1] };
  return isRange(fields) ? { kind: 'range', start: fields.from, end: fields.to } : null;
}
const isZoneName = (zone: string) => {
  try { return Boolean(zone && new Intl.DateTimeFormat('en', { timeZone: zone })); } catch { return false; }
};
function zoneOf({ zoneMode, zone, sign, hours, minutes, second }: Fields): TimeChoice {
  if (zoneMode === 'offset') return { offset: sign * (hours * 60 + minutes) };
  return { ...(zoneMode === 'zone' && isZoneName(zone) && { zone }), ...(second && { second }) };
}

interface FieldProps { label: string; help?: string; className?: string; children: (id: string) => ReactNode }
function Field({ label, help, className = '', children }: FieldProps) {
  const id = useId();
  return <div className={`nc-field ${className}`}><label htmlFor={id}>{label} {help && <Help>{help}</Help>}</label>{children(id)}</div>;
}
interface RadiosProps<T> { label: string; help?: string; value: T; options: readonly (readonly [T, string])[]; onChange: (value: T) => void }
export function Radios<T extends string | boolean>({ label, help, value, options, onChange }: RadiosProps<T>) {
  const name = useId();
  return (
    <fieldset className="nc-field nc-radios">
      <legend>{label} {help && <Help>{help}</Help>}</legend>
      {options.map(([one, text]) => <label key={text}><input type="radio" name={name} checked={value === one} onChange={() => onChange(one)} />{text}</label>)}
    </fieldset>
  );
}

function ZoneDetails({ fields, set, moment }: { fields: Fields; set: (next: Partial<Fields>) => void; moment: Moment }) {
  const { form: T, houseSystems } = useUi();
  const { houses } = settings.use();
  const list = useId();
  const number = (key: 'hours' | 'minutes', max: number) => (id: string) => <input id={id} type="number" min="0" max={max} value={fields[key]} onChange={({ target }) => set({ [key]: Math.min(max, Math.max(0, Math.trunc(Number(target.value)))) })} />;
  return (
    <details className="nc-details">
      <summary>{T.details}</summary>
      <Field label={T.zone} help={T.zoneHelp}>{(id) => (
        <select id={id} value={fields.zoneMode} onChange={({ target }) => set({ zoneMode: target.value as Fields['zoneMode'] })}>
          <option value="auto">{T.zoneAuto}</option><option value="zone">{T.zoneList}</option><option value="offset">{T.zoneOffset}</option>
        </select>
      )}</Field>
      {fields.zoneMode === 'zone' && (
        <Field label={T.zonePick}>{(id) => <><input id={id} type="text" list={list} value={fields.zone} onChange={({ target }) => set({ zone: target.value })} /><datalist id={list}>{Intl.supportedValuesOf('timeZone').map((zone) => <option key={zone} value={zone} />)}</datalist></>}</Field>
      )}
      {fields.zoneMode === 'offset' && (
        <div className="nc-row">
          <Field label={T.direction}>{(id) => <select id={id} value={fields.sign} onChange={({ target }) => set({ sign: target.value === '1' ? 1 : -1 })}><option value="1">{T.east}</option><option value="-1">{T.west}</option></select>}</Field>
          <Field label={T.hours} className="nc-narrow">{number('hours', 14)}</Field><Field label={T.minutes} className="nc-narrow">{number('minutes', 59)}</Field>
        </div>
      )}
      <dl className="nc-facts">
        <div><dt>{T.zoneLabel}</dt><dd>{moment.zone}</dd></div>
        {moment.offset && <div><dt>{T.offset}</dt><dd>{moment.offset}</dd></div>}
        <div><dt>{T.coordinatesShort}</dt><dd>{moment.coordinates}</dd></div>
      </dl>
      <p className="nc-caption">{fill(T.houses, { houses: houseSystems[houses].name })}</p>
    </details>
  );
}

interface FormProps {
  initial?: Person;
  submit: string;
  onSubmit: (person: Person) => void;
  /** Поля одне під одним: у вузькій панелі. */
  narrow?: boolean;
  /** Список «Раніше введені». */
  history?: boolean;
  missing?: string;
  /** Кнопка чекає на рішення з warn. */
  isBlocked?: boolean;
  /** Попередження перед кнопкою: залежить від уведеного. */
  warn?: (person: Person) => ReactNode;
}
export function BirthForm({ initial, submit, onSubmit, narrow, history, missing, isBlocked, warn }: FormProps) {
  const ui = useUi();
  const { form: T, noTime: N, lang } = ui;
  const { houses } = settings.use();
  const past = charts.use();
  const [fields, setFields] = useState(() => (initial ? fieldsOf(initial) : EMPTY));
  const set = (next: Partial<Fields>) => setFields((all) => ({ ...all, ...next }));
  const { name, date, time, noTime, range, from, to, half, manual, query, city, coordinates, placeName, second } = fields;

  const places = usePlaces(manual ? '' : query);
  useEffect(() => {
    if (places) set({ city: places.find((x) => city && near(x, city)) ?? places[0] });
  }, [places]);

  const span = noTime ? spanOf(fields) : null;
  const when = noTime ? span : isTime(time) ? time : null;
  const isPlaced = manual ? coordinates.trim() !== '' : city !== undefined && query.trim() !== '';
  const place = manual ? { coordinates, name: placeName } : city && { lat: city.lat, lng: city.lng, name: city.name, ...(city.custom && { custom: true }) };
  const isFull = isBirthDate(date) && when !== null && isPlaced;
  const choice = zoneOf(fields);
  const { data: moment, failed } = useAnswer('moment', isFull ? { lang, houses, date, time: when, place, zone: choice } : null);
  const isPlaceBad = moment && 'error' in moment;
  const ready = moment && !('error' in moment) ? moment : undefined;
  const change = ready?.change;
  const birth: Birth | null = ready?.canBuild ? {
    date, time: change && half !== 'unknown' ? change.spans[half] : when!, place: ready.place, ...(Object.keys(choice).length > 0 && { zone: choice }),
  } : ready?.fold && !second ? { date, time: when!, place: ready.place, zone: { ...choice, second: false } } : null;
  const person = birth && { ...(initial?.genitive !== undefined && { genitive: initial.genitive }), name: name.trim(), birth };

  const lacks = [!isBirthDate(date) && T.fillDate, when === null && T.fillTime, !isPlaced && (manual ? T.fillCoordinates : T.fillCity)].filter((x) => x !== false);
  const onSubmitForm = (event: FormEvent) => {
    event.preventDefault();
    if (person && !isBlocked) onSubmit(person);
  };
  const pick = (id: string) => {
    const chosen = past.find((x) => x.id === id);
    if (chosen) setFields(fieldsOf(chosen));
  };
  return (
    <form className={`nc-form ${narrow ? 'nc-form-narrow' : ''}`} onSubmit={onSubmitForm} noValidate>
      {history && past.length > 0 && (
        <Field label={T.history} help={T.historyHelp} className="nc-wide">{(id) => (
          <select id={id} value="" onChange={({ target }) => pick(target.value)}><option value="">{T.pick}</option>{past.map((x) => <option key={x.id} value={x.id}>{chartLabel(x, ui)}</option>)}</select>
        )}</Field>
      )}
      <div className="nc-row">
        <Field label={T.name} className="nc-grow">{(id) => <input id={id} type="text" value={name} maxLength={60} autoComplete="off" placeholder={T.noName} onChange={({ target }) => set({ name: target.value })} />}</Field>
        <Field label={T.day}>{(id) => <input id={id} type="date" value={date} min={FIRST_BIRTH} max={LAST_BIRTH} required aria-invalid={date !== '' && !isBirthDate(date)} onChange={({ target }) => set({ date: target.value })} />}</Field>
        {!noTime && (
          <Field label={T.time} help={T.timeHelp} className="nc-narrow">{(id) => (
            <input id={id} type="text" inputMode="numeric" placeholder={T.timeFormat} value={time} maxLength={5} required aria-invalid={time.length === 5 && !isTime(time)} onChange={({ target }) => set({ time: typedTime(target.value) })} />
          )}</Field>
        )}
        {!manual && <Field label={T.city} help={T.cityHelp} className="nc-grow">{(id) => <input id={id} type="text" value={query} autoComplete="off" required onChange={({ target }) => set({ query: target.value })} />}</Field>}
      </div>
      <label className="nc-check"><input type="checkbox" checked={noTime} onChange={({ target }) => set({ noTime: target.checked })} />{N.CHECKBOX} <Help>{N.CHECKBOX_HELP}</Help></label>
      {noTime && (
        <div className="nc-row">
          <Field label={N.RANGE_LABEL} help={N.RANGE_HELP} className="nc-grow">{(id) => (
            <select id={id} value={range} onChange={({ target }) => set({ range: target.value as Fields['range'], half: 'unknown' })}>
              <option value="day">{N.RANGE_DAY}</option>{Object.entries(N.RANGE_PRESET).map(([key, label]) => <option key={key} value={key}>{label}</option>)}<option value="custom">{N.RANGE_CUSTOM}</option>
            </select>
          )}</Field>
          {range === 'custom' && ([['from', N.RANGE_FROM, from], ['to', N.RANGE_TO, to]] as const).map(([key, label, value]) => (
            <Field key={key} label={label} className="nc-narrow">{(id) => <input id={id} type="text" inputMode="numeric" value={value} maxLength={5} onChange={({ target }) => set({ [key]: typedTime(target.value) })} />}</Field>
          ))}
        </div>
      )}
      {noTime && range === 'custom' && from.length === 5 && to.length === 5 && !isRange(fields) && <Notice kind="warning">{N.RANGE_BAD}</Notice>}
      <div className="nc-row">
        <Radios label={T.placeMode} help={T.placeHelp} value={manual} options={[[false, T.fromList], [true, T.byCoordinates]]} onChange={(value) => set({ manual: value })} />
        {!manual && places && places.length > 0 && (
          <Field label={T.exactCity} className="nc-grow">{(id) => (
            <select id={id} value={places.findIndex((x) => city && near(x, city))} onChange={({ target }) => set({ city: places[Number(target.value)] })}>{places.map((x, i) => <option key={x.label} value={i}>{x.label}</option>)}</select>
          )}</Field>
        )}
        {manual && <Field label={T.coordinates} help={T.coordinatesHelp} className="nc-grow">{(id) => <input id={id} type="text" value={coordinates} onChange={({ target }) => set({ coordinates: target.value })} />}</Field>}
        {manual && <Field label={T.placeLabel} className="nc-grow">{(id) => <input id={id} type="text" value={placeName} maxLength={60} onChange={({ target }) => set({ placeName: target.value })} />}</Field>}
      </div>
      {!manual && places?.length === 0 && query.trim() !== '' && !city && <Notice kind="warning">{T.noCity}</Notice>}
      {manual && !coordinates.trim() && <Notice>{T.askCoordinates}</Notice>}
      {isPlaceBad && <Notice kind="error">{moment.error}</Notice>}
      {ready && <ZoneDetails fields={fields} set={set} moment={ready} />}
      {ready?.fold && <Radios label={T.foldQuestion} value={second} options={[[false, fill(T.foldFirst, { offset: ready.fold[0] })], [true, fill(T.foldSecond, { offset: ready.fold[1] })]]} onChange={(value) => set({ second: value })} />}
      {change && <Radios label={change.question} help={N.HALF_HELP} value={half} options={[['before', change.before], ['after', change.after], ['unknown', N.HALF_UNKNOWN]]} onChange={(value) => set({ half: value })} />}
      {ready?.notes.map(({ kind, text }) => <Notice key={text} kind={kind}>{text}</Notice>)}
      {failed && <Notice kind="error">{T.failed}</Notice>}
      {lacks.length > 0 && <Notice>{fill(missing ?? T.fill, { missing: lacks.join(', ') })}</Notice>}
      {person && warn?.(person)}
      <div className="nc-form-end"><button type="submit" className="nc-btn nc-main" disabled={!person || isBlocked}>{submit}</button></div>
    </form>
  );
}
