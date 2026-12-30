"""Назви місць українською для показу (у базі міст назви англійські).

Лише для підписів: розрахунок і історичні правила часу й далі беруть англійську назву з бази.
Місто: якщо його шукали українською чи іншою кирилицею й назва точно збіглася з однією з назв у базі,
показуємо її так, як ввели (бо однозначно вибрати українську назву з бази неможливо: там змішані мови).
Країна — за кодом із довідника нижче; якщо країни немає в довіднику, лишається англійська назва.
"""
COUNTRY_UK = {
    "UA": "Україна", "PL": "Польща", "RU": "Росія", "BY": "Білорусь", "MD": "Молдова", "RO": "Румунія",
    "HU": "Угорщина", "SK": "Словаччина", "CZ": "Чехія", "DE": "Німеччина", "AT": "Австрія", "CH": "Швейцарія",
    "FR": "Франція", "IT": "Італія", "ES": "Іспанія", "PT": "Португалія", "GB": "Велика Британія",
    "IE": "Ірландія", "NL": "Нідерланди", "BE": "Бельгія", "LU": "Люксембург", "DK": "Данія", "NO": "Норвегія",
    "SE": "Швеція", "FI": "Фінляндія", "IS": "Ісландія", "EE": "Естонія", "LV": "Латвія", "LT": "Литва",
    "BG": "Болгарія", "RS": "Сербія", "HR": "Хорватія", "SI": "Словенія", "BA": "Боснія і Герцеговина",
    "ME": "Чорногорія", "MK": "Північна Македонія", "AL": "Албанія", "GR": "Греція", "CY": "Кіпр", "MT": "Мальта",
    "TR": "Туреччина", "GE": "Грузія", "AM": "Вірменія", "AZ": "Азербайджан", "KZ": "Казахстан",
    "UZ": "Узбекистан", "KG": "Киргизстан", "TJ": "Таджикистан", "TM": "Туркменістан", "IL": "Ізраїль",
    "EG": "Єгипет", "AE": "ОАЕ", "SA": "Саудівська Аравія", "IN": "Індія", "CN": "Китай", "JP": "Японія",
    "KR": "Південна Корея", "TH": "Таїланд", "VN": "В'єтнам", "ID": "Індонезія", "AU": "Австралія",
    "NZ": "Нова Зеландія", "US": "США", "CA": "Канада", "MX": "Мексика", "BR": "Бразилія", "AR": "Аргентина",
    "CL": "Чилі", "CO": "Колумбія", "PE": "Перу", "ZA": "ПАР", "MA": "Марокко", "TN": "Туніс", "NP": "Непал",
    "SJ": "Шпіцберген", "LI": "Ліхтенштейн", "MC": "Монако",
}

