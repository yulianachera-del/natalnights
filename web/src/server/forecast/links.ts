/** Обставини карти народження: з чим іще пов'язана точка, якої торкається планета, і якими домами вона управляє. */
import { cap, fill } from '../../lib/texts.ts';
import type { ChartKey, Planet } from '../natal/chart.ts';
import { type CorePoint, type NatalView, type Nature, coreAspects, houseOfPoint, isOuter, natureOf, ruledHouses } from '../reading/facts.ts';
import type { Memory } from './memory.ts';
import type { Voice } from './say.ts';

/** Орб аспектів карти народження, які згадуємо як обставини. */
const NATAL_ORB = 4;
const MAX_LINKS = 3;
const isAngle = (p: CorePoint) => p === 'ascendant' || p === 'medium_coeli';

export type Strain = 'open' | 'hard';
/** Чи вимагає аспект обережності: з'єднання — лише з гострою планетою. */
export const strainOf = (nature: Nature, sharp: boolean): Strain => (nature === 'hard' || (nature === 'conj' && sharp) ? 'hard' : 'open');

/** Тісні аспекти між точками однієї карти, від найточнішого. */
export const closeAspects = (view: NatalView, max = NATAL_ORB) => coreAspects(view).filter(({ a, b, orb }) => orb <= max && !(isOuter(a) && isOuter(b)))
  .sort((x, y) => x.orb - y.orb).map(({ a, b, aspect }) => ({ a, b, nature: natureOf(aspect) }));

/** Доми планети: спершу за сучасним управителем, тоді за традиційним; дім, де вона стоїть, не рахуємо. */
export const otherRuledHouses = (view: NatalView, planet: ChartKey, own = houseOfPoint(view, planet)) =>
  ruledHouses(view, planet).sort((x, y) => Number(x.old) - Number(y.old)).filter(({ house }) => house !== own).slice(0, 2);

export interface Touch {
  /** Точка карти, якої торкаються, і як саме. */
  natal: CorePoint;
  nature: Nature;
  sharp: boolean;
  /** Хто торкається: ідентифікатор для пам'яті, назва в реченні й точки, з якими ця планета в аспекті водночас. */
  actorId: ChartKey;
  actor: string;
  hits: Map<CorePoint, Nature>;
  when: string;
}

export function natalLinks(view: NatalView, { natal, nature, sharp, actorId, actor, hits, when }: Touch, memory: Memory, say: Voice): string[] {
  const { links: T } = say.f;
  const out: string[] = [];
  const here: string[] = [];
  const kind: Strain = nature === 'hard' ? 'hard' : 'open';
  let saidResult = false;
  for (const { a, b, nature: link } of closeAspects(view)) {
    if (a !== natal && b !== natal) continue;
    if (out.length >= MAX_LINKS) break;
    const other = a === natal ? b : a;
    const pair = [natal, other].sort();
    const hit = hits.get(other);
    const names: Record<string, string> = {};
    let template: string;
    let text: string;
    if (nature !== 'conj' && hit && hit !== 'conj') {
      if (!memory.once('both', actorId, ...pair)) continue;
      const how = nature !== hit ? 'mixed' : nature === 'soft' ? 'open' : 'hard';
      const calm = hit === 'soft' ? other : natal;
      text = memory.pick(how === 'mixed' ? T.HELP[calm] : T.ALSO[other][how]);
      template = memory.pickLink(T.BOTH_HIT[how], T.BOTH_MORE[how], here);
      Object.assign(names, { n_acc: say.accusative(natal, actorId), m_acc: say.accusative(other, actorId), calm_acc: say.accusative(calm, actorId), tense_inst: say.withPoint(calm === other ? natal : other) });
    } else {
      if (!memory.allow('natal', nature === 'conj' ? nature : kind, ...pair)) continue;
      const strained: Strain = link === 'hard' ? 'hard' : 'open';
      const key = kind === 'hard' ? (`hard:${link === 'soft' ? 'open' : link}` as const) : (`${nature === 'conj' ? 'conj' : 'open'}:${strained}` as const);
      const pool = kind === 'hard' ? (link === 'soft' ? T.HELP[other] : T.ALSO[other].hard) : T.ALSO[other][nature === 'conj' ? strained : 'open'];
      template = memory.pickLink(T.NATAL_ALSO[key], T.NATAL_MORE[key], here);
      text = memory.pick(pool);
    }
    here.push(template);
    let result = cap(text);
    if (template.includes('{Result}') && !saidResult && !text.startsWith(T.THIS)) {
      result = fill(T.RESULT, { text });
      saidResult = true;
    }
    out.push(fill(template, {
      Result: result, lead: T.NATAL_LEAD[out.length]!, n: say.mid(natal), rel: say.relation(link, other === actorId ? T.NATAL_WITH[other] : say.withPoint(other)),
      actor, text, Text: cap(text), when, When: cap(when), ...names,
    }));
  }
  if (!isAngle(natal)) {
    const strain = strainOf(nature, sharp);
    const rules = otherRuledHouses(view, natal as Planet).filter(({ house }) => memory.allow('natal house', strain, house));
    if (rules.length) out.push(fill(T.RULES_NATAL, { lead: out.length ? T.NATAL_NEXT : T.NATAL_LEAD[0]!, point: say.mid(natal), ...rulesText(rules, strain, memory, say) }));
  }
  return out;
}

/** «управляє 3-м домом, а за традицією й 11-м, тож…» */
export const rulesText = (rules: { house: number; old: boolean }[], strain: Strain, memory: Memory, say: Voice) => ({
  ...say.ruledHouses(rules), text: rules.map(({ house }) => memory.pick(say.f.links.RULED[house as 1][strain])).join(say.f.links.RULES_AND),
});

/** Місток перед обставинами, а додаткові — окремим абзацом, коли обставин багато. */
export function withBridge(bridges: string[], natal: CorePoint, links: string[], more: string[], memory: Memory, say: Voice): string[][] {
  const all = links.length && links.length + more.length > 1 ? [fill(memory.pick(bridges), { natal: say.f.links.NATAL_ACC[natal] }), ...links] : links;
  return all.length > 2 && more.length ? [all, more] : [[...all, ...more]];
}
