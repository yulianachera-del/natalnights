"""Які речення абзацу виділити жирним: суть і найважливіший висновок, без переписування текстів.

Абзаци тлумачення зазвичай складаються так: факт («4 планети в одному знаку…», «стоїть за 2.6°»), загальне
визначення («Кути — це…», «Перший дім — це…»), висновок про людину («…робить вас будівничим», «тож ви
входите глибоко…») і порада («Корисно…», «Варто…»). Виділяємо:
  • перше речення — якщо воно саме є змістовним підсумком (не факт, не визначення, не порада);
  • найзмістовніше речення-висновок, звернене до людини.
Заради читабельності: у короткому абзаці (до 3 речень) — щонайбільше одне виділене речення, у довшому — два,
і ніколи два виділені поспіль. Абзац з одного речення не виділяється зовсім.
"""
import re

# Кінець речення: крапка (знак питання, оклику, три крапки), пробіл і велика літера, цифра чи лапки.
# «2.6°» чи «р. н.» сюди не потрапляють: після них немає пробілу або далі мала літера.
SENTENCE_END = re.compile(r"[.!?…]»?(?=\s+[«\"(0-9A-ZА-ЯІЇЄҐ])")

_FACT = re.compile(r"\d[.,]?\d*\s*°|^\d|^Орбіс|\d+ планет|тісних аспектів|\d+-(?:й|му) дім\.$|^Управитель дому|"
                   r"^Традиційний управитель|^Планет у цьому домі|^У цьому домі сто|^На це вказують|"
                   r"проходить ваш \d+-й дім|"
                   # транзити й соляр (30.11.2026): зв'язок планет і дати хвиль — не висновок
                   r"(?:гармонії|напрузі|поруч) (?:з|із) ваш\w+ натальн|^Через ретроградний рух|^Біля \d|"
                   r"^Попередня така хвиля|^Найближче \w+ підходив|"
                   # переходи до додаткових обставин соляра (30.11.2026)
                   r"має й інші ролі\.$|на цьому не закінчується\.$|впливає не лише на це\.$|"
                   r"доходить і до інших сфер життя\.$|^Цей вплив на одній рисі|^Зачіпаючи ваш|"
                   # короткі речення (30.11.2026): положення й роль точки — факт, висновок іде далі
                   r"^Поруч із \w+, [ув] тому самому \d+-му домі, стоїть \w+\.$|"      # сусід світила (01.12.2026)
                   # квінтилі й напівсекстилі (02.12.2026): який аспект і в яких знаках — факт, висновок «Тому…»
                   r"у вашій карті утворюють (?:квінтиль|напівсекстиль)\.$|(?:квінтилем|напівсекстилем) (?:ще й )?(?:з|із) \w+\.$|"
                   r"у вашій карті (?:квінтиль|напівсекстиль), тобто кут \d+°\.$|сусідніх, але дуже різних знаках:|"
                   r"^Їхні знаки, \w+ і \w+, сусідні|^\w+ стоїть у \d+-му домі, а \w+ — у \d+-му\.$|"
                   r"^\w+ і \w+ стоять в одному, \d+-му домі\.$|^Такий кут можуть мати й люди|"
                   r"^(?:На цей зв'язок вплива\w+|Тут важлив\w+ (?:й|ще)|Цей зв'язок доповню\w+)|"
                   r"^(?:Сонце|Місяць|Меркурій|Венера|Марс|Юпітер|Сатурн|Уран|Нептун|Плутон|Асцендент|MC) показує, "
                   r"(?:на що|що|як|у що|де|куди) [^.]*(?:, а (?:Сонце|Місяць|Меркурій|Венера|Марс|Юпітер|Сатурн|Уран|"
                   r"Нептун|Плутон|Асцендент|MC) — [^.]*)?(?:, і (?:квінтиль|ця потреба)[^.]*)?\.$|"
                   r"стоїть у \d+-му домі\.$|іде вашим \d+-м домом\.$|"
                   r"^Частину цього періоду|"
                   # «Ваш місяць» (06.12.2026): дім планети неба, її кут до точки й дім точки — факти; висновок «Тому…»
                   r"досі йде вашим \d+-м домом, як і біля \d+ \w+\.$|^Цього (?:ж )?дня \w+ (?:гармонійно торкається|стоїть|проходить) |"
                   r"^У карті народження [\w ]+ у \d+-му домі, тож мова про|^(?:Сонце|Меркурій|Венера) зараз іде вашим \d+-м домом, тож|^(?:Молодик|Повня) — (?:початок|вершина) місячного циклу|тобто з головною сферою року\.$|обидві (?:ці )?точки\.$|(?:підтримує|напружує) і [\w ]+, і [\w ]+\.$|, а з \w+ [ув] напрузі\.$|з обома точками\.$|^Ваш\w* натальн|^Саме \w+ (?:показує|відповідає|зберігає)|управляє .*дом(?:ом|ами)\.$|(?:гармонії|напрузі|поруч) (?:з|із) \w+\.$|"
                   # «Рік по місяцях» (06.12.2026): дім точки, стан планет, переходи й списки — факти; висновок «Тому…»
                   r"^\w+ стоїть у вашому \d+-му домі, (?:на який|тож)|^(?:Обидві|Усі \w+) точки стоять у вашому \d+-му|"
                   r"^Воно припа(?:дає|ло) на ваш \d+-й дім|^І \w+, і \w+ (?:будуть|були) |"
                   r"^\w+ (?:буде|був) (?:[ув] напрузі|[ув] гармонії|поруч), а \w+ — |зверта(?:ються|лися) одразу дві планети\.$|"
                   r"^(?:Асцендент описує вашу першу реакцію|MC показує вашу професійну мету)|^Для \w+ це не перша хвиля|"
                   r"^(?:Також цього місяця|Тривають|На початку наступного місяця): |^Докладно про кожен транзит — |"
                   r"^(?:Сонячн|Місячн)\w+ затемнення(?: часто| — момент)|^У \w+ не (?:починається|почався) жоден новий тривалий транзит|"
                   r"^Той самий зв'язок соляр показує|^Це повторює зв'язок із соляра|управитель вашого року, тож|"
                   r"^До того ж \w+ управляє вашим роком|до того ж керує вашим роком|"
                   # «Прогресії» (07.12.2026): де й до коли прогресивний Місяць, яка фаза — факти; висновок «У результаті…»
                   r"^(?:З \d+ \w+ \d+ року|Від народження) прогресивний Місяць іде |^Це фаза \w+(?: \w+)?, (?:вона триває|у якій)|"
                   r"^Повний цикл фаз триває|"
                   # «Quintiles and semi-sextiles» (21.12.2026): the aspect, the signs, the points' roles and houses are
                   # facts; the conclusion starts with «So …»
                   r"forms? a (?:quintile|semi-sextile)(?: in your chart| with [\w ]+)\.$|"
                   r"^There's a (?:quintile|semi-sextile), an angle of|^Their signs(?: sit side by side|, \w+ and \w+,)|"
                   r"^(?:The )?(?:Sun|Moon|Mercury|Venus|Mars|Jupiter|Saturn|Uranus|Neptune|Pluto|Ascendant|MC) shows "
                   r"(?:where|what|how) |^(?:A quintile (?:helps|is linked)|An angle like this|A semi-sextile (?:joins|shows))|"
                   r"^[\w ]+ is in the \d+\w\w house, and [\w ]+ in the \d+\w\w\.$|are both in the \d+\w\w house\.$|"
                   r"^(?:Other aspects|One more aspect) |^People born within |"
                   # «Quintiles y semisextiles» іспанською (27.12.2026, es_minor): аспект, знаки, ролі точок і доми —
                   # факти; висновок починається з «Por eso …»
                   r"forman? un (?:quintil|semisextil)(?: en tu carta| con [\w ]+)\.$|"
                   r"^Sus signos(?: están uno al lado del otro|, \w+ y \w+, son vecinos)|"
                   r"^(?:El |La )?(?:Sol|Luna|Mercurio|Venus|Marte|Júpiter|Saturno|Urano|Neptuno|Plutón|Ascendente|MC) "
                   r"muestra (?:dónde|qué|cómo|en qué|a qué) |^(?:Un quintil (?:te ayuda|se asocia)|Un ángulo así|"
                   r"Un semisextil (?:une|muestra))|^[\w ]+ está en la casa \d+, y [\w ]+, en la \d+\.$|"
                   r"^[\w ]+ y [\w ]+ están en la casa \d+\.$|"
                   r"^(?:Otros aspectos (?:también influyen|se suman)|Aquí (?:también cuentan|cuenta un aspecto)|"
                   r"Un aspecto más) |^Las personas nacidas pocos |"
                   # «Quintiles et semi-sextiles» французькою (02.01.2027, fr_minor): аспект, знаки, ролі точок і доми —
                   # факти; висновок починається з «C’est pourquoi …»
                   r"forme(?:nt)?(?: aussi)? un (?:quintile|semi-sextile)(?: dans votre thème| avec [\w’ ]+)\.$|"
                   r"^Entre [\w’ ]+, il y a un (?:quintile|semi-sextile), un angle|"
                   r"^Leurs signes(?: sont voisins,|, \w+ et \w+, se touchent)|"
                   r"^(?:Le |La |L’)?(?:Soleil|Lune|Mercure|Vénus|Mars|Jupiter|Saturne|Uranus|Neptune|Pluton|Ascendant|MC) "
                   r"montre (?:où|ce qu|comment|en quoi)|^(?:Un quintile vous aide|On associe le quintile|Un tel angle |"
                   r"Un semi-sextile (?:unit|montre))|^[\w’ ]+ est en maison \d+, et [\w’ ]+, en maison \d+\.$|"
                   r"^[\w’ ]+ et [\w’ ]+ sont en maison \d+\.$|"
                   r"^(?:D’autres aspects (?:influencent|de votre thème|s’ajoutent)|Un aspect de plus) |"
                   r"^Les personnes nées quelques |"
                   # the extra circumstances of English transits (22.12.2026, en_links): the bridge and a bare link
                   r"^Through your natal [\w ]+ this influence reaches|^The influence doesn't stop at one side of you|"
                   r"^By touching your natal |^(?:In your birth chart|At the same time, since birth|Also, since birth) "
                   r"[\w ]+ (?:is in harmony with|sits right next to|is in tension with) [\w ]+\.$|"
                   # «Year by month» in English (22.12.2026): the house of a point, the state of the planets, the
                   # solar-return links, lists and transitions are facts; the conclusion starts with «So / As a result /
                   # This means that»
                   r"^On (?:January|February|March|April|May|June|July|August|September|October|November|December) \d+|"
                   r"^(?:Also this month|Still going|At the start of next month): |^You'll find each transit in detail|"
                   r"^(?:Your \w+|Both points|It) (?:is|are|falls|fell|was) in your \d+\w\w house, so|"
                   r"^Both points are in your \d+\w\w house, so|^This is also the house where the Ascendant|"
                   r"^(?:Both \w+ and \w+|\w+) (?:were|was|will be) (?:right next to|in tension with|in harmony with)|"
                   r"^For \w+ this isn't the first wave|^The previous such wave|^It will never reach an exact |"
                   r"^(?:From \w+ \d+, the Sun|All month the Sun) |^(?:The MC shows|The Ascendant describes) |"
                   r"^(?:Solar|Lunar) eclipses often |^A (?:solar|lunar) eclipse (?:is|often) |"
                   r"^In \w+, no new long transit|\ball year, so|^This year (?:the solar return|your \w+) |"
                   r"^This repeats a link from the solar return|^The solar return shows the same link|"
                   r"(?:ruler of your year|rules your year), so|^On top of that, \w+ rules your year|"
                   # «Progressions» in English (22.12.2026, en_progressions): where and until when the progressed Moon
                   # is, the phase, the date of a change of sign — facts; the conclusion starts with «So / As a result /
                   # That's why»
                   r"^(?:Since \w+ \d+, \d+|Since your birth), your progressed Moon has been moving |"
                   r"^The angle between the progressed Sun and Moon is now |^A full cycle of phases takes |"
                   r"^Around \w+ \d+, \d+, (?:because of retrograde motion, )?your progressed |"
                   r"^Around \w+ \d+, \d+, the [\w ]+ phase will begin|"
                   # «Your month» (23.12.2026): the planet's house, the angle and the point's house are facts; the
                   # conclusion is «That's why …», as «Тому …» in Ukrainian
                   r"^(?:The )?(?:Sun|Mercury|Venus|Mars) is (?:still )?moving through your \d+\w\w house[,.]|"
                   r"^On (?:this|the same) day,? (?:it|the Sun|Mercury|Venus|Mars) (?:also )?(?:makes|stands|joins|crosses) |"
                   r"^In your birth chart [\w ]+ is in the \d+\w\w house, so this is about |"
                   # «Compatibilidad» (28.12.2026): де стоять точки обох і чиї планети в якому домі — факти
                   r"^Tienes [^;]+; [^.;]+ tiene [^.;]+\.$|\bca(?:e|en) en (?:tu casa|la casa) \d+\b[^.]*\.$|"
                   # «Compatibilité» (02.01.2027)
                   r"^Vous avez [^;]+; [^.;]+ a [^.;]+\.$|\btomb(?:e|ent) dans (?:votre maison|la maison) \d+\b[^.]*\.$|"
                   # «Tu mes» (28.12.2026): аспект дня, дім точки й «досі в тому самому домі» — факти, жирне — «Por eso…»
                   r"^Ese (?:mismo )?día,? (?:[\w ]+ )?(?:forma|se une|queda frente|cruza) |"
                   r"^En tu carta natal, [\w ]+ está en la casa \d+, así que se trata de|"
                   r"sigue recorriendo tu casa \d+, como alrededor del |^(?:El Sol|Mercurio|Venus) recorre tu casa \d+, así que |"
                   # «Tu año · tránsitos» (28.12.2026, es_transits): el vínculo de los planetas, las olas y sus fechas —
                   # hechos, como en ucraniano; la negrita va a «Por eso …» y «En la práctica, …»
                   r"(?:en armonía con|en tensión con|justo al lado de) tu [\w ]+ natal\b|^Por su movimiento retrógrado|"
                   r"^Alrededor del \d|^La ola anterior de este tipo|^\w+ se acercó más el \d|"
                   # «Revolución solar» y las circunstancias de los tránsitos (28.12.2026, es_solar, es_links): los puentes hacia las circunstancias, un vínculo sin
                   # conclusión y dónde cae el Ascendente de la revolución solar — hechos; la negrita va a «así que …»
                   r"^A través de tu [\w ]+ natal, esta influencia llega|^La influencia no se queda en un solo lado de ti|"
                   r"^Al tocar tu [\w ]+ natal, el (?:año|tránsito) llega|^Este año [\w ]+ (?:tiene también otros papeles|influye en algo más)|"
                   r"^El papel de [\w ]+ este año no termina|"
                   r"^(?:En tu carta natal|Al mismo tiempo, desde tu nacimiento|También desde tu nacimiento),? [\w ]+ "
                   r"(?:está en armonía con|está justo al lado de|está en tensión con) [\w ]+\.$|"
                   r"^El Ascendente de la revolución solar cae en tu casa natal \d+\.$|^Orbe \d|"
                   # el comienzo de la cadena de un aspecto (de qué casa viene, con qué punto se vincula y qué muestra
                   # ese punto) — hechos; la negrita va a «Por eso, cuando …», como «Тому, коли …» en ucraniano
                   r"^En la revolución solar, [\w ]+ está en la casa \d+, así que este año|"
                   r"^[\w ]+ de la revolución solar, que está en la casa \d+, está al mismo tiempo|"
                   r"^(?:Sin embargo|Al mismo tiempo), [\w ]+ de la revolución solar está (?:en armonía con|justo al lado "
                   r"de|en tensión con) tu |^Tu [\w ]+ muestra |^(?:El Ascendente|El MC) de la revolución solar está en |"
                   r"^(?:El Ascendente|El MC) de la revolución solar en \w+ (?:marca|muestra) |^El signo de este MC lo rige |"
                   # «Año por meses» (28.12.2026, es_year): la fecha y el hecho, la casa de un punto, el estado de los
                   # planetas, los vínculos con la revolución solar, las listas y las transiciones — hechos; la
                   # conclusión empieza con «Por eso / Como resultado, / Esto significa que», como en inglés
                   r"^El \d+ (?:y el \d+ )?de (?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|"
                   r"noviembre|diciembre)\b|"
                   r"^(?:También este mes|Sigue en marcha): |^A principios del mes que viene, el |"
                   r"^Encontrarás cada tránsito en detalle|"
                   r"^(?:Tu [\w ]+|Ambos puntos|Los tres puntos|Los cuatro puntos|Todos los puntos) (?:está|están) en "
                   r"tu casa \d+, |^Cay?(?:e|ó) en tu casa \d+|^Es también la casa donde cae el Ascendente|"
                   r"^Tanto \w+ como \w+ (?:estarán|estuvieron) |^\w+ (?:estará|estuvo) (?:justo al lado|en tensión|"
                   r"en armonía) (?:de|con) este punto|^Para \w+ no es la primera ola|^No (?:llegará|llegó) a formar |"
                   r"^(?:Desde el \d+ de \w+, el Sol|Todo el mes el Sol) |^(?:El MC muestra tu meta|El Ascendente "
                   r"describe tu) |^Los eclipses (?:solares|lunares) a menudo |^Un eclipse (?:solar|lunar) "
                   r"(?:es un momento|suele) |^En \w+ no empez(?:a|ó) ningún tránsito largo|"
                   r"\btodo el año, (?:así que|de modo que|por eso|y eso)|"
                   r"^Este año (?:tu [\w ]+ ya|[\w ]+ de la revolución solar) |^Esto repite un vínculo del año|"
                   r"^Todo el año se mantiene el mismo vínculo|rige tu año, (?:así que|de modo que|por eso)|"
                   r"^Además, \w+ rige tu año|^También hay apoyo: |^Además, [\w ]+ de la revolución solar |"
                   # «Progresiones» (28.12.2026, es_progressions): dónde y hasta cuándo está la Luna progresada, la
                   # fase, el ciclo y qué muestra el planeta — hechos; la negrita va a «Por eso / Como resultado / Así»
                   r"^Desde (?:el \d+ de \w+ de \d+|tu nacimiento), tu Luna progresada |"
                   r"^El ángulo entre el Sol y la Luna progresados es ahora |^Un ciclo completo de fases dura |"
                   r"^(?:El Sol|Mercurio|Venus|Marte|Júpiter|Saturno|Urano|Neptuno|Plutón) muestra (?:hacia dónde|lo que|"
                   r"cómo piensas|cómo actúas|dónde|con qué) |"
                   # Прогнози французькою (02.01.2027, fr_month, fr_transits, fr_solar, fr_links, fr_year, fr_progressions):
                   # ті самі факти й переходи, що іспанською; жирне — «C’est pourquoi… / De ce fait… / En pratique…»
                   # «Votre mois»
                   r"^(?:Le Soleil|Mercure|Vénus|Mars) traverse (?:toujours )?votre maison \d+|"
                   r"^(?:Ce jour-là|Le même jour), |^La (?:nouvelle|pleine) lune est le |^Dans votre thème natal, [\w’ ]+ est en maison \d+\s: cela touche|"
                   # «Votre année · transits»
                   r"(?:en harmonie avec|en tension avec|tout près de) votre [\w’ ]+ natale?\b|^À cause de son mouvement rétrograde|"
                   r"^Autour du \d|(?:soutient|avec|de) ces deux points|l’un de ces points|^La vague précédente de ce genre|^\w+ est passé au plus près le \d|"
                   # «Révolution solaire» і додаткові обставини
                   r"^À travers votre [\w’ ]+ natale?, cette influence atteint|^L’influence ne s’arrête pas à un seul côté de vous|"
                   r"^En touchant votre [\w’ ]+ natale?, |^Cette année, [\w’ ]+ a aussi d’autres rôles|"
                   r"^Le rôle [\w’ ]+ ne s’arrête pas là|^Cette année, l’influence [\w’ ]+ va plus loin|"
                   r"^(?:Dans votre thème natal|En même temps, depuis votre naissance|Depuis votre naissance aussi), [\w’ ]+ "
                   r"est (?:en harmonie avec|tout près d[eu’]|en tension avec) ?[\w’ ]+\.$|"
                   r"^L’Ascendant de la révolution solaire tombe dans votre maison natale \d+\.$|^Orbe \d|^Le maître de l’année est |"
                   r"^Dans la révolution solaire, [\w’ ]+ est en maison \d+, et cette année|"
                   r"^[\w’ ]+ de la révolution solaire, en maison \d+, est aussi|"
                   r"^(?:Pourtant|En même temps), [\w’ ]+ de la révolution solaire est (?:en harmonie avec|tout près de|en tension "
                   r"avec) votre |^Votre [\w’ ]+ montre |^(?:L’Ascendant|Le MC) de la révolution solaire est |"
                   r"^(?:L’Ascendant|Le MC) de la révolution solaire en \w+ |^Le signe de ce MC est régi par |"
                   # «L’année mois par mois»
                   r"^Le (?:\d+|1er) (?:et le (?:\d+|1er) )?(?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|"
                   r"novembre|décembre)\b|^(?:Ce mois-ci aussi|Toujours en cours)\s: |^Au début du mois prochain, le |"
                   r"^Vous trouverez chaque transit en détail|"
                   r"^(?:Votre [\w’ ]+ est|(?:Les (?:deux|trois|quatre)|Tous les) points sont) en maison \d+ de votre thème|"
                   r"^Elle (?:tombe|est tombée) en maison \d+|^Elle a (?:eu )?lieu près |^C’est aussi la maison où tombe l’Ascendant|"
                   r"^\w+ et \w+ (?:seront|étaient) tous deux |^\w+ (?:sera|était) (?:tout près de|en tension avec|en harmonie avec) "
                   r"ce point|^Pour \w+, ce n’est pas la première vague|"
                   r"^(?:À partir du \w+ \w+, le Soleil|Depuis le \w+ \w+, le Soleil|Tout le mois, le Soleil) |"
                   r"^(?:Le MC montre votre but|L’Ascendant décrit votre) |^Les éclipses (?:solaires|lunaires) |"
                   r"^Une éclipse (?:solaire|lunaire) (?:est un moment|montre) |^En \w+, aucun nouveau transit long|"
                   r"\btoute l’année, et (?:la tension|cela|le résultat)|"
                   r"^Cette année, (?:votre [\w’ ]+ (?:est|sont) déjà|[\w’ ]+ de la révolution solaire) |"
                   r"^Cela répète un lien de l’année|^Le même lien se maintient toute l’année|le maître de votre année\s: |"
                   r"^Il y a aussi un appui\s: |"
                   # «Progressions»
                   r"^(?:Depuis le \w+ \w+ \d+|Depuis votre naissance), votre Lune progressée |"
                   r"^Cette maison parle |^L’angle entre le Soleil et la Lune progressés est |^Un cycle complet de phases dure |"
                   r"^Vers le \w+ \w+ \d+, |^Vers le \w+ \w+ \d+ commencera |"
                   r"^(?:Le Soleil|Mercure|Vénus|Mars|Jupiter|Saturne|Uranus|Neptune|Pluton) montre (?:vers quoi|comment vous|ce que|"
                   r"où vous|de quoi|où se font) ")
