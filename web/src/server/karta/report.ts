/** Дані звіту для PDF: карта, тлумачення й ті прогнози, які відвідувач уже відкривав. */
import { timeText } from '../../lib/person.ts';
import { type Lang, fill } from '../../lib/text.ts';
import { isPolarFallback } from '../natal/chart.ts';
import { type ChartData, chartData, chartFile } from './chart.ts';
import { month, progressions, retro, solar, transits, year } from './forecasts.ts';
import { noTimeTexts, reportTexts, ui } from './moment.ts';
import { type Raw, natalOf, record, settingsIn, text } from './request.ts';
import { synastry } from './synastry.ts';
import { type Ui, uiOf } from './ui.ts';

const PARTS = { transits: (raw: Raw) => transits(raw, true), month, retro, solar, year, progressions, synastry };
type Parts = typeof PARTS;
export type ReportPart = keyof Parts;
export interface Report {
  lang: Lang;
  ui: Ui;
  texts: ReturnType<typeof reportTexts>;
  title: string;
  /** Дані народження: підпис і значення. */
  facts: [label: string, value: string][];
  notes: string[];
  chart: ChartData;
  /** Повна карта зі списками. */
  svg: string;
  parts: { [Name in ReportPart]?: ReturnType<Parts[Name]> };
}

/** Тіло запиту — як у карти; parts — тіла запитів уже порахованих прогнозів. */
export function report(raw: Raw): Report {
  const { lang, houses } = settingsIn(raw);
  const all = ui(lang);
  const texts = reportTexts(lang);
  const chart = chartData(raw);
  const natal = natalOf(raw.person, houses);
  const wanted = record(raw.parts);
  const { meta } = chart;
  const isPolar = !natal.day && isPolarFallback(natal.place.lat, houses);
  return {
    lang, ui: uiOf(lang), texts, chart,
    title: texts.title.replace('{name}', () => text(raw.name) || all.form.noName),
    facts: [
      [texts.date, meta.date], [texts.time, timeText(natal.time, noTimeTexts(lang))], [texts.place, meta.place], [texts.coordinates, meta.coordinates],
      [texts.zone, `${meta.zone} (${meta.offset})`], ...(natal.day ? [] : [[texts.houses, all.houseSystems[houses].name] as [string, string]]),
    ],
    notes: [...meta.notes, ...(isPolar ? [fill(all.notes.polar, { houses: all.houseSystems[houses].name })] : []), ...(chart.reading.noTime ? [chart.reading.noTime] : [])],
    svg: chartFile({ ...raw, lang: raw.wheelLang }).svg,
    parts: Object.fromEntries((Object.keys(PARTS) as ReportPart[]).filter((name) => wanted[name]).map((name) => [name, PARTS[name]({ ...raw, ...record(wanted[name]) })])),
  };
}
