/** Поля прогнозів: дата, місто дня народження й раніше пораховане. */
import { useEffect, useId, useState } from 'react';
import { FIRST_DATE, isDate } from '../lib/dates.ts';
import type { BirthPlace } from '../lib/person.ts';
import { fill } from '../lib/text.ts';
import type { FoundPlace } from '../server/karta/places.ts';
import { findPlaces } from './api.ts';
import { useKarta, useUi } from './context.ts';
import { type Calc, type CalcKind, calcs, charts, saveCalc, shortDate } from './saved.ts';
import type { Kind } from './steps.ts';

/** Знак питання з поясненням до поля. */
export const Help = ({ children }: { children: string }) => <span className="nc-help" tabIndex={0} data-tip={children} role="note" aria-label={children}>?</span>;

/** Спільна для всіх прогнозів дата; кожна вибрана зберігається серед «Раніше пораховані». */
export function DayField({ kind, label, help, max }: { kind: Kind; label: string; help: string; max: string }) {
  const { forecast: T } = useUi();
  const { chart, conditions: { day }, change } = useKarta();
  const [typed, type] = useState(day);
  const id = useId();
  useEffect(() => type(day), [day]);
  const onChange = (value: string) => {
    type(value);
    if (!isDate(value) || value < FIRST_DATE || value > max || value === day) return;
    change({ day: value });
    if (kind === 'transits' || kind === 'month' || kind === 'retro' || kind === 'year') saveCalc({ chart: chart.id, kind, day: value });
  };
  return (
    <div className="nc-field nc-day">
      <label htmlFor={id}>{label} <Help>{`${help} ${T.sharedDay}`}</Help></label>
      <input id={id} type="date" value={typed} min={FIRST_DATE} max={max} onChange={(event) => onChange(event.target.value)} />
    </div>
  );
}

const DELAY = 250;
/** Міста за введеною назвою; null — ще шукаємо. */
export function usePlaces(query: string): FoundPlace[] | null {
  const { lang } = useUi();
  const [found, setFound] = useState<{ query: string; places: FoundPlace[] }>();
  const wanted = query.trim();
  useEffect(() => {
    if (!wanted) return;
    const stop = new AbortController();
    const timer = setTimeout(() => {
      findPlaces(wanted, lang, stop.signal).then((places) => setFound({ query: wanted, places }), () => { if (!stop.signal.aborted) setFound({ query: wanted, places: [] }); });
    }, DELAY);
    return () => {
      clearTimeout(timer);
      stop.abort();
    };
  }, [wanted, lang]);
  return wanted && found?.query === wanted ? found.places : null;
}
export const near = (a: { lat: number; lng: number }, b: { lat: number; lng: number }) => Math.abs(a.lat - b.lat) < .005 && Math.abs(a.lng - b.lng) < .005;

/** Де зустрічали день народження: від цього залежать доми соляра. */
export function PlaceField({ label, help, noCity }: { label: string; help: string; noCity: string }) {
  const { forecast: T, form } = useUi();
  const { conditions: { place }, change } = useKarta();
  const [elsewhere, setElsewhere] = useState(place !== undefined);
  const [query, setQuery] = useState(place?.name ?? '');
  const places = usePlaces(elsewhere ? query : '');
  const id = useId();
  const pick = (one: FoundPlace | BirthPlace | undefined) => change({ place: one && { lat: one.lat, lng: one.lng, name: one.name } });
  useEffect(() => {
    if (places?.length && !(place && places.some((x) => near(x, place)))) pick(places[0]);
  }, [places]);
  return (
    <fieldset className="nc-field nc-radios">
      <legend>{label} <Help>{help}</Help></legend>
      {[false, true].map((value) => (
        <label key={String(value)}><input type="radio" name={id} checked={elsewhere === value} onChange={() => {
          setElsewhere(value);
          if (!value) pick(undefined);
        }} />{value ? T.elsewhere : T.atBirthplace}</label>
      ))}
      {elsewhere && (
        <div className="nc-row">
          <div className="nc-field"><label htmlFor={`${id}-q`}>{T.solarPlace}</label><input id={`${id}-q`} type="text" value={query} onChange={(event) => setQuery(event.target.value)} autoComplete="off" /></div>
          {places && places.length > 0 && (
            <div className="nc-field"><label htmlFor={`${id}-c`}>{T.solarExact}</label>
              <select id={`${id}-c`} value={places.findIndex((x) => place && near(x, place))} onChange={(event) => pick(places[Number(event.target.value)])}>{places.map((x, i) => <option key={x.label} value={i}>{x.label}</option>)}</select></div>
          )}
        </div>
      )}
      {elsewhere && !place && <p className="nc-caption">{query && places ? form.noCity : noCity}</p>}
    </fieldset>
  );
}

/** Підпис розрахунку: «Транзити на 23.11.2026». */
export function useCalcLabel() {
  const { forecast: { savedLabel: T }, lang } = useUi();
  const all = charts.use();
  return ({ kind, day = '', years = day.slice(0, 4), place, other }: Calc) => fill(T[kind], {
    date: lang === 'uk' ? shortDate(day) : day, years, place: place ? `, ${place.name}` : '', other: all.find((x) => x.id === other)?.name || '—',
  });
}
/** Розрахунки, які вже робили для цієї карти: клік відкриває знову. */
export function SavedCalcs({ kind }: { kind: CalcKind }) {
  const { forecast: T } = useUi();
  const { chart, change } = useKarta();
  const label = useCalcLabel();
  const all = charts.use();
  const mine = calcs.use().filter((x) => x.chart === chart.id && x.kind === kind && (kind !== 'synastry' || all.some(({ id }) => id === x.other)));
  if (!mine.length) return null;
  return (
    <div className="nc-pills" role="group" aria-label={T.saved}>
      <span className="nc-label">{T.saved} <Help>{T.savedHelp}</Help></span>
      {mine.map((x) => <button key={x.id} type="button" onClick={() => change(x.kind === 'synastry' ? { other: x.other! } : { day: x.day!, ...(x.kind === 'year' && { place: x.place }) })}>{label(x)}</button>)}
    </div>
  );
}
