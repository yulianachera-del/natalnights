import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { kyivNoon } from '../src/lib/dates.ts';
import { lightLongitude, lightRetrograde } from '../src/lib/ephemeris-light.ts';
import { PLANETS, angleDiff } from '../src/lib/zodiac.ts';
import { position, skyOn, type Point } from '../src/server/ephemeris.ts';

/** Положення з нинішньої програми (Kerykeion) опівдні за Києвом; збирає make_reference.py. */
const reference = JSON.parse(readFileSync(new URL('./kerykeion-noon-kyiv.json', import.meta.url), 'utf8')) as {
  points: string[]; rows: { date: string; utc: string; lon: number[]; retro: boolean[] }[];
};
const POINT: Record<string, Point> = { mean_north_lunar_node: 'mean_node' };
const signOf = (longitude: number) => Math.floor(longitude / 30);

test('Swiss Ephemeris дає ті самі знаки й положення, що й нинішня програма', () => {
  const worst: Record<string, number> = {};
  for (const row of reference.rows) {
    reference.points.forEach((name, i) => {
      const point = POINT[name] ?? (name as Point);
      const { longitude, speed } = position(point, Date.parse(row.utc));
      worst[point] = Math.max(worst[point] ?? 0, Math.abs(angleDiff(longitude, row.lon[i]!)) * 3600);
      assert.equal(signOf(longitude), signOf(row.lon[i]!), `${row.date} ${point}: інший знак`);
      assert.equal(speed < 0, row.retro[i], `${row.date} ${point}: інша ретроградність`);
    });
  }
  console.log('найбільша різниця, кутові секунди:', JSON.stringify(worst, (_, v) => (typeof v === 'number' ? +v.toFixed(2) : v)));
  for (const [point, seconds] of Object.entries(worst)) {
    // Хірон у нинішній бібліотеці сам відхиляється від Swiss Ephemeris до 10 кутових хвилин
    assert.ok(seconds < (point === 'chiron' ? 720 : 3), `${point}: ${seconds.toFixed(1)}″`);
  }
});

test('Полудень за Києвом збігається з нинішньою програмою', () => {
  const rows = reference.rows.filter((r) => r.date >= '1925');
  assert.ok(rows.length > 150);
  for (const row of rows) assert.equal(kyivNoon(row.date), Date.parse(row.utc), row.date);
});

test('Наближений розрахунок тримається в межах 0,1° від точного', () => {
  const worst: Record<string, number> = {};
  let wrongDirection = 0;
  for (const { date } of reference.rows) {
    const utc = kyivNoon(date);
    for (const p of skyOn(date).points) {
      worst[p.id] = Math.max(worst[p.id] ?? 0, Math.abs(angleDiff(lightLongitude(p.id, utc), p.longitude)));
      if (lightRetrograde(p.id, utc) !== p.retrograde) wrongDirection++;
    }
  }
  console.log('найбільша похибка, градуси:', JSON.stringify(worst, (_, v) => (typeof v === 'number' ? +v.toFixed(3) : v)),
    `інший напрям руху: ${wrongDirection} з ${reference.rows.length * PLANETS.length}`);
  for (const id of PLANETS) assert.ok(worst[id]! < 0.1, `${id}: ${worst[id]!.toFixed(3)}°`);
});
