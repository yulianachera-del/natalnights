/** «Основа карти»: головні акценти карти за вагою, від скупчень планет до ретроградності. */
import type { Element } from '../../lib/astrology.ts';
import { type House, SIGNS, type Sign, cap, fill } from '../../lib/texts.ts';
import { norm360 } from '../../lib/zodiac.ts';
import { type ChartKey, type Planet, TEN } from '../natal/chart.ts';
import { houseOf } from '../natal/houses.ts';
import { aspectKey, pairText, signsSentence } from './aspects.ts';
import {
  ANGLE_ORB, CORE, type CorePoint, ELEMENTS, HEMISPHERES, HEMISPHERE_MAJORITY, MODALITIES, type NatalView, QUINCUNX_ORB, type Reason,
  STELLIUM, TIGHT_ORB, among, balanceOf, byCore, chartShape, coreAspects, dignityOf, dominant, figures, houseOfPoint, inHemisphere,
  isOuter, isOuterAtHome, moonPhase, nearestAngle, nextHouse, oppositeHouse, receptions, retroPersonal, sharedElement, sharedModality,
  signRulers, stelliums, tightestPair, unaspected, yods,
} from './facts.ts';
import { joinLast, unique } from './map.ts';
import type { Voice } from './say.ts';
import type { ReadingItem, ReadingSection, Step } from './types.ts';

export type FindingKind = 'stellium' | 'stellium-house' | 'angle' | 'dominant' | 'ruler' | 'shape' | 'cross' | 'tsquare' | 'gtrine' | 'kite'
  | 'yod' | 'reception' | 'tight' | 'elements' | 'modality' | 'hemisphere' | 'phase' | 'unaspected' | 'retro';
/** Акцент карти: пункт розбору і те, що з нього бере портрет. */
export interface Finding extends ReadingItem {
  kind: FindingKind;
  weight: number;
  planets: ChartKey[];
  /** Опора портрета: символ, рядок і частини, з яких складається рядок про кілька таких опор. */
  symbol?: string;
  pillar?: string;
  parts?: (string | number)[];
  words?: string[];
}
type Draft = Omit<Partial<Finding>, 'why'> & Pick<Finding, 'kind' | 'weight' | 'title' | 'paragraphs'> & { why: (string | false | undefined)[] };

