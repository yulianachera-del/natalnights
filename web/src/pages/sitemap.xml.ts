import type { APIRoute } from 'astro';
import { texts } from '../lib/texts.ts';
import { absolute, allPages, href } from '../server/pages.ts';
import { TODAY } from '../server/settings.ts';

export const GET: APIRoute = () => {
  const urls = allPages().map(({ lang, page }) => `<url><loc>${absolute(href(texts(lang), page))}</loc><lastmod>${TODAY}</lastmod></url>`);
  return new Response(
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.join('')}</urlset>\n`,
    { headers: { 'Content-Type': 'application/xml; charset=utf-8' } },
  );
};
