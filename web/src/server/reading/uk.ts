/** Українські тексти тлумачення, зведені до назв і підстановок з en.ts, щоб складав їх один код. */
import pairTexts from '../../texts/uk/aspects.json' with { type: 'json' };
import base from '../../texts/uk/base.json' with { type: 'json' };
import art from '../../texts/uk/base_art.json' with { type: 'json' };
import big3 from '../../texts/uk/big3.json' with { type: 'json' };
import pairs from '../../texts/uk/big3_pairs.json' with { type: 'json' };
import core from '../../texts/uk/core.json' with { type: 'json' };
import detail from '../../texts/uk/detail.json' with { type: 'json' };
import figures from '../../texts/uk/figures.json' with { type: 'json' };
import houseTexts from '../../texts/uk/houses.json' with { type: 'json' };
import housesArt from '../../texts/uk/houses_art.json' with { type: 'json' };
import housesChart from '../../texts/uk/houses_chart.json' with { type: 'json' };
import minor from '../../texts/uk/minor.json' with { type: 'json' };
import names from '../../texts/uk/names.json' with { type: 'json' };
import notime from '../../texts/uk/notime.json' with { type: 'json' };
import practice from '../../texts/uk/practice.json' with { type: 'json' };
import { type House, cap } from '../../lib/texts.ts';
import { plural, words } from '../../lib/words.ts';
import type { ChartKey, Planet } from '../natal/chart.ts';
import { joinLast, lowerFirst, mapValues } from './map.ts';

const and = (parts: string[]) => joinLast(parts, ' і ');
const { smooth } = words('uk');
const POINT = Object.fromEntries(Object.entries(names.PLANET).map(([key, name]) =>
  [key === 'Mean_North_Lunar_Node' ? 'mean_node' : key.toLowerCase(), name])) as Record<ChartKey, string>;

/** Порада без вступного «Практично:» — так вона стоїть після назви кроку. */
function advice(text: string): string {
  const body = text.trim().replace(/^(Практично|Як на це спиратися|Конкретний крок)\s*:\s*/, '');
  const start = body.slice(0, 2) === body.slice(0, 2).toUpperCase() ? body : lowerFirst(body);
  return /[.!?]$/.test(start) ? start : `${start}.`;
}
/** Дієслова узгоджуються з родом планети. */
const byGender = (he: string, she: string, it: string) =>
  mapValues(art.PRONOUN, (pronoun) => (pronoun === 'вона' ? she : pronoun === 'воно' ? it : he)) as Record<Planet, string>;
const plain = (text: string) => text.replace(' На це вказують кілька ознак: {why}.', '');
const shortAngle = mapValues(base.ANGLE_TEXT, ([where]) => where!.split(',')[0]!);
const z = (word: string) => (/^[сзшщцч]/i.test(word) ? 'із' : 'з');
const THEMES = {
  sun: 'воля і самовираження', moon: 'емоції і потреби', mercury: 'мислення і мова', venus: 'любов і цінності', mars: 'дія і бажання',
  jupiter: 'ріст і віра', saturn: "обов'язок і межі", uranus: 'свобода і зміни', neptune: 'мрії та інтуїція',
  pluto: 'глибинні перетворення', mean_node: 'напрям розвитку', chiron: 'вразливість і зцілення', mean_lilith: 'приховані бажання',
  ascendant: 'манера триматися і перше враження', medium_coeli: 'покликання і місце у світі',
};
const HOUSE_STEP: Record<Planet, Record<House, string>> = practice.HOUSE_STEP;
const RULE_POINT = 'найтісніший основний аспект точки, якщо орб до 6°; дім, яким {what} управляє, — за знаком на його куспіді';

