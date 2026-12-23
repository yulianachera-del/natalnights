"""Транзити: планети неба відносно карти народження.

Усі положення, аспекти й дати рахує бібліотека (Kerykeion): EphemerisDataFactory дає небо на кожен день,
TransitsTimeRangeFactory знаходить, коли аспект входить в орбіс (3°), коли він точний і коли виходить,
AspectsFactory.dual_chart_aspects — аспекти на саму дату. Тут лише групування проходів, вибір текстів
і оформлення. Тексти — у texts_transits.py.
"""
import logging
from contextlib import contextmanager
from datetime import date, datetime, timedelta, timezone

from kerykeion import AstrologicalSubjectFactory, ChartDataFactory, ChartDrawer
from kerykeion.aspects import AspectsFactory
from kerykeion.ephemeris_data.factory import EphemerisDataFactory
from kerykeion.settings.config_constants import PREDICTIVE_ACTIVE_ASPECTS
from kerykeion.transits.factory import TransitsTimeRangeFactory

import natal_core as nc
import quiet_logs
import notime
import texts_notime as TN
import chart_lang
import chart_style
import interpret as it
import chart_base as cb
import emphasis
import texts_transits as T
import texts_transits_art as TA
import texts_transits_scenes as TS
import texts_transits_steps as ST
import texts_solar_more as TM
import texts_transits_ties as TT
import texts_figures as FIG
from natal_links import (Memory, cap, link_facet, natal_circumstances, pick, pick_link, rel_with, short_text, strain_of,
                         with_bridge)

TRANSITING = ["Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]          # планети неба
NATAL_POINTS = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto",
                "Ascendant", "Medium_Coeli"]                                            # точки карти
NATURE = {"conjunction": "conj", "trine": "soft", "sextile": "soft", "square": "hard", "opposition": "hard"}
ORB = max(a["orb"] for a in PREDICTIVE_ACTIVE_ASPECTS)   # 3° — стандарт бібліотеки для транзитів
LOOKBACK_DAYS = 400   # рахуємо й раніше за дату, щоб знати справжній початок транзитів, які вже діють
AHEAD_DAYS = 365
EDGE = timedelta(days=2)      # ближче до межі розрахунку «найближча точка» — лише край даних
EXACT_ORB = 0.1       # якщо в найближчій точці орбіс більший — планета розвернулася, не дійшовши до точного

HEAVY = {"Mars", "Saturn", "Uranus", "Neptune", "Pluto"}   # їхнє з'єднання — не просто підтримка
MIN_SHARED = 3        # днів: коротший збіг двох транзитів не називаємо
SAY_TWICE = 2         # ту саму натальну обставину в транзитах можна згадати двічі, іншими словами

_cache = {}


@contextmanager
def _quiet():
    """Бібліотека попереджає, що добовий крок замалий для Місяця неба; Місяць неба ми не використовуємо.
    Лічильник одночасних розрахунків — quiet_logs (18.12.2026)."""
    with quiet_logs.quiet():
        yield


def _to_utc(iso):
    moment = datetime.fromisoformat(iso)
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def _local_day(moment):
    """Дата за часом комп'ютера: точний момент приходить від бібліотеки в UTC.
    Windows не переводить у місцевий час моменти до 1970 р. (OSError) — тоді беремо нинішнє зміщення
    комп'ютера: для дати (а не години) цього досить (виправлено 26.11.2026)."""
    try:
        return moment.astimezone().date()
    except (OSError, OverflowError, ValueError):
        return (moment + datetime.now().astimezone().utcoffset()).date()


def fmt_day(day):
    return f"{day.day} {T.MONTHS_GEN[day.month - 1]} {day.year}"


def fmt_orb(orb):
    return f"{orb:.1f}".replace(".", ",")


def sky_on(subject, day):
    """Небо на полудень (UTC) обраного дня — у тих самих координатах і системі домів, що й карта."""
    with _quiet():
        return AstrologicalSubjectFactory.from_birth_data(
            name="Небо", year=day.year, month=day.month, day=day.day, hour=12, minute=0,
            lat=subject.lat, lng=subject.lng, tz_str="Etc/UTC", city="Транзит", nation="XX", online=False,
            houses_system_identifier=subject.houses_system_identifier, active_points=NATAL_POINTS)


