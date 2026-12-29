/** Сумісність: аспекти між двома картами, планети в домах одне одного й бал Чіро Дішеполо. */
import type { AspectKey, House } from '../../lib/texts.ts';
import { angleDiff } from '../../lib/zodiac.ts';
import { houseCusps, position } from '../ephemeris.ts';
import { type Aspect, type Orbs, aspectsBetween } from '../natal/aspects.ts';
import { type Chart, zodiac } from '../natal/chart.ts';
import type { UnknownTime } from '../natal/unknown-time.ts';
import { aspectKey } from '../reading/aspects.ts';
import { type NatalView, type Nature, houseAt, isOuter, modalityOf, natalView, natureOf } from '../reading/facts.ts';
import { viewsWithoutTime } from '../reading/no-time.ts';

const PERSONAL = ['sun', 'moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn', 'ascendant'] as const;
const OUTER = ['uranus', 'neptune', 'pluto'] as const;
export const GUESTS = ['sun', 'moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn'] as const;
export type SynastryPoint = (typeof PERSONAL)[number] | (typeof OUTER)[number];
export type Guest = (typeof GUESTS)[number];
/** Точки, найважливіші для близьких стосунків. */
const CLOSE: readonly string[] = ['sun', 'moon', 'venus', 'mars', 'ascendant'];
const OUTER_ORB = 3;
const MAX_ASPECTS = 20;

/** Народження однієї людини: карта або проміжок часу, коли точний час невідомий. */
export type Birth = Chart | UnknownTime;
export const hasTime = (birth: Birth): birth is Chart => 'houseSystem' in birth;
/** Карта людини; без часу народження — ще й карти на початок і кінець проміжку. */
export interface Side { birth: Birth; timed: boolean; view: NatalView; views: NatalView[] }
export function sideOf(birth: Birth): Side {
  const views = hasTime(birth) ? [natalView(birth)] : viewsWithoutTime(birth);
  return { birth, timed: hasTime(birth), view: views[hasTime(birth) ? 0 : 1]!, views };
}

export type SynastryAspect = Aspect & { a: SynastryPoint; b: SynastryPoint; nature: Nature };
/** Повільні планети — лише до особистих точок і з меншим орбом: між собою вони спільні для ровесників. */
function aspectsOf(a: NatalView, b: NatalView): SynastryAspect[] {
  const keys = [...PERSONAL, ...OUTER];
  return aspectsBetween(a, b, { firstKeys: keys, secondKeys: keys, firstFixed: true, secondFixed: true })
    .map((x) => ({ ...x, nature: natureOf(x.aspect) }) as SynastryAspect)
    .filter((x) => (isOuter(x.a) || isOuter(x.b) ? isOuter(x.a) !== isOuter(x.b) && x.orb <= OUTER_ORB : true));
}
const tier = ({ a, b }: SynastryAspect) => (isOuter(a) || isOuter(b) ? 2 : CLOSE.includes(a) && CLOSE.includes(b) ? 0 : 1);

/** Спершу найважливіші для стосунків, у кожній групі — від найточніших. Без часу народження — лише ті, що є будь-якої години. */
export function synastryAspects(mine: Side, theirs: Side): SynastryAspect[] {
  const always = mine.views.flatMap((a) => theirs.views.map((b) => new Set(aspectsOf(a, b).map(aspectKey))));
  return aspectsOf(mine.view, theirs.view)
    .filter((x) => (mine.timed || x.a !== 'moon') && (theirs.timed || x.b !== 'moon') && always.every((keys) => keys.has(aspectKey(x))))
    .sort((x, y) => tier(x) - tier(y) || x.orb - y.orb).slice(0, MAX_ASPECTS);
}

/** Планети гостя в домах господаря карти. */
export function planetsInHouses(owner: Side, guest: Side): { house: House; planets: Guest[] }[] {
  if (!owner.timed) return [];
  const placed = GUESTS.filter((planet) => guest.timed || planet !== 'moon').flatMap((planet) => {
    const houses = new Set(guest.views.map(({ points }) => houseAt(owner.view, points[planet].longitude)!));
    return houses.size === 1 ? [{ planet, house: [...houses][0]! }] : [];
  });
  return [...Map.groupBy(placed, ({ house }) => house)].map(([house, items]) => ({ house, planets: items.map(({ planet }) => planet) })).sort((x, y) => x.house - y.house);
}

