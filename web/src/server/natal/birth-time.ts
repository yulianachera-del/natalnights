/** Який час діяв у місті в мить народження: історія поясів, зміни кордонів, сонячний час до поясного. */
import history from '../../data/time-history.json' with { type: 'json' };
import type { Lang } from '../../lib/texts.ts';
import { type CustomPlace, type Place, allPlaces } from './places.ts';
import { isZone, localTime } from './timezones.ts';

interface Rule {
  country: string; from: string; to: string; zone: string; note: Record<Lang, string>;
  regions: string[]; cities: string[]; except: string[]; approximate: boolean;
}
const RULES = history.rules as Rule[];

/** Пояс, який людина вказала сама, і вибір другого разу для часу, що був двічі. Зсув — у хвилинах. */
export interface TimeChoice { zone?: string; offset?: number; second?: boolean }

export interface BirthTime {
  status: 'ok' | 'gap' | 'fold';
  /** Зсув від UTC у секундах; немає, якщо часу не було або не вибрано, який із двох. */
  offset?: number;
  /** Зсуви першого й другого разу, коли час був двічі. */
  offsets?: [number, number];
  source: 'auto' | 'history' | 'solar' | 'manual';
  /** Пояс, за історією якого пораховано, і сучасний пояс міста. */
  zone: string;
  cityZone: string;
  /** Чому не сучасний пояс міста: для source = history. */
  note?: Record<Lang, string>;
  approximate: boolean;
}

/** (країна, місто) → область; з однойменних міст — найбільше. */
let regionOf: Map<string, string> | undefined;
function inRegions(place: Place, regions: readonly string[]): boolean {
  regionOf ??= new Map([...allPlaces()].sort((a, b) => a.population - b.population).map((p) => [`${p.country} ${p.name}`, p.region]));
  return Boolean(place.region) && regions.some((name) => regionOf!.get(`${place.country} ${name}`) === place.region);
}
/** Назва, за якою шукаємо правила: для села — найближче місто. */
const ruleName = (place: Place) => (place as CustomPlace).ruleName ?? place.name;

/** Місцевий час записуємо так, ніби це UTC: «1990-05-17T14:30» → секунди. */
export const localSeconds = (date: string, time: string) => Date.parse(`${date}T${time}Z`) / 1000;

export function birthTime(place: Place, date: string, time: string, choice: TimeChoice = {}): BirthTime {
  const cityZone = place.zone;
  if (choice.offset !== undefined) {
    return { status: 'ok', offset: choice.offset * 60, source: 'manual', zone: cityZone, cityZone, approximate: false };
  }
  const name = ruleName(place);
  const rule = choice.zone ? undefined : RULES.find((r) => r.country === place.country && r.from <= date && date < r.to
    && !r.except.includes(name) && (r.cities.includes(name) || inRegions(place, r.regions)));
  const zone = choice.zone ?? rule?.zone ?? cityZone;
  const local = localTime(zone, localSeconds(date, time));
  const common = { zone, cityZone, approximate: rule?.approximate ?? false };
  // до поясного часу кожне місто жило за власним сонцем, хоч база й приписує всім час одного міста
  if (!choice.zone && (local.name === 'LMT' || (history.cityMeanTime as Record<string, string>)[zone] === local.name)) {
    return { ...common, status: 'ok', offset: Math.round(place.lng * 240), source: 'solar' };
  }
  const { status, offsets } = local;
  return {
    ...common, status, source: choice.zone ? 'manual' : rule ? 'history' : 'auto', ...(rule && { note: rule.note }),
    ...(status === 'fold' && { offsets }),
    ...(status === 'ok' && { offset: offsets[0] }),
    ...(status === 'fold' && choice.second !== undefined && { offset: offsets[choice.second ? 1 : 0] }),
  };
}

export const MAX_MANUAL_OFFSET = 14 * 60 + 59;          // хвилини: стільки дозволяє форма
/** Пояс зі збереженого запису; пошкоджене або невідоме значення не враховуємо. */
export function cleanTimeChoice(saved: unknown): TimeChoice {
  const { zone, offset, second } = (saved && typeof saved === 'object' ? saved : {}) as Record<string, unknown>;
  if (Number.isInteger(offset) && Math.abs(offset as number) <= MAX_MANUAL_OFFSET) return { offset: offset as number };
  return { ...(typeof zone === 'string' && isZone(zone) && { zone }), ...(second === true && { second }) };
}

/** Дата переходу на григоріанський календар, якщо в документах міста дата ще могла бути за старим стилем. */
export function oldStyleUntil(place: Place, date: string): string | undefined {
  const until = (history.oldStyleUntil as Record<string, string>)[place.country];
  const gregorian = (history.gregorianRegions as Record<string, string[]>)[place.country] ?? [];
  if (!until || date >= until || gregorian.includes(ruleName(place)) || inRegions(place, gregorian)) return undefined;
  return until;
}

/** «UTC+2:02:04». */
export function offsetText(offset: number): string {
  const total = Math.abs(offset);
  const two = (n: number) => String(n).padStart(2, '0');
  const seconds = total % 60;
  return `UTC${offset < 0 ? '−' : '+'}${Math.floor(total / 3600)}:${two(Math.floor(total / 60) % 60)}${seconds ? `:${two(seconds)}` : ''}`;
}
