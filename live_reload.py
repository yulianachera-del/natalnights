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
ORDER = ["store", "i18n", "quiet_logs", "sky", "site_theme", "brand", "ads", "stats", "legal", "site_menu", "tz_history", "chart_lang", "chart_style", "places", "name_cases", "texts_notime", "natal_core", "notime", "why", "why_time", "favorites",
         "texts_base", "texts_core", "texts_houses", "texts_aspects", "texts_houses_chart", "texts_transits",
         "texts_solar", "texts_synastry", "texts_access", "texts_figures", "texts_detail", "texts_practice", "texts_big3", "texts_big3_pairs", "texts_base_art", "texts_houses_art", "texts_transits_art", "texts_transits_ties", "texts_transits_scenes", "texts_transits_steps", "texts_solar_art", "texts_solar_more", "texts_minor", "texts_month", "texts_retro", "texts_year", "texts_progressions", "texts_forecasts", "texts_today", "texts_search", "texts_library", "texts_library_houses", "texts_library_house_signs", "interpret_texts", "interpret", "texts_points", "chart_base", "houses", "minor_reading", "notime_reading", "glossary", "emphasis", "glyphs", "emblems_big3", "emblems", "elements_view", "synastry_view",
         "natal_links", "transits", "month", "retro", "timeline", "solar", "year", "progressions", "synastry", "portrait", "share_card", "sky_panel", "sky_today", "today_card", "wheel_map", "search", "cards", "access", "history", "calcs", "settings", "accounts", "report",
         "texts_seo", "texts_seo_en", "texts_signs_en", "legal_en", "texts_seo_es", "texts_signs_es", "legal_es", "texts_seo_fr", "texts_signs_fr", "legal_fr", "texts_library_points", "texts_library_en_combos", "texts_library_en", "texts_library_houses_en", "texts_library_house_signs_en", "texts_library_points_en", "texts_library_symbols", "texts_library_symbols_en", "texts_library_es_combos", "texts_library_es", "texts_library_houses_es", "texts_library_house_signs_es", "texts_library_points_es", "texts_library_symbols_es", "texts_library_fr_combos", "texts_library_fr", "texts_library_houses_fr", "texts_library_house_signs_fr", "texts_library_points_fr", "texts_library_symbols_fr", "texts_retro_en", "texts_month_en", "texts_transits_en", "texts_transits_ties_en", "texts_transits_scenes_en", "texts_transits_steps_en", "texts_links_en", "texts_solar_en", "texts_solar_art_en", "texts_solar_more_en", "texts_year_en", "texts_progressions_en", "texts_forecasts_en", "texts_access_en", "texts_app_en", "texts_big3_en", "texts_big3_pairs_en", "texts_base_en", "texts_balance_en", "texts_planets_en", "texts_houses_en", "texts_aspects_en", "texts_minor_en", "texts_portrait_en", "texts_today_en", "texts_share_en", "texts_notime_en", "texts_synastry_en", "en_reading", "en_big3", "en_base", "en_balance", "en_planets", "en_houses", "en_minor", "en_aspects", "en_portrait", "en_today", "en_notime", "en_synastry", "en_month", "en_links", "en_transits", "en_solar", "en_year", "en_progressions", "texts_retro_es", "texts_month_es", "texts_transits_es", "texts_transits_ties_es", "texts_transits_scenes_es", "texts_transits_steps_es", "texts_links_es", "texts_access_es", "texts_solar_es", "texts_year_es", "texts_progressions_es", "texts_forecasts_es", "texts_solar_art_es", "texts_solar_more_es", "texts_app_es", "es_reading", "texts_synastry_fr", "texts_retro_fr", "texts_month_fr", "texts_transits_fr", "texts_transits_ties_fr", "texts_transits_scenes_fr", "texts_transits_steps_fr", "texts_links_fr", "texts_access_fr", "texts_solar_fr", "texts_year_fr", "texts_progressions_fr", "texts_forecasts_fr", "texts_solar_art_fr", "texts_solar_more_fr", "texts_app_fr", "fr_reading", "texts_big3_fr", "texts_big3_pairs_fr", "fr_big3", "texts_planets_fr", "texts_base_fr", "texts_balance_fr", "fr_base", "fr_balance", "fr_planets", "texts_houses_fr", "fr_houses", "texts_minor_fr", "fr_minor", "texts_aspects_fr", "fr_aspects", "texts_portrait_fr", "fr_portrait", "texts_today_fr", "texts_share_fr", "fr_today", "texts_notime_fr", "fr_notime", "texts_big3_es", "texts_big3_pairs_es", "es_big3", "texts_planets_es", "texts_base_es", "es_base", "texts_balance_es", "es_balance", "es_planets", "texts_houses_es", "es_houses", "texts_minor_es", "es_minor", "texts_aspects_es", "es_aspects", "texts_portrait_es", "es_portrait", "texts_today_es", "texts_share_es", "es_today", "texts_notime_es", "es_notime", "texts_synastry_es", "es_synastry", "fr_synastry", "fr_month", "fr_links", "fr_transits", "fr_solar", "fr_year", "fr_progressions", "es_month", "es_links", "es_transits", "es_solar", "es_year", "es_progressions", "seo_library", "og_image", "seo_site", "server"]   # сайт для пошуковиків і спільний запуск (застосунок їх не імпортує)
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
