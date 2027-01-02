"""Картинка «Портрет карти» для соцмереж (08.12.2026): колесо, три опори й опорні риси на одній картинці.

Нічого не рахує. Положення планет, куспіди домів і аспекти бере з даних бібліотеки (subject і
natal_core.wheel_chart_data — ті самі аспекти, що на колі й у таблицях). Опори, опорні риси, Сонце, Місяць і
асцендент бере з «Портрету карти» (chart_base.build_base). Від карти до карти однакові макет, шрифти й логотип,
тож картинки впізнаються як одна серія. Змінюється колір сяйва: його визначає переважна стихія 10 планет (той самий
підрахунок, що в «Балансі стихій»). Що колір — від стихії, видно без слів: її значок сяє в центрі кола й угорі
серед чотирьох значків стихій (під кожним — стільки точок, скільки в ній планет), знаки цієї стихії на кільці
підсвічені тим самим кольором.

Сузір'я знаків Сонця, Місяця й асцендента — стилізовані обриси (декоративні, не астрономічні координати), як
сузір'я на тлі сайту (sky.py). Опорні риси «літають» навколо кола: місця вибирає детермінований розклад без
накладань (той самий портрет — та сама картинка).

Дати, часу й місця народження на картинці немає: нею діляться публічно. Ім'я — лише якщо його ввели.
PNG робить той самий Edge/Chrome, що й PDF (report.find_browsers), без нових бібліотек.
"""
import base64
import hashlib
import html
import math
import random
import re
import subprocess
import tempfile
from pathlib import Path

import brand
import emblems
import glyphs
import natal_core as nc
import notime
from interpret import ELEMENT

FORMATS = {"post": (1080, 1350), "story": (1080, 1920)}        # допис 4:5 і сторіз 9:16
FORMAT_LABELS = {"post": "Допис 4:5", "story": "Сторіз 9:16"}
THEMES = ("dark", "light")
TEN = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
ORDER = ["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"]
ELEMENTS = ("вогонь", "земля", "повітря", "вода")
NO_NAME = ("", "Без імені")

# Нічне небо (індиго) і перлинний ранок; колір кожної стихії для теми. Земля — мед і бурштин, вода — смарагд.
# "even" — колір, коли переважної стихії немає. "brand" — колір логотипа сайту (site_theme).
PALETTE = {
    "dark": {"bg": "#17143a", "bg2": "#0a0920", "ink": "#f4f1ff", "muted": "#b9b3dc", "line": "#3d3a72",
             "divider": "#8f89d6", "text2": "#e2ddfa", "brand": "#f0b955", "card": "rgba(32,28,78,.6)", "even": "#ff9ec4",
             "nebula": ("#7a55f0", "#e0559f", "#2f7cf0", "#9b4fd8", "#e08a4f"),
             "stars": ("#ffffff", "#ffe7b3", "#d6ccff", "#bfe3ff"), "star_op": (.35, .95),
             "element": {"вогонь": "#ff7a5c", "земля": "#f5bf5a", "повітря": "#c39bff", "вода": "#4cc3ff"}},
    "light": {"bg": "#fbf6f0", "bg2": "#f1e5ef", "ink": "#2b2238", "muted": "#6e6380", "line": "#e0d2df",
              "divider": "#ffffff", "text2": "#463c58", "brand": "#8a3f16", "card": "rgba(255,255,255,.72)", "even": "#d65a8c",
              "nebula": ("#f8b98f", "#cdb3f7", "#f3a6c0", "#a9d8f7", "#f7d28f"),
              "stars": ("#c99434", "#a98be8", "#e59ab0", "#d8a85a"), "star_op": (.4, .85),
              "element": {"вогонь": "#e4573d", "земля": "#d48a12", "повітря": "#8a63e6", "вода": "#1c9fe6"}},
}
HARD = {"square", "opposition"}
SOFT = {"trine", "sextile"}
HARD_COLOR = {"dark": "#ff7a8a", "light": "#e0546a"}
ELEMENT_WORD = {"вогонь": "вогню", "земля": "землі", "повітря": "повітря", "вода": "води"}
TITLE = "Портрет карти"
LEAD = "Переважає стихія {element}"
LEAD_EVEN = "Стихії розподілені рівно"
LEAD_NO_TIME = "Час народження невідомий"
SUPPORTS_TITLE = "Три опори"
CALL = "Побудуйте свою карту"

