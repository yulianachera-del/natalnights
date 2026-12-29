/** Англійські тексти сумісності. Українські (uk.ts) зведено до тих самих назв і підстановок. */
import synastry from '../../texts/en/synastry.json' with { type: 'json' };
import { cap, fill } from '../../lib/texts.ts';
import { lowerFirst, mapValues } from '../reading/map.ts';
import type { Who } from './say.ts';

const { HOUSES_NONE_NOTIME: NONE } = synastry;

export const dictionary = {
  synastry: {
    ...synastry, YOU: 'you', IN_COMPOSITE: '{planet} (composite)', OVERLAY_ADDS_LAST: ', and ', OVERLAY_TITLE: '{nth} house: {planets}',
    ELEMENT_GIVE: mapValues(synastry.ELEMENT_GIVE, (text) => text.replace('{More}', '{more}')),
    YOU_MORE: synastry.YOU_HAVE, OTHER_MORE: synastry.OTHER_HAS,
    HOUSES_NONE_NOTIME: { theirs: NONE.False, yours: NONE.True },
    COMPOSITE_INTRO: synastry.COMPOSITE_INTRO.replace('The library takes', 'The site takes'),
    WHY_CUSP: 'Cusp of the {nth} house ({who}): {place}', WHY_ASPECT: '{a} — {aspect} — {b}, orb {orb}',
    RULE_SCORE: "Ciro Discepolo's relationship score: each rule adds its own points",
    RULE_ASPECT: 'aspects between the two charts have an orb of up to 6° (a sextile up to 5°); Uranus, Neptune and Pluto count only to personal points and within 3°',
    RULE_HOUSE: 'a planet is in the house between whose cusps its degree falls',
    RULE_COMPOSITE: 'the composite is built from the midpoints of the two charts',
  },
};

export const grammar = {
  /** Підставляє значення й згадку про іншу людину: ім'я карти або «this person». */
  tell(template: string, values: Record<string, string | number>, { label, name }: Who) {
    const other = name || 'this person';
    return fill(template, { ...values, label, other, Other: cap(other), others: `${other}'s`, Others: `${cap(other)}'s` });
  },
  /** Правила балу одним реченням. */
  scoreRules: ([first = '', ...rest]: string[]) => [first, ...rest.map((text) => (/^(?:One|Both) /.test(text) ? lowerFirst(text) : text))].join('; '),
};
