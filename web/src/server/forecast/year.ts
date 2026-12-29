/** «Рік по місяцях»: усе, що відбувається від дня народження до наступного, і вага кожної події. */
import { DAY_MS, addDays } from '../../lib/dates.ts';
import type { HouseSystem } from '../../lib/person.ts';
import type { House } from '../../lib/texts.ts';
import { eclipsesFrom, position } from '../ephemeris.ts';
import type { ChartKey, Planet } from '../natal/chart.ts';
import { localDay } from '../natal/timezones.ts';
import { type CorePoint, type NatalView, type Nature, arc, houseAt, houseOfPoint, natureOf, signRulers } from '../reading/facts.ts';
import { type Turn, turns } from './month.ts';
import { type SolarAspect, type SolarPlace, type SolarYear, solarChart, solarReturns } from './solar.ts';
import { BACK, type Period, isActive, targets, transitPeriods } from './transits.ts';

/** Уривок місяця, коротший за це, приєднуємо до сусіднього. */
const MIN_PIECE = 7;
/** Дивимося й далі за кінець року, щоб знати, коли закінчаться транзити. */
const MARGIN_AFTER = 60;
/** Затемнення «поруч із точкою карти», якщо до неї не більше стільки градусів. */
const ECLIPSE_NEAR = 3;
/** Скільки днів між подіями, про які говоримо разом. */
const GROUP_DAYS = 7;
const GROUP_BONUS = 1;
const ECLIPSE_SCORE = 4;
/** Наближення з більшим орбом важить менше. */
const FAR_NEAR = 1.5;
const PLANET_WEIGHT: Partial<Record<ChartKey, number>> = { pluto: 6, neptune: 5, uranus: 5, saturn: 4, jupiter: 3, mars: 1 };
const PERSONAL: CorePoint[] = ['sun', 'moon', 'ascendant', 'medium_coeli'];
const TURNING = ['mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'] as const;
const FAST = ['mercury', 'venus', 'mars'];

/** Точний аспект або найбільше наближення; before — день попередньої такої хвилі. */
export interface Stage { kind: 'exact' | 'near'; day: string; period: Period; orb: number; before?: string }
export interface Border { kind: 'start' | 'end'; day: string; period: Period }
export interface YearEclipse { day: string; utc: number; kind: 'solar' | 'lunar'; type: ReturnType<typeof eclipsesFrom>[number]['type']; longitude: number; house: House | null; near?: CorePoint }
export interface YearTurn extends Turn<(typeof TURNING)[number]> { day: string; house: House | null }
/** Місяць: перший день і день після останнього. */
export type Month = [from: string, to: string];

const daysBetween = (a: string, b: string) => Math.round((Date.parse(b) - Date.parse(a)) / DAY_MS);
/** Напружений характер з'єднання з Марсом чи повільною планетою. */
export const heavyNature = (planet: ChartKey, nature: Nature): Nature =>
  nature === 'conj' && ['mars', 'saturn', 'uranus', 'neptune', 'pluto'].includes(planet) ? 'hard' : nature;

export function monthsOf(from: string, to: string): Month[] {
  const out: Month[] = [];
  for (let day = from; day < to;) {
    const [year, month] = day.split('-').map(Number) as [number, number];
    const next = new Date(Date.UTC(year, month, 1)).toISOString().slice(0, 10);
    out.push([day, next < to ? next : to]);
    day = next;
  }
  if (out.length > 1 && daysBetween(...out[0]!) < MIN_PIECE) out.splice(0, 2, [out[0]![0], out[1]![1]]);
  if (out.length > 1 && daysBetween(...out.at(-1)!) < MIN_PIECE) out.splice(-2, 2, [out.at(-2)![0], out.at(-1)![1]]);
  return out;
}

const sameWave = (a: Period, b: Period) => a.planet === b.planet && a.point === b.point && a.aspect === b.aspect;

