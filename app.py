import contextlib
import datetime as dt
import sys
import time as time_module
_loaded_before = set(sys.modules)        # що вже було в пам'яті до цього оновлення сторінки
import streamlit as st
import natal_core as nc
import report
import interpret
import portrait
import en_portrait
import es_portrait
import transits
import solar
import cards
import chart_lang
import chart_style
import places
import history
import calcs
import name_cases
import glossary
import sky  # noqa: E402
import sky_panel
import sky_today
import settings
import store
import legal
import live_reload
# Змінені після запуску файли проєкту перечитуються самі — перезапускати застосунок не потрібно.
import importlib  # noqa: E402
import os  # noqa: E402
# Спершу — свіжий сам live_reload (саме тут, а не в ньому: старий модуль у пам'яті не знає нових функцій).
# На сервері (NATAL_SERVER=1) файли між перезапусками не змінюються, а перечитування модулів посеред роботи
# інших відвідувачів могло б їм зашкодити, — там цього немає.
if not store.server():
    if getattr(live_reload, "__natal_loaded_mtime__", None) != os.path.getmtime(live_reload.__file__):
        _mtime = os.path.getmtime(live_reload.__file__)
        live_reload = importlib.reload(live_reload)
        live_reload.__natal_loaded_mtime__ = _mtime
    live_reload.refresh(fresh=set(sys.modules) - _loaded_before)
from texts_transits import TIMELINE_NOTE  # noqa: E402  (після перечитування — свіжий текст)
import texts_transits as TT  # noqa: E402
import texts_solar as TS  # noqa: E402
import texts_synastry as TSY  # noqa: E402
import texts_access as TA  # noqa: E402
import texts_minor  # noqa: E402
import texts_month as TMO  # noqa: E402
import texts_month_en as TMO_EN  # noqa: E402
import en_month  # noqa: E402
import texts_month_es as TMO_ES  # noqa: E402
import es_month  # noqa: E402
import en_transits  # noqa: E402
import texts_transits_en as TT_EN  # noqa: E402
import es_transits  # noqa: E402
import texts_transits_es as TT_ES  # noqa: E402
import en_solar  # noqa: E402
import es_solar  # noqa: E402
import es_year  # noqa: E402
import es_progressions  # noqa: E402
import en_year  # noqa: E402
import en_progressions  # noqa: E402
import texts_progressions_en as TPR_EN  # noqa: E402
import texts_forecasts_en as TF_EN  # noqa: E402
import texts_forecasts_es as TF_ES  # noqa: E402
import texts_year_en as TYE  # noqa: E402
import texts_year_es as TYS  # noqa: E402
import texts_progressions_es as TPR_ES  # noqa: E402
import fr_month  # noqa: E402
import fr_transits  # noqa: E402
import fr_solar  # noqa: E402
import fr_year  # noqa: E402
import fr_progressions  # noqa: E402
import texts_month_fr as TMO_FR  # noqa: E402
import texts_retro_fr as TRT_FR  # noqa: E402
import texts_transits_fr as TT_FR  # noqa: E402
import texts_year_fr as TYF  # noqa: E402
import texts_progressions_fr as TPR_FR  # noqa: E402
import texts_forecasts_fr as TF_FR  # noqa: E402
import month  # noqa: E402
import texts_year as TYR  # noqa: E402
import texts_progressions as TPR  # noqa: E402
import texts_forecasts as TF  # noqa: E402
import texts_retro as TRT  # noqa: E402
import texts_retro_en as TRT_EN  # noqa: E402
import texts_retro_es as TRT_ES  # noqa: E402
import retro  # noqa: E402
import year  # noqa: E402
import progressions  # noqa: E402
import html  # noqa: E402
import access  # noqa: E402
import site_theme  # noqa: E402
import brand  # noqa: E402
import notime  # noqa: E402
import texts_notime as TN  # noqa: E402
import synastry  # noqa: E402
import en_synastry  # noqa: E402
import texts_synastry_en as ES_T  # noqa: E402
import es_synastry  # noqa: E402
import texts_synastry_es as SY_ES  # noqa: E402
import wheel_map  # noqa: E402
import favorites  # noqa: E402
import search  # noqa: E402
import texts_search as TSE  # noqa: E402
import share_card  # noqa: E402
import site_menu  # noqa: E402
import today_card  # noqa: E402
import en_today  # noqa: E402
import es_today  # noqa: E402
import fr_portrait  # noqa: E402
import fr_today  # noqa: E402
import fr_synastry  # noqa: E402
import texts_synastry_fr as SY_FR  # noqa: E402
import texts_core as TC  # noqa: E402
import i18n  # noqa: E402
# Англійська версія інтерфейсу (етап 3, 21.12.2026): код пише українською, переклад — на межі показу (i18n.py)
i18n.install()
LANG = i18n.choose(st.query_params, st.session_state)     # ?lang=en — до першого підпису на сторінці
EN = LANG == "en"       # англійські модулі й тексти; іспанська (25.12.2026) підключатиметься так само — за LANG
FR = LANG == "fr"       # французька (застосунок — з 01.01.2027; повне тлумачення, fr_reading, — етап 4, 02.01.2027)
ES = LANG == "es"       # іспанська (етап 3, 26.12.2026): перша версія — тлумачення з «Бібліотеки» (es_reading)
# Іспанські й французькі модулі мають однакову будову (fr_* зроблено з es_*, 02.01.2027): X_… — модуль мови сторінки
LX = ES or FR
X_MONTH, X_TRANSITS, X_SOLAR, X_YEAR, X_PROGRESSIONS = (
    (fr_month, fr_transits, fr_solar, fr_year, fr_progressions) if FR else
    (es_month, es_transits, es_solar, es_year, es_progressions))
TMO_X, TRT_X, TT_X, TY_X, TPR_X, TF_X = ((TMO_FR, TRT_FR, TT_FR, TYF, TPR_FR, TF_FR) if FR else
                                         (TMO_ES, TRT_ES, TT_ES, TYS, TPR_ES, TF_ES))
import legal_en  # noqa: E402
import legal_es  # noqa: E402
import en_reading  # noqa: E402
import es_reading  # noqa: E402
import legal_fr  # noqa: E402
import fr_reading  # noqa: E402
LEGAL = legal_en if EN else legal_es if ES else legal_fr if FR else legal
EN_HIDDEN_SKY = set()      # картки панелі неба, яких англійською ще немає («Ваш день» — з 22.12.2026)
FR_HIDDEN_SKY = set()      # «Votre jour» французькою — з 02.01.2027 (етап 6)
ES_HIDDEN_SKY = set()      # «Tu día» іспанською — з 28.12.2026 (етап 6), «Calendario de retrógrados» — теж з 28.12.2026

# Підрозділи транзитів (регрешн 09.12.2026, прохання користувачки «об'єднати»): замість 7 — 5. Обидва графіки
# (повільні планети й Марс) — на одній сторінці «Графік року», обидва списки «Найближчі 12 місяців» — на одній.
# Старі назви лишаються синонімами в jump_targets: їх називають тексти й клік по смузі графіка (timeline.py).
TIMELINE_TAB = "Графік року"
NEXT_YEAR_TAB = "Найближчі 12 місяців"
TIMELINE_SLOW_TAB = "Графік року: повільні планети"
TIMELINE_MARS_TAB = "Графік року: Марс"
MERGED_TABS = {TIMELINE_SLOW_TAB: TIMELINE_TAB, TIMELINE_MARS_TAB: TIMELINE_TAB, TT.YEAR_TITLE: NEXT_YEAR_TAB,
               TT.MARS_TITLE: NEXT_YEAR_TAB,
               TT_EN.YEAR_TITLE: NEXT_YEAR_TAB, TT_EN.MARS_TITLE: NEXT_YEAR_TAB,     # англійські транзити (22.12.2026)
               TT_ES.YEAR_TITLE: NEXT_YEAR_TAB, TT_ES.MARS_TITLE: NEXT_YEAR_TAB,     # іспанські (28.12.2026)
               TT_FR.YEAR_TITLE: NEXT_YEAR_TAB, TT_FR.MARS_TITLE: NEXT_YEAR_TAB}     # французькі (02.01.2027)
# Клік на плитку підсумку відкриває вкладку, де про це докладно (підпис плитки → назва вкладки).
TRANSIT_TILE_TABS = {"Діє на обрану дату": TIMELINE_TAB, "Найближчий точний аспект": TT.TODAY_TITLE,
                     "Повільні планети за 12 місяців": NEXT_YEAR_TAB}
SOLAR_TILE_TABS = {"Асцендент соляра": TS.YEAR_TONE_TITLE, "Сонце соляра": TS.SUN_TITLE,
                   "Місяць соляра": TS.MOON_TITLE, "Аспекти до вашої карти": TS.NATAL_TITLE}

FORM_TITLE = "Дані народження"
EDIT_TITLE = "✏️ Змінити дані"
DETAILS_TITLE = "🕰️ Часовий пояс і координати"
HISTORY_LABEL = "Раніше введені"
PICK_FROM_LIST = "— оберіть зі списку —"
CHARTS_LABEL = "Ваші карти"
GLOSSARY_SEARCH = "Пошук у словнику"
GLOSSARY_SEARCH_HINT = "Наприклад, асцендент або квадрат"
GLOSSARY_NOTHING = "У словнику немає слова «{q}». Спробуйте коротше, наприклад перші літери терміна."
CHARTS_LIMIT = 8
CHART_PARAM = "c"     # ідентифікатор відкритої карти в адресі сторінки (history.entry_id, без особистих даних)
CLEAR_SURE = "Видалити всі збережені карти"      # позначка-підтвердження (правка користувачки 25.11.2026)
CLEAR_LABEL = "Так, видалити всі"               # кнопка, активна лише після позначки
GLOSSARY_BUTTON = "Словник"
SKY_TODAY_TITLE = "Небо сьогодні"
YOUR_DAY_TITLE = "Ваш день"
MOON_CAL_TITLE = "Календар Місяця"
RETRO_CAL_TITLE = "Календар ретроградності"
THOUGHT_TITLE = "Думка дня"
NAME_PROMPT = "Назвіть цю карту — так її легше знайти серед «Ваших карт»."
NAME_PROMPT_LABEL = "Ім'я для цієї карти"
NAME_PROMPT_SAVE = "Зберегти ім'я"
NEW_PARAM = "n"      # відкрито форму нової карти: ідентифікатор попередньої карти (або NEW_NO_PREVIOUS)
HOME_PARAM = "h"     # ця форма — головна сторінка (клік на назву сайту): той самий заголовок і після F5
NEW_NO_PREVIOUS = "new"
NEW_CHART_BUTTON = "Побудувати нову карту"
NEW_CHART_TITLE = "Нова карта"
BACK_TO_CHART = "Повернутися до попередньої карти"
SAVE_PREVIOUS = "Зберегти попередню карту"
BUILD_WITHOUT_SAVING = "Побудувати нову карту, а попередню не зберігати"
VIEW_PARAM = "v"     # відкритий крок маршруту в адресі: після зміни теми й F5 відкривається той самий крок
SELECT_HINT = "Оберіть або почніть вводити"   # замість англійського «Choose an option»
GLOSSARY_TITLE = "📚 Словник термінів"
NO_NAME = "Без імені"
# Ефемериди бібліотеки покривають 1850–2150 рр. (з 1800 р. карта «падала», 26.11.2026); транзити й соляр —
# до 2099 р. + 12 місяців, тож усе в межах.
MIN_BIRTH, MAX_BIRTH = dt.date(1850, 1, 1), dt.date(2100, 12, 31)
MIN_DAY, MAX_DAY = dt.date(1900, 1, 1), dt.date(2099, 12, 31)      # дата транзитів і соляра
# Роки в календарях (cards.years_script): ключ поля → перший і останній рік, ті самі межі, що й у поля
RETRO_TAIL = 400                 # «Календар ретроградності»: 12 місяців + тінь після — у межах даних
CAL_YEARS = {"in_date": (MIN_BIRTH.year, MAX_BIRTH.year), "transit_day": (MIN_DAY.year, MAX_DAY.year),
             "solar_day": (MIN_DAY.year, MAX_DAY.year), "month_day": (MIN_DAY.year, MAX_DAY.year),
             "year_day": (MIN_DAY.year, MAX_DAY.year), "progressions_day": (MIN_DAY.year, MAX_DAY.year),
             "retro_day": (MIN_DAY.year, (MAX_DAY - dt.timedelta(days=RETRO_TAIL)).year),
             "add_date": (MIN_BIRTH.year, MAX_BIRTH.year)}
CHART_FAILED = ("Не вдалося порахувати карту для цих даних. Перевірте дату (від 1850 до 2100 року), час і місце "
                "народження.")
DEFAULTS = {"in_name": "","in_date": dt.date(1990, 1, 1), "in_time": dt.time(12, 0),
            "in_place_mode": "Місто з бази", "in_query": "Київ", "in_coords": "", "in_label": ""}
TZ_MODES = ["Визначити автоматично", "Вибрати зону зі списку", "Вказати зміщення від UTC вручну"]
TZ_SIGNS = ["на схід від Гринвіча (+)", "на захід від Гринвіча (−)"]
TZ_DEFAULTS = {"in_tz_mode": TZ_MODES[0], "in_tz_sign": TZ_SIGNS[0], "in_tz_hours": 2, "in_tz_minutes": 0}
# «Побудувати нову карту»: порожні всі поля людини, навіть дата, час і місто. Типові значення стартової форми
# (01.01.1990, 12:00, Київ) тут виглядали б як дані попередньої карти, і з ними легко випадково побудувати карту.
BLANK = {**DEFAULTS, "in_date": None, "in_time": None, "in_query": "", **TZ_DEFAULTS}
# Усе, що належить відкритій карті: на час введення нової відкладається цілим і повертається кнопкою BACK_TO_CHART.
CHART_STATE = ("result", "notime_info", "wheel", "meta", "birth_city", "chart_entry", "chart_data", "built_fields",
               "transits", "transits_key", "solar", "solar_key", "synastry", "synastry_key", "pdf", "pdf_level", "share_card",
               "seen", "open_groups", "opened_for", "last_step",
               "transit_day", "solar_day", "solar_mode", "solar_query", "synastry_pick",
               "month", "month_key", "month_day", "year", "year_key", "year_day", "year_mode", "year_query",
               "year_saved_city", "progressions", "progressions_key", "progressions_day", "retro_day")
# «Маршрут + Обсерваторія» (24.11.2026): замість вкладок — ліва панель з кроками; на сторінці один розділ.
CHART_STEP = "Коло й таблиці"
PORTRAIT_TAB = "Портрет карти"
TIME_STEPS = {"transits": "Ваш рік · транзити", "month": TMO.TITLE, "retro": TRT.TITLE, "solar": "Соляр",
              "year": TYR.TITLE,
              "progressions": TPR.TITLE,
              "synastry": "Сумісність"}
PDF_HELP = ("У PDF потрапляють карта, тлумачення, а також транзити, «Ваш місяць», календар ретроградності, "
            "соляр, «Рік по місяцях», прогресії й сумісність, якщо їх уже пораховано чи відкривали.")
PDF_HELP_ES = "У PDF потрапляють карта, її таблиці, усе тлумачення, а також транзити, соляр, сумісність, «Ваш місяць», календар ретроградності, «Рік по місяцях» і прогресії, якщо їх пораховано чи відкривали."    # іспанський PDF — лише перекладене (texts_app_es)
PDF_HELP_EN = "У PDF потрапляють карта, тлумачення, а також транзити, сумісність, «Ваш місяць» і календар ретроградності, якщо їх пораховано чи відкривали."   # англійський PDF — лише перекладене (texts_app_en)
FIRST_STEP = "r0"      # після побудови відкривається «Портрет карти» (англійською — з 21.12.2026; без часу — r1, див. нижче)
GROUPS = ["Тлумачення", "Транзити", TMO.TITLE, TRT.TITLE, "Соляр", TYR.TITLE, TPR.TITLE, "Сумісність", CHART_STEP]   # групи кроків
# Розділ «Прогнози» (10.12.2026, пункт 8 аналізу зручності): шість прогнозів у лівій панелі — один розділ, що
# згортається; усередині — «З чого почати» і список-вибір прогнозу, під ним — кроки обраного прогнозу.
FORECAST_KINDS = [k for k in TIME_STEPS if k != "synastry"]     # той самий порядок, що й кроки маршруту
FORECAST_STEP = "forecasts"
ROUTE_SECTIONS = ["Тлумачення", TF.TITLE, "Сумісність", CHART_STEP]     # розділи лівої панелі, що згортаються
# Розділи, де перший крок не має окремого рядка (15.12.2026, правка користувачки): назва розділу сама відкриває
# «Вибір пари й підсумок» чи «Коло й таблиці»; під нею — лише підрозділи (якщо вони є)
HEAD_IS_PAGE = {"Сумісність", CHART_STEP}
GROUP_OF = {"transits": "Транзити", "month": TMO.TITLE, "retro": TRT.TITLE, "solar": "Соляр", "year": TYR.TITLE,
            "progressions": TPR.TITLE, "synastry": "Сумісність"}
GROUP_KEY = {"Тлумачення": "reading", "Транзити": "transits", TMO.TITLE: "month", TRT.TITLE: "retro",
             "Соляр": "solar", TYR.TITLE: "year",
             TPR.TITLE: "progressions", "Сумісність": "synastry",
             CHART_STEP: "details", TF.TITLE: "forecasts"}
OVERVIEW_LABEL = {"transits": "Дата й підсумок", "month": "Календар на 30 днів", "retro": TRT.OVERVIEW_LABEL,
                  "solar": "Рік і підсумок",
                  "year": TYR.OVERVIEW_LABEL, "progressions": TPR.OVERVIEW_LABEL,
                  "synastry": "Вибір пари й підсумок"}
SAVED_CALCS_LABEL = "Раніше пораховані"
# SUBPARTS_HINT («Підрозділи — у лівій панелі…») прибрано 17.12.2026 на прохання користувачки
SETTINGS_TITLE = "Налаштування"
# «Попередній перегляд» (перемикач безкоштовної версії) у налаштуваннях: поки прихований (рішення користувачки
# 17.12.2026); True — знову показати
SHOW_PREVIEW = False
SETTINGS_BUTTON = "Налаштування"
BACK_TO_FORM = "← До даних народження"
SYNASTRY_TILE_TABS = {"Бал сумісності": TSY.OVERVIEW_TITLE, "Зв'язків між планетами": TSY.ASPECTS_TITLE,
                      "Гармонійних / напружених": TSY.ASPECTS_TITLE, "З'єднань": TSY.ASPECTS_TITLE}
CHART_TABLES = ["Планети", "Куспіди домів", "Аспекти"]
TRANSITS_BUTTON = "Розрахувати транзити"
SOLAR_BUTTON = "Розрахувати соляр"
READ_MODES = ["Коротко", "Повністю"]
SHORT_LABEL = "Коротко"
SHORT_HELP = ("Коротке читання: у кожному пункті лишаються перше речення, головна думка (жирним) і практичний "
              "крок. «Повністю» — увесь текст. PDF завжди повний.")
# Пояснення систем домів на сторінці налаштувань
HOUSE_NOTES = {
    "Плацидус": "Найпоширеніша. Радимо, якщо не знаєте, що обрати.",
    "Кох": "Близька до Плацидуса, інакше ділить проміжні доми.",
    "Рівнодомна (Equal)": "Доми по 30° від асцендента. Працює на будь-якій широті.",
    "Цілі знаки (Whole Sign)": "Один знак — один дім. Найдавніша система, працює на будь-якій широті.",
    "Регіомонтан": "Середньовічна система, її часто беруть у хорарній астрології.",
    "Кампанус": "Ділить на рівні частини перший вертикал (коло через схід, зеніт і захід).",
}
# Налаштування (сторінка «Налаштування») і їхні типові значення; зберігаються в settings.json
STORAGE_BLOCKED = ("Ваш браузер зараз не дозволяє сайту зберігати дані (наприклад, у приватному режимі). Карти й "
                   "налаштування діятимуть, доки відкрита ця вкладка, а потім зникнуть.")
CFG_DEFAULTS = {"cfg_hs": list(nc.HOUSE_SYSTEMS)[0], "cfg_major": True, "cfg_theme": list(chart_style.THEMES)[0],
                "cfg_lang": list(chart_lang.LANGUAGES)[0], "cfg_short": False}
CFG_ALLOWED = {"cfg_hs": list(nc.HOUSE_SYSTEMS), "cfg_theme": list(chart_style.THEMES),
               "cfg_lang": list(chart_lang.LANGUAGES)}


# --- три окремі розрахунки: карта, транзити, соляр ---------------------------------------------------

# Скільки зазвичай триває розрахунок, с (18.12.2026): перший раз — ці оцінки (виміряно на комп'ютері користувачки),
# далі — скільки він тривав минулого разу на цьому сервері (спільне для всіх відвідувачів, cache_resource)
WAIT_GUESS = {"chart": 2, "transits": 4, "month": 3, "retro": 2, "year": 8, "progressions": 4, "solar": 3,
              "synastry": 3, "pdf": 8, "favorite": 4}


@st.cache_resource
def wait_times():
    return dict(WAIT_GUESS)


@contextlib.contextmanager
def waiting(kind, text):
    """Замість крутилки — смужка з оцінкою, скільки лишилося (cards.wait_html). Після розрахунку смужка зникає,
    а тривалість запам'ятовується для наступної оцінки."""
    times = wait_times()
    box = st.empty()
    box.html(cards.wait_html(text, times.get(kind, 3)))
    start = time_module.monotonic()
    try:
        yield
    finally:
        box.empty()
        spent = time_module.monotonic() - start
        if spent > .3:          # з кешу — миттєво, така «тривалість» оцінку не псує
            times[kind] = round(.5 * times.get(kind, spent) + .5 * spent, 2)