_ADVICE = re.compile(r"^(?:Корисно|Варто|Добрий час|Важливо|Підтримує|Зона росту|Водночас)|\bкорисно\b")
_PERSONAL = re.compile(r"(?<!\w)(?:ви|вас|вам|вами|ваш\w*)(?!\w)", re.IGNORECASE)
_CONCLUSION = re.compile(r"\b(?:тож|робить|ставить|головн\w*|найбільше)\b")
_YEAR = re.compile(r"цього року|цей рік|рік\b", re.IGNORECASE)
_HOUSE_NOTE = re.compile(r"^\d+-й дім:")          # «8-й дім: ваші переживання глибокі…» — висновок про дім

MIN_FIRST = 25       # коротше — це радше підпис, ніж суть


def sentences(text):
    """Речення разом із пробілами перед ними: "".join(sentences(t)) == t."""
    out, start = [], 0
    for m in SENTENCE_END.finditer(text):
        out.append(text[start:m.end()])
        start = m.end()
    out.append(text[start:])
    return [s for s in out if s.strip()] if len(out) > 1 else out


def _general(s):
    """Визначення на кшталт «Кути — це…», «Домінанта — як…», «Скупчення — один із…» (не про саму людину)."""
    m = re.match(r"^([^,:;]{1,45}?) — (?:це|як|один|одна|про)\b", s)
    return bool(m) and not _PERSONAL.search(m.group(1))


