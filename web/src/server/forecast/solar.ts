/** Соляр: карта миті, коли Сонце щороку повертається на своє місце в карті народження. */
import { DAY_MS } from '../../lib/dates.ts';
import { angleDiff, norm360 } from '../../lib/zodiac.ts';
import { type HouseSystem, position } from '../ephemeris.ts';
import { type Aspect, PREDICTIVE, aspectsBetween } from '../natal/aspects.ts';
import { type Chart, type ChartKey, buildChart } from '../natal/chart.ts';
import { CORE, type CorePoint, type NatalView, type Nature, natalView, natureOf } from '../reading/facts.ts';

export const SOLAR_POINTS = ['moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn', 'ascendant', 'medium_coeli'] as const;
export type SolarPoint = (typeof SOLAR_POINTS)[number];
/** Середня швидкість Сонця, градусів за добу. */
const SUN_SPEED = 360 / 365.2422;

/** Уточнює мить, коли Сонце стоїть на цій довготі, від приблизної. */
function sunAt(longitude: number, utc: number): number {
  for (let i = 0; i < 6; i++) {
    const sun = position('sun', utc);
    utc -= (angleDiff(sun.longitude, longitude) / sun.speed) * DAY_MS;
  }
  return utc;
}

/** Останнє повернення Сонця не пізніше кінця дня date і наступне після нього. */
export function solarReturns(sun: number, date: string): [current: number, next: number] {
  const end = Date.parse(`${date}T23:59:00Z`);
  const current = sunAt(sun, end - (norm360(position('sun', end).longitude - sun) / SUN_SPEED) * DAY_MS);
  return [current, sunAt(sun, current + 365.2422 * DAY_MS)];
}

export interface SolarAspect extends Aspect { a: SolarPoint; b: CorePoint; nature: Nature }
/** Аспекти планет і кутів соляра до карти народження, від найточнішого. */
export function aspectsToNatal(solar: Chart, natal: NatalView): SolarAspect[] {
  return aspectsBetween(solar, natal, { firstKeys: SOLAR_POINTS, secondKeys: CORE as readonly ChartKey[], firstFixed: true, secondFixed: true, orbs: PREDICTIVE })
    .map((x) => ({ ...x, nature: natureOf(x.aspect) }) as SolarAspect).sort((x, y) => x.orb - y.orb);
}

export interface SolarPlace { name: string; lat: number; lng: number; zone: string }
export function solarChart(natal: Chart, date: string, { lat, lng }: Pick<SolarPlace, 'lat' | 'lng'>, houseSystem: HouseSystem = natal.houseSystem) {
  const [start, end] = solarReturns(natal.points.sun.longitude, date);
  const chart = buildChart(start, lat, lng, houseSystem);
  const view = natalView(natal);
  return { chart, view: natalView(chart), natal: view, start, end, aspects: aspectsToNatal(chart, view) };
}
export type SolarYear = ReturnType<typeof solarChart>;
