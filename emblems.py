"""Символи-образи: прості лінійні малюнки (SVG) до словесних образів тлумачення.

Кожен образ, що трапляється в «Основі карти» (символ опори, архетип планети, символ знака, стихії, півкулі,
форми карти чи фігури), має тут власний малюнок 64×64. Малюнки авторські, без зовнішніх картинок.
Лише оформлення: на розрахунок і тексти не впливає.
"""
import base64
import html

ACCENT, SOFT = "#8a3f16", "#f1e5d3"

# Назва образу (як у текстах, з малої літери) → вміст SVG. Лінії малюються кольором ACCENT;
# fill="A" — заливка акцентом, fill="S" — м'яка заливка.
DRAW = {
    # --- архетипи планет -------------------------------------------------------------------
    "правитель": '<path d="M14 44 L10 22 L22 32 L32 14 L42 32 L54 22 L50 44 Z"/><path d="M14 51 H50"/>'
                 '<circle cx="32" cy="14" r="2" fill="A"/>',
    "берегиня": '<path d="M40 10 A22 22 0 1 0 54 46 A17 17 0 1 1 40 10 Z" fill="S"/>'
                '<path d="M30 30 L32 25 L34 30 L39 32 L34 34 L32 39 L30 34 L25 32 Z" fill="A"/>',
    "вісник": '<rect x="20" y="22" width="30" height="22" rx="2" fill="S"/><path d="M20 22 L35 35 L50 22"/>'
              '<path d="M18 28 H6 M18 34 H10 M18 40 H4"/>',
    "митець": '<path d="M32 10 C16 10 8 22 10 34 C12 48 26 54 31 48 C35 44 30 39 35 37 C40 35 46 40 51 35 '
              'C57 29 53 10 32 10 Z" fill="S"/><circle cx="22" cy="25" r="3"/><circle cx="32" cy="19" r="3"/>'
              '<circle cx="43" cy="23" r="3"/><circle cx="20" cy="37" r="3"/>',
    "воїн": '<path d="M32 8 L51 15 V31 C51 44 43 51 32 56 C21 51 13 44 13 31 V15 Z" fill="S"/>'
            '<path d="M32 18 V46 M22 28 H42"/>',
    "мудрець": '<path d="M32 18 C26 13 16 13 9 15 V48 C16 46 26 46 32 51 C38 46 48 46 55 48 V15 C48 13 38 13 32 18 Z" '
               'fill="S"/><path d="M32 18 V51 M15 23 C20 22 24 22 27 24 M15 31 C20 30 24 30 27 32"/>',
    "архітектор": '<path d="M9 25 L32 11 L55 25 Z" fill="S"/><path d="M15 25 V50 M25 25 V50 M39 25 V50 M49 25 V50"/>'
                  '<path d="M9 53 H55"/>',
    "винахідник": '<path d="M37 6 L17 36 H30 L26 58 L47 26 H34 Z" fill="S"/>'
                  '<path d="M52 10 L56 6 M54 18 H59 M10 46 L6 50"/>',
    "мрійник": '<path d="M17 46 H46 A10 10 0 0 0 44 26 A13 13 0 0 0 20 28 A9 9 0 0 0 17 46 Z" fill="S"/>'
               '<path d="M50 8 L51.5 12.5 L56 14 L51.5 15.5 L50 20 L48.5 15.5 L44 14 L48.5 12.5 Z" fill="A"/>'
               '<circle cx="14" cy="16" r="1.6" fill="A"/>',
    "алхімік": '<path d="M26 9 H38 M28 9 V26 L14 50 C12 54 14 57 18 57 H46 C50 57 52 54 50 50 L36 26 V9"/>'
               '<path d="M19 42 H45 L50 50 C52 54 50 57 46 57 H18 C14 57 12 54 14 50 Z" fill="S"/>'
               '<circle cx="28" cy="49" r="2" fill="A"/><circle cx="36" cy="46" r="1.5" fill="A"/>',
    # --- символи знаків ---------------------------------------------------------------------
    "іскра": '<path d="M32 18 L35 29 L46 32 L35 35 L32 46 L29 35 L18 32 L29 29 Z" fill="S"/>'
             '<path d="M32 5 V11 M32 53 V59 M5 32 H11 M53 32 H59 M13 13 L17 17 M51 13 L47 17 M13 51 L17 47 '
             'M51 51 L47 47"/>',
    "дуб": '<path d="M32 8 C22 8 16 16 18 24 C9 26 9 39 19 41 C22 47 42 47 45 41 C55 39 55 26 46 24 C48 16 42 8 32 8 Z" '
           'fill="S"/><path d="M29 43 V56 M35 43 V56 M22 57 H42 M32 46 L27 40 M32 48 L38 41"/>',
    "перехрестя доріг": '<path d="M32 8 V57 M22 57 H42"/><path d="M32 14 H48 L53 19 L48 24 H32 Z" fill="S"/>'
                        '<path d="M32 29 H16 L11 34 L16 39 H32 Z" fill="S"/>',
    "мушля з перлиною": '<path d="M9 42 C9 22 21 10 32 10 C43 10 55 22 55 42 Z" fill="S"/>'
                        '<path d="M32 42 V12 M32 42 L20 16 M32 42 L44 16 M32 42 L12 30 M32 42 L52 30"/>'
                        '<circle cx="32" cy="51" r="5" fill="A"/>',
    "сонце на сцені": '<path d="M19 40 A13 13 0 0 1 45 40" fill="S"/>'
                      '<path d="M32 13 V20 M16 23 L20 27 M48 23 L44 27 M9 35 H14 M50 35 H55"/>'
                      '<path d="M6 40 H58 M11 40 V54 M53 40 V54 M6 54 H58"/>',
    "майстерня": '<path d="M13 52 L35 30"/><path d="M29 23 L41 35 L50 26 L38 14 Z" fill="S"/>'
                 '<path d="M10 58 H54 M44 58 V46 H54"/>',
    "міст": '<path d="M5 38 H59"/><path d="M9 38 C17 20 47 20 55 38" fill="S"/>'
            '<path d="M20 29 V38 M32 25 V38 M44 29 V38"/>'
            '<path d="M8 48 Q14 44 20 48 T32 48 T44 48 T56 48 M14 55 Q20 51 26 55 T38 55 T50 55"/>',
    "глибокий колодязь": '<path d="M10 22 L32 9 L54 22 Z" fill="S"/><path d="M17 22 V34 M47 22 V34 M32 22 V38"/>'
                         '<path d="M15 34 H49 V56 H15 Z" fill="S"/><path d="M15 41 H49 M15 48 H49 M26 34 V41 '
                         'M38 41 V48 M26 48 V56"/>',
    "стріла в небо": '<path d="M10 54 L48 16"/><path d="M33 15 H49 V31"/><path d="M10 54 L8 46 M10 54 L18 56"/>'
                     '<path d="M48 44 L50 49 L55 51 L50 53 L48 58 L46 53 L41 51 L46 49 Z" fill="A"/>'
                     '<circle cx="20" cy="14" r="1.6" fill="A"/>',
    "гора": '<path d="M5 53 L24 21 L32 32 L41 16 L59 53 Z" fill="S"/><path d="M36 25 L41 16 L46 25 L43 23 L39 26 Z" '
            'fill="A"/>',
    "мережа зірок": '<path d="M14 20 L32 11 L50 22 L41 43 L20 47 Z M32 11 L41 43 M14 20 L41 43"/>'
                    '<circle cx="14" cy="20" r="3.5" fill="A"/><circle cx="32" cy="11" r="3.5" fill="A"/>'
                    '<circle cx="50" cy="22" r="3.5" fill="A"/><circle cx="41" cy="43" r="3.5" fill="A"/>'
                    '<circle cx="20" cy="47" r="3.5" fill="A"/>',
    "океан": '<path d="M5 24 Q13 16 21 24 T37 24 T53 24 T61 22"/><path d="M3 37 Q11 29 19 37 T35 37 T51 37 T61 35"/>'
             '<path d="M5 50 Q13 42 21 50 T37 50 T53 50 T61 48"/>',
    # --- стихії -----------------------------------------------------------------------------
    "вогнище": '<path d="M32 6 C40 18 48 24 48 36 C48 46 41 52 32 52 C23 52 16 46 16 36 C16 28 22 24 24 16 '
               'C28 22 30 24 32 6 Z" fill="S"/><path d="M32 32 C36 38 38 40 38 44 C38 48 35 50 32 50 C29 50 26 48 '
               '26 44 C26 40 30 38 32 32 Z" fill="A"/><path d="M14 60 L50 54 M14 54 L50 60"/>',
    "родючий ґрунт": '<path d="M7 45 H57 M13 53 H27 M35 53 H51 M20 59 H44"/><path d="M32 45 V25"/>'
                     '<path d="M32 33 C22 33 17 25 17 18 C26 18 32 25 32 33 Z" fill="S"/>'
                     '<path d="M32 28 C32 20 38 13 47 13 C47 22 41 28 32 28 Z" fill="S"/>',
    "вітер": '<path d="M6 24 H40 A8 8 0 1 0 32 16"/><path d="M6 36 H48 A8 8 0 1 1 40 44"/><path d="M6 48 H28"/>',
    "глибока річка": '<path d="M18 6 C38 16 8 30 28 40 C42 48 28 54 36 60 L50 60 C42 54 56 48 42 40 '
                     'C22 30 52 16 32 6 Z" fill="S"/><path d="M26 22 Q30 20 32 23 M30 46 Q34 44 37 47"/>',
    # --- півкулі ----------------------------------------------------------------------------
    "коріння": '<path d="M9 28 H55"/><path d="M32 28 V12"/><path d="M32 18 C26 18 22 14 22 9 C28 9 32 13 32 18 Z" '
               'fill="S"/><path d="M32 16 C32 11 36 7 42 7 C42 12 38 16 32 16 Z" fill="S"/>'
               '<path d="M32 28 C28 38 20 41 13 52 M32 28 C34 40 30 47 30 58 M32 28 C38 36 46 41 52 52 '
               'M24 40 L18 40 M42 42 L46 46"/>',
    "висока крона": '<path d="M32 5 C18 5 10 17 14 29 C10 39 22 45 32 41 C42 45 54 39 50 29 C54 17 46 5 32 5 Z" '
                    'fill="S"/><path d="M32 41 V59 M32 51 L24 45 M32 48 L40 42 M22 59 H42"/>',
    "капітан": '<path d="M12 36 C12 21 52 21 52 36 Z" fill="S"/><path d="M9 36 H55 L50 43 H14 Z"/>'
               '<path d="M32 25 L33.5 29 L37.5 29.3 L34.4 31.8 L35.4 35.6 L32 33.4 L28.6 35.6 L29.6 31.8 L26.5 29.3 '
               'L30.5 29 Z" fill="A"/>',
    "танець удвох": '<circle cx="24" cy="32" r="13" fill="S"/><circle cx="40" cy="32" r="13"/>'
                    '<path d="M32 22 C35 26 35 38 32 42"/>',
    # --- форми карти ------------------------------------------------------------------------
    "лінза": '<path d="M27 8 C35 20 35 44 27 56 C19 44 19 20 27 8 Z" fill="S"/>'
             '<path d="M3 20 H21 M3 32 H22 M3 44 H21 M33 20 L56 32 M34 32 H56 M33 44 L56 32"/>'
             '<circle cx="57" cy="32" r="3.5" fill="A"/>',
    "чаша": '<path d="M9 24 H55 C55 41 45 49 32 49 C19 49 9 41 9 24 Z" fill="S"/><path d="M32 49 V56 M22 57 H42"/>'
            '<path d="M18 31 C22 37 26 40 32 41"/>',
    "відро з ручкою": '<path d="M16 28 L20 56 H44 L48 28 Z" fill="S"/><path d="M16 28 C16 6 48 6 48 28"/>'
                      '<path d="M18 38 H46"/>',
    "локомотив": '<path d="M8 24 H44 V44 H8 Z" fill="S"/><path d="M44 14 H56 V44 H44 M47 20 H53 V28 H47 Z"/>'
                 '<path d="M15 24 V13 H24 V24"/><circle cx="17" cy="47" r="6" fill="A"/><circle cx="37" cy="47" r="6" '
                 'fill="A"/><circle cx="20" cy="7" r="3"/><circle cx="28" cy="5" r="2"/>',
    "гойдалка": '<path d="M5 32 L59 20"/><path d="M26 47 L32 28 L38 47 Z" fill="S"/><path d="M8 51 H56"/>'
                '<circle cx="11" cy="24" r="5" fill="A"/><circle cx="53" cy="12" r="5" fill="A"/>',
    "зоряне небо": '<path d="M18 8 L20.5 15.5 L28 18 L20.5 20.5 L18 28 L15.5 20.5 L8 18 L15.5 15.5 Z" fill="S"/>'
                   '<path d="M46 34 L48 40 L54 42 L48 44 L46 50 L44 44 L38 42 L44 40 Z" fill="S"/>'
                   '<circle cx="44" cy="12" r="2.5" fill="A"/><circle cx="54" cy="22" r="1.6" fill="A"/>'
                   '<circle cx="30" cy="34" r="2" fill="A"/><circle cx="14" cy="44" r="2.5" fill="A"/>'
                   '<circle cx="24" cy="56" r="1.6" fill="A"/><circle cx="56" cy="56" r="2" fill="A"/>',
    # --- фігури й інші акценти --------------------------------------------------------------
    "осередок сил": '<circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="15" fill="S"/>'
                    '<circle cx="32" cy="32" r="6" fill="A"/>',
    "кермо": '<circle cx="32" cy="32" r="17" stroke-width="4.5"/><circle cx="32" cy="32" r="5" fill="A"/>'
             '<path d="M32 9 V27 M32 37 V55 M9 32 H27 M37 32 H55 M16 16 L28.5 28.5 M48 16 L35.5 28.5 '
             'M16 48 L28.5 35.5 M48 48 L35.5 35.5"/>'
             '<circle cx="32" cy="6" r="3" fill="A"/><circle cx="32" cy="58" r="3" fill="A"/>'
             '<circle cx="6" cy="32" r="3" fill="A"/><circle cx="58" cy="32" r="3" fill="A"/>'
             '<circle cx="13.6" cy="13.6" r="3" fill="A"/><circle cx="50.4" cy="13.6" r="3" fill="A"/>'
             '<circle cx="13.6" cy="50.4" r="3" fill="A"/><circle cx="50.4" cy="50.4" r="3" fill="A"/>',
    "чотири вітри": '<circle cx="32" cy="32" r="11"/><path d="M32 4 L36 28 L60 32 L36 36 L32 60 L28 36 L4 32 L28 28 Z" '
                    'fill="S"/>',
    "натягнутий лук": '<path d="M22 6 C46 18 46 46 22 58"/><path d="M22 6 L12 32 L22 58"/><path d="M12 32 H58"/>'
                      '<path d="M51 25 L58 32 L51 39" fill="S"/>',
    "замкнене коло": '<circle cx="32" cy="32" r="24"/><path d="M32 9 L52 43 H12 Z" fill="S"/>'
                     '<circle cx="32" cy="9" r="3" fill="A"/><circle cx="52" cy="43" r="3" fill="A"/>'
                     '<circle cx="12" cy="43" r="3" fill="A"/>',
    "повітряний змій": '<path d="M32 5 L48 25 L32 45 L16 25 Z" fill="S"/><path d="M32 5 V45 M16 25 H48"/>'
                       '<path d="M32 45 C27 50 37 53 32 59"/><path d="M29 51 L26 49 M35 55 L38 53"/>',
    "стрілка компаса": '<circle cx="32" cy="32" r="25"/><path d="M32 11 L38 32 L32 53 L26 32 Z" fill="S"/>'
                       '<path d="M32 11 L38 32 H26 Z" fill="A"/><circle cx="32" cy="32" r="2.5"/>',
    "двоє господарів": '<circle cx="17" cy="17" r="7" fill="S"/><path d="M22 22 L52 52 M44 44 L49 39 M48 48 L53 43"/>'
                       '<circle cx="47" cy="17" r="7" fill="S"/><path d="M42 22 L12 52 M20 44 L15 39 M16 48 L11 43"/>',
    "камертон": '<path d="M24 6 V30 C24 39 40 39 40 30 V6"/><path d="M32 38 V59"/>'
                '<path d="M15 12 C11 16 11 22 15 26 M49 12 C53 16 53 22 49 26 M9 8 C3 15 3 23 9 30 '
                'M55 8 C61 15 61 23 55 30"/>',
    "порожня клітинка": '<rect x="10" y="10" width="19" height="19" rx="3" fill="S"/>'
                        '<rect x="35" y="10" width="19" height="19" rx="3" fill="S"/>'
                        '<rect x="10" y="35" width="19" height="19" rx="3" fill="S"/>'
                        '<rect x="35" y="35" width="19" height="19" rx="3" stroke-dasharray="3 3"/>',
    "єдиний голос": '<path d="M38 10 V44"/><ellipse cx="31" cy="45" rx="8" ry="6" fill="A" transform="rotate(-20 31 45)"/>'
                    '<path d="M38 10 C46 14 50 20 47 29"/><path d="M14 22 C10 28 10 36 14 42 M52 38 C55 42 55 48 52 52"/>',
    "острів": '<path d="M4 50 Q12 46 20 50 T36 50 T52 50 T62 49"/><path d="M14 47 C20 37 44 37 50 47 Z" fill="S"/>'
              '<path d="M32 40 C32 30 30 23 28 17"/><path d="M28 17 C22 12 15 14 12 19 M28 17 C34 11 42 13 45 18 '
              'M28 17 C24 21 22 27 22 30 M28 17 C33 20 36 25 36 28"/>',
}


