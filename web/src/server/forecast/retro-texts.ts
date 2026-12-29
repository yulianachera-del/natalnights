/** Тексти ретроградності, зібрані за планетами: спільне для обох мов. */
import type retro from '../../texts/uk/retro.json';
import type { Dict } from '../../lib/texts.ts';
import type { RetroPlanet } from '../events.ts';
import { lowerKeys, mapValues } from '../reading/map.ts';

type State = typeof retro.STATE;
type Tables = Pick<typeof retro, 'NAME' | 'FREQ' | 'THEMES' | 'GOOD' | 'CAREFUL'> & { PRONOUN: Dict; RETRO_ADJ: Dict; GEN: Dict; STATE: State; STATE_FEM: Partial<State> };
interface PlanetTexts { name: string; pronoun: string; themes: string; often: string; good: string; careful: string; state: State }

/** usual — займенник планет, для яких окремого немає. */
export function retroDictionary<T extends Tables>(texts: T, usual: string) {
  const { NAME, FREQ, THEMES, GOOD, CAREFUL, PRONOUN, STATE, STATE_FEM, RETRO_ADJ: _, GEN: _gen, ...rest } = texts;
  const of = (table: Dict) => lowerKeys(table);
  const [often, themes, good, careful, pronoun] = [of(FREQ), of(THEMES), of(GOOD), of(CAREFUL), of(PRONOUN)];
  const PLANET = mapValues(of(NAME), (name, key): PlanetTexts => ({
    name, pronoun: pronoun[key] ?? usual, themes: themes[key]!, often: often[key]!, good: good[key]!, careful: careful[key]!,
    state: key === 'venus' ? { ...STATE, ...STATE_FEM } : STATE,
  }));
  return { ...rest, PLANET: PLANET as Record<RetroPlanet, PlanetTexts> };
}
