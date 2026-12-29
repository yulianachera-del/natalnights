/**
 * Події неба для сторінок сайту: переходи між знаками, фази Місяця, затемнення, розвороти планет.
 * Усе рахує Swiss Ephemeris під час збирання сайту; хвилини — від 1970-01-01 UTC.
 */
import { DAY_MS } from '../lib/dates.ts';
import { angleDiff, norm360 } from '../lib/zodiac.ts';
import { eclipsesFrom, position, type Point } from './ephemeris.ts';

export const FIRST_YEAR = 1920;            // роки, для яких є переходи між знаками
export const LAST_YEAR = 2040;
const PHASES_FROM = 2015;

export interface Ingress { minute: number; sign: number; from: number }
export interface Ingresses { start: number; items: Ingress[] }

/** Крок пошуку, доби: менший за найкоротшу петлю через межу знака або розворот. */
const STEP: Record<Point, number> = {
  sun: 3, moon: 0.5, mercury: 0.5, venus: 1, mars: 2, jupiter: 4, saturn: 5, uranus: 7, neptune: 7, pluto: 7,
  chiron: 2, mean_node: 2, mean_lilith: 2,
};

const minuteOf = (utc: number) => Math.round(utc / 60_000);
const yearStart = (year: number) => Date.UTC(year, 0, 1);
const longitude = (point: Point, utc: number) => position(point, utc).longitude;

/** Мить, коли f міняє знак між a і b (метод Іллінойс — січні з обмеженням), з точністю до 20 мс. */
function root(f: (utc: number) => number, a: number, b: number): number {
  let fa = f(a);
  let fb = f(b);
  if (fa === 0) return a;
  for (let i = 0; i < 60 && b - a > 20; i++) {
    let mid = b - (fb * (b - a)) / (fb - fa);
    if (!(mid > a && mid < b)) mid = (a + b) / 2;
    const fm = f(mid);
    if (fm === 0) return mid;
    if (fm < 0 === fa < 0) {
      // той самий кінець двічі поспіль — далі ділимо навпіл, інакше відрізок звужується лише з одного боку
      a = mid; fa = fm; fb /= 2;
    } else {
      b = mid; fb = fm; fa /= 2;
    }
  }
  return (a + b) / 2;
}

/** Переходи точки між знаками від мити from до to. */
function crossings(point: Point, from: number, to: number): { utc: number; sign: number; from: number }[] {
  const out: { utc: number; sign: number; from: number }[] = [];
  const at = (utc: number) => {
    const { longitude, speed } = position(point, utc);
    return { utc, speed, sign: Math.floor(longitude / 30) };
  };
  const walk = (a: ReturnType<typeof at>, b: ReturnType<typeof at>) => {
    if (a.sign === b.sign) return;
    const forward = (b.sign - a.sign + 12) % 12 === 1;
    const border = (forward ? b.sign : a.sign) * 30;
    out.push({ utc: root((t) => angleDiff(longitude(point, t), border), a.utc, b.utc), sign: b.sign, from: a.sign });
  };
  const step = STEP[point] * DAY_MS;
  let a = at(from);
  while (a.utc < to) {
    const b = at(Math.min(a.utc + step, to));
    if (a.speed < 0 !== b.speed < 0) {
      // розворот між двома пробами: планета могла на кілька годин зайти в сусідній знак і повернутися
      const turn = at(root((t) => position(point, t).speed, a.utc, b.utc));
      walk(a, turn);
      walk(turn, b);
    } else walk(a, b);
    a = b;
  }
  return out;
}

const once = <K, V>(build: (key: K) => V) => {
  const known = new Map<K, V>();
  return (key: K): V => {
    if (!known.has(key)) known.set(key, build(key));
    return known.get(key)!;
  };
};

/** Усі переходи точки між знаками за FIRST_YEAR…LAST_YEAR. */
export const ingresses = once((point: Point): Ingresses => {
  const found = crossings(point, yearStart(FIRST_YEAR), yearStart(LAST_YEAR + 1) + DAY_MS);
  return {
    start: found[0]!.from,
    items: found.map(({ utc, sign, from }) => ({ minute: minuteOf(utc), sign, from })),
  };
});

const elongation = (utc: number) => norm360(longitude('moon', utc) - longitude('sun', utc));

