import assert from 'node:assert/strict';
import test from 'node:test';
import { angleDiff } from '../src/lib/zodiac.ts';
import { addDays } from '../src/lib/dates.ts';
import type { Lang } from '../src/lib/texts.ts';
import { position } from '../src/server/ephemeris.ts';
import { monthReport } from '../src/server/forecast/month-report.ts';
import { progressionReport, progressionsWithoutTime } from '../src/server/forecast/progression-report.ts';
import { progressions } from '../src/server/forecast/progressions.ts';
import { cyclesBetween, phaseOn, retroCalendar } from '../src/server/forecast/retro-report.ts';
import { skyPanel, todayCard } from '../src/server/forecast/sky-report.ts';
import { solarReport } from '../src/server/forecast/solar-report.ts';
import { solarReturns } from '../src/server/forecast/solar.ts';
import { transitReport } from '../src/server/forecast/transit-report.ts';
import { transitPeriods } from '../src/server/forecast/transits.ts';
import type { Forecast } from '../src/server/forecast/types.ts';
import { monthsOf } from '../src/server/forecast/year.ts';
import { yearReport } from '../src/server/forecast/year-report.ts';
import { buildChart } from '../src/server/natal/chart.ts';
import { unknownTime } from '../src/server/natal/unknown-time.ts';
import { natalView } from '../src/server/reading/facts.ts';
import { viewsWithoutTime } from '../src/server/reading/no-time.ts';

const LANGS: Lang[] = ['uk', 'en'];
const DAY = 86400_000;
const iso = (utc: number) => new Date(utc).toISOString().slice(0, 10);
/** Карти з різних років, широт і систем домів; до кожної — своя дата прогнозу. */
const charts = Array.from({ length: 12 }, (_, i) => ({
  chart: buildChart(Date.UTC(1938, 4, 1) + i * 2431.37 * DAY, ((i * 37) % 120) - 60, ((i * 71) % 360) - 180, i % 5 ? 'P' : 'W'),
  date: iso(Date.UTC(2024, 0, 9) + i * 157 * DAY),
}));
const days = Array.from({ length: 4 }, (_, i) => {
  const unknown = unknownTime(iso(Date.UTC(1961, 2, 3) + i * 3773 * DAY), { kind: 'day' }, 7200, { lat: 50.45, lng: 30.52 });
  return { unknown, view: viewsWithoutTime(unknown)[1], date: iso(Date.UTC(2025, 5, 1) + i * 211 * DAY) };
});
const KYIV = { name: 'Київ', lat: 50.45, lng: 30.52, zone: 'Europe/Kyiv' };

const strings = (value: unknown): string[] =>
  typeof value === 'string' ? [value] : value && typeof value === 'object' ? Object.values(value).flatMap(strings) : [];
const both = <T>(build: (lang: Lang) => T) => LANGS.map(build) as [T, T];
const keysOf = (r: Forecast) => r.sections.flatMap((s) => s.items.map(({ key }) => `${s.key} ${key}`));

function checkStrings(report: unknown, lang: Lang) {
  for (const text of strings(report)) {
    assert.doesNotMatch(text, /[{}]|undefined|null|NaN|\s\s|\s[,.;:]|\.\.|^\s|\s$/);
    if (lang === 'en') assert.doesNotMatch(text.replaceAll('Київ', ''), /[а-яіїєґ]/i);
  }
}
function checkTexts(reports: [Forecast, Forecast]) {
  reports.forEach((r, i) => {
    checkStrings({ ...r, noTime: '', chart: null, moment: '' }, LANGS[i]!);
    for (const s of r.sections) {
      assert.ok(s.items.length || s.empty, s.key);
      for (const item of s.items) assert.ok(item.title && item.paragraphs.length && item.paragraphs.every(Boolean), item.key);
    }
    for (const tile of r.glance) assert.ok(r.sections.some(({ key }) => key === tile.section), tile.section);
  });
  const [uk, en] = reports.map(keysOf) as [string[], string[]];
  assert.deepEqual(en, uk);
  assert.equal(new Set(uk).size, uk.length, uk.join(', '));
}

test('Транзити: тексти повні, пункти в обох мовах ті самі', () => {
  for (const { chart, date } of charts) checkTexts(both((lang) => transitReport(natalView(chart), date, lang)));
});

test('Транзити без часу народження не згадують домів', () => {
  for (const { view, date } of days) {
    const reports = both((lang) => transitReport(view, date, lang));
    checkTexts(reports);
    assert.ok(reports[0].noTime);
    for (const item of reports[0].sections.flatMap((s) => s.items)) assert.ok(item.why.every((line) => !/-й дім|Куспід/.test(line)), item.key);
  }
});

