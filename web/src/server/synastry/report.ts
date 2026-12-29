/** «Сумісність»: бал і стихії, аспекти між картами, планети в домах одне одного й композит. */
import type { Element } from '../../lib/astrology.ts';
import { type AspectKey, type House, type Lang, type Sign, cap, fill } from '../../lib/texts.ts';
import { TEN } from '../natal/chart.ts';
import { angleDiff } from '../../lib/zodiac.ts';
import { MAJOR } from '../natal/aspects.ts';
import { ELEMENTS, type CorePoint, type NatalView, type Nature, balanceOf, isOuter, natureOf, nextHouse } from '../reading/facts.ts';
import { mapValues } from '../reading/map.ts';
import type { ForecastItem, ForecastSection, Tile } from '../forecast/types.ts';
import { compositeOf } from './composite.ts';
import { type Voice, type Who, voice } from './say.ts';
import { type Birth, type Guest, type Score, type Side, type SynastryAspect, hasTime, planetsInHouses, scoreOf, sideOf, synastryAspects } from './synastry.ts';

export interface SynastryItem extends ForecastItem { sign?: Sign; orb?: number; planets?: CorePoint[] }
export interface SynastrySection extends Omit<ForecastSection, 'items'> {
  key: 'overview' | 'aspects' | 'theirs' | 'yours' | 'composite';
  items: SynastryItem[];
  /** Скільки пунктів видно одразу. */
  showFirst?: number;
  /** Заголовок сітки домів. */
  grid?: string;
}
export type ElementCounts = Record<Element, number>;
export interface Synastry {
  title: string;
  summary: string;
  /** Підпис карти іншої людини. */
  label: string;
  score: { value: number; low: number; high: number; rules: { text: string; points: number }[] };
  elements: { mine: ElementCounts; theirs: ElementCounts };
  sections: SynastrySection[];
  glance: Tile[];
  /** Пояснення, чого немає без часу народження. */
  noTime: string;
  composite: NatalView | null;
  compositeNote: string;
}

const SHOW_FIRST = 8;
const LEVELS = [['Minimal', 5], ['Medium', 10], ['Important', 15], ['Very Important', 20], ['Exceptional', 30], ['Rare Exceptional', Infinity]] as const;
/** З якої кількості планет стихія в людини сильна й коли різниця між двома помітна. */
const MANY = 4;
const CONTRAST = 3;
const COMPOSITE_PLANETS = ['mercury', 'venus', 'mars', 'saturn'] as const;
const SUN_MOON_ORB = 6;
const CROWDED = 3;

/** Положення точки з поміткою, чия вона; без дому, коли той не з цієї карти. */
const placeOf = (view: NatalView, key: CorePoint, label: string, say: Voice, withHouse = true) =>
  (withHouse ? say.why.point(view, key, label) : `${label}: ${say.why.place(view.points[key]!)}`);
const owned = (key: CorePoint, who: string, say: Voice) => `${say.short(key)} (${who})`;

function scoreItem({ value, lines, low, high }: Score, say: Voice): { item: SynastryItem; rules: Synastry['score']['rules'] } {
  const { T } = say;
  const rules = lines.map(({ rule, points, aspect, orb }) => ({
    text: T.SCORE_RULE[rule].replace(' (+{points})', '') + (aspect ? ` (${say.aspectName(aspect)}, ${say.tenths(orb!)}°)` : ''), points,
  }));
  const level = T.SCORE_LEVEL[LEVELS.find(([, limit]) => value < limit)![0]];
  const found = lines.map(({ rule, points }) => fill(T.SCORE_RULE[rule], { points }));
  const text = [fill(T.SCORE_TEXT, { level }), found.length ? `${say.scoreRules(found)}.` : T.SCORE_NONE, ...(low < high ? [fill(T.SCORE_RANGE, { low, high })] : [])];
  return {
    rules,
    // те саме правило буває двічі — в обидва боки, тож рядки «чому» тут не зводимо до різних
    item: {
      ...say.item({ key: 'score', title: fill(T.SCORE_TITLE, { score: low < high ? `${low}–${high}` : value }), paragraphs: [text.join(' ')], why: [], rule: T.RULE_SCORE }),
      why: rules.map((rule) => `${rule.text}: +${rule.points}`),
    },
  };
}

