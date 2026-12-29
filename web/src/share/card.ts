/**
 * Картинка «Портрет карти» для соцмереж, сторіз 9:16: коло, опорні риси, сузір'я головних знаків і три опори.
 * Малює її браузер відвідувача. Дати, часу й місця народження на ній немає, бо нею діляться публічно.
 */
import type { Element } from '../lib/astrology.ts';
import { type Sign, fill } from '../lib/text.ts';
import type { Ui } from '../server/karta/ui.ts';
import type { Portrait, Wheel } from '../server/karta/view.ts';
import { POINTS } from '../wheel/glyphs.ts';
import { CONSTELLATIONS } from './constellations.ts';
import { LOOKS, type Look, type ShareTheme } from './look.ts';
import { type Context, MONO, SANS, aside, circle, dot, elementSign, fade, glow, glyph, halo, line, spark, widthOf, wrap, write } from './pen.ts';
import { oneOf, randomOf } from './random.ts';
import { drawWheel } from './wheel.ts';
import { placeWords } from './words.ts';

export interface Share { ui: Pick<Ui, 'siteName' | 'brand' | 'share' | 'signs'>; name: string; theme: ShareTheme; portrait: Portrait; wheel: Wheel }
export const SIZE = { width: 1080, height: 1920 };
const { width: W, height: H } = SIZE;
const MARGIN = 64;
const INNER = W - 2 * MARGIN;
const ELEMENTS = ['fire', 'earth', 'air', 'water'] as const satisfies Element[];

/** Стихія, у якій планет найбільше; якщо таких кілька або стихії не пораховано — немає. */
export function leadOf(balance: Portrait['balance']): Element | undefined {
  if (!balance) return undefined;
  const top = Math.max(...Object.values(balance.elements));
  const leaders = ELEMENTS.filter((element) => balance.elements[element] === top);
  return leaders.length === 1 ? leaders[0] : undefined;
}

function drawBackground(ctx: Context, { from, to, alpha }: Look, color: string) {
  // нахил 165°, як у CSS: від верхнього лівого кута до нижнього правого
  const angle = 165 * Math.PI / 180;
  const [dx, dy] = [Math.sin(angle), -Math.cos(angle)];
  const half = (W * Math.abs(dx) + H * Math.abs(dy)) / 2;
  const sky = ctx.createLinearGradient(W / 2 - dx * half, H / 2 - dy * half, W / 2 + dx * half, H / 2 + dy * half);
  sky.addColorStop(0, from);
  sky.addColorStop(1, to);
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, W, H);
  aside(ctx, () => {
    ctx.translate(W / 2, H * 0.44);
    ctx.scale(W * 0.62, H * 0.4);
    halo(ctx, 0, 0, 0.72, color, alpha.glow);
  });
}
const NEBULAE = [[0.1, 0.2, 0.34], [0.95, 0.55, 0.32], [0.25, 0.95, 0.34], [0.85, 0.08, 0.26], [0.6, 0.75, 0.22]] as const;
/** Наскільки розмитий край туманності, пікселі. */
const HAZE = 70;
function drawSky(ctx: Context, { nebulae, stars, alpha }: Look) {
  NEBULAE.forEach(([x, y, r], i) => {
    const [cx, cy, radius] = [x * W, y * H, r * W];
    const edge = radius + 2.5 * HAZE;
    const cloud = ctx.createRadialGradient(cx, cy, 0, cx, cy, edge);
    for (let k = 0; k <= 20; k++) cloud.addColorStop(k / 20, fade(nebulae[i]!, alpha.nebula / (1 + Math.exp(1.7 * (k / 20 * edge - radius) / HAZE))));
    dot(ctx, cx, cy, edge, cloud);
  });
  const random = randomOf(7);
  for (let i = 0; i < 296; i++) {
    const radius = oneOf([0.8, 1, 1, 1.3, 1.7, 2.2], random);
    dot(ctx, random(0, W), random(0, H), radius, fade(oneOf(stars, random), random(...alpha.star) * (radius < 1.2 ? 0.75 : 1)));
  }
  for (let i = 0; i < 34; i++) spark(ctx, random(20, W - 20), random(20, H - 20), random(6, 13), fade(oneOf(stars, random), random(0.55, 0.95)));
}

