"""Páginas «Casa en un signo» en español (seo_library; українською — texts_library_house_signs.py). 26.12.2026.

HS[casa][signo] = (esencia, [vida], [ayuda]); MYTH[(casa, signo)]; HOUSE_HISTORY[casa].
Сторінка будується лише для того, що тут написано. HOUSE_HISTORY — ті самі факти, що звірено для української й
англійської (Brennan; Валент, Павло Александрійський, Firmicus Maternus), нових не додано. HS (144) і MYTH — частина 2 етапу 2
(26.12.2026); MYTH — переклад перевірених англійських записів, нових фактів не додано.
"""

FRAGMENT_TABLES = ["HOUSE_HISTORY", "HISTORY_SOURCE"]

HS_TITLE = "Casa {nth} {loc}: significado en la carta natal"
HS_H1 = "Casa {nth} {loc}"
HS_DESC = "La casa {nth} {loc} en la carta natal: {essence_short} Cómo se manifiesta en la vida y qué ayuda."
HS_LIFE = "Cómo se manifiesta en la vida"
HS_TRADITION = "De dónde viene"
HS_HELP = "Qué ayuda"
HS_RULER = "Regente de la casa"
HS_RULER_TRAD = "tradicional:"
HS_ABOUT_HOUSE = "Sobre la casa"
HS_ABOUT_SIGN = "Sobre el signo"
HS_OTHER_SIGNS = "La casa {nth} en los demás signos"
HS_OTHER_HOUSES = "{sign} en las demás casas"
HS_MORE = "Leer más: la casa {nth} {loc}"
HS_PAGER = "La casa {nth} en los signos"
HISTORY_TITLE = "Un poco de historia"
HISTORY_NOTE = ("La astrología moderna suele equiparar cada casa con el signo del mismo número: la casa 1 con Aries, "
                "la 8 con Escorpio. Según la investigación del astrólogo Chris Brennan, no hay pruebas de que los "
                "astrólogos antiguos sacaran así el significado de las casas: es una idea posterior.")
HISTORY_SOURCE = ("Fuente: Chris Brennan, «The Planetary Joys and the Origins of the Significations of the Houses "
                  "and Triplicities».")

# Nombres antiguos de las casas y gozos de los planetas (Brennan; Valente, Pablo de Alejandría, Fírmico Materno)
HOUSE_HISTORY = {
    1: "En la astrología helenística (del siglo I a. C. al siglo VII d. C.) la casa 1 se llamaba el «Timón» (en "
       "griego oiax), como el timón de un barco. Aquí «se alegraba» Mercurio: eso se decía de un planeta que, según "
       "se creía, funcionaba mejor en esa casa.",
    2: "En la astrología helenística la casa 2 se llamaba la «Puerta del Hades» (en griego Haidou pulē). Aquí no "
       "«se alegraba» ningún planeta, así que el nombre no está ligado a ninguno.",
    3: "En la astrología helenística la casa 3 se llamaba la «Diosa» (en griego Thea), porque aquí «se alegraba» la "
       "Luna. Pablo de Alejandría (siglo IV) la llamaba justamente así, «la casa de la Luna», y Vettio Valente "
       "relacionaba a la «Diosa» con la madre.",
    4: "En la astrología helenística la casa 4 se llamaba simplemente el lugar «Subterráneo» (en griego hupogeion), "
       "por su posición en el cielo. Es la parte más baja y escondida de la carta, por eso se relacionaba con la "
       "vida privada de una persona y con su hogar.",
    5: "En la astrología helenística la casa 5 se llamaba la «Buena Fortuna» (en griego agathē tuchē). El romano "
       "Fírmico Materno explicaba que recibió ese nombre porque es la casa de Venus, donde ella «se alegra». La casa "
       "está bajo el horizonte, y los antiguos relacionaban todo lo que está bajo el horizonte con el cuerpo. Lo "
       "bueno de la vida del cuerpo son los hijos, y así la casa 5 se convirtió en la casa de los hijos.",
    6: "En la astrología helenística la casa 6 se llamaba la «Mala Fortuna» (en griego kakē tuchē), porque aquí "
       "«se alegra» Marte. La casa está bajo el horizonte, en el terreno del cuerpo, así que le corresponde lo malo "
       "de la vida del cuerpo: las heridas y las enfermedades.",
    7: "En la astrología helenística la casa 7 se llamaba el lugar del «Ocaso» (en griego dusis): aquí los planetas "
       "se hunden bajo el horizonte. Como los nombres de las casas 4 y 10, solo describe una posición en el cielo.",
    8: "En la astrología helenística la casa 8 se llamaba el «Lugar Ocioso» (en griego argos). Aquí no «se "
       "alegraba» ningún planeta, así que el nombre no está ligado a ninguno.",
    9: "En la astrología helenística la casa 9 se llamaba el «Dios» (en griego Theos), porque aquí «se alegra» el "
       "Sol. Frente a ella está la casa 3, la «Diosa», donde se alegra la Luna. Vettio Valente relacionaba al "
       "«Dios» con el padre.",
    10: "En la astrología helenística la casa 10 se llamaba el «Medio Cielo» (en griego mesouranēma), por su "
        "posición en el cielo. Es la parte más alta y visible de la carta, por eso se relacionaba con lo que una "
        "persona hace en público. Vettio Valente escribió que el Medio Cielo muestra las acciones de una persona.",
    11: "En la astrología helenística la casa 11 se llamaba el «Buen Espíritu» (en griego agathos daimōn), porque "
        "aquí «se alegra» Júpiter. La casa está sobre el horizonte, y los antiguos relacionaban todo lo que está "
        "sobre el horizonte con el alma. Entre lo bueno del alma está la amistad, que ya Aristóteles había descrito "
        "como un parentesco entre dos almas.",
    12: "En la astrología helenística la casa 12 se llamaba el «Mal Espíritu» (en griego kakos daimōn), porque aquí "
        "«se alegra» Saturno. La casa está sobre el horizonte, en el terreno del alma, así que le corresponde lo malo "
        "del alma, el sufrimiento; eso es justamente lo que escribió Vettio Valente.",
}