# --- малюнки до образів, яких немає серед символів опор -----------------------------------------
DRAW.update({
    "сірник": '<path d="M12 56 L40 24" stroke-width="4"/><circle cx="42" cy="21" r="5" fill="A"/>'
              '<path d="M45 15 C41 10 45 5 47 2 C53 8 54 14 49 18 Z" fill="S"/>',
    "вітрина": '<path d="M8 20 L12 9 H52 L56 20 Z" fill="S"/><path d="M21 9 L19 20 M32 9 V20 M43 9 L45 20"/>'
               '<path d="M11 20 V54 H53 V20"/><rect x="16" y="26" width="32" height="20" rx="1" fill="S"/>'
               '<circle cx="25" cy="38" r="4"/><path d="M34 42 V32 H42 V42"/><path d="M6 54 H58"/>',
    "дзеркало": '<ellipse cx="32" cy="26" rx="15" ry="19" fill="S"/><ellipse cx="32" cy="26" rx="10" ry="14"/>'
                '<path d="M25 20 L31 13 M25 28 L37 15"/><path d="M32 45 V55 M21 57 H43"/>',
    "прожектор": '<path d="M24 14 L57 40 L43 54 L27 22 Z" fill="S" stroke="none"/>'
                 '<path d="M9 12 L22 7 L27 20 L14 25 Z" fill="A"/><path d="M14 25 L10 32 M8 32 H16"/>'
                 '<path d="M24 14 L57 40 M27 22 L43 54"/><path d="M36 56 Q48 60 60 50"/>',
    "коріння дерева": '<path d="M32 5 C22 5 18 12 20 18 C13 20 15 29 23 29 H41 C49 29 51 20 44 18 C46 12 42 5 32 5 Z" '
                      'fill="S"/><path d="M32 29 V38" stroke-width="4"/><path d="M6 38 H58"/>'
                      '<path d="M32 38 C28 46 20 49 11 56 M32 38 C30 48 30 53 27 60 M32 38 C36 48 44 50 53 56 '
                      'M32 38 C34 48 36 53 39 60 M21 49 L13 47 M43 49 L51 45 M29 52 L23 55 M35 52 L41 55" '
                      'stroke-width="3"/>',
    "сонячна система": '<circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="15"/>'
                       '<circle cx="32" cy="32" r="7" fill="A"/><circle cx="47" cy="32" r="3" fill="S"/>'
                       '<circle cx="15" cy="15" r="4" fill="S"/><circle cx="50" cy="49" r="2.5" fill="A"/>',
    "туман над морем": '<path d="M10 14 H36 M20 22 H54 M8 30 H30 M38 30 H50" stroke-dasharray="1 6" stroke-width="3"/>'
                       '<path d="M4 44 Q12 38 20 44 T36 44 T52 44 T62 42"/><path d="M4 54 Q12 48 20 54 T36 54 T52 54 '
                       'T62 52"/>',
    "фенікс": '<path d="M32 30 C27 36 27 44 32 50 C37 44 37 36 32 30 Z" fill="S"/><circle cx="32" cy="24" r="4" fill="A"/>'
              '<path d="M30 34 C22 30 13 21 7 9 C17 13 24 19 30 28 M34 34 C42 30 51 21 57 9 C47 13 40 19 34 28"/>'
              '<path d="M12 18 L18 20 M52 18 L46 20"/>'
              '<path d="M32 50 C27 54 25 58 27 62 M32 50 V61 M32 50 C37 54 39 58 37 62"/>',
    "якір": '<circle cx="32" cy="11" r="5"/><path d="M32 16 V56 M21 24 H43"/>'
            '<path d="M12 40 C13 50 23 56 32 56 C41 56 51 50 52 40"/><path d="M8 45 L12 38 L17 44 M47 44 L52 38 L56 45"/>',
    "відчинене вікно": '<rect x="16" y="10" width="32" height="44" fill="S"/><path d="M16 10 L6 14 V50 L16 54 Z" '
                       'fill="S"/><path d="M48 10 L58 14 V50 L48 54 Z" fill="S"/>'
                       '<path d="M22 26 C28 22 34 30 42 26 M22 36 C28 32 34 40 42 36"/><path d="M10 57 H54"/>',
    "двигун": '<g stroke-width="7" stroke-linecap="butt"><path d="M48 32 H55 M43.3 43.3 L48.3 48.3 M32 48 V55 '
              'M20.7 43.3 L15.7 48.3 M16 32 H9 M20.7 20.7 L15.7 15.7 M32 16 V9 M43.3 20.7 L48.3 15.7"/></g>'
              '<circle cx="32" cy="32" r="16" fill="S"/><circle cx="32" cy="32" r="6"/>',
    "струмок": '<path d="M13 2 C13 17 37 15 37 30 C37 45 13 43 13 62 H27 C27 47 51 47 51 30 C51 13 27 15 27 2 Z" '
               'fill="S" stroke="none"/>'
               '<path d="M13 2 C13 17 37 15 37 30 C37 45 13 43 13 62"/><path d="M27 2 C27 17 51 15 51 30 C51 45 27 47 27 62"/>'
               '<ellipse cx="11" cy="30" rx="7" ry="5" fill="A"/><ellipse cx="55" cy="10" rx="5.5" ry="4" fill="A"/>'
               '<ellipse cx="55" cy="52" rx="5.5" ry="4" fill="A"/>'
               '<path d="M18 9 Q21 7 24 9 M40 27 Q43 25 46 27 M19 52 Q22 50 25 52"/>',
    "насіння": '<path d="M5 30 H59"/><path d="M12 38 H16 M44 40 H50 M18 56 H22 M46 54 H52"/>'
               '<ellipse cx="32" cy="45" rx="7" ry="5" fill="S" transform="rotate(-20 32 45)"/>'
               '<path d="M29 49 C27 54 29 58 25 62 M33 50 C35 54 37 57 39 60"/>'
               '<path d="M34 40 C34 35 32 31 32 21"/>'
               '<path d="M32 24 C26 24 23 20 23 15 C29 15 32 19 32 24 Z" fill="S"/>'
               '<path d="M32 21 C32 16 36 13 41 13 C41 18 37 21 32 21 Z" fill="S"/>',
    "будівничий": '<rect x="8" y="30" width="48" height="26" fill="S"/><path d="M8 38.7 H56 M8 47.3 H56 '
                  'M20 30 V38.7 M36 30 V38.7 M14 38.7 V47.3 M30 38.7 V47.3 M46 38.7 V47.3 M22 47.3 V56 M38 47.3 V56"/>'
                  '<path d="M34 23 L44 11 L55 17 L45 28 Z" fill="S"/><path d="M34 23 L25 27"/>',
    "скульптор": '<path d="M22 10 H38 M24 10 C24 17 14 22 14 33 C14 43 21 47 23 50 H37 C39 47 46 43 46 33 '
                 'C46 22 36 17 36 10" fill="S"/><path d="M20 33 C26 30 34 36 40 33"/>'
                 '<path d="M17 50 H43 V57 H17 Z"/>'
                 '<path d="M47 27 L56 18" stroke-width="3"/><path d="M54 20 L60 14" stroke-width="5"/>'
                 '<path d="M48 12 L50 15 M54 8 V12 M44 20 L47 21"/>',
    "повний місяць": '<circle cx="32" cy="21" r="12" fill="S"/><path d="M4 39 Q12 35 20 39 T36 39 T52 39 T62 37"/>'
                     '<path d="M23 46 H41 M26 51 H38 M29 56 H35"/><circle cx="10" cy="12" r="1.6" fill="A"/>'
                     '<circle cx="54" cy="16" r="1.6" fill="A"/>',
    "урожай": '<path d="M32 58 V24 M32 58 C30 46 26 36 20 26 M32 58 C34 46 38 36 44 26 M25 46 H39" stroke-width="2.6"/>'
              '<ellipse cx="32" cy="16" rx="4" ry="8" fill="S"/>'
              '<ellipse cx="18" cy="19" rx="4" ry="8" fill="S" transform="rotate(-25 18 19)"/>'
              '<ellipse cx="46" cy="19" rx="4" ry="8" fill="S" transform="rotate(25 46 19)"/>',
    "осінній сад": '<path d="M18 29 C13 19 21 8 32 8 C43 8 51 19 46 29 Z" fill="S"/>'
                   '<path d="M32 58 V29 M32 40 L23 31 M32 36 L41 28 M8 58 H56"/>'
                   '<path d="M11 42 C13 38 18 38 18 42 C16 45 13 45 11 42 Z" fill="A"/>'
                   '<path d="M47 48 C49 44 54 44 54 48 C52 51 49 51 47 48 Z" fill="A"/>'
                   '<path d="M40 40 C42 37 46 37 46 40 C44 43 42 43 40 40 Z" fill="A"/>',
    "тиша перед світанком": '<path d="M20 44 A12 12 0 0 1 44 44" fill="S"/><path d="M4 44 H60 M14 52 H50 M22 58 H42"/>'
                            '<path d="M14 9 L15.5 13.5 L20 15 L15.5 16.5 L14 21 L12.5 16.5 L8 15 L12.5 13.5 Z" '
                            'fill="A"/><path d="M47 7 L48.2 10.8 L52 12 L48.2 13.2 L47 17 L45.8 13.2 L42 12 '
                            'L45.8 10.8 Z" fill="A"/><circle cx="31" cy="20" r="1.6" fill="A"/>'
                            '<circle cx="56" cy="27" r="1.4" fill="A"/><circle cx="6" cy="30" r="1.4" fill="A"/>',
})