def points_for(subject):
    """Точки карти для транзитів. Без часу народження (notime.py) — без Місяця, Асцендента й MC: Місяць за день
    проходить 12–15°, а кути залежать від часу."""
    if notime.no_time(subject):
        return [p for p in NATAL_POINTS if p not in ("Moon", "Ascendant", "Medium_Coeli")]
    return NATAL_POINTS


def _real(subject):
    return subject._s if isinstance(subject, notime.View) else subject


class _OnlyTransiting(TransitsTimeRangeFactory):
    """Бібліотека уточнює точний момент кожної події (≈1,5 мс), а з ≈2500 подій нам потрібні лише ≈200 —
    Марса…Плутона неба. Непотрібні планети неба відкидаємо до уточнення, а не після: кожна пара рахується
    окремо, тож решта подій точно ті самі (звірено на 3 картах), а розрахунок — ≈0,7 с замість ≈4 с
    (скарга користувачки 12.12.2026: «розрахунок транзитів іде значно більше за кілька секунд»)."""

    def get_transit_moments(self):
        data = super().get_transit_moments()
        for moment in data.transits:
            moment.aspects = [a for a in moment.aspects if a.p1_name in TRANSITING]
        return data


def transit_events(subject, start, end):
    """Проходи аспектів (бібліотека): кожен — з початком, точним моментом і кінцем."""
    points = points_for(subject)
    subject = _real(subject)
    with _quiet():
        sky = EphemerisDataFactory(start, end, step_type="days", step=1, lat=subject.lat, lng=subject.lng,
                                   tz_str="Etc/UTC", active_points=NATAL_POINTS, max_days=None,
                                   ).get_ephemeris_data_as_astrological_subjects()
        events = _OnlyTransiting(subject, sky, active_points=NATAL_POINTS).get_transit_events(
            refine_exact_moments=True).events
    return [e for e in events if e.p1_name in TRANSITING and e.p2_name in points and e.aspect in NATURE]


def group_passes(events):
    """Ретроградна петля в межах орбісу дає кілька точних проходів в одному періоді: бібліотека тоді
    лишає порожніми кінець попереднього й початок наступного проходу. Такі проходи зливаємо в один період."""
    periods = []
    for e in sorted(events, key=lambda e: (e.p1_name, e.p2_name, e.aspect, e.exact_moment)):
        start = _to_utc(e.applying_start) if e.applying_start else None
        end = _to_utc(e.separating_end) if e.separating_end else None
        exact = (_to_utc(e.exact_moment), e.min_orb)
        last = periods[-1] if periods else None
        if (last and (last["planet"], last["point"], last["aspect"]) == (e.p1_name, e.p2_name, e.aspect)
                and last["end"] is None and start is None):
            last["exacts"].append(exact)
            last["end"] = end
            continue
        periods.append({"planet": e.p1_name, "point": e.p2_name, "aspect": e.aspect, "nature": NATURE[e.aspect],
                        "start": start, "end": end, "exacts": [exact]})
    return periods


def mark_edges(periods, start, end):
    """Період триває поза розрахунком: тоді «найближчою точкою» бібліотека бере крайній порахований день, хоча
    планета ще наближається (чи вже віддалялася). Такі моменти — edge: це межа розрахунку, а не подія."""
    first, last = (x.replace(tzinfo=timezone.utc) for x in (start, end))
    for p in periods:
        p["edge"] = [m for m, orb in p["exacts"] if orb > EXACT_ORB
                     and ((p["end"] is None and last - m <= EDGE) or (p["start"] is None and m - first <= EDGE))]
    return periods


def periods_around(subject, day):
    key = (subject.iso_formatted_utc_datetime, subject.lat, subject.lng, subject.houses_system_identifier, day,
           notime.no_time(subject))
    hit = _cache.get(key)       # одним зверненням: на сервері інший відвідувач може саме очистити кеш
    if hit is None:
        start = datetime(day.year, day.month, day.day) - timedelta(days=LOOKBACK_DAYS)
        end = datetime(day.year, day.month, day.day) + timedelta(days=AHEAD_DAYS + 1)
        hit = mark_edges(group_passes(transit_events(subject, start, end)), start, end)
        if len(_cache) > 8:
            _cache.clear()
        _cache[key] = hit
    return hit


