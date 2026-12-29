/** Тексти прогресій, розкладені для збирання: спільне для обох мов. */
import type { Sign } from '../../lib/texts.ts';
import type progressions from '../../texts/en/progressions.json';
import { fill } from '../../lib/texts.ts';
import { mapValues } from '../reading/map.ts';
import type { Mover } from './progressions.ts';

type Tables = Pick<typeof progressions, 'MOON_SIGN' | 'MOON_HOUSE' | 'PHASE' | 'PLANET_SIGN' | 'SLOW_PHRASE' | 'SLOW_STEP' | 'SIGN_TONE' | 'PROG' | 'YOUR' | 'PAST_GO' | 'PAST_BACK'>;
interface Advice { text: string; step: string }

export function progressionDictionary(T: Tables, usual: { your: string; go: string; back: string }) {
  const pair = ([text, step]: string[]): Advice => ({ text: text!, step: step! });
  const own = (table: Partial<Record<string, string>>, planet: string, other: string) => table[planet] ?? other;
  const fast = mapValues(T.PLANET_SIGN, (signs) => mapValues(signs, pair));
  const slow = mapValues(T.SLOW_PHRASE, (phrase) => mapValues(T.SIGN_TONE, (tone, sign): Advice => ({ text: fill(phrase, { tone }), step: T.SLOW_STEP[sign] })));
  return {
    MOON_SIGN: mapValues(T.MOON_SIGN, pair), MOON_HOUSE: mapValues(T.MOON_HOUSE, pair), PHASE: T.PHASE.map(pair),
    /** Що означає планета в новому знаку. */
    CHANGE: { ...fast, ...slow } as Record<Mover, Record<Sign, Advice>>,
    /** «ваша», «перейшла», «повернулася» — за родом назви. */
    FORMS: mapValues(T.PROG, (_, planet) => ({ your: own(T.YOUR, planet, usual.your), go: own(T.PAST_GO, planet, usual.go), back: own(T.PAST_BACK, planet, usual.back) })) as Record<Mover, typeof usual>,
  };
}
