import assert from 'node:assert/strict';
import { test } from 'node:test';
import { ROWS, placeTokens } from '../src/disk/disk.ts';
import { DAY_MS } from '../src/lib/dates.ts';
import { lightLongitude } from '../src/lib/ephemeris-light.ts';
import { PLANETS, norm360 } from '../src/lib/zodiac.ts';

for (const [screen, size] of [['комп’ютер', 0.047], ['телефон', 0.058]] as const) {
  test(`Планети на крузі не заходять у чужий знак і не закривають одна одну: ${screen}`, () => {
    for (let utc = Date.UTC(1900, 0, 1, 10); utc < Date.UTC(2100, 0, 1); utc += 5 * DAY_MS) {
      const day = new Date(utc).toISOString().slice(0, 10);
      const tokens = placeTokens(PLANETS.map((id) => ({ id, longitude: lightLongitude(id, utc) })), size);
      const places = tokens.map((p) => {
        assert.equal(Math.floor(norm360(p.shown) / 30), Math.floor(p.longitude / 30), `${day} ${p.id}`);
        const a = (p.shown * Math.PI) / 180;
        return [Math.cos(a) * ROWS[p.level]!, Math.sin(a) * ROWS[p.level]!] as const;
      });
      places.forEach(([x, y], i) => places.slice(i + 1).forEach(([u, v]) => {
        assert.ok(Math.hypot(x - u, y - v) > 2 * size * 0.95, `${day}: ${tokens[i]!.id} закрито`);
      }));
    }
  });
}
