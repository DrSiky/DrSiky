"""Atlas v4.55 · depresión bipolar frente a unipolar, lote 6: depresión mixta (II) (P1068–P1070).

Tres láminas con la ficha común (pages48), en el cap. 4 tras miller16:
1. Depresión ansiosa y depresión mixta de Koukopoulos (P1068, 2023).
2. Recurrencia del TDM, bipolaridad y rasgos mixtos en el BRIDGE-II-Mix (P1069, 2018).
3. Estados mixtos en adolescentes bipolares deprimidos (P1070, 2005).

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


# ================================================================== Tundo et al. 2023
def tundo23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión ansiosa y depresión mixta: ¿dos caras de una moneda? (2023)', 'DEPRESIÓN MIXTA · ANSIEDAD',
        'E · P1068 (241 ambulatorios consecutivos con un episodio depresivo mayor, TB 118 y TDM 123, Pisa y Roma, 2015–2016; '
        'observacional prospectivo de 12 semanas) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('benazzi04'), pg_new('mixspec')),
        'El 37 % de los episodios cumplió a la vez el distrés ansioso y la depresión mixta de Koukopoulos; el temperamento '
        'irritable y la YMRS separaron la mixta.',
        'Diseño y resultados (P1068)',
        [('Muestra', '241 ambulatorios consecutivos con HDRS-21 de 14 o más: TB 118 (TB I 31 y TB II 87) y TDM 123; 75 % '
                     'mujeres; edad media de 47,7 años.'),
         ('Grupos', 'Solo distrés ansioso del DSM-5, 53 (22 %); solo mixta de Koukopoulos (tres de ocho criterios), 24 '
                    '(10 %); ambas, 90 (37 %); ninguna, 74 (31 %).'),
         ('Diferencias', 'Primer episodio mixto en el 52 % de la mixta frente al 4 % de la ansiosa; trastorno de ansiedad '
                         'generalizada en el 10 % de la ansiosa y en ninguna mixta.'),
         ('Regresión', 'Frente al episodio puro, la mixta sola se asoció al temperamento irritable (OR 1,20; IC 1,09–1,33) y '
                       'a la YMRS (1,69; 1,29–2,22); la forma con ambas, solo a la YMRS (1,70).'),
         ('Estado', 'Parcial. Muestra pequeña para cuatro grupos y criterios de Koukopoulos sin consenso; los autores admiten '
                    'falta de potencia (E4).', ESTADO['Parcial'])],
        'Perfil por grupo (P1068, tablas 1 a 4)',
        [('Variable', 524), ('Ansiosa', 800), ('Mixta', 920), ('Ambas', 1040)],
        [['Temperamento irritable (TEMPS-M)', '0,36', '0,58', '0,44'],
         ['YMRS al ingreso', '0,96', '3,5', '2,8'],
         ['Primer episodio mixto', '4 %', '52 %', '22,8 %'],
         ['Respuesta a 12 semanas', '75,9 %', '50,0 %', '36,0 %']],
        [dict(title='Tratamiento', pill='E · P1068', body=[
            'Recibieron antidepresivos el 93,9 % de la ansiosa y el 56,0 % de la mixta; estabilizadores, el 46 y el 88 %; '
            'antipsicóticos de segunda generación, el 26 y el 44 %.']),
         dict(title='Doce semanas', pill='E · P1068', body=[
            'La remisión no difirió (65,5; 50,0; 44,8 y 54,5 %), pero la respuesta sí: 75,9 % en la ansiosa frente a 36,0 % '
            'con ambas condiciones (p 0,003).']),
         dict(title='Lectura', pill='I', body=[
            'Ansiedad y excitación comparten la tensión interna y la inquietud. El DSM-5 excluyó la irritabilidad y la '
            'agitación por solapadas (p. %d).' % pg_new('kim16')])],
        'tundo23')
    _extra(it, 405, 'Reparto de los 241 episodios depresivos (P1068)',
           [('Ambas condiciones', 37.0, '37 %'), ('Ninguna (episodio puro)', 31.0, '31 %'),
            ('Solo distrés ansioso', 22.0, '22 %'), ('Solo mixta de Koukopoulos', 10.0, '10 %')],
           40.0, 330, TEAL,
           'En total, el 47 % tuvo depresión mixta de Koukopoulos y el 59 % distrés ansioso; el 49 % de la muestra era bipolar.',
           'tundo23')
    return it


# ================================================================== Mazzarini et al. 2018
def mazz18(n, part):
    _sync()
    it = _lamina(
        n, part, 'Recurrencia del TDM, bipolaridad y rasgos mixtos (2018)', 'DEPRESIÓN MIXTA · RECURRENCIA',
        'E · P1069 (2.347 pacientes con TDM del BRIDGE-II-Mix, ocho países y 239 centros, 2009–2010; transversal) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('benakis08'), pg_new('mixprev')),
        'Con más de tres episodios, el TDM tuvo más del doble de especificador bipolar y más depresión mixta, sobre todo con '
        'los criterios amplios RBDC.',
        'Diseño y resultados (P1069)',
        [('Muestra', '2.347 pacientes con TDM: recurrencia alta (más de tres episodios) 1.263 (53,8 %) frente a baja 1.084; '
                     'corrección de Bonferroni con alfa de 0,0015.'),
         ('Perfil', 'Con recurrencia alta, más edad (47,6 frente a 40,4 años), inicio más precoz (31,8 frente a 35,3), '
                    'historia familiar bipolar (16,9 frente a 9,1 %) y rasgos atípicos (8,4 frente a 4,2 %).'),
         ('Curso', 'Intentos de suicidio, 28,2 frente a 13,5 %; viraje o labilidad con antidepresivos, 24,9 frente a 6,9 % '
                   '(OR 4,47); resistencia, 39,1 frente a 15,2 %.'),
         ('Regresión', 'Inicio antes de los 30 años, episodio actual de un mes o menos, manía o hipomanía en familiares de '
                       'primer grado, intentos, resistencia, virajes y rasgos atípicos, mixtos o psicóticos.'),
         ('Estado', 'Parcial. Transversal, con un corte de recurrencia arbitrario y sin seguimiento que mida la conversión '
                    'al TB (E4).', ESTADO['Parcial'])],
        'Recurrencia alta frente a baja (P1069, tabla 3)',
        [('Especificador', 524), ('Alta', 820), ('Baja', 920), ('OR', 1030)],
        [['Bipolaridad (RBDC)', '41,5 %', '16,8 %', '3,51'],
         ['TB I (RBDC)', '24,1 %', '6,5 %', '4,52'],
         ['Depresión mixta (RBDC)', '28,7 %', '21,0 %', '1,51'],
         ['Depresión mixta (DSM-5)', '7,9 %', '2,9 %', '2,92']],
        [dict(title='Síntomas', pill='E · P1069', body=[
            'Once de los catorce síntomas hipomaníacos RBDC fueron más frecuentes con recurrencia alta, como la impulsividad '
            '(15,2 frente a 8,0 %); la irritabilidad no difirió.']),
         dict(title='Recurrencia', pill='E · P1069', body=[
            'Los autores retoman a Goodwin y Jamison: la recurrencia, más que la polaridad, explicaría la heterogeneidad del '
            'TDM y su lugar en el espectro maníaco-depresivo.']),
         dict(title='Lectura', pill='I', body=[
            'La recurrencia alta reúne en esta muestra más bipolaridad, más virajes y más resistencia (P1069). La conversión '
            'medida con seguimiento está en la p. %d.' % pg_new('conversion')])],
        'mazz18')
    _extra(it, 405, 'Bipolaridad y depresión mixta con recurrencia alta (P1069)',
           [('Bipolaridad (RBDC)', 41.5, '41,5 %'), ('Depresión mixta (RBDC)', 28.7, '28,7 %'),
            ('TB I (RBDC)', 24.1, '24,1 %'), ('Depresión mixta (DSM-5)', 7.9, '7,9 %')],
           45.0, 330, NAVY,
           'Con recurrencia baja, 16,8; 21,0; 6,5 y 2,9 %. Los criterios RBDC captaron más rasgos bipolares y mixtos que el '
           'DSM-5.',
           'mazz18')
    return it


# ================================================================== Dilsaver, Benazzi y Akiskal 2005
def dils05(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estados mixtos en adolescentes bipolares deprimidos (2005)', 'DEPRESIÓN MIXTA · ADOLESCENCIA',
        'E · P1070 (247 adolescentes hispanos de 12 a 17 años con un episodio depresivo mayor, clínica comunitaria de Rio '
        'Grande City, Texas; cribado estructurado) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('kidmania'), pg_new('convyouth')),
        'De cada diez adolescentes bipolares que consultaron deprimidos, ocho estaban en un estado mixto, con episodio '
        'depresivo e hipomaníaco o maníaco plenos.',
        'Diseño y resultados (P1070)',
        [('Muestra', '247 adolescentes con un episodio depresivo mayor del DSM-IV; 100 (40,5 %) cumplían criterios de TB I o '
                     'II: 58 % chicos y edad media de 14,6 años.'),
         ('Definición', 'Estado mixto: criterios plenos del DSM-IV de episodio depresivo mayor y de hipomanía o manía a la vez, '
                        'durante una semana continua o más del episodio índice.'),
         ('Mixtos (82)', '56,1 % chicos; rasgos psicóticos 54,9 %, sin trastorno formal del pensamiento; historia familiar de '
                         'TB 31,7 %; ideación suicida 67,1 % y autolesiones 51,2 %.'),
         ('Sexo', 'Las chicas en estado mixto tuvieron más ideación suicida (86,1 frente a 52,2 %) y más autolesiones (80,6 '
                  'frente a 28,3 %) que los chicos.'),
         ('Estado', 'Parcial. Población hispana con enfermedad grave, un solo centro y diseño transversal, sin evaluación '
                    'ciega (E4).', ESTADO['Parcial'])],
        'Estado mixto por sexo (P1070)',
        [('Variable', 524), ('Chicos (46)', 820), ('Chicas (36)', 940), ('Total (82)', 1050)],
        [['Rasgos psicóticos', '58,7 %', '50,0 %', '54,9 %'],
         ['Historia familiar de TB', '28,3 %', '36,1 %', '31,7 %'],
         ['Ideación suicida', '52,2 %', '86,1 %', '67,1 %'],
         ['Autolesiones', '28,3 %', '80,6 %', '51,2 %']],
        [dict(title='Ritmo diario', pill='E · P1070', body=[
            'Los síntomas maníacos aparecían a menudo solo por la tarde o la noche, con inversión del ciclo de sueño y vigilia; '
            'ningún estado mixto lo había inducido un antidepresivo.']),
         dict(title='Tratamiento', pill='E · P1070', body=[
            'Los autores advierten que los antidepresivos sin estabilizador pueden agravar estos estados: la presentación '
            'mixta pide otro tratamiento.']),
         dict(title='Lectura', pill='I', body=[
            'En los adolescentes, los autores vieron aparecer la excitación a menudo solo por la tarde o la noche '
            '(P1070). La manía en la infancia, en la p. %d.' % (pg_new('kidmania'))])],
        'dils05')
    _extra(it, 405, 'Los 82 adolescentes en estado mixto (P1070)',
           [('Ideación suicida', 67.1, '67,1 %'), ('Rasgos psicóticos', 54.9, '54,9 %'),
            ('Autolesiones', 51.2, '51,2 %'), ('Historia familiar de TB', 31.7, '31,7 %')],
           75.0, 330, RED,
           'En los 165 no mixtos (18 bipolares y 147 con TDM), los rasgos psicóticos bajaron al 32,7 %.',
           'dils05')
    return it


for _f in (tundo23, mazz18, dils05):
    _f.nofix = True

PLACE = [('4', 'miller16', tundo23), ('4', 'tundo23', mazz18), ('4', 'mazz18', dils05)]
