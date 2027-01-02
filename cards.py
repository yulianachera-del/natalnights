"""Оформлення розділів у застосунку: стилі сторінки й картки з пунктами тлумачення.

Лише вигляд: тексти беруться як є, до заголовків додаються значки планет і знаків (glyphs.py).
"""
import html
import json
import re

import elements_view
import synastry_view
import emblems
import emphasis
import favorites
import glossary
import glyphs
import site_theme
import why as W
from site_theme import var

# Кольори — CSS-змінні (site_theme): темна тема перевизначає їх; значення за замовчуванням — світлі.
ACCENT, INK, TEXT, MUTED, LINE, CARD = (var("accent"), var("ink"), var("text"), var("muted"), var("line"),
                                        var("card"))
SOFT, SOFT2, SOFT_LINE, IMAGE = var("soft"), var("soft2"), var("soft-line"), var("image")
DROP = var("drop")              # непрозоре тло випадних блоків (на сайті картки напівпрозорі)
SIDEBAR_BG = var("sidebar")     # світле значення = secondaryBackgroundColor у [theme.light] config.toml
MONO = "'IBM Plex Mono', ui-monospace, Consolas, monospace"
SYMBOL_FONT ="'Segoe UI Symbol', 'Noto Sans Symbols 2', 'DejaVu Sans', sans-serif"

PAGE_CSS = f"""<style>
[data-testid="stExpander"] details {{
  background: {CARD}; border: 1px solid {LINE}; border-radius: 14px;
  box-shadow: 0 1px 2px rgba(43,47,58,.04), 0 4px 14px rgba(43,47,58,.05); margin-bottom: .35rem;
}}
[data-testid="stExpander"] summary p {{ font-family: 'IBM Plex Sans', system-ui, sans-serif; font-size: 1.1rem; font-weight: 600; }}
[data-testid="stExpander"] summary:hover p {{ color: {ACCENT}; }}
.nc-intro {{ color: {MUTED}; font-size: .92rem; line-height: 1.55; margin: 0 0 .4rem; }}
.nc-minor {{ margin-top: 1.6rem; padding-top: .9rem; border-top: 1px solid {LINE}; }}
.nc-subhead {{ font-size: 1.15rem; font-weight: 600; color: {INK}; margin: 0 0 .35rem; padding: 0; }}
.nc-item {{ padding: .8rem 0 .9rem; border-top: 1px solid {LINE}; }}
.nc-item.nc-first {{ border-top: none; padding-top: .2rem; }}
.nc-title {{ font-weight: 600; color: {INK}; margin-bottom: .2rem; font-size: 1.02rem; }}
.nc-text {{ color: {TEXT}; line-height: 1.65; }}
.nc-image {{ color: {IMAGE}; font-style: italic; margin-top: .45rem; font-size: .95rem; display: flex;
  align-items: center; gap: .55rem; }}
.nc-image-pic {{ flex: 0 0 auto; background: {SOFT2}; border-radius: 50%; padding: 5px; }}
.nc-para + .nc-para {{ margin-top: .7rem; }}
.nc-short-only {{ display: none; }}
.nc-steps {{ margin-top: .8rem; padding: .75rem .95rem; background: {SOFT2}; border-radius: 10px; }}
.nc-steps-title {{ font-weight: 600; margin-bottom: .35rem; }}
.nc-steps ul {{ margin: 0; padding-left: 1.1rem; }}
.nc-steps li {{ margin: .3rem 0; line-height: 1.55; }}
/* «Що можна зробити:» і перша порада — на одному рядку (15.12.2026): однакова висота рядка, без відступу над першою */
.nc-steps-title {{ line-height: 1.55; white-space: nowrap; }}
.nc-steps li:first-child {{ margin-top: 0; }}

/* --- анімації: м'які й короткі; для тих, хто вимкнув рух у системі, — без них --- */
@keyframes ncRise {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
@keyframes ncFade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
@keyframes ncFloat {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-3px); }} }}
/* підкреслення відкритої вкладки другого рівня — трохи нижче рамки, щоб не наїжджало на неї */
[data-testid="stTabs"] [role="tab"] .react-aria-SelectionIndicator {{
  bottom: -7px !important; left: 22% !important; right: 22% !important; width: auto !important;
  border-radius: 2px; }}
[data-testid="stTabs"] [role="tablist"] {{ padding-bottom: .7rem !important; }}
.nc-tile-link {{ cursor: pointer; }}
.nc-tile-link:hover {{ border-color: {ACCENT}; }}
.nc-tile-link .nc-tile-label::after {{ content: "  →"; color: {ACCENT}; }}
/* підказка Streamlit «Press Enter to apply» — українською */
[data-testid="InputInstructions"] {{ font-size: 0 !important; }}
[data-testid="InputInstructions"]::after {{ content: "Enter — застосувати"; font-size: .72rem; color: {MUTED}; }}
.nc-position {{ color: {MUTED}; line-height: 1.55; margin-bottom: .45rem; font-size: .95rem; }}
.nc-sep {{ border-top: 1px solid {LINE}; margin: .1rem 0 -.4rem; }}
.nc-label-gap {{ height: 1.75rem; }}
/* вкладки другого рівня (таблиці, розділи) — кожна в легенькій рамочці, як окрема «кнопка» */
[data-testid="stTabs"] [role="tablist"] {{ gap: .4rem; flex-wrap: wrap;
  padding-bottom: .35rem; }}
[data-testid="stTabs"] [role="tab"] {{ border: 1px solid {LINE};
  border-radius: 999px; padding: .3rem .85rem; background: {CARD}; height: auto; }}
[data-testid="stTabs"] [role="tab"] p {{ font-size: .9rem; font-weight: 500; }}
[data-testid="stTabs"] [role="tab"]:hover {{ border-color: {ACCENT}; }}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {{
  background: {SOFT}; border-color: {ACCENT}; }}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] p {{ color: {ACCENT};
  font-weight: 600; }}
.nc-panel {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 14px; padding: 1rem 1.25rem .4rem;
  box-shadow: 0 1px 2px rgba(43,47,58,.04), 0 4px 14px rgba(43,47,58,.05); }}
.nc-panel .nc-item {{ animation: ncRise .45s ease-out both; }}
.nc-panel .nc-item:nth-child(2) {{ animation-delay: .04s; }}
.nc-panel .nc-item:nth-child(3) {{ animation-delay: .08s; }}
.nc-panel .nc-item:nth-child(n+4) {{ animation-delay: .12s; }}
[data-testid="stExpander"] details[open] .nc-item {{ animation: ncRise .45s ease-out both; }}
[data-testid="stExpander"] details[open] .nc-item:nth-child(2) {{ animation-delay: .04s; }}
[data-testid="stExpander"] details[open] .nc-item:nth-child(3) {{ animation-delay: .08s; }}
[data-testid="stExpander"] details[open] .nc-item:nth-child(4) {{ animation-delay: .12s; }}
[data-testid="stExpander"] details[open] .nc-item:nth-child(n+5) {{ animation-delay: .16s; }}
.nc-tile, .nc-sym-card {{ animation: ncRise .5s ease-out both; transition: transform .2s ease, box-shadow .2s ease; }}
.nc-tile:nth-child(2), .nc-sym-card:nth-child(2) {{ animation-delay: .08s; }}
.nc-tile:nth-child(3), .nc-sym-card:nth-child(3) {{ animation-delay: .16s; }}
.nc-tile:nth-child(4) {{ animation-delay: .24s; }}
.nc-tile:hover, .nc-sym-card:hover {{ transform: translateY(-2px); box-shadow: 0 6px 18px rgba(0,0,0,.10); }}
.nc-sym-card:hover .nc-sym-pic img {{ animation: ncFloat 1.6s ease-in-out infinite; }}
[data-testid="stExpander"] details {{ transition: box-shadow .2s ease; }}
[data-testid="stExpander"] details:hover {{ box-shadow: 0 2px 4px rgba(43,47,58,.05), 0 8px 22px rgba(0,0,0,.08); }}
[data-testid="stTabs"] [role="tabpanel"] {{ animation: ncFade .35s ease-out; }}
@media (prefers-reduced-motion: reduce) {{
  *, *::before, *::after {{ animation: none !important; transition: none !important; }}
}}
.nc-strong .nc-title {{ font-family: 'IBM Plex Sans', system-ui, sans-serif; font-size: 1.3rem; margin-bottom: .35rem; }}
.nc-badge {{ display: inline-block; font-family: 'IBM Plex Sans', sans-serif; font-size: .75rem; font-weight: 600;
  color: {ACCENT}; background: {SOFT}; border-radius: 999px; padding: .1rem .6rem; margin-left: .45rem;
  vertical-align: middle; }}
.glyph {{ font-family: {SYMBOL_FONT}; color: {ACCENT}; font-weight: 400; }}
.nc-timeline {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 14px; padding: 14px 16px 8px;
  margin: .3rem 0 1rem; overflow-x: auto; }}
.nc-timeline h4 {{ font-family: 'IBM Plex Sans', system-ui, sans-serif; margin: 0 0 .5rem; font-size: 1.05rem; color: {INK}; }}
.nc-timeline svg {{ display: block; }}
.nc-chartline {{ font-size: 1.02rem; color: {INK}; }}
.nc-muted {{ color: {MUTED}; }}
.nc-glance {{ display: flex; flex-wrap: wrap; gap: .6rem; margin: .2rem 0 .8rem; }}
.nc-tile {{ flex: 1 1 180px; background: {CARD}; border: 1px solid {LINE}; border-radius: 12px; padding: .6rem .85rem; }}
.nc-tile-label {{ color: {MUTED}; font-family: {MONO}; font-size: .72rem; text-transform: uppercase; letter-spacing: .1em; }}
.nc-tile-value {{ color: {INK}; font-weight: 600; font-size: 1.02rem; margin-top: .15rem; }}
[data-testid="stSidebar"] [data-testid="stExpander"] details {{ box-shadow: none; }}
[data-testid="stSidebar"] [data-testid="stExpander"] summary p {{ font-family: 'IBM Plex Sans', sans-serif; font-size: .95rem; }}
.nc-timeline .bar:hover rect {{ opacity: 1; stroke: {INK}; stroke-width: 1; }}

/* привітання */
.nc-lead {{ font-size: 1.08rem; line-height: 1.6; color: {TEXT}; max-width: 46rem; margin: -.4rem 0 .9rem; }}
.nc-steps {{ display: flex; flex-wrap: nowrap; gap: .6rem; margin-bottom: .4rem; }}
.nc-step {{ flex: 1 1 200px; background: {CARD}; border: 1px solid {LINE}; border-radius: 12px;
  padding: .65rem .9rem; color: {INK}; display: flex; align-items: center; gap: .65rem; font-size: .95rem;
  animation: ncRise .5s ease-out both; }}
.nc-step:nth-child(3) {{ animation-delay: .08s; }}
.nc-step:nth-child(5) {{ animation-delay: .16s; }}
.nc-arrow {{ flex: 0 0 auto; align-self: center; color: {ACCENT}; font-size: 1.4rem; font-weight: 700;
  animation: ncRise .5s ease-out both; }}
.nc-step span {{ flex: 0 0 auto; width: 1.7rem; height: 1.7rem; border-radius: 50%; background: {SOFT};
  color: {ACCENT}; font-weight: 700; display: flex; align-items: center; justify-content: center; }}

/* показники часу — дрібним шрифтом (вони в «Часовий пояс і налаштування») */
[data-testid="stMetric"] {{ padding: 0; }}
[data-testid="stMetricLabel"] p {{ font-size: .72rem; color: {MUTED}; }}
[data-testid="stMetricValue"] {{ font-size: .95rem; line-height: 1.3; font-weight: 600; }}
[data-testid="stMetricValue"] div {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}

/* бічне меню (словник): шапка з кнопкою «згорнути» закріплена вгорі — закрити можна з будь-якого місця */
[data-testid="stSidebarHeader"] {{ position: sticky; top: 0; z-index: 5; background: {SIDEBAR_BG};
  box-shadow: 0 6px 8px -8px rgba(43,47,58,.25); }}
[data-testid="stSidebarCollapseButton"] {{ display: block !important; visibility: visible !important;
  opacity: 1 !important; }}
/* коротка суть пункту і найважливіший висновок */
.nc-gist {{ font-weight: 600; color: {INK}; }}
.nc-locked {{ border: 1px dashed {var('lock-line')}; background: {var('lock-bg')}; border-radius: 12px; padding: .8rem 1rem;
  margin: .6rem 0; }}
.nc-locked-head {{ font-family: 'IBM Plex Sans', system-ui, sans-serif; font-weight: 600; color: {ACCENT}; margin-bottom: .25rem; }}
.nc-locked-text {{ color: {var('lock-text')}; font-size: .93rem; line-height: 1.5; }}
/* «Показати всі пункти» / «Згорнути» */
.nc-more > summary {{ list-style: none; cursor: pointer; display: inline-block; margin: .3rem 0 .9rem;
  padding: .35rem 1rem; border: 1px solid {ACCENT}; border-radius: 999px; color: {ACCENT}; font-weight: 600;
  font-size: .92rem; background: {CARD}; }}
.nc-more > summary::-webkit-details-marker {{ display: none; }}
.nc-more > summary:hover {{ background: {SOFT}; }}
.nc-more .nc-more-close, .nc-more[open] .nc-more-open {{ display: none; }}
.nc-more[open] .nc-more-close {{ display: inline; }}
.nc-more[open] > summary {{ order: 2; }}
.nc-more[open] {{ display: flex; flex-direction: column; }}
.nc-more[open] > summary {{ align-self: flex-start; }}
/* терміни з поясненням: наведіть курсор (на телефоні — торкніться) */
.nc-term {{ border-bottom: 1.5px dotted {ACCENT}; cursor: help; position: relative; outline: none; }}
.nc-term:hover, .nc-term:focus {{ color: {ACCENT}; }}
.nc-term:hover::after, .nc-term:focus::after, .nc-term.nc-open::after {{ content: attr(data-tip); position: absolute; left: var(--tip-left, 0px); top: 100%;
  margin-top: 6px; z-index: 50; width: max-content; max-width: min(300px, 75vw); background: {var('tip-bg')}; color: {var('tip-text')};
  font-size: .84rem; font-weight: 400; font-style: normal; line-height: 1.45; padding: .5rem .7rem;
  border-radius: 8px; white-space: normal; box-shadow: 0 6px 18px rgba(0,0,0,.18); pointer-events: none; }}
/* вступ «Як читати цю карту»: типово згорнутий рядок-посилання */
.nc-guide-wrap > summary {{ list-style: none; cursor: pointer; display: inline-flex; align-items: center;
  gap: .35rem; color: {ACCENT}; font-size: .95rem; font-weight: 500; margin: .1rem 0 .4rem; user-select: none; }}
.nc-guide-wrap > summary::-webkit-details-marker {{ display: none; }}
.nc-guide-wrap > summary::before {{ content: "ⓘ"; font-size: 1rem; }}
.nc-guide-wrap > summary::after {{ content: "›"; display: inline-block; transition: transform .2s; }}
.nc-guide-wrap[open] > summary::after {{ transform: rotate(90deg); }}
.nc-guide-wrap > summary:hover {{ text-decoration: underline; }}
.nc-guide-wrap[open] > .nc-guide {{ animation: ncGuideIn .25s ease-out; }}
@keyframes ncGuideIn {{ from {{ opacity: 0; transform: translateY(-4px); }} to {{ opacity: 1; transform: none; }} }}
.nc-guide {{ background: {SOFT2}; border: 1px solid {SOFT_LINE}; border-radius: 12px; padding: .7rem 1rem;
  margin: .2rem 0 .6rem; color: {TEXT}; font-size: .95rem; line-height: 1.55; }}
.nc-guide b {{ color: {INK}; }}
.nc-guide ol {{ margin: .3rem 0 .2rem 1.1rem; padding: 0; }}
.nc-guide li {{ margin: .1rem 0; }}
/* пункт, до якого перейшли з таймлайну, — коротко підсвічується */
@keyframes ncFlash {{ 0%, 60% {{ background: {SOFT}; box-shadow: 0 0 0 2px {ACCENT}; }}
  100% {{ background: transparent; box-shadow: 0 0 0 2px transparent; }} }}
.nc-item.nc-flash {{ animation: ncFlash 2.6s ease-out both !important; border-radius: 10px; }}
/* довгий пункт відкривається з заголовка, не під фіксованою шапкою */
.nc-item {{ scroll-margin-top: 5.5rem; }}
/* посилання на інший крок у тексті (links_html) */
a.nc-link, a.nc-link:visited {{ color: {ACCENT}; text-decoration: underline; text-decoration-thickness: 1px;
  text-underline-offset: 2px; cursor: pointer; }}
a.nc-link:hover, a.nc-link:focus-visible {{ text-decoration-thickness: 2px; }}
.st-key-nc_jump {{ display: none !important; }}
/* «Чому так?» під пунктом: тихий рядок, розгортається в дані бібліотеки */
details.nc-why {{ margin-top: .55rem; font-size: .88rem; color: {MUTED}; }}
details.nc-why > summary {{ cursor: pointer; display: inline-flex; align-items: center; gap: .35rem;
  list-style: none; color: {MUTED}; user-select: none; }}
details.nc-why > summary::-webkit-details-marker {{ display: none; }}
details.nc-why > summary::before {{ content: "?"; display: inline-grid; place-items: center; width: 1.05rem;
  height: 1.05rem; border: 1px solid {LINE}; border-radius: 50%; font-size: .7rem; font-weight: 600; }}
details.nc-why > summary::after {{ content: "›"; display: inline-block; transition: transform .2s; }}
details.nc-why[open] > summary::after {{ transform: rotate(90deg); }}
details.nc-why > summary:hover {{ color: {ACCENT}; }}
.nc-why-body {{ margin-top: .4rem; padding: .55rem .8rem; border-left: 2px solid {LINE}; background: {SOFT2};
  border-radius: 0 8px 8px 0; color: {TEXT}; }}
.nc-why-body ul {{ margin: 0; padding-left: 1.05rem; }}
.nc-why-body li {{ margin: .1rem 0; font-family: inherit; }}
.nc-why-rule {{ margin-top: .4rem; }}
.nc-why-note {{ margin-top: .35rem; font-size: .8rem; color: {MUTED}; }}   /* кнопки переходу для посилань — лише для скрипта */

/* колесо карти — по ширині, без порожнечі */
.nc-wheel {{ max-width: 720px; margin: 0 auto; position: relative; }}
/* коло, яке можна натискати (wheel_map): прозорі точки поверх значків, номерів домів і ліній аспектів */
.nc-wheel-map a.nc-spot {{ position: absolute; transform: translate(-50%, -50%); border-radius: 50%;
  width: 4.2%; height: 4.2%; text-decoration: none; cursor: pointer; z-index: 2;
  transition: box-shadow .15s, background .15s; }}
.nc-wheel-map a.nc-spot-house {{ width: 3.4%; height: 3.4%; }}
.nc-wheel-map a.nc-spot-aspect {{ width: 2.4%; height: 2.4%; z-index: 1; }}
.nc-wheel-map a.nc-spot:hover, .nc-wheel-map a.nc-spot:focus-visible {{
  box-shadow: 0 0 0 2px {ACCENT}; background: color-mix(in srgb, {ACCENT} 18%, transparent); outline: none; }}
.nc-wheel-map a.nc-spot-mirror, .nc-wheel-map a.nc-spot-pop {{ width: 2.4%; height: 2.4%; z-index: 1; }}
/* лінія аспекту натискається на всю довжину (12.12.2026: «не всі аспекти клікабельні»); точки й номери — вище */
.nc-wheel-map a.nc-wheel-open {{ position: absolute; inset: 0; border-radius: 50%; cursor: pointer; z-index: 2; }}
.nc-wheel-map a.nc-wheel-open:hover, .nc-wheel-map a.nc-wheel-open:focus-visible {{
  box-shadow: 0 0 0 3px {ACCENT}; outline: none; }}
.nc-wheel-map a.nc-spot-line {{ position: absolute; height: 10px; margin-top: -5px; transform-origin: 0 50%;
  border-radius: 5px; cursor: pointer; z-index: 1; text-decoration: none; }}
.nc-wheel-map a.nc-spot-line:hover, .nc-wheel-map a.nc-spot-line:focus-visible {{
  background: color-mix(in srgb, {ACCENT} 28%, transparent); outline: none; }}
/* опис аспекту без окремого пункту — картка просто на колі */
.nc-wheel-pop {{ display: none; position: absolute; left: 4%; right: 4%; bottom: 3%; z-index: 5; max-height: 62%;
  overflow: auto; background: {DROP}; color: {TEXT}; border: 1px solid {LINE}; border-radius: 12px;
  box-shadow: 0 10px 28px rgba(0,0,0,.18); padding: .7rem 2.2rem .75rem .95rem; font-size: .9rem; line-height: 1.5;
  text-align: left; }}
.nc-wheel-pop.nc-on {{ display: block; }}
.nc-wheel-pop .nc-pop-title {{ font-weight: 600; margin: 0 0 .35rem; color: {INK}; }}
.nc-wheel-pop p {{ margin: 0; }}
.nc-wheel-pop .nc-pop-x {{ position: absolute; top: .35rem; right: .45rem; border: 0; background: none;
  font-size: 1.25rem; line-height: 1; color: {MUTED}; cursor: pointer; padding: .2rem .35rem; }}
.nc-wheel-pop .nc-pop-x:hover {{ color: {ACCENT}; }}
/* «Назад до кола» після переходу з кола на текст (12.12.2026) */
#nc-back-wheel {{ position: fixed; left: 50%; transform: translateX(-50%); bottom: 4.6rem; z-index: 60;
  display: flex; align-items: center; gap: .1rem; background: {ACCENT}; color: #fff; border-radius: 999px;
  box-shadow: 0 6px 20px rgba(0,0,0,.22); font-size: .92rem; font-weight: 600; }}
#nc-back-wheel button {{ background: none; border: 0; color: inherit; font: inherit; cursor: pointer;
  padding: .55rem .5rem .55rem 1rem; }}
#nc-back-wheel button.nc-bw-x {{ padding: .55rem .85rem .55rem .35rem; opacity: .8; font-size: 1.05rem; }}
#nc-back-wheel button.nc-bw-x:hover {{ opacity: 1; }}
.nc-wheel-hint {{ text-align: center; font-size: .85rem; color: {MUTED}; margin: .45rem 0 0; }}
.nc-wheel img {{ width: 100%; height: auto; display: block; border-radius: 12px; background: #fbf8f2;
  box-shadow: 0 1px 2px rgba(43,47,58,.04), 0 4px 14px rgba(43,47,58,.05); }}

/* телефон: менші відступи, плитки по дві в ряд, вкладки дрібніші */
@media (max-width: 640px) {{
  [data-testid="stMainBlockContainer"] {{ padding-left: .8rem; padding-right: .8rem; }}
  h1 {{ font-size: 1.7rem !important; }}
  .nc-lead {{ font-size: 1rem; }}
  .nc-steps {{ flex-direction: column; gap: .25rem; }}
  .nc-step {{ flex: 0 0 auto; }}
  .nc-arrow {{ animation: none; transform: rotate(90deg); line-height: 1; }}   /* стрілка вниз */
  .nc-tile {{ flex: 1 1 45%; padding: .5rem .65rem; }}
  .nc-panel {{ padding: .8rem .85rem .3rem; }}
  [data-testid="stTabs"] [role="tab"] p {{ font-size: .9rem !important; }}
  [data-testid="stTabs"] [role="tab"] {{ padding: .25rem .65rem; }}
  .nc-timeline {{ padding: 10px 8px 6px; }}
}}
</style>"""