import emblems_big3 as _big3          # образи «Головного» — свої малюнки (28.11.2026)
DRAW.update(_big3.DRAW)
BIG3_PICTURE = _big3.BIG3_PICTURE

ALIASES = {}

# Які малюнки йдуть до образів (рядок «Образ: …»). Ключі — ті самі, що в довідниках текстів, тож
# заміна тексту образу не губить малюнка. Перевіряє тест: кожен можливий образ має малюнок.
SIGN_PICTURE_OVERRIDE = {"Ari": "сірник"}          # «Сірник, що спалахує…» — точніше за загальну «іскру»
ANGLE_PICTURE = {"Ascendant": "вітрина", "Descendant": "дзеркало", "Medium_Coeli": "прожектор",
                 "Imum_Coeli": "коріння дерева"}
DOMINANT_PICTURE = {"sun": "сонячна система", "moon": "берегиня", "mercury": "вісник", "venus": "митець",
                    "mars": "воїн", "jupiter": "мудрець", "saturn": "архітектор", "uranus": "винахідник",
                    "neptune": "туман над морем", "pluto": "фенікс"}
PATTERN_PICTURE = {"tsquare": "натягнутий лук", "gtrine": "замкнене коло", "cross": "чотири вітри",
                   "tight": "камертон", "kite": "повітряний змій", "yod": "стрілка компаса",
                   "reception": "двоє господарів", "singleton": "єдиний голос"}