function elementsItem(mine: NatalView, theirs: NatalView, say: Voice): { item: SynastryItem; elements: Synastry['elements'] } {
  const { T } = say;
  const planets = { mine: balanceOf(mine).elements, theirs: balanceOf(theirs).elements };
  const counts = mapValues(planets, (elements) => mapValues(elements, (list) => list.length));
  const row = (n: ElementCounts) => ELEMENTS.map((e) => `${T.ELEMENT_WORD[e]} ${n[e]}`).join(', ');
  const notes = ELEMENTS.flatMap((e) => {
    const [a, b] = [counts.mine[e], counts.theirs[e]];
    if (a >= MANY && b >= MANY) return T.ELEMENT_SHARE[e];
    if (Math.abs(a - b) < CONTRAST) return [];
    return say.tell(fill(T.ELEMENT_GIVE[e], a > b ? { more: T.YOU_MORE, less: T.OTHER_LESS } : { more: T.OTHER_MORE, less: T.YOU_LESS }));
  });
  const line = (who: 'mine' | 'theirs') => ELEMENTS.map((e) => {
    const names = planets[who][e].map(say.short);
    return `${T.ELEMENT_WORD[e]} ${names.length}${names.length ? ` — ${names.join(', ')}` : ''}`;
  }).join('; ');
  return {
    elements: counts,
    item: say.item({
      key: 'elements', title: T.ELEMENTS_TITLE, paragraphs: [[say.tell(T.ELEMENTS_LINE, { a: row(counts.mine), b: row(counts.theirs) }), ...(notes.length ? notes : [T.ELEMENTS_EVEN])].join(' ')],
      why: [fill(T.WHY_ELEMENTS_YOU, { line: line('mine') }), say.tell(T.WHY_ELEMENTS_OTHER, { line: line('theirs') })],
    }),
  };
}

function aspectItem(x: SynastryAspect, mine: NatalView, theirs: NatalView, say: Voice): SynastryItem {
  const { T, who } = say;
  const { a, b, aspect, nature, orb } = x;
  const [slow, personal] = isOuter(a) ? [a, b] : [b, a];
  const pairs = T.SYN_PAIRS as Record<string, Record<Nature, string>>;
  const text = isOuter(slow) ? T.OUTER_TEXT[slow as keyof typeof T.OUTER_TEXT][nature] : (pairs[`${personal}:${slow}`] ?? pairs[`${slow}:${personal}`])![nature];
  const place = (view: NatalView, key: CorePoint) => say.smooth(`${say.mid(key)} ${say.loc[view.points[key]!.sign]}`);
  const label = (key: CorePoint, whose: string) => owned(key, whose, say);
  return {
    ...say.item({
      key: `aspect-${a}-${aspect}-${b}`, title: fill(T.ASPECT_TITLE, { a: say.short(a), b: say.short(b), other: who.label, aspect: say.aspectName(aspect) }),
      paragraphs: [`${cap(say.tell(T.ASPECT_WHO, { a: place(mine, a), b: place(theirs, b) }))} ${text}`],
      why: [
        placeOf(mine, a, label(a, T.YOU), say), placeOf(theirs, b, label(b, who.label), say),
        fill(T.WHY_ASPECT, { a: label(a, T.YOU), b: label(b, who.label), aspect: say.aspectName(aspect), orb: say.why.orb(orb) }),
      ],
      rule: T.RULE_ASPECT,
    }),
    position: fill(T.ORB, { orb: say.tenths(orb) }), planet: a, point: b, aspect, nature, orb,
  };
}

