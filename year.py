"""«Рік по місяцях» — соляр і транзити, зведені в один огляд (06.12.2026, погоджено з користувачкою).

Рік — соляр, що діє на обрану дату (від дня народження до наступного), поділений на календарні місяці; шматок,
коротший за MIN_PIECE днів, приєднується до сусіднього. Усе астрономічне рахує бібліотека:
- періоди транзитів Марса…Плутона до 12 точок карти — ті самі функції, що в кроці «Ваш рік · транзити»;
- соляр, його Асцендент, управитель року й аспекти до карти — solar.py;
- точні розвороти планет — RetrogradeStationFactory, затемнення — EclipseFactory (обидва звірено з PyEphem);
- дім Сонця неба на полудень за всесвітнім часом кожного дня — як у «Вашому місяці».
Тут лише розкладання вже порахованих подій по місяцях, порядок важливості й складання текстів (texts_year.py).
"""
import logging
from datetime import date, datetime, timedelta, timezone

from kerykeion import EphemerisDataFactory
from kerykeion.eclipses.factory import EclipseFactory
from kerykeion.retrograde_stations.factory import RetrogradeStationFactory

import chart_base as cb
import interpret as it
import natal_core as nc
import solar
import texts_transits as T
import texts_year as TY
import transits as tr
import why as W

MIN_PIECE = 7                     # днів: коротший крайній шматок року приєднується до сусіднього місяця
MARGIN_AFTER = 60                 # днів після кінця року: щоб знати справжній кінець періодів на межі
GROUP_DAYS = 7                    # події до тієї самої точки за стільки днів — один абзац
POINTER_DAYS = 3                  # точна дата повільної планети в перші дні наступного місяця — рядок-вказівка
MAIN_LIMIT = 3                    # абзаців подій у місяці: головне + ще два («Повністю»)
STEPS_LIMIT = 3                   # порад у місяці (ширша практична частина — прохання користувачки)
SLOW = ["Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
W_PLANET = {"Pluto": 6, "Neptune": 5, "Uranus": 5, "Saturn": 4, "Jupiter": 3, "Mars": 1}
W_KIND = {"exact": 1.0, "near": 0.6, "start": 0.25, "end": 0.15}
FAR_NEAR = 1.5                    # градусів: «найближче» далі за це — ще менша вага
GROUP_BONUS = 1                   # абзац із двох подій важить більше за одну
PERSONAL = {"Sun", "Moon", "Ascendant", "Medium_Coeli"}
FAST_STATIONS = {"Mercury", "Venus", "Mars"}
ECLIPSE_SCORE = 4.0
ANGLE_HOUSE = {"Ascendant": 1, "Medium_Coeli": 10}
_cache = {}


def _quiet():
    return tr._quiet()


def fmt_d(day):
    """«12 лютого» — рік лише тоді, коли він інший, ніж у сусідніх датах, не потрібен: огляд однорічний."""
    return f"{day.day} {T.MONTHS_GEN[day.month - 1]}"


def fmt_d_year(day):
    return f"{day.day} {T.MONTHS_GEN[day.month - 1]} {day.year}"


# --- межі року й місяців ---------------------------------------------------------------------------------------

def months_of(s0, s1):
    """Календарні місяці року [s0, s1): [(перший день, день після останнього)]."""
    pieces, cur = [], s0
    while cur < s1:
        nxt = date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1)
        pieces.append([cur, min(nxt, s1)])
        cur = nxt
    if len(pieces) > 1 and (pieces[0][1] - pieces[0][0]).days < MIN_PIECE:
        pieces[1][0] = pieces[0][0]
        pieces.pop(0)
    if len(pieces) > 1 and (pieces[-1][1] - pieces[-1][0]).days < MIN_PIECE:
        pieces[-2][1] = pieces[-1][1]
        pieces.pop()
    return [tuple(p) for p in pieces]


def full_month(a, b):
    return a.day == 1 and b == date(a.year + (a.month == 12), a.month % 12 + 1, 1)


def month_title(a, b):
    """«Лютий 2027 · 1–28 лютого»; неповний чи злитий місяць — «17–31 січня 2027» / «1 травня — 1 червня 2027»."""
    last = b - timedelta(days=1)
    if full_month(a, b):
        return f"{TY.MONTHS[a.month - 1]} {a.year} · 1–{last.day} {T.MONTHS_GEN[a.month - 1]}"
    if a.month == last.month:
        return f"{TY.MONTHS[a.month - 1]} {a.year} · {a.day}–{last.day} {T.MONTHS_GEN[a.month - 1]}"
    return f"{TY.MONTHS[a.month - 1]} {a.year} · {fmt_d(a)} — {fmt_d(last)}"


# --- розрахунок (усе — бібліотека) -------------------------------------------------------------------------------

def _local(iso):
    return tr._local_day(datetime.fromisoformat(iso.replace("Z", "+00:00")))


def year_periods(subject, s0, s1):
    """Періоди транзитів, що перетинають рік: ті самі функції, що й у транзитах, діапазон — рік із запасом."""
    start = datetime(s0.year, s0.month, s0.day) - timedelta(days=tr.LOOKBACK_DAYS)
    end = datetime(s1.year, s1.month, s1.day) + timedelta(days=MARGIN_AFTER)
    periods = tr.mark_edges(tr.group_passes(tr.transit_events(subject, start, end)), start, end)
    return [p for p in periods if (p["end"] is None or tr._local_day(p["end"]) >= s0)
            and (p["start"] is None or tr._local_day(p["start"]) < s1)]


