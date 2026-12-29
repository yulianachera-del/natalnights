/** «Найточніші аспекти»: що значить пара, як вона діє в цих знаках і домах, порада. */
import { cap, fill } from '../../lib/texts.ts';
import type { Aspect } from '../natal/aspects.ts';
import type { ChartKey } from '../natal/chart.ts';
import { type NatalView, houseOfPoint, isMirror, isOuter, natureOf } from './facts.ts';
import { minorSection } from './minor.ts';
import type { Voice } from './say.ts';
import type { ReadingItem, ReadingSection } from './types.ts';

const MAX_ITEMS = 12;
/** Точки, з якими з'єднання потребує обережності, як квадрат чи опозиція. */
const CHALLENGING: ChartKey[] = ['mars', 'neptune', 'pluto', 'uranus', 'saturn', 'mean_lilith', 'chiron'];
/** З двох порад береться порада складнішої точки, а в легких аспектах — навпаки. */
const STEP_PRIORITY: ChartKey[] = ['chiron', 'mean_lilith', 'mean_node', 'pluto', 'neptune', 'uranus', 'saturn', 'jupiter', 'mars', 'venus', 'mercury',
  'moon', 'sun', 'ascendant', 'medium_coeli'];

export const aspectKey = ({ a, b, aspect }: Aspect) => `aspect-${a}-${aspect}-${b}`;
/** Тексти пар лежать під ключем «sun:moon»; порядок точок у парі не важливий. */
export const byPair = <T>(table: Record<string, T>, a: ChartKey, b: ChartKey): T | undefined => table[`${a}:${b}`] ?? table[`${b}:${a}`];
export const major = <T>(table: Record<string, T>, { aspect }: Aspect) => table[aspect]!;

export function pairText(x: Aspect, { t: { aspects: T } }: Voice): string {
  const own = byPair<Partial<Record<string, string>>>(T.PAIRS, x.a, x.b);
  const themes: Record<string, string> = T.THEMES;
  return own?.[natureOf(x.aspect)] ?? own?.all ?? fill(T.THEMES_LINE, { a: themes[x.a]!, b: themes[x.b]!, general: major(T.GENERAL, x) });
}

/** «Сонце в Овні діє сміливо, а Місяць у Раку…»; повільні планети пропускаємо: їхній знак спільний для покоління. */
export function signsSentence({ points }: NatalView, keys: ChartKey[], { t: { base, aspects }, loc, mid }: Voice): string {
  const acts: Partial<Record<ChartKey, string>> = base.ACT;
  const said = keys.flatMap((key) => (acts[key] && points[key] && !isOuter(key) ? [{ key, act: acts[key], sign: points[key].sign }] : []));
  const [one, two] = said;
  if (!one) return '';
  if (two && one.sign === two.sign) return fill(base.SAME_SIGN, { loc: loc[one.sign], style: base.SIGN_STYLE[one.sign] });
  return `${cap(said.map(({ key, act, sign }) => `${mid(key)} ${loc[sign]} ${act} ${base.SIGN_STYLE[sign]}`).join(aspects.SIGNS_JOIN))}.`;
}

export const aspectTitle = (x: Aspect, orb: string, { t: { aspects: T }, short }: Voice) =>
  fill(T.ITEM_TITLE, { p1: short(x.a), label: major(T.LABEL, x), p2: short(x.b), orb });

const tightest = ({ majors }: NatalView) =>
  majors.filter(({ a, b }) => !isMirror(a) && !isMirror(b) && !(a === 'ascendant' && b === 'medium_coeli')).sort((x, y) => x.orb - y.orb).slice(0, MAX_ITEMS);

export function aspectItems(view: NatalView, chosen: Aspect[], say: Voice): ReadingItem[] {
  const { t: { aspects: T, base }, nth, short, tenths, why } = say;
  const seen = new Map<string, number>();
  const toldSigns = new Set<ChartKey>();
  const usedSteps = new Set<string>();
  let exact = 0;

  function places(x: Aspect, variant: number): string {
    const [ha, hb] = [houseOfPoint(view, x.a), houseOfPoint(view, x.b)];
    const how = major(T.HOW, x);
    if (!ha || !hb) return how;
    const pick = (options: string[]) => options[variant % options.length]!;
    if (ha === hb) {
      const values = { s: base.HOUSE_SCENE[ha], nth: nth(ha) };
      return x.aspect === 'conjunction' ? fill(pick(T.CONJ_SAME_HOUSE), values) : `${how} ${fill(T.SAME_HOUSE, values)}`;
    }
    const label = (key: ChartKey, house: number) =>
      fill(key === 'ascendant' || key === 'medium_coeli' ? T.ANGLE_LABEL : T.POINT_LABEL, { n: short(key), nth: nth(house) });
    return say.smoothPlaces(fill(pick(major(T.PLACES, x)), { s1: base.HOUSE_SCENE[ha], p1: label(x.a, ha), s2: base.HOUSE_SCENE[hb], p2: label(x.b, hb) }));
  }
  function step({ a, b, aspect }: Aspect, variant: number): string {
    const hard = natureOf(aspect) === 'hard' || (aspect === 'conjunction' && (CHALLENGING.includes(a) || CHALLENGING.includes(b)));
    const table: Partial<Record<ChartKey, string>> = hard ? T.STEP_HARD : T.STEP_SOFT;
    const order = [a, b].sort((x, y) => (STEP_PRIORITY.indexOf(x) - STEP_PRIORITY.indexOf(y)) * (hard ? 1 : -1));
    const found = [...order.map((key) => table[key]), ...(hard ? T.STEP_SPARE_HARD : T.STEP_SPARE_SOFT)].find((text) => text && !usedSteps.has(text));
    if (!found) return '';
    usedSteps.add(found);
    const leads = hard ? T.STEP_LEAD_HARD : T.STEP_LEAD_SOFT;
    return `${leads[variant % leads.length]}${found}.`;
  }

  return chosen.map((x) => {
    const variant = seen.get(x.aspect) ?? 0;
    seen.set(x.aspect, variant + 1);
    const generation = isOuter(x.a) && isOuter(x.b);
    const fresh = [x.a, x.b].filter((key) => !toldSigns.has(key));
    fresh.forEach((key) => toldSigns.add(key));
    const orb = Number(x.orb.toFixed(1));
    return say.item({
      key: aspectKey(x), title: aspectTitle(x, tenths(x.orb), say),
      paragraphs: [[
        pairText(x, say), signsSentence(view, fresh, say), places(x, variant), generation && T.GENERATION_NOTE,
        orb <= 1 ? fill(T.ORB_EXACT[exact++ % T.ORB_EXACT.length]!, { orb: tenths(orb) }) : orb > 3 && fill(T.ORB_WIDE, { orb: tenths(orb) }),
        !generation && step(x, variant),
      ].filter(Boolean).join(' ')],
      why: [why.aspect(x), why.point(view, x.a), why.point(view, x.b)], rule: fill(T.RULE, { n: MAX_ITEMS }),
    });
  });
}

export function aspectsSection(view: NatalView, say: Voice): ReadingSection {
  const { aspects: T } = say.t;
  return { key: 'aspects', title: T.TITLE, intro: fill(T.INTRO, { n: MAX_ITEMS }), items: aspectItems(view, tightest(view), say), showFirst: 6, minor: minorSection(view, say) };
}
