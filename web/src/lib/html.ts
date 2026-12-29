/** JSON усередині <script>: «<» екрановано, щоб текст не міг закрити тег. */
export const inlineJson = (data: unknown) => JSON.stringify(data).replace(/</g, '\\u003c');

export const escapeHtml = (text: string) =>
  text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const strong = (html: string) => html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');

/** **жирне** й [текст](адреса) у реченні; link повертає справжню адресу або null, якщо це не посилання. */
export const inlineMarkup = (text: string, link: (target: string) => string | null) =>
  strong(escapeHtml(text)).replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (whole, label: string, target: string) => {
    const url = link(target);
    return url === null ? whole : `<a href="${url}"${/^https?:/.test(url) ? ' rel="noopener"' : ''}>${label}</a>`;
  });

/** Правові тексти: абзаци, рядки-заголовки (**…**) і списки («- »). */
export function legalMarkup(source: string): string {
  const inline = (text: string) => inlineMarkup(text, (target) => (/^https?:/.test(target) ? target : null));
  return source.trim().split(/\n\s*\n/).map((block) => {
    const lines = block.split('\n').map((line) => line.trim()).filter(Boolean);
    const heading = lines.length === 1 && /^\*\*([^*]+)\*\*$/.exec(lines[0]!);
    if (heading) return `<h2>${escapeHtml(heading[1]!)}</h2>`;
    if (!lines[0]!.startsWith('- ')) return `<p>${inline(lines.join(' '))}</p>`;
    const items = lines.join('\n').slice(2).split('\n- ').map((item) => item.replace(/\n/g, ' '));
    return `<ul>${items.map((item) => `<li>${inline(item)}</li>`).join('')}</ul>`;
  }).join('');
}
