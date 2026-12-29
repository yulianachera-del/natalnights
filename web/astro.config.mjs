import { defineConfig } from 'astro/config';
import node from '@astrojs/node';
import react from '@astrojs/react';

// Сторінки типово збираються наперед у готовий HTML. Ті, що рахуються на запит,
// самі позначають це рядком `export const prerender = false`.
export default defineConfig({
  integrations: [react()],
  adapter: node({ mode: 'standalone' }),
  trailingSlash: 'ignore',
  // Swiss Ephemeris (5,4 МБ WASM) і карта часових поясів лишаються в node_modules і працюють тільки на сервері.
  vite: { ssr: { external: ['swe3wasm', 'geo-tz'] } },
});
