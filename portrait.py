"""«Портрет карти»: ключові слова, опори й смужки стихій, хрестів і півкуль одним блоком.

Повертає готовий HTML із вбудованими стилями, тож той самий блок показується і в застосунку, і в PDF.
"""
import html

import emblems
import glyphs
from site_theme import var
from interpret import SIGN_LOC
from texts_base import SIGN_SYMBOL
import texts_base_art as ART

ELEMENT_COLORS = {"вогонь": "#d9534f", "земля": "#8d6e3f", "повітря": "#4a90c2", "вода": "#2a9d8f"}
MODALITY_COLORS = {"кардинальний": "#7e57c2", "фіксований": "#5c6bc0", "мутабельний": "#26a69a"}
HEMI_LABELS = [("above", "над горизонтом"), ("below", "під горизонтом"),
               ("east", "схід: «я сам»"), ("west", "захід: «через інших»")]
HEMI_COLOR = "#8a93a6"

INK, MUTED, LINE, CHIP_BG = (var("ink"), var("muted"), var("line"), var("soft2"))   # теми — site_theme
CARD_BG = var("card")
ACCENT = var("accent")


def _bar(label, n, total, color):
    width = round(100 * n / total) if total else 0
    return (f'<div style="display:flex;align-items:center;gap:8px;margin:3px 0;font-size:13px;">'
            f'<div style="width:118px;color:{MUTED};">{html.escape(label)}</div>'
            f'<div style="flex:1;background:{LINE};border-radius:4px;height:10px;">'
            f'<div style="width:{width}%;background:{color};height:10px;border-radius:4px;"></div></div>'
            f'<div style="width:22px;text-align:right;color:{INK};font-variant-numeric:tabular-nums;">{n}</div></div>')


def _column(title, rows):
    return (f'<div style="flex:1;min-width:210px;">'
            f'<div style="font-weight:600;font-size:13px;color:{INK};margin-bottom:4px;">{html.escape(title)}</div>'
            + "".join(rows) + "</div>")


CARD = (f"flex:1 1 200px;min-width:190px;background:{CARD_BG};border:1px solid {LINE};border-radius:12px;"
        "padding:12px 14px;display:flex;gap:12px;align-items:flex-start;break-inside:avoid;")
EMBLEM_BOX = "flex:0 0 auto;width:60px;height:60px;border-radius:50%;background:#f6f2fb;display:flex;" \
             "align-items:center;justify-content:center;"


def symbol_card(emblem_name, heading, text, glyph_heading=False, count=1):
    """Картка-символ: малюнок образу в колі, заголовок і короткий текст.
    count > 1 — підсилена опора (той самий образ у карті кілька разів): яскравіша рамка, подвійне коло, «×2»."""
    picture = emblems.img(emblem_name, 44)
    head = glyphs.decorate_html(heading) if glyph_heading else html.escape(heading)
    card, box = CARD, EMBLEM_BOX
    if count > 1:
        card = CARD.replace(f"border:1px solid {LINE}", f"border:2px solid {ACCENT}")
        box += f"box-shadow:0 0 0 3px {CARD_BG},0 0 0 5px {ACCENT};"
        head += (f' <span title="{html.escape(ART.PORTRAIT_SUPPORT_TWICE)}" style="display:inline-block;'
                 f'margin-left:4px;padding:0 7px;border-radius:9px;background:{ACCENT};color:{CARD_BG};'
                 f'font-size:12px;font-weight:700;line-height:18px;vertical-align:1px;">×{count}</span>')
    return (f'<div class="nc-sym-card{" nc-sym-strong" if count > 1 else ""}" style="{card}">'
            + (f'<div class="nc-sym-pic" style="{box}">{picture}</div>' if picture else "")
            + f'<div><div style="font-weight:600;font-size:14px;color:{INK};margin-bottom:2px;">{head}</div>'
              f'<div style="font-size:13px;color:{MUTED};line-height:1.4;">{html.escape(text)}</div></div></div>')


def cards_row(cards):
    return f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin:4px 0 12px;">{"".join(cards)}</div>'


POINT_KEY = {"Сонце": "sun", "Місяць": "moon", "Асцендент": "ascendant"}


def _cap(text):
    return text[0].upper() + text[1:]


def _plain(image):
    """«Вітер, що гортає сторінки.» → «вітер, що гортає сторінки» (для речення)."""
    return image.rstrip(".")[0].lower() + image.rstrip(".")[1:]


def big_three_html(big_three, images=None, taken=()):
    """Сонце, Місяць, асцендент: образ із «Головного» і свій малюнок до нього (28.11.2026).
    Без образів (старі дані) — символ знака, як раніше."""
    cards = []
    for label, sign in big_three:
        heading = f"{label} {SIGN_LOC[sign]}"
        image = (images or {}).get(POINT_KEY[label])
        if image:
            cards.append(symbol_card(emblems.picture_for(image), heading, image, glyph_heading=True))
        else:
            cards.append(symbol_card(SIGN_SYMBOL[sign], heading, _cap(SIGN_SYMBOL[sign]), glyph_heading=True))
    return cards_row(cards)


