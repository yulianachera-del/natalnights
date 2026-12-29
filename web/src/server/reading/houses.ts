/** «Доми вашої карти»: сфера, знак на куспіді, планети всередині й куди веде управитель. */
import { HOUSES, type House, SIGNS, type Sign, cap, fill } from '../../lib/texts.ts';
import { norm360 } from '../../lib/zodiac.ts';
import { TEN } from '../natal/chart.ts';
import { type NatalView, elementOf, nextHouse, signRulers } from './facts.ts';
import { joinLast, lowerFirst, unique } from './map.ts';
import type { Voice } from './say.ts';
import type { HouseItem, ReadingSection, Step } from './types.ts';

const ANGULAR: House[] = [1, 4, 7, 10];
const STRONG = 3;

const inside = ({ points }: NatalView, house: House) => TEN.filter((p) => points[p].house === house);
/** Знаки, що цілком лежать усередині дому й не потрапляють на жоден куспід. */
function interceptedSigns({ cusps }: NatalView, house: House): Sign[] {
  const [from, to] = [cusps![house - 1]!.longitude, cusps![nextHouse(house) - 1]!.longitude];
  const offset = (sign: Sign) => norm360(SIGNS.indexOf(sign) * 30 - from);
  return SIGNS.filter((sign) => offset(sign) > 0 && offset(sign) + 30 < norm360(to - from)).sort((x, y) => offset(x) - offset(y));
}

function houseItem(view: NatalView, house: House, say: Voice): HouseItem {
  const { t: { houses: T, base }, nom, loc, nth, mid, start, why } = say;
  const { points } = view;
  const { sign } = view.cusps![house - 1]!;
  const [life, practice] = T.HOUSE_LIFE[house]![elementOf(sign)] as [string, string];
  const about = T.HOUSE_ABOUT[house];
  const planets = inside(view, house);
  const intercepted = interceptedSigns(view, house);
  const [modern, old] = signRulers(sign);

  function interceptedText(): string {
    const found = intercepted.map((s) => {
      const [ruler] = signRulers(s);
      const at = points[ruler];
      return { sign: nom[s], style: base.SIGN_STYLE[s], planet: mid(ruler), sign_loc: loc[at.sign], nth: nth(at.house!) };
    });
    if (found.length !== 2) return found.map((x) => fill(T.INTERCEPTED_LINE, x)).join(' ');
    return fill(T.INTERCEPTED_TWO, Object.fromEntries(found.flatMap((x, i) => Object.entries(x).map(([k, v]) => [`${k}${i + 1}`, v]))));
  }
  function planetsText(): string {
    const [first, second, ...rest] = planets;
    if (!first) {
      const emptyBefore = HOUSES.filter((h) => h < house && !inside(view, h).length).length;
      return T.EMPTY[emptyBefore % T.EMPTY.length]!;
    }
    const where = loc[points[first].sign];
    if (!second) return fill(T.PLANETS_ONE, { Planet: start(first), loc: where, gift: base.PLANET_GIFT[first] });
    const same = new Set(planets.map((p) => points[p].sign)).size === 1;
    const adds = planets.map((p, i) => fill(i ? T.ADDS_NEXT : T.ADDS_FIRST, {
      Planet: start(p), planet: mid(p), loc: same ? '' : ` ${loc[points[p].sign]}`, gift: base.PLANET_GIFT[p],
    }));
    const lead = !rest.length ? fill(same ? T.PLANETS_TWO_SAME : T.PLANETS_TWO, { loc: where })
      : fill(T.PLANETS_MANY, { Count: T.COUNT[planets.length] ?? String(planets.length) })
        + (same ? ` ${fill(T.PLANETS_MANY_SAME, { loc: where })}` : '');
    return `${lead} ${joinLast(adds, T.ADDS_LAST)}.`;
  }
  const leadsTo = (to: House) => T.RULER_IN_HOUSE[house][to];
  function rulerText(): string {
    const at = points[modern];
    const main = fill(at.house === house ? T.RULER_SAME : T.RULER, { planet: mid(modern), sign_loc: loc[at.sign], nth: nth(at.house!), text: leadsTo(at.house!) });
    if (old === modern) return main;
    const second = points[old];
    return `${main} ${fill(second.house === at.house ? T.RULER_TRAD_SAME : T.RULER_TRAD, {
      planet: mid(old), sign_loc: loc[second.sign], nth: nth(second.house!), text: leadsTo(second.house!),
    })}`;
  }

  const to = points[modern].house!;
  const steps: Step[] = [
    [fill(T.STEP_CUSP, { sign: nom[sign] }), practice],
    ...planets.map((p): Step => [fill(T.STEP_PLANET, { Planet: start(p), nth: nth(house) }), say.houseStep(p, house)]),
    ...(to === house ? [] : [[fill(T.STEP_RULER, { nth: nth(to) }), T.RULER_STEP[to]] satisfies Step]),
  ];
  const score = planets.reduce((sum, p) => sum + (p === 'sun' || p === 'moon' ? 2 : 1), ANGULAR.includes(house) ? 1 : 0);
  return {
    house, sign, planets, rulers: unique([modern, old]), strong: score >= STRONG,
    ...say.item({
      key: `house-${house}`, title: fill(T.ITEM_TITLE, { nth: nth(house), sign: nom[sign] }),
      paragraphs: [
        `${about} ${fill(T.CUSP_LINE, { sign: nom[sign], entry: T.HOUSE_ENTRY[house], style: base.SIGN_STYLE[sign] })}`,
        `${about.split('. ')[0]!.replace(/\.$/, '')}.`,
        fill(life.includes(':') ? T.CUSP_DOT : T.CUSP, { sign: nom[sign], life: life.includes(':') ? life : lowerFirst(life) })
          + (intercepted.length ? ` ${interceptedText()}` : ''),
        planetsText(), rulerText(),
      ],
      modes: ['full', 'short', '', '', ''],
      steps: steps.map(([label, text]) => [label, say.tip(text)]),
      why: [
        why.cusp(view, house), why.cusp(view, nextHouse(house)), ...intercepted.map((s) => fill(T.WHY_INTERCEPTED, { sign: nom[s] })),
        ...(planets.length ? planets.map((p) => why.point(view, p)) : [T.WHY_EMPTY]), why.ruler(sign, modern), why.point(view, modern),
        old !== modern && why.ruler(sign, old, true), old !== modern && why.point(view, old),
      ],
      rule: T.RULE,
    }),
  };
}

export function housesSection(view: NatalView, say: Voice): ReadingSection<HouseItem> {
  const { houses: T } = say.t;
  const items = HOUSES.map((house) => houseItem(view, house, say));
  const label = items.filter(({ strong }) => strong).length === 1 ? T.STRONG_ONE : T.STRONG_MANY;
  return { key: 'houses', title: T.TITLE, intro: `${T.INTRO} ${T.LEVELS}`, items: items.map((x) => (x.strong ? { ...x, title: `${x.title} (${label})` } : x)) };
}