PAGE_CSS = PAGE_CSS.replace("</style>", elements_view.ELEMENTS_CSS + synastry_view.SYNASTRY_CSS
                            + "</style>")       # наочні «Баланс стихій» і «Сумісність»

# Додається лише після побудови карти: верх сторінки стає нижчим, щоб результати були на першому екрані.
COMPACT_CSS = f"""<style>
.nc-compact-title {{ font-family: 'IBM Plex Sans', system-ui, sans-serif; font-size: 1.05rem; font-weight: 600; color: {INK};
  line-height: 1.3; margin: 0; }}
[data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] {{ gap: .55rem; }}
[data-testid="stMain"] hr {{ margin: .4rem 0; }}
/* Шапка: згорнута форма «Змінити дані» — на пів екрана, поруч кнопки SVG/PDF; розгорнута — на всю ширину,
   кнопки тоді переходять у наступний рядок. */
.st-key-nc_head {{ flex-wrap: wrap; row-gap: .5rem; }}
.st-key-nc_head > div:has([data-testid="stExpander"]) {{ flex: 1 1 22rem; min-width: min(22rem, 100%);
  max-width: 50%; }}
.st-key-nc_head > div:has(details[open]) {{ flex-basis: 100%; max-width: 100%; }}
.st-key-nc_head > div:not(:has([data-testid="stExpander"])) {{ flex: 0 0 auto; }}
@media (max-width: 900px) {{
  .st-key-nc_head > div:has([data-testid="stExpander"]) {{ flex-basis: 100%; max-width: 100%; }}
}}
</style>"""

# Привітання на стартовій сторінці (до побудови карти).
WELCOME_HTML = f"""<div class="nc-welcome">
<p class="nc-lead">Натальна карта — це карта неба на момент вашого народження. Уважне та м'яке
тлумачення допоможе знайти опори, на які ви можете спиратися, зони вашого росту, а також відкриє теми,
які приносить ваш новий рік.</p></div>"""
# підказка під реченням-формою на стартовій сторінці
START_HINT = ("Час — як у документах: часовий пояс і літній час визначимо самі. Малого села немає в базі? "
              "Оберіть «Координати вручну».")



def open_tip(step):
    """Підказка посилання на крок: «Відкрити «Соляр»»; англійською — з англійськими лапками (22.12.2026)."""
    import i18n
    return f"Open “{step}”" if i18n.en() else f"Відкрити «{step}»"

def reading_guide_html(labels):
    """Вступ «Як читати цю карту» над вкладками тлумачення. labels — пронумеровані назви вкладок у порядку читання;
    групи нижче посилаються на них за номерами, тож вступ не розійдеться з вкладками."""
    def span(a, b):
        return f"{a}–{b}" if b > a else f"{a}"
    n = len(labels)
    lines = [f"<li><b>{span(1, 2)}</b> — коротко про вас: портрет карти й найсильніші акценти;</li>"]
    if n >= 4:
        lines.append(f"<li><b>{span(3, 4)}</b> — серцевина: Сонце, Місяць, асцендент і баланс стихій;</li>")
    if n >= 5:
        lines.append(f"<li><b>{span(5, n)}</b> — подробиці: кожна планета, кожна сфера життя (дім) "
                     f"і зв'язки між планетами.</li>")
    # Типово згорнуто: видно лише рядок-посилання, натискання розгортає й згортає інструкцію (звичайний <details>)
    return ('<details class="nc-guide-wrap"><summary>Як читати цю карту</summary><div class="nc-guide">'
            'Відкривайте вкладки за номерами, від загального '
            'до подробиць:<ul style="list-style:none;margin:.3rem 0 .2rem;padding:0">' + "".join(lines) + '</ul>'
            'Не намагайтеся прочитати все за раз: зупиняйтеся на тому, що відгукується. Підкреслені пунктиром '
            'слова мають пояснення: наведіть курсор або торкніться. Увесь словник — у меню сайту '
            '(☰ угорі праворуч).</div></details>')


def wheel_html(svg, small=False, spots=None, hint=None, home=None, open_step=None):
    """Колесо як картинка (data-URI): масштабується по ширині екрана, без порожнечі під собою.
    st.html вирізає вбудований SVG, а <img> — ні; стилі всередині SVG при цьому працюють.
    spots (wheel_map.spots) — прозорі точки-посилання поверх картинки: планета, номер дому, лінія аспекту
    відкривають свій текст (LINK_SCRIPT, як посилання в тексті); «line» — уся лінія аспекту, «pop» — опис
    аспекту без окремого пункту карткою на колі (WHEEL_SCRIPT). home — ключ кроку з цим колом: туди веде
    кнопка «Назад до кола» після переходу на текст. open_step — назва кроку: усе коло — одне посилання на нього
    (мале коло «Портрета» веде на «Коло й таблиці», 15.12.2026)."""
    import base64
    data = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    links, pops = [], {}
    for s in spots or ():
        name = html.escape(s["label"])
        if s.get("pop"):
            n = pops.setdefault(s["key"], (len(pops), s["pop"]))[0]
            target = f'href="#" data-nc-pop="{n}"'
            cls = "nc-pop-link"
            title = f"{name} — відкрити опис"
        else:
            target = (f'href="#" data-nc-step="{html.escape(s["step"])}" data-nc-to="{html.escape(s["key"])}"')
            cls = "nc-link"
            title = f"{name} — відкрити текст"
        if s["kind"] == "line":
            links.append(f'<a class="{cls} nc-spot-line" {target} style="left:{s["x"]:.2f}%;top:{s["y"]:.2f}%;'
                         f'width:{s["length"]:.2f}%;transform:rotate({s["angle"]:.1f}deg)" title="{title}" '
                         f'aria-label="{title}"></a>')
        else:
            links.append(f'<a class="{cls} nc-spot nc-spot-{s["kind"]}" {target} '
                         f'style="left:{s["x"]:.2f}%;top:{s["y"]:.2f}%" title="{title}" aria-label="{title}"></a>')
    cards_ = "".join(
        f'<div class="nc-wheel-pop" data-nc-pop-id="{n}" role="dialog" aria-label="{html.escape(t)}">'
        f'<button type="button" class="nc-pop-x" aria-label="Закрити">×</button>'
        f'<p class="nc-pop-title">{title_html(t)}</p><p>{html.escape(text)}</p></div>'
        for n, (t, text) in pops.values())
    note = f'<p class="nc-wheel-hint">{html.escape(hint)}</p>' if spots and hint else ""
    home_attr = f' data-nc-wheel-home="{html.escape(home)}"' if home and spots else ""
    if open_step:
        tip = html.escape(open_tip(open_step))
        links.append(f'<a class="nc-link nc-wheel-open" href="#" data-nc-step="{html.escape(open_step)}" '
                     f'title="{tip}" aria-label="{tip}"></a>')
    return (f'<div class="nc-wheel{" nc-wheel-small" if small else ""}{" nc-wheel-map" if spots or open_step else ""}"'
            f'{home_attr}>'
            f'<img src="data:image/svg+xml;base64,{data}" alt="Колесо карти">{"".join(links)}{cards_}</div>{note}')

_BADGE = re.compile(r"\s*\((найсильніший дім|сильний дім)\)\s*$")


def title_html(title, seen=None):
    """Заголовок пункту зі значками; позначка сили дому — окремою «плашкою».
    seen — якщо задано, терміни в заголовку («квадрат», «орб», «MC») теж отримують пояснення."""
    badge = _BADGE.search(title)
    core = _BADGE.sub("", title) if badge else title
    out = glyphs.decorate_html(core)
    if seen is not None:
        out = glossary.mark_html(out, seen)
    if badge:
        out += f'<span class="nc-badge">{html.escape(badge.group(1))}</span>'
    return out


STEPS_TITLE = "Що можна зробити:"
SHORT_CSS = ("<style>.nc-rest, .nc-full-only { display: none; } .nc-short-only { display: block !important; }"
             "</style>")      # «Коротко»: ховаються другорядні речення й розширені описи (доми, 29.11.2026)    # режим «Коротко»: лише клас nc-rest ховається


WAVES_START = ("Через ретроградний рух", "Because of retrograde motion", "Por su movimiento retrógrado", "À cause de son mouvement rétrograde")
# висновок основного ланцюжка транзитів і «найближче підходив» — українською, англійською й іспанською (28.12.2026:
# англійське й іспанське «Коротко» ховали «So / Por eso…» разом із причиною й дати хвиль, лишаючи «Eso es lo que…»)
CONCLUDES = ("Тому ", "Тому,", "So ", "Por eso ", "C’est pourquoi ")
FADING_START = re.compile(r"^(?:Найближче \w+ підходив|\w+ came closest on |\w+ se acercó más el |\w+ est passé au plus près le )")
FOLLOWS = ("Тож ", "У результаті ", "Тому ", "Тому,", "А ще ", "Зате ", "Саме ", "Ваш натальний ", "Ваше натальне ", "Ваша натальна ")


# Практичний крок у тексті пункту (українська, англійська, іспанська — 26.12.2026: без «In practice» / «En la práctica»
# «Коротко» англійською й іспанською ховало пораду, а українською — ні)
PRACTICAL = ("Практично", "In practice", "En la práctica", "En pratique")


def short_keep(parts, bold):
    """Що лишається в режимі «Коротко»: перше речення, виділена суть, практичний крок («Практично…» або остання
    порада); якщо цього замало для довгого абзацу — ще найзмістовніший висновок."""
    keep = {0} | set(bold)
    practical = [i for i, p in enumerate(parts) if any(m in p for m in PRACTICAL)]
    advice = [i for i, p in enumerate(parts) if i and emphasis.kind(p) == "advice"]
    if practical or advice:
        keep.add((practical or advice)[-1])
    claims = [i for i in range(1, len(parts)) if i not in keep and emphasis.kind(parts[i]) == "claim"]
    if len(parts) >= 4 and len(keep) < 3 and claims:
        keep.add(max(claims, key=lambda i: (emphasis.score(parts[i]), -i)))
    return keep


# Скільки речень виділяти жирним (регрешн 09.12.2026, прохання користувачки «зроби менше для читабельності»):
# жирне займало ~20 % тексту «Основи» й «Головного», тож переставало вказувати на головне. Тепер у пункті з кількох
# абзаців — щонайбільше BOLD_PER_ITEM речень на весь пункт (з двох абзаців — одне) і одне на абзац; в одному абзаці — друге речення лише
# в довгому (від BOLD_SECOND_FROM речень). Що саме виділити, як і раніше, вирішує emphasis.pick; «Коротко» не
# змінюється — речення, з якого зняли жирне, лишається в короткому читанні.
BOLD_PER_ITEM = 2
BOLD_SECOND_FROM = 8


def _bold_shown(parts, bold, limit):
    """Які з виділених emphasis.pick речень справді показати жирним: найзмістовніші, щонайбільше limit."""
    if limit is None:
        limit = 2 if len(parts) >= BOLD_SECOND_FROM else 1
    if len(bold) <= limit:
        return set(bold)
    best = sorted(bold, key=lambda i: (-emphasis.score(parts[i]), i))[:max(limit, 0)]
    return set(best)


def text_html(text, seen, ends=False, budget=None):
    """Абзац пункту: суть і найважливіший висновок — жирним (вибір — emphasis.pick), терміни — з підказками.
    Речення, яких немає в короткому режимі, загорнуті в <span class="nc-rest">. ends — транзити: у «Коротко»
    лишаються ще висновок «Тому…» і останнє речення, щоб блок завершувався зрозумілим поясненням."""
    parts = emphasis.sentences(text)
    bold = set(emphasis.pick(parts))
    keep = short_keep(parts, bold)
    if budget is not None:            # пункт з кількох абзаців: спільний ліміт жирного (BOLD_PER_ITEM)
        bold = _bold_shown(parts, bold, min(1, budget["left"]))
        budget["left"] -= len(bold)
    else:
        bold = _bold_shown(parts, bold, None)
    if ends:
        keep |= {len(parts) - 1}
        for i, p in enumerate(parts):
            if p.lstrip().startswith(CONCLUDES):   # разом із реченням, з якого випливає висновок
                keep |= {i, max(i - 1, 0)}
        # хвилі й основний ланцюжок («Тому…») — одна розповідь короткими реченнями: вирізати середину не можна,
        # губиться зміст; у «Коротко» ховаються додаткові обставини (окремі абзаци «full»)
        if text.startswith(WAVES_START) or any(p.lstrip().startswith(CONCLUDES) for p in parts):
            keep = set(range(len(parts)))
        for i, p in enumerate(parts):             # «Найближче Уран підходив… На практиці…» — лише разом
            if FADING_START.match(p.lstrip()):
                keep |= set(range(i, len(parts)))
    for i in range(len(parts) - 1, 0, -1):        # «Тож…» без попереднього речення не має причини
        if i in keep and parts[i].lstrip().startswith(FOLLOWS):
            keep.add(i - 1)
    out = []
    for n, part in enumerate(parts):
        if n in bold:
            lead = part[:len(part) - len(part.lstrip())]       # пробіл перед реченням — поза виділенням
            out.append(f'{lead}<span class="nc-gist">{glossary.mark(part.lstrip(), seen)}</span>')
        elif n in keep:
            out.append(glossary.mark(part, seen))
        else:
            out.append(f'<span class="nc-rest">{glossary.mark(part, seen)}</span>')
    return "".join(out)


def anchor(name):
    """Сталий латинський id для якоря в PDF (ключі й назви кроків бувають кирилицею)."""
    import hashlib
    return "nc-" + hashlib.sha1(name.encode("utf-8")).hexdigest()[:10]


def step_anchor(step):
    return anchor("step:" + step)


def _phrase_re(text):
    """Фраза в уже готовому HTML: між її літерами можуть стояти теги (підсвітка термінів, жирне)."""
    quoted = html.escape(text, quote=False)
    return re.compile("(?:<[^>]+>)*".join(re.escape(ch) for ch in quoted))


def links_html(text, links, pdf=False):
    """Посилання на інший крок (02.12.2026, прохання користувачки «усюди, де є посилання, зроби посилання»).
    links: [{"text": «Назва» як у тексті, "step": назва кроку, "key": data-nc-key пункту або None}].
    У застосунку клік відкриває крок і підсвічує пункт (LINK_SCRIPT), у PDF — внутрішній перехід до пункту
    (або до розділу, якщо пункту в PDF немає: data-fallback, див. report.fix_links)."""
    for link in links or ():
        found = _phrase_re(link["text"]).search(text)
        if not found:
            continue
        step, key = link["step"], link.get("key")
        if pdf:
            target = anchor(key) if key else step_anchor(step)
            tag = f'<a class="nc-link" href="#{target}" data-fallback="#{step_anchor(step)}">'
        else:
            to = f' data-nc-to="{html.escape(key)}"' if key else ""
            tag = (f'<a class="nc-link" href="#" data-nc-step="{html.escape(step)}"{to} '
                   f'title="{html.escape(open_tip(step))}">')
        text = text[:found.start()] + tag + found.group(0) + "</a>" + text[found.end():]
    return text


def item_html(item, first=False, seen=None, star=None):
    """seen — терміни, уже підсвічені вище в цьому розділі (кожен підсвічується один раз).
    star — (ідентифікатор пункту, чи він в обраному): зірочка «Обраного» в куті пункту (06.12.2026)."""
    seen = set() if seen is None else seen
    out = links_html(_item_html(item, first, seen), item.get("links"))
    return star_html(out, *star) if star else out


STAR_ADD, STAR_REMOVE = "Додати до обраного", "Прибрати з обраного"     # app.py бере тексти з texts_search


def star_html(item_out, uid, on):
    """Пункт отримує data-nc-id (за ним пошук і обране знаходять і підсвічують пункт) і зірочку в правому куті.
    Клік — STAR_SCRIPT натискає приховану кнопку nc_favbtns з тим самим ідентифікатором. Зірочка малюється CSS
    (без тексту в HTML), тож не входить у час читання."""
    label = STAR_REMOVE if on else STAR_ADD
    star = (f'<a class="nc-fav-star{" nc-fav-on" if on else ""}" href="#" role="button" data-nc-fav="{uid}" '
            f'aria-pressed="{"true" if on else "false"}" aria-label="{label}" title="{label}"></a>')
    end = item_out.index(">")
    return item_out[:end] + f' data-nc-id="{uid}"' + item_out[end:end + 1] + star + item_out[end + 1:]


def _item_html(item, first, seen):
    import i18n
    colon = "\u00a0:" if i18n.fr() else ":"          # французькою двокрапка — після нерозривного пробілу (02.01.2027)
    classes = "nc-item" + (" nc-first" if first else "") + (" nc-strong" if item.get("level") == "strong" else "")
    key = f' data-nc-key="{html.escape(item["key"])}"' if item.get("key") else ""
    parts = [f'<div class="{classes}"{key}>']
    if item["title"]:
        parts.append(f'<div class="nc-title">{title_html(item["title"], seen)}</div>')
    if item.get("position") and item.get("meaning"):       # транзит: положення й тлумачення — двома абзацами
        parts.append(f'<div class="nc-position">{glossary.mark(item["position"], seen)}</div>')
        if item.get("meaning_parts"):                      # транзит кількома абзацами (30.11.2026)
            modes = item.get("part_modes") or [""] * len(item["meaning_parts"])      # «full» — лише «Повністю»
            budget = {"left": BOLD_PER_ITEM}
            parts += [f'<div class="nc-text nc-para{" nc-" + m + "-only" if m else ""}">'
                      f'{text_html(p, seen, ends=True, budget=budget if m != "short" else {"left": 1})}</div>'
                      for p, m in zip(item["meaning_parts"], modes)]
        else:
            parts.append(f'<div class="nc-text">{text_html(item["meaning"], seen)}</div>')
    elif item.get("paragraphs"):                         # «Головне» (27.11.2026): кілька абзаців
        modes = item.get("para_modes") or [""] * len(item["paragraphs"])   # «full» / «short» — лише в одному режимі
        whole = item.get("whole", False)               # мінорні аспекти: ланцюжок «… Тому…» у «Коротко» не ріжеться
        budget = {"left": BOLD_PER_ITEM if len(item["paragraphs"]) > 2 else 1}
        parts += [f'<div class="nc-text nc-para{" nc-" + m + "-only" if m else ""}">'
                  f'{text_html(p, seen, ends=whole, budget=budget if m != "short" else {"left": 1})}</div>'
                  for p, m in zip(item["paragraphs"], modes)]
    else:
        parts.append(f'<div class="nc-text">{text_html(item["text"], seen)}</div>')
    if item.get("image"):
        # англійський образ — малюнок за українським підписом з тим самим ключем (en_big3, «image_key»)
        picture = emblems.img(emblems.picture_for(item.get("image_key") or item["image"]), 34, "nc-image-pic",
                             alt="" if item.get("image_key") else None)      # підпис поруч — опис не потрібен
        # підпис мовою пункту (іспанською — «Imagen», 26.12.2026)
        label = item.get("image_label") or ("Image" if item.get("image_key") else "Образ")
        parts.append(f'<div class="nc-image">{picture}<span>{label}{colon} {html.escape(item["image"])}</span></div>')
    if item.get("steps"):                                # «Що можна зробити:» — окремим блоком, видно і в «Коротко»
        # порожній підпис — порада того самого джерела, що й попередня (англійське тлумачення, 21.12.2026)
        rows = "".join(f'<li>{f"<b>{html.escape(k)}{colon}</b> " if k else ""}{glossary.mark(v, seen)}</li>'
                       for k, v in item["steps"])
        parts.append(f'<div class="nc-steps"><div class="nc-steps-title">{html.escape(STEPS_TITLE)}</div>'
                     f'<ul>{rows}</ul></div>')
    if item.get("why"):                                  # «Чому так?» — з яких даних пункт (06.12.2026)
        parts.append(why_html(item["why"]))
    parts.append("</div>")
    return "".join(parts)


def why_html(lines):
    """Згорнуте «Чому так?»: дані бібліотеки зі значками планет і знаків, правило — окремим рядком наприкінці.
    Звичайний <details>: працює без скриптів і на телефоні."""
    facts = [l for l in lines if not l.startswith(W.RULE)]
    rules = [l[len(W.RULE):] for l in lines if l.startswith(W.RULE)]
    rows = "".join(f"<li>{glyphs.decorate_html(l)}</li>" for l in facts)
    rule = "".join(f'<div class="nc-why-rule"><b>Правило:</b> {html.escape(r)}</div>' for r in rules)
    return (f'<details class="nc-why"><summary>{html.escape(W.TITLE)}</summary>'
            f'<div class="nc-why-body"><ul>{rows}</ul>{rule}<div class="nc-why-note">{html.escape(W.NOTE)}</div>'
            f'</div></details>')


TOC_LABEL = "У цьому кроці"       # app.py бере тексти з texts_forecasts
TOC_MIN = 3


def _toc_mark(item_out, n):
    """Позначка пункту для змісту кроку: data-nc-toc у першому тегу пункту."""
    end = item_out.index(">")
    return item_out[:end] + f' data-nc-toc="{n}"' + item_out[end:]


def toc_html(titles, label=None):
    """Зміст угорі довгого кроку (10.12.2026, пункт 9 аналізу зручності): назви пунктів; клік — TOC_SCRIPT гортає
    до пункту (і розгортає «Показати всі»). Звичайний <details>: на телефоні його легко згорнути."""
    rows = "".join(f'<li><a href="#" class="nc-toc-link" data-nc-toc-go="{n}">'
                   f'{html.escape(glyphs.plain(t) if t else "")}</a></li>' for n, t in titles)
    return (f'<details class="nc-toc" open><summary>{html.escape(label or TOC_LABEL)} · {len(titles)}</summary>'
            f'<ol>{rows}</ol></details>')


def section_body_html(section, stars=None, toc=False, toc_label=None):
    """Розділ: вступ і пункти. Якщо задано show_first — спершу лише стільки найважливіших пунктів,
    решта ховається під «Показати всі» (звичайний <details>: працює без скриптів і на телефоні).
    stars — ідентифікатори пунктів в «Обраному» (set): тоді кожен пункт має зірочку; None — без зірочок.
    toc — зміст угорі (лише на сторінці кроку, від TOC_MIN пунктів; у PDF і в часі читання його немає)."""
    if section.get("locked"):                  # безкоштовна версія: замість тексту — що є в повному звіті
        return "".join(locked_html(i["title"], i["text"]) for i in section["items"])
    if toc:
        titles = [(n, i["title"]) for n, i in enumerate(section["items"]) if i.get("title")]
        minor = section.get("minor")
        if minor:
            titles.append(("minor", minor["title"]))
        if len(titles) >= TOC_MIN:
            body = section_body_html(section, stars=stars)
            return toc_html(titles, toc_label) + _toc_items(body)
    return _section_body(section, stars)


def _toc_items(body):
    """Нумерує пункти розділу (у тому самому порядку, що й section['items']) і підрозділ мінорних аспектів."""
    out, n, pos = [], 0, 0
    for m in re.finditer(r'<div class="nc-item[" ]', body):
        out.append(body[pos:m.start()])
        piece = body[m.start():]
        out.append(_toc_mark(piece[:piece.index(">") + 1], n))
        pos = m.start() + piece.index(">") + 1
        n += 1
    out.append(body[pos:])
    joined = "".join(out)
    return joined.replace('<div class="nc-minor">', '<div class="nc-minor" data-nc-toc="minor">', 1)