# «De dónde viene»: solo combinaciones con un mito o una regla antigua verificados (наступна частина етапу 2)
# «De dónde viene»: solo combinaciones con un mito o una regla antigua verificados (ті самі факти, що в українській
# і англійській версіях; перекладено 26.12.2026, етап 2, частина 2)
MYTH = {
    (1, "Ari"): "El regente de Aries es Marte. Los romanos le dedicaron el mes de marzo, y en el calendario romano "
                "más antiguo marzo era el primer mes del año. La casa 1 es la casa de los comienzos, así que bajo "
                "el signo de Marte la persona empieza las cosas como empezaba el año romano: con un impulso de "
                "primavera.",
    (1, "Tau"): "La regente de Tauro es Venus, la Afrodita griega. Según Hesíodo, Afrodita nació de la espuma del "
                "mar. La casa 1 describe el cuerpo y el aspecto, así que bajo el signo de la diosa de la belleza "
                "la persona a menudo da un peso especial a su apariencia y a la impresión que causa.",
    (1, "Gem"): "Una coincidencia curiosa: en la astrología antigua la casa 1 es el «gozo» de Mercurio, el lugar "
                "donde se creía que actuaba mejor. Cuando Géminis está en la cúspide de la casa 1, la casa la rige "
                "el propio Mercurio.",
    (1, "Lib"): "La regente de Libra es Venus, la Afrodita griega. En versiones tardías del mito del juicio de "
                "Paris, la manzana de oro llevaba la inscripción «Para la más bella», y Paris se la dio a Afrodita. "
                "La casa 1 habla del aspecto y de la primera impresión, así que bajo el signo de Venus la gente a "
                "menudo juzga a la persona por su atractivo, y la propia persona lo nota.",
    (2, "Gem"): "El regente de Géminis es Mercurio, el Hermes griego. Los griegos lo honraban como patrón de los "
                "comerciantes, y en la plaza del mercado, el ágora, como Hermes Agoraios, «el del mercado». Bajo el "
                "signo de Hermes, la casa 2, la casa de los ingresos, funciona mejor allí donde se comercia con "
                "agilidad con bienes, servicios y noticias.",
    (2, "Leo"): "El regente de Leo es el Sol, el Helios griego. En la Odisea, las vacas de Helios pastaban en la isla "
                "de Trinacria. Los compañeros de Odiseo se las comieron, y un rayo destruyó su barco. La casa 2 es "
                "la casa de los bienes, así que bajo el signo del Sol la persona reacciona con fuerza cuando alguien "
                "reclama lo que es suyo.",
    (2, "Vir"): "El regente de Virgo es Mercurio, el Hermes griego. Siendo todavía un bebé, Hermes robó las vacas "
                "de Apolo. Para hacer las paces, le regaló una lira que él mismo había hecho con el caparazón de "
                "una tortuga, y las vacas se quedaron con Hermes. La casa 2 es la casa de los ingresos y los "
                "talentos, así que bajo el signo de Hermes la prosperidad de la persona crece a partir de lo que "
                "sabe hacer con sus propias manos.",
    (2, "Cap"): "El regente de Capricornio es Saturno. El tesoro del Estado, el aerarium, se guardaba en el templo de "
                "Saturno en el Foro romano, y los romanos también honraban a Saturno como dios de la abundancia. "
                "La casa 2 es la casa del dinero, así que bajo el signo de Saturno la persona trata sus fondos como "
                "un tesoro: los vigila y lleva la cuenta.",
    (3, "Gem"): "El regente de Géminis es Mercurio, el Hermes griego, mensajero de los dioses. Los griegos también "
                "lo veían como patrón de los heraldos humanos. La casa 3 es la casa de los mensajes y los viajes "
                "cortos, así que bajo el signo de Hermes la persona a menudo es por quien las noticias llegan a los "
                "demás.",
    (3, "Can"): "Una coincidencia curiosa: en la astrología antigua la casa 3 es el «gozo» de la Luna, por eso se la "
                "llamaba la «Diosa». Cuando Cáncer está en la cúspide de la casa 3, la casa la rige la propia "
                "Luna.",
    (3, "Vir"): "El regente de Virgo es Mercurio, el Hermes griego, dios de los caminos y los viajeros. En los cruces "
                "y en los límites, los griegos levantaban pilares de piedra coronados con su cabeza, los hermes, "
                "para proteger a quienes iban de camino. La casa 3 es la casa de los caminos cercanos y del barrio, "
                "así que bajo el signo de Hermes la persona presta atención a las rutas, las direcciones y la "
                "organización de su zona.",
    (4, "Ari"): "El regente de Aries es Marte. Según la leyenda romana, Marte era el padre de Rómulo y Remo, los "
                "fundadores de Roma, así que los romanos situaban sus raíces en el dios de la guerra. La casa 4 es "
                "la casa de los orígenes, así que bajo el signo de Marte la persona a menudo ve la historia de su "
                "familia como una historia de fuerza y de comienzos.",
    (4, "Tau"): "La regente de Tauro es Venus. Los romanos la consideraban la antepasada de su pueblo: según la "
                "leyenda, descendían de su hijo Eneas. La casa 4 es la casa de las raíces y los antepasados, así "
                "que bajo el signo de Venus la persona valora la calidez y la belleza que se conservan en la "
                "historia de su familia.",
    (4, "Sag"): "El regente de Sagitario es Júpiter, el Zeus griego. Los griegos honraban a Zeus Xenios, protector de "
                "los forasteros: la hospitalidad con ellos era un deber hacia el dios. La casa 4 es la casa del "
                "hogar, así que bajo el signo de Zeus la persona abre con gusto su puerta a las visitas, incluso a "
                "las que vienen de lejos.",
    (4, "Cap"): "El regente de Capricornio es Saturno, el Crono griego. En el mito, Crono temía que sus hijos lo "
                "destronaran y se los tragaba en cuanto nacían. Su madre, Rea, salvó al menor, Zeus, dándole a "
                "Crono una piedra envuelta en pañales. La casa 4 es la casa de los padres, así que bajo el signo de "
                "Crono a menudo habla de reglas familiares estrictas, y de cómo crecer significa encontrar un camino "
                "propio.",
    (5, "Tau"): "Una coincidencia curiosa: en la astrología antigua la casa 5 es el «gozo» de Venus, por eso se la "
                "llamaba la «Buena Fortuna». Cuando Tauro está en la cúspide de la casa 5, la casa la rige la "
                "propia Venus.",
    (5, "Leo"): "El regente de Leo es el Sol, el Helios griego. Su hijo Faetón tomó las riendas del carro del sol, no "
                "pudo controlarlo, y Zeus lo derribó con un rayo. La casa 5 es la casa de los hijos, el juego y el "
                "riesgo, así que bajo el signo del Sol la audacia en la creatividad y en el amor sale bien cuando "
                "la experiencia y la medida están cerca.",
    (5, "Lib"): "La regente de Libra es Venus. En las Metamorfosis de Ovidio, el escultor Pigmalión se enamoró de una "
                "estatua que había tallado en marfil, y Venus le dio vida. La casa 5 es la casa de la creatividad "
                "y el amor, así que bajo el signo de Venus la persona pone muchísimo sentimiento en lo que crea.",
    (5, "Sco"): "El regente tradicional de Escorpio es Marte, el Ares griego. Los mitos hacen descender a Harmonía y "
                "a Eros de la unión de Ares y Afrodita. La casa 5 es la casa del amor y de los hijos, así que bajo "
                "el signo de Marte la pasión en el amor puede dar origen tanto a la armonía como a sentimientos "
                "nuevos.",
    (6, "Ari"): "Una coincidencia curiosa: en la astrología antigua la casa 6 es el «gozo» de Marte, por eso se la "
                "llamaba la «Mala Fortuna». Cuando Aries está en la cúspide de la casa 6, la casa la rige el propio "
                "Marte.",
    (6, "Cap"): "El regente de Capricornio es Saturno. Los romanos lo honraban como dios de la siembra y la "
                "agricultura, y el erudito Varrón derivaba el propio nombre de Saturno de la palabra que significa "
                "«siembra». La casa 6 es la casa del trabajo diario, así que bajo el signo de Saturno la vida "
                "cotidiana se parece al trabajo en el campo: los resultados llegan tras un esfuerzo paciente.",
    (7, "Ari"): "El regente de Aries es Marte, el Ares griego. Según la leyenda, los dioses juzgaron a Ares en una "
                "colina de Atenas por haber matado a Halirrotio, hijo de Poseidón, y desde entonces la colina se "
                "llama Areópago, «la colina de Ares». La casa 7 es la casa de los rivales declarados y las disputas, "
                "así que bajo el signo de Marte la persona resuelve las disputas abiertamente, y no a espaldas de "
                "nadie, más a menudo que la mayoría.",
    (7, "Gem"): "El regente de Géminis es Mercurio, el Hermes griego. Después de que el joven Hermes robara las vacas "
                "de Apolo, los hermanos hicieron las paces: Hermes le dio a Apolo una lira, y Apolo le dio un "
                "bastón, el caduceo, como señal de amistad. La casa 7 es la casa de las alianzas y los acuerdos, así "
                "que bajo el signo de Hermes incluso una discusión puede terminar en un trato que beneficie a ambas "
                "partes.",
    (7, "Leo"): "El regente de Leo es el Sol, el Helios griego, el dios que lo ve todo. Los griegos también lo "
                "consideraban guardián de los juramentos. La casa 7 es la casa de los acuerdos y las promesas, así "
                "que bajo el signo del Sol la persona da un peso especial a su palabra y espera lo mismo de su "
                "pareja o sus socios.",
    (7, "Lib"): "La regente de Libra es Venus, la Afrodita griega. En la Ilíada, Hera le pide prestado a Afrodita su "
                "ceñidor, que despierta el deseo, para conquistar a Zeus. La casa 7 es la casa del matrimonio, y "
                "esta historia recuerda que incluso en una unión de muchos años vale la pena cuidar la atracción.",
    (7, "Sco"): "El regente tradicional de Escorpio es Marte, el Ares griego. En la Odisea hay un canto sobre Ares y "
                "Afrodita: Hefesto, el esposo de Afrodita, tejió una red finísima y atrapó a los amantes delante de "
                "los demás dioses. Es la historia de una unión donde la pasión es más fuerte que las promesas, y "
                "donde lo oculto tarde o temprano sale a la luz. La casa 7 es el matrimonio y los rivales "
                "declarados. El mito muestra bien por qué, bajo el signo de Marte, la pareja puede ser campo tanto "
                "de amor como de batalla.",
    (8, "Gem"): "El regente de Géminis es Mercurio, el Hermes griego. En el mito, Hermes es el guía de las almas que "
                "conduce a los muertos al Hades. Es uno de los pocos dioses que se mueven libremente entre el mundo "
                "de los vivos y el inframundo. Por eso, bajo el signo de Hermes, la casa asociada con la muerte y "
                "las crisis no habla de un final, sino de un paso. Se puede entrar en los tiempos difíciles, "
                "encontrar el camino a través de ellos y volver a salir.",
    (8, "Vir"): "El regente de Virgo es Mercurio, el Hermes griego. Cuando los gigantes Alóadas encerraron a Ares en "
                "una vasija de bronce y lo tuvieron ahí trece meses, fue Hermes quien lo liberó. La casa 8 es la "
                "casa de las crisis, así que bajo el signo de Hermes la salida de un callejón sin salida a menudo "
                "se encuentra gracias al ingenio, a una conversación o a una noticia oportuna.",
    (8, "Lib"): "La regente de Libra es Venus, la Afrodita griega. Su amado Adonis fue herido por un jabalí y murió "
                "en sus brazos, y cada año se le lloraba en la fiesta de las Adonias. La casa 8 es la casa de la "
                "pérdida y la intimidad, así que bajo el signo de Venus la persona a menudo atraviesa el duelo a "
                "través del recuerdo y del ritual.",
    (8, "Cap"): "El regente de Capricornio es Saturno, el Crono griego. En una versión del mito, ya conocida por el "
                "poeta Píndaro, el Crono destronado pasó a gobernar las islas de los Bienaventurados. La casa 8 es "
                "la casa de los finales y las transiciones, así que bajo el signo de Crono una pérdida a menudo no "
                "significa un final, sino un cambio de papel.",
    (9, "Gem"): "El regente de Géminis es Mercurio, el Hermes griego, dios de los caminos y los viajeros. La casa 9 "
                "es la casa de los viajes largos, así que bajo el signo de Hermes la persona, en el camino, es "
                "sobre todo coleccionista: de palabras, de historias y de conocidos.",
    (9, "Leo"): "Una coincidencia curiosa: en la astrología antigua la casa 9 es el «gozo» del Sol, por eso se la "
                "llamaba el «Dios». Cuando Leo está en la cúspide de la casa 9, la casa la rige el propio Sol.",
    (9, "Vir"): "El regente de Virgo es Mercurio. Los astrólogos antiguos atribuían su enseñanza a Hermes "
                "Trismegisto, y un texto atribuido a él, citado por Trasilo (murió en el año 36 d. C.), es la fuente "
                "más antigua que se conoce de los nombres de las casas. La casa 9 es la casa de los libros sabios y "
                "los maestros, así que bajo el signo de Mercurio la persona busca el conocimiento en textos con una "
                "larga historia.",
    (9, "Lib"): "La regente de Libra es Venus. Los romanos honraban a Venus Euploia, la que calma las olas para los "
                "navegantes. La casa 9 es la casa de los viajes largos, así que bajo el signo de Venus la persona "
                "busca en el camino el placer y una travesía tranquila.",
    (9, "Sag"): "El regente de Sagitario es Júpiter, el Zeus griego. En Dodona había un oráculo de Zeus al que los "
                "griegos acudían con preguntas importantes. La casa 9 es la casa de la fe y de la búsqueda de "
                "sentido, así que bajo el signo de Zeus la persona a menudo emprende un viaje en busca de una "
                "respuesta.",
    (10, "Ari"): "El regente de Aries es Marte. El Campo de Marte, en Roma, llevaba su nombre, y en tiempos de la "
                 "República allí se celebraban las elecciones. La casa 10 es la casa del estatus y del papel "
                 "público, así que bajo el signo de Marte la persona gana posición y respeto abiertamente, "
                 "compitiendo.",
    (10, "Gem"): "El regente de Géminis es Mercurio, el Hermes griego. Los griegos lo honraban como dios de la "
                 "elocuencia y patrón de los oradores. La casa 10 es la casa del papel público, así que bajo el "
                 "signo de Hermes la persona gana influencia con la palabra: un discurso, un artículo, una "
                 "negociación.",
    (10, "Leo"): "El regente de Leo es el Sol, el Helios griego. Los habitantes de Rodas le levantaron una estatua "
                 "gigante: el Coloso de Rodas. La casa 10 es el punto más alto y más visible de la carta, así que "
                 "bajo el signo del Sol la persona quiere dejar algo que destaque.",
    (10, "Lib"): "La regente de Libra es Venus. Julio César llamaba a Venus su antepasada. La casa 10 es la casa del "
                 "estatus y de la imagen pública, así que bajo el signo de Venus la persona sabe que una imagen "
                 "atractiva abre puertas.",
    (10, "Sag"): "El regente de Sagitario es Júpiter. El templo más importante de Roma era el de Júpiter Óptimo "
                 "Máximo, en la colina del Capitolio, y tras un triunfo los generales depositaban los símbolos de la "
                 "victoria a los pies de su estatua. La casa 10 es la casa del éxito y el reconocimiento, así que "
                 "bajo el signo de Júpiter la persona siente que sus logros sirven a algo más grande.",
    (10, "Cap"): "El regente de Capricornio es Saturno, el Crono griego. En el mito, Crono gobernaba el mundo en la "
                 "Edad de Oro, y los romanos honraban a Saturno como el primer rey del Lacio, que enseñó la "
                 "agricultura a la gente. La casa 10 es la casa de la autoridad, así que bajo el signo de Saturno el "
                 "poder está ligado, para esta persona, al orden y la responsabilidad.",
    (11, "Sag"): "Una coincidencia curiosa: en la astrología antigua la casa 11 es el «gozo» de Júpiter, por eso se "
                 "la llamaba el «Buen Espíritu». Cuando Sagitario está en la cúspide de la casa 11, la casa la rige "
                 "el propio Júpiter.",
    (11, "Aqu"): "El regente tradicional de Acuario es Saturno. En la fiesta romana de las Saturnales el orden "
                 "habitual se ponía de cabeza: según algunos relatos, los amos servían la mesa a sus esclavos, se "
                 "podía hablar con libertad y se intercambiaban regalos. La casa 11 es la casa de las comunidades y "
                 "los amigos, así que bajo el signo de Saturno la persona valora un círculo donde todos son iguales "
                 "y pueden hablar abiertamente.",
    (12, "Gem"): "El regente de Géminis es Mercurio, el Hermes griego. En el mito, su bastón, el caduceo, despertaba "
                 "a los dormidos y adormecía a los despiertos, y al propio Hermes se le consideraba portador de los "
                 "sueños. La casa 12 es la casa de lo oculto y del descanso, así que bajo el signo de Hermes los "
                 "pensamientos de la persona no se calman ni de noche.",
    (12, "Can"): "La regente de Cáncer es la Luna, la Selene griega. Entre sus amados, los mitos nombran a Endimión, "
                 "que duerme un sueño eterno. La casa 12 es la casa del sueño, el silencio y lo oculto, así que bajo "
                 "el signo de la Luna los sentimientos de la persona a menudo viven en los sueños más que en las "
                 "palabras.",
    (12, "Leo"): "El regente de Leo es el Sol, el Helios griego, el dios que lo ve todo. Fue Helios quien vio el "
                 "romance secreto de Ares y Afrodita y se lo contó a Hefesto. La casa 12 es la casa de lo oculto, "
                 "así que bajo el signo del Sol los secretos en la vida de la persona tarde o temprano salen a la "
                 "luz.",
    (12, "Cap"): "Una coincidencia curiosa: en la astrología antigua la casa 12 es el «gozo» de Saturno, por eso se "
                 "la llamaba el «Mal Espíritu». Cuando Capricornio está en la cúspide de la casa 12, la casa la rige "
                 "el propio Saturno.",
}


def _hs(rows):
    """12 tuplas (esencia, [vida], [ayuda]) para Aries…Piscis → {"Ari": (...), …}"""
    assert len(rows) == 12
    return dict(zip(["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"], rows))


HS = {}

