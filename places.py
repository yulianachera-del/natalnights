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


# Країни французькою (01.01.2027): ті самі, що в COUNTRY_ES, і франкомовні країни Африки та заморські території
COUNTRY_FR = {
    "AR": "Argentine", "BO": "Bolivie", "BR": "Brésil", "CL": "Chili", "CO": "Colombie", "CR": "Costa Rica",
    "CU": "Cuba", "DO": "République dominicaine", "EC": "Équateur", "SV": "Salvador", "GT": "Guatemala",
    "HN": "Honduras", "MX": "Mexique", "NI": "Nicaragua", "PA": "Panama", "PY": "Paraguay", "PE": "Pérou",
    "PR": "Porto Rico", "UY": "Uruguay", "VE": "Venezuela", "US": "États-Unis", "CA": "Canada", "BZ": "Belize",
    "GY": "Guyana", "SR": "Suriname", "GF": "Guyane", "HT": "Haïti", "JM": "Jamaïque", "TT": "Trinité-et-Tobago",
    "BS": "Bahamas", "BB": "Barbade", "GP": "Guadeloupe", "MQ": "Martinique", "CW": "Curaçao", "AW": "Aruba",
    "ES": "Espagne", "PT": "Portugal", "FR": "France", "IT": "Italie", "DE": "Allemagne", "AT": "Autriche",
    "CH": "Suisse", "GB": "Royaume-Uni", "IE": "Irlande", "NL": "Pays-Bas", "BE": "Belgique", "LU": "Luxembourg",
    "DK": "Danemark", "NO": "Norvège", "SE": "Suède", "FI": "Finlande", "IS": "Islande", "EE": "Estonie",
    "LV": "Lettonie", "LT": "Lituanie", "PL": "Pologne", "CZ": "Tchéquie", "SK": "Slovaquie", "HU": "Hongrie",
    "RO": "Roumanie", "BG": "Bulgarie", "RS": "Serbie", "HR": "Croatie", "SI": "Slovénie",
    "BA": "Bosnie-Herzégovine", "ME": "Monténégro", "MK": "Macédoine du Nord", "AL": "Albanie", "XK": "Kosovo",
    "GR": "Grèce", "CY": "Chypre", "MT": "Malte", "UA": "Ukraine", "BY": "Biélorussie", "MD": "Moldavie",
    "RU": "Russie", "LI": "Liechtenstein", "MC": "Monaco", "AD": "Andorre", "SM": "Saint-Marin", "SJ": "Svalbard",
    "TR": "Turquie", "GE": "Géorgie", "AM": "Arménie", "AZ": "Azerbaïdjan", "KZ": "Kazakhstan",
    "UZ": "Ouzbékistan", "KG": "Kirghizistan", "TJ": "Tadjikistan", "TM": "Turkménistan", "IL": "Israël",
    "PS": "Palestine", "LB": "Liban", "SY": "Syrie", "JO": "Jordanie", "IQ": "Irak", "IR": "Iran",
    "SA": "Arabie saoudite", "AE": "Émirats arabes unis", "QA": "Qatar", "KW": "Koweït", "BH": "Bahreïn",
    "OM": "Oman", "YE": "Yémen", "AF": "Afghanistan", "PK": "Pakistan", "IN": "Inde", "BD": "Bangladesh",
    "LK": "Sri Lanka", "NP": "Népal", "CN": "Chine", "TW": "Taïwan", "HK": "Hong Kong", "MN": "Mongolie",
    "JP": "Japon", "KR": "Corée du Sud", "KP": "Corée du Nord", "TH": "Thaïlande", "VN": "Viêt Nam",
    "KH": "Cambodge", "LA": "Laos", "MM": "Birmanie", "MY": "Malaisie", "SG": "Singapour", "ID": "Indonésie",
    "PH": "Philippines", "EG": "Égypte", "MA": "Maroc", "DZ": "Algérie", "TN": "Tunisie", "LY": "Libye",
    "SD": "Soudan", "ET": "Éthiopie", "KE": "Kenya", "TZ": "Tanzanie", "UG": "Ouganda", "NG": "Nigeria",
    "GH": "Ghana", "SN": "Sénégal", "CI": "Côte d’Ivoire", "CM": "Cameroun",
    "CD": "République démocratique du Congo", "AO": "Angola", "MZ": "Mozambique", "ZA": "Afrique du Sud",
    "ZW": "Zimbabwe", "ZM": "Zambie", "MG": "Madagascar", "GQ": "Guinée équatoriale", "AU": "Australie",
    "NZ": "Nouvelle-Zélande", "RE": "La Réunion", "YT": "Mayotte", "NC": "Nouvelle-Calédonie",
    "PF": "Polynésie française", "BF": "Burkina Faso", "ML": "Mali", "NE": "Niger", "TD": "Tchad", "TG": "Togo",
    "BJ": "Bénin", "GN": "Guinée", "CG": "Congo", "GA": "Gabon", "CF": "République centrafricaine",
    "RW": "Rwanda", "BI": "Burundi", "DJ": "Djibouti", "MR": "Mauritanie", "MU": "Maurice", "KM": "Comores",
    "SC": "Seychelles", "VU": "Vanuatu",
}


def country_name(city):
    import i18n
    if i18n.es():                       # іспанською — з довідника (28.12.2026), якщо країни там немає — з бази
        return COUNTRY_ES.get(city.get("cc"), "") or city.get("country", "") or city.get("cc", "")
    if i18n.fr():
        return COUNTRY_FR.get(city.get("cc"), "") or city.get("country", "") or city.get("cc", "")
    if i18n.foreign():                  # інші мови — назва країни з бази (англійська)
        return city.get("country", "") or city.get("cc", "")
    return COUNTRY_UK.get(city.get("cc"), city.get("country", ""))


def place_label(city, query=""):
    """«Київ, Україна» — для рядка «чия карта» і PDF."""
    country = country_name(city)
    return city_name(city, query) + (f", {country}" if country else "")
