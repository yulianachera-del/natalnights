/** Голос розбору однією мовою: тексти, назви в потрібній формі й рядки «Чому так?». */
import { type House, type Lang, type Sign, cap, fill, texts } from '../../lib/texts.ts';
import { words } from '../../lib/words.ts';
import type { Aspect } from '../natal/aspects.ts';
import { type ChartKey, type Planet, isAngle } from '../natal/chart.ts';
import * as en from './en.ts';
import type { NatalView, ViewPoint } from './facts.ts';
import { unique } from './map.ts';
import type { ReadingItem, Step } from './types.ts';
import * as uk from './uk.ts';

/** Лише те, що є обома мовами: текст, якого бракує в одній, не можна вжити в розборі. */
export type Shared<English, Ukrainian> = {
  [Part in keyof English & keyof Ukrainian]: { [Key in keyof English[Part] & keyof Ukrainian[Part]]: English[Part][Key] };
};
type Dictionary = Shared<typeof en.dictionary, typeof uk.dictionary>;
type Grammar = Omit<typeof en.grammar, 'planetsBySign'> & { planetsBySign(places: [name: string, sign: string][]): string };
const VOICES: Record<Lang, { dictionary: Dictionary; grammar: Grammar }> = { uk, en };

/** 12°34′: мінути округлено, як у таблиці положень. */
export function degrees(x: number): string {
  const minutes = Math.round(x * 60);
  return `${Math.floor(minutes / 60)}°${String(minutes % 60).padStart(2, '0')}′`;
}

export type Voice = ReturnType<typeof voice>;
export function voice(lang: Lang) {
  const { dictionary: t, grammar } = VOICES[lang];
  const { nom, gen, loc } = texts(lang).sign;
  const { ordinal: nth, number } = words(lang);
  const { lines } = t;
  /** Назва серед речення, на його початку й без артикля. */
  const mid = (key: ChartKey) => lines.POINT[key];
  const start = (key: ChartKey) => cap(lines.POINT[key]);
  const short = (key: ChartKey) => lines.NAME[key];
  const tenths = (x: number) => number(x.toFixed(1));

  /** «12°34′ Лев, 3-й дім, ретроградний». */
  const place = ({ degree, sign, retrograde }: Pick<ViewPoint, 'degree' | 'sign' | 'retrograde'>, house = '') =>
    `${degrees(degree)} ${nom[sign]}${house}${retrograde ? lines.RETROGRADE : ''}`;
  const point = (p: ViewPoint, label = short(p.key)) => `${label}: ${place(p, p.house && !isAngle(p.key) ? inHouse(p.house) : '')}`;
  const orb = (x: number) => `${x < 0.05 ? lines.ORB_TINY : tenths(x)}°`;
  const inHouse = (house: number) => fill(lines.HOUSE_SUFFIX, { nth: nth(house) });
  const count = (label: string, names: string[]) => fill(lines.COUNT, { label, n: names.length }) + (names.length ? ` — ${names.join(', ')}` : '');

  /** Готовий пункт: милозвучність у складених реченнях, «чому так» без повторів. */
  const item = (parts: Omit<ReadingItem, 'steps' | 'why'> & { steps?: Step[]; why: (string | false | undefined)[] }): ReadingItem => ({
    ...parts,
    paragraphs: parts.paragraphs.map(grammar.smooth),
    steps: (parts.steps ?? []).map(([label, text]) => [grammar.smooth(`${label}.`).slice(0, -1), grammar.smooth(text)]),
    why: unique(parts.why.filter((line): line is string => !!line)),
  });

  return {
    ...grammar, lang, t, nom, gen, loc, nth, number, tenths, mid, start, short, inHouse, item,
    /** «the Ascendant», але «Sun»: артикль лише в кутів карти. */
    shortThe: (key: ChartKey) => (isAngle(key) ? mid(key) : short(key)),
    actsInSign: (key: ChartKey, sign: Sign) => fill(t.base.ACTS_IN_SIGN, { name: start(key), loc: loc[sign], style: t.base.SIGN_STYLE[sign] }),
    houseStep: (planet: Planet, house: House) => `${t.base.HOUSE_STEP[planet][house]}.`,
    why: {
      point: ({ points }: NatalView, key: ChartKey, label?: string) => points[key] && point(points[key], label),
      place, orb,
      aspect: ({ a, b, aspect, orb: x }: Aspect) => fill(lines.ASPECT_LINE, {
        a: short(a), b: short(b), aspect: lines.ASPECT[aspect as keyof typeof lines.ASPECT], orb: orb(x),
      }),
      cusp({ cusps }: Pick<NatalView, 'cusps'>, house: number) {
        const { degree, sign } = cusps![house - 1]!;
        return fill(lines.CUSP, { nth: nth(house), place: `${degrees(degree)} ${nom[sign]}` });
      },
      ruler: (sign: Sign, planet: ChartKey, old = false) => fill(old ? lines.RULER_OLD : lines.RULER, { sign: nom[sign], gen: gen[sign], planet: short(planet) }),
      signs: ({ points }: NatalView, label: string, planets: Planet[]) => count(label, planets.map((p) => `${short(p)} (${nom[points[p].sign]})`)),
      houses: ({ points }: NatalView, label: string, planets: Planet[]) =>
        count(label, planets.map((p) => `${short(p)} (${inHouse(points[p].house!).replace(', ', '')})`)),
    },
  };
}
