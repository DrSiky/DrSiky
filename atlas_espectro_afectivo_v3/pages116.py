"""Atlas v4.38 · nosología: estabilidad del diagnóstico y fronteras del TB (P981–P984).

Cuatro láminas con la ficha común (pages48), todas en el cap. 5:
1. Estabilidad del diagnóstico de TB en 37 estudios (P981, 2019).
2. Síndrome de Kleine-Levin oculto tras un TB I con depresión resistente (P984, 2013).
3. TB y TDAH en la infancia: comorbilidad y rasgos diferenciales (P982, 2015).
4. Psicosis aguda y transitoria (F23) frente a esquizoafectivo bipolar en Halle (P983, 2002).

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages110 import _note
from layout31 import PURPLE, TEAL, NAVY  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Cegla-Schvartzman et al. 2019: estabilidad diagnóstica
def dxstab19(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estabilidad del diagnóstico de TB en 37 estudios (2019)', 'NOSOLOGÍA · VALIDEZ',
        'E · P981 (revisión narrativa con búsqueda sistemática, 37 estudios, 2019) | I · el estado lo asigna el atlas | relación '
        'con pp. %d y %d' % (pg_new('latency'), pg_new('pradier21')),
        'Quien recibe el diagnóstico de TB suele conservarlo, pero muchos de los que acaban con él tuvieron antes otra etiqueta.',
        'Diseño y resultados (P981)',
        [('Diseño', 'MEDLINE y Embase de 1980 a 2016: 37 estudios de 2.317 documentos; 6 centrados en el TB, 18 en psicosis, 10 en '
                    'depresión y 3 en trastornos en general; 25 prospectivos y 12 retrospectivos.'),
         ('Definiciones', 'Consistencia prospectiva: proporción que conserva el diagnóstico inicial (análoga al valor predictivo '
                          'positivo). Retrospectiva: proporción del diagnóstico final que ya lo tenía al inicio (análoga a la '
                          'sensibilidad).'),
         ('Resultado', 'Medias de 77,4 % (prospectiva) y 67,6 % (retrospectiva) en los 37 estudios; en los seis centrados en el TB, '
                       '66,8 y 39,9 %.'),
         ('Inestabilidad', 'Se asociaron con ella el sexo femenino, los síntomas psicóticos, los cambios de tratamiento, el '
                           'antecedente familiar afectivo, la edad de inicio temprana o tardía y el consumo de sustancias.'),
         ('Estado', 'Parcial. Síntesis narrativa sin metaanálisis (E2), con 40 instrumentos distintos y seguimientos de 35 días a '
                    '30 años; los autores la consideran insuficiente para conclusiones firmes.', ESTADO['Parcial'])],
        'Consistencia media ponderada por tamaño muestral (P981, tabla 2 y texto)',
        [('Grupo de estudios', 524), ('Prospectiva', 860), ('Retrospectiva', 1000)],
        [['Centrados en el TB (ponderada)', '65,7 %', '32,9 %'],
         ['Centrados en el TB (media simple)', '66,8 %', '39,9 %'],
         ['Episodios psicóticos', '80,4 %', '75,7 %'],
         ['Trastornos en general', '70,9 %', '69,4 %'],
         ['Los 37 estudios', '77,4 %', '67,6 %'],
         ['Depresión: paso a TB', '3,9–39,2 %', '5,65–32,8 %']],
        [dict(title='Madrid, 2007', pill='E · P981', body=[
            'En 1.153 pacientes, las consistencias prospectiva y retrospectiva fueron del 49 y el 38 %, y solo el 23 % recibió el '
            'diagnóstico de TB en más del 75 % de las evaluaciones.']),
         dict(title='De la depresión al TB', pill='E · P981', body=[
            'En los diez estudios de depresión, el paso a TB fue del 3,9 al 39,2 % en los prospectivos y del 5,65 al 32,8 % en los '
            'retrospectivos; lo predijeron el antecedente familiar, los episodios múltiples, la psicosis y el inicio precoz.']),
         dict(title='Lectura', pill='I', body=[
            'La consistencia retrospectiva baja es la otra cara de la latencia diagnóstica (p. %d): el TB se reconoce tras '
            'haber recibido otras etiquetas.' % pg_new('latency')])],
        'dxstab19')
    _extra(it, 395, 'Consistencia ponderada: TB frente a psicosis (P981)',
           [('TB, prospectiva', 65.7, '65,7 %'), ('TB, retrospectiva', 32.9, '32,9 %'),
            ('Psicosis, prospectiva', 80.4, '80,4 %'), ('Psicosis, retrospectiva', 75.7, '75,7 %')],
           100.0, 330, NAVY,
           'Grupos según el diagnóstico de partida de cada estudio. Con muestras de más de 1.000 pacientes, la consistencia '
           'prospectiva rondó el 65–70 %.',
           'dxstab19', pitch=14.5)
    return it


# ================================================================== Geoffroy et al. 2013: Kleine-Levin
def kls13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Kleine-Levin oculto tras una depresión «resistente» (2013)', 'NOSOLOGÍA · DIFERENCIAL',
        'E · P984 (caso clínico, 2013) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(49), pg_new('akben05')),
        'Un TB I grave ocultó durante 24 años un síndrome de Kleine-Levin, cuya hipersomnia se leyó como depresión atípica '
        'recurrente y resistente.',
        'El caso (P984)',
        [('Paciente', 'Mujer de 44 años con TB I, derivada por depresión recurrente y resistente; tentativas suicidas desde los 8 '
                      'años, depresión mayor a los 15 y diagnóstico de TB a los 30 tras una manía psicótica posparto.'),
         ('Hallazgo', 'Desde los 18 años, episodios que llamaba «comas»: hipersomnia, confusión, apatía, desrealización e '
                      'hiperfagia, con amnesia; unos 15 episodios de una semana en seis años y ondas theta temporales en el EEG.'),
         ('Diagnóstico', 'Síndrome de Kleine-Levin confirmado a los 42 años en un centro de referencia; imagen, analítica, '
                         'anticuerpos y líquido cefalorraquídeo normales.'),
         ('Tratamiento', 'Litio a 1.000 mg/d, casi siempre con antidepresivos, sin mejoría; el modafinilo ayudó dos meses y llevó '
                         'a un estado submaníaco.'),
         ('Estado', 'Parcial. Caso único (E5): no permite decidir si hay un vínculo entre los dos cuadros ni estimar su '
                    'coincidencia.', ESTADO['Parcial'])],
        'El síndrome de Kleine-Levin y el caso (P984)',
        [('Rasgo', 524), ('Kleine-Levin', 820), ('En el caso', 1000)],
        [['Frecuencia', '1–2 casos por millón', '—'],
         ['Hipersomnia en el episodio', '15–21 h al día', 'Sí, «comas»'],
         ['Hiperfagia', '66 %', 'Sí'],
         ['Hipersexualidad', '53 %, sobre todo varones', 'No consta'],
         ['Ánimo deprimido', '53 %, sobre todo mujeres', 'Sí'],
         ['Entre episodios', 'Sin síntomas psiquiátricos', 'TB I activo']],
        [dict(title='Por qué se pasó por alto', pill='E · P984', body=[
            'La sintomatología bipolar intensa, con depresiones, hipomanías y tres manías psicóticas, hizo que la hipersomnia se '
            'atribuyera a una depresión atípica.']),
         dict(title='La actigrafía actual', pill='E · P984', body=[
            'En una fase reciente de «hipersomnia» hubo algo más de 10 horas de sueño, seguidas de días con menos de 5 y un ritmo '
            'irregular: un patrón afectivo, no de Kleine-Levin.']),
         dict(title='Lectura', pill='I', body=[
            'Ante hipersomnia episódica con confusión y desrealización, conviene descartar un trastorno del sueño antes de hablar '
            'de depresión resistente; las causas médicas, en la p. %d.' % pg_old(49)])],
        'kls13')
    _note(it, 380, 'Qué separa los dos cuadros en este caso (P984)', [
        'Los episodios de Kleine-Levin eran breves y estereotipados: alrededor de una semana, con hipersomnia, confusión, '
        'desrealización y amnesia posterior, unos 15 en seis años, y con ondas theta temporales en el EEG.',
        'Los episodios afectivos seguían el curso de un TB I, con depresiones recurrentes, hipomanías y manías psicóticas; '
        'al leer la hipersomnia como rasgo atípico de esas depresiones, el diagnóstico se retrasó unos 24 años.'], 'kls13')
    return it


# ================================================================== Marangoni et al. 2015: TB y TDAH
def adhdbd(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB y TDAH en la infancia: comorbilidad y diferencias (2015)', 'NOSOLOGÍA · DIFERENCIAL',
        'E · P982 (revisión narrativa, 2015) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('ocdbp'), pg_new('bpnosyouth')),
        'El TDAH y el TB juvenil se solapan en la hiperactividad y la distraibilidad; los separan el ánimo, el sueño, la psicosis y '
        'el curso.',
        'Lo que reúne la revisión (P982)',
        [('Diseño', 'Revisión selectiva en PubMed orientada a la consulta pediátrica ambulatoria: epidemiología, clínica, '
                    'antecedentes familiares, curso y respuesta al tratamiento.'),
         ('Comorbilidad', 'En el TB juvenil, prevalencias medias ponderadas de ansiedad del 54 %, TDAH del 48 %, conducta disruptiva '
                          'del 31 % y consumo del 31 %, tomadas de un metaanálisis previo.'),
         ('Síntomas', 'Euforia, grandiosidad, hipersexualidad, menor necesidad de sueño y pensamiento acelerado fueron mucho más '
                      'frecuentes en el TB; la hiperactividad y la distraibilidad no discriminan.'),
         ('Familia', 'TDAH en el 27 % de los hijos y el 30 % de los hermanos de probandos con TB I; TB I en el 6,8 % de los hijos '
                     'de probandos con TDAH.'),
         ('Estado', 'Parcial. Revisión narrativa (E6): la tabla de rasgos resume experiencia clínica; las cifras proceden de los '
                    'estudios que cita.', ESTADO['Parcial'])],
        'Rasgos que orientan el diferencial (P982, tabla 1)',
        [('Rasgo', 524), ('TB', 790), ('TDAH', 960)],
        [['Rabietas', 'Intensas, más de una hora', 'Breves, menos intensas'],
         ['Actividad', 'Fluctúa a lo largo del día', 'Constante, peor en tareas'],
         ['Sueño', 'Menor necesidad de dormir', 'Sin menor necesidad'],
         ['Ánimo', 'Disfórico, cambios rápidos', 'Ligado a la escuela'],
         ['Psicosis', 'Posible', 'Ausente'],
         ['Litio y estabilizadores', 'Mejoran', 'Sin efecto']],
        [dict(title='Cuándo se separan', pill='E · P982', body=[
            'En una muestra comunitaria, las rabietas, la irritabilidad y la impulsividad distinguían a los niños bipolares ya entre '
            'los 1 y 6 años; los síntomas maníacos y depresivos típicos, solo entre los 7 y 12.']),
         dict(title='Suicidio y psicosis', pill='E · P982', body=[
            'El TDAH aumentó el riesgo de intento (OR 3,62) y de suicidio consumado (OR 5,91) tras ajustar por comorbilidad. La '
            'psicosis es frecuente en el TB juvenil y no aparece en el TDAH.']),
         dict(title='Lectura', pill='I', body=[
            'Junto al TOC (p. %d) y el trastorno límite (p. %d), el TDAH completa las fronteras de comorbilidad que más confunden.'
            % (pg_new('ocdbp'), pg_new('bpdcrit'))])],
        'adhdbd')
    _extra(it, 395, 'Comorbilidad en el TB juvenil (P982)',
           [('Ansiedad', 54, '54 %'), ('TDAH', 48, '48 %'), ('Conducta disruptiva', 31, '31 %'), ('Consumo', 31, '31 %')],
           60.0, 330, TEAL,
           'Medias ponderadas citadas por la revisión a partir de un metaanálisis previo (su referencia 5).',
           'adhdbd', pitch=14.5)
    return it


# ================================================================== Marneros et al. 2002: F23 frente a esquizoafectivo bipolar
def atpd02(n, part):
    _sync()
    it = _lamina(
        n, part, 'F23 frente a esquizoafectivo bipolar: Halle (2002)', 'NOSOLOGÍA · FRONTERAS',
        'E · P983 (cohorte prospectiva con controles emparejados, 84 pacientes, 2002) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_old(53), pg_old(54)),
        'El trastorno psicótico agudo y transitorio fue más brusco, más breve y de mejor pronóstico que el esquizoafectivo '
        'bipolar, con el que comparte la riqueza psicótica.',
        'Diseño y resultados (P983)',
        [('Muestra', 'Los 42 ingresados con trastorno psicótico agudo y transitorio (F23 de la CIE-10) en Halle durante cinco años, '
                     'el 4,1 % de 1.036 ingresos por F2 o F3, y 42 esquizoafectivos bipolares emparejados por sexo y edad.'),
         ('Seguimiento', 'Entrevista personal de 38 y 37 pacientes con SCAN, DAS, PIRS y GAS, a 2,2 y 3,3 años del episodio índice '
                         '(8,2 y 16,1 años desde el primero).'),
         ('Episodio', 'El F23 tuvo más inicio abrupto (42,9 frente a 9,5 %), cambios rápidos del ánimo (69,0 frente a 11,9 %) y de '
                      'los temas delirantes (47,6 frente a 2,4 %) y más ansiedad (76,2 frente a 52,4 %).'),
         ('Pronóstico', 'Mejor en el F23: empleo en el 44,7 frente al 10,8 % y GAS superior a 70 en el 84,2 frente al 51,4 %.'),
         ('Estado', 'Parcial. Cohorte pequeña de un solo centro (E4); el grupo esquizoafectivo tenía más episodios previos y un '
                    'seguimiento más largo desde el primer episodio.', ESTADO['Parcial'])],
        'Episodio índice y evolución (P983, tablas 2–6)',
        [('Variable', 524), ('F23', 860), ('EA bipolar', 1000)],
        [['Días psicótico en el episodio', '17,5', '73,4'],
         ['Edad de inicio', '35,8 años', '28,6 años'],
         ['Episodios previos (media)', '1,6', '5,2'],
         ['Mujeres (todos los casos del periodo)', '78,6 %', '49,0 %'],
         ['Sin recaída en el seguimiento', '23,7 %', '35,1 %'],
         ['GAS medio en el seguimiento', '81,4', '74,3']],
        [dict(title='Igual en lo psicótico', pill='E · P983', body=[
            'Delirios, alucinaciones (76,2 % en ambos grupos), síntomas de primer rango y el carácter bipolar de los síntomas no '
            'difirieron entre los dos grupos.']),
         dict(title='Recaídas parecidas', pill='E · P983', body=[
            'Los episodios por año (0,70 frente a 0,44; p = 0,086) y los días por año en episodio (36,0 frente a 33,5) no '
            'difirieron.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores las tienen por entidades distintas. La psicosis cicloide de Leonhard, que el F23 intenta absorber, se '
            'trata en la p. %d.' % pg_old(53)])],
        'atpd02')
    _extra(it, 395, 'Tres diferencias significativas (P983)',
           [('Abrupto, F23', 42.9, '42,9 %'), ('Abrupto, EA', 9.5, '9,5 %'), ('Ánimo cambiante, F23', 69.0, '69,0 %'),
            ('Ánimo cambiante, EA', 11.9, '11,9 %'), ('Empleo, F23', 44.7, '44,7 %'), ('Empleo, EA', 10.8, '10,8 %')],
           80.0, 330, PURPLE,
           'EA = esquizoafectivo bipolar. Inicio abrupto = en menos de 48 horas; p ≤ 0,001 en las tres comparaciones.',
           'atpd02', pitch=14.5)
    return it


dxstab19.nofix = True
kls13.nofix = True
adhdbd.nofix = True
atpd02.nofix = True

PLACE = [('5', 'latency', dxstab19), ('5', 49, kls13), ('5', 'ocdbp', adhdbd), ('5', 53, atpd02)]