def memory_for(subject):
    with _quiet():
        return Memory(subject, limit=SAY_TWICE)


def is_active(period, day):
    return ((period["start"] is None or _local_day(period["start"]) <= day)
            and (period["end"] is None or _local_day(period["end"]) >= day))


def transit_text(planet, point, nature):
    text = T.TRANSIT_TEXT.get(planet, {}).get(point, {}).get(nature)
    if text:
        return text
    return T.TRANSIT_FALLBACK.format(planet=nc.PLANET_UK[planet], gist=T.TRANSIT_GIST[planet],
                                     point=nc.PLANET_UK[point], theme=T.POINT_THEME[point],
                                     nature=T.NATURE_TAIL[nature])


def exact_days(period):
    return [_local_day(m) for m, orb in period["exacts"] if orb <= EXACT_ORB]


def core_text(planet, point, nature):
    """Авторський текст як висновок: (перше речення, решта, чи текст лишився цілим).
    «Плутон тисне на ваш Асцендент: можливі…» → «Тому можливі…»: зв'язок уже пояснено реченням вище."""
    key, text = (planet, point, nature), transit_text(planet, point, nature)
    first = emphasis.sentences(text)[0]
    rest = text[len(first):].strip()
    whole = ": " not in first or key in TT.RESULT_WHOLE
    if whole:
        if key in TT.WHOLE_FIX:
            first = first.replace(*TT.WHOLE_FIX[key])
    else:
        result = TT.RESULT_TEXT.get(key) or TT.RESULT_VERB.get(key, "") + first.split(": ", 1)[1].strip()
        first = TT.RESULT.format(text=result)
    if rest.startswith(TT.GOOD_TIME[0]):
        rest = TT.GOOD_TIME[1] + rest[len(TT.GOOD_TIME[0]):]
    return first.strip(), rest, whole


def scene_sentence(subject, point, nature, sky_house, mem):
    """У яких життєвих ситуаціях це видно: сцена саме для цієї точки в її домі. Для Асцендента й MC окремо не
    потрібна: їхня роль уже названа в реченні про зв'язок."""
    h = it.point_house(subject, point)
    if not h or point not in TS.SCENE:
        return ""
    scenes = TS.SCENE[point][h]
    scene = pick(scenes[2:] if nature == "hard" else scenes[:2], mem)
    lead = pick(TT.WHERE_LEAD[nature], mem) + (", " if scene.startswith("коли ") else " ")
    template = TT.WHERE_SAME if h == sky_house else pick(TT.WHERE, mem)
    return template.format(point=nc.PLANET_UK[point], h=h, lead=lead, scene=scene)


def tense(moment_day, day):
    return "past" if day is not None and moment_day < day else "future"


def stages_of(period):
    """Найближчі точки періоду: (день, чи аспект точний). Край розрахунку (edge) — не найближча точка."""
    return [(_local_day(m), orb <= EXACT_ORB) for m, orb in period["exacts"] if m not in period.get("edge", ())]


def waves_text(period, day, mem):
    """Абзац про хвилі: чому їх кілька, що приносить кожна (час — від обраної дати); в кінці — що це для людини."""
    stages = stages_of(period)
    if len(stages) < 2:
        return ""
    planet, nature, aspect = nc.PLANET_UK[period["planet"]], period["nature"], period["aspect"]
    exact = sum(1 for _, is_exact in stages if is_exact)
    known = period["start"] and period["end"]            # інакше хвилі могли бути й поза розрахунком
    if exact >= 2:
        parts = [TT.REASON_EXACT.format(planet=planet, aspect=TT.ASPECT_ACC[aspect], waves=TT.WAVES[nature],
                                        times=TT.TIMES.get(exact, TT.TIMES_OPEN) if known else TT.TIMES_OPEN)]
    else:
        parts = [TT.REASON_NEAR.format(planet=planet, waves=TT.WAVES[nature])]
    near_last = None if stages[-1][1] else stages[-1][0]
    days = [d for d, _ in (stages[:-1] if near_last else stages)]

    def add(pos, group):
        if group:
            when = tense(group[0], day)
            parts.append(pick(TT.STAGE[nature][pos][when], mem).format(
                d=cb_join([fmt_day(d) for d in group]), theme=TT.THEME[period["planet"]][nature]))

    add("first", days[:1])
    for when in ("past", "future"):
        add("again", [d for d in days[1:-1] if tense(d, day) == when])
    if len(days) > 1:
        add("last", days[-1:])
    if near_last:
        when = tense(near_last, day)
        parts.append(TT.NEAR_FACT[when].format(d=fmt_day(near_last), planet=planet, aspect=TT.ASPECT_GEN[aspect]))
        parts.append(pick(TT.NEAR_MEANS[nature][when], mem).format(example=TT.NEAR_EXAMPLE[period["planet"]]))
    return " ".join(parts)


