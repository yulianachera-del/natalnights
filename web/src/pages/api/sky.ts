import type { APIRoute } from 'astro';
import { FIRST_DATE, LAST_DATE, isSiteDate } from '../../lib/dates.ts';
import { skyOn } from '../../server/ephemeris.ts';

export const prerender = false;

/** GET /api/sky?date=2026-12-29 → SkyDay. Дата не особиста, тож адресу й відповідь можна кешувати. */
export const GET: APIRoute = ({ url }) => {
  const date = url.searchParams.get('date') ?? '';
  if (!isSiteDate(date)) {
    return Response.json({ error: `Потрібна дата РРРР-ММ-ДД від ${FIRST_DATE} до ${LAST_DATE}` }, { status: 400 });
  }
  return Response.json(skyOn(date), { headers: { 'Cache-Control': 'public, max-age=86400' } });
};
