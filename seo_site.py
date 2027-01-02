"""Статичний сайт для пошуковиків: калькулятори й календарі сайту звичайними HTML-сторінками.

Навіщо: застосунок на Streamlit малює сторінку скриптом після з'єднання з сервером, тож пошуковик бачить майже
порожню сторінку. Ці сторінки — готовий HTML з текстом, заголовками й розміткою для пошуковиків; кнопка
«Побудувати натальну карту» веде в застосунок (APP_URL).

Сайт і застосунок — одна адреса: сторінки на головній, застосунок у розділі /karta/ (server.py запускає обидва).

Усе астрономічне рахує бібліотека Kerykeion наперед, під час збирання сайту:
- переходи Сонця, Місяця, Меркурія, Венери й Марса між знаками — SignIngressFactory (FIRST…LAST рік);
- фази Місяця — LunationFinderFactory (0°, 90°, 180°, 270°) і compute_lunar_phase_jd (45°, 135°, 225°, 315°);
- розвороти й тінь — retro.cycles (RetrogradeStationFactory), затемнення — EclipseFactory.search_global.
Браузер відвідувача лише шукає дату в готовому списку переходів (калькулятор нічого не рахує сам) і переводить
час народження у всесвітній за часовим поясом країни (Intl, база часових поясів IANA з історією літнього часу).
Виняток — кути карти (асцендент, MC, десцендент): вони залежать від хвилини й міста, тож їх рахує zirnyk.js
(функція angles; звіряється з Kerykeion у тестах), а місто береться з data/cities.js (cities_rows).

Запуск:  python seo_site.py   → папка site/
Перед публікацією задати адресу сайту (див. check()):  ZIRNYK_SITE_URL. ZIRNYK_APP_URL — лише якщо застосунок
живе не в розділі /karta/ того самого сайту.
"""
import bisect
import datetime as dt
import html
import importlib
import json
import math
import os
import re
import shutil
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from zoneinfo import ZoneInfo

import ads
import i18n
import legal
import legal_en
import stats
import texts_seo as T
import texts_seo as T_UK
import texts_seo_en as T_EN

ROOT = Path(__file__).parent
OUT = ROOT / "site"
PLACEHOLDER_SITE = "https://zirnyk.example"
SITE_URL = os.environ.get("ZIRNYK_SITE_URL", PLACEHOLDER_SITE).rstrip("/")
APP_PATH = "/karta/"                # розділ застосунку на тому самому домені (server.APP_PATH)
APP_URL = os.environ.get("ZIRNYK_APP_URL", APP_PATH)
SOURCE_URL = "https://github.com/yulianachera-del/natalnights"      # як site_menu.SOURCE_URL (AGPL)

FIRST, LAST = 1920, 2040            # роки, для яких є переходи між знаками
YEAR_FROM = 2026                    # перший рік календарних сторінок (старі сторінки не прибираємо)
BODIES = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Mean_North_Lunar_Node", "Chiron",
          "Mean_Lilith"]
# Точки, яких SignIngressFactory сам не перебирає (лише Сонце…Плутон): той самий пошук бібліотеки з номером точки
# Swiss Ephemeris (POINT_NUMBER_MAP) і кроком 2 доби (вузол ≈0,05°/добу, Ліліт ≈0,11°, Хірон до ≈0,15°).
EXTRA_POINTS = {"Mean_North_Lunar_Node": 2.0, "Chiron": 2.0, "Mean_Lilith": 2.0}
STEADY = {"Moon", "Mean_North_Lunar_Node", "Mean_Lilith"}   # не мають петель: перебування — між двома переходами
SIGNS = ["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"]
PHASE_KEYS = ["new", "first_quarter", "full", "last_quarter"]
KYIV = ZoneInfo("Europe/Kyiv")
UTC = dt.timezone.utc

# ---- Мови сайту (19.12.2026): українська — як і раніше, англійська — у розділі /en/ (texts_seo_en) ----
# Збирання йде по черзі: спершу всі українські сторінки, потім англійські (use_lang). T — модуль текстів мови,
# що зараз збирається; ZONE — час дат на сторінках: українська — київський, англійська — UTC.
LANG = "uk"
ZONE = KYIV
LANG_MODULES = {"uk": T_UK, "en": T_EN}
# Іспанська (25.12.2026, етап 0): сторінки з'являються, щойно є texts_seo_es (етап 1); доти сайт — дві мови.
try:
    import texts_seo_es as T_ES
    LANG_MODULES["es"] = T_ES
except ModuleNotFoundError as _e:
    if _e.name != "texts_seo_es":
        raise
import texts_seo_fr as T_FR          # французька (01.01.2027, етап 1)
LANG_MODULES["fr"] = T_FR
LANGS = [x for x in i18n.NAMES if x[0] in LANG_MODULES]      # код, у перемикачі, назва — спільні із застосунком
LEGAL_MODULES = {"uk": legal, "en": legal_en}
if "es" in LANG_MODULES:
    import legal_es                  # іспанська (25.12.2026)
    LEGAL_MODULES["es"] = legal_es
import legal_fr                      # французька (01.01.2027)
LEGAL_MODULES["fr"] = legal_fr
LANG_TITLE = "Мова · Language"


def use_lang(lang):
    global T, LANG, ZONE
    T, LANG, ZONE = LANG_MODULES[lang], lang, (KYIV if lang == "uk" else UTC)


def is_en():
    return LANG == "en"


def foreign():
    """Збирається не українська: граматика й тексти — з модуля мови T (texts_seo_en, texts_seo_es…)."""
    return LANG != "uk"


def signs_mod():
    """Тлумачення знаків мовою сторінки (texts_signs_en, texts_signs_es) — для калькуляторів, кутів, IC, молодика."""
    import importlib
    return importlib.import_module(f"texts_signs_{LANG}")


def has_library():
    """Чи є «Бібліотека» мовою, що збирається (іспанської — до етапу 2 немає: без меню, карток і посилань на неї)."""
    import seo_library
    return seo_library.LANG == LANG


def home():
    """Адреса головної мови, що збирається: "" (/) чи "en" (/en/)."""
    return getattr(T, "HOME_SLUG", "")


def legal_mod():
    return LEGAL_MODULES[LANG]


def counterpart(pid, lang):
    """Та сама сторінка іншою мовою: pid — (вид, параметр). None — перекладу немає (бібліотека, 404)."""
    if pid is None:
        return None
    M = LANG_MODULES[lang]
    kind, arg = pid
    if kind == "index":
        return getattr(M, "HOME_SLUG", "")
    if kind == "calc":
        return M.CALCS[arg]["slug"]
    if kind == "angle":
        return M.ANGLES[arg]["slug"]
    if kind == "today":
        return M.TODAY["slug"]
    if kind == "syzygy":
        return M.SYZYGY["slug"]
    if kind in ("mooncal", "retro_m", "retro_all", "ecl"):
        spec = {"mooncal": M.MOONCAL, "retro_m": M.RETRO_MERCURY, "retro_all": M.RETRO_ALL, "ecl": M.ECLIPSES}[kind]
        return spec["slug"].format(year=arg)
    if kind == "lib":                     # «Бібліотека»: лише сторінки, уже перекладені (seo_library.counterpart)
        import seo_library
        if lang not in seo_library.LANG_MODULES:      # бібліотеки цією мовою ще немає (іспанська до етапу 2)
            return None
        return seo_library.counterpart(arg, lang)
    if kind in ("privacy", "terms"):
        lm = LEGAL_MODULES[lang]
        return lm.PRIVACY_SLUG if kind == "privacy" else lm.TERMS_SLUG
    return None
UNIX_JD = 2440587.5
CLUSTER_GAP = 250 * 1440            # хвилин: повернення в той самий знак ретроградною петлею — ближче за це
CYCLE_GAP = 1500 * 1440             # хвилин: для циклу повільних точок (петля Хірона триває до ≈10 місяців)
CACHE_VERSION = 1
ASSET_VERSION = {"v": "0"}   # частина вмісту стилів і скрипту в адресі: після оновлення браузер бере нові файли


def years():
    """Роки календарних сторінок: з YEAR_FROM до наступного після поточного."""
    return list(range(YEAR_FROM, dt.date.today().year + 2))


def dates_year():
    """Рік таблиці «Дати знаків зодіаку»: у грудні вже показуємо наступний."""
    today = dt.date.today()
    return today.year + (1 if today.month == 12 else 0)


# ======================================================================================
# Дані бібліотеки
# ======================================================================================

def _quiet():
    import transits
    return transits._quiet()


def _minute(jd):
    """Юліанський день (UT) → хвилина від 1970-01-01 UTC (ціле)."""
    return round((jd - UNIX_JD) * 1440)


def _cached(name, build):
    path = Path(tempfile.gettempdir()) / f"zirnyk_seo_v{CACHE_VERSION}_{name}_{FIRST}_{LAST}.json"
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
    data = build()
    path.write_text(json.dumps(data), encoding="utf-8")
    return data


def ingresses(body):
    """Переходи тіла між знаками за FIRST…LAST: {"start": знак до першого переходу, "items": [[хвилина, знак,
    звідки]]} (знаки — номери 0 = Овен)."""
    def build():
        from kerykeion import SignIngressFactory
        with _quiet(), _extra_points(body):
            found = SignIngressFactory.from_iso_range(f"{FIRST}-01-01", f"{LAST + 1}-01-01", planets=[body])
        items = [[_minute(i.julian_day), i.sign_num, i.from_sign_num] for i in found.ingresses]
        return {"start": items[0][2], "items": items}
    return _cached(f"ingress_{body}", build)


class _extra_points:
    """Дозволяє пошуку переходів бібліотеки взяти вузол, Хірон чи Ліліт (на час виклику; потім — як було)."""
    def __init__(self, body):
        self.body = body

    def __enter__(self):
        if self.body in EXTRA_POINTS:
            import sys as _sys
            from kerykeion import SignIngressFactory
            from kerykeion.settings.config_constants import POINT_NUMBER_MAP
            self.mod = _sys.modules[SignIngressFactory.__module__]
            self.mod._PLANET_IDS[self.body] = POINT_NUMBER_MAP[self.body]
            self.mod._PLANET_STEP_DAYS[self.body] = EXTRA_POINTS[self.body]
        return self

    def __exit__(self, *exc):
        if self.body in EXTRA_POINTS:
            self.mod._PLANET_IDS.pop(self.body, None)
            self.mod._PLANET_STEP_DAYS.pop(self.body, None)


def lunations():
    """Вісім фаз Місяця 2015…LAST: [[хвилина, номер фази 0…7]] — початок фази (кут Сонце–Місяць k × 45°).
    0°/90°/180°/270° — LunationFinderFactory, проміжні 45°… — той самий розв'язувач бібліотеки від головної фази."""
    def build():
        from kerykeion import LunationFinderFactory
        from kerykeion.ephemeris_backend.backend import ephemeris_session
        from kerykeion.moon_phase_details.utils import compute_lunar_phase_jd
        with _quiet():
            main = LunationFinderFactory.from_iso_range("2015-01-01", f"{LAST + 1}-01-01").lunations
            out = []
            with ephemeris_session():
                for lu in main:
                    k = PHASE_KEYS.index(lu.phase) * 2
                    out.append([_minute(lu.julian_day), k])
                    mid = compute_lunar_phase_jd(lu.julian_day + 1, (k + 1) * 45.0, forward=True)
                    if mid is not None:
                        out.append([_minute(mid), k + 1])
        out.sort()
        return out
    return _cached("lunations", build)


ECLIPSE_KINDS = [("solar", "total"), ("solar", "annular"), ("solar", "partial"), ("solar", "annular-total"),
                 ("lunar", "total"), ("lunar", "partial"), ("lunar", "penumbral")]
SYZYGY_FROM = 2015
ECLIPSE_MATCH_DAYS = 1          # затемнення — та сама сизигія, якщо максимум ближче за це (насправді хвилини–години)


