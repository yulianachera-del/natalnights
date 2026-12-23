"""Зоряне небо під сайтом: туманності, галактики, скупчення й зорі, що рухаються, комети й стилізовані сузір'я.

Лише оформлення (до розрахунків карти не має стосунку). З 11.12.2026 (правка користувачки: «скупчення виглядають
штучно, однаково — візьми за приклад ці картинки») небо — власні малюнки в static/sky (їх малює tools/sky_art.py
з фіксованим «зерном»; самі зразки — чужі фото, у відкритий код їх не кладемо). Темна тема — нічне небо з
блакитними, теплими й бірюзовими туманностями; світла — пастельне (лаванда, рожеве, блакитне, золотий пил).
Темна рухається швидше за світлу; з системним «зменшити рух» — нерухоме.

Шари (позаду всього вмісту, не перехоплюють кліків):
  .stApp                         — запасний колір тла (поки картинка вантажиться);
  .stApp::before                 — тло-картинка й сузір'я, повільно пливе й наближається;
  .stApp::after                  — прозора плитка тьмяніших зір, безшовно дрейфує по діагоналі;
  [stAppViewContainer]::before   — плитка яскравих зір, дрейфує швидше й мерехтить;
  .nc-cosmos (COSMOS_SCRIPT)     — кольорове сяйво, галактики, що обертаються, комети.
"""
import base64

TILE = 1200                          # плитки зір static/sky/stars-*.png і bright-*.png (дрейф на плитку — безшовний)
SKY_URL = "app/static/sky"          # адреса картинок (config.toml: enableStaticServing)
SKY_W, SKY_H = 1600, 1000            # полотно сузір'їв

# Стилізовані обриси відомих сузір'їв (декоративні, не астрономічні координати): точки 0–100 і з'єднання.
CONSTELLATIONS = {
    "Велика Ведмедиця": ([(0, 12), (14, 8), (26, 14), (38, 18), (42, 32), (60, 34), (62, 18)],
                         [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3)]),
    "Кассіопея": ([(0, 10), (12, 26), (24, 14), (36, 28), (50, 12)], [(0, 1), (1, 2), (2, 3), (3, 4)]),
    "Оріон": ([(10, 0), (34, 4), (16, 26), (22, 28), (28, 30), (8, 54), (36, 56), (22, -10)],
              [(0, 7), (7, 1), (0, 2), (1, 4), (2, 3), (3, 4), (2, 5), (4, 6)]),
    "Лебідь": ([(30, 0), (30, 20), (30, 44), (30, 62), (6, 16), (54, 22)],
               [(0, 1), (1, 2), (2, 3), (4, 1), (1, 5)]),
    "Ліра": ([(10, 0), (14, 14), (26, 16), (22, 32), (10, 30)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 1)]),
    "Лев": ([(0, 30), (10, 20), (18, 8), (30, 4), (40, 12), (44, 26), (64, 34), (88, 30), (66, 46)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 5)]),
}
PLACES = {"Велика Ведмедиця": (120, 110, 3.2), "Кассіопея": (1180, 80, 3.0), "Оріон": (260, 560, 3.4),
          "Лебідь": (1320, 470, 3.2), "Ліра": (820, 260, 2.6), "Лев": (720, 720, 3.0)}
PLEIADES = [(0, 0), (8, -4), (15, 2), (6, 9), (20, 10), (12, 15), (-4, 12)]   # скупчення «Стожари»

# Швидкість неба (11.12.2026, правка користувачки: «небо має рухатися помітно інтенсивніше… світлу тему так само,
# але трохи менш динамічною»): тривалості анімацій у секундах і комети (тривалість циклу кожної).
MOTION = {
    "dark": {"drift": 150, "drift_big": 95, "breathe": 36, "twinkle": 3.2, "nebula": 46, "galaxy": 70,
             "comets": (7, 11, 16, 23, 29)},
    "light": {"drift": 230, "drift_big": 150, "breathe": 55, "twinkle": 4.8, "nebula": 70, "galaxy": 110,
              "comets": (13, 21, 33)},
}
# Шар .nc-cosmos (COSMOS_SCRIPT): м'яке кольорове сяйво, що пливе й переливається (x %, y %, розмір vmax, колір),
# галактики-картинки, що обертаються у своїй площині (x %, y %, розмір vmax, кут, нахил, непрозорість), комети.
COSMOS = {
    "dark": {
        "nebulae": [(16, 22, 44, "rgba(150,80,210,.16)"), (82, 26, 40, "rgba(60,150,230,.14)"),
                    (30, 80, 46, "rgba(240,110,70,.12)")],
        "galaxies": [(92, 91, 22, -24, .42, .95), (5, 82, 12, 38, .55, .8)],   # 19.12.2026: не під заголовком і підписом кола
        "comet": "#ffffff", "tail": "rgba(190,215,255,.75)", "flash": "rgba(255,230,180,.9)",
    },
    "light": {
        "nebulae": [(16, 22, 44, "rgba(190,150,230,.20)"), (82, 26, 40, "rgba(150,200,240,.20)"),
                    (30, 80, 46, "rgba(245,170,205,.20)")],
        "galaxies": [(92, 91, 22, -24, .42, .7), (5, 82, 12, 38, .55, .6)],
        "comet": "#ffffff", "tail": "rgba(255,246,230,.9)", "flash": "rgba(236,196,120,.9)",
    },
}

