"""Textos en español de «Compatibilidad» (sinastría y carta compuesta), 28.12.2026. Lógica — es_synastry.py.

Las mismas claves y variantes que texts_synastry.py y texts_synastry_en.py (SYN_PAIRS[(punto, punto)]["conj" |
"soft" | "hard"], OUTER_TEXT, OVERLAY_*[casa], COMP_*[signo | casa]). El tono es el de todo el proyecto: apoyo y una
invitación suave a observar, sin veredictos; un aspecto tenso no es «mala compatibilidad», sino el lugar donde la
relación aprende y crece.

Cómo se nombra a las personas (neutro en cuanto al género):
- a quien lee — «tú»; a la pareja de cartas — «ustedes» (verbos en tercera del plural), sin «juntos», «ambos»,
  «el uno al otro» ni adjetivos que concuerden con las personas: «se apoyan», «entre ustedes», «cada quien»;
- a la otra persona — por el nombre de la carta ({other}: «Emma») o «esta persona»; {de_other} — «de Emma» /
  «de esta persona»; nunca «él» ni «ella»: «a su lado», «le», «la carta de {other}»;
- cuando no importa quién es quién — «una de las personas … la otra».
Las tablas COUPLE_SCENE, COUPLE_STYLE y GIFT son propias de este paso: las de texts_base_es hablan de «tu» casa y
de «ser plenamente tú», y aquí se trata de la pareja o de la otra persona.
"""

SYNASTRY_TITLE = "Compatibilidad"
SYNASTRY_SUMMARY = ("La sinastría compara dos cartas natales: cómo resuenan los planetas de una persona con los de la "
                    "otra y en qué áreas de la vida de cada quien entran. No es un pronóstico ni un veredicto sobre la "
                    "relación: la carta muestra qué fluye con facilidad entre ustedes y qué pide atención y acuerdos. "
                    "Sirve para cualquier vínculo: pareja, amistad, familia, colegas.")

# --- Panorama general ----------------------------------------------------------------------------------------
OVERVIEW_TITLE = "Panorama general"
OVERVIEW_INTRO = "En breve: el puntaje según el método de Ciro Discepolo y cómo se complementan sus elementos."
SCORE_TITLE = "Puntaje de compatibilidad: {score}"
SCORE_TEXT = ("El astrólogo italiano Ciro Discepolo propuso contar algunos vínculos clásicos entre dos cartas: el Sol "
              "y la Luna, el Sol y el Ascendente, Venus y Marte, y signos solares de la misma modalidad. Cuantos más "
              "vínculos de este tipo hay, más alto es el puntaje y con más fuerza resuenan las dos cartas. En esta "
              "escala, entre sus cartas hay {level}. Los nombres que el propio Discepolo dio a los niveles son "
              "«mínimo», «medio», «importante», «muy importante» y «excepcional»: describen la fuerza del vínculo "
              "astrológico, no si la relación será feliz. El puntaje cuenta solo unos pocos vínculos, por eso el resto "
              "lo completan los pasos siguientes: «Vínculos entre sus planetas» y las casas de cada quien.")
SCORE_LEVEL = {"Minimal": "un vínculo débil", "Medium": "un vínculo moderado", "Important": "un vínculo notable",
               "Very Important": "un vínculo fuerte", "Exceptional": "un vínculo muy fuerte",
               "Rare Exceptional": "un vínculo excepcionalmente fuerte"}
SCORE_RULE = {
    "destiny_sign": "Los dos signos solares son de la misma modalidad: actúan en la vida de un modo parecido "
                    "(+{points})",
    "sun_sun_major": "El Sol y el Sol en aspecto: sus metas de vida resuenan con claridad (+{points})",
    "sun_sun_minor": "El Sol y el Sol en un aspecto más suave (+{points})",
    "sun_moon_conjunction": "El Sol de una persona se une a la Luna de la otra: un signo clásico de cercanía "
                            "(+{points})",
    "sun_moon_other": "El Sol de una persona forma aspecto con la Luna de la otra (+{points})",
    "sun_ascendant": "El Sol de una persona forma aspecto con el Ascendente de la otra (+{points})",
    "moon_ascendant": "La Luna de una persona forma aspecto con el Ascendente de la otra (+{points})",
    "venus_mars": "Venus y Marte en aspecto: atracción mutua (+{points})",
}
SCORE_NONE = "Entre sus cartas no se formó ninguno de los vínculos clásicos de este método (0 puntos)."
SCORE_RANGE = ("Sin hora de nacimiento, el puntaje depende de la hora: según la hora va de {low} a {high}; aquí se da "
               "para la mitad del intervalo posible.")

ELEMENTS_TITLE = "Elementos: cómo se complementan"
ELEMENTS_LINE = "Tú: {a}. {Other}: {b}."
ELEMENT_WORD = {"вогонь": "fuego", "земля": "tierra", "повітря": "aire", "вода": "agua"}
ELEMENT_SHARE = {
    "вогонь": "Las dos cartas tienen mucho fuego: entre ustedes es fácil entusiasmarse con una idea y pasar a la "
              "acción, y ayuda acordar pausas para no apurarse mutuamente.",
    "земля": "Las dos cartas tienen mucha tierra: les resulta fácil construir una vida cotidiana y planes en común, "
             "y ayuda darle a la relación un poco de espontaneidad.",
    "повітря": "Las dos cartas tienen mucho aire: pueden conversar durante horas, y conviene no olvidar también los "
               "sentimientos y el contacto físico.",
    "вода": "Las dos cartas tienen mucha agua: se sienten con profundidad, y ayuda poner los sentimientos en "
            "palabras para que los estados de ánimo no se acumulen en silencio.",
}
ELEMENT_GIVE = {
    "вогонь": "{More} más fuego que {less}. Quien tiene más fuego aporta a la relación pasión y valentía; quien tiene "
              "menos enseña a hacer una pausa y a actuar con cautela.",
    "земля": "{More} más tierra que {less}. Quien tiene más tierra da a la relación base y sentido práctico; quien tiene "
             "menos aporta ligereza e ideas nuevas.",
    "повітря": "{More} más aire que {less}. Quien tiene más aire ayuda a conversar las cosas y a mirar una situación desde "
               "afuera; quien tiene menos devuelve la conversación a los sentimientos y a las tareas.",
    "вода": "{More} más agua que {less}. Quien tiene más agua aporta sensibilidad y calidez; quien tiene menos aporta "
            "calma y claridad cuando las emociones suben.",
}
ELEMENTS_EVEN = ("Sus elementos están repartidos de forma parecida, sin contrastes marcados: entienden el ritmo de "
                 "cada quien de manera natural. Sus diferencias se ven con más claridad en los pasos siguientes, en "
                 "los vínculos entre sus planetas y en las casas de cada quien.")
