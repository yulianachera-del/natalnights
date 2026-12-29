/** Тексти «Року по місяцях», розкладені для збирання: спільне для обох мов. */
import type year from '../../texts/en/year.json';
import { mapValues } from '../reading/map.ts';

type Tables = { [K in keyof typeof year]: (typeof year)[K] };

export function yearDictionary(
  T: Pick<Tables, 'STEP' | 'SUN_STEP' | 'ECL_STEP' | 'NAME' | 'SOLAR_POINT_NAME'> & { ECL_TYPE: { solar: Record<string, string>; lunar: Record<string, string> } },
  /** «повне сонячне затемнення»: name — у реченні, label — у переліку. */
  eclipse: (kind: 'solar' | 'lunar', type: string) => { name: string; label: string },
  step: (text: string) => string,
) {
  const types = (kind: 'solar' | 'lunar') => ({ ...mapValues(T.ECL_TYPE[kind], (type) => eclipse(kind, type)), partial: eclipse(kind, T.ECL_TYPE[kind].partial!) });
  return {
    ECLIPSE: { solar: types('solar'), lunar: types('lunar') }, SOLAR_NAME: { ...T.NAME, ...T.SOLAR_POINT_NAME },
    STEP: mapValues(T.STEP, (natures) => mapValues(natures, (steps) => steps.map(step))), SUN_STEP: mapValues(T.SUN_STEP, step), ECL_STEP: mapValues(T.ECL_STEP, step),
  };
}