# Останній крок «Тлумачення» (11.12.2026, правка користувачки: окремий розділ, без слова «соцмережі», картинка
# малюється одразу в кольорах теми сайту, стандартна кнопка «Поділитися»)
UI_TITLE = "Картинка вашої карти"
UI_LEAD = "Колесо, три опори й опорні риси на одній картинці."
UI_SHARE = "Поділитися"
UI_SHARE_HINT = "Надіслати картинку в інший застосунок: месенджер, пошту, нотатки"
UI_SHARE_TEXT = "Моя карта народження"
UI_FORMAT = "Формат"
UI_THEME = "Кольори"
THEME_LABELS = {"dark": "Темні", "light": "Світлі"}
UI_MAKING = "Малюю картинку, це кілька секунд..."
UI_DOWNLOAD = "⬇️ Завантажити (PNG)"
# На сторінці «Портрет карти» (15.12.2026, правка користувачки): картинка ліворуч від кола, лише сторіз
UI_SAVE = "Завантажити"
UI_SAVE_HINT = "Зберегти картинку на пристрій (PNG)"
UI_ZOOM_HINT = "Натисніть, щоб відкрити більшою"
UI_ZOOM_CLOSE = "Закрити"
UI_WAIT = "Малюю картинку вашої карти…"
PAGE_FORMAT = "story"
FONT_DIR = Path(__file__).resolve().parent / "static" / "fonts"     # ті самі файли, що й на сайті (без Google Fonts)


FONT_RANGES = {   # які символи в якому файлі (як у Google Fonts; ті самі — у .streamlit/config.toml)
    "cyrillic": "U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116",
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,"
             "U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
}


def fonts_css():
    """@font-face для IBM Plex із файлів сайту (file://): картинка не залежить від інтернету й сторонніх серверів."""
    out = []
    for path in sorted(FONT_DIR.glob("IBMPlex-*.woff2")):
        kind, variant, subset = path.stem.split("-")[1:]
        family = "IBM Plex Sans" if kind == "sans" else "IBM Plex Mono"
        weight = "100 700" if kind == "sans" else variant
        style = variant if kind == "sans" else "normal"
        out.append(f"@font-face{{font-family:'{family}';src:url('{path.as_uri()}') format('woff2');"
                   f"font-weight:{weight};font-style:{style};unicode-range:{FONT_RANGES[subset]}}}")
    return "\n".join(out)

# Стилізовані обриси зодіакальних сузір'їв (декоративні): точки 0–100 і з'єднання.
ZODIAC = {
    "Ari": ([(0, 40), (34, 18), (62, 22), (82, 40)], [(0, 1), (1, 2), (2, 3)]),
    "Tau": ([(0, 0), (30, 40), (44, 50), (58, 42), (96, 6), (50, 64), (30, 96)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6)]),
    "Gem": ([(10, 0), (16, 34), (22, 68), (12, 100), (52, 4), (56, 38), (62, 72), (70, 100)],
            [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (0, 4), (2, 6)]),
    "Can": ([(50, 44), (50, 0), (12, 96), (88, 90), (50, 60)], [(1, 0), (0, 4), (4, 2), (4, 3)]),
    "Leo": ([(0, 46), (12, 30), (22, 14), (36, 8), (48, 18), (52, 36), (74, 46), (100, 40), (78, 64)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 5)]),
    "Vir": ([(0, 20), (22, 30), (42, 24), (56, 46), (72, 74), (40, 64), (84, 44), (100, 30)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (3, 6), (6, 7)]),
    "Lib": ([(50, 0), (10, 42), (90, 42), (20, 92), (80, 86)], [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4)]),
    "Sco": ([(0, 8), (14, 16), (28, 28), (38, 48), (44, 68), (56, 84), (72, 92), (88, 84), (94, 66), (82, 58)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9)]),
    "Sag": ([(0, 62), (22, 46), (42, 52), (46, 30), (66, 24), (72, 46), (56, 68), (30, 74), (90, 8)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 2), (2, 7), (7, 6), (6, 5), (4, 8)]),
    "Cap": ([(0, 10), (40, 44), (70, 74), (100, 32), (94, 0), (58, 16)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]),
    "Aqu": ([(0, 24), (20, 10), (36, 26), (56, 14), (72, 36), (60, 62), (80, 84), (98, 72)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]),
    "Pis": ([(0, 0), (24, 30), (52, 66), (68, 96), (84, 70), (100, 42), (92, 20), (10, 12)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (0, 7)]),
}


def element_of(portrait):
    """Переважна стихія 10 планет; якщо найбільших кілька — None (рівно, колір palette["even"])."""
    counts = portrait.get("elements") or {}
    if not counts:
        return None
    top = max(counts.values())
    leaders = [e for e in ELEMENTS if counts.get(e) == top]
    return leaders[0] if len(leaders) == 1 else None


def _point(angle, r, c=500):
    a = math.radians(angle)
    return c + r * math.cos(a), c - r * math.sin(a)