export function findings(view: NatalView, say: Voice): Finding[] {
  const { points } = view;
  const { t: { base: T, portrait: P }, loc, nom, gen, nth, mid, start, short, names, and, why } = say;
  const aspects = coreAspects(view);
  const place = (key: CorePoint) => {
    const house = houseOfPoint(view, key);
    const sign = loc[points[key]!.sign];
    return house && key !== 'ascendant' && key !== 'medium_coeli' ? fill(T.AT_HOUSE, { loc: sign, h: nth(house) }) : fill(T.AT, { loc: sign });
  };
  const at = (key: CorePoint) => mid(key) + place(key);
  const areas = (houses: House[]) => houses.map((h) => T.HOUSE_AREA[h]).join('; ');
  const housesOf = (keys: readonly CorePoint[]) => unique(keys.flatMap((key) => houseOfPoint(view, key) ?? []));
  const position = (key: ChartKey) => why.point(view, key);
  const inHouseStep = (planet: Planet, house: House): Step => [fill(T.STEP_IN_HOUSE, { name: start(planet), h: nth(house) }), say.houseStep(planet, house)];

  const draft = (parts: Draft): Finding =>
    ({ ...parts, planets: parts.planets ?? [], ...say.item({ ...parts, key: ['base', parts.key ?? parts.kind, ...parts.planets ?? []].join('-') }) });

  function stelliumFindings(): Finding[] {
    const { signs, houses } = stelliums(view);
    const houseStep = (house: House): Step => [fill(T.STEP_STELLIUM_HOUSE, { h: nth(house) }), fill(T.STEP_STELLIUM_HOUSE_TEXT, { apply: T.HOUSE_APPLY[house] })];
    return [
      ...signs.map(([sign, planets]) => {
        const opposite = SIGNS[(SIGNS.indexOf(sign) + 6) % 12]!;
        const [meaning, image] = T.STELLIUM_SIGN[sign] as [string, string];
        const shared = unique(planets.map((p) => points[p].house));
        const house = shared.length === 1 ? shared[0] : null;
        const both = (T.STELLIUM_BOTH as Partial<Record<Sign, string>>)[sign];
        const values = { loc: loc[sign], opp: nom[opposite], opp_gen: gen[opposite], balance: T.STELLIUM_BALANCE[sign], h: house ? nth(house) : '' };
        return draft({
          kind: 'stellium', weight: 6 + planets.length, planets, image, picture: `sign:${sign}`,
          title: fill(house ? T.STELLIUM_TITLE_HOUSE : T.STELLIUM_TITLE, values),
          paragraphs: [
            `${fill(T.STELLIUM_LEAD, { count: say.countPlanets(planets.length), loc: loc[sign], names: names(planets.map(mid)) })} ${meaning}`,
            `${fill(T.STELLIUM_GIFTS, { gifts: planets.map((p) => `${mid(p)} — ${T.PLANET_GIFT[p]}`).join(T.GIFTS_JOIN) })} ${fill(T.STELLIUM_LIFE_LINE, { life: T.STELLIUM_LIFE[sign] })}`,
            ...(house ? [fill(T.STELLIUM_IN_HOUSE, { h: nth(house), text: T.STELLIUM_HOUSE[house] })] : []),
            fill(T.STELLIUM_BALANCE_LINE, values),
          ],
          steps: [
            both ? [fill(T.STEP_STELLIUM_BOTH, values), both] : [fill(T.STEP_STELLIUM, values), T.STELLIUM_STEP[sign as keyof typeof T.STELLIUM_STEP]],
            ...(house ? [houseStep(house)] : []),
            ...(both ? [] : [[fill(T.STEP_OPPOSITE_SIGN, values), fill(T.STEP_OPPOSITE_SIGN_TEXT, values)] satisfies Step]),
          ],
          why: planets.map(position), rule: fill(T.RULE_STELLIUM, { n: STELLIUM }) + (house ? T.RULE_STELLIUM_SAME_HOUSE : ''),
          symbol: `sign:${sign}`, words: P.SIGN_KEYWORDS[sign], pillar: fill(P.P_STELLIUM, { loc: loc[sign], theme: P.SIGN_THEME[sign] }),
        });
      }),
      ...houses.map(([house, planets]) => {
        const opposite = oppositeHouse(house);
        return draft({
          kind: 'stellium-house', weight: 5 + planets.length, planets, image: T.STELLIUM_HOUSE_IMAGE, picture: 'stellium-house',
          title: fill(T.STELLIUM_HOUSE_TITLE, { h: nth(house) }),
          paragraphs: [
            `${fill(T.STELLIUM_HOUSE_LEAD, {
              count: say.countPlanets(planets.length), h: nth(house), names: names(planets.map((p) => `${mid(p)} (${loc[points[p].sign]})`)), text: T.STELLIUM_HOUSE[house],
            })} ${fill(T.STELLIUM_HOUSE_SCENE, { scene: T.HOUSE_SCENE[house] })}`,
            fill(T.STELLIUM_HOUSE_BALANCE, { h: nth(opposite), topic: T.HOUSE_TOPIC[opposite] }),
          ],
          steps: [houseStep(house), [fill(T.STEP_OPPOSITE_HOUSE, { h: nth(opposite) }), fill(T.STEP_OPPOSITE_HOUSE_TEXT, { topic: T.HOUSE_TOPIC[opposite] })]],
          why: [...planets.map(position), why.cusp(view, house), why.cusp(view, nextHouse(house))], rule: fill(T.RULE_STELLIUM_HOUSE, { n: STELLIUM }),
          symbol: 'stellium-house', pillar: fill(P.P_STELLIUM_HOUSE, { nth: nth(house) }), parts: [house],
        });
      }),
    ];
  }

  function angleFinding(planet: Planet): Finding[] {
    const near = nearestAngle(view, planet);
    if (!near) return [];
    const { angle, orb } = near;
    const [where, brief, meaning] = T.ANGLE_TEXT[angle] as [string, string, string];
    return [draft({
      kind: 'angle', weight: orb <= 3 ? 7 : 5, planets: [planet], image: T.ANGLE_IMAGE[angle], picture: `angle:${angle}`, title: `${start(planet)} ${where}`,
      paragraphs: [
        `${fill(T.ANGLE_LEAD, { name: start(planet), core: T.PLANET_CORE[planet], where, near: T.ANGLE_NEAR[orb <= 3 ? 'True' : 'False'], orb: say.tenths(orb) })} ${meaning}`,
        T.ANGLE_PLANET[angle][planet] + (isOuter(planet) ? '' : ` ${say.actsInSign(planet, points[planet].sign)}`),
      ],
      steps: [[`${start(planet)} ${brief}`, T.ANGLE_USE[angle]]],
      why: [position(planet), position(angle), fill(T.WHY_ANGLE_DIST, { a: short(planet), b: short(angle), deg: `${say.tenths(orb)}°` })],
      rule: fill(T.RULE_ANGLE, { orb: ANGLE_ORB }),
      symbol: `planet:${planet}`, words: P.PLANET_KEYWORDS[planet], pillar: fill(P.P_ANGLE, { name: mid(planet), on: P.ANGLE_ON[angle], core: T.PLANET_CORE[planet] }),
    })];
  }

  function dominantFinding(): Finding {
    const { planet, reasons } = dominant(view);
    const name = mid(planet);
    const { sign, house } = points[planet];
    const [meaning, image] = T.DOMINANT_TEXT[planet] as [string, string];
    const near = nearestAngle(view, planet);
    const [, brief = '', onAngle] = near ? T.ANGLE_TEXT[near.angle] as [string, string, string] : [];
    const say1 = (reason: Reason) => (reason.why === 'aspects' ? say.closeAspects(reason.count)
      : reason.why === 'angle' ? fill(T.DOMINANT_WHY.angle, { angle: T.DOMINANT_WHY_ANGLE[reason.angle], orb: say.tenths(reason.orb) })
      : T.DOMINANT_WHY[reason.why]);
    const signsOf = reasons.map(say1);
    return draft({
      kind: 'dominant', weight: near && near.orb <= 3 ? 7 : 6, planets: [planet], image, picture: `planet:${planet}`,
      title: fill(near ? T.DOMINANT_TITLE_ANGLE : T.DOMINANT_TITLE, { name, short: brief, archetype: T.ARCHETYPE[planet] }),
      paragraphs: [
        fill((reasons.length ? T.DOMINANT_LEAD : T.DOMINANT_LEAD_PLAIN)[planet], { name, core: T.PLANET_CORE[planet], why: signsOf.length ? names(signsOf) : '' }),
        `${meaning} ${fill(T.DOMINANT_LIFE_LINE, { life: T.DOMINANT_LIFE[planet] })}`,
        ...(near ? [`${onAngle} ${T.ANGLE_PLANET[near.angle][planet]}`] : []),
        ...(house ? [fill(T.DOMINANT_ARENA, { acts: say.actsInSign(planet, sign), h: nth(house), topic: T.HOUSE_TOPIC[house] })] : []),
      ],
      steps: [
        [cap(fill(T.STEP_DOMINANT, { name })), `${T.DOMINANT_PRACTICE[planet]}.`],
        ...(near ? [[`${start(planet)} ${brief}`, T.ANGLE_USE[near.angle]] satisfies Step] : []),
        ...(house ? [inHouseStep(planet, house)] : []),
      ],
      why: [
        position(planet), ...signsOf.map((text) => fill(T.WHY_FEATURE, { text })),
        ...aspects.filter(({ a, b, orb }) => (a === planet || b === planet) && orb <= 6).map(why.aspect),
      ],
      rule: T.RULE_DOMINANT, symbol: `planet:${planet}`, words: P.PLANET_KEYWORDS[planet],
      pillar: fill(P.P_DOMINANT, { name, core: T.PLANET_CORE[planet] }),
    });
  }

  function rulerFinding(): Finding[] {
    if (!points.ascendant) return [];
    const { sign } = points.ascendant;
    const [modern, old] = signRulers(sign);
    const ruler = points[modern];
    const house = ruler.house!;
    const dignity = dignityOf(modern, ruler.sign);
    const returnTo = (T.RULER_RETURN as Record<number, string>)[house];
    const second = old === modern ? null : { planet: old, point: points[old], house: points[old].house! };
    return [draft({
      kind: 'ruler', weight: 4.5, planets: unique([modern, old]), title: fill(T.RULER_TITLE, { name: mid(modern) }),
      image: fill(T.RULER_IMAGE, { archetype: T.ARCHETYPE[modern], planet: mid(modern) }), picture: 'ruler',
      paragraphs: [
        [
          fill(T.RULER_LEAD, { loc: loc[sign], name: mid(modern), Name: start(modern), ploc: loc[ruler.sign], h: nth(house), house_text: T.RULER_HOUSE[house] }),
          dignity ? T.DIGNITY_TEXT[dignity] : isOuterAtHome(modern, ruler.sign) ? T.RULER_OWN_OUTER : '',
          fill(T.RULER_STYLE, { style: T.SIGN_STYLE[ruler.sign] }),
        ].filter(Boolean).join(' '),
        ...(second ? [fill(T.RULER_TRAD, {
          sign: nom[sign], sign_gen: gen[sign], trad: mid(old), loc: loc[second.point.sign], h: nth(second.house), area: T.HOUSE_AREA[second.house],
        })] : []),
      ],
      steps: [
        ...(returnTo ? [[T.RULER_STEP_RETURN, fill(T.RULER_STEP_RETURN_TEXT, { text: returnTo })] satisfies Step] : []),
        inHouseStep(modern, house), ...(second ? [inHouseStep(old, second.house)] : []),
      ],
      why: [position('ascendant'), why.ruler(sign, modern), position(modern), second && why.ruler(sign, old, true), second && position(old)].map((x) => x ?? false),
      rule: T.RULE_RULER, symbol: 'ruler', words: P.PLANET_KEYWORDS[modern], pillar: fill(P.P_RULER, { name: mid(modern), nth: nth(house) }),
    })];
  }

  function shapeFinding(): Finding[] {
    const found = chartShape(view);
    if (!found) return [];
    const { shape, first, last, handle, emptyHouses } = found;
    const [name, label, text, image] = T.CHART_SHAPES[shape] as [string, string, string, string];
    const planet = handle?.planet;
    const led = shape === 'bundle' || shape === 'bowl' || shape === 'locomotive';
    return [draft({
      kind: 'shape', weight: 4, planets: planet ? [planet] : [], image, picture: `shape:${shape}`,
      title: planet ? fill(T.SHAPE_BUCKET_TITLE, { title: name, planet: mid(planet) }) : name,
      paragraphs: [
        planet ? fill(text, { planet: mid(planet), core: T.PLANET_CORE[planet] }) : text,
        ...(led ? [fill(T.SHAPE_LEAD, { planet: mid(first), core: T.PLANET_CORE[first] }) + (emptyHouses.length ? ` ${fill(T.SHAPE_EMPTY, {
          houses: say.houseList(emptyHouses.map(nth)), topics: emptyHouses.map((h) => T.HOUSE_TOPIC[h]).join('; '),
        })}` : '')] : []),
      ],
      steps: [[label, T.SHAPE_STEP[shape]]],
      why: [
        fill(T.WHY_SPAN, { deg: `${say.tenths(found.span)}°`, a: short(first), b: short(last) }), fill(T.WHY_GAP, { deg: `${say.tenths(found.gap)}°` }),
        ...(handle ? [position(handle.planet), fill(T.WHY_HANDLE, { a: short(handle.planet), deg: `${say.tenths(handle.distance)}°` })] : []),
        led && fill(T.WHY_LEADING, { a: short(first) }),
      ],
      rule: T.RULE_SHAPE[shape], symbol: `shape:${shape}`,
      pillar: planet ? fill(P.P_SHAPE_HANDLE, { shape: P.SHAPE[shape], name: mid(planet) }) : P.SHAPE[shape],
    })];
  }

  /** Гойдалка між домами двох точок, що стоять навпроти. */
  function swing(a: CorePoint, b: CorePoint, short: boolean): string {
    const [x, y] = [houseOfPoint(view, a), houseOfPoint(view, b)];
    if (!x || !y || x === y) return short ? T.SWING_SHORT_PLAIN : fill(T.SWING_PLAIN, { a: cap(at(a)), b: at(b) });
    return fill(short ? T.SWING_SHORT : T.SWING, { a: cap(at(a)), b: at(b), area_a: T.AREA_IN[x], area_b: T.AREA_IN[y] });
  }
  const crossStyle = (keys: readonly CorePoint[]) => {
    const shared = sharedModality(view, keys);
    return shared ? `${T.CROSS_STYLE[shared]} ` : '';
  };
  const figureWhy = (keys: CorePoint[]) => [...keys.map(position), ...among(aspects, keys).map(why.aspect)];

  function figureFindings(): Finding[] {
    const { crosses, tsquares, trines } = figures(view);
    return [
      ...crosses.map(([one, two]) => {
        const keys = [...one, ...two];
        const sorted = keys.toSorted(byCore);
        return draft({
          kind: 'cross', weight: 6, planets: keys, image: T.PATTERN_IMAGE.cross, picture: 'cross', title: fill(T.CROSS_TITLE, { names: sorted.map(short).join(', ') }),
          paragraphs: [
            fill(T.CROSS_LEAD, { names: names(sorted.map(mid)) }),
            ...[one, two].map(([a, b], i) => fill(T.CROSS_PAIR, { nth: T.CROSS_PAIR_NTH[i]!, need_a: T.NEED[a], need_b: T.NEED[b], swing: swing(a, b, false) })),
            crossStyle(keys) + T.CROSS_STRESS,
          ],
          steps: [[T.CROSS_STEP_LABEL, T.CROSS_STEP]], why: figureWhy(keys), rule: T.RULE_CROSS + T.RULE_FIGURE_TAIL, symbol: 'cross', pillar: P.P_CROSS,
        });
      }),
      ...tsquares.map(({ a, b, apex: c }) => {
        const house = houseOfPoint(view, c);
        const [x, y] = [houseOfPoint(view, a), houseOfPoint(view, b)];
        const release = norm360(points[c]!.longitude + 180);
        const exit = view.cusps && { house: houseOf(release, view.cusps.map(({ longitude }) => longitude)), sign: SIGNS[Math.floor(release / 30)]! };
        return draft({
          kind: 'tsquare', weight: 5, planets: [a, b, c], image: T.PATTERN_IMAGE.tsquare, picture: 'tsquare',
          title: fill(T.TSQUARE_TITLE, { a: say.shortThe(a), b: say.shortThe(b), c: say.shortThe(c) }),
          paragraphs: [
            `${fill(T.TSQUARE_LEAD, { a: at(a), b: at(b), c: at(c) })} ${fill(T.TSQUARE_NEEDS, { need_a: T.NEED[a], need_b: T.NEED[b], c: mid(c), need_c: T.NEED[c] })}`,
            [
              swing(a, b, true), fill(T.TSQUARE_OUT, { where: house ? fill(T.TSQUARE_OUT_WHERE, { area: T.HOUSE_AREA[house] }) : '' }),
              fill(T.TSQUARE_APEX, { stress: T.STRESS[c] }),
            ].join(' '),
            crossStyle([a, b, c]) + fill(T.TSQUARE_MATURE, { mature: T.MATURE[c] }),
            ...(exit ? [fill(T.TSQUARE_RELEASE, { h: nth(exit.house), topic: T.HOUSE_TOPIC[exit.house], sign: nom[exit.sign], sign_gen: gen[exit.sign] })] : []),
          ],
          steps: [
            ...(exit ? [
              [fill(T.STEP_RELEASE_HOUSE, { h: nth(exit.house) }), fill(T.STEP_RELEASE_HOUSE_TEXT, { text: T.RELEASE_HOUSE[exit.house] })],
              [fill(T.STEP_RELEASE_SIGN, { sign: nom[exit.sign], sign_gen: gen[exit.sign] }), fill(T.STEP_RELEASE_SIGN_TEXT, { text: T.RELEASE_SIGN[exit.sign] })],
            ] satisfies Step[] : []),
            [fill(T.STEP_APEX, { c: start(c) }), `${T.STEP[c]}.`],
            ...(x && y && x !== y ? [[fill(T.STEP_SWING, { a: start(a), b: mid(b) }), T.SWING_STEP] satisfies Step] : []),
          ],
          why: figureWhy([a, b, c]), rule: T.RULE_TSQUARE + T.RULE_FIGURE_TAIL, symbol: 'tsquare', pillar: fill(P.P_TSQUARE, { name: mid(c) }), parts: [mid(c)],
        });
      }),
      ...trines.flatMap(({ corners, kites }) => {
        const element = sharedElement(view, corners);
        const theme = element ? T.ELEMENT_TRINE[element] : T.TRINE_MIXED;
        const houses = housesOf(corners);
        const listed = corners.map(short).join(', ');
        const trine = draft({
          kind: 'gtrine', weight: 5, planets: [...corners], image: T.PATTERN_IMAGE.gtrine, picture: 'gtrine', title: fill(T.TRINE_TITLE, { names: listed }),
          paragraphs: [fill(T.TRINE_LEAD, { links: names(corners.map(at)), theme }), (houses.length > 1 ? fill(T.TRINE_AREAS, { areas: areas(houses) }) : '') + T.TRINE_TRAP],
          steps: [[T.TRINE_STEP_LABEL, `${T.TRINE_STEP[element ?? 'mixed']}.`]],
          why: figureWhy([...corners]), rule: T.RULE_TRINE + T.RULE_FIGURE_TAIL, symbol: 'gtrine', pillar: fill(P.P_GTRINE, { theme }), parts: [theme],
        });
        const [tail, ...more] = kites;
        if (!tail) return [trine];
        const where = housesOf(kites).length ? fill(T.KITE_WHERE, { areas: areas(housesOf(kites)) }) : '';
        const together = new Set(kites.map(place)).size === 1;
        const lead = more.length ? `${fill(T.KITE_LEAD_MANY, {
          n: T.KITE_COUNT[kites.length] ?? String(kites.length), ds: together ? and(kites.map(mid)) + place(tail) : and(kites.map(at)),
        })} ${fill(T.KITE_NEED_MANY, { needs: kites.map((p) => fill(T.NEED_ITEM, { need: T.NEED[p] })).join('; ') })}`
          : `${fill(T.KITE_LEAD, { d: at(tail) })} ${fill(T.KITE_NEED, { need: T.NEED[tail] })}`;
        return [trine, draft({
          kind: 'kite', weight: 5.5, planets: [...corners, ...kites], image: T.PATTERN_IMAGE.kite, picture: 'kite',
          title: fill(more.length ? T.KITE_TITLE_MANY : T.KITE_TITLE, { names: listed, tails: and(kites.map(short)) }),
          paragraphs: [lead + where], steps: [[T.KITE_STEP_LABEL, more.length ? T.KITE_STEP_MANY : T.KITE_STEP]],
          why: figureWhy([...corners, ...kites]), rule: T.RULE_KITE + T.RULE_FIGURE_TAIL, symbol: 'kite',
          pillar: fill(P.P_KITE, { names: and(kites.map(mid)) }), parts: kites.map(mid),
        })];
      }),
      ...yods(view).map(({ sextile, apex: c, base }) => {
        const [a, b] = [sextile.a, sextile.b].sort(byCore) as [Planet, Planet];
        const house = points[c].house;
        return draft({
          kind: 'yod', weight: 5, planets: [a, b, c], image: T.PATTERN_IMAGE.yod, picture: 'yod', title: fill(T.YOD_TITLE, { a: short(a), b: short(b), c: short(c) }),
          paragraphs: [
            `${fill(T.YOD_LEAD, { c: at(c), need: T.NEED[c] })} ${fill(T.YOD_INTRO, { a: cap(at(a)), b: at(b), c: mid(c) })}${house ? fill(T.YOD_WHERE, { area: T.HOUSE_AREA[house] }) : ''}`,
            fill(T.YOD_STRESS, { stress: T.STRESS[c], mature: T.MATURE[c] }),
          ],
          steps: [[fill(T.STEP_YOD, { c: start(c) }), `${T.STEP[c]}.`]],
          why: [
            ...[a, b, c].map(position), why.aspect(sextile),
            ...base.toSorted((x, y) => byCore(x.planet, y.planet)).map(({ planet, distance }) => fill(T.WHY_QUINCUNX, { a: short(planet), b: short(c), deg: `${say.tenths(distance)}°` })),
          ],
          rule: fill(T.RULE_YOD, { orb: QUINCUNX_ORB }), symbol: 'yod', pillar: fill(P.P_YOD, { name: mid(c) }), parts: [mid(c)],
        });
      }),
    ];
  }

  function receptionFinding([a, b]: [Planet, Planet]): Finding {
    const [pa, pb] = [points[a], points[b]];
    const [ha, hb] = [pa.house, pb.house];
    const ruler = (sign: Sign, planet: Planet) => why.ruler(sign, planet, signRulers(sign)[0] !== planet);
    return draft({
      kind: 'reception', weight: 3.5, planets: [a, b], image: T.PATTERN_IMAGE.reception, picture: 'reception', title: fill(T.RECEPTION_TITLE, { a: short(a), b: short(b) }),
      paragraphs: [
        cap(fill(T.RECEPTION_LEAD, { a: mid(a), b: mid(b), ta: T.PLANET_CORE[a], tb: T.PLANET_CORE[b], la: loc[pa.sign], lb: loc[pb.sign] })),
        ...(!ha || !hb ? [] : ha === hb ? [fill(T.RECEPTION_SAME, { h: nth(ha), t: T.HOUSE_TOPIC[ha] })]
          : [cap(fill(T.RECEPTION_WHERE, { a: mid(a), b: mid(b), ha: nth(ha), hb: nth(hb), ta: T.HOUSE_TOPIC[ha], tb: T.HOUSE_TOPIC[hb] }))]),
      ],
      steps: !ha || !hb ? []
        : ha === hb ? [[fill(T.STEP_RECEPTION_SAME, { h: nth(ha) }), fill(T.RECEPTION_SAME_STEP, { ta: T.PLANET_CORE[a], tb: T.PLANET_CORE[b] })]]
        : ([[ha, hb], [hb, ha]] as const).map(([h, other]): Step => [fill(T.STEP_RECEPTION, { h: nth(h) }), fill(T.RECEPTION_STEP, { area: T.HOUSE_AREA[other] })]),
      why: [position(a), position(b), ruler(pa.sign, b), ruler(pb.sign, a)], rule: T.RULE_RECEPTION,
      symbol: 'reception', pillar: fill(P.P_RECEPTION, { a: mid(a), b: mid(b) }), parts: [mid(a), mid(b)],
    });
  }

  function tightFinding(): Finding[] {
    const found = tightestPair(view);
    if (!found) return [];
    const { a, b, aspect, orb } = found;
    const label = say.t.lines.ASPECT[aspect as keyof typeof say.t.lines.ASPECT];
    return [draft({
      kind: 'tight', weight: orb <= 0.5 ? 4.5 : 4, planets: [a, b], image: T.PATTERN_IMAGE.tight, picture: 'tight',
      title: fill(T.TIGHT_TITLE, { a: short(a), aspect: label, b: short(b), orb: say.tenths(orb) }),
      paragraphs: [[T.TIGHT_LEAD, pairText(found, say), signsSentence(view, [a, b], say), T.TIGHT_MORE].filter(Boolean).join(' ')],
      why: [why.aspect(found), position(a), position(b)], rule: fill(T.RULE_TIGHT, { orb: TIGHT_ORB }),
      symbol: 'tight', pillar: fill(P.P_TIGHT, { label, a: mid(a), b: mid(b) }),
      links: [{ text: T.ASPECTS_QUOTED, section: 'aspects', item: aspectKey(found) }],
    })];
  }

  const { elements, modalities } = balanceOf(view);
  const names3 = (e: Element) => ({ e: T.ELEMENT[e], gen: T.ELEMENT_GEN[e], E: cap(T.ELEMENT[e]) });
  function elementFinding(): Finding[] {
    const by = (test: (n: number) => boolean) => ELEMENTS.filter((e) => test(elements[e].length));
    const strong = by((n) => n >= 5).sort((x, y) => elements[y].length - elements[x].length);
    const main = strong.at(-1);
    const [missing, singles, moderate] = [by((n) => n === 0), by((n) => n === 1), by((n) => n >= 2 && n <= 4)];
    if (!main && !missing.length && !singles.length) return [];
    const feed = (e: Element) => fill(T.ELEMENT_FEED_STEP, { feed: T.ELEMENT_FEED[e] });
    const alone = singles.map((e) => ({ e, planet: elements[e][0]! }));
    const [absent, single] = [missing[0], alone[0]];
    const paragraphs = [
      ...strong.map((e) => fill(T.ELEMENT_LEAD, {
        N: say.countWord(elements[e].length), ...names3(e), names: names(elements[e].map(mid)), meaning: T.ELEMENT_DOMINANT[e][0]!,
      })),
      ...missing.map((e) => fill(T.ELEMENT_NONE, { text: T.ELEMENT_MISSING[e] })),
      ...alone.map(({ e, planet }) => {
        const { sign, house } = points[planet];
        return fill(T.ELEMENT_SINGLE, {
          ...names3(e), planet: mid(planet), loc: loc[sign], house: house ? fill(T.ELEMENT_SINGLE_HOUSE, { h: nth(house) }) : '',
          trine: T.ELEMENT_TRINE[e], scene: house ? fill(T.ELEMENT_SINGLE_SCENE, { scene: T.HOUSE_SCENE[house] }) : '',
        });
      }),
      ...moderate.map((e) => [
        fill(T.ELEMENT_MODERATE_LEAD, {
          ...names3(e), n: say.moderate(elements[e].length), s: 's', names: say.planetsBySign(elements[e].map((p) => [mid(p), loc[points[p].sign]])),
        }), T.ELEMENT_MODERATE[e], ...(moderate.length === 1 ? [T.ELEMENT_MODERATE_TAIL] : []),
      ].join(' ')),
    ];
    paragraphs.push(`${paragraphs.pop()} ${T.BALANCE_NOTE}`);
    return [draft({
      kind: 'elements', weight: main || absent ? 4 : 3, planets: alone.map(({ planet }) => planet),
      image: main ? T.ELEMENT_DOMINANT[main][1] : absent ? T.ELEMENT_MISSING_IMAGE[absent] : T.SINGLETON_IMAGE,
      picture: main ? `element:${main}` : absent ? `no-element:${absent}` : 'singleton',
      title: fill(T.ELEMENTS_TITLE, {
        parts: [
          ...strong.map((e) => fill(T.ELEMENT_T_DOMINANT, names3(e))), ...missing.map((e) => fill(T.ELEMENT_T_NONE, names3(e))),
          ...(alone.length > 1 ? [fill(T.ELEMENT_T_SINGLES, { es: and(singles.map((e) => T.ELEMENT[e])) })]
            : alone.map(({ e, planet }) => fill(T.ELEMENT_T_ONE, { ...names3(e), planet: mid(planet) }))),
          ...(moderate.length ? [fill(T.ELEMENT_T_MODERATE, { es: joinLast(moderate.map((e) => T.ELEMENT[e]), T.MODERATE_LAST) })] : []),
        ].join('; '),
      }),
      paragraphs,
      steps: [
        ...strong.map((e): Step => [fill(T.STEP_ELEMENT_DOM, names3(e)), T.ELEMENT_DOM_STEP[e]]),
        ...missing.map((e): Step => [fill(T.STEP_ELEMENT_NONE, names3(e)), feed(e)]),
        ...alone.map(({ e, planet }): Step => [fill(T.STEP_ELEMENT_ONE, { ...names3(e), planet: mid(planet) }), feed(e)]),
      ],
      why: ELEMENTS.map((e) => why.signs(view, cap(T.ELEMENT[e]), elements[e])), rule: T.RULE_ELEMENTS,
      symbol: main ? `element:${main}` : absent ? 'no-element' : 'singleton', words: main && P.ELEMENT_KEYWORDS[main],
      pillar: main ? fill(P.P_ELEMENT, { element: T.ELEMENT[main], gen: T.ELEMENT_GEN[main] })
        : absent ? fill(P.P_ELEMENT_MISSING, { element: T.ELEMENT[absent], gen: T.ELEMENT_GEN[absent] })
        : fill(P.P_SINGLETON, { name: mid(single!.planet), element: T.ELEMENT[single!.e], gen: T.ELEMENT_GEN[single!.e] }),
      links: [{ text: T.BALANCE_QUOTED, section: 'balance' }],
    })];
  }

  function modalityFinding(): Finding[] {
    const [top, next] = MODALITIES.toSorted((x, y) => modalities[y].length - modalities[x].length) as [typeof MODALITIES[number], typeof MODALITIES[number]];
    const members = modalities[top];
    if (members.length < 5 || members.length === modalities[next].length) return [];
    const [meaning, image] = T.MODALITY_DEEP[top] as [string, string];
    const adj = { adj: T.MODALITY[top], adjs: T.MODALITY_ADJ[top], Adj: cap(T.MODALITY[top]) };
    return [draft({
      kind: 'modality', weight: 2, image, picture: `modality:${top}`, title: fill(T.MODALITY_TITLE, { ...adj, n: members.length }), words: P.MODALITY_KEYWORDS[top],
      paragraphs: [fill(T.MODALITY_LEAD, { ...adj, N: say.countWord(members.length), names: names(members.map(mid)), meaning })],
      steps: [[fill(T.STEP_MODALITY, adj), T.MODALITY_PRACTICE[top]]],
      why: MODALITIES.map((m) => why.signs(view, fill(T.WHY_MODALITY, { M: cap(T.MODALITY[m]) }), modalities[m])), rule: T.RULE_MODALITY,
    })];
  }

  const hemisphereFindings = (Object.keys(HEMISPHERES) as (keyof typeof HEMISPHERES)[]).flatMap((half) => {
    const members = inHemisphere(view, half);
    if (members.length < HEMISPHERE_MAJORITY) return [];
    const [title, text] = T.HEMISPHERE_TEXT[half] as [string, string];
    return [draft({
      key: `hemisphere-${half}`, kind: 'hemisphere', weight: 3.5, image: T.HEMISPHERE_IMAGE[half], picture: `hemisphere:${half}`, title: fill(T.HEMISPHERE_TITLE, { title, n: members.length }),
      paragraphs: [fill(T.HEMISPHERE_LEAD, { N: say.countWord(members.length), where: T.HEMISPHERE_WHERE[half], names: names(members.map(mid)), text })],
      steps: [[title, T.HEMISPHERE_PRACTICE[half]]], why: [why.houses(view, title, members)],
      rule: fill(T.RULE_HEMISPHERE, { n: HEMISPHERE_MAJORITY, where: T.HEMISPHERE_RULE[half] }),
      symbol: `hemisphere:${half}`, pillar: title.charAt(0).toLowerCase() + title.slice(1),
    })];
  });

  function phaseFinding(): Finding {
    const { angle, index } = moonPhase(view);
    const { sun, moon } = points;
    const [title, text] = T.LUNAR_PHASES[index] as [string, string];
    const lead = fill(T.PHASE_LEAD, { angle: angle.toFixed(0), phase: T.PHASE_NAMES[index]!, text });
    const where = ({ sign, house }: typeof sun) => loc[sign] + (house ? fill(T.PHASE_HOUSE, { h: nth(house) }) : '');
    return draft({
      kind: 'phase', weight: index % 4 ? 3 : 3.5, planets: ['sun', 'moon'], image: T.LUNAR_IMAGES[index]!, picture: `phase:${index}`, title,
      paragraphs: sun.sign === moon.sign ? [lead, fill(T.PHASE_SAME_SIGN, { loc: loc[sun.sign] })]
        : [`${lead} ${fill(T.PHASE_DATA, { sun: where(sun), moon: where(moon) })}`],
      steps: [[T.STEP_PHASE, T.LUNAR_PRACTICE[index]!]], why: [position('sun'), position('moon'), fill(T.WHY_PHASE, { deg: `${say.tenths(angle)}°` })],
      rule: fill(T.RULE_PHASE, { a: index * 45, b: index * 45 + 45 }),
    });
  }

  const islands = unaspected(view).map((planet) => {
    const { sign, house } = points[planet];
    return draft({
      kind: 'unaspected', weight: 4, planets: [planet], image: T.UNASPECTED_IMAGE, picture: 'unaspected', title: fill(T.UNASPECTED_TITLE, { name: mid(planet) }),
      paragraphs: [
        fill(T.UNASPECTED_LEAD[planet], { name: start(planet), core: T.PLANET_CORE[planet], text: T.UNASPECTED_TEXT[planet] }),
        ...(house ? [fill(T.UNASPECTED_WHERE, { loc: loc[sign], house: say.inHouse(house), scene: T.HOUSE_SCENE[house] })] : []),
      ],
      steps: [[cap(fill(T.STEP_UNASPECTED, { name: mid(planet) })), T.UNASPECTED_PRACTICE[planet]]], why: [position(planet)], rule: T.RULE_UNASPECTED,
      symbol: 'unaspected', pillar: fill(P.P_UNASPECTED, { name: mid(planet) }),
    });
  });

  function retroFinding(): Finding[] {
    const planets = retroPersonal(view);
    if (!planets.length) return [];
    const listed = names(planets.map(mid));
    return [draft({
      kind: 'retro', weight: 1, image: T.RETRO_IMAGE, picture: 'retro', title: fill(T.RETRO_TITLE, { names: listed }),
      paragraphs: [fill(T.RETRO_LEAD, { names: listed, ...say.retroVerbs(planets.length) }), planets.map((p) => T.RETRO_PLANET[p]).join(' ')],
      steps: [[T.STEP_RETRO, T.RETRO_PRACTICE]], why: planets.map(position), rule: T.RULE_RETRO,
    })];
  }

  const main = dominantFinding();
  return [
    ...stelliumFindings(), ...TEN.filter((p) => p !== main.planets[0]).flatMap(angleFinding), main, ...rulerFinding(), ...shapeFinding(),
    ...figureFindings(), ...receptions(view).map(receptionFinding), ...tightFinding(), ...elementFinding(), ...modalityFinding(),
    ...hemisphereFindings, phaseFinding(), ...islands, ...retroFinding(),
  ].sort((a, b) => b.weight - a.weight);
}

export const baseSection = (found: Finding[], { t: { base } }: Voice): ReadingSection =>
  ({ key: 'base', title: base.TITLE, intro: base.INTRO, items: found, showFirst: 5 });