def _section_body(section, stars=None):
    intro = f'<p class="nc-intro">{html.escape(section["intro"])}</p>' if section["intro"] else ""
    more_html = locked_html("", section["locked_more"]) if section.get("locked_more") else ""
    if section.get("balance"):                 # «Баланс стихій»: картки й смужки перед текстом
        intro += elements_view.elements_html(section["balance"])
    if section.get("view"):                    # «Сумісність»: шкала, сітка зв'язків, коло домів, композит
        intro += synastry_view.render(section["view"])
    seen = set()
    uids = (favorites.section_uids(section["title"], section["items"]) if stars is not None
            else [None] * len(section["items"]))
    items = [item_html(item, first=(n == 0), seen=seen, star=_star(uid, stars))
             for n, (item, uid) in enumerate(zip(section["items"], uids))]
    minor = (minor_html(section["minor"], seen, stars=stars, parent=section["title"]) if section.get("minor")
             else "")
    shown = section.get("show_first") or len(items)
    if len(items) <= shown + 1:                 # ховати один-єдиний пункт немає сенсу
        return intro + "".join(items) + more_html + minor
    more = len(items) - shown
    return (intro + "".join(items[:shown])
            + f'<details class="nc-more"><summary><span class="nc-more-open">Показати всі пункти '
              f'(ще {more})</span><span class="nc-more-close">Згорнути</span></summary>'
            + "".join(items[shown:]) + "</details>" + more_html + minor)


def _star(uid, stars):
    return None if stars is None else (uid, uid in stars)


def minor_html(minor, seen, stars=None, parent=""):
    """Підрозділ «Квінтилі й напівсекстилі» — після всіх основних аспектів, кнопка «Показати всі» його не ховає."""
    intro = f'<p class="nc-intro">{html.escape(minor["intro"])}</p>' if minor.get("intro") else ""
    uids = (favorites.section_uids(f'{parent} / {minor["title"]}', minor["items"]) if stars is not None
            else [None] * len(minor["items"]))
    items = "".join(item_html(item, first=(n == 0), seen=seen, star=_star(uid, stars))
                    for n, (item, uid) in enumerate(zip(minor["items"], uids)))
    more = locked_html("", minor["locked_more"]) if minor.get("locked_more") else ""
    return (f'<div class="nc-minor"><h3 class="nc-subhead">{html.escape(minor["title"])}</h3>'
            f'{intro}{items}{more}</div>')


def locked_html(head, text):
    """Картка «у повному звіті»: замочок, заголовок і опис того, що там є."""
    title = f'<div class="nc-locked-head">🔒 {html.escape(head)}</div>' if head else ""
    icon = "" if head else "🔒 "
    return f'<div class="nc-locked">{title}<div class="nc-locked-text">{icon}{html.escape(text)}</div></div>'


def chart_line(meta):
    """Рядок над вкладками: чия карта, коли й де народжена."""
    e = html.escape
    return (f'<div class="nc-chartline"><b>{e(meta["name"])}</b> · {e(meta["date_text"])}, {e(meta["time_text"])}'
            f' · {e(meta["place"])} · <span class="nc-muted">доми: {e(meta["house_system"])}</span></div>')


# Підказки до термінів на телефоні: торкання слова відкриває пояснення, торкання деінде — закриває.
# (На комп'ютері пояснення з'являється й так, при наведенні курсора.)
TERM_SCRIPT = """<script>
if (!window.__ncTerms) {
  window.__ncTerms = true;
  // пояснення не має виходити за правий край екрана: зсуваємо його ліворуч на стільки, скільки бракує
  var place = function (term) {
    var vw = document.documentElement.clientWidth, width = Math.min(300, vw * 0.75);
    var over = term.getBoundingClientRect().left + width + 12 - vw;
    term.style.setProperty('--tip-left', (over > 0 ? -over : 0) + 'px');
  };
  document.addEventListener('mouseover', function (e) {
    var term = e.target.closest && e.target.closest('.nc-term');
    if (term) place(term);
  });
  document.addEventListener('click', function (e) {
    var term = e.target.closest('.nc-term');
    document.querySelectorAll('.nc-term.nc-open').forEach(function (t) { if (t !== term) t.classList.remove('nc-open'); });
    if (term) { place(term); term.classList.toggle('nc-open'); }
  });
}
</script>"""


# Календар вибору дати українською (26.11.2026): Streamlit задає календарю англійську мову сам, налаштування
# для цього немає — тож назви місяців (заголовок і список) і днів тижня перекладаються на сторінці. Дні тижня —
# за самими датами (aria-label «Monday, 1 January 1990»), а не за порядком колонок. Без HTML-тегів у тексті
# скрипта: такий скрипт Streamlit не запускає (див. «Тема без стрибків»).
CAL_MONTHS = ["Січень", "Лютий", "Березень", "Квітень", "Травень", "Червень", "Липень", "Серпень", "Вересень",
              "Жовтень", "Листопад", "Грудень"]
CAL_DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Нд"]
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
             "November", "December"]
EN_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
ES_CAL_MONTHS = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre",
                 "Noviembre", "Diciembre"]
ES_CAL_DAYS = ["Lu", "Ma", "Mi", "Ju", "Vi", "Sá", "Do"]
FR_CAL_MONTHS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre",
                 "Novembre", "Décembre"]
FR_CAL_DAYS = ["Lu", "Ma", "Me", "Je", "Ve", "Sa", "Di"]


def cal_script(month_names, day_names):
    """Календар вибору дати мовою сторінки: українською (CAL_SCRIPT) чи іспанською (CAL_SCRIPT_ES, 26.12.2026)."""
    return CAL_TEMPLATE % tuple(json.dumps(x, ensure_ascii=False) for x in (EN_MONTHS, month_names, EN_DAYS, day_names))


CAL_TEMPLATE = """<script>
if (!window.__ncCal) {
  window.__ncCal = true;
  var months = {}, days = {}, EN_M = %s, UK_M = %s, EN_D = %s, UK_D = %s;
  EN_M.forEach(function (m, i) { months[m] = UK_M[i]; });
  EN_D.forEach(function (d, i) { days[d] = UK_D[i]; });
  var fixText = function (root) {
    var walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), node;
    while ((node = walk.nextNode())) {
      var t = node.nodeValue.trim();
      if (months[t]) node.nodeValue = node.nodeValue.replace(t, months[t]);
    }
  };
  var translate = function () {
    document.querySelectorAll('[data-testid="stDateInputCalendar"]').forEach(function (cal) {
      fixText(cal.querySelector('header') || cal);
      var heads = cal.querySelectorAll('thead th');
      cal.querySelectorAll('tbody tr').forEach(function (row) {
        row.querySelectorAll('td').forEach(function (cell, i) {
          var b = cell.querySelector('[aria-label]'), th = heads[i];
          if (!b || !th) return;
          var uk = days[b.getAttribute('aria-label').split(',')[0]];
          if (uk && th.textContent !== uk) th.textContent = uk;
        });
      });
    });
    document.querySelectorAll('[role="listbox"]').forEach(function (list) {
      if (list.querySelector('[role="option"]') && months[(list.querySelector('[role="option"]').textContent || '').trim()]
          || list.getAttribute('data-nc-cal')) {
        list.setAttribute('data-nc-cal', '1');
        fixText(list);
      }
    });
  };
  new MutationObserver(translate).observe(document.body, {childList: true, subtree: true, characterData: true});
}
</script>"""
CAL_SCRIPT = cal_script(CAL_MONTHS, CAL_DAYS)
CAL_SCRIPT_ES = cal_script(ES_CAL_MONTHS, ES_CAL_DAYS)
CAL_SCRIPT_FR = cal_script(FR_CAL_MONTHS, FR_CAL_DAYS)


# Роки в календарях — день народження, транзити, соляр (01.12.2026): Streamlit (React Aria) показує лише 20 років навколо обраного
# й налаштування для цього не має. Тому замість його списку — власна сітка всіх років (за десятиліттями).
# Вибраний рік передається календарю через його ж прихований <select>: кроками до 10 років, бо далі в списку
# немає (1990 → 1850 — 14 кроків, ≈0,3 с). Якщо цього <select> немає (інша версія Streamlit), клік не
# перехоплюється й працює звичайний список. Лише поля з переліку (app.CAL_YEARS). Без HTML-тегів у тексті скрипта.
YEARS_SCRIPT = """<script>
if (!window.__ncYears) {
  window.__ncYears = true;
  var YEARS = %s, CAL = '[data-testid="stDateInputCalendar"]';
  var yearBtn = function (cal) { return cal.querySelector('button[aria-label="year"]'); };
  var yearSel = function (cal) { var b = yearBtn(cal); return b && b.parentElement.querySelector('select'); };
  var limits = function (cal) {                    // [перший, останній рік] поля, чий календар відкрито
    var key = Object.keys(YEARS).filter(function (k) {
      return document.querySelector('.st-key-' + k + ' [aria-controls="' + cal.id + '"]');
    })[0];
    return key ? YEARS[key] : null;
  };
  var target = function (e) {
    var b = e.target.closest && e.target.closest('button[aria-label="year"]'), cal = b && b.closest(CAL);
    if (!cal || !yearSel(cal)) return null;
    return limits(cal) ? cal : null;
  };
  var shut = function (cal, focus) {
    var p = cal.querySelector('.nc-years'), b = yearBtn(cal);
    if (p) p.remove();
    if (focus && b) b.focus();
  };
  var go = async function (cal, year) {
    for (var step = 0; step !== 40 && cal.isConnected; step++) {
      var now = parseInt(yearBtn(cal).textContent, 10), sel = yearSel(cal), best = null;
      if (now === year || !sel) break;
      Array.prototype.forEach.call(sel.options, function (o) {
        var y = parseInt(o.text, 10);
        if (y && (!best || Math.abs(y - year) < Math.abs(best.year - year))) best = {year: y, value: o.value};
      });
      if (!best || best.year === now) break;
      Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value').set.call(sel, best.value);
      sel.dispatchEvent(new Event('change', {bubbles: true}));
      for (var wait = 0; wait !== 100 && cal.isConnected
           && parseInt(yearBtn(cal).textContent, 10) !== best.year; wait++) {
        await new Promise(function (done) { setTimeout(done, 10); });
      }
    }
    if (cal.isConnected) shut(cal, true);
  };
  var show = function (cal) {
    if (cal.querySelector('.nc-years')) { shut(cal, true); return; }
    var span = limits(cal), now = parseInt(yearBtn(cal).textContent, 10), box = document.createElement('div'), row = null, cur = null;
    box.className = 'nc-years';
    box.setAttribute('role', 'listbox');
    box.setAttribute('aria-label', 'Рік');
    box.style.top = cal.querySelector('header').getBoundingClientRect().bottom
      - cal.getBoundingClientRect().top + 'px';
    for (var y = span[0]; y !== span[1] + 1; y++) {
      if (!row || y %% 10 === 0) {
        var head = document.createElement('div');
        head.className = 'nc-years-head';
        head.textContent = (y - y %% 10) + '-ті';
        row = document.createElement('div');
        row.className = 'nc-years-row';
        box.append(head, row);
      }
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = y;
      b.setAttribute('role', 'option');
      b.setAttribute('aria-selected', y === now ? 'true' : 'false');
      b.tabIndex = -1;
      if (y === now) cur = b;
      row.append(b);
    }
    box.addEventListener('click', function (e) {
      var pick = e.target.closest('button');
      if (!pick || box.classList.contains('nc-busy')) return;
      box.classList.add('nc-busy');
      go(cal, parseInt(pick.textContent, 10));
    });
    cal.append(box);
    if (cur) {
      box.scrollTop = cur.offsetTop - box.clientHeight / 2 + cur.offsetHeight / 2;
      cur.focus({preventScroll: true});
    }
  };
  // клавіші в сітці років — раніше за Streamlit, інакше Escape закриває весь календар
  window.addEventListener('keydown', function (e) {
    var box = e.target.closest && e.target.closest('.nc-years');
    if (!box) return;
    var move = {ArrowLeft: -1, ArrowRight: 1, ArrowUp: -5, ArrowDown: 5, PageUp: -10, PageDown: 10}[e.key];
    var all = Array.prototype.slice.call(box.querySelectorAll('button')), at = all.indexOf(document.activeElement);
    e.stopImmediatePropagation();
    if (e.key === 'Escape' || e.key === 'Tab') { e.preventDefault(); shut(box.closest(CAL), true); return; }
    if (e.key === 'Home') at = 0; else if (e.key === 'End') at = all.length - 1;
    else if (move) at = Math.max(0, Math.min(all.length - 1, at + move)); else return;
    e.preventDefault();
    all[at].focus();
  }, true);
  ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click', 'keydown', 'keyup'].forEach(function (type) {
    window.addEventListener(type, function (e) {
      var key = type.indexOf('key') === 0, cal = target(e);
      if (!cal) {                                  // натиснули в іншому місці календаря — роки закриваються
        var other = type === 'pointerdown' && e.target.closest && e.target.closest(CAL);
        if (other && !e.target.closest('.nc-years')) shut(other, false);
        return;
      }
      if (key && ['Enter', ' ', 'ArrowDown', 'ArrowUp'].indexOf(e.key) === -1) return;
      e.preventDefault();
      e.stopImmediatePropagation();
      if (type === 'click' || type === 'keydown') show(cal);
    }, true);
  });
}
</script>"""

# Тло — непрозоре var('drop') (17.12.2026, баг з картинки користувачки): var('page') «скло» з 11.12.2026 робить
# напівпрозорим (site_theme.GLASS), і крізь сітку років просвічували числа днів календаря.
YEARS_CSS = f"""<style>
.nc-years {{ position: absolute; left: 0; right: 0; bottom: 0; z-index: 3; overflow-y: auto;
  overscroll-behavior: contain; padding: 0 .5rem .5rem; background: {var('drop')}; border-radius: 0 0 12px 12px; }}
.nc-years.nc-busy {{ opacity: .55; cursor: progress; }}
.nc-years-head {{ position: sticky; top: 0; padding: .35rem .2rem .2rem; background: {var('drop')};
  font-family: {MONO}; font-size: .68rem; letter-spacing: .08em; color: {MUTED}; }}
.nc-years-row {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 2px; }}
.nc-years button {{ min-height: 2rem; padding: 0; border: 0; border-radius: 8px; background: none; color: {INK};
  font: inherit; font-size: .8rem; cursor: pointer; }}
.nc-years button:hover {{ background: {SOFT}; }}
.nc-years button:focus-visible {{ outline: 2px solid {ACCENT}; outline-offset: -2px; }}
.nc-years button[aria-selected="true"] {{ background: {var('on')}; color: {var('on-text')}; }}
</style>"""


# Вставлення дати й часу (18.12.2026, регрешн): поле дати Streamlit складається з окремих частин (день, місяць, рік;
# година, хвилина), і вставлене «15.03.1990» цілком потрапляло в «день». Скрипт ловить вставлення в такому полі,
# розбирає текст (15.03.1990, 15/03/1990, 15-3-1990, 1990-03-15, 15031990, 14:30) і вводить цифри в кожну частину
# по одній — так само, як людина з клавіатури. Рік із двох цифр — 19xx або 20xx (не пізніше поточного року).
# Без скриптів (або коли текст не схожий на дату) — звичайне вставлення.
PASTE_SCRIPT = """<script>
if (!window.__ncPaste) {
  window.__ncPaste = true;
  var LEN = { day: 2, month: 2, year: 4, hour: 2, minute: 2, second: 2 };
  function parts(text, types) {
    var nums = (text.match(/\\d+/g) || []);
    if (nums.length === 1 && nums[0].length > 2) {           // 15031990 або 1430: ріжемо за довжинами частин
      var s = nums[0], out = [];
      for (var i = 0; i < types.length && s; i++) {
        var n = LEN[types[i]] || 2;
        if (types[i] === 'year' && s.length === 2) n = 2;
        out.push(s.slice(0, n)); s = s.slice(n);
      }
      nums = out;
    }
    if (nums.length < types.length) return null;
    nums = nums.slice(0, types.length);
    var y = types.indexOf('year');
    if (y > 0 && nums[0].length === 4) {                      // 1990-03-15: рік — місяць — день
      var iso = { year: nums[0], month: nums[1], day: nums[2] };
      nums = types.map(function (t) { return iso[t]; });
    }
    if (y >= 0 && nums[y].length === 2) {
      var now = new Date().getFullYear() % 100;
      nums[y] = (+nums[y] > now ? '19' : '20') + nums[y];
    }
    return nums.map(function (v, i) {
      var n = LEN[types[i]] || 2;
      while (v.length < n) v = '0' + v;
      return v;
    });
  }
  // по одній цифрі з паузою: поле оновлюється після кожної, інакше наступна частина затирає попередню
  function typeAll(segs, vals) {
    var steps = [];
    segs.forEach(function (s, i) { vals[i].split('').forEach(function (d) { steps.push([s, d]); }); });
    (function next(k) {
      if (k >= steps.length) return;
      var seg = steps[k][0];
      if (document.activeElement !== seg) seg.focus();
      seg.dispatchEvent(new InputEvent('beforeinput', { data: steps[k][1], inputType: 'insertText', bubbles: true, cancelable: true }));
      setTimeout(function () { next(k + 1); }, 25);
    })(0);
  }
  document.addEventListener('paste', function (e) {
    var seg = e.target.closest && e.target.closest('[role="spinbutton"][data-type]');
    var group = seg && seg.closest('[role="group"]');
    if (!group || !group.closest('[data-testid="stDateInput"], [data-testid="stTimeInput"]')) return;
    var segs = Array.prototype.slice.call(group.querySelectorAll('[role="spinbutton"][data-type]'));
    var types = segs.map(function (s) { return s.getAttribute('data-type'); });
    if (types.indexOf('dayPeriod') >= 0) return;
    var text = (e.clipboardData || window.clipboardData).getData('text') || '';
    var vals = parts(text, types);
    if (!vals) return;
    e.preventDefault();
    e.stopPropagation();
    typeAll(segs, vals);
  }, true);
}
</script>"""


# Очікування з оцінкою часу (18.12.2026, прохання користувачки: «поки зроби, щоб показувати, скільки лишилося»).
# Під час розрахунку сервер зайнятий і нічого не надсилає, тож відлік і смужка — лише CSS у браузері: смужка
# наповнюється за очікуваний час (до 92 %, щоб не «завершитися» раніше розрахунку), число зменшується щосекунди
# (стовпчик чисел N…1 зсувається на рядок раз на секунду; @property не годиться — Streamlit вирізає з <style>
# правило з «<integer>», бо схоже на тег). Коли час
# минув, а розрахунок триває, замість числа — «ще трохи…». Очікуваний час — скільки цей самий розрахунок тривав
# минулого разу (app.waiting). «Зменшити рух» — без анімації смужки, відлік лишається.
WAIT_CSS = f"""<style>
@keyframes ncWaitBar {{ from {{ width: 3%; }} to {{ width: 92%; }} }}
@keyframes ncWaitCount {{ from {{ transform: translateY(0); }} to {{ transform: translateY(calc(-1.25em * var(--nc-n))); }} }}
@keyframes ncWaitShow {{ to {{ visibility: visible; }} }}
@keyframes ncWaitHide {{ to {{ visibility: hidden; position: absolute; }} }}
.nc-wait {{ margin: .6rem 0 1rem; padding: .9rem 1.1rem; border: 1px solid {var('line')}; border-radius: 14px;
  background: {var('drop')}; color: {var('ink')}; font-size: .95rem; }}
.nc-wait-row {{ display: flex; justify-content: space-between; gap: .8rem; flex-wrap: wrap; }}
.nc-wait-left {{ color: {var('muted')}; font-variant-numeric: tabular-nums; white-space: nowrap; }}
.nc-wait-num {{ display: inline-block; height: 1.25em; line-height: 1.25em; overflow: hidden; vertical-align: bottom; }}
.nc-wait-strip {{ display: block; animation: ncWaitCount var(--nc-sec) steps(var(--nc-n), end) forwards; }}
.nc-wait-strip b {{ display: block; height: 1.25em; font-weight: inherit; text-align: right; }}
.nc-wait-num-wrap {{ animation: ncWaitHide 0s linear var(--nc-sec) forwards; }}
.nc-wait-more {{ visibility: hidden; animation: ncWaitShow 0s linear var(--nc-sec) forwards; }}
.nc-wait-track {{ margin-top: .55rem; height: 6px; border-radius: 99px; background: {var('soft2')}; overflow: hidden; }}
.nc-wait-bar {{ height: 100%; width: 3%; border-radius: 99px; background: {var('accent')};
  animation: ncWaitBar var(--nc-sec) cubic-bezier(.3,.6,.4,1) forwards; }}
@media (prefers-reduced-motion: reduce) {{ .nc-wait-bar {{ animation: none; width: 40%; }} }}
</style>"""


def wait_html(text, seconds):
    """Смужка очікування: текст, «лишилося ≈ N с» і смужка на очікуваний час."""
    sec = min(90, max(1, int(round(seconds))))
    strip = "".join(f"<b>{n}</b>" for n in range(sec, 0, -1))
    return (WAIT_CSS + f'<div class="nc-wait" role="status" style="--nc-sec: {sec}s; --nc-n: {sec};">'
            f'<div class="nc-wait-row"><span>{html.escape(text)}</span>'
            f'<span class="nc-wait-left" aria-hidden="true"><span class="nc-wait-num-wrap">лишилося ≈ '
            f'<span class="nc-wait-num"><span class="nc-wait-strip">{strip}</span></span>&nbsp;с</span>'
            f'<span class="nc-wait-more">ще трохи…</span></span></div>'
            f'<div class="nc-wait-track"><div class="nc-wait-bar"></div></div></div>')


def years_script(fields):
    """Сітка років у календарях. fields: ключ поля дати → (перший рік, останній рік)."""
    return YEARS_SCRIPT % json.dumps(fields)


# Клік на плитку відкриває вкладку з назвою з data-nc-tab: шукаємо видиму вкладку з таким текстом і «натискаємо»
# її (вкладки Streamlit розуміють програмний клік). Обробник ставиться один раз на всю сторінку.
TILE_SCRIPT = """<script>
if (!window.__ncTiles) {
  window.__ncTiles = true;
  // плитка підсумку веде на підрозділ: вкладку на сторінці або (з 25.11.2026) пункт маршруту в лівій панелі
  document.addEventListener('click', function (e) {
    var tile = e.target.closest('[data-nc-tab]');
    if (!tile) return;
    var name = tile.getAttribute('data-nc-tab');
    // у вузькому вигляді й на телефоні кнопки кроків сховано за списком, але натискати їх можна
    var all = Array.prototype.slice.call(document.querySelectorAll('[role="tab"], .st-key-nc_route button'));
    var target = all.filter(function (t) { return (t.offsetParent !== null || t.closest('.st-key-nc_route')) && t.innerText.trim() === name; })[0];
    if (target) { target.click(); }
  });
}
</script>"""


