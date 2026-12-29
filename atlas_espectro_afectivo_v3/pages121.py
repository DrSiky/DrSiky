"""Atlas v4.43 · psicopatología de la manía, lote 4: psicosis en la manía y frontera con la esquizofrenia (P1000–P1006).

Cuatro láminas con la ficha común (pages48), en el cap. 1, tras la catatonía:
1. Manía psicótica y pronóstico (P1000, 2001; P1004, 2025).
2. Dimensiones de la psicosis maníaca y lenguaje frente a la esquizofrenia (P1001, 2008; P1002, 2022).
3. Diferenciación observacional en planta: la SPOT (P1003, 2024).
4. Pródromo de la primera manía y riesgo en jóvenes (P1005, 2007; P1006, 2018).

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Coryell et al. 2001; Andreu et al. 2025
def psicoman(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía psicótica: gravedad sin peor pronóstico (2001–2025)', 'MANÍA · PSICOSIS',
        'E · P1000 (cohorte del NIMH, 139 maníacos, hasta 15 años, 2001) y P1004 (277 ingresos, Barcelona, 2025) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('delmania'), pg_new('maniastages')),
        'La psicosis marca un episodio más intenso, pero no un curso distinto: ni peor respuesta al litio ni más reingresos.',
        'Diseño y resultados (P1000)',
        [('Diseño', 'Estudio colaborativo del NIMH, cinco centros, reclutamiento de 1978 a 1981: 139 pacientes en manía (RDC), 90 '
                    '(64,7 %) con delirios o alucinaciones definidos; seguimiento semestral cinco años y anual después.'),
         ('Litio', 'Mediana de 6,0 frente a 5,0 semanas hasta la recuperación con litio (diferencia no significativa); recibieron '
                   'además antipsicóticos el 83,3 y el 75,0 %.'),
         ('Morbilidad', 'Las manías psicóticas del seguimiento duraron el doble (25,0 frente a 12,5 semanas, p = 0,024); el '
                        'deterioro psicosocial no difería a los 5 años y era mayor a los 10 (3,4 frente a 2,4).'),
         ('Familia', 'El riesgo de TB I en los familiares dependió de la edad de inicio, no de la psicosis; el paso a esquizoafectivo '
                     'predominantemente esquizofrénico a 10 años fue raro (6,4 frente a 2,9 %, n. s.).'),
         ('Estado', 'Parcial. Muestras de ingresados en centros terciarios, criterios RDC y tratamiento naturalístico; la segunda '
                    'cohorte es retrospectiva.', ESTADO['Parcial'])],
        'Manía con y sin psicosis al ingreso (P1000)',
        [('Rasgo', 524), ('Con (90)', 820), ('Sin (49)', 1000)],
        [['Edad media, años', '35,3', '41,4'],
         ['Ánimo elevado (SADS)', '4,7', '3,8'],
         ['Grandiosidad (SADS)', '4,5', '2,9'],
         ['Recuperación, mediana en semanas', '8,5', '7,0'],
         ['Hasta el nuevo episodio, semanas', '80', '90'],
         ['Intentos de suicidio en el seguimiento', '21,1 %', '20,4 %']],
        [dict(title='Barcelona', pill='E · P1004', body=[
            'Todos los ingresos por manía del Hospital Clínic entre 2015 y 2019: psicosis en el 73,6 %. A los tres años, los '
            'reingresos (34,3 y 39,7 %) y las urgencias (48,0 y 47,9 %) no difirieron entre grupos.']),
         dict(title='Sin psicosis', pill='E · P1004', body=[
            'Más intentos de suicidio previos (17,8 frente a 5,9 %), más ingresos por depresión y más episodios mixtos; solo el '
            'número de ingresos previos por episodio mixto predijo el reingreso (OR 1,82).']),
         dict(title='Lectura', pill='I', body=[
            'La psicosis de un episodio maníaco apenas predice la del siguiente (concordancia al azar en P1000); la manía no '
            'psicótica reunió más episodios mixtos y más intentos previos (P1004).'])],
        'psicoman')
    _extra(it, 405, 'Rasgos psicóticos según la muestra de manía, en % (P1000, P1001, P1004, P1005)',
           [('NIMH, ingresos de 1978–1981', 64.7, '64,7'), ('Ensayos de risperidona, 2008', 50.7, '50,7'),
            ('Barcelona, ingresos de 2015–2019', 73.6, '73,6'), ('Primera manía juvenil, 2007', 65.4, '65,4')],
           100, 330, RED,
           'Las definiciones de psicosis y los criterios de entrada difieren entre estudios: las cifras orientan, no se comparan.',
           'psicoman', pitch=14.5)
    return it


# ================================================================== Lindenmayer et al. 2008; Kircher et al. 2022
def psicodim(n, part):
    _sync()
    it = _lamina(
        n, part, 'Psicosis maníaca y esquizofrenia: dimensiones y habla (2008–2022)', 'MANÍA · PSICOSIS',
        'E · P1001 (análisis factorial de la PANSS en 535 maníacos, 2008) y P1002 (16 frente a 16 agudos emparejados, 2022) | I · '
        'el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('psicoman'), pg_new('martino20')),
        'La PANSS dibuja en la manía las mismas dimensiones que en la esquizofrenia; el habla esquizofrénica dice menos y se repite.',
        'Diseño y resultados (P1001)',
        [('Muestra', 'Datos basales de dos ensayos de risperidona de tres semanas (EE. UU. e India): 535 manías de TB I con YMRS de '
                     '20 o más, 271 (50,7 %) con rasgos psicóticos; financiados por el fabricante.'),
         ('Método', 'Componentes principales de los 30 ítems de la PANSS con rotación varimax: cinco factores que explican el '
                    '55,2 % de la varianza, con alfa de Cronbach de 0,70 a 0,84.'),
         ('Excitación', 'Control de impulsos (0,78), hostilidad (0,74), excitación (0,68) y falta de cooperación (0,64): los mismos '
                        'cuatro ítems que forman este factor en la esquizofrenia.'),
         ('Cognición', 'En la muestra total no hubo factor cognitivo; solo apareció entre los 271 psicóticos, con el 11 % de la '
                       'varianza.'),
         ('Estado', 'Parcial. Pacientes de ensayo clínico, sin grupo de esquizofrenia propio; la segunda muestra es pequeña y '
                    'no se emparejó en síntomas negativos.', ESTADO['Parcial'])],
        'Trastorno formal positivo, medias en la TALD (P1002)',
        [('Síntoma', 524), ('Esq. (16)', 820), ('Manía (16)', 1000)],
        [['Pobreza de contenido del habla', '1,44', '0,13'],
         ['Perseveración', '1,00', '0,06'],
         ['Pensamiento restringido', '1,56', '0,44'],
         ['Logorrea', '1,44', '2,19'],
         ['Descarrilamiento', '1,81', '2,19'],
         ['Circunstancialidad', '1,94', '2,56']],
        [dict(title='Emparejamiento', pill='E · P1002', body=[
            'Agudos de Marburgo emparejados por edad, sexo, gravedad del trastorno formal positivo, CI verbal y pruebas '
            'neuropsicológicas; tras Bonferroni (p < 0,003) solo la pobreza de contenido y la perseveración separaron a los grupos.']),
         dict(title='Un límite', pill='E · P1002', body=[
            'La SANS fue de 37,9 en la esquizofrenia frente a 10,3 en la manía: los síntomas negativos no se igualaron y pueden '
            'explicar parte de la pobreza del habla.']),
         dict(title='Lectura', pill='I', body=[
            'Ni las dimensiones de la PANSS ni la gravedad global del trastorno formal bastan para separar manía y esquizofrenia; '
            'pesan el ánimo, el curso y la observación (p. %d).' % pg_new('spot')])],
        'psicodim')
    _extra(it, 405, 'Cinco factores de la PANSS en la manía: % de la varianza (P1001)',
           [('Ansiedad', 13.4, '13,4'), ('Síntomas negativos', 12.3, '12,3'), ('Depresión', 10.5, '10,5'),
            ('Excitación', 10.3, '10,3'), ('Síntomas positivos', 8.7, '8,7')],
           16, 330, PURPLE,
           'Muestra total de 535 pacientes; entre los psicóticos, la ansiedad y la depresión se fundieron y surgió un factor '
           'cognitivo.',
           'psicodim', pitch=14.5)
    return it


# ================================================================== Parker et al. 2024 (SPOT)
def spot(n, part):
    _sync()
    it = _lamina(
        n, part, 'Observar en planta: esquizofrenia frente a manía (2024)', 'MANÍA · PSICOSIS',
        'E · P1003 (desarrollo de un instrumento observacional, 87 psicóticos ingresados, Sídney, 2024) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('psicodim'), pg_new('maniabehav')),
        'Veinte conductas que la enfermería puede marcar sin entrevistar: la diferencia entre ambas listas orienta el diagnóstico.',
        'Diseño y resultados (P1003)',
        [('Diseño', 'Hospital Prince of Wales, de enero de 2021 a agosto de 2022: 87 psicóticos agudos (40 esquizofrenias, 34 '
                    'manías, 13 dudosos), 173 evaluaciones de dos enfermeras; referencia, el psiquiatra consultor, ciego a ellas.'),
         ('Instrumento', 'De 49 rasgos observables discriminaron 29; la SPOT final reúne 10 de esquizofrenia y 10 de manía, '
                         'puntuados presente o ausente.'),
         ('Fiabilidad', 'Kappa medio entre enfermeras de 0,31 (de −0,08 a 0,56): concordancia modesta.'),
         ('Rendimiento', 'Con una diferencia de +1 o más (rasgos de esquizofrenia menos rasgos de manía): sensibilidad 0,675, '
                         'especificidad 0,821; con +6 o más, esquizofrenia en el 90 % o más, y con −8 o menos, manía en todos.'),
         ('Estado', 'Parcial. Un solo hospital y sin validación externa; solo el 57,2 % de los pacientes tenía un diagnóstico '
                    'definido.', ESTADO['Parcial'])],
        'Rasgos observados: razón de odds de manía (P1003)',
        [('Rasgo (lista)', 524), ('OR', 1000)],
        [['Excesiva familiaridad con el personal (manía)', '6,70'],
         ['Desinhibición sexual (manía)', '5,18'],
         ['Intrusividad (manía)', '4,73'],
         ['Retraimiento social (esquizofrenia)', '0,19'],
         ['Suspicacia (esquizofrenia)', '0,22'],
         ['Respuestas breves (esquizofrenia)', '0,26']],
        [dict(title='Curvas ROC', pill='E · P1003', body=[
            'Cada lista por separado dio un área de 0,762 (esquizofrenia) y 0,763 (manía), con punto de corte en 7 rasgos; la '
            'diferencia entre listas llegó a 0,836.']),
         dict(title='Casos dudosos', pill='E · P1003', body=[
            'La SPOT asignó el 53,8 % de las evaluaciones de casos dudosos a la esquizofrenia y el 46,2 % a la manía; el estudio '
            'no puede decir cuál acertó.']),
         dict(title='Lectura', pill='I', body=[
            'Una herramienta de enfermería que complementa la entrevista y sirve cuando el paciente no colabora; la familiaridad '
            'excesiva y la desinhibición pesan más que la euforia.'])],
        'spot')
    _extra(it, 405, 'Diferencia de +1 o más como punto de corte de esquizofrenia, en % (P1003)',
           [('Sensibilidad', 67.5, '67,5'), ('Especificidad', 82.1, '82,1'), ('Valor predictivo positivo', 81.9, '81,9'),
            ('Valor predictivo negativo', 67.9, '67,9'), ('Exactitud', 74.1, '74,1')],
           100, 330, TEAL,
           'Calculado en la misma muestra que generó los ítems: el rendimiento en otra población será probablemente menor.',
           'spot', pitch=14.5)
    return it


# ================================================================== Correll et al. 2007; Ratheesh et al. 2018
def prodman(n, part):
    _sync()
    it = _lamina(
        n, part, 'Antes de la primera manía: pródromo y riesgo (2007–2018)', 'MANÍA · PSICOSIS',
        'E · P1005 (52 jóvenes con TB I, pródromo retrospectivo, 2007) y P1006 (cohorte de riesgo de psicosis, 416 jóvenes, 2018) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('barlong'), pg_new('psicoman')),
        'La primera manía suele llegar tras casi dos años de síntomas, y parte de los jóvenes en riesgo de psicosis acaba en manía.',
        'Diseño y resultados (P1005)',
        [('Diseño', '52 jóvenes con TB I iniciado antes de los 19 años (Zucker Hillside, Nueva York), entrevista retrospectiva '
                    'BPSS-R con el paciente o su cuidador; primera manía a los 13,4 años, psicótica en 34.'),
         ('Duración', 'Pródromo medio de 1,8 años (1,7 antes de una manía psicótica y 1,9 antes de una no psicótica, p = 0,70); 2,3 '
                      'si se cuenta la depresión sindrómica previa.'),
         ('Frente a la esquizofrenia', 'Más frecuentes en el pródromo maníaco las obsesiones y compulsiones (OR 7,3), las ideas '
                                       'suicidas (6,3) y el ánimo deprimido (3,7); las ideas extrañas, en el esquizofrénico (5,3).'),
         ('Antes de la psicosis', 'Más aumento de energía (64,7 frente a 22,2 %), suspicacia (35,3 frente a 0 %) y alucinaciones '
                                  'atenuadas (32,3 frente a 5,6 %), que surgieron tarde, entre 1,4 y 2,8 meses antes.'),
         ('Estado', 'Parcial. Diseño retrospectivo con sesgo de recuerdo; la comparación con la esquizofrenia usa estudios '
                    'publicados, no un grupo propio.', ESTADO['Parcial'])],
        'Jóvenes en riesgo de psicosis que hicieron una manía, al inicio (P1006)',
        [('Rasgo basal', 524), ('Manía', 820), ('Control', 1000)],
        [['Síntomas maníacos subumbral', '58,8 %', '0 %'],
         ['Antidepresivos', '76,5 %', '38,5 %'],
         ['GAF media', '55,6', '62,3'],
         ['Depresión mayor', '76,5 %', '54,5 %'],
         ['Cannabis', '64,7 %', '64,3 %'],
         ['Antecedente familiar de TB', '23,5 %', '0 %']],
        [dict(title='Cohorte PACE', pill='E · P1006', body=[
            '416 jóvenes de 15 a 30 años con criterios de ultra alto riesgo (Melbourne, 1993–2006); 311 seguidos de 5 a 13 años. '
            'Hicieron una manía 18 (4,3 %), y 14 de ellos cruzaron también el umbral de psicosis.']),
         dict(title='Señales', pill='E · P1006', body=[
            'Frente a 18 controles emparejados, los síntomas maníacos subumbral (p = 0,008) y los antidepresivos (p = 0,031) '
            'resistieron al excluir el litio basal; la GAF dejó de ser significativa.']),
         dict(title='Lectura', pill='I', body=[
            'El riesgo de manía también se esconde en los servicios de riesgo de psicosis; los síntomas maníacos subumbral y los '
            'antidepresivos lo señalan, como en los criterios BAR (p. %d).' % pg_new('barlong')])],
        'prodman')
    _extra(it, 405, 'Forma de inicio del pródromo, en % (P1005; esquizofrenia, serie de Häfner citada en P1005)',
           [('Manía juvenil, insidioso', 51.9, '51,9'), ('Manía juvenil, subagudo', 44.2, '44,2'),
            ('Manía juvenil, agudo', 3.8, '3,8'), ('Esquizofrenia, insidioso', 67.7, '67,7'),
            ('Esquizofrenia, agudo', 17.7, '17,7')],
           80, 330, NAVY,
           'Insidioso, más de un año; subagudo, de uno a doce meses; agudo, menos de un mes. El pródromo esquizofrénico duró 5,0 '
           'años de media.',
           'prodman', pitch=14.5)
    return it


for _f in (psicoman, psicodim, spot, prodman):
    _f.nofix = True

PLACE = [('1', 'catman77', psicoman), ('1', 'psicoman', psicodim), ('1', 'psicodim', spot), ('1', 'spot', prodman)]
