"""Páginas de puntos de la carta en español: nodos, ángulos, Quirón, Lilith (seo_library; українською —
texts_library_points.py). 26.12.2026. Факти — ті самі, що звірено для української й англійської (нових не додано).
Сторінка будується лише для точки, написаної тут; ORDER — їхній перелік.
"""

FRAGMENT_TABLES = ["POINTS"]

GROUP = "Puntos de la carta"
GROUP_LEAD = ("Los nodos lunares, los ángulos de la carta, Quirón y Lilith. No son planetas, pero en la carta muestran "
              "algo importante: la dirección del crecimiento, la primera impresión, las relaciones, la vocación, un "
              "punto sensible.")
ANCHOR = "puntos"
DIR = "puntos"
TITLE = "{name}: historia, mito y significado en la carta"
DESC_TAIL = "Historia, mito, datos curiosos y significado en la carta natal."
KEYWORDS = "Se relaciona con"
SOURCES = "Fuentes"
SOURCES_NOTE = ("Los datos sobre el cielo, la historia y los mitos vienen de Wikipedia y de obras de consulta "
                "astrológicas; el tiempo en cada signo se calculó con tablas astronómicas.")
OTHER = "Otros puntos de la carta"
CHART = "Cómo leerlo en una carta"

ORDER = ["Mean_North_Lunar_Node", "Ascendant", "Descendant", "Medium_Coeli", "Imum_Coeli", "Chiron", "Mean_Lilith"]

