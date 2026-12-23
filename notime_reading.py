"""Тлумачення карти «без часу народження» (09.12.2026, варіант А; зразок —
`Natal project\\Без_часу_народження_зразок_2026-12-09.md`).

Розділи складають ті самі функції, що й для звичайної карти, але з `notime.View` (точки без домів, без Асцендента
й MC) і лише з аспектами, що тримаються весь проміжок (`info["aspects"]`). «Основа карти» лишає висновки, однакові
для карт на початку, в середині й наприкінці проміжку (порівнюються назви без градусів). Планета, яка цього дня
змінила знак, — окремий пункт з обома описами. Готові авторські тексти не змінюються."""
import re

import chart_base
import interpret as it
import minor_reading
import notime
import texts_big3 as B3
import texts_core as TC
import texts_notime as TN
import why as W

DEGREES = re.compile(r"\d+(?:,\d+)?°")


def _norm(title):
    """Назва висновку без градусів: орби трохи змінюються протягом дня, а висновок той самий."""
    return DEGREES.sub("", title)


def _gender_text(attr):
    return {"sun": TN.TWO_TEXT_SUN, "venus": TN.TWO_TEXT_VENUS}.get(attr, TN.TWO_TEXT)


def two_signs(attr, change, variants, steps=(), key=None):
    """Пункт «Місяць у Близнюках або в Раку»: момент переходу й обидва описи (variants — тексти для знаків до й
    після)."""
    name = it._NAMES[attr]
    s1, s2 = change["before"], change["after"]
    lead = _gender_text(attr).format(name=name, gen1=chart_base.SIGN_GEN[s1], gen2=chart_base.SIGN_GEN[s2],
                                     time=change["time"].strftime("%H:%M"), sign1=it.SIGN_LOC[s1],
                                     sign2=it.SIGN_LOC[s2])
    paragraphs = [lead] + [TN.IF_SIGN.format(name=name, sign=it.SIGN_LOC[sign]) + " " + text
                           for sign, text in zip((s1, s2), variants)]
    paragraphs = [it.euphony(p) for p in paragraphs]
    title = it.euphony(TN.TWO_TITLE.format(name=name, sign1=it.SIGN_LOC[s1], sign2=it.SIGN_LOC[s2]))
    flat = " ".join(paragraphs) + ("" if not steps else " " + B3.STEPS_TITLE + " "
                                   + " ".join(f"{k}: {v}" for k, v in steps))
    return {"title": title, "text": flat, "paragraphs": paragraphs, "steps": list(steps),
            "why": [f"{name}: о {change['time'].strftime('%H:%M')} — межа знаків {chart_base.SIGN_GEN[s1]} і "
                    f"{chart_base.SIGN_GEN[s2]}",
                    W.rule("знак планети на початку й наприкінці дня різний; момент переходу — за положеннями "
                           "бібліотеки, з точністю до хвилини")],
            **({"key": key} if key else {})}


def asc_item():
    return {"title": TN.ASC_TITLE, "text": f"{TN.ASC_TEXT} {B3.STEPS_TITLE} {TN.ASC_STEP_LABEL}: {TN.ASC_STEP}",
            "paragraphs": [TN.ASC_TEXT], "steps": [(TN.ASC_STEP_LABEL, TN.ASC_STEP)],
            "why": [W.rule("Асцендент і доми рахуються від місцевого часу народження; без нього їх немає")]}


def houses_item():
    return {"title": TN.HOUSES_TITLE, "text": TN.HOUSES_TEXT, "paragraphs": [TN.HOUSES_TEXT],
            "why": [W.rule("відлік домів починається від Асцендента, а він залежить від часу народження")],
            "links": [{"text": "«Планети в знаках»", "step": TN.PLANETS_TITLE, "key": None},
                      {"text": "«Найточніші аспекти»", "step": "Найточніші аспекти", "key": None}]}


def _base(info, views, aspects):
    """«Основа карти» з висновками, однаковими на початку, в середині й наприкінці проміжку."""
    bases = [chart_base.build_base(v, a) for v, a in zip(views, aspects)]
    # висновок лишається, лише якщо за будь-якої години він той самий — і назва, і текст (без градусів):
    # напр., скупчення в одному знаку з Місяцем до його переходу в інший знак і без нього після — тож без вибору його немає
    edges = [{_norm(f["title"]): _norm(f["text"]) for f in b["findings"]} for b in (bases[0], bases[2])]
    kept = [f for f in bases[1]["findings"] if all(e.get(_norm(f["title"])) == _norm(f["text"]) for e in edges)]
    base = bases[1]
    words = chart_base.keywords(kept, views[1])
    supports = chart_base.pillars(kept)
    items = [{"title": f["title"], "text": f["text"], "image": f["image"], "paragraphs": f["paragraphs"],
              "steps": f["steps"], "why": f["why"], **({"links": f["links"]} if f.get("links") else {})}
             for f in kept]
    intro = base["intro"] + " " + TN.BASE_NOTE
    phase = notime.phase_change(info)
    if phase:
        intro += " " + TN.BASE_PHASE.format(time=phase["time"].strftime("%H:%M"),
                                            before=TN.PHASE_SHORT[phase["before"]],
                                            after=TN.PHASE_SHORT[phase["after"]])
    portrait = dict(base["portrait"], keywords=words, supports=supports,
                    pillars=[chart_base.pillar_line(p) for p in supports], hemispheres=None)
    changed = info["changes"]
    portrait["big_three"] = [(label, sign) for label, sign in portrait["big_three"]
                             if not (label == "Сонце" and "sun" in changed) and not (label == "Місяць" and "moon" in changed)]
    portrait["images"] = {k: v for k, v in portrait["images"].items() if k not in changed}
    if any(portrait["elements"] != b["portrait"]["elements"] for b in bases) or \
            any(portrait["modalities"] != b["portrait"]["modalities"] for b in bases):
        portrait["elements"], portrait["modalities"] = {}, {}
    return {"title": base["title"], "intro": intro, "items": items, "show_first": base["show_first"]}, \
        words, portrait


