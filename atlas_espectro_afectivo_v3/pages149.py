"""Atlas v4.71 · curso de las fases y polaridad dominante, lote 10: recurrencia, recaída y cronicidad (P1146–P1150).

Seis láminas con la ficha común (pages48), en el cap. 6 tras el reingreso y las nuevas manías (manpred): recurrencia tras
un único episodio maníaco o mixto (P1146, 2018), el episodio índice como predictor de la polaridad de la recaída en dos
láminas, historia y ensayos de la era prelitio y ensayos modernos (P1147, 2004), la consistencia de los subtipos maníaco y
mixto entre episodios (P1148, 2001), los factores de no remisión en el registro japonés MUSUBI (P1149, 2020) y la depresión
crónica con antidepresivos mantenidos (P1150, 2006).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Kessing et al. 2018, episodio maníaco único
def kess18(n, part):
    _sync()
    it = _lamina(
        n, part, 'Recurrencia tras un único episodio maníaco o mixto (2018)', 'CURSO · RECURRENCIA I',
        'E · P1146 (revisión sistemática y metaanálisis de seis cohortes, Bipolar Disorders, 2018) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('fem03'), pg_new('manpred')),
        'Tras una primera manía, recae en un año un tercio de los adultos y la mitad de los jóvenes; a los cuatro o cinco años, '
        'dos de cada tres.',
        'Metaanálisis (P1146)',
        [('Pregunta', 'Riesgo de un nuevo episodio tras recuperarse de un episodio maníaco o mixto único, es decir, el primer '
                      'episodio afectivo de la vida, para decidir si empezar el mantenimiento.'),
         ('Búsqueda', 'Medline, Embase y PsycInfo hasta agosto de 2017; solo cohortes en las que menos del 25 % hubiera tenido '
                      'antes un episodio tratado con fármacos. Efectos fijos.'),
         ('Adultos', 'Tres cohortes con 293 pacientes: recurrencia al año del 31, 40 y 42 %; del 59 % a los dos años en la '
                     'mayor (McLean-Harvard, 166) y del 58 % a los cuatro en otra.'),
         ('Jóvenes', 'Tres cohortes de niños y adolescentes con 126 pacientes: del 40 y 52 % al año, del 30 y 60 % a los dos '
                     'años y del 64 y 67 % a los cuatro o cinco.'),
         ('Estado', 'Apoyada, con reservas: pocas cohortes naturalistas, pérdidas de un tercio a la mitad en varias y sin '
                    'análisis por sexo ni subtipo (E2).', ESTADO['Apoyada'])],
        'Cohortes incluidas en el metaanálisis (P1146)',
        [('Cohorte', 524), ('Muestra', 740), ('Recurrencia', 820)],
        [['Tohen 2003, McLean-Harvard', 'adultos, 166', '31,3 % al año; 59 % a 2 años'],
         ['Strakowski 2007, EE. UU. y Taiwán', 'adultos, 103', '40 % al año'],
         ['Tohen 1990', 'adultos, 24', '42 % al año; 58 % a 4 años'],
         ['DelBello 2007', 'adolescentes', '52 % al año'],
         ['Srinath 1998, India', 'jóvenes', '40, 60 y 67 % a 1, 2 y 5 años'],
         ['Jairam 2004, India', 'desde 6 años', '30 % a 2 años; 64 % a 4–5']],
        [dict(title='Litio temprano', pill='E · P1146', body=[
            'En el registro danés, empezar el litio tras el episodio único redujo un 25 % la no respuesta frente a empezarlo '
            'más tarde (HR 0,75; IC del 95 %, 0,67–0,84), con posible confusión residual.']),
         dict(title='Guías en 2017', pill='E · P1146', body=[
            'EE. UU. y Dinamarca proponían mantenimiento desde la primera manía; la BAP, si es grave; los Países Bajos, si '
            'además hay historia familiar. WFSBP, CANMAT y NICE no lo precisaban.']),
         dict(title='Lectura', pill='H · P1146', body=[
            'Los autores proponen informar del riesgo y mantener el tratamiento unos dos años antes de reevaluarlo. La '
            'recuperación y la primera recurrencia en McLean-Harvard están en la p. %d.' % pg_new('fem03')])],
        'kess18')
    _extra(it, 401, 'Recurrencia agrupada tras el episodio único, % (P1146)',
           [('Adultos, al año (3 cohortes)', 35.0, '35'), ('Adultos, a 2 años (1 cohorte)', 59.0, '59'),
            ('Jóvenes, al año', 48.0, '48'), ('Jóvenes, a 2 años', 46.0, '46'),
            ('Jóvenes, a 4–5 años', 65.0, '65')],
           80.0, 330, NAVY,
           'IC del 95 %: adultos, 30–41; jóvenes, 38–58, 33–60 y 52–77. La cifra no crece de forma continua porque en cada '
           'plazo entran cohortes distintas.',
           'kess18', pitch=14.5)
    return it


# ================================================================== Calabrese et al. 2004, episodio índice: historia
def cala04a(n, part):
    _sync()
    it = _lamina(
        n, part, 'El episodio índice predice la polaridad de la recaída (2004)', 'CURSO · RECURRENCIA II',
        'E/H · P1147 (revisión narrativa de estudios prelitio y de mantenimiento controlados con placebo, Biological '
        'Psychiatry, 2004) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kess18'), pg_old(71)),
        'Quien entra deprimido en un estudio de mantenimiento tiende a recaer en depresión, y quien entra maníaco, en manía, en '
        'una razón de 2:1 a 3:1.',
        'Revisión (P1147)',
        [('Tesis', 'Lo semejante engendra lo semejante: la polaridad del episodio índice, el que lleva al paciente al estudio, '
                   'predice la de la recaída, sobre todo en los primeros meses tras la aleatorización.'),
         ('Prelitio', 'Lundquist (1945): de 43 segundas crisis tras una primera manía, 32 fueron maníacas y 5 depresivas. Perris '
                      '(1968): con inicio maníaco, el 62 % tuvo sobre todo manías; con inicio depresivo, el 88 %, depresiones.'),
         ('Prien 1973', 'En dos estudios compañeros de la VA y el NIMH, la razón de recaídas maníacas y depresivas fue de 2:1 '
                        'tras una manía y de 1:2 tras una depresión, con litio y con placebo, en los meses 1–4 y 5–24.'),
         ('Quitkin 1981', 'Con índice depresivo, 6 de 35 pacientes recayeron en depresión, frente a 1 de 36 con índice maníaco, '
                          'fuese cual fuese el tratamiento (litio solo o con imipramina).'),
         ('Estado', 'Marco. Revisión narrativa, sin metaanálisis por la diversidad de diseños; ensayos pequeños y criterios de '
                    'recaída distintos (E6).', ESTADO['Marco'])],
        'Recaídas con placebo según el episodio índice (P1147, tabla 1)',
        [('Ensayo, pacientes con placebo', 524), ('Índice', 740), ('Recaídas', 860)],
        [['Prien 1973a, 104', 'manía', '68 % manía; 26 % depresión'],
         ['Prien 1973b, 13', 'depresión', '38 % manía; 62 % depresión'],
         ['Bowden 2000, 94', 'manía', '22 % manía; 16 % depresión'],
         ['Bowden 2003, 70', 'manía, hipomanía', '40 % manía; 30 % depresión'],
         ['Calabrese 2003, 119', 'depresión', '16 % manía; 39 % depresión']],
        [dict(title='Abandonos', pill='E · P1147', body=[
            'En el ensayo de divalproex (Bowden 2000, 372 recién maníacos), los abandonos por manía superaron a los debidos a '
            'depresión en todos los grupos: 18 frente a 6 % con divalproex y 22 frente a 16 % con placebo.']),
         dict(title='Sesgo de diseño', pill='E · P1147', body=[
            'Un ensayo de litio con muchos pacientes propensos a la manía puede inflar su éxito si el litio protege más de la '
            'manía que de la depresión, como advertía Quitkin en 1986.']),
         dict(title='Lectura', pill='I', body=[
            'Que la polaridad del primer episodio anticipe la predominante se desarrolla en la p. %d; los ensayos modernos con '
            'ambos índices, en la p. %d.' % (pg_old(71), pg_new('cala04b'))])],
        'cala04a')
    _extra(it, 401, 'Primera crisis y polaridad de las siguientes, % (P1147)',
           [('Lundquist, manía tras manía', 74.0, '74'), ('Lundquist, depresión tras manía', 12.0, '12'),
            ('Perris, inicio maníaco: más manías', 62.0, '62'), ('Perris, inicio depresivo: más depr.', 88.0, '88'),
            ('Morgan, depresión tras hipomanía', 29.0, '29')],
           100.0, 330, OCHRE,
           'Lundquist: 95 primeras manías recuperadas, 43 con segunda crisis en 10–30 años (solo ingresos). Perris: 39 inicios '
           'maníacos y 67 depresivos. Morgan: 12 de 41, solo en los tres meses tras el alta.',
           'cala04a', pitch=14.5)
    return it


# ================================================================== Calabrese et al. 2004, episodio índice: ensayos modernos
def cala04b(n, part):
    _sync()
    it = _lamina(
        n, part, 'Recaída según el índice: ensayos modernos y excepciones (2004)', 'CURSO · RECURRENCIA III',
        'E/H · P1147 (revisión narrativa de ensayos de mantenimiento y cohortes naturalistas, Biological Psychiatry, 2004) | I · '
        'el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('cala04a'), pg_new('fem03')),
        'Solo el litio y la lamotrigina se han probado frente a placebo en recién maníacos y en recién deprimidos; en ambos '
        'ensayos, cada índice anunció su polo.',
        'Ensayos y cohortes (P1147)',
        [('Lamotrigina', 'Bowden 2003, recién maníacos: con placebo, 28 de 49 intervenciones (57 %) fueron por elevación. '
                         'Calabrese 2003, recién deprimidos: 170 intervenciones por depresión frente a 67 por manía.'),
         ('Turvey 1999', 'En el estudio colaborativo del NIMH, hasta 15 años: si un episodio empezaba por manía, el siguiente lo '
                         'hacía en torno al 75 %; si empezaba por depresión, en el 55–60 %, sin perder concordancia.'),
         ('Excepción', 'En la primera manía de McLean-Harvard (Tohen 2003), a dos años recayó el 40 %, la mitad en manía y la '
                       'mitad en depresión, con predictores opuestos: la tesis no se cumplió en el primer episodio.'),
         ('Umbral', 'Los ensayos de 2003 cuentan cualquier intervención y no solo el ingreso; un umbral más alto podría reducir '
                    'la razón de depresión a manía.'),
         ('Estado', 'Marco. Revisión narrativa; la proporción de cada polo depende del criterio de recaída y del índice de '
                    'entrada (E6).', ESTADO['Marco'])],
        'Pacientes con recaída, % elevación / % depresión (P1147)',
        [('Brazo de los ensayos de 18 meses', 524), ('Recién maníacos', 820), ('Recién deprimidos', 1000)],
        [['Lamotrigina', '34 / 14', '16 / 35'],
         ['Litio', '17 / 22', '8 / 38'],
         ['Placebo', '40 / 30', '16 / 39'],
         ['Intervenciones con placebo, n', '28 / 21', '19 / 47'],
         ['Intervenciones, todos los brazos, n', '—', '67 / 170']],
        [dict(title='Zarate 2001', pill='E · P1147', body=[
            'De 176 primeras manías, 28 (16 %) viraron a depresión mayor sin recuperarse; tenían más puntuación de depresión al '
            'ingreso y más a menudo subtipo mixto: la dimensión depresiva anuncia la depresión.']),
         dict(title='Gyulai 2003', pill='E · P1147', body=[
            'En el ensayo de divalproex, la depresión de ruptura afectó al 28 % con placebo y la predijo el número de manías y '
            'de depresiones de por vida: no solo la depresión engendra depresión.']),
         dict(title='Lectura', pill='H · P1147', body=[
            'Los autores piden estratificar los ensayos por episodio índice o hacerlos con ambos índices. La consistencia del '
            'subtipo mixto entre episodios está en la p. %d.' % pg_new('cass01')])],
        'cala04b')
    _extra(it, 401, 'Polaridad de la recaída en cohortes naturalistas, % (P1147)',
           [('Altshuler 2003, depresión', 43.0, '43'), ('Altshuler 2003, manía', 18.0, '18'),
            ('Strober 1990, manía', 50.0, '50'), ('Strober 1990, depresión', 29.0, '29'),
            ('Tohen 2003, manía', 20.0, '20'), ('Tohen 2003, depresión', 20.0, '20')],
           60.0, 330, OCHRE,
           'Altshuler: 84 respondedores a un antidepresivo, al año. Strober: 14 recaídas en 24 adolescentes maníacos con litio '
           '(el resto, mixtas). Tohen: 166 primeras manías, a dos años.',
           'cala04b', pitch=14.5)
    return it


# ================================================================== Cassidy et al. 2001, consistencia del subtipo
def cass01(n, part):
    _sync()
    it = _lamina(
        n, part, 'Episodios maníacos y mixtos: se repiten fieles a su tipo (2001)', 'CURSO · RECURRENCIA IV',
        'E · P1148 (cohorte clínica prospectiva de 68 pacientes con dos ingresos, Journal of Affective Disorders, 2001) | I · '
        'el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('cala04b'), pg_new('keller86')),
        'En dos ingresos separados por casi dos años, nueve de cada diez manías puras volvieron puras y los episodios mixtos se '
        'repitieron mucho más de lo que daría el azar.',
        'Estudio (P1148)',
        [('Muestra', '68 pacientes del John Umstead Hospital (Carolina del Norte), 36 mujeres, con dos episodios maníacos o '
                     'mixtos separados al menos seis meses; edad media de 41,8 años e intervalo medio de 95 semanas.'),
         ('Definiciones', 'Mixto según el DSM-III-R, con síndromes maníaco y depresivo completos, y según la definición ROC del '
                          'grupo: dos o más de ánimo deprimido, ansiedad, fatiga, culpa, anhedonia y suicidalidad.'),
         ('DSM-III-R', 'Mixtos el 9 % en el primer episodio, y 3 de 6 repitieron. La manía pura se mantuvo en 57 de 62 (92 %). '
                       'χ² de Yates de 5,67; p < 0,02.'),
         ('ROC', 'Mixtos el 19 %; 9 de 13 (69 %) repitieron, frente a 2,5 esperados por azar. La manía pura se mantuvo en 46 de '
                 '55 (84 %). χ² de 12,5; p < 0,001.'),
         ('Estado', 'Parcial. Cohorte clínica pequeña, evaluada en 3 o 4 días al ingreso y no siempre sin medicación (E4).',
          ESTADO['Parcial'])],
        'Primer y segundo episodio (P1148, tabla 1)',
        [('Definición y primer episodio', 524), ('2.º mixto', 820), ('2.º puro', 1000)],
        [['DSM-III-R, mixto', '3', '3'],
         ['DSM-III-R, puro', '5', '57'],
         ['ROC, mixto', '9', '4'],
         ['ROC, puro', '9', '46'],
         ['Ambos mixtos, esperados / observados', '0,53 / 3 (DSM)', '2,49 / 9 (ROC)']],
        [dict(title='Sin orden', pill='E · P1148', body=[
            'Los mixtos no siguieron a los puros más que al revés (homogeneidad marginal no significativa), en contra de la '
            'idea de Kraepelin de que se acumulan en la parte tardía del curso.']),
         dict(title='Un año o más', pill='E · P1148', body=[
            'Con los 47 pares separados al menos un año, la consistencia siguió siendo significativa con la definición ROC '
            '(χ² de 7,04; p < 0,01) y dejó de serlo con el DSM-III-R.']),
         dict(title='Lectura', pill='I', body=[
            'Una definición más amplia del estado mixto lo hace más frecuente y más estable, lo que apoya tratarlo como subtipo '
            'con curso propio. Ningún intervalo llegó a seis años.'])],
        'cass01')
    _extra(it, 401, 'Estabilidad del subtipo entre episodios, % (P1148)',
           [('Manía pura que repite, DSM-III-R', 92.0, '92'), ('Manía pura que repite, ROC', 84.0, '84'),
            ('Mixto que repite, ROC', 69.2, '69'), ('Mixto que repite, DSM-III-R', 50.0, '50'),
            ('Con algún mixto, consistente, ROC', 41.0, '41'), ('Con algún mixto, consistente, DSM', 27.0, '27')],
           100.0, 330, PURPLE,
           'Sobre los 136 episodios, el 10 % fue mixto con el DSM-III-R y el 23 % con la definición ROC.',
           'cass01', pitch=14.5)
    return it


# ================================================================== Tsuboi et al. 2020, MUSUBI: no remisión
def tsub20(n, part):
    _sync()
    it = _lamina(
        n, part, 'Quién no remite: 3.130 pacientes ambulatorios en Japón (2020)', 'CURSO · CRONICIDAD I',
        'E · P1149 (encuesta transversal MUSUBI en 176 clínicas psiquiátricas, revisión de historias, 2016, publicada en 2020) '
        '| I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('taka23'), pg_new('poltime')),
        'En un corte transversal, solo cuatro de cada diez pacientes estaban en remisión; la peor función social, el alcohol y '
        'la ciclación rápida fueron lo más ligado a no remitir.',
        'Encuesta (P1149)',
        [('Diseño', 'MUSUBI: historias de casos consecutivos en 176 consultas psiquiátricas de Japón en septiembre y octubre de '
                    '2016; 3.130 pacientes (45 % varones), edad media de 50 años e inicio a los 34,7.'),
         ('Remisión', 'Según la propuesta de la ISBD: sin estado mixto, CGI-BP de manía y de depresión de 1 o 2 y remisión a '
                      'juicio del psiquiatra.'),
         ('Estado actual', 'En remisión el 41,8 %, deprimidos el 40,3 %, maníacos o hipomaníacos el 8,3 % y mixtos el 9,6 %. '
                           'Ciclación rápida en el 14,5 % de los no remitidos frente al 5,0 % de los remitidos.'),
         ('Fármacos', 'Los remitidos tomaban más litio (53,9 frente a 43,0 %) y menos antidepresivos (35,4 frente a 45,4 %), '
                      'antipsicóticos, ansiolíticos e hipnóticos.'),
         ('Estado', 'Parcial. Transversal y retrospectivo; no distingue TB I y TB II ni recoge episodios previos ni adherencia, '
                    'y las asociaciones no son causales (E4).', ESTADO['Parcial'])],
        'Factores independientes de no remisión (P1149, tabla 4)',
        [('Factor', 524), ('OR', 820), ('IC del 95 %', 1000)],
        [['Peor función social', '6,95', '5,89–8,20'],
         ['Alcohol o sustancias', '2,22', '1,43–3,45'],
         ['Desempleo', '1,59', '1,28–1,98'],
         ['Ciclación rápida', '1,56', '1,12–2,16'],
         ['No tomar litio', '1,49', '1,24–1,79'],
         ['Sexo femenino', '1,36', '1,14–1,64']],
        [dict(title='Antidepresivos', pill='E · P1149', body=[
            'Tomarlos se asoció a no remitir (OR 1,25; 1,04–1,51) aun ajustando por el resto. Entre los deprimidos los tomaba '
            'el 52,3 %, tricíclicos el 9,8 % y sin eutimizante ni antipsicótico el 4,7 %.']),
         dict(title='Edad y comorbilidad', pill='E · P1149', body=[
            'Cada año menos de edad elevó un poco la probabilidad de no remitir (OR 0,99 por año). El inicio precoz, los '
            'trastornos de personalidad y los del desarrollo perdieron la asociación al ajustar.']),
         dict(title='Lectura', pill='I', body=[
            'La función social baja forma parte de no estar remitido, así que su OR es en parte circular, y el antidepresivo '
            'puede ser consecuencia de la depresión. El curso a dos años del registro, en la p. %d.' % pg_new('taka23')])],
        'tsub20')
    _extra(it, 401, 'Estado transversal y tiempo en cada estado, % (P1149)',
           [('Remisión, MUSUBI', 41.8, '41,8'), ('Depresión, MUSUBI', 40.3, '40,3'),
            ('Mixto, MUSUBI', 9.6, '9,6'), ('Manía o hipomanía, MUSUBI', 8.3, '8,3'),
            ('TB I, semanas eutímicas (Judd)', 52.9, '52,9'), ('TB I, semanas deprimidas (Judd)', 31.9, '31,9')],
           60.0, 330, TEAL,
           'Las dos últimas barras son el porcentaje de semanas del estudio colaborativo del NIMH (Judd 2002), que los autores '
           'usan como comparación; en el TB II, 46,1 y 50,3 %.',
           'tsub20', pitch=14.5)
    return it


# ================================================================== El-Mallakh y Karippot 2006, depresión crónica
def elma06(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión crónica en el TB y antidepresivos mantenidos (2006)', 'CURSO · CRONICIDAD II',
        'E/H · P1150 (revisión de experto con viñeta clínica, American Journal of Psychiatry, 2006) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('tsub20'), pg_new('jadtrd')),
        'Ningún ensayo aleatorizado ha mostrado que mantener un antidepresivo prevenga la depresión bipolar; si la depresión se '
        'cronifica con irritabilidad e insomnio, los autores proponen retirarlo.',
        'Revisión con caso (P1150)',
        [('Caso', 'Mujer de 45 años con TB I, tratada durante años con eutimizantes y antidepresivos, cuya depresión, antes '
                  'episódica, se ha hecho crónica, con irritabilidad y sueño inquieto.'),
         ('Corto plazo', 'En el metaanálisis de Gijsman (2004), el antidepresivo mejoró la depresión bipolar aguda (OR 1,86; '
                         '1,49–2,30), pero el litio con litemia de 0,8 mM o más igualó al litio bajo con antidepresivo.'),
         ('Largo plazo', 'Seis ensayos doble ciego, todos con imipramina: ni sola ni añadida al litio superó al litio solo. En un '
                         'ensayo abierto de retirada, continuar no aportó beneficio y empeoró a los cicladores rápidos.'),
         ('Recaída', 'En STEP-BD (Perlis 2006; 1.469 pacientes, dos años), los síntomas residuales fueron el mayor predictor de '
                     'recaída, y las recaídas a depresión (34,7 %) superaron a las maníacas (13,8 %).'),
         ('Estado', 'Marco. Revisión de experto con viñeta; la disforia irritable asociada a antidepresivos procede de series de '
                    'casos (E6 y H).', ESTADO['Marco'])],
        'Antidepresivo añadido al eutimizante, red Stanley (P1150)',
        [('Fármaco o estrategia', 524), ('Viraje', 760), ('Remisión al año sin viraje', 860)],
        [['Venlafaxina', '15,1 %', '17,9 %'],
         ['Sertralina', '6,7 %', '27,4 %'],
         ['Bupropión', '5,4 %', '38,1 %'],
         ['Respuesta aguda, los tres', '—', '53,2–59,7 % respondieron'],
         ['Continuar frente a retirar', '—', 'recaída del 35–36 % frente al 68–70 %']],
        [dict(title='ACID', pill='H · P1150', body=[
            'Tras años de antidepresivos puede aparecer una disforia irritable crónica: irritabilidad, insomnio medio y '
            'disforia. Solo hay series de casos; al retirar el antidepresivo cede despacio sin empeorar la depresión.']),
         dict(title='Desestabilización', pill='E · P1150', body=[
            'La ciclación rápida afectaba a menos del 5 % antes de los antidepresivos y hoy a un 20–25 %; tres ensayos describen '
            'más ciclación con ellos, sobre todo si se mantienen en eutimia o más de un año.']),
         dict(title='Recomendación', pill='H · P1150', body=[
            'Retirar el antidepresivo despacio con dosis adecuada de lamotrigina, litio, carbamazepina o valproato, y '
            'reintroducirlo brevemente si reaparece la depresión. La ACID y la diátesis bipolar, en la p. %d.'
            % pg_new('jadtrd')])],
        'elma06')
    _extra(it, 401, 'Viraje a la manía en ensayos aleatorizados, % (Gijsman 2004, en P1150)',
           [('Tricíclicos', 10.0, '10'), ('Otros antidepresivos', 3.2, '3,2'),
            ('Todos los antidepresivos', 3.8, '3,8'), ('«Placebo»', 4.7, '4,7')],
           12.0, 330, RED,
           '«Placebo» incluye, en algunos ensayos, placebo añadido a litio u olanzapina. La continuación frente a la retirada '
           'de la red Stanley no fue aleatorizada y abarca solo al 15–20 % que se mantuvo eutímico dos meses.',
           'elma06', pitch=14.5)
    return it


for _f in (kess18, cala04a, cala04b, cass01, tsub20, elma06):
    _f.nofix = True

PLACE = [('6', 'manpred', kess18), ('6', 'kess18', cala04a), ('6', 'cala04a', cala04b), ('6', 'cala04b', cass01),
         ('6', 'cass01', tsub20), ('6', 'tsub20', elma06)]
