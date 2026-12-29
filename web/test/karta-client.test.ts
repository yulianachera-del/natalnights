/** Екрани карти в браузері: перенесення старих даних, маршрут і адреси. */
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { convert } from '../src/karta/migrate.ts';
import { chartData } from '../src/server/karta/chart.ts';
import { norm, search } from '../src/karta/search.ts';
import { parseRoute, routeUrl } from '../src/karta/route.ts';
import { findStep, stepsOf } from '../src/karta/steps.ts';
import { places } from '../src/server/karta/places.ts';
import { noTimeTexts } from '../src/server/karta/moment.ts';
import { uiOf } from '../src/server/karta/ui.ts';

const find = async (query: string) => places(query, 'uk');
const person = { place_mode: 'Місто з бази', query: 'Київ', coords: '', place_label: '', city_label: 'Київ, Україна (50.45, 30.52)' };
const olena = { ...person, name: 'Олена', date: '1990-03-05', time: '11:30' };
const andrii = { ...person, name: 'Андрій', date: '1988-11-21', time: 'між 06:00 і 11:59', name_gen: 'Андрія', tz: { offset: 120 } };
const OLENA = 'Олена · 05.03.1990 11:30 · Київ';
const ANDRII = 'Андрій · 21.11.1988 між 06:00 і 11:59 · Київ';

test('дані старого сайту переносяться без утрат', async () => {
  const { charts, calcs, favorites, settings } = await convert({
    history: [
      olena, andrii, { ...person, name: 'Село', date: '1970-01-01', time: 'до 13:20', place_mode: 'Координати вручну', coords: '49.5535, 25.5948', place_label: 'Байківці', city_label: '' },
      { ...person, name: 'Пошкоджена', date: '1970-01-01', time: 'вранці' }, 'сміття',
    ],
    calcs: [
      { kind: 'transits', chart: OLENA, name: 'Олена', day: '2026-11-23' }, { kind: 'synastry', chart: OLENA, other: ANDRII, other_name: 'Андрій' },
      { kind: 'year', chart: OLENA, day: '2026-12-01', years: '2026–2027', place: 'Львів', city: { display: 'Львів', name: 'Lviv', lat: 49.84, lng: 24.02 } }, { kind: 'transits', chart: 'Немає', day: '2026-11-23' },
    ],
    favorites: [
      { chart: OLENA, kind: 'reading', ctx: {}, uid: 'x', section: 'Основа карти', title: 'Управитель карти', excerpt: 'Уривок' },
      { chart: OLENA, kind: 'solar', ctx: { year: 2026, day: '2026-12-01', lat: 50.45, lng: 30.52, city: { display: 'Київ', name: 'Kyiv', lat: 50.45, lng: 30.52 } }, uid: 'y', section: 'Тон', title: 'Асцендент', excerpt: '' },
    ],
    settings: { house_system: 'Кох', wheel_theme: 'dark', wheel_lang: 'EN', short_default: true },
  }, find);
  assert.deepEqual(charts.map((x) => x.name), ['Олена', 'Андрій', 'Село']);
  assert.equal(charts[0]!.id, 'c3269bd61a');       // той самий номер, що в адресах старого сайту
  assert.equal(charts[0]!.birth.place.name, 'Київ');
  assert.ok(Math.abs(charts[0]!.birth.place.lat - 50.45) < .006 && !charts[0]!.birth.place.custom);
  assert.deepEqual(charts[1]!.birth.time, { kind: 'range', start: '06:00', end: '11:59' });
  assert.deepEqual([charts[1]!.genitive, charts[1]!.birth.zone], ['Андрія', { offset: 120 }]);
  assert.deepEqual(charts[2]!.birth, { date: '1970-01-01', time: { kind: 'before', time: '13:20' }, place: { lat: 49.5535, lng: 25.5948, name: 'Байківці', custom: true } });
  assert.deepEqual(calcs.map(({ id: _, ...x }) => x), [
    { chart: 'c3269bd61a', kind: 'transits', day: '2026-11-23' }, { chart: 'c3269bd61a', kind: 'synastry', other: charts[1]!.id },
    { chart: 'c3269bd61a', kind: 'year', day: '2026-12-01', place: { lat: 49.84, lng: 24.02, name: 'Lviv' }, years: '2026–2027' },
  ]);
  assert.deepEqual(favorites.map(({ view, title }) => [view, title]), [['reading', 'Управитель карти'], ['solar', 'Асцендент']]);
  assert.equal(favorites[1]!.context.year, 2026);
  assert.deepEqual(settings, { houses: 'K', wheel: 'dark', wheelLang: 'en', short: true });
});

test('порожнє сховище старого сайту дає звичайні налаштування', async () => {
  assert.deepEqual(await convert({}, find), {
    charts: [], calcs: [], favorites: [], settings: { houses: 'P', wheel: 'site', wheelLang: 'uk', short: false },
  });
});

test('адреси старого сайту відкривають ті самі кроки', () => {
  const steps = stepsOf(uiOf('uk'), [{ key: 'base', title: 'Основа карти' }], { transits: [{ key: 'wheel', title: 'Карта' }] });
  const views = ['', 'r1', 'transits_2', 'transits.wheel', 'synastry.links', 'chart', 'щось'].map((view) => findStep(steps, view).view);
  assert.deepEqual(views, ['portrait', 'base', 'transits', 'transits.wheel', 'synastry', 'chart', 'portrait']);
  assert.deepEqual(parseRoute(routeUrl({ chart: 'a1', view: 'year' }, 'en')), { chart: 'a1', view: 'year' });
  assert.equal(routeUrl({ chart: '', view: '' }, 'uk'), '/karta/');
});

test('пошук знаходить слово в будь-якій формі, а разом із ним — слова теми', () => {
  const person = { date: '1990-03-05', time: '11:30', place: { lat: 50.45466, lng: 30.5238, name: 'Київ' } };
  const { reading } = chartData({ lang: 'uk', houses: 'P', zone: 'Europe/Kyiv', person, date: '2026-12-29' });
  const sources = reading.sections.map((section) => ({ view: section.key, kind: 'reading' as const, section }));
  const find = (query: string) => search(sources, query, 'Кроки');

  const { hits, total, isPartial } = find('робота');
  assert.ok(total > 0 && hits.length <= total && !isPartial);
  const marked = new Set(hits.flatMap(({ parts }) => parts.filter(({ mark }) => mark).map(({ text }) => norm(text))));
  assert.ok([...marked].some((word) => word.startsWith('робот') && word !== 'робота'), 'інша форма слова');
  assert.ok([...marked].some((word) => !word.startsWith('робот')), 'слово тієї самої теми');
  assert.equal(find('шнурівка').total, 0);
  assert.equal(find('і та 5').groups.length, 0);   // службові слова й числа не шукаємо
  assert.ok(find('робота шнурівка').isPartial);
});
