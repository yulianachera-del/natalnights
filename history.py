"""Раніше введені дані народження — щоб застосунок підказував їх знову на цьому самому комп'ютері.

Файл лежить у локальній папці Windows (%LOCALAPPDATA%\\NatalChart), а не в OneDrive: так дані не
розходяться на інші пристрої. Зберігаються лише поля форми; нічого нікуди не надсилається.
Шлях можна змінити змінною середовища NATAL_HISTORY (так роблять тести, щоб не чіпати справжню історію).
"""
import hashlib
import json
import os
from pathlib import Path

import store

LIMIT = 20
FIELDS = ("name", "date", "time", "place_mode", "query", "coords", "place_label", "city_label")
EXTRA = ("name_gen",)          # необов'язкове: ім'я в родовому відмінку («Олени») для текстів сумісності


def path():
    custom = os.environ.get("NATAL_HISTORY")
    if custom:
        return Path(custom)
    base = os.environ.get("LOCALAPPDATA") or str(Path.home())
    return Path(base) / "NatalChart" / "history.json"


TIME = "tz"          # необов'язкове: ручний пояс або другий раз повтореної години (natal_core.clean_tz)


def load():
    try:
        data = json.loads(store.read("history", path()) or "")
        return [e for e in data if isinstance(e, dict) and all(k in e for k in FIELDS)]
    except (OSError, ValueError):
        return []


def _key(entry):
    return tuple(entry[k] for k in FIELDS if k != "city_label")


def _trim(entries, keep=()):
    """Не більше LIMIT записів: зайві — найдавніші, крім записів із підписами keep."""
    entries = list(entries)
    while len(entries) > LIMIT:
        extra = next((i for i in range(len(entries) - 1, 0, -1) if label(entries[i]) not in keep), len(entries) - 1)
        entries.pop(extra)
    return entries


def would_drop(entry, keep=()):
    """Записи, які зникнуть через межу LIMIT, якщо додати entry (щоб попередити про це заздалегідь)."""
    entries = [entry] + [e for e in load() if _key(e) != _key(entry)]
    left = _trim(entries, keep)
    return [e for e in entries if not any(e is x for x in left)]


def add(entry, keep=()):
    """Додає запис нагору; такий самий запис (ті самі дані) не дублюється. Повертає новий список.
    keep — підписи записів, які не можна витіснити через межу LIMIT (попередня карта, 01.12.2026)."""
    tz = entry.get(TIME)
    entry = {k: entry.get(k, "") for k in FIELDS}
    if tz:                       # пояс — завжди від останньої побудови: повернули «автоматично» — його немає
        entry[TIME] = tz
    old = load()
    same = next((e for e in old if _key(e) == _key(entry)), None)
    if same is not None:         # ті самі дані — зберігаємо додане раніше (ім'я в родовому відмінку)
        entry.update({k: same[k] for k in EXTRA if k in same})
    entries = [entry] + [e for e in old if _key(e) != _key(entry)]
    entries = _trim(entries, keep)
    _save(entries)               # немає доступу до папки — застосунок працює й без історії
    return entries


def update(entry_label, name=None, name_gen=None):
    """Змінює ім'я запису та/або його родовий відмінок. Повертає оновлений запис (або None)."""
    entries, found = load(), None
    for e in entries:
        if label(e) == entry_label:
            if name is not None:
                e["name"] = name
            if name_gen is not None:     # порожнє теж зберігаємо: людина очистила поле — здогадки не треба
                e["name_gen"] = name_gen     # (name_cases.gen_for, 12.12.2026)
            found = e
            break
    if found is not None:          # якщо після перейменування запис збігся з іншим — лишаємо один
        entries = [e for e in entries if e is found or _key(e) != _key(found)]
        _save(entries)
    return found


def _save(entries):
    try:
        store.write("history", path(), json.dumps(entries, ensure_ascii=False, indent=1))
    except OSError:
        pass


def remove(entry_label):
    """Прибирає один запис (за його підписом у списку). Решта лишається як була. Повертає новий список."""
    entries = [e for e in load() if label(e) != entry_label]
    _save(entries)
    return entries


def clear():
    try:
        store.delete("history", path())
    except OSError:
        pass


def entry_id(entry):
    """Короткий знеособлений ідентифікатор запису для адреси сторінки (без імені й дати в URL)."""
    return hashlib.sha1(label(entry).encode("utf-8")).hexdigest()[:10]


def find_by_id(entry_id_, entries=None):
    return next((e for e in (load() if entries is None else entries) if entry_id(e) == entry_id_), None)


def label(entry):
    """«Марія · 15.03.1990 08:00 · Львів» — так запис видно у списку."""
    y, m, d = entry["date"].split("-")
    place = entry["query"] if entry["place_mode"] == "Місто з бази" else (entry["place_label"] or entry["coords"])
    return f"{entry['name']} · {d}.{m}.{y} {entry['time']} · {place}"
