/** Що є в карті, незалежно від мови: управителі, скупчення, форма, фігури, домінанта, баланс. */
import { type Dignity, type Element, SIGN_ELEMENT, dignity, rulers } from '../../lib/astrology.ts';
import { type AspectKey, type House, type PlanetKey, SIGNS, type Sign, cap } from '../../lib/texts.ts';
import { angleDiff, norm360 } from '../../lib/zodiac.ts';
import { type Aspect, majorAspects, minorAspects } from '../natal/aspects.ts';
import { type Angle, type Chart, type ChartKey, type ChartPoint, type Cusp, type Planet, TEN } from '../natal/chart.ts';
import { houseOf } from '../natal/houses.ts';

export type Body = Planet | 'mean_node' | 'chiron' | 'mean_lilith';
export type ViewPoint = Omit<ChartPoint, 'house'> & { house: House | null };
/** Карта, як її бачить тлумачення. Без часу народження немає ні кутів, ні домів. */
export interface NatalView {
  points: Record<Body, ViewPoint> & Partial<Record<Angle, ViewPoint>>;
  cusps: Cusp[] | null;
  majors: Aspect[];
  minors: Aspect[];
}
export const natalView = (chart: Pick<Chart, 'points' | 'cusps'>): NatalView =>
  ({ points: chart.points, cusps: chart.cusps, majors: majorAspects(chart), minors: minorAspects(chart) });

export const MODALITIES = ['cardinal', 'fixed', 'mutable'] as const;
export type Modality = (typeof MODALITIES)[number];
export const ELEMENTS = ['fire', 'earth', 'air', 'water'] as const satisfies readonly Element[];
export const modalityOf = (sign: Sign): Modality => MODALITIES[SIGNS.indexOf(sign) % 3]!;
export const elementOf = (sign: Sign): Element => SIGN_ELEMENT[sign];

export type CorePoint = Planet | 'ascendant' | 'medium_coeli';
export const CORE: readonly CorePoint[] = [...TEN, 'ascendant', 'medium_coeli'];
const inCore = (key: ChartKey): key is CorePoint => (CORE as readonly ChartKey[]).includes(key);
export const isPlanet = (key: ChartKey): key is Planet => (TEN as readonly ChartKey[]).includes(key);
/** Повільні планети: їхні аспекти між собою спільні для цілих поколінь. */
export const isOuter = (key: ChartKey) => key === 'uranus' || key === 'neptune' || key === 'pluto';
export const byCore = (a: CorePoint, b: CorePoint) => CORE.indexOf(a) - CORE.indexOf(b);

/** Сучасний і традиційний управителі знака; часто це та сама планета. */
export function signRulers(sign: Sign): [modern: Planet, old: Planet] {
  const [modern, old = modern] = rulers(sign).map((p) => p.toLowerCase() as Planet);
  return [modern!, old!];
}
export const dignityOf = (key: ChartKey, sign: Sign): Dignity | null => dignity(cap(key) as PlanetKey, sign);
/** Уран, Нептун і Плутон у знаку, яким управляють: серед класичних гідностей цього немає. */
export const isOuterAtHome = (planet: Planet, sign: Sign) => isOuter(planet) && signRulers(sign)[0] === planet;

export const arc = (a: number, b: number) => Math.abs(angleDiff(a, b));
export const oppositeHouse = (house: House) => ((house + 5) % 12 + 1) as House;
export const nextHouse = (house: House) => (house % 12 + 1) as House;
/** Дім карти, у який потрапляє довгота; без часу народження домів немає. */
export const houseAt = ({ cusps }: Pick<NatalView, 'cusps'>, longitude: number): House | null =>
  cusps && houseOf(longitude, cusps.map((cusp) => cusp.longitude));
/** Дім точки; Асцендент і MC самі відкривають 1-й і 10-й доми. */
export const houseOfPoint = ({ points }: NatalView, key: ChartKey): House | null =>
  key === 'ascendant' ? 1 : key === 'medium_coeli' ? 10 : points[key]?.house ?? null;

