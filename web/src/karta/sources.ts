/** Усі пункти порахованих екранів: для пошуку й «Обраного». */
import type { Answer } from '../server/karta/api.ts';
import type { ChartData } from '../server/karta/chart.ts';
import type { ForecastPage, Item, Section } from '../server/karta/view.ts';
import { useReady } from './api.ts';
import type { Karta } from './context.ts';
import type { Source } from './search.ts';
import type { ForecastKind, Kind, Parts } from './steps.ts';

export type Computed = { [K in ForecastKind | 'synastry']?: Answer<K> };
/** Прогнози, які вже пораховано для відкритої карти. */
export const useComputed = (requests: Karta['requests']): Computed => ({
  transits: useReady('transits', requests.transits), month: useReady('month', requests.month), retro: useReady('retro', requests.retro),
  solar: useReady('solar', requests.solar), year: useReady('year', requests.year), progressions: useReady('progressions', requests.progressions),
  synastry: useReady('synastry', requests.synastry),
});
const PAGES = ['transits', 'solar', 'progressions', 'synastry'] as const;
const pageOf = (computed: Computed, kind: (typeof PAGES)[number]): ForecastPage | undefined => {
  const page = computed[kind];
  return page && 'parts' in page ? page : undefined;
};
export const partsOf = (computed: Computed): Parts => Object.fromEntries(PAGES.map((kind) => [kind, pageOf(computed, kind)?.parts]));

const listed = (key: string, title: string, items: Item[]): Section => ({ key, title, intro: '', items });
export function sourcesOf(computed: Computed, kind: Kind): Source[] {
  const { month, year, retro } = computed;
  if (kind === 'month') return month ? [{ view: kind, kind, section: listed(kind, month.title, month.days.flatMap(({ events }) => events)) }] : [];
  if (kind === 'year') return year ? [{ view: kind, kind, section: listed(kind, year.title, year.months) }] : [];
  if (kind === 'retro') return retro ? [{ view: kind, kind, section: listed(kind, retro.title, retro.items) }] : [];
  return pageOf(computed, kind)?.parts.flatMap((part) => (part.kind === 'text' ? part.sections.map((section) => ({ view: `${kind}.${part.key}`, kind, section })) : [])) ?? [];
}
export const readingSources = ({ reading }: ChartData): Source[] => reading.sections.map((section) => ({ view: section.key, kind: 'reading', section }));
