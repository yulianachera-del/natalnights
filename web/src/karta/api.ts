/** Запити до сервера: той самий запит удруге не надсилаємо, доки відкрита вкладка. */
import { useEffect, useSyncExternalStore } from 'react';
import type { Lang } from '../lib/text.ts';
import type { Answer, ApiName } from '../server/karta/api.ts';
import type { FoundPlace } from '../server/karta/places.ts';

interface Entry { data?: unknown; failed?: boolean; loading?: Promise<void> }
const LIMIT = 60;
const entries = new Map<string, Entry>();
const listeners = new Set<() => void>();
const subscribe = (listener: () => void) => {
  listeners.add(listener);
  return () => void listeners.delete(listener);
};
function put(key: string, entry: Entry) {
  entries.delete(key);
  entries.set(key, entry);
  if (entries.size > LIMIT) entries.delete(entries.keys().next().value!);
  listeners.forEach((listener) => listener());
}

export const urlOf = (name: string) => `/api/karta/${name}`;
async function post(name: ApiName, body: string): Promise<unknown> {
  const response = await fetch(urlOf(name), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body });
  if (!response.ok) throw new Error(`${name}: ${response.status}`);
  return response.json();
}
const keyOf = (name: ApiName, body: object) => `${name} ${JSON.stringify(body)}`;
function load(name: ApiName, key: string) {
  const loading = post(name, key.slice(name.length + 1)).then((data) => put(key, { data }), () => put(key, { failed: true }));
  put(key, { loading });
}

/** Відповідь на клік, а не для екрана. */
export const ask = <Name extends ApiName>(name: Name, body: object) => post(name, JSON.stringify(body)) as Promise<Answer<Name>>;

export type Reply<T> = { data?: T; failed?: boolean; retry: () => void };
/** body === null — питати ще нема про що. */
export function useAnswer<Name extends ApiName>(name: Name, body: object | null): Reply<Answer<Name>> {
  const key = body && keyOf(name, body);
  const entry = useSyncExternalStore(subscribe, () => (key ? entries.get(key) : undefined), () => undefined);
  useEffect(() => {
    if (key && !entry) load(name, key);
  }, [name, key, entry]);
  return { data: entry?.data as Answer<Name> | undefined, failed: entry?.failed, retry: () => { if (key) load(name, key); } };
}
/** Відповідь, яку вже пораховано на іншому екрані. */
export const useReady = <Name extends ApiName>(name: Name, body: object | null) =>
  useSyncExternalStore(subscribe, () => (body ? entries.get(keyOf(name, body))?.data : undefined), () => undefined) as Answer<Name> | undefined;

export async function findPlaces(query: string, lang: Lang, signal?: AbortSignal): Promise<FoundPlace[]> {
  const response = await fetch(`${urlOf('places')}?${new URLSearchParams({ q: query, lang })}`, { signal });
  if (!response.ok) throw new Error(`places: ${response.status}`);
  return response.json() as Promise<FoundPlace[]>;
}
