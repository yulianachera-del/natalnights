"""Меню сайту (09.12.2026): пошук, словник, налаштування, «Про сайт», тема — в одній панелі праворуч.
Календар ретроградності — на панелі «Небо сьогодні», думка дня — у плаваючій зірці (правка користувачки того ж дня).

Як улаштовано:
- Кнопка меню (три риски, без слова) — у шапці праворуч (`button_html`). Це звичайна кнопка в браузері: клік лише додає клас
  `nc-menu-open` на <html>, сервер не чекає, сторінка не перемальовується.
- Сама панель — контейнер Streamlit `nc_menu` (у ньому справжні кнопки «Пошук», «Словник», «Налаштування»,
  «Про сайт»), закріплений праворуч під шапкою (`CSS`). Закрита панель — за правим краєм і невидима.
- Закривається: тією самою кнопкою, хрестиком у панелі, кліком по затемненню поруч, клавішею Escape, а також
  після вибору пункту (кнопки чи посилання) — щоб відкрита сторінка не лишалася під панеллю.
- Три бічні речі ніколи не відкриваються однією кнопкою: ліворуч — панель карти (колонка `nc_rail`, маршрут,
  «Ваші карти», «Побудувати нову карту») і стрілка » «Небо сьогодні»; праворуч — «☰ Меню». На вузькому екрані,
  де «Небо сьогодні» лягає поверх сторінки, відкриття меню закриває його, а відкриття неба — закриває меню.
"""
import datetime as dt
import html
import os
from pathlib import Path

import brand
import i18n
import texts_seo as T
import texts_seo_en as T_EN
import texts_seo_es as T_ES
import texts_seo_fr as T_FR
from site_theme import var

TITLE = "Меню"
BUTTON_HINT = "Меню сайту: пошук, словник, налаштування, довідка"
CLOSE_HINT = "Закрити меню"
SECTION_PAGES = "Розділи"
SECTION_LOOK = "Тема сайту"
SEARCH_LABEL = "Пошук по тлумаченню"
SEARCH_OFF_HINT = "Пошук по тлумаченню з'явиться, щойно ви побудуєте карту."
GLOSSARY_LABEL = "Словник термінів"
SETTINGS_LABEL = "Налаштування"
ABOUT_LABEL = "Про сайт і довідка"
ABOUT_TITLE = f"Про сайт «{brand.BRAND_NAME}»"
THEME_NOTE = "Сторінка на мить перезавантажиться, відкрита карта й крок лишаться."

# Текст вікна «Про сайт і довідка» (markdown). Місця на екрані названо так, як вони виглядають.
SOURCE_URL = "https://github.com/yulianachera-del/natalnights"     # вимога AGPL: посилання на код сайту

ABOUT_MD = f"""**{brand.BRAND_NAME}** — {brand.BRAND_TAGLINE}. За датою, часом і місцем народження сайт будує карту
неба й пояснює її простими словами: на що можна спертися, що дається легко і де зона росту.

#### Що є на сайті

- **Тлумачення карти** — портрет, основа карти, Сонце, Місяць і асцендент, стихії, планети, доми, аспекти.
- **Прогнози** — ваш місяць, рік по місяцях, транзити, календар ретроградності, соляр і прогресії.
- **Сумісність** — ваша карта поруч із картою іншої людини.
- **Коло й таблиці** — положення планет, куспіди домів і аспекти.
- **PDF** — увесь звіт одним файлом.

#### Де що на сторінці

| Де | Що там |
|---|---|
| Ліва панель | «Побудувати нову карту», «Ваші карти», «Обране» й кроки тлумачення. На телефоні — над текстом кроку |
| » угорі ліворуч | «Небо сьогодні»: Місяць і планети на сьогодні, ваш день, календар Місяця й календар ретроградності |
| Назва сайту | Головна сторінка. Відкрита карта не губиться — до неї можна повернутися |
| «Калькулятори й календарі», «Бібліотека» | Окремі сторінки сайту. Відкриваються на місці кроку |
| ☀️ / 🌙 | Тема сайту: світла або темна |
| ☰ | Меню: пошук по тлумаченню, словник, налаштування, ця довідка, конфіденційність, умови |
| ✦ | Думка дня |

#### Як читати

1. Ідіть кроками маршруту, від загального до подробиць. Не обов'язково читати все за раз.
2. «Коротко / Повністю» над кроком лишає головне або показує весь текст.
3. Список «У цьому кроці» вгорі довгого кроку веде одразу до потрібного пункту.
4. Слова, підкреслені пунктиром, мають пояснення — наведіть курсор або торкніться.
5. «Чому так?» під пунктом показує, з яких положень карти він складений.

#### Ваші дані

Карти, розрахунки, обране й налаштування зберігаються лише на цьому пристрої. Дані народження надсилаються на
сервер тільки для розрахунку й там не зберігаються. Видалити збережене можна в «Налаштуваннях». Докладніше —
у меню, пункт «Конфіденційність».

#### Як рахуємо

Положення планет, доми й аспекти рахує бібліотека Kerykeion (Swiss Ephemeris). Тлумачення — авторські тексти,
складені за явними правилами з даних вашої карти.

#### Відкритий код

Код сайту відкритий за ліцензією GNU AGPL-3.0: [{SOURCE_URL}]({SOURCE_URL}).
"""


def button_html(open_=False):
    """Кнопка меню для шапки — лише три риски (без слова, правка користувачки 09.12.2026); назва — для читачів екрана.
    Риски — CSS, щоб значок однаково виглядав у всіх шрифтах."""
    return (f'<button type="button" class="nc-menu-btn" data-nc-menu aria-controls="nc-menu" '
            f'aria-expanded="{"true" if open_ else "false"}" aria-label="{TITLE}" title="{html.escape(BUTTON_HINT)}">'
            f'<span class="nc-menu-ico" aria-hidden="true"><i></i><i></i><i></i></span></button>' + SCRIPT)


def head_html():
    """Верх панелі — лише назва. Хрестик у панелі прибрано (15.12.2026, правка користувачки: «два хрестики»):
    закриває сама кнопка меню в шапці — відкрита, вона й так стає хрестиком."""
    return f'<div class="nc-menu-head" id="nc-menu"><span class="nc-menu-title">{TITLE}</span></div>'


def label_html(text):
    return f'<p class="nc-menu-label">{html.escape(text)}</p>'