PALETTE = {
    "light": {
        "sky": "#e2d6ec",
        "stars": ["#9a4a1c", "#b0703c", "#7a6650", "#c08a3e"], "small_op": (0.18, 0.4), "big_op": (0.3, 0.55),
        "line": "#ffffff", "line_op": 0.32, "node": "#ffffff", "glow": "#c08a3e",
        "nebulae": ["rgba(230,214,190,.45)", "rgba(236,220,198,.35)", "rgba(226,206,180,.35)",
                    "rgba(232,218,196,.3)"],
        "milky": "rgba(255,250,240,.35)",
    },
    "dark": {
        "sky": "#0c1226",
        "stars": ["#ffffff", "#dfe6ee", "#cfe0ff", "#f2d79b"], "small_op": (0.25, 0.6), "big_op": (0.45, 0.85),
        "line": "#cfe0ff", "line_op": 0.16, "node": "#e8ecf2", "glow": "#f2b84b",
        "nebulae": ["rgba(40,52,70,.35)", "rgba(60,48,30,.18)", "rgba(30,50,60,.2)",
                    "rgba(36,44,60,.25)"],
        "milky": "rgba(200,210,230,.04)",
    },
}


def _data_uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


def constellations(theme):
    p = PALETTE[theme]
    parts = []
    for name, (points, edges) in CONSTELLATIONS.items():
        ox, oy, k = PLACES[name]
        pts = [(ox + x * k, oy + y * k) for x, y in points]
        for a, b in edges:
            parts.append(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" '
                         f'stroke="{p["line"]}" stroke-opacity="{p["line_op"]}" stroke-width="1" '
                         f'stroke-linecap="round"/>')
        for x, y in pts:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.1" fill="{p["node"]}" fill-opacity=".75"/>'
                         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{p["node"]}" fill-opacity=".12"/>')
    ox, oy = 1010, 140                                  # Стожари
    for x, y in PLEIADES:
        parts.append(f'<circle cx="{ox + x * 1.6:.1f}" cy="{oy + y * 1.6:.1f}" r="1.7" fill="{p["node"]}" '
                     f'fill-opacity=".8"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{SKY_W}" height="{SKY_H}">'
            f'{"".join(parts)}</svg>')


def sky_css(theme):
    """CSS шарів неба для теми. Вміст сайту — над небом; шари не перехоплюють кліків."""
    m, u = MOTION[theme], SKY_URL
    return f"""
.stApp {{ background: {PALETTE[theme]["sky"]} fixed; }}
.stApp::before, .stApp::after, [data-testid="stAppViewContainer"]::before {{
  content: ""; position: fixed; pointer-events: none; will-change: transform; }}
.stApp::before {{ inset: -7%; z-index: 0;
  background: url("{_data_uri(constellations(theme))}") 0 0 / {SKY_W}px {SKY_H}px,
    url("{u}/sky-{theme}.webp") center / cover no-repeat;
  animation: ncSkyBreathe {m["breathe"]}s ease-in-out infinite alternate; }}
.stApp::after {{ top: 0; left: 0; width: calc(100% + {TILE}px); height: calc(100% + {TILE}px); z-index: 0;
  background: url("{u}/stars-{theme}.png") 0 0 / {TILE}px {TILE}px;
  animation: ncSkyDrift {m["drift"]}s linear infinite; }}
[data-testid="stAppViewContainer"] {{ z-index: 1; background: transparent; }}
[data-testid="stAppViewContainer"]::before {{ top: 0; left: 0; width: calc(100% + {TILE}px);
  height: calc(100% + {TILE}px); z-index: -1;
  background: url("{u}/bright-{theme}.png") {TILE // 3}px {TILE // 5}px / {TILE}px {TILE}px;
  animation: ncSkyDrift {m["drift_big"]}s linear infinite, ncSkyTwinkle {m["twinkle"]}s ease-in-out infinite alternate; }}
@keyframes ncSkyDrift {{ to {{ transform: translate3d(-{TILE}px, -{TILE}px, 0); }} }}
@keyframes ncSkyBreathe {{ from {{ transform: translate3d(0, 0, 0) scale(1); }}
  to {{ transform: translate3d(-3%, -2%, 0) scale(1.08); }} }}
@keyframes ncSkyTwinkle {{ from {{ opacity: 1; }} to {{ opacity: .5; }} }}
{cosmos_css(theme)}
@media (prefers-reduced-motion: reduce) {{
  .stApp::before, .stApp::after, [data-testid="stAppViewContainer"]::before {{ animation: none !important; }}
  .nc-cosmos * {{ animation: none !important; }}
  .nc-comet {{ display: none; }}
}}
"""