/** Планети однієї людини в домах іншої. */
function houseItems(owner: Side, guest: Side, whose: 'theirs' | 'yours', say: Voice): SynastryItem[] {
  const { T, who } = say;
  const yours = whose === 'yours';
  const [ownerName, guestName] = yours ? [who.label, T.YOU] : [T.YOU, who.label];
  const cusp = (house: House) => fill(T.WHY_CUSP, { nth: say.nth(house), who: ownerName, place: say.why.place({ ...owner.view.cusps![house - 1]!, retrograde: false }) });
  return planetsInHouses(owner, guest).map(({ house, planets }) => {
    const names = planets.map(say.short);
    const values = { planets: say.and(names), verb: T.VERB[planets.length > 1 ? 1 : 0]!, nth: say.nth(house) };
    const gift = (planet: Guest, i: number) => fill(i ? T.OVERLAY_ADDS_NEXT : T.OVERLAY_ADDS_FIRST, { Planet: say.start(planet), planet: say.mid(planet), gift: say.t.base.PLANET_GIFT[planet] });
    const gifts = planets.map(gift);
    const adds = gifts.length > 1 ? gifts.slice(0, -1).join(', ') + T.OVERLAY_ADDS_LAST + gifts.at(-1) : gifts[0];
    return {
      ...say.item({
        key: `${whose}-${house}`, title: fill(T.OVERLAY_TITLE, { nth: values.nth, planets: names.join(', ') }),
        paragraphs: [`${say.tell(yours ? T.OVERLAY_LINE_YOURS : T.OVERLAY_LINE, values)} ${say.tell((yours ? T.OVERLAY_YOURS : T.OVERLAY_THEIRS)[house])} ${adds}.`],
        why: [...planets.map((p) => placeOf(guest.view, p, owned(p, guestName, say), say, false)), cusp(house), cusp(nextHouse(house))], rule: T.RULE_HOUSE,
      }), house, planets,
    };
  });
}

/** Аспект Сонця й Місяця пари: орб тут ширший, ніж у секстиля між картами. */
function sunMoon({ points: { sun, moon } }: NatalView): { aspect: AspectKey; orb: number } | undefined {
  const distance = Math.abs(angleDiff(sun.longitude, moon.longitude));
  const [aspect, orb] = MAJOR.map(([key, angle]) => [key, Math.abs(distance - angle)] as const).reduce((best, x) => (x[1] < best[1] ? x : best));
  return orb <= SUN_MOON_ORB ? { aspect, orb } : undefined;
}

function compositeItems(composite: NatalView, mine: NatalView, theirs: NatalView, say: Voice): SynastryItem[] {
  const { T, who } = say;
  const { points } = composite;
  const base = say.t.base;
  const why = (keys: readonly CorePoint[]) => keys.flatMap((key) => [
    placeOf(composite, key, fill(T.IN_COMPOSITE, { planet: say.short(key) }), say),
    placeOf(mine, key, owned(key, T.YOU, say), say, false), placeOf(theirs, key, owned(key, who.label, say), say, false),
  ]);
  const item = (key: string, title: string, text: string, about: readonly CorePoint[], data: Partial<SynastryItem>): SynastryItem =>
    ({ ...say.item({ key: `couple-${key}`, title, paragraphs: [text], why: why(about), rule: T.RULE_COMPOSITE }), ...data });
  const single = (key: CorePoint, title: string, text: (house: House) => string) => {
    const { sign, house } = points[key]!;
    const data = { planet: key, sign, ...(key === 'ascendant' ? {} : { house: house! }) };
    return item(key, fill(title, { planet: say.short(key), sign_loc: say.loc[sign], nth: say.nth(house!) }), text(house!), [key], data);
  };

  const [sun, moon, ascendant] = [points.sun.sign, points.moon.sign, points.ascendant!.sign];
  const link = sunMoon(composite);
  const busiest = [...Map.groupBy(TEN, (planet) => points[planet].house!)].filter(([, planets]) => planets.length >= CROWDED).sort(([a, x], [b, y]) => y.length - x.length || a - b)[0];
  return [
    single('sun', T.COMP_SUN_TITLE, (h) => `${T.COMP_SUN[sun]} ${fill(T.COMP_HOUSE_LINE, { nth: say.nth(h) })} ${T.COMP_HOUSE[h]}`),
    single('moon', T.COMP_MOON_TITLE, (h) => `${T.COMP_MOON[moon]} ${fill(T.COMP_MOON_HOUSE, { scene: base.HOUSE_SCENE[h] })}`),
    single('ascendant', T.COMP_ASC_TITLE, () => T.COMP_ASC[ascendant]),
    ...(link ? [item('lights', fill(T.COMP_SUN_MOON_TITLE, { aspect: say.aspectName(link.aspect) }), T.COMP_SUN_MOON[natureOf(link.aspect)], ['sun', 'moon'], {
      ...link, nature: natureOf(link.aspect), position: fill(T.ORB, { orb: say.tenths(link.orb) }),
    })] : []),
    ...COMPOSITE_PLANETS.map((planet) => single(planet, T.COMP_PLANET_TITLE, (h) => fill(T.COMP_PLANET_LINE[planet], { style: base.SIGN_STYLE[points[planet].sign], scene: base.HOUSE_SCENE[h] }))),
    ...(busiest ? [busiest].map(([house, planets]) => item(
      'house', fill(T.COMP_FULL_TITLE, { nth: say.nth(house) }), `${fill(T.COMP_FULL_LINE, { nth: say.nth(house), planets: say.and(planets.map(say.mid)) })} ${T.COMP_HOUSE[house]}`, planets, { house, planets },
    )) : []),
  ];
}

