/** Дні й години на сторінках: українські — за Києвом, англійські — за UTC. */
export const DAY_MS = 864e5;
export const FIRST_DATE = '1900-01-01';
export const LAST_DATE = '2099-12-31';

const MONTHS_OF = [
  'січня', 'лютого', 'березня', 'квітня', 'травня', 'червня',
  'липня', 'серпня', 'вересня', 'жовтня', 'листопада', 'грудня',
];
export const MONTHS = [
  'січень', 'лютий', 'березень', 'квітень', 'травень', 'червень',
  'липень', 'серпень', 'вересень', 'жовтень', 'листопад', 'грудень',
];
const WEEKDAYS = ['неділя', 'понеділок', 'вівторок', 'середа', 'четвер', 'п’ятниця', 'субота'];

// «Europe/Kiev» — стара назва тієї самої зони: її знають і старіші браузери.
const KYIV = new Intl.DateTimeFormat('en-GB', {
  timeZone: 'Europe/Kiev', hourCycle: 'h23',
  year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric',
});

export type Zone = 'Europe/Kiev' | 'UTC';

/** Мить UTC → те, що показує годинник у зоні, записане так, ніби це UTC. */
function wallClock(utc: number, zone: Zone = 'Europe/Kiev'): number {
  if (zone === 'UTC') return utc;
  const p: Record<string, number> = {};
  for (const { type, value } of KYIV.formatToParts(utc)) p[type] = Number(value);
  return Date.UTC(p.year!, p.month! - 1, p.day!, p.hour!, p.minute!, p.second!);
}

const midnightUtc = (date: string) => Date.parse(`${date}T00:00:00Z`);
export const isoDate = (utc: number) => new Date(utc).toISOString().slice(0, 10);

/** Справжня дата календаря: «2026-02-30» не проходить. */
export function isDate(date: string): boolean {
  const utc = /^\d{4}-\d\d-\d\d$/.test(date) ? midnightUtc(date) : NaN;
  return !Number.isNaN(utc) && isoDate(utc) === date;
}
export const isSiteDate = (date: string) => isDate(date) && date >= FIRST_DATE && date <= LAST_DATE;

/** Мить UTC, коли в зоні настала ця година дня. */
export function momentOf(date: string, hour: number, zone: Zone): number {
  const wall = midnightUtc(date) + hour * 36e5;
  const guess = wall - (wallClock(wall, zone) - wall);
  return guess + (wall - wallClock(guess, zone));
}
export const kyivNoon = (date: string) => momentOf(date, 12, 'Europe/Kiev');
export const kyivDate = (utc: number) => isoDate(wallClock(utc));

export interface Clock { date: string; time: string; year: number; month: number; day: number }
/** Дата й час на годиннику зони: секунди відкинуто, month — від 1. */
export function clock(utc: number, zone: Zone): Clock {
  const iso = new Date(wallClock(utc, zone)).toISOString();
  const [year, month, day] = iso.slice(0, 10).split('-').map(Number) as [number, number, number];
  return { date: iso.slice(0, 10), time: iso.slice(11, 16), year, month, day };
}

export const addDays = (date: string, days: number) => isoDate(midnightUtc(date) + days * DAY_MS);
export const clampDate = (date: string) => (date < FIRST_DATE ? FIRST_DATE : date > LAST_DATE ? LAST_DATE : date);

export function dateParts(date: string) {
  const d = new Date(midnightUtc(date));
  return {
    day: d.getUTCDate(), month: MONTHS_OF[d.getUTCMonth()]!, year: d.getUTCFullYear(),
    weekday: WEEKDAYS[d.getUTCDay()]!,
  };
}
/** «29 грудня 2026»; число й місяць не розриваються між рядками. */
export function dateText(date: string): string {
  const { day, month, year } = dateParts(date);
  return `${day}\u00a0${month} ${year}`;
}
