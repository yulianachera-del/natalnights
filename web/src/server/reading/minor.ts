/** Мінорні аспекти: квінтилі й напівсекстилі. Пункти пам'ятають сказане раніше, щоб не повторювати ролі планет. */
import { type House, SIGNS, cap, fill } from '../../lib/texts.ts';
import type { Aspect } from '../natal/aspects.ts';
import { aspectKey, byPair } from './aspects.ts';
import { type CoreAspect, type CorePoint, type NatalView, byCore, coreAspects, houseOfPoint, isOuter, natureOf } from './facts.ts';
import type { Voice } from './say.ts';
import type { MinorItem, ReadingSection, Step } from './types.ts';

const MAX_ITEMS = 6;
const ORB = 1.5;
/** Обставини: до двох основних аспектів тих самих точок з орбом до 4°. */
const MAX_MORE = 2;
const MORE_ORB = 4;
type Kind = 'quintile' | 'semi-sextile';
type Pair = [CorePoint, CorePoint];
const isAngle = (p: CorePoint): p is 'ascendant' | 'medium_coeli' => p === 'ascendant' || p === 'medium_coeli';
const isShared = (p: CorePoint) => p === 'jupiter' || p === 'saturn' || isOuter(p);

export function minorItems(view: NatalView, chosen: Aspect[], say: Voice): MinorItem[] {
  const { t: { minor: T, aspects }, loc, nom, nth, mid, start, short, why } = say;
  const majors = coreAspects(view).sort((x, y) => x.orb - y.orb);
  const signOf = (p: CorePoint) => view.points[p]!.sign;
  const houseIn = (p: CorePoint): House | null => (isAngle(p) ? null : houseOfPoint(view, p));

  const met = new Set<CorePoint>();
  const said = new Set<string>();
  const turns = new Map<string, number>();
  /** Варіанти фраз по черзі. */
  const turn = (key: string) => {
    const n = turns.get(key) ?? 0;
    turns.set(key, n + 1);
    return n;
  };
  const pick = (key: string, options: string[]) => options[turn(key) % options.length]!;
  const once = (text: string) => !said.has(text) && !!said.add(text);

  function meaning([a, b]: Pair, kind: Kind): string {
    const known = [a, b].filter((p) => met.has(p));
    const [fresh] = known.length === 1 ? [a, b].filter((p) => !met.has(p)) : [];
    const facts = (x: CorePoint, y: CorePoint) => ({
      A: start(x), a: mid(x), b: mid(y), linked: T.LINKED[x], aspect: T.NAME[kind], aspect_inst: T.NAME_INST[kind], with_b: T.WITH[y], a_inst: T.INST[x], b_inst: T.INST[y],
    });
    const fact = fresh ? fill(T.AGAIN, facts(known[0]!, fresh)) : cap(fill(pick(`fact ${kind}`, T.FACT[kind]), facts(a, b)));
    const role = fresh && { A: start(fresh), ra: T.ROLE[fresh] };
    const roles = role ? fill(T.ROLE_ONE, role) : known.length ? '' : fill(T.ROLES, { A: start(a), B: mid(b), ra: T.ROLE[a], rb: T.ROLE[b] });

    const [s1, s2] = [signOf(a), signOf(b)];
    const steps = (SIGNS.indexOf(s1) - SIGNS.indexOf(s2) + 12) % 12;
    const neighbours = kind === 'semi-sextile' && (steps === 1 || steps === 11) && once([s1, s2].sort().join(' '));
    const bare = (text: string) => text.slice(text.indexOf(' ') + 1);
    const how = neighbours ? [fill(pick('signs', T.NEIGHBOUR_SIGNS), { s1: bare(loc[s1]), s2: bare(loc[s2]), n1: nom[s1], n2: nom[s2] }), roles]
      : known.length && said.has(kind) ? [roles] : role ? [fill(T.ROLE_ONE_HOW[kind], role)] : [roles, pick(`how ${kind}`, T.HOW[kind])];
    said.add(kind);
    return [fact, ...how, byPair(T.CORE, a, b)![kind === 'quintile' ? 0 : 1]].filter(Boolean).join(' ');
  }

  /** Сцени домів і знаки кутів для точок, про які ще не йшлося. */
  function scenes(pair: Pair, kind: Kind): string {
    const fresh = pair.filter((p) => !met.has(p));
    pair.forEach((p) => met.add(p));
    const angles = fresh.filter(isAngle).map((p) => fill(T.ANGLE_LINE, { A: start(p), loc: loc[signOf(p)], x: T.ANGLE[p][signOf(p)] }));
    const placed = fresh.flatMap((p) => (isAngle(p) || !houseIn(p) ? [] : [{ p, house: houseIn(p)! }]));
    const [x, y] = placed;
    if (!x) return angles.join(' ');
    const need = ({ p, house }: typeof x) => T.NEED[p][house];
    if (kind === 'quintile') {
      return [...placed.map(({ p, house }, i) => fill(!i ? T.SCENE_FIRST : house === x.house ? T.SCENE_SAME : T.SCENE_SECOND,
        { A: start(p), nth: nth(house), scene: T.SCENE[p][house] })), ...angles].join(' ');
    }
    if (!y) return [fill(T.NEED_ONE, { A: start(x.p), nth: nth(x.house), need: need(x) }), ...angles].join(' ');
    const names = { A: start(x.p), B: mid(y.p), b: mid(y.p), nth: nth(x.house), n1: nth(x.house), n2: nth(y.house) };
    const apart = x.house === y.house || say.separateNeeds(need(x), need(y));
    return [
      fill(x.house === y.house ? T.NEED_SAME : T.NEED_HOUSES, names), fill(apart ? T.NEED_ALSO : T.NEED_JOIN, { x: cap(need(x)), y: need(y) }), ...angles,
    ].join(' ');
  }

  function circumstances(pair: Pair) {
    const found: { major: CoreAspect; other: CorePoint; target: CorePoint }[] = [];
    for (const major of majors) {
      const { a, b, orb } = major;
      const target = pair.find((p) => p === a || p === b);
      const other = target === a ? b : a;
      if (!target || orb > MORE_ORB || pair.includes(other) || (isOuter(a) && isOuter(b)) || found.some((x) => x.other === other)) continue;
      if (!once(aspectKey(major))) continue;
      found.push({ major, other, target });
      if (found.length === MAX_MORE) break;
    }
    const leads = found.length > 1 ? T.MORE_LEAD : T.MORE_LEAD_ONE;
    const text = [
      pair.every(isShared) && once('shared') && T.SHARED, found.length > 0 && leads[turn(`lead ${found.length}`)],
      ...found.map(({ major, other, target }) => {
        const nature = natureOf(major.aspect);
        return fill(T.MORE_LINE, { other: start(other), rel: T.REL[nature], target: (nature === 'conj' ? T.BESIDE : T.WITH)[target], text: T.OTHER[other][nature] });
      }),
    ].filter(Boolean).join(' ');
    return { text, majors: found.map(({ major }) => major) };
  }

  function stepsFor([a, b]: Pair, kind: Kind): Step[] {
    const text = byPair(T.STEP, a, b)![kind === 'quintile' ? 0 : 1]!;
    const steps: Step[] = once(text) ? [[fill(T.STEP_PAIR, { A: short(a), B: short(b), b: short(b) }), say.tip(text)]] : [];
    for (const p of [a, b]) {
      const house = houseIn(p);
      const advice = house && T.HOUSE_STEP[kind][house];
      if (advice && once(advice)) return [...steps, [fill(T.STEP_HOUSE, { A: short(p), nth: nth(house) }), say.tip(advice)]];
    }
    return steps;
  }

  return chosen.map((x) => {
    const pair = ([x.a, x.b] as Pair).sort(byCore);
    const kind = x.aspect as Kind;
    const slow = pair.every(isOuter);
    const more = slow ? { text: '', majors: [] } : null;
    const paragraphs: [string, '' | 'full'][] = slow ? [[fill(T.SLOW, { A: start(pair[0]), B: mid(pair[1]), b: mid(pair[1]) }), '']]
      : [[meaning(pair, kind), ''], [scenes(pair, kind), '']];
    const around = more ?? circumstances(pair);
    paragraphs.push([around.text, 'full']);
    const shown = paragraphs.filter(([text]) => text);
    return {
      aspect: x.aspect, points: pair, orb: x.orb,
      ...say.item({
        key: `minor-${pair[0]}-${kind}-${pair[1]}`,
        title: fill(aspects.ITEM_TITLE, { p1: short(x.a), label: T.NAME[kind], p2: short(x.b), orb: x.orb < 0.05 ? T.ORB_TINY : say.tenths(x.orb) }),
        paragraphs: shown.map(([text]) => text), modes: shown.map(([, mode]) => mode), steps: slow ? [] : stepsFor(pair, kind),
        why: [why.aspect(x), ...pair.map((p) => why.point(view, p)), ...around.majors.map(why.aspect)], rule: fill(T.RULE, { orb: say.number(ORB) }),
      }),
    };
  });
}

export function minorSection(view: NatalView, say: Voice): ReadingSection<MinorItem> {
  const { minor: T } = say.t;
  const items = minorItems(view, view.minors.slice(0, MAX_ITEMS), say);
  return { key: 'minor', title: T.TITLE, intro: items.length ? T.INTRO : fill(T.EMPTY, { orb: say.number(ORB) }), items };
}
