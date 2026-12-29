/** Що виділити в абзаці й що лишити в короткому вигляді. Самі тексти не змінюються.
 *
 * Абзац зазвичай іде так: факт («4 планети в одному знаку…»), визначення («Кути — це…»), висновок про людину
 * («тож ви входите глибоко…») і порада («Варто…»). Жирним — перше речення, якщо воно саме є підсумком, і найзмістовніший висновок.
 */
import { pattern } from './pattern.ts';

export interface Sentence { text: string; bold: boolean; keep: boolean }

/** Кінець речення: розділовий знак, пробіл і велика літера, цифра чи лапки; «2.6°» і «р. н.» сюди не потрапляють. */
const SENTENCE_END = /[.!?…]»?(?=\s+[«"(0-9A-ZА-ЯІЇЄҐ])/gu;
const POINT_UK = 'Сонце|Місяць|Меркурій|Венера|Марс|Юпітер|Сатурн|Уран|Нептун|Плутон|Асцендент|MC';
const POINT_EN = 'Sun|Moon|Mercury|Venus|Mars|Jupiter|Saturn|Uranus|Neptune|Pluto|Ascendant|MC';
/** Речення, що лише називають положення, дату чи зв'язок: кожен рядок — окремий зразок. */
const FACT = pattern([
  // Карта: градуси, склад дому, перелік причин.
  String.raw`\d[.,]?\d*\s*°
^\d
^Орбіс
\d+ планет
тісних аспектів
\d+-(?:й|му) дім\.$
^Управитель дому
^Традиційний управитель
^Планет у цьому домі
^У цьому домі сто
^На це вказують
проходить ваш \d+-й дім`,
  // Транзити й соляр: зв'язок планет, дати хвиль, переходи до інших обставин.
  String.raw`(?:гармонії|напрузі|поруч) (?:з|із) ваш\w+ натальн
^Через ретроградний рух
^Біля \d
^Попередня така хвиля
^Найближче \w+ підходив
має й інші ролі\.$
на цьому не закінчується\.$
впливає не лише на це\.$
доходить і до інших сфер життя\.$
^Цей вплив на одній рисі
^Зачіпаючи ваш`,
  // Положення й роль точки; висновок стоїть далі.
  String.raw`^Поруч із \w+, [ув] тому самому \d+-му домі, стоїть \w+\.$
у вашій карті утворюють (?:квінтиль|напівсекстиль)\.$
(?:квінтилем|напівсекстилем) (?:ще й )?(?:з|із) \w+\.$
у вашій карті (?:квінтиль|напівсекстиль), тобто кут \d+°\.$
сусідніх, але дуже різних знаках:
^Їхні знаки, \w+ і \w+, сусідні
^\w+ стоїть у \d+-му домі, а \w+ — у \d+-му\.$
^\w+ і \w+ стоять в одному, \d+-му домі\.$
^Такий кут можуть мати й люди
^(?:На цей зв'язок вплива\w+|Тут важлив\w+ (?:й|ще)|Цей зв'язок доповню\w+)
^(?:${POINT_UK}) показує, (?:на що|що|як|у що|де|куди) [^.]*(?:, а (?:${POINT_UK}) — [^.]*)?(?:, і (?:квінтиль|ця потреба)[^.]*)?\.$
стоїть у \d+-му домі\.$
іде вашим \d+-м домом\.$
^Частину цього періоду`,
  // «Ваш місяць».
  String.raw`досі йде вашим \d+-м домом, як і біля \d+ \w+\.$
^Цього (?:ж )?дня \w+ (?:гармонійно торкається|стоїть|проходить)\s
^У карті народження [\w ]+ у \d+-му домі, тож мова про
^(?:Сонце|Меркурій|Венера) зараз іде вашим \d+-м домом, тож
^(?:Молодик|Повня) — (?:початок|вершина) місячного циклу
тобто з головною сферою року\.$
обидві (?:ці )?точки\.$
(?:підтримує|напружує) і [\w ]+, і [\w ]+\.$
, а з \w+ [ув] напрузі\.$
з обома точками\.$
^Ваш\w* натальн
^Саме \w+ (?:показує|відповідає|зберігає)
управляє .*дом(?:ом|ами)\.$
(?:гармонії|напрузі|поруч) (?:з|із) \w+\.$`,
  // «Рік по місяцях».
  String.raw`^\w+ стоїть у вашому \d+-му домі, (?:на який|тож)
^(?:Обидві|Усі \w+) точки стоять у вашому \d+-му
^Воно припа(?:дає|ло) на ваш \d+-й дім
^І \w+, і \w+ (?:будуть|були)\s
^\w+ (?:буде|був) (?:[ув] напрузі|[ув] гармонії|поруч), а \w+ —\s
зверта(?:ються|лися) одразу дві планети\.$
^(?:Асцендент описує вашу першу реакцію|MC показує вашу професійну мету)
^Для \w+ це не перша хвиля
^(?:Також цього місяця|Тривають|На початку наступного місяця):\s
^Докладно про кожен транзит —\s
^(?:Сонячн|Місячн)\w+ затемнення(?: часто| — момент)
^У \w+ не (?:починається|почався) жоден новий тривалий транзит
^Той самий зв'язок соляр показує
^Це повторює зв'язок із соляра
управитель вашого року, тож
^До того ж \w+ управляє вашим роком
до того ж керує вашим роком`,
  // Прогресії.
  String.raw`^(?:З \d+ \w+ \d+ року|Від народження) прогресивний Місяць іде\s
^Це фаза \w+(?: \w+)?, (?:вона триває|у якій)
^Повний цикл фаз триває`,
  // Те саме англійською: квінтилі й напівсекстилі.
  String.raw`forms? a (?:quintile|semi-sextile)(?: in your chart| with [\w ]+)\.$
^There's a (?:quintile|semi-sextile), an angle of
^Their signs(?: sit side by side|, \w+ and \w+,)
^(?:The )?(?:${POINT_EN}) shows (?:where|what|how)\s
^(?:A quintile (?:helps|is linked)|An angle like this|A semi-sextile (?:joins|shows))
^[\w ]+ is in the \d+\w\w house, and [\w ]+ in the \d+\w\w\.$
are both in the \d+\w\w house\.$
^(?:Other aspects|One more aspect)\s
^People born within\s`,
  // Транзити.
  String.raw`^Through your natal [\w ]+ this influence reaches
^The influence doesn't stop at one side of you
^By touching your natal\s
^(?:In your birth chart|At the same time, since birth|Also, since birth) [\w ]+ (?:is in harmony with|sits right next to|is in tension with) [\w ]+\.$`,
  // «Year by month».
  String.raw`^On (?:[A-Z]\w+) \d+
^(?:Also this month|Still going|At the start of next month):\s
^You'll find each transit in detail
^(?:Your \w+|Both points|It) (?:is|are|falls|fell|was) in your \d+\w\w house, so
^Both points are in your \d+\w\w house, so
^This is also the house where the Ascendant
^(?:Both \w+ and \w+|\w+) (?:were|was|will be) (?:right next to|in tension with|in harmony with)
^For \w+ this isn't the first wave
^The previous such wave
^It will never reach an exact\s
^(?:From \w+ \d+, the Sun|All month the Sun)\s
^(?:The MC shows|The Ascendant describes)\s
^(?:Solar|Lunar) eclipses often\s
^A (?:solar|lunar) eclipse (?:is|often)\s
^In \w+, no new long transit
\ball year, so
^This year (?:the solar return|your \w+)\s
^This repeats a link from the solar return
^The solar return shows the same link
(?:ruler of your year|rules your year), so
^On top of that, \w+ rules your year`,
  // Прогресії.
  String.raw`^(?:Since \w+ \d+, \d+|Since your birth), your progressed Moon has been moving\s
^The angle between the progressed Sun and Moon is now\s
^A full cycle of phases takes\s
^Around \w+ \d+, \d+, (?:because of retrograde motion, )?your progressed\s
^Around \w+ \d+, \d+, the [\w ]+ phase will begin`,
  // «Your month».
  String.raw`^(?:The )?(?:Sun|Mercury|Venus|Mars) is (?:still )?moving through your \d+\w\w house[,.]
^On (?:this|the same) day,? (?:it|the Sun|Mercury|Venus|Mars) (?:also )?(?:makes|stands|joins|crosses)\s
^In your birth chart [\w ]+ is in the \d+\w\w house, so this is about\s`,
].join('\n').split('\n').join('|'));
const ADVICE = pattern(String.raw`^(?:Корисно|Варто|Добрий час|Важливо|Підтримує|Зона росту|Водночас)|\bкорисно\b`);
const PERSONAL = pattern(String.raw`(?<!\w)(?:ви|вас|вам|вами|ваш\w*)(?!\w)`, 'gi');
const CONCLUSION = pattern(String.raw`\b(?:тож|робить|ставить|головн\w*|найбільше)\b`);
const YEAR = pattern(String.raw`цього року|цей рік|рік\b`, 'i');
/** «8-й дім: ваші переживання глибокі…» — висновок про дім, а не факт. */
const HOUSE_NOTE = /^\d+-й дім:/u;
/** «Кути — це…», «Домінанта — як…». */
const DEFINITION = pattern(String.raw`^([^,:;]{1,45}?) — (?:це|як|один|одна|про)\b`);
const THEREFORE = /^(?:Тому,? |На практиці |У результаті |That's why )/;
/** Перше речення, коротше за це, — радше підпис, ніж суть. */
const MIN_FIRST = 25;

export function sentences(text: string): string[] {
  const ends = [...text.matchAll(SENTENCE_END)].map((m) => m.index + m[0].length);
  const parts = [0, ...ends].map((start, i) => text.slice(start, ends[i]));
  return parts.length > 1 ? parts.filter((part) => part.trim()) : parts;
}

type Kind = 'fact' | 'general' | 'advice' | 'claim';
const personal = (text: string) => text.match(PERSONAL)?.length ?? 0;
function kind(sentence: string): Kind {
  const s = sentence.trim();
  if (FACT.test(s.replace(HOUSE_NOTE, '').trim())) return 'fact';
  const defined = DEFINITION.exec(s)?.[1];
  if (defined && !personal(defined)) return 'general';
  return ADVICE.test(s) ? 'advice' : 'claim';
}
function score(sentence: string): number {
  const s = sentence.trim();
  return Math.min(personal(s), 3) + Number(CONCLUSION.test(s)) + (YEAR.test(s) ? 2 : 0) + (THEREFORE.test(s) ? 3 : 0) + Number(HOUSE_NOTE.test(s));
}

/** Номери речень, які варто виділити: у короткому абзаці одне, у довшому — два, але не поспіль. */
function pick(parts: string[], kinds: Kind[]): number[] {
  if (parts.length < 2) return [];
  const limit = parts.length <= 3 ? 1 : 2;
  const chosen = kinds[0] === 'claim' && parts[0]!.trim().length >= MIN_FIRST ? [0] : kinds[0] === 'fact' && kinds[1] === 'claim' ? [1] : [];
  const claims = [...parts.keys()].filter((i) => i && kinds[i] === 'claim');
  for (const i of claims.toSorted((a, b) => score(parts[b]!) - score(parts[a]!) || a - b)) {
    if (chosen.length >= limit) break;
    // друге виділення — лише для справді змістовного речення
    if (score(parts[i]!) >= (chosen.length ? 2 : 1) && chosen.every((j) => Math.abs(i - j) > 1)) chosen.push(i);
  }
  return chosen.length || kinds[0] !== 'fact' ? chosen : claims.slice(0, 1);
}

/** Речення, які без попереднього незрозумілі. */
const FOLLOWS = /^(?:Тож |У результаті |Тому |Тому,|А ще |Зате |Саме |Ваш натальний |Ваше натальне |Ваша натальна )/;
const SO = /^Тому[ ,]/;
/** Стільки речень має бути в окремому абзаці, щоб виділити в ньому друге. */
const SECOND_FROM = 8;

/** limit — скільки виділень ще можна в пункті; chain — ланцюжок «… Тому…» у короткому вигляді не розривається. */
export function emphasize(text: string, limit?: number, chain = false): Sentence[] {
  const parts = sentences(text);
  const kinds = parts.map(kind);
  const starts = parts.map((part) => part.trimStart());
  const picked = pick(parts, kinds);

  const keep = new Set([0, ...picked]);
  const practical = parts.findLastIndex((part) => part.includes('Практично'));
  const advice = practical >= 0 ? practical : kinds.findLastIndex((k, i) => i > 0 && k === 'advice');
  if (advice >= 0) keep.add(advice);
  const claims = [...parts.keys()].filter((i) => i && !keep.has(i) && kinds[i] === 'claim');
  if (parts.length >= 4 && keep.size < 3 && claims.length) keep.add(claims.reduce((a, b) => (score(parts[b]!) > score(parts[a]!) ? b : a)));

  if (chain) {
    keep.add(parts.length - 1);
    if (text.startsWith('Через ретроградний рух') || starts.some((s) => SO.test(s))) parts.forEach((_, i) => keep.add(i));
    const nearest = starts.findIndex((s) => s.startsWith('Найближче ') && s.includes('підходив'));
    if (nearest >= 0) parts.forEach((_, i) => i >= nearest && keep.add(i));
  }
  for (let i = parts.length - 1; i > 0; i--) if (keep.has(i) && FOLLOWS.test(starts[i]!)) keep.add(i - 1);

  const most = limit === undefined ? (parts.length >= SECOND_FROM ? 2 : 1) : Math.min(1, limit);
  const bold = picked.toSorted((a, b) => score(parts[b]!) - score(parts[a]!) || a - b).slice(0, Math.max(0, most));
  return parts.map((part, i) => ({ text: part, bold: bold.includes(i), keep: keep.has(i) }));
}
