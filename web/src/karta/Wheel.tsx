/** Коло карти: малюнок і вибір планети, дому чи аспекту на ньому. */
import { type KeyboardEvent, type SyntheticEvent, useMemo, useState } from 'react';
import { escapeHtml } from '../lib/html.ts';
import type { Spot } from '../server/karta/chart.ts';
import type { Wheel } from '../server/karta/view.ts';
import { doubleWheel, wheel as drawWheel } from '../wheel/wheel.ts';
import { useKarta, useUi } from './context.ts';
import { settings } from './saved.ts';
import { Sentences } from './text.tsx';

const SPOT = /<g data-(point|house|aspect)="([^"]+)">(<path d="([^"]+)")?/g;
/** Лінія аспекту тонка, тож поверх неї — невидима широка. */
const HIT = 'fill="none" stroke="transparent" stroke-width="1.7" stroke-linecap="round"';
/** Робить частини кола кнопками: їх видно мишці, клавіатурі й читачеві екрана. */
function withSpots(svg: string, spots: Record<string, Spot>, label: (spot: Spot) => string): string {
  return svg.replace(SPOT, (all, kind: string, id: string, path: string | undefined, line: string) => {
    const key = `${kind}-${id}`;
    const spot = spots[key];
    if (!spot) return all;
    const text = escapeHtml(label(spot));
    return `<g data-${kind}="${id}" data-spot="${key}" class="nc-spot" role="button" tabindex="0" aria-label="${text}"><title>${text}</title>${kind === 'aspect' && path ? `<path d="${line}" ${HIT}/>` : ''}${path ?? ''}`;
  }).replace('role="img"', 'role="group"');
}

export function WheelView({ wheel: { chart, outer, from, aspects }, title, spots }: { wheel: Wheel; title: string; spots?: Record<string, Spot> }) {
  const { chart: T } = useUi();
  const { wheel: theme } = settings.use();
  const { open, route } = useKarta();
  const [popup, setPopup] = useState<Spot['popup']>();
  const svg = useMemo(() => {
    const drawn = outer ? doubleWheel(chart, outer, aspects, { theme, title, from }) : drawWheel(chart, aspects, { theme, title });
    return spots ? withSpots(drawn, spots, ({ label, target }) => (target ? T.openText : T.openDescription).replace('{name}', label)) : drawn;
  }, [chart, outer, from, aspects, theme, title, spots, T]);
  const choose = ({ target }: SyntheticEvent) => {
    const spot = spots?.[(target as Element).closest<SVGElement>('[data-spot]')?.dataset.spot ?? ''];
    if (spot?.target) open(spot.target, route.view);
    else if (spot) setPopup(spot.popup);
  };
  const onKeyDown = (event: KeyboardEvent) => {
    if (event.key === 'Escape') setPopup(undefined);
    if (event.key !== 'Enter' && event.key !== ' ') return;
    event.preventDefault();
    choose(event);
  };
  const drawing = <div className="nc-wheel-svg" onClick={spots && choose} onKeyDown={spots && onKeyDown} dangerouslySetInnerHTML={{ __html: svg }} />;
  if (!spots) return drawing;
  return (
    <div className="nc-wheel">
      {drawing}
      {popup && (
        <div className="nc-wheel-pop" role="dialog" aria-label={popup.title}>
          <button type="button" className="nc-pop-x" aria-label={T.close} autoFocus onClick={() => setPopup(undefined)}>×</button>
          <p className="nc-pop-title">{popup.title}</p>
          {popup.paragraphs.map((x, i) => <p key={i}><Sentences of={x} /></p>)}
        </div>
      )}
    </div>
  );
}
