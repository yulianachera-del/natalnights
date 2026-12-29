/** Прихований браузер: робить PDF або знімок із готової сторінки без скриптів. */
import { spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { delimiter, join } from 'node:path';
import { pathToFileURL } from 'node:url';

export class NoBrowser extends Error {}
export class Busy extends Error {}

const { env, platform } = process;
const TIMEOUT = 60_000;
/** Кожен браузер займає сотні мегабайтів пам'яті, тож PDF робимо по одному, а решта чекає в черзі. */
const MAX_WAITING = 6;
const INSTALLED = {
  win32: [env['ProgramFiles(x86)'], env.ProgramFiles, env.LOCALAPPDATA].filter((x) => x !== undefined).flatMap((folder) => ['Microsoft\\Edge\\Application\\msedge.exe', 'Google\\Chrome\\Application\\chrome.exe'].map((file) => join(folder, file))),
  darwin: ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge'],
}[platform as string] ?? [];
const COMMANDS = ['chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable', 'microsoft-edge'];

/** Власний шлях задає змінна NATAL_BROWSER. */
function findBrowser(): string {
  const inPath = (env.PATH ?? '').split(delimiter).flatMap((folder) => COMMANDS.map((command) => join(folder, command)));
  const found = [...(env.NATAL_BROWSER ? [env.NATAL_BROWSER] : [...INSTALLED, ...inPath])].find((path) => existsSync(path));
  if (!found) throw new NoBrowser('Для PDF потрібен Chromium, Google Chrome або Microsoft Edge');
  return found;
}
/** У контейнері браузерові бракує прав на власну пісочницю й спільної пам'яті; відкриває він лише складені тут сторінки. */
const FLAGS = [
  '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--disable-sync', '--disable-background-networking', '--disable-component-update',
  ...(platform === 'linux' ? ['--disable-dev-shm-usage'] : []),
  ...(env.NATAL_NO_SANDBOX === '1' || process.getuid?.() === 0 ? ['--no-sandbox'] : []),
];

function run(command: string, args: string[]): Promise<void> {
  return new Promise((resolve, reject) => {
    let errors = '';
    const child = spawn(command, args, { stdio: ['ignore', 'ignore', 'pipe'], timeout: TIMEOUT, killSignal: 'SIGKILL' });
    child.stderr.on('data', (chunk: Buffer) => { errors = `${errors}${chunk}`.slice(-500); });
    child.on('error', reject);
    child.on('exit', (code, signal) => (code === 0 ? resolve() : reject(new Error(`Браузер завершився: ${signal ?? code}. ${errors}`))));
  });
}
async function render(html: string, flags: string[], result: '--print-to-pdf' | '--screenshot'): Promise<Buffer> {
  const browser = findBrowser();
  const folder = await mkdtemp(join(tmpdir(), 'natal-'));
  try {
    const [page, file] = [join(folder, 'page.html'), join(folder, result === '--screenshot' ? 'result.png' : 'result.pdf')];
    await writeFile(page, html);
    await run(browser, [...FLAGS, ...flags, `--user-data-dir=${join(folder, 'profile')}`, `${result}=${file}`, pathToFileURL(page).href]);
    return await readFile(file);
  } finally {
    await rm(folder, { recursive: true, force: true, maxRetries: 3 }).catch(() => {});
  }
}

let last: Promise<unknown> = Promise.resolve();
let waiting = 0;
export async function htmlToPdf(html: string): Promise<Buffer> {
  if (waiting >= MAX_WAITING) throw new Busy('Забагато PDF водночас');
  waiting += 1;
  const mine = last.then(() => render(html, ['--no-pdf-header-footer'], '--print-to-pdf'));
  last = mine.catch(() => {});
  try {
    return await mine;
  } finally {
    waiting -= 1;
  }
}
/** Знімок сторінки точно такого розміру, PNG. */
export const htmlToPng = (html: string, width: number, height: number) =>
  render(html, ['--hide-scrollbars', '--force-device-scale-factor=1', `--window-size=${width},${height}`], '--screenshot');
