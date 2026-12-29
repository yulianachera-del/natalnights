/** Малювання на полотні: написи, сяйво, значки. */
import type { Element } from '../lib/astrology.ts';
import type { Glyph } from '../wheel/glyphs.ts';

export type Context = CanvasRenderingContext2D;
export const SANS = '"IBM Plex Sans", "Segoe UI", Arial, sans-serif';
export const MONO = '"IBM Plex Mono", Consolas, monospace';

/** Колір #rrggbb із непрозорістю. */
export const fade = (color: string, alpha: number) => `${color}${Math.round(alpha * 255).toString(16).padStart(2, '0')}`;

/** Малює в межах draw і повертає полотну попередній стан. */
export function aside(ctx: Context, draw: () => void) {
  ctx.save();
  draw();
  ctx.restore();
}
/** Далі за межі полотна, ніж сягає будь-яке сяйво. */
const AWAY = 4000;
/** Лише розмите сяйво від намальованого; blur — у пікселях полотна, як у CSS. Фільтри полотна є не в усіх браузерах, а тіні — в усіх. */
export function glow(ctx: Context, blur: number, color: string, draw: () => void) {
  aside(ctx, () => {
    const { a, b, c, d, e, f } = ctx.getTransform();
    ctx.setTransform(a, b, c, d, e - AWAY, f);
    Object.assign(ctx, { shadowOffsetX: AWAY, shadowBlur: blur, shadowColor: color });
    draw();
  });
}

export interface Writing {
  font: string;
  color: string;
  align?: 'left' | 'center' | 'right';
  /** Проміжок між літерами. */
  spacing?: number;
  /** Сяйво за написом: розмиття й колір. */
  halo?: readonly (readonly [blur: number, color: string])[];
}
export function widthOf(ctx: Context, text: string, { font, spacing = 0 }: Pick<Writing, 'font' | 'spacing'>): number {
  ctx.font = font;
  return ctx.measureText(text).width + spacing * [...text].length;
}
/** y — лінія, на якій стоять літери. */
export function write(ctx: Context, text: string, x: number, y: number, { font, color, align = 'left', spacing = 0, halo = [] }: Writing) {
  const start = x - widthOf(ctx, text, { font, spacing }) * { left: 0, center: 0.5, right: 1 }[align];
  const put = () => {
    if (!spacing) return ctx.fillText(text, start, y);
    let left = start;
    for (const letter of text) {
      ctx.fillText(letter, left, y);
      left += ctx.measureText(letter).width + spacing;
    }
  };
  Object.assign(ctx, { font, fillStyle: color });
  for (const [blur, shade] of halo) glow(ctx, blur, shade, put);
  put();
}
/** Рядки, які вміщаються в ширину. */
export function wrap(ctx: Context, text: string, width: number, font: string): string[] {
  return text.split(' ').reduce<string[]>((lines, word) => {
    const longer = lines.length ? `${lines.at(-1)} ${word}` : word;
    if (lines.length && widthOf(ctx, longer, { font }) > width) return [...lines, word];
    return [...lines.slice(0, -1), longer];
  }, []);
}

export function line(ctx: Context, points: readonly (readonly [number, number])[], color: string, width: number) {
  ctx.beginPath();
  for (const [x, y] of points) ctx.lineTo(x, y);
  Object.assign(ctx, { strokeStyle: color, lineWidth: width });
  ctx.stroke();
}
export function dot(ctx: Context, x: number, y: number, radius: number, color: string | CanvasGradient) {
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, 2 * Math.PI);
  ctx.fillStyle = color;
  ctx.fill();
}
export function circle(ctx: Context, x: number, y: number, radius: number, color: string, width: number) {
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, 2 * Math.PI);
  Object.assign(ctx, { strokeStyle: color, lineWidth: width });
  ctx.stroke();
}
export function halo(ctx: Context, x: number, y: number, radius: number, color: string, alpha: number) {
  const light = ctx.createRadialGradient(x, y, 0, x, y, radius);
  light.addColorStop(0, fade(color, alpha));
  light.addColorStop(1, fade(color, 0));
  dot(ctx, x, y, radius, light);
}
/** Чотирипроменева «іскра». */
export function spark(ctx: Context, x: number, y: number, r: number, color: string) {
  ctx.fillStyle = color;
  ctx.fill(new Path2D(`M${x} ${y - r}Q${x} ${y} ${x + r} ${y}Q${x} ${y} ${x} ${y + r}Q${x} ${y} ${x - r} ${y}Q${x} ${y} ${x} ${y - r}Z`));
}
/** Значок планети чи знака; x, y — його центр. */
export function glyph(ctx: Context, { fill, line: stroke }: Glyph, x: number, y: number, scale: number, color: string) {
  aside(ctx, () => {
    ctx.translate(x, y);
    ctx.scale(scale, scale);
    Object.assign(ctx, { fillStyle: color, strokeStyle: color, lineWidth: 1.494, lineCap: 'round', lineJoin: 'round' });
    if (stroke) ctx.stroke(new Path2D(stroke));
    if (fill) ctx.fill(new Path2D(fill));
  });
}
/** Алхімічний знак стихії: вогонь △, повітря △ з рискою, вода ▽, земля ▽ з рискою. */
export function elementSign(ctx: Context, element: Element, x: number, y: number, size: number, color: string, width: number, isFilled = false) {
  const up = element === 'fire' || element === 'air' ? 1 : -1;
  const height = size * 0.87;
  aside(ctx, () => {
    Object.assign(ctx, { strokeStyle: color, lineWidth: width, lineCap: 'round', lineJoin: 'round', fillStyle: fade(color, 0.28) });
    ctx.beginPath();
    ctx.moveTo(x, y - up * height * 0.58);
    ctx.lineTo(x + size / 2, y + up * height * 0.42);
    ctx.lineTo(x - size / 2, y + up * height * 0.42);
    ctx.closePath();
    if (isFilled) ctx.fill();
    if (element === 'air' || element === 'earth') {
      ctx.moveTo(x - size * 0.36, y + up * height * 0.02);
      ctx.lineTo(x + size * 0.36, y + up * height * 0.02);
    }
    ctx.stroke();
  });
}