def syzygies():
    """Молодики й повні SYZYGY_FROM…LAST: [[хвилина, 0 молодик / 1 повня, довгота Місяця × 100, номер затемнення
    в ECLIPSE_KINDS + 1 або 0]]. Моменти й положення — LunationFinderFactory, затемнення — EclipseFactory.search_global
    (сонячне — біля молодика, місячне — біля повні)."""
    def build():
        from kerykeion import EclipseFactory, LunationFinderFactory
        with _quiet():
            found = LunationFinderFactory.from_iso_range(f"{SYZYGY_FROM}-01-01", f"{LAST + 1}-01-01").lunations
            ecl = EclipseFactory.search_global(start_year=SYZYGY_FROM, count=70)
        marks = []
        for kind, items in (("solar", ecl.solar_eclipses), ("lunar", ecl.lunar_eclipses)):
            assert items[-1].maximum_jd > _jd_of_year(LAST + 1), "затемнень знайдено не на весь діапазон"
            marks += [(kind, e.type, e.maximum_jd) for e in items]
        out = []
        for lu in found:
            if lu.phase not in ("new", "full"):
                continue
            kind = "solar" if lu.phase == "new" else "lunar"
            code = 0
            for k, t, jd in marks:
                if k == kind and abs(jd - lu.julian_day) < ECLIPSE_MATCH_DAYS:
                    code = ECLIPSE_KINDS.index((k, t)) + 1
            out.append([_minute(lu.julian_day), 0 if lu.phase == "new" else 1, round(lu.moon.abs_pos * 100) % 36000,
                        code])
        return out
    return _cached("syzygies", build)


def _jd_of_year(year):
    return UNIX_JD + (dt.datetime(year, 1, 1) - dt.datetime(1970, 1, 1)).total_seconds() / 86400


def stays(items):
    """Тривалості перебування в знаку, дні: (найкоротший прямий прохід, найдовший прохід разом із петлями)."""
    shortest = []
    for (m1, s1, f1), (m2, s2, f2) in zip(items, items[1:]):
        if s1 == (f1 + 1) % 12 and f2 == s1 and s2 == (s1 + 1) % 12:
            shortest.append((m2 - m1) / 1440)
    entries, exits = defaultdict(list), defaultdict(list)
    for m, s, f in items:
        if s == (f + 1) % 12:
            entries[s].append(m)
            exits[f].append(m)
    longest = []
    for s in range(12):
        clusters = []
        for m in entries[s]:
            if clusters and m - clusters[-1][-1] < CLUSTER_GAP:
                clusters[-1].append(m)
            else:
                clusters.append([m])
        for i, c in enumerate(clusters):
            stop = clusters[i + 1][0] if i + 1 < len(clusters) else math.inf
            outs = [o for o in exits[s] if c[0] < o < stop]
            if outs:
                longest.append((max(outs) - c[0]) / 1440)
    return min(shortest), max(longest)


def span_words(days):
    if foreign():
        return T.span_words(days)
    """Тривалість у родовому відмінку після «від» / «до»: «2 тижнів», «1,5 місяця», «7 місяців», «2,5 року»,
    «8 років»."""
    if days >= 730:
        years = round(days / 365.25 * 2) / 2
        if years != int(years):
            return f"{str(years).replace('.', ',')} року"
        return f"{int(years)} {'року' if int(years) % 10 == 1 and int(years) % 100 != 11 else 'років'}"
    if days < 56:
        weeks = max(1, round(days / 7))
        return f"{weeks} {'тижня' if weeks == 1 else 'тижнів'}"
    months = round(days / 30.44 * 2) / 2
    if months != int(months):
        return f"{str(months).replace('.', ',')} місяця"
    months = int(months)
    return f"{months} {'місяця' if months % 10 == 1 and months % 100 != 11 else 'місяців'}"


def cycle_years(body):
    """Середній час повного кола зодіаку, роки: проміжки між першими входами в той самий знак за основним напрямком
    руху (повернення назад і повторні входи ретроградною петлею — ближче CYCLE_GAP — не рахуються), усереднено за
    всі знаки й весь діапазон даних."""
    items = ingresses(body)["items"]
    step = 11 if body == "Mean_North_Lunar_Node" else 1      # вузол іде зодіаком у зворотному напрямку
    gaps = []
    for sign in range(12):
        starts = []
        for m, s, f in items:
            if s == sign and (s - f) % 12 == step and (not starts or m - starts[-1] > CYCLE_GAP):
                starts.append(m)
        gaps += [(b - a) / 1440 / 365.25 for a, b in zip(starts, starts[1:])]
    return sum(gaps) / len(gaps)


def years_words(years):
    """«11,9 року», «12 років» — після «за» / «близько»."""
    if foreign():
        return T.years_words(years)
    value = round(years, 1)
    if value != int(value):
        return f"{str(value).replace('.', ',')} року"
    return f"{int(value)} {'року' if int(value) % 10 == 1 and int(value) % 100 != 11 else 'років'}"


def span_text(body):
    fill = _span_text(body)
    if body not in ("Sun", "Moon", "Mercury", "Venus", "Mars"):
        c = cycle_years(body)
        fill["cycle"] = years_words(c)
        fill["age"] = f"{math.floor(c)}–{math.ceil(c)}"
    return fill


def _span_text(body):
    items = ingresses(body)["items"]
    if body in STEADY:          # без петель (Місяць, середні вузол і Ліліт): перебування — між двома переходами
        gaps = [(b[0] - a[0]) / 1440 for a, b in zip(items, items[1:])]
        if body == "Moon":
            return {"min": str(round(min(gaps))), "max": str(round(max(gaps)))}
        return {"min": span_words(min(gaps)), "max": span_words(max(gaps))}
    low, high = stays(items)
    return {"min": span_words(low), "max": span_words(high)}


def retro_cycles(year):
    import retro
    with _quiet():
        return retro.cycles(dt.date(year, 1, 1), dt.date(year + 1, 1, 1))


def eclipses(year):
    from kerykeion.eclipses.factory import EclipseFactory
    with _quiet():
        found = EclipseFactory.search_global(start_year=year - 1, count=12)
    out = []
    for kind, items in (("solar", found.solar_eclipses), ("lunar", found.lunar_eclipses)):
        for e in items:
            moment = dt.datetime.fromisoformat(e.datestamp.replace("Z", "+00:00"))
            if moment.tzinfo is None:
                moment = moment.replace(tzinfo=dt.timezone.utc)
            local = moment.astimezone(ZONE)
            if local.year == year:
                out.append({"kind": kind, "type": e.type, "moment": local, "sign": e.sign, "deg": e.degree})
    return sorted(out, key=lambda e: e["moment"])


# ======================================================================================
# Дрібниці оформлення
# ======================================================================================

def cap(text):
    """Перша літера велика (іспанські назви затемнень — з малої, бо стоять і всередині речення)."""
    return text[:1].upper() + text[1:]


def esc(text):
    return html.escape(str(text), quote=True)


def url(slug):
    """Шлях сторінки на сайті: '' → '/', 'znak-zodiaku' → '/znak-zodiaku/', 'biblioteka/#znaky' → '/biblioteka/#znaky'."""
    if slug and "#" in slug:
        path, anchor = slug.split("#", 1)
        return url(path.rstrip("/")) + "#" + anchor
    return "/" if not slug else f"/{slug}/"


def absolute(slug):
    return SITE_URL + url(slug)


def sign_nom(key):
    if foreign():
        return T.SIGN_NOM[key]
    import glyphs
    return glyphs.SIGN_FORMS[key][0]


def sign_gen(key):
    if foreign():
        return getattr(T, "SIGN_GEN", T.SIGN_NOM)[key]
    import glyphs
    return glyphs.SIGN_FORMS[key][2]


def sign_loc(key):
    if foreign():
        return T.SIGN_LOC[key]
    from interpret import SIGN_LOC
    return SIGN_LOC[key]


def opposite(key):
    return SIGNS[(SIGNS.index(key) + 6) % 12]


def glyph(key):
    import glyphs
    return glyphs.g(glyphs.SIGN.get(key) or glyphs.PLANET[key])


def day_text(d, base_year=None):
    if foreign():
        return T.day_text(d, base_year)
    from texts_transits import MONTHS_GEN
    text = f"{d.day} {MONTHS_GEN[d.month - 1]}"
    return text if base_year == d.year else f"{text} {d.year}"


def kyiv(minute):
    """Мить (хвилини UTC) → час сторінки: київський (українська) або UTC (англійська)."""
    return dt.datetime.fromtimestamp(minute * 60, dt.timezone.utc).astimezone(ZONE)


def deg_text(pos, sign):
    if foreign():
        return f"{int(pos)}° {sign_nom(sign)}"
    return f"{int(pos)}° {sign_gen(sign)}"


def favicon_svg():
    import brand
    return brand.LOGO_SVG.replace("{c}", brand.LOGO_COLORS["light"])


# ======================================================================================
# Каркас сторінки
# ======================================================================================

PAGES = []          # (slug, title) — для карти сайту й підвалу


def json_ld(*blocks):
    return "".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>'
                   for b in blocks if b)


def breadcrumbs(slug, name, parents=()):
    """parents — [(slug, назва), …] між головною й сторінкою (бібліотека: Головна › Бібліотека › Овен)."""
    if slug == home():
        return "", None
    chain = [(home(), T.CRUMB_HOME)] + list(parents)
    links = "".join(f'<a href="{url(s)}">{esc(n)}</a><span aria-hidden="true">›</span>' for s, n in chain)
    nav = (f'<nav class="crumbs" aria-label="{esc(getattr(T, "CRUMB_LABEL", "Навігація"))}">{links}'
           f'<span>{esc(name)}</span></nav>')
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": absolute(s)}
        for i, (s, n) in enumerate(chain + [(slug, name)])]}
    return nav, data


def faq_html(items):
    if not items:
        return "", None
    rows = "".join(f'<details class="faq-item"><summary><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>'
                   for q, a in items)
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    title = getattr(T, "FAQ_TITLE", "Часті запитання")
    return f'<section class="faq"><h2>{esc(title)}</h2>{rows}</section>', data


def app_url():
    """Адреса застосунку мовою сторінки: англійська — з ?lang=en (i18n.LANG_PARAM)."""
    if not foreign():
        return APP_URL
    return APP_URL + ("&" if "?" in APP_URL else "?") + f"lang={LANG}"


def cta_html():
    if not T.APP_CTA:
        return ""
    return (f'<aside class="cta"><div><strong>{esc(T.APP_CTA)}</strong><p>{esc(T.APP_CTA_NOTE)}</p></div>'
            f'<a class="button" href="{esc(app_url())}">{esc(T.APP_CTA)} →</a></aside>')


CALC_ICON = ('<svg class="ico" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">'
             '<rect x="3.5" y="5" width="17" height="15" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/>'
             '<path d="M3.5 9.5h17M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
             '<circle cx="12" cy="14.5" r="2.2" fill="currentColor"/></svg>')
THEME_BUTTONS = [("light", "☀️", "Світла тема"), ("dark", "🌙", "Темна тема")]


def logo_svg():
    import brand
    return brand.LOGO_SVG.replace("{c}", "currentColor").replace("<svg ", '<svg class="logo" aria-hidden="true" ', 1)


def menu_html(slug):
    """Список «Калькулятори й календарі» — ті самі пункти й групи, що в шапці застосунку (texts_seo.menu_groups)."""
    def link(s, n, cls=""):
        here = ' aria-current="page"' if s == slug else ""
        return f'<a href="{url(s)}"{cls}{here}>{esc(n)}</a>'
    def tile(s, n):            # плитки, як у «Бібліотеці» (18.12.2026, правка користувачки)
        here = ' aria-current="page"' if s == slug else ""
        inner, kind = T.menu_tile_html(s, n, esc)
        return f'<a class="lib-tile t-{kind}" href="{url(s)}"{here}>{inner}</a>'
    body = "".join(f'<p class="group">{esc(title)}</p><div class="lib-grid calc-grid">'
                   + "".join(tile(s, n) for s, n in items) + "</div>"
                   for title, items in T.menu_groups(T.calendar_year(dt.date.today())))
    body += link(home(), T.MENU_ALL, ' class="all"')
    return (f'<details class="calc-menu"><summary class="pill" title="{esc(T.MENU_TITLE)}">{CALC_ICON}'
            f'<span class="word">{esc(T.MENU_TITLE)}</span><span class="short">{esc(T.MENU_SHORT)}</span>'
            f'<span class="chev" aria-hidden="true"></span></summary>'
            f'<nav class="calc-panel lib-panel calc-tiles" aria-label="{esc(T.MENU_TITLE)}">{body}</nav></details>')


