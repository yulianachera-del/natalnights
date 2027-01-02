"""Звіт у PDF: сторінка з картою і даними народження, далі таблиці планет, домів і аспектів.

PDF формує браузер (Microsoft Edge або Google Chrome) у прихованому режимі: він точно відтворює
малюнок карти. Edge є на кожному комп'ютері з Windows 10/11, тож додаткових програм не потрібно.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import natal_core as nc
import elements_view
import synastry_view
import texts_synastry
import texts_access
import texts_minor
import emblems
import glyphs
import portrait
import transits
import cards
import store
import why as W

BROWSER_CANDIDATES = [
    r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe",
    r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe",
    r"%ProgramFiles%\Google\Chrome\Application\chrome.exe",
    r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe",
    r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]
BROWSER_COMMANDS = ["msedge", "chrome", "google-chrome", "chromium", "chromium-browser"]


def browser_flags():
    """Спільні параметри прихованого браузера для PDF і картинок. На Linux-сервері (контейнер) Chromium без
    «--disable-dev-shm-usage» падає через малу спільну пам'ять, а без «--no-sandbox» часто не стартує:
    у контейнері немає потрібних для пісочниці прав. Браузер відкриває лише сторінки, які склав сам сайт."""
    flags = ["--disable-gpu", "--no-first-run", "--disable-extensions"]
    if sys.platform.startswith("linux"):
        flags.append("--disable-dev-shm-usage")
        if store.server() or (hasattr(os, "geteuid") and os.geteuid() == 0):
            flags.append("--no-sandbox")
    return flags


class PdfError(RuntimeError):
    pass


def find_browsers():
    """Усі знайдені браузери, придатні для PDF. Власний шлях можна задати змінною NATAL_BROWSER."""
    custom = os.environ.get("NATAL_BROWSER")
    if custom:
        return [custom] if os.path.exists(custom) else []
    found = []
    for candidate in BROWSER_CANDIDATES:
        path = os.path.expandvars(candidate)
        if os.path.exists(path) and path not in found:
            found.append(path)
    for command in BROWSER_COMMANDS:
        path = shutil.which(command)
        if path and path not in found:
            found.append(path)
    return found


def find_browser():
    """Перший придатний браузер (або None)."""
    browsers = find_browsers()
    return browsers[0] if browsers else None


def _table(title, rows):
    if not rows:
        return f"<h2>{html.escape(title)}</h2><p class='muted'>Немає даних.</p>"
    head = "".join(f"<th>{html.escape(str(k))}</th>" for k in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in r.values()) + "</tr>" for r in rows)
    return f"<h2>{html.escape(title)}</h2><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def _orbs(table, lang):
    """Французькою орбіс у таблиці — з комою, як у тексті: «1,46°» (02.01.2027)."""
    return re.sub(r"(\d)\.(\d+)(?=[\d.–]*°)", r"\1,\2", table) if lang == "fr" else table


def _fit_svg(svg: str) -> str:
    """Прибирає жорсткі розміри з кореневого тега <svg>, щоб карта розтягувалась на ширину сторінки."""
    match = re.search(r"<svg\b[^>]*>", svg)
    if not match:
        return svg
    tag = match.group(0)
    width = re.search(r'\swidth="([\d.]+)', tag)
    height = re.search(r'\sheight="([\d.]+)', tag)
    new_tag = re.sub(r'\s(width|height)="[^"]*"', "", tag)
    if "viewBox" not in new_tag and width and height:
        new_tag = new_tag[:-1] + f' viewBox="0 0 {width.group(1)} {height.group(1)}">'
    return svg[:match.start()] + new_tag + svg[match.end():]


CSS = """
@page { size: A4; margin: 12mm; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI", Arial, sans-serif; color: #1f2430; font-size: 10.5pt; margin: 0; }
h1 { font-size: 20pt; margin: 0 0 2mm; }
h2 { font-size: 12.5pt; margin: 6mm 0 2mm; border-bottom: 1px solid #c9ced8; padding-bottom: 1mm; }
.facts { width: 100%; border-collapse: collapse; margin: 3mm 0 4mm; }
.facts td { padding: 1.2mm 2mm; border: none; vertical-align: top; }
.facts td:first-child { color: #5b6272; width: 48mm; }
.chart { width: 100%; text-align: center; }
.chart svg { width: 100%; height: auto; max-height: 200mm; }
table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; padding: 1.3mm 2mm; border-bottom: 1px solid #e3e6ec; }
th { background: #f1f3f7; font-weight: 600; }
.columns { display: flex; gap: 8mm; align-items: flex-start; }
.columns > div { flex: 1; }
.page-break { break-before: page; }
.note { background: #f6f7fa; border-left: 3px solid #8a93a6; padding: 2mm 3mm; margin: 2mm 0; font-size: 9.5pt; }
.muted, footer { color: #7a8192; font-size: 8.5pt; }
footer { margin-top: 3mm; break-before: avoid; page-break-before: avoid; }
tr, .nc-rt-card { break-inside: avoid; }
p.item { margin: 0 0 2.5mm; line-height: 1.4; break-inside: avoid; }
.item-wrap, section.sec, div.timeline { position: relative; }
.pdf-anchor { position: absolute; left: 0; top: 12mm; width: 1px; height: 1px; }   /* = поле @page, див. _anchor */
a.nc-link { color: #8a3f16; text-decoration: underline; }
p.why { margin: 0 0 2.5mm; font-size: 7.5pt; line-height: 1.35; color: #7a8192; }   /* перехід до пункту в цьому ж PDF */
p.locked { margin: 0 0 2.5mm; padding: 2.5mm 3.5mm; line-height: 1.4; border: 1px dashed #cdbfe6;
  background: #f8f5fc; border-radius: 3mm; break-inside: avoid; }
h2 { break-after: avoid; }
/* більші відступи між розділами; назва розділу не відривається від першого пункту (25.11.2026) */
section.sec { margin-top: 9mm; }
section.sec:first-of-type { margin-top: 3mm; }
.keep { break-inside: avoid; page-break-inside: avoid; }
.item-wrap { break-inside: avoid; }
/* довгий пункт може переходити на наступну сторінку (інакше він цілим переїжджав і лишав півсторінки
   порожньою); від розриву посеред кількох рядків рятують orphans/widows, назва розділу не відривається
   завдяки break-after: avoid (26.11.2026) */
.item-wrap.long, .item-wrap.long p.item { break-inside: auto; }
p.item { orphans: 3; widows: 3; }
.sec-head { break-after: avoid; page-break-after: avoid; break-inside: avoid; page-break-inside: avoid; }   /* назва + вступ — разом (22.12.2026: англійською вступ «Основи» розривався між сторінками) */
.sec-head + .item-wrap.long p.item { orphans: 5; }
.item-wrap.long p.item:first-child:has(+ p.meaning) { break-inside: avoid; break-after: avoid; }
p.item:has(+ p.meaning) { break-after: avoid; break-inside: avoid; }   /* рядок дат транзиту — разом із текстом */
section.sec h2 { margin-top: 0; }
p.item.strong b { display: block; font-size: 12.5pt; margin: 3mm 0 1mm; }
i.image { color: #6a5d8f; }
.portrait { break-inside: avoid; }
.glyph { font-family: "Segoe UI Symbol", "Noto Sans Symbols 2", sans-serif; color: #8a3f16; font-weight: 400; }
p.item.meaning { margin-top: -1.2mm; }
.image-pic { vertical-align: middle; margin-right: 2mm; background: #f6f2fb; border-radius: 50%; padding: 1mm; }
.timeline { break-inside: avoid; margin: 2mm 0 4mm; }
.timeline svg { width: 100%; height: auto; }
.tl-title { font-weight: 600; margin: 2mm 0 1mm; }
.steps { margin: 0 0 2.5mm; font-size: 10pt; } .steps ul { margin: .8mm 0 0 5mm; padding: 0; }
.steps > b { display: block; break-after: avoid; page-break-after: avoid; }   /* назва — разом із першою порадою */
.steps li { margin: 0 0 1mm; line-height: 1.38; break-inside: avoid; }
.balance-pdf { break-inside: avoid; font-size: 9pt; zoom: .8; }
/* таблиці планет і домів щільніші, щоб стати під колесо на першій сторінці (26.11.2026) */
.columns h2 { margin-top: 3mm; }
.columns td, .columns th { padding: .75mm 1.6mm; font-size: 9.5pt; }
""" + elements_view.ELEMENTS_CSS_STATIC + synastry_view.SYNASTRY_CSS_STATIC


LONG_ITEM = 700   # символів: довший пункт у PDF може розриватися між сторінками


def _reading_html(reading, en=False, lang=None) -> str:
    """Розділ «Тлумачення» (reading — результат interpret.build_reading або, англійською, en_reading.build;
    іспанською — es_reading.build, lang="es", 28.12.2026)."""
    if not reading:
        return ""
    e = html.escape
    head = "Lectura" if lang == "es" else "Interprétation" if lang == "fr" else "Reading" if en else "Тлумачення"
    parts = ['<div class="page-break"></div>', f"<h1>{head}</h1>",
             f"<p class='muted'>{e(reading['summary'])}</p>"]
    if reading.get("portrait"):
        if lang == "es":                  # іспанський портрет — es_portrait (28.12.2026)
            import es_portrait
            parts.append(f'<div class="portrait">{es_portrait.portrait_html(reading["portrait"])}</div>')
        elif lang == "fr":                # французький портрет — fr_portrait (02.01.2027)
            import fr_portrait
            parts.append(f'<div class="portrait">{fr_portrait.portrait_html(reading["portrait"])}</div>')
        elif en:                          # англійський портрет — свої дані й свій HTML (en_portrait, 21.12.2026)
            import en_portrait
            parts.append(f'<div class="portrait">{en_portrait.portrait_html(reading["portrait"])}</div>')
        else:
            parts.append(f'<div class="portrait">{portrait.portrait_html(reading["portrait"])}</div>')
    parts.append(_sections_html(reading["sections"], en=en or None))
    if reading.get("free"):               # безкоштовна версія: наприкінці — що є в повному звіті
        parts.append(f"<h2>{e(texts_access.FREE_PDF_TITLE)}</h2><p class='locked'>{e(texts_access.FREE_PDF_TEXT)}</p>")
        parts += [f"<p class='locked'><b>{e(head)}.</b> {e(text)}</p>"
                  for head, text in texts_access.LOCK_TAB.values()]
    parts.append(f"<p class='muted'>{e(reading['disclaimer'])}</p>")
    return "\n".join(parts)


def _anchor(anchor_id):
    """Ціль внутрішнього переходу PDF. Chrome ставить ціль без верхнього поля сторінки (12 мм у @page): перехід
    приходив на 12 мм вище, у кінець попереднього пункту. Тому мітка стоїть на PAGE_MARGIN нижче початку блоку —
    перехід приходить точно на його заголовок (перевірено на сторінках PDF, 06.12.2026)."""
    return f"<span class='pdf-anchor' id='{anchor_id}'></span>"


def _sections_html(sections, en=None) -> str:     # en — мова значків у заголовках (None — за сторінкою)
    """Розділи тлумачення для PDF. Назва розділу (і вступ) склеєна з першим блоком у div.keep, який не
    розривається між сторінками: назва ніколи не лишається внизу аркуша окремо від тексту (25.11.2026)."""
    e = html.escape
    parts = []
    for section in sections:
        head = [f"<h2>{e(section['title'])}</h2>"]
        sec_id = cards.step_anchor(section["title"])          # сюди ведуть посилання на крок
        blocks = []
        if section.get("locked"):         # безкоштовна версія: лише опис того, що в повному звіті
            blocks += [f"<p class='locked'><b>{e(i['title'])}.</b> {e(i['text'])}</p>" for i in section["items"]]
        else:
            if section["intro"]:
                head.append(f"<p class='muted'>{e(section['intro'])}</p>")
            balance = ""
            if section.get("balance"):        # «Баланс стихій»: ті самі картки, що в застосунку, але без руху;
                # у PDF — після пунктів: великі картки на початку переїжджали на нову сторінку й лишали півсторінки порожньою
                balance = f'<div class="balance-pdf">{elements_view.elements_html(section["balance"], animated=False)}</div>'
            if section.get("view"):           # «Сумісність»: ті самі малюнки, що в застосунку, без руху
                blocks.append(f'<div class="balance-pdf">{synastry_view.render(section["view"], animated=False)}</div>')
            for item in section["items"]:
                title = f"<b>{glyphs.decorate_html(item['title'], en=en or None)}.</b> " if item["title"] else ""
                image = ""
                if item.get("image"):
                    # англійський образ — малюнок за українським підписом з тим самим ключем (як cards.item_html)
                    picture = emblems.img(emblems.picture_for(item.get("image_key") or item["image"]), 22,
                                          "image-pic", alt="" if item.get("image_key") else None)
                    label = item.get("image_label") or ("Image" if item.get("image_key") else "Образ")
                    image = f"<br><i class='image'>{picture}{label}: {e(item['image'])}</i>"
                level = f" {item['level']}" if item.get("level") else ""   # помітність дому
                if item.get("position") and item.get("meaning"):     # транзит: положення й тлумачення окремо
                    texts = item.get("meaning_parts") or [item["meaning"]]
                    body = "</p><p class='item meaning'>".join(e(x) for x in [item["position"], *texts])
                elif item.get("paragraphs"):                          # «Головне» (27.11.2026): кілька абзаців
                    modes = item.get("para_modes") or [""] * len(item["paragraphs"])     # PDF завжди повний
                    body = "</p><p class='item meaning'>".join(e(p) for p, m in zip(item["paragraphs"], modes)
                                                               if m != "short")
                else:
                    body = e(item["text"])
                steps = ""
                if item.get("steps"):                                 # «Що можна зробити:» — окремим блоком
                    steps = ("<div class='steps'><b>Що можна зробити:</b><ul>"
                             + "".join(f"<li>{f'<b>{e(k)}:</b> ' if k else ''}{e(v)}</li>"   # порожній підпис — те саме джерело
                                       for k, v in item["steps"]) + "</ul></div>")
                long = " long" if len(item.get("text") or "") + len(item.get("meaning") or "") > LONG_ITEM else ""
                body = cards.links_html(body, item.get("links"), pdf=True)      # «у кроці «…»» — перехід у PDF
                if item.get("why"):                     # «Чому так?» — у PDF одним дрібним рядком після порад
                    steps += f"<p class='why'><b>{e(W.PDF_TITLE)}</b> {e('; '.join(item['why']))}.</p>"
                anchor = _anchor(cards.anchor(item["key"])) if item.get("key") else ""
                blocks.append(f"<div class='item-wrap{long}'>{anchor}<p class='item{level}'>{title}{body}{image}</p>"
                              f"{steps}</div>")
            if balance:
                blocks.append(balance)
            if section.get("locked_more"):
                blocks.append(f"<p class='locked'>{e(section['locked_more'])}</p>")
        first, rest = blocks[:1], blocks[1:]
        if first and "item-wrap long" in first[0]:
            # довгий перший пункт не склеюємо з назвою в нерозривний блок (він переїхав би цілим),
            # а назву тримаємо біля його перших рядків через break-after: avoid
            parts.append(f'<section class="sec">{_anchor(sec_id)}<div class="sec-head">' + "".join(head) + "</div>"
                         + "".join(blocks) + "</section>")
        else:
            parts.append(f'<section class="sec">{_anchor(sec_id)}<div class="keep">' + "".join(head + first) + "</div>"
                         + "".join(rest) + "</section>")
        if section.get("minor"):           # «Квінтилі й напівсекстилі» — окремим підрозділом після основних
            parts.append(_sections_html([section["minor"]], en=en))
    return "\n".join(parts)


def _transits_html(tr) -> str:
    """Розділ «Транзити» (tr — результат transits.transits_reading)."""
    if not tr:
        return ""
    e = html.escape
    en = tr.get("en", False)                 # англійською — en_transits (22.12.2026)
    if tr.get("lang") == "es":               # іспанською — es_transits (28.12.2026)
        en = "es"
    if tr.get("lang") == "fr":               # французькою — fr_transits (02.01.2027)
        en = "fr"
    words = TRANSITS_ES if en == "es" else TRANSITS_FR if en == "fr" else TRANSITS_EN if en else TRANSITS_UK
    parts = ['<div class="page-break"></div>', f"<h1>{e(words['title'].format(date=tr['date_text']))}</h1>",
             f"<p class='muted'>{e(tr['summary'])}</p>"]
    if tr.get("no_time") and en:                # en — і "es"
        parts.append(f"<p class='muted'>{e(tr['no_time'])}</p>")
    if tr.get("svg"):
        parts.append(f'<div class="chart">{_fit_svg(tr["svg"])}</div>')
        parts.append(f"<p class='muted'>{e(words['wheel'].format(date=tr['date_text']))}</p>")
    timeline = tr.get("timeline") or {}
    if timeline.get("slow") or timeline.get("mars"):
        # назва й підпис — в одному нерозривному блоці з першим графіком, щоб не лишались унизу сторінки самі
        head = f"<h2>{e(words['graph'])}</h2><p class='muted'>{e(words['graph_note'])}</p>"
        for label, key in ((words["slow"], "slow"), (words["mars"], "mars")):
            if timeline.get(key):
                parts.append(f"<div class='timeline'>{_anchor(cards.anchor('timeline:' + key))}{head}"
                             f"<p class='tl-title'>{e(label)}</p>{timeline[key]}</div>")
                head = ""
    parts.append(_sections_html(_shorter_transits(tr["sections"], tr.get("date"), en)))
    return "\n".join(parts)


TRANSITS_UK = {"title": "Транзити на {date}", "wheel": "Внутрішнє коло — карта народження, зовнішнє — небо на {date}.",
               "graph": "Рік на графіку",
               "graph_note": "Смуга — коли транзит діє, кружечок — день точного аспекту, пунктир — обрана дата.",
               "slow": "Юпітер, Сатурн, Уран, Нептун, Плутон", "mars": "Марс"}
TRANSITS_EN = {"title": "Transits on {date}", "wheel": "Inner wheel — your birth chart, outer — the sky on {date}.",
               "graph": "The year on a chart",
               "graph_note": "A bar is when a transit is in effect, a dot is the day of the exact aspect, the dashed "
                             "line is the chosen date.",
               "slow": "Jupiter, Saturn, Uranus, Neptune, Pluto", "mars": "Mars"}
TRANSITS_ES = {"title": "Tránsitos del {date}", "wheel": "El círculo interior es tu carta natal; el exterior, el cielo "
                                                    "del {date}.",
               "graph": "El año en un gráfico",
               "graph_note": "Una barra es el tiempo en que un tránsito está en vigor; un punto, el día del aspecto "
                             "exacto; la línea de guiones, la fecha elegida.",
               "slow": "Júpiter, Saturno, Urano, Neptuno, Plutón", "mars": "Marte"}
TRANSITS_FR = {"title": "Transits du {date}", "wheel": "Le cercle intérieur est votre thème natal\u00a0; le cercle extérieur, le "
                                                   "ciel du {date}.",
               "graph": "L’année sur un graphique",
               "graph_note": "Une barre est le temps où un transit est en vigueur\u00a0; un point, le jour de l’aspect exact\u00a0; "
                             "la ligne en tirets, la date choisie.",
               "slow": "Jupiter, Saturne, Uranus, Neptune, Pluton", "mars": "Mars"}
REPEAT_NOTE_FR = "Ce transit est interprété plus haut, dans «\u00a0Le ciel à la date choisie\u00a0»."
MARS_MORE_FR = ("{n} autres transits de Mars jusqu’au {last}\u00a0: sur le graphique «\u00a0Mars\u00a0» plus haut et dans l’application "
                "(étape «\u00a0Votre année · transits\u00a0»).")
REPEAT_NOTE_ES = "Este tránsito se interpreta más arriba, en «El cielo en la fecha elegida»."
MARS_MORE_ES = ("{n} tránsitos más de Marte hasta el {last}: en el gráfico «Marte» de más arriba y en la aplicación "
                "(paso «Tu año · tránsitos»).")
REPEAT_NOTE_EN = "This transit is interpreted above, under “The sky on the chosen date”."
MARS_MORE_EN = "{n} more Mars transits until {last} — on the “Mars” chart above and in the app (the “Transits” step)."


MARS_PDF_DAYS = 92          # у PDF — транзити Марса, що починаються в найближчі 3 місяці
REPEAT_NOTE = "Тлумачення цього транзиту — вище, у розділі «Небо на обрану дату»."
MARS_MORE = ("Ще {n} Марса до {last} — на графіку «Марс» вище й у застосунку "
             "(крок «Транзити»).")


def _shorter_transits(sections, day, en=False):
    """Коротша версія транзитів для PDF (26.11.2026, рішення користувачки; у застосунку все без змін):
    1) у «Найближчих 12 місяцях» пара, вже розтлумачена в «Небі на обрану дату», — лише рядок дат і посилання;
    2) Марс — лише транзити, що починаються в найближчі MARS_PDF_DAYS днів, решта — одним рядком."""
    import datetime as _dt
    today = {(i.get("planet"), i.get("point"), i.get("aspect")) for s in sections for i in s["items"]
             if "orb" in i and "period" not in i}
    out = []
    for section in sections:
        items = section["items"]
        if not items or not all(i.get("period") for i in items):
            out.append(section)
            continue
        new = []
        if all(i.get("planet") == "Mars" for i in items) and day:
            limit = _dt.datetime.combine(day, _dt.time(), _dt.timezone.utc) + _dt.timedelta(days=MARS_PDF_DAYS)
            # start / end = None: період почався до розрахованого часу чи закінчиться після нього
            kept = [i for i in items if i["period"]["start"] is None or i["period"]["start"] < limit]
            rest = [i for i in items if i not in kept]
            new = kept
            if rest:
                last = max(i["period"]["end"] or i["period"]["exacts"][-1][0] for i in rest)
                if en == "es":
                    import es_transits
                    more = MARS_MORE_ES.format(n=len(rest), last=es_transits.fmt_day(transits._local_day(last)))
                    links = [{"text": "«Marte»", "step": section["title"], "key": "timeline:mars"}]
                elif en == "fr":
                    import fr_transits
                    last_day = fr_transits.fmt_day(transits._local_day(last))
                    more = (MARS_MORE_FR.format(n=len(rest), last=last_day) if len(rest) > 1 else
                            MARS_MORE_FR.replace("{n} autres transits", "Un autre transit").format(last=last_day))
                    links = [{"text": "«\u00a0Mars\u00a0»", "step": section["title"], "key": "timeline:mars"}]
                elif en:
                    import en_transits
                    more = MARS_MORE_EN.format(n=len(rest), last=en_transits.fmt_day(transits._local_day(last)))
                    links = [{"text": "“Mars”", "step": section["title"], "key": "timeline:mars"}]
                else:
                    more = MARS_MORE.format(n=transits.count_word(len(rest), "транзит", "транзити", "транзитів"),
                                            last=transits.fmt_day(last))
                    links = [{"text": "«Марс»", "step": section["title"], "key": "timeline:mars"}]
                new = kept + [{"title": "", "text": more, "links": links}]
        else:
            for i in items:
                if (i.get("planet"), i.get("point"), i.get("aspect")) in today and i.get("position"):
                    note = REPEAT_NOTE_ES if en == "es" else REPEAT_NOTE_FR if en == "fr" else REPEAT_NOTE_EN if en else REPEAT_NOTE
                    if en == "es":
                        import es_transits
                        link = es_transits.today_link(i["planet"], i["point"], i["aspect"])
                    elif en == "fr":
                        import fr_transits
                        link = fr_transits.today_link(i["planet"], i["point"], i["aspect"])
                    elif en:
                        import en_transits
                        link = en_transits.today_link(i["planet"], i["point"], i["aspect"])
                        link = dict(link, text="“The sky on the chosen date”")
                    else:
                        link = transits.today_link(i["planet"], i["point"], i["aspect"])
                    i = dict(i, meaning=note, meaning_parts=None, text=f"{i['position']} {note}", links=[link])
                new.append(i)
        out.append(dict(section, items=new))
    return out


def _solar_html(sr) -> str:
    """Розділ «Соляр» (sr — результат solar.solar_reading)."""
    if not sr:
        return ""
    e = html.escape
    if sr.get("en") or sr.get("lang") in ("es", "fr"):     # англійський, іспанський (28.12.2026), французький (02.01.2027)
        import en_solar
        import es_solar
        import fr_solar
        so = {"es": es_solar, "fr": fr_solar}.get(sr.get("lang"), en_solar)
        period = so.PERIOD.format(period=sr["period_text"])
        note = so.WHEEL_NOTE.format(place=sr["place"])
    else:
        period, note = f"Діє {sr['period_text']}.", f"Коло соляра: доми — для міста {sr['place']}."
    parts = ['<div class="page-break"></div>', f"<h1>{e(sr['title'])}</h1>",
             f"<p><b>{e(period)}</b> {e(sr['moment_text'])}</p>",
             f"<p class='muted'>{e(sr['summary'])}</p>"]
    if sr.get("svg"):
        parts.append(f'<div class="chart">{_fit_svg(sr["svg"])}</div>')
        parts.append(f"<p class='muted'>{e(note)}</p>")
    parts.append(_sections_html(sr["sections"]))
    return "\n".join(parts)


def _progressions_html(pr) -> str:
    """«Прогресії» (07.12.2026, pr — результат progressions.progressions_reading): вступ, подвійне коло й розділи."""
    if not pr:
        return ""
    import texts_progressions as TPR
    if pr.get("en"):                                  # англійською (22.12.2026)
        import texts_progressions_en as TPR
    elif pr.get("lang") == "es":                      # іспанською (28.12.2026)
        import texts_progressions_es as TPR
    elif pr.get("lang") == "fr":                      # французькою (02.01.2027)
        import texts_progressions_fr as TPR
    e = html.escape
    parts = ['<div class="page-break"></div>', f"<h1>{e(pr['title'])}</h1>", f"<p>{e(pr['intro'])}</p>",
             f"<p class='muted'>{e(pr['accuracy'])}</p>"]
    if pr.get("svg"):
        parts.append(f'<div class="chart">{_fit_svg(pr["svg"])}</div>')
        parts.append(f"<p class='muted'>{e(TPR.WHEEL_NOTE.format(date=pr['date_text']))}</p>")
    parts.append(_sections_html(pr["sections"]))
    return "\n".join(parts)


def _year_html(yr) -> str:
    """«Рік по місяцях» (06.12.2026): як «Повністю»; минулий місяць — лише головне. Безкоштовна версія — дати й
    назви подій по місяцях, поточний місяць як зразок і картка повного звіту."""
    if not yr:
        return ""
    import texts_year as TY
    if yr.get("en"):                                  # англійською (22.12.2026)
        import texts_year_en as TY
    elif yr.get("lang") == "es":                      # іспанською (28.12.2026)
        import texts_year_es as TY
    elif yr.get("lang") == "fr":                      # французькою (02.01.2027)
        import texts_year_fr as TY
    e = html.escape
    parts = ['<div class="page-break"></div>', f"<h1>{e(yr['title'])}</h1>",
             f"<p><b>{e(TY.PERIOD.format(period=yr['period_text']))}</b> {e(TY.INTRO)}</p>"]
    if yr.get("free"):
        if yr.get("sample"):
            parts.append(f"<p class='muted'>{e(TY.FREE_SAMPLE)}</p>")
            parts.append(_sections_html([{"title": yr["sample"]["title"], "intro": "", "items": [
                {**yr["sample"], "title": ""}]}]))
        parts.append(f"<p class='locked'><b>{e(yr['lock'][0])}.</b> {e(yr['lock'][1])}</p>")
        for m in yr["months"]:
            events = "; ".join(m["events"]) or TY.NO_EVENTS
            parts.append(f"<p class='item'><b>{e(m['title'])}.</b> {glyphs.decorate_html(e(events))}</p>")
        return "\n".join(parts)
    sections = []
    for m in yr["months"]:
        item = {**m, "title": ""}
        if m["past"]:                       # минулий місяць — лише головне
            item = {**item, "paragraphs": m["paragraphs"][:1], "para_modes": [""], "steps": [],
                    "why": [], "text": m["paragraphs"][0] if m["paragraphs"] else ""}
        title = m["title"] + (f" ({TY.PDF_PAST})" if m["past"] else "")
        sections.append({"title": title, "intro": "", "items": [item]})
    parts.append(_sections_html(sections))
    return "\n".join(parts)


def _month_html(mo, free=False) -> str:
    """«Ваш місяць» (18.12.2026, регрешн: у PDF його не було). Сітку з кліками папір не передасть, тож — дні з подіями
    по черзі: день, куди йде Місяць, події з текстами й порадами, як у застосунку. Дні без подій — одним рядком
    наприкінці. Безкоштовна версія — лише назви подій і картка повного звіту (як на сторінці)."""
    if not mo:
        return ""
    import cards
    en = mo.get("en", False)                 # англійською — en_month (22.12.2026)
    es = mo.get("lang") == "es"              # іспанською — es_month (28.12.2026)
    if es:
        import texts_month_es as TM
        from texts_seo_es import MONTHS_LOW
    elif mo.get("lang") == "fr":             # французькою — fr_month (02.01.2027)
        import texts_month_fr as TM
        import texts_seo_fr
    elif en:
        import texts_month_en as TM
        from texts_seo_en import MONTHS_NOM
    else:
        import texts_month as TM
    e = html.escape
    parts = ['<div class="page-break"></div>', f"<h1>{e(mo['title'])}</h1>",
             f"<p><b>{e(mo['date_text'])}.</b> {e(TM.LEAD)}</p>"]
    if mo.get("no_time"):
        parts.append(f"<p class='muted'>{e(mo['no_time'])}</p>")
    quiet, sections = [], []
    for d in mo["days"]:
        day = d["day"]
        if es:
            head = f"{TM.WEEKDAYS_FULL[day.weekday()].capitalize()}, {day.day} de {MONTHS_LOW[day.month - 1]}"
            short = f"{day.day} de {MONTHS_LOW[day.month - 1]}"
        elif mo.get("lang") == "fr":
            short = texts_seo_fr.day_text(day, day.year)
            head = f"{TM.WEEKDAYS_FULL[day.weekday()].capitalize()} {short}"
        elif en:
            head = f"{TM.WEEKDAYS_FULL[day.weekday()]}, {MONTHS_NOM[day.month - 1]} {day.day}"
            short = f"{MONTHS_NOM[day.month - 1]} {day.day}"
        else:
            head = f"{cards.MONTH_WEEKDAYS[day.weekday()].capitalize()}, {day.day} {cards.MONTH_GEN[day.month - 1]}"
            short = f"{day.day} {cards.MONTH_GEN[day.month - 1]}"
        if not d["events"]:
            quiet.append(short)
            continue
        if free:
            titles = "; ".join(glyphs.plain(ev["title"]) for ev in d["events"])
            parts.append(f"<p class='item'><b>{e(head)}.</b> {glyphs.decorate_html(e(titles))}</p>")
            continue
        sections.append({"title": head, "intro": d["moon"], "items": d["events"]})
    if sections:
        parts.append(_sections_html(sections))
    if quiet:
        if en or mo.get("lang"):          # англійською й іспанською — одним реченням (23.12.2026)
            parts.append(f"<p class='muted'>{e(TM.QUIET_DAYS.format(days=', '.join(quiet)))}</p>")
        else:
            parts.append(f"<p class='muted'>{e(TM.QUIET_DAY)} — {e(', '.join(quiet))}.</p>")
    if free:
        parts.append(f"<p class='locked'>{e(TM.FREE_TEXT)}</p>")
    parts.append(f"<p class='muted'>{e(TM.ACCURACY)}</p>")
    return "\n".join(parts)


def _retro_html(rt) -> str:
    """«Календар ретроградності» (18.12.2026, регрешн): та сама сторінка, що в застосунку (смуга на 12 місяців і
    картки циклів — HTML без SVG і скриптів), без посилань-переходів і зірочок; кольори смуги друкуються."""
    if not rt:
        return ""
    import retro
    TR = retro._T(rt.get("en"))           # англійською — texts_retro_en (22.12.2026)
    e = html.escape
    body = retro.page_html(rt, today=rt["start"])
    # переходи до карток — звичайні span: розташування відрізків смуги (style) і підказки лишаються
    body = re.sub(r'<a class="nc-link (nc-rt-go[^"]*)" href="#" data-nc-step="[^"]*" data-nc-to="[^"]*"',
                  r'<span class="\1"', body)
    body = body.replace("</a>", "</span>")
    return "\n".join(['<div class="page-break"></div>', f"<h1>{e(TR.TITLE)}</h1>", f"<p>{e(TR.LEAD)}</p>",
                      '<div class="retro-pdf" style="-webkit-print-color-adjust: exact; print-color-adjust: exact;">',
                      retro.RETRO_CSS, body, "</div>", f"<p class='muted'>{e(TR.NOTE)}</p>"])


def _synastry_html(syn) -> str:
    """Розділ «Сумісність» (syn — результат synastry.synastry_reading)."""
    if not syn:
        return ""
    e = html.escape
    parts = ['<div class="page-break"></div>', f"<h1>{e(syn['title'])}</h1>", f"<p class='muted'>{e(syn['summary'])}</p>"]
    if syn.get("svg"):
        parts.append(f'<div class="chart">{_fit_svg(syn["svg"])}</div>')
        wheel_note = ("The inner wheel is your chart, the outer one is {other}'s." if syn.get("en")
                      else "Внутрішнє коло — ваша карта, зовнішнє — карта: {other}.")
        parts.append(f"<p class='muted'>{e(wheel_note.format(other=syn['other']))}</p>")
    has_comp = syn.get("composite") is not None
    parts.append(_sections_html(syn["sections"][:-1] if has_comp else syn["sections"]))
    if has_comp:                          # композит — зі своїм колом перед текстом
        if syn.get("composite_svg"):
            parts.append(f'<div class="chart">{_fit_svg(syn["composite_svg"])}</div>')
            parts.append(f"<p class='muted'>{e(syn.get('composite_note', texts_synastry.COMPOSITE_WHEEL_NOTE))}</p>")
        parts.append(_sections_html(syn["sections"][-1:]))
    return "\n".join(parts)


LABELS = {         # підписи першої сторінки: українські й англійські (PDF англійською — 22.12.2026)
    "uk": {"date": "Дата народження", "time": "Місцевий час", "place": "Місце", "coords": "Координати",
           "tz": "Часовий пояс", "houses": "Система домів", "cusps": "Куспіди домів", "planets": "Планети й точки",
           "major": "Аспекти (основні)", "all": "Аспекти (усі)", "title": "Натальна карта: {name}",
           "footer": "Розрахунок: Swiss Ephemeris (через Kerykeion). Тропічний зодіак, геоцентричні положення."},
    "en": {"date": "Date of birth", "time": "Local time", "place": "Place", "coords": "Coordinates",
           "tz": "Time zone", "houses": "House system", "cusps": "House cusps", "planets": "Planets and points",
           "major": "Aspects (major)", "all": "Aspects (all)", "title": "Birth chart: {name}",
           "footer": "Calculated with Swiss Ephemeris (via Kerykeion). Tropical zodiac, geocentric positions."},
    "es": {"date": "Fecha de nacimiento", "time": "Hora local", "place": "Lugar", "coords": "Coordenadas",
           "tz": "Zona horaria", "houses": "Sistema de casas", "cusps": "Cúspides de las casas",
           "planets": "Planetas y puntos", "major": "Aspectos (mayores)", "all": "Aspectos (todos)",
           "title": "Carta natal: {name}",
           "footer": "Calculado con Swiss Ephemeris (a través de Kerykeion). Zodíaco tropical, posiciones geocéntricas."},
    "fr": {"date": "Date de naissance", "time": "Heure locale", "place": "Lieu", "coords": "Coordonnées",
           "tz": "Fuseau horaire", "houses": "Système de maisons", "cusps": "Cuspides des maisons",
           "planets": "Planètes et points", "major": "Aspects (majeurs)", "all": "Aspects (tous)",
           "title": "Thème natal\u00a0: {name}",
           "footer": "Calculé avec Swiss Ephemeris (via Kerykeion). Zodiaque tropical, positions géocentriques."},
}


def build_report_html(subject, aspects, svg, meta, major_only=True, reading=None, transits=None, solar=None,
                      synastry=None, year=None, progressions=None, month=None, retro=None, free=False,
                      en=False, lang=None) -> str:
    """meta: name, date_text, time_text, place, coords, tz_label, offset_text, house_system, notes (список рядків).
    en=True — PDF англійського застосунку: англійські підписи, тлумачення вже англійське (en_reading), а
    решту (таблиці, назви систем домів, примітки часу) перекладає той самий словник, що й сторінку
    (texts_app_en через i18n.tr). Розділи, яких англійською ще немає, app.py сюди не передає.
    lang="es" (28.12.2026, етап 5 іспанської версії) — так само іспанською: тлумачення з es_reading, решта — словник
    texts_app_es; поки що лише карта й тлумачення (решту кроків іспанською ще не перекладено)."""
    e = html.escape
    lang = lang or ("en" if en else "uk")
    L = LABELS[lang]
    facts = [
        (L["date"], meta["date_text"]), (L["time"], meta["time_text"]),
        (L["place"], meta["place"]), (L["coords"], meta["coords"]),
        (L["tz"], f'{meta["tz_label"]} ({meta["offset_text"]})'),
        (L["houses"], meta["house_system"]),
    ]
    facts_html = "".join(f"<tr><td>{e(k)}</td><td>{e(str(v))}</td></tr>" for k, v in facts)
    import notime
    import texts_notime as TN
    info = notime.of(subject)             # час народження невідомий (notime.py): без домів, орбіси — межами
    if info and lang == "es":
        import es_notime
        banner = es_notime.banner(info)
    elif info and lang == "fr":
        import fr_notime
        banner = fr_notime.banner(info)
    elif info and en:
        import en_notime
        banner = en_notime.banner(info)
    else:
        banner = info and notime.banner(info)
    notes = list(meta.get("notes") or []) + ([banner] if info else [])
    notes_html = "".join(f"<div class='note'>{e(n)}</div>" for n in notes)
    houses_html = (f"<h2>{e(L['cusps'])}</h2><p class='muted'>{e(TN.NO_HOUSES_TABLE)}</p>" if info
                   else _table(L["cusps"], nc.houses_table(subject)))
    aspects_title = L["major"] if major_only else L["all"]
    title = e(L["title"].format(name=meta["name"]))
    page = fix_links(f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}</style></head><body>
<h1>{title}</h1>
<table class="facts">{facts_html}</table>
{notes_html}
<div class="chart">{_fit_svg(svg)}</div>
<div class="columns">
  <div>{_table(L["planets"], nc.planets_table(subject))}</div>
  <div>{houses_html}</div>
</div>
{_orbs(_table(aspects_title, nc.aspects_table(aspects, major_only, ranges=info and info["ranges"])), lang)}
{_orbs(_table(texts_minor.TABLE_TITLE, nc.minor_table(subject)), lang)}
{_reading_html(reading, en, lang)}
{_transits_html(transits)}
{_month_html(month, free)}
{_retro_html(retro)}
{_solar_html(solar)}
{_year_html(year)}
{_progressions_html(progressions)}
{_synastry_html(synastry)}
<footer>{e(L["footer"])}</footer>
</body></html>""")
    if lang == "es":
        page = spanish_page(page)
    elif lang == "fr":
        page = french_page(page)
    elif en:
        page = english_page(page)
    return page


def english_page(page):
    """Решта українських рядків англійського PDF — через словник застосунку (той самий, що на сторінці).
    Коментарі CSS (українською) прибираються; що лишилося кирилицею — у i18n.MISSING (його ловить тест)."""
    import i18n
    return i18n.tr(i18n.strip_comments(page), html_mode=True, where="pdf", force_en=True)


def spanish_page(page):
    """Те саме для іспанського PDF: решта українських рядків — через texts_app_es (28.12.2026)."""
    import i18n
    return i18n.tr(i18n.strip_comments(page), html_mode=True, where="pdf", to="es")


def french_page(page):
    """Те саме для французького PDF — через texts_app_fr (02.01.2027); двокрапка — після нерозривного пробілу."""
    import i18n
    page = i18n.strip_comments(page).replace(W.RULE, "Règle\u00a0: ")     # інакше «: …» забирає шаблон словника
    page = i18n.tr(page, html_mode=True, where="pdf", to="fr")
    page = re.sub("(?<=[^\\s\u00a0>]):(?=</b>)", "\u00a0:", page)
    return re.sub("(<i class='image'>(?:<img[^>]*>)?Image):", "\\1\u00a0:", page)


def fix_links(page):
    """Посилання PDF на пункт, якого в цьому звіті немає (напр. безкоштовна версія), веде на його розділ;
    немає й розділу — лишається звичайним текстом."""
    ids = set(re.findall(r"""\bid=['"]([^'"]+)['"]""", page))

    def one(m):
        target, fallback, inner = m.group(1), m.group(2), m.group(3)
        if target in ids:
            return f'<a class="nc-link" href="#{target}">{inner}</a>'
        if fallback in ids:
            return f'<a class="nc-link" href="#{fallback}">{inner}</a>'
        return inner
    return re.sub(r'<a class="nc-link" href="#([^"]+)" data-fallback="#([^"]+)">(.*?)</a>', one, page, flags=re.S)


def html_to_pdf(html_text: str, timeout: int = 90) -> bytes:
    """Перетворює HTML на PDF через Edge/Chrome у прихованому режимі."""
    browsers = find_browsers()
    if not browsers:
        raise PdfError("Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб сформувати PDF. "
                       "Завантажте карту як SVG або встановіть один із цих браузерів.")
    problems = []
    with tempfile.TemporaryDirectory(prefix="natal_pdf_", ignore_cleanup_errors=True) as tmp:
        src = Path(tmp) / "report.html"
        src.write_text(html_text, encoding="utf-8")
        attempt = 0
        # Пробуємо кожен браузер у новому й старому прихованому режимі: на різних комп'ютерах спрацьовує різне.
        for browser in browsers:
            for mode in ("--headless=new", "--headless"):
                attempt += 1
                out, profile = Path(tmp) / f"report{attempt}.pdf", Path(tmp) / f"profile{attempt}"
                command = [browser, mode, *browser_flags(),
                           "--no-pdf-header-footer", f"--user-data-dir={profile}",
                           f"--print-to-pdf={out}", src.as_uri()]
                label = f"{Path(browser).stem} {mode}"
                try:
                    done = subprocess.run(command, capture_output=True, timeout=timeout, stdin=subprocess.DEVNULL)
                except subprocess.TimeoutExpired:
                    problems.append(f"{label}: не встиг за {timeout} с")
                    continue
                except OSError as exc:
                    problems.append(f"{label}: не запустився ({exc})")
                    continue
                if out.exists() and out.stat().st_size > 0:
                    return out.read_bytes()
                tail = " ".join((done.stderr or b"").decode("utf-8", "replace").split())[-200:]
                problems.append(f"{label}: код завершення {done.returncode}. {tail}".strip())
    raise PdfError("Браузер не створив PDF. Подробиці: " + " | ".join(problems))


def build_pdf(subject, aspects, svg, meta, major_only=True, reading=None, transits=None, solar=None,
              synastry=None, year=None, progressions=None, month=None, retro=None,
              free=False, en=False, lang=None) -> bytes:   # нові параметри — лише в кінці: app.py передає попередні позиційно
    return html_to_pdf(build_report_html(subject, aspects, svg, meta, major_only, reading, transits, solar, synastry,
                                         year, progressions, month, retro, free, en, lang))


def safe_filename(name: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|\s]+', "_", (name or "").strip()).strip("_.")
    return f"natal_{cleaned or 'chart'}.pdf"
