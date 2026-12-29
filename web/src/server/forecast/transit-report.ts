/** «Мій рік · транзити»: небо на обрану дату, доми повільних планет і найближчі 12 місяців. */
import { type AspectKey, type Lang, SIGNS, fill } from '../../lib/texts.ts';
import { addDays, momentOf } from '../../lib/dates.ts';
import { position } from '../ephemeris.ts';
import { type CorePoint, type NatalView, houseAt, nextHouse } from '../reading/facts.ts';
import { Memory } from './memory.ts';
import { type Voice, voice } from './say.ts';
import { type Context, type Transit, periodKey, steps, story } from './story.ts';
import { AHEAD, BACK, type Period, TRANSITING, type Transiting, isActive, periodsAhead, transitPeriods, transitsAt } from './transits.ts';
import type { ForecastItem, ForecastSection, Tile, TransitForecast } from './types.ts';

/** Скільки разів можна згадати той самий зв'язок у карті. */
const SAY_TWICE = 2;

const sameTransit = (a: { planet: string; point: string; aspect: string }, b: { planet: string; point: string; aspect: string }) =>
  a.planet === b.planet && a.point === b.point && a.aspect === b.aspect;

const titleOf = ({ planet, point, aspect }: { planet: Transiting; point: CorePoint; aspect: AspectKey }, say: Voice) =>
  `${say.short(planet)} → ${say.short(point)}: ${say.aspectName(aspect)}`;

/** «Діє з 5 березня до 20 липня 2027. Точно — 1 травня 2027.» */
export function periodLine({ start, end, passes }: Period, say: Voice): string {
  const T = say.f.transits;
  const [a, b] = [start ? say.day(start) : '', end ? say.day(end) : ''];
  const exact = passes.filter((pass) => pass.exact).map((pass) => say.day(pass.day));
  return [
    fill(a && b ? T.PERIOD_BOTH : b ? T.PERIOD_END : a ? T.PERIOD_START : T.ALL_PERIOD, { a, b }),
    exact.length ? fill(T.PERIOD_EXACT, { dates: say.and(exact) }) : '',
    ...passes.filter((pass) => !pass.exact).map((pass) => fill(T.PERIOD_NEAR, { d: say.day(pass.day), orb: say.tenths(pass.orb) })),
  ].join('');
}

/** Де планета стоїть у небі: градус знака, дім карти, ретроградність. */
function skyPlace(view: NatalView, planet: Transiting, utc: number, say: Voice) {
  const { longitude, speed } = position(planet, utc);
  const point = { sign: SIGNS[Math.floor(longitude / 30) % 12]!, degree: longitude % 30, retrograde: speed < 0 };
  const house = houseAt(view, longitude);
  return { ...point, house, text: say.why.place(point, house ? fill(say.f.transits.WHY_HOUSE, { h: say.nth(house) }) : '') };
}

function whyPeriod({ start, end, passes }: Period, say: Voice): string[] {
  const T = say.f.transits;
  const span = [start && fill(T.WHY_FROM, { a: say.day(start) }), end && fill(T.WHY_TO, { b: say.day(end) })].filter(Boolean).join(' ');
  return [...passes.map(({ day, orb, exact }) => fill(exact ? T.WHY_EXACT : T.WHY_NEAREST, { d: say.day(day), orb: say.why.orb(orb) })),
    ...(span ? [fill(T.WHY_SPAN, { span })] : [])];
}