export type CoreAspect = Aspect & { a: CorePoint; b: CorePoint };
/** Аспекти між десятьма планетами, Асцендентом і MC. */
export const coreAspects = ({ majors }: NatalView) => majors.filter((x): x is CoreAspect =>
  inCore(x.a) && inCore(x.b) && !(x.a === 'ascendant' && x.b === 'medium_coeli'));
export const among = (aspects: Aspect[], keys: ChartKey[]) => aspects.filter(({ a, b }) => keys.includes(a) && keys.includes(b));
export const isMirror = (key: ChartKey) => key === 'descendant' || key === 'imum_coeli';
const tightestOf = <A extends Aspect>(aspects: A[]): A | undefined => aspects.toSorted((x, y) => x.orb - y.orb)[0];

export type Nature = 'conj' | 'soft' | 'hard';
export const natureOf = (aspect: AspectKey): Nature =>
  aspect === 'conjunction' ? 'conj' : aspect === 'trine' || aspect === 'sextile' ? 'soft' : 'hard';
/** Найтісніший основний аспект точки, якщо орб до 6°. */
export const tightestFor = ({ majors }: NatalView, key: ChartKey) =>
  tightestOf(majors.filter(({ a, b, orb }) => (a === key || b === key) && !isMirror(a) && !isMirror(b) && orb <= 6));

/** Доми, на куспідах яких стоять знаки цієї планети. */
export function ruledHouses({ cusps }: NatalView, planet: ChartKey) {
  return (cusps ?? []).flatMap(({ sign }, i) => {
    const [modern, old] = signRulers(sign);
    return modern === planet || old === planet ? [{ house: (i + 1) as House, sign, old: modern !== planet }] : [];
  });
}

const group = <K>(of: (planet: Planet) => K) => [...Map.groupBy(TEN, of)];
export function balanceOf({ points }: NatalView) {
  const elements = Object.fromEntries(ELEMENTS.map((e) => [e, TEN.filter((p) => elementOf(points[p].sign) === e)]));
  const modalities = Object.fromEntries(MODALITIES.map((m) => [m, TEN.filter((p) => modalityOf(points[p].sign) === m)]));
  return { elements, modalities } as { elements: Record<Element, Planet[]>; modalities: Record<Modality, Planet[]> };
}

export const STELLIUM = 3;
export function stelliums({ points }: NatalView) {
  const signs = group((p) => points[p].sign).filter(([, planets]) => planets.length >= STELLIUM);
  const houses = group((p) => points[p].house).filter((entry): entry is [House, Planet[]] => entry[0] !== null
    && entry[1].length >= STELLIUM && !signs.some(([, planets]) => entry[1].every((p) => planets.includes(p)))).sort(([a], [b]) => a - b);
  return { signs, houses };
}

export const ANGLE_ORB = 8;
/** Найближчий до планети кут карти. */
export function nearestAngle({ points }: NatalView, planet: Planet) {
  return (['ascendant', 'descendant', 'medium_coeli', 'imum_coeli'] as const).flatMap((angle) => {
    const point = points[angle];
    return point ? [{ angle, orb: arc(points[planet].longitude, point.longitude) }] : [];
  }).filter(({ orb }) => orb <= ANGLE_ORB).sort((x, y) => x.orb - y.orb)[0];
}

export type Reason = { why: 'ruler' | 'trad' | 'own' | 'exalted' | 'own_outer' | 'sun_sign' | 'moon_sign' }
  | { why: 'angle'; angle: Angle; orb: number } | { why: 'aspects'; count: number };
