/** Сумісність для екранів: сторінка прогнозу й дані до її картинок. */
import { genitive as genitiveOf } from '../../lib/names.ts';
import type { AspectKey, House } from '../../lib/texts.ts';
import type { ChartKey } from '../natal/chart.ts';
import type { Nature } from '../reading/facts.ts';
import { type ElementCounts, type SynastrySection, synastryReport } from '../synastry/report.ts';
import { wheelAspects, wheelChart } from './chart.ts';
import { marker } from './mark.ts';
import { ui } from './moment.ts';
import { type Raw, natalOf, record, settingsIn, text } from './request.ts';
import type { ForecastPage, Part } from './view.ts';

export interface SynastryPage extends ForecastPage {
  /** Підпис карти іншої людини. */
  label: string;
  score: { value: number; low: number; high: number; rules: { text: string; points: number }[] };
  elements: { mine: ElementCounts; theirs: ElementCounts };
  /** Зв'язки між планетами: a — ваша, b — іншої людини. */
  links: { a: ChartKey; b: ChartKey; aspect: AspectKey; nature: Nature; orb: number; title: string; item: string }[];
  /** Чиї планети в яких домах: сітки до розділів theirs і yours. */
  houses: Partial<Record<string, { title: string; houses: { house: House; planets: ChartKey[]; item: string }[] }>>;
}

const isLink = ({ planet, point, aspect, nature }: SynastrySection['items'][number]) => planet && point && aspect && nature;

export function synastry(raw: Raw): SynastryPage {
  const { lang, houses } = settingsIn(raw);
  const { steps, forecast: T } = ui(lang);
  const [mine, theirs] = [natalOf(raw.person, houses), natalOf(raw.other, houses)];
  const { label, name: typed, genitive: whom } = record(raw.who);
  const name = text(typed);
  /** Порожнє «Кого?» — свідомий вибір: тоді в текстах лишається «ця людина». */
  const genitive = whom === undefined ? genitiveOf(name) : text(whom);
  const who = { label: text(label, 200), ...(name && { name }), ...(genitive && { genitive }) };
  const report = synastryReport(mine.day ?? mine.chart, theirs.day ?? theirs.chart, who, lang);
  const mark = marker(lang, 'synastry');
  const { sections, composite } = report;
  const links = sections[1]!.items.filter(isLink).map(({ planet, point, aspect, nature, orb, title, key }) =>
    ({ a: planet!, b: point!, aspect: aspect!, nature: nature!, orb: orb ?? 0, title, item: key }));
  const wheels: Part[] = [
    {
      key: 'wheel', title: steps.doubleWheel, kind: 'wheel', note: T.synastryWheel.replace('{name}', report.label),
      wheel: { chart: wheelChart(mine.view), outer: wheelChart(theirs.view), aspects: wheelAspects(links.map((x) => ({ ...x, movement: 'static' }))) },
    },
    ...(composite ? [{
      key: 'composite-wheel', title: steps.compositeWheel, kind: 'wheel' as const, note: report.compositeNote,
      wheel: { chart: wheelChart(composite), aspects: wheelAspects(composite.majors) },
    }] : []),
  ];
  return {
    title: report.title, note: report.summary, ...(report.noTime && { noTime: report.noTime }), label: report.label, score: report.score, elements: report.elements, links,
    tiles: report.glance.map((x) => ({ label: x.label, value: [x.text], target: { view: `synastry.${x.section}` } })),
    houses: Object.fromEntries(sections.flatMap(({ key, grid, items }) => (grid ? [[key, {
      title: grid, houses: items.flatMap(({ house, planets, key: item }) => (house && planets ? [{ house, planets, item }] : [])),
    }]] : []))),
    parts: [...wheels, ...sections.map((x): Part => ({ key: x.key, title: x.title, kind: 'text', sections: [{ ...mark.section(x), ...(x.showFirst && { showFirst: x.showFirst }) }] }))],
  };
}
