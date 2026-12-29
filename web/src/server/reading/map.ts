/** Дрібні перетворення таблиць текстів. */
export const mapValues = <K extends string | number, A, B>(table: Record<K, A>, change: (value: A, key: K) => B) =>
  Object.fromEntries(Object.entries<A>(table).map(([k, v]) => [k, change(v, k as K)])) as Record<K, B>;

export const lowerKeys = <A>(table: Record<string, A>): Record<string, A> =>
  Object.fromEntries(Object.entries(table).map(([k, v]) => [k.toLowerCase(), v]));

export const lowerFirst = (text: string) => text.slice(0, 1).toLowerCase() + text.slice(1);
export const unique = <T>(items: Iterable<T>): T[] => [...new Set(items)];
/** «а, б і в»: останній елемент після сполучника. */
export const joinLast = (parts: string[], last: string) =>
  parts.length < 2 ? (parts[0] ?? '') : parts.slice(0, -1).join(', ') + last + parts.at(-1);
