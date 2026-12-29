/** Місячний календар: для кожного дня — вигляд Місяця, його знак і фази з точним часом. */
import { DAY_MS, type Zone, addDays, clock, momentOf } from '../lib/dates.ts';
import { SIGNS, type Sign } from '../lib/texts.ts';
import { ingresses, phases } from './events.ts';
import { IS_DECEMBER, MENU_YEAR } from './settings.ts';

export interface MoonDay {
  date: string;
  day: number;
  /** 0 — понеділок. */
  weekday: number;
  sign: Sign;
  changes: { sign: Sign; time: string }[];
  /** Головні фази цього дня: 0 — молодик, 2 і 6 — чверті, 4 — повня. */
  events: { phase: number; time: string; sign: Sign }[];
  /** Кут між Сонцем і Місяцем: 0 — молодик, 180 — повня. */
  angle: number;
}
export interface MoonMonth { year: number; month: number; days: MoonDay[] }

const minuteOf = (date: string, hour: number, zone: Zone) => momentOf(date, hour, zone) / 60_000;

function moonSign(minute: number): Sign {
  const { start, items } = ingresses('moon');
  return SIGNS[items.findLast((x) => x.minute <= minute)?.sign ?? start]!;
}
/** Кут між двома сусідніми фазами — рівномірно: для малюнка цього досить. */
function phaseAngle(minute: number): number {
  const list = phases();
  const i = list.findLastIndex((p) => p.minute <= minute);
  const [now, next] = [list[i]!, list[i + 1]!];
  return (now.phase * 45 + (45 * (minute - now.minute)) / (next.minute - now.minute)) % 360;
}

function moonDay(date: string, zone: Zone): MoonDay {
  const [from, to] = [minuteOf(date, 0, zone), minuteOf(addDays(date, 1), 0, zone)];
  const within = (x: { minute: number }) => x.minute >= from && x.minute < to;
  const time = (minute: number) => clock(minute * 60_000, zone).time;
  const main = phases().filter((p) => within(p) && p.phase % 2 === 0);
  return {
    date, day: Number(date.slice(8)), weekday: (Date.parse(date) / DAY_MS + 3) % 7, sign: moonSign(from),
    changes: ingresses('moon').items.filter(within).map((x) => ({ sign: SIGNS[x.sign]!, time: time(x.minute) })),
    events: main.map((p) => ({ phase: p.phase, time: time(p.minute), sign: moonSign(p.minute) })),
    angle: main.length ? main[0]!.phase * 45 : phaseAngle(minuteOf(date, 12, zone)),
  };
}

/** Дванадцять місяців року; у грудні сторінка наступного року починається з цього грудня. */
export function moonCalendar(year: number, zone: Zone): MoonMonth[] {
  const extra = IS_DECEMBER && year === MENU_YEAR ? [[year - 1, 12]] : [];
  const months = [...extra, ...Array.from({ length: 12 }, (_, i) => [year, i + 1])] as [number, number][];
  return months.map(([y, month]) => {
    const prefix = `${y}-${String(month).padStart(2, '0')}`;
    const days: MoonDay[] = [];
    for (let date = `${prefix}-01`; date.startsWith(prefix); date = addDays(date, 1)) days.push(moonDay(date, zone));
    return { year: y, month, days };
  });
}
