import type { ChartKey } from '../server/natal/chart.ts';

/** Астрологічні знаки. Невидимий U+FE0E просить малювати символ шрифтом, а не кольоровим емодзі. */
const GLYPHS = {
  Ari: '♈', Tau: '♉', Gem: '♊', Can: '♋', Leo: '♌', Vir: '♍', Lib: '♎', Sco: '♏', Sag: '♐', Cap: '♑', Aqu: '♒', Pis: '♓',
  Sun: '☉', Moon: '☽', Mercury: '☿', Venus: '♀', Mars: '♂', Jupiter: '♃', Saturn: '♄', Uranus: '♅', Neptune: '♆', Pluto: '♇',
  Mean_North_Lunar_Node: '☊', Chiron: '⚷', Mean_Lilith: '⚸',
  Ascendant: 'AC', Medium_Coeli: 'MC', Descendant: 'DC', Imum_Coeli: 'IC',
  conjunction: '☌', sextile: '⚹', square: '□', trine: '△', opposition: '☍', 'semi-sextile': '⚺', quintile: 'Q', quincunx: '⚻',
  phase: '◐', full: '○', crescent: '☾', retro: '℞', eclipse: '●',
} as const;
export type GlyphName = keyof typeof GLYPHS;

const isLetters = (mark: string) => /^[A-Z]+$/.test(mark);
export const glyph = (name: GlyphName): string => {
  const mark = GLYPHS[name];
  return isLetters(mark) ? mark : `${mark}\uFE0E`;
};
/** AC, MC, DC, IC — літери, а не символи: у плитках вони дрібніші. */
export const isText = (mark: string) => isLetters(mark);

const CHART_NAMES: Record<string, GlyphName> = {
  mean_node: 'Mean_North_Lunar_Node', mean_lilith: 'Mean_Lilith', medium_coeli: 'Medium_Coeli', imum_coeli: 'Imum_Coeli',
};
/** Значок точки карти: «sun» → ☉, «ascendant» → AC. */
export const pointGlyph = (key: ChartKey) => glyph(CHART_NAMES[key] ?? ((key[0]!.toUpperCase() + key.slice(1)) as GlyphName));