BOOK_ICON = ('<svg class="ico" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">'
             '<path d="M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5z" '
             'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
             '<path d="M12 6.5v13" stroke="currentColor" stroke-width="1.8"/></svg>')


def lib_menu_html(slug):
    """Список «Бібліотека» — ті самі пункти, що в шапці застосунку (seo_library.menu_groups)."""
    import seo_library
    L = seo_library.L                     # тексти мови, що збирається (20.12.2026)

    def link(s, n, cls=""):
        here = ' aria-current="page"' if s == slug else ""
        return f'<a href="{url(s)}"{cls}{here}>{esc(n)}</a>'

    def tile(s, n):
        here = ' aria-current="page"' if s == slug else ""
        inner, kind = seo_library.tile_html(s, n, esc)
        return f'<a class="lib-tile t-{kind}" href="{url(s)}"{here}>{inner}</a>'
    body = "".join(f'<p class="group">{esc(title)}</p><div class="lib-grid{" lib-grid-retro" if title == L.GROUP_RETRO else " lib-grid-3" if title == seo_library.LP.GROUP else " lib-grid-asp" if title == L.GROUP_ASPECTS else " lib-grid-1" if len(items) == 1 else ""}">'
                   + "".join(tile(s, n) for s, n in items) + "</div>" for title, items in seo_library.menu_groups())
    body += link(L.SLUG, L.MENU_ALL, ' class="all"')
    return (f'<details class="calc-menu lib-menu"><summary class="pill" title="{esc(L.MENU_TITLE)}">{BOOK_ICON}'
            f'<span class="word">{esc(L.MENU_TITLE)}</span><span class="short">{esc(L.MENU_TITLE)}</span>'
            f'<span class="chev" aria-hidden="true"></span></summary>'
            f'<nav class="calc-panel lib-panel" aria-label="{esc(L.MENU_TITLE)}">{body}</nav></details>')


def lang_menu_html(slug, pid):
    """Перемикач мов (19.12.2026, прохання користувачки: угорі праворуч, завжди видно, між темою й меню,
    випадаючим списком). Пункт іншої мови веде на ту саму сторінку цією мовою; якщо перекладу немає
    (бібліотека, 404) — цієї мови в списку немає."""
    items = []
    for code, short, name in LANGS:
        if code == LANG:
            target = slug if slug is not None else home()
        else:
            target = counterpart(pid, code)
        if code == LANG:
            items.append(f'<a href="{url(target)}" lang="{code}" hreflang="{code}" aria-current="true">'
                         f'<b class="lang-code">{short}</b> {esc(name)}</a>')
        elif target is None:          # перекладу немає — мову не пропонуємо (рішення користувачки 19.12.2026)
            continue
        else:
            items.append(f'<a href="{url(target)}" lang="{code}" hreflang="{code}" data-lang-set="{code}">'
                         f'<b class="lang-code">{short}</b> {esc(name)}</a>')
    current = dict((c, sh) for c, sh, _ in LANGS)[LANG]
    title = getattr(T, "LANG_LABEL", "Мова")
    return (f'<details class="calc-menu lang-menu"><summary class="pill" title="{esc(title)}" '
            f'aria-label="{esc(title)}{chr(160) if LANG == "fr" else ""}: {esc(current)}"><span class="lang-now">{current}</span>'
            f'<span class="chev" aria-hidden="true"></span></summary>'
            f'<nav class="calc-panel lang-panel" aria-label="{esc(title)}">{"".join(items)}</nav></details>')


def header_html(slug, pid=None):
    """Шапка як у застосунку: логотип і назва ліворуч; праворуч — «Калькулятори й календарі», «Бібліотека», тема,
    мова, вхід у застосунок. Англійською — без «Бібліотеки» й застосунку (поки лише українською)."""
    labels = getattr(T, "THEME_LABELS", None) or {k: t for k, _, t in THEME_BUTTONS}
    theme = "".join(f'<button type="button" data-theme-set="{k}" aria-pressed="false" title="{esc(labels[k])}" '
                    f'aria-label="{esc(labels[k])}">{icon}</button>' for k, icon, _ in THEME_BUTTONS)
    lib = lib_menu_html(slug) if has_library() else ""
    app = f'<a class="pill app" href="{esc(app_url())}">{esc(T.APP_SHORT)}</a>' if T.APP_SHORT else ""
    group = getattr(T, "THEME_GROUP", "Тема сайту")
    return (f'<header class="top"><div class="top-in"><a class="brand" href="{url(home())}">{logo_svg()}'
            f'<span class="brand-text"><b>{esc(T.SITE_NAME)}</b><small>{esc(T.TAGLINE)}</small></span></a>'
            f'<div class="tools">{menu_html(slug)}{lib}{lang_menu_html(slug, pid)}<div class="theme" role="group" aria-label="{esc(group)}">{theme}</div>'
            f'{app}</div></div></header>')


# Тема й вікно — до першого малювання (без «спалаху» іншої теми): спільний із застосунком ключ ncTheme
# (site_theme.SHARED_KEY), інакше світла, як і в застосунку. У вікні застосунку (iframe) — клас nc-embed.
HEAD_SCRIPT = """<script>(function(){var d=document.documentElement,t=null;
try{t=localStorage.getItem('ncTheme')}catch(e){}
d.setAttribute('data-theme',t==='dark'?'dark':'light');
var inside=true;try{inside=window.self!==window.top}catch(e){}
if(inside){d.classList.add('nc-embed');try{d.style.colorScheme=getComputedStyle(parent.document.documentElement).colorScheme||'normal'}catch(e){d.style.colorScheme='normal'}}
})();</script>"""


def theme_css():
    """Кольори тем для сторінок — із застосунку (site_theme, sky, brand): одна палітра на сайт і застосунок."""
    import brand
    import sky
    import site_theme as th
    out = []
    for name, base in (("light", th.LIGHT_VARS), ("dark", th.DARK_VARS)):
        glass = th.GLASS[name]
        v = {"sky-color": sky.PALETTE[name]["sky"], "sky-img": f'url("/assets/sky/sky-{name}.webp")',
             "stars-img": f'url("/assets/sky/stars-{name}.png")', "drift": f'{sky.MOTION[name]["drift"]}s',
             "page": glass["page"], "panel": glass["card"], "panel2": glass["soft2"], "field": glass["current"],
             "text": base["text"], "ink": base["ink"], "muted": base["muted"], "accent": base["accent"],
             "accent-text": base["on-text"], "line": base["line"], "soft-line": base["soft-line"],
             "soft2": glass["soft2"], "current": glass["current"], "drop": base["drop"], "bar": base["bar"],
             "ev": "rgba(240,185,85,.16)" if name == "dark" else "rgba(138,63,22,.10)",
             "logo": brand.LOGO_COLORS[name]}
        sel = ':root, [data-theme="light"]' if name == "light" else '[data-theme="dark"]'
        out.append(sel + " { " + " ".join(f"--{k}: {x};" for k, x in v.items()) + " }")
    return "/* Кольори тем — із site_theme.py (seo_site.theme_css), не правити тут */\n" + "\n".join(out) + "\n"


def footer_html():
    calcs = [(c["slug"], c["nav"]) for c in T.CALCS.values()] + [(a["slug"], a["nav"]) for a in T.ANGLES]
    cals = [(T.TODAY["slug"], T.TODAY["nav"])]
    for y in years():
        cals += [(T.MOONCAL["slug"].format(year=y), T.MOONCAL["nav"].format(year=y)),
                 (T.RETRO_MERCURY["slug"].format(year=y), T.RETRO_MERCURY["nav"].format(year=y)),
                 (T.RETRO_ALL["slug"].format(year=y), T.RETRO_ALL["nav"].format(year=y)),
                 (T.ECLIPSES["slug"].format(year=y), T.ECLIPSES["nav"].format(year=y))]

    def group(title, items):
        return (f'<div><h2>{esc(title)}</h2><ul>'
                + "".join(f'<li><a href="{url(s)}">{esc(n)}</a></li>' for s, n in items) + "</ul></div>")
    lib_group = ""
    if has_library():                  # «Бібліотека» — українською й англійською (з 20.12.2026)
        import seo_library
        L = seo_library.L
        lib = [(L.SLUG, L.GROUP_ALL)] + [(f"{L.SLUG}/#{a}", n) for a, n in (
            (L.ANCHOR_SIGNS, L.GROUP_SIGNS), (L.ANCHOR_PLANETS, L.GROUP_PLANETS), (L.ANCHOR_HOUSES, L.GROUP_HOUSES))]
        lib_group = group(T.FOOTER_GROUPS[2], lib)
    note = esc(T.SOURCE_NOTE.format(first=FIRST, last=LAST))
    lm = legal_mod()
    return (f'<footer class="foot"><div class="foot-links">{group(T.FOOTER_GROUPS[0], calcs)}'
            f'{group(T.FOOTER_GROUPS[1], cals)}{lib_group}</div>'
            f'<p class="note">{note} <a href="{SOURCE_URL}">{esc(T.SOURCE_LINK)}</a> · AGPL-3.0</p>'
            f'<p class="note foot-legal"><a href="{url(lm.PRIVACY_SLUG)}">{esc(lm.PRIVACY_TITLE)}</a> · '
            f'<a href="{url(lm.TERMS_SLUG)}">{esc(lm.TERMS_TITLE)}</a></p></footer>')


# Картинки для прев'ю посилань (og_image.py): ключ → «/og/ключ.jpg?v=…». Заповнює make_og; немає браузера —
# словник порожній і сторінки без og:image (прев'ю лише з текстом, як до 18.12.2026).
OG = {}
OG_SITE = "site"
OG_HOME = "home"          # головна й застосунок /karta/ — фото користувачки (og_image.HOME_PHOTO)


def og_key(key):
    """Ключ картинки прев'ю в межах мови: «site» → «en-site», адреса «en/…» → «en-…» (ім'я файлу без «/»)."""
    if "/" in key and key.split("/", 1)[0] in LANG_MODULES:
        return key.replace("/", "-")
    return f"{LANG}-{key}" if LANG != "uk" else key


def make_og():
    """Одна картинка для всього сайту й окрема для кожного калькулятора (знаки, асцендент, MC, десцендент) —
    для кожної мови свої (англійські — з англійськими підписами, 19.12.2026)."""
    import hashlib
    import og_image
    OG.clear()
    host = "" if SITE_URL == PLACEHOLDER_SITE else SITE_URL.split("://", 1)[-1]
    for lang in LANG_MODULES:
        use_lang(lang)
        try:
            if lang != "uk":
                site_line, calc_line, kicker = T.OG_SITE_LINE, T.OG_CALC_LINE, T.OG_CALC_KICKER
                extra = {"button": T.OG_BUTTON, "tagline": T.OG_TAGLINE, "lang": lang}
            else:
                site_line, calc_line, kicker, extra = og_image.SITE_LINE, og_image.CALC_LINE, og_image.CALC_KICKER, {}
            jobs = [(OG_SITE, T.INDEX["h1"], site_line, "arch", "")]
            jobs += [(c["slug"], c["h1"], calc_line, "bow", kicker) for c in T.CALCS.values()]
            jobs += [(a["slug"], a["h1"], calc_line, "arch", kicker) for a in T.ANGLES]
            for key, title, line, art, kick in jobs:
                name = og_image.make(og_key(key), title, line, art, OUT / "og", kicker=kick, host=host, **extra)
                if name is None:                     # браузера немає — без картинок узагалі, а не частково
                    OG.clear()
                    return
                version = hashlib.sha1((OUT / "og" / name).read_bytes()).hexdigest()[:8]
                OG[og_key(key)] = (f"/og/{name}?v={version}", title)
        finally:
            use_lang("uk")
    name = og_image.photo(OG_HOME, OUT / "og")
    version = hashlib.sha1((OUT / "og" / name).read_bytes()).hexdigest()[:8]
    OG[OG_HOME] = (f"/og/{name}?v={version}", None)


