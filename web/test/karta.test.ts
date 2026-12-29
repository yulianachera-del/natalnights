/** Те, що сервер віддає екранам карти: позначки в текстах, посилання, перевірка запитів. */
import assert from 'node:assert/strict';
import { describe, test } from 'node:test';
import type { Birth } from '../src/lib/person.ts';
import type { Lang } from '../src/lib/text.ts';
import { HANDLERS, type ApiName } from '../src/server/karta/api.ts';
import { marker } from '../src/server/karta/mark.ts';
import { places } from '../src/server/karta/places.ts';
import { BadRequest } from '../src/server/karta/request.ts';
import type { Paragraph, Piece, Target } from '../src/server/karta/view.ts';

const LANGS: Lang[] = ['uk', 'en'];
const placeOf = (query: string) => {
  const { lat, lng, name } = places(query, 'uk')[0]!;
  return { lat, lng, name };
};
const known: Birth = { date: '1990-03-05', time: '11:30', place: placeOf('Київ') };
const other: Birth = { date: '1988-11-21', time: '19:05', place: placeOf('Львів') };
const noTime: Birth = { date: '1995-07-14', time: { kind: 'day' }, place: placeOf('Одеса') };
const FORECASTS = ['transits', 'solar', 'progressions', 'synastry'] as const;

const textOf = (pieces: Piece[]) => pieces.map((x) => (typeof x === 'string' ? x : x.text)).join('');
const whole = (p: Paragraph) => p.sentences.map(({ pieces }) => textOf(pieces)).join('');
const ask = <Name extends ApiName>(name: Name, person: Birth, lang: Lang, more = {}) =>
  HANDLERS[name]({ lang, person, other, date: name === 'moment' ? person.date : '2027-03-15', zone: 'Europe/Kyiv', who: { label: 'Андрій', name: 'Андрій', genitive: 'Андрія' }, ...(name === 'moment' && { ...person }), ...more }) as ReturnType<(typeof HANDLERS)[Name]>;

/** Усі посилання відповіді, де б вони не були. */
function targetsIn(value: unknown): Target[] {
  if (Array.isArray(value)) return value.flatMap(targetsIn);
  if (!value || typeof value !== 'object') return [];
  return Object.entries(value).flatMap(([key, x]) => (key === 'link' || key === 'target' ? [x as Target] : targetsIn(x)));
}

describe('позначки в тексті', () => {
  const { item, inText } = marker('uk');
  const plain = { key: 'x', title: 'Сонце в Рибах (найсильніший дім)', steps: [], why: ['Сонце: 14°32′ Риби'] };

  test('текст після поділу той самий, головна думка одна, значок стоїть перед назвою', () => {
    const paragraph = 'Ви відчуваєте людей без слів. Асцендент у Близнюках робить вас цікавими до нового. Це помітно в розмовах. Спробуйте записувати думки.';
    const x = item({ ...plain, paragraphs: [paragraph] }, new Set());
    assert.equal(whole(x.paragraphs[0]!), paragraph);
    assert.equal(x.paragraphs[0]!.sentences.filter(({ bold }) => bold).length, 1);
    assert.equal(x.badge, 'найсильніший дім');
    assert.deepEqual(x.heading, [{ text: 'Сонце', glyph: '☉︎' }, ' в ', { text: 'Рибах', glyph: '♓︎' }]);
  });
  test('термін підсвічено раз на розділ', () => {
    const seen = new Set<number>();
    const terms = (pieces: Piece[]) => pieces.filter((x) => typeof x === 'object' && x.term !== undefined).length;
    assert.equal(terms(inText('Асцендент — це знак на сході. Асцендент видно одразу.', seen)), 1);
    assert.equal(terms(inText('Асцендент у Леві.', seen)), 0);
  });
});

