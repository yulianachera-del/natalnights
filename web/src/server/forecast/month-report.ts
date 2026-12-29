/** «Мій місяць»: календар на 30 днів із тлумаченням кожної події. */
import { type House, type Lang, SIGNS, fill } from '../../lib/texts.ts';
import { momentOf } from '../../lib/dates.ts';
import { position } from '../ephemeris.ts';
import { offsetAt } from '../natal/timezones.ts';
import { type NatalView, houseAt, houseOfPoint } from '../reading/facts.ts';
import { Memory } from './memory.ts';
import { type ExactTransit, type Ingress, type Lunation, MONTH_DAYS, type MonthEvent, type Station, monthDays } from './month.ts';
import { type Voice, voice } from './say.ts';
import { EXACT_ORB, isoDay } from './transits.ts';
import type { MonthForecast, MonthItem } from './types.ts';
import { PREDICTIVE_ORB } from '../natal/aspects.ts';
import { DAY_MS } from '../../lib/dates.ts';

/** Що вже сказано в попередніх днях: щоб не повторювати той самий транзит чи дім. */
interface Told { pairs: Map<string, string>; houses: Map<string, string>; memory: Memory }
interface Scene { view: NatalView; zone: string; say: Voice; told: Told }

/** «5 березня 2027, 14:05» за поясом відвідувача. */
function when(utc: number, { zone, say }: Scene): string {
  const local = new Date(utc + offsetAt(zone, utc / 1000) * 1000).toISOString();
  const [y, m, d] = local.slice(0, 10).split('-');
  return fill(say.f.month.WHEN, { d: d!, m: m!, y: y!, day: say.day(local.slice(0, 10)), time: local.slice(11, 16) });
}

function transitItem({ day, utc, planet, point, aspect, nature }: ExactTransit, scene: Scene, today: Set<string>) {
  const { view, say, told: { pairs, houses, memory } } = scene;
  const T = say.f.month;
  const touch = T.TOUCH[point][aspect as keyof (typeof T.TOUCH)[typeof point]];
  const noon = position(planet, momentOf(day, 12, 'UTC'));
  const house = houseAt(view, noon.longitude);
  const pair = `${planet} ${aspect} ${point}`;
  const before = pairs.get(pair);
  const paragraphs: string[] = [];
  let step = '';
  if (before) paragraphs.push(fill(T.AGAIN, { Planet: say.start(planet), touch: touch.short, prev: say.dayMonth(before) }));
  else if (planet === 'mars') {
    paragraphs.push(T.MARS_TEXT[point][nature]);
    const options = T.MARS_STEP[nature];
    step = `${options.find((text) => memory.once('mars', text)) ?? options[0]!}.`;
  } else {
    const parts: string[] = [];
    if (house && today.has(planet)) parts.push(fill(T.SENTENCE_ASPECT_SAME, { Planet: say.mid(planet), touch: touch.full }));
    else {
      if (house) {
        const first = houses.get(`${planet} ${house}`);
        const names = { Planet: say.start(planet), h: say.nth(house) };
        parts.push(first && first !== day ? fill(T.SENTENCE_HOUSE_AGAIN, { ...names, first: say.dayMonth(first) })
          : fill(T.SENTENCE_HOUSE, { ...names, focus: T.HOUSE_FOCUS[planet][house] }));
        if (!first) houses.set(`${planet} ${house}`, day);
      }
      parts.push(fill(T.SENTENCE_ASPECT, { pronoun: house ? say.pronoun(planet) : say.mid(planet), touch: touch.full }));
    }
    today.add(planet);
    const natal = point !== 'ascendant' && point !== 'medium_coeli' && houseOfPoint(view, point);
    if (natal && natal !== house) parts.push(fill(T.SENTENCE_NATAL, { point: say.mid(point), h: say.nth(natal), about: T.HOUSE_ABOUT[natal] }));
    const { result, step: advice } = T.RESULT[planet][point][nature];
    parts.push(fill(T.SENTENCE_RESULT, { result }));
    paragraphs.push(parts.join(' '));
    step = advice;
  }
  if (!before) pairs.set(pair, day);
  const sky = { sign: SIGNS[Math.floor(noon.longitude / 30) % 12]!, degree: noon.longitude % 30, retrograde: false };
  return {
    title: `${say.short(planet)} → ${say.short(point)}: ${say.aspectName(aspect)}`, paragraphs, step, planet, point, aspect, nature,
    why: [
      say.why.point(view, point),
      fill(T.WHY_SKY, { planet: say.short(planet), day: say.dayMonth(day), pos: say.why.place(sky) }) + yourHouse(house, say),
      fill(T.WHY_EXACT, { aspect: say.aspectName(aspect), when: when(utc, scene) }),
    ],
    rule: fill(T.WHY_RULE_TRANSIT, { exact: say.tenths(EXACT_ORB), orb: say.tenths(PREDICTIVE_ORB) }),
  };
}

