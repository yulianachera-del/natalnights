"""Ретроградні періоди з «тінню» — для «Календаря ретроградності» (бічна панель і окремий крок; 08.12.2026).

Усе астрономічне рахує бібліотека (Kerykeion): точні моменти розворотів — RetrogradeStationFactory, щоденні
положення планет на полудень UTC — EphemerisDataFactory. Тут лише прості порівняння готових довгот:
- тінь перед ретроградністю починається, коли планета, ще рухаючись прямо, доходить до градуса, де вона згодом
  розвернеться вперед (градус розвороту SD);
- тінь після закінчується, коли планета, знову рухаючись прямо, повертається до градуса, де розвернулася назад (SR).
Момент перетину оцінюється лінійно між двома сусідніми полуднями (точність — кілька годин; день — за часом
комп'ютера, як у transits._local_day).
"""
import datetime as dt
import logging
from functools import lru_cache

import chart_base
import natal_core as nc
import transits as tr

PLANETS = ["Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
PERSONAL = PLANETS[:5]                  # бічна панель — від Меркурія до Сатурна
SHADOW_SPAN = 200                       # днів: тінь перед і після найдовша в Плутона, Нептуна й Урана (≈ 110–120)
STATION_SPAN = 400                      # днів до діапазону: ретроградність + тінь після (Плутон ≈ 160 + 120)
STEP = 2                                # крок положень (дні); між ними — лінійно


def _quiet():
    return tr._quiet()


def _utc(iso):
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))


def signed(x):
    return (x + 180) % 360 - 180


@lru_cache(maxsize=4)
def _stations(first, last):
    """Розвороти бібліотеки між датами: [(момент UTC, планета, 'SR'|'SD', довгота)] за часом."""
    from kerykeion.retrograde_stations.factory import RetrogradeStationFactory
    with _quiet():
        found = RetrogradeStationFactory.from_iso_range(dt.datetime(first.year, first.month, first.day).isoformat(),
                                                        dt.datetime(last.year, last.month, last.day).isoformat()
                                                        ).stations
    return tuple(sorted((_utc(s.iso_utc), s.planet, s.station_type, s.ecliptic_longitude) for s in found
                        if s.planet in PLANETS))


@lru_cache(maxsize=4)
def _noons(first, last):
    """Положення планет на полудень UTC через STEP днів (бібліотека): {планета: [(момент, довгота)]}."""
    from kerykeion import EphemerisDataFactory
    start = dt.datetime(first.year, first.month, first.day, 12)
    end = dt.datetime(last.year, last.month, last.day, 12)
    with _quiet():
        skies = EphemerisDataFactory(start, end, step_type="days", step=STEP, lat=0.0, lng=0.0, tz_str="Etc/UTC",
                                     active_points=PLANETS, max_days=None,
                                     ).get_ephemeris_data_as_astrological_subjects()
    out = {p: [] for p in PLANETS}
    for i, s in enumerate(skies):
        moment = (start + dt.timedelta(days=i * STEP)).replace(tzinfo=dt.timezone.utc)
        for p in PLANETS:
            out[p].append((moment, getattr(s, p.lower()).abs_pos))
    return out


def _crossing(series, target, moment, backward):
    """Найближчий до moment (назад чи вперед) момент, коли довгота проходить target, рухаючись прямо."""
    pts = [x for x in series if (x[0] <= moment if backward else x[0] >= moment)]
    if backward:
        pts = pts[::-1]
    for (t1, l1), (t2, l2) in zip(pts, pts[1:]):
        if backward:
            (t1, l1), (t2, l2) = (t2, l2), (t1, l1)      # тепер t1 < t2
        a, b = signed(l1 - target), signed(l2 - target)
        if a < 0 <= b and signed(l2 - l1) > 0:          # перетнула target у прямому русі
            frac = -a / (b - a) if b != a else 0
            return t1 + (t2 - t1) * frac
    return None


