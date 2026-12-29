/** Пошук точних моментів: коли величина міняє знак або стає найменшою. Час — мілісекунди UTC. */

/** Мить, коли f міняє знак між a і b (метод Іллінойс — січні з обмеженням), з точністю до 20 мс. */
export function root(f: (utc: number) => number, a: number, b: number): number {
  let fa = f(a);
  let fb = f(b);
  if (fa === 0) return a;
  for (let i = 0; i < 60 && b - a > 20; i++) {
    let mid = b - (fb * (b - a)) / (fb - fa);
    if (!(mid > a && mid < b)) mid = (a + b) / 2;
    const fm = f(mid);
    if (fm === 0) return mid;
    if (fm < 0 === fa < 0) {
      // той самий кінець двічі поспіль — далі ділимо навпіл, інакше відрізок звужується лише з одного боку
      a = mid; fa = fm; fb /= 2;
    } else {
      b = mid; fb = fm; fa /= 2;
    }
  }
  return (a + b) / 2;
}

export interface Approach { utc: number; orb: number }
/** Мить найменшого відхилення між a і b: щоразу відкидаємо гіршу третину. */
function closest(orb: (utc: number) => number, a: number, b: number): Approach {
  while (b - a > 20_000) {
    const third = (b - a) / 3;
    if (orb(a + third) < orb(b - third)) b -= third;
    else a += third;
  }
  const utc = (a + b) / 2;
  return { utc, orb: orb(utc) };
}

/** Найбільші зближення серед проб from…to: місцеві мінімуми samples, уточнені між сусідніми пробами. */
export function approaches(orb: (utc: number) => number, samples: ArrayLike<number>, at: (i: number) => number, from = 0, to = samples.length - 1): Approach[] {
  const out: Approach[] = [];
  for (let k = from; k <= to; k++) {
    if ((k > from && samples[k - 1]! <= samples[k]!) || (k < to && samples[k + 1]! < samples[k]!)) continue;
    const found = closest(orb, at(Math.max(0, k - 1)), at(Math.min(samples.length - 1, k + 1)));
    out.push(found.orb < samples[k]! ? found : { utc: at(k), orb: samples[k]! });
  }
  return out;
}

/** Усі моменти, коли f міняє знак між сусідніми пробами; near відкидає розриви кутових величин. */
export const zeros = (f: (utc: number) => number, samples: number[], near = Infinity) => samples.slice(1).flatMap((b, i) => {
  const a = samples[i]!;
  const [x, y] = [f(a), f(b)];
  return x < 0 !== y < 0 && Math.abs(x) < near && Math.abs(y) < near ? [{ utc: root(f, a, b), rising: y > x }] : [];
});
