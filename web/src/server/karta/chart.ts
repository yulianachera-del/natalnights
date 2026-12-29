/** Карта народження для екранів: дані, тлумачення, таблиці, коло й тексти, які відкриває клік по ньому. */
import enWheel from '../../texts/en/wheel.json' with { type: 'json' };
import ukWheel from '../../texts/uk/wheel.json' with { type: 'json' };
import { HOUSES, type Lang, cap, fill } from '../../lib/text.ts';
import type { AspectKey } from '../../lib/texts.ts';
import { norm360 } from '../../lib/zodiac.ts';
import { fullChart } from '../../wheel/full.ts';
import { PALETTES } from '../../wheel/themes.ts';
import { type WheelAspect, type WheelChart, type WheelTheme, wheel } from '../../wheel/wheel.ts';
import type { Aspect } from '../natal/aspects.ts';
import { offsetText } from '../natal/birth-time.ts';
import { CHART_KEYS, type ChartKey, isAngle, usedSystem } from '../natal/chart.ts';
import { aspectItems, aspectKey, aspectTitle } from '../reading/aspects.ts';
import { type NatalView, balanceOf, isMirror } from '../reading/facts.ts';
import { minorItems } from '../reading/minor.ts';
import { readingWithoutTime } from '../reading/no-time.ts';
import { reading } from '../reading/reading.ts';
import { type Voice, degrees, voice } from '../reading/say.ts';
import type { MinorItem, Portrait as PortraitData, ReadingItem, ReadingSection } from '../reading/types.ts';
import { imageArt, symbolArt } from './art.ts';
import { marker } from './mark.ts';
import { coordinates, historyNote, noTimeTexts, oldStyleNote, placeText, ui, zoneText } from './moment.ts';
import { type Natal, type Raw, natalOf, settingsIn, text as textIn } from './request.ts';
import type { Card, Paragraph, Piece, Portrait, Reading, Section, Target, Wheel } from './view.ts';

export interface AspectRow { a: ChartKey; b: ChartKey; names: [string, string]; aspect: string; orb: string }
export interface Tables {
  points: { key: ChartKey; name: string; position: Piece[]; house?: number }[];
  cusps: { house: number; position: Piece[] }[];
  majors: AspectRow[];
  minors: AspectRow[];
}
/** Що відкриває клік по колу: пункт тлумачення або вікно з текстом. */
export interface Spot { label: string; target?: Target; popup?: { title: string; paragraphs: Paragraph[] } }
export interface Meta {
  /** Дата, як її показує сайт, і час словами. */
  date: string;
  place: string;
  coordinates: string;
  zone: string;
  offset: string;
  notes: string[];
}
export interface ChartData {
  meta: Meta;
  reading: Reading;
  tables: Tables;
  wheel: Wheel;
  spots: Record<string, Spot>;
  /** Підпис під колом без часу народження. */
  wheelNote?: string;
}

const rounded = (x: number) => Number(x.toFixed(4));
export const wheelChart = ({ points, cusps }: Pick<NatalView, 'points' | 'cusps'>): WheelChart => ({
  points: Object.fromEntries(Object.values(points).map(({ key, longitude, retrograde }) => [key, { longitude: rounded(longitude), retrograde }])),
  cusps: cusps && cusps.map(({ longitude }) => ({ longitude: rounded(longitude) })),
});
export const wheelAspects = (aspects: readonly Aspect[]): WheelAspect[] => aspects.map(({ a, b, aspect }) => ({ a, b, aspect }));

function metaOf(natal: Natal, { date }: Voice, lang: Lang): Meta {
  const { place, moment, choice } = natal;
  return {
    date: date(natal.date), place: placeText(natal, lang), coordinates: coordinates(place), zone: zoneText(moment, choice.offset !== undefined, lang), offset: offsetText(moment.offset),
    notes: [historyNote(moment, lang), oldStyleNote(place, natal.date, lang)].filter(Boolean),
  };
}