def _event(moment, lon=None, natal=None):
    out = {"moment": moment, "day": tr._local_day(moment)}
    if lon is not None:
        out["lon"] = lon % 360
        out["sign"] = list(nc.SIGNS_UK)[int(out["lon"] // 30)]
        out["pos"] = out["lon"] % 30
        if natal is not None:
            out["house"] = chart_base.house_of_longitude(natal, out["lon"])
    return out


def cycles(start, end, natal=None):
    """Ретроградні цикли, що зачіпають [start, end) разом із тінню:
    [{"planet", "pre": початок тіні, "sr": розворот назад, "sd": розворот вперед, "post": кінець тіні,
      "houses": доми карти на ретроградній ділянці}]. Кожна подія — {"moment", "day"[, "lon", "sign", "pos",
    "house"]}. Цикл без SR або SD у межах пошуку (край) пропускається — краю розрахунку не показуємо."""
    stations = _stations(start - dt.timedelta(days=STATION_SPAN), end + dt.timedelta(days=SHADOW_SPAN))
    pairs = []
    for planet in PLANETS:
        own = [x for x in stations if x[1] == planet]
        for (t1, _, k1, lon1), (t2, _, k2, lon2) in zip(own, own[1:]):
            near = (tr._local_day(t2) + dt.timedelta(days=SHADOW_SPAN) >= start
                    and tr._local_day(t1) - dt.timedelta(days=SHADOW_SPAN) < end)
            if (k1, k2) == ("SR", "SD") and near:
                pairs.append((planet, t1, lon1, t2, lon2))
    if not pairs:
        return []
    noons = _noons(min(x[1] for x in pairs).date() - dt.timedelta(days=SHADOW_SPAN),
                   max(x[3] for x in pairs).date() + dt.timedelta(days=SHADOW_SPAN))
    out = []
    for planet, t1, lon1, t2, lon2 in pairs:
        pre = _crossing(noons[planet], lon2, t1, backward=True)
        post = _crossing(noons[planet], lon1, t2, backward=False)
        if pre is None or post is None:
            continue
        c = {"planet": planet, "pre": _event(pre, lon2), "sr": _event(t1, lon1, natal),
             "sd": _event(t2, lon2, natal), "post": _event(post, lon1)}
        if not (c["post"]["day"] >= start and c["pre"]["day"] < end):
            continue
        if natal is not None:
            c["houses"] = arc_houses(natal, lon2, lon1)
        out.append(c)
    out.sort(key=lambda c: (c["sr"]["moment"], PLANETS.index(c["planet"])))
    return out


def arc_houses(natal, low, high):
    """Доми карти, які зачіпає ретроградна ділянка від low до high (по ходу зодіаку)."""
    houses = [chart_base.house_of_longitude(natal, low)]
    if houses[0] is None:               # карта без часу народження (notime.py): домів немає
        return []
    cusps = [getattr(natal, f"{h}_house").abs_pos for h in nc.HOUSE_ATTRS]
    span = (high - low) % 360
    for i, c in sorted(enumerate(cusps), key=lambda x: (x[1] - low) % 360):
        if 0 < (c - low) % 360 <= span and i + 1 not in houses:
            houses.append(i + 1)
    return houses


def phase_on(c, day):
    """Стан циклу в день day: 'pre' (тінь перед), 'retro', 'post' (тінь після) або None. Розворот у сам день
    уже враховано (день SR — 'retro', день SD — 'post')."""
    if c["pre"]["day"] <= day < c["sr"]["day"]:
        return "pre"
    if c["sr"]["day"] <= day < c["sd"]["day"]:
        return "retro"
    if c["sd"]["day"] <= day <= c["post"]["day"]:
        return "post"
    return None


# --- показ: бічна панель і окремий крок -------------------------------------------------------------------------

def _T(en=False):
    """Тексти кроку: українські (texts_retro), англійські (texts_retro_en, 22.12.2026) або іспанські
    (en="es" — texts_retro_es, 28.12.2026) чи французькі (en="fr" — texts_retro_fr, 02.01.2027) — ті самі імена."""
    if en == "fr":
        import texts_retro_fr as T
        return T
    if en == "es":
        import texts_retro_es as T
    elif en:
        import texts_retro_en as T
    else:
        import texts_retro as T
    return T


STATION_SOON = 3               # розворот за стільки днів або ближче — окремий рядок
HORIZON = 365


def fmt_day(d, base=None, en=False):
    """«11 грудня» — рік лише тоді, коли він інший, ніж у base. Англійською — «December 11», «December 11, 2027»;
    іспанською (en="es") — «11 de diciembre», «11 de diciembre de 2027»; французькою (en="fr") — «11 décembre 2027»."""
    if en == "fr":
        import texts_seo_fr
        return texts_seo_fr.day_text(d, base.year if base is not None else None)
    if en == "es":
        import texts_seo_es
        return texts_seo_es.day_text(d, base.year if base is not None else None)
    if en:
        import texts_seo_en
        return texts_seo_en.day_text(d, base.year if base is not None else None)
    from texts_transits import MONTHS_GEN
    text = f"{d.day} {MONTHS_GEN[d.month - 1]}"
    return text if base is not None and d.year == base.year else f"{text} {d.year}"


def local_time(moment):
    try:
        return moment.astimezone().strftime("%H:%M")
    except (OSError, OverflowError, ValueError):
        return (moment + dt.datetime.now().astimezone().utcoffset()).strftime("%H:%M")


def duration(c, en=False):
    """Тривалість ретроградності з дат бібліотеки: «3 тижні», «2,5 місяця», «5 місяців» (англійською — «3 weeks»,
    «2.5 months»)."""
    days = (c["sd"]["day"] - c["sr"]["day"]).days
    if en == "fr":                         # «3 semaines», «2,5 mois»
        import texts_seo_fr
        return texts_seo_fr.duration(days)
    if en == "es":                         # «3 semanas», «2,5 meses» — як на іспанському сайті
        import texts_seo_es
        return texts_seo_es.duration(days)
    if en:
        if days < 45:
            n = max(1, round(days / 7))
            return f"{n} week" + ("" if n == 1 else "s")
        half = round(days / 30.44 * 2) / 2
        return f"{half:g} month" + ("" if half == 1 else "s")
    if days < 45:
        n = max(1, round(days / 7))
        return f"{n} " + ("тиждень" if n == 1 else "тижні" if n < 5 else "тижнів")
    half = round(days / 30.44 * 2) / 2
    if half != int(half):
        return f"{str(half).replace('.', ',')} місяця"
    n = int(half)
    return f"{n} " + ("місяць" if n == 1 else "місяці" if n < 5 else "місяців")


def house_line(natal, c, en=False):
    TR = _T(en)
    if en == "es":
        from texts_base_es import HOUSE_TOPIC
        nth = str
    elif en == "fr":
        from texts_base_fr import HOUSE_TOPIC
        nth = str
    elif en:
        from texts_base_en import HOUSE_TOPIC
        from en_reading import nth
    else:
        from texts_figures import HOUSE_TOPIC
    houses = [h for h in c.get("houses") or [] if h]
    if natal is None or not houses:
        return ""
    if len(houses) == 1:
        return TR.HOUSE_ONE.format(h=nth(houses[0]) if en else houses[0], topic=HOUSE_TOPIC[houses[0]])
    if en in ("es", "fr"):
        names = ", ".join(str(h) for h in houses[:-1]) + f" {'y' if en == 'es' else 'et'} {houses[-1]}"
    elif en:
        names = ", ".join(nth(h) for h in houses[:-1]) + f" and {nth(houses[-1])}"
    else:
        names = ", ".join(f"{h}-й" for h in houses[:-1]) + f" і {houses[-1]}-й"
    return TR.HOUSE_MANY.format(houses=names, topics=("\u00a0; " if en == "fr" else "; ").join(HOUSE_TOPIC[h] for h in houses))


def station_line(c, day, en=False):
    """Рядок про розворот, якщо він сьогодні або за STATION_SOON днів."""
    TR = _T(en)
    p = c["planet"]
    kw = {"pronoun": TR.PRONOUN.get(p, "він"), "themes": TR.THEMES[p], "name": TR.NAME[p]}
    for key, today, soon in (("sr", TR.SR_TODAY, TR.SR_SOON), ("sd", TR.SD_TODAY, TR.SD_SOON)):
        gap = (c[key]["day"] - day).days
        if gap == 0:
            return today.format(**kw)
        if 0 < gap <= STATION_SOON:
            return soon.format(date=fmt_day(c[key]["day"], day, en), **kw)
    return ""


def advice(c, en=False):
    TR = _T(en)
    p = c["planet"]
    return [f"**{TR.GOOD_LABEL}** {TR.GOOD[p]}", f"**{TR.CAREFUL_LABEL}** {TR.CAREFUL[p]}"]


def sidebar(day=None, natal=None, en=False):
    """Картка бічної панелі (markdown для sky_today.md_html): лише планети, ретроградні на цей день, з ритмом,
    розворотом, домом і порадами. Тінь, найближчі ретроградності й планети з прямим рухом — на кроці «Календар
    ретроградності» (рішення користувачки 09.12.2026; посилання додає app.py)."""
    TR = _T(en)
    day = day or dt.date.today()
    cs = [c for c in cycles(day, day + dt.timedelta(days=1), natal) if c["planet"] in PERSONAL]
    now = sorted((c for c in cs if c["sr"]["day"] <= day < c["sd"]["day"]), key=lambda c: c["sd"]["day"])
    out = [f"**{TR.NOW_HEAD}**"]
    if not now:
        out.append(TR.NONE_NOW)
    for c in now:
        p = c["planet"]
        lines = [f"℞ **" + TR.UNTIL.format(name=TR.NAME[p], date=fmt_day(c['sd']['day'], day, en)) + "**",
                 TR.FREQ[p].format(dur=duration(c, en))]
        lines += [x for x in (station_line(c, day, en), house_line(natal, c, en)) if x]
        out.append("\n".join(lines))         # рядки одного абзацу; md_html розділяє абзаци лише порожнім рядком
        out.extend(advice(c, en))
    return "\n\n".join(out)


def state_on(c, day, en=False):
    """«ретроградний (до 1 квітня)» тощо на день day, або ''."""
    TR = _T(en)
    phase = phase_on(c, day)
    if phase is None:
        return ""
    until = {"pre": c["sr"]["day"], "retro": c["sd"]["day"], "post": c["post"]["day"]}[phase]
    template = (TR.STATE_FEM if c["planet"] == "Venus" else {}).get(phase, TR.STATE[phase])
    return template.format(date=fmt_day(until, day, en))


def card_key(c):
    """data-nc-key картки циклу: на нього ведуть посилання зі списку «На обрану дату» й зі смуги (15.12.2026)."""
    return f"retro-{c['planet']}-{c['sr']['day'].isoformat()}"


def _go(key, inner, cls="", title="", en=False):
    """Посилання на картку циклу на тій самій сторінці (cards.LINK_SCRIPT гортає й підсвічує, 15.12.2026)."""
    import html as H
    TR = _T(en)
    tip = f' title="{H.escape(title)}"' if title else ""
    return (f'<a class="nc-link nc-rt-go{cls}" href="#" data-nc-step="{H.escape(TR.TITLE)}" '
            f'data-nc-to="{H.escape(key)}"{tip}>{inner}</a>')


def page(day, natal=None, en=False):
    """Дані кроку «Календар ретроградності»: {"start", "end", "cycles", "now": [(планета, стан)], "items", "en"}.
    en=True — тексти англійською (texts_retro_en), en="es" — іспанською (texts_retro_es), en="fr" — французькою; розрахунок той самий."""
    TR = _T(en)
    end = day + dt.timedelta(days=HORIZON)
    cs = cycles(day, end, natal)
    now = [(c["planet"], state_on(c, day, en)) for c in sorted(cs, key=lambda c: PLANETS.index(c["planet"]))
           if state_on(c, day, en)]
    now_keys = {c["planet"]: card_key(c) for c in cs if state_on(c, day, en)}     # «На обрану дату» → картка циклу
    items, first, last = [], {}, {}     # перший цикл планети на сторінці: ритм і поради — лише там, далі — посилання
    for c in sorted(cs, key=lambda c: (c["pre"]["moment"], PLANETS.index(c["planet"]))):
        p, name = c["planet"], TR.NAME[c["planet"]]
        earlier = first.setdefault(p, c)
        prev = last.get(p, c)          # посилання — на попередній цикл цієї планети, тож речення не повторюються
        last[p] = c
        rows = [TR.ROW_PRE.format(date=fmt_day(c["pre"]["day"], en=en), name=name,
                                  pos=_pos(en, c["sd"]["sign"], c["sd"]["pos"])),
                TR.ROW_SR.format(date=fmt_day(c["sr"]["day"], en=en), time=local_time(c["sr"]["moment"]),
                                 pos=_pos(en, c["sr"]["sign"], c["sr"]["pos"])),
                TR.ROW_SD.format(date=fmt_day(c["sd"]["day"], en=en), time=local_time(c["sd"]["moment"]),
                                 pos=_pos(en, c["sd"]["sign"], c["sd"]["pos"])),
                TR.ROW_POST.format(date=fmt_day(c["post"]["day"], en=en), name=name,
                                   pos=_pos(en, c["sr"]["sign"], c["sr"]["pos"]))]
        text = [TR.FREQ[p].format(dur=duration(c, en))] if earlier is c else []
        text += [x for x in (station_line(c, day, en), house_line(natal, c, en)) if x]
        tips = advice(c, en) if earlier is c else [TR.SAME_ADVICE.format(date=fmt_day(prev["sr"]["day"], en=en))]
        items.append({"planet": p, "cycle": c, "title": TR.CYCLE_TITLE.format(name=name, sr=fmt_day(c["sr"]["day"], en=en),
                                                                              sd=fmt_day(c["sd"]["day"], en=en)),
                      "state": state_on(c, day, en), "past": c["post"]["day"] < day, "rows": rows, "text": text,
                      "advice": tips})
    return {"start": day, "end": end, "cycles": cs, "now": now, "now_keys": now_keys, "items": items, "en": en}


def _pos(en, sign, pos):
    """«18°29′ Водолій» / «18°29′ Aquarius»."""
    if not en:
        return nc.fmt_pos(sign, pos)
    if en == "es":
        import texts_library_es as L
    elif en == "fr":
        import texts_library_fr as L
    else:
        import texts_library_en as L
    return nc.fmt_pos(sign, pos).rsplit(" ", 1)[0] + " " + L.SIGN_NAME[sign]


def search_section(data):
    """Картки циклів як розділ для пошуку й «Обраного» (10.12.2026, прохання користувачки): назва — та сама, що на
    картці, тексти — ритм, розворот, дім і поради (у минулих циклах порад на сторінці немає — і тут немає)."""
    TR = _T(data.get("en"))
    items = [{"title": it["title"], "paragraphs": list(it["text"]) + ([] if it["past"] else list(it["advice"]))}
             for it in data["items"]]
    return {"title": TR.CYCLES_TITLE, "items": items}


def page_html(data, today=None, stars=None):
    """Смуга на 12 місяців (рядок — планета; тінь світліша, ретроградність темніша, ℞ і D — розвороти) і картки
    циклів. Без SVG і скриптів (st.html вирізає SVG). Кожна картка має data-nc-id (пошук і «Обране» знаходять її);
    stars — ідентифікатори обраних карток: тоді на кожній зірочка, як у тлумаченні (None — без зірочок)."""
    import html as H
    import favorites
    import cards
    en = data.get("en", False)
    TR = _T(en)
    if en == "es":
        from texts_seo_es import MONTHS_NOM as MONTHS
    elif en == "fr":
        from texts_seo_fr import MONTHS_NOM as MONTHS
    elif en:
        from texts_seo_en import MONTHS_NOM as MONTHS
    else:
        from texts_year import MONTHS
    section = search_section(data)
    uids = favorites.section_uids(section["title"], section["items"])
    start, end = data["start"], data["end"]
    total = (end - start).days

    def x(d):
        return max(0.0, min(100.0, (d - start).days / total * 100))

    def bold(t):
        import re
        return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", H.escape(t))

    colon = "\u00a0:" if en == "fr" else ":"      # французькою перед двокрапкою — нерозривний пробіл
    short = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."] if en == "fr" \
        else [m[:3] for m in MONTHS]          # «Jui» — і червень, і липень
    out = [f'<div class="nc-rt">']
    # що зараз
    out.append(f'<h3 class="nc-rt-h">{H.escape(TR.NOW_TITLE)}{colon} {H.escape(fmt_day(start, en=en))}</h3>')
    if data["now"]:
        keys = data.get("now_keys", {})
        out.append('<ul class="nc-rt-now">' + "".join(
            "<li>" + (_go(keys[p], f"<b>{H.escape(TR.NAME[p])}</b> — {H.escape(s)}", title=TR.GO_HINT, en=en)
                      if p in keys else f"<b>{H.escape(TR.NAME[p])}</b> — {H.escape(s)}") + "</li>"
            for p, s in data["now"]) + "</ul>")
    else:
        out.append(f"<p>{H.escape(TR.NOW_NONE)}</p>")
    # смуга
    out.append(f'<h3 class="nc-rt-h">{H.escape(TR.TIMELINE_TITLE)}</h3>')
    out.append('<div class="nc-rt-legend">' + "".join(f'<span><i class="nc-rt-{k}"></i>{H.escape(t)}</span>'
                                                       for k, t in TR.LEGEND) + f"<span><b>℞</b> / <b>D</b> — {H.escape(TR.STATIONS)}</span></div>")
    ticks, m = [], dt.date(start.year, start.month, 1)
    while m <= end:
        if m >= start and x(m) < 95:            # остання мітка біля краю не влазить
            label = str(m.year) if m.month == 1 else short[m.month - 1]      # січень — роком, щоб не тісно
            extra = " nc-rt-year" if m.month == 1 else " nc-rt-odd" if len(ticks) % 2 else ""     # на телефоні — через місяць
            ticks.append(f'<span class="nc-rt-tick{extra}" style="left:{x(m):.2f}%">'
                         f'{H.escape(label)}</span>')
        m = dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
    out.append('<div class="nc-rt-chart"><div class="nc-rt-row nc-rt-axis"><span class="nc-rt-name"></span>'
               f'<div class="nc-rt-track">{"".join(ticks)}</div></div>')
    for p in PLANETS:
        segs = []
        for c in (c for c in data["cycles"] if c["planet"] == p):
            for kind, a, b in (("pre", c["pre"]["day"], c["sr"]["day"]), ("retro", c["sr"]["day"], c["sd"]["day"]),
                               ("post", c["sd"]["day"], c["post"]["day"])):
                if b < start or a > end:
                    continue
                left, right = x(a), x(b)
                tip = f"{TR.NAME[p]}{colon} {dict(TR.LEGEND)[kind]}, {fmt_day(a, en=en)} — {fmt_day(b, en=en)}"
                segs.append(_go(card_key(c), "", f" nc-rt-seg nc-rt-{kind}", tip + ". " + TR.GO_HINT, en=en)
                            .replace(">", f' style="left:{left:.2f}%;width:{max(right - left, .4):.2f}%" '
                                          f'aria-label="{H.escape(tip)}">', 1))
            for key, mark in (("sr", "℞"), ("sd", "D")):
                d = c[key]["day"]
                if start <= d <= end:
                    segs.append(_go(card_key(c), mark, " nc-rt-st", fmt_day(d, en=en) + ". " + TR.GO_HINT, en=en)
                                .replace(">", f' style="left:{x(d):.2f}%">', 1))
        if today is not None and start <= today <= end:
            segs.append(f'<i class="nc-rt-today" style="left:{x(today):.2f}%"></i>')
        out.append(f'<div class="nc-rt-row"><span class="nc-rt-name">{H.escape(TR.NAME[p])}</span>'
                   f'<div class="nc-rt-track">{"".join(segs)}</div></div>')
    out.append("</div>")
    out.append(f'<p class="nc-rt-about">{bold(TR.SHADOW_ABOUT)}</p>')
    # картки
    out.append(f'<h3 class="nc-rt-h">{H.escape(TR.CYCLES_TITLE)}</h3>')
    for it, uid in zip(data["items"], uids):
        badge = (f'<span class="nc-rt-badge">{H.escape(it["state"])}</span>' if it["state"]
                 else f'<span class="nc-rt-badge nc-rt-past">{H.escape(TR.PAST)}</span>' if it["past"] else "")
        rows = "".join(f'<li class="nc-rt-r{i}">{H.escape(r)}</li>' for i, r in enumerate(it["rows"]))
        text = "".join(f"<p>{bold(t)}</p>" for t in it["text"])
        adv = "" if it["past"] else "".join(f'<p class="nc-rt-adv">{bold(a)}</p>' for a in it["advice"])
        card = (f'<div class="nc-rt-card{" nc-rt-dim" if it["past"] else ""}" data-nc-key="{card_key(it["cycle"])}"><h4>℞ {H.escape(it["title"])} {badge}</h4>'
                f'<ul class="nc-rt-rows">{rows}</ul>{text}{adv}</div>')
        if stars is None:
            card = card.replace(">", f' data-nc-id="{uid}">', 1)
        else:
            card = cards.star_html(card, uid, uid in stars)
        out.append(card)
    out.append(f'<p class="nc-rt-note">{H.escape(TR.PAGE_NOTE)}</p></div>')
    return "".join(out)


def _css():
    from site_theme import var
    accent, ink, text, muted, line, card, soft, soft2 = (var(n) for n in ("accent", "ink", "text", "muted", "line",
                                                                         "card", "soft", "soft2"))
    return f"""<style>
.nc-rt {{ color: {text}; }}
.nc-rt-h {{ font-size: 1.1rem; margin: 1.1rem 0 .45rem; color: {ink}; }}
.nc-rt-now {{ margin: 0 0 .3rem 1.1rem; }}
.nc-rt-legend {{ display: flex; flex-wrap: wrap; gap: .3rem 1rem; font-size: .82rem; color: {muted}; margin-bottom: .5rem; }}
.nc-rt-legend span {{ display: inline-flex; align-items: center; gap: .3rem; }}
.nc-rt-legend i {{ display: inline-block; width: 1.1rem; height: .6rem; border-radius: 3px; }}
.nc-rt-chart {{ border: 1px solid {line}; border-radius: 12px; background: {card}; padding: .5rem .6rem .6rem; }}
.nc-rt-row {{ display: grid; grid-template-columns: 5.2rem 1fr; align-items: center; min-height: 1.55rem; }}
.nc-rt-name {{ font-size: .85rem; color: {ink}; }}
.nc-rt-track {{ position: relative; height: 1.05rem; border-bottom: 1px dashed {line}; }}
.nc-rt-axis .nc-rt-track {{ border-bottom: 0; height: 1.1rem; }}
.nc-rt-tick {{ position: absolute; top: 0; font-size: .7rem; color: {muted}; white-space: nowrap;
  border-left: 1px solid {line}; padding-left: 2px; }}
.nc-rt-seg {{ position: absolute; top: .2rem; height: .65rem; border-radius: 3px; }}
.nc-rt-pre, .nc-rt-post {{ background: color-mix(in srgb, {accent} 30%, {card}); }}   /* непрозоро: тіні сусідніх циклів не темнішають */
.nc-rt-year {{ font-weight: 600; color: {ink}; }}
.nc-rt-retro {{ background: {accent}; }}
.nc-rt-st {{ position: absolute; top: -.15rem; transform: translateX(-50%); font-size: .72rem; color: {ink};
  background: {card}; border: 1px solid {accent}; border-radius: 50%; width: 1.05rem; height: 1.05rem;
  line-height: 1rem; text-align: center; font-weight: 600; }}
.nc-rt-today {{ position: absolute; top: -.2rem; bottom: -.2rem; width: 2px; background: {ink}; opacity: .55; }}
.nc-rt-about {{ font-size: .9rem; color: {muted}; margin: .5rem 0 0; }}
.nc-rt-card {{ border: 1px solid {line}; border-radius: 12px; background: {card}; padding: .7rem .9rem; margin: 0 0 .7rem; }}
.nc-rt-card h4 {{ margin: 0 0 .35rem; font-size: 1rem; color: {ink}; }}
.nc-rt-card p {{ margin: .25rem 0; }}
.nc-rt-badge {{ font-size: .75rem; font-weight: 500; color: {accent}; border: 1px solid {accent}; border-radius: 999px;
  padding: 0 .45rem; margin-left: .35rem; white-space: nowrap; }}
.nc-rt-past {{ color: {muted}; border-color: {line}; }}
.nc-rt-dim {{ opacity: .75; }}
.nc-rt-rows {{ list-style: none; margin: 0 0 .4rem; padding: .35rem .6rem; background: {soft2}; border-radius: 8px;
  font-size: .88rem; }}
.nc-rt-rows li {{ margin: .1rem 0; }}
.nc-rt-r1, .nc-rt-r2 {{ font-weight: 600; color: {ink}; }}
.nc-rt-adv {{ padding-left: .1rem; }}
.nc-rt a.nc-rt-go, .nc-rt a.nc-rt-go:visited {{ color: inherit; text-decoration: none; }}
.nc-rt .nc-rt-now a.nc-rt-go {{ text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px;
  text-decoration-color: {accent}; }}
.nc-rt .nc-rt-now a.nc-rt-go:hover {{ text-decoration-thickness: 2px; }}
a.nc-rt-seg, a.nc-rt-st {{ cursor: pointer; }}
a.nc-rt-seg:hover, a.nc-rt-seg:focus-visible {{ outline: 2px solid {ink}; outline-offset: 1px; }}
.nc-rt a.nc-rt-st, .nc-rt a.nc-rt-st:visited {{ color: {ink}; }}
.nc-rt-note {{ font-size: .82rem; color: {muted}; margin-top: .6rem; }}
@media (max-width: 640px) {{
  .nc-rt-row {{ grid-template-columns: 3.6rem 1fr; }}
  .nc-rt-name {{ font-size: .75rem; }}
  .nc-rt-tick {{ font-size: .6rem; }}
  .nc-rt-odd {{ display: none; }}
}}
.nc-tight .nc-rt-row {{ grid-template-columns: 3.6rem 1fr; }}
.nc-tight .nc-rt-odd {{ display: none; }}
</style>"""


RETRO_CSS = _css()
