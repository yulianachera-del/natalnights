/** Розбір без часу народження: лише те, що правдиве, коли б людина не народилася того дня. */
import { type Lang, fill } from '../../lib/texts.ts';
import type { Chart } from '../natal/chart.ts';
import { type UnknownTime } from '../natal/unknown-time.ts';
import { aspectKey, aspectTitle, aspectsSection } from './aspects.ts';
import { balanceSection } from './balance.ts';
import { type Finding, baseSection, findings } from './base.ts';
import { type Main, bigThreeSection, mainArt } from './big-three.ts';
import { type NatalView, natalView } from './facts.ts';
import { planetsSection } from './planets.ts';
import { portrait } from './portrait.ts';
import { type Voice, voice } from './say.ts';
import type { Reading, ReadingItem, ReadingSection, Step } from './types.ts';

/** Карта без кутів і домів. */
function withoutAngles(chart: Chart): NatalView {
  const { majors, minors, points } = natalView(chart);
  const { ascendant, medium_coeli, descendant, imum_coeli, ...bodies } = points;
  const hidden = [ascendant, medium_coeli, descendant, imum_coeli].map((p) => p?.key);
  return {
    points: Object.fromEntries(Object.entries(bodies).map(([key, p]) => [key, { ...p, house: null }])) as NatalView['points'],
    cusps: null, minors, majors: majors.filter(({ a, b }) => !hidden.includes(a) && !hidden.includes(b)),
  };
}

/** Карти на початок, середину й кінець проміжку; аспекти — лише ті, що не зникають протягом нього. */
export function viewsWithoutTime(day: UnknownTime): [first: NatalView, middle: NatalView, last: NatalView] {
  const keys = new Set(day.majors.map(aspectKey));
  return day.charts.map(withoutAngles).map((x) => ({ ...x, majors: x.majors.filter((a) => keys.has(aspectKey(a))), minors: day.minors })) as [NatalView, NatalView, NatalView];
}

/** Акценти, які є в картах і на початку, і в середині, і наприкінці проміжку; градуси можуть відрізнятися. */
function steadyFindings(views: NatalView[], say: Voice): Finding[] {
  const plain = (text: string) => text.replace(/\d+(?:[.,]\d+)?°/g, '');
  const same = (x: Finding, y: Finding) => plain(x.title) === plain(y.title) && plain(x.paragraphs.join(' ')) === plain(y.paragraphs.join(' '));
  const [first, main, last] = views.map((view) => findings(view, say)) as [Finding[], Finding[], Finding[]];
  return main.filter((x) => [first, last].every((list) => list.some((y) => same(x, y))));
}

function banner({ date, span, start, end, middle }: UnknownTime, say: Voice): string {
  const { notime: T } = say.t;
  const day = say.date(date);
  const text = span.kind === 'day' ? fill(T.SPAN_DAY, { date: day }) : span.kind === 'range' ? fill(T.SPAN_RANGE, { date: day, start, end })
    : fill(span.kind === 'before' ? T.SPAN_BEFORE : T.SPAN_AFTER, { date: day, time: span.time });
  return fill(T.BANNER, { span: text, mid: middle === '12:00' ? T.MID_NOON : middle });
}

