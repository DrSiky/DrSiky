"""Atlas v4.63 · curso de las fases y polaridad dominante, lote 2: secuencias del ciclo (P1103–P1107).

Cinco láminas con la ficha común (pages48), en el cap. 6 tras la lámina de transiciones: los cinco cursos de Kukopulos
(P1103, 1980), DMI frente a MDI en 855 pacientes con metaanálisis de respuesta (P1104, 2013), ciclos en 806 pacientes de
Turín (P1105, 2021), curso bifásico en el TB II ambulatorio (P1106, 2006) y desenlace del episodio puro frente al mixto o
ciclante en el estudio colaborativo del NIMH (P1107, 1986).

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


# ================================================================== Kukopulos et al. 1980
def kuk80(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclo maníaco-depresivo: cinco cursos y cambios por tratamiento (1980)', 'CURSO · SECUENCIAS I',
        'E · P1103 (serie clínica longitudinal de 434 bipolares, Roma y Cagliari, Pharmakopsychiatrie, 1980) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('cycperugi'), pg_new('rapidcyc')),
        'En 434 bipolares seguidos de 1963 a 1979, cuatro secuencias dominaban el curso; los tratamientos, sobre todo los '
        'antidepresivos, lo aceleraban hacia la circularidad.',
        'Diseño y resultados (P1103)',
        [('Muestra', '434 bipolares (256 mujeres) del Centro Lucio Bini y del hospital Belvedere Montello; 4,5 años de '
                     'observación directa y 13,4 retrospectiva. El curso se asigna por las cuatro últimas fases.'),
         ('Definiciones', 'Ciclo: dos episodios seguidos de polaridad opuesta. Intervalo libre: más de un mes sin síntomas. '
                          'Ciclos rápidos: dos o más ciclos al año, umbral distinto del actual de cuatro episodios.'),
         ('MDI y DMI', 'MDI: manía grave (ingreso en el 85 %), paso gradual a una depresión moderada e inhibida y luego '
                       'intervalo. DMI: depresión grave y ansiosa, viraje brusco a hipomanía (78 %) y luego intervalo.'),
         ('Litio', 'Bueno en el MDI (61 % estables desde el primer año), en el curso irregular y en el circular de ciclos '
                   'largos (57 %); peor en el DMI y muy pobre en los ciclos rápidos con antidepresivos (16 %).'),
         ('Estado', 'Parcial. Serie de un solo grupo, en parte retrospectiva, sin control ni estadística inferencial; la '
                    'relación con los antidepresivos es temporal, no una causalidad probada (E4).', ESTADO['Parcial'])],
        'Tipos de curso en 434 pacientes (P1103, tabla 1)',
        [('Curso', 524), ('n', 790), ('Mujeres', 900), ('TB II', 1020)],
        [['Manía, depresión, intervalo (MDI)', '119', '66', '18'],
         ['Depresión, manía, intervalo (DMI)', '106', '65', '83'],
         ['Irregular', '39', '24', '8'],
         ['Circular de ciclos largos', '83', '40', '47'],
         ['Circular de ciclos rápidos', '87', '61', '71']],
        [dict(title='Antidepresivos', pill='E · P1103', body=[
            'En 59 pacientes con episodios previos sin antidepresivos, el curso se volvió circular tras introducirlos (37 en el '
            'primer año); 40 pasaron a ciclos rápidos y 28 tenían antes un curso DMI.']),
         dict(title='Sin antidepresivos', pill='E · P1103', body=[
            'De 21 cicladores rápidos que pasaron las depresiones con litio y sin antidepresivos, 15 se estabilizaron; de 15 '
            'que empezaron el litio y los dejaron a la vez, 13 respondieron bien.']),
         dict(title='Lectura', pill='I', body=[
            'La hipótesis de los autores, que el litio previene la depresión al suprimir la manía, se contrasta con 855 '
            'pacientes en la p. %d.' % pg_new('kouk13')])],
        'kuk80')
    _extra(it, 401, 'Respuesta al litio según el curso (P1103)',
           [('MDI: estables desde el año 1', 61.0, '61 %'), ('Circular largo: buena', 57.0, '57 %'),
            ('DMI: profilaxis en el año 1', 33.3, 'un tercio'), ('Rápido con antidepresivo', 16.0, '16 %'),
            ('Rápido sin antidepresivo', 71.4, '15 de 21')],
           100.0, 330, PURPLE,
           'Criterios de respuesta distintos según el grupo; cifras descriptivas, sin comparación estadística.',
           'kuk80', pitch=14.5)
    return it


# ================================================================== Koukopoulos et al. 2013
def kouk13(n, part):
    _sync()
    it = _lamina(
        n, part, 'DMI frente a MDI: 855 pacientes y metaanálisis de respuesta (2013)', 'CURSO · SECUENCIAS II',
        'E · P1104 (cohorte clínica de 855 pacientes y metaanálisis de seis estudios, Journal of Affective Disorders, 2013) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kuk80'), pg_new('firstep')),
        'En 855 pacientes, las secuencias DMI y MDI fueron igual de frecuentes, pero con estabilizadores el DMI pasó más tiempo '
        'enfermo, sobre todo deprimido.',
        'Diseño y resultados (P1104)',
        [('Muestra', '855 pacientes con TB I (495) o TB II (360) de los centros Lucio Bini de Roma y Cagliari, 1990–2012; 18 '
                     'años de enfermedad y 9,5 ciclos de media, con gráficas vitales.'),
         ('Secuencias', 'Irregular 17,4 %, depresión mayor e hipomanía 15,0 %, manía y depresión mayor 14,6 %, depresión mayor '
                        'y manía 11,6 %, ciclación rápida 9,6 %. DMI 27,2 % y MDI 29,8 % (p 0,22).'),
         ('Primer episodio', 'Depresivo o ansioso en el 91,2 % de los DMI y en el 47,3 % de los MDI; en el modelo '
                             'multivariante, OR 9,34 (4,95–17,6) para el DMI. El TB II añadió un OR de 1,73.'),
         ('Metaanálisis', 'Seis estudios de 1980 a 2013: la respuesta fue peor en el DMI en todos, con una diferencia '
                          'combinada del 29 % (18–40) y un NNT de 3,4. Los cinco primeros, solo con litio.'),
         ('Estado', 'Parcial. Asociación repetida en seis series, pero con tratamientos no aleatorizados, datos en parte '
                    'retrospectivos y criterios de respuesta distintos entre estudios (E4).', ESTADO['Parcial'])],
        'DMI frente a MDI (P1104, tabla 2)',
        [('Medida', 524), ('DMI (234)', 840), ('MDI (255)', 1000)],
        [['Mujeres', '63,4 %', '51,8 %'],
         ['TB II', '57,9 %', '34,9 %'],
         ['Abuso de sustancias', '19,3 %', '34,8 %'],
         ['Tiempo enfermo sin estabilizador', '27,3 %', '28,5 %'],
         ['Tiempo enfermo con estabilizador', '31,0 %', '20,4 %'],
         ['Tiempo deprimido con estabilizador', '21,1 %', '12,7 %']],
        [dict(title='Sin tratamiento, igual', pill='E · P1104', body=[
            'Antes del estabilizador, el tiempo enfermo fue igual, aunque el MDI pasaba más tiempo en manía (10,2 frente a '
            '4,6 %). Los autores leen la secuencia como marcador de respuesta, no de historia natural.']),
         dict(title='Dos depresiones', pill='E6 · P1104', body=[
            'Para los autores, la depresión del MDI es anérgica y poco ansiosa; la del DMI, grave, ansiosa, agitada e insomne, '
            'con más riesgo suicida, y la tratarían con estabilizadores o antipsicóticos antes que con antidepresivos.']),
         dict(title='Lectura', pill='I', body=[
            'El primer episodio anticipa la secuencia igual que anticipa la polaridad (p. %d). Con estabilizador, ambos grupos '
            'pasaron más tiempo deprimidos que en manía.' % pg_new('firstep')])],
        'kouk13')
    _extra(it, 401, 'Diferencia de respuesta, DMI frente a MDI (P1104, tabla 4)',
           [('Kukopulos 1980', 29.0, '29 %'), ('Grof 1987', 39.0, '39 %'), ('Haag 1987', 42.0, '42 %'),
            ('Maj 1989', 42.0, '42 %'), ('Faedda 1991', 23.0, '23 % (ns)'), ('Koukopoulos 2013', 14.0, '14 %')],
           50.0, 330, PURPLE,
           'Diferencia combinada 29 % (18–40), con efectos aleatorios; Faedda 1991 no alcanzó significación.',
           'kouk13', pitch=14.5)
    return it


# ================================================================== Teobaldi et al. 2021
def teob21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclos MDI y DMI en 806 pacientes de Turín: perfiles clínicos (2021)', 'CURSO · SECUENCIAS III',
        'E · P1105 (estudio transversal retrospectivo de 806 pacientes, Psychopathology, 2021) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('kouk13'), pg_new('firstep')),
        'En 806 pacientes de Turín, la mitad tenía un curso irregular; el MDI duplicó al DMI y el polo de inicio fue el mejor '
        'predictor de la secuencia.',
        'Diseño y resultados (P1105)',
        [('Muestra', '806 pacientes con TB I (42,4 %) o TB II (56,1 %) de dos hospitales universitarios de Turín, 2006–2017, '
                     'seguidos al menos seis meses; secuencia según la mayoría de los ciclos desde el inicio.'),
         ('Distribución', 'Irregular 50,3 %, MDI 31,5 %, DMI 16 %, circular continuo 1,2 % y ciclación rápida 1 %. Los autores '
                          'atribuyen las dos últimas cifras a usar pocos antidepresivos y a corregir el tiroides.'),
         ('Modelo', 'El MDI se asoció a inicio maníaco (OR 6,85; 2,21–21,27), sexo masculino (1,44), TB I (1,50), menor edad '
                    'del primer contacto y menos uso actual de valproato, carbamazepina o lamotrigina.'),
         ('Litio', 'MDI: más litio actual (69,2 frente a 56,2 %) y más meses de litio previo (71,6 frente a 35,2); DMI: más '
                   'litio abandonado (38,3 frente a 25,8 %). La mejor respuesta se infiere, no se mide.'),
         ('Estado', 'Parcial. Transversal y retrospectivo, sin tiempo en episodio ni escalas; la mitad de la muestra es '
                    'irregular y heterogénea, y el propio estudio se declara exploratorio (E4).', ESTADO['Parcial'])],
        'MDI frente a DMI (P1105, tabla 2)',
        [('Medida', 524), ('MDI (254)', 840), ('DMI (129)', 1000)],
        [['Inicio (hipo)maníaco', '61,0 %', '7,1 %'],
         ['Primer diagnóstico de TDM', '45,7 %', '80,8 %'],
         ['Edad al diagnóstico de TB', '40,4 años', '45,6 años'],
         ['Enfermedad sin tratar', '12,1 años', '15,6 años'],
         ['Ingresos involuntarios', '34,9 %', '17,3 %'],
         ['Intentos de suicidio', '22,1 %', '27,9 % (ns)']],
        [dict(title='Perfil MDI', pill='E · P1105', body=[
            'Más varones y TB I, primer episodio (hipo)maníaco a los 30,5 años frente a 36,5 en el DMI, más episodios maníacos '
            '(1,8 frente a 0,8) y el doble de ingresos involuntarios.']),
         dict(title='Perfil DMI', pill='E · P1105', body=[
            'Dos tercios de mujeres y tres cuartos de TB II; ocho de cada diez recibieron primero un diagnóstico de depresión '
            'mayor, con cinco años más hasta el diagnóstico de TB y el primer estabilizador.']),
         dict(title='Lectura', pill='I', body=[
            'Coincide con Roma y Cagliari (p. %d) en sexo, tipo y polo de inicio; difiere en el abuso de sustancias, que aquí '
            'no se asoció a ninguna secuencia (13 frente a 14 %%).' % pg_new('kouk13')])],
        'teob21')
    _extra(it, 401, 'Secuencias en dos cohortes italianas (P1104, P1105)',
           [('MDI · Roma y Cagliari', 29.8, '29,8 %'), ('MDI · Turín', 31.5, '31,5 %'),
            ('DMI · Roma y Cagliari', 27.2, '27,2 %'), ('DMI · Turín', 16.0, '16,0 %'),
            ('Irregular · Roma y Cagliari', 17.4, '17,4 %'), ('Irregular · Turín', 50.3, '50,3 %')],
           60.0, 330, TEAL,
           'Roma y Cagliari cuentan episodios menores y trece secuencias; Turín, cinco cursos amplios: las cifras no son '
           'directamente comparables.',
           'teob21', pitch=14.5)
    return it


# ================================================================== Benazzi y Akiskal 2006
def ben06(n, part):
    _sync()
    it = _lamina(
        n, part, 'Curso bifásico en el TB II ambulatorio: Baillarger y Falret (2006)', 'CURSO · SECUENCIAS IV',
        'E · P1106 (estudio transversal de 206 pacientes con TB II, Journal of Affective Disorders, 2006) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('kuk80'), pg_new('kouk13')),
        'En 206 pacientes con TB II ambulatorio, el 80 % había tenido episodios seguidos de otro de polo opuesto, al menos una '
        'vez sin antidepresivos.',
        'Diseño y resultados (P1106)',
        [('Historia', 'Baillarger (1854) describió la folie à double forme, con dos periodos regulares de depresión y '
                      'excitación; Falret, el mismo año, la folie circulaire, sin intervalos libres y de mal pronóstico.'),
         ('Muestra', '206 pacientes consecutivos con TB II en episodio depresivo mayor, en una consulta privada de Rávena; '
                     'SCID-CV modificada, con hipomanía de dos días o más evaluada después de diagnosticar la depresión.'),
         ('Definición', 'Curso bifásico: un episodio seguido de inmediato por otro de polaridad opuesta, al menos una vez sin '
                        'antidepresivos. No se separó la secuencia depresión-hipomanía de la inversa.'),
         ('Sin diferencias', 'Sexo, edad de inicio (20 frente a 19 años), duración, comorbilidad, rasgos atípicos o psicóticos, '
                             'mixto depresivo y antecedentes familiares de TB.'),
         ('Estado', 'Parcial. Transversal y retrospectivo, con un solo evaluador no ciego, medianas sin dispersión y sin '
                    'corrección por comparaciones múltiples (E4).', ESTADO['Parcial'])],
        'Bifásico frente a no bifásico (P1106, tabla 1)',
        [('Variable', 524), ('Bifásico', 840), ('No bifásico', 1000)],
        [['Pacientes', '165 (80,0 %)', '41'],
         ['Cinco o más episodios depresivos', '86,7 %', '70,7 %'],
         ['Melancolía en el episodio índice', '10,9 %', '0 %'],
         ['GAF del episodio índice (mediana)', '50', '60'],
         ['Hipomanía con antidepresivo', '23,0 %', '2,4 %'],
         ['Mixto depresivo', '67,9 %', '80,5 % (ns)']],
        [dict(title='Viraje y ciclo', pill='E6 · P1106', body=[
            'Los autores leen que el antidepresivo adelanta un viraje que ya iba a ocurrir y acorta el ciclo, sin causarlo; la '
            'hipomanía con antidepresivo se definió solo por la cronología (seis primeras semanas).']),
         dict(title='Mixticidad aparte', pill='E · P1106', body=[
            'El mixto depresivo fue igual de frecuente con y sin curso bifásico; para los autores, viraje y mixticidad '
            'dependerían de mecanismos distintos.']),
         dict(title='Lectura', pill='I', body=[
            'El 80 %% de curso bifásico encaja con el predominio de la secuencia DMI en el TB II (p. %d), pero el estudio no '
            'registra el orden de los polos.' % pg_new('kouk13')])],
        'ben06')
    _extra(it, 401, 'Rasgos con diferencia significativa (P1106)',
           [('Cinco o más EDM · bifásico', 86.7, '86,7 %'), ('Cinco o más EDM · no bifásico', 70.7, '70,7 %'),
            ('Hipomanía con AD · bifásico', 23.0, '23,0 %'), ('Hipomanía con AD · no bifásico', 2.4, '2,4 %'),
            ('Melancolía · bifásico', 10.9, '10,9 %'), ('Melancolía · no bifásico', 0.0, '0 %')],
           100.0, 330, TEAL,
           'Prueba exacta de Fisher: p 0,019 para los episodios, 0,001 para la hipomanía con antidepresivo (AD) y 0,027 para '
           'la melancolía.',
           'ben06', pitch=14.5)
    return it


# ================================================================== Keller et al. 1986
def keller86(n, part):
    _sync()
    it = _lamina(
        n, part, 'Episodio puro o mixto y ciclante: tiempo hasta la recuperación (1986)', 'CURSO · SECUENCIAS V',
        'E · P1107 (cohorte prospectiva del estudio colaborativo de depresión del NIMH, 155 bipolares, JAMA, 1986) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kuk80'), pg_new('mixspec')),
        'En 155 bipolares del estudio colaborativo del NIMH, el episodio mixto o ciclante tardó casi tres veces más en remitir '
        'que la manía pura.',
        'Diseño y resultados (P1107)',
        [('Muestra', '155 bipolares (criterios RDC) de cinco centros, 1978–1981, según el episodio índice: manía pura 63, '
                     'depresión pura 25, mixto o ciclante 67; seguimiento semanal con la LIFE, mediana de 18 meses.'),
         ('Recuperación', 'Ocho semanas seguidas con no más de dos síntomas leves. Mediana desde la entrada: 5 semanas en la '
                          'manía pura, 9 en la depresión pura y 14 en el episodio mixto o ciclante.'),
         ('Cambio de polo', 'El 30 % de las manías puras viró a depresión antes de remitir (mediana de 18 semanas más); 4 de '
                            'los 5 deprimidos que viraron a manía no se recuperaron.'),
         ('Tratamiento', 'En torno al 75 % de los no recuperados de cada grupo recibió tratamiento mantenido de nivel alto '
                         '(litio, antidepresivos, neurolépticos o TEC); casi ninguno recibió anticonvulsivos.'),
         ('Estado', 'Parcial. Grupo depresivo pequeño, tratamiento naturalístico y diferencia significativa solo entre manía '
                    'pura y episodio mixto o ciclante (E4).', ESTADO['Parcial'])],
        'Desenlace según el episodio índice (P1107)',
        [('Episodio', 524), ('Mediana', 800), ('Enfermo al año', 980)],
        [['Manía pura (63)', '5 semanas', '7 %'],
         ['Depresión pura (25)', '9 semanas', '22 %'],
         ['Mixto o ciclante (67)', '14 semanas', '32 %'],
         ['TDM sin manía, misma cohorte', 'sin dato', '21 %']],
        [dict(title='Depresión bipolar y unipolar', pill='E · P1107', body=[
            'La cronicidad de la depresión pura bipolar (22 %) igualó a la del TDM sin manía (21 %), con los mismos '
            'predictores: duración previa larga y subtipo secundario.']),
         dict(title='Duración previa', pill='E · P1107', body=[
            'En la manía y la depresión puras, cuanto más duraba el episodio antes de la entrada, más tardaba la recuperación; '
            'en el mixto o ciclante, no. Los autores no pueden separar causa de consecuencia.']),
         dict(title='Lectura', pill='I', body=[
            'Datos prospectivos de 1986 en los que la mezcla o la alternancia de polos alarga el episodio; los estados mixtos '
            'se tratan en el cap. 4 (p. %d).' % pg_new('mixspec')])],
        'keller86')
    _extra(it, 401, 'Probabilidad de seguir enfermo al año (P1107)',
           [('Manía pura', 7.0, '7 %'), ('Depresión pura', 22.0, '22 %'), ('Mixto o ciclante', 32.0, '32 %'),
            ('Manía que viró a depresión', 26.0, '26 %'), ('TDM sin manía', 21.0, '21 %')],
           40.0, 330, RED,
           'Estimación actuarial (Kaplan-Meier); el TDM sin manía procede de la misma cohorte del NIMH.',
           'keller86', pitch=14.5)
    return it


for _f in (kuk80, kouk13, teob21, ben06, keller86):
    _f.nofix = True

PLACE = [('6', 65, kuk80), ('6', 'kuk80', kouk13), ('6', 'kouk13', teob21), ('6', 'teob21', ben06),
         ('6', 'ben06', keller86)]
