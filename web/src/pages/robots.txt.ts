import type { APIRoute } from 'astro';
import { APP_PATH, SITE_URL } from '../server/settings.ts';

// Застосунок пошуковику нічого не покаже: його сторінку малює скрипт, а адреси з параметрами множилися б.
export const GET: APIRoute = () =>
  new Response(`User-agent: *\nAllow: /\nDisallow: ${APP_PATH}\n\nSitemap: ${SITE_URL}/sitemap.xml\n`);
