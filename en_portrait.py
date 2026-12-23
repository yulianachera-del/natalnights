"""«Chart portrait» in English (stage 4, part 7, 21.12.2026): mirrors chart_base.build_base["portrait"] and
portrait.portrait_html.

The data are the Ukrainian ones (the same key traits, pillars, images and counts); only the words are English
(texts_portrait_en). A pillar's English line is built from the same facts as the Ukrainian one: pillar_line reads
the facts back out of the Ukrainian line and checks that they give exactly that line again, so a new kind of pillar
or a changed Ukrainian wording fails loudly (ValueError) instead of slipping into English half-translated.
"""
import html
import re

import chart_base as cb
import emblems
import en_base as EB
import glyphs
import interpret as it
import natal_core as nc
import portrait as P
import texts_base as TBU
import texts_base_art as ART
import texts_base_en as TB
import texts_big3 as B3
import texts_big3_en as B3E
import texts_library_en as L
import texts_portrait_en as T

BY_NAME = {name: attr for attr, name in cb.NAME.items()}                    # «Сонце» → "sun"
BY_POINT = {cb.point_name(p): p for p in nc.PLANET_UK}                     # «Асцендент» → "Ascendant"
SIGN_BY_SYMBOL = {v: k for k, v in TBU.SIGN_SYMBOL.items()}
SHAPE_BY_SYMBOL = {v: k for k, v in cb.SHAPE_SYMBOL.items()}
HEMI_BY_SYMBOL = {v: k for k, v in cb.HEMISPHERE_SYMBOL.items()}
ELEMENT_BY_GEN = {v: k for k, v in TBU.ELEMENT_GEN.items()}


def low(text):
    return text[0].lower() + text[1:]


def point(p):
    return EB.nm(p)


