/** Кольори кола за темами. Коло вставляють і в сторінку, і в PDF, і в окремий файл, тож це готові значення, а не змінні CSS. */
import type { AspectKey } from '../lib/texts.ts';
import type { ChartKey } from '../server/natal/chart.ts';

export type WheelTheme = 'site' | 'classic' | 'dark' | 'black-and-white';

type Four = readonly [fire: string, earth: string, air: string, water: string];
export interface Palette {
  ink: string;
  paper: string;
  /** Межі кілець і поділки градусів. */
  border: string;
  /** Кільце планет: одинарне чи внутрішнє і зовнішнє. */
  rings: readonly [inner: string, outer: string];
  houseRing: string;
  /** Лінії домів; cuspBehind — там, де лінія проходить під підписами планети. */
  cusp: string;
  cuspBehind: readonly [inner: string, outer: string];
  houseNumber: string;
  retrograde: string;
  /** Лінія від розсунутої планети до її справжнього місця. */
  tether: string;
  sectors: Four;
  sectorOpacity: number;
  signs: Four;
  points: Record<ChartKey, string>;
  aspects: Record<AspectKey, string>;
  elements: Four;
  qualities: readonly [cardinal: string, fixed: string, mutable: string];
}

const classic: Palette = {
  ink: '#000000', paper: '#ffffff', border: '#d4d4d8', rings: ['#f4f4f5', '#e8e8ed'], houseRing: '#e4e4e7',
  cusp: '#81818d', cuspBehind: ['#ccccd1', '#c4c4cb'], houseNumber: '#8a3f16', retrograde: '#b03030', tether: '#8a8278',
  sectors: ['#ffb880', '#b59e80', '#b4d6f8', '#95a4b8'], sectorOpacity: 1, signs: ['#b25000', '#6b3d00', '#1473d6', '#2b4972'],
  points: {
    sun: '#7e3e00', moon: '#150052', mercury: '#520800', venus: '#400052', mars: '#540000', jupiter: '#47133d',
    saturn: '#124500', uranus: '#6f0766', neptune: '#06537f', pluto: '#713f04', mean_node: '#4c1541', chiron: '#505705',
    ascendant: '#7f3f00', medium_coeli: '#a80000', descendant: '#0000ff', imum_coeli: '#000000', mean_lilith: '#000000',
  },
  aspects: {
    conjunction: '#5757e2', sextile: '#bb8b23', square: '#dc0000', trine: '#2ba800', opposition: '#510060',
    'semi-sextile': '#810757', quintile: '#1f99b3', quincunx: '#20a0b1',
  },
  elements: ['#943b00', '#6a2d04', '#414ac2', '#630e73'], qualities: ['#943b00', '#6a2d04', '#630e73'],
};

const SITE_ELEMENTS: Four = ['#b8603f', '#836c4a', '#4f74a3', '#3f7f78'];

export const PALETTES: Record<WheelTheme, Palette> = {
  classic,
  site: {
    ...classic,
    ink: '#2b2f3a', border: '#ddd3ec', rings: ['#fbfaf7', '#f5f1fa'], houseRing: '#f1e5d3', cusp: '#8c7fb0', cuspBehind: ['#d9d0ea', '#d3c9e6'],
    sectors: ['#f3cbb8', '#ddd1b6', '#cfdcee', '#bfdad4'], signs: SITE_ELEMENTS,
    points: { ...classic.points, ascendant: '#8a3f16', medium_coeli: '#8a3f7a', descendant: '#4f74a3', imum_coeli: '#3f3f55' },
    aspects: { ...classic.aspects, conjunction: '#7b5ea7', sextile: '#2a9d8f', trine: '#2a9d8f', square: '#d1495b', opposition: '#d1495b' },
    elements: SITE_ELEMENTS, qualities: ['#8a3f16', '#4f74a3', '#3f7f78'],
  },
  dark: {
    ink: '#c8cbd0', paper: '#0f172a', border: '#384a6b', rings: ['#1a2540', '#162038'], houseRing: '#243050',
    cusp: '#627cad', cuspBehind: ['#334366', '#314061'], houseNumber: '#f4bf50', retrograde: '#fb7085', tether: '#5c7193',
    sectors: ['#131c2e', '#1e293b', '#131c2e', '#1e293b'], sectorOpacity: 1, signs: ['#f792c6', '#f4bf50', '#38bdf8', '#a3abfa'],
    points: {
      sun: '#f4bf50', moon: '#a3abfa', mercury: '#38bdf8', venus: '#f792c6', mars: '#f4bf50', jupiter: '#38bdf8',
      saturn: '#a3abfa', uranus: '#f792c6', neptune: '#38bdf8', pluto: '#a3abfa', mean_node: '#f4bf50', chiron: '#a3abfa',
      ascendant: '#f4bf50', medium_coeli: '#f4bf50', descendant: '#f4bf50', imum_coeli: '#f4bf50', mean_lilith: '#a3abfa',
    },
    aspects: {
      conjunction: '#2dd4bf', sextile: '#2dd4bf', square: '#fc93a3', trine: '#2dd4bf', opposition: '#fc93a3',
      'semi-sextile': '#2dd4bf', quintile: '#a3abfa', quincunx: '#a3abfa',
    },
    elements: ['#f57aba', '#f4bf50', '#38bdf8', '#949ef9'], qualities: ['#2dd4bf', '#f4bf50', '#fb7a8d'],
  },
  'black-and-white': {
    ink: '#111111', paper: '#ffffff', border: '#a0a0a0', rings: ['#e8e8e8', '#d8d8d8'], houseRing: '#d0d0d0',
    cusp: '#727272', cuspBehind: ['#bfbfbf', '#b4b4b4'], houseNumber: '#111111', retrograde: '#444444', tether: '#808080',
    sectors: ['#f0f0f0', '#d9d9d9', '#f0f0f0', '#d9d9d9'], sectorOpacity: 0.5, signs: ['#000000', '#000000', '#000000', '#000000'],
    points: Object.fromEntries(Object.keys(classic.points).map((key) => [key, '#000000'])) as Palette['points'],
    aspects: {
      conjunction: '#222222', sextile: '#333333', square: '#000000', trine: '#222222', opposition: '#000000',
      'semi-sextile': '#333333', quintile: '#555555', quincunx: '#444444',
    },
    elements: ['#555555', '#333333', '#111111', '#585858'], qualities: ['#222222', '#444444', '#595959'],
  },
};