YOU_HAVE, OTHER_HAS = "Tienes", "{Other} tiene"           # «Tienes más fuego que Emma»
YOU_LESS, OTHER_LESS = "tú", "{other}"

# --- Aspectos entre las cartas -------------------------------------------------------------------------------
ASPECTS_TITLE = "Vínculos entre sus planetas"
ASPECTS_INTRO = ("Los aspectos entre los planetas de las dos cartas: primero los que más pesan en una relación "
                 "cercana (el Sol, la Luna, Venus, Marte y el Ascendente), después el resto, y en cada grupo del más "
                 "exacto al menos exacto. Los aspectos armónicos muestran lo que fluye con facilidad; los tensos, "
                 "dónde se enseñan algo mutuamente, y justo ahí es donde más crece una relación.")
ASPECTS_NONE = "No hay aspectos cercanos entre los planetas personales de sus cartas."
ASPECTS_NONE_HOUSES = ("No hay aspectos cercanos entre los planetas personales de sus cartas. La relación se describe "
                       "más bien por las casas, en los pasos «{theirs}» y «{yours}».")
ASPECT_WHO = "Tienes {a}; {other} tiene {b}."
ASPECT_TITLE = "{a} (tú) → {b} ({other}): {aspect}"
ORB = "Orbe {orb}°."
OUTER_TEXT = {
    "Uranus": {
        "conj": "El Urano de una persona se encuentra con un punto personal de la otra: en esta relación aparecen "
                "ganas de libertad, de cambios y de decisiones repentinas. Ese impulso mantiene viva la relación, y "
                "ayuda dejarse espacio mutuamente.",
        "soft": "El Urano de una persona apoya un punto personal de la otra: se renuevan mutuamente, se animan a "
                "probar cosas nuevas y no se presionan.",
        "hard": "El Urano de una persona tensa un punto personal de la otra: las cosas pueden volverse impredecibles, "
                "y la estabilidad hay que acordarla. Ayuda decir con honestidad cuánta libertad necesita cada quien.",
    },
    "Neptune": {
        "conj": "El Neptuno de una persona se encuentra con un punto personal de la otra: entre ustedes hay mucha "
                "ternura, fantasía y compasión. De vez en cuando conviene contrastar los sueños con los hechos para "
                "no idealizarse mutuamente.",
        "soft": "El Neptuno de una persona apoya un punto personal de la otra: se perciben con finura, y en pareja "
                "les resulta más fácil crear y soñar.",
        "hard": "El Neptuno de una persona tensa un punto personal de la otra: es fácil malinterpretarse o dejar algo "
                "sin decir. Ayudan las preguntas directas y los acuerdos claros.",
    },
    "Pluto": {
        "conj": "El Plutón de una persona se encuentra con un punto personal de la otra: la relación es profunda e "
                "intensa, y transforma notablemente a las dos personas. Importa que esa fuerza no se convierta en "
                "control.",
        "soft": "El Plutón de una persona apoya un punto personal de la otra: en pareja les resulta más fácil "
                "atravesar crisis y cambiar para bien.",
        "hard": "El Plutón de una persona tensa un punto personal de la otra: la relación puede traer luchas de poder "
                "y emociones fuertes. Ayudan la igualdad en las decisiones y el respeto por los límites de cada "
                "quien.",
    },
}