def cosmos_css(theme):
    """Шар .nc-cosmos: кольорове сяйво, що пливе й переливається, галактики, що обертаються у своїй площині
    (картинка galaxy-<тема>-N.png: обертання → нахил → кут), і комети, які пролітають і згорають спалахом."""
    c, m = COSMOS[theme], MOTION[theme]
    out = [".nc-cosmos { position: fixed; inset: 0; z-index: -1; pointer-events: none; overflow: hidden; }",
           ".nc-cosmos > * { position: absolute; pointer-events: none; will-change: transform, opacity; }"]
    for i, (x, y, size, color) in enumerate(c["nebulae"]):
        out.append(f".nc-neb-{i} {{ left: {x}%; top: {y}%; width: {size}vmax; height: {size * .72:.1f}vmax; "
                   f"margin: -{size / 2:.1f}vmax 0 0 -{size / 2:.1f}vmax; border-radius: 50%; "
                   f"background: radial-gradient(closest-side, {color}, transparent); "
                   f"animation: ncNebula{i % 2} {m['nebula'] + i * 7}s ease-in-out infinite alternate; "
                   f"animation-delay: -{i * 9}s; }}")
    for i, (x, y, size, angle, tilt, op) in enumerate(c["galaxies"]):
        out.append(f".nc-gal-{i} {{ left: {x}%; top: {y}%; width: {size}vmax; height: {size}vmax; "
                   f"margin: -{size / 2}vmax 0 0 -{size / 2}vmax; opacity: {op}; "
                   f"background: url('{SKY_URL}/galaxy-{theme}-{i}.png') center / contain no-repeat; "
                   f"--nc-a: {angle}deg; --nc-t: {tilt}; "
                   f"animation: ncGalaxy {m['galaxy'] * (3 + i)}s linear infinite{' reverse' if i % 2 else ''}; }}")
    for i, period in enumerate(m["comets"]):
        top, left = (8 + i * 17) % 60, 55 + (i * 23) % 45
        out.append(f".nc-comet-{i} {{ top: {top}%; left: {left}%; animation: ncComet {period}s linear infinite; "
                   f"animation-delay: -{period * (i * .37 % 1):.1f}s; }}")
    out.append(f""".nc-comet {{ width: 170px; height: 2px; border-radius: 2px; opacity: 0;
  background: linear-gradient(90deg, {c["comet"]}, {c["tail"]} 18%, transparent);
  transform: rotate(-32deg); transform-origin: 0 50%; }}
.nc-comet::before {{ content: ""; position: absolute; left: -3px; top: -3px; width: 8px; height: 8px; border-radius: 50%;
  background: {c["comet"]}; box-shadow: 0 0 10px 3px {c["tail"]}; }}
@keyframes ncComet {{
  0% {{ opacity: 0; transform: rotate(-32deg) translateX(0) scaleX(.4); }}
  2% {{ opacity: 1; }}
  10% {{ opacity: 1; transform: rotate(-32deg) translateX(-38vmax) scaleX(1); }}
  12% {{ opacity: 1; transform: rotate(-32deg) translateX(-44vmax) scaleX(.5);
        filter: drop-shadow(0 0 6px {c["flash"]}) brightness(1.8); }}
  14%, 100% {{ opacity: 0; transform: rotate(-32deg) translateX(-46vmax) scaleX(.1); }}
}}
@keyframes ncNebula0 {{ from {{ transform: translate3d(0, 0, 0) scale(1); filter: hue-rotate(0deg); }}
  to {{ transform: translate3d(6vw, 4vh, 0) scale(1.18); filter: hue-rotate(40deg); }} }}
@keyframes ncNebula1 {{ from {{ transform: translate3d(0, 0, 0) scale(1.1); filter: hue-rotate(0deg); }}
  to {{ transform: translate3d(-7vw, -5vh, 0) scale(.92); filter: hue-rotate(-35deg); }} }}
@keyframes ncGalaxy {{ from {{ transform: rotate(var(--nc-a)) scaleY(var(--nc-t)) rotate(0deg); }}
  to {{ transform: rotate(var(--nc-a)) scaleY(var(--nc-t)) rotate(360deg); }} }}""")
    return "\n".join(out)


# Елементи шару .nc-cosmos створює скрипт (CSS-псевдоелементів на всі туманності й комети не вистачає). Кладемо
# першим у stAppViewContainer: z-index -1 у його шарі — позаду вмісту, над тлом. У тексті скрипту немає HTML-тегів.
COSMOS_SCRIPT = """<script>
(function () {
  if (window.__ncCosmos) return; window.__ncCosmos = true;
  var KINDS = {neb: 3, gal: 2, comet: 5};
  function make() {
    var home = document.querySelector('[data-testid="stAppViewContainer"]');
    if (!home || home.querySelector(':scope > .nc-cosmos')) return;
    var box = document.createElement('div'); box.className = 'nc-cosmos'; box.setAttribute('aria-hidden', 'true');
    Object.keys(KINDS).forEach(function (k) {
      for (var i = 0; i < KINDS[k]; i++) {
        var el = document.createElement('i');
        el.className = (k === 'comet' ? 'nc-comet ' : '') + 'nc-' + k + '-' + i;
        box.appendChild(el);
      }
    });
    home.insertBefore(box, home.firstChild);
  }
  make(); setInterval(make, 1500);
})();
</script>"""