def stations(subject, s0, s1):
    """Точні розвороти Меркурія…Плутона (бібліотека): [(день, планета, 'SR'|'SD', дім, точка)]."""
    with _quiet():
        found = RetrogradeStationFactory.from_iso_range((s0 - timedelta(days=1)).isoformat(),
                                                        (s1 + timedelta(days=1)).isoformat()).stations
    out = []
    for s in found:
        day = _local(s.iso_utc)
        if s0 <= day < s1:
            out.append({"day": day, "planet": s.planet, "type": s.station_type, "iso": s.iso_utc,
                        "house": cb.house_of_longitude(subject, s.ecliptic_longitude), "sign": s.sign,
                        "pos": s.degree})
    return out


def eclipses(subject, s0, s1):
    """Затемнення року (бібліотека; звірено з PyEphem 06.12.2026): дім карти й найближча точка до ECL_NEAR_ORB."""
    with _quiet():
        found = EclipseFactory.search_global(start_year=s0.year, count=6)
    out = []
    for kind, items in (("solar", found.solar_eclipses), ("lunar", found.lunar_eclipses)):
        for e in items:
            day = _local(e.datestamp)
            if not s0 <= day < s1:
                continue
            near = []
            for p in tr.NATAL_POINTS:
                diff = abs((e.ecliptic_longitude - it_lon(subject, p) + 180) % 360 - 180)
                if diff <= TY.ECL_NEAR_ORB:
                    near.append((diff, p))
            out.append({"day": day, "kind": kind, "type": e.type, "iso": e.datestamp, "lon": e.ecliptic_longitude,
                        "sign": e.sign, "pos": e.degree, "house": cb.house_of_longitude(subject, e.ecliptic_longitude),
                        "near": min(near)[1] if near else None, "near_orb": min(near)[0] if near else None})
    return sorted(out, key=lambda e: e["day"])


def it_lon(subject, point):
    return getattr(subject, point.lower()).abs_pos


def sun_houses(subject, s0, s1):
    """Дім Сонця неба на полудень за всесвітнім часом кожного дня року (бібліотека + куспіди карти)."""
    first = datetime(s0.year, s0.month, s0.day, 12) - timedelta(days=1)
    with _quiet():
        skies = EphemerisDataFactory(first, first + timedelta(days=(s1 - s0).days + 1), step_type="days", step=1,
                                     lat=subject.lat, lng=subject.lng, tz_str="Etc/UTC", active_points=["Sun"],
                                     max_days=None).get_ephemeris_data_as_astrological_subjects()
    return {first.date() + timedelta(days=i): cb.house_of_longitude(subject, s.sun.abs_pos) for i, s in enumerate(skies)}


def year_data(subject, day, city=None):
    """Усі пораховані дані року: соляр, періоди, розвороти, затемнення, дім Сонця по днях."""
    place = solar.place_of(subject, city)
    key = (subject.iso_formatted_utc_datetime, subject.lat, subject.lng, subject.houses_system_identifier, place, day)
    hit = _cache.get(key)       # одним зверненням: на сервері інший відвідувач може саме очистити кеш
    if hit is not None:
        return hit
    sr, following = solar.returns_for(subject, day, city)
    start, end = solar.local_moment(sr), solar.local_moment(following)
    s0, s1 = start.date(), end.date()
    with _quiet():
        ctx = solar.Context(subject, sr)
    hits = {}
    for a in ctx.to_natal:                      # натальна точка → аспекти точок соляра до неї (за зростанням орбісу)
        hits.setdefault(a.p2_name, []).append((a.p1_name, tr.NATURE[a.aspect], a.aspect, a.orbit))
    data = {"sr": sr, "start": start, "end": end, "s0": s0, "s1": s1, "place": place[0],
            "ruler": cb.RULER_MODERN[sr.ascendant.sign].capitalize(),
            "tone_house": cb.house_of_longitude(subject, sr.ascendant.abs_pos),
            "solar_hits": hits, "periods": year_periods(subject, s0, s1),
            "stations": stations(subject, s0, s1), "eclipses": eclipses(subject, s0, s1),
            "sun": sun_houses(subject, s0, s1), "months": months_of(s0, s1)}
    if len(_cache) > 6:
        _cache.clear()
    _cache[key] = data
    return data


# --- події року ------------------------------------------------------------------------------------------------

def point_house(subject, point):
    return ANGLE_HOUSE.get(point) or it.point_house(subject, point)


def nature_of(planet, aspect):
    """З'єднання з Марсом, Сатурном, Ураном, Нептуном чи Плутоном — не підтримка (правило навику)."""
    n = tr.NATURE[aspect]
    return "hard" if n == "conj" and planet in tr.HEAVY else n


def transit_events(data):
    """Події транзитів: точні дати й «найближче підходить» (кожна хвиля), початки й кінці повільних періодів.
    prev — попередня хвиля тієї самої пари (і в попередньому періоді теж): «знову» посилається на неї."""
    out, last = [], {}
    stages = []
    for p in data["periods"]:
        pair = (p["planet"], p["point"], p["aspect"])
        for t, orb in p["exacts"]:
            if t in p.get("edge", ()):
                continue                         # край розрахунку — не подія
            stages.append((tr._local_day(t), "exact" if orb <= tr.EXACT_ORB else "near", p, pair, orb))
        if p["planet"] != "Mars":
            if p["start"]:
                out.append({"day": tr._local_day(p["start"]), "kind": "start", "period": p, "pair": pair})
            if p["end"]:
                out.append({"day": tr._local_day(p["end"]), "kind": "end", "period": p, "pair": pair})
    for d, kind, p, pair, orb in sorted(stages, key=lambda s: s[0]):
        out.append({"day": d, "kind": kind, "period": p, "pair": pair, "orb": orb, "prev": last.get(pair)})
        last[pair] = d
    return out


