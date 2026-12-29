/**
 * Картинки прев'ю посилань 1200×630: одна на весь сайт і по одній на калькулятор, кожною мовою.
 * Запуск із папки web, коли змінилися назви чи вигляд:  node tools/og.ts
 * Адреса сайту на картинках — лише якщо задано ZIRNYK_SITE_URL. Потрібен Chromium, Chrome або Edge.
 */
import { readFile, writeFile } from 'node:fs/promises';
import sharp from 'sharp';
import { escapeHtml as e } from '../src/lib/html.ts';
import { LANGS } from '../src/lib/text.ts';
import { type Texts, texts } from '../src/lib/texts.ts';
import { htmlToPng } from '../src/server/browser.ts';

const [WIDTH, HEIGHT] = [1200, 630];
const root = new URL('../', import.meta.url);
const uri = async (path: string, type: string) => `data:${type};base64,${(await readFile(new URL(path, root))).toString('base64')}`;
const siteCss = await readFile(new URL('src/styles/site.css', root), 'utf8');
const FONTS = (await Promise.all((siteCss.match(/@font-face \{[^}]*\}/g) ?? []).map(async (rule) => {
  const file = rule.match(/url\("\.\.\/(.+?)"\)/)![1]!;
  return rule.replace(`../${file}`, await uri(`src/${file}`, 'font/woff2'));
}))).join('\n');
const [sky, stars] = await Promise.all([uri('public/assets/sky/sky-dark.webp', 'image/webp'), uri('public/assets/sky/stars-dark.png', 'image/png')]);
const ART = { arch: await uri('tools/og/arch.jpg', 'image/jpeg'), bow: await uri('tools/og/bow.jpg', 'image/jpeg') };
const HOST = process.env.ZIRNYK_SITE_URL?.replace(/^\w+:\/\//, '').replace(/\/$/, '') ?? '';

const CSS = `
${FONTS}
html, body { margin: 0; width: ${WIDTH}px; height: ${HEIGHT}px; overflow: hidden; }
body { position: relative; color: #f4efe6; font-family: "IBM Plex Sans", Arial, sans-serif; background: #0d1117 url("${sky}") center / cover; }
body::before { content: ""; position: absolute; inset: 0; background: url("${stars}") 0 0 / 720px; opacity: .75; }
body::after { content: ""; position: absolute; inset: 0; background: radial-gradient(70% 90% at 0% 100%, rgba(240,185,85,.16), transparent 60%), linear-gradient(90deg, rgba(9,12,18,.72) 0%, rgba(9,12,18,.35) 55%, transparent 75%); }
.left { position: absolute; z-index: 1; left: 72px; top: 60px; width: 560px; height: 510px; display: flex; flex-direction: column; }
.brand { display: flex; align-items: center; gap: 16px; color: #f2b84b; }
.brand svg { width: 48px; height: 48px; }
.name { font: 25px "IBM Plex Mono", monospace; letter-spacing: .3em; }
.tagline { margin-top: 3px; color: #aeb7c4; font-size: 16px; letter-spacing: .14em; text-transform: uppercase; }
.middle { margin: auto 0; }
.kicker { margin-bottom: 14px; color: #f2b84b; font: 18px "IBM Plex Mono", monospace; letter-spacing: .3em; text-transform: uppercase; }
h1 { margin: 0; font-weight: 700; line-height: 1.08; letter-spacing: -.01em; text-wrap: balance; text-shadow: 0 2px 18px rgba(0,0,0,.5); }
.line { margin-top: 18px; color: #d6dbe2; font-size: 25px; line-height: 1.35; text-wrap: balance; }
.foot { display: flex; align-items: center; gap: 22px; }
.button { padding: 12px 26px; border-radius: 999px; background: #f2b84b; color: #14181e; font-size: 21px; font-weight: 600; }
.host { color: #aeb7c4; font: 19px "IBM Plex Mono", monospace; letter-spacing: .06em; }
.arch { position: absolute; z-index: 1; right: 72px; top: 48px; width: 420px; height: 534px; overflow: hidden; border: 2px solid #c79a55; border-radius: 210px 210px 18px 18px; outline: 1.5px solid rgba(199,154,85,.45); outline-offset: 7px; box-shadow: 0 18px 50px rgba(0,0,0,.55); }
.arch img { display: block; width: 100%; height: 100%; object-fit: cover; }`;
const LOGO = (await readFile(new URL('src/components/Logo.astro', root), 'utf8')).match(/<svg[^]*<\/svg>/)![0];

interface Card { file: string; title: string; line: string; art: keyof typeof ART; kicker?: string }
const cardsOf = ({ seo, og, home }: Texts): Card[] => [
  { file: home ? `${home}-site` : 'site', title: seo.INDEX.h1, line: og.siteLine, art: 'arch' as const },
  ...Object.values(seo.CALCS).map(({ slug, h1 }) => ({ file: slug.replace('/', '-'), title: h1, line: og.calcLine, art: 'bow' as const, kicker: og.kicker })),
  ...seo.ANGLES.map(({ slug, h1 }) => ({ file: slug.replace('/', '-'), title: h1, line: og.calcLine, art: 'arch' as const, kicker: og.kicker })),
];

function pageOf({ title, line, art, kicker }: Card, { seo, og, lang }: Texts): string {
  const size = title.length <= 22 ? 60 : title.length <= 30 ? 52 : 46;
  return `<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>${CSS}</style>
<div class="left"><div class="brand">${LOGO}<div><div class="name">${e(seo.SITE_NAME)}</div><div class="tagline">${e(og.tagline)}</div></div></div>
<div class="middle">${kicker ? `<div class="kicker">${e(kicker)}</div>` : ''}<h1 style="font-size: ${size}px">${e(title)}</h1><div class="line">${e(line)}</div></div>
<div class="foot"><div class="button">${e(og.button)}</div>${HOST && `<div class="host">${e(HOST)}</div>`}</div></div>
<div class="arch"><img src="${ART[art]}" alt=""></div></html>`;
}

const folder = process.argv[2] ?? new URL('src/assets/og/', root).pathname;
for (const { code } of LANGS) {
  const t = texts(code);
  for (const card of cardsOf(t)) {
    const png = await htmlToPng(pageOf(card, t), WIDTH, HEIGHT);
    await writeFile(`${folder}/${card.file}.jpg`, await sharp(png).jpeg({ quality: 88, progressive: true, mozjpeg: true }).toBuffer());
    console.log(card.file);
  }
}
