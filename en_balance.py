"""«Balance of elements» in English (stage 4, part 3, 21.12.2026): mirrors interpret.balance_items.

The counts come from interpret.balance — the same function the Ukrainian section uses — so both languages
describe the same chart in the same way: a strong element from 4 planets, a weak one at 1 or none, a moderate one
in between; the modalities lead at 5, «almost evenly» when the spread is at most one planet. Texts are in
texts_balance_en; the cards above the text get English labels through bal["labels"].
"""
import en_base as EB
import interpret as it
import texts_balance_en as T

TEN = it.TEN


def element_item(s, b, element):
    n = b["elements"][element]
    attrs = b["planets"][element]
    if attrs:
        planets = EB.by_sign(s, attrs)
        parts = [T.ELEMENT_ROLE[element], (T.PLANETS_MANY if len(attrs) > 1 else T.PLANETS_ONE).format(planets=planets)]
    else:
        parts = [T.ELEMENT_ROLE[element], T.NO_PLANETS]
    if n >= 4:
        parts += [T.ELEMENT_STRONG[element], T.STRONG_STEP[element]]
    elif n <= 1:
        parts += [T.ELEMENT_WEAK[element], T.FEED_LINE.format(feed=T.ELEMENT_FEED[element])]
    else:
        parts.append(T.ELEMENT_MID[element])
    return {"title": T.ITEM_TITLE.format(E=T.ELEMENT_NAME[element], n=n), "text": " ".join(parts),
            "element": element, "count": n,
            "why": [EB.count_line(T.ELEMENT_NAME[element], attrs, s), EB.rule(T.RULE_ELEMENTS)]}


def polarity_item(s, b):
    active = b["elements"]["вогонь"] + b["elements"]["повітря"]
    receptive = 10 - active
    key = "active" if active > receptive else "receptive" if receptive > active else "equal"
    return {"title": T.POLARITY_TITLE, "polarity": key,
            "text": f"{T.POLARITY_LINE.format(active=active, receptive=receptive)} {T.POLARITY_TEXT[key]}",
            "why": [EB.count_line(T.WHY_ACTIVE, b["planets"]["вогонь"] + b["planets"]["повітря"], s),
                    EB.count_line(T.WHY_RECEPTIVE, b["planets"]["земля"] + b["planets"]["вода"], s)]}


def modality_item(s, b):
    m = b["modalities"]
    top = max(m.values())
    leaders = [k for k, v in m.items() if v == top]
    parts = [T.MODALITY_LINE.format(**m), T.MODALITY_ROLE]
    if len(leaders) > 1 or top - min(m.values()) <= 1:
        parts.append(T.MODALITY_EVEN)
    elif top >= 5:
        parts.append(T.MODALITY_TEXT[leaders[0]])
    else:
        parts.append(T.MODALITY_MID[leaders[0]])
    parts += [T.MODALITY_WEAK[k] for k, v in m.items() if v <= 1]
    return {"title": T.MODALITY_TITLE, "text": " ".join(parts), "modalities": m,
            "why": [EB.count_line(T.WHY_MODALITY.format(M=EB.cap(T.MODALITY_NAME[k])),
                                  [a for a in TEN if it.MODALITY[getattr(s, a).sign] == k], s) for k in m]
            + [EB.rule(T.RULE_MODALITY)]}


def items(subject):
    b = it.balance(subject)
    return b, [element_item(subject, b, e) for e in b["elements"]] + [polarity_item(subject, b),
                                                                      modality_item(subject, b)]


def section(subject):
    b, out = items(subject)
    bal = {"elements": b["elements"], "modalities": b["modalities"], "planets": b["planets"], "labels": T.CARDS}
    return {"title": T.TITLE, "intro": T.INTRO, "items": out, "balance": bal}
