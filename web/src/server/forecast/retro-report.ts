/** «Календар ретроградності»: цикли на 12 місяців уперед, доми карти, яких вони торкаються, і що ретроградне сьогодні. */
import { DAY_MS, addDays } from '../../lib/dates.ts';
import { type House, type Lang, fill } from '../../lib/texts.ts';
import { words } from '../../lib/words.ts';
import { norm360 } from '../../lib/zodiac.ts';
import { type Moment, RETRO_PLANETS, type RetroCycle, type RetroPlanet, retroCycles } from '../events.ts';
import { localIso } from '../natal/timezones.ts';
import { type NatalView, houseAt } from '../reading/facts.ts';
import type { Step } from '../reading/types.ts';
import { recent } from '../recent.ts';
import { type Voice, voice } from './say.ts';
import type { RetroCalendar, RetroItem } from './types.ts';

export const HORIZON = 365;
/** За скільки днів попереджаємо про розворот. */
const SOON = 3;
const PERSONAL: readonly RetroPlanet[] = RETRO_PLANETS.slice(0, 5);
/** У смузі не підписуємо місяць, що починається за 5 % від краю: підпис не вміститься. */
const EDGE = 0.95;

interface Turn extends Moment { day: string; time: string }
type Part = 'pre' | 'back' | 'forward' | 'post';
export type Cycle = { planet: RetroPlanet } & Record<Part, Turn>;
export type RetroPhase = 'pre' | 'retro' | 'post';
const PHASES = [['pre', 'pre', 'back'], ['retro', 'back', 'forward'], ['post', 'forward', 'post']] as const satisfies [RetroPhase, Part, Part][];

const daysBetween = (a: string, b: string) => (Date.parse(b) - Date.parse(a)) / DAY_MS;

/** Цикли, що разом із тінню зачіпають дні від from до to (не включно); дні — за поясом zone. */
export const cyclesBetween = recent((from: string, to: string, zone: string): readonly Cycle[] => {
  const turn = (moment: Moment): Turn => {
    const local = localIso(zone, moment.utc);
    return { ...moment, day: local.slice(0, 10), time: local.slice(11, 16) };
  };
  return retroCycles(Date.parse(from) - DAY_MS, Date.parse(to) + DAY_MS)
    .map(({ planet, pre, back, forward, post }: RetroCycle) => ({ planet, pre: turn(pre), back: turn(back), forward: turn(forward), post: turn(post) }))
    .filter(({ pre, post }) => post.day >= from && pre.day < to);
});

export function phaseOn({ pre, back, forward, post }: Cycle, day: string): RetroPhase | null {
  if (day < pre.day || day > post.day) return null;
  return day < back.day ? 'pre' : day < forward.day ? 'retro' : 'post';
}
const isRetro = (day: string) => (cycle: Cycle) => phaseOn(cycle, day) === 'retro';
/** Цикли планет, що ретроградні цього дня, від найближчої до Сонця. */
export const retrogradeOn = (day: string, zone: string) => cyclesBetween(day, addDays(day, 1), zone).filter(isRetro(day))
  .sort((a, b) => RETRO_PLANETS.indexOf(a.planet) - RETRO_PLANETS.indexOf(b.planet));

/** Доми, якими планета йде назад: від початку ділянки, за порядком. */
function arcHouses(view: NatalView, { back, forward }: Cycle): House[] {
  const low = forward.longitude;
  const first = houseAt(view, low);
  if (!first) return [];
  const span = norm360(back.longitude - low);
  const next = view.cusps!.map((cusp, i) => ({ house: (i + 1) as House, away: norm360(cusp.longitude - low) }))
    .filter(({ house, away }) => away > 0 && away <= span && house !== first).sort((a, b) => a.away - b.away);
  return [first, ...next.map(({ house }) => house)];
}

class RetroStory {
  readonly T;
  readonly #say: Voice;
  readonly #view: NatalView | null;
  readonly #today: string;

  constructor(view: NatalView | null, today: string, say: Voice) {
    this.#view = view;
    this.#today = today;
    this.#say = say;
    this.T = say.f.retro;
  }

  /** День без року, якщо рік той самий, що в обраної дати. */
  #near = (day: string) => (day.slice(0, 4) === this.#today.slice(0, 4) ? this.#say.dayMonth(day) : this.#say.day(day));