def summary_text(data):
    """«Портрет словами»: образи Сонця, Місяця й асцендента, опори, переважна стихія й хрест."""
    parts = []
    images = data.get("images")
    if images and "ascendant" in images:
        parts.append(ART.PORTRAIT_IMAGES.format(sun=_plain(images["sun"]), moon=_plain(images["moon"]),
                                                asc=_plain(images["ascendant"])))
    elif images:                      # без часу народження (notime.py): Асцендента немає, світило — якщо відоме
        import texts_notime as TN
        if images.get("sun") and images.get("moon"):
            parts.append(TN.PORTRAIT_TWO.format(sun=_plain(images["sun"]), moon=_plain(images["moon"])))
        elif images.get("sun") or images.get("moon"):
            parts.append((TN.PORTRAIT_SUN if images.get("sun") else TN.PORTRAIT_MOON).format(
                image=_plain(images.get("sun") or images["moon"])))
    names = [f"«{_cap(p['symbol'])}»" for p in data.get("supports") or [] if p.get("symbol")]
    if names:
        listed = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " і " + names[-1]
        parts.append(ART.PORTRAIT_PILLARS.format(pillars=listed))
    el = data.get("elements") or {}
    if el:
        top = max(el, key=el.get)
        parts.append(ART.PORTRAIT_ELEMENT.format(name=ART.PORTRAIT_ELEMENT_GEN[top], n=el[top],
                                                 short=ART.PORTRAIT_ELEMENT_SHORT[top]) if el[top] >= 5
                     else ART.PORTRAIT_ELEMENT_EVEN)
    mo = data.get("modalities") or {}
    if mo:
        top = max(mo, key=mo.get)
        leaders = [m for m, n in mo.items() if n == mo[top]]
        parts.append(ART.PORTRAIT_MODALITY.format(adj=top, n=mo[top],
                                                  short=ART.PORTRAIT_MODALITY_SHORT[top])
                     if mo[top] >= 5 and len(leaders) == 1 else ART.PORTRAIT_MODALITY_EVEN)
    return " ".join(parts)


def keywords_html(words):
    """Опорні риси портрета — рядком слів через «·», без рамок-«кнопок» (правка користувачки 28.11.2026)."""
    dot = f'<span style="color:{ACCENT};margin:0 .45em;">·</span>'
    line = f' {dot} '.join(f'<span style="white-space:nowrap;">{html.escape(w)}</span>' for w in words)
    return (f'<div style="margin:2px 0 14px;padding:10px 0 12px;border-top:1px solid {LINE};'
            f'border-bottom:1px solid {LINE};">'
            f'<div style="font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:{MUTED};'
            f'margin-bottom:4px;">{html.escape(ART.PORTRAIT_KEYWORDS_TITLE)}</div>'
            f'<div style="font-size:17px;line-height:1.55;color:{INK};font-style:italic;">{line}</div>'
            f'<div style="font-size:12px;color:{MUTED};margin-top:4px;">{html.escape(ART.PORTRAIT_KEYWORDS_NOTE)}</div>'
            f'</div>')


def supports_html(supports):
    """Три опори особистості — картки з образом-символом."""
    cards = []
    for n, p in enumerate(supports, 1):
        name = p.get("symbol") or ""
        heading = f"{n}. «{name[0].upper()}{name[1:]}»" if name else f"{n}."
        text = p["text"][0].upper() + p["text"][1:]
        cards.append(symbol_card(name, heading, text, count=p.get("count", 1)))
    return cards_row(cards)


def portrait_html(data, title=True) -> str:
    """data: keywords, pillars (рядки), supports (опори з символами), big_three (світила й асцендент),
    elements, modalities, hemispheres (лічильники з 10 планет). title=False — у застосунку: над блоком уже стоїть
    заголовок кроку «Портрет карти», двічі поспіль він не потрібен (09.12.2026); у PDF заголовок лишається."""
    chips = keywords_html(data["keywords"])
    summary = summary_text(data)
    if data.get("supports"):
        pillars_block = supports_html(data["supports"])
    else:
        items = "".join(f'<li style="margin:2px 0;">{html.escape(p)}</li>' for p in data["pillars"])
        pillars_block = f'<ol style="margin:0 0 10px 18px;padding:0;font-size:13.5px;line-height:1.45;">{items}</ol>'
    big_three = ""
    if data.get("big_three"):
        names = [label for label, _ in data["big_three"]]
        heading = "Сонце, Місяць і асцендент" if len(names) == 3 else (" й ".join(names) if len(names) == 2
                                                                        else names[0])
        big_three = (f'<div style="font-weight:600;font-size:13px;margin:4px 0 2px;">{heading}</div>'
                     + big_three_html(data["big_three"], data.get("images")))
    # без часу народження планета, що того дня змінила знак, лишає стихії й хрести непорахованими: заголовків без смужок
    # не показуємо
    elements = (_column("Стихії (10 планет)", [_bar(k, n, 10, ELEMENT_COLORS[k]) for k, n in data["elements"].items()])
                if data["elements"] else "")
    modalities = (_column("Хрести", [_bar(k, n, 10, MODALITY_COLORS[k]) for k, n in data["modalities"].items()])
                  if data["modalities"] else "")
    hemi = (_column("Півкулі", [_bar(label, data["hemispheres"][k], 10, HEMI_COLOR) for k, label in HEMI_LABELS])
            if data.get("hemispheres") else "")      # без часу народження півкуль немає (вони — за домами)
    return (f'<div style="font-family:\'Segoe UI\',Arial,sans-serif;color:{INK};border:1px solid {LINE};'
            f'border-radius:10px;padding:14px 16px;margin:6px 0 12px;background:{CARD_BG};">'
            + ('<div style="font-weight:700;font-size:16px;margin-bottom:8px;">Портрет карти</div>' if title else "")
            + (f'<p style="font-size:15px;line-height:1.6;margin:0 0 12px;color:{INK};">{html.escape(summary)}</p>'
               if summary else "")
            + f'{chips}'
            f'{big_three}'
            f'<div style="font-weight:600;font-size:13px;margin:4px 0 2px;">Опори особистості</div>'
            f'{pillars_block}'
            f'<div style="display:flex;flex-wrap:wrap;gap:18px;">{elements}{modalities}{hemi}</div></div>')
