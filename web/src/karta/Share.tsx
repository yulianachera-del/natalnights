/** Картинка для соцмереж на сторінці портрета: малюється в браузері, відкривається більшою, зберігається й надсилається. */
import { type CSSProperties, useEffect, useRef, useState, useSyncExternalStore } from 'react';
import type { ShareTheme } from '../share/look.ts';
import { useKarta, useUi } from './context.ts';
import { download, fileName } from './download.ts';

const subscribe = (listener: () => void) => {
  const observer = new MutationObserver(listener);
  observer.observe(document.documentElement, { attributeFilter: ['data-theme'] });
  return () => observer.disconnect();
};
const themeNow = (): ShareTheme => (document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light');
const useTheme = () => useSyncExternalStore(subscribe, themeNow, () => 'light' as const);

const Icon = ({ path }: { path: string }) => <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={path} /></svg>;
const SAVE = 'M12 4v11M7 10l5 5 5-5M5 20h14';
const SEND = 'M15 5a3 3 0 1 0 6 0a3 3 0 1 0-6 0ZM3 12a3 3 0 1 0 6 0a3 3 0 1 0-6 0ZM15 19a3 3 0 1 0 6 0a3 3 0 1 0-6 0ZM8.6 13.5l6.8 4M15.4 6.5l-6.8 4';

/** Зірочки, поки картинка малюється: знак і розмір. */
const STARS: readonly [string, number][] = [
  ['✦', 1.3], ['✧', 0.9], ['★', 0.75], ['·', 1.6], ['✶', 1.05], ['✦', 0.7], ['✩', 1], ['✷', 0.85],
  ['✦', 1.15], ['⋆', 1.4], ['✧', 0.65], ['★', 1], ['✶', 0.8], ['✦', 0.95], ['·', 1.3], ['✩', 0.75],
];
const Waiting = ({ label }: { label: string }) => (
  <div className="nc-share-wait" role="status" aria-label={label}>
    {STARS.map(([star, size], i) => <i key={i} style={{ '--d': `${-i * 3.2 / STARS.length}s`, '--s': `${size}rem` } as CSSProperties}>{star}</i>)}
    <p>{label}</p>
  </div>
);

interface Picture { file: File; url: string }
export function SharePicture() {
  const ui = useUi();
  const { share: T } = ui;
  const { chart: { name }, data: { reading: { portrait }, wheel } } = useKarta();
  const theme = useTheme();
  const zoom = useRef<HTMLDialogElement>(null);
  /** null — намалювати не вдалося: без картинки сторінка лишається повною. */
  const [picture, setPicture] = useState<Picture | null>();

  useEffect(() => {
    let isActive = true;
    let url = '';
    const draw = async () => {
      const { drawCard } = await import('../share/card.ts');
      const canvas = document.createElement('canvas');
      await drawCard(canvas, { ui, name, theme, portrait, wheel });
      const blob = await new Promise<Blob | null>((resolve) => canvas.toBlob(resolve, 'image/png'));
      if (!isActive) return;
      if (!blob) return setPicture(null);
      url = URL.createObjectURL(blob);
      setPicture({ url, file: new File([blob], fileName(name, 'portrait', 'png').replace(/\.png$/, '_story.png'), { type: 'image/png' }) });
    };
    setPicture(undefined);
    draw().catch(() => { if (isActive) setPicture(null); });
    return () => {
      isActive = false;
      URL.revokeObjectURL(url);
    };
  }, [ui, name, theme, portrait, wheel]);

  if (picture === null) return null;
  if (!picture) return <div className="nc-share"><Waiting label={T.wait} /></div>;
  const { file, url } = picture;
  const save = () => download(file, file.name);
  /** Де надіслати файл не можна, картинка зберігається. */
  const send = async () => {
    if (!navigator.canShare?.({ files: [file] })) return save();
    await navigator.share({ files: [file], title: T.text, text: T.text }).catch(() => {});
  };
  return (
    <div className="nc-share">
      <button type="button" className="nc-share-open" title={T.zoom} aria-label={`${T.text}. ${T.zoom}`} onClick={() => zoom.current?.showModal()}><img src={url} alt="" width="1080" height="1920" /></button>
      <div className="nc-share-row">
        <button type="button" title={T.saveHint} aria-label={T.save} onClick={save}><Icon path={SAVE} /></button>
        <button type="button" title={T.shareHint} aria-label={T.share} onClick={() => void send()}><Icon path={SEND} /></button>
      </div>
      <dialog ref={zoom} className="nc-zoom" aria-label={T.text} onClick={() => zoom.current?.close()}>
        <img src={url} alt={T.text} />
        <button type="button" aria-label={T.close} title={T.close}>×</button>
      </dialog>
    </div>
  );
}
