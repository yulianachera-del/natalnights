/** Панель «Небо сьогодні» й картка «Сьогодні для вас». */
import { DAY_MS, momentOf } from '../../lib/dates.ts';
import { type Lang, type Sign, fill } from '../../lib/texts.ts';
import { norm360 } from '../../lib/zodiac.ts';
import { position } from '../ephemeris.ts';
import { nextQuarters } from '../events.ts';
import { type NatalView, houseAt } from '../reading/facts.ts';
import { retroNow, retrogradeOn } from './retro-report.ts';
import { type Voice, voice } from './say.ts';
import { type TransitNow, isHeavy, transitsAt } from './transits.ts';
import type { SkyBlock, SkyPanel, TodayCard } from './types.ts';

const PHASE_ICONS = ['🌑', '🌒', '🌓', '🌔', '🌕', '🌖', '🌗', '🌘'];
const MOON_EVENTS = 4;
/** Номер дня від 1 січня 1 року: за ним чергуються «думки дня». */
const FIRST_DAY = 719_163;

/** Сонце, Місяць і фаза на полудень дня за всесвітнім часом. */
function skyOf(date: string) {
  const noon = momentOf(date, 12, 'UTC');
  const [sun, moon] = [position('sun', noon).longitude, position('moon', noon).longitude];
  return { noon, sun, moon, phase: Math.floor(norm360(moon - sun) / 45) };
}
/** Найточніший транзит дня. */
const closest = (view: NatalView, noon: number): TransitNow | undefined =>
  transitsAt(view, noon).reduce<TransitNow | undefined>((best, x) => (best && best.orb <= x.orb ? best : x), undefined);
const titleOf = ({ planet, point, aspect }: TransitNow, say: Voice) => `${say.short(planet)} → ${say.short(point)}: ${say.aspectName(aspect)}`;

export function skyPanel(view: NatalView | null, date: string, lang: Lang, zone = 'UTC'): SkyPanel {
  const say = voice(lang);
  const T = say.f.sky;
  const { noon, sun, moon, phase } = skyOf(date);
  const [sunSign, moonSign] = [say.signAt(sun), say.signAt(moon)];
  const inSign = (template: string, sign: Sign) => fill(template, { loc: say.loc[sign] });
  const back = retrogradeOn(date, zone).map(({ planet }) => say.short(planet));
  const house = view && houseAt(view, moon);

  const sky = [
    `${PHASE_ICONS[phase]} **${T.PHASES[phase]}.** ${T.PHASE_MOOD[phase]}`,
    `☽︎ **${inSign(T.MOON, moonSign)}:** ${T.MOON_MOOD[moonSign]}`,
    ...(house ? [fill(T.MOON_IN_HOUSE, { h: say.nth(house), topic: T.HOUSE_TOPIC[house] })] : []),
    `☉︎ **${inSign(T.SUN, sunSign)}.**`,
    back.length ? fill(T.RETRO, { names: back.join(', ') }) : T.RETRO_NONE,
  ];

  const best = view && closest(view, noon);
  const day = !view ? [T.DAY_NONE] : !best ? [T.DAY_QUIET]
    : [fill(T.DAY, { title: titleOf(best, say), orb: say.tenths(best.orb) }), say.f.transits.TRANSIT_TEXT[best.planet][best.point][best.nature]];

  const events = nextQuarters(noon, MOON_EVENTS).map(({ utc, phase: n }) => {
    const [, m, d] = new Date(utc).toISOString().slice(0, 10).split('-') as [string, string, string];
    const at = position('moon', utc).longitude;
    const where = view && houseAt(view, at);
    const when = fill(T.SHORT_DAY, { d, m, day: Number(d), month: say.f.year.MONTHS[Number(m) - 1]!.slice(0, 3) });
    return { name: T.PHASES[n]!, when, line: `${PHASE_ICONS[n]} **${T.PHASES[n]}** — ${when}, ${inSign(T.MOON, say.signAt(at))}${where ? fill(T.MOON_HOUSE, { h: say.nth(where) }) : ''}` };
  });

  const R = say.f.retro;
  const retro = retroNow(view, date, say, zone).flatMap(({ title, paragraphs, steps }) =>
    [[`℞ **${title}**`, ...paragraphs].join('\n'), ...steps.map(([label, text]) => `**${label}** ${text}`)]);

  const blocks: SkyBlock[] = [
    { key: 'sky', title: T.TITLE_SKY, sub: T.SUB_SKY, lines: sky },
    { key: 'day', title: T.TITLE_DAY, sub: view ? T.SUB_DAY : T.SUB_DAY_NONE, lines: day },
    { key: 'moon', title: T.TITLE_MOON, sub: `${events[0]!.name} — ${events[0]!.when}`, lines: events.map(({ line }) => line), note: T.MOON_NOTE },
    {
      key: 'retro', title: R.TITLE, sub: R.SIDEBAR_SUB, lines: [`**${R.NOW_HEAD}**`, ...(retro.length ? retro : [R.NONE_NOW]), view ? R.MORE : R.MORE_NO_CHART], note: R.NOTE,
      links: view ? [{ text: R.MORE_LINK, step: 'retro' }] : [],
    },
  ];
  return {
    date, weekday: T.WEEKDAYS[(Date.parse(date) / DAY_MS + 3) % 7]!, dayText: say.dayMonth(date), phase: T.PHASES[phase]!,
    moon: { longitude: moon, text: inSign(T.MOON, moonSign) }, sun: { longitude: sun, text: inSign(T.SUN, sunSign) },
    thought: T.THOUGHTS[(Date.parse(date) / DAY_MS + FIRST_DAY) % T.THOUGHTS.length]!,
    blocks, note: T.SKY_NOTE, links: view ? [{ text: T.SKY_NOTE_LINK, step: 'transits' }] : [],
  };
}