def links_of(data, subject, e):
    """Зв'язки події із солярем, які видно з даних: [('same'|'point', аспект соляра), ('ruler',), ('tone',)]."""
    planet, point, _ = e["pair"]
    out = []
    if point in data["solar_hits"]:
        out.append(("point", data["solar_hits"][point][0]))
    if planet == data["ruler"]:
        out.append(("ruler",))
    if point_house(subject, point) == data["tone_house"]:
        out.append(("tone",))
    return out


def score(data, subject, e):
    planet, point, aspect = e["pair"]
    s = W_PLANET[planet] * W_KIND[e["kind"]] * (0.6 if e["kind"] == "near" and e["orb"] > FAR_NEAR else 1)
    no_time = getattr(subject, "no_time", False)    # без часу народження: ні управителя карти, ні соляра
    chart_ruler = None if no_time else cb.RULER_MODERN[subject.ascendant.sign].capitalize()
    s += 2 if point in PERSONAL else 1 if point == chart_ruler else 0
    s += 2 if not no_time and links_of(data, subject, e) else 0
    p = e["period"]
    if planet == "Mars" and p["start"] and p["end"] and (p["end"] - p["start"]).days > 20:
        s += 1                                   # ретроградний Марс стоїть біля точки тижнями (але нижче за повільні)
    if e["kind"] in ("exact", "near") and e.get("prev"):
        s -= 1                                   # повторна хвиля — коротко, «знову»
    return s


# --- складання тексту ------------------------------------------------------------------------------------------

class Memory:
    """Що вже сказано в огляді: пояснення дому точки — раз, формулювання чергуються (найрідше вжите)."""

    def __init__(self):
        self.count, self.points, self.links, self.ruler, self.steps = {}, set(), set(), 0, set()
        self.link_count, self.said = {}, set()

    def pick(self, options):
        best = min(options, key=lambda x: self.count.get(x if isinstance(x, str) else x[0], 0))
        k = best if isinstance(best, str) else best[0]
        self.count[k] = self.count.get(k, 0) + 1
        return best


def tense_i(day, today):
    """0 — майбутнє (дата не раніше обраної), 1 — минуле."""
    return 1 if day < today else 0


def verb(planet, point, aspect, again, past):
    v = TY.VERB[tr.NATURE[aspect]][past].format(again="знову " if again else "", acc=TY.NATAL_ACC[point],
                                     inst=TY.NATAL_INST[point])
    return v


def where_sentence(subject, points, mem, data, use_solar):
    """Де в житті: пояснення дому — раз на огляд для кожної точки (позначаються лише пояснені точки); дім Асцендента
    соляра — окремим висновком. Точки з різних домів: пояснюється перша."""
    new = [p for p in points if p not in mem.points]
    if not new:
        return ""
    if len(new) == 1 and new[0] in TY.POINT_GIST:
        mem.points.add(new[0])
        return TY.POINT_GIST[new[0]]
    named = [p for p in new if p not in TY.POINT_GIST]
    if not named:
        return ""
    h = point_house(subject, named[0])
    if h is None:                        # без часу народження домів немає (notime.py)
        return ""
    named = [p for p in named if point_house(subject, p) == h]
    mem.points.update(named)
    if use_solar and h == data["tone_house"] and ("tone", h) not in mem.links and len(named) == 1:
        mem.links.add(("tone", h))
        return TY.TONE.format(Point=TY.NAME[named[0]], h=h, note=TY.TONE_NOTE[h])
    area = mem.pick(TY.HOUSE_AREA[h])
    if len(named) == 1:
        return TY.WHERE.format(Point=TY.NAME[named[0]], h=h, area=area)
    return TY.WHERE_MANY.format(count=TY.COUNT.get(len(named), "Усі"), h=h, area=area)

def solar_sentences(data, subject, events, nature, mem):
    """Речення про соляр для подій однієї планети (одна чи дві точки): та сама точка в солярі — до LINK_MAX разів на
    пару «планета неба — точка»; дві точки з однаковим зв'язком — одним реченням; управитель року — до RULER_MAX."""
    planet = events[0]["pair"][0]
    groups = {}                                 # (точка соляра, її характер) → точки карти
    out = []
    for e in events:
        point = e["pair"][1]
        if point not in data["solar_hits"] or mem.link_count.get((planet, point), 0) >= TY.LINK_MAX:
            continue
        mem.link_count[(planet, point)] = mem.link_count.get((planet, point), 0) + 1
        sp, sp_nature, sp_aspect, _ = data["solar_hits"][point][0]
        if sp in tr.TRANSITING:
            sp_nature = nature_of(sp, sp_aspect)
        groups.setdefault((sp, sp_nature), []).append(point)
    for (sp, sp_nature), points in groups.items():
        sp_name = TY.SOLAR_POINT_NAME.get(sp, TY.NAME.get(sp, sp))
        inst = inst_many(points)
        if sp == planet and sp_nature == nature:
            text = mem.pick(TY.LINK_SAME).format(SP=sp_name, state=TY.SOLAR_STATE[sp_nature], inst=inst)
            end = [x for x in TY.LINK_SAME_END if x not in mem.said]
            if end:                                  # висновок зв'язку — щоразу інший, а коли скінчилися, без нього
                mem.said.add(end[0])
                text += " " + end[0]
            out.append(text)
        elif nature == "hard" and sp_nature != "hard":
            # друга опора в тому самому абзаці — інакше, ніж перша (23.12.2026: «Опора теж є: … Опора теж є: …»)
            again = any(x.startswith(TY.LINK_SUPPORT.split("{")[0]) for x in out)
            out.append((TY.LINK_SUPPORT_MORE if again else TY.LINK_SUPPORT).format(SP=sp_name, inst=inst))
        elif nature != "hard" and sp_nature == "hard":
            out.append(TY.LINK_EASE.format(SP=sp_name, inst=inst))
        elif nature == "hard":
            out.append(TY.LINK_BOTH_HARD.format(Point=" і ".join(TY.NAME[p] for p in points),
                                                SP_inst=TY.INST.get(sp, sp_name)))
        else:
            out.append(TY.LINK_BOTH_SOFT.format(SP=sp_name, inst=inst))
    out = [x for x in out if x not in mem.said]                 # те саме речення двічі за огляд — ні
    mem.said.update(out)
    month = events[0]["day"].month
    if planet == data["ruler"] and mem.ruler < TY.RULER_MAX and ("ruler", month) not in mem.links:
        mem.links.add(("ruler", month))
        mem.ruler += 1
        out.append(mem.pick(TY.RULER).format(Planet=TY.NAME[planet]))
    return out


