/** «Прогресії»: чого хоче прогресивний Місяць у ці роки й коли планети змінюють знак. */
import { isoDate } from '../../lib/dates.ts';
import { type Lang, type Sign, cap, fill } from '../../lib/texts.ts';
import { position } from '../ephemeris.ts';
import type { Chart, Planet } from '../natal/chart.ts';
import type { UnknownTime } from '../natal/unknown-time.ts';
import { ELEMENTS, elementOf } from '../reading/facts.ts';
import { unique } from '../reading/map.ts';
import type { Step } from '../reading/types.ts';
import { Memory } from './memory.ts';
import { MOVERS, type Progressions, type SignChange, type Stay, lifeMoment, progressions, skyMoment } from './progressions.ts';
import { type Voice, voice } from './say.ts';
import type { ForecastItem, ProgressionForecast, Tile } from './types.ts';

/** Пораду до майбутньої зміни знака даємо, якщо до неї менше року. */
const SOON = 365 * 864e5;

/** Як знак прогресивного Місяця поєднується зі знаком Місяця в карті народження. */
function moonRelation(natal: Sign, now: Sign, say: Voice): string {
  const T = say.f.progressions;
  const [a, b] = [elementOf(natal), elementOf(now)];
  const friendly = ELEMENTS.indexOf(a) % 2 === ELEMENTS.indexOf(b) % 2;        // вогонь із повітрям, земля з водою
  return fill(natal === now ? T.MOON_SAME_SIGN : a === b ? T.MOON_SAME_ELEMENT : friendly ? T.MOON_FRIENDLY : T.MOON_OTHER, { loc: say.loc[natal], element: T.ELEMENT_LOC[a] });
}

class ProgressionStory {
  readonly T;
  readonly chart: Chart;
  readonly data: Progressions;
  readonly say: Voice;
  readonly #memory = new Memory();

  constructor(chart: Chart, date: string, say: Voice) {
    this.chart = chart;
    this.data = progressions(chart, date);
    this.say = say;
    this.T = say.f.progressions;
  }

