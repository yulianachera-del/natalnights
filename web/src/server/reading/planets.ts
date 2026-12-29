/** «Планети в знаках і домах»: від Меркурія до Ліліт (Сонце й Місяць описано окремо). */
import { type House, cap, fill } from '../../lib/texts.ts';
import type { ChartKey, Planet } from '../natal/chart.ts';
import { major } from './aspects.ts';
import { type Body, type NatalView, dignityOf, isOuter, isPlanet, natureOf, ruledHouses, tightestFor } from './facts.ts';
import type { Voice } from './say.ts';
import type { ReadingItem, ReadingSection } from './types.ts';

const ORDER = ['mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto', 'mean_node', 'chiron', 'mean_lilith'] as const;
type Described = (typeof ORDER)[number];
type ByHouse = Record<House, string>;

export function planetItem(view: NatalView, key: Described, say: Voice): ReadingItem {
  const { t: { planets: T, base, lines }, loc, nth, mid, why } = say;
  const { sign, house, retrograde } = view.points[key];
  const name = T.NAME[key];
  const inSign = (T.PLANET_IN as Partial<Record<Body, Record<string, string>>>)[key];
  const inHouse = (T.HOUSE_IN as Partial<Record<Body, ByHouse>>)[key];
  const dignity = dignityOf(key, sign);
  const tight = tightestFor(view, key);
  const ruled = isPlanet(key) ? ruledHouses(view, key) : [];

  function tightLine() {
    if (!tight) return '';
    const other = tight.a === key ? tight.b : tight.a;
    return fill(T.TIGHT_LINE, {
      Whose: T.WHOSE[key], a: (T.ARTICLE as Partial<Record<string, string>>)[tight.aspect] ?? 'a', label: major(lines.ASPECT, tight),
      other: mid(other), orb: say.tenths(tight.orb), tail: T.TIGHT_TAIL[natureOf(tight.aspect)],
    });
  }
  function rulesLine() {
    const [one, ...more] = ruled.map((r) => ({ nth: nth(r.house), topic: base.HOUSE_TOPIC[r.house] + (r.old ? `, ${T.RULES_TRADITION}` : '') }));
    if (!one) return '';
    return more.length ? fill(T.RULES_MANY, { planet: name, houses: say.and([one, ...more].map((r) => fill(T.RULES_HOUSE, r))) }) : fill(T.RULES_ONE, { planet: name, ...one });
  }
  const practice = (step: string) => fill(T.PRACTICE, { step });
  const life = isPlanet(key) ? [rulesLine(), house && practice(base.HOUSE_STEP[key as Planet][house]!)]
    : house ? [`${cap(fill(T.POINT_LIFE[key], { scene: base.HOUSE_SCENE[house] }))}.`, practice(T.POINT_STEP[key])] : [];

  return say.item({
    key: `point-${key}`, title: fill(house ? T.ITEM_TITLE_HOUSE : T.ITEM_TITLE, { name, loc: loc[sign], nth: house ? nth(house) : '' }),
    paragraphs: [[
      ...(inSign ? [inSign[sign]] : [T.ABOUT[key as keyof typeof T.ABOUT], fill(T.SIGN_LINE, { Loc: cap(loc[sign]), style: base.SIGN_STYLE[sign] }), isOuter(key) && (view.cusps ? T : say.t.notime).GENERATIONAL_NOTE]),
      house && (inHouse ? fill(T.HOUSE_LINE, { nth: nth(house), text: inHouse[house] })
        : fill(T.HOUSE_AREA_LINE, { nth: nth(house), area: base.HOUSE_AREA[house], this: T.THIS[inSign ? 0 : 1]! })),
      dignity && base.DIGNITY_TEXT[dignity], retrograde && isPlanet(key) && T.RETRO_NOTE, tightLine(), ...life,
    ].filter(Boolean).join(' ')],
    why: [
      why.point(view, key), dignity && fill(T.WHY_DIGNITY, { d: T.DIGNITY_NAME[dignity] }), tight && why.aspect(tight),
      ...ruled.flatMap((r) => [why.cusp(view, r.house), why.ruler(r.sign, key as ChartKey, r.old)]),
    ].map((line) => line ?? false),
    rule: T.RULE,
  });
}

export const planetsSection = (view: NatalView, say: Voice): ReadingSection =>
  ({ key: 'planets', title: say.t.planets.TITLE, intro: say.t.planets.INTRO, items: ORDER.map((key) => planetItem(view, key, say)) });