# ---------- Калькулятори й календарі (сторінки сайту, seo_site.py) — усередині застосунку (15.12.2026) ----------
# Сайт і застосунок живуть під однією адресою: сторінки — на головній, застосунок — у розділі /karta/ (server.py).
# server.py ставить NATAL_SITE_HOME; без нього (застосунок запущено окремо) списку немає.
# У шапці застосунку — список «Калькулятори й календарі» (calc_menu_html). Клік не йде на окрему сторінку:
# скрипт натискає приховану кнопку calc_<slug>, застосунок відкриває крок view = "calc", а сама сторінка сайту
# показується у вікні (frame_html) на місці кроку — шапка, небо, ліва панель і «Небо сьогодні» лишаються.
# Окремі сторінки потрібні пошуковикам (вони не бачать того, що малює Streamlit), тож у вікні — та сама сторінка,
# лише без власної шапки й підвалу (seo_assets/zirnyk.js, клас nc-embed).
SITE_DIR = Path(__file__).resolve().parent / "site"
SECTION_SITE = T.MENU_TITLE
MOON_PAGE = "misyachnyy-kalendar-{year}"
MOON_PAGE_EN = "en/moon-calendar-{year}"
MOON_PAGE_LANG = {"en": MOON_PAGE_EN, "es": "es/calendario-lunar-{year}",
                  "fr": "fr/calendrier-lunaire-{year}"}
MOON_PAGE_LABEL = "Місячний календар на {year} рік по днях"
CALC_VIEW = "calc"
CALC_PARAM = "p"              # сторінка калькулятора в адресі застосунку (F5)
HOME_SLUG = ""                # «Усі калькулятори й календарі» — головна сторінка сайту


def site_home():
    return os.environ.get("NATAL_SITE_HOME") or None


LANG_TEXTS = {"en": T_EN, "es": T_ES, "fr": T_FR}     # мови сайту, крім української (іспанська — з 26.12.2026)


def app_lang():
    """Мова застосунку, якою є сайт: en, es або uk."""
    lang = i18n.lang()
    return lang if lang in LANG_TEXTS else "uk"


def slug_lang(slug):
    """Мова сторінки сайту за її адресою: en/…, es/… або українська."""
    for lang, t in LANG_TEXTS.items():
        home = t.HOME_SLUG.strip("/")
        if slug == home or slug.startswith(home + "/"):
            return lang
    return "uk"


def texts():
    """Тексти сайту мовою застосунку (англійська — етап 3, 21.12.2026; іспанська — 26.12.2026): назви, групи й
    сторінки списків."""
    return LANG_TEXTS.get(app_lang(), T)


def site_url(slug, day=None):
    """Адреса сторінки сайту або None, якщо сайту поруч немає чи сторінку не зібрано (рік без календаря тощо).
    Англійською головна сайту — /en/ (ключ сторінки той самий, HOME_SLUG)."""
    home = site_home()
    if not home:
        return None
    if slug == HOME_SLUG and app_lang() != "uk":
        slug = texts().HOME_SLUG
    slug = slug.format(year=(day or dt.date.today()).year)
    if not (SITE_DIR / slug / "index.html" if slug else SITE_DIR / "index.html").is_file():
        return None
    return home.rstrip("/") + "/" + (slug + "/" if slug else "")


def calc_key(slug):
    """Ключ прихованої кнопки сторінки (лише латиниця, цифри, «-» і «_» — годиться й для класу CSS)."""
    return "calc_" + (slug or "home").replace("/", "_")      # бібліотека: biblioteka/znaky/oven


def calc_groups(day=None):
    """Групи списку лише з тих сторінок, що справді зібрані; порожній список — сайту поруч немає."""
    t = texts()
    year = t.calendar_year(day or dt.date.today())
    out = []
    for title, items in t.menu_groups(year):
        items = [(slug, label) for slug, label in items if site_url(slug, day)]
        if items:
            out.append((title, items))
    return out


import threading
_LIB_LOCK = threading.RLock()     # seo_library.use_lang міняє спільні змінні модуля — по черзі


def _library(fn):
    """Виклик seo_library мовою застосунку: англійською — у use_lang("en"), потім назад українська."""
    import seo_library
    with _LIB_LOCK:
        seo_library.use_lang(app_lang())
        try:
            return fn(seo_library)
        finally:
            seo_library.use_lang("uk")


def lib_groups(day=None):
    """Групи списку «Бібліотека» (16.12.2026) — лише зібрані сторінки."""
    out = []
    for title, items in _library(lambda m: m.menu_groups()):
        items = [(slug, label) for slug, label in items if site_url(slug, day)]
        if items:
            out.append((title, items))
    return out


def calc_slugs(day=None):
    """Усі сторінки, які можна відкрити в застосунку: головна сайту, пункти обох списків, головна бібліотеки й
    календар Місяця з панелі неба."""
    if not site_url(HOME_SLUG, day):
        return []
    slugs = [HOME_SLUG] + [slug for _, items in calc_groups(day) for slug, _ in items]
    L = _library(lambda m: m.L)
    if site_url(L.SLUG, day):
        slugs += [L.SLUG] + [slug for _, items in lib_groups(day) for slug, _ in items]
    return list(dict.fromkeys(slugs))


# Значок календаря — CSS-маска (st.html вирізає вбудований SVG), колір — акцент теми
CALC_ICON = '<span class="nc-calc-ico" aria-hidden="true"></span>'
CALC_ICON_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><rect x='3.5' y='5' width='17' height='15' "
                 "rx='2.5' fill='none' stroke='black' stroke-width='1.8'/><path d='M3.5 9.5h17M8 3v4M16 3v4' "
                 "stroke='black' stroke-width='1.8' stroke-linecap='round'/><circle cx='12' cy='14.5' r='2.2'/></svg>"
                 ).replace("<", "%3C").replace(">", "%3E")      # без «<» у CSS (st.html)


