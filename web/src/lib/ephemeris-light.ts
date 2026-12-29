/**
 * Наближений розрахунок для браузера — щоб круг рухався одразу, поки його крутять.
 * Орбіти зі збуреннями за формулами Пауля Шлітера; похибку вимірює test/ephemeris.test.ts.
 * Те, що читає людина, коли круг спинився, приходить із /api/sky (Swiss Ephemeris).
 */
import { norm360, type Planet } from './zodiac.ts';

const RAD = Math.PI / 180;
const sin = (x: number) => Math.sin(x * RAD);
const cos = (x: number) => Math.cos(x * RAD);
const atan2 = (y: number, x: number) => norm360(Math.atan2(y, x) / RAD);

interface Orbit { node: number; inclination: number; perihelion: number; axis: number; eccentricity: number; anomaly: number }

/** Відстань і напрям на тіло в площині його орбіти: рівняння Кеплера. */
function onOrbit(axis: number, e: number, meanAnomaly: number) {
  let E = meanAnomaly + (e / RAD) * sin(meanAnomaly) * (1 + e * cos(meanAnomaly));
  for (let i = 0; i < 6; i++) E -= (E - (e / RAD) * sin(E) - meanAnomaly) / (1 - e * cos(E));
  const x = axis * (cos(E) - e);
  const y = axis * Math.sqrt(1 - e * e) * sin(E);
  return { trueAnomaly: atan2(y, x), distance: Math.hypot(x, y) };
}

function toEcliptic(o: Orbit) {
  const { trueAnomaly, distance: r } = onOrbit(o.axis, o.eccentricity, o.anomaly);
  const u = trueAnomaly + o.perihelion;
  const x = r * (cos(o.node) * cos(u) - sin(o.node) * sin(u) * cos(o.inclination));
  const y = r * (sin(o.node) * cos(u) + cos(o.node) * sin(u) * cos(o.inclination));
  const z = r * sin(u) * sin(o.inclination);
  return { lon: atan2(y, x), lat: Math.atan2(z, Math.hypot(x, y)) / RAD, r };
}

type Pair = [atEpoch: number, perDay: number];
// вузол, нахил, аргумент перигелію, велика піввісь, ексцентриситет, середня аномалія
const ORBITS: Record<string, [Pair, Pair, Pair, number, Pair, Pair]> = {
  mercury: [[48.3313, 3.24587e-5], [7.0047, 5e-8], [29.1241, 1.01444e-5], 0.387098, [0.205635, 5.59e-10], [168.6562, 4.0923344368]],
  venus: [[76.6799, 2.4659e-5], [3.3946, 2.75e-8], [54.891, 1.38374e-5], 0.72333, [0.006773, -1.302e-9], [48.0052, 1.6021302244]],
  mars: [[49.5574, 2.11081e-5], [1.8497, -1.78e-8], [286.5016, 2.92961e-5], 1.523688, [0.093405, 2.516e-9], [18.6021, 0.5240207766]],
  jupiter: [[100.4542, 2.76854e-5], [1.303, -1.557e-7], [273.8777, 1.64505e-5], 5.20256, [0.048498, 4.469e-9], [19.895, 0.0830853001]],
  saturn: [[113.6634, 2.3898e-5], [2.4886, -1.081e-7], [339.3939, 2.97661e-5], 9.55475, [0.055546, -9.499e-9], [316.967, 0.0334442282]],
  uranus: [[74.0005, 1.3978e-5], [0.7733, 1.9e-8], [96.6612, 3.0565e-5], 19.18171, [0.047318, 7.45e-9], [142.5905, 0.011725806]],
  neptune: [[131.7806, 3.0173e-5], [1.77, -2.55e-7], [272.8461, -6.027e-6], 30.05826, [0.008606, 2.15e-9], [260.2471, 0.005995147]],
};

function heliocentric(planet: string, d: number) {
  if (planet === 'pluto') return pluto(d);
  const [N, i, w, axis, e, M] = ORBITS[planet]!;
  const at = ([epoch, perDay]: Pair) => epoch + perDay * d;
  const p = toEcliptic({
    node: at(N), inclination: at(i), perihelion: at(w), axis, eccentricity: at(e), anomaly: norm360(at(M)),
  });
  const j = 19.895 + 0.0830853001 * d;
  const s = 316.967 + 0.0334442282 * d;
  const u = 142.5905 + 0.011725806 * d;
  if (planet === 'jupiter') {
    p.lon += -0.332 * sin(2 * j - 5 * s - 67.6) - 0.056 * sin(2 * j - 2 * s + 21) + 0.042 * sin(3 * j - 5 * s + 21)
      - 0.036 * sin(j - 2 * s) + 0.022 * cos(j - s) + 0.023 * sin(2 * j - 3 * s + 52) - 0.016 * sin(j - 5 * s - 69);
  } else if (planet === 'saturn') {
    p.lon += 0.812 * sin(2 * j - 5 * s - 67.6) - 0.229 * cos(2 * j - 4 * s - 2) + 0.119 * sin(j - 2 * s - 3)
      + 0.046 * sin(2 * j - 6 * s - 69) + 0.014 * sin(j - 3 * s + 32);
    p.lat += -0.02 * cos(2 * j - 4 * s - 2) + 0.018 * sin(2 * j - 6 * s - 49);
  } else if (planet === 'uranus') {
    p.lon += 0.04 * sin(s - 2 * u + 6) + 0.035 * sin(s - 3 * u + 33) - 0.015 * sin(j - u + 20);
  }
  return p;
}