ELEMENT_MISSING_PICTURE = {"вогонь": "вогнище", "земля": "якір", "повітря": "відчинене вікно",
                           "вода": "глибокий колодязь"}
MODALITY_PICTURE = {"кардинальний": "двигун", "фіксований": "якір", "мутабельний": "струмок"}
LUNAR_PICTURE = ["насіння", "родючий ґрунт", "будівничий", "скульптор", "повний місяць", "урожай", "осінній сад",
                 "тиша перед світанком"]
STELLIUM_HOUSE_IMAGE = "Осередок, де збирається найбільше сил."

_pictures = None


def image_pictures():
    """Текст образу → ключ малюнка, для всіх образів, які може дати «Основа карти»."""
    global _pictures
    if _pictures is None:
        import chart_base as cb
        import interpret_texts as t
        out = {}
        for sign, (_, image) in t.STELLIUM_SIGN.items():
            out[image] = SIGN_PICTURE_OVERRIDE.get(sign, key_of(t.SIGN_SYMBOL[sign]))
        out.update({t.ANGLE_IMAGE[k]: v for k, v in ANGLE_PICTURE.items()})
        out.update({t.DOMINANT_TEXT[k][1]: v for k, v in DOMINANT_PICTURE.items()})
        out.update({image: key_of(cb.SHAPE_SYMBOL[k]) for k, (_, _, image) in t.CHART_SHAPES.items()})
        out.update({t.PATTERN_IMAGE[k]: v for k, v in PATTERN_PICTURE.items()})
        out.update({image: key_of(cb.ELEMENT_SYMBOL[e]) for e, (_, image) in t.ELEMENT_DOMINANT.items()})
        out.update({t.ELEMENT_MISSING_IMAGE[e]: v for e, v in ELEMENT_MISSING_PICTURE.items()})
        out.update({t.MODALITY_DEEP[m][1]: v for m, v in MODALITY_PICTURE.items()})
        out.update({t.HEMISPHERE_IMAGE[k]: key_of(v) for k, v in cb.HEMISPHERE_SYMBOL.items()})
        out.update(dict(zip(t.LUNAR_IMAGES, LUNAR_PICTURE)))
        out[t.UNASPECTED_IMAGE] = "острів"
        out[t.RETRO_IMAGE] = "глибока річка"
        out[STELLIUM_HOUSE_IMAGE] = "осередок сил"
        import texts_big3 as b3                    # «Головне»: кожен образ Сонця / Місяця / асцендента — свій малюнок
        for point, table in (("sun", b3.SUN_ART), ("moon", b3.MOON_ART), ("ascendant", b3.ASC_ART)):
            for sign, (_, image) in table.items():
                out[image] = BIG3_PICTURE[point][sign]
        _pictures = out
    return _pictures


