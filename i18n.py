"""Мова інтерфейсу застосунку (етап 3 англійської версії, 21.12.2026).

Код застосунку й далі пише українською: назви кроків, варіанти полів і підписи — це водночас і ключі логіки
(історія карт, маршрут, тести). Тому переклад — на межі показу: install() обгортає методи Streamlit, і коли
відкрито англійську (st.session_state["ui_lang"] == "en"), кожен підпис, підказка, варіант списку й текст
(markdown, html, caption…) перекладаються за словником texts_app_en.UI. Українська версія не змінюється взагалі:
без англійської обгортки викликають Streamlit з тими самими аргументами.

Словник: точні рядки, шаблони з {назва} (значення підставляються й теж перекладаються) і фрази, які
замінюються всередині довшого тексту (межі слова — щоб «Час» не зачепив «Часовий»).
Те, що лишилося з кирилицею після перекладу, записується в MISSING — його ловлять тест і scripts/app_en_missing.
"""
import html as _html
import re

LANG_PARAM = "lang"           # ?lang=en в адресі застосунку
# Мови (25.12.2026, етап 0 іспанської версії): код мови замість «англійська так/ні». LANGS — усі мови проєкту;
# APP_LANGS — ті, якими застосунок уже відкривається (?lang=…) і які є в перемикачі. Іспанська додається сюди,
# коли перекладено інтерфейс застосунку (етап 3) — доти ?lang=es відкриває українську, як будь-яка невідома мова.
LANGS = ("uk", "en", "es", "fr")     # французька — 01.01.2027, етап 1 (сторінки сайту)
APP_LANGS = ("uk", "en", "es", "fr")     # іспанська — з 26.12.2026, французька — з 01.01.2027 (етап 3)
NAMES = [("uk", "UA", "Українська"), ("en", "EN", "English"), ("es", "ES", "Español"),
         ("fr", "FR", "Français")]   # код, у перемикачі, назва
# словники інтерфейсу мови: модулі з UI = {українською: цією мовою}; модуля ще немає — словник порожній
DICTS = {"en": ("texts_app_en", "texts_access_en"), "es": ("texts_app_es", "texts_access_es"),
         "fr": ("texts_app_fr", "texts_access_fr")}
SHOW_SWITCH = True            # перемикач мов у шапці застосунку (23.12.2026, прохання користувачки; site_menu.lang_menu_html)
KEEP = ("Українська",)        # назва мови своєю мовою — у перемикачі лишається кирилицею й англійською
CYR = re.compile(r"[А-Яа-яІіЇїЄєҐґ]")
MISSING = {}                  # рядок, що лишився неперекладеним → де його побачили
_STATE = {"forced": None}     # для тестів і скриптів без сесії Streamlit


def lang():
    if _STATE["forced"]:
        return _STATE["forced"]
    try:
        import streamlit as st
        return st.session_state.get("ui_lang", "uk")
    except Exception:
        return "uk"


def en():
    return lang() == "en"


def es():
    return lang() == "es"


def fr():
    return lang() == "fr"


def foreign():
    """Відкрито не українську: підписи перекладаються, неперекладене ховається."""
    return lang() != "uk"


def target(to=None, force_en=False):
    """Мова, на яку перекладати: явна to, force_en (старі виклики) або мова сторінки."""
    return to or ("en" if force_en else lang())


def force(value):
    """Мова поза сесією Streamlit (тести, скрипти); None — знову з сесії."""
    _STATE["forced"] = value


# --- словник ---------------------------------------------------------------------------------------------

_CACHE = {}
# {n}, {day}, {year}… — лише числа (дата «21 грудня» не має захопити текст перед собою)
NUMERIC_NAMES = {"date", "n", "num", "day", "year", "count", "h", "m", "minutes", "total", "deg", "km", "years"}
NUMERIC = r"\d+(?:[.,:]\d+)*"


def _variants(key):
    """Як фраза може виглядати в HTML: апостроф після html.escape стає &#x27;."""
    out = {key}
    if "'" in key:
        out |= {key.replace("'", "&#x27;"), key.replace("'", "&#39;")}
    return out


def _dicts(to):
    """Словники мови to (UI застосунку й безкоштовної версії); модуля ще немає — порожній."""
    import importlib
    out = []
    for name in DICTS.get(to, ()):
        try:
            out.append(importlib.import_module(name).UI)
        except ModuleNotFoundError as e:
            if e.name != name:
                raise
    return out


