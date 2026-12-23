"""Наочний «Баланс стихій»: картки чотирьох стихій з анімованими значками, смужки, активні/сприйнятливі
стихії й хрести. Лише оформлення: числа й планети беруться з interpret.balance (підрахунок 10 планет за знаками).

У застосунку значки й смужки анімовані (вимикаються системним «зменшити рух»), у PDF — статичні.
"""
import base64
import html

import glyphs
import natal_core as nc
import texts_core as C
from chart_style import FIRE, EARTH, AIR, WATER

COLORS = {"вогонь": FIRE, "земля": EARTH, "повітря": AIR, "вода": WATER}     # (світлий, насичений)
CLASS = {"вогонь": "fire", "земля": "earth", "повітря": "air", "вода": "water"}
MOD_COLORS = {"кардинальний": "#7b5ea7", "фіксований": "#4f74a3", "мутабельний": "#2a9d8f"}
MOD_SHORT = {"кардинальний": "починати", "фіксований": "утримувати", "мутабельний": "змінюватися"}

# Значки 64×64. Анімація — CSS усередині SVG (працює й у <img>), лише коли animated=True.
_ICON = {
    "вогонь": ("""<path class="a" d="M32 6c3 10 14 15 14 30a14 14 0 0 1-28 0c0-8 5-12 7-18 2 5 4 7 7 8-1-8-2-13 0-20z"
fill="{light}" stroke="{dark}" stroke-width="2.2" stroke-linejoin="round"/>
<path class="b" d="M32 30c2 5 7 7 7 13a7 7 0 0 1-14 0c0-4 3-6 4-9 1 2 2 3 3 3z" fill="#fff6ee" stroke="{dark}"
stroke-width="1.8" stroke-linejoin="round"/>""",
               ".a{transform-origin:32px 58px;animation:f 1.6s ease-in-out infinite}"
               ".b{transform-origin:32px 58px;animation:f 1.1s ease-in-out infinite reverse}"
               "@keyframes f{0%,100%{transform:scale(1,1)}50%{transform:scale(.94,1.07) skewX(-2deg)}}"),
    "земля": ("""<path d="M4 54 22 26l10 14 8-10 20 24z" fill="{light}" stroke="{dark}" stroke-width="2.2"
stroke-linejoin="round"/>
<g class="a"><path d="M46 30v-12" stroke="{dark}" stroke-width="2.2" stroke-linecap="round"/>
<path d="M46 22c-6 0-9-4-9-8 5 0 9 3 9 8zM46 19c5 0 8-3 8-7-4 0-8 3-8 7z" fill="#e9f1df" stroke="{dark}"
stroke-width="1.8" stroke-linejoin="round"/></g>
<path d="M2 56h60" stroke="{dark}" stroke-width="2.2" stroke-linecap="round"/>""",
              ".a{transform-origin:46px 30px;animation:g 3s ease-in-out infinite}"
              "@keyframes g{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}"),
    "повітря": ("""<g fill="none" stroke="{dark}" stroke-width="2.4" stroke-linecap="round">
<path class="a" d="M6 22h34a7 7 0 1 0-7-7"/>
<path class="b" d="M6 34h46a7 7 0 1 1-7 7"/>
<path class="c" d="M6 46h22a6 6 0 1 1-6 6"/></g>
<circle cx="50" cy="16" r="3" fill="{light}"/><circle cx="56" cy="30" r="2" fill="{light}"/>""",
                ".a,.b,.c{stroke-dasharray:70;animation:w 3s ease-in-out infinite}"
                ".b{animation-delay:.4s}.c{animation-delay:.8s}"
                "@keyframes w{0%{stroke-dashoffset:70}45%,70%{stroke-dashoffset:0}100%{stroke-dashoffset:-70}}"),
    "вода": ("""<path d="M32 6C24 18 16 26 16 37a16 16 0 0 0 32 0C48 26 40 18 32 6z" fill="{light}" stroke="{dark}"
stroke-width="2.2" stroke-linejoin="round"/>
<g class="a" fill="none" stroke="{dark}" stroke-width="1.8" stroke-linecap="round">
<path d="M8 58c4-3 8-3 12 0s8 3 12 0 8-3 12 0 8 3 12 0 8-3 12 0"/></g>
<path d="M25 36c0 5 3 8 7 9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>""",
             ".a{animation:v 2.4s linear infinite}"
             "@keyframes v{from{transform:translateX(0)}to{transform:translateX(-24px)}}"),
}
_MOD_ICON = {
    "кардинальний": ('<path d="M10 40 32 14l22 26" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" '
                     'stroke-linejoin="round" class="a"/><path d="M32 16v34" stroke="{c}" stroke-width="5" '
                     'stroke-linecap="round" class="a"/>',
                     ".a{animation:u 1.8s ease-in-out infinite}"
                     "@keyframes u{0%,100%{transform:translateY(3px)}50%{transform:translateY(-3px)}}"),
    "фіксований": ('<rect x="14" y="14" width="36" height="36" rx="6" fill="none" stroke="{c}" stroke-width="5"/>'
                   '<circle cx="32" cy="32" r="6" fill="{c}" class="a"/>',
                   ".a{transform-origin:32px 32px;animation:p 2.4s ease-in-out infinite}"
                   "@keyframes p{0%,100%{transform:scale(1)}50%{transform:scale(1.35)}}"),
    "мутабельний": ('<g class="a" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round">'
                    '<path d="M14 26a18 18 0 0 1 32-6"/><path d="M50 38a18 18 0 0 1-32 6"/>'
                    '<path d="M46 10v10H36M18 54V44h10"/></g>',
                    ".a{transform-origin:32px 32px;animation:r 6s linear infinite}"
                    "@keyframes r{to{transform:rotate(360deg)}}"),
}


