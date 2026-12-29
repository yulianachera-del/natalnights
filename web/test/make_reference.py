"""Еталон для ephemeris.test.ts: положення з нинішньої програми (Kerykeion) опівдні за Києвом на 240 дат.

Запуск з кореня репозиторію: python web/test/make_reference.py
"""
import datetime as dt
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import natal_core as nc  # noqa: E402

POINTS = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "chiron",
          "mean_north_lunar_node", "mean_lilith"]
city = {**nc.search_cities("Київ")[0], "display": "Київ"}
rnd = random.Random(20261229)
rows = []
for _ in range(240):
    day = dt.date(1900, 1, 1) + dt.timedelta(days=rnd.randrange(200 * 365))
    subject = nc.build_chart_for_city("A", dt.datetime(day.year, day.month, day.day, 12), city, draw=False)[0]
    points = [getattr(subject, name) for name in POINTS]
    rows.append({"date": day.isoformat(), "utc": subject.iso_formatted_utc_datetime,
                 "lon": [round(p.abs_pos, 5) for p in points], "retro": [bool(p.retrograde) for p in points]})
Path(__file__).with_name("kerykeion-noon-kyiv.json").write_text(
    json.dumps({"points": POINTS, "rows": rows}, separators=(",", ":")), encoding="utf-8")
