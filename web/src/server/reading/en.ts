/** Англійські тексти тлумачення. Українські (uk.ts) зведено до тих самих назв і підстановок. */
import aspects from '../../texts/en/aspects.json' with { type: 'json' };
import balance from '../../texts/en/balance.json' with { type: 'json' };
import base from '../../texts/en/base.json' with { type: 'json' };
import big3 from '../../texts/en/big3.json' with { type: 'json' };
import pairs from '../../texts/en/big3_pairs.json' with { type: 'json' };
import houses from '../../texts/en/houses.json' with { type: 'json' };
import minor from '../../texts/en/minor.json' with { type: 'json' };
import notime from '../../texts/en/notime.json' with { type: 'json' };
import planets from '../../texts/en/planets.json' with { type: 'json' };
import portrait from '../../texts/en/portrait.json' with { type: 'json' };
import { type House, cap } from '../../lib/texts.ts';
import type { Planet } from '../natal/chart.ts';
import { joinLast, lowerFirst, mapValues } from './map.ts';

const and = (parts: string[]) => joinLast(parts, ' and ');
/** Назви точок усередині речення; у заголовках артикль зникає. */
const POINT = { ...mapValues(big3.OTHER, ([name]) => name!), descendant: 'the Descendant', imum_coeli: 'the IC' };
const HOUSE_STEP: Record<Planet, Record<House, string>> = { sun: big3.SUN_HOUSE_STEP, moon: big3.MOON_HOUSE_STEP, ...planets.HOUSE_STEP };
const samePlanets = (text: string) => mapValues(big3.OTHER, () => text) as Record<Planet, string>;
const count = (n: number) => (base.COUNT_WORDS as Record<string, string>)[n] ?? String(n);

const { aspects: CLOSE_ASPECTS, ...DOMINANT_WHY } = base.DOMINANT_WHY;

