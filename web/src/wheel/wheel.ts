/**
 * Коло карти як SVG: одинарне (натальна карта, соляр, композит) і подвійне (транзити, прогресії, сумісність).
 * Вигляд і розсування планет — за «сучасним» колом бібліотеки Kerykeion (kerykeion/charts/draw_modern.py, AGPL-3.0).
 */
import { escapeHtml } from '../lib/html.ts';
import { norm360 } from '../lib/zodiac.ts';
import type { ChartKey } from '../server/natal/chart.ts';
import { type WheelAspect, aspectCore } from './aspects.ts';
import { circle } from './geometry.ts';
import { houseRing, housesOf } from './houses.ts';
import { type Band, type WheelPoint, INNER, OUTER, SINGLE, pointsRing } from './points.ts';
import { cuspRing, ruler, zodiacRing } from './rim.ts';
import { PALETTES, type Palette, type WheelTheme } from './themes.ts';

export type { WheelAspect, WheelPoint, WheelTheme };
type Points = Partial<Record<ChartKey, WheelPoint>>;
export interface WheelChart {
  points: Points;
  /** Без часу народження домів немає. */
  cusps: readonly { longitude: number }[] | null;
}
export interface WheelOptions { theme: WheelTheme; title: string }

interface Layout {
  cusps: WheelChart['cusps'];
  /** Кільця планет від краю до центра. */
  rings: readonly { band: Band; points: Points }[];
  /** Радіус середини, де проходять аспекти. */
  core: number;
  aspects: readonly WheelAspect[];
  /** Чиї точки a і b в аспектах. */
  from: Points;
  to: Points;
}

/** Коло радіуса 50 із центром у точці (0, 0). */
function draw({ cusps, rings, core, aspects, from, to }: Layout, palette: Palette): string {
  // перший куспід — ліворуч; без домів там 0° Овна
  const turn = (longitude: number) => norm360(longitude - (cusps?.[0]?.longitude ?? 0));
  const houses = housesOf(cusps ?? [], turn);
  const lines = aspects.flatMap((x) => {
    const [a, b] = [from[x.a], to[x.b]];
    return a && b ? { ...x, angles: [turn(a.longitude), turn(b.longitude)] as const } : [];
  });
  const inside = circle(50, `fill="${palette.paper}"`) + cuspRing(houses, palette) + ruler(palette)
    + rings.map(({ band, points }) => pointsRing(points, houses, turn, band, palette)).join('')
    + houseRing(houses, rings.at(-1)!.band.inner, core, palette) + aspectCore(lines, core, palette);
  return `${zodiacRing(turn, palette)}<g transform="scale(.92)">${inside}</g>`;
}

const FONTS = 'Arial, Helvetica, Liberation Sans, sans-serif';
export const svg = (viewBox: string, title: string, palette: Palette, content: string) =>
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${viewBox}" role="img" font-family="${FONTS}" style="background-color:${palette.paper}"><title>${escapeHtml(title)}</title>${content}</svg>`;
const VIEW = '-50 -50 100 100';

export const singleWheel = ({ points, cusps }: WheelChart, aspects: readonly WheelAspect[], palette: Palette) =>
  draw({ cusps, rings: [{ band: SINGLE, points }], core: 19.5, aspects, from: points, to: points }, palette);

export const wheel = (chart: WheelChart, aspects: readonly WheelAspect[], { theme, title }: WheelOptions) =>
  svg(VIEW, title, PALETTES[theme], singleWheel(chart, aspects, PALETTES[theme]));

/** Доми — внутрішньої карти; from — у якій із двох карт точка a аспектів (точка b — в іншій). */
export function doubleWheel(
  { points: inner, cusps }: WheelChart, { points: outer }: Pick<WheelChart, 'points'>, aspects: readonly WheelAspect[],
  { theme, title, from = 'inner' }: WheelOptions & { from?: 'inner' | 'outer' },
): string {
  const ends = from === 'inner' ? { from: inner, to: outer } : { from: outer, to: inner };
  return svg(VIEW, title, PALETTES[theme], draw({
    cusps, rings: [{ band: OUTER, points: outer }, { band: INNER, points: inner }], core: 12.5, aspects, ...ends,
  }, PALETTES[theme]));
}
