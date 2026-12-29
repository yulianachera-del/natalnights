/** Каркас екрана: підпис кроку, перемикач обсягу, заголовок, очікування й помилка. */
import { type ReactNode, useEffect, useRef } from 'react';
import type { Ui } from '../server/karta/ui.ts';
import type { Reply } from './api.ts';
import { type Place, PlaceContext, useKarta, useUi } from './context.ts';
import { PdfButton } from './Pdf.tsx';
import type { Context } from './saved.ts';
import type { Kind } from './steps.ts';

export function ShortToggle() {
  const { read: T } = useUi();
  const { short, setShort } = useKarta();
  return (
    <div className="nc-toggle" role="group" aria-label={T.label} title={T.help}>
      {([[true, T.short], [false, T.full]] as const).map(([value, label]) => <button key={label} type="button" aria-pressed={short === value} onClick={() => setShort(value)}>{label}</button>)}
    </div>
  );
}

interface PageProps {
  kicker: ReactNode;
  title: string;
  lead?: ReactNode;
  /** Частка пройденого маршруту, 0…1. */
  progress?: number;
  actions?: ReactNode;
  /** Малюнок праворуч від заголовка. */
  side?: ReactNode;
  children: ReactNode;
}
export function Page({ kicker, title, lead, progress, actions, side, children }: PageProps) {
  const root = useRef<HTMLDivElement>(null);
  const { route } = useKarta();
  const shown = useRef<object>(null);
  /** Пункт може з'явитися не одразу: доки прогноз рахується, його на екрані немає. */
  useEffect(() => {
    if (!route.item || shown.current === route) return;
    const item = root.current?.querySelector<HTMLElement>(`[data-key="${CSS.escape(route.item)}"]`);
    if (!item) return;
    shown.current = route;
    for (let box = item.closest('details'); box; box = box.parentElement!.closest('details')) box.open = true;
    item.scrollIntoView({ behavior: 'smooth', block: 'start' });
    item.classList.remove('nc-flash');
    void item.offsetWidth;
    item.classList.add('nc-flash');
  });
  return (
    <div ref={root}>
      <div className="nc-top"><span className="nc-kicker">{kicker}</span><div className="nc-actions">{actions}<PdfButton /></div></div>
      <div className="nc-title-row">
        <div>
          {progress !== undefined && <div className="nc-progress"><div style={{ width: `${progress * 100}%` }} /></div>}
          <h1 className="nc-step-title">{title}</h1>
          {lead && <div className="nc-step-lead">{lead}</div>}
        </div>
        {side}
      </div>
      {children}
    </div>
  );
}
/** Для чого пораховано пункти на екрані. */
export function At({ kind, view, context = {}, children }: { kind: Kind | 'reading'; view: string; context?: Context; children: ReactNode }) {
  const { short } = useKarta();
  const place: Place = { view, kind, context, short };
  return <PlaceContext value={place}>{children}</PlaceContext>;
}

export const Notice = ({ kind = 'info', children }: { kind?: 'info' | 'warning' | 'error'; children: ReactNode }) => <div className={`nc-notice nc-notice-${kind}`} role={kind === 'info' ? undefined : 'alert'}>{children}</div>;
/** Показує пораховане; доки відповіді немає — очікування, а після невдачі — пропозицію спробувати ще. */
export function Loaded<T>({ of: { data, failed, retry }, name, error, children }: { of: Reply<T>; name: keyof Ui['wait']; error?: string; children: (data: T) => ReactNode }) {
  const { wait, forecast } = useUi();
  if (data) return children(data);
  if (failed) return <Notice kind="error">{error ?? forecast.failed} <button type="button" className="nc-btn" onClick={retry}>{forecast.again}</button></Notice>;
  return <div className="nc-wait" role="status">{wait[name]}<div className="nc-wait-track"><div className="nc-wait-bar" /></div></div>;
}
