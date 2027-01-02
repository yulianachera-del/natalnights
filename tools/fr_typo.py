"""Французька типографіка в модулях *_fr.py (01.01.2027): нерозривний пробіл перед « : ; ! ? » » і після « « »,
апостроф ’ замість '. Тексти пишемо звичайними пробілами, потім: python tools/fr_typo.py texts_…_fr.py legal_fr.py
Повторний запуск нічого не змінює. У коді цих модулів рядки — в подвійних лапках (крім HTML, де ' стоїть біля < > {)."""
import re
import sys

NB = "\u00a0"


def fix(text):
    text = re.sub(r"(?<=[A-Za-zÀ-ÿœŒ])'(?=[A-Za-zÀ-ÿœŒ{«])", "’", text)
    text = re.sub(r"« ", "«" + NB, text)
    return re.sub(r"(?<=\S) (?=[:;!?»](?:[\s\"<)*.,»\]]|$))", NB, text, flags=re.M)


if __name__ == "__main__":
    for name in sys.argv[1:]:
        raw = open(name, encoding="utf-8", newline="").read()
        new = fix(raw)
        if new != raw:
            open(name, "w", encoding="utf-8", newline="").write(new)
        print(name, "змінено" if new != raw else "без змін")
