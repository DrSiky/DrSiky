"""Atlas v4.5 · síntesis ampliada: idea principal redactada para cada lámina (clave = título exacto de la lámina).

Cuando una lámina figura aquí, su entrada de la síntesis ampliada usa este texto (conclusión, cifra principal con su año
y su clave) en lugar del subtítulo; las claves ya van dentro del texto. Capítulos 1 y 2.
"""

LEADS = {
    'Gramática diagnóstica y límites':
        'El bipolar I exige al menos un episodio maníaco; la depresión mayor es frecuente, pero no es requisito. El bipolar II '
        'exige un episodio hipomaníaco y uno depresivo mayor, sin manía. La ciclación rápida es un modificador de curso (cuatro o '
        'más episodios en 12 meses), y la psicosis durante una elevación sindrómica sitúa el episodio en la manía (N1; N3).',
    'Precisiones temporales y terminológicas':
        'La depresión persistente exige dos años de ánimo deprimido en adultos y no equivale a depresión leve (N2). La ciclotimia '
        'del DSM-5-TR exige síntomas subumbrales durante dos años, sin intervalos libres de más de dos meses (N6); la CIE-11 aplica '
        'reglas propias (N3). En la depresión con características mixtas, la irritabilidad, la distraibilidad y la agitación no '
        'cuentan para el recuento DSM (N4).',
    'CIE-10 frente a DSM-5: la clasificación en 2015':
        'En 2013 el DSM-5 separó los trastornos bipolares de los depresivos y sustituyó el episodio mixto por el especificador «con '
        'características mixtas», con tres síntomas del polo opuesto. La CIE-10 mantenía un solo capítulo, un episodio mixto de dos '
        'semanas que abarca parte de la ciclación ultrarrápida y el bipolar II solo como término de inclusión de F31.8 (L14).',
    'De la melancolía como delirio parcial al trastorno del ánimo (1780–1883)':
        'Hasta Esquirol (1838) la melancolía fue un delirio limitado; Guislain (1852) describió la forma sin delirio y, desde '
        'Griesinger (1861), el ánimo pasó a ser lo primario y el delirio, su consecuencia comprensible (P1401, 2020). Para Shorter, la '
        'depresión mayor de 1980 funde dos depresiones que la tradición separaba (P1404, 2007).',
    'Los síntomas de la depresión en los manuales de 1880 a 1960 frente al DSM':
        'Los textos de 1880–1900 y los de 1900–1960 describen el mismo síndrome, con 12,4 síntomas de media; solo cambian con '
        'seguridad el apetito y el habla (P1406, 2017). Volición, habla, ansiedad, síntomas físicos y despersonalización no están '
        'entre los criterios del DSM (P1405, 2016).',
    'Los síntomas de la manía en los manuales de 1880 a 1960 frente al DSM':
        'La manía ya estaba descrita antes de 1900: ánimo elevado, hiperactividad y aceleración mental, con 15,9 síntomas de media '
        'frente a 17,0 en 1900–1960 (P1407, 2018). El primer Kraepelin (1883) recoge 21 de los 22 síntomas.',
    'La locura maníaco-depresiva, edición a edición (1883–1927)':
        'La categoría se formó por absorción: formas periódicas y buena parte del Wahnsinn en 1896, nombre propio en 1899 y '
        'melancolía involutiva en 1913, tras el seguimiento de Dreyfus (P138, 2005; P1409, 2020). En 1921 Kraepelin admitía en ella '
        'síntomas de primer rango y catatonía (P1410, 2021).',
    'Línea histórica del concepto':
        'Del concepto amplio de Kraepelin se pasó a la división bipolar/unipolar del DSM-III (1980), que siguió a Leonhard. El '
        'espectro regresó con el espectro blando de Akiskal (1987), la depresión mixta de Koukopoulos (1992) y los umbrales de '
        'hipomanía de Angst; el DSM-5 (2013) creó el especificador mixto (P07; P10; P923; P17).',
    'Categorías y dimensiones: validez, utilidad y continuidad':
        'Casi ningún trastorno muestra fronteras naturales, pero muchas categorías son útiles porque informan del curso, la '
        'respuesta y la etiología (P72, 2003). En 177 artículos taxométricos (533.377 participantes), el 38,9 % de los hallazgos '
        'publicados era taxónico; la estimación corregida es del 14 %, y los trastornos del ánimo no mostraron taxones (P73, 2012).',
    'Matriz fenomenológica  ·  banda A':
        'Primera banda de los 24 perfiles: ánimo depresivo, anhedonia, ansiedad, irritabilidad, mezcla simultánea, activación '
        'subjetiva y pensamiento acelerado. R marca un rasgo seleccionado del perfil, V uno variable y el punto la falta de '
        'inferencia, nunca la ausencia; R no equivale a un criterio obligatorio.',
    'Matriz fenomenológica  ·  banda B':
        'Segunda banda: la expresión episódica de los mismos perfiles (hipomanía, manía, psicosis en el episodio, enlentecimiento, '
        'agitación, menor necesidad de sueño y alteración del sueño). Todas las celdas son interpretación del atlas, y el riesgo '
        'suicida se evalúa en todos los perfiles.',
    'Matriz fenomenológica  ·  banda C':
        'Tercera banda: curso e impacto (persistencia, recurrencia, carga residual, cuatro o más episodios al año, impacto '
        'funcional, reactividad del ánimo y estacionalidad). La reactividad figura como conservada en la depresión atípica y '
        'como variable en la melancólica, porque allí puede faltar (N4).',
    'Conectores entre perfiles y capas':
        'Agrupa los perfiles en cinco familias (depresiva, otra especificada, ciclotímica, bipolar II y bipolar I) y muestra las '
        'capas que las atraviesan: características mixtas, psicosis, ciclación rápida y otros especificadores. Los conectores '
        'indican solapamiento, no conversión: una depresión con síntomas mixtos no equivale por sí sola a bipolaridad.',
    'Cartografía de dimensiones, no de gravedad':
        'El plano cruza activación y síntomas depresivos sin dar posiciones a los diagnósticos. P04 respalda separar activación '
        'y valencia depresiva; P05 describe un eje de activación e inhibición más un componente emocional. Judd registra los '
        'mismos niveles semanales de gravedad en la depresión unipolar, el bipolar I y el bipolar II (P02; P12; P13).',
    'La identidad se conserva al cambiar de plano':
        'Tres perfiles hipotéticos (A inhibido, B activado y C residual) se sitúan en tres planos: síntomas, curso y '
        'consecuencias. Un perfil puede parecer próximo a otro en un plano y distinto en otro; la geometría no establece taxones, '
        'probabilidades, gravedad relativa ni validez diagnóstica.',
    'Fenomenología más allá de los criterios':
        'En la manía, los síntomas psicóticos aparecen en el 40–70 % y los rasgos mixtos en el 20–80 % según la definición '
        '(P193); la catatonía afectó a 19 de 61 ingresados (P200, 1998), frente al 9,0 % de las muestras clínicas de 74 estudios '
        '(P680, 2018). El especificador «con ansiedad» exige dos o más de cinco síntomas.',
    'Manía: síntomas afectivos y cognitivos':
        'En 16 series publicadas entre 1965 y 2005 (1.121 pacientes), la irritabilidad (71 %) fue más frecuente que la euforia '
        '(63 %), y el 46 % tenía ánimo depresivo. La fuga de ideas (76 %), la distraibilidad (75 %) y la grandiosidad (73 %) '
        'dominaron la cognición sin psicosis (L13, 2007).',
    'Manía: actividad, conducta y psicosis':
        'La hiperactividad (90 %), la verborrea (89 %), el habla apremiante (88 %) y el sueño reducido (83 %) son casi constantes '
        '(1.857 pacientes). El 61 % tenía o había tenido psicosis, con delirios en el 53 % y alucinaciones en el 23 % (5.973 '
        'pacientes); una de cada cuatro personas en manía presentó catatonía (L13, 2007).',
    'Las tres fases de la manía (Carlson y Goodwin, 1973)':
        'En 20 pacientes puntuados dos veces al día, el ánimo predominante pasó de la euforia (fase I) al enfado y la '
        'irritabilidad (fase II) y al pánico (fase III). La actividad creció sin cortes, pero la psicosis empezó de forma '
        'relativamente brusca; el esquema describe la evolución, no es un criterio (L13, 2007).',
    'Depresión bipolar: síntomas somáticos y psicosis':
        'El sueño alterado, la fatiga y el enlentecimiento afectan a tres de cada cuatro pacientes, y en tres de cuatro series '
        'los delirios son más frecuentes en la manía (L13, 2007). La psicosis depresiva se asoció al bipolar I (OR 4,61), no al '
        'II (P234, 2007); psicosis y variación diurna orientan hacia la bipolaridad (P683, 2008; P684, 2011).',
    'Vivencia y tiempo vivido en la depresión':
        'De 100 personas con depresión mayor, 96 refirieron alguna experiencia temporal anómala (P65, 2017). Un metaanálisis de 16 '
        'estudios halló un flujo del tiempo más lento (g = 0,66) con juicio de duraciones casi normal (P685, 2015). Fuchs lee la '
        'melancolía como desincronización (P64, 2001); Ratcliffe, como pérdida de la empatía mutua (P66, 2014).',
    'Fenomenología diferencial y frontera con el trastorno límite':
        'La EAWE explora seis dominios de la experiencia del mundo con 75 ítems (P133) y la EASE, la experiencia de sí (P132); son '
        'descriptivas, no diagnósticas. Con trastorno límite comórbido se estabilizó el 25 % de los pacientes con bipolar I (3 de '
        '12), frente al 74 % sin él (43 de 58) (P117, 2005).',
    'Bipolos de síntomas: depresión y manía en espejo':
        'Cada síntoma depresivo tiene un opuesto maníaco en siete dominios, y dos síntomas aparecen en ambos polos; según los '
        'autores, casi cualquier combinación es posible, sobre todo en los mixtos (P206, 2008). Un bipolo no es un continuo de '
        'gravedad: un síntoma y su opuesto pueden coexistir.',
    'Temperamentos afectivos':
        'El TEMPS-A corto identificó cinco factores en 510 voluntarios, con alfas de 0,67 a 0,91 (P28, 2005). En 26 estudios, los '
        'temperamentos ciclotímico e irritable puntúan más en los bipolares que en los unipolares y en estos más que en los sanos; '
        'el hipertímico es mayor en los sanos (P687, 2016).',
    'Tiempo vivido en la manía (I): Minkowski y sus tres hipótesis (1923–1933)':
        'Minkowski situó la alteración nuclear en la forma del tiempo vivido (L18). Las entrevistas de 12 personas en manía aguda '
        'apoyan la primera hipótesis, refutan la de vivir solo en el ahora, porque todos relataron episodios pasados y planes, y '
        'reformulan la tercera (P909, 2019).',
    'Tiempo vivido en la manía (II): los dos modelos de Binswanger (1933 y 1960)':
        'El modelo de 1933, heideggeriano, reduce la temporalización a un mero hacer-presente y no resiste las entrevistas; el de '
        '1960, husserliano, describe una trama de retenciones y protenciones que se afloja, y su variante explica mejor el insight '
        'de la manía aguda (L19; L20; P909, 2019).',
    'Tiempo vivido en la manía (III): entrevistas y cronometría (2004–2026)':
        'En la escala visual, el flujo del tiempo fue acelerado en la manía y lento en la depresión (P917, 2004; 93 sujetos). Al '
        'reproducir intervalos, la manía acortó los de 37 s y la depresión alargó los de 6 s (P918, 2008). Las entrevistas '
        'describen una anticipación positiva no templada por la retención (P909, 2019). La fragmentación del tiempo y del espacio es más '
        'propia de la esquizofrenia que de los trastornos afectivos (P1494, 2026).',
    'Cuerpo, temple y mundo en la manía: de Binswanger a Fuchs (1933–2019)':
        'Frente a la constricción depresiva, el cuerpo vivido de la manía se expande y pierde la resistencia que frena cada '
        'impulso; el espacio se llena de posibilidades y el tiempo se acelera. La euforia es más exaltación por exceso de impulso '
        'que alegría (L22, 2019); es un marco de experto.',
    'El otro, el yo y el delirio: desincronización, identidad y estructura (2001–2026)':
        'La melancolía cae fuera del tiempo compartido (P64, 2001) y la manía va por delante de los demás sin llegar al vínculo '
        '(L22, 2019). Las ideas delirantes aparecen en el 20–45 % de los hospitalizados con melancolía y en el 10–15 % de los '
        'deprimidos; la culpa varía con la cultura (L24).',
    'Typus melancholicus: de Tellenbach a los criterios operativos (1961–2007)':
        'Tellenbach describió una personalidad ordenada y escrupulosa, vulnerable a la melancolía (L23). En 140 pacientes '
        'japoneses la depresión unipolar no puntuó más alto (P920, 1997); en 116 pacientes italianos el tipo se asoció a más '
        'culpa (P922, 2006) y al temperamento hipertímico (P919, 2007).',
    'Estados mixtos y transiciones en la tradición fenomenológica (1960–2019)':
        'Para la fenomenología lo mixto no es una suma de opuestos: o el impulso choca con un mundo que resiste (L22) o la '
        'intensidad del ánimo cambia en bloque (L25). En 139 pacientes con bipolar I agudo, el grupo mixto compartía '
        'hiperreactividad con el maníaco, y solo el 18 % cumplía el criterio mixto del DSM-IV (P921).',
    'Matriz de estatuto: qué afirma la fenomenología del espectro y con qué respaldo':
        'El tiempo vivido es el eje mejor documentado: parcial en la manía (E4–E5; P909, P917, P918) y apoyado en la depresión '
        '(E2–E6; P64, P65, P685). El cuerpo y el otro descansan en marcos de experto (E6), y lo mixto en propuestas que se '
        'contradicen; ninguna de estas láminas sustituye los criterios.',
    # ── capítulo 2 ──
    'El espectro: cuatro propuestas y sus límites':
        'Akiskal amplía la bipolaridad con temperamentos y formas atenuadas (P06, 2000); Ghaemi recupera el concepto amplio '
        '(P07, 2013); Angst y Gamma amplían los umbrales de hipomanía (P08, 2002), y Koukopoulos centra la depresión mixta en la '
        'excitación (P09, 2005). Son propuestas: ninguna valida por sí sola cualquier ampliación.',
    'El espectro bipolar: prototipos y prevalencias':
        'En la cohorte de Zúrich, seguida 20 años, el espectro bipolar suave llegó al 23,7 % y el bipolar II amplio al 10,9 %; los '
        'autores proponen una hipomanía sin duración mínima si hay tres de siete síntomas (P78, 2003). Akiskal y Pinto describen '
        'los subtipos I a IV con casos prototípicos (P77, 1999).',
    'De la manía y la melancolía al espectro: historia de una controversia':
        'Areteo ya describió manía y melancolía en la misma persona; Baillarger y Falret (1854) y Kraepelin (1899) las unieron, y '
        'Kleist, Leonhard, Angst y Perris las separaron por la polaridad (P933, 2012). El espectro tiene un sentido de gravedad y '
        'otro proporcional (P934, 2007).',
    'Lo subumbral entra en el espectro: Pisa, Zúrich y Seattle (1999–2003)':
        'La SCI-MOODS mide la manía subumbral; el unipolar hipertímico ocupa un lugar puente (P941, 1999). En Zúrich, el bipolar II '
        'cierto y sospechoso igualó a la depresión mayor pura (P942, 2002); seis estudios dan un espectro del 2,8 al 6,5 % (P943, 2003).',
    'Manía subumbral en la población: curso a tres años (NEMESIS-2, 2023)':
        'En población general neerlandesa, el 4,9 % tuvo manía subumbral en tres años; el 6,1 % pasó a TB en los tres siguientes, '
        'frente al 0,2 % sin síntomas, y el 25,0 % siguió subumbral (P959, 2023).',
    'El espectro amplio y sus objeciones: cifras, definiciones y valor predictivo':
        'Akiskal estima al menos un 5 % de espectro amplio (P935, 2007); las cifras poblacionales van del 0,3 al 8,3 % según la '
        'definición. Con una tasa base del 10 %, el valor predictivo de un cribado ronda el 50 % (P936, 2014).',
    'Bipolar II½ y temperamento familiar: EPIDEP y familias bipolares (2005–2006)':
        'El II½ ciclotímico fue el 33,5 % de las depresiones de EPIDEP, con un 47 % de intentos de suicidio, sin carga familiar '
        'significativa entre subgrupos (P938, 2006). Distimia, ciclotimia, irritabilidad y ansiedad siguen un gradiente familiar '
        '(P939, 2005).',
    'La manía a lo largo de la vida: cinco dimensiones en 617 bipolares (2009)':
        'En 617 bipolares, la manía vital se organiza en activación psicomotora y euforia (componentes puros), inestabilidad e '
        'irritabilidad mixtas y un factor místico-psicótico (P940, 2009).',
    'El espectro en la vida diaria: muestreo de experiencias (2011–2019)':
        'Con ocho avisos diarios durante una semana, la personalidad hipomaníaca se asoció a un afecto negativo más reactivo, '
        'variable e inestable y a cambios bruscos de ambos afectos, no a la inercia (P944, 2011; P945, 2019).',
    'Contrapolaridad en la depresión mayor: tres grupos transdiagnósticos (2022)':
        'En 300 deprimidos ingresados, el grupo con síntomas hipomaníacos intermedios tuvo más ideación psicótica, intentos e '
        'ingresos; la depresión mixta de Koukopoulos lo distinguió y el especificador del DSM-5 no (P946, 2022).',
    'Espectro bipolar: del concepto a la cifra (1996–2011)':
        'En EPIDEP, el TB II pasó del 20 al 39 % de 493 depresiones al buscar hipomanías de 2 días, y el espectro sumó el 64,5 % '
        '(P928, 2006). Con entrevista estructurada, en población, mide el 4,4 % (P929, 2006) o el 2,4 % en 11 países (P196, 2011).',
    'Espectro: epidemiología y carga depresiva':
        'En la NCS-R, la prevalencia vital fue del 1,0 % para el bipolar I, del 1,1 % para el II y del 2,4 % para el subumbral (P155, '
        '2007). En el bipolar II, los síntomas depresivos ocuparon 39 semanas por cada semana hipomaníaca (P13, 2003), y los '
        'episodios depresivos duran más que los maníacos (P157, 2017).',
    'Espectro y bipolaridad subumbral: historia familiar y propuestas':
        'En 305 historias, el 27–34 % de las formas bipolares tenía un familiar bipolar de primer grado, frente al 11 % de la '
        'depresión mayor; solo el bipolar I tuvo más intentos de suicidio que el no especificado y la depresión recurrente (P518, 2007). El sobrediagnóstico es '
        'uno de los cinco problemas que señala la revisión sobre la bipolaridad subumbral (P517, 2011).',
    'WPA 2002: límites del espectro y pronóstico':
        'En 2002, Akiskal daba por consistente un espectro más amplio que el DSM-IV (L15, opinión de experto) y Marneros y Brieger '
        'rebajaban el suicidio consumado del 15–20 % al 7–10 %. La ciclación rápida afectó al 16,3 % de los ingresos, y más de la '
        'mitad respondió al menos en parte al litio (P675, 2003).',
    'WPA 2002: depresión, dimensiones y bipolaridad blanda':
        'Cuatro comentarios de 2002 (L16): Angst propone describir la depresión por gravedad, duración y frecuencia; Akiskal '
        'reclasificaría hasta la mitad de las depresiones unipolares. Esa cifra contrasta con las tasas de conversión medidas '
        'después, del 2,82 al 22,5 % según el ámbito (P217–P220, 2017–2025).',
    'Bipolar I en la población: siete países, 1980–2005':
        'Con entrevistadores legos, la prevalencia vital del bipolar I fue del 0,3 % en Taiwán al 1,7 % en Estados Unidos, y el '
        'riesgo de intento de suicidio fue de 5,5 a 25,7 veces mayor (L13, 2007). Un metaanálisis de 25 estudios da el 1,06 % '
        'para el tipo I y el 1,57 % para el II (P688, 2015).',
    'Cribar y entrevistar: cuánto acierta cada instrumento (2006–2015)':
        'La CIDI 3.0 concordó con la SCID en el TB I (κ 0,88) y en el espectro (κ 0,94), no en el TB II (κ 0,50) (P929, 2006). Los '
        'cribados breves aciertan en el 31–52 % de los positivos; el MDQ en primaria detecta el 43 % (P569, 2015).',
    'El espectro bipolar según Ghaemi: criterios, cribado y conceptos':
        'El trastorno del espectro bipolar exige depresión mayor sin hipomanía espontánea y combina dos criterios fuertes con '
        'nueve menores (P197, 2001); su autor lo declara no validado. El viraje con antidepresivos en la depresión unipolar fue '
        'del 3,42 % al año en 51 estudios (P686, 2013).',
    'Tipos bipolares de 0 a VI; temperamento y personalidad':
        'Una escalera de tipos va del 0 (esquizofrenia) al VI (bipolaridad en el marco de la demencia), con tipos intermedios por temperamento y sustancia; '
        'el autor la presenta como propuesta de otros (P206, 2008). Ningún tipo es categoría oficial ni tiene criterios '
        'validados.',
    'Temperamento y rasgo clínico: qué temperamento acompaña a cada forma':
        'Según un resumen narrativo, el hipertímico acompaña a la manía clásica, el ciclotímico al TB II, a la ansiedad y a la '
        'suicidalidad, y el depresivo al TB III (L14, 2015). No hay magnitudes, y los datos sobre la hipertimia en familiares son '
        'opuestos entre estudios.',
    'Temperamentos afectivos: dos disposiciones y ningún gradiente (2010–2012)':
        'En 89 bipolares I, el factor ciclotímico-sensible se asoció a más depresiones e intentos, y el hipertímico a más manías e '
        'ingresos (P947, 2012). En 927 sujetos, el TEMPS-A no ordenó del TB I a la depresión recurrente al ajustar (P948, 2010).',
    'Bipolar II: dos síndromes o un continuo (2019–2022)':
        'En 1.377 pacientes, el TB II tuvo depresiones más largas y predominantes, más ansiedad, un riesgo suicida elevado y mejor '
        'funcionamiento (P848, 2022). Malhi responde que separar por gravedad y hallar diferencias de gravedad es circular '
        '(P847, 2022). El debate sigue abierto, y el TB II no equivale a «leve».',
    'El TB II no es un mito: las dos respuestas de 2019':
        'Nierenberg: sin fisiopatología conocida, la falta de diferencias biológicas no invalida el TB II. Vieta: su utilidad está en '
        'separarlo del TDM, y su fiabilidad en el DSM-5 fue buena (P967, P968, 2019).',
    'CRDC-BP (2022): criterios de investigación frente al DSM':
        'Proponen una hipomanía de dos días, el control cognitivo como frontera con la manía, tres tipos de depresión mixta y la '
        'manía unipolar como categoría propia (P849, 2022). Es una revisión narrativa de consenso: sirve para investigar, no para '
        'codificar.',
    'Un espectro o varios síndromes: fronteras, herencia y diferencias (1992–2022)':
        'En gemelos, la heredabilidad fue de 0,73 (TB I), 0,77 (con TB II) y 0,71 (con ciclotimia), sin ambiente compartido '
        '(P930, 2008); el TB II difiere en curso (P848, 2022). Ningún validador separa los tipos (P931, 1992).',
    'TB I frente a TB II: una frontera trazada por el DSM (2014)':
        'Mismos síntomas para manía e hipomanía: la frontera la ponen psicosis, ingreso y deterioro. Definido el TB I por la psicosis, '
        'la depresión psicótica fue del 41 % frente al 0 % (P965, 2014).',
    'TB I frente a TB II en Barcelona: más episodios, menos psicosis (1997)':
        'El TB II tuvo 12,6 episodios frente a 6,3, pero 1,0 ingresos frente a 3,0 y psicosis en el 45 frente al 90 %; inicio a los '
        '31 frente a los 22 años (P966, 1997).',
    'Del TDM al TB II: quién cambia de polaridad en 11 años (1995)':
        'De 559 deprimidos unipolares, el 8,6 % viró al TB II y el 3,9 % al TB I. Labilidad, energía y ensoñación predijeron el TB II '
        'con una sensibilidad del 91 % (P969, 1995).',
    'Temperamento en eutimia: TB I, TB II y unipolar (2006)':
        'Fuera de los episodios, el TB II marcó 10,1 de 15 ítems de labilidad, frente a 5,8 en el TB I, 7,0 en el unipolar y 2,9 en '
        'los controles (P970, 2006).',
    'Depresión atípica: ¿una variante del TB II? (2005)':
        'Las características atípicas afectaron al 52,8 % de los TB II y al 29,5 % de los unipolares, y el antecedente familiar '
        'bipolar creció con el número de síntomas atípicos (P972, 2005).',
    'Estados mixtos: diagnóstico, carga y tratamiento (2015)':
        'Revisión narrativa: unos 40 % de los TB I tienen episodios mixtos, más graves y resistentes; casi ningún ensayo los '
        'analiza aparte (P974, 2015).',
    'Bipolares que pasaban por unipolares en China (2024)':
        'Tras el cribado clínico, la MINI halló un 14,5 % de TB entre 1.463 deprimidos tratados como TDM; el TB II se apartaba '
        'más del TDM que el TB I (P973, 2024).',
    'Ciclotimia: cinco modelos entre temperamento y trastorno (2012)':
        'Dos modelos de independencia y tres de interdependencia (continuo, estadificación y espectro); los autores proponen un '
        'temperamento no patológico y situar el trastorno dentro del TB II (P975, 2012).',
    'Ciclotimia: la primacía del temperamento (2017)':
        'La ciclotimia como desregulación emocional de raíz neuroevolutiva; psicoeducación desde el inicio, dosis bajas y '
        'antidepresivos en tercera línea, como opinión de experto (P976, 2017).',
    'Ciclotimia en niños: criterios operativos y curso a dos años (2017)':
        'En LAMS, 37 niños cumplieron criterios operativos de ciclotimia: se parecían a los TB y estaban más afectados que los '
        'niños con TDAH o trastornos de conducta; 5 viraron a manía (P977, 2017).',
    'MDQ y HCL-32: fiabilidad a tres meses en pacientes con TB (2026)':
        'En 331 pacientes con TB, la HCL-32 fue consistente y estable a tres meses (alfa 0,815; rs 0,725) y el MDQ no (alfa 0,531; rs 0,582) (P980).',
    'De depresión a TB tras iniciar un antidepresivo (2021)':
        'El 1,36 % de 67.807 pacientes con depresión recibió un diagnóstico de TB a los tres meses del primer antidepresivo; un modelo de historia clínica alcanzó un AUC de 0,76 (P978).',
    'Labilidad afectiva como predictor prospectivo del TB (2021)':
        'La labilidad afectiva previa se asoció con TB en 6 de 8 estudios prospectivos y con el espectro bipolar en los 4 que lo evaluaron, con calidad mayoritariamente regular o pobre (P979).',
    'Estabilidad del diagnóstico de TB en 37 estudios (2019)':
        'En 37 estudios, la consistencia del diagnóstico fue del 77,4 % hacia delante y del 67,6 % hacia atrás; en los centrados en el TB, la retrospectiva bajó al 39,9 % (P981).',
    'Kleine-Levin oculto tras una depresión «resistente» (2013)':
        'Un TB I grave ocultó 24 años un síndrome de Kleine-Levin: la hipersomnia episódica se tomó por depresión atípica resistente (P984, caso único).',
    'TB y TDAH en la infancia: comorbilidad y diferencias (2015)':
        'El 48 % de los jóvenes con TB tiene TDAH; separan al TB el ánimo disfórico cambiante, la menor necesidad de sueño, la psicosis y el curso fluctuante (P982).',
    'F23 frente a esquizoafectivo bipolar: Halle (2002)':
        'Frente al esquizoafectivo bipolar, el F23 fue más abrupto (42,9 frente a 9,5 %), más breve (17,5 frente a 73,4 días) y de mejor pronóstico (empleo 44,7 frente a 10,8 %) (P983). Actividad y pasividad del yo, en ambas psicosis (P1503, 1993).',
    'Hipomanía breve en Zúrich: prevalencia y validadores (1998)':
        'Hasta los 35 años, hipomanía o manía DSM-IV en el 5,5 % y breve en el 2,8 %, con más antecedentes familiares, intentos de '
        'suicidio y comorbilidad que los controles (P971, 1998).',
    'Creatividad y trastorno del ánimo: escritores y artistas':
        'En las biografías de personas eminentes, la depresión, la bipolaridad y el suicidio superan las tasas de la población '
        '(Ludwig 1992). En Iowa, el 43 % de 30 escritores tuvo un trastorno bipolar, frente al 10 % de los controles (Andreasen '
        '1987; L13, 2007).',
    'Creatividad y trastorno del ánimo: familiares y adoptados':
        'Los familiares de escritores tuvieron más trastornos afectivos que los de controles (Andreasen 1987), y los adoptados muy '
        'creativos, más enfermedad mental en sus padres biológicos (30 %) que en los adoptivos (McNeil 1971; L13, 2007). Es una '
        'asociación de grupo.',
    'Creatividad: los estudios de 2005 a 2014':
        'Los registros suecos confirmaron el exceso de trastorno bipolar en los creativos y lo restringieron después a los '
        'escritores (Kyaga 2011, 2013). El 82 % de los pacientes se sentía creativo en hipomanía (McCraw 2013); la relación es con '
        'las formas leves, no con las graves (L14, 2015).',
    # Cap. 3 (v4.7)
    'Modelos jerárquicos: HiTOP y el factor p':
        'En Dunedin, a 20 años, un factor general de psicopatología (p) explicó la estructura mejor que tres espectros y se asoció '
        'a más deterioro (P80, 2014). HiTOP propone una jerarquía dimensional construida por covariación (P79, 2017). Explica la '
        'comorbilidad, no el curso ni la polaridad.',
    'Watson (2005): un modelo jerárquico de los trastornos emocionales':
        'Ánimo y ansiedad en una clase de trastornos emocionales con tres subclases: bipolares, malestar y miedo. En la NCS, el TB '
        'cargó débil y por igual en los tres factores (0,29–0,33) y se mantuvo aparte por tradición (P960, 2005).',
    'RDoC y estadificación clínica':
        'RDoC, iniciado por el NIMH en 2009, es un marco de investigación por dimensiones, no un sistema diagnóstico (P81, 2013). '
        'La estadificación ordena el trastorno bipolar del estadio latente al IV y pone el acento en el intervalo (P82, 2009).',
    'El modelo ACE: actividad, cognición y emoción':
        'ACE describe cada trastorno del ánimo en tres dominios que cambian por separado hacia la excitación o la inhibición '
        '(P75, 2018; P76, 2019). Weygandt ya había descrito estados mixtos de ánimo, conducta y pensamiento en la clínica de '
        'Kraepelin (P74, 2002).',
    'Mapa de los modelos y lugar del atlas':
        'Lectura editorial que sitúa los modelos en dos ejes, categorial o dimensional y estado o curso. El atlas se coloca entre los '
        'dimensionales y los longitudinales, con los criterios formales como líneas de decisión (P72, 2003).',
    'Modelos del eje maníaco-depresivo: una, dos o un sistema':
        'Dos enfermedades (P240, 1999), un espectro unido por la recurrencia (P241, 2007) o un sistema de dimensiones latentes cuya '
        'predicción se degrada en pocos días (P239, 2025). Ninguna fuente lo contrasta con datos propios; el DSM-III siguió a '
        'Leonhard (P07, P263, 2013).',
    'Modelo biaxial: rango y tonicidad del ánimo (Askland y Parsons, 2006)':
        'Hipótesis sin ensayo: el rango del ánimo dependería de la transducción química y la tonicidad, de la excitabilidad '
        'eléctrica; la hipertonicidad respondería al litio y la hipotonicidad a la lamotrigina (P949, 2006).',
    'Un subfenotipo del neurodesarrollo en el TB: la cohorte FACE-BD (2025)':
        'Nueve rasgos (edad de los padres, inicios tempranos, maltrato, TDAH, aprendizaje) definen una carga mayor en el TB II, con '
        'peor curso y peor respuesta al litio en dos de tres cohortes (P962, 2025).',
    'Kindling y sensibilización: cuatro predicciones, pruebas parciales':
        'De cuatro predicciones, dos apoyadas: más recurrencia por episodio (+15 % unipolar, +9 % bipolar; Zúrich, 1,52 con 4 '
        'episodios y 2,19 con 10) y menos peso del estrés, solo en unipolares. Sin corregir por el número de episodios aparece la '
        'falacia de Slater (L13, 2007).',
    'Primacía de la manía: una hipótesis de Koukopoulos sin prueba directa':
        'La manía sería primaria y la depresión su consecuencia (Koukopoulos 2006). Los síntomas maníacos en la depresión, sobre '
        'todo la agitación (70 % de 441 bipolares, Bauer 2005), miden activación, no prueban la hipótesis (L13, 2007).',
    'Ritmos sociales y circadianos: de la hipótesis a un ensayo aleatorizado':
        'Los bipolares eutímicos tienen ritmos menos estables (Jones 2005). La IPSRT regulariza los ritmos y alarga la eutimia, '
        'pero en 175 pacientes a dos años no alargó el tiempo hasta la recaída (Frank 2005; L13, 2007).',
    'Activación conductual y recompensa: un modelo de rasgo con apoyo preliminar':
        'Un sistema de aproximación a la recompensa predeciría la manía y el neuroticismo, la depresión. En 39 pacientes a seis '
        'meses predijo la tendencia al logro, no la extraversión (Lozano y Johnson 2001); es el modelo menos contrastado (L13, 2007).',
    'Neuroprogresión y estadios: del curso clínico a los biomarcadores':
        'De Fava y Kellner (1993) a Berk (2007), Kapczinski (2009) y Duffy (2014), la estadificación integra biomarcadores '
        '(P843, 2018), pero estos proceden de comparaciones transversales por duración. El envejecimiento acelerado es un marco '
        'teórico (P844, 2014).',
    'Hipótesis dopaminérgica: de la anfetamina a la neuroimagen':
        'La hiperdopaminergia de la manía tiene apoyo farmacológico y de imagen; en la depresión los datos son inconsistentes y el '
        'modelo homeostático es especulativo (P845, 2017). En la red de 2011, diez de trece fármacos superan al placebo en la manía (P83); en la de 2022, trece (P559).',
    'Matriz de modelos: tipo, pruebas y estado':
        'Once modelos: cinco parciales, tres propuestas, un marco y dos sin probar. Solo el factor p, el kindling y el ensayo de '
        'IPSRT descansan en datos longitudinales (P79–P82, P239–P242, P843–P845, L13).',
    # Cap. 4 (v4.8)
    'Mixticidad: cuatro definiciones, cuatro conjuntos de casos':
        'En los mismos 2.811 episodios depresivos de BRIDGE-II-MIX, el DSM-5 halló un 7,5 % de mixtos y los criterios de investigación un 29,1 % (P35, 2015). Los síntomas más frecuentes, irritabilidad (32,6 %), labilidad, distraibilidad y agitación, son los que el DSM-5 no cuenta.',
    'Tres maneras de definir lo mixto y la cronología ACE':
        'Del DSM-5 (tres síntomas no solapados) a la lista de Stahl (P195, 2017) y a la RANZCP (un solo síntoma puede bastar; P136, 2020): cuanto más laxa la regla, más casos y más heterogéneos. La RANZCP distingue cuatro tipos de estado mixto.',
    'Estados mixtos: genealogía y definiciones':
        'De Kraepelin al índice cuantitativo, la proporción «mixta» va del 4,6 % (P160, 2026) al 62,5 % (P148, 2004) según la regla y la muestra. Con el DSM-5, el metaanálisis de 2021 da el 11,6 % de las depresiones y el 26,8 % de las manías (P674).',
    'Las seis formas mixtas de Kraepelin':
        'Tres dominios (ánimo, actividad y pensamiento) con dos polos dan ocho combinaciones: dos concordantes, la manía y la depresión, y seis formas mixtas (L13, 2007, tabla 2–13, según Kraepelin 1921).',
    'Estados mixtos en ACE: dominios fuera de sincronía':
        'Para ACE, lo mixto es el producto de dominios que varían fuera de sincronía; sus causas conocidas son las transiciones, la ciclación ultradiana y los virajes con el tratamiento, y la mayoría son idiopáticos (P76, 2019).',
    'Estados mixtos: frecuencia y síntomas, 1969–2003':
        'En 18 estudios anteriores al DSM-5, la media ponderada de manías mixtas fue del 28 % (2.497 pacientes), con un rango del 10 al 67 % según la definición (L13, 2007). En la serie de Winokur, el 57 % de los mixtos terminó en depresión.',
    'Estados mixtos: correlatos clínicos':
        'En 3.000 mujeres con TDM recurrente, el antecedente familiar de manía (OR 3,36) y el trauma infantil se asociaron a rasgos mixtos (P160, 2026). Hubo depresión mixta en el 70,8 % de 89 tentativas con depresión (P690, 2006). Son asociaciones de grupo.',
    'Lo mixto: definiciones de Kraepelin a 2008 y su curso':
        'Según la regla, son mixtas del 14 al 22 % de las manías (P501, 2001) y del 26 al 44 % de las depresiones (P510, 2004; P539, 2002). En el registro danés, la proporción crece con cada episodio en las mujeres (P503, 2008).',
    'Síntomas maníacos subumbrales en la depresión bipolar':
        'El 76,1 % de 142 episodios depresivos bipolares tuvo algún síntoma maníaco, sobre todo irritabilidad (57 %), con más intentos de suicidio (P179, 2012). En STEP-BD, dos tercios de 1.380 depresiones bipolares (P689, 2009).',
    'Depresión mixta: el umbral cambia el diagnóstico':
        'Con dos síntomas hipomaníacos, el 42,1 % de las depresiones unipolares serían mixtas; con tres, el 7,8 %; para el bipolar II, sensibilidad del 46,3 % y especificidad del 92,1 % (P213, 2001). Aceptar los síntomas solapados cuadruplica la cifra (P142, 2021).',
    'Dinámica momentánea de las configuraciones mixtas':
        'En 50 personas con dos registros al día, el 88,6 % de las entradas en lo mixto vino de estados depresivos y ninguna persona llegó a 14 días seguidos de estado mixto (P184, 2026). Es un estudio único.',
    'Rasgos mixtos: prevalencia por diagnóstico, 2017–2018':
        'Con el DSM-5 estricto, el 21,9 % de 3.099 ambulatorios tenía rasgos mixtos: 35,8 % en el bipolar II, 23,2 % en el I y 16,8 % en el TDM (P224, 2018). A lo largo del curso, en torno al 40 % (P225, 2017).',
    'Depresión mixta: la definición de Benazzi frente a la del DSM-5 (2025)':
        'En 160 episodios depresivos mayores, la definición de Benazzi halló un 48,8 % de mixtos, asociados al TB (OR 3,70) y a la ansiedad (OR 6,14); el DSM-5, un 1,9 % (P859, 2025).',
    'Especificador mixto del DSM-5 en depresiones y manías (2014–2015)':
        'Rasgos mixtos en el 26,0 % de las depresiones del TDM y en un tercio de las bipolares; con ellos, la depresión fue más grave (P956, 2015). '
        'El 39 % de los TB I recordó síntomas depresivos en su manía (P174, 2014).',
    'Rasgos mixtos del DSM-5 frente a depresión mixta de Benazzi (2015)':
        'Para separar bipolares de unipolares, Benazzi dio una sensibilidad del 55,1 % y una especificidad del 87,2 %; el DSM-5, del '
        '5,1 y el 100 %. La irritabilidad fue el síntoma más discriminante (P957, 2015).',
    'Estados mixtos: tratamiento':
        'CANMAT/ISBD 2021 no sitúa ningún fármaco en primera línea para los rasgos mixtos DSM-5 (P142). El único ECA dedicado, en la depresión unipolar mixta, favoreció a la lurasidona (MADRS −20,5 frente a −13,0; P692, 2016).',
    'Tratamiento de lo mixto: cronología de la evidencia, 2012–2025':
        'De 2012 a 2025, casi toda la evidencia procede de subgrupos post hoc; las revisiones coinciden en retirar el antidepresivo en monoterapia (P227, P230, P231). Solo la lumateperona tuvo los rasgos mixtos como objetivo primario (P232, 2025).',
    'Episodios mixtos y ciclación rápida según Fountoulakis (2015)':
        'De 27 fármacos, 10 tienen datos en el episodio mixto DSM-IV; solo el aripiprazol y la carbamazepina constan como eficaces en los componentes maníaco y depresivo (L14, 2015, datos hasta 2014).',
    'Estados mixtos según Ghaemi, 2015–2019':
        'Ghaemi estima mixtos la mitad de los episodios depresivos mayores con definiciones amplias (L05, 2015 y 2017). La síntesis de 19.198 pacientes da el 35,2 % en la depresión bipolar y el 23,8 % en la unipolar (P693, 2018).',
    'Estados mixtos graves: seis subtipos fenomenológicos (2014)':
        'En 202 mixtos graves ingresados, seis factores; el 61,9 % no era predominantemente maníaco ni depresivo (P293, 2014). Con TEC remitió el 30,5 % de 197 pacientes (P694, 2015).',
    'Caracterización clínica en dieciséis dominios':
        'Describir a cada adulto en dieciséis dominios; el atlas lo usa como lista de comprobación (P193, 2022).',
    'Cribado de bipolaridad: qué detecta cada instrumento':
        'MDQ ≥ 7: sensibilidad 0,73 y especificidad 0,90 (P19, 2000); HCL-32: 80 % y 51 % (P20, 2005). Un negativo no excluye.',
    'Escalas de gravedad y de temperamento':
        'YMRS (P22, 1978), MADRS (P23, 1979), PHQ-9 (P26, 2001), QIDS-SR16 (P24, 2003) y TEMPS-A (P28, 2005) miden intensidad o rasgo, no polaridad.',
    'Escalas psicométricas por dominio':
        'Fountoulakis reúne 46 escalas en diez dominios y advierte que ninguna confirma un diagnóstico dudoso (L14, 2015).',
    'Phelps (2016): la cuña de la hipomanía y el índice de bipolaridad':
        'La bipolaridad como continuo de cinco puntos; el índice de Sachs, con 50 puntos, dio sensibilidad 0,91 y especificidad 0,90 (L17, 2016; P924, 2015).',
    'Cribado breve y marcadores de conducta: RMS y «regla de tres»':
        'El RMS dio sensibilidad 0,88 y especificidad 0,80 para el TB I en una sola muestra (P850, 2021); la «regla de tres» aparece en el 5–30 % (P851, 2015).',
    'Marcadores de bipolaridad en el episodio depresivo':
        'BRIDGE: 16,0 % de bipolares y 47,0 % con especificador (P34, 2011); viró el 19,6 % en 17,5 años (P14, 2011).',
    'Depresión bipolar o unipolar: gradiente de gravedad y cribado':
        'La depresión es más grave en el bipolar I que en el II y en la unipolar, y empieza unos diez años antes en los bipolares (P520, 2012; P521, 2013).',
    'Depresión bipolar frente a unipolar: qué las distingue':
        'La bipolar I, más labilidad, psicosis, enlentecimiento y consumo; la unipolar, más ansiedad, agitación e insomnio; diferencias de grupo (L13, 2007).',
    'Bipolar I frente a bipolar II: diferencias clínicas':
        'El bipolar II, depresiones más crónicas y ansiosas; el I, más graves y psicóticas. Los subtipos «crían en pureza» (6,1 % frente a 1,8 %) (L13, 2007).',
    'La guía diagnóstica de la ISBD (2008)':
        'La ISBD propuso hipomanía de 2 días, polaridad predominante y suprimir el esquizoafectivo; el DSM-5 no lo adoptó (P264, 2008).',
    'Bipolaridad oculta en la depresión: el monográfico de 2005':
        'En once trabajos de 2005, la bipolaridad oculta va del 16 al 80 % según el criterio, en muestras de referencia sin enmascarar (P777–P787).',
    'Predictores de bipolaridad, marcadores y bienestar':
        'Predictores muy específicos y poco sensibles (P06, 2000); PCR alta en todas las fases (P695, 2016).',
    'Infradiagnóstico: las cifras de 1994–2000 y su alcance':
        'Hacia 2000, el 40 % de los bipolares ingresados no tenía diagnóstico previo (P202, 2000) y el 37 % se diagnosticaba de unipolar (P210, 2000).',
    'Latencias del diagnóstico bipolar: 2002 y 2022':
        'Demora mediana de 3,5 años hasta pedir ayuda y de 6,7 hasta el diagnóstico (P222, 2022); las cifras de 2002 miden otro intervalo (P223).',
    'Causas médicas y farmacológicas de síndromes afectivos':
        'La manía puede ser secundaria a fármacos, infecciones o metabolismo (P42, 1978), y en el VIH puede anunciar la demencia (P44, 2009).',
    'Diagnóstico diferencial y comorbilidad: preguntas clave':
        'Límite, TDAH, sustancias y ansiedad son diferencial y comorbilidad a la vez (P29, P30, P35, P37); se atribuye por cronología e historia.',
    'Bipolar II frente a trastorno límite: qué discrimina':
        'Discriminan la familia, el curso y la fenomenología del ánimo; no la impulsividad ni la respuesta al tratamiento (P247, 2019; P07, 2013).',
    'Límite frente a bipolar: los criterios DSM uno por uno':
        'El abandono y la identidad clasifican bien al 85 %; la inestabilidad afectiva, presente en el 60 % de los bipolares, es la que peor discrimina (P450, 2020).',
    'Bipolar y límite: solapamiento, orden de aparición y coste':
        'Límite en el 9,3 % de 5.635 deprimidos (P447, 2013); menos comorbilidad con inicio más tardío (OR 0,91; P451, 2009).',
    'TOC y trastorno bipolar: comorbilidad o síntoma del ánimo':
        'TOC en el 11–21 % de los bipolares, con síntomas episódicos que empeoran en la depresión (P460, 2014).',
    'Personalidad y límite: desarrollo, eje II y fármacos':
        'Eje II del 28,8 % en remisión (P527, 2003) al 62 % (P526, 2004); el brexpiprazol falló en el límite (P499, 2025).',
    'Psicosis, catatonía y contexto perinatal':
        'Psicosis, catatonía y periparto se registran como capas con criterios formales (N3); el esquizoafectivo no es depresión más psicosis.',
    'Psicosis cicloide (Leonhard) en el diferencial':
        'El 10,3 % de 660 psicóticos ingresados era cicloide, con escasa concordancia con DSM y CIE (κ < 0,22) (P71, 2003). Discuten la frontera de la esquizofrenia P1500 (1985) y P1501 (2020).',
    'Trastorno esquizoafectivo: estabilidad, fiabilidad y parentesco':
        'Cambia de diagnóstico el 36 % (P125, 2016); κ 0,57 y 0,50 (P126, P127); intermedio entre unipolar y esquizofrenia (P696, 2016).',
    'Psicosis en la depresión: frecuencia, polaridad y pronóstico':
        'La depresión psicótica señala el bipolar I (OR 4,61; P234, 2007), predice el viraje (P217, 2017) y peor curso (P235, 2026). Las voces surgen también fuera de los episodios (P1504, 2023).',
    'Transiciones y revisión diagnóstica':
        'Desde cualquier fase depresiva puede observarse hipomanía, manía o rasgos mixtos; los caminos son clínicos y no llevan probabilidad (P14, 2011; P18, 2005).',
    'Conversión de depresión a bipolar: tasas y predictores, 2017–2025':
        'Se convierte a bipolar entre el 2,8 % y el 22,5 % de las depresiones, según ámbito y seguimiento; el riesgo se concentra en los dos primeros años (P217–P221, 2017–2025).',
    'Conversión e incidencia: registros, comunidad y juventud':
        'Una de cada nueve depresiones hospitalizadas cambia de diagnóstico en quince años; en la comunidad, la manía acumula el 2,9 % a los 33 años (P469–P472, 2009–2024).',
    'Conversión, cribado, suicidio y cognición: cuatro metaanálisis':
        'Ningún predictor de conversión es constante (P568, 2017); el HCL-32 detecta mejor el bipolar II que el MDQ (P569, 2015); el tipo II no tiene menos suicidio (P570, 2024).',
    'Curso semanal a veinte años: bipolar I frente a bipolar II':
        'Con valoración semanal, las semanas depresivas superan a las elevadas 3 a 1 en el bipolar I y 37 a 1 en el II (P01, 2003); el II es más crónico, el I más grave.',
    'Bipolar I frente a II: tiempo en cada polo, 2001–2025':
        'Con registro diario, los dos tipos pasan unas tres veces más días deprimidos que elevados (3,8 a 1; P467, 2007); el II acumula más fases depresivas (P509, 2020).',
    'Episodios a diez años: fenotipo, comorbilidad y tratamiento':
        'En los diez años tras el episodio índice, el bipolar II tiene más episodios depresivos y el I más episodios ciclados (P178, 2003; P700, 2010).',
    'Edad de inicio: de 28 a 22 años de media, con tres modas':
        'Los estudios posteriores a 1990 sitúan el inicio unos seis años antes que los anteriores; el descenso mezcla cohorte y definición (L13, 2007).',
    'Polaridad predominante y depresión bipolar o unipolar':
        'La polaridad predominante describe hacia qué polo tiende un curso bipolar (P61, 2006; P62, 2014); la guía probabilística de la ISBD orienta la sospecha en una depresión (P63, 2008).',
    'Polaridad predominante: reglas y continuo de cinco fenotipos':
        'Contando la proporción de episodios de cada polo, unipolares y bipolares caben en un eje de cinco fenotipos; las prevalencias son estimaciones de los autores (P203, 2024).',
    'El primer episodio anticipa la polaridad predominante':
        '78 de 83 pacientes con predominio de un polo habían empezado por ese polo, en 128 ingresados y con diseño retrospectivo (P204, 2025).',
    'Polaridad de inicio y predominante a lo largo de la vida':
        'Dos de cada tres TB I debutan con depresión (P236, 2009); el 59,4 % de 101 mayores de 50 años no tiene polaridad predominante (P238, 2025).',
    'Polaridad predominante: cohortes, definiciones y contradicciones':
        'La polaridad indeterminada va del 33,6 % al 12,3 % según la regla (P291, 2021); el riesgo suicida de la maníaca se contradice entre cohortes (P287–P289).',
    'Ciclación rápida: prevalencia, curso, sexo y tiroides':
        'Cicla rápido el 18,1 % en el momento del estudio y el 31,5 % a lo largo de la vida; siete de cada diez son mujeres y suele ser transitoria (L14, 2015).',
    'Patrón estacional: criterios y picos del año':
        'La depresión bipolar tiende a un pico otoñal e invernal y la manía al verano; el especificador estacional del DSM es más amplio que el TAE (L13, 2007).',
    'Ciclación rápida y estación: concepto, tratamiento y fenotipos':
        'El 44,6 % de 1.702 pacientes refirió un patrón estacional, asociado al bipolar I y al inicio precoz (OR 1,29; P475, 2026); el concepto, en P11 (2008).',
    'Ciclación rápida: qué tratamientos tienen pruebas (2015–2022)':
        'Pocas pruebas sólidas para casi todos los fármacos (P857, 2022); mantener el antidepresivo dio 3,14 frente a 1,17 episodios al año (P858, 2015).',
    'Riesgo de un nuevo episodio tras el episodio índice':
        'El riesgo se concentra en el primer año y es 2,17 veces mayor con síntomas subsindrómicos (P180, 2017); en STEP-BD recae el 48,5 % en dos años (P697, 2006).',
    'Pródromos, sueño y ritmos':
        'El 80 % identifica algún pródromo y el sueño es el más constante antes de la manía (P52, 2003); enseñar a reconocerlos reduce un 30 % las recaídas maníacas (P55, 1999).',
    'Viraje entre estados: disparadores y modelos':
        'Los disparadores empujan sobre todo hacia la manía; la privación de sueño viró al 4,85 % a manía en Milán (P701, 1999), no al «hasta 30 %» de la revisión (P185, 2015).',
    'Residuo funcional y cognitivo entre episodios':
        'En eutimia persisten déficits en las 11 medidas (d 0,26–0,63; P57, 2013); la depresión subsindrómica incapacita (P58, 2005); FAST mide la función (P59, 2007).',
    'Funcionamiento, cognición y síntomas residuales en la eutimia':
        'En remisión, el 79,8 % conserva algún síntoma residual con umbral de 1 punto (P295, 2021); la función va por detrás de la recuperación sintomática (P294, 2017).',
    'Cognición por dominio y fase: tamaños del efecto':
        'En eutimia, atención, memoria verbal diferida y función ejecutiva siguen entre 0,4 y 0,9 DE por debajo; los familiares sanos, 0,13–0,51 (L14, 2015).',
    'Cognición y tratamiento: litio, antipsicóticos y otros fármacos':
        'El litio enlentece la velocidad psicomotora (d 0,62), con efecto global pequeño (0,30); el topiramato afecta a la cognición; ninguno la mejora (L14, 2015).',
    'Pruebas neuropsicológicas por dominio':
        'Doce dominios cognitivos con las pruebas que el autor considera más útiles; es un inventario, no una batería validada para el TB (L14, 2015).',
    'Cognición en el bipolar I y el II, y su peso en la función':
        'Múnich y Oslo discrepan sobre el bipolar II (P576, P577, 2008); la cognición se asocia con la función cotidiana con r = 0,27 (P578, 2012).',
    'Discapacidad psicosocial según el nivel de síntomas':
        'La discapacidad sube con cada nivel depresivo; la hipomanía subsindrómica del bipolar II no incapacita; sin síntomas, casi normal (P58, 2005).',
    'Resultado a largo plazo: pocas remisiones completas':
        'En el primer episodio, 98 % de recuperación sindrómica y 43 % funcional (L13, 2007); en Zúrich, el 76 % había muerto a los 34–38 años de seguimiento (P702, 2002).',
    'Carga social, funcionamiento y factores protectores':
        'La RME de suicidio es 14,4 (P666, 2015) y el «30–60 veces» no se sostiene; en Dinamarca se suicidó el 7,77 % de los varones con TB (P667, 2011).',
    'Carga social: empleo, estudios e ingresos a lo largo de la vida':
        'A los 30 años está fuera del mercado laboral el 62 % de quienes ingresaron por TB antes de los 25, frente al 19 % de la población (P536, 2019).',
    'Descendencia de alto riesgo y estadios':
        'Solo la manía subumbral predijo el primer episodio (HR 7,57; P172, 2015); el curso va de antecedentes inespecíficos a la depresión y a la manía (P173, 2019); 32 % de trastorno grave a los 20 años (P703, 2014).',
    'Pródromo dimensional en descendencia de riesgo':
        'Labilidad, ansiedad-depresión y manía subumbral predicen el inicio: 49 % frente a 2 % según el perfil (P181, 2016); el pródromo dura 27,1 meses de media (P704, 2016).',
    'Del DSM-I al DSM-5: cómo se definió el trastorno bipolar (1952–2013)':
        'El DSM-III (1980) pasó de la recurrencia a la polaridad como eje y creó criterios por episodio; el DSM-5 (2013) añadió actividad o energía al criterio A (P953, 2016).',
    'DSM-5 y el borrador de la CIE-11: convergencias y divergencias (2014)':
        'Ambos exigen actividad o energía y separan bipolares de depresivos; la CIE-11 beta conserva el episodio mixto y no recoge el espectro subumbral. Kappa del TB I de 0,56 en los ensayos de campo del DSM-5 (P952, 2014).',
    'Energía o actividad en el criterio A: cuántos diagnósticos se pierden':
        'Exigir a la vez ánimo alterado y actividad o energía pierde entre un tercio y la mitad de las elevaciones en corte transversal, y casi ninguna en el diagnóstico de por vida (P951, 2021).',
    'AREDOC: criterios bipolares reescritos con datos de pacientes (2020)':
        'Criterios redactados desde los síntomas que afirman los pacientes; el número de ítems no separó el TB I del TB II, y la psicosis queda como única frontera (P950, 2020).',
    'Hipomanía con antidepresivos: ¿efecto adverso o bipolaridad? (2004)':
        'En unipolares tratados, el viraje es inferior al 1 % con ISRS y tricíclicos, menos que la conversión espontánea (mediana del 9,7 %): quien vira sería bipolar (P955, 2004).',
    'El DSM-5 en los trastornos del ánimo: logros y huecos (2018)':
        'El DSM-5 añade la energía al criterio A y el especificador mixto; quedan abiertas la frontera entre TB I y TB II, que no depende de síntomas, y la de las hipomanías breves con el TDM (P964, 2018).',
    'La melancolía como trastorno propio: la propuesta de 2010 para el DSM-5':
        'Diecisiete autores propusieron separar la melancolía: afecto no reactivo, alteración psicomotora, no supresión con dexametasona y mejor respuesta a tricíclicos y TEC; el DSM-5 la mantuvo como especificador (P963, 2010).',
    'Criterios de riesgo bipolar (BAR) a diez años (2008–2023)':
        'De 28 jóvenes BAR, 8 desarrollaron un TB I o II en unos once años, frente a ninguno de 32 controles; hubo tantas transiciones en la segunda mitad del seguimiento como en la primera (P954, 2023).',
    'TB no especificado en jóvenes: cinco años de seguimiento (COBY, 2011)':
        'De 140 jóvenes con TB no especificado, el 45 % pasó a TB I o II en unos cinco años (mediana, 58 semanas); el antecedente '
        'familiar de manía o hipomanía fue el predictor más fuerte (HR 3,08; P958, 2011).',
    'Síntomas maníacos subumbrales en adolescentes deprimidos (2021)':
        'En 598 adolescentes ingresados por depresión, la YMRS fue de 14,4 y 13,8 en el TB I y el TB II frente a 8,2 en el TDM; '
        'actividad motora e hipersexualidad separaron mejor (P961, 2021).',
    'Riesgo de bipolaridad: criterios BAR y treinta años de seguimiento':
        'Convirtió a manía el 22,7 % del grupo BAR frente al 0,7 % (P866, 2010); a 30 años, el 2,5 % desarrolló un TB, predicho por la persistencia de los síntomas (P867, 2025).',
    'Estadiaje tridimensional MNF del consenso ISBD':
        'Notación de la ISBD en tres dimensiones (ánimo, psicopatología no afectiva y función), cinco estadios cada una y posible retroceso; sin validar (P182, 2026).',
    'Estadificación: cinco modelos alineados por fase':
        'Berk, Kapczinski, Cosci y Fava, Post y Frank coinciden en el riesgo y la fase tardía y difieren en el pródromo y la recurrencia (L14, 2015).',
    'Estadificación: qué cambia en cada fase y qué la sostiene':
        'Al principio, buena respuesta y sin discapacidad; al final, refractariedad. La olanzapina respondió en el 52–69 % con 1–5 episodios y en el 29–59 % con más (L14, 2015).',
    'Estadiaje: del marco teórico a la utilidad clínica (Berk, 2017)':
        'Ruta predecible y tratamiento por estadio (P865, 2017); dos revisiones sistemáticas hallan una validez aún escasa (P893, 2024; P894, 2015).',
    'Consensos de la ISBD: curso, estados mixtos y precursores':
        'Tres consensos de la ISBD: nueve términos de curso (P566, 2009), lo mixto como dimensión (P565, 2013) y siete precursores de valor predictivo desconocido (P567, 2019).',
    # Cap. 8 (v4.12)
    'Antidepresivos en el bipolar: la regla de Fountoulakis (2008)': 'La regla de 2008 (nunca en monoterapia; viraje del 14 frente al 25\xa0%) se contrasta con los datos posteriores: registro sueco, ensayos y series de ciclación (P206, 2008; P38, 2014; P212, 2004).',
    'Viraje con antidepresivos: lo que miden ensayos y observación': 'Viraje del 3,8\xa0% con antidepresivo frente al 4,7\xa0% con placebo en los ensayos (P212, 2004); en la observación, 20–25\xa0% con ISRS y 30–60\xa0% con tricíclicos (L02, 2006).',
    'Viraje con antidepresivos: revisión de 2026 y jóvenes en riesgo': 'Veintinueve estudios: más viraje en el TB que en el TDM, con tricíclicos (33,7\xa0% en ingresados), venlafaxina y monoterapia (P904, 2026); en jóvenes de riesgo, cautela de experto (P905, 2020); en adolescentes con depresión unipolar, la asociación entre ISRS y manía no se mantuvo con variable instrumental (P1491, 2025).',
    'Antidepresivos, activación y reclasificación': 'Manía del 12,5\xa0% con antidepresivo frente al 7,5\xa0% (P39, 2010); HR 2,83 en monoterapia (P38, 2014); en la depresión unipolar, HR 1,34 con ISRS (P706, 2015).',
    'Curso 11 · Exposición, síntomas y reevaluación': 'Curso 11: decide lo que ocurre al cesar la exposición; un síndrome completo que persiste cuenta para el diagnóstico (N4). Cronologías por sustancia (P45–P51).',
    'Curso 12 · Reclasificación tras hipomanía observada': 'Curso 12: una hipomanía observada reclasifica dos depresiones previas; conversión del 3,9\xa0% el primer año (P568, 2017) y del 7,4\xa0% en 15 años tras un ingreso (P469, 2020).',
    'Curso 13 · Activación asociada al tratamiento': 'Curso 13: la activación que cede al retirar el antidepresivo no basta (N4); manía con HR 2,83 en monoterapia y 0,79 con eutimizante (P38, 2014).',
    'Antidepresivos y ciclación rápida: de la sospecha a la medida': 'Ciclación atribuida al antidepresivo en el 23–35\xa0% de series terciarias (P202, P210, 2000); en STEP-BD, continuarlo triplicó las depresiones de los cicladores rápidos (P705, 2010).',
    'Antidepresivos en el trastorno bipolar: cifras fechadas, 2001–2019': 'Recuperación duradera del 23,5\xa0% con antidepresivo añadido frente al 27,3\xa0% con placebo (P256, 2007); sin beneficio en 15 estudios (P257, 2011) ni en mantenimiento (P258, 2008).',
    'Duración del ensayo y depresión bipolar: 6 frente a 8 semanas': 'El aripiprazol separó del placebo hasta la semana 6, no en la 8 (P250, 2008); la duración del ensayo se asoció con la respuesta al placebo, del 39,2\xa0% (P707, 2015).',
    'Periparto: ventana, riesgo y vigilancia': 'Recaída posparto del 35\xa0%; en el TB, 66\xa0% sin profilaxis y 23\xa0% con ella (P41, 2016); máximo riesgo de ingreso entre los días 10 y 19 tras el parto (RR 7,31; P662, 2006).',
    'Curso 14 · Periparto': 'Curso 14: manía con psicosis en las dos semanas tras el parto y depresión posterior; la urgencia se planifica antes del parto (P40, 2014; P41, 2016).',
    'Sustancias emergentes, chemsex y episodios afectivos': 'Metanfetamina, 13\xa0% con cribado positivo de psicosis (P45, 2006); retirada de GHB, inicio a las 1–6 h (P46, P47); cannabis, OR 2,97 para síntomas maníacos (P50, 2015).',
    'Patología dual: psicosis, ánimo y consumo de sustancias': 'Solo hay ensayos en psicosis por cannabis y metanfetamina, sin preferencia de antipsicótico (P306, 2025); la guía canadiense pide tratamiento integrado (P304, 2017).',
    'Comorbilidad bipolar: alcohol y ansiedad, con su fecha': 'Alcohol en el 46\xa0% del TB I del ECA (L13, 2007) y en el 42\xa0% de los pacientes en tratamiento (P657, 2015); ansiedad de por vida, 45\xa0% (P659, 2016).',
    'Comorbilidad psiquiátrica: tasas agrupadas, actuales y de por vida': 'Otro trastorno mental en el 64,5\xa0%; la ansiedad pasa del 13,9\xa0% actual al 41,8\xa0% de por vida. Medias ponderadas, no metaanálisis (L14, 2015).',
    'Comorbilidad médica: tasas agrupadas y comparación con la población': 'Comorbilidad médica en el 48,7\xa0% y síndrome metabólico en el 29,5\xa0%; hepatitis C casi diez veces más que en la población (L14, 2015). En ingresados con trastorno mental grave, cada sistema orgánico afectado se asoció a más mortalidad (HR 1,46; P1496, 2026).',
    'Rasgos límite elevados y trayectorias de consumo': 'Rasgos límite en el 45,5\xa0% por cuestionario (P188, 2027) y trastorno límite en el 21,6\xa0% por diagnóstico (P708, 2016); seguir con el alcohol, OR 3,51 de recaída (P187, 2021).',
    'Impulsividad rasgo: del bipolar a la agresión y el consumo': 'Impulsividad rasgo elevada entre episodios y en hermanos sanos (P532, 2012); con trastorno antisocial, la gravedad se suma (P477, 2010).',
    'Sustancias en el bipolar: cifras basales y riesgo de sobrediagnóstico': 'Hacia 2000, abuso de sustancias en torno al 60\xa0% de los ingresados por manía (P529, 2001); solo 9 de 21 consumidores con diagnóstico bipolar lo confirmaron en la SCID (P480, 2007).',
    'Trastornos de la personalidad en el bipolar I': 'Algún trastorno de la personalidad en el 22–62\xa0% del bipolar I (once estudios, 1990–2003); el estado infla la cifra: 53\xa0% en manía, 45\xa0% en eutimia (L13, 2007).',
    'Estrés de minorías: personas LGTB y salud mental': 'Intento de suicidio 2,47 veces más frecuente en personas LGB (P68, 2008); la discriminación por orientación precedió a más síntomas maníacos (IRR 1,36; P709, 2025).',
    'Apoyo social y emoción expresada: predictores del curso': 'En once estudios (1985–2004), poco apoyo social y emoción expresada alta predijeron más depresión, no más manía (L13, 2007).',
    # Cap. 9 (v4.13)
    'Infancia y adolescencia': 'Espectro bipolar en el 3,9\xa0% de los jóvenes y bipolar I en el 0,6\xa0% (P710, 2019); en TEAM respondió el 68,5\xa0% con risperidona frente al 35,6\xa0% con litio (P92, 2012).',
    'Curso 15 · Inicio en la adolescencia: manía mixta y ciclación': 'Curso 15: manía mixta en el 97,5\xa0%, ciclación diaria en el 99,3\xa0% y psicosis en el 77,1\xa0%; la risperidona casi duplicó la respuesta del litio, con más peso y prolactina (P92, 2012).',
    'Manía en la infancia: síntomas y paso de la depresión': 'La manía infantil se reconoce frente a la conducta normal de la misma edad; el paso de la depresión infantil a bipolar va de menos del 1\xa0% al 49\xa0% según la muestra (L13, 2007).',
    'Manía pediátrica: comorbilidad en siete muestras': 'En siete muestras clínicas (1997–2003), TDAH en el 21–93\xa0% y negativista desafiante en el 38–100\xa0%; casi ningún niño tenía solo manía (L13, 2007).',
    'Manía pediátrica: lo que se sabía de los fármacos en 2007': 'En 2007 solo el litio tenía autorización pediátrica, desde los 12 años; los ensayos con placebo eran pocos, pequeños y con resultados mixtos (L13, 2007).',
    'Edad avanzada: manía en mayores de 60 años': 'GERI-BD: respuesta del 79\xa0% con litio y del 73\xa0% con divalproato en mayores de 60 años (P94, 2017); la ISBD asocia litemias de 0,82–1,00 con más efectos adversos (P711, 2026).',
    'Edad de inicio, edad avanzada y sexo: cómo cambia la presentación': 'Con un primer ingreso después de los 50 años, menos manía psicótica y más depresión grave con psicosis (32,0\xa0% frente a 17,0\xa0%; P533, 2006); el inicio antes de los 18 años trae más episodios mixtos (P534, 2006).',
    'Curso 16 · Manía de inicio tardío tratada con litio': 'Curso 16: manía tardía tratada con litio a 0,80–0,99 mEq/L durante 9 semanas; solo ese tramo tiene base empírica (P94, 2017). Riñón e interacciones condicionan la litemia (D01, N12).',
    'Embarazo y lactancia: litio y antipsicóticos': 'Con litio en el primer trimestre, malformaciones mayores del 7,4\xa0% frente al 4,3\xa0% (P95, 2018) y cardiacas con gradiente por dosis (RR 1,65; P712, 2017); atípicos ajustados, RR 1,05 (P96, 2016).',
    'Comorbilidad médica y carga metabólica': 'Síndrome metabólico en el 32,6\xa0% del trastorno mental grave (P97, 2015); incidencia cardiovascular con HR 1,78 y muerte cardiovascular con HR 1,85 (P713, 2017).',
    'Mortalidad por todas las causas y por causa específica (2023)': 'Mortalidad total doble (RR 2,02), suicida 11,69 veces y natural 1,90 veces; el cáncer no difiere (P860, 2023). Unos 12,9 años de vida perdidos (P895, 2022).',
    'ISBD: el trastorno bipolar pediátrico y el vínculo vascular': 'La ISBD dio por atenuada la disputa sobre la irritabilidad infantil (P573, 2017) y pidió estudiar el vínculo vascular, grande y constante (P575, 2020); son revisiones de expertos.',
    'Heredabilidad y arquitectura genética': 'Heredabilidad del 58\xa0% en familias suecas (P104, 2015) y del 60,4\xa0% en gemelos (P714, 2019); los SNP comunes explican el 17–29\xa0% (P105, 2013) y hay 64 loci (P106, 2021).',
    'Gemelos y adopción: de dónde sale la heredabilidad': 'Concordancia media del 79\xa0% en monocigóticos y del 17\xa0% en dicigóticos (h² 0,74; L13, 2007); en gemelos finlandeses con SCID, 0,43 y 0,06, con h² de 0,93 (P715, 2004).',
    'Mapa de calor de la correlación genética entre trastornos': 'Correlación genética por SNP del bipolar con la esquizofrenia (0,68) y con la depresión mayor (0,47); en familias, el orden se invierte (P105, 2013; P104, 2015).',
    'Bipolar y esquizofrenia: lo compartido y lo propio (PGC, 2018)': 'Bipolar y esquizofrenia comparten 114 loci y se separan en pocos; la carga poligénica de la esquizofrenia es mayor en el TB con psicosis (P852, 2018).',
    'Genómica multiancestral del trastorno bipolar': '298 loci en 158.036 casos; la puntuación poligénica explica el 9,0\xa0% de la varianza (AUC 0,70) y aún no tiene utilidad clínica; el autoinforme acerca la muestra al bipolar II (P183, 2025).',
    'Genética compartida y neuroimagen': 'Un clasificador de RM funcional predijo la conversión a bipolar sin validación externa (P114, 2024); en ENIGMA, ventrículos mayores e hipocampo menor con efectos pequeños (P716, 2016).',
    'Ventrículos y surcos: los metaanálisis clásicos': 'Más dilatación ventricular (0,437) y más prominencia de surcos (0,421) en los trastornos del ánimo que en los controles, menos que en la esquizofrenia (Elkis 1995, en L13, 2007).',
    'Marcadores en investigación: autorregistro diario y neuroimagen': 'La variabilidad diaria del ánimo separó el TB del límite (P297, 2016), pero no de la depresión unipolar (P717, 2025); la red de recompensa clasificó al 69\xa0% (P299, 2021).',
    'Eje microbiota-intestino-cerebro en la depresión bipolar': 'Microbiota, metabolitos séricos y conectividad cambian juntos en la depresión bipolar sin medicación; estudio transversal, sin grupo unipolar ni validación externa (P205, 2022).',
    'Marco transdiagnóstico y biomarcadores candidatos, 2019–2026': 'En 111 estudios «transdiagnósticos», calidad baja y definición inconsistente (P286, 2019); un perfil de citocinas compartido entre diagnósticos (P718, 2016).',
    'Biología del curso: poligenicidad, inflamación y sistemas dinámicos': 'Tres líneas sin aplicación clínica: pleiotropía entre bipolar, cerebro y metabolismo (P546, 2026), PCR y respuesta al celecoxib (P545, 2023) y atractores dinámicos (P543, 2024).',
    'Respuesta al litio y biomarcadores digitales': 'Un locus del cromosoma 21 se asocia a la respuesta al litio (P107, 2016); la actigrafía muestra menos actividad en todas las fases (P108, 2017); no hay test clínico.',
    'Moduladores y tratamiento: capa separada': 'Moduladores como preguntas clínicas; afinidad no es ocupación ni respuesta (N5, P15).',
    'Intervenciones psicosociales: línea y nivel de evidencia': 'Psicoeducación en primera línea de mantenimiento (nivel 2); las adyuvantes reducen las recurrencias en torno a un 15\xa0% y ninguna tiene datos en manía aguda (P91, 2018).',
    'Psicoterapias (1): psicoeducación y terapia cognitivo-conductual': 'Psicoeducación de grupo (Colom 2003) y TCC individual (Lam 2003) redujeron las recaídas; el ensayo mayor, Scott 2006, con 253 pacientes, fue negativo (L13, 2007).',
    'Psicoterapias (2): ritmos sociales y familia': 'La terapia familiar redujo las recaídas frente al manejo de crisis y la terapia individual; la IPSRT alargó el tiempo sin episodio (Frank 2005; L13, 2007).',
    'Ritmos sociales en la práctica: de Pittsburgh a Tanta (1997–2024)': 'La IPSRT regularizó la rutina sin cambiar más los síntomas (P897, 1997); dos ensayos de 44 y 60 pacientes añaden mejoría a corto plazo (P899, 2020; P900, 2024).',
    'Psicoterapias a examen: la polémica NICE (2016) y la red de 2017': 'La crítica a NICE halló metaanálisis de pocos ensayos (P901, 2016); en la red de 41 ECA, solo las dirigidas a cuidadores redujeron las recaídas (RR 0,61; P903, 2017); en otro metaanálisis, también las individuales (RR 0,66; P1493, 2016).',
    'Cronoterapia: privación de sueño, avance de fase y luz': 'La privación de sueño mejora en horas a cerca del 60\xa0% de los deprimidos y el 80\xa0% recae tras dormir; luz, litio o avance de fase prolongan el efecto (L13, 2007). En 80 deprimidos bipolares, la respuesta varió con el genotipo HTR2A (P1495, 2008).',
    'Cronoterapia: revisión y recomendaciones de la ISBD (2019)': 'La ISBD apoya la luz brillante y la IPSRT; la privación de sueño respondió en el 43,9–59,4\xa0%; oscuridad y TCC del insomnio, un ensayo cada una (P853, 2019).',
    'Cómo leer la evidencia farmacológica': 'La ocupación D2 de la asenapina cae del 79\xa0% al 38\xa0% en 12 horas (D11); en 38 ensayos de manía, más centros, más respuesta al placebo (P719, 2011).',
    'Cuando los ensayos discrepan: cómo razona una guía': 'Litio y lamotrigina siguen en primera línea en la depresión bipolar I pese a ensayos negativos: litemias bajas, titulación larga y ensayos fallidos pesan (P91, 2018).',
    'El termómetro de discrepancia: cómo se lee una contradicción': 'Prevalece el nivel más alto y, a igual nivel, lo más reciente: los datos individuales (RR 1,27; P349, 2009) prevalecen sobre los ensayos de lamotrigina (P348, 2008).',
    'Qué es un estabilizador: el criterio de Ghaemi, 2001–2022': 'Para Ghaemi, estabilizador es lo que previene: cuatro en 2008 (L01); en 2019 retira la preferencia por la lamotrigina (L03) y en 2022 separa síntoma y enfermedad (P246).',
    'Tratar el espectro medio según Phelps (2016)': 'Phelps propone en el espectro medio lamotrigina primero y litio a dosis bajas, con litemias de 0,7 mEq/L o menos; casi no hay ensayos en ese tramo (L17, 2016).',
    'Farmacología del TB: mapa de autorizaciones': 'Quince principios activos en tres fases; lurasidona, cariprazina y olanzapina-fluoxetina tienen ensayos positivos en depresión, pero en España están fuera de ficha (D01–D13).',
    'Guías de 1994 a 2014: quién, cuándo y con qué ideas': 'Hasta 2014, 52 algoritmos oficiales; la APA de 1994 ponía el litio primero en todas las fases y la de 2002 suprimió el término «estabilizador» (L14, 2015).',
    'NICE, CANMAT/ISBD y WFSBP en 2014: fase por fase': 'En 2014 coincidían en pocos fármacos; NICE pesa el coste y la WFSBP los efectos adversos (L14, 2015).',
    'Guías WFSBP y CINP, 2002–2020: método y evolución': 'La WFSBP pasó a seis niveles en 2009 y la CINP de 2017 solo admitió ensayos aleatorizados; con AGREE II, rigor medio del 46,8\xa0% en 14 guías (P720, 2015).',
    'WPA 2002: tratamiento, sexo y edad, psicoterapia y costes': 'En 2002 solo la lamotrigina tenía evidencia consistente en la depresión bipolar (L15); en 2015, el TB I costaba 202.100 millones de dólares en EE. UU. (P721, 2018).',
    'Posición en las guías por fase': 'Quetiapina, primera línea en las cuatro columnas; «sin línea» no desaconseja (D01–D13).',
    'Jerarquía CANMAT/ISBD 2018: depresión bipolar I y mantenimiento': 'La jerarquía de 2018 ordena cada línea por eficacia en todas las fases, seguridad, tolerabilidad y viraje; en 2023 sube la cariprazina (P91, 2018; P201, 2023).',
    'Primera línea según la población: lo que cambia y lo que no': 'La lurasidona, primera línea en la depresión bipolar I, no figura en el II; con rasgos mixtos ningún fármaco alcanza la primera línea (P91, 2018; P142, 2021).',
    'Guía de la British Association for Psychopharmacology, 2016': 'En la depresión bipolar, NICE (2014) ofrece fluoxetina con olanzapina o quetiapina y la BAP, quetiapina, lurasidona u olanzapina; ambas, litio a largo plazo (P300, 2016).',
    'Guía RANZCP 2020: acciones, elecciones y alternativas por fase': 'Estabilizadores primero en la depresión; olanzapina fuera por riesgo metabólico (P136, 2020).',
    'Mapa de metro de las guías, 2002–2026: ediciones y cambios de línea': 'Quince cambios fechados en siete organismos: la asenapina entra en primera línea en 2013 y la cariprazina en 2018, y en la depresión en 2023 (P323; P91; P201).',
    'Antes de elegir: un mapa de preguntas, no un algoritmo': 'Ocho preguntas antes de elegir, cada una con su página: de la fase a la seguridad.',
    'Manía aguda: magnitud comparada': 'En 2011, diez de trece fármacos superaron al placebo, de −0,56 a −0,20; lamotrigina, gabapentina y topiramato, no (P83). Después se suman cariprazina, paliperidona y tamoxifeno (P559, 2022) e iloperidona (P1442, 2024).',
    'Fase aguda: número necesario a tratar': 'NNT brutos de 3,8 a 7,1 en la manía y de 3,4 a 25 en la depresión; en la red de P85, 5 con lurasidona y 12 con cariprazina (P85, 2021).',
    'Manía aguda: ensayos frente a placebo y respuesta': 'En 2007, nueve fármacos con ensayos frente a placebo en manía aguda; respondió el 49\xa0% con litio y el 25\xa0% con placebo; en 21 ensayos, placebo del 31,2\xa0% (P722, 2007).',
    'Manía aguda: grados de evidencia por fármaco según Fountoulakis (2015)': 'En 2014, trece fármacos con grado A en la manía; el grado global no informa de los dominios: el litio es A global y «No» en síntomas psicóticos (L14, 2015).',
    'Depresión bipolar: qué separa del placebo': 'Siete opciones superan al placebo en la depresión bipolar, de olanzapina-fluoxetina (0,41) a lamotrigina (0,16) (P84, 2023); aripiprazol y ziprasidona, negativos. En el bipolar II han superado al placebo quetiapina (P1444, 2008) y lumateperona (P266, 2021); en su forma mixta, también ziprasidona, en un ensayo pequeño (P254, 2012).',
    'Depresión bipolar: ensayos frente a placebo y litio': 'Hasta 2005, 31 ensayos con placebo (3.005 pacientes) en nueve fármacos (L13, 2007); en 2014, olanzapina-fluoxetina encabezó el efecto en 29 ECA (P723, 2014).',
    'Depresión bipolar aguda: grados de evidencia según Fountoulakis (2015)': 'En 2014, grado A en la depresión solo para fluoxetina, lurasidona, olanzapina-fluoxetina y quetiapina; litio en monoterapia aguda, «Neg» (L14, 2015).',
    'Metaanálisis en red: manía (2022) y depresión bipolar (2024)': 'Trece fármacos superaron al placebo en la manía (P559, 2022) y los cinco antipsicóticos aprobados por la FDA en la depresión; la lumateperona, no en remisión (P560, 2024).',
    'Depresión bipolar: el modelo de círculos de Fountoulakis': 'Hipótesis inductiva: recaptación de noradrenalina y 5-HT1A en el centro; la recaptación de serotonina no explica el efecto (P322, 2012; P328, 2015).',
    'Perfil de receptores de los tratamientos con y sin eficacia en la depresión bipolar': 'Las dianas más frecuentes en los tratamientos eficaces fueron α1, D1 y H1 (71 puntos de diferencia), con solo dos tratamientos eficaces en el cálculo (P328, 2015).',
    'Mantenimiento: prevención por polaridad': 'En 41 ECA de mantenimiento, la superioridad se estima por polo (P87, 2021); el litio supera a los anticonvulsivos en la manía (RR 0,66; P88, 2014).',
    'Índice de polaridad de los tratamientos de mantenimiento': 'Índice de polaridad de 12,09 con risperidona a 0,40 con lamotrigina (P89, 2012); en 653 pacientes, la prescripción no lo siguió (P90, 2021).',
    'Brújula preventiva: manía frente a depresión': 'Quetiapina sobre la diagonal (HR 0,29 y 0,30); aripiprazol y asenapina, hacia la manía; quetiapina tras depresión, hacia la depresión (D05, D09, D11).',
    'Mantenimiento: polaridad prevenida y viraje según Fountoulakis (2015)': 'En 2014, solo litio, lamotrigina, olanzapina y quetiapina prevenían las dos polaridades en monoterapia, casi siempre con muestras enriquecidas (L14, 2015).',
    'Mantenimiento: tiempo hasta la recaída y NNT': 'Con retirada enriquecida, la recaída con placebo es alta (80,1\xa0% en Tohen 2006) y abarata el NNT; añadida, solo la quetiapina redujo ambos polos (P724, 2017).',
    'Profilaxis: ensayos frente a placebo y fuerza de la evidencia': 'Hasta 2006, 26 ensayos con placebo (3.720 pacientes), 17 de litio (L13, 2007); en la práctica británica, el litio fue la monoterapia más duradera (P725, 2016).',
    'Curso 17 · Mantenimiento con litio: antes y después': 'Con litio desaparecen las manías y queda una depresión subumbral (RR 0,52 y 0,78; P88, 2014); prevenir la depresión exige más litemia (P561, 2022).',
    'Curso 18 · Lamotrigina: titulación y prevención depresiva': 'La titulación deja seis semanas sin dosis eficaz; la lamotrigina espacia las depresiones y protege menos de la manía (RR 2,13; D04; N15, 2025).',
    'Lamotrigina y anticonvulsivos: qué es un eutimizante': 'Añadida, la lamotrigina mejora poco la depresión y previene algo frente al placebo, sin superar al litio (P483, 2024); «eutimizante» sigue sin definición aceptada.',
    'Perfil receptorial y mecanismos': 'Asenapina con afinidad subnanomolar serotoninérgica; cariprazina prefiere D3 (pKi 10,1 frente a 9,3); la norquetiapina aporta la inhibición de NET (D05, D06, D10, D11).',
    'Mecanismos de los antibipolares: el modelo de Kato (2022)': 'Kato: el litio actuaría sobre el calcio, los antiepilépticos sobre la excitabilidad y los antipsicóticos antidepresivos sobre 5-HT7; sin prueba clínica (P856, 2022).',
    'Ocupación D2 y exposición en el tiempo': 'Los umbrales de Kapur (65, 72 y 78\xa0%) proceden de haloperidol en psicosis; la ocupación de asenapina cae del 79\xa0% al 38\xa0% en 15 h (D11, D13).',
    'Titulación: cuánto se tarda en llegar a la dosis de referencia': 'Lamotrigina: seis semanas hasta 200 mg/d, la mitad con valproato; quetiapina XR: 600 mg/d el segundo día; DDCAR: unas tres semanas al equilibrio (D04, D05, D10).',
    'Interacciones que cambian la exposición': 'La carbamazepina reduce un 73\xa0% el AUC del aripiprazol y el valproato casi duplica la semivida de la lamotrigina; al retirarlos, el efecto se invierte (D02, D03).',
    'Monitorización: qué se controla y cuándo': 'NICE: litemia semanal hasta estabilizar y trimestral el primer año; con antipsicóticos, peso semanal seis semanas y control metabólico en la semana 12 (D01; D05–D11).',
    'Seguridad: alertas por fármaco y carga motora': 'Acatisia del 27,5\xa0% y del 21,4\xa0% con aripiprazol en depresión (D09); con haloperidol, NND de acatisia de 4 en la manía frente a 7 en la esquizofrenia (P677, 2008).',
    'Seguridad, tolerabilidad y viraje por fármaco': 'Viraje importante con tricíclicos y anfetaminas; más carga en el mantenimiento con clozapina, olanzapina y haloperidol; poliuria con litio hasta en el 70\xa0% (P91, 2018).',
    'Antipsicóticos en depresión bipolar: NNT y juicio de experto': 'NNT de respuesta de 4 con olanzapina-fluoxetina, 5 con lurasidona, 6 con quetiapina, 7 con lumateperona y 10 con cariprazina; Ghaemi señala sesgos de diseño (L03, 2019).',
    'Carga metabólica y endocrina comparada': 'Peso frente a placebo de 2,88 kg con olanzapina a 0,20 con aripiprazol (P85, 2021); síndrome metabólico en el 37,3\xa0% de 6.983 pacientes (P671, 2013).',
    'Peso y metabolismo de cuatro antipsicóticos nuevos (2012)': 'Riesgo de ganar al menos un 7\xa0% de peso: asenapina 4,09, iloperidona 3,13 y paliperidona 2,17; lurasidona, no significativo (P587, 2012).',
    'Adherencia: cuánto se abandona el litio y por qué': 'Deja el litio entre un cuarto y la mitad (mediana del 42\xa0%); los pacientes lo atribuyen al control del ánimo, y los clínicos, a que se sienten bien (L13, 2007).',
    'Litio, productividad y creatividad': 'De 30 artistas y escritores con litio, el 57\xa0% produjo más y el 23\xa0% menos, y el 17\xa0% lo dejó; no hay estudios controlados (L13, 2007).',
    'Seguridad reproductiva, anticoncepción y periparto': 'Valproato: malformaciones mayores en torno al 11\xa0% y retrasos del desarrollo de hasta el 30–40\xa0%; con cariprazina, anticoncepción hasta 10 semanas después (D02, D10).',
    'Fichas sintéticas por fármaco · 1': 'Litio, valproato, carbamazepina, lamotrigina, quetiapina, lurasidona, olanzapina y olanzapina-fluoxetina: ficha, guía, dato nuclear y alerta (D01–D07; P91, 2018).',
    'Fichas sintéticas por fármaco · 2': 'Siete antipsicóticos más; el aripiprazol en la manía superó al placebo por 3,66 puntos de YMRS a 3 semanas, no a 6 (P727, 2013).',
    'Hoja longitudinal farmacológica del caso': 'Plantilla de registro sin validar; el gráfico vital prospectivo del NIMH sí está validado (r = 0,86 con HAM-D en 30 pacientes) (P678, 1997; P679, 2000).',
    # ── cap. 14, pp. 306–343 (v4.18) ──
    'Asenapina: evidencia, autorizaciones y discurso (1990–2026)': 'Antimaníaca (YMRS −10,8 frente a −5,5; n = 488) y preventiva tras retirada aleatorizada (HR 0,22); el discurso antidepresivo nace del receptorama, sin ensayos.',
    'Asenapina: origen, receptorama y depresión': 'Derivada de la mianserina (Organon); antagonista in vitro también en 5-HT1A según la ficha de la FDA (2025), al contrario de lo que deduce un manual (2019).',
    'Litio: del urato a la profilaxis, 1800–1976': 'Del urato y la neurología a la manía (Cade, 1949); la litemia y los ensayos de Schou lo hicieron utilizable; autorizado en EE. UU. en 1970.',
    'Litemia y prevención: depresión frente a manía (2022)': 'En seis ensayos (975 pacientes), prevenir la depresión exigió 1,13 mmol/L y prevenir la manía, 0,60 (P561, 2022).',
    'Litio: revisión de los ensayos y opinión de expertos (2022)': 'Revisión de 2022 por fase y faceta clínica (P854) y opinión de expertos sobre su declive en los últimos 20 a 30 años (P855, 2022).',
    'Litio: la evidencia, de Cade a los ensayos pragmáticos': 'Antimaníaco y preventivo de la manía; en 519 veteranos tras una conducta suicida o un ingreso para evitarla, HR 1,10 y ensayo detenido por futilidad, con litemias de 0,46–0,54 (P101, 2022).',
    'Litio: autorizaciones, guías y discurso (1970–2025)': 'Fichas casi inmóviles en medio siglo; las guías lo mantienen en cabeza en todas las fases, y los manuales defienden más de lo que prueban los ensayos.',
    'Litio: la ficha, la litemia y tres discrepancias': 'FDA y AEMPS: mismo ion, distintas litemias; solo la FDA en mantenimiento y NICE tras una recaída coinciden en 0,8–1,0 mmol/L.',
    'El litio en la práctica: IGSLi (2019) y Kessing (2024)': 'IGSLi (2019): litemia valle a las 12 h, 0,50–0,80 mEq/L (0,4–0,6 por encima de los 60 años), y retirada en más de 15 días.',
    'Litio, cronotipo y ritmo circadiano': 'El cronotipo vespertino es frecuente en el TB; quienes respondían al litio eran más matutinos (2019), y el efecto del litio sobre el ritmo no está probado (2021).',
    'Litio: empezar pronto y vigilar el riñón (2014–2025)': 'Empezar pronto se asoció a mejor respuesta (HR 0,75; n = 4.714); con el uso prolongado, el 15,3\xa0% desarrolló ERC de grado 3 o más (P864, 2025).',
    'Valproato: la evidencia, de Pope (1991) a EURAP (2018)': 'Antimaníaco en tres ensayos con placebo y fallido en dos; prevención negativa en el análisis principal; BALANCE y EURAP cambian su lugar.',
    'Valproato: autorizaciones, guías y discurso (2003–2026)': 'La FDA lo aprobó en la epilepsia (1983) y en la manía, solo a corto plazo; su lugar ha cambiado por la seguridad reproductiva.',
    'Valproato: la ficha, los niveles y tres discrepancias': 'Las fichas difieren en la indicación, la continuación y el embarazo; coinciden en hepatotoxicidad, riesgo fetal y pancreatitis.',
    'Carbamazepina: la evidencia, de Okuma (1973) a 2026': 'Estudiada en Japón en los años setenta; con la forma ER, respuesta del 41,5 frente al 22,4\xa0% (n = 204); empata con el litio en la manía y pierde en la prevención.',
    'Carbamazepina: autorizaciones, guías y discurso (2004–2026)': 'España autoriza la profilaxis; la FDA, solo la forma ER en la manía aguda; las guías la dejan en segunda línea.',
    'Carbamazepina: la ficha, la autoinducción y tres discrepancias': 'Las fichas difieren en la profilaxis; coinciden en el riesgo del HLA-B*1502, el riesgo hematológico y la pérdida de eficacia anticonceptiva.',
    'Olanzapina y OFC: la evidencia, de 1999 a 2026': 'Seis ensayos positivos en la manía (respuesta del 65 frente al 43\xa0%), un mantenimiento enriquecido y, en la depresión, la OFC; casi todo financiado por el fabricante.',
    'Olanzapina y OFC: autorizaciones, guías y discurso (1996–2026)': 'En EE. UU., la depresión bipolar se autorizó para la OFC, nunca para la olanzapina sola; en España la OFC no se comercializa.',
    'Olanzapina y OFC: la ficha, el peso y tres discrepancias': 'La ficha de la FDA da el peso por tramos hasta 36 meses; los ensayos agudos solo ven semanas, y en los adolescentes la ganancia es mayor.',
    'Lurasidona: la evidencia, de 2010 a 2026': 'Tres ensayos positivos en la depresión bipolar (TE 0,51 en PREVAIL 2) y uno negativo; la prevención no alcanzó su objetivo principal.',
    'Lurasidona: autorizaciones, guías y síntesis (2010–2026)': 'Autorizada en EE. UU. en la depresión bipolar desde 2013 y en España solo en la esquizofrenia; de la ausencia en NICE (2014) a la primera línea.',
    'Lurasidona: la ficha, la dosis y tres discrepancias': 'Hasta 120 mg, sin más eficacia en el tramo alto; en la ciclación rápida la ventaja desaparece.',
    'Aripiprazol: la evidencia, de 2003 a 2026': 'Siete ensayos positivos en la manía y uno negativo (respuesta del 40 frente al 19\xa0%, Keck); previene la manía, no la depresión.',
    'Aripiprazol: autorizaciones, guías y manuales (2002–2026)': 'La FDA lo autorizó en la manía (2004) y en el mantenimiento (2005); España, en la manía y en la prevención de la manía.',
    'Aripiprazol: la ficha, la prevención y tres discrepancias': 'Los cuatro ensayos de prevención retiran el fármaco a pacientes estabilizados con él: prueban la recaída al retirarlo, no la prevención del TB.',
    'Risperidona: la evidencia, de 1998 a 2026': 'Cinco ensayos positivos en la manía (YMRS −10,6 frente a −4,8, Hirschfeld); el mantenimiento, solo con el inyectable y solo frente a la manía.',
    'Risperidona: autorizaciones, guías y manuales (2003–2026)': 'La FDA aprobó la manía en 2003 y el mantenimiento en 2009, con el inyectable; en España, solo la vía oral y solo en la manía.',
    'Risperidona: la ficha, la manía y tres discrepancias': 'YMRS a 3 semanas: −10 a −23 con risperidona y −5 a −11 con placebo; la gravedad basal pesa más que la dosis.',
    'Venlafaxina: la evidencia, de 1998 a 2026': 'En el TB II, sola, supera al litio sin más hipomanía en estudios de un grupo; añadida, vira más que la sertralina, el bupropión o la paroxetina.',
    'Venlafaxina: fichas, guías y manuales (1999–2026)': 'Ninguna agencia la autoriza en el TB; las guías la admiten en el TB II en segunda línea y en el TB I solo añadida.',
    'Venlafaxina: la ficha, el viraje y tres discrepancias': 'Con eutimizante vira en el 13 al 29\xa0% (6–10 semanas); en el TB II, sola, no causó más hipomanía que el litio.',
    'Lamotrigina: la evidencia, de 1999 a CEQUEL': 'Previene la depresión en el TB I (medianas de 200 frente a 93 días); en la depresión aguda, la monoterapia no separa del placebo.',
    'Lamotrigina: autorizaciones, guías y discurso (1994–2025)': 'Las agencias autorizan solo el mantenimiento; las guías la usan fuera de ficha en la depresión aguda; los manuales de 2007 y 2015 discrepan.',
    'Lamotrigina: la ficha, el exantema y tres discrepancias': 'Exantema grave del 0,08–0,3\xa0% en adultos (FDA); titulación de seis semanas hasta 200 mg; cada ficha cuenta el riesgo con otro denominador.',
    'Quetiapina: la evidencia, de la manía al ensayo 144': 'Positiva en la manía, la depresión (respuesta del 58,2 frente al 36,1\xa0%, BOLDER I) y el mantenimiento, este en monoterapia con un solo ensayo enriquecido.',
    'Quetiapina: autorizaciones, guías y discurso (1997–2025)': 'La FDA añadió indicaciones de 2004 a 2009; la AEMPS autoriza algo más en el mantenimiento y algo menos en la edad.',
    'Quetiapina: la ficha, el receptorama y tres discrepancias': '300 mg en la depresión, sin ventaja con 600; la ficha de la FDA no recoge el transportador de noradrenalina, que inhibe la norquetiapina (preclínico, 2008).',
    # ── cap. 14, pp. 344–381 (v4.19) ──
    'Oxcarbazepina: la evidencia, de Múnich a los metaanálisis': 'Un solo ensayo con placebo, en la manía de 7 a 18 años (116 pacientes): YMRS −10,90 frente a −9,79, negativo; el resto, comparativos pequeños.',
    'Oxcarbazepina: autorizaciones, guías y discurso (1983–2025)': 'Ninguna agencia la autoriza en el TB; su lugar procede de los manuales y de la analogía con la carbamazepina.',
    'Oxcarbazepina: la ficha, la seguridad y tres discrepancias': 'Fichas de antiepiléptico: hiponatremia (sodio < 125 en el 2,5\xa0%), piel, anticonceptivos e hipersensibilidad cruzada con la carbamazepina.',
    'Ziprasidona: la evidencia, de la manía a la réplica juvenil': 'Antimaníaca en monoterapia (escala de manía −11,1 frente a −5,6 en la réplica); negativa en la depresión bipolar y añadida en la manía.',
    'Ziprasidona: autorizaciones, guías y discurso (2001–2025)': 'Autorizada por la FDA en la manía y en el mantenimiento añadido; las guías la relegan por el QT, no por su eficacia.',
    'Ziprasidona: la ficha, el receptorama y tres discrepancias': 'QTc > 500 ms en 2 de 2.988 frente a 1 de 440; las fichas difieren en la edad, el mantenimiento y la interacción serotoninérgica.',
    'Clozapina: la evidencia, de la esquizofrenia resistente a los registros': 'Sin ensayos publicados con placebo en el TB: en la manía resistente, mejoría de la YMRS del 72\xa0% en un estudio abierto; en las cohortes, ingresa tan poco como con litio.',
    'Clozapina: autorizaciones, guías y discurso (1989–2026)': 'Autorizada solo en la esquizofrenia; en el TB, las guías la dejan para la resistencia, en tercera línea o más abajo.',
    'Clozapina: la ficha, el receptorama y tres discrepancias': 'Convulsiones en torno al 5\xa0% acumulado al año (61 de 1.743); fichas con el mismo techo de dosis y calendarios distintos para la neutropenia.',
    'Brexpiprazol: la evidencia, de la depresión mayor a la manía negativa': 'Eficaz en la esquizofrenia y añadido en la depresión mayor; en la manía, dos ensayos negativos (P1443, 2021).',
    'Brexpiprazol: autorizaciones y discurso (2015–2026)': 'La FDA lo autoriza en tres indicaciones y la EMA en una, ninguna bipolar; el discurso procede de revisiones posteriores a los manuales.',
    'Brexpiprazol: la ficha, el receptorama y tres lecturas': 'La afinidad más alta es la 5-HT1A, por delante de la D2; ninguna ficha trata el TB ni advierte del viraje.',
    'Cariprazina: de la manía aguda al mantenimiento, 2015–2024': 'Antimaníaca en dos ensayos de 3 semanas (2015); el mantenimiento de 2024 no separó del placebo: recaída del 17,9 frente al 19,7\xa0%.',
    'Cariprazina en la depresión del bipolar I (2016–2020)': 'Tres de cuatro ensayos separaron con 1,5 mg/d (2,5 a 4,0 puntos de MADRS) en el TB I; aprobada por la FDA el 24 de mayo de 2019.',
    'Lumateperona en la depresión bipolar I y II (2021–2025)': 'Con 42 mg, MADRS −4,6 sola y −2,4 añadida a litio o valproato, en el TB I y II; aprobada en diciembre de 2021.',
    'Dextrometorfano en el TB: memantina (2020) y Auvelity (2022–2026)': 'Un ECA con dextrometorfano y memantina sobre valproato (HDRS, p = 0,03); Auvelity, indicado en el TDM, obliga a cribar el TB.',
    'ISRS: la evidencia en el trastorno bipolar, fármaco por fármaco': 'Casi todos los ensayos son de paroxetina, fluoxetina y sertralina; en el TB II, la fluoxetina sola viró en el 3,8\xa0%.',
    'ISRS: autorizaciones y discurso (1987–2026)': 'Ningún ISRS autorizado en el TB; en 12 ensayos, viraje del 3,8\xa0% (Gijsman), y eficacia dudosa en los manuales.',
    'ISRS: las seis fichas, el viraje por brazo y tres lecturas': 'Las seis fichas de la FDA piden cribar el TB y dan tasas de manía de ensayos unipolares; las españolas solo piden precaución.',
    'Bupropión: la evidencia, de las series de casos al metaanálisis': 'Evidencia añadida y pequeña: series y pilotos, y dos ensayos mayores (frente a sertralina y venlafaxina, y frente a placebo con paroxetina).',
    'Bupropión: autorizaciones y discurso (1983–2026)': 'Autorizado en la depresión mayor, nunca en la bipolar; el discurso pasa de la promesa de las series a la cautela de los metaanálisis.',
    'Bupropión: las dos fichas, el viraje y tres lecturas': 'Viraje del 0 al 54,5\xa0% según la fuente; convulsiones en el 0,4\xa0% con 300–450 mg de liberación inmediata.',
    'Clonidina: la evidencia, de Jouvent a la dexmedetomidina': 'Casi todo de los años ochenta: series abiertas (respuesta en 11 de 24), dos ensayos negativos; en 2022, añadida al litio.',
    'Clonidina: fichas y discurso (1980–2026)': 'Antihipertensivo desde 1972 (España) y 1974 (EE. UU.), nunca autorizado en el TB; la dexmedetomidina, solo en la agitación.',
    'Clonidina: cuatro fichas, las dosis y tres lecturas': 'Ninguna ficha menciona la manía; la de Igalmi advierte de la hipotensión de la dexmedetomidina.',
    'Tamoxifeno: la evidencia, del NIMH al endoxifeno': 'Cinco ensayos pequeños frente a placebo (2007–2016): YMRS −18,3 frente a +4,7 en el primero (d = 1,08); después, el endoxifeno.',
    'Tamoxifeno: fichas y discurso (2000–2026)': 'Antiestrógeno oncológico, nunca autorizado en el TB; las guías lo dejan en tercera línea.',
    'Tamoxifeno: dos fichas, la respuesta y tres lecturas': 'La ficha española pide evitar los inhibidores del CYP2D6, que reducen el endoxifeno; la de la FDA no los nombra.',
    'Pramipexol: la evidencia, de las series a PAX-BD': 'Dos ensayos pequeños positivos (respuesta del 67 frente al 20\xa0%) en 2004, dos negativos en cognición y uno pragmático cerrado antes de tiempo.',
    'Pramipexol: fichas y discurso (1998–2026)': 'Autorizado en el Parkinson y las piernas inquietas, nunca en la depresión; CANMAT lo deja en tercera línea.',
    'Pramipexol: dos fichas, la respuesta y tres lecturas': 'Ninguna ficha menciona la depresión; las dos avisan de la manía, los impulsos y la abstinencia.',
    'Hormona tiroidea: la evidencia, de Stancer a Walshaw': 'Series abiertas muy favorables; ECA fallido en la depresión; en la ciclación rápida, la levotiroxina sí y la T3 no (32 pacientes, 2018).',
    'Hormona tiroidea: fichas y discurso (2001–2026)': 'Autorizada para el tiroides, nunca en el TB; CANMAT la deja en tercera línea y Goodwin y Jamison recomiendan pronto la T3.',
    'Hormona tiroidea: las fichas, lo que mide cada estudio y tres lecturas': 'Ninguna ficha menciona el TB; las dos avisan del exceso de hormona: ansiedad, hueso y corazón.',
    'Combinaciones frecuentes: la evidencia (2000–2016)': 'Añadir un antipsicótico a litio o valproato acelera la respuesta en la manía (risperidona añadida: YMRS −14,5 frente a −10,3); un antidepresivo no aporta.',
    'Combinaciones frecuentes: fichas, práctica real y discurso': 'La FDA nombra la combinación en la ficha del antipsicótico; en la práctica, el 21–36\xa0% de los ingresados toma cuatro psicofármacos o más.',
    'Combinaciones: frente a frente, lo que mide cada ensayo y tres lecturas': 'Las combinaciones mejor estudiadas, antipsicótico con litio o valproato; la más usada, litio con valproato, solo tiene un ensayo abierto.',
    'Los demás fármacos del trastorno bipolar: orígenes': 'Ninguno se diseñó para el TB: el valproato (1882), la carbamazepina (1953) y otros llegaron de la epilepsia, la anestesia y la tuberculosis.',
    # ── cap. 15 (v4.20) ──
    'Láminas de curso farmacológico: índice en miniatura': 'Quince miniaturas, de los Cursos 17–18 (cap. 12) a los Cursos 19–32: cada una con la cifra fechada que la ancla.',
    'Curso 24 · Risperidona de acción prolongada: prevención por polo': 'Quiroz 2010: menos recurrencias con elevación del ánimo (p\xa0<\xa00,001) y ninguna diferencia en las depresivas (p\xa0=\xa00,805).',
    # ── cap. 16 (v4.21) ──
    'Resistencia al tratamiento: definiciones y niveles': 'Resistente: sin remisión sostenida de 8 semanas tras dos ensayos adecuados; multirresistente, además tras un antidepresivo, una psicoterapia y la TEC (P98, 2019).',
    'Estrategias en resistencia: combinación y clozapina': 'El antipsicótico añadido supera al placebo añadido (P87, 2021); BALANCE, litio frente a valproato, HR 0,71. Clozapina: evidencia limitada (P99, 2015).',
    'Resistencia: definición CINP de 2020 y fármacos añadidos': 'CINP: criterios por fase (P551, 2020). Psicoestimulantes añadidos, remisión RR 1,37, NNT 16 (P562, 2021); pramipexol, series sin control (P564).',
    'Curso 27 · Ciclación rápida y resistencia: de la combinación a la clozapina': 'De la monoterapia a la combinación y, tras el segundo ensayo, la clozapina: agranulocitosis 0,3\xa0% en 1.044 pacientes (P99, 2015).',
    'Riesgo suicida: evaluación independiente en toda fase': 'Intento previo, OR 4,84; gravedad y desesperanza, 2,20 (P29, 2013). Ninguna escala predice el caso: VPP del 5,5\xa0% para suicidio (P32, 2017).',
    'Suicidio en el trastorno bipolar: fase, momento y letalidad': 'Finlandia: el 79\xa0% de los suicidios con bipolar I, en un episodio depresivo (P208, 1994); el 14\xa0% durante el ingreso y el 26\xa0% tras el alta (P91).',
    'Cronograma de riesgo y plan de seguridad': 'Riesgo concentrado en la depresión, los estados mixtos y el alta; el plan de seguridad con llamadas redujo la conducta suicida a 6 meses (OR 0,56; P103, 2018).',
    # ── apéndice (v4.22) ──
    'Adherencia, ciclación rápida histórica e instrumentos': 'Cerca de la mitad de los pacientes con TB no es adherente en 12 meses (P141, 2018); en el metaanálisis, el 44\xa0% (P731, 2020). Lamotrigina en cicladores rápidos: tres de siete sin episodios (P149, 2000).',
    'Auditoría de los originales disponibles': 'Siete simplificaciones gráficas frecuentes y la convención del atlas: el bipolar I no exige depresión, y síntomas depresivos y activación pueden coexistir.',
    'Cotejo del corpus aportado con PubMed': 'Nueve cifras que circulan, cotejadas: dos sin respaldo, tres corregidas, dos parciales y dos confirmadas (P112–P177).',
    'Glosario bilingüe y equivalencias de términos': 'Veinte términos ingleses con su equivalente en el atlas y su página; las traducciones son descriptivas, no las de la edición oficial.',
    'Lecturas recomendadas · artículos, 2002–2025': 'Diecinueve revisiones y metaanálisis de 2002 a 2025, ordenados por año; una línea dice qué es cada uno, no lo que concluye.',
    'Lecturas recomendadas · libros y material docente': 'Cinco libros y cinco presentaciones del NEI; los libros se citan como opinión de experto fechada (H) y las presentaciones, como material docente.',
    # ── v4.24 ──
    'Olanzapina: receptorama de la ficha y discurso por ediciones (2000–2024)': 'Ficha FDA (N56, 2026): mayor afinidad por 5-HT2A (Ki 4 nM), 5-HT6 y H1, con mecanismo declarado incierto. Stahl la presenta en 2000 como coadyuvante en el TB (L26) y desde 2008 atribuye el efecto en el ánimo «quizá» al 5-HT2C (L07).',
    'Lurasidona: receptorama de la ficha y discurso por ediciones (2000–2024)': 'Ficha FDA (N59, 2025): 5-HT2A y 5-HT7 con Ki 0,5 nM, D2 1 nM y 5-HT1A 6,4 nM; sin afinidad relevante por H1 ni M1. La acción antidepresiva 5-HT7 pasó de «plausible pero no probada» (L08, 2013) a apoyarse en modelos animales (L10, 2021); ningún ensayo clínico aísla ese receptor.',
    'Aripiprazol: receptorama de la ficha y discurso por ediciones (2000–2024)': 'Ficha FDA (N58, 2025): agonista parcial D2 (Ki 0,34 nM) y 5-HT1A (1,7 nM). El receptorama sugiere un antidepresivo y los manuales lo repiten desde 2013 (L08), pero los ensayos de depresión bipolar fueron negativos y la prevención es solo antimaníaca.',
    'Risperidona: receptorama de la ficha y discurso por ediciones (2000–2024)': 'La ficha FDA (N57, 2026) da tres intervalos, no un Ki por receptor: 0,12–7,3 nM para 5-HT2, D2, α1, α2 y H1. Sobre el α2 y el 5-HT7 los manuales construyen una hipótesis antidepresiva sin ensayo que la confirme; la forma de depósito tiene indicación de mantenimiento.',
    'Litio: discurso por ediciones de los manuales (2000–2024)': 'Todas las ediciones, de Stahl 2000 a Schatzberg 2024, mantienen la profilaxis y el efecto antisuicida; cambian la reserva sobre lo mixto y la ciclación rápida y la valoración de la depresión, «menos establecida» en 2008 (L07) y «A» en 2024 (L12).',
    'Valproato: discurso por ediciones de los manuales (2000–2024)': 'Antimaníaco en todas las ediciones; el mantenimiento llega a 2024 con una «B» y sin indicación de la FDA (L12). Ghaemi atribuye el ensayo fallido a su diseño (L03, 2019) y prefiere el divalproato en lo mixto (L01, 2008).',
    'Carbamazepina: discurso por ediciones de los manuales (2000–2024)': 'De tercera línea en 2000 (L26) a autorizada en la manía aguda y mixta (L10, 2021): cambió la ficha, no el cuerpo de ensayos de mantenimiento. La preferencia en el trastorno «no clásico» procede de un subgrupo de un solo ensayo (L12, 2024).',
    'Lamotrigina: discurso por ediciones de los manuales (2000–2024)': "Previene la depresión según todos los autores; en la depresión aguda, eficaz para Stahl y la Prescriber's Guide, ineficaz para Ghaemi y «A» para Schatzberg 2024. Stahl reconoce en 2008 que la práctica se adelantó a los ensayos (L07).",
    'Oxcarbazepina: discurso por ediciones de los manuales (2000–2024)': 'Ausente en 2000, inferida de la carbamazepina en 2008 (L07) e «ineficaz» para Ghaemi en 2019 (L03); Schatzberg 2024 juzga que su uso en la manía aguda «no está respaldado por la evidencia» (L12).',
    'Quetiapina: discurso por ediciones de los manuales (2000–2024)': 'De promesa en 2000 (L26) a única monoterapia autorizada en la depresión bipolar (L11, 2010; L08, 2013). Ghaemi lee su efecto como antimixto y «probablemente sobreestimado» (L03, 2019); el mantenimiento autorizado es solo en asociación (L12, 2024).',
    'Ziprasidona: discurso por ediciones de los manuales (2000–2024)': 'La promesa antidepresiva de 2000 (L26) termina en una «D» en la depresión bipolar (L12, 2024); el mantenimiento llegó por la vía de la asociación con litio o valproato (L27, 2017). Ghaemi le reconoce eficacia en la depresión mixta unipolar (L03, 2019).',
    'Clozapina: discurso por ediciones de los manuales (2000–2024)': 'Todas las ediciones la reservan para la resistencia, con series de casos y estudios abiertos (L27, 2017) y sin ensayo controlado con placebo en la manía (L12, 2024).',
    'Brexpiprazol: discurso por ediciones de los manuales (2000–2024)': 'Aparece en 2013 como promesa antidepresiva por el agonismo parcial 5-HT1A (L08); su lugar bipolar se infiere de la clase (L10, 2021), Ghaemi lo da por desconocido (L03, 2019) y Schatzberg 2024 le asigna «C», «D» y «D» (L12).',
    'ISRS: discurso por ediciones de los manuales (2000–2024)': 'De «agentes habituales de primera línea» asociados a eutimizantes en 2017 (L27) a «como mucho una opción coadyuvante» en 2024 (L12). Ghaemi distingue el viraje por fármaco y por tipo de trastorno (L01, 2008).',
    'Bupropión: discurso por ediciones de los manuales (2000–2024)': 'Vira menos que otros antidepresivos según todos los manuales; las guías que cita Stahl lo prefieren (L08, 2013), Schatzberg lo pone en primera línea en 2017 (L27) y Ghaemi lo da por ineficaz, como todos los antidepresivos (L03, 2019).',
    'Venlafaxina: discurso por ediciones de los manuales (2000–2024)': 'Componente de asociaciones para la depresión bipolar resistente en Stahl 2008 (L07) y, para Ghaemi y Schatzberg, el antidepresivo moderno con más viraje (L01, 2008; L03, 2019; L12, 2024).',
    'Clonidina: discurso por ediciones de los manuales (2000–2024)': "Ningún manual general la recoge en el trastorno bipolar. Ghaemi 2019 la describe como bloqueante alfa postsináptico (L03), frente al agonismo α2 central de la Prescriber's Guide (L10, 2021).",
    'Tamoxifeno: discurso por ediciones de los manuales (2000–2024)': 'Tres ensayos pequeños positivos en la manía en Schatzberg 2017 (L27); en la edición de 2024 solo aparece como sustrato del CYP2D6, cuya inhibición por la paroxetina impide formar endoxifeno (L12).',
    'Pramipexol: discurso por ediciones de los manuales (2000–2024)': '«Probado» en la depresión bipolar para Ghaemi (L01, 2008) y «preliminar» para Schatzberg (L27, 2017); los manuales de 2019 a 2024 dejan de mencionarlo, y todos son anteriores al ensayo PAX-BD (2025).',
    'Hormona tiroidea: discurso por ediciones de los manuales (2000–2024)': 'Práctica frecuente en la ciclación rápida en 2000 (L26), «poco investigada y algo controvertida» en 2008 (L07) y, después, solo potenciación unipolar (L01, L03, L10) o fisiopatología del eje tiroideo (L12, 2024).',
    'Combinaciones: discurso por ediciones de los manuales (2000–2024)': 'La combinación es la norma desde 2000 (L26). Stahl separa las asociaciones con ensayo de las de práctica (L08, 2013), Ghaemi prefiere dos de práctica (L01, 2008) y Schatzberg 2024 fija un techo de tres psicotrópicos diarios (L12).',
    'Cariprazina: la evidencia, de 2015 a 2024': 'Tres ensayos de manía de 3 semanas (YMRS −6,1 y −5,9 en el de 497 pacientes; P925, 2015) y tres de depresión del TB I con efectos pequeños (DME −0,26 con 1,5 mg; P582, 2020). En la retirada aleatorizada de 2024 no separó del placebo (P583).',
    'Cariprazina: autorizaciones, guías y discurso (2010–2026)': 'FDA: manía o episodio mixto del TB I (2015) y depresión del TB I (2019), sin indicación de mantenimiento (N78, 2025); en España, solo esquizofrenia (D10). CANMAT/ISBD la sube a primera línea en la depresión del TB I en 2023 (P201).',
    'Cariprazina: la ficha, el receptorama y tres discrepancias': 'Ficha FDA (N78, 2025): agonista parcial D3 (Ki 0,085 nM), D2 y 5-HT1A, con mecanismo desconocido. Los manuales discrepan sobre su acción en D2, sobre el valor clínico del D3 y sobre la prevención, que el ensayo de 2024 no demostró.',
    'Termómetro de discrepancia: el tratamiento de lo mixto': 'La revisión de 2012 (E2; P227) prevalece sobre las opiniones que prefieren el litio o el valproato en la manía mixta (E6). En la depresión con rasgos mixtos, CANMAT/ISBD 2021 (E1; P142) no da primera línea; lo demás procede sobre todo de subgrupos post hoc.',
    'Termómetro de discrepancia: antidepresivos en el trastorno bipolar': 'A igual nivel (E2), el metaanálisis de 2011 (P257) prevalece: el antidepresivo añadido no aumentó el viraje ni superó al placebo en la depresión bipolar aguda. La regla de 2008 (P206) y la opinión de 2019 (L03) quedan como opinión de experto (E6).',
    'Termómetro de discrepancia: qué polo previene cada fármaco': 'Red de 2021 (E2; P87): la olanzapina previene la recurrencia maníaca y la depresiva; el aripiprazol, solo la maníaca. La crítica al diseño enriquecido (L13, 2007; L03, 2019) se mantiene como opinión de experto (E6).',
    'Árbol de derivación de los modelos': 'Cuatro linajes con fuente: del eje kraepeliniano a Leonhard, al espectro y al sistema dinámico de 2025 (P239); del curso a kindling y a la estadificación; de la dopamina y la activación conductual a los ritmos sociales; y de la crítica de las categorías a RDoC, HiTOP y ACE.',
}
