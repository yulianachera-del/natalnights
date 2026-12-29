import type { APIRoute } from 'astro';
import { answer, fail } from '../../../server/karta/answer.ts';
import { HANDLERS, isApiName } from '../../../server/karta/api.ts';

export const prerender = false;

export const POST: APIRoute = ({ params: { name }, request }) =>
  (isApiName(name) ? answer(request, name, (raw) => Response.json(HANDLERS[name](raw))) : fail(404, 'Немає такого запиту'));