function eventsOf(periods: Period[]): (Stage | Border)[] {
  const borders = periods.filter(({ planet }) => planet !== 'mars').flatMap((period): Border[] => [
    ...(period.start ? [{ kind: 'start' as const, day: period.start, period }] : []), ...(period.end ? [{ kind: 'end' as const, day: period.end, period }] : [])]);
  const stages: Stage[] = periods.flatMap((period) => period.passes.map(({ day, orb, exact }) => ({ kind: exact ? 'exact' as const : 'near' as const, day, period, orb })))
    .sort((a, b) => (a.day < b.day ? -1 : a.day > b.day ? 1 : 0));
  stages.forEach((stage, i) => {
    const before = stages.slice(0, i).findLast((x) => sameWave(x.period, stage.period));
    if (before) stage.before = before.day;
  });
  return [...borders, ...stages];
}

/** Рік від повернення Сонця, у який потрапляє date. Без часу народження соляра немає: лишаються транзити. */
export function yearData(view: NatalView, houseSystem: HouseSystem, date: string, place: SolarPlace, zone = 'UTC') {
  const solar: SolarYear | null = view.cusps ? solarChart(view, houseSystem, date, place) : null;
  const [first, next] = solar ? [solar.start, solar.end] : solarReturns(view.points.sun.longitude, date);
  const [from, to] = [localDay(place.zone, first), localDay(place.zone, next)];
  const inside = ({ day }: { day: string }) => from <= day && day < to;
  const midnight = Date.parse(`${from}T00:00:00Z`);
  const length = daysBetween(from, to);

  const periods = transitPeriods(view, addDays(from, -BACK), addDays(to, MARGIN_AFTER), zone)
    .filter(({ start, end }) => (end === null || end >= from) && (start === null || start < to));
  const near = (longitude: number) => targets(view).map((point) => ({ point, orb: arc(view.points[point]!.longitude, longitude) }))
    .filter(({ orb }) => orb <= ECLIPSE_NEAR).sort((a, b) => a.orb - b.orb)[0]?.point;
  const eclipses = eclipsesFrom(midnight - 2 * DAY_MS, midnight + (length + 2) * DAY_MS).map((e): YearEclipse => {
    const { longitude } = position(e.kind === 'solar' ? 'sun' : 'moon', e.utc);
    const point = near(longitude);
    return { ...e, day: localDay(zone, e.utc), longitude, house: houseAt(view, longitude), ...(point ? { near: point } : {}) };
  }).filter(inside).sort((a, b) => a.utc - b.utc);
  const samples = Array.from({ length: Math.ceil(length / 4) + 2 }, (_, i) => midnight + (i * 4 - 2) * DAY_MS);
  const stations = turns(TURNING, samples).map((t): YearTurn => ({ ...t, day: localDay(zone, t.utc), house: houseAt(view, t.longitude) })).filter(inside);
  /** Дім Сонця опівдні кожного дня. */
  const sun = view.cusps ? Array.from({ length }, (_, i) => ({ day: addDays(from, i), house: houseAt(view, position('sun', midnight + (i + 0.5) * DAY_MS).longitude)! })) : [];

  return {
    view, solar, from, to, periods, events: eventsOf(periods), eclipses, stations, sun, months: monthsOf(from, to),
    /** Найтісніший аспект соляра до кожної точки карти. */
    hits: new Map<CorePoint, SolarAspect>(solar?.aspects.toReversed().map((x) => [x.b, x])),
    ruler: solar && signRulers(solar.chart.points.ascendant.sign)[0],
    toneHouse: solar && houseAt(view, solar.chart.points.ascendant.longitude),
  };
}
export type YearData = ReturnType<typeof yearData>;

