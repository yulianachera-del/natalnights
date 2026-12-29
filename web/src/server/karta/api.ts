/** Усе, про що екрани карти питають сервер: POST /api/karta/<назва>. */
import { chartData, chartFile } from './chart.ts';
import { month, progressions, retro, solar, transits, year } from './forecasts.ts';
import { moment } from './moment.ts';
import { sky, today } from './sky.ts';
import { synastry } from './synastry.ts';

export const HANDLERS = { moment, chart: chartData, svg: chartFile, transits, month, retro, year, solar, progressions, synastry, sky, today };
export type Handlers = typeof HANDLERS;
export type ApiName = keyof Handlers;
export type Answer<Name extends ApiName> = ReturnType<Handlers[Name]>;
export const isApiName = (name: string | undefined): name is ApiName => !!name && Object.hasOwn(HANDLERS, name);