HS[1] = _hs([
    ("Aries en la cúspide de la casa 1 hace de la acción el primer movimiento. La persona responde primero con un "
     "hecho y después con palabras.",
     ["Se levanta antes que nadie cuando algo necesita ponerse en marcha.",
      "En un grupo desconocido propone un plan antes que esperar una invitación.",
      "Con este Ascendente, la persona asume proyectos independientes desde muy pronto."],
     ["Dar al cuerpo actividad diaria: un paseo, deporte, trabajo físico.",
      "Antes de una conversación importante, hacer una pausa de unas cuantas respiraciones.",
      "Llevar lo empezado hasta el primer resultado visible en vez de solo poner cosas en marcha."]),
    ("Tauro en la cúspide de la casa 1 da un ritmo pausado y una presencia sólida. La confianza en la persona no "
     "se gana con palabras, sino con constancia.",
     ["Tarda mucho en elegir ropa y cosas, pero luego las usa durante años.",
      "En una discusión rara vez levanta la voz, pero tampoco cede con facilidad.",
      "Con Tauro en el Ascendente, la persona está muy atenta al cuerpo: el cansancio, el hambre, el frío."],
     ["Dejar algo de tiempo de reserva para no actuar con prisa.",
      "Notar cuándo la terquedad estorba y probar al menos un enfoque nuevo.",
      "Sostener el cuerpo con un sueño regular y comida sencilla."]),
    ("Géminis en la cúspide de la casa 1 hace de la palabra la primera herramienta de la persona. Conoce el mundo "
     "haciendo preguntas y probando cosas.",
     ["Gesticula al hablar y cambia de entonación con facilidad.",
      "Empieza una relación nueva con una pregunta o una broma.",
      "Con Géminis en el Ascendente, la persona capta enseguida la manera de hablar del otro."],
     ["Elegir una tarea principal para el día entre todas las interesantes.",
      "Anotar las ideas para despejar la cabeza.",
      "Poner el cuerpo en movimiento cuando los pensamientos empiezan a dar vueltas."]),
    ("Cáncer en la cúspide de la casa 1 hace a la persona sensible al ambiente de un lugar. Primero percibe si es "
     "seguro, y solo después se muestra.",
     ["En un lugar nuevo busca una cara conocida o un rincón tranquilo.",
      "Su cara delata fácilmente su humor, incluso cuando no dice nada.",
      "Con Cáncer en el Ascendente, la persona a menudo cuida de otros antes de que nadie se lo pida."],
     ["Llevar consigo un objeto pequeño que recuerde el hogar.",
      "Notar cuándo cuidar de otros agota la fuerza que hace falta para uno mismo.",
      "Darse tiempo para acostumbrarse a la gente nueva en vez de exigirse abrirse al instante."]),
    ("Leo en la cúspide de la casa 1 da presencia y ganas de ser visto. La persona entra en un lugar como si la "
     "estuvieran esperando.",
     ["Cuida su aspecto y rara vez sale de casa con descuido.",
      "En un grupo asume con naturalidad el papel de anfitrión.",
      "Con Leo en el Ascendente, la persona disfruta de verdad de los cumplidos y no lo esconde."],
     ["Buscar un lugar donde mostrar el propio trabajo a otros.",
      "Elogiar a los demás con la misma generosidad con la que se desean recibir elogios.",
      "Separar la crítica a una acción de un veredicto sobre uno mismo."]),
    ("Virgo en la cúspide de la casa 1 hace a la persona observadora de los detalles. Evalúa una situación antes "
     "de actuar en ella.",
     ["Nota manchas, errores e imprecisiones que a otros se les escapan.",
      "Ofrece ayuda práctica antes que palabras.",
      "Con Virgo en el Ascendente, la persona vigila de cerca su rutina y cómo se siente."],
     ["Reconocer lo que ya está hecho en vez de buscar solo qué corregir.",
      "Elegir una cosa que mejorar en vez de diez.",
      "Mantener una rutina diaria sencilla que calme los nervios."]),
    ("Libra en la cúspide de la casa 1 da suavidad y sentido de la medida. Desde el primer minuto, la persona "
     "ajusta su tono al del otro.",
     ["Presta atención a cómo combinan los colores en la ropa y en una habitación.",
      "Siente el tono brusco de los demás casi en el cuerpo.",
      "Con Libra en el Ascendente, la persona a menudo termina mediando entre sus amigos."],
     ["Antes de decir «sí», preguntarse si es lo que de verdad se quiere.",
      "Tomar rápido las decisiones pequeñas para ganar confianza.",
      "Rodearse de cosas agradables a la vista."]),
    ("Escorpio en la cúspide de la casa 1 da concentración y una fuerza contenida. La persona se abre despacio, "
     "pero para largo.",
     ["Primero observa con atención a los demás y solo después cuenta algo de sí.",
      "La gente a menudo le dice que da una impresión más seria de lo que es en realidad.",
      "Con Escorpio en el Ascendente, la persona rara vez muestra en público el cansancio o el dolor."],
     ["Tener al menos a una persona con quien hablar abiertamente.",
      "Notar cuándo la desconfianza viene de experiencias pasadas y no de la situación presente.",
      "Dar salida a las emociones fuertes a través del deporte o el trabajo creativo."]),
    ("Sagitario en la cúspide de la casa 1 da apertura y gestos amplios. La persona se comporta como si siempre "
     "hubiera algo interesante por delante.",
     ["Entabla conversación con desconocidos con facilidad cuando viaja.",
      "Habla con franqueza y a veces se sorprende de cómo reaccionan los demás.",
      "Con Sagitario en el Ascendente, la persona no soporta los espacios estrechos ni los horarios rígidos."],
     ["Antes de una broma punzante, pensar a quién va dirigida.",
      "Planificar un paseo o un viaje como descanso para el cuerpo y la mente.",
      "Cumplir las promesas hasta el final, aunque haya aparecido una meta nueva."]),
    ("Capricornio en la cúspide de la casa 1 da a la persona un aire adulto desde temprana edad. La compostura y "
     "una palabra cumplida son lo que le gana la confianza.",
     ["Elige ropa sobria y valora las cosas que duran.",
      "La gente a menudo le calcula más edad de la que tiene.",
      "Con Capricornio en el Ascendente, la persona rara vez bromea con desconocidos, pero entre los suyos tiene "
      "un humor seco."],
     ["Planificar el descanso con la misma seriedad que el trabajo.",
      "Pedir ayuda sin esperar a que las cosas se pongan muy difíciles.",
      "Celebrar los logros pequeños, no solo los grandes."]),
    ("Acuario en la cúspide de la casa 1 da un aire independiente y un estilo propio. La persona rara vez se "
     "pliega a la moda o a las expectativas.",
     ["Puede vestirse distinto a todos en la sala sin darse cuenta siquiera.",
      "Habla con facilidad con cualquiera, pero le cuesta hablar de sentimientos.",
      "Con Acuario en el Ascendente, la persona a menudo parece más tranquila de lo que se siente."],
     ["Explicar a los seres queridos por qué hace falta libertad, para que no tomen la distancia por frialdad.",
      "Tener un proyecto o una comunidad donde las propias ideas sean útiles a otros.",
      "Notar los propios sentimientos, aunque resulte más fácil pensarlos."]),
    ("Piscis en la cúspide de la casa 1 hace a la persona receptiva al ánimo que la rodea. Parece absorber el "
     "ambiente de cualquier lugar al que entra.",
     ["Percibe que alguien está mal antes de que se diga una palabra.",
      "Cambia de manera de ser con facilidad según la compañía.",
      "Con Piscis en el Ascendente, la persona se cansa pronto en los lugares ruidosos."],
     ["Después de los lugares concurridos, darse un rato de silencio para recuperarse.",
      "Contrastar las impresiones con los hechos antes de tomar decisiones.",
      "Tener una actividad creativa donde los sentimientos puedan salir."]),
])

HS[2] = _hs([
    ("Aries en la cúspide de la casa 2 liga la valía personal a lo que la persona ha conseguido por sí misma. El "
     "dinero significa, ante todo, libertad para actuar.",
     ["Acepta con gusto trabajos con un extra por resultados.",
      "A menudo hace una compra grande el mismo día en que decide que la quiere.",
      "Depender económicamente de otros le resulta doloroso."],
     ["Esperar un día antes de una compra grande.",
      "Tener una reserva aparte que no se pueda tocar por capricho.",
      "Buscar un trabajo donde se vea el vínculo entre el esfuerzo y lo que se gana."]),
    ("Tauro en la cúspide de la casa 2 liga la sensación de seguridad a lo que se puede tocar. La persona no valora "
     "la cifra de la cuenta, sino lo que esta le da: un hogar, buena comida, comodidad.",
     ["Compara precios mucho tiempo, pero no escatima en lo que durará años.",
      "A menudo tiene un talento ligado a las manos, al gusto o a la voz.",
      "Presta dinero de mala gana, y pide prestado con todavía menos gusto."],
     ["Llevar un registro sencillo para ver cómo crecen los ahorros.",
      "Revisar de vez en cuando las cosas y soltar lo que ya no sirve.",
      "Desarrollar un oficio o una habilidad que se pueda vender."]),
    ("Géminis en la cúspide de la casa 2 hace del conocimiento y los contactos el capital principal de la "
     "persona. Los ingresos crecen cuando intercambia información.",
     ["Sabe dónde comprar más barato y lo comparte con gusto con sus amigos.",
      "Puede ganar con la escritura, las ventas, la enseñanza o la intermediación.",
      "Pierde pronto el interés por un trabajo que es igual todos los días."],
     ["Reunir todas las fuentes de ingresos en una sola tabla.",
      "Vigilar las compras pequeñas, que se olvidan con facilidad.",
      "Convertir el don de explicar en un servicio pagado."]),
    ("Cáncer en la cúspide de la casa 2 liga el dinero al cuidado de los suyos. La persona se siente rica cuando "
     "sus seres queridos están alimentados y protegidos.",
     ["Guarda cosas con historia familiar, aunque no valgan mucho.",
      "Su humor influye notablemente en cuánto gasta.",
      "Puede ganar con la comida, el cuidado de personas, los servicios del hogar o los bienes raíces."],
     ["Separar el dinero «para todos» del dinero «para mí», para no olvidar las propias necesidades.",
      "Notar las compras que sirven para calmar la ansiedad.",
      "Apartar una pequeña suma con regularidad, no solo después de una noticia preocupante."]),
    ("Leo en la cúspide de la casa 2 liga la valía personal a la dignidad. La persona quiere que su prosperidad se "
     "vea.",
     ["Disfruta de hacer regalos y de invitar a sus amigos.",
      "Prefiere comprar una cosa lujosa a varias mediocres.",
      "Se ofende cuando su trabajo se valora por poco."],
     ["Conocer el propio valor en el mercado y decirlo en voz alta.",
      "Fijar una cantidad mensual para regalos y celebraciones.",
      "Buscar un trabajo donde otros puedan ver el propio talento."]),
    ("Virgo en la cúspide de la casa 2 liga el valor de la persona a su utilidad. El dinero es el pago por un "
     "trabajo bien hecho.",
     ["Sabe hasta el último detalle cuánto gastó en el mes.",
      "Duda mucho antes de subir el precio de sus servicios.",
      "Compra cosas prácticas y rara vez se arrepiente de una compra."],
     ["Una vez al año, comparar el precio del propio trabajo con el del mercado.",
      "Dejar en el presupuesto espacio para el placer, no solo para las necesidades.",
      "Confiar en las habilidades que ya se tienen en vez de esperar una formación perfecta."]),
    ("Libra en la cúspide de la casa 2 liga el dinero al intercambio justo. La persona gana mejor donde los "
     "acuerdos son equilibrados y el ambiente es agradable.",
     ["Gasta más de lo planeado en arte, ropa o decoración de la casa.",
      "Regatea de mala gana por miedo a dar una impresión de codicia.",
      "A menudo consulta con alguien cercano los asuntos de dinero."],
     ["Acordar el pago por adelantado y por escrito.",
      "Tomar las decisiones sobre los gastos grandes por uno mismo, no solo por consejo de alguien.",
      "Ver el propio gusto como una habilidad por la que la gente puede pagar."]),
    ("Escorpio en la cúspide de la casa 2 liga el dinero al control sobre la propia vida. La persona guarda sus "
     "finanzas para sí y no le gusta hablar de ellas.",
     ["Tiene ahorros que solo conocen sus personas más cercanas.",
      "Puede perder mucho y volver a construirlo, cada vez con más cuidado.",
      "Siente una ansiedad aguda cuando otra persona administra su dinero."],
     ["Tener un plan claro por si llegan problemas económicos.",
      "Compartir al menos el panorama general de las finanzas con alguien de confianza.",
      "Notar cuándo el deseo de controlar el dinero se vuelve miedo a gastarlo."]),
    ("Sagitario en la cúspide de la casa 2 liga el dinero al espacio y la libertad. La persona no valora acumular, "
     "sino a dónde puede llevarla el dinero.",
     ["Gasta con gusto en libros, cursos y viajes.",
      "Cree que el dinero aparecerá, y a menudo aparece.",
      "Puede ganar con la enseñanza, la edición o el trabajo con gente del extranjero."],
     ["Registrar los gastos al menos durante un mes para ver el panorama real.",
      "Fijar metas económicas con una cantidad y una fecha concretas.",
      "Tener una reserva que permita aprovechar una oportunidad inesperada."]),
    ("Capricornio en la cúspide de la casa 2 liga el dinero a la responsabilidad por el futuro. La persona se "
     "siente en calma cuando tiene un plan para años.",
     ["Empieza a ahorrar pronto y rara vez gasta por capricho.",
      "Trata las deudas como una obligación seria y las paga lo antes posible.",
      "Compra algo nuevo solo para reemplazar lo que ya se gastó."],
     ["Permitirse compras agradables sin culpa.",
      "Ver el ahorro como un medio, no como un fin.",
      "Revisar el plan económico una vez al año, no todos los días."]),
    ("Acuario en la cúspide de la casa 2 da a la persona sus propias ideas sobre el valor. Prescinde con facilidad "
     "de lo que otros consideran imprescindible.",
     ["Comparte cosas con amigos o con la comunidad sin pensarlo dos veces.",
      "Puede tener ingresos irregulares y no preocuparse mucho por ello.",
      "Siente curiosidad por las formas nuevas de pagar y de ganar dinero."],
     ["Tener una reserva para meses sin ingresos.",
      "Probar las ideas económicas nuevas con sumas pequeñas.",
      "Nombrar con claridad, para uno mismo, lo que de verdad se valora."]),
    ("Piscis en la cúspide de la casa 2 liga el dinero a la confianza y la compasión. La persona da con facilidad "
     "y no siempre recuerda a dónde se fue el dinero.",
     ["Presta dinero a quien no se atreve a negárselo.",
      "Puede ganar con el arte, la ayuda a otros o un trabajo ligado al agua.",
      "Siente culpa al pedir que le paguen por su trabajo."],
     ["Anotar los préstamos y acordar cuándo se devolverán.",
      "Tener a alguien que ayude a mirar con serenidad los gastos grandes.",
      "Decidir una cantidad para ayudar a otros y no pasar de ella."]),
])