test('Точні дні транзитів: у цей день планета справді найближче до точки', () => {
  const ANGLE = { conjunction: 0, sextile: 60, square: 90, trine: 120, opposition: 180 } as Record<string, number>;
  let checked = 0;
  for (const { chart, date } of charts.slice(0, 4)) {
    const view = natalView(chart);
    const edge = addDays(date, -400);         // раніше розрахунок не дивиться
    for (const { planet, point, aspect, passes } of transitPeriods(view, edge, addDays(date, 366))) {
      for (const { day, orb, exact } of passes.filter((pass) => pass.day !== edge)) {
        const noon = Date.parse(`${day}T12:00:00Z`);
        const at = (utc: number) => Math.abs(Math.abs(angleDiff(position(planet, utc).longitude, view.points[point]!.longitude)) - ANGLE[aspect]!);
        assert.ok(orb <= Math.min(at(noon), at(noon - 2 * DAY), at(noon + 2 * DAY)) + 1e-6, `${planet} ${aspect} ${point} ${day}`);
        assert.equal(exact, orb <= 0.1);
        checked++;
      }
    }
  }
  assert.ok(checked > 100);
});

test('Соляр: тексти повні, пункти в обох мовах ті самі', () => {
  for (const { chart, date } of charts) checkTexts(both((lang) => solarReport(chart, date, KYIV, lang)));
});

test('Соляр: Сонце стоїть там само, що й у карті народження, а рік охоплює обрану дату', () => {
  for (const { chart, date } of charts) {
    const sun = chart.points.sun.longitude;
    const [start, end] = solarReturns(sun, date);
    for (const utc of [start, end]) assert.ok(Math.abs(angleDiff(position('sun', utc).longitude, sun)) < 1e-6);
    assert.ok(start < Date.parse(`${date}T24:00:00Z`) && end > Date.parse(`${date}T00:00:00Z`), date);
    assert.ok(Math.abs((end - start) / DAY - 365.2422) < 0.02);
  }
});

test('У день народження соляр починається того самого дня, навіть якщо мить — увечері', () => {
  const chart = buildChart(Date.UTC(1990, 6, 12, 21, 30), 50.45, 30.52);
  const [start] = solarReturns(chart.points.sun.longitude, '2027-07-13');
  assert.equal(iso(start), iso(solarReturns(chart.points.sun.longitude, iso(start))[0]));
  assert.ok(solarReturns(chart.points.sun.longitude, iso(start - DAY))[0] < start - 300 * DAY);
});

test('Місяць: тексти повні, ті самі події в обох мовах, і кожна — у свій день', () => {
  for (const { view, date } of [...charts.map(({ chart, date }) => ({ view: natalView(chart), date })), ...days]) {
    const [uk, en] = both((lang) => monthReport(view, date, lang));
    for (const [r, lang] of [[uk, 'uk'], [en, 'en']] as const) checkStrings(r.days.map(({ moon, ...day }) => (moon ? { moon, ...day } : day)), lang);
    assert.equal(uk.days.length, 30);
    assert.equal(uk.days[0]!.day, date);
    assert.equal(!uk.noTime, !!view.cusps);
    const keys = (r: typeof uk) => r.days.flatMap(({ events }) => events.map(({ key }) => key));
    assert.deepEqual(keys(en), keys(uk));
    assert.equal(new Set(keys(uk)).size, keys(uk).length);
    assert.ok(uk.days.flatMap(({ events }) => events).filter(({ kind }) => kind === 'lunation').length >= 2);
    if (!view.cusps) assert.ok(uk.days.every(({ moonHouse, events }) => moonHouse === null && events.every(({ why }) => why.every((line) => !/-й дім/.test(line)))));
  }
});

test('Місяць: день події — за поясом відвідувача', () => {
  const view = natalView(charts[2]!.chart);
  const moments = (zone: string) => monthReport(view, '2027-03-01', 'uk', zone).days.flatMap(({ day, events }) => events.filter(({ kind }) => kind === 'transit').map((e) => [e.title, day] as const));
  const [utc, tokyo] = [new Map(moments('UTC')), new Map(moments('Asia/Tokyo'))];
  const moved = [...utc].filter(([title, day]) => tokyo.has(title) && tokyo.get(title) !== day);
  assert.ok(moved.length > 0);
  for (const [title, day] of moved) assert.equal(Date.parse(tokyo.get(title)!) - Date.parse(day), DAY);
});

test('Рік по місяцях: місяці йдуть без пропусків, а короткий уривок приєднано до сусіднього', () => {
  for (const [from, to] of [['2027-03-05', '2028-03-05'], ['2027-01-28', '2028-01-28'], ['2027-06-03', '2028-06-02'], ['2027-08-01', '2028-08-01']] as const) {
    const months = monthsOf(from, to);
    assert.equal(months[0]![0], from);
    assert.equal(months.at(-1)![1], to);
    months.slice(1).forEach(([start], i) => assert.equal(start, months[i]![1]));
    for (const [a, b] of months) assert.ok(Date.parse(b) - Date.parse(a) >= 7 * DAY, a);
  }
});