function drawLogo(ctx: Context, x: number, y: number, size: number, color: string) {
  aside(ctx, () => {
    ctx.translate(x, y);
    ctx.scale(size / 64, size / 64);
    ctx.lineCap = 'round';
    circle(ctx, 32, 32, 27, color, 3);
    line(ctx, [[32, 5], [32, 17]], color, 3);
    dot(ctx, 32, 32, 5.5, color);
    ctx.lineCap = 'butt';
    ctx.setLineDash([2, 5]);
    circle(ctx, 32, 32, 19, fade(color, 0.55), 1.2);
  });
}
/** Чотири знаки стихій; під кожним — точка на кожну планету. */
function drawMeter(ctx: Context, x: number, y: number, look: Look, balance: Portrait['balance'], lead?: Element) {
  aside(ctx, () => {
    ctx.translate(x, y);
    ctx.scale(250 / 340, 250 / 340);
    ELEMENTS.forEach((element, i) => {
      const isLead = element === lead;
      const color = isLead || !lead ? look.elements[element] : look.muted;
      const cx = 46 + i * 84;
      if (isLead) halo(ctx, cx, 38, 38, color, 0.55);
      elementSign(ctx, element, cx, 38, isLead ? 50 : 34, color, isLead ? 3.4 : 2.4, isLead);
      const count = balance?.elements[element] ?? 0;
      for (let k = 0; k < count; k++) {
        const row = Math.floor(k / 5);
        dot(ctx, cx + (k % 5 - (Math.min(5, count - row * 5) - 1) / 2) * 11, 80 + row * 11, 3.6, color);
      }
    });
  });
}
function drawConstellation(ctx: Context, sign: Sign, x: number, y: number, size: number, color: string, star: string) {
  const { stars, lines } = CONSTELLATIONS[sign];
  aside(ctx, () => {
    ctx.translate(x, y);
    ctx.scale(size / 150, size / 150);
    ctx.lineCap = 'round';
    const spots = stars.map(([sx, sy]) => [12 + sx * 1.26, 12 + sy * 1.26] as const);
    const edges = (width: number) => { for (const [a, b] of lines) line(ctx, [spots[a]!, spots[b]!], color, width); };
    glow(ctx, 5, fade(color, 0.45), () => edges(5));
    edges(1.8);
    spots.forEach(([sx, sy], i) => {
      const radius = i % 3 ? 3 : 4.2;
      glow(ctx, 5, fade(color, 0.35), () => dot(ctx, sx, sy, radius * 2.4, color));
      dot(ctx, sx, sy, radius, star);
    });
  });
}
/** Знаки Сонця, Місяця й асцендента; якщо вони збігаються, знак один. */
function drawSigns(ctx: Context, { portrait: { bigThree }, ui }: Share, { ink }: Look, color: string, star: string, top: number) {
  const signs = [...new Set(bigThree.map(({ sign }) => sign))];
  const [column, gap, size] = [230, 40, 112];
  const label = { font: `600 30px ${SANS}`, color: ink };
  const mark = { font: `400 23.4px ${MONO}`, color, spacing: 1.4 };
  signs.forEach((sign, i) => {
    const center = W / 2 + (i - (signs.length - 1) / 2) * (column + gap);
    drawConstellation(ctx, sign, center - size / 2, top, size, color, star);
    const { name } = ui.signs[sign];
    const marks = bigThree.filter((x) => x.sign === sign).map(({ point }) => point);
    const widths = marks.map((point) => (point === 'ascendant' ? widthOf(ctx, 'ASC', mark) : 26) + 8);
    const baseline = top + size + 32.7;
    let x = center - (widths.reduce((sum, width) => sum + width, 0) + widthOf(ctx, name, label)) / 2;
    marks.forEach((point, k) => {
      if (point === 'ascendant') write(ctx, 'ASC', x, baseline, mark);
      else glyph(ctx, POINTS[point], x + 13, baseline - 10, 1.1, color);
      x += widths[k]!;
    });
    write(ctx, name, x, baseline, label);
  });
}

