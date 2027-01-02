"""Таймлайн транзитів на 12 місяців — малюнок SVG.

Нічого не рахує: бере ті самі періоди, що й текстові розділи (transits.periods_around — дати від бібліотеки),
і лише розкладає їх по осі часу. Один рядок — одна пара «планета неба → точка карти»; смуга — час,
коли аспект в орбісі; кружечок — день точного аспекту. Той самий SVG показується в застосунку й у PDF.
"""
import html
from datetime import timedelta

import natal_core as nc
import glyphs
import transits as tr

COLORS = {"conj": "#7b5ea7", "soft": "#2a9d8f", "hard": "#d1495b"}
LEGEND = [("conj", "з'єднання"), ("soft", "гармонійний (тригон, секстиль)"), ("hard", "напружений (квадрат, опозиція)")]
EN_LEGEND = [("conj", "conjunction"), ("soft", "harmonious (trine, sextile)"), ("hard", "tense (square, opposition)")]
EN_EXACT = "exact aspect"
ES_LEGEND = [("conj", "conjunción"), ("soft", "armónico (trígono, sextil)"), ("hard", "tenso (cuadratura, oposición)")]
ES_EXACT = "aspecto exacto"
FR_LEGEND = [("conj", "conjonction"), ("soft", "harmonieux (trigone, sextile)"), ("hard", "tendu (carré, opposition)")]
FR_EXACT = "aspect exact"
FR_MONTHS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
ES_MONTHS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
EN_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_SHORT = ["січ", "лют", "бер", "кві", "тра", "чер", "лип", "сер", "вер", "жов", "лис", "гру"]
INK, MUTED, GRID, ZEBRA = "#2b2f3a", "#6b7080", "#e4e1ea", "#f7f5fa"
FONT = "'Segoe UI', 'Segoe UI Symbol', 'Noto Sans Symbols 2', Arial, sans-serif"

WIDTH, LABEL_W, RIGHT_PAD = 920, 230, 14
TOP, ROW_H, BAR_H = 58, 26, 14


def rows_for(periods, day, mars=False):
    """Періоди, що зачіпають 12 місяців від дати, згруповані в рядки (пара планета → точка),
    у порядку появи першого періоду — так само, як у текстовому розділі."""
    last = day + timedelta(days=tr.AHEAD_DAYS)
    rows = {}
    ahead = [p for p in periods
             if (p["planet"] == "Mars") == mars
             and (p["end"] is None or tr._local_day(p["end"]) >= day)
             and (p["start"] is None or tr._local_day(p["start"]) <= last)]
    for p in sorted(ahead, key=lambda p: (p["start"] is not None, p["start"] and tr._local_day(p["start"]),
                                          p["exacts"][0][0])):
        rows.setdefault((p["planet"], p["point"]), []).append(p)
    return rows


def bar_span(period, day):
    """Видима частина періоду: від max(початок, дата) до min(кінець, дата + 365 днів)."""
    last = day + timedelta(days=tr.AHEAD_DAYS)
    start = tr._local_day(period["start"]) if period["start"] else day
    end = tr._local_day(period["end"]) if period["end"] else last
    return max(start, day), min(end, last)


