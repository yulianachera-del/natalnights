import type { APIRoute } from 'astro';
import { DATA_FILES } from '../../server/calculators.ts';

export const getStaticPaths = () => Object.keys(DATA_FILES).map((name) => ({ params: { name } }));

export const GET: APIRoute = ({ params }) => {
  const { name, data } = DATA_FILES[params.name!]!;
  return new Response(`window.ZD=window.ZD||{};ZD.${name}=${JSON.stringify(data())};\n`, {
    headers: { 'Content-Type': 'text/javascript; charset=utf-8' },
  });
};