def _parse(f):
    """The facts of a Ukrainian pillar line → (the same line rebuilt from them, the English line)."""
    kind, uk = f["kind"], f["pillar"]
    one = next(iter(f["planets"])) if len(f["planets"]) == 1 else None
    if kind == "stellium":
        sign = SIGN_BY_SYMBOL[f["symbol"]]
        return (f"скупчення планет {it.SIGN_LOC[sign]} ({TBU.SIGN_THEME[sign]})",
                T.P_STELLIUM.format(loc=L.SIGN_LOC[sign], theme=T.SIGN_THEME[sign]),
                f"{L.SIGN_LOC[sign]} ({T.SIGN_THEME[sign]})")
    if kind == "stellium_house":
        h = int(re.search(r"у (\d+)-му домі", uk).group(1))
        return f"скупчення планет у {h}-му домі", T.P_STELLIUM_HOUSE.format(nth=EB.nth(h)), h
    if kind == "angle":
        for angle, (where, _) in TBU.ANGLE_TEXT.items():
            line = f"{cb.NAME[one]} {where.split(',')[0]} ({TBU.PLANET_CORE[one]})"
            if line == uk:
                return line, T.P_ANGLE.format(name=point(one), on=T.ANGLE_ON[angle], core=TB.PLANET_CORE[one])
    if kind == "ruler":
        m = re.fullmatch(r"управитель карти (.+) у (\d+)-му домі", uk)
        attr, h = BY_NAME[m.group(1)], int(m.group(2))
        return (f"управитель карти {cb.NAME[attr]} у {h}-му домі",
                T.P_RULER.format(name=point(attr), nth=EB.nth(h)))
    if kind == "dominant":
        return (f"домінанта {cb.NAME[one]} ({TBU.PLANET_CORE[one]})",
                T.P_DOMINANT.format(name=point(one), core=TB.PLANET_CORE[one]))
    if kind == "shape":
        key = SHAPE_BY_SYMBOL[f["symbol"]]
        title, en = TBU.CHART_SHAPES[key][0], low(TB.CHART_SHAPES[key][1])
        if one:
            title += f": ручка — {cb.NAME[one]}"
            en = T.P_SHAPE_HANDLE.format(shape=en, name=point(one))
        return low(title), en
    if kind == "cross":
        return "великий хрест", T.P_CROSS
    if kind in ("tsquare", "yod"):
        apex = BY_POINT[uk.split("— ")[-1] if kind == "tsquare" else uk.split("вершиною ")[-1]]
        return ((f"тау-квадрат, вершина якого — {cb.point_name(apex)}" if kind == "tsquare"
                 else f"йод із вершиною {cb.point_name(apex)}"),
                (T.P_TSQUARE if kind == "tsquare" else T.P_YOD).format(name=point(apex)), point(apex))
    if kind == "gtrine":
        for element in list(TBU.ELEMENT_TRINE) + [None]:
            theme = TBU.ELEMENT_TRINE[element] if element else "уміння поєднувати різні сфери життя"
            if uk == f"великий тригон ({theme})":
                theme = TB.ELEMENT_TRINE[element] if element else TB.TRINE_MIXED
                return uk, T.P_GTRINE.format(theme=theme), theme
    if kind == "kite":
        tails = [BY_POINT[x] for x in uk.split("із точкою ")[-1].split(" і ")]
        return (f"повітряний змій із точкою {' і '.join(cb.point_name(d) for d in tails)}",
                T.P_KITE.format(names=EB.and_list(point(d) for d in tails)), [point(d) for d in tails])
    if kind == "reception":
        a, b = (BY_NAME[x] for x in uk.split("рецепція ")[-1].split(" — "))
        return (f"взаємна рецепція {cb.NAME[a]} — {cb.NAME[b]}",
                T.P_RECEPTION.format(a=point(a), b=point(b)))
    if kind == "tight":
        m = re.fullmatch(r"точний аспект (.+) — (.+) \((.+)\)", uk)
        a, b = BY_POINT[m.group(1)], BY_POINT[m.group(2)]
        aspect = next(k for k, v in it.ASPECT_TEXT.items() if v[0] == m.group(3))
        return (f"точний аспект {cb.point_name(a)} — {cb.point_name(b)} ({it.ASPECT_TEXT[aspect][0]})",
                T.P_TIGHT.format(label=TB.ASPECT_NAME[aspect], a=point(a), b=point(b)))
    if kind in ("element", "element_missing", "singleton"):
        if uk.startswith("переважання стихії "):
            e = ELEMENT_BY_GEN[uk.split("стихії ")[-1]]
            return f"переважання стихії {TBU.ELEMENT_GEN[e]}", T.P_ELEMENT.format(element=TB.ELEMENT[e])
        if uk.startswith("відсутність стихії "):
            e = ELEMENT_BY_GEN[uk.split("стихії ")[-1]]
            return f"відсутність стихії {TBU.ELEMENT_GEN[e]}", T.P_ELEMENT_MISSING.format(element=TB.ELEMENT[e])
        name, gen = uk.split(" — єдиний голос стихії ")
        attr, e = BY_NAME[name], ELEMENT_BY_GEN[gen]
        return (f"{cb.NAME[attr]} — єдиний голос стихії {TBU.ELEMENT_GEN[e]}",
                T.P_SINGLETON.format(name=point(attr), element=TB.ELEMENT[e]))
    if kind == "unaspected":
        attr = BY_NAME[uk.split("відокремлений ")[-1]]
        return f"відокремлений {cb.NAME[attr]}", T.P_UNASPECTED.format(name=point(attr))
    if kind == "hemisphere":
        key = HEMI_BY_SYMBOL[f["symbol"]]
        return low(TBU.HEMISPHERE_TEXT[key][0]), low(TB.HEMISPHERE_TEXT[key][0])
    return None, None


def _checked(f):
    try:
        uk, en, *info = _parse(f)
    except (KeyError, AttributeError, StopIteration, ValueError, TypeError):
        uk, en, info = None, None, []
    if uk != f["pillar"] or not en:
        raise ValueError(f"no English pillar line for {f['kind']}: {f['pillar']}")
    return en, (info[0] if info else None)


def pillar_line(f):
    """The English pillar line of a Ukrainian finding (chart_base.finding with «pillar»)."""
    return _checked(f)[0]


def unique(items):
    out = []
    for x in items:
        if x not in out:
            out.append(x)
    return out


