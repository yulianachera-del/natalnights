/** Застосунок «Моя карта»: форма, читання, прогнози, сумісність, налаштування. */
import { type ReactNode, useCallback, useEffect, useMemo, useRef, useState } from 'react';
import type { Ui } from '../server/karta/ui.ts';
import { findPlaces, useAnswer } from './api.ts';
import type { Person } from './BirthForm.tsx';
import { UiContext } from './context.ts';
import { AboutWindow, GlossaryWindow, MenuDrawer, type Panel } from './Menu.tsx';
import { canMigrate, migrate } from './migrate.ts';
import { Opened } from './Opened.tsx';
import { useRoute } from './route.ts';
import { type SavedChart, charts, saveChart, settings } from './saved.ts';
import { SettingsPage } from './Settings.tsx';
import { SkyDrawer, Thought } from './Sky.tsx';
import { Start } from './Start.tsx';

/** Сьогодні — за годинником відвідувача; сервер його не знає. */
const today = () => new Intl.DateTimeFormat('sv-SE').format();
const Opening = ({ text }: { text: string }) => <div className="nc-opening" role="status"><span className="nc-opening-star">✦</span>{text}</div>;

interface Props { ui: Ui; search: string; legal: { title: string; url: string }[]; /** Готова довідка про сайт. */ children?: ReactNode }
export default function App({ ui, search, legal, children }: Props) {
  const [route, go] = useRoute(search, ui.lang);
  const all = charts.use();
  const { houses, short: startsShort } = settings.use();
  const [day, setDay] = useState('');
  const [panel, show] = useState<Panel>(null);
  const [short, setShort] = useState<boolean>();

  /** До першого показу в браузері не знаємо ні карт, ні дати. */
  useEffect(() => {
    void (canMigrate() ? migrate(findPlaces).catch(() => {}) : Promise.resolve()).then(() => setDay(today()));
  }, []);
  useEffect(() => {
    const onClick = ({ target }: MouseEvent) => {
      const at = target instanceof Element && target.closest<HTMLElement>('[data-open]');
      if (at) show(at.dataset.open as Panel);
    };
    document.addEventListener('click', onClick);
    return () => document.removeEventListener('click', onClick);
  }, []);
  /** Інша мова — та сама карта на тому самому кроці. */
  useEffect(() => {
    document.querySelectorAll<HTMLAnchorElement>('[data-lang-set]').forEach((link) => {
      const url = new URL(link.href);
      for (const [key, value] of [['c', route.chart], ['v', route.view]] as const) {
        if (value) url.searchParams.set(key, value);
        else url.searchParams.delete(key);
      }
      link.href = url.href;
    });
  }, [route]);

  const found = all.find(({ id }) => id === route.chart);
  /** Видалена з налаштувань карта лишається відкритою. */
  const [kept, keep] = useState<SavedChart>();
  if (found && found !== kept) keep(found);
  const chart = found ?? (kept?.id === route.chart ? kept : undefined);
  const zone = useMemo(() => (day ? Intl.DateTimeFormat().resolvedOptions().timeZone : ''), [day]);
  const request = useMemo(() => ({ lang: ui.lang, houses, zone, ...(chart && { person: chart.birth }) }), [ui.lang, houses, zone, chart]);
  const sky = useAnswer('sky', day ? { ...request, date: day } : null);
  const openView = useCallback((view: string) => go({ view, item: undefined, back: undefined }), [go]);

  /** З форми нової карти повертаємося на той самий крок. */
  const last = useRef('');
  useEffect(() => { if (route.view !== 'new' && route.view !== 'settings') last.current = route.view; }, [route.view]);
  const build = (person: Person) => {
    const saved = saveChart(person);
    go({ chart: saved.id, view: '', item: undefined, back: undefined });
  };
  const inSettings = route.view === 'settings';
  const settingsPage = <SettingsPage onShort={() => setShort(undefined)} />;
  const screen = () => {
    if (!day && (route.chart || inSettings)) return <Opening text={ui.wait.opening} />;
    if (chart && route.view !== 'new') {
      return <Opened key={chart.id} chart={chart} request={request} route={route} go={go} today={day} short={short ?? startsShort} setShort={setShort}>{inSettings && settingsPage}</Opened>;
    }
    if (inSettings) return <main className="nc-card-page">{settingsPage}<button type="button" className="nc-btn" onClick={() => openView('')}>{ui.settings.back}</button></main>;
    return <main><Start key={chart?.id} previous={chart} onBuild={build} onBack={() => openView(last.current)} /></main>;
  };
  return (
    <UiContext value={ui}>
      {screen()}
      {sky.data && <Thought text={sky.data.thought} />}
      {panel === 'sky' && <SkyDrawer reply={sky} onClose={() => show(null)} />}
      {panel === 'menu' && <MenuDrawer view={route.view} hasChart={!!chart} show={show} go={openView} legal={legal} />}
      {panel === 'glossary' && <GlossaryWindow onClose={() => show(null)} />}
      {panel === 'about' && <AboutWindow onClose={() => show(null)}>{children}</AboutWindow>}
    </UiContext>
  );
}
