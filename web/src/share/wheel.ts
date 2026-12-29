/** Спрощене коло для картинки: знаки, кути, десять планет і головні аспекти між ними. */
import { type Element, SIGN_ELEMENT } from '../lib/astrology.ts';
import { SIGNS, type Sign } from '../lib/text.ts';
import type { AspectKey } from '../lib/texts.ts';
import { PLANETS, type Planet } from '../lib/zodiac.ts';
import type { Wheel } from '../server/karta/view.ts';
import { at } from '../wheel/geometry.ts';
import { POINTS, SIGNS as SIGN_GLYPHS } from '../wheel/glyphs.ts';
import { spread } from '../wheel/spread.ts';
import type { Look } from './look.ts';
import { type Context, MONO, aside, circle, dot, elementSign, fade, glow, glyph, halo, line, spark, write } from './pen.ts';

/** Радіуси кола: край, кільце знаків, кільце планет. */
const [RIM, SIGN_RING, PLANET_RING] = [486, 404, 300];
/** Планети не стоять одна до одної ближче, градуси. */
const APART = 8;
const HARD: readonly AspectKey[] = ['square', 'opposition'];
const SOFT: readonly AspectKey[] = ['trine', 'sextile'];

export interface WheelPaint {
  look: Look;
  color: string;
  star: string;
  /** Переважна стихія. */
  element?: Element;
  /** Знаки Сонця, Місяця й асцендента. */
  bright: readonly Sign[];
}
/** Коло радіусом 500 із центром у точці (0, 0). */
export function drawWheel(ctx: Context, { chart: { points, cusps }, aspects }: Wheel, { look, color, star, element, bright }: WheelPaint) {
  const { ink, muted, brand, alpha } = look;
  /** Без часу народження ліворуч — 0° Овна. */
  const start = cusps ? points.ascendant!.longitude : 0;
  const place = (longitude: number, radius: number) => at(longitude - start, radius);

  dot(ctx, 0, 0, PLANET_RING, fade(look.to, alpha.disc));
  glow(ctx, 9, fade(color, 0.35), () => circle(ctx, 0, 0, 496, color, 10));
  SIGNS.forEach((sign, i) => {
    const isLead = SIGN_ELEMENT[sign] === element;
    const [from, to] = [i * 30, (i + 1) * 30].map((longitude) => Math.PI - (longitude - start) * Math.PI / 180) as [number, number];
    ctx.beginPath();
    ctx.arc(0, 0, RIM, from, to, true);
    ctx.arc(0, 0, SIGN_RING, to, from);
    ctx.fillStyle = fade(look.elements[SIGN_ELEMENT[sign]], isLead ? alpha.lead : alpha.sector);
    ctx.fill();
    glyph(ctx, SIGN_GLYPHS[i]!, ...place(i * 30 + 15, 445), 1.25, isLead ? ink : muted);
  });
  circle(ctx, 0, 0, SIGN_RING, look.line, 2);
  circle(ctx, 0, 0, PLANET_RING, look.line, 1.5);
  SIGNS.forEach((_, i) => line(ctx, [place(i * 30, SIGN_RING), place(i * 30, RIM)], look.divider, 2.4));
  circle(ctx, 0, 0, RIM, color, 3);
  for (const sign of bright) spark(ctx, ...place(SIGNS.indexOf(sign) * 30 + 25, 466), 13, star);

  cusps?.forEach(({ longitude }, i) => {
    const isAngle = i % 3 === 0;
    line(ctx, [place(longitude, isAngle ? 150 : PLANET_RING), place(longitude, SIGN_RING)], isAngle ? brand : look.line, isAngle ? 3 : 1.4);
  });
  if (cusps) {
    for (const [name, longitude] of [['ASC', start], ['MC', points.medium_coeli!.longitude]] as const) {
      const [x, y] = place(longitude, 520);
      write(ctx, name, x, y + 9, { font: `600 26px ${MONO}`, color: brand, align: 'center', spacing: 2 });
    }
  }

  const isShown = (key: string): key is Planet => (PLANETS as readonly string[]).includes(key);
  aside(ctx, () => {
    ctx.globalAlpha = 0.75;
    for (const { a, b, aspect } of aspects) {
      if (!isShown(a) || !isShown(b) || ![...HARD, ...SOFT].includes(aspect)) continue;
      line(ctx, [a, b].map((key) => place(points[key]!.longitude, 292)), HARD.includes(aspect) ? look.hard : color, 2.6);
    }
  });
  halo(ctx, 0, 0, 120, color, 0.5);
  if (element) elementSign(ctx, element, 0, 0, 110, color, 5, true);
  else spark(ctx, 0, 0, 34, color);

  const longitudes = PLANETS.map((key) => points[key]!.longitude);
  const shown = spread(longitudes, () => APART);
  PLANETS.forEach((key, i) => {
    line(ctx, [place(longitudes[i]!, PLANET_RING), place(longitudes[i]!, 318)], ink, 3);
    glyph(ctx, POINTS[key], ...place(shown[i]!, 356), 1.45, ink);
  });
}
