/** Десять планет за стихіями й хрестами. */
import type { CSSProperties } from 'react';
import type { Element } from '../lib/astrology.ts';
import type { Modality } from '../server/reading/facts.ts';
import type { Balance as BalanceData } from '../server/karta/view.ts';
import { useUi } from './context.ts';
import { ElementIcon, ModalityIcon } from './icons.tsx';

/** Світлий і темний колір стихії. */
export const ELEMENT_COLORS: Record<Element, [light: string, dark: string]> = {
  fire: ['#f3cbb8', '#b8603f'], earth: ['#ddd1b6', '#836c4a'], air: ['#cfdcee', '#4f74a3'], water: ['#bfdad4', '#3f7f78'],
};
export const MODALITY_COLORS: Record<Modality, string> = { cardinal: '#7b5ea7', fixed: '#4f74a3', mutable: '#2a9d8f' };
export const vars = (values: Record<string, string | number>) => Object.fromEntries(Object.entries(values).map(([key, value]) => [`--${key}`, value])) as CSSProperties;
export const elementVars = (element: Element) => vars({ light: ELEMENT_COLORS[element][0], dark: ELEMENT_COLORS[element][1] });
/** Різниця, з якої одна стихія помітно веде. */
const CLEAR_LEAD = 2;

export function Balance({ elements, modalities }: BalanceData) {
  const { balance: T, points } = useUi();
  const all = Object.entries(elements) as [Element, BalanceData['elements'][Element]][];
  const counts = all.map(([, planets]) => planets.length);
  const [top, low] = [Math.max(...counts), Math.min(...counts)];
  const isClear = top - low >= CLEAR_LEAD;
  const active = elements.fire.length + elements.air.length;
  const bar = <div className="nc-el-bar"><span /></div>;
  return (
    <div className="nc-balance">
      <div className="nc-el-grid">
        {all.map(([element, planets], i) => (
          <div key={element} className="nc-el" style={{ ...elementVars(element), ...vars({ w: `${planets.length * 10}%`, i }) }}>
            {isClear && planets.length === top && <span className="nc-el-badge">{T.leading}</span>}
            {isClear && planets.length === low && <span className="nc-el-badge nc-el-badge-quiet">{T.quietest}</span>}
            <ElementIcon element={element} className="nc-el-icon" />
            <div className="nc-el-name">{T.elements[element]}</div>
            <div className="nc-el-count"><b>{planets.length}</b>{T.of}</div>
            {bar}
            <div className="nc-el-planets">
              {planets.map((key) => <span key={key} className="nc-el-chip" title={points[key].name}>{points[key].glyph}<small>{points[key].name}</small></span>)}
              {!planets.length && <span className="nc-el-none">{T.none}</span>}
            </div>
            <div className="nc-el-key">{T.keys[element]}</div>
          </div>
        ))}
      </div>
      <div className="nc-pol">
        <div className="nc-pol-label">{T.active} <b>{active}</b></div>
        <div className="nc-pol-bar"><span className="nc-pol-a" style={vars({ w: `${active * 10}%` })} /><span className="nc-pol-r" style={vars({ w: `${100 - active * 10}%` })} /></div>
        <div className="nc-pol-label"><b>{10 - active}</b> {T.receptive}</div>
      </div>
      <div className="nc-pol-note">{T.note}</div>
      <div className="nc-mod-grid">
        {(Object.entries(modalities) as [Modality, number][]).map(([modality, n], i) => (
          <div key={modality} className="nc-mod" style={vars({ c: MODALITY_COLORS[modality], w: `${n * 10}%`, i })}>
            <ModalityIcon modality={modality} className="nc-mod-icon" />
            <div className="nc-mod-text"><div><b>{T.modalities[modality]}</b><span className="nc-mod-n">{n}</span></div>{T.short[modality]}{bar}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