def compute_chart(name, dt_naive, city, res, hs_name, lang, theme, old_style, date, time, unknown=None):
    """Карта народження: положення, аспекти, коло. Транзити й соляр тут не рахуються.
    unknown — {"half", "at", "span"}: час народження невідомий (notime.py): три карти дня, показується лише спільне."""
    st.session_state.pop("notime_info", None)
    if unknown is not None:
        subject, info = notime.prepare(name, date, city, res, half=unknown["half"], at=unknown["at"],
                                       span=unknown.get("span"),
                                       house_system=nc.HOUSE_SYSTEMS[hs_name], lang=lang, theme=theme)
        notime.mark(subject, info)
        st.session_state["notime_info"] = info
        aspects = info["aspects"]
        svg = notime.wheel(subject, lang, theme)
    else:
        subject, aspects, svg = nc.build_chart_for_city(
            name, dt_naive, city, resolution=res, house_system=nc.HOUSE_SYSTEMS[hs_name], lang=lang, theme=theme)
    place_text = (places.place_label(city, city.get("display", "")) if not city.get("custom")
                  else city["name"] + (f", {places.country_name(city)}" if city.get("country") else ""))
    if city.get("custom"):
        place_text += f" (найближче місто: {city['near_name']}, {city['near_km']:.0f} км)"
    st.session_state["result"] = (subject, aspects, svg)
    st.session_state["wheel"] = (svg if unknown is not None      # лише коло — для показу на сторінці
                                 else nc.natal_wheel(subject, lang, theme))
    st.session_state["meta"] = {
        "name": name, "date_text": date.strftime("%d %b %Y" if EN else "%d.%m.%Y"),   # англ.: «13 Jul 1985» — однозначно
        "time_text": notime.time_value(unknown["half"], unknown["at"], unknown.get("span")) if unknown
        else time.strftime("%H:%M"),
        "no_time": notime.banner(st.session_state["notime_info"]) if unknown else "",
        "place": place_text, "coords": f"{city['lat']:.4f}, {city['lng']:.4f}",
        "tz_label": res.label, "offset_text": nc.fmt_offset(res.offset), "house_system": hs_name,
        "notes": [n for n in (res.note, old_style) if n],
    }
    st.session_state["birth_city"] = city
    st.session_state.pop("pdf", None)


def chart_id(subject, lang, theme):
    # карта без часу народження (notime.py) рахується на полудень, але це не та сама карта, що з часом 12:00
    unknown = notime.of(subject)
    hs = subject.houses_system_identifier + (f"·{notime.value_of(unknown)}" if unknown else "")
    return (subject.iso_formatted_utc_datetime, subject.lat, subject.lng, hs, lang, theme)


def chart_is_saved():
    """Відкрита карта є серед збережених (її могли видалити в налаштуваннях, поки вона відкрита) —
    лише тоді розрахунки для неї зберігаються, інакше в «Збережених розрахунках» з'являлися б «сироти»."""
    entry = st.session_state.get("chart_entry")
    return bool(entry) and any(history.label(e) == entry for e in history.load())


def compute_transits(subject, day, lang, theme, save=True):
    """Транзити на дату й таймлайн на 12 місяців — окремо від карти; рахуються самі, щойно відкрили крок.
    save=False — автоматичний розрахунок на сьогодні: у «Раніше пораховані» не потрапляє (він і так рахується сам)."""
    st.session_state["transits"] = (en_transits if EN else X_TRANSITS if LX else transits).transits_reading(
        subject, day, lang=lang, theme=theme)
    if save and chart_is_saved():                               # «Олена — транзити на 23.11.2026» — у збережені розрахунки
        calcs.add({"kind": "transits", "chart": st.session_state["chart_entry"],
                   "name": st.session_state.get("meta", {}).get("name", ""), "day": day.isoformat()})
    st.session_state["transits_key"] = chart_id(subject, lang, theme) + (day,)
    st.session_state.pop("pdf", None)          # PDF містить транзити — його треба сформувати знову


def compute_month(subject, day, lang, theme, save=False):
    """«Ваш місяць» — календар на 30 днів від обраної дати (окремий блок маршруту, 06.12.2026).
    save — у «Раніше пораховані» (18.12.2026), як транзити: лише за кнопкою чи дату, обрану на цій сторінці."""
    # англійською — en_month (22.12.2026): ті самі події, тексти texts_month_en
    # іспанською — es_month (28.12.2026), так само
    st.session_state["month"] = (en_month if EN else X_MONTH if LX else month).month_reading(subject, day)
    st.session_state["month_key"] = chart_id(subject, lang, theme) + (day,)
    if save and chart_is_saved():
        calcs.add({"kind": "month", "chart": st.session_state["chart_entry"],
                   "name": st.session_state.get("meta", {}).get("name", ""), "day": day.isoformat()})
    st.session_state.pop("pdf", None)          # PDF містить «Ваш місяць» (18.12.2026)


def compute_year(subject, day, city, lang, theme, save=True):
    """«Рік по місяцях» — соляр і транзити разом (06.12.2026): рахує все сам, окремо транзити й соляр не потрібні.
    save=False — як у compute_transits."""
    yr = (en_year if EN else X_YEAR if LX else year).year_reading(subject, day, city=city)   # англ. — з 22.12.2026, ісп. — з 28.12.2026
    st.session_state["year"] = yr
    st.session_state["year_key"] = chart_id(subject, lang, theme) + (day, city["lat"], city["lng"])
    if save and chart_is_saved():                               # «Олена — рік по місяцях 2026–2027» — у збережені розрахунки
        calcs.add({"kind": "year", "chart": st.session_state["chart_entry"],
                   "name": st.session_state.get("meta", {}).get("name", ""), "day": day.isoformat(),
                   "years": f"{yr['start'].year}–{yr['end'].year}", "place": yr["place"],
                   "other": f"{city['lat']:.4f},{city['lng']:.4f}",
                   "city": {k: city.get(k) for k in ("display", "name", "lat", "lng")}})
    st.session_state.pop("pdf", None)


def compute_progressions(subject, day, lang, theme):
    """«Прогресії» (07.12.2026): прогресивний Місяць і зміни знаків на дату — окремо, за кнопкою свого кроку."""
    st.session_state["progressions"] = (en_progressions if EN else X_PROGRESSIONS if LX else progressions).progressions_reading(
        subject, day, lang=lang, theme=theme)     # англ. — з 22.12.2026, ісп. — з 28.12.2026
    st.session_state["progressions_key"] = chart_id(subject, lang, theme) + (day,)
    st.session_state.pop("pdf", None)          # PDF містить прогресії — його треба сформувати знову


def compute_solar(subject, day, city, lang, theme):
    """Соляр на рік, у який припадає дата, — окремо від карти, за кнопкою у вкладці «Соляр»."""
    if notime.of(subject) is not None:     # без часу народження соляр не порахувати (TN.SOLAR_LOCKED)
        return
    st.session_state["solar"] = (en_solar if EN else X_SOLAR if LX else solar).solar_reading(subject, day, city=city, lang=lang,
                                                                          theme=theme)   # англ. — з 22.12.2026
    st.session_state["solar_key"] = chart_id(subject, lang, theme) + (day, city["lat"], city["lng"])
    # місто — щоб «Обране» могло порахувати той самий соляр знову (06.12.2026)
    st.session_state["solar_city"] = {k: city.get(k) for k in ("display", "name", "lat", "lng")}
    st.session_state.pop("pdf", None)


def compute_synastry(subject, entry, other_name, lang, theme):
    """Сумісність з іншою збереженою картою — за кнопкою у вкладці «Сумісність». Карту іншої людини будуємо
    в тій самій системі домів, що й вашу."""
    other = synastry.subject_from_entry(entry, house_system=subject.houses_system_identifier)
    if ES or FR:            # іспанською (28.12.2026) і французькою (02.01.2027): ім'я карти або «esta persona»
        st.session_state["synastry"] = (es_synastry if ES else fr_synastry).synastry_reading(
            subject, other, other_name, person=None if entry["name"] == NO_NAME else entry["name"], lang=lang,
            theme=theme)
    elif EN:                # англійською (22.12.2026): ім'я не відмінюється — у текстах просто ім'я карти
        st.session_state["synastry"] = en_synastry.synastry_reading(
            subject, other, other_name, person=None if entry["name"] == NO_NAME else entry["name"], lang=lang,
            theme=theme)
    else:
        st.session_state["synastry"] = synastry.synastry_reading(subject, other, other_name, lang=lang, theme=theme,
                                                                 other_gen=name_cases.gen_for(entry) or None)
    if chart_is_saved():                               # «Олена і Василь — сумісність» — у збережені розрахунки
        calcs.add({"kind": "synastry", "chart": st.session_state["chart_entry"],
                   "name": st.session_state.get("meta", {}).get("name", ""), "other": history.label(entry),
                   "other_name": other_name})
    st.session_state["synastry_key"] = chart_id(subject, lang, theme) + (history.label(entry),)
    st.session_state.pop("pdf", None)


def city_labels(matches, query=""):
    """«Київ, Україна (50.45, 30.52)» — назва так, як її ввели кирилицею, і країна українською."""
    return [f"{places.city_name(c, query)}, {places.country_name(c)} ({c['lat']:.2f}, {c['lng']:.2f})"
            for c in matches]


def apply_history(entries):
    """Вибрали раніше введений запис — заповнюємо ним поля (до того, як вони намалюються)."""
    picked = st.session_state.get("history_pick")
    entry = next((e for e in entries if history.label(e) == picked), None)
    if entry is not None:
        fill_fields(entry)


def chart_names(entries):
    """Короткі назви для перемикача карт: ім'я; якщо імена збігаються — ще й дата; якщо й дата — ще й місце."""
    def with_date(e):
        return f"{e['name']} · {'.'.join(reversed(e['date'].split('-')))}"
    names = [e["name"] for e in entries]
    dated = [with_date(e) for e in entries]
    out = {}
    for e, d in zip(entries, dated):
        if names.count(e["name"]) == 1:
            out[history.label(e)] = e["name"]
        elif dated.count(d) == 1:
            out[history.label(e)] = d
        else:
            out[history.label(e)] = history.label(e)
    return out


def switch_chart(entries):
    """Клік на іншу карту в перемикачі: заповнюємо поля її даними й одразу будуємо її (без кнопки)."""
    picked = st.session_state.get("chart_pick")
    entry = next((e for e in entries if history.label(e) == picked), None)
    if entry is None or picked == st.session_state.get("chart_entry"):
        return
    fill_fields(entry)
    st.session_state["auto_build"] = True


def fill_fields(entry):
    """Поля форми — з запису історії."""
    st.session_state.update({
        "in_name": "" if entry["name"] == NO_NAME else entry["name"], "in_date": dt.date.fromisoformat(entry["date"]),
        "in_time": None if notime.is_unknown(entry["time"]) else dt.time.fromisoformat(entry["time"]),
        "in_notime": notime.is_unknown(entry["time"]),
        "in_place_mode": entry["place_mode"],
        "in_query": entry["query"], "in_coords": entry["coords"], "in_label": entry["place_label"]})
    if entry["place_mode"] == "Місто з бази" and entry["city_label"] in city_labels(nc.search_cities(entry["query"]),
                                                                                 entry["query"]):
        st.session_state["in_city"] = entry["city_label"]
    else:
        st.session_state.pop("in_city", None)
    # пояс — теж із запису (або автоматичний): пояс попередньої карти не має перейти до цієї людини.
    # Застосовується у формі: зона залежить від міста, а повторена година — від дати й часу.
    st.session_state["tz_restore"] = nc.clean_tz(entry.get(history.TIME))
    unknown = notime.parse(entry["time"])              # «до 13:20» / «після 13:20» — вибір половини дня
    st.session_state["in_half"] = (unknown or {}).get("half") or "unknown"
    span = (unknown or {}).get("span")                 # «між 06:00 і 11:59» — приблизний час (10.12.2026)
    preset = next((k for k, v in notime.PRESETS.items() if v == span), None)
    st.session_state["in_range"] = preset or ("custom" if span else "day")
    if span and not preset:
        st.session_state["in_range_from"], st.session_state["in_range_to"] = span


def form_fields():
    """Значення всіх полів форми (ключі in_…), разом із ручним часовим поясом."""
    return {k: v for k, v in st.session_state.items() if isinstance(k, str) and k.startswith("in_")}


def reset_fields(values):
    """Поля форми — рівно values: нічого від іншої людини (уточнення міста, ручний пояс) не лишається."""
    for key in form_fields():
        if key not in values:
            st.session_state.pop(key, None)
    st.session_state.update(values)
    st.session_state["history_pick"] = ""
    st.session_state.pop("tz_restore", None)


def start_new_chart():
    """«Побудувати нову карту»: відкладаємо відкриту карту цілою і показуємо порожню форму. Історія, розрахунки
    й налаштування не змінюються."""
    state = st.session_state
    state.pop("home_page", None)
    st.query_params.pop(HOME_PARAM, None)
    if "result" not in state:
        return
    previous = {k: state[k] for k in CHART_STATE if k in state}
    # саме ті поля, з якими карту побудовано (у «Змінити дані» могли бути незавершені правки)
    previous["fields"] = dict(state.get("built_fields") or form_fields())
    previous["step"] = state.get("last_step", FIRST_STEP)
    previous["cfg"] = {k: state[k] for k in CFG_DEFAULTS}
    previous["param"] = st.query_params.get(CHART_PARAM, "")
    for key in (*CHART_STATE, "shown_view", "name_prompt", "auto_build", "recompute_transits",
                "recompute_synastry", "recompute_year", "skip_saving"):
        state.pop(key, None)
    reset_fields(BLANK)
    state["previous_chart"] = previous
    state["previous_id"] = previous["param"] or NEW_NO_PREVIOUS
    state["new_chart"] = True
    state["form_top"] = True
    state["view"] = "form"
    st.query_params.pop(CHART_PARAM, None)
    st.query_params[NEW_PARAM] = state["previous_id"]
    st.query_params[VIEW_PARAM] = previous["step"]          # куди повернутися, якщо сторінку оновлять


def finish_new_chart():
    """Форма нової карти більше не потрібна: карту побудовано або користувач повернувся."""
    for key in ("new_chart", "previous_chart", "previous_id", "skip_saving", "form_top", "home_page"):
        st.session_state.pop(key, None)
    st.query_params.pop(NEW_PARAM, None)
    st.query_params.pop(HOME_PARAM, None)


def go_home():
    """Клік на назву сайту (09.12.2026): головна сторінка «Карта неба в мить вашого народження». Відкрита карта
    не губиться — її відкладено, як для «Побудувати нової карти», і над формою є «Повернутися до попередньої карти»."""
    if "result" in st.session_state:
        start_new_chart()
    st.session_state["home_page"] = True
    st.session_state["view"] = "form"
    st.query_params.pop(site_menu.CALC_PARAM, None)        # зі сторінки калькулятора — уже не вона після F5
    if st.query_params.get(VIEW_PARAM) == site_menu.CALC_VIEW:
        st.query_params.pop(VIEW_PARAM, None)
    if st.session_state.get("new_chart"):         # F5 на цій сторінці — знову головна, а не «Нова карта»
        st.query_params[HOME_PARAM] = "1"


def open_calc(slug):
    """Пункт списку «Калькулятори й календарі» (15.12.2026): сторінка сайту відкривається на місці кроку, а шапка,
    небо, ліва панель і «Небо сьогодні» лишаються. Відкрита карта нікуди не дівається — крок маршруту поруч."""
    st.session_state["calc_page"] = slug
    st.session_state["view"] = site_menu.CALC_VIEW


def draw_calc():
    """Сторінка калькулятора чи календаря у вікні st.iframe (st.html вирізає <iframe>); висоту вікна під вміст
    підганяє site_menu.CALC_SCRIPT — сторінка того самого сайту, тож її розмір видно."""
    url = site_menu.calc_frame_url(st.session_state.get("calc_page", site_menu.HOME_SLUG))
    if url:
        st.container(key="nc_calc_frame").iframe(url, height=site_menu.FRAME_START_HEIGHT, alt=site_menu.SECTION_SITE)


def back_to_previous():
    """Повернення до попередньої карти без введення даних: відкладена карта, а після F5 — збережений запис."""
    state = st.session_state
    previous = state.get("previous_chart")
    if previous is not None:
        state.update({k: previous[k] for k in CHART_STATE if k in previous})
        reset_fields(previous["fields"])
        state["view"] = previous["step"]
        if any(state[k] != previous["cfg"][k] for k in CFG_DEFAULTS):     # налаштування змінили, поки була форма
            state["auto_build"] = True
        if previous["param"]:
            st.query_params[CHART_PARAM] = previous["param"]
    else:
        entry = history.find_by_id(state.get("previous_id", ""))
        if entry is None:
            return
        reset_fields({**DEFAULTS, **TZ_DEFAULTS})
        fill_fields(entry)
        state["auto_build"] = True
        state["view"] = st.query_params.get(VIEW_PARAM, FIRST_STEP)
    finish_new_chart()


def tz_fields(tz):
    """Поля поясу у формі за збереженим поясом (clean_tz); зону й повторену годину форма ставить сама."""
    fields = dict(TZ_DEFAULTS)
    if "zone" in tz:
        fields["in_tz_mode"] = TZ_MODES[1]
    elif "offset" in tz:
        hours, minutes = divmod(abs(tz["offset"]), 60)
        fields.update({"in_tz_mode": TZ_MODES[2], "in_tz_sign": TZ_SIGNS[0 if tz["offset"] >= 0 else 1],
                       "in_tz_hours": hours, "in_tz_minutes": minutes})
    return fields


def is_saved(label):
    return bool(label) and any(history.label(e) == label for e in history.load())


def previous_label():
    """Підпис попередньої карти («Марія · 15.03.1990 08:00 · Львів»), поки відкрито форму нової; інакше None."""
    previous = st.session_state.get("previous_chart")
    if previous is not None:
        return previous.get("chart_entry")
    entry = history.find_by_id(st.session_state.get("previous_id", ""))
    return history.label(entry) if entry else None


def previous_unsaved():
    """Попередня карта є лише у відкритій сторінці (її видалили зі збережених або її витіснила межа)."""
    return st.session_state.get("previous_chart") is not None and not is_saved(previous_label())


def save_previous():
    entry = st.session_state["previous_chart"].get("chart_data")
    if entry:
        history.add(entry)


def limit_text(dropped, when):
    return (f"Можна зберегти до {history.LIMIT} карт. Коли ви {when}, зі списку зникне найдавніша: "
            + ", ".join(f"«{history.label(e)}»" for e in dropped) + ".")


def draw_previous():
    """Над формою нової карти (і в налаштуваннях, відкритих із неї): що з попередньою картою і як повернутися."""
    label = previous_label()
    if not label:
        return
    with st.container(key="nc_previous"):
        unsaved = previous_unsaved()
        if unsaved:
            st.warning(f"Попередньої карти «{label}» немає серед збережених. Поки ви не збережете її, вона є лише "
                       "на цій відкритій сторінці: після оновлення сторінки чи зміни теми вона зникне.")
        else:
            st.caption(f"Попередня карта «{label}» збережена. Нова карта її не змінить.")
        row = st.container(horizontal=True, gap="small")
        row.button(BACK_TO_CHART, key="back_to_chart", icon=":material/arrow_back:", on_click=back_to_previous)
        data = st.session_state["previous_chart"].get("chart_data") if unsaved else None
        if data:
            row.button(SAVE_PREVIOUS, key="save_previous", type="primary", icon=":material/save:",
                       on_click=save_previous)
            dropped = history.would_drop(data)
            if dropped:
                st.caption(limit_text(dropped, "збережете попередню карту"))


def settle_entry(entry, city_options):
    """Нова карта й збережений запис з таким самим підписом: (запис для збереження, чим вони різняться або "").
    Карти й розрахунки розрізняються за підписом, а уточнення міста в ньому немає. Тому нова карта для іншого
    міста з тією самою назвою замінила б попередню. Те саме місце — це той самий запис."""
    same = next((e for e in history.load() if history.label(e) == history.label(entry)), None)
    if same is None:
        return entry, ""
    if same["place_mode"] != entry["place_mode"]:
        return entry, "для іншого місця"
    if entry["place_mode"] == "Місто з бази":
        # застарілий підпис міста (його вже немає серед варіантів) порівняти неможливо
        if same["city_label"] in city_options and same["city_label"] != entry["city_label"]:
            return entry, "для іншого місця"
    else:
        try:
            if nc.parse_coordinates(same["coords"]) != nc.parse_coordinates(entry["coords"]):
                return entry, "для іншого місця"
        except ValueError:
            return entry, "для іншого місця"
    if nc.clean_tz(same.get(history.TIME)) != entry[history.TIME]:       # інший пояс — теж інша карта
        return entry, "з іншим часовим поясом"
    return {**same, "city_label": entry["city_label"]}, ""


def current(name, key):
    """Пораховане раніше, якщо воно для тих самих даних; інакше None."""
    return st.session_state.get(name) if st.session_state.get(name + "_key") == key else None


def blocked_form(missing):
    """Порожня форма: чого бракує, неактивна кнопка — замість помилок; далі сторінка не малюється."""
    st.info("Щоб побудувати карту, заповніть: " + ", ".join(missing) + ".")
    (build_slot if build_slot is not None else st).button("Побудувати карту", type="primary", disabled=True,
                                                          key="build_blocked")
    st.caption(cards.START_HINT)
    st.stop()


def auto_saves(auto, kind):
    """Чи класти розрахунок у «Раніше пораховані». Кроки з датою рахуються самі, щойно їх відкрили (регрешн
    09.12.2026). Зберігаємо лише те, що людина обрала сама: кнопка або змінені на цій сторінці дата чи місто
    (picked — on_change полів). Інакше кожен візит додавав би запис, а дата, що лишилася від іншої карти,
    з'являлася б серед розрахунків цієї."""
    return not auto or bool(st.session_state.pop(f"picked_{kind}", False))


def mark_picked(kind):
    st.session_state[f"picked_{kind}"] = True


# Одна дата для всіх прогнозів (09.12.2026): змінили дату на одному кроці — та сама стоїть і на інших
# (транзити, «Ваш місяць», ретроградність, соляр, рік, прогресії), щоб не вводити її шість разів.
DAY_KEYS = ("transit_day", "month_day", "retro_day", "solar_day", "year_day", "progressions_day")
SHARED_DAY_NOTE = "Дата спільна для всіх прогнозів: змінили її тут — вона зміниться й на інших кроках."
DAY_LIMITS = {"month_day": MAX_DAY - dt.timedelta(days=60), "retro_day": MAX_DAY - dt.timedelta(days=RETRO_TAIL)}


def share_day(day, source=None):
    """Ставить дату на всі кроки прогнозів (у межах кожного поля)."""
    if not isinstance(day, dt.date):
        return
    for key in DAY_KEYS:
        if key != source:
            st.session_state[key] = min(max(day, MIN_DAY), DAY_LIMITS.get(key, MAX_DAY))


def day_changed(key, kind=None):
    if kind:
        mark_picked(kind)
    share_day(st.session_state.get(key), key)


@st.dialog(GLOSSARY_TITLE, width="large")
def show_glossary():
    """Увесь словник у вікні поверх сторінки (кнопка «Словник» у шапці й у лівій панелі)."""
    st.caption("Короткі пояснення слів, що трапляються в тлумаченні. У текстах ці слова підкреслено пунктиром: "
               "наведіть на них курсор або торкніться.")
    query = st.text_input(GLOSSARY_SEARCH, key="glossary_q", placeholder=GLOSSARY_SEARCH_HINT,
                          icon=":material/search:")
    page = glossary.glossary_markdown(query)
    if page:
        st.markdown(page)
    else:
        st.caption(GLOSSARY_NOTHING.format(q=query.strip()))


