"""Статистика відвідувань сторінок сайту без стеження (23.12.2026, пункт 12 списку: що читають найбільше).

Сервіс — Plausible: без файлів cookie, без IP-адрес у сховищі, без профілів людей. Рахує перегляди сторінок.
Сам сервіс обирає власниця: або власний Plausible (безкоштовний код, свій сервер), або Plausible Cloud (платний).

Поки адреса скрипта не задана, статистики немає зовсім: жодного скрипта, і політика конфіденційності лишається
з фразою «статистики відвідувань сайт не веде» (legal.privacy_md).

Увімкнути (під час збирання сайту й на сервері):
    ZIRNYK_STATS_SRC=https://stats.example.com/js/script.js   адреса скрипта Plausible (https, .js)
    ZIRNYK_STATS_DOMAIN=natalnights.example                   домен сайту, як його бачить Plausible

Статистика — лише на сторінках сайту (як у AdSense). Застосунок /karta/ її не завантажує, і сторінки, відкриті
всередині інших сторінок (вбудовані у вікно, window.self !== window.top), теж не рахуються.
"""
import html
import os
import re

NAME = "Plausible"
SRC_RE = re.compile(r"^https:\/\/[A-Za-z0-9.-]+(:\d+)?\/[^\s\"'<>]*\.js$")
DOMAIN_RE = re.compile(r"^[A-Za-z0-9.-]+$")


def src():
    """Адреса скрипта або "" (статистика вимкнена). Неправильна адреса — помилка, щоб не зібрати сайт із нею."""
    value = os.environ.get("ZIRNYK_STATS_SRC", "").strip()
    if value and not SRC_RE.match(value):
        raise SystemExit(f"ZIRNYK_STATS_SRC має бути https-адресою .js-файлу, а задано: {value!r}")
    return value


def domain():
    value = os.environ.get("ZIRNYK_STATS_DOMAIN", "").strip()
    if value and not DOMAIN_RE.match(value):
        raise SystemExit(f"ZIRNYK_STATS_DOMAIN — лише назва домену, а задано: {value!r}")
    return value


def enabled():
    return bool(src() and domain())


def head_html():
    """Для <head> сторінки сайту: скрипт завантажується лише поза вікном застосунку (як і реклама)."""
    if not enabled():
        return ""
    s = html.escape(src())
    d = html.escape(domain())
    return ("<script>(function(){var top=false;try{top=window.self===window.top}catch(e){}if(!top)return;"
            "var s=document.createElement('script');s.defer=true;s.setAttribute('data-domain','" + d + "');"
            "s.src='" + s + "';document.head.appendChild(s);})();</script>")