HS[3] = _hs([
    ("Aries en la cúspide de la casa 3 convierte la conversación en una competencia. La persona reacciona rápido y "
     "es la primera en decir lo que piensa.",
     ["Interrumpe cuando un tema la atrapa, sin siquiera darse cuenta.",
      "Con los hermanos, si los tiene, a menudo hay mucha rivalidad.",
      "Se mueve rápido por la ciudad y detesta esperar el transporte."],
     ["Escuchar al otro hasta el final de la frase.",
      "Releer un mensaje acalorado antes de enviarlo.",
      "Aprender con la práctica y con cursos cortos e intensivos."]),
    ("Tauro en la cúspide de la casa 3 da un habla tranquila y con peso. La persona no dice mucho, pero sus "
     "palabras se quedan.",
     ["No le gusta que le metan prisa para responder.",
      "Tiene una voz agradable y lee bien en voz alta.",
      "Recorre las mismas rutas durante años."],
     ["Darse tiempo para responder, y decirlo con honestidad.",
      "Aprender lo nuevo con las manos: notas, dibujos, maquetas.",
      "Cambiar de vez en cuando una ruta conocida para ver algo nuevo."]),
    ("Géminis en la cúspide de la casa 3 vuelve todavía más vivas las conversaciones, los mensajes y los trayectos "
     "por la ciudad. La persona siempre está en contacto.",
     ["Lee varios libros a la vez y no los termina todos.",
      "Su teléfono está lleno de chats, y responde en casi todos.",
      "Conoce a los vecinos, a los de las tiendas y las noticias de su cuadra."],
     ["Apagar las notificaciones una o dos horas al día.",
      "Terminar al menos un curso de los varios empezados.",
      "Escribir en unas pocas frases lo principal de lo leído."]),
    ("Cáncer en la cúspide de la casa 3 liga la conversación a los sentimientos. La persona no recuerda tanto lo "
     "que se dijo como el tono en que se dijo.",
     ["Recuerda mucho tiempo una palabra hiriente, aunque se haya dicho de pasada.",
      "A menudo tiene relaciones casi familiares con vecinos o hermanos.",
      "Aprende con más facilidad en un ambiente cálido que bajo presión."],
     ["Preguntar qué quiso decir alguien antes de ofenderse.",
      "Llevar un diario para poner en palabras los sentimientos.",
      "Elegir maestros y cursos donde uno se sienta a salvo."]),
    ("Leo en la cúspide de la casa 3 da el don de contar. La persona habla de una manera que da gusto escuchar.",
     ["Adorna una historia con detalles para hacerla más viva.",
      "En la escuela respondía con gusto delante de la clase.",
      "Disfruta de hablar de la ciudad donde vive y de sus familiares."],
     ["Dejar hablar a los demás y hacerles preguntas.",
      "Aprovechar el don de contar en charlas, escritos o clases.",
      "Tomar las objeciones como un intercambio de ideas, no como un desafío."]),
    ("Virgo en la cúspide de la casa 3 vuelve preciso el lenguaje. A la persona le gusta que las cosas se llamen "
     "por su nombre.",
     ["Nota los errores en los letreros y en los menús.",
      "Escribe listas, instrucciones y recordatorios.",
      "Se prepara con cuidado para una conversación si es importante."],
     ["Comprobar si al otro de verdad le hace falta la corrección.",
      "Convertir el don de explicar paso a paso en instrucciones para otros.",
      "Dar descanso a la mente del análisis con un paseo sin teléfono."]),
    ("Libra en la cúspide de la casa 3 da a la persona habilidad para conversar. Busca palabras que no hieran.",
     ["Suaviza la crítica con un cumplido.",
      "En las discusiones entre amigos a menudo acaba poniendo paz.",
      "Disfruta de estudiar en pareja o en grupo."],
     ["Dar la propia opinión primero, al menos a veces.",
      "Decir «no» en pocas palabras, sin largas explicaciones.",
      "Anotar los pros y los contras cuando una decisión se alarga."]),
    ("Escorpio en la cúspide de la casa 3 da una mente vigilante y palabras medidas. La persona oye lo que queda "
     "entre líneas.",
     ["Hace preguntas que otros no se atreven a hacer.",
      "Guarda los secretos ajenos y rara vez comparte los propios.",
      "Puede tener relaciones difíciles pero profundas con sus hermanos, si los tiene."],
     ["Compartir los pensamientos antes de que se acumulen en tensión.",
      "Elegir temas de estudio que pidan profundidad: psicología, investigación.",
      "Notar cuándo la sospecha se adelanta a los hechos."]),
    ("Sagitario en la cúspide de la casa 3 amplía las conversaciones cotidianas hasta los grandes temas. De una "
     "pregunta práctica la persona pasa con facilidad a la filosofía.",
     ["Aprende idiomas para viajar y conocer gente.",
      "A menudo responde con un refrán o un ejemplo de su experiencia.",
      "Siempre se apunta a un viaje corto de fin de semana."],
     ["Comprobar los detalles antes de hablar con seguridad.",
      "Convertir los viajes en aprendizaje: tomar notas, hacer fotos, preguntar.",
      "Escuchar a los demás sin querer enseñarles enseguida."]),
    ("Capricornio en la cúspide de la casa 3 vuelve el habla práctica y el estudio un medio para un fin. La "
     "persona habla cuando tiene algo que decir.",
     ["Sus mensajes son breves y van al grano.",
      "Desde pronto se sintió responsable de los más pequeños: hermanos o niños del barrio.",
      "Aprende mejor cuando ve para qué le servirá."],
     ["Permitirse conversaciones ligeras sin ningún propósito.",
      "Fijar metas de estudio para el año y seguir el avance.",
      "Recordar que hacer preguntas no es señal de debilidad."]),
    ("Acuario en la cúspide de la casa 3 da asociaciones inesperadas. La persona piensa a saltos y le encantan las "
     "formas nuevas de comunicarse.",
     ["Prueba antes que nadie las aplicaciones y los programas nuevos.",
      "Puede discutir por curiosidad más que por ganar.",
      "Encuentra puntos en común con vecinos de cualquier edad."],
     ["Explicar el hilo del propio pensamiento para que los demás puedan seguirlo.",
      "Aprender en comunidades en línea y en grupos de interés.",
      "Anotar enseguida las ideas inesperadas."]),
    ("Piscis en la cúspide de la casa 3 vuelve imaginativo el lenguaje. La persona entiende más de lo que puede "
     "explicar.",
     ["Recuerda a través de imágenes, música y emociones.",
      "A menudo adivina lo que el otro quiere decir.",
      "Puede perderse en el camino y olvidar pequeños acuerdos."],
     ["Anotar los acuerdos y las fechas.",
      "Aprender con dibujos, esquemas y colores.",
      "Volver a preguntar si no hay seguridad de haber entendido bien."]),
])

HS[4] = _hs([
    ("Aries en la cúspide de la casa 4 hace del hogar un lugar para reunir fuerzas antes de dar pasos nuevos. A "
     "la persona le importa tener su propio territorio en casa.",
     ["Desde pronto quiere su propia habitación o su propio lugar.",
      "Las discusiones en su familia se encienden rápido y se apagan igual de rápido.",
      "Mueve los muebles o empieza una reforma por su cuenta en cuanto le apetece un cambio."],
     ["Tener en casa un lugar para estar a solas.",
      "Acordar las reglas de la casa con calma, no en pleno enojo.",
      "Descargar la energía fuera de casa, con deporte o un paseo."]),
    ("Tauro en la cúspide de la casa 4 busca en el hogar una estabilidad sólida. La persona quiere vivir mucho "
     "tiempo en un mismo lugar.",
     ["Las mudanzas le cuestan, y tarda en sentirse a gusto en una casa nueva.",
      "Disfruta de la comida casera, de un jardín, de las plantas en macetas o de un terreno propio.",
      "Conserva objetos y recetas de familia."],
     ["Mantener los rituales de casa: una cena juntos, un desayuno de domingo.",
      "Invertir en el hogar poco a poco, paso a paso.",
      "Cuando toque mudarse, llevar cosas que devuelvan la sensación de hogar."]),
    ("Géminis en la cúspide de la casa 4 vuelve el hogar vivo y cambiante. La persona se siente en casa allí "
     "donde hay alguien con quien hablar.",
     ["Puede mudarse varias veces o vivir entre dos casas.",
      "Su infancia pudo estar llena de familiares, vecinos y visitas.",
      "Guarda en casa muchos libros, revistas o notas."],
     ["Tener en casa un rincón tranquilo para descansar de las conversaciones.",
      "Escribir las historias familiares mientras todavía hay a quién preguntar.",
      "Al mudarse, mantener al menos un hábito que se repita cada día."]),
    ("Cáncer en la cúspide de la casa 4 hace de la memoria familiar el principal apoyo de la persona. Lleva "
     "consigo los hábitos, los platos y las palabras de su infancia.",
     ["Guarda fotografías, cartas y objetos de familiares mayores.",
      "A menudo se vuelve el centro de las reuniones familiares.",
      "Siente con intensidad cuando en casa las cosas no están en orden."],
     ["Separar las propias necesidades de lo que espera la familia.",
      "Tener un lugar donde sentirse en casa, incluso lejos de la familia.",
      "Hablar de las partes dolorosas del pasado familiar con alguien de confianza."]),
    ("Leo en la cúspide de la casa 4 liga el hogar al orgullo. La persona quiere que a la gente le guste ir a su "
     "casa.",
     ["Disfruta de recibir visitas y de organizar fiestas en casa.",
      "En la familia a menudo tiene la última palabra, aunque nadie lo reconozca en voz alta.",
      "Pone más en decorar la casa que en la comodidad."],
     ["Compartir las decisiones de la casa con los demás miembros de la familia.",
      "Preparar en casa un rincón creativo.",
      "Recordar que la familia valora los días comunes, no solo las celebraciones."]),
    ("Virgo en la cúspide de la casa 4 liga la sensación de hogar a una casa bien llevada. La persona se relaja "
     "cuando todo está en su sitio.",
     ["Sabe dónde está cada cosa y nota cuando algo se ha movido.",
      "A menudo cuida de familiares mayores o de mascotas.",
      "Se siente mejor en una casa pequeña pero práctica."],
     ["Dejar en casa un lugar que no haga falta ordenar.",
      "Repartir las tareas de la casa con justicia en vez de hacerlo todo uno mismo.",
      "Notar cuándo la limpieza se vuelve una manera de acallar la ansiedad."]),
    ("Libra en la cúspide de la casa 4 busca equilibrio en el hogar. La persona quiere que la casa sea cómoda "
     "para todos.",
     ["Tarda mucho en elegir los muebles y el color de las paredes.",
      "Suaviza los conflictos familiares y no soporta las discusiones en la mesa.",
      "Rara vez quiere vivir sin compañía."],
     ["Expresar el desacuerdo en casa con calma, pero a tiempo.",
      "Alegrar la casa con flores, luz y música.",
      "Recordar que la paz en la familia no debe sostenerse solo con las propias concesiones."]),
    ("Escorpio en la cúspide de la casa 4 hace del hogar un lugar de intimidad total. La persona cierra la puerta "
     "a los extraños y no le gustan las visitas inesperadas.",
     ["Sabe de la familia más de lo que deja ver.",
      "Puede haber vivido una crisis familiar que cambió su manera de ver el hogar.",
      "Solo se recupera en casa cuando se siente completamente a salvo."],
     ["Explorar la historia familiar: conversaciones, archivos, fotografías.",
      "Acudir a un terapeuta si los temas familiares duelen.",
      "Preparar en casa un lugar donde nadie entre sin invitación."]),
    ("Sagitario en la cúspide de la casa 4 liga la sensación de raíces a la fe y la visión del mundo de la "
     "familia. A la persona no la sostienen las paredes, sino las convicciones que se llevó de casa.",
     ["Puede vivir en otra ciudad o en otro país que sus padres.",
      "Su familia pudo mezclar culturas, idiomas o creencias distintas.",
      "Disfruta de una casa con ventanas grandes y vista a lo lejos."],
     ["Tener en casa objetos de los viajes que recuerden lo amplio que es el mundo.",
      "Recibir visitas de otras ciudades y países.",
      "Decidir qué significa el hogar para uno, sin importar la dirección."]),
    ("Capricornio en la cúspide de la casa 4 liga el hogar a la estructura y la tradición. La persona aprendió "
     "pronto las reglas de su familia.",
     ["Trata su propia casa como un proyecto a largo plazo.",
      "Puede haber madurado pronto y asumido responsabilidades familiares.",
      "Valora las tradiciones familiares, incluso las estrictas."],
     ["Sumar calidez y momentos despreocupados en casa.",
      "Revisar las reglas familiares y quedarse con las que de verdad encajan.",
      "Permitirse descansar en casa, no solo trabajar."]),
    ("Acuario en la cúspide de la casa 4 da necesidad de espacio incluso en el hogar. A la persona le gusta que "
     "cada miembro de la familia viva su propia vida.",
     ["A menudo cambia la decoración o reacomoda las cosas.",
      "Tiene en casa tecnología y aparatos que los vecinos no tienen.",
      "Se siente a gusto compartiendo casa con amigos."],
     ["Acordar con quienes viven en casa el tiempo y el espacio personal.",
      "Construir el lazo con la familia a través de intereses compartidos, no solo del deber.",
      "Tener en casa un lugar para los propios experimentos y pasatiempos."]),
    ("Piscis en la cúspide de la casa 4 hace del hogar un refugio del ruido del mundo. La persona necesita en "
     "casa silencio y suavidad.",
     ["Recuerda mucho tiempo los olores y los sonidos de la casa de su infancia.",
      "Puede vivir cerca del agua o soñar con ello.",
      "A veces le cuesta sentir dónde terminan las necesidades de la familia y empiezan las suyas."],
     ["Tener en casa un lugar para el silencio, la música o la oración.",
      "Acordar con claridad con la familia cuánta ayuda se puede dar.",
      "Notar cuándo se idealiza el pasado de la familia."]),
])