/** zone — пояс відвідувача: за ним визначаємо дні точних аспектів. */
export function transitReport(view: NatalView, date: string, lang: Lang, zone = 'UTC'): TransitForecast {
  const say = voice(lang);
  const T = say.f.transits;
  const noon = momentOf(date, 12, 'UTC');
  const periods = transitPeriods(view, addDays(date, -BACK), addDays(date, AHEAD + 1), zone);
  const context: Context = { view, day: date, periods, memory: new Memory(SAY_TWICE), say };
  const inChart = (point: CorePoint) => say.why.point(view, point, fill(T.IN_CHART, { name: say.short(point) }));
  const sky = Object.fromEntries(TRANSITING.map((planet) => [planet, skyPlace(view, planet, noon, say)])) as Record<Transiting, ReturnType<typeof skyPlace>>;

  const describe = (transit: Transit & { aspect: AspectKey }, used: Set<string>, item: { key: string; position: string; why: (string | undefined)[] }): ForecastItem => ({
    ...say.item({ key: item.key, title: titleOf(transit, say), ...story(transit, context), steps: steps(transit, context, used), why: item.why, rule: T.WHY_RULE }),
    position: item.position, planet: transit.planet, point: transit.point, aspect: transit.aspect, nature: transit.nature,
  });

  const active = transitsAt(view, noon);
  const usedToday = new Set<string>();
  const today = active.map((transit) => {
    const { planet, point, aspect, orb, movement } = transit;
    const period = periods.find((p) => sameTransit(p, transit) && isActive(p, date));
    const hits = new Map(active.filter((x) => x.planet === planet).map((x) => [x.point, x.nature]));
    const head = fill(T.NOW_ORB, { orb: say.tenths(orb) }) + fill(T.NOW_MOTION, { motion: T.MOTION[movement]! });
    return describe({ ...transit, period, now: { house: sky[planet].house, hits } }, usedToday, {
      key: todayKey(transit), position: period ? `${head} ${periodLine(period, say)}` : head,
      why: [
        fill(T.WHY_SKY, { planet: say.short(planet), day: say.day(date), pos: sky[planet].text }), inChart(point),
        fill(T.WHY_ASPECT, { planet: say.short(planet), aspect: say.aspectName(aspect), point: say.short(point), orb: say.why.orb(orb) }),
        ...(period ? whyPeriod(period, say) : []),
      ],
    });
  });

  const houses = view.cusps ? TRANSITING.map((planet): ForecastItem => {
    const { sign, house, retrograde, text } = sky[planet];
    const title = fill(T.HOUSE_NOW_TITLE, { planet: say.short(planet), loc: say.loc[sign], retro: retrograde ? T.RETRO_MARK : '', h: say.nth(house!) });
    return {
      ...say.item({
        key: `now-${planet}`, title: say.smooth(title), paragraphs: [T.TRANSIT_HOUSE[planet][house!]], rule: T.WHY_HOUSE_RULE,
        why: [fill(T.WHY_SKY_ONLY, { planet: say.short(planet), pos: text }), say.why.cusp(view, house!), say.why.cusp(view, nextHouse(house!))],
      }), planet, house: house!,
    };
  }) : [];

  const ahead = periodsAhead(periods, date);
  const year = (list: Period[]) => {
    const used = new Set<string>();
    const previous = new Map<string, string>();
    return list.map((period): ForecastItem => {
      const { planet, point, aspect, nature, passes } = period;
      const pair = `${planet}-${aspect}-${point}`;
      const before = previous.get(pair);
      if (passes.length) previous.set(pair, passes.at(-1)!.day);
      const item = { key: periodKey(period), position: periodLine(period, say), why: [inChart(point), ...whyPeriod(period, say)] };
      if (isActive(period, date) && active.some((x) => sameTransit(x, period))) {
        return {
          ...say.item({ key: item.key, title: titleOf(period, say), paragraphs: [T.SEE_TODAY], why: item.why, rule: T.WHY_RULE }),
          position: item.position, planet, point, aspect, nature, period, links: [{ text: T.SEE_TODAY_LINK, section: 'today', item: todayKey(period) }],
        };
      }
      return { ...describe({ planet, point, aspect, nature, period, previous: before }, used, item), period };
    });
  };
  const slow = year(ahead.filter(({ planet }) => planet !== 'mars'));
  const mars = year(ahead.filter(({ planet }) => planet === 'mars'));

  const sections: ForecastSection[] = [
    { key: 'today', title: T.TODAY_TITLE, intro: T.TODAY_INTRO, items: today, empty: T.TODAY_NONE },
    { key: 'houses-now', title: T.HOUSES_NOW_TITLE, intro: view.cusps ? T.HOUSES_NOW_INTRO : '', items: houses, empty: T.NOTIME_HOUSES,
      ...(view.cusps ? {} : { links: [{ text: T.NOTIME_LINKS[0]!, section: 'today' }, { text: T.NOTIME_LINKS[1]!, section: 'year' }] }) },
    { key: 'year', title: T.YEAR_TITLE, intro: T.YEAR_INTRO, items: slow, empty: T.YEAR_NONE },
    { key: 'mars', title: T.MARS_TITLE, intro: T.MARS_INTRO, items: mars, empty: T.MARS_NONE },
  ];
  return {
    title: T.TRANSITS_TITLE, summary: T.TRANSITS_SUMMARY, date, dateText: say.day(date), sections, noTime: view.cusps ? '' : T.NOTIME_NOTE,
    glance: glance(date, today.length, slow, mars, say),
  };
}

const todayKey = ({ planet, point, aspect }: { planet: string; point: string; aspect: string }) => `today-${planet}-${aspect}-${point}`;

function glance(date: string, now: number, slow: ForecastItem[], mars: ForecastItem[], say: Voice): Tile[] {
  const T = say.f.transits;
  const exact = (items: ForecastItem[], section: string) => items.flatMap(({ title, period }) =>
    period!.passes.filter((pass) => pass.exact && pass.day >= date).map(({ day }) => ({ day, title, section })));
  const next = [...exact(slow, 'year'), ...exact(mars, 'mars')].sort((a, b) => (`${a.day}${a.title}` < `${b.day}${b.title}` ? -1 : 1))[0];
  return [
    { label: T.GLANCE_NOW, text: say.counted(now, 'transit'), section: 'today' },
    ...(next ? [{ label: T.GLANCE_NEXT, text: `${say.day(next.day)}: ${next.title}`, section: next.section }] : []),
    { label: T.GLANCE_SLOW, text: say.counted(slow.length, 'period'), section: 'year' },
  ];
}
