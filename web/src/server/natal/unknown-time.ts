/** Карта без точного часу народження: що однакове протягом усього проміжку, а що змінюється. */
import type { Sign } from '../../lib/texts.ts';
import { type Aspect, majorAspects, minorAspects } from './aspects.ts';
import { localSeconds } from './birth-time.ts';
import { type Chart, type Planet, TEN, buildChart, isAngle } from './chart.ts';

/** Увесь день, частина до чи після певної години або проміжок «зранку», «від… до…». */
export type Span = { kind: 'day' } | { kind: 'before' | 'after'; time: string } | { kind: 'range'; start: string; end: string };
export interface UnknownTime {
  date: string;
  span: Span;
  start: string;
  end: string;
  middle: string;
  /** Карти на початок, середину й кінець проміжку. */
  charts: [Chart, Chart, Chart];
  /** Планети, що за цей час перейшли в інший знак, і коли саме. */
  changes: { planet: Planet; time: string; before: Sign; after: Sign }[];
  phase: { time: string; before: number; after: number } | null;
  /** Аспекти, які є в карті, коли б людина не народилася, і межі їхнього орба. */
  majors: Aspect[];
  minors: Aspect[];
  orbs: Map<Aspect, [min: number, max: number]>;
}

const minutes = (time: string) => Number(time.slice(0, 2)) * 60 + Number(time.slice(3));
const clock = (total: number) => `${String(Math.floor(total / 60)).padStart(2, '0')}:${String(total % 60).padStart(2, '0')}`;
export const phaseIndex = ({ points: { sun, moon } }: Chart) => Math.floor(((moon.longitude - sun.longitude + 360) % 360) / 45);

/** Початок і кінець проміжку; «до 14:00» — це до 13:59 включно. */
export function spanLimits(span: Span): [start: string, end: string] {
  if (span.kind === 'range') return [span.start, span.end];
  return [span.kind === 'after' ? span.time : '00:00', span.kind === 'before' ? clock((minutes(span.time) + 1439) % 1440) : '23:59'];
}

/** offset — зсув місцевого часу від UTC у секундах, один на весь день. */
export function unknownTime(date: string, span: Span, offset: number, { lat, lng }: { lat: number; lng: number }): UnknownTime {
  const chartAt = (minute: number) => buildChart((localSeconds(date, clock(minute)) - offset) * 1000, lat, lng);
  const [start, end] = spanLimits(span);
  const [from, to] = [minutes(start), minutes(end)];
  const middle = start === '00:00' && end === '23:59' ? 720 : Math.floor((from + to) / 2);
  const charts: [Chart, Chart, Chart] = [chartAt(from), chartAt(middle), chartAt(to)];

  /** Перша хвилина, коли значення вже не таке, як на початку. */
  function moment(of: (chart: Chart) => unknown): string {
    let [before, after] = [from, to];
    while (after - before > 1) {
      const between = Math.floor((before + after) / 2);
      if (of(chartAt(between)) === of(charts[0])) before = between;
      else after = between;
    }
    return clock(after);
  }
  const changes = TEN.flatMap((planet) => {
    const sign = (chart: Chart) => chart.points[planet].sign;
    const [before, after] = [sign(charts[0]), sign(charts[2])];
    return before === after ? [] : [{ planet, before, after, time: moment(sign) }];
  });
  const phases = [phaseIndex(charts[0]), phaseIndex(charts[2])] as const;

  const orbs: UnknownTime['orbs'] = new Map();
  /** Аспекти середини, які є також на початку й наприкінці. */
  function stable(of: (chart: Chart) => Aspect[]): Aspect[] {
    const [first, main, last] = charts.map(of) as [Aspect[], Aspect[], Aspect[]];
    return main.filter((x) => {
      if (isAngle(x.a) || isAngle(x.b)) return false;
      const same = [first, last].flatMap((list) => list.find((y) => y.a === x.a && y.b === x.b && y.aspect === x.aspect) ?? []);
      if (same.length < 2) return false;
      const all = [x, ...same].map(({ orb }) => orb);
      orbs.set(x, [Math.min(...all), Math.max(...all)]);
      return true;
    });
  }
  return {
    date, span, start, end, middle: clock(middle), charts, changes, majors: stable(majorAspects), minors: stable(minorAspects), orbs,
    phase: phases[0] === phases[1] ? null : { before: phases[0], after: phases[1], time: moment(phaseIndex) },
  };
}
