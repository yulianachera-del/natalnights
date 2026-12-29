/** Ліва панель: дані карти, інші карти, обране й маршрут кроків. */
import { type ReactNode, useEffect, useState } from 'react';
import { fill } from '../lib/text.ts';
import { BirthForm } from './BirthForm.tsx';
import { Help, useCalcLabel } from './Controls.tsx';
import { useKarta, useUi } from './context.ts';
import { useTagline } from './Forecasts.tsx';
import { type CalcKind, type Favorite, type SavedChart, chartLabel, charts, editChart, favorites, settings, shortDate, toggleFavorite } from './saved.ts';
import { type ForecastKind, type Kind, type Step, groupName, kindsOf, stepLabel } from './steps.ts';

/** Ім'я; якщо імена збігаються — ще й дата, якщо й дата — повний підпис. */
function namesOf(all: SavedChart[], ui: Parameters<typeof chartLabel>[1]): string[] {
  const names = all.map(({ name }) => name || ui.form.noName);
  const dated = all.map(({ birth }, i) => `${names[i]} · ${shortDate(birth.date)}`);
  const isOnly = (list: string[], i: number) => list.filter((x) => x === list[i]).length === 1;
  return all.map((x, i) => (isOnly(names, i) ? names[i]! : isOnly(dated, i) ? dated[i]! : chartLabel(x, ui)));
}
function NamePrompt() {
  const { rail: T } = useUi();
  const { chart } = useKarta();
  const [name, setName] = useState('');
  return (
    <form className="nc-name-prompt" onSubmit={(event) => {
      event.preventDefault();
      if (name.trim()) editChart(chart.id, { name: name.trim() });
    }}>
      <p>{T.namePrompt}</p>
      <input type="text" aria-label={T.nameLabel} placeholder={T.nameExample} maxLength={60} value={name} onChange={({ target }) => setName(target.value)} />
      <button type="submit" className="nc-btn" disabled={!name.trim()}>{T.nameSave}</button>
    </form>
  );
}

const Icon = ({ children }: { children: ReactNode }) => <svg className="nc-ico" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{children}</svg>;
const ICONS = {
  people: <Icon><circle cx="9" cy="8.5" r="3" /><path d="M3 19c0-3 2.5-5 6-5s6 2 6 5M16 5.8a3 3 0 0 1 0 5.4M18 14.5c1.9.7 3 2.3 3 4.5" /></Icon>,
  plus: <Icon><path d="M12 5v14M5 12h14" /></Icon>,
  star: <Icon><path d="m12 3.8 2.5 5.2 5.7.8-4.1 4 1 5.7-5.1-2.7-5.1 2.7 1-5.7-4.1-4 5.7-.8z" /></Icon>,
};

function Favorites({ onOpen }: { onOpen: (favorite: Favorite) => void }) {
  const { favorites: T } = useUi();
  const { chart } = useKarta();
  const label = useCalcLabel();
  const mine = favorites.use().filter((x) => x.chart === chart.id);
  const note = ({ view, context: { day, place, other }, section }: Favorite) => {
    const kind = view.split('.')[0] as CalcKind;
    return [...(day || other ? [label({ id: '', chart: '', kind, day, place, other })] : []), section].filter(Boolean).join(' · ');
  };
  if (!mine.length) return <p className="nc-caption">{T.empty}</p>;
  return (
    <>
      <p className="nc-caption">{fill(T.count, { n: mine.length })}</p>
      <ul className="nc-favs">
        {mine.map((x) => (
          <li key={x.id}>
            <button type="button" className="nc-fav-open" title={x.excerpt} onClick={() => onOpen(x)}>{x.title || x.section}<small>{note(x)}</small></button>
            <button type="button" className="nc-fav-x" title={T.remove} aria-label={`${T.remove}: ${x.title}`} onClick={() => toggleFavorite(x)}>✕</button>
          </li>
        ))}
      </ul>
    </>
  );
}

