/** Міста з бази GeoNames (від 15 тис. жителів), пошук за будь-якою назвою і місця за координатами. */
import { find } from 'geo-tz/all';
import countries from '../../data/countries.json' with { type: 'json' };
import rows from '../../data/places.json' with { type: 'json' };
import type { Lang } from '../../lib/texts.ts';

export interface Place {
  /** Назва з бази — латиницею. */
  name: string;
  names: string[];
  /** Код країни; XX — невідома. */
  country: string;
  region: string;
  lat: number;
  lng: number;
  population: number;
  zone: string;
  /** Лише для місця за координатами: найближче місто й відстань до нього. */
  near?: { name: string; country: string; km: number };
}

let base: { place: Place; low: string[] }[] | undefined;
function cities() {
  base ??= (rows as string[]).map((row) => {
    const [names, country, region, lat, lng, population, zone] = row.split('\t') as [string, string, string, string, string, string, string];
    const list = names.split('|');
    return {
      place: { name: list[0]!, names: list, country, region, lat: Number(lat), lng: Number(lng), population: Number(population), zone },
      low: list.map((n) => n.toLowerCase()),
    };
  });
  return base;
}
export const allPlaces = (): Place[] => cities().map(({ place }) => place);

/** Спершу міста, чия назва збігається повністю, далі ті, що так починаються; більші — вище. */
export function searchPlaces(query: string, limit = 15): Place[] {
  const q = query.trim().toLowerCase();
  if (q.length < 2) return [];
  const exact: Place[] = [];
  const partial: Place[] = [];
  for (const { place, low } of cities()) {
    if (low.includes(q)) exact.push(place);
    else if (low.some((name) => name.startsWith(q))) partial.push(place);
  }
  const larger = (a: Place, b: Place) => b.population - a.population;
  return [...exact.sort(larger), ...partial.sort(larger)].slice(0, limit);
}

/** Назва для показу: кирилицею — така, як її ввели, якщо вона є серед назв міста. */
export function placeName(place: Place, lang: Lang, query = ''): string {
  const q = query.trim();
  const known = lang === 'uk' && /[\u0400-\u04FF]/.test(q) && place.names.slice(1).some((n) => n.toLowerCase() === q.toLowerCase());
  return known ? q[0]!.toUpperCase() + q.slice(1) : place.name;
}
export function countryName(code: string, lang: Lang): string {
  const { uk, en } = countries as Record<Lang, Record<string, string>>;
  return (lang === 'uk' && uk[code]) || en[code] || (lang === 'en' && code !== 'XX' ? code : '');
}
export function placeLabel(place: Place, lang: Lang, query = ''): string {
  return [placeName(place, lang, query), countryName(place.country, lang)].filter(Boolean).join(', ');
}

export function distanceKm(a: { lat: number; lng: number }, b: { lat: number; lng: number }): number {
  const rad = Math.PI / 180;
  const h = Math.sin(((b.lat - a.lat) * rad) / 2) ** 2
    + Math.cos(a.lat * rad) * Math.cos(b.lat * rad) * Math.sin(((b.lng - a.lng) * rad) / 2) ** 2;
  return 6371 * 2 * Math.asin(Math.sqrt(h));
}

/** До такої відстані місце вважаємо в тій самій країні й області, що й найближче місто. */
export const NEAR_REGION_KM = 100;
/** До такої — діють і правила часу, записані саме для цього міста. */
const NEAR_CITY_KM = 30;

export interface CustomPlace extends Place { near: NonNullable<Place['near']>; ruleName?: string }

/** Місце за координатами — для сіл, яких немає в базі. */
export function placeAt(lat: number, lng: number, label = ''): CustomPlace {
  let near = cities()[0]!.place;
  let km = Infinity;
  for (const { place } of cities()) {
    const d = distanceKm({ lat, lng }, place);
    if (d < km) [near, km] = [place, d];
  }
  const close = km <= NEAR_REGION_KM;
  const [zone] = find(lat, lng);
  if (!zone) throw new Error('Для цих координат немає часового поясу');
  const name = label.trim() || `${lat.toFixed(4)}, ${lng.toFixed(4)}`;
  return {
    name, names: [name], country: close ? near.country : 'XX', region: close ? near.region : '', lat, lng, population: 0, zone,
    near: { name: near.name, country: near.country, km }, ...(km <= NEAR_CITY_KM && { ruleName: near.name }),
  };
}