def _img(body, style, animated, label, cls):
    css = f"<style>{style}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>" \
        if animated else ""
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{css}{body}</svg>'
    data = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f'<img class="{cls}" alt="{html.escape(label)}" src="data:image/svg+xml;base64,{data}">'


def element_icon(element, animated=True, alt=None):
    body, style = _ICON[element]
    light, dark = COLORS[element]
    return _img(body.format(light=light, dark=dark), style, animated, alt or element, "nc-el-icon")


def modality_icon(modality, animated=True, alt=None):
    body, style = _MOD_ICON[modality]
    return _img(body.format(c=MOD_COLORS[modality]), style, animated, alt or modality, "nc-mod-icon")


def _planet_chips(attrs, lab=None):
    chips = []
    for a in attrs:
        key = "_".join(w.capitalize() for w in a.split("_"))
        name = lab["planet"][key] if lab else nc.PLANET_UK[key]
        chips.append(f'<span class="nc-el-chip" title="{html.escape(name)}">{glyphs.planet(key)}'
                     f'<small>{html.escape(name)}</small></span>')
    return "".join(chips) or f'<span class="nc-el-none">{lab["none"] if lab else "немає планет"}</span>'


def elements_html(bal, animated=True):
    """Картки стихій + смужка активні/сприйнятливі + хрести. bal — результат interpret.balance.

    bal["labels"] (англійська версія, texts_balance_en.CARDS) — підписи іншою мовою; без нього — українські."""
    lab = bal.get("labels")
    word = (lambda k, uk: lab[k]) if lab else (lambda k, uk: uk)
    counts = bal["elements"]
    top, low = max(counts.values()), min(counts.values())
    cards = []
    for i, (element, n) in enumerate(counts.items()):
        light, dark = COLORS[element]
        badge = ""
        if n == top and top - low >= 2:
            badge = f'<span class="nc-el-badge">{word("leading", "провідна")}</span>'
        elif n == low and top - low >= 2:
            badge = f'<span class="nc-el-badge nc-el-badge-quiet">{word("quietest", "найтихіша")}</span>'
        cards.append(
            f'<div class="nc-el nc-el-{CLASS[element]}" style="--light:{light};--dark:{dark};--w:{n * 10}%;'
            f'--i:{i}">{badge}{element_icon(element, animated, lab["name"][element] if lab else None)}'
            f'<div class="nc-el-name">{lab["name"][element] if lab else element.capitalize()}</div>'
            f'<div class="nc-el-count"><b>{n}</b> {word("of", "з 10")}</div>'
            f'<div class="nc-el-bar"><span></span></div>'
            f'<div class="nc-el-planets">{_planet_chips(bal["planets"][element], lab)}</div>'
            f'<div class="nc-el-key">{html.escape((lab["keys"] if lab else C.ELEMENT_KEYS)[element])}</div></div>')
    active = counts["вогонь"] + counts["повітря"]
    polarity = (f'<div class="nc-pol"><div class="nc-pol-label">{word("active", "Активні стихії")} <b>{active}</b></div>'
                f'<div class="nc-pol-bar"><span class="nc-pol-a" style="--w:{active * 10}%"></span>'
                f'<span class="nc-pol-r" style="--w:{100 - active * 10}%"></span></div>'
                f'<div class="nc-pol-label">{word("receptive", "Сприйнятливі")} <b>{10 - active}</b></div></div>'
                f'<div class="nc-pol-note">{word("polarity_note", "вогонь і повітря — дія й рух назовні; земля й вода — відчуття й накопичення")}</div>')
    mods = []
    for i, (m, n) in enumerate(bal["modalities"].items()):
        mods.append(f'<div class="nc-mod" style="--c:{MOD_COLORS[m]};--w:{n * 10}%;--i:{i}">'
                    f'{modality_icon(m, animated, lab["modality"][m] if lab else None)}<div class="nc-mod-text"><div>'
                    f'<b>{lab["modality"][m] if lab else m.capitalize()}</b> · '
                    f'{(lab["modality_short"] if lab else MOD_SHORT)[m]} <span class="nc-mod-n">{n}</span></div>'
                    f'<div class="nc-el-bar"><span></span></div></div></div>')
    return (f'<div class="nc-balance"><div class="nc-el-grid">{"".join(cards)}</div>{polarity}'
            f'<div class="nc-mod-grid">{"".join(mods)}</div></div>')


