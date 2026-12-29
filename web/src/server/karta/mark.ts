/** Готує тексти до показу: виділяє головне, позначає терміни словника, значки й посилання. */
import type { Lang } from '../../lib/texts.ts';
import type { ForecastItem, ForecastLink, ForecastSection } from '../forecast/types.ts';
import type { HouseItem, Link, ReadingItem, ReadingSection } from '../reading/types.ts';
import { emphasize } from './emphasis.ts';
import { termsIn } from './glossary.ts';
import { glyphsIn } from './glyph-words.ts';
import type { Item, Paragraph, Piece, Section, Target } from './view.ts';

type AnyItem = ReadingItem | ForecastItem;
type AnySection = (ReadingSection | ForecastSection) & Partial<Pick<ReadingSection, 'balance' | 'minor' | 'showFirst'>> & Partial<Pick<ForecastSection, 'empty' | 'links'>>;
type AnyLink = Link | ForecastLink;
interface Range extends Omit<Exclude<Piece, string>, 'text'> { start: number; end: number }

const BADGE = /\s*\((найсильніший дім|сильний дім|strongest house|strong house)\)$/;
/** Розділи, показані на екрані іншого розділу: Марс — разом із рештою найближчих 12 місяців. */
export const PART_OF: Partial<Record<string, string>> = { mars: 'year' };
/** Стільки думок виділяємо в пункті з трьох і більше абзаців. */
const BOLD_PER_ITEM = 2;

/** Ділить текст на межах позначок; у посиланні терміни й значки не позначаємо. */
function cut(text: string, ranges: Range[]): Piece[] {
  const links = ranges.filter((r) => r.link);
  const all = ranges.filter((r) => r.link || !links.some((l) => r.start < l.end && l.start < r.end));
  const edges = [...new Set([0, text.length, ...all.flatMap((r) => [r.start, r.end])])].sort((a, b) => a - b);
  return edges.slice(1).map((end, i): Piece => {
    const start = edges[i]!;
    const part = text.slice(start, end);
    const inside = all.filter((r) => r.start <= start && end <= r.end);
    if (!inside.length) return part;
    const { glyph, ...rest } = Object.assign({}, ...inside.map(({ start: from, end: _, glyph: sign, ...mark }) => ({ ...mark, ...(sign && from === start && { glyph: sign }) }))) as Omit<Range, 'start' | 'end'>;
    return { text: part, ...(glyph && { glyph }), ...rest };
  });
}

/** kind — прогноз, до розділів якого ведуть посилання; у тлумаченні розділ і є екраном. */
export function marker(lang: Lang, kind?: string) {
  const targetOf = (link: AnyLink): Target => {
    if ('step' in link) return { view: link.step };
    return { view: kind ? `${kind}.${PART_OF[link.section] ?? link.section}` : link.section, ...(link.item && { item: link.item }) };
  };
  /** Кожне посилання — раз на пункт. */
  const linked = (text: string, links: AnyLink[], used: Set<AnyLink>): Range[] => links.flatMap((link) => {
    const start = used.has(link) ? -1 : text.indexOf(link.text);
    if (start < 0) return [];
    used.add(link);
    return [{ start, end: start + link.text.length, link: targetOf(link) }];
  });
  /** Кожен термін підсвічується раз на розділ. */
  const newTerms = (text: string, seen: Set<number>) => termsIn(text, lang).filter(({ term }) => !seen.has(term) && seen.add(term));
  const inText = (text: string, seen = new Set<number>(), links: AnyLink[] = [], used = new Set<AnyLink>()): Piece[] =>
    cut(text, [...newTerms(text, seen), ...linked(text, links, used)]);
  const withGlyphs = (text: string, seen?: Set<number>): Piece[] => cut(text, [...glyphsIn(text, lang), ...(seen ? newTerms(text, seen) : [])]);
  /** «Меркурій **ретроградний**»: зірочками позначено виділене. */
  const withBold = (text: string, links: AnyLink[] = []): Piece[] => {
    const parts = text.split('**');
    const used = new Set<AnyLink>();
    return parts.flatMap((part, i): Piece[] => (!part ? [] : i % 2 ? [{ text: part, bold: true }] : cut(part, linked(part, links, used))));
  };

  function item(x: AnyItem, seen: Set<number>, chain = false): Item {
    const badge = BADGE.exec(x.title);
    const title = x.title.replace(BADGE, '');
    const position = 'position' in x ? x.position : undefined;
    const several = x.paragraphs.length > 1 || position !== undefined || chain;
    let left = position !== undefined || x.paragraphs.length > 2 ? BOLD_PER_ITEM : 1;
    const used = { full: new Set<AnyLink>(), short: new Set<AnyLink>() };
    const heading = withGlyphs(title, seen);
    const facts = position === undefined ? undefined : inText(position, seen);
    const paragraphs = x.paragraphs.map((text, i): Paragraph => {
      const mode = x.modes?.[i] || undefined;
      const parts = emphasize(text, several ? (mode === 'short' ? 1 : left) : undefined, chain || position !== undefined);
      if (mode !== 'short') left -= parts.filter(({ bold }) => bold).length;
      return {
        ...(mode && { mode }),
        sentences: parts.map(({ text: part, bold, keep }) => ({
          pieces: inText(part, seen, x.links, used[mode === 'short' ? 'short' : 'full']), ...(bold && { bold }), ...(!keep && !bold && { rest: true as const }),
        })),
      };
    });
    return {
      key: x.key, title, heading, paragraphs, ...(badge && { badge: badge[1]! }), ...((x as HouseItem).strong && { strong: true as const }), ...(facts && { position: facts }),
      ...('list' in x && x.list && { list: x.list }), ...(x.image && { image: { text: x.image, ...(x.picture && { picture: x.picture }) } }),
      steps: x.steps.map(([label, text]) => ({ label, pieces: inText(text, seen, x.links, used.full) })),
      ...((x.why.length || x.rule) && { why: { facts: x.why.map((line) => withGlyphs(line)), ...(x.rule && { rule: x.rule }) } }),
    };
  }

  function section(x: AnySection, seen = new Set<number>()): Section {
    const { key, title, intro, showFirst, balance, minor, empty, links } = x;
    return {
      key, title, intro, items: x.items.map((one) => item(one, seen, key === 'minor')),
      ...(showFirst && { showFirst }), ...(balance && { balance }), ...(empty && !x.items.length && { empty: inText(empty, seen, links) }),
      ...(minor && { minor: section(minor, seen) }),
    };
  }
  return { item, section, inText, withGlyphs, withBold, targetOf };
}