/** Плутон — не орбіта, а ряд, підібраний для 1800–2100 років. */
function pluto(d: number) {
  const s = 50.03 + 0.033459652 * d;
  const p = 238.95 + 0.003968789 * d;
  return {
    lon: 238.9508 + 0.00400703 * d - 19.799 * sin(p) + 19.848 * cos(p) + 0.897 * sin(2 * p) - 4.956 * cos(2 * p)
      + 0.61 * sin(3 * p) + 1.211 * cos(3 * p) - 0.341 * sin(4 * p) - 0.19 * cos(4 * p) + 0.128 * sin(5 * p)
      - 0.034 * cos(5 * p) - 0.038 * sin(6 * p) + 0.031 * cos(6 * p) + 0.02 * sin(s - p) - 0.01 * cos(s - p),
    lat: -3.9082 - 5.453 * sin(p) - 14.975 * cos(p) + 3.527 * sin(2 * p) + 1.673 * cos(2 * p) - 1.051 * sin(3 * p)
      + 0.328 * cos(3 * p) + 0.179 * sin(4 * p) - 0.292 * cos(4 * p) + 0.019 * sin(5 * p) + 0.1 * cos(5 * p)
      - 0.031 * sin(6 * p) - 0.026 * cos(6 * p) + 0.011 * cos(s - p),
    r: 40.72 + 6.68 * sin(p) + 6.9 * cos(p) - 1.18 * sin(2 * p) - 0.03 * cos(2 * p) + 0.15 * sin(3 * p) - 0.14 * cos(3 * p),
  };
}

/** Доби від епохи формул (0 січня 2000 року). */
const dayNumber = (utc: number) => utc / 864e5 + 2440587.5 - 2451543.5;

function sunAt(d: number) {
  const perihelion = 282.9404 + 4.70935e-5 * d;
  const anomaly = norm360(356.047 + 0.9856002585 * d);
  const { trueAnomaly, distance } = onOrbit(1, 0.016709 - 1.151e-9 * d, anomaly);
  return { lon: norm360(trueAnomaly + perihelion), r: distance, anomaly, meanLongitude: anomaly + perihelion };
}

function moonAt(d: number, sun: ReturnType<typeof sunAt>) {
  const node = norm360(125.1228 - 0.0529538083 * d);
  const perigee = norm360(318.0634 + 0.1643573223 * d);
  const m = norm360(115.3654 + 13.0649929509 * d);
  const { lon } = toEcliptic({ node, inclination: 5.1454, perihelion: perigee, axis: 60.2666, eccentricity: 0.0549, anomaly: m });
  const D = m + perigee + node - sun.meanLongitude;     // відстань від Сонця
  const F = m + perigee;                                // відстань від вузла
  const M = sun.anomaly;
  return norm360(lon - 1.274 * sin(m - 2 * D) + 0.658 * sin(2 * D) - 0.186 * sin(M) - 0.059 * sin(2 * m - 2 * D)
    - 0.057 * sin(m - 2 * D + M) + 0.053 * sin(m + 2 * D) + 0.046 * sin(2 * D - M) + 0.041 * sin(m - M)
    - 0.035 * sin(D) - 0.031 * sin(m + M) - 0.015 * sin(2 * F - 2 * D) + 0.011 * sin(m - 4 * D));
}

export const sunLongitude = (utc: number) => sunAt(dayNumber(utc)).lon;

export function lightLongitude(planet: Planet, utc: number): number {
  const d = dayNumber(utc);
  const sun = sunAt(d);
  if (planet === 'sun') return sun.lon;
  if (planet === 'moon') return moonAt(d, sun);
  const p = heliocentric(planet, d);
  return atan2(p.r * sin(p.lon) * cos(p.lat) + sun.r * sin(sun.lon), p.r * cos(p.lon) * cos(p.lat) + sun.r * cos(sun.lon));
}

export const lightRetrograde = (planet: Planet, utc: number): boolean =>
  norm360(lightLongitude(planet, utc + 216e5) - lightLongitude(planet, utc - 216e5) + 180) < 180;
