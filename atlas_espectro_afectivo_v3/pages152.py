"""Atlas v4.74 · pronóstico y cognición, lote 1: estadiaje (P1164–P1169).

Seis láminas con la ficha común (pages48), en el cap. 7 tras los consensos de la ISBD (isbdtf): la tabla de estadios de
McGorry adaptada al TB y sus pruebas (P1164, 2014), el tratamiento del primer episodio maníaco en la práctica (P1165, 2006),
la revisión sistemática de ensayos moderados por la trayectoria (P1166, 2022), los perfiles clínicos de dos modelos de
estadiaje en la Dutch Bipolar Cohort (P1167, 2022), el TB I frente al TB II en los estadios tempranos (P1168, 2017) y los
predictores tempranos de la morbilidad a largo plazo (P1169, 2017).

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


def _rel(src, a, b):
    return '%s | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (src, pg_new(a), pg_new(b))


# ================================================================== Berk et al. 2014, estadios y pruebas
def berk14(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estadios de McGorry adaptados al TB: intervención por fase (2014)', 'RIESGO · ESTADIOS',
        _rel('H · P1164 (revisión narrativa de un grupo de Melbourne, Lausana y Sídney, Bipolar Disorders, 2014)',
             'berk17', 'stagemodels'),
        'El estadiaje sitúa a cada paciente en un continuo probabilístico de gravedad potencial, del riesgo a la enfermedad '
        'persistente, y asigna a cada estadio una intervención.',
        'Marco y pruebas (P1164)',
        [('Hipótesis', 'Cuatro, tomadas de la medicina: la progresión es predecible; tratar a tiempo la modifica; el pronóstico '
                       'y la razón beneficio-riesgo son mejores al inicio, y la intervención precoz cambia la distribución de '
                       'estadios.'),
         ('Índice', 'El DSM exige manía o hipomanía, pero el primer episodio suele ser depresivo; los autores proponen admitir '
                    'la depresión índice dentro de un fenotipo amplio.'),
         ('Clínica', 'El litio rinde menos tras episodios sucesivos; en 12 estudios de un antipsicótico atípico (4.346 '
                     'personas) la respuesta fue mejor en estadios tempranos; la TCC y la psicoeducación, también.'),
         ('Límites', 'Casi todo es transversal; hay trayectorias muy distintas (episodio único frente a curso maligno desde el '
                     'inicio) y ningún biomarcador permite una clasificación análoga a la TNM.'),
         ('Estado', 'Propuesta: marco heurístico de expertos, sin validación prospectiva de los estadios (E6).',
          ESTADO['Propuesta'])],
        'Estadios e intervención añadida (P1164, adaptado de McGorry)',
        [('Estadio', 524), ('Definición', 600), ('Intervención añadida', 830)],
        [['0', 'Riesgo, sin síntomas', 'Alfabetización y autoayuda'],
         ['1a', 'Síntomas leves o inespecíficos', 'Psicoeducación familiar y TCC'],
         ['1b', 'Pródromo, ultraalto riesgo', 'Lo anterior y tratar el episodio'],
         ['2', 'Primer episodio umbral', 'Gestión de casos y psicoterapia'],
         ['3a', 'Recurrencia subumbral', 'Mantener hasta la remisión'],
         ['3b', 'Primera recaída umbral', 'Prevención de recaídas'],
         ['3c', 'Recaídas múltiples', 'Combinar estabilizadores'],
         ['4', 'Persistente, sin remisión', 'Clozapina y terapias terciarias']],
        [dict(title='Neuroprogresión', pill='H · P1164', body=[
            'Ventrículos normales en la primera manía y agrandados en la enfermedad recurrente; cognición casi normal tras uno o '
            'dos episodios y peor con tres o más.']),
         dict(title='Marcadores', pill='E · P1164', body=[
            'IL-6 y TNF-α altos en ambos estadios, IL-10 alta solo en el temprano, TNF-α mayor en el tardío; BDNF normal al '
            'inicio y bajo después. Son datos de grupo.']),
         dict(title='Lectura', pill='I', body=[
            'La versión clínica de 2017 está en la p. %d y la comparación de los cinco modelos, en la p. %d. Los ensayos '
            'moderados por la trayectoria se revisan en la p. %d.' % (pg_new('berk17'), pg_new('stagemodels'),
                                                                     pg_new('marc22'))])],
        'berk14')
    return it


# ================================================================== Conus, Berk y McGorry 2006, primer episodio maníaco
def conu06(n, part):
    _sync()
    it = _lamina(
        n, part, 'Primer episodio maníaco: qué se prescribe en la práctica (2006)', 'RIESGO · ESTADIOS',
        _rel('H · P1165 (revisión narrativa desde la intervención temprana en psicosis, EPPIC y TIPP, 2006)',
             'berk14', 'marc22'),
        'Ninguna guía de 2006 trataba la fase temprana del TB: los estabilizadores llegaban tarde, los antipsicóticos se '
        'prolongaban y la adherencia era baja desde el primer episodio.',
        'Diagnóstico y tratamiento temprano (P1165)',
        [('Guías', 'La APA solo pedía un estabilizador durante 6 meses o más tras una manía única (18 meses en niños) y un '
                   'antipsicótico según la gravedad o la psicosis, retirado en el mantenimiento.'),
         ('Propuesta', 'Aplicar al TB los conceptos de pródromo y de inicio: la primera manía marcaría el diagnóstico de TB I '
                       'como lo marca el primer episodio psicótico; lo anterior sería el pródromo inicial.'),
         ('Adherencia', 'Strakowski: adherencia completa del 41 %, parcial del 26 % y nula del 33 %. Craig: a 24 meses, el '
                        '58,7 % tomaba el estabilizador menos de una cuarta parte del tiempo.'),
         ('Desenlace', 'En 87 primeras manías del EPPIC, el 41 % seguía sin remisión sintomática a los 12 meses y solo el 39 % '
                       'recuperó su nivel funcional previo.'),
         ('Estado', 'Propuesta: revisión de expertos con datos de cohortes de primer episodio (E6).', ESTADO['Propuesta'])],
        'Prescripción tras el primer episodio maníaco, del alta al final (P1165)',
        [('Estudio (n; psicosis)', 524), ('Antipsicótico', 760), ('Litio o estabilizador', 930)],
        [['Zarate 2000 (129; 80 %)', '76,7 / 24 % (6 m)', '77,5 / 57,4 % (litio)'],
         ['Tohen 2003 (166; 89 %)', '75,3 / 17 % (24 m)', '68,7 / 38,5 % (litio)'],
         ['Craig 2004 (155; 100 %)', '80 / 19,4 % (24 m)', '52,3 / 38,8 %'],
         ['EPPIC (62; 100 %)', '100 / 31 % (18 m)', '84 / 55 %']],
        [dict(title='Manía juvenil', pill='E · P1165', body=[
            'En 108 manías psicóticas del EPPIC, el 78,7 % tenía síntomas incongruentes y el 63,0 %, síntomas schneiderianos; '
            'se confunde con esquizofrenia, TDAH o trastornos de conducta.']),
         dict(title='Antipsicóticos', pill='E · P1165', body=[
            'En Zarate, mantenerlos se asoció con más disforia y una recaída depresiva más rápida; en Craig, los típicos, con peor '
            'GAF y menos tiempo en remisión.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores piden guías por fase (duración de la profilaxis y del antipsicótico) que todavía no existen. Los '
            'estadios correspondientes están en la p. %d.' % pg_new('berk14')])],
        'conu06')
    _extra(it, 401, 'Sin ninguna medicación al final del seguimiento, % (P1165)',
           [('Tohen 2003, 24 meses', 35.6, '35,6'), ('Craig 2004, 24 meses', 44.6, '44,6'), ('EPPIC, 18 meses', 40.0, '40')],
           60.0, 330, OCHRE,
           'Tabla 1 de la revisión. Al alta, sin medicación: 5,8 % en Craig y ninguno en el EPPIC. Los porcentajes de antipsicótico '
           'y de estabilizador no son excluyentes.',
           'conu06', pitch=14.5)
    return it


# ================================================================== Marchionatti et al. 2022, ensayos y trayectoria
def marc22(n, part):
    _sync()
    it = _lamina(
        n, part, 'Eficacia según la trayectoria: ocho ensayos (revisión sistemática, 2022)', 'RIESGO · ESTADIOS',
        _rel('E · P1166 (revisión sistemática registrada en PROSPERO, Porto Alegre, Psychiatry Research, 2022)',
             'conu06', 'vdma22'),
        'En ocho ensayos moderados por el número de episodios, la duración o el estadio, fármacos y psicoterapias pierden '
        'eficacia a medida que la enfermedad progresa.',
        'Revisión sistemática (P1166)',
        [('Búsqueda', 'PubMed, Embase y Web of Science hasta julio de 2021: 6.156 registros, 5.376 cribados, 56 a texto completo '
                      'y 8 ensayos; calidad de Jadad entre 3 y 5; sin metaanálisis.'),
         ('Medida', 'Siete ensayos usaron el número de episodios previos, uno además la duración y solo uno un modelo de '
                    'estadiaje; casi todos son análisis post hoc no diseñados para ello.'),
         ('Hallazgo', 'Pérdida de eficacia con la progresión en tres ensayos farmacológicos y cinco psicoterapéuticos; solo '
                      'Morriss (2016) planificó de antemano el análisis de moderación.'),
         ('Límites', 'Umbrales distintos (episodios totales frente a maníacos o mixtos) y escasa potencia; no permiten aún '
                     'recomendaciones adaptadas al estadio.'),
         ('Estado', 'Parcial: la dirección es constante, pero las pruebas son post hoc y heterogéneas (E2).', ESTADO['Parcial'])],
        'Ensayos incluidos y efecto de la trayectoria (P1166)',
        [('Ensayo', 524), ('Intervención y n', 650), ('Efecto de la trayectoria', 880)],
        [['Swann 1999', 'Litio, valproato o placebo; 154', 'Con ≥ 10 episodios, litio ≈ placebo'],
         ['Ketter 2006', 'Olanzapina frente a litio; 431', 'Ventaja solo con ≤ 2 episodios'],
         ['Tohen 2012', 'Olanzapina frente a litio', 'Ambos rinden menos con más episodios'],
         ['Reinares 2010', 'Psicoeducación a cuidadores; 113', 'Beneficio solo en el estadio I'],
         ['Colom 2010', 'Psicoeducación grupal; 120', 'Menos recaídas solo con < 7'],
         ['Scott 2006', 'TCC; 253', 'Eficaz solo con < 12 episodios'],
         ['Peters 2014', 'Psicoterapia intensiva; 205', 'Recupera antes con 1–9 que con > 20'],
         ['Morriss 2016', 'Psicoeducación frente a pares', 'Mejor con 1–7 episodios']],
        [dict(title='Psicoeducación', pill='E · P1166', body=[
            'En Colom, el tiempo enfermo solo se redujo con menos de 6 episodios y no hubo efecto alguno por encima de 14; en '
            'Reinares, el estadio se asignó con el modelo de Kapczinski.']),
         dict(title='Litio', pill='E · P1166', body=[
            'En Swann, con más de 10 episodios el litio no superó al placebo en la manía aguda y quedó por debajo del valproato.']),
         dict(title='Lectura', pill='I', body=[
            'Es la prueba clínica más directa de los estadios de la p. %d, aunque post hoc. La prescripción tras el primer '
            'episodio está en la p. %d.' % (pg_new('berk14'), pg_new('conu06'))])],
        'marc22')
    return it


# ================================================================== van der Markt et al. 2022, Dutch Bipolar Cohort
def vdma22(n, part):
    _sync()
    it = _lamina(
        n, part, 'Dos modelos de estadiaje en 1.396 pacientes con TB I (Países Bajos, 2022)', 'RIESGO · ESTADIOS',
        _rel('E · P1167 (estudio transversal de la Dutch Bipolar Cohort, 2011–2015, Bipolar Disorders, 2022)',
             'stagefindings', 'vinb17'),
        'Los factores asociados a un estadio más alto se solapan en un modelo por recurrencias y otro por función, pero la '
        'edad de inicio y el CI premórbido separan ambos ejes.',
        'Cohorte y modelos (P1167)',
        [('Muestra', '1.396 TB I (SCID-I), de 49 años de media y 57 % mujeres: 1.217 con estadio asignable en el modelo A y '
                     '1.203 en el B. Al ingreso, el 92,3 % tomaba litio y el 74,5 %, antipsicóticos.'),
         ('Modelo A', 'Berk (2007), por episodios y recurrencias: del estadio 0 al 4, con el 3c dividido en 5 o menos, 6 a 10 '
                      'y más de 10 episodios; el 4 es no recuperarse en el último año.'),
         ('Modelo B', 'Kapczinski (2009), por la función entre episodios: de la eutimia bien definida (I) a la incapacidad de '
                      'vivir de forma autónoma (IV), con la GAF y el trabajo del último año.'),
         ('Análisis', 'Regresión logística ordinal multivariable; pseudo-R² de Nagelkerke de 0,262 en el modelo A y de 0,122 '
                      'en el B. La adicción no se asoció con el estadio en ninguno.'),
         ('Estado', 'Parcial: transversal, ambulatorios eutímicos voluntarios; la polifarmacia sustituye a la resistencia (E4).',
          ESTADO['Parcial'])],
        'Asociación con un estadio más alto, OR (IC 95 %) (P1167)',
        [('Factor', 524), ('Modelo A', 790), ('Modelo B', 980)],
        [['Un progenitor afectado', '1,35 (1,04–1,75)', '1,55 (1,12–2,03)'],
         ['Abuso infantil', '1,46 (1,16–1,85)', '1,80 (1,41–2,30)'],
         ['Comorbilidad psiquiátrica', '1,69 (1,32–2,15)', '1,94 (1,51–2,50)'],
         ['Cuatro clases de fármacos', '3,00 (1,63–5,52)', '2,20 (1,18–4,09)'],
         ['Inicio / duración, por año', '0,97 / 1,04', 'No significativos'],
         ['CI premórbido, por punto', 'No significativo', '0,98']],
        [dict(title='Dos ejes', pill='E · P1167', body=[
            'El inicio precoz y la duración se asocian con más episodios, no con peor función; el CI premórbido, con la función '
            'y no con el número de episodios.']),
         dict(title='Carga familiar', pill='E · P1167', body=[
            'Tenía un progenitor afectado el 28,9 % y dos el 20,6 %; en el modelo A, dos progenitores no se asociaron con un '
            'estadio más alto (OR 1,00).']),
         dict(title='Lectura', pill='I', body=[
            'Apoya la validez de constructo de ambos modelos, no su valor predictivo. Qué cambia en cada fase está en la p. %d; '
            'el TB II en los estadios tempranos, en la p. %d.' % (pg_new('stagefindings'), pg_new('vinb17'))])],
        'vdma22')
    _extra(it, 401, 'Fármacos en uso al ingreso en el estudio, % (P1167)',
           [('Litio', 92.3, '92,3'), ('Antipsicóticos', 74.5, '74,5'), ('Antidepresivos', 52.9, '52,9'),
            ('Valproato', 28.3, '28,3')],
           100.0, 330, TEAL,
           'El número de clases en uso (litio, otro estabilizador, antipsicótico y antidepresivo) sirvió de indicador de '
           'resistencia; tres clases, '
           'OR 1,81 (A) y 1,88 (B).',
           'vdma22', pitch=14.5)
    return it


# ================================================================== Vinberg et al. 2017, TB I y TB II tempranos
def vinb17(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB II frente a TB I en los estadios tempranos (Copenhague, 2017)', 'RIESGO · ESTADIOS',
        _rel('E · P1168 (estudio naturalista transversal de la Clínica de Trastornos Afectivos de Copenhague, 2011–2015)',
             'vdma22', 'serr17'),
        'En los primeros años de enfermedad, el TB II se acompaña de más síntomas depresivos, peor función, más quejas '
        'cognitivas y más trastornos de la personalidad que el TB I.',
        'Clínica y medidas (P1168)',
        [('Muestra', '344 pacientes derivados tras el primero, segundo o tercer ingreso, o con inicio en los dos últimos años: '
                     '163 TB I y 181 TB II, de unos 32 años y con síntomas desde los 18 a 20.'),
         ('Medidas', 'SCID; HDRS-17 e YMRS; FAST para la función (deterioro si supera 11); CPFQ para las quejas cognitivas; '
                     'SAPAS como cribado de trastorno de la personalidad (3 o más).'),
         ('Ajuste', 'Por edad, sexo y HDRS, el TB II sigue asociado a peor FAST (B 4,99), a FAST > 11 (OR 2,2) y a trastorno de '
                    'la personalidad (OR 2,80); las quejas cognitivas quedan en tendencia.'),
         ('Robustez', 'Excluir a los nunca ingresados (47 % de los TB II y 15 % de los TB I) no cambia los resultados; la '
                      'medicación no se asoció con los desenlaces.'),
         ('Estado', 'Parcial: transversal y basado en autoinformes; parte de los TB II puede convertir a TB I (E4).',
          ESTADO['Parcial'])],
        'TB I y TB II al inicio de la enfermedad (P1168)',
        [('Medida', 524), ('TB I (163)', 800), ('TB II (181)', 980)],
        [['Mujeres', '58 %', '74 %'],
         ['Alguna vez ingresados', '85 %', '53 %'],
         ['HDRS-17, media', '8,0', '10,4'],
         ['FAST total, media', '17,5', '25,3'],
         ['FAST > 11 (deterioro)', '60 %', '80 %'],
         ['SAPAS > 3', '49 %', '70 %']],
        [dict(title='Afrontamiento', pill='E · P1168', body=[
            'El afrontamiento evitativo fue algo mayor en el TB II (26,8 frente a 24,9 en la CISS); la YMRS no difirió entre '
            'grupos.']),
         dict(title='Tratamiento', pill='E · P1168', body=[
            'Recibían litio el 53 % de los TB I y el 24 % de los TB II, y lamotrigina el 16 % y el 37 %, respectivamente.']),
         dict(title='Lectura', pill='I', body=[
            'Contradice la idea del TB II como forma leve ya desde el inicio; la misma carga reaparece en la morbilidad a largo '
            'plazo de la p. %d.' % pg_new('serr17')])],
        'vinb17')
    _extra(it, 401, 'FAST por dominio, media del TB II (TB I) (P1168)',
           [('Laboral', 6.9, '6,9 (6,0)'), ('Cognición', 6.6, '6,6 (4,6)'), ('Relaciones', 5.0, '5,0 (3,0)'),
            ('Autonomía', 3.1, '3,1 (2,1)')],
           10.0, 330, PURPLE,
           'Más puntuación, peor función. Las diferencias en cognición, relaciones y autonomía fueron significativas; la '
           'laboral, no.',
           'vinb17', pitch=14.5)
    return it


# ================================================================== Serra et al. 2017, morbilidad a largo plazo
def serr17(n, part):
    _sync()
    it = _lamina(
        n, part, 'Predictores tempranos de la morbilidad a largo plazo (Roma, 2017)', 'RIESGO · ESTADIOS',
        _rel('E · P1169 (cohorte clínica del Centro Lucio Bini de Roma, European Psychiatry, 2017)', 'vinb17', 'berk14'),
        'En 207 pacientes seguidos unos 19 años desde el primer episodio, el TB II pasa más tiempo enfermo y deprimido, y el '
        'tipo de primer episodio anticipa la polaridad posterior.',
        'Cohorte y modelos (P1169)',
        [('Muestra', '207 TB (111 TB I y 96 TB II) de unos 1.000 pacientes seguidos por A. Koukopoulos; diagnóstico DSM-IV-TR '
                     'confirmado con SCID; antecedentes recogidos de forma retrospectiva.'),
         ('Morbilidad', 'El 33,9 % del tiempo en riesgo con un episodio mayor: 28,4 % en el TB I y 40,2 % en el TB II. El tiempo '
                        'en manía fue similar (13,9 % y 14,2 %); el deprimido, no.'),
         ('Modelos', 'Más tiempo enfermo: TB II (b 10,4), comorbilidad (b 9,88) y pródromo largo. Más tiempo deprimido: TB II, '
                     'síndrome previo, comorbilidad y primera depresión agitada o psicótica.'),
         ('Dilución', 'El porcentaje de tiempo enfermo baja con más años de exposición, por eso se excluyó de los modelos; el '
                      'retraso del estabilizador pierde su efecto al ajustar por él.'),
         ('Estado', 'Parcial: una sola clínica experta y antecedentes retrospectivos con sesgo de recuerdo (E4).',
          ESTADO['Parcial'])],
        'Tiempo deprimido y cociente D/M (P1169)',
        [('Primer episodio o tipo', 524), ('% del tiempo deprimido', 770), ('Cociente D/M', 990)],
        [['Depresión agitada o psicótica', '29,6', '7,14'],
         ['Depresión simple', '20,3', '5,10'],
         ['Hipomanía', '23,6', '2,28'],
         ['Manía o episodio mixto', '11,6', '1,05'],
         ['TB I', '14,3', '1,96'],
         ['TB II', '26,1', '5,74']],
        [dict(title='Polaridad', pill='E · P1169', body=[
            'El cociente D/M fue 7,28 en el curso DMI y 1,37 en el MDI. En el modelo, lo predijeron el temperamento ansioso '
            '(b 7,25), el primer episodio depresivo (b 3,41) y el TB II.']),
         dict(title='Lo que no predice', pill='E · P1169', body=[
            'Los antecedentes familiares y los síntomas juveniles apenas predijeron la morbilidad; ni la total ni la depresiva '
            'se asociaron con los intentos de suicidio.']),
         dict(title='Lectura', pill='I', body=[
            'El TB II pasa un 42 %% más de tiempo enfermo, en línea con la carga temprana de la p. %d. Es morbilidad tratada, '
            'no historia natural.' % pg_new('vinb17')])],
        'serr17')
    _extra(it, 401, 'Cociente D/M según el temperamento (P1169)',
           [('Ansioso', 10.8, '10,8'), ('Ciclotímico o hipertímico', 3.26, '3,26'), ('Irritable', 1.51, '1,51'),
            ('Distímico', 1.05, '1,05')],
           12.0, 330, NAVY,
           'Cociente medio de los porcentajes individuales de tiempo deprimido y en manía. El temperamento ansioso multiplica '
           'por 7 a 10 el predominio depresivo.',
           'serr17', pitch=14.5)
    return it


for _f in (berk14, conu06, marc22, vdma22, vinb17, serr17):
    _f.nofix = True

PLACE = [('7', 'isbdtf', berk14), ('7', 'berk14', conu06), ('7', 'conu06', marc22), ('7', 'marc22', vdma22),
         ('7', 'vdma22', vinb17), ('7', 'vinb17', serr17)]