HS[5] = _hs([
    ("Aries en la cúspide de la casa 5 trae ganas de ganar, incluso en el juego. Las pasiones se encienden "
     "rápido.",
     ["Disfruta del deporte, las competencias y los juegos de ritmo rápido.",
      "Cuando se enamora, da el primer paso.",
      "Deja un pasatiempo en cuanto se vuelve rutina."],
     ["Elegir actividades con una meta clara: una carrera, una exposición, un torneo.",
      "Jugar por el juego, no solo por ganar.",
      "Darle a una actividad nueva al menos un mes antes de abandonarla."]),
    ("Tauro en la cúspide de la casa 5 liga la alegría a los sentidos del cuerpo. La persona disfruta despacio y "
     "a fondo.",
     ["Disfruta de cocinar, cuidar el jardín, modelar o coser.",
      "Cuando se enamora, primero observa largo rato y después se entrega con lealtad profunda.",
      "Puede dedicarse a un mismo pasatiempo durante años."],
     ["Reservar cada semana un tiempo para hacer cosas con las manos.",
      "No dejar el placer para «algún día»: una buena cena o un concierto también importan.",
      "Compartir lo que se hace: regalarlo, venderlo, mostrarlo."]),
    ("Géminis en la cúspide de la casa 5 hace de un juego de palabras e ideas la mejor diversión. La persona "
     "disfruta de una conversación interesante.",
     ["Hace crucigramas y le encantan los juegos de mesa y los concursos de preguntas.",
      "Cuando se enamora, escribe mensajes largos y habla mucho.",
      "Puede tener varios pasatiempos a la vez."],
     ["Escribir: un diario, poemas, textos breves.",
      "Buscar compañía para juegos y concursos.",
      "Elegir una actividad principal por temporada."]),
    ("Cáncer en la cúspide de la casa 5 liga la alegría a la cercanía. La persona crea para la gente que quiere.",
     ["Pone el corazón en preparar celebraciones para sus seres queridos.",
      "Cuando se enamora, cuida a su pareja como a la familia.",
      "Recuerda bien los juegos y las diversiones de su infancia."],
     ["Crear en casa: cocinar, hacer fotos, llevar un álbum familiar.",
      "Notar cuándo el cuidado en el amor se vuelve sobreprotección.",
      "Reservar tiempo para jugar: con los niños, si los hay, o con amigos."]),
    ("Leo en la cúspide de la casa 5 hace de la creatividad y el amor una manera de decir «aquí estoy». La "
     "persona pone todo su corazón en lo que le gusta hacer.",
     ["Canta, baila o actúa con gusto en una fiesta familiar.",
      "Cuando se enamora, hace grandes gestos y regalos bonitos.",
      "Se alegra mucho cuando alguien elogia su trabajo creativo."],
     ["Buscar un público para el trabajo creativo: un club, un escenario, un blog.",
      "Crear incluso cuando nadie mira.",
      "Dar atención a los demás con la misma generosidad con la que se desea recibirla."]),
    ("Virgo en la cúspide de la casa 5 liga el placer a la habilidad. La persona es feliz cuando algo le ha "
     "salido bien.",
     ["Pasa años puliendo la técnica de su pasatiempo.",
      "Cuando se enamora, muestra sus sentimientos con cuidados más que con palabras.",
      "Juzga con severidad su propio trabajo creativo."],
     ["Permitirse crear de forma imperfecta, por el proceso.",
      "Apuntarse a un taller de artesanía.",
      "Decir los sentimientos en voz alta en vez de mostrarlos solo con hechos."]),
    ("Libra en la cúspide de la casa 5 hace del placer una cuestión de gusto y medida. La persona elige "
     "diversiones donde todos estén a gusto.",
     ["Nota si la mesa está bien puesta y si la música va con la velada.",
      "Cuando se enamora, valora la reciprocidad y la cortesía más que una pasión tormentosa.",
      "Rara vez se divierte a solas y suele invitar a alguien."],
     ["Probar a crear a solas para escuchar el propio gusto.",
      "Expresar los propios deseos en las relaciones en vez de solo adaptarse.",
      "Ir a conciertos o exposiciones cuando falta inspiración."]),
    ("Escorpio en la cúspide de la casa 5 liga el placer al misterio y al riesgo. A la persona la atrae lo oculto "
     "o lo prohibido.",
     ["Disfruta de las novelas policiales, las películas psicológicas y los acertijos.",
      "Cuando se enamora, protege la relación de las miradas ajenas.",
      "Sabe convertir sus experiencias difíciles en arte."],
     ["Elegir un trabajo creativo que dé salida a los sentimientos fuertes: escritura, teatro, música.",
      "Hablar de los celos con la pareja antes de que crezcan.",
      "Mantener bajo control las apuestas arriesgadas."]),
    ("Sagitario en la cúspide de la casa 5 liga la alegría al descubrimiento. La persona se divierte lanzándose a "
     "algo nuevo.",
     ["Elige vacaciones con ruta: una caminata, un descenso en balsa, una ciudad nueva.",
      "Cuando se enamora, valora las aventuras compartidas más que las tardes en casa.",
      "Disfruta de enseñar a otros lo que le encanta."],
     ["Convertir una pasión en un proyecto de aprendizaje: un curso, una charla, un club.",
      "Recordar la seguridad en el deporte y en los viajes.",
      "Compartir los descubrimientos con los seres queridos."]),
    ("Capricornio en la cúspide de la casa 5 liga el placer al deber cumplido. La persona se permite divertirse "
     "cuando el trabajo está terminado.",
     ["Elige pasatiempos que con el tiempo puedan dar dinero.",
      "Cuando se enamora, no tiene prisa y deja que el tiempo ponga a prueba sus sentimientos.",
      "En la infancia pudo mostrar más seriedad que otros niños."],
     ["Poner el descanso en la agenda, como una cita.",
      "Hacer lo que se disfruta, aunque no traiga ningún beneficio.",
      "Permitirse jugar y reír sin preocupaciones."]),
    ("Acuario en la cúspide de la casa 5 liga el placer a la buena compañía y a la libertad. La persona se "
     "divierte más entre personas afines.",
     ["Le apasionan la tecnología, la ciencia o el arte digital.",
      "En el amor valora que cada quien tenga su propia vida.",
      "Organiza con facilidad juegos y fiestas para sus amigos."],
     ["Buscar un club o una comunidad en torno a los propios intereses.",
      "Hablar sin rodeos con la pareja de la necesidad de libertad.",
      "Probar el trabajo creativo en formatos nuevos, no solo en los clásicos."]),
    ("Piscis en la cúspide de la casa 5 liga el placer a sumergirse en algo más grande: la música, una película, "
     "un sentimiento. La persona pierde la noción del tiempo cuando algo la absorbe.",
     ["Puede pasar horas escuchando música o mirando el agua.",
      "Cuando se enamora, ve lo mejor de su pareja y no nota los defectos.",
      "Siente atracción por el trabajo creativo que ayuda a otros."],
     ["Tener una práctica creativa que no necesite un resultado.",
      "Dejar que el tiempo ponga a prueba los sentimientos antes de hacer grandes promesas.",
      "Poner límites a los entretenimientos que absorben: series, juegos."]),
])

HS[6] = _hs([
    ("Aries en la cúspide de la casa 6 le pide a la vida diaria movimiento y un ritmo rápido. La persona trabaja "
     "a rachas y no soporta los tiempos muertos.",
     ["Se pone con una tarea enseguida, sin larga preparación.",
      "En el trabajo se irrita pronto con los compañeros lentos.",
      "Puede cortarse o golpearse cuando va con prisa."],
     ["Alternar el trabajo intenso con pausas cortas.",
      "Calentar antes del esfuerzo físico.",
      "Dividir una tarea larga en etapas cortas con sus propios plazos."]),
    ("Tauro en la cúspide de la casa 6 liga el trabajo a la comodidad y a un ritmo estable. La persona necesita "
     "una jornada sin cambios bruscos.",
     ["Come todos los días a la misma hora y no le gusta que se la cambien.",
      "En el trabajo termina la tarea incluso cuando otros ya se rindieron.",
      "Trabaja mejor en una silla cómoda y con buena luz."],
     ["Preparar un lugar de trabajo donde el cuerpo esté a gusto.",
      "Introducir los cambios en la rutina poco a poco.",
      "Sumar movimiento al día, porque el trabajo de escritorio cansa pronto."]),
    ("Géminis en la cúspide de la casa 6 vuelve ágil la vida diaria. La persona cambia de tarea con rapidez.",
     ["Su escritorio está cubierto de listas, notas adhesivas y apuntes.",
      "Conoce todas las novedades del equipo.",
      "A menudo trabaja con textos, documentos o comunicaciones."],
     ["Agrupar las tareas parecidas para cambiar de una a otra menos veces.",
      "Hacer pausas lejos de las pantallas.",
      "Respirar despacio cuando los pensamientos se aceleran."]),
    ("Cáncer en la cúspide de la casa 6 liga la vida diaria al cuidado. La persona cuida a sus compañeros, a los "
     "animales o a la gente a su cargo como si fueran familia.",
     ["Lleva comida casera al trabajo y la comparte.",
      "Trabaja peor cuando hay tensión en el equipo.",
      "Puede tener una mascota muy apegada."],
     ["Separar los problemas del trabajo de los personales.",
      "Hacer acogedor el lugar de trabajo.",
      "Notar cómo el humor influye en el apetito y en el sueño."]),
    ("Leo en la cúspide de la casa 6 le pide dignidad al trabajo. La persona quiere sentir orgullo por lo que hace "
     "cada día.",
     ["Hace incluso las tareas rutinarias como si alguien las fuera a evaluar.",
      "Se ofende cuando su aportación pasa inadvertida.",
      "A menudo acaba liderando el equipo de manera informal."],
     ["Encontrar en el trabajo diario la parte que da alegría creativa.",
      "Contar a los superiores o a los compañeros los propios resultados.",
      "No cargar con todo solo para demostrar que se puede."]),
    ("Virgo en la cúspide de la casa 6 convierte el día en un sistema de pequeños ajustes. La persona busca sin "
     "parar maneras de hacer el trabajo más sencillo y preciso.",
     ["Hace horarios, hojas de cálculo y listas de pendientes.",
      "Lee con atención los ingredientes y las instrucciones.",
      "Asume más de lo que le pidieron."],
     ["Dejar tiempo libre en la agenda.",
      "Decidir qué nivel de precisión basta, y detenerse ahí.",
      "Llevar las preocupaciones de salud a un médico en vez de buscar síntomas en internet."]),
    ("Libra en la cúspide de la casa 6 busca un reparto justo de las obligaciones. La persona sufre cuando el "
     "trabajo se reparte de forma injusta.",
     ["Propone hacer turnos o dividir las tareas a partes iguales.",
      "Trabaja sin compañía de mala gana y a menudo busca con quién hacerlo.",
      "Los conflictos la agotan más que la carga de trabajo."],
     ["Plantear a tiempo un reparto injusto del trabajo.",
      "Tomar las decisiones de trabajo sin esperar la aprobación de todos.",
      "Alternar trabajo y descanso en la misma medida."]),
    ("Escorpio en la cúspide de la casa 6 da a la persona una tenacidad incansable en el trabajo. Llega hasta la "
     "causa de cualquier problema.",
     ["Trabaja con constancia y en silencio hasta terminar.",
      "Nota los fallos ocultos en los procesos.",
      "Puede aguantar mucho tiempo el agotamiento sin mostrarlo."],
     ["Poner límites al horario de trabajo y respetarlos.",
      "Buscar un trabajo que pida investigar, analizar o restaurar cosas.",
      "Prestar atención a las primeras señales de cansancio."]),
    ("Sagitario en la cúspide de la casa 6 convierte la vida diaria en un campo de aprendizaje. La persona "
     "siempre busca algo nuevo que aprender en el trabajo.",
     ["Disfruta de los viajes de trabajo y del trabajo en el camino.",
      "Enseña a los recién llegados aunque nadie se lo haya pedido.",
      "Puede asumir demasiado y quedarse atrás."],
     ["Anotar cada promesa para no asumir más de lo que se puede.",
      "Hacer del movimiento al aire libre parte de la rutina.",
      "Sumar al menos una tarea nueva al mes al trabajo habitual."]),
    ("Capricornio en la cúspide de la casa 6 liga la vida diaria a la responsabilidad hacia los demás. La persona "
     "no se permite fallarle a nadie.",
     ["Llega al trabajo antes y se va más tarde que los demás.",
      "Con los años llega a dominar su oficio.",
      "Ignora el cansancio hasta que el cuerpo la obliga a parar."],
     ["Hacerse revisiones médicas con regularidad, no solo cuando algo duele.",
      "Pasar algunas tareas a otros.",
      "Separar el tiempo de trabajo del tiempo personal."]),
    ("Acuario en la cúspide de la casa 6 liga la vida diaria a un equipo de iguales. La persona trabaja mejor "
     "donde puede dar su opinión.",
     ["Propone cambiar un proceso cuando ve una manera mejor.",
      "Trabaja a distancia con facilidad.",
      "Su sueño y sus comidas pueden ser irregulares."],
     ["Mantener al menos unos pocos hábitos fijos dentro de un horario cambiante.",
      "Buscar un equipo que valore las ideas nuevas.",
      "Explicar las propias propuestas de una manera que los demás puedan aceptar."]),
    ("Piscis en la cúspide de la casa 6 vuelve la vida diaria menos previsible. La persona trabaja según su "
     "estado de ánimo y no siempre se ciñe a un horario.",
     ["Puede olvidarse de comer cuando algo la absorbe.",
      "Percibe la tensión de los compañeros y la carga sobre sí.",
      "A menudo trabaja con personas que necesitan apoyo, o en el arte."],
     ["Poner recordatorios para el agua, las comidas y las pausas.",
      "Escribir un plan para el día para no dispersar la energía.",
      "Después de una jornada difícil, tener un ritual de recuperación: una ducha, silencio, un paseo."]),
])