export function synastryReport(mine: Birth, theirs: Birth, who: Who, lang: Lang): Synastry {
  const say = voice(lang, who);
  const { T } = say;
  const [a, b] = [sideOf(mine), sideOf(theirs)];
  const score = scoreOf(mine, theirs);
  const { item: scored, rules } = scoreItem(score, say);
  const { item: balance, elements } = elementsItem(a.view, b.view, say);
  const aspects = synastryAspects(a, b);
  const composite = hasTime(mine) && hasTime(theirs) ? compositeOf(mine, theirs) : null;
  const titles = { theirs: say.tell(T.HOUSES_THEIRS_TITLE), yours: say.tell(T.HOUSES_YOURS_TITLE) };
  const houses = (key: 'theirs' | 'yours', owner: Side, guest: Side, intro: string, grid: string): SynastrySection => ({
    key, title: titles[key], intro: say.tell(intro), grid: say.tell(grid), items: houseItems(owner, guest, key, say),
    empty: owner.timed ? T.HOUSES_NONE : say.tell(T.HOUSES_NONE_NOTIME[key]),
  });
  const count = (nature: Nature) => aspects.filter((x) => x.nature === nature).length;
  const values = [score.low < score.high ? `${score.low}–${score.high}` : score.value, aspects.length, `${count('soft')} / ${count('hard')}`, count('conj')];
  const unknown = a.timed ? (b.timed ? null : 'other') : b.timed ? 'you' : 'both';
  return {
    title: `${T.SYNASTRY_TITLE}: ${who.label}`, summary: T.SYNASTRY_SUMMARY, label: who.label, score: { value: score.value, low: score.low, high: score.high, rules }, elements,
    sections: [
      { key: 'overview', title: T.OVERVIEW_TITLE, intro: T.OVERVIEW_INTRO, items: [scored, balance] },
      {
        key: 'aspects', title: T.ASPECTS_TITLE, intro: T.ASPECTS_INTRO, items: aspects.map((x) => aspectItem(x, a.view, b.view, say)), showFirst: SHOW_FIRST,
        empty: fill(T.ASPECTS_NONE_HOUSES, titles), links: (['theirs', 'yours'] as const).map((key) => ({ text: fill(say.t.portrait.QUOTED, { x: titles[key] }), section: key })),
      },
      houses('theirs', a, b, T.HOUSES_THEIRS_INTRO, T.HOUSES_THEIRS_GRID_TITLE),
      houses('yours', b, a, T.HOUSES_YOURS_INTRO, T.HOUSES_YOURS_GRID_TITLE),
      {
        key: 'composite', title: T.COMPOSITE_TITLE, intro: T.COMPOSITE_INTRO, items: composite ? compositeItems(composite, a.view, b.view, say) : [],
        empty: unknown ? T.COMP_NOTIME : T.COMP_UNAVAILABLE,
      },
    ],
    glance: values.map((value, i) => ({ label: T.GLANCE[i]!, text: String(value), section: i ? 'aspects' : 'overview' })),
    noTime: unknown ? fill(T.NO_TIME_NOTE, { who: say.tell(T.NO_TIME_WHO[unknown]) }) : '', composite, compositeNote: say.tell(T.COMPOSITE_WHEEL_NOTE),
  };
}
