"""Малює картинки неба для тла сайту (11.12.2026, правка користувачки: «скупчення зірок виглядають штучно, однаково —
візьми за приклад ці картинки»). Зразки — фото туманностей, галактик і пастельного неба, які вона надіслала; самі
фото чужі (частина — з водяним знаком фотобанку), а код сайту відкритий, тому тут — власні малюнки в тому ж дусі,
згенеровані з фіксованим «зерном» (щоразу ті самі).

Запуск (з папки проєкту):  ...\\natal-venv\\Scripts\\python.exe tools\\sky_art.py
Результат — static/sky/: тло кожної теми (sky-<тема>.webp), прозорі плитки зір, що пливуть (stars-<тема>.png,
bright-<тема>.png), і галактики (galaxy-<тема>-N.png), які повільно обертаються. Сайт лише показує ці файли.

Як влаштовано: туманності — фрактальний шум (спектр 1/f) зі «скрученими» координатами, щоб вийшли волокна й
пасма, а не плями; пил — темні прожилки з іншого шуму. Зорі — тисячі точок зі степеневим розподілом яскравості
(багато тьмяних, мало яскравих), кольори — від блакитного до помаранчевого за температурою, щільність більша в
Чумацькому Шляху й туманностях; найяскравіші — з ореолом і променями. Скупчення — розсіяні (за профілем Пламмера,
кожне іншого розміру, щільності й кольору) і одне кульове. Галактики — логарифмічні спіральні рукави з шумом.
"""
import os

import numpy as np
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "sky")
W, H = 2400, 1500          # тло (більше за екран: воно повільно пливе й наближається)
TILE = 1200                # плитки зір, що безшовно дрейфують


# ---------- шум ----------
def fractal(h, w, beta, rnd, wrap=False):
    """Фрактальний шум 0..1 зі спектром 1/f^beta (FFT, тож безшовний по краях)."""
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.fftfreq(w)[None, :]
    f = np.sqrt(fx * fx + fy * fy)
    f[0, 0] = 1
    spec = (rnd.normal(size=(h, w)) + 1j * rnd.normal(size=(h, w))) / f ** beta
    spec[0, 0] = 0
    n = np.real(np.fft.ifft2(spec))
    n -= n.min()
    return n / n.max()


def warp(field, dx, dy):
    """Зсуває кожну точку поля на (dx, dy) пікселів — з плям виходять волокна (білінійно, з загортанням)."""
    h, w = field.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x = (xx + dx) % w
    y = (yy + dy) % h
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    x1, y1 = (x0 + 1) % w, (y0 + 1) % h
    fx, fy = x - x0, y - y0
    return (field[y0, x0] * (1 - fx) * (1 - fy) + field[y0, x1] * fx * (1 - fy)
            + field[y1, x0] * (1 - fx) * fy + field[y1, x1] * fx * fy)


def wispy(h, w, rnd, beta=1.9, strength=90, ridged=False):
    base = fractal(h, w, beta, rnd)
    ox, oy = fractal(h, w, 1.6, rnd) - .5, fractal(h, w, 1.6, rnd) - .5
    out = warp(base, ox * strength * 2, oy * strength * 2)
    if ridged:
        out = 1 - np.abs(out * 2 - 1)
    return out


def blob(h, w, cx, cy, rx, ry, angle=0.0):
    """М'яка еліптична маска 0..1 (центр і радіуси — частки ширини й висоти)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x, y = xx / w - cx, (yy / h - cy) * h / w
    c, s = np.cos(angle), np.sin(angle)
    u, v = (x * c + y * s) / rx, (-x * s + y * c) / ry
    return np.exp(-(u * u + v * v))


def band(h, w, angle, offset, width):
    """Смуга Чумацького Шляху (кут у радіанах, зсув і ширина — частки ширини)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x, y = xx / w - .5, (yy / h - .5) * h / w
    d = -x * np.sin(angle) + y * np.cos(angle) - offset
    return np.exp(-(d / width) ** 2)


def rgb(c):
    return np.array(c, np.float32) / 255.0


def paint(img, mask, color, k=1.0):
    img += mask[..., None] * rgb(color)[None, None, :] * k


# ---------- зорі ----------
STAR_COLORS = [((155, 180, 255), .10), ((190, 210, 255), .22), ((235, 240, 255), .30), ((255, 246, 230), .18),
               ((255, 225, 180), .12), ((255, 195, 140), .06), ((255, 170, 120), .02)]