def timeline_svg(periods, day, mars=False, today_pairs=(), en=False):
    """en — English labels (22.12.2026, en_transits): legend, months, names, tooltips and the step a bar opens.
    en="es" — Spanish labels (28.12.2026, es_transits)."""
    rows = rows_for(periods, day, mars)
    if not rows:
        return ""
    e = html.escape
    if en == "es":
        import es_transits as ET
        import texts_transits_es as TE
        legend, exact_word, months = ES_LEGEND, ES_EXACT, ES_MONTHS
        name, title, line, titles = ET.NAME.get, ET.title_of, ET.period_line, TE
    elif en == "fr":                       # французькою (02.01.2027, fr_transits)
        import fr_transits as ET
        import texts_transits_fr as TE
        legend, exact_word, months = FR_LEGEND, FR_EXACT, FR_MONTHS
        name, title, line, titles = ET.NAME.get, ET.title_of, ET.period_line, TE
    elif en:
        import en_transits as ET
        import texts_transits_en as TE
        legend, exact_word, months = EN_LEGEND, EN_EXACT, EN_MONTHS
        name, title, line, titles = ET.NAME.get, ET.title_of, ET.period_line, TE
    else:
        legend, exact_word, months = LEGEND, "точний аспект", MONTHS_SHORT
        name, title, line, titles = nc.PLANET_UK.get, tr.title_of, tr.period_line, tr.T
    span = WIDTH - LABEL_W - RIGHT_PAD

    def x(d):
        return LABEL_W + span * (d - day).days / tr.AHEAD_DAYS

    height = TOP + ROW_H * len(rows) + 8
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" '
           f'height="{height}" role="img" style="font-family:{FONT};">']

    # легенда
    lx = 4
    for nature, label in legend:
        out.append(f'<rect x="{lx}" y="6" width="22" height="10" rx="5" fill="{COLORS[nature]}"/>'
                   f'<text x="{lx + 28}" y="15" font-size="12" fill="{MUTED}">{e(label)}</text>')
        lx += 36 + 6.6 * len(label)
    out.append(f'<circle cx="{lx + 6}" cy="11" r="4.5" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
               f'<text x="{lx + 16}" y="15" font-size="12" fill="{MUTED}">{exact_word}</text>')

    # смугасті рядки
    for n in range(len(rows)):
        if n % 2 == 0:
            out.append(f'<rect x="0" y="{TOP + n * ROW_H}" width="{WIDTH}" height="{ROW_H}" fill="{ZEBRA}"/>')

    # сітка місяців
    first = day.replace(day=1)
    month = (first.replace(day=28) + timedelta(days=4)).replace(day=1)
    last = day + timedelta(days=tr.AHEAD_DAYS)
    while month <= last:
        mx = x(month)
        label = months[month.month - 1] + (f" {month.year}" if month.month == 1 else "")
        out.append(f'<line x1="{mx:.1f}" y1="{TOP - 6}" x2="{mx:.1f}" y2="{height - 8}" stroke="{GRID}"/>'
                   f'<text x="{mx + 3:.1f}" y="{TOP - 10}" font-size="11" fill="{MUTED}">{label}</text>')
        month = (month.replace(day=28) + timedelta(days=4)).replace(day=1)

    # рядки з підписами й смугами
    for n, ((planet, point), plist) in enumerate(rows.items()):
        y = TOP + n * ROW_H
        mid = y + ROW_H / 2
        label = f"{name(planet)} → {name(point)}"
        icon = f"{glyphs.planet(planet)} " if glyphs.planet(planet) else ""
        icon2 = f"{glyphs.planet(point)} " if glyphs.planet(point) else ""
        out.append(f'<text x="6" y="{mid + 4.5}" font-size="13" fill="{INK}">'
                   f'{e(icon)}{e(name(planet))} → {e(icon2)}{e(name(point))}'
                   f'<title>{e(label)}</title></text>')
        for p in plist:
            start, end = bar_span(p, day)
            x1, x2 = x(start), max(x(end), x(start) + 4)
            color = COLORS[p["nature"]]
            tip = f"{title(p['planet'], p['point'], p['aspect'])}. {line(p)}"
            tab = titles.MARS_TITLE if mars else titles.YEAR_TITLE      # вкладка зі списком, де є текст цього транзиту
            key = tr.period_key(p)
            pair = (p["planet"], p["point"], p["aspect"])
            if pair in today_pairs and tr.is_active(p, day):   # у списку тут лише дати — текст у «Небі на обрану дату»
                tab, key = titles.TODAY_TITLE, tr.today_key(*pair)     # (15.12.2026, прохання користувачки)
            out.append(f'<g class="bar" data-aspect="{p["aspect"]}" data-key="{e(key)}" '
                       f'data-tab="{e(tab)}" style="--row:{n}"><title>{e(tip)}</title>'
                       f'<rect x="{x1:.1f}" y="{mid - BAR_H / 2}" width="{x2 - x1:.1f}" height="{BAR_H}" '
                       f'rx="{BAR_H / 2}" fill="{color}" opacity="0.88"/>')
            if x2 - x1 >= 24:
                out.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{mid + 4}" font-size="11" fill="#fff" '
                           f'text-anchor="middle">{glyphs.g(glyphs.ASPECT[p["aspect"]])}</text>')
            for moment, orb in p["exacts"]:
                exact_day = tr._local_day(moment)
                if orb <= tr.EXACT_ORB and day <= exact_day <= last:
                    out.append(f'<circle class="exact" cx="{x(exact_day):.1f}" cy="{mid}" r="4.5" fill="#fff" '
                               f'stroke="{INK}" stroke-width="1.6"/>')
            out.append("</g>")

    # обрана дата
    out.append(f'<line x1="{LABEL_W}" y1="{TOP - 6}" x2="{LABEL_W}" y2="{height - 8}" stroke="{INK}" '
               f'stroke-width="1.5" stroke-dasharray="3 3"/>'
               f'<text x="{LABEL_W - 4}" y="{TOP - 10}" font-size="11" fill="{INK}" text-anchor="end">'
               f'{(months[day.month - 1] + " " + str(day.day)) if en is True else f"{day.day} {months[day.month - 1]}"}</text>')
    out.append("</svg>")
    return "".join(out)
