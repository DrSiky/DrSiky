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
    # ── capítulo 2 ──
    'El espectro: cuatro propuestas y sus límites':
        'Akiskal amplía la bipolaridad con temperamentos y formas atenuadas (P06, 2000); Ghaemi recupera el concepto amplio '
        '(P07, 2013); Angst y Gamma amplían los umbrales de hipomanía (P08, 2002), y Koukopoulos centra la depresión mixta en la '
        'excitación (P09, 2005). Son propuestas: ninguna valida por sí sola cualquier ampliación.',
    'El espectro bipolar: prototipos y prevalencias':
        'En la cohorte de Zúrich, seguida 20 años, el espectro bipolar suave llegó al 23,7 % y el bipolar II amplio al 10,9 %; los '
        'autores proponen una hipomanía sin duración mínima si hay tres de siete síntomas (P78, 2003). Akiskal y Pinto describen '
        'los subtipos I a IV con casos prototípicos (P77, 1999).',
    'Espectro: epidemiología y carga depresiva':
        'En la NCS-R, la prevalencia vital fue del 1,0 % para el bipolar I, del 1,1 % para el II y del 2,4 % para el subumbral (P155, '
        '2007). En el bipolar II, los síntomas depresivos ocuparon 39 semanas por cada semana hipomaníaca (P892, 2003), y los '
        'episodios depresivos duran más que los maníacos (P157, 2017).',
    'Espectro y bipolaridad subumbral: historia familiar y propuestas':
        'En 305 historias, el 27–32 % de las formas bipolares tenía un familiar bipolar de primer grado, frente al 11 % de la '
        'depresión mayor; los intentos de suicidio solo fueron más frecuentes en el bipolar I (P518, 2007). El sobrediagnóstico es '
        'la objeción más citada a las propuestas subumbrales (P517, 2011).',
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
    'El espectro bipolar según Ghaemi: criterios, cribado y conceptos':
        'El trastorno del espectro bipolar exige depresión mayor sin hipomanía espontánea y combina dos criterios fuertes con '
        'nueve menores (P197, 2001); su autor lo declara no validado. El viraje con antidepresivos en la depresión unipolar fue '
        'del 3,42 % al año en 51 estudios (P686, 2013).',
    'Tipos bipolares de 0 a VI; temperamento y personalidad':
        'Una escalera de once tipos ancla la bipolaridad en la psicosis, el episodio, el temperamento, la sustancia o el cerebro; '
        'el tipo 0 (esquizofrenia) es una extensión del autor (P206, 2008). Ningún tipo es categoría oficial ni tiene criterios '
        'validados.',
    'Temperamento y rasgo clínico: qué temperamento acompaña a cada forma':
        'Según un resumen narrativo, el hipertímico acompaña a la manía clásica, el ciclotímico al TB II, a la ansiedad y a la '
        'suicidalidad, y el depresivo al TB III (L14, 2015). No hay magnitudes, y los datos sobre la hipertimia en familiares son '
        'opuestos entre estudios.',
    'Bipolar II: dos síndromes o un continuo (2019–2022)':
        'En 1.377 pacientes, el TB II tuvo depresiones más largas y predominantes, más ansiedad y riesgo suicida y mejor '
        'funcionamiento (P848, 2022). Malhi responde que separar por gravedad y hallar diferencias de gravedad es circular '
        '(P847, 2022). El debate sigue abierto, y el TB II no equivale a «leve».',
    'CRDC-BP (2022): criterios de investigación frente al DSM':
        'Proponen una hipomanía de dos días, el control cognitivo como frontera con la manía, tres tipos de depresión mixta y la '
        'manía unipolar como categoría propia (P849, 2022). Es una revisión narrativa de consenso: sirve para investigar, no para '
        'codificar.',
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
        'Leonhard (P262, P263, 2013).',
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
        'modelo homeostático es especulativo (P845, 2017). Todos los antimaníacos superan al placebo, de −0,56 a −0,20 (Cipriani 2011).',
    'Matriz de modelos: tipo, pruebas y estado':
        'Once modelos: cinco parciales, tres propuestas, un marco y dos sin probar. Solo el factor p, el kindling y el ensayo de '
        'IPSRT descansan en datos longitudinales (P79–P82, P239–P242, P843–P845, L13).',
}
