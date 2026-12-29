/** «Портрет карти»: образи Сонця, Місяця й Асцендента, опори, ключові слова й баланс одним поглядом. */
import { fill } from '../../lib/texts.ts';
import { balanceCounts } from './balance.ts';
import type { Finding } from './base.ts';
import { type Main, mainArt, mainPoints } from './big-three.ts';
import { HEMISPHERES, type NatalView, inHemisphere } from './facts.ts';
import { lowerFirst, mapValues, unique } from './map.ts';
import type { Voice } from './say.ts';
import type { Balance, Portrait, Support } from './types.ts';

const MAX_WORDS = 7;
const MAX_SUPPORTS = 3;

/** Слова від найвагоміших акцентів: спершу перше слово кожного, тоді друге, тоді третє. */
function keywords(view: NatalView, found: Finding[], { t: { portrait: T } }: Voice): string[] {
  const own = { sun: 4.2, moon: 3.9, ascendant: 3.9 };
  const sources = [
    ...found.map(({ weight, words = [] }) => ({ weight, words })), ...mainPoints(view).map((key) => ({ weight: own[key], words: T.SIGN_KEYWORDS[view.points[key]!.sign] })),
  ].sort((a, b) => b.weight - a.weight);
  return unique([0, 1, 2].flatMap((round) => sources.flatMap(({ words }) => words[round] ?? []))).slice(0, MAX_WORDS);
}

/** Рядок опори; кілька однакових фігур зливаються в один: «тау-квадрати, вершини яких — Марс і Сатурн». */
function supportText(group: Finding[], { t: { portrait: T }, and, nth }: Voice): string {
  const [first, ...more] = group;
  if (!more.length) return first!.pillar!;
  const n = T.COUNT[group.length] ?? String(group.length);
  const parts = unique(group.flatMap((f) => f.parts ?? []));
  const names = and(parts.map(String));
  const one = parts.length === 1;
  switch (first!.kind) {
    case 'stellium-house': return fill(T.J_STELLIUM_HOUSE, { nths: and(parts.map(Number).sort((a, b) => a - b).map((h) => fill(T.J_HOUSE, { nth: nth(h) }))) });
    case 'tsquare': return fill(one ? T.J_TSQUARE_SAME : T.J_TSQUARE, { n, names, name: names });
    case 'yod': return fill(one ? T.J_YOD_SAME : T.J_YOD, { n, names, name: names });
    case 'gtrine': return fill(T.J_GTRINE, { n, themes: parts.join('; ') });
    case 'kite': return fill(one ? T.J_KITE_ONE : T.J_KITE, { n, names });
    case 'reception': return first!.pillar! + more.map(({ parts: [a, b] = [] }) => fill(a === parts[0] ? T.RECEPTION_SAME_FIRST : T.RECEPTION_NEXT, { a: a!, b: b! })).join('');
    default: return group.map((f) => f.pillar).join('; ');
  }
}
/** Три найвагоміші опори з різними символами; точки, про які вже сказано, другої опори не дають. */
function supports(found: Finding[], say: Voice): Support[] {
  const chosen = new Map<string, Finding[]>();
  const used = new Set<string>();
  for (const f of found) {
    if (!f.symbol || !f.pillar || (f.planets.length && f.planets.every((p) => used.has(p)))) continue;
    const same = chosen.get(f.symbol);
    if (same) same.push(f);
    else chosen.set(f.symbol, [f]);
    f.planets.forEach((p) => used.add(p));
    if (chosen.size === MAX_SUPPORTS && !same) break;
  }
  const names: Partial<Record<string, string>> = say.t.portrait.SYMBOL;
  return [...chosen].map(([symbol, group]) => ({ symbol, name: names[symbol]!, text: supportText(group, say), count: group.length }));
}

function summary({ bigThree, supports, balance }: Omit<Portrait, 'summary'>, { t: { portrait: T, base }, and }: Voice): string {
  const image = Object.fromEntries(bigThree.map((x) => [x.point, lowerFirst(x.image.replace(/\.$/, ''))])) as Partial<Record<Main, string>>;
  const { sun, moon, ascendant: asc } = image;
  const top = <K extends string>(counts: Record<K, number>) => (Object.entries(counts) as [K, number][]).toSorted((a, b) => b[1] - a[1]);
  const parts = [
    sun && moon ? fill(asc ? T.IMAGES : T.IMAGES_TWO, { sun, moon, asc: asc ?? '' }) : sun ? fill(T.IMAGES_SUN, { image: sun }) : moon && fill(T.IMAGES_MOON, { image: moon }),
    supports.length > 0 && fill(T.PILLARS, { pillars: and(supports.map(({ name }) => fill(T.QUOTED, { x: name }))) }),
  ];
  if (balance) {
    const [[element, planets]] = top(balance.elements) as [[keyof typeof T.ELEMENT_NAME, number]];
    const [[modality, n], [, next]] = top(balance.modalities) as [[keyof typeof T.MODALITY_NAME, number], [string, number]];
    parts.push(
      planets >= 5 ? fill(T.ELEMENT, { name: T.ELEMENT_NAME[element], n: planets, short: T.ELEMENT_SHORT[element] }) : T.ELEMENT_EVEN,
      n >= 5 && n > next ? fill(T.MODALITY, { adj: T.MODALITY_NAME[modality], n, short: T.MODALITY_SHORT[modality] }) : T.MODALITY_EVEN,
    );
  }
  return parts.filter(Boolean).join(' ');
}

/** changed — Сонце й Місяць, чий знак без часу народження невідомий: їхніх образів у портреті немає. */
export function portrait(view: NatalView, found: Finding[], say: Voice, changed: readonly string[] = []): Portrait {
  const balance: Balance | null = changed.length ? null : balanceCounts(view);
  const parts = {
    keywords: keywords(view, found, say), supports: supports(found, say), balance,
    hemispheres: view.cusps && mapValues(HEMISPHERES, (_, half) => inHemisphere(view, half).length),
    bigThree: mainPoints(view).filter((key) => !changed.includes(key)).map((point) => {
      const { sign } = view.points[point]!;
      return { point, sign, image: mainArt(point, say)[sign][1]!, picture: `${point}:${sign}` };
    }),
  };
  return { ...parts, summary: summary(parts, say) };
}
