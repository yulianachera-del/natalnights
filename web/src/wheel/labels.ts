/** Підписи на повній карті. */
import type { HouseSystem } from '../lib/person.ts';
import type { Lang } from '../lib/texts.ts';
import type { ChartKey } from '../server/natal/chart.ts';

interface Labels {
  title: string;
  place: string;
  latitude: string;
  longitude: string;
  /** Північ, південь, схід, захід. */
  sides: readonly [string, string, string, string];
  weekday: string;
  elements: string;
  /** Вогонь, земля, повітря, вода. */
  element: readonly [string, string, string, string];
  qualities: string;
  quality: readonly [string, string, string];
  phase: string;
  /** Від молодика до старого серпа. */
  phases: readonly string[];
  zodiac: string;
  sect: string;
  day: string;
  night: string;
  houses: string;
  /** O — Порфирій: за полярним колом замість Плацидуса й Коха. */
  system: Record<HouseSystem | 'O', string>;
  perspective: string;
  cusp: string;
  point: Record<ChartKey, string>;
}

export const LABELS: Record<Lang, Labels> = {
  uk: {
    title: 'Натальна карта', place: 'Місце', latitude: 'Широта', longitude: 'Довгота', sides: ['Північ', 'Південь', 'Схід', 'Захід'], weekday: 'День тижня',
    elements: 'Стихії', element: ['Вогонь', 'Земля', 'Повітря', 'Вода'], qualities: 'Хрести', quality: ['Кардинальний', 'Фіксований', 'Мутабельний'],
    phase: 'Фаза Місяця', phases: ['Молодик', 'Молодий серп', 'Перша чверть', 'Зростаючий', 'Повня', 'Спадний', 'Остання чверть', 'Старий серп'],
    zodiac: 'Зодіак: Тропічний', sect: 'День/Ніч', day: 'Денна', night: 'Нічна',
    houses: 'Система домів', system: { P: 'Плацидус', K: 'Кох', A: 'Рівнодомна', W: 'Цілі знаки', R: 'Регіомонтан', C: 'Кампанус', O: 'Порфирій' },
    perspective: 'Перспектива: Видимий геоцентричний', cusp: 'Дім',
    point: {
      sun: 'Сонце', moon: 'Місяць', mercury: 'Меркурій', venus: 'Венера', mars: 'Марс', jupiter: 'Юпітер', saturn: 'Сатурн', uranus: 'Уран', neptune: 'Нептун',
      pluto: 'Плутон', mean_node: 'Пн. вузол', chiron: 'Хірон', ascendant: 'Асц', medium_coeli: 'MC', descendant: 'Дсц', imum_coeli: 'IC', mean_lilith: 'Ліліт',
    },
  },
  en: {
    title: 'Birth Chart', place: 'Location', latitude: 'Latitude', longitude: 'Longitude', sides: ['North', 'South', 'East', 'West'], weekday: 'Day of Week',
    elements: 'Elements', element: ['Fire', 'Earth', 'Air', 'Water'], qualities: 'Qualities', quality: ['Cardinal', 'Fixed', 'Mutable'],
    phase: 'Lunar phase', phases: ['New Moon', 'Waxing Crescent', 'First Quarter', 'Waxing Gibbous', 'Full Moon', 'Waning Gibbous', 'Last Quarter', 'Waning Crescent'],
    zodiac: 'Zodiac: Tropical', sect: 'Diurnality', day: 'Diurnal', night: 'Nocturnal',
    houses: 'Domification', system: { P: 'Placidus', K: 'Koch', A: 'Equal', W: 'Equal/Whole sign', R: 'Regiomontanus', C: 'Campanus', O: 'Porphyry' },
    perspective: 'Perspective: Apparent Geocentric', cusp: 'Cusp',
    point: {
      sun: 'Sun', moon: 'Moon', mercury: 'Mercury', venus: 'Venus', mars: 'Mars', jupiter: 'Jupiter', saturn: 'Saturn', uranus: 'Uranus', neptune: 'Neptune',
      pluto: 'Pluto', mean_node: 'N. Node (M)', chiron: 'Chiron', ascendant: 'Asc', medium_coeli: 'Mc', descendant: 'Dsc', imum_coeli: 'Ic', mean_lilith: 'Lilith',
    },
  },
};