const FORECASTS = ['transits', 'month', 'retro', 'solar', 'year', 'progressions'];
interface RailProps { steps: Step[]; step: Step; seen: ReadonlySet<string>; onFavorite: (favorite: Favorite) => void }
export function Rail({ steps, step, seen, onFavorite }: RailProps) {
  const ui = useUi();
  const { rail: T, newChart, favorites: F, steps: S, forecastsPage, form } = ui;
  const { chart, data, go, route } = useKarta();
  const { houses } = settings.use();
  const others = charts.use();
  const names = namesOf(others, ui);
  const tagline = useTagline();
  const [isHidden, hide] = useState(false);
  const [panel, setPanel] = useState<'charts' | 'favorites' | null>(null);
  const [isEditing, edit] = useState(false);
  const inForecasts = step.group === 'forecasts' || FORECASTS.includes(step.group);
  const [open, setOpen] = useState<{ reading: boolean; forecasts: boolean }>({ reading: true, forecasts: false });
  const [picked, pick] = useState<ForecastKind>();
  const isStep = steps.some(({ view }) => view === step.view) && route.view !== 'settings' && route.view !== 'search';
  useEffect(() => {
    if (isStep) setOpen({ reading: step.group === 'reading', forecasts: inForecasts });
    if (FORECASTS.includes(step.group)) pick(step.group as ForecastKind);
  }, [step.group, isStep]);
  useEffect(() => { document.documentElement.classList.toggle('nc-railless', isHidden); }, [isHidden]);

  const to = (view: string) => go({ view, item: undefined, back: undefined });
  const row = (x: Step) => {
    const isNow = isStep && x.view === step.view;
    return <button key={x.view} type="button" className={`nc-step ${isNow ? 'nc-step-now' : seen.has(x.view) ? 'nc-step-seen' : ''}`} aria-current={isNow ? 'step' : undefined} onClick={() => to(x.view)}>{x.num && <span className="nc-num2">{String(x.num).padStart(2, '0')}</span>}{x.label}</button>;
  };
  /** Клік відкриває перший крок розділу, ще один — згортає. */
  const head = (name: 'reading' | 'forecasts') => (
    <button type="button" className="nc-group" aria-expanded={open[name]} title={S.details} onClick={() => {
      const isHere = name === 'reading' ? step.group === 'reading' : inForecasts;
      setOpen({ ...open, [name]: !open[name] });
      if (!open[name] && !(isStep && isHere)) to(name === 'reading' ? steps[0]!.view : 'forecasts');
    }}><span className="nc-arrow" aria-hidden="true">{open[name] ? '▾' : '▸'}</span>{S[name]}</button>
  );
  const single = (kind: 'synastry' | 'chart') => (
    <div className="nc-sec">
      <button type="button" className={`nc-group nc-group-page ${isStep && step.view === kind ? 'nc-group-now' : ''}`} aria-current={isStep && step.view === kind ? 'step' : undefined} onClick={() => to(kind)}>{groupName(ui, kind)}</button>
      {kind === 'synastry' && isStep && step.group === 'synastry' && steps.filter((x) => x.group === 'synastry').length > 1 && <div className="nc-sub">{steps.filter((x) => x.group === 'synastry').map(row)}</div>}
    </div>
  );
  const short = (x: Step) => `${x.num ? '' : x.group === x.view && x.label === groupName(ui, x.group) ? '' : `${groupName(ui, x.group)} · `}${stepLabel(x)}`;
  const { meta } = data;
  return (
    <aside className={`nc-rail ${isHidden ? 'nc-rail-hidden' : ''}`} aria-label={T.step}>
      <button type="button" className="nc-rail-tab" aria-expanded={!isHidden} title={isHidden ? T.show : T.hide} aria-label={isHidden ? T.show : T.hide} onClick={() => hide(!isHidden)}>{isHidden ? '›' : '‹'}</button>
      <div className="nc-rail-in">
        {!chart.name && <NamePrompt key={chart.id} />}
        <details className="nc-chart-data" open={isEditing} onToggle={({ currentTarget }) => edit(currentTarget.open)}>
          <summary title={chartLabel(chart, ui)}>✏️ {chartLabel(chart, ui)}</summary>
          <div className="nc-chart-meta"><b>{meta.place}</b><span>{[meta.offset, meta.zone].filter(Boolean).join(' · ')}</span><span>{fill(T.houses, { system: ui.houseSystems[houses].name })}</span></div>
          {isEditing && (
            <BirthForm key={chart.id} narrow initial={chart} submit={form.build} onSubmit={(person) => {
              editChart(chart.id, person);
              edit(false);
            }} />
          )}
        </details>
        <div className="nc-bar">
          {others.length > 1 && <button type="button" className="nc-pill-btn" aria-expanded={panel === 'charts'} title={T.chartsHelp} onClick={() => setPanel(panel === 'charts' ? null : 'charts')}>{ICONS.people}{T.charts} · {others.length}</button>}
          <button type="button" className="nc-sq nc-sq-new" title={newChart.button} aria-label={newChart.button} onClick={() => to('new')}>{ICONS.plus}</button>
          <button type="button" className="nc-sq" title={F.title} aria-label={F.title} aria-expanded={panel === 'favorites'} onClick={() => setPanel(panel === 'favorites' ? null : 'favorites')}>{ICONS.star}</button>
        </div>
        {panel === 'charts' && (
          <div className="nc-drop nc-pills" role="group" aria-label={T.charts}>
            {others.map((x, i) => <button key={x.id} type="button" aria-pressed={x.id === chart.id} onClick={() => go({ chart: x.id, view: step.view, item: undefined, back: undefined })}>{names[i]}</button>)}
          </div>
        )}
        {panel === 'favorites' && <div className="nc-drop"><Favorites onOpen={onFavorite} /></div>}
        <select className="nc-route-select" aria-label={T.step} value={isStep ? step.view : ''} onChange={({ target }) => to(target.value)}>
          {!isStep && <option value="">{T.pickStep}</option>}
          {steps.map((x) => <option key={x.view} value={x.view}>{short(x)}</option>)}
        </select>
        <nav className="nc-route" aria-label={T.step}>
          <div className="nc-sec">{head('reading')}{open.reading && <div className="nc-sub">{steps.filter(({ group }) => group === 'reading').map(row)}</div>}</div>
          <div className="nc-sec">
            {head('forecasts')}
            {open.forecasts && (
              <div className="nc-sub">
                {steps.filter(({ group }) => group === 'forecasts').map(row)}
                <div className="nc-field"><label htmlFor="forecast">{forecastsPage.PICK_LABEL} <Help>{forecastsPage.PICK_HELP}</Help></label>
                  <select id="forecast" value={picked ?? ''} onChange={({ target }) => {
                    pick(target.value as ForecastKind);
                    to(target.value);
                  }}>{!picked && <option value="">{forecastsPage.PICK_HINT}</option>}{kindsOf(ui).map((kind) => <option key={kind} value={kind}>{groupName(ui, kind)}</option>)}</select></div>
                {picked && <><p className="nc-caption">{tagline(picked)}</p>{steps.filter(({ group }) => group === (picked satisfies Kind)).map(row)}</>}
              </div>
            )}
          </div>
          {single('synastry')}
          {single('chart')}
        </nav>
      </div>
    </aside>
  );
}
