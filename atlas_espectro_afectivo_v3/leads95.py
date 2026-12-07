"""Atlas v4.5 · síntesis ampliada: idea principal redactada para cada lámina (clave = título exacto de la lámina).

Cuando una lámina figura aquí, su entrada de la síntesis ampliada usa este texto (conclusión, cifra principal con su año
y su clave) en lugar del subtítulo; las claves ya van dentro del texto. Capítulo 1.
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
    'Tiempo vivido en la manía (III): entrevistas y cronometría (2004–2023)':
        'En la escala visual, el flujo del tiempo fue acelerado en la manía y lento en la depresión (P917, 2004; 93 sujetos). Al '
        'reproducir intervalos, la manía acortó los de 37 s y la depresión alargó los de 6 s (P918, 2008). Las entrevistas '
        'describen una anticipación positiva no templada por la retención (P909, 2019).',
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
}