def og_meta(key):
    """Розмітка картинки прев'ю: своя для калькулятора, інакше спільна; без картинок — малий текстовий прев'ю."""
    import og_image
    path, title = OG.get(og_key(key)) or OG.get(og_key(OG_SITE)) or (None, None)
    if path is None:
        return '<meta name="twitter:card" content="summary">'
    alt_site = T.OG_ALT_SITE if foreign() else og_image.ALT_SITE
    alt = esc(f"{title} — {T.SITE_NAME}, {alt_site}" if title else og_image.HOME_ALT)
    image = esc(SITE_URL + path)
    w, h = og_image.SIZE
    return (f'<meta property="og:image" content="{image}">\n<meta property="og:image:type" content="image/jpeg">\n'
            f'<meta property="og:image:width" content="{w}">\n<meta property="og:image:height" content="{h}">\n'
            f'<meta property="og:image:alt" content="{alt}">\n<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:image" content="{image}">')


def alternates_html(pid):
    """hreflang: та сама сторінка іншими мовами; x-default — англійська."""
    if pid is None:
        return ""
    links = [(code, counterpart(pid, code)) for code, _, _ in LANGS]
    links = [(c, s) for c, s in links if s is not None]
    if len(links) < 2:
        return ""
    out = "".join(f'<link rel="alternate" hreflang="{c}" href="{esc(absolute(s))}">\n' for c, s in links)
    default = dict(links).get("en", links[0][1])     # людям з інших мов — англійська (ширша аудиторія)
    return out + f'<link rel="alternate" hreflang="x-default" href="{esc(absolute(default))}">\n'


def page(slug, title, description, h1, body, ld=(), scripts=(), crumb=None, parents=(), og=OG_SITE, pid=None):
    nav, crumb_ld = breadcrumbs(slug, crumb or h1, parents)
    head_title = title if slug == home() else f"{title} | {T.SITE_NAME}"
    script_tags = "".join(f'<script src="{s}" defer></script>' for s in scripts)
    doc = f"""<!DOCTYPE html>
<html lang="{getattr(T, "HTML_LANG", "uk")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(head_title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(absolute(slug))}">
{alternates_html(pid)}<meta property="og:type" content="website">
<meta property="og:locale" content="{getattr(T, "OG_LOCALE", "uk_UA")}">
<meta property="og:site_name" content="{esc(T.SITE_NAME)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(absolute(slug))}">
{og_meta(og)}
{HEAD_SCRIPT}
{ads.head_html()}
{stats.head_html()}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/IBMPlex-sans-normal-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={ASSET_VERSION['v']}">
{json_ld(crumb_ld, *ld)}
{script_tags}
<script src="/assets/zirnyk.js?v={ASSET_VERSION['v']}" defer></script>
</head>
<body>
{header_html(slug, pid)}
<main>
{nav}
<h1>{esc(h1)}</h1>
{body}
{ads.slot_html(getattr(T, "ADS_LABEL", None))}
</main>
{footer_html()}
</body>
</html>
"""
    target = OUT / slug / "index.html" if slug else OUT / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(doc, encoding="utf-8")
    PAGES.append((slug, title))


def web_app_ld(slug, name, description):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": absolute(slug),
            "description": description, "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
            "inLanguage": getattr(T, "HTML_LANG", "uk"), "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": getattr(T, "CURRENCY", "UAH")}}


# ======================================================================================
# Сторінки
# ======================================================================================

def sign_list_html(body, texts, title, item):
    rows = []
    south = T.CALCS[body].get("south") if body else None
    for key in SIGNS:
        extra = (f'<p class="small sign-south">{esc(south.format(loc=sign_loc(opposite(key))))}</p>'
                 if south else "")
        rows.append(f'<section class="sign" id="sign-{key}"><h3><span class="glyph">{glyph(key)}</span> '
                    f'{esc(item.format(planet=T.CALCS[body]["planet"] if body else "", loc=sign_loc(key)))}</h3>'
                    f'{extra}<p class="sign-text">{esc(texts[key])}</p></section>')
    return f'<section class="signs"><h2>{esc(title)}</h2>{"".join(rows)}</section>'


def form_html():
    zones = "".join(f'<option value="{esc(z)}">{esc(n)}</option>' for z, n in T.ZONES)
    local = " data-local-zone" if getattr(T, "ZONE_PICK_LOCAL", False) else ""
    return (f'<form class="calc" data-calc{local} novalidate>'
            f'<label>{esc(T.FORM_DATE)}<input type="date" name="date" required min="{FIRST}-01-01" '
            f'max="{LAST}-12-31"></label>'
            f'<label>{esc(T.FORM_TIME)} <small>({esc(T.FORM_TIME_HINT)})</small><input type="time" name="time">'
            f'</label>'
            f'<label>{esc(T.FORM_ZONE)}<select name="zone">{zones}</select></label>'
            f'<button type="submit">{esc(T.FORM_BUTTON)}</button></form>'
            f'<div class="result" data-result aria-live="polite"></div>'
            f'<p class="privacy">{esc(T.CALC_PRIVACY)}</p>')


def calc_config(body):
    c = T.CALCS[body]
    return {"body": body, "planet": c["planet"], "first": FIRST, "last": LAST, "msg": T.JS,
            "change": T.CHANGE[body], "signs": SIGNS,
            "nom": {k: sign_nom(k) for k in SIGNS}, "loc": {k: sign_loc(k) for k in SIGNS},
            "glyph": {k: glyph(k) for k in SIGNS}, "south": c.get("south", ""),
            "more_url": planet_more_url(body),
            "more_sign": sign_more_urls() if body == "Sun" else {}}


def sign_more_urls():
    """«Знак зодіаку»: «Докладніше» веде на статтю про знак (19.12.2026, рішення користувачки)."""
    import seo_library
    if not has_library():
        return {}
    return {k: url(seo_library.sign_slug(k)) for k in SIGNS}


def planet_more_url(body):
    """«Докладніше» під результатом калькулятора планети веде на статтю про планету в бібліотеці (19.12.2026,
    прохання користувачки). Для вузлів, Хірона й Ліліт статей ще немає — посилання лишається на опис знака нижче."""
    import seo_library
    if not has_library():
        return ""
    L = seo_library.L
    if body in seo_library.LP.POINTS:                        # вузли, Хірон, Ліліт — статті з 19.12.2026
        return url(seo_library.point_slug(body))
    return url(seo_library.planet_slug(body)) if body in L.PLANETS and body != "Sun" else ""


def sun_dates_html():
    year = dates_year()
    items = ingresses("Sun")["items"]
    start = dt.datetime(year, 1, 1, tzinfo=ZONE).timestamp() / 60
    end = dt.datetime(year + 1, 1, 1, tzinfo=ZONE).timestamp() / 60
    inside = [x for x in items if start <= x[0] < end]
    prev = [x for x in items if x[0] < start][-1]
    nxt = [x for x in items if x[0] >= end][0]
    seq = [prev] + inside + [nxt]
    rows = []
    for a, b in zip(seq, seq[1:]):
        ta, tb = kyiv(a[0]), kyiv(b[0])
        rows.append(f'<tr><td><span class="glyph">{glyph(SIGNS[a[1]])}</span> {esc(sign_nom(SIGNS[a[1]]))}</td>'
                    f'<td>{esc(day_text(ta.date(), year))}, {ta:%H:%M}</td><td>{esc(day_text(tb.date(), year))}, {tb:%H:%M}</td>'
                    f'</tr>')
    c = T.CALCS["Sun"]
    head = "".join(f"<th>{esc(h)}</th>" for h in c.get("dates_head", ("Знак", "Сонце входить", "Сонце виходить")))
    return (f'<section><h2>{esc(c["dates_title"].format(year=year))}</h2>'
            f'<table class="data"><thead><tr>{head}</tr>'
            f'</thead><tbody>{"".join(rows)}</tbody></table><p class="small">{esc(c["dates_note"])}</p></section>')


def sign_texts(body):
    """Тлумачення знаків калькулятора: з повної карти (texts_core) або нові (texts_points: Хірон, Ліліт)."""
    key = T.SIGN_TEXT_KEY[body]
    if foreign():
        return getattr(signs_mod(), key)
    import texts_core as TC
    import texts_points as TP
    return getattr(TC, key, None) or getattr(TP, key)


def build_calc(body):
    import texts_core as TC
    c = T.CALCS[body]
    fill = {"first": FIRST, "last": LAST, **span_text(body)}
    description = c["description"].format(**fill)
    lead = c["lead"].format(**fill)
    texts = sign_texts(body)
    faq, faq_ld = faq_html([(q.format(**fill), a.format(**fill)) for q, a in c["faq"]])
    cfg = json.dumps(calc_config(body), ensure_ascii=False).replace("</", "<\\/")
    body_html = (f'<p class="lead">{esc(lead)}</p>{form_html()}'
                 f'<script type="application/json" id="zc-config">{cfg}</script>'
                 f'{cta_html()}{sun_dates_html() if body == "Sun" else ""}'
                 f'{sign_list_html(body, texts, c["list_title"], T.SIGN_ITEM)}{faq}')
    page(c["slug"], c["title"], description, c["h1"], body_html,
         ld=[web_app_ld(c["slug"], c["h1"], description), faq_ld],
         scripts=[f"/data/{body.lower()}.js"], crumb=c["nav"], og=c["slug"], pid=("calc", body))


def angle_form_html():
    return (f'<form class="calc angle" data-angle novalidate>'
            f'<label>{esc(T.FORM_DATE)}<input type="date" name="date" required min="{FIRST}-01-01" '
            f'max="{LAST}-12-31"></label>'
            f'<label>{esc(T.ANGLE_FORM_TIME)} <small>({esc(T.ANGLE_FORM_TIME_HINT)})</small>'
            f'<input type="time" name="time" required></label>'
            f'<label class="city">{esc(T.ANGLE_FORM_CITY)} <small>({esc(T.ANGLE_FORM_CITY_HINT)})</small>'
            f'<input type="text" name="city" autocomplete="off" spellcheck="false" role="combobox" '
            f'aria-autocomplete="list" aria-expanded="false" aria-controls="za-list"></label>'
            f'<button type="submit">{esc(T.FORM_BUTTON)}</button>'
            f'<ul class="city-list" id="za-list" role="listbox" hidden></ul></form>'
            f'<div class="result" data-result aria-live="polite"></div>'
            f'<p class="privacy">{esc(T.ANGLE_PRIVACY)}</p>')


def angle_config(a):
    import places
    return {"key": a["key"], "point": a["point"], "first": FIRST, "last": LAST, "msg": T.ANGLE_JS,
            "signs": SIGNS, "nom": {k: sign_nom(k) for k in SIGNS}, "loc": {k: sign_loc(k) for k in SIGNS},
            "glyph": {k: glyph(k) for k in SIGNS}, "countries": {} if foreign() else places.COUNTRY_UK,
            "others": [{"key": b["key"], "point": b["point"], "url": url(b["slug"])} for b in T.ANGLES if b is not a],
            "more_url": url(seo_library_point_slug(a["key"])) if seo_library_point_slug(a["key"]) else "",
            "more_text": a["more"],
            "ic": ({**{k: a["ic"][k] for k in ("lead", "result", "more")}, "point": "IC",
                    "url": url(_ic_slug()) if _ic_slug() else "#ic-signs"} if "ic" in a else None)}


def _ic_slug():
    """Стаття про IC; None — англійською ще не перекладено."""
    import seo_library
    if not has_library():
        return None
    return seo_library.point_slug("Imum_Coeli") if "Imum_Coeli" in seo_library.LP.POINTS else None


def seo_library_point_slug(key):
    """Кут калькулятора → стаття бібліотеки (19.12.2026)."""
    import seo_library
    if not has_library():
        return None
    point = {"Asc": "Ascendant", "MC": "Medium_Coeli", "Dsc": "Descendant"}[key]
    return seo_library.point_slug(point) if point in seo_library.LP.POINTS else None    # None — ще не перекладено