  #houses(cycle: Cycle): string[] {
    const { T } = this;
    const houses = this.#view ? arcHouses(this.#view, cycle) : [];
    if (!houses.length) return [];
    const topics = houses.map((h) => this.#say.t.base.HOUSE_TOPIC[h]).join('; ');
    return [houses.length === 1 ? fill(T.HOUSE_ONE, { h: this.#say.nth(houses[0]!), topic: topics }) : fill(T.HOUSE_MANY, { houses: this.#say.houseRow(houses), topics })];
  }

  /** Розворот сьогодні або за кілька днів. */
  #station({ planet, back, forward }: Cycle): string[] {
    const { T } = this;
    const { name, pronoun, themes } = T.PLANET[planet];
    for (const [turn, today, soon] of [[back, T.SR_TODAY, T.SR_SOON], [forward, T.SD_TODAY, T.SD_SOON]] as const) {
      const left = daysBetween(this.#today, turn.day);
      if (left >= 0 && left <= SOON) return [fill(left ? soon : today, { date: this.#near(turn.day), name, pronoun, themes })];
    }
    return [];
  }

  #often = ({ planet, back, forward }: Cycle) => fill(this.T.PLANET[planet].often, { dur: words(this.#say.lang).duration(daysBetween(back.day, forward.day)) });
  #advice = ({ planet }: Cycle): Step[] => [[this.T.GOOD_LABEL, this.T.PLANET[planet].good], [this.T.CAREFUL_LABEL, this.T.PLANET[planet].careful]];

  /** Ретроградна сьогодні планета — для панелі неба. */
  now(cycle: Cycle) {
    return {
      title: fill(this.T.UNTIL, { name: this.T.PLANET[cycle.planet].name, date: this.#near(cycle.forward.day) }),
      paragraphs: [this.#often(cycle), ...this.#station(cycle), ...this.#houses(cycle)], steps: this.#advice(cycle),
    };
  }

  /** previous — попередній цикл тієї самої планети: опис і поради звучать раз. */
  item(cycle: Cycle, previous: Cycle | undefined): RetroItem {
    const { T } = this;
    const say = this.#say;
    const { planet, pre, back, forward, post } = cycle;
    const { name, state } = T.PLANET[planet];
    const phase = phaseOn(cycle, this.#today);
    const until = phase && cycle[PHASES.find(([key]) => key === phase)![2]].day;
    const row = (template: string, { day, time, longitude }: Turn) => fill(template, { date: say.day(day), time, pos: say.pos(longitude) });
    return {
      key: `retro-${planet}-${back.day}`, planet, title: fill(T.CYCLE_TITLE, { name, sr: say.day(back.day), sd: say.day(forward.day) }),
      state: phase && { phase, text: fill(state[phase], { date: this.#near(until!) }) },
      facts: [row(T.ROW_PRE, pre), row(T.ROW_SR, back), row(T.ROW_SD, forward), row(T.ROW_POST, post)],
      paragraphs: [...(previous ? [] : [this.#often(cycle)]), ...this.#station(cycle), ...this.#houses(cycle), ...(previous ? [fill(T.SAME_ADVICE, { date: say.day(previous.back.day) })] : [])],
      steps: previous ? [] : this.#advice(cycle),
      spans: PHASES.map(([key, from, to]) => ({
        phase: key, start: cycle[from].day, end: cycle[to].day,
        label: `${name}: ${T.LEGEND.find(([id]) => id === key)![1]}, ${say.day(cycle[from].day)} — ${say.day(cycle[to].day)}`,
      })),
    };
  }
}

export function retroCalendar(view: NatalView | null, date: string, lang: Lang, zone = 'UTC'): RetroCalendar {
  const say = voice(lang);
  const story = new RetroStory(view, date, say);
  const end = addDays(date, HORIZON);
  const last = new Map<RetroPlanet, Cycle>();
  const items = cyclesBetween(date, end, zone).toSorted((a, b) => a.pre.utc - b.pre.utc).map((cycle) => {
    const item = story.item(cycle, last.get(cycle.planet));
    last.set(cycle.planet, cycle);
    return item;
  });
  const months = Array.from({ length: 12 }, (_, i) => new Date(Date.UTC(Number(date.slice(0, 4)), Number(date.slice(5, 7)) - 1 + i + Number(date.slice(8) !== '01'), 1)).toISOString().slice(0, 10));
  return {
    title: say.f.retro.TITLE, start: date, end, dateText: say.day(date), items,
    months: months.filter((day) => daysBetween(date, day) / HORIZON < EDGE)
      .map((day) => ({ day, label: day.slice(5, 7) === '01' ? day.slice(0, 4) : say.f.year.MONTHS[Number(day.slice(5, 7)) - 1]!.slice(0, 3) })),
  };
}

/** Ретроградні сьогодні планети від Меркурія до Сатурна: раніше закінчується — раніше названа. */
export function retroNow(view: NatalView | null, date: string, say: Voice, zone: string) {
  const story = new RetroStory(view, date, say);
  return retrogradeOn(date, zone).filter(({ planet }) => PERSONAL.includes(planet))
    .sort((a, b) => a.forward.utc - b.forward.utc).map((cycle) => story.now(cycle));
}