def ending(period, planet, nature, day, mem):
    """Кінець пункту без хвиль і повтору: вплив уже слабшає або що це означає у щоденному житті."""
    stages = stages_of(period) if period else []
    if len(stages) == 1 and period["end"] and is_active(period, day) and tense(stages[0][0], day) == "past":
        return pick(TT.FADING[nature], mem).format(planet=nc.PLANET_UK[planet], d=fmt_day(stages[0][0]))
    fresh = [x for x in TT.PRACTICE[planet][nature] if mem[x] < TT.PRACTICE_MAX]
    return pick(fresh, mem) if fresh else ""


def span_text(period, other, day):
    """Спільні дні двох періодів: «З 5 до 30 грудня 2026» (минулий початок не називаємо); коротші за
    MIN_SHARED днів не враховуємо."""
    starts = [_local_day(p["start"]) for p in (period, other) if p["start"]]
    ends = [_local_day(p["end"]) for p in (period, other) if p["end"]]
    a, b = max(starts, default=None), min(ends, default=None)
    since = max(x for x in (a, day) if x) if a or day else None
    if b and since and (b - since).days + 1 < MIN_SHARED:
        return None
    if a and day and a <= day:
        a = None
    key = "both" if a and b else "end" if b else "start" if a else "open"
    first = a and fmt_day(a)
    if a and b and a.year == b.year:               # рік і місяць не повторюємо
        first = str(a.day) if a.month == b.month else first.rsplit(" ", 1)[0]
    return TT.SPAN[key], {"a": first, "b": b and fmt_day(b)}, since or a or date.min


def circumstances(memory, planet, point, nature, period, periods, sky_hits, day):
    """Додаткові обставини транзиту — лише з даних: натальні зв'язки точки, її доми, інші транзити до неї тоді ж."""
    if sky_hits is not None:                       # «Небо на обрану дату»: що ця планета зачіпає просто зараз
        hits, actor = {n: k for (p, n), k in sky_hits.items() if p == planet}, TT.ACTOR_NOW
    else:
        hits, actor = {}, TT.ACTOR_PART
        for p in periods if period else []:
            if p["planet"] == planet and p["point"] != point and span_text(period, p, day):
                hits.setdefault(p["point"], p["nature"])
    links = natal_circumstances(memory, point, nature, planet in HEAVY, planet,
                                actor.format(planet=nc.PLANET_UK[planet]), hits, TT.WHEN)
    more, strain = [], strain_of(nature, planet in HEAVY)
    together = [p for p in periods if period and p["point"] == point and p["planet"] != planet]
    together.sort(key=lambda p: -TRANSITING.index(p["planet"]))
    for p in together:
        span = span_text(period, p, day)
        if len(more) >= 2 or span is None or not memory.once("multi", point, period_key(period), p["planet"]):
            continue
        if not memory.allow("multi", period_key(p)):
            continue
        kind = strain_of(p["nature"], p["planet"] in HEAVY)
        text = pick((TT.SUPPORT if kind == "open" else TT.CAUTION)[p["planet"]], memory.mem)
        more.append((span[2], pick_link(TM.MULTI[strain, kind], TM.MULTI_MORE, memory.mem).format(
            q=span[0].format(planet=nc.PLANET_UK[p["planet"]], **span[1]),
            rel=rel_with(p["nature"], TT.NATAL_INST[point]), text=text, Text=cap(text))))
    more = [text for _, text in sorted(more, key=lambda x: x[0])]          # за датами
    return with_bridge(memory, point, links, more, TT.BRIDGE)


