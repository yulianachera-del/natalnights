/** Англійські тексти прогнозів. Українські (uk.ts) зведено до тих самих назв і підстановок. */
import base from '../../texts/en/base.json' with { type: 'json' };
import links from '../../texts/en/links.json' with { type: 'json' };
import month from '../../texts/en/month.json' with { type: 'json' };
import progressions from '../../texts/en/progressions.json' with { type: 'json' };
import retro from '../../texts/en/retro.json' with { type: 'json' };
import sky from '../../texts/en/sky.json' with { type: 'json' };
import solar from '../../texts/en/solar.json' with { type: 'json' };
import solarArt from '../../texts/en/solar_art.json' with { type: 'json' };
import solarMore from '../../texts/en/solar_more.json' with { type: 'json' };
import today from '../../texts/en/today.json' with { type: 'json' };
import transits from '../../texts/en/transits.json' with { type: 'json' };
import scenes from '../../texts/en/transits_scenes.json' with { type: 'json' };
import steps from '../../texts/en/transits_steps.json' with { type: 'json' };
import ties from '../../texts/en/transits_ties.json' with { type: 'json' };
import year from '../../texts/en/year.json' with { type: 'json' };
import { type AspectKey, type House, cap, fill, texts } from '../../lib/texts.ts';
import { words } from '../../lib/words.ts';
import type { ChartKey } from '../natal/chart.ts';
import type { CorePoint, Nature } from '../reading/facts.ts';
import { dictionary as reading } from '../reading/en.ts';
import { joinLast, lowerKeys, mapValues } from '../reading/map.ts';
import { monthDictionary } from './month-texts.ts';
import { progressionDictionary } from './progression-texts.ts';
import { retroDictionary } from './retro-texts.ts';
import { solarDictionary } from './solar-texts.ts';
import { yearDictionary } from './year-texts.ts';

const { POINT, NAME } = reading.lines;
const { ACTOR_NOW, ACTOR_PART, WHEN, SPAN, SUPPORT, CAUTION, ...linkTexts } = links;
const { ordinal: nth } = words('en');
const MAX_WORDS = 26;
const count = (text: string) => text.split(/\s+/).length;
const caps = (texts: string[]) => texts.map(cap);
/** Сцену до вступу додає leadTo: в українській між ними буває кома. */
const withoutScene = (text: string) => text.replace(' {scene}', '');

const SIGN = texts('en').sign.nom;
const intoNew = (text: string) => text.replace('into {next_acc}', '{new}');
const withArticle = (phrase: string) => `${/^[aeiou]/i.test(phrase) ? 'an' : 'a'} ${phrase}`;
/** Аспект і роль точки в шаблонах місяця: готовий зворот складає TOUCH. */
const TOUCHES = '{verb}, {which} {role}';
const TIP = 'In practice: ';
const advice = (text: string) => {
  const body = cap(text.replace(TIP, '').trim());
  return /[.!?]$/.test(body) ? body : `${body}.`;
};

