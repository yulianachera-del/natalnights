/** «Баланс стихій»: стихії, полярності й хрести десяти планет. */
import { fill } from '../../lib/texts.ts';
import { ELEMENTS, MODALITIES, type NatalView, balanceOf } from './facts.ts';
import { mapValues } from './map.ts';
import type { Voice } from './say.ts';
import type { Balance, ReadingItem, ReadingSection } from './types.ts';

export function balanceCounts(view: NatalView): Balance {
  const { elements, modalities } = balanceOf(view);
  return { elements: mapValues(elements, (planets) => planets.length), modalities: mapValues(modalities, (planets) => planets.length) };
}

export function balanceSection(view: NatalView, say: Voice): ReadingSection {
  const { t: { balance: T }, loc, mid, why } = say;
  const { elements, modalities } = balanceOf(view);
  const elementItems = ELEMENTS.map((e): ReadingItem => {
    const planets = elements[e];
    const n = planets.length;
    const listed = say.planetsBySign(planets.map((p) => [mid(p), loc[view.points[p].sign]]));
    return say.item({
      key: `element-${e}`, title: fill(T.ITEM_TITLE, { E: T.ELEMENT_NAME[e], n }),
      paragraphs: [[
        T.ELEMENT_ROLE[e], n ? fill(n > 1 ? T.PLANETS_MANY : T.PLANETS_ONE, { planets: listed }) : T.NO_PLANETS,
        ...(n >= 4 ? [T.ELEMENT_STRONG[e], T.STRONG_STEP[e]] : n <= 1 ? [T.ELEMENT_WEAK[e], fill(T.FEED_LINE, { feed: T.ELEMENT_FEED[e] })] : [T.ELEMENT_MID[e]]),
      ].join(' ')],
      why: [why.signs(view, T.ELEMENT_NAME[e], planets)], rule: T.RULE_ELEMENTS,
    });
  });
  const active = [...elements.fire, ...elements.air];
  const receptive = [...elements.earth, ...elements.water];
  const pole = active.length > receptive.length ? 'active' : active.length < receptive.length ? 'receptive' : 'equal';

  const counts = MODALITIES.map((m) => modalities[m].length);
  const top = Math.max(...counts);
  const [leader, rival] = MODALITIES.filter((m) => modalities[m].length === top);
  const even = !!rival || top - Math.min(...counts) <= 1;
  return {
    key: 'balance', title: T.TITLE, intro: T.INTRO, balance: balanceCounts(view),
    items: [
      ...elementItems,
      say.item({
        key: 'polarity', title: T.POLARITY_TITLE, why: [why.signs(view, T.WHY_ACTIVE, active), why.signs(view, T.WHY_RECEPTIVE, receptive)],
        paragraphs: [`${fill(T.POLARITY_LINE, { active: active.length, receptive: receptive.length })} ${T.POLARITY_TEXT[pole]}`],
      }),
      say.item({
        key: 'modality', title: T.MODALITY_TITLE, rule: T.RULE_MODALITY,
        paragraphs: [[
          fill(T.MODALITY_LINE, balanceCounts(view).modalities), T.MODALITY_ROLE,
          even ? T.MODALITY_EVEN : (top >= 5 ? T.MODALITY_TEXT : T.MODALITY_MID)[leader!],
          ...MODALITIES.filter((m) => modalities[m].length <= 1).map((m) => T.MODALITY_WEAK[m]),
        ].join(' ')],
        why: MODALITIES.map((m) => why.signs(view, fill(T.WHY_MODALITY, { M: T.MODALITY_NAME[m] }), modalities[m])),
      }),
    ],
  };
}