export function readingWithoutTime(day: UnknownTime, lang: Lang): Reading {
  const say = voice(lang);
  const { t: { notime: T, big3, houses }, loc, nom, gen, mid, short } = say;
  const [first, view, last] = viewsWithoutTime(day);

  /** Планета в цей день перейшла в інший знак: обидва описи поруч. */
  function twoSigns(item: ReadingItem, variants: (at: 'before' | 'after') => string, steps: (sign: 'before' | 'after') => Step[]): ReadingItem {
    const change = day.changes.find(({ planet }) => item.key === `point-${planet}`);
    if (!change) return item;
    const { planet, before, after, time } = change;
    const values = {
      name: short(planet), the_name: mid(planet), time, sign1: loc[before], sign2: loc[after], name2: nom[after], gen1: gen[before], gen2: gen[after],
      from_sign: nom[before], to_sign: nom[after],
    };
    const both = ['before', 'after'] as const;
    return say.item({
      key: item.key, title: say.smooth(fill(T.TWO_TITLE, values)),
      paragraphs: [fill(T.TWO_TEXT[planet], values), ...both.map((at) => `${fill(T.IF_SIGN, { name: short(planet), sign: loc[change[at]] })} ${variants(at)}`)],
      steps: both.flatMap(steps), why: [fill(T.WHY_TWO, values)], rule: T.RULE_TWO,
    });
  }

  const found = steadyFindings(day.charts.map(withoutAngles), say);
  const base = baseSection(found, say);
  const phase = day.phase && fill(T.BASE_PHASE, { time: day.phase.time, before: T.PHASE_SHORT[day.phase.before]!, after: T.PHASE_SHORT[day.phase.after]! });

  const three = bigThreeSection(view, say);
  const threeItems = three.items.map((item) => {
    const key = item.key === 'point-sun' ? 'sun' : 'moon' satisfies Main;
    const change = day.changes.find(({ planet }) => planet === key);
    if (!change) return item;
    const steps = key === 'sun' ? big3.SUN_SIGN_STEP : big3.MOON_SIGN_STEP;
    return twoSigns(item, (at) => mainArt(key, say)[change[at]][0]!,
      (at) => [[fill(big3.STEP_IN_SIGN, { name: short(key), loc: loc[change[at]] }), steps[change[at]]]]);
  });

  const planets = planetsSection(view, say);
  const edges = { before: planetsSection(first, say).items, after: planetsSection(last, say).items };

  const balance = balanceSection(view, say);
  const edgeBalance = [first, last].map((x) => balanceSection(x, say).items.map(({ title }) => title));
  const changed = day.changes.map(({ planet }) => mid(planet));
  const steadyBalance: ReadingSection = changed.length ? {
    ...balance, balance: undefined, intro: `${balance.intro} ${fill(T.BALANCE_NOTE, { name: say.names(changed) })}`,
    items: balance.items.filter(({ title }) => edgeBalance.every((titles) => titles.includes(title))),
  } : balance;

  const range = (key: string) => day.majors.filter((x) => aspectKey(x) === key).map((x) => {
    const [min, max] = day.orbs.get(x)!.map(say.tenths) as [string, string];
    return aspectTitle(x, min === max ? min : fill(T.RANGE, { a: min, b: max }), say);
  })[0]!;
  const aspects = aspectsSection(view, say);

  return {
    summary: say.t.reading.SUMMARY_NOTIME || threeItems.map(({ title }) => title).join(', '),
    disclaimer: say.t.reading.DISCLAIMER, noTime: banner(day, say), portrait: portrait(view, found, say, day.changes.map(({ planet }) => planet)),
    sections: [
      { ...base, intro: [base.intro, T.BASE_NOTE, phase].filter(Boolean).join(' ') },
      { ...three, items: [...threeItems, say.item({ key: 'point-ascendant', title: T.ASC_TITLE, paragraphs: [T.ASC_TEXT], steps: [[T.ASC_STEP_LABEL, T.ASC_STEP]], why: [], rule: T.RULE_ASC })] },
      steadyBalance,
      {
        ...planets, title: T.PLANETS_TITLE, intro: `${planets.intro} ${T.PLANETS_NOTE}`,
        items: planets.items.map((item, i) => twoSigns(item, (at) => edges[at][i]!.paragraphs[0]!, () => [])),
      },
      {
        key: 'houses', title: houses.TITLE, intro: '',
        items: [say.item({
          key: 'houses', title: T.HOUSES_TITLE, paragraphs: [T.HOUSES_TEXT], why: [], rule: T.RULE_HOUSES,
          links: [{ text: T.PLANETS_QUOTED, section: 'planets' }, { text: T.ASPECTS_QUOTED, section: 'aspects' }],
        })],
      },
      { ...aspects, items: aspects.items.map((item) => ({ ...item, title: range(item.key) })) },
    ],
  };
}
