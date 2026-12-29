/** Сумісність: вибір людини, її дані й порівняння двох карт. */
import { useEffect, useState } from 'react';
import type { Element } from '../lib/astrology.ts';
import { genitive } from '../lib/names.ts';
import { cap, fill } from '../lib/text.ts';
import type { ChartKey } from '../server/natal/chart.ts';
import type { SynastryPage as PageData } from '../server/karta/synastry.ts';
import type { Nature } from '../server/reading/facts.ts';
import { useAnswer } from './api.ts';
import { elementVars, vars } from './Balance.tsx';
import { BirthForm } from './BirthForm.tsx';
import { Help, SavedCalcs } from './Controls.tsx';
import { useKarta, useUi } from './context.ts';
import { Overview, PartPage } from './Forecasts.tsx';
import { ElementIcon } from './icons.tsx';
import { Loaded, Notice, Page } from './Page.tsx';
import { type SavedChart, charts, editChart, saveCalc, saveChart, shortNames } from './saved.ts';
import type { Step } from './steps.ts';
import { Link } from './text.tsx';
import { NATURE_COLORS } from './Timeline.tsx';

/** Межі балів і назви рівнів — за шкалою Чіро Дішеполо. */
const LIMITS = [5, 10, 15, 20, 30];
const SCALE_MAX = 30;
const RADIUS = 80;
const ARC = `M20 100 A${RADIUS} ${RADIUS} 0 0 1 180 100`;
const SHORT_NAME: Partial<Record<ChartKey, string>> = { ascendant: 'Asc' };
const useGlyph = () => {
  const { points } = useUi();
  return (key: ChartKey) => SHORT_NAME[key] ?? points[key].glyph;
};

function Gauge({ value, label }: { value: number; label: string }) {
  const length = Math.PI * RADIUS;
  const tick = (limit: number) => {
    const angle = Math.PI * (1 - limit / SCALE_MAX);
    const at = (r: number) => ({ x: 100 + r * Math.cos(angle), y: 100 - r * Math.sin(angle) });
    return <line key={limit} x1={at(RADIUS - 12).x} y1={at(RADIUS - 12).y} x2={at(RADIUS + 12).x} y2={at(RADIUS + 12).y} className="tick" />;
  };
  return (
    <svg className="nc-sy-gauge" viewBox="0 0 200 112" role="img" aria-label={label}>
      <defs><linearGradient id="gauge" x1="0" x2="1"><stop offset="0" stopColor="#e3c6a2" /><stop offset="1" stopColor="#8a3f16" /></linearGradient></defs>
      <path d={ARC} className="track" /><path d={ARC} className="value" stroke="url(#gauge)" strokeDasharray={`${length * Math.min(value, SCALE_MAX) / SCALE_MAX} ${length}`} />
      {LIMITS.slice(0, -1).map(tick)}
      <text x="100" y="86" fontSize="40" fontWeight="600">{value}</text>
      <text x="100" y="104" fontSize="11" className="of">/ {SCALE_MAX}+</text>
    </svg>
  );
}

export function OverviewCard({ page: { score: { value, low, high, rules }, elements } }: { page: PageData }) {
  const { synastry: T, balance: { elements: names } } = useUi();
  const level = (score: number) => T.levels[LIMITS.findIndex((limit) => score < limit)] ?? T.top;
  const [from, to] = [level(low), level(high)];
  return (
    <div className="nc-sy">
      <div className="nc-sy-card">
        <div className="nc-sy-score">
          <Gauge value={value} label={fill(T.score, { score: value })} />
          <div className="nc-sy-level">{T.strength}: <b>{from === to ? from : `${from} — ${to}`}</b></div>
          <div className="nc-sy-levels">{T.levels.map((name) => <span key={name} className={name === level(value) ? 'nc-sy-on' : undefined}>{name}</span>)}</div>
        </div>
        <ul className="nc-sy-rules">{rules.length ? rules.map(({ text, points }) => <li key={text}><b>+{points}</b> {text}</li>) : <li className="nc-sy-muted">{T.none}</li>}</ul>
      </div>
      <div className="nc-sy-card">
        <h2 className="nc-sy-head">{T.elements}</h2>
        <div className="nc-sy-legend"><span className="nc-sy-key" />{T.you} <span className="nc-sy-key nc-sy-they" />{T.other}</div>
        {(Object.entries(elements.mine) as [Element, number][]).map(([element, mine], i) => (
          <div key={element} className="nc-sy-el" style={{ ...elementVars(element), ...vars({ i }) }}>
            <ElementIcon element={element} className="nc-sy-el-icon" />
            <div className="nc-sy-el-name">{names[element]}</div>
            <div className="nc-sy-el-bars">{[mine, elements.theirs[element]].map((n, k) => <div key={k} className={`nc-sy-bar ${k ? 'nc-sy-they' : ''}`}><span style={vars({ w: `${n * 10}%` })} /><b>{n}</b></div>)}</div>
          </div>
        ))}
      </div>
    </div>
  );
}