_BASE_CSS = """
.nc-balance { margin: .3rem 0 .8rem; }
.nc-el-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .7rem; }
.nc-el { position: relative; background: linear-gradient(180deg, var(--light) 0%, #fff 70%); border-radius: 14px;
  border: 1px solid var(--light); padding: .8rem .8rem .7rem; text-align: center; }
.nc-el-icon { width: 58px; height: 58px; display: block; margin: 0 auto .2rem; }
.nc-el-name { font-family: 'IBM Plex Sans', system-ui, sans-serif; font-weight: 600; font-size: 1.08rem; color: var(--dark); }
.nc-el-count { color: var(--nc-muted2, #5b6170); font-size: .9rem; }
.nc-el-count b { font-size: 1.6rem; color: var(--dark); margin-right: .1rem; }
.nc-el-bar { height: 7px; border-radius: 4px; background: var(--nc-line2, #eceaf1); overflow: hidden; margin: .35rem 0 .45rem; }
.nc-el-bar span { display: block; height: 100%; width: var(--w); background: var(--dark, var(--c));
  border-radius: 4px; }
.nc-el-planets { display: flex; flex-wrap: wrap; justify-content: center; gap: .25rem; min-height: 1.6rem; }
.nc-el-chip { display: inline-flex; align-items: center; gap: .2rem; background: var(--nc-card, #ffffff); border: 1px solid var(--light);
  border-radius: 999px; padding: .05rem .45rem; font-size: .95rem; color: var(--dark); }
.nc-el-chip small { font-size: .72rem; color: var(--nc-muted2, #5b6170); }
.nc-el-none { font-size: .8rem; color: var(--nc-faint, #9aa0ad); font-style: italic; }
.nc-el-key { font-size: .8rem; color: var(--nc-muted2, #5b6170); margin-top: .35rem; line-height: 1.35; }
.nc-el-badge { position: absolute; top: .5rem; right: .5rem; font-size: .68rem; background: var(--dark); color: #fff;
  border-radius: 999px; padding: .05rem .45rem; }
.nc-el-badge-quiet { background: var(--nc-card, #ffffff); color: var(--dark); border: 1px dashed var(--dark); }
.nc-pol { display: flex; align-items: center; gap: .6rem; margin: .9rem 0 .15rem; font-size: .88rem; color: var(--nc-muted2, #5b6170); }
.nc-pol-label { white-space: nowrap; }
.nc-pol-bar { flex: 1; display: flex; height: 12px; border-radius: 6px; overflow: hidden; background: var(--nc-line2, #eceaf1); }
.nc-pol-a { width: var(--w); background: linear-gradient(90deg, #e9a084, #8fb0d8); }
.nc-pol-r { width: var(--w); background: linear-gradient(90deg, #c9b48d, #7fb6ad); }
.nc-pol-note { font-size: .78rem; color: var(--nc-faint, #9aa0ad); text-align: center; margin-bottom: .6rem; }
.nc-mod-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .6rem; }
.nc-mod { display: flex; align-items: center; gap: .55rem; border: 1px solid var(--nc-line2, #eceaf1); border-radius: 12px;
  padding: .45rem .6rem; background: var(--nc-card, #ffffff); }
.nc-mod-icon { width: 34px; height: 34px; flex: 0 0 34px; }
.nc-mod-text { flex: 1; font-size: .86rem; color: var(--nc-muted2, #5b6170); }
.nc-mod-text b { color: var(--c); }
.nc-mod-n { float: right; font-weight: 700; color: var(--c); font-size: 1rem; }
.nc-mod .nc-el-bar { margin: .25rem 0 0; }
.nc-mod .nc-el-bar span { background: var(--c); }
@media (max-width: 760px) {
  .nc-el-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .nc-mod-grid { grid-template-columns: 1fr; }
}
"""

# У застосунку: картки з'являються по черзі, смужки «виростають», при наведенні картка трохи піднімається.
ELEMENTS_CSS = _BASE_CSS + """
@keyframes ncElIn { from { opacity: 0; transform: translateY(10px) scale(.97); } to { opacity: 1; transform: none; } }
@keyframes ncElGrow { from { width: 0; } }
.nc-el, .nc-mod { animation: ncElIn .5s ease-out backwards; animation-delay: calc(var(--i) * 90ms);
  transition: transform .2s ease, box-shadow .2s ease; }
.nc-el:hover { transform: translateY(-3px); box-shadow: 0 8px 20px rgba(43,47,58,.08); }
.nc-el-bar span, .nc-pol-a, .nc-pol-r { animation: ncElGrow 1s cubic-bezier(.2,.7,.2,1) both;
  animation-delay: calc(var(--i, 2) * 90ms + .3s); }
"""
# Для PDF — без руху
ELEMENTS_CSS_STATIC = _BASE_CSS