def _big_three(info, views, aspects):
    items = it.big_three(views[1], aspects[1])
    out = []
    for item in items:
        attr = item["key"].split("-", 1)[1]
        change = info["changes"].get(attr)
        if change:
            art = B3.SUN_ART if attr == "sun" else B3.MOON_ART
            sign_step = B3.SUN_SIGN_STEP if attr == "sun" else B3.MOON_SIGN_STEP
            name = it._NAMES[attr]
            steps = [(B3.STEP_IN_SIGN.format(name=name, loc=it.SIGN_LOC[sign]), sign_step[sign])
                     for sign in (change["before"], change["after"])]
            item = two_signs(attr, change, [art[change["before"]][0], art[change["after"]][0]], steps, item["key"])
        out.append(item)
    return out + [asc_item()]


def _no_house(text):
    return text.replace(it.euphony(TC.GENERATIONAL_NOTE), TN.GENERATIONAL_NOTE).replace(TC.GENERATIONAL_NOTE,
                                                                                        TN.GENERATIONAL_NOTE)


def _planet_items(view, aspects):
    return [dict(i, text=_no_house(i["text"])) for i in it.planets_reading(view, aspects)]


def _planets(info, views, aspects):
    items = _planet_items(views[1], aspects[1])
    edge = [{i.get("key"): i for i in _planet_items(views[k], aspects[k])} for k in (0, 2)]
    out = []
    for item in items:
        attr = (item.get("key") or "").split("-", 1)[-1]
        change = info["changes"].get(attr)
        if change:
            first, last = (edge[k].get(item["key"], {}).get("text", "") for k in (0, 1))
            item = two_signs(attr, change, [first, last], key=item["key"])
        out.append(item)
    return out


def _balance(views):
    sets = [it.balance_items(v) for v in views]
    bal, items = sets[1]
    if all(b == bal for b, _ in sets):
        return bal, items, ""
    titles = [{i["title"] for i in s[1]} for s in (sets[0], sets[2])]
    kept = [i for i in items if all(i["title"] in t for t in titles)]
    return None, kept, TN.BALANCE_NOTE


def _aspect_titles(info, items):
    by_key = {it.aspect_key(a.p1_name, a.aspect, a.p2_name): a for a in info["aspects"]}
    for item in items:
        a = by_key.get(item.get("key"))
        if a is not None:
            item["title"] = re.sub(r"орб \d+(?:,\d+)?°", "орб " + notime.orb_range(info, a), item["title"], count=1)
    return items


def build_reading(subject):
    info = notime.of(subject)
    views = [notime.View(s) for s in info["subjects"]]
    keys = {notime.key(a) for a in info["aspects"]}
    aspects = [[a for a in lst if notime.key(a) in keys] for lst in info["aspect_lists"]]
    # «Основа»: кожна карта проміжку — з усіма своїми аспектами (без кутів), а лишається спільне для всіх трьох.
    # Зі «стійкими» аспектами Місяць, чиї аспекти протягом дня з'являються й зникають, вийшов би неаспектованим.
    own = [[a for a in lst if not ({a.p1_name, a.p2_name} & notime.ANGLE_POINTS)] for lst in info["aspect_lists"]]
    base, words, portrait = _base(info, views, own)
    three = _big_three(info, views, aspects)
    bal, bal_items, bal_note = _balance(views)
    balance_section = {"title": "Баланс стихій", "intro": it.BALANCE_INTRO + (" " + bal_note if bal_note else ""),
                       "items": bal_items}
    if bal is not None:
        balance_section["balance"] = bal
    changed = [it._NAMES[a] for a in info["changes"]]
    if bal_note:
        balance_section["intro"] = it.BALANCE_INTRO + " " + TN.BALANCE_NOTE.format(name=", ".join(changed))
    return {
        "summary": ", ".join(i["title"] for i in three[:-1]),
        "keywords": words,
        "portrait": portrait,
        "disclaimer": it.DISCLAIMER,
        "no_time": notime.banner(info),
        "sections": [
            base,
            {"title": "Головне: Сонце, Місяць і асцендент", "intro": B3.INTRO, "items": three},
            balance_section,
            {"title": TN.PLANETS_TITLE, "intro": it.SECTION_INTRO["planets"] + " " + TN.PLANETS_NOTE, "items": _planets(info, views, aspects)},
            {"title": "Доми вашої карти", "intro": "", "items": [houses_item()]},
            {"title": "Найточніші аспекти", "intro": it.SECTION_INTRO["aspects"].format(n=it.MAX_ASPECTS),
             "items": _aspect_titles(info, it.aspects_reading(info["aspects"], subject=views[1])),
             "show_first": it.ASPECTS_SHOW_FIRST,
             "minor": minor_reading.section(views[1], info["aspects"], found=info["minor"])},
        ],
    }
