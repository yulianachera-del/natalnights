/** «Календар ретроградності»: стан на обрану дату, рік однією смугою й кожен цикл докладно. */
import { LAST_DATE, addDays } from '../lib/dates.ts';
import { cap } from '../lib/text.ts';
import type { RetroPage as PageData } from '../server/karta/forecasts.ts';
import { useAnswer } from './api.ts';
import { DayField, SavedCalcs } from './Controls.tsx';
import { useKarta, useUi } from './context.ts';
import { Item } from './Item.tsx';
import { At, Loaded, Page } from './Page.tsx';
import { Link } from './text.tsx';

const HORIZON = 365;
const PLANETS = ['mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'] as const;

function Strip({ page: { start, end, items, months } }: { page: PageData }) {
  const { retroPage: T, points } = useUi();
  const at = (day: string) => (Date.parse(day) - Date.parse(start)) / (Date.parse(end) - Date.parse(start)) * 100;
  const cut = (day: string) => Math.min(100, Math.max(0, at(day)));
  const target = (item: string) => ({ view: 'retro', item });
  return (
    <div className="nc-rt-chart">
      <div className="nc-rt-row nc-rt-axis">
        <span className="nc-rt-name" />
        <div className="nc-rt-track">
          {months.map(({ day, label }, i) => <span key={day} className={`nc-rt-tick ${/^\d/.test(label) ? 'nc-rt-year' : i % 2 ? 'nc-rt-odd' : ''}`} style={{ left: `${at(day)}%` }}>{label}</span>)}
        </div>
      </div>
      {PLANETS.map((planet) => (
        <div key={planet} className="nc-rt-row">
          <span className="nc-rt-name">{points[planet].name}</span>
          <div className="nc-rt-track">
            {items.filter((x) => x.planet === planet).flatMap(({ key, spans }) => [
              ...spans.filter((x) => x.end > start && x.start < end).map(({ phase, start: from, end: to, label }) => (
                <Link key={key + phase} to={target(key)} label={`${label}. ${T.GO_HINT}`} className={`nc-rt-go nc-rt-seg nc-rt-${phase}`} style={{ left: `${cut(from)}%`, width: `${cut(to) - cut(from)}%` }}>{''}</Link>
              )),
              ...spans.filter(({ phase }) => phase === 'retro').flatMap(({ start: from, end: to, label }) => ([['℞', from], ['D', to]] as const)
                .filter(([, day]) => day >= start && day <= end)
                .map(([mark, day]) => <Link key={key + mark} to={target(key)} label={`${label}. ${T.GO_HINT}`} className="nc-rt-go nc-rt-st" style={{ left: `${at(day)}%` }}>{mark}</Link>)),
            ])}
            <i className="nc-rt-today" style={{ left: 0 }} title={T.TODAY_MARK} />
          </div>
        </div>
      ))}
    </div>
  );
}

function Calendar({ page }: { page: PageData }) {
  const { retroPage: T, points } = useUi();
  const { title, dateText, start, items } = page;
  const now = items.filter(({ state }) => state);
  return (
    <div className="nc-rt">
      <h2 className="nc-rt-h">{T.NOW_TITLE}: {dateText}</h2>
      {now.length ? <ul className="nc-rt-now">{now.map(({ key, planet, state }) => <li key={key}><Link to={{ view: 'retro', item: key }} label={T.GO_HINT} className="nc-rt-go"><b>{points[planet].name}</b> — {state!.text}</Link></li>)}</ul> : <p>{T.NOW_NONE}</p>}
      <h2 className="nc-rt-h">{T.TIMELINE_TITLE}</h2>
      <div className="nc-rt-legend">
        {T.LEGEND.map(([phase, text]) => <span key={phase}><i className={`nc-rt-${phase}`} />{text}</span>)}
        <span><b>℞ / D</b> — {T.STATIONS}</span>
      </div>
      <Strip page={page} />
      <p className="nc-rt-about">{T.SHADOW_ABOUT.split('**').map((text, i) => (i % 2 ? <b key={i}>{text}</b> : text))}</p>
      <h2 className="nc-rt-h">{T.CYCLES_TITLE}</h2>
      {items.map((x) => {
        const isPast = !x.state && x.spans.at(-1)!.end < start;
        return (
          <div key={x.key} className={`nc-rt-card ${isPast ? 'nc-rt-dim' : ''}`}>
            {(x.state || isPast) && <span className={`nc-rt-badge ${isPast ? 'nc-rt-past' : ''}`}>{x.state ? cap(x.state.text) : T.PAST}</span>}
            <Item item={x} section={title} first><ul className="nc-rt-rows">{x.facts.map((fact, i) => <li key={fact} className={`nc-rt-r${i}`}>{fact}</li>)}</ul></Item>
          </div>
        );
      })}
      <p className="nc-rt-note">{T.PAGE_NOTE}</p>
    </div>
  );
}

export function RetroPage() {
  const { steps, retroPage: T } = useUi();
  const { requests, conditions: { day } } = useKarta();
  return (
    <Page kicker={steps.retro} title={steps.retro} lead={T.LEAD}>
      <DayField kind="retro" label={T.DAY_LABEL} help={T.DAY_HELP} max={addDays(LAST_DATE, -HORIZON)} />
      <SavedCalcs kind="retro" />
      <Loaded of={useAnswer('retro', requests.retro)} name="retro">{(page) => <At kind="retro" view="retro" context={{ day }}><Calendar page={page} /></At>}</Loaded>
    </Page>
  );
}