HS[7] = _hs([
    ("Aries en la cúspide de la casa 7 hace de las relaciones el lugar donde la persona aprende a defenderse. "
     "Otra persona despierta su espíritu de lucha.",
     ["A menudo elige una pareja o un socio de carácter fuerte.",
      "Decide rápido una alianza o un trato.",
      "Compite abiertamente con sus rivales."],
     ["Acordar quién se encarga de qué en la pareja o en un proyecto común.",
      "Tomarse un día para pensar antes de firmar un contrato.",
      "Distinguir una discusión sobre el asunto de una pelea por ver quién va primero."]),
    ("Tauro en la cúspide de la casa 7 lleva a la persona hacia parejas con los pies en la tierra. Valora a quien "
     "sabe manejar lo material.",
     ["Nota cómo trata su pareja el dinero y las cosas.",
      "Tarda mucho en terminar una relación, aunque ya no le dé alegría.",
      "En los negocios regatea con calma y con insistencia."],
     ["Hablar abiertamente con la pareja de los gastos comunes.",
      "Notar cuándo la costumbre sostiene la relación más que el sentimiento.",
      "Poner por escrito los acuerdos sobre bienes."]),
    ("Géminis en la cúspide de la casa 7 hace de la pareja una alianza de dos personas curiosas. La persona siente "
     "atracción por parejas ingeniosas y de espíritu joven.",
     ["Puede tener varios socios en proyectos distintos.",
      "Habla mucho las cosas con su pareja antes de decidir.",
      "Llega a acuerdos con facilidad, pero no siempre lee la letra pequeña."],
     ["Leer los contratos completos antes de firmar.",
      "Hablar con la pareja de ideas, no solo de asuntos cotidianos.",
      "Notar cuándo la ligereza en la relación impide hablar de cosas serias."]),
    ("Cáncer en la cúspide de la casa 7 vuelve a la persona muy sensible al ánimo de su pareja. Percibe los "
     "cambios en la relación antes de que nadie los mencione.",
     ["Recuerda las fechas especiales de su pareja, sus platos favoritos y sus pequeñas costumbres.",
      "Se ofende en silencio y espera a que el otro adivine.",
      "En los negocios valora a un conocido de siempre más que unas condiciones favorables."],
     ["Poner en palabras lo que duele en vez de esperar a que la pareja lo adivine.",
      "Tener actividades y amistades propias fuera de la pareja.",
      "Verificar a los socios, aunque sean como de la familia."]),
    ("Leo en la cúspide de la casa 7 lleva a la persona hacia parejas brillantes y seguras de sí. A su lado, "
     "siente más fuerza.",
     ["Elige una pareja o un socio que llame la atención.",
      "Disfruta de que la pareja se presente junta en público.",
      "Reacciona con dureza cuando su pareja no la valora."],
     ["Elogiar a la pareja por cosas concretas.",
      "Compartir con la pareja tanto la atención como las decisiones.",
      "No competir con la pareja por ver quién importa más."]),
    ("Virgo en la cúspide de la casa 7 hace de la pareja un esfuerzo común. La persona invierte en una relación "
     "a través de las tareas de cada día.",
     ["Nota las pequeñas costumbres de su pareja, las agradables y las molestas.",
      "A menudo elige una pareja que necesita ayuda.",
      "Revisa con cuidado las condiciones de un trato."],
     ["Repartir con justicia las tareas de la casa.",
      "Notar cuándo ayudar a la pareja se vuelve corregirla.",
      "Decirle a la pareja lo que gusta de ella, no solo lo que debería cambiar."]),
    ("Libra en la cúspide de la casa 7 hace de las relaciones la escuela principal de la persona. A través de la "
     "pareja se ve con más claridad.",
     ["Rara vez pasa mucho tiempo sin pareja: las relaciones le llegan con facilidad.",
      "Sabe negociar de modo que ambas partes queden satisfechas.",
      "Puede dejar demasiadas decisiones en manos de su pareja."],
     ["Sostener la propia opinión, aunque la pareja piense distinto.",
      "Comprobar si un trato es de verdad equilibrado para ambas partes.",
      "Tener actividades propias que no dependan de la pareja."]),
    ("Escorpio en la cúspide de la casa 7 le pide a la pareja todo o nada. La persona elige pocas parejas, pero "
     "cada unión deja en ella una huella marcada.",
     ["Percibe enseguida la falta de sinceridad en su pareja, incluso cuando nada se dice.",
      "En un trato verifica mucho tiempo a la otra parte y después cumple lo acordado hasta el final.",
      "Las rupturas le cuestan: o perdona del todo o se va para siempre."],
     ["Decir en voz alta los celos y las sospechas antes de que se vuelvan un veredicto.",
      "Acordar con la pareja los límites: qué considera traición cada quien y qué no.",
      "En las alianzas de negocios, poner las condiciones por escrito: así la vigilancia no consume la energía."]),
    ("Sagitario en la cúspide de la casa 7 hace de la pareja un viaje compartido. La persona necesita una pareja "
     "con quien crecer.",
     ["Elige una pareja que pueda enseñarle algo.",
      "En las relaciones habla sin rodeos, a veces demasiado.",
      "Cierra tratos con facilidad con socios de otros países."],
     ["Compartir con la pareja una meta o un sueño.",
      "Hablar con franqueza, pero con suavidad.",
      "Pedir a un especialista que revise las condiciones de los tratos en el extranjero."]),
    ("Capricornio en la cúspide de la casa 7 liga las relaciones al deber y al estatus. La persona trata una unión "
     "como un proyecto serio.",
     ["A menudo elige una pareja mayor o con más experiencia.",
      "Rara vez muestra sus sentimientos en público, pero siempre está cuando hay trabajo que hacer.",
      "Redacta los contratos con cuidado y los cumple."],
     ["Hablar con la pareja de sentimientos, no solo de planes.",
      "No cargar con toda la responsabilidad de la pareja.",
      "Celebrar los logros compartidos."]),
    ("Acuario en la cúspide de la casa 7 lleva a la persona hacia parejas independientes y poco comunes. Le "
     "interesa la gente que no se parece a nadie.",
     ["Puede construir una relación a distancia o con un horario poco habitual.",
      "Acuerda con su pareja reglas que otras parejas no tienen.",
      "Colabora con facilidad con especialistas de otros campos."],
     ["Hablar con honestidad de lo que se espera de la relación.",
      "No confundir la independencia con la frialdad.",
      "Buscar socios para proyectos en comunidades de intereses comunes."]),
    ("Piscis en la cúspide de la casa 7 da a la persona mucha compasión hacia su pareja. Puede renunciar "
     "a mucho por la unión.",
     ["A menudo elige una pareja a la que quiere rescatar.",
      "Percibe el ánimo de su pareja a distancia.",
      "En los negocios puede confiar más de lo debido."],
     ["Contrastar las promesas de la pareja o de los socios con los hechos.",
      "Recordar las propias necesidades en la relación.",
      "Contar con un abogado o un asesor para los tratos serios."]),
])

HS[8] = _hs([
    ("Aries en la cúspide de la casa 8 da valentía allí donde otros tienen miedo: deudas, pérdidas, intimidad. La "
     "persona va directo hacia lo difícil.",
     ["Decide rápido prestar dinero o pedir un préstamo.",
      "En la intimidad vive la pasión con impaciencia.",
      "Se enoja cuando una decisión depende de otros."],
     ["No firmar compromisos económicos con prisa.",
      "Convertir el enojo en acción: un plan, movimiento, una conversación.",
      "Hablar del dinero común de forma breve y honesta."]),
    ("Tauro en la cúspide de la casa 8 liga lo compartido al sentido de propiedad. A la persona le importa saber "
     "qué es suyo y qué es de otros.",
     ["Guarda las cosas heredadas y se toma su tiempo para decidir qué hacer con ellas.",
      "En la intimidad valora el contacto y la simple cercanía.",
      "Pide préstamos de mala gana y procura pagarlos pronto."],
     ["Tener acuerdos por escrito sobre los bienes comunes.",
      "Soltar poco a poco las cosas que traen recuerdos dolorosos.",
      "En una crisis, sostener el cuerpo: sueño, comida, silencio."]),
    ("Géminis en la cúspide de la casa 8 trae curiosidad y agilidad al terreno de las crisis, el dinero común y "
     "la intimidad. La persona se acerca a lo difícil con preguntas, no con silencio.",
     ["Antes de confiar reúne información: pregunta, lee, compara.",
      "Con el dinero común y los acuerdos, lo que la salva son los mensajes, las notas y los contratos por "
      "escrito.",
      "Siente más calma cuando puede poner un miedo en palabras en vez de cargarlo por dentro."],
     ["Anotar los acuerdos sobre el dinero común y releerlos una vez al año.",
      "Compartir lo difícil con alguien de confianza en vez de guardarlo todo en la cabeza.",
      "Buscar explicaciones: un libro o una conversación con un especialista a menudo quitan la mitad de la "
      "ansiedad."]),
    ("Cáncer en la cúspide de la casa 8 hace de la intimidad una cuestión de seguridad. La persona solo se abre "
     "cuando tiene la certeza de que no le harán daño.",
     ["Guarda mucho tiempo las cosas de familiares que ya no están.",
      "Puede recibir una herencia o ayuda de la familia.",
      "En una crisis busca protección entre paredes conocidas."],
     ["Permitirse el duelo durante el tiempo que haga falta.",
      "Hablar con antelación de los asuntos económicos de la familia.",
      "Tener a alguien a quien llamar en un momento difícil."]),
    ("Leo en la cúspide de la casa 8 liga la intimidad a la dignidad. La persona se abre cuando se siente "
     "valorada.",
     ["Pedir dinero prestado le cuesta porque hiere su orgullo.",
      "En la intimidad da con generosidad y con ardor.",
      "Esconde el dolor detrás de una apariencia segura."],
     ["Dejar que los seres queridos vean también el cansancio.",
      "Repartir el dinero común con transparencia.",
      "Ver la ayuda de otros como una señal de confianza."]),
    ("Virgo en la cúspide de la casa 8 da a la persona cuidado con el dinero común y las deudas. Lleva una "
     "cuenta exacta de quién le debe a quién.",
     ["Registra los gastos comunes y los préstamos.",
      "En la intimidad primero observa largo rato y puede mostrar timidez.",
      "Puede ayudar a otros con impuestos, seguros o trámites."],
     ["No cargar con toda la contabilidad común.",
      "Contar la ansiedad a los seres queridos en vez de solo hacer cuentas.",
      "Tener un plan de acción para las sorpresas económicas."]),
    ("Libra en la cúspide de la casa 8 busca justicia en lo que se comparte. La persona sufre cuando lo común es "
     "desigual.",
     ["Propone dividir los gastos a partes iguales.",
      "En la intimidad valora la ternura y la belleza.",
      "Sopesa mucho tiempo si asumir obligaciones compartidas."],
     ["Hablar del dinero común con regularidad, no solo en una crisis.",
      "Decidir qué es justo para uno, no solo qué le conviene al otro.",
      "Buscar un mediador si no se logra llegar a un acuerdo."]),
    ("Escorpio en la cúspide de la casa 8 da hondura a todo lo que tiene que ver con las crisis, la intimidad y "
     "el dinero común. La persona no se conforma con la superficie y llega al fondo de todo lo oculto.",
     ["Siente atracción por la psicología, la medicina o la investigación.",
      "En la intimidad espera una entrega completa.",
      "Mantiene bajo control el dinero y los acuerdos comunes."],
     ["Compartir el control de lo común con personas de confianza.",
      "Acudir a un terapeuta en épocas de grandes cambios.",
      "Elegir un trabajo a fondo donde la propia perspicacia sea útil."]),
    ("Sagitario en la cúspide de la casa 8 liga los recursos comunes a la confianza y la generosidad. La persona "
     "comparte con facilidad y acepta con facilidad.",
     ["Puede recibir ayuda de familiares u organizaciones en el extranjero.",
      "En la intimidad se muestra con apertura y franqueza.",
      "A veces juzga los préstamos y las deudas con demasiado optimismo."],
     ["Calcular las deudas con realismo.",
      "Leer sobre lo que asusta: eso hace más pequeño el miedo.",
      "Hablar del dinero común con cifras concretas."]),
    ("Capricornio en la cúspide de la casa 8 da a la persona cautela en todo lo que pide confianza. Se abre "
     "despacio y pone a prueba a los demás.",
     ["Puede responder por una herencia, por bienes de la familia o por dinero ajeno.",
      "En la intimidad guarda la reserva, aunque siente con hondura.",
      "Lleva dentro mucho tiempo las pérdidas antiguas."],
     ["Permitirse el duelo, no solo aguantar.",
      "Tener en orden los documentos de propiedad.",
      "Contar los propios miedos a los seres queridos."]),
    ("Acuario en la cúspide de la casa 8 da una mirada distante sobre lo difícil. La persona mira una crisis como "
     "un problema que resolver.",
     ["Le interesan las formas poco comunes de compartir recursos.",
      "En la intimidad necesita libertad y amistad.",
      "Habla de la muerte y de la pérdida con calma, sin tabúes."],
     ["Notar los sentimientos, no solo analizarlos.",
      "Buscar apoyo en comunidades de personas con experiencias parecidas.",
      "Pedir a un especialista que revise los esquemas financieros nuevos."]),
    ("Piscis en la cúspide de la casa 8 desdibuja los límites en lo compartido. La persona se funde con facilidad "
     "con su pareja y con sus problemas.",
     ["Puede no saber exactamente cuánto dinero hay en el presupuesto común.",
      "Siente el dolor ajeno como propio.",
      "En épocas de pérdida siente atracción por las prácticas espirituales."],
     ["Tener una cuenta propia, incluso dentro de una relación.",
      "Recuperarse a solas después de las conversaciones difíciles.",
      "Pedir ayuda a un profesional cuando el dolor no pasa."]),
])

