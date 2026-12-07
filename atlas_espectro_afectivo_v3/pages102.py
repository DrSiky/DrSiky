"""Atlas v4.5 · revisión del capítulo 1: correcciones sobre el texto ya compuesto.

Se aplican cuando todas las láminas existen y sus remisiones ya están en la numeración final (antes de la síntesis
ampliada). Cada corrección busca un texto exacto y exige encontrarlo el número de veces previsto; así, si una lámina
cambia, el build se detiene en lugar de corregir a ciegas.

  SUB  · sustitución dentro de una línea: (texto viejo, texto nuevo, apariciones esperadas en todo el libro).
  PARA · reescritura de un párrafo de líneas consecutivas de una lámina replayada: (primeras líneas viejas, texto nuevo,
         máximo de líneas[, desplazamiento hacia arriba en pt]). El texto se reparte con el mismo tipo, cuerpo e interlineado, sin rebasar el ancho original
         más un margen pequeño.
"""
from layout31 import wrap, sw
from build_v3 import H, bbox

# Láminas replayadas de la v3.11 que se regeneran desde su función nativa (pages31) dentro de una franja vertical
# (coordenadas «top»): se sustituye todo lo que cae entre t0 y t1 y se conserva lo demás (cabecera, pie y nota final,
# cuyas remisiones ya están en la numeración definitiva). La cabecera (etiqueta de fuentes) se corrige aparte con SUB.
REGEN = [
    ('Línea histórica del concepto', 'p40', 100.0, 655.0),
]