def kind(sentence):
    s = sentence.strip()
    if _FACT.search(_HOUSE_NOTE.sub("", s).strip()):     # «8-й дім: …» — не факт, а висновок про дім
        return "fact"
    if _general(s):
        return "general"
    if _ADVICE.search(s):
        return "advice"
    return "claim"


def score(sentence):
    s = sentence.strip()
    return (min(len(_PERSONAL.findall(s)), 3) + (1 if _CONCLUSION.search(s) else 0)
            + (2 if _YEAR.search(s) else 0) + (3 if s.startswith(("Тому ", "Тому, ", "На практиці ", "У результаті ", "That's why ", "Por eso ", "En la práctica, ", "C’est pourquoi ", "En pratique, ", "De ce fait, ", "Cela veut dire qu")) else 0) + (1 if _HOUSE_NOTE.match(s) else 0))


def pick(parts):
    """Номери речень, які виділити жирним."""
    n = len(parts)
    if n < 2:
        return []
    limit = 1 if n <= 3 else 2
    kinds = [kind(p) for p in parts]
    chosen = [0] if kinds[0] == "claim" and len(parts[0].strip()) >= MIN_FIRST else []
    if kinds[0] == "fact" and kinds[1] == "claim":  # «Юпітер у Леві проходить ваш 10-й дім. Цей період підтримує…»:
        chosen = [1]                                  # одразу після факту зазвичай іде його суть
    ranked = sorted((i for i in range(1, n) if kinds[i] == "claim"), key=lambda i: (-score(parts[i]), i))
    for i in ranked:
        if len(chosen) >= limit:
            break
        need = 1 if not chosen else 2               # друге виділення — лише справді змістовне речення
        if score(parts[i]) >= need and all(abs(i - j) > 1 for j in chosen):
            chosen.append(i)
    if not chosen and kinds[0] == "fact":          # перше — факт, а висновок без звертання: беремо перше «не факт»
        chosen = [i for i in range(1, n) if kinds[i] == "claim"][:1]
    return sorted(chosen)
