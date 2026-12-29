/** Повна натальна карта одним файлом: коло, дані народження, списки планет і домів та сітка аспектів. */
import { escapeHtml } from '../lib/html.ts';
import type { HouseSystem } from '../lib/person.ts';
import type { Lang } from '../lib/texts.ts';
import { norm360 } from '../lib/zodiac.ts';
import type { Chart, ChartKey } from '../server/natal/chart.ts';
import type { WheelAspect } from './aspects.ts';
import { circle, glyph, n } from './geometry.ts';
import { ASPECTS, POINTS, RETROGRADE, SIGNS } from './glyphs.ts';
import { LABELS } from './labels.ts';
import { PALETTES, type Palette, type WheelTheme } from './themes.ts';
import { singleWheel, svg } from './wheel.ts';

export interface FullOptions {
  theme: WheelTheme;
  lang: Lang;
  name: string;
  place: string;
  /** Місцеві дата й час народження та зсув від UTC, як його показує сайт. */
  date: string;
  time: string;
  offset: string;
  /** Система, за якою справді пораховано доми: O — Порфирій за полярним колом. */
  houseSystem: HouseSystem | 'O';
}
type Points = Chart['points'];

/** Порядок точок у списку й сітці; число — вага точки в розподілі за стихіями та хрестами. */
const WEIGHTS: readonly (readonly [ChartKey, number])[] = [
  ['sun', 2], ['moon', 2], ['mercury', 1.5], ['venus', 1.5], ['mars', 1.5], ['jupiter', 1], ['saturn', 1], ['uranus', 0.5], ['neptune', 0.5], ['pluto', 0.5],
  ['mean_node', 0.5], ['chiron', 0.6], ['ascendant', 2], ['medium_coeli', 1.5], ['descendant', 1.5], ['imum_coeli', 1.5], ['mean_lilith', 0.5],
];
const KEYS = WEIGHTS.map(([key]) => key);
const signOf = (longitude: number) => Math.floor(longitude / 30) % 12;

/** Частки у відсотках, що разом дають рівно 100: залишок округлення дістається найбільшим дробам. */
function shares(points: Points, groups: number): number[] {
  const sums = Array<number>(groups).fill(0);
  for (const [key, weight] of WEIGHTS) sums[signOf(points[key].longitude) % groups]! += weight;
  const total = sums.reduce((a, b) => a + b);
  const exact = sums.map((sum) => sum * 100 / total);
  const whole = exact.map(Math.floor);
  const rest = 100 - whole.reduce((a, b) => a + b);
  const largest = exact.map((_, i) => i).sort((i, j) => (exact[j]! - whole[j]!) - (exact[i]! - whole[i]!)).slice(0, rest);
  return whole.map((x, i) => (largest.includes(i) ? x + 1 : x));
}

/** Молодик і повня тривають ±6,4° навколо точної фази, чверті — ±19,3°. */
const PHASE_ENDS = [6.43, 70.71, 109.29, 173.57, 186.43, 250.71, 289.29, 353.57];
const phaseIndex = (angle: number) => Math.max(PHASE_ENDS.findIndex((end) => angle < end), 0);

/** Освітлена частина диска: зовнішня дуга й межа тіні. */
function moon(angle: number): string {
  const [limb, shadow] = angle < 180 ? [1, 0] : [0, 1];
  const cos = Math.cos(angle * Math.PI / 180);
  return circle(10, 'fill="#000"') + `<path d="M0-10A10 10 0 0 ${limb} 0 10A${n(10 * Math.abs(cos))} 10 0 0 ${cos > 0 ? shadow : limb} 0-10Z" fill="#fff"/>`
    + circle(10, 'fill="none" stroke="#000" stroke-width=".5" stroke-opacity=".5"');
}

/** Чи було Сонце над горизонтом: за полярним колом сторона від Асцендента цього не каже, тож рахуємо висоту. */
function isDay({ utc, lat, lng, points }: Pick<Chart, 'utc' | 'lat' | 'lng' | 'points'>): boolean {
  const { sin, cos, PI } = Math;
  const J2000 = 10957.5;
  const [sidereal, sun, latitude, tilt] = [280.46062 + 360.98564737 * (utc / 864e5 - J2000) + lng, points.sun.longitude, lat, 23.44].map((x) => x * PI / 180) as [number, number, number, number];
  return cos(latitude) * (cos(sidereal) * cos(sun) + sin(sidereal) * sin(sun) * cos(tilt)) + sin(latitude) * sin(sun) * sin(tilt) >= 0;
}

const two = (x: number) => String(x).padStart(2, '0');
function position(longitude: number): string {
  const seconds = Math.floor((longitude % 30) * 3600 + 1e-6);
  return `${Math.floor(seconds / 3600)}°${two(Math.floor(seconds / 60) % 60)}'${two(seconds % 60)}"`;
}
function coordinate(value: number, [plus, minus]: readonly [string, string]): string {
  const seconds = Math.round(Math.abs(value) * 3600);
  return `${Math.floor(seconds / 3600)}°${Math.floor(seconds / 60) % 60}'${seconds % 60}" ${value < 0 ? minus : plus}`;
}