export function LinksCard({ links }: { links: PageData['links'] }) {
  const { synastry: T, points, aspects } = useUi();
  const glyph = useGlyph();
  const order = Object.keys(points) as ChartKey[];
  const [rows, cols] = [order.filter((key) => links.some(({ a }) => a === key)), order.filter((key) => links.some(({ b }) => b === key))];
  const count = (nature: Nature) => links.filter((x) => x.nature === nature).length;
  if (!links.length) return null;
  return (
    <div className="nc-sy"><div className="nc-sy-card nc-sy-wide">
      <h2 className="nc-sy-head">{T.links}</h2>
      <div className="nc-sy-split">{(['soft', 'conj', 'hard'] as const).map((nature) => <span key={nature} style={vars({ w: `${count(nature) * 100 / links.length}%`, c: NATURE_COLORS[nature] })} />)}</div>
      <div className="nc-sy-nlegend">{(['soft', 'conj', 'hard'] as const).map((nature) => <span key={nature}><i style={{ background: NATURE_COLORS[nature] }} />{T.nature[nature]} — {count(nature)}</span>)}</div>
      <div className="nc-sy-grid" style={vars({ cols: cols.length })}>
        <div className="nc-sy-cell nc-sy-corner"><span>{T.cornerYou}<br />{T.cornerOther}</span></div>
        {cols.map((key) => <div key={key} className="nc-sy-cell nc-sy-colhead" title={points[key].name}>{glyph(key)}</div>)}
        {rows.flatMap((row, r) => [
          <div key={row} className="nc-sy-cell nc-sy-rowhead" title={points[row].name}>{glyph(row)}</div>,
          ...cols.map((col, c) => {
            const link = links.find(({ a, b }) => a === row && b === col);
            if (!link) return <div key={row + col} className="nc-sy-cell nc-sy-empty" />;
            return (
              <div key={row + col} className="nc-sy-cell">
                <Link to={{ view: 'synastry.aspects', item: link.item }} label={link.title} className="nc-sy-dot" style={vars({ c: NATURE_COLORS[link.nature], s: `${Math.round(16 + (6 - Math.min(link.orb, 6)) * 2.6)}px`, i: r + c })}>{aspects[link.aspect].glyph}</Link>
              </div>
            );
          }),
        ])}
      </div>
      <p className="nc-sy-note">{T.bigger}</p>
    </div></div>
  );
}

/** Дім 1 починається ліворуч, далі проти годинникової стрілки. */
const at = (radius: number, angle: number) => [130 + radius * Math.cos(angle), 130 - radius * Math.sin(angle)].map((x) => x.toFixed(1)).join(' ');
const STEP = Math.PI / 6;
type Houses = NonNullable<PageData['houses'][string]>;
function HousesWheel({ houses }: { houses: Houses['houses'] }) {
  const { synastry: T, points } = useUi();
  const [outer, inner, middle] = [124, 58, 92];
  return (
    <svg className="nc-sy-wheel" viewBox="0 0 260 260" role="img" aria-label={T.wheel}>
      <circle cx="130" cy="130" r={outer} className="rim" />
      {T.houseWord.map((_, i) => {
        const [from, to] = [Math.PI + i * STEP, Math.PI + (i + 1) * STEP];
        const planets = houses.find(({ house }) => house === i + 1)?.planets ?? [];
        const text = (radius: number, angle: number) => ({ x: 130 + radius * Math.cos(angle), y: 130 - radius * Math.sin(angle) });
        const number = text(inner + 12, from + STEP / 2);
        return (
          <g key={i}>
            <path d={`M${at(inner, from)}L${at(outer, from)}A${outer} ${outer} 0 0 0 ${at(outer, to)}L${at(inner, to)}A${inner} ${inner} 0 0 1 ${at(inner, from)}Z`} className={planets.length ? 'busy' : 'free'} />
            <text x={number.x} y={number.y + 3} fontSize="9" className="number">{i + 1}</text>
            {planets.map((key, k) => {
              const place = text(middle + (planets.length > 3 && k % 2 ? 8 : 0), from + STEP / 2 + (k - (planets.length - 1) / 2) * STEP * .27);
              return <text key={key} x={place.x} y={place.y + 6} fontSize="17" className="planet">{points[key].glyph}</text>;
            })}
          </g>
        );
      })}
      <circle cx="130" cy="130" r={inner} className="hub" /><text x="130" y="135" fontSize="14" className="planet">{T.houses}</text>
    </svg>
  );
}
export function HousesCard({ of: { title, houses }, view }: { of: Houses; view: string }) {
  const { synastry: T, points } = useUi();
  if (!houses.length) return null;
  return (
    <div className="nc-sy">
      <div className="nc-sy-card nc-sy-center"><HousesWheel houses={houses} /></div>
      <div className="nc-sy-card">
        <h2 className="nc-sy-head">{title}</h2>
        <div className="nc-sy-housegrid">
          {T.houseWord.map((word, i) => {
            const busy = houses.find(({ house }) => house === i + 1);
            const body = <><b>{i + 1}</b> {word}<span className="nc-sy-chips">{busy?.planets.map((key) => <span key={key} title={points[key].name}>{points[key].glyph}</span>)}</span></>;
            return busy ? <Link key={word} to={{ view, item: busy.item }} className="nc-sy-house nc-sy-busy">{body}</Link> : <div key={word} className="nc-sy-house">{body}</div>;
          })}
        </div>
      </div>
    </div>
  );
}
/** Дві карти сходяться в одну. */
export const CompositeCard = () => {
  const { synastry: T } = useUi();
  return (
    <div className="nc-sy"><div className="nc-sy-card nc-sy-center nc-sy-wide">
      <svg className="nc-sy-merge" viewBox="0 0 120 80" role="img" aria-label={T.we}><circle className="l" cx="46" cy="40" r="26" /><circle className="r" cx="74" cy="40" r="26" /><circle className="m" cx="60" cy="40" r="5" /></svg>
      <p className="nc-sy-note">{T.middle}</p>
    </div></div>
  );
};

