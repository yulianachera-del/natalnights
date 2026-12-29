/** Текст одного транзиту: що це за вплив, де він помітний, з чим пов'язаний у карті, коли сильніший і що робити. */
import { type House, cap, fill } from '../../lib/texts.ts';
import { DAY_MS } from '../../lib/dates.ts';
import { type CorePoint, type NatalView, type Nature, houseOfPoint } from '../reading/facts.ts';
import type { Step } from '../reading/types.ts';
import { natalLinks, strainOf, withBridge } from './links.ts';
import type { Memory } from './memory.ts';
import type { Voice } from './say.ts';
import { type Period, TRANSITING, type Transiting, isActive } from './transits.ts';

/** Гострі планети: з'єднання з ними теж просить обережності. */
const isHeavy = (planet: Transiting) => planet !== 'jupiter';
/** Два транзити «діють разом», якщо спільних днів не менше. */
const MIN_SHARED = 3;
const MAX_TOGETHER = 2;

export const periodKey = ({ planet, aspect, point, peak }: Period) =>
  `${planet}-${aspect}-${point}-${new Date(peak).toISOString().slice(0, 16).replace(/\D/g, '')}`;
const tense = (moment: string, day: string) => (moment < day ? 'past' : 'future');

export interface Transit {
  planet: Transiting;
  point: CorePoint;
  nature: Nature;
  period?: Period;
  /** Для неба обраної дати: дім, яким іде планета, й аспекти, що діють того ж дня. */
  now?: { house: House | null; hits: Map<CorePoint, Nature> };
  /** Попередня хвиля того самого транзиту. */
  previous?: string;
}
export interface Context { view: NatalView; day: string; periods: Period[]; memory: Memory; say: Voice }

/** Сцена з життя для дому, де стоїть точка. */
export function sceneSentence(view: NatalView, point: CorePoint, nature: Nature, sameHouse: House | null, memory: Memory, say: Voice): string {
  const T = say.f.transits;
  const house = houseOfPoint(view, point);
  if (!house || !(point in T.SCENE)) return '';
  const scenes = T.SCENE[point as keyof typeof T.SCENE][house];
  const scene = memory.pick(nature === 'hard' ? scenes.slice(2) : scenes.slice(0, 2));
  const lead = say.leadTo(memory.pick(T.WHERE_LEAD[nature]), scene);
  return fill(house === sameHouse ? T.WHERE_SAME : memory.pick(T.WHERE), { point: say.mid(point), Point: say.start(point), h: say.nth(house), lead });
}

/** Коли планета через ретроградність підходить кілька разів. */
function waves({ planet, aspect, nature, start, end, passes }: Period, { day, memory, say }: Context): string {
  if (passes.length < 2) return '';
  const T = say.f.transits;
  const name = say.short(planet);
  const exact = passes.filter((pass) => pass.exact).length;
  const times = start && end ? (T.TIMES as Record<number, string>)[exact] ?? T.TIMES_OPEN : T.TIMES_OPEN;
  const parts = [exact >= 2
    ? fill(T.REASON_EXACT, { planet: name, aspect: T.ASPECT_EXACT[aspect as keyof typeof T.ASPECT_EXACT], waves: T.WAVES[nature], times })
    : fill(T.REASON_NEAR, { planet: name, waves: T.WAVES[nature] })];
  const last = passes.at(-1)!;
  const days = (last.exact ? passes : passes.slice(0, -1)).map((pass) => pass.day);
  const add = (stage: 'first' | 'again' | 'last', group: string[]) => {
    if (group.length) parts.push(fill(memory.pick(T.STAGE[nature][stage][tense(group[0]!, day)]), { d: say.and(group.map(say.day)), theme: T.THEME[planet][nature] }));
  };
  add('first', days.slice(0, 1));
  for (const when of ['past', 'future']) add('again', days.slice(1, -1).filter((d) => tense(d, day) === when));
  if (days.length > 1) add('last', days.slice(-1));
  if (!last.exact) {
    const when = tense(last.day, day);
    parts.push(fill(T.NEAR_FACT[when], { d: say.day(last.day), planet: name, aspect: T.ASPECT_NO[aspect as keyof typeof T.ASPECT_NO] }));
    parts.push(fill(memory.pick(T.NEAR_MEANS[nature][when]), { example: T.NEAR_EXAMPLE[planet] }));
  }
  return parts.join(' ');
}

