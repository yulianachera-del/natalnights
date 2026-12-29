/** Тексти «Місяця», розкладені для збирання: мови дають свої відмінки, а будова таблиць однакова. */
import type month from '../../texts/en/month.json';
import type { AspectKey } from '../../lib/texts.ts';
import type { CorePoint, Nature } from '../reading/facts.ts';
import { mapValues } from '../reading/map.ts';

type Tables = { [K in keyof typeof month]: (typeof month)[K] };
/** «гармонійно торкається натального Сонця»; full — разом із тим, що ця точка показує. */
export interface Touch { short: string; full: string }

export function monthDictionary(
  T: Pick<Tables, 'VERB' | 'POINT_ROLE' | 'RESULT' | 'NEW_TITLE' | 'NEW_LEAD' | 'NEW_THEN' | 'NEW_START' | 'NEW_STEP' | 'FULL_TITLE' | 'FULL_LEAD' | 'FULL_THEN' | 'FULL_SEE' | 'FULL_STEP' | 'STATION_STEP'>,
  /** Дієслово аспекту з назвою точки в потрібному відмінку. */
  touch: (aspect: AspectKey, point: CorePoint) => Touch,
  step: (text: string) => string,
) {
  const byAspect = (point: CorePoint) => ({ conjunction: touch('conjunction', point), sextile: touch('sextile', point), square: touch('square', point), trine: touch('trine', point), opposition: touch('opposition', point) });
  const sentence = (text: string) => `${step(text)}.`;
  return {
    TOUCH: mapValues(T.POINT_ROLE, (_, point) => byAspect(point)),
    RESULT: mapValues(T.RESULT, (points) => mapValues(points, (natures) => mapValues(natures as Record<Nature, string[]>, ([result, advice]) => ({ result: result!, step: sentence(advice!) })))),
    NEW_TEXT: `${T.NEW_LEAD} ${T.NEW_THEN.replace('{start}', '{about}')}`, NEW_ABOUT: T.NEW_START, NEW_STEP: mapValues(T.NEW_STEP, sentence),
    FULL_TEXT: `${T.FULL_LEAD} ${T.FULL_THEN.replace('{see}', '{about}')}`, FULL_ABOUT: T.FULL_SEE, FULL_STEP: mapValues(T.FULL_STEP, sentence),
    STATION_STEP: mapValues(T.STATION_STEP, sentence),
  };
}
