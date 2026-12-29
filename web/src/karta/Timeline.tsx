/** Транзити на рік уперед: смуга — період дії, кружечок — точний аспект. */
import { type KeyboardEvent, useContext } from 'react';
import type { Nature } from '../server/reading/facts.ts';
import type { Bar, Timeline as TimelineData } from '../server/karta/view.ts';
import { KartaContext, useUi } from './context.ts';

export const NATURE_COLORS: Record<Nature, string> = { conj: '#7b5ea7', soft: '#2a9d8f', hard: '#d1495b' };
const [WIDTH, LABEL, PAD] = [920, 230, 14];
const [TOP, ROW, BAR] = [36, 26, 14];
/** Вужча смуга не вмістить значка аспекту. */
const ROOM_FOR_GLYPH = 24;

export function Legend() {
  const { forecast: T } = useUi();
  return (
    <div className="nc-tl-legend">
      {(['conj', 'soft', 'hard'] as const).map((nature) => <span key={nature}><i style={{ background: NATURE_COLORS[nature] }} />{T.legend[nature]}</span>)}
      <span><i className="nc-tl-exact" />{T.exact}</span>
    </div>
  );
}

export function Timeline({ of: { rows, months, length } }: { of: TimelineData }) {
  const { points, aspects, forecast: T } = useUi();
  /** На папері натискати нема на що. */
  const open = useContext(KartaContext)?.open;
  const x = (day: number) => LABEL + (WIDTH - LABEL - PAD) * day / length;
  const height = TOP + ROW * rows.length + 8;
  if (!rows.length) return <p className="nc-muted">{T.timelineEmpty}</p>;
  const bar = ({ from, to, exact, aspect, nature, tip, target }: Bar, mid: number) => {
    const [start, end] = [x(from), Math.max(x(to), x(from) + 4)];
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Enter') open?.(target);
    };
    return (
      <g key={`${aspect}-${from}`} className="bar" {...(open && { role: 'link', tabIndex: 0, onClick: () => open(target), onKeyDown })} aria-label={tip}>
        <title>{tip}</title>
        <rect x={start} y={mid - BAR / 2} width={end - start} height={BAR} rx={BAR / 2} fill={NATURE_COLORS[nature]} />
        {end - start >= ROOM_FOR_GLYPH && <text x={(start + end) / 2} y={mid + 4} className="on-bar">{aspects[aspect].glyph}</text>}
        {exact.map((day) => <circle key={day} cx={x(day)} cy={mid} r="4.5" />)}
      </g>
    );
  };
  return (
    <svg viewBox={`0 0 ${WIDTH} ${height}`} width={WIDTH} height={height}>
      {rows.map((_, i) => i % 2 === 0 && <rect key={i} y={TOP + i * ROW} width={WIDTH} height={ROW} className="zebra" />)}
      {months.map(({ day, label }) => <g key={day}><line x1={x(day)} x2={x(day)} y1={TOP - 6} y2={height - 8} className="month" /><text x={x(day) + 3} y={TOP - 10} className="small">{label}</text></g>)}
      {rows.map(({ planet, point, names, bars }, i) => {
        const mid = TOP + (i + .5) * ROW;
        return <g key={`${planet}-${point}`}><text x="6" y={mid + 4.5} className="name">{points[planet].glyph} {names[0]} → {points[point].glyph} {names[1]}</text>{bars.map((one) => bar(one, mid))}</g>;
      })}
      <line x1={LABEL} x2={LABEL} y1={TOP - 6} y2={height - 8} className="start" />
    </svg>
  );
}