def joined_line(group):
    """The same image several times (two stelliums, two T-squares…) — one line built from the facts of each, so
    nothing is repeated: «T-squares with Pluto and Jupiter at the apex», «two grand trines (…)»."""
    lines = [_checked(f) for f in group]
    if len(group) == 1:
        return lines[0][0]
    kind, n = group[0]["kind"], EB.count_word(len(group))
    info = [i for _, i in lines]
    if kind == "stellium":
        return T.J_STELLIUM.format(places=" and ".join(info))
    if kind == "stellium_house":
        return T.J_STELLIUM_HOUSE.format(nths=EB.and_list(EB.nth(h) for h in sorted(info)))
    if kind in ("tsquare", "yod"):
        names = unique(info)
        line = T.J_TSQUARE if kind == "tsquare" else T.J_YOD
        return line.format(n=n, names=EB.and_list(names)) if len(names) > 1 else \
            (T.J_TSQUARE_SAME if kind == "tsquare" else T.J_YOD_SAME).format(n=n, name=names[0])
    if kind == "gtrine":
        return T.J_GTRINE.format(n=n, themes="; ".join(unique(info)))
    if kind == "kite":
        return T.J_KITE.format(n=n, names=EB.and_list(unique([x for i in info for x in i])))
    return "; ".join(line for line, _ in lines)


def pillars(findings, count=3):
    """The same choice as chart_base.pillars (the same image twice — one stronger pillar with «count»), with
    English lines."""
    chosen, used = [], set()
    for f in findings:
        if not f["pillar"] or (f["planets"] and f["planets"] <= used):
            continue
        same = next((c for c in chosen if f.get("symbol") and c["symbol"] == f["symbol"]), None)
        if same:
            same["group"].append(f)
            same["count"] += 1
            used |= f["planets"]
            continue
        chosen.append({"symbol": f.get("symbol"), "group": [f], "count": 1})
        used |= f["planets"]
        if len(chosen) == count:
            break
    return [{"symbol": c["symbol"], "text": joined_line(c["group"]), "count": c["count"]} for c in chosen]


def symbol_name(uk):
    """«a spark» → «Spark», «the Architect» → «The Architect» (headings and the portrait in words)."""
    # 23.12.2026: one style for every card — «The Guardian», «The Mountain», «The Tuning Fork», «Roots»
    name = T.SYMBOL[uk]
    for article in ("a ", "an "):
        if name.startswith(article):
            name = "the " + name[len(article):]
    words = name.split(" ")
    return " ".join(w if i and w in SMALL_WORDS else w[0].upper() + w[1:] for i, w in enumerate(words))


SMALL_WORDS = {"a", "an", "the", "of", "on", "in", "into", "with", "for", "and", "to"}


def data(subject, aspects):
    """The same portrait data as chart_base.build_base(...)["portrait"], in English."""
    base = cb.build_base(subject, aspects)
    uk = base["portrait"]
    images = {"sun": (B3E.SUN_ART[subject.sun.sign][1], B3.SUN_ART[subject.sun.sign][1]),
              "moon": (B3E.MOON_ART[subject.moon.sign][1], B3.MOON_ART[subject.moon.sign][1])}
    if "ascendant" in uk["images"]:
        images["ascendant"] = (B3E.ASC_ART[subject.ascendant.sign][1], B3.ASC_ART[subject.ascendant.sign][1])
    return {"keywords": [T.KEYWORD[w] for w in uk["keywords"]], "supports": pillars(base["findings"]),
            "big_three": uk["big_three"], "images": images, "elements": uk["elements"],
            "modalities": uk["modalities"], "hemispheres": uk["hemispheres"]}


def _plain(image):
    """«The sun at its height.» → «the sun at its height» (for the sentence)."""
    return P._plain(image)


def summary_text(d):
    parts = []
    im = {k: _plain(v[0]) for k, v in (d.get("images") or {}).items()}
    if "ascendant" in im:
        parts.append(T.IMAGES.format(sun=im["sun"], moon=im["moon"], asc=im["ascendant"]))
    elif "sun" in im and "moon" in im:
        parts.append(T.IMAGES_TWO.format(sun=im["sun"], moon=im["moon"]))
    elif im:            # without a birth time, one of the two may have changed sign that day
        key, image = next(iter(im.items()))
        parts.append((T.IMAGES_SUN if key == "sun" else T.IMAGES_MOON).format(image=image))
    names = [f"“{symbol_name(p['symbol'])}”" for p in d.get("supports") or [] if p.get("symbol")]
    if names:
        parts.append(T.PILLARS.format(pillars=EB.and_list(names)))
    el = d.get("elements") or {}
    if el:
        top = max(el, key=el.get)
        parts.append(T.ELEMENT.format(name=TB.ELEMENT[top], n=el[top], short=T.ELEMENT_SHORT[top]) if el[top] >= 5
                     else T.ELEMENT_EVEN)
    mo = d.get("modalities") or {}
    if mo:
        top = max(mo, key=mo.get)
        leaders = [m for m, n in mo.items() if n == mo[top]]
        parts.append(T.MODALITY.format(adj=TB.MODALITY[top], n=mo[top], short=T.MODALITY_SHORT[top])
                     if mo[top] >= 5 and len(leaders) == 1 else T.MODALITY_EVEN)
    return " ".join(parts)