def inst_many(points):
    """«вашим натальним Сонцем» / «вашими натальними Сонцем і Меркурієм» / з кутами — кожну окремо."""
    if len(points) == 1:
        return TY.NATAL_INST[points[0]]
    if any(p in ANGLE_HOUSE for p in points):
        return " і ".join(TY.NATAL_INST[p] for p in points)
    return TY.NATAL_INST_MANY.format(names=" і ".join(TY.INST[p] for p in points))

def result_sentence(options, past, mem, strict=False, before=""):
    """Висновок: найрідше вжитий варіант. strict — лише ще не вжитий (для додаткових абзаців); якщо таких немає —
    None, і абзац не складається: подія лишається в переліку «Також цього місяця», а висновок не повторюється."""
    fresh = [o for o in options if o[past] not in mem.said]
    if strict and not fresh:
        return None
    text = mem.pick(fresh or options)[past]
    mem.said.add(text)
    # «Тож» не тоді, коли «тож» уже є в самому висновку чи в попередньому реченні («…, тож… Тож…»)
    leads = [x for x in TY.LEADS if not (x == "Тож" and (", тож" in text or "тож" in before.split(". ")[-1]))]
    lead = mem.pick(leads)
    if lead == "У результаті" and text.startswith("це"):
        lead = "Тому"
    return TY.RESULT_LINE.format(lead=lead, result=text)


def station_near(data, e):
    """Розворот тієї самої планети в ±2 дні від «найближче підходить» — тоді факт про зупинку."""
    planet = e["pair"][0]
    return next((s for s in data["stations"] if s["planet"] == planet and abs((s["day"] - e["day"]).days) <= 2), None)


def single_paragraph(data, subject, e, today, mem, use_solar, near_mates=()):
    planet, point, aspect = e["pair"]
    nature = nature_of(planet, aspect)
    past = tense_i(e["day"], today)
    parts = []
    if e["kind"] == "near":
        st_ = station_near(data, e)
        mates = [e] + [m for m in near_mates]
        same_aspect = len({m["pair"][2] for m in mates}) == 1
        if same_aspect:
            target = TY.ASPECT_GEN[aspect] + " з " + inst_many([m["pair"][1] for m in mates])
        else:
            target = " і точного ".join(f'{TY.ASPECT_GEN[m["pair"][2]]} з {TY.NATAL_INST[m["pair"][1]]}' for m in mates)
        if st_:
            text = no_house(TY.NEAR_STATION[past], st_["house"]).format(
                d=fmt_d(e["day"]), Planet=TY.NAME[planet], h=st_["house"],
                                                aspect="{a}", inst="{i}")
        elif e["orb"] <= TY.NEAR_CLOSE_ORB:
            text = TY.NEAR[past].format(d=fmt_d(e["day"]), Planet=TY.NAME[planet], aspect="{a}", inst="{i}")
        else:
            text = TY.NEAR_FAR[past].format(d=fmt_d(e["day"]), Planet=TY.NAME[planet], aspect="{a}", inst="{i}")
        parts.append(text.replace("{a} з {i}", target))
        points = [m["pair"][1] for m in mates]
    else:
        fact = TY.FACT_AGAIN if e.get("prev") else TY.FACT       # повтор — «…, як і 22 липня 2026» (ритм)
        parts.append(fact.format(d=fmt_d(e["day"]), Planet=TY.NAME[planet], prev=fmt_d_year(e["prev"]) if e.get("prev")
                                 else "", verb=verb(planet, point, aspect, bool(e.get("prev")), past)))
        points = [point]
    if e.get("prev") and e["kind"] == "near":
        parts.append(TY.PREV[tense_i(e["prev"], today) == 0].format(prev=fmt_d_year(e["prev"])))
    where = where_sentence(subject, points, mem, data, use_solar)
    if where:
        parts.append(where)
    if use_solar:
        parts += solar_sentences(data, subject, [e] + list(near_mates), nature, mem)
    parts.append(result_sentence(TY.RESULT[planet][tr.NATURE[aspect]], past, mem, before=parts[-1] if parts else ""))
    return " ".join(parts)

