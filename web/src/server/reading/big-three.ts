/** «Головне»: Сонце, Місяць і Асцендент — образ, дім, найтісніший аспект, доми, якими управляють. */
import { type House, cap, fill } from '../../lib/texts.ts';
import type { ChartKey } from '../natal/chart.ts';
import { byPair, major } from './aspects.ts';
import { type NatalView, houseOfPoint, natureOf, ruledHouses, tightestFor } from './facts.ts';
import { joinLast } from './map.ts';
import type { Voice } from './say.ts';
import type { ReadingItem, ReadingSection, Step } from './types.ts';

export type Main = 'sun' | 'moon' | 'ascendant';
export const mainArt = (key: Main, { t: { big3: T } }: Voice) => (key === 'sun' ? T.SUN_ART : key === 'moon' ? T.MOON_ART : T.ASC_ART);

/** Прибирає вступ «Сонце й Марс у квадраті: …», бо аспект уже названо попереднім абзацом. */
function dropRepeat(text: string, name: string, { dropRepeat: { stop, max } }: Voice): string {
  const at = text.indexOf(': ');
  const head = text.slice(0, at);
  return at > 0 && at < max && !head.includes('.') && head.includes(name) && !head.includes(stop) ? cap(text.slice(at + 2)) : text;
}

function aspectPart(view: NatalView, me: Main, say: Voice) {
  const found = tightestFor(view, me);
  if (!found) return null;
  const { t: { big3: T, lines }, loc, nth, mid, start, tenths } = say;
  const other = found.a === me ? found.b : found.a;
  const nature = natureOf(found.aspect);
  const mine = view.points[me]!;
  const { sign } = view.points[other]!;
  const house = houseOfPoint(view, other);
  const isAngle = other === 'ascendant' || other === 'medium_coeli';
  const where: string[] = [];
  if (house) {
    const values = { other: mid(other), Other: start(other), loc: loc[sign], h: nth(house) };
    const means = fill(T.HOUSE_MEANS, { h: nth(house), topic: T.HOUSE_TOPIC[house] });
    if (isAngle) where.push(fill(T.WHERE_ANGLE, values), T.SIGN_ESSENCE[sign]);
    else if (sign === mine.sign && me !== 'ascendant' && house === mine.house) where.push(fill(T.WHERE_SAME, values));
    else if (sign === mine.sign) where.push(fill(T.WHERE_SAME_SIGN, values), means);
    else where.push(fill(T.WHERE, values), T.SIGN_ESSENCE[sign], means);
    if (other === 'chiron') where.push(T.CHIRON_LEAD + T.CHIRON_QUESTION[sign]);
  }
  const bridge = fill(T.BRIDGE[nature], { ...T.SELF_FORMS[me], other: mid(other), aspect: major(lines.ASPECT, found), orb: tenths(found.orb) });
  const about = (T.POINT_ABOUT as Partial<Record<ChartKey, string>>)[other];
  const [deep, step] = byPair<Record<string, string[]>>(T.PAIR_DEEP, me, other)![nature] as [string, string];
  return { found, other, sign, house, step, paragraphs: [[bridge, about, ...where].filter(Boolean).join(' '), dropRepeat(deep, say.short(other), say)] };
}

export function bigThreeItem(view: NatalView, me: Main, say: Voice): ReadingItem {
  const { t: { big3: T }, loc, nom, nth, mid, start, short, why } = say;
  const { sign, house: at } = view.points[me]!;
  const name = short(me);
  const [text, image] = mainArt(me, say)[sign] as [string, string];
  const light = me === 'sun' ? { art: T.SUN_HOUSE_ART, step: T.SUN_HOUSE_STEP, extra: T.SUN_HOUSE_EXTRA, sign: T.SUN_SIGN_STEP }
    : me === 'moon' ? { art: T.MOON_HOUSE_ART, step: T.MOON_HOUSE_STEP, extra: T.MOON_HOUSE_EXTRA, sign: T.MOON_SIGN_STEP } : null;
  const house = light && at;
  const ruled = light ? ruledHouses(view, me) : [];
  const part = aspectPart(view, me, say);

  const applied = new Set<House>();
  /** Той самий дім удруге описуємо іншими словами. */
  const apply = (h: House) => {
    const words = (applied.has(h) ? T.HOUSE_APPLY_ALT : T.HOUSE_APPLY)[h];
    applied.add(h);
    return words;
  };
  const steps: Step[] = [];
  if (house) steps.push([fill(T.STEP_IN_HOUSE, { name, h: nth(house) }), `${light.step[house]}. ${light.extra[house]}`]);
  steps.push([fill(T.STEP_IN_SIGN, { name, loc: loc[sign] }), (light ? light.sign : T.ASC_STEP)[sign]]);
  for (const { house: r } of ruled) {
    if (house && r !== house) {
      steps.push([fill(T.STEP_HOUSES, { h: nth(house), r: nth(r) }), fill(T.STEP_HOUSES_TEXT, { h: nth(house), gift: T.HOUSE_GIFT[house], apply: apply(r) })]);
    }
  }
  if (part) {
    const { other } = part;
    if (other === 'chiron') steps.push([`${start(other)} ${loc[part.sign]}`, T.CHIRON_SIGN_STEP[part.sign]]);
    const tool = (T.TOOL as Partial<Record<ChartKey, string>>)[other];
    if (tool) {
      for (const h of new Set([part.house, ...ruled.map((r) => r.house)])) {
        if (h) steps.push([fill(T.STEP_OTHER_HOUSE, { other: start(other), h: nth(h) }), fill(T.STEP_TOOL_TEXT, { tool, apply: apply(h) })]);
      }
    }
    steps.push([fill(T.STEP_PAIR, { name, other: mid(other) }), part.step]);
  }
  const topics = ruled.map((r) => fill(T.RULES_HOUSE, { h: nth(r.house), topic: T.HOUSE_TOPIC[r.house] }));
  const rules = ruled.length === 0 || me === 'ascendant' ? []
    : ruled.length > 1 ? [fill(T.RULES_ART_MANY, { name, houses: joinLast(topics, T.RULES_LAST), link: T.RULES_LINK_MANY[me] })]
    : [fill(T.RULES_ART, { name, h: nth(ruled[0]!.house), sign: nom[ruled[0]!.sign], topic: T.HOUSE_TOPIC[ruled[0]!.house], link: T.RULES_LINK[me] })];

  return say.item({
    key: `point-${me}`, title: `${name} ${loc[sign]}${house ? say.inHouse(house) : ''}`, image, picture: `${me}:${sign}`,
    paragraphs: [text, ...(house ? [light.art[house]] : []), ...part?.paragraphs ?? [], ...rules], steps,
    why: [
      why.point(view, me), ...(part ? [why.aspect(part.found), why.point(view, part.other)] : []),
      ...ruled.flatMap((r) => [why.cusp(view, r.house), why.ruler(r.sign, me)]),
    ],
    rule: T.RULE,
  });
}

export const mainPoints = ({ points }: NatalView): Main[] => (points.ascendant ? ['sun', 'moon', 'ascendant'] : ['sun', 'moon']);
export const bigThreeSection = (view: NatalView, say: Voice): ReadingSection => ({
  key: 'big-three', title: say.t.big3.TITLE, intro: say.t.big3.INTRO, items: mainPoints(view).map((key) => bigThreeItem(view, key, say)),
});