/** Орби й бали методу Чіро Дішеполо. */
const SCORE_ORBS: Orbs = [['conjunction', 0, 8], ['sextile', 60, 4], ['square', 90, 5], ['trine', 120, 7], ['opposition', 180, 8]];
const PRECISE = 2;
const DESTINY = 5;
const MINOR = 4;
const major = (orb: number) => (orb <= PRECISE ? 11 : 8);
export type ScoreRule = 'destiny_sign' | 'sun_sun_major' | 'sun_sun_minor' | 'sun_moon_conjunction' | 'sun_moon_other' | 'sun_ascendant' | 'moon_ascendant' | 'venus_mars';
export interface ScoreLine { rule: ScoreRule; points: number; aspect?: AspectKey; orb?: number }

const SCORED = ['sun', 'moon', 'venus', 'mars', 'ascendant'] as const;
type Scored = Record<(typeof SCORED)[number], number>;
type Judge = (aspect: AspectKey, orb: number) => [ScoreRule, number];
const simple = (rule: ScoreRule): Judge => () => [rule, MINOR];
const sunMoon: Judge = (aspect, orb) => (aspect === 'conjunction' ? ['sun_moon_conjunction', major(orb)] : ['sun_moon_other', MINOR]);
const JUDGES: Partial<Record<string, Judge>> = {
  'sun:sun': (aspect, orb) => (natureOf(aspect) === 'soft' ? ['sun_sun_minor', MINOR] : ['sun_sun_major', major(orb)]),
  'sun:moon': sunMoon, 'moon:sun': sunMoon, 'sun:ascendant': simple('sun_ascendant'), 'ascendant:sun': simple('sun_ascendant'),
  'moon:ascendant': simple('moon_ascendant'), 'ascendant:moon': simple('moon_ascendant'), 'venus:mars': simple('venus_mars'), 'mars:venus': simple('venus_mars'),
};
const PAIRS = SCORED.flatMap((a) => SCORED.flatMap((b) => { const judge = JUDGES[`${a}:${b}`]; return judge ? [{ a, b, judge }] : []; }));

function scoreLines(a: Scored, b: Scored): ScoreLine[] {
  const [mine, theirs] = [a, b].map(({ sun }) => modalityOf(zodiac(sun).sign));
  return [...(mine === theirs ? [{ rule: 'destiny_sign' as const, points: DESTINY }] : []), ...PAIRS.flatMap((pair) => {
    const distance = Math.abs(angleDiff(a[pair.a], b[pair.b]));
    const found = SCORE_ORBS.find(([, angle, limit]) => Math.abs(distance - angle) <= limit);
    if (!found) return [];
    const orb = Math.abs(distance - found[1]);
    const [rule, points] = pair.judge(found[0], orb);
    return [{ rule, points, aspect: found[0], orb }];
  })];
}

const scored = ({ points }: Chart): Scored => Object.fromEntries(SCORED.map((key) => [key, points[key].longitude])) as Scored;
/** Проміжок без часу народження проходимо кроком у десять хвилин: Асцендент за добу обходить усе коло. */
const STEP = 10 * 60_000;
function moments(birth: Birth): Scored[] {
  if (hasTime(birth)) return [scored(birth)];
  const [first, middle, last] = birth.charts;
  const out = [middle, last].map(scored);
  for (let utc = first.utc; utc < last.utc; utc += STEP) {
    const at = (key: 'sun' | 'moon' | 'venus' | 'mars') => position(key, utc).longitude;
    out.push({ sun: at('sun'), moon: at('moon'), venus: at('venus'), mars: at('mars'), ascendant: houseCusps(utc, first.lat, first.lng, first.houseSystem).ascendant.longitude });
  }
  return out;
}

const total = (lines: ScoreLine[]) => lines.reduce((sum, { points }) => sum + points, 0);
export interface Score { value: number; lines: ScoreLine[]; low: number; high: number }
/** Без часу народження бал — для середини проміжку, а low і high — межі за всіма можливими годинами. */
export function scoreOf(mine: Birth, theirs: Birth): Score {
  const chart = (birth: Birth) => scored(hasTime(birth) ? birth : birth.charts[1]);
  const lines = scoreLines(chart(mine), chart(theirs));
  const others = moments(theirs);
  const all = moments(mine).flatMap((a) => others.map((b) => total(scoreLines(a, b))));
  return { value: total(lines), lines, low: all.reduce((x, y) => Math.min(x, y)), high: all.reduce((x, y) => Math.max(x, y)) };
}