def glance_html(pairs, targets=None):
    """Короткий підсумок угорі вкладки — ряд плиток «підпис / значення».
    targets: підпис плитки → назва вкладки, яку відкриває клік на плитку."""
    targets = targets or {}
    tiles = []
    for label, value in pairs:
        tab = targets.get(label)
        attrs = (f' data-nc-tab="{html.escape(tab)}" role="button" tabindex="0" title="{html.escape(open_tip(tab))}"'
                 if tab else "")
        tiles.append(f'<div class="nc-tile{" nc-tile-link" if tab else ""}"{attrs}>'
                     f'<div class="nc-tile-label">{html.escape(label)}</div>'
                     f'<div class="nc-tile-value">{glyphs.decorate_html(value)}</div></div>')
    return f'<div class="nc-glance">{"".join(tiles)}</div>' + (TILE_SCRIPT if targets else "")


# Клік по смузі таймлайну: у сторінці застосунку (рамка з нею одного походження) відкриваємо вкладку зі списком
# транзитів, прокручуємо до пункту з тим самим ключем і коротко його підсвічуємо.
TIMELINE_SCRIPT = """<script>
document.querySelectorAll('.bar[data-key]').forEach(function (bar) {
  bar.addEventListener('click', function () {
    var doc = window.parent.document, key = bar.getAttribute('data-key'), name = bar.getAttribute('data-tab');
    // розділ зі списком — вкладка або (з 25.11.2026) пункт маршруту в лівій панелі; список з'являється не одразу,
    // тож шукаємо потрібний пункт кілька секунд
    // 15.12.2026: підкроки транзитів об'єднано, і пункт маршруту схований у згорнутому розділі — тому ще й
    // приховані кнопки переходу nc_jump (там є і старі назви, і «Небо на обрану дату»)
    var tab = Array.prototype.find.call(doc.querySelectorAll('[role="tab"], .st-key-nc_route button, .st-key-nc_jump button'), function (t) {
      return (t.offsetParent !== null || t.closest('.st-key-nc_route') || t.closest('.st-key-nc_jump')) && t.innerText.trim() === name;
    });
    try { window.parent.sessionStorage.setItem('ncFlashKey', key); } catch (e) {}
    if (tab) tab.click();
    var tries = 0;
    var seek = setInterval(function () {
      tries += 1;
      var ready = Array.prototype.some.call(doc.querySelectorAll('[data-nc-key]'), function (el) {
        return el.getAttribute('data-nc-key') === key;
      });
      if (!ready && tries < 30) return;
      clearInterval(seek);
      var items = Array.prototype.filter.call(doc.querySelectorAll('[data-nc-key]'), function (el) {
        return el.getAttribute('data-nc-key') === key;
      });
      var item = items.find(function (el) { return el.offsetParent !== null; }) || items[0];
      if (!item) return;
      item.scrollIntoView({behavior: 'smooth', block: item.offsetHeight > window.parent.innerHeight * .6 ? 'start' : 'center'});
      // підсвічується лише щойно обраний: з попередніх позначку знімаємо (інакше прихована вкладка, відкриваючись,
      // знову програє їхню анімацію), а з цього — щойно підсвітка згасне
      doc.querySelectorAll('.nc-flash').forEach(function (el) { el.classList.remove('nc-flash'); });
      void item.offsetWidth;
      item.classList.add('nc-flash');
      item.addEventListener('animationend', function done(e) {
        if (e.animationName !== 'ncFlash') return;
        item.classList.remove('nc-flash');
        item.removeEventListener('animationend', done);
      });
    }, 200);
  });
});
</script>"""


def timeline_frame(title, svg, dark=False):
    """Окрема сторінка для рамки (st.iframe): st.html вирізає SVG, а в рамці працюють і малюнок, і підказки.
    dark — темна тема сайту (рамка — окрема сторінка, тож кольори теми передаються сюди окремо).
    Повертає (html, висота рамки в пікселях) або (None, 0), якщо малювати нічого."""
    if not svg:
        return None, 0
    svg_height = float(re.search(r'viewBox="0 0 [\d.]+ ([\d.]+)"', svg).group(1))
    page = (f"<!doctype html><html><head><meta charset='utf-8'>{PAGE_CSS}<style>"
            f"body {{ margin: 0; background: transparent; font-family: 'IBM Plex Sans', 'Segoe UI', sans-serif; }}"
            f".nc-timeline {{ margin: 0; }}"
            # смуги «виростають» зліва направо рядок за рядком, кружечки точних дат з'являються після
            f"@keyframes ncGrow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}"
            f"@keyframes ncPop {{ from {{ opacity: 0; transform: scale(.3); }} to {{ opacity: 1; transform: none; }} }}"
            f".bar rect {{ transform-box: fill-box; transform-origin: left center; "
            f"animation: ncGrow .7s cubic-bezier(.2,.7,.2,1) both; animation-delay: calc(var(--row) * 30ms); }}"
            f".bar text, .bar .exact {{ transform-box: fill-box; transform-origin: center; "
            f"animation: ncPop .35s ease-out both; animation-delay: calc(var(--row) * 30ms + .6s); }}"
            f".bar[data-key] {{ cursor: pointer; }}"
            f"</style>{site_theme.TIMELINE_DARK_CSS if dark else ''}</head><body>"
            f'<div class="nc-timeline"><h4>{html.escape(title)}</h4>{svg}</div>{TIMELINE_SCRIPT}</body></html>')
    return page, int(svg_height + 82)     # заголовок, відступи й місце під смугу прокрутки у вузькому вікні


# --- «Маршрут + Обсерваторія» (24.11.2026): ліва панель з кроками читання, один розділ на сторінці ----------
def _rail_phone(scope=""):
    """Телефон (10.12.2026, зауваження користувачки): верх лівої панелі — не чотири великі рядки над кроком, а
    два компактні: картка карти, далі «Ваші карти», «+» і зірочка «Обране» в одному рядку (11.12.2026); під ними —
    список кроків. Розгорнуте згортання займає весь рядок. Кнопки PDF — коротким «PDF» у рядку з «Коротко / Повністю»."""
    return f"""
  {scope}.st-key-nc_rail {{ flex-direction: row !important; flex-wrap: wrap !important; gap: .4rem !important;
    padding: .55rem .55rem .6rem !important; }}
  {scope}.st-key-nc_rail > * {{ flex: 1 1 100% !important; min-width: 0 !important; width: auto !important; }}
  {scope}.st-key-nc_rail > :has(details[open]) {{ flex: 1 1 100% !important; }}
  {scope}.st-key-nc_newbar button {{ min-height: 2.5rem; }}
  {scope}.st-key-nc_rail details > summary {{ min-height: 2.5rem; }}
  {scope}.st-key-nc_tools {{ flex-wrap: nowrap !important; }}
  {scope}.st-key-pdf_make button p, {scope}.st-key-pdf_get button p {{ font-size: 0 !important; }}
  {scope}.st-key-pdf_make button p::after {{ content: "PDF"; font-size: .9rem; }}
  {scope}.st-key-pdf_get button p::after {{ content: "⬇ PDF"; font-size: .9rem; }}
  {scope}.st-key-pdf_make button, {scope}.st-key-pdf_get button {{ min-height: 2.3rem; padding: .2rem .7rem; }}"""


def _rail_above(scope=""):
    """Панель — звичайний блок над текстом (без власної прокрутки), кроки — одним рядком-списком. Ті самі правила
    для телефону (@media) і для вузького вмісту (scope ".nc-narrow ")."""
    return f"""
  {scope}.st-key-nc_route_mobile {{ display: flex !important; }}
  {scope}.st-key-nc_route {{ display: none !important; }}
  {scope}.st-key-nc_route_mobile [data-baseweb="select"] > div {{ border-color: {ACCENT}; font-weight: 600; }}
  {scope}[data-testid="stColumn"]:has(.st-key-nc_rail) {{ position: relative !important; top: auto !important;
    z-index: 6; }}      /* випадне «Ваші карти» / «Обране» — поверх блоку з текстом нижче */
  {scope}.st-key-nc_rail {{ max-height: none !important; overflow: visible !important; }}
"""


# Ліва панель карти — біля лівого краю екрана, як «Небо сьогодні» (11.12.2026, правка користувачки: «щоб вона
# прилягала до лівого боку екрану, займала менше місця і могла згортатись; блок з основним текстом — ширшим»).
# Колонку панелі вийнято з ряду (position: fixed), тож колонка з текстом займає весь ряд; сам вміст сторінки
# починається праворуч від панелі (або по центру, якщо місця вистачає). Згортання — вкладка RAIL_DOCK_SCRIPT
# (клас nc-rail-closed на <html>, пам'ять у браузері). На телефоні й у вузькому вмісті (nc-narrow) панель, як і
# раніше, — звичайний блок над текстом.
RAIL_W = 272           # px — ширина панелі біля краю
_DOCK = 'html:not(.nc-narrow)'
_ROW = '[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-nc_rail)'
RAIL_DOCK_CSS = f"""
:root {{ --nc-rail-w: {RAIL_W}px; }}
#nc-rail-tab {{ display: none; }}
@media (min-width: 641px) {{
  {_DOCK} [data-testid="stColumn"]:has(.st-key-nc_rail) {{ position: fixed !important; top: 3.55rem !important;
    left: var(--nc-side, 0px); width: var(--nc-rail-w) !important; min-width: 0 !important; max-width: none !important;
    flex: none !important; z-index: 40; transition: transform .3s ease, visibility .3s; }}
  {_DOCK} .st-key-nc_rail {{ max-height: calc(100vh - 3.55rem - .7rem) !important; border-left: 0;
    border-radius: 0 14px 14px 0; padding-left: .75rem; box-shadow: 4px 0 18px rgba(0,0,0,.08); }}
  {_DOCK} {_ROW} > [data-testid="stColumn"]:not(:has(.st-key-nc_rail)) {{ flex: 1 1 100% !important;
    width: 100% !important; max-width: 100% !important; }}
  {_DOCK} [data-testid="stMainBlockContainer"]:has(.st-key-nc_rail) {{
    --nc-ml: max(calc(var(--nc-rail-w) + 1.3rem), calc((100% - 1320px) / 2));
    width: min(1320px, calc(100% - var(--nc-ml) - 1rem)) !important; max-width: none !important;
    margin-left: var(--nc-ml) !important; margin-right: auto !important;
    transition: margin-left .3s ease, width .3s ease; }}
  {_DOCK}.nc-rail-closed [data-testid="stColumn"]:has(.st-key-nc_rail) {{ transform: translateX(-105%);
    visibility: hidden; }}
  {_DOCK}.nc-rail-closed [data-testid="stMainBlockContainer"]:has(.st-key-nc_rail) {{
    --nc-ml: max(2.4rem, calc((100% - 1320px) / 2)); }}
  {_DOCK}:has(.st-key-nc_rail) #nc-rail-tab {{ display: flex; }}
}}
#nc-rail-tab {{ position: fixed; top: 4.4rem; left: calc(var(--nc-side, 0px) + var(--nc-rail-w) - 1px); z-index: 41;
  align-items: center; justify-content: center; gap: .35rem; width: 1.5rem; height: 3.2rem; padding: 0; cursor: pointer;
  border: 1px solid {LINE}; border-left: 0; border-radius: 0 10px 10px 0; background: {var('rail')}; color: {ACCENT};
  font: 600 1rem/1 'IBM Plex Sans', sans-serif; box-shadow: 3px 0 10px rgba(0,0,0,.08); transition: left .3s ease; }}
#nc-rail-tab:hover {{ background: {var('current')}; }}
#nc-rail-tab:focus-visible {{ outline: 2px solid {ACCENT}; outline-offset: 2px; }}
#nc-rail-tab .nc-rail-tab-word {{ display: none; }}
.nc-rail-closed #nc-rail-tab {{ left: var(--nc-side, 0px); height: auto; padding: .7rem 0; width: 1.9rem;
  flex-direction: column; }}
.nc-rail-closed #nc-rail-tab .nc-rail-tab-word {{ display: block; writing-mode: vertical-rl; transform: rotate(180deg);
  font-size: .78rem; letter-spacing: .04em; }}
@media (prefers-reduced-motion: reduce) {{
  [data-testid="stColumn"]:has(.st-key-nc_rail), #nc-rail-tab, [data-testid="stMainBlockContainer"] {{ transition: none !important; }}
}}"""

ROUTE_CSS = f"""<style>
/* ліва панель: тло панелі, тонка лінія праворуч */
.st-key-nc_rail {{ background: {var('rail')}; border: 1px solid {LINE}; border-radius: 14px; padding: 1rem .8rem 1.1rem;
  gap: .55rem; }}
/* Один рядок «Ваші карти» · «+» · зірочка «Обране» (правки користувачки 11.12.2026). «+» і зірочка — лише значки по
   центру кнопки; підписи сховані з очей, але є для читачів екрана й у підказці. Розгорнуте «Ваші карти» чи «Обране»
   випадає під рядком на всю ширину панелі й лягає поверх кроків (як випадний список). */
.st-key-nc_chartsrow {{ position: relative; flex-wrap: nowrap !important; align-items: flex-start; gap: .4rem !important; }}
.st-key-nc_chartsrow > :has(> .st-key-nc_charts) {{ flex: 1 1 0 !important; min-width: 0 !important; }}
.st-key-nc_chartsrow > :has(> .st-key-nc_newbar), .st-key-nc_chartsrow > :has(> .st-key-nc_favs) {{
  flex: 0 0 auto !important; width: auto !important; }}
.st-key-nc_newbar button, .st-key-nc_favs summary {{ width: 2.75rem; min-height: 2.6rem; padding: 0 !important;
  display: flex; align-items: center; justify-content: center; }}
.st-key-nc_newbar button > div, .st-key-nc_newbar button > div > span, .st-key-nc_favs summary > span {{
  display: flex; align-items: center; justify-content: center; gap: 0 !important; width: 100%; margin: 0; }}
.st-key-nc_newbar button p, .st-key-nc_newbar button [data-testid="stMarkdownContainer"],
.st-key-nc_favs summary > span > div {{ position: absolute !important; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }}
.st-key-nc_favs summary [data-testid="stMarkdownContainer"] p {{ margin: 0; }}
.st-key-nc_newbar button [data-testid="stIconMaterial"], .st-key-nc_favs summary [data-testid="stExpanderIcon"] {{
  font-size: 1.5rem; margin: 0 !important; color: {ACCENT}; }}
/* «Ваші карти · N»: шрифт підлаштовується під ширину кнопки, без трикрапки (правка користувачки 11.12.2026).
   Розмір — від ширини самого заголовка (container query на summary, а не на рядку: інакше випадний список
   прив'язався б до нього, а не до всієї ширини панелі). */
.st-key-nc_charts summary {{ container-type: inline-size; }}
.st-key-nc_rail .st-key-nc_charts [data-testid="stExpander"] summary p, .st-key-nc_charts summary p {{ white-space: nowrap !important; overflow: visible !important; text-overflow: clip !important;
  font-size: clamp(.62rem, calc((100cqi - 1.6rem) / 7.4), .9rem) !important; }}   /* 1,6rem — значок із проміжком (100cqi — ширина без полів); 7,4 — ширина «Ваші карти · 20» у висотах шрифту (заміряно 12.12.2026) */
/* Streamlit анімує висоту згортання вбудованим style="height" — у рядку висота лише заголовка */
.st-key-nc_chartsrow details {{ height: auto !important; overflow: visible !important; }}
.st-key-nc_chartsrow [data-testid="stExpanderDetails"] {{ position: absolute; left: 0; right: 0; top: calc(100% + .4rem);
  z-index: 30; background: {var('drop')}; border: 1px solid {LINE}; border-radius: 12px;
  box-shadow: 0 14px 34px rgba(0,0,0,.28); padding: .7rem .75rem .8rem !important; max-height: 60vh; overflow: auto; }}
.st-key-nc_newbar button {{ border: 1.5px solid {ACCENT}; background: {CARD}; min-height: 2.6rem; }}
.st-key-nc_newbar button p {{ color: {ACCENT}; font-weight: 600; }}
.st-key-nc_newbar button [data-testid="stIconMaterial"] {{ color: {ACCENT}; }}
.st-key-nc_newbar button:hover {{ background: {var('current')}; border-color: {ACCENT}; }}
.nc-rail-group {{ font-family: {MONO}; font-size: .7rem; letter-spacing: .16em; text-transform: uppercase;
  color: {MUTED}; margin: .55rem .55rem .05rem; }}
.nc-card {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 10px; padding: .7rem .85rem;
  font-family: {MONO}; font-size: .8rem; line-height: 1.55; color: {TEXT}; }}
.nc-card-label {{ color: {MUTED}; letter-spacing: .12em; font-size: .68rem; }}
.nc-card-name {{ font-family: 'IBM Plex Sans', sans-serif; font-weight: 600; font-size: 1.02rem; color: {INK}; margin: .1rem 0; }}
.nc-card-muted {{ color: {MUTED}; }}
/* кроки маршруту — кнопки на всю ширину панелі, текст ліворуч */
.st-key-nc_route {{ gap: .1rem; }}
.st-key-nc_route button {{ justify-content: flex-start; text-align: left; min-height: 2.5rem; border-radius: 8px;
  padding: .3rem .6rem; width: 100%; }}
.st-key-nc_route button > div {{ justify-content: flex-start !important; width: 100%; }}
.st-key-nc_route button [data-testid="stMarkdownContainer"] {{ text-align: left; }}
.st-key-nc_route button p {{ font-size: .93rem; text-align: left; white-space: pre-wrap; }}
.st-key-nc_route button[kind="tertiary"] p {{ color: {INK}; }}
.st-key-nc_route button[kind="tertiary"]:hover {{ background: {var('current')}; }}
.st-key-nc_route button[kind="primary"] {{ background: {var('current')}; border: 1px solid {ACCENT}; }}
.st-key-nc_route button[kind="primary"] p {{ color: {INK}; font-weight: 600; }}
.st-key-nc_route .nc-done button p {{ color: {MUTED}; }}
/* верхній рядок кроку: «КРОК 03 / 07», перемикач обсягу, PDF */
.st-key-nc_stepbar {{ flex-wrap: wrap; row-gap: .5rem; scroll-margin-top: 4.2rem; }}
.nc-kicker {{ font-family: {MONO}; font-size: .78rem; letter-spacing: .1em; color: {MUTED}; text-transform: uppercase; }}
.nc-progress {{ height: 4px; background: {var('track')}; border-radius: 2px; margin: .1rem 0 .4rem; }}
.nc-progress > div {{ height: 4px; background: {ACCENT}; border-radius: 2px; }}
/* підзаголовок у підрозділі з кількох розділів (транзити «Найближчі 12 місяців», 09.12.2026) */
.nc-sub-title {{ font-family: 'IBM Plex Sans', sans-serif; font-weight: 600; font-size: 1.25rem; margin: 1.1rem 0 .5rem;
  color: {INK}; }}
.nc-step-title {{ font-family: 'IBM Plex Sans', sans-serif; font-weight: 600; font-size: 2.1rem; line-height: 1.15;
  color: {INK}; margin: .2rem 0 .2rem; }}
.nc-step-lead {{ color: {TEXT}; font-size: 1.05rem; line-height: 1.6; margin: 0 0 .6rem; max-width: 46rem; }}
/* «Назад / Далі» — дві окремі плаваючі кнопки внизу екрана (25.11.2026: без суцільної смуги, текст між
   ними видно й можна виділяти — порожнє місце не перехоплює клік) */
[data-testid="stLayoutWrapper"]:has(> .st-key-nc_stepnav) {{ position: sticky; bottom: .9rem; z-index: 60;
  margin-top: .8rem; pointer-events: none; }}
.st-key-nc_stepnav {{ justify-content: space-between; flex-wrap: nowrap; gap: .6rem; padding: 0;
  background: transparent; border: 0; pointer-events: none; }}
.st-key-nc_stepnav > div {{ min-width: 0; max-width: 49%; }}
.st-key-nc_stepnav button {{ pointer-events: auto; box-shadow: 0 6px 18px rgba(0,0,0,.18); max-width: 100%; }}
.st-key-nc_stepnav button[kind="secondary"] {{ background: {var('bar')}; backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px); }}
.st-key-nc_stepnav button p {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
/* поки читають униз — кнопки ховаються (site_menu.SCRIPT ставить nc-reading), щоб не закривати текст */
[data-testid="stLayoutWrapper"]:has(> .st-key-nc_stepnav) {{ transition: transform .25s ease, opacity .25s ease; }}
html.nc-reading [data-testid="stLayoutWrapper"]:has(> .st-key-nc_stepnav) {{ transform: translateY(calc(100% + 1.2rem));
  opacity: 0; }}
html.nc-reading .st-key-nc_stepnav button {{ pointer-events: none; }}
/* поки крок рахується (18.12.2026, регрешн): унизу лишалися кнопки «Назад / Далі» з попереднього показу, і клік
   по них перезапускав розрахунок. Streamlit позначає такі елементи data-stale="true" — їх не можна натиснути
   одразу, а якщо розрахунок триває довше пів секунди, вони зникають (звичайний перехід триває менше, тож
   кнопки не блимають). Нові кнопки з'являються разом із готовим кроком */
.st-key-nc_stepnav [data-stale="true"] button {{ pointer-events: none !important; cursor: progress; }}
.st-key-nc_stepnav [data-stale="true"] {{ opacity: 0 !important; transition: opacity .2s ease .5s; }}
@media (prefers-reduced-motion: reduce) {{
  [data-testid="stLayoutWrapper"]:has(> .st-key-nc_stepnav) {{ transition: none; }}
  .st-key-nc_stepnav [data-stale="true"] {{ transition: opacity 0s linear .5s; }} }}
/* рядок відкритої карти в панелі — дрібніше, в один рядок */
.st-key-nc_rail [data-testid="stExpander"] summary p {{ font-size: .84rem !important; font-weight: 600;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.st-key-nc_rail [data-testid="stExpander"] summary {{ min-width: 0; }}
.st-key-nc_rail [data-testid="stExpander"] summary > span, .st-key-nc_rail [data-testid="stExpander"] summary div {{
  min-width: 0; overflow: hidden; }}
/* ліва панель: ширша, тримається на екрані й гортається сама по собі */
[data-testid="stColumn"]:has(> [data-testid="stVerticalBlock"] > [data-testid="stLayoutWrapper"] > .st-key-nc_rail),
[data-testid="stColumn"]:has(.st-key-nc_rail) {{ position: sticky; top: 4.3rem; align-self: flex-start; }}
/* Висоту рахує RAIL_SCRIPT від того, де панель стоїть зараз: на початку сторінки вона нижче, ніж закріплена,
   а наприкінці її підпирає низ тексту. Одна формула для висоти обрізала низ або ховала верх під шапкою (06.12.2026).
   Це значення — лише до запуску скрипту: з ним низ не виходить за вікно в жодному положенні. */
.st-key-nc_rail {{ max-height: calc(100vh - 8.2rem); overflow-y: auto; overscroll-behavior: contain;
  scrollbar-width: thin; scrollbar-color: {var('soft-line')} transparent; }}
.st-key-nc_rail::-webkit-scrollbar {{ width: 8px; }}
.st-key-nc_rail::-webkit-scrollbar-thumb {{ background: {var('soft-line')}; border-radius: 4px; }}
/* налаштування: варіанти — великими картками (у Streamlit 1.67: radiogroup > div[data-selected] > label) */
.st-key-nc_houses [role="radiogroup"], .st-key-nc_wheel_colors [role="radiogroup"] {{ display: grid !important;
  grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: .6rem; width: 100%; }}
/* системи домів — два ряди по три (прохання користувачки 17.12.2026); на телефоні й у вузькому вмісті — одна під одною */
.st-key-nc_houses [role="radiogroup"] {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
html.nc-tight .st-key-nc_houses [role="radiogroup"] {{ grid-template-columns: 1fr; }}
@media (max-width: 640px) {{ .st-key-nc_houses [role="radiogroup"] {{ grid-template-columns: 1fr; }} }}
.st-key-nc_wheel_colors [role="radiogroup"] {{ grid-template-columns: repeat(auto-fill, minmax(205px, 1fr)); }}
.st-key-nc_wheel_colors [role="radiogroup"] p {{ word-break: normal !important; overflow-wrap: normal !important;
  hyphens: none; }}
.st-key-nc_houses [role="radiogroup"] > div, .st-key-nc_wheel_colors [role="radiogroup"] > div {{
  margin: 0 !important; padding: .85rem 1rem; border: 1px solid {LINE}; border-radius: 12px; background: {var('soft2')};
  cursor: pointer; transition: border-color .15s, background .15s; width: auto !important; }}
.st-key-nc_houses [role="radiogroup"] > div:hover, .st-key-nc_wheel_colors [role="radiogroup"] > div:hover {{
  border-color: {ACCENT}; }}
.st-key-nc_houses [role="radiogroup"] > div[data-selected="true"],
.st-key-nc_wheel_colors [role="radiogroup"] > div[data-selected="true"] {{ border-color: {ACCENT};
  background: {var('current')}; box-shadow: 0 0 0 1px {ACCENT}; }}
.st-key-nc_houses [role="radiogroup"] > div label {{ width: 100%; }}
.st-key-nc_houses [role="radiogroup"] > div label p {{ font-size: 1.02rem; font-weight: 600; color: {INK}; }}
.st-key-nc_houses [role="radiogroup"] [data-testid="stCaptionContainer"] p {{ font-size: .86rem; font-weight: 400;
  color: {MUTED}; line-height: 1.45; }}
.st-key-nc_houses [data-testid="stElementContainer"], .st-key-nc_wheel_colors [data-testid="stElementContainer"],
.st-key-nc_houses [data-testid="stRadio"], .st-key-nc_wheel_colors [data-testid="stRadio"],
.st-key-nc_houses [data-testid="stRadio"] > div, .st-key-nc_wheel_colors [data-testid="stRadio"] > div {{
  width: 100% !important; max-width: 100% !important; }}
/* кольори колеса: праворуч у картці — маленьке кільце в кольорах варіанта (порядок — як у chart_style.THEMES):
   чотири стихії по колу, у центрі — тло колеса */
.st-key-nc_wheel_colors [role="radiogroup"] > div {{ position: relative; padding-right: 4.6rem !important;
  min-height: 4.2rem; display: flex; align-items: center; }}
.st-key-nc_wheel_colors [role="radiogroup"] > div::after {{ content: ""; position: absolute; right: .8rem; top: 50%;
  width: 52px; height: 52px; margin-top: -26px; border-radius: 50%; border: 1px solid {LINE};
  box-shadow: 0 2px 6px rgba(0,0,0,.12); }}
.st-key-nc_wheel_colors [role="radiogroup"] > div:nth-child(1)::after {{
  background: radial-gradient(circle, #ffffff 0 44%, #8a3f16 45% 47%, transparent 48%),
  conic-gradient(#f3cbb8 0 25%, #ddd1b6 0 50%, #cfdcee 0 75%, #bfdad4 0); }}
.st-key-nc_wheel_colors [role="radiogroup"] > div:nth-child(2)::after {{
  background: radial-gradient(circle, #ffffff 0 44%, #333 45% 47%, transparent 48%),
  conic-gradient(#e0402e 0 25%, #7d9a3a 0 50%, #e8c547 0 75%, #3c6ec4 0); }}
.st-key-nc_wheel_colors [role="radiogroup"] > div:nth-child(3)::after {{
  background: radial-gradient(circle, #1d1f2b 0 44%, #8fa8ff 45% 47%, transparent 48%),
  conic-gradient(#ff8f8f 0 25%, #c9b27a 0 50%, #8fa8ff 0 75%, #7fd3c4 0); }}
.st-key-nc_wheel_colors [role="radiogroup"] > div:nth-child(4)::after {{
  background: radial-gradient(circle, #ffffff 0 44%, #000 45% 47%, transparent 48%),
  conic-gradient(#111 0 25%, #666 0 50%, #aaa 0 75%, #e6e6e6 0); }}
.st-key-nc_wheel_colors [role="radiogroup"] > div:hover::after {{ transform: rotate(45deg); transition: transform .4s ease; }}
/* перемикач теми: у шапці — дві кнопки; на сторінці налаштувань — картки з палітрою */
.nc-theme-switch {{ display: inline-flex; gap: 3px; padding: 3px; border: 1px solid {LINE}; border-radius: 10px;
  background: {CARD}; }}
.nc-theme-btn {{ display: inline-flex; align-items: center; gap: .35rem; border: 0; border-radius: 7px; cursor: pointer;
  background: transparent; color: {INK}; font: 500 .85rem 'IBM Plex Sans', sans-serif; padding: .35rem .7rem;
  min-height: 34px; }}
.nc-theme-btn:hover {{ background: {var('current')}; }}
.nc-theme-btn.nc-on {{ background: {var('on')}; color: {var('on-text')}; cursor: default; }}
.nc-theme-big {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: .6rem; padding: 0;
  border: 0; background: transparent; width: 100%; margin: .3rem 0 .4rem; }}
.nc-theme-big .nc-theme-btn {{ flex-wrap: wrap; justify-content: flex-start; padding: .85rem 1rem;
  border: 1px solid {LINE}; border-radius: 12px; background: {var('soft2')}; font-size: 1rem; font-weight: 600; }}
.nc-theme-big .nc-theme-btn.nc-on {{ background: {var('current')}; color: {INK}; border-color: {ACCENT};
  box-shadow: 0 0 0 1px {ACCENT}; }}
/* тема сайту: мініатюра сторінки в кольорах теми — тло, картка, акцентна смужка й рядки тексту */
.nc-preview {{ order: 3; flex-basis: 100%; display: flex; align-items: stretch; gap: 6px; height: 64px;
  border-radius: 8px; border: 1px solid {LINE}; padding: 8px; margin-top: .55rem; box-sizing: border-box; }}
.nc-preview .nc-pv-rail {{ width: 22%; border-radius: 4px; opacity: .9; }}
.nc-preview .nc-pv-card {{ flex: 1; border-radius: 5px; padding: 7px 8px; display: flex; flex-direction: column; gap: 5px; }}
.nc-preview .nc-pv-card b {{ display: block; height: 6px; width: 45%; border-radius: 3px; }}
.nc-preview .nc-pv-card u {{ display: block; height: 4px; border-radius: 2px; opacity: .55; text-decoration: none; }}
.nc-preview .nc-pv-card u + u {{ width: 70%; }}
.nc-set-label {{ font-weight: 500; font-size: .9rem; margin: .2rem 0 0; color: {INK}; }}
/* сторінка налаштувань: секції-картки */
[class*="st-key-nc_set_"] {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 14px; padding: 1.1rem 1.3rem 1rem; }}
.nc-set-title {{ font-family: 'IBM Plex Sans', sans-serif; font-weight: 600; font-size: 1.2rem; color: {INK}; margin: 0; }}
.nc-set-note {{ color: {MUTED}; font-size: .88rem; margin: 0; }}
/* рядок-список кроків — лише на телефоні */
.st-key-nc_route_mobile {{ display: none !important; }}
/* небо: на кроках під текстом — однотонна панель, зорі видно лише довкола (на стартовій сторінці — усе небо) */
[data-testid="stColumn"]:has(.st-key-nc_stepbar) {{ background: {var('page')}; border: 1px solid {LINE};
  border-radius: 18px; padding: 1.1rem 1.5rem 1.2rem; box-shadow: 0 10px 40px rgba(0,0,0,.08); }}
/* до побудови, коли відкрито налаштування, форма працює, але не видна */
.st-key-nc_hidden_form {{ display: none; }}
/* мітки й підписи */
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{ color: {MUTED} !important;
  opacity: 1 !important; font-size: .9rem; line-height: 1.55; }}
[data-testid="stWidgetLabel"] p {{ font-weight: 500; }}
.nc-mono {{ font-family: {MONO}; }}
@media (max-width: 640px) {{
  /* на телефоні маршрут — горизонтальна стрічка кроків над текстом */
  .st-key-nc_route {{ flex-direction: row !important; flex-wrap: nowrap; overflow-x: auto; gap: .35rem;
    padding-bottom: .3rem; }}
  .st-key-nc_route > div {{ flex: 0 0 auto !important; width: auto !important; }}
  .st-key-nc_route button {{ width: auto; white-space: nowrap; border: 1px solid {LINE}; }}
  .st-key-nc_route .nc-rail-group {{ display: none; }}
  .st-key-nc_route [data-testid="stElementContainer"]:has(.nc-rail-group) {{ display: none; }}
  .nc-step-title {{ font-size: 1.6rem; }}
  [data-testid="stColumn"]:has(.st-key-nc_stepbar) {{ padding: .8rem .75rem 1rem; border-radius: 14px; }}
{_rail_above()}
{_rail_phone()}
  .st-key-nc_stepnav {{ padding: .4rem; gap: .4rem; }}
  .st-key-nc_stepnav > div {{ min-width: 0; flex: 1 1 0 !important; }}
  .st-key-nc_stepnav button {{ width: 100%; min-width: 0; }}
  .st-key-nc_stepnav button p {{ font-size: .82rem; white-space: normal; line-height: 1.2;
    display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }}
}}
/* Вузький вміст у широкому вікні (02.12.2026): бічна панель забирає 300 px, а @media бачить лише вікно, тож
   колонка з кроками стискалася до кількох літер. Класи ставить brand.SIDE_SCRIPT за шириною самого вмісту. */
{_rail_above(".nc-narrow ")}
{_rail_phone(".nc-tight ")}
.nc-narrow [data-testid="stColumn"]:has(.st-key-nc_rail),
.nc-narrow [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-nc_rail) > [data-testid="stColumn"] {{
  min-width: 100%; }}
.nc-narrow [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-nc_rail) {{ gap: 1rem; }}
/* стартова сторінка: форма на всю ширину (підписи й дата не налазять одне на одне), ілюстрація — під нею */
.nc-narrow [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-nc_start_form) > [data-testid="stColumn"] {{
  min-width: 100%; }}
.nc-narrow .nc-hero-wheel img {{ max-width: 240px; }}
/* соляр: чотири поля — по два в ряд, інакше дата обрізається */
.nc-narrow [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-solar_day):not(:has(.st-key-nc_rail)) > [data-testid="stColumn"] {{
  min-width: calc(50% - 1rem); }}
/* зовсім вузько — колонки одна під одною, як Streamlit робить на телефоні */
.nc-tight [data-testid="stMain"] [data-testid="stColumn"] {{ min-width: calc(100% - 1.5rem) !important; }}
.nc-tight [data-testid="stMainBlockContainer"] {{ padding-left: 1rem !important; padding-right: 1rem !important; }}
.nc-tight [data-testid="stColumn"]:has(.st-key-nc_stepbar) {{ padding: .8rem .75rem 1rem; }}
{RAIL_DOCK_CSS}
</style>"""


