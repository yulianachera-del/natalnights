/** Те, що в бібліотеці рахується, а не пишеться: роки повільних планет, цифри аспектів, частота ретроградності. */
import { ASPECT_ANGLE, ASPECT_ORB, SIGN_ELEMENT, dignity, houseKind, naturalSign, rulers, signAhead } from '../lib/astrology.ts';
import { escapeHtml } from '../lib/html.ts';
import { type AspectKey, type House, type PlanetKey, type RetroKey, SIGNS, type Sign, type Texts, cap, fill } from '../lib/texts.ts';
import { words } from '../lib/words.ts';
import { type RetroPlanet, type SlowPlanet, retroStats, slowSpans } from './events.ts';
import { TODAY } from './settings.ts';

export const SLOW: PlanetKey[] = ['Uranus', 'Neptune', 'Pluto'];

/** Рядок «Роки»: найближче до сьогодні перебування повільної планети в знаку. */
export function yearsInSign(t: Texts, planet: PlanetKey, sign: Sign): string {
  if (!SLOW.includes(planet)) return '';
  const L = t.library;
  const day = (iso: string) => Date.parse(iso);
  const distance = (s: { from: string; to: string }) =>
    s.from > TODAY ? day(s.from) - day(TODAY) : s.to < TODAY ? day(TODAY) - day(s.to) : 0;
  const [span] = slowSpans(planet.toLowerCase() as SlowPlanet).filter((s) => SIGNS[s.sign] === sign)
    .sort((a, b) => distance(a) - distance(b));
  if (!span) return '';
  const template = span.from > TODAY ? L.YEARS_NEXT : span.to < TODAY ? L.YEARS_LAST : L.YEARS_NOW;
  return fill(template, { a: span.from.slice(0, 4), b: span.to.slice(0, 4) });
}

/** Гідність планети в знаку; нейтральне положення не пишемо. */
export function signPosition(t: Texts, planet: PlanetKey, sign: Sign): string {
  const found = dignity(planet, sign);
  return found ? `${cap(t.library.DIGNITY_NAME[found])}.` : '';
}

/** Тип дому, а якщо це радість чи природний дім планети — то й це. */
export function housePosition(t: Texts, planet: PlanetKey, house: House): string {
  const L = t.library;
  const natural = naturalSign(house);
  const parts = [L.HOUSE_KIND[houseKind(house)]];
  if (L.JOY[planet] === house) parts.push(L.JOY_LINE);
  if (rulers(natural).includes(planet)) parts.push(fill(L.NATURAL_LINE, { sign: t.sign.nom[natural] }));
  return `${cap(parts.join('; '))}.`;
}

const EXAMPLE_FROM = 10;                    // приклад аспекту — від 10° Овна

/** Які знаки поєднує аспект: порівнюємо стихії й хрести знаків на цій відстані. */
function signRelation(t: Texts, angle: number): string {
  const { ASPECT_REL: R, ASPECT_PAIRS, ELEMENTS: E, SIGNS_COUNT, SIGNS: S } = t.library;
  const steps = Math.floor(angle / 30);
  if (angle % 30) return fill(R.none, { signs: SIGNS_COUNT[String(steps) as keyof typeof SIGNS_COUNT], deg: words(t.lang).number(angle % 30) });
  if (steps === 0) return R.same;
  const other = signAhead('Ari', steps);
  const pairs = [[E.fire, E.air], [E.earth, E.water]].map(([a, b]) => fill(ASPECT_PAIRS, { a: a!, b: b! })).join(', ');
  if (SIGN_ELEMENT[other] === 'fire') return R.element;
  if (S[other].cross === S.Ari.cross) return steps === 6 ? fill(R.opposite, { pairs }) : R.cross;
  return SIGN_ELEMENT[other] === 'air' ? fill(R.friendly, { pairs }) : steps === 1 ? R.next : R.far;
}

export function aspectAngle(t: Texts, aspect: AspectKey) {
  return `${words(t.lang).number(ASPECT_ANGLE[aspect])}°`;
}
function aspectCircle(t: Texts, angle: number): string {
  if (!angle) return t.library.CIRCLE_ZERO;
  const gcd = (a: number, b: number): number => (b ? gcd(b, a % b) : a);
  const common = gcd(angle, 360);
  return fill(t.library.CIRCLE_PART, { part: `${angle / common}/${360 / common}` });
}
function aspectOrb(t: Texts, aspect: AspectKey): string {
  const { number } = words(t.lang);
  const natal = ASPECT_ORB.natal[aspect];
  if (natal) return fill(t.library.ORB_MAJOR, { natal: number(natal), transit: number(ASPECT_ORB.transit) });
  return aspect === 'quincunx' ? fill(t.library.ORB_YOD, { orb: number(ASPECT_ORB.yod) }) : fill(t.library.ORB_MINOR, { orb: number(ASPECT_ORB.minor) });
}
/** «Аспект у цифрах»: назва рядка й значення. */
export function aspectFacts(t: Texts, aspect: AspectKey): [string, string][] {
  const L = t.library;
  const angle = ASPECT_ANGLE[aspect];
  const example = angle ? fill(L.ASPECT_EXAMPLE_TEXT, {
    deg_a: EXAMPLE_FROM, sign_a: t.sign.gen.Ari, deg_b: (EXAMPLE_FROM + angle) % 30, sign_b: t.sign.gen[SIGNS[Math.floor((EXAMPLE_FROM + angle) / 30)]!],
  }) : '';
  const rows: [string, string][] = [
    [L.ASPECT_KIND, L.ASPECT_KINDS[L.ASPECTS[aspect].kind as keyof typeof L.ASPECT_KINDS]], [L.ASPECT_ANGLE, aspectAngle(t, aspect)],
    [L.ASPECT_CIRCLE, aspectCircle(t, angle)], [L.ASPECT_SIGNS, signRelation(t, angle)], [L.ASPECT_EXAMPLE, example],
    [L.ASPECT_ORB, aspectOrb(t, aspect)],
  ];
  return rows.filter(([, value]) => value);
}

/** «Ретроградність у цифрах»: як часто, як довго й у якої частки людей. */
export function retroFacts(t: Texts, planet: RetroKey): [string, string][] {
  const L = t.library;
  const { number } = words(t.lang);
  const { every, min, max, share } = retroStats(planet.toLowerCase() as RetroPlanet);
  const often = every < 365 ? fill(L.RETRO_EVERY_DAYS, { days: every })
    : every < 420 ? fill(L.RETRO_EVERY_YEAR, { days: every })
    : fill(L.RETRO_EVERY_YEARS, { years: number(Math.round((every / 365.2422) * 10) / 10) });
  return [
    [L.RETRO_COL_EVERY, often], [L.RETRO_COL_LONG, fill(L.RETRO_LONG_TEXT, { a: min, b: max })],
    [L.RETRO_COL_SHARE, fill(L.RETRO_SHARE_TEXT, { p: Math.round(share) })],
  ];
}

const DESCRIPTION_LIMIT = 170;              // довший опис пошуковик обріже
/** Найповніший опис, що вміщається в межу; варіанти — від довшого до коротшого. */
export const fitDescription = (...variants: string[]) =>
  variants.find((text) => escapeHtml(text).replace(/'/g, '&#x27;').length <= DESCRIPTION_LIMIT) ?? variants.at(-1)!;
