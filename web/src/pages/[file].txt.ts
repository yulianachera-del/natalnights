import type { APIRoute } from 'astro';
import { AD_CLIENT } from '../server/settings.ts';

const GOOGLE_CERT_ID = 'f08c47fec0942fa0';     // однаковий для всіх видавців AdSense
/** /ads.txt — лише коли реклама ввімкнена. */
export const getStaticPaths = () => (AD_CLIENT ? [{ params: { file: 'ads' } }] : []);

export const GET: APIRoute = () =>
  new Response(`google.com, ${AD_CLIENT.replace('ca-', '')}, DIRECT, ${GOOGLE_CERT_ID}\n`);
