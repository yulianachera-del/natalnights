/** Координати, введені від руки: «49.5535, 25.5948», «49,5535 25,5948», «49°33′13″N 25°35′41″E», «пн 49 33 сх 25 35». */
export type CoordinateError = 'empty' | 'unclear' | 'sixty' | 'two' | 'latitude' | 'longitude';
export type Coordinates = { lat: number; lng: number } | { error: CoordinateError; value?: number };

const HEMISPHERE: Record<string, ['lat' | 'lng', 1 | -1]> = {
  n: ['lat', 1], пн: ['lat', 1], s: ['lat', -1], пд: ['lat', -1], e: ['lng', 1], сх: ['lng', 1], w: ['lng', -1], зх: ['lng', -1],
};
const HEMISPHERES = /(пн|пд|сх|зх|[nsew])/;
const decimal = (text: string) => Number(text.replace(',', '.'));

export function parseCoordinates(text: string): Coordinates {
  const raw = text.trim().toLowerCase().replace(/[−–]/g, '-');
  if (!raw) return { error: 'empty' };
  const found = HEMISPHERES.test(raw) ? withHemispheres(raw) : plain(raw);
  if ('error' in found) return found;
  if (Math.abs(found.lat) > 90) return { error: 'latitude', value: found.lat };
  if (Math.abs(found.lng) > 180) return { error: 'longitude', value: found.lng };
  return found;
}

function withHemispheres(raw: string): Coordinates {
  const values: Partial<Record<'lat' | 'lng', { numbers?: number[]; sign: 1 | -1 }>> = {};
  let pending: number[] | undefined;
  for (const part of raw.split(HEMISPHERES).filter((p) => p.replace(/^[ ,;.]+|[ ,;.]+$/g, ''))) {
    if (part in HEMISPHERE) {
      const [axis, sign] = HEMISPHERE[part]!;
      values[axis] = pending ? { numbers: pending, sign } : { sign };       // півкуля буває й перед числами: «N 49 33 13»
      pending = undefined;
      continue;
    }
    const numbers = (part.match(/\d+(?:[.,]\d+)?/g) ?? []).map(decimal);
    if (!numbers.length) continue;
    const waiting = Object.values(values).find((v) => !v.numbers);
    if (waiting) waiting.numbers = numbers; else pending = numbers;
  }
  const { lat, lng } = values;
  if (!lat?.numbers || !lng?.numbers) return { error: 'unclear' };
  if ([lat, lng].some(({ numbers }) => numbers!.length > 3 || numbers!.slice(1).some((n) => n >= 60))) return { error: 'sixty' };
  const degrees = (v: typeof lat) => v.sign * v.numbers!.reduce((sum, n, i) => sum + n / 60 ** i, 0);
  return { lat: degrees(lat), lng: degrees(lng) };
}

function plain(raw: string): Coordinates {
  const text = raw.replace(/[;\s]+/g, ' ');
  const numbers = /^-?\d+,\d+ ?,? ?-?\d+,\d+$/.test(text)          // десяткові коми: «49,5535 25,5948»
    ? text.match(/-?\d+,\d+/g)!.map(decimal)
    : (text.replaceAll(',', ' ').match(/-?\d+(?:\.\d+)?/g) ?? []).map(Number);
  return numbers.length === 2 ? { lat: numbers[0]!, lng: numbers[1]! } : { error: 'two' };
}