def calc_menu_html(current=None, day=None):
    """Список «Калькулятори й календарі» для шапки застосунку; порожній рядок, якщо сайту поруч немає."""
    groups = calc_groups(day)
    t = texts()
    if not groups:
        return ""

    def link(slug, label):
        on = ' aria-current="page"' if slug == current else ""
        return (f'<a class="nc-calc-link" href="{html.escape(site_url(slug, day))}" data-nc-calc="{calc_key(slug)}"'
                f'{on}>{html.escape(label)}</a>')
    def tile(slug, label):     # плитки, як у «Бібліотеці» (18.12.2026, правка користувачки)
        on = ' aria-current="page"' if slug == current else ""
        inner, kind = t.menu_tile_html(slug, label, html.escape)
        return (f'<a class="nc-calc-link nc-lib-tile t-{kind}" href="{html.escape(site_url(slug, day))}" '
                f'data-nc-calc="{calc_key(slug)}"{on}>{inner}</a>')
    body = "".join(f'<p class="nc-calc-group">{html.escape(title)}</p><div class="nc-lib-grid nc-calc-grid">'
                   + "".join(tile(s, l) for s, l in items) + "</div>" for title, items in groups)
    body += link(HOME_SLUG, t.MENU_ALL).replace('class="nc-calc-link"', 'class="nc-calc-link nc-calc-all"', 1)
    return (f'<details class="nc-calc-menu"><summary class="nc-calc-btn" title="{html.escape(t.MENU_TITLE)}">'
            f'{CALC_ICON}<span class="nc-calc-word">{html.escape(t.MENU_TITLE)}</span>'
            f'<span class="nc-calc-short">{html.escape(t.MENU_SHORT)}</span><span class="nc-calc-chev" aria-hidden="true">'
            f'</span></summary><nav class="nc-calc-panel nc-lib-panel nc-calc-tiles" aria-label="{html.escape(t.MENU_TITLE)}">'
            f'{body}</nav></details>')


LIB_ICON = '<span class="nc-calc-ico nc-lib-ico" aria-hidden="true"></span>'
LIB_ICON_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 "
                "6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5z' fill='none' stroke='black' stroke-width='1.8' "
                "stroke-linejoin='round'/><path d='M12 6.5v13' stroke='black' stroke-width='1.8'/></svg>"
                ).replace("<", "%3C").replace(">", "%3E")


# мови перемикача — ті, якими застосунок уже відкривається (i18n.APP_LANGS; іспанська — з етапу 3, 25.12.2026)
LANGS = [x for x in i18n.NAMES if x[0] in i18n.APP_LANGS]
LANG_TITLE = {"uk": "Мова", "en": "Language", "es": "Idioma", "fr": "Langue"}


def lang_menu_html(current):
    """Перемикач мови в шапці застосунку (23.12.2026, прохання користувачки) — такий самий, як на сайті: між темою
    й меню, випадним списком «UA / EN». Клік (CALC_SCRIPT) перезавантажує ту саму сторінку з ?lang=…: карта, крок
    і тема лишаються в адресі; крок, якого англійською ще немає, відкривається з першого перекладеного."""
    title = LANG_TITLE.get(current, LANG_TITLE["uk"])
    now = dict((c, short) for c, short, _ in LANGS)[current]
    items = "".join(
        f'<a class="nc-calc-link nc-lang-link" href="?lang={code}" lang="{code}" hreflang="{code}" '
        f'data-nc-lang="{code}"{" aria-current=" + chr(34) + "true" + chr(34) if code == current else ""}>'
        f'<b class="nc-lang-code">{short}</b> {html.escape(name)}</a>' for code, short, name in LANGS)
    return (f'<details class="nc-calc-menu nc-lang-menu"><summary class="nc-calc-btn nc-lang-btn" '
            f'title="{html.escape(title)}" aria-label="{html.escape(title)}: {now}">'
            f'<span class="nc-lang-now">{now}</span><span class="nc-calc-chev" aria-hidden="true"></span></summary>'
            f'<nav class="nc-calc-panel nc-lang-panel" aria-label="{html.escape(title)}">{items}</nav></details>')


# окремо від CALC_SCRIPT: той підключається лише тоді, коли поруч зібрано сайт (калькулятори), а мова потрібна завжди
LANG_SCRIPT = """<script>
(function () {
  if (window.__ncLang) return; window.__ncLang = true;
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target : null;
    if (!t) return;
    var lg = t.closest('[data-nc-lang]');
    document.querySelectorAll('details.nc-lang-menu[open]').forEach(function (d) {
      if (lg || !d.contains(t)) d.open = false;
    });
    if (!lg) return;
    // та сама сторінка з ?lang=… — карта (?c=), крок (?v=) і тема лишаються в адресі
    e.preventDefault();
    if (lg.hasAttribute('aria-current')) return;
    var u = new URL(window.location.href);
    u.searchParams.set('lang', lg.getAttribute('data-nc-lang'));
    window.location.assign(u.toString());
  }, true);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('details.nc-lang-menu[open]').forEach(function (d) { d.open = false; });
  });
})();
</script>"""


def lib_menu_html(current=None, day=None):
    """Список «Бібліотека» для шапки застосунку (16.12.2026) — той самий, що в шапці сайту; клік відкриває сторінку
    на місці кроку, як і калькулятори. Порожній рядок, якщо бібліотеки поруч немає."""
    groups = lib_groups(day)
    L, P_GROUP = _library(lambda m: (m.L, m.LP.GROUP))
    if not groups or not site_url(L.SLUG, day):
        return ""

    def link(slug, label):
        on = ' aria-current="page"' if slug == current else ""
        return (f'<a class="nc-calc-link" href="{html.escape(site_url(slug, day))}" data-nc-calc="{calc_key(slug)}"'
                f'{on}>{html.escape(label)}</a>')
    def tile(slug, label):
        on = ' aria-current="page"' if slug == current else ""
        inner, kind = _library(lambda m: m.tile_html(slug, label, html.escape))
        return (f'<a class="nc-calc-link nc-lib-tile t-{kind}" href="{html.escape(site_url(slug, day))}" '
                f'data-nc-calc="{calc_key(slug)}"{on}>{inner}</a>')
    body = "".join(f'<p class="nc-calc-group">{html.escape(title)}</p>'
                   f'<div class="nc-lib-grid{" nc-lib-grid-retro" if title == L.GROUP_RETRO else " nc-lib-grid-3" if title == P_GROUP else " nc-lib-grid-asp" if title == L.GROUP_ASPECTS else " nc-lib-grid-1" if len(items) == 1 else ""}">'
                   + "".join(tile(s, l) for s, l in items) + "</div>" for title, items in groups)
    body += link(L.SLUG, L.MENU_ALL).replace('class="nc-calc-link"', 'class="nc-calc-link nc-calc-all"', 1)
    return (f'<details class="nc-calc-menu nc-lib-menu"><summary class="nc-calc-btn" title="{html.escape(L.MENU_TITLE)}">'
            f'{LIB_ICON}<span class="nc-calc-word">{html.escape(L.MENU_TITLE)}</span>'
            f'<span class="nc-calc-short">{html.escape(L.MENU_TITLE)}</span><span class="nc-calc-chev" aria-hidden="true">'
            f'</span></summary><nav class="nc-calc-panel nc-lib-panel" aria-label="{html.escape(L.MENU_TITLE)}">{body}</nav>'
            f'</details>')