# Enlaces en "chart": [texto](slug) — direcciones del sitio en español; "zatemnennya" = eclipses del año en curso.
POINTS = {
    "Mean_North_Lunar_Node": {
        "slug": "nodos-lunares",
        "name": "Los nodos lunares",
        "menu": "Nodos lunares",
        "mark": "☊",
        "nick": "dirección del crecimiento",
        "lead": ("Los nodos lunares son dos puntos del cielo donde el camino de la Luna cruza el del Sol. Cerca de "
                 "ellos ocurren los eclipses. En astrología, los nodos describen la dirección en la que crece una "
                 "persona y lo que ya le sale de forma natural."),
        "sections": [
            ("Qué es en el cielo", [
                "La órbita de la Luna está inclinada respecto al camino del Sol, así que dos veces al mes la Luna lo "
                "cruza. El nodo norte, o ascendente, es donde la Luna pasa al norte del camino del Sol. El nodo sur, "
                "o descendente, es donde pasa al sur. Los nodos siempre están exactamente opuestos.",
                "Un eclipse solo es posible cuando una luna nueva o una luna llena cae cerca de un nodo. Para un "
                "eclipse de Sol, la luna nueva no debe estar a más de unos 17° de un nodo; para un eclipse de Luna, "
                "la luna llena no debe estar a más de unos 11°. Por eso los eclipses llegan en «temporadas», más o "
                "menos cada seis meses.",
            ]),
            ("De dónde viene el punto", [
                "Los nodos están entre los puntos más antiguos que calculan los astrólogos. Se empezó a seguirlos "
                "para predecir eclipses: sin los nodos no hay manera de explicar por qué no hay eclipses cada mes.",
                "La imagen de un dragón cuya cabeza y cola están en lados opuestos se remonta a los caldeos. De "
                "ellos la tomaron los zoroastrianos y, más tarde, los astrónomos y astrólogos árabes. Los textos "
                "árabes describen los nodos como un octavo «seudoplaneta» que causa los eclipses. Lo llamaban el "
                "Dragón y lo dividían en la Cabeza y la Cola. De ahí los nombres latinos medievales «cabeza del "
                "dragón» (caput draconis) y «cola del dragón» (cauda draconis), y con ellos los símbolos ☊ y ☋.",
                "En la India, los nodos, junto con los siete astros visibles, forman las nueve fuerzas celestes, los "
                "navagraha. Allí el nodo norte se llama Rahu y el nodo sur, Ketu.",
            ]),
            ("Mito y símbolo", [
                "Un mito indio explica de dónde salió el dragón. Los dioses y los asuras batieron el Océano de Leche "
                "para obtener la bebida de la inmortalidad, el amrita. Lo servía Mohini, una forma femenina del dios "
                "Visnú. El asura Svarbhanu se sentó entre los dioses y logró beber un poco de amrita. El Sol y la "
                "Luna notaron el engaño y se lo dijeron a Mohini. Visnú le cortó la cabeza al asura, pero él ya se "
                "había vuelto inmortal.",
                "La cabeza se convirtió en Rahu, y el cuerpo, en Ketu. Desde entonces Rahu persigue al Sol y a la "
                "Luna y se los traga. Sin embargo, no tiene cuerpo, así que los astros siempre se le escapan por la "
                "garganta. Así explica el mito los eclipses.",
                "En el Jyotish, la astrología india, Rahu se relaciona con el deseo y con todo lo mundano. Ketu se "
                "relaciona con el desapego, la búsqueda espiritual y la liberación. Es curioso que el «hambre» de "
                "Rahu y el «soltar» de Ketu se parezcan a la lectura occidental moderna de los nodos. El nodo norte "
                "es aquello hacia lo que crece una persona. El nodo sur es lo que ya tiene y puede soltar.",
            ]),
            ("Datos curiosos", [[
                "Los nodos se mueven hacia atrás por el zodiaco y vuelven al mismo lugar cada 18,6 años. Por eso los "
                "nodos regresan a su posición en tu carta hacia los 18–19 años, y otra vez hacia los 37.",
                "En ese mismo ritmo, que se repite cada 18,6 años, la Luna sale alternadamente lo más al norte y lo "
                "más al sur posible, y luego se mantiene en una franja más estrecha del cielo. Los astrónomos llaman "
                "a estos extremos «parada lunar mayor» y «parada lunar menor».",
                "Los nodos ya tenían críticos en la Edad Media. El sabio árabe Ibn Qayyim al-Jawziyya (1292–1350) "
                "preguntaba cómo se podía atribuir influencia a dos puntos imaginarios.",
            ]]),
        ],
        "keywords": ("dirección del crecimiento; cualidades nuevas que se sienten extrañas; habilidades conocidas en "
                     "las que es fácil apoyarse; lo que conviene soltar; los eclipses"),
        "chart": [
            "**El signo del nodo norte** muestra qué cualidades cultiva una persona a lo largo de la vida. El nodo "
            "sur está en el signo opuesto. Puedes encontrar los dos con tu fecha de nacimiento en la [calculadora "
            "del nodo norte](es/calculadora-nodo-norte).",
            "**La casa del nodo norte** muestra el área de la vida donde el crecimiento se nota más. La casa del nodo "
            "sur es donde una persona se siente en casa y a salvo.",
            "**Lo más importante** es mirar los dos nodos juntos. El nodo sur no es un «pasado malo», sino la base "
            "desde la que empieza el movimiento. El crecimiento solo se frena cuando la persona se queda ahí.",
            "**Los eclipses** siempre ocurren cerca de los nodos en el cielo. Cuando caen cerca de los nodos de tu "
            "carta, el tema del crecimiento pasa al primer plano. Las fechas de los próximos están en la página "
            "[Eclipses](zatemnennya).",
        ],
        "calc": "es/calculadora-nodo-norte",
    },
    "Ascendant": {
        "slug": "ascendente",
        "name": "El ascendente",
        "menu": "Ascendente",
        "mark": "AC",
        "nick": "primera impresión",
        "lead": ("El ascendente es el signo y el grado del zodiaco que sale por el horizonte este en el momento del "
                 "nacimiento. Desde él empiezan el círculo de la carta y la cuenta de las casas. En astrología, el "
                 "ascendente describe cómo entra una persona en una situación nueva y qué primera impresión causa."),
        "sections": [
            ("Qué es en el cielo", [
                "La Tierra gira, así que a lo largo de un día los doce signos del zodiaco salen por el horizonte "
                "este. El signo que sale justo en el momento del nacimiento es el ascendente, o signo ascendente.",
                "El ascendente cambia de signo más o menos cada dos horas. Por eso depende de la hora y el lugar "
                "exactos del nacimiento: personas nacidas el mismo día pueden tener ascendentes distintos.",
                "Los signos no salen a la misma velocidad. En París, Piscis y Aries tardan alrededor de una hora en "
                "subir por el horizonte, mientras que Virgo y Libra tardan 2 horas y 45 minutos. Cuanto más al norte, "
                "mayor es la diferencia: en San Petersburgo son 35 minutos y 3 horas y 20 minutos. En el hemisferio "
                "sur ocurre al revés.",
            ]),
            ("De dónde viene el punto", [
                "Los griegos llamaban al ascendente horoskopos, «el que observa la hora». De ahí viene la palabra "
                "«horóscopo»: al principio significaba solo el punto que sale, y más tarde toda la carta.",
                "Los astrónomos babilonios observaban la salida de los signos, pero en sus tablillas de arcilla no "
                "hay ascendente. Hacia el siglo III a. C., los egipcios observaban qué grupos de estrellas salían "
                "por el horizonte y los usaban para saber la hora de noche.",
                "La mención escrita más antigua que se conoce del ascendente está en las obras del astrólogo "
                "Balbilo. Fue el ascendente lo que primero dio a las casas del horóscopo una estructura clara, hacia "
                "el siglo II a. C.",
            ]),
            ("Símbolo", [
                "El este es por donde aparece el Sol cada mañana. Por eso el ascendente es un símbolo del nacimiento, "
                "de los comienzos y de cómo «aparece» una persona ante los demás.",
                "En la rueda de la carta, el ascendente se dibuja a la izquierda, «a las nueve». Desde ahí las casas "
                "avanzan en sentido contrario a las agujas del reloj: el ascendente es el inicio de la casa 1.",
            ]),
            ("Datos curiosos", [[
                "El planeta que rige el signo del ascendente se llama regente de la carta. Un planeta justo al lado "
                "del ascendente se llama planeta ascendente.",
                "Más allá del círculo polar ártico, algunos signos no salen nunca, y en el polo no sale ninguno. Allí "
                "el ascendente se comporta de forma extraña: a ciertas horas incluso se mueve hacia atrás.",
                "La mayoría de los astrólogos considera el ascendente y el MC los puntos más importantes del "
                "horóscopo.",
            ]]),
        ],
        "keywords": ("apariencia y manera de ser, la primera impresión, cómo se presenta una persona, los comienzos, "
                     "el cuerpo"),
        "chart": [
            "**El signo del ascendente** describe un estilo: cómo una persona conoce gente, empieza cosas y reacciona "
            "ante lo nuevo. Encuentra el signo con tu fecha, hora y lugar de nacimiento en la [calculadora del "
            "ascendente](es/calculadora-ascendente).",
            "**El regente de la carta** es el planeta que rige el signo del ascendente. Su signo y su casa sugieren "
            "hacia dónde dirige su energía una persona.",
            "**Los planetas cerca del ascendente** se vuelven especialmente visibles: son lo primero que los demás "
            "ven en una persona.",
            "**Una hora de nacimiento exacta** importa aquí más que en ningún otro lugar: un error de media hora "
            "puede cambiar el signo del ascendente y todas las casas.",
        ],
        "calc": "es/calculadora-ascendente",
    },
    "Descendant": {
        "slug": "descendente",
        "name": "El descendente",
        "menu": "Descendente",
        "mark": "DC",
        "nick": "relaciones",
        "lead": ("El descendente es el punto del zodiaco que se pone por el horizonte oeste en el momento del "
                 "nacimiento. Está exactamente opuesto al ascendente. En astrología, el descendente describe las "
                 "relaciones: a quién elegimos como pareja y qué aprendemos a recibir de los demás."),
        "sections": [
            ("Qué es en el cielo", [
                "Cuando un signo del zodiaco sale por el este, el signo opuesto se pone por el oeste. El punto que se "
                "pone es el descendente. Por eso el signo del descendente siempre es el opuesto al del ascendente: "
                "Aries frente a Libra, Leo frente a Acuario.",
                "Como el ascendente, el descendente cambia de signo más o menos cada dos horas y depende de la hora y "
                "el lugar exactos del nacimiento.",
            ]),
            ("De dónde viene el punto", [
                "El descendente es uno de los cuatro ángulos del horóscopo, junto con el ascendente, el Medio Cielo y "
                "el Fondo del Cielo. Abre la casa 7, la casa de la pareja y el matrimonio. El lema latino de esta "
                "casa es Uxor, «cónyuge».",
            ]),
            ("Símbolo", [
                "El oeste es por donde el Sol deja el cielo. Si el ascendente es el «yo» que aparece, el descendente "
                "es el «tú», quien está enfrente. Por eso el descendente es un símbolo del encuentro con otra persona.",
            ]),
            ("Datos curiosos", [[
                "En la rueda de la carta, el descendente se dibuja a la derecha, frente al ascendente.",
                "El ascendente y el descendente cambian de signo al mismo tiempo: cuando un signo nuevo empieza a "
                "salir por el este, el opuesto empieza a ponerse por el oeste.",
            ]]),
        ],
        "keywords": ("pareja y matrimonio, alianzas de negocios, cómo vemos a los demás, rivales declarados, lo que "
                     "aprendemos de la pareja"),
        "chart": [
            "**El signo del descendente** describe qué rasgos atraen a una persona en sus parejas y qué le importa "
            "en una unión. Encuentra el signo con tu fecha, hora y lugar de nacimiento en la [calculadora del "
            "descendente](es/calculadora-descendente).",
            "**La pareja con el ascendente.** El descendente se lee junto con el ascendente: son dos mitades de un "
            "mismo eje «yo — tú». Lo que una persona desarrolla en sí misma también lo busca en las relaciones, y "
            "al revés.",
            "**Los planetas cerca del descendente** suelen entrar en la vida de una persona a través de otras: "
            "parejas, clientes, rivales.",
            "**El regente de la casa 7** es el planeta que rige el signo del descendente. Su casa sugiere dónde "
            "encuentra una persona más a menudo a la gente que le importa.",
        ],
        "calc": "es/calculadora-descendente",
    },
    "Medium_Coeli": {
        "slug": "medio-cielo",
        "name": "El MC (Medio Cielo)",
        "menu": "Medio Cielo",
        "mark": "MC",
        "nick": "vocación",
        "lead": ("El MC, o Medio Cielo, es el punto del zodiaco que estaba más alto sobre el horizonte en el momento "
                 "del nacimiento. En astrología describe la vocación, la carrera, la reputación y cómo ve el mundo a "
                 "una persona."),
        "sections": [
            ("Qué es en el cielo", [
                "A lo largo de un día, cada punto del zodiaco sale y se pone. Está más alto cuando cruza el meridiano "
                "celeste, la línea norte–sur sobre nuestras cabezas. El punto que estaba ahí en el momento del "
                "nacimiento es el MC. Frente a él está el IC, el Fondo del Cielo, el punto más bajo de la carta.",
                "El MC también depende de la hora exacta del nacimiento y cambia de signo, en promedio, cada dos "
                "horas.",
            ]),
            ("De dónde viene el punto", [
                "El nombre es latino: medium coeli, «medio del cielo». En la mayoría de los sistemas de casas, el MC "
                "es el inicio de la casa 10.",
                "Los astrólogos inventaron y revisaron los sistemas de casas durante siglos. El sistema Porfirio lo "
                "describió por primera vez el astrólogo del siglo II Vettio Valente. El sistema Plácido aparece por "
                "primera vez en textos árabes hacia el siglo XIII y se imprimió en 1602. El más antiguo se considera "
                "el sistema de signos enteros, en el que el MC puede caer no en el límite de la casa 10, sino dentro "
                "de otra.",
            ]),
            ("Símbolo", [
                "El punto más alto del cielo es un símbolo de la cima, de las metas y de lo que todos pueden ver. Por "
                "eso el MC se lee como vocación y vida pública, y el punto opuesto, el IC, como raíces, hogar y "
                "familia.",
            ]),
            ("Datos curiosos", [[
                "La mayoría de los astrólogos considera el MC y el ascendente los puntos más importantes del "
                "horóscopo.",
                "Más allá de los círculos polares, algunos sistemas de casas no funcionan: Plácido y Koch solo están "
                "definidos entre los 66° norte y los 66° sur. Para esos lugares, nuestro sitio calcula las casas con "
                "Porfirio.",
            ]]),
        ],
        "keywords": "vocación y carrera, reputación, imagen pública, metas, logros, figuras de autoridad",
        "chart": [
            "**El signo del MC** describe el camino por el que una persona avanza de forma natural hacia sus metas y "
            "cómo la ven en el trabajo y en la sociedad. Encuentra el signo con tu fecha, hora y lugar de nacimiento "
            "en la [calculadora del Medio Cielo](es/calculadora-medio-cielo).",
            "**El regente del MC** es el planeta que rige el signo del Medio Cielo. Su casa muestra de dónde saca "
            "una persona fuerza e ideas para su vocación.",
            "**Los planetas cerca del MC** están entre los más visibles de la carta: sus cualidades a menudo se "
            "vuelven parte de la profesión o la reputación de una persona.",
            "**El eje MC — IC** se lee como un todo: lo que una persona construye en el mundo exterior (MC) se "
            "apoya en lo que tiene por dentro y en la familia (IC).",
        ],
        "calc": "es/calculadora-medio-cielo",
    },
    "Imum_Coeli": {
        "slug": "fondo-del-cielo",
        "name": "El IC (Fondo del Cielo)",
        "menu": "Fondo del Cielo",
        "mark": "IC",
        "nick": "raíces",
        "lead": ("El IC, o Fondo del Cielo (Imum Coeli), es el punto del zodiaco que estaba más abajo, bajo la tierra, "
                 "en el momento del nacimiento, exactamente opuesto al Medio Cielo. En astrología describe las "
                 "raíces: la familia, el hogar, de dónde viene una persona y en qué se apoya."),
        "sections": [
            ("Qué es en el cielo", [
                "A lo largo de un día, cada punto del zodiaco sube sobre el horizonte y se hunde bajo él. Está más "
                "abajo cuando cruza el meridiano celeste bajo nuestros pies, del lado norte. El punto que estaba ahí "
                "en el momento del nacimiento es el IC. No se puede ver: está bajo el horizonte.",
                "El IC siempre está exactamente opuesto al MC, así que su signo es el opuesto al del Medio Cielo. "
                "Como el MC, depende de la hora exacta del nacimiento y cambia de signo, en promedio, cada dos horas.",
            ]),
            ("De dónde viene el punto", [
                "El nombre es latino: imum coeli, «fondo del cielo». En la mayoría de los sistemas de casas, el IC es "
                "el inicio de la casa 4. El lema latino de esta casa es Genitor, «progenitor».",
                "Para los astrólogos helenísticos, el IC era el punto más alejado de la parte visible del cielo. Por "
                "eso se consideraba la morada del inframundo, el Hades. Relacionaban la casa 4 con el padre, pero no "
                "hacían del IC su punto de inicio. Sus casas se dividían por signos enteros, así que el IC podía caer "
                "en la casa 3, la 4 o la 5.",
            ]),
            ("Símbolo", [
                "El punto más bajo y escondido del cielo es un símbolo de las raíces y los cimientos: de lo que no se "
                "ve desde afuera, pero sostiene todo lo demás. Si el MC es la cima hacia la que sube una persona, el "
                "IC es la tierra de la que crece.",
            ]),
            ("Datos curiosos", [[
                "Tradicionalmente el IC se relacionaba con uno de los padres, casi siempre la madre. Los astrólogos "
                "modernos también ven aquí al padre, o a ambos: no hay consenso.",
                "El IC también describe las circunstancias del final de la vida: el «fondo» de la carta es a la vez "
                "el principio y el final del camino.",
                "El vínculo entre la casa 4 y Cáncer es una idea moderna: los astrólogos tradicionales, que dividían "
                "las casas por signos enteros, no lo hacían.",
            ]]),
        ],
        "keywords": ("raíces y familia, el hogar, los padres, la herencia, la necesidad de seguridad, los cimientos "
                     "interiores, el cierre de las cosas"),
        "chart": [
            "**El signo del IC** describe qué necesita una persona para sentirse en casa y qué ambiente trae de su "
            "familia. No hay una calculadora aparte para el IC: su signo es el opuesto al del MC, que puedes "
            "encontrar en la [calculadora del Medio Cielo](es/calculadora-medio-cielo).",
            "**El regente del IC** es el planeta que rige el signo del Fondo del Cielo. Su casa sugiere dónde busca "
            "una persona apoyo y una sensación de hogar.",
            "**Los planetas cerca del IC** actúan en lo profundo y sin verse: sus cualidades a menudo vienen de la "
            "infancia y la familia.",
            "**El eje IC — MC** se lee como un todo: lo que una persona construye en el mundo exterior (MC) se "
            "apoya en lo que tiene por dentro y en la familia (IC).",
        ],
        "calc": "es/calculadora-medio-cielo",
    },
    "Chiron": {
        "slug": "quiron",
        "name": "Quirón",
        "mark": "⚷",
        "nick": "punto sensible",
        "lead": ("Quirón es un cuerpo celeste pequeño descubierto apenas en 1977. Recibió el nombre del sabio "
                 "centauro, sanador y maestro de héroes, herido por una flecha: una herida que nunca sanó. En "
                 "astrología, Quirón muestra el punto sensible de una persona y cómo la experiencia del dolor se "
                 "convierte en capacidad de apoyar a otros."),
        "sections": [
            ("Qué es en el cielo", [
                "Quirón gira alrededor del Sol entre Saturno y Urano. El punto de su órbita más cercano al Sol está "
                "cerca de Saturno, y el más lejano, cerca de Urano. Una vuelta le lleva unos 50 años.",
                "La órbita es muy alargada. Por eso Quirón pasa en algunos signos poco más de un año, y en otros "
                "hasta 8 años.",
                "Quirón es el primer cuerpo conocido de una clase nueva, los centauros, y a la vez es un planeta "
                "menor y un cometa. En 1989 se observó alrededor de Quirón una envoltura difusa como la de un "
                "cometa, y en 1993, una cola. Por eso también tiene una designación de cometa: 95P/Chiron.",
            ]),
            ("De dónde viene el punto", [
                "Quirón lo descubrió el astrónomo Charles Kowal el 1 de noviembre de 1977, en fotografías tomadas en "
                "el Observatorio Palomar el 18 de octubre. En ese momento era el planeta menor conocido más lejano, "
                "y los periódicos lo llamaron por un tiempo el «décimo planeta». El nombre del centauro se aprobó en "
                "1978. Más tarde, otros cuerpos de la misma clase empezaron a recibir nombres de centauros.",
                "Los astrólogos antiguos no sabían nada de Quirón: entró en la astrología apenas a finales del siglo "
                "XX. Su símbolo ⚷ lo ideó el astrólogo Al Morrison. El símbolo parece una llave y también las letras "
                "O y K: «Object Kowal».",
            ]),
            ("Mito y símbolo", [
                "El centauro Quirón era hijo del titán Crono y de la ninfa Fílira. Su madre lo abandonó. A Quirón lo "
                "crio Apolo, que le enseñó música, tiro con arco, medicina y profecía. Artemisa le enseñó a cazar.",
                "Los mitos describen a los demás centauros como salvajes, pero a Quirón como el más sabio y justo de "
                "ellos. Se le atribuía el descubrimiento de las hierbas curativas. Entre sus alumnos estaban "
                "Asclepio, el dios de la medicina, y también Aquiles, Jasón, Acteón y Aristeo.",
                "Durante una pelea cerca de la cueva del centauro Folo, a Quirón le alcanzó en el muslo una flecha "
                "envenenada con la sangre de la Hidra. Era inmortal, así que no podía ni morir ni sanar. Quirón "
                "renunció a su inmortalidad por voluntad propia, y eso permitió a Zeus liberar a Prometeo. Los "
                "griegos veían a Quirón en el cielo como la constelación del Centauro.",
                "De ahí la imagen principal de Quirón en astrología: el «sanador herido», alguien que puede ayudar a "
                "otros precisamente porque conoce el dolor desde dentro.",
            ]),
            ("Datos curiosos", [[
                "Quirón fue fotografiado mucho antes de su descubrimiento: la imagen más antigua que se conoce se "
                "tomó en 1895 en el Observatorio de Harvard, pero entonces nadie lo notó.",
                "Quirón tiene anillos. Entre los cometas conocidos, es el único que los tiene.",
                "Lo más probable es que Quirón venga del cinturón de Kuiper, más allá de Neptuno. Las órbitas de los "
                "centauros son inestables: dentro de un millón de años, Quirón probablemente será un cometa común.",
            ]]),
        ],
        "keywords": ("un punto sensible y un dolor antiguo; una sanación que no llega de una vez; la capacidad de "
                     "enseñar, aconsejar y apoyar; una compasión nacida de la propia experiencia"),
        "chart": [
            "**El signo de Quirón** lo comparte toda una generación: muestra lo que duele a mucha gente nacida en "
            "esos años. Encuentra el signo con tu fecha de nacimiento, con una descripción de cada signo, en la "
            "[calculadora de Quirón](es/calculadora-quiron).",
            "**La casa de Quirón** vuelve personal el tema: muestra el área donde una persona es más vulnerable y "
            "donde, con el tiempo, mejor entiende a los demás.",
            "**Los aspectos cercanos a Quirón** muestran qué planeta toca esa sensibilidad. Con la Luna toca los "
            "sentimientos y la familia; con Marte, el derecho a actuar y a defenderse.",
            "**El retorno de Quirón** a su lugar en la carta llega hacia los 50–51 años. El tema sensible vuelve a "
            "notarse, pero ahora la persona lo enfrenta con una experiencia que puede compartir.",
        ],
        "calc": "es/calculadora-quiron",
    },
    "Mean_Lilith": {
        "slug": "lilith",
        "name": "Lilith (Luna Negra)",
        "menu": "Lilith",
        "mark": "⚸",
        "nick": "lo oculto",
        "lead": ("Lilith, o la Luna Negra, es un punto y no un cuerpo: el lugar donde la Luna está más lejos de la "
                 "Tierra. Lleva el nombre de la legendaria primera esposa de Adán, que se negó a someterse. En "
                 "astrología, Lilith describe los deseos y las partes de uno mismo que una persona aprendió a "
                 "contener."),
        "sections": [
            ("Qué es en el cielo", [
                "La Luna gira alrededor de la Tierra no en un círculo, sino en una elipse alargada. El punto de esa "
                "elipse más lejano a la Tierra se llama apogeo, y es lo que hoy los astrólogos llaman Lilith. Algunos "
                "astrólogos usan en su lugar el segundo foco «vacío» de la elipse: la Tierra está en el primero.",
                "El punto también se mueve: recorre todo el zodiaco en 8 años y 10 meses, y pasa unos 9 meses en cada "
                "signo. En ese lugar del cielo no se ve nada; de ahí el nombre «Luna Negra».",
                "Hay dos versiones habituales. Lilith media se mueve de forma pareja, mientras que Lilith verdadera "
                "oscila, y la diferencia entre ambas llega a varios grados, a veces a más de diez. Nuestro sitio "
                "calcula la media.",
            ]),
            ("De dónde viene el punto", [
                "En 1898 el científico Georg Waltemath afirmó haber descubierto una segunda luna de la Tierra. No se "
                "pudo confirmar, y a principios del siglo XX los científicos rechazaron su descubrimiento.",
                "En 1918 el astrólogo Walter Gorn Old, que escribía como Sepharial, anunció que la Tierra tenía una "
                "luna oscura invisible y la llamó Lilith. Afirmaba que era la misma luna que la de Waltemath y que él "
                "mismo la había visto pasar por delante del Sol.",
                "No se encontró ninguna segunda luna de la Tierra. Sin embargo, el nombre se quedó: hoy los astrólogos "
                "se lo dan al apogeo de la órbita de la Luna real.",
            ]),
            ("Mito y símbolo", [
                "En Mesopotamia se creía en unos espíritus nocturnos llamados lilītu. Lilith se menciona una sola vez "
                "en la Biblia, en el libro de Isaías (34:14). Los estudiosos todavía discuten si es una demonia o un "
                "ave nocturna: la antigua traducción inglesa dice «lechuza».",
                "La mención más antigua que se conoce de Lilith como un ser aparte está en los manuscritos del mar "
                "Muerto. La historia más conocida la cuenta el medieval Alfabeto de Ben Sira: Lilith es la primera "
                "esposa de Adán, creada al mismo tiempo que él y del mismo barro. Se negó a someterse a Adán, "
                "pronunció el nombre secreto de Dios y salió volando del Edén. Dios envió a tres ángeles para "
                "traerla de vuelta, pero Lilith no regresó.",
                "Así Lilith se volvió un símbolo de la parte de uno mismo que no se puede domar: la independencia, el "
                "deseo y el derecho a decir «no». En el siglo XX su imagen se reinterpretó, y hay quien ve en ella "
                "un símbolo de las mujeres fuertes y de sus derechos.",
            ]),
            ("Datos curiosos", [[
                "También existe el asteroide 1181 Lilith, descubierto en 1927. Es un cuerpo real, pero no tiene nada "
                "que ver con la Luna Negra de los astrólogos.",
                "El punto opuesto a Lilith, el punto de la órbita de la Luna más cercano a la Tierra, algunos "
                "astrólogos lo llaman Príapo.",
                "Si otro sitio muestra un signo distinto para Lilith, lo más probable es que calcule Lilith "
                "verdadera y no Lilith media.",
            ]]),
        ],
        "keywords": ("deseos ocultos, instintos, independencia, el derecho a decir «no», la sombra, la vergüenza y "
                     "la libertad frente a ella"),
        "chart": [
            "**El signo de Lilith** muestra qué deseos y rasgos una persona puede haber aprendido a ver como "
            "«incorrectos». Encuentra el signo con tu fecha de nacimiento en la [calculadora de "
            "Lilith](es/calculadora-lilith).",
            "**La casa de Lilith** muestra el área donde una persona siente la prohibición con más fuerza o donde "
            "quiere librarse de las reglas.",
            "**Los aspectos cercanos a Lilith** muestran qué planeta toca el deseo contenido: con Venus, el deseo y "
            "el atractivo; con el Sol, el derecho a ser uno mismo.",
            "**Lo que ayuda:** no pelear con esta parte de uno mismo, sino darle una forma tranquila. Entonces se "
            "convierte en una fortaleza y no en una fuente de vergüenza.",
        ],
        "calc": "es/calculadora-lilith",
    },
}
