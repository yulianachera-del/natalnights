/** Стартова сторінка й форма нової карти. */
import { useState } from 'react';
import { SIGNS, fill } from '../lib/text.ts';
import { BirthForm, type Person } from './BirthForm.tsx';
import { useUi } from './context.ts';
import { Notice } from './Page.tsx';
import { CHART_LIMIT, type SavedChart, chartLabel, charts, saveChart, wouldDrop } from './saved.ts';

const at = (radius: number, angle: number) => ({ x: 200 + radius * Math.cos(angle), y: 200 + radius * Math.sin(angle) });
const tick = (angle: number, from: number, to: number) => ({ x1: at(from, angle).x.toFixed(1), y1: at(from, angle).y.toFixed(1), x2: at(to, angle).x.toFixed(1), y2: at(to, angle).y.toFixed(1) });
const STEP = Math.PI / 6;
const TOP = -Math.PI / 2;
const DOTS = [[150, 110], [172, 96], [132, 128], [270, 252], [232, 300], [300, 170]] as const;
/** Гравюра кола — прикраса, а не чиясь карта. */
function HeroWheel() {
  const { brand: T, signs } = useUi();
  return (
    <figure className="nc-hero-wheel">
      <svg viewBox="0 0 400 400" role="img" aria-label={T.wheelAlt}>
        <circle cx="200" cy="200" r="190" strokeWidth="1.4" /><circle cx="200" cy="200" r="182" strokeWidth=".6" /><circle cx="200" cy="200" r="140" /><circle cx="200" cy="200" r="64" strokeWidth=".6" strokeDasharray="2 4" />
        {SIGNS.map((sign, i) => {
          const start = TOP + i * STEP;
          const { x, y } = at(162, start + STEP / 2);
          return (
            <g key={sign}>
              <line {...tick(start, 140, 190)} strokeWidth=".7" /><text x={x.toFixed(1)} y={(y + 7).toFixed(1)} className="glyph">{signs[sign].glyph}</text>
              {[1, 2, 3, 4, 5].map((k) => <line key={k} {...tick(start + k * STEP / 6, 177, 182)} strokeWidth=".5" />)}
            </g>
          );
        })}
        <g className="lines"><path d="M150 110 270 252M132 128 300 170" /><path d="M172 96 232 300" strokeDasharray="4 3" />{DOTS.map(([cx, cy]) => <circle key={cx} cx={cx} cy={cy} r="4.5" />)}<path className="star" d="M200 186l3 11 11 3-11 3-3 11-3-11-11-3 11-3z" /></g>
      </svg>
      <figcaption>{T.wheelNote}</figcaption>
    </figure>
  );
}

/** Що з попередньою картою і як до неї повернутися. */
function Previous({ chart, isSaved, onBack }: { chart: SavedChart; isSaved: boolean; onBack: () => void }) {
  const ui = useUi();
  const { newChart: T, settings: S } = ui;
  const label = chartLabel(chart, ui);
  const dropped = isSaved ? [] : wouldDrop(chart);
  return (
    <div className="nc-previous">
      {isSaved ? <p className="nc-caption">{fill(T.saved, { label })}</p> : <Notice kind="warning">{fill(T.unsaved, { label })}</Notice>}
      <div className="nc-row">
        <button type="button" className="nc-btn" onClick={onBack}>← {T.back}</button>
        {!isSaved && <button type="button" className="nc-btn nc-main" onClick={() => saveChart(chart)}>{T.savePrevious}</button>}
      </div>
      {dropped.length > 0 && <p className="nc-caption">{fill(S.limit, { n: CHART_LIMIT, when: S.limitSave, items: dropped.map((x) => chartLabel(x, ui)).join('; ') })}</p>}
    </div>
  );
}

interface StartProps { previous?: SavedChart; onBuild: (person: Person) => void; onBack: () => void }
export function Start({ previous, onBuild, onBack }: StartProps) {
  const ui = useUi();
  const { brand: T, newChart: N, form: F, settings: S } = ui;
  const all = charts.use();
  const [skips, skip] = useState(false);
  const isSaved = !previous || all.some(({ id }) => id === previous.id);
  return (
    <div className="nc-start">
      <div>
        <h1 className="nc-hero-title">{previous ? N.title : T.hero}</h1>
        {previous ? <Previous chart={previous} isSaved={isSaved} onBack={onBack} /> : <p className="nc-hero-lead">{T.lead}</p>}
        <div className="nc-start-form">
          <BirthForm history submit={F.build} onSubmit={onBuild} isBlocked={!isSaved && !skips} warn={(person) => {
            const dropped = wouldDrop(person, previous?.id);
            return (
              <>
                {!isSaved && <label className="nc-check" title={N.skipHelp}><input type="checkbox" checked={skips} onChange={({ target }) => skip(target.checked)} />{N.skipSaving}</label>}
                {dropped.length > 0 && <p className="nc-caption">{fill(S.limit, { n: CHART_LIMIT, when: S.limitBuild, items: dropped.map((x) => chartLabel(x, ui)).join('; ') })}</p>}
              </>
            );
          }} />
          <p className="nc-caption">{F.hint}</p>
        </div>
      </div>
      <HeroWheel />
    </div>
  );
}
