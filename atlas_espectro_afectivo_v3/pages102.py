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
    ('Cotejo del corpus aportado con PubMed', 'pages38.p112', 120.0, 790.0),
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
     'E · P118 (2025), P144 (2009), P147 (2004), P155 (2007), P156 (2019), P157 (2017), P162 (2024), P163 (2023) | L13, págs. 174–175 |', 1),
    ('Prevalencia en adultos de EE. UU. · NCS-R (P155)', 'Prevalencia en adultos de EE. UU. · NCS-R (P155, 2007)', 1),
    ('Bipolaridad subumbral dentro de la depresión mayor (P144)', 'Bipolaridad subumbral dentro de la depresión mayor (P144, 2009)', 1),
    ('La forma subumbral es la más frecuente del espectro y la depresión ocupa la mayor parte del tiempo enfermo.',
     'Definida con amplitud, la forma subumbral es la más frecuente del espectro, y la depresión ocupa la mayor parte del tiempo enfermo.', 1),
    ('más de 85 000 adultos', 'más de 85.000 adultos', 1),
    ('comórbidas. Posición teórica (p. 60).', 'comórbidas. Es una posición teórica (véase la p. 60).', 1),
    ('(P217–P220).', '(P217–P220, 2017–2025).', 1),
    ('276 221 participantes', '276.221 participantes', 1),
    ('61 392 adultos de 11 países con la CIDI 3.0 (P196; véase la p. 133).', '61.392 adultos de 11 países con la CIDI 3.0 (P196; véase la p. 162).', 1),
    ('95 786 pacientes', '95.786 pacientes', 1),
    ('E · P21 (validación de la BSDS)', 'E · P21 (validación de la BSDS, 2005)', 1),
    ('H · P206 (tablas 3 y 4; derivadas de Akiskal)', 'H · P206 (2008; tablas 3 y 4, derivadas de Akiskal)', 1),
    ('2014 | relación con pp. 46 y 7', '2014 | relación con pp. 25 y 46', 1),   # v4.32: con «2014» para no tocar «… y 70»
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
     'H · modelo de Malhi y colaboradores (P75, 2018; P76, 2019) | E · antecedente histórico (P74, 2002)', 1),
    # v4.31: «56, 57–58» porque la lámina de Watson se inserta tras la p. 56 y la cabecera no debe abarcarla
    ('remite a pp. 6, 9–10, 39, 56, 57–58, 75, 121–124, 126, 128 y 130–132', 'remite a pp. 9–10, 39, 56, 57–58 y 75', 1),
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
     'H · L05 (feb. 2015, feb. 2017), L03 (2019, cap. 19), L01 (2008) | E · P254 (2012), P260 (2000), P693 (2018)', 1),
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
    # Cap. 5 (v4.9)
    ('la tabla de la ISBD está en la p. 98.', 'la tabla de la ISBD está en la p. 102.', 1),
    ('Carta con modelos de respuesta al ítem', 'Análisis de respuesta al ítem', 1),
    ('(Judd 2003) (págs. 18–19).', '(Judd 2003; P13) (págs. 18–19).', 1),
    ('Más de 1000 historias', 'Más de 1.000 historias', 1),
    ('2161 pacientes bipolares frente a 81 932 controles', '2.161 pacientes bipolares frente a 81.932 controles', 1),
    ('. Enlaza con la p. 73.', '. Enlaza con la p. 76.', 1),
    ('magnitud actual (pp. 93 y 104).', 'magnitud actual (p. 106).', 1),
    ('casi siempre depresión (p. 104).', 'casi siempre depresión (p. 105).', 1),
    ('el especificador «con ansiedad» (p. 7).', 'el especificador «con ansiedad» (pp. 7 y 11–13).', 1),
    ('justifiquen. El', 'justifiquen. Se', 1),
    ('registro indexa, entre otros, corticoides,', 'citan, entre otros fármacos, corticoides,', 1),
    ('no son probabilidades individuales (G).', 'no son probabilidades individuales (I).', 1),
    ('añadiendo “psicosis” a', 'añadiendo «psicosis» a', 1),
    ('sección 6A21, pp. 170–176 (N3)', 'sección 6A21, págs. 170–176 (N3)', 1),
    ('catatonía, pp. 201–207 (N3)', 'catatonía, págs. 201–207 (N3)', 1),
    ('la comparación del resumen;', 'la comparación de P71;', 1),
    ('24 estudios y 3714 pacientes', '24 estudios y 3.714 pacientes', 1),
    ('(lámina de conversión, cap. 6).', '(p. 134).', 1),
    ('declaración de conflictos impresa.', 'declaración de conflictos de interés.', 1),
    # Cap. 6 (v4.10)
    ('La p. 110 reúne', 'La p. 138 reúne', 1),
    ('El registro sueco BipoläR (p. 110)', 'El registro sueco BipoläR (p. 138)', 1),
    ('relación con pp. 134, 135 y 94', 'relación con pp. 134, 135 y 93', 1),
    ('relación con pp. 155 y 153', 'relación con pp. 155 y 157', 1),
    ('Las láminas 01–09 dibujan episodios;', 'Los cursos 01–09 dibujan episodios;', 1),
    ('y a la reevaluación de la lámina 12 (p. 184).', 'y a la reevaluación del curso 12 (p. 184).', 1),
    ('G · lámina 10 en p. 152', 'G · curso 10 en p. 152', 1),
    ('Lámina 10 (p. 152): ilustración no calibrada.', 'Curso 10 (p. 152): ilustración no calibrada.', 1),
    ('ingresados a los 34–38 años (Angst', 'ingresados tras 34–38 años de seguimiento (Angst', 1),
    ('100 personas-año (texto completo). P218', '100 personas-año. P218', 1),
    ('(P236; texto completo)', '(P236)', 1),
    ('(P294, texto completo)', '(P294)', 1),
    ('N3 (CDDR 2024, p. 243)', 'N3 (CDDR 2024, pág. 243)', 2),
    ('L13 pág. 122–123', 'L13, págs. 122–123', 1),
    ('ansiedad comorbida', 'ansiedad comórbida', 1),
    ('de 1469 sintomáticos', 'de 1.469 sintomáticos', 1),
    ('con 1344 participantes', 'con 1.344 participantes', 1),
    ('(Dittmann y cols., 2008)', '(Dittmann y colaboradores, 2008)', 1),
    ('(Simonsen y cols., 2008)', '(Simonsen y colaboradores, 2008)', 1),
    ('(cifras de P193).', '(P198, 2023, según P193).', 1),
    ('Tabla 1 del artículo:', 'Tabla 1 de P185:', 1),
    ('Metaanálisis de Depp y cols. (2012)', 'Metaanálisis de Depp y colaboradores (2012)', 1),
    # Cap. 7 (v4.11)
    ('3863 hijos de padres', '3.863 hijos de padres', 1),
    ('y 3158 hijos de controles', 'y 3.158 hijos de controles', 1),
    ('(n = 1078) y 0,5–1,3', '(n = 1.078) y 0,5–1,3', 1),
    ('recurrencia (n = 1000).', 'recurrencia (n = 1.000).', 1),
    ('pp. 25, 107–108 y 191.', 'pp. 25, 107–108 y 193–195.', 1),
    ('(Tohen y cols., 2009)', '(Tohen y colaboradores, 2009)', 1),
    ('(Swann y cols., 2013)', '(Swann y colaboradores, 2013)', 1),
    ('(Faedda y cols., 2019)', '(Faedda y colaboradores, 2019)', 1),
    # Cap. 8 (v4.12)
    ('% de 85 pacientes no seleccionados (P210, 2000); muestras terciarias', '23\u00a0% de 85 pacientes no seleccionados (P210, 2000); muestras terciarias', 1),
    ('no bastan (N4; p.', 'no bastan (N4;', 1),
    ('183). La lámina 13 (p. 185) ilustra', 'p.\u00a0183). El curso 13 (p. 185) ilustra', 1),
    ('no atribuible a otra causa (pp.', 'no atribuible a otra causa (N4;', 1),
    ('133–183).', 'p.\u00a0183).', 1),
    ('bajó del 60 al 45', 'bajó del 60 al', 1),
    ('% (submuestras pequeñas; en L02)', '45\u00a0% (submuestras pequeñas; en L02)', 1),
    ('Posición de Ghaemi y cols. (2003, P244)', 'Posición de Ghaemi y colaboradores (2003, P244)', 1),
    ('la lámina 14 (p. 190) lo ilustra', 'el curso 14 (p. 190) lo ilustra', 1),
    ('La lámina 14 (p. 190) muestra', 'El curso 14 (p. 190) muestra', 1),
    ('1785 mujeres con 3017 nacidos vivos', '1.785 mujeres con 3.017 nacidos vivos', 1),
    ('Revisión clínica de Solmi y cols. (2017)', 'Revisión clínica de Solmi y colaboradores (2017)', 1),
    ('la ansiedad comórbida fue del 56,5', 'la ansiedad comórbida fue del', 1),
    ('% en TB II, 52,5 % en depresión mayor', '56,5\u00a0% en TB II, 52,5 % en depresión mayor', 1),
    ('9 encuestas, 218 397 personas', '9 encuestas, 218.397 personas', 1),
    ('40 estudios, 14 914 personas', '40 estudios, 14.914 personas', 1),
    ('y la obesidad (15,0', 'y la obesidad', 1),
    ('%) superan a la población', '15,0\u00a0%) superan a la población', 1),
    ('(28 estudios; n = 5273)', '(28 estudios; n = 5.273)', 1),
    ('(14 estudios; n = 1814)', '(14 estudios; n = 1.814)', 1),
    ('7466 adolescentes estadounidenses', '7.466 adolescentes estadounidenses', 1),
    # Cap. 9 (v4.13)
    ('Lámina 15 en la p. 207.', 'Curso 15 en la p.\u00a0207.', 1),
    ('(p. 107). Lámina 16', '(p. 107). Curso 16', 1),
    ('o Europa; 1383 jóvenes', 'o Europa; 1.383 jóvenes', 1),
    ('observacionales (8808 mayores)', 'observacionales (8.808 mayores)', 1),
    ('cualquier causa (p. 415). En el trastorno', 'cualquier causa (p. 216). En el trastorno', 1),
    ('con la mortalidad de la p. 374.', 'con la mortalidad de la p.\u00a0216.', 1),
    ('(Goldstein y cols.), revisión', '(Goldstein y colaboradores), revisión', 1),
    ('(Goldstein y cols., 2020), revisión selectiva de', '(Goldstein y colaboradores, 2020), revisión selectiva de', 1),
]