def star_color(rnd, palette=STAR_COLORS):
    cols, weights = zip(*palette)
    return rgb(cols[rnd.choice(len(cols), p=np.array(weights) / sum(weights))])


def kernel(sigma):
    r = int(max(2, sigma * 4))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32)
    return np.exp(-(xx * xx + yy * yy) / (2 * sigma * sigma)), r


def stamp(img, x, y, amp, color, sigma, wrap=False, halo=0.0, spikes=0.0):
    h, w, _ = img.shape
    k, r = kernel(sigma)
    if halo:
        hk, hr = kernel(sigma * 6)
        k = np.pad(k, hr - r) + hk * halo if hr > r else k + hk * halo
        r = max(r, hr)
    if spikes:
        L = int(sigma * 16 * spikes) + 4
        r2 = max(r, L)
        kk = np.zeros((2 * r2 + 1, 2 * r2 + 1), np.float32)
        kk[r2 - r:r2 + r + 1, r2 - r:r2 + r + 1] += k
        t = np.arange(-L, L + 1, dtype=np.float32)
        ray = np.exp(-np.abs(t) / (L * .22)) * .35
        kk[r2, r2 - L:r2 + L + 1] += ray
        kk[r2 - L:r2 + L + 1, r2] += ray
        k, r = kk, r2
    xi, yi = int(round(x)), int(round(y))
    ys, xs = np.arange(yi - r, yi + r + 1), np.arange(xi - r, xi + r + 1)
    if wrap:
        ys, xs = ys % h, xs % w
        img[np.ix_(ys, xs)] += k[..., None] * color[None, None, :] * amp
        return
    my, mx = (ys >= 0) & (ys < h), (xs >= 0) & (xs < w)
    if not my.any() or not mx.any():
        return
    sub = k[np.ix_(my, mx)]
    img[np.ix_(ys[my], xs[mx])] += sub[..., None] * color[None, None, :] * amp