def _sector(a1, a2, r1, r2, fill, opacity):
    """Сектор кільця між кутами a1 і a2 (градуси екрана)."""
    (x1, y1), (x2, y2) = _point(a1, r2), _point(a2, r2)
    (x3, y3), (x4, y4) = _point(a2, r1), _point(a1, r1)
    return (f'<path d="M{x1:.1f},{y1:.1f} A{r2},{r2} 0 0 0 {x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} '
            f'A{r1},{r1} 0 0 1 {x4:.1f},{y4:.1f} Z" fill="{fill}" fill-opacity="{opacity}"/>')


def _spread(longitudes, gap=8.0):
    """Кути показу значків: близькі планети розсуваються на gap°, справжнє місце — рисочка на кільці."""
    items = sorted(longitudes.items(), key=lambda kv: kv[1])
    shown = {k: v for k, v in items}
    for _ in range(60):
        moved = False
        keys = sorted(shown, key=lambda k: shown[k])
        for i, k in enumerate(keys):
            nxt = keys[(i + 1) % len(keys)]
            diff = (shown[nxt] - shown[k]) % 360
            if 0 < diff < gap or (diff == 0 and k != nxt):
                shown[k] -= (gap - diff) / 2
                shown[nxt] += (gap - diff) / 2
                moved = True
        if not moved:
            break
    return shown


def element_icon(element, cx, cy, size, color, filled=False, width=3.0):
    """Алхімічний знак стихії: вогонь △, повітря △ з рискою, вода ▽, земля ▽ з рискою."""
    h = size * 0.87
    up = element in ("вогонь", "повітря")
    top, bottom = (cy - h * 0.58, cy + h * 0.42) if up else (cy + h * 0.58, cy - h * 0.42)
    pts = f"{cx:.1f},{top:.1f} {cx + size / 2:.1f},{bottom:.1f} {cx - size / 2:.1f},{bottom:.1f}"
    fill = f'fill="{color}" fill-opacity=".28"' if filled else 'fill="none"'
    out = (f'<polygon points="{pts}" {fill} stroke="{color}" stroke-width="{width}" '
           f'stroke-linejoin="round"/>')
    if element in ("повітря", "земля"):
        y = cy + (h * 0.02 if up else -h * 0.02)
        out += (f'<line x1="{cx - size * 0.36:.1f}" y1="{y:.1f}" x2="{cx + size * 0.36:.1f}" y2="{y:.1f}" '
                f'stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')
    return out


def element_meter(portrait, theme):
    """Чотири знаки стихій; під кожним — точка на кожну планету. Переважна — більша, кольорова, сяє."""
    p = PALETTE[theme]
    counts = portrait.get("elements") or {}
    lead = element_of(portrait)
    out = []
    for n, e in enumerate(ELEMENTS):
        cx = 46 + n * 84
        big = e == lead
        color = p["element"][e]
        if big:
            out.append(f'<circle cx="{cx}" cy="38" r="38" fill="url(#glow{n})"/>'
                       f'<radialGradient id="glow{n}"><stop offset="0" stop-color="{color}" stop-opacity=".55"/>'
                       f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
        out.append(element_icon(e, cx, 38, 50 if big else 34, color if big or not lead else p["muted"],
                                filled=big, width=3.4 if big else 2.4))
        k = counts.get(e, 0)
        for i in range(k):                     # точки: до 5 в рядку
            row, col = divmod(i, 5)
            in_row = min(5, k - row * 5)
            x = cx + (col - (in_row - 1) / 2) * 11
            out.append(f'<circle cx="{x:.1f}" cy="{80 + row * 11}" r="3.6" '
                       f'fill="{color if big or not lead else p["muted"]}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 108">{"".join(out)}</svg>'


def lead_svg(element, theme):
    """Значок переважної стихії поруч зі словом у підзаголовку; якщо стихії розподілені рівно — усі чотири."""
    p = PALETTE[theme]
    shown = [element] if element else list(ELEMENTS)
    body = "".join(element_icon(e, 20 + n * 40, 20, 30, p["element"][e], filled=True, width=3)
                   for n, e in enumerate(shown))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {40 * len(shown)} 40">{body}</svg>'


def constellation_svg(sign, theme, color, size=150):
    """Стилізоване сузір'я знака з сяйвом: лінії й зорі-«іскри» у вузлах."""
    p = PALETTE[theme]
    points, edges = ZODIAC[sign]
    k = (size - 24) / 100
    pts = [(12 + x * k, 12 + y * k) for x, y in points]
    out = [f'<defs><filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/>'
           f'</filter></defs>']
    lines = "".join(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}"/>'
                    for a, b in edges)
    out.append(f'<g stroke="{color}" stroke-width="5" opacity=".45" filter="url(#b)">{lines}</g>')
    out.append(f'<g stroke="{color}" stroke-width="1.8" stroke-linecap="round" opacity=".95">{lines}</g>')
    star = p["ink"] if theme == "dark" else color
    for i, (x, y) in enumerate(pts):
        r = 4.2 if i % 3 == 0 else 3
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 2.4:.1f}" fill="{color}" opacity=".35" '
                   f'filter="url(#b)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{star}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}">{"".join(out)}</svg>'