# Cap. 2 (v4.6) · sustituciones en líneas centradas: se recalcula x para conservar el centro
SUBC = [
    ('episodios depresivos por hipomaníaco', 'semanas depresivas por cada hipomaníaca', 1),
    ('en el bipolar II (P118)', 'en el bipolar II (P13, 2003)', 1),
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
     'Las guías de la ISBD (Ghaemi y colaboradores, 2008) describen el espectro con criterios operativos. Ninguna '
     'de las tres fuentes contrasta su geometría como predictor del tratamiento (P239–P241).', 4),
    (['En el metaanálisis en red de 68 ensayos y 16.073 pacientes que', 'cita la revisión, las diferencias medias estandarizadas fueron',
      '−0,56 con haloperidol, −0,50 con risperidona, −0,43 con', 'olanzapina, −0,37 con litio, −0,36 con carbamazepina y −0,20', 'con valproato.'],
     'En el metaanálisis en red de Cipriani y colaboradores (2011; 68 ensayos, 16.073 pacientes), citado en P845, la diferencia media '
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
     'En 2015 cita a Angst y colaboradores (> 5.000 pacientes): el 47 % de los episodios depresivos mayores con ≥ 3 síntomas '
     'maníacos, también en el TDM (L05, feb. 2015). Ya en 2007 estimaba «aproximadamente la mitad» (L01, pág. 209). '
     'Son cifras de experto, redondeadas; P224 (2018) da el 21,9 % con el DSM-5 (p. 82).', 3),
    # Cap. 5 (v4.9)
    (['Es opinión de experto (E6), como la de Ghaemi. La validación de 2015 se cita a través del libro y no se ha cotejado con',
      'el artículo original. Los puntos A a E son un esquema didáctico, no una escala validada.'],
     'Es opinión de experto (E6), como la de Ghaemi. La validación (P924, 2015) usó 1.903 pacientes de una sola consulta y un evaluador '
     'sin enmascarar. Los puntos A a E son un esquema didáctico, no una escala validada.', 2),
    (['autoaplicados: sensibilidad global en torno al 84 % y especificidad del 72', '% (Mulrow 1995; Fountoulakis 2007; pág. 422).'],
     'autoaplicados: sensibilidad global en torno al 84 % y especificidad del 72 % (Mulrow 1995; Fountoulakis 2007; pág. 422).', 2),
    (['(Coryell 1984; Endicott 1985). El riesgo mórbido de bipolar II fue del 6,1', '% en los familiares de pacientes con bipolar II y del 1,8 % en los de',
      'bipolar I (Heun y Maier 1993) (págs. 17–18).'],
     '(Coryell 1984; Endicott 1985). El riesgo mórbido de bipolar II fue del 6,1 % en los familiares de pacientes con bipolar II y del '
     '1,8 % en los de bipolar I (Heun y Maier 1993) (págs. 17–18).', 3),
    (['El tiempo vivido, la pérdida de resonancia afectiva, el cuerpo, la intersubjetividad y el sentido del futuro pueden enriquecer la descripción clínica. Esta edición los conserva como',
      'preguntas abiertas de entrevista; no añade una escala fenomenológica ni interpreta sus respuestas como evidencia de bipolaridad. Una ampliación teórica de esa capa requeriría un',
      'marco y bibliografía propios.'],
     'El tiempo vivido, la pérdida de resonancia afectiva, el cuerpo, la intersubjetividad y el sentido del futuro pueden enriquecer la '
     'descripción clínica. El atlas los recoge como preguntas abiertas de entrevista y desarrolla su marco teórico en las pp. 26–33; no los '
     'convierte en escala ni lee sus respuestas como prueba de bipolaridad.', 3),
    (['Las capas transversales no son una escala de gravedad. El deterioro funcional puede fluctuar y recuperarse; la psicosis requiere atribución y evaluación propias.'], 'Las capas transversales no son una escala de gravedad. El deterioro funcional puede fluctuar y recuperarse; la psicosis requiere atribución y evaluación propias.', 1, 10.0),
    (['Véase también: periparto pp. 189–190 · diferenciales p. 108 · vivencia y tiempo vivido p. 22 · tradición fenomenológica pp. 26–33 · psicosis cicloide p. 115.'], 'Véase también: periparto pp. 189–190 · diferenciales p. 108 · vivencia y tiempo vivido p. 22 · tradición fenomenológica pp. 26–33 · psicosis cicloide p. 115.', 1, 10.0),
    # Cap. 6 (v4.10)
    (['En la cohorte NIMH (CDS), 146 pacientes con TB I y hasta 20', 'años de seguimiento (media 12,8) estuvieron sintomáticos el 47',
      '% del tiempo: el 32 % del total en depresión, el 9 % en manía o', 'hipomanía y el 6 % en estados mixtos. La depresión',
      'subsindrómica fue casi tres veces más frecuente que la mayor', '(pág. 145, tras Judd 2002).'],
     'En la cohorte NIMH (CDS), 146 pacientes con TB I y hasta 20 años de seguimiento (media 12,8) estuvieron sintomáticos el '
     '47\u00a0% del tiempo: el 32\u00a0% del total en depresión, el 9\u00a0% en manía o hipomanía y el 6\u00a0% en estados mixtos. La '
     'depresión subsindrómica fue casi tres veces más frecuente que la mayor (pág. 145, tras Judd 2002).', 6),
    # Cap. 7 (v4.11)
    (['123 personas en estadios 0–4: la densidad de conexiones bajó', 'del estadio 0 al 3 y subió en el 4. Hallazgo de grupo, sin prueba',
      'individual. Los estadios clásicos de la manía (P154) carecen de', 'resumen en PubMed.'],
     '123 personas en estadios 0–4: la densidad de conexiones bajó del estadio 0 al 3 y subió en el 4. Hallazgo de grupo, sin prueba '
     'individual. Los estadios de Carlson y Goodwin (P154, 1973) describen el episodio maníaco, no el curso.', 4),
    (['Más de la mitad de los jóvenes con el perfil alto no convirtió.', 'Visitas cada dos años; pocos casos de bipolar I o II; edad',
      'media inicial inferior a 12 años. Los tamaños muestrales', 'difieren entre el manuscrito y el resumen publicado.'],
     'Más de la mitad de los jóvenes con el perfil alto no convirtió. Visitas cada dos años; pocos casos de bipolar I o II; edad media '
     'inicial inferior a 12 años. Los tamaños muestrales del resumen y del cuerpo del artículo no coinciden.', 4),
    (['Los tres documentos son consensos: ordenan la evidencia', 'y proponen términos, pero ninguno valida por sí mismo un',
      'predictor ni un criterio. El estadiaje de la ISBD está en la p.', '171.'],
     'Los tres documentos son consensos: ordenan la evidencia y proponen términos, pero ninguno valida por sí mismo un predictor ni '
     'un criterio. El estadiaje de la ISBD está en la p.\u00a0171.', 4),
    # Cap. 8 (v4.12)
    (['Continuar el antidepresivo se asoció con una tendencia a menos síntomas depresivos (diferencia de −1,84 criterios DSM-IV) y con',
      'una recaída depresiva algo más tardía (HR 2,13 [1,00–4,56]), sin más síntomas maníacos. No mejoró los episodios nuevos ni el',
      'tiempo en remisión. El intervalo publicado de la diferencia (−0,08 a 3,77) no contiene la estimación puntual; se reproduce tal como',
      'figura en el resumen.'],
     'Continuar el antidepresivo se asoció con una tendencia a menos síntomas depresivos (diferencia de −1,84 criterios DSM-IV) y con '
     'una recaída depresiva algo más tardía (HR 2,13 [1,00–4,56]), sin más síntomas maníacos. No mejoró los episodios nuevos ni el '
     'tiempo en remisión. El intervalo publicado de la diferencia (−0,08 a 3,77) no contiene la estimación puntual; se reproduce tal como '
     'se publicó.', 4),
    (['Un análisis agregado muestra que la duración se asocia con la respuesta al placebo y con la separación fármaco-placebo, que es el',
      'supuesto de la lámina. El resumen no da el sentido de la relación, y el atlas no lo deduce.'],
     'Un análisis agregado muestra que la duración se asocia con la respuesta al placebo y con la separación fármaco-placebo, que es el '
     'supuesto de la lámina. El sentido de esa relación no se precisa, y el atlas no lo deduce.', 2),
    (['Preguntar por discriminación, ocultación y apoyo forma parte de la historia, sin presuponer',
      'patología. Enlaza con el riesgo suicida (p. 415) y con el chemsex (p. 191). No se localizaron',
      'datos específicos de trastorno bipolar en personas LGTB que cumplieran los criterios de', 'selección del atlas.'],
     'El modelo de Meyer cuenta el prejuicio, el rechazo esperado y la ocultación entre los procesos de estrés (P67). Enlaza con el riesgo '
     'suicida (p.\u00a0415) y con el chemsex (p.\u00a0191). Faltan datos de trastorno bipolar diagnosticado en personas LGTB; '
     'P709 (abajo) mide síntomas maníacos, no diagnósticos.', 4),
    (['Es un dato prospectivo sobre el polo maníaco, que faltaba en la lámina: la discriminación por orientación sexual precedió a más',
      'síntomas maníacos, ajustando por síntomas maníacos, ansiosos y depresivos previos, consumo, ingresos y otras covariables.'],
     'Es un dato prospectivo sobre el polo maníaco: la discriminación por orientación sexual precedió a más síntomas maníacos, '
     'ajustando por síntomas maníacos, ansiosos y depresivos previos, consumo, ingresos y otras covariables.', 2),
    (['Mide síntomas en una escala, no diagnósticos de trastorno bipolar, por lo que la nota de la derecha sigue vigente. La discriminación',
      'es percibida y autoinformada, y la orientación sexual de los participantes no se analiza por separado en el resumen.'],
     'Mide síntomas en una escala, no diagnósticos de trastorno bipolar, por lo que la nota de la derecha sigue vigente. La discriminación '
     'es percibida y autoinformada, y la orientación sexual de los participantes no se informa por separado.', 2),
    # Cap. 9 (v4.13)
    (['Las cifras de la izquierda agrupan los tres diagnósticos. Por separado, el resumen solo precisa que el trastorno bipolar, como los',
      'otros dos, aumentó el riesgo de muerte cardiovascular; los aumentos de cardiopatía, ictus e insuficiencia cardiaca los especifica',
      'solo para la esquizofrenia o la depresión mayor.'],
     'Las cifras de la izquierda agrupan los tres diagnósticos. Por separado, el trastorno bipolar aumentó, como los otros dos, el riesgo '
     'de muerte cardiovascular; los aumentos de cardiopatía, ictus e insuficiencia cardiaca se especifican solo para la esquizofrenia o '
     'la depresión mayor.', 3),
    (['Carvalho, Firth y Vieta (NEJM, 2020) es una revisión clínica de', 'todo el trastorno; según su indexación en PubMed, trata',
      'factores de riesgo, suicidio, antipsicóticos, psicoterapia y', 'TEC. Lectura recomendada; no aporta datos propios.'],
     'Carvalho, Firth y Vieta (NEJM, 2020) es una revisión clínica de todo el trastorno: factores de riesgo, suicidio, antipsicóticos, '
     'psicoterapia y TEC. Lectura recomendada; no aporta datos propios.', 4),
]