SUB = [
    # ── cap. 2 (v4.6) ──
    ('Akiskal · P06', 'Akiskal · P06 (2000)', 1),
    ('Ghaemi · P07', 'Ghaemi · P07 (2013)', 1),
    ('Angst y Gamma · P08', 'Angst y Gamma · P08 (2002)', 1),
    ('Koukopoulos · P09–10', 'Koukopoulos · P09–P10', 1),
    ('Centra la depresión mixta en excitación, agitación y otros signos clínicos.',
     'Centra la depresión mixta en la excitación, la agitación y otros signos clínicos (2005; criterios revisados en 2015).', 1),
    ('H: taxonomía de espectro; no implica que cada perfil sea un diagnóstico formal.',
     'Es una propuesta de taxonomía (H): no implica que cada perfil sea un diagnóstico formal.', 1),
    ('H: marco histórico y nosológico; no prueba una única dimensión biológica.',
     'Es un marco histórico y nosológico (H): no prueba una única dimensión biológica.', 1),
    ('E/H: la prevalencia y composición cambian con la definición; no valida cualquier ampliación.',
     'La prevalencia y la composición cambian con la definición (E/H), lo que no valida cualquier ampliación.', 1),
    ('H: constructo con validación limitada; no equivalente al especificador DSM.',
     'Es un constructo con validación limitada (H) y no equivale al especificador DSM.', 1),
    ('I · Las viñetas bipolares se han hecho menos simétricas; no son una reconstrucción de las semanas de Judd ni un patrón universal de enfermedad.',
     'I · Las viñetas bipolares son asimétricas a propósito; no reconstruyen las semanas de Judd ni un patrón universal de la enfermedad.', 1),
    ('H · propuesta de Akiskal y Pinto (P77) | E · cohorte de Zúrich (P78) |',
     'H · propuesta de Akiskal y Pinto (P77, 1999) | E · cohorte de Zúrich (P78, 2003) |', 1),
    ('E · Según el resumen, el 2,0 % correspondía a ciclotimia dentro del grupo bipolar menor.',
     'E · El 2,0 % corresponde a la ciclotimia, dentro del grupo bipolar menor (P78, 2003).', 1),
    ('E · P118, P144, P147, P155–P157, P162, P163 | L13, pp. 174–175 |',
     'E · P118 (2025), P144 (2009), P147 (2004), P155 (2007), P156 (2019), P157 (2017), P162–P163 (2023) | L13, págs. 174–175 |', 1),
    ('Prevalencia en adultos de EE. UU. · NCS-R (P155)', 'Prevalencia en adultos de EE. UU. · NCS-R (P155, 2007)', 1),
    ('Bipolaridad subumbral dentro de la depresión mayor (P144)', 'Bipolaridad subumbral dentro de la depresión mayor (P144, 2009)', 1),
    ('La forma subumbral es la más frecuente del espectro y la depresión ocupa la mayor parte del tiempo enfermo.',
     'Definida con amplitud, la forma subumbral es la más frecuente del espectro, y la depresión ocupa la mayor parte del tiempo enfermo.', 1),
    ('(L13, p. 175).', '(L13, pág. 175).', 1),
    ('más de 85 000 adultos', 'más de 85.000 adultos', 1),
    ('comórbidas. Posición teórica (p. 60).', 'comórbidas. Es una posición teórica (véase la p. 60).', 1),
    ('(P217–P220).', '(P217–P220, 2017–2025).', 1),
    ('276 221 participantes', '276.221 participantes', 1),
    ('61 392 adultos de 11 países con la CIDI 3.0 (P196; véase la p. 133).', '61.392 adultos de 11 países con la CIDI 3.0 (P196; véase la p. 162).', 1),
    ('95 786 pacientes', '95.786 pacientes', 1),
    ('E · P21 (validación de la BSDS)', 'E · P21 (validación de la BSDS, 2005)', 1),
    ('H · P206 (tablas 3 y 4; derivadas de Akiskal)', 'H · P206 (2008; tablas 3 y 4, derivadas de Akiskal)', 1),
    ('| relación con pp. 46 y 7', '| relación con pp. 25 y 46', 1),
    # ── cap. 1 (v4.5) ──
    # p. 7 · páginas de las CDDR de la OMS, no del atlas
    ('aplica reglas propias (N3, p. 240).', 'aplica reglas propias (N3, pág. 240).', 1),
    ('Fuentes y alcance en p. 436. Resumen clínico propio: el CDDR y los criterios DSM se cotejan por separado; la reproducción '
     'gubernamental no sustituye la edición española oficial.',
     'Fuentes y alcance en p. 436. Resumen clínico propio: los criterios del DSM-5-TR (N1) y las CDDR de la CIE-11 (N3) se cotejan por '
     'separado; para el texto literal, véase la edición española de cada manual.', 1),
    # matriz, fila 09 (pp. 11–13)
    ('Depresión + anxious distress', 'Depresión con ansiedad', 3),
    # p. 22 · remisión a una página posterior redactada como anterior
    ('Lo que la p. 114 dejó como capa descriptiva: el tiempo, el cuerpo y la relación con los otros, con bibliografía propia.',
     'La p. 114 recoge la vivencia como capa descriptiva; esta lámina la desarrolla con bibliografía propia: el tiempo, el cuerpo y '
     'la relación con los otros.', 1),
    ('responde a la p. 114', 'desarrolla la p. 114', 1),
    # p. 9 · cabecera de la línea histórica (P923, Akiskal y Mallya 1987)
    ('E · cada hito con su fuente (P06–P11, P17, P33; N2)', 'E · cada hito con su fuente (P06–P11, P17, P33, P923; N2)', 1),
    # p. 23 · nota al pie de la EAWE/EASE
    ('F · Instrumentos descriptivos; su valor discriminativo frente a la psicosis bipolar no consta en estos resúmenes.',
     'F · Instrumentos descriptivos, no diagnósticos: no tienen puntos de corte para separar la psicosis bipolar de la esquizofrénica.', 1),
    # p. 25 · escala ansiosa del TEMPS-A: la correlación también procede de P28
    ('autotrascendencia.', 'autotrascendencia (P28).', 1),
    ('junto con la vivencia (p. 114); no es un diagnóstico, no es un eje de la matriz y no se confunde con la ciclotimia DSM (fila 15, p. 124).',
     'junto con la vivencia (p. 114). No es un diagnóstico ni un eje de la matriz, ni se confunde con la ciclotimia DSM (fila 15; curso, p. 124).', 1),
    # especificador «con ansiedad» (anxious distress), unificado en todo el libro
    ('Ansiedad comórbida y malestar ansioso', 'Ansiedad comórbida y especificador «con ansiedad»', 1),
    ('La fila 09 recoge el malestar ansioso como especificador (p. 7).', 'La fila 09 recoge el especificador «con ansiedad» (p. 7).', 1),
    ('malestar ansioso (término inglés conservado)', 'con ansiedad', 1),
    ('Sin traducción oficial certificada (p. 7; fila 09).', 'Especificador DSM (p. 7; fila 09).', 1),
    # p. 23 · la cabecera remitía al pródromo maníaco (p. 152) en lugar del diferencial con el límite
    ('relación con pp. 22, 108 y 152', 'relación con pp. 22, 108 y 110', 1),
    # Cap. 3 (v4.7)
    ('E · H · P79, P80 | G · árbol esquemático | I · los resúmenes no sitúan los trastornos del ánimo',
     'E · H · P79 (2017), P80 (2014) | G · árbol esquemático | I · el árbol no coloca los trastornos del ánimo', 1),
    ('E · H · P81 (marco de investigación) | H · P82 (modelo de estadios)',
     'E · H · P81 (2013, marco de investigación) | H · P82 (2009, modelo de estadios)', 1),
    ('H · modelo de Malhi et al. (P75, P76) | E · antecedente histórico (P74)',
     'H · modelo de Malhi y cols. (P75, 2018; P76, 2019) | E · antecedente histórico (P74, 2002)', 1),
    ('remite a pp. 6, 9–10, 39, 56–58, 75, 121–124, 126, 128 y 130–132', 'remite a pp. 9–10, 39, 56–58 y 75', 1),
    ('estadios ordinales (P82)', 'estadios ordinales (P82, 2009)', 1),
    ('tres dominios en el tiempo (P75)', 'tres dominios en el tiempo (P75, 2018)', 1),
    ('estructura de covariación (P79, P80)', 'estructura de covariación (P79, 2017; P80, 2014)', 1),
    ('mecanismos (P81)', 'mecanismos (P81, 2013)', 1),
    ('P262–P264 |', 'P262 y P263 (2013), P264 (2008) |', 1),
    ('E · P264', 'H · P264', 1),
    ('Angst y Selloro', 'Angst y Sellaro', 1),
    ('Zurich', 'Zúrich', 2),
    ('Hipótesis de experto (E)', 'Hipótesis de experto (H)', 1),
    ('E · hipótesis', 'H · hipótesis', 1),
    ('H · E · artículo,', 'H · I · artículo,', 1),
    # Cap. 4 (v4.8)
    ('istractibilidad', 'istraibilidad', 7),
    ('gitación psicomotriz', 'gitación psicomotora', 3),
    ('modelo ACE (P05,', 'modelo ACE (P75,', 1),
    ('2013; p. 58), que lee lo mixto', '2018; p. 58), que lee lo mixto', 1),
    ('criterios de investigación el 29,1 % (p. 29).', 'criterios de investigación el 29,1 % (p. 71).', 1),
    ('episodios depresivos mayores (lámina siguiente).', 'episodios depresivos mayores (p. 87).', 1),
    ('con la lámina 13 (p. 185).', 'con la carta del curso 13 (p. 185).', 1),
    ('depresión mixta (p. 258).', 'depresión mixta (pág. 258).', 1),
    ('2811 episodios', '2.811 episodios', 1),
    ('De 4107 participantes del programa STEP-BD del NIMH, 1380 estaban', 'De 4.107 participantes del programa STEP-BD del NIMH, 1.380 estaban', 1),
    ('pregunta en 1380 pacientes', 'pregunta en 1.380 pacientes', 1),
    ('19 198 pacientes', '19.198 pacientes', 1),
    ('Gonzalez-Pinto', 'González-Pinto', 2),
    ('tabla 2–13; el texto completo cita a Kraepelin (1921).', 'tabla 2–13; el artículo cita a Kraepelin (1921).', 1),
    ('El atlas usa las cifras del resumen indexado (73,1 / 42,1 y 46,3 / 7,8 %).',
     'El atlas usa las cifras del artículo original (P213, 2001): 73,1 y 42,1 %; 46,3 y 7,8 %.', 1),
    ('no figura en el resumen', 'sin recomendación en la guía', 1),
    ('E4 · P859', 'E · P859', 2),
    ('angustia ansiosa', 'ansiedad', 4),
    ('Ravenna-San Diego:', 'Rávena-San Diego:', 1),
    ('Sin datos sin ningún dato en la tabla original, omitidos aquí:', 'Sin ningún dato en la tabla original, y omitidos aquí:', 1),
    ('E · L05 (feb. 2015, feb. 2017), L03 (2019, cap. 19), L01 (2007), P254, P260 | E · P693 (2018)',
     'H · L05 (feb. 2015, feb. 2017), L03 (2019, cap. 19), L01 (2007) | E · P254 (2012), P260 (2000), P693 (2018)', 1),
    ('E · L05', 'H · L05', 1),
    ('E · L03, 2019', 'H · L03, 2019', 1),
    ('E · P35, P36 |', 'E · P35 (2015), P36 (2020) |', 1),
    ('Koukopoulos (P10, P33) |', 'Koukopoulos (P10, 2015; P33, 2013) |', 1),
    ('P154, P160, P176 |', 'P154, P160, P176 (1926–2026) |', 1),
    ('H · P76 |', 'H · P76 (2019) |', 1),
    ('relación con pp. 73, 75 y 58', 'relación con pp. 58, 73 y 75', 1),
    ('E · P119, P120, P137, P145, P160, P174 |', 'E · P119 (2026), P120 (2003), P137 (2007), P145 (2007), P160 (2026), P174 (2014) |', 1),
    ('opinión P540 (2003) |', 'opinión P540 (2003); P482 (2004) |', 1),
    ('E · P179 (tablas', 'E · P179 (2012; tablas', 1),
    ('E · P213 (161 pacientes), P142 (199 pacientes)', 'E · P213 (2001; 161 pacientes), P142 (2021; 199 pacientes)', 1),
    ('E · P184 (evaluación', 'E · P184 (2026; evaluación', 1),
    ('E · P123, P124, P161 |', 'E · P123 (2016), P124 (2023), P161 (2026) |', 1),
    ('E · P225–P232 |', 'E · P225–P232 (2012–2025) |', 1),
]

