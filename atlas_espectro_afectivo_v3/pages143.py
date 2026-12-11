"""Atlas v4.65 · curso de las fases y polaridad dominante, lote 4: polaridad y forma de inicio (P1115–P1118).

Cuatro láminas con la ficha común (pages48), en el cap. 6 tras la polaridad de inicio a lo largo de la vida: edad y polaridad
de inicio en los consorcios genéticos (P1115, 2021), inicio depresivo, maníaco o mixto en el TB I y el II (P1116, 2015),
clasificación por edad de inicio en lugar de polaridad (P1117, 2009) e inicio maníaco o depresivo y cognición eutímica
(P1118, 2023).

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


# ================================================================== Kalman 2021
def kalm21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Edad y polaridad de inicio en 12.977 TB: clínica y genética (2021)', 'CURSO · POLARIDAD DE INICIO I',
        'E · P1115 (34 cohortes de los consorcios PGC-BD y ConLiGen, British Journal of Psychiatry, 2021) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('ageonset'), pg_new('firstep')),
        'Empezar por la depresión se asoció a más conducta suicida y empezar por la manía, a delirios; la edad de inicio '
        'medida cambió con la definición y el continente.',
        'Diseño y resultados (P1115)',
        [('Muestra', '12.977 TB de ascendencia europea con edad de inicio y 6.773 con polaridad de inicio; replicación en '
                     '2.237. La relación con la clínica se estudió en 1.659 TB I de cohortes holandesa y alemanas.'),
         ('Polaridad', 'Depresión antes que (hipo)manía frente a manía o mixto (episodio mixto o ambos polos el mismo año). El '
                       'inicio depresivo fue mayoritario: 60 % con entrevista diagnóstica y 55 % con criterio de ayuda.'),
         ('Edad', 'Mediana de 21 años: 19 con entrevista, 23 con deterioro o petición de ayuda y 30 con el primer fármaco; 18 en '
                  'Norteamérica y 24 en Europa, en parte con independencia de la definición.'),
         ('Genética', 'Más carga poligénica de TEA, depresión mayor, esquizofrenia y nivel educativo, inicio 0,3–0,4 años antes '
                      'por DE. La del TB no influyó; nada predijo la polaridad, y el único locus no se replicó.'),
         ('Estado', 'Apoyada en la relación con la clínica (muestras amplias, corrección múltiple), con datos retrospectivos y '
                    'probable infradeclaración de la hipomanía (E4).', ESTADO['Apoyada'])],
        'Clínica según el inicio, 1.659 TB I (P1115, tablas 2 y 3)',
        [('Rasgo', 524), ('Inicio más tardío', 820), ('Inicio depresivo', 1010)],
        [['Delirios', 'OR 0,71 (0,64–0,79)', 'OR 0,62 (0,49–0,79)'],
         ['Alucinaciones', 'OR 0,83 (0,74–0,92)', 'ns'],
         ['Ideación suicida', 'OR 0,79 (0,71–0,88)', 'OR 1,68 (1,32–2,13)'],
         ['Intento de suicidio', 'OR 0,78 (0,69–0,88)', 'OR 1,58 (1,24–2,02)'],
         ['Más estudios', 'OR 1,17 (1,06–1,29)', 'ns'],
         ['Manías por año de enfermedad', 'β 0,11 (más)', 'β −0,42 (menos)']],
        [dict(title='Heredabilidad', pill='E · P1115', body=[
            'La debida a variantes comunes fue de 0,63 para la edad de inicio en una cohorte homogénea y cayó a 0,05 al juntar '
            'todas; para el inicio depresivo frente al resto, 0,17 (0,05–0,29).']),
         dict(title='Episodios', pill='E · P1115', body=[
            'Por año de enfermedad, el inicio precoz tuvo menos episodios, al revés que en una muestra estadounidense previa; '
            'los autores advierten que el resultado depende de cómo se ajuste por la duración.']),
         dict(title='Lectura', pill='I', body=[
            'La primera fase se parece a la polaridad predominante posterior (p. %d), pero la edad de inicio no es comparable '
            'entre estudios sin decir cómo se midió.' % pg_new('firstep')])],
        'kalm21')
    _extra(it, 401, 'Mediana de la edad de inicio (P1115)',
           [('Entrevista diagnóstica', 19.0, '19 años'), ('Deterioro o petición de ayuda', 23.0, '23 años'),
            ('Primer fármaco', 30.0, '30 años'), ('Norteamérica', 18.0, '18 años'),
            ('Australia', 19.5, '19,5 años'), ('Europa', 24.0, '24 años')],
           35.0, 330, NAVY,
           'Medianas sin transformar en las 34 cohortes de descubrimiento; diferencias por definición y por continente, '
           'p < 1e-190.',
           'kalm21', pitch=14.5)
    return it


# ================================================================== Tundo 2015
def tundo15(n, part):
    _sync()
    it = _lamina(
        n, part, 'Inicio depresivo, maníaco o mixto en 407 TB I y II ambulatorios (2015)', 'CURSO · POLARIDAD DE INICIO II',
        'E · P1116 (transversal retrospectivo en Pisa y Roma, 2002–2006, Comprehensive Psychiatry, 2015) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('kouk13'), pg_new('polaritylife')),
        'Uno de cada seis empezó con un estado mixto, tan a menudo como con la manía; ese inicio se asoció a abuso de '
        'sustancias y a más recurrencias mixtas.',
        'Diseño y resultados (P1116)',
        [('Muestra', '407 ambulatorios consecutivos de 18 a 65 años (239 TB I y 168 TB II; 65,6 % mujeres), con 12,5 años de '
                     'enfermedad de media. Entrevista estructurada, informantes e historias previas.'),
         ('Mixto', 'En el TB I, episodio mixto DSM-IV; en el TB II, depresión mayor con 3 o más de 8 síntomas de excitación '
                   '(criterios de Koukopoulos). La agitación aislada se contó como depresión.'),
         ('Reparto', 'Inicio depresivo en el 67,3 %, (hipo)maníaco en el 17 % y mixto en el 15,7 %. Las mujeres empezaron por '
                     'la depresión en el 74,5 % y los varones, en el 53,6 %.'),
         ('Curso', 'Edad de inicio igual (25–27,5 años). Más años de enfermedad con inicio depresivo; 0,05 episodios mixtos '
                   'al año con inicio mixto frente a 0,01 en los demás.'),
         ('Estado', 'Parcial. Una muestra, polaridad inicial reconstruida a posteriori, sin control del tratamiento previo y '
                    'con subgrupos del TB II muy pequeños (E4).', ESTADO['Parcial'])],
        'Rasgos según el primer episodio (P1116, tablas 2 y 3)',
        [('Rasgo', 524), ('Depresivo', 820), ('Maníaco', 920), ('Mixto', 1020)],
        [['TB I', '45,3 %', '91,3 %', '81,3 %'],
         ['Trastorno de pánico', '47,7 %', '26,1 %', '32,8 %'],
         ['Síntomas psicóticos', '16,1 %', '46,4 %', '43,8 %'],
         ['Abuso de sustancias', '9,2 %', '13,0 %', '24,6 %'],
         ['Intento de suicidio', '34,3 %', '18,8 %', '40,6 %'],
         ['Psicosis en la familia', '1,2 %', '7,6 %', '1,7 %'],
         ['Intento, solo TB II', '28,7 %', '33,3 %', '66,7 %']],
        [dict(title='TB I y TB II', pill='E · P1116', body=[
            'En el TB I, el inicio depresivo protegió de la psicosis y se asoció a más intentos; en el TB II, el inicio mixto '
            'concentró los intentos y el abuso. Solo 6 y 12 TB II con inicio maníaco y mixto.']),
         dict(title='Opinión de los autores', pill='H · P1116', body=[
            'La depresión mixta inicial se confunde con una unipolar y se trata con antidepresivo solo; proponen buscar la '
            'excitación desde la primera depresión. Sus datos no se aplican al especificador DSM-5.']),
         dict(title='Lectura', pill='I', body=[
            'Incluir el mixto como tercer inicio separa un grupo con más abuso y recurrencia mixta, coherente con las '
            'secuencias de Koukopoulos (p. %d).' % pg_new('kouk13')])],
        'tundo15')
    _extra(it, 401, 'Reparto del primer episodio (P1116)',
           [('Depresivo, total', 67.3, '67,3 %'), ('Maníaco o hipomaníaco', 17.0, '17,0 %'),
            ('Mixto', 15.7, '15,7 %'), ('Depresivo, mujeres', 74.5, '74,5 %'),
            ('Depresivo, varones', 53.6, '53,6 %'), ('Maníaco, varones', 28.6, '28,6 %')],
           80.0, 330, PURPLE,
           'Porcentajes sobre 407 pacientes, 267 mujeres y 140 varones (tabla 1).',
           'tundo15', pitch=14.5)
    return it


# ================================================================== Benazzi 2009
def benz09(n, part):
    _sync()
    it = _lamina(
        n, part, 'Inicio antes de los 21 años: 730 TB II y depresiones unipolares (2009)', 'CURSO · POLARIDAD DE INICIO III',
        'E · P1117 (consulta privada de Forlì, 1999–2006, Progress in Neuro-Psychopharmacology & Biological Psychiatry, 2009) '
        '| H · propuesta del autor | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('ageonset'), pg_new('ben06')),
        'Con independencia de la polaridad, la depresión que empieza pronto fue más recurrente, más atípica y con más '
        'hipomanía y TB en la familia.',
        'Diseño y resultados (P1117)',
        [('Muestra', '730 ambulatorios consecutivos en episodio depresivo mayor, sin fármacos dos semanas: 441 TB II y 289 '
                     'depresiones unipolares. Un único entrevistador, con informantes en al menos el 70 %.'),
         ('Definición', 'Inicio temprano: primer episodio depresivo a los 20 años o antes (321 pacientes; 16 años de media); '
                        'tardío, a los 21 o más (409; 34,5 años). Hipomanía de 2 días o más.'),
         ('Predictores', 'En el modelo conjunto, con edad y sexo: 5 o más episodios (OR 4,00), hipomanía previa (2,63), rasgos '
                         'atípicos (2,00) y TB en familiares (1,61). Al ajustar por TB II no cambiaron.'),
         ('Síntomas', 'De los síntomas depresivos, solo la hipersomnia distinguió el inicio temprano tras ajustar por TB II '
                      '(42 % frente a 22 %; OR 1,66); la agitación dejó de ser significativa.'),
         ('Estado', 'Parcial. Un solo centro y entrevistador, sin TB I, con datos retrospectivos y un estudio no planificado de '
                    'antemano (E4).', ESTADO['Parcial'])],
        'Inicio temprano frente a tardío (P1117, tablas 1 y 2)',
        [('Rasgo', 524), ('Temprano', 790), ('Tardío', 900), ('OR conjunto', 1020)],
        [['Hipomanía previa', '77,8 %', '46,6 %', '2,63'],
         ['5 o más episodios depresivos', '81,9 %', '58,3 %', '4,00'],
         ['Rasgos atípicos', '56,6 %', '31,2 %', '2,00'],
         ['TB en familiares', '44,7 %', '24,5 %', '1,61'],
         ['Comorbilidad del eje I', '59,8 %', '44,6 %', '1,21 ns'],
         ['Hipersomnia', '42,3 %', '22,4 %', '1,72'],
         ['Síntomas psicóticos', '7,7 %', '8,0 %', 'ns']],
        [dict(title='Clasificación', pill='E · P1117', body=[
            'El modelo de recurrencia, hipomanía, atipia y familia clasificó bien al 79 % (sensibilidad 74 %, especificidad '
            '76 %); la hipersomnia sola, al 69 %. Con corte en la mediana (23 años), igual.']),
         dict(title='Propuesta del autor', pill='H · P1117', body=[
            'Ordenar los trastornos del ánimo por edad de inicio y recurrencia, no por polaridad. Sugiere que los '
            'estabilizadores rendirían más que los antidepresivos en el inicio temprano, sin datos propios.']),
         dict(title='Lectura', pill='I', body=[
            'La edad de inicio arrastra rasgos de bipolaridad aun dentro de la depresión unipolar; casa con el inicio precoz y '
            'la recurrencia que preceden al diagnóstico (p. %d).' % pg_new('ageonset')])],
        'benz09')
    _extra(it, 401, 'Frecuencia en el inicio temprano y en el tardío (P1117)',
           [('Hipomanía, temprano', 77.8, '77,8 %'), ('Hipomanía, tardío', 46.6, '46,6 %'),
            ('5 o más EDM, temprano', 81.9, '81,9 %'), ('5 o más EDM, tardío', 58.3, '58,3 %'),
            ('Atípica, temprano', 56.6, '56,6 %'), ('Atípica, tardío', 31.2, '31,2 %')],
           100.0, 330, TEAL,
           'Porcentajes en 321 pacientes de inicio temprano y 409 de inicio tardío; TB II y depresión unipolar juntos.',
           'benz09', pitch=14.5)
    return it


# ================================================================== Wang 2023
def wang23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Inicio maníaco o depresivo y cognición en la eutimia: 168 TB (2023)', 'CURSO · POLARIDAD DE INICIO IV',
        'E · P1118 (transversal en un hospital de Jining, China, 2020–2021, Frontiers in Psychiatry, 2023) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('cogphase'), pg_new('cogbp')),
        'Eutímicos, ambos grupos rindieron peor que los controles en atención, memoria de trabajo y función ejecutiva; '
        'peor aún los que empezaron por la depresión.',
        'Diseño y resultados (P1118)',
        [('Muestra', '168 TB hospitalizados (CIE-10) con dos semanas de eutimia (BRMS 5 o menos, HAMD-24 7 o menos) y 75 '
                     'controles del propio hospital. Media de 27 años y 3,5 ingresos; valproato con olanzapina.'),
         ('Inicio', 'Maníaco en 73 (43,5 %) y depresivo en 95 (56,5 %). El inicio maníaco fue algo más tardío (24,0 frente a '
                    '22,3 años) y más masculino (73 % frente a 43 % de varones).'),
         ('Pruebas', 'Atención sostenida (CPT de pares idénticos), dígitos directos e inversos y test de clasificación de '
                     'tarjetas de Wisconsin (WCST).'),
         ('Hallazgo', 'Orden constante: controles, inicio maníaco, inicio depresivo. Los errores perseverativos no '
                      'difirieron. En el inicio maníaco, el WCST empeoró con los ingresos y con el BRMS residual.'),
         ('Estado', 'Parcial. Muestra pequeña de un centro, sin ajuste por sexo, estudios ni tratamiento, y polaridad de inicio '
                    'tomada de la historia (E4).', ESTADO['Parcial'])],
        'Rendimiento cognitivo, medianas (P1118, tablas 3–5)',
        [('Prueba', 524), ('Controles', 820), ('Maníaco', 920), ('Depresivo', 1020)],
        [['CPT, 2 dígitos', '3,68', '2,78', '2,23'],
         ['CPT, 4 dígitos', '1,84', '0,86', '0,50'],
         ['Dígitos inversos', '5', '4', '3'],
         ['WCST, categorías completadas', '6', '6', '4'],
         ['WCST, % de aciertos', '74,5', '66,3', '55,5'],
         ['WCST, % de nivel conceptual', '70,2', '63,3', '45,3'],
         ['WCST, respuestas perseverativas', '11', '20', '34']],
        [dict(title='Grupos no comparables', pill='E · P1118', body=[
            'Los controles eran más jóvenes y con más estudios (13,8 frente a 11–12 años), y los grupos de pacientes difieren '
            'en sexo; ninguna comparación se ajustó ni se corrigió por pruebas múltiples.']),
         dict(title='Gravedad', pill='E · P1118', body=[
            'El inicio depresivo tuvo más ingresos (3,9 frente a 3,0; p 0,059) y algo más de psicosis (40 % frente a 26 %; '
            'p 0,058), lo que puede explicar parte del peor rendimiento.']),
         dict(title='Lectura', pill='I', body=[
            'Un primer dato, débil, de que la polaridad de inicio se asocia a la cognición eutímica; los déficits por fase y '
            'dominio están en la p. %d.' % pg_new('cogphase')])],
        'wang23')
    _extra(it, 401, 'WCST, % de nivel conceptual (P1118)',
           [('Controles', 70.19, '70,2'), ('Inicio maníaco', 63.30, '63,3'), ('Inicio depresivo', 45.31, '45,3'),
            ('Aciertos, controles', 74.49, '74,5 %'), ('Aciertos, maníaco', 66.3, '66,3 %'),
            ('Aciertos, depresivo', 55.47, '55,5 %')],
           100.0, 330, RED,
           'Medianas; Kruskal-Wallis, p < 0,001 para ambas medidas.',
           'wang23', pitch=14.5)
    return it


for _f in (kalm21, tundo15, benz09, wang23):
    _f.nofix = True

PLACE = [('6', 72, kalm21), ('6', 'kalm21', tundo15), ('6', 'tundo15', benz09), ('6', 'benz09', wang23)]
