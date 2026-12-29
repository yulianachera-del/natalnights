/** Віддає відвідувачу готовий файл. */
export function download(file: Blob, name: string) {
  const url = URL.createObjectURL(file);
  const link = Object.assign(document.createElement('a'), { href: url, download: name });
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 60_000);
}
/** «natal_Олена.pdf»; без імені — «natal_chart.pdf». */
export const fileName = (name: string, fallback: string, type: string) => `natal_${name.replace(/[\\/:*?"<>|\s]+/g, '_').replace(/^[_.]+|[_.]+$/g, '') || fallback}.${type}`;
