"""Atlas v4.64 · curso de las fases y polaridad dominante, lote 3: historia natural clásica y prospectiva (P1108–P1114).

Seis láminas con la ficha común (pages48), en el cap. 6 tras los episodios a diez años: dos siglos de historia natural y la
cohorte de Zúrich (P1112, 2000), tipología por sexo en 95 bipolares de Zúrich (P1108, 1978), curso y residuo de bipolares,
esquizoafectivos y paranoides en Varsovia (P1109, 1982), curso semanal del TB I en el estudio colaborativo del NIMH (P1110,
2002), polimorfismo longitudinal en Halle (P1111, 2008) y dos revisiones sobre el supuesto de un curso benigno (P1113, 1999;
P1114, 2016).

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


# ================================================================== Angst y Sellaro 2000
def angsel00(n, part):
    _sync()
    it = _lamina(
        n, part, 'Historia natural del TB: dos siglos de datos y la cohorte de Zúrich (2000)', 'CURSO · HISTORIA NATURAL I',
        'E · P1112 (revisión histórica y reanálisis de dos cohortes hospitalarias, Biological Psychiatry, 2000) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kindling'), pg_new('longoutcome')),
        'Desde 1850 el TB se describe como recurrente y de mal pronóstico; en Zúrich, a los 68 años de mediana, solo el 16 % '
        'estaba recuperado y el 52 % seguía recayendo.',
        'Diseño y resultados (P1112)',
        [('Fuentes', 'Literatura desde Falret y Baillarger (1851–1854) y reanálisis de dos cohortes: una multicéntrica, sobre '
                     'todo retrospectiva (329 TB), y la de Zúrich (220 TB ingresados en 1959–1963, seguidos hasta 1997).'),
         ('Episodios', 'Distribución lognormal; mediana de 3 meses (Q1 2, Q3 5) en Zúrich, sin cambio apreciable desde 1880. '
                       'Los episodios cíclicos duraron casi un 50 % más que los puros.'),
         ('Ciclos', 'Acortamiento solo al principio: los cuatro primeros ciclos en la serie multicéntrica y del primero al '
                    'segundo en Zúrich; después, recurrencia irregular con una mediana de 18 meses.'),
         ('Frecuencia', 'Entre 0,37 y 0,54 episodios al año según la serie; en 27 años de evolución, los pacientes pasaron '
                        'cerca del 19 % de su vida en episodios.'),
         ('Estado', 'Apoyada. Las series anteriores a los fármacos y las modernas coinciden en la recurrencia; son cohortes '
                    'hospitalarias, sesgadas hacia las formas graves (E4).', ESTADO['Apoyada'])],
        'Desenlace vital en Zúrich (P1112, tabla 5; n = 219)',
        [('Desenlace', 524), ('Criterio', 790), ('%', 1060)],
        [['Recuperado', 'GAS > 60, cinco años sin episodios', '16,0'],
         ['Remitido, aún recurrente', 'GAS > 60, episodio hace < 5 años', '25,5'],
         ['Remisión incompleta', 'GAS de 60 o menos, más de 5 años', '7,8'],
         ['Incompleta y recurrente', 'GAS de 60 o menos, sigue recayendo', '27,0'],
         ['Crónico', 'último episodio de 2 años o más', '15,9'],
         ['Suicidio', 'muerte por suicidio', '7,8']],
        [dict(title='Virajes antes de los fármacos', pill='E · P1112', body=[
            'La «hipertimia reactiva» posmelancólica ya se describía en el siglo XIX. De 1920 a 1959, el 29 % de los TB '
            'ingresados viró de depresión a hipomanía, y el 21 % de 300 manías (1920–1970), a depresión.']),
         dict(title='Cambio de diagnóstico', pill='E · P1112', body=[
            'De depresión a TB, cerca del 1 % por año de observación en Kinkelin (1954), en Zúrich y en el estudio del NIMH '
            '(10,2 % en diez años).']),
         dict(title='Lectura', pill='I', body=[
            'Sin acortamiento ilimitado de los ciclos, el dato no respalda una sensibilización progresiva sin techo (p. %d); '
            'la ciclación rápida suele ser transitoria (p. %d).' % (pg_new('kindling'), pg_new('rapidcyc'))])],
        'angsel00')
    _extra(it, 401, 'Recurrencia en las series que revisa (P1112)',
           [('Placebo, unas 70 semanas', 80.0, '80 %'), ('Manía tratada, 4 años', 72.0, '72 %'),
            ('Manía pura (NIMH), 5 años', 81.0, '81 %'), ('Mixta o ciclante (NIMH), 5 años', 91.0, '91 %'),
            ('Con litio, 5 años', 70.0, 'más del 70 %'), ('Mantenimiento, 4,3 años', 73.0, '73 %')],
           100.0, 330, NAVY,
           'Porcentaje con recurrencia; Fleiss 1978, Tohen 1990, Keller 1993, Coryell 1995 y Gitlin 1995, citados en P1112.',
           'angsel00', pitch=14.5)
    return it


# ================================================================== Angst 1978
def angst78b(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tipología del TB en 95 pacientes de Zúrich: sexo y polaridad (1978)', 'CURSO · HISTORIA NATURAL II',
        'E · P1108 (cohorte hospitalaria de Zúrich seguida de 1959 a 1975, Archiv für Psychiatrie und Nervenkrankheiten, 1978) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('angst78'), pg_new('bartoli24')),
        'En 1.176 episodios a lo largo de 26 años, los varones repartieron manía y depresión por igual; en las mujeres, el 60 % '
        'de los episodios fue depresivo puro.',
        'Diseño y resultados (P1108)',
        [('Muestra', '95 TB ingresados en el Burghölzli de 1959 a 1963 (37 varones y 58 mujeres), revisados al menos cada cinco '
                     'años hasta 1975; 26 habían muerto. Inicio medio a los 34,7 años.'),
         ('Curso', 'Mediana de 9 episodios en 26,3 años de enfermedad, sin diferencia por sexo; con 61 años de media, el 88 % '
                   'había tenido episodios en los últimos cinco años.'),
         ('Estabilidad', 'La proporción de episodios maníacos y depresivos apenas cambió a lo largo de los 20 primeros: la '
                         'edad no inclinó el curso hacia la depresión.'),
         ('Diagnóstico', 'Tras tres episodios depresivos, el 29 % de los futuros bipolares seguiría catalogado como depresión '
                         'unipolar.'),
         ('Estado', 'Parcial. Muestra hospitalaria pequeña, con datos retrospectivos y prospectivos y sin estadística '
                    'inferencial para la tipología (E4).', ESTADO['Parcial'])],
        'Episodios según el síndrome y el sexo (P1108, tabla 2)',
        [('Patrón', 524), ('Varones', 860), ('Mujeres', 1000)],
        [['Depresión pura', '35,5 %', '60,0 %'],
         ['Manía o hipomanía pura', '35,3 %', '13,6 %'],
         ['Depresión y luego manía', '15,3 %', '16,6 %'],
         ['Manía y luego depresión', '12,6 %', '9,2 %'],
         ['Subtipo más frecuente', 'nuclear (MD)', 'depresivo (Dm)']],
        [dict(title='Tres subtipos', pill='E · P1108', body=[
            'Nuclear (MD: manía y depresión graves), predominio maníaco (Md) y predominio depresivo (Dm). En las mujeres, el '
            'subtipo depresivo reunió a 33 de 58 pacientes.']),
         dict(title='Edad de inicio', pill='E · P1108', body=[
            'Distribución bimodal, con picos a los 20–30 y a los 40–50 años; en las mujeres, el segundo entre los 45 y los 49. '
            'El subtipo Dm empezó más tarde (38,0 años) que el MD (31,6) y el Md (32,6).']),
         dict(title='Lectura', pill='I', body=[
            'Angst deja abiertas dos explicaciones, heterogeneidad o un umbral de gravedad (Gershon 1976). Es un antecedente '
            'directo de la polaridad predominante (p. %d).' % pg_new('bartoli24')])],
        'angst78b')
    _extra(it, 401, 'Subtipo según el sexo (P1108, tabla 4)',
           [('Varones: nuclear', 45.9, '17 de 37'), ('Varones: predominio maníaco', 27.0, '10 de 37'),
            ('Varones: predominio depresivo', 27.0, '10 de 37'), ('Mujeres: nuclear', 32.8, '19 de 58'),
            ('Mujeres: predominio maníaco', 12.1, '7 de 58'), ('Mujeres: predominio depresivo', 56.9, '33 de 58')],
           70.0, 330, PURPLE,
           'El predominio maníaco incluye los casos de manía recurrente (dos varones y una mujer).',
           'angst78b', pitch=14.5)
    return it


# ================================================================== Rzewuska y Angst 1982
def rzew82(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB I, esquizoafectivas y paranoides: curso y residuo en Varsovia (1982)', 'CURSO · HISTORIA NATURAL III',
        'E · P1109 (tres cohortes clínicas de 50 pacientes con 14 a 17 años de evolución, Archiv für Psychiatrie und '
        'Nervenkrankheiten, 1982) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('angst78b'), pg_old(78)),
        'Con igual número de episodios, el TB pasó más tiempo enfermo que la esquizofrenia paranoide, pero remitía mejor entre '
        'episodios; el residuo creció con cada uno.',
        'Diseño y resultados (P1109)',
        [('Muestra', 'Tres grupos de 50 (25 varones y 25 mujeres): TB I, psicosis esquizoafectivas bipolares o maníacas y '
                     'psicosis paranoides recurrentes; al menos tres episodios y un ingreso. Varsovia, 1968–1977.'),
         ('Curso', 'De 14 a 17 años de evolución y de 9 a 10 episodios por grupo, con inicio entre los 25 y los 27 años; de '
                   '1.455 episodios, el 38 % se observó de forma prospectiva.'),
         ('Polaridad', 'En el TB, el 68 % empezó con depresión; después, depresión (54 %) y manía (44 %) se repartieron sin '
                       'que la depresión aumentara con los episodios.'),
         ('Tiempo enfermo', 'Cerca del 40 % del tiempo en el TB, frente al 30 % en los otros dos grupos, medido solo en los '
                            'ciclos completos.'),
         ('Estado', 'Parcial. Muestras pequeñas, seleccionadas por recurrencia, evaluadas por una sola investigadora y '
                    'comparadas de forma descriptiva (E4).', ESTADO['Parcial'])],
        'Intervalos y ciclos según el diagnóstico (P1109, tablas 5–7)',
        [('Medida', 524), ('TB I', 790), ('Esquizoafectiva', 880), ('Paranoide', 1020)],
        [['Intervalos con síntomas residuales', '42,5 %', '43,6 %', '70 %'],
         ['Ciclos con remisión completa', '57 %', '56 %', '29 %'],
         ['Ciclos con residuo grave', '2,3 %', '3,3 %', '30 %'],
         ['Residuo más frecuente', 'disforia', 'contacto', 'contacto']],
        [dict(title='Residuo acumulativo', pill='E · P1109', body=[
            'En el TB, los intervalos con síntomas residuales pasaron del 9 % en los tres primeros al 37 %, 51 % y 77 % en '
            'los siguientes; el aumento se debió a la disforia y la hipocondría.']),
         dict(title='Primer episodio', pill='E · P1109', body=[
            'Empezar con depresión o manía se asoció a más tiempo enfermo (41,6 % y 38,7 %) que empezar con un cuadro '
            'paranoide (29,1 %), que dejó los intervalos más largos.']),
         dict(title='Lectura', pill='I', body=[
            'Una de las primeras series que documentan un residuo interepisódico creciente en el TB; el residuo funcional y '
            'cognitivo se revisa en la p. %d.' % pg_old(78)])],
        'rzew82')
    _extra(it, 401, 'Intervalos con síntomas residuales (P1109)',
           [('TB I: intervalos 1 a 3', 9.0, '9 %'), ('TB I: intervalos 4 a 6', 37.0, '37 %'),
            ('TB I: intervalos 7 a 9', 51.0, '51 %'), ('TB I: diez o más', 77.0, '77 %'),
            ('Esquizoafectiva: 1 a 3', 21.0, '21 %'), ('Esquizoafectiva: diez o más', 73.0, '73 %')],
           100.0, 330, TEAL,
           'Porcentaje de intervalos con cualquier síntoma residual, según el orden del intervalo.',
           'rzew82', pitch=14.5)
    return it


# ================================================================== Judd et al. 2002
def judd02(n, part):
    _sync()
    it = _lamina(
        n, part, 'Curso semanal del TB I: síntomas en el 47 % de las semanas (2002)', 'CURSO · HISTORIA NATURAL IV',
        'E · P1110 (cohorte prospectiva del estudio colaborativo de depresión del NIMH, 146 TB I, Archives of General '
        'Psychiatry, 2002) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_old(67), pg_new('keller86')),
        'En 146 TB I seguidos 12,8 años semana a semana, predominaron la depresión y los síntomas subsindrómicos o menores; '
        'el estado cambió unas seis veces al año.',
        'Diseño y resultados (P1110)',
        [('Muestra', '146 TB I (criterios RDC) del estudio colaborativo del NIMH, incluidos en 1978–1981 en cinco centros; '
                     'el 90 % entró hospitalizado. Valoración semanal con la LIFE durante 12,8 años de media.'),
         ('Polaridad', 'Depresión pura en el 31,9 % de las semanas, manía o hipomanía pura en el 9,3 % y ciclación o mezcla '
                       'en el 5,9 %: la depresión triplicó a la manía.'),
         ('Gravedad', 'Semanas subsindrómicas 14,8 %, menores o hipomaníacas 20,2 % y sindrómicas 12,3 %; dentro de un EDM, '
                      'solo el 32,6 % de las semanas alcanzó el umbral pleno.'),
         ('Fluctuación', '5,9 cambios de estado y 3,5 de polaridad al año de media; el 24 % pasó por las siete categorías y '
                         'el 47 % tuvo alguna semana psicótica.'),
         ('Estado', 'Apoyada. Cohorte prospectiva con fiabilidad alta, aunque terciaria, grave y solo de raza blanca; la '
                    'codificación tiende a infraestimar lo subsindrómico (E4).', ESTADO['Apoyada'])],
        'Predictores de cronicidad: semanas con síntomas (P1110, tabla 5)',
        [('Subgrupo', 524), ('Sindrómicos', 830), ('Cualquiera', 980)],
        [['Episodio índice de menos de 6 meses', '5,5 %', '29,4 %'],
         ['Episodio índice de 2 años o más', '21,9 %', '66,4 %'],
         ['Índice solo maníaco', '5,2 %', '30,0 %'],
         ['Índice ciclante o mixto', '13,8 %', '52,9 %'],
         ['Con trastorno por drogas', '19,1 %', '63,9 %'],
         ['Sin trastorno por drogas', '10,6 %', '43,2 %']],
        [dict(title='Sin valor predictivo', pill='E · P1110', body=[
            'No predijeron la cronicidad el sexo, la edad, la edad de inicio, el número de episodios, la historia familiar, '
            'la gravedad, la psicosis inicial, el alcoholismo ni la ansiedad.']),
         dict(title='Frente al TDM', pill='E · P1110', body=[
            'Menos crónico que el TDM unipolar de la misma cohorte (60 % de semanas con síntomas), en contra de la hipótesis '
            'previa de los autores.']),
         dict(title='Lectura', pill='I', body=[
            'El TB I se expresa como un continuo de gravedad dentro de cada paciente; el contraste con el TB II del mismo '
            'estudio está en la p. %d.' % pg_old(67)])],
        'judd02')
    _extra(it, 401, 'Semanas de seguimiento por nivel (P1110, tabla 3)',
           [('Asintomático', 52.7, '52,7 %'), ('Depresión subsindrómica', 9.4, '9,4 %'),
            ('Depresión menor o distimia', 13.5, '13,5 %'), ('Depresión mayor', 8.9, '8,9 %'),
            ('Hipomanía o manía subumbral', 7.0, '7,0 %'), ('Manía', 2.3, '2,3 %'),
            ('Ciclación o mezcla', 5.9, '5,9 %')],
           60.0, 330, RED,
           'Medias por paciente; las semanas de polaridad pura y las mixtas suman el 100 %.',
           'judd02', pitch=13.0)
    return it


# ================================================================== Marneros et al. 2008
def marn08(n, part):
    _sync()
    it = _lamina(
        n, part, 'Polimorfismo longitudinal del TB I: 182 pacientes de Halle (2008)', 'CURSO · HISTORIA NATURAL V',
        'E · P1111 (cohorte clínica HABILOS, Halle, 182 TB I con 17 años de enfermedad, Journal of Affective Disorders, 2008) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('rzew82'), pg_new('psicodim')),
        'En 17 años de enfermedad, el 58 % de los TB I tuvo episodios de más de un tipo, y dos de cada tres mostraron síntomas '
        'psicóticos incongruentes en algún episodio.',
        'Diseño y resultados (P1111)',
        [('Muestra', 'HABILOS: 276 TB I (DSM-IV) ingresados en Halle de 1993 a 2000; 182 con seguimiento (74 % de los vivos). '
                     'Primer tratamiento a los 31,1 años; 16,8 años de enfermedad.'),
         ('Episodios', 'De 1.133 episodios hospitalarios: depresivos 27,5 %, maníacos 24,4 %, mixtos afectivos 3,7 %, '
                       'esquizoafectivos 26 % y esquizofreniformes 12,2 %.'),
         ('Pacientes', 'El 31,3 % tuvo algún episodio esquizofreniforme y el 59,9 % alguno esquizoafectivo; el primero fue '
                       'depresivo en el 39 % y esquizofreniforme en el 22 %.'),
         ('Dominancia', 'Con un índice de presencia mayor de 0,5, el curso fue afectivo en el 58,2 %, esquizoafectivo en el '
                        '20,3 % y esquizofreniforme en el 7,1 % (no clasificable, 14,3 %).'),
         ('Estado', 'Parcial. Evaluación no ciega; de los gradientes, solo la pensión por discapacidad y la edad a la que se '
                    'concede alcanzan significación (E4).', ESTADO['Parcial'])],
        'Gradiente según el tipo de curso dominante (P1111)',
        [('Medida', 524), ('Afectivo', 770), ('Esquizoafectivo', 870), ('Esquizofreniforme', 1000)],
        [['Pacientes', '106', '37', '13'],
         ['Primer tratamiento (años)', '32,9', '29,4', '26,7'],
         ['Familiar con trastorno afectivo', '42 %', '38 %', '15 %'],
         ['Familiar con esquizofrenia', '11 %', '14 %', '23 %'],
         ['GAF medio', '75,4', '73,3', '65,8'],
         ['Pensión por discapacidad', '55 %', '60 %', '12 de 13'],
         ['Edad de la pensión (años)', '41,9', '39,1', '33,3']],
        [dict(title='Monomorfo y polimorfo', pill='E · P1111', body=[
            'Curso solo afectivo en el 34,1 % y solo esquizoafectivo en el 8,2 %; las combinaciones más frecuentes fueron '
            'afectivo con esquizoafectivo (26,4 %) y los tres tipos juntos (16,5 %).']),
         dict(title='Interpretación', pill='H · P1111', body=[
            'Los autores proponen un solapamiento de los espectros afectivo y esquizofreniforme con «influencia antagónica», '
            'mejor que una comorbilidad de dos enfermedades.']),
         dict(title='Lectura', pill='I', body=[
            'Cuanto más pesan los episodios esquizofreniformes, peor el desenlace; la psicosis como dimensión de la manía se '
            'trata en la p. %d.' % pg_new('psicodim')])],
        'marn08')
    _extra(it, 401, 'Combinaciones de episodios en 182 pacientes (P1111)',
           [('Solo afectivo', 34.1, '34,1 %'), ('Solo esquizoafectivo', 8.2, '8,2 %'),
            ('Afectivo y esquizoafectivo', 26.4, '26,4 %'), ('Los tres tipos', 16.5, '16,5 %'),
            ('Sin episodios afectivos puros', 8.8, '8,8 %'), ('Afectivo y esquizofreniforme', 6.0, '6,0 %')],
           40.0, 330, NAVY,
           'Curso polimorfo en el 57,7 % frente a monomorfo en el 42,3 % (p 0,038).',
           'marn08', pitch=14.5)
    return it


# ================================================================== Frank y Thase 1999; Almeida 2016
def alm16(n, part):
    _sync()
    it = _lamina(
        n, part, '¿Curso benigno? Sensibilización, intervalo no libre y envejecimiento', 'CURSO · HISTORIA NATURAL VI',
        'H · P1113 (revisión, Annual Review of Medicine, 1999), P1114 (editorial invitado, International Psychogeriatrics, '
        '2016) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kindling'), pg_new('angsel00')),
        'Dos revisiones de autor, de 1999 y 2016, discuten el supuesto kraepeliniano de intervalos sanos: sensibilización, '
        'residuo funcional, demencia y mortalidad.',
        'Argumentos (P1113 y P1114)',
        [('Sensibilización (P1113)', 'Con la evolución, los episodios dependen menos del estrés (Post): más hipercortisolemia, '
                                     'menos sueño lento y menos remisión espontánea y respuesta al placebo.'),
         ('Epidemiología (P1113)', 'Prevalencia vital del TB del 1 al 3 % y de la ciclotimia del 1 al 2 %; inicio modal entre '
                                   'los 15 y los 25 años, unos diez antes que el TDM; razón por sexo próxima a 1:1.'),
         ('Intervalo (P1114)', 'Tras un primer ingreso por manía o episodio mixto en la adolescencia, recuperación sindrómica '
                               'del 86 % al año y funcional del 43 %; el 60 % de 71 eutímicos puntuó con deterioro en la FAST.'),
         ('Envejecimiento (P1114)', 'En 37.768 varones de 65 a 85 años seguidos 12 años, el TB multiplicó por 2,6 el riesgo '
                                    'de demencia (IC 95 % 2,0–3,3), tanto si era reciente como de 15 años o más.'),
         ('Estado', 'Marco. Revisiones de autor (E6) que agregan cohortes y metaanálisis; las cifras de demencia y mortalidad '
                    'proceden de estudios observacionales.', ESTADO['Marco'])],
        'Cifras citadas en las dos revisiones',
        [('Dato', 524), ('Cifra', 870), ('Fuente', 1010)],
        [['TB I que nunca tiene depresión mayor', 'cerca del 10 %', 'P1113'],
         ['Duración habitual de la manía', '1 a 6 meses', 'P1113'],
         ['TB atendidos en un momento dado', 'cerca del 60 %', 'P1113'],
         ['Remisión de la depresión bipolar con litio', 'menos del 40 %', 'P1113'],
         ['Riesgo de demencia (HR)', '2,6', 'P1114'],
         ['Muerte prematura (31 estudios)', 'más del doble', 'P1114']],
        [dict(title='Litio y dosis', pill='H · P1113', body=[
            'Niveles de 0,8 a 1,0 mEq/L protegieron mejor que de 0,4 a 0,6, pero casi la mitad del grupo alto abandonó '
            '(Gelenberg); el litio superaría a los anticonvulsivos frente al suicidio.']),
         dict(title='Demencia y litio', pill='H · P1114', body=[
            'En registros daneses, el riesgo de demencia creció con el número de episodios y fue menor con litio continuo, '
            'no con otros estabilizadores (Kessing, 2004 y 2010).']),
         dict(title='Lectura', pill='I', body=[
            'La pregunta ya no es si el intervalo está libre, sino cuánto residuo deja cada episodio; el resultado a largo '
            'plazo se revisa en la p. %d.' % pg_new('longoutcome')])],
        'alm16')
    _extra(it, 401, 'Recuperación sindrómica frente a funcional (P1114)',
           [('Sindrómica, 12–16 semanas', 50.0, 'cerca del 50 %'), ('Sindrómica, un año', 86.0, '86 %'),
            ('Funcional, 12–16 semanas', 17.0, 'cerca del 17 %'), ('Funcional, un año', 43.0, '43 %'),
            ('Eutímicos con deterioro (FAST)', 60.0, '60 %'), ('Controles con deterioro (FAST)', 13.0, '13 %')],
           100.0, 330, TEAL,
           'DelBello 2007 (adolescentes tras el primer ingreso) y Rosa 2009 (adultos eutímicos), citados en P1114.',
           'alm16', pitch=14.5)
    return it


for _f in (angsel00, angst78b, rzew82, judd02, marn08, alm16):
    _f.nofix = True

PLACE = [('6', 68, angsel00), ('6', 'angsel00', angst78b), ('6', 'angst78b', rzew82), ('6', 'rzew82', judd02),
         ('6', 'judd02', marn08), ('6', 'marn08', alm16)]