def _english_card(card):
    """portrait.symbol_card writes the «×2» tooltip in Ukrainian, and the picture's alt is its Ukrainian name: the
    picture is decorative (the heading next to it names the image), so its alt is empty."""
    card = re.sub(r'alt="[^"]*"', 'alt=""', card)
    return card.replace(html.escape(ART.PORTRAIT_SUPPORT_TWICE), html.escape(T.SUPPORT_TWICE))


def keywords_html(words):
    out = P.keywords_html(words)
    return (out.replace(html.escape(ART.PORTRAIT_KEYWORDS_TITLE), html.escape(T.KEYWORDS_TITLE))
            .replace(html.escape(ART.PORTRAIT_KEYWORDS_NOTE), html.escape(T.KEYWORDS_NOTE)))


def big_three_html(d):
    cards = []
    for label, sign in d["big_three"]:
        en_image, uk_image = d["images"][P.POINT_KEY[label]]
        heading = f"{T.POINT_LABEL[label]} {L.SIGN_LOC[sign]}"
        cards.append(_english_card(P.symbol_card(emblems.picture_for(uk_image), heading, en_image,
                                                 glyph_heading=True)))
    return P.cards_row(cards)


def supports_html(supports):
    cards = []
    for n, p in enumerate(supports, 1):
        heading = f"{n}. “{symbol_name(p['symbol'])}”" if p.get("symbol") else f"{n}."
        cards.append(_english_card(P.symbol_card(p.get("symbol") or "", heading, EB.cap(p["text"]),
                                                 count=p.get("count", 1))))
    return P.cards_row(cards)


def portrait_html(d, title=True):
    """The same block as portrait.portrait_html, in English."""
    summary = summary_text(d)
    heading = T.BIG_THREE if len(d["big_three"]) == 3 else T.BIG_THREE_TWO
    big_three = (f'<div style="font-weight:600;font-size:13px;margin:4px 0 2px;">{heading}</div>' + big_three_html(d)
                 if d.get("big_three") else "")
    elements = P._column(T.ELEMENTS_TITLE, [P._bar(T.ELEMENT_BAR[k], n, 10, P.ELEMENT_COLORS[k])
                                            for k, n in d["elements"].items()])
    modalities = P._column(T.MODALITIES_TITLE, [P._bar(T.MODALITY_BAR[k], n, 10, P.MODALITY_COLORS[k])
                                                for k, n in d["modalities"].items()])
    if not d["elements"]:           # a planet changed sign that day: no bars, so no empty headings either
        elements = modalities = ""
    hemi = (P._column(T.HEMISPHERES_TITLE, [P._bar(T.HEMI_BAR[k], d["hemispheres"][k], 10, P.HEMI_COLOR)
                                            for k, _ in P.HEMI_LABELS]) if d.get("hemispheres") else "")
    return (f'<div style="font-family:\'Segoe UI\',Arial,sans-serif;color:{P.INK};border:1px solid {P.LINE};'
            f'border-radius:10px;padding:14px 16px;margin:6px 0 12px;background:{P.CARD_BG};">'
            + (f'<div style="font-weight:700;font-size:16px;margin-bottom:8px;">{T.TITLE}</div>' if title else "")
            + (f'<p style="font-size:15px;line-height:1.6;margin:0 0 12px;color:{P.INK};">{html.escape(summary)}</p>'
               if summary else "")
            + keywords_html(d["keywords"])
            + big_three
            + f'<div style="font-weight:600;font-size:13px;margin:4px 0 2px;">{T.PILLARS_TITLE}</div>'
            + supports_html(d["supports"])
            + f'<div style="display:flex;flex-wrap:wrap;gap:18px;">{elements}{modalities}{hemi}</div></div>')