function score({ view, hits, ruler, toneHouse }: YearData, { kind, period, orb, before }: Stage): number {
  const { planet, point, start, end } = period;
  let sum = PLANET_WEIGHT[planet]! * (kind === 'exact' ? 1 : orb > FAR_NEAR ? 0.36 : 0.6);
  const chartRuler: Planet | null = view.points.ascendant ? signRulers(view.points.ascendant.sign)[0] : null;
  sum += PERSONAL.includes(point) ? 2 : point === chartRuler ? 1 : 0;
  if (ruler && (hits.has(point) || planet === ruler || houseOfPoint(view, point) === toneHouse)) sum += 2;
  if (planet === 'mars' && start && end && daysBetween(start, end) > 20) sum += 1;
  return before ? sum - 1 : sum;
}

/** Про що говоримо одним абзацом: одна подія, дві планети до однієї точки, одна планета до двох точок, кілька наближень. */
export type Group = { kind: 'eclipse'; eclipse: YearEclipse } | { kind: 'one'; stages: [Stage] } | { kind: 'near'; stages: [Stage, ...Stage[]] } | { kind: 'both' | 'pair'; stages: [Stage, Stage] };

type StageGroup = Exclude<Group, { kind: 'eclipse' }>;
function groupsOf(stages: Stage[], view: NatalView): StageGroup[] {
  const used = new Set<Stage>();
  const free = (test: (x: Stage) => boolean) => stages.filter((x) => !used.has(x) && test(x));
  return stages.flatMap((stage): StageGroup[] => {
    if (used.has(stage)) return [];
    used.add(stage);
    const { planet, point, nature } = stage.period;
    const close = (x: Stage, days: number) => Math.abs(daysBetween(x.day, stage.day)) <= days;
    if (stage.kind === 'near') {
      const mates = free((x) => x.kind === 'near' && x.period.planet === planet && close(x, 2) && x.period.nature === nature);
      mates.forEach((x) => used.add(x));
      return [{ kind: 'near', stages: [stage, ...mates] }];
    }
    const house = houseOfPoint(view, point);
    const isBoth = (x: Stage) => x.period.point === point && x.period.planet !== planet && close(x, GROUP_DAYS);
    const mate = free((x) => x.kind === 'exact' && (isBoth(x)
      || (x.period.planet === planet && x.period.point !== point && x.period.nature === nature && house !== null && houseOfPoint(view, x.period.point) === house)))[0];
    if (!mate) return [{ kind: 'one', stages: [stage] }];
    used.add(mate);
    return [{ kind: isBoth(mate) ? 'both' : 'pair', stages: mate.day < stage.day ? [mate, stage] : [stage, mate] }];
  });
}

const dayOf = (group: Group) => (group.kind === 'eclipse' ? group.eclipse.day : group.stages[0].day);
/** Події місяця від найвагомішої; те, про що говоримо разом, — однією групою. */
export function weighed(data: YearData, stages: Stage[], eclipses: YearEclipse[]): Group[] {
  const scores = new Map(stages.map((stage) => [stage, score(data, stage)]));
  const sorted = stages.toSorted((a, b) => scores.get(b)! - scores.get(a)! || daysBetween(b.day, a.day));
  return [
    ...groupsOf(sorted, data.view).map((group) => ({ group: group as Group, weight: Math.max(...group.stages.map((x) => scores.get(x)!)) + (group.stages.length > 1 ? GROUP_BONUS : 0) })),
    ...eclipses.map((eclipse) => ({ group: { kind: 'eclipse', eclipse } as Group, weight: ECLIPSE_SCORE + (eclipse.near ? 2 : 0) })),
  ].sort((a, b) => b.weight - a.weight || daysBetween(dayOf(b.group), dayOf(a.group))).map(({ group }) => group);
}

/** Розвороти повільних планет показуємо, лише якщо вони зараз в аспекті до карти. */
export const isNotable = ({ periods }: YearData, { planet, day }: YearTurn) =>
  FAST.includes(planet) || periods.some((p) => p.planet === planet && isActive(p, day));