function ending({ planet, nature, period }: Transit, { day, memory, say }: Context): string {
  const T = say.f.transits;
  if (period?.passes.length === 1 && period.end && isActive(period, day) && period.passes[0]!.day < day) {
    return fill(memory.pick(T.FADING[nature]), { planet: say.short(planet), d: say.day(period.passes[0]!.day) });
  }
  const fresh = T.PRACTICE[planet][nature].filter((text) => memory.times(text) < T.PRACTICE_MAX);
  return fresh.length ? memory.pick(fresh) : '';
}

const latest = (...days: (string | null)[]) => days.reduce((a, b) => (!a || (b && b > a) ? b : a));
const earliest = (...days: (string | null)[]) => days.reduce((a, b) => (!a || (b && b < a) ? b : a));
/** Спільні дні двох періодів від обраної дати; порожньо, якщо їх замало. */
function shared(one: Period, two: Period, day: string) {
  const start = latest(one.start, two.start);
  const end = earliest(one.end, two.end);
  const since = latest(start, day)!;
  if (end && (Date.parse(end) - Date.parse(since)) / DAY_MS + 1 < MIN_SHARED) return null;
  return { since, start: start && start > day ? start : null, end };
}

/** Обставини: інші точки карти, доми й планети, які діють водночас. */
function circumstances({ planet, point, nature, period, now }: Transit, { view, periods, day, memory, say }: Context): string[][] {
  const T = say.f.transits;
  const hits = new Map(now?.hits);
  if (!now && period) for (const p of periods) if (p.planet === planet && p.point !== point && !hits.has(p.point) && shared(period, p, day)) hits.set(p.point, p.nature);
  const links = natalLinks(view, {
    natal: point, nature, sharp: isHeavy(planet), actorId: planet, actor: fill(now ? T.ACTOR_NOW : T.ACTOR_PART, { planet: say.short(planet) }), hits, when: T.WHEN,
  }, memory, say);

  const strain = strainOf(nature, isHeavy(planet));
  const together = period ? periods.filter((p) => p.point === point && p.planet !== planet) : [];
  const more: { since: string; text: string }[] = [];
  for (const p of together.sort((a, b) => TRANSITING.indexOf(b.planet) - TRANSITING.indexOf(a.planet))) {
    if (more.length >= MAX_TOGETHER) break;
    const span = shared(period!, p, day);
    if (!span || !memory.once('together', periodKey(period!), p.planet) || !memory.allow('together', periodKey(p))) continue;
    const kind = strainOf(p.nature, isHeavy(p.planet));
    const text = memory.pick((kind === 'open' ? T.SUPPORT : T.CAUTION)[p.planet]);
    const L = say.f.links;
    const when = fill(T.SPAN[span.start && span.end ? 'both' : span.end ? 'end' : span.start ? 'start' : 'open'], { ...say.spanDates(span.start, span.end), planet: say.short(p.planet) });
    more.push({ since: span.since, text: fill(memory.pickLink(L.MULTI[`${strain}:${kind}`], L.MULTI_MORE), { q: when, rel: say.relation(p.nature, L.NATAL_WITH[point]), text, Text: cap(text) }) });
  }
  return withBridge(say.f.links.BRIDGE, point, links, more.sort((a, b) => (a.since < b.since ? -1 : a.since > b.since ? 1 : 0)).map(({ text }) => text), memory, say);
}