def _compiled(to="en"):
    dicts = _dicts(to)
    cache = _CACHE.setdefault(to, {})
    src = cache.get("src")
    if src is not None and len(src) == len(dicts) and all(a is b for a, b in zip(src, dicts)):
        return cache          # той самий словник (live_reload підміняє модуль — тоді збираємо наново)
    merged = {}
    for d in dicts:
        merged.update(d)
    exact, templates, phrases = {}, [], {}
    for uk, en_text in merged.items():
        if re.search(r"\{[a-z_]+\}", uk):
            names = re.findall(r"\{([a-z_]+)\}", uk)
            pattern = re.escape(uk)
            for name in dict.fromkeys(names):
                body = NUMERIC if name in NUMERIC_NAMES else ".+?"
                pattern = pattern.replace(re.escape("{" + name + "}"), f"(?P<{name}>{body})", 1)
                pattern = pattern.replace(re.escape("{" + name + "}"), f"(?P={name})")
            literals = [x for x in re.split(r"\{[a-z_]+\}", uk) if x.strip()]   # швидка перевірка до regex
            inner = pattern.replace(".+?", '[^<>\n"]+?')
            if uk.endswith("}") and inner.endswith('+?)'):     # слот у кінці — до кінця тексту, а не одна літера
                inner = inner[:-3] + "+)"
            templates.append((re.compile(pattern, re.S), re.compile(inner),
                              en_text, len(uk), literals))
        else:
            for v in _variants(uk):
                exact[v] = en_text if v == uk else en_text.replace("'", "&#x27;")
                phrases[v] = exact[v]
    templates.sort(key=lambda t: -t[3])
    parts = []
    for p in sorted(phrases, key=len, reverse=True):
        if not CYR.search(p):
            continue
        piece = re.escape(p)
        # межі слова; апостроф — частина слова лише між літерами («з'єднання»), а не лапка рядка скрипту ('Карти')
        if re.match(r"\w", p):
            piece = r"(?<![\w’ʼ])(?<!\w')" + piece
        if re.search(r"\w$", p):
            piece += r"(?![\w’ʼ])(?!'\w)"
        parts.append(piece)
    cache.clear()
    cache.update(src=tuple(dicts), exact=exact, templates=templates, phrases=phrases,
                 rx=re.compile("|".join(parts)) if parts else None)
    return cache


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_ES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]
MONTHS_FR = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
_DM = re.compile(r"(\d{2})\.(\d{2})(?:\.(\d{4}))?")


def short_date(text, to="en"):
    """«24.12» → «Dec 24» / «24 dic», «24.12.2026» → «Dec 24, 2026» / «24 dic 2026»: день і місяць не плутаються."""
    m = _DM.fullmatch(text.strip())
    if not m or not 1 <= int(m.group(2)) <= 12:
        return text
    day, month, year = int(m.group(1)), int(m.group(2)), m.group(3)
    if to == "es":
        return f"{day} {MONTHS_ES[month - 1]}" + (f" {year}" if year else "")
    if to == "fr":                     # «1er janv. 2027», «24 déc.»
        return f"{'1er' if day == 1 else day} {MONTHS_FR[month - 1]}" + (f" {year}" if year else "")
    out = f"{MONTHS[month - 1]} {day}"
    return out + (f", {year}" if year else "")


def en_date(text):
    return short_date(text, "en")


def _fill(en_text, match, in_html, strict=False, to="en"):
    values = {k: short_date(v, to) if k == "date" else tr(v, html_mode=in_html, record=False, to=to)
              for k, v in match.groupdict().items()}
    if strict and any(CYR.search(v) for v in values.values()):
        return match.group(0)        # шаблон усередині довшого тексту — лише якщо його частини теж перекладено
    return en_text.format(**values)


_PIECE = re.compile(r"(>)([^<>]+)(<)|(=\s*\"|')([^\"'<>]*[А-Яа-яІіЇїЄєҐґ][^\"'<>]*)(\"|')")


def _exact_pieces(text, exact):
    """HTML: кожен окремий шматок тексту (між тегами, в лапках атрибута чи рядка скрипту) — спершу цілим."""
    def one(m):
        if m.group(2) is not None:
            left, body, right = m.group(1), m.group(2), m.group(3)
        else:
            left, body, right = m.group(4), m.group(5), m.group(6)
        core = body.strip()
        hit = exact.get(core)
        return left + (body.replace(core, hit) if hit is not None and core else body) + right
    return _PIECE.sub(one, text)