# Puntos personales entre sí: SYN_PAIRS[(punto, punto)][naturaleza]; la clave es el par en el orden de SYN_POINTS
SYN_POINTS = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Ascendant"]
SYN_PAIRS = {
    ("Sun", "Sun"): {
        "conj": "Sus Soles están en conjunción: tienen metas parecidas y una manera parecida de brillar, y se "
                "reconocen con facilidad en la otra persona. Ayuda dejarle a cada quien espacio para sus propios "
                "logros.",
        "soft": "Sus Soles están en armonía: sus metas de vida se apoyan, y en esta relación cada quien puede ser "
                "quien es.",
        "hard": "Sus Soles están en tensión: cada quien tiene su propio rumbo, y a veces dan ganas de tirar hacia "
                "lados distintos. La relación crece cuando respetan el camino de cada quien en lugar de intentar "
                "convencerse.",
    },
    ("Sun", "Moon"): {
        "conj": "El Sol de una persona se une a la Luna de la otra, uno de los vínculos más cálidos que existen: una "
                "persona inspira y la otra da la sensación de hogar. Se complementan de forma natural.",
        "soft": "El Sol y la Luna de sus cartas están en armonía: la voluntad de una persona y los sentimientos de la "
                "otra se entienden con facilidad, así que en la vida en común hay mucho acuerdo natural.",
        "hard": "El Sol y la Luna de sus cartas están en tensión: lo que una persona quiere y lo que la otra necesita "
                "en lo emocional no siempre coincide. Ayuda preguntar qué necesita cada quien en este momento, en "
                "lugar de adivinarlo.",
    },
    ("Sun", "Mercury"): {
        "conj": "El Sol de una persona se une al Mercurio de la otra: una de las personas entiende con facilidad lo "
                "que le importa a la otra y sabe ponerlo en palabras. Les resulta fácil planear y conversar las "
                "cosas.",
        "soft": "El Sol y Mercurio de sus cartas están en armonía: las conversaciones les inspiran, y escuchan bien "
                "las ideas de cada quien.",
        "hard": "El Sol y Mercurio de sus cartas están en tensión: de vez en cuando las palabras de una persona "
                "hieren el orgullo de la otra. Ayuda hablar del asunto concreto y no de la persona.",
    },
    ("Sun", "Venus"): {
        "conj": "El Sol de una persona se une a la Venus de la otra: entre ustedes hay mucha simpatía, calidez y "
                "admiración. En esta relación dan ganas de ser mejores personas y de cuidar la belleza.",
        "soft": "El Sol y Venus de sus cartas están en armonía: disfrutan del tiempo que pasan en compañía y se dan "
                "atención con facilidad.",
        "hard": "El Sol y Venus de sus cartas están en tensión: la simpatía existe, aunque los gustos y las "
                "expectativas pueden diferir. Ayuda interesarse por lo que le da alegría a la otra persona.",
    },
    ("Sun", "Mars"): {
        "conj": "El Sol de una persona se une al Marte de la otra: mucha energía, entusiasmo y ganas de actuar en "
                "equipo. Conviene acordar quién lleva la iniciativa en qué, para no competir.",
        "soft": "El Sol y Marte de sus cartas están en armonía: se contagian determinación y sacan bien adelante las "
                "tareas en común.",
        "hard": "El Sol y Marte de sus cartas están en tensión: las discusiones sobre quién tiene razón y quién manda "
                "se encienden con facilidad. Ayuda canalizar la energía hacia una meta común, un deporte o un "
                "proyecto.",
    },
    ("Sun", "Jupiter"): {
        "conj": "El Sol de una persona se une al Júpiter de la otra: una de las personas cree en la otra y le ayuda a "
                "crecer. En esta relación hay más optimismo.",
        "soft": "El Sol y Júpiter de sus cartas están en armonía: se tratan con generosidad y, en pareja, "
                "ven más posibilidades.",
        "hard": "El Sol y Júpiter de sus cartas están en tensión: en pareja es fácil exagerar con las promesas, los "
                "gastos o los planes. Ayuda comprobar qué es realista.",
    },
    ("Sun", "Saturn"): {
        "conj": "El Sol de una persona se une al Saturno de la otra: la relación es seria y confiable, y una de las "
                "personas le da estructura a la otra. Importa que el apoyo no se convierta en control.",
        "soft": "El Sol y Saturno de sus cartas están en armonía: en esta relación es más fácil asumir "
                "responsabilidades y construir a largo plazo.",
        "hard": "El Sol y Saturno de sus cartas están en tensión: una de las personas puede sentir que la frenan o "
                "la critican. Ayudan las conversaciones francas sobre las expectativas y el reconocimiento de lo "
                "logrado.",
    },
    ("Sun", "Ascendant"): {
        "conj": "El Sol de una persona está sobre el Ascendente de la otra: se notan al instante, y la conexión se "
                "siente desde el primer encuentro.",
        "soft": "El Sol y el Ascendente de sus cartas están en armonía: aceptan con facilidad el estilo de cada quien "
                "y se ven bien en pareja.",
        "hard": "El Sol y el Ascendente de sus cartas están en tensión: la manera de ser de una persona puede "
                "parecerle a la otra demasiado brusca o ajena. El tiempo y las experiencias compartidas suavizan la "
                "primera impresión.",
    },
    ("Moon", "Moon"): {
        "conj": "Sus Lunas están en conjunción: tienen necesidades emocionales parecidas y una idea parecida de la "
                "comodidad. En esta relación se sienten a gusto, como en casa.",
        "soft": "Sus Lunas están en armonía: perciben por intuición el estado de ánimo de la otra persona y saben "
                "darse consuelo.",
        "hard": "Sus Lunas están en tensión: cada quien necesita algo distinto para sentir seguridad. Ayuda decir "
                "con claridad qué es lo que te calma a ti en particular.",
    },
    ("Moon", "Mercury"): {
        "conj": "La Luna de una persona se une al Mercurio de la otra: es fácil hablar de sentimientos, y una de las "
                "personas ayuda a la otra a nombrar lo que siente.",
        "soft": "La Luna y Mercurio de sus cartas están en armonía: conversar les calma, y se escuchan bien.",
        "hard": "La Luna y Mercurio de sus cartas están en tensión: la lógica de una persona puede herir los "
                "sentimientos de la otra. Ayuda escuchar primero y explicar después.",
    },
    ("Moon", "Venus"): {
        "conj": "La Luna de una persona se une a la Venus de la otra: mucha ternura, cuidado y calidez. Es uno de los "
                "vínculos más suaves para una relación cercana.",
        "soft": "La Luna y Venus de sus cartas están en armonía: el tiempo en compañía es acogedor, y se cuidan con "
                "facilidad.",
        "hard": "La Luna y Venus de sus cartas están en tensión: cada quien muestra el amor a su manera. Vale la pena "
                "averiguar qué significa el cuidado para la otra persona.",
    },
    ("Moon", "Mars"): {
        "conj": "La Luna de una persona se une al Marte de la otra: una atracción fuerte y muchas emociones. La "
                "pasión está al lado de la vulnerabilidad, así que ayuda tratarse con suavidad.",
        "soft": "La Luna y Marte de sus cartas están en armonía: una persona impulsa a actuar y la otra da apoyo "
                "emocional.",
        "hard": "La Luna y Marte de sus cartas están en tensión: la brusquedad de una persona puede tocar los "
                "sentimientos de la otra. En una discusión ayuda hacer una pausa antes de hablar.",
    },
    ("Moon", "Jupiter"): {
        "conj": "La Luna de una persona se une al Júpiter de la otra: en esta relación el corazón se siente más "
                "liviano, y aparecen la esperanza y la generosidad.",
        "soft": "La Luna y Júpiter de sus cartas están en armonía: se dan ánimo y sienten abundancia en compañía.",
        "hard": "La Luna y Júpiter de sus cartas están en tensión: las expectativas emocionales pueden ser demasiado "
                "altas. Ayuda acordar pasos realistas.",
    },
    ("Moon", "Saturn"): {
        "conj": "La Luna de una persona se une al Saturno de la otra: una de las personas da estabilidad a la otra, "
                "aunque puede parecer reservada con los sentimientos. Vale la pena mostrar el cariño también con "
                "palabras.",
        "soft": "La Luna y Saturno de sus cartas están en armonía: la relación es confiable, un apoyo en los "
                "momentos difíciles.",
        "hard": "La Luna y Saturno de sus cartas están en tensión: una de las personas puede sentir que no la "
                "entienden o que debe contenerse. Ayudan la paciencia, el agradecimiento y las palabras sencillas de "
                "apoyo.",
    },
    ("Moon", "Ascendant"): {
        "conj": "La Luna de una persona está sobre el Ascendente de la otra: es como si se conocieran desde hace "
                "mucho, y les resulta fácil ser como son, sin máscaras.",
        "soft": "La Luna y el Ascendente de sus cartas están en armonía: captan el estado de ánimo de la otra "
                "persona con facilidad, sin palabras.",
        "hard": "La Luna y el Ascendente de sus cartas están en tensión: la conducta de una persona puede no "
                "coincidir con lo que la otra espera. Ayuda preguntar en lugar de sacar conclusiones por la primera "
                "impresión.",
    },
    ("Mercury", "Mercury"): {
        "conj": "Sus Mercurios están en conjunción: piensan de forma parecida y se entienden con medio gesto.",
        "soft": "Sus Mercurios están en armonía: las conversaciones son fáciles e interesantes, y en pareja aprenden "
                "y planean bien.",
        "hard": "Sus Mercurios están en tensión: piensan y hablan de manera distinta, así que las discusiones "
                "empiezan por las palabras. Ayuda preguntar qué quiso decir exactamente la otra persona.",
    },
    ("Mercury", "Venus"): {
        "conj": "El Mercurio de una persona se une a la Venus de la otra: disfrutan conversar, y los cumplidos y las "
                "palabras tiernas salen con naturalidad.",
        "soft": "Mercurio y Venus de sus cartas están en armonía: saben llegar a acuerdos con suavidad y respeto.",
        "hard": "Mercurio y Venus de sus cartas están en tensión: las palabras de una persona pueden sonarle frías a "
                "la otra. Ayuda poner calidez en el tono y no solo en el contenido.",
    },
    ("Mercury", "Mars"): {
        "conj": "El Mercurio de una persona se une al Marte de la otra: las conversaciones son vivas y toman "
                "decisiones rápido, aunque las discusiones pueden volverse filosas.",
        "soft": "Mercurio y Marte de sus cartas están en armonía: saben convertir las ideas de cada quien en "
                "acción.",
        "hard": "Mercurio y Marte de sus cartas están en tensión: las palabras se convierten fácilmente en "
                "discusión. Ayuda acordar reglas: no interrumpir y no levantar la voz.",
    },
    ("Mercury", "Jupiter"): {
        "conj": "El Mercurio de una persona se une al Júpiter de la otra: sus conversaciones amplían la mirada, y "
                "aprenden mucho de la otra persona.",
        "soft": "Mercurio y Júpiter de sus cartas están en armonía: disfrutan soñar y planear viajes y estudios en "
                "pareja.",
        "hard": "Mercurio y Júpiter de sus cartas están en tensión: una persona ve los detalles y la otra, el "
                "panorama completo. Ayuda combinar las dos miradas en lugar de discutir cuál es la correcta.",
    },
    ("Mercury", "Saturn"): {
        "conj": "El Mercurio de una persona se une al Saturno de la otra: las conversaciones son serias y meditadas, "
                "y una de las personas ayuda a la otra a pensar con más claridad.",
        "soft": "Mercurio y Saturno de sus cartas están en armonía: se ponen de acuerdo bien en lo práctico y "
                "cumplen su palabra.",
        "hard": "Mercurio y Saturno de sus cartas están en tensión: una de las personas puede sentir que critican "
                "sus ideas. Ayuda reconocer primero lo valioso y solo después hablar de los puntos débiles de un "
                "plan.",
    },
    ("Mercury", "Ascendant"): {
        "conj": "El Mercurio de una persona está sobre el Ascendente de la otra: se resultan interesantes desde la "
                "primera conversación.",
        "soft": "Mercurio y el Ascendente de sus cartas están en armonía: conversar es fácil, y encuentran puntos en "
                "común rápidamente.",
        "hard": "Mercurio y el Ascendente de sus cartas están en tensión: una manera de hablar puede molestar. "
                "Ayudan la paciencia y el humor.",
    },
    ("Venus", "Venus"): {
        "conj": "Las Venus de sus cartas están en conjunción: tienen gustos y valores parecidos, y una idea parecida "
                "de la belleza y del amor.",
        "soft": "Las Venus de sus cartas están en armonía: les gustan cosas parecidas, y es fácil descansar en "
                "compañía.",
        "hard": "Las Venus de sus cartas están en tensión: sus gustos y sus maneras de mostrar el amor difieren. Eso "
                "puede enriquecerles si miran la diferencia con curiosidad.",
    },
    ("Venus", "Mars"): {
        "conj": "La Venus de una persona se une al Marte de la otra, un signo clásico de atracción: entre ustedes hay "
                "mucho romance y pasión.",
        "soft": "Venus y Marte de sus cartas están en armonía: la ternura y la pasión se combinan con facilidad, y "
                "la relación les hace bien.",
        "hard": "Venus y Marte de sus cartas están en tensión: la atracción es fuerte, aunque los deseos y el ritmo "
                "pueden no coincidir. Ayuda hablar de eso de forma directa y sin ofenderse.",
    },
    ("Venus", "Jupiter"): {
        "conj": "La Venus de una persona se une al Júpiter de la otra: la relación es generosa y alegre, y en "
                "compañía dan ganas de celebrar.",
        "soft": "Venus y Júpiter de sus cartas están en armonía: se dan calidez, apoyo y buen humor.",
        "hard": "Venus y Júpiter de sus cartas están en tensión: en pareja es fácil exagerar con los gastos o las "
                "promesas. Ayuda acordar qué es suficiente.",
    },
    ("Venus", "Saturn"): {
        "conj": "La Venus de una persona se une al Saturno de la otra: los sentimientos son serios y leales, y los "
                "vínculos así suelen durar. No olviden la ligereza ni los regalos sin motivo.",
        "soft": "Venus y Saturno de sus cartas están en armonía: la relación es estable, y la lealtad y la "
                "responsabilidad surgen de forma natural.",
        "hard": "Venus y Saturno de sus cartas están en tensión: una de las personas puede sentir que le falta "
                "calidez o aprobación. Ayuda decir en voz alta qué valoran de la otra persona.",
    },
    ("Venus", "Ascendant"): {
        "conj": "La Venus de una persona está sobre el Ascendente de la otra: se atraen y se agradan "
                "desde el primer encuentro.",
        "soft": "Venus y el Ascendente de sus cartas están en armonía: estar en compañía resulta fácil y agradable, "
                "también entre otras personas.",
        "hard": "Venus y el Ascendente de sus cartas están en tensión: sus ideas sobre el estilo y los modales "
                "difieren. Ayuda aceptar la diferencia sin intentar cambiar a la otra persona.",
    },
    ("Mars", "Mars"): {
        "conj": "Los Marte de sus cartas están en conjunción: tienen un temperamento y un ritmo parecidos. En esta "
                "relación hay mucha energía, y las discusiones pueden subir de tono.",
        "soft": "Los Marte de sus cartas están en armonía: trabajan bien en equipo y apoyan la determinación de cada "
                "quien.",
        "hard": "Los Marte de sus cartas están en tensión: cada quien suele hacer las cosas a su "
                "manera, y la competencia aparece con facilidad. Ayuda repartir las áreas de responsabilidad.",
    },
    ("Mars", "Jupiter"): {
        "conj": "El Marte de una persona se une al Júpiter de la otra: en pareja dan ganas de emprender cosas "
                "grandes, de viajar y de arriesgarse.",
        "soft": "Marte y Júpiter de sus cartas están en armonía: se inspiran para dar pasos audaces y con buen "
                "resultado.",
        "hard": "Marte y Júpiter de sus cartas están en tensión: en pareja es fácil sobrestimar las fuerzas. Ayuda "
                "tener un plan y un margen de tiempo.",
    },
    ("Mars", "Saturn"): {
        "conj": "El Marte de una persona se une al Saturno de la otra: una persona quiere actuar y la otra frena y "
                "revisa. En pareja son capaces de un trabajo largo y minucioso.",
        "soft": "Marte y Saturno de sus cartas están en armonía: la energía de una persona y la constancia de la otra "
                "se combinan bien en las tareas en común.",
        "hard": "Marte y Saturno de sus cartas están en tensión: una de las personas puede sentir que la frenan y la "
                "otra, que la presionan. Ayudan los acuerdos claros sobre el ritmo.",
    },
    ("Mars", "Ascendant"): {
        "conj": "El Marte de una persona está sobre el Ascendente de la otra: entre ustedes hay mucha energía y "
                "atracción, y en pareja dan ganas de actuar.",
        "soft": "Marte y el Ascendente de sus cartas están en armonía: se dan ánimo y valentía.",
        "hard": "Marte y el Ascendente de sus cartas están en tensión: el empuje de una persona puede irritar a la "
                "otra. Ayudan un tono más suave y una tarea en común.",
    },
    ("Jupiter", "Jupiter"): {
        "conj": "Los Júpiter de sus cartas están en conjunción: tienen una visión de la vida, una fe y una idea del "
                "crecimiento parecidas.",
        "soft": "Los Júpiter de sus cartas están en armonía: comparten valores y apoyan con facilidad el crecimiento "
                "de cada quien.",
        "hard": "Los Júpiter de sus cartas están en tensión: sus visiones del mundo difieren. Eso amplía la mirada "
                "si respetan las creencias de cada quien.",
    },
    ("Jupiter", "Saturn"): {
        "conj": "El Júpiter de una persona se une al Saturno de la otra: una persona amplía los horizontes y la otra "
                "pone orden. En pareja se les dan bien los planes a largo plazo.",
        "soft": "Júpiter y Saturno de sus cartas están en armonía: el optimismo y la sensatez se equilibran.",
        "hard": "Júpiter y Saturno de sus cartas están en tensión: una persona quiere amplitud y la otra, cautela. "
                "Ayuda buscar el punto medio en lugar de ganar.",
    },
    ("Jupiter", "Ascendant"): {
        "conj": "El Júpiter de una persona está sobre el Ascendente de la otra: en esta relación, una de las personas "
                "siente más confianza en sí y más alegría.",
        "soft": "Júpiter y el Ascendente de sus cartas están en armonía: se traen buena suerte y oportunidades "
                "nuevas.",
        "hard": "Júpiter y el Ascendente de sus cartas están en tensión: los consejos de una persona pueden sonarle a "
                "sermón a la otra. Ayuda compartir la experiencia solo cuando la piden.",
    },
    ("Saturn", "Saturn"): {
        "conj": "Los Saturnos de sus cartas están en conjunción: tienen una actitud parecida ante el deber y "
                "lecciones de vida parecidas.",
        "soft": "Los Saturnos de sus cartas están en armonía: entienden de la misma manera la responsabilidad y la "
                "confiabilidad.",
        "hard": "Los Saturnos de sus cartas están en tensión: sus ideas sobre las reglas y las obligaciones "
                "difieren. Ayuda acordarlas de antemano.",
    },
    ("Saturn", "Ascendant"): {
        "conj": "El Saturno de una persona está sobre el Ascendente de la otra: la relación es seria desde el "
                "principio, y una de las personas siente a la otra como un apoyo, y a veces como una exigencia.",
        "soft": "Saturno y el Ascendente de sus cartas están en armonía: en esta relación sienten calma y seguridad.",
        "hard": "Saturno y el Ascendente de sus cartas están en tensión: una de las personas puede sentir que la "
                "otra le pone límites. Ayudan la calidez, el humor y menos juicios.",
    },
    ("Ascendant", "Ascendant"): {
        "conj": "Sus Ascendentes están en conjunción: los demás les perciben de forma parecida, y empiezan las cosas "
                "nuevas de manera parecida.",
        "soft": "Sus Ascendentes están en armonía: sus modales y sus estilos combinan bien.",
        "hard": "Sus Ascendentes están en tensión: se acercan a la gente y a las situaciones nuevas de forma "
                "distinta. Ayuda verlo como algo que les complementa.",
    },
}