# Перехід на інший крок маршруту: сторінка гортається на початок (номер {n} робить скрипт щоразу новим,
# інакше Streamlit не запустив би його вдруге).
# Ліва панель прокручується до самого низу за будь-якого положення основної сторінки (06.12.2026; слова
# користувачки: «низу блоку не видно… прокручується до кінця лише тоді, коли до кінця прокручена основна частина»).
# Висота = від поточного верху панелі (не вище, ніж місце закріплення під шапкою) до низу вікна або до кінця
# колонки з текстом, якщо він уже ближче, — інакше колонку підпирав би низ сторінки й верх ховався під шапку.
# На телефоні й у вузькому вмісті панель — звичайний блок (CSS з !important), висота скриптом не задається.
# Вкладка згортання панелі біля краю (11.12.2026). Без HTML-тегів у тексті скрипту (інакше Streamlit його не
# запустить): кнопку створюємо через createElement. Стан — у localStorage, тож переживає F5 і зміну теми.
RAIL_TAB_OPEN, RAIL_TAB_CLOSED, RAIL_TAB_WORD = "Сховати панель «Карти»", "Показати панель «Карти»", "Карти"   # 11.12.2026: «Карти»
RAIL_DOCK_SCRIPT = """<script>
(function () {
  if (window.__ncRailDock) return; window.__ncRailDock = true;
  var root = document.documentElement, KEY = 'ncRailClosed';
  try { root.classList.toggle('nc-rail-closed', localStorage.getItem(KEY) === '1'); } catch (e) {}
  function sync(tab) {
    var closed = root.classList.contains('nc-rail-closed');
    tab.querySelector('.nc-rail-tab-ico').textContent = closed ? '›' : '‹';
    tab.setAttribute('aria-expanded', closed ? 'false' : 'true');
    tab.title = closed ? 'CLOSED' : 'OPEN';
    tab.setAttribute('aria-label', tab.title);
  }
  function make() {
    var tab = document.getElementById('nc-rail-tab');
    if (tab) return tab;
    tab = document.createElement('button');
    tab.type = 'button'; tab.id = 'nc-rail-tab';
    var ico = document.createElement('span'); ico.className = 'nc-rail-tab-ico'; ico.setAttribute('aria-hidden', 'true');
    var word = document.createElement('span'); word.className = 'nc-rail-tab-word'; word.textContent = 'WORD';
    tab.appendChild(ico); tab.appendChild(word);
    tab.addEventListener('click', function () {
      var closed = !root.classList.contains('nc-rail-closed');
      root.classList.toggle('nc-rail-closed', closed);
      try { localStorage.setItem(KEY, closed ? '1' : '0'); } catch (e) {}
      sync(tab);
    });
    (document.querySelector('[data-testid="stAppViewContainer"]') || document.body).appendChild(tab);
    sync(tab);
    return tab;
  }
  make(); setInterval(make, 1000);
  // «Ваші карти» й «Обране» випадають в одне місце: відкрили одне — інше закривається; клік будь-де поза
  // відкритим списком теж його закриває (15.12.2026). Закриваємо кліком по заголовку, щоб Streamlit знав про зміну
  document.addEventListener('click', function (e) {
    // лише справжній клік людини: наш власний клік по іншому заголовку інакше запускав би цей обробник знову,
    // і списки по черзі відкривали й закривали одне одного без кінця (сторінка блимала й зависала)
    if (!e.isTrusted) return;
    var keep = e.target.closest && e.target.closest('.st-key-nc_chartsrow details');
    var sum = e.target.closest && e.target.closest('.st-key-nc_chartsrow summary');
    var others = [];
    document.querySelectorAll('.st-key-nc_chartsrow details[open]').forEach(function (d) {
      var other = d.querySelector('summary');
      if (other && other !== sum && d !== keep) others.push(other);
    });
    setTimeout(function () {
      others.forEach(function (o) {
        var d = o.parentElement;
        if (!d.open) return;
        o.click();
        // Streamlit закриває список, коли доходить до кінця анімація висоти; у цьому рядку список випадає поверх
        // сторінки й висота не змінюється, тож анімація не завершує закриття — домикаємо самі (15.12.2026)
        setTimeout(function () { if (d.open) d.open = false; }, 450);
      });
    }, 0);
  }, true);
})();
</script>""".replace("CLOSED", RAIL_TAB_CLOSED).replace("OPEN", RAIL_TAB_OPEN).replace("WORD", RAIL_TAB_WORD)

RAIL_GAP = 12          # px між панеллю й низом вікна
RAIL_MIN = 240         # px: менше панель не стискається навіть у дуже низькому вікні
RAIL_SCRIPT = """<script>
(function () {
  if (window.__ncRail) return; window.__ncRail = true;
  var GAP = %(gap)d, MIN = %(min)d, watch = new ResizeObserver(fit), seen = [];
  function fit() {
    var rail = document.querySelector('.st-key-nc_rail');
    if (!rail) return;
    var col = rail.closest('[data-testid="stColumn"]');
    var row = col && col.parentElement;
    var text = row && Array.prototype.find.call(row.children, function (c) { return c !== col; });
    if (!col || !text || getComputedStyle(col).position !== 'sticky') { rail.style.removeProperty('max-height'); return; }
    var stick = parseFloat(getComputedStyle(col).top) || 0;
    var top = Math.max(rail.getBoundingClientRect().top, stick);
    var bottom = Math.min(window.innerHeight - GAP, text.getBoundingClientRect().bottom);
    rail.style.setProperty('max-height', Math.max(MIN, Math.floor(bottom - top)) + 'px');
    [rail, text].forEach(function (el) { if (seen.indexOf(el) === -1) { seen.push(el); watch.observe(el); } });
  }
  document.addEventListener('scroll', fit, {capture: true, passive: true});
  window.addEventListener('resize', fit);
  fit(); setInterval(fit, 700);
})();
</script>""" % {"gap": RAIL_GAP, "min": RAIL_MIN}


SCROLL_TOP_SCRIPT = """<script>window.ncRunN = {n};   // номер робить скрипт щоразу новим (коментар англійською версією вирізається)
(function () {
  // телефон або вузький вміст: ліва панель стоїть над текстом — одразу до початку кроку
  if (window.innerWidth <= 640 || document.documentElement.classList.contains('nc-narrow')) {
    var bar = document.querySelector('.st-key-nc_stepbar');
    if (bar) { setTimeout(function () { bar.scrollIntoView({block: 'start'}); }, 60); return; }
  }
  var main = document.querySelector('[data-testid="stMain"]');
  [main, document.querySelector('[data-testid="stAppViewContainer"]'), document.scrollingElement].forEach(
    function (el) { if (el && el.scrollTo) { el.scrollTo({top: 0}); } });
  window.scrollTo(0, 0);
})();
// клік по смузі таймлайну відкрив інший підрозділ: знаходимо там той самий пункт і коротко підсвічуємо
(function () {
  var key = null;
  try { key = window.sessionStorage.getItem('ncFlashKey'); window.sessionStorage.removeItem('ncFlashKey'); } catch (e) {}
  if (!key) return;
  var tries = 0;
  var seek = setInterval(function () {
    tries += 1;
    var item = Array.prototype.find.call(document.querySelectorAll('[data-nc-key]'), function (el) {
      return el.getAttribute('data-nc-key') === key;
    });
    if (!item && tries < 40) return;
    clearInterval(seek);
    if (!item) return;
    // пункт під «Показати всі пункти» — спершу розгортаємо
    for (var d = item.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) d.open = true;
    item.scrollIntoView({behavior: 'smooth', block: item.offsetHeight > window.innerHeight * .6 ? 'start' : 'center'});
    item.classList.add('nc-flash');
  }, 100);
})();
</script>"""


# Посилання в тексті (links_html): відкриває крок через приховану кнопку nc_jump з тією самою назвою і передає
# ключ пункту, який SCROLL_TOP_SCRIPT на новому кроці знайде й підсвітить. Пункт на цій самій сторінці —
# одразу гортаємо до нього. Без HTML-тегів у тексті скрипта: інакше Streamlit його не запустить.
LINK_SCRIPT = """<script>
if (!window.__ncLinks) {
  window.__ncLinks = true;
  var byKey = function (key) {
    return Array.prototype.find.call(document.querySelectorAll('[data-nc-key]'), function (el) {
      return el.getAttribute('data-nc-key') === key;
    });
  };
  document.addEventListener('click', function (e) {
    var link = e.target.closest ? e.target.closest('a.nc-link[data-nc-step]') : null;
    if (!link) return;
    e.preventDefault();
    var step = link.getAttribute('data-nc-step'), key = link.getAttribute('data-nc-to');
    var here = key ? byKey(key) : null;
    if (here) {
      for (var d = here.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) d.open = true;
      here.scrollIntoView({behavior: 'smooth', block: here.offsetHeight > window.innerHeight * .6 ? 'start' : 'center'});
      document.querySelectorAll('.nc-flash').forEach(function (el) { el.classList.remove('nc-flash'); });
      void here.offsetWidth;
      here.classList.add('nc-flash');
      return;
    }
    var button = Array.prototype.find.call(document.querySelectorAll('.st-key-nc_jump button'), function (b) {
      return b.innerText.trim() === step;
    });
    if (!button) return;
    if (key) { try { window.sessionStorage.setItem('ncFlashKey', key); } catch (err) {} }
    button.click();
    // телефон / вузьке вікно: бічна панель лежить поверх сторінки — закриваємо, щоб відкритий крок було видно
    var side = link.closest('[data-testid="stSidebar"]');
    if (side && window.innerWidth <= 767.98) {
      var close = side.querySelector('[data-testid="stSidebarCollapseButton"] button');
      if (close) close.click();
    }
  });
}
</script>"""


# Коло (12.12.2026): картка з описом аспекту без окремого пункту (клік по лінії чи точці, ×, Escape, клік поза
# колом закривають) і кнопка «Назад до кола» — після переходу з кола на текст. Кнопка видна, поки кола не видно
# на екрані; веде на крок із колом (прихована кнопка jump_<крок>) або гортає до нього на тій самій сторінці.
# Позначка ncBackWheel = {home, t} знімається хрестиком, кнопкою або коли коло знову довше 1,5 с на екрані.
WHEEL_SCRIPT = """<script>
if (!window.__ncWheel) {
  window.__ncWheel = true;
  var closePops = function (except) {
    document.querySelectorAll('.nc-wheel-pop.nc-on').forEach(function (c) { if (c !== except) c.classList.remove('nc-on'); });
  };
  var read = function () {
    try { return JSON.parse(window.sessionStorage.getItem('ncBackWheel') || 'null'); } catch (err) { return null; }
  };
  var forget = function () {
    try { window.sessionStorage.removeItem('ncBackWheel'); } catch (err) {}
    var b = document.getElementById('nc-back-wheel');
    if (b) b.remove();
  };
  var wheelOf = function (home) {
    return Array.prototype.find.call(document.querySelectorAll('.nc-wheel-map[data-nc-wheel-home]'), function (w) {
      return w.getAttribute('data-nc-wheel-home') === home;
    });
  };
  document.addEventListener('click', function (e) {
    if (!e.target.closest) return;
    var x = e.target.closest('.nc-pop-x');
    if (x) { x.parentElement.classList.remove('nc-on'); return; }
    var link = e.target.closest('a.nc-pop-link');
    if (link) {
      e.preventDefault();
      var wheel = link.closest('.nc-wheel-map');
      var card = wheel && wheel.querySelector('[data-nc-pop-id="' + link.getAttribute('data-nc-pop') + '"]');
      if (card) { closePops(card); card.classList.toggle('nc-on'); }
      return;
    }
    if (!e.target.closest('.nc-wheel-pop')) closePops(null);
    var jump = e.target.closest('a.nc-link[data-nc-step]');
    var from = jump && jump.closest('.nc-wheel-map[data-nc-wheel-home]');
    if (from) {
      try {
        window.sessionStorage.setItem('ncBackWheel',
          JSON.stringify({home: from.getAttribute('data-nc-wheel-home'), t: Date.now()}));
      } catch (err) {}
    }
  }, true);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePops(null); });
  var shown = 0;
  setInterval(function () {
    var mark = read(), btn = document.getElementById('nc-back-wheel');
    if (!mark) { if (btn) btn.remove(); return; }
    var wheel = wheelOf(mark.home);
    var r = wheel && wheel.getBoundingClientRect();
    var visible = r && r.bottom > 80 && r.top < window.innerHeight - 80;
    if (visible) {
      if (btn) btn.style.display = 'none';
      shown = shown || Date.now();
      if (Date.now() - mark.t > 3000 && Date.now() - shown > 1500) forget();
      return;
    }
    shown = 0;
    if (!btn) {
      btn = document.createElement('div');
      btn.id = 'nc-back-wheel';
      var go = document.createElement('button');
      go.type = 'button';
      go.textContent = '↩ Назад до кола';
      go.addEventListener('click', function () {
        var m = read(), w = m && wheelOf(m.home);
        if (w) { w.scrollIntoView({behavior: 'smooth', block: 'center'}); forget(); return; }
        var hidden = m && document.querySelector('.st-key-jump_' + m.home + ' button');
        if (hidden) hidden.click();
        btn.style.display = 'none';
      });
      var x = document.createElement('button');
      x.type = 'button';
      x.className = 'nc-bw-x';
      x.textContent = '×';
      x.setAttribute('aria-label', 'Сховати');
      x.addEventListener('click', forget);
      btn.appendChild(go);
      btn.appendChild(x);
      document.body.appendChild(btn);
    }
    btn.style.display = '';
  }, 500);
}
</script>"""