def build_angle(a):
    """Асцендент, MC чи десцендент: форма (дата, час, місто) → кут рахує браузер (zirnyk.js, initAngle)."""
    TC = signs_mod() if foreign() else importlib.import_module("texts_core")
    texts = getattr(TC, {"Asc": "ASC_IN", "MC": "MC_IN", "Dsc": "DSC_IN"}[a["key"]])
    faq, faq_ld = faq_html(a["faq"])
    cfg = json.dumps(angle_config(a), ensure_ascii=False).replace("</", "<\\/")
    more = (f'<p><a href="{url(seo_library_point_slug(a["key"]))}">{esc(a["more"])}</a></p>'
            if seo_library_point_slug(a["key"]) else "")
    # знаки плитками (19.12.2026, прохання користувачки): спершу MC, того ж дня — асцендент і десцендент
    rows = tabs_html(a["list_title"], "sign", "".join(
        f'<section class="lib-entry" id="sign-{k}"><h3><span class="glyph">{glyph(k)}</span> '
        f'{esc(a["item"].format(loc=sign_loc(k)))}</h3><p class="sign-text">{esc(texts[k])}</p></section>'
        for k in SIGNS))
    body = (f'<p class="lead">{esc(a["lead"])}</p>{angle_form_html()}'
            f'<script type="application/json" id="za-config">{cfg}</script>'
            f'<section><h2>{esc(a["how_title"])}</h2><p>{esc(a["how"])}</p>{more}</section>{ic_about_html(a)}'
            f'{cta_html()}<section class="signs"><h2>{esc(a["list_title"])}</h2>{rows}</section>{ic_html(a)}{faq}')
    page(a["slug"], a["title"], a["description"], a["h1"], body,
         ld=[web_app_ld(a["slug"], a["h1"], a["description"]), faq_ld], scripts=["/data/cities.js"],
         crumb=a["nav"], og=a["slug"], pid=("angle", T.ANGLES.index(a)))


def tabs_html(label, prefix, rows):
    """Плитки 12 знаків (#<prefix>-<знак>) над текстами; один текст за раз — zirnyk.js initLibTabs."""
    chips = "".join(f'<a href="#{prefix}-{k}"><span class="glyph" aria-hidden="true">{glyph(k)}</span> '
                    f'{esc(sign_nom(k))}</a>' for k in SIGNS)
    return (f'<div class="lib-tabs" data-lib-tabs aria-label="{esc(label)}">'
            f'<p class="chips lib-chips">{chips}</p>{rows}</div>')


def ic_about_html(a):
    """Калькулятор MC: що таке IC — одразу під «Як калькулятор рахує MC» (19.12.2026)."""
    if "ic" not in a:
        return ""
    ic = a["ic"]
    target = url(_ic_slug()) if _ic_slug() else "#ic-signs"
    return (f'<section id="ic"><h2>{esc(ic["title"])}</h2><p>{esc(ic["lead"])}</p>'
            f'<p><a href="{target}">{esc(ic["more"])}</a></p></section>')


def ic_html(a):
    """Калькулятор MC: IC у 12 знаках плитками (19.12.2026). Результат IC браузер складає з цих текстів
    (#ic-<знак> .sign-text)."""
    if "ic" not in a:
        return ""
    TC = signs_mod() if foreign() else importlib.import_module("texts_core")
    ic = a["ic"]
    rows = "".join(f'<section class="lib-entry" id="ic-{k}"><h3><span class="glyph">{glyph(k)}</span> '
                   f'{esc(ic["result"].format(loc=sign_loc(k)))}</h3><p class="sign-text">{esc(TC.IC_IN[k])}</p>'
                   f'</section>' for k in SIGNS)
    return (f'<section class="signs" id="ic-signs"><h2>{esc(ic["list_title"])}</h2>'
            f'{tabs_html(ic["list_title"], "ic", rows)}</section>')


def build_today():
    from sky_today import MOON_MOOD, PHASE_ICON, PHASE_MOOD, PHASES
    if foreign():
        MOON_MOOD, PHASE_MOOD, PHASES = T.MOON_MOOD, T.PHASE_MOOD, T.PHASES
    t = T.TODAY
    faq, faq_ld = faq_html(t["faq"])
    cfg = {"tz": None if foreign() else "Europe/Kiev", "phases": PHASES, "icons": PHASE_ICON, "phase_mood": PHASE_MOOD, "moon_mood": MOON_MOOD,
           "signs": SIGNS, "nom": {k: sign_nom(k) for k in SIGNS}, "loc": {k: sign_loc(k) for k in SIGNS},
           "glyph": {k: glyph(k) for k in SIGNS}, "labels": {k: t[k] for k in ("until", "now", "phase", "sign",
                                                                               "mood_label", "orbit_aria",
                                                                               "orbit_earth", "orbit_sun",
                                                                               "orbit_now", "orbit_today")}}
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")
    links = "".join(f'<a href="{url(T.MOONCAL["slug"].format(year=y))}">{esc(T.MOONCAL["nav"].format(year=y))}</a>'
                    for y in years())
    body = (f'<p class="lead">{esc(t["lead"])}</p>'
            f'<div class="today" data-today><noscript><p>{esc(t["noscript"])}</p></noscript></div>'
            f'<section><h2>{esc(t["next_title"])}</h2><div class="lph" data-orbit></div>'
            f'<ul class="next" data-next></ul>'
            f'<p class="small">{esc(t["orbit_note"])} {esc(t["zone_note"])}</p><p class="chips">{links}</p></section>'
            f'<script type="application/json" id="zt-config">{cfg_json}</script>{cta_html()}{faq}')
    page(t["slug"], t["title"], t["description"], t["h1"], body, ld=[faq_ld],
         scripts=["/data/moon.js", "/data/lunations.js"], crumb=t["nav"], pid=("today", None))


def syzygy_name(kind, key):
    """«Молодик у Козерозі», «Повня в Раку» (у/в — за милозвучністю, interpret.euphony)."""
    from interpret import euphony
    if foreign():
        return (T.SYZYGY["new_item"] if kind == "new" else T.SYZYGY["full_item"]).format(loc=sign_loc(key))
    return euphony((T.SYZYGY["new_item"] if kind == "new" else T.SYZYGY["full_item"]).format(loc=sign_loc(key)))


def build_syzygy():
    """«Повня й молодик сьогодні»: найближчі молодик і повня (браузер шукає в ZD.Syzygy) + тексти для всіх знаків."""
    if foreign():
        TP = signs_mod()
        loc = T.SIGN_LOC

        def new_text(k):
            return TP.new_text(k, loc)

        def full_text(k, sun):
            return TP.full_text(k, sun, loc)
    else:
        import texts_points as TP
        new_text, full_text = TP.new_text, TP.full_text
    p = T.SYZYGY
    faq, faq_ld = faq_html(p["faq"])
    sections = []
    for kind, table, title, icon in (("new", TP.NEW_MOON, p["new_title"], "🌑"), ("full", TP.FULL_MOON, p["full_title"],
                                                                                    "🌕")):
        rows = []
        for key in SIGNS:
            text = new_text(key) if kind == "new" else full_text(key, opposite(key))
            name = syzygy_name(kind, key)
            rows.append(f'<section class="lib-entry" id="{kind}-{key}"><h3><span class="glyph">{glyph(key)}</span> '
                        f'{esc(name)}</h3><p class="sign-text">{esc(text)}</p>'
                        f'<p class="sign-step"><b>{esc(p["step"])}</b> {esc(table[key][1])}</p></section>')
        # плитки знаків, як у «Бібліотеці» (19.12.2026): видно один текст, клік на знак перемикає (zirnyk.js initLibTabs);
        # без скрипту — усі 12 підряд
        chips = "".join(f'<a href="#{kind}-{k}"><span class="glyph" aria-hidden="true">{glyph(k)}</span> '
                        f'{esc(sign_nom(k))}</a>' for k in SIGNS)
        sections.append(f'<section class="signs"><h2>{icon} {esc(title)}</h2>'
                        f'<div class="lib-tabs" data-lib-tabs aria-label="{esc(title)}">'
                        f'<p class="chips lib-chips">{chips}</p>{"".join(rows)}</div></section>')
    built = [y for y in years()]
    cfg = {"tz": None if foreign() else "Europe/Kiev",
           "signs": SIGNS, "nom": {k: sign_nom(k) for k in SIGNS}, "gen": {k: sign_gen(k) for k in SIGNS},
           "loc": {k: sign_loc(k) for k in SIGNS}, "glyph": {k: glyph(k) for k in SIGNS},
           "labels": {k: p[k] for k in ("next_new", "next_full", "today_new", "today_full", "new_item",
                                        "full_item", "line", "eclipse", "eclipse_link", "step", "list_new",
                                        "list_full")},
           "names": {kind: {k: syzygy_name(kind, k) for k in SIGNS} for kind in ("new", "full")},
           "eclipses": ["", *[T.ECLIPSE_TYPE[k] for k in ECLIPSE_KINDS]],
           "ecl_urls": {str(y): url(T.ECLIPSES["slug"].format(year=y)) for y in built}}
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")
    chips = "".join(f'<a href="{url(T.MOONCAL["slug"].format(year=y))}">{esc(T.MOONCAL["nav"].format(year=y))}</a>'
                    for y in built)
    body = (f'<p class="lead">{esc(p["lead"])}</p>'
            f'<div class="today syz" data-syz><noscript><p>{esc(p["noscript"])}</p></noscript></div>'
            f'<section><h2>{esc(p["list_title"])}</h2><ul class="next" data-syz-list></ul>'
            f'<p class="small">{esc(p["zone_note"])}</p>'
            f'<p class="chips"><a href="{url(T.TODAY["slug"])}">{esc(T.TODAY["nav"])}</a>{chips}</p></section>'
            f'<script type="application/json" id="zs-config">{cfg_json}</script>'
            f'{"".join(sections)}{cta_html()}{faq}')
    page(p["slug"], p["title"], p["description"], p["h1"], body, ld=[faq_ld], scripts=["/data/syzygies.js"],
         crumb=p["nav"], pid=("syzygy", None))


def moon_disc_svg(angle, size=28):
    """Вигляд Місяця із Землі за кутом Сонце–Місяць (0 — молодик, 180 — повня), як phasePath у zirnyk.js."""
    import math
    r, c = size / 2 - 1, size / 2
    k = math.cos(math.radians(angle))
    lit = ""
    if not (k > 0.999):
        right = angle % 360 < 180
        rx = abs(k) * r
        outer = 1 if right else 0
        inner = (0 if k > 0 else 1) if right else (1 if k > 0 else 0)
        lit = (f'<path class="mc-lit" d="M{c},{c - r:.2f} A{r:.2f},{r:.2f} 0 0 {outer} {c},{c + r:.2f} '
               f'A{rx:.2f},{r:.2f} 0 0 {inner} {c},{c - r:.2f}Z"/>')
    return (f'<svg class="mc-disc" viewBox="0 0 {size} {size}" width="{size}" height="{size}" aria-hidden="true">'
            f'<circle class="mc-dark" cx="{c}" cy="{c}" r="{r:.2f}"/>{lit}</svg>')


def calendar_months(year, today=None):
    """Місяці сторінки календаря року: 12 місяців року, а в грудні попереднього року — ще цей грудень на початку
    (прохання користувачки 17.12.2026: «зроби його на грудень 2026 і на 2027 рік»)."""
    today = today or dt.date.today()
    lead = [(year - 1, 12)] if (today.year, today.month) == (year - 1, 12) else []
    return lead + [(year, m) for m in range(1, 13)]


def _months_gen():
    """«1 грудня», а не «1 грудень» — підпис дня для читачів екрана в календарі (22.12.2026)."""
    from texts_transits import MONTHS_GEN
    return MONTHS_GEN