  #day = (moment: number) => this.say.day(isoDate(moment));
  /** Дати проміжку й шаблон: триває від народження, до відомого дня чи понад шість років. */
  #stay({ since, until }: Stay, T: { FACT: string; BIRTH: string; OPEN: string }, values: Record<string, string>): string {
    return fill(!until ? T.OPEN : !since ? T.BIRTH : T.FACT, { ...values, since: this.#day(since ?? this.data.birth), until: until ? this.#day(until) : '' });
  }
  /** Та сама порада двічі не звучить. */
  #step = (label: string, text: string): Step[] => (this.#memory.once('step', text) ? [[label, text]] : []);
  #label = ({ until }: Stay, dated: string, open: string, values: Record<string, string>) => fill(until ? dated : open, { ...values, until: until ? this.#day(until) : '' });

  #item({ why, ...parts }: Omit<ForecastItem, 'steps' | 'why' | 'links'> & { steps?: Step[]; why: (string | undefined)[] }): ForecastItem {
    const sky = new Date(this.data.sky).toISOString();
    return this.say.item({ ...parts, why: [fill(this.T.WHY_DATE, { eph: this.#day(this.data.sky), time: sky.slice(11, 16) }), ...why] });
  }
  #why = (template: string, planet: keyof Progressions['longitude']) => fill(template, { pos: this.say.pos(this.data.longitude[planet]) });

  moonSign(): ForecastItem {
    const { T, say, data: { sign } } = this;
    const { text, step } = T.MOON_SIGN[sign.is];
    const names = { loc: say.loc[sign.is], inst: T.SIGN_INST[sign.is], new: T.SIGN_TO[sign.next] };
    const natal = this.chart.points.moon;
    return this.#item({
      key: 'moon-sign', title: fill(T.MOON_SIGN_TITLE, names),
      paragraphs: [[this.#stay(sign, { FACT: T.MOON_SIGN_FACT, BIRTH: T.MOON_SIGN_FACT_BIRTH, OPEN: T.MOON_SIGN_FACT_OPEN }, names), text, moonRelation(natal.sign, sign.is, say)].join(' ')],
      steps: this.#step(this.#label(sign, T.MOON_SIGN_STEP_LABEL, T.MOON_SIGN_STEP_LABEL_OPEN, names), step),
      why: [this.#why(T.WHY_MOON, 'moon'), fill(T.WHY_NATAL_MOON, { pos: say.pos(natal.longitude) })], rule: T.WHY_RULE_DAY,
    });
  }

  moonHouse(): ForecastItem {
    const { T, say, data: { house, sign } } = this;
    const { text, step } = T.MOON_HOUSE[house.is];
    const names = { h: say.nth(house.is), nxt: say.nth(house.next) };
    return this.#item({
      key: 'moon-house', title: fill(T.MOON_HOUSE_TITLE, names), house: house.is,
      paragraphs: [[this.#stay(house, { FACT: T.MOON_HOUSE_FACT, BIRTH: T.MOON_HOUSE_FACT_BIRTH, OPEN: T.MOON_HOUSE_FACT_OPEN }, names), text,
        fill(T.MOON_SIGN_IN_HOUSE, { loc: say.loc[sign.is], need: T.SIGN_NEED[sign.is] })].join(' ')],
      steps: this.#step(this.#label(house, T.MOON_HOUSE_STEP_LABEL, T.MOON_HOUSE_STEP_LABEL_OPEN, names), step),
      why: [this.#why(T.WHY_MOON, 'moon'), say.why.cusp(this.chart, house.is)], rule: T.WHY_RULE_HOUSE,
    });
  }

  phase(): ForecastItem {
    const { T, say, data: { phase, cycle } } = this;
    const { text, step } = T.PHASE[phase.is]!;
    const names = { gen: T.PHASE_GEN[phase.is]!, angle: phase.angle.toFixed(0) };
    const about = cycle.start ? fill(T.PHASE_CYCLE, { start: this.#day(cycle.start) }) : cycle.next ? fill(T.PHASE_CYCLE_BIRTH, { next: this.#day(cycle.next) }) : T.PHASE_CYCLE_BIRTH_PAST;
    return this.#item({
      key: 'phase', title: fill(T.PHASE_TITLE, { name: T.PHASE_NAME[phase.is]! }),
      paragraphs: [[this.#stay(phase, { FACT: T.PHASE_FACT, BIRTH: T.PHASE_FACT_BIRTH, OPEN: T.PHASE_FACT_OPEN }, names), about, text,
        ...(phase.until ? [fill(T.PHASE_NEXT, { until: this.#day(phase.until), gen: T.PHASE_GEN[phase.next]! })] : [])].join(' ')],
      steps: this.#step(this.#label(phase, T.PHASE_STEP_LABEL, T.PHASE_STEP_LABEL_OPEN, names), step),
      why: [this.#why(T.WHY_SUN, 'sun'), this.#why(T.WHY_MOON, 'moon'), fill(T.WHY_ANGLE, { angle: say.tenths(phase.angle) })], rule: T.WHY_RULE_PHASE,
    });
  }

  /** Зміна знака; after — коли ця планета змінить знак знову. */
  #change({ planet, when, from, to, back }: SignChange, after?: SignChange): ForecastItem {
    const { T, say, data } = this;
    const { text: phrase, step } = T.CHANGE[planet][to];
    const past = when <= data.now;
    const until = after ? this.#day(after.when) : '';
    const names = { planet: say.short(planet), loc: say.loc[to], date: this.#day(when), prog: T.PROG[planet], ...T.FORMS[planet], old: T.SIGN_FROM[from], new: T.SIGN_TO[to], until };
    const fact = past ? fill(back ? T.ING_PAST_BACK : T.ING_PAST, names) + (after ? fill(T.ING_UNTIL, { until }) : ` ${T.ING_STAYS}`) : cap(fill(back ? T.ING_FUTURE_BACK : T.ING_FUTURE, names));
    const label = !past ? T.ING_STEP_LABEL_SOON : after ? T.ING_STEP_LABEL : T.ING_STEP_LABEL_OPEN;
    return this.#item({
      key: `${planet}-${isoDate(when)}`, title: say.smooth(fill(T.ING_TITLE, names)), planet,
      paragraphs: [[fact, T.GIST[planet], fill(past ? T.ING_NOW : back ? T.ING_THEN_BACK : T.ING_THEN, { phrase })].join(' ')],
      steps: past || when - data.now < SOON ? this.#step(fill(label, names), step) : [],
      why: [fill(T.WHY_PLANET, { planet: names.planet, natal: say.pos(this.chart.points[planet].longitude), prog: say.pos(data.longitude[planet]) })], rule: T.WHY_RULE_INGRESS,
    });
  }

  /** Спершу нинішні знаки, далі — найближча зміна кожної планети, наприкінці — усі зміни за 100 років. */
  signChanges(): ForecastItem[] {
    const { T, say, data: { changes, now, age } } = this;
    const plain = (key: string, title: string, paragraphs: string[]) => say.item({ key, title, paragraphs, why: [] });
    if (!changes.length) return [plain('still', T.NO_CHANGE_TITLE, [T.NONE_AT_ALL])];
    const of = (planet: Planet) => changes.filter((x) => x.planet === planet);
    const next = (planet: Planet) => of(planet).find(({ when }) => when > now);
    const still = MOVERS.filter((planet) => !of(planet).length).map(say.short);
    return [
      ...MOVERS.flatMap((planet) => of(planet).findLast(({ when }) => when <= now) ?? []).map((x) => this.#change(x, next(x.planet))),
      ...MOVERS.flatMap((planet) => next(planet) ?? []).sort((a, b) => a.when - b.when).map((x) => this.#change(x)),
      ...(still.length ? [plain('still', T.NO_CHANGE_TITLE, [fill(T.NO_CHANGE[still.length > 1 ? 1 : 0]!, { names: say.and(still) })])] : []),
      {
        ...plain('table', T.TABLE_TITLE, changes.map(({ planet, when, from, to, back }) => fill(T.TABLE_LINE, {
          date: say.shortDay(isoDate(when)), age: say.age(age(when)), planet: say.short(planet), old: T.SIGN_FROM[from], new: T.SIGN_TO[to], mark: (back ? T.TABLE_BACK : '') + (when > now ? T.TABLE_AHEAD : ''),
        }))), list: true,
      },
    ];
  }

  glance(): Tile[] {
    const { T, say, data: { sign, house, phase, changes, now } } = this;
    const change = changes.find(({ when }) => when > now);
    const next = sign.until && (!change || sign.until < change.when) ? { planet: 'moon' as Planet, to: sign.next, when: sign.until } : change;
    return [
      { label: T.TILE_MOON, text: say.nom[sign.is], section: 'moon' }, { label: T.TILE_HOUSE, text: fill(T.HOUSE_TILE, { h: say.nth(house.is) }), section: 'moon' },
      { label: T.TILE_PHASE, text: T.PHASE_NAME[phase.is]!, section: 'moon' },
      ...(next ? [{ label: T.TILE_NEXT, text: fill(T.NEXT_TILE, { planet: say.short(next.planet), sign: say.nom[next.to], date: this.#day(next.when) }), section: 'signs' }] : []),
    ];
  }

  summary(date: string): string {
    const { T, say, data: { sky, birth } } = this;
    const days = Math.round((sky - birth) / 864e5);
    return fill(T.INTRO, { day: say.day(date), eph: this.#day(sky), days: days >= 1 ? say.daysAfter(days) : T.SAME_DAY });
  }
}

const head = (date: string, say: Voice) => ({ title: fill(say.f.progressions.FULL_TITLE, { day: say.day(date) }), date, dateText: say.day(date), accuracy: say.f.progressions.ACCURACY });

export function progressionReport(chart: Chart, date: string, lang: Lang): ProgressionForecast {
  const say = voice(lang);
  const T = say.f.progressions;
  const story = new ProgressionStory(chart, date, say);
  const moon = [story.moonSign(), story.moonHouse(), story.phase()];
  return {
    ...head(date, say), summary: story.summary(date), sky: story.data.sky, glance: story.glance(),
    sections: [{ key: 'moon', title: T.MOON_TAB, intro: T.MOON_INTRO, items: moon }, { key: 'signs', title: T.INGRESS_TAB, intro: T.INGRESS_INTRO, items: story.signChanges() }],
  };
}

/** Без часу народження відомий лише знак прогресивного Місяця, інколи — один із двох. */
export function progressionsWithoutTime({ charts, start, end }: UnknownTime, date: string, lang: Lang): ProgressionForecast {
  const say = voice(lang);
  const T = say.f.progressions;
  const { TWO_TITLE, IF_SIGN } = say.t.notime;
  const edges = [charts[0], charts[2]].map(({ utc }) => position('moon', skyMoment(utc, lifeMoment(date))).longitude);
  const signs = unique(edges.map(say.signAt));
  const [one, two] = signs as [Sign, Sign?];
  const natal = unique(charts.map(({ points }) => points.moon.sign));
  const memory = new Memory();
  const item = say.item({
    key: 'moon-sign',
    title: !two ? fill(T.MOON_SIGN_TITLE, { loc: say.loc[one] }) : fill(TWO_TITLE, { name: T.MOON_TAB, sign1: say.loc[one], sign2: say.loc[two].replace(/^\S+ /, ''), name2: say.nom[two] }),
    paragraphs: signs.map((sign) => [two && fill(IF_SIGN, { name: T.PROG_MOON, sign: say.loc[sign] }), T.MOON_SIGN[sign].text, natal.length === 1 && moonRelation(natal[0]!, sign, say)].filter(Boolean).join(' ')),
    steps: signs.flatMap((sign): Step[] => (memory.once(T.MOON_SIGN[sign].step) ? [[fill(T.MOON_SIGN_STEP_LABEL_OPEN, { loc: say.loc[sign] }), T.MOON_SIGN[sign].step]] : [])),
    why: edges.map((longitude, i) => `${fill(T.WHY_MOON, { pos: say.pos(longitude) })} (${fill(T.NOTIME_IF, { time: [start, end][i]! })})`), rule: T.NOTIME_RULE,
  });
  return {
    ...head(date, say), summary: T.NOTIME_MOON, sky: null, glance: [{ label: T.TILE_MOON, text: signs.map((sign) => say.nom[sign]).join(T.OR), section: 'moon' }],
    sections: [{ key: 'moon', title: T.MOON_TAB, intro: T.MOON_INTRO, items: [item] }],
  };
}
