/**
 * Історія часових поясів: /usr/share/zoneinfo → src/data/timezones.json. Запуск у web/: node tools/timezones.ts
 *
 * Чому не Intl: Node зводить пояси, однакові після 1970 року, до одного, тож Стокгольм 1942 року чи Амстердам 1930-го
 * отримали б берлінський і брюссельський час. Системна база Debian й Ubuntu зберігає окрему історію кожного поясу.
 * Після оновлення бази (пакет tzdata) запустіть скрипт знову.
 */
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { join, relative } from 'node:path';

const ROOT = '/usr/share/zoneinfo';
const LAST_YEAR = 2100;                    // правила літнього часу розгортаємо до цього року

interface Zone { types: { offset: number; name: string }[]; at: number[]; to: number[] }

function parse(file: Buffer): Zone & { rule: string } {
  const counts = (at: number) => [20, 24, 28, 32, 36, 40].map((i) => file.readUInt32BE(at + i)) as [number, number, number, number, number, number];
  const [ut1, std1, leap1, times1, types1, chars1] = counts(0);
  const second = 44 + times1 * 5 + types1 * 6 + chars1 + leap1 * 8 + std1 + ut1;      // друга частина — 64-бітні моменти
  const [ut, std, leap, times, types, chars] = counts(second);
  let p = second + 44;
  const at = Array.from({ length: times }, (_, i) => Number(file.readBigInt64BE(p + i * 8)));
  p += times * 8;
  const to = [...file.subarray(p, p + times)];
  p += times;
  const names = file.subarray(p + types * 6, p + types * 6 + chars);
  const name = (i: number) => names.toString('latin1', i, names.indexOf(0, i));
  const list = Array.from({ length: types }, (_, i) => ({ offset: file.readInt32BE(p + i * 6), name: name(file[p + i * 6 + 5]!) }));
  return { types: list, at, to, rule: file.toString('latin1', p + types * 6 + chars + leap * 12 + std + ut).trim() };
}

/** Правило POSIX на майбутнє («EET-2EEST,M3.5.0/3,M10.5.0/4») → моменти переведення годинника до LAST_YEAR. */
function extend(zone: Zone, rule: string) {
  const [names, ...changes] = rule.split(',');
  if (changes.length !== 2) return;
  const time = '[+-]?\\d+(?::\\d+){0,2}';
  const m = new RegExp(`^(<[^>]+>|[A-Z]+)(${time})(<[^>]+>|[A-Z]+)(${time})?$`, 'i').exec(names!)!;
  const seconds = (text: string) => {
    const [h, min = 0, s = 0] = text.replace(/^[+-]/, '').split(':').map(Number) as [number, number?, number?];
    return (text.startsWith('-') ? -1 : 1) * (h * 3600 + min * 60 + s);
  };
  const standard = -seconds(m[2]!);
  const summer = m[4] ? -seconds(m[4]) : standard + 3600;
  const type = (offset: number, name: string) => {
    const found = zone.types.findIndex((t) => t.offset === offset && t.name === name.replace(/[<>]/g, ''));
    return found < 0 ? zone.types.push({ offset, name: name.replace(/[<>]/g, '') }) - 1 : found;
  };
  const on = (year: number, change: string, offset: number) => {
    const [day, hour = '2'] = change.split('/') as [string, string?];
    const [month, week, weekday] = day.slice(1).split('.').map(Number) as [number, number, number];
    if (!day.startsWith('M')) throw new Error(`Невідоме правило ${rule}`);
    const first = new Date(Date.UTC(year, month - 1, 1));
    let date = 1 + ((weekday - first.getUTCDay() + 7) % 7) + (week - 1) * 7;
    if (date > new Date(Date.UTC(year, month, 0)).getUTCDate()) date -= 7;
    return Date.UTC(year, month - 1, date) / 1000 + seconds(hour) - offset;
  };
  const last = zone.at.at(-1) ?? 0;
  const [toSummer, toStandard] = [type(summer, m[3]!), type(standard, m[1]!)];
  for (let year = new Date(last * 1000).getUTCFullYear(); year <= LAST_YEAR; year++) {
    const pair = [[on(year, changes[0]!, standard), toSummer], [on(year, changes[1]!, summer), toStandard]] as const;
    for (const [moment, to] of [...pair].sort((a, b) => a[0] - b[0])) if (moment > last) { zone.at.push(moment); zone.to.push(to); }
  }
}

const files = readdirSync(ROOT, { recursive: true, withFileTypes: true })
  .filter((f) => f.isFile() || f.isSymbolicLink())
  .map((f) => relative(ROOT, join(f.parentPath, f.name)))
  .filter((name) => !/^(posix|right)\//.test(name) && !['posixrules', 'localtime'].includes(name)).sort();

const zones: Record<string, string> = {};
for (const name of files) {
  const file = readFileSync(join(ROOT, name));
  if (file.toString('latin1', 0, 4) !== 'TZif') continue;
  const zone = parse(file);
  extend(zone, zone.rule);
  let previous = 0;
  const at = zone.at.map((t) => { const step = t - previous; previous = t; return step.toString(36); });
  zones[name] = [zone.types.map((t) => `${t.name} ${t.offset}`).join(','), at.join(','), zone.to.map((i) => i.toString(36)).join('')].join(';');
}
const amsterdam = parse(readFileSync(join(ROOT, 'Europe/Amsterdam')));
if (!amsterdam.types.some((t) => t.offset === 1172)) throw new Error('У цій базі немає окремої історії поясів до 1970 року');

const version = /# version (\S+)/.exec(readFileSync(join(ROOT, 'tzdata.zi'), 'latin1'))![1];
const first = new Map<string, string>();
const links: Record<string, string> = {};
for (const [name, data] of Object.entries(zones)) {
  if (!first.has(data)) { first.set(data, name); continue; }
  links[name] = first.get(data)!;
  delete zones[name];
}
writeFileSync(new URL('../src/data/timezones.json', import.meta.url), `${JSON.stringify({ version, zones, links }, null, 1)}\n`);
console.log(`База ${version}: ${Object.keys(zones).length} різних поясів, ще ${Object.keys(links).length} назв`);
