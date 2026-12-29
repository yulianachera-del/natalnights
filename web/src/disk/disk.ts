/**
 * «Диск»: паперовий круг неба. По ободу — дні року, червона стрілка Сонця показує день; коло крутять, і день міняється.
 * Чистий canvas без залежностей: React (components/SkyDisk.tsx) лише дає місце й отримує дату. Замінити вигляд круга —
 * це замінити цей файл, залишивши mountDisk і DiskHandle.
 */
import {
  DAY_MS, FIRST_DATE, LAST_DATE, MONTHS, addDays, clampDate, dateParts, kyivDate, kyivNoon,
} from '../lib/dates.ts';
import { lightLongitude, sunLongitude } from '../lib/ephemeris-light.ts';
import { PLANETS, angleDiff, norm360, type Planet } from '../lib/zodiac.ts';
import { PLANET_PATH, SIGN_PATH } from './glyphs.ts';

export interface DiskHandle { setDate(date: string): void; destroy(): void }

const COLOR = {
  ink: '#1C1B33', night: '#14234F', star: '#FFE7A8', red: '#CE3B22', redAlt: '#DC5136', paper: '#FFF8E6',
  ochre: '#F1B52F', moon: '#DCE7EE', planet: '#F5EBCF', thread: '#9FB0DC', muted: '#6B5F45',
};
const RAD = Math.PI / 180;
/** Овен починається ліворуч, знаки йдуть проти годинникової стрілки — як на картах. */
const SPIN = 180;
const SUN_DEGREES_PER_DAY = 0.9856;
const TOUCH_SLOP = 12;
const FIRST = kyivNoon(FIRST_DATE);
const LAST = kyivNoon(LAST_DATE);
const FONT = '"Bona Nova", Georgia, serif';

type XY = [number, number];
interface RimDay { longitude: number; day: number; month: number }

/** Легка паперова зернистість поверх круга. */
function paperGrain(): HTMLCanvasElement {
  const tile = document.createElement('canvas');
  tile.width = tile.height = 160;
  const ctx = tile.getContext('2d')!;
  const image = ctx.createImageData(160, 160);
  let seed = 7;
  for (let i = 0; i < image.data.length; i += 4) {
    seed = (seed * 16807) % 2147483647;
    const v = seed % 256;
    image.data.fill(v > 128 ? 255 : 0, i, i + 3);
    image.data[i + 3] = Math.abs(v - 128) * 0.13;
  }
  ctx.putImageData(image, 0, 0);
  return tile;
}

function rimDays(year: number): RimDay[] {
  const days: RimDay[] = [];
  for (let utc = Date.UTC(year, 0, 1, 10); new Date(utc).getUTCFullYear() === year; utc += DAY_MS) {
    const d = new Date(utc);
    days.push({ longitude: sunLongitude(utc), day: d.getUTCDate(), month: d.getUTCMonth() });
  }
  return days;
}

interface Token { id: Planet; longitude: number; shown: number; level: number }
/** Два ряди для планет: зовнішній і внутрішній, у частках радіуса. */
export const ROWS = [0.835, 0.723];

/**
 * Планети, що стоять поруч, розходяться по двох рядах, а в одному ряду — розсуваються, щоб не закривати одна одну.
 * Нитка від кожної веде до її справжнього місця на колі. За межу свого знаку планета не виходить.
 */
export function placeTokens(points: { id: Planet; longitude: number }[], size: number): Token[] {
  const sorted = [...points].sort((a, b) => a.longitude - b.longitude);
  const room = (level: number) => (2.15 * size) / ROWS[level]! / RAD;     // ширина жетона в градусах
  let start = 0;
  let widest = 0;
  sorted.forEach((p, i) => {
    const space = norm360(sorted[(i + 1) % sorted.length]!.longitude - p.longitude);
    if (space > widest) { widest = space; start = i + 1; }
  });
  const tokens: Token[] = [];
  for (let i = 0; i < sorted.length; i++) {
    const p = sorted[(start + i) % sorted.length]!;
    const before = tokens[i - 1];
    const close = before && norm360(p.longitude - before.longitude) < room(0) * 1.2;
    tokens.push({ ...p, shown: p.longitude, level: close ? 1 - before.level : 0 });
  }
  const insideSign = (p: Token) => {
    const start = p.longitude - (p.longitude % 30);
    p.shown = Math.min(start + 29.99, Math.max(start, p.shown));
  };
  for (let pass = 0; pass < 40; pass++) {
    for (let i = 0; i < tokens.length; i++) {
      for (let j = i + 1; j < tokens.length; j++) {
        const [a, b] = [tokens[i]!, tokens[j]!];
        const overlap = room(a.level) - angleDiff(b.shown, a.shown);
        if (a.level !== b.level || overlap <= 0 || angleDiff(b.shown, a.shown) < -room(a.level)) continue;
        a.shown -= overlap / 2;
        b.shown += overlap / 2;
        insideSign(a);
        insideSign(b);
      }
    }
  }
  return tokens;
}