const yourHouse = (house: House | null, say: Voice) => (house ? fill(say.f.month.WHY_SKY_HOUSE, { h: say.nth(house) }) : '');

function lunationItem({ phase, sign, house }: Lunation, { say }: Scene) {
  const T = say.f.month;
  const isNew = phase === 'new';
  const loc = say.loc[sign];
  const text = house ? {
    title: fill(isNew ? T.NEW_TITLE : T.FULL_TITLE, { loc, h: say.nth(house) }),
    paragraphs: [fill(isNew ? T.NEW_TEXT : T.FULL_TEXT, { h: say.nth(house), about: (isNew ? T.NEW_ABOUT : T.FULL_ABOUT)[house] })],
    step: (isNew ? T.NEW_STEP : T.FULL_STEP)[house], rule: T.WHY_LUNATION_RULE,
  } : {
    title: fill(isNew ? T.NOTIME_NEW_TITLE : T.NOTIME_FULL_TITLE, { loc }), paragraphs: [isNew ? T.NOTIME_NEW_TEXT : T.NOTIME_FULL_TEXT],
    step: isNew ? T.NOTIME_NEW_STEP : T.NOTIME_FULL_STEP, rule: T.WHY_LUNATION_RULE_NOTIME,
  };
  return { ...text, lunation: phase, why: [fill(T.WHY_LUNATION, { what: isNew ? T.NEW_WORD : T.FULL_WORD, loc }) + yourHouse(house, say)] };
}

function ingressItem({ house }: Ingress, { view, say }: Scene) {
  const T = say.f.month;
  const h = say.nth(house);
  return {
    title: fill(T.INGRESS_TITLE, { h }), paragraphs: [fill(T.INGRESS, { h, focus: T.HOUSE_FOCUS.sun[house] })], step: '', house,
    why: [say.why.cusp(view, house)], rule: T.WHY_INGRESS_RULE,
  };
}

function stationItem({ planet, turn, house, utc }: Station, scene: Scene) {
  const { say } = scene;
  const T = say.f.month;
  const { title, text, where } = T.STATION[planet][turn];
  return {
    title, paragraphs: [house ? `${text} ${fill(where, { h: say.nth(house), about: T.HOUSE_ABOUT[house] })}` : text], step: T.STATION_STEP[turn], planet, station: turn,
    why: [fill(T.WHY_STATION, { when: when(utc, scene) }) + yourHouse(house, say)], rule: T.WHY_STATION_RULE,
  };
}

/** zone — пояс відвідувача: за ним визначаємо день кожної події. */
export function monthReport(view: NatalView, start: string, lang: Lang, zone = 'UTC'): MonthForecast {
  const say = voice(lang);
  const T = say.f.month;
  const scene: Scene = { view, zone, say, told: { pairs: new Map(), houses: new Map(), memory: new Memory() } };
  const days = monthDays(view, start, zone).map(({ day, moonSign, moonHouse, events }) => {
    const today = new Set<string>();
    const build = (event: MonthEvent): MonthItem => {
      const made = event.kind === 'transit' ? transitItem(event, scene, today) : event.kind === 'lunation' ? lunationItem(event, scene)
        : event.kind === 'station' ? stationItem(event, scene) : ingressItem(event, scene);
      const { title, paragraphs, step, why, rule, ...data } = made;
      const name = 'point' in made ? `${made.planet}-${made.aspect}-${made.point}` : 'planet' in made ? `${made.planet}-${made.station}` : 'lunation' in made ? made.lunation : 'sun-house';
      return {
        ...say.item({ key: `${day}-${name}`, title: say.smooth(`${title}.`).slice(0, -1), paragraphs, steps: step ? [[fill(T.STEPS_LABEL, { day: say.dayMonth(day) }), step]] : [], why, rule }),
        ...data, kind: event.kind,
      };
    };
    return { day, moonSign, moonHouse, moon: moonHouse ? T.MOON_HOUSE[moonHouse] : '', events: events.map(build) };
  });
  const last = isoDay(Date.parse(start) + (MONTH_DAYS - 1) * DAY_MS);
  return { title: T.TITLE, start, end: last, dateText: `${say.day(start)} — ${say.day(last)}`, noTime: view.cusps ? '' : T.NOTIME_NOTE, days };
}
