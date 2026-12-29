/** Українські тексти прогнозів, зведені до назв і підстановок з en.ts, щоб складав їх один код. */
import baseArt from '../../texts/uk/base_art.json' with { type: 'json' };
import core from '../../texts/uk/core.json' with { type: 'json' };
import month from '../../texts/uk/month.json' with { type: 'json' };
import notime from '../../texts/uk/notime.json' with { type: 'json' };
import progressions from '../../texts/uk/progressions.json' with { type: 'json' };
import retro from '../../texts/uk/retro.json' with { type: 'json' };
import sky from '../../texts/uk/sky.json' with { type: 'json' };
import solar from '../../texts/uk/solar.json' with { type: 'json' };
import solarArt from '../../texts/uk/solar_art.json' with { type: 'json' };
import more from '../../texts/uk/solar_more.json' with { type: 'json' };
import today from '../../texts/uk/today.json' with { type: 'json' };
import transits from '../../texts/uk/transits.json' with { type: 'json' };
import art from '../../texts/uk/transits_art.json' with { type: 'json' };
import scenes from '../../texts/uk/transits_scenes.json' with { type: 'json' };
import steps from '../../texts/uk/transits_steps.json' with { type: 'json' };
import ties from '../../texts/uk/transits_ties.json' with { type: 'json' };
import year from '../../texts/uk/year.json' with { type: 'json' };
import { type AspectKey, type House, cap, fill, plural } from '../../lib/texts.ts';
import { words } from '../../lib/words.ts';
import type { ChartKey } from '../natal/chart.ts';
import type { CorePoint, Nature } from '../reading/facts.ts';
import { joinLast, lowerFirst, lowerKeys, mapValues } from '../reading/map.ts';
import { advice, dictionary as reading } from '../reading/uk.ts';
import { monthDictionary } from './month-texts.ts';
import { progressionDictionary } from './progression-texts.ts';
import { retroDictionary } from './retro-texts.ts';
import { solarDictionary } from './solar-texts.ts';
import { yearDictionary } from './year-texts.ts';

const { NAME } = reading.lines;
const { smooth } = words('uk');
const NATAL_ACC = mapValues(ties.NATAL_INST, (_, point) => (more.NATAL_ACC as Record<string, string>)[point] ?? `ваш натальний ${NAME[point]}`);