# --- Las casas de cada quien ---------------------------------------------------------------------------------
HOUSES_THEIRS_TITLE = "{Other} en tus casas"
HOUSES_THEIRS_INTRO = ("Los planetas de la otra persona caen en las casas de tu carta: así se ve qué áreas de tu vida "
                       "despierta. Las casas dependen de la hora exacta de nacimiento, así que aquí importa que la "
                       "hora sea exacta.")
HOUSES_YOURS_TITLE = "Tú en las casas {de_other}"
HOUSES_YOURS_INTRO = ("Y aquí es al revés: tus planetas en las casas de la carta de la otra persona, es decir, qué "
                      "áreas de su vida despiertas tú.")
OVERLAY_LINE = "{Planets} {de_other} {verb} en tu casa {nth}."
OVERLAY_LINE_YOURS = "{Planets} de tu carta {verb} en la casa {nth} {de_other}."
OVERLAY_ADDS_FIRST = "{Planet} trae aquí {gift}."
OVERLAY_ADDS_NEXT = ("{Planet} aporta {gift}.", "{Planet} suma {gift}.", "{Planet} añade {gift}.")
VERB = ("cae", "caen")
# Lo que trae aquí cada planeta: neutro, sirve tanto para tus planetas como para los de la otra persona
GIFT = {
    "sun": "voluntad y ganas de mostrarse", "moon": "sentimientos y necesidad de comodidad",
    "mercury": "pensamientos y palabras", "venus": "gusto y cariño", "mars": "energía e impulso",
    "jupiter": "fe y amplitud de miras", "saturn": "aguante y seriedad",
    "uranus": "ideas frescas y espíritu de libertad", "neptune": "imaginación y sensibilidad",
    "pluto": "profundidad y fuerza para cambiar",
}
# Cómo toca la otra persona tu casa N
OVERLAY_THEIRS = {
    1: "Al lado {de_other} te muestras de forma más visible: influye en tu imagen, en cómo te sientes y en lo que "
       "empiezas.",
    2: "{Other} toca tu área del dinero y de los valores: a su lado miras de otra manera lo que valoras, y quizá "
       "ganen o gasten en común.",
    3: "{Other} anima tus conversaciones, tus estudios y tus gestiones de cada día: a su lado hay mucha charla, "
       "salidas e ideas nuevas.",
    4: "{Other} toca tu sentido del hogar y de la familia: a su lado buscas comodidad, y la relación puede volverse "
       "casi familiar.",
    5: "{Other} despierta tu alegría, tu creatividad y tu lado romántico: a su lado dan ganas de jugar, de "
       "enamorarse y de crear.",
    6: "{Other} influye en tu vida diaria, tu trabajo y tu salud: a su lado cambian tus hábitos, tu rutina y tus "
       "tareas de cada día.",
    7: "{Other} entra en tu área de la pareja y las asociaciones: es natural verle como pareja, como alguien con quien "
       "asociarse o como un espejo importante.",
    8: "{Other} toca lo profundo: la confianza, la intimidad y los recursos compartidos. A su lado los sentimientos "
       "son más intensos y los cambios, más hondos.",
    9: "{Other} amplía tu mirada: a su lado dan ganas de aprender, viajar y buscar sentido.",
    10: "{Other} influye en tu carrera y tu reputación: puede apoyar tus ambiciones o volverse un punto de "
        "referencia.",
    11: "{Other} pasa a formar parte de tus sueños y de tu círculo de amistades: a su lado es más fácil ver el "
        "futuro y encontrar gente afín.",
    12: "{Other} toca tu mundo interior: mucho sucede sin palabras, y el vínculo se siente sutil, a veces "
        "difícil de explicar.",
}
# Cómo tocas tú la casa N de la otra persona
OVERLAY_YOURS = {
    1: "A tu lado, {other} se muestra de forma más visible: influyes en cómo se siente y en lo que empieza.",
    2: "Tocas el área del dinero y de los valores {de_other}: a tu lado mira de otra manera lo que valora.",
    3: "Animas las conversaciones, los estudios y las gestiones de cada día {de_other}: contigo hay mucha charla e "
       "ideas nuevas.",
    4: "Tocas el sentido del hogar y de la familia {de_other}: a tu lado puede sentirse tan a gusto como en casa.",
    5: "Despiertas la alegría, la creatividad y el lado romántico {de_other}: a tu lado le dan ganas de jugar y de "
       "crear.",
    6: "Influyes en la vida diaria, el trabajo y la salud {de_other}: a tu lado cambian sus hábitos y su rutina.",
    7: "Entras en el área de la pareja y las asociaciones {de_other}: para esta persona es natural verte como "
       "pareja, como alguien con quien asociarse o como un espejo importante.",
    8: "Tocas lo profundo {de_other}: la confianza, la intimidad y los recursos compartidos. A tu lado sus "
       "sentimientos son más intensos.",
    9: "Amplías la mirada {de_other}: a tu lado le dan ganas de aprender, viajar y buscar sentido.",
    10: "Influyes en la carrera y la reputación {de_other}: puedes apoyar sus ambiciones o volverte un punto de "
        "referencia.",
    11: "Pasas a formar parte de los sueños y del círculo de amistades {de_other}: a tu lado le resulta más fácil "
        "ver el futuro.",
    12: "Tocas el mundo interior {de_other}: mucho sucede sin palabras, y el vínculo se siente sutil.",
}
HOUSES_THEIRS_GRID_TITLE = "Planetas {de_other} en tus casas"
HOUSES_YOURS_GRID_TITLE = "Tus planetas en las casas {de_other}"
HOUSES_NONE = "Ninguno de los planetas personales cae en las casas de esta carta."
HOUSES_NONE_NOTIME = {False: "Sin tu hora de nacimiento, tu carta no tiene casas, así que no se puede saber en cuáles "
                             "de tus casas caen los planetas {de_other}.",
                      True: "Sin la hora de nacimiento {de_other}, su carta no tiene casas, así que no se puede saber "
                            "en qué casas de esa carta caen tus planetas."}