def build_moon_calendar(year):
    """Наочний місячний календар (17.12.2026, прохання користувачки): кожен місяць — сітка Пн–Нд; у дні —
    вигляд Місяця о полудні (кут між двома сусідніми фазами бібліотеки, приблизно), знак Місяця й година переходу,
    молодик, чверті й повня з часом (ZD.Lunations бібліотеки). Київський час."""
    from sky_today import PHASE_ICON, PHASES
    if foreign():
        PHASES = T.PHASES
    m = T.MOONCAL
    moon = ingresses("Moon")
    times = [x[0] for x in moon["items"]]
    lun = lunations()
    lun_times = [x[0] for x in lun]

    def sign_at(minute):
        i = bisect.bisect_right(times, minute) - 1
        return moon["items"][i][1] if i >= 0 else moon["start"]

    def angle_at(minute):
        i = bisect.bisect_right(lun_times, minute) - 1
        t0, k = lun[i]
        t1 = lun[i + 1][0]
        return (k * 45 + 45 * (minute - t0) / (t1 - t0)) % 360

    def minute_of(day, hour=0):
        return dt.datetime(day.year, day.month, day.day, hour, tzinfo=ZONE).timestamp() / 60

    months_spec = calendar_months(year)
    months, summary = [], []
    full_count = new_count = 0
    head = "".join(f'<li class="mc-wd" aria-hidden="true">{esc(w)}</li>' for w in T.WEEKDAYS)
    for y, month in months_spec:
        cells = []
        day = dt.date(y, month, 1)
        while day.month == month:
            a, nxt = minute_of(day), day + dt.timedelta(days=1)
            b = minute_of(nxt)
            s0 = SIGNS[sign_at(a)]
            events = [x for x in lun[bisect.bisect_left(lun_times, a):bisect.bisect_left(lun_times, b)]
                      if x[1] % 2 == 0]
            angle = events[0][1] * 45 if events else angle_at(minute_of(day, 12))
            sign = (f'<span class="mc-sign"><span class="glyph">{glyph(s0)}</span> '
                    f'<span class="mc-sname">{esc(sign_nom(s0))}</span></span>')
            for t_, s_, _ in moon["items"][bisect.bisect_left(times, a):bisect.bisect_left(times, b)]:
                sign += (f'<span class="mc-to">{esc(m["from_time"].format(time=f"{kyiv(t_):%H:%M}", sign=""))}'
                         f'<span class="glyph">{glyph(SIGNS[s_])}</span> '
                         f'<span class="mc-sname">{esc(sign_nom(SIGNS[s_]))}</span></span>')
            ev = "".join(f'<span class="mc-ev mc-k{k}"><span class="mc-ev-name">{esc(PHASES[k])}</span> '
                         f'<span class="mc-time">{kyiv(t_):%H:%M}</span></span>' for t_, k in events)
            cls = "mc-day" + "".join(f" mc-k{k}" for _, k in events) + (" mc-we" if day.weekday() >= 5 else "")
            start = f' style="grid-column-start:{day.weekday() + 1}"' if day.day == 1 else ""
            cells.append(f'<li class="{cls}" data-date="{day:%Y-%m-%d}"{start}>'
                         f'<span class="mc-num">{day.day}<span class="sr-only"> {esc(getattr(T, "MONTHS_SR", T.MONTHS_NOM)[month - 1] if foreign() else _months_gen()[month - 1])}, '
                         f'{esc(T.WEEKDAYS[day.weekday()])}</span></span>{moon_disc_svg(angle)}{sign}{ev}</li>')
            for t_, k in events:
                if y == year and k == 4:
                    full_count += 1
                if y == year and k == 0:
                    new_count += 1
                if k in (0, 4):
                    summary.append((t_, k))
            day = nxt
        months.append(f'<section class="month" id="m{y}-{month:02d}"><h2>{esc(T.MONTHS_NOM[month - 1])} {y}</h2>'
                      f'<ol class="mc-grid">{head}{"".join(cells)}</ol></section>')
    toc = "".join(f'<a href="#m{y}-{mo:02d}">{esc(T.MONTHS_NOM[mo - 1])}{"" if y == year else f" {y}"}</a>'
                  for y, mo in months_spec)
    summ = "".join(f'<li>{PHASE_ICON[k]} {esc(PHASES[k])} — {esc(day_text(kyiv(t_).date(), year))}, '
                   f'{kyiv(t_):%H:%M}, {esc(sign_loc(SIGNS[sign_at(t_)]))}</li>' for t_, k in summary)
    fill = {"year": year, "full_count": full_count, "new_count": new_count, "prev": year - 1}
    extra = len(months_spec) > 12
    lead = m["lead"].format(**fill) + (" " + m["lead_dec"].format(**fill) if extra else "")
    legend = (f'<p class="mc-legend small">{moon_disc_svg(180, 18)} {esc(m["legend"])}</p>')
    faq, faq_ld = faq_html([(q.format(**fill), a.format(**fill)) for q, a in m["faq"]])
    title_sum = (m["summary_title_dec"] if extra else m["summary_title"]).format(**fill)
    body = (f'<p class="lead">{esc(lead)}</p><p class="chips">{toc}</p>{legend}'
            f'<section><h2>{esc(title_sum)}</h2><ul class="cols">{summ}</ul></section>'
            f'{"".join(months)}{cta_html()}{faq}')
    slug = m["slug"].format(year=year)
    page(slug, m["title"].format(**fill), m["description"].format(**fill), m["h1"].format(**fill), body,
         ld=[faq_ld], crumb=m["nav"].format(**fill), pid=("mooncal", year))


def cycle_line_html(c, year):
    """Один період ретроградності — пряма часова шкала (17.12.2026, прохання користувачки замість таблиці):
    тінь перед → розворот назад → розворот уперед → тінь після; відрізки й позначки стоять пропорційно часу,
    підписи — дата (з часом для розворотів) і градус знака. Розвороти підписано над лінією, тінь — під нею."""
    m = {k: c[k]["moment"].astimezone(ZONE) for k in ("pre", "sr", "sd", "post")}
    t0, t1 = m["pre"].timestamp(), m["post"].timestamp()
    pct = {k: (v.timestamp() - t0) / max(1, t1 - t0) * 100 for k, v in m.items()}
    marks = []
    for key, label, mark, with_time in (("pre", T.RETRO_ROW_PRE, "", False), ("sr", T.RETRO_ROW_SR, "℞", True),
                                        ("sd", T.RETRO_ROW_SD, "D", True), ("post", T.RETRO_ROW_POST, "", False)):
        when = day_text(m[key].date(), year) + (f", {m[key]:%H:%M}" if with_time else "")
        sym = f'<span class="rt-sym" aria-hidden="true">{mark}</span> ' if mark else ""
        marks.append(f'<li class="rt-mark rt-{key}" style="--x:{pct[key]:.2f}%"><span class="rt-dot"></span>'
                     f'<span class="rt-lab"><span class="rt-name">{sym}{esc(label)}</span>'
                     f'<span class="rt-when">{esc(when)}</span>'
                     f'<span class="rt-deg">{esc(deg_text(c[key]["pos"], c[key]["sign"]))}</span></span></li>')
    span = esc(T.RETRO_PERIOD.format(sr=day_text(m["sr"].date(), year), sd=day_text(m["sd"].date(), year)))
    return (f'<div class="rt-period"><p class="rt-span">{span}</p>'
            f'<div class="rt-line" style="--a:{pct["sr"]:.2f}%;--b:{pct["sd"]:.2f}%">'
            f'<div class="rt-track" aria-hidden="true"><i class="rt-shadow"></i><i class="rt-retro"></i></div>'
            f'<ol class="rt-marks">{"".join(marks)}</ol></div></div>')


class _RetroEn:
    """Тексти ретроградності англійською під іменами texts_retro."""
    def __getattr__(self, name):
        return getattr(T, {"NAME": "RETRO_NAME", "RETRO_ADJ": "RETRO_ADJ", "FREQ": "RETRO_FREQ", "GOOD": "RETRO_GOOD",
                           "CAREFUL": "RETRO_CAREFUL", "SHADOW_ABOUT": "RETRO_SHADOW_ABOUT",
                           "GOOD_LABEL": "RETRO_GOOD_LABEL", "CAREFUL_LABEL": "RETRO_CAREFUL_LABEL"}[name])


def retro_texts():
    if foreign():
        return _RetroEn()
    import texts_retro as TR
    return TR


def retro_duration(c):
    import retro
    if foreign():
        return T.duration((c["sd"]["day"] - c["sr"]["day"]).days)
    return retro.duration(c)


def planet_cycles_html(planet, own, year):
    """Картка планети: «Уран ретроградний: 2 періоди», шкала на кожен період і один опис для всіх."""
    TR = retro_texts()
    title = (T.RETRO_PLANET_TITLE_FEM if planet in TR.RETRO_ADJ else T.RETRO_PLANET_TITLE).format(
        name=TR.NAME[planet], count=periods_text(len(own)))
    durs = list(dict.fromkeys(retro_duration(c) for c in own))
    freq = TR.FREQ[planet]
    if len(own) > 1:                                     # «цього разу» — лише коли період один
        assert T.RETRO_THIS_TIME in freq, planet
        freq = freq.replace(T.RETRO_THIS_TIME, T.RETRO_EACH_TIME)
    text = (f'<p>{esc(freq.format(dur=durations_text(durs)))}</p>'
            f'<p><b>{esc(TR.GOOD_LABEL)}</b> {esc(TR.GOOD[planet])}</p>'
            f'<p><b>{esc(TR.CAREFUL_LABEL)}</b> {esc(TR.CAREFUL[planet])}</p>')
    lines = "".join(cycle_line_html(c, year) for c in own)
    return f'<article class="cycle"><h3>{esc(title)}</h3>{lines}{text}</article>'


def durations_text(durs):
    """«3 тижні» і «4 тижні» → «3 або 4 тижні»; різні слова («2 тижні», «5 тижнів») — повністю."""
    parts = [d.split(" ", 1) for d in durs]
    if len(parts) > 1 and len({w for _, w in parts}) == 1:
        return T.RETRO_OR.join(n for n, _ in parts) + " " + parts[0][1]
    return T.RETRO_OR.join(durs)


def periods_text(n):
    if foreign():
        return T.periods_text(n)
    word = "період" if n % 10 == 1 and n % 100 != 11 else (
        "періоди" if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else "періодів")
    return f"{n} {word}"


def build_retro(year, mercury_only):
    import retro
    TR = retro_texts()
    spec = T.RETRO_MERCURY if mercury_only else T.RETRO_ALL
    cycles = [c for c in retro_cycles(year) if not mercury_only or c["planet"] == "Mercury"]
    in_year = [c for c in cycles if c["sr"]["moment"].astimezone(ZONE).year <= year
               and c["sd"]["moment"].astimezone(ZONE).year >= year]
    count_word = T.RETRO_COUNT.get(len(in_year), str(len(in_year)))
    fill = {"year": year, "count_word": count_word, "count_cap": count_word[:1].upper() + count_word[1:]}
    blocks, jumps = [], []
    for planet in retro.PLANETS:
        own = [c for c in cycles if c["planet"] == planet]
        if not own:
            continue
        head = "" if mercury_only else f'<h2><span class="glyph">{glyph(planet)}</span> {esc(TR.NAME[planet])}</h2>'
        anchor = f"rt-{planet.lower()}"
        blocks.append(f'<section id="{anchor}" class="rt-sec">{head}{planet_cycles_html(planet, own, year)}</section>')
        jumps.append(f'<a href="#{anchor}"><span class="glyph">{glyph(planet)}</span> {esc(TR.NAME[planet])}</a>')
    # Список планет угорі — переходи до графіків на цій сторінці (19.12.2026, прохання користувачки)
    jump = "" if mercury_only else f'<nav class="chips rt-jump" aria-label="{esc(T.RETRO_JUMP)}">{"".join(jumps)}</nav>'
    faq, faq_ld = faq_html([(q.format(**fill), a.format(**fill)) for q, a in spec["faq"]])
    other = (T.RETRO_ALL if mercury_only else T.RETRO_MERCURY)
    link = f'<p class="chips"><a href="{url(other["slug"].format(year=year))}">{esc(other["nav"].format(year=year))}</a></p>'
    body = (f'<p class="lead">{esc(spec["lead"].format(**fill))}</p>{jump}<p class="small">{esc(TR.SHADOW_ABOUT)}</p>'
            f'{"".join(blocks)}{link}{cta_html()}{faq}')
    slug = spec["slug"].format(year=year)
    page(slug, spec["title"].format(**fill), spec["description"].format(**fill), spec["h1"].format(**fill), body,
         ld=[faq_ld], crumb=spec["nav"].format(**fill), pid=("retro_m" if mercury_only else "retro_all", year))


