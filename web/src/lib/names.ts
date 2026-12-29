/** Ім'я у формі «кого?» для текстів сумісності: «Олена» → «Олени», «Петро» → «Петра». */
const EXCEPTIONS: Record<string, string> = {
  ігор: 'ігоря', любов: 'любові', лев: 'лева', мати: 'матері', дочка: 'дочки', донька: 'доньки', син: 'сина', кохана: 'коханої', коханий: 'коханого',
};

function inflect(word: string): string {
  const [stem, last, before] = [word.slice(0, -1), word.at(-1)!, word.at(-2)!];
  if (last === 'а') return stem + ('жчшщ'.includes(before) ? 'і' : 'и');
  if (last === 'я') return stem + ("аеєиіїоуюя'’".includes(before) ? 'ї' : 'і');
  if (last === 'о') return `${stem}а`;
  if (last === 'й' || last === 'ь') return `${stem}я`;
  return /[бвгґджзклмнпрстфхцчшщ]/.test(last) ? `${word}а` : '';
}

/** Здогадка за закінченням — лише для українських імен з одного слова; без правила — порожньо, і в текстах лишається «цієї людини». */
export function genitive(name: string): string {
  const word = name.trim();
  if (!/^[А-ЩЬЮЯЄІЇҐа-щьюяєіїґ'’]{2,}$/.test(word)) return '';
  const low = word.toLowerCase();
  const form = EXCEPTIONS[low] ?? inflect(low);
  if (word === word.toUpperCase()) return form.toUpperCase();
  return word[0] === low[0] ? form : form.slice(0, 1).toUpperCase() + form.slice(1);
}