# Cap. 3 (v4.7) · sustituciones exactas en una página concreta (texto idéntico en otras páginas)
SUBP = [
    (59, 'P77, P78', 'P77, 1999; P78, 2003'),
    (65, 'Berk', 'Berk 2007'),
    (65, 'Duffy', 'Duffy 2014'),
    (73, '(sin resumen en PubMed)', ''),
    (87, 'E · L03, L05', 'H · L03, L05'),
    # Cap. 5 (v4.9) · cabeceras y pastillas
    (92, 'E/I · P193 (tabla 1, revisión narrativa de 19 autores, 380 referencias) | G · remisiones del atlas | relación con p. 59',
         'E/I · P193 (2022; tabla 1, revisión narrativa de 19 autores, 380 referencias) | G · remisiones del atlas | relación con p. 59'),
    (93, 'E · propiedades psicométricas atribuidas a P19–P21 | I · uso en el atlas; sin trasladar puntuaciones a la geometría',
         'E · propiedades psicométricas atribuidas a P19 (2000), P20 (2005) y P21 (2005) | I · uso en el atlas; sin trasladar puntuaciones a la geometría'),
    (94, 'E · propiedades psicométricas atribuidas a P22–P28 | I · límites de uso; las puntuaciones no entran en la geometría',
         'E · propiedades psicométricas atribuidas a P22 (1978), P23 (1979), P24 (2003), P25 (1960), P26 (2001) y P28 (2005) | I · límites de uso; las puntuaciones no entran en la geometría'),
    (95, 'E · L14 (2015), tabla 14.1 (págs. 423–424) y §14.2 (págs. 421–430) | E · opinión de experto, 2014 | I · lista básica del autor, no exhaustiva | relación con pp. 93 y 94',
         'E · L14 (2015), tabla 14.1 (págs. 423–424) y §14.2 (págs. 421–430) | H · opinión del autor (L14) | I · lista básica del autor, no exhaustiva | relación con pp. 93 y 94'),
    (95, 'Es una lista de 2014 y no recoge la PHQ-9 ni la QIDS. Los datos de', 'Con datos hasta 2014, no recoge la PHQ-9 ni la QIDS. Los datos de'),
    (96, 'E (experto) · L17 (2016), caps. 1 y 2 | E · P147 (2004) | I · el índice se cita según L17; su validación, también',
         'H · L17 (2016), caps. 1 y 2 | E · P147 (2004), P924 (2015) | I · el índice se cita según L17 y su validación según P924'),
    (96, 'la especificidad de 0,90 frente a la MINI 6.0 (Aiken y colaboradores, 2015, según L17). Las celdas con guion no se transcriben aquí.',
         'la especificidad de 0,90 frente a la MINI 6.0 (Aiken y colaboradores, 2015; P924). Los guiones remiten a L17, cap. 2.'),
    (97, 'E4 · P850 (validación, 139 adultos, 2021) | E4 · P851 (autoinforme, 71.247 personas, 2015) | I · estado asignado por el atlas | relación con pp. 93 y 98',
         'E · P850 (validación, 139 adultos, 2021) | E · P851 (autoinforme, 71.247 personas, 2015) | I · estado asignado por el atlas | relación con pp. 93 y 98'),
    (97, 'E4 · P850 | I', 'E · P850 | I'),
    (97, 'E4 · P851', 'E · P851'),
    (98, 'E · P14, P18, P34, P37 | I · justifican seguimiento y reevaluación; ninguno diagnostica por sí solo',
         'E · P14 (2011), P18 (2005), P34 (2011), P37 (2019) | I · justifican seguimiento y reevaluación; ninguno diagnostica por sí solo'),
    (102, 'E6 · P264 (2008), grupo de trabajo de la ISBD, tabla 1 y cap. 1 | E6 · P202 (2000) | I · contraste con el DSM-5 (2013)',
          'H · P264 (2008), grupo de trabajo de la ISBD, tabla 1 y cap. 1 | E · P202 (2000) | I · contraste con el DSM-5 (2013)'),
    (103, 'E4 · P778–P786 (2005; transversales) | E5–E6 · P777 (revisión de historias y opinión) | I · centros de referencia, sin enmascarar; definiciones del espectro distintas',
          'E · P778–P787 (2005; transversales) | H · P777 (2005; revisión de historias y opinión) | I · centros de referencia, sin enmascarar; definiciones del espectro distintas'),
    (104, 'E · P06 (texto completo), P189–P192 | E · P695 (2016) | H · estudios pequeños o preclínicos | relación con pp. 7, 38, 93–94, 108 y 226',
          'E · P06 (2000), P189–P190 (2026) | E · P695 (2016) | H · P191–P192 (2026), estudios pequeños o preclínicos | relación con pp. 7, 38, 76, 93–94, 108 y 226'),
    (104, 'Área bajo la curva. 87 y 87 pacientes ingresados; retrospectivo, sin validación externa.',
          'Área bajo la curva. 87 unipolares y 87 bipolares ingresados (2022–2024); retrospectivo, sin validación externa.'),
    (105, 'E · P202, P210, P18 | I · cifras de época, en parte de resúmenes de congreso | relación con pp. 6, 93, 98 y 104',
          'E · P202 (2000), P210 (2000), P206 (2008), P18 (2005) | I · cifras de época, en parte de resúmenes de congreso | relación con pp. 6, 93, 98 y 106'),
    (106, 'E · P222 (59 estudios, 2000–2022), P223 (2002) | G · franjas de edad | relación con p. 104 y con la lámina de infradiagnóstico',
          'E · P222 (59 estudios, 2000–2022), P223 (2002) | G · franjas de edad | relación con p. 105'),
    (106, 'El 57 % había recibido antes el diagnóstico de TDM. Texto completo; muestra clínica de un centro.',
          'El 57 % había recibido antes el diagnóstico de TDM, en una muestra clínica de un solo centro (P223).'),
    (107, 'E · P42, P44 | I · preguntas abiertas de entrevista | H · propuestas de los autores marcadas',
          'E · P42 (1978), P44 (2009) | I · preguntas abiertas de entrevista | H · propuestas de los autores marcadas'),
    (108, 'E · P29, P30, P35, P37, P42–P44 | I · preguntas de entrevista | F · esquizoafectivo: p. 114',
          'E · P29 (2013), P30 (2015), P35 (2015), P37 (2019), P42 (1978), P43 (2007), P44 (2009), P45–P51 (2006–2011) | I · preguntas de entrevista | F · esquizoafectivo: p. 114'),
    (109, 'E · P247 (2019) | E · P262 (2013), L03 (2019, apéndice II), L05 (jun. 2017) | I · proceso frente a cuadro | relación con p. 108',
          'E · P247 (2019) | H · P262 (2013), L03 (2019, apéndice II), L05 (jun. 2017) | I · proceso frente a cuadro | relación con p. 108'),
    (110, 'E · P450 (2020), tablas 2 y 3 del texto completo | I · eficiencia en una muestra clínica, no en la población | relación con pp. 109, 111 y 23',
          'E · P450 (2020), tablas 2 y 3 | I · eficiencia en una muestra clínica, no en la población | relación con pp. 109, 111 y 23'),
    (112, 'E · P460 (2014, revisión sistemática), P461–P466 | E · opinión de Ghaemi en P460 | I · el TOC sigue al ánimo | relación con pp. 194, 180 y 209',
          'E · P460 (2014, revisión sistemática), P461 (2010), P462 (2007), P463 (2010), P464 (2012), P465 (2011), P466 (2024) | H · opinión de Ghaemi en P460 | I · el TOC sigue al ánimo | relación con pp. 194, 180 y 209'),
    (113, 'E · P497 (2022), P498 (2022), P499 (2025), P500 (2004), P526 (2004), P527 (2003) | H · P528 (2006) | relación con pp. 111, 109 y 46',
          'E · P497 (2022), P498 (2022), P499 (2025), P500 (2004), P526 (2004), P527 (2003) | H · P528 (2006) | relación con pp. 111, 109, 46 y 199'),
    (114, 'Véase también: periparto pp. 189–190 · diferenciales p. 108 · vivencia y tiempo vivido p. 22 · psicosis cicloide p. 115.',
          'Véase también: periparto pp. 189–190 · diferenciales p. 108 · vivencia y tiempo vivido p. 22 · tradición fenomenológica pp. 26–33 · psicosis cicloide p. 115.'),
    (115, 'E · P71 | I · P70 (revisión conceptual) | G · posición ordinal, sin escala | I · relación con pp. 108 y 114',
          'E · P71 (2003) | I · P70 (2002; revisión conceptual) | G · posición ordinal, sin escala | I · relación con pp. 108 y 114'),
    (116, 'E · P116, P125–P131, P177 | E · P696 (2016), P1497 (1978) | I · categoría de frontera | relación con pp. 9, 114–115 y 223',
          'E · P116 (2016), P125–P127 (2015–2016), P128 (2012), P129 (1999), P130 (2010), P131 (2008), P177 (2003) | E · P696 (2016), P1497 (1978) | I · categoría de frontera | relación con pp. 9, 114–115 y 223'),
    (117, 'E · P233 (2005), P234 (2007), P235 (2026), P217, P218 | I · señal de polaridad | relación con pp. 115–116',
          'E · P233 (2005), P234 (2007), P235 (2026), P217 (2017), P218 (2018) | I · señal de polaridad | relación con pp. 115–116 y 134'),
    # Cap. 6 (v4.10) · cabeceras, pastillas y líneas exactas
    (133, 'I/G · relaciones clínicas posibles | evidencia de seguimiento P14; sin tasas trasladadas al gráfico',
          'I/G · relaciones clínicas posibles | evidencia de seguimiento P14 (2011) y P18 (2005); sin tasas trasladadas al gráfico'),
    (135, 'E · P469 (2020), P470 (2009), P471 (2021), P472 (2024), P512 (2004) | E · opinión P542 (2014), revisión P538 (2008) | relación con pp. 134, 133 y 206',
          'E · P469 (2020), P470 (2009), P471 (2021), P472 (2024), P512 (2004) | E · revisión P538 (2008) | H · editorial P542 (2014) | relación con pp. 134, 133 y 206'),
    (135, 'E · P512', 'E/H · P512'),
    (135, 'E · P538, P542', 'E · P538 | H · P542'),
    (137, 'E · P01 (tablas 3–6), P13 (tablas 2–5) | E · P699 (2004) | I · cronicidad y gravedad son ejes distintos | relación con pp. 121–124, 126, 128, 130–132 y 154',
          'E · P01 (2003; tablas 3–6), P13 (2003; tablas 2–5) | E · P699 (2004) | I · cronicidad y gravedad son ejes distintos | relación con pp. 121–132 y 154'),
    (137, 'El resumen del artículo da 59,1 % y 1,9 % para el bipolar II; la tabla y el texto, 51,9 % y 1,4 %.',
          'P01 da 59,1 % y 1,9 % en el resumen, y 51,9 % y 1,4 % en la tabla y el texto, que son las que usa el atlas.'),
    (139, 'E · P178 (tablas 2–5) | E · P700 (2010) | I · ¿espectro o trastornos distintos? | relación con pp. 7, 39 y 137',
          'E · P178 (2003; tablas 2–5) | E · P700 (2010) | I · ¿espectro o trastornos distintos? | relación con pp. 7, 39 y 137'),
    (140, 'E · L13 (2007; 37 estudios desde 1907) | E · opinión de expertos, 2007 | I · el descenso mezcla cohorte y definición | relación con pp. 139 y 141',
          'E · L13 (2007; 37 estudios desde 1907) | H · opinión de expertos (L13, 2007) | I · el descenso mezcla cohorte y definición | relación con pp. 139 y 141'),
    (141, 'E · P61–P63 | H · propuesta probabilística (P63) | I · ningún rasgo es patognomónico',
          'E · P61 (2006), P62 (2014) | H · propuesta probabilística (P63, 2008) | I · ningún rasgo es patognomónico'),
    (148, 'E · P11 (2008), P473 (2016), P474 (2002), P475 (2026), P525 (2025), P537 (2020) | E · P149 (2000), opinión P524 (2009) | H · P523 (2004) | relación con pp. 146 y 147',
          'E · P11 (2008), P473 (2016), P474 (2002), P475 (2026), P525 (2025), P537 (2020) | E · P149 (2000) | H · P523 (2004), opinión P524 (2009) | relación con pp. 146 y 147'),
    (149, 'E2 · P857 (metaanálisis, 2022) | E3 · P858 (ECA STEP-BD, análisis secundario a priori, 2015) | I · estado asignado por el atlas | relación con pp. 146 y 412',
          'E · P857 (metaanálisis, 2022) | E · P858 (ECA STEP-BD, análisis secundario a priori, 2015) | I · estado asignado por el atlas | relación con pp. 146 y 412'),
    (149, 'E3 · P858', 'E · P858', 2),
    (150, 'E · P180 (metaanálisis de 12 estudios naturalistas, 5.837 pacientes) | E · P697 (2006) | I · relación con pp. 141, 274–275 y 278',
          'E · P180 (2017; metaanálisis de 12 estudios naturalistas, 5.837 pacientes) | E · P697 (2006) | I · relación con pp. 141, 274–275 y 278'),
    (152, 'E · P52 (2003), P54 (2008), P55 (1999), P701 (1999) | H · P53 (1987), P185 | G · secuencia esquemática',
          'E · P52 (2003), P54 (2008), P55 (1999), P701 (1999) | H · P53 (1987), P185 (2015) | G · secuencia esquemática'),
    (153, 'E/H · revisión narrativa, con base preclínica (P185) | E · P701 (1999) | H · sistemas dinámicos (P186) | relación con pp. 151–152, 182–183 y 232',
          'E/H · revisión narrativa, con base preclínica (P185, 2015) | E · P701 (1999) | H · sistemas dinámicos (P186, 2024) | relación con pp. 151–152, 182–183 y 232'),
    (154, 'E · P56–P60 | I · el panel RESIDUO de las láminas representa esta carga sin unidades',
          'E · P56 (2004), P57 (2013), P58 (2005), P59 (2007), P60 (2014) | I · el panel RESIDUO de los cursos representa esta carga sin unidades'),
    (157, 'E · L14 (2015), §4.9.1 (págs. 123–125), con metaanálisis de 2008 y 2009 | E · opinión de experto, 2014 | relación con pp. 156 y 293',
          'E · L14 (2015), §4.9.1 (págs. 123–125), con metaanálisis de 2008 y 2009 | H · opinión del autor (L14, 2015) | relación con pp. 156 y 158'),
    (158, 'E · L14 (2015), tabla 14.2 (pág. 433) y §14.3 (págs. 432–433) | E · opinión de experto, 2014 | I · lista del autor, no batería validada | relación con pp. 156 y 157',
          'E · L14 (2015), tabla 14.2 (pág. 433) y §14.3 (págs. 432–433) | H · opinión del autor (L14, 2015) | I · lista del autor, no batería validada | relación con pp. 156 y 157'),
    (160, 'E · P58 (figura y tablas 2–4, texto completo) | I · la depresión incapacita tanto como la manía | relación con p. 154',
          'E · P58 (2005; figura y tablas 2–4) | I · la depresión incapacita tanto como la manía | relación con p. 154'),
    (161, 'E · L13 (2007; cohortes de 1979 a 2005) | E · opinión de expertos, 2007 | E · P702 (2002) | I · cohortes no comparables entre sí | relación con pp. 154 y 160',
          'E · L13 (2007; cohortes de 1979 a 2005) | H · opinión de expertos (L13, 2007) | E · P702 (2002) | I · cohortes no comparables entre sí | relación con pp. 154 y 160'),
    (162, 'E · P196 (prevalencia mundial), P198 (registro danés), P199 (FAST) | E · P666, P667 | E/I · P193, P194 (revisiones) | relación con pp. 40, 154 y 160',
          'E · P196 (2011), P155 (2007), P198 (2023), P199 (2020) | E · P666 (2015), P667 (2011) | E/I · P193 (2022), P194 (2018) | I · P136 (2021) | relación con pp. 40, 154, 160 y 417'),
    (162, '10–30 (P193) o 30–60 (P136, sin cita): las cifras no concuerdan y', '10–30 (P193) o 30–60 (guía RANZCP, P136): no concuerdan, y'),
    (162, 'se cotejan abajo con dos fuentes primarias.', 'abajo se comparan con dos fuentes primarias.'),
    (162, 'Cotejo del riesgo de suicidio con dos fuentes primarias (véase la p. 376)', 'Riesgo de suicidio: dos fuentes primarias frente a tres revisiones (véase la p. 417)'),
    (162, 'P136, sin cita', 'Guía RANZCP (P136)'),
    (162, 'Resultado del cotejo', 'Qué cifra se sostiene'),
    # Cap. 7 (v4.11)
    (168, 'E · P121, P122, P154, P164, P172, P173 | E · P703 (2014) | H · el estadiaje sigue siendo un constructo | relación con pp. 57 y 151',
          'F/H · P121 (2021) | E · P122 (2020), P154 (1973), P164 (2026), P172 (2015), P173 (2019) | E · P703 (2014) | H · el estadiaje sigue siendo un constructo | relación con pp. 57 y 151'),
    (169, 'E · P181 (cohorte BIOS, tablas 2–3 y modelo de rutas) | E · P704 (2016) | H · solo riesgo familiar | relación con pp. 151 y 168',
          'E · P181 (2016; cohorte BIOS, tablas 2–3 y modelo de rutas) | E · P704 (2016) | H · solo riesgo familiar | relación con pp. 151 y 168'),
    (170, 'E4 · P866 (auditoría de historias, 2010) | E4 · P867 (cohorte de 30 años, 2025) | I · estado asignado por el atlas | relación con pp. 168 y 169',
          'E · P866 (auditoría de historias, 2010) | E · P867 (cohorte de 30 años, 2025) | I · estado asignado por el atlas | relación con pp. 168 y 169'),
    (170, 'E4 · P867', 'E · P867'),
    (171, 'F/H · consenso de expertos (P182, tabla 1) | H · sin validar | continúa P121 (p. 168) y la p. 57',
          'F/H · consenso de expertos (P182, 2026, tabla 1) | H · sin validar | continúa P121 (p. 168) y la p. 57'),
    (174, 'E6 · P865 (revisión de expertos, 2017) | E2 · P893 (RS, 2024) · P894 (RS, 2015) | H · neuroprogresión | I · estado del atlas | relación con pp. 171 y 65',
          'H · P865 (revisión de expertos, 2017) | E · P893 (RS, 2024), P894 (RS, 2015) | H · neuroprogresión | I · estado del atlas | relación con pp. 171 y 65'),
    (174, 'E6 · P865', 'H · P865'),
    (175, 'E · consenso P566 (2009) | E · P565 (2013), P567 (2019) | relación con pp. 171, 78 y 168',
          'H · consenso P566 (2009) | E · P565 (2013) | E/H · P567 (2019) | relación con pp. 171, 78 y 168'),
    (175, 'E · P566', 'H · P566'),
    # Cap. 8 (v4.12)
    (179, 'Atribuida al antidepresivo en el 26–35 % de tres series de los noventa (P202, 2000) y en el 23',
          'Atribuida al antidepresivo en el 26–35 % de tres series de los noventa (P202, 2000) y en el'),
    (179, 'E (experto) · P206 (2008), págs. 763 y 771–772 | E · P38, P39, P202, P210, P212, P214, P256 | I · cada afirmación remite a la lámina que la contrasta',
          'H · P206 (2008), págs. 763 y 771–772 | E · P38 (2014), P39 (2010), P202 (2000), P210 (2000), P212 (2004), P214 (2001), P256 (2007) | I · cada afirmación remite a la lámina que la contrasta'),
    (180, 'E · P212, P211, P214–P216, P39, P206, L02 | I · definiciones y seguimientos distintos | relación con pp. 153 y 182',
          'E · P212 (2004), P211 (2006), P214–P216 (2001–2006), P39 (2010), P206 (2008), L02 (2006) | I · definiciones y seguimientos distintos | relación con pp. 153 y 182'),
    (181, 'E2 · P904 (revisión sistemática sin metaanálisis, 2026) | E6 · P905 (revisión narrativa en jóvenes, 2020) | E4 · P1491 (registro de Gales, 2025) | I · estado asignado por el atlas | relación con pp. 180 y 186',
          'E · P904 (revisión sistemática sin metaanálisis, 2026) | H · P905 (revisión narrativa en jóvenes, 2020) | E · P1491 (registro de Gales, 2025) | I · estado asignado por el atlas | relación con pp. 180 y 186'),
    (182, 'E · P37, P38, P39, P706 (2015) | F · regla de atribución N4 (p. 183) | I · no prescriptivo: riesgos descritos, no pautas',
          'E · P37 (2019), P38 (2014), P39 (2010), P706 (2015) | F · regla de atribución N4 (p. 183) | I · no prescriptivo: riesgos descritos, no pautas'),
    (186, 'E · P207, P210, P202, L02 (Kukopulos, ACID) | E · P705 (2010) | I · muestras terciarias y diseños no controlados | relación con pp. 130, 182 y 428',
          'E · P207 (1988), P210 (2000), P202 (2000), L02 (2006; Koukopoulos, ACID) | E · P705 (2010) | I · muestras terciarias y diseños no controlados | relación con pp. 130, 182 y 428'),
    (187, 'E · P256 (2007), P1337 (2007), P257 (2011), P258 (2008), P1338 (2022), P1339 (2024), P212 | E (experto) · L04 (2001), L03 (2019), P244 (2003) | H · P245 (2020) | relación con p. 182',
          'E · P256 (2007), P1337 (2007), P257 (2011), P258 (2008), P1338 (2022), P1339 (2024), P212 (2004) | H · L04 (2001), L03 (2019), P244 (2003) | H · P245 (2020) | relación con p. 182'),
    (188, 'E · P250 (2008), P251–P254, P707 (2015) | E (experto) · L01 (2007), L05 (feb. 2015), L03 (2019) | I · el diseño puede ocultar el efecto',
          'E · P250 (2008), P251–P254 (2011–2014), P707 (2015) | H · L01 (2008), L05 (feb. 2015), L03 (2019) | I · el diseño puede ocultar el efecto'),
    (189, 'F · ventana según el sistema (N1, N3) | E · P40, P41 | E · P660–P662 (2006–2013) | I · qué registra el atlas; no es una pauta de manejo',
          'F · ventana según el sistema (N1, N3) | E · P40 (2014), P41 (2016) | E · P660–P662 (2006–2013) | I · qué registra el atlas; no es una pauta de manejo'),
    (191, 'E · P45–P51 | F · atribución por cronología (p. 183) | I · no prescriptivo: fenómenos descritos para ordenar la entrevista',
          'E · P45–P51 (2001–2021) | F · atribución por cronología (p. 183) | I · no prescriptivo: fenómenos descritos para ordenar la entrevista'),
    (193, 'E · L13 (2007; ECA 1990, estudios de 1969 a 2006) | E · P657–P659 (2015–2016) | E · opinión de expertos, 2007 | I · cifras que dependen del instrumento | relación con p. 191',
          'E · L13 (2007; ECA 1990, estudios de 1969 a 2006) | E · P657–P659 (2015–2016) | H · opinión de expertos, 2007 | I · cifras que dependen del instrumento | relación con p. 191'),
    (195, 'E · L14 (2015), tablas 10.11–10.28 (págs. 261–306), estudios hasta 2013 | E · P1496 (2026) | I · media ponderada por tamaño, no metaanálisis | relación con pp. 194 y 185',
          'E · L14 (2015), tablas 10.11–10.28 (págs. 261–306), estudios hasta 2013 | E · P1496 (2026) | I · media ponderada por tamaño, no metaanálisis | relación con pp. 194 y 192'),
    (196, 'E · P188 (520 pacientes, Corea del Sur), P187 (primer tratamiento, Noruega) | E · P708 (2016) | I · asociación, no causalidad | relación con pp. 23, 107–108 y 191',
          'E · P188 (2027; 520 pacientes, Corea del Sur), P187 (2021; primer tratamiento, Noruega) | E · P708 (2016) | I · asociación, no causalidad | relación con pp. 23, 107–108 y 191'),
    (200, 'E · P67–P69, P709 (2025) | H · modelo de estrés de minorías (P67) | I · el atlas sitúa el riesgo en el contexto, no en la orientación',
          'E · P67 (2003), P68 (2008), P69 (2016), P709 (2025) | H · modelo de estrés de minorías (P67) | I · el atlas sitúa el riesgo en el contexto, no en la orientación'),
    (181, 'E2 · P904', 'E · P904'),
    (181, 'E6 · P905', 'H · P905', 2),
    (187, 'E · Ghaemi, 2010', 'H · Ghaemi, 2010'),
    (187, 'E · L03', 'H · L03'),
    (188, 'E · L01, L05, L03', 'H · L01, L05, L03'),
    (188, 'E · L03, L05', 'H · L03, L05'),
    # Cap. 9 (v4.13)
    (206, 'E · P92, P93, P710 (2019) | I · fenotipo pediátrico y definiciones | relación con pp. 39, 130 y 291',
          'E · P92 (2012), P93 (2011), P710 (2019) | I · fenotipo pediátrico y definiciones | relación con pp. 39, 130 y 291'),
    (211, 'E · P94, P711 (2026) | E · D01, D11 (exposición en mayores) | I · riñón, interacciones y polifarmacia',
          'E · P94 (2017), P711 (2026) | E · D01, D11 (exposición en mayores) | I · riñón, interacciones y polifarmacia'),
    (212, 'E · P533 (2006), P534 (2006), P529 (2001), P482 (2004), P503 (2008) | E · Blazer, cap. 68 (2002) | relación con pp. 206, 211 y 78',
          'E · P533 (2006), P534 (2006), P529 (2001), P482 (2004), P503 (2008) | H · Blazer, cap. 68 (2002) | relación con pp. 206, 211 y 78'),
    (213, 'E · P94 (2017), P533 (2006), P711 (2026) | F · D01 (R1–R2), N12 | E · Blazer (2002) | G · solo el tramo de 9 semanas tiene base',
          'E · P94 (2017), P533 (2006), P711 (2026) | F · D01 (R1–R2), N12 | H · Blazer (2002) | G · solo el tramo de 9 semanas tiene base'),
    (214, 'E · P95, P96, P109, P712 (2017) | complementa la p. 299 (valproato, carbamazepina, lamotrigina) y las pp. 189–190',
          'E · P95 (2018), P96 (2016), P109 (2023), P712 (2017) | complementa la p. 299 (valproato, carbamazepina, lamotrigina) y las pp. 189–190'),
    (215, 'E · P97, P31, P713 (2017) | E · dosieres D01–D13 (órganos diana) | G · matriz | relación con pp. 107, 291, 295 y 415',
          'E · P97 (2015), P31 (2014), P713 (2017) | E · dosieres D01–D13 (órganos diana) | G · matriz | relación con pp. 107, 216, 291 y 295'),
    (216, 'E2 · P860 (2023) · P895 (2022) · P896 (2026) | E6 · P861 (revisión clínica, 2020) | I · estado del atlas | relación con pp. 215 y 422',
          'E · P860 (2023), P895 (2022), P896 (2026) | H · P861 (revisión clínica, 2020) | I · estado del atlas | relación con pp. 215 y 422'),
    (217, 'E · revisión P574 (2008) | E · grupos de trabajo P573 (2017) y P575 (2020) | relación con pp. 206, 210 y 215',
          'H · revisión P574 (2008) | H · grupos de trabajo P573 (2017) y P575 (2020) | relación con pp. 206, 210 y 215'),
    (216, 'E2 · P860', 'E · P860'),
    (216, 'E6 · P861', 'H · P861'),
    (216, 'Parcial · k =', 'Parcial ·'),
    (216, '3', 'k\u00a0=\u00a03'),
    (217, 'E', 'H'),
]


