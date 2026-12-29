/** «Мій рік · соляр»: тон року, головна сфера, емоційний фокус, планети на кутах і зв'язки з картою народження. */
import { type House, type Lang, cap, fill } from '../../lib/texts.ts';
import { type ChartKey, type Chart, TEN, type Planet } from '../natal/chart.ts';
import { offsetAt } from '../natal/timezones.ts';
import { phaseIndex } from '../natal/unknown-time.ts';
import { byCore, houseAt, houseOfPoint, nextHouse, ruledHouses, signRulers, type CorePoint, type Nature } from '../reading/facts.ts';
import { lowerFirst } from '../reading/map.ts';
import { degrees } from '../reading/say.ts';
import type { Step } from '../reading/types.ts';
import { closeAspects, natalLinks, rulesText, strainOf, withBridge } from './links.ts';
import { Memory } from './memory.ts';
import { type Voice, voice } from './say.ts';
import { type SolarAspect, type SolarPlace, type SolarPoint, type SolarYear, solarChart } from './solar.ts';
import { sceneSentence } from './story.ts';
import type { ForecastItem, ForecastSection, SolarForecast, Tile } from './types.ts';

/** Орб аспектів усередині карти соляра. */
const SOLAR_ORB = 5;
const ANGULAR_HOUSES: House[] = [1, 10, 7, 4];
const ANGULAR_PLANETS = ['mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'] as const;
const isSharp = (point: ChartKey) => point === 'mars' || point === 'saturn';
const isLight = (point: ChartKey): point is 'sun' | 'moon' => point === 'sun' || point === 'moon';
const isAngle = (point: ChartKey): point is 'ascendant' | 'medium_coeli' => point === 'ascendant' || point === 'medium_coeli';

/** Спільні для всіх розділів: карта року, її внутрішні аспекти й пам'ять про сказане. */
class SolarStory {
  readonly T;
  readonly year: SolarYear;
  readonly say: Voice;
  readonly memory = new Memory();
  readonly points: Chart['points'];
  readonly ruler: Planet;
  readonly #inside;

  constructor(year: SolarYear, say: Voice) {
    this.year = year;
    this.say = say;
    this.T = say.f.solar;
    this.points = year.chart.points;
    this.ruler = signRulers(this.points.ascendant.sign)[0];
    this.#inside = closeAspects(year.view, SOLAR_ORB);
  }

  house = (point: CorePoint) => this.points[point].house;
  /** «Марс соляра» / «the solar return Mars». */
  ofYear = (point: CorePoint) => fill(this.T.OF_YEAR, { planet: this.say.short(point) });
  /** З ким точка в аспекті всередині карти соляра. */
  #others = (point: CorePoint) => this.#inside.flatMap(({ a, b, nature }) => (a === point ? [{ other: b, nature }] : b === point ? [{ other: a, nature }] : []));

  /** Зв'язки точки всередині соляра; про кожну пару говоримо один раз. */
  links(point: CorePoint, { lights = false, limit = 4 } = {}): string[] {
    const { T, say, memory } = this;
    const out: string[] = [];
    for (const { other, nature } of this.#others(point)) {
      if (out.length >= limit) break;
      const lead = T.YEAR_LEAD[out.length]!;
      const theme = T.LIGHT_THEME[point];
      if (lights && isLight(other) && theme) {
        if (memory.once('light', point, other)) {
          const text = (other === 'sun' ? T.SUN_HELP : T.MOON_HELP)[this.house(other)];
          out.push(fill(T.LIGHT_LINK[other][nature], { lead, planet: say.mid(point), theme, text }));
        }
        continue;
      }
      const [first, second] = [point, other].sort(byCore) as [CorePoint, CorePoint];
      let text: string | undefined;
      if (isAngle(second)) {
        if (isAngle(first)) continue;
        text = T.PAIR_ANGLE[first][second][nature === 'hard' ? 1 : 0];
      } else if (isLight(point) || !isLight(other)) text = T.PAIR[`${first}:${second}`]?.[nature];
      if (text && memory.once('pair', first, second)) out.push(fill(T.PAIR_LINE, { lead, a: say.mid(point), rel: say.relation(nature, say.withPoint(other)), text }));
    }
    return out;
  }

  retro(point: CorePoint): string[] {
    const text = this.T.RETRO[point];
    return text && this.points[point].retrograde && this.memory.once('retro', point) ? [text] : [];
  }