def wheel_svg(subject, theme, color, element=None, bright=(), houses=True, aspects=None):
    """Колесо: Асцендент ліворуч, знаки, куспіди, 10 планет і основні аспекти між ними.
    bright — знаки Сонця, Місяця й асцендента: біля їхніх значків сяють «іскри».
    houses=False — без куспідів, ASC і MC (0° Овна ліворуч); aspects — готовий список замість усіх аспектів карти."""
    p = PALETTE[theme]
    asc = subject.ascendant.abs_pos if houses else 0.0

    def ang(lon):                     # екранний кут: Асцендент — ліворуч (180°), зодіак — проти годинникової
        return 180 + (lon - asc)

    out = ['<defs><radialGradient id="core"><stop offset="0" stop-color="' + color + '" stop-opacity=".5"/>'
           '<stop offset="1" stop-color="' + color + '" stop-opacity="0"/></radialGradient>'
           '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/>'
           '</filter></defs>',
           f'<circle cx="500" cy="500" r="300" fill="{p["bg2"]}" fill-opacity="{.35 if theme == "dark" else .5}"/>',
           f'<circle cx="500" cy="500" r="496" fill="none" stroke="{color}" stroke-width="10" opacity=".35" '
           f'filter="url(#soft)"/>',
           f'<circle cx="500" cy="500" r="486" fill="none" stroke="{color}" stroke-width="3" opacity=".95"/>',
           f'<circle cx="500" cy="500" r="404" fill="none" stroke="{p["line"]}" stroke-width="2"/>',
           f'<circle cx="500" cy="500" r="300" fill="none" stroke="{p["line"]}" stroke-width="1.5"/>']
    for i, sign in enumerate(ORDER):          # кільце знаків: сектор кольору стихії, переважна — яскравіша
        start = i * 30
        out.append(_sector(ang(start), ang(start + 30), 404, 486, p["element"][ELEMENT[sign]],
                           (.55 if theme == "dark" else .45) if ELEMENT[sign] == element else (.26 if theme == "dark" else .14)))
        x1, y1 = _point(ang(start), 404)
        x2, y2 = _point(ang(start), 486)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{p["divider"]}" stroke-width="2.4"/>')
        gx, gy = _point(ang(start + 15), 445)
        tint = p["ink"] if ELEMENT[sign] == element else p["muted"]
        out.append(f'<text x="{gx:.1f}" y="{gy:.1f}" fill="{tint}" font-size="44" text-anchor="middle" '
                   f'dominant-baseline="central" class="g">{glyphs.SIGN[sign]}{glyphs.TEXT}</text>')
        if sign in bright:                    # знак світила чи асцендента — «іскра» поруч зі значком
            sx, sy = _point(ang(start + 25), 466)
            out.append(_sparkle(sx, sy, 13, p["ink"] if theme == "dark" else color))
    for n, attr in enumerate(nc.HOUSE_ATTRS if houses else [], start=1):       # куспіди домів (від бібліотеки)
        lon = getattr(subject, f"{attr}_house").abs_pos
        bold = n in (1, 4, 7, 10)
        x1, y1 = _point(ang(lon), 300 if not bold else 150)
        x2, y2 = _point(ang(lon), 404)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                   f'stroke="{p["brand"] if bold else p["line"]}" stroke-width="{3 if bold else 1.4}"/>')
    for label, lon in ((("ASC", asc), ("MC", subject.medium_coeli.abs_pos)) if houses else ()):
        x, y = _point(ang(lon), 514)
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{p["brand"]}" font-size="26" font-weight="600" '
                   f'text-anchor="middle" dominant-baseline="central" class="m">{label}</text>')
    lons = {a: getattr(subject, a.lower()).abs_pos for a in TEN}
    for a in (nc.wheel_chart_data(subject).aspects if aspects is None else aspects):            # аспекти — ті самі, що на колі застосунку
        if a.p1_name in lons and a.p2_name in lons and a.aspect in HARD | SOFT:     # з'єднання видно й так
            x1, y1 = _point(ang(lons[a.p1_name]), 292)
            x2, y2 = _point(ang(lons[a.p2_name]), 292)
            stroke = HARD_COLOR[theme] if a.aspect in HARD else color
            out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
                       f'stroke-width="2.6" opacity=".75"/>')
    out.append('<circle cx="500" cy="500" r="120" fill="url(#core)"/>')
    if element:                                # у центрі — знак переважної стихії того ж кольору, що й сяйво
        out.append(element_icon(element, 500, 500, 110, color, filled=True, width=5))
    else:
        out.append(_sparkle(500, 500, 34, color))
    shown = _spread(lons)
    for attr, lon in lons.items():
        x1, y1 = _point(ang(lon), 300)
        x2, y2 = _point(ang(lon), 318)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{p["ink"]}" stroke-width="3"/>')
        gx, gy = _point(ang(shown[attr]), 356)
        out.append(f'<text x="{gx:.1f}" y="{gy:.1f}" fill="{p["ink"]}" font-size="40" text-anchor="middle" '
                   f'dominant-baseline="central" class="g">{glyphs.PLANET[attr]}{glyphs.TEXT}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -40 1080 1080">'
            '<style>.g{font-family:"Segoe UI Symbol","Noto Sans Symbols 2","DejaVu Sans",sans-serif}'
            '.m{font-family:"IBM Plex Mono",Consolas,monospace;letter-spacing:.08em}</style>'
            + "".join(out) + "</svg>")