# Cap. 16 (v4.21)
SUB += [
    ('(Kukopulos 1983, en L02)', '(Koukopoulos 1983, en L02)', 1),
    ('observación de Kukopulos que recoge la lámina de ciclación del cap. 8.', 'observación de Koukopoulos que recoge la lámina de la p.\u00a0186.', 1),
    ('Porcentajes redondeados del resumen.', 'Porcentajes redondeados del resumen publicado.', 1),
    ('Carter et al. (P32): en un metaanálisis de valores predictivos positivos de escalas de riesgo,',
     'Carter y colaboradores (P32): en un metaanálisis de valores predictivos positivos de escalas,', 1),
    ('Completa el cap. 16 (p. 419) con la dimensión temporal;', 'Completa la p.\u00a0419 con la dimensión temporal;', 1),
    ('junto a los ensayos del cap. 16.', 'junto a los ensayos de la p.\u00a0419.', 1),
    ('Siete afirmaciones de Fiorillo y cols., 2023 (P302)', 'Siete afirmaciones de Fiorillo y colaboradores, 2023 (P302)', 1),
    ('Delphi de Sampogna y cols., 2025 (P303)', 'Delphi de Sampogna y colaboradores, 2025 (P303)', 1),
    ('No asigna riesgo a ningún perfil: se evalúa en todos (matrices pp. 11–13 y láminas pp. 121–124, 126, 128 y 130–132). Los factores de P29–P31 orientan la exploración; ninguna escala predice el suicidio individual (P32).',
     'No asigna riesgo a ningún perfil y se evalúa en todos (pp. 11–13, 121–124, 126, 128 y 130–132). P29–P31 orientan la exploración; ninguna escala predice el suicidio individual (P32).', 1),
]
SUB += [
    ('red de combinaciones (P87), clozapina (P99)', 'red de combinaciones (P87, 2021), clozapina (P99, 2015)', 1),
    ('E · P27, P29–P32, P35 |', 'E · P27 (2011), P29 (2013), P30 (2015), P31 (2014), P32 (2017), P35 (2015) |', 1),
    ('E · P208, P209, P91, P142, P206 |', 'E · P208 (1994), P209 (2004), P91 (2018), P142 (2021), P206 (2008) |', 1),
    ('E · P666–P668 (2011–2019) | E · opinión de expertos, 2007', 'E · P666–P668 (2011–2019) | H · opinión de expertos, 2007', 1),
    ('no es específico del trastorno bipolar | relación con el cap. 10', 'no es específico del trastorno bipolar | relación con la p. 222', 1),
    ('E · P100 (ECA), P102 (registro intraindividual), P101 (ECA Li+plus)', 'E · P100 (ECA, 2013), P102 (registro intraindividual, 2017), P101 (ECA Li+plus, 2022)', 1),
    ('P272 (2025) | E (experto) · L05 (2015, 2016)', 'P272 (2025) | H · L05 (2015, 2016)', 1),
    ('E (experto) · P302 (revisión narrativa, 2023)', 'H · P302 (revisión narrativa, 2023)', 1),
    ('factores de riesgo (P29), mixticidad (P35), alta de urgencias (P103)', 'factores de riesgo (P29, 2013), mixticidad (P35, 2015), alta de urgencias (P103, 2018)', 1),
]


