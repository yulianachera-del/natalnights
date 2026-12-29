/** «Рік по місяцях»: головні події кожного місяця разом із темою соляра. */
import { addDays } from '../../lib/dates.ts';
import { type AspectKey, type House, type Lang, SIGNS, cap, fill } from '../../lib/texts.ts';
import type { HouseSystem } from '../ephemeris.ts';
import { type CorePoint, type NatalView, type Nature, houseOfPoint, natureOf } from '../reading/facts.ts';
import type { Step } from '../reading/types.ts';
import { Memory } from './memory.ts';
import { type Voice, voice } from './say.ts';
import type { SolarPlace } from './solar.ts';
import { periodLine } from './transit-report.ts';
import type { Period } from './transits.ts';
import type { YearForecast, YearMonth } from './types.ts';
import { type Border, type Group, type Month, type Stage, type YearData, type YearEclipse, type YearTurn, heavyNature, isNotable, weighed, yearData } from './year.ts';

/** Скільки головних подій і порад у місяці. */
const MAIN_LIMIT = 3;
const STEPS_LIMIT = 3;
/** Точний транзит у перші дні наступного місяця згадуємо й у цьому. */
const POINTER_DAYS = 3;

type Said = [future: string, past: string];
const isStage = (event: Stage | Border): event is Stage => event.kind === 'exact' || event.kind === 'near';
const isSlow = ({ planet }: Period) => planet !== 'mars';
const byDay = <T extends { day: string }>(items: T[]) => items.toSorted((a, b) => (a.day < b.day ? -1 : a.day > b.day ? 1 : 0));

/** Огляд складається місяць за місяцем: memory стежить, щоб місяці не повторювали тих самих речень. */
class YearStory {
  readonly T;
  readonly data: YearData;
  readonly today: string;
  readonly zone: string;
  readonly say: Voice;
  readonly memory = new Memory();
  /** Чи згадувати зв'язки із соляром: без часу народження й у зразку їх немає. */
  readonly solar: boolean;

  constructor(data: YearData, today: string, zone: string, say: Voice, solar = !!data.solar) {
    this.data = data;
    this.today = today;
    this.zone = zone;
    this.say = say;
    this.solar = solar;
    this.T = say.f.year;
  }

  #tense = (day: string) => (day < this.today ? 1 : 0);
  #house = (point: CorePoint) => houseOfPoint(this.data.view, point);
  #title = ({ planet, point, aspect }: Period) => `${this.say.short(planet)} → ${this.say.short(point)}: ${this.say.aspectName(aspect)}`;
  #label = ({ kind, type }: YearEclipse) => (this.T.ECLIPSE[kind] as Record<string, { name: string; label: string }>)[type] ?? this.T.ECLIPSE[kind].partial;