def pair_paragraph(data, subject, e1, e2, today, mem, use_solar):
    """Та сама планета й характер, дві точки в одному домі: «12 лютого Сатурн… а 23 лютого — …»."""
    planet = e1["pair"][0]
    nature = nature_of(planet, e1["pair"][2])
    past = tense_i(e1["day"], today)
    obj = TY.NATAL_INST if tr.NATURE[e1["pair"][2]] == "hard" else TY.NATAL_ACC
    again = bool(e1.get("prev")) and bool(e2.get("prev"))       # «знову» — лише коли повторюються обидві
    parts = [TY.FACT_PAIR.format(d=fmt_d(e1["day"]), Planet=TY.NAME[planet],
                                 verb=verb(planet, e1["pair"][1], e1["pair"][2], again, past),
                                 d2=fmt_d(e2["day"]), obj2=obj[e2["pair"][1]])]
    where = where_sentence(subject, [e1["pair"][1], e2["pair"][1]], mem, data, use_solar)
    if where:
        parts.append(where)
    if use_solar:
        parts += solar_sentences(data, subject, [e1, e2], nature, mem)
    parts.append(result_sentence(TY.RESULT[planet][tr.NATURE[e1["pair"][2]]], past, mem, before=parts[-1] if parts else ""))
    return " ".join(parts)

def both_paragraph(data, subject, e1, e2, today, mem, use_solar):
    """Дві планети до тієї самої точки за тиждень: напруга й опора разом — один висновок."""
    point = e1["pair"][1]
    n1, n2 = nature_of(e1["pair"][0], e1["pair"][2]), nature_of(e2["pair"][0], e2["pair"][2])
    s1, s2 = TY.STATE[tr.NATURE[e1["pair"][2]]], TY.STATE[tr.NATURE[e2["pair"][2]]]
    past = tense_i(e1["day"], today)
    days = fmt_d(e1["day"]) if e1["day"] == e2["day"] else \
        (f"{e1['day'].day} і {fmt_d(e2['day'])}" if e1["day"].month == e2["day"].month
         else f"{fmt_d(e1['day'])} і {fmt_d(e2['day'])}")
    p1, p2 = TY.NAME[e1["pair"][0]], TY.NAME[e2["pair"][0]]
    parts = [TY.BOTH_FACT[past].format(d=days, gen=TY.NATAL_GEN[point]),
             (TY.BOTH_SAME[past].format(P1=p1, P2=p2, s1=s1) if s1 == s2
              else TY.BOTH_STATE[past].format(P1=p1, s1=s1, P2=p2, s2=s2))]
    for e in (e1, e2):
        if e.get("prev"):
            parts.append(TY.BOTH_PREV.format(Planet_gen=TY.GEN[e["pair"][0]],
                                             was="була" if e["prev"] < today else "буде", prev=fmt_d_year(e["prev"])))
    where = where_sentence(subject, [point], mem, data, use_solar)
    if where:
        parts.append(where)
    if use_solar:
        for e, n in ((e1, n1), (e2, n2)):
            parts += solar_sentences(data, subject, [e], n, mem)
    key = tuple(sorted((n1 if n1 != "conj" else "soft", n2 if n2 != "conj" else "soft"), key=lambda x: x != "hard"))
    parts.append(result_sentence(TY.MIX[key], past, mem, before=parts[-1] if parts else ""))
    return " ".join(parts)

def no_house(template, h):
    """Без часу народження (дому немає) — той самий шаблон без згадки дому: «… (ваш {h}-й дім)» і
    «… у вашому {h}-му домі» прибираються."""
    return template if h else template.replace(" (ваш {h}-й дім)", "").replace(" у вашому {h}-му домі", "")


def eclipse_paragraph(e, today, mem):
    past = tense_i(e["day"], today)
    parts = [TY.ECL_FACT[past].format(d=fmt_d(e["day"]), type=TY.ECL_TYPE[e["kind"]].get(e["type"], ""),
                                      kind=TY.ECL_KIND[e["kind"]]).replace("  ", " ")]
    near = TY.ECL_NEAR.format(inst=TY.NATAL_INST[e["near"]]) if e["near"] else ""
    if e["house"]:
        parts.append(TY.ECL_WHERE[past].format(h=e["house"], near=near, area=mem.pick(TY.HOUSE_AREA[e["house"]])))
    elif e["near"]:                      # без часу народження — лише близькість до вашої планети
        import texts_notime as TN
        parts.append(TN.ECL_NEAR[past].format(inst=TY.NATAL_INST[e["near"]]))
    parts.append(mem.pick(TY.ECL_MEANS[e["kind"]]))
    parts.append(result_sentence(TY.ECL_RESULT[e["kind"]], past, mem, before=parts[-1] if parts else ""))
    return " ".join(parts)


def groups_of(events, subject):
    """Групи для абзаців: «найближче» однієї планети в ±2 дні (один розворот) — разом; дві планети до однієї точки
    за тиждень; одна планета з тим самим характером до двох точок одного дому в місяці; інакше — подія сама."""
    used, out = set(), []
    for i, e in enumerate(events):
        if i in used:
            continue
        used.add(i)
        if e["kind"] == "near":
            mates = [j for j, f in enumerate(events) if j not in used and f["kind"] == "near"
                     and f["pair"][0] == e["pair"][0] and abs((f["day"] - e["day"]).days) <= 2
                     and tr.NATURE[f["pair"][2]] == tr.NATURE[e["pair"][2]]]
            used.update(mates)
            out.append(("near", e, [events[j] for j in mates]))
            continue
        mate = None
        for j, f in enumerate(events):
            if j in used or f["kind"] != "exact":
                continue
            if f["pair"][1] == e["pair"][1] and f["pair"][0] != e["pair"][0] \
                    and abs((f["day"] - e["day"]).days) <= GROUP_DAYS:
                mate = ("both", j)
                break
            if f["pair"][0] == e["pair"][0] and f["pair"][1] != e["pair"][1] \
                    and tr.NATURE[f["pair"][2]] == tr.NATURE[e["pair"][2]] \
                    and point_house(subject, e["pair"][1]) is not None                     and point_house(subject, f["pair"][1]) == point_house(subject, e["pair"][1]):
                mate = ("pair", j)
                break
        if mate:
            used.add(mate[1])
            first, second = sorted((e, events[mate[1]]), key=lambda x: x["day"])
            out.append((mate[0], first, second))
        else:
            out.append(("one", e, None))
    return out