def eclipse_svg(kind, kind_type, n=0):
    """Схема затемнення (17.12.2026, прохання користувачки): Сонце ліворуч, промені, тінь і півтінь.
    Сонячне — Місяць між Сонцем і Землею; повне — конус повної тіні торкається Землі, кільцеподібне — закінчується
    перед нею (далі антитінь), гібридне — вершина на поверхні, часткове — повна тінь повз Землю. Місячне — Земля
    між Сонцем і Місяцем; Місяць у повній тіні, частково в ній або лише в півтіні. Не в масштабі (так і сказано
    в підписі для читачів екрана); вид затемнення дає бібліотека."""
    W, H, cy = 300, 112, 50
    # n — номер схеми на сторінці: id градієнтів мають бути різні (кілька затемнень на одній сторінці)
    g = [f'<defs><linearGradient id="ecl-beam-{n}" x1="0" x2="1"><stop offset="0" stop-color="#f2b84b" stop-opacity=".38"/>'
         '<stop offset="1" stop-color="#f2b84b" stop-opacity=".06"/></linearGradient>'
         f'<radialGradient id="ecl-sun-{n}"><stop offset=".55" stop-color="#ffd978"/><stop offset="1" stop-color="#f2a33a"/>'
         '</radialGradient></defs>',
         f'<polygon class="ecl-beam" points="27,{cy - 26} {W},{cy - 46} {W},{cy + 46} 27,{cy + 26}" '
         f'fill="url(#ecl-beam-{n})"/>']

    def poly(cls, pts):
        return f'<polygon class="{cls}" points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}"/>'

    def label(x, text):
        return f'<text class="ecl-lab" x="{x}" y="{H - 4}" text-anchor="middle">{esc(text)}</text>'

    sun = f'<circle cx="27" cy="{cy}" r="26" fill="url(#ecl-sun-{n})"/>'

    def night(x, y, r):                                  # бік, відвернутий від Сонця, — темніший
        return f'<path class="ecl-night" d="M{x},{y - r} A{r},{r} 0 0 1 {x},{y + r}Z"/>'
    earth_r, moon_r = 20, 7
    if kind == "solar":
        mx, ex = 150, 262
        my = cy - 31 if kind_type == "partial" else cy
        apex = {"total": ex + 4, "annular": ex - 58, "annular-total": ex - earth_r + 1}.get(kind_type, ex + 4)
        earth = f'<circle class="ecl-earth" cx="{ex}" cy="{cy}" r="{earth_r}"/>' + night(ex, cy, earth_r)
        shadows = [poly("ecl-pen", [(mx, my - moon_r), (W, my - moon_r - 26), (W, my + moon_r + 26), (mx, my + moon_r)]),
                   poly("ecl-umb", [(mx, my - moon_r), (apex, my), (mx, my + moon_r)])]
        if kind_type in ("annular", "annular-total"):
            k = (W - apex) / (apex - mx) * moon_r
            shadows.insert(1, poly("ecl-ant", [(apex, my), (W, my - k), (W, my + k)]))
        caster = f'<circle class="ecl-moon" cx="{mx}" cy="{my}" r="{moon_r}"/>' + night(mx, my, moon_r)
        parts = [earth, *shadows, caster, sun, label(27, T.ECLIPSE_SUN), label(mx, T.ECLIPSE_MOON),
                 label(ex, T.ECLIPSE_EARTH)]
    else:
        ex, mx = 132, 252
        my = cy - {"total": 0, "partial": 9, "penumbral": 19}.get(kind_type, 0)
        apex = 360                                       # вершина тіні Землі — далі за Місяцем, за краєм схеми
        k = earth_r * (apex - W) / (apex - ex)
        moon = (f'<circle class="ecl-moon{" ecl-red" if kind_type == "total" else ""}" cx="{mx}" cy="{my}" '
                f'r="{moon_r}"/>')
        shadows = [poly("ecl-pen", [(ex, cy - earth_r), (W, cy - earth_r - 24), (W, cy + earth_r + 24), (ex, cy + earth_r)]),
                   poly("ecl-umb", [(ex, cy - earth_r), (W, cy - k), (W, cy + k), (ex, cy + earth_r)])]
        caster = f'<circle class="ecl-earth" cx="{ex}" cy="{cy}" r="{earth_r}"/>' + night(ex, cy, earth_r)
        if kind_type == "total":                         # цілком у тіні — видно червонуватий Місяць поверх тіні
            shadows, moon = shadows + [moon.replace('class="ecl-moon', 'class="ecl-moon ecl-in')], ""
        parts = [moon, *shadows, caster, sun, label(27, T.ECLIPSE_SUN), label(ex, T.ECLIPSE_EARTH),
                 label(mx, T.ECLIPSE_MOON)]
    aria = f'{T.ECLIPSE_FIG[kind]} {T.ECLIPSE_FIG_KIND.get((kind, kind_type), "")}'.strip()
    return (f'<svg class="ecl-fig" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}">'
            f'{"".join(g + parts)}</svg>')


def build_eclipses(year):
    e = T.ECLIPSES
    found = eclipses(year)
    solar = sum(1 for x in found if x["kind"] == "solar")
    fill = {"year": year, "solar": solar, "lunar": len(found) - solar, "total": len(found)}
    rows = "".join(
        f'<article class="cycle ecl"><div class="ecl-text"><h3>{"🌑" if x["kind"] == "solar" else "🌕"} '
        f'{esc(cap(T.ECLIPSE_TYPE.get((x["kind"], x["type"]), x["type"])))}</h3><p>'
        f'{esc(T.ECLIPSE_LINE.format(date=day_text(x["moment"].date(), year), time=f"{x["moment"]:%H:%M}", sign=sign_nom(x["sign"]), deg=int(x["deg"])))}'
        f'</p></div>{eclipse_svg(x["kind"], x["type"], n)}</article>' for n, x in enumerate(found))
    faq, faq_ld = faq_html([(q.format(**fill), a.format(**fill)) for q, a in e["faq"]])
    body = (f'<p class="lead">{esc(e["lead"].format(**fill))}</p>{rows}<p>{esc(e["near_note"])}</p>'
            f'{cta_html()}{faq}')
    slug = e["slug"].format(year=year)
    page(slug, e["title"].format(**fill), e["description"].format(**fill), e["h1"].format(**fill), body,
         ld=[faq_ld], crumb=e["nav"].format(**fill), pid=("ecl", year))


def build_index():
    i = T.INDEX
    calcs = [(c["slug"], c["nav"], T.CARD_BLURB[c["slug"]]) for c in T.CALCS.values()]
    calcs += [(a["slug"], a["nav"], T.CARD_BLURB[a["slug"]]) for a in T.ANGLES]
    y = dates_year()

    def stem(spec):
        return spec["slug"].split("-{")[0]
    cals = [(T.TODAY["slug"], T.TODAY["nav"], T.CARD_BLURB[T.TODAY["slug"]]),
            (T.SYZYGY["slug"], T.SYZYGY["nav"], T.CARD_BLURB[T.SYZYGY["slug"]])]
    cals += [(spec["slug"].format(year=y), spec["nav"].format(year=y), T.CARD_BLURB[stem(spec)])
             for spec in (T.MOONCAL, T.RETRO_MERCURY, T.RETRO_ALL, T.ECLIPSES)]

    def cards(items):
        return '<div class="cards">' + "".join(
            f'<a class="card" href="{url(s)}"><b>{esc(n)}</b><span>{esc(b)}</span></a>' for s, n, b in items) + "</div>"
    lib_html = ""
    if has_library():                                # «Бібліотека» — українською й англійською (з 20.12.2026)
        import seo_library
        L = seo_library.L
        lib = [(L.SLUG, L.GROUP_ALL, L.LEAD.split(":")[0] + ".")] + [
            (f"{L.SLUG}/#{a}", n, b) for a, n, b in ((L.ANCHOR_SIGNS, L.GROUP_SIGNS, L.GROUP_SIGNS_LEAD),
                                                     (L.ANCHOR_PLANETS, L.GROUP_PLANETS, L.GROUP_PLANETS_LEAD),
                                                     (L.ANCHOR_HOUSES, L.GROUP_HOUSES, L.GROUP_HOUSES_LEAD))]
        lib_html = f'<section><h2>{esc(L.TITLE)}</h2>{cards(lib)}</section>'
    body = (f'<p class="lead">{esc(i["lead"])}</p>{cta_html()}<section><h2>{esc(i["calcs_title"])}</h2>'
            f'{cards(calcs)}</section><section><h2>{esc(i["cals_title"])}</h2>{cards(cals)}</section>{lib_html}')
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": T.SITE_NAME, "url": absolute(home()),
               "inLanguage": getattr(T, "HTML_LANG", "uk"), "description": i["description"]}
    page(home(), i["title"], i["description"], i["h1"], body,
         ld=[site_ld, web_app_ld(home(), T.SITE_NAME, i["description"])],
         og=OG_SITE if foreign() else OG_HOME, pid=("index", None))


def legal_html(md):
    """Текст legal.py (абзаци, **жирні** рядки-заголовки, списки «- », [посилання](адреса)) → HTML сторінки."""
    def inline(text):
        out = esc(text)
        out = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="noopener">\1</a>', out)
        return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    parts = []
    for block in re.split(r"\n\s*\n", md.strip()):
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        if len(lines) == 1 and re.fullmatch(r"\*\*[^*]+\*\*", lines[0]):
            parts.append(f"<h2>{esc(lines[0][2:-2])}</h2>")
        elif lines[0].startswith("- "):
            items, cur = [], []
            for l in lines:
                if l.startswith("- ") and cur:
                    items.append(" ".join(cur)); cur = []
                cur.append(l[2:] if l.startswith("- ") else l)
            items.append(" ".join(cur))
            parts.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
        else:
            parts.append(f"<p>{inline(' '.join(lines))}</p>")
    return f'<section class="legal">{"".join(parts)}</section>'


def build_legal():
    """Політика конфіденційності й умови — ті самі тексти, що в застосунку; AdSense вимагає їх на самому сайті."""
    lm = legal_mod()
    for kind, slug, title, md in (("privacy", lm.PRIVACY_SLUG, lm.PRIVACY_TITLE, lm.privacy_md()),
                                  ("terms", lm.TERMS_SLUG, lm.TERMS_TITLE, lm.terms_md())):
        page(slug, title, lm.page_description(title), title, legal_html(md), pid=(kind, None))


def write_ads_txt():
    """/ads.txt — лише коли реклама ввімкнена (ads.client()); інакше файлу немає."""
    text = ads.ads_txt()
    if text:
        (OUT / "ads.txt").write_text(text, encoding="utf-8")


def build_404():
    n = T.NOT_FOUND
    doc = (f'<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" '
           f'content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">'
           f'<title>{esc(n["title"])} | {esc(T.SITE_NAME)}</title><link rel="icon" href="/favicon.svg">'
           f'<link rel="stylesheet" href="/assets/site.css?v={ASSET_VERSION["v"]}">{HEAD_SCRIPT}'
           f'<script src="/assets/zirnyk.js?v={ASSET_VERSION["v"]}" defer></script>'
           f'</head><body>{header_html(None)}<main>'
           f'<h1>{esc(n["title"])}</h1><p>{esc(n["text"])} <a href="/">{esc(T.CRUMB_HOME)}</a></p>'
           + "".join(f'<p lang="{code}">{esc(M.NOT_FOUND["title"])}. {esc(M.NOT_FOUND["text"])} '
                     f'<a href="{url(M.HOME_SLUG)}">{esc(M.CRUMB_HOME)}</a></p>'
                     for code, M in LANG_MODULES.items() if code != "uk")
           + '</main>'
           f'{footer_html()}</body></html>')
    (OUT / "404.html").write_text(doc, encoding="utf-8")


# ======================================================================================
# Дані для браузера, стилі, карта сайту
# ======================================================================================

def b36(n):
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    if n == 0:
        return "0"
    out = ""
    while n:
        n, r = divmod(n, 36)
        out = digits[r] + out
    return out