  /** «вашими натальними Сонцем і Марсом» */
  #natal(points: CorePoint[]): string {
    const { T, say } = this;
    if (points.length === 1 || points.some((p) => p === 'ascendant' || p === 'medium_coeli')) return say.and(points.map((p) => T.NATAL_INST[p]));
    return fill(T.NATAL_INST_MANY, { names: say.and(points.map((p) => T.INST[p])) });
  }

  #verb = ({ aspect, point }: Period, again: boolean, past: 0 | 1) => fill(this.T.VERB[natureOf(aspect)][past]!, {
    again: again ? this.T.AGAIN : '', acc: this.T.NATAL_ACC[point], inst: this.T.NATAL_INST[point],
  });

  /** У якому домі стоять точки; про кожну говоримо один раз на рік. */
  #where(points: CorePoint[]): string {
    const { T, say, memory, data } = this;
    const gist = T.POINT_GIST as Partial<Record<CorePoint, string>>;
    const fresh = points.filter((p) => !memory.said('point', p));
    if (fresh.length === 1 && gist[fresh[0]!]) {
      memory.once('point', fresh[0]!);
      return gist[fresh[0]!]!;
    }
    const named = fresh.filter((p) => !gist[p]);
    const house = named.length ? this.#house(named[0]!) : null;
    if (!house) return '';
    const here = named.filter((p) => this.#house(p) === house);
    here.forEach((p) => memory.once('point', p));
    const names = { Point: (T.YOUR as Record<string, string>)[here[0]!]!, h: say.nth(house) };
    if (this.solar && house === data.toneHouse && here.length === 1 && memory.once('tone', String(house))) return fill(T.TONE, { ...names, note: T.TONE_NOTE[house] });
    const area = memory.pick(T.HOUSE_AREA[house]);
    return here.length === 1 ? fill(T.WHERE, { ...names, area }) : fill(T.WHERE_MANY, { ...names, count: (T.COUNT as Record<string, string>)[here.length] ?? T.COUNT_OTHER, area });
  }

  /** Чи підтримує соляр те, про що говорить транзит. */
  #solarSide(stages: Stage[], nature: Nature): string[] {
    const { T, say, memory, data } = this;
    if (!this.solar) return [];
    const { planet } = stages[0]!.period;
    const groups = new Map<string, { actor: keyof typeof T.SOLAR_NAME; nature: Nature; points: CorePoint[] }>();
    for (const { period: { point } } of stages) {
      const hit = data.hits.get(point);
      if (!hit || memory.times(`solar ${planet} ${point}`) >= T.LINK_MAX) continue;
      memory.count(`solar ${planet} ${point}`);
      const own = heavyNature(hit.a, hit.nature);
      const key = `${hit.a} ${own}`;
      if (!groups.has(key)) groups.set(key, { actor: hit.a, nature: own, points: [] });
      groups.get(key)!.points.push(point);
    }
    let supported = false;
    const found = [...groups.values()].map(({ actor, nature: own, points }) => {
      const names = { SP: T.SOLAR_NAME[actor], SP_inst: T.SOLAR_INST[actor], inst: this.#natal(points), names: say.andAre(points) };
      if (actor === planet && own === nature) {
        const end = T.LINK_SAME_END.find((text) => memory.once('text', text));
        return `${fill(memory.pick(T.LINK_SAME), { ...names, state: T.SOLAR_STATE[own] })}${end ? ` ${end}` : ''}`;
      }
      if (nature === 'hard' && own !== 'hard') {
        const template = supported ? T.LINK_SUPPORT_MORE : T.LINK_SUPPORT;
        supported = true;
        return fill(template, names);
      }
      return fill(nature !== 'hard' ? (own === 'hard' ? T.LINK_EASE : T.LINK_BOTH_SOFT) : T.LINK_BOTH_HARD, names);
    }).filter((text) => !memory.said('text', text));
    found.forEach((text) => memory.once('text', text));
    if (planet === data.ruler && memory.times('ruler') < T.RULER_MAX && memory.once('ruler', stages[0]!.day.slice(5, 7))) {
      memory.count('ruler');
      found.push(fill(memory.pick(T.RULER), { Planet: say.short(planet) }));
    }
    return found;
  }

  #results(group: Group): Said[] {
    const { T } = this;
    if (group.kind === 'eclipse') return T.ECL_RESULT[group.eclipse.kind] as Said[];
    const { planet, aspect } = group.stages[0].period;
    if (group.kind !== 'both') return T.RESULT[planet][natureOf(aspect)] as Said[];
    const hard = group.stages.filter(({ period }) => heavyNature(period.planet, period.nature) === 'hard').length;
    return T.MIX[hard === 2 ? 'hard:hard' : hard ? 'hard:soft' : 'soft:soft'] as Said[];
  }

  /** Висновок, якого цього року ще не було; before — попереднє речення, щоб не повторити сполучник. */
  #result(group: Group, past: 0 | 1, before: string): string {
    const { T, say, memory } = this;
    const options = this.#results(group);
    const fresh = options.filter((option) => !memory.said('text', option[past]));
    const key = memory.pick((fresh.length ? fresh : options).map(([future]) => future));
    const result = options.find(([future]) => future === key)![past];
    memory.once('text', result);
    return fill(T.RESULT_LINE, { lead: say.yearLead(T.LEADS, result, before, (leads) => memory.pick(leads)), result });
  }

  #station = ({ day, period }: Stage) => this.data.stations.find((s) => s.planet === period.planet && Math.abs(Date.parse(s.day) - Date.parse(day)) <= 2 * 864e5);

  /** Речення з фактом: коли й що робить планета. */
  #fact(group: Exclude<Group, { kind: 'eclipse' }>, past: 0 | 1): string[] {
    const { T, say } = this;
    const [first, second] = group.stages;
    const { planet, point, aspect } = first.period;
    const names = { d: say.dayMonth(first.day), Planet: say.short(planet) };
    const previous = first.before ? say.day(first.before) : '';
    if (group.kind === 'near') {
      const station = this.#station(first);
      const same = group.stages.every(({ period }) => period.aspect === aspect);
      const list: { aspect: AspectKey; natal: string }[] = same ? [{ aspect, natal: this.#natal(group.stages.map(({ period }) => period.point)) }]
        : group.stages.map(({ period }) => ({ aspect: period.aspect, natal: T.NATAL_INST[period.point] }));
      const template = station ? this.#housed(T.NEAR_STATION[past]!, station.house) : (first.orb <= T.NEAR_CLOSE_ORB ? T.NEAR : T.NEAR_FAR)[past]!;
      return [fill(template, { ...names, h: station?.house ? say.nth(station.house) : '', target: say.nearTarget(list, !station && first.orb > T.NEAR_CLOSE_ORB) }),
        ...(first.before ? [fill(T.PREV[first.before < this.today ? 0 : 1]!, { prev: previous })] : [])];
    }
    if (group.kind === 'one') return [fill(first.before ? T.FACT_AGAIN : T.FACT, { ...names, prev: previous, verb: this.#verb(first.period, !!first.before, past) })];
    if (group.kind === 'pair') {
      return [fill(T.FACT_PAIR, {
        ...names, verb: this.#verb(first.period, !!first.before && !!second!.before, past), d2: say.dayMonth(second!.day), obj2: T.PAIR_NEXT[natureOf(aspect)][second!.period.point],
      })];
    }
    const [one, two] = group.stages.map(({ period }) => ({ name: say.short(period.planet), state: T.STATE[natureOf(period.aspect)] })) as [{ name: string; state: string }, { name: string; state: string }];
    return [
      fill(T.BOTH_FACT[past]!, { d: first.day === second!.day ? names.d : say.dayPair(first.day, second!.day, 'and'), gen: T.NATAL_GEN[point] }),
      fill((one.state === two.state ? T.BOTH_SAME : T.BOTH_STATE)[past]!, { P1: one.name, P2: two.name, s1: one.state, s2: two.state }),
      ...group.stages.flatMap(({ before, period }) => (before
        ? [fill(T.BOTH_PREV, { Planet_gen: T.GEN[period.planet], was: T.WAS[before < this.today ? 0 : 1]!, prev: say.day(before) })] : [])),
    ];
  }

  #housed = (template: string, house: House | null) => (house ? template : this.say.withoutHouse(template));

  #paragraph(group: Group): string {
    const { T, say, memory } = this;
    const parts: string[] = [];
    if (group.kind === 'eclipse') {
      const { eclipse } = group;
      const { day, house, kind, near } = eclipse;
      const past = this.#tense(day);
      const inst = near ? T.NATAL_INST[near] : '';
      parts.push(fill(T.ECL_FACT[past]!, { d: say.dayMonth(day), name: this.#label(eclipse).name }));
      if (house) parts.push(fill(T.ECL_WHERE[past]!, { h: say.nth(house), near: near ? fill(T.ECL_NEAR, { inst }) : '', area: memory.pick(T.HOUSE_AREA[house]) }));
      else if (near) parts.push(fill(T.ECL_NEAR_NOTIME[past]!, { inst }));
      parts.push(memory.pick(T.ECL_MEANS[kind]));
      return [...parts, this.#result(group, past, parts.at(-1)!)].join(' ');
    }
    const { stages } = group;
    const past = this.#tense(stages[0].day);
    parts.push(...this.#fact(group, past), this.#where(group.kind === 'both' ? [stages[0].period.point] : stages.map(({ period }) => period.point)));
    const nature = ({ period }: Stage) => heavyNature(period.planet, period.nature);
    parts.push(...(group.kind === 'both' ? stages.flatMap((stage) => this.#solarSide([stage], nature(stage))) : this.#solarSide(stages, nature(stages[0]))));
    const said = parts.filter(Boolean);
    return [...said, this.#result(group, past, said.at(-1)!)].join(' ');
  }

  #why(group: Group): (string | undefined)[] {
    const { T, say, data, zone } = this;
    const inChart = (point: CorePoint) => say.why.point(data.view, point, fill(say.f.transits.IN_CHART, { name: say.short(point) }));
    const place = (longitude: number, house: House | null) =>
      say.why.place({ sign: SIGNS[Math.floor(longitude / 30) % 12]!, degree: longitude % 30, retrograde: false }) + (house ? fill(say.f.month.WHY_SKY_HOUSE, { h: say.nth(house) }) : '');
    const when = (utc: number) => fill(T.WHY_COMPUTER_TIME, { when: say.when(utc, zone) });
    if (group.kind === 'eclipse') {
      const { kind, type, utc, longitude, house, near } = group.eclipse;
      return [fill(T.WHY_ECLIPSE, { kind: cap(T.ECL_KIND[kind]), type: (T.ECL_TYPE[kind] as Record<string, string>)[type] ?? type, when: when(utc), pos: place(longitude, house) }), near && inChart(near)];
    }
    return group.stages.flatMap((stage) => {
      const { planet, point } = stage.period;
      const hit = this.solar && data.hits.get(point);
      const station = stage.kind === 'near' && this.#station(stage);
      return [
        inChart(point), `${this.#title(stage.period)}: ${periodLine(stage.period, say)}`,
        ...(hit ? [fill(T.WHY_SOLAR, { SP: T.SOLAR_NAME[hit.a], point: say.short(point), aspect: say.aspectName(hit.aspect), orb: say.why.orb(hit.orb) })] : []),
        ...(this.solar && planet === data.ruler ? [fill(T.WHY_RULER, { planet: say.short(planet) })] : []),
        ...(station ? [fill(T.WHY_STATION, { planet: say.short(planet), motion: station.turn === 'retro' ? T.WHY_RETRO : T.WHY_DIRECT, when: when(station.utc), pos: place(station.longitude, station.house) })] : []),
      ];
    });
  }

  /** Яким домом іде Сонце цього місяця. */
  #sun([from, to]: Month): { text: string; house: House | null } {
    const { T, say, memory, data, today } = this;
    const days = data.sun.filter(({ day }) => from <= day && day < to);
    if (!days.length) return { text: '', house: null };
    const change = days.findLast(({ house }, i) => i > 0 && house !== days[i - 1]!.house);
    const { house } = change ?? days[0]!;
    const names = { h: say.nth(house), x: T.SUN_FOCUS[house] };
    let text = !change ? fill(T.SUN_ALL[to <= today ? 1 : 0]!, names)
      : fill(change.day <= today && today < to ? T.SUN_NOW : T.SUN_FROM[this.#tense(change.day)]!, { ...names, d: say.dayMonth(change.day) });
    if (this.solar && house === data.toneHouse && memory.once('tone', String(house))) text += ` ${fill(T.SUN_TONE, { note: T.TONE_NOTE[house] })}`;
    return { text, house };
  }

  #steps(chosen: Group[], sunHouse: House | null, to: string): Step[] {
    const { T, say, memory, data, today } = this;
    const steps: { day: string; step: Step }[] = [];
    for (const group of chosen) {
      if (steps.length >= STEPS_LIMIT - 1) break;
      if (group.kind === 'eclipse') {
        const { day, kind } = group.eclipse;
        if (day >= today) steps.push({ day, step: [fill(T.ECL_STEP_LABEL, { d: say.dayMonth(day) }), `${T.ECL_STEP[kind]}.`] });
        continue;
      }
      const [first, second] = group.stages;
      const { day, period: { planet, point, aspect } } = first.day >= today || group.kind === 'near' || !second ? first : second;
      if (day < today) continue;
      const house = this.#house(point);
      const text = (house ? T.STEP[house] : say.f.transits.TRANSIT_STEP[planet])[natureOf(aspect)].find((option) => memory.once('step', option));
      if (text) steps.push({ day, step: [fill(T.STEP_LABEL, { d: say.dayMonth(day) }), `${text}.`] });
    }
    if (sunHouse && memory.once('step', T.SUN_STEP[sunHouse])) steps.push({ day: to, step: [fill(T.SUN_STEP_LABEL, { h: say.nth(sunHouse) }), `${T.SUN_STEP[sunHouse]}.`] });
    return byDay(steps).map(({ step }) => step);
  }

  /** Решта подій місяця одним рядком. */
  #also(events: (Stage | Border)[], eclipses: YearEclipse[], stations: YearTurn[]): string {
    const { T, say } = this;
    const LINE = { near: T.ALSO_NEAR, start: T.ALSO_START, end: T.ALSO_END };
    const rows = [
      ...events.map((e) => ({ day: e.day, text: fill(e.kind === 'exact' ? (e.before ? T.ALSO_AGAIN : T.ALSO_EXACT) : LINE[e.kind], { d: say.dayMonth(e.day), title: this.#title(e.period) }) })),
      ...stations.map(({ day, house, planet, turn }) => ({ day, text: fill(this.#housed(T.ALSO_STATION[turn === 'retro' ? 'SR' : 'SD'], house), { d: say.dayMonth(day), planet: say.short(planet), h: house ? say.nth(house) : '' }) })),
      ...eclipses.map((e) => ({ day: e.day, text: fill(this.#housed(T.ALSO_ECLIPSE, e.house), { d: say.dayMonth(e.day), label: this.#label(e).label, h: e.house ? say.nth(e.house) : '' }) })),
    ];
    return rows.length ? fill(T.ALSO, { items: byDay(rows).map(({ text }) => text).join(' · ') }) : '';
  }

  month([from, to]: Month, links: boolean): YearMonth {
    const { T, say, memory, data, today } = this;
    const inside = ({ day }: { day: string }) => from <= day && day < to;
    const past = to <= today;
    const events = data.events.filter(inside);
    const stages = events.filter(isStage);
    const eclipses = data.eclipses.filter(inside);
    const quiet = !events.some(({ kind, period }) => kind !== 'end' && isSlow(period));

    const chosen: Group[] = [];
    const paragraphs: string[] = [];
    for (const group of weighed(data, stages, eclipses)) {
      if (chosen.length >= MAIN_LIMIT) break;
      const day = group.kind === 'eclipse' ? group.eclipse.day : group.stages[0].day;
      if (chosen.length && !this.#results(group).some((option) => !memory.said('text', option[this.#tense(day)]))) continue;
      chosen.push(group);
      paragraphs.push(this.#paragraph(group));
    }
    if (quiet) {
      const [exact, exact_past] = T.QUIET_EXACT[0] as Said;
      const lead = fill(T.QUIET[past ? 1 : 0]!, { mon: T.MONTHS_LOC[Number(from.slice(5, 7)) - 1]!, exact, exact_past });
      paragraphs[0] = paragraphs.length ? `${lead} ${paragraphs[0]}` : lead;
    }
    const sun = this.#sun([from, to]);
    if (sun.text) paragraphs.push(sun.text);
    const main = paragraphs.length;

    const told = new Set<unknown>(chosen.flatMap((group): unknown[] => (group.kind === 'eclipse' ? [group.eclipse] : group.stages)));
    const going = data.periods.filter((p) => isSlow(p) && !events.some(({ period }) => period === p) && (p.start === null || p.start < from) && (p.end === null || p.end >= addDays(to, -1)));
    const soon = data.events.find((e) => e.kind === 'exact' && isSlow(e.period) && to <= e.day && e.day < addDays(to, POINTER_DAYS) && e.day < data.to);
    paragraphs.push(...[
      this.#also(events.filter((e) => !told.has(e)), eclipses.filter((e) => !told.has(e)), data.stations.filter((s) => inside(s) && isNotable(data, s))),
      going.length ? fill(T.CONTINUE, { items: going.map(this.#title).sort().join(', ') }) : '',
      soon ? fill(T.POINTER, { d: say.dayMonth(soon.day), title: this.#title(soon.period) }) : '',
      links ? (this.solar ? T.LINKS_TEXT : T.LINKS_TEXT_FREE) : '',
    ].filter(Boolean));

    const [year, month] = from.split('-').map(Number) as [number, number];
    const headline = chosen[0] && (chosen[0].kind === 'eclipse' ? fill(T.HEADLINE_ECLIPSE, { d: say.dayMonth(chosen[0].eclipse.day), kind: T.ECL_KIND[chosen[0].eclipse.kind] })
      : `${say.dayMonth(chosen[0].stages[0].day)} · ${this.#title(chosen[0].stages[0].period)}`);
    return {
      ...say.item({
        key: `year-${from}`, title: `${T.MONTHS[month - 1]} ${year} · ${say.dayPair(from, addDays(to, -1), 'range')}${quiet ? ` — ${T.QUIET_MARK}` : ''}`, paragraphs,
        modes: paragraphs.map((_, i) => (i === 0 && main ? '' : 'full')), steps: past ? [] : this.#steps(chosen, sun.house, to),
        why: [...chosen.flatMap((group) => this.#why(group)), sun.text && T.WHY_SUN_RULE], rule: fill(T.WHY_MAIN_RULE, { solar: this.solar ? T.WHY_MAIN_SOLAR : '' }),
      }),
      start: from, end: addDays(to, -1), past, now: from <= today && today < to, quiet, headline: headline ?? '',
      events: byDay([...stages.map(({ day, period }) => ({ day, text: this.#title(period) })), ...eclipses.map((e) => ({ day: e.day, text: this.#label(e).label }))]
        .sort((a, b) => (a.text < b.text ? -1 : 1))).map(({ day, text }) => `${say.dayMonth(day)} · ${text}`),
      ...(links ? { links: [{ text: T.LINK_TRANSITS, step: 'transits' as const }, ...(this.solar ? [{ text: T.LINK_SOLAR, step: 'solar' as const }] : [])] } : {}),
    };
  }
}

/** date — день усередині року; він же «сьогодні» для минулого й майбутнього часу. zone — пояс відвідувача. */
export function yearReport(view: NatalView, houseSystem: HouseSystem, date: string, place: SolarPlace, lang: Lang, zone = 'UTC'): YearForecast {
  const say = voice(lang);
  const T = say.f.year;
  const data = yearData(view, houseSystem, date, place, zone);
  const story = new YearStory(data, date, zone, say);
  const open = data.months.findIndex(([, to]) => to > date);
  const current = data.months[Math.max(open, 0)]!;
  const { from, to, solar, toneHouse, ruler } = data;
  return {
    title: `${T.TITLE} ${from.slice(0, 4)}–${to.slice(0, 4)}`, period: fill(say.f.solar.PERIOD, { a: say.day(from), b: say.day(to) }), place: place.name, intro: T.INTRO,
    months: data.months.map((month, i) => story.month(month, i === open)), sample: new YearStory(data, date, zone, say, false).month(current, true), start: from, end: to,
    tone: solar && { sign: solar.chart.points.ascendant.sign, house: toneHouse!, ruler: ruler! }, noTime: solar ? '' : T.NO_TIME_NOTE,
  };
}
