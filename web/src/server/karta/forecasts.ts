/** Прогнози для екранів: тексти з позначками, кола, графік року. */
import { DAY_MS, LAST_DATE, addDays, momentOf } from '../../lib/dates.ts';
import { type Lang, cap, fill } from '../../lib/text.ts';
import { monthReport } from '../forecast/month-report.ts';
import { skyMoment } from '../forecast/progressions.ts';
import { progressionReport, progressionsWithoutTime } from '../forecast/progression-report.ts';
import { HORIZON, retroCalendar } from '../forecast/retro-report.ts';
import { type Voice as ForecastVoice, voice } from '../forecast/say.ts';
import { solarReport } from '../forecast/solar-report.ts';
import { transitReport } from '../forecast/transit-report.ts';
import { AHEAD } from '../forecast/transits.ts';
import type { ForecastItem, ForecastSection, MonthForecast, RetroCalendar, RetroItem, Tile as ForecastTile, YearForecast, YearMonth } from '../forecast/types.ts';
import { yearReport } from '../forecast/year-report.ts';
import { type Orbs, PREDICTIVE, aspectsBetween } from '../natal/aspects.ts';
import { type Chart, buildChart, isAngle } from '../natal/chart.ts';
import { type NatalView, natalView } from '../reading/facts.ts';
import { wheelAspects, wheelChart } from './chart.ts';
import { PART_OF, marker } from './mark.ts';
import { noTimeTexts, reportTexts, ui } from './moment.ts';
import { type Natal, type Raw, dateIn, natalOf, placeIn, settingsIn } from './request.ts';
import type { Bar, ForecastPage, Item, Part, Piece, Section, Tile, Timeline, Wheel } from './view.ts';

type Mark = ReturnType<typeof marker>;

function requestOf(raw: Raw, last = LAST_DATE) {
  const settings = settingsIn(raw);
  return { ...settings, natal: natalOf(raw.person, settings.houses), date: dateIn(raw.date, undefined, last) };
}
const tiles = (list: ForecastTile[], kind: string, { withGlyphs }: Mark): Tile[] =>
  list.map(({ label, text, section }) => ({ label, value: withGlyphs(text), target: { view: `${kind}.${PART_OF[section] ?? section}` } }));
const textPart = (section: Section): Part => ({ key: section.key, title: section.title, kind: 'text', sections: [section] });

type Points = Pick<NatalView, 'points' | 'cusps'>;
const withoutAngles = ({ points }: Pick<Chart, 'points'>): Points =>
  ({ points: Object.fromEntries(Object.entries(points).filter(([, { key }]) => !isAngle(key))) as NatalView['points'], cusps: null });
/** Небо зовні, карта народження всередині; планета неба завжди перша. */
function skyWheel(view: NatalView, outer: Points, orbs: Orbs): Wheel {
  return { chart: wheelChart(view), outer: wheelChart(outer), from: 'outer', aspects: wheelAspects(aspectsBetween(outer, view, { orbs, secondFixed: true })) };
}

const days = (from: string, to: string) => Math.round((Date.parse(to) - Date.parse(from)) / DAY_MS);
function timeline({ key, items }: ForecastSection, date: string, say: ForecastVoice, monthNames: string[]): Timeline {
  const rows = Map.groupBy(items as Required<Pick<ForecastItem, 'planet' | 'point' | 'period'>>[] & ForecastItem[], ({ planet, point }) => `${planet} ${point}`);
  const clamp = (day: string | null, open: number) => (day ? Math.min(Math.max(days(date, day), 0), AHEAD) : open);
  const months = Array.from({ length: 12 }, (_, i) => new Date(Date.UTC(Number(date.slice(0, 4)), Number(date.slice(5, 7)) + i, 1)).toISOString().slice(0, 10));
  return {
    length: AHEAD, start: say.day(date),
    months: months.filter((day) => days(date, day) <= AHEAD).map((day) => {
      const name = monthNames[Number(day.slice(5, 7)) - 1]!;
      return { day: days(date, day), label: day.slice(5, 7) === '01' ? `${name} ${day.slice(0, 4)}` : name };
    }),
    rows: [...rows.values()].map((list) => ({
      planet: list[0]!.planet!, point: list[0]!.point!, names: [say.short(list[0]!.planet!), say.short(list[0]!.point!)],
      bars: list.map(({ title, position, period, links, ...item }): Bar => {
        const { start, end, passes, aspect, nature } = period!;
        const today = links?.[0] as { section: string; item?: string } | undefined;       // зараз діє — докладно в «Небі на обрану дату»
        return {
          from: clamp(start, 0), to: clamp(end, AHEAD), exact: passes.filter((pass) => pass.exact).map(({ day }) => days(date, day)).filter((day) => day >= 0 && day <= AHEAD),
          aspect, nature, tip: `${title}. ${position}`,
          target: { view: `transits.${today?.section ?? PART_OF[key] ?? key}`, item: today?.item ?? item.key },
        };
      }),
    })),
  };
}

