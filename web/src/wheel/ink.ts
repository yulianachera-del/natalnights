/** Скільки місця займає намальоване: за цим сусідні планети розсуваються рівно настільки, щоб не торкатися. */
import type { ChartKey } from '../server/natal/chart.ts';

/** Половина ширини й висоти малюнка від його центра. */
export interface Ink { width: number; height: number }
export const inkOf = ([width, height]: readonly [number, number], scale = 1): Ink => ({ width: width * scale, height: height * scale });

/** Значки точок: множник розміру і [пів ширини, пів висоти] в рамці 24×24. */
export const POINT_INK: Record<ChartKey, { scale: number; half: readonly [number, number] }> = {
  sun: { scale: 1.1, half: [9.75, 9.75] },
  moon: { scale: 1, half: [8.3, 10.1] },
  mercury: { scale: 1, half: [5.3, 10.1] },
  venus: { scale: 1, half: [6.65, 10.1] },
  mars: { scale: 0.95, half: [10.1, 10.1] },
  jupiter: { scale: 0.95, half: [8.55, 10.1] },
  saturn: { scale: 0.95, half: [6.25, 10.1] },
  uranus: { scale: 0.95, half: [9.35, 10.1] },
  neptune: { scale: 0.95, half: [10.1, 9.3] },
  pluto: { scale: 1, half: [7.15, 10.25] },
  mean_node: { scale: 0.95, half: [10, 7.55] },
  chiron: { scale: 0.95, half: [6.05, 10.1] },
  ascendant: { scale: 0.95, half: [11.55, 7.85] },
  medium_coeli: { scale: 0.95, half: [12.05, 6.95] },
  descendant: { scale: 1, half: [11.5, 7.8] },
  imum_coeli: { scale: 1, half: [8.05, 7.8] },
  mean_lilith: { scale: 1, half: [4.6, 10.1] },
};

/** Знаки від Овна в рамці 32×32. */
export const SIGN_INK: readonly (readonly [number, number])[] = [
  [13.45, 12.75], [12.85, 13.45], [13.15, 13.45], [13.45, 10.55], [10.55, 13.45], [11.1, 13.45],
  [13.45, 11.3], [12.25, 13.45], [13.45, 13.45], [13.45, 12.85], [13.45, 9.05], [10.85, 13.45],
];

/** Підписи «14º», «32'» і «RX»: виміряно для шрифту Arial. */
const digits = (value: number) => (value === 4 ? 0.8 : value === 11 ? 1.2 : value < 10 ? 0.7 : 1.3);
export const degreesInk = (value: number, font: number): Ink => ({ width: (digits(value) + 0.2) * font / 2, height: font / 2 });
export const minutesInk = (value: number, font: number): Ink => ({ width: digits(value) * font / 2, height: font / 2 });
export const markInk = (font: number): Ink => ({ width: 0.7 * font, height: font / 2 });
/** Цифри стоять вище за середину рядка; ті, що не мають заокруглення внизу, — ще трохи вище. */
export const lift = (label: string) => (/^[1247]+º/.test(label) ? 0.1075 : /^[1247]+'/.test(label) ? 0.1025 : label.endsWith("'") ? 0.095 : 0.1);