_TEXT_RUN = re.compile(r"[^<>\n]+")      # шматок тексту без тегів і переносів


def _templates_in(text, c, html_mode, to="en"):
    for full, inner, en_text, _n, lits in c["templates"]:
        if all(x in text for x in lits):
            rx = inner if html_mode else full
            text = rx.sub(lambda m, e=en_text: _fill(e, m, html_mode, strict=True, to=to), text)
    return text


_FR_FIRST = re.compile(r"\b1 (janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)\b")


def tr(text, html_mode=False, record=True, where="", force_en=False, to=None):
    """Переклад рядка мовою сторінки (або явною to; force_en — те саме, що to="en"); українською — без змін."""
    to = target(to, force_en)
    if not isinstance(text, str) or not text or to == "uk" or not CYR.search(text):
        return text
    c = _compiled(to)
    out = c["exact"].get(text)
    if out is None and text.strip() != text:
        core = c["exact"].get(text.strip())
        if core is not None:
            out = text.replace(text.strip(), core)
    if out is None:
        for full, _inner, en_text, _n, lits in c["templates"]:
            if not all(x in text for x in lits):
                continue
            m = full.fullmatch(text)
            if m:
                filled = _fill(en_text, m, html_mode, strict=True, to=to)
                if filled is not m.group(0):
                    out = filled
                    break
    if out is None:
        out = _exact_pieces(text, c["exact"]) if html_mode else text
        if html_mode:       # великий HTML: шаблони — лише в шматках між тегами, де є кирилиця
            out = _TEXT_RUN.sub(lambda m: _templates_in(m.group(0), c, True, to) if CYR.search(m.group(0))
                                else m.group(0), out)
        else:
            out = _templates_in(out, c, html_mode, to)
        if c["rx"] is not None:
            out = _TEXT_RUN.sub(lambda m: c["rx"].sub(lambda w: c["phrases"][w.group(0)], m.group(0))
                                if CYR.search(m.group(0)) else m.group(0), out)
    if to == "fr":                     # французькою перше число місяця — «1er janvier»
        out = re.sub("[ \u00a0]\u00a0(?=:)", "\u00a0", _FR_FIRST.sub(r"1er \1", out))     # без подвійного пробілу перед «:»
    left = out
    for word in KEEP:
        left = left.replace(word, "")
    if record and CYR.search(left):
        for m in re.finditer(r"[^<>\n]{0,60}[А-Яа-яІіЇїЄєҐґ][^<>\n]{0,60}", out):
            MISSING.setdefault(m.group(0).strip(), where)
    return out


_BLOCK_COMMENT = re.compile(r"/\*.*?\*/", re.S)
_LINE_COMMENT = re.compile(r"(?m)(^[ \t]*//[^\n]*\n?|[ \t]{2,}//[^\n]*$)")


def strip_comments(text):
    """Коментарі CSS і скриптів (українською) — англомовному відвідувачу в коді сторінки не потрібні."""
    if "<style" in text or "<script" in text:
        text = _BLOCK_COMMENT.sub("", text)
        if "<script" in text:
            text = _LINE_COMMENT.sub("", text)
    return text


def tr_html(text, where=""):
    return tr(text, html_mode=True, where=where)


def plain(text):
    """Рядок для коду (не для Streamlit): переклад без запису пропусків."""
    return tr(text, record=False)


# --- обгортки Streamlit ----------------------------------------------------------------------------------

TEXT_FIRST = {"markdown", "caption", "info", "warning", "error", "success", "title", "header", "subheader",
              "html", "text", "toast"}
LABEL_FIRST = {"button", "download_button", "text_input", "text_area", "date_input", "time_input", "selectbox",
               "multiselect", "radio", "checkbox", "toggle", "pills", "segmented_control", "number_input",
               "expander", "popover", "metric", "link_button", "slider", "select_slider", "file_uploader"}
WITH_OPTIONS = {"selectbox", "multiselect", "radio", "pills", "segmented_control", "select_slider"}
_ORIG = "_nc_i18n_orig_"
DATE_FORMAT_EN = "YYYY/MM/DD"
DATE_FORMATS = {"en": DATE_FORMAT_EN, "es": "DD/MM/YYYY", "fr": "DD/MM/YYYY"}   # іспанською, як у Латинській Америці: день/місяць/рік


