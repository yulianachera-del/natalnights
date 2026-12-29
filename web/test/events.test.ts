import assert from 'node:assert/strict';
import { test } from 'node:test';
import { position } from '../src/server/ephemeris.ts';
import {
  FIRST_YEAR, LAST_YEAR, eclipses, ingresses, nextQuarters, phases, retroCycles, retroStats, slowSpans, syzygies,
} from '../src/server/events.ts';

const at = (iso: string) => Date.parse(`${iso}Z`);
const MINUTE = 60_000;

test('Переходи між знаками: по одному на межу, і щохвилини до й після — різні знаки', () => {
  for (const point of ['sun', 'moon', 'mercury', 'mean_node'] as const) {
    const { items } = ingresses(point);
    const step = Math.ceil(items.length / 200);
    for (let i = 0; i < items.length; i += step) {
      const { minute, sign, from } = items[i]!;
      const signAt = (m: number) => Math.floor(position(point, m * MINUTE).longitude / 30);
      assert.equal(signAt(minute + 1), sign, `${point} ${new Date(minute * MINUTE).toISOString()}: після`);
      assert.equal(signAt(minute - 1), from, `${point} ${new Date(minute * MINUTE).toISOString()}: до`);
    }
    items.slice(1).forEach((x, i) => assert.equal(x.from, items[i]!.sign, `${point}: пропущено перехід`));
  }
  assert.equal(ingresses('sun').items.length, (LAST_YEAR - FIRST_YEAR + 1) * 12);
});

test('Фази йдуть по черзі, а молодики й повні чергуються', () => {
  const list = phases();
  list.slice(1).forEach((p, i) => assert.equal(p.phase, (list[i]!.phase + 1) % 8));
  const moons = syzygies();
  moons.slice(1).forEach((m, i) => assert.notEqual(m.full, moons[i]!.full));
});

test('Найближчі фази від будь-якої миті — ті самі, що в таблиці', () => {
  const main = phases().filter((p) => p.phase % 2 === 0);
  for (let i = 0; i < 150; i++) {
    const from = at('2016-01-01T00:00:00') + i * 53.7 * 864e5;
    const next = main.filter((p) => p.utc > from).slice(0, 4);
    nextQuarters(from, 4).forEach((p, n) => {
      assert.equal(p.phase, next[n]!.phase);
      assert.ok(Math.abs(p.utc - next[n]!.utc) < 1000);
    });
  }
});

test('Повне сонячне затемнення 2 серпня 2027 року на місці', () => {
  const found = eclipses().find((e) => Math.abs(e.utc - at('2027-08-02T10:07:00')) < 5 * MINUTE);
  assert.equal(found?.kind, 'solar');
  assert.equal(found?.type, 'total');
});

test('Ретроградний період: тінь, назад, уперед, кінець тіні — на тих самих градусах', () => {
  const cycles = retroCycles(at('2026-01-01T00:00:00'), at('2028-01-01T00:00:00'));
  assert.ok(cycles.filter((c) => c.planet === 'mercury').length >= 6);
  for (const { pre, back, forward, post } of cycles) {
    assert.ok(pre.utc < back.utc && back.utc < forward.utc && forward.utc < post.utc);
    assert.ok(Math.abs(pre.longitude - forward.longitude) < 0.01 && Math.abs(post.longitude - back.longitude) < 0.01);
  }
});

test('Повільні планети: Плутон у Водолії до 2043–2044 років, ретроградність Меркурія — близько 116 днів', () => {
  const aquarius = slowSpans('pluto').find((s) => s.sign === 10 && s.to > '2030');
  assert.equal(aquarius?.from.slice(0, 4), '2023');
  assert.match(aquarius!.to, /^204[34]/);
  assert.ok(Math.abs(retroStats('mercury').every - 116) <= 1);
});