# Cap. 2 (v4.6) · sustituciones en líneas centradas: se recalcula x para conservar el centro
SUBC = [
    ('episodios depresivos por hipomaníaco', 'semanas depresivas por cada hipomaníaca', 1),
    ('en el bipolar II (P118)', 'en el bipolar II (P892, 2003)', 1),
]

PARA = [
    # p. 38 · recuadro de evidencia longitudinal, en prosa y con años
    (['Judd: síntomas depresivos y subsindrómicos predominan en las cohortes de bipolar I y II (P12–13); esto informa sobre tiempo sintomático, no sobre altura de picos. Henry (P05): validación',
      'dimensional en 141 pacientes dentro de un ensayo abierto con olanzapina; describe activación/inhibición como un eje y un componente emocional aparte, por lo que no sostiene por sí sola la',
      'independencia de depresión y activación (P04 sí separa la activación de la valencia emocional). La estructura factorial no calibra este atlas ni establece una continuidad causal única.'],
     'Judd: los síntomas depresivos y subsindrómicos predominan en el seguimiento semanal del bipolar I (P12, 2002) y del II (P13, '
     '2003); eso mide el tiempo con síntomas, no la altura de los picos. Henry describe en 141 pacientes de un ensayo abierto un eje '
     'de activación e inhibición y un componente emocional aparte (P05, 2013), lo que no prueba la independencia de depresión y '
     'activación; P04 (2003) sí separa activación y valencia. La estructura factorial no calibra el atlas.', 3),
    # p. 52 · sin aludir a lo que el libro no da
    (['Las escalas de creatividad tienen una validez discutida, y las', 'biografías son muestras de conveniencia (pág. 694). La lámina reúne',
      'lo que el libro cita; los tamaños de efecto de los registros suecos no', 'figuran en el texto.'],
     'Las escalas de creatividad tienen una validez discutida, y las biografías son muestras de conveniencia (pág. 694).', 4),
    # p. 17 · ansiedad en la manía (Solé/Vieta, P193)
    (['La ansiedad en la manía alarga', 'la recuperación y se asocia a', 'suicidalidad. Sin ensayos.'],
     'En la manía, la ansiedad alarga la recuperación y se asocia a suicidalidad (P193); no hay ensayos de su tratamiento.', 4, 14.0),
    # p. 23 · EAWE y EASE, sin aludir a resúmenes
    (['Entrevista semiestructurada con 75 ítems. Se diseñó para experiencias frecuentes, y a veces distintivas,',
      'del espectro esquizofrénico, aunque puede usarse en otras poblaciones. El resumen no da datos psicométricos.',
      'La EASE (P132) explora las anomalías de la experiencia de sí; PubMed no ofrece resumen de ese artículo.'],
     'Entrevista semiestructurada con 75 ítems. Se diseñó para experiencias frecuentes, y a veces distintivas, del espectro '
     'esquizofrénico, aunque puede usarse en otras poblaciones. La EASE (P132) explora, con el mismo método, las anomalías '
     'de la experiencia de sí.', 3),
    # p. 94 · HAM-D
    (['PubMed no ofrece resumen del artículo original, por lo que aquí no se atribuyen datos', 'psicométricos.'],
     'Aquí no se le atribuyen datos psicométricos: el artículo original no los informa en el sentido actual.', 2),
    # p. 6 · condición del diagnóstico de depresión mayor
    (['Episodio depresivo mayor; el trastorno se clasifica como único o recurrente si no hay', 'historia de manía o hipomanía.'],
     'Al menos un episodio depresivo mayor y nunca manía ni hipomanía; el trastorno se clasifica después como episodio único '
     'o recurrente.', 2),
    # p. 7 · nombre del especificador
    (['Fila 22: DSM = manía con características mixtas; ICD-11 = episodio mixto. “Anxious distress”',
      'se conserva en inglés con traducción descriptiva: malestar ansioso; no se certifica una', 'traducción oficial española.'],
     'Fila 22: DSM = manía con características mixtas; ICD-11 = episodio mixto. Fila 09: «con ansiedad» (anxious distress), '
     'como en la p. 17; la CIE-11 usa «con síntomas ansiosos prominentes».', 3),
    # p. 7 · tres reglas de dos meses
    (['Separación depresiva, remisión y continuidad ciclotímica son reglas distintas. CDDR (p. 235)',
      'admite episodios breves en ciclación rápida; no equivale sin más al criterio DSM. No inferirlo', 'de un cruce gráfico.'],
     'El intervalo de dos meses interviene en tres reglas distintas: la separación entre episodios depresivos, la remisión '
     'completa y la continuidad de la ciclotimia. Las CDDR admiten episodios más breves en la ciclación rápida (N3, pág. 235), '
     'de modo que su regla no coincide con la del DSM. Ninguna se deduce de un cruce de curvas.', 5),
    # Cap. 3 (v4.7)
    (['genéricos (G). Los resúmenes de P79 y P80 no sitúan la depresión ni la manía:', 'el atlas no las coloca en el árbol.'],
     'genéricos (G). El árbol no sitúa la depresión ni la manía en un espectro concreto.', 2),
    (['Joffe, Young y MacQueen proponen que manía y depresión serían dos', 'procesos con mecanismos propios; la depresión bipolar no se',
      'distinguiría de la unipolar. PubMed fecha el artículo en 1999 (vol. 1).'],
     'Joffe, Young y MacQueen (1999) proponen que manía y depresión serían dos procesos con mecanismos propios; la depresión '
     'bipolar no se distinguiría de la unipolar.', 3),
    (['Las guías diagnósticas de la ISBD (2008, Ghaemi y cols.)', 'describen el espectro bipolar con criterios operativos.',
      'Ninguna de las tres geometrías se ha contrastado como', 'predictor del tratamiento.'],
     'Las guías diagnósticas de la ISBD (Ghaemi y cols., 2008) describen el espectro bipolar con criterios operativos. Ninguna '
     'de las tres fuentes contrasta su geometría como predictor del tratamiento (P239–P241).', 4),
    (['En el metaanálisis en red de 68 ensayos y 16.073 pacientes que', 'cita la revisión, las diferencias medias estandarizadas fueron',
      '−0,56 con haloperidol, −0,50 con risperidona, −0,43 con', 'olanzapina, −0,37 con litio, −0,36 con carbamazepina y −0,20', 'con valproato.'],
     'En el metaanálisis en red de Cipriani y cols. (2011; 68 ensayos, 16.073 pacientes), citado en P845, la diferencia media '
     'estandarizada frente a placebo fue −0,56 con haloperidol, −0,50 con risperidona, −0,43 con olanzapina, −0,37 con litio, '
     'quetiapina o aripiprazol, −0,36 con carbamazepina y −0,20 con valproato.', 6),
    (['El atlas dibuja la clínica afectiva como un espacio continuo, con la', 'polaridad y el curso como ejes, y conserva los criterios formales como',
      'líneas de decisión. Por eso se sitúa entre los modelos dimensionales y', 'longitudinales, pero sin renunciar a la utilidad de las categorías (P72).'],
     'El atlas dibuja la clínica afectiva como un espacio continuo, con la polaridad y el curso como ejes, y conserva los criterios '
     'formales como líneas de decisión. Por eso se sitúa entre los modelos dimensionales y longitudinales, sin renunciar a la '
     'utilidad de las categorías (P72, 2003).', 4),
    # Cap. 4 (v4.8)
    (['Solo se dibujan los extremos publicados en el resumen (6,7 % y 18,2 % en las mujeres); en los varones, la proporción «se',
      'mantuvo baja» y la línea es esquemática [δ]. Un episodio mixto actual aumentó mucho el riesgo de que el siguiente también',
      'lo fuera. Diagnósticos clínicos, no de investigación.'],
     'Solo se dibujan los dos extremos que da P503 (6,7 % y 18,2 % en las mujeres); en los varones, la proporción «se mantuvo '
     'baja» y la línea es esquemática [δ]. Un episodio mixto actual aumentó mucho el riesgo de que el siguiente también lo fuera. '
     'Diagnósticos clínicos, no de investigación.', 3),
    (['Menos del 5 % de los primeros episodios fue mixto en 2001. En el', 'registro danés, la proporción creció con los episodios en las',
      'mujeres: lo mixto sería sobre todo un fenómeno del curso avanzado.'],
     'En la serie de 2001 (P501), menos del 5 % de los primeros episodios fue mixto. En el registro danés, la proporción creció '
     'con los episodios en las mujeres: lo mixto sería sobre todo un fenómeno del curso avanzado.', 4),
    (['Proporción parecida en los episodios depresivos (30,6 %) y en los (hipo)maníacos (29,3 %). En el TDM con rasgos',
      'mixtos hubo más antecedente familiar de TB (18,1 % frente a 10,8 %). Cifras por diagnóstico tomadas del texto', 'completo.'],
     'Proporción parecida en los episodios depresivos (30,6 %) y en los (hipo)maníacos (29,3 %). En el TDM con rasgos mixtos '
     'hubo más antecedente familiar de TB (18,1 % frente a 10,8 %).', 3),
    (['agitación; aceptarlas multiplica la prevalencia (lámina del', 'umbral, cap. 4). Las cifras de esta lámina usan la regla', 'estricta.'],
     'agitación; aceptarlas multiplica la prevalencia (p. 80). Las cifras de esta lámina usan la regla estricta.', 3),
    (['En 2015 cita a Angst y cols. (> 5.000 pacientes): el 47 % de los episodios depresivos mayores con ≥ 3 síntomas',
      'maníacos, también en el TDM (L05, feb. 2015). Ya en 2007 estimaba «about one-half» (L01, pág. 209). Cifras de',
      'experto, redondeadas; el estudio empírico de N3 da 21,9 % con DSM-5.'],
     'En 2015 cita a Angst y cols. (> 5.000 pacientes): el 47 % de los episodios depresivos mayores con ≥ 3 síntomas '
     'maníacos, también en el TDM (L05, feb. 2015). Ya en 2007 estimaba «aproximadamente la mitad» (L01, pág. 209). '
     'Son cifras de experto, redondeadas; P224 (2018) da el 21,9 % con el DSM-5 (p. 82).', 3),
]