/** Планета з найбільшою сумою ознак. */
export function dominant(view: NatalView): { planet: Planet; reasons: Reason[] } {
  const { points } = view;
  const tight = coreAspects(view).filter(({ orb }) => orb <= 6);
  const [modern, old] = points.ascendant ? signRulers(points.ascendant.sign) : [];
  const scored = TEN.map((planet) => {
    const { sign } = points[planet];
    const reasons: Reason[] = [];
    let score = planet === 'sun' || planet === 'moon' ? 2 : 0;
    const add = (points: number, reason: Reason) => { score += points; reasons.push(reason); };
    if (modern === planet) add(3, { why: 'ruler' });
    else if (old === planet) add(2, { why: 'trad' });
    const near = nearestAngle(view, planet);
    if (near) add(near.orb <= 3 ? 5 : 3, { why: 'angle', ...near });
    const dignity = dignityOf(planet, sign);
    if (dignity === 'domicile') add(2, { why: 'own' });
    else if (dignity === 'exaltation') add(2, { why: 'exalted' });
    else if (isOuterAtHome(planet, sign)) add(1, { why: 'own_outer' });
    if (planet !== 'sun' && signRulers(points.sun.sign)[0] === planet) add(1, { why: 'sun_sign' });
    if (planet !== 'moon' && signRulers(points.moon.sign)[0] === planet) add(1, { why: 'moon_sign' });
    const count = tight.filter(({ a, b }) => a === planet || b === planet).length;
    if (count) add(count / 2, { why: 'aspects', count });
    return { planet, score, reasons };
  });
  return scored.reduce((best, x) => (x.score > best.score ? x : best));
}

export type Shape = 'bundle' | 'bowl' | 'bucket' | 'seesaw' | 'locomotive' | 'splash';
/** Малюнок десяти планет на колі: де вони зібрані й де порожньо. */
export function chartShape(view: NatalView) {
  const ring = TEN.map((planet) => ({ planet, at: view.points[planet].longitude })).sort((a, b) => a.at - b.at);
  const gapsOf = (points: typeof ring) => points.map((p, i) => norm360(points[(i + 1) % points.length]!.at - p.at));
  const gaps = gapsOf(ring).map((size, i) => ({ size, i })).sort((a, b) => b.size - a.size || b.i - a.i);
  const [widest, second] = [gaps[0]!, gaps[1]!];
  const span = 360 - widest.size;
  const last = ring[widest.i]!;
  const first = ring[(widest.i + 1) % 10]!;
  const nearest = (p: (typeof ring)[number]) => Math.min(...ring.filter((x) => x !== p).map((x) => arc(x.at, p.at)));
  const handle = span > 180
    ? ring.find((p) => 360 - Math.max(...gapsOf(ring.filter((x) => x !== p))) <= 180 && nearest(p) >= 30) : undefined;
  const group = (second.i - widest.i + 10) % 10;
  const shape: Shape | null = span <= 120 ? 'bundle' : span <= 180 ? 'bowl' : handle ? 'bucket'
    : second.size >= 60 && group >= 3 && group <= 7 ? 'seesaw' : widest.size >= 120 ? 'locomotive'
    : widest.size <= 60 && new Set(TEN.map((p) => view.points[p].sign)).size >= 7 ? 'splash' : null;
  return shape && {
    shape, span, gap: widest.size, first: first.planet, last: last.planet,
    handle: handle && { planet: handle.planet, distance: nearest(handle) }, emptyHouses: emptyHouses(view, last.at, widest.size),
  };
}
/** Доми без планет усередині порожнього проміжку, від його початку. */
function emptyHouses({ points, cusps }: NatalView, start: number, size: number): House[] {
  if (!cusps) return [];
  const edges = cusps.map(({ longitude }) => longitude);
  const found = new Set<House>();
  for (let k = 5; k < Math.trunc(size) - 4; k += 5) found.add(houseOf(norm360(start + k), edges));
  return [...found].filter((house) => TEN.every((p) => points[p].house !== house));
}

