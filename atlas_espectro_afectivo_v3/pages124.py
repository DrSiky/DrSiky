"""Atlas v4.46 · psicopatología de la manía, lote 7: curso y pronóstico de la manía (P1019–P1025).

Seis láminas con la ficha común (pages48), todas en el cap. 6:
1. Duración de la hipomanía en el TB II: dos a tres días frente a cuatro o más (P1024, 2006), tras la edad de inicio.
2. Ciclación rápida en la manía hospitalizada, EPIMAN-II Mille (P1023, 2008), tras el tratamiento de la ciclación rápida.
3. Primer ingreso por manía: recuperación y primera recurrencia, McLean-Harvard (P1019, 2003), tras el riesgo de nuevo episodio.
4. Reingreso y nuevas manías tras el episodio (P1020, 2014; P1021, 2021).
5. Síntomas residuales en la remisión (P1022, 2024), tras los síntomas residuales en la eutimia.
6. Cognición durante la manía (P1025, 2015), tras la cognición por dominio y fase.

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


# ================================================================== Benazzi y Akiskal 2006
def hipodur(n, part):
    _sync()
    it = _lamina(
        n, part, 'Hipomanía de dos a tres días frente a cuatro o más (2006)', 'CURSO · HIPOMANÍA',
        'E · P1024 (346 TB II y 178 depresiones mayores en consulta privada, 2006) | I · el estado lo asigna el atlas | relación con '
        'pp. %d y %d' % (pg_new('angst98'), pg_new('ageonset')),
        'Entre el 27 y el 30 % de las hipomanías del TB II duraron dos o tres días; salvo por los rasgos atípicos, no se '
        'distinguieron de las más largas en los validadores bipolares.',
        'Diseño y resultados (P1024)',
        [('Muestra', 'Consulta privada de Rávena, un solo entrevistador con la SCID-CV modificada (mínimo de dos días): 206 TB II '
                     'deprimidos sin fármacos (grupo B), 140 TB II en remisión (grupo R) y 178 depresiones mayores.'),
         ('Duración', 'Duración más común de la hipomanía: dos o tres días en el 30,0 % (B) y el 27,1 % (R); menos de una semana en '
                      'el 37,8 y el 43,6 %; menos de cuatro semanas en el 72,1 % del grupo R.'),
         ('Corta y larga', 'Hipomanía corta (2–3 días, 62) frente a larga (4 o más, 144): más mujeres (82,2 frente a 63,8 %), más '
                           'comorbilidad del eje I (66,1 frente a 51,3 %) y más rasgos atípicos (70,9 frente a 54,1 %).'),
         ('Validadores', 'Sin diferencias en la edad de inicio (21,1 frente a 21,5 años), la recurrencia depresiva (82,2 frente a '
                         '83,3 %) ni la historia familiar bipolar (51,6 frente a 48,6 %).'),
         ('Estado', 'Parcial. Un solo entrevistador, no ciego, y duración recordada retrospectivamente; consulta privada, sin '
                    'trastorno límite ni consumo de sustancias (E4).', ESTADO['Parcial'])],
        'Validadores: TB II con hipomanía corta o larga frente a depresión mayor (P1024, tablas 3 y 4)',
        [('Validador', 524), ('Corta', 800), ('Larga', 910), ('TDM', 1030)],
        [['Edad de inicio, años', '21,1', '21,5', '32,5'],
         ['Más de cuatro episodios depresivos, %', '82,2', '83,3', '56,7'],
         ['Rasgos atípicos, %', '70,9', '54,1', '35,9'],
         ['Depresión mixta, %', '79,0', '67,3', '41,5'],
         ['Historia familiar bipolar, %', '51,6', '48,6', '17,4']],
        [dict(title='Uno de cada tres', pill='E · P1024', body=[
            'Con el umbral de cuatro días del DSM-IV, uno de cada tres TB II se habría clasificado como depresión mayor. Los autores '
            'proponen un mínimo de dos días.']),
         dict(title='Frente a la depresión mayor', pill='E · P1024', body=[
            'Las dos formas se separaron de la depresión mayor en todos los validadores (p ≤ 0,0003); la hipomanía corta lo hizo '
            'con la misma nitidez que la larga.']),
         dict(title='Lectura', pill='I', body=[
            'Es un dato retrospectivo de una sola consulta, pero coincide con la hipomanía breve de Zúrich (p. %d) y con el mínimo '
            'de dos días de la guía de la ISBD (P264, 2008).' % pg_new('angst98')])],
        'hipodur')
    _extra(it, 405, 'Duración más común de la hipomanía en el TB II, % (P1024, tabla 1)',
           [('2–3 días, deprimidos', 30.0, '30,0'), ('2–3 días, en remisión', 27.1, '27,1'),
            ('Menos de una semana, deprimidos', 37.8, '37,8'), ('Menos de una semana, en remisión', 43.6, '43,6'),
            ('Menos de cuatro semanas, en remisión', 72.1, '72,1')],
           100.0, 330, PURPLE,
           'Grupo B: 206 TB II deprimidos; grupo R: 140 TB II en remisión. En el grupo R, el 82,1 % había tenido más de un episodio '
           'hipomaníaco.',
           'hipodur', pitch=14.5)
    return it


# ================================================================== Azorin et al. 2008
def rc08(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclación rápida en la manía hospitalizada (EPIMAN-II Mille, 2008)', 'CURSO · CICLACIÓN RÁPIDA',
        'E · P1023 (958 ingresados por manía TB I en Francia, 2008) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('rapidcyc'), pg_new('rctreat')),
        'Uno de cada once maníacos ingresados había ciclado rápido en el año previo; seis factores se asociaron de forma '
        'independiente.',
        'Diseño y resultados (P1023)',
        [('Muestra', 'EPIMAN-II Mille: 1.090 ingresados por manía TB I (SCID) en 19 centros franceses (2000–2002); 958 '
                     'clasificables, edad media de 44,4 años, 59 % mujeres y 8,1 episodios previos de media.'),
         ('Definición', 'Cuatro o más episodios en los 12 meses previos: 86 pacientes (9 %), comparados con 872 en curso, clínica, '
                        'escalas, temperamento, comorbilidad y tratamiento.'),
         ('Curso', 'Inicio más temprano, más depresión en el primer episodio, enfermedad más larga, más episodios y '
                   'hospitalizaciones, menos intervalos libres y más intentos de suicidio en el último año.'),
         ('Episodio índice', 'Menos psicosis (34,9 frente a 50,5 %) y más síntomas depresivos y manía mixta; MADRS de 18,1 frente '
                             'a 15,5 y SAPS de 33,9 frente a 40,3.'),
         ('Estado', 'Parcial. Transversal y retrospectivo, solo TB I ingresados; no se midieron otros factores conocidos. '
                    'Financiado por Sanofi-Aventis (E4).', ESTADO['Parcial'])],
        'Temperamento, tiroides y tratamiento en el año previo (P1023)',
        [('Variable', 524), ('Rápida (86)', 790), ('No rápida (872)', 920), ('p', 1060)],
        [['Temperamento ciclotímico, media', '12,5', '10,2', '< 0,0001'],
         ['Enfermedad tiroidea, n', '15', '72', '0,004'],
         ['Estabilizadores, %', '77,8', '57,9', '0,0002'],
         ['Antidepresivos, %', '48,8', '28,4', '0,0002'],
         ['Benzodiacepinas, %', '53,5', '34,6', '0,0005']],
        [dict(title='Seis factores', pill='E · P1023', body=[
            'En la regresión logística se asociaron de forma independiente la enfermedad más larga, los antidepresivos, el curso '
            'sin intervalos libres, el temperamento ciclotímico, la enfermedad tiroidea y una SAPS más baja.']),
         dict(title='Lo que no difirió', pill='E · P1023', body=[
            'De los 15 cicladores rápidos con enfermedad tiroidea, 11 tenían hipotiroidismo. No hubo diferencias en sustancias, '
            'ansiedad ni temperamentos hipertímico, depresivo o irritable.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores lo leen como una sensibilización tardía por antidepresivos o tiroides; el diseño transversal no separa '
            'causa de consecuencia. Tratamiento, en la p. %d.' % pg_new('rctreat')])],
        'rc08')
    _extra(it, 405, 'Escalas en el episodio índice, media (P1023)',
           [('MADRS, ciclación rápida', 18.08, '18,1'), ('MADRS, sin ella', 15.46, '15,5'),
            ('SAPS, ciclación rápida', 33.92, '33,9'), ('SAPS, sin ella', 40.32, '40,3'),
            ('AMDP-AT (ansiedad), ciclación rápida', 22.69, '22,7'), ('AMDP-AT (ansiedad), sin ella', 19.90, '19,9')],
           50.0, 330, RED,
           'Escala de manía de Beigel-Murphy: 37,2 frente a 38,7 (p = 0,04). Todas las diferencias de la figura, p ≤ 0,03.',
           'rc08', pitch=14.5)
    return it


# ================================================================== Tohen et al. 2003
def fem03(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tras el primer ingreso por manía: recuperación y recurrencia (2003)', 'CURSO · PRIMER EPISODIO',
        'E · P1019 (166 primeros ingresos por manía o estado mixto, seguidos de dos a cuatro años, 2003) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_old(74), pg_old(71)),
        'Casi todos se recuperaron del síndrome, pero solo cuatro de cada diez recuperaron su función previa a los dos años; el '
        '57 % viró o tuvo un episodio nuevo.',
        'Diseño y resultados (P1019)',
        [('Muestra', 'Primer ingreso por manía o estado mixto TB I en el McLean (1989–1996): 166 de 173 reclutados, edad media de '
                     '32,5 años, 54,2 % varones y 88,6 % con psicosis; seguimiento medio de 4,9 años.'),
         ('Definiciones', 'Recuperación sindrómica (sin criterios DSM-IV), sintomática (YMRS de 5 o menos y HDRS de 8 o menos) y '
                          'funcional (situación laboral y residencial previa); recurrencia, tras ocho semanas de remisión.'),
         ('Recuperación', 'Sindrómica en el 97,6 % a los dos años (mediana de 5,6 semanas): el 76,5 % a los 3 meses y el 91,6 % al '
                          'año. Sintomática en el 71,7 % y funcional en el 43,1 %.'),
         ('Predictores', 'Recuperación sindrómica antes con estancia breve (HR 1,99), sexo femenino (1,72) y depresión basal baja '
                         '(1,65); funcional con más de 30 años (OR 3,28) y estancia breve (2,82).'),
         ('Estado', 'Parcial. Un solo hospital, tratamiento naturalista y datos incompletos de recuperación sintomática (92 de 166) '
                    'y funcional (137). Primer autor de Lilly (E4).', ESTADO['Parcial'])],
        'Desenlaces a dos años (P1019, tabla 2)',
        [('Desenlace', 524), ('n', 790), ('%', 900), ('Mediana, sem.', 990)],
        [['Recuperación sindrómica', '162/166', '97,6', '5,6'],
         ['Viraje sin recuperación', '32/166', '19,3', '3,4'],
         ['Nuevo episodio maníaco o mixto', '31/154', '20,1', '31,6'],
         ['Nuevo episodio depresivo', '31/154', '20,1', '17,7'],
         ['Sin nuevo episodio', '92/154', '59,7', '—']],
        [dict(title='Polos opuestos', pill='E · P1019', body=[
            'Predijeron una nueva manía la psicosis congruente (HR 2,79), el estatus ocupacional bajo (2,53) y la presentación '
            'maníaca (3,38); una depresión, el estatus alto (5,08), la presentación mixta (4,52) y la comorbilidad (2,60).']),
         dict(title='Tratamiento', pill='E · P1019', body=[
            'Al alta, el 75,3 % tomaba antipsicóticos y el 68,7 % litio; a los 24 meses, el 17,0 y el 38,5 %, y el 35,6 % no '
            'tomaba nada. Los antidepresivos se asociaron, sin significación, a una recuperación más lenta.']),
         dict(title='Lectura', pill='I', body=[
            'Recuperarse del síndrome no es recuperar la vida: más de la mitad no volvió a su nivel laboral o residencial. Riesgo de '
            'un nuevo episodio en otras cohortes, en la p. %d.' % pg_old(74)])],
        'fem03')
    _extra(it, 405, 'Desenlaces a dos años tras el primer ingreso por manía, % (P1019)',
           [('Recuperación sindrómica', 97.6, '97,6'), ('Recuperación sintomática', 71.7, '71,7'),
            ('Recuperación funcional', 43.1, '43,1'), ('Viraje sin recuperación', 19.3, '19,3'), ('Nuevo episodio', 40.3, '40,3')],
           100.0, 330, TEAL,
           'La estancia índice bajó de 43,7 días en 1989 a 10,8 en 1996. El 13,3 % recuperó la función y la volvió a perder.',
           'fem03', pitch=14.5)
    return it


# ================================================================== Woo et al. 2014 y Tokumitsu et al. 2021
def manpred(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tras el episodio: reingreso y nuevas manías (Corea, 2014; Japón, 2021)', 'CURSO · RECAÍDA',
        'E · P1020 (254 primeros episodios maníacos dados de alta, 2014) y P1021 (2.231 ambulatorios, 2021) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('fem03'), pg_old(74)),
        'Uno de cada seis primeros maníacos reingresó en un año; en consulta, tres de cada diez tuvieron una manía o hipomanía, '
        'sobre todo con ciclación rápida.',
        'Diseño y resultados (P1020, P1021)',
        [('Corea', 'Siete hospitales, altas de 2003 a 2010 por primer episodio maníaco TB I con antipsicótico atípico y litio (104) '
                   'o valproato (150); edad media de 36,4 años, 55,9 % con psicosis.'),
         ('Reingreso', 'Al año reingresó el 17,3 %: 23,1 % con litio frente a 13,3 % con valproato (p = 0,044). Lo predijo la '
                       'CGI-BP de gravedad al alta (HR 1,92); el litio quedó en el límite (HR 1,80; p = 0,055).'),
         ('Japón', 'MUSUBI: 176 clínicas, historias revisadas de 2016 a 2017; 2.231 pacientes CIE-10 (35,6 % TB I), mediana de '
                   '50 años. El 29,1 % tuvo un episodio maníaco o hipomaníaco en el año.'),
         ('Antidepresivos', 'El antidepresivo basal no se asoció a la manía (OR 0,87; 0,70–1,08), ni tampoco ninguna clase: los '
                            'ISRS, en el 18,0 % tanto de quienes la tuvieron como de quienes no.'),
         ('Estado', 'Parcial. Ambos retrospectivos; en Corea se excluyó a quien dejó el tratamiento más de un mes, y en Japón el '
                    'diagnóstico fue clínico y no separa manía de hipomanía (E4).', ESTADO['Parcial'])],
        'Predictores de manía o hipomanía en un año (P1021, tabla 2)',
        [('Variable', 524), ('OR', 860), ('IC 95 %', 990)],
        [['Estado maníaco basal (ref.: depresivo)', '4,54', '3,13–6,58'],
         ['Ciclación rápida', '3,86', '2,84–5,24'],
         ['Estado mixto basal (ref.: depresivo)', '2,32', '1,65–3,26'],
         ['Abuso de sustancias', '1,58', '1,02–2,44'],
         ['TB II frente a TB I', '0,55', '0,44–0,68']],
        [dict(title='Gravedad al alta', pill='E · P1020', body=[
            'Los reingresados salieron con una GAF de 57,6 frente a 62,4 y una CGI-BP de 3,4 frente a 3,0. Por manía o estado '
            'mixto reingresó el 11,5 % con litio y el 5,3 % con valproato.']),
         dict(title='Ciclación y función', pill='E · P1021', body=[
            'Ciclaban rápido el 24,6 % de quienes tuvieron una manía y el 5,7 % de los demás; partían en remisión el 26,4 frente al '
            '49,4 %. Trastorno de personalidad: OR 1,80; cada categoría peor de la GAF: 1,54.']),
         dict(title='Lectura', pill='I', body=[
            'La ventaja del valproato es observacional, sin aleatorizar y con una exclusión que favorece a los cumplidores. El dato '
            'japonés mide la prescripción basal, no el viraje durante una depresión tratada.'])],
        'manpred')
    _extra(it, 405, 'Reingreso al año del primer episodio maníaco, % (P1020)',
           [('Cualquier causa, litio', 23.1, '23,1'), ('Cualquier causa, valproato', 13.3, '13,3'),
            ('Manía o estado mixto, litio', 11.5, '11,5'), ('Manía o estado mixto, valproato', 5.3, '5,3'),
            ('Depresión, litio', 10.6, '10,6'), ('Depresión, valproato', 8.0, '8,0')],
           30.0, 330, NAVY,
           'Ambos con un antipsicótico atípico. Tiempo medio hasta el reingreso: 310 días con litio y 340 con valproato (p = 0,031).',
           'manpred', pitch=14.5)
    return it


# ================================================================== Zhao et al. 2024
def resid24(n, part):
    _sync()
    it = _lamina(
        n, part, 'Síntomas residuales en la remisión (Pekín, 2024)', 'CURSO · RESIDUO',
        'E · P1022 (242 ambulatorios en remisión, 2024) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(79), pg_old(78)),
        'La mitad de los pacientes en remisión conservaba síntomas residuales, sobre todo depresivos; la conducta arriesgada e '
        'irritable del MDQ fue el factor más asociado al residuo.',
        'Diseño y resultados (P1022)',
        [('Muestra', 'Hospital Anding de Pekín (2015–2016): 242 ambulatorios en remisión, sin episodio en los tres últimos meses, '
                     'HAMD-17 de 14 o menos y YMRS de 12 o menos; edad media de 34,8 años, 79 % TB I.'),
         ('Residuo', 'Depresivo con un QIDS-SR16 de 5 o más; maníaco con un MDQ de 7 o más. Hubo residuo en 124 de 241 (51,5 %): '
                     'depresivo en 111 y maníaco en 29.'),
         ('Diferencias', 'Con residuo: HAMD de 4,6 frente a 1,7 y QIDS de 10,0 frente a 2,9; la YMRS no difirió (1,79 frente a '
                         '1,47). Peor calidad de vida psicológica (12,77 frente a 15,34; d = 1,09).'),
         ('Redes', 'La red de síntomas difirió entre quienes tenían residuo y quienes no (invariancia 0,40; p = 0,025), con más '
                   'conectividad global (3,63 frente a 1,31; p = 0,002).'),
         ('Estado', 'Parcial. Transversal y de un centro; el MDQ es un cribado de toda la vida, no validado como medida de residuo, '
                    'y los nodos son puntuaciones de escalas, no síntomas (E4).', ESTADO['Parcial'])],
        'Factores asociados al residuo, regresión logística (P1022)',
        [('Factor', 524), ('OR', 860), ('IC 95 %', 990)],
        [['MDQ, factor 2 (conducta arriesgada e irritable)', '17,1', '5,17–75,4'],
         ['QIDS-SR16', '5,28', '3,24–10,4'],
         ['MDQ, factor 1', '1,51', '0,99–2,47'],
         ['Tiempo del diagnóstico al tratamiento', '0,88', '0,72–1,01']],
        [dict(title='El MDQ por factores', pill='E · P1022', body=[
            'Con residuo, el factor 2 del MDQ (conducta arriesgada e irritable) fue de 1,22 frente a 0,21 (d = 0,70), y el factor '
            '3, de 1,23 frente a 0,41 (d = 0,88).']),
         dict(title='Residuo depresivo', pill='E · P1022', body=[
            'Entre quienes tenían o no residuo depresivo, la red no difirió (0,244; p = 0,404), aunque con residuo fue más laxa. '
            'Los 29 con residuo maníaco no bastaron para estimar su propia red.']),
         dict(title='Lectura', pill='I', body=[
            'Como el MDQ mide síntomas de toda la vida, su asociación con el residuo es en parte circular. Aun así, invita a buscar '
            'lo maníaco en la eutimia. Residuo y función, en la p. %d.' % pg_old(79)])],
        'resid24')
    _extra(it, 405, 'Calidad de vida (WHOQOL-BREF) con y sin residuo, media (P1022)',
           [('Psicológica, con residuo', 12.77, '12,77'), ('Psicológica, sin residuo', 15.34, '15,34'),
            ('Física, con residuo', 12.41, '12,41'), ('Física, sin residuo', 14.07, '14,07'),
            ('Social, con residuo', 12.69, '12,69'), ('Social, sin residuo', 14.77, '14,77')],
           20.0, 330, TEAL,
           'Dominios de 4 a 20 puntos. En el psicológico, d = 1,09. Los grupos no difirieron en datos demográficos ni en la '
           'historia clínica.',
           'resid24', pitch=14.5)
    return it


# ================================================================== Vrabie et al. 2015
def cogman(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cognición durante la manía (Bucarest, 2015)', 'COGNICIÓN · FASE',
        'E · P1025 (137 TB I en cuatro estados y 62 controles, 2015) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('cogphase'), pg_new('neurotests')),
        'Los bipolares rindieron peor que los controles en los seis dominios; en la manía, la memoria verbal y de trabajo y la '
        'función ejecutiva fueron las más afectadas.',
        'Diseño y resultados (P1025)',
        [('Muestra', 'Hospital Al. Obregia de Bucarest (2012–2015): 137 TB I de 18 a 50 años, 54 en manía o hipomanía (YMRS de 12 o '
                     'más), 32 deprimidos, 30 eutímicos durante seis meses y 21 mixtos; 62 controles.'),
         ('Método', 'Batería BACS en rumano, sin psicosis en el momento de la prueba: memoria verbal y de trabajo, velocidad '
                    'psicomotora, fluidez verbal, atención y velocidad de procesamiento, y función ejecutiva.'),
         ('Frente a controles', 'Peores en todos los dominios (p < 0,0001): fluidez verbal de 46,0 frente a 66,3, memoria de trabajo '
                                'de 18 frente a 27 y función ejecutiva de 13 frente a 21.'),
         ('Curso', 'Predominio de episodios maníacos (más maníacos que depresivos) en el 70,1 %, con peor memoria verbal (−4,23; IC '
                   '−5,42 a −3,04). Los eutímicos tenían menos hospitalizaciones (8,3 frente a 11,7–12,4).'),
         ('Estado', 'Parcial. Transversal, sin control de la medicación (64,2 % con antipsicóticos y 65,7 % con benzodiacepinas) y '
                    'con manía e hipomanía juntas (E4).', ESTADO['Parcial'])],
        'Rendimiento por estado, mediana (P1025, tabla 4)',
        [('Dominio', 524), ('Manía', 770), ('Depresión', 860), ('Eutimia', 960), ('Mixto', 1050)],
        [['Memoria verbal', '37', '41', '45', '40'],
         ['Memoria de trabajo', '14', '20,5', '25', '14'],
         ['Velocidad psicomotora', '54', '48', '58', '46'],
         ['Fluidez verbal', '44,5', '34', '56', '41'],
         ['Atención y velocidad', '42', '41', '48', '40'],
         ['Función ejecutiva', '11,5', '14', '16', '11']],
        [dict(title='La fluidez', pill='E · P1025', body=[
            'Los autores destacan la fluidez verbal como la prueba más baja; en cociente con los controles quedaron más lejos la '
            'función ejecutiva y la memoria de trabajo. En la depresión, la fluidez cayó más que en la manía.']),
         dict(title='Curso grave', pill='E · P1025', body=[
            'El número de manías previas fue lo que más se asoció a una peor memoria verbal; en el subgrupo maníaco, también la edad '
            'de inicio (en positivo), la duración y las hospitalizaciones (en negativo).']),
         dict(title='Lectura', pill='I', body=[
            'El estado mixto rindió casi como la manía en memoria de trabajo y función ejecutiva. Los autores concluyen que el '
            'déficit existe en cualquier fase. Por dominio y fase, en la p. %d.' % pg_new('cogphase')])],
        'cogman')
    _extra(it, 405, 'Rendimiento de los bipolares en % del de los controles (P1025, tabla 2)',
           [('Memoria verbal', 83.2, '83'), ('Velocidad psicomotora', 77.1, '77'), ('Atención y velocidad', 70.6, '71'),
            ('Fluidez verbal', 69.4, '69'), ('Memoria de trabajo', 66.7, '67'), ('Función ejecutiva', 61.9, '62')],
           100.0, 330, PURPLE,
           'Cociente calculado por el atlas a partir de las puntuaciones de la tabla 2 (I); todas las diferencias con los controles, '
           'p < 0,0001.',
           'cogman', pitch=14.5)
    return it


for _f in (hipodur, rc08, fem03, manpred, resid24, cogman):
    _f.nofix = True

PLACE = [('6', 'ageonset', hipodur), ('6', 'rctreat', rc08), ('6', 74, fem03), ('6', 'fem03', manpred),
         ('6', 79, resid24), ('6', 'cogphase', cogman)]