def _wrap(name, orig):
    is_html = name in ("html", "markdown", "caption", "info", "warning", "error", "success")

    def wrapper(self, *args, **kwargs):
        to = lang()
        if to == "uk":
            return orig(self, *args, **kwargs)
        args = list(args)
        where = name
        if name == "tabs":
            if args:
                args[0] = [tr(x, where="tabs", to=to) for x in args[0]]
        elif args and isinstance(args[0], str):
            if name == "html":
                args[0] = strip_comments(args[0])
            args[0] = tr(args[0], html_mode=is_html, where=where, to=to)
        for k in ("body", "label"):
            if isinstance(kwargs.get(k), str):
                kwargs[k] = tr(kwargs[k], html_mode=is_html, where=where, to=to)
        for k in ("help", "placeholder", "alt"):
            if isinstance(kwargs.get(k), str):
                kwargs[k] = tr(kwargs[k], where=where + "." + k, to=to)
        if name == "metric":
            if len(args) > 1 and isinstance(args[1], str):
                args[1] = tr(args[1], where="metric.value", to=to)
            if isinstance(kwargs.get("value"), str):
                kwargs["value"] = tr(kwargs["value"], where="metric.value", to=to)
        if isinstance(kwargs.get("captions"), (list, tuple)):
            kwargs["captions"] = [tr(x, where=where + ".captions", to=to) for x in kwargs["captions"]]
        if name == "date_input" and kwargs.get("format") == "DD.MM.YYYY":
            kwargs["format"] = DATE_FORMATS.get(to, DATE_FORMAT_EN)   # англійською однозначно: рік, місяць, день
        if name in WITH_OPTIONS:
            ff = kwargs.get("format_func") or str
            # мова фіксується тут: підпис варіанта рахують і поза запуском сторінки (AppTest), де мови не видно
            kwargs["format_func"] = lambda x, ff=ff, to=to: tr(ff(x), where=where + ".option", to=to)
        return orig(self, *args, **kwargs)

    wrapper.__name__ = name
    wrapper.__wrapped__ = orig
    return wrapper


def install():
    """Обгортає методи Streamlit один раз на процес (повторний виклик і перечитаний модуль нічого не дублюють)."""
    import streamlit as st
    from streamlit.delta_generator import DeltaGenerator as DG
    for name in TEXT_FIRST | LABEL_FIRST | {"tabs"}:
        if not hasattr(DG, name):
            continue
        orig = getattr(DG, _ORIG + name, None) or getattr(DG, name)
        setattr(DG, _ORIG + name, orig)
        setattr(DG, name, _wrap(name, orig))
        main = getattr(st, "_main", None)
        if main is not None and hasattr(st, name):
            setattr(st, name, getattr(main, name))
    orig_dialog = getattr(st, _ORIG + "dialog", None) or st.dialog
    setattr(st, _ORIG + "dialog", orig_dialog)

    def dialog(title, *args, **kwargs):
        return orig_dialog(tr(title, where="dialog"), *args, **kwargs)
    st.dialog = dialog
    orig_config = getattr(st, _ORIG + "set_page_config", None) or st.set_page_config
    setattr(st, _ORIG + "set_page_config", orig_config)

    def set_page_config(*args, **kwargs):
        if isinstance(kwargs.get("page_title"), str):
            kwargs["page_title"] = tr(kwargs["page_title"], where="page_title")
        return orig_config(*args, **kwargs)
    st.set_page_config = set_page_config


def choose(query_params, state):
    """Мова з адреси (?lang=en); далі вона тримається в сесії, а адреса її зберігає (F5, зміна теми).
    Мова, якою застосунок ще не відкривається (не в APP_LANGS), — українська."""
    asked = query_params.get(LANG_PARAM)
    if asked in LANGS:
        state["ui_lang"] = asked
    if state.get("ui_lang") not in APP_LANGS:
        state["ui_lang"] = "uk"
    if state["ui_lang"] != "uk":
        query_params[LANG_PARAM] = state["ui_lang"]
    else:
        query_params.pop(LANG_PARAM, None)
    return state["ui_lang"]


def esc(text):
    return _html.escape(text, quote=False)