test('Рік по місяцях: тексти повні, ті самі місяці й події в обох мовах', () => {
  for (const { view, date, hs } of [...charts.slice(0, 7).map(({ chart, date }) => ({ view: natalView(chart), date, hs: chart.houseSystem })), ...days.map((x) => ({ ...x, hs: 'P' as const }))]) {
    const [uk, en] = both((lang) => yearReport(view, hs, date, KYIV, lang));
    for (const [r, lang] of [[uk, 'uk'], [en, 'en']] as const) checkStrings({ ...r, tone: null }, lang);
    assert.ok(uk.start <= date && date <= uk.end);
    assert.deepEqual(en.months.map((m) => [m.key, m.events.length, m.steps.length, m.paragraphs.length]), uk.months.map((m) => [m.key, m.events.length, m.steps.length, m.paragraphs.length]));
    assert.equal(uk.months.filter(({ now }) => now).length, 1);
    assert.equal(uk.months.filter(({ links }) => links?.length).length, 1);
    assert.equal(uk.sample.key, uk.months.find(({ now }) => now)!.key);
    for (const { past, end, steps, paragraphs, modes } of uk.months) {
      assert.equal(past, end < date);
      assert.ok(!past || !steps.length);
      if (modes) assert.equal(modes.length, paragraphs.length);
    }
    assert.equal(!uk.noTime, !!view.cusps);
    assert.equal(!!uk.tone, !!view.cusps);
    if (!view.cusps) assert.ok(strings(uk.months).every((line) => !/-(?:й|му) (?:дім|домі)|Асцендент [^і]|соляр[аі]/.test(line)));
  }
});

test('Прогресії: тексти повні, пункти в обох мовах ті самі', () => {
  for (const { chart, date } of charts) checkTexts(both((lang) => progressionReport(chart, date, lang)));
  for (const { unknown, date } of days) checkTexts(both((lang) => progressionsWithoutTime(unknown, date, lang)));
});

test('Прогресії: день неба за рік життя, а зміни — саме на межах знака, дому й фази', () => {
  const YEAR = 365.24219;
  for (const { chart, date } of charts) {
    const { birth, now, sky, sign, house, phase, changes, longitude } = progressions(chart, date);
    assert.ok(Math.abs((now - birth) / YEAR - (sky - birth)) < 1);
    const moonAt = (life: number) => position('moon', birth + (life - birth) / YEAR).longitude;
    const near = (life: number | null, target: number) => life === null || assert.ok(Math.abs(angleDiff(moonAt(life), target)) < 1e-5);
    near(sign.since, Math.floor(longitude.moon / 30) * 30);
    near(sign.until, Math.floor(longitude.moon / 30) * 30 + 30);
    near(house.since, chart.cusps[house.is - 1]!.longitude);
    near(house.until, chart.cusps[house.next - 1]!.longitude);
    for (const { since, until } of [sign, house, phase]) assert.ok((since ?? birth) <= now && (until ?? Infinity) > now);
    for (const { planet, when, back } of changes) {
      const { longitude: at, speed } = position(planet, birth + (when - birth) / YEAR);
      assert.ok(Math.abs(angleDiff(at, Math.round(at / 30) * 30)) < 1e-5);
      assert.equal(back, speed < 0);
    }
  }
});

test('Ретроградність, панель неба й картка дня: тексти повні, в обох мовах те саме', () => {
  const full = (value: unknown) => strings(value).forEach((text) => assert.doesNotMatch(text, /[{}]|undefined|NaN|null/, text));
  for (const { view, date } of [...charts.map(({ chart, date }) => ({ view: natalView(chart), date })), ...days, { view: null, date: '2028-01-30' }]) {
    const [uk, en] = both((lang) => ({ calendar: retroCalendar(view, date, lang), panel: skyPanel(view, date, lang), card: view && todayCard(view, date, lang) }));
    full([uk.calendar, uk.panel, uk.card ?? '', en.calendar, en.panel, en.card ?? ''].map((x) => JSON.parse(JSON.stringify(x, (_, v) => v ?? ''))));
    assert.deepEqual(uk.calendar.items.map((i) => [i.key, i.state?.phase, i.paragraphs.length, i.steps.length]), en.calendar.items.map((i) => [i.key, i.state?.phase, i.paragraphs.length, i.steps.length]));
    assert.deepEqual(uk.panel.blocks.map((b) => [b.key, b.lines.length]), en.panel.blocks.map((b) => [b.key, b.lines.length]));
    assert.equal(uk.card?.why.length, en.card?.why.length);
    for (const { text, links } of [{ text: uk.panel.note, links: uk.panel.links }, { text: en.panel.note, links: en.panel.links }]) links.forEach((link) => assert.ok(text.includes(link.text)));
  }
});

test('Ретроградні цикли: кожен день року має ту фазу, що й рух планети', () => {
  const [from, to] = ['2027-02-01', '2028-02-01'];
  const cycles = cyclesBetween(from, to, 'UTC');
  for (let day = from; day < to; day = addDays(day, 3)) {
    for (const planet of ['mercury', 'mars', 'saturn', 'pluto'] as const) {
      const own = cycles.filter((c) => c.planet === planet && c.back.day !== day && c.forward.day !== day);
      const { speed } = position(planet, Date.parse(`${day}T12:00:00Z`));
      if (own.length === cycles.filter((c) => c.planet === planet).length) assert.equal(own.some((c) => phaseOn(c, day) === 'retro'), speed < 0, `${planet} ${day}`);
    }
  }
});
