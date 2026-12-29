/** Налаштування й усе збережене на пристрої. */
import { type ReactNode, useEffect, useState } from 'react';
import { HOUSE_SYSTEMS } from '../lib/person.ts';
import { LANGS, fill } from '../lib/text.ts';
import { PALETTES } from '../wheel/themes.ts';
import { useCalcLabel } from './Controls.tsx';
import { useUi } from './context.ts';
import { Notice } from './Page.tsx';
import { type Settings, WHEEL_THEMES, calcs, chartLabel, charts, clearCharts, removeChart, settings } from './saved.ts';
import { canStore } from './stored.ts';

const Block = ({ title, note, children }: { title: string; note?: string; children: ReactNode }) => <section className="nc-set"><h2 className="nc-set-title">{title}</h2>{note && <p className="nc-caption">{note}</p>}{children}</section>;
/** Рядок зі списку: видалення перепитує. */
function Saved({ label, note, confirm, onRemove }: { label: string; note?: string; confirm: string; onRemove: () => void }) {
  const { settings: T } = useUi();
  return (
    <li>
      <span>{label}</span>
      <details className="nc-remove"><summary>{T.remove}</summary><div>{note && <p className="nc-caption">{note}</p>}<button type="button" className="nc-btn nc-main" onClick={onRemove}>{confirm}</button></div></details>
    </li>
  );
}
function ClearAll({ label, title, confirm, onClear }: { label: string; title?: string; confirm: string; onClear: () => void }) {
  const [isSure, setSure] = useState(false);
  return (
    <div className="nc-row nc-clear">
      <label className="nc-check" title={title}><input type="checkbox" checked={isSure} onChange={({ target }) => setSure(target.checked)} />{label}</label>
      <button type="button" className="nc-btn" disabled={!isSure} onClick={onClear}>{confirm}</button>
    </div>
  );
}

export function SettingsPage({ children, onShort }: { children?: ReactNode; onShort: () => void }) {
  const ui = useUi();
  const { settings: T, houseSystems, wheelThemes, read } = ui;
  const now = settings.use();
  const [all, done] = [charts.use(), calcs.use()];
  const calcLabel = useCalcLabel();
  const [isBlocked, setBlocked] = useState(false);
  useEffect(() => setBlocked(!canStore()), []);
  const set = (change: Partial<Settings>) => settings.set({ ...now, ...change });
  return (
    <>
      <div className="nc-top"><span className="nc-kicker">{T.kicker}</span></div>
      <h1 className="nc-step-title">{T.title}</h1>
      {children}
      <Block title={T.calculation}>
        <fieldset className="nc-cards"><legend>{T.houses}</legend>
          {HOUSE_SYSTEMS.map((key) => <label key={key} className="nc-pick"><input type="radio" name="houses" checked={now.houses === key} onChange={() => set({ houses: key })} /><b>{houseSystems[key].name}</b><small>{houseSystems[key].note}</small></label>)}
        </fieldset>
        <p className="nc-caption">{T.aspects}</p>
      </Block>
      <Block title={T.wheel}>
        <fieldset className="nc-cards nc-cards-4"><legend>{T.colors}</legend>
          {WHEEL_THEMES.map((theme) => (
            <label key={theme} className="nc-pick"><input type="radio" name="wheel" checked={now.wheel === theme} onChange={() => set({ wheel: theme })} /><b>{wheelThemes[theme]}</b>
              <span className="nc-swatches" style={{ background: PALETTES[theme].paper }}>{[...PALETTES[theme].signs, PALETTES[theme].ink].map((color, i) => <i key={i} style={{ background: color }} />)}</span></label>
          ))}
        </fieldset>
        {ui.lang === 'uk' && (
          <fieldset className="nc-field nc-radios"><legend>{T.language}</legend>
            {LANGS.map(({ code, name }) => <label key={code}><input type="radio" name="wheelLang" checked={now.wheelLang === code} onChange={() => set({ wheelLang: code })} />{name}</label>)}
          </fieldset>
        )}
      </Block>
      <Block title={T.reading}>
        <label className="nc-check"><input type="checkbox" role="switch" checked={now.short} onChange={({ target }) => {
          set({ short: target.checked });
          onShort();
        }} />{T.short}</label>
        <p className="nc-caption">{read.help}</p>
      </Block>
      <Block title={T.charts} note={T.chartsNote}>
        {isBlocked && <Notice kind="warning">{T.blocked}</Notice>}
        {all.length ? <ul className="nc-saved">{all.map((x) => <Saved key={x.id} label={chartLabel(x, ui)} note={T.removeNote} confirm={T.removeChart} onRemove={() => removeChart(x.id)} />)}</ul> : <p className="nc-caption">{T.noCharts}</p>}
        {all.length > 1 && <ClearAll label={T.clear} title={fill(T.clearHelp, { n: all.length })} confirm={T.clearSure} onClear={clearCharts} />}
      </Block>
      <Block title={T.calcs} note={T.calcsNote}>
        {done.length ? <ul className="nc-saved">{done.map((x) => <Saved key={x.id} label={calcLabel(x)} confirm={T.removeCalc} onRemove={() => calcs.set(done.filter((y) => y !== x))} />)}</ul> : <p className="nc-caption">{T.noCalcs}</p>}
        {done.length > 1 && <ClearAll label={T.clearCalcs} confirm={T.clearCalcsSure} onClear={() => calcs.set([])} />}
      </Block>
      <p className="nc-caption">{T.footer}</p>
    </>
  );
}