def _sparkle(x, y, r, color, opacity=1.0):
    """Чотирипроменева «іскра»."""
    return (f'<path d="M{x:.1f} {y - r:.1f}Q{x:.1f} {y:.1f} {x + r:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y + r:.1f}'
            f'Q{x:.1f} {y:.1f} {x - r:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y - r:.1f}Z" fill="{color}" '
            f'fill-opacity="{opacity:.2f}"/>')


def _stars(w, h, theme, seed=7):
    """Зоряне небо для обох тем: дрібні зорі, яскраві «іскри» і дві-три розмиті туманності."""
    p, rnd = PALETTE[theme], random.Random(seed)
    parts = ['<defs><filter id="n" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/>'
             '</filter></defs>']
    for color, (x, y, r) in zip(p["nebula"], ((.1, .2, .34), (.95, .55, .32), (.25, .95, .34), (.85, .08, .26), (.6, .75, .22))):
        parts.append(f'<circle cx="{x * w:.0f}" cy="{y * h:.0f}" r="{r * w:.0f}" fill="{color}" '
                     f'opacity="{.42 if theme == "dark" else .52}" filter="url(#n)"/>')
    for _ in range(int(w * h / 7000)):
        x, y, r = rnd.uniform(0, w), rnd.uniform(0, h), rnd.choice([.8, 1, 1, 1.3, 1.7, 2.2])
        parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{rnd.choice(p["stars"])}" '
                     f'opacity="{rnd.uniform(*p["star_op"]) * (.75 if r < 1.2 else 1):.2f}"/>')
    for _ in range(int(w * h / 60000)):
        parts.append(_sparkle(rnd.uniform(20, w - 20), rnd.uniform(20, h - 20), rnd.uniform(6, 13),
                              rnd.choice(p["stars"]), rnd.uniform(.55, .95)))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{"".join(parts)}</svg>'
    return _uri(svg)


def _uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


def _cap(text):
    return text[:1].upper() + text[1:]


def _nobreak(text):
    """«1-му домі» не розривати на «1-» і «му»."""
    return re.sub(r"(\d+-\w+)", r'<span style="white-space:nowrap">\1</span>', text)


CHAR_W = 0.56              # середня ширина літери курсиву Plex Sans, частка кегля (із запасом)


