/** Маршрут читання: тлумачення, прогнози, сумісність, коло й таблиці. */
import type { Section } from '../server/karta/view.ts';
import type { Ui } from '../server/karta/ui.ts';

export type ForecastKind = 'transits' | 'month' | 'retro' | 'solar' | 'year' | 'progressions';
export type Kind = ForecastKind | 'synastry';
export type Group = 'reading' | 'forecasts' | Kind | 'chart';
export interface Step { view: string; label: string; group: Group; num?: number }
/** Підрозділи порахованих прогнозів. */
export type Parts = Partial<Record<Kind, { key: string; title: string }[]>>;

const ORDER: Record<Ui['lang'], ForecastKind[]> = {
  uk: ['transits', 'month', 'retro', 'solar', 'year', 'progressions'],
  en: ['month', 'transits', 'retro', 'solar', 'year', 'progressions'],
};
export const kindsOf = ({ lang }: Ui) => ORDER[lang];
/** З нього радимо почати. */
export const START_KIND: ForecastKind = 'month';

export function groupName({ steps }: Ui, group: Group): string {
  if (group === 'transits') return steps.transitsGroup;
  return steps[group];
}
const firstLabel = ({ steps, retroPage, yearPage, progressionsPage }: Ui): Record<Kind, string> => ({
  transits: steps.transitsFirst, month: steps.monthFirst, retro: retroPage.OVERVIEW_LABEL, solar: steps.solarFirst, year: yearPage.OVERVIEW_LABEL,
  progressions: progressionsPage.OVERVIEW_LABEL, synastry: steps.synastryFirst,
});

export function stepsOf(ui: Ui, sections: Pick<Section, 'key' | 'title'>[], parts: Parts): Step[] {
  const reading = [{ key: 'portrait', title: ui.steps.portrait }, ...sections].map(({ key, title }, i): Step => ({ view: key, label: title, group: 'reading', num: i + 1 }));
  const labels = firstLabel(ui);
  const route = (kind: Kind): Step[] => [
    { view: kind, label: labels[kind], group: kind },
    ...(parts[kind] ?? []).map(({ key, title }): Step => ({ view: `${kind}.${key}`, label: title, group: kind })),
  ];
  return [
    ...reading, { view: 'forecasts', label: ui.forecastsPage.OVERVIEW, group: 'forecasts' }, ...kindsOf(ui).flatMap(route), ...route('synastry'),
    { view: 'chart', label: ui.steps.chart, group: 'chart' },
  ];
}
/** «01  Портрет карти». */
export const stepLabel = ({ num, label }: Pick<Step, 'num' | 'label'>) => (num ? `${String(num).padStart(2, '0')} ${label}` : label);
/** Крок з адреси; «r3» і «transits_2» — адреси старого сайту. Невідомий веде на перший. */
export function findStep(steps: Step[], view: string): Step {
  const old = /^r(\d)$/.exec(view);
  const kind = view.split(/[_.]/)[0];
  return steps.find((x) => x.view === view) ?? steps.find((x) => (old ? x.num === Number(old[1]) + 1 : x.view === kind)) ?? steps[0]!;
}
