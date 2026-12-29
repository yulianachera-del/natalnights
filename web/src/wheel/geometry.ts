/** Коло з центром у точці (0, 0): кут 0° — ліворуч, далі проти годинникової стрілки, як ідуть знаки. */
import { escapeHtml } from '../lib/html.ts';
import type { Glyph } from './glyphs.ts';

/** Числа в SVG — до тисячних. */
export const n = (x: number) => String(Math.round(x * 1000) / 1000);

export type Spot = readonly [x: number, y: number];
export function at(angle: number, radius: number): Spot {
  const a = angle * Math.PI / 180;
  return [-radius * Math.cos(a), radius * Math.sin(a)];
}
export const xy = ([x, y]: Spot) => `${n(x)} ${n(y)}`;

/** Довжина дуги кола в градусах. */
export const degrees = (length: number, radius: number) => (length / radius) * 180 / Math.PI;

export function line(from: Spot, to: Spot, color: string, width: number): string {
  return `<path d="M${xy(from)}L${xy(to)}" stroke="${color}" stroke-width="${n(width)}"/>`;
}

export const circle = (radius: number, attributes: string) => `<circle r="${n(radius)}" ${attributes}/>`;

/** Кільце між двома радіусами. */
export function ring(outer: number, inner: number, fill: string, border = ''): string {
  const round = (r: number) => `M${n(-r)} 0A${n(r)} ${n(r)} 0 1 1 ${n(r)} 0A${n(r)} ${n(r)} 0 1 1 ${n(-r)} 0Z`;
  return `<path d="${round(outer)}${round(inner)}" fill="${fill}" fill-rule="evenodd"${border}/>`;
}

/** Відрізок кільця; span — ширина в градусах, від'ємна, коли дім іде проти порядку знаків. */
export function sector(start: number, span: number, outer: number, inner: number, attributes: string): string {
  const arc = (radius: number, sweep: boolean, angle: number) => `A${n(radius)} ${n(radius)} 0 0 ${sweep ? 1 : 0} ${xy(at(angle, radius))}`;
  const end = start + span;
  return `<path d="M${xy(at(start, outer))}${arc(outer, span < 0, end)}L${xy(at(end, inner))}${arc(inner, span > 0, start)}Z" ${attributes}/>`;
}

/** Рядок, центр якого — у точці (x, y). */
export function label([x, y]: Spot, size: number, color: string, content: string, weight = 500): string {
  return `<text x="${n(x)}" y="${n(y)}" font-size="${n(size)}" font-weight="${weight}" fill="${color}" text-anchor="middle" dominant-baseline="middle">${escapeHtml(content)}</text>`;
}

/** Значок із центром у точці (x, y); width — товщина ліній у рамці самого значка. */
export function glyph({ fill, line: stroke }: Glyph, spot: Spot, scale: number, color: string, width = 1.494): string {
  const lines = stroke && `<path d="${stroke}" fill="none" stroke="${color}" stroke-width="${width}" stroke-linecap="round" stroke-linejoin="round"/>`;
  return `<g transform="translate(${xy(spot)}) scale(${Number(scale.toFixed(5))})">${lines ?? ''}${fill ? `<path d="${fill}" fill="${color}"/>` : ''}</g>`;
}
