"""Карта без часу народження іспанською (етап 4 іспанської версії, частина 10, 27.12.2026): дзеркало en_notime
(а той — notime_reading).

Що лишається, а що ні, вирішує український код: які висновки «Основи» й які пункти балансу тримаються весь день,
бере notime_reading, а іспанські пункти беруться на тих самих місцях. Тож мови не можуть показати різного; іспанські
лише слова (texts_notime_es).
"""
import re

import chart_base as cb
import es_aspects
import es_balance
import es_base as EB
import es_big3
import es_planets
import es_portrait
import interpret as it
import notime
import notime_reading as UK
import texts_balance_es as TBE
import texts_houses_es as HT
import texts_big3_es as E
import texts_library_es as L
import texts_notime_es as T
import texts_portrait_es as TP
import why as W

ORB = re.compile(r"orbe \d+(?:,\d+)?°")


def date_text(day):
    return f"{day.day} de {T.MONTHS[day.month - 1]} de {day.year}"


def mid_text(info):
    text = notime.mid_text(info)
    return T.MID_NOON if info["mid"].strftime("%H:%M") == "12:00" else T.MID_AT.format(time=text)


def banner(info):
    date = date_text(info["date"])
    if info.get("span"):
        span = T.SPAN_RANGE.format(date=date, start=info["start"].strftime("%H:%M"), end=info["end"].strftime("%H:%M"))
    elif info["half"] == "before":
        span = T.SPAN_BEFORE.format(date=date, time=info["at"].strftime("%H:%M"))
    elif info["half"] == "after":
        span = T.SPAN_AFTER.format(date=date, time=info["at"].strftime("%H:%M"))
    else:
        span = T.SPAN_DAY.format(date=date)
    return EB.de(T.BANNER.format(span=span, mid=mid_text(info)))      # «a el mediodía» → «al mediodía»


def two_signs(attr, change, variants, steps=(), key=None):
    """«Moon in Gemini or Cancer»: the moment of the change and both descriptions."""
    name, time = EB.short(attr.capitalize()), change["time"].strftime("%H:%M")
    s1, s2 = change["before"], change["after"]
    lead = T.TWO_TEXT.format(the_name=EB.nm(attr), name=name, from_sign=L.SIGN_NAME[s1], to_sign=L.SIGN_NAME[s2],
                             time=time, sign1=L.SIGN_LOC[s1], sign2=L.SIGN_LOC[s2])
    paragraphs = [lead] + [T.IF_SIGN.format(name=name, sign=L.SIGN_LOC[sign]) + " " + text
                           for sign, text in zip((s1, s2), variants)]
    flat = " ".join(paragraphs) + ("" if not steps else " " + E.STEPS_TITLE + " "
                                   + " ".join(f"{k}: {v}" for k, v in steps))
    return {"title": T.TWO_TITLE.format(name=name, sign1=L.SIGN_LOC[s1], sign2=L.SIGN_LOC[s2]), "text": flat,
            "paragraphs": paragraphs, "steps": list(steps),
            "why": [T.WHY_TWO.format(name=name, from_sign=L.SIGN_NAME[s1], to_sign=L.SIGN_NAME[s2], time=time),
                    W.RULE + T.RULE_TWO],
            **({"key": key} if key else {})}


def asc_item():
    return {"title": T.ASC_TITLE, "text": f"{T.ASC_TEXT} {E.STEPS_TITLE} {T.ASC_STEP_LABEL}: {T.ASC_STEP}",
            "paragraphs": [T.ASC_TEXT], "steps": [(T.ASC_STEP_LABEL, T.ASC_STEP)], "why": [W.RULE + T.RULE_ASC]}


def houses_item():
    return {"title": T.HOUSES_TITLE, "text": T.HOUSES_TEXT, "paragraphs": [T.HOUSES_TEXT],
            "why": [W.RULE + T.RULE_HOUSES],
            "links": [{"text": T.PLANETS_QUOTED, "step": T.PLANETS_TITLE, "key": None},
                      {"text": T.ASPECTS_QUOTED, "step": es_aspects.T.TITLE, "key": None}]}


def _base(info, views, own):
    """(section, the Ukrainian portrait, the Ukrainian findings that hold all day)."""
    uk_section, _words, portrait = UK._base(info, views, own)
    kept = {(i["title"], i["text"]) for i in uk_section["items"]}
    found = cb.build_base(views[1], own[1])["findings"]
    places = [n for n, f in enumerate(found) if (f["title"], f["text"]) in kept]
    section = EB.section(views[1], own[1])
    if len(section["items"]) != len(found):
        raise ValueError("Spanish and Ukrainian findings differ in number")
    intro = section["intro"] + " " + T.BASE_NOTE
    phase = notime.phase_change(info)
    if phase:
        intro += " " + T.BASE_PHASE.format(time=phase["time"].strftime("%H:%M"), before=T.PHASE_SHORT[phase["before"]],
                                           after=T.PHASE_SHORT[phase["after"]])
    section = dict(section, intro=intro, items=[section["items"][n] for n in places])
    return section, portrait, [found[n] for n in places]