def result_options(group):
    """Варіанти висновку абзацу (ті самі, що бере *_paragraph)."""
    kind, e1, e2 = group
    if kind == "eclipse":
        return TY.ECL_RESULT[e1["kind"]]
    if kind == "both":
        n1, n2 = nature_of(e1["pair"][0], e1["pair"][2]), nature_of(e2["pair"][0], e2["pair"][2])
        return TY.MIX[tuple(sorted((n1 if n1 != "conj" else "soft", n2 if n2 != "conj" else "soft"),
                                   key=lambda x: x != "hard"))]
    return TY.RESULT[e1["pair"][0]][tr.NATURE[e1["pair"][2]]]


def has_fresh(group, today, mem):
    past = tense_i(group[1]["day"], today)
    return any(o[past] not in mem.said for o in result_options(group))


def members(group):
    """Події групи-абзацу (для затемнення — порожньо)."""
    kind, e1, e2 = group
    if kind == "eclipse":
        return []
    if kind == "near":
        return [e1] + list(e2)
    return [x for x in (e1, e2) if x]


def month_item(data, subject, a, b, today, mem, use_solar=True, first_open=False):
    """Пункт місяця: заголовок, абзаци (головне — для всіх режимів, решта — «Повністю»), поради, «Чому так?»."""
    past_month = b <= today
    inside = lambda d: a <= d < b                                                    # noqa: E731
    evs = [e for e in data["events"] if inside(e["day"])]
    stage = [e for e in evs if e["kind"] in ("exact", "near")]
    for e in stage:
        e["score"] = score(data, subject, e)
    stage.sort(key=lambda e: (-e["score"], e["day"]))
    slow_exact = [e for e in stage if e["pair"][0] in SLOW]
    slow_start = [e for e in evs if e["kind"] == "start" and e["pair"][0] in SLOW]
    ecl = [e for e in data["eclipses"] if inside(e["day"])]
    quiet = not slow_start and not slow_exact
    # кандидати в абзаци: групи транзитів і затемнення, за вагою
    cands = [(max(x["score"] for x in members(g)) + (GROUP_BONUS if len(members(g)) > 1 else 0), g)
             for g in groups_of(stage, subject)]
    cands += [(ECLIPSE_SCORE + (2 if e["near"] else 0), ("eclipse", e, None)) for e in ecl]
    cands.sort(key=lambda c: (-c[0], c[1][1]["day"]))
    chosen = []
    paras, modes, steps, why, described = [], [], [], [], set()
    for _, g in cands:                           # додатковий абзац — лише з висновком, якого ще не було в огляді
        if len(chosen) >= MAIN_LIMIT:
            break
        if chosen and not has_fresh(g, today, mem):
            continue                             # подія лишається в переліку «Також цього місяця»
        n = len(chosen)
        chosen.append(g)
        kind, e1, e2 = g
        if kind == "eclipse":
            text = eclipse_paragraph(e1, today, mem)
            described.add(("eclipse", e1["day"]))
        elif kind == "both":
            text = both_paragraph(data, subject, e1, e2, today, mem, use_solar)
        elif kind == "pair":
            text = pair_paragraph(data, subject, e1, e2, today, mem, use_solar)
        elif kind == "near":
            text = single_paragraph(data, subject, e1, today, mem, use_solar, near_mates=e2)
        else:
            text = single_paragraph(data, subject, e1, today, mem, use_solar)
        if kind != "eclipse":
            described.update(id(x) for x in members(g))
        paras.append(it.euphony(text))
        modes.append("" if n == 0 else "full")
        why += why_lines(data, subject, g, use_solar)
    q_exact = TY.QUIET_EXACT.get(len(slow_exact))
    if quiet and q_exact:
        lead = TY.QUIET[past_month].format(mon=TY.MONTHS_LOC[a.month - 1], exact=q_exact[0], exact_past=q_exact[1])
        if paras:
            paras[0] = lead + " " + paras[0]
        else:
            paras.append(lead)
            modes.append("")
    # фон: Сонце вашими домами
    sun_text, sun_house = sun_sentence(data, a, b, today, use_solar, mem)
    if sun_text:
        paras.append(it.euphony(sun_text))
        modes.append("full" if paras[:-1] else "")
        why.append(W.rule("дім Сонця неба — на полудень за всесвітнім часом, за куспідами вашої карти"))
    # списки «Повністю»
    also = also_items(data, evs, ecl, described, a, b)
    if also:
        paras.append(TY.ALSO.format(items=" · ".join(also)))
        modes.append("full")
    cont = continuing(data, evs, a, b)
    if cont:
        paras.append(TY.CONTINUE.format(items=", ".join(cont)))
        modes.append("full")
    pointer = pointer_line(data, b)
    if pointer:
        paras.append(pointer)
        modes.append("full")
    links = []
    if first_open:
        paras.append(TY.LINKS_TEXT if use_solar else TY.LINKS_TEXT_FREE)
        modes.append("full")
        links = [{"text": "«Ваш рік · транзити»", "step": "Ваш рік · транзити", "key": None}]
        if use_solar:
            links.append({"text": "«Соляр»", "step": "Соляр", "key": None})
    if not past_month:
        steps = month_steps(data, subject, chosen, sun_house, today, b, mem)
    title = month_title(a, b) + (f" — {TY.QUIET_MARK}" if quiet else "")
    why.append(W.rule("головне — найвагоміша подія місяця: точні дати повільних планет, транзити до Сонця, Місяця, "
                      "Асцендента, MC і управителя карти" + (" та зв'язки із солярем" if use_solar else "")
                      + " — вище; повторна хвиля — нижче"))
    item = {"title": title, "paragraphs": paras, "para_modes": modes, "steps": steps, "why": W.dedupe(why),
            "text": " ".join(paras), "start": a, "end": b, "past": past_month, "now": a <= today < b,
            "quiet": quiet, "key": f"year-{a:%Y%m%d}",
            "events": event_titles(evs, ecl, data, a, b), "headline": headline(chosen)}
    if links:
        item["links"] = links
    return item