@st.dialog(site_menu.ABOUT_TITLE, width="large")
def show_about():
    """«Про сайт і довідка» (пункт меню, 09.12.2026): що це за сайт, де що на сторінці, як читати, де дані."""
    st.markdown(site_menu.ABOUT_MD)
    # «Контакти» — таким самим заголовком, як інші розділи довідки (17.12.2026)
    contact = LEGAL.contact_md()
    st.markdown("#### Контакти\n\n" + (contact.split("** ", 1)[-1] if contact.startswith("**") else contact))
    st.caption(TC.DISCLAIMER)


@st.dialog(legal.PRIVACY_TITLE, width="large")
def show_privacy():
    """Політика конфіденційності (пункт меню, 11.12.2026)."""
    st.markdown(LEGAL.privacy_md())


@st.dialog(legal.TERMS_TITLE, width="large")
def show_terms():
    """Умови користування (пункт меню, 11.12.2026)."""
    st.markdown(LEGAL.terms_md())


def name_current_chart():
    """«Зберегти ім'я» для карти без імені: оновлюємо запис в історії й перебудовуємо карту з цим ім'ям
    (ім'я є в повній карті SVG і в PDF). Порядок у «Ваших картах» не змінюється."""
    new = st.session_state.get("name_prompt", "").strip()
    current_label = st.session_state.get("chart_entry")
    if not new or not current_label:
        return
    saved = history.update(current_label, name=new)
    if saved is None:
        return
    calcs.relabel(current_label, history.label(saved), new)    # збережені розрахунки — за картою (26.11.2026)
    favorites.relabel(current_label, history.label(saved), new)    # і обране (06.12.2026)
    st.session_state["in_name"] = new
    st.session_state["chart_entry"] = history.label(saved)
    st.session_state["auto_build"] = True
    st.session_state["name_saved_now"] = True
    st.session_state.pop("name_prompt", None)
    st.session_state.pop("pdf", None)


def pick_route():
    """Вибір кроку в рядку-списку на телефоні."""
    if st.session_state.get("route_pick"):
        go(st.session_state["route_pick"])


def go(view):
    """Перехід на інший крок маршруту (або на сторінку налаштувань)."""
    st.session_state["view"] = view


def setting_changed():
    """Змінили налаштування: зберігаємо у файл; якщо карта вже є — перебудовуємо її з новими налаштуваннями."""
    settings.save({k: st.session_state[k] for k in CFG_DEFAULTS})
    if "result" in st.session_state:
        st.session_state["auto_build"] = True


def short_default_changed():
    settings.save({k: st.session_state[k] for k in CFG_DEFAULTS})
    st.session_state["read_mode"] = READ_MODES[0] if st.session_state["cfg_short"] else READ_MODES[1]


def read_mode_changed():
    if st.session_state.get("read_mode") is None:          # повторний клік знімає вибір — лишаємо попередній
        st.session_state["read_mode"] = st.session_state.get("read_mode_last", READ_MODES[1])
    st.session_state["read_mode_last"] = st.session_state["read_mode"]


def forget_picks():
    """Вибори, що вказували на видалені карти, більше не дійсні."""
    for key in ("synastry_pick", "history_pick", "clear_sure", "chart_pick"):
        st.session_state.pop(key, None)


def delete_chart(label):
    history.remove(label)
    calcs.remove_for_chart(label)          # розрахунки цієї карти теж більше не потрібні
    favorites.remove_for_chart(label)      # і її обране (06.12.2026)
    forget_picks()


def delete_calc(eid):
    calcs.remove(eid)


def clear_calcs():
    calcs.clear()
    st.session_state.pop("calc_clear_sure", None)


def clear_charts():
    history.clear()
    calcs.clear()          # розрахунки видалених карт більше нікуди не ведуть (26.11.2026)
    favorites.clear()      # і обране (06.12.2026)
    forget_picks()


def cols(spec, **kwargs):
    """Колонки форми. У вузькій лівій панелі (після побудови) поля йдуть одне під одним."""
    if compact:
        return [st.container() for _ in spec]
    return st.columns(spec, **kwargs)


def draw_settings(past):
    """Окрема сторінка налаштувань: усе, що діє для всіх карт. Часовий пояс конкретної карти — у формі даних."""
    if new_chart:
        draw_previous()
    st.html(cards.step_head_html(SETTINGS_TITLE, kicker="Зберігаються самі · діють для всіх ваших карт"))
    with st.container(key="nc_set_calc"):
        st.html('<p class="nc-set-title">Розрахунок</p>')
        with st.container(key="nc_houses"):        # варіанти — великими картками (CSS у cards.ROUTE_CSS)
            st.radio("Система домів", list(nc.HOUSE_SYSTEMS), key="cfg_hs", on_change=setting_changed,
                     captions=[HOUSE_NOTES.get(h, "") for h in nc.HOUSE_SYSTEMS])
        st.caption("Аспекти: з'єднання, секстиль, квадрат, тригон і опозиція — п'ять основних. Окремо показано "
                   "мінорні: квінтиль і напівсекстиль з орбісом до 1,5°. Усі аспекти рахує бібліотека розрахунку.")
    with st.container(key="nc_set_wheel"):
        st.html('<p class="nc-set-title">Колесо карти</p>')
        with st.container(key="nc_wheel_colors"):  # картки з маленькою палітрою кожного варіанта
            st.radio("Кольори колеса", list(chart_style.THEMES), format_func=chart_style.THEMES.get, key="cfg_theme",
                     horizontal=True, on_change=setting_changed)
        if LANG == "uk":    # англійською й іспанською підписи на колі — мовою сторінки
            st.radio("Мова підписів на колі", list(chart_lang.LANGUAGES), format_func=chart_lang.LANGUAGES.get,
                     key="cfg_lang", horizontal=True, on_change=setting_changed,
                     help="Тексти тлумачення поки лише українською.")
    with st.container(key="nc_set_reading"):
        st.html('<p class="nc-set-title">Читання</p>')
        st.toggle("Відкривати коротку версію тлумачення", key="cfg_short", on_change=short_default_changed,
                  help=SHORT_HELP)
    with st.container(key="nc_set_saved"):
        st.html('<p class="nc-set-title">Збережені карти</p><p class="nc-set-note">Зберігаються лише на цьому '
                'пристрої. Видалену карту повернути можна, лише ввівши дані знову.</p>')
        if not store.available():
            st.warning(STORAGE_BLOCKED)
        if not past:
            st.caption("Поки немає жодної збереженої карти: карта зберігається, щойно ви її побудуєте.")
        for entry in past:
            label = history.label(entry)
            row = st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute")
            row.markdown(label)
            with row.popover("Видалити", width="content"):
                st.caption("Карта зникне зі списків «Ваші карти», «Раніше введені» й «Сумісність з».")
                st.button("Так, видалити цю карту", key=f"del_{history.entry_id(entry)}", type="primary",
                          on_click=delete_chart, args=(label,))
        if len(past) > 1:
            sure = st.checkbox(CLEAR_SURE, key="clear_sure", help=f"Усього збережено карт: {len(past)}.")
            st.button(CLEAR_LABEL, type="secondary", key="clear_confirm", disabled=not sure, on_click=clear_charts)
    with st.container(key="nc_set_calcs"):
        st.html('<p class="nc-set-title">Збережені розрахунки</p><p class="nc-set-note">Транзити, рік по місяцях '
                'і сумісність, які ви рахували. Відкрити знову — на сторінці «Транзити», «Рік по місяцях» чи '
                '«Сумісність» («Раніше пораховані»).</p>')
        saved = calcs.load()
        if not saved:
            st.caption("Поки немає жодного: розрахунок зберігається, щойно ви його зробите.")
        for entry in saved:
            row = st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute")
            row.markdown(calcs.label(entry))
            with row.popover("Видалити", width="content"):
                st.button("Так, видалити цей розрахунок", key=f"delcalc_{calcs.entry_id(entry)}", type="primary",
                          on_click=delete_calc, args=(calcs.entry_id(entry),))
        if len(saved) > 1:
            sure = st.checkbox("Видалити всі збережені розрахунки", key="calc_clear_sure")
            st.button("Так, видалити всі розрахунки", key="calc_clear_confirm", disabled=not sure,
                      on_click=clear_calcs)
    if not SHOW_PREVIEW:          # блок прихований (17.12.2026), але перемикач лишається — на ньому тримаються тести
        st.html("<style>.st-key-nc_set_preview { display: none !important; }</style>")
    with st.container(key="nc_set_preview"):
        st.html('<p class="nc-set-title">Попередній перегляд</p><p class="nc-set-note">Як сторінку побачить '
                'відвідувач без оплати (поки оплати немає).</p>')
        st.toggle(TA.MODE_LABEL, key="free_mode", help=TA.MODE_HELP)
    st.caption("Розрахунок положень: Swiss Ephemeris (через Kerykeion). Міста й часові пояси — офлайн, без "
               "інтернету. Часовий пояс конкретної карти змінюється в даних народження, а не тут.")
    if not compact:
        st.button(BACK_TO_FORM, on_click=go, args=("form",))


def numbered(labels):
    """«01  Портрет карти»… — порядок читання видно просто в маршруті."""
    return [f"{n:02d}  {label}" for n, label in enumerate(labels, 1)]


def show_section_tabs(sections, before=()):
    """Розділи транзитів, соляра, сумісності — вкладки (один рівень: верхніх вкладок більше немає).
    before — додаткові вкладки попереду: пари (назва, функція, що малює вміст)."""
    labels = [label for label, _ in before] + [f"{TA.LOCK_ICON} {s['title']}" if s.get("locked") else s["title"]
                                              for s in sections]
    tabs = st.tabs(labels)
    for tab, (_, draw) in zip(tabs, before):
        with tab:
            draw()
    for tab, section in zip(tabs[len(before):], sections):
        with tab:
            st.markdown(f'<div class="nc-panel">{cards.section_body_html(section)}</div>', unsafe_allow_html=True)


def show_wheel(svg_text, caption=None):
    """Колесо — картинкою на всю доступну ширину (до 720 px): на телефоні не дрібніє й не лишає порожнечі."""
    st.html(cards.wheel_html(report._fit_svg(svg_text)))
    if caption:
        st.caption(caption)


def show_timeline(label, svg_text):
    st.caption(TT_EN.TIMELINE_NOTE if EN else TT_X.TIMELINE_NOTE if LX else TIMELINE_NOTE)
    page, height = cards.timeline_frame(label, svg_text, dark=dark)
    if page and (EN or LX):         # рамка — окрема сторінка: коментарі CSS (українською) прибираємо, решту перекладаємо
        page = i18n.tr(i18n.strip_comments(page), html_mode=True, where="timeline")
    if page:
        st.iframe(page, height=height)
    else:
        st.info(TT_EN.TIMELINE_EMPTY if EN else TT_X.TIMELINE_EMPTY if LX else "За ці 12 місяців аспектів до вашої карти немає.")


def table_height(df):
    """Висота таблиці без прокрутки: усі рядки видно одразу."""
    return 35 * (len(df) + 1) + 3


# --- сторінка ----------------------------------------------------------------------------------

st.set_page_config(page_title=f"{brand.BRAND_NAME} — {brand.BRAND_TAGLINE}", page_icon="✨", layout="wide", initial_sidebar_state="collapsed")
st.html(cards.PAGE_CSS)
st.html(cards.ROUTE_CSS)
st.html(cards.START_CSS)
st.html(cards.TABLE_CSS)
st.html(cards.OPENING_CSS)
# Відкриваємо карту з адреси (F5, посилання, зміна теми): напис «Відкриваю вашу карту…» — одразу, ще до того, як
# порахується бічна панель «Небо сьогодні» (кілька секунд); раніше весь цей час було видно лише зоряне тло
# (регрешн 09.12.2026). Сам напис ставиться нижче на місце форми; цей — лише поки сторінка ще порожня.
early_opening = None
if ("result" not in st.session_state and not st.session_state.get("restore_done")
        and st.query_params.get(CHART_PARAM) and not st.query_params.get(NEW_PARAM)):
    early_opening = st.empty()
    early_opening.html(cards.OPENING_HTML.replace('class="nc-opening"', 'class="nc-opening nc-opening-early"'))
st.html(cards.THOUGHT_CSS)
st.html(cards.GROUPS_CSS)
st.html(cards.FAV_CSS)          # зірочка «Обраного» й список у лівій панелі (06.12.2026)
st.html(cards.SEARCH_CSS)       # сторінка пошуку
st.html(cards.TOC_CSS)          # зміст угорі кроку й сторінка «Прогнози» (10.12.2026)
# Тема сайту: світла чи темна (site_theme). Обрана — в адресі сторінки; браузер має знати її для Streamlit.
site = site_theme.choice(st.query_params)
dark = site == "dark"
st.html(site_theme.DARK_CSS if dark else site_theme.LIGHT_CSS)
st.html(sky_panel.PANEL_CSS + (sky_panel.PANEL_DARK_CSS if dark else ""))     # арка й картки бічної панелі
st.html(site_theme.sync_script(site), unsafe_allow_javascript=True)
st.html(cards.TERM_SCRIPT, unsafe_allow_javascript=True)     # пояснення термінів — і при торканні на телефоні
if LANG in ("uk", "es", "fr"):      # календар вибору дати мовою сторінки (англійською Streamlit і так англійський)
    st.html(cards.CAL_SCRIPT if LANG == "uk" else cards.CAL_SCRIPT_FR if FR else cards.CAL_SCRIPT_ES, unsafe_allow_javascript=True)
# …і з усіма роками, дозволеними в цьому полі (у Streamlit — лише 20 навколо обраного)
st.html(cards.YEARS_CSS)
st.html(cards.years_script(CAL_YEARS) + cards.PASTE_SCRIPT, unsafe_allow_javascript=True)
# Дані відвідувача (карти, розрахунки, «Обране», налаштування). На сайті (NATAL_STORAGE=browser) вони лежать у
# браузері самої людини: поки їх не прочитано, далі сторінку не малюємо, інакше «Ваші карти» мигнули б порожніми.
if not store.sync("top"):
    st.stop()
# Бічна панель (стрілка » угорі ліворуч) — «Небо сьогодні»: фаза Місяця, знаки, ваш день, календар Місяця
# (sky_today) і календар ретроградності. «Думка дня» — плаваюча зірка вгорі праворуч (sky_today.thought_html).
if "result" in st.session_state and st.session_state.get("notime_info"):
    # дані «без часу» прив'язані до карти в пам'яті notime; після оновлення модуля їх треба відновити
    notime.mark(st.session_state["result"][0], st.session_state["notime_info"])
natal_now = st.session_state["result"][0] if "result" in st.session_state else None
TMX = TMO_EN if EN else TMO_X if LX else TMO   # тексти «Вашого місяця» (англ. — з 22.12, ісп. — з 28.12.2026)
TRX = TRT_EN if EN else TRT_X if LX else TRT   # тексти «Календаря ретроградності» (англ. — з 22.12, ісп. — з 28.12.2026)
RT_LANG = LANG if LX else EN      # мова для retro.page / sidebar: False, True, "es" або "fr"
with st.sidebar:
    sky_blocks = []
    try:                               # арка й дата найближчої фази — прикраса: без них панель теж працює
        sky_top, moon_next = sky_today.hero(), sky_today.moon_teaser()
    except Exception:
        sky_top, moon_next = "", "найближчі фази"
    for kind, title, sub, make, note in (
            ("sky", SKY_TODAY_TITLE, "Місяць, Сонце й планети",
             lambda: sky_today.panel_markdown(natal=natal_now, show_date=not sky_top), None),
            ("day", YOUR_DAY_TITLE, "головний транзит до вашої карти" if natal_now is not None
             else "з’явиться, коли побудуєте карту", lambda: sky_today.your_day_markdown(natal_now, en=LANG if LX else EN), None),
            ("moon", MOON_CAL_TITLE, moon_next, lambda: sky_today.moon_calendar_markdown(natal=natal_now),
             sky_today.MOON_NOTE),
            ("retro", RETRO_CAL_TITLE, TRX.SIDEBAR_SUB, lambda: retro.sidebar(natal=natal_now, en=RT_LANG), TRX.NOTE)):
        if (EN and kind in EN_HIDDEN_SKY) or (ES and kind in ES_HIDDEN_SKY) or (FR and kind in FR_HIDDEN_SKY):      # ще не перекладено — не показуємо
            continue
        try:
            body = sky_today.md_html(make())
            if kind == "retro":            # у панелі — лише ретроградні зараз; решта — на окремому кроці
                body += "<p>" + (cards.links_html(html.escape(TRX.MORE, quote=False),
                                                  [{"text": TRX.MORE_LINK, "step": TRX.TITLE, "key": None}])
                                 if natal_now is not None else html.escape(TRX.MORE_NO_CHART, quote=False)) + "</p>"
            if kind == "moon":             # місячний календар на рік — сторінка сайту (лише через server.py)
                body += site_menu.moon_page_html()
        except Exception:              # довідка на сьогодні не має ламати сторінку
            body = "<p>Не вдалося порахувати цей блок.</p>"
        sky_blocks.append((kind, title, sub, body, note))
    st.html(sky_today.sidebar_html(sky_blocks, sky_top))
    if EN:                             # англійською (22.12.2026): примітка з посиланням на транзити, коли є карта
        st.caption(cards.links_html(html.escape(TT_EN.SKY_NOTE, quote=False), [TT_EN.SKY_NOTE_LINK])
                   if natal_now is not None else html.escape(TT_EN.SKY_NOTE, quote=False), unsafe_allow_html=True)
    elif LX:                           # іспанською (28.12.2026) і французькою (02.01.2027): так само, як англійською
        st.caption(cards.links_html(html.escape(TT_X.SKY_NOTE, quote=False), [TT_X.SKY_NOTE_LINK])
                   if natal_now is not None else html.escape(TT_X.SKY_NOTE, quote=False), unsafe_allow_html=True)
    elif natal_now is not None:          # карта є — «у кроці «Ваш рік · транзити»» веде на цей крок
        st.caption(cards.links_html(html.escape(sky_today.SKY_NOTE, quote=False), [sky_today.SKY_NOTE_LINK]),
                   unsafe_allow_html=True)
    else:
        st.caption(sky_today.SKY_NOTE)

# Налаштування: збережені (settings.json) або типові. Віджети налаштувань є лише на їхній сторінці, тож значення
# переписуються щоразу, щоб Streamlit не забув їх на інших сторінках.
if "cfg_hs" not in st.session_state:
    st.session_state.update(settings.initial(CFG_DEFAULTS, CFG_ALLOWED))
st.session_state.setdefault("free_mode", False)
st.session_state.setdefault("read_mode", READ_MODES[0] if st.session_state["cfg_short"] else READ_MODES[1])
for key in (*CFG_DEFAULTS, "free_mode", "read_mode"):
    st.session_state[key] = st.session_state[key]
for key in ("transit_day", "solar_day", "solar_mode", "solar_query", "synastry_pick", "month_day", "search_q",
            "year_day", "year_mode", "year_query", "progressions_day", "retro_day"):
    if key in st.session_state:          # ці поля є лише на своїх сторінках — значення не має губитися
        st.session_state[key] = st.session_state[key]
hs_name, theme, lang = st.session_state["cfg_hs"], st.session_state["cfg_theme"], st.session_state["cfg_lang"]
if EN:                  # підписи на колі — англійською (українських англомовному відвідувачу не показуємо)
    lang = "EN"
elif ES:                # іспанською — вбудована іспанська бібліотеки розрахунку (26.12.2026)
    lang = "ES"
elif FR:                # французькою — вбудована французька бібліотеки розрахунку (01.01.2027)
    lang = "FR"
major_only = st.session_state["cfg_major"]

compact = "result" in st.session_state     # після побудови: ліва панель-маршрут і один розділ праворуч
# F5 чи зміна теми на формі нової карти: знову порожня форма (стару карту не відкриваємо) і кнопка повернення.
if not compact and not st.session_state.get("restore_done") and st.query_params.get(NEW_PARAM):
    st.session_state["restore_done"] = True
    st.session_state["new_chart"] = True
    st.session_state["previous_id"] = st.query_params[NEW_PARAM]
    if st.query_params.get(HOME_PARAM):
        st.session_state["home_page"] = True
    reset_fields(BLANK)
# F5 на сторінці калькулятора (?v=calc&p=…) — та сама сторінка; з картою (?c=) крок відновлює блок нижче
if not st.session_state.get("calc_restored"):
    st.session_state["calc_restored"] = True
    if st.query_params.get(VIEW_PARAM) == site_menu.CALC_VIEW and st.query_params.get(site_menu.CALC_PARAM) is not None:
        st.session_state["calc_page"] = st.query_params.get(site_menu.CALC_PARAM)
        if not st.query_params.get(CHART_PARAM):
            st.session_state["view"] = site_menu.CALC_VIEW
if st.session_state.get("calc_page"):        # сторінка іншої мови (після перемикання UA/EN) — її пара (25.12.2026)
    st.session_state["calc_page"] = site_menu.localize(st.session_state["calc_page"])
new_chart = not compact and bool(st.session_state.get("new_chart"))      # форма «Побудувати нову карту»
view = st.session_state.get("view") or (FIRST_STEP if compact else "form")
share_job = None          # картинка карти, яку треба домалювати наприкінці (draw_share, 15.12.2026)
if not compact and view not in ("form", "settings", site_menu.CALC_VIEW):
    view = "form"
if compact and view == "form":
    view = FIRST_STEP

# Фіксована шапка: логотип і назва ліворуч (клік — головна сторінка); праворуч — кнопка меню (три риски, site_menu)
st.html(brand.HEADER_CSS)
st.html(brand.SIDE_SCRIPT, unsafe_allow_javascript=True)     # назва сайту не ховається за бічною панеллю
st.html(sky.COSMOS_SCRIPT, unsafe_allow_javascript=True)     # комети, туманності, галактики (11.12.2026)
st.html(site_menu.CSS)
topbar = st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute",
                      key="nc_topbar")
topbar.markdown(brand.brand_html(site), unsafe_allow_html=True)
topbar.container(horizontal=True, vertical_alignment="center", width="content", key="nc_menu_slot").html(
    site_menu.calc_menu_html(st.session_state.get("calc_page") if view == site_menu.CALC_VIEW else None)
    + site_menu.lib_menu_html(st.session_state.get("calc_page") if view == site_menu.CALC_VIEW else None)
    + site_theme.switch_html(site)
    + (site_menu.lang_menu_html(LANG) + site_menu.LANG_SCRIPT if i18n.SHOW_SWITCH else "")  # мова
    + site_menu.button_html() + brand.HOME_SCRIPT, unsafe_allow_javascript=True)
