/** Дані, які браузер зберігає між візитами. Інша вкладка змінила їх — оновлюється й ця. */
import { useSyncExternalStore } from 'react';

const PREFIX = 'natalnights:';
export const readJson = (key: string): unknown => {
  try { return JSON.parse(localStorage.getItem(key) ?? 'null'); } catch { return null; }
};
/** Приватний режим чи переповнене сховище: дані діють, доки відкрита вкладка. */
export function canStore(): boolean {
  try {
    localStorage.setItem(`${PREFIX}?`, '');
    localStorage.removeItem(`${PREFIX}?`);
    return true;
  } catch { return false; }
}

export interface Stored<T> { get(): T; set(next: T): void; use(): T; isSaved(): boolean }
/** shape відсіює пошкоджене й доповнює те, чого бракує; empty — значення для сервера й нового відвідувача. */
export function stored<T>(name: string, empty: T, shape: (raw: unknown) => T): Stored<T> {
  const key = PREFIX + name;
  const listeners = new Set<() => void>();
  let value: T | undefined;
  const load = () => {
    const raw = readJson(key);
    return raw === null ? empty : shape(raw);
  };
  const get = () => (value ??= load());
  const onStorage = (event: StorageEvent) => {
    if (event.key !== key && event.key !== null) return;
    value = load();
    listeners.forEach((listener) => listener());
  };
  const subscribe = (listener: () => void) => {
    if (!listeners.size) addEventListener('storage', onStorage);
    listeners.add(listener);
    return () => {
      listeners.delete(listener);
      if (!listeners.size) removeEventListener('storage', onStorage);
    };
  };
  return {
    get,
    set(next) {
      value = next;
      try { localStorage.setItem(key, JSON.stringify(next)); } catch { /* лишається в пам'яті вкладки */ }
      listeners.forEach((listener) => listener());
    },
    use: () => useSyncExternalStore(subscribe, get, () => empty),
    isSaved: () => readJson(key) !== null,
  };
}
