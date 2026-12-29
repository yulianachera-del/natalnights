import type { APIRoute } from 'astro';
import { places } from '../../../server/karta/places.ts';

export const prerender = false;

/** GET /api/karta/places?q=Київ&lang=uk → FoundPlace[] */
export const GET: APIRoute = ({ url: { searchParams } }) =>
  Response.json(places(searchParams.get('q') ?? '', searchParams.get('lang') === 'en' ? 'en' : 'uk'), { headers: { 'Cache-Control': 'public, max-age=86400' } });
