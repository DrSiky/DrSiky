"""Atlas v4.30 · capítulos 1 y 7: criterios diagnósticos del DSM y de la CIE (P950–P955).

Seis láminas con la ficha común (pages48):
1. Del DSM-I al DSM-5: cómo se definió el trastorno bipolar, 1952–2013 (P953, P955).
2. DSM-5 y el borrador de la CIE-11: convergencias y divergencias, 2014 (P952).
3. Energía o actividad en el criterio A: cuántos diagnósticos se pierden (P951).
4. AREDOC: criterios reescritos con datos de pacientes (P950; fase I, P282).
5. Hipomanía con antidepresivos: efecto adverso o bipolaridad (P955).
6. Criterios de riesgo bipolar (BAR) a diez años (P954; P866), en el capítulo 7.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, OCHRE, TEAL, NAVY, BLUE
from pages41 import GREEN

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== del DSM-I al DSM-5
def dsmhist(n, part):
    _sync()
    it = _lamina(
        n, part, 'Del DSM-I al DSM-5: cómo se definió el trastorno bipolar (1952–2013)', 'CRITERIOS · HISTORIA',
        'H · E · P953 (revisión, 2016), P955 (2004) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(4), pg_new('icddsm')),
        'En seis ediciones, la enfermedad maníaco-depresiva pasó de reacción psicótica a trastorno definido por episodios, y el '
        'DSM-III cambió la recurrencia por la polaridad como eje del diagnóstico.',
        'Seis ediciones',
        [('DSM-I y DSM-II (1952, 1968)', 'Primero «reacción maníaco-depresiva», entre las psicosis; después «enfermedad '
                                         'maníaco-depresiva», entre los trastornos afectivos, con un tipo circular que exige un '
                                         'episodio de cada polo. Lo mixto queda en «otro».'),
         ('DSM-III (1980)', 'Criterios por episodio y separación de la depresión unipolar y la bipolar: cualquier manía hace bipolar '
                            'el cuadro. Manía con tres síntomas (cuatro si el ánimo solo es irritable) durante una semana, o '
                            'cualquier duración si hay ingreso. Aparece la hipomanía.'),
         ('DSM-III-R y DSM-IV (1987, 1994)', 'La «inquietud física» pasa a «agitación psicomotora». El DSM-IV define el episodio '
                                             'mixto y el hipomaníaco, de cuatro días, sin deterioro marcado ni psicosis.'),
         ('DSM-5 (2013)', 'El criterio A exige ánimo alterado y, además, más actividad o energía. El episodio mixto pasa a '
                          'especificador, y bipolares y depresivos ocupan capítulos distintos.'),
         ('Estado', 'Marco. Revisión histórica de los textos del DSM (E6); no compara la validez de cada edición.', ESTADO['Marco'])],
        'Nombre y novedad principal de cada edición (P953)',
        [('Edición', 524), ('Nombre', 650), ('Novedad', 860)],
        [['DSM-I (1952)', 'Reacción maníaco-depresiva', 'Entre las psicosis; tres tipos'],
         ['DSM-II (1968)', 'Enfermedad maníaco-depresiva', 'Trastorno afectivo; tipo circular'],
         ['DSM-III (1980)', 'Trastorno bipolar', 'Criterios por episodio; hipomanía'],
         ['DSM-III-R (1987)', 'Trastorno bipolar', 'Síndrome hipomaníaco'],
         ['DSM-IV (1994)', 'Trastorno bipolar', 'Episodios mixto e hipomaníaco'],
         ['DSM-5 (2013)', 'Bipolares y relacionados', 'Actividad o energía en el A']],
        [dict(title='De la recurrencia a la polaridad', pill='H · P953', body=[
            'Hasta el DSM-II, el rasgo central era la tendencia a remitir y recurrir. Desde el DSM-III, lo que decide es la '
            'presencia de manía: el bipolar exige una manía pero no una depresión, y la ciclotimia exige ambos polos.']),
         dict(title='Lo inducido por fármacos', pill='E · P953 · P955', body=[
            'El DSM-III-R incluía en el espectro bipolar la hipomanía con antidepresivos; el DSM-IV la excluyó del bipolar I. '
            'El DSM-5 cuenta la manía que persiste más allá del efecto fisiológico; uno o dos síntomas no bastan para hipomanía.']),
         dict(title='Lectura', pill='I', body=[
            'Cada edición movió el umbral. Las prevalencias y las tasas de viraje medidas con ediciones distintas no se pueden '
            'comparar sin más, y conviene anotar con qué criterios se hizo cada estudio.'])],
        'dsmhist')
    _extra(it, 405, 'Viñeta de manía DSM-IV con alucinaciones auditivas: qué diagnosticaron los psiquiatras (P953, %)',
           [('Trastorno psicótico', 41.5, '41,5 %'), ('Episodio maníaco', 37.3, '37,3 %'),
            ('Trastorno bipolar', 16.9, '16,9 %'), ('Otro diagnóstico', 3.5, '3,5 %')],
           50.0, 330, PURPLE,
           'Meyer y Meyer (2009), según P953. Una sola alucinación desplazó casi la mitad de los diagnósticos hacia la psicosis, '
           'aunque el tratamiento propuesto no cambió (I).', 'dsmhist')
    return it


# ================================================================== DSM-5 y CIE-11 beta
def dsmicd11(n, part):
    _sync()
    it = _lamina(
        n, part, 'DSM-5 y el borrador de la CIE-11: convergencias y divergencias (2014)', 'CRITERIOS · CLASIFICACIONES',
        'E · P952 (revisión, 2014) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('icddsm'), pg_new('dsmhist')),
        'Un año después del DSM-5, la versión beta de la CIE-11 coincidía en exigir más actividad y en reconocer el bipolar II, '
        'pero conservaba el episodio mixto y no operativizaba el espectro.',
        'Qué compara la revisión',
        [('Método (P952)', 'Criterios del DSM-5 frente a la versión beta de la CIE-11, consultada en junio de 2014, y artículos de '
                           'World Psychiatry sobre su desarrollo. La CIE-11 final podía cambiar.'),
         ('Convergencias', 'Más actividad o energía como requisito de la hipomanía y la manía; bipolar II con categoría propia; '
                           'bipolar I con un solo episodio maníaco; la manía inducida por tratamientos cuenta como bipolar.'),
         ('Divergencias', 'La CIE-11 beta mantiene el episodio mixto, el trastorno mixto ansioso-depresivo y el duelo como '
                          'exclusión de la depresión mayor; no recoge el espectro subumbral y añade «inicio en la infancia».'),
         ('Dimensiones', 'El DSM-5 añade en su sección III medidas transversales (depresión, ira, ansiedad, sustancias); la CIE-11 '
                         'beta no las contempla.'),
         ('Estado', 'Parcial. Revisión de expertos sobre un borrador (E6); las divergencias deben cotejarse en el texto aprobado de '
                    'la CIE-11.', ESTADO['Parcial'])],
        'Seis puntos de encuentro y desencuentro (P952, tablas 1 y 2)',
        [('Aspecto', 524), ('DSM-5 (2013)', 760), ('CIE-11 beta (2014)', 950)],
        [['Actividad o energía en el A', 'Requisito', 'Requisito'],
         ['Bipolar II', 'Se mantiene', 'Categoría nueva'],
         ['Episodio mixto', 'Pasa a especificador', 'Se mantiene'],
         ['Espectro subumbral', '«Otros especificados»', 'No se considera'],
         ['Duelo y depresión mayor', 'Ya no excluye', 'Excluye'],
         ['Mixto ansioso-depresivo', 'Eliminado', 'Se mantiene']],
        [dict(title='Lo que el DSM-5 no aceptó', pill='E · P952', body=[
            'No acortó los cuatro días de la hipomanía (la de dos o tres días va a «otros especificados»), no separó la depresión '
            'bipolar de la unipolar como proponía la ISBD, no suprimió el esquizoafectivo ni añadió la polaridad predominante.']),
         dict(title='Marcadores que faltan', pill='E · P952', body=[
            'Los autores señalan que el DSM no recoge el suicidio de un familiar de primer grado ni los intentos previos, bien '
            'apoyados como marcadores de riesgo, y sí el especificador posparto, sin valor pronóstico demostrado en la depresión bipolar.']),
         dict(title='Lectura', pill='I', body=[
            'La armonización avanzó en la definición de la hipomanía y se separó en lo mixto. Para comparar estudios hechos con una '
            'u otra clasificación, el punto crítico es el episodio mixto.'])],
        'dsmicd11')
    _extra(it, 405, 'Fiabilidad test-retest en los ensayos de campo del DSM-5 (kappa × 100, según P952)',
           [('Bipolar I', 56, 'κ = 0,56'), ('Bipolar II', 40, 'κ = 0,40'), ('Depresión mayor', 28, 'κ = 0,28'),
            ('Desregulación disruptiva del ánimo', 25, 'κ = 0,25')],
           70.0, 330, NAVY,
           'Ensayos de campo de EE. UU. y Canadá. El bipolar I fue el más fiable de los cuatro, con un acuerdo solo moderado; la '
           'depresión mayor quedó por debajo de 0,30 (I).', 'dsmicd11')
    return it


# ================================================================== energía o actividad en el criterio A
def energya(n, part):
    _sync()
    it = _lamina(
        n, part, 'Energía o actividad en el criterio A: cuántos diagnósticos se pierden', 'CRITERIOS · MANÍA',
        'E · P951 (minirrevisión, 2021) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('dsmicd11'), pg_old(5)),
        'El DSM-5 exige a la vez ánimo alterado y más actividad o energía: en cortes transversales se pierde entre un tercio y la '
        'mitad de las elevaciones; a lo largo de la vida, casi ninguna.',
        'El cambio y sus efectos',
        [('El cambio', 'Con el DSM-IV bastaba el ánimo elevado, expansivo o irritable. El DSM-5 sube la actividad o la energía, antes '
                       'un síntoma B, al criterio A, unida al ánimo con una «y»; la CIE-11 hace lo mismo, según P951.'),
         ('Corte transversal', 'En STEP-BD solo el 52 % de 310 episodios DSM-IV cumplía el DSM-5. En la red BCN, 34 % menos pacientes '
                               'tuvieron alguna visita hipomaníaca o maníaca.'),
         ('Registro diario', 'En 117 pacientes con autorregistro por móvil, el ánimo alto o irritable sin más actividad ocupó el doble '
                             'de tiempo que la combinación exigida.'),
         ('De por vida', 'En la red británica BDRN, el 94 % de los TB I y el 93 % de los TB II tuvieron hiperactividad en algún '
                         'episodio: el diagnóstico vital apenas cambia.'),
         ('Estado', 'Parcial. Minirrevisión que incluye un estudio de sus autores (E6 sobre datos E4); falta saber si el cambio '
                    'altera el pronóstico o el tratamiento.', ESTADO['Parcial'])],
        'Cuatro estudios que miden el efecto del nuevo criterio (según P951)',
        [('Estudio', 524), ('Muestra', 660), ('Resultado', 860)],
        [['STEP-BD (2017)', '310 episodios', '52 % cumplen el DSM-5'],
         ['BCN (2019)', '907 pacientes', '34 % menos con (hipo)manía'],
         ['Móvil (2020)', '117 pacientes', 'Combinado 12 %; solo ánimo 24 %'],
         ['BDRN (2017)', 'Diagnóstico vital', '94 % TB I y 93 % TB II'],
         ['STEP-BD, al año', '—', 'Sin diferencias en GAF ni CGI']],
        [dict(title='Quién queda fuera', pill='E · P951', body=[
            'El estupor maníaco y las manías con síntomas catatónicos, del 10 al 15 % en series DSM-III-R. Quien no cumple el nuevo '
            'criterio A solo cabe en el trastorno bipolar «no especificado».']),
         dict(title='A favor de la energía', pill='E · P951', body=[
            'En BRIDGE, preguntar por la energía o la actividad identificó un 6 % más de TB II. La energía anticipa mejor un episodio '
            'que el ánimo y se puede medir con actigrafía o con el móvil.']),
         dict(title='Lectura', pill='I', body=[
            'Nadie discute que la activación sea central en la manía. Lo que se discute es la conjunción: con «o» en lugar de «y», '
            'el criterio ganaría la activación sin perder a quien tiene el ánimo alterado y aún no la muestra.'])],
        'energya')
    _extra(it, 405, 'Diagnósticos que se conservan al exigir actividad o energía (según P951, %)',
           [('STEP-BD, episodio actual', 52, '52 %'), ('BCN, pacientes con alguna visita', 66, '66 %'),
            ('BDRN, TB I de por vida', 94, '94 %'), ('BDRN, TB II de por vida', 93, '93 %')],
           100.0, 330, TEAL,
           'STEP-BD y BCN miden episodios o visitas; BDRN, el diagnóstico de toda la vida. BCN: 100 menos la reducción del 34 % (I).',
           'energya')
    return it


# ================================================================== AREDOC fase II
def aredoc(n, part):
    _sync()
    it = _lamina(
        n, part, 'AREDOC: criterios bipolares reescritos con datos de pacientes (2020)', 'CRITERIOS · PROPUESTAS',
        'E · P950 (178 bipolares y 33 unipolares, 2020); P282 (fase I, 2018) | I · el estado lo asigna el atlas | relación con pp. '
        '%d y %d' % (pg_new('energya'), pg_new('crdcbp')),
        'Un grupo internacional propone un criterio A sin «anormal», un funcionamiento que puede mejorar, siete dimensiones '
        'sintomáticas y la psicosis como única frontera entre bipolar I y bipolar II.',
        'Diseño y propuesta',
        [('Diseño (P950)', 'De 63 miembros del grupo de trabajo, 11 reclutaron 74 TB I y 104 TB II (Australia, Canadá, EE. UU., '
                           'Polonia). 33 unipolares puntuaron los mismos 96 síntomas pensando en un momento de mucha felicidad.'),
         ('Criterio A', 'Ánimo persistentemente elevado, expansivo o irritable, con sensación de mucha energía, vivido como un '
                        '«exceso» y no como simple felicidad, que suele alternar con depresión. Lo aceptó el 94,6 % de los TB I y el '
                        '97,1 % de los TB II.'),
         ('Funcionamiento', 'Basta un cambio claro, que puede ser un deterioro o una mejoría: la mejoría la refirió el 75,7 % de los '
                            'TB I y el 86,3 % de los TB II.'),
         ('TB I frente a TB II', 'Un solo criterio: delirios o alucinaciones en la elevación. La hospitalización sale de la definición '
                                 'porque funcionaba como indicador de psicosis.'),
         ('Estado', 'Propuesta. Autoinforme retrospectivo, muestra de conveniencia, sin datos de medicación ni de duración; falta '
                    'validarla (E4).', ESTADO['Propuesta'])],
        'Bipolar I frente a bipolar II asignados por el clínico (P950, tablas 2 y 3)',
        [('Variable', 524), ('TB I (74)', 860), ('TB II (104)', 990)],
        [['Hospitalizado en una elevación', '85,1 %', '15,5 %'],
         ['Delirios o alucinaciones', '90,5 %', '36,5 %'],
         ['De la 1.ª elevación al diagnóstico', '2,0 años', '9,2 años'],
         ['Parte del año en eutimia', '52,2 %', '32,6 %'],
         ['Se siente más religioso', '60,8 %', '22,3 %']],
        [dict(title='Siete dimensiones', pill='E · P950', body=[
            'Sueño, desinhibición, distraibilidad, grandiosidad, ira o frustración, habla y gasto. El DSM-5 admite el ánimo irritable '
            'en el criterio A, pero ningún síntoma B recoge la irritabilidad; aquí es un factor de catorce ítems.']),
         dict(title='Lo que no distingue', pill='E · P950', body=[
            'Vestir con más color, perder las preocupaciones, más autoestima, hablar más y sentirse despreocupado fueron igual de '
            'frecuentes en los unipolares contentos. No fijan umbral; sugieren uno alto, de cinco o seis síntomas.']),
         dict(title='Lectura', pill='I', body=[
            'El 30,8 % de los TB II asignados por el clínico refirió delirios: la frontera psicótica no coincide con la práctica. '
            'La propuesta pide un estudio prospectivo con diagnóstico independiente antes de aplicarse.'])],
        'aredoc')
    _extra(it, 405, 'Ítems hipomaníacos afirmados, de media, por grupo (P950)',
           [('Bipolar I', 43.9, '43,9'), ('Bipolar II', 41.3, '41,3'), ('Bipolar, conjunto', 42.4, '42,4'),
            ('Unipolar, en un momento feliz', 12.1, '12,1')],
           50.0, 330, OCHRE,
           'Ítems que entraron en el análisis factorial. La diferencia entre TB I y TB II no fue significativa (p = 0,13); la del '
           'conjunto bipolar frente a los unipolares, sí (p < 0,001).', 'aredoc')
    return it


# ================================================================== hipomanía con antidepresivos
def adhypo(n, part):
    _sync()
    it = _lamina(
        n, part, 'Hipomanía con antidepresivos: ¿efecto adverso o bipolaridad? (2004)', 'CRITERIOS · VIRAJE',
        'E · P955 (revisión de 121 artículos, 2004) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('dsmhist'), pg_new('energya')),
        'En unipolares tratados, el viraje es raro y apenas supera al placebo; Chun y Dunner concluyen que quien vira es bipolar, '
        'idea que el DSM-5 acogió en parte en 2013.',
        'Pregunta y método',
        [('Pregunta (P955)', 'El DSM-IV clasificaba la hipomanía aparecida con un antidepresivo como trastorno inducido por '
                             'sustancias. ¿Lo sostienen los datos o es la historia natural de un bipolar no reconocido?'),
         ('Búsqueda', 'Medline: 156 artículos, 121 revisados, de ensayos, series, casos y vigilancia de 18 antidepresivos en '
                      'depresión mayor, distimia o depresión doble. El 89 % no comunicó ningún caso.'),
         ('Depresión crónica', 'En tres ensayos de más de 100 pacientes con depresión crónica, distimia o depresión doble, los '
                               'autores obtuvieron los datos: ningún viraje, ni con fármaco ni con placebo.'),
         ('Conversión espontánea', 'De unipolar a bipolar, entre el 0 y el 37,5 % según los estudios, con mediana del 9,7 %: más '
                                   'que cualquier tasa de viraje atribuida al fármaco.'),
         ('Estado', 'Parcial. Revisión narrativa (E6) de estudios que no buscaban la hipomanía con escalas ni criterios fijos.',
          ESTADO['Parcial'])],
        'Tasas de viraje en unipolares tratados (P955, tabla 2 y texto)',
        [('Fuente', 524), ('Fármaco', 780), ('Viraje', 920)],
        [['60 ensayos aleatorizados (6.996)', 'ISRS', '0 casos'],
         ['Análisis agrupado de Peet', 'ISRS', '0,72 % (placebo 0,21 %)'],
         ['Análisis agrupado de Peet', 'Tricíclicos', '0,52 %'],
         ['Dos revisiones', 'Venlafaxina', '0,4 y 0,5 %'],
         ['Benazzi, abierto (103)', 'ISRS', '4,9 % (TB II: 17,3 %)']],
        [dict(title='Del espectro a la sustancia', pill='E · P955 · P953', body=[
            'El DSM-III-R situaba la hipomanía asociada a antidepresivos en el espectro bipolar; el DSM-IV la pasó a los trastornos '
            'inducidos. El DSM-5 vuelve a contar el síndrome que persiste más allá del efecto del fármaco.']),
         dict(title='El bipolar no reconocido', pill='E · P955', body=[
            'Ghaemi halló 11,6 años de media hasta el diagnóstico de TB II; en EPIDEP, la entrevista sistemática añadió un 26,5 % de '
            'TB II entre los «unipolares», y la SCID reconoció a 22 de 34 pacientes con hipomanía conocida.']),
         dict(title='Lectura', pill='I', body=[
            'La tasa de viraje en unipolares queda dentro del margen de error diagnóstico, de ahí la conclusión de los autores. Que '
            'los ensayos no registren casos no prueba que no los haya, porque no los buscaban de forma sistemática.'])],
        'adhypo')
    _extra(it, 405, 'Conversión espontánea de depresión unipolar a bipolar (según P955, %)',
           [('Coryell, 381 pacientes, 10 años', 5.0, '5,0 %'), ('Akiskal, 559 pacientes, 11 años (a TB II)', 8.6, '8,6 %'),
            ('Mediana de los estudios', 9.7, '9,7 %'), ('Goldberg, 74 jóvenes ingresados, 15 años', 27.0, '27 %')],
           30.0, 330, BLUE,
           'Frente a viraje con antidepresivo por debajo del 1 % en los análisis agrupados de ISRS y tricíclicos (I).', 'adhypo')
    return it


# ================================================================== BAR a diez años
def barlong(n, part):
    _sync()
    it = _lamina(
        n, part, 'Criterios de riesgo bipolar (BAR) a diez años (2008–2023)', 'RIESGO · INICIO',
        'E4 · P954 (cohorte de 60 jóvenes, 2023); P866 (2010) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('barrisk'), pg_old(82)),
        'De 28 jóvenes con criterios BAR, ocho desarrollaron un trastorno bipolar en once años, frente a ninguno de 32 controles '
        'clínicos; las transiciones siguieron apareciendo en la segunda mitad.',
        'Criterios y cohorte',
        [('Criterios BAR', 'Edad de 15 a 25 años y uno de tres grupos: hipomanía subumbral (2–4 días, dos síntomas o más); '
                           'depresión con rasgos ciclotímicos; o depresión con un familiar de primer grado bipolar.'),
         ('Exclusión', 'Manía de 4 días o más, psicosis de 7 días o más, eutimizante 6 semanas o antipsicótico 3 semanas, CI bajo '
                       'o enfermedad cerebral orgánica.'),
         ('Cohorte (P954)', 'Jóvenes de Orygen (Melbourne) en busca de ayuda por problemas no psicóticos, reclutados en 2008–2010. '
                            'De 69 vivos, 60 con datos (88,2 %); 81,7 % mujeres; 32,9 años al final.'),
         ('Desenlace', 'TB I o II por consenso de expertos, con entrevista MINI, autoinforme en línea o registros públicos de '
                       'salud mental de Victoria.'),
         ('Estado', 'Parcial. Muestra pequeña; el 62,8 % sin entrevista estructurada y sin datos de la consulta privada (E4).',
          ESTADO['Parcial'])],
        'Transición y evolución a los 10–13 años (P954, tabla 2 y texto)',
        [('Medida', 524), ('BAR (28)', 860), ('Controles (32)', 990)],
        [['TB I o II', '8 (28,6 %)', '0'],
         ['A TB II / a TB I', '7 / 1', '—'],
         ['Desde hipomanía subumbral', '6 de 8', '—'],
         ['Depresión mayor vital (MINI)', '8 de 12', '14 de 14'],
         ['Eutimizante prescrito', '6 de 11', '2 de 11']],
        [dict(title='De uno a diez años', pill='E · P954 · P866', body=[
            'En los primeros estudios, entre el 11,4 y el 22,7 % de los jóvenes BAR pasó a TB en uno o dos años (22,7 % en P866). '
            'A los 11 años la cifra sube al 28,6 %, con tantas transiciones en la segunda mitad como en la primera.']),
         dict(title='Qué predijo', pill='E · P954', body=[
            'De las variables basales, solo la mayor gravedad de los síntomas maníacos se asoció a la transición. Seis de las ocho '
            'procedían del grupo de hipomanía subumbral; ninguna del de depresión con antecedente familiar.']),
         dict(title='Lectura', pill='I', body=[
            'La diferencia es grande y el número, pequeño: ocho casos. La ventana para vigilar o prevenir se extiende a la tercera '
            'y la cuarta década, y los criterios BAR siguen sin ensayos de intervención.'])],
        'barlong')
    _extra(it, 395, 'Jóvenes BAR aún sin trastorno bipolar a lo largo del seguimiento (P954, figura; n en riesgo)',
           [('Inicio', 28, '28'), ('1,5 años', 26, '26'), ('3 años', 25, '25'), ('4,5 años', 24, '24'),
            ('7,5 años', 22, '22'), ('10,5 años', 22, '22')],
           28.0, 330, GREEN,
           'El número en riesgo baja también por censura. Los 32 controles siguen sin transiciones hasta los 10,5 años (I).',
           'barlong', pitch=15.5)
    return it


for _f in (dsmhist, dsmicd11, energya, aredoc, adhypo, barlong):
    _f.nofix = True

PLACE = [('1', 'icddsm', dsmhist), ('1', 'dsmhist', dsmicd11), ('1', 'dsmicd11', energya), ('1', 'energya', aredoc),
         ('1', 'aredoc', adhypo), ('7', 'barrisk', barlong)]