export const dictionary = {
  links: { ...linkTexts, THIS: 'this ', NATAL_WITH: ties.NATAL, NATAL_ACC: ties.NATAL },
  transits: {
    ...transits, ...ties, SCENE: scenes.SCENE, MOTION: lowerKeys(transits.MOTION), WHERE: ties.WHERE.map(withoutScene), WHERE_SAME: withoutScene(ties.WHERE_SAME),
    NEAR_POINT_STEP: mapValues(steps.NEAR, (houses) => mapValues(houses, caps)), ANGLE_STEP: mapValues(steps.ANGLE, (all) => mapValues(all, caps)),
    HOUSE_STEP: mapValues(steps.HOUSE, (all) => mapValues(all, caps)),
    ACTOR_NOW, ACTOR_PART, WHEN, SPAN, SUPPORT, CAUTION,
    IN_CHART: '{name} in your chart', WHY_FROM: 'from {a}', WHY_TO: 'to {b}',
    TRANSIT_STEP: mapValues(transits.TRANSIT_STEP, (steps) => mapValues(steps, caps)), TRANSIT_STEP_SPARE: mapValues(transits.TRANSIT_STEP_SPARE, caps),
  },
  solar: {
    ...solarArt, ...solarMore, ...solar, ...solarDictionary(solar, solarArt, solarMore, TIP, advice), SIGN_STYLE: base.SIGN_STYLE,
    TITLE: 'Solar return {a}–{b}', PERIOD: 'from {a} to {b}', HOUSE: '{h} house', ORB: 'Orb {orb}°.',
    MOMENT: 'The Sun returns to its place in your chart on {day} at {time} local time (city: {place}).',
    OF_YEAR: 'the solar return {planet}', LABEL: 'Solar return {planet}', ASPECT_TITLE: 'Solar return {planet} → {natal}: {aspect}', WHEN: 'this year',
    START: { soft: 'At the same time {planet} is', conj: 'At the same time {planet} is', hard: 'However, {planet} is' } satisfies Record<Nature, string>,
    LINKS_AND: ', and at the same time ',
    GLANCE: ['Solar return Ascendant', 'Solar return Sun', 'Solar return Moon', 'Aspects to your chart'],
    WHY_HOUSE: ', {h} house of the solar return', WHY_NATAL_HOUSE: ', {h} house of your chart', WHY_CUSP: ' (solar return)',
    WHY_ANGLE: 'Angle from the Sun to the Moon: {deg}', WHY_ASPECT: '{planet} — {aspect} — {point} of your chart, orb {orb}',
    RULE_TONE: 'the solar return Ascendant sets the tone of the year; the ruler of its sign is the ruler of the year; the house of your chart is found from the cusps of your birth chart',
    RULE_PHASE: 'the phase is the angle from the Sun to the Moon of the solar return, 8 phases of 45°',
    RULE_ANGLE: 'a planet on an angle of the year stands in the 1st, 4th, 7th or 10th house of the solar return',
    RULE_ASPECT: 'aspects of the solar return planets and angles to your chart, with an orb of up to 3°',
  },
  month: {
    ...month, ...monthDictionary(month, (aspect, point) => {
      const angle = point === 'ascendant' || point === 'medium_coeli';
      const short = fill(month.VERB[aspect === 'conjunction' && angle ? 'conjunction_angle' : aspect as keyof typeof month.VERB], { point: month.POINT[point] });
      return { short, full: `${short}, ${angle ? month.WHICH[point] : 'which shows'} ${month.POINT_ROLE[point]}` };
    }, cap),
    AGAIN: month.AGAIN.replace('{verb}', '{touch}'), SENTENCE_ASPECT: month.SENTENCE_ASPECT.replace(TOUCHES, '{touch}'),
    SENTENCE_ASPECT_SAME: month.SENTENCE_ASPECT_SAME.replace(TOUCHES, '{touch}'), MARS_STEP: mapValues(month.MARS_STEP, caps),
    NOTIME_NEW_STEP: cap(month.NOTIME_NEW_STEP), NOTIME_FULL_STEP: cap(month.NOTIME_FULL_STEP), SHORT_DAY: '{day}',
    STATION: mapValues(month.STATION_MEANING, (meaning, key) => {
      const planet = NAME[key];
      const turn = (title: string, template: string) => {
        const [text, where] = template.split(" It's moving") as [string, string];
        return { title: fill(title, { planet }), text: fill(text, { planet, meaning }), where: `It's moving${where}` };
      };
      return { retro: turn(month.STATION_TITLE.retro, month.STATION_RETRO), direct: turn(month.STATION_TITLE.direct, month.STATION_DIRECT) };
    }),
  },
  year: {
    ...year, ...yearDictionary(year, (kind, type) => {
      const label = `${type} ${year.ECL_KIND[kind]} eclipse`;
      return { label, name: withArticle(label) };
    }, cap),
    AGAIN: 'again ', NATAL_ACC: year.NATAL, NATAL_INST: year.NATAL, NATAL_GEN: year.NATAL, NATAL_INST_MANY: year.NATAL_MANY, INST: year.NAME, GEN: mapValues(year.RESULT, (_, planet) => year.NAME[planet]), MONTHS_LOC: year.MONTHS,
    VERB: mapValues(year.VERB, (tenses) => tenses.map((text) => text.replace('{obj}', '{acc}'))),
    SOLAR_INST: { ...year.NAME, ...year.SOLAR_POINT_NAME },
    LINK_BOTH_HARD: year.LINK_BOTH_HARD.replace('{subject} {be}', '{names}').replace('{SP}', '{SP_inst}'),
    PAIR_NEXT: mapValues(year.PAIR_OBJ, (before) => mapValues(year.NATAL, (natal) => before + natal)),
    BOTH_FACT: year.BOTH_FACT.map((text) => text.replace('{point}', '{gen}')), BOTH_PREV: year.BOTH_PREV.replace('{Planet}', '{Planet_gen}'),
    ALSO_ECLIPSE: year.ALSO_ECLIPSE.replace('{type} {kind} eclipse', '{label}'), WHY_COMPUTER_TIME: "{when}, your computer's time", WHY_ECLIPSE: '{kind} eclipse ({type}): {when}, {pos}',
  },
  retro: {
    ...retroDictionary(retro, 'it'),
    PAGE_NOTE: "Stations and shadow dates are the exact moments calculated by the library, in your computer's time zone.",
  },
  sky: {
    ...sky, TITLE_SKY: 'Sky today', TITLE_DAY: 'Your day', TITLE_MOON: 'Moon calendar',
    SUB_SKY: 'Moon, Sun and planets', SUB_DAY: 'the main transit to your chart', SUB_DAY_NONE: "appears once you've made your chart",
    MOON: 'Moon {loc}', SUN: 'Sun {loc}', MOON_IN_HOUSE: 'In your chart, today the Moon is passing through the **{h} house**: {topic}.', MOON_HOUSE: ' · your {h} house', SHORT_DAY: '{month} {day}',
    RETRO: '℞ **Retrograde:** {names}. Their themes are worth reviewing and finishing rather than starting from scratch.', RETRO_NONE: '℞ No planets are retrograde today.',
    DAY: '**{title}** (orb {orb}°)', DAY_NONE: 'Make your chart, and the closest transit of the day to it will appear here.',
    DAY_QUIET: 'Today the slow planets (Mars to Pluto) form no close aspects to your chart: a quiet day without vivid transits.',
  },
  today,
  progressions: {
    ...progressions, ...progressionDictionary(progressions, { your: 'your', go: 'moved', back: 'moved back' }),
    FULL_TITLE: `${progressions.TITLE} for {day}`, PROG_MOON: 'progressed Moon', OR: ' or ', ELEMENT_LOC: lowerKeys(progressions.ELEMENT_LOC),
    SIGN_INST: SIGN, SIGN_FROM: mapValues(SIGN, (name) => `from ${name}`), SIGN_TO: mapValues(SIGN, (name) => `into ${name}`),
    MOON_SIGN_FACT: intoNew(progressions.MOON_SIGN_FACT), MOON_SIGN_FACT_BIRTH: intoNew(progressions.MOON_SIGN_FACT_BIRTH),
    NO_CHANGE: [fill(progressions.NO_CHANGE, { it: 'it', moves: 'moves' }), fill(progressions.NO_CHANGE, { it: 'they', moves: 'move' })],
  },
};