def sun_sentence(data, a, b, today, use_solar, mem):
    """Фон місяця: Сонце вашими домами. Повертає (текст, дім Сонця для поради)."""
    days = [(d, h) for d, h in sorted(data["sun"].items()) if a <= d < b and h]
    if not days:
        return "", None
    changes = [(d, h) for i, (d, h) in enumerate(days) if i and h != days[i - 1][1]]
    if not changes:
        h = days[0][1]
        text = TY.SUN_ALL[b <= today].format(h=h, x=TY.SUN_FOCUS[h])
    else:
        d, h = changes[-1]
        if d <= today < b:
            text = TY.SUN_NOW.format(d=fmt_d(d), h=h, x=TY.SUN_FOCUS[h])
        else:
            text = TY.SUN_FROM[d < today].format(d=fmt_d(d), h=h, x=TY.SUN_FOCUS[h])
    if use_solar and h == data["tone_house"] and ("tone", h) not in mem.links:
        mem.links.add(("tone", h))
        text += " " + TY.SUN_TONE.format(note=TY.TONE_NOTE[h])
    return text, h


def month_steps(data, subject, chosen, sun_house, today, b, mem):
    """До STEPS_LIMIT порад: до кожної описаної події, що ще не минула, і на час, поки Сонце в домі."""
    steps = []
    for kind, e1, e2 in chosen:
        if len(steps) >= STEPS_LIMIT - 1:
            break
        e = e1 if e1["day"] >= today or kind not in ("both", "pair") else e2
        if e["day"] < today:
            continue
        if kind == "eclipse":
            steps.append((e["day"], TY.ECL_STEP_LABEL.format(d=fmt_d(e["day"])), TY.ECL_STEP[e["kind"]] + "."))
            continue
        planet, point, aspect = e["pair"]
        h = point_house(subject, point)
        # без часу народження (дому немає) — авторські поради транзитів для самої планети неба
        pool = TY.STEP[h][tr.NATURE[aspect]] if h else tr.T.TRANSIT_STEP[planet][tr.NATURE[aspect]]
        options = [s for s in pool if s not in mem.steps]
        if not options:
            continue
        text = options[0]
        mem.steps.add(text)
        steps.append((e["day"], TY.STEP_LABEL.format(d=fmt_d(e["day"])), text + "."))
    if sun_house and TY.SUN_STEP[sun_house] not in mem.steps:
        mem.steps.add(TY.SUN_STEP[sun_house])
        steps.append((b, TY.SUN_STEP_LABEL.format(h=sun_house), TY.SUN_STEP[sun_house] + "."))
    return [(it.euphony(k + ".")[:-1], it.euphony(v)) for _, k, v in sorted(steps, key=lambda x: x[0])]


def title_of(pair):
    return tr.title_of(*pair[:2], pair[2])


def also_items(data, evs, ecl, described, a, b):
    """Решта подій місяця — дати й назви, за датою."""
    rows = []
    for e in evs:
        if id(e) in described:
            continue
        d, title = fmt_d(e["day"]), title_of(e["pair"])
        if e["kind"] == "exact":
            rows.append((e["day"], (TY.ALSO_AGAIN if e.get("prev") else TY.ALSO_EXACT).format(d=d, title=title)))
        elif e["kind"] == "near":
            rows.append((e["day"], TY.ALSO_NEAR.format(d=d, title=title)))
        elif e["kind"] == "start":
            rows.append((e["day"], TY.ALSO_START.format(d=d, title=title)))
        elif e["kind"] == "end":
            rows.append((e["day"], TY.ALSO_END.format(d=d, title=title)))
    for s in data["stations"]:
        if a <= s["day"] < b and show_station(data, s):
            rows.append((s["day"], no_house(TY.ALSO_STATION[s["type"]], s["house"]).format(
                d=fmt_d(s["day"]), planet=TY.NAME[s["planet"]], h=s["house"])))
    for e in ecl:
        if ("eclipse", e["day"]) not in described:
            rows.append((e["day"], no_house(TY.ALSO_ECLIPSE, e["house"]).format(
                d=fmt_d(e["day"]), type=TY.ECL_TYPE[e["kind"]].get(e["type"], ""),
                                                           kind=TY.ECL_KIND[e["kind"]], h=e["house"])))
    return [r for _, r in sorted(rows, key=lambda r: r[0])]


def show_station(data, s):
    """Розвороти Меркурія, Венери й Марса — завжди; повільних — лише коли планета саме в періоді з точкою карти
    (тоді розворот і творить хвилю)."""
    if s["planet"] in FAST_STATIONS:
        return True
    return any(p["planet"] == s["planet"] and tr.is_active(p, s["day"]) for p in data["periods"])