/** Речення довше за MAX_WORDS слів ділиться по сполучнику, якщо обидві частини не коротші за MIN_PART. */
const MAX_WORDS = 20;
const MIN_PART = 5;
/** Два «тож» або «тому» в реченні такої довжини — теж привід його поділити. */
const TWO_REASONS = 14;
const count = (text: string) => text.match(/[\p{L}\p{N}_'’ʼ-]+/gu)?.length ?? 0;
const THEN = /, тому (?!(?:що|як|хто)(?![\p{L}\p{N}_]))/gu;
const BREAKS = [['; ', ''], [', тож ', 'Тож '], [', тому ', 'Тому '], [', зате ', 'Зате ']] as const;

function split(sentence: string): string[] {
  const n = count(sentence);
  const thens = [...sentence.matchAll(THEN)];
  const reasons = Number(sentence.trimStart().startsWith('Тож ')) + sentence.split(', тож ').length - 1 + thens.length;
  if (reasons >= 2 && n >= TWO_REASONS) {
    for (const m of thens.toReversed()) {
      const [left, right] = [sentence.slice(0, m.index), sentence.slice(m.index + m[0].length)];
      if (Math.min(count(left), count(right)) >= MIN_PART) return [...split(`${left}.`), ...split(`Тому ${right}`)];
    }
  }
  if (n <= MAX_WORDS) return [sentence];
  const balanced = (text: string) => text.split('«').length === text.split('»').length && text.split('(').length === text.split(')').length;
  const options = BREAKS.flatMap(([mark, lead]) => sentence.split(mark).slice(1).map((_, i) => {
    const left = sentence.split(mark).slice(0, i + 1).join(mark);
    return { mark, lead, left, right: sentence.slice(left.length + mark.length) };
  })).filter(({ mark, lead, left, right }) => Math.min(count(left), count(right)) >= MIN_PART && balanced(left)
    && !(mark === ', тому ' && /^(?:що|як|хто)(?![\p{L}\p{N}_])/u.test(right)) && !(lead && /^(?:Коли|Якщо|Хоча|Щоб)(?![\p{L}\p{N}_])/u.test(left.trimStart())))
    .map((x) => ({ ...x, gap: Math.abs(count(x.left) - count(x.right)) }));
  if (!options.length) return [sentence];
  const { lead, left, right } = options.reduce((best, x) => (x.gap < best.gap ? x : best));
  return [...split(`${left}.`), ...split(lead ? lead + right : cap(right))];
}

const withoutScene = (text: string) => text.replace('{scene}', '');

/** Наближення: назву аспекту з точкою складає nearTarget. */
const toTarget = (text: string) => text.replace('{aspect} з {inst}', '{target}');

const { TILE_TABS: _, ...progressionTexts } = progressions;

export const dictionary = {
  links: {
    ...more, BRIDGE: ties.BRIDGE, THIS: 'це ', NATAL_WITH: ties.NATAL_INST, NATAL_ACC,
  },
  transits: {
    ...transits, ...ties, SCENE: scenes.SCENE, MOTION: lowerKeys(transits.MOTION), WHERE: ties.WHERE.map(withoutScene), WHERE_SAME: withoutScene(ties.WHERE_SAME),
    NEAR_POINT_STEP: steps.NEAR, ANGLE_STEP: steps.ANGLE, HOUSE_STEP: steps.HOUSE,
    NATAL: ties.NATAL_INST, ASPECT_EXACT: ties.ASPECT_ACC, ASPECT_NO: ties.ASPECT_GEN,
    STEP_MAIN: art.STEP_MAIN, STEP_NEAR: art.STEP_NEAR, SEE_TODAY: art.SEE_TODAY, SEE_TODAY_LINK: '«Небо на обрану дату»', HOUSE_NOW_TITLE: art.HOUSE_NOW_TITLE,
    RETRO_MARK: ' (ретроградний)', NOW_ORB: 'Зараз орбіс {orb}°', NOW_MOTION: ', аспект {motion}.',
    PERIOD_BOTH: 'Діє з {a} до {b}.', PERIOD_END: 'Діє вже понад рік і триває до {b}.', PERIOD_START: 'Діє з {a} і триває понад рік від обраної дати.',
    ALL_PERIOD: art.ALL_PERIOD, PERIOD_EXACT: ' Точно — {dates}.', PERIOD_NEAR: ` ${cap(transits.NEAR_EXACT)} {d} (до {orb}°).`,
    NOTIME_NOTE: notime.TRANSITS_NOTE, NOTIME_HOUSES: notime.HOUSES_NOW, NOTIME_LINKS: ['«Небо на обрану дату»', '«Найближчі 12 місяців»'],
    GLANCE_NOW: 'Діє на обрану дату', GLANCE_NEXT: 'Найближчий точний аспект', GLANCE_SLOW: 'Повільні планети за 12 місяців',
    IN_CHART: '{name} у вашій карті',
    WHY_SKY: '{planet} у небі {day} (полудень за всесвітнім часом): {pos}', WHY_SKY_ONLY: '{planet} у небі: {pos}', WHY_HOUSE: ', {h}-й дім вашої карти',
    WHY_ASPECT: '{planet} неба — {aspect} — {point} карти, орбіс {orb}', WHY_EXACT: 'Точний аспект: {d}, орбіс {orb}', WHY_NEAREST: 'Найближче: {d}, орбіс {orb}',
    WHY_SPAN: 'В орбісі 3°: {span}', WHY_FROM: 'з {a}', WHY_TO: 'до {b}',
    WHY_RULE: 'транзит діє, поки кут між планетою неба й точкою карти відрізняється від точного не більше ніж на 3°; точна дата — коли різниця найменша',
    WHY_HOUSE_RULE: 'планета неба йде тим домом вашої карти, між куспідом якого й куспідом наступного стоїть її довгота',
  },
  solar: {
    ...solarArt, ...more, ...solar, RESULT: solarArt.RESULT, ...solarDictionary(solar, solarArt, more, 'Практично: ', advice), SIGN_STYLE: core.SIGN_STYLE,
    ASC_NATAL_HOUSE: mapValues(solar.ASC_NATAL_HOUSE, lowerFirst),
    TITLE: 'Соляр {a}–{b}', PERIOD: 'з {a} до {b}', HOUSE: '{h}-й дім', ORB: 'Орбіс {orb}°.',
    MOMENT: 'Сонце повертається на своє місце у вашій карті {day} о {time} за місцевим часом (місто: {place}).',
    OF_YEAR: '{planet} соляра', LABEL: '{planet} соляра', ASPECT_TITLE: '{planet} соляра → {natal}: {aspect}', WHEN: 'цього року',
    START: { soft: 'При цьому {planet}', conj: 'При цьому {planet}', hard: 'Проте {planet}' } satisfies Record<Nature, string>,
    LINKS_AND: ', водночас ',
    GLANCE: ['Асцендент соляра', 'Сонце соляра', 'Місяць соляра', 'Аспекти до вашої карти'],
    WHY_HOUSE: ', {h}-й дім соляра', WHY_NATAL_HOUSE: ', {h}-й дім вашої карти', WHY_CUSP: ' (соляр)',
    WHY_ANGLE: 'Кут від Сонця до Місяця: {tenths}°', WHY_ASPECT: '{planet} — {aspect} — {point} карти, орбіс {orb}',
    RULE_TONE: 'Асцендент соляра задає тон року; управитель його знака — управитель року; дім вашої карти — за куспідами карти народження',
    RULE_PHASE: 'фаза — кут від Сонця до Місяця соляра, 8 фаз по 45°',
    RULE_ANGLE: 'планета на куті року — у 1-му, 4-му, 7-му чи 10-му домі соляра',
    RULE_ASPECT: 'аспекти планет і кутів соляра до вашої карти — з орбісом до 3°',
  },
  month: {
    ...month, ...monthDictionary(month, (aspect, point) => {
      const verb = month.VERB[aspect === 'conjunction' && point in month.POINT_ACC ? 'conjunction_angle' : aspect as keyof typeof month.VERB];
      const names = [(month.POINT_ACC as Record<string, string>)[point] ?? '', (month.POINT_INST as Record<string, string>)[point] ?? '', month.POINT_GEN[point]];
      const put = ([acc, inst, gen]: string[]) => fill(verb, { acc: acc!, inst: inst!, gen: gen! });
      const role = month.POINT_ROLE[point];
      return { short: put(names.map((text) => text.split(/,| — /)[0]!)), full: `${put(names)} показує${/^(?:де|що|як|куди) /.test(role) ? ',' : ''} ${role}` };
    }, (text) => text),
    AGAIN: month.AGAIN.replace('{verb}', '{touch}'), SENTENCE_ASPECT: month.SENTENCE_ASPECT.replace('{verb} {role}', '{touch}'),
    SENTENCE_ASPECT_SAME: month.SENTENCE_ASPECT_SAME.replace('{verb} {role}', '{touch}'),
    MARS_TEXT: transits.TRANSIT_TEXT.mars, MARS_STEP: mapValues(transits.TRANSIT_STEP.mars, (steps, nature) => [...steps, ...transits.TRANSIT_STEP_SPARE[nature]]),
    SHORT_DAY: '{d}.{m}.{y}', NEW_WORD: 'Молодик', FULL_WORD: 'Повня',
    NOTIME_NEW_TITLE: notime.NEW_TITLE, NOTIME_NEW_TEXT: notime.NEW_TEXT, NOTIME_NEW_STEP: notime.NEW_STEP,
    NOTIME_FULL_TITLE: notime.FULL_TITLE, NOTIME_FULL_TEXT: notime.FULL_TEXT, NOTIME_FULL_STEP: notime.FULL_STEP, NOTIME_NOTE: notime.MONTH_NOTE,
    STATION: mapValues(month.STATION_MEANING, (meaning, key) => {
      const planet = NAME[key];
      const [retro_word, direct_word] = (month.RETRO_WORD as Record<string, string[]>)[key] ?? ['ретроградним', 'прямим'];
      const turn = (title: string, template: string, word: string) => {
        const [text, where] = template.split('. {Pronoun}') as [string, string];
        return { title: fill(title, { planet, retro_word: word, direct_word: word }), text: `${fill(text, { planet, word, meaning })}.`, where: cap(month.PRONOUN[key]) + where };
      };
      return { retro: turn(month.STATION_TITLE.retro, month.STATION_RETRO, retro_word!), direct: turn(month.STATION_TITLE.direct, month.STATION_DIRECT, direct_word!) };
    }),
    WHY_SKY: '{planet} неба на полудень {day}: {pos}', WHY_SKY_HOUSE: ', ваш {h}-й дім', WHY_EXACT: "Точний аспект ({aspect}): {when} за часом цього комп'ютера",
    WHY_RULE_TRANSIT: 'день точного аспекту (орбіс у точці до {exact}°), орбіс транзиту {orb}° — як у блоці «Транзити»', WHY_LUNATION: '{what}: Місяць {loc}',
    WHY_LUNATION_RULE: 'момент — між двома полуднями за кутом між Сонцем і Місяцем (0° — молодик, 180° — повня), з точністю до доби',
    WHY_LUNATION_RULE_NOTIME: 'момент — між двома полуднями за кутом між Сонцем і Місяцем (0° — молодик, 180° — повня), з точністю до доби; дому без часу народження немає',
    WHY_INGRESS_RULE: 'дім Сонця — на полудень за всесвітнім часом, за куспідами вашої карти', WHY_STATION: "Момент розвороту: {when} за часом цього комп'ютера",
    WHY_STATION_RULE: "момент зміни напрямку руху — за точним розрахунком бібліотеки; день — за часом цього комп'ютера",
  },
  year: {
    ...year, ...yearDictionary(year, (kind, type) => {
      const label = `${type} ${year.ECL_KIND[kind]} затемнення`;
      return { label, name: label };
    }, (text) => text),
    AGAIN: 'знову ', NATAL_INST_MANY: year.NATAL_INST_MANY, YOUR: year.NAME, COUNT_OTHER: 'Усі', WAS: ['була', 'буде'],
    SOLAR_INST: { ...year.INST, ...year.SOLAR_POINT_NAME, ascendant: year.INST.ascendant },
    LINK_BOTH_HARD: year.LINK_BOTH_HARD.replace('{Point}', '{names}'), PAIR_NEXT: { soft: year.NATAL_ACC, hard: year.NATAL_INST, conj: year.NATAL_ACC },
    NEAR: year.NEAR.map(toTarget), NEAR_FAR: year.NEAR_FAR.map(toTarget), NEAR_STATION: year.NEAR_STATION.map(toTarget),
    ECL_FACT: year.ECL_FACT.map((text) => text.replace('{type} {kind} затемнення', '{name}')), ECL_NEAR_NOTIME: notime.ECL_NEAR, NO_TIME_NOTE: notime.YEAR_NOTE,
    ALSO_ECLIPSE: year.ALSO_ECLIPSE.replace('{type} {kind} затемнення', '{label}'), HEADLINE_ECLIPSE: '{d} · {kind} затемнення',
    LINK_TRANSITS: '«Ваш рік · транзити»', LINK_SOLAR: '«Соляр»',
    WHY_COMPUTER_TIME: "{when} за часом цього комп'ютера", WHY_ECLIPSE: '{kind} затемнення ({type}): {when}, {pos}', WHY_SOLAR: '{SP} соляра → {point}: {aspect}, орбіс {orb}',
    WHY_RULER: 'Управитель року: {planet} (керує знаком Асцендента соляра)', WHY_STATION: '{planet} {motion} з {when}, {pos}', WHY_RETRO: 'ретроградний', WHY_DIRECT: 'прямий',
    WHY_SUN_RULE: 'дім Сонця неба — на полудень за всесвітнім часом, за куспідами вашої карти',
    WHY_MAIN_RULE: 'головне — найвагоміша подія місяця: точні дати повільних планет, транзити до Сонця, Місяця, Асцендента, MC і управителя карти{solar} — вище; повторна хвиля — нижче',
    WHY_MAIN_SOLAR: " та зв'язки із солярем",
  },
  retro: {
    ...retroDictionary(retro, 'він'),
    PAGE_NOTE: "Розвороти й межі тіні — точні моменти, які рахує бібліотека, за часом цього комп'ютера.",
  },
  sky: {
    ...sky, TITLE_SKY: 'Небо сьогодні', TITLE_DAY: 'Ваш день', TITLE_MOON: 'Календар Місяця',
    SUB_SKY: 'Місяць, Сонце й планети', SUB_DAY: 'головний транзит до вашої карти', SUB_DAY_NONE: 'з’явиться, коли побудуєте карту',
    MOON: 'Місяць {loc}', SUN: 'Сонце {loc}', MOON_IN_HOUSE: 'У вашій карті Місяць сьогодні проходить **{h}-й дім**: {topic}.', MOON_HOUSE: ' · ваш {h}-й дім', SHORT_DAY: '{d}.{m}',
    RETRO: '℞ **Ретроградні:** {names}. Їхні теми корисно переглядати й доводити до ладу, а не починати з нуля.', RETRO_NONE: '℞ Ретроградних планет сьогодні немає.',
    DAY: '**{title}** (орбіс {orb}°)', DAY_NONE: "Побудуйте карту — і тут з'явиться найточніший сьогодні транзит до неї.",
    DAY_QUIET: 'Сьогодні повільні планети неба (Марс…Плутон) не утворюють тісних аспектів до вашої карти — тихий день без яскравих транзитів.',
  },
  today: { ...today, WHY_MOON_HOUSE: today.WHY_MOON_HOUSE.replace('{house}', '{nth}') },
  progressions: {
    ...progressionTexts, ...progressionDictionary(progressions, { your: 'ваш', go: 'перейшов', back: 'повернувся' }),
    FULL_TITLE: `${progressions.TITLE} на {day} року`, PROG_MOON: 'прогресивний Місяць', OR: ' або ', ELEMENT_LOC: lowerKeys(progressions.ELEMENT_LOC), HOUSE_TILE: '{h}-й дім',
    SIGN_INST: solarArt.SIGN_INST, SIGN_FROM: mapValues(core.SIGN_GEN, (name) => `з ${name}`),
    SIGN_TO: {
      Ari: 'в Овен', Tau: 'у Телець', Gem: 'у Близнюки', Can: 'у Рак', Leo: 'у Лев', Vir: 'у Діву',
      Lib: 'у Терези', Sco: 'у Скорпіон', Sag: 'у Стрілець', Cap: 'у Козеріг', Aqu: 'у Водолій', Pis: 'у Риби',
    },
    MOON_SIGN_FACT: progressions.MOON_SIGN_FACT.replace('{next_acc}', '{new}'), MOON_SIGN_FACT_BIRTH: progressions.MOON_SIGN_FACT_BIRTH.replace('{next_acc}', '{new}'),
    NO_CHANGE: [progressions.NO_CHANGE, progressions.NO_CHANGE], NOTIME_MOON: notime.PROGRESSIONS_MOON, NOTIME_IF: 'якщо народилися о {time}',
    NOTIME_RULE: 'без часу народження — лише те, що однакове для початку й кінця можливого часу',
  },
};

export const grammar = {
  sentences(text: string) {
    const parts = text.split(/(?<=[.!?…]|[.!?…]»)(?=\s+[«"(0-9A-ZА-ЯІЇЄҐ])/).filter((part) => part.trim());
    return parts.length ? parts : [text];
  },
  tidy: (text: string) => smooth(grammar.sentences(text).flatMap((sentence) => split(sentence.trim())).map((part) => part.trim()).join(' ')),
  core(text: string, key: string): { first: string; rest: string; whole: boolean } {
    let first = grammar.sentences(text)[0]!;
    let rest = text.slice(first.length).trim();
    const fix = (ties.WHOLE_FIX as Record<string, string[]>)[key];
    const at = first.indexOf(': ');
    const whole = at < 0 || !!fix;
    if (fix) first = first.replace(fix[0]!, fix[1]!);
    if (!whole) {
      const own = (ties.RESULT_TEXT as Record<string, string>)[key];
      first = fill(ties.RESULT, { text: own ?? ((ties.RESULT_VERB as Record<string, string>)[key] ?? '') + first.slice(at + 2).trim() });
    }
    const [short, full] = ties.GOOD_TIME as [string, string];
    if (rest.startsWith(short)) rest = full + rest.slice(short.length);
    return { first: first.trim(), rest, whole };
  },
  leadTo: (lead: string, scene: string) => `${lead}${scene.startsWith('коли ') ? ',' : ''} ${scene}`,
  relation: (nature: Nature, name: string) => `${more.PAIR_REL[nature]} ${nature === 'conj' || name.startsWith('С') ? 'із' : 'з'} ${name}`,
  /** Те саме після дієслова; в українській форма не змінюється. */
  related: (nature: Nature, name: string) => grammar.relation(nature, name),
  relationToAll: (nature: Nature, points: CorePoint[]): string => grammar.relation(nature, joinLast(points.map((p) => more.INST[p]), ' і ')),
  withPoint: (point: CorePoint): string => more.INST[point],
  accusative: (point: CorePoint, actor?: ChartKey) => (point === actor ? NATAL_ACC[point] : (more.NAME_ACC as Record<string, string>)[point] ?? NAME[point]),
  linkFacet(link: string, point: CorePoint, facet: string, actor?: ChartKey) {
    const whole = `${link}, ${grammar.who(point)} ${facet}.`;
    if (count(whole) <= MAX_WORDS) return whole;
    const owner = point !== actor ? `Саме ${NAME[point]}` : (ties.NATAL_NOM as Record<string, string>)[point] ?? `Ваш натальний ${NAME[point]}`;
    return `${link}. ${owner} ${facet}.`;
  },
  pronoun: (point: CorePoint): string => (baseArt.PRONOUN as Record<string, string>)[point] ?? 'він',
  who: (point: CorePoint) => (ties.NATAL_REL as Record<string, string>)[point] ?? 'який',
  ruledHouses(rules: { house: number; old: boolean }[]) {
    const [one, two] = rules.map(({ house }) => `${house}-м`);
    const houses = !two ? `${one} домом` : rules[1]!.old && !rules[0]!.old ? `${one} домом${more.RULES_TRAD}${two}` : `${one} і ${two} домами`;
    return { houses: rules[0]!.old ? `за традицією ${houses}` : houses, rules: '' };
  },
  joinDays: (a: string, b: string, sameMonth: boolean) => ({ a: a.split(' ').slice(0, sameMonth ? 1 : 2).join(' '), b }),
  dayPair(a: string, b: string, sameMonth: boolean, how: 'and' | 'range') {
    const [first, second] = [a, b].map((day) => day.split(' ').slice(0, 2).join(' ')) as [string, string];
    return `${sameMonth ? first.split(' ')[0] : first}${how === 'and' ? ' і ' : sameMonth ? '–' : ' — '}${second}`;
  },
  andAre: (points: CorePoint[]): string => joinLast(points.map((p) => NAME[p]), ' і '),
  nearTarget: (list: { aspect: AspectKey; natal: string }[], _loose: boolean) =>
    list.map(({ aspect, natal }) => `${year.ASPECT_GEN[aspect as keyof typeof year.ASPECT_GEN]} з ${natal}`).join(' і точного '),
  withoutHouse: (template: string) => template.replace(' (ваш {h}-й дім)', '').replace(' у вашому {h}-му домі', ''),
  yearLead(leads: string[], result: string, before: string, pick: (options: string[]) => string) {
    const said = result.includes(', тож') || before.split('. ').at(-1)!.includes('тож');
    const lead = pick(leads.filter((x) => !(x === 'Тож' && said)));
    return lead === 'У результаті' && result.startsWith('це') ? 'Тому' : lead;
  },
  stems(text: string) {
    const found = new Set((text.toLowerCase().match(/[\p{L}'ʼ]+/gu) ?? []).filter((word) => word.length > 4).map((word) => word.slice(0, 6)));
    return found.difference(new Set(['показу', 'відпов']));
  },
  /** «1-й, 2-й і 3-й» */
  houseRow: (houses: House[]) => joinLast(houses.map((h) => `${h}-й`), ' і '),
  age: (years: number) => `${years} ${plural(years, 'рік', 'роки', 'років')}`,
  daysAfter: (days: number) => fill(progressions.DAYS_AFTER, { days: `${days} ${plural(days, 'день', 'дні', 'днів')}` }),
  counted: (n: number, what: 'transit' | 'period') =>
    `${n} ${what === 'transit' ? plural(n, 'транзит', 'транзити', 'транзитів') : plural(n, 'період', 'періоди', 'періодів')}`,
};
