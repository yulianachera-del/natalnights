import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { angleDiff } from '../src/lib/zodiac.ts';
import type { HouseSystem } from '../src/server/ephemeris.ts';
import { type Aspect, majorAspects, minorAspects } from '../src/server/natal/aspects.ts';
import { birthTime, cleanTimeChoice, offsetText, oldStyleUntil } from '../src/server/natal/birth-time.ts';
import { type ChartKey, buildChart } from '../src/server/natal/chart.ts';
import { parseCoordinates } from '../src/server/natal/coordinates.ts';
import { allPlaces, placeAt, searchPlaces } from '../src/server/natal/places.ts';
import { ZONES, localTime } from '../src/server/natal/timezones.ts';

type Time = [city: number, date: string, time: string, status: string, offset: number | null, zone: string, source: string,
  approximate: boolean, folds: [number, number] | null, note: string, oldStyle: boolean];
type Pair = [a: string, aspect: string, b: string, orb: number];
/** Нинішня програма; збирає make_natal_reference.py. */
const reference = JSON.parse(readFileSync(new URL('./natal-reference.json', import.meta.url), 'utf8')) as {
  zones: string[]; folds: [string, string, string, number, number][]; times: Time[]; search: [string, number[]][];
  coords: ([string, number, number] | [string, string])[];
  custom: [number, number, string, number, string, string | null, string, string, number | null, string][];
  charts: { utc: string; lat: number; lng: number; hs: HouseSystem; cusps: number[]; major: Pair[]; minor: Pair[];
    points: Record<string, [longitude: number, sign: string, house: number, retrograde: boolean, speed: number]> }[];
};
const SOURCE: Record<string, string> = { auto: 'auto', history: 'history', lmt: 'solar' };
const cities = allPlaces();
const keyOf = (name: string) => name.toLowerCase().replace('mean_north_lunar_node', 'mean_node') as ChartKey;

test('Часові пояси: ті самі назви й ті самі зсуви біля кожного переведення годинника', () => {
  assert.deepEqual(ZONES, reference.zones);
  for (const [zone, local, status, first, second] of reference.folds) {
    const found = localTime(zone, Date.parse(`${local}Z`) / 1000);
    assert.deepEqual([found.status, ...found.offsets], [status, first, second], `${zone} ${local}`);
  }
});

test('Час народження: історичні пояси, сонячний час і старий стиль — як у нинішній програмі', () => {
  for (const [city, date, time, status, offset, zone, source, approximate, folds, note, oldStyle] of reference.times) {
    const found = birthTime(cities[city]!, date, time);
    const what = `${cities[city]!.name} ${date} ${time}`;
    assert.deepEqual([found.status, found.zone, found.source], [status, zone, SOURCE[source]], what);
    assert.ok(Math.abs((found.offset ?? 0) - (offset ?? 0)) <= 1, what);          // сонячний час: округлення до секунди
    assert.deepEqual(found.offsets ?? null, folds, what);
    if (source !== 'lmt') assert.equal(found.approximate, approximate, what);
    if (source === 'history') assert.ok(note.includes(found.note!.uk), what);
    assert.equal(oldStyleUntil(cities[city]!, date) !== undefined, oldStyle, what);
  }
});

test('Стокгольм 1942 і Амстердам 1930 мають власний час, а не берлінський', () => {
  const offset = (city: string, date: string) => offsetText(birthTime(searchPlaces(city)[0]!, date, '12:00').offset!);
  assert.equal(offset('Stockholm', '1942-07-01'), 'UTC+1:00');
  assert.equal(offset('Amsterdam', '1930-07-01'), 'UTC+1:19:32');
});

test('Вибраний вручну пояс вимикає автоматику, а пошкоджений запис не враховується', () => {
  const kyiv = searchPlaces('Київ')[0]!;
  assert.equal(birthTime(kyiv, '1990-05-17', '12:00', { offset: 90 }).offset, 5400);
  assert.equal(birthTime(kyiv, '1990-05-17', '12:00', { zone: 'Europe/London' }).offset, 3600);
  const [first, second] = [false, true].map((x) => birthTime(kyiv, '1996-10-27', '03:30', { second: x }).offset);
  assert.deepEqual([first, second], [10800, 7200]);
  assert.deepEqual(cleanTimeChoice({ zone: 'Нема/Такого', offset: 1.5, second: 'так' }), {});
  assert.deepEqual(cleanTimeChoice({ zone: 'Europe/Paris', second: true }), { zone: 'Europe/Paris', second: true });
});

test('Пошук міст, місця за координатами й розбір координат', () => {
  for (const [query, found] of reference.search) {
    assert.deepEqual(searchPlaces(query).map((p) => cities.indexOf(p)), found, query);
  }
  for (const [lat, lng, near, km, country, rule, zone, date, offset, source] of reference.custom) {
    const place = placeAt(lat, lng);
    assert.deepEqual([place.near.name, place.country, place.ruleName ?? null, place.zone], [near, country, rule, zone], `${lat}, ${lng}`);
    assert.ok(Math.abs(place.near.km - km) < 1e-6);
    const time = birthTime(place, date, '12:00');
    assert.deepEqual([time.offset ?? null, time.source], [offset, SOURCE[source]], `${lat}, ${lng}, ${date}`);
  }
  for (const [text, lat, lng] of reference.coords) {
    const found = parseCoordinates(text);
    if (typeof lat === 'string') { assert.ok('error' in found, text); continue; }
    assert.ok('lat' in found && Math.abs(found.lat - lat) < 1e-9 && Math.abs(found.lng - lng!) < 1e-9, text);
  }
});

test('Карти: положення, доми й аспекти — як у нинішній програмі', () => {
  // Хірона нинішня бібліотека рахує з відхиленням, тож біля стоянки й на межі орбіса він може різнитися
  const pairs = (list: string[]) => list.filter((x) => !x.includes('chiron')).sort();
  const mine = (list: Aspect[]) => pairs(list.map(({ a, aspect, b }) => `${a} ${aspect} ${b}`));
  const theirs = (list: Pair[]) => pairs(list.map(([a, aspect, b]) => `${keyOf(a)} ${aspect} ${keyOf(b)}`));
  for (const { utc, lat, lng, hs, points, cusps, major, minor } of reference.charts) {
    const chart = buildChart(Date.parse(`${utc}Z`), lat, lng, hs);
    for (const [name, [longitude, sign, house, retrograde]] of Object.entries(points)) {
      const p = chart.points[keyOf(name)];
      assert.deepEqual([p.sign, p.house], [sign, house], `${utc} ${name}`);
      if (p.key !== 'chiron') assert.equal(p.retrograde, retrograde, `${utc} ${name}`);
      assert.ok(Math.abs(angleDiff(p.longitude, longitude)) * 3600 < (p.key === 'chiron' ? 720 : 3), `${utc} ${name}`);
    }
    cusps.forEach((x, i) => assert.ok(Math.abs(angleDiff(x, chart.cusps[i]!.longitude)) < 1e-4, `${utc} дім ${i + 1}`));
    assert.deepEqual(mine(majorAspects(chart)), theirs(major), utc);
    assert.deepEqual(mine(minorAspects(chart)), theirs(minor), utc);
  }
});