/** Планети й точки, потім кути; десцендент і IC лише повторюють асцендент і MC. */
const TABLE_KEYS = [...CHART_KEYS.filter((key) => !isAngle(key)), ...CHART_KEYS.filter((key) => isAngle(key) && !isMirror(key))];
function tablesOf({ view, day }: Natal, { nom, number, short, t: { lines } }: Voice, lang: Lang): Tables {
  const { chart: T } = ui(lang);
  const position = ({ degree, sign }: { degree: number; sign: keyof typeof nom }) => `${degrees(degree)} ${nom[sign]}`;
  const { withGlyphs } = marker(lang);
  const row = (x: Aspect): AspectRow => {
    const [min, max] = (day?.orbs.get(x) ?? [x.orb, x.orb]).map((orb) => number(orb.toFixed(2))) as [string, string];
    return {
      a: x.a, b: x.b, names: [short(x.a), short(x.b)], aspect: lines.ASPECT[x.aspect as keyof typeof lines.ASPECT], orb: `${min === max ? min : `${min}–${max}`}°`,
    };
  };
  return {
    points: TABLE_KEYS.flatMap((key) => {
      const point = view.points[key];
      if (!point) return [];
      const place = day && key === 'moon' ? [day.charts[0], day.charts[2]].map((chart) => position(chart.points.moon)).join(' – ') : position(point);
      return [{ key, name: (T.names as Partial<Record<ChartKey, string>>)[key] ?? short(key), position: withGlyphs(place + (point.retrograde ? ' ℞' : '')), ...(point.house && { house: point.house }) }];
    }),
    cusps: (view.cusps ?? []).map((cusp, i) => ({ house: i + 1, position: withGlyphs(position(cusp)) })),
    majors: view.majors.map(row), minors: view.minors.map(row),
  };
}

function portraitOf({ bigThree, supports, ...rest }: PortraitData, say: Voice, lang: Lang): Portrait {
  const { portrait: T } = ui(lang);
  const { withGlyphs } = marker(lang);
  const names = bigThree.map(({ point }) => say.short(point));
  return {
    ...rest, bigThreeTitle: names.length === 3 ? T.bigThree : names.join(T.join),
    bigThree: bigThree.map(({ point, sign, image, picture }): Card => ({ title: withGlyphs(say.smooth(`${say.short(point)} ${say.loc[sign]}`)), text: image, art: imageArt(picture) })),
    supports: supports.map(({ symbol, name, text, count }, i): Card => ({ title: [fill(T.support, { n: i + 1, name })], text: cap(text), art: symbolArt(symbol), ...(count > 1 && { twice: true }) })),
  };
}
/** Блок «Баланс стихій» показує самі планети, а не лише кількість. */
function balanced(section: Section, { balance }: ReadingSection, view: NatalView): Section {
  if (!balance) return section;
  const { elements } = balanceOf(view);
  return { ...section, balance: { ...balance, elements } };
}

const MIRROR: Partial<Record<ChartKey, ChartKey>> = { descendant: 'ascendant', imum_coeli: 'medium_coeli' };
const FACING_ASPECT: Partial<Record<AspectKey, AspectKey>> = {
  conjunction: 'opposition', opposition: 'conjunction', trine: 'sextile', sextile: 'trine', square: 'square',
};
const ANGLE_HOUSE = { medium_coeli: 10, imum_coeli: 4, descendant: 7 } as const;

