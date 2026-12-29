import type { Planet } from './zodiac.ts';

export interface SkyPoint { id: Planet; longitude: number; retrograde: boolean }
/** Небо одного дня опівдні за Києвом — відповідь /api/sky. */
export interface SkyDay { date: string; utc: string; points: SkyPoint[] }