  /** Планети в тому самому домі, що й світило; ті, що в з'єднанні, буде згадано в аспектах. */
  neighbours(light: 'sun' | 'moon'): string[] {
    const { T, say } = this;
    const close = this.#others(light).filter(({ nature }) => nature === 'conj').map(({ other }) => other);
    const out: string[] = [];
    for (const planet of TEN) {
      if (planet === light || close.includes(planet) || this.house(planet) !== this.house(light) || !this.memory.once('share', planet)) continue;
      out.push(fill(out.length ? T.SHARE_MORE : T.SHARE, {
        light: say.withPoint(light), h: say.nth(this.house(light)), planet: out.length ? say.start(planet) : say.mid(planet), text: T.SHARE_TEXT[planet][this.house(light)],
      }));
    }
    return out;
  }

  /** Інші ролі точки в карті року: зв'язки, доми, чи вона управитель року. */
  otherRoles(point: SolarPoint, nature: Nature): string[] {
    const { T, say, memory } = this;
    if (!memory.once('roles', point) || point === 'ascendant') return [];
    if (point === 'medium_coeli') {
      const [ruler] = signRulers(this.points.medium_coeli.sign);
      const house = this.house(ruler);
      return [fill(T.MC_RULER, { planet: say.mid(ruler), pronoun: say.pronoun(ruler), h: say.nth(house), text: T.MC_RULER_TEXT[house] })];
    }
    const out = [...this.links(point, { lights: true }), ...this.retro(point)];
    const houses = ruledHouses(this.year.view, point).filter(({ house, old }) => !old && house !== 1 && house !== this.house(point)).slice(0, 2)
      .filter(({ house }) => memory.once('year house', String(house)));
    if (houses.length) out.push(fill(T.RULES_YEAR, { lead: T.YEAR_LEAD[Math.min(out.length, 4)]!, planet: say.mid(point), ...rulesText(houses, nature === 'hard' ? 'hard' : 'open', memory, say) }));
    if (point === this.ruler) out.push(fill(out.length ? T.RULER_NOTE : T.RULER_NOTE_ONLY, { planet: say.start(point) }));
    return out.length > 1 ? [fill(memory.pick(T.YEAR_BRIDGE), { planet: say.mid(point) }), ...out] : out;
  }

  /** Обставини карти народження навколо точки, якої торкається соляр. */
  natalSide({ a: point, b: natal, nature }: SolarAspect): string[][] {
    const { T, say, memory, year } = this;
    const L = say.f.links;
    const hits = new Map(year.aspects.filter((x) => x.a === point).map((x) => [x.b, x.nature]));
    const links = natalLinks(year.natal, { natal, nature, sharp: isSharp(point), actorId: point, actor: cap(this.ofYear(point)), hits, when: T.WHEN }, memory, say);
    const strain = strainOf(nature, isSharp(point));
    const more: string[] = [];
    for (const { a: other, b, nature: also } of year.aspects) {
      // про пару «точка соляра + точка карти» говоримо лише в одному з двох пунктів
      if (b !== natal || other === point || memory.said('together', natal, point, other) || !memory.once('together', natal, other)) continue;
      memory.once('together', natal, other, point);
      const kind = strainOf(also, isSharp(other));
      const text = memory.pick((kind === 'open' ? T.SUPPORT : T.CAUTION)[other]);
      more.push(fill(memory.pickLink(L.MULTI[`${strain}:${kind}`], L.MULTI_MORE), {
        q: T.MULTI_LEAD[Math.min(more.length, 2)] + this.ofYear(other), rel: say.relation(also, L.NATAL_WITH[natal]), text, Text: cap(text),
      }));
    }
    return withBridge(T.NATAL_BRIDGE, natal, links, more, memory, say);
  }