# «Калькулятори й календарі»: клік у списку натискає приховану кнопку сторінки (site_menu.CALC_SCRIPT)
_calc_slugs = site_menu.calc_slugs()
if _calc_slugs:
    with st.container(key="nc_calcbtns"):
        for _slug in _calc_slugs:
            st.button(_slug or site_menu.HOME_SLUG or "home", key=site_menu.calc_key(_slug), on_click=open_calc,
                      args=(_slug,))
    st.html(site_menu.CALC_SCRIPT, unsafe_allow_javascript=True)
# ☀️ / 🌙 поруч із меню (11.12.2026, правка користувачки): тема — одним кліком, з меню перемикач прибрано
# клік на назву сайту натискає цю приховану кнопку (brand.HOME_SCRIPT) — головна сторінка
st.container(key="nc_home").button(brand.HOME_BUTTON, key="home_link", on_click=go_home)
# плаваюча зірка «Думка дня» вгорі сайту. Оберт — лише при відкритті сайту: HTML щоразу однаковий, тож при
# переходах між сторінками Streamlit не перемальовує елемент і анімація не повторюється.
st.html(sky_today.thought_html(spin=True))


# Меню сайту (09.12.2026): усе, що не стосується конкретної карти. Панель праворуч, відкривається кнопкою
# «☰ Меню» в шапці (у браузері, без звернення до сервера). Кнопки мають ті самі ключі, що й колись у шапці.
menu = st.container(key="nc_menu")
menu.html(site_menu.head_html())
menu.html(site_menu.label_html(site_menu.SECTION_PAGES))
pages = menu.container(key="nc_menu_pages")
if LANG != "uk":    # пошук по тлумаченню — коли буде тлумачення мовою сторінки
    st.html("<style>.st-key-search_top { display: none !important; }</style>")
pages.button(site_menu.SEARCH_LABEL, key="search_top", type="primary" if view == "search" else "tertiary",
             on_click=go, args=("search",), icon=":material/search:", disabled=not compact,
             help=TSE.SEARCH_HELP if compact else site_menu.SEARCH_OFF_HINT)
if LANG != "uk":    # словник термінів поки лише українською
    st.html("<style>.st-key-glossary_top { display: none !important; }</style>")
if pages.button(site_menu.GLOSSARY_LABEL, key="glossary_top", type="tertiary", icon=":material/menu_book:",
                help="Словник термінів: пояснення слів із тлумачення."):
    show_glossary()
pages.button(site_menu.SETTINGS_LABEL, key="go_settings", type="primary" if view == "settings" else "tertiary",
             on_click=go, args=("settings",), icon=":material/settings:",
             help="Система домів, колесо карти, читання, збережені карти.")
if pages.button(site_menu.ABOUT_LABEL, key="about_top", type="tertiary", icon=":material/info:",
                help="Що це за сайт, де що на сторінці, як читати тлумачення, де зберігаються дані."):
    show_about()
if pages.button(legal.PRIVACY_LABEL, key="privacy_top", type="tertiary", icon=":material/shield:",
                help="Які дані вводите, де вони зберігаються й як їх видалити."):
    show_privacy()
if pages.button(legal.TERMS_LABEL, key="terms_top", type="tertiary", icon=":material/gavel:",
                help="Що це за сайт, чого він не замінює, точність, відповідальність."):
    show_terms()

# Стартова форма теж порожня (09.12.2026): з 01.01.1990, 12:00, Київ легко було випадково побудувати чужу карту
for key, value in BLANK.items():   # початкові значення полів (далі їх тримає сама сторінка)
    st.session_state.setdefault(key, value)

# Після перезавантаження сторінки (зміна теми, F5) — відкриваємо ту саму карту знову: її ідентифікатор в адресі.
if not compact and not st.session_state.get("restore_done"):
    st.session_state["restore_done"] = True
    restored = history.find_by_id(st.query_params.get(CHART_PARAM, ""))
    if restored is not None:
        fill_fields(restored)
        st.session_state["auto_build"] = True
        if st.query_params.get(VIEW_PARAM):            # той самий крок маршруту, що був відкритий
            st.session_state["view"] = st.query_params.get(VIEW_PARAM)

past = history.load()

if compact:
    rail_col, main = st.columns([1.3, 3.2], gap="large")   # на комп'ютері панель — біля лівого краю (cards.RAIL_DOCK_CSS)
    rail = rail_col.container(key="nc_rail")
    st.html(cards.RAIL_SCRIPT, unsafe_allow_javascript=True)     # панель прокручується до низу (06.12.2026)
    st.html(cards.RAIL_DOCK_SCRIPT, unsafe_allow_javascript=True)   # панель біля лівого краю згортається (11.12.2026)
    form = rail.expander(cards.chart_summary(st.session_state["meta"]), expanded=False)
    with form:            # подробиці відкритої карти — дрібно, над полями
        st.html(cards.chart_details_html(st.session_state["meta"]))
else:
    main = st.container()
    # Відкриваємо збережену карту (після зміни теми чи F5): стартову сторінку не показуємо — лише напис,
    # форма працює непомітно, і одразу будується та сама карта на тому самому кроці.
    restoring = bool(st.session_state.get("auto_build"))
    if early_opening is not None and not restoring:     # карти з адреси немає (видалили) — звичайна сторінка
        early_opening.empty()
    if restoring:
        if early_opening is None:        # ранній напис уже стоїть — другий не потрібен
            main.html(cards.OPENING_HTML)
        form = st.container(key="nc_hidden_form").expander(FORM_TITLE, expanded=True)
    elif view == "settings":            # до побудови: налаштування замість привітання; форма працює непомітно
        with main:
            draw_settings(past)
        form = st.container(key="nc_hidden_form").expander(FORM_TITLE, expanded=True)
    elif view == site_menu.CALC_VIEW:   # калькулятор до побудови карти — так само, форма працює непомітно
        st.query_params[VIEW_PARAM] = view
        st.query_params[site_menu.CALC_PARAM] = st.session_state.get("calc_page", site_menu.HOME_SLUG)
        with main:
            draw_calc()
        form = st.container(key="nc_hidden_form").expander(FORM_TITLE, expanded=True)
    else:
        start_left, start_right = main.columns([2.1, 1], gap="large", vertical_alignment="center")
        home_page = bool(st.session_state.get("home_page"))       # клік на назву сайту
        if new_chart:
            start_left.title(brand.HERO_TITLE if home_page else NEW_CHART_TITLE)
            if home_page:
                start_left.html(cards.WELCOME_HTML)
            with start_left:
                draw_previous()
            if st.session_state.pop("form_top", False):
                st.session_state["scroll_n"] = st.session_state.get("scroll_n", 0) + 1
                st.html(cards.FORM_TOP_SCRIPT.replace("{n}", str(st.session_state["scroll_n"])),
                        unsafe_allow_javascript=True)
        else:
            start_left.title(brand.HERO_TITLE)
            start_left.html(cards.WELCOME_HTML)
        form = start_left.container(key="nc_start_form")
        start_right.html(cards.hero_wheel_html(dark))

