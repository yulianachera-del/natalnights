"""Реклама Google AdSense на сторінках сайту (17.12.2026, рішення користувачки: сервіс безкоштовний, дохід — від реклами).

Поки номер видавця не задано, реклами немає зовсім: жодного стороннього скрипту, порожніх місць чи ads.txt
(тоді й політика конфіденційності лишається без розділу про рекламу — legal.privacy_md).

Увімкнути (після схвалення сайту в AdSense), під час збирання сайту й на сервері:
    ZIRNYK_ADSENSE_CLIENT=ca-pub-1234567890123456     номер видавця (AdSense → Обліковий запис → Інформація)
    ZIRNYK_ADSENSE_SLOT=1234567890                    необов'язково: рекламний блок унизу кожної сторінки
Без ZIRNYK_ADSENSE_SLOT працюють лише «Автоматичні оголошення» (місця обирає сам Google; вмикаються в AdSense).

Де реклама: лише на окремих сторінках (калькулятори, календарі, бібліотека). У застосунку /karta/ її немає — і в
самому застосунку, і на тих самих сторінках, відкритих у його вікні (клас nc-embed): скрипт там не завантажується.
Згоду на cookie для відвідувачів з ЄС/ЄЕЗ, Великої Британії й Швейцарії показує сертифікована платформа Google
(AdSense → Конфіденційність і повідомлення → Європейські правила): її приносить той самий скрипт, коду не треба.
"""
import html
import os
import re

CLIENT_RE = re.compile(r"^ca-pub-\d{16}$")
SLOT_RE = re.compile(r"^\d{6,12}$")
SCRIPT_HOST = "pagead2.googlesyndication.com"
# Сертифікаційний ідентифікатор Google у файлі ads.txt (однаковий для всіх видавців AdSense)
GOOGLE_CERT_ID = "f08c47fec0942fa0"
LABEL = "Реклама"


def client():
    """Номер видавця або "" (реклама вимкнена). Неправильний номер — помилка, щоб не зібрати сайт із ним."""
    value = os.environ.get("ZIRNYK_ADSENSE_CLIENT", "").strip()
    if value and not CLIENT_RE.match(value):
        raise SystemExit(f"ZIRNYK_ADSENSE_CLIENT має вигляд ca-pub- і 16 цифр, а задано: {value!r}")
    return value


def slot():
    value = os.environ.get("ZIRNYK_ADSENSE_SLOT", "").strip()
    if value and not SLOT_RE.match(value):
        raise SystemExit(f"ZIRNYK_ADSENSE_SLOT — лише цифри (номер блоку з AdSense), а задано: {value!r}")
    return value if client() else ""


def enabled():
    return bool(client())


def head_html():
    """Для <head> сторінки: позначка власника для AdSense і завантаження скрипту — лише поза вікном застосунку."""
    c = client()
    if not c:
        return ""
    src = f"https://{SCRIPT_HOST}/pagead/js/adsbygoogle.js?client={c}"
    return (f'<meta name="google-adsense-account" content="{html.escape(c)}">\n'
            "<script>(function(){var top=false;try{top=window.self===window.top}catch(e){}if(!top)return;"
            "var s=document.createElement('script');s.async=true;s.crossOrigin='anonymous';"
            f"s.src='{src}';document.head.appendChild(s);}})();</script>")


def slot_html(label=None):
    """Рекламний блок унизу сторінки (якщо задано номер блоку). У вікні застосунку прихований стилями й не запитується."""
    s = slot()
    if not s:
        return ""
    label = html.escape(label or LABEL)
    return (f'<aside class="ad-slot" aria-label="{label}"><p class="ad-label">{label}</p>'
            f'<ins class="adsbygoogle" style="display:block" data-ad-client="{html.escape(client())}" '
            f'data-ad-slot="{s}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
            "<script>if(!document.documentElement.classList.contains('nc-embed'))"
            "(window.adsbygoogle=window.adsbygoogle||[]).push({});</script></aside>")


def ads_txt():
    """Вміст /ads.txt (AdSense перевіряє, хто має право продавати рекламу на домені) або None."""
    c = client()
    if not c:
        return None
    return f"google.com, {c.removeprefix('ca-')}, DIRECT, {GOOGLE_CERT_ID}\n"
