/** Відкрита карта: ліва панель, екран кроку й перехід до сусіднього. */
import { type ReactNode, useEffect, useMemo, useRef, useState } from 'react';
import { fill } from '../lib/text.ts';
import type { ChartData } from '../server/karta/chart.ts';
import { useAnswer } from './api.ts';
import { ChartPage } from './ChartPage.tsx';
import { type Conditions, type Karta, KartaContext, useKarta, useUi } from './context.ts';
import { ForecastPage, ForecastsPage } from './Forecasts.tsx';
import { MonthPage } from './Month.tsx';
import { Loaded, Notice } from './Page.tsx';
import { Rail } from './Rail.tsx';
import { PortraitPage, ReadingPage } from './Reading.tsx';
import { RetroPage } from './Retro.tsx';
import type { Go, Route } from './route.ts';
import { type Favorite, type SavedChart, charts, favorites, shortNames, toggleFavorite } from './saved.ts';
import type { Source } from './search.ts';
import { SearchPage } from './SearchPage.tsx';
import { partsOf, readingSources, sourcesOf, useComputed } from './sources.ts';
import { type Kind, type Step, findStep, groupName, kindsOf, stepLabel, stepsOf } from './steps.ts';
import { SynastryPage } from './Synastry.tsx';
import { YearPage } from './Year.tsx';

function Screen({ step }: { step: Step }) {
  switch (step.group) {
    case 'reading': return step.view === 'portrait' ? <PortraitPage step={step} /> : <ReadingPage step={step} />;
    case 'forecasts': return <ForecastsPage />;
    case 'month': return <MonthPage />;
    case 'year': return <YearPage />;
    case 'retro': return <RetroPage />;
    case 'synastry': return <SynastryPage step={step} />;
    case 'chart': return <ChartPage />;
    default: return <ForecastPage key={step.group} kind={step.group} step={step} />;
  }
}

/** Назад і далі; крок з іншої частини маршруту зветься її назвою. */
function Around({ steps, step }: { steps: Step[]; step: Step }) {
  const ui = useUi();
  const { go } = useKarta();
  const i = steps.indexOf(step);
  const [previous, next] = [steps[i - 1], steps[i + 1]];
  const name = ({ group, num, label }: Step) => (group === step.group || group === 'reading' ? stepLabel({ num, label }) : groupName(ui, group));
  const to = ({ view }: Step) => () => go({ view, item: undefined, back: undefined });
  return (
    <nav className="nc-stepnav">
      {previous ? <button type="button" className="nc-btn" onClick={to(previous)}>← {name(previous)}</button> : <span />}
      {next && <button type="button" className="nc-btn nc-main" onClick={to(next)}>{fill(ui.steps.next, { step: name(next) })}</button>}
    </nav>
  );
}

/** Обраний пункт, якого вже немає в розрахунку. */
function Missing({ favorite, onRemove }: { favorite: Favorite; onRemove: () => void }) {
  const { favorites: T } = useUi();
  return (
    <div className="nc-fav-kept">
      <Notice kind="warning">{T.missing}</Notice>
      <div className="nc-search-section">{favorite.section}</div><b>{favorite.title}</b>{favorite.excerpt && <p className="nc-hit-text">{favorite.excerpt}</p>}
      <button type="button" className="nc-btn" onClick={onRemove}>{T.remove}</button>
    </div>
  );
}

interface Props { chart: SavedChart; request: object; route: Route; go: Go; today: string; short: boolean; setShort: (short: boolean) => void; children: ReactNode }
export function Opened({ children, ...props }: Props) {
  const reply = useAnswer('chart', props.request);
  const { form } = useUi();
  /** Доки рахується нова система домів, на екрані лишається попередня. */
  const shown = useRef<ChartData>(undefined);
  if (reply.data) shown.current = reply.data;
  const data = shown.current;
  if (!data) return <main className="nc-card-page">{children || <Loaded of={reply} name="chart" error={form.failed}>{() => null}</Loaded>}</main>;
  return <WithData {...props} data={data}>{children}</WithData>;
}