NO_TIME_NOTE = ("{who}: sin hora de nacimiento no hay casas, Ascendente ni aspectos de la Luna, así que tampoco entran "
                "en la lectura de compatibilidad; solo se muestran los aspectos que se cumplen a cualquier hora de "
                "nacimiento.")
NO_TIME_WHO = {"you": "Tu carta", "both": "Tu carta y la {de_other}", "other": "La carta {de_other}"}

# --- La carta compuesta: la pareja como una carta propia -----------------------------------------------------
COMPOSITE_TITLE = "Carta compuesta: la pareja como un todo"
COMPOSITE_INTRO = ("La carta compuesta es una carta aparte de la relación misma. La biblioteca toma el punto medio "
                   "entre los mismos planetas de las dos cartas (por ejemplo, la mitad del camino entre el Sol de una "
                   "carta y el de la otra) y construye las casas del mismo modo. La sinastría muestra cómo se "
                   "influyen mutuamente; la carta compuesta muestra en qué se convierte la relación misma: su "
                   "propósito, su ánimo y su estilo.")
COMP_UNAVAILABLE = ("No se pudo construir la carta compuesta de esta pareja: una de las cartas es de un nacimiento "
                    "más allá del círculo polar, donde el sistema de casas elegido no existe, así que las casas de las "
                    "dos cartas se calcularon con sistemas distintos. Los demás pasos de la compatibilidad no dependen "
                    "de esto. Para obtener la carta compuesta, elige el sistema «Casas iguales» o «Signos enteros» "
                    "para las dos cartas.")