def star_field(img, rnd, n, density=None, amp=(0.04, 2.2), sigma=(0.55, 1.1), wrap=False, palette=STAR_COLORS,
               bright_halo=0.0, spikes_top=0, alpha=2.3):
    """n зір; яскравість — степеневий розподіл (багато тьмяних). density — карта, де зір більше."""
    h, w, _ = img.shape
    if density is not None:
        p = density.ravel() / density.sum()
        idx = rnd.choice(p.size, size=n, p=p)
        ys, xs = (idx // w).astype(np.float32), (idx % w).astype(np.float32)
        xs += rnd.uniform(-.5, .5, n)
        ys += rnd.uniform(-.5, .5, n)
    else:
        xs, ys = rnd.uniform(0, w, n), rnd.uniform(0, h, n)
    u = rnd.uniform(0, 1, n)
    lo, hi = amp
    b = lo * (1 - u * (1 - (lo / hi) ** (alpha - 1))) ** (-1 / (alpha - 1))     # Парето між lo і hi
    order = np.argsort(-b)
    top = set(order[:spikes_top].tolist())
    for i in range(n):
        s = sigma[0] + (sigma[1] - sigma[0]) * min(1, b[i] / hi) ** .5
        halo = bright_halo if b[i] > hi * .35 else 0
        stamp(img, xs[i], ys[i], b[i], star_color(rnd, palette), s, wrap=wrap, halo=halo,
              spikes=(1.0 + b[i] / hi) if i in top else 0)


def cluster(img, rnd, cx, cy, n, scale, amp=(0.08, 1.6), palette=STAR_COLORS, glow=0.0, glow_color=(200, 215, 255)):
    """Розсіяне скупчення за профілем Пламмера: густе ядро й рідкі краї, зорі різної яскравості."""
    h, w, _ = img.shape
    r = scale / np.sqrt(rnd.uniform(0.02, 1, n) ** (-2 / 3) - 1)
    a = rnd.uniform(0, 2 * np.pi, n)
    squash = rnd.uniform(.7, 1.0)
    xs, ys = cx + r * np.cos(a), cy + r * np.sin(a) * squash
    lo, hi = amp
    for i in range(n):
        b = lo * (1 - rnd.uniform() * (1 - (lo / hi) ** 1.2)) ** (-1 / 1.2)
        stamp(img, xs[i], ys[i], b, star_color(rnd, palette), .55 + .5 * min(1, b / hi) ** .5,
              halo=.04 if b > hi * .5 else 0)
    if glow:
        m = blob(h, w, cx / w, cy / h, scale * 3 / w, scale * 3 / w)
        paint(img, m, glow_color, glow)


def globular(img, rnd, cx, cy, n, scale, color=(255, 236, 205)):
    """Кульове скупчення: щільна куля дрібних теплих зір із сяйвом у центрі."""
    h, w, _ = img.shape
    r = scale * np.abs(rnd.standard_t(3, n)) * .45
    a = rnd.uniform(0, 2 * np.pi, n)
    for i in range(n):
        stamp(img, cx + r[i] * np.cos(a[i]), cy + r[i] * np.sin(a[i]), rnd.uniform(.05, .45),
              star_color(rnd, STAR_COLORS[3:]), .5)
    m = blob(h, w, cx / w, cy / h, scale * 1.2 / w, scale * 1.2 / w)
    paint(img, m, color, .35)


def galaxy(size, rnd, core=(255, 236, 200), arm=(170, 195, 255), dust=0.6, arms=2, tilt=0.55, wind=3.2):
    """Спіральна галактика (RGBA, size×size): ядро, рукави з шумом і пилом, зорі в рукавах."""
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    x, y = (xx - size / 2) / (size / 2), (yy - size / 2) / (size / 2) / tilt
    r = np.sqrt(x * x + y * y) + 1e-6
    th = np.arctan2(y, x)
    noise = wispy(size, size, rnd, beta=1.7, strength=size * .02)
    spiral = np.cos(arms * (th - wind * np.log(r + .05)))
    arms_m = np.clip(spiral, 0, 1) ** 2.2 * np.exp(-r * 2.6) * (.55 + .9 * noise)
    disk = np.exp(-r * 3.4) * .5
    bulge = np.exp(-(r / .12) ** 2) * 1.6 + np.exp(-r * 9) * .6
    lanes = np.clip(-spiral, 0, 1) ** 3 * np.exp(-r * 2.2) * dust * (r > .08)
    img = np.zeros((size, size, 3), np.float32)
    img += (arms_m + disk)[..., None] * rgb(arm)
    img += bulge[..., None] * rgb(core)
    img *= (1 - lanes[..., None] * .8)
    # звёзды-скупчення в рукавах
    dens = np.clip(arms_m, 0, None) + 1e-6
    star_field(img, rnd, int(size * 1.6), density=dens, amp=(.05, .7), sigma=(.5, .8))
    lum = img.max(axis=2)
    a = np.clip(lum * 1.4, 0, 1) * np.clip(1.15 - r, 0, 1)
    col = np.clip(img / np.maximum(lum[..., None], 1e-3), 0, 1)
    return np.dstack([col, a])


# ---------- тони ----------
def tone(img, exposure=1.0):
    return 1 - np.exp(-img * exposure)


def save_rgb(img, name, quality=82):
    arr = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
    Image.fromarray(arr, "RGB").save(os.path.join(OUT, name), quality=quality, method=6)


def save_rgba(rgba, name):
    arr = (np.clip(rgba, 0, 1) * 255 + .5).astype(np.uint8)
    Image.fromarray(arr, "RGBA").save(os.path.join(OUT, name), optimize=True)


def stars_rgba(img, gain=1.0):
    """Буфер світла зір → RGBA (колір нормовано, прозорість — яскравість)."""
    lum = img.max(axis=2)
    a = np.clip(1 - np.exp(-lum * gain), 0, 1)
    col = np.clip(img / np.maximum(lum[..., None], 1e-4), 0, 1)
    return np.dstack([col, a])


# ---------- темна тема ----------
def dark_sky():
    rnd = np.random.default_rng(1206)
    img = np.zeros((H, W, 3), np.float32)
    # глибоке тло: темно-синє, внизу ліворуч — фіолетовіше
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    paint(img, np.ones((H, W), np.float32), (7, 12, 30))
    paint(img, np.clip(1 - xx / W, 0, 1) * (yy / H), (16, 8, 34))
    milky = band(H, W, -.42, .02, .2)
    clouds = wispy(H, W, rnd, beta=2.0, strength=120)
    fil = wispy(H, W, rnd, beta=1.6, strength=60, ridged=True)
    dust = wispy(H, W, rnd, beta=1.8, strength=80)
    # Чумацький Шлях: синьо-блакитне сяйво з пасмами
    m = milky * np.clip(clouds * 1.4 - .25, 0, 1)
    paint(img, m, (60, 95, 190), .85)
    paint(img, m * fil ** 3, (150, 185, 255), .55)
    # блакитна туманність-пасмо (як на зразку з «привидом»): праворуч угорі
    neb = blob(H, W, .74, .32, .2, .09, -.5) * np.clip(fil * 1.3 - .35, 0, 1) * (clouds + .3)
    paint(img, neb, (120, 160, 255), 1.1)
    paint(img, neb ** 2, (210, 225, 255), .8)
    # теплий емісійний регіон (червоно-помаранчевий, як NGC 6188): ліворуч унизу
    warm = blob(H, W, .2, .78, .2, .13, .3) * np.clip(clouds * 1.6 - .4, 0, 1)
    paint(img, warm, (190, 55, 35), 1.25)
    paint(img, warm * fil ** 2, (255, 150, 80), 1.0)
    paint(img, warm ** 2 * (1 - fil), (120, 40, 70), .6)
    # бірюзово-фіолетова хмара (як на зразку з галактикою): посередині внизу
    teal = blob(H, W, .58, .86, .17, .1, .1) * np.clip(clouds * 1.5 - .3, 0, 1)
    paint(img, teal, (40, 150, 160), .8)
    paint(img, teal * (1 - fil), (130, 70, 170), .5)
    # рожево-бузковий серпанок праворуч унизу
    pink = blob(H, W, .9, .7, .14, .12) * clouds
    paint(img, pink, (150, 70, 140), .45)
    # пилові прожилки темнять туманності
    lanes = np.clip(dust * 1.8 - .9, 0, 1) * np.clip(milky + warm + neb, 0, 1)
    img *= (1 - lanes[..., None] * .75)
    # зорі: щільніше в смузі й туманностях
    dens = .25 + milky * 2.5 + neb * 1.5 + warm
    dens *= (1 - lanes * .8)
    star_field(img, rnd, 42000, density=dens, amp=(.04, 1.0), sigma=(.5, .85))
    star_field(img, rnd, 420, amp=(.4, 3.5), sigma=(.7, 1.3), bright_halo=.05, spikes_top=9)
    # скупчення — кожне своє
    cluster(img, rnd, W * .38, H * .2, 220, 20, amp=(.15, 2.2), palette=STAR_COLORS[:3], glow=.08)
    cluster(img, rnd, W * .62, H * .6, 110, 36, amp=(.15, 1.6))
    cluster(img, rnd, W * .1, H * .38, 80, 13, amp=(.12, 1.4), palette=STAR_COLORS[3:])
    globular(img, rnd, W * .86, H * .12, 900, 14)
    out = tone(img, 1.25)
    save_rgb(out, "sky-dark.webp")


# ---------- світла тема ----------
LIGHT_STARS = [((255, 255, 255), .55), ((255, 246, 220), .2), ((255, 226, 160), .15), ((210, 225, 255), .1)]


def light_sky():
    rnd = np.random.default_rng(2207)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # пастельне тло, як на зразках: лаванда, рожеві й блакитні хмари, білі пасма, золотий пил
    t = yy / H
    img = (rgb((214, 200, 236)) * (1 - t)[..., None] + rgb((232, 206, 226)) * t[..., None]).astype(np.float32)
    clouds = wispy(H, W, rnd, beta=2.0, strength=150)
    fil = wispy(H, W, rnd, beta=1.6, strength=70, ridged=True)
    soft = wispy(H, W, rnd, beta=1.7, strength=90)
    gold_n = wispy(H, W, rnd, beta=1.4, strength=50)

    def tint(mask, color, k):
        mask = np.clip(mask, 0, 1)
        img[:] = img * (1 - mask[..., None] * k) + rgb(color) * mask[..., None] * k

    tint(blob(H, W, .2, .3, .28, .18, .4) * clouds * 1.3, (176, 140, 220), .8)     # бузкова хмара
    tint(blob(H, W, .8, .22, .24, .13, -.3) * clouds * 1.3, (150, 196, 236), .8)   # блакитна
    tint(blob(H, W, .62, .8, .28, .15, .2) * clouds * 1.3, (240, 160, 200), .8)    # рожева
    tint(blob(H, W, .28, .86, .2, .12) * soft * 1.3, (140, 214, 214), .7)          # бірюзова
    tint(np.clip(fil * 1.5 - .7, 0, 1) * np.clip(soft * 1.6 - .3, 0, 1), (255, 248, 255), .85)   # білі пасма
    tint(np.clip(.55 - clouds, 0, 1) * blob(H, W, .5, .45, .6, .4) * .9, (150, 120, 190), .35)  # глибші місця
    gold = np.clip(gold_n * 2 - 1.1, 0, 1) * blob(H, W, .42, .42, .5, .35, .5)
    tint(gold, (236, 200, 130), .5)                                               # золотий серпанок
    # зорі: білі й золоті з м'яким ореолом
    stars = np.zeros((H, W, 3), np.float32)
    star_field(stars, rnd, 9000, amp=(.12, 1.6), sigma=(.6, 1.0), palette=LIGHT_STARS)
    star_field(stars, rnd, 220, amp=(.8, 3.6), sigma=(.9, 1.6), palette=LIGHT_STARS, bright_halo=.1, spikes_top=8)
    cluster(stars, rnd, W * .4, H * .26, 140, 24, amp=(.2, 2.0), palette=LIGHT_STARS, glow=.06,
            glow_color=(255, 255, 255))
    cluster(stars, rnd, W * .74, H * .64, 80, 32, amp=(.2, 1.6), palette=LIGHT_STARS)
    gold_dots = np.zeros((H, W, 3), np.float32)
    star_field(gold_dots, rnd, 420, density=gold + .04, amp=(.4, 2.4), sigma=(1.0, 3.0),
               palette=[((214, 170, 90), 1)])
    lum = 1 - np.exp(-stars.max(axis=2, keepdims=True) * 1.8)
    img = img * (1 - lum) + np.clip(stars / np.maximum(stars.max(axis=2, keepdims=True), 1e-4), 0, 1) * lum
    g = 1 - np.exp(-gold_dots.max(axis=2, keepdims=True) * 1.3)
    img = img * (1 - g * .85) + rgb((212, 166, 82)) * g * .85
    save_rgb(img, "sky-light.webp")


# ---------- плитки зір, що пливуть ----------
def drifting(theme):
    rnd = np.random.default_rng(31 if theme == "dark" else 47)
    pal = STAR_COLORS if theme == "dark" else LIGHT_STARS
    faint = np.zeros((TILE, TILE, 3), np.float32)
    star_field(faint, rnd, 1100 if theme == "dark" else 700, amp=(.08, 1.4), sigma=(.55, .95), wrap=True, palette=pal)
    save_rgba(stars_rgba(faint, 1.6), f"stars-{theme}.png")
    bright = np.zeros((TILE, TILE, 3), np.float32)
    star_field(bright, rnd, 46 if theme == "dark" else 34, amp=(.8, 3.2), sigma=(.8, 1.3), wrap=True, palette=pal,
               bright_halo=.07, spikes_top=6)
    save_rgba(stars_rgba(bright, 1.3), f"bright-{theme}.png")


def galaxies(theme):
    rnd = np.random.default_rng(77 if theme == "dark" else 91)
    if theme == "dark":
        specs = [dict(core=(255, 232, 196), arm=(160, 190, 255), arms=2, tilt=1.0, wind=3.0),
                 dict(core=(255, 220, 180), arm=(210, 170, 255), arms=3, tilt=1.0, wind=2.4, dust=.8)]
    else:
        specs = [dict(core=(255, 250, 240), arm=(205, 175, 235), arms=2, tilt=1.0, wind=3.0, dust=.3),
                 dict(core=(255, 244, 225), arm=(240, 190, 210), arms=3, tilt=1.0, wind=2.4, dust=.3)]
    for i, spec in enumerate(specs):
        save_rgba(galaxy(512, rnd, **spec), f"galaxy-{theme}-{i}.png")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    dark_sky()
    light_sky()
    for th in ("dark", "light"):
        drifting(th)
        galaxies(th)
    for f in sorted(os.listdir(OUT)):
        print(f, os.path.getsize(os.path.join(OUT, f)) // 1024, "KB")