def moon_page_html(day=None):
    """Абзац із посиланням для картки «Календар Місяця» на панелі неба або порожній рядок. Сторінка відкривається
    всередині застосунку (той самий скрипт, що й у списку)."""
    year = T.calendar_year(day or dt.date.today())
    slug = MOON_PAGE_LANG.get(app_lang(), MOON_PAGE).format(year=year)
    url = site_url(slug, day)
    if not url:
        return ""
    label = MOON_PAGE_LABEL.format(year=year)
    return (f'<p><a class="nc-site-link" href="{html.escape(url)}" data-nc-calc="{calc_key(slug)}">'
            f'{html.escape(label)} →</a></p>')


FRAME_START_HEIGHT = 700          # px, доки скрипт не дізнався висоту сторінки


def localize(slug):
    """Сторінка сайту мовою застосунку (25.12.2026, баг із картинки користувачки: у застосунку UA відкривалась
    англійська «Symbolism in Astrology»). Після перемикання мови в адресі лишається ?p= сторінки іншої мови — тоді
    беремо її пару з <link rel="alternate" hreflang=…> зібраної сторінки; пари немає — головна сайту."""
    import re
    from urllib.parse import urlparse
    want = app_lang()
    slug = slug or HOME_SLUG
    if not slug or slug_lang(slug) == want:
        return slug
    f = SITE_DIR / slug / "index.html"
    m = f.is_file() and re.search(rf'hreflang="{want}" href="([^"]+)"', f.read_text(encoding="utf-8"))
    path = urlparse(m.group(1)).path.strip("/") if m else HOME_SLUG
    return HOME_SLUG if path == "" or path in {t.HOME_SLUG.strip("/") for t in LANG_TEXTS.values()} else path


def calc_frame_url(slug, day=None):
    """Адреса сторінки для вікна на місці кроку: обрана, а якщо її вже немає (новий рік) — головна сайту."""
    return site_url(localize(slug), day) or site_url(HOME_SLUG, day)


# Клік на пункт списку (і на посилання з data-nc-calc деінде, напр. на панелі неба) — натискає приховану кнопку
# сторінки; список закривається кліком поза ним, Escape і вибором пункту. Висота вікна з калькулятором — за його
# вмістом (сторінка того самого сайту, тож її розмір видно). Без HTML-тегів у тексті скрипту (test_14).
CALC_SCRIPT = """<script>
(function () {
  if (window.__ncCalc) return; window.__ncCalc = true;
  function closeAll(except) {
    document.querySelectorAll('details.nc-calc-menu[open]').forEach(function (d) { if (d !== except) d.open = false; });
  }
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target : null;
    if (!t) return;
    var a = t.closest('[data-nc-calc]');
    if (a) {
      var b = document.querySelector('.st-key-' + a.getAttribute('data-nc-calc') + ' button');
      if (b) {
        e.preventDefault(); closeAll(null); b.click(); toTop();
        if (window.ncMenuClose) window.ncMenuClose();
        if (window.innerWidth >= 768) return;
        var side = document.querySelector('[data-testid="stSidebar"][data-collapsed="false"] [data-testid="stSidebarCollapseButton"] button');
        if (side) side.click();
      }
      return;
    }
    closeAll(t.closest('details.nc-calc-menu'));
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(null); });
  // нова сторінка у вікні (вибір у списку, «Попередній / Наступний», посилання всередині) — показуємо її згори
  // (17.12.2026, прохання користувачки); посилання з #якорем гортає до свого місця сам браузер
  function toTop() {
    var m = document.querySelector('[data-testid="stMain"]');
    if (m) m.scrollTop = 0;
    window.scrollTo(0, 0);
  }
  window.ncCalcTop = toTop;
  // посилання з #якорем: вікно росте за вмістом і саме не гортається, тож гортаємо сторінку застосунку до пункту
  // (після того, як fit підігнав висоту; удруге — якщо висота змінилася пізніше)
  function toAnchor(f) {
    try {
      var id = decodeURIComponent(f.contentWindow.location.hash.slice(1));
      var el = id && f.contentDocument.getElementById(id);
      if (!el) return false;
      var go = function () {
        fit();
        var m = document.querySelector('[data-testid="stMain"]');
        var y = el.getBoundingClientRect().top + f.getBoundingClientRect().top - 90;
        if (m) m.scrollTop += y; else window.scrollBy(0, y);
      };
      go(); setTimeout(go, 450);
      return true;
    } catch (err) { return false; }
  }
  document.addEventListener('load', function (e) {
    var f = e.target;
    if (!f || f.tagName !== 'IFRAME' || !f.closest('.st-key-nc_calc_frame')) return;
    try {
      f.contentWindow.addEventListener('hashchange', function () { toAnchor(f); });
    } catch (err) {}
    if (!toAnchor(f)) toTop();
  }, true);
  function fit() {
    document.querySelectorAll('.st-key-nc_calc_frame iframe').forEach(function (f) {
      try {
        var d = f.contentDocument;
        if (!d || !d.documentElement || !d.body) return;
        // за вмістом body: висота html не менша за саме вікно, тож після переходу з довгої сторінки на коротшу
        // (бібліотека, 16.12.2026) вікно лишалося б високим і з порожнечею внизу
        var h = Math.ceil(d.body.getBoundingClientRect().bottom + ((d.defaultView && d.defaultView.scrollY) || 0));
        if (h > 0 && Math.abs(f.offsetHeight - h) > 2) {
          f.style.setProperty('height', h + 'px', 'important');
          // обгортки Streamlit тримають висоту з st.iframe(height=…) — відпускаємо до вмісту
          for (var el = f.parentElement; el && !el.classList.contains('st-key-nc_calc_frame'); el = el.parentElement) {
            el.style.setProperty('height', 'auto', 'important');
            el.style.setProperty('max-height', 'none', 'important');
          }
        }
      } catch (err) {}
    });
  }
  // ширина правої частини шапки (список, тема, меню): прокрутили сторінку — зірка «Думка дня» стає ліворуч від неї
  function slot() {
    var el = document.querySelector('.st-key-nc_menu_slot');
    if (!el) return;
    var w = Math.round(window.innerWidth - el.getBoundingClientRect().left);
    if (w > 0) document.documentElement.style.setProperty('--nc-slot-w', w + 'px');
  }
  setInterval(function () { fit(); slot(); }, 400);
  window.addEventListener('resize', slot);
  document.addEventListener('load', fit, true);
})();
</script>"""

