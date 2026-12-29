export const PLANETS = [
  'sun', 'moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto',
] as const;
export type Planet = (typeof PLANETS)[number];

export const PLANET_NAME: Record<Planet, string> = {
  sun: 'Сонце', moon: 'Місяць', mercury: 'Меркурій', venus: 'Венера', mars: 'Марс',
  jupiter: 'Юпітер', saturn: 'Сатурн', uranus: 'Уран', neptune: 'Нептун', pluto: 'Плутон',
};

/** Родовий відмінок: «7° Козерога». Порядок — від Овна. */
export const SIGN_OF = [
  'Овна', 'Тельця', 'Близнюків', 'Рака', 'Лева', 'Діви',
  'Терезів', 'Скорпіона', 'Стрільця', 'Козерога', 'Водолія', 'Риб',
];

export const norm360 = (x: number) => ((x % 360) + 360) % 360;
/** Найкоротша різниця кутів a − b, від −180 до 180. */
export const angleDiff = (a: number, b: number) => norm360(a - b + 180) - 180;

export interface ZodiacPlace { sign: number; degree: number; minute: number }

/** Градуси й мінути відкидаються, а не округлюються: 29°59,9′ Діви — ще Діва. */
export function zodiacPlace(longitude: number): ZodiacPlace {
  const minutes = Math.floor(norm360(longitude) * 60 + 1e-7) % 21600;
  return { sign: Math.floor(minutes / 1800), degree: Math.floor((minutes % 1800) / 60), minute: minutes % 60 };
}