export interface Told { paragraphs: string[]; modes: ('full' | '')[] }
export function story(transit: Transit, context: Context): Told {
  const { planet, point, nature, period, now, previous } = transit;
  const { view, day, memory, say } = context;
  const T = say.f.transits;
  const { first, rest, whole } = say.core(T.TRANSIT_TEXT[planet][point][nature], `${planet}:${point}:${nature}`);
  const head: string[] = [];
  const chain: string[] = [];
  const house = now?.house ?? null;
  const h = house ? say.nth(house) : '';
  const again = house !== null && memory.times(`house ${planet}`) > 0;
  if (house && (whole || !again)) {
    const text = fill(T.HOUSE_PASS, { planet: say.short(planet), h, text: T.HOUSE_PASS_TEXT[planet][house] });
    (say.sentences(text).length > 1 ? head : chain).push(text);
    memory.count(`house ${planet}`);
  }
  if (!whole) {
    const start = fill(memory.pick(T.LINK_START[house === null ? 'alone' : again ? 'again' : 'house']), { planet: say.short(planet), h });
    const names = { start, natal: T.NATAL[point] };
    if (previous) chain.push(fill(T.LINK_AGAIN[nature], names));
    else {
      const own = T.FACET[point][planet];
      const facet = memory.pick([own, ...Object.values(T.FACET[point]).filter((text) => text !== own)]);
      chain.push(say.linkFacet(fill(T.LINK[nature], names), point, facet, planet));
    }
  }
  chain.push(whole && (chain.length || head.length) ? T.WHOLE_LEAD + first : first, sceneSentence(view, point, nature, house, memory, say));

  let extras: string[][] = [];
  let tail = '';
  if (previous) {
    const when = tense(previous, day);
    tail = fill(T.REPEAT[when], { d: say.day(previous) }) + memory.pick(T.REPEAT_MEANS[nature][when]);
  } else {
    extras = circumstances(transit, context);
    tail = period ? waves(period, context) : '';
  }
  if (tail) chain.push(rest);
  else tail = `${rest} ${ending(transit, context)}`.trim();
  const blocks = [head, chain, ...extras, [tail]].map((parts, i, all) => ({ text: parts.filter(Boolean).join(' '), mode: i > 1 && i < all.length - 1 ? 'full' as const : '' as const }))
    .filter(({ text }) => text);
  return { paragraphs: blocks.map(({ text }) => say.tidy(text)), modes: blocks.map(({ mode }) => mode) };
}

/** Поради: головна й на найближчі точні дати. used — що вже радили в цьому розділі. */
export function steps({ planet, point, nature, period }: Transit, { view, day, memory, say }: Context, used: Set<string>): Step[] {
  const T = say.f.transits;
  const out: Step[] = [];
  const ahead = (period?.passes ?? []).filter((pass) => pass.exact && pass.day >= day).slice(0, 2).map((pass) => say.day(pass.day));
  const house = houseOfPoint(view, point);
  let near: Step | undefined;
  if (ahead.length && house) {
    let options: string[];
    if (point === 'ascendant' || point === 'medium_coeli') options = T.ANGLE_STEP[point][nature];
    else {
      const own = T.NEAR_POINT_STEP[point][house][nature === 'soft' ? 0 : nature === 'conj' ? 1 : 2]!;
      options = used.has(`near ${own}`) ? [own, ...T.HOUSE_STEP[house][nature]] : [own];
      used.add(`near ${own}`);
    }
    near = [fill(T.STEP_NEAR, { dates: say.and(ahead) }), memory.pick(options)];
  }
  const options = [...T.TRANSIT_STEP[planet][nature], ...T.TRANSIT_STEP_SPARE[nature]];
  const main = options.find((text) => !used.has(text)) ?? (near ? undefined : options.reduce((a, b) => (memory.times(`step ${b}`) < memory.times(`step ${a}`) ? b : a)));
  if (main) {
    used.add(main);
    memory.count(`step ${main}`);
    out.push([T.STEP_MAIN, main]);
  }
  if (near) out.push(near);
  return out.map(([label, text]) => [label, `${text}.`]);
}
