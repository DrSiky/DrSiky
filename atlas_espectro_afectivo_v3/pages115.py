"""Atlas v4.37 · nosología: del diagnóstico unipolar al bipolar y cribado (P978–P980).

Tres láminas con la ficha común (pages48):
1. MDQ y HCL-32: fiabilidad a tres meses en 331 pacientes con TB (P980, 2026), cap. 5.
2. Cambio de diagnóstico de TDM a TB tras iniciar un antidepresivo en 67.807 historias clínicas (P978, 2021), cap. 5.
3. Labilidad afectiva como predictor prospectivo del TB: revisión sistemática (P979, 2021), cap. 7.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Tröger et al. 2026: MDQ y HCL-32
def troger26(n, part):
    _sync()
    it = _lamina(
        n, part, 'MDQ y HCL-32: fiabilidad a tres meses en pacientes con TB (2026)', 'NOSOLOGÍA · CRIBADO',
        'E · P980 (longitudinal, 331 pacientes con TB, 2026) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('scales'), pg_new('pradier21')),
        'En pacientes con diagnóstico de TB, la HCL-32 fue más consistente y estable a tres meses que el MDQ.',
        'Diseño y resultados (P980)',
        [('Muestra', '331 adultos con diagnóstico formal de TB (el 93 % por un psiquiatra), reclutados en línea por redes sociales y '
                     'asociaciones de pacientes; MDQ de 7 o más como criterio de entrada; 27 % TB I, 41 % TB II, 32 % otros.'),
         ('Procedimiento', 'MDQ, HCL-32 y escalas de estado (ISS, ASRM, CES-D) al inicio y a los tres meses, entre agosto de 2021 y '
                           'enero de 2022; análisis secundario de un estudio sobre mecanismos psicológicos.'),
         ('Fiabilidad', 'MDQ: alfa 0,531 y 0,647, test-retest rs 0,582. HCL-32: alfa 0,815 en ambas tomas, test-retest rs 0,725. '
                        'Los autores habían fijado 0,7 como umbral de adecuación.'),
         ('Factores', 'El MDQ se asoció con la comorbilidad y con la activación o manía actuales; la HCL-32, con la activación o '
                      'manía. Ambos bajaban con la edad; el TB I puntuó más alto en la HCL-32.'),
         ('Estado', 'Parcial. Longitudinal sin grupo de comparación (E4): no da sensibilidad ni especificidad, el diagnóstico es '
                    'autodeclarado y exigir el umbral del MDQ para entrar sesga sus resultados.', ESTADO['Parcial'])],
        'Las dos escalas en la misma muestra (P980, tablas 2 y 3)',
        [('Medida', 524), ('MDQ', 860), ('HCL-32', 1000)],
        [['Umbral de cribado', '7 o más', '14 o más'],
         ['Media inicial (DE)', '11,8 (1,4)', '25,6 (4,3)'],
         ['Alfa de Cronbach, inicio', '0,531', '0,815'],
         ['Alfa de Cronbach, 3 meses', '0,647', '0,815'],
         ['Test-retest (rs)', '0,582', '0,725'],
         ['Supera el umbral a 3 meses', '99 %', '98,8 %']],
        [dict(title='Pocos falsos negativos', pill='E · P980', body=[
            'Nueve personas no alcanzaron el umbral de una escala en alguna toma, y ninguna quedó por debajo en las dos escalas a '
            'la vez. Faltaban los datos de seguimiento de cuatro de ellas.']),
         dict(title='El estado de ánimo pesa', pill='E · P980', body=[
            'En el MDQ, quienes estaban en hipomanía o manía puntuaron más que los deprimidos o eutímicos. El estado de ánimo fue la '
            'única variable que cambió entre las dos tomas.']),
         dict(title='Lectura', pill='I', body=[
            'Informa de la estabilidad de las escalas, no de su capacidad para separar TB y TDM, que se trata en la p. %d.'
            % pg_new('scales')])],
        'troger26')
    _extra(it, 395, 'Consistencia y estabilidad de cada escala (P980)',
           [('MDQ, alfa', 0.531, '0,531'), ('MDQ, rs', 0.582, '0,582'), ('HCL-32, alfa', 0.815, '0,815'),
            ('HCL-32, rs', 0.725, '0,725')],
           1.0, 330, TEAL,
           'Alfa de la toma inicial y correlación de Spearman entre las dos tomas; n = 194 (MDQ) y 172 (HCL-32) a los tres meses.',
           'troger26', pitch=14.5)
    return it


# ================================================================== Pradier et al. 2021: de TDM a TB tras un antidepresivo
def pradier21(n, part):
    _sync()
    it = _lamina(
        n, part, 'De depresión a TB tras iniciar un antidepresivo (2021)', 'NOSOLOGÍA · UNIPOLAR Y BIPOLAR',
        'E · P978 (cohorte retrospectiva de historias clínicas, 67.807 pacientes, 2021) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('misdx24'), pg_new('troger26')),
        'Uno de cada 74 pacientes con depresión recibió un diagnóstico de TB en los tres meses siguientes al primer antidepresivo; '
        'un modelo con códigos clínicos lo predijo con un AUC de 0,76.',
        'Diseño y resultados (P978)',
        [('Muestra', '67.807 adultos de 18 a 80 años con TDM o depresión no especificada, sin diagnóstico bipolar previo, que '
                     'recibieron uno de los nueve antidepresivos más prescritos en dos redes hospitalarias de Boston (2008–2017).'),
         ('Desenlace', 'Al menos un código CIE de TB en cualquier visita dentro de los tres meses siguientes a la primera '
                       'prescripción de antidepresivo; se excluyeron los pacientes con fármacos o pruebas propios del TB.'),
         ('Frecuencia', '925 pacientes (1,36 %) cambiaron a TB: 1,49 % en el sitio A y 1,14 % en el B; 1,23 % con ISRS, 1,93 % con '
                        'IRSN y 1,73 % con otros antidepresivos.'),
         ('Modelos', 'Regresión logística y bosques aleatorios sobre 8.654 códigos: AUC 0,68 solo con datos demográficos y 0,76 '
                     '(0,72–0,80) con códigos en el sitio A; la discriminación bajó algo en el sitio B.'),
         ('Estado', 'Parcial. Cohorte retrospectiva (E4) basada en códigos de facturación: mide el cambio de diagnóstico que hace el '
                    'clínico, no una transición verificada con entrevista.', ESTADO['Parcial'])],
        'Tasa de cambio a TB en tres meses según el subgrupo (P978, tabla 1)',
        [('Subgrupo', 524), ('Sitio A', 860), ('Sitio B', 1000)],
        [['Total', '1,49 %', '1,14 %'],
         ['Atención primaria', '1,22 %', '1,06 %'],
         ['Psiquiatría', '4,20 %', '2,01 %'],
         ['Hombres', '2,0 %', '1,4 %'],
         ['Mujeres', '1,2 %', '1,0 %'],
         ['Edad media, cambio a TB / total', '42 / 47 años', '43 / 48 años']],
        [dict(title='Qué predice', pill='E · P978', body=[
            'El rasgo más asociado fue el ámbito, psiquiatría frente a atención primaria; después, los marcadores de gravedad, como '
            'las visitas a urgencias, la psicosis y un antipsicótico usado para el insomnio.']),
         dict(title='Para qué sirve', pill='E · P978', body=[
            'En el decil de mayor riesgo, la tasa fue 16,77 veces la media en el sitio A y 3,02 en el B. Con un valor predictivo '
            'negativo del 99 %, el positivo fue del 32,0 y del 6,0 %.']),
         dict(title='Lectura', pill='I', body=[
            'No sustituye la exploración repetida de síntomas hipomaníacos: sirve para elegir a quién aplicar un cribado más '
            'largo, como la HCL-32 (p. %d).' % pg_new('troger26')])],
        'pradier21')
    _extra(it, 395, 'Cambio a TB en tres meses según el antidepresivo inicial (P978)',
           [('ISRS', 1.23, '1,23 %'), ('IRSN', 1.93, '1,93 %'), ('Otros', 1.73, '1,73 %')],
           2.5, 330, NAVY,
           'Ambos sitios juntos; χ² (2 gl) 37,98, p < 0,001. Psiquiatría tuvo tasas mucho mayores que atención primaria.',
           'pradier21', pitch=14.5)
    return it


# ================================================================== Taylor et al. 2021: labilidad afectiva
def lability21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Labilidad afectiva como predictor prospectivo del TB (2021)', 'NOSOLOGÍA · RIESGO',
        'E · P979 (revisión sistemática sin metaanálisis, 10 estudios, 2021) | I · el estado lo asigna el atlas | relación con '
        'pp. %d y %d' % (pg_new('barrisk'), pg_new('akis95')),
        'En los estudios prospectivos, la labilidad afectiva medida antes del diagnóstico se asoció con más TB o espectro bipolar '
        'en el seguimiento.',
        'Diseño y resultados (P979)',
        [('Diseño', 'Revisión sistemática (PRISMA y SWiM) de PubMed, PsycInfo y Embase hasta junio de 2020; labilidad con una '
                    'definición amplia: labilidad del humor, temperamento ciclotímico, inestabilidad afectiva u oscilaciones.'),
         ('Estudios', '11 artículos de 10 estudios, de 2.280 registros: cinco cohortes no clínicas seleccionadas por riesgo y cinco '
                      'clínicas, sobre todo con TDM; seguimiento de 1 a 16 años.'),
         ('Resultado', 'Asociación significativa en 6 de los 8 estudios que evaluaron TB I o II y en los 4 que evaluaron el '
                       'espectro bipolar; en conjunto, 9 de los 11 artículos.'),
         ('Calidad', 'Con la escala de Newcastle-Ottawa, solo un estudio fue bueno (Hafeman 2017); el resto se calificó como regular '
                     'o pobre.'),
         ('Estado', 'Parcial. Síntesis narrativa de estudios heterogéneos (E2) en muestras de riesgo, con pocas conversiones y '
                    'pérdidas de seguimiento; la labilidad puede no ser específica del TB.', ESTADO['Parcial'])],
        'Estudios con más peso (P979, tabla 2)',
        [('Estudio', 524), ('Seguidos', 820), ('Pasan a TB', 920), ('Asociación', 1020)],
        [['Akiskal 1995, TDM', '559', '70 (13 %)', 'TB II, p < 0,001'],
         ['Angst 2003, Zúrich', '591', '86 (15 %)', 'Espectro, OR 3,4'],
         ['Hafeman 2017, hijos', '412', '44 de 299', 'p < 0,05'],
         ['Kochman 2005, TDM juvenil', '80', '35 (43 %)', 'p < 0,001'],
         ['Ratheesh 2015, mixta', '52', '4 (8 %)', 'p = 0,13'],
         ['Egeland 2012, amish', '221', '9 (4 %)', 'Sin prueba']],
        [dict(title='Más TB II que TB I', pill='E · P979', body=[
            'Solo Akiskal 1995 analizó los dos tipos por separado: la labilidad predijo el viraje a TB II, con sensibilidad del 42 %% '
            'y especificidad del 86 %%, pero no a TB I (p. %d).' % pg_new('akis95')]),
         dict(title='Por qué fallan dos estudios', pill='E · P979', body=[
            'Los dos estudios sin asociación significativa tuvieron muy pocas conversiones a TB: 4 en Ratheesh 2015 y 9 en el '
            'seguimiento amish, que no llegó a hacer la prueba estadística.']),
         dict(title='Lectura', pill='I', body=[
            'Es un rasgo de riesgo que se suma a los criterios de riesgo bipolar (p. %d): justifica vigilar, no diagnosticar.'
            % pg_new('barrisk')])],
        'lability21')
    _extra(it, 395, 'Proporción que pasó a TB o espectro bipolar en cada estudio (P979)',
           [('Akiskal 1995', 13, '13 %'), ('Angst 2003', 15, '15 %'), ('Hafeman 2017', 15, '15 %'),
            ('Kochman 2005', 43, '43 %'), ('Ratheesh 2015', 8, '8 %'), ('Egeland 2012', 4, '4 %')],
           50.0, 330, PURPLE,
           'Las tasas dependen de la muestra de partida y de la duración del seguimiento, de 1 a 16 años.',
           'lability21', pitch=14.5)
    return it


troger26.nofix = True
pradier21.nofix = True
lability21.nofix = True

PLACE = [('5', 'rmslara', troger26), ('5', 'misdx24', pradier21), ('7', 'barlong', lability21)]
