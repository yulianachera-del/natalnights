/** Голос сумісності: усе, що вміє голос розбору, тексти сумісності (T) і згадки про іншу людину (tell). */
import type { AspectKey, Lang } from '../../lib/texts.ts';
import { type Shared, voice as readingVoice } from '../reading/say.ts';
import * as en from './en.ts';
import * as uk from './uk.ts';

/** Інша людина: підпис її карти, ім'я (якщо карта названа) і форма «кого?» для українських речень. */
export interface Who { label: string; name?: string; genitive?: string }

type Dictionary = Shared<typeof en.dictionary, typeof uk.dictionary>;
const VOICES: Record<Lang, { dictionary: Dictionary; grammar: typeof en.grammar }> = { uk, en };

export type Voice = ReturnType<typeof voice>;
export function voice(lang: Lang, who: Who) {
  const { dictionary, grammar } = VOICES[lang];
  const reading = readingVoice(lang);
  const { ASPECT } = reading.t.lines;
  return {
    ...reading, who, T: dictionary.synastry, scoreRules: grammar.scoreRules,
    tell: (template: string, values: Record<string, string | number> = {}) => grammar.tell(template, values, who),
    aspectName: (aspect: AspectKey) => ASPECT[aspect as keyof typeof ASPECT],
  };
}