# Cap. 3 (v4.7) · sustituciones exactas en una página concreta (texto idéntico en otras páginas)
SUBP = [
    (59, 'P77, P78', 'P77, 1999; P78, 2003'),
    (65, 'Berk', 'Berk 2007'),
    (65, 'Duffy', 'Duffy 2014'),
    (73, '(sin resumen en PubMed)', ''),
    (87, 'E · L03, L05', 'H · L03, L05'),
]


def _texts(items):
    return [x for x in items if x['k'] == 'text']


def _top(x):
    if x['k'] == 'text':
        return H - x['y']
    bb = bbox(x.get('ops') or [])
    return None if bb is None else H - bb[3]


def _regen(pages, log):
    import pages31 as P31
    for title, fn, t0, t1 in REGEN:
        hit = [n for n, items in pages.items()
               if any(x['k'] == 'text' and x['text'] == title and x['font'] == 'Roboto-Bold' and abs(x['size'] - 30) < .1
                      for x in items)]
        assert len(hit) == 1, ('pages102 REGEN', title, hit)
        n = hit[0]
        def inband(x):
            t = _top(x)
            if t is None:
                return False
            if x['k'] != 'text':
                bb = bbox(x['ops'])
                return t >= t0 and H - bb[1] <= t1
            return t0 <= t <= t1
        new = [x for x in getattr(P31, fn)() if inband(x)]
        old = [x for x in pages[n] if inband(x)]
        assert new and old, ('pages102 REGEN vacía', title)
        keep = [x for x in pages[n] if not inband(x)]
        pages[n][:] = keep[:1] + new + keep[1:]
        log.append((n, 'REGEN %s: %d elementos' % (title, len(old)), '%d elementos' % len(new)))