HS[9] = _hs([
    ("Aries en la cúspide de la casa 9 vuelve activa la búsqueda de sentido. La persona aprende lanzándose de "
     "cabeza a lo nuevo.",
     ["Sale de viaje pocos días después de decidirlo.",
      "Discute con pasión sobre fe y política.",
      "Deja pronto un curso si el profesor va demasiado lento."],
     ["Escuchar los argumentos ajenos hasta el final.",
      "Elegir un aprendizaje con práctica y competencia.",
      "Planificar los viajes, al menos un poco."]),
    ("Tauro en la cúspide de la casa 9 busca una filosofía que se pueda vivir. La persona confía en lo que ha "
     "comprobado por sí misma.",
     ["Viaja sin prisa y le gusta quedarse en un mismo lugar.",
      "Le interesan la cocina, la naturaleza y la artesanía de otros países.",
      "Cambia de ideas despacio."],
     ["Elegir viajes donde se pueda vivir un lugar, no solo verlo.",
      "Aprender de un maestro, no solo de los libros.",
      "Comprobar de vez en cuando si las propias convicciones siguen siendo propias."]),
    ("Géminis en la cúspide de la casa 9 hace de la visión del mundo un diálogo. La persona forma sus ideas "
     "conversando y debatiendo.",
     ["Viaja a menudo y rara vez se queda mucho en un mismo sitio.",
      "Puede tener varios títulos, o varios sin terminar.",
      "Escribe o traduce."],
     ["Terminar unos estudios hasta el diploma o el certificado.",
      "Anotar las impresiones de los viajes.",
      "Elegir un tema para estudiarlo a fondo."]),
    ("Cáncer en la cúspide de la casa 9 convierte la búsqueda de sentido en la búsqueda de un hogar. La persona "
     "se siente segura en una fe que da calidez.",
     ["Prefiere viajar con sus seres queridos antes que sin compañía.",
      "Puede vivir en el extranjero y extrañar su tierra.",
      "Aprende mejor de gente en quien confía como en la familia."],
     ["Llevar en los viajes cosas que ayuden a sentirse en casa.",
      "Elegir maestros con quienes uno se sienta a salvo.",
      "Compartir lo que se sabe con los más jóvenes de la familia."]),
    ("Leo en la cúspide de la casa 9 hace de las convicciones parte de la dignidad de la persona. Defiende sus "
     "ideas con pasión y como algo personal.",
     ["Elige viajes llenos de experiencias: festivales, teatros, palacios.",
      "Habla de su fe o su filosofía con fervor.",
      "Elige maestros a quienes pueda admirar."],
     ["Escuchar a quien piensa distinto sin intentar convencerlo.",
      "Escribir, hablar o enseñar sobre aquello en lo que se cree.",
      "Recordar que la duda no es una humillación."]),
    ("Virgo en la cúspide de la casa 9 pone a prueba en la práctica cada gran idea. La persona confía en los "
     "hechos, no en las promesas.",
     ["Hace un plan detallado para cada viaje.",
      "Lee los libros con un lápiz en la mano, tomando notas.",
      "Mira con ojo crítico a los maestros y gurús ruidosos."],
     ["Dejar en un viaje un día sin planes.",
      "Compartir lo que se sabe con quien lo necesita.",
      "Elegir un aprendizaje con aplicación concreta."]),
    ("Libra en la cúspide de la casa 9 busca equilibrio en la visión del mundo. La persona escucha distintos "
     "puntos de vista antes de elegir el suyo.",
     ["Viaja por los museos, la arquitectura y las ciudades bonitas.",
      "Puede estudiar derecho, diplomacia o arte.",
      "Evita las discusiones acaloradas sobre la fe."],
     ["Poner en palabras la propia postura, aunque no guste a todos.",
      "Pasar tiempo en lugares donde el arte inspira.",
      "Leer distintos puntos de vista sobre una misma pregunta."]),
    ("Escorpio en la cúspide de la casa 9 vuelve apasionada la búsqueda de sentido. La persona no se conforma con "
     "las respuestas de manual.",
     ["Siente atracción por la psicología, la historia de las religiones o las enseñanzas esotéricas.",
      "Viaja a lugares con una historia difícil o misteriosa.",
      "Hace a los maestros preguntas incómodas."],
     ["Verificar las fuentes, sobre todo en los temas que fascinan.",
      "Elegir un aprendizaje que vaya a fondo.",
      "Notar cuándo las convicciones se vuelven demasiado rígidas."]),
    ("Sagitario en la cúspide de la casa 9 hace de los viajes, el estudio y la búsqueda de sentido una necesidad "
     "constante. La persona amplía sin parar sus horizontes: con conocimientos, viajes y personas nuevas.",
     ["Planea el próximo viaje en cuanto vuelve del anterior.",
      "Puede enseñar, publicar libros o trabajar con gente del extranjero.",
      "Convence con facilidad a los demás de que tiene razón."],
     ["Convertir las ideas en pasos concretos.",
      "Respetar los puntos de vista distintos del propio.",
      "Compartir lo que se sabe en charlas, escritos o mentorías."]),
    ("Capricornio en la cúspide de la casa 9 liga la visión del mundo a la tradición y la autoridad. La persona "
     "confía en el conocimiento probado durante siglos.",
     ["Elige una formación que dé estatus y una profesión.",
      "Viaja más a menudo por trabajo que por placer.",
      "Estudia mucho tiempo y solo tarde empieza a enseñar a otros."],
     ["Viajar también sin un propósito concreto.",
      "Permitirse cuestionar a las autoridades.",
      "Fijar metas de estudio a varios años."]),
    ("Acuario en la cúspide de la casa 9 hace de la visión del mundo un invento propio. La persona arma sus "
     "convicciones a partir de muchas fuentes.",
     ["Aprende en línea y en comunidades de personas afines.",
      "Viaja por rutas poco habituales.",
      "Puede cambiar de ideas de golpe tras un descubrimiento nuevo."],
     ["Encontrar personas afines con quienes hablar de ideas.",
      "Contrastar las teorías nuevas con los hechos.",
      "Compartir lo que se sabe abiertamente."]),
    ("Piscis en la cúspide de la casa 9 hace de la búsqueda de sentido un camino de compasión. La persona siente "
     "la verdad con el corazón antes de poder explicarla.",
     ["Viaja al mar, a lugares sagrados o adonde haya silencio.",
      "Puede sentir atracción por varias enseñanzas a la vez.",
      "Confía con facilidad en los maestros y a veces se decepciona."],
     ["Juzgar a los maestros por sus actos.",
      "Anotar las ideas y las intuiciones que llegan de repente.",
      "Elegir viajes que restauren."]),
])

HS[10] = _hs([
    ("Aries en la cúspide de la casa 10 hace de la carrera un campo de acción. A la persona se la nota cuando "
     "pone algo en marcha o acude al rescate.",
     ["Cambia rápido de trabajo en cuanto se aburre.",
      "Reacciona con dureza ante una injusticia de un superior.",
      "Asume con gusto direcciones y proyectos nuevos."],
     ["Elegir un trabajo con desafíos y resultados rápidos.",
      "Cumplir la palabra dada a los superiores, aunque den ganas de discutir.",
      "Construir la reputación con constancia, no solo a rachas."]),
    ("Tauro en la cúspide de la casa 10 liga la vocación a resultados tangibles. La persona quiere ver lo que ha "
     "hecho.",
     ["Elige profesiones ligadas a las finanzas, la belleza, la comida o la tierra.",
      "Se queda mucho tiempo en un mismo trabajo.",
      "Rara vez tiene prisa por un ascenso."],
     ["Desarrollar la habilidad por la que se es conocido.",
      "Probar una dirección nueva cuando la anterior ya no da alegría.",
      "Exigir un pago justo por el propio trabajo."]),
    ("Géminis en la cúspide de la casa 10 hace que la reputación de la persona dependa de lo que se dice de ella. "
     "Se la conoce como alguien que lo sabe todo y sabe explicarlo.",
     ["A menudo cambia de puesto o de rumbo profesional.",
      "Trabaja con la escritura, los medios, las ventas o la enseñanza.",
      "Establece con facilidad contactos con la dirección."],
     ["Tener un tema profesional principal.",
      "Mantener un portafolio o una página profesional.",
      "Mantenerse al margen de los chismes del trabajo."]),
    ("Cáncer en la cúspide de la casa 10 liga el papel público a la familia. La persona lleva a su carrera lo que "
     "aprendió en casa.",
     ["Puede continuar el negocio de sus padres o de su familia.",
      "Trata a su equipo como a los suyos.",
      "Es vulnerable a la crítica de un superior."],
     ["Separar la evaluación del propio trabajo de la evaluación de uno mismo.",
      "Elegir un trabajo donde se valore el cuidado.",
      "Construir una reputación en vez de solo complacer a los superiores."]),
    ("Leo en la cúspide de la casa 10 hace de la reputación una cuestión de honor. La persona quiere que su "
     "nombre sea sinónimo de calidad.",
     ["Elige una profesión donde pueda estar a la vista: el escenario, la dirección, la enseñanza.",
      "Le cuesta trabajar bajo un jefe al que no respeta.",
      "Se entrega por entero al trabajo y espera que se la valore en consecuencia."],
     ["Ver la aportación de los compañeros y decirlo.",
      "Elegir proyectos que den orgullo.",
      "Tomar la crítica como información."]),
    ("Virgo en la cúspide de la casa 10 hace de la reputación una cuestión de trabajo diario. A la persona se la "
     "respeta por una precisión en la que otros pueden confiar.",
     ["Elige profesiones ligadas a la salud, el análisis, la edición o el servicio.",
      "A menudo se vuelve un apoyo o un especialista imprescindible.",
      "Durante mucho tiempo siente que todavía no es su momento para un puesto de dirección."],
     ["Proponerse para un ascenso sin esperar a sentirse perfectamente a punto.",
      "Pasar los detalles a otros para ver el conjunto.",
      "Notar los propios logros profesionales y nombrarlos en voz alta."]),
    ("Libra en la cúspide de la casa 10 liga la reputación al tacto y al gusto. A la persona se la conoce por su "
     "trato agradable y justo.",
     ["Elige profesiones en el arte, el diseño, el derecho o la negociación.",
      "Sabe ganarse a superiores y clientes.",
      "Duda cuando hay que tomar una decisión impopular."],
     ["Tomar decisiones profesionales aunque alguien vaya a quedar descontento.",
      "Tratar el propio estilo y la apariencia como parte de la profesión.",
      "Buscar mentores y socios."]),
    ("Escorpio en la cúspide de la casa 10 da a la persona una mirada de estratega en su carrera. No muestra todas "
     "sus cartas y avanza hacia la meta con insistencia.",
     ["Puede trabajar en medicina, finanzas, psicología o investigación.",
      "Se prepara mucho tiempo en silencio y después da un paso repentino.",
      "Guarda en secreto sus planes profesionales."],
     ["Construir la confianza con los compañeros a través de la apertura.",
      "Elegir un trabajo que pida profundidad.",
      "Soltar un puesto cuando ya ha cumplido su ciclo."]),
    ("Sagitario en la cúspide de la casa 10 convierte la vocación en una misión. La persona quiere que su trabajo "
     "cambie algo en el mundo.",
     ["Elige una profesión donde pueda enseñar o defender una idea.",
      "Se fija metas ambiciosas y a veces sobrestima lo que puede hacer.",
      "Valora mucho la libertad en el trabajo."],
     ["Dividir las grandes metas en pasos reales.",
      "Buscar un superior que respete la independencia.",
      "Describir la propia meta con palabras sencillas."]),
    ("Capricornio en la cúspide de la casa 10 da a la carrera y a la reputación paciencia y una mirada a años "
     "vista. La vocación de la persona se construye paso a paso, y su reputación descansa en lo hecho, no en "
     "promesas.",
     ["Piensa pronto en una profesión y elige un camino donde se vean los peldaños de la escalera.",
      "A menudo se le pide responsabilidad incluso antes de tener un puesto.",
      "Confía en la autoridad ganada con la experiencia y quiere que se la juzgue por resultados."],
     ["Fijar metas a varios años y dividirlas en etapas.",
      "Celebrar cada etapa cumplida, no solo la cima.",
      "Preguntarse de vez en cuando si esta sigue siendo la propia meta o solo un deber."]),
    ("Acuario en la cúspide de la casa 10 liga la vocación al beneficio de la comunidad. A la persona le importa "
     "que su trabajo sirva a la gente, no solo al jefe.",
     ["Trabaja en tecnología, ciencia u organizaciones civiles.",
      "Se somete de mala gana a la jerarquía.",
      "Puede cambiar de profesión varias veces en la vida."],
     ["Buscar un trabajo con un equipo de personas afines.",
      "Explicar las propias ideas en un lenguaje que los superiores entiendan.",
      "Mantener una base estable mientras se prueba lo nuevo."]),
    ("Piscis en la cúspide de la casa 10 desdibuja la imagen pública de la persona. Los demás a menudo ven en "
     "ella lo que quieren ver.",
     ["Tarda mucho en encontrar su profesión.",
      "Puede trabajar en cine, música, medicina o beneficencia.",
      "Se deja llevar con facilidad por lo que otros esperan de su carrera."],
     ["Escribir qué significa el éxito para uno.",
      "Tener un mentor profesional.",
      "Acordar con claridad las condiciones del trabajo."]),
])