export interface Phase { minute: number; utc: number; phase: number }

/** Початок кожної з восьми фаз Місяця від 2015 року: phase × 45° між Сонцем і Місяцем (0 — молодик, 4 — повня). */
export const phases = once((_: void): Phase[] => {
  const out: Phase[] = [];
  const end = yearStart(LAST_YEAR + 1) + DAY_MS;
  let a = yearStart(PHASES_FROM);
  let phaseA = Math.floor(elongation(a) / 45);
  while (a < end) {
    const b = a + DAY_MS;
    const phaseB = Math.floor(elongation(b) / 45);
    if (phaseB !== phaseA) {
      const utc = root((t) => angleDiff(elongation(t), phaseB * 45), a, b);
      out.push({ minute: minuteOf(utc), utc, phase: phaseB });
    }
    a = b;
    phaseA = phaseB;
  }
  return out.slice(out.findIndex((p) => p.phase % 2 === 0));      // починаємо з головної фази
});

export type EclipseType = 'total' | 'annular' | 'partial' | 'annular-total' | 'penumbral';
export interface Eclipse { kind: 'solar' | 'lunar'; type: EclipseType; utc: number; longitude: number }

/** Усі затемнення від PHASES_FROM до LAST_YEAR. Довгота — Сонця для сонячного, Місяця для місячного. */
export const eclipses = once((_: void): Eclipse[] =>
  eclipsesFrom(yearStart(PHASES_FROM), yearStart(LAST_YEAR + 1))
    .map((e) => ({ ...e, longitude: longitude(e.kind === 'solar' ? 'sun' : 'moon', e.utc) }))
    .sort((a, b) => a.utc - b.utc));

/** Порядок видів у data/syzygies.js: номер виду + 1, 0 — затемнення немає. */
export const ECLIPSE_KINDS = ['solar:total', 'solar:annular', 'solar:partial', 'solar:annular-total',
  'lunar:total', 'lunar:partial', 'lunar:penumbral'];

export interface Syzygy { minute: number; full: boolean; longitude: number; eclipse: number }

/** Молодики й повні: довгота Місяця (соті градуса) і затемнення, якщо воно є. */
export const syzygies = once((_: void): Syzygy[] => phases().filter((p) => p.phase % 4 === 0).map((p) => {
  const full = p.phase === 4;
  const eclipse = eclipses().find((e) => (e.kind === 'lunar') === full && Math.abs(e.utc - p.utc) < DAY_MS);
  return {
    minute: p.minute, full, longitude: Math.round(longitude('moon', p.utc) * 100) % 36000,
    eclipse: eclipse ? ECLIPSE_KINDS.indexOf(`${eclipse.kind}:${eclipse.type}`) + 1 : 0,
  };
}));

export const RETRO_PLANETS = ['mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'] as const;
export type RetroPlanet = (typeof RETRO_PLANETS)[number];
export interface Station { utc: number; backward: boolean; longitude: number }

/** Розвороти планети: backward — почала рухатися назад. */
export function stations(planet: RetroPlanet, from: number, to: number): Station[] {
  const out: Station[] = [];
  const speed = (t: number) => position(planet, t).speed;
  const step = 7 * DAY_MS;
  let a = from;
  let speedA = speed(a);
  while (a < to) {
    const b = Math.min(a + step, to);
    const speedB = speed(b);
    if (speedA < 0 !== speedB < 0) {
      const utc = root(speed, a, b);
      out.push({ utc, backward: speedB < 0, longitude: longitude(planet, utc) });
    }
    a = b;
    speedA = speedB;
  }
  return out;
}

export interface Moment { utc: number; longitude: number }
/** Один ретроградний період: тінь перед, розворот назад, розворот уперед, кінець тіні. */
export interface RetroCycle { planet: RetroPlanet; pre: Moment; back: Moment; forward: Moment; post: Moment }

const SHADOW_DAYS = 200;                   // тінь найдовша в Плутона, Нептуна й Урана: близько 110–120 днів