const pairs = <T>(items: readonly T[]) => items.flatMap((a, i) => items.slice(i + 1).map((b): [T, T] => [a, b]));
/** Фігури з аспектів: великий хрест, тау-квадрат, великий тригон, повітряний змій. */
export function figures(view: NatalView) {
  const aspects = coreAspects(view);
  const is = (kind: AspectKey, x: CorePoint, y: CorePoint) =>
    aspects.some(({ a, b, aspect }) => aspect === kind && ((a === x && b === y) || (a === y && b === x)));
  const points = CORE.filter((p) => aspects.some(({ a, b }) => a === p || b === p));
  const oppositions = aspects.filter(({ aspect }) => aspect === 'opposition').map(({ a, b }) => [a, b].sort(byCore) as [CorePoint, CorePoint]);
  const crosses = pairs(oppositions).filter(([x, y]) => new Set([...x, ...y]).size === 4 && x.every((p) => y.every((q) => is('square', p, q))));
  const tsquares = oppositions.flatMap(([a, b]) => points
    .filter((c) => c !== a && c !== b && is('square', a, c) && is('square', b, c)
      && !crosses.some((cross) => [a, b, c].every((p) => cross.flat().includes(p))))
    .map((apex) => ({ a, b, apex })));
  const trines = points.flatMap((a, i) => pairs(points.slice(i + 1)).map(([b, c]) => [a, b, c] as const))
    .filter(([a, b, c]) => is('trine', a, b) && is('trine', b, c) && is('trine', a, c))
    .map((corners) => ({
      corners,
      kites: points.filter((d) => !corners.includes(d)
        && corners.some((v) => is('opposition', d, v) && corners.every((w) => w === v || is('sextile', d, w)))),
    }));
  return { crosses, tsquares, trines };
}
export const sharedModality = ({ points }: NatalView, keys: readonly CorePoint[]): Modality | null => {
  const found = new Set(keys.map((key) => modalityOf(points[key]!.sign)));
  return found.size === 1 ? [...found][0]! : null;
};
export const sharedElement = ({ points }: NatalView, keys: readonly CorePoint[]): Element | null => {
  const found = new Set(keys.map((key) => elementOf(points[key]!.sign)));
  return found.size === 1 ? [...found][0]! : null;
};

export const QUINCUNX_ORB = 3;
export function yods(view: NatalView) {
  const distance = (x: Planet, y: Planet) => arc(view.points[x].longitude, view.points[y].longitude);
  return coreAspects(view).filter((x): x is CoreAspect & { a: Planet; b: Planet } => x.aspect === 'sextile' && isPlanet(x.a) && isPlanet(x.b))
    .flatMap((sextile) => TEN.filter((apex) => apex !== sextile.a && apex !== sextile.b
      && [sextile.a, sextile.b].every((p) => Math.abs(distance(p, apex) - 150) <= QUINCUNX_ORB))
      .map((apex) => ({ sextile, apex, base: [sextile.a, sextile.b].map((planet) => ({ planet, distance: distance(planet, apex) })) })));
}

/** Кожна з двох планет стоїть у знаку, яким управляє інша; спершу за сучасними управителями. */
export function receptions({ points }: NatalView) {
  const by = (kind: 0 | 1) => pairs(TEN).filter(([a, b]) => signRulers(points[a].sign)[kind] === b && signRulers(points[b].sign)[kind] === a);
  const modern = by(0);
  return [...modern, ...by(1).filter(([a, b]) => !modern.some(([x, y]) => x === a && y === b))];
}

export const TIGHT_ORB = 1;
export const tightestPair = (view: NatalView) =>
  tightestOf(coreAspects(view).filter(({ a, b, orb }) => !(isOuter(a) && isOuter(b)) && orb <= TIGHT_ORB));

export const HEMISPHERES = { below: [1, 2, 3, 4, 5, 6], above: [7, 8, 9, 10, 11, 12], east: [10, 11, 12, 1, 2, 3], west: [4, 5, 6, 7, 8, 9] };
export type Hemisphere = keyof typeof HEMISPHERES;
export const HEMISPHERE_MAJORITY = 7;
export const inHemisphere = ({ points }: NatalView, half: Hemisphere) =>
  TEN.filter((p) => points[p].house !== null && HEMISPHERES[half].includes(points[p].house!));

export function moonPhase({ points }: NatalView) {
  const angle = norm360(points.moon.longitude - points.sun.longitude);
  return { angle, index: Math.floor(angle / 45) };
}
export const unaspected = (view: NatalView) => {
  const aspects = coreAspects(view);
  return TEN.filter((p) => !aspects.some(({ a, b }) => a === p || b === p));
};
export const retroPersonal = ({ points }: NatalView) => (['mercury', 'venus', 'mars'] as const).filter((p) => points[p].retrograde);
