/** Значок перед назвою планети чи знака в заголовках: «☉ Сонце у ♓ Рибах». */
import { glyph, pointGlyph } from '../../lib/glyphs.ts';
import names from '../../texts/uk/names.json' with { type: 'json' };
import { type Lang, SIGNS } from '../../lib/texts.ts';
import { CHART_KEYS, isAngle } from '../natal/chart.ts';
import { voice } from '../reading/say.ts';
import { pattern } from './pattern.ts';

function matcher(lang: Lang): { words: Map<string, string>; find: RegExp } {
  const { short, nom } = voice(lang);
  const words = new Map([
    ...CHART_KEYS.filter((key) => !isAngle(key)).map((key) => [short(key), pointGlyph(key)] as const),
    ...SIGNS.flatMap((sign) => (lang === 'uk' ? names.SIGN_FORMS[sign] : [nom[sign]]).map((name) => [name, glyph(sign)] as const)),
  ]);
  const any = [...words.keys()].sort((a, b) => b.length - a.length).join('|');
  // «Full Moon», «Moon phase» — назва фази, а не планета
  const [before, after] = lang === 'en' ? ['(?<!\\b(?:[Ff]ull|[Nn]ew|balsamic|crescent|gibbous|quarter) )', '(?! phase)'] : ['', ''];
  return { words, find: pattern(`(?<![\\w'ʼ])${before}(?:${any})(?![\\w'ʼ])${after}`, 'g') };
}
const MATCHERS: Partial<Record<Lang, ReturnType<typeof matcher>>> = {};

export function glyphsIn(text: string, lang: Lang): { start: number; end: number; glyph: string }[] {
  const { words, find } = (MATCHERS[lang] ??= matcher(lang));
  return [...text.matchAll(find)].map(({ index, 0: word }) => ({ start: index, end: index + word.length, glyph: words.get(word)! }));
}