function box(ctx: Context, x: number, y: number, width: number, height: number, radius: number) {
  ctx.beginPath();
  ctx.roundRect(x, y, width, height, radius);
}
/** Малюнок опори — SVG без шрифтів і зовнішніх файлів, тож його можна класти на полотно. */
async function pictureOf(art: string | undefined, color: string): Promise<HTMLImageElement | undefined> {
  if (!art) return undefined;
  const drawing = art.replaceAll('var(--accent)', color).replaceAll('var(--soft)', 'none');
  const image = new Image(120, 120);
  image.src = `data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="120" height="120" fill="none" stroke="${color}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${drawing}</svg>`)}`;
  await image.decode();
  return image;
}
function drawPillars(ctx: Context, { portrait: { supports }, ui: { share: T } }: Share, look: Look, color: string, pictures: (HTMLImageElement | undefined)[], top: number) {
  const pillars = supports.slice(0, 3);
  const font = `600 30px ${SANS}`;
  const gap = 16;
  // образ, який повторюється, — ширший і яскравіший
  const shares = pillars.map(({ count }) => (count > 1 ? 1.35 : 1));
  const unit = (INNER - gap * (pillars.length - 1)) / shares.reduce((sum, x) => sum + x, 0);
  const names = pillars.map(({ name, count }, i) => wrap(ctx, fill(T.quoted, { name }), shares[i]! * unit - 28 - (count > 1 ? 50 : 0), font));
  const height = 127 + 34.5 * Math.max(...names.map((lines) => lines.length));
  let x = MARGIN;
  pillars.forEach(({ count }, i) => {
    const width = shares[i]! * unit;
    const isStrong = count > 1;
    const center = x + width / 2;
    if (isStrong) glow(ctx, 26, fade(color, 0.33), () => { box(ctx, x, top, width, height, 22); ctx.fill(); });
    box(ctx, x + 1, top + 1, width - 2, height - 2, 21);
    Object.assign(ctx, { fillStyle: look.card, strokeStyle: isStrong ? color : fade(color, 0.33), lineWidth: isStrong ? 2.5 : 1.5 });
    ctx.fill();
    ctx.stroke();
    dot(ctx, center, top + 56, 35, fade(color, 0.12));
    circle(ctx, center, top + 56, 34, color, 2);
    if (isStrong) circle(ctx, center, top + 56, 40.5, color, 3);
    if (pictures[i]) ctx.drawImage(pictures[i], center - 30, top + 26, 60, 60);
    names[i]!.forEach((text, k) => {
      const isLast = isStrong && k === names[i]!.length - 1;
      const baseline = top + 132 + k * 34.5;
      const start = center - (widthOf(ctx, text, { font }) + (isLast ? 48 : 0)) / 2;
      write(ctx, text, start, baseline, { font, color: look.ink });
      if (!isLast) return;
      const left = start + widthOf(ctx, text, { font }) + 8;
      box(ctx, left, baseline - 24, 40, 30, 12);
      ctx.fillStyle = color;
      ctx.fill();
      write(ctx, `×${count}`, left + 20, baseline - 1.5, { font: `700 21.6px ${SANS}`, color: look.to, align: 'center' });
    });
    x += width + gap;
  });
}

/** Чекає на файли шрифтів: латиниця й кирилиця лежать окремо, тож шукаємо за самими словами. */
const loadFonts = (text: string) => Promise.all([
  ...['500', '600', '700', 'italic 500', 'italic 600'].map((style) => `${style} 30px "IBM Plex Sans"`), ...['400', '500'].map((style) => `${style} 30px "IBM Plex Mono"`),
].map((font) => document.fonts.load(font, text)));

export async function drawCard(canvas: HTMLCanvasElement, share: Share): Promise<void> {
  const { ui: { share: T, brand, siteName }, name, theme, portrait, wheel } = share;
  const look = LOOKS[theme];
  const lead = leadOf(portrait.balance);
  const color = lead ? look.elements[lead] : look.even;
  const star = theme === 'dark' ? look.ink : color;
  const leadText = lead ? fill(T.lead, { element: T.elements[lead] }) : portrait.balance ? T.leadEven : T.leadNoTime;
  const pictures = await Promise.all(portrait.supports.slice(0, 3).map(({ art }) => pictureOf(art, color).catch(() => undefined)));
  await loadFonts([siteName, siteName.toUpperCase(), T.pillars.toUpperCase(), name, T.title, leadText, T.call, T.pillars, ...portrait.keywords, ...portrait.supports.map((x) => x.name), brand.tagline, 'ASC MC×«»“”'].join(''));

  Object.assign(canvas, SIZE);
  const ctx = canvas.getContext('2d')!;
  drawBackground(ctx, look, color);
  drawSky(ctx, look);

  const upper = siteName.toUpperCase();
  drawLogo(ctx, MARGIN, 76.7, 54, look.brand);
  write(ctx, upper, 134, 100, { font: `400 22px ${MONO}`, color: look.brand, spacing: 7 });
  write(ctx, brand.tagline, 134, 125, { font: `400 17px ${SANS}`, color: look.muted, spacing: 2 });
  drawMeter(ctx, W - MARGIN - 250, MARGIN, look, portrait.balance, lead);

  const heading = name || T.title;
  const size = 72 * Math.min(1, INNER / widthOf(ctx, heading, { font: `700 72px ${SANS}` }));
  write(ctx, heading, MARGIN, 238, { font: `700 ${size}px ${SANS}`, color: look.ink, halo: [[18, fade(color, look.alpha.text)]] });
  const subtitle = { font: `600 26px ${SANS}`, spacing: 0.5 };
  const line2 = name ? `${T.title} · ${leadText}` : leadText;
  write(ctx, line2, MARGIN, 286, { ...subtitle, color });
  (lead ? [lead] : ELEMENTS).forEach((element, i) => elementSign(ctx, element, MARGIN + widthOf(ctx, line2, subtitle) + 26 + i * 32, 276, 24.4, look.elements[element], 2.4, true));

  const zone = { x: MARGIN, y: 317, width: INNER, height: 990 };
  const scale = 740 / 1080;
  const center = { x: W / 2, y: zone.y + zone.height / 2 };
  glow(ctx, 34, fade(color, 0.2), () => dot(ctx, center.x, center.y, 486 * scale, color));
  aside(ctx, () => {
    ctx.translate(center.x, center.y);
    ctx.scale(scale, scale);
    drawWheel(ctx, wheel, { look, color, star, element: lead, bright: [...new Set(portrait.bigThree.map(({ sign }) => sign))] });
  });
  const fontOf = (i: number, px: number) => `italic ${i % 3 ? 500 : 600} ${px}px ${SANS}`;
  const words = placeWords(portrait.keywords, { width: zone.width, height: zone.height, radius: 500 * scale + 6 }, (text, px) => widthOf(ctx, text, { font: fontOf(0, px) }));
  words.forEach(({ text, x, y, size: px }, i) => write(ctx, text, zone.x + x, zone.y + y + px * 0.35, {
    font: fontOf(i, px), color: i % 3 ? look.ink : color, align: 'center',
    halo: i % 3 ? [[3, look.to], [14, look.from]] : theme === 'dark' ? [[3, look.to], [10, look.to], [22, fade(color, 0.6)]] : [[18, fade(color, look.alpha.text)]],
  }));

  drawSigns(ctx, share, look, color, star, 1327);
  write(ctx, T.pillars.toUpperCase(), MARGIN, 1526, { font: `400 18px ${MONO}`, color: look.muted, spacing: 4.7 });
  if (portrait.supports.length) drawPillars(ctx, share, look, color, pictures, 1541);

  line(ctx, [[MARGIN, 1821], [W - MARGIN, 1821]], fade(color, 0.47), 1.5);
  write(ctx, T.call, MARGIN, 1862, { font: `500 23px ${SANS}`, color: look.ink });
  write(ctx, upper, W - MARGIN, 1861, { font: `500 20px ${MONO}`, color: look.brand, align: 'right', spacing: 5.2 });
}