def _big_three(info, views, aspects):
    out = []
    for item in es_big3.big_three(views[1], aspects[1]):
        attr = item["key"].split("-", 1)[1]
        change = info["changes"].get(attr)
        if change:
            art = E.SUN_ART if attr == "sun" else E.MOON_ART
            sign_step = E.SUN_SIGN_STEP if attr == "sun" else E.MOON_SIGN_STEP
            name = E.SELF_FORMS[attr]["name"]
            steps = [(E.STEP_IN_SIGN.format(name=name, loc=L.SIGN_LOC[sign]), sign_step[sign])
                     for sign in (change["before"], change["after"])]
            item = two_signs(attr, change, [art[change["before"]][0], art[change["after"]][0]], steps, item["key"])
        out.append(item)
    return out + [asc_item()]


def _planet_items(view, aspects):
    return [dict(i, text=i["text"].replace(es_planets.T.GENERATIONAL_NOTE, T.GENERATIONAL_NOTE))
            for i in es_planets.items(view, aspects)]


def _planets(info, views, aspects):
    edge = [{i["key"]: i for i in _planet_items(views[k], aspects[k])} for k in (0, 2)]
    out = []
    for item in _planet_items(views[1], aspects[1]):
        attr = item["key"].split("-", 1)[-1]
        change = info["changes"].get(attr)
        if change:
            item = two_signs(attr, change, [edge[k].get(item["key"], {}).get("text", "") for k in (0, 1)],
                             key=item["key"])
        out.append(item)
    return out


def _balance(info, views):
    bal, uk_items, note = UK._balance(views)
    section = es_balance.section(views[1])
    kept = {i["title"] for i in uk_items}
    places = [n for n, i in enumerate(it.balance_items(views[1])[1]) if i["title"] in kept]
    section["items"] = [section["items"][n] for n in places]
    if bal is None:
        section.pop("balance", None)
    if note:
        names = EB.and_list(EB.nm(a) for a in info["changes"])
        section["intro"] = TBE.INTRO + " " + T.BALANCE_NOTE.format(name=names)
    return section


def _aspects(info, views):
    section = es_aspects.section(views[1], info["aspects"], found=info["minor"])
    by_key = {it.aspect_key(a.p1_name, a.aspect, a.p2_name): a for a in info["aspects"]}
    for item in section["items"]:
        a = by_key.get(item.get("key"))
        if a is not None:
            item["title"] = ORB.sub("orbe " + notime.orb_range(info, a), item["title"], count=1)
    return section


def _portrait(info, portrait, kept):
    """The data of «Retrato de la carta»: what the Ukrainian portrait keeps, in Spanish."""
    changed = info["changes"]
    images = {}
    for key, art in (("sun", E.SUN_ART), ("moon", E.MOON_ART)):
        if key in portrait["images"]:
            sign = getattr(info["subjects"][1], key).sign
            images[key] = (art[sign][1], portrait["images"][key])
    assert not set(images) & set(changed)
    return {"keywords": [TP.KEYWORD[w] for w in portrait["keywords"]], "supports": es_portrait.pillars(kept),
            "big_three": portrait["big_three"], "images": images, "elements": portrait["elements"],
            "modalities": portrait["modalities"], "hemispheres": None}


def build(subject):
    """(sections, portrait) for a chart without a birth time, in the order of notime_reading.build_reading."""
    info = notime.of(subject)
    views = [notime.View(s) for s in info["subjects"]]
    keys = {notime.key(a) for a in info["aspects"]}
    aspects = [[a for a in lst if notime.key(a) in keys] for lst in info["aspect_lists"]]
    own = [[a for a in lst if not ({a.p1_name, a.p2_name} & notime.ANGLE_POINTS)] for lst in info["aspect_lists"]]
    base, portrait, kept = _base(info, views, own)
    sections = [
        base,
        {"title": E.TITLE, "intro": E.INTRO, "items": _big_three(info, views, aspects)},
        _balance(info, views),
        {"title": T.PLANETS_TITLE, "intro": es_planets.T.INTRO + " " + T.PLANETS_NOTE,
         "items": _planets(info, views, aspects)},
        {"title": HT.TITLE, "intro": "", "items": [houses_item()]},
        _aspects(info, views),
    ]
    return sections, _portrait(info, portrait, kept)


