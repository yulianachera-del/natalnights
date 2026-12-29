/** «Підготувати PDF»: звіт складає сервер, готовий файл лишається до зміни карти, дати чи нового прогнозу. */
import { useSyncExternalStore } from 'react';
import { urlOf } from './api.ts';
import { useKarta, useUi } from './context.ts';
import { download, fileName } from './download.ts';
import { settings } from './saved.ts';
import { useComputed } from './sources.ts';

interface Prepared { body: string; state: 'busy' | 'failed' | 'ready'; file?: Blob }
let prepared: Prepared | undefined;
const listeners = new Set<() => void>();
const subscribe = (listener: () => void) => {
  listeners.add(listener);
  return () => void listeners.delete(listener);
};
function put(next: Prepared) {
  prepared = next;
  listeners.forEach((listener) => listener());
}
async function prepare(body: string) {
  put({ body, state: 'busy' });
  let next: Prepared = { body, state: 'failed' };
  try {
    const response = await fetch(urlOf('pdf'), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body });
    if (response.ok) next = { body, state: 'ready', file: await response.blob() };
  } catch { /* зв'язок зник — кнопка запропонує спробувати ще раз */ }
  if (prepared?.body === body) put(next);
}

export function PdfButton() {
  const { pdf: T, lang } = useUi();
  const { chart: { birth, name }, requests, conditions: { day } } = useKarta();
  const { houses, wheel, wheelLang } = settings.use();
  const computed = useComputed(requests);
  const kinds = (Object.keys(computed) as (keyof typeof computed)[]).filter((kind) => computed[kind]);
  const zone = Intl.DateTimeFormat().resolvedOptions().timeZone;
  const parts = Object.fromEntries(kinds.map((kind) => [kind, requests[kind]]));
  const body = JSON.stringify({ lang, houses, zone, person: birth, name, date: day, theme: wheel, wheelLang, parts });
  const current = useSyncExternalStore(subscribe, () => prepared, () => undefined);
  const { state, file } = current?.body === body ? current : {};
  if (file) return <button type="button" className="nc-btn nc-main" onClick={() => download(file, fileName(name, 'chart', 'pdf'))}>{T.get}</button>;
  return (
    <>
      {state === 'failed' && <span className="nc-failed" role="alert">{T.failed}</span>}
      <button type="button" className="nc-btn" title={T.help} disabled={state === 'busy'} onClick={() => void prepare(body)}>{state === 'busy' ? T.wait : T.make}</button>
    </>
  );
}