# Клік ловимо на всій сторінці: кнопки Streamlit домальовує вже після запуску скрипту. У тексті скрипту не
# повинно бути HTML-тегів — інакше Streamlit його мовчки не запустить (test_14).
SCRIPT = """<script>
(function () {
  if (window.__ncMenu) return; window.__ncMenu = true;
  var root = document.documentElement;
  function isOpen() { return root.classList.contains('nc-menu-open'); }
  function scrim() {
    // затемнення — у тому самому шарі, що й панель (stAppViewContainer має свій z-index): з body воно лягло б
    // поверх панелі й перехоплювало б кліки по її кнопках
    var home = document.querySelector('[data-testid="stAppViewContainer"]') || document.body;
    var s = document.getElementById('nc-menu-scrim');
    if (!s) { s = document.createElement('div'); s.id = 'nc-menu-scrim'; }
    if (s.parentElement !== home) home.appendChild(s);
    return s;
  }
  function sync() {
    var open = isOpen();
    document.querySelectorAll('[data-nc-menu]').forEach(function (b) {
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    var panel = document.querySelector('.st-key-nc_menu');
    if (panel) { panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Меню сайту');
      panel.setAttribute('aria-hidden', open ? 'false' : 'true'); }
  }
  function setOpen(open) {
    scrim();
    root.classList.toggle('nc-menu-open', open);
    sync();
    if (open && window.innerWidth <= 767.98) {
      // «Небо сьогодні» на вузькому екрані лежить поверх сторінки — закриваємо, щоб не було двох панелей
      var close = document.querySelector('[data-testid="stSidebar"][data-collapsed="false"] [data-testid="stSidebarCollapseButton"] button');
      if (close) close.click();
    }
    if (open) {
      setTimeout(function () {
        var first = document.querySelector('.st-key-nc_menu_pages button');
        if (first) first.focus({preventScroll: true});
      }, 60);
    }
  }
  window.ncMenuClose = function () { if (isOpen()) setOpen(false); };
  // «Думка дня» (11.12.2026, правка користувачки): клік будь-де поза зіркою й хмаринкою закриває хмаринку
  function closeThought(except) {
    document.querySelectorAll('details.nc-thought[open]').forEach(function (d) {
      if (d !== except) d.removeAttribute('open');
    });
  }
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    closeThought(t.closest('details.nc-thought'));
    if (t.closest('[data-nc-menu]')) { e.preventDefault(); setOpen(!isOpen()); return; }
    if (t.closest('[data-nc-menu-close]') || t.id === 'nc-menu-scrim') { setOpen(false); return; }
    if (t.closest('[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"]')) {
      setOpen(false); return;
    }
    // обрали пункт меню (кнопку чи посилання) — панель закривається, відкрита сторінка видна одразу
    if (isOpen() && t.closest('.st-key-nc_menu') && t.closest('button:not([data-nc-theme]), a.nc-link')) {
      setTimeout(function () { setOpen(false); }, 0);
    }
  }, true);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeThought(null);
    if (e.key === 'Escape' && isOpen() && !document.querySelector('[role="dialog"][aria-modal="true"]')) {
      setOpen(false);
      var b = document.querySelector('[data-nc-menu]');
      if (b) b.focus({preventScroll: true});
    }
  });
  // сторінку прокрутили — зірка «Думка дня» переїжджає в шапку (cards.THOUGHT_CSS, клас nc-scrolled). Прокручується
  // не вікно, а stMain, тому слухаємо прокрутку будь-якого елемента (scroll не спливає, ловимо на захопленні)
  // «Назад / Далі» (09.12.2026): поки людина читає вниз, плаваючі кнопки ховаються, щоб не закривати текст;
  // з'являються, коли гортають угору, стоять угорі сторінки або дійшли до кінця (клас nc-reading, cards.ROUTE_CSS)
  var lastY = 0;
  function docked() {
    var m = document.querySelector('[data-testid="stMain"]');
    var y = Math.max(m ? m.scrollTop : 0, window.scrollY || 0);
    root.classList.toggle('nc-scrolled', y > 70);
    var end = m ? m.scrollTop + m.clientHeight >= m.scrollHeight - 160 : false;
    if (y < 120 || end || y < lastY - 6) root.classList.remove('nc-reading');
    else if (y > lastY + 6) root.classList.add('nc-reading');
    if (Math.abs(y - lastY) > 6) lastY = y;
  }
  document.addEventListener('scroll', docked, {capture: true, passive: true});
  setInterval(docked, 1000);  // нова сторінка після кліку починається згори
  setInterval(sync, 700);     // після перемальовування Streamlit атрибути панелі мають лишатися правильними
})();
</script>"""

