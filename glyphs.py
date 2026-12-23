"""Астрологічні значки (☉ ♄ ♈ …) біля назв у заголовках. Лише оформлення: на розрахунок і тексти не впливає.

Після кожного значка стоїть невидимий символ U+FE0E: він просить Windows малювати знак як шрифтовий символ,
а не як кольоровий емодзі.
"""
import html
import re

import natal_core as nc

TEXT = "︎"
PLANET = {"Sun": "☉", "Moon": "☽", "Mercury": "☿", "Venus": "♀", "Mars": "♂", "Jupiter": "♃", "Saturn": "♄",
          "Uranus": "♅", "Neptune": "♆", "Pluto": "♇", "Mean_North_Lunar_Node": "☊", "Chiron": "⚷",
          "Mean_Lilith": "⚸"}
SIGN = {"Ari": "♈", "Tau": "♉", "Gem": "♊", "Can": "♋", "Leo": "♌", "Vir": "♍", "Lib": "♎", "Sco": "♏",
        "Sag": "♐", "Cap": "♑", "Aqu": "♒", "Pis": "♓"}
ASPECT = {"conjunction": "☌", "sextile": "⚹", "square": "□", "trine": "△", "opposition": "☍"}

# Назви знаків у тих формах, що трапляються в заголовках: «Скорпіон», «у Скорпіоні», «Скорпіона».
SIGN_FORMS = {
    "Ari": ["Овен", "Овні", "Овна"], "Tau": ["Телець", "Тельці", "Тельця"],
    "Gem": ["Близнюки", "Близнюках", "Близнюків"], "Can": ["Рак", "Раку", "Рака"],
    "Leo": ["Лев", "Леві", "Лева"], "Vir": ["Діва", "Діві", "Діви"], "Lib": ["Терези", "Терезах", "Терезів"],
    "Sco": ["Скорпіон", "Скорпіоні", "Скорпіона"], "Sag": ["Стрілець", "Стрільці", "Стрільця"],
    "Cap": ["Козеріг", "Козерозі", "Козерога"], "Aqu": ["Водолій", "Водолії", "Водолія"],
    "Pis": ["Риби", "Рибах", "Риб"],
}

_LETTER = "А-Яа-яІіЇїЄєҐґ'ʼA-Za-z"
_WORDS = {nc.PLANET_UK[p]: g for p, g in PLANET.items()}
_WORDS.update({form: SIGN[s] for s, forms in SIGN_FORMS.items() for form in forms})
_PATTERN = re.compile(rf"(?<![{_LETTER}])(" + "|".join(sorted(map(re.escape, _WORDS), key=len, reverse=True))
                      + rf")(?![{_LETTER}])")
_GLYPHS = set(PLANET.values()) | set(SIGN.values())

# Англійською (22.12.2026, звірка PDF і застосунку обома мовами): заголовки en_* уже англійські — ті самі значки
# біля англійських назв. «Full Moon», «balsamic Moon», «Moon phase» — фаза, не планета (українською «Повня» значка теж не має).
EN_PLANET = {"Sun": "Sun", "Moon": "Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
             "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto",
             "Mean_North_Lunar_Node": "North Node", "Chiron": "Chiron", "Mean_Lilith": "Lilith"}
EN_SIGN = {"Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer", "Leo": "Leo", "Vir": "Virgo",
           "Lib": "Libra", "Sco": "Scorpio", "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius",
           "Pis": "Pisces"}
_WORDS_EN = dict(_WORDS)
_WORDS_EN.update({name: PLANET[p] for p, name in EN_PLANET.items()})
_WORDS_EN.update({name: SIGN[s] for s, name in EN_SIGN.items()})
_PHASE = "".join(f"(?<!{w} )" for w in ("Full", "full", "New", "new", "balsamic", "crescent", "gibbous", "quarter"))
_PATTERN_EN = re.compile(rf"(?<![{_LETTER}]){_PHASE}("
                         + "|".join(sorted(map(re.escape, _WORDS_EN), key=len, reverse=True))
                         + rf")(?![{_LETTER}])(?! phase)")       # «Moon phase» — фаза, як «Місячна фаза»


def _rules(en=None):
    """Українські назви завжди; англійські — коли відкрито англійську версію (en=None — за мовою сторінки)."""
    if en is None:
        import i18n
        en = i18n.en()
    return (_PATTERN_EN, _WORDS_EN) if en else (_PATTERN, _WORDS)


def g(symbol):
    return symbol + TEXT


def planet(key):
    """Значок планети або порожній рядок (в Асцендента й MC значка немає — вони підписані назвою)."""
    return g(PLANET[key]) if key in PLANET else ""


def decorate(title, en=None):
    """«Сонце у Близнюках, 8-й дім» → «☉︎ Сонце у ♊︎ Близнюках, 8-й дім»."""
    pattern, words = _rules(en)
    return pattern.sub(lambda m: f"{g(words[m.group(1)])} {m.group(1)}", title)


def decorate_html(title, en=None):
    """Те саме для HTML: значок у власному <span>, щоб узяти для нього символьний шрифт."""
    pattern, words = _rules(en)
    return pattern.sub(lambda m: f'<span class="glyph">{g(words[m.group(1)])}</span> {m.group(1)}',
                       html.escape(title))


def plain(text):
    """Прибирає значки — щоб порівнювати оформлений заголовок з початковим."""
    for glyph in _GLYPHS:
        text = text.replace(g(glyph) + " ", "")
    return text
