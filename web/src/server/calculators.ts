/** Числа для текстів калькуляторів і файли даних /data/*.js, у яких браузер шукає знак на мить народження. */
import cities from '../data/cities.json' with { type: 'json' };
import { clock, momentOf } from '../lib/dates.ts';
import { type CalcKey, SIGNS, type Texts, texts } from '../lib/texts.ts';
import { words } from '../lib/words.ts';
import type { Point } from './ephemeris.ts';
import { FIRST_YEAR, type Ingress, LAST_YEAR, ingresses, phases, syzygies } from './events.ts';
import { MENU_YEAR } from './settings.ts';

export const POINT_OF: Record<CalcKey, Point> = {
  Sun: 'sun', Moon: 'moon', Mercury: 'mercury', Venus: 'venus', Mars: 'mars', Jupiter: 'jupiter', Saturn: 'saturn',
  Mean_North_Lunar_Node: 'mean_node', Chiron: 'chiron', Mean_Lilith: 'mean_lilith',
};
const DAY = 1440;                          // хвилин
const LOOP_GAP = 250 * DAY;                // повернення в той самий знак ретроградною петлею — ближче за це
const CYCLE_GAP = 1500 * DAY;              // те саме для кола зодіаку: петля Хірона триває до 10 місяців
/** Рухаються рівно, без петель: перебування в знаку — між двома сусідніми переходами. */
const STEADY: CalcKey[] = ['Moon', 'Mean_North_Lunar_Node', 'Mean_Lilith'];
const FAST: CalcKey[] = ['Sun', 'Moon', 'Mercury', 'Venus', 'Mars'];

const ahead = (sign: number, steps: number) => (sign + steps + 12) % 12;

/** Дні в одному знаку: найкоротший прямий прохід і найдовший разом із петлями. */
function stays(items: Ingress[]): [number, number] {
  let shortest = Infinity;
  let longest = 0;
  items.slice(1).forEach((next, i) => {
    const entry = items[i]!;
    if (entry.sign === ahead(entry.from, 1) && next.sign === ahead(entry.sign, 1)) {
      shortest = Math.min(shortest, next.minute - entry.minute);
    }
  });
  SIGNS.forEach((_, sign) => {
    const entries = items.filter((x) => x.sign === sign && x.from === ahead(sign, -1)).map((x) => x.minute);
    const exits = items.filter((x) => x.from === sign && x.sign === ahead(sign, 1)).map((x) => x.minute);
    const visits = entries.filter((m, i) => i === 0 || m - entries[i - 1]! >= LOOP_GAP);
    visits.forEach((start, i) => {
      const last = exits.filter((m) => m > start && m < (visits[i + 1] ?? Infinity)).at(-1);
      if (last) longest = Math.max(longest, last - start);
    });
  });
  return [shortest / DAY, longest / DAY];
}

/** Середній час повного кола зодіаку, роки. */
function cycleYears(body: CalcKey, items: Ingress[]): number {
  const step = body === 'Mean_North_Lunar_Node' ? 11 : 1;        // вузол іде зодіаком назад
  const gaps = SIGNS.flatMap((_, sign) => {
    const starts: number[] = [];
    for (const x of items) {
      if (x.sign === sign && x.sign === ahead(x.from, step) && (!starts.length || x.minute - starts.at(-1)! > CYCLE_GAP)) starts.push(x.minute);
    }
    return starts.slice(1).map((m, i) => m - starts[i]!);
  });
  return gaps.reduce((sum, gap) => sum + gap, 0) / gaps.length / DAY / 365.25;
}

/** Значення для {first}, {last}, {min}, {max}, {cycle} і {age} у текстах калькулятора. */
export function calculatorFacts(t: Texts, body: CalcKey): Record<string, string | number> {
  const w = words(t.lang);
  const { items } = ingresses(POINT_OF[body]);
  const gaps = items.slice(1).map((x, i) => (x.minute - items[i]!.minute) / DAY);
  const [min, max] = STEADY.includes(body) ? [Math.min(...gaps), Math.max(...gaps)] : stays(items);
  const span = body === 'Moon' ? (days: number) => String(Math.round(days)) : w.span;
  const facts = { first: FIRST_YEAR, last: LAST_YEAR, min: span(min), max: span(max) };
  if (FAST.includes(body)) return facts;
  const cycle = cycleYears(body, items);
  return { ...facts, cycle: w.years(cycle), age: `${Math.floor(cycle)}–${Math.ceil(cycle)}` };
}

/** Коли Сонце входить у знаки цього року й виходить із них: рядки таблиці. */
export function sunDates(t: Texts) {
  const year = MENU_YEAR;
  const start = momentOf(`${year}-01-01`, 0, t.zone) / 60_000;
  const end = momentOf(`${year + 1}-01-01`, 0, t.zone) / 60_000;
  const { items } = ingresses('sun');
  const first = items.findLastIndex((x) => x.minute < start);
  const last = items.findIndex((x) => x.minute >= end);
  const when = ({ minute }: Ingress) => {
    const at = clock(minute * 60_000, t.zone);
    return `${words(t.lang).day(at, year)}, ${at.time}`;
  };
  const rows = items.slice(first, last).map((x, i) => (
    { sign: SIGNS[x.sign]!, from: when(x), to: when(items[first + i + 1]!) }));
  return { year, rows };
}

const base36 = (numbers: number[]) => numbers.map((n) => n.toString(36)).join(',');
/** Перша мить і проміжки між сусідніми, хвилини. */
const timeline = (minutes: number[]) => ({ t0: minutes[0], d: base36(minutes.slice(1).map((m, i) => m - minutes[i]!)) });

const CALCS = Object.keys(texts('uk').seo.CALCS) as CalcKey[];
/** Файли /data/<назва>.js: назва → змінна у window.ZD і її вміст. */
export const DATA_FILES: Record<string, { name: string; data: () => object }> = {
  ...Object.fromEntries(CALCS.map((body) => [body.toLowerCase(), {
    name: body,
    data: () => {
      const { start, items } = ingresses(POINT_OF[body]);
      return { ...timeline(items.map((x) => x.minute)), s: items.map((x) => x.sign.toString(12)).join(''), s0: start };
    },
  }])),
  lunations: { name: 'Lunations', data: () => ({ ...timeline(phases().map((p) => p.minute)), k: phases().map((p) => p.phase).join('') }) },
  syzygies: {
    name: 'Syzygy',
    data: () => ({
      ...timeline(syzygies().map((s) => s.minute)),
      k: syzygies().map((s) => (s.full ? 1 : 0)).join(''),
      l: base36(syzygies().map((s) => s.longitude)),
      e: syzygies().map((s) => s.eclipse).join(''),
    }),
  },
  cities: { name: 'Cities', data: () => cities },
};