def write_data():
    folder = OUT / "data"
    folder.mkdir(parents=True, exist_ok=True)
    for body in BODIES:
        d = ingresses(body)
        ts = [x[0] for x in d["items"]]
        deltas = ",".join(b36(b - a) for a, b in zip(ts, ts[1:]))
        signs = "".join("0123456789ab"[x[1]] for x in d["items"])
        data = {"t0": ts[0], "d": deltas, "s": signs, "s0": d["start"]}
        (folder / f"{body.lower()}.js").write_text(
            f"window.ZD=window.ZD||{{}};ZD.{body}={json.dumps(data, separators=(',', ':'))};\n", encoding="utf-8")
    lun = lunations()
    ts = [x[0] for x in lun]
    data = {"t0": ts[0], "d": ",".join(b36(b - a) for a, b in zip(ts, ts[1:])), "k": "".join(str(x[1]) for x in lun)}
    (folder / "lunations.js").write_text(
        f"window.ZD=window.ZD||{{}};ZD.Lunations={json.dumps(data, separators=(',', ':'))};\n", encoding="utf-8")
    syz = syzygies()
    ts = [x[0] for x in syz]
    data = {"t0": ts[0], "d": ",".join(b36(b - a) for a, b in zip(ts, ts[1:])), "k": "".join(str(x[1]) for x in syz),
            "l": ",".join(b36(x[2]) for x in syz), "e": "".join(str(x[3]) for x in syz)}
    (folder / "syzygies.js").write_text(
        f"window.ZD=window.ZD||{{}};ZD.Syzygy={json.dumps(data, separators=(',', ':'))};\n", encoding="utf-8")
    write_cities(folder)


CITY_LETTERS = re.compile(r"^[А-ЩЬЮЯҐЄІЇа-щьюяґєії'’ -]+$")   # кирилиця української абетки


# Іспаномовні країни (25.12.2026, іспанська версія): міста від 100 тис., як у країнах довідника places.COUNTRY_UK —
# інакше в калькуляторах кутів не було б навіть столиць (Асунсьйон, Манагуа, Тегусігальпа, Сан-Сальвадор, Панама).
HISPANIC_CC = {"MX", "GT", "SV", "HN", "NI", "CR", "PA", "CU", "DO", "PR", "CO", "VE", "EC", "PE", "BO", "CL", "PY",
               "UY", "AR", "ES", "GQ"}

# Іспанські назви великих міст, що відрізняються від назв бази (додаткові назви для пошуку; англійською й українською
# вони нічого не заважають). Інші міста шукаються за назвою бази без урахування наголосів (zirnyk.js low()).
CITY_ES = {("MX", "Mexico City"): "Ciudad de México", ("PA", "Panama City"): "Ciudad de Panamá",
           ("GT", "Guatemala City"): "Ciudad de Guatemala", ("CU", "Havana"): "La Habana",
           ("US", "New York City"): "Nueva York", ("US", "Philadelphia"): "Filadelfia",
           ("GB", "London"): "Londres", ("FR", "Paris"): "París", ("DE", "Berlin"): "Berlín",
           ("DE", "Munich"): "Múnich", ("DE", "Cologne"): "Colonia", ("IT", "Rome"): "Roma", ("IT", "Milan"): "Milán",
           ("IT", "Naples"): "Nápoles", ("IT", "Turin"): "Turín", ("IT", "Florence"): "Florencia",
           ("BE", "Brussels"): "Bruselas", ("RU", "Moscow"): "Moscú", ("RU", "Saint Petersburg"): "San Petersburgo",
           ("UA", "Kyiv"): "Kiev", ("UA", "Lviv"): "Leópolis", ("UA", "Kharkiv"): "Járkov",
           ("PL", "Warsaw"): "Varsovia", ("PT", "Lisbon"): "Lisboa", ("CH", "Geneva"): "Ginebra",
           ("AT", "Vienna"): "Viena", ("CZ", "Prague"): "Praga", ("JP", "Tokyo"): "Tokio", ("CN", "Beijing"): "Pekín"}


# Франкомовні країни (01.01.2027, французька версія): міста від 100 тис. — інакше в калькуляторах кутів не було б
# більшості міст Магрибу й Західної та Центральної Африки. Франція, Бельгія, Швейцарія, Люксембург і Канада вже є в COUNTRY_UK.
FRANCOPHONE_CC = {"DZ", "MA", "TN", "SN", "CI", "ML", "BF", "GN", "BJ", "TG", "NE", "CM", "GA", "CG", "CD", "CF", "TD",
                  "MG", "MU", "HT", "RW", "BI", "DJ", "KM", "LB", "RE", "GP", "MQ", "GF", "NC", "PF", "YT", "MC"}

# Французькі назви великих міст, що відрізняються від назв бази (як CITY_ES; без наголосів шукає сам zirnyk.js).
CITY_FR = {("GB", "London"): "Londres", ("BE", "Brussels"): "Bruxelles", ("BE", "Antwerp"): "Anvers",
           ("BE", "Gent"): "Gand", ("CH", "Geneva"): "Genève", ("CH", "Basel"): "Bâle", ("CH", "Bern"): "Berne",
           ("DE", "Hamburg"): "Hambourg",
           ("DE", "Frankfurt am Main"): "Francfort", ("IT", "Turin"): "Turin", ("IT", "Genoa"): "Gênes",
           ("IT", "Venice"): "Venise", ("ES", "Barcelona"): "Barcelone", ("ES", "Sevilla"): "Séville",
           ("PT", "Lisbon"): "Lisbonne", ("AT", "Vienna"): "Vienne", ("PL", "Warsaw"): "Varsovie",
           ("RU", "Moscow"): "Moscou", ("RU", "Saint Petersburg"): "Saint-Pétersbourg", ("UA", "Kyiv"): "Kiev",
           ("DZ", "Algiers"): "Alger", ("EG", "Cairo"): "Le Caire", ("LB", "Beirut"): "Beyrouth",
           ("MX", "Mexico City"): "Mexico", ("CN", "Beijing"): "Pékin", ("CU", "Havana"): "La Havane",
           ("SY", "Damascus"): "Damas", ("GR", "Athens"): "Athènes", ("RO", "Bucharest"): "Bucarest",
           ("DK", "Copenhagen"): "Copenhague", ("MA", "Tangier"): "Tanger", ("MA", "Fes"): "Fès",
           ("MA", "Marrakesh"): "Marrakech"}


def cities_rows():
    """Міста для калькуляторів кутів: ті самі, що в застосунку (natal_core._cities, geonamescache), але менше —
    усі міста України, у країнах довідника places.COUNTRY_UK та іспаномовних і франкомовних (HISPANIC_CC, FRANCOPHONE_CC) — від 100 тис. жителів,
    інші — від 1 млн.
    Рядок: назви (англійська + кирилицею українськими літерами) | код країни | широта | довгота | № пояса."""
    import natal_core as nc
    import places
    picked = [c for c in nc._cities() if c["tz"] and (
        c["cc"] == "UA" or (c["pop"] >= 100_000 if c["cc"] in places.COUNTRY_UK or c["cc"] in HISPANIC_CC
                            or c["cc"] in FRANCOPHONE_CC else c["pop"] >= 1_000_000))]
    picked.sort(key=lambda c: -c["pop"])
    zones, rows, names = [], [], {}
    for c in picked:
        tz = "Europe/Kiev" if c["tz"] == "Europe/Kyiv" else c["tz"]     # стара назва — у всіх браузерах
        if tz not in zones:
            zones.append(tz)
        alts = [a for a in c["alt"] if CITY_LETTERS.match(a)]
        if (c["cc"], c["name"]) in CITY_ES:
            alts.append(CITY_ES[(c["cc"], c["name"])])
        if (c["cc"], c["name"]) in CITY_FR:
            alts.append(CITY_FR[(c["cc"], c["name"])])
        title = "|".join(dict.fromkeys([c["name"]] + alts)).replace(";", " ")
        rows.append(f'{title};{c["cc"]};{c["lat"]:.3f};{c["lng"]:.3f};{zones.index(tz)}')
        names[c["cc"]] = c["country"]
    return zones, rows, names


def write_cities(folder):
    zones, rows, names = cities_rows()
    data = {"z": zones, "c": "\n".join(rows), "n": names}
    (folder / "cities.js").write_text(
        f"window.ZD=window.ZD||{{}};ZD.Cities={json.dumps(data, ensure_ascii=False, separators=(',', ':'))};\n",
        encoding="utf-8")


def copy_assets():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    src = ROOT / "seo_assets"
    (OUT / "assets" / "site.css").write_text(theme_css() + (src / "site.css").read_text(encoding="utf-8"),
                                             encoding="utf-8")
    shutil.copy2(src / "zirnyk.js", OUT / "assets" / "zirnyk.js")
    import hashlib
    digest = hashlib.sha1((OUT / "assets" / "site.css").read_bytes() + (OUT / "assets" / "zirnyk.js").read_bytes())
    ASSET_VERSION["v"] = digest.hexdigest()[:8]
    sky_dir = OUT / "assets" / "sky"           # небо — ті самі малюнки, що в застосунку (tools/sky_art.py)
    sky_dir.mkdir(exist_ok=True)
    for name in ("light", "dark"):
        for f in (f"sky-{name}.webp", f"stars-{name}.png"):
            shutil.copy2(ROOT / "static" / "sky" / f, sky_dir / f)
    fonts = OUT / "fonts"
    fonts.mkdir(exist_ok=True)
    for f in (ROOT / "static" / "fonts").iterdir():
        if f.name.startswith("IBMPlex-") or f.suffix == ".txt":
            shutil.copy2(f, fonts / f.name)
    (OUT / "favicon.svg").write_text(favicon_svg(), encoding="utf-8")


def write_sitemap():
    today = dt.date.today().isoformat()
    urls = "".join(f"<url><loc>{esc(absolute(s))}</loc><lastmod>{today}</lastmod></url>" for s, _ in PAGES)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/'
                                     f'schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    # Застосунок пошуковику нічого не покаже (сторінку малює скрипт), а адреси з ?c= … множилися б — не індексуємо.
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: {APP_PATH}\n\nSitemap: {SITE_URL}/sitemap.xml\n",
                                    encoding="utf-8")


def check():
    """Перед публікацією: адреси сайту й застосунку мають бути справжніми (як legal.check для сервера)."""
    problems = []
    if SITE_URL == PLACEHOLDER_SITE:
        problems.append("ZIRNYK_SITE_URL не задано — у canonical і sitemap.xml стоїть заглушка " + PLACEHOLDER_SITE)
    if "localhost" in APP_URL:
        problems.append("ZIRNYK_APP_URL веде на цей комп'ютер: " + APP_URL)
    return problems


def clean(folder):
    """Прибирає старі файли сайту. Папку, яку тримає OneDrive під час синхронізації, лишаємо порожньою."""
    if not folder.exists():
        return
    for f in sorted(folder.rglob("*"), key=lambda x: len(x.parts), reverse=True):
        try:
            f.unlink() if f.is_file() else f.rmdir()
        except OSError:
            pass


def build(out=None):
    global OUT
    if out is not None:
        OUT = Path(out)
    PAGES.clear()
    clean(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    copy_assets()
    make_og()
    write_data()
    build_index()
    for body in T.CALCS:
        build_calc(body)
    for a in T.ANGLES:
        build_angle(a)
    build_today()
    build_syzygy()
    import seo_library
    seo_library.build_all(sys.modules[__name__])
    for y in years():
        build_moon_calendar(y)
        build_retro(y, mercury_only=True)
        build_retro(y, mercury_only=False)
        build_eclipses(y)
    build_legal()
    build_404()
    for lang in LANG_MODULES:
        if lang != "uk":
            build_lang(lang)
    write_sitemap()
    write_ads_txt()
    return OUT


def build_english():
    build_lang("en")


def build_lang(lang):
    """Сторінки іншої мови під /en/, /es/… (англійські — з 19.12.2026: головна, калькулятори, календарі, правові,
    «Бібліотека»; іспанські — з етапу 1, 25.12.2026). «Бібліотека» — лише перекладені сторінки (seo_library)."""
    import seo_library
    use_lang(lang)
    library = lang in seo_library.LANG_MODULES
    seo_library.use_lang(lang if library else "uk")
    try:
        build_index()
        for body in T.CALCS:
            build_calc(body)
        for a in T.ANGLES:
            build_angle(a)
        build_today()
        build_syzygy()
        for y in years():
            build_moon_calendar(y)
            build_retro(y, mercury_only=True)
            build_retro(y, mercury_only=False)
            build_eclipses(y)
        if library:
            seo_library.build_all(sys.modules[__name__])
        build_legal()
    finally:
        use_lang("uk")
        seo_library.use_lang("uk")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    folder = build()
    print(f"Готово: {len(PAGES)} сторінок у {folder}")
    for p in check():
        print("Увага:", p)
    if "--check" in sys.argv and check():
        sys.exit(1)