  /** Роль точки карти: краще та, що не повторює слів висновку. */
  #facet(point: SolarPoint, natal: CorePoint, effect: string): string {
    const { T, say, memory } = this;
    const all = say.f.transits.FACET[natal];
    const own = T.FACET[`${natal}:${point}`] ?? all[(T.FACET_LIKE[point] ?? point) as keyof typeof all];
    const options = [own, ...Object.values(all).filter((text) => text !== own)];
    const said = say.stems(effect);
    const fresh = options.filter((text) => say.stems(text).isDisjointFrom(said));
    return memory.pick(fresh.length ? fresh : options);
  }

  aspect({ a: point, b: natal, nature }: SolarAspect): string {
    const { T, say, memory, points } = this;
    const again = !memory.once('source', point);
    const house = isAngle(point) ? null : this.house(point);
    const h = house ? say.nth(house) : '';
    const { sign } = points[point];
    const parts: string[] = [];
    let start = fill(T.START[nature], { planet: this.ofYear(point) });
    if (again) start = isAngle(point) ? T.SOURCE_AGAIN_ANGLE[point] : fill(T.SOURCE_AGAIN, { planet: say.short(point), rel: say.who(point), h });
    else if (isAngle(point)) parts.push(fill(T.SOURCE_ANGLE[point], { loc: say.loc[sign], style: T.SIGN_STYLE[sign] }));
    else parts.push(fill(T.SOURCE, { planet: say.mid(point), h, text: T.SOURCE_TEXT[point][house!] }));
    const effect = T.EFFECT[natal][nature];
    parts.push(say.linkFacet(`${start} ${say.related(nature, say.f.links.NATAL_WITH[natal])}`, natal, this.#facet(point, natal, effect), point));
    parts.push(fill(T.RESULT, { cause: memory.pick([T.CAUSE[point][nature], T.CAUSE_MORE[point][nature]]), effect }));
    parts.push(sceneSentence(this.year.natal, natal, nature, house, memory, say));
    return parts.filter(Boolean).join(' ');
  }

  aspectEnd({ a: point, b: natal, nature }: SolarAspect): string {
    const { T, memory } = this;
    const hard = nature === 'hard';
    if (!isAngle(point)) {
      const text = T.PRACTICE[point][this.house(point)][hard ? 1 : 0]!;
      if (memory.once('practice', text)) return text;
    }
    return memory.pickLink(T.PRACTICE_NATAL[natal][hard ? 'hard' : 'open'], '');
  }

  /** «12°34′ Лев, 3-й дім соляра». */
  where(point: CorePoint): string {
    const house = isAngle(point) ? '' : fill(this.T.WHY_HOUSE, { h: this.say.nth(this.house(point)) });
    return `${fill(this.T.LABEL, { planet: this.say.short(point) })}: ${this.say.why.place(this.points[point], house)}`;
  }

  inChart = (point: CorePoint) => this.say.why.point(this.year.natal, point, fill(this.say.f.transits.IN_CHART, { name: this.say.short(point) }));

  /** Пункт: головні абзаци, обставини (лише в повному вигляді) й завершення. */
  item({ main, extras = [], end = '', ...rest }: Pick<ForecastItem, 'key' | 'title'> & Partial<Omit<ForecastItem, 'why'>> & {
    main: string[]; extras?: string[][]; end?: string; steps: Step[]; why: (string | undefined)[];
  }): ForecastItem {
    const { say } = this;
    const more = extras.filter((x) => x.length).map((x) => x.join(' '));
    const { key, title, rule, steps, why, ...data } = rest;
    return {
      ...say.item({
        key, title: say.smooth(`${title}.`).slice(0, -1), paragraphs: [...main, ...more, ...(end ? [end] : [])].map(say.tidy),
        modes: [...main.map(() => '' as const), ...more.map(() => 'full' as const), ...(end ? ['' as const] : [])], steps, why, ...(rule ? { rule } : {}),
      }), ...data,
    };
  }
}

function toneItem(s: SolarStory, moment: string): ForecastItem {
  const { T, say, year, points, ruler } = s;
  const { sign, longitude } = points.ascendant;
  const old = signRulers(sign)[1];
  const natalHouse = houseAt(year.natal, longitude)!;
  const house = s.house(ruler);
  const { text, step } = T.YEAR_RULER_HOUSE[house];
  let ruled = fill(T.RULER, { planet: say.mid(ruler), pronoun: say.pronoun(ruler), sign: T.SIGN_INST[sign], loc: say.loc[points[ruler].sign], h: say.nth(house), text });
  if (old !== ruler) {
    const second = s.house(old);
    ruled += ` ${fill(second === house ? T.TRAD_SAME : T.TRAD, {
      planet: say.mid(old), pronoun: say.pronoun(old), loc: say.loc[points[old].sign], h: say.nth(second),
      text: second === house ? T.TRAD_SAME_TEXT[house] : T.YEAR_RULER_HOUSE[second].text,
    })}`;
  }
  const found = year.aspects.filter(({ a }) => a === ruler);
  if (found.length) {
    const groups = (['soft', 'conj', 'hard'] as const).map((nature) => ({ nature, points: found.filter((x) => x.nature === nature).map(({ b }) => b) })).filter((g) => g.points.length);
    ruled += ` ${fill(T.TONE_LINKS, {
      planet: say.short(ruler), links: groups.map((g) => say.relationToAll(g.nature, g.points)).join(T.LINKS_AND), text: T.TONE_LINKS_TEXT[groups.length > 1 ? 'mixed' : groups[0]!.nature],
    })}`;
  }
  const h = say.nth(natalHouse);
  return s.item({
    key: 'tone', title: fill(T.TONE_TITLE, { loc: say.loc[sign], h }),
    main: [`${T.ASC_SIGN[sign]} ${fill(T.TONE_HOUSE, { h, text: T.ASC_NATAL_HOUSE[natalHouse] })}`, ruled],
    extras: [[...(isLight(ruler) ? [] : s.links(ruler, { lights: true })), ...s.retro(ruler)]], end: T.TONE_END[house],
    steps: house === natalHouse ? [[fill(T.STEP_TONE_BOTH, { h }), fill(T.TONE_BOTH, { step: lowerFirst(step) })]]
      : [[fill(T.STEP_RULER, { h: say.nth(house) }), step], [fill(T.STEP_TONE_HOUSE, { h }), T.TONE_HOUSE_STEP[natalHouse]]],
    why: [
      moment, `${fill(T.LABEL, { planet: say.short('ascendant') })}: ${say.why.place(points.ascendant, fill(T.WHY_NATAL_HOUSE, { h }))}`,
      say.why.cusp(year.natal, natalHouse), say.why.cusp(year.natal, nextHouse(natalHouse)), say.why.ruler(sign, ruler), s.where(ruler),
    ],
    rule: T.RULE_TONE, house: natalHouse, planet: ruler,
  });
}

function sunItem(s: SolarStory): ForecastItem {
  const { T, say, year } = s;
  const house = s.house('sun');
  const natal = houseOfPoint(year.natal, 'sun')!;
  const h = say.nth(house);
  const base = fill(natal === house ? T.SUN_BASE_SAME : T.SUN_BASE, { natal: say.nth(natal), h, habit: T.SUN_HABIT[natal], Use: cap(T.SUN_USE[house]) });
  return s.item({
    key: 'sun', title: fill(T.STEP_SUN, { h }), main: [`${T.SUN_HOUSE[house]} ${base}`], extras: [s.neighbours('sun'), s.links('sun', { limit: 5 })],
    steps: [[fill(T.STEP_SUN, { h }), T.SUN_STEP[house]]], why: [s.where('sun'), s.inChart('sun')], house,
  });
}

function moonItems(s: SolarStory): ForecastItem[] {
  const { T, say, points, year } = s;
  const { sign, house } = points.moon;
  const [inSign, inHouse] = [fill(T.STEP_MOON_SIGN, { loc: say.loc[sign] }), fill(T.STEP_MOON_HOUSE, { h: say.nth(house) })];
  const angle = (points.moon.longitude - points.sun.longitude + 360) % 360;
  const phase = T.SR_PHASE[phaseIndex(year.chart)]!;
  return [
    s.item({ key: 'moon-sign', title: inSign, main: [T.MOON_SIGN[sign]], steps: [[inSign, T.MOON_SIGN_STEP[sign]]], why: [s.where('moon')] }),
    s.item({
      key: 'moon-house', title: inHouse, main: [T.MOON_HOUSE[house]], extras: [s.neighbours('moon'), s.links('moon', { limit: 5 })],
      steps: [[inHouse, T.MOON_STEP[house]]], why: [s.where('moon')], house,
    }),
    s.item({
      key: 'phase', title: fill(T.SR_PHASE_TITLE, { name: phase.name }), main: [`${fill(T.SR_PHASE_LINE, { angle: angle.toFixed(0) })} ${phase.text}`],
      steps: [[T.STEP_PHASE, phase.step]], why: [s.where('sun'), s.where('moon'), fill(T.WHY_ANGLE, { deg: degrees(angle), tenths: say.tenths(angle) })], rule: T.RULE_PHASE,
    }),
  ];
}

function angleItems(s: SolarStory): ForecastItem[] {
  const { T, say, points, year } = s;
  return ANGULAR_HOUSES.flatMap((house) => ANGULAR_PLANETS.filter((planet) => s.house(planet) === house).map((planet) => {
    const { sign } = points[planet];
    const names = { planet: say.short(planet), h: say.nth(house), loc: say.loc[sign] };
    return s.item({
      key: `angle-${planet}`, title: fill(T.ANGULAR_TITLE, names),
      main: [`${T.ANGULAR[planet][house as 1]} ${fill(T.ANGULAR_STYLE[planet], { Loc: cap(say.loc[sign]), style: T.SIGN_STYLE[sign] })}`],
      extras: [[...s.links(planet), ...s.retro(planet)]], end: T.ANGULAR_END[planet][house as 1], steps: [[fill(T.STEP_ANGULAR, names), T.ANGULAR_STEP[planet]]],
      why: [s.where(planet), ...[house, nextHouse(house)].map((n) => say.why.cusp(year.view, n) + T.WHY_CUSP)], rule: T.RULE_ANGLE, planet, house,
    });
  }));
}

function natalItems(s: SolarStory): ForecastItem[] {
  const { T, say, year } = s;
  const used = new Set<string>();
  return year.aspects.map((x) => {
    const { a: point, b: natal, aspect, nature, orb } = x;
    const names = { planet: say.short(point), natal: say.short(natal), aspect: say.aspectName(aspect) };
    const kind = nature === 'hard' ? 'hard' : 'open';
    const options = [T.SR_STEP[point][nature], ...[T.SPARE_STEP[point][nature], T.NATAL_STEP[natal][kind], T.NATAL_SPARE[natal][kind]].map((text) => `${text}.`)];
    const step = options.find((text) => !used.has(text)) ?? options.at(-1)!;
    used.add(step);
    return s.item({
      key: `solar-${point}-${aspect}-${natal}`, title: fill(T.ASPECT_TITLE, names), position: fill(T.ORB, { orb: say.tenths(orb) }),
      main: [s.aspect(x)], extras: [s.otherRoles(point, nature), ...s.natalSide(x)], end: s.aspectEnd(x), steps: [[T.STEP_MAIN, step]],
      why: [s.where(point), s.inChart(natal), fill(T.WHY_ASPECT, { planet: fill(T.LABEL, { planet: say.short(point) }), aspect: names.aspect, point: names.natal, orb: say.why.orb(orb) })],
      rule: T.RULE_ASPECT, planet: point, point: natal, aspect, nature,
    });
  });
}

export function solarReport(natal: Chart, date: string, place: SolarPlace, lang: Lang): SolarForecast {
  const say = voice(lang);
  const T = say.f.solar;
  const year = solarChart(natal, date, place);
  const local = (utc: number) => new Date(utc + offsetAt(place.zone, utc / 1000) * 1000).toISOString();
  const [from, to] = [local(year.start), local(year.end)];
  const [start, end] = [from.slice(0, 10), to.slice(0, 10)];
  const moment = fill(T.MOMENT, { day: say.day(start), time: from.slice(11, 16), place: place.name });

  const story = new SolarStory(year, say);
  // спершу найважливіше для карти: що вже сказано там, не повторюється в тоні року
  const sun = [sunItem(story)];
  const moon = moonItems(story);
  const aspects = natalItems(story);
  const angles = angleItems(story);
  const tone = [toneItem(story, moment)];
  const sections: ForecastSection[] = [
    { key: 'tone', title: T.YEAR_TONE_TITLE, intro: T.YEAR_TONE_INTRO, items: tone },
    { key: 'sun', title: T.SUN_TITLE, intro: T.SUN_INTRO, items: sun },
    { key: 'moon', title: T.MOON_TITLE, intro: T.MOON_INTRO, items: moon },
    { key: 'angles', title: T.ANGLES_TITLE, intro: T.ANGLES_INTRO, items: angles, empty: T.ANGLES_NONE },
    { key: 'natal', title: T.NATAL_TITLE, intro: T.NATAL_INTRO, items: aspects, empty: T.NATAL_NONE },
  ];
  const { ascendant, sun: light, moon: mood } = year.chart.points;
  const values = [say.nom[ascendant.sign], fill(T.HOUSE, { h: say.nth(light.house) }), say.nom[mood.sign], String(aspects.length)];
  return {
    title: fill(T.TITLE, { a: start.slice(0, 4), b: end.slice(0, 4) }), summary: T.SOLAR_SUMMARY, period: fill(T.PERIOD, { a: say.day(start), b: say.day(end) }),
    start, end, moment, placeNote: T.SOLAR_PLACE, chart: year.chart, sections,
    glance: values.map((text, i): Tile => ({ label: T.GLANCE[i]!, text, section: ['tone', 'sun', 'moon', 'natal'][i]! })),
  };
}
