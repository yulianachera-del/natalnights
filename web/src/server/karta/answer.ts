/** Спільне для запитів екранів карти: розбір тіла й відповіді з помилками. */
import { Busy, NoBrowser } from '../browser.ts';
import { BadRequest, type Raw } from './request.ts';

const MAX_BODY = 10_000;
export const fail = (status: number, error: string) => Response.json({ error }, { status });

/** Дані народження особисті, тому вони лише в тілі запиту: ні в адресі, ні в журналі сервера їх немає. */
export async function answer(request: Request, name: string, handle: (raw: Raw) => Response | Promise<Response>): Promise<Response> {
  const body = await request.text();
  if (body.length > MAX_BODY) return fail(413, 'Завеликий запит');
  try {
    const raw: unknown = JSON.parse(body);
    if (!raw || typeof raw !== 'object') return fail(400, 'Потрібен об’єкт JSON');
    const response = await handle(raw as Raw);
    response.headers.set('Cache-Control', 'no-store');
    return response;
  } catch (error) {
    if (error instanceof BadRequest || error instanceof SyntaxError) return fail(400, error.message);
    if (error instanceof Busy) return fail(503, error.message);
    console.error(`/api/karta/${name}:`, error instanceof NoBrowser ? error.message : error);
    return fail(error instanceof NoBrowser ? 501 : 500, 'Не вдалося порахувати');
  }
}