COMP_NOTIME = ("La carta compuesta no se puede construir si no se conoce la hora de nacimiento de alguna de las dos "
               "personas: se desconocen el Ascendente y las casas de la pareja, y el punto medio de la Luna se "
               "desplaza varios grados a lo largo del día.")
COMPOSITE_WHEEL_NOTE = "Carta compuesta: cada planeta está a mitad de camino entre el tuyo y el {de_other}."
COMP_SUN_TITLE = "El Sol de la pareja {sign_loc}, casa {nth}"
COMP_MOON_TITLE = "La Luna de la pareja {sign_loc}, casa {nth}"
COMP_ASC_TITLE = "El Ascendente de la pareja {sign_loc}"
COMP_HOUSE_LINE = "El Sol de la pareja está en la casa {nth} de la carta compuesta."
COMP_MOON_HOUSE = "Donde más cerca se sienten es {scene}."
# «Donde más cerca se sienten es {COUPLE_SCENE}», «se consultan más a menudo {COUPLE_SCENE}»
COUPLE_SCENE = {
    1: "cuando se muestran como pareja ante los demás y empiezan algo nuevo",
    2: "en lo que tiene que ver con el dinero, las cosas compartidas y lo que valoran",
    3: "en las conversaciones, los estudios y los viajes cortos",
    4: "en casa, en la vida familiar",
    5: "en el juego, el romance, la creatividad y el tiempo libre",
    6: "en las tareas de cada día y en el cuidado mutuo",
    7: "en los acuerdos y las decisiones que toman en pareja",
    8: "en la intimidad, la confianza y los recursos compartidos",
    9: "en los viajes, los estudios y la búsqueda de sentido",
    10: "en las metas compartidas y en lo que logran ante el mundo",
    11: "entre amistades, en grupo y en los planes para el futuro",
    12: "en el silencio, en lo que viven sin testigos",
}
# «Hablan y llegan a acuerdos {COUPLE_STYLE}»
COUPLE_STYLE = {
    "Ari": "con audacia y de frente", "Tau": "con calma y constancia", "Gem": "con ligereza y curiosidad",
    "Can": "con suavidad y cuidado", "Leo": "con generosidad y desde el corazón", "Vir": "con atención y esmero",
    "Lib": "con tacto y sentido de la justicia", "Sco": "con intensidad y hasta el fondo",
    "Sag": "con entusiasmo y amplitud de miras", "Cap": "con seriedad y sentido práctico",
    "Aqu": "con originalidad y libertad", "Pis": "con sensibilidad e intuición",
}
COMP_SUN = {
    "Ari": "El corazón de su relación es el movimiento y empezar cosas nuevas. En pareja dan ganas de actuar, de "
           "competir y de descubrir; la relación sigue viva mientras tiene un desafío y una meta común.",
    "Tau": "El corazón de su relación es la estabilidad y el bienestar compartido. En pareja se les da bien "
           "construir un hogar, ahorrar y disfrutar de las cosas sencillas, y el valor de la relación está en que "
           "es confiable.",
    "Gem": "El corazón de su relación es la conversación y la curiosidad. En pareja tienen mucho de qué hablar, qué "
           "aprender y qué explorar; la relación sigue viva mientras hay mucha charla e impresiones nuevas.",
    "Can": "El corazón de su relación es el cuidado y la sensación de hogar. En pareja crean un refugio donde cada "
           "quien tiene su lugar; lo que les une es la cercanía emocional.",
    "Leo": "El corazón de su relación es la alegría, la creatividad y la generosidad. En pareja dan ganas de "
           "brillar, de celebrar y de admirarse; la relación crece con el reconocimiento y la calidez.",
    "Vir": "El corazón de su relación es el trabajo compartido y el cuidado en los detalles. En pareja se les da "
           "bien organizar la vida diaria, ayudarse y mejorar lo que ya tienen.",
    "Lib": "El corazón de su relación es la asociación y el equilibrio. En pareja buscan armonía, justicia y "
           "belleza; lo que les une es la capacidad de llegar a acuerdos.",
    "Sco": "El corazón de su relación es la profundidad y la confianza. En pareja atraviesan experiencias intensas "
           "y cambios; lo que les une es la honestidad y la entrega.",
    "Sag": "El corazón de su relación es la búsqueda de sentido y la aventura. En pareja dan ganas de viajar, de "
           "aprender y de soñar; la relación crece cuando comparten un horizonte.",
    "Cap": "El corazón de su relación son las metas compartidas y la responsabilidad. En pareja construyen algo "
           "duradero; lo que les une es la confiabilidad y el respeto por el esfuerzo de cada quien.",
    "Aqu": "El corazón de su relación es la amistad y la libertad. En pareja es fácil ser como son y compartir ideas "
           "y amistades; la relación sigue viva mientras cada quien tiene su espacio.",
    "Pis": "El corazón de su relación es la compasión y un vínculo sutil. En pareja se perciben sin palabras y "
           "sueñan; lo que les une es la ternura y la aceptación.",
}
COMP_MOON = {
    "Ari": "En lo emocional, la pareja es rápida y ardiente: los sentimientos se encienden y se apagan con la misma "
           "rapidez. Ayuda no guardar rencor y reconciliarse pronto.",
    "Tau": "En lo emocional, la pareja es tranquila y estable: en compañía hay comodidad, y los rituales compartidos "
           "(la comida, los paseos, el contacto) dan sensación de seguridad.",
    "Gem": "En lo emocional, la pareja vive de la conversación: los sentimientos se alivian cuando se hablan. "
           "Importa que la charla no reemplace el sentimiento mismo.",
    "Can": "En lo emocional, la pareja tiene un apego profundo: necesitan un hogar, cuidado y la sensación de "
           "«pertenecemos». Importa tener tacto, porque las heridas se sienten con fuerza.",
    "Leo": "En lo emocional, la pareja es cálida y generosa: importan el reconocimiento y la atención. Ayudan las "
           "palabras de agradecimiento y las alegrías compartidas.",
    "Vir": "En lo emocional, la pareja muestra el amor con hechos: ayuda, cuidado, pequeñas tareas. Vale la pena "
           "que el cuidado no se convierta en crítica.",
    "Lib": "En lo emocional, la pareja busca paz y armonía: no les gustan las peleas. Aun así, importa hablar de lo "
           "incómodo, para que la paz no sea solo de superficie.",
    "Sco": "En lo emocional, la pareja es profunda y apasionada: los sentimientos son intensos, y lo más importante "
           "es la confianza. Ayuda la apertura sin control.",
    "Sag": "En lo emocional, la pareja es optimista y libre: los viajes, la risa y las impresiones nuevas levantan "
           "el ánimo. Vale la pena no evitar las conversaciones serias.",
    "Cap": "En lo emocional, la pareja es reservada y confiable: los sentimientos se muestran en la lealtad y la "
           "responsabilidad. Vale la pena decirlos en voz alta más a menudo.",
    "Aqu": "En lo emocional, la pareja es amistosa y libre: les importa el respeto por el espacio de cada quien. "
           "Vale la pena no olvidar la calidez y la cercanía.",
    "Pis": "En lo emocional, la pareja es sensible y sintonizada: perciben el ánimo de la otra persona sin palabras. "
           "Importa cuidar los límites, para no disolverse en la otra persona.",
}
COMP_ASC = {
    "Ari": "Desde afuera, su pareja se ve enérgica y audaz: en compañía se lanzan rápido a lo nuevo.",
    "Tau": "Desde afuera, su pareja se ve tranquila y confiable: la gente se siente a gusto a su alrededor.",
    "Gem": "Desde afuera, su pareja se ve sociable y animada: en compañía conocen gente y conversan con facilidad.",
    "Can": "Desde afuera, su pareja se ve cálida y hogareña: incluso para los demás parecen una familia.",
    "Leo": "Desde afuera, su pareja es luminosa y llamativa: en compañía atraen la atención y saben celebrar.",
    "Vir": "Desde afuera, su pareja se ve organizada y atenta: en compañía ayudan con gusto y "
           "cuidan los detalles.",
    "Lib": "Desde afuera, su pareja se ve armoniosa y atractiva: saben estar en pareja entre otras personas.",
    "Sco": "Desde afuera, su pareja se ve profunda y un poco misteriosa: guardan para sí mucho de lo que importa.",
    "Sag": "Desde afuera, su pareja se ve abierta y alegre: en compañía salen en busca de aventuras.",
    "Cap": "Desde afuera, su pareja se ve seria y confiable: la gente les percibe como una unión sólida.",
    "Aqu": "Desde afuera, su pareja se ve original y libre: en compañía no se parecen a nadie.",
    "Pis": "Desde afuera, su pareja se ve suave y romántica: la gente siente calma a su alrededor.",
}
COMP_HOUSE = {
    1: "El tema principal es la pareja misma: la relación les transforma de forma visible, y también cómo les ven "
       "los demás.",
    2: "La pareja vive sobre todo a través de los recursos compartidos: el dinero, las cosas, la vida diaria y los "
       "valores en común.",
    3: "La pareja vive sobre todo a través de la conversación, los estudios, los viajes y el trato de cada día.",
    4: "La pareja vive sobre todo a través del hogar y la familia: una casa en común, la comodidad y las "
       "tradiciones familiares.",
    5: "La pareja vive sobre todo a través de la alegría: la creatividad, el romance, el tiempo libre y quizá los "
       "hijos.",
    6: "La pareja vive sobre todo a través de la vida cotidiana: el trabajo compartido, la rutina, el cuidado de la "
       "salud de cada quien.",
    7: "La pareja vive sobre todo a través de la asociación misma: los acuerdos, la igualdad y las decisiones "
       "compartidas.",
    8: "La pareja vive sobre todo a través de la profundidad: la confianza, la intimidad, las finanzas compartidas "
       "y los cambios que atraviesan en compañía.",
    9: "La pareja vive sobre todo a través de una visión compartida: los viajes, los estudios y la búsqueda de "
       "sentido.",
    10: "La pareja vive sobre todo a través de metas compartidas en el mundo: la carrera, el prestigio y lo que "
        "logran en conjunto.",
    11: "La pareja vive sobre todo a través de la amistad y la comunidad: las amistades, la gente afín y los planes "
        "para el futuro.",
    12: "La pareja vive sobre todo hacia adentro, en silencio: mucho de lo importante sucede sin testigos ni "
        "palabras.",
}
COMP_FULL_TITLE = "La casa más poblada de la pareja: la casa {nth}"
COMP_FULL_LINE = "En la casa {nth} de la carta compuesta están {planets}."
COMP_PLANET_TITLE = "{planet} de la pareja {sign_loc}, casa {nth}"
COMP_PLANET_LINE = {
    "Mercury": "Hablan y llegan a acuerdos {style}; se consultan más a menudo {scene}.",
    "Venus": "La ternura y el amor de la pareja se expresan {style}; el cariño fluye con más facilidad {scene}.",
    "Mars": "La energía compartida y las discusiones de la pareja se viven {style}; la mayor energía aparece "
            "{scene}.",
    "Saturn": "Las responsabilidades y las lecciones de la pareja se muestran {style}; el mayor esfuerzo hace falta "
              "{scene}.",
}
COMP_SUN_MOON_TITLE = "El Sol y la Luna de la pareja: {aspect}"
COMP_SUN_MOON = {
    "conj": "El Sol y la Luna de la pareja están en conjunción: el propósito de la relación y sus sentimientos "
            "coinciden, así que la pareja es coherente y sabe con facilidad lo que quiere.",
    "soft": "El Sol y la Luna de la pareja están en armonía: lo que buscan en común y lo que necesitan en lo "
            "emocional se apoyan.",
    "hard": "El Sol y la Luna de la pareja están en tensión: las metas compartidas y las necesidades emocionales a "
            "veces tiran hacia lados distintos. Ayuda revisar con regularidad qué espera cada quien de la relación.",
}
COMP_CARDS = {"Sun": "El Sol de la pareja", "Moon": "La Luna de la pareja", "Ascendant": "El Ascendente de la pareja"}

# --- Mosaicos del resumen del paso ---------------------------------------------------------------------------
GLANCE = ("Puntaje de compatibilidad", "Vínculos entre planetas", "Armónicos / tensos", "Conjunciones")

# --- «¿Por qué?» ---------------------------------------------------------------------------------------------
WHY_ELEMENTS_YOU = "Tus elementos: {line}"
WHY_ELEMENTS_OTHER = "Elementos {de_other}: {line}"
WHY_RULE_ASPECT = ("aspectos entre las dos cartas con los orbes de la biblioteca; Urano, Neptuno y Plutón solo con "
                   "puntos personales y dentro de 3°")
WHY_RULE_COMP = "la carta compuesta se construye con los puntos medios de las dos cartas"
WHY_RULE_HOUSE = "un planeta está en la casa entre cuyas cúspides cae su grado"
WHY_CUSP = "Cúspide de la casa {h} ({owner}): {cusp}"
WHY_SCORE = "puntaje de compatibilidad de Ciro Discepolo (RelationshipScoreFactory de la biblioteca)"
WHY_YOU, WHY_COMPOSITE = "tú", "compuesta"
