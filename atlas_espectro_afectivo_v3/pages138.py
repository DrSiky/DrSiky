"""Atlas v4.60 · depresión bipolar frente a unipolar, lote 11: estacionalidad, carga y calidad de vida (P1090–P1092).

Tres láminas con la ficha común (pages48), en el cap. 6. Tras seasonal: estación del ingreso en la depresión bipolar y la
unipolar en Shanghái (P1090, 2022) y estacionalidad autoinformada en el TB I y el TB II en Corea (P1091, 2015). Tras
subsyn08: revisión de la calidad de vida en la depresión bipolar (P1092, 2008, marco).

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


# ================================================================== Kong et al. 2022
def kong22(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estación del ingreso: depresión bipolar o unipolar en Shanghái (2022)', 'CURSO · ESTACIONALIDAD',
        'E · P1090 (transversal retrospectivo, 1.305 primeros ingresos de 2009 a 2018, Frontiers in Psychiatry, 2022) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('seasonal'), pg_new('bipdep')),
        'La melancolía duplicó su frecuencia en la depresión bipolar en primavera, verano y otoño, no en invierno; la '
        'bilirrubina directa fue más baja en el TB en las cuatro estaciones.',
        'Diseño y resultados (P1090)',
        [('Muestra', 'Primeros ingresos en el Shanghai Mental Health Center: 450 depresiones bipolares (CIE-10 F31.3 a F31.5) y '
                     '855 unipolares (F32), de 15 a 75 años, agrupadas por la estación del ingreso.'),
         ('Variables', 'Especificadores del DSM-5 extraídos de la historia clínica y cinco marcadores de estrés oxidativo no '
                       'enzimático en los primeros 15 días: ácido úrico, bilirrubina total y directa, prealbúmina y albúmina.'),
         ('Perfil', 'El grupo bipolar era más joven (el 56 % tenía de 15 a 35 años, frente al 31 %) y con más varones (51 '
                    'frente a 39 %).'),
         ('Invierno', 'Entre los ingresados en invierno, el 55 % de los bipolares tenía de 15 a 35 años, frente al 30 % de los '
                      'unipolares; la melancolía no difirió (27 frente a 17 %; p 0,074).'),
         ('Estado', 'Parcial. Retrospectivo, de un solo centro y con diagnóstico CIE-10 de rutina; la juventud del grupo '
                    'bipolar en invierno reproduce la del conjunto de la muestra (E4).', ESTADO['Parcial'])],
        'Melancolía y bilirrubina directa por estación (P1090)',
        [('Estación (TB / UP)', 524), ('Melancolía TB', 700), ('Melancolía UP', 830), ('Bil. TB', 960), ('Bil. UP', 1050)],
        [['Primavera (124 / 233)', '34,7 %', '16,1 %', '2,27', '4,08'],
         ['Verano (115 / 260)', '33,0 %', '16,5 %', '2,04', '3,80'],
         ['Otoño (122 / 211)', '42,6 %', '15,2 %', '2,19', '3,81'],
         ['Invierno (89 / 161)', '27,0 %', '17,4 %', '2,11', '3,87']],
        [dict(title='Regresión', pill='E · P1090', body=[
            'Con la depresión bipolar como variable dependiente, la melancolía entró con OR 2,90 en verano y 5,04 en otoño, y el '
            'ácido úrico con OR 1,006 por µmol/l; en primavera, la melancolía salió con OR 0,38.']),
         dict(title='Marcadores', pill='E · P1090', body=[
            'La bilirrubina directa fue de 2,0 a 2,3 µmol/l en el TB y de 3,8 a 4,1 en el unipolar en todas las estaciones; el '
            'ácido úrico, algo mayor en el TB, solo difirió en verano y otoño.']),
         dict(title='Lectura', pill='I', body=[
            'Lo estacional pesa poco: la bilirrubina separa a los grupos todo el año y la edad explica el hallazgo invernal. '
            'Los marcadores oxidativos siguen siendo exploratorios.'])],
        'kong22')
    _extra(it, 405, 'Ingresados de 15 a 35 años (P1090, tablas 1 y 6)',
           [('TB, toda la muestra (450)', 56.4, '56 %'), ('Unipolar, toda la muestra (855)', 31.5, '31 %'),
            ('TB, invierno (89)', 55.1, '55 %'), ('Unipolar, invierno (161)', 30.4, '30 %')],
           100.0, 330, PURPLE,
           'Frente a los jóvenes, la OR de depresión bipolar en invierno fue de 0,19 en los adultos de 35 a 55 años y de 0,34 en '
           'los mayores de 55.',
           'kong22')
    return it


# ================================================================== Kim et al. 2015
def kimsea15(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estacionalidad en el TB I y el TB II: el SPAQ en Corea (2015)', 'CURSO · ESTACIONALIDAD',
        'E · P1091 (transversal de registro, 204 TB I y 308 TB II, Psychiatry Research, 2015) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('seasonal'), pg_new('kong22')),
        'Más estacionalidad autoinformada en el TB II (72 frente a 58 %), ligada al sexo femenino, al predominio depresivo y al '
        'disfórico premenstrual; en el TB I, ligada a los intentos de suicidio.',
        'Diseño y resultados (P1091)',
        [('Muestra', 'Registro prospectivo de la clínica de trastornos afectivos de Bundang (Seúl), de 2004 a 2012: 204 TB I y '
                     '308 TB II (DSM-IV), de 18 a 65 años, evaluados en la entrevista inicial.'),
         ('Medida', 'SPAQ de por vida (seis ítems de 0 a 4). Estacionalidad: trastorno afectivo estacional o su forma '
                    'subsindrómica, según los criterios de Kasper de 1989.'),
         ('TB I y TB II', 'Puntuación global de 11,25 frente a 12,45 (d 0,19); trastorno estacional completo en el 41,2 y el '
                          '51,3 %, respectivamente.'),
         ('Regresión', 'En las mujeres con TB II, el trastorno disfórico premenstrual predijo la estacionalidad (OR 2,29); en todo '
                       'el TB II, el sexo femenino (1,90) y el predominio depresivo (1,69), con un 4,6 % de varianza explicada.'),
         ('Estado', 'Parcial. Autoinforme retrospectivo, sin el estado afectivo actual ni grupo unipolar; los modelos explican '
                    'muy poca varianza (E4).', ESTADO['Parcial'])],
        'Con y sin estacionalidad (P1091, tabla 2)',
        [('Variable', 524), ('TB I con', 760), ('TB I sin', 860), ('TB II con', 950), ('TB II sin', 1050)],
        [['Mujeres', '63,9 %', '58,8 %', '78,5 %', '64,7 %'],
         ['Predominio depresivo', '16,0 %', '21,2 %', '52,9 %', '38,8 %'],
         ['Trastorno disfórico premenstrual', '22,4 %', '10,0 %', '33,7 %', '18,2 %'],
         ['Intento de suicidio', '22,0 %', '10,6 %', '28,7 %', '25,9 %']],
        [dict(title='Suicidio', pill='E · P1091', body=[
            'En el TB I, la estacionalidad se asoció a más intentos de suicidio (22,0 frente a 10,6 %); con el criterio estricto '
            'de trastorno estacional, también al disfórico premenstrual (p 0,002).']),
         dict(title='Sin diferencia', pill='E · P1091', body=[
            'La depresión atípica, la ciclación rápida, la psicosis y la frecuencia de episodios no difirieron con o sin '
            'estacionalidad en ninguno de los dos tipos.']),
         dict(title='Lectura', pill='I', body=[
            'Apoya un fenotipo cíclico del TB II, femenino y depresivo. Ante una depresión con patrón estacional, los autores '
            'piden descartar el TB antes de un antidepresivo en monoterapia.'])],
        'kimsea15')
    _extra(it, 405, 'Estacionalidad según el SPAQ (P1091)',
           [('TB I: estacionalidad', 58.3, '58,3 %'), ('TB II: estacionalidad', 72.4, '72,4 %'),
            ('TB I: trastorno estacional', 41.2, '41,2 %'), ('TB II: trastorno estacional', 51.3, '51,3 %')],
           100.0, 330, TEAL,
           'Estacionalidad: suma del trastorno estacional y de su forma subsindrómica. Diferencias entre TB I y TB II con p de '
           '0,001 y 0,03.',
           'kimsea15')
    return it


# ================================================================== Michalak et al. 2008
def mich08(n, part):
    _sync()
    it = _lamina(
        n, part, 'La carga de la depresión bipolar: calidad de vida (2008)', 'CURSO · CARGA',
        'E · P1092 (revisión narrativa de la calidad de vida en la depresión bipolar, CNS Drugs, 2008) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('subsyn08'), pg_new('functional')),
        'La calidad de vida en el TB depende sobre todo de la depresión, actual y pasada, más que de la manía; en 2008 solo dos '
        'ensayos la habían medido en la depresión bipolar.',
        'Lo que reúne la revisión (P1092)',
        [('Predominio', 'Los síntomas depresivos ocupan muchas más semanas que los (hipo)maníacos, unas tres veces más en el TB '
                        'I y mucho más en el TB II, según los seguimientos de Judd y de la red Stanley que revisan.'),
         ('Comparación', 'Peor calidad de vida que en otros trastornos afectivos y de ansiedad; la esquizofrenia la compromete '
                         'más, aunque la valoración subjetiva y la objetiva divergen.'),
         ('Frente al TDM', 'En una muestra brasileña, la depresión bipolar (25) tuvo peor dominio psicológico que la unipolar '
                           '(89), con independencia de la gravedad; en 920 TB I deprimidos o con un episodio reciente, cuatro '
                           'dominios del SF-36 quedaron por debajo de siete muestras unipolares.'),
         ('Historia', 'En eutimia, el número de episodios depresivos previos pesa más que el de maníacos; el TB II puntúa peor '
                      'que el TB I en función social y salud mental.'),
         ('Estado', 'Marco. Revisión narrativa no sistemática de estudios casi siempre transversales y bivariados (E6).',
          ESTADO['Marco'])],
        'Estudios citados en la revisión (P1092)',
        [('Estudio', 524), ('n', 760), ('Medida', 830), ('Resultado', 950)],
        [['BOLDER, quetiapina 300 y 600 mg', '542', 'Q-LES-Q', '+11 y +12; placebo +7'],
         ['Yatham, TB I deprimido', '920', 'SF-36', 'bajo en todos los dominios'],
         ['Namjoshi, olanzapina añadida', '336', 'QOLI', 'sigue a la HAM-D'],
         ['MacQueen, eutímicos', '64', 'SF-20', 'pesan los episodios depresivos']],
        [dict(title='Ensayos', pill='E · P1092', body=[
            'BOLDER: tamaño del efecto de 0,42 y 0,49 a las 8 semanas, solo en el TB I. Con olanzapina y fluoxetina, la '
            'combinación mejoró cinco dominios del SF-36 más que la olanzapina sola.']),
         dict(title='Subjetivo y objetivo', pill='E · P1092', body=[
            'Tras un ingreso, la satisfacción vital fue similar en bipolares y unipolares, pero el funcionamiento laboral '
            'objetivo fue peor en los bipolares (Goldberg y Harrow).']),
         dict(title='Lectura', pill='I', body=[
            'Los síntomas depresivos residuales son la diana con más peso en la calidad de vida; encaja con el deterioro '
            'funcional asociado a los síntomas subsindrómicos (p. %d).' % pg_new('subsyn08')])],
        'mich08')
    _extra(it, 401, 'Salud mental del SF-36 en NEMESIS (P1092)',
           [('TB I', 62.3, '62,3'), ('Otros trastornos afectivos', 75.2, '75,2'), ('Trastornos de ansiedad', 74.0, '74,0'),
            ('Trastornos por sustancias', 80.2, '80,2'), ('Sin trastorno', 85.8, '85,8')],
           100.0, 330, NAVY,
           'SF-36 de 0 a 100, más alto es mejor. Encuesta poblacional neerlandesa con 136 TB de por vida (93 TB I), según la '
           'revisión.',
           'mich08', pitch=14.5)
    return it


for _f in (kong22, kimsea15, mich08):
    _f.nofix = True

PLACE = [('6', 'seasonal', kong22), ('6', 'kong22', kimsea15), ('6', 'subsyn08', mich08)]