# Apéndice y barrido final (v4.22)
SUB += [
    ('E · 66 registros de PubMed leídos el 20-nov-2026 (P112–P177)', 'E · 66 registros de PubMed (P112–P177), consultados en noviembre de 2026', 1),
    ('Cada cifra del documento de origen se comparó con el resumen de PubMed; solo entran en el atlas las que el resumen respalda.',
     'Cifras repetidas en textos secundarios, cotejadas con el resumen publicado o la fuente primaria; el atlas solo usa las que tienen respaldo.', 1),
    ('episodio; el resumen no da ese dato para el litio.', 'episodio; el resumen publicado no lo da para el litio.', 1),
    ('E · P141, P149, P151, P153, P731 (2020) |', 'E · P141 (2018), P149 (2000), P151 (2000), P153 (2000), P731 (2020) |', 1),
    ('Especificador DSM; p. 7 (fila 13).', 'Especificador DSM; p. 7 y fila 13 de la matriz (pp. 11–13).', 1),
    ('Pp. 32 y 33.', 'P. 114.', 1),
    ('Pp. 24, 31 y 35.', 'Pp. 180–182.', 1),
    ('≥4 episodios en 12 meses (p. 130)', '≥\u00a04 episodios en 12 meses (p. 130)', 1),
    ('Revisiones y ensayos útiles para estudiar', 'Revisiones y metaanálisis útiles para estudiar', 1),
    ('Ghaemi y cols. (ISBD)', 'Ghaemi y colaboradores (ISBD)', 1),
    ('Parker y cols. (AREDOC)', 'Parker y colaboradores (AREDOC)', 1),
    (' y cols. · ', ' y colaboradores · ', 7),
    ('| E (experto) cuando se citan en láminas', '| H cuando se citan en láminas', 1),
    ('CG185: recomendaciones por fase; página accesible en búsqueda, apertura directa 403 en esta revisión.', 'CG185: recomendaciones por fase.', 1),
    ('CDDR íntegro descargado de una copia del documento OMS alojada en drugsandalcohol.ie;', 'CDDR (OMS, 2024; ISBN 9789240077263):', 1),
    ('Copia íntegra CDDR consultada: WHO 2024, ISBN 9789240077263 (enlace al PDF)', 'CDDR: WHO 2024, ISBN 9789240077263 (enlace a la OMS)', 1),
    ('Stahl et al. 2017', 'Stahl y colaboradores, 2017', 1),
    ('Stahl et al. argumentan', 'Stahl y colaboradores argumentan', 1),
    ('Tondo y cols., 2018 (P224)', 'Tondo y colaboradores, 2018 (P224)', 1),
    ('Metaanálisis de Scott y cols., 2022', 'Metaanálisis de Scott y colaboradores, 2022', 1),
    ('E · Fiedorowicz et al. (P14):', 'E · Fiedorowicz y colaboradores (P14):', 1),
    ('E · Angst et al. (P18):', 'E · Angst y colaboradores (P18):', 1),
    ('533 frente a 1417', '533 frente a 1.417', 1),
]


# Bibliografía (v4.23): CANMAT/ISBD 2023 = resumen y actualización de la evidencia de 2023 (P201) sobre la guía de 2018 (P91)
SUB += [
    ('CANMAT/ISBD 2023 por fase y presencia en NICE CG185', 'CANMAT/ISBD (actualización de 2023, P201) por fase y presencia en NICE CG185', 1),
    ('F/I · CANMAT/ISBD 2023 según los dosieres (edición completa 2018: P91)', 'F/I · CANMAT/ISBD 2023 (P201) según los dosieres (edición de 2018: P91)', 2),
]


# Cipriani 2011 (P83) y Katz 2022 (P101): cotejados con los originales
SUB += [
    ('Todos los antimaníacos estudiados superan al placebo, pero la magnitud varía;',
     'En la red de 2011, diez de los trece fármacos estudiados superan al placebo, con magnitud variable;', 1),
    ('P101: 519 veteranos tras un evento reciente; detenido por futilidad.',
     'P101: 519 veteranos tras conducta suicida o ingreso para evitarla en los seis meses previos; futilidad.', 1),
    ('(ocre: confusión por indicación no excluible). Gris: intervalo que incluye 1.',
     '(ocre: confusión por indicación no excluible). Gris: intervalo que incluye 1. P101: 73 de los 127 primeros eventos fueron ingresos para evitar el suicidio.', 1),
]

