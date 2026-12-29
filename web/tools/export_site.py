"""Переносить у новий сайт те, що досі живе в Python-версії: тексти, оформлення, скрипт сторінок, міста, картинки.

Потрібен, поки поруч працюють обидві версії: правки роблять у старій, а сюди їх приносить цей скрипт. Після переїзду
джерелом стануть самі файли у web/, і скрипт разом із Python-файлами можна прибрати.

Запуск з кореня репозиторію:  python web/tools/export_site.py          — записати
                              python web/tools/export_site.py --check  — лише перевірити, чи нічого не розійшлося
                              python web/tools/export_site.py --og     — ще й перемалювати картинки прев'ю (потрібен Chromium)
"""
import importlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "web"
sys.path.insert(0, str(ROOT))

# файл без розширення: (модуль Python, мова). Назва файлу — назва модуля без «texts_» і «_en».
MODULES = ["texts_seo", "texts_library", "texts_library_houses", "texts_library_house_signs", "texts_library_points",
           "texts_retro"]
UK_ONLY = ["texts_core", "texts_points"]
EN_ONLY = ["texts_signs_en"]
# службові таблиці старих тестів — на сайт не потрапляють
SKIP = {"FRAGMENT_TABLES", "FRAGMENT_KEYS"}


def plain(value, where):
    """Значення Python → те, що вміє JSON. Ключі-кортежі зливаються через «:», множини — у впорядкований список."""
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, (list, tuple)):
        return [plain(v, where) for v in value]
    if isinstance(value, (set, frozenset)):
        return sorted(plain(v, where) for v in value)
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            key = ":".join(map(str, k)) if isinstance(k, tuple) else str(k)
            assert key not in out, f"{where}: два однакові ключі {key}"
            out[key] = plain(v, where)
        return out
    raise TypeError(f"{where}: {type(value).__name__} не переноситься")


def constants(module):
    import types
    out = {}
    for name, value in vars(module).items():
        if not name.isupper() or name.startswith("_") or name in SKIP or isinstance(value, (types.ModuleType,)):
            continue
        out[name] = plain(value, f"{module.__name__}.{name}")
    return out


def names_uk():
    """Назви, які в програмі лежать не в текстах, а поруч із логікою."""
    import glyphs
    import interpret
    import natal_core as nc
    import places
    import sky_today
    import texts_transits
    return {"PLANET": dict(nc.PLANET_UK), "ASPECT": dict(nc.ASPECTS_UK), "SIGN_FORMS": glyphs.SIGN_FORMS,
            "SIGN_LOC": interpret.SIGN_LOC, "MONTHS_GEN": texts_transits.MONTHS_GEN, "PHASES": sky_today.PHASES,
            "PHASE_MOOD": sky_today.PHASE_MOOD, "MOON_MOOD": sky_today.MOON_MOOD, "COUNTRY": places.COUNTRY_UK}


def texts():
    jobs = [("uk", m, m) for m in MODULES + UK_ONLY]
    jobs += [("en", m, m + "_en") for m in MODULES] + [("en", m.removesuffix("_en"), m) for m in EN_ONLY]
    for lang, name, module in jobs:
        yield f"{lang}/{name.removeprefix('texts_')}.json", constants(importlib.import_module(module))
    yield "uk/names.json", plain(names_uk(), "names")
    for lang, module in (("uk", "legal"), ("en", "legal_en")):
        yield f"{lang}/legal.json", plain(legal(importlib.import_module(module)), module)


def cities():
    """Міста для калькуляторів кутів: пояси, рядки «назви;країна;широта;довгота;№ пояса», назви країн."""
    import seo_site
    zones, rows, names = seo_site.cities_rows()
    return {"z": zones, "c": "\n".join(rows), "n": names}


def files():
    """Усі файли: шлях від web/ → вміст (bytes)."""
    import seo_site

    def as_json(data):
        return (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode()
    for name, data in texts():
        yield f"src/texts/{name}", as_json(data)
    yield "src/data/cities.json", as_json(cities())
    yield "src/styles/theme.css", seo_site.theme_css().encode()
    yield "src/styles/site.css", (ROOT / "seo_assets" / "site.css").read_bytes()
    yield "src/scripts/zirnyk.js", (ROOT / "seo_assets" / "zirnyk.js").read_bytes()
    for f in sorted((ROOT / "static" / "sky").iterdir()):
        if f.stem.split("-")[0] in ("sky", "stars") and f.stem.split("-")[-1] in ("light", "dark"):
            yield f"public/assets/sky/{f.name}", f.read_bytes()
    for f in sorted((ROOT / "static" / "fonts").iterdir()):
        if f.name.startswith("IBMPlex-") or f.suffix == ".txt":
            yield f"public/fonts/{f.name}", f.read_bytes()


def og_images():
    """Картинки прев'ю посилань малює og_image.py через Chromium."""
    import seo_site
    with tempfile.TemporaryDirectory() as folder:
        seo_site.OUT = Path(folder)
        seo_site.make_og()
        assert seo_site.OG, "Chromium не знайдено — картинок немає"
        for f in sorted((seo_site.OUT / "og").iterdir()):
            yield f"src/assets/og/{f.name}", f.read_bytes()


def legal(module):
    """Правові тексти збирають функції: беремо обидва варіанти — без реклами й з нею (ads.enabled)."""
    import ads
    was = ads.enabled
    out = {}
    try:
        for name, on in (("plain", False), ("ads", True)):
            ads.enabled = lambda on=on: on
            out[name] = {"privacy": module.privacy_md(), "terms": module.terms_md()}
    finally:
        ads.enabled = was
    for page in ("PRIVACY", "TERMS"):
        title = getattr(module, page + "_TITLE")
        out[page.lower()] = {"slug": getattr(module, page + "_SLUG"), "title": title,
                             "description": module.page_description(title)}
    return out


def main():
    check = "--check" in sys.argv
    stale = []
    for name, data in files():
        path = WEB / name
        if path.is_file() and path.read_bytes() == data:
            continue
        stale.append(name)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if check and stale:
        sys.exit("Розійшлося з Python-версією: " + ", ".join(stale))
    if "--og" in sys.argv:
        for name, data in og_images():
            (WEB / name).parent.mkdir(parents=True, exist_ok=True)
            (WEB / name).write_bytes(data)
            stale.append(name)
    print(f"Оновлено файлів: {len(stale)}" if stale else "Усе збігається")


if __name__ == "__main__":
    main()
