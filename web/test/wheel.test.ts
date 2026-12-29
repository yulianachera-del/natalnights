import assert from 'node:assert/strict';
import { test } from 'node:test';
import { angleDiff } from '../src/lib/zodiac.ts';
import { buildChart } from '../src/server/natal/chart.ts';
import { majorAspects, minorAspects } from '../src/server/natal/aspects.ts';
import { fullChart } from '../src/wheel/full.ts';
import { spread } from '../src/wheel/spread.ts';
import { type WheelTheme, doubleWheel, wheel } from '../src/wheel/wheel.ts';

const at = (longitude: number, retrograde = false) => ({ longitude, retrograde });
/** Лютий 1962 року: вісім точок поруч. */
const stellium = {
  points: {
    sun: at(315.622), moon: at(314.356), mercury: at(317.034, true), venus: at(317.662), mars: at(302.295), jupiter: at(318.593), saturn: at(303.795),
    uranus: at(149.051, true), neptune: at(223.469), pluto: at(159.426, true), mean_node: at(138.165, true), chiron: at(335.026),
    ascendant: at(262.114), medium_coeli: at(190.939), descendant: at(82.114), imum_coeli: at(10.939), mean_lilith: at(160.931),
  },
  cusps: [262.114, 293.547, 334.469, 10.939, 37.112, 58.778, 82.114, 113.547, 154.469, 190.939, 217.112, 238.778].map((longitude) => ({ longitude })),
};
const aspects = [{ a: 'sun', aspect: 'square', b: 'neptune' }, { a: 'mars', aspect: 'conjunction', b: 'saturn' }] as const;
const site = { theme: 'site', title: 'Карта' } as const;

/** Кут, на якому стоїть значок точки: 0° — ліворуч, далі проти годинникової стрілки. */
function placeOf(svg: string, key: string): number {
  const [, x, y] = new RegExp(`data-point="${key}"[^>]*><g transform="translate\\((\\S+) (\\S+)\\)`).exec(svg)!;
  return Math.atan2(Number(y), -Number(x)) * 180 / Math.PI;
}

test('розсування: вільні лишаються на місці, тісні розходяться від середини, порядок не змінюється', () => {
  const placed = spread([10, 11, 12, 200], () => 5);
  assert.deepEqual(placed.map(Math.round), [6, 11, 16, 200]);
  assert.deepEqual(spread([359, 1], () => 10).map(Math.round), [355, 5]);
  assert.deepEqual(spread([], () => 10), []);
});

test('планети стоять там само, де в Kerykeion', () => {
  const expected = {
    ascendant: 0, mars: 27.55, saturn: 34.73, moon: 42.26, sun: 50.01, mercury: 57.38, venus: 64.8, jupiter: 72.53, chiron: 78.22,
    descendant: 180, uranus: 246.94, pluto: 254.79, mean_lilith: 261.34, neptune: 321.36,
  };
  const svg = wheel(stellium, aspects, site);
  for (const [key, angle] of Object.entries(expected)) assert.ok(Math.abs(angleDiff(placeOf(svg, key), angle)) < 0.02, `${key}: ${placeOf(svg, key)}`);
});

test('SVG самодостатній в усіх темах: без змінних, стилів і id, назву екрановано', () => {
  for (const theme of ['site', 'classic', 'dark', 'black-and-white'] satisfies WheelTheme[]) {
    const svg = wheel(stellium, aspects, { theme, title: 'Леся & <Ко>' });
    assert.match(svg, /^<svg [^>]*role="img"[^>]*><title>Леся &amp; &lt;Ко&gt;<\/title>/);
    assert.doesNotMatch(svg, /var\(|<style|\bid=|NaN|undefined|Infinity/);
  }
});

test('усе, на що натискають, позначено', () => {
  const svg = wheel(stellium, aspects, site);
  assert.equal(svg.match(/data-point="/g)!.length, 17);
  assert.deepEqual([...svg.matchAll(/data-house="(\d+)"/g)].map(([, house]) => Number(house)), [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]);
  assert.deepEqual([...svg.matchAll(/data-aspect="([^"]+)"/g)].map(([, key]) => key), ['sun-square-neptune', 'mars-conjunction-saturn']);
});

test('без часу народження немає ні домів, ні кутів, а ліворуч — 0° Овна', () => {
  const { sun, neptune, mars, saturn } = stellium.points;
  const svg = wheel({ points: { sun, neptune, mars, saturn }, cusps: null }, aspects, site);
  assert.doesNotMatch(svg, /data-house|ascendant/);
  assert.equal(svg.match(/º</g)!.length, 4);
  assert.ok(Math.abs(angleDiff(placeOf(svg, 'neptune'), neptune.longitude)) < 0.02);
});

test('подвійне коло: доми внутрішньої карти, лінія аспекту йде від точки a своєї карти', () => {
  const outer = { points: { sun: at(100), moon: at(20) } };
  const inner = { points: { sun: at(10), moon: at(200) }, cusps: stellium.cusps };
  const line = (from: 'inner' | 'outer') => /data-aspect="sun-trine-moon"><path d="([^"]+)"/.exec(doubleWheel(inner, outer, [{ a: 'sun', aspect: 'trine', b: 'moon' }], { ...site, from }))![1];
  const svg = doubleWheel(inner, outer, [], site);
  assert.deepEqual([...svg.matchAll(/data-point="(\w+)"( data-outer)?/g)].map(([, key, side]) => `${key}${side ? ' зовні' : ''}`), ['sun зовні', 'moon зовні', 'sun', 'moon']);
  assert.equal(svg.match(/data-house/g)!.length, 12);
  assert.notEqual(line('inner'), line('outer'));
});

test('повна карта: дані народження, розподіл і списки обома мовами', () => {
  const chart = buildChart(Date.UTC(1990, 2, 5, 9, 30), 50.45, 30.52);
  const all = [...majorAspects(chart), ...minorAspects(chart)];
  const options = { theme: 'site', name: 'Олена', place: 'Київ', date: '1990-03-05', time: '12:30', offset: 'UTC+3:00', houseSystem: 'P' } as const;
  const [uk, en] = [fullChart(chart, all, { ...options, lang: 'uk' }), fullChart(chart, all, { ...options, lang: 'en' })];
  for (const row of ['Олена - Натальна карта', 'Широта: 50°27\'0&quot; Північ', 'День тижня: Понеділок', 'Земля 32%', 'Кардинальний 53%', 'Фаза Місяця: Перша чверть', 'День/Ніч: Денна', '14°32\'54&quot;']) assert.ok(uk.includes(`>${row}<`), row);
  for (const row of ['Олена - Birth Chart', 'Longitude: 30°31\'12&quot; East', 'Day of Week: Monday', 'Lunar phase: First Quarter', 'Domification: Placidus']) assert.ok(en.includes(`>${row}<`), row);
  const percents = [...uk.matchAll(/ (\d+)%</g)].map(([, x]) => Number(x));
  assert.deepEqual([percents.slice(0, 4), percents.slice(4)].map((group) => group.reduce((a, b) => a + b)), [100, 100]);
});
