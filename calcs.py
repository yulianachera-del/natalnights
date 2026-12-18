"""Збережені розрахунки (25.11.2026): транзити «Олена — транзити на 23.11.2026» і сумісність «Олена і Василь».

Як і карти (history.py), зберігаються лише на цьому комп'ютері: %LOCALAPPDATA%\\NatalChart\\calcs.json (не OneDrive).
Зберігаються лише вхідні дані (чия карта, дата, з ким), а не результат: відкрити збережений розрахунок —
порахувати його знову (бібліотека рахує кілька секунд). Шлях можна змінити змінною NATAL_CALCS (так роблять тести).
"""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path

import store

LIMIT = 30
KINDS = ("transits", "synastry", "year", "month", "retro")   # year — «Рік по місяцях» (06.12.2026);
# month — «Ваш місяць», retro — «Календар ретроградності» (18.12.2026, регрешн: їх не було в «Раніше пораховані»)


def path():
    custom = os.environ.get("NATAL_CALCS")
    if custom:
        return Path(custom)
    base = os.environ.get("LOCALAPPDATA") or str(Path.home())
    return Path(base) / "NatalChart" / "calcs.json"


def load():
    try:
        data = json.loads(store.read("calcs", path()) or "")
        return [e for e in data if isinstance(e, dict) and e.get("kind") in KINDS and e.get("chart")]
    except (OSError, ValueError):
        return []


def _save(entries):
    try:
        store.write("calcs", path(), json.dumps(entries, ensure_ascii=False, indent=1))
    except OSError:
        pass


def entry_id(entry):
    raw = "|".join(str(entry.get(k, "")) for k in ("kind", "chart", "day", "other"))
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10]


def add(entry):
    """Додає розрахунок нагору; той самий (та сама карта, дата / друга людина) не дублюється."""
    entries = [e for e in load() if entry_id(e) != entry_id(entry)]
    entries.insert(0, entry)
    _save(entries[:LIMIT])
    return entries[:LIMIT]


def remove(eid):
    entries = [e for e in load() if entry_id(e) != eid]
    _save(entries)
    return entries


def remove_for_chart(chart_label):
    """Карту видалили — її розрахунки (і як першої, і як другої людини) більше не потрібні."""
    entries = [e for e in load() if e["chart"] != chart_label and e.get("other") != chart_label]
    _save(entries)
    return entries


def relabel(old_label, new_label, new_name):
    """Карту перейменували (26.11.2026): її розрахунки — і як першої, і як другої людини — переходять на новий
    підпис, щоб не загубитися в «Раніше пораховані» й не вести на стару назву."""
    entries = load()
    for e in entries:
        if e["chart"] == old_label:
            e["chart"], e["name"] = new_label, new_name
        if e.get("other") == old_label:
            e["other"], e["other_name"] = new_label, new_name
    unique = {}
    for e in entries:                       # після перейменування два записи могли стати однаковими
        unique.setdefault(entry_id(e), e)
    _save(list(unique.values()))


def clear():
    try:
        store.delete("calcs", path())
    except OSError:
        pass


def label(entry):
    """«Олена — транзити на 23.11.2026» / «Олена і Василь — сумісність»."""
    if entry["kind"] == "transits":
        day = dt.date.fromisoformat(entry["day"]).strftime("%d.%m.%Y")
        return f"{entry['name']} — транзити на {day}"
    if entry["kind"] == "month":
        day = dt.date.fromisoformat(entry["day"]).strftime("%d.%m.%Y")
        return f"{entry['name']} — ваш місяць від {day}"
    if entry["kind"] == "retro":
        day = dt.date.fromisoformat(entry["day"]).strftime("%d.%m.%Y")
        return f"{entry['name']} — календар ретроградності на {day}"
    if entry["kind"] == "year":
        place = f", {entry['place']}" if entry.get("place") else ""
        return f"{entry['name']} — рік по місяцях {entry.get('years', entry['day'][:4])}{place}"
    return f"{entry['name']} і {entry.get('other_name', '?')} — сумісність"


def for_chart(chart_label, kind):
    return [e for e in load() if e["chart"] == chart_label and e["kind"] == kind]
