/** Голос прогнозів: усе, що вміє голос розбору, і тексти прогнозів (f). */
import type { AspectKey, Lang } from '../../lib/texts.ts';
import { words } from '../../lib/words.ts';
import { type Shared, voice as readingVoice } from '../reading/say.ts';
import * as en from './en.ts';
import * as uk from './uk.ts';

type Dictionary = Shared<typeof en.dictionary, typeof uk.dictionary>;
const VOICES: Record<Lang, { dictionary: Dictionary; grammar: typeof en.grammar }> = { uk, en };

export type Voice = ReturnType<typeof voice>;
export function voice(lang: Lang) {
  const { dictionary, grammar } = VOICES[lang];
  const reading = readingVoice(lang);
  const { ASPECT } = reading.t.lines;
  /** «5 березня 2027» / «March 5, 2027». */
  const day = (date: string) => {
    const [year, month, d] = date.split('-').map(Number) as [number, number, number];
    return words(lang).day({ day: d, month, year }, 0);
  };
  return {
    ...reading, ...grammar, f: dictionary, day,
    /** «5 березня» / «March 5». */
    dayMonth: (date: string) => grammar.joinDays(day(date), '', false).a,
    /** Дати проміжку без повтору року й місяця: «З 5 до 12 березня 2027» / «From March 5 to 12, 2027». */
    spanDates: (start: string | null, end: string | null) => (start && end && start.slice(0, 4) === end.slice(0, 4)
      ? grammar.joinDays(day(start), day(end), start.slice(5, 7) === end.slice(5, 7)) : { a: start ? day(start) : '', b: end ? day(end) : '' }),
    aspectName: (aspect: AspectKey) => ASPECT[aspect as keyof typeof ASPECT],
  };
}