sentence = not compact and view not in ("settings", site_menu.CALC_VIEW) and not st.session_state.get("auto_build")     # до побудови — компактна форма на стартовій сторінці
build_slot = None      # місце кнопки «Побудувати карту», якщо вона не внизу форми
with form:
    if sentence:
        if past:
            # «Раніше введені» і праворуч від них — «Побудувати карту» (правка користувачки 12.12.2026); кнопка
            # малюється наприкінці форми (після перевірок), тут лише її місце
            top = st.container(key="nc_start_top", horizontal=True, vertical_alignment="bottom", gap="medium")
            top.selectbox(HISTORY_LABEL, [""] + [history.label(e) for e in past], key="history_pick",
                          on_change=apply_history, args=(past,), format_func=lambda x: x or PICK_FROM_LIST,
                          help="Дані, з якими ви вже будували карти на цьому пристрої. Зберігаються лише тут. "
                               "Оберіть запис, щоб заповнити ним поля.", placeholder=SELECT_HINT, width=380)
            build_slot = top.container(key="nc_build_slot", width="content")
        # ряд 1: ім'я, день народження, час, місто; ряд 2: місто з бази / координати й уточнення міста
        col_name, col_date, col_time, col_place = st.columns([1.4, 1.5, 0.95, 1.6], vertical_alignment="bottom")
        notime_slot = st.container()      # «Не знаю часу народження» — під усім рядком, а не в вузькій колонці часу
        col_mode, col_city = st.columns([1.7, 2.1], vertical_alignment="bottom")
        hide = "visible"
    elif past:            # «Раніше введені» — у тому самому рядку, що й ім'я, дата й час
        col_past, col_name, col_date, col_time = cols([1.5, 1.6, 1.1, 0.9], vertical_alignment="bottom")
        notime_slot = st.container()
        col_past.selectbox(HISTORY_LABEL, [""] + [history.label(e) for e in past], key="history_pick",
                           on_change=apply_history, args=(past,),
                           format_func=lambda x: x or PICK_FROM_LIST,
                           help="Дані, з якими ви вже будували карти на цьому пристрої. Зберігаються лише тут. "
                                "Оберіть запис, щоб заповнити ним поля.", placeholder=SELECT_HINT)
    else:
        col_name, col_date, col_time = cols([2, 1.3, 1], vertical_alignment="bottom")
        notime_slot = st.container()
    if not sentence:
        hide = "visible"
    # Поле порожнє з підказкою «Без імені» (підказка зникає, щойно почнете вводити — нічого стирати не треба);
    # якщо ім'я не ввели, карта зветься «Без імені».
    name = col_name.text_input("Ім'я", key="in_name", placeholder=NO_NAME, label_visibility=hide).strip() or NO_NAME
    date = col_date.date_input("День народження" if sentence else "Дата", min_value=MIN_BIRTH, max_value=MAX_BIRTH,
                               key="in_date", format="DD.MM.YYYY", label_visibility=hide,
                               value=None)       # None — поле може бути порожнім (і стартова форма, з 09.12.2026)
    no_time = bool(st.session_state.get("in_notime"))       # «Не знаю часу народження» (notime.py)
    if no_time:                   # поле лишається на місці, але неактивне (прохання користувачки 10.12.2026)
        st.session_state.pop("in_time", None)
    time = col_time.time_input("Час", step=60, key="in_time", help="Місцевий час народження, як у документах.",
                               label_visibility=hide, value=None, disabled=no_time)
    if no_time:
        time = None
    # іспанською — з 27.12.2026, французькою — з 02.01.2027 (етап 4, частина 10: повне тлумачення без часу)
    notime_slot.checkbox(TN.CHECKBOX, key="in_notime", help=TN.CHECKBOX_HELP)   # під рядком полів (10.12.2026)
    span, range_bad = None, False
    if no_time:
        # приблизний час (10.12.2026, прохання користувачки): вужчий проміжок — більше аспектів Місяця.
        # Одразу під позначкою, ще до міста: проміжок від міста не залежить (від міста — лише вибір «до / після»).
        with notime_slot:
            ranges = {"day": TN.RANGE_DAY, **TN.RANGE_PRESET, "custom": TN.RANGE_CUSTOM}
            if st.session_state.get("in_range") not in ranges:
                st.session_state["in_range"] = "day"
            picked = st.selectbox(TN.RANGE_LABEL, list(ranges), key="in_range", format_func=ranges.get,
                                  placeholder=SELECT_HINT, help=TN.RANGE_HELP,
                                  width="stretch" if compact else 380)
            span = notime.PRESETS.get(picked)
            if picked == "custom":
                r1, r2, _ = cols([1, 1, 2])
                st.session_state.setdefault("in_range_from", dt.time(6, 0))
                st.session_state.setdefault("in_range_to", dt.time(11, 59))
                t_from = r1.time_input(TN.RANGE_FROM, key="in_range_from", step=60)
                t_to = r2.time_input(TN.RANGE_TO, key="in_range_to", step=60)
                if t_from and t_to and t_from < t_to:
                    span = (t_from, t_to)
                else:
                    st.warning(TN.RANGE_BAD)
                    range_bad = True
    if not sentence:
        col_mode, col_place, col_city = cols([1.3, 1.5, 2.2], vertical_alignment="top")
    place_mode = col_mode.radio("Місце народження", ["Місто з бази", "Координати вручну"], key="in_place_mode",
                                horizontal=sentence,
                                help="Малих сіл у базі немає. Для них введіть координати вручну "
                                     "або виберіть найближче велике місто.")
    if place_mode == "Місто з бази":
        query = col_place.text_input("Місто", key="in_query", help="Українською або латиницею.",
                                     label_visibility=hide)
    else:
        coords_text = col_place.text_input(
            "Координати (широта, довгота)", key="in_coords", label_visibility=hide, placeholder="49.5535, 25.5948",
            help="У Google Картах клацніть правою кнопкою на потрібній точці, потім на рядку з координатами: "
                 "вони скопіюються. Вставте їх сюди. " + nc.COORD_HELP)
        place_label = col_city.text_input("Назва місця (для підпису на карті)", key="in_label")

    labels = []
    if new_chart or not compact:   # порожня форма (нова карта, стартова сторінка): підказка, чого бракує, замість помилок
        missing = [what for what, empty in (("дату", date is None), ("час", time is None and not no_time),
                                            ("місто", place_mode == "Місто з бази" and not query.strip()),
                                            ("координати", place_mode != "Місто з бази" and not coords_text.strip()))
                   if empty]
        # місто чи координати є — спершу показуємо «Уточніть місто», а про дату й час нагадуємо нижче (09.12.2026)
        if missing and set(missing) & {"місто", "координати"}:
            blocked_form(missing)

    with col_city if place_mode == "Місто з бази" else st.container():
        if place_mode == "Місто з бази":
            matches = nc.search_cities(query)
            if not matches:
                st.warning("Місто не знайдено (шукаю міста з населенням понад 15 000). Спробуйте латиницею, "
                           "сусіднє велике місто або оберіть «Координати вручну».")
                st.stop()
            labels = city_labels(matches, query)
            if st.session_state.get("in_city") not in labels:      # інше місто в пошуку — одразу ставимо
                st.session_state["in_city"] = labels[0]            # найкращий збіг, без ручного вибору
            choice = st.selectbox("Уточніть місто", labels, key="in_city", placeholder=SELECT_HINT)
            city = matches[labels.index(choice)]
            city = {**city, "display": places.city_name(city, query)}
        else:
            if not coords_text.strip():
                st.info("Введіть координати місця народження. " + nc.COORD_HELP)
                st.stop()
            try:
                lat, lng = nc.parse_coordinates(coords_text)
            except ValueError as e:
                st.error(str(e))
                st.stop()
            city = nc.custom_place(lat, lng, place_label)
            st.info(f"📍 Місце за координатами {lat:.4f}, {lng:.4f}. Найближче місто з бази: "
                    f"{city['near_name']}, {city['near_country']} ({city['near_km']:.0f} км). "
                    "Часовий пояс визначено за самими координатами, а історичні правила часу взято за цим містом.")
            if city["near_km"] > nc.NEAR_REGION_KM:
                st.warning("До найближчого міста з бази понад 100 км, тому історичні правила часу не "
                           "застосовуються. Перевірте координати і, за потреби, вкажіть часовий пояс вручну.")

    if date is None or (time is None and not no_time):
        # «Не знаю часу» — час не просимо (28.12.2026: раніше підказка без дати просила й час)
        blocked_form([what for what, empty in (("дату", date is None), ("час", time is None and not no_time)) if empty])
    if no_time:                     # без часу: пояс і правила часу — на полудень цього дня
        time = dt.time(12, 0)
    dt_naive = dt.datetime.combine(date, time)

    # Часовий пояс цієї карти — сховано, але поруч. Решта налаштувань (доми, колесо) — на окремій сторінці.
    restore = st.session_state.pop("tz_restore", None)       # щойно заповнили поля зі збереженої карти
    if restore is not None:
        for key in form_fields():
            if key.startswith(("in_zone_", "in_fold_")):
                st.session_state.pop(key, None)
        st.session_state.update(tz_fields(restore))
    with st.expander(DETAILS_TITLE):
        tz_mode = st.selectbox(
            "Часовий пояс", TZ_MODES, key="in_tz_mode",
            help="Автоматика враховує історію часу в місті. Якщо ви точно знаєте, який час діяв, вкажіть його самі.", placeholder=SELECT_HINT)
        manual_tz, manual_offset = None, None
        if tz_mode == "Вибрати зону зі списку":
            # Ключі in_… у ручного поясу — щоб його не успадкувала нова карта, а попередня отримала назад.
            # У ключі зони — зона міста: змінили місто — вибір починається з його зони (як і раніше).
            zones, own_zone = nc.all_timezones(), nc.tz_for(city["lat"], city["lng"])
            if restore and "zone" in restore:
                st.session_state[f"in_zone_{own_zone}"] = restore["zone"]
            st.session_state.setdefault(f"in_zone_{own_zone}", own_zone)
            manual_tz = st.selectbox("Зона (почніть вводити назву, наприклад Warsaw)", zones,
                                     key=f"in_zone_{own_zone}", placeholder=SELECT_HINT)
        elif tz_mode == "Вказати зміщення від UTC вручну":
            m1, m2, m3 = cols([1, 1, 1])
            sign = m1.selectbox("Напрям", TZ_SIGNS, key="in_tz_sign", placeholder=SELECT_HINT)
            hours = m2.number_input("Години", min_value=0, max_value=14, step=1, key="in_tz_hours")
            minutes = m3.number_input("Хвилини", min_value=0, max_value=59, step=1, key="in_tz_minutes")
            manual_offset = (dt.timedelta(hours=int(hours), minutes=int(minutes))
                             * (1 if sign.endswith("(+)") else -1))
        metrics = st.container()
        st.caption(f"Система домів: {hs_name}. Змінити її, кольори й мову колеса можна в «{SETTINGS_TITLE}».")

    res = nc.resolve_time(city, dt_naive, manual_tz=manual_tz, manual_offset=manual_offset)
    saved_tz = ({"zone": manual_tz} if manual_tz else
                {"offset": int(manual_offset.total_seconds() // 60)} if manual_offset is not None else {})
    if res.status == "fold":
        off_first, off_second = res.fold_offsets
        fold_key = f"in_fold_{off_first}_{off_second}"
        fold_options = [f"Перший раз, до переведення ({nc.fmt_offset(off_first)})",
                        f"Другий раз, після переведення ({nc.fmt_offset(off_second)})"]
        if restore is not None:
            st.session_state[fold_key] = fold_options[1 if restore.get("second") else 0]
        which = st.radio("Цього дня годинник переводили назад, тому такий час був двічі. Який саме?", fold_options,
                         key=fold_key)
        if which == fold_options[1]:
            saved_tz["second"] = True
        res = nc.resolve_time(city, dt_naive, first_occurrence=which.startswith("Перший"),
                              manual_tz=manual_tz, manual_offset=manual_offset)

    unknown = None
    if no_time:
        unknown = {"half": None, "at": None, "span": span}
        start_t, end_t = span or (notime.DAY_START, notime.DAY_END)
        change = notime.choice_for(date, city, res, start_t, end_t, house_system=nc.HOUSE_SYSTEMS[hs_name])
        if change:                  # цього дня Місяць (або Сонце) змінив знак: «до / після» звужує проміжок
            at = change["time"].strftime("%H:%M")
            body = interpret._NAMES[change["attr"]]
            options = {"before": TN.HALF_BEFORE.format(time=at, body=body, loc=interpret.SIGN_LOC[change["before"]]),
                       "after": TN.HALF_AFTER.format(time=at, body=body, loc=interpret.SIGN_LOC[change["after"]]),
                       "unknown": TN.HALF_UNKNOWN}
            if st.session_state.get("in_half") not in options:
                st.session_state["in_half"] = "unknown"
            half = st.radio(TN.HALF_LABEL.format(gen={"moon": "Місяця", "sun": "Сонця"}[change["attr"]], time=at), list(options), key="in_half",
                            format_func=options.get, help=TN.HALF_HELP)
            if half != "unknown":
                unknown = {"half": half, "at": change["time"], "span": span}
        else:
            st.session_state.pop("in_half", None)

    with metrics:
        c1, c2, c3 = cols([1, 1, 1])
    c1.metric("Часовий пояс", res.label)
    c2.metric("Зміщення від UTC на момент народження", nc.fmt_offset(res.offset) if res.offset is not None else "—")
    c3.metric("Координати", f"{city['lat']:.3f}, {city['lng']:.3f}")
    if manual_tz or manual_offset is not None:      # видно й тоді, коли згортання з поясом закрите
        shown = f"{manual_tz}, {nc.fmt_offset(res.offset)}" if manual_tz and res.offset is not None else (
            manual_tz or nc.fmt_offset(manual_offset))
        st.info(f"🕰️ Часовий пояс задано вручну: {shown}. Він збережеться разом із цією картою. Якщо це дані іншої "
                f"людини, перевірте пояс у «{DETAILS_TITLE}».")
    if res.status == "gap":
        st.error("Цей місцевий час не існував: того дня годинник перевели вперед. "
                 "Перевірте час народження, карту для такого часу побудувати не можна.")
    if res.note:
        st.info("🕰️ " + res.note)
    if res.approximate:
        st.warning("Дані про час у цей період приблизні (війна або зміна влади). "
                   "Якщо знаєте точніше, оберіть часовий пояс вручну.")
    old_style = nc.old_style_warning(city, dt_naive)
    if old_style:
        st.warning("📅 " + old_style)
    if nc.polar_house_fallback(city["lat"], nc.HOUSE_SYSTEMS[hs_name]):
        st.warning("Місто за полярним колом: система домів «" + hs_name + "» там математично не існує, "
                   "тому куспіди домів пораховано за системою Порфирія. Асцендент і MC правильні. "
                   "Можна обрати «Рівнодомну» або «Цілі знаки» в налаштуваннях.")
    if dt_naive.year < 1970 and res.source != "manual" and not no_time:
        st.info("⚠️ Для дат до 1970 р. звіряйте місцевий час з архівними даними: історія часу в багатьох місцях "
                "складна. Помилка в годину зсуває асцендент приблизно на 15°.")

    entry = {"name": name, "date": date.isoformat(),
             "time": notime.time_value(unknown["half"], unknown["at"], unknown.get("span")) if unknown
             else time.strftime("%H:%M"),
             "place_mode": place_mode, "query": st.session_state.get("in_query", ""),
             "coords": st.session_state.get("in_coords", ""), "place_label": st.session_state.get("in_label", ""),
             "city_label": st.session_state.get("in_city", ""), history.TIME: saved_tz}
    if place_mode != "Місто з бази" and not entry["query"]:
        # карта за координатами: поле міста приховане, а після форми нової карти ще й порожнє. У записі воно
        # завжди однакове, інакше та сама карта стала б двома записами з одним підписом
        entry["query"] = DEFAULTS["in_query"]
    blocked, keep = False, ()
    if new_chart:              # нова карта — окремий запис, а попередня не губиться непомітно
        entry, differs = settle_entry(entry, labels)
        blocked = bool(differs)
        keep = tuple(x for x in (previous_label(),) if x)
        if blocked:
            st.warning(f"Карта «{history.label(entry)}» уже є серед збережених, але {differs}. Щоб зберегти "
                       "обидві, змініть ім'я нової карти, наприклад додайте прізвище. Щоб виправити збережену "
                       "карту, відкрийте її й натисніть рядок з ✏️ у панелі карти.")
        else:
            dropped = history.would_drop(entry, keep)
            if dropped:
                st.warning(limit_text(dropped, "побудуєте нову карту"))
        if previous_unsaved():
            skip = st.checkbox(BUILD_WITHOUT_SAVING, key="skip_saving",
                               help="Попередньої карти немає серед збережених. Зберегти її можна кнопкою "
                                    f"«{SAVE_PREVIOUS}» над формою.")
            blocked = blocked or not skip

    build = (build_slot if build_slot is not None else st).button(
        "Побудувати карту", type="primary", disabled=(res.status == "gap" or blocked or range_bad),
        width="stretch" if compact else "content")
    if sentence:
        st.caption(cards.START_HINT)

auto_build = st.session_state.pop("auto_build", False)       # вибрали іншу карту або змінили налаштування
if build or (auto_build and res.status != "gap"):
    try:
        with waiting("chart", "Рахую карту..."):
            compute_chart(name, dt_naive, city, res, hs_name, lang, theme, old_style, date, time, unknown)
    except Exception:                  # непередбачене від бібліотеки — зрозуміле повідомлення замість трасування
        with form:
            st.error(CHART_FAILED)
        if not compact:
            st.stop()
        build = auto_build = False     # після побудови лишається відкритою попередня карта
if build or (auto_build and res.status != "gap"):
    if build:                  # перемикання між картами не змінює порядок у списку — кнопки не «стрибають»
        history.add(entry, keep=keep)
        if st.session_state.get("synastry_key", ())[-1:] == (history.label(entry),):
            # сумісність рахували з цією людиною, а її пояс міг змінитися (у підписі його немає)
            for key in ("synastry", "synastry_key", "pdf"):
                st.session_state.pop(key, None)
        st.session_state["view"] = FIRST_STEP    # нова карта — з початку маршруту
        st.session_state["seen"] = set()
    st.session_state["chart_entry"] = history.label(entry)
    st.session_state["chart_data"] = entry                   # щоб зберегти карту, якщо її немає в історії
    st.session_state["built_fields"] = form_fields()
    finish_new_chart()
    st.query_params[CHART_PARAM] = history.entry_id(entry)   # F5 і зміна теми відкривають цю саму карту знову
    st.rerun()     # карта вже порахована — показуємо маршрут і результат
if early_opening is not None:        # побудова не відбулася (повторена година тощо) — напис прибираємо
    early_opening.empty()

if not compact:
    st.stop()


# --- після побудови: маршрут ліворуч, один розділ праворуч ---------------------------------------

subject, aspects, svg = st.session_state["result"]
unknown_info = notime.of(subject)          # None — час народження відомий
meta = st.session_state["meta"]
# Рівень доступу (етап 2): у безкоштовній версії закритого тексту немає ні на сторінці, ні в PDF.
level = access.FREE if st.session_state.get("free_mode") else access.FULL
# англійською — тлумачення з перекладених текстів «Бібліотеки» (en_reading.py), доки повне не перекладено
# безкоштовна версія — обома мовами той самий фільтр (23.12.2026: англійською квінтилі були відкриті, а в PDF не було
# «What the full report adds»)
reading = access.for_level(en_reading.build(subject, aspects) if EN else es_reading.build(subject, aspects) if ES
                           else fr_reading.build(subject, aspects) if FR
                           else interpret.build_reading(subject, aspects),
                           level)
EN_PORTRAIT = EN and reading["portrait"] is not None     # «Портрет» — коли є повне тлумачення (з часом і без)
ES_PORTRAIT = ES and reading["portrait"] is not None     # іспанською «Retrato de la carta» — з 27.12.2026 (частина 7)
FR_PORTRAIT = FR and reading["portrait"] is not None     # французькою «Portrait du thème» — з 02.01.2027 (етап 4)
if FR and view == "search":        # пошуку французькою ще немає: адреса з української відкриває перший крок
    view = st.session_state["view"] = "r0"
    st.session_state.pop("pending_sub", None)
if ((EN and not EN_PORTRAIT) or (ES and not ES_PORTRAIT) or (FR and not FR_PORTRAIT)) and view == "r0":
    view = st.session_state["view"] = "r1"
birth_city = st.session_state.get("birth_city")
# для PDF — останні транзити й соляр, пораховані саме для цієї карти (якщо їх рахували)
this_chart = chart_id(subject, lang, theme)
tr = st.session_state.get("transits") if st.session_state.get("transits_key", ())[:6] == this_chart else None
sr = st.session_state.get("solar") if st.session_state.get("solar_key", ())[:6] == this_chart else None
syn = st.session_state.get("synastry") if st.session_state.get("synastry_key", ())[:6] == this_chart else None
yr = st.session_state.get("year") if st.session_state.get("year_key", ())[:6] == this_chart else None
yr = access.year_for_level(yr, level)          # безкоштовно — лише дати й назви подій і поточний місяць
pr = st.session_state.get("progressions") if st.session_state.get("progressions_key", ())[:6] == this_chart else None
tr = access.transits_for_level(tr, level)
if level == access.FREE:
    sr = syn = None
mo = st.session_state.get("month") if st.session_state.get("month_key", ())[:6] == this_chart else None
if st.session_state.get("pdf_level") != level:       # PDF готували для іншої версії — підготувати заново
    st.session_state.pop("pdf", None)

# Кроки маршруту (25.11.2026): групи, що згортаються, — Тлумачення, Транзити, Соляр, Сумісність, Подробиці.
# Кожен підрозділ транзитів, соляра й сумісності — окремий крок «<група>_<номер>» (як розділи тлумачення);
# перший крок групи — «Розрахунок і підсумок» (дата / вибір пари, кнопка, плитки).
reading_titles = [PORTRAIT_TAB] + [f"{TA.LOCK_ICON} {s['title']}" if s.get("locked") else s["title"]
                                   for s in reading["sections"]]
reading_keys = [f"r{i}" for i in range(len(reading_titles))]


def time_parts(kind):
    """Підрозділи останнього розрахунку цієї карти: [(назва, функція, що малює)]. Порожньо, поки не пораховано."""
    if kind == "transits" and tr is not None:
        def both_timelines():
            if EN:          # англійські транзити (22.12.2026)
                show_timeline("Jupiter, Saturn, Uranus, Neptune, Pluto", tr["timeline"]["slow"])
                show_timeline("Mars", tr["timeline"]["mars"])
                return
            if ES:          # іспанські транзити (28.12.2026)
                show_timeline("Júpiter, Saturno, Urano, Neptuno, Plutón", tr["timeline"]["slow"])
                show_timeline("Marte", tr["timeline"]["mars"])
                return
            if FR:          # французькі транзити (02.01.2027)
                show_timeline("Jupiter, Saturne, Uranus, Neptune, Pluton", tr["timeline"]["slow"])
                show_timeline("Mars", tr["timeline"]["mars"])
                return
            show_timeline("Юпітер, Сатурн, Уран, Нептун, Плутон", tr["timeline"]["slow"])
            show_timeline("Марс", tr["timeline"]["mars"])

        wheel_note = (f"The inner wheel is your birth chart; the outer one is the sky on {tr['date_text']}." if EN
                      else f"El círculo interior es tu carta natal; el exterior, el cielo del {tr['date_text']}." if ES
                      else f"Le cercle intérieur est votre thème natal\u00a0; le cercle extérieur, le ciel du {tr['date_text']}." if FR
                      else "Внутрішнє коло — ваша карта народження, зовнішнє — небо на " + tr["date_text"] + ".")
        parts = [("Карта", lambda: show_wheel(tr["svg"], wheel_note)),
                 (TIMELINE_TAB, both_timelines)]
        merged = [s for s in tr["sections"] if MERGED_TABS.get(s["title"]) == NEXT_YEAR_TAB]
        for s in tr["sections"]:
            if s in merged:
                if s is merged[0]:
                    parts.append((NEXT_YEAR_TAB, section_drawer(*merged)))
            else:
                parts.append((s["title"], section_drawer(s)))
        return parts
    if kind == "solar" and sr is not None:
        note = (en_solar.WHEEL_NOTE.format(place=sr["place"]) if EN else
                X_SOLAR.WHEEL_NOTE.format(place=sr["place"]) if LX else
                "Коло соляра: положення планет у момент повернення Сонця, доми — для міста " + sr["place"] + ".")
        return [("Карта", lambda: show_wheel(sr["svg"], note))] + \
               [(s["title"], section_drawer(s)) for s in sr["sections"]]
    if kind == "synastry" and syn is not None:
        parts = [("Подвійне коло", lambda: show_wheel(syn["svg"], "Внутрішнє коло — ваша карта, зовнішнє — карта: "
                                                                  + syn["other"] + "."))]
        if syn.get("composite_svg"):
            parts.append(("Коло композиту", lambda: show_wheel(syn["composite_svg"],
                                                               syn.get("composite_note", TSY.COMPOSITE_WHEEL_NOTE))))
        return parts + [(s["title"], section_drawer(s)) for s in syn["sections"]]
    if kind == "progressions" and pr is not None:
        _TP = TPR_EN if pr.get("en") else TPR_X if pr.get("lang") else TPR
        wheel = [(_TP.WHEEL_TAB, lambda: show_wheel(pr["svg"], _TP.WHEEL_NOTE.format(date=pr["date_text"])))] \
            if pr.get("svg") else []                 # без часу народження кола прогресій немає (notime.py)
        return wheel + [(s["title"], section_drawer(s)) for s in pr["sections"]]
    return []


def section_drawer(*sections):
    """Один або кілька розділів на одній сторінці підрозділу; кілька — кожен зі своїм підзаголовком."""
    def draw():
        for section in sections:
            if len(sections) > 1:
                sub = section["title"].split(": ", 1)[-1]
                st.html(f'<h3 class="nc-sub-title">{html.escape(sub[:1].upper() + sub[1:])}</h3>')
            body = cards.section_body_html(section, stars=page_stars, toc=len(sections) == 1,
                                           toc_label=TF.TOC_LABEL)
            st.markdown(f'<div class="nc-panel">{body}</div>', unsafe_allow_html=True)
    draw.is_text = True          # «Коротко / Повністю» — лише для текстових підрозділів, не для кіл і графіків
    return draw


locked_kind = {k: level == access.FREE and k not in ("transits", "month", "retro", "year", "progressions") for k in TIME_STEPS}   # тизери
# «Картинка вашої карти» з 15.12.2026 — не окремий крок, а на сторінці «Портрет карти» (draw_share)
groups = [(GROUPS[0], list(zip(reading_keys, numbered(reading_titles))))]
sub_draw = {}
for kind in TIME_STEPS:
    items = [(kind, (TA.LOCK_ICON + " " if locked_kind[kind] else "") + OVERVIEW_LABEL[kind])]
    if not locked_kind[kind]:
        for i, (title, draw) in enumerate(time_parts(kind)):
            items.append((f"{kind}_{i}", title))
            sub_draw[f"{kind}_{i}"] = draw
    groups.append((GROUP_OF[kind], items))
groups.append((GROUPS[-1], [("chart", CHART_STEP)]))
# «З чого почати» — перший крок розділу «Прогнози», одразу після тлумачення
groups.insert(1, (TF.TITLE, [(FORECAST_STEP, TF.OVERVIEW)]))
if EN:      # англійською — лише перекладене: тлумачення (з портретом, якщо відомий час) і коло з таблицями
    _first = 0 if EN_PORTRAIT else 1
    # «Сумісність», «Ваш місяць» і «Календар ретроградності» (у розділі «Прогнози», без «З чого почати») — з 22.12.2026;
    # інших прогнозів англійською ще немає
    groups = [(GROUPS[0], list(zip(reading_keys[_first:], numbered(reading_titles[_first:])))),
              (TF.TITLE, [(FORECAST_STEP, TF.OVERVIEW)]),      # «Where to start» — з 22.12.2026
              (GROUP_OF["month"], [("month", TIME_STEPS["month"])]),
              # транзити — з 22.12.2026; у «Прогнозах» англійською кроки йдуть одним списком, тож перший рядок —
              # назвою кроку («Your year · transits»), а не «Date and summary»
              *[(g, [(items[0][0], TIME_STEPS["transits"])] + items[1:]) for g, items in groups
                if g == GROUP_OF["transits"]],
              (GROUP_OF["retro"], [("retro", TIME_STEPS["retro"])]),
              # соляр — з 22.12.2026, як транзити: перший рядок — назвою кроку («Solar return»)
              *[(g, [(items[0][0], TIME_STEPS["solar"])] + items[1:]) for g, items in groups
                if g == GROUP_OF["solar"]],
              (GROUP_OF["year"], [("year", TIME_STEPS["year"])]),      # «Year by month» — з 22.12.2026
              # прогресії — з 22.12.2026, як соляр: перший рядок — назвою кроку («Progressions»)
              *[(g, [(items[0][0], TIME_STEPS["progressions"])] + items[1:]) for g, items in groups
                if g == GROUP_OF["progressions"]],
              *[(g, items) for g, items in groups if g == GROUP_OF["synastry"]],
              (GROUPS[-1], [("chart", CHART_STEP)])]
    sub_draw = {k: d for k, d in sub_draw.items() if k.startswith(("synastry_", "transits_", "solar_", "progressions_"))}
if LX:      # іспанською (етап 3, 26.12.2026) і французькою (02.01.2027) — тлумачення, прогнози, сумісність і коло
    _first = 0 if ES_PORTRAIT or FR_PORTRAIT else 1
    groups = [(GROUPS[0], list(zip(reading_keys[_first:], numbered(reading_titles[_first:])))),
              (TF.TITLE, [(FORECAST_STEP, TF.OVERVIEW)]),      # «Por dónde empezar» (частина 10) — з 28.12.2026
              # «Pronósticos»: «Tu mes» (частина 4) і «Calendario de retrógrados» (частина 3) — з 28.12.2026
              (GROUP_OF["month"], [("month", TIME_STEPS["month"])]),
              # «Tu año · tránsitos» (частина 5) — з 28.12.2026, як англійською: перший рядок — назвою кроку
              *[(g, [(items[0][0], TIME_STEPS["transits"])] + items[1:]) for g, items in groups
                if g == GROUP_OF["transits"]],
              (GROUP_OF["retro"], [("retro", TIME_STEPS["retro"])]),
              # «Revolución solar» (частина 6) — з 28.12.2026, як англійською: перший рядок — назвою кроку
              *[(g, [(items[0][0], TIME_STEPS["solar"])] + items[1:]) for g, items in groups
                if g == GROUP_OF["solar"]],
              (GROUP_OF["year"], [("year", TIME_STEPS["year"])]),      # «Año por meses» (частина 8) — з 28.12.2026
              # «Progresiones» (частина 9) — з 28.12.2026, як англійською: перший рядок — назвою кроку
              *[(g, [(items[0][0], TIME_STEPS["progressions"])] + items[1:]) for g, items in groups
                if g == GROUP_OF["progressions"]],
              # «Compatibilidad» — з 28.12.2026 (етап 5, частина 2), як англійською
              *[(g, items) for g, items in groups if g == GROUP_OF["synastry"]],
              (GROUPS[-1], [("chart", CHART_STEP)])]
    sub_draw = {k: d for k, d in sub_draw.items() if k.startswith(("synastry_", "transits_", "solar_", "progressions_"))}
steps = [(k, label, g) for g, items in groups for k, label in items]
step_keys = [k for k, _, _ in steps]
# --- пошук і «Обране» (06.12.2026) ---------------------------------------------------------------------------
chart_label = st.session_state.get("chart_entry")
fav_allowed = chart_is_saved()          # обране — лише для збереженої карти (як і збережені розрахунки)


def calc_ctx(kind):
    """Для чого пораховано відкритий розрахунок: дата транзитів, рік і місто соляра, друга людина сумісності.
    Посилання на пункт в «Обраному» зберігає це разом із пунктом (favorites.py)."""
    if kind == "transits" and tr is not None:
        return {"day": st.session_state["transits_key"][6].isoformat(),
                "label": f"Transits on {tr['date_text']}" if EN else f"Tránsitos del {tr['date_text']}" if ES
                else f"Transits du {tr['date_text']}" if FR else f"Транзити на {tr['date_text']}"}
    if kind == "solar" and sr is not None:
        key = st.session_state["solar_key"]
        city = st.session_state.get("solar_city") or {"display": sr["place"], "lat": key[7], "lng": key[8]}
        return {"year": sr["start"].year, "lat": round(key[7], 4), "lng": round(key[8], 4), "day": key[6].isoformat(),
                "city": city, "label": f"{sr['title']}, {sr['place']}"}
    if kind == "synastry" and syn is not None:
        return {"other": st.session_state["synastry_key"][6], "other_name": syn["other"], "label": syn["title"]}
    if kind == "progressions" and pr is not None:
        return {"day": st.session_state["progressions_key"][6].isoformat(), "label": pr["title"]}
    if kind == "retro" and rt_data is not None:
        return {"day": rt_data["start"].isoformat(),
                "label": f"{TRT_EN.TITLE} from {retro.fmt_day(rt_data['start'], en=True)}" if EN
                else f"{TRT_ES.TITLE} desde el {retro.fmt_day(rt_data['start'], en='es')}" if ES
                else f"{TRT_FR.TITLE} à partir du {retro.fmt_day(rt_data['start'], en='fr')}" if FR
                else f"{TRT.TITLE} на {rt_data['start']:%d.%m.%Y}"}
    return {}


# «Календар ретроградності» — у пошуку й «Обраному» (10.12.2026): картки циклів на дату поля кроку (≈0,1 с, кеш retro)
st.session_state.setdefault("retro_day", dt.date.today())
try:
    rt_data = retro.page(st.session_state["retro_day"], subject, en=RT_LANG)
except Exception:               # дата поза межами розрахунку — крок сам покаже, пошук без ретроградності
    rt_data = None
search_sources = [(reading_keys[i + 1], "reading", s) for i, s in enumerate(reading["sections"])]
if rt_data is not None:
    search_sources.append(("retro", "retro", retro.search_section(rt_data)))
for _kind, _result in (("transits", tr), ("solar", sr), ("synastry", syn), ("progressions", pr)):
    if _result is not None and not locked_kind[_kind]:
        _offset = len(time_parts(_kind)) - len(_result["sections"])      # кола й графіки — перед текстом
        if _kind == "transits":            # частину розділів об'єднано в один підрозділ (MERGED_TABS)
            _titles = [t for t, _ in time_parts(_kind)]
            search_sources += [(f"transits_{_titles.index(MERGED_TABS.get(s['title'], s['title']))}", _kind, s)
                               for s in _result["sections"]]
        else:
            search_sources += [(f"{_kind}_{_offset + j}", _kind, s) for j, s in enumerate(_result["sections"])]
search_index = search.build(search_sources, TSE.STEPS_LABEL)
current_ctx = {"reading": {}, **{k: calc_ctx(k) for k in ("transits", "solar", "synastry", "progressions", "retro")}}


def fav_target(fav):
    """(крок, пункт) обраного в поточних розрахунках; (None, None) — відкрито інший розрахунок (інша дата тощо);
    (крок розділу або "", None) — розрахунок той самий, а пункту в ньому вже немає."""
    kind = fav["kind"]
    if favorites.ctx_key(fav.get("ctx")) != favorites.ctx_key(current_ctx[kind]):
        return None, None
    hit = next((e for e in search_index if e["uid"] == fav["uid"] and e["kind"] == kind), None)
    if hit:
        return hit["view"], fav["uid"]
    return next((v for v, k, s in search_sources if k == kind and s["title"] == fav["section"]), ""), None


def recompute_for(fav):
    """Пункт транзитів, соляра чи сумісності зберегли для іншої дати / міста / людини — рахуємо саме той розрахунок."""
    kind, ctx = fav["kind"], fav.get("ctx") or {}
    try:
        with waiting("favorite", "Рахую той самий розрахунок, що й тоді, коли пункт додали до обраного..."):
            if kind == "transits":
                day = dt.date.fromisoformat(ctx["day"])
                st.session_state["transit_day"] = day; share_day(day, "transit_day")
                compute_transits(subject, day, lang, theme)
            elif kind == "solar":
                day = dt.date.fromisoformat(ctx["day"])
                city = ctx.get("city") or birth_city
                st.session_state["solar_day"] = day; share_day(day, "solar_day")
                if round(city["lat"], 4) == round(birth_city["lat"], 4) and round(city["lng"], 4) == round(
                        birth_city["lng"], 4):
                    st.session_state["solar_mode"] = "Там, де народилися"
                compute_solar(subject, day, city, lang, theme)
            elif kind == "progressions":
                day = dt.date.fromisoformat(ctx["day"])
                st.session_state["progressions_day"] = day; share_day(day, "progressions_day")
                compute_progressions(subject, day, lang, theme)
            elif kind == "retro":          # рахується на самому кроці — досить поставити дату
                day = dt.date.fromisoformat(ctx["day"])
                st.session_state["retro_day"] = day; share_day(day, "retro_day")
            elif kind == "synastry":
                other = next((e for e in history.load() if history.label(e) == ctx.get("other")), None)
                if other is None:
                    return False
                st.session_state["synastry_pick"] = ctx["other"]
                compute_synastry(subject, other, ctx.get("other_name") or other["name"], lang, theme)
    except Exception:                  # дата за межами розрахунку, пошкоджений запис — пункт покажемо збереженим
        return False
    return True


_pending = st.session_state.pop("fav_open", None)
_fav = favorites.find(_pending) if _pending else None
if _fav is not None:
    _target, _uid = fav_target(_fav)
    if _target is None and _fav["kind"] != "reading" and not locked_kind[_fav["kind"]] \
            and st.session_state.get("fav_tried") != _pending and recompute_for(_fav):
        st.session_state["fav_tried"] = _pending
        st.session_state["fav_open"] = _pending
        st.rerun()                     # розрахунок готовий — відкриваємо пункт уже в ньому
    st.session_state.pop("fav_tried", None)
    if _uid:
        view = _target
        st.session_state["flash"] = _uid
    else:
        locked = _fav["kind"] != "reading" and locked_kind[_fav["kind"]]
        gone = _fav["kind"] == "synastry" and not any(history.label(e) == _fav.get("ctx", {}).get("other")
                                                       for e in history.load())
        st.session_state["fav_missing"] = {"fid": _pending, "reason": "locked" if locked else
                                           "other" if gone else "gone"}
        view = _target or (_fav["kind"] if _fav["kind"] in TIME_STEPS else view)
    st.session_state["view"] = view

# Після F5 / зміни теми на підкроці: підсумок групи рахує сам (09.12.2026), і щойно підкрок з'явився — він і
# відкривається; якщо його так і немає (інша кількість підрозділів), лишаємось на підсумку
_pending = st.session_state.get("pending_sub")
if _pending:
    if _pending["view"] in step_keys and view == _pending["kind"]:
        view = st.session_state["view"] = _pending["view"]
        st.session_state.pop("pending_sub")
    elif view != _pending["kind"] or _pending["runs"] <= 0:
        st.session_state.pop("pending_sub")
    else:
        _pending["runs"] -= 1
if view not in step_keys and view not in ("settings", "search", site_menu.CALC_VIEW):
    # підкрок транзитів / соляра / сумісності, якого ще немає (після F5 чи зміни теми розрахунок треба
    # повторити) — відкриваємо підсумок тієї самої групи, а не «Портрет карти» (26.11.2026)
    kind = view.rsplit("_", 1)[0] if isinstance(view, str) else ""
    if kind in TIME_STEPS and kind != "synastry" and view != kind:     # ці рахуються самі — повернемося
        st.session_state["pending_sub"] = {"view": view, "kind": kind, "runs": 5}
    view = kind if kind in TIME_STEPS else FIRST_STEP
    st.session_state["view"] = view
seen = st.session_state.setdefault("seen", set())
open_groups = st.session_state.setdefault("open_groups", {GROUPS[0]})
def section_of(group):
    """Розділ лівої панелі, до якого належить група кроків: шість прогнозів — у «Прогнозах»."""
    if group == TF.TITLE or GROUP_KEY.get(group) in FORECAST_KINDS:
        return TF.TITLE
    return group


current_group = next((section_of(g) for k, _, g in steps if k == view), None)
if current_group and st.session_state.get("opened_for") != view:     # перейшли на крок — його група розгорнута
    if current_group not in open_groups:     # акордеон (09.12.2026): інші групи згортаються, панель не росте
        open_groups.clear()
        open_groups.add(current_group)
    st.session_state["opened_for"] = view


def open_section(name, keys):
    """Клік на назву розділу лівої панелі (15.12.2026): з іншого розділу — одразу його перша сторінка
    («Портрет карти», «З чого почати», «Вибір пари й підсумок», «Коло й таблиці»). Усередині розділу назва
    згортає чи розгортає його; у «Сумісності» з підрозділу — повертає на «Вибір пари й підсумок»."""
    here = st.session_state.get("view")
    if here == keys[0] or (here in keys and name not in HEAD_IS_PAGE):
        toggle_group(name)
        return
    groups_open = st.session_state.setdefault("open_groups", set())
    groups_open.clear()
    groups_open.add(name)
    go(keys[0])


def toggle_group(name):
    """Акордеон (09.12.2026): розгорнули групу — решта згортається; повторний клік згортає й її."""
    groups_open = st.session_state.setdefault("open_groups", set())
    if name in groups_open:
        groups_open.discard(name)
    else:
        groups_open.clear()
        groups_open.add(name)


def wheel_spots(wheel_svg, everything=False):
    """Точки кола з посиланнями; якщо малюнок не вдалося розібрати — коло лишається звичайною картинкою.
    everything — ще й лінії аспектів на всю довжину й картки для аспектів без власного пункту (12.12.2026)."""
    try:                # іспанською й французькою — ті самі точки, картки своєю мовою (wheel_map, en="es" / "fr")
        found = wheel_map.spots(wheel_svg, reading, subject, aspects, everything=everything,
                                en=LANG if LX else EN)
    except Exception:
        return []
    if EN or LX:    # підпис лінії аспекту — заголовок пункту цієї мови («… (orb 0.1°)»), 21.12.2026
        titles = {i["key"]: i["title"] for s in reading["sections"]
                  for i in s["items"] + s.get("minor", {}).get("items", []) if i.get("key")}
        found = [dict(s, label=titles[s["key"]]) if s["key"] in titles and s["key"].startswith(("aspect-", "minor-")) else s
                 for s in found]
    return found


def jump_targets():
    """Назва кроку, як її пишуть тексти, → ключ кроку. Однакові назви (напр. «Карта») — перший крок."""
    if LX:          # іспанською й (02.01.2027) французькою — тлумачення, «Compatibilidad» (підрозділи — за назвою) і коло з таблицями
        out = {CHART_STEP: "chart", **{s["title"]: f"r{i}" for i, s in enumerate(reading["sections"], start=1)}}
        out.setdefault(TIME_STEPS["synastry"], "synastry")
        out.setdefault(TIME_STEPS["retro"], "retro")
        out.setdefault(TIME_STEPS["month"], "month")
        out.setdefault(TIME_STEPS["transits"], "transits")       # «Tu año · tránsitos» — з 28.12.2026
        out.setdefault(TIME_STEPS["solar"], "solar")             # «Revolución solar» — з 28.12.2026
        out.setdefault(TIME_STEPS["year"], "year")               # «Año por meses» — з 28.12.2026
        out.setdefault(TIME_STEPS["progressions"], "progressions")   # «Progresiones» — з 28.12.2026
        for k, label, _ in steps:
            if k in sub_draw:
                out.setdefault(label, k)
        for old in (TT_X.YEAR_TITLE, TT_X.MARS_TITLE):      # списки обох — на сторінці «Los próximos 12 meses»
            if NEXT_YEAR_TAB in out:
                out.setdefault(old, out[NEXT_YEAR_TAB])
        return out
    if EN:          # англійською: тлумачення, «Сумісність» (її підрозділи — за назвою) і коло з таблицями
        out = {CHART_STEP: "chart", **{s["title"]: f"r{i}" for i, s in enumerate(reading["sections"], start=1)}}
        out.setdefault(TIME_STEPS["synastry"], "synastry")
        out.setdefault(TIME_STEPS["transits"], "transits")
        out.setdefault(TIME_STEPS["retro"], "retro")
        out.setdefault(TIME_STEPS["month"], "month")
        out.setdefault(TIME_STEPS["solar"], "solar")
        out.setdefault(TIME_STEPS["year"], "year")
        out.setdefault(TIME_STEPS["progressions"], "progressions")
        for k, label, _ in steps:
            if k in sub_draw:
                out.setdefault(label, k)
        for old in (TT_EN.YEAR_TITLE, TT_EN.MARS_TITLE):      # списки обох — на сторінці «The next 12 months»
            if NEXT_YEAR_TAB in out:
                out.setdefault(old, out[NEXT_YEAR_TAB])
        return out
    out = {PORTRAIT_TAB: "r0", CHART_STEP: "chart"}       # «Коло й таблиці» — для «Назад до кола» (12.12.2026)
    for i, s in enumerate(reading["sections"], start=1):
        out.setdefault(s["title"], f"r{i}")
    for kind in TIME_STEPS:
        out.setdefault(TIME_STEPS[kind], kind)
    for k, label, _ in steps:
        if k in sub_draw:
            out.setdefault(label, k)
    for old, new in MERGED_TABS.items():          # старі назви об'єднаних підрозділів транзитів
        if new in out:
            out.setdefault(old, out[new])
    return out


def forecast_name(kind):
    """Назва прогнозу в списку: закритий у безкоштовній версії — із замком."""
    return (TA.LOCK_ICON + " " if locked_kind[kind] else "") + (TIME_STEPS[kind] if EN else GROUP_OF[kind])


def pick_forecast():
    """Обрали прогноз у списку лівої панелі — відкривається його перший крок."""
    kind = st.session_state.get("forecast_pick")
    if kind in FORECAST_KINDS:
        go(kind)


def draw_forecast_route(by_group):
    """«Прогнози» в лівій панелі: «З чого почати», список-вибір прогнозу з рядком «про що він» і кроки обраного."""
    st.button(TF.OVERVIEW, key=f"go_{FORECAST_STEP}", type="primary" if view == FORECAST_STEP else "tertiary",
              on_click=go, args=(FORECAST_STEP,), width="stretch")
    shown = next((kind for kind in FORECAST_KINDS if any(k == view for k, _ in by_group[GROUP_OF[kind]])), None)
    if shown:
        st.session_state["forecast_pick"] = shown
    elif st.session_state.get("forecast_pick") not in FORECAST_KINDS:
        st.session_state["forecast_pick"] = None
    st.selectbox(TF.PICK_LABEL, FORECAST_KINDS, key="forecast_pick", format_func=forecast_name,
                 on_change=pick_forecast, placeholder=TF.PICK_HINT, help=TF.PICK_HELP,
                 filter_mode=None)      # без курсора й набору тексту (правка користувачки 12.12.2026)
    kind = st.session_state.get("forecast_pick")
    if kind not in FORECAST_KINDS:
        return
    st.caption(forecast_tagline(kind))
    for key, label in by_group[GROUP_OF[kind]]:
        st.button(label, key=f"go_{key}", type="primary" if key == view else "tertiary",
                  on_click=go, args=(key,), width="stretch")


def forecast_tagline(kind):
    """Рядок «про що цей прогноз»; закритий — з позначкою, чому."""
    line = TF.TAGLINE[kind][:1].upper() + TF.TAGLINE[kind][1:]
    if locked_kind[kind]:
        return f"{line} ({TF.LOCKED})"
    if kind == "solar" and unknown_info is not None:
        return f"{line} ({TF.NO_TIME})"
    return line


def draw_forecasts():
    """Крок «Прогнози · З чого почати»: підказка й кожен прогноз — назва, рядок «про що він» і кнопка «Відкрити»."""
    st.html(cards.step_head_html(TF.TITLE, lead=TF.LEAD))
    st.markdown(f'<div class="nc-panel"><p class="nc-intro">{html.escape(TF.START)}</p></div>',
                unsafe_allow_html=True)
    for kind in (TF_EN.ORDER if EN else TF_X.ORDER if LX else FORECAST_KINDS):   # як у маршруті цієї мови
        with st.container(key=f"nc_fc_{kind}", horizontal=True, vertical_alignment="center"):
            st.markdown(f'<div class="nc-fc-name">{html.escape(forecast_name(kind))}</div>'
                        f'<div class="nc-fc-line">{html.escape(forecast_tagline(kind))}</div>',
                        unsafe_allow_html=True)
            st.button(TF.OPEN, key=f"fc_open_{kind}", on_click=go, args=(kind,),
                      type="primary" if kind == TF.START_KIND else "secondary")     # з нього радимо почати


def route_label(key):
    """Підпис кроку в списку на телефоні: «Крок 03 з 07 · Головне: …» або «Транзити · Небо на обрану дату»."""
    if key in reading_keys:
        i = reading_keys.index(key)
        if (EN and not EN_PORTRAIT) or (ES and not ES_PORTRAIT) or (FR and not FR_PORTRAIT):       # без портрета
            return f"Крок {i:02d} з {len(reading_keys) - 1:02d} · {reading_titles[i]}"
        return f"Крок {i + 1:02d} з {len(reading_keys):02d} · {reading_titles[i]}"
    label, group = next((lbl, g) for k, lbl, g in steps if k == key)
    return label if label == group else f"{group} · {label}"


# зірочки на цьому кроці: які пункти вже в обраному (для цієї карти й цього самого розрахунку)
page_kind = next((k for v, k, _ in search_sources if v == view), None)
page_stars = (favorites.on_uids(chart_label, page_kind, current_ctx[page_kind]) if fav_allowed and page_kind
              else None)


def fav_record(e):
    """Запис «Обраного» для пункту індексу: карта, розрахунок, пункт і короткий уривок (на випадок, якщо пункт зникне)."""
    return {"chart": chart_label, "kind": e["kind"], "ctx": current_ctx[e["kind"]], "uid": e["uid"],
            "section": e["section"], "title": e["title"],
            "excerpt": favorites.excerpt(" ".join(t for _, t in e["blocks"][:2])), "paid": e["paid"]}


def fav_hidden(f):
    """Безкоштовна версія: текст пунктів повного звіту не показується навіть уривком."""
    return level == access.FREE and bool(f.get("paid"))


def open_favorite(fid):
    st.session_state["fav_open"] = fid


def draw_favorites():
    """«Обране» в лівій панелі: згортання зі списком; клік відкриває пункт, «✕» прибирає його."""
    with st.container(key="nc_favs", width="content"):
        with st.expander(TSE.FAV_TITLE, icon=":material/star:"):
            if not fav_allowed:
                st.caption(TSE.FAV_UNSAVED)
                return
            favs = favorites.for_chart(chart_label)
            if not favs:
                st.caption(TSE.FAV_EMPTY)
                return
            st.caption(TSE.FAV_COUNT.format(n=len(favs)))
            for f in favs:
                fid = favorites.fav_id(f)
                locked = level == access.FREE and f["kind"] in access.PAID_TABS
                title = f"🔒 {TSE.KIND_NAME[f['kind']]}" if locked else (f["title"] or f["section"])
                row = st.container(horizontal=True, key=f"nc_favrow_{fid}")
                row.button(title, key=f"favopen_{fid}", type="tertiary", on_click=open_favorite, args=(fid,),
                           help=None if fav_hidden(f) or not f.get("excerpt") else f["excerpt"], width="stretch")
                row.button("✕", key=f"favdel_{fid}", type="tertiary", on_click=favorites.remove, args=(fid,),
                           help=TSE.STAR_REMOVE)
                if locked:
                    note = TSE.FAV_LOCKED
                elif f["kind"] == "reading":
                    note = f["section"]
                else:
                    note = " · ".join(x for x in (f.get("ctx", {}).get("label"), f["section"]) if x)
                st.html(f'<p class="nc-fav-note">{html.escape(note)}</p>')


def draw_fav_missing(m):
    """Обраний пункт не знайшовся в розрахунку: пояснення і те, що збережено (назва й уривок)."""
    f = favorites.find(m["fid"])
    if f is None:
        return
    if m["reason"] == "locked":
        st.info(TSE.FAV_LOCKED)
        return
    with st.container(key="nc_fav_missing"):
        st.warning(TSE.FAV_MISSING_OTHER if m["reason"] == "other" else TSE.FAV_MISSING)
        head = " · ".join(x for x in (f.get("ctx", {}).get("label"), f["section"]) if x)
        kept = "" if fav_hidden(f) else f.get("excerpt", "")
        st.html(f'<div class="nc-fav-kept"><div class="nc-search-section">{html.escape(head)}</div>'
                f'<b>{html.escape(f["title"])}</b>'
                + (f'<p class="nc-hit-text">{html.escape(kept)}</p>' if kept else "") + "</div>")
        st.button(TSE.FAV_REMOVE_NOW, key="fav_missing_remove", on_click=favorites.remove, args=(m["fid"],))


def pick_topic():
    """Клік на часту тему — це запит пошуку."""
    if st.session_state.get("search_topic"):
        st.session_state["search_q"] = st.session_state["search_topic"]


def open_hit(view_key, uid, need_full):
    """Клік на результат пошуку: відкрити крок і підсвітити пункт. Якщо знайдене речення є лише в повному тексті,
    а відкрито «Коротко», — перемикаємо на «Повністю» (і кажемо про це)."""
    st.session_state["view"] = view_key
    st.session_state["flash"] = uid
    if need_full and st.session_state.get("read_mode") == READ_MODES[0]:
        st.session_state["read_mode"] = st.session_state["read_mode_last"] = READ_MODES[1]
        st.session_state["short_switched"] = True


def draw_today():
    """Картка «Сьогодні для вас» над портретом (10.12.2026, прохання користувачки): зведення дня людською мовою,
    today_card.py. Пам'ятаємо на карту й день; помилка розрахунку не ламає сторінку — картки тоді просто немає."""
    key = (chart_id(subject, lang, theme), dt.date.today())
    if st.session_state.get("today_card_key") != key:
        try:
            st.session_state["today_card"] = (en_today if EN else es_today if ES else fr_today if FR else today_card).build(subject, key[-1])
        except Exception:
            st.session_state["today_card"] = None
        st.session_state["today_card_key"] = key
    data = st.session_state.get("today_card")
    if data:
        # іспанською — посилання на «Tu mes» (з 28.12.2026, етап 5, частина 4)
        st.html(today_card.CSS + (en_today.card_html(data, TMO_EN.TITLE) if EN else
                                  es_today.card_html(data, TMO_ES.TITLE) if ES else
                                  fr_today.card_html(data, TMO_FR.TITLE) if FR else
                                  today_card.card_html(data, TIME_STEPS["month"])))


def share_key(data, name):
    theme = "dark" if site == "dark" else "light"
    return (name, share_card.PAGE_FORMAT, theme, tuple(data["keywords"]), tuple(map(tuple, data["big_three"])), LANG)


def show_share(slot, png, name):
    """Готова картинка в її місці: клік — більшою у вікні; під нею «Завантажити» й «Поділитися» (cards.share_html)."""
    slot.html(cards.share_html(png, share_card.file_name(name, share_card.PAGE_FORMAT)),
              unsafe_allow_javascript=True)


def draw_share(slot, data, name):
    """«Картинка вашої карти» на сторінці «Портрет карти» (15.12.2026, правка користувачки): ліворуч від кола,
    лише сторіз, у кольорах теми сайту. Уже намальована — одразу; ні — поки що зірочки по спіралі, а малюється
    вона наприкінці оновлення сторінки (make_share), коли решта сторінки вже на екрані. Повертає, чи треба малювати."""
    made = st.session_state.get("share_card")
    if made and made["key"] == share_key(data, name):
        show_share(slot, made["png"], name)
        return False
    slot.html(cards.share_wait_html(share_card.UI_WAIT))
    # тести вимикають малювання (кілька секунд браузера на кожну побудову карти); test_31 вмикає назад
    return os.environ.get("NATAL_SHARE_PICTURE") != "0"


def make_share(slot, subject, data, name):
    theme = "dark" if site == "dark" else "light"
    try:
        png = share_card.card_png(subject, data, name, share_card.PAGE_FORMAT, theme, LANG)
    except share_card.ShareError as e:
        slot.caption(str(e))
        return
    st.session_state["share_card"] = {"key": share_key(data, name), "png": png}
    show_share(slot, png, name)


def draw_search():
    """Сторінка пошуку: поле, часті теми, результати за розділами (назва пункту — кнопка, під нею уривок)."""
    st.html(cards.step_head_html(TSE.SEARCH_TITLE, lead=TSE.LEAD))
    st.html(cards.SEARCH_FOCUS_SCRIPT.replace("{n}", str(st.session_state.get("scroll_n", 0))),
            unsafe_allow_javascript=True)
    st.session_state.setdefault("search_q", "")
    query = st.text_input(TSE.FIELD_LABEL, key="search_q", placeholder=TSE.PLACEHOLDER)
    # тема виділена, лише поки саме вона в полі пошуку
    st.session_state["search_topic"] = query.strip() if query.strip() in TSE.TOPICS else None
    st.pills(TSE.TOPICS_LABEL, TSE.TOPICS, key="search_topic", on_change=pick_topic)
    if level == access.FREE:
        st.html(f'<p class="nc-search-note">{html.escape(TSE.FREE_NOTE)}</p>')
    else:
        missing = [f"«{TIME_STEPS[k]}»" for k, res in (("transits", tr), ("solar", sr), ("synastry", syn)) if res is None]
        if missing:
            st.html(f'<p class="nc-search-note">{html.escape(TSE.NOT_COMPUTED.format(missing=", ".join(missing)))}</p>')
    if not query.strip():
        st.caption(TSE.EMPTY_QUERY)
        return
    found = search.run(search_index, query)
    if found["no_terms"]:
        st.info(TSE.NO_TERMS)
        return
    if not found["hits"]:
        st.info(TSE.NOTHING.format(query=query.strip()))
        return
    sections = list(dict.fromkeys((h["entry"]["kind"], h["entry"]["section"]) for h in found["hits"]))
    st.markdown(TSE.FOUND.format(items=search.plural(found["total"], "пункт", "пункти", "пунктів"),
                                 sections=search.plural(len(sections), "розділі", "розділах", "розділах")))
    for word, related in search.theme_notes(found["groups"]):
        st.html(f'<p class="nc-search-note">{html.escape(TSE.THEME_NOTE.format(word=word, related=", ".join(related)))}</p>')
    if found["partial"]:
        st.html(f'<p class="nc-search-note">{html.escape(TSE.PARTIAL)}</p>')
    if found["total"] > len(found["hits"]):
        st.html(f'<p class="nc-search-note">{html.escape(TSE.MORE.format(shown=len(found["hits"])))}</p>')
    short = st.session_state.get("read_mode") == READ_MODES[0]
    last = None
    for n, hit in enumerate(found["hits"]):
        e = hit["entry"]
        if (e["kind"], e["section"]) != last:
            last = (e["kind"], e["section"])
            head = e["section"] if e["kind"] == "reading" else f"{TSE.KIND_NAME[e['kind']]} · {e['section']}"
            st.html(f'<p class="nc-search-section">{html.escape(head)}</p>')
        need_full = short and not search.visible_in_short(cards.item_html(e["item"]), hit)
        with st.container(key=f"nc_hit_{n}"):
            st.button(e["title"] or e["section"], key=f"hit_{n}", type="tertiary", on_click=open_hit,
                      args=(e["view"], e["uid"], need_full), help=TSE.OPEN_HELP)
            label = f'<span class="nc-hit-label">{html.escape(hit["label"])}:</span> ' if hit["label"] else ""
            st.html(f'<p class="nc-hit-text">{label}{hit["html"]}</p>')


with rail:
    if meta["name"] == NO_NAME and st.session_state.get("chart_entry"):     # карта без імені — пропонуємо назвати
        with st.container(key="nc_name_prompt"):
            st.html(f'<p class="nc-set-note">{NAME_PROMPT}</p>')
            st.text_input(NAME_PROMPT_LABEL, key="name_prompt", placeholder="Наприклад, Олена",
                          label_visibility="collapsed")
            st.button(NAME_PROMPT_SAVE, key="name_prompt_save", on_click=name_current_chart, width="stretch")
    if st.session_state.pop("name_saved_now", False):
        st.success(f"Збережено: {meta['name']}")
    # Один рядок: «Ваші карти», «+» (нова карта) і зірочка «Обране» (правки користувачки 11.12.2026). Розгорнуте
    # «Ваші карти» чи «Обране» випадає під рядком на всю ширину панелі (cards.ROUTE_CSS). Підписи «+» і зірочки
    # сховані з очей, але є в підказці й для читачів екрана.
    with st.container(key="nc_chartsrow", horizontal=True, vertical_alignment="top", gap="small"):
        if len(past) > 1:      # перемикач карт (своя, партнера, дитини…): один клік — і будується інша карта
            names = chart_names(past[:CHARTS_LIMIT])
            st.session_state["chart_pick"] = st.session_state.get("chart_entry") if st.session_state.get(
                "chart_entry") in names else None
            # згорнуто одним рядком (регрешн 09.12.2026): до 8 кнопок карт витісняли маршрут кроків униз панелі
            with st.container(key="nc_charts").expander(f"{CHARTS_LABEL} · {len(names)}", icon=":material/group:"):
                st.pills(CHARTS_LABEL, list(names), key="chart_pick", format_func=names.get, on_change=switch_chart,
                         args=(past,), label_visibility="collapsed",
                         help="Карти, які ви вже будували на цьому пристрої. Клік — і відкривається інша карта.")
        st.container(key="nc_newbar", width="content").button(
            NEW_CHART_BUTTON, key="start_new_chart", icon=":material/add:", on_click=start_new_chart,
            help=NEW_CHART_BUTTON)
        draw_favorites()
    # На телефоні замість довгої стрічки кнопок — один рядок-список «Крок 03 з 07 · …» (CSS ховає одне чи інше)
    with st.container(key="nc_route_mobile"):
        st.session_state["route_pick"] = view if view in step_keys else None
        st.selectbox("Крок маршруту", step_keys, key="route_pick", format_func=route_label,
                     on_change=pick_route, label_visibility="collapsed", placeholder="Оберіть крок",
                     filter_mode=None)
    with st.container(key="nc_route"):
        for sec in ROUTE_SECTIONS:
            sec_groups = [(g, items) for g, items in groups if section_of(g) == sec]
            is_open = sec in open_groups
            sec_keys = [k for _, items in sec_groups for k, _ in items]
            has_current = view in sec_keys
            rows = sec_keys[1:] if sec in HEAD_IS_PAGE else sec_keys       # рядки під назвою розділу
            arrow = ("▾ " if is_open else "▸ ") if rows else ""
            if not sec_keys:
                continue
            if sec in HEAD_IS_PAGE and view == sec_keys[0]:      # назва — сама відкрита сторінка
                st.html(f"<style>.st-key-grp_{GROUP_KEY[sec]} button {{ box-shadow: inset 3px 0 0 "
                        f"{site_theme.var('accent')}; background: {site_theme.var('current')} !important; }}</style>")
            first_label = next(label for _, items in sec_groups for _k, label in items)
            lock = TA.LOCK_ICON + " " if sec in HEAD_IS_PAGE and first_label.startswith(TA.LOCK_ICON) else ""
            st.button(arrow + lock + sec, key=f"grp_{GROUP_KEY[sec]}", type="tertiary",
                      on_click=open_section, args=(sec, sec_keys), width="stretch",
                      help=("Відкрити" if not rows else "Відкрити розділ; ще клік — згорнути")
                      + (" (тут відкритий крок)" if has_current else ""))
            if not is_open or not rows:
                continue
            with st.container(key=f"nc_sub_{GROUP_KEY[sec]}"):
                # «Прогнози» — список-вибір (22.12.2026; іспанською — з 28.12.2026, коли перекладено всі шість)
                if sec != TF.TITLE:
                    for _, items in sec_groups:
                        for key, label in items:
                            if key not in rows:
                                continue
                            st.button(label, key=f"go_{key}", type="primary" if key == view else "tertiary",
                                      on_click=go, args=(key,), width="stretch")
                    continue
                draw_forecast_route(dict(sec_groups))
    # Посилання в тексті («у кроці «Небо на обрану дату»») відкривають крок за його назвою: приховані кнопки є
    # завжди, навіть коли група кроків згорнута (cards.LINK_SCRIPT, 02.12.2026)
    with st.container(key="nc_jump"):
        _used = set()
        for _n, (title, key) in enumerate(jump_targets().items()):
            # кілька назв одного кроку (старі назви об'єднаних підрозділів транзитів) — окремі кнопки
            st.button(title, key=f"jump_{key}" if key not in _used else f"jump_{key}_{_n}", on_click=go,
                      args=(key,))
            _used.add(key)
    st.html(cards.LINK_SCRIPT, unsafe_allow_javascript=True)
    st.html(cards.WHEEL_SCRIPT, unsafe_allow_javascript=True)    # картки на колі й «Назад до кола» (12.12.2026)
    st.html(cards.TOC_SCRIPT, unsafe_allow_javascript=True)      # зміст угорі кроку (10.12.2026)
    # зірочки пунктів цього кроку: клік у тексті натискає приховану кнопку з ідентифікатором пункту (cards.STAR_SCRIPT)
    if page_stars is not None:
        with st.container(key="nc_favbtns"):
            for e in search_index:
                if e["view"] == view:
                    st.button(e["uid"], key=f"fav_{e['uid']}", on_click=favorites.toggle, args=(fav_record(e),))
        st.html(cards.STAR_SCRIPT, unsafe_allow_javascript=True)
seen.add(view)
if view in step_keys:          # куди повернутися з форми нової карти, якщо її відкрили з налаштувань
    st.session_state["last_step"] = view
# прочитані кроки — приглушений колір і тонка смужка ліворуч (замість галочки, що подовжувала назву)
st.html(cards.seen_css([k for k in seen if k != view]))
st.query_params[VIEW_PARAM] = view
if view == site_menu.CALC_VIEW:          # яка сторінка калькулятора відкрита (F5)
    st.query_params[site_menu.CALC_PARAM] = st.session_state.get("calc_page", site_menu.HOME_SLUG)
else:
    st.query_params.pop(site_menu.CALC_PARAM, None)
if st.session_state.get("shown_view") != view:      # новий крок — сторінка гортається на початок
    st.session_state["shown_view"] = view
    st.session_state["scroll_n"] = st.session_state.get("scroll_n", 0) + 1
    st.html(cards.SCROLL_TOP_SCRIPT.replace("{n}", str(st.session_state["scroll_n"])), unsafe_allow_javascript=True)
if st.session_state.get("flash"):                   # пошук чи обране відкрили пункт — гортаємо до нього й підсвічуємо
    st.session_state["flash_n"] = st.session_state.get("flash_n", 0) + 1
    st.html(cards.flash_script(st.session_state.pop("flash"), st.session_state["flash_n"]), unsafe_allow_javascript=True)


def open_saved_calc(kind):
    """Обрали збережений розрахунок — ставимо його дату / другу людину й рахуємо знову."""
    eid = st.session_state.get(f"saved_{kind}")
    entry = next((e for e in calcs.for_chart(st.session_state.get("chart_entry"), kind)
                  if calcs.entry_id(e) == eid), None)
    if entry is None:
        return
    if kind == "transits":
        st.session_state["transit_day"] = dt.date.fromisoformat(entry["day"])
        share_day(st.session_state["transit_day"], "transit_day")
    elif kind in ("month", "retro"):          # 18.12.2026; ретроградність рахується на кроці сама за датою
        key = f"{kind}_day"
        st.session_state[key] = dt.date.fromisoformat(entry["day"])
        share_day(st.session_state[key], key)
    elif kind == "year":
        st.session_state["year_day"] = dt.date.fromisoformat(entry["day"])
        share_day(st.session_state["year_day"], "year_day")
        city, home = entry.get("city"), st.session_state.get("birth_city") or {}
        other = bool(city) and (round(city["lat"], 4), round(city["lng"], 4)) != (
            round(home.get("lat", 0), 4), round(home.get("lng", 0), 4))
        st.session_state["year_mode"] = "В іншому місті" if other else "Там, де народилися"
        st.session_state["year_query"] = ""
        st.session_state["year_saved_city"] = city if other else None    # місто збереженого розрахунку
    else:
        if not any(history.label(e) == entry["other"] for e in history.load()):
            return                    # другої людини вже немає серед карт — нічого не рахуємо
        st.session_state["synastry_pick"] = entry["other"]
    st.session_state[f"recompute_{kind}"] = True


ADD_PERSON_SAVE = "Зберегти й порахувати сумісність"     # підпис кнопки (не речення)


def save_person_name(picked, field):
    """Поле «Ім'я» чи «Кого?» на кроці «Сумісність» змінили — зберегти одразу (12.12.2026). Якщо сумісність з цією
    людиною вже показано, вона перераховується з новим ім'ям."""
    other = next((e for e in history.load() if history.label(e) == picked), None)
    if other is None:
        return
    value = (st.session_state.get(f"syn_{field}_{picked}") or "").strip()
    shown = st.session_state.get("synastry_key", ())[-1:] == (picked,)
    if field == "gen":
        if value == name_cases.gen_for(other):
            return
        if "name_gen" not in other and value == name_cases.genitive(other["name"]):
            return                 # здогадку не чіпали — лишається автоматичною (і після перейменування)
        history.update(picked, name_gen=value)
    else:
        value = value or NO_NAME
        if value == other["name"]:
            return
        saved = history.update(picked, name=value)
        if saved is None:
            return
        calcs.relabel(picked, history.label(saved), saved["name"])
        favorites.relabel(picked, history.label(saved), saved["name"])
        st.session_state["synastry_pick_next"] = history.label(saved)
        st.session_state.pop("history_pick", None)    # старий підпис більше не дійсний
    st.session_state["name_saved"] = True
    if shown:
        st.session_state["recompute_synastry"] = True


def draw_add_person(expanded=False):
    """«Додати людину» на кроці «Сумісність» (09.12.2026): дані другої людини — у збережені карти, без
    перемикання з власної карти; одразу обрано її й пораховано сумісність. Місто — з бази, пояс — автоматично."""
    with st.expander(TSY.ADD_TITLE, expanded=expanded, icon=":material/person_add:"):
        a1, a2, a3 = st.columns([1.4, 1.2, 0.9])
        name = a1.text_input("Ім'я", key="add_name", placeholder=NO_NAME)
        day = a2.date_input("День народження", value=None, min_value=MIN_BIRTH, max_value=MAX_BIRTH,
                            key="add_date", format="DD.MM.YYYY")
        moment = a3.time_input("Час", value=None, step=60, key="add_time", help="Місцевий час народження.")
        query = st.text_input("Місто", key="add_query", help="Українською або латиницею.")
        missing = [w for w, empty in (("дату", day is None), ("час", moment is None), ("місто", not query.strip()))
                   if empty]
        city_label = ""
        if query.strip():
            matches = nc.search_cities(query)
            if not matches:
                st.warning(TSY.ADD_NO_CITY)
                missing.append("місто")
            else:
                labels = city_labels(matches, query)
                if st.session_state.get("add_city") not in labels:
                    st.session_state["add_city"] = labels[0]
                city_label = st.selectbox("Уточніть місто", labels, key="add_city", placeholder=SELECT_HINT)
        if missing:
            st.caption(TSY.ADD_MISSING.format(missing=", ".join(dict.fromkeys(missing))))
        st.caption(TSY.ADD_HINT)
        if not st.button(ADD_PERSON_SAVE, key="add_save", type="primary", disabled=bool(missing)):
            return
        entry = {"name": name.strip() or NO_NAME, "date": day.isoformat(), "time": moment.strftime("%H:%M"),
                 "place_mode": "Місто з бази", "query": query.strip(), "coords": "", "place_label": "",
                 "city_label": city_label}
        try:
            synastry.subject_from_entry(entry)                    # перевірка: карта рахується
        except Exception:
            st.error(TSY.ADD_FAILED)
            return
        history.add(entry, keep=tuple(x for x in (st.session_state.get("chart_entry"),) if x))
        for key in ("add_name", "add_date", "add_time", "add_query", "add_city"):
            st.session_state.pop(key, None)
        st.session_state["synastry_pick_next"] = history.label(entry)
        st.session_state["recompute_synastry"] = True
        st.rerun()


def saved_calcs_pills(kind):
    entries = calcs.for_chart(st.session_state.get("chart_entry"), kind)
    if kind == "synastry":            # друга людина має бути серед карт: інакше клік тихо рахував би іншу пару
        labels = {history.label(e) for e in history.load()}
        entries = [e for e in entries if e.get("other") in labels]
    if not entries:
        return
    options = {calcs.entry_id(e): calcs.label(e) for e in entries}
    st.session_state[f"saved_{kind}"] = None
    st.pills(SAVED_CALCS_LABEL, list(options), key=f"saved_{kind}", format_func=options.get,
             on_change=open_saved_calc, args=(kind,),
             help="Розрахунки, які ви вже робили для цієї карти. Клік — і розрахунок відкривається знову. "
                  "Видалити — у «Налаштуваннях».")


with main:
    # Верхній рядок кроку: де ви в маршруті, обсяг тексту, завантаження
    stepbar = st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute",
                           key="nc_stepbar")
    if view in reading_keys:
        pos = reading_keys.index(view)
        if pos == 0:
            minutes = cards.reading_minutes(en_portrait.portrait_html(reading["portrait"]) if EN else
                                            es_portrait.portrait_html(reading["portrait"]) if ES else
                                            fr_portrait.portrait_html(reading["portrait"]) if FR else
                                            portrait.portrait_html(reading["portrait"]))
        else:
            minutes = cards.reading_minutes(cards.section_body_html(reading["sections"][pos - 1]),
                                            short=st.session_state.get("read_mode") == READ_MODES[0])
        num, total = ((pos, len(reading_keys) - 1) if (EN and not EN_PORTRAIT) or (ES and not ES_PORTRAIT) or (FR and not FR_PORTRAIT)   # без портрета
                      else (pos + 1, len(reading_keys)))
        stepbar.html(f'<div class="nc-kicker">Крок {num:02d} / {total:02d} · ≈ {minutes} хв '
                     f'читання</div>')
    elif view in step_keys:
        stepbar.html(f'<div class="nc-kicker">{next(g for k, _, g in steps if k == view)}</div>')
    elif view == site_menu.CALC_VIEW:
        stepbar.html(f'<div class="nc-kicker">{html.escape(site_menu.SECTION_SITE)}</div>')
    else:
        stepbar.html('<div class="nc-kicker"></div>')
    tools = stepbar.container(horizontal=True, vertical_alignment="center", width="content", gap="small",
                              key="nc_tools")
    if view in reading_keys[1:] or getattr(sub_draw.get(view), "is_text", False) or (view == "year" and yr):
        tools.segmented_control("Обсяг тексту", READ_MODES, key="read_mode", on_change=read_mode_changed,
                                label_visibility="collapsed", help=SHORT_HELP)
        if st.session_state.get("read_mode") == READ_MODES[0]:
            st.html(cards.SHORT_CSS)
    if view == "chart":
        tools.download_button("⬇️ Повна карта (SVG)", svg, file_name="natal_chart.svg", mime="image/svg+xml",
                              width="content",
                              help="На сторінці показано чисте коло. У файлі SVG — повна карта: коло, списки "
                                   "планет і домів та сітка аспектів.")
    # ретроградність відкрили вперше чи змінили її дату — готовий PDF уже не той (18.12.2026)
    if "pdf" in st.session_state and st.session_state.get("pdf_extra") != (
            rt_data["start"] if rt_data is not None and "retro" in seen else None):
        st.session_state.pop("pdf", None)
    if view in ("settings", "search", site_menu.CALC_VIEW):     # службові сторінки (09.12.2026)
        pass
    elif "pdf" not in st.session_state:
        if tools.button("Підготувати PDF", width="content", key="pdf_make",
                        help=PDF_HELP_EN if EN else PDF_HELP_ES if ES or FR else PDF_HELP):
            try:
                with waiting("pdf", "Формую PDF..."):
                    # «Ваш місяць» і «Календар ретроградності» — у PDF, коли їх відкривали для цієї карти (18.12.2026)
                    rt_pdf = rt_data if "retro" in seen else None
                    if ES or FR:          # іспанською (28.12.2026) і французькою (02.01.2027) — лише перекладене: карта, тлумачення, транзити, соляр, сумісність
                        st.session_state["pdf"] = report.build_pdf(subject, aspects, svg, meta, major_only, reading,
                                                                   tr, sr, synastry=syn, year=yr, progressions=pr, month=mo,
                                                                   retro=rt_pdf,
                                                                   free=level == access.FREE, lang=LANG)
                    elif EN:              # англійською — лише перекладене: карта й тлумачення (22.12.2026)
                        st.session_state["pdf"] = report.build_pdf(subject, aspects, svg, meta, major_only, reading,
                                                                   tr, sr, synastry=syn, year=yr, progressions=pr,
                                                                   month=mo,
                                                                   retro=rt_pdf, free=level == access.FREE, en=True)
                    else:
                        st.session_state["pdf"] = report.build_pdf(subject, aspects, svg, meta, major_only, reading,
                                                                   tr, sr, syn, year=yr, progressions=pr, month=mo,
                                                                   retro=rt_pdf, free=level == access.FREE)
                    st.session_state["pdf_extra"] = rt_pdf and rt_pdf["start"]
                    st.session_state["pdf_level"] = level
                st.rerun()
            except report.PdfError as e:
                st.error(str(e))
    else:
        tools.download_button("⬇️ Завантажити PDF", st.session_state["pdf"], type="primary", width="content", key="pdf_get",
                              file_name=report.safe_filename(meta["name"]), mime="application/pdf")

    _missing = st.session_state.pop("fav_missing", None)
    if _missing:
        draw_fav_missing(_missing)
    if st.session_state.pop("short_switched", False):
        st.caption(TSE.SHORT_SWITCHED)

    if view == "settings":
        draw_settings(past)

    elif view == "search":
        draw_search()

    elif view == site_menu.CALC_VIEW:
        draw_calc()

    elif view == FORECAST_STEP:
        draw_forecasts()

    elif view == "chart":
        st.html(cards.step_head_html(CHART_STEP, lead=TN.CHART_LEAD if unknown_info else
                                     "Колесо карти і таблиці: де стоять планети, куспіди домів і аспекти між планетами."))
        left, right = st.columns([1.2, 1])
        with left:
            # коло, яке можна натискати: планета, номер дому чи лінія аспекту відкриває свій текст (06.12.2026)
            wheel_svg = wheel_map.emphasize_houses(report._fit_svg(st.session_state.get("wheel") or svg))
            # англійською — без карток аспектів на колі (їхні тексти ще українські)
            st.html(cards.wheel_html(wheel_svg, spots=wheel_spots(wheel_svg, everything=True), home="chart",
                                     hint=TN.WHEEL_HINT if unknown_info else wheel_map.HINT))
            if unknown_info:
                moon = notime.moon_span(unknown_info)
                st.caption(TN.WHEEL_NOTE.format(mid=notime.mid_text(unknown_info),
                                                moon=moon.replace(",", ".") if EN else moon))
        with right:
            # власні таблиці в стилі сайту (значки планет і знаків, моноширинні градуси) замість st.dataframe
            tables = [nc.planets_table(subject), nc.houses_table(subject),
                      nc.aspects_table(aspects, major_only, ranges=unknown_info and unknown_info["ranges"])]
            names = CHART_TABLES
            if unknown_info:            # без часу народження куспідів немає (notime.py)
                tables, names = [tables[0], tables[2]], [CHART_TABLES[0], CHART_TABLES[2]]
            for n, (tab, rows) in enumerate(zip(st.tabs(names), tables)):
                with tab:
                    st.html(cards.table_html(rows))
                    if n == len(tables) - 1:     # квінтилі й напівсекстилі — окремою таблицею під основними
                        rows = nc.minor_table(subject)
                        body = (cards.table_html(rows).replace('class="nc-table"', 'class="nc-table nc-minor-table"')
                                if rows else f'<p class="nc-set-note">{html.escape(texts_minor.TABLE_EMPTY)}</p>')
                        st.html(f'<p class="nc-set-title">{html.escape(texts_minor.TABLE_TITLE)}</p>' + body)

    elif view == "r0":
        # заголовок, картинка карти й колесо поруч, портрет — на всю ширину під ними. Картинка (сторіз 9:16) —
        # тієї ж висоти, що й коло: колонка вужча за колонку кола в 9/16 (15.12.2026)
        p_left, p_pic, p_right = st.columns([1.6, .59, 1], gap="medium", vertical_alignment="center")
        with p_left:
            st.html(cards.step_head_html(PORTRAIT_TAB, lead=reading["summary"], progress=1 / len(reading_keys)))
            if reading.get("no_time"):
                st.caption("🕰️ " + reading["no_time"])
            st.button(f"{CHART_STEP}: де стоять планети →", key="portrait_to_chart", type="tertiary",
                      on_click=go, args=("chart",))
        with p_right:
            wheel_svg = wheel_map.emphasize_houses(report._fit_svg(st.session_state.get("wheel") or svg))
            # маленьке коло — одне посилання на «Коло й таблиці» (15.12.2026, правка користувачки): точки тут
            # задрібні для пальця, а там коло велике й натискається кожна лінія
            st.html(cards.wheel_html(wheel_svg, small=True, open_step=CHART_STEP))
        with p_pic:
            share_slot = st.empty()
            if draw_share(share_slot, reading["portrait"], meta.get("name", "")):
                share_job = (share_slot, subject, reading["portrait"], meta.get("name", ""))
        draw_today()
        st.html(en_portrait.portrait_html(reading["portrait"], title=False) if EN else
                es_portrait.portrait_html(reading["portrait"], title=False) if ES else
                fr_portrait.portrait_html(reading["portrait"], title=False) if FR else
                portrait.portrait_html(reading["portrait"], title=False))

    elif view in reading_keys:
        pos = reading_keys.index(view)
        section = reading["sections"][pos - 1]
        st.html(cards.step_head_html(section["title"], progress=(pos + 1) / len(reading_keys)))
        if reading.get("no_time"):
            st.caption("🕰️ " + reading["no_time"])
        _body = cards.section_body_html(section, stars=page_stars, toc=True, toc_label=TF.TOC_LABEL)
        st.markdown(f'<div class="nc-panel">{_body}</div>',
                    unsafe_allow_html=True)
        if pos == len(reading_keys) - 1:
            st.caption(reading["disclaimer"])

    elif view in sub_draw:                       # один підрозділ транзитів / соляра / сумісності
        kind, index = view.rsplit("_", 1)
        result = {"transits": tr, "solar": sr, "synastry": syn, "progressions": pr}[kind]
        title = next(lbl for k, lbl, _ in steps if k == view)
        kicker = {"transits": (f"Transits on {tr['date_text']}" if EN else f"Tránsitos del {tr['date_text']}" if ES
                               else f"Transits du {tr['date_text']}" if FR else f"Транзити на {tr['date_text']}")
                  if tr else "",
                  "solar": sr["title"] if sr else "", "synastry": syn["title"] if syn else "",
                  "progressions": pr["title"] if pr else ""}[kind]
        st.html(cards.step_head_html(title, kicker=kicker))
        sub_draw[view]()

    elif view == "transits":
        st.html(cards.step_head_html(TIME_STEPS["transits"], lead="Небо на обрану дату відносно вашої карти і "
                                                                  "графік транзитів на 12 місяців уперед."))
        saved_calcs_pills("transits")
        t1, t2, _ = st.columns([1.1, 1.3, 0.6], vertical_alignment="bottom")
        st.session_state.setdefault("transit_day", dt.date.today())
        transit_day = t1.date_input("Транзити на дату", min_value=MIN_DAY,
                                    max_value=MAX_DAY, key="transit_day", format="DD.MM.YYYY",
                                    on_change=day_changed, args=("transit_day", "transits"),
                                    help="Небо на цю дату відносно вашої карти і таймлайн на 12 місяців уперед."
                                         + ("" if EN or LX else " " + SHARED_DAY_NOTE))
        wanted = chart_id(subject, lang, theme) + (transit_day,)
        auto = current("transits", wanted) is None       # рахуємо самі, без кнопки (регрешн 09.12.2026)
        if (t2.button(TRANSITS_BUTTON, type="secondary", width="stretch")
                or st.session_state.pop("recompute_transits", False) or auto):
            with waiting("transits", "Рахую транзити на рік уперед..."):
                compute_transits(subject, transit_day, lang, theme, save=auto_saves(auto, "transits"))
            st.rerun()     # оновити й маршрут, і кнопку PDF угорі
        tr_now = access.transits_for_level(current("transits", wanted), level)   # безкоштовно — тизер
        if tr_now is None:
            st.info("Оберіть дату й натисніть «" + TRANSITS_BUTTON + "». Буде небо на цю дату відносно вашої карти "
                    "і таймлайн транзитів на 12 місяців уперед. Підрозділи з'являться в лівій панелі.")
        else:
            if EN:          # англійські транзити (22.12.2026)
                st.header(f"Transits on {tr_now['date_text']}")
                st.html(cards.glance_html(en_transits.glance(tr_now), en_transits.TILE_TABS),
                        unsafe_allow_javascript=True)
            elif LX:        # іспанські (28.12.2026) й французькі (02.01.2027) транзити
                st.header(f"Transits du {tr_now['date_text']}" if FR else f"Tránsitos del {tr_now['date_text']}")
                st.html(cards.glance_html(X_TRANSITS.glance(tr_now), X_TRANSITS.TILE_TABS),
                        unsafe_allow_javascript=True)
            else:
                st.header(f"Транзити на {tr_now['date_text']}")
                st.html(cards.glance_html(transits.glance(tr_now), TRANSIT_TILE_TABS), unsafe_allow_javascript=True)
            st.caption(tr_now["summary"])
            if tr_now.get("no_time"):           # без часу народження (notime.py)
                st.caption("🕰️ " + tr_now["no_time"])
            if tr_now.get("free"):
                st.html(cards.locked_html(TA.LOCK_TAB["transits"][0], TA.TRANSITS_TEASER))

    elif view == "month":
        st.html(cards.step_head_html(TIME_STEPS["month"], lead=TMX.LEAD))
        saved_calcs_pills("month")
        m1, m2, _ = st.columns([1.1, 1.3, 0.6], vertical_alignment="bottom")
        st.session_state.setdefault("month_day", dt.date.today())
        month_day = m1.date_input(TMX.DAY_LABEL, min_value=MIN_DAY, max_value=MAX_DAY - dt.timedelta(days=60),
                                  key="month_day", format="DD.MM.YYYY", help=TMX.DAY_HELP if EN or LX else TMX.DAY_HELP + " " + SHARED_DAY_NOTE,
                                  on_change=day_changed, args=("month_day", "month"))
        wanted = chart_id(subject, lang, theme) + (month_day,)
        auto = current("month", wanted) is None
        if (m2.button(TMX.BUTTON, type="secondary", width="stretch")
                or st.session_state.pop("recompute_month", False) or auto):
            with waiting("month", "Рахую ваш місяць..."):
                compute_month(subject, month_day, lang, theme, save=auto_saves(auto, "month"))
            st.rerun()
        mo_now = current("month", wanted)
        if mo_now is None:
            st.info(TMX.EMPTY)
        else:
            free = level == access.FREE
            st.header(mo_now["date_text"])
            if mo_now.get("no_time"):          # без часу народження (notime.py)
                st.caption("🕰️ " + mo_now["no_time"])
            st.html(cards.MONTH_CSS + cards.month_html(
                mo_now, today=dt.date.today(), free=free,
                texts={"quiet": TMX.QUIET_DAY, "hint": TMX.HINT, "weekdays": TMX.WEEKDAYS, "legend": TMX.LEGEND}))
            st.html(cards.MONTH_SCRIPT, unsafe_allow_javascript=True)     # клік на день — без прокрутки (15.12.2026)
            if free:
                st.html(cards.locked_html(TA.LOCK_TAB["transits"][0], TMX.FREE_TEXT))
            # «у блоці «Транзити», у кроці «Небо на обрану дату»» — посилання (крок є, лише коли транзити пораховано)
            if EN:          # англійською — «Transits» і «The sky on the chosen date» (22.12.2026); друге — лише коли
                # крок є, тобто транзити пораховано (28.12.2026: інакше посилання нікуди не вело)
                links = [{"text": TMX.SLOW_LINK, "step": TIME_STEPS["transits"], "key": None}]
                if TT_EN.TODAY_TITLE in jump_targets():
                    links.append({"text": f"“{TT_EN.TODAY_TITLE}”", "step": TT_EN.TODAY_TITLE, "key": None})
                st.caption(cards.links_html(html.escape(TMX.SLOW_NOTE, quote=False), links), unsafe_allow_html=True)
            elif LX:        # іспанською й французькою — як українською: друге посилання, лише коли крок є (транзити пораховано)
                links = [{"text": TMX.SLOW_LINK, "step": TIME_STEPS["transits"], "key": None}]
                if TT_X.TODAY_TITLE in jump_targets():
                    links.append({"text": f"«\u00a0{TT_X.TODAY_TITLE}\u00a0»" if FR else f"«{TT_X.TODAY_TITLE}»",
                                  "step": TT_X.TODAY_TITLE, "key": None})
                st.caption(cards.links_html(html.escape(TMX.SLOW_NOTE, quote=False), links), unsafe_allow_html=True)
            else:
                targets = jump_targets()
                links = [{"text": "«Транзити»", "step": TIME_STEPS["transits"], "key": None}]
                if TT.TODAY_TITLE in targets:
                    links.append({"text": f"«{TT.TODAY_TITLE}»", "step": TT.TODAY_TITLE, "key": None})
                st.caption(cards.links_html(html.escape(TMX.SLOW_NOTE, quote=False), links), unsafe_allow_html=True)
            st.caption(TMX.ACCURACY)

    elif view == "retro":              # «Календар ретроградності» (08.12.2026): рахується одразу, без кнопки
        st.html(cards.step_head_html(TIME_STEPS["retro"], lead=TRX.LEAD))
        saved_calcs_pills("retro")
        r1, _ = st.columns([1.1, 1.9])
        st.session_state.setdefault("retro_day", dt.date.today())
        retro_day = r1.date_input(TRX.DAY_LABEL, min_value=MIN_DAY, max_value=MAX_DAY - dt.timedelta(days=RETRO_TAIL),
                                  key="retro_day", format="DD.MM.YYYY",
                                  help=TRX.DAY_HELP + ("" if EN or LX else " " + SHARED_DAY_NOTE),
                                  on_change=day_changed, args=("retro_day", "retro"))
        if rt_data is None or rt_data["start"] != retro_day:
            with waiting("retro", "Рахую ретроградності..."):
                rt_data = retro.page(retro_day, subject, en=RT_LANG)
        st.session_state.pop("recompute_retro", None)       # «Раніше пораховані»: дату вже поставлено
        if auto_saves(True, "retro") and chart_is_saved():   # дату обрали на цій сторінці — у «Раніше пораховані»
            calcs.add({"kind": "retro", "chart": st.session_state["chart_entry"],
                       "name": meta.get("name", ""), "day": retro_day.isoformat()})
        st.html(retro.RETRO_CSS + retro.page_html(rt_data, today=dt.date.today(), stars=page_stars))

    elif view == "year":
        st.html(cards.step_head_html(TIME_STEPS["year"], lead=TYR.LEAD))
        saved_calcs_pills("year")
        y1, y2, y3, y4 = st.container(key="nc_year_form").columns([1.35, 1.45, 1.3, 1.3],
                                                                  vertical_alignment="top")
        st.session_state.setdefault("year_day", dt.date.today())
        year_day = y1.date_input(TYR.DAY_LABEL, min_value=MIN_DAY, max_value=MAX_DAY,
                                 key="year_day", format="DD.MM.YYYY",
                                 help=TYR.DAY_HELP + ("" if EN or LX else " " + SHARED_DAY_NOTE),
                                 on_change=day_changed, args=("year_day", "year"))
        year_city = birth_city
        year_mode = y2.radio(TYR.CITY_LABEL, ["Там, де народилися", "В іншому місті"], key="year_mode",
                             help="Доми соляра залежать від місця, де ви зустрічаєте день народження.")
        if year_mode == "В іншому місті":
            year_query = y3.text_input("Місто для соляра", key="year_query")
            year_matches = nc.search_cities(year_query)
            if year_matches:
                year_labels = city_labels(year_matches, year_query)
                year_city = year_matches[year_labels.index(y3.selectbox("Уточніть місто соляра", year_labels,
                                                                       placeholder=SELECT_HINT, key="year_pick",
                                                                       on_change=mark_picked, args=("year",)))]
                year_city = {**year_city, "display": places.city_name(year_city, year_query)}
            elif st.session_state.get("year_saved_city"):
                year_city = st.session_state["year_saved_city"]
            else:
                y3.caption("Введіть назву міста. Поки місто не вибрано, огляд рахується для місця народження.")
        wanted = chart_id(subject, lang, theme) + (year_day, year_city["lat"], year_city["lng"])
        y4.markdown('<div class="nc-label-gap"></div>', unsafe_allow_html=True)
        auto = current("year", wanted) is None
        if (y4.button(TYR.BUTTON, type="secondary", width="stretch")
                or st.session_state.pop("recompute_year", False) or auto):
            with waiting("year", TYR.SPINNER):
                compute_year(subject, year_day, year_city, lang, theme, save=auto_saves(auto, "year"))
            st.rerun()
        yr_now = access.year_for_level(current("year", wanted), level)
        if yr_now is None:
            st.info(f"Оберіть дату й натисніть «{TYR.BUTTON}». Огляд охоплює рік від дня народження до наступного "
                    "й рахує соляр і транзити сам — окремо їх рахувати не потрібно.")
        else:
            st.header(yr_now["title"])
            if yr_now.get("no_time"):          # без часу народження (notime.py)
                st.caption("🕰️ " + yr_now["no_time"])
            if EN or LX:    # англійський (22.12.2026), іспанський (28.12.2026) й французький (02.01.2027) огляд року
                _TL = TYE if EN else TY_X
                st.markdown(f"**{_TL.PERIOD.format(period=yr_now['period_text'])}** · "
                            f"{_TL.PLACE.format(place=yr_now['place'])}")
                st.caption(_TL.INTRO + " " + _TL.STRIP_HINT)
            else:
                st.markdown(f"**{TYR.PERIOD.format(period=yr_now['period_text'])}** · місто: {yr_now['place']}")
                st.caption(TYR.INTRO + " " + TYR.STRIP_HINT)
            _TY = TYE if EN else TY_X if LX else TYR
            body = cards.year_html(yr_now, {"past": _TY.PAST_SUMMARY, "sample": _TY.FREE_SAMPLE,
                                            "no_events": _TY.NO_EVENTS})
            st.html(cards.YEAR_CSS + f'<div class="nc-panel">{body}</div>')

    elif view == "progressions":       # безкоштовно (рішення користувачки 07.12.2026)
        st.html(cards.step_head_html(TIME_STEPS["progressions"], lead=TPR.LEAD))
        p1, p2 = st.columns([1.1, 1.4], vertical_alignment="bottom")
        st.session_state.setdefault("progressions_day", dt.date.today())
        progressions_day = p1.date_input(TPR.DAY_LABEL, min_value=MIN_DAY, max_value=MAX_DAY, key="progressions_day",
                                         format="DD.MM.YYYY", help=TPR.DAY_HELP + ("" if EN or LX else " " + SHARED_DAY_NOTE),
                                         on_change=day_changed, args=("progressions_day",))
        wanted = chart_id(subject, lang, theme) + (progressions_day,)
        if p2.button(TPR.BUTTON, type="secondary", width="stretch") or current("progressions", wanted) is None:
            with waiting("progressions", TPR.SPINNER):
                compute_progressions(subject, progressions_day, lang, theme)
            st.rerun()
        pr_now = current("progressions", wanted)
        if pr_now is None:
            st.info(TPR.EMPTY)
        else:
            st.header(pr_now["title"])
            if pr_now.get("no_time"):          # без часу народження (notime.py)
                st.caption("🕰️ " + pr_now["no_time"])
            st.html(cards.glance_html(pr_now["glance"], (TPR_EN if pr_now.get("en") else TPR_X if pr_now.get("lang")
                                                         else TPR).TILE_TABS),
                    unsafe_allow_javascript=True)
            st.markdown(pr_now["intro"])
            st.caption(pr_now["accuracy"])

    elif view == "solar":
        st.html(cards.step_head_html(TIME_STEPS["solar"], lead="Рік від одного дня народження до наступного."))
        if level == access.FREE:            # платний розділ: лише опис повного звіту
            st.html(cards.locked_html(*TA.LOCK_TAB["solar"]))
        elif unknown_info is not None:      # без часу народження соляр не порахувати (notime.py)
            st.info(TN.SOLAR_LOCKED)
        else:
            # вирівнювання по верху: коли з'являється поле міста, сусідні поля лишаються на місці
            s1, s2, s3, s4 = st.container(key="nc_solar_form").columns([1.35, 1.45, 1.3, 1.3],
                                                                       vertical_alignment="top")
            st.session_state.setdefault("solar_day", dt.date.today())
            solar_day = s1.date_input("Соляр на рік, що містить дату",
                                      min_value=MIN_DAY, max_value=MAX_DAY, key="solar_day",
                                      format="DD.MM.YYYY", on_change=day_changed, args=("solar_day",),
                                      help="Соляр діє від одного дня народження до наступного."
                                      + ("" if EN or LX else " " + SHARED_DAY_NOTE))
            solar_mode = s2.radio("Де ви зустрічали цей день народження", ["Там, де народилися", "В іншому місті"],
                                  key="solar_mode",
                                  help="Доми соляра залежать від місця, де ви зустрічаєте день народження.")
            solar_city = birth_city
            if solar_mode == "В іншому місті":
                solar_query = s3.text_input("Місто для соляра", key="solar_query")
                solar_matches = nc.search_cities(solar_query)
                if solar_matches:
                    solar_labels = city_labels(solar_matches, solar_query)      # назви українською, як у формі
                    solar_city = solar_matches[solar_labels.index(s3.selectbox("Уточніть місто соляра", solar_labels, placeholder=SELECT_HINT))]
                    solar_city = {**solar_city, "display": places.city_name(solar_city, solar_query)}
                else:
                    s3.caption("Введіть назву міста. Поки місто не вибрано, соляр рахується для місця народження.")
            wanted = chart_id(subject, lang, theme) + (solar_day, solar_city["lat"], solar_city["lng"])
            s4.markdown('<div class="nc-label-gap"></div>', unsafe_allow_html=True)   # кнопка — на рівні полів
            if s4.button(SOLAR_BUTTON, type="secondary", width="stretch") or current("solar", wanted) is None:
                with waiting("solar", "Рахую соляр..."):
                    compute_solar(subject, solar_day, solar_city, lang, theme)
                st.rerun()
            sr_now = current("solar", wanted)
            if sr_now is None:
                st.info("Оберіть дату й місто та натисніть «" + SOLAR_BUTTON + "». Соляр описує рік від одного дня "
                        "народження до наступного. Підрозділи з'являться в лівій панелі.")
            else:
                st.header(sr_now["title"])
                if EN or LX:    # англійський соляр (22.12.2026), іспанський (28.12.2026), французький (02.01.2027)
                    _so = en_solar if EN else X_SOLAR
                    st.html(cards.glance_html(_so.glance(sr_now), _so.TILE_TABS),
                            unsafe_allow_javascript=True)
                    st.markdown(f"**{_so.PERIOD.format(period=sr_now['period_text'])}** {sr_now['moment_text']}")
                else:
                    st.html(cards.glance_html(solar.glance(sr_now), SOLAR_TILE_TABS), unsafe_allow_javascript=True)
                    st.markdown(f"**Діє {sr_now['period_text']}.** {sr_now['moment_text']}")
                st.caption(sr_now["summary"] + " " + sr_now["place_note"])

    elif view == "synastry":
        st.html(cards.step_head_html(TIME_STEPS["synastry"], lead="Ваша карта поруч із картою іншої людини."))
        if level == access.FREE:            # платний розділ: лише опис повного звіту
            st.html(cards.locked_html(*TA.LOCK_TAB["synastry"]))
        else:
            others = [e for e in history.load() if history.label(e) != st.session_state.get("chart_entry")]
            if not others:
                st.info(TSY.PICK_EMPTY)
                draw_add_person(expanded=True)
            else:
                saved_calcs_pills("synastry")
                names = chart_names(others)
                if "synastry_pick_next" in st.session_state:                # після перейменування — нова назва
                    st.session_state["synastry_pick"] = st.session_state.pop("synastry_pick_next")
                if st.session_state.get("synastry_pick") not in names:     # карту перейменували або видалили
                    st.session_state.pop("synastry_pick", None)
                # без порожньої колонки, а підписи кнопок переносяться (cards.WRAP_BUTTONS_CSS): на вікні ~800 px
                # «Розрахувати сумісність» і «Ім'я в текстах» обрізалися (26.11.2026)
                y1, y2 = st.container(key="nc_syn_pick").columns([1.5, 1.1], vertical_alignment="bottom")
                picked = y1.selectbox(TSY.PICK_LABEL, list(names), format_func=names.get, key="synastry_pick",
                                      help="Карти, які ви вже будували на цьому пристрої.", placeholder=SELECT_HINT)
                other = next(e for e in others if history.label(e) == picked)
                # Ім'я й «Кого?» — поля одразу на сторінці, без спливного вікна (правка користувачки 12.12.2026);
                # зберігаються самі, щойно поле змінили (Enter або клік поза полем)
                n1, n2 = st.container(key="nc_syn_names").columns(2, vertical_alignment="bottom")
                n1.text_input(TSY.NAME_EDIT_NAME, value="" if other["name"] == NO_NAME else other["name"],
                              placeholder=NO_NAME, key=f"syn_name_{picked}", help=TSY.NAME_EDIT_NAME_HELP,
                              on_change=save_person_name, args=(picked, "name"))
                # «Кого?» одразу заповнене здогадкою з імені карти; людина може змінити або очистити (12.12.2026)
                if LANG == "uk":  # іншими мовами ім'я не відмінюється — поля «Кого?» немає
                    n2.text_input(TSY.NAME_EDIT_GEN, value=name_cases.gen_for(other), placeholder="Олени",
                                  help=TSY.NAME_EDIT_GEN_HELP, key=f"syn_gen_{picked}",
                                  on_change=save_person_name, args=(picked, "gen"))
                if st.session_state.pop("name_saved", False):
                    st.caption("✓ " + TSY.NAME_EDIT_SAVED)
                if other["name"] == NO_NAME:
                    st.caption(TSY.NONAME_HINT)
                draw_add_person()
                wanted = chart_id(subject, lang, theme) + (picked,)
                if y2.button(TSY.PICK_BUTTON, type="primary" if current("synastry", wanted) is None else "secondary",
                             width="stretch") or st.session_state.pop("recompute_synastry", False):
                    try:
                        with waiting("synastry", "Рахую сумісність..."):
                            compute_synastry(subject, other, names[picked], lang, theme)
                        st.rerun()
                    except ValueError as e:
                        st.error(f"Не вдалося побудувати карту цієї людини: {e}")
                    except Exception:                      # непередбачене від бібліотеки — зрозуміле повідомлення
                        st.error("Не вдалося порахувати сумісність для цієї пари. Перевірте дані народження другої "
                                 "людини через «Змінити дані» або спробуйте іншу систему домів.")
                syn_now = current("synastry", wanted)
                if syn_now is None:
                    st.info(TSY.PICK_HINT)
                else:
                    st.header(syn_now["title"])
                    if syn_now.get("no_time"):          # без часу народження (notime.py)
                        st.caption("🕰️ " + syn_now["no_time"])
                    if ES or FR:
                        _SY = SY_ES if ES else SY_FR
                        tiles = (es_synastry if ES else fr_synastry).glance(syn_now)
                        tile_tabs = dict(zip([t for t, _ in tiles], [_SY.OVERVIEW_TITLE] + [_SY.ASPECTS_TITLE] * 3))
                        st.html(cards.glance_html(tiles, tile_tabs), unsafe_allow_javascript=True)
                    elif EN:
                        tiles = en_synastry.glance(syn_now)
                        tile_tabs = dict(zip([t for t, _ in tiles], [ES_T.OVERVIEW_TITLE] + [ES_T.ASPECTS_TITLE] * 3))
                        st.html(cards.glance_html(tiles, tile_tabs), unsafe_allow_javascript=True)
                    else:
                        st.html(cards.glance_html(synastry.glance(syn_now), SYNASTRY_TILE_TABS),
                                unsafe_allow_javascript=True)
                    st.caption(syn_now["summary"])

    # Назад / далі по маршруту
    if view in step_keys:
        i = step_keys.index(view)

        def nav_label(j):
            """Підпис кнопки «Назад / Далі». Крок з іншої групи маршруту — назвою групи: «Дата й підсумок» чи
            «Рік і підсумок» без контексту не кажуть, куди веде кнопка (регрешн 09.12.2026)."""
            k, label, g = steps[j]
            if g != steps[i][2] and g in GROUP_KEY and (GROUP_KEY[g] in TIME_STEPS or g == TF.TITLE):
                return g
            return label

        nav = st.container(horizontal=True, key="nc_stepnav", vertical_alignment="center")
        if i > 0:
            nav.button(f"← {nav_label(i - 1)}", key="nav_prev", on_click=go, args=(step_keys[i - 1],))
        else:
            nav.html("<div></div>")
        if i < len(steps) - 1:
            nav.button(f"Далі: {nav_label(i + 1)} →", key="nav_next", type="primary", on_click=go,
                       args=(step_keys[i + 1],))

# Зміни, зроблені під час цього оновлення сторінки, — одразу в браузер (на сайті; на комп'ютері нічого не робить).
store.sync("end")
# Картинка карти на «Портреті» малюється останньою (кілька секунд): сторінка вже на екрані, на місці картинки
# поки що кружляють зірочки (15.12.2026)
if share_job:
    make_share(*share_job)
