/** Малюнки образів і символів: готовий вміст <svg viewBox="0 0 64 64">. */
import emblems from '../../data/emblems.json' with { type: 'json' };

const draw = emblems.draw as Record<string, string>;
const paint = (name: string | undefined) => name && draw[name]?.replaceAll('"A"', '"var(--accent)"').replaceAll('"S"', '"var(--soft)"');
/** Малюнок образу: «sun:Pis». */
export const imageArt = (key: string) => paint((emblems.image as Record<string, string>)[key]);
/** Малюнок символу опори: «sign:Cap», «ruler». */
export const symbolArt = (key: string) => paint((emblems.symbol as Record<string, string>)[key]);
