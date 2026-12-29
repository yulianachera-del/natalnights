import { glyph } from './glyphs.ts';
import { SIGNS, type Sign, type Texts } from './texts.ts';

export const bySign = <V>(value: (sign: Sign) => V) => Object.fromEntries(SIGNS.map((sign) => [sign, value(sign)])) as Record<Sign, V>;
/** Назви й знаки зодіаку, з яких скрипт сторінки складає відповідь. */
export const signConfig = (t: Texts) => ({ signs: SIGNS, nom: t.sign.nom, loc: t.sign.loc, glyph: bySign(glyph) });
