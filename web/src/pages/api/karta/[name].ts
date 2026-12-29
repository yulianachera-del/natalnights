import type { APIRoute } from 'astro';
import { HANDLERS, isApiName } from '../../../server/karta/api.ts';
import { BadRequest, type Raw } from '../../../server/karta/request.ts';

export const prerender = false;

const MAX_BODY = 10_000;
const fail = (status: number, error: string) => Response.json({ error }, { status });

/** Дані народження особисті, тому вони лише в тілі запиту: ні в адресі, ні в журналі сервера їх немає. */
export const POST: APIRoute = async ({ params: { name }, request }) => {
  if (!isApiName(name)) return fail(404, 'Немає такого запиту');
  const body = await request.text();
  if (body.length > MAX_BODY) return fail(413, 'Завеликий запит');
  try {
    const raw: unknown = JSON.parse(body);
    if (!raw || typeof raw !== 'object') return fail(400, 'Потрібен об’єкт JSON');
    return Response.json(HANDLERS[name](raw as Raw), { headers: { 'Cache-Control': 'no-store' } });
  } catch (error) {
    if (error instanceof BadRequest || error instanceof SyntaxError) return fail(400, error.message);
    console.error(`/api/karta/${name}:`, error);
    return fail(500, 'Не вдалося порахувати');
  }
};
