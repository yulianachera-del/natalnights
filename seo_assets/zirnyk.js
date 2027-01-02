/* Калькулятори й «Місяць сьогодні» статичних сторінок сайту (seo_site.py).
   Знаки планет і фази Місяця тут не рахуються: переходи між знаками й фази пораховано бібліотекою Kerykeion
   наперед (data/*.js). Скрипт лише переводить час народження у всесвітній за часовим поясом (Intl, IANA)
   і шукає в готовому списку, у якому знаку було тіло в цю хвилину.
   Кути карти (асцендент, MC, десцендент) залежать від хвилини й міста, тож їх рахує скрипт сам (angles):
   зоряний час Гринвіча (IAU 1982), нутація й нахил екліптики (Meeus, «Astronomical Algorithms», гл. 12, 22),
   далі — стандартні формули кутів. Звіряється з бібліотекою в tests/test_40_seo_site.py. Дані нікуди не надсилаються. */
(function () {
  "use strict";

  // ---- кути карти: асцендент, MC, десцендент (довготи в градусах, тропічний зодіак) ----
  var RAD = Math.PI / 180;
  function norm(x) { x %= 360; return x < 0 ? x + 360 : x; }
  function angles(utcMin, lat, lng) {
    var jd = utcMin / 1440 + 2440587.5, d = jd - 2451545.0, T = d / 36525;
    var gmst = 280.46061837 + 360.98564736629 * d + 0.000387933 * T * T - T * T * T / 38710000;
    var om = (125.04452 - 1934.136261 * T) * RAD, L = (280.4665 + 36000.7698 * T) * RAD,
        Lm = (218.3165 + 481267.8813 * T) * RAD;
    var dpsi = (-17.20 * Math.sin(om) - 1.32 * Math.sin(2 * L) - 0.23 * Math.sin(2 * Lm) + 0.21 * Math.sin(2 * om)) / 3600;
    var deps = (9.20 * Math.cos(om) + 0.57 * Math.cos(2 * L) + 0.10 * Math.cos(2 * Lm) - 0.09 * Math.cos(2 * om)) / 3600;
    var eps0 = 23.439291111 - (46.8150 * T + 0.00059 * T * T - 0.001813 * T * T * T) / 3600;
    var eps = (eps0 + deps) * RAD;
    var ramc = norm(gmst + dpsi * Math.cos(eps) + lng) * RAD, phi = lat * RAD;
    var mc = norm(Math.atan2(Math.sin(ramc), Math.cos(ramc) * Math.cos(eps)) / RAD);
    var asc = norm(Math.atan2(Math.cos(ramc), -(Math.sin(ramc) * Math.cos(eps) + Math.tan(phi) * Math.sin(eps))) / RAD);
    return { Asc: asc, MC: mc, Dsc: norm(asc + 180) };
  }
  if (typeof document === "undefined") {      // node: перевірка формул у тестах
    if (typeof module !== "undefined") module.exports = { angles: angles };
    return;
  }

  function decode(d) {                     // {t0, d: "b36,b36,…"} → масив хвилин від 1970-01-01 UTC
    var out = [d.t0], parts = d.d ? d.d.split(",") : [];
    for (var i = 0; i < parts.length; i++) out.push(out[i] + parseInt(parts[i], 36));
    return out;
  }
  function lastAtOrBefore(arr, x) {        // індекс останнього елемента <= x, або -1
    var lo = 0, hi = arr.length - 1, ans = -1;
    while (lo <= hi) { var mid = (lo + hi) >> 1; if (arr[mid] <= x) { ans = mid; lo = mid + 1; } else hi = mid - 1; }
    return ans;
  }
  function fill(tpl, vars) { return tpl.replace(/\{(\w+)\}/g, function (m, k) { return k in vars ? vars[k] : m; }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  // Помилка форми (18.12.2026): курсор — у поле, з яким проблема, а читач екрана чує текст помилки
  // (aria-invalid + aria-describedby). Наступна спроба знімає позначки з усіх полів форми.
  function clearInvalid(form) {
    Array.prototype.forEach.call(form.querySelectorAll("[aria-invalid]"), function (el) {
      el.removeAttribute("aria-invalid"); el.removeAttribute("aria-describedby");
    });
  }
  function fieldError(out, field, text) {
    out.innerHTML = '<p class="error" id="nc-form-error">' + esc(text) + "</p>";
    if (field) {
      field.setAttribute("aria-invalid", "true");
      field.setAttribute("aria-describedby", "nc-form-error");
      field.focus();
    }
  }

  // ---- часові пояси ----
  var partsCache = {};
  function fmtParts(tz) {
    return partsCache[tz] || (partsCache[tz] = new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23",
      year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", second: "2-digit" }));
  }
  function offsetMin(ms, tz) {             // зміщення пояса від UTC у мить ms, хвилини
    var p = {}; fmtParts(tz).formatToParts(new Date(ms)).forEach(function (x) { p[x.type] = x.value; });
    var asUtc = Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour % 24, +p.minute, +p.second);
    return Math.round((asUtc - ms) / 60000);
  }
  function zonedToUtcMin(y, mo, d, h, mi, tz) {
    var guess = Date.UTC(y, mo - 1, d, h, mi);
    var off = offsetMin(guess, tz), t = guess - off * 60000, off2 = offsetMin(t, tz);
    if (off2 !== off) t = guess - off2 * 60000;
    return Math.round(t / 60000);
  }
  // Мова сторінки (19.12.2026): англійська — «3:05 PM», «March 5»; українська — «15:05», «5 березня»;
  // іспанська (25.12.2026) — «15:05», «5 de marzo», як українська: 24 години й десяткова кома;
  // французька (01.01.2027) — «15:05», «1er mars»
  var LG = (document.documentElement.lang || "").slice(0, 2), EN = LG === "en",
      LOC = { en: "en-US", es: "es-419", fr: "fr-FR" }[LG] || "uk-UA";
  function timeIn(min, tz) {
    return new Intl.DateTimeFormat(LOC, EN ? { timeZone: tz, hour: "numeric", minute: "2-digit" }
                                           : { timeZone: tz, hour: "2-digit", minute: "2-digit", hourCycle: "h23" })
      .format(new Date(min * 60000));
  }
  function dateIn(min, tz) {
    return new Intl.DateTimeFormat(LOC, { timeZone: tz, day: "numeric", month: "long" }).format(new Date(min * 60000));
  }
  function localZone() {
    try { return Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) { return ""; }
  }

  // ---- калькулятор знака ----
  function initCalc() {
    var el = document.getElementById("zc-config"), form = document.querySelector("[data-calc]");
    if (!el || !form || !window.ZD) return;
    var cfg = JSON.parse(el.textContent), data = window.ZD[cfg.body];
    if (!data) return;
    var times = decode(data), signs = data.s.split("").map(function (c) { return parseInt(c, 16); });
    var out = document.querySelector("[data-result]"), m = cfg.msg;
    // англійська сторінка: одразу обрано часовий пояс пристрою; немає в списку — додаємо першим рядком
    if (form.hasAttribute("data-local-zone")) {
      var here = localZone(), sel = form.zone;
      if (here) {
        var has = Array.prototype.some.call(sel.options, function (o) { return o.value === here; });
        if (!has && m.your_zone) {
          var opt = document.createElement("option");
          opt.value = here; opt.textContent = fill(m.your_zone, { zone: here.replace(/_/g, " ") });
          sel.insertBefore(opt, sel.firstChild);
        }
        if (has || m.your_zone) sel.value = here;
      }
    }

    function signAt(min) { var i = lastAtOrBefore(times, min); return cfg.signs[i < 0 ? data.s0 : signs[i]]; }
    function card(key, label) {
      var src = document.querySelector("#sign-" + key + " .sign-text");
      return '<div class="res-card">' + (label ? '<div class="label">' + esc(label) + "</div>" : "") +
        '<h3><span class="glyph">' + cfg.glyph[key] + "</span> " + esc(fill(m.result, { planet: cfg.planet, loc: cfg.loc[key] })) +
        "</h3>" + (cfg.south ? '<p class="small">' + esc(fill(cfg.south, {      // місячні вузли: Південний — навпроти
          loc: cfg.loc[cfg.signs[(cfg.signs.indexOf(key) + 6) % 12]] })) + "</p>" : "") +
        (src ? "<p>" + src.innerHTML + "</p>" : "") +
        (cfg.more_sign && cfg.more_sign[key] ? '<a href="' + esc(cfg.more_sign[key]) + '">' + esc(m.more_planet) + "</a></div>"
         : cfg.more_url ? '<a href="' + esc(cfg.more_url) + '">' + esc(m.more_planet) + "</a></div>"   // стаття про планету
                      : '<a href="#sign-' + key + '">' + esc(m.more) + "</a></div>");
    }

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var date = form.date.value, time = form.time.value, tz = form.zone.value;
      clearInvalid(form);
      if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return fieldError(out, form.date, m.bad_date);
      var y = +date.slice(0, 4), mo = +date.slice(5, 7), d = +date.slice(8, 10);
      if (y < cfg.first || y > cfg.last) return fieldError(out, form.date, fill(m.range, { first: cfg.first, last: cfg.last }));
      var start = zonedToUtcMin(y, mo, d, 0, 0, tz);
      var nx = new Date(Date.UTC(y, mo - 1, d + 1));
      var end = zonedToUtcMin(nx.getUTCFullYear(), nx.getUTCMonth() + 1, nx.getUTCDate(), 0, 0, tz);
      var changes = [];
      for (var i = Math.max(0, lastAtOrBefore(times, start)); i < times.length && times[i] < end; i++)
        if (times[i] >= start) changes.push(times[i]);
      var birth = null;
      if (/^\d{2}:\d{2}$/.test(time)) birth = zonedToUtcMin(y, mo, d, +time.slice(0, 2), +time.slice(3, 5), tz);
      var html = "";
      if (!changes.length) {
        html = card(signAt(birth !== null ? birth : start));
      } else {
        var t = changes[0], before = signAt(t - 1), after = signAt(t), hm = timeIn(t, tz);
        html = '<p class="note-box">' + esc(fill(cfg.change, { time: hm, from_loc: cfg.loc[before], to_loc: cfg.loc[after] })) + " ";
        if (birth !== null) {
          var own = signAt(birth);
          html += esc(fill(m.your_time, { birth: timeIn(birth, tz), nom: cfg.nom[own] }));
          var gap = Math.min.apply(null, changes.map(function (c) { return Math.abs(c - birth); }));
          if (gap <= 15) html += " " + esc(fill(m.close, { minutes: gap }));
          html += "</p>" + card(own);
        } else {
          html += esc(fill(m.choice, { time: hm, from_nom: cfg.nom[before], to_nom: cfg.nom[after] })) + " " + esc(m.no_time) + "</p>";
          html += '<div class="res-two">' + card(before, fill(m.before, { time: hm })) + card(after, fill(m.after, { time: hm })) + "</div>";
        }
      }
      out.innerHTML = html;
      out.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  }

  // ---- калькулятор кутів: асцендент, MC, десцендент ----
  function initAngle() {
    var el = document.getElementById("za-config"), form = document.querySelector("[data-angle]");
    if (!el || !form || !window.ZD || !ZD.Cities) return;
    var cfg = JSON.parse(el.textContent), m = cfg.msg, out = document.querySelector("[data-result]");
    var input = form.city, list = document.getElementById("za-list"), chosen = null, shown = [], active = -1;
    var cities = ZD.Cities.c.split("\n").map(function (row) {
      var f = row.split(";"), names = f[0].split("|");
      return { names: names, low: names.map(low), cc: f[1], lat: +f[2], lng: +f[3], tz: ZD.Cities.z[+f[4]] };
    });
    // наголоси латиниці не враховуються («bogota» знаходить «Bogotá», 25.12.2026); кирилиця — як і була
    function low(s) {
      return s.toLowerCase().replace(/[’ʼ`]/g, "'").replace(/ё/g, "е").normalize("NFD")
        .replace(/([a-z])[\u0300-\u036f]+/g, "$1");
    }
    function startsWord(n, q) { return n.indexOf(q) === 0 || n.indexOf(" " + q) >= 0 || n.indexOf("-" + q) >= 0; }
    // іспанською (25.12.2026) — назви країн дає сам браузер; англійською — з бази міст, українською — з довідника
    var regions = null;
    try { if (LG === "es" || LG === "fr") regions = new Intl.DisplayNames([LOC], { type: "region" }); } catch (e) { regions = null; }
    function country(c) {
      var own = null;
      try { own = regions && regions.of(c.cc); } catch (e) { own = null; }
      return cfg.countries[c.cc] || own || ZD.Cities.n[c.cc] || c.cc;
    }
    function ukr(s) { return /[ієїґ]/i.test(s); }
    function nameFor(c, q) {               // назва, яка збіглася з введеним; з українських — переважно
      var hits = c.names.filter(function (n, i) { return startsWord(c.low[i], q); });
      if (!hits.length) return c.names[0];
      var cyr = /[а-яіїєґ]/i.test(q), pool = hits.filter(function (n) { return /[а-яіїєґ]/i.test(n) === cyr; });
      pool = pool.length ? pool : hits;
      return pool.filter(ukr)[0] || pool[0];
    }
    function search(text) {
      var q = low(text.trim());
      if (q.length < 2) return [];
      var exact = [], part = [];
      for (var i = 0; i < cities.length && exact.length + part.length < 400; i++) {
        var c = cities[i];
        if (c.low.indexOf(q) >= 0) exact.push(c);
        else if (c.low.some(function (n) { return startsWord(n, q); })) part.push(c);
      }
      return exact.concat(part).slice(0, 8).map(function (c) { return { c: c, name: nameFor(c, q) }; });
    }
    function label(x) { return x.name + ", " + country(x.c); }
    function closeList() { list.hidden = true; input.setAttribute("aria-expanded", "false"); active = -1; }
    function render() {
      list.innerHTML = shown.map(function (x, i) {
        return '<li role="option" id="za-opt-' + i + '" data-i="' + i + '"' + (i === active ? ' aria-selected="true"' : "") +
          ">" + esc(x.name) + ' <span class="muted">' + esc(country(x.c)) + "</span></li>";
      }).join("");
      list.hidden = !shown.length;
      input.setAttribute("aria-expanded", shown.length ? "true" : "false");
      if (active >= 0) input.setAttribute("aria-activedescendant", "za-opt-" + active); else input.removeAttribute("aria-activedescendant");
    }
    function pick(i) { chosen = shown[i]; input.value = label(chosen); closeList(); }
    input.addEventListener("input", function () { chosen = null; shown = search(input.value); active = -1; render(); });
    input.addEventListener("focus", function () { if (!chosen && input.value) { shown = search(input.value); render(); } });
    input.addEventListener("keydown", function (e) {
      if (list.hidden) return;
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        active = (active + (e.key === "ArrowDown" ? 1 : shown.length - 1)) % shown.length;
        render();
      } else if (e.key === "Enter" && active >= 0) { e.preventDefault(); pick(active); }
      else if (e.key === "Escape") { closeList(); }
    });
    list.addEventListener("mousedown", function (e) {
      var li = e.target.closest("li[data-i]");
      if (li) { e.preventDefault(); pick(+li.getAttribute("data-i")); }
    });
    input.addEventListener("blur", function () { setTimeout(closeList, 150); });

    function signOf(lon) { return cfg.signs[Math.floor(lon / 30) % 12]; }
    function degText(lon) {
      var inSign = lon % 30, d = Math.floor(inSign), mi = Math.floor((inSign - d) * 60);
      return d + "°" + (mi < 10 ? "0" : "") + mi + "′ " + cfg.nom[signOf(lon)];
    }
    function coord(v, names) { return (EN ? Math.abs(v).toFixed(2) : Math.abs(v).toFixed(2).replace(".", ",")) + "° " + names[v >= 0 ? 0 : 1]; }
    function utcText(off) {
      var sign = off < 0 ? "−" : "+", a = Math.abs(off), h = Math.floor(a / 60), mi = a % 60;
      return "UTC" + sign + h + (mi ? ":" + (mi < 10 ? "0" : "") + mi : "");
    }
    function card(key, lon, where) {
      var src = document.querySelector("#sign-" + key + " .sign-text");
      return '<div class="res-card"><h3><span class="glyph">' + cfg.glyph[key] + "</span> " +
        esc(fill(m.result, { point: cfg.point, loc: cfg.loc[key] })) + "</h3>" +
        '<p class="small">' + esc(where) + "</p>" + (src ? "<p>" + src.innerHTML + "</p>" : "") +
        (cfg.more_url ? '<a href="' + esc(cfg.more_url) + '">' + esc(cfg.more_text || m.more_point) + "</a></div>"   // стаття про кут
                      : '<a href="#sign-' + key + '">' + esc(m.more) + "</a></div>");
    }
    // IC (19.12.2026): точка навпроти MC — та сама довгота + 180°, текст із розділу сторінки (#ic-<знак>)
    function icCard(mcLon) {
      if (!cfg.ic) return "";
      var lon = (mcLon + 180) % 360, key = signOf(lon), src = document.querySelector("#ic-" + key + " .sign-text");
      return '<div class="res-card"><h3><span class="glyph">' + cfg.glyph[key] + "</span> " +
        esc(fill(cfg.ic.result, { loc: cfg.loc[key] })) + "</h3>" + '<p class="small">' + esc(degText(lon)) + "</p>" +
        "<p>" + esc(cfg.ic.lead) + "</p>" + (src ? "<p>" + src.innerHTML + "</p>" : "") +
        '<a href="' + esc(cfg.ic.url) + '">' + esc(cfg.ic.more) + "</a></div>";
    }
    function err(text, field) { fieldError(out, field, text); if (!field) out.scrollIntoView({ block: "nearest" }); }

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      closeList();
      clearInvalid(form);
      var date = form.date.value, time = form.time.value;
      if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return err(m.bad_date, form.date);
      var y = +date.slice(0, 4), mo = +date.slice(5, 7), d = +date.slice(8, 10);
      if (y < cfg.first || y > cfg.last) return err(fill(m.range, { first: cfg.first, last: cfg.last }), form.date);
      if (!/^\d{2}:\d{2}$/.test(time)) return err(m.need_time, form.time);
      if (!chosen) {                          // ввели назву без вибору зі списку: беремо єдиний точний збіг
        var found = search(input.value), q = low(input.value.trim());
        var same = found.filter(function (x) { return x.c.low.indexOf(q) >= 0; });
        if (same.length === 1 || (found.length === 1 && q.length >= 3)) { chosen = (same[0] || found[0]); input.value = label(chosen); }
        else return err(found.length ? m.need_city : m.no_city, input);
      }
      var c = chosen.c, birth = zonedToUtcMin(y, mo, d, +time.slice(0, 2), +time.slice(3, 5), c.tz);
      var at = function (t) { return angles(t, c.lat, c.lng); };
      var now = at(birth), lon = now[cfg.key], key = signOf(lon);
      var place = label(chosen) + " (" + coord(c.lat, m.lat) + ", " + coord(c.lng, m.lng) + ")";
      var where = fill(m.where, { deg: degText(lon), place: place, time: timeIn(birth, c.tz), utc: utcText(offsetMin(birth * 60000, c.tz)) });
      // межа знака поруч: шукаємо хвилину переходу в ±15 хв
      var note = "", cross = null, other = null;
      for (var k = 1; k <= 15 && cross === null; k++) {
        if (signOf(at(birth - k)[cfg.key]) !== key) { cross = birth - k + 1; other = signOf(at(birth - k)[cfg.key]); }
        else if (signOf(at(birth + k)[cfg.key]) !== key) { cross = birth + k; other = signOf(at(birth + k)[cfg.key]); }
      }
      if (cross !== null) {
        var before = cross <= birth ? other : key, after = cross <= birth ? key : other;
        note = '<p class="note-box">' + esc(fill(m.change, { point: cfg.point, time: timeIn(cross, c.tz),
          from_loc: cfg.loc[before], to_loc: cfg.loc[after], birth: time, nom: cfg.nom[key] })) + " " +
          esc(fill(m.close, { minutes: Math.max(1, Math.abs(cross - birth)), other: cfg.nom[other] })) + "</p>";
      }
      var others = cfg.others.map(function (o) {
        var ok = signOf(now[o.key]);
        return '<a href="' + o.url + '">' + esc(fill(m.result, { point: o.point, loc: cfg.loc[ok] })) + "</a>";
      }).join(" · ");
      out.innerHTML = note + card(key, lon, where) + icCard(lon) + '<p class="small">' + esc(m.others) + " " + others + "</p>";
      out.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  }

  // ---- «Місяць сьогодні» ----
  function initToday() {
    var el = document.getElementById("zt-config"), box = document.querySelector("[data-today]");
    if (!el || !box || !window.ZD || !ZD.Moon || !ZD.Lunations) return;
    var cfg = JSON.parse(el.textContent), tz = cfg.tz || undefined, L = cfg.labels;
    var mt = decode(ZD.Moon), ms = ZD.Moon.s.split("").map(function (c) { return parseInt(c, 16); });
    var lt = decode(ZD.Lunations), lk = ZD.Lunations.k.split("").map(Number);

    function render() {
      var now = Math.floor(Date.now() / 60000);
      var i = lastAtOrBefore(mt, now), key = cfg.signs[i < 0 ? ZD.Moon.s0 : ms[i]];
      var until = i + 1 < mt.length ? fill(L.until, { date: dateIn(mt[i + 1], tz), time: timeIn(mt[i + 1], tz) }) : "";
      var j = lastAtOrBefore(lt, now);
      if (j < 0) return;
      var k = lk[j];
      box.innerHTML =
        '<div class="res-card"><div class="label">' + esc(L.phase) + '</div><div class="big">' + cfg.icons[k] +
        "</div><h3>" + esc(cfg.phases[k]) + "</h3><p>" + esc(cfg.phase_mood[k]) + "</p></div>" +
        '<div class="res-card"><div class="label">' + esc(L.sign) + '</div><div class="big glyph">' + cfg.glyph[key] +
        "</div><h3>" + esc(cfg.nom[key]) + '</h3><p class="small">' + esc(until) + "</p><p>" +
        esc(L.mood_label) + (LG === "fr" ? "\u00a0: " : ": ") + esc(cfg.moon_mood[key]) + "</p></div>";
      var list = document.querySelector("[data-next]"), items = [];
      for (var n = j + 1; n < lt.length && items.length < 4; n++) {
        if (lk[n] % 2) continue;
        items.push("<li>" + cfg.icons[lk[n]] + " <b>" + esc(cfg.phases[lk[n]]) + "</b> — " + esc(dateIn(lt[n], tz)) +
          ", " + esc(timeIn(lt[n], tz)) + "</li>");
      }
      if (list) list.innerHTML = items.join("");
      var orbit = document.querySelector("[data-orbit]");
      if (orbit) {
        orbit.innerHTML = orbitHtml(now, j);
        if (list) list.classList.add("sr-only");          // список лишається для читачів екрана
      }
    }

    // ---- схема орбіти й шкала часу (17.12.2026) ----
    // Кут Місяць–Сонце для кожної фази відомий (вид фази × 45°: моменти дає бібліотека, ZD.Lunations);
    // «зараз» — пропорція між двома сусідніми фазами (приблизно).
    var NS = 'xmlns="http://www.w3.org/2000/svg"';
    function phasePath(cx, cy, r, e) {                     // вигляд із Землі: освітлена частина диска
      var rad = e * Math.PI / 180, k = Math.cos(rad), right = e < 180;
      if (Math.abs(k) > 0.999 && k > 0) return "";         // молодик — освітленого не видно
      var rx = Math.abs(k) * r, top = cx + "," + (cy - r), bot = cx + "," + (cy + r);
      var outer = right ? 1 : 0, inner = right ? (k > 0 ? 0 : 1) : (k > 0 ? 1 : 0);
      return '<path class="lph-lit" d="M' + top + " A" + r + "," + r + " 0 0 " + outer + " " + bot +
        " A" + rx.toFixed(2) + "," + r + " 0 0 " + inner + " " + top + 'Z"/>';
    }
    function phaseIcon(e, size) {
      var r = size / 2 - 1;
      return '<svg class="lph-ico" ' + NS + ' viewBox="0 0 ' + size + " " + size + '" width="' + size + '" height="' +
        size + '" aria-hidden="true"><circle class="lph-dark" cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r +
        '"/>' + phasePath(size / 2, size / 2, r, e) + "</svg>";
    }
    function orbitHtml(now, j) {
      var ev = [];
      for (var n = j + 1; n < lt.length && ev.length < 4; n++) if (!(lk[n] % 2)) ev.push({ t: lt[n], k: lk[n] });
      if (!ev.length || j + 1 >= lt.length) return "";
      var eNow = (lk[j] * 45 + 45 * (now - lt[j]) / (lt[j + 1] - lt[j])) % 360;
      var W = 640, H = 390, cx = 320, cy = 195, RX = 175, RY = 105;
      function pos(e) { var a = e * Math.PI / 180; return [cx + RX * Math.cos(a), cy - RY * Math.sin(a)]; }
      var g = [];
      // світло Сонця — паралельні промені праворуч
      for (var y = 70; y <= 320; y += 50) {
        g.push('<line class="lph-ray" x1="636" y1="' + y + '" x2="586" y2="' + y + '"/>' +
          '<path class="lph-ray-head" d="M586,' + y + " l7,-4 v8z" + '"/>');
      }
      g.push('<text class="lph-sun" x="618" y="40" text-anchor="end">' + esc(L.orbit_sun) + " ☉</text>");
      // орбіта: еліпс, поділки через кожні 45° і стрілки руху проти годинникової стрілки
      g.push('<ellipse class="lph-orbit" cx="' + cx + '" cy="' + cy + '" rx="' + RX + '" ry="' + RY + '"/>');
      g.push('<ellipse class="lph-orbit-glow" cx="' + cx + '" cy="' + cy + '" rx="' + RX + '" ry="' + RY + '"/>');
      for (var d = 0; d < 360; d += 45) {
        var p1 = pos(d), a = d * Math.PI / 180;
        var ux = Math.cos(a) * 6, uy = -Math.sin(a) * 6 * RY / RX;
        g.push('<line class="lph-tick" x1="' + (p1[0] - ux).toFixed(1) + '" y1="' + (p1[1] - uy).toFixed(1) +
          '" x2="' + (p1[0] + ux).toFixed(1) + '" y2="' + (p1[1] + uy).toFixed(1) + '"/>');
      }
      [22.5, 112.5, 202.5, 292.5].forEach(function (d) {
        var p = pos(d), a = d * Math.PI / 180;
        var tx = -RX * Math.sin(a), ty = -RY * Math.cos(a), len = Math.sqrt(tx * tx + ty * ty);
        tx /= len; ty /= len;
        var bx = p[0] - tx * 7, by = p[1] - ty * 7;
        g.push('<path class="lph-dir" d="M' + (p[0] + tx * 5).toFixed(1) + "," + (p[1] + ty * 5).toFixed(1) +
          " L" + (bx - ty * 4).toFixed(1) + "," + (by + tx * 4).toFixed(1) +
          " L" + (bx + ty * 4).toFixed(1) + "," + (by - tx * 4).toFixed(1) + 'Z"/>');
      });
      // лінія Земля–Сонце (пунктир)
      g.push('<line class="lph-axis" x1="' + cx + '" y1="' + cy + '" x2="586" y2="' + cy + '"/>');
      // Земля
      g.push('<circle class="lph-earth" cx="' + cx + '" cy="' + cy + '" r="15"/>' +
        '<path class="lph-earth-night" d="M' + cx + "," + (cy - 15) + " A15,15 0 0 0 " + cx + "," + (cy + 15) + 'Z"/>' +
        '<text class="lph-earth-label" x="' + cx + '" y="' + (cy + 34) + '" text-anchor="middle">' +
        esc(L.orbit_earth) + "</text>");
      // фази: Місяць на орбіті — який вигляд він має із Землі (як на шкалі внизу: повня — повний диск,
      // молодик — темний, чверті — половина з відповідного боку; правка користувачки 17.12.2026) і підпис із датою
      var place = { 0: [0, 44, "middle"], 2: [0, -50, "middle"], 4: [-30, -6, "end"], 6: [0, 40, "middle"] };
      ev.forEach(function (x) {
        var e = x.k * 45, p = pos(e), pl = place[x.k], lx = p[0] + pl[0], ly = p[1] + pl[1];
        g.push('<g class="lph-at"><circle class="lph-moon-dark" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) +
          '" r="12"/>' + phasePath(+p[0].toFixed(1), +p[1].toFixed(1), 12, e).replace('class="lph-lit"', 'class="lph-moon-lit"') +
          '<text class="lph-name" x="' + lx.toFixed(1) + '" y="' + ly.toFixed(1) + '" text-anchor="' + pl[2] + '">' +
          esc(cfg.phases[x.k]) + "</text>" +
          '<text class="lph-date" x="' + lx.toFixed(1) + '" y="' + (ly + 17).toFixed(1) + '" text-anchor="' + pl[2] +
          '">' + esc(dateIn(x.t, tz)) + ", " + esc(timeIn(x.t, tz)) + "</text></g>");
      });
      // Місяць зараз
      var pn = pos(eNow);
      g.push('<g class="lph-now"><circle class="lph-now-ring" cx="' + pn[0].toFixed(1) + '" cy="' + pn[1].toFixed(1) +
        '" r="19"/><circle class="lph-now-dot" cx="' + pn[0].toFixed(1) + '" cy="' + pn[1].toFixed(1) + '" r="5"/>' +
        '<text class="lph-now-label" x="' + pn[0].toFixed(1) + '" y="' + (pn[1] + (Math.sin(eNow * Math.PI / 180) > 0 ? 34 : -26)).toFixed(1) +
        '" text-anchor="middle">' + esc(L.orbit_now) + "</text></g>");
      var svg = '<svg class="lph-orbit-svg" ' + NS + ' viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' +
        esc(L.orbit_aria) + '">' + g.join("") + "</svg>";

      // шкала часу: від сьогодні до останньої фази
      var end = ev[ev.length - 1].t, span = Math.max(1, end - now) * 1.06;
      function pct(t) { return Math.max(0, Math.min(100, (t - now) / span * 100)); }
      var marks = "";
      ev.forEach(function (x) {
        var p = pct(x.t), side = p < 14 ? " lph-left" : p > 86 ? " lph-right" : "";
        marks += '<div class="lph-mark' + side + '" style="left:' + p.toFixed(2) + '%">' +
          '<span class="lph-pin"></span>' + phaseIcon(x.k * 45, 26) +
          '<b>' + esc(cfg.phases[x.k]) + "</b><small><span>" + esc(dateIn(x.t, tz)) + ",</span> <span>" + esc(timeIn(x.t, tz)) +
          "</span></small></div>";
      });
      var days = "";
      for (var dd = 1; dd * 1440 < span; dd++) {
        days += '<i class="lph-day' + (dd % 7 ? "" : " lph-week") + '" style="left:' +
          (dd * 1440 / span * 100).toFixed(2) + '%"></i>';
      }
      var line = '<div class="lph-line" aria-hidden="true"><div class="lph-axis-h">' + days +
        '<i class="lph-start"></i></div><div class="lph-today"><span>' + esc(L.orbit_today) + "</span>" +
        phaseIcon(eNow, 22) + "</div>" + marks + "</div>";
      return svg + line;
    }
    render();
    setInterval(render, 60000);
  }

  // ---- шапка: тема (спільна із застосунком, ключ ncTheme) і список «Калькулятори й календарі» ----
  function initChrome() {
    var root = document.documentElement;
    // місячний календар: сьогоднішній день (за датою цього пристрою)
    var d = new Date(), iso = d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
    var td = document.querySelector('.mc-day[data-date="' + iso + '"]');
    if (td) td.classList.add("mc-today");
    function mark() {
      var t = root.getAttribute("data-theme") || "light";
      document.querySelectorAll("[data-theme-set]").forEach(function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-theme-set") === t ? "true" : "false");
      });
    }
    mark();
    document.addEventListener("click", function (e) {
      var t = e.target && e.target.closest ? e.target : null;
      if (!t) return;
      var b = t.closest("[data-theme-set]");
      if (b) {
        root.setAttribute("data-theme", b.getAttribute("data-theme-set"));
        try { localStorage.setItem("ncTheme", b.getAttribute("data-theme-set")); } catch (err) {}
        mark();
        return;
      }
      var mine = t.closest("details.calc-menu");
      document.querySelectorAll("details.calc-menu[open]").forEach(function (d) { if (d !== mine) d.open = false; });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") document.querySelectorAll("details.calc-menu[open]").forEach(function (d) { d.open = false; });
    });
    // у вікні застосунку (st.iframe без дозволу переходити у вкладці-власниці): застосунок і чужі сайти —
    // у новій вкладці, а не всередині вікна. Кнопок «Побудувати карту» у вікні й так не видно (site.css, nc-embed).
    if (root.classList.contains("nc-embed")) {
      document.querySelectorAll("a[href]").forEach(function (a) {
        var u = new URL(a.href, location.href);
        if (u.origin !== location.origin || /^\/karta(\/|$)/.test(u.pathname)) { a.target = "_blank"; a.rel = "noopener"; }
      });
    }
  }

  // ---- бібліотека: положення одне за раз (18.12.2026) ----
  // Без скрипту видно всі положення (і посилання #sign-Ari ведуть до них). Скрипт лишає видимим одне; кнопки-«чипи»
  // перемикають його без прокрутки, а посилання з #якорем (з інших сторінок, «Гідності» тощо) відкривають своє.
  function initLibTabs() {
    var groups = [].slice.call(document.querySelectorAll("[data-lib-tabs]"));
    if (!groups.length) return;
    function show(group, id) {
      var entries = group.querySelectorAll(".lib-entry"), found = false;
      [].forEach.call(entries, function (e) { if (e.id === id) found = true; });
      if (!found) id = entries.length ? entries[0].id : "";
      [].forEach.call(entries, function (e) { e.hidden = e.id !== id; });
      [].forEach.call(group.querySelectorAll(".lib-chips a"), function (a) {
        var on = a.getAttribute("href") === "#" + id;
        a.classList.toggle("on", on);
        if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
      });
    }
    function owner(id) {
      var el = id && document.getElementById(id);
      return el && el.classList.contains("lib-entry") ? el.closest("[data-lib-tabs]") : null;
    }
    function fromHash(scroll) {
      var id = decodeURIComponent(location.hash.slice(1)), g = owner(id);
      if (!g) return;
      show(g, id);
      if (scroll) g.scrollIntoView();
    }
    groups.forEach(function (g) { g.classList.add("tabs-on"); show(g, ""); });
    fromHash(true);
    // браузер сам гортає до пункту вже після цього (і після завантаження) — тоді ще раз до блоку, щоб кнопки було видно
    window.addEventListener("load", function () { setTimeout(function () { fromHash(true); }, 0); });
    window.addEventListener("hashchange", function () { fromHash(true); });
    document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a) return;
      var id = decodeURIComponent(a.getAttribute("href").slice(1)), g = owner(id);
      if (!g) return;
      if (a.closest(".lib-chips") && g.contains(a)) {        // кнопка над текстами: лише перемкнути, без прокрутки
        e.preventDefault();
        show(g, id);
        try { history.replaceState(null, "", "#" + id); } catch (err) {}
      } else {
        show(g, id);                                         // далі браузер сам перейде до вже видимого пункту
      }
    });
  }

  // ---- «Повня й молодик сьогодні» (19.12.2026): найближчі події з ZD.Syzygy (моменти, градус і затемнення
  // пораховано бібліотекою наперед); тексти беремо з розділів сторінки (#new-Ari, #full-Cap…) ----
  function initSyzygy() {
    var el = document.getElementById("zs-config"), box = document.querySelector("[data-syz]");
    if (!el || !box || !window.ZD || !ZD.Syzygy) return;
    var cfg = JSON.parse(el.textContent), L = cfg.labels, tz = cfg.tz || undefined, Z = ZD.Syzygy;
    var t = decode(Z), k = Z.k.split("").map(Number), e = Z.e.split("").map(Number);
    var lon = Z.l.split(",").map(function (x) { return parseInt(x, 36) / 100; });
    function lower(s) { return s.charAt(0).toLowerCase() + s.slice(1); }
    function info(i) {
      var key = cfg.signs[Math.floor(lon[i] / 30) % 12];
      return { key: key, deg: Math.floor(lon[i] % 30), kind: k[i] ? "full" : "new" };
    }
    function line(i, x) {
      return fill(L.line, { date: dateIn(t[i], tz) + (EN ? ", " : LG === "es" ? " de " : " ") + yearIn(t[i]), time: timeIn(t[i], tz), deg: x.deg,
                            gen: cfg.gen[x.key] });
    }
    function yearIn(min) { return new Intl.DateTimeFormat(LOC, { timeZone: tz, year: "numeric" }).format(new Date(min * 60000)).replace(/\D/g, ""); }
    function dayKey(min) { return new Intl.DateTimeFormat("en-CA", { timeZone: tz }).format(new Date(min * 60000)); }
    function card(i, label) {
      var x = info(i), sec = document.getElementById(x.kind + "-" + x.key);
      var text = sec ? sec.querySelector(".sign-text") : null, step = sec ? sec.querySelector(".sign-step") : null;
      var ecl = "";
      if (e[i]) {
        var href = cfg.ecl_urls[yearIn(t[i])];
        ecl = '<p class="note-box">' + esc(fill(L.eclipse, { name: lower(cfg.eclipses[e[i]]) })) +
          (href ? ' <a href="' + href + '">' + esc(L.eclipse_link) + "</a>" : "") + "</p>";
      }
      return '<div class="res-card"><div class="label">' + esc(label) + '</div><h3>' + (x.kind === "new" ? "🌑" : "🌕") +
        " " + esc(cfg.names[x.kind][x.key]) + "</h3>" +
        '<p class="small">' + esc(line(i, x)) + "</p>" + ecl + (text ? "<p>" + text.innerHTML + "</p>" : "") +
        (step ? "<p>" + step.innerHTML + "</p>" : "") + "</div>";
    }
    function render() {
      var now = Math.floor(Date.now() / 60000), j = lastAtOrBefore(t, now), today = dayKey(now), shown = [];
      if (j >= 0 && dayKey(t[j]) === today) shown.push([j, k[j] ? L.today_full : L.today_new]);
      [0, 1].forEach(function (kind) {
        if (shown.length && k[shown[0][0]] === kind) return;
        for (var n = j + 1; n < t.length; n++) if (k[n] === kind) {
          shown.push([n, dayKey(t[n]) === today ? (kind ? L.today_full : L.today_new) : (kind ? L.next_full : L.next_new)]);
          break;
        }
      });
      shown.sort(function (a, b) { return t[a[0]] - t[b[0]]; });
      box.innerHTML = shown.map(function (s) { return card(s[0], s[1]); }).join("");
      var list = document.querySelector("[data-syz-list]"), items = [];
      for (var n = j + 1; n < t.length && items.length < 8; n++) {
        var x = info(n);
        items.push("<li>" + (x.kind === "new" ? "🌑" : "🌕") + ' <a href="#' + x.kind + "-" + x.key + '"><b>' +
          esc(cfg.names[x.kind][x.key]) + "</b></a> — " +
          esc(line(n, x)) + (e[n] ? " · " + esc(cfg.eclipses[e[n]]) : "") + "</li>");
      }
      if (list) list.innerHTML = items.join("");
    }
    render();
    setInterval(render, 60000);
  }

  function start() { initChrome(); initCalc(); initAngle(); initToday(); initSyzygy(); initLibTabs(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
