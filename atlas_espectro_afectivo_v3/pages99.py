"""Atlas v4.2 · ocho láminas sobre el mundo vivido del espectro (cap. 1, tras los temperamentos): tiempo vivido en la manía según
Minkowski y Binswanger, entrevistas y cronometría, cuerpo y temple, el otro y el yo, typus melancholicus, estados mixtos y matriz de
estatuto (P909–P922, L18–L25).

Fuentes leídas en texto completo el 5-dic-2026: P909 (con las páginas de L18–L20 que da), los capítulos de Fuchs, Raballo y Pelizza y
Doerr-Zegers del Oxford Handbook of Phenomenological Psychopathology (2019; L22–L24) y Fernandez 2014 (L25). Los demás trabajos, por su
resumen en PubMed. El estado lo asigna el atlas (I). No prescriptivo.

  cap. 1 · fenminkow  Tiempo vivido en la manía (I): Minkowski y sus tres hipótesis
  cap. 1 · fenbinsw   Tiempo vivido en la manía (II): los dos modelos de Binswanger
  cap. 1 · fenclock   Tiempo vivido en la manía (III): entrevistas, cronometría y contrapunto depresivo
  cap. 1 · fenbody    Cuerpo, temple y mundo en la manía
  cap. 1 · fenother   El otro, el yo y el delirio
  cap. 1 · fentypus   Typus melancholicus: de Tellenbach a los criterios operativos
  cap. 1 · fenmixed   Estados mixtos y transiciones en la tradición fenomenológica
  cap. 1 · fenmatrix  Matriz de estatuto del mundo vivido del espectro
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ------------------------------------------------------------------ Minkowski
def fenminkow(n, part):
    _sync()
    return _lamina(
        n, part, 'Tiempo vivido en la manía (I): Minkowski y sus tres hipótesis (1923–1933)', 'FENOMENOLOGÍA · TIEMPO VIVIDO',
        'H · L18 (1933), con las páginas que da P909 | E · P909 (2019, 12 entrevistas) | I · estado asignado por el atlas | '
        'relación con pp. %d y %d' % (pg_old(24), pg_old(26)),
        'Minkowski propuso que la manía altera la forma del tiempo vivido; de sus tres hipótesis, las entrevistas de 2019 apoyan la primera y refutan la segunda.',
        'El caso de 1923 y las hipótesis de 1933 (L18, según P909)',
        [('El caso', 'Minkowski fue durante dos meses el médico personal de un hombre de 66 años con una depresión grave, culpa '
                     'y la convicción de que él y su familia iban a ser torturados y ejecutados. El caso es melancólico, no maníaco.'),
         ('Lo que concluyó', 'La alteración nuclear no era perceptiva ni del juicio, sino temporal: un futuro bloqueado y la pérdida '
                             'de la «tendencia a generalizar», es decir, de tomar lo vivido como base para el porvenir.'),
         ('Hipótesis 1', 'La alteración de la estructura formal de la experiencia temporal es un rasgo nuclear de la manía.'),
         ('Hipótesis 2', 'La persona maníaca «vive solo en el ahora», sin el despliegue habitual en pasado, presente y futuro: '
                         '«juguete del ahora», incapaz de crear un presente (L18, págs. 294–296).'),
         ('Hipótesis 3', 'Esa alteración «limita el contacto con la realidad»: el contacto vital se encoge y se vuelve superficial '
                         'sin desaparecer (pág. 295).'),
         ('Estado', 'Propuesta. Minkowski no desarrolló las tres hipótesis, y muchas de sus formulaciones son sugerentes pero '
                    'imprecisas (P909).', ESTADO['Propuesta'])],
        'Las tres hipótesis frente a las entrevistas de 2019 (P909)',
        [('Hipótesis', 524), ('Lo que encontraron Martin, Gergel y Owen', 676), ('Estado', 1050)],
        [['1 · Forma temporal nuclear',
          'Seis patrones en 12 personas en manía aguda apuntan a una forma temporal propia, con consecuencias para la conciencia '
          'de enfermedad, el razonamiento práctico y la percepción del riesgo.',
          'Apoyada · cualitativo'],
         ['2 · Solo el ahora',
          'Todos relataron con detalle episodios anteriores, citaron planes concretos y muchos describieron sus signos de alarma. '
          'Los autores concluyen que los datos refutan la hipótesis si se entiende como vivir sin pasado ni futuro.',
          'No apoyada'],
         ['3 · Contacto superficial',
          'Reformulada: la anticipación dominante impide incorporar los desenlaces negativos, y los autores hablan de una pérdida del '
          'contacto vital con «un mundo caracterizado por el riesgo».',
          'Parcial · reinterpretada'],
         ['Modelo de 1933 de Binswanger',
          'Los mismos datos ponen en duda su núcleo, el estrechamiento de la temporalidad a un mero hacer-presente (p. %d).'
          % pg_new('fenbinsw'),
          'No apoyada']],
        [dict(title='Ahora delgado y presente grueso', pill='H · L18', body=[
            'Siguiendo a Husserl, Minkowski distingue un ahora instantáneo y un presente vivido con espesor y sentido. En la manía se '
            'perdería el segundo. Toma de Mignard (1924) el término subducción: una modificación a un nivel inferior de la experiencia '
            'temporal (P909).']),
         dict(title='Retención y protención', pill='H · vía P909', body=[
            'En sus lecciones de 1905, Husserl llama retención a lo que acaba de pasar y sigue presente como pasado, y protención a la '
            'anticipación de lo inminente. No son recuerdo ni expectativa: en una melodía, la nota que acaba de sonar se retiene y la '
            'siguiente se anticipa.']),
         dict(title='Qué añade a los criterios', pill='I', body=[
            'Los criterios ya usan vocabulario temporal: habla acelerada, fuga de ideas, hiperactividad (P909). La fenomenología '
            'propone una forma común detrás de esos rasgos; no cambia ningún umbral ni sustituye los criterios (p. %d).' % pg_old(4)])],
        'fenminkow')


# ------------------------------------------------------------------ Binswanger
def fenbinsw(n, part):
    _sync()
    return _lamina(
        n, part, 'Tiempo vivido en la manía (II): los dos modelos de Binswanger (1933 y 1960)', 'FENOMENOLOGÍA · TIEMPO VIVIDO',
        'H · L19 (1933) y L20 (1960), con las páginas que da P909 | E · P909 (2019) | I · estado asignado por el atlas | '
        'relación con pp. %d y %d' % (pg_new('fenminkow'), pg_new('fenclock')),
        'El primer modelo, heideggeriano, no resiste las entrevistas; el segundo, husserliano, ofrece la variante que mejor explica el insight de la manía aguda.',
        'Dos modelos de la temporalidad maníaca (L19, L20, según P909)',
        [('1933 · temple', 'Über Ideenflucht distingue el optimismo secundario, que descansa en una creencia (el de Odiseo o el de '
                           'Pangloss), del optimismo primario, un temple sin tesis (Stimmungsoptimismus) en el que el mundo aparece '
                           'abierto, luminoso y sin límite temporal.'),
         ('1933 · ritmo', 'Modela el tempo maníaco sobre la «curiosidad» de Ser y tiempo: saltar y deslizarse de una cosa a otra, no '
                          'demorarse en nada (Aufenthaltlosigkeit). La temporalización se «encoge» a un mero hacer-presente (pág. 162).'),
         ('1960 · presente', 'Melancholie und Manie describe la construcción del presente (Aufbau der Gegenwart) como un tejido cuyos '
                             'hilos, retención y protención, dan medida a la experiencia (pág. 96).'),
         ('1960 · deformación', 'Usa la metáfora de tres maneras: el tejido se afloja (Auflockerung), los hilos se desgarran, o una '
                                'protención queda «colgada en el aire», sin retenciones que la sostengan (caso Olga Blum, págs. 99–101).'),
         ('Una sola teoría', 'Binswanger buscó en 1960 una teoría única de las dos fases, la «antinómica maníaco-depresiva» (pág. 113).'),
         ('Estado', 'Marco interpretativo con metáforas no unívocas; P909 lo toma como punto de partida, no como teoría cerrada.',
          ESTADO['Marco'])],
        'Los dos modelos, lado a lado (P909)',
        [('Rasgo', 524), ('Über Ideenflucht (1933)', 640), ('Melancholie und Manie (1960)', 880)],
        [['Fuente filosófica', 'Heidegger, Ser y tiempo', 'Husserl, conciencia interna del tiempo'],
         ['Unidad de análisis', 'El temple y el ritmo de la «curiosidad»', 'La trama de retenciones y protenciones'],
         ['Qué se altera', 'La temporalización se reduce al hacer-presente', 'La trama se afloja, se desgarra o deja una protención suelta'],
         ['Debilidad que señala P909', 'Un presente con sentido sin pasado ni futuro choca con la primacía heideggeriana del futuro, '
          'y el optimismo es ya una orientación al futuro', 'Las tres versiones de la metáfora no son obviamente compatibles; solo la '
          'tercera se ancla en un caso'],
         ['Frente a las entrevistas', 'Puesto en duda: los participantes no vivían reducidos al presente',
          'La variante Olga Blum es compatible con los datos y explica el insight asimétrico (p. %d)' % pg_new('fenclock')]],
        [dict(title='Olga Blum y el Fausto', pill='H · L20', body=[
            'Binswanger le da a leer el Fausto y ella responde: «Tengo suerte de que Goethe viviera antes que yo; si no, habría tenido '
            'que escribirlo yo» (pág. 99). Lo decisivo es la certeza de que podría hacerlo: una protención que cuelga en el aire porque '
            'faltan los momentos retentivos sobre los que construir (pág. 101).']),
         dict(title='Optimismo sin creencia', pill='H · L19', body=[
            'El optimismo primario no afirma nada sobre el mundo: es la tonalidad en la que el mundo se da. Por eso no se corrige con '
            'argumentos, a diferencia del optimismo de Pangloss, que es una tesis. Incluso la muerte se vive como paso a otra existencia '
            '(P909).']),
         dict(title='Dos ideas que se conservan', pill='I', body=[
            'Que el temple abre un mundo con una textura propia (p. %d) y que el presente vivido se compone de retención y protención. '
            'Ambas son descripciones, no mecanismos, y no implican tesis sobre causalidad ni sobre tratamiento.' % pg_new('fenbody')])],
        'fenbinsw')


# ------------------------------------------------------------------ entrevistas y cronometría
def fenclock(n, part):
    _sync()
    return _lamina(
        n, part, 'Tiempo vivido en la manía (III): entrevistas y cronometría (2004–2026)',
        'FENOMENOLOGÍA · TIEMPO VIVIDO',
        'E · P909 (2019) | E · P917 (2004), P918 (2008) | E · P685 (2015), P1494 (2026) | H · P910, P911, P912 | I · estado asignado por el '
        'atlas | relación con pp. %d y %d' % (pg_old(26), pg_new('fenbinsw')),
        'Dos estudios controlados miden la velocidad y la duración del tiempo en la manía; las entrevistas de 2019 describen otra cosa: cómo se anticipa el futuro.',
        'Entrevistas en manía aguda (P909, 2019)',
        [('Muestra', '12 personas con antecedentes de trastorno bipolar, hospitalizadas en manía aguda y elegidas por su capacidad '
                     'verbal, con enfermedad grave y sin comorbilidad significativa, como adicciones o trastornos de la personalidad.'),
         ('Método', 'Entrevistas semiestructuradas de una hora con un psiquiatra, en «fenomenología de segunda persona»; los relatos '
                    'son datos que interpretar (heterofenomenología).'),
         ('Hallazgo', 'Una protención global dominante, de valencia positiva y sin cualificar: «todo saldrá bien», sin precisar cómo. '
                      'Fue el tema temporal más frecuente («es dorado, es maravilloso»).'),
         ('Insight asimétrico', 'Reconocían sus episodios pasados y los signos de alarma, pero todos negaban estar en manía y casi todos, '
                                'que pudiera repetirse. La inducción fallaba solo ante desenlaces negativos: «esto es un juego nuevo».'),
         ('Límites', 'Muestra pequeña, sin grupo control ni estadística. Una entrevista invita a representar el futuro de forma '
                     'explícita, y no puede captar del todo una anticipación que no se representa.'),
         ('Estado', 'Parcial: hipótesis argumentada con datos cualitativos.',
          ESTADO['Parcial'])],
        'Qué se ha medido en el polo maníaco y en el depresivo',
        [('Estudio', 524), ('Resultado', 676), ('Qué mide', 1010)],
        [['Bschor 2004 (P917)',
          '32 deprimidos, 30 maníacos y 31 controles. En una escala visual, flujo acelerado en la manía, lento en la depresión y '
          'equilibrado en los controles (p < 0,001); en las tareas de juicio, ambos grupos sobrestimaron los intervalos largos (p < 0,008).',
          'Vivencia del flujo y juicio de duración'],
         ['Mahlberg 2008 (P918)',
          '30 por grupo; reproducción de 1, 6 y 37 s. La manía reprodujo bien los 6 s y acortó los 37 s; la depresión reprodujo bien '
          'los 37 s y alargó los 6 s (p < 0,001).',
          'Memoria del intervalo'],
         ['Thönes y Oberfeld 2015 (P685)',
          'Metaanálisis de 16 estudios en depresión: flujo vivido más lento (g = 0,66), con juicios de duración casi normales (p. %d).'
          % pg_old(26),
          'Vivencia del flujo'],
         ['Martin 2019 (P909)',
          'Protención positiva no templada por la retención, con la asimetría de insight descrita en la ficha.',
          'Estructura de la anticipación'],
         ['Lechner 2026 (P1494)',
          'Escala STEP (25 ítems) en 26 personas del espectro de la esquizofrenia y 26 con depresión mayor o TB, sin separarlos. La '
          'esquizofrenia puntuó más en el total (p = 0,004) y en espacio (p = 0,001); en tiempo, p = 0,06 (ajustada, 0,035). La fragmentación '
          'fue más propia de la esquizofrenia; la velocidad del tiempo, el futuro bloqueado y la distancia social, comunes. Exploratorio, sin '
          'corregir por comparaciones múltiples.',
          'Vivencia del tiempo y del espacio']],
        [dict(title='Contrapunto depresivo', pill='H · P910 · E · P65', body=[
            'Ratcliffe (2012) sostiene que la depresión abarca cambios de calidad distinta en la experiencia temporal, que la categoría '
            '«depresión mayor» no separa. De 100 personas con depresión mayor, 96 refirieron alguna experiencia temporal anómala '
            '(P65, 2017); Fuchs la describe como desincronización (P64).']),
         dict(title='Una taxonomía y un programa', pill='H · P912 · P911', body=[
            'Kent, Nelson y Northoff (2023) sitúan la depresión y la manía entre las alteraciones del tiempo vivido «de nivel macro», en '
            'un mapa heurístico de ocho diagnósticos. Kyzar y Denfield (2023) defienden que la fenomenología de la manía y la psicosis '
            'genere hipótesis para la neurociencia. Son propuestas, no marcadores.']),
         dict(title='Lo que recogió la entrevista', pill='E · P909', body=[
            'El estudio cualitativo de Martin (2019) describe tres rasgos: un futuro que se espera bueno, lo ya '
            'vivido que no corrige esa expectativa y un insight asimétrico (P909). Describe la vivencia; no '
            'diagnostica.'])],
        'fenclock')


# ------------------------------------------------------------------ cuerpo, temple y mundo
def fenbody(n, part):
    _sync()
    return _lamina(
        n, part, 'Cuerpo, temple y mundo en la manía: de Binswanger a Fuchs (1933–2019)', 'FENOMENOLOGÍA · CUERPO VIVIDO',
        'H · L19 vía P909 | H · L21 (2013), L22 (2019) | E · P917, P918 (citados en L22) | I · estado asignado por el atlas | '
        'relación con pp. %d y %d' % (pg_old(26), pg_new('fenclock')),
        'En la manía el cuerpo vivido se expande y pierde resistencia, y la euforia es sobre todo exceso de impulso; es la imagen inversa de la depresión.',
        'El cuerpo vivido en la manía (Fuchs, L22, 2019)',
        [('Cuerpo', 'Frente a la constricción depresiva, una expansión centrífuga del cuerpo vivido por aumento del impulso vital y de '
                    'la conación, con sensación de poder y apropiación. El cuerpo parece haber perdido la resistencia que frena cada '
                    'impulso (págs. 626–627).'),
         ('Espacio', 'El espacio vivido se amplía y se llena de posibilidades que parecen atractivas y prometedoras (pág. 627).'),
         ('Temple', 'Más que alegría, una exaltación superficial, a menudo vivida como volar o flotar: una «euforia vital» que nace del '
                    'exceso de impulso y energía, no de una grandiosidad narcisista primaria (pág. 627).'),
         ('Ritmos', 'La persona maníaca reprime el tiempo cíclico del cuerpo en favor de un tiempo lineal acelerado: niega el sueño, '
                    'ignora el cansancio y convierte el cuerpo en vehículo del impulso (pág. 627).'),
         ('Tiempo', 'Desincronización opuesta a la depresiva: aceleración y desacoplamiento parcial del tiempo interno respecto del '
                    'tiempo del mundo. Fuchs la apoya en P917 y P918 (pág. 627, nota 5).'),
         ('Estado', 'Marco de experto, coherente con dos estudios cronométricos.',
          ESTADO['Marco'])],
        'Depresión y manía en espejo (L22, págs. 621–628)',
        [('Dimensión', 524), ('Depresión', 640), ('Manía', 880)],
        [['Cuerpo vivido', 'Constricción y encierro corporal', 'Expansión centrífuga; pierde la resistencia'],
         ['Espacio vivido', 'Las metas se alejan; el espacio de posibilidades se encoge', 'Se amplía, lleno de posibilidades atractivas'],
         ['Conación', 'Inhibición del impulso, el apetito y el deseo', 'Exceso de impulso, energía y conación'],
         ['Tiempo', 'Enlentecimiento hasta la detención; el pasado domina', 'Aceleración; ahoras aislados, el futuro se asalta'],
         ['Relación con otros', 'Caída fuera del tiempo compartido; en el delirio, volver a él es inimaginable', 'Contacto fugaz, sin interés específico por el otro']],
        [dict(title='Tiempo implícito y explícito', pill='H · L21', body=[
            'Fuchs (2013) distingue un tiempo implícito, vivido sin reflexión y apoyado en la dinámica conativo-afectiva, y un tiempo '
            'explícito, que surge cuando el implícito se interrumpe. Sus casos eran la melancolía y la esquizofrenia; en 2019 aplica el '
            'mismo marco a la manía (L22).']),
         dict(title='El temple como apertura de mundo', pill='H · L19', body=[
            'Para Binswanger, estar en un temple es encontrarse en un mundo con una textura propia: en la manía, luminoso, abierto y sin '
            'nubes (P909). La lámina registra cómo la tradición describe la afectividad; no convierte esas metáforas en signos clínicos.']),
         dict(title='Lo que todavía no hay', pill='I', body=[
            'Las descripciones del cuerpo maníaco proceden de la experiencia clínica de los autores y de casos; no constan estudios '
            'cualitativos ni cuantitativos diseñados para el cuerpo vivido en la manía, como sí los hay del tiempo vivido (p. %d).'
            % pg_new('fenclock')])],
        'fenbody')


# ------------------------------------------------------------------ el otro, el yo y el delirio
def fenother(n, part):
    _sync()
    return _lamina(
        n, part, 'El otro, el yo y el delirio: desincronización, identidad y estructura (2001–2026)',
        'FENOMENOLOGÍA · INTERSUBJETIVIDAD',
        'H · P64 (2001), L22 (2019), L24 (2019), P914 (2026) | E · P913 (2008) | I · P776 (2011) | I · estado asignado por el atlas | '
        'relación con pp. %d y %d' % (pg_old(24), pg_old(26)),
        'La depresión cae fuera del tiempo compartido y la manía lo adelanta; tras los episodios, lo que se resiente es la continuidad del sentido de sí.',
        'El tiempo compartido y el sentido de sí',
        [('Melancolía', 'Fuchs (2001) la interpreta como desacoplamiento entre organismo y entorno, o entre individuo y sociedad: fallan '
                        'los procesos que resincronizan (sueño, olvido, duelo) y la persona «cae» del tiempo común (P64).'),
         ('Manía', 'La desincronización inversa: la persona va por delante, se acerca a los demás y los toma, pero pierde el interés en '
                   'cuanto no la siguen; sin receptividad, el encuentro no llega a vínculo afectivo (L22, págs. 627–628).'),
         ('Biografía', 'La alternancia de episodios interrumpe el curso de la vida y puede fragmentar la identidad narrativa: «tu vida '
                       'ya no tiene continuidad» (testimonio de Melle, 2016, citado en L22, pág. 628).'),
         ('Identidad', 'En un estudio cualitativo, la enfermedad generaba confusión, duda de sí, discontinuidad y definiciones externas '
                       'basadas en el diagnóstico; integrar el yo parecía posible aceptando aspectos distintos de uno mismo (P913).'),
         ('Terapia', 'Fuchs propone una «terapia resincronizadora» y, en la manía, una relación terapéutica continua que ayude a '
                     'distinguir estados del yo (L22, págs. 628–629).'),
         ('Estado', 'Marco de experto, con un estudio cualitativo sobre la identidad.',
          ESTADO['Marco'])],
        'El delirio en los trastornos del ánimo',
        [('Aspecto', 524), ('Lo que dicen las fuentes', 676), ('Estado', 1050)],
        [['Frecuencia (L24, pág. 753)',
          'Ideas delirantes en el 20–45 % de los pacientes hospitalizados con melancolía y en el 10–15 % de los deprimidos en general; '
          'Doerr-Zegers cita series de 1985 a 2013.',
          'Datos de series'],
         ['Temas (L24, págs. 753–754)',
          'Culpa, ruina e hipocondría, estables desde Krafft-Ebing (1874). La culpa varía con la cultura: 11 % en Concepción (Chile) '
          'frente a cerca del 50 % en Suiza.',
          'Datos de series'],
         ['Estructura (P914)',
          'Nordgaard y Henriksen proponen entender el delirio por su modo de aparición, su evidencia vivida y su relación con la '
          'subjetividad; la distinción entre delirio primario y secundario separa psicosis afectivas, esquizofrenia y trastorno delirante.',
          'Propuesta'],
         ['Vivencia (P776)',
          'En el delirio depresivo, una posibilidad se vive como ya ocurrida (Doerr-Zegers, 2011; p. %d).' % pg_old(26),
          'Interpretación']],
        [dict(title='Melancolía, delirio y tiempo', pill='H · L22', body=[
            'Para Fuchs, el delirio melancólico es la manifestación extrema del desacoplamiento del tiempo común: culpa, pérdidas y '
            'fracasos se cosifican y dominan el futuro (pág. 628).']),
         dict(title='Delirio y personalidad', pill='H · L24', body=[
            'En los estudios de Wolfersdorf que resume Doerr-Zegers, quienes tenían delirio en el episodio actual lo habían tenido en el '
            '80 % de los episodios previos, frente al 12 % del grupo sin delirio, y no respondían a antidepresivos solos (págs. 756–757).']),
         dict(title='Cautela de lectura', pill='I', body=[
            'Fuchs habla de melancolía y de manía; Inder, del desarrollo de la identidad en el trastorno bipolar. Que ambos converjan '
            'en la discontinuidad es una lectura del atlas, no un hallazgo común.'])],
        'fenother')


# ------------------------------------------------------------------ typus melancholicus
def fentypus(n, part):
    _sync()
    return _lamina(
        n, part, 'Typus melancholicus: de Tellenbach a los criterios operativos (1961–2007)', 'FENOMENOLOGÍA · PERSONALIDAD',
        'H · Tellenbach (1961) y Kraus (1977–1987), según L23 y L24 | E · P922 (2006), P919 (2007), P920 (1997) | '
        'H · P915 (1967), P916 (1974) | I · estado asignado por el atlas | relación con p. %d' % pg_old(28),
        'Tellenbach describió una personalidad ordenada y escrupulosa, vulnerable a la melancolía; en Italia se ha ligado al temperamento hipertímico.',
        'El tipo y su situación premelancólica (L23)',
        [('Rasgos', 'Orden (búsqueda de armonía en las relaciones) y escrupulosidad (autoexigencia por encima de las propias '
                    'posibilidades), movidos por la necesidad de evitar la culpa y el conflicto (L23, págs. 806–807).'),
         ('Kraus', 'Añadió hiper/heteronomía, una adaptación exagerada a las normas externas, e intolerancia a la ambigüedad. El tipo '
                   'hipertrofia la identidad de rol a costa de la identidad de sí (Kraus 1987; L23, pág. 807).'),
         ('Situación', 'Dos constelaciones preceden a la melancolía: la inclusión, mantener un orden que siempre desborda los propios '
                       'límites, y la remanencia, quedarse por detrás de las obligaciones (L23, pág. 808).'),
         ('Desesperación', 'Para Tellenbach no es falta de esperanza, sino quedar atrapado en la duda: ir y venir sin poder decidir, '
                           'con una inquietud frenética y lo sucesivo convertido en simultáneo (1980, págs. 165 y 167; L23, págs. 807–808).'),
         ('Validación', 'Doerr-Zegers cita estudios de von Zerssen (Alemania), Doerr-Álamos y Viani (Chile) y Stanghellini (Italia) '
                        'que la confirmarían (L24, págs. 757–758).'),
         ('Estado', 'Parcial: operacionalizada en Italia; un estudio japonés no la encontró.',
          ESTADO['Parcial'])],
        'Estudios con criterios operativos',
        [('Estudio', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Furukawa 1997, Nagoya (P920)',
          '140 pacientes psiquiátricos y 84 controles con dos escalas: la depresión unipolar endógena no puntuó más alto que los demás '
          'grupos; puntuó más bajo que los controles en una escala y solo en mujeres.',
          'No apoyada'],
         ['Stanghellini 2006, Florencia (P922)',
          '116 pacientes con episodio depresivo mayor, 80 de ellos con el tipo según los criterios CTM: más culpa, sentimiento de '
          'pérdida de sentimientos y pérdida de impulso vital, y menos irritabilidad y disforia.',
          'Apoyada · una muestra'],
         ['Stanghellini y Raballo 2007 (P919)',
          'Los mismos 116, eutímicos, con la entrevista TEMPS-I: el tipo se asoció específicamente al temperamento hipertímico. Los '
          'autores sitúan la personalidad hipertímico-melancólica en los márgenes del espectro bipolar.',
          'Parcial · misma muestra'],
         ['Tellenbach 1967 y Glatzel 1974 (P915, P916)',
          'Artículos en alemán: la endogeneidad como causa de la melancolía y del tipo, y una crítica del concepto.',
          'Histórico']],
        [dict(title='El tipo y el delirio de culpa', pill='H · L24', body=[
            'La autoexigencia del tipo explicaría su inclinación a la culpa. Doerr-Zegers relaciona así la culpa delirante con la '
            'melancolía del typus melancholicus, apoyándose en el estudio florentino (págs. 754 y 757–758).']),
         dict(title='Puente con los temperamentos', pill='E · P919', body=[
            'El resultado de 2007 une dos tradiciones que se habían leído por separado: la fenomenológica del tipo y la neokraepeliniana '
            'de los temperamentos afectivos (p. %d). Falta confirmarlo en población general y fuera de Italia, como dicen los autores.'
            % pg_old(28)]),
         dict(title='Por qué el resultado japonés no cierra la cuestión', pill='I', body=[
            'Furukawa usó escalas observacionales del tipo anteriores a los criterios CTM y una muestra clínica mixta. Los estudios '
            'italianos usan otro instrumento; no son directamente comparables.'])],
        'fentypus')


# ------------------------------------------------------------------ estados mixtos
def fenmixed(n, part):
    _sync()
    return _lamina(
        n, part, 'Estados mixtos y transiciones en la tradición fenomenológica (1960–2019)', 'FENOMENOLOGÍA · MIXTOS',
        'H · L20 vía P909 | H · L22 (2019), L25 (2014), P910 | E · P921 (2007) | I · estado asignado por el atlas | '
        'relación con pp. %d, %d y %d' % (pg_new('kraepmixed'), pg_old(31), pg_old(41)),
        'Para la fenomenología lo mixto no es una suma de síntomas opuestos: o bien el impulso choca con un mundo que resiste, o bien la intensidad del ánimo cambia en bloque.',
        'Lo que dice la tradición',
        [('Antinomia', 'Binswanger concibió manía y melancolía como dos caras de una sola estructura, la «antinómica maníaco-depresiva» '
                       '(L20, pág. 113, según P909).'),
         ('Simetría', 'En la melancolía de Minkowski el futuro está tomado por la ejecución; en la manía, por «cosas buenas por venir». '
                      'En ambos casos la evidencia contraria no entra en la inducción vivida (P909).'),
         ('Fuchs', 'La alteración nuclear de la manía es el exceso de conación; el ánimo resultante varía según la resistencia del entorno '
                   'y la inminencia del viraje depresivo, y de ahí la labilidad y los cambios rápidos entre euforia, disforia e '
                   'irritabilidad (L22, pág. 627).'),
         ('Depresión agitada', 'Hay mixtos con constricción vivida pese a conservar impulso: la persona se siente empujada o urgida sin '
                               'salida (L22, nota 2, que remite a Ratcliffe 2012, P910).'),
         ('Fernandez', 'Depresión y manía no cambian de un ánimo a otro, sino la manera de tener ánimos: menos intensidad del conjunto en '
                       'la depresión, más en la manía. La euforia no es esencial a la manía (L25, págs. 414 y 420).'),
         ('Estado', 'Propuesta: dos lecturas fenomenológicas en conflicto, sin estudios cualitativos diseñados para fases mixtas.',
          ESTADO['Propuesta'])],
        'Tres maneras de entender lo mixto',
        [('Lectura', 524), ('Qué sostiene', 676), ('Estado', 1050)],
        [['Exceso de impulso (L22)',
          'El impulso es constante; la tonalidad depende de si el mundo cede o resiste y de la cercanía del viraje.',
          'Propuesta · experto'],
         ['Intensidad global (L25)',
          'Los mixtos serían un artefacto de clasificar por tonalidad; con un modelo de intensidad, la paradoja de mezclar opuestos '
          'se disuelve.',
          'Propuesta · filosófica'],
         ['Reactividad emocional (P921)',
          '139 pacientes con bipolar I agudo y cinco dimensiones: tres grupos (inhibido, excitado y mixto). El mixto compartía '
          'hiperreactividad con el maníaco y la tristeza fue igual en los tres; en él, solo el 18 % cumplía el criterio mixto del DSM-IV.',
          'Parcial · un estudio'],
         ['Clínica del cap. 4',
          'Seis formas de Kraepelin (p. %d), dominios fuera de sincronía (p. %d) y seis subtipos de mixtos graves (p. %d).'
          % (pg_new('kraepmixed'), pg_old(31), pg_old(41)),
          'Remisión']],
        [dict(title='Desesperación y simultaneidad', pill='H · L23', body=[
            'Tellenbach describe la desesperación premelancólica como ir y venir sin poder decidir, con inquietud frenética y lo '
            'sucesivo vuelto simultáneo (p. %d). La tradición la sitúa antes de la melancolía; su relación con lo mixto es una pregunta '
            'abierta.' % pg_new('fentypus')]),
         dict(title='Alcance', pill='I', body=[
            'Ninguna de estas lecturas propone un criterio diagnóstico. El estudio cualitativo de la manía fue '
            'pequeño (P909), y faltan estudios de este tipo diseñados para las fases mixtas.']),
         dict(title='Lo medido en la fase mixta', pill='E · P921', body=[
            'La excitación, la inhibición y la reactividad emocional separaron tres grupos en el bipolar I agudo '
            '(P921). El mixto se distinguió por la reactividad y no por la tristeza, que fue igual en los tres.'])],
        'fenmixed')


# ------------------------------------------------------------------ matriz de estatuto
def fenmatrix(n, part):
    _sync()
    return _lamina(
        n, part, 'Matriz de estatuto: qué afirma la fenomenología del espectro y con qué respaldo', 'FENOMENOLOGÍA · SÍNTESIS',
        'H · L18–L20, L23 | E · H · P909–P922, L21, L22, L24, L25 | I · estado asignado por el atlas | relación con pp. %d–%d'
        % (pg_new('fenminkow'), pg_new('fenmixed')),
        'El tiempo vivido en la manía es el eje mejor documentado; el cuerpo y el otro descansan en marcos de experto, y lo mixto, en propuestas que se contradicen.',
        'Cómo leer la matriz',
        [('Alcance', 'Las láminas de este bloque describen cómo se vive un episodio. No diagnostican, no puntúan y no se trasladan a la '
                     'geometría ni a las curvas del atlas; ninguna sustituye los criterios (p. %d).' % pg_old(4)),
         ('Clásicos', 'Minkowski y Binswanger se exponen a través de la reconstrucción de P909, que da las páginas de sus obras (L18–L20).'),
         ('Datos', 'El único estudio diseñado para el tiempo vivido en la manía es cualitativo y pequeño (P909); los cronométricos '
                   'miden velocidad y duración (P917, P918).'),
         ('Marcos', 'Fuchs (L21, L22), Ratcliffe (P910), Fernandez (L25) y Doerr-Zegers (L24) son opinión de experto fechada.'),
         ('Lecturas', 'Imprescindibles: P909 y L22. Muy recomendables: P64, P910, L21 y L23. De contexto: P911–P914, P917–P922, L24 y '
                      'L25. Históricas: P915 y P916.'),
         ('Estado', 'Desigual por ejes, como resume la tabla.', ESTADO['Parcial'])],
        'Ejes, fuentes y estado',
        [('Eje', 524), ('Tesis y fuentes', 676), ('Estado', 1050)],
        [['Tiempo en la manía',
          'Forma temporal nuclear con una protención positiva no templada por la retención (P909); flujo acelerado y acortamiento de '
          'intervalos (P917, P918). La tesis de vivir solo en el ahora no se sostiene.',
          'Parcial · E4–E5'],
         ['Tiempo en la depresión',
          'Desincronización del tiempo común (P64), variedad de cambios temporales (P910), 96 de 100 con alguna anomalía (P65), flujo '
          'lento con juicio de duración casi normal (P685).',
          'Apoyada · E2–E6'],
         ['Cuerpo y temple',
          'Expansión centrífuga, pérdida de resistencia y euforia vital por exceso de impulso (L22); el temple abre un mundo (L19).',
          'Marco · E6'],
         ['El otro y el yo',
          'Desincronización opuesta en manía y depresión (P64, L22); discontinuidad del sentido de sí (P913).',
          'Marco · E5–E6'],
         ['Delirio',
          'Estructura más que contenido (P914); frecuencia y temas en la melancolía (L24).',
          'Propuesta · E6'],
         ['Typus melancholicus',
          'Rasgos operacionalizados y asociados al temperamento hipertímico en Italia (P922, P919); negativo en Japón (P920).',
          'Parcial · E4'],
         ['Mixtos y transiciones',
          'Exceso de impulso frente a mundo que resiste (L22), intensidad global (L25), reactividad emocional (P921).',
          'Propuesta · E4–E6']],
        [dict(title='Síntesis', pill='I', body=[
            'La tradición clínico-fenomenológica propone que la manía es ante todo una alteración de la forma del tiempo vivido. La '
            'prueba más directa, un estudio cualitativo pequeño, la precisa como una anticipación positiva sin freno que explica un '
            'insight asimétrico.']),
         dict(title='Lo que queda abierto', pill='I', body=[
            'Cómo se relacionan la velocidad vivida y la estructura de la anticipación (P909); si la asimetría inductiva de la manía se '
            'confirma con pruebas experimentales; y cómo se vive el paso de un polo a otro, que nadie ha estudiado con entrevistas.']),
         dict(title='Insight asimétrico', pill='H · P909', body=[
            'La expectativa positiva sin freno explicaría por qué la persona en manía no incorpora la evidencia '
            'contraria (P909). No es un criterio diagnóstico ni una medida del riesgo.'])],
        'fenmatrix')


for _f in (fenminkow, fenbinsw, fenclock, fenbody, fenother, fentypus, fenmixed, fenmatrix):
    _f.nofix = True

PLACE = [('1', 28, fenminkow), ('1', 'fenminkow', fenbinsw), ('1', 'fenbinsw', fenclock), ('1', 'fenclock', fenbody),
         ('1', 'fenbody', fenother), ('1', 'fenother', fentypus), ('1', 'fentypus', fenmixed), ('1', 'fenmixed', fenmatrix)]