# «Побудувати нову карту»: форма відкривається з самого верху (з довгого кроку сторінка лишалася б посередині).
# На відміну від SCROLL_TOP_SCRIPT, на телефоні не шукає рядок кроку: у цю мить він ще може бути на сторінці.
FORM_TOP_SCRIPT = """<script>window.ncRunN = {n};   // номер робить скрипт щоразу новим (коментар англійською версією вирізається)
(function () {
  function up() {
    [document.querySelector('[data-testid="stMain"]'), document.querySelector('[data-testid="stAppViewContainer"]'),
     document.scrollingElement].forEach(function (el) { if (el && el.scrollTo) { el.scrollTo({top: 0}); } });
  }
  up(); setTimeout(up, 80); setTimeout(up, 400);
})();
</script>"""


def chart_card_html(meta):
    """Картка відкритої карти в лівій панелі: ім'я, дата й час, місце, часовий пояс."""
    e = html.escape
    return (f'<div class="nc-card"><div class="nc-card-label">ВІДКРИТА КАРТА</div>'
            f'<div class="nc-card-name">{e(meta["name"])}</div>'
            f'<div>{e(meta["date_text"])} · {e(meta["time_text"])}</div><div>{e(meta["place"])}</div>'
            f'<div class="nc-card-muted">{e(meta["offset_text"])} · {e(meta["tz_label"])}</div>'
            f'<div class="nc-card-muted">доми: {e(meta["house_system"])}</div></div>')


def rail_group_html(label):
    return f'<div class="nc-rail-group">{html.escape(label)}</div>'


def step_head_html(title, kicker="", lead="", progress=None):
    """Заголовок кроку: дрібний підпис, смужка прогресу (частка 0–1), заголовок і вступ."""
    out = ""
    if progress is not None:
        out += f'<div class="nc-progress"><div style="width:{max(0, min(1, progress)) * 100:.0f}%"></div></div>'
    if kicker:
        out += f'<div class="nc-kicker">{html.escape(kicker)}</div>'
    out += f'<h1 class="nc-step-title">{glyphs.decorate_html(title)}</h1>'
    if lead:
        out += f'<p class="nc-step-lead">{html.escape(lead)}</p>'
    return out


# --- стартова сторінка й рядок карти в панелі (25.11.2026) -------------------------------------------------

def hero_wheel_html(dark=False):
    """Ілюстрація колеса для стартової сторінки — «гравюра» з 12 знаками (декоративна, не чиясь карта)."""
    import base64
    import math
    ink, acc = ("#c8ced6", "#f0b955") if dark else ("#2a2420", "#9a4a1c")
    parts = [f'<circle cx="200" cy="200" r="190" fill="none" stroke="{ink}" stroke-width="1.4"/>',
             f'<circle cx="200" cy="200" r="182" fill="none" stroke="{ink}" stroke-width=".6"/>',
             f'<circle cx="200" cy="200" r="140" fill="none" stroke="{ink}" stroke-width="1"/>',
             f'<circle cx="200" cy="200" r="64" fill="none" stroke="{ink}" stroke-width=".6" stroke-dasharray="2 4"/>']
    signs = list(glyphs.SIGN.values())
    for i in range(12):
        a = math.radians(i * 30 - 90)
        parts.append(f'<line x1="{200 + 140 * math.cos(a):.1f}" y1="{200 + 140 * math.sin(a):.1f}" '
                     f'x2="{200 + 190 * math.cos(a):.1f}" y2="{200 + 190 * math.sin(a):.1f}" stroke="{ink}" stroke-width=".7"/>')
        b = math.radians(i * 30 - 75)
        parts.append(f'<text x="{200 + 162 * math.cos(b):.1f}" y="{200 + 162 * math.sin(b) + 7:.1f}" text-anchor="middle" '
                     f'font-size="19" fill="{ink}" font-family="Segoe UI Symbol, Noto Sans Symbols 2, sans-serif">'
                     f'{glyphs.g(signs[i])}</text>')
        for k in range(1, 6):              # дрібні поділки між знаками
            c = math.radians(i * 30 + k * 5 - 90)
            parts.append(f'<line x1="{200 + 182 * math.cos(c):.1f}" y1="{200 + 182 * math.sin(c):.1f}" '
                         f'x2="{200 + 177 * math.cos(c):.1f}" y2="{200 + 177 * math.sin(c):.1f}" stroke="{ink}" stroke-width=".5"/>')
    dots = [(150, 110), (172, 96), (132, 128), (270, 252), (232, 300), (300, 170)]
    parts += [f'<line x1="150" y1="110" x2="270" y2="252" stroke="{acc}" stroke-width=".9"/>',
              f'<line x1="172" y1="96" x2="232" y2="300" stroke="{acc}" stroke-width=".9" stroke-dasharray="4 3"/>',
              f'<line x1="132" y1="128" x2="300" y2="170" stroke="{acc}" stroke-width=".9"/>']
    parts += [f'<circle cx="{x}" cy="{y}" r="4.5" fill="{acc}"/>' for x, y in dots]
    parts.append(f'<path d="M200 186 L203 197 L214 200 L203 203 L200 214 L197 203 L186 200 L197 197 Z" fill="{acc}"/>')
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">' + "".join(parts) + "</svg>"
    data = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return (f'<figure class="nc-hero-wheel"><img src="data:image/svg+xml;base64,{data}" '
            f'alt="Ілюстрація колеса натальної карти"><figcaption>Ілюстрація. Ваше коло з’явиться, щойно ви '
            f'побудуєте карту.</figcaption></figure>')


def chart_summary(meta, prefix="✏️"):
    """Один рядок відкритої карти в панелі (він же — підпис «Змінити дані»): «✏️ Марія · 15.03.1990 08:00 · Львів»."""
    place = meta["place"].split(" (")[0].split(",")[0]
    return f'{prefix} {meta["name"]} · {meta["date_text"]} {meta["time_text"]} · {place}'


def chart_details_html(meta):
    """Подробиці відкритої карти (усередині «Змінити дані»): місце, часовий пояс, система домів."""
    e = html.escape
    return (f'<div class="nc-card nc-card-small"><div>{e(meta["place"])}</div>'
            f'<div class="nc-card-muted">{e(meta["offset_text"])} · {e(meta["tz_label"])}</div>'
            f'<div class="nc-card-muted">доми: {e(meta["house_system"])}</div></div>')


START_CSS = f"""<style>
/* речення-форма: слова й поля в одному рядку, що переноситься */
.st-key-nc_sentence {{ flex-wrap: wrap; row-gap: .5rem; column-gap: .55rem; margin: .4rem 0 .2rem; }}
.st-key-nc_sentence [data-testid="stElementContainer"]:has(.nc-sw) {{ width: auto !important; }}
.nc-sw {{ font-size: 1.45rem; line-height: 2.6rem; color: {INK}; white-space: nowrap; }}
.st-key-nc_sentence input {{ font-size: 1.15rem !important; font-weight: 500; color: {ACCENT} !important; }}
/* стартова форма: дата й час не обрізаються, підписи — в один рядок */
.st-key-nc_start_form [data-testid="stDateInput"] {{ min-width: 7.6rem; }}
.st-key-nc_start_form [data-testid="stWidgetLabel"] p {{ white-space: nowrap; }}
.st-key-nc_start_form {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 16px; padding: 1.2rem 1.4rem 1rem; }}
/* порожні дата й час (стартова форма, нова карта, «Додати людину» в сумісності): підказки українською замість
   англійських dd.mm.yyyy і HH:mm */
[role="spinbutton"][data-placeholder="true"] {{ font-size: 0 !important; }}
[role="spinbutton"][data-placeholder="true"]::after {{ font-size: 1rem; }}
[data-placeholder="true"][data-type="day"]::after {{ content: "дд"; }}
[data-placeholder="true"][data-type="month"]::after {{ content: "мм"; }}
[data-placeholder="true"][data-type="year"]::after {{ content: "рррр"; }}
[data-placeholder="true"][data-type="hour"]::after {{ content: "гг"; }}
[data-placeholder="true"][data-type="minute"]::after {{ content: "хх"; }}
/* головна до побудови вміщується на екрані ноутбука без прокрутки (19.12.2026, прохання користувачки; 1536×730 —
   1920×1080 зі збільшенням 125 % мінус рядок браузера). Службові елементи над сторінкою (скрипти, фіксовані шапка,
   меню, зірка) мають нульову висоту, але кожен додавав проміжок 1rem — разом ≈80 px порожнечі над заголовком */
[data-testid="stMainBlockContainer"]:has(.st-key-nc_start_form) > div > :not(:has(.st-key-nc_start_form)) {{
  margin-bottom: -1rem; }}
[data-testid="stMainBlockContainer"]:has(.st-key-nc_start_form) {{ padding-top: .6rem !important; padding-bottom: .6rem !important;
  margin-bottom: 0 !important; }}
[data-testid="stColumn"]:has(.st-key-nc_start_form) h1 {{ font-size: clamp(2rem, 2.5vw, 2.75rem);
  padding: .2rem 0 .4rem; }}
.st-key-nc_start_form {{ padding: 1rem 1.4rem .8rem; gap: .65rem !important; }}
.st-key-nc_start_form [data-testid="stAlert"] > div {{ padding-top: .55rem; padding-bottom: .55rem; }}
.nc-hero-wheel {{ margin: 0; text-align: center; }}
.nc-hero-wheel img {{ width: 100%; max-width: 430px; height: auto; animation: ncHeroTurn 240s linear infinite; }}
.nc-hero-wheel figcaption {{ color: {MUTED}; font-size: .85rem; margin-top: .4rem; }}
@keyframes ncHeroTurn {{ to {{ transform: rotate(360deg); }} }}
@media (prefers-reduced-motion: reduce) {{ .nc-hero-wheel img {{ animation: none; }} }}
.nc-wheel-small {{ max-width: 340px; }}
.nc-card-small {{ font-size: .76rem; padding: .5rem .7rem; margin-bottom: .3rem; }}
@media (max-width: 640px) {{
  .nc-sw {{ font-size: 1.15rem; line-height: 2.3rem; }}
  .nc-hero-wheel img {{ max-width: 240px; }}
}}
</style>"""


# --- час читання й таблиці карти (25.11.2026) ------------------------------------------------------------

WORDS_PER_MINUTE = 170       # спокійне читання українською з паузами на роздуми
SHORT_SHARE = 0.45           # «Коротко» лишає ≈42–45 % тексту (див. short_keep)


def reading_minutes(html_text, short=False):
    """≈ хвилин читання: слова видимого тексту / WORDS_PER_MINUTE; у «Коротко» — частка SHORT_SHARE. Щонайменше 1."""
    text = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", html_text, flags=re.S)
    text = re.sub(r'data-tip="[^"]*"', " ", text)          # підказки до термінів не читаються підряд
    text = re.sub(r'<details class="nc-why">.*?</details>', " ", text, flags=re.S)   # «Чому так?» — довідка
    words = len(re.findall(r"[\w'’-]+", re.sub(r"<[^>]+>", " ", text)))
    minutes = words / WORDS_PER_MINUTE * (SHORT_SHARE if short else 1)
    return max(1, round(minutes))


NUMERIC_COLUMNS = {"Дім", "Орб"}
GLYPH_COLUMNS = {"Об'єкт", "Позиція", "Планета 1", "Планета 2", "Куспід"}


def table_html(rows):
    """Таблиця карти (планети, куспіди, аспекти) у стилі сайту: значки, градуси моноширинним, номери праворуч."""
    if not rows:
        return '<p class="nc-set-note">Немає даних.</p>'
    columns = list(rows[0])
    head = "".join(f'<th class="{"nc-num" if c in NUMERIC_COLUMNS else ""}">{html.escape(c)}</th>' for c in columns)
    body = []
    for row in rows:
        cells = []
        for c in columns:
            value = str(row[c])
            if c == "Орб":
                value = value.replace(".", ",")
            if c == "Аспект":
                cell = html.escape(value)
            elif c in GLYPH_COLUMNS:
                cell = glyphs.decorate_html(value)
            else:
                cell = html.escape(value)
            cls = "nc-num" if c in NUMERIC_COLUMNS else ("nc-pos" if c in ("Позиція", "Куспід") else "")
            cells.append(f'<td class="{cls}">{cell}</td>')
        body.append("<tr>" + "".join(cells) + "</tr>")
    return (f'<div class="nc-table-wrap"><table class="nc-table"><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div>')


TABLE_CSS = f"""<style>
.nc-table-wrap {{ overflow-x: auto; border: 1px solid {LINE}; border-radius: 12px; background: {CARD}; }}
.nc-table {{ width: 100%; border-collapse: collapse; font-size: .93rem; color: {INK}; }}
.nc-table th {{ font-family: {MONO}; font-size: .68rem; font-weight: 500; letter-spacing: .12em; text-transform: uppercase;
  color: {MUTED}; text-align: left; padding: .6rem .8rem; border-bottom: 1px solid {LINE}; background: {var('soft2')};
  position: sticky; top: 0; }}
.nc-table td {{ padding: .5rem .8rem; border-bottom: 1px solid {var('line2')}; vertical-align: middle; }}
.nc-table tbody tr:last-child td {{ border-bottom: 0; }}
.nc-table tbody tr:nth-child(even) td {{ background: {var('soft2')}; }}
.nc-table tbody tr:hover td {{ background: {var('current')}; }}
.nc-table .nc-num {{ text-align: right; font-family: {MONO}; white-space: nowrap; width: 1%; }}
.nc-table .nc-pos {{ font-family: {MONO}; font-size: .86rem; white-space: nowrap; }}
.nc-table .glyph {{ margin-right: .15rem; }}
</style>"""


# Поки відкривається збережена карта (зміна теми, F5) — замість стартової сторінки лише цей напис.
OPENING_HTML = ('<div class="nc-opening" role="status"><span class="nc-opening-star">✦</span>'
                'Відкриваю вашу карту…</div>')
OPENING_CSS = f"""<style>
.nc-opening {{ min-height: 60vh; display: flex; align-items: center; justify-content: center; gap: .7rem;
  color: {MUTED}; font-family: {MONO}; font-size: .9rem; letter-spacing: .12em; text-transform: uppercase; }}
/* ранній напис (до бічної панелі): поверх сторінки посередині, кліків не перехоплює */
.nc-opening-early {{ position: fixed; inset: 3.5rem 0 0 0; min-height: 0; z-index: 5; pointer-events: none; }}
.nc-opening-star {{ color: {ACCENT}; font-size: 1.4rem; animation: ncPulse 1.4s ease-in-out infinite; }}
@keyframes ncPulse {{ 50% {{ opacity: .35; }} }}
</style>"""


# Плаваюча зірка «Думка дня» (sky_today.thought_html): праворуч угорі під шапкою, м'яко світиться; клік — хмаринка.
THOUGHT_CSS = f"""<style>
/* Плаваюча зірка «Думка дня» (sky_today.thought_html). 09.12.2026, правка користувачки: «більш чарівна, з більш
   помітною анімацією, має привертати око»: сяйво, що обертається, три іскри на орбіті, мерехтливі промінчики,
   «серцебиття» зірки й раз на 9 с — підстрибування зі спалахом. Відкрита хмаринка — зірка заспокоюється. */
.nc-thought {{ position: fixed; top: 4.4rem; right: 1.6rem; z-index: 999980; }}
.nc-thought > summary {{ list-style: none; cursor: pointer; display: flex; flex-direction: column; align-items: center;
  gap: 5px; user-select: none; }}
.nc-thought > summary::-webkit-details-marker {{ display: none; }}
.nc-thought > summary:focus-visible .nc-star {{ outline: 2px solid {ACCENT}; outline-offset: 4px; }}
.nc-star-wrap {{ position: relative; width: 58px; height: 58px; display: block;
  animation: ncStarCall 9s ease-in-out 2.2s infinite; }}
.nc-star {{ position: absolute; inset: 0; border-radius: 50%; display: flex; align-items: center; justify-content: center;
  font-size: 1.8rem; color: {var('on-text')};
  background: radial-gradient(circle at 32% 28%, #ffffff 0%, color-mix(in srgb, {var('on')} 45%, #ffffff) 22%, {var('on')} 62%,
    color-mix(in srgb, {var('on')} 70%, #5a2a10) 100%);
  box-shadow: 0 0 0 4px color-mix(in srgb, {var('on')} 30%, transparent), 0 0 24px color-mix(in srgb, {var('on')} 65%, transparent),
    0 0 52px color-mix(in srgb, {var('on')} 35%, transparent), 0 8px 20px rgba(0,0,0,.25);
  animation: ncStarGlow 3s ease-in-out infinite; }}
.nc-star-glyph {{ display: block; line-height: 1; text-shadow: 0 0 8px rgba(255,255,255,.9);
  animation: ncStarBeat 3s ease-in-out infinite; }}
/* сяйво-кільце, що обертається */
.nc-star-halo {{ position: absolute; inset: -7px; border-radius: 50%; pointer-events: none;
  background: conic-gradient(from 0deg, transparent 0 18%, color-mix(in srgb, {var('on')} 80%, #fff) 28%, transparent 40% 62%,
    #ffffff 72%, transparent 84%);
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px));
  mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px));
  animation: ncHalo 4.5s linear infinite; }}
/* три іскри на орбіті */
.nc-star-orbit {{ position: absolute; inset: -12px; pointer-events: none; animation: ncHalo 7s linear infinite reverse; }}
.nc-star-orbit i {{ position: absolute; width: 7px; height: 7px; border-radius: 50%;
  background: radial-gradient(circle, #ffffff 0 35%, color-mix(in srgb, {var('on')} 80%, #fff) 70%, transparent 72%);
  box-shadow: 0 0 9px 2px color-mix(in srgb, {var('on')} 75%, #fff); }}
.nc-star-orbit i:nth-child(1) {{ top: 0; left: calc(50% - 3.5px); }}
.nc-star-orbit i:nth-child(2) {{ bottom: 10%; left: 4%; width: 5px; height: 5px; }}
.nc-star-orbit i:nth-child(3) {{ bottom: 6%; right: 8%; width: 4px; height: 4px; }}
/* промінчики-зірочки, що спалахують по черзі */
.nc-star-sparks {{ position: absolute; inset: -18px; pointer-events: none; }}
.nc-star-sparks i {{ position: absolute; width: 11px; height: 11px; opacity: 0;
  background: color-mix(in srgb, {var('on')} 55%, #ffffff);
  clip-path: polygon(50% 0, 61% 39%, 100% 50%, 61% 61%, 50% 100%, 39% 61%, 0 50%, 39% 39%);
  filter: drop-shadow(0 0 3px #fff); animation: ncTwinkle 2.6s ease-in-out infinite; }}
.nc-star-sparks i:nth-child(1) {{ top: 2px; left: 4px; }}
.nc-star-sparks i:nth-child(2) {{ top: 10px; right: 0; width: 8px; height: 8px; animation-delay: .7s; }}
.nc-star-sparks i:nth-child(3) {{ bottom: 6px; right: 6px; width: 13px; height: 13px; animation-delay: 1.3s; }}
.nc-star-sparks i:nth-child(4) {{ bottom: 0; left: 12px; width: 7px; height: 7px; animation-delay: 1.9s; }}
.nc-star-label {{ font-family: {MONO}; font-size: .62rem; letter-spacing: .14em; text-transform: uppercase;
  color: {ACCENT}; background: {CARD}; border: 1px solid {LINE}; border-radius: 999px; padding: 1px 8px;
  white-space: nowrap; box-shadow: 0 2px 6px rgba(0,0,0,.08), 0 0 12px color-mix(in srgb, {var('on')} 25%, transparent);
  background-image: linear-gradient(100deg, transparent 30%, color-mix(in srgb, {var('on')} 22%, transparent) 50%, transparent 70%);
  background-size: 250% 100%; animation: ncShimmer 3.5s ease-in-out infinite; }}
.nc-thought > summary:hover .nc-star-wrap {{ transform: scale(1.08); transition: transform .25s; }}
.nc-thought > summary:hover .nc-star-halo {{ animation-duration: 1.6s; }}
/* один оберт при відкритті сайту */
.nc-thought-spin .nc-star {{ animation: ncStarSpin 1.6s cubic-bezier(.2,.8,.2,1) 1, ncStarGlow 3s ease-in-out 1.6s infinite; }}
@keyframes ncStarSpin {{ 0% {{ transform: rotate(-360deg) scale(.4); opacity: 0; }} 60% {{ opacity: 1; }}
  100% {{ transform: rotate(0) scale(1); }} }}
@keyframes ncStarGlow {{ 50% {{ box-shadow: 0 0 0 8px color-mix(in srgb, {var('on')} 16%, transparent),
  0 0 36px color-mix(in srgb, {var('on')} 85%, transparent), 0 0 70px color-mix(in srgb, {var('on')} 45%, transparent),
  0 8px 20px rgba(0,0,0,.25); }} }}
@keyframes ncStarBeat {{ 0%, 100% {{ transform: rotate(0) scale(1); }} 30% {{ transform: rotate(-12deg) scale(1.12); }}
  60% {{ transform: rotate(8deg) scale(.96); }} }}
@keyframes ncHalo {{ to {{ transform: rotate(360deg); }} }}
@keyframes ncTwinkle {{ 0%, 100% {{ opacity: 0; transform: scale(.3) rotate(0); }}
  45% {{ opacity: 1; transform: scale(1.1) rotate(45deg); }} 70% {{ opacity: .2; transform: scale(.6) rotate(90deg); }} }}
@keyframes ncStarCall {{ 0%, 8%, 100% {{ transform: translateY(0) scale(1); filter: none; }}
  2% {{ transform: translateY(-7px) scale(1.16); filter: brightness(1.35); }}
  4% {{ transform: translateY(0) scale(.95); }} 6% {{ transform: translateY(-3px) scale(1.06); filter: brightness(1.15); }} }}
@keyframes ncShimmer {{ 0% {{ background-position: 120% 0; }} 60%, 100% {{ background-position: -120% 0; }} }}
.nc-thought[open] .nc-star, .nc-thought[open] .nc-star-wrap, .nc-thought[open] .nc-star-glyph,
.nc-thought[open] .nc-star-label {{ animation: none; }}
.nc-thought[open] .nc-star-sparks {{ display: none; }}
.nc-thought-bubble {{ position: absolute; top: 86px; right: 0; width: min(310px, 82vw); padding: .9rem 1.05rem;
  background: {CARD}; color: {INK}; border: 1px solid {ACCENT}; border-radius: 16px 4px 16px 16px;
  box-shadow: 0 12px 32px rgba(0,0,0,.22), 0 0 24px color-mix(in srgb, {var('on')} 20%, transparent);
  animation: ncRise .3s ease-out both; }}
.nc-thought-bubble b {{ font-family: {MONO}; font-size: .7rem; letter-spacing: .14em; text-transform: uppercase;
  color: {ACCENT}; }}
.nc-thought-bubble p {{ margin: .35rem 0 0; font-size: 1rem; line-height: 1.55; }}
@media (prefers-reduced-motion: reduce) {{
  .nc-star, .nc-thought-spin .nc-star, .nc-star-wrap, .nc-star-glyph, .nc-star-halo, .nc-star-orbit, .nc-star-sparks i,
  .nc-star-label {{ animation: none; }}
  .nc-star-sparks i {{ opacity: .7; }} }}
@media (max-width: 640px) {{ .nc-thought {{ top: 4.1rem; right: 1.15rem; }} .nc-star-wrap {{ width: 38px; height: 38px; }}
  .nc-star {{ font-size: 1.15rem; }} .nc-star-label {{ display: none; }} .nc-thought-bubble {{ top: 52px; }}
  /* рядок кроку не залазить під зірку (26.11.2026) */
  .st-key-nc_stepbar {{ padding-right: 48px; }} }}
/* те саме у вузькому вмісті (відкрита бічна панель або планшет): зірка без підпису, не на кнопці PDF */
.nc-narrow .nc-thought {{ right: 1.15rem; }}
.nc-narrow .nc-star-wrap {{ width: 38px; height: 38px; }}
.nc-narrow .nc-star {{ font-size: 1.15rem; }}
.nc-narrow .nc-star-label {{ display: none; }}
.nc-narrow .nc-thought-bubble {{ top: 52px; }}
.nc-narrow .st-key-nc_stepbar {{ padding-right: 48px; }}
/* Сторінку прокрутили (клас nc-scrolled ставить site_menu.SCRIPT): зірка закріплена на екрані й закривала текст,
   клітинки календаря тощо (регрешн 09.12.2026) — тепер вона маленька й сидить у шапці ліворуч від кнопки меню.
   Угорі сторінки — як і раніше. */
.nc-thought {{ transition: top .25s ease, right .25s ease; }}
.nc-scrolled .nc-thought {{ top: .5rem; right: 10.2rem; z-index: 999992; }}   /* ліворуч від ☀️/🌙 і ☰ */
.nc-scrolled .nc-star-wrap {{ width: 38px; height: 38px; }}
.nc-scrolled .nc-star {{ font-size: 1.15rem; }}
.nc-scrolled .nc-star-label, .nc-scrolled .nc-star-sparks {{ display: none; }}
.nc-scrolled .nc-thought-bubble {{ top: 50px; }}
@media (max-width: 640px) {{ .nc-scrolled .nc-thought {{ top: .4rem; right: 8.6rem; }} }}
@media (prefers-reduced-motion: reduce) {{ .nc-thought {{ transition: none; }} }}
/* бічне меню: кожен блок — окрема картка-вкладка, відкрита одна */
.nc-sky-panel {{ display: flex; flex-direction: column; gap: .6rem; }}
.nc-sky-block {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 12px; overflow: hidden; }}
.nc-sky-block > summary {{ list-style: none; cursor: pointer; padding: .7rem .9rem; font-weight: 600; color: {INK};
  display: flex; justify-content: space-between; align-items: center; }}
.nc-sky-block > summary::-webkit-details-marker {{ display: none; }}
.nc-sky-block > summary::after {{ content: "›"; color: {ACCENT}; font-size: 1.2rem; transition: transform .2s; }}
.nc-sky-block[open] > summary {{ border-bottom: 1px solid {LINE}; background: {var('soft2')}; }}
.nc-sky-block[open] > summary::after {{ transform: rotate(90deg); }}
.nc-sky-body {{ padding: .3rem .9rem .7rem; color: {TEXT}; font-size: .93rem; line-height: 1.55; }}
.nc-sky-body p {{ margin: .45rem 0; }}
.nc-sky-body b {{ color: {INK}; }}
.nc-sky-note {{ font-size: .76rem !important; color: {MUTED}; margin-top: .6rem !important; }}
</style>"""