def continuing(data, evs, a, b):
    """Довгі транзити повільних планет, що тривають увесь місяць без жодної події в ньому — лише назви."""
    with_events = {id(e["period"]) for e in evs}
    out = []
    for p in data["periods"]:
        if p["planet"] == "Mars" or id(p) in with_events:
            continue
        if (p["start"] is None or tr._local_day(p["start"]) < a) and \
                (p["end"] is None or tr._local_day(p["end"]) >= b - timedelta(days=1)):
            out.append(f"{tr.title_of(p['planet'], p['point'], p['aspect'])}")
    return sorted(out)


def pointer_line(data, b):
    """Точна дата повільної планети в перші POINTER_DAYS дні наступного місяця — рядок без пояснення."""
    soon = [e for e in data["events"] if e["kind"] == "exact" and e["pair"][0] in SLOW
            and b <= e["day"] < b + timedelta(days=POINTER_DAYS) and e["day"] < data["s1"]]
    if not soon:
        return ""
    e = min(soon, key=lambda e: e["day"])
    return TY.POINTER.format(d=fmt_d(e["day"]), title=title_of(e["pair"]))


def event_titles(evs, ecl, data, a, b):
    """Для стрічки й безкоштовної версії: дати й назви подій місяця (без тлумачення)."""
    rows = [(e["day"], f"{fmt_d(e['day'])} · {title_of(e['pair'])}") for e in evs if e["kind"] in ("exact", "near")]
    rows += [(e["day"], f"{fmt_d(e['day'])} · {TY.ECL_TYPE[e['kind']].get(e['type'], '')} {TY.ECL_KIND[e['kind']]} "
                        f"затемнення") for e in ecl]
    return [t for _, t in sorted(rows)]


def headline(chosen):
    """Коротко для стрічки: дата й назва головної події."""
    if not chosen:
        return ""
    kind, e, _ = chosen[0]
    if kind == "eclipse":
        return f"{fmt_d(e['day'])} · {TY.ECL_KIND[e['kind']]} затемнення"
    return f"{fmt_d(e['day'])} · {title_of(e['pair'])}"


def why_lines(data, subject, group, use_solar=True):
    """Дані для «Чому так?». Без соляра (зразок безкоштовної версії) — без рядків про соляр."""
    kind, e1, e2 = group
    if kind == "eclipse":
        e = e1
        lines = [f"{TY.ECL_KIND[e['kind']].capitalize()} затемнення ({e['type']}, бібліотека): "
                 f"{_utc(e['iso'])}, {nc.fmt_pos(e['sign'], e['pos'])}" + (f", ваш {e['house']}-й дім" if e['house'] else "")]
        if e["near"]:
            lines.append(W.pos(subject, e["near"]))
        return lines
    lines = []
    for e in members(group):
        planet, point, aspect = e["pair"]
        lines.append(W.pos(subject, point))
        lines.append(f"{title_of(e['pair'])}: {tr.period_line(e['period'])}")
        for sp, _, sp_aspect, orb in (data["solar_hits"].get(point, [])[:1] if use_solar else []):
            lines.append(f"{TY.SOLAR_POINT_NAME.get(sp, TY.NAME.get(sp, sp))} соляра → {TY.NAME[point]}: "
                         f"{nc.ASPECTS_UK[sp_aspect]}, орбіс {tr.fmt_orb(orb)}°")
        if use_solar and planet == data["ruler"]:
            lines.append(f"Управитель року: {TY.NAME[planet]} (керує знаком Асцендента соляра)")
        if e["kind"] == "near":
            st_ = station_near(data, e)
            if st_:
                lines.append(f"{TY.NAME[planet]} {'ретроградний' if st_['type'] == 'SR' else 'прямий'} з "
                             f"{_utc(st_['iso'])}, {nc.fmt_pos(st_['sign'], st_['pos'])}" + (f", ваш {st_['house']}-й дім" if st_['house'] else ""))
    return lines


def _utc(iso):
    t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return t.astimezone().strftime("%d.%m.%Y, %H:%M") + " за часом цього комп'ютера"


# --- огляд ----------------------------------------------------------------------------------------------------

def year_reading(subject, day=None, city=None):
    """Огляд року: {"title", "period_text", "place", "months": [пункт місяця], "sample": поточний місяць без соляра,
    "intro", "tone": (Асцендент соляра, його натальний дім, управитель року)}."""
    import notime
    import texts_notime as TN
    day = day or date.today()
    data = dict(year_data(subject, day, city))
    data["events"] = transit_events(data)
    # без часу народження (notime.py): соляр не порахувати — місяці лише з транзитів, тексти — без домів.
    # Межі року (повернення Сонця) зсуваються щонайбільше на добу, тож їх лишаємо.
    unknown = notime.of(subject) is not None
    if unknown:
        subject = notime.View(subject)
    mem = Memory()
    months, first_open = [], True
    for a, b in data["months"]:
        open_now = first_open and b > day
        months.append(month_item(data, subject, a, b, day, mem, use_solar=not unknown, first_open=open_now))
        if open_now:
            first_open = False
    cur = next(((a, b) for a, b in data["months"] if a <= day < b), data["months"][0])
    sample = month_item(data, subject, cur[0], cur[1], day, Memory(), use_solar=False, first_open=True)
    sr = data["sr"]
    return {"title": f"{TY.TITLE} {data['start'].year}–{data['end'].year}", "date": day,
            "period_text": f"з {tr.fmt_day(data['s0'])} до {tr.fmt_day(data['s1'])}",
            "place": data["place"], "intro": TY.INTRO, "months": months, "sample": sample,
            "start": data["start"], "end": data["end"],
            "tone": None if unknown else {"sign": sr.ascendant.sign, "house": data["tone_house"],
                                          "ruler": data["ruler"]},
            "no_time": TN.YEAR_NOTE if unknown else ""}