MONO = brand.MONO
WIDTH = "min(380px, 92vw)"
CSS = f"""<style>
/* ☀️ / 🌙 у шапці ліворуч від меню (11.12.2026): лише значки, назва — у підказці й для читачів екрана */
.st-key-nc_menu_slot {{ gap: .5rem !important; }}
/* ☀️ / 🌙 і кнопка меню — на одній лінії (15.12.2026): обидва в одному st.html, тож вирівнюємо самі */
.st-key-nc_menu_slot [data-testid="stHtml"] {{ display: flex; align-items: center; gap: .5rem; }}
.st-key-nc_menu_slot .nc-theme-switch {{ border-radius: 999px; padding: 2px; gap: 2px; border-color: {var("soft-line")};
  box-shadow: 0 2px 8px rgba(0,0,0,.08); }}
.st-key-nc_menu_slot .nc-theme-btn {{ width: 2.2rem; height: 2.2rem; min-height: 0; padding: 0; justify-content: center;
  border-radius: 50%; font-size: 1.05rem; line-height: 1; }}
.st-key-nc_menu_slot .nc-theme-word {{ position: absolute; width: 1px; height: 1px; overflow: hidden;
  clip: rect(0 0 0 0); white-space: nowrap; }}
.st-key-nc_menu_slot .nc-theme-btn:not(.nc-on) .nc-theme-icon {{ opacity: .55; filter: grayscale(.4); }}
.st-key-nc_menu_slot .nc-theme-btn:hover .nc-theme-icon {{ opacity: 1; filter: none; }}
@media (max-width: 640px) {{
  .st-key-nc_menu_slot {{ gap: .3rem !important; }}
  .st-key-nc_menu_slot .nc-theme-btn {{ width: 1.95rem; height: 1.95rem; font-size: .95rem; }}
}}
/* кнопка «☰ Меню» в шапці праворуч */
.nc-menu-btn {{ display: inline-flex; align-items: center; justify-content: center; width: 2.6rem; height: 2.6rem;
  padding: 0; border-radius: 50%; border: 1px solid {var("soft-line")}; background: {var("card")}; color: {var("ink")};
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(0,0,0,.08); transition: border-color .2s, background .2s; white-space: nowrap; }}
.nc-menu-btn:hover {{ border-color: {var("accent")}; }}
.nc-menu-btn:focus-visible {{ outline: 2px solid {var("accent")}; outline-offset: 2px; }}
.nc-menu-ico {{ display: inline-flex; flex-direction: column; justify-content: center; gap: 4px; width: 18px; }}
.nc-menu-ico i {{ display: block; height: 2px; border-radius: 2px; background: {var("accent")};
  transition: transform .25s, opacity .2s; }}
.nc-menu-open .nc-menu-btn {{ background: {var("on")}; color: {var("on-text")}; border-color: {var("on")}; }}
.nc-menu-open .nc-menu-ico i {{ background: {var("on-text")}; }}
.nc-menu-open .nc-menu-ico i:nth-child(1) {{ transform: translateY(6px) rotate(45deg); }}
.nc-menu-open .nc-menu-ico i:nth-child(2) {{ opacity: 0; }}
.nc-menu-open .nc-menu-ico i:nth-child(3) {{ transform: translateY(-6px) rotate(-45deg); }}

/* панель меню: праворуч під шапкою; закрита — за краєм і невидима (не ловить Tab і кліків) */
.st-key-nc_menu {{ position: fixed !important; top: 3.5rem; right: 0; bottom: 0; width: {WIDTH} !important;
  z-index: 999988; overflow-y: auto; overscroll-behavior: contain; padding: .9rem 1.1rem 2.2rem;
  gap: .55rem !important; flex-wrap: nowrap !important;
  background: {var("drop")}; border-left: 1px solid {var("line")}; box-shadow: -14px 0 34px rgba(0,0,0,.18);
  transform: translateX(104%); visibility: hidden; transition: transform .28s ease, visibility 0s linear .28s; }}
.nc-menu-open .st-key-nc_menu {{ transform: none; visibility: visible; transition: transform .28s ease; }}
/* місце контейнера в потоці сторінки не лишає проміжку */
[data-testid="stLayoutWrapper"]:has(> .st-key-nc_menu) {{ margin: 0 !important; height: 0; min-height: 0; }}
#nc-menu-scrim {{ position: fixed; inset: 3.5rem 0 0 0; z-index: 999987; background: rgba(20,16,12,.32);
  opacity: 0; pointer-events: none; transition: opacity .25s; }}
.nc-menu-open #nc-menu-scrim {{ opacity: 1; pointer-events: auto; }}
.nc-menu-head {{ display: flex; align-items: center; justify-content: space-between; gap: .6rem; }}
.nc-menu-title {{ font-family: {MONO}; font-size: .8rem; letter-spacing: .2em; text-transform: uppercase;
  color: {var("accent")}; }}
.nc-menu-close {{ width: 2.1rem; height: 2.1rem; border-radius: 50%; border: 1px solid {var("soft-line")};
  background: {var("card")}; color: {var("ink")}; cursor: pointer; font-size: .9rem; line-height: 1; }}
.nc-menu-close:hover {{ border-color: {var("accent")}; }}
.nc-menu-close:focus-visible {{ outline: 2px solid {var("accent")}; outline-offset: 2px; }}
.nc-menu-label {{ margin: .55rem 0 0; font-family: {MONO}; font-size: .66rem; letter-spacing: .16em;
  text-transform: uppercase; color: {var("muted")}; }}
/* пункти-розділи: рядки на всю ширину зі значком ліворуч */
.st-key-nc_menu_pages {{ gap: .15rem !important; background: {var("card")}; border: 1px solid {var("line")};
  border-radius: 12px; padding: .3rem; }}
.st-key-nc_menu_pages button {{ width: 100%; justify-content: flex-start; padding: .55rem .7rem !important;
  border-radius: 9px; min-height: 2.6rem; color: {var("ink")}; }}
.st-key-nc_menu_pages button > div {{ justify-content: flex-start; width: 100%; gap: .55rem; }}
.st-key-nc_menu_pages button:hover:not(:disabled) {{ background: {var("soft2")}; color: {var("accent")}; }}
.st-key-nc_menu_pages button [data-testid="stMarkdownContainer"] p {{ font-size: .95rem; }}
.st-key-nc_menu_pages button span[data-testid="stIconMaterial"] {{ color: {var("accent")}; }}
/* відкрита зараз сторінка (налаштування, пошук) */
.st-key-nc_menu_pages [data-testid="stBaseButton-primary"] {{ background: {var("current")} !important;
  color: {var("accent")} !important; border: 0 !important; box-shadow: inset 3px 0 0 {var("accent")}; }}
.st-key-nc_menu_pages [data-testid="stElementContainer"] {{ width: 100% !important; }}
.st-key-nc_menu .nc-theme-big {{ grid-template-columns: 1fr 1fr; }}
.st-key-nc_menu .nc-theme-big .nc-theme-btn {{ padding: .6rem .7rem; }}
/* «Калькулятори й календарі» в шапці (15.12.2026): кнопка-пігулка, як перемикач теми, і випадний список */
.nc-calc-menu {{ position: relative; }}
.nc-calc-btn {{ list-style: none; display: inline-flex; align-items: center; gap: .4rem; height: 2.3rem;
  padding: 0 .8rem 0 .65rem; border: 1px solid {var("soft-line")}; border-radius: 999px; cursor: pointer;
  color: {var("ink")}; font-size: .86rem; white-space: nowrap; user-select: none; background: transparent; }}
.nc-calc-btn::-webkit-details-marker {{ display: none; }}
.nc-calc-btn:hover, .nc-calc-menu[open] > .nc-calc-btn {{ border-color: {var("accent")}; color: {var("accent")}; }}
.nc-calc-btn:focus-visible {{ outline: 2px solid {var("accent")}; outline-offset: 2px; }}
.nc-calc-ico {{ flex: 0 0 auto; width: 18px; height: 18px; background: {var("accent")};
  -webkit-mask: url("data:image/svg+xml;utf8,{CALC_ICON_SVG}") center / contain no-repeat;
  mask: url("data:image/svg+xml;utf8,{CALC_ICON_SVG}") center / contain no-repeat; }}
.nc-calc-short {{ display: none; }}
.nc-lib-ico {{ -webkit-mask-image: url("data:image/svg+xml;utf8,{LIB_ICON_SVG}");
  mask-image: url("data:image/svg+xml;utf8,{LIB_ICON_SVG}"); }}
.nc-calc-panel.nc-lib-panel {{ width: min(600px, 94vw); }}
.nc-lib-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: .3rem; padding: 0 .25rem .2rem; }}
/* «Ретроградні планети» (19.12.2026, правка користувачки): «Що таке ретроградність» — на всю ширину, планети —
   двома рядами по чотири однакові плитки */
.nc-lib-grid.nc-lib-grid-retro {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }}
.nc-lib-grid-retro > :first-child {{ grid-column: 1 / -1; }}
/* «Точки карти» (19.12.2026, правка користувачки): однакові плитки по 4, як у планет; довгі назви переносяться */
.nc-lib-grid.nc-lib-grid-3 {{ grid-template-columns: repeat(4, minmax(0, 1fr)); grid-auto-rows: 1fr; }}
.nc-lib-grid.nc-lib-grid-3 .lib-name {{ white-space: normal; line-height: 1.2; }}
/* плитки (правка користувачки 16.12.2026): свій фон кожному пункту — стихія знака, планета, дім; від кольорів теми */
.nc-lib-tile {{ --t: {var("accent")}; display: flex !important; align-items: center; gap: .4rem;
  padding: .36rem .45rem !important; font-size: .86rem !important; border-radius: 9px !important;
  background: color-mix(in srgb, var(--t) 16%, {var("drop")});
  border: 1px solid color-mix(in srgb, var(--t) 28%, transparent); }}
.nc-lib-tile:hover {{ background: color-mix(in srgb, var(--t) 24%, {var("drop")}) !important;
  border-color: var(--t); }}
.nc-lib-tile .lib-mark {{ flex: 0 0 auto; width: 1.45rem; height: 1.45rem; display: grid; place-items: center;
  border-radius: 999px; background: color-mix(in srgb, var(--t) 22%, transparent); color: var(--t);
  font: 1rem "Segoe UI Symbol", "Noto Sans Symbols", "DejaVu Sans", sans-serif; }}
.nc-lib-tile.t-house .lib-mark {{ font: 600 .78rem "IBM Plex Mono", ui-monospace, Consolas, monospace; }}
.nc-lib-tile .lib-name {{ min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
.nc-lib-tile.t-fire {{ --t: #e07a4f; }} .nc-lib-tile.t-earth {{ --t: #c49a3c; }}
.nc-lib-tile.t-air {{ --t: #9a84e0; }} .nc-lib-tile.t-water {{ --t: #3fa0cf; }}
.nc-lib-tile.t-house {{ --t: {var("muted")}; }}
/* аспекти й ретроградність — свої кольори, щоб не зливалися з планетами (19.12.2026, правка користувачки) */
.nc-lib-tile.t-aspect {{ --t: #c75b8a; }} .nc-lib-tile.t-point {{ --t: #8fae4e; }} .nc-lib-tile.t-retro {{ --t: #3a9e94; }} .nc-lib-tile.t-general {{ --t: #d08a3c; }}
.nc-lib-grid.nc-lib-grid-1 {{ grid-template-columns: 1fr; }}
.nc-lib-tile[aria-current] {{ border-color: var(--t); box-shadow: inset 3px 0 0 var(--t) !important; }}
/* «Калькулятори й календарі» — плитки у два стовпці (18.12.2026): калькулятори — акцент, календарі — бірюза */
.nc-calc-tiles .nc-calc-group {{ display: flex; align-items: center; gap: .5rem; }}
.nc-calc-tiles .nc-calc-group::after {{ content: ""; flex: 1; height: 1px; background: {var("line")}; }}
.nc-calc-grid {{ grid-template-columns: repeat(2, 1fr); }}
.nc-calc-grid .nc-lib-tile {{ padding: .45rem .55rem !important; font-size: .9rem !important; }}
.nc-calc-grid .lib-name {{ white-space: normal; line-height: 1.25; }}
.nc-lib-tile.t-calc {{ --t: {var("accent")}; }} .nc-lib-tile.t-cal {{ --t: #3a9e94; }}
.nc-lib-tile .lib-mark-text {{ font: 600 .68rem "IBM Plex Mono", ui-monospace, Consolas, monospace; }}
/* перемикач мови (23.12.2026) — як на сайті: «UA ⌄», у списку код мови й назва */
.nc-lang-btn {{ padding: 0 .75rem; }}
.nc-lang-now {{ font: 600 .8rem {MONO}; letter-spacing: .06em; }}
.nc-calc-panel.nc-lang-panel {{ width: min(220px, 92vw); }}
.nc-lang-link {{ display: flex !important; align-items: center; gap: .6rem; }}
.nc-lang-code {{ display: inline-block; min-width: 1.9rem; font: 600 .74rem {MONO}; letter-spacing: .06em;
  color: {var("muted")}; }}
.nc-lang-link[aria-current] .nc-lang-code, .nc-lang-link:hover .nc-lang-code {{ color: {var("accent")}; }}
.nc-calc-chev {{ width: .45rem; height: .45rem; border: solid currentColor; border-width: 0 1.6px 1.6px 0;
  transform: translateY(-2px) rotate(45deg); transition: transform .2s; }}
.nc-calc-menu[open] .nc-calc-chev {{ transform: translateY(1px) rotate(225deg); }}
.nc-calc-panel {{ position: absolute; right: 0; top: calc(100% + .45rem); width: min(330px, 92vw); z-index: 1000000;
  max-height: calc(100vh - 5rem); overflow: auto; background: {var("drop")}; border: 1px solid {var("line")};
  border-radius: 14px; padding: .35rem; box-shadow: 0 14px 40px rgba(0,0,0,.18); display: flex; flex-direction: column; }}
.nc-calc-group {{ margin: .45rem .7rem .2rem; font-size: .72rem; letter-spacing: .08em; text-transform: uppercase;
  color: {var("muted")}; }}
.nc-calc-link {{ display: block; padding: .5rem .7rem; border-radius: 9px; color: {var("ink")} !important;
  text-decoration: none !important; font-size: .93rem; }}
.nc-calc-link:hover {{ background: {var("soft2")}; color: {var("accent")} !important; }}
.nc-calc-link[aria-current] {{ background: {var("current")}; color: {var("accent")} !important;
  box-shadow: inset 3px 0 0 {var("accent")}; }}
.nc-calc-link:focus-visible {{ outline: 2px solid {var("accent")}; outline-offset: 1px; }}
.nc-calc-all {{ margin-top: .3rem; border-top: 1px solid {var("line")}; border-radius: 0 0 9px 9px; padding-top: .6rem; }}
.nc-calc-all::after {{ content: " →"; color: {var("accent")}; }}
/* вузька шапка — коротке слово, ще вужча — лише значок */
@container nc-top (max-width: 860px) {{ .nc-calc-word {{ display: none; }} .nc-calc-short {{ display: inline; }} }}
@container nc-top (max-width: 600px) {{
  .nc-calc-short, .nc-calc-chev {{ display: none; }}
  .nc-calc-btn {{ width: 2.2rem; padding: 0; justify-content: center; }}
  .nc-calc-panel.nc-lang-panel {{ position: absolute; top: calc(100% + .45rem); left: auto; right: 0; width: min(220px, 92vw); }}
  .nc-calc-panel {{ position: fixed; top: 3.4rem; right: .5rem; left: .5rem; width: auto; }}
  .nc-lib-grid {{ grid-template-columns: repeat(3, 1fr); }}
  .nc-lib-grid.nc-lib-grid-retro {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }}
  .nc-lib-grid.nc-lib-grid-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .nc-lib-grid.nc-lib-grid-asp {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .nc-lib-grid-retro > a.nc-lib-tile:not(:first-child) {{ flex-direction: column; gap: .15rem; padding: .35rem .2rem; font-size: .8rem; }}
  .nc-calc-grid {{ grid-template-columns: repeat(2, 1fr); }}
  .nc-calc-panel.nc-lib-panel {{ width: auto; }}
}}
/* прокручена сторінка: зірка «Думка дня» в шапці — ліворуч від списку, теми й меню (--nc-slot-w ставить
   CALC_SCRIPT); назва сайту звужується, щоб зірка її не накривала */
html.nc-scrolled .nc-thought {{ right: calc(var(--nc-slot-w, 10.2rem) + .8rem); }}
html.nc-scrolled .st-key-nc_topbar .nc-brand {{ max-width: calc(100vw - var(--nc-side, 0px) - var(--nc-slot-w, 10.2rem) - 6.6rem);
  overflow: hidden; }}
@media (max-width: 640px) {{
  html.nc-scrolled .st-key-nc_topbar .nc-brand {{ max-width: calc(100vw - var(--nc-slot-w, 8.6rem) - 6rem); }}
}}
/* прихована кнопка кожної сторінки: її натискає клік у списку (CALC_SCRIPT) */
.st-key-nc_calcbtns, [data-testid="stLayoutWrapper"]:has(> .st-key-nc_calcbtns) {{ display: none !important; }}
/* сторінка калькулятора на місці кроку: прозоре вікно без рамки, висота — за вмістом */
.st-key-nc_calc_frame {{ background: {var("page")}; border: 1px solid {var("line")}; border-radius: 18px; padding: 1.4rem 2rem;
  -webkit-backdrop-filter: blur(3px) saturate(1.15); backdrop-filter: blur(3px) saturate(1.15); }}
[data-testid="stColumn"]:has(.st-key-nc_stepbar) .st-key-nc_calc_frame {{ background: none; border: 0; padding: 0;
  -webkit-backdrop-filter: none; backdrop-filter: none; }}
.nc-tight .st-key-nc_calc_frame {{ padding: 1rem .8rem; }}
.st-key-nc_calc_frame iframe {{ display: block; width: 100%; border: 0; background: transparent;
  color-scheme: normal; }}
.nc-menu-note {{ margin: .3rem 0 0; font-size: .78rem; color: {var("muted")}; }}
@media (max-width: 640px) {{
  .st-key-nc_menu {{ top: 3.3rem; }}
  #nc-menu-scrim {{ inset: 3.3rem 0 0 0; }}
  .nc-menu-btn {{ width: 2.3rem; height: 2.3rem; }}
}}
/* вузький телефон (регрешн 17.12.2026): після «Калькуляторів» і «Бібліотеки» праворуч лишалося ~50 px назві сайту —
   підзаголовок ішов по літері в рядок. Кнопки трохи менші й щільніші; у прокрученій шапці місце логотипа займає
   зірка «Думка дня», тож логотип тоді не показуємо (назва й підзаголовок лишаються, рішення 01.12.2026) */
/* 18.12.2026 (прохання користувачки): кнопки шапки на телефоні — 44 px, як радять для пальця. П'ять таких кнопок
   не лишили б місця назві, тож із двох кнопок теми видно одну — ту, що перемикає на іншу тему (обрана схована;
   читач екрана її теж не чує — вона нічого не робить) */
@media (max-width: 480px) {{
  .st-key-nc_menu_slot, .st-key-nc_menu_slot [data-testid="stHtml"] {{ gap: .25rem !important; }}
  .st-key-nc_menu_slot .nc-theme-switch {{ padding: 0; border: 0; box-shadow: none; background: none; }}
  .st-key-nc_menu_slot .nc-theme-btn.nc-on {{ display: none; }}
  .st-key-nc_menu_slot .nc-theme-btn {{ width: 44px; height: 44px; font-size: 1.1rem;
    border: 1px solid {var("soft-line")}; background: {var("card")}; }}
  .st-key-nc_menu_slot .nc-theme-btn:not(.nc-on) .nc-theme-icon {{ opacity: 1; filter: none; }}
  .nc-calc-btn {{ width: 44px; height: 44px; }}
  .nc-menu-btn {{ width: 44px; height: 44px; }}
  html.nc-scrolled .st-key-nc_topbar .nc-logo {{ display: none; }}
}}
@media (prefers-reduced-motion: reduce) {{
  .st-key-nc_menu, .nc-menu-open .st-key-nc_menu, #nc-menu-scrim, .nc-menu-ico i {{ transition: none; }}
}}
</style>"""