export const grammar = {
  sentences: (text: string) => text.trim().split(/(?<=[.!?”])\s+(?=[A-Z“])/).filter(Boolean),
  /** Довгі складені речення й милозвучність: потрібно лише українській. */
  tidy: (text: string) => text,
  /** Перше речення тлумачення («Марс у…: приплив енергії») без повтору аспекту й решта тексту. */
  core(text: string, _key: string): { first: string; rest: string; whole: boolean } {
    const first = grammar.sentences(text)[0]!;
    const at = first.indexOf(': ');
    return { first: at < 0 ? first : fill(ties.RESULT, { text: first.slice(at + 2).trim() }), rest: text.slice(first.length).trim(), whole: at < 0 };
  },
  /** «this support helps most when you decide for yourself where to start» */
  leadTo: (lead: string, scene: string) => `${lead} ${scene}`,
  /** «is in harmony with the Sun»; назва — у формі для цього звороту. */
  relation: (nature: Nature, name: string) => `${links.PAIR_REL[nature]} ${name}`,
  /** Те саме після дієслова: «in harmony with the Sun». */
  related: (nature: Nature, name: string) => `${solarMore.PAIR_REL[nature]} ${name}`,
  /** «in harmony with your Sun and Mars»: кілька точок карти разом. */
  relationToAll: (nature: Nature, points: CorePoint[]) => `${solarMore.PAIR_REL[nature]} your ${joinLast(points.map((p) => NAME[p]), ' and ')}`,
  withPoint: (point: CorePoint): string => POINT[point],
  /** «both the Sun and your natal Mars»: «your natal» — лише коли та сама планета є й на небі. */
  accusative: (point: CorePoint, actor?: ChartKey) => (point === actor ? ties.NATAL[point] : POINT[point]),
  /** Аспект разом із роллю точки; задовге речення ділиться на два. */
  linkFacet(link: string, point: CorePoint, facet: string, actor?: ChartKey) {
    const whole = `${link}, ${point === 'ascendant' || point === 'medium_coeli' ? ties.WHICH[point] : 'which'} ${facet}.`;
    if (count(whole) <= MAX_WORDS) return whole;
    return `${link}. ${point === actor ? fill(ties.OWNER_SAME, { planet: NAME[point] }) : ties.OWNER[point]} ${facet}.`;
  },
  /** Займенники планети: «воно», «яке»; англійським текстам вони не потрібні. */
  pronoun: (_point: CorePoint) => 'it',
  who: (_point: CorePoint) => 'which',
  ruledHouses(rules: { house: number; old: boolean }[]) {
    const [one, two] = rules.map(({ house }) => nth(house));
    return {
      houses: !two ? `the ${one} house` : rules[1]!.old && !rules[0]!.old ? `the ${one} house${links.RULES_TRAD}the ${two}` : `the ${one} and ${two} houses`,
      rules: rules[0]!.old ? 'traditionally rules' : 'rules',
    };
  },
  /** Два дні того самого року: a — «March 5», b — «12, 2027», якщо й місяць той самий. */
  joinDays: (a: string, b: string, sameMonth: boolean) => ({ a: a.split(',')[0]!, b: sameMonth ? b.split(' ').slice(1).join(' ') : b }),
  /** «March 5 and 7», «March 5–31», «March 30 and April 2». */
  dayPair(a: string, b: string, sameMonth: boolean, how: 'and' | 'range') {
    const [first, second] = [a.split(',')[0]!, b.split(',')[0]!];
    const last = sameMonth ? second.split(' ')[1]! : second;
    return `${first}${how === 'and' ? ' and ' : sameMonth ? '–' : ' – '}${last}`;
  },
  /** «your Sun and Mars are» */
  andAre: (points: CorePoint[]) => `your ${joinLast(points.map((p) => NAME[p]), ' and ')} ${points.length > 1 ? 'are' : 'is'}`,
  /** «an exact square to your natal Sun»; loose — аспект, який точним не став. */
  nearTarget: (list: { aspect: AspectKey; natal: string }[], loose: boolean) => list.map(({ aspect, natal }) => {
    const item = `${year.ASPECT_TO[aspect as keyof typeof year.ASPECT_TO]} ${natal}`;
    return loose ? withArticle(item) : `an exact ${item}`;
  }).join(' and '),
  withoutHouse: (template: string) => template.replace(' (your {h} house)', '').replace(' in your {h} house', ''),
  /** Вступ до висновку: «So» не стоїть поруч з іншим «so». */
  yearLead(leads: string[], result: string, before: string, pick: (options: string[]) => string) {
    const said = /\bso\b/i.test(result) || /\bso\b/i.test(before.split('. ').at(-1)!);
    return pick(leads.filter((lead) => !(lead === 'So' && said)));
  },
  /** Основи слів довших за чотири букви: щоб не повторювати їх у сусідніх реченнях. */
  stems: (text: string) => new Set((text.toLowerCase().match(/[\p{L}'ʼ]+/gu) ?? []).filter((word) => word.length > 4).map((word) => word.slice(0, 6))),
  /** «1st, 2nd and 3rd» */
  houseRow: (houses: House[]) => joinLast(houses.map(nth), ' and '),
  age: (years: number) => `age ${years}`,
  daysAfter: (days: number) => fill(progressions.DAYS_AFTER, { days: days === 1 ? 'one day' : `${days} days` }),
  counted: (n: number, what: 'transit' | 'period') => `${n} ${transits.COUNT[what][n === 1 ? 0 : 1]}`,
};