describe('відповіді для екранів', () => {
  for (const lang of LANGS) {
    for (const [label, person] of [['з часом', known], ['без часу', noTime]] as const) {
      test(`${lang}, ${label}: жодного незаповненого шаблону`, () => {
        for (const name of Object.keys(HANDLERS) as ApiName[]) {
          const answer = JSON.stringify(ask(name, person, lang));
          assert.doesNotMatch(answer, /undefined|NaN|\{\w+\}|\*\*/, name);
        }
      });
      test(`${lang}, ${label}: кожне посилання веде до наявного пункту`, () => {
        const items = new Map<string, Set<string>>();
        const { reading, ...rest } = ask('chart', person, lang);
        for (const { key, items: list, minor } of reading.sections) items.set(key, new Set([...list, ...(minor?.items ?? [])].map((x) => x.key)));
        const pages = FORECASTS.map((kind) => [kind, ask(kind, person, lang)] as const);
        for (const kind of ['transits', 'solar', 'progressions', 'synastry', 'month', 'retro', 'year']) items.set(kind, new Set());
        for (const [kind, page] of pages) if ('parts' in page) for (const part of page.parts) {
          items.set(`${kind}.${part.key}`, new Set(part.kind === 'text' ? part.sections.flatMap((section) => section.items.map(({ key }) => key)) : []));
        }
        const targets = targetsIn([reading, rest, pages.map(([, page]) => page), (['month', 'year', 'sky', 'today'] as const).map((name) => ask(name, person, lang))]);
        assert.ok(targets.length > 40);
        for (const { view, item } of targets) {
          assert.ok(items.has(view), view);
          if (item) assert.ok(items.get(view)!.has(item), `${view}: ${item}`);
        }
      });
    }
  }
  test('усе на колі має підпис і відкривається', () => {
    const { wheel, spots } = ask('chart', known, 'uk');
    for (const { a, b, aspect } of wheel.aspects) assert.ok(spots[`aspect-${a}-${aspect}-${b}`], `${a} ${aspect} ${b}`);
    for (const key of Object.keys(wheel.chart.points)) assert.ok(spots[`point-${key}`], key);
    assert.equal(Object.keys(spots).filter((key) => key.startsWith('house-')).length, 12);
    assert.ok(spots['point-descendant']!.target!.item === 'house-7');
  });
  test('аспект до IC пояснено через MC', () => {
    const { spots } = ask('chart', known, 'uk');
    const mirrored = Object.entries(spots).filter(([key, { popup }]) => key.includes('imum_coeli') && popup);
    assert.ok(mirrored.length > 0);
    for (const [, { popup }] of mirrored) assert.match(whole(popup!.paragraphs[0]!), /водночас|між двома кутами/);
  });
  test('графік року: смуги в межах року, точні дні всередині смуги', () => {
    const page = ask('transits', known, 'uk');
    const part = page.parts.find((x) => x.kind === 'timeline')!;
    const bars = part.kind === 'timeline' ? part.timelines.flatMap(({ timeline }) => timeline.rows.flatMap((row) => row.bars)) : [];
    assert.ok(bars.length > 20);
    for (const { from, to, exact } of bars) {
      assert.ok(from >= 0 && from <= to && to <= 365);
      for (const day of exact) assert.ok(day >= from - 1 && day <= to + 1);
    }
  });
});

describe('форма', () => {
  test('час, що був двічі, і час, якого не було', () => {
    const at = (date: string, time: string) => {
      const x = HANDLERS.moment({ lang: 'uk', date, time, place: known.place });
      assert.ok(!('error' in x));
      return x;
    };
    assert.deepEqual(at('1995-09-24', '02:30').fold, ['UTC+3:00', 'UTC+2:00']);
    const gap = at('1995-03-26', '02:30');
    assert.equal(gap.canBuild, false);
    assert.equal(gap.notes[0]!.kind, 'error');
  });
  test('без часу питаємо про перехід Місяця', () => {
    const x = HANDLERS.moment({ lang: 'uk', date: '1995-07-15', time: { kind: 'day' }, place: known.place });
    assert.ok('change' in x && x.change);
    assert.match(x.change.question, /перехід Місяця/);
    assert.equal(x.change.spans.before.kind, 'before');
  });
  test('координати від руки', () => {
    const at = (coordinates: string) => HANDLERS.moment({ lang: 'uk', date: '1990-03-05', time: '11:30', place: { coordinates, name: 'Село' } });
    const village = at('49.5535, 25.5948');
    assert.ok('place' in village && village.place.custom && village.place.name === 'Село');
    assert.ok('error' in at('149.5535, 25.5948'));
  });
});

test('запити з хибними даними відхилено', () => {
  const bad = (raw: Record<string, unknown>, name: ApiName = 'chart') => assert.throws(() => HANDLERS[name](raw), BadRequest);
  bad({});
  bad({ person: { ...known, date: '1990-02-30' } });
  bad({ person: { ...known, date: '1790-02-20' } });
  bad({ person: { ...known, time: '25:00' } });
  bad({ person: { ...known, time: { kind: 'range', start: '12:00', end: '11:00' } } });
  bad({ person: { ...known, place: { lat: '50', lng: 30, name: 'Київ' } } });
  bad({ person: known, date: '2099-12-20' }, 'month');
  assert.equal(HANDLERS.today({ person: known, date: '2027-03-15', zone: 'Nowhere/City', lang: 'xx' }).title, 'Сьогодні для вас');
});
