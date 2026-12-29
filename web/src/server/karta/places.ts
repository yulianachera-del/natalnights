/** Пошук міста у формах карти. */
import type { BirthPlace } from '../../lib/person.ts';
import type { Lang } from '../../lib/text.ts';
import { placeLabel, placeName, searchPlaces } from '../natal/places.ts';

/** label — «Київ, Україна (50.45, 30.52)»: координати розрізняють однойменні міста. */
export interface FoundPlace extends BirthPlace { label: string }
export const places = (query: string, lang: Lang): FoundPlace[] => searchPlaces(query.slice(0, 80)).map((place) => ({
  lat: place.lat, lng: place.lng, name: placeName(place, lang, query), label: `${placeLabel(place, lang, query)} (${place.lat.toFixed(2)}, ${place.lng.toFixed(2)})`,
}));