/** Зведення дня звичайними словами: головний транзит, настрій за Місяцем і темп за ретроградними планетами. */
export function todayCard(view: NatalView, date: string, lang: Lang, zone = 'UTC'): TodayCard {
  const say = voice(lang);
  const T = say.f.today;
  const { noon, moon } = skyOf(date);
  const best = closest(view, noon);
  const tone = best && (best.nature === 'conj' ? (isHeavy(best.planet) ? 'intense' : 'easy') : best.nature === 'soft' ? 'easy' : 'hard');
  const [text, tip] = (best ? T.MAIN[best.point][tone!] : T.QUIET) as [string, string];
  const sign = say.signAt(moon);
  const house = houseAt(view, moon);
  const back = retrogradeOn(date, zone).map(({ planet }) => planet);
  const slowed = back.filter((planet) => planet === 'mercury' || planet === 'venus' || planet === 'mars');
  return {
    title: T.TITLE, dayText: say.dayMonth(date),
    main: { label: T.MAIN_LABEL, text, tip },
    mood: { label: T.MOOD_LABEL, text: house ? T.MOOD_HOUSE[house] : T.MOOD_SIGN[sign] },
    pace: { label: T.PACE_LABEL, text: slowed.length ? slowed.map((planet) => T.PACE[planet]).join(' ') : T.PACE_NONE },
    more: T.MORE, links: [{ text: T.MORE_LINK, step: 'month' }],
    why: [
      best ? fill(T.WHY_MAIN, { title: titleOf(best, say), orb: say.tenths(best.orb) }) : T.WHY_QUIET,
      fill(house ? T.WHY_MOON_HOUSE : T.WHY_MOON_SIGN, { nth: house ? say.nth(house) : '', sign: say.loc[sign] }),
      ...(back.length ? [fill(T.WHY_RETRO, { names: back.map((planet) => say.short(planet)).join(', ') })] : []),
      ...(slowed.length ? [] : [T.WHY_RETRO_NONE]),
    ],
  };
}