/** Найближча до мити from мить, коли планета в прямому русі проходить градус target (step — у який бік шукати). */
function directCrossing(planet: RetroPlanet, target: number, from: number, step: number): number | null {
  const f = (t: number) => angleDiff(longitude(planet, t), target);
  let near = from;
  let fNear = f(near);
  for (let i = 1; i <= SHADOW_DAYS; i++) {
    const far = from + i * step;
    const fFar = f(far);
    const [a, b, fa, fb] = step < 0 ? [far, near, fFar, fNear] : [near, far, fNear, fFar];
    if (fa < 0 && fb >= 0 && fb - fa < 90) return root(f, a, b);
    near = far;
    fNear = fFar;
  }
  return null;
}

/** Ретроградні періоди, що разом із тінню зачіпають дні від from до to (не включно). */
export function retroCycles(from: number, to: number): RetroCycle[] {
  const day = (utc: number) => Math.floor(utc / DAY_MS) * DAY_MS;
  const out: RetroCycle[] = [];
  for (const planet of RETRO_PLANETS) {
    const found = stations(planet, from - 400 * DAY_MS, to + SHADOW_DAYS * DAY_MS);
    found.forEach((back, i) => {
      const forward = found[i + 1];
      if (!back.backward || !forward) return;
      const pre = directCrossing(planet, forward.longitude, back.utc, -DAY_MS);
      const post = directCrossing(planet, back.longitude, forward.utc, DAY_MS);
      if (pre === null || post === null || day(post) < from || day(pre) >= to) return;
      out.push({
        planet, back, forward, pre: { utc: pre, longitude: forward.longitude }, post: { utc: post, longitude: back.longitude },
      });
    });
  }
  return out.sort((a, b) => a.back.utc - b.back.utc);
}

export type SlowPlanet = 'uranus' | 'neptune' | 'pluto';
export interface Span { sign: number; from: string; to: string }
const MERGE_DAYS = 1000;                   // коротке повернення в сусідній знак — те саме перебування

/** Коли повільна планета стояла в кожному знаку (1850–2149); перебування на краю діапазону пропущено. */
export const slowSpans = once((planet: SlowPlanet): Span[] => {
  const found = crossings(planet, Date.UTC(1850, 0, 2), Date.UTC(2149, 11, 31));
  const spans: { sign: number; from: number; to: number }[] = [];
  found.slice(0, -1).forEach((entry, i) => {
    const exit = found[i + 1]!.utc;
    const same = spans.findLast((s) => s.sign === entry.sign);
    if (same && entry.utc - same.to < MERGE_DAYS * DAY_MS) same.to = exit;
    else spans.push({ sign: entry.sign, from: entry.utc, to: exit });
  });
  // перший і останній знаки діапазону обрізані: їхні справжні межі невідомі
  const near = (s: { from: number; to: number }, utc: number) => s.from - MERGE_DAYS * DAY_MS < utc && utc < s.to + MERGE_DAYS * DAY_MS;
  const cut = [{ sign: found[0]!.from, utc: found[0]!.utc }, { sign: found.at(-1)!.sign, utc: found.at(-1)!.utc }];
  const iso = (utc: number) => new Date(utc).toISOString().slice(0, 10);
  return spans.filter((s) => !cut.some((c) => c.sign === s.sign && near(s, c.utc)))
    .map((s) => ({ sign: s.sign, from: iso(s.from), to: iso(s.to) }));
});

export interface RetroStats { every: number; min: number; max: number; share: number }
export const RETRO_STATS_YEARS = [1900, 2100] as const;

/** Як часто й надовго планета йде назад: дні між розворотами, найкоротший і найдовший період, частка часу (%). */
export const retroStats = once((planet: RetroPlanet): RetroStats => {
  const [from, to] = RETRO_STATS_YEARS.map(yearStart) as [number, number];
  const found = stations(planet, from, to);
  const starts = found.filter((s) => s.backward).map((s) => s.utc);
  const lengths = found.slice(0, -1).flatMap((s, i) => (s.backward ? [(found[i + 1]!.utc - s.utc) / DAY_MS] : []));
  return {
    every: Math.round((starts.at(-1)! - starts[0]!) / DAY_MS / (starts.length - 1)),
    min: Math.round(Math.min(...lengths)),
    max: Math.round(Math.max(...lengths)),
    share: Math.round((lengths.reduce((sum, d) => sum + d, 0) / ((to - from) / DAY_MS)) * 1000) / 10,
  };
});