export const dictionary = {
  /** Назви точок і рядки «чому так». */
  lines: {
    POINT,
    NAME: mapValues(POINT, (name) => cap(name.replace(/^the /, ''))),
    ASPECT: { ...base.ASPECT_NAME, quintile: 'quintile', 'semi-sextile': 'semi-sextile' },
    POSITION: '{planet}: {deg} {sign}{house}{retro}', HOUSE_SUFFIX: ', {nth} house', RETROGRADE: ', retrograde',
    ASPECT_LINE: '{a} — {aspect} — {b}, orb {orb}', ORB_TINY: 'under 0.1',
    CUSP: 'Cusp of the {nth} house: {place}', RULER: base.WHY_SIGN_RULER, RULER_OLD: base.WHY_SIGN_RULER_TRAD,
    COUNT: '{label}: {n} of 10', STEPS_TITLE: base.STEPS_TITLE,
  },
  base: {
    ...base, DOMINANT_WHY, HOUSE_STEP, HOUSE_APPLY: big3.HOUSE_APPLY, BALANCE_NOTE: balance.BALANCE_NOTE, BALANCE_QUOTED: balance.BALANCE_QUOTED,
    DOMINANT_LEAD: samePlanets(base.DOMINANT_LEAD), DOMINANT_LEAD_PLAIN: samePlanets(base.DOMINANT_LEAD_PLAIN),
    UNASPECTED_LEAD: samePlanets(base.UNASPECTED_LEAD), AREA_IN: base.HOUSE_AREA,
    ELEMENT_GEN: base.ELEMENT, MODALITY_ADJ: base.MODALITY, WHY_MODALITY: '{M}', KITE_COUNT: base.COUNT_WORDS as Record<string, string>,
    AT: ' ({loc})', AT_HOUSE: ' ({loc}, {h} house)', PHASE_HOUSE: ', in the {h} house', NEED_ITEM: 'to {need}',
    GIFTS_JOIN: '; ', MODERATE_LAST: ' and ',
  },
  big3: {
    ...big3, PAIR_DEEP: pairs.PAIR_DEEP, RULES_HOUSE: 'the {h} ({topic})', RULES_LAST: ' and ',
    SELF_FORMS: mapValues(big3.SELF_FORMS, (forms): Record<string, string> => ({ ...forms, Self: cap(forms.self) })),
  },
  planets: { ...planets, RULES_HOUSE: '{nth} ({topic})', THIS: ['', ''], WHOSE: { ...mapValues(planets.NAME, (name) => `${name}'s`), ...planets.WHOSE } },
  balance: { ...balance, MODALITY_NAME: mapValues(balance.MODALITY_NAME, cap) },
  aspects: { ...aspects, THEMES: base.ASPECT_THEMES, GENERAL: base.ASPECT_GENERAL, SIGNS_JOIN: ', while ' },
  houses: {
    ...houses, COUNT: houses.COUNT as Record<string, string>, HOUSE_LIFE: houses.HOUSE_LIFE as Record<string, Record<string, string[]>>,
    ADDS_LAST: ', and ',
  },
  minor: {
    ...minor, NAME_INST: minor.NAME, LINKED: mapValues(minor.OTHER, () => ''), INST: mapValues(minor.OTHER, (_, p) => POINT[p]),
    WITH: mapValues(minor.OTHER, (_, p) => POINT[p]), BESIDE: mapValues(minor.OTHER, (_, p) => POINT[p]),
  },
  portrait: {
    ...portrait, ANGLE_ON: portrait.ANGLE_ON, SHAPE: mapValues(base.CHART_SHAPES, ([, label]) => lowerFirst(label!)),
    J_KITE_ONE: portrait.J_KITE, J_HOUSE: '{nth}', RECEPTION_NEXT: `; ${portrait.P_RECEPTION}`, RECEPTION_SAME_FIRST: `; ${portrait.P_RECEPTION}`,
    COUNT: base.COUNT_WORDS as Record<string, string>, QUOTED: '“{x}”', ELEMENT_NAME: base.ELEMENT, MODALITY_NAME: base.MODALITY,
  },
  notime: {
    ...notime, TWO_TITLE: notime.TWO_TITLE.replace('{sign2}', '{name2}'), TWO_TEXT: samePlanets(notime.TWO_TEXT), RANGE: '{a}–{b}',
  },
  reading: {
    SUMMARY: "Your chart in a few images and its main accents. Step by step, the reading then goes through the chart's foundations, your Sun, Moon and Ascendant, the elements, the planets, the houses and the closest aspects.",
    SUMMARY_NOTIME: "Your chart in a few images and its main accents. Step by step, the reading then goes through the chart's foundations, your Sun and Moon, the elements, the planets and the closest aspects.",
    DISCLAIMER: 'Astrology is a tool for reflection, not a prediction or a diagnosis. For decisions about health, money or the law, talk to a specialist.',
  },
};

export const grammar = {
  smooth: (text: string) => text,
  smoothPlaces: (text: string) => text,
  /** Завершення поради в домах і мінорних аспектах. */
  tip: cap,
  names: and,
  and,
  countPlanets: (n: number) => cap(count(n)),
  countWord: (n: number) => cap(count(n)),
  moderate: (n: number) => count(n),
  closeAspects: (n: number) => CLOSE_ASPECTS.replace('{n}', count(n)).replace('{s}', n === 1 ? '' : 's'),
  houseList: (nth: string[]) => `the ${and(nth)} house${nth.length > 1 ? 's' : ''}`,
  /** «The Sun and Mercury in Aries, and Venus in Taurus»: планети одного знака разом. */
  planetsBySign(places: [name: string, sign: string][]) {
    const groups = Map.groupBy(places, ([, sign]) => sign);
    const parts = [...groups].map(([sign, items]) => `${and(items.map(([name]) => name))} ${sign}`);
    return groups.size > 1 && [...groups.values()].some((items) => items.length > 1) ? joinLast(parts, ', and ') : and(parts);
  },
  retroVerbs: (n: number): Record<string, string> => ({ are: n > 1 ? 'are' : 'is', they: n > 1 ? 'they seem' : 'it seems' }),
  /** Прибирає назву точки на початку, якщо речення вже почалося з неї. */
  dropRepeat: { stop: ' so ', max: 80 },
  separateNeeds: (x: string, y: string) => `${x} ${y}`.split(/\s+/).length > 20,
  date: (date: string) => {
    const [y, m, d] = date.split('-').map(Number);
    return `${d} ${['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][m! - 1]} ${y}`;
  },
};