def float_words(words, zone_w, zone_h, wheel_d, story=False):
    """Місця для опорних рис навколо кола: [(слово, x, y, кегль, нахил)], x/y — центр слова в зоні.
    Без накладань одне на одне й на коло, у межах зони; той самий набір слів — той самий розклад."""
    seed = int(hashlib.md5("|".join(words).encode("utf-8")).hexdigest()[:8], 16)
    rnd = random.Random(seed)
    cx, cy, radius = zone_w / 2, zone_h / 2, wheel_d / 2 * (1000 / 1080) + 6   # коло SVG у полях -40..1040
    base = 40 if story else 34
    sizes = [base + 6, base + 2, base, base - 3, base - 5, base - 6, base - 7, base - 8]
    placed, boxes = [], []
    order = sorted(range(len(words)), key=lambda i: -len(words[i]))      # довгі — першими, поки є місце
    for i in order:
        word = words[i]
        size = sizes[min(i, len(sizes) - 1)]
        for attempt in range(6):
            w, h = len(word) * size * CHAR_W + 16, size * 1.35 + 8
            best, best_score = None, None
            for _ in range(500):
                x, y = rnd.uniform(w / 2, zone_w - w / 2), rnd.uniform(h / 2, zone_h - h / 2)
                # найближча до центру кола точка прямокутника слова — поза колом
                nx, ny = min(max(cx, x - w / 2), x + w / 2), min(max(cy, y - h / 2), y + h / 2)
                gap = math.hypot(nx - cx, ny - cy) - radius
                if gap < 8 or any(abs(x - bx) < (w + bw) / 2 and abs(y - by) < (h + bh) / 2
                                  for bx, by, bw, bh in boxes):
                    continue
                spread = min((math.hypot(x - bx, y - by) for bx, by, _, _ in boxes), default=zone_w)
                score = min(spread, 260) - 0.6 * gap                  # тримаються ближче до кола, але врозкид
                if best_score is None or score > best_score:
                    best, best_score = (x, y), score
            if best:
                break
            size *= 0.9
        if not best:                   # місця не знайшлося навіть дрібним кеглем — під колом, щоб слово не зникло
            best = (cx, zone_h - h / 2)
        boxes.append((best[0], best[1], w, h))
        placed.append((i, word, best[0], best[1], round(size), 0))
    return [(word, x, y, size, tilt) for _, word, x, y, size, tilt in sorted(placed)]


