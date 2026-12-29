/** Пам'ять одного прогнозу: що вже сказано, щоб сусідні пункти не повторювали ті самі фрази. */
/** Стільки разів можна вжити ту саму зв'язку між реченнями. */
const LINK_MAX = 2;

export class Memory {
  #used = new Map<string, number>();
  #said = new Set<string>();
  #allowed = new Map<string, number>();
  /** Скільки разів можна сказати про ту саму обставину. */
  #limit: number;
  constructor(limit = 1) { this.#limit = limit; }

  times = (text: string) => this.#used.get(text) ?? 0;
  count(text: string) { this.#used.set(text, this.times(text) + 1); }
  /** Варіант, який досі звучав найрідше. */
  pick(options: readonly string[]): string {
    const best = options.reduce((x, y) => (this.times(y) < this.times(x) ? y : x));
    this.count(best);
    return best;
  }
  /** Зв'язка, яка ще не набридла; якщо таких немає — нейтральна. */
  pickLink(options: readonly string[], neutral: string, here: readonly string[] = []): string {
    const fresh = options.filter((text) => this.times(text) < LINK_MAX && !here.includes(text));
    return fresh.length ? this.pick(fresh) : neutral;
  }
  said = (...key: string[]) => this.#said.has(key.join(' '));
  once(...key: string[]): boolean {
    const id = key.join(' ');
    return !this.#said.has(id) && !!this.#said.add(id);
  }
  allow(...key: (string | number)[]): boolean {
    const id = key.join(' ');
    const n = this.#allowed.get(id) ?? 0;
    if (n >= this.#limit) return false;
    this.#allowed.set(id, n + 1);
    return true;
  }
}
