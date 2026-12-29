const LETTER = '\\p{L}\\p{N}_';
const EDGE = `(?:(?<=[${LETTER}])(?![${LETTER}])|(?<![${LETTER}])(?=[${LETTER}]))`;

/** Регулярний вираз, у якому \w і \b розуміють і кирилицю. */
export const pattern = (source: string, flags = '') => new RegExp(
  source.replace(/\[[^\]]*\]|\\w|\\b/g, (part) => (part === '\\w' ? `[${LETTER}]` : part === '\\b' ? EDGE : part.replaceAll('\\w', LETTER))),
  `${flags}u`,
);