# Koukopoulos 2007 (P176): cotejado con el texto completo; 35 de las 346 se excluyeron por abuso de alcohol o drogas
SUB += [
    ('En la serie romana, de 346 depresiones mixtas, 173 comenzaron en asociación con antidepresivos.',
     'En la serie romana (P176, 2007), 173 de 311 depresiones mixtas (56 %) se asociaron a un fármaco,', 1),
    ('Los autores describen empeoramiento de la agitación y del insomnio con antidepresivos y proponen',
     'casi siempre un antidepresivo. Los autores describen más agitación e insomnio con él y proponen', 1),
]


KEYMAP = {'P262': 'P07', 'P549': 'P15', 'P676': 'P16', 'P892': 'P13', 'P602': 'P563', 'P619': 'P564', 'P620': 'P243'}


def _texts(items):
    return [x for x in items if x['k'] == 'text']


def _top(x):
    if x['k'] == 'text':
        return H - x['y']
    bb = bbox(x.get('ops') or [])
    return None if bb is None else H - bb[3]


def _regen(pages, log):
    import importlib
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
        mod, _, f = fn.rpartition('.')
        new = [x for x in getattr(importlib.import_module(mod or 'pages31'), f)() if inband(x)]
        old = [x for x in pages[n] if inband(x)]
        assert new and old, ('pages102 REGEN vacía', title)
        keep = [x for x in pages[n] if not inband(x)]
        pages[n][:] = keep[:1] + new + keep[1:]
        log.append((n, 'REGEN %s: %d elementos' % (title, len(old)), '%d elementos' % len(new)))


# v4.24 · láminas insertadas después de fijar estas correcciones. Las correcciones están escritas sobre la paginación final
# de la v4.23; NEWPG (páginas finales de las láminas añadidas desde entonces, en orden) desplaza los números de página del
# atlas que contienen y las páginas de SUBP. Si el texto viejo solo se encuentra sin desplazar, la cifra era de un libro.
NEWPG = []
_PREF = __import__('re').compile(r'\b(pp?\.\s)(\d+(?:[–-]\d+)?(?:(?:, | y | e )\d+(?:[–-]\d+)?)*)')


def fpg(p):
    for q in NEWPG:
        if q <= p:
            p += 1
    return p


def _remap(t, lead=False, split=''):
    import re
    if not NEWPG or not isinstance(t, str):
        return t

    def _tok(m):
        if m.group(2) is None:
            return str(fpg(int(m.group(0))))
        a, b = int(m.group(1)), int(m.group(2))
        fa, fb = fpg(a), fpg(b)
        if split and b == a + 1 and fb > fa + 1:   # dos páginas contiguas separadas ahora por una lámina nueva
            return '%d%s%d' % (fa, split, fb)
        return '%d–%d' % (fa, fb)
    num = lambda g: re.sub(r'(\d+)(?:–(\d+))?', _tok, g)
    t = _PREF.sub(lambda m: m.group(1) + num(m.group(2)), t)
    if lead:   # número partido al final de la línea anterior («pp.» / «133–183).»)
        t = re.sub(r'^\d+(?:[–-]\d+)?(?=[).,;\s]|$)', lambda m: num(m.group(0)), t)
    return t


def _pick(old, new, count):
    """Devuelve (viejo, nuevo) en la paginación actual: prueba el texto desplazado y, si no aparece, el original."""
    for split in ('', ', ', ' y '):
        for lead in (False, True):
            ro = _remap(old, lead, split)
            if ro != old and count(ro):
                return ro, _remap(new, lead, split)
    # el texto viejo no estaba desplazado: sus cifras son de un libro o literales; las que el nuevo repite se conservan
    keep = set(m.group(0) for m in _PREF.finditer(old))
    return old, _PREF.sub(lambda m: m.group(0) if m.group(0) in keep else _remap(m.group(0)), new)


def apply(pages, log):
    import os
    if os.environ.get('P102_DUMP'):
        with open(os.environ['P102_DUMP'], 'w') as f:
            for n in sorted(pages):
                for x in _texts(pages[n]):
                    f.write('%d\t%.1f\t%.1f\t%s\t%.1f\t%s\n' % (n, x['x'], H - x['y'], x['font'], x['size'], x['text']))
    _regen(pages, log)
    for old, new, want in SUB:
        old, new = _pick(old, new, lambda o: sum(1 for items in pages.values() for x in _texts(items) if o in x['text']) == want)
        hits = [(n, x) for n, items in pages.items() for x in _texts(items) if old in x['text']]
        assert len(hits) == want, ('pages102 SUB', old[:70], len(hits))
        for n, x in hits:
            t = x['text'].replace(old, new)
            log.append((n, x['text'], t))
            x['text'] = t
    for old, new, want in SUBC:
        old, new = _pick(old, new, lambda o: sum(1 for items in pages.values() for x in _texts(items) if x['text'] == o) == want)
        hits = [(n, x) for n, items in pages.items() for x in _texts(items) if x['text'] == old]
        assert len(hits) == want, ('pages102 SUBC', old, len(hits))
        for n, x in hits:
            c = x['x'] + sw(old, x['font'], x['size']) / 2
            x['text'] = new
            x['x'] = c - sw(new, x['font'], x['size']) / 2
            log.append((n, old, new))
    for entry in SUBP:
        pg, old, new = entry[:3]
        want = entry[3] if len(entry) > 3 else 1
        pg = fpg(pg)
        old, new = _pick(old, new, lambda o: sum(1 for x in _texts(pages[pg]) if x['text'] == o) == want)
        hits = [x for x in _texts(pages[pg]) if x['text'] == old]
        assert len(hits) == want, ('pages102 SUBP', pg, old, len(hits))
        for x in hits:
            x['text'] = new
        log.append((pg, old, new))
    for entry in PARA:
        olds, new, maxl = entry[:3]
        up = entry[3] if len(entry) > 3 else 0.0
        if NEWPG:
            alltx = set(x['text'] for items in pages.values() for x in _texts(items))
            fixed = []
            for o in olds:
                c = [v for v in (_remap(o), _remap(o, True)) if v != o and v in alltx]
                fixed.append(c[0] if c else o)
            olds = fixed
            new = _remap(new).replace('(p. @', '(p. ')   # «p. @N»: página final, sin desplazar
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
    # Bibliografía (v4.23): claves duplicadas (mismo PMID) unificadas en la clave más antigua
    import re as _re
    for old, new in KEYMAP.items():
        pat = _re.compile(r'\b%s\b' % old)
        for n, items in pages.items():
            for x in _texts(items):
                if pat.search(x['text']):
                    t = pat.sub(new, x['text'])
                    log.append((n, x['text'], t))
                    x['text'] = t


# Cap. 10 (v4.14) · biología y marcadores; flechas que Roboto no imprime (pp. 113, 231, 282)
SUB += [
    ('12 semanas, 1→2 mg.', '12 semanas, de 1 a 2 mg.', 1),
    ('1710 bipolares y 2594 controles', '1.710 bipolares y 2.594 controles', 1),
    ('En 2586 pacientes de ConLiGen', 'En 2.586 pacientes de ConLiGen', 1),
    ('amplía la lámina de microbiota del cap. 10.', 'amplía la lámina de microbiota (p. 229).', 1),
]
SUBP += [
    (282, 'favorece a la lamotrigina ←   DME   → favorece al comparador',
          'favorece a la lamotrigina  ·  DME  ·  favorece al comparador'),
    (231, 'relaciones causales imagen→bipolar y bipolar→imagen por',
          'relaciones causales imagen-bipolar en ambos sentidos'),
    (231, 'aleatorización mendeliana', 'por aleatorización mendeliana'),
    (228, 'continua. Enlaza con la lámina de bipolaridad y trastorno límite:',
          'continua. Enlaza con la frontera bipolar II-límite (p. 109):'),
    (226, 'Muestra única y pequeña; sin validación externa en el resumen.',
          'Muestra única y pequeña; no se informa validación externa.'),
    (226, 'El resumen publica d = −0,260 para unos ventrículos descritos como agrandados; se representa el valor absoluto. Sin',
          'Se publicó d = −0,260 para unos ventrículos descritos como agrandados; se representa el valor absoluto. Sin'),
    (230, 'y cols., 2019).', 'y colaboradores, 2019).'),
    (224, 'E4 · P852 (asociación genómica, 53.555 casos y 54.065 controles, 2018) | I · estado asignado por el atlas | relación con pp. 223 y 48',
          'E · P852 (asociación genómica, 53.555 casos y 54.065 controles, 2018) | I · estado asignado por el atlas | relación con pp. 223 y 48'),
    (224, 'E4 · P852 | I', 'E · P852 | I', 2),
    (221, 'E · P104 (familias), P105 (SNP), P106 (GWAS), P714 (gemelos, 2019) | I · la heredabilidad no es un riesgo individual',
          'E · P104 (familias, 2015), P105 (SNP, 2013), P106 (GWAS, 2021), P714 (gemelos, 2019) | I · la heredabilidad no es un riesgo individual'),
    (223, 'E · Cross-Disorder Group del PGC (P105) | G · mapa de calor | I · relación con HiTOP y factor p (p. 56)',
          'E · Cross-Disorder Group del PGC (P105, 2013) | G · mapa de calor | I · relación con HiTOP y factor p (p. 56)'),
    (225, 'E · P183 (158.036 casos, 2,8 millones de controles) | G · panel inferior medido sobre la figura 2, precisión de 0,01, sin errores típicos | relación con pp. 221, 223, 226 y 232',
          'E · P183 (2025; 158.036 casos, 2,8 millones de controles) | G · panel inferior medido sobre la figura 2, precisión de 0,01, sin errores típicos | relación con pp. 221, 223, 226 y 232'),
    (226, 'E · P112–P115, P159, P164–P170 | E · P716 (2016) | H · ningún hallazgo es prueba diagnóstica individual | relación con pp. 221, 223 y 232',
          'E · P112–P115 (2021–2025), P159 (2026), P164–P170 (2014–2026) | E · P716 (2016) | H · ningún hallazgo es prueba diagnóstica individual | relación con pp. 221, 223 y 232'),
    (229, 'E · P205 (109 pacientes y 40 controles, transversal) | H · rutas neuroactivas | I · asociación, no causalidad | relación con pp. 225–226 y 232',
          'E · P205 (2022; 109 pacientes y 40 controles, transversal) | H · rutas neuroactivas | I · asociación, no causalidad | relación con pp. 225–226 y 232'),
    (232, 'E · ConLiGen (P107), actigrafía (P108) | E · P663–P665 (2002–2018) | G · ideograma y actograma esquemáticos | H · uso clínico no establecido',
          'E · ConLiGen (P107, 2016), actigrafía (P108, 2017) | E · P663–P665 (2002–2018) | G · ideograma y actograma esquemáticos | H · uso clínico no establecido'),
]
PARA += [
    (['Feng y cols. (P546): cohorte china de 3.920 bipolares, estadísticos del PGC',
      '(16.915) y neuroimagen de CHIMGEN (7.058), en población de Asia oriental.'],
     'Feng y colaboradores (P546): cohorte china de 3.920 bipolares, estadísticos del PGC (16.915) y neuroimagen de '
     'CHIMGEN (7.058), en población de Asia oriental.', 3),
    (['Halaris y cols. (P545): depresión bipolar resistente tratada con escitalopram',
      'más celecoxib o placebo. Análisis de dos polimorfismos del gen de la PCR', '(rs3093059 y rs3093077).'],
     'Halaris y colaboradores (P545): depresión bipolar resistente tratada con escitalopram más celecoxib o placebo. '
     'Análisis de dos polimorfismos del gen de la PCR (rs3093059 y rs3093077).', 4),
    (['Scheffer y cols. (P543, teoría; P186, aplicaciones): el estado sano tiene una',
      'cuenca de atracción que representa su resiliencia; los trastornos serían',
      'atractores alternativos en los que el sistema puede quedar atrapado.'],
     'Scheffer y colaboradores (P543, teoría; P186, aplicaciones): el estado sano tiene una cuenca de atracción que '
     'representa su resiliencia; los trastornos serían atractores alternativos en los que el sistema puede quedar atrapado.', 4),
]