def picture_for(image):
    """Ключ малюнка до тексту образу (управитель карти — «Кермо вашого корабля…» — має змінну частину)."""
    if not image:
        return None
    if image.startswith("Кермо вашого корабля"):
        return "кермо"
    return image_pictures().get(image)


def key_of(name):
    """Назва образу → ключ малюнка (без лапок, з малої літери) або None, якщо малюнка немає."""
    if not name:
        return None
    key = name.strip("«» ").lower()
    key = ALIASES.get(key, key)
    return key if key in DRAW else None


def svg(name, size=64, color=ACCENT, soft=SOFT):
    key = key_of(name)
    if key is None:
        return ""
    body = DRAW[key].replace('fill="A"', f'fill="{color}"').replace('fill="S"', f'fill="{soft}"')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}" '
            f'fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
            f'{body}</svg>')


def img(name, size=64, css_class="nc-emblem", alt=None):
    """Малюнок як <img> з data-URI: так його не вирізає st.html, і він працює в PDF."""
    drawing = svg(name, size)
    if not drawing:
        return ""
    data = base64.b64encode(drawing.encode("utf-8")).decode("ascii")
    return (f'<img class="{css_class}" src="data:image/svg+xml;base64,{data}" width="{size}" height="{size}" '
            f'alt="{html.escape(name if alt is None else alt)}">')
