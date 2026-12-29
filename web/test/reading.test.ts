import assert from 'node:assert/strict';
import test from 'node:test';
import type { Lang } from '../src/lib/texts.ts';
import { TEN, buildChart } from '../src/server/natal/chart.ts';
import { type Span, unknownTime } from '../src/server/natal/unknown-time.ts';
import { readingWithoutTime } from '../src/server/reading/no-time.ts';
import { reading } from '../src/server/reading/reading.ts';
import type { Reading, ReadingItem } from '../src/server/reading/types.ts';

const LANGS: Lang[] = ['uk', 'en'];
const DAY = 86400_000;
/** Карти з різних років, широт і систем домів. */
const charts = Array.from({ length: 80 }, (_, i) => buildChart(Date.UTC(1931, 0, 1) + i * 431.37 * DAY, ((i * 37) % 130) - 65, ((i * 71) % 360) - 180, i % 9 ? 'P' : 'W'));
const SPANS: Span[] = [{ kind: 'day' }, { kind: 'before', time: '09:20' }, { kind: 'after', time: '16:45' }, { kind: 'range', start: '06:00', end: '11:59' }];
const days = Array.from({ length: 40 }, (_, i) =>
  unknownTime(new Date(Date.UTC(1940, 0, 1) + i * 773 * DAY).toISOString().slice(0, 10), SPANS[i % 4]!, 7200, { lat: 50.45, lng: 30.52 }));

const items = (r: Reading): ReadingItem[] => r.sections.flatMap((s) => [...s.items, ...(s.minor?.items ?? [])]);
const strings = (value: unknown): string[] =>
  typeof value === 'string' ? [value] : value && typeof value === 'object' ? Object.values(value).flatMap(strings) : [];

test('У розборі немає порожніх місць, незаповнених змінних і чужої мови', () => {
  for (const lang of LANGS) {
    for (const r of [...charts.map((c) => reading(c, lang)), ...days.map((d) => readingWithoutTime(d, lang))]) {
      for (const text of strings(r)) {
        assert.doesNotMatch(text, /[{}]|undefined|null|NaN|\s\s|\s[,.;:]|\.\.|^\s|\s$/);
        if (lang === 'en') assert.doesNotMatch(text, /[а-яіїєґ]/i);
      }
      for (const item of items(r)) assert.ok(item.title && item.paragraphs.length && item.paragraphs.every(Boolean), item.key);
    }
  }
});

test('Обидві мови дають ті самі пункти, і ключ кожного пункту єдиний', () => {
  for (const [uk, en] of [...charts.map((c) => LANGS.map((l) => reading(c, l))), ...days.map((d) => LANGS.map((l) => readingWithoutTime(d, l)))] as [Reading, Reading][]) {
    const keys = items(uk).map(({ key }) => key);
    assert.deepEqual(items(en).map(({ key }) => key), keys);
    assert.equal(new Set(keys).size, keys.length, keys.join(' '));
    assert.deepEqual(en.portrait.supports.map(({ symbol, count }) => [symbol, count]), uk.portrait.supports.map(({ symbol, count }) => [symbol, count]));
  }
});

test('Без часу народження немає домів і кутів, а планета, що змінила знак, описана в обох', () => {
  for (const day of days) {
    const r = readingWithoutTime(day, 'uk');
    assert.equal(r.portrait.hemispheres, null);
    assert.ok(items(r).every(({ why }) => why.every((line) => !/-й дім|Куспід|: MC/.test(line))));
    for (const { planet } of day.changes) {
      const item = items(r).find(({ key }) => key === `point-${planet}`)!;
      assert.equal(item.paragraphs.length, 3, `${day.date} ${planet}`);
    }
    assert.equal(r.portrait.balance === null, day.changes.length > 0);
  }
  assert.ok(days.some(({ changes }) => changes.length > 1) && days.some(({ phase }) => phase));
});

test('Баланс рахує всі десять планет', () => {
  for (const chart of charts) {
    const { balance } = reading(chart, 'uk').portrait;
    for (const counts of [balance!.elements, balance!.modalities]) assert.equal(Object.values(counts).reduce((a, b) => a + b), TEN.length);
  }
});
