/** Коло й таблиці: де стоять планети, куспіди домів і аспекти. */
import { type ReactNode, useState } from 'react';
import type { AspectRow } from '../server/karta/chart.ts';
import { isText } from '../lib/glyphs.ts';
import type { ChartKey } from '../server/natal/chart.ts';
import { ask } from './api.ts';
import { useKarta, useUi } from './context.ts';
import { download } from './download.ts';
import { Page } from './Page.tsx';
import { settings } from './saved.ts';
import { Glyph, Pieces } from './text.tsx';
import { WheelView } from './Wheel.tsx';

const Point = ({ of, name }: { of: ChartKey; name: string }) => {
  const { glyph } = useUi().points[of];
  return isText(glyph) ? name : <><Glyph>{glyph}</Glyph> {name}</>;
};
const Table = ({ head, children }: { head: ReactNode; children: ReactNode }) => <div className="nc-table-wrap"><table className="nc-table"><thead><tr>{head}</tr></thead><tbody>{children}</tbody></table></div>;
function Aspects({ rows }: { rows: AspectRow[] }) {
  const { chart: T, aspects } = useUi();
  const sign = new Map(Object.values(aspects).map(({ name, glyph }) => [name, glyph]));
  return (
    <Table head={<><th>{T.first}</th><th>{T.aspect}</th><th>{T.second}</th><th className="nc-num">{T.orb}</th></>}>
      {rows.map(({ a, b, names, aspect, orb }) => (
        <tr key={`${a}-${aspect}-${b}`}><td><Point of={a} name={names[0]} /></td><td>{sign.has(aspect) && <Glyph>{sign.get(aspect)!}</Glyph>} {aspect}</td><td><Point of={b} name={names[1]} /></td><td className="nc-num">{orb}</td></tr>
      ))}
    </Table>
  );
}

function SvgButton() {
  const { chart: T, forecast } = useUi();
  const { chart: { birth, name } } = useKarta();
  const { houses, wheel, wheelLang } = settings.use();
  const [state, setState] = useState<'busy' | 'failed'>();
  const save = async () => {
    setState('busy');
    try {
      const { svg } = await ask('svg', { lang: wheelLang, houses, theme: wheel, person: birth, name });
      download(new Blob([svg], { type: 'image/svg+xml' }), 'natal_chart.svg');
      setState(undefined);
    } catch { setState('failed'); }
  };
  return <button type="button" className="nc-btn" title={T.svgHelp} disabled={state === 'busy'} onClick={() => void save()}>{state === 'failed' ? forecast.again : T.svg}</button>;
}

export function ChartPage() {
  const { chart: T, steps, noTime } = useUi();
  const { data: { tables, wheel, spots, wheelNote, reading } } = useKarta();
  const [tab, setTab] = useState(0);
  const { points, cusps, majors, minors } = tables;
  const minor = reading.sections.find(({ minor: x }) => x)?.minor;
  const tabs: [title: string, content: ReactNode][] = [
    [T.planets, (
      <Table head={<><th>{T.object}</th><th>{T.position}</th>{cusps.length > 0 && <th className="nc-num">{T.house}</th>}</>}>
        {points.map(({ key, name, position, house }) => <tr key={key}><td><Point of={key} name={name} /></td><td className="nc-pos"><Pieces pieces={position} /></td>{cusps.length > 0 && <td className="nc-num">{house}</td>}</tr>)}
      </Table>
    )],
    ...(cusps.length ? [[T.cusps, (
      <Table head={<><th>{T.house}</th><th>{T.cusp}</th></>}>{cusps.map(({ house, position }) => <tr key={house}><td>{house}</td><td className="nc-pos"><Pieces pieces={position} /></td></tr>)}</Table>
    )] as [string, ReactNode]] : []),
    [T.aspects, <><Aspects rows={majors} />{minors.length > 0 && <><h2 className="nc-subhead nc-gap">{minor?.title}</h2><Aspects rows={minors} /></>}</>],
  ];
  return (
    <Page kicker={steps.chart} title={steps.chart} actions={<SvgButton />} lead={cusps.length ? T.lead : noTime.CHART_LEAD}>
      <div className="nc-chart">
        <div>
          <WheelView wheel={wheel} title={T.wheelAlt} spots={spots} />
          <p className="nc-wheel-hint">{cusps.length ? T.wheelHint : T.wheelHintNoTime}</p>
          {wheelNote && <p className="nc-wheel-hint">{wheelNote}</p>}
        </div>
        <div>
          <div className="nc-tabs" role="tablist">{tabs.map(([title], i) => <button key={title} type="button" role="tab" aria-selected={i === tab} onClick={() => setTab(i)}>{title}</button>)}</div>
          <div role="tabpanel">{tabs[Math.min(tab, tabs.length - 1)]![1]}</div>
        </div>
      </div>
    </Page>
  );
}
