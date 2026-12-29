/** Тексти соляра, розкладені для збирання: порада окремо від тлумачення. Таблиці обох мов однакові. */
import type art from '../../texts/en/solar_art.json';
import type more from '../../texts/en/solar_more.json';
import type base from '../../texts/en/solar.json';
import type { Planet } from '../natal/chart.ts';
import type { CorePoint, Nature } from '../reading/facts.ts';
import { mapValues } from '../reading/map.ts';

type Tables<T> = { [K in keyof T]: T[K] };
type ByNature = Partial<Record<Nature, string>>;

export function solarDictionary(
  solar: Pick<Tables<typeof base>, 'YEAR_RULER_HOUSE' | 'SR_PHASE' | 'SR_STEP' | 'SUN_STEP' | 'MOON_STEP' | 'ANGULAR_STEP'>,
  solarArt: Pick<Tables<typeof art>, 'RULER_FIRST_HOUSE'> & { MAIN_STEP: Record<string, ByNature> },
  solarMore: Pick<Tables<typeof more>, 'PAIR' | 'LIGHT_THEME' | 'RETRO' | 'FACET' | 'FACET_LIKE'>,
  tip: string, advice: (text: string) => string,
) {
  const parts = (text: string) => {
    const [body, step = ''] = text.split(tip) as [string, string?];
    return { text: body.trim(), step: advice(step) };
  };
  return {
    /** Після вступу «Управитель року в … домі соляра:» — він уже є в реченні про управителя. */
    YEAR_RULER_HOUSE: mapValues(solar.YEAR_RULER_HOUSE, (text, house) => {
      const { text: body, step } = parts(text);
      const rest = body.slice(body.indexOf(': ') + 2);
      return { text: house === '1' as unknown ? solarArt.RULER_FIRST_HOUSE + rest : rest, step };
    }),
    SR_PHASE: solar.SR_PHASE.map(([name, text]) => ({ name: name!, ...parts(text!) })),
    SR_STEP: mapValues(solar.SR_STEP, (steps, point) => mapValues(steps, (text, nature) => {
      const own = solarArt.MAIN_STEP[point]?.[nature];
      return own ? `${own}.` : advice(text);
    })),
    SUN_STEP: mapValues(solar.SUN_STEP, advice), MOON_STEP: mapValues(solar.MOON_STEP, advice), ANGULAR_STEP: mapValues(solar.ANGULAR_STEP, advice),
    PAIR: solarMore.PAIR as Partial<Record<string, Record<Nature, string>>>,
    LIGHT_THEME: solarMore.LIGHT_THEME as Partial<Record<CorePoint, string>>,
    RETRO: solarMore.RETRO as Partial<Record<CorePoint, string>>,
    FACET: solarMore.FACET as Partial<Record<string, string>>,
    FACET_LIKE: mapValues(solarMore.FACET_LIKE, (name) => name.toLowerCase()) as Partial<Record<CorePoint, Planet>>,
  };
}