export function mountDisk(canvas: HTMLCanvasElement, date: string, onDate: (date: string) => void): DiskHandle {
  const listeners = new AbortController();
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const grain = paperGrain();
  const glyphs = new Map<string, Path2D>();
  let shown = date;                       // день, про який востаннє сказано назовні
  let time = kyivNoon(date);              // мить, яку зараз показує круг
  let goal: number | null = null;         // куди круг доїжджає сам
  let speed = 0;                          // інерція після кидка, діб за кадр
  let grabbed: { pointer: number; at: XY; start: XY; from: string; turning: boolean } | null = null;
  let rim: { year: number; days: RimDay[] } = { year: 0, days: [] };
  let center: XY = [0, 0];
  let radius = 1;
  let frame = 0;

  const wake = () => { if (!listeners.signal.aborted) frame ||= requestAnimationFrame(tick); };

  function moveTo(utc: number) {
    time = Math.min(LAST, Math.max(FIRST, utc));
    const now = kyivDate(time);
    if (now !== shown) { shown = now; onDate(now); }
  }

  /** Один крок руху. true — рух ще триває. */
  function step(): boolean {
    if (grabbed) return false;
    if (goal === null && Math.abs(speed) > 0.05) {
      speed *= 0.93;
      moveTo(time + speed * DAY_MS);
      return true;
    }
    goal ??= kyivNoon(kyivDate(time));    // спинившись, круг стає на полудень дня
    const left = goal - time;
    if (calm.matches || Math.abs(left) < DAY_MS * 0.02) { moveTo(goal); return false; }
    moveTo(time + Math.sign(left) * Math.min(Math.abs(left), Math.max(Math.abs(left) * 0.085, DAY_MS * 0.06)));
    return true;
  }

  function tick() {
    frame = 0;
    const moving = step();
    draw();
    if (moving) wake();
  }

  function draw() {
    const width = canvas.clientWidth;
    const height = canvas.clientHeight;
    if (!width || !height) return;
    const density = Math.min(2, Math.max(1, devicePixelRatio));
    if (canvas.width !== Math.round(width * density) || canvas.height !== Math.round(height * density)) {
      canvas.width = Math.round(width * density);
      canvas.height = Math.round(height * density);
    }
    const ctx = canvas.getContext('2d')!;
    ctx.setTransform(density, 0, 0, density, 0, 0);
    ctx.clearRect(0, 0, width, height);
    const [cx, cy] = center = [width / 2, height / 2];
    const R = radius = Math.min(width, height) * 0.472;
    const small = R < 230;

    const at = (longitude: number, r: number): XY => {
      const a = (longitude + SPIN) * RAD;
      return [cx + Math.cos(a) * r * R, cy - Math.sin(a) * r * R];
    };
    const line = (from: XY, to: XY, color: string, w: number) => {
      ctx.strokeStyle = color;
      ctx.lineWidth = w;
      ctx.beginPath();
      ctx.moveTo(...from);
      ctx.lineTo(...to);
      ctx.stroke();
    };
    const withShadow = (blur: number, drop: number, paint: () => void) => {
      ctx.save();
      ctx.shadowColor = 'rgba(4, 10, 34, .5)';
      ctx.shadowBlur = R * blur * density;
      ctx.shadowOffsetY = R * drop * density;
      paint();
      ctx.restore();
    };
    const sheet = (r: number, color: string) => withShadow(0.04, 0.016, () => {
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.arc(cx, cy, r * R, 0, 2 * Math.PI);
      ctx.fill();
    });
    const glyph = (path: string, [x, y]: XY, size: number, color: string, w: number, turn = 0) => {
      if (!glyphs.has(path)) glyphs.set(path, new Path2D(path));
      const k = size / 100;
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(turn);
      ctx.scale(k, k);
      ctx.translate(-50, -50);
      ctx.lineWidth = w / k;
      ctx.lineCap = ctx.lineJoin = 'round';
      ctx.strokeStyle = color;
      ctx.stroke(glyphs.get(path)!);
      ctx.restore();
    };
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    const alongRim = (text: string, longitude: number, r: number, size: number) => {
      ctx.font = `700 ${size}px ${FONT}`;
      ctx.fillStyle = COLOR.ink;
      const widths = [...text].map((letter) => ctx.measureText(letter).width);
      const degrees = (px: number) => px / (r * R) / RAD;
      let a = longitude + degrees(widths.reduce((sum, w) => sum + w, 0) / 2);
      [...text].forEach((letter, i) => {
        a -= degrees(widths[i]! / 2);
        const [x, y] = at(a, r);
        ctx.save();
        ctx.translate(x, y);
        ctx.rotate(-(a + SPIN - 90) * RAD);
        ctx.fillText(letter, 0, 0);
        ctx.restore();
        a -= degrees(widths[i]! / 2);
      });
    };

    // обід: дні й місяці року
    const { day, month, year, weekday } = dateParts(shown);
    if (rim.year !== year) rim = { year, days: rimDays(year) };
    sheet(1, COLOR.ochre);
    for (const d of rim.days) {
      const first = d.day === 1;
      line(at(d.longitude, 0.898), at(d.longitude, first ? 0.99 : d.day % 5 === 0 ? 0.926 : 0.912), COLOR.ink, first ? 2 : 1);
    }
    MONTHS.forEach((name, i) => {
      const middle = rim.days.find((d) => d.month === i && d.day === 16)!;
      alongRim(name, middle.longitude, 0.956, R * (small ? 0.068 : 0.054));
    });

    // небо
    sheet(0.89, COLOR.night);
    ctx.fillStyle = COLOR.star;
    for (let i = 0; i < 90; i++) {
      const [x, y] = at(i * 137.5 + 3 * (i % 7), 0.68 + 0.2 * ((i * 0.618) % 1));
      const size = i % 9 ? 1.4 : 2.4;
      ctx.globalAlpha = 0.25 + 0.5 * ((i * 0.37) % 1);
      ctx.fillRect(x, y, size, size);
    }
    ctx.globalAlpha = 1;

    // зодіак
    sheet(0.665, COLOR.red);
    SIGN_PATH.forEach((path, sign) => {
      const start = -(sign * 30 + SPIN) * RAD;
      if (sign % 2) {
        ctx.fillStyle = COLOR.redAlt;
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.arc(cx, cy, 0.665 * R, start, start - 30 * RAD, true);
        ctx.fill();
      }
      const middle = sign * 30 + 15;
      glyph(path, at(middle, 0.588), R * 0.105, COLOR.paper, R * 0.0105, -(middle + SPIN - 90) * RAD);
    });

    // середина: день, який показує стрілка
    sheet(0.51, COLOR.paper);
    const put = (text: string, y: number, size: number, weight: number, color: string) => {
      ctx.font = `${weight} ${R * size}px ${FONT}`;
      ctx.fillStyle = color;
      ctx.fillText(text, cx, cy + y * R);
    };
    put(weekday, -0.365, 0.072, 400, COLOR.muted);
    put(String(day), -0.145, 0.4, 700, COLOR.ink);
    put(month, 0.185, 0.125, 700, COLOR.ink);
    put(String(year), 0.31, 0.09, 400, COLOR.ink);

    // стрілка Сонця
    const sun = lightLongitude('sun', time);
    line(at(sun, 0.51), at(sun, 0.995), COLOR.red, R * 0.012);
    ctx.fillStyle = COLOR.red;
    ctx.beginPath();
    ctx.arc(...at(sun, 1), R * 0.022, 0, 2 * Math.PI);
    ctx.fill();

    // планети
    const relative = small ? 0.058 : 0.047;
    const size = R * relative;
    const sky = placeTokens(PLANETS.map((id) => ({ id, longitude: lightLongitude(id, time) })), relative)
      .map((p) => ({ ...p, at: at(p.shown, ROWS[p.level]!) }));
    for (const p of sky) if (p.id !== 'sun') line(at(p.longitude, 0.668), p.at, COLOR.thread, 1.2);
    for (const p of sky) {
      const r = p.id === 'sun' ? size * 1.12 : size;
      withShadow(0.02, 0.009, () => {
        ctx.fillStyle = p.id === 'sun' ? COLOR.ochre : p.id === 'moon' ? COLOR.moon : COLOR.planet;
        ctx.beginPath();
        if (p.id === 'sun') {
          for (let i = 0; i <= 32; i++) {
            const a = (i / 16) * Math.PI;
            const ray = r * (i % 2 ? 1.02 : 1.26);
            ctx.lineTo(p.at[0] + Math.cos(a) * ray, p.at[1] + Math.sin(a) * ray);
          }
        } else ctx.arc(...p.at, r, 0, 2 * Math.PI);
        ctx.fill();
      });
      glyph(PLANET_PATH[p.id], p.at, r * 1.12, COLOR.ink, Math.max(1.5, r * 0.12));
    }

    ctx.save();
    ctx.globalAlpha = 0.75;
    ctx.beginPath();
    ctx.arc(cx, cy, R, 0, 2 * Math.PI);
    ctx.clip();
    ctx.fillStyle = ctx.createPattern(grain, 'repeat')!;
    ctx.fillRect(0, 0, width, height);
    ctx.restore();
  }

  const pointAt = (e: PointerEvent): XY => {
    const box = canvas.getBoundingClientRect();
    return [e.clientX - box.left - center[0], e.clientY - box.top - center[1]];
  };
  const inside = ([x, y]: XY) => Math.hypot(x, y) < radius * 1.04;
  const angle = ([x, y]: XY) => Math.atan2(-y, x) / RAD;

  const on = <K extends keyof HTMLElementEventMap>(type: K, handler: (e: HTMLElementEventMap[K]) => void) =>
    canvas.addEventListener(type, handler, { signal: listeners.signal });

  on('pointerdown', (e) => {
    const at = pointAt(e);
    if (e.button !== 0 || !inside(at)) return;
    // палець міг прийти прогорнути сторінку: коло рушає лише після помітного руху
    grabbed = { pointer: e.pointerId, at, start: at, from: shown, turning: e.pointerType !== 'touch' };
    goal = null;
    speed = 0;
    canvas.setPointerCapture(e.pointerId);
    canvas.style.cursor = 'grabbing';
  });
  on('pointermove', (e) => {
    const at = pointAt(e);
    if (!grabbed) { canvas.style.cursor = inside(at) ? 'grab' : ''; return; }
    if (e.pointerId !== grabbed.pointer) return;
    if (!grabbed.turning) {
      if (Math.hypot(at[0] - grabbed.start[0], at[1] - grabbed.start[1]) < TOUCH_SLOP) return;
      grabbed.turning = true;
      grabbed.at = at;
    }
    // біля самого центра найменший рух дав би великий кут
    if (Math.hypot(...at) < radius * 0.12) { grabbed.at = at; speed = 0; return; }
    speed = angleDiff(angle(at), angle(grabbed.at)) / SUN_DEGREES_PER_DAY;
    grabbed.at = at;
    moveTo(time + speed * DAY_MS);
    wake();
  });
  const release = (e: PointerEvent) => {
    if (e.pointerId !== grabbed?.pointer) return;
    const { from } = grabbed;
    grabbed = null;
    canvas.style.cursor = 'grab';
    if (calm.matches) speed = 0;
    if (e.type === 'pointercancel') {      // браузер забрав рух собі — це була прокрутка сторінки
      speed = 0;
      goal = kyivNoon(from);
    }
    wake();
  };
  on('pointerup', release);
  on('pointercancel', release);

  const setDate = (next: string) => {
    if (next === shown && goal === null && !speed) return;
    speed = 0;
    goal = kyivNoon(next);
    // далека дата — стрибок, а не довгий політ крізь роки
    if (Math.abs(goal - time) > 400 * DAY_MS) moveTo(goal - Math.sign(goal - time) * 40 * DAY_MS);
    wake();
  };
  on('keydown', (e) => {
    const days = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 30, PageDown: -30 }[e.key];
    if (!days) return;
    e.preventDefault();
    setDate(clampDate(addDays(goal === null ? shown : kyivDate(goal), days)));
  });

  const resize = new ResizeObserver(wake);
  resize.observe(canvas);
  void Promise.all([400, 700].map((w) => document.fonts.load(`${w} 20px "Bona Nova"`, 'січень 29'))).then(wake, wake);

  return {
    setDate,
    destroy() {
      listeners.abort();
      resize.disconnect();
      cancelAnimationFrame(frame);
    },
  };
}
