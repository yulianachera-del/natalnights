/** Українські тексти сумісності, зведені до назв і підстановок з en.ts, щоб складав їх один код. */
import notime from '../../texts/uk/notime.json' with { type: 'json' };
import synastry from '../../texts/uk/synastry.json' with { type: 'json' };
import { fill } from '../../lib/texts.ts';
import { lowerFirst, mapValues } from '../reading/map.ts';
import { dictionary as reading } from '../reading/uk.ts';
import type { Who } from './say.ts';

const { OTHER_GEN_PHRASE: THIS_PERSON, YOU_GEN, OTHER_GEN } = synastry;
const nth = (text: string) => text.replace(/\{(?:h|house)\}/, '{nth}');
const [NONE_THEIRS, NONE_YOURS] = notime.SYNASTRY_HOUSES_NONE as [string, string];

export const dictionary = {
  synastry: {
    ...synastry, YOU: 'ви', IN_COMPOSITE: '{planet} композиту', OVERLAY_ADDS_LAST: ', а ', OVERLAY_TITLE: '{nth}-й дім: {planets}',
    ELEMENT_WORD: mapValues(reading.balance.ELEMENT_NAME, lowerFirst),
    YOU_MORE: YOU_GEN, YOU_LESS: YOU_GEN, OTHER_MORE: OTHER_GEN, OTHER_LESS: OTHER_GEN,
    ASPECT_TITLE: '{a} (ви) → {b} ({other}): {aspect}', ORB: 'Орбіс {orb}°.', VERB: ['потрапляє', 'потрапляють'],
    HOUSES_THEIRS_TITLE: synastry.HOUSES_THEIRS_TITLE.replace('Ця людина', '{Other}'),
    OVERLAY_LINE: nth(synastry.OVERLAY_LINE), OVERLAY_LINE_YOURS: nth(synastry.OVERLAY_LINE_YOURS), OVERLAY_ADDS_FIRST: synastry.OVERLAY_ADDS_FIRST.replace('{planet}', '{Planet}'),
    HOUSES_NONE_NOTIME: { theirs: NONE_THEIRS, yours: NONE_YOURS }, SCORE_RANGE: notime.SCORE_RANGE, COMP_NOTIME: notime.COMP_NOTIME,
    NO_TIME_NOTE: notime.SYNASTRY_NOTE, NO_TIME_WHO: { you: 'Ви', other: '{label}', both: 'Ви і {label}' },
    COMPOSITE_INTRO: synastry.COMPOSITE_INTRO.replace('Бібліотека бере', 'Сайт бере'),
    COMP_SUN_TITLE: nth(synastry.COMP_SUN_TITLE), COMP_MOON_TITLE: nth(synastry.COMP_MOON_TITLE), COMP_PLANET_TITLE: nth(synastry.COMP_PLANET_TITLE),
    COMP_HOUSE_LINE: nth(synastry.COMP_HOUSE_LINE), COMP_FULL_TITLE: nth(synastry.COMP_FULL_TITLE), COMP_FULL_LINE: nth(synastry.COMP_FULL_LINE),
    COMP_CARDS: { sun: 'Сонце пари', moon: 'Місяць пари', ascendant: 'Асцендент пари' },
    GLANCE: ['Бал сумісності', "Зв'язків між планетами", 'Гармонійних / напружених', "З'єднань"],
    WHY_ELEMENTS_YOU: 'Стихії (ви): {line}', WHY_ELEMENTS_OTHER: 'Стихії ({label}): {line}',
    WHY_CUSP: 'Куспід {nth}-го дому: {place} ({who})', WHY_ASPECT: '{a} — {aspect} — {b}, орбіс {orb}',
    RULE_SCORE: 'бал Чіро Дішеполо: кожне правило додає свої бали',
    RULE_ASPECT: 'аспекти між картами — з орбісом до 6° (секстиль — до 5°); Уран, Нептун і Плутон — лише до особистих точок і з орбісом до 3°',
    RULE_HOUSE: 'планета однієї карти стоїть у тому домі іншої, між куспідами якого лежить її довгота',
    RULE_COMPOSITE: 'композит — середні точки двох карт; доми композиту — теж середні',
  },
};

const THIS_PERSON_AT = new RegExp(`(?<![\\p{L}'’])([уУвВ]) ${THIS_PERSON}`, 'gu');
export const grammar = {
  /** Підставляє значення й ім'я у формі «кого?»; без нього лишається «цієї людини». */
  tell(template: string, values: Record<string, string | number>, { label, genitive }: Who) {
    const text = fill(template, { ...values, label, other: label, Other: genitive ? label : 'Ця людина' });
    if (!genitive) return text;
    const [upper, lower] = /^[аеєиіїоуюя]/i.test(genitive) ? ['В', 'в'] : ['У', 'у'];
    return text.replace(THIS_PERSON_AT, (_, at: string) => `${at === at.toUpperCase() ? upper : lower} ${genitive}`).replaceAll(THIS_PERSON, genitive);
  },
  scoreRules: (rules: string[]) => rules.join('; '),
};
