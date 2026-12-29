/** Картинка для соцмереж і звіт для PDF. */
import assert from 'node:assert/strict';
import { describe, test } from 'node:test';
import { fileName } from '../src/karta/download.ts';
import type { Birth } from '../src/lib/person.ts';
import { report } from '../src/server/karta/report.ts';
import { transits } from '../src/server/karta/forecasts.ts';
import { chartFile } from '../src/server/karta/chart.ts';
import { leadOf } from '../src/share/card.ts';
import { randomOf } from '../src/share/random.ts';
import { placeWords } from '../src/share/words.ts';

const widthOf = (text: string, size: number) => text.length * size * 0.56;
const zone = { width: 952, height: 990, radius: 349 };
const olena: Birth = { date: '1990-03-05', time: '11:30', place: { lat: 50.45466, lng: 30.5238, name: 'Київ' } };
const noTime: Birth = { date: '1995-07-14', time: { kind: 'day' }, place: { lat: 46.48572, lng: 30.74383, name: 'Одеса' } };
const base = { lang: 'uk', houses: 'P', zone: 'Europe/Kyiv', person: olena, name: 'Олена', date: '2026-12-29', theme: 'site', wheelLang: 'uk' };

describe('картинка для соцмереж', () => {
  const words = ['відповідальність', 'емоційність', 'інтелект', 'емпатія', 'емоційна глибина', 'чутливість', 'допитливість'];
  const placed = placeWords(words, zone, widthOf);

  test('слова не накладаються одне на одне й на коло', () => {
    const boxes = placed.map(({ text, x, y, size }) => ({ x, y, w: widthOf(text, size) / 2, h: size * 0.675 }));
    boxes.forEach((a, i) => {
      assert.ok(a.x - a.w >= 0 && a.x + a.w <= zone.width && a.y - a.h >= 0 && a.y + a.h <= zone.height, `${words[i]} за межами`);
      const aside = Math.hypot(Math.max(Math.abs(a.x - 476) - a.w, 0), Math.max(Math.abs(a.y - 495) - a.h, 0));
      assert.ok(aside > zone.radius, `${words[i]} на колі`);
      for (const b of boxes.slice(i + 1)) assert.ok(Math.abs(a.x - b.x) >= a.w + b.w || Math.abs(a.y - b.y) >= a.h + b.h);
    });
  });
  test('той самий портрет — та сама картинка, порядок слів збережено', () => {
    assert.deepEqual(placeWords(words, zone, widthOf), placed);
    assert.deepEqual(placed.map(({ text }) => text), words);
  });
  test('навіть задовге слово не зникає', () => {
    const [word] = placeWords(['x'.repeat(200)], zone, widthOf);
    assert.ok(word && Number.isFinite(word.x) && Number.isFinite(word.y));
  });
  test('випадкові числа в межах', () => {
    const random = randomOf(7);
    assert.ok(Array.from({ length: 1000 }, () => random(-2, 5)).every((x) => x >= -2 && x < 5));
  });
  test('переважна стихія — лише одна й лише порахована', () => {
    const modalities = { cardinal: 5, fixed: 3, mutable: 2 };
    assert.equal(leadOf({ elements: { fire: 0, earth: 4, air: 1, water: 5 }, modalities }), 'water');
    assert.equal(leadOf({ elements: { fire: 4, earth: 1, air: 1, water: 4 }, modalities }), undefined);
    assert.equal(leadOf(null), undefined);
  });
});

test('назва файлу безпечна для будь-якої системи', () => {
  assert.equal(fileName('Олена', 'chart', 'pdf'), 'natal_Олена.pdf');
  assert.equal(fileName('Анна  Марія/2:?', 'chart', 'pdf'), 'natal_Анна_Марія_2.pdf');
  assert.equal(fileName('../', 'chart', 'pdf'), 'natal_chart.pdf');
});

describe('звіт для PDF', () => {
  test('містить лише ті прогнози, які відвідувач відкривав', () => {
    const { title, facts, notes, parts, svg } = report({ ...base, parts: { month: {}, year: {} } });
    assert.equal(title, 'Натальна карта: Олена');
    assert.deepEqual(facts.map(([, value]) => value), ['05.03.1990', '11:30', 'Київ, Україна', '50.4547, 30.5238', 'Europe/Kyiv (UTC+3:00)', 'Плацидус']);
    assert.deepEqual(notes, []);
    assert.deepEqual(Object.keys(parts), ['month', 'year']);
    assert.match(svg, /^<svg/);
  });
  test('без часу народження немає системи домів, але є пояснення', () => {
    const { facts, notes } = report({ ...base, person: noTime });
    assert.equal(facts.length, 5);
    assert.equal(notes.length, 1);
  });
  test('за полярним колом пояснено заміну системи домів', () => {
    const { notes } = report({ ...base, person: { ...olena, place: { lat: 69.6492, lng: 18.9553, name: 'Тромсе' } } });
    assert.ok(notes.some((note) => note.includes('Порфирі')));
  });
  test('транзити Марса на папері — лише найближчі, решту згадано рядком', () => {
    for (const person of [olena, noTime]) {
      const marsOf = (onPaper: boolean) => transits({ ...base, person }, onPaper).parts.flatMap((part) => (part.kind === 'text' ? part.sections : [])).at(-1)!;
      const [screen, paper] = [marsOf(false), marsOf(true)];
      assert.ok(paper.items.length < screen.items.length);
      assert.equal(screen.more, undefined);
      const more = paper.more!.map((x) => (typeof x === 'string' ? x : x.text)).join('');
      assert.ok(more.includes(` ${screen.items.length - paper.items.length} транзит`), more);
    }
  });
  test('файл карти: зі списками, а без часу народження — чисте коло', () => {
    assert.ok(chartFile(base).svg.includes('Олена'));
    assert.ok(chartFile({ ...base, person: noTime }).svg.length < chartFile(base).svg.length);
  });
});
