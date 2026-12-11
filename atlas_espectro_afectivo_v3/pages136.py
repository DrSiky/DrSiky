"""Atlas v4.58 · depresión bipolar frente a unipolar, lote 9: conversión y depresión juvenil (P1078–P1083).

Seis láminas con la ficha común (pages48). Dos en el cap. 6, tras convmark: predictores de la conversión de la depresión
mayor al TB en una cohorte hospitalaria china (P1078, 2022) y en la cohorte comunitaria EDSP de Múnich (P1079, 2016).
Cuatro en el cap. 7, tras pedmrs: transmisión familiar en hijos de padres bipolares o unipolares (P1080, 2013), depresión
bipolar frente a unipolar en jóvenes (P1081, 2017), subgrupo de depresión remitida con síntomas maníacos de por vida
(P1082, 2018) y mapa bibliométrico de la diferenciación en adolescentes (P1083, 2023, marco).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Xu et al. 2022
def xu22(n, part):
    _sync()
    it = _lamina(
        n, part, 'Conversión tras un ingreso por depresión: clínica y genes circadianos (2022)', 'CURSO · CONVERSIÓN',
        'E · P1078 (cohorte hospitalaria de Nankín seguida 5 años y modelo predictivo, Frontiers in Psychiatry, 2022) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('conversion'), pg_new('convmark')),
        'De 299 pacientes ingresados por depresión mayor y localizados a los cinco años, el 12,7 % había virado; la edad de '
        'inicio fue el único predictor clínico independiente.',
        'Diseño y resultados (P1078)',
        [('Cohorte', '500 ingresados con un primer diagnóstico de depresión mayor (DSM-IV, 15 a 65 años, HDRS-17 de 18 o más); a '
                     'los cinco años se localizó a 299, y 38 cumplían el criterio de conversión.'),
         ('Conversión', 'Una puntuación YMRS mayor de 6 en el seguimiento, confirmada por dos psiquiatras; no se exigió un '
                        'episodio maníaco o hipomaníaco completo.'),
         ('Comparación', '68 bipolares (38 conversores y 34 casos retrospectivos, menos 4 sin ADN válido) frente a 70 '
                         'unipolares estables elegidos al azar; se genotiparon 59 polimorfismos de seis genes circadianos.'),
         ('Predictor', 'Solo la edad de inicio quedó en la regresión logística: OR 0,950 por año (0,927 a 0,974), es decir, '
                       'más riesgo cuanto más temprano empieza la depresión.'),
         ('Estado', 'Parcial. Centro único, un 40 % de pérdidas y grupo bipolar en parte retrospectivo; el modelo no tiene '
                    'validación externa (E4).', ESTADO['Parcial'])],
        'Perfil clínico de los dos grupos (P1078, tabla 1)',
        [('Variable', 524), ('Unipolar (70)', 800), ('Bipolar (68)', 920), ('p', 1040)],
        [['Edad de inicio (años)', '46,0', '32,8', '< 0,001'],
         ['Varones', '18', '28', '0,054'],
         ['Síntomas psicóticos', '3', '11', '0,021'],
         ['Intento de suicidio', '47', '33', '0,027']],
        [dict(title='Genes', pill='E · P1078', body=[
            'Once polimorfismos de CLOCK, ARNTL, CSNK1E y PER1 a PER3 superaron la selección; añadidos al modelo clínico no '
            'mejoraron el área bajo la curva (0,779 frente a 0,792), aunque sí la reclasificación neta (0,185).']),
         dict(title='Paradoja', pill='E · P1078', body=[
            'El intento de suicidio fue más frecuente en el grupo unipolar y aun así entró en el modelo clínico con el sexo y '
            'los ingresos: son variables de ajuste, no predictores independientes.']),
         dict(title='Lectura', pill='I', body=[
            'Confirma, en una muestra hospitalaria asiática, el peso de la edad de inicio que recogen las cohortes de conversión '
            '(p. %d); el componente genético sigue siendo exploratorio.' % pg_new('conversion')])],
        'xu22')
    _extra(it, 405, 'Capacidad discriminativa de los modelos (P1078)',
           [('Modelo clínico (AUC)', 0.792, '0,792'), ('Clínico y 11 polimorfismos (AUC)', 0.779, '0,779'),
            ('Validación cruzada quíntuple (AUC)', 0.767, '0,767'), ('Precisión en la validación cruzada', 0.71, '71 %')],
           1.0, 330, PURPLE,
           'La prueba de DeLong no halló diferencia entre los dos modelos (p 0,805). La validación es interna, sobre la misma '
           'muestra de 138 pacientes.',
           'xu22')
    return it


# ================================================================== Pfennig et al. 2016 (EDSP)
def pfen16(n, part):
    _sync()
    it = _lamina(
        n, part, 'La depresión que precede a la hipomanía: la cohorte EDSP (2016)', 'CURSO · CONVERSIÓN',
        'E · P1079 (cohorte comunitaria prospectiva de Múnich, 3.021 jóvenes seguidos 10 años, Acta Psychiatrica '
        'Scandinavica, 2016) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('xu22'), pg_new('convmark')),
        'En la comunidad, la primera depresión de quienes después tendrán hipomanía o manía es más grave, más culpógena y peor '
        'por la mañana, sin rasgos atípicos.',
        'Diseño y resultados (P1079)',
        [('Cohorte', 'Early Developmental Stages of Psychopathology: 3.021 adolescentes y jóvenes de 14 a 24 años en 1995, '
                     'entrevistados hasta cuatro veces en 10 años con el M-CIDI por psicólogos clínicos.'),
         ('Grupos', 'De 976 con un episodio depresivo sin antecedente de (hipo)manía, 35 viraron después (16 a hipomanía y 19 a '
                    'manía); se compararon con 659 unipolares con dos episodios o más.'),
         ('Ajuste', 'Odds ratio ajustadas por sexo, edad, edad de inicio y trastorno afectivo de los padres, sobre el episodio '
                    'más grave de la primera oleada con depresión.'),
         ('Sin diferencia', 'Hipersomnia, hiperfagia y alteración psicomotora; tampoco la ideación suicida aislada (OR 1,28) ni '
                            'los antecedentes de ansiedad, sustancias o TDAH.'),
         ('Estado', 'Parcial. Muestra comunitaria representativa y prospectiva, pero solo 35 conversores y seguimiento hasta '
                    'los 34 años como máximo (E4).', ESTADO['Parcial'])],
        'Síntomas del episodio inicial (P1079, tabla 3)',
        [('Síntoma', 524), ('Conversores', 800), ('Unipolares', 920), ('OR', 1040)],
        [['Peor por la mañana', '85,4 %', '56,6 %', '4,30'],
         ['Pérdida completa de placer', '56,2 %', '31,4 %', '2,53'],
         ['Inutilidad o culpa excesiva', '80,1 %', '56,2 %', '2,52'],
         ['Reactividad del ánimo', '43,9 %', '68,6 %', '0,40']],
        [dict(title='Suicidalidad', pill='E · P1079', body=[
            'Lo significativo fue el criterio compuesto de pensamientos de muerte, ideación, plan o intento (73,7 frente a '
            '50,0 %; OR 2,31); los intentos solos fueron 17,9 frente a 5,2 %, sin alcanzar significación.']),
         dict(title='Perfil', pill='E · P1079', body=[
            'Los conversores tenían menos estudios (nivel bajo, 27,2 frente a 7,8 %), sin diferencias por sexo ni por edad. Los '
            'autores concluyen que el perfil es más grave, pero inespecífico.']),
         dict(title='Lectura', pill='I', body=[
            'Menor reactividad y variación diurna, sin hipersomnia ni hiperfagia, dibujan un episodio inicial de tipo '
            'melancólico; en la cohorte hospitalaria de la p. %d pesó, en cambio, la edad de inicio.' % pg_new('xu22')])],
        'pfen16')
    _extra(it, 401, 'Odds ratio ajustadas del episodio inicial (P1079)',
           [('Peor por la mañana', 4.30, '4,30'), ('Pérdida completa de placer', 2.53, '2,53'),
            ('Inutilidad o culpa excesiva', 2.52, '2,52'), ('Muerte, ideación, plan o intento', 2.31, '2,31'),
            ('Hipersomnia', 0.75, '0,75'), ('Reactividad del ánimo', 0.40, '0,40')],
           5.0, 330, TEAL,
           'Una odds ratio menor de 1 indica que el síntoma era más propio del curso unipolar. La hipersomnia no difirió '
           '(27,4 frente a 30,9 %).',
           'pfen16', pitch=14.5)
    return it


# ================================================================== Oquendo et al. 2013
def oqu13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Padres bipolares o unipolares: el riesgo afectivo de los hijos (2013)', 'RIESGO · FAMILIAR',
        'E · P1080 (cohorte familiar de Nueva York y Pittsburgh, 320 progenitores y 679 hijos, Bipolar Disorders, 2013) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_old(82), pg_new('barrisk')),
        'Los hijos de un progenitor bipolar no tuvieron más trastornos afectivos que los de uno unipolar; pesaron más el abuso '
        'sexual, la agresividad impulsiva y el inicio temprano del progenitor.',
        'Diseño y resultados (P1080)',
        [('Muestra', '320 progenitores con un trastorno afectivo (234 con depresión mayor y 86 del grupo bipolar) y sus 679 '
                     'hijos; en los hijos, 35 trastornos bipolares y 125 depresiones mayores.'),
         ('Grupo bipolar', '42 TB I, 28 TB II y 16 unipolares con un familiar de primer grado bipolar, agrupados como carga '
                           'bipolar; casi la mitad de todos los progenitores había intentado suicidarse.'),
         ('Método', 'SCID en los hijos adultos y K-SADS-PL de 10 a 18 años; regresión de Cox con un término de fragilidad '
                    'para los hermanos.'),
         ('Resultado', 'Progenitor bipolar frente a unipolar: HR 0,92 (0,58 a 1,47) para cualquier trastorno afectivo del hijo y '
                       '1,53 (0,51 a 4,61) para el TB; tampoco difirieron los trastornos externalizantes.'),
         ('Estado', 'Parcial. Cohorte grande y de dos centros, pero con pocos hijos bipolares, muchos intentos de suicidio '
                    'en los progenitores y sin corrección por comparaciones múltiples (E4).', ESTADO['Parcial'])],
        'Qué predijo el trastorno del hijo (P1080, razones de riesgo)',
        [('Factor', 524), ('Afectivo', 860), ('Bipolar', 1000)],
        [['Progenitor bipolar (frente a unipolar)', '0,92', '1,53'],
         ['Abuso sexual del hijo', '2,09', '6,03'],
         ['Agresividad impulsiva del hijo', '1,75', '2,02'],
         ['Sexo femenino del hijo', '1,64', '—']],
        [dict(title='Inicio', pill='E · P1080', body=[
            'Cada año de retraso en el inicio del trastorno del progenitor redujo el riesgo afectivo del hijo (HR 0,98): según los '
            'autores, una década antes supone en torno a un 29 % más de riesgo.']),
         dict(title='Adversidad', pill='E · P1080', body=[
            'El abuso sexual referido por el progenitor elevó el riesgo de trastornos externalizantes (1,70) y de ansiedad o '
            'consumo (1,48) en los hijos; el del hijo multiplicó por seis el de TB (2,08 a 17,45).']),
         dict(title='Lectura', pill='I', body=[
            'La carga afectiva familiar se transmite con independencia del polo del progenitor, como sugieren las cohortes de '
            'hijos de alto riesgo (p. %d); el maltrato modula ese riesgo.' % pg_old(82)])],
        'oqu13')
    _extra(it, 405, 'Razón de riesgo de trastorno bipolar en el hijo (P1080)',
           [('Abuso sexual del hijo', 6.03, '6,03'), ('Agresividad impulsiva', 2.02, '2,02'),
            ('Progenitor bipolar', 1.53, '1,53'), ('Referencia (sin el factor)', 1.0, '1,00')],
           7.0, 330, NAVY,
           'El intervalo del abuso sexual va de 2,08 a 17,45, y el del progenitor bipolar, de 0,51 a 4,61. Hubo 35 hijos con TB, '
           'una cifra que limita la precisión.',
           'oqu13')
    return it


# ================================================================== Diler et al. 2017
def diler17(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión bipolar o unipolar en la juventud: qué las separa (2017)', 'RIESGO · DEPRESIÓN JUVENIL',
        'E · P1081 (análisis post hoc de las cohortes COBY y de depresión unipolar de Pittsburgh, 89 jóvenes, Journal of Child '
        'and Adolescent Psychopharmacology, 2017) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('bpnosyouth'), pg_new('kidmania')),
        'En plena depresión, los jóvenes bipolares se distinguieron menos por la depresión que por los síntomas maníacos '
        'subumbral: habla acelerada, distraibilidad e hiperactividad motora.',
        'Diseño y resultados (P1081)',
        [('Muestra', '30 jóvenes con TB (15 TB I, 9 TB II y 6 no especificados) en un episodio depresivo mayor sin rasgos mixtos '
                     'DSM-IV, frente a 59 con depresión unipolar que no viraron en 12 años.'),
         ('Método', 'Ítems de depresión y de manía de la K-SADS; corrección por comparaciones múltiples y ajuste por edad, '
                    'comorbilidad e historia familiar.'),
         ('Depresión', 'La gravedad total fue igual (22,7 frente a 21,5); separaron la reactividad del ánimo, las autolesiones '
                       'no suicidas y, en sentido inverso, los dolores físicos.'),
         ('Manía', 'Síntomas maníacos subumbral: 8,4 frente a 1,7 de media; todos más altos en el grupo bipolar salvo la '
                   'actividad dirigida a metas.'),
         ('Estado', 'Parcial. Muestras de investigación y diseño post hoc; el grupo unipolar era más joven (11,8 frente a 15,4 '
                    'años) y el bipolar, pequeño (E4).', ESTADO['Parcial'])],
        'Síntomas que mejor discriminaron (P1081)',
        [('Síntoma', 524), ('Odds ratio', 860), ('Índice c', 1000)],
        [['Distraibilidad', '37,8', '0,81'],
         ['Habla acelerada', '28,9', '0,81'],
         ['Autolesiones no suicidas', '17,2', '0,75'],
         ['Reactividad del ánimo', '9,7', '0,74']],
        [dict(title='Inverso', pill='E · P1081', body=[
            'Los dolores físicos (OR 0,1) y la irritabilidad depresiva (OR 0,1) fueron más propios de la depresión unipolar; la '
            'hiperactividad motora no tuvo odds ratio estimable (cuasiseparación) y su índice c fue de 0,81.']),
         dict(title='Contexto', pill='E · P1081', body=[
            'El grupo bipolar tenía más TDAH (53 frente a 10 %), ansiedad (63 frente a 26 %), psicosis y familiares con manía; '
            'la historia familiar no mejoró la predicción.']),
         dict(title='Lectura', pill='I', body=[
            'Los síntomas maníacos subumbral que definen el TB no especificado juvenil (p. %d) ya se ven en plena depresión: '
            'preguntarlos forma parte de evaluar a un joven deprimido.' % pg_new('bpnosyouth')])],
        'diler17')
    _extra(it, 401, 'Frecuencias en los dos grupos (P1081, tabla 1)',
           [('Síntomas psicóticos: bipolar', 40.0, '40,0 %'), ('Síntomas psicóticos: unipolar', 8.6, '8,6 %'),
            ('Familiares con manía: bipolar', 50.0, '50 %'), ('Familiares con manía: unipolar', 17.0, '17 %'),
            ('TDAH: bipolar', 53.3, '53,3 %'), ('TDAH: unipolar', 10.3, '10,3 %')],
           100.0, 330, RED,
           'Familiares de primer y segundo grado. Las tres diferencias son significativas, pero el grupo bipolar solo tiene 30 '
           'jóvenes.',
           'diler17', pitch=14.5)
    return it


# ================================================================== Kling et al. 2018
def kling18(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión remitida con síntomas maníacos de por vida (2018)', 'RIESGO · DEPRESIÓN JUVENIL',
        'E · P1082 (estudio transversal exploratorio, 78 jóvenes de Chicago y Ann Arbor, Bipolar Disorders, 2018) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('diler17'), pg_new('lability21')),
        'Entre jóvenes con depresión mayor remitida, la escala MOODS-SR delimitó un subgrupo con síntomas maníacos de por vida, '
        'más impulsivo y neurótico: un posible fenotipo de riesgo bipolar.',
        'Diseño y resultados (P1082)',
        [('Muestra', '78 jóvenes de 18 a 23 años con depresión mayor remitida o sanos; MOODS-SR de 161 ítems sobre toda la vida, '
                     'con seis factores depresivos y nueve maníacos.'),
         ('Grupos', 'K-medias en tres conglomerados: mínimo (31, casi todos sanos), moderado (34, perfil unipolar) y grave '
                    '(13, síntomas depresivos y maníacos de por vida).'),
         ('Grave', 'Frente al moderado, más activación psicomotora (9,5 frente a 3,0), autoestima inflada, euforia e '
                   'irritabilidad mixta, con igual ánimo depresivo y suicidalidad.'),
         ('Rasgos', 'Impulsividad de 60,1 frente a 49,0 y neuroticismo de 107 frente a 82; mejor reconocimiento facial del '
                    'miedo y de la ira, y menor conectividad del estriado ventral con la corteza frontal.'),
         ('Estado', 'Sin probar. Análisis secundario de una muestra de conveniencia, transversal y sin seguimiento que compruebe '
                    'la conversión (E4).', ESTADO['Sin probar'])],
        'Moderado frente a grave (P1082, puntuaciones medias)',
        [('Medida', 524), ('Moderado (34)', 860), ('Grave (13)', 1000)],
        [['Activación psicomotora', '2,97', '9,54'],
         ['Autoestima inflada', '0,91', '3,23'],
         ['Ánimo depresivo', '16,29', '16,92'],
         ['Episodios depresivos', '1,71', '2,92']],
        [dict(title='Cognición', pill='E · P1082', body=[
            'Sin diferencias en inhibición (Go/No-Go), flexibilidad, fluencia ni procesamiento de la recompensa; solo el '
            'reconocimiento de caras con miedo o ira fue mejor en el grupo grave.']),
         dict(title='Familia', pill='E · P1082', body=[
            'La historia familiar afectiva no difirió de forma significativa (6 de 12 en el grave frente a 12 de 32 en el '
            'moderado) y fue casi toda de depresión mayor.']),
         dict(title='Lectura', pill='I', body=[
            'Como en la depresión juvenil de la p. %d, lo que separa es la carga maníaca subumbral, no la depresiva; sin '
            'seguimiento, el subgrupo es una hipótesis.' % pg_new('diler17')])],
        'kling18')
    _extra(it, 401, 'Neuroticismo y funcionamiento por conglomerado (P1082)',
           [('Neuroticismo: mínimo', 71.7, '71,7'), ('Neuroticismo: moderado', 82.0, '82,0'),
            ('Neuroticismo: grave', 107.2, '107,2'), ('GAF: mínimo', 91.5, '91,5'),
            ('GAF: moderado', 82.5, '82,5'), ('GAF: grave', 77.7, '77,7')],
           120.0, 330, PURPLE,
           'El funcionamiento global (GAF) desciende del grupo mínimo al grave, en paralelo al número de episodios depresivos '
           '(0,15, 1,71 y 2,92).',
           'kling18', pitch=14.5)
    return it


# ================================================================== Yang et al. 2023
def yang23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Bipolar o unipolar en la adolescencia: veinte años de estudios (2023)', 'RIESGO · DEPRESIÓN JUVENIL',
        'E · P1083 (análisis bibliométrico de 148 publicaciones de 2004 a 2023 con síntesis narrativa, Frontiers in Human '
        'Neuroscience, 2023) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('diler17'), pg_new('oqu13')),
        'El campo de la diferenciación entre depresión bipolar y unipolar en adolescentes crece desde 2012 y se ordena en '
        'cuatro frentes: clínica, genética, neuroimagen y marcadores en sangre.',
        'Mapa del campo (P1083)',
        [('Corpus', 'Web of Science, 2004 a marzo de 2023: 148 trabajos (115 artículos y 29 revisiones), un tercio publicados '
                    'entre 2020 y 2022.'),
         ('Quién', 'Estados Unidos lidera (73 trabajos), seguido de Australia (32) e Inglaterra (24); Birmaher, Scott y Berk '
                   'son los autores más productivos, y J Affect Disord, la revista con más trabajos.'),
         ('Temas', 'Los conglomerados de palabras clave giran sobre la conectividad cerebral, la clínica, la conducta '
                   'suicida, los pródromos, el maltrato infantil y las variantes genéticas comunes.'),
         ('Más citado', 'Los criterios de alto riesgo bipolar (BAR) de Bechdolf, de 2014, y los precursores de la manía en '
                        'hijos de bipolares (Axelson, 2015).'),
         ('Estado', 'Marco. Bibliometría limitada a una base de datos, con revisión narrativa no sistemática (E6); muchos '
                    'de los estudios que resume son pequeños.', ESTADO['Marco'])],
        'Lo que propone cada frente (P1083)',
        [('Frente', 524), ('Hallazgo que recoge', 700)],
        [['Clínica', 'Comorbilidad, autolesiones, síntomas maníacos subumbral; poca especificidad'],
         ['Genética', 'Heredabilidad: TB 60–80 %, TDM 30–50 %; el PRS bipolar predice la transición'],
         ['Neuroimagen', 'Menor actividad del cingulado anterior en tareas emocionales en el TB'],
         ['Sangre', 'PCR e IL-6 más altas en el TB de primer episodio (35 frente a 29)']],
        [dict(title='Psicosis', pill='E · P1083', body=[
            'La psicosis como marcador bipolar es inconsistente en adolescentes: la diferencia de 40 frente a 8,6 % del '
            'estudio de Diler de 2017 no se replicó en el estudio de Cui de 2022.']),
         dict(title='Sangre', pill='E · P1083', body=[
            'Un modelo de cuatro análisis rutinarios (bilirrubina directa, LDH, T3 libre y PCR) logró una identificación '
            'moderada en validación externa; también se describen más glucosa, ácido úrico y LDH en el TB.']),
         dict(title='Lectura', pill='I', body=[
            'Sirve de mapa más que de prueba: lo clínico (p. %d) y lo familiar (p. %d) siguen siendo lo más sólido; los '
            'marcadores biológicos no tienen aún uso diagnóstico.' % (pg_new('diler17'), pg_new('oqu13'))])],
        'yang23')
    _extra(it, 405, 'Publicaciones por país, 2004–2023 (P1083)',
           [('Estados Unidos', 73.0, '73'), ('Australia', 32.0, '32'), ('Inglaterra', 24.0, '24'), ('China', 22.0, '22')],
           80.0, 330, TEAL,
           'Un trabajo puede contar para varios países. Estados Unidos concentra además la mayor centralidad de la red de '
           'colaboración (0,53).',
           'yang23')
    return it


for _f in (xu22, pfen16, oqu13, diler17, kling18, yang23):
    _f.nofix = True

PLACE = [('6', 'convmark', xu22), ('6', 'xu22', pfen16),
         ('7', 'pedmrs', oqu13), ('7', 'oqu13', diler17), ('7', 'diler17', kling18), ('7', 'kling18', yang23)]
