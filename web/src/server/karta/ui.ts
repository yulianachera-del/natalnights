/** Слова екранів карти однією мовою: сторінка віддає їх браузеру разом із розміткою. */
import enForecasts from '../../texts/en/forecasts.json' with { type: 'json' };
import enSynastry from '../../texts/en/synastry.json' with { type: 'json' };
import ukForecasts from '../../texts/uk/forecasts.json' with { type: 'json' };
import ukApp from '../../texts/uk/app.json' with { type: 'json' };
import glossary from '../../texts/uk/glossary.json' with { type: 'json' };
import seo from '../../texts/uk/seo.json' with { type: 'json' };
import ukSynastry from '../../texts/uk/synastry.json' with { type: 'json' };
import { glyph, pointGlyph } from '../../lib/glyphs.ts';
import { type Lang, SIGNS, type Sign } from '../../lib/text.ts';
import type { AspectKey } from '../../lib/texts.ts';
import { voice } from '../forecast/say.ts';
import { CHART_KEYS, type ChartKey } from '../natal/chart.ts';
import { noTimeTexts, ui } from './moment.ts';

const pick = <T extends object, K extends keyof T>(from: T, ...keys: K[]) => Object.fromEntries(keys.map((key) => [key, from[key]])) as Pick<T, K>;
/** Назва й значок. */
export interface Named { name: string; glyph: string }

export type Ui = ReturnType<typeof uiOf>;
export function uiOf(lang: Lang) {
  const { f, short, nom, t: { lines } } = voice(lang);
  const synastry = { uk: ukSynastry, en: enSynastry }[lang];
  return {
    ...ui(lang), lang, siteName: seo.SITE_NAME,
    noTime: pick(noTimeTexts(lang), 'CHECKBOX', 'CHECKBOX_HELP', 'RANGE_LABEL', 'RANGE_HELP', 'RANGE_PRESET', 'RANGE_DAY', 'RANGE_CUSTOM', 'RANGE_FROM', 'RANGE_TO', 'RANGE_BAD',
      'HALF_UNKNOWN', 'HALF_HELP', 'UNKNOWN', 'BEFORE', 'AFTER', 'RANGE_VALUE', 'CHART_LEAD'),
    monthPage: pick(f.month, 'LEAD', 'DAY_LABEL', 'DAY_HELP', 'HINT', 'LEGEND', 'QUIET_DAY', 'ACCURACY', 'WEEKDAYS'),
    yearPage: pick(f.year, 'OVERVIEW_LABEL', 'LEAD', 'DAY_LABEL', 'DAY_HELP', 'CITY_LABEL', 'STRIP_HINT', 'PAST_SUMMARY', 'NOW_MARK', 'NO_EVENTS'),
    retroPage: pick(f.retro, 'LEAD', 'OVERVIEW_LABEL', 'DAY_LABEL', 'DAY_HELP', 'TIMELINE_TITLE', 'TODAY_MARK', 'STATIONS', 'CYCLES_TITLE', 'NOW_TITLE', 'GO_HINT', 'NOW_NONE', 'SHADOW_ABOUT', 'PAST', 'LEGEND', 'PAGE_NOTE'),
    progressionsPage: pick(f.progressions, 'OVERVIEW_LABEL', 'LEAD', 'DAY_LABEL', 'DAY_HELP'),
    synastryPage: pick(synastry, 'PICK_LABEL', 'PICK_BUTTON', 'PICK_HINT', 'NAME_EDIT_TITLE', 'NAME_EDIT_NAME', 'NAME_EDIT_NAME_HELP', 'NONAME_HINT', 'PICK_EMPTY', 'ADD_TITLE', 'ADD_HINT', 'ADD_MISSING', 'ADD_NO_CITY', 'ADD_FAILED'),
    forecastsPage: pick({ uk: ukForecasts, en: enForecasts }[lang], 'OVERVIEW', 'LEAD', 'START', 'OPEN', 'PICK_LABEL', 'PICK_HINT', 'PICK_HELP', 'TAGLINE', 'NO_TIME'),
    /** Відмінювання імені — лише українською. */
    genitive: lang === 'uk' ? pick(ukSynastry, 'NAME_EDIT_GEN', 'NAME_EDIT_GEN_HELP') : null,
    points: Object.fromEntries(CHART_KEYS.map((key) => [key, { name: short(key), glyph: pointGlyph(key) }])) as Record<ChartKey, Named>,
    signs: Object.fromEntries(SIGNS.map((sign) => [sign, { name: nom[sign], glyph: glyph(sign) }])) as Record<Sign, Named>,
    aspects: Object.fromEntries(Object.entries(lines.ASPECT).map(([key, name]) => [key, { name, glyph: glyph(key as AspectKey) }])) as Record<AspectKey, Named>,
    glossary: lang === 'uk' ? glossary : null,
    /** Пошук знає закінчення й теми лише українською. */
    search: lang === 'uk' ? ukApp.search : null,
  };
}
