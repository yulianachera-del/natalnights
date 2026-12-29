/** Терміни словника в тексті: кожен підсвічується раз на розділ і має пояснення. Словник — лише українською. */
import glossary from '../../texts/uk/glossary.json' with { type: 'json' };
import type { Lang } from '../../lib/texts.ts';
import { pattern } from './pattern.ts';

/** Латинські скорочення — лише великими літерами. */
const LATIN = ['MC', 'IC'];
const TERMS = glossary.terms.flatMap(({ term, pattern: words }, index) =>
  (words ? [{ index, words: pattern(`(?<!\\w)(?:${words})`, LATIN.includes(term) ? 'g' : 'gi') }] : []));

export interface Found { start: number; end: number; term: number }
/** Знайдені терміни без перекриттів. Раніше в словнику — важливіший: «тау-квадрат» перед «квадратом». */
export function termsIn(text: string, lang: Lang): Found[] {
  if (lang !== 'uk') return [];
  const found: Found[] = [];
  for (const { index, words } of TERMS) {
    for (const { index: start, 0: word } of text.matchAll(words)) {
      const end = start + word.length;
      if (!found.some((x) => start < x.end && x.start < end)) found.push({ start, end, term: index });
    }
  }
  return found.sort((a, b) => a.start - b.start);
}