# Cap. 11 (v4.15) · leer la evidencia y las guías
SUB += [
    ('41 ECA, 3119 adultos', '41 ECA, 3.119 adultos', 1),
    ('3812 pacientes con placebo y 6988 con fármaco.', '3.812 pacientes con placebo y 6.988 con fármaco.', 1),
    ('Park y cols. (2024)', 'Park y colaboradores (2024)', 1),
    ('Las filas de 2001, 2007, 2017, 2019 y 2022', 'Las filas de 2001, 2008, 2017, 2019 y 2022', 1),
    ('Serie WFSBP (Grunze y cols.), 2002–2018', 'Serie WFSBP (Grunze y colaboradores), 2002–2018', 1),
    ('(Fountoulakis y cols., 2017)', '(Fountoulakis y colaboradores, 2017)', 1),
    ('Sexo y edad (Shulman y cols., cap. 5', 'Sexo y edad (Shulman y colaboradores, cap. 5', 1),
    ('(lámina 17, p. 280)', '(Curso 17, p. 280)', 2),
    ('y la farmacología (caps. 11–13)', 'y las guías y la farmacología (caps. 11–14)', 1),
]
SUBP += [
    (240, 'E3 · P897 (1997), P899 (2020) | E4 · P900 (2024, muestreo de conveniencia) | E6 · P898 (revisión narrativa, 2016) | I · estado asignado por el atlas | relación con pp. 239 y 63',
          'E · P897 (1997), P899 (2020), P900 (2024, muestreo de conveniencia) | H · P898 (revisión narrativa, 2016) | I · estado asignado por el atlas | relación con pp. 239 y 63'),
    (240, 'E3 · P897', 'E · P897'),
    (240, 'E3 · P899', 'E · P899'),
    (241, 'E6 · P901 (Personal View, 2016), P902 (respuesta del grupo de la guía, 2016) | E2 · P903 (metaanálisis en red, 2017), P1492 (revisión de metaanálisis, 2022), P1493 (metaanálisis, 2016) | I · estado asignado por el atlas | relación con pp. 238, 239 y 240',
          'H · P901 (Personal View, 2016), P902 (respuesta del grupo de la guía, 2016) | E · P903 (metaanálisis en red, 2017), P1492 (revisión de metaanálisis, 2022), P1493 (metaanálisis, 2016) | I · estado asignado por el atlas | relación con pp. 238, 239 y 240'),
    (241, 'E2 · P903', 'E · P903', 2),
    (243, 'E2 · P853 (revisión sistemática del grupo de trabajo de la ISBD, 2019) | I · estado asignado por el atlas | relación con p. 242',
          'E · P853 (revisión sistemática del grupo de trabajo de la ISBD, 2019) | I · estado asignado por el atlas | relación con p. 242'),
    (243, 'E2 · P853 | I', 'E · P853 | I'),
    (243, 'y no en este resumen (I).', 'y no en esta lámina (I).'),
    (246, 'I · regla editorial del atlas (plan, sección 6) | E · P86, P348, P349, P324–P327, L03, L13, L14 | F · P91, P300, N7 | relación con pp. 245, 339 y 307',
          'I · regla editorial del atlas, descrita en esta lámina | E · P86, P348, P349, P324–P327, L03, L13, L14 | F · P91, P300, N7 | relación con pp. 245, 339 y 307'),
    (247, 'E (experto) · L04, L01, L05, L03, P246 | E · P279 (2002) | I · P248 (2024) | relación con pp. 236, 244, 249 y 254',
          'H · L04 (2001), L01 (2008), L05 (2017), L03 (2019), P246 (2022) | E · P279 (2002) | I · P248 (2024) | relación con pp. 236, 244, 249 y 254'),
    (248, 'E (experto) · L17 (2016), caps. 7, 8, 10 y 12 | E · P417 (2013) | I · extrapolación desde el bipolar I y II y desde la depresión unipolar',
          'H · L17 (2016), caps. 7, 8, 10 y 12 | H · P417 (consenso de la ISBD, 2013) | I · extrapolación desde el bipolar I y II y desde la depresión unipolar'),
    (250, 'E · L14 (2015), tabla 18.1 (pág. 645) y §18.2–18.4 (págs. 644–653) | E · opinión de experto, 2014 | I · ediciones citadas por el libro | relación con pp. 251, 254 y 255',
          'E · L14 (2015), tabla 18.1 (pág. 645) y §18.2–18.4 (págs. 644–653) | H · opinión de experto, 2014 | I · ediciones citadas por el libro | relación con pp. 251, 254 y 255'),
    (251, 'El resumen (pág. 651) dice que las tres guías ponen olanzapina,',
          'La síntesis (pág. 651) dice que las tres guías ponen olanzapina,'),
    (252, 'también menos en rigor. El resumen no da la puntuación de cada guía.', 'también menos en rigor.'),
    (254, 'F/I · CANMAT/ISBD 2023 y NICE CG185 según los dosieres D01–D13 (edición completa 2018: P91) | G · mapa de calor',
          'F/I · CANMAT/ISBD 2023 (P201) y NICE CG185 (2014) según los dosieres D01–D13 (edición de 2018: P91) | G · mapa de calor'),
    (255, 'F · P91 (tablas 14 y 17, iconos leídos de la imagen a 400 ppp) | I · orden, no algoritmo | relación con pp. 254, 268 y 274',
          'F · P91 (2018; tablas 14 y 17) | I · orden, no algoritmo | relación con pp. 254, 268 y 274'),
    (256, 'F · P91, P142, P201 | I · resumen literal de listas; el orden dentro de cada celda es el de la guía | relación con pp. 84, 206, 211 y 254',
          'F · P91 (2018), P142 (2021), P201 (2023) | I · resumen literal de listas; el orden dentro de cada celda es el de la guía | relación con pp. 84, 206, 211 y 254'),
    (256, 'Límites del resumen', 'Límites de la tabla'),
    (257, 'F · P300 (BAP, 3.ª ed. revisada, 2016, GRADE) frente a NICE CG185 (2014) | E · seminario P301 (2016) | relación con p. 254',
          'F · P300 (BAP, 3.ª ed. revisada, 2016, GRADE) frente a NICE CG185 (2014) | H · seminario P301 (2016) | relación con p. 254'),
    (257, 'E · P301', 'H · P301'),
    (257, 'actualización de 2023 están en la lámina de jerarquías. Las', 'actualización de 2023 están en la p. 255. Las'),
    (258, 'F · P136 (texto completo; figuras 27, 28, 30 y 32 leídas como imagen) | H · consenso, sin grados en los algoritmos | relación con p. 254',
          'F · P136 (2020; figuras 27, 28, 30 y 32) | H · consenso, sin grados en los algoritmos | relación con p. 254'),
    (258, 'I · P142 · p. 254', 'I · P91, P142 · p. 255'),
    (258, 'primera línea de la depresión bipolar I (p. 254); la RANZCP los ordena',
          'primera línea de la depresión bipolar I (p. 255); la RANZCP los ordena'),
]
PARA += [
    (['Respuesta antidepresiva rápida del 43,9 % en ocho series de casos, del 59,3',
      '% en 11 estudios no controlados y del 59,4 % en un ensayo aleatorizado.'],
     'Respuesta antidepresiva rápida: 43,9 % en ocho series de casos, 59,3 % en 11 estudios no controlados '
     'y 59,4 % en un ensayo aleatorizado.', 2),
    (['La afinidad in vitro no predice la ocupación cerebral, que depende de la exposición, la',
      'fracción libre y el momento de la medida. En la PET de asenapina la ocupación D2 cae del 79',
      '% a las 3–4 h al 38 % a las 15 h [D11 · P2]; la de quetiapina IR pasa del 50 % en el pico al 7 %',
      'en el valle [D05 · P3], y la de ziprasidona, del 65,6 % a las 5 h al 2 % a las 23 h [D12 · P2].',
      'Ninguna de esas cifras define un umbral de eficacia en manía.'],
     'La afinidad in vitro no predice la ocupación cerebral, que depende de la exposición, la fracción libre y el momento de '
     'la medida. En la PET de asenapina la ocupación D2 cae del 79 % a las 3–4 h al 38 % a las 15 h [D11 · P2]; '
     'la de quetiapina IR pasa del 50 % en el pico al 7 % en el valle [D05 · P3], y la de ziprasidona, del 65,6 % a '
     'las 5 h al 2 % a las 23 h [D12 · P2]. Ninguna de esas cifras define un umbral de eficacia en manía.', 5),
    (['La estimación citada por la WPA atribuía a los costes directos el 17 % del total. En 2015 la asistencia sanitaria directa supone el 21',
      '% del coste en exceso, y el cuidado y el desempleo pesan más. Las dos cifras no son equivalentes: aquí se mide el exceso frente a',
      'personas sin trastorno bipolar.'],
     'La estimación citada por la WPA atribuía a los costes directos el 17 % del total. En 2015 la asistencia sanitaria directa '
     'supone el 21 % del coste en exceso, y el cuidado y el desempleo pesan más. Las dos cifras no son equivalentes: aquí se mide '
     'el exceso frente a personas sin trastorno bipolar.', 3),
    (['A los seis meses de una manía, solo el 43 % trabajaba y el 21 % funcionaba al nivel esperado (Dion y cols., citado',
      'en la misma página).'],
     'A los seis meses de una manía, solo el 43 % trabajaba y el 21 % funcionaba al nivel esperado (Dion y colaboradores, '
     'citado en la misma página).', 2),
]