const text = (x: number, y: number, content: string, { color = '', end = false, size = 10 } = {}) =>
  `<text x="${x}" y="${y}" font-size="${size}"${color && ` fill="${color}"`}${end ? ' text-anchor="end"' : ''}>${escapeHtml(content)}</text>`;

const ROW = 14;
const signGlyph = (longitude: number, x: number, y: number, palette: Palette) =>
  glyph(SIGNS[signOf(longitude)]!, [x, y], 0.3, palette.signs[signOf(longitude) % 4]!);

/** Трикутна сітка: на діагоналі планети від Ліліт до Сонця, на перетині рядка й стовпця — аспект між ними. */
function aspectGrid(aspects: readonly WheelAspect[], palette: Palette): string {
  const keys = KEYS.toReversed();
  const cell = (i: number) => [545 + ROW * i, 518 - ROW * i] as const;
  const boxes = keys.flatMap((_, row) => keys.slice(row).map((_, k) => `M${cell(row + k)[0]} ${cell(row)[1]}h${ROW}v${ROW}h-${ROW}Z`));
  const points = keys.map((key, i) => glyph(POINTS[key], [cell(i)[0] + 6.8, cell(i)[1] + 5.8], 0.4, palette.points[key]));
  const signs = aspects.map(({ a, b, aspect }) => {
    const [row, column] = [keys.indexOf(a), keys.indexOf(b)].sort((i, j) => i - j) as [number, number];
    return glyph(ASPECTS[aspect], [cell(column)[0] + 6, cell(row)[1] + 6], 1, palette.aspects[aspect], 0.622);
  });
  return `<path d="${boxes.join('')}" fill="none" stroke="${palette.ink}" stroke-width=".5"/>${points.join('')}${signs.join('')}`;
}

export function fullChart(
  chart: Omit<Chart, 'houseSystem'>, aspects: readonly WheelAspect[],
  { theme, lang, name, place, date, time, offset, houseSystem }: FullOptions,
): string {
  const { points, cusps, lat, lng } = chart;
  const [t, palette] = [LABELS[lang], PALETTES[theme]];
  const [north, south, east, west] = t.sides;
  const title = `${name} - ${t.title}`;
  const phase = norm360(points.moon.longitude - points.sun.longitude);
  const weekday = new Intl.DateTimeFormat(lang, { weekday: 'long', timeZone: 'UTC' }).format(new Date(`${date}T00:00Z`));

  const birth = [
    `${t.place}:`, place, `${t.latitude}: ${coordinate(lat, [north, south])}`, `${t.longitude}: ${coordinate(lng, [east, west])}`,
    `${date} ${time} [${offset}]`, `${t.weekday}: ${weekday[0]!.toUpperCase()}${weekday.slice(1)}`,
  ].map((row, i) => text(20, 58 + 12 * i, row));
  const balance = (y: number, heading: string, names: readonly string[], colors: readonly string[]) => text(20, y, `${heading}:`)
    + shares(points, names.length).map((share, i) => text(20, y + ROW + 12 * i, `${names[i]} ${share}%`, { color: colors[i] })).join('');
  const about = [
    `${t.phase}: ${t.phases[phaseIndex(phase)]}`, t.zodiac, `${t.sect}: ${isDay(chart) ? t.day : t.night}`, `${t.houses}: ${t.system[houseSystem]}`, t.perspective,
  ].map((row, i) => text(20, 473 + ROW * i, row));
  const planets = KEYS.map((key, i) => {
    const { longitude, retrograde } = points[key];
    const y = 40 + ROW * i;
    return text(665, y, t.point[key], { end: true }) + glyph(POINTS[key], [674.8, y - 3.2], 0.4, palette.points[key])
      + text(726, y, position(longitude), { end: true }) + signGlyph(longitude, 732.8, y - 3.2, palette)
      + (retrograde ? glyph(RETROGRADE, [742, y - 3], 0.5, palette.ink) : '');
  });
  const houses = cusps.map(({ longitude }, i) => {
    const y = 40 + ROW * i;
    // нерозривні пробіли вирівнюють одноцифрові номери з двоцифровими
    return text(810, y, `${t.cusp} ${i < 9 ? '\u00a0\u00a0' : ''}${i + 1}:`, { end: true })
      + signGlyph(longitude, 814.8, y - 3.2, palette) + text(823, y, position(longitude));
  });
  return svg('0 -15 890 580', title, palette, `<g fill="${palette.ink}">${text(20, 22, title, { size: 24 })}${birth.join('')}`
    + balance(138, t.elements, t.element, palette.elements) + balance(208, t.qualities, t.quality, palette.qualities)
    + `<g transform="translate(30 448)">${moon(phase)}</g>${about.join('')}${planets.join('')}${houses.join('')}</g>${aspectGrid(aspects, palette)}`
    + `<g transform="translate(340 290) scale(4.8)">${singleWheel({ points, cusps }, aspects, palette)}</g>`);
}
