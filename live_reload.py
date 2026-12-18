"""Підхоплює змінені файли проєкту без перезапуску застосунку.

Streamlit при кожному оновленні сторінки перечитує лише app.py, а модулі поруч (natal_core.py, transits.py…)
лишаються в пам'яті такими, якими були під час запуску. Якщо файл змінили, нова сторінка зустрічається зі
старим модулем — і падає. Тут кожен модуль проєкту, чий файл змінився відтоді, як його завантажили,
перечитується на місці (importlib.reload), у порядку залежностей: спершу тексти й довідники, потім ті,
хто ними користується.
"""
import importlib
import os
import sys

# від «листків» до тих, що імпортують інших
ORDER = ["store", "quiet_logs", "sky", "site_theme", "brand", "ads", "legal", "site_menu", "tz_history", "chart_lang", "chart_style", "places", "name_cases", "texts_notime", "natal_core", "notime", "why", "why_time", "favorites",
         "texts_base", "texts_core", "texts_houses", "texts_aspects", "texts_houses_chart", "texts_transits",
         "texts_solar", "texts_synastry", "texts_access", "texts_figures", "texts_detail", "texts_practice", "texts_big3", "texts_big3_pairs", "texts_base_art", "texts_houses_art", "texts_transits_art", "texts_transits_ties", "texts_transits_scenes", "texts_transits_steps", "texts_solar_art", "texts_solar_more", "texts_minor", "texts_month", "texts_retro", "texts_year", "texts_progressions", "texts_forecasts", "texts_today", "texts_search", "texts_library", "interpret_texts", "interpret", "chart_base", "houses", "minor_reading", "notime_reading", "glossary", "emphasis", "glyphs", "emblems_big3", "emblems", "elements_view", "synastry_view",
         "natal_links", "transits", "month", "retro", "timeline", "solar", "year", "progressions", "synastry", "portrait", "share_card", "sky_panel", "sky_today", "today_card", "wheel_map", "search", "cards", "access", "history", "calcs", "settings", "report",
         "texts_seo", "seo_library", "seo_site", "server"]   # сайт для пошуковиків і спільний запуск (застосунок їх не імпортує)
MARK = "__natal_loaded_mtime__"


def _mtime(module):
    try:
        return os.path.getmtime(module.__file__)
    except (OSError, TypeError, AttributeError):
        return None


def refresh(fresh=()):
    """Перечитує змінені модулі. fresh — модулі, щойно завантажені в цьому ж оновленні сторінки: вони
    актуальні, їх лише позначаємо. Модуль без позначки, завантажений раніше (наприклад, до появи цього
    механізму), перечитується один раз — так точно не лишиться старого коду. Повертає список перечитаних."""
    stale = []
    for name in ORDER:
        module = sys.modules.get(name)
        if module is None:
            continue
        current = _mtime(module)
        if name in fresh and getattr(module, MARK, None) is None:
            setattr(module, MARK, current)
            continue
        if current is not None and getattr(module, MARK, None) != current:
            stale.append(name)
    if not stale:
        return []
    # якщо змінився модуль, перечитуємо і всіх, хто йде після нього: у них можуть бути
    # імпорти виду «from X import Y», що тримають старі об'єкти
    first = min(ORDER.index(n) for n in stale)
    reloaded = []
    for name in ORDER[first:]:
        module = sys.modules.get(name)
        if module is None:
            continue
        importlib.reload(module)
        setattr(module, MARK, _mtime(module))
        reloaded.append(name)
    return reloaded