# Cap. 12 (v4.16) · eficacia por fase
SUB += [
    ('red de Cipriani (P83) y ensayos', 'red de Cipriani (P83, 2011) y ensayos', 1),
    ('y NNT de P85 |', 'y NNT de P85 (2021) |', 1),
    ('E · redes P84–P86 y ensayos', 'E · redes P84 (2023), P85 (2021) y P86 (2020) y ensayos', 1),
    ('E · red de Kishi (P87), Severus (P88) y ensayos', 'E · red de Kishi (P87, 2021), Severus (P88, 2014) y ensayos', 1),
    ('E · Popovic et al. (P89) | E · validación naturalista negativa (P90)',
     'E · Popovic y colaboradores (P89, 2012) | E · validación naturalista negativa (P90, 2021)', 1),
    ('D11 y P88 |', 'D11 y P88 (2014) |', 1),
    ('G · respuestas leídas del gráfico', 'G · respuestas aproximadas, medidas sobre la figura', 1),
    ('E · experto, 2007; P725 (2016)', 'H · experto, 2007 | E · P725 (2016)', 1),
    ('E · opinión P486', 'H · opinión P486', 1),
    ('mania aguda', 'manía aguda', 1),
    ('Sin datos en monoterapia sin ningún dato en la tabla original, omitidos aquí:',
     'Fármacos sin ningún dato en la tabla original, omitidos aquí:', 1),
    ('mEq/l', 'mEq/L', 1),
    ('8331 adultos', '8.331 adultos', 1),
    ('6142 pacientes', '6.142 pacientes', 1),
    ('benzodiacepina. 5089', 'benzodiacepina. 5.089', 1),
]
SUBP += [
    (273, '5-HT1A. Es el orden que el resumen de P322 da', '5-HT1A. Es el orden que P322 presentó'),
]
PARA += [
    (['La tabla es de 2007 y no recoge ensayos posteriores. Las cifras',
      'de eficacia por polo y los NNT de los dosieres están en p. 274 y',
      '99; aquí solo se ve cuántos ensayos y cuántos pacientes',
      'sostienen cada afirmación. Opinión de expertos, no',
      'recomendación de tratamiento.'],
     'La tabla es de 2007 y no recoge ensayos posteriores. Las cifras de eficacia por polo y los NNT de los dosieres '
     'están en las pp. 274 y 278; aquí solo se ve cuántos ensayos y cuántos pacientes sostienen cada afirmación. '
     'Opinión de expertos, no recomendación de tratamiento.', 5),
    (['72 ensayos doble ciego, 23 fármacos y 16.442 pacientes; duración media 3,96 semanas (Kishi y',
      'cols., 2022). Superaron al placebo en la tasa de respuesta:'],
     '72 ensayos doble ciego, 23 fármacos y 16.442 pacientes; duración media 3,96 semanas (Kishi y colaboradores, '
     '2022). Superaron al placebo en la tasa de respuesta:', 2),
    (['Red bayesiana de 16 ensayos con 7.234 pacientes (Li y cols., 2024). Respuesta: mejora de al menos',
      'el 50 % en la MADRS; remisión: MADRS de 12 o menos (o de 10 o menos).'],
     'Red bayesiana de 16 ensayos con 7.234 pacientes (Li y colaboradores, 2024). Respuesta: mejora de al menos '
     'el 50 % en la MADRS; remisión: MADRS de 12 o menos (o de 10 o menos).', 2),
]

# Cap. 13 (v4.17) · exposición y seguridad
SUB += [
    ('E6 · P856 (comentario «Insights», 2022) | H · modelo neurobiológico del autor',
     'H · P856 (comentario «Insights», 2022), modelo neurobiológico del autor', 1),
    ('F · P91 (tabla 24 y sección 8.3)', 'F · P91 (2018; tabla 24 y sección 8.3)', 1),
    ('P251, P265 (2019)', 'P251 (2014), P265 (2019)', 1),
    ('E (experto) · L03 (2019)', 'H · experto, L03 (2019)', 1),
    ('E · red de Kadakia (P85)', 'E · red de Kadakia (P85, 2021)', 1),
    ('Resumen indexado (P255, 2003):', 'En el ensayo (P255, 2003):', 1),
    ('(afiliaciones en PubMed)', '(según las afiliaciones del artículo)', 1),
    ('(lámina de duración del ensayo, cap. 8)', '(p. 188)', 1),
    ('6221 pacientes', '6.221 pacientes', 2),
    ('6983 pacientes', '6.983 pacientes', 1),
    ('18 060 personas', '18.060 personas', 1),
    ('3340 participantes', '3.340 participantes', 2),
    ('(p=0,805)', '(p = 0,805)', 1),
    ('pos hoc', 'post hoc', 5),
]
SUBP += [
    (287, 'E6 · P856', 'H · P856'),
    (288, 'Asenapina 15 h a 3–4 h', 'Asenapina, a 15 h y a 3–4 h'),
    (288, 'Ziprasidona 23 h a 5 h', 'Ziprasidona, a 23 h y a 5 h'),
    (288, 'Quetiapina valle a pico', 'Quetiapina, valle y pico'),
    (288, 'Carbamazepina (inducida a única)', 'Carbamazepina (repetida y única)'),
    (288, 'Lamotrigina (inductores a VPA)', 'Lamotrigina (con inductores y con VPA)'),
    (288, 'Cariprazina total a DDCAR', 'Cariprazina total y DDCAR'),
    (288, 'Fluoxetina a norfluoxetina', 'Fluoxetina y norfluoxetina'),
    (296, '4,09 · NNH 17', '4,09 · NND 17'),
    (296, '3,13 · NNH 11', '3,13 · NND 11'),
    (296, '2,17 · NNH 20', '2,17 · NND 20'),
    (296, 'Revisión sistemática de De Hert y cols. (búsqueda 1966–marzo de 2012): 56 ensayos con',
          'Revisión sistemática de De Hert y colaboradores (búsqueda 1966–marzo de 2012): 56 ensayos con'),
    (296, '21 691 pacientes, 49 en esquizofrenia (19 299) y 7 en trastorno bipolar (2392); el 64,3 %',
          '21.691 pacientes, 49 en esquizofrenia (19.299) y 7 en trastorno bipolar (2.392); el 64,3 %'),
    (297, 'Van Putten 1975 · 20–30', 'Van Putten 1975'),
]
PARA += [
    (['Lamotrigina: erupción no grave en torno al 10 %, grave en 0,3–1 % y',
      'en torno al 0,02 % con titulación lenta. Litio: poliuria hasta en el 70',
      '% del uso crónico y diabetes insípida nefrogénica en el 20–40 %.'],
     'Lamotrigina: erupción no grave en torno al 10 %, grave en 0,3–1 % y en torno al 0,02 % con titulación lenta. '
     'Litio: poliuria hasta en el 70 % del uso crónico y diabetes insípida nefrogénica en el 20–40 %.', 3),
    (['Sedación en el 30–50 % con antipsicóticos atípicos frente al 8–13',
      '% con placebo. El aumento de peso explica hasta el 60 % del',
      'abandono relacionado con el tratamiento; clozapina y olanzapina',
      'encabezan el riesgo metabólico.'],
     'Sedación en el 30–50 % con antipsicóticos atípicos frente al 8–13 % con placebo. El aumento de peso explica hasta '
     'el 60 % del abandono relacionado con el tratamiento; clozapina y olanzapina encabezan el riesgo metabólico.', 4),
    (['El 37 % de los mayores de 70 años tiene un filtrado glomerular <',
      '60. Casi el 60 % de los mayores en mantenimiento con litio',
      'presenta alteraciones del ECG. Monitorización detallada en la p.',
      '291.'],
     'El 37 % de los mayores de 70 años tiene un filtrado glomerular < 60. Casi el 60 % de los mayores en mantenimiento '
     'con litio presenta alteraciones del ECG. Monitorización detallada en la p. 291.', 4),
    (['Respuesta 56,1 % frente a 30,4 %; SMD 0,41 frente a placebo (P84); manía emergente 6,4 % frente a 6,7',
      '%.'],
     'Respuesta 56,1 % frente a 30,4 %; DME 0,41 frente a placebo (P84); manía emergente 6,4 % frente a 6,7 %.', 2),
]
SUB += [('Mayor SMD de la red', 'Mayor DME de la red', 1)]

PARA += [
    # v4.27 · cotejo del cap. 2 con los originales: P157
    (['1.130 pacientes tratados, 16,7 años de riesgo: los episodios',
      'depresivos fueron mucho más largos que los maníacos en todos',
      'los subtipos, salvo el psicótico. La depresión explica la mayor',
      'parte del tiempo enfermo y de la carga.'],
     '1.130 pacientes, 16,7 años de riesgo: el episodio depresivo duró más que el maníaco en todos los subtipos (5,2 frente a 3,5 '
     'meses); solo en el psicótico la manía ocupó algo más tiempo que la depresión (21,6 frente a 20,8 %).', 4),
    (['En 322 pacientes con TDM y 516 bipolares, el afecto deprimido',
      'fue el nodo central y la estructura de la red no difirió. En otra',
      'cohorte de 143, la red bipolar estuvo guiada por la',
      'neurocognición. Asociación, no causalidad.'],
     'En 322 pacientes con TDM y 516 bipolares, el afecto deprimido fue el nodo central y la estructura de la red no difirió. En otra '
     'cohorte de 143 (56 con bipolar I), la red bipolar estuvo guiada por la neurocognición. Asociación, no causalidad.', 4),
    (['Revisión de estado del arte: el bipolar II se',
      'confunde a menudo con la depresión mayor y',
      'se solapa con el trastorno límite; su tasa de',
      'suicidio consumado es al menos equivalente',
      'a la del bipolar I.'],
     'Revisión de estado del arte: el bipolar II se confunde a menudo con la depresión mayor y se solapa con el trastorno límite; '
     'su tasa de suicidio consumado es al menos equivalente a la del bipolar I (P118, 2025).', 5),
    (['Hace visible que la «bipolaridad» puede anclarse en un temperamento, en una exposición o en una',
      'enfermedad cerebral, y no solo en episodios espontáneos. Bipolar 0 (esquizofrenia) es una extensión',
      'del propio autor; el esquema de Akiskal suele empezar en ½.'],
     'Hace visible que la «bipolaridad» puede anclarse en un temperamento, en una exposición o en una enfermedad cerebral, y no '
     'solo en episodios espontáneos. P206 atribuye toda la escalera a Akiskal y colaboradores, cuyo esquema suele empezar en ½.', 3),
]

# v5.28 · textos de práctica clínica con su fuente
SUB += [('I · Lectura clínica', 'E · Para la consulta', 1)]
PARA += [
    (['En la práctica, la infección por VIH y el consumo de sustancias comparten a menudo el mismo escenario clínico, el del chemsex (p. 482), y en esa encrucijada conviene explorar a la vez la causa',
      'médica, la tóxica y la afectiva primaria.'],
     'La infección por VIH y el consumo de sustancias comparten a menudo el mismo escenario clínico, el del chemsex (p. @482): los '
     'hombres con VIH participaron en él con más frecuencia que los VIH negativos (P48).', 2),
    (['La elección del estabilizador en una persona con capacidad de gestación se documenta desde el inicio: método anticonceptivo, interacciones con anticonceptivos hormonales (carbamazepina,',
      'lamotrigina), plan ante un embarazo y alternativas valoradas.'],
     'CANMAT/ISBD incluye el consejo anticonceptivo en el plan de tratamiento, recuerda que carbamazepina y lamotrigina interactúan '
     'con los anticonceptivos orales y sitúa el consejo preconcepcional al menos tres meses antes de un embarazo (P91).', 2),
    (['El riesgo suicida es una capa transversal (p. 823): se reevalúa en cada lámina y cada cambio de fase. El plan de seguridad y el seguimiento activo tras el alta tienen apoyo empírico propio y no',
      'dependen del fármaco elegido.'],
     'CANMAT/ISBD pide valorar el riesgo suicida en todas las visitas y animar a quien lo tenga a escribir un plan de seguridad '
     '(P91). El plan y el seguimiento tras el alta de urgencias tienen apoyo empírico propio (P103, P1475).', 2),
    (['La polaridad predominante (p. 289) y el episodio índice orientan la elección preventiva; Severus',
      'mostró, además, que el litio supera a los anticonvulsivos en la prevención de la manía (RR 0,66',
      '[0,44–1,00]) sin diferencias en la depresiva (P88). Las pautas combinadas se leen aparte.'],
     'CANMAT/ISBD pide considerar la polaridad predominante (p. @289) y la del último episodio al elegir (P91). Severus mostró que el '
     'litio supera a los anticonvulsivos en la prevención de la manía (RR 0,66 [0,44–1,00]), sin diferencias en la depresiva '
     '(P88). Las pautas combinadas se leen aparte.', 4),
]