def seen_css(keys):
    """Прочитані кроки маршруту — приглушений текст і тонка смужка ліворуч (замість «✓», що подовжувала назву)."""
    if not keys:
        return "<style></style>"
    sel = ", ".join(f".st-key-go_{k} button" for k in sorted(keys))
    sel_p = ", ".join(f".st-key-go_{k} button p" for k in sorted(keys))
    return (f"<style>{sel} {{ box-shadow: inset 3px 0 0 {var('soft-line')}; }}"
            f"{sel_p} {{ color: {MUTED} !important; }}</style>")


GROUPS_CSS = f"""<style>
/* групи маршруту: заголовок групи — моноширинний, із ▸/▾; підпункти — з відступом і тонкою лінією ліворуч */
.st-key-nc_route [class*="st-key-grp_"] button p {{ font-family: {MONO}; font-size: .74rem !important;
  letter-spacing: .14em; text-transform: uppercase; color: {MUTED} !important; }}
.st-key-nc_route [class*="st-key-grp_"] button {{ min-height: 2.1rem; margin-top: .35rem; }}
.st-key-nc_route [class*="st-key-nc_sub_"] {{ margin-left: .55rem; padding-left: .35rem; border-left: 1px solid {LINE};
  gap: .1rem; }}
@media (max-width: 640px) {{ .st-key-nc_route [class*="st-key-nc_sub_"] {{ margin-left: 0; border-left: 0; }} }}
/* вибір пари в «Сумісності»: довгі підписи кнопок переносяться на другий рядок, а не обрізаються (26.11.2026) */
/* те саме для кнопок «Скласти огляд року» й «Розрахувати соляр» поруч із полями (регрешн 09.12.2026) */
.st-key-nc_syn_pick button p, .st-key-nc_syn_pick button div,
.st-key-nc_year_form button p, .st-key-nc_year_form button div,
.st-key-nc_solar_form button p, .st-key-nc_solar_form button div {{ white-space: normal !important;
  overflow: visible !important; text-overflow: clip !important; line-height: 1.2; }}
.st-key-nc_syn_pick button, .st-key-nc_year_form button, .st-key-nc_solar_form button {{ height: auto;
  min-height: 2.5rem; }}
</style>"""


# --- «Ваш місяць»: календар на 30 днів (06.12.2026) ---------------------------------------------------------
MONTH_NATURE_COLOR = {"soft": "#4ea68f", "conj": "#8a6bc9", "hard": "#d0605e"}    # як на графіку року
MONTH_WEEKDAYS = ["понеділок", "вівторок", "середа", "четвер", "п'ятниця", "субота", "неділя"]
MONTH_GEN = ["січня", "лютого", "березня", "квітня", "травня", "червня", "липня", "серпня", "вересня", "жовтня",
             "листопада", "грудня"]


def _month_marks(day, en=False):
    """Позначки в клітинці: кольорові крапки аспектів і значки особливих подій (en — підказки англійською,
    en="es" — іспанською, 28.12.2026, en="fr" — французькою, 02.01.2027)."""
    dots = "".join(f'<i class="nc-md-dot" style="background:{MONTH_NATURE_COLOR[e["nature"]]}"></i>'
                   for e in day["events"] if e["kind"] == "transit")
    icons = []
    for e in day["events"]:
        if e["kind"] == "lunation":
            name = (("Luna nueva", "Luna llena") if en == "es" else ("Nouvelle lune", "Pleine lune") if en == "fr" else ("New Moon", "Full Moon") if en
                    else ("Молодик", "Повня"))[e["lunation"] != "new"]
            icons.append(f'<b title="{name}">'
                         f'{"●" if e["lunation"] == "new" else "○"}</b>')
        elif e["kind"] == "station":
            icons.append(f'<b title="{html.escape(e["title"])}">{"℞" if e["station"] == "retro" else "D"}</b>')
        elif e["kind"] == "ingress":
            icons.append(f'<b title="{html.escape(e["title"])}">{glyphs.g(glyphs.PLANET["Sun"])}→</b>')
    return dots, "".join(icons)


def _sign_loc(sign):
    """«у Стрільці» — для підказки клітинки календаря без дому (карта без часу народження)."""
    import interpret
    return interpret.SIGN_LOC.get(sign, "")


def month_html(month, today=None, free=False, texts=None):
    """Календар-сітка: клік на день показує під календарем його події. Без скриптів: прихований перемикач
    (radio) на кожен день і правила CSS «:checked», тож працює й на телефоні. free — лише назви подій."""
    texts = texts or {}
    days = month["days"]
    en = month.get("en", False)            # англійський календар (en_month, 22.12.2026)
    es = month.get("lang") == "es"         # іспанський (es_month, 28.12.2026): ті самі місця, свої слова
    if es:
        import texts_library_es as texts_library_en
        import texts_month_es as TME
        import texts_seo_es as texts_seo_en
        nth = str
        en = "es"
    elif month.get("lang") == "fr":        # французький (fr_month, 02.01.2027)
        import texts_library_fr as texts_library_en
        import texts_month_fr as TME
        import texts_seo_fr as texts_seo_en
        nth = str
        en = "fr"
    elif en:
        import texts_library_en
        import texts_month_en as TME
        import texts_seo_en
        from en_reading import nth
    chosen = next((i for i, d in enumerate(days) if d["day"] == today), 0)
    radios, cells, panels, rules = [], [], [], []

    def moon_title(d):
        """Підказка клітинки: дім карти, яким іде Місяць (без часу народження — знак Місяця неба)."""
        if en:
            return (TME.MOON_IN_HOUSE.format(h=nth(d["moon_house"])) if d["moon_house"] else
                    TME.MOON_IN_SIGN.format(loc=texts_library_en.SIGN_LOC.get(d.get("moon_sign"), "")))
        return (f"Місяць у вашому {d['moon_house']}-му домі" if d["moon_house"] else
                f"Місяць {_sign_loc(d.get('moon_sign'))}")
    lead = days[0]["day"].weekday()
    cells += ['<div class="nc-md-blank"></div>'] * lead
    for i, d in enumerate(days):
        day = d["day"]
        rid = f"nc-md-{i}"
        radios.append(f'<input type="radio" name="nc-md" id="{rid}" class="nc-md-radio"'
                      f'{" checked" if i == chosen else ""}>')
        dots, icons = _month_marks(d, en)
        mon = (texts_seo_en.MONTHS_NOM if en else MONTH_GEN)[day.month - 1][:4 if en == "fr" else 3]
        month_name = f'<span class="nc-md-mon">{mon}</span>' if (i == 0 or day.day == 1) else ""
        today_cls = " nc-md-today" if day == today else ""
        cells.append(f'<label for="{rid}" class="nc-md-cell{today_cls}" title="{day.strftime("%d.%m.%Y")}">'
                     f'<span class="nc-md-num">{day.day}{month_name}</span>'
                     + (f'<span class="nc-md-moon" title="{moon_title(d)}">'
                        f'{glyphs.g(glyphs.PLANET["Moon"])} {d["moon_house"]}</span>' if d["moon_house"] else
                        # без часу народження дому немає — лише знак Місяця неба (notime.py)
                        f'<span class="nc-md-moon" title="{moon_title(d)}">'
                        f'{glyphs.g(glyphs.PLANET["Moon"])} {glyphs.g(glyphs.SIGN.get(d.get("moon_sign"), ""))}</span>')
                     + f'<span class="nc-md-marks">{dots}{icons}</span></label>')
        head = (f'{TME.WEEKDAYS_FULL[day.weekday()].capitalize()}, {day.day} de {texts_seo_en.MONTHS_LOW[day.month - 1]}'
                if es else
                f'{TME.WEEKDAYS_FULL[day.weekday()].capitalize()} {texts_seo_en.day_text(day, day.year)}' if en == "fr" else
                f'{TME.WEEKDAYS_FULL[day.weekday()]}, {texts_seo_en.MONTHS_NOM[day.month - 1]} {day.day}' if en
                else f'{MONTH_WEEKDAYS[day.weekday()].capitalize()}, {day.day} {MONTH_GEN[day.month - 1]}')
        body = [f'<p class="nc-md-moontext">{html.escape(d["moon"])}</p>']
        if not d["events"]:
            body.append(f'<p class="nc-md-quiet">{html.escape(texts.get("quiet", ""))}</p>')
        elif free:
            body.append('<ul class="nc-md-list">' + "".join(
                f'<li>{title_html(e["title"])}</li>' for e in d["events"]) + "</ul>")
        else:
            seen = set()
            body += [item_html(e, first=(n == 0), seen=seen) for n, e in enumerate(d["events"])]
        panels.append(f'<div class="nc-md-panel nc-md-p{i}"><h4 class="nc-md-head">{html.escape(head)}</h4>'
                      f'{"".join(body)}</div>')
        rules.append(f'#{rid}:checked ~ .nc-md-panels .nc-md-p{i} {{ display: block; }}'
                     f'#{rid}:checked ~ .nc-md-grid label[for="{rid}"] {{ box-shadow: 0 0 0 2px {ACCENT}; '
                     f'background: {SOFT}; }}')
    week = "".join(f'<div class="nc-md-wd">{w}</div>' for w in texts.get("weekdays", []))
    legend = "".join(f'<span><i class="nc-md-dot" style="background:{MONTH_NATURE_COLOR[k]}"></i>{html.escape(v)}</span>'
                     for k, v in texts.get("legend", []))
    # «☽ 2» у клітинці — дім карти, яким іде Місяць (без часу народження — знак Місяця неба), 10.12.2026
    moon = glyphs.g(glyphs.PLANET["Moon"])
    with_house = any(d["moon_house"] for d in days)
    words = ((TME.LEGEND_MOON_HOUSE, TME.LEGEND_MOON_SIGN, TME.LEGEND_NEW, TME.LEGEND_FULL, TME.LEGEND_STATION,
              TME.LEGEND_INGRESS) if en else
             ("номер дому вашої карти, яким іде Місяць", "знак, у якому Місяць", "молодик", "повня",
              "планета змінює напрямок", "Сонце переходить у ваш наступний дім"))
    legend = (f'<span><b>{moon} 2</b> {words[0]}</span>' if with_house else
              f'<span><b>{moon} {glyphs.g(glyphs.SIGN["Ari"])}</b> {words[1]}</span>') + legend
    legend += (f'<span><b>●</b> {words[2]}</span><span><b>○</b> {words[3]}</span>'
               f'<span><b>℞ / D</b> {words[4]}</span>')
    if any(e["kind"] == "ingress" for d in days for e in d["events"]):
        legend += f'<span><b>{glyphs.g(glyphs.PLANET["Sun"])}→</b> {words[5]}</span>'
    return (f'<style>{"".join(rules)}</style><div class="nc-month">'
            f'<p class="nc-md-hint">{html.escape(texts.get("hint", ""))}</p>'
            f'{"".join(radios)}<div class="nc-md-legend">{legend}</div>'
            f'<div class="nc-md-grid">{week}{"".join(cells)}</div>'
            f'<div class="nc-md-panels">{"".join(panels)}</div></div>')


# «Ваш місяць» (15.12.2026, правка користувачки: «при кліку на будь-який день сторінка стрибає наверх»): клік на
# підпис дня фокусує прихований radio, а він — position: fixed у блоці зі «склом» (backdrop-filter робить такий
# блок точкою відліку), тож браузер гортав до верху календаря. Скрипт сам ставить checked — без фокуса й прокрутки.
# Без скриптів календар працює, як і раніше.
MONTH_SCRIPT = """<script>
if (!window.__ncMonthDays) {
  window.__ncMonthDays = true;
  document.addEventListener('click', function (e) {
    var cell = e.target.closest ? e.target.closest('label.nc-md-cell[for]') : null;
    if (!cell) return;
    var radio = document.getElementById(cell.getAttribute('for'));
    if (!radio) return;
    e.preventDefault();
    radio.checked = true;
  }, true);
}
</script>"""


MONTH_CSS = f"""<style>
.nc-month {{ margin-top: .4rem; }}
/* фіксоване положення: фокус на перемикачі не прокручує сторінку вгору після кліку на день */
.nc-md-radio {{ position: fixed; top: 0; left: -200vw; opacity: 0; pointer-events: none; width: 1px; height: 1px; }}
.nc-md-hint {{ color: {MUTED}; font-size: .9rem; margin: 0 0 .4rem; }}
.nc-md-legend {{ display: flex; flex-wrap: wrap; gap: .3rem 1rem; font-size: .82rem; color: {MUTED}; margin-bottom: .55rem; }}
.nc-md-legend span {{ display: inline-flex; align-items: center; gap: .3rem; }}
.nc-md-grid {{ display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: .3rem; }}
.nc-md-wd {{ text-align: center; font-size: .78rem; color: {MUTED}; padding-bottom: .1rem; }}
.nc-md-cell {{ display: flex; flex-direction: column; gap: .15rem; min-height: 4.4rem; padding: .35rem .4rem;
  border: 1px solid {LINE}; border-radius: 10px; background: {CARD}; cursor: pointer; transition: box-shadow .15s; }}
.nc-md-cell:hover {{ box-shadow: 0 0 0 1px {ACCENT}; }}
.nc-md-today .nc-md-num {{ color: {ACCENT}; }}
.nc-md-num {{ font-weight: 600; font-size: .95rem; color: {INK}; }}
.nc-md-mon {{ font-weight: 400; font-size: .72rem; color: {MUTED}; margin-left: .2rem; }}
.nc-md-moon {{ font-size: .75rem; color: {MUTED}; font-family: {SYMBOL_FONT}, inherit; }}
.nc-md-marks {{ display: flex; flex-wrap: wrap; align-items: center; gap: .18rem; font-size: .78rem; color: {INK}; }}
.nc-md-marks b {{ font-weight: 600; font-family: {SYMBOL_FONT}, inherit; }}
.nc-md-dot {{ display: inline-block; width: .55rem; height: .55rem; border-radius: 50%; }}
.nc-md-blank {{ min-height: 4.4rem; }}
.nc-md-panel {{ display: none; margin-top: .9rem; padding-top: .2rem; }}
.nc-md-head {{ margin: .2rem 0 .4rem; font-size: 1.1rem; }}
.nc-md-moontext {{ color: {TEXT}; margin: 0 0 .5rem; padding: .5rem .75rem; background: {SOFT2}; border-radius: 10px; }}
.nc-md-quiet {{ color: {MUTED}; }}
.nc-md-list {{ margin: .2rem 0 .4rem 1.1rem; }}
@media (max-width: 640px) {{
  .nc-md-grid {{ gap: .18rem; }}
  .nc-md-cell, .nc-md-blank {{ min-height: 3.6rem; padding: .25rem .22rem; }}
  .nc-md-moon {{ font-size: .68rem; }}
  .nc-md-mon {{ display: none; }}
}}
</style>"""


# --- «Обране» й пошук (06.12.2026) -----------------------------------------------------------------------------

# Зірочка в куті пункту: float праворуч, тож заголовок обтікає її й нічого не перекриває. Значок — CSS (☆ / ★).
FAV_CSS = f"""<style>
.nc-fav-star {{ float: right; display: inline-flex; align-items: center; justify-content: center; width: 2.1rem;
  height: 2.1rem; margin: -.3rem -.35rem .15rem .6rem; border-radius: 50%; text-decoration: none !important;
  color: {MUTED} !important; font-size: 1.25rem; line-height: 1; cursor: pointer; transition: color .15s, background .15s; }}
.nc-fav-star::before {{ content: "☆"; font-family: 'Segoe UI Symbol', 'DejaVu Sans', sans-serif; }}
.nc-fav-star:hover, .nc-fav-star:focus-visible {{ color: {ACCENT} !important; background: {var("soft")}; outline: none; }}
.nc-fav-star:focus-visible {{ box-shadow: 0 0 0 2px {ACCENT}; }}
.nc-fav-star.nc-fav-on {{ color: {ACCENT} !important; }}
.nc-fav-star.nc-fav-on::before {{ content: "★"; }}
.st-key-nc_favbtns {{ display: none !important; }}
.st-key-nc_favs [data-testid="stExpander"] summary p, .st-key-nc_charts [data-testid="stExpander"] summary p {{
  font-weight: 600; }}
[class*="st-key-nc_favrow_"] {{ gap: .2rem !important; align-items: flex-start; flex-wrap: nowrap !important; }}
[class*="st-key-nc_favrow_"] > [class*="st-key-favopen_"] {{ flex: 1 1 auto !important; min-width: 0 !important;
  width: auto !important; }}
[class*="st-key-nc_favrow_"] > [class*="st-key-favdel_"] {{ flex: 0 0 auto !important; width: auto !important; }}
[class*="st-key-nc_favrow_"] button {{ min-height: 0; height: auto; padding: .15rem .25rem; justify-content: flex-start;
  text-align: left; }}
[class*="st-key-nc_favrow_"] button p, [class*="st-key-nc_favrow_"] button div {{ white-space: normal !important;
  overflow: visible !important; text-overflow: clip !important; text-align: left; overflow-wrap: anywhere;
  font-size: .9rem; line-height: 1.3; }}
[class*="st-key-nc_favrow_"] [class*="st-key-favdel_"] button p {{ color: {MUTED}; }}
.st-key-nc_favs [data-testid="stExpanderDetails"] {{ gap: .35rem; }}
.nc-fav-note {{ font-size: .8rem; color: {MUTED}; margin: -.45rem 0 .35rem .1rem; line-height: 1.3; }}
.nc-fav-kept {{ border-left: 3px solid {var("soft-line")}; padding: .1rem 0 .1rem .7rem; margin: .4rem 0; color: {TEXT}; }}
@media (prefers-reduced-motion: reduce) {{ .nc-fav-star {{ transition: none; }} }}
</style>"""

# Клік на зірочку: натискаємо приховану кнопку nc_favbtns з тим самим ідентифікатором (Python зберігає у файл
# і перемальовує сторінку); значок перемикається одразу, щоб клік було видно. Без HTML-тегів у тексті скрипта.
STAR_SCRIPT = """<script>
if (!window.__ncStars) {
  window.__ncStars = true;
  document.addEventListener('click', function (e) {
    var star = e.target.closest ? e.target.closest('a.nc-fav-star[data-nc-fav]') : null;
    if (!star) return;
    e.preventDefault();
    e.stopPropagation();
    var uid = star.getAttribute('data-nc-fav');
    var button = Array.prototype.find.call(document.querySelectorAll('.st-key-nc_favbtns button'), function (b) {
      return b.innerText.trim() === uid;
    });
    if (!button) return;
    var on = !star.classList.contains('nc-fav-on');
    star.classList.toggle('nc-fav-on', on);
    star.setAttribute('aria-pressed', on ? 'true' : 'false');
    button.click();
  }, true);
}
</script>"""