/** На папері транзити Марса — лише найближчі; решту видно на графіку. */
const PAPER_MARS_DAYS = 92;
function nearest({ items, ...section }: ForecastSection, date: string): { section: ForecastSection; rest: ForecastItem[] } {
  const isNear = ({ period }: ForecastItem) => !period?.start || days(date, period.start) < PAPER_MARS_DAYS;
  return { section: { ...section, items: items.filter(isNear) }, rest: items.filter((x) => !isNear(x)) };
}

export function transits(raw: Raw, onPaper = false): ForecastPage {
  const { lang, zone, natal: { view, place }, date } = requestOf(raw);
  const { forecast: T, steps } = ui(lang);
  const say = voice(lang);
  const mark = marker(lang, 'transits');
  const report = transitReport(view, date, lang, zone);
  const [today, housesNow, year, mars] = report.sections as [ForecastSection, ForecastSection, ForecastSection, ForecastSection];
  const { section: marsNow, rest } = onPaper ? nearest(mars, date) : { section: mars, rest: [] };
  const lastDay = rest.map(({ period }) => period!.end ?? period!.passes.at(-1)?.day ?? period!.start!).sort().at(-1);
  const paper = reportTexts(lang);
  const more = lastDay && mark.inText(fill(paper.marsMore, { n: say.counted(rest.length, 'transit'), last: say.day(lastDay) }), undefined, [{ text: paper.marsLink, section: 'timeline' }]);
  const sky = withoutAngles(buildChart(momentOf(date, 12, 'UTC'), place.lat, place.lng));
  const charts = [{ title: T.timelineSlow, timeline: timeline(year, date, say, T.months) }, { title: T.timelineMars, timeline: timeline(mars, date, say, T.months) }];
  /** Два розділи на одному екрані: «Найближчі 12 місяців: Марс» → «Марс». */
  const short = (section: Section): Section => ({ ...section, title: cap(section.title.split(': ').at(-1)!) });
  return {
    title: fill(T.transitsOn, { date: report.dateText }), tiles: tiles(report.glance, 'transits', mark), note: report.summary, ...(report.noTime && { noTime: report.noTime }),
    parts: [
      { key: 'wheel', title: steps.wheel, kind: 'wheel', wheel: skyWheel(view, sky, PREDICTIVE), note: fill(T.transitWheel, { date: report.dateText }) },
      { key: 'timeline', title: steps.timeline, kind: 'timeline', note: say.f.transits.TIMELINE_NOTE, timelines: charts },
      textPart(mark.section(today)), textPart(mark.section(housesNow)),
      { key: 'year', title: steps.nextYear, kind: 'text', sections: [mark.section(year), { ...mark.section(marsNow), ...(more && { more }) }].map(short) },
    ],
  };
}

export function solar(raw: Raw): ForecastPage | { locked: string } {
  const { lang, natal, date } = requestOf(raw);
  if (natal.day) return { locked: noTimeTexts(lang).SOLAR_LOCKED };
  const { forecast: T, steps } = ui(lang);
  const mark = marker(lang, 'solar');
  const { place, name } = solarPlace(raw, natal);
  const report = solarReport(natal.chart, date, { ...place, name }, lang);
  const view = natalView(report.chart);
  return {
    title: report.title, year: Number(report.start.slice(0, 4)), tiles: tiles(report.glance, 'solar', mark), lead: [{ text: fill(T.solarPeriod, { period: report.period }), bold: true }, ` ${report.moment}`],
    note: `${report.summary} ${report.placeNote}`,
    parts: [
      { key: 'wheel', title: steps.wheel, kind: 'wheel', wheel: { chart: wheelChart(view), aspects: wheelAspects(view.majors) }, note: fill(T.solarWheel, { place: name }) },
      ...report.sections.map((x) => textPart(mark.section(x))),
    ],
  };
}
/** Місто, де зустрічають день народження; якщо не вибрано — місце народження. */
const solarPlace = ({ place }: Raw, natal: Natal) => (place === undefined ? natal : placeIn(place));

