/** «Небо сьогодні» — ліва панель, і «Думка дня» — плаваюча зірка. */
import { SIGNS } from '../lib/text.ts';
import type { SkyPage } from '../server/karta/sky.ts';
import type { Reply } from './api.ts';
import { useUi } from './context.ts';
import { Drawer } from './Drawer.tsx';
import { Loaded } from './Page.tsx';
import { Pieces } from './text.tsx';

/** Зодіак — проти годинникової стрілки від 0° Овна ліворуч, як у колі карти. */
const at = (longitude: number, radius: number) => {
  const angle = Math.PI + longitude * Math.PI / 180;
  return { x: 120 + radius * Math.cos(angle), y: 120 - radius * Math.sin(angle) };
};
const ray = (longitude: number, from: number, to: number) => ({ x1: at(longitude, from).x, y1: at(longitude, from).y, x2: at(longitude, to).x, y2: at(longitude, to).y });
/** Освітлена частина Місяця за кутом від Сонця: до 180° світиться праворуч. */
function litPath(angle: number, r: number): string {
  const k = Math.cos(angle * Math.PI / 180);
  const outer = angle < 180 ? 1 : 0;
  return `M0 ${-r}A${r} ${r} 0 0 ${outer} 0 ${r}A${Math.abs(k) * r} ${r} 0 0 ${k < 0 ? outer : 1 - outer} 0 ${-r}Z`;
}
const CRATERS = [[-14, -16, 9], [12, -20, 6], [16, 4, 10], [-18, 12, 7], [2, 22, 8], [-2, -2, 4], [25, -10, 3]] as const;
const craters = CRATERS.map(([cx, cy, r]) => <circle key={cx} cx={cx} cy={cy} r={r} />);
function Dial({ sun, moon, label }: { sun: number; moon: number; label: string }) {
  const { signs } = useUi();
  const [sunAt, moonAt] = [at(sun, 77), at(moon, 77)];
  return (
    <svg className="nc-dome-dial" viewBox="0 0 240 240" role="img" aria-label={label}>
      <defs>
        <radialGradient id="halo"><stop offset=".6" stopColor="#f9e7bd" stopOpacity=".5" /><stop offset="1" stopColor="#f9e7bd" stopOpacity="0" /></radialGradient>
        <radialGradient id="moon" cx=".4" cy=".35"><stop offset="0" stopColor="#fffaf0" /><stop offset="1" stopColor="#e3cfa4" /></radialGradient>
        <clipPath id="lit"><path d={litPath((moon - sun + 360) % 360, 40)} /></clipPath>
      </defs>
      <g fill="none" stroke="#e9d6b0" strokeOpacity=".6">
        <circle cx="120" cy="120" r="116" /><circle cx="120" cy="120" r="90" /><circle cx="120" cy="120" r="62" strokeOpacity=".3" />
        {Array.from({ length: 72 }, (_, i) => <line key={i} {...ray(i * 5, 116, i % 6 ? 112.5 : 90)} strokeWidth=".7" />)}
      </g>
      {SIGNS.map((sign, i) => <text key={sign} x={at(i * 30 + 15, 102).x} y={at(i * 30 + 15, 102).y + 5} textAnchor="middle" fontSize="14" fill="#e9d6b0" className="glyph">{signs[sign].glyph}</text>)}
      <line {...ray(sun, 54, 70)} stroke="#f4c873" strokeDasharray="2 3" /><line {...ray(moon, 54, 70)} stroke="#f6eedc" strokeDasharray="2 3" />
      <g transform={`translate(${sunAt.x} ${sunAt.y})`} stroke="#f4c873" strokeWidth="1.5" strokeLinecap="round">
        <circle r="5" fill="#f4c873" /><g className="pulse">{Array.from({ length: 8 }, (_, k) => <line key={k} y1="-8" y2="-11" transform={`rotate(${k * 45})`} />)}</g>
      </g>
      <g transform={`translate(${moonAt.x} ${moonAt.y})`}><circle className="pulse" r="9" fill="none" stroke="#f6eedc" /><circle r="5" fill="#f6eedc" /></g>
      <circle className="glow" cx="120" cy="120" r="60" fill="url(#halo)" />
      <g transform="translate(120 120)">
        <circle r="40" fill="#343a52" /><g fill="#272c42" fillOpacity=".7">{craters}</g>
        <g clipPath="url(#lit)"><circle r="40" fill="url(#moon)" /><g fill="#b59f78" fillOpacity=".38">{craters}</g></g>
      </g>
    </svg>
  );
}

const ICONS: Record<SkyPage['blocks'][number]['key'], string> = {
  sky: 'M11 4l1.8 6.2L19 12l-6.2 1.8L11 20l-1.8-6.2L3 12l6.2-1.8zM19 3v4M17 5h4',
  day: 'M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M18.7 5.3l-2.1 2.1M7.4 16.6l-2.1 2.1',
  moon: 'M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5z',
  retro: 'M4 5v5h5M4.6 10A8 8 0 1 1 4 13.5M13.6 12a1.6 1.6 0 1 1-3.2 0 1.6 1.6 0 0 1 3.2 0',
};
function Content({ page: { weekday, dayText, phase, moon, sun, blocks, note } }: { page: SkyPage }) {
  return (
    <>
      <div className="nc-dome">
        <Dial sun={sun.longitude} moon={moon.longitude} label={`${phase}. ${moon.text}, ${sun.text}`} />
        <div className="nc-dome-text">
          <div className="nc-dome-day">{weekday}</div><div className="nc-dome-date">{dayText}</div><div className="nc-dome-phase">{phase}</div>
          <div className="nc-dome-signs"><span><i className="nc-dot-moon" />{moon.text}</span><span><i className="nc-dot-sun" />{sun.text}</span></div>
        </div>
      </div>
      <div className="nc-sky-panel">
        {blocks.map(({ key, title, sub, lines, note: small }, i) => (
          <details key={key} className="nc-sky-block" name="nc-sky" open={i === 0}>
            <summary><svg className="nc-sky-ico" viewBox="0 0 24 24" aria-hidden="true"><path d={ICONS[key]} /></svg><span className="nc-sky-head">{title}<span className="nc-sky-sub">{sub}</span></span></summary>
            <div className={`nc-sky-body nc-sky-${key}`}>{lines.map((line, k) => <p key={k}><Pieces pieces={line} /></p>)}{small && <p className="nc-sky-note">{small}</p>}</div>
          </details>
        ))}
        <div className="nc-sky-end">✦</div>
      </div>
      <p className="nc-caption"><Pieces pieces={note} /></p>
    </>
  );
}
export const SkyDrawer = ({ reply, onClose }: { reply: Reply<SkyPage>; onClose: () => void }) => {
  const { menu: T, sky } = useUi();
  return <Drawer side="left" title={sky.title} close={T.close} onClose={onClose}><Loaded of={reply} name="sky">{(page) => <Content page={page} />}</Loaded></Drawer>;
};

export function Thought({ text }: { text: string }) {
  const { sky: T } = useUi();
  return (
    <details className="nc-thought nc-thought-spin">
      <summary title={T.thought}>
        <span className="nc-star-wrap" aria-hidden="true"><span className="nc-star-halo" /><span className="nc-star"><span className="nc-star-glyph">✦</span></span><span className="nc-star-orbit"><i /><i /><i /></span><span className="nc-star-sparks"><i /><i /><i /><i /></span></span>
        <span className="nc-star-label">{T.thought}</span>
      </summary>
      <div className="nc-thought-bubble"><b>{T.thought}</b><p>{text}</p></div>
    </details>
  );
}
