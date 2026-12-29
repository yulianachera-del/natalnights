import type { APIRoute } from 'astro';
import { reportHtml } from '../../../report/Report.tsx';
import { htmlToPdf } from '../../../server/browser.ts';
import { answer } from '../../../server/karta/answer.ts';
import { report } from '../../../server/karta/report.ts';

export const prerender = false;

export const POST: APIRoute = ({ request }) => answer(request, 'pdf', async (raw) => new Response(new Uint8Array(await htmlToPdf(reportHtml(report(raw)))), { headers: { 'Content-Type': 'application/pdf' } }));