export function progressions(raw: Raw): ForecastPage {
  const { lang, natal: { chart, view, day }, date } = requestOf(raw);
  const mark = marker(lang, 'progressions');
  const T = voice(lang).f.progressions;
  const report = day ? progressionsWithoutTime(day, date, lang) : progressionReport(chart, date, lang);
  return {
    title: report.title, tiles: tiles(report.glance, 'progressions', mark), lead: [report.summary], note: report.accuracy,
    parts: [
      ...(report.sky === null ? [] : [{
        key: 'wheel', title: T.WHEEL_TAB, kind: 'wheel' as const, note: fill(T.WHEEL_NOTE, { date: report.dateText }),
        wheel: skyWheel(view, withoutAngles(buildChart(report.sky, chart.lat, chart.lng)), PREDICTIVE),
      }]),
      ...report.sections.map((x) => textPart(mark.section(x))),
    ],
  };
}

export type MonthDay = Omit<MonthForecast['days'][number], 'events'> & { events: (Item & Pick<ForecastItem, 'planet' | 'point' | 'aspect' | 'nature'> & { kind: string; lunation?: 'new' | 'full'; station?: 'retro' | 'direct' })[] };
export type MonthPage = Omit<MonthForecast, 'days'> & { days: MonthDay[]; slowNote: Piece[] };
/** Стільки днів до кінця 2099 року треба лишити календареві. */
const MONTH_ROOM = 60;
export function month(raw: Raw): MonthPage {
  const { lang, zone, natal: { view }, date } = requestOf(raw, addDays(LAST_DATE, -MONTH_ROOM));
  const mark = marker(lang, 'month');
  /** У реченні в лапках названо спершу блок, потім його крок. */
  const { SLOW_NOTE } = voice(lang).f.month;
  const [block, step] = SLOW_NOTE.match(/[«“].+?[»”]/g) as [string, string];
  const report = monthReport(view, date, lang, zone);
  const seen = new Set<number>();
  return {
    ...report, slowNote: marker(lang, 'transits').withBold(SLOW_NOTE, [{ text: block, step: 'transits' }, { text: step, section: 'today' }]),
    days: report.days.map(({ events, ...day }) => ({
      ...day, events: events.map((x) => {
        const { planet, point, aspect, nature, kind, lunation, station } = x;
        return { ...mark.item(x, seen), kind, ...(planet && { planet }), ...(point && { point }), ...(aspect && { aspect }), ...(nature && { nature }), ...(lunation && { lunation }), ...(station && { station }) };
      }),
    })),
  };
}

export type YearPage = Omit<YearForecast, 'months' | 'sample'> & { months: (Item & Pick<YearMonth, 'start' | 'end' | 'past' | 'now' | 'quiet' | 'events'> & { headline: Piece[] })[] };
export function year(raw: Raw): YearPage {
  const { lang, zone, houses, natal, date } = requestOf(raw);
  const mark = marker(lang, 'year');
  const { place, name } = solarPlace(raw, natal);
  const { sample: _, months, ...report } = yearReport(natal.view, houses, date, { ...place, name }, lang, zone);
  const seen = new Set<number>();
  return { ...report, months: months.map((x) => ({ ...mark.item(x, seen), start: x.start, end: x.end, past: x.past, now: x.now, quiet: x.quiet, headline: mark.withGlyphs(x.headline), events: x.events })) };
}

export type RetroPage = Omit<RetroCalendar, 'items'> & { items: (Item & Pick<RetroItem, 'planet' | 'state' | 'facts' | 'spans'>)[] };
export function retro(raw: Raw): RetroPage {
  const { lang, zone, houses } = settingsIn(raw);
  const date = dateIn(raw.date, undefined, addDays(LAST_DATE, -HORIZON));
  const view = raw.person ? natalOf(raw.person, houses).view : null;
  const mark = marker(lang, 'retro');
  const report = retroCalendar(view, date, lang, zone);
  const seen = new Set<number>();
  return { ...report, items: report.items.map(({ planet, state, facts, spans, ...x }) => ({ ...mark.item({ ...x, why: [] }, seen), planet, state, facts, spans })) };
}
