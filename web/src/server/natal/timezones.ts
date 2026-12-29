/** Часові пояси з повною історією (src/data/timezones.json, збирає tools/timezones.ts). Усі моменти й зсуви — у секундах. */
import data from '../../data/timezones.json' with { type: 'json' };

interface Period { offset: number; name: string }
interface Zone { first: Period; at: number[]; periods: Period[] }

const packed = data.zones as Record<string, string>;
const links = data.links as Record<string, string>;
const cache = new Map<string, Zone>();

/** Назви всіх поясів за абеткою. */
export const ZONES: string[] = [...Object.keys(packed), ...Object.keys(links)].sort();
export const isZone = (name: string) => name in packed || name in links;

function zone(name: string): Zone {
  const source = links[name] ?? name;
  let found = cache.get(source);
  if (!found) {
    if (!(source in packed)) throw new Error(`Невідомий часовий пояс: ${name}`);
    const [types, steps, to] = packed[source]!.split(';') as [string, string, string];
    const list = types.split(',').map((t) => ({ name: t.split(' ')[0]!, offset: Number(t.split(' ')[1]) }));
    let moment = 0;
    found = {
      first: list[0]!, at: steps ? steps.split(',').map((x) => (moment += parseInt(x, 36))) : [],
      periods: [...to].map((x) => list[parseInt(x, 36)]!),
    };
    cache.set(source, found);
  }
  return found;
}

/** Скільки елементів упорядкованого списку, що не перевищують value. */
function countUpTo(size: number, item: (i: number) => number, value: number): number {
  let [lo, hi] = [0, size];
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (item(mid) <= value) lo = mid + 1; else hi = mid;
  }
  return lo;
}
const periodAt = (z: Zone, i: number) => z.periods[i - 1] ?? z.first;

/** Зсув від UTC у мить UTC. */
export function offsetAt(name: string, utc: number): number {
  const z = zone(name);
  return periodAt(z, countUpTo(z.at.length, (i) => z.at[i]!, utc)).offset;
}

/** Місцеві день і час миті utc (мілісекунди): «2027-03-05T14:05:00.000Z» — годинник цього поясу. */
export const localIso = (name: string, utc: number) => new Date(utc + offsetAt(name, utc / 1000) * 1000).toISOString();
export const localDay = (name: string, utc: number) => localIso(name, utc).slice(0, 10);

export interface LocalTime {
  /** gap — такого часу не було (годинник перевели вперед), fold — він був двічі. */
  status: 'ok' | 'gap' | 'fold';
  /** Зсуви для першого й другого разу; для звичайного часу однакові. */
  offsets: [number, number];
  /** Скорочення поясу в базі: EET, LMT… */
  name: string;
}
/** Який зсув діяв, коли годинник показував цей місцевий час (секунди, ніби UTC). */
export function localTime(name: string, local: number): LocalTime {
  const z = zone(name);
  const pick = (edge: typeof Math.max) => periodAt(z, countUpTo(z.at.length,
    (i) => z.at[i]! + edge(periodAt(z, i).offset, z.periods[i]!.offset), local));
  const [first, second] = [pick(Math.max), pick(Math.min)];
  const same = first.offset === second.offset;
  const real = same || offsetAt(name, local - first.offset) === first.offset;
  return { status: same ? 'ok' : real ? 'fold' : 'gap', offsets: [first.offset, second.offset], name: first.name };
}