HS[11] = _hs([
    ("Aries en la cúspide de la casa 11 hace de la persona quien pone en marcha a sus amigos. Propone un plan "
     "antes que nadie.",
     ["Hace amigos rápido a través del deporte y los proyectos comunes.",
      "Puede pelearse con un amigo y reconciliarse al día siguiente.",
      "Se fija metas audaces para el futuro."],
     ["Dar a los amigos el derecho a tomar sus propias decisiones.",
      "Anotar los sueños y el primer paso hacia cada uno.",
      "Buscar un equipo para los grandes planes."]),
    ("Tauro en la cúspide de la casa 11 liga la amistad a los placeres compartidos. La persona se une a sus "
     "amigos a través de la comida, la naturaleza y la música.",
     ["Invita a sus amigos a cenar en casa o a pasar el día en el campo.",
      "Sueña con cosas concretas: una casa, un terreno, prosperidad.",
      "Tarda mucho en dejar entrar a gente nueva en su círculo."],
     ["Abrirse a nuevos conocidos al menos una vez por temporada.",
      "Convertir un sueño en un plan con una cantidad y una fecha.",
      "Mantener vivas las amistades antiguas con encuentros regulares."]),
    ("Géminis en la cúspide de la casa 11 hace de la amistad un intercambio de noticias e ideas. La persona sabe "
     "quién puede hacer qué y conecta a la gente.",
     ["Está en muchos chats y grupos.",
      "Presenta a sus amigos entre sí.",
      "Tiene varios sueños y los cambia con el tiempo."],
     ["Reservar tiempo para conversaciones profundas con los amigos cercanos.",
      "Elegir un sueño para hacerlo realidad este año.",
      "Usar los propios contactos para ayudar a otros."]),
    ("Cáncer en la cúspide de la casa 11 liga el futuro a la seguridad de los seres queridos. La persona sueña "
     "con la paz de quienes quiere.",
     ["Recuerda los cumpleaños de sus amigos y felicita a cada uno.",
      "Le cuesta cuando un viejo círculo de amigos se dispersa.",
      "Sueña con una casa propia y una vida tranquila."],
     ["Dejar que los amigos también cuiden de uno.",
      "Fijar metas para uno mismo, no solo para la familia.",
      "Buscar una comunidad donde sentir pertenencia."]),
    ("Leo en la cúspide de la casa 11 liga los sueños a la creatividad. La persona quiere lograr algo de lo que "
     "sentir orgullo.",
     ["Organiza celebraciones y fiestas para sus amigos.",
      "Tiene amistad con gente creativa y conocida.",
      "Se ofende cuando sus amigos no notan sus esfuerzos."],
     ["Celebrar los éxitos de los amigos como los propios.",
      "Tener un sueño creativo y dar un paso hacia él cada mes.",
      "Buscar una comunidad donde poder actuar o mostrar el propio trabajo."]),
    ("Virgo en la cúspide de la casa 11 hace del futuro una cuestión de planificación. La persona sueña con "
     "realismo.",
     ["Lleva una lista de metas para el año y la revisa.",
      "A menudo hace voluntariado o ayuda a organizaciones.",
      "Mira a sus amigos con ojo crítico, incluso mientras los ayuda."],
     ["Soñar a veces sin un plan, al menos un poco.",
      "Aceptar a los amigos con sus defectos.",
      "Encontrar una comunidad donde se valore la propia ayuda."]),
    ("Libra en la cúspide de la casa 11 liga los sueños a la pareja y a la colaboración. La persona quiere "
     "construir el futuro junto con alguien.",
     ["Tiene amistad con gente del arte y de buen gusto.",
      "Reconcilia a los amigos que se han peleado.",
      "Rara vez entra en una comunidad nueva sin compañía: lleva a un amigo."],
     ["Tener un sueño que sea solo de uno.",
      "No asumir el papel de pacificador en cada pelea.",
      "Buscar comunidades que reúnan a los amantes del arte."]),
    ("Escorpio en la cúspide de la casa 11 vuelve los sueños de la persona secretos y poderosos. Calla lo que más "
     "le importa hasta lograrlo.",
     ["Puede tener amigos unidos por una experiencia difícil compartida.",
      "Percibe qué amigos no son sinceros.",
      "Puede romper una amistad de golpe tras una traición."],
     ["Compartir los sueños al menos con un amigo.",
      "Dar a los amigos una segunda oportunidad si el error no es grave.",
      "Buscar un grupo de apoyo en los momentos difíciles."]),
    ("Sagitario en la cúspide de la casa 11 vuelve los sueños de la persona grandes y luminosos. Cree que el "
     "futuro será mejor.",
     ["Sueña con viajar, estudiar o vivir en el extranjero.",
      "Acerca a sus amigos a ideas y libros nuevos.",
      "Hace a sus amigos con facilidad promesas difíciles de cumplir."],
     ["Contrastar los sueños con la realidad: ¿qué haría falta para cumplirlos?",
      "Cumplir las promesas hechas a los amigos.",
      "Buscar comunidades que reúnan a gente de distintos países."]),
    ("Capricornio en la cúspide de la casa 11 convierte los sueños de la persona en metas con un plan. Sueña con "
     "lo que se puede construir.",
     ["Se fija metas a cinco y diez años.",
      "A menudo pertenece a comunidades y asociaciones profesionales.",
      "Rara vez pide ayuda a sus amigos."],
     ["Pasar tiempo con los amigos también sin ningún fin útil.",
      "Dividir las grandes metas en pasos y celebrar cada uno.",
      "Compartir con los amigos las dificultades, no solo los éxitos."]),
    ("Acuario en la cúspide de la casa 11 pone la amistad y las comunidades en el centro de los planes de futuro. "
     "La persona sueña con un mundo donde todos sean iguales y libres.",
     ["Puede organizar una comunidad o una iniciativa ciudadana.",
      "Tiene amigos de todas las edades y orígenes.",
      "Le resulta más fácil hablar con un grupo que a solas con alguien."],
     ["Tener unos pocos amigos cercanos, no solo un círculo amplio.",
      "Convertir los ideales en acciones concretas.",
      "Aceptar que no todos comparten las propias ideas."]),
    ("Piscis en la cúspide de la casa 11 vuelve los sueños de la persona luminosos y un poco de otro mundo. Sueña "
     "con que el mundo se vuelva más amable.",
     ["A menudo tiene amistad con personas que necesitan apoyo.",
      "Puede pertenecer a comunidades benéficas o espirituales.",
      "Se aferra mucho tiempo a un sueño, incluso cuando ya ha cambiado."],
     ["Comprobar si el sueño sigue siendo propio.",
      "Poner límites a la ayuda a los amigos.",
      "Elegir comunidades donde también se reciba apoyo."]),
])

HS[12] = _hs([
    ("Aries en la cúspide de la casa 12 liga el mundo interior de la persona a una valentía oculta. La fuerza "
     "aparece justo cuando nadie mira.",
     ["Actúa con decisión en una crisis, aunque en los días comunes se muestre con reserva.",
      "Puede enojarse más consigo que con los demás.",
      "Ayuda a otros en silencio, sin alardes."],
     ["Decir en voz alta los propios deseos.",
      "Notar cuándo el enojo se vuelve hacia dentro.",
      "Anotar lo que provoca enojo para entender la causa."]),
    ("Tauro en la cúspide de la casa 12 liga lo oculto a lo material. La persona puede esconder la ansiedad por el "
     "dinero o los bienes.",
     ["Tiene ahorros que poca gente conoce.",
      "Encuentra consuelo en la música, el canto o el jardín.",
      "Le cuesta soltar las cosas, incluso las que no necesita."],
     ["Hablar de los miedos económicos con alguien de confianza.",
      "Tener prácticas corporales que calmen: un masaje, un baño caliente.",
      "Revisar las pertenencias poco a poco."]),
    ("Géminis en la cúspide de la casa 12 vuelve vivo el diálogo interior de la persona. Habla consigo más a "
     "menudo que con los demás.",
     ["Tarda mucho en dormirse porque los pensamientos no se detienen.",
      "Puede tener sueños llenos de conversaciones y viajes.",
      "Le resulta más fácil escribir sobre los sentimientos que hablar de ellos."],
     ["Leer un libro en papel antes de dormir en vez de las noticias.",
      "Salir a caminar sin el teléfono.",
      "Hablar con un terapeuta de lo que cuesta decir a los seres queridos."]),
    ("Cáncer en la cúspide de la casa 12 da a la persona un cuidado silencioso por los demás. Cuida de otros "
     "casi sin que se note.",
     ["Esconde su propia vulnerabilidad detrás del cuidado de otros.",
      "Puede pasar mucho tiempo soñando con el pasado.",
      "Llora a solas y se contiene delante de la gente."],
     ["Compartir los sentimientos con alguien de confianza.",
      "Tener en casa un ritual de descanso.",
      "Notar cuándo los recuerdos impiden vivir el presente."]),
    ("Leo en la cúspide de la casa 12 liga el mundo interior a una generosidad oculta. La persona es generosa "
     "allí donde nadie da las gracias.",
     ["Ayuda de forma anónima y no se lo cuenta a nadie.",
      "Le da timidez mostrar aquello en lo que de verdad destaca.",
      "Encuentra alegría en actividades solitarias: leer, dibujar, la música."],
     ["Mostrar el propio trabajo creativo al menos a una persona.",
      "Reconocerse lo hecho, aunque nadie lo haya visto.",
      "Descansar en lugares con mucha luz y calidez."]),
    ("Virgo en la cúspide de la casa 12 da a la persona una manera silenciosa de ayudar. Sirve a los demás sin "
     "alardes.",
     ["Trabaja o colabora en hospitales, refugios u otras instituciones cerradas.",
      "Se critica en silencio más de lo que critica a otros en voz alta.",
      "Puede no notar cuándo se está agotando."],
     ["Notar la voz crítica interior y responderle con más suavidad.",
      "Tener un horario para el descanso, no solo para el trabajo.",
      "Elegir una manera de servir que no se lleve todas las fuerzas."]),
    ("Libra en la cúspide de la casa 12 liga lo oculto a las relaciones. La persona puede tener afectos secretos "
     "o conflictos sin resolver.",
     ["Evita las discusiones abiertas y las vive por dentro.",
      "A veces da en las relaciones más de lo que muestra.",
      "Sueña con la relación perfecta."],
     ["Expresar el descontento a tiempo.",
      "Ocuparse de los conflictos pendientes en vez de aplazarlos.",
      "Tener una fuente propia de calma fuera de las relaciones."]),
    ("Escorpio en la cúspide de la casa 12 hace de lo oculto una fuente de fuerza. La persona siente con hondura "
     "aquello que calla.",
     ["Lleva dentro mucho tiempo los rencores y los secretos.",
      "Percibe el peligro antes que los demás.",
      "Puede tener sueños que reflejan sus cambios interiores."],
     ["Soltar los rencores antiguos escribiendo o conversando.",
      "Confiar en la sensación de peligro, pero comprobarla.",
      "Tener un lugar donde estar a solas."]),
    ("Sagitario en la cúspide de la casa 12 da un optimismo interior. Incluso en los tiempos difíciles la persona "
     "encuentra esperanza.",
     ["Viaja para estar a solas y pensar.",
      "Siente que algo más grande la protege.",
      "Puede tener creencias de las que habla a poca gente."],
     ["Compartir las propias ideas con personas de confianza.",
      "Tener una práctica que dé sentido: lectura, reflexión, naturaleza.",
      "No confiar en la esperanza allí donde hacen falta decisiones."]),
    ("Capricornio en la cúspide de la casa 12 liga el mundo interior a la voz severa del deber. La persona es más "
     "dura consigo de lo que muestra.",
     ["Trabaja en sí sin compañía, sin testigos.",
      "Puede cargar con un viejo sentimiento de culpa.",
      "Ayuda a instituciones y personas en silencio y a largo plazo."],
     ["Perdonarse los errores.",
      "Pedir ayuda cuando la carga pesa.",
      "Tener tiempo sin ninguna obligación."]),
    ("Acuario en la cúspide de la casa 12 da a la persona una rebeldía silenciosa. Discrepa por dentro, pero rara "
     "vez lo muestra.",
     ["Tiene ideas que no comparte hasta que están maduras.",
      "Puede ayudar a comunidades de forma anónima.",
      "Se siente un poco aparte incluso entre amigos."],
     ["Compartir las ideas con personas afines.",
      "Tener una comunidad donde ser uno mismo.",
      "Expresar el desacuerdo cuando importa."]),
    ("Piscis en la cúspide de la casa 12 da mucha importancia a los sueños, el dormir y el silencio. La persona "
     "se vuelve hacia dentro con facilidad.",
     ["Tiene sueños vívidos y a veces los recuerda durante años.",
      "Puede trabajar donde se ayuda a quienes sufren.",
      "Necesita dormir mucho y mucho silencio."],
     ["Poner límites a la ayuda a otros.",
      "Tener una práctica creativa para las imágenes que llegan desde dentro.",
      "Volver al cuerpo: caminar, el agua, la respiración."]),
])