/** Ім'я й «Кого?» другої людини: зберігаються, щойно поле змінили. */
function Names({ other }: { other: SavedChart }) {
  const { synastryPage: T, genitive: G, synastry: S, form } = useUi();
  const guess = other.genitive ?? genitive(other.name);
  const [name, setName] = useState(other.name);
  const [whom, setWhom] = useState(guess);
  const [saved, setSaved] = useState(false);
  const keep = (change: Partial<SavedChart>) => {
    editChart(other.id, change);
    setSaved(true);
  };
  return (
    <>
      <div className="nc-row">
        <div className="nc-field nc-grow"><label htmlFor="other-name">{T.NAME_EDIT_NAME} <Help>{T.NAME_EDIT_NAME_HELP}</Help></label>
          <input id="other-name" type="text" value={name} placeholder={form.noName} maxLength={60} onChange={({ target }) => setName(target.value)} onBlur={() => name.trim() !== other.name && keep({ name: name.trim() })} /></div>
        {G && (
          <div className="nc-field nc-grow"><label htmlFor="other-whom">{G.NAME_EDIT_GEN} <Help>{G.NAME_EDIT_GEN_HELP}</Help></label>
            <input id="other-whom" type="text" value={whom} maxLength={60} onChange={({ target }) => setWhom(target.value)} onBlur={() => whom.trim() !== guess && keep({ genitive: whom.trim() })} /></div>
        )}
      </div>
      {saved && <p className="nc-caption" role="status">{S.added}</p>}
      {!other.name && <p className="nc-caption">{T.NONAME_HINT}</p>}
    </>
  );
}

export function SynastryPage({ step }: { step: Step }) {
  const ui = useUi();
  const { steps, synastryPage: T, forecast: F } = ui;
  const { chart, requests, conditions: { other }, change } = useKarta();
  const others = charts.use().filter(({ id }) => id !== chart.id);
  const names = shortNames(others, ui);
  const picked = others.find(({ id }) => id === other);
  const reply = useAnswer('synastry', requests.synastry);
  const { data } = reply;
  const calculate = (id: string) => {
    change({ other: id });
    saveCalc({ chart: chart.id, kind: 'synastry', other: id });
  };
  const [adding, setAdding] = useState(false);
  useEffect(() => setAdding(false), [other]);

  const part = data && step.view.split('.')[1];
  if (data && part) {
    const houses = data.houses[part];
    const above = part === 'overview' ? <OverviewCard page={data} /> : part === 'aspects' ? <LinksCard links={data.links} /> : part === 'composite' ? <CompositeCard /> : houses && <HousesCard of={houses} view={step.view} />;
    return <PartPage kind="synastry" step={step} page={data} context={{ other }} above={above} />;
  }
  return (
    <Page kicker={steps.synastry} title={steps.synastry} lead={F.synastryLead}>
      {others.length > 0 && (
        <>
          <SavedCalcs kind="synastry" />
          <div className="nc-row">
            <div className="nc-field nc-grow"><label htmlFor="other">{T.PICK_LABEL} <Help>{F.synastryPickHelp}</Help></label>
              <select id="other" value={picked?.id ?? ''} onChange={({ target }) => calculate(target.value)}>
                <option value="" disabled>{T.PICK_LABEL}…</option>{others.map((x, i) => <option key={x.id} value={x.id}>{names[i]}</option>)}
              </select></div>
          </div>
          {picked && <Names key={picked.id} other={picked} />}
        </>
      )}
      {!others.length && <Notice>{T.PICK_EMPTY}</Notice>}
      <details className="nc-details" open={!others.length || adding} onToggle={({ currentTarget }) => setAdding(currentTarget.open)}>
        <summary>{T.ADD_TITLE}</summary>
        <p className="nc-caption">{T.ADD_HINT}</p>
        <BirthForm key={others.length} submit={F.addSave} missing={T.ADD_MISSING} onSubmit={(person) => calculate(saveChart(person, chart.id).id)} />
      </details>
      {picked ? <Loaded of={reply} name="synastry" error={F.synastryFailed}>{(page) => <Overview of={page} />}</Loaded> : others.length > 0 && <Notice>{T.PICK_HINT}</Notice>}
    </Page>
  );
}
