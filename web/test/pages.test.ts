import assert from 'node:assert/strict';
import { test } from 'node:test';
import { LANGS, texts } from '../src/lib/texts.ts';
import { allPages, href, pageName, parents } from '../src/server/pages.ts';
import { CALENDAR_YEARS } from '../src/server/settings.ts';

/** Сторінок однією мовою, крім річних календарів; щороку додається чотири. */
const PAGES_WITHOUT_YEARS = 341;
const CALENDARS_A_YEAR = 4;
const pages = allPages();
const address = ({ lang, page }: (typeof pages)[number]) => href(texts(lang), page);

test('Адреси сторінок не повторюються, і кожна має назву', () => {
  const all = pages.map(address);
  assert.equal(new Set(all).size, all.length);
  assert.equal(all.length, 2 * (PAGES_WITHOUT_YEARS + CALENDARS_A_YEAR * CALENDAR_YEARS.length));
  for (const { lang, page } of pages) assert.ok(pageName(texts(lang), page), JSON.stringify(page));
});

test('Кожна сторінка є обома мовами, а її розділи існують', () => {
  const all = new Set(pages.map(address));
  for (const { page } of pages) {
    for (const { code } of LANGS) {
      assert.ok(all.has(href(texts(code), page)), `${code}: ${JSON.stringify(page)}`);
      for (const parent of parents(page)) assert.ok(all.has(href(texts(code), parent)));
    }
  }
});
