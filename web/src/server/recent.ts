/** Пам'ятає кілька останніх результатів: для розрахунків неба, однакових для всіх карт. */
export function recent<Args extends (string | number)[], Value>(build: (...args: Args) => Value, size = 8) {
  const known = new Map<string, Value>();
  return (...args: Args): Value => {
    const key = args.join(' ');
    if (!known.has(key)) {
      if (known.size >= size) known.delete(known.keys().next().value!);
      known.set(key, build(...args));
    }
    return known.get(key)!;
  };
}