def apply(pages, log):
    import os
    if os.environ.get('P102_DUMP'):
        with open(os.environ['P102_DUMP'], 'w') as f:
            for n in sorted(pages):
                for x in _texts(pages[n]):
                    f.write('%d\t%.1f\t%.1f\t%s\t%.1f\t%s\n' % (n, x['x'], H - x['y'], x['font'], x['size'], x['text']))
    _regen(pages, log)
    for old, new, want in SUB:
        hits = [(n, x) for n, items in pages.items() for x in _texts(items) if old in x['text']]
        assert len(hits) == want, ('pages102 SUB', old[:70], len(hits))
        for n, x in hits:
            t = x['text'].replace(old, new)
            log.append((n, x['text'], t))
            x['text'] = t
    for old, new, want in SUBC:
        hits = [(n, x) for n, items in pages.items() for x in _texts(items) if x['text'] == old]
        assert len(hits) == want, ('pages102 SUBC', old, len(hits))
        for n, x in hits:
            c = x['x'] + sw(old, x['font'], x['size']) / 2
            x['text'] = new
            x['x'] = c - sw(new, x['font'], x['size']) / 2
            log.append((n, old, new))
    for pg, old, new in SUBP:
        hits = [x for x in _texts(pages[pg]) if x['text'] == old]
        assert len(hits) == 1, ('pages102 SUBP', pg, old, len(hits))
        hits[0]['text'] = new
        log.append((pg, old, new))
    for entry in PARA:
        olds, new, maxl = entry[:3]
        up = entry[3] if len(entry) > 3 else 0.0
        hits = []
        for n, items in pages.items():
            ts = _texts(items)
            for k, x in enumerate(ts):
                if x['text'] == olds[0]:
                    hits.append((n, ts, k))
        assert len(hits) == 1, ('pages102 PARA', olds[0][:70], len(hits))
        n, ts, k = hits[0]
        x0 = ts[k]
        run = [x0]
        for o in olds[1:]:
            nx = [y for y in ts if y['text'] == o and abs(y['x'] - x0['x']) < 0.6 and y['font'] == x0['font']]
            assert len(nx) == 1, ('pages102 PARA línea', o[:60])
            run.append(nx[0])
        run.sort(key=lambda y: -y['y'])
        lead = (run[0]['y'] - run[1]['y']) if len(run) > 1 else x0['size'] * 1.45
        width = max(sw(y['text'], y['font'], y['size']) for y in run) + 6
        lines = wrap(new, x0['font'], x0['size'], width)
        assert len(lines) <= maxl, ('pages102 PARA: no cabe', olds[0][:50], len(lines))
        items = pages[n]
        for y in run:
            items.remove(y)
        for j, ln in enumerate(lines):
            z = dict(x0)
            z['text'] = ln
            z['y'] = run[0]['y'] + up - j * lead
            items.append(z)
        log.append((n, ' / '.join(olds), ' / '.join(lines)))
