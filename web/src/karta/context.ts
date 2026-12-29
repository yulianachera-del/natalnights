/** Спільне для всіх екранів: слова сайту, відкрита карта, дата прогнозів і перехід між кроками. */
import { createContext, useContext } from 'react';
import type { BirthPlace } from '../lib/person.ts';
import type { ChartData } from '../server/karta/chart.ts';
import type { Ui } from '../server/karta/ui.ts';
import type { Target } from '../server/karta/view.ts';
import type { Go, Route } from './route.ts';
import type { Context, SavedChart } from './saved.ts';
import type { ForecastKind, Kind } from './steps.ts';

export const UiContext = createContext<Ui | null>(null);
export const useUi = () => useContext(UiContext)!;

/** Умови прогнозів: спільна дата, місто дня народження й друга людина. */
export interface Conditions { day: string; place: BirthPlace | undefined; other: string }
export interface Karta {
  chart: SavedChart;
  data: ChartData;
  route: Route;
  go: Go;
  /** Відкриває екран або пункт на ньому. */
  open: (target: Target, back?: string) => void;
  conditions: Conditions;
  change: (next: Partial<Conditions>) => void;
  /** Коротке читання замість повного. */
  short: boolean;
  setShort: (short: boolean) => void;
  /** Тіла запитів прогнозів для відкритої карти; сумісність — лише коли вибрано людину. */
  requests: Record<ForecastKind | 'today', object> & { synastry: object | null };
}
export const KartaContext = createContext<Karta | null>(null);
export const useKarta = () => useContext(KartaContext)!;

/** Друкований звіт: куди в ньому веде посилання; без адреси лишається самий текст. */
export const PrintContext = createContext<((to: Target) => string | undefined) | null>(null);

/** Чий це пункт: для зірочки «Обраного» й короткого вигляду. */
export interface Place { view: string; kind: Kind | 'reading'; context: Context; short: boolean }
export const PlaceContext = createContext<Place | null>(null);