# Іспанською (28.12.2026, етап 6 — вичитка: відвідувач бачив «Lima, Peru»): назви країн за кодом; усі країни
# Латинської Америки й Карибів, Європа, найбільші країни Азії, Африки й Океанії; решта — назва з бази (англійська)
COUNTRY_ES = {
    # América
    "AR": "Argentina", "BO": "Bolivia", "BR": "Brasil", "CL": "Chile", "CO": "Colombia", "CR": "Costa Rica",
    "CU": "Cuba", "DO": "República Dominicana", "EC": "Ecuador", "SV": "El Salvador", "GT": "Guatemala",
    "HN": "Honduras", "MX": "México", "NI": "Nicaragua", "PA": "Panamá", "PY": "Paraguay", "PE": "Perú",
    "PR": "Puerto Rico", "UY": "Uruguay", "VE": "Venezuela", "US": "Estados Unidos", "CA": "Canadá",
    "BZ": "Belice", "GY": "Guyana", "SR": "Surinam", "GF": "Guayana Francesa", "HT": "Haití", "JM": "Jamaica",
    "TT": "Trinidad y Tobago", "BS": "Bahamas", "BB": "Barbados", "GP": "Guadalupe", "MQ": "Martinica",
    "CW": "Curazao", "AW": "Aruba",
    # Europa
    "ES": "España", "PT": "Portugal", "FR": "Francia", "IT": "Italia", "DE": "Alemania", "AT": "Austria",
    "CH": "Suiza", "GB": "Reino Unido", "IE": "Irlanda", "NL": "Países Bajos", "BE": "Bélgica",
    "LU": "Luxemburgo", "DK": "Dinamarca", "NO": "Noruega", "SE": "Suecia", "FI": "Finlandia", "IS": "Islandia",
    "EE": "Estonia", "LV": "Letonia", "LT": "Lituania", "PL": "Polonia", "CZ": "Chequia", "SK": "Eslovaquia",
    "HU": "Hungría", "RO": "Rumania", "BG": "Bulgaria", "RS": "Serbia", "HR": "Croacia", "SI": "Eslovenia",
    "BA": "Bosnia y Herzegovina", "ME": "Montenegro", "MK": "Macedonia del Norte", "AL": "Albania",
    "XK": "Kosovo", "GR": "Grecia", "CY": "Chipre", "MT": "Malta", "UA": "Ucrania", "BY": "Bielorrusia",
    "MD": "Moldavia", "RU": "Rusia", "LI": "Liechtenstein", "MC": "Mónaco", "AD": "Andorra",
    "SM": "San Marino", "SJ": "Svalbard",
    # Asia y Oriente Medio
    "TR": "Turquía", "GE": "Georgia", "AM": "Armenia", "AZ": "Azerbaiyán", "KZ": "Kazajistán",
    "UZ": "Uzbekistán", "KG": "Kirguistán", "TJ": "Tayikistán", "TM": "Turkmenistán", "IL": "Israel",
    "PS": "Palestina", "LB": "Líbano", "SY": "Siria", "JO": "Jordania", "IQ": "Irak", "IR": "Irán",
    "SA": "Arabia Saudita", "AE": "Emiratos Árabes Unidos", "QA": "Catar", "KW": "Kuwait", "BH": "Baréin",
    "OM": "Omán", "YE": "Yemen", "AF": "Afganistán", "PK": "Pakistán", "IN": "India", "BD": "Bangladés",
    "LK": "Sri Lanka", "NP": "Nepal", "CN": "China", "TW": "Taiwán", "HK": "Hong Kong", "MN": "Mongolia",
    "JP": "Japón", "KR": "Corea del Sur", "KP": "Corea del Norte", "TH": "Tailandia", "VN": "Vietnam",
    "KH": "Camboya", "LA": "Laos", "MM": "Myanmar", "MY": "Malasia", "SG": "Singapur", "ID": "Indonesia",
    "PH": "Filipinas",
    # África
    "EG": "Egipto", "MA": "Marruecos", "DZ": "Argelia", "TN": "Túnez", "LY": "Libia", "SD": "Sudán",
    "ET": "Etiopía", "KE": "Kenia", "TZ": "Tanzania", "UG": "Uganda", "NG": "Nigeria", "GH": "Ghana",
    "SN": "Senegal", "CI": "Costa de Marfil", "CM": "Camerún", "CD": "República Democrática del Congo",
    "AO": "Angola", "MZ": "Mozambique", "ZA": "Sudáfrica", "ZW": "Zimbabue", "ZM": "Zambia",
    "MG": "Madagascar", "GQ": "Guinea Ecuatorial",
    # Oceanía
    "AU": "Australia", "NZ": "Nueva Zelanda",
}


def _is_cyrillic(text):
    return any("Ѐ" <= ch <= "ӿ" for ch in text)


def city_name(city, query=""):
    """Назва міста для показу: як її ввели кирилицею, якщо вона точно є серед назв цього міста."""
    import i18n
    q = (query or "").strip()
    if i18n.foreign():                  # англійська (21.12.2026) й інші мови: назва з бази, латиницею
        return city["name"]
    if q and _is_cyrillic(q) and q.lower() in (a.lower() for a in city.get("alt", [])):
        return q[0].upper() + q[1:]
    return city["name"]


def country_name(city):
    import i18n
    if i18n.es():                       # іспанською — з довідника (28.12.2026), якщо країни там немає — з бази
        return COUNTRY_ES.get(city.get("cc"), "") or city.get("country", "") or city.get("cc", "")
    if i18n.foreign():                  # інші мови — назва країни з бази (англійська)
        return city.get("country", "") or city.get("cc", "")
    return COUNTRY_UK.get(city.get("cc"), city.get("country", ""))


def place_label(city, query=""):
    """«Київ, Україна» — для рядка «чия карта» і PDF."""
    country = country_name(city)
    return city_name(city, query) + (f", {country}" if country else "")
