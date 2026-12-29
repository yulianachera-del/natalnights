/** Картинки, які соцмережі показують біля посилання. Файли — у src/assets/og: «site», «en-site», «home» і по одній на калькулятор. */
import { type Texts } from '../lib/texts.ts';
import { type Page, slug } from './pages.ts';
import { SITE_URL } from './settings.ts';

const FILES = import.meta.glob<string>('../assets/og/*.jpg', { eager: true, query: '?url', import: 'default' });
export const OG_SIZE = { width: 1200, height: 630 };
const HOME_ALT = "Полароїд із сузір'ям-луком і картка NatalNights на столі";

export function ogImage(t: Texts, page: Page): { url: string; alt: string } {
  const file = (name: string) => {
    const url = FILES[`../assets/og/${name}.jpg`];
    if (!url) throw new Error(`Немає картинки прев'ю «${name}»`);
    return SITE_URL + url;
  };
  if (page.kind === 'home' && t.lang === 'uk') return { url: file('home'), alt: HOME_ALT };
  const own = page.kind === 'calc' ? t.seo.CALCS[page.body] : page.kind === 'angle' ? t.seo.ANGLES[page.index]! : null;
  return {
    url: file(own ? slug(t, page).replace('/', '-') : t.home ? `${t.home}-site` : 'site'),
    alt: `${(own ?? t.seo.INDEX).h1} — ${t.seo.SITE_NAME}, ${t.og.altSite}`,
  };
}