/** Кожна точка, номер дому й лінія на колі: підпис і те, що відкривається. */
function spotsOf(view: NatalView, sections: Reading['sections'], say: Voice, lang: Lang): Record<string, Spot> {
  const T = { uk: ukWheel, en: enWheel }[lang];
  const { why } = say;
  const { inText } = marker(lang);
  const targets = new Map<string, Target>();
  for (const { key: section, items, minor } of sections) {
    for (const { key } of [...items, ...(minor?.items ?? [])]) if (!targets.has(key)) targets.set(key, { view: section, item: key });
  }
  const spots: Record<string, Spot> = {};
  const add = (id: string, label: string | undefined, key: string, popup?: Spot['popup']) => {
    const target = targets.get(key);
    if (label && (target || popup)) spots[id] = { label, ...(target ? { target } : { popup: popup! }) };
  };
  const paragraphs = (texts: string[]): Paragraph[] => texts.filter(Boolean).map((text) => ({ sentences: [{ pieces: inText(text) }] }));
  const titled = ({ paragraphs: texts, title }: ReadingItem | MinorItem) => ({ title, paragraphs: paragraphs(texts) });

  for (const key of CHART_KEYS) add(`point-${key}`, why.point(view, key), key in ANGLE_HOUSE ? `house-${ANGLE_HOUSE[key as keyof typeof ANGLE_HOUSE]}` : `point-${key}`);
  if (view.cusps) for (const house of HOUSES) add(`house-${house}`, why.cusp(view, house), `house-${house}`);

  /** Аспект до Десцендента чи IC — це водночас аспект до протилежного кута; про нього в тлумаченні й ідеться. */
  function mirrored(x: Aspect): { twin: Aspect; note: string } | null {
    const end = isMirror(x.a) ? x.a : isMirror(x.b) ? x.b : null;
    const other = x.a === end ? x.b : x.a;
    const aspect = FACING_ASPECT[x.aspect];
    if (!end || !aspect || isAngle(other)) return null;
    const facing = MIRROR[end]!;
    const twin = view.majors.find(({ a, b, aspect: found }) => found === aspect && ((a === other && b === facing) || (a === facing && b === other)))
      ?? { ...x, a: other, b: facing, aspect };
    const to = (point: ChartKey, of: AspectKey) => T.TO[point as keyof typeof T.TO][of === 'conjunction' ? 1 : 0]!;
    const named = (of: AspectKey) => T.NAME[of as keyof typeof T.NAME];
    return {
      twin, note: fill(T.MIRROR, {
        A: cap(named(x.aspect)), x: to(end, x.aspect), b: named(aspect), y: to(facing, aspect), why: T.FACING[end as keyof typeof T.FACING],
      }),
    };
  }
  for (const x of view.majors) {
    const key = aspectKey(x);
    const title = aspectTitle(x, say.tenths(x.orb), say);
    if (targets.has(key)) add(key, why.aspect(x), key);
    else if (isAngle(x.a) && isAngle(x.b)) add(key, why.aspect(x), key, { title, paragraphs: paragraphs([T.ANGLES]) });
    else {
      const { twin, note } = mirrored(x) ?? { twin: x, note: '' };
      const [item] = aspectItems(view, [twin], say);
      add(key, why.aspect(x), aspectKey(twin), { title, paragraphs: paragraphs([note, ...item!.paragraphs]) });
    }
  }
  for (const x of view.minors) {
    const [item] = minorItems(view, [x], say);
    add(`aspect-${x.a}-${x.aspect}-${x.b}`, why.aspect(x), item!.key, titled(item!));
  }
  return spots;
}

export function chartData(raw: Raw): ChartData {
  const { lang, houses } = settingsIn(raw);
  const natal = natalOf(raw.person, houses);
  const { view, day, chart } = natal;
  const say = voice(lang);
  const { section, withGlyphs } = marker(lang);
  const text = day ? readingWithoutTime(day, lang) : reading(chart, lang);
  const sections = text.sections.map((x) => balanced(section(x), x, view));
  const T = noTimeTexts(lang);
  return {
    meta: metaOf(natal, say, lang),
    reading: { ...text, portrait: portraitOf(text.portrait, say, lang), summary: withGlyphs(text.summary), sections },
    tables: tablesOf(natal, say, lang), wheel: { chart: wheelChart(view), aspects: wheelAspects([...view.majors, ...view.minors]) }, spots: spotsOf(view, sections, say, lang),
    ...(day && {
      wheelNote: fill(T.WHEEL_NOTE, {
        mid: day.middle === '12:00' ? T.MID_NOON : day.middle, moon: `${say.tenths(norm360(day.charts[2].points.moon.longitude - day.charts[0].points.moon.longitude))}°`,
      }),
    }),
  };
}

/** Файл із повною картою; без часу народження — чисте коло, бо списків домів і кутів немає. */
export function chartFile(raw: Raw): { svg: string } {
  const { lang, houses } = settingsIn(raw);
  const natal = natalOf(raw.person, houses);
  const { chart, view, date, time, moment, name: place } = natal;
  const theme = Object.hasOwn(PALETTES, textIn(raw.theme)) ? raw.theme as WheelTheme : 'site';
  const name = textIn(raw.name) || ui(lang).form.noName;
  const aspects = wheelAspects([...view.majors, ...view.minors]);
  if (typeof time !== 'string') return { svg: wheel(wheelChart(view), aspects, { theme, title: name }) };
  return { svg: fullChart(chart, aspects, { theme, lang, name, place, date, time, offset: offsetText(moment.offset), houseSystem: usedSystem(chart) }) };
}