# Пошук чи обране відкрили пункт: знаходимо його за data-nc-id, розгортаємо «Показати всі», гортаємо й підсвічуємо.
# Починаємо із затримкою, щоб SCROLL_TOP_SCRIPT нового кроку вже відгортав сторінку на початок.
FLASH_SCRIPT = """<script>window.ncRunN = {n};   // номер робить скрипт щоразу новим (коментар англійською версією вирізається)
(function () {
  var uid = {uid};
  var tries = 0;
  setTimeout(function () {
    var seek = setInterval(function () {
      tries += 1;
      var item = Array.prototype.find.call(document.querySelectorAll('[data-nc-id]'), function (el) {
        return el.getAttribute('data-nc-id') === uid;
      });
      if (!item && tries < 50) return;
      clearInterval(seek);
      if (!item) return;
      for (var d = item.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) d.open = true;
      // нижче за плаваючу зірку «Думка дня» праворуч угорі: інакше вона накрила б зірочку пункту
      item.style.scrollMarginTop = window.innerWidth > 640 ? '10.5rem' : '6.5rem';
      item.scrollIntoView({behavior: 'smooth', block: item.offsetHeight > window.innerHeight * .6 ? 'start' : 'center'});
      document.querySelectorAll('.nc-flash').forEach(function (el) { el.classList.remove('nc-flash'); });
      void item.offsetWidth;
      item.classList.add('nc-flash');
    }, 100);
  }, 250);
})();
</script>"""


def flash_script(uid, n):
    return FLASH_SCRIPT.replace("{uid}", json.dumps(uid)).replace("{n}", str(n))


# Сторінка пошуку: поле, підсвічені збіги, картки результатів (кнопка-назва + уривок).
SEARCH_CSS = f"""<style>
mark.nc-hit {{ background: color-mix(in srgb, {ACCENT} 22%, transparent); color: inherit; padding: 0 .1em;
  border-radius: 3px; }}
.nc-search-section {{ font-family: {MONO}; font-size: .74rem; letter-spacing: .06em; text-transform: uppercase;
  color: {MUTED}; margin: 1.1rem 0 .1rem; }}
[class*="st-key-nc_hit_"] {{ border-top: 1px solid {LINE}; padding: .45rem 0 .55rem; gap: .1rem !important; }}
[class*="st-key-nc_hit_"] button {{ justify-content: flex-start; padding-left: 0; min-height: 0; }}
[class*="st-key-nc_hit_"] button p {{ font-weight: 600; text-align: left; font-size: 1rem; overflow-wrap: anywhere; }}
.nc-hit-text {{ color: {TEXT}; line-height: 1.55; margin: 0; overflow-wrap: anywhere; }}
.nc-hit-label {{ font-weight: 600; }}
.nc-search-note {{ color: {MUTED}; font-size: .9rem; margin: .2rem 0; }}
/* часті теми — у кілька рядків, а не однією стрічкою, обрізаною праворуч */
.st-key-search_topic div:has(> button) {{ flex-wrap: wrap !important; overflow: visible !important; row-gap: .45rem; }}
/* кнопка «Пошук» з 09.12.2026 — у меню сайту (site_menu), з підписом на будь-якому екрані */
</style>"""

# Пошук відкрито: курсор одразу в полі (одна дія — і можна писати).
SEARCH_FOCUS_SCRIPT = """<script>window.ncRunN = {n};   // номер робить скрипт щоразу новим (коментар англійською версією вирізається)
setTimeout(function () {
  var input = document.querySelector('.st-key-search_q input');
  // на телефоні не відкриваємо клавіатуру самі: вона закрила б підказки й теми
  if (input && !input.value && window.innerWidth > 640) input.focus();
}, 300);
</script>"""



# --- «Рік по місяцях» (06.12.2026, year.py) ---------------------------------------------------------------------

def year_month_html(item, seen):
    """Місяць огляду — звичайний пункт (абзаци, поради, «Чому так?») з якорем для стрічки місяців."""
    return f'<div class="nc-ym" id="{anchor(item["key"])}">{item_html(item, seen=seen)}</div>'


def year_strip_html(months):
    """Стрічка місяців угорі: назва й головна дата; клік гортає до місяця. Минулі — приглушені."""
    cells = []
    for m in months:
        name = m["title"].split(" · ")[0]
        cls = "nc-ys" + (" nc-ys-past" if m.get("past") else "") + (" nc-ys-now" if m.get("now") else "")
        head = html.escape(m.get("headline") or "")
        cells.append(f'<a class="{cls}" href="#{anchor(m["key"])}"><b>{html.escape(name)}</b>'
                     f'<span>{glyphs.decorate_html(head) if head else "—"}</span></a>')
    return f'<div class="nc-ystrip">{"".join(cells)}</div>'


def year_html(yr, texts):
    """Увесь огляд: стрічка, минулі місяці — в одному згорнутому блоці (розгортається), далі поточний і майбутні.
    Безкоштовна версія (yr["free"]): по місяцях лише дати й назви подій, поточний місяць — зразок, замок."""
    if yr.get("free"):
        rows = []
        for m in yr["months"]:
            events = "".join(f"<li>{glyphs.decorate_html(html.escape(t))}</li>" for t in m["events"]) \
                or f'<li class="nc-ym-none">{html.escape(texts["no_events"])}</li>'
            rows.append(f'<div class="nc-ym-free" id="{anchor(m["key"])}"><div class="nc-title">'
                        f'{html.escape(m["title"])}</div><ul>{events}</ul></div>')
        sample = ""
        if yr.get("sample"):
            sample = (f'<p class="nc-intro">{html.escape(texts["sample"])}</p>'
                      + year_month_html(yr["sample"], set()))
        return (year_strip_html(yr["months"]) + sample + locked_html(*yr["lock"])
                + '<div class="nc-ym-list">' + "".join(rows) + "</div>")
    seen = set()
    past = [m for m in yr["months"] if m["past"]]
    rest = [m for m in yr["months"] if not m["past"]]
    out = [year_strip_html(yr["months"])]
    if past:
        out.append(f'<details class="nc-ym-past" id="nc-ym-past"><summary>'
                   f'{html.escape(texts["past"].format(n=len(past)))}</summary>'
                   + "".join(year_month_html(m, seen) for m in past) + "</details>")
    out += [year_month_html(m, seen) for m in rest]
    return "".join(out)


YEAR_CSS = f"""<style>
.nc-ystrip {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(9.5rem, 1fr)); gap: .35rem;
  margin: .3rem 0 1rem; }}
.nc-ys {{ display: flex; flex-direction: column; gap: .15rem; padding: .45rem .6rem; border: 1px solid {LINE};
  border-radius: 10px; background: {CARD}; text-decoration: none !important; color: {TEXT} !important;
  font-size: .8rem; line-height: 1.3; }}
.nc-ys b {{ font-family: {MONO}; font-size: .74rem; letter-spacing: .06em; text-transform: uppercase; color: {INK}; }}
.nc-ys:hover {{ box-shadow: 0 0 0 1px {ACCENT}; }}
.nc-ys-past {{ opacity: .62; }}
.nc-ys-now {{ box-shadow: inset 3px 0 0 {ACCENT}; }}
.nc-ym {{ scroll-margin-top: 5.5rem; }}
.nc-ym-past {{ margin: .2rem 0 1rem; border: 1px solid {LINE}; border-radius: 12px; padding: .2rem .8rem; }}
.nc-ym-past > summary {{ cursor: pointer; padding: .45rem 0; color: {MUTED}; font-weight: 600; }}
.nc-ym-free {{ border-top: 1px solid {LINE}; padding: .6rem 0 .3rem; scroll-margin-top: 5.5rem; }}
.nc-ym-free ul {{ margin: .3rem 0 .2rem 1.1rem; }}
.nc-ym-none {{ color: {MUTED}; list-style: none; margin-left: -1.1rem; }}
/* телефон і вузький вміст: три колонки, лише назви місяців (головна дата — у картці місяця) */
@media (max-width: 640px) {{ .nc-ystrip {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
  .nc-ys span {{ display: none; }} .nc-ys {{ padding: .4rem .45rem; }} }}
html.nc-tight .nc-ystrip {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
html.nc-tight .nc-ys span {{ display: none; }}
</style>"""


# Зміст угорі кроку (toc_html): клік на назву — гортаємо до пункту з тим самим data-nc-toc, розгорнувши «Показати всі»,
# і коротко підсвічуємо його. Слухач на document (посилань ще немає, коли скрипт запускається). Без HTML-тегів у тексті
# скрипту: такий скрипт Streamlit мовчки не запускає.
TOC_SCRIPT = """<script>
(function () {
  if (window.ncTocReady) return;
  window.ncTocReady = true;
  // на телефоні й у вузькій колонці зміст спершу згорнутий (10.12.2026): відкритий займав майже екран.
  // Кожен новий зміст згортається один раз; далі людина відкриває й закриває його сама.
  function fold() {
    var narrow = window.innerWidth <= 640 || document.documentElement.classList.contains('nc-tight');
    document.querySelectorAll('details.nc-toc').forEach(function (d) {
      if (d.dataset.ncFolded) return;
      d.dataset.ncFolded = '1';
      if (narrow) d.open = false;
    });
  }
  fold();
  new MutationObserver(fold).observe(document.body, {childList: true, subtree: true});
  document.addEventListener('click', function (e) {
    var link = e.target.closest && e.target.closest('[data-nc-toc-go]');
    if (!link) return;
    e.preventDefault();
    var n = link.getAttribute('data-nc-toc-go');
    var item = Array.prototype.find.call(document.querySelectorAll('[data-nc-toc]'), function (el) {
      return el.getAttribute('data-nc-toc') === n;
    });
    if (!item) return;
    for (var d = item.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) d.open = true;
    item.style.scrollMarginTop = window.innerWidth > 640 ? '5.5rem' : '4.5rem';
    item.scrollIntoView({behavior: 'smooth', block: 'start'});
    if (item.classList.contains('nc-item')) {
      document.querySelectorAll('.nc-flash').forEach(function (el) { el.classList.remove('nc-flash'); });
      void item.offsetWidth;
      item.classList.add('nc-flash');
    }
  }, true);
})();
</script>"""

TOC_CSS = f"""<style>
.nc-toc {{ border: 1px solid {LINE}; border-radius: 12px; padding: .55rem .9rem .6rem; margin: 0 0 1.1rem;
  background: {SOFT}; }}
.nc-toc > summary {{ cursor: pointer; font-family: {MONO}; font-size: .74rem; letter-spacing: .06em;
  text-transform: uppercase; color: {MUTED}; }}
.nc-toc ol {{ margin: .45rem 0 0; padding-left: 1.4rem; columns: 2 16rem; column-gap: 1.6rem; }}
.nc-toc li {{ margin: .12rem 0; break-inside: avoid; font-size: .93rem; line-height: 1.35; }}
.nc-toc-link {{ color: inherit; text-decoration: none; border-bottom: 1px dotted {MUTED}; }}
.nc-toc-link:hover {{ color: {ACCENT}; border-bottom-color: {ACCENT}; }}
.nc-minor {{ scroll-margin-top: 5.5rem; }}
/* сторінка «Прогнози · З чого почати»: рядок на прогноз — назва, «про що він», кнопка */
[class*="st-key-nc_fc_"] {{ border-top: 1px solid {LINE}; padding: .65rem 0; gap: 1rem !important; }}
[class*="st-key-nc_fc_"] {{ flex-wrap: nowrap !important; }}
[class*="st-key-nc_fc_"] > :first-child {{ flex: 1 1 0 !important; min-width: 0; width: auto !important; }}
[class*="st-key-nc_fc_"] > :last-child {{ flex: 0 0 auto !important; width: auto !important; }}
.nc-fc-name {{ font-weight: 600; font-size: 1.05rem; }}
.nc-fc-line {{ color: {MUTED}; font-size: .93rem; line-height: 1.4; margin-top: .1rem; }}
/* список прогнозів у лівій панелі: правила кнопок маршруту не мають розтягувати стрілку списку */
.st-key-nc_route [data-testid="stSelectbox"] button {{ width: auto !important; min-height: 0 !important;
  flex: 0 0 auto !important; padding: 0 .3rem !important; background: transparent !important; border: 0 !important; }}
.st-key-nc_route [data-testid="stSelectbox"] input {{ flex: 1 1 auto; min-width: 0; width: 100% !important; }}
.st-key-nc_sub_forecasts [data-testid="stCaptionContainer"] {{ margin: -.2rem 0 .2rem; }}
.nc-tight .nc-toc ol {{ columns: 1; }}
@media (max-width: 640px) {{ .nc-toc ol {{ columns: 1; }} }}
</style>"""


# «Картинка вашої карти» (11.12.2026): картинка й стандартна кнопка «Поділитися» — вікно системи (Web Share API:
# месенджери, пошта, нотатки). Якщо браузер не вміє ділитися файлами — картинка просто завантажується.
# У тексті скрипту немає HTML-тегів (інакше Streamlit його мовчки не запустить).
SHARE_ICON = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
              "stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>"
              "<circle cx='18' cy='5' r='3'/><circle cx='6' cy='12' r='3'/><circle cx='18' cy='19' r='3'/>"
              "<path d='M8.6 13.5l6.8 4M15.4 6.5l-6.8 4'/></svg>").replace("<", "%3C").replace(">", "%3E")  # st.html вирізає <svg
SAVE_ICON = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
             "stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>"
             "<path d='M12 4v11M7 10l5 5 5-5M5 20h14'/></svg>").replace("<", "%3C").replace(">", "%3E")
SHARE_SCRIPT = """<script>
(function () {
  if (window.__ncShare) return; window.__ncShare = true;
  function save(url, file) {
    var a = document.createElement('a'); a.href = url; a.download = file;
    document.body.appendChild(a); a.click(); a.remove();
  }
  // клік по картинці — вона більшою у вікні поверх сторінки; закривається кліком будь-де чи Escape
  function closeZoom() { var z = document.getElementById('nc-zoom'); if (z) z.remove(); }
  function zoom(img) {
    closeZoom();
    var z = document.createElement('div'); z.id = 'nc-zoom'; z.setAttribute('role', 'dialog');
    z.setAttribute('aria-modal', 'true');
    var big = document.createElement('img'); big.src = img.src; big.alt = img.alt;
    var x = document.createElement('button'); x.type = 'button'; x.className = 'nc-zoom-x';
    x.textContent = '×'; x.setAttribute('aria-label', img.getAttribute('data-nc-close') || '×');
    z.appendChild(big); z.appendChild(x); document.body.appendChild(z);
    x.focus({preventScroll: true});
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeZoom();
    if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches('[data-nc-zoom]')) {
      e.preventDefault(); zoom(e.target);
    }
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('#nc-zoom')) { closeZoom(); return; }
    var pic = e.target.closest && e.target.closest('[data-nc-zoom]');
    if (pic) { e.preventDefault(); zoom(pic); return; }
    var s = e.target.closest && e.target.closest('[data-nc-save]');
    if (s) {
      e.preventDefault();
      var im = s.closest('.nc-share').querySelector('img');
      if (im) save(im.src, s.getAttribute('data-nc-file') || 'natal.png');
      return;
    }
    var b = e.target && e.target.closest && e.target.closest('[data-nc-share]');
    if (!b) return;
    e.preventDefault();
    var box = b.closest('.nc-share'), img = box && box.querySelector('img');
    if (!img) return;
    var file = b.getAttribute('data-nc-file') || 'natal.png', text = b.getAttribute('data-nc-text') || '';
    fetch(img.src).then(function (r) { return r.blob(); }).then(function (blob) {
      var f = new File([blob], file, {type: 'image/png'});
      if (navigator.canShare && navigator.canShare({files: [f]})) {
        return navigator.share({files: [f], title: text, text: text}).catch(function () {});
      }
      save(img.src, file);
    });
  });
})();
</script>"""
SHARE_CSS = f"""<style>
/* ширина 191px = 340px (найбільше мале коло) × 9/16: картинка-сторіз тієї ж висоти, що й коло */
.nc-share {{ display: flex; flex-direction: column; align-items: stretch; gap: .55rem; width: min(100%, 191px);
  margin: 0 auto; }}
.nc-share img {{ border-radius: 14px; box-shadow: 0 8px 28px rgba(0,0,0,.18); width: 100%; height: auto;
  display: block; cursor: zoom-in; }}
.nc-share img:focus-visible {{ outline: 2px solid {ACCENT}; outline-offset: 3px; }}
/* 15.12.2026 (правка користувачки): кнопки — круглими значками просто на картинці, внизу праворуч, щоб не
   займали місця між картинкою й текстом; підписи сховані з очей, але є для читачів екрана й у підказці */
.nc-share {{ position: relative; }}
.nc-share-row {{ position: absolute; right: .45rem; bottom: .45rem; display: flex; gap: .35rem; }}
.nc-share-row .nc-share-btn {{ width: 2.3rem; height: 2.3rem; padding: 0; justify-content: center; gap: 0;
  background: rgba(20,16,32,.62) !important; color: #fff !important; border: 1px solid rgba(255,255,255,.35) !important;
  -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); box-shadow: 0 2px 8px rgba(0,0,0,.25) !important; }}
.nc-share-row .nc-share-btn:hover {{ background: rgba(20,16,32,.82) !important; filter: none; }}
.nc-share-row .nc-share-ico, .nc-share-row .nc-save-ico {{ width: 1.05rem; height: 1.05rem; }}
.nc-share-row .nc-sr {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0);
  white-space: nowrap; }}
.nc-share-save {{ background: {var('card')} !important; color: {var('ink')} !important;
  border: 1px solid {var('soft-line')} !important; box-shadow: none !important; }}
.nc-save-ico {{ width: 1rem; height: 1rem; background: currentColor;
  -webkit-mask: url("{SAVE_ICON}") center / contain no-repeat; mask: url("{SAVE_ICON}") center / contain no-repeat; }}
#nc-zoom {{ position: fixed; inset: 0; z-index: 1000100; background: rgba(12,10,24,.82); display: flex;
  align-items: center; justify-content: center; padding: 3vh 3vw; cursor: zoom-out; }}
#nc-zoom img {{ max-width: 94vw; max-height: 94vh; border-radius: 16px; box-shadow: 0 20px 60px rgba(0,0,0,.5); }}
.nc-zoom-x {{ position: absolute; top: 1rem; right: 1rem; width: 2.6rem; height: 2.6rem; border-radius: 50%;
  border: 0; background: rgba(255,255,255,.9); color: #222; font-size: 1.5rem; line-height: 1; cursor: pointer; }}
/* поки картинка малюється: зірочки по спіралі з центру (той самий розмір, що й картинка) */
.nc-share-wait {{ position: relative; aspect-ratio: 9 / 16; width: min(100%, 191px); margin: 0 auto;
  border-radius: 14px; overflow: hidden; container-type: inline-size; border: 1px solid {var('soft-line')};
  background: radial-gradient(circle at 50% 45%, color-mix(in srgb, {ACCENT} 14%, transparent), transparent 70%); }}
.nc-share-wait i {{ position: absolute; left: 50%; top: 45%; font-style: normal; line-height: 1; color: {ACCENT};
  font-size: var(--s); opacity: 0; animation: ncSpiral 3.2s linear infinite; animation-delay: var(--d); }}
.nc-share-wait p {{ position: absolute; left: 0; right: 0; bottom: .7rem; margin: 0; padding: 0 .6rem;
  text-align: center; font-size: .78rem; color: {var('muted')}; }}
@keyframes ncSpiral {{
  0% {{ transform: translate(-50%, -50%) rotate(0deg) translateX(0) rotate(0deg) scale(.3); opacity: 0; }}
  12% {{ opacity: 1; }}
  80% {{ opacity: .9; }}
  100% {{ transform: translate(-50%, -50%) rotate(600deg) translateX(46cqw) rotate(-600deg) scale(1.15); opacity: 0; }}
}}
@media (prefers-reduced-motion: reduce) {{
  .nc-share-wait i {{ animation: none; opacity: .7;
    transform: translate(-50%, -50%) rotate(calc(var(--s) * 300deg)) translateX(calc(var(--s) * 25cqw)); }}
}}
.nc-share-btn {{ display: inline-flex; align-items: center; gap: .55rem; padding: .6rem 1.15rem; border-radius: 999px;
  border: 0; cursor: pointer; background: {var('on')}; color: {var('on-text')};
  font: 600 .95rem 'IBM Plex Sans', sans-serif; box-shadow: 0 3px 10px rgba(0,0,0,.14); }}
.nc-share-btn:hover {{ filter: brightness(1.08); }}
.nc-share-btn:focus-visible {{ outline: 2px solid {ACCENT}; outline-offset: 3px; }}
.nc-share-ico {{ width: 1.1rem; height: 1.1rem; background: currentColor;
  -webkit-mask: url("{SHARE_ICON}") center / contain no-repeat; mask: url("{SHARE_ICON}") center / contain no-repeat; }}
</style>"""


def share_html(png, file):
    """Картинка карти на «Портреті» (15.12.2026): клік — більшою у вікні; на ній унизу — значки «Завантажити» й «Поділитися».
    Обидві кнопки працюють у браузері, без звернення до сервера (SHARE_SCRIPT)."""
    import base64
    import share_card as S
    src = "data:image/png;base64," + base64.b64encode(png).decode("ascii")
    return (SHARE_CSS + f'<div class="nc-share"><img src="{src}" alt="{html.escape(S.UI_SHARE_TEXT)}" '
            f'title="{html.escape(S.UI_ZOOM_HINT)}" data-nc-zoom data-nc-close="{html.escape(S.UI_ZOOM_CLOSE)}" '
            f'tabindex="0" role="button">'
            f'<div class="nc-share-row">'
            f'<button type="button" class="nc-share-btn nc-share-save" data-nc-save data-nc-file="{html.escape(file)}" '
            f'title="{html.escape(S.UI_SAVE_HINT)}" aria-label="{html.escape(S.UI_SAVE)}">'
            f'<span class="nc-save-ico" aria-hidden="true"></span><span class="nc-sr">{html.escape(S.UI_SAVE)}</span></button>'
            f'<button type="button" class="nc-share-btn" data-nc-share data-nc-file="{html.escape(file)}" '
            f'data-nc-text="{html.escape(S.UI_SHARE_TEXT)}" title="{html.escape(S.UI_SHARE_HINT)}" '
            f'aria-label="{html.escape(S.UI_SHARE)}">'
            f'<span class="nc-share-ico" aria-hidden="true"></span><span class="nc-sr">{html.escape(S.UI_SHARE)}</span>'
            f'</button></div></div>'
            + SHARE_SCRIPT)


# Поки картинка малюється — зірочки різного розміру й форми розкручуються по спіралі з центру (15.12.2026)
WAIT_STARS = [("✦", 1.3), ("✧", .9), ("★", .75), ("·", 1.6), ("✶", 1.05), ("✦", .7), ("✩", 1.0), ("✷", .85),
              ("✦", 1.15), ("⋆", 1.4), ("✧", .65), ("★", 1.0), ("✶", .8), ("✦", .95), ("·", 1.3), ("✩", .75)]


def share_wait_html(text):
    n = len(WAIT_STARS)
    stars = "".join(f'<i style="--d:-{k * 3.2 / n:.2f}s;--s:{size}rem">{ch}</i>'
                    for k, (ch, size) in enumerate(WAIT_STARS))
    return (SHARE_CSS + f'<div class="nc-share-wait" role="status" aria-label="{html.escape(text)}">{stars}'
            f'<p>{html.escape(text)}</p></div>')