def story(subject, planet, point, nature, memory, period=None, sky=None, previous=None, day=None, periods=(),
          sky_hits=None):
    """Тлумачення транзиту: (абзаци, режими). Ланцюжок причин → додаткові обставини (лише «Повністю» й PDF) →
    хвилі, повтор або що це означає на практиці. previous — день найближчої попередньої такої хвилі."""
    mem = memory.mem
    first, rest, whole = core_text(planet, point, nature)
    chain, head, sky_house = [], [], None
    if sky is not None:
        sky_house = cb.house_of_longitude(subject, getattr(sky, planet.lower()).abs_pos)
    again = sky_house is not None and mem["house", planet] > 0
    if sky_house is not None and (whole or not again):
        text = TT.HOUSE_PASS.format(planet=nc.PLANET_UK[planet], h=sky_house,
                                    text=TT.HOUSE_PASS_TEXT[planet][sky_house])
        (head if len(emphasis.sentences(text)) > 1 else chain).append(text)
        mem["house", planet] += 1
    if not whole:
        kind = "alone" if sky_house is None else "again" if again else "house"
        start = pick(TT.LINK_START[kind], mem).format(planet=nc.PLANET_UK[planet], h=sky_house)
        if previous is not None:
            chain.append(TT.LINK_AGAIN[nature].format(start=start, natal=TT.NATAL_INST[point]))
        else:
            own = TT.FACET[point][planet]
            facet = pick([own] + [x for x in TT.FACET[point].values() if x != own], mem)
            link = TT.LINK[nature].format(start=start, natal=TT.NATAL_INST[point])
            chain.append(link_facet(link, point, facet, planet))
    elif chain or head:
        first = TT.WHOLE_LEAD + first
    chain += [first, scene_sentence(subject, point, nature, sky_house, mem)]
    extras = []
    if previous is not None:                       # обставини вже названо в пункті про попередню хвилю
        when = tense(previous, day)
        tail = TT.REPEAT[when].format(d=fmt_day(previous)) + pick(TT.REPEAT_MEANS[nature][when], mem)
    else:
        extras = circumstances(memory, planet, point, nature, period, periods, sky_hits, day)
        tail = waves_text(period, day, mem) if period else ""
    if tail:
        chain.append(rest)
    else:
        tail = (rest + " " + ending(period, planet, nature, day, mem)).strip()
    blocks = [(head, ""), (chain, "")] + [(x, TM.EXTRA_MODE) for x in extras] + [([tail], "")]
    out = [(it.euphony(short_text(" ".join(x for x in part if x))), mode) for part, mode in blocks if any(part)]
    return [x for x, _ in out], [mode for _, mode in out]


def step_sentence(planet, nature, used):
    """Головна порада без повторів у межах розділу (used — спільна множина розділу)."""
    options = [(planet, step) for step in T.TRANSIT_STEP[planet][nature]]
    options += [("spare", step) for step in T.TRANSIT_STEP_SPARE[nature]]   # коли кроки планети вже були
    for who, step in options:
        key = (who, nature, step)
        if key not in used:
            used.add(key)
            return step + "."
    return options[0][1] + "."      # усі кроки вже були: краще повтор, ніж нічого


def main_step(planet, nature, used, mem, spare=True):
    """Головна порада пункту (правка користувачки 22.12.2026: у списку Марса одна порада стояла до 20 разів).
    Поки є нова для цієї планети й характеру — вона. Коли всі вже були: якщо в пункті є порада до найближчої дати
    (spare=False), головної немає — конкретна порада вже є; інакше — найрідше вжита, а не щоразу перша."""
    options = [(planet, step) for step in T.TRANSIT_STEP[planet][nature]]
    options += [("spare", step) for step in T.TRANSIT_STEP_SPARE[nature]]
    for who, step in options:
        if (who, nature, step) not in used:
            used.add((who, nature, step))
            mem["main step", step] += 1
            return step + "."
    if not spare:
        return None
    step = min((s for _, s in options), key=lambda s: mem["main step", s])
    mem["main step", step] += 1
    return step + "."