export const dictionary = {
  lines: {
    POINT, NAME: POINT, ASPECT: names.ASPECT,
    POSITION: '{planet}: {deg} {sign}{house}{retro}', HOUSE_SUFFIX: ', {nth}-й дім', RETROGRADE: ', ретроградний',
    ASPECT_LINE: '{a} — {aspect} — {b}, орб {orb}', ORB_TINY: 'менше 0,1',
    CUSP: 'Куспід {nth}-го дому: {place}', RULER: 'Управитель {gen}: {planet}', RULER_OLD: 'Традиційний управитель {gen}: {planet}',
    COUNT: '{label}: {n} з 10', STEPS_TITLE: big3.STEPS_TITLE,
  },
  base: {
    TITLE: 'Основа карти', INTRO: art.INTRO, ARCHETYPE: base.PLANET_ARCHETYPE, PLANET_CORE: base.PLANET_CORE,
    ELEMENT: art.ELEMENT_NAME, ELEMENT_GEN: base.ELEMENT_GEN,
    MODALITY: { cardinal: 'кардинальний', fixed: 'фіксований', mutable: 'мутабельний' }, MODALITY_ADJ: art.MODALITY_ADJ,
    SIGN_STYLE: core.SIGN_STYLE, ACT: figures.ACT, SAME_SIGN: figures.SAME_SIGN, ACTS_IN_SIGN: '{name} {loc} діє {style}.', DIGNITY_TEXT: core.DIGNITY_TEXT,
    HOUSE_AREA: core.HOUSE_AREA, AREA_IN: mapValues(core.HOUSE_AREA, (area) => `${/^[вф]/i.test(area) ? 'у' : 'в'} ${area}`),
    HOUSE_TOPIC: figures.HOUSE_TOPIC, HOUSE_SCENE: figures.HOUSE_SCENE, HOUSE_STEP, HOUSE_APPLY: big3.HOUSE_APPLY,
    STEP_IN_HOUSE: '{name} у {h}-му домі', AT: ' ({loc})', AT_HOUSE: ' ({loc}, {h}-й дім)',

    STELLIUM_TITLE: 'Скупчення планет {loc}', STELLIUM_TITLE_HOUSE: 'Скупчення планет {loc} і в {h}-му домі',
    STELLIUM_HOUSE_TITLE: 'Скупчення планет у {h}-му домі', STELLIUM_LEAD: art.STELLIUM_LEAD, STELLIUM_GIFTS: art.STELLIUM_GIFTS,
    GIFTS_JOIN: ', ', STELLIUM_LIFE_LINE: art.STELLIUM_LIFE, STELLIUM_IN_HOUSE: art.STELLIUM_IN_HOUSE,
    STELLIUM_BALANCE_LINE: art.STELLIUM_BALANCE, STELLIUM_HOUSE_LEAD: art.STELLIUM_HOUSE_LEAD,
    STELLIUM_HOUSE_SCENE: art.STELLIUM_HOUSE_SCENE, STELLIUM_HOUSE_BALANCE: detail.STELLIUM_HOUSE_BALANCE,
    STEP_STELLIUM: 'Скупчення {loc}', STEP_STELLIUM_HOUSE: 'Скупчення у {h}-му домі',
    STEP_STELLIUM_HOUSE_TEXT: 'спрямовуйте цю силу {apply}.', STEP_OPPOSITE_SIGN: 'Якість протилежного знака, {opp_gen}',
    STEP_OPPOSITE_SIGN_TEXT: 'вчіться {balance}.', STEP_OPPOSITE_HOUSE: 'Протилежний, {h}-й дім',
    STEP_OPPOSITE_HOUSE_TEXT: 'щотижня давайте час і цій сфері: {topic}.',
    STEP_STELLIUM_BOTH: art.STEP_STELLIUM_BOTH.replace('{opp}', '{opp_gen}'), STELLIUM_SIGN: base.STELLIUM_SIGN,
    STELLIUM_HOUSE: base.STELLIUM_HOUSE, STELLIUM_HOUSE_IMAGE: 'Осередок, де збирається найбільше сил.',
    PLANET_GIFT: detail.PLANET_GIFT, STELLIUM_LIFE: detail.STELLIUM_LIFE, STELLIUM_BALANCE: detail.STELLIUM_BALANCE,
    STELLIUM_STEP: art.STELLIUM_STEP, STELLIUM_BOTH: art.STELLIUM_BOTH,
    RULE_STELLIUM: 'скупчення — від {n} з 10 планет в одному знаку', RULE_STELLIUM_SAME_HOUSE: ' (тут вони ще й в одному домі)',
    RULE_STELLIUM_HOUSE: 'скупчення — від {n} з 10 планет в одному домі',

    ANGLE_TEXT: mapValues(base.ANGLE_TEXT, ([where, meaning], angle) => [where!, shortAngle[angle], meaning!]),
    ANGLE_LEAD: art.ANGLE_LEAD.replace('{near}', '{near}{orb}'), ANGLE_NEAR: art.ANGLE_NEAR, ANGLE_IMAGE: base.ANGLE_IMAGE,
    ANGLE_USE: mapValues(detail.ANGLE_USE, advice), ANGLE_PLANET: base.ANGLE_PLANET,
    RULE_ANGLE: 'планета ближче {orb}° до кута — кутова, до 3° — найсильніша', WHY_ANGLE_DIST: 'Від {a} до {b}: {deg}',

    RULER_TITLE: 'Управитель карти: {name}', RULER_LEAD: art.RULER_LEAD, RULER_STYLE: art.RULER_STYLE,
    RULER_OWN_OUTER: 'Планета стоїть у знаку, яким сама управляє, тож її сила тут виражена особливо чисто.',
    RULER_TRAD: art.RULER_TRAD, RULER_IMAGE: base.RULER_IMAGE, RULER_STEP_RETURN: art.RULER_STEP_RETURN,
    RULER_STEP_RETURN_TEXT: 'повертайтеся до {text}.', RULER_HOUSE: base.RULER_HOUSE,
    RULER_RETURN: mapValues(detail.RULER_RETURN, (text) => text.replace(': ', ' — ')),
    RULE_RULER: 'управитель карти — планета, що управляє знаком Асцендента',

    DOMINANT_TITLE: 'Домінанта карти: {name} ({archetype})', DOMINANT_TITLE_ANGLE: 'Домінанта карти: {name} {short} ({archetype})',
    DOMINANT_LEAD: byGender(art.DOMINANT_LEAD, art.DOMINANT_LEAD_F, art.DOMINANT_LEAD),
    DOMINANT_LEAD_PLAIN: byGender(plain(art.DOMINANT_LEAD), plain(art.DOMINANT_LEAD_F), plain(art.DOMINANT_LEAD)),
    DOMINANT_WHY: {
      ruler: 'це управитель карти', trad: 'це традиційний управитель асцендента', angle: 'стоїть {angle} ({orb}°)',
      own: 'у власному знаку', exalted: 'в екзальтації', own_outer: 'у знаку, яким управляє', sun_sign: 'управляє знаком Сонця',
      moon_sign: 'управляє знаком Місяця',
    },
    DOMINANT_WHY_ANGLE: { ascendant: 'на асценденті', descendant: 'на десценденті', medium_coeli: 'на MC', imum_coeli: 'на IC' },
    DOMINANT_LIFE_LINE: art.DOMINANT_LIFE, DOMINANT_ARENA: art.DOMINANT_ARENA, STEP_DOMINANT: '{name}-домінанта',
    DOMINANT_TEXT: base.DOMINANT_TEXT, DOMINANT_LIFE: detail.DOMINANT_LIFE, DOMINANT_PRACTICE: detail.DOMINANT_PRACTICE,
    WHY_FEATURE: 'Ознака: {text}',
    RULE_DOMINANT: 'домінанта — планета з найбільшою сумою ознак: управитель карти, кут (до 8°), власний знак чи екзальтація, управління знаком Сонця чи Місяця, тісні аспекти (до 6°); Сонце й Місяць мають додаткову вагу',

    CHART_SHAPES: mapValues(base.CHART_SHAPES, ([title, text, image]) => [title!, title!.replace('Форма карти ', 'Форма '), text!, image!]),
    SHAPE_BUCKET_TITLE: '{title}: ручка — {planet}', SHAPE_LEAD: detail.SHAPE_LEAD, SHAPE_EMPTY: detail.SHAPE_EMPTY, SHAPE_STEP: art.SHAPE_STEP,
    WHY_SPAN: 'Усі 10 планет займають {deg} кола: від {a} до {b}', WHY_GAP: 'Найбільший порожній проміжок: {deg}',
    WHY_HANDLE: 'Від {a} до найближчої планети: {deg}', WHY_LEADING: 'Перша планета після порожнечі (провідна): {a}',
    RULE_SHAPE: {
      bundle: "в'язка — усі 10 планет у межах 120°", bowl: 'чаша — усі 10 планет у межах 180°',
      bucket: 'відро — 9 планет у межах 180°, а одна окремо, щонайменше за 30° від інших',
      seesaw: 'гойдалка — дві групи по 3+ планети, між ними дві порожнечі від 60°',
      locomotive: 'локомотив — одна порожнеча від 120°, решта кола заповнена',
      splash: 'розсип — жодної порожнечі понад 60°, планети щонайменше в 7 знаках',
    },

    NEED: figures.NEED, STRESS: figures.STRESS, MATURE: figures.MATURE, STEP: figures.STEP, CROSS_STYLE: figures.CROSS_STYLE,
    RELEASE_HOUSE: figures.RELEASE_HOUSE, RELEASE_SIGN: figures.RELEASE_SIGN, PATTERN_IMAGE: base.PATTERN_IMAGE, NEED_ITEM: '{need}',
    TSQUARE_TITLE: 'Тау-квадрат: {a} і {b} в опозиції, {c} на вершині', TSQUARE_LEAD: art.TSQUARE_LEAD, TSQUARE_NEEDS: art.TSQUARE_NEEDS,
    TSQUARE_OUT: 'Ця напруга проривається назовні{where}.', TSQUARE_OUT_WHERE: ' саме через {area}', TSQUARE_APEX: art.TSQUARE_APEX,
    TSQUARE_MATURE: art.TSQUARE_MATURE, TSQUARE_RELEASE: art.TSQUARE_RELEASE, STEP_RELEASE_HOUSE: art.STEP_RELEASE_HOUSE,
    STEP_RELEASE_HOUSE_TEXT: 'коли тиск зростає, вам допомагає {text}.', STEP_RELEASE_SIGN: art.STEP_RELEASE_SIGN,
    STEP_RELEASE_SIGN_TEXT: 'вчіться {text}.', STEP_APEX: art.STEP_APEX, STEP_SWING: art.STEP_SWING, SWING_STEP: art.SWING_STEP,
    SWING: '{a} і {b} стоять навпроти одне одного, тож життя схоже на гойдалку: коли ви вкладаєтеся {area_a}, вас тягне {area_b}, і навпаки.',
    SWING_PLAIN: '{a} і {b} стоять навпроти одне одного: дві потреби тягнуть у різні боки, і рівновага між ними рідко буває сталою.',
    SWING_SHORT: 'Тож життя схоже на гойдалку: коли ви вкладаєтеся {area_a}, вас тягне {area_b}, і навпаки.',
    SWING_SHORT_PLAIN: 'Дві потреби тягнуть у різні боки, і рівновага між ними рідко буває сталою.',
    RULE_TSQUARE: 'тау-квадрат — опозиція, обидві точки якої в квадраті до третьої (вершини)',
    RULE_FIGURE_TAIL: '; аспекти й орбіси — бібліотеки',
    CROSS_TITLE: 'Великий хрест: {names}', CROSS_LEAD: art.CROSS_LEAD,
    CROSS_PAIR: '{nth} пара: з одного боку, {need_a}, з другого — {need_b}. {swing}', CROSS_PAIR_NTH: ['Перша', 'Друга'],
    CROSS_STRESS: art.CROSS_STRESS, CROSS_STEP_LABEL: 'Великий хрест', CROSS_STEP: art.CROSS_STEP,
    RULE_CROSS: 'великий хрест — дві опозиції, кожна точка в квадраті до обох точок іншої опозиції',
    TRINE_TITLE: 'Великий тригон: {names}', TRINE_LEAD: art.TRINE_LEAD, TRINE_MIXED: 'уміння поєднувати різні сфери життя',
    TRINE_AREAS: 'Тому ви легко поєднуєте різні сфери життя: {areas}. ', TRINE_TRAP: figures.TRINE_TRAP,
    TRINE_STEP_LABEL: 'Великий тригон', TRINE_STEP: figures.TRINE_STEP, ELEMENT_TRINE: base.ELEMENT_TRINE,
    RULE_TRINE: 'великий тригон — три точки, кожна в тригоні до двох інших',
    KITE_TITLE: 'Повітряний змій: {names} і {tails}', KITE_TITLE_MANY: 'Повітряний змій: {names}; нитки — {tails}', KITE_LEAD: art.KITE_LEAD,
    KITE_NEED: art.KITE_NEED, KITE_LEAD_MANY: art.KITE_LEAD_MANY, KITE_NEED_MANY: art.KITE_NEED_MANY, KITE_COUNT: art.KITE_COUNT,
    KITE_WHERE: ' Найкраще вони працюють, коли йдеться про {areas}.', KITE_STEP_LABEL: 'Повітряний змій',
    KITE_STEP: `${figures.KITE_STEP}.`, KITE_STEP_MANY: art.KITE_STEP_MANY,
    RULE_KITE: 'повітряний змій — великий тригон і точка в опозиції до однієї з його вершин, у секстилі до двох інших',
    YOD_TITLE: 'Йод («палець Бога»): {a}, {b} → {c}', YOD_LEAD: art.YOD_LEAD, YOD_INTRO: figures.YOD_INTRO,
    YOD_WHERE: ' Найчастіше це відчувається, коли йдеться про {area}.',
    YOD_STRESS: "Під тиском це виглядає так: {stress}. Коли ви приймаєте цю незручність як свій шлях, з'являється {mature}.",
    STEP_YOD: '{c} на вершині йода', WHY_QUINCUNX: '{a} — квінконс — {b}: {deg} між довготами',
    RULE_YOD: 'йод — дві планети в секстилі, обидві в квінконсі (150° ± {orb}°) до третьої; квінконс — за готовими довготами',
    RECEPTION_TITLE: 'Взаємна рецепція: {a} і {b}', RECEPTION_LEAD: art.RECEPTION_LEAD, RECEPTION_WHERE: art.RECEPTION_WHERE,
    RECEPTION_SAME: art.RECEPTION_SAME, STEP_RECEPTION: art.STEP_RECEPTION, RECEPTION_STEP: art.RECEPTION_STEP,
    STEP_RECEPTION_SAME: art.STEP_RECEPTION_SAME, RECEPTION_SAME_STEP: art.RECEPTION_SAME_STEP,
    RULE_RECEPTION: 'взаємна рецепція — кожна з двох планет стоїть у знаку, яким управляє інша',
    TIGHT_TITLE: 'Найточніший аспект: {a} — {aspect} — {b} (орб {orb}°)',
    TIGHT_LEAD: 'Що менший орб, то виразніше звучить аспект: майже точний, як камертон, задає тон усьому життю.',
    TIGHT_MORE: detail.TIGHT_MORE, ASPECTS_QUOTED: '«Найточніші аспекти»',
    RULE_TIGHT: 'найточніший з основних аспектів, якщо орб до {orb}°; пари Урана, Нептуна й Плутона між собою не беремо (це аспекти поколінь)',

    ELEMENTS_TITLE: 'Стихії: {parts}', ELEMENT_T_DOMINANT: 'переважає {e}', ELEMENT_T_NONE: 'немає {gen}', ELEMENT_T_ONE: '{e} — лише {planet}',
    ELEMENT_T_SINGLES: '{es} — по одному голосу', ELEMENT_T_MODERATE: '{es} — помірно', MODERATE_LAST: ' й ',
    ELEMENT_LEAD: art.ELEMENT_LEAD.replace('{n}', '{N}'), ELEMENT_SINGLE: art.ELEMENT_SINGLE.replace('{element_cap}', '{E}'),
    ELEMENT_SINGLE_HOUSE: ', у {h}-му домі', ELEMENT_SINGLE_SCENE: art.ELEMENT_SINGLE_SCENE, ELEMENT_NONE: art.ELEMENT_NONE,
    ELEMENT_MODERATE_LEAD: art.ELEMENT_MODERATE_LEAD.replace('{element_cap}', '{E}'), ELEMENT_MODERATE: art.ELEMENT_MODERATE,
    ELEMENT_MODERATE_TAIL: art.ELEMENT_MODERATE_TAIL, ELEMENT_DOMINANT: base.ELEMENT_DOMINANT, ELEMENT_MISSING: base.ELEMENT_MISSING,
    ELEMENT_MISSING_IMAGE: base.ELEMENT_MISSING_IMAGE, SINGLETON_IMAGE: base.PATTERN_IMAGE.singleton, ELEMENT_FEED: detail.ELEMENT_FEED,
    ELEMENT_FEED_STEP: art.ELEMENT_FEED_STEP, ELEMENT_DOM_STEP: art.ELEMENT_DOM_STEP, STEP_ELEMENT_DOM: art.STEP_ELEMENT_DOM,
    STEP_ELEMENT_ONE: art.STEP_ELEMENT_ONE.replace('{element_cap}', '{E}'), STEP_ELEMENT_NONE: art.STEP_ELEMENT_NONE,
    BALANCE_NOTE: art.ELEMENT_BALANCE_NOTE, BALANCE_QUOTED: '«Баланс стихій»',
    RULE_ELEMENTS: 'переважна стихія — від 5 з 10 планет, відсутня — жодної, «один голос» — одна планета, помірна — 2–4',
    MODALITY_TITLE: 'Переважає {adj} хрест: {n} з 10 планет', MODALITY_LEAD: art.MODALITY_LEAD.replace('{n}', '{N}').replace('{adj}', '{adjs}'),
    STEP_MODALITY: '{Adj} хрест', MODALITY_DEEP: base.MODALITY_DEEP, MODALITY_PRACTICE: mapValues(detail.MODALITY_PRACTICE, advice),
    WHY_MODALITY: '{M} хрест', RULE_MODALITY: 'хрест переважає, якщо в ньому від 5 з 10 планет',

    HEMISPHERE_TITLE: '{title}: {n} з 10', HEMISPHERE_LEAD: art.HEMISPHERE_LEAD.replace('{n}', '{N}'), HEMISPHERE_WHERE: art.HEMISPHERE_WHERE,
    HEMISPHERE_TEXT: base.HEMISPHERE_TEXT, HEMISPHERE_IMAGE: base.HEMISPHERE_IMAGE,
    HEMISPHERE_PRACTICE: mapValues(detail.HEMISPHERE_PRACTICE, advice),
    RULE_HEMISPHERE: 'акцент — від {n} з 10 планет в одній половині; {where}',
    HEMISPHERE_RULE: { below: 'під горизонтом — доми 1–6', above: 'над горизонтом — доми 7–12', east: 'схід — доми 10–3', west: 'захід — доми 4–9' },
    PHASE_LEAD: art.PHASE_LEAD, PHASE_SAME_SIGN: art.PHASE_SAME_SIGN, PHASE_DATA: detail.PHASE_DATA, PHASE_HOUSE: ', {h}-й дім',
    STEP_PHASE: 'Ваш місячний ритм', PHASE_NAMES: art.PHASE_NAMES, LUNAR_PHASES: base.LUNAR_PHASES, LUNAR_IMAGES: base.LUNAR_IMAGES,
    LUNAR_PRACTICE: detail.LUNAR_PRACTICE.map(advice), WHY_PHASE: 'Місяць від Сонця за ходом знаків: {deg}',
    RULE_PHASE: 'вісім фаз по 45° (за Дейном Радьяром); ця — від {a}° до {b}°',
    UNASPECTED_TITLE: 'Неаспектована планета: {name}',
    UNASPECTED_LEAD: byGender(art.UNASPECTED_LEAD, art.UNASPECTED_LEAD_F, art.UNASPECTED_LEAD_N), UNASPECTED_WHERE: detail.UNASPECTED_WHERE,
    UNASPECTED_IMAGE: base.UNASPECTED_IMAGE, STEP_UNASPECTED: '{name}-острів', UNASPECTED_TEXT: base.UNASPECTED_TEXT,
    UNASPECTED_PRACTICE: mapValues(detail.UNASPECTED_PRACTICE, advice),
    RULE_UNASPECTED: "жодного з п'яти основних аспектів (орбіси бібліотеки) до інших планет, Асцендента й MC",
    RETRO_TITLE: 'Ретроградні особисті планети: {names}', RETRO_LEAD: art.RETRO_LEAD, RETRO_IMAGE: base.RETRO_IMAGE,
    RETRO_PLANET: detail.RETRO_PLANET, STEP_RETRO: 'Ретроградні планети', RETRO_PRACTICE: advice(detail.RETRO_PRACTICE),
    RULE_RETRO: 'ретроградність — за даними бібліотеки; беремо Меркурій, Венеру й Марс',
  },
  big3: {
    ...big3, TITLE: 'Головне: Сонце, Місяць і асцендент', SUN_HOUSE_STEP: HOUSE_STEP.sun, MOON_HOUSE_STEP: HOUSE_STEP.moon,
    PAIR_DEEP: pairs.PAIR_DEEP, HOUSE_TOPIC: figures.HOUSE_TOPIC, RULES_HOUSE: '{h}-м ({topic})', RULES_LAST: ', ',
    RULE: RULE_POINT.replace('{what}', 'точка'),
  },
  planets: {
    TITLE: 'Планети в знаках і домах', INTRO: core.SECTION_INTRO.planets, NAME: POINT, ITEM_TITLE: '{name} {loc}',
    ITEM_TITLE_HOUSE: '{name} {loc}, {nth}-й дім', ABOUT: core.PLANET_ABOUT, SIGN_LINE: '{Loc} ця енергія проявляється {style}.',
    GENERATIONAL_NOTE: core.GENERATIONAL_NOTE, RETRO_NOTE: core.RETRO_NOTE, PLANET_IN: core.PLANET_IN,
    HOUSE_IN: mapValues(houseTexts.HOUSE_IN, (table) => mapValues(table as Record<House, string>, lowerFirst)),
    HOUSE_LINE: '{nth}-й дім: {text}', HOUSE_AREA_LINE: '{nth}-й дім спрямовує {this} на {area}.', THIS: ['це', 'її'],
    TIGHT_LINE: practice.TIGHT_LINE, TIGHT_TAIL: practice.TIGHT_TAIL, WHOSE: POINT, ARTICLE: { opposition: '' },
    RULES_ONE: practice.RULES_ONE.replace('{h}', '{nth}'), RULES_MANY: practice.RULES_MANY, RULES_HOUSE: '{nth}-м ({topic})',
    RULES_TRADITION: practice.RULES_TRADITION, PRACTICE: 'Практично: {step}.', HOUSE_STEP, POINT_LIFE: practice.POINT_LIFE,
    POINT_STEP: practice.POINT_STEP, WHY_DIGNITY: 'Гідність у знаку: {d}',
    DIGNITY_NAME: { domicile: 'власний знак', exaltation: 'екзальтація', detriment: 'вигнання', fall: 'падіння' },
    RULE: RULE_POINT.replace('{what}', 'планета'),
  },
  balance: {
    TITLE: 'Баланс стихій', INTRO: core.BALANCE_INTRO, ELEMENT_NAME: art.ELEMENT_NOM_CAP, ITEM_TITLE: '{E}: {n} з 10',
    ELEMENT_ROLE: core.ELEMENT_ROLE, PLANETS_ONE: core.ELEMENT_PLANETS[0]!, PLANETS_MANY: core.ELEMENT_PLANETS[1]!,
    NO_PLANETS: core.ELEMENT_NO_PLANETS, ELEMENT_STRONG: core.ELEMENT_STRONG, STRONG_STEP: core.ELEMENT_STRONG_STEP,
    ELEMENT_MID: core.ELEMENT_MID, ELEMENT_WEAK: core.ELEMENT_WEAK, FEED_LINE: core.ELEMENT_FEED_LINE, ELEMENT_FEED: detail.ELEMENT_FEED,
    POLARITY_TITLE: core.POLARITY_TITLE, POLARITY_LINE: core.POLARITY_LINE, POLARITY_TEXT: core.POLARITY_TEXT,
    MODALITY_TITLE: core.MODALITY_TITLE, MODALITY_NAME: { cardinal: 'Кардинальний', fixed: 'Фіксований', mutable: 'Мутабельний' },
    MODALITY_LINE: core.MODALITY_LINE, MODALITY_ROLE: core.MODALITY_ROLE, MODALITY_TEXT: core.MODALITY_TEXT, MODALITY_MID: core.MODALITY_MID,
    MODALITY_EVEN: core.MODALITY_EVEN, MODALITY_WEAK: core.MODALITY_WEAK, WHY_ACTIVE: 'Вогонь і повітря (активні)',
    WHY_RECEPTIVE: 'Земля й вода (сприйнятливі)', WHY_MODALITY: '{M} хрест',
    RULE_ELEMENTS: 'рахуємо 10 планет за стихією знака; сильна — від 4, слабка — до 1',
    RULE_MODALITY: 'рахуємо 10 планет за хрестом знака; переважає — від 5',
  },
  aspects: {
    TITLE: 'Найточніші аспекти', INTRO: core.SECTION_INTRO.aspects, LABEL: mapValues(core.ASPECT_TEXT, ([label]) => label!),
    ITEM_TITLE: '{p1} — {label} — {p2} (орб {orb}°)', THEMES_LINE: 'Теми: «{a}» та «{b}». {general}', THEMES,
    GENERAL: mapValues(core.ASPECT_TEXT, ([, text]) => text!), PAIRS: pairTexts.ASPECT_PAIRS, SIGNS_JOIN: ', а ', HOW: figures.ASPECT_HOW,
    PLACES: figures.ASPECT_PLACES, SAME_HOUSE: figures.ASPECT_SAME_HOUSE.replace('{h}', '{nth}'),
    CONJ_SAME_HOUSE: figures.CONJ_SAME_HOUSE.map((text) => text.replace('{h}', '{nth}')), POINT_LABEL: figures.POINT_LABEL.replace('{h}', '{nth}'),
    ANGLE_LABEL: figures.ANGLE_LABEL.replace('{h}', '{nth}'), GENERATION_NOTE: figures.GENERATION_NOTE, ORB_EXACT: figures.ORB_EXACT,
    ORB_WIDE: figures.ORB_WIDE, STEP_HARD: figures.STEP_HARD, STEP_SOFT: figures.STEP_SOFT, STEP_SPARE_HARD: figures.STEP_SPARE_HARD,
    STEP_SPARE_SOFT: figures.STEP_SPARE_SOFT, STEP_LEAD_HARD: figures.STEP_LEAD_HARD, STEP_LEAD_SOFT: figures.STEP_LEAD_SOFT,
    RULE: '{n} основних аспектів із найменшим орбом (орбіси бібліотеки), без Десцендента, IC і пари Асцендент — MC',
  },
  houses: {
    TITLE: 'Доми вашої карти', INTRO: housesChart.HOUSES_INTRO, LEVELS: housesChart.HOUSES_LEVELS, STRONG_ONE: housesChart.STRONG_ONE,
    STRONG_MANY: housesChart.STRONG_MANY, ITEM_TITLE: '{nth}-й дім — {sign}', HOUSE_ABOUT: housesChart.HOUSE_ABOUT,
    HOUSE_ENTRY: housesChart.HOUSE_ENTRY, CUSP_LINE: housesChart.CUSP_LINE, CUSP: housesArt.CUSP, CUSP_DOT: housesArt.CUSP_DOT,
    HOUSE_LIFE: mapValues(housesChart.HOUSE_LIFE, (table) => mapValues(table, (text) => {
      const [life, step] = text.split(' Практично: ');
      return [life!, lowerFirst(step!)];
    })) as Record<string, Record<string, string[]>>,
    INTERCEPTED_LINE: housesChart.INTERCEPTED_LINE.replace('{house}', '{nth}'),
    INTERCEPTED_TWO: housesChart.INTERCEPTED_TWO.replace('{house1}', '{nth1}').replace('{house2}', '{nth2}'),
    PLANETS_ONE: housesArt.PLANETS_ONE.replace('{planet}', '{Planet}'), PLANETS_TWO: housesArt.PLANETS_FEW,
    PLANETS_TWO_SAME: 'Тут стоять дві планети, обидві {loc}.', PLANETS_MANY: housesArt.PLANETS_MANY.replace('{count}', '{Count}'),
    PLANETS_MANY_SAME: housesChart.PLANETS_SAME_SIGN[0]!.replace('{sign_loc}', '{loc}'), COUNT: housesArt.PLANETS_COUNT,
    ADDS_FIRST: housesChart.PLANET_ADDS_FIRST.replace('{planet} {sign_loc}', '{Planet}{loc}'),
    ADDS_NEXT: housesChart.PLANET_ADDS_NEXT.replace(' {sign_loc}', '{loc}'), ADDS_LAST: ', а ', EMPTY: housesArt.EMPTY,
    RULER: housesArt.RULER.replace('{house}', '{nth}'), RULER_SAME: housesArt.RULER_SAME.replace('{house}', '{nth}'),
    RULER_TRAD: housesArt.RULER_TRAD.replace('{house}', '{nth}'), RULER_TRAD_SAME: housesArt.RULER_TRAD_SAME.replace('{house}', '{nth}'),
    RULER_IN_HOUSE: housesChart.RULER_IN_HOUSE, STEP_CUSP: housesArt.STEP_CUSP, STEP_PLANET: '{Planet} у {nth}-му домі',
    STEP_RULER: housesArt.STEP_RULER.replace('{house}', '{nth}'), RULER_STEP: housesArt.RULER_STEP,
    WHY_INTERCEPTED: 'Перехоплений знак (цілком усередині дому): {sign}', WHY_EMPTY: 'У домі немає жодної з 10 планет',
    RULE: 'дім — від його куспіда до куспіда наступного; знак на куспіді задає тон, управитель цього знака показує, куди веде сфера',
  },
  minor: {
    ...minor, NEED_SAME: minor.NEED_SAME.replace('{h}', '{nth}'), NEED_ONE: minor.NEED_ONE.replace('{h}', '{nth}'),
    NEED_HOUSES: minor.NEED_HOUSES.replace('{h1}', '{n1}').replace('{h2}', '{n2}'), SCENE_FIRST: minor.SCENE_FIRST.replace('{h}', '{nth}'),
    SCENE_SAME: minor.SCENE_SAME.replace('{h}', '{nth}'), SCENE_SECOND: minor.SCENE_SECOND.replace('{h}', '{nth}'),
    STEP_HOUSE: minor.STEP_HOUSE.replace('{h}', '{nth}'), LINKED: { ...mapValues(minor.INST, () => minor.LINKED_DEFAULT), ...minor.LINKED },
    /** «з Марсом», «із Сонцем» — для квінтиля; «стоїть поруч із…» — завжди «із». */
    WITH: mapValues(minor.INST, (name) => `${z(name)} ${name}`), BESIDE: mapValues(minor.INST, (name) => `із ${name}`),
    FACT: mapValues(minor.FACT, (list) => list.map((text) => text.replace('{z} {b_inst}', '{with_b}'))),
    AGAIN: minor.AGAIN.replace('{z} {b_inst}', '{with_b}'), NEED_JOIN: '{x}, а {y}.', NEED_ALSO: '{x}. Водночас {y}.',
    RULE: 'квінтиль — 72°, напівсекстиль — 30°, орбіс до {orb}° (рахує бібліотека); обставини — основні аспекти до 4°',
  },
  portrait: {
    TITLE: 'Портрет карти', SYMBOL: base.SYMBOL, SIGN_THEME: base.SIGN_THEME, SIGN_KEYWORDS: base.SIGN_KEYWORDS, PLANET_KEYWORDS: base.PLANET_KEYWORDS,
    ELEMENT_KEYWORDS: base.ELEMENT_KEYWORDS, MODALITY_KEYWORDS: base.MODALITY_KEYWORDS, ANGLE_ON: shortAngle, QUOTED: '«{x}»',
    IMAGES: art.PORTRAIT_IMAGES, IMAGES_TWO: notime.PORTRAIT_TWO, IMAGES_SUN: notime.PORTRAIT_SUN, IMAGES_MOON: notime.PORTRAIT_MOON,
    PILLARS: art.PORTRAIT_PILLARS, ELEMENT: art.PORTRAIT_ELEMENT, ELEMENT_EVEN: art.PORTRAIT_ELEMENT_EVEN, ELEMENT_NAME: art.PORTRAIT_ELEMENT_GEN,
    ELEMENT_SHORT: art.PORTRAIT_ELEMENT_SHORT, MODALITY: art.PORTRAIT_MODALITY, MODALITY_EVEN: art.PORTRAIT_MODALITY_EVEN,
    MODALITY_NAME: { cardinal: 'кардинальний', fixed: 'фіксований', mutable: 'мутабельний' }, MODALITY_SHORT: art.PORTRAIT_MODALITY_SHORT,
    SUPPORT_TWICE: art.PORTRAIT_SUPPORT_TWICE, KEYWORDS_TITLE: art.PORTRAIT_KEYWORDS_TITLE, KEYWORDS_NOTE: art.PORTRAIT_KEYWORDS_NOTE,
    SHAPE: mapValues(base.CHART_SHAPES, ([title]) => lowerFirst(title!)),
    P_STELLIUM: 'скупчення планет {loc} ({theme})', P_STELLIUM_HOUSE: 'скупчення планет у {nth}-му домі', P_ANGLE: '{name} {on} ({core})',
    P_RULER: 'управитель карти {name} у {nth}-му домі', P_DOMINANT: 'домінанта {name} ({core})', P_SHAPE_HANDLE: '{shape}: ручка — {name}',
    P_CROSS: 'великий хрест', P_TSQUARE: 'тау-квадрат, вершина якого — {name}', P_GTRINE: 'великий тригон ({theme})',
    P_KITE: 'повітряний змій із точкою {names}', P_YOD: 'йод із вершиною {name}', P_RECEPTION: 'взаємна рецепція {a} — {b}',
    P_TIGHT: 'точний аспект {a} — {b} ({label})', P_ELEMENT: 'переважання стихії {gen}', P_ELEMENT_MISSING: 'відсутність стихії {gen}',
    P_SINGLETON: '{name} — єдиний голос стихії {gen}', P_UNASPECTED: 'відокремлений {name}',
    J_STELLIUM_HOUSE: 'скупчення планет у {nths} домах', J_HOUSE: '{nth}-му', J_TSQUARE: 'тау-квадрати, вершини яких — {names}',
    J_TSQUARE_SAME: '{n} тау-квадрати, вершина яких — {name}', J_YOD: 'йоди з вершинами {names}', J_YOD_SAME: '{n} йоди з вершиною {name}',
    J_GTRINE: '{n} великі тригони ({themes})', J_KITE: '{n} повітряні змії з точками {names}', J_KITE_ONE: '{n} повітряні змії з точкою {names}',
    RECEPTION_NEXT: ' і {a} — {b}', RECEPTION_SAME_FIRST: ' і {b}', COUNT: { 2: 'два', 3: 'три', 4: 'чотири' },
  },
  notime: {
    ...notime, TWO_TEXT: byGender(notime.TWO_TEXT, notime.TWO_TEXT_VENUS, notime.TWO_TEXT_SUN), RANGE: notime.TABLE_RANGE,
    PLANETS_QUOTED: '«Планети в знаках»', ASPECTS_QUOTED: '«Найточніші аспекти»',
    WHY_TWO: '{name}: о {time} — межа знаків {gen1} і {gen2}',
    RULE_TWO: 'знак планети на початку й наприкінці дня різний; момент переходу — за положеннями бібліотеки, з точністю до хвилини',
    RULE_ASC: 'Асцендент і доми рахуються від місцевого часу народження; без нього їх немає',
    RULE_HOUSES: 'відлік домів починається від Асцендента, а він залежить від часу народження',
  },
  reading: { SUMMARY: '', SUMMARY_NOTIME: '', DISCLAIMER: core.DISCLAIMER },
};

