"""Прогресії (07.12.2026; рішення користувачки — Natal project\\Прогресії_зразок_2026-12-07.md).

Вторинні прогресії «день за рік» рахує бібліотека: SecondaryProgressionFactory будує звичайну карту на іншу дату
(народження + вік у роках × 1 доба, рік — 365,24219 доби). Звідси беремо лише довготи й знаки планет. Дім
прогресивного Місяця — за куспідами карти народження (рішення користувачки): «прогресивні доми» бібліотеки
обертаються на повне коло щороку й не збігаються з astro.com. Фаза — 8 фаз по 45° кута Сонце → Місяць, як у солярі.
Дати змін (знак, дім, фаза) — перебір із кроком і поділ проміжку навпіл до 12 годин реального часу.
"""
import contextlib
import logging
from datetime import date, datetime, time, timedelta, timezone

from kerykeion import ChartDataFactory, ChartDrawer
from kerykeion.secondary_progressions.factory import SecondaryProgressionFactory

import chart_base as cb
import chart_lang
import chart_style
import interpret as it
import natal_core as nc
import quiet_logs
import solar
import texts_core as TC
import texts_progressions as T
import texts_solar_art as TA
import why as W
from transits import count_word, fmt_day

PLANETS = ["Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]   # без Місяця
LIFE_YEARS = 100              # зміни знаків — у межах 100 років від народження
MOON_STEP = timedelta(days=30)        # Місяць проходить 1–1,3° за місяць: зміну знака, дому чи фази не пропустити
PLANET_STEP = timedelta(days=120)     # Меркурій — до ~2° за рік: зміну знака за 4 місяці не пропустити
PRECISION = timedelta(hours=12)
SOON = timedelta(days=365)    # порада до зміни, що попереду, — лише коли до неї менше року (рішення 07.12.2026)
MOON_BACK = 31                # роки назад для пошуку прогресивного молодика (цикл ~29,5 року)
MOON_AHEAD = 6                # роки вперед: наступна зміна знака, дому й фази

ELEMENT = {s: e for e, signs in {"Fire": "Ari Leo Sag", "Earth": "Tau Vir Cap", "Air": "Gem Lib Aqu",
                                 "Water": "Can Sco Pis"}.items() for s in signs.split()}
FRIENDLY = {frozenset(("Fire", "Air")), frozenset(("Earth", "Water"))}
WHEEL_POINTS = [x for x in nc.ACTIVE_POINTS if x not in ("Ascendant", "Medium_Coeli", "Descendant", "Imum_Coeli")]
SIGN_TO = {"Ari": "в Овен", "Tau": "у Телець", "Gem": "у Близнюки", "Can": "у Рак", "Leo": "у Лев", "Vir": "у Діву",
           "Lib": "у Терези", "Sco": "у Скорпіон", "Sag": "у Стрілець", "Cap": "у Козеріг", "Aqu": "у Водолій",
           "Pis": "у Риби"}


@contextlib.contextmanager
def _quiet():
    with quiet_logs.quiet():           # спільний лічильник для одночасних розрахунків (18.12.2026)
        yield


def birth_utc(subject):
    return datetime.fromisoformat(subject.iso_formatted_utc_datetime).astimezone(timezone.utc)


def moment_of(day):
    """Обрана дата — полудень UTC цього дня."""
    return datetime.combine(day, time(12), timezone.utc)


class Progressed:
    """Прогресивні карти однієї натальної карти з кешем за моментом реального часу."""

    def __init__(self, subject):
        self.subject, self.birth, self._cache = subject, birth_utc(subject), {}

    def at(self, moment):
        key = moment.replace(microsecond=0)
        if key not in self._cache:
            with _quiet():
                self._cache[key] = SecondaryProgressionFactory.compute(
                    self.subject, target_iso_utc_datetime=key.strftime("%Y-%m-%dT%H:%M:%SZ"))
        return self._cache[key]

    def edges(self, value, start, end, step):
        """Моменти, коли value(прогресивна карта) змінюється: [(перший момент нового значення, старе, нове)]."""
        start = max(start, self.birth)
        out, t, prev = [], start, value(self.at(start))
        while t < end:
            t2 = min(t + step, end)
            cur = value(self.at(t2))
            if cur != prev:
                a, b = t, t2
                while b - a > PRECISION:
                    mid = a + (b - a) / 2
                    if value(self.at(mid)) == prev:
                        a = mid
                    else:
                        b = mid
                inner = value(self.at(b))
                out.append((b, prev, inner))
                if inner != cur:              # дві зміни за крок (рідко): решту знайде наступний перебір
                    t2 = b
                    cur = inner
            t, prev = t2, cur
        return out


def phase_of(p):
    return int(((p.moon.abs_pos - p.sun.abs_pos) % 360) // 45)


def angle_of(p):
    return (p.moon.abs_pos - p.sun.abs_pos) % 360


def natal_house(subject, lon):
    return cb.house_of_longitude(subject, lon)


def window(edges, now):
    """(з якого моменту, до якого моменту) для значення, що діє в момент now; None — від народження / поза пошуком."""
    before = [e for e in edges if e[0] <= now]
    after = [e for e in edges if e[0] > now]
    return (before[-1][0] if before else None), (after[0] if after else None)


def day_of(moment):
    return moment.date()


def years_between(a, b):
    return (b - a).total_seconds() / 86400 / 365.24219


# --- Розрахунок -----------------------------------------------------------------------------------------------
def progression_data(subject, day):
    pg = Progressed(subject)
    now = moment_of(day)
    p = pg.at(now)
    house = natal_house(subject, p.moon.abs_pos)
    moon_edges = pg.edges(lambda s: (s.moon.sign, natal_house(subject, s.moon.abs_pos), phase_of(s)),
                          now - timedelta(days=int(365.25 * MOON_BACK)), now + timedelta(days=int(365.25 * MOON_AHEAD)),
                          MOON_STEP)
    sign_edges = [(t, a[0], b[0]) for t, a, b in moon_edges if a[0] != b[0]]
    house_edges = [(t, a[1], b[1]) for t, a, b in moon_edges if a[1] != b[1]]
    phase_edges = [(t, a[2], b[2]) for t, a, b in moon_edges if a[2] != b[2]]
    new_moons = [e for e in phase_edges if e[2] == 0 and e[1] == 7]
    ingresses = []
    end = pg.birth + timedelta(days=365.24219 * LIFE_YEARS)
    for planet in PLANETS:
        attr = planet.lower()
        for t, old, new in pg.edges(lambda s, a=attr: getattr(s, a).sign, pg.birth, end, PLANET_STEP):
            ingresses.append({"planet": planet, "when": t, "old": old, "new": new,
                              "back": bool(getattr(pg.at(t), attr).retrograde)})
    ingresses.sort(key=lambda e: e["when"])
    if not new_moons:              # молодик міг бути раніше за межу пошуку чи до народження
        cycle_start = None
    else:
        cycle_start = [e for e in new_moons if e[0] <= now]
        cycle_start = cycle_start[-1][0] if cycle_start else None
    next_new = next((e[0] for e in new_moons if e[0] > now), None)
    return {"day": day, "now": now, "birth": pg.birth, "progressed": p, "house": house,
            "eph": datetime.fromisoformat(p.iso_formatted_utc_datetime).astimezone(timezone.utc),
            "sign_window": window(sign_edges, now), "house_window": window(house_edges, now),
            "phase_window": window(phase_edges, now), "cycle_start": cycle_start, "next_new": next_new,
            "searched_from": max(pg.birth, now - timedelta(days=int(365.25 * MOON_BACK))),
            "ingresses": ingresses, "end": end}


# --- Тексти ---------------------------------------------------------------------------------------------------
def d(moment):
    return fmt_day(day_of(moment))


def fmt_pos(point):
    return nc.fmt_pos(point.sign, point.position)


class Memory:
    """Поради за читання не повторюються (правило 10 навику)."""

    def __init__(self):
        self.steps = set()

    def step(self, label, text):
        if text in self.steps:
            return []
        self.steps.add(text)
        return [(label, text)]


def moon_relation(subject, sign):
    natal = subject.moon.sign
    loc = it.SIGN_LOC[natal]
    if natal == sign:
        return T.MOON_SAME_SIGN.format(loc=loc)
    a, b = ELEMENT[natal], ELEMENT[sign]
    if a == b:
        return T.MOON_SAME_ELEMENT.format(loc=loc, element=T.ELEMENT_LOC[a])
    if frozenset((a, b)) in FRIENDLY:
        return T.MOON_FRIENDLY.format(loc=loc)
    return T.MOON_OTHER.format(loc=loc)


def why_base(data):
    eph = data["eph"]
    return [T.WHY_DATE.format(eph=fmt_day(eph.date()), time=f"{eph:%H:%M}")]


def moon_sign_item(subject, data, mem):
    p, (since, nxt) = data["progressed"], data["sign_window"]
    sign, loc = p.moon.sign, it.SIGN_LOC[p.moon.sign]
    inst = TA.SIGN_INST[sign]
    if since is None and data["searched_from"] <= data["birth"] and nxt:
        fact = T.MOON_SIGN_FACT_BIRTH.format(inst=inst, until=d(nxt[0]), next_acc=SIGN_TO[nxt[2]])
    elif nxt:
        fact = T.MOON_SIGN_FACT.format(since=d(since or data["birth"]), inst=inst, until=d(nxt[0]),
                                       next_acc=SIGN_TO[nxt[2]])
    else:
        fact = T.MOON_SIGN_FACT_OPEN.format(since=d(since or data["birth"]), inst=inst)
    body, step = T.MOON_SIGN[sign]
    text = " ".join([fact, body, moon_relation(subject, sign)])
    label = (T.MOON_SIGN_STEP_LABEL.format(loc=loc, until=d(nxt[0])) if nxt
             else T.MOON_SIGN_STEP_LABEL_OPEN.format(loc=loc))
    item = solar.make_item(T.MOON_SIGN_TITLE.format(loc=loc), [text], mem.step(label, step), sign=sign,
                           key="prog-moon-sign")
    item["why"] = why_base(data) + [T.WHY_MOON.format(pos=fmt_pos(p.moon)),
                                    T.WHY_NATAL_MOON.format(pos=fmt_pos(subject.moon)), W.rule(T.WHY_RULE_DAY)]
    return item


def moon_house_item(subject, data, mem):
    p, h, (since, nxt) = data["progressed"], data["house"], data["house_window"]
    if since is None and data["searched_from"] <= data["birth"] and nxt:
        fact = T.MOON_HOUSE_FACT_BIRTH.format(h=h, until=d(nxt[0]), nxt=nxt[2])
    elif nxt:
        fact = T.MOON_HOUSE_FACT.format(since=d(since or data["birth"]), h=h, until=d(nxt[0]), nxt=nxt[2])
    else:
        fact = T.MOON_HOUSE_FACT_OPEN.format(since=d(since or data["birth"]), h=h)
    body, step = T.MOON_HOUSE[h]
    need = T.MOON_SIGN_IN_HOUSE.format(loc=it.SIGN_LOC[p.moon.sign], need=T.SIGN_NEED[p.moon.sign])
    label = (T.MOON_HOUSE_STEP_LABEL.format(h=h, until=d(nxt[0])) if nxt
             else T.MOON_HOUSE_STEP_LABEL_OPEN.format(h=h))
    item = solar.make_item(T.MOON_HOUSE_TITLE.format(h=h), [" ".join([fact, body, need])], mem.step(label, step),
                           house=h, key="prog-moon-house")
    item["why"] = why_base(data) + [T.WHY_MOON.format(pos=fmt_pos(p.moon)), W.cusp(subject, h),
                                    W.rule(T.WHY_RULE_HOUSE)]
    return item


def phase_item(subject, data, mem):
    p, (since, nxt) = data["progressed"], data["phase_window"]
    i, angle = phase_of(p), angle_of(p)
    gen = T.PHASE_GEN[i]
    if since is None and data["searched_from"] <= data["birth"] and nxt:
        fact = T.PHASE_FACT_BIRTH.format(angle=f"{angle:.0f}", gen=gen, until=d(nxt[0]))
    elif nxt:
        fact = T.PHASE_FACT.format(angle=f"{angle:.0f}", gen=gen, since=d(since or data["birth"]), until=d(nxt[0]))
    else:
        fact = T.PHASE_FACT_OPEN.format(angle=f"{angle:.0f}", gen=gen, since=d(since or data["birth"]))
    if data["cycle_start"]:
        cycle = T.PHASE_CYCLE.format(start=d(data["cycle_start"]))
    elif data["searched_from"] <= data["birth"] and data["next_new"]:
        cycle = T.PHASE_CYCLE_BIRTH.format(next=d(data["next_new"]))
    else:
        cycle = T.PHASE_CYCLE_BIRTH_PAST
    body, step = T.PHASE[i]
    paras = [" ".join([fact, cycle, body] + ([T.PHASE_NEXT.format(until=d(nxt[0]), gen=T.PHASE_GEN[nxt[2]])]
                                            if nxt else []))]
    label = T.PHASE_STEP_LABEL.format(gen=gen, until=d(nxt[0])) if nxt else T.PHASE_STEP_LABEL_OPEN.format(gen=gen)
    item = solar.make_item(T.PHASE_TITLE.format(name=T.PHASE_NAME[i]), paras, mem.step(label, step), phase=i,
                           key="prog-phase")
    item["why"] = why_base(data) + [T.WHY_SUN.format(pos=fmt_pos(p.sun)), T.WHY_MOON.format(pos=fmt_pos(p.moon)),
                                    T.WHY_ANGLE.format(angle=f"{angle:.1f}".replace(".", ",")),
                                    W.rule(T.WHY_RULE_PHASE)]
    return item


def change_phrase(planet, sign):
    if planet in T.PLANET_SIGN:
        return T.PLANET_SIGN[planet][sign]
    return T.SLOW_PHRASE[planet].format(tone=T.SIGN_TONE[sign]), T.SLOW_STEP[sign]


def ingress_item(subject, data, e, following, mem):
    """Зміна знака: та, що вже відбулася й триває, або найближча попереду."""
    planet, now = e["planet"], data["now"]
    name, loc, date_text = nc.PLANET_UK[planet], it.SIGN_LOC[e["new"]], d(e["when"])
    old, new = "з " + TC.SIGN_GEN[e["old"]], SIGN_TO[e["new"]]
    phrase, step = change_phrase(planet, e["new"])
    past = e["when"] <= now
    if past:
        template = T.ING_PAST_BACK if e["back"] else T.ING_PAST
        fact = template.format(date=date_text, your=T.YOUR.get(planet, "ваш"), prog=T.PROG[planet],
                               go=T.PAST_GO.get(planet, "перейшов"), back=T.PAST_BACK.get(planet, "повернувся"),
                               old=old, new=new)
        fact += T.ING_UNTIL.format(until=d(following["when"])) if following else " " + T.ING_STAYS
        tail = T.ING_NOW.format(phrase=phrase)
        label = (T.ING_STEP_LABEL.format(planet=name, loc=loc, until=d(following["when"])) if following
                 else T.ING_STEP_LABEL_OPEN.format(planet=name, loc=loc))
        steps = mem.step(label, step)
    else:
        template = T.ING_FUTURE_BACK if e["back"] else T.ING_FUTURE
        fact = template.format(date=date_text, prog=T.PROG[planet], old=old, new=new)
        fact = fact[0].upper() + fact[1:]
        tail = (T.ING_THEN_BACK if e["back"] else T.ING_THEN).format(phrase=phrase)
        steps = (mem.step(T.ING_STEP_LABEL_SOON.format(planet=name, loc=loc, date=date_text), step)
                 if e["when"] - now < SOON else [])
    text = " ".join([fact, T.GIST[planet], tail])
    item = solar.make_item(T.ING_TITLE.format(planet=name, loc=loc, date=date_text), [text], steps, planet=planet,
                           sign=e["new"], past=past, key=f"prog-{planet.lower()}-{e['when']:%Y%m%d}")
    p_now = data["progressed"]
    item["why"] = why_base(data) + [T.WHY_PLANET.format(planet=name, natal=fmt_pos(getattr(subject, planet.lower())),
                                                        prog=fmt_pos(getattr(p_now, planet.lower()))),
                                    W.rule(T.WHY_RULE_INGRESS)]
    return item


def age_text(data, moment):
    return count_word(int(years_between(data["birth"], moment)), "рік", "роки", "років")


def ingress_items(subject, data, mem):
    now, items, ing = data["now"], [], data["ingresses"]
    by_planet = {p: [e for e in ing if e["planet"] == p] for p in PLANETS}
    for planet in PLANETS:                                  # що вже змінилося й триває
        done = [e for e in by_planet[planet] if e["when"] <= now]
        if done:
            ahead = [e for e in by_planet[planet] if e["when"] > now]
            items.append(ingress_item(subject, data, done[-1], ahead[0] if ahead else None, mem))
    for e in sorted((next((e for e in by_planet[p] if e["when"] > now), None) for p in PLANETS),
                    key=lambda e: e["when"] if e else data["end"]):     # найближча зміна кожної планети
        if e:
            items.append(ingress_item(subject, data, e, None, mem))
    still = [nc.PLANET_UK[p] for p in PLANETS if not by_planet[p]]
    if still and len(still) < len(PLANETS):
        names = ", ".join(still[:-1]) + " і " + still[-1] if len(still) > 1 else still[0]
        items.append(solar.make_item(T.NO_CHANGE_TITLE, [T.NO_CHANGE.format(names=names)], [], key="prog-still"))
    if ing:
        lines = [T.TABLE_LINE.format(date=e["when"].strftime("%d.%m.%Y"), age=age_text(data, e["when"]),
                                     planet=nc.PLANET_UK[e["planet"]], old="з " + TC.SIGN_GEN[e["old"]],
                                     new=SIGN_TO[e["new"]],
                                     mark=(T.TABLE_BACK if e["back"] else "") + (T.TABLE_AHEAD if e["when"] > now else ""))
                 for e in ing]
        table = solar.make_item(T.TABLE_TITLE, lines, [], key="prog-table")
        table["list"] = True
        items.append(table)
    else:
        items.append(solar.make_item(T.NO_CHANGE_TITLE, [T.NONE_AT_ALL], [], key="prog-still"))
    return items


def glance(reading):
    data = reading["data"]
    p, nxt = data["progressed"], data["sign_window"][1]
    tiles = [(T.TILE_MOON, nc.SIGNS_UK[p.moon.sign]), (T.TILE_HOUSE, f"{data['house']}-й дім"),
             (T.TILE_PHASE, T.PHASE_NAME[phase_of(p)])]
    upcoming = [e for e in data["ingresses"] if e["when"] > data["now"]]
    if nxt and (not upcoming or nxt[0] < upcoming[0]["when"]):
        tiles.append((T.TILE_NEXT, T.NEXT_TILE.format(planet="Місяць", sign=nc.SIGNS_UK[nxt[2]], date=d(nxt[0]))))
    elif upcoming:
        e = upcoming[0]
        tiles.append((T.TILE_NEXT, T.NEXT_TILE.format(planet=nc.PLANET_UK[e["planet"]], sign=nc.SIGNS_UK[e["new"]],
                                                      date=d(e["when"]))))
    return tiles


def progression_wheel(subject, p, lang="UA", theme="site"):
    """Подвійне коло бібліотеки: карта народження всередині, прогресивна — зовні (лише коло). Кутів прогресивної
    карти (Асцендент, MC…) немає: її доми обертаються щороку, а дім Місяця рахуємо за картою народження."""
    with _quiet():
        data = ChartDataFactory.create_progression_chart_data(subject, p, active_points=WHEEL_POINTS)
        return chart_style.apply(ChartDrawer(chart_data=data, theme=chart_style.drawer_theme(theme),
                                             **chart_lang.drawer_options(lang)).generate_wheel_only_svg_string(), theme)


def days_word(n):
    return count_word(n, "день", "дні", "днів")


def notime_reading(subject, info, day):
    """Без часу народження (notime.py): лише знак прогресивного Місяця — у картах на початок і кінець можливого
    часу народження; без дат, дому, фази, змін знаків і кола. Різні знаки — обидва варіанти."""
    import texts_notime as TN
    now = moment_of(day)
    edges = [Progressed(s).at(now) for s in (info["subjects"][0], info["subjects"][-1])]
    signs = list(dict.fromkeys(p.moon.sign for p in edges))
    natal_same = subject.moon.sign == info["subjects"][-1].moon.sign == info["subjects"][0].moon.sign
    mem = Memory()
    paras, steps = [], []
    for sign in signs:
        body, step = T.MOON_SIGN[sign]
        text = body + (" " + moon_relation(subject, sign) if natal_same else "")
        if len(signs) > 1:
            text = TN.IF_SIGN.format(name="прогресивний Місяць", sign=it.SIGN_LOC[sign]) + " " + text
        paras.append(text)
        steps += mem.step(T.MOON_SIGN_STEP_LABEL_OPEN.format(loc=it.SIGN_LOC[sign]), step)
    title = (T.MOON_SIGN_TITLE.format(loc=it.SIGN_LOC[signs[0]]) if len(signs) == 1 else
             TN.TWO_TITLE.format(name="Прогресивний Місяць", sign1=it.SIGN_LOC[signs[0]],
                                 sign2=it.SIGN_LOC[signs[1]].removeprefix("у ").removeprefix("в ")))
    item = solar.make_item(title, paras, steps, sign=signs[0], key="prog-moon-sign")
    item["why"] = [T.WHY_MOON.format(pos=fmt_pos(p.moon)) + f" (якщо народилися о {lbl})"
                   for p, lbl in zip(edges, (f"{info['start']:%H:%M}", f"{info['end']:%H:%M}"))]
    item["why"].append(W.rule("без часу народження — лише те, що однакове для початку й кінця можливого часу"))
    reading = {"title": f"{T.TITLE} на {fmt_day(day)} року", "date_text": fmt_day(day), "intro": TN.PROGRESSIONS_MOON,
               "accuracy": T.ACCURACY, "data": None, "no_time": "",     # пояснення — у вступі, один раз
               "sections": [{"title": T.MOON_TAB, "intro": T.MOON_INTRO, "items": [item]}], "svg": None,
               "glance": [(T.TILE_MOON, " або ".join(nc.SIGNS_UK[s] for s in signs))]}
    return reading


def progressions_reading(subject, day=None, lang="UA", theme="site", with_wheel=True):
    day = day or date.today()
    import notime
    info = notime.of(subject)
    if info is not None:
        return notime_reading(info["subjects"][1], info, day)
    data = progression_data(subject, day)
    mem = Memory()
    eph = data["eph"]
    days = round((eph - data["birth"]).total_seconds() / 86400)
    intro = T.INTRO.format(day=fmt_day(day), eph=fmt_day(eph.date()),
                           days=T.DAYS_AFTER.format(days=days_word(days)) if days >= 1 else T.SAME_DAY)
    sections = [{"title": T.MOON_TAB, "intro": T.MOON_INTRO,
                 "items": [moon_sign_item(subject, data, mem), moon_house_item(subject, data, mem),
                           phase_item(subject, data, mem)]},
                {"title": T.INGRESS_TAB, "intro": T.INGRESS_INTRO, "items": ingress_items(subject, data, mem)}]
    reading = {"title": f"{T.TITLE} на {fmt_day(day)} року", "date_text": fmt_day(day), "intro": intro,
               "accuracy": T.ACCURACY, "data": data, "sections": sections,
               "svg": progression_wheel(subject, data["progressed"], lang, theme) if with_wheel else None}
    reading["glance"] = glance(reading)
    return reading
