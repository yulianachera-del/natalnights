/** Мови, знаки, доми й підставляння слів: те, що потрібно і сторінкам, і скриптам у браузері. */
export type Lang = 'uk' | 'en';
export const LANGS = [
  { code: 'uk', short: 'UA', name: 'Українська' },
  { code: 'en', short: 'EN', name: 'English' },
] as const;

export const SIGNS = ['Ari', 'Tau', 'Gem', 'Can', 'Leo', 'Vir', 'Lib', 'Sco', 'Sag', 'Cap', 'Aqu', 'Pis'] as const;
export type Sign = (typeof SIGNS)[number];
export const HOUSES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] as const;
export type House = (typeof HOUSES)[number];

/** Підставляє значення в шаблон: fill('{name} у {n}-му домі', { name, n }). */
export function fill(template: string, values: Record<string, string | number>): string {
  return template.replace(/\{(\w+)\}/g, (whole, key: string) => (key in values ? String(values[key]) : whole));
}

/** Перша літера велика. */
export const cap = (text: string) => text.slice(0, 1).toUpperCase() + text.slice(1);