def card_html(subject, portrait, name="", fmt="post", theme="dark", lang="uk"):
    """HTML картинки точно розміру формату (рендерить html_to_png). lang="en" — написи з texts_share_en, а portrait —
    англійський (en_portrait.data); lang="es" — texts_share_es і es_portrait.data (лапки «…», як українською);
    lang="fr" — texts_share_fr і fr_portrait.data (лапки « … » з нерозривними пробілами)."""
    english = lang in ("en", "es", "fr")   # «english» — будь-яка перекладена картинка: англійська, іспанська, французька
    if lang == "en":
        import en_portrait as PORTRAIT
        import texts_library_en as L
        import texts_share_en as EN
    elif lang == "es":
        import es_portrait as PORTRAIT
        import texts_library_es as L
        import texts_share_es as EN
    elif lang == "fr":
        import fr_portrait as PORTRAIT
        import texts_library_fr as L
        import texts_share_fr as EN
    quote_open, quote_close = {"en": ("“", "”"), "fr": ("«\u00a0", "\u00a0»")}.get(lang, ("«", "»"))
    w, h = FORMATS[fmt]
    p = PALETTE[theme]
    element = element_of(portrait)
    color = p["element"][element] if element else p["even"]
    e = html.escape
    story = fmt == "story"
    who = "" if (name or "").strip() in NO_NAME else name.strip()
    title, supports_title, call = ((EN.TITLE, EN.SUPPORTS_TITLE, EN.CALL) if english
                                   else (TITLE, SUPPORTS_TITLE, CALL))
    if element:
        lead = EN.LEAD.format(element=EN.ELEMENT_WORD[element]) if english else LEAD.format(element=ELEMENT_WORD[element])
    else:
        # без стихій (планета того дня змінила знак) не кажемо «в рівновазі»: їх просто не пораховано
        even, unknown = (EN.LEAD_EVEN, EN.LEAD_NO_TIME) if english else (LEAD_EVEN, LEAD_NO_TIME)
        lead = even if portrait["elements"] else unknown
    signs_name = L.SIGN_NAME if english else nc.SIGNS_UK
    tagline = EN.TAGLINE if english else brand.BRAND_TAGLINE
    wheel_alt = EN.WHEEL_ALT if english else "Колесо карти"
    lead_icons = f'<img src="{_uri(lead_svg(element, theme))}" alt="">'   # значок стихії; рівно — усі чотири

    signs = {}                                  # знак → позначки точок у ньому (Сонце й Місяць можуть збігтися)
    marks = {"Sun": f'<b class="g">{glyphs.PLANET["Sun"]}{glyphs.TEXT}</b>',
             "Moon": f'<b class="g">{glyphs.PLANET["Moon"]}{glyphs.TEXT}</b>', "Ascendant": '<b class="m">ASC</b>'}
    for k, (_, sign) in zip(("Sun", "Moon", "Ascendant"), portrait["big_three"]):
        signs.setdefault(sign, []).append(marks[k])
    sky = "".join(f'<div class="cst"><img src="{_uri(constellation_svg(sign, theme, color))}" alt="">'
                  f'<div class="cn">{"".join(m)}<span>{e(signs_name[sign])}</span></div></div>'
                  for sign, m in signs.items())

    supports = []
    for s in (portrait.get("supports") or [])[:3]:
        count = s.get("count", 1)
        pic = emblems.svg(s.get("symbol"), 92, color=color, soft="none")
        badge = f'<i class="x">×{count}</i>' if count > 1 else ""
        supports.append(f'<div class="sup{" strong" if count > 1 else ""}"><div class="pic">'
                        f'{f"<img src={chr(34)}{_uri(pic)}{chr(34)}>" if pic else ""}</div>'
                        f'<div><div class="sn">{quote_open}{e(PORTRAIT.symbol_name(s["symbol"]) if english else _cap(s.get("symbol") or ""))}{quote_close}{badge}</div>'
                        '</div></div>')     # опис опори прибрано (23.12.2026): на картинці він дрібний і не читається

    wheel = 740 if story else 540
    zone_w, zone_h = 952, (wheel + 250 if story else wheel + 160)
    words = "".join(
        f'<span class="w{" hi" if n % 3 == 0 else ""}" style="left:{x:.0f}px;top:{y:.0f}px;font-size:{size}px;'
        f'transform:translate(-50%,-50%) rotate({tilt:.1f}deg)">{e(word)}</span>'
        for n, (word, x, y, size, tilt) in enumerate(float_words(portrait["keywords"], zone_w, zone_h, wheel, story)))
    glow = "0 0 18px " + color + ("aa" if theme == "dark" else "66")
    css = f"""
{fonts_css()}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{w}px;height:{h}px;overflow:hidden}}
body{{font-family:'IBM Plex Sans','Segoe UI',Arial,sans-serif;color:{p['ink']};
 background:radial-gradient(ellipse 62% 40% at 50% {44 if story else 42}%, {color}{'4d' if theme == 'dark' else '40'}, transparent 72%),
 linear-gradient(165deg,{p['bg']},{p['bg2']});}}
.sky{{position:absolute;inset:0;background:url('{_stars(w, h, theme)}')}}
.wrap{{position:relative;height:100%;padding:{64 if story else 48}px 64px {52 if story else 40}px;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;gap:16px}}
.top img{{width:54px;height:54px}}
.bn{{font-family:'IBM Plex Mono',Consolas,monospace;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:{p['brand']}}}
.bt{{font-size:17px;letter-spacing:.12em;color:{p['muted']};margin-top:2px}}
.top .meter{{margin-left:auto;width:{250 if story else 230}px;height:auto}}
h1{{font-size:{72 if story else 58}px;font-weight:700;line-height:1.05;margin-top:{30 if story else 18}px;letter-spacing:-.01em;text-shadow:{glow}}}
.lead{{font-size:{26 if story else 24}px;color:{color};margin-top:10px;font-weight:600;letter-spacing:.02em;display:flex;align-items:center}}
.lead img{{height:1.25em;width:auto;margin-left:10px}}
.zone{{position:relative;width:{zone_w}px;height:{zone_h}px;margin:{24 if story else 4}px 0 0;flex-shrink:0}}
.wheel{{position:absolute;left:{(zone_w - wheel) / 2:.0f}px;top:{(zone_h - wheel) / 2:.0f}px;width:{wheel}px;height:{wheel}px;filter:drop-shadow(0 0 34px {color}55)}}
.w{{position:absolute;white-space:nowrap;font-style:italic;font-weight:500;color:{p['ink']};text-shadow:0 0 3px {p['bg2']},0 0 14px {p['bg']}}}
.w.hi{{color:{color};font-weight:600;text-shadow:{('0 0 3px ' + p['bg2'] + ',0 0 10px ' + p['bg2'] + ',0 0 22px ' + color + '99') if theme == 'dark' else glow}}}
.skyrow{{flex-shrink:0;display:flex;justify-content:center;gap:{40 if story else 28}px;margin-top:{20 if story else 0}px}}
.cst{{display:flex;flex-direction:column;align-items:center;width:{230 if story else 200}px}}
.cst img{{width:{112 if story else 80}px;height:{112 if story else 80}px}}
.cn{{font-size:{30 if story else 24}px;font-weight:600;margin-top:2px;white-space:nowrap}}
.cn b{{color:{color};margin-right:8px;font-weight:400}}
.m{{font-family:'IBM Plex Mono',Consolas,monospace;font-size:.78em;letter-spacing:.06em}}
.g{{font-family:'Segoe UI Symbol','Noto Sans Symbols 2',sans-serif}}
.label{{font-family:'IBM Plex Mono',Consolas,monospace;font-size:18px;letter-spacing:.26em;text-transform:uppercase;color:{p['muted']};margin:{28 if story else 12}px 0 10px}}
.sups{{display:flex;flex-direction:row;gap:{16 if story else 14}px}}
.sup{{flex:1;display:flex;gap:14px;align-items:center;{'flex-direction:column;text-align:center;justify-content:flex-start;' if story else ''}background:{p['card']};border:1.5px solid {color}55;border-radius:22px;padding:{20 if story else 12}px {14 if story else 16}px}}
.sup.strong{{flex:1.35;border:2.5px solid {color};box-shadow:0 0 26px {color}55}}
.pic{{flex:0 0 auto;width:{70 if story else 66}px;height:{70 if story else 66}px;border-radius:50%;border:2px solid {color};display:flex;align-items:center;justify-content:center;background:{color}1f}}
.strong .pic{{box-shadow:0 0 0 4px {p['bg']},0 0 0 7px {color}}}
.pic img{{width:{60 if story else 48}px;height:{60 if story else 48}px}}
.sn{{font-size:{30 if story else 25}px;font-weight:600;line-height:1.15}}
.x{{display:inline-block;margin-left:8px;padding:0 9px;border-radius:12px;background:{color};color:{p['bg2']};font-style:normal;font-size:.72em;font-weight:700;line-height:1.45;vertical-align:.12em}}
.st{{font-size:{19 if story else 15}px;color:{p['text2']};line-height:1.3;margin-top:4px}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:23px;font-weight:500;color:{p['ink']};border-top:1.5px solid {color}77;padding-top:16px}}
.sups{{margin-bottom:{0 if story else 18}px}}
.foot b{{font-family:'IBM Plex Mono',Consolas,monospace;font-size:20px;letter-spacing:.26em;text-transform:uppercase;color:{p['brand']};font-weight:500}}
"""
    logo = brand.LOGO_SVG.replace("{c}", p["brand"])
    bright = tuple(signs)
    info = notime.of(subject)                           # без часу народження — без домів, ASC і MC
    wheel = wheel_svg(subject, theme, color, element, bright, houses=info is None,
                      aspects=info["aspects"] if info else None)
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="sky"></div><div class="wrap">
<div class="top"><img src="{_uri(logo)}" alt=""><div><div class="bn">{e(brand.BRAND_NAME)}</div><div class="bt">{e(tagline)}</div></div>
<img class="meter" src="{_uri(element_meter(portrait, theme))}" alt=""></div>
<h1>{e(who) if who else title}</h1>
<div class="lead">{e((title + " · ") if who else "")}{e(lead)}{lead_icons}</div>
<div class="zone"><img class="wheel" src="{_uri(wheel)}" alt="{wheel_alt}">{words}</div>
<div class="skyrow">{sky}</div>
<div class="label">{supports_title}</div>
<div class="sups">{''.join(supports)}</div>
<div class="foot"><span>{e(call)}</span><b>{e(brand.BRAND_NAME)}</b></div>
</div></body></html>"""


def file_name(name, fmt):
    """natal_Олена_post.png; без імені — natal_portrait_post.png."""
    who = "" if (name or "").strip() in NO_NAME else name
    cleaned = re.sub(r'[\\/:*?"<>|\s]+', "_", (who or "").strip()).strip("_.")
    return f"natal_{cleaned or 'portrait'}_{fmt}.png"


class ShareError(Exception):
    pass


def html_to_png(page, fmt="post", timeout=60):
    """Знімок сторінки точно розміру формату через Edge/Chrome у прихованому режимі."""
    import report
    w, h = FORMATS[fmt]
    browsers = report.find_browsers()
    if not browsers:
        raise ShareError("Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб зробити картинку.")
    problems = []
    with tempfile.TemporaryDirectory(prefix="natal_card_", ignore_cleanup_errors=True) as tmp:
        src = Path(tmp) / "card.html"
        src.write_text(page, encoding="utf-8")
        for n, browser in enumerate(browsers):
            for mode in ("--headless=new", "--headless"):
                out = Path(tmp) / f"card{n}{mode[-3:]}.png"
                command = [browser, mode, *report.browser_flags(),
                           "--hide-scrollbars", "--force-device-scale-factor=1", f"--window-size={w},{h}",
                           "--virtual-time-budget=6000", f"--user-data-dir={Path(tmp) / f'p{n}{mode[-3:]}'}",
                           f"--screenshot={out}", src.as_uri()]
                try:
                    subprocess.run(command, capture_output=True, timeout=timeout, stdin=subprocess.DEVNULL)
                except (subprocess.TimeoutExpired, OSError) as exc:
                    problems.append(f"{Path(browser).stem} {mode}: {exc}")
                    continue
                if out.exists() and out.stat().st_size > 0:
                    return out.read_bytes()
                problems.append(f"{Path(browser).stem} {mode}: немає файлу")
    raise ShareError("Браузер не створив картинку. Подробиці: " + " | ".join(problems))


def card_png(subject, portrait, name="", fmt="post", theme="dark", lang="uk"):
    return html_to_png(card_html(subject, portrait, name, fmt, theme, lang), fmt)
