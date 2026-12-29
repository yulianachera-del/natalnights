/** Адреса екрана: /karta/?c=карта&v=крок. Пункт на екрані й дорога назад живуть в історії браузера. */
import { useCallback, useEffect, useState } from 'react';
import type { Lang } from '../lib/text.ts';

export interface Route {
  chart: string;
  view: string;
  item?: string;
  /** Екран, на який повертає плашка «Назад до кола». */
  back?: string;
}
export type Go = (to: Partial<Route>, replace?: boolean) => void;

export function parseRoute(search: string): Route {
  const params = new URLSearchParams(search);
  return { chart: params.get('c') ?? '', view: params.get('v') ?? '' };
}
export function routeUrl({ chart, view }: Pick<Route, 'chart' | 'view'>, lang: Lang): string {
  const params = new URLSearchParams({ ...(chart && { c: chart }), ...(view && { v: view }), ...(lang === 'en' && { lang }) });
  return params.size ? `?${params}` : '/karta/';
}

/** search — параметри, з якими сторінку відкрито: сервер і браузер мають намалювати однакове. */
export function useRoute(search: string, lang: Lang): [Route, Go] {
  const [route, setRoute] = useState(() => parseRoute(search));
  useEffect(() => {
    const onPop = ({ state }: PopStateEvent) => setRoute({ ...parseRoute(location.search), ...(state as Partial<Route> | null) });
    addEventListener('popstate', onPop);
    return () => removeEventListener('popstate', onPop);
  }, []);
  const go = useCallback<Go>((to, replace) => {
    const { chart, view } = parseRoute(location.search);
    const next: Route = { chart, view, ...to };
    const { item, back } = next;
    history[replace ? 'replaceState' : 'pushState']({ item, back }, '', routeUrl(next, lang));
    setRoute(next);
    if (!item && !replace) scrollTo({ top: 0 });
  }, [lang]);
  return [route, go];
}
