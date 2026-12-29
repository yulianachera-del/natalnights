/** Меню сайту: пошук, словник, налаштування й довідка. */
import type { ReactNode } from 'react';
import { useUi } from './context.ts';
import { Drawer, Window } from './Drawer.tsx';

export type Panel = 'menu' | 'glossary' | 'about' | 'sky' | null;
interface MenuProps { view: string; hasChart: boolean; show: (panel: Panel) => void; go: (view: string) => void; legal: { title: string; url: string }[] }
const PATHS = {
  search: 'M16.5 10.5a6 6 0 1 1-12 0 6 6 0 0 1 12 0M15 15l5 5', glossary: 'M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5zM12 6.5v13',
  settings: 'M4 7h9M17 7h3M4 12h3M11 12h9M4 17h11M19 17h1M15 5v4M9 10v4M17 15v4', about: 'M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0M12 11v5M12 8v.01', legal: 'M12 3.5l7 2.5v5.500c0 4.500-3 7.500-7 9-4-1.500-7-4.500-7-9V6z',
};
const Icon = ({ name }: { name: keyof typeof PATHS }) => <svg className="nc-ico" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={PATHS[name]} /></svg>;

export function MenuDrawer({ view, hasChart, show, go, legal }: MenuProps) {
  const { menu: T, search, glossary } = useUi();
  const page = (name: 'search' | 'settings', isOff = false) => (
    <button type="button" disabled={isOff} title={isOff ? T.searchOff : undefined} aria-current={view === name ? 'page' : undefined} onClick={() => {
      show(null);
      go(name);
    }}><Icon name={name} />{T[name]}</button>
  );
  return (
    <Drawer side="right" title={T.title} close={T.close} onClose={() => show(null)}>
      <nav className="nc-menu" aria-label={T.pages}>
        {search && page('search', !hasChart)}
        {glossary && <button type="button" onClick={() => show('glossary')}><Icon name="glossary" />{T.glossary}</button>}
        {page('settings')}
        <button type="button" onClick={() => show('about')}><Icon name="about" />{T.about}</button>
        {legal.map(({ title, url }) => <a key={url} href={url}><Icon name="legal" />{title}</a>)}
      </nav>
    </Drawer>
  );
}

export function GlossaryWindow({ onClose }: { onClose: () => void }) {
  const { menu: T, glossary } = useUi();
  if (!glossary) return null;
  return (
    <Window title={T.glossary} close={T.close} onClose={onClose}>
      {glossary.groups.map((group) => (
        <section key={group}><h3>{group}</h3><dl className="nc-terms">{glossary.terms.filter((x) => x.group === group).map(({ term, tip }) => <div key={term}><dt>{term}</dt><dd>{tip}</dd></div>)}</dl></section>
      ))}
    </Window>
  );
}
export const AboutWindow = ({ onClose, children }: { onClose: () => void; children: ReactNode }) => {
  const { menu: T } = useUi();
  return <Window title={T.about} close={T.close} onClose={onClose}><div className="nc-about">{children}</div></Window>;
};
