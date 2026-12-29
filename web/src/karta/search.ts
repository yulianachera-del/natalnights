/** Пошук у тлумаченні: слово в будь-якій формі, а разом із ним — слова тієї самої теми. */
import DATA from '../texts/uk/search.json' with { type: 'json' };
import type { Item, Section } from '../server/karta/view.ts';
import { plain, sentencesOf } from './paragraphs.ts';
import type { Kind } from './steps.ts';

export interface Source { view: string; kind: Kind | 'reading'; section: Section }
interface Block { label: string; sentences: string[] }
interface Entry { view: string; kind: Source['kind']; section: string; item: Item; blocks: Block[] }
interface Group { word: string; direct: RegExp; theme?: { words: string[]; match: RegExp } }
export interface Hit { entry: Entry; label: string; parts: { text: string; mark: boolean }[]; inShort: boolean }
export interface Found { groups: Group[]; hits: Hit[]; total: number; isPartial: boolean }

const MAX_HITS = 60;
/** Довжина уривка в словах: довший текст скорочуємо до вікна навколо збігу. */
const [LONG, WINDOW] = [55, 40];
const stopwords = new Set(DATA.stopwords);
const refers = new Set(DATA.refers);

/** Довжина не змінюється: місця збігів у тексті лишаються ті самі. */
export const norm = (text: string) => text.toLowerCase().replace(/[’ʼ`]/g, "'").replace(/ё/g, 'е');
const stem = (word: string) => {
  const w = norm(word).replace(/^'+|'+$/g, '');
  const end = DATA.endings.find((x) => w.endsWith(x) && w.length - x.length >= 3);
  return end ? w.slice(0, -end.length) : w;
};
const LETTER = "[\\p{L}\\p{N}_']";
const escape = (text: string) => text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const wordPattern = (base: string) => `(?<!${LETTER})${escape(base)}${LETTER}${base.length <= 4 ? '{0,4}' : '*'}(?!${LETTER})`;
/** «дохід$» — лише ціле слово, «грош» — початок слова. */
const themePattern = (pattern: string) => (pattern.endsWith('$') ? `(?<!${LETTER})${pattern.slice(0, -1)}(?!${LETTER})` : `(?<!${LETTER})${escape(pattern)}${LETTER}*`);

function themeOf(word: string) {
  const [s, w] = [stem(word), norm(word)];
  return DATA.themes.find(({ name, words, triggers }) => [stem(name), ...words.filter((x) => !x.includes(' ')).map(stem), ...triggers].map(norm)
    .some((t) => s === t || w === t || (t.length >= 3 && s.startsWith(t)) || (s.length >= 4 && t.startsWith(s))));
}
export function parse(query: string): Group[] {
  const words = norm(query).match(/[\p{L}\p{N}_']+/gu) ?? [];
  return [...new Set(words)].filter((w) => !stopwords.has(w) && w.length >= 2 && !/^\d+$/.test(w)).map((word) => {
    const theme = themeOf(word);
    return {
      word, direct: new RegExp(wordPattern(stem(word)), 'gu'),
      ...(theme && { theme: { words: theme.words, match: new RegExp(theme.match.map(themePattern).join('|'), 'gu') } }),
    };
  });
}

function entriesOf(sources: Source[], stepsLabel: string): Entry[] {
  return sources.flatMap(({ view, kind, section }) => [...section.items, ...(section.minor?.items ?? [])].map((item) => ({
    view, kind, section: section.title, item,
    blocks: [
      ...(item.position ? [{ label: '', sentences: [plain(item.position)] }] : []),
      ...item.paragraphs.filter(({ mode }) => mode !== 'short').map(({ sentences }) => ({ label: '', sentences: sentences.map(({ pieces }) => plain(pieces).trim()) })),
      ...item.steps.map(({ label, pieces }) => ({ label: label ? `${stepsLabel} · ${label.replace(/:$/, '')}` : stepsLabel, sentences: [plain(pieces)] })),
    ],
  })));
}

const count = (match: RegExp | undefined, text: string) => (match ? (norm(text).match(match)?.length ?? 0) : 0);
function score({ item, blocks }: Entry, groups: Group[]) {
  const texts = blocks.map(({ sentences }) => sentences.join(' '));
  let [matched, total] = [0, 0];
  for (const { direct, theme } of groups) {
    const inTitle = count(direct, item.title);
    const exact = texts.reduce((n, text) => n + Math.min(count(direct, text), 3), 0);
    const themed = texts.reduce((n, text) => n + Math.min(count(theme?.match, text), 2), 0) + count(theme?.match, item.title);
    if (inTitle || exact || themed) matched++;
    total += inTitle * 6 + Math.min(exact, 6) * 3 + Math.min(themed, 6);
  }
  return { matched, total };
}
function marksIn(text: string, groups: Group[]): [from: number, to: number][] {
  const low = norm(text);
  const spans = groups.flatMap(({ direct, theme }) => [direct, ...(theme ? [theme.match] : [])]).flatMap((match) => [...low.matchAll(match)].map((m): [number, number] => [m.index, m.index + m[0].length]));
  spans.sort((a, b) => a[0] - b[0] || b[1] - a[1]);
  return spans.reduce<[number, number][]>((out, span) => (out.length && span[0] < out.at(-1)![1] ? out : [...out, span]), []);
}
/** «Це», «він», «тому» без попереднього речення незрозумілі. */
const refersBack = (sentence: string) => {
  const low = norm(sentence);
  return DATA.follows.some((x) => low.startsWith(x)) || low.split(/\s+/).slice(0, 3).some((w) => refers.has(w.replace(/^[,.;:—«»()]+|[,.;:—«»()]+$/g, '')));
};
function trimmed(text: string, groups: Group[]): string {
  const words = text.split(/\s+/);
  if (words.length <= LONG) return text;
  const mark = marksIn(text, groups)[0];
  const first = mark ? text.slice(0, mark[0]).split(/\s+/).filter(Boolean).length : 0;
  const start = Math.max(0, Math.min(first - Math.floor(WINDOW / 3), words.length - WINDOW));
  return `${start ? '… ' : ''}${words.slice(start, start + WINDOW).join(' ')}${start + WINDOW < words.length ? ' …' : ''}`;
}
function hitOf(entry: Entry, groups: Group[]): Hit {
  const flat = entry.blocks.flatMap(({ label, sentences }, block) => sentences.map((text) => ({ label, text, block })));
  let [best, top] = [0, [0, 0]];
  flat.forEach(({ text }, i) => {
    const now = [groups.reduce((n, x) => n + count(x.direct, text), 0), groups.reduce((n, x) => n + count(x.theme?.match, text), 0)];
    if (now[0]! > top[0]! || (now[0] === top[0] && now[1]! > top[1]!)) [best, top] = [i, now];
  });
  let start = best;
  while (start > 0 && best - start < 3 && flat[start - 1]!.label === flat[start]!.label && refersBack(flat[start]!.text)) start--;
  const text = trimmed(flat.slice(start, best + 1).map((x) => x.text).join(' '), groups);
  const parts: Hit['parts'] = [];
  let at = 0;
  for (const [from, to] of marksIn(text, groups)) {
    parts.push({ text: text.slice(at, from), mark: false }, { text: text.slice(from, to), mark: true });
    at = to;
  }
  parts.push({ text: text.slice(at), mark: false });
  const short = new Set(entry.item.paragraphs.flatMap((x) => sentencesOf(x, true)).map(({ pieces }) => plain(pieces).trim()));
  const { label = '', text: found = '' } = flat[best] ?? {};
  return { entry, label, parts: parts.filter((x) => x.text), inShort: label !== '' || found === plain(entry.item.position ?? []) || short.has(found) };
}

export function search(sources: Source[], query: string, stepsLabel: string): Found {
  const groups = parse(query);
  const scored = groups.length ? entriesOf(sources, stepsLabel).map((entry, order) => ({ entry, order, ...score(entry, groups) })) : [];
  const whole = scored.filter(({ matched }) => matched === groups.length);
  const isPartial = !whole.length && groups.length > 1 && scored.some(({ matched }) => matched > 0);
  const found = isPartial ? scored.filter(({ matched }) => matched > 0) : whole;
  const shown = [...found].sort((a, b) => b.total - a.total).slice(0, MAX_HITS).sort((a, b) => a.order - b.order);
  return { groups, hits: shown.map(({ entry }) => hitOf(entry, groups)), total: found.length, isPartial };
}