def near_step(subject, point, nature, period, day, mem, used):
    """Порада до найближчої точної дати (від обраної дати й далі): конкретна дія для цієї точки в її домі —
    уперше в розділі (used) своя, далі чергуються поради того самого дому."""
    if period is None:
        return None
    ahead = [d for d in exact_days(period) if day is None or d >= day][:2]
    h = it.point_house(subject, point)
    if not ahead or not h:
        return None
    if point in ST.ANGLE:
        options = list(ST.ANGLE[point][nature])
    else:
        own = ST.NEAR[point][h][("soft", "conj", "hard").index(nature)]
        options = [own] if ("near", own) not in used else [own, *ST.HOUSE[h][nature]]
        used.add(("near", own))
    return TA.STEP_NEAR.format(dates=cb_join([fmt_day(d) for d in ahead])), pick(options, mem) + "."


def concrete(subject, planet, point, nature, used, memory, period=None, **extra):
    """Тлумачення й поради пункту: (абзаци, режими, поради); поради — головна й біля найближчої точної дати."""
    parts, modes = story(subject, planet, point, nature, memory, period=period, **extra)
    near = near_step(subject, point, nature, period, extra.get("day"), memory.mem, used)
    main = main_step(planet, nature, used, memory.mem, spare=near is None)
    steps = ([(TA.STEP_MAIN, main)] if main else []) + ([near] if near else [])
    return parts, modes, [(k, it.euphony(v)) for k, v in steps]


def with_steps(text, steps):
    return text + (" Що можна зробити: " + " ".join(f"{k}: {v}" for k, v in steps) if steps else "")


def period_line(period):
    start, end = period["start"], period["end"]
    if start and end:
        line = f"Діє з {fmt_day(_local_day(start))} до {fmt_day(_local_day(end))}."
    elif end:
        line = f"Діє вже понад рік і триває до {fmt_day(_local_day(end))}."
    elif start:
        line = f"Діє з {fmt_day(_local_day(start))} і триває понад рік від обраної дати."
    else:
        line = TA.ALL_PERIOD
    exact = [fmt_day(_local_day(m)) for m, orb in period["exacts"] if orb <= EXACT_ORB]
    near = [(m, orb) for m, orb in period["exacts"] if orb > EXACT_ORB and m not in period.get("edge", ())]
    if exact:
        line += " Точно — " + cb_join(exact) + "."
    for m, orb in near:
        line += f" {T.NEAR_EXACT.capitalize()} {fmt_day(_local_day(m))} (до {fmt_orb(orb)}°)."
    return line