export const grammar = {
  smooth,
  /** «…і у стосунках» → «…і в стосунках» у реченнях про доми двох точок. */
  smoothPlaces: (text: string) => text.replaceAll(' і у ', ' і в '),
  tip: smooth,
  names: (parts: string[]) => parts.join(', '),
  and,
  countPlanets: (n: number) => `${(art.COUNT_WORDS as Record<string, string>)[n]} ${plural(n, 'планета', 'планети', 'планет')}`,
  countWord: (n: number) => (art.COUNT_WORDS as Record<string, string>)[n] ?? String(n),
  moderate: (n: number) => `${n} ${plural(n, 'планета', 'планети', 'планет')}`,
  closeAspects: (n: number) => `має ${n} ${plural(n, 'тісний аспект', 'тісні аспекти', 'тісних аспектів')}`,
  houseList: (nth: string[]) => `${and(nth.map((n) => `${n}-й`))} ${nth.length > 1 ? 'доми' : 'дім'}`,
  planetsBySign: (places: [name: string, sign: string][]) => places.map((place) => place.join(' ')).join(', '),
  retroVerbs: () => ({}),
  dropRepeat: { stop: 'тож', max: 70 },
  separateNeeds: (_x: string, y: string) => /^(ви|вам) /.test(y),
  date: (date: string) => date.split('-').reverse().join('.'),
};