const kindOf = ({ view }: Favorite) => view.split('.')[0] as Kind;
function WithData({ chart, data, request, route, go, today, short, setShort, children }: Props & { data: ChartData }) {
  const ui = useUi();
  const [conditions, setConditions] = useState<Conditions>({ day: today, place: undefined, other: '' });
  const others = charts.use().filter(({ id }) => id !== chart.id);
  const picked = others.findIndex(({ id }) => id === conditions.other);
  const other = others[picked];
  const otherName = other && shortNames(others, ui)[picked]!;
  const requests = useMemo<Karta['requests']>(() => {
    const dated = { ...request, date: conditions.day };
    const placed = { ...dated, ...(conditions.place && { place: conditions.place }) };
    return {
      transits: dated, month: dated, retro: dated, progressions: dated, solar: placed, year: placed, today: { ...request, date: today },
      synastry: other ? { ...request, date: conditions.day, other: other.birth, who: { label: otherName, name: other.name, ...(other.genitive !== undefined && { genitive: other.genitive }) } } : null,
    };
  }, [request, conditions, other, otherName, today]);
  const computed = useComputed(requests);
  const steps = stepsOf(ui, data.reading.sections, partsOf(computed));
  const step = findStep(steps, route.view);
  const change = (next: Partial<Conditions>) => setConditions((all) => ({ ...all, ...next }));
  const karta: Karta = {
    chart, data, route, go, conditions, change, requests, short, setShort,
    open: ({ view, item }, back) => {
      setMissing(undefined);
      go({ view, item, back });
    },
  };

  const [seen, setSeen] = useState<ReadonlySet<string>>(new Set());
  useEffect(() => setSeen((all) => (all.has(step.view) ? all : new Set(all).add(step.view))), [step.view]);
  const [query, setQuery] = useState('');
  const sources = useMemo<Source[]>(() => [...readingSources(data), ...[...kindsOf(ui), 'synastry' as const].flatMap((kind) => sourcesOf(computed, kind))], [data, ...Object.values(computed), ui]);

  /** Обране відкриваємо, коли його прогноз пораховано: пункт за цей час міг зникнути. */
  const [wanted, want] = useState<Favorite>();
  const [missing, setMissing] = useState<Favorite>();
  const openFavorite = (favorite: Favorite) => {
    const { day, place, other: second } = favorite.context;
    const isReading = !day && !second;
    setMissing(undefined);
    if (!isReading) {
      change({ ...(day && { day }), place, ...(second && { other: second }) });
      go({ view: kindOf(favorite), item: undefined, back: undefined });
    }
    want(favorite);
  };
  useEffect(() => {
    if (!wanted) return;
    const isReading = !wanted.context.day && !wanted.context.other;
    const kind = kindOf(wanted);
    if (!isReading && !computed[kind]) return;
    const all = isReading ? readingSources(data) : sourcesOf(computed, kind);
    const inside = all.flatMap(({ view, section }) => [...section.items, ...(section.minor?.items ?? [])].map((item) => ({ view, item })));
    const found = inside.find(({ view, item }) => item.key === wanted.item && view === wanted.view) ?? inside.find(({ item }) => item.title === wanted.title);
    want(undefined);
    if (found) go({ view: found.view, item: found.item.key, back: undefined });
    else setMissing(wanted);
  });

  const isSearch = route.view === 'search' && ui.search;
  return (
    <KartaContext value={karta}>
      <div className="nc-app">
        <Rail steps={steps} step={step} seen={seen} onFavorite={openFavorite} />
        <main className="nc-card-page">
          {missing && <Missing favorite={missing} onRemove={() => {
            if (favorites.get().includes(missing)) toggleFavorite(missing);
            setMissing(undefined);
          }} />}
          {children || (isSearch ? <SearchPage sources={sources} query={query} setQuery={setQuery} onLong={() => setShort(false)} /> : <><Screen step={step} /><Around steps={steps} step={step} /></>)}
        </main>
        {route.back && <button type="button" className="nc-back-wheel" onClick={() => go({ view: route.back!, item: undefined, back: undefined })}>{ui.chart.back}</button>}
      </div>
    </KartaContext>
  );
}