def cb_join(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " і " + items[-1]


def title_of(planet, point, aspect):
    return f"{nc.PLANET_UK[planet]} → {nc.PLANET_UK[point]}: {nc.ASPECTS_UK[aspect]}"


def today_aspects(subject, sky):
    """Аспекти на дату — так само від бібліотеки, з орбісом і напрямом руху."""
    points = points_for(subject)
    subject = _real(subject)
    with _quiet():
        found = AspectsFactory.dual_chart_aspects(sky, subject, active_points=NATAL_POINTS,
                                                  active_aspects=PREDICTIVE_ACTIVE_ASPECTS,
                                                  first_subject_is_fixed=False, second_subject_is_fixed=True).aspects
    found = [a for a in found if a.p1_name in TRANSITING and a.p2_name in points and a.aspect in NATURE]
    slow_first = {p: i for i, p in enumerate(reversed(TRANSITING))}
    return sorted(found, key=lambda a: (slow_first[a.p1_name], a.orbit))


def today_section(subject, sky, periods, day, memory=None):
    items, used = [], set()
    memory = memory or memory_for(subject)
    found = today_aspects(subject, sky)
    sky_hits = {(a.p1_name, a.p2_name): NATURE[a.aspect] for a in found}
    for a in found:
        nature = NATURE[a.aspect]
        period = next((p for p in periods if (p["planet"], p["point"], p["aspect"]) == (a.p1_name, a.p2_name, a.aspect)
                       and is_active(p, day)), None)
        motion = T.MOTION.get(a.aspect_movement, "")
        head = f"Зараз орбіс {fmt_orb(a.orbit)}°" + (f", аспект {motion}." if motion else ".")
        position = " ".join([head] + ([period_line(period)] if period else []))
        parts, modes, steps = concrete(subject, a.p1_name, a.p2_name, nature, used, memory, period=period, sky=sky,
                                       day=day, periods=periods, sky_hits=sky_hits)
        meaning = " ".join(parts)
        # position і meaning — окремими абзацами (положення й тлумачення); поради — окремим блоком; text — усе разом
        items.append({"title": title_of(a.p1_name, a.p2_name, a.aspect),
                      "text": with_steps(position + " " + meaning, steps),
                      "position": position, "meaning": meaning, "meaning_parts": parts, "part_modes": modes,
                      "steps": steps, "planet": a.p1_name, "point": a.p2_name, "aspect": a.aspect, "nature": nature,
                      "orb": a.orbit, "key": today_key(a.p1_name, a.p2_name, a.aspect)})
    if not items:
        items = [{"title": "", "text": T.TODAY_NONE}]
    return {"title": T.TODAY_TITLE, "intro": T.TODAY_INTRO, "items": items}


def houses_now_section(subject, sky):
    if notime.no_time(subject):        # без часу народження домів немає
        import texts_notime as TN
        links = [{"text": f"«{T.TODAY_TITLE}»", "step": T.TODAY_TITLE, "key": None},
                 {"text": "«Найближчі 12 місяців»", "step": "Найближчі 12 місяців", "key": None}]
        return {"title": T.HOUSES_NOW_TITLE, "intro": "", "items": [{"title": "", "text": TN.HOUSES_NOW,
                                                                     "links": links}]}
    items = []
    for planet in TRANSITING:
        p = getattr(sky, planet.lower())
        house = cb.house_of_longitude(subject, p.abs_pos)
        retro = " (ретроградний)" if p.retrograde else ""
        title = TA.HOUSE_NOW_TITLE.format(planet=nc.PLANET_UK[planet], loc=it.SIGN_LOC[p.sign], retro=retro, h=house)
        items.append({"title": it.euphony(title), "text": T.TRANSIT_HOUSE[planet][house], "planet": planet,
                      "house": house, "fact_in_title": True})
    return {"title": T.HOUSES_NOW_TITLE, "intro": T.HOUSES_NOW_INTRO, "items": items}


def today_key(planet, point, aspect):
    """Ключ пункту «Неба на обрану дату»: на нього веде посилання з «Найближчих 12 місяців»."""
    return f"today-{planet}-{aspect}-{point}"


def today_link(planet, point, aspect):
    """Посилання «у кроці «Небо на обрану дату»» → саме цей транзит (02.12.2026)."""
    return {"text": f"«{T.TODAY_TITLE}»", "step": T.TODAY_TITLE, "key": today_key(planet, point, aspect)}


def period_key(p):
    """Однаковий ключ для смуги на таймлайні й пункту в списку: клік по смузі веде до її тексту."""
    return f"{p['planet']}-{p['aspect']}-{p['point']}-{p['exacts'][0][0]:%Y%m%d%H%M}"


def year_section(periods, day, mars=False, subject=None, today_pairs=(), memory=None):
    """Таймлайн на 12 місяців: окремо далекі планети й окремо Марс (у нього багато коротких періодів).
    subject — карта: тоді до тексту додається сфера життя, ритм і практичний крок."""
    last_day = day + timedelta(days=AHEAD_DAYS)
    ahead = [p for p in periods
             if (p["planet"] == "Mars") == mars
             and (p["end"] is None or _local_day(p["end"]) >= day)
             and (p["start"] is None or _local_day(p["start"]) <= last_day)]
    ahead.sort(key=lambda p: (p["start"] or datetime.min.replace(tzinfo=timezone.utc), p["exacts"][0][0]))
    items, used, previous = [], set(), {}          # previous: пара → день її попередньої хвилі
    if memory is None and subject is not None:
        memory = memory_for(subject)
    for p in ahead:
        pair = (p["planet"], p["point"], p["aspect"])
        steps, modes, links = [], [""], []
        if pair in today_pairs and is_active(p, day):      # уже розтлумачено в «Небі на обрану дату» — без дубля
            parts = [TA.SEE_TODAY]
            links = [today_link(*pair)]
        elif subject is not None:
            parts, modes, steps = concrete(subject, p["planet"], p["point"], p["nature"], used, memory, period=p,
                                           previous=previous.get(pair), day=day, periods=periods)
        else:
            parts = [transit_text(p["planet"], p["point"], p["nature"])]
        meaning = " ".join(parts)
        if stages_of(p):
            previous[pair] = stages_of(p)[-1][0]
        items.append({"title": title_of(*pair[:2], p["aspect"]), "text": with_steps(period_line(p) + " " + meaning, steps),
                      "position": period_line(p), "meaning": meaning, "meaning_parts": parts, "part_modes": modes,
                      "steps": steps, "planet": p["planet"], "point": p["point"], "aspect": p["aspect"], "nature": p["nature"],
                      "period": p, "key": period_key(p), **({"links": links} if links else {})})
    if not items:
        items = [{"title": "", "text": T.MARS_NONE if mars else T.YEAR_NONE}]
    if mars:
        return {"title": T.MARS_TITLE, "intro": T.MARS_INTRO, "items": items}
    return {"title": T.YEAR_TITLE, "intro": T.YEAR_INTRO, "items": items}


def count_word(n, one, few, many):
    """1 транзит, 3 транзити, 5 транзитів (11–14 — завжди «many»)."""
    if n % 10 == 1 and n % 100 != 11:
        return f"{n} {one}"
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return f"{n} {few}"
    return f"{n} {many}"


def glance(reading):
    """Короткий підсумок угорі вкладки: (підпис, значення) — лише з уже порахованих розділів."""
    day = reading["date"]
    today = [i for i in reading["sections"][0]["items"] if i["title"]]
    year = [i for sec in reading["sections"][2:4] for i in sec["items"] if i.get("period")]
    exacts = sorted((_local_day(m), i["title"]) for i in year for m, orb in i["period"]["exacts"]
                    if orb <= EXACT_ORB and _local_day(m) >= day)
    slow = sum(1 for i in year if i["planet"] != "Mars")
    out = [("Діє на обрану дату", count_word(len(today), "транзит", "транзити", "транзитів"))]
    if exacts:
        when, title = exacts[0]
        out.append(("Найближчий точний аспект", f"{fmt_day(when)}: {title}"))
    out.append(("Повільні планети за 12 місяців", count_word(slow, "період", "періоди", "періодів")))
    return out


def transit_wheel(subject, sky, lang="UA", theme="site"):
    """Подвійне коло від бібліотеки: карта народження всередині, небо на дату — зовні (лише коло, без таблиць:
    положення планет і так є в розділах нижче)."""
    unknown = notime.no_time(subject)
    points = points_for(subject)
    subject = _real(subject)
    with _quiet():
        data = ChartDataFactory.create_transit_chart_data(subject, sky)
        if unknown:                    # без часу: лише аспекти до планет, відомих напевно
            data = data.model_copy(update={"aspects": [a for a in data.aspects if a.p1_name in points]})
        svg = ChartDrawer(chart_data=data, theme=chart_style.drawer_theme(theme),
                          **chart_lang.drawer_options(lang)).generate_wheel_only_svg_string()
        return chart_style.apply(notime.strip_svg(svg) if unknown else svg, theme)


def transits_reading(subject, day=None, lang="UA", theme="site", with_wheel=True):
    import timeline                    # тут, а не вгорі: timeline сам користується цим модулем
    day = day or date.today()
    sky = sky_on(subject, day)
    periods = periods_around(subject, day)
    if notime.of(subject) is not None:     # тексти — для карти без домів (бібліотеці — справжня карта)
        subject = notime.View(subject)
    memory = memory_for(subject)       # спільна для всіх розділів: фрази чергуються, а не повторюються
    today = today_section(subject, sky, periods, day, memory)
    pairs = {(i["planet"], i["point"], i["aspect"]) for i in today["items"] if i.get("planet")}
    sections = [today, houses_now_section(subject, sky),
                year_section(periods, day, subject=subject, today_pairs=pairs, memory=memory),
                year_section(periods, day, mars=True, subject=subject, today_pairs=pairs, memory=memory)]
    import why_time                    # «Чому так?» (10.12.2026)
    why_time.add_transits(subject, sky, sections, day, periods)
    return {
        "title": T.TRANSITS_TITLE, "date": day, "date_text": fmt_day(day), "summary": T.TRANSITS_SUMMARY,
        "sections": sections,
        "timeline": {"slow": timeline.timeline_svg(periods, day, today_pairs=pairs),
                     "mars": timeline.timeline_svg(periods, day, True, today_pairs=pairs)},
        "svg": transit_wheel(subject, sky, lang, theme) if with_wheel else None,
        "no_time": TN.TRANSITS_NOTE if isinstance(subject, notime.View) else "",
    }
