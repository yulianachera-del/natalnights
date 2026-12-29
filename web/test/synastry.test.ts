import assert from 'node:assert/strict';
import { test } from 'node:test';
import { genitive } from '../src/lib/names.ts';
import { angleDiff } from '../src/lib/zodiac.ts';
import { buildChart } from '../src/server/natal/chart.ts';
import { unknownTime } from '../src/server/natal/unknown-time.ts';
import { compositeOf } from '../src/server/synastry/composite.ts';
import { synastryReport } from '../src/server/synastry/report.ts';
import { scoreOf } from '../src/server/synastry/synastry.ts';

const kyiv = { lat: 50.45, lng: 30.52 };
const first = buildChart(Date.UTC(1990, 2, 5, 9, 30), kyiv.lat, kyiv.lng);
const second = buildChart(Date.UTC(1988, 10, 21, 17, 5), 49.84, 24.03);
const day = unknownTime('1988-11-21', { kind: 'day' }, 10800, kyiv);
const olena = { label: 'Олена', name: 'Олена', genitive: genitive('Олена') };

test('ім\'я у формі «кого?»: правила, винятки й імена, які не відмінюємо', () => {
  const forms = { Олена: 'Олени', Ольга: 'Ольги', Марія: 'Марії', Таня: 'Тані', Петро: 'Петра', Андрій: 'Андрія', Василь: 'Василя', Олег: 'Олега', Ігор: 'Ігоря', Наташа: 'Наташі' };
  for (const [name, form] of Object.entries(forms)) assert.equal(genitive(name), form);
  for (const name of ['', 'Я', 'Eva', 'Іван Петрович', 'Гете']) assert.equal(genitive(name), '');
});

test('розбір сумісності повний обома мовами: без порожніх місць, підстановок і однакових ключів', () => {
  for (const [mine, theirs] of [[first, second], [first, day], [day, first], [day, day]] as const) {
    const [uk, en] = (['uk', 'en'] as const).map((lang) => synastryReport(mine, theirs, olena, lang));
    for (const report of [uk!, en!]) {
      const text = JSON.stringify({ ...report, composite: null });
      assert.doesNotMatch(text, /[{]\w+[}]|undefined|NaN|\[object/);
      const keys = report.sections.flatMap(({ items }) => items.map(({ key }) => key));
      assert.equal(new Set(keys).size, keys.length);
      for (const { items, empty } of report.sections) assert.ok(items.length || empty);
    }
    assert.deepEqual(uk!.sections.map(({ items }) => items.map(({ key }) => key)), en!.sections.map(({ items }) => items.map(({ key }) => key)));
    assert.equal(uk!.composite !== null, mine === first && theirs === second);
  }
});

test('ім\'я стоїть у потрібній формі, а без імені людину названо «ця людина»', () => {
  const titles = (who: Parameters<typeof synastryReport>[2]) => synastryReport(first, second, who, 'uk').sections.map(({ title }) => title).slice(2, 4);
  assert.deepEqual(titles(olena), ['Олена у ваших домах', 'Ви в домах Олени']);
  assert.deepEqual(titles({ label: '21.11.1988, Львів' }), ['Ця людина у ваших домах', 'Ви в домах цієї людини']);
  assert.doesNotMatch(JSON.stringify(synastryReport(first, second, olena, 'uk').sections), /цієї людини/);
});

test('композит лежить посередині між двома картами', () => {
  const composite = compositeOf(first, second)!;
  for (const key of ['sun', 'moon', 'venus', 'ascendant', 'medium_coeli'] as const) {
    const at = composite.points[key]!.longitude;
    const [a, b] = [first, second].map(({ points }) => Math.abs(angleDiff(points[key].longitude, at))) as [number, number];
    assert.ok(Math.abs(a - b) < 1e-6, key);
  }
  assert.equal(compositeOf(first, buildChart(second.utc, 69.65, 18.96)), null);
});

test('бал не залежить від порядку людей, а без часу народження його межі охоплюють бал кожної години', () => {
  assert.equal(scoreOf(first, second).value, scoreOf(second, first).value);
  const { low, high } = scoreOf(first, day);
  for (let hour = 0; hour < 24; hour++) {
    const { value } = scoreOf(first, buildChart(Date.UTC(1988, 10, 20, 21 + hour), kyiv.lat, kyiv.lng));
    assert.ok(low <= value && value <= high, `${hour}: ${value} поза ${low}–${high}`);
  }
});
