"""Atlas v4.67 · curso de las fases y polaridad dominante, lote 6: pródromo (P1125–P1130).

Seis láminas con la ficha común (pages48), en el cap. 7 tras la depresión juvenil bipolar o unipolar: síntomas previos al
TB I en historias de primer ingreso del Amish Study (P1125, 2000), tipo y duración del pródromo de la primera manía juvenil
(P1126, 2014), validación de la entrevista prospectiva BPSS-P (P1127, 2014), pródromo previo a la (hipo)manía y a la
depresión en adultos (P1128, 2013), depresiones juveniles como antesala del TB (P1129, 1995) y síntomas depresivos que
predicen la transición en Early-BipoLife (P1130, 2026).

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


# ================================================================== Egeland 2000
def egel00(n, part):
    _sync()
    it = _lamina(
        n, part, 'Lo que precedió al TB I en las historias de primer ingreso (2000)', 'RIESGO · PRÓDROMO I',
        'E · P1125 (revisión de historias clínicas, 58 TB I del Amish Study, J Am Acad Child Adolesc Psychiatry, 2000) | I · '
        'el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_old(83), pg_new('prodman')),
        'En 58 amish con TB I, las historias del primer ingreso recogían cambios episódicos del ánimo y la energía e ira mal '
        'controlada de 9 a 12 años antes del síndrome completo.',
        'Diseño y resultados (P1125)',
        [('Diseño', '58 adultos amish con TB I confirmado (32 varones y 26 mujeres). Tres evaluadores codificaron en 98 ítems '
                    'las historias sociales del primer ingreso, que en el 85 % aportaron los padres.'),
         ('Síntomas', 'Los más citados fueron el ánimo deprimido (53 %), el aumento de energía (47 %), la falta de energía '
                      '(38 %), la ira descontrolada (38 %) y la irritabilidad (33 %), episódicos en tres de cada cuatro casos.'),
         ('Sexo', 'Los síntomas más comunes no difirieron; los varones tuvieron más grandiosidad y exceso de conducta, y las '
                  'mujeres más llanto, rasgos obsesivos y terquedad.'),
         ('Tiempo', 'Pasaron de 9 a 12 años entre los primeros síntomas y el TB I documentado; 40 de los 58 ya tenían signos '
                    'antes de los 16 años, con una progresión ordenada por edades.'),
         ('Estado', 'Parcial. Datos retrospectivos de historias clínicas, en una población aislada y sin grupo de '
                    'comparación; sirve para formular hipótesis (E4).', ESTADO['Parcial'])],
        'Síntomas previos más frecuentes (P1125, tabla 1)',
        [('Síntoma', 524), ('Frecuencia', 740), ('Matiz', 1010)],
        [['Ánimo deprimido', '53 %', '77 % episódico'],
         ['Más energía', '47 %', '78 % episódico'],
         ['Ira descontrolada', '38 %', 'igual por sexo'],
         ['Irritabilidad', '33 %', '79 % episódico'],
         ['Exceso de conducta', '28 %', 'más en varones'],
         ['Llanto', '26 %', 'más en mujeres'],
         ['Grandiosidad', '17 %', 'solo en varones']],
        [dict(title='Progresión por edades', pill='E · P1125', body=[
            'Antes de los 16 años, el llanto aparece hacia los 8,5 años; le siguen la hipersensibilidad, los cambios de ánimo, '
            'las rabietas, la conducta y la energía. El ánimo deprimido, el insomnio y la culpa, entre los 13 y los 15.']),
         dict(title='Por tramos', pill='E · P1125', body=[
            'De 0 a 6 años (13 casos), llanto, energía y osadía, un 23 % cada uno; de 7 a 10, irritabilidad (29 %); de 11 a '
            '12, ánimo deprimido en la mitad; de 13 a 15 (26 casos), un 75 % de signos episódicos.']),
         dict(title='Lectura', pill='I', body=[
            'Como en el pródromo dimensional de los hijos de riesgo (p. %d), lo primero no es maníaco. Sin controles no '
            'puede saberse cuánto de este cuadro es específico del TB.' % pg_old(83)])],
        'egel00')
    _extra(it, 401, 'Síntomas previos al TB I, % de 58 pacientes (P1125)',
           [('Ánimo deprimido', 53.0, '53'), ('Más energía', 47.0, '47'), ('Menos energía', 38.0, '38'),
            ('Ira descontrolada', 38.0, '38'), ('Irritabilidad', 33.0, '33'), ('Exceso de conducta', 28.0, '28')],
           70.0, 330, TEAL,
           'Frecuencias en todo el periodo previo al primer ingreso; un mismo paciente aporta varios síntomas.',
           'egel00', pitch=14.5)
    return it


# ================================================================== Correll 2014, BPSS-R
def corr14r(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tipo y duración del pródromo de la primera manía juvenil (2014)', 'RIESGO · PRÓDROMO II',
        'E · P1126 (entrevista retrospectiva BPSS-R, 52 jóvenes con TB I, Bipolar Disorders, 2014) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('prodman'), pg_new('egel00')),
        'La primera manía llegó casi siempre de forma gradual, tras unos diez meses con al menos tres síntomas, la mitad '
        'maníacos subumbral y el resto inespecíficos o depresivos.',
        'Diseño y resultados (P1126)',
        [('Muestra', '52 jóvenes con TB I (16,2 años; 48 % varones) del estudio SATIETY (Zucker Hillside, Nueva York). El '
                     'joven o su cuidador describieron con la BPSS-R los síntomas nuevos de gravedad al menos moderada.'),
         ('Inicio', 'Gradual en el 88,5 %: lento en el 59,6 % (21,0 meses) o con deterioro rápido en el 28,8 % (20,7 meses). '
                    'Solo el 11,5 % tuvo un pródromo rápido, de 2,8 meses.'),
         ('Duración', 'Con un mínimo de tres síntomas, el pródromo duró 10,3 meses (IC 95 % 6,3–14,4) y llegó a cuatro meses o '
                      'más en el 65,4 %; el aislamiento social fue el síntoma más largo (14,6 meses).'),
         ('Específicos', 'Tuvieron al menos uno, dos o tres síntomas maníacos específicos (euforia, grandiosidad, menos sueño, '
                         'pensamiento acelerado, hipersexualidad) el 84,6, el 48,1 y el 26,9 %.'),
         ('Estado', 'Parcial. Retrospectivo, sin controles y en jóvenes graves tratados con antipsicóticos; no dice cuántos '
                    'jóvenes con estos síntomas no llegan a la manía (E4).', ESTADO['Parcial'])],
        'Síntomas prodrómicos más frecuentes, % (P1126)',
        [('Síntoma', 524), ('Frecuencia', 740), ('Dominio', 1010)],
        [['Peor rendimiento escolar o laboral', '65,4', 'inespecífico'],
         ['Irritabilidad', '61,5', 'maníaco subumbral'],
         ['Pensamiento acelerado', '59,6', 'maníaco subumbral'],
         ['Labilidad del ánimo', '57,7', 'inespecífico'],
         ['Ánimo deprimido', '53,8', 'depresivo'],
         ['Inatención', '51,9', 'maníaco o depresivo'],
         ['Más energía o actividad', '50,0', 'maníaco subumbral']],
        [dict(title='Quién lo nota', pill='E · P1126', body=[
            'Los primeros en reconocer el cambio fueron los cuidadores (80,8 %), luego el propio joven y la escuela (46,1 % '
            'cada uno) y los compañeros (40,4 %); el personal sanitario, solo en el 8,8 %.']),
         dict(title='Sustancias y conducta', pill='E · P1126', body=[
            'Hubo consumo de sustancias en el 30,7 % de los pródromos. Un trastorno negativista desafiante o disocial previo '
            'se asoció a un pródromo más largo.']),
         dict(title='Lectura', pill='I', body=[
            'Es la misma muestra que estimó un pródromo de 1,8 años (p. %d), ahora con la duración de cada síntoma; la escala '
            'dio lugar a la versión prospectiva, la BPSS-P (p. %d).' % (pg_new('prodman'), pg_new('corr14p'))])],
        'corr14r')
    _extra(it, 401, 'Forma de inicio y síntomas maníacos específicos, % de 52 (P1126)',
           [('Inicio gradual y lento', 59.6, '59,6'), ('Gradual con deterioro rápido', 28.8, '28,8'),
            ('Inicio rápido', 11.5, '11,5'), ('Al menos 1 síntoma específico', 84.6, '84,6'),
            ('Al menos 2 específicos', 48.1, '48,1'), ('Al menos 3 específicos', 26.9, '26,9')],
           100.0, 330, NAVY,
           'Con 1, 2 o 3 síntomas maníacos específicos, la duración media fue de 9,5, 3,5 y 3,0 meses.',
           'corr14r', pitch=14.5)
    return it


# ================================================================== Correll 2014, BPSS-P
def corr14p(n, part):
    _sync()
    it = _lamina(
        n, part, 'BPSS-P: la primera entrevista prospectiva del pródromo bipolar (2014)', 'RIESGO · PRÓDROMO III',
        'E · P1127 (validación psicométrica, 205 jóvenes de 12 a 23 años, Bipolar Disorders, 2014) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('corr14r'), pg_new('ymrsyouth')),
        'La versión prospectiva tuvo buena consistencia interna y una fiabilidad entre evaluadores muy alta, y su índice '
        'maníaco separó el espectro bipolar de la depresión.',
        'Diseño y resultados (P1127)',
        [('Muestra', '205 jóvenes de 12 a 23 años del programa RAP (Nueva York, 2006–2010): 129 con trastornos del espectro '
                     'afectivo, 34 con otros trastornos psiquiátricos y 42 controles sanos.'),
         ('Estructura', 'Tres índices puntuados de 0 a 6 sobre el último mes: maníaco (10 ítems), depresivo (12) y general (9, '
                        'con labilidad, oposicionismo, ira, ansiedad, autolesión y rasgos obsesivos), con el formato de la SOPS.'),
         ('Fiabilidad', 'Alfa de Cronbach de 0,87, 0,89 y 0,74 en los índices maníaco, depresivo y general; correlación '
                        'intraclase entre evaluadores de 0,939 en el total y de 0,934 a 0,985 por índice.'),
         ('Validez', 'El índice maníaco se correlacionó con la YMRS (ρ 0,52), la GBI (0,54) y el temperamento ciclotímico '
                     '(0,56), y apenas con la MADRS (0,14); el depresivo, con la MADRS (0,69).'),
         ('Estado', 'Parcial. Buena fiabilidad y validez convergente; faltan la fiabilidad test-retest y, sobre todo, la '
                    'validez predictiva de la conversión al TB (E4).', ESTADO['Parcial'])],
        'Grupos estudiados y qué separó la escala (P1127)',
        [('Grupo', 524), ('n', 740), ('Diferencia hallada', 820)],
        [['Depresión del espectro', '77', 'referencia'],
         ['Trastorno afectivo NOS', '27', 'índice maníaco mayor'],
         ['TB no especificado', '14', 'índice maníaco mayor'],
         ['TB I, TB II o ciclotimia', '11', 'total e índice maníaco'],
         ['Trastornos no afectivos', '34', 'total menor'],
         ['Controles sanos', '42', 'todos menores']],
        [dict(title='Correlaciones cruzadas', pill='E · P1127', body=[
            'Las correlaciones bajas esperadas se cumplieron: índice maníaco con la MADRS, 0,14; índice depresivo con la YMRS, '
            '0,27. Cada índice mide sobre todo su propio polo.']),
         dict(title='Versión abreviada', pill='E · P1127', body=[
            'Se ensaya una BPSS-P-A con los diez ítems maníacos y la labilidad, pensada para el cribado en servicios de '
            'jóvenes.']),
         dict(title='Lectura', pill='I', body=[
            'Mide el riesgo, pero aún no lo predice: falta seguir a quienes puntúan alto. Las escalas pediátricas de manía '
            'están en la p. %d.' % pg_new('ymrsyouth')])],
        'corr14p')
    _extra(it, 401, 'Fiabilidad y validez, coeficientes (P1127)',
           [('Alfa, índice maníaco', 0.87, '0,87'), ('Alfa, índice depresivo', 0.89, '0,89'),
            ('Alfa, índice general', 0.74, '0,74'), ('CCI, total', 0.939, '0,939'),
            ('ρ maníaco con YMRS', 0.52, '0,52'), ('ρ depresivo con MADRS', 0.69, '0,69')],
           1.0, 330, PURPLE,
           'Alfa: consistencia interna; CCI: acuerdo entre evaluadores; ρ: correlación de Spearman con otra escala.',
           'corr14p', pitch=14.5)
    return it


# ================================================================== Zeschel 2013
def zesch13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Pródromo antes de la (hipo)manía y antes de la depresión (2013)', 'RIESGO · PRÓDROMO IV',
        'E · P1128 (entrevista retrospectiva BPSS-R, 42 TB I y II, Journal of Affective Disorders, 2013) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('corr14r'), pg_new('lability21')),
        'En 42 adultos con TB reciente, el pródromo de la primera depresión duró más que el de la primera (hipo)manía, y '
        'ambos mezclaron síntomas del propio polo con otros generales.',
        'Diseño y resultados (P1128)',
        [('Muestra', '42 pacientes ambulatorios con TB I o II de menos de 8 años de evolución, en tres centros alemanes (40,5 % '
                     'varones; 35,1 años; inicio a los 30,5). El primer episodio fue depresivo en 33 (78,6 %).'),
         ('Antes de la manía', 'Sentirse con mucha energía (85,7 %), agitación (78,6 %), verborrea (76,2 %), pensamiento '
                               'acelerado y menos necesidad de sueño (71,4 % cada uno).'),
         ('Antes de la depresión', 'Ánimo deprimido (83,0 %), menos vitalidad (81,0 %), agotamiento (78,6 %), cansancio '
                                   '(76,2 %) e insomnio (66,7 %).'),
         ('Duración', 'Con al menos un síntoma, el pródromo más largo fue de 3,1 meses antes de la (hipo)manía y de 10,3 antes '
                      'de la depresión (p 0,001); con tres o más, de 1,7 y 7,3 meses (p < 0,001).'),
         ('Estado', 'Parcial. Retrospectivo, en centros académicos y sin controles clínicos; la gravedad y la frecuencia de '
                    'los síntomas no difirieron entre polos (E4).', ESTADO['Parcial'])],
        'Comienzo y duración por polo, en meses (P1128)',
        [('Medida', 524), ('(Hipo)manía', 820), ('Depresión', 1000)],
        [['Primer episodio, n', '9', '33'],
         ['Comienzo de los síntomas maníacos', '1,3', '4,1'],
         ['Comienzo de todos los síntomas', '1,5', '4,3'],
         ['Pródromo, al menos 1 síntoma', '3,1', '10,3'],
         ['Pródromo, 3 o más síntomas', '1,7', '7,3'],
         ['Gravedad y frecuencia', 'igual', 'igual']],
        [dict(title='Oscilaciones del ánimo', pill='E · P1128', body=[
            'El 83,3 % refería oscilaciones previas del ánimo: el 40,5 % desde siempre y el 42,9 % surgidas unos ocho años '
            'antes del primer episodio, junto con alteraciones del ritmo diurno.']),
         dict(title='Diferencias por polo', pill='E · P1128', body=[
            'La labilidad del ánimo, las ideas extrañas y el índice de psicosis variaron según la polaridad del episodio '
            'siguiente; la mayoría de los síntomas surgió en la fase proximal del pródromo.']),
         dict(title='Lectura', pill='I', body=[
            'La depresión se anuncia con más antelación que la (hipo)manía y deja más margen para intervenir. La labilidad '
            'como predictor prospectivo está en la p. %d.' % pg_new('lability21')])],
        'zesch13')
    _extra(it, 401, 'Pródromo y comienzo de síntomas, meses (P1128)',
           [('Pródromo máximo, manía', 3.1, '3,1'), ('Pródromo máximo, depresión', 10.3, '10,3'),
            ('Tres síntomas, manía', 1.7, '1,7'), ('Tres síntomas, depresión', 7.3, '7,3'),
            ('Síntomas maníacos, manía', 1.3, '1,3'), ('Síntomas maníacos, depresión', 4.1, '4,1')],
           12.0, 330, RED,
           '«Manía» abrevia (hipo)manía; cada par compara el pródromo de la primera (hipo)manía con el de la primera depresión.',
           'zesch13', pitch=14.5)
    return it


# ================================================================== Akiskal 1995
def akis95j(n, part):
    _sync()
    it = _lamina(
        n, part, '¿Son prebipolares las depresiones de inicio juvenil? (1995)', 'RIESGO · PRÓDROMO V',
        'E · P1129 (revisión, J Am Acad Child Adolesc Psychiatry, 1995) | H · opinión de experto | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('oqu13'), pg_new('tempsub')),
        'Akiskal reunió ocho argumentos para leer las depresiones juveniles como antesala del TB y propuso los temperamentos '
        'distímico, ciclotímico e hipertímico como vías de desarrollo.',
        'Contenido de la revisión (P1129)',
        [('Argumentos', 'Inicio precoz, razón de sexos igualada, irritabilidad e ira explosiva propias de cuadros mixtos, '
                        'abuso de sustancias, mala respuesta o viraje con antidepresivos, recurrencia, carga familiar y '
                        'temperamento desregulado.'),
         ('Conversión', 'En la serie de Geller (1994), de 79 niños deprimidos seguidos cinco años, 10 desarrollaron un TB I y 15 '
                        'un TB II (32 %); la carga familiar de tres generaciones fue el mejor predictor.'),
         ('Predictores', 'Inicio peripuberal y agudo, cuadro hipersómnico y enlentecido, rasgos psicóticos, hipomanía con '
                         'tricíclicos y antecedente familiar de TB (Akiskal 1983; Strober y Carlson 1982).'),
         ('Familias', 'De 68 hijos o familiares jóvenes de bipolares, el 32 % tuvo un inicio insidioso (ciclotimia o distimia) '
                      'y otro 17 % enfermó en unos tres años; el inicio fue prepuberal en el 15 %.'),
         ('Estado', 'Marco. Revisión narrativa de un autor que defiende la hipótesis, apoyada en series clínicas pequeñas y en '
                    'su mayoría sin controles (E6).', ESTADO['Marco'])],
        'Datos citados en la revisión (P1129)',
        [('Dato', 524), ('Cifra', 740), ('Fuente citada', 1010)],
        [['Niños deprimidos que viran', '25 de 79 (32 %)', 'Geller 1994'],
         ['Primera depresión antes de 18', 'todos viraron', 'Akiskal 1983'],
         ['Distimia, 12 jóvenes', 'doble 6 · TB II 2 · igual 4', 'Akiskal 1985'],
         ['Ciclotimia, 10 jóvenes', 'TB I 4 · TB II 4 · igual 2', 'Akiskal 1985'],
         ['Inicio prepuberal', '15 %; 7 de 10, temperamental', 'Akiskal 1985'],
         ['Hijos con espectro afectivo', '24 %', 'LaRoche 1987'],
         ['Distimia y bipolaridad blanda', 'cerca de 1 de cada 3', 'Varias series']],
        [dict(title='Temperamentos', pill='H · P1129', body=[
            'Los temperamentos distímico, ciclotímico e hipertímico serían vías hacia la bipolaridad; el temperamento inhibido, '
            'ansioso y fóbico apuntaría a desenlaces no bipolares.']),
         dict(title='Inicio prepuberal', pill='E · P1129', body=[
            'En la serie familiar de 1985, todos los casos hipomaníacos prepuberales fueron varones, y la mayoría de los '
            'inicios prepuberales se quedó en el nivel temperamental.']),
         dict(title='Lectura', pill='I', body=[
            'Es la tesis que los estudios posteriores de depresión juvenil ponen a prueba con seguimientos más largos (pp. %d '
            'y %d); los temperamentos se tratan en la p. %d.' % (pg_new('oqu13'), pg_new('yang23'), pg_new('tempsub'))])],
        'akis95j')
    _extra(it, 401, 'Desenlaces bipolares citados, % (P1129)',
           [('Conversión, Geller 1994', 32.0, '32'), ('Inicio insidioso, 68 jóvenes', 32.0, '32'),
            ('Enfermaron en 3 años', 17.0, '17'), ('Inicio prepuberal', 15.0, '15'),
            ('Hijos con espectro afectivo', 24.0, '24'), ('Distimia hacia bipolaridad', 33.0, 'cerca de 33')],
           50.0, 330, TEAL,
           'Cifras de series citadas por el autor, de tamaño y método distintos; no son comparables entre sí.',
           'akis95j', pitch=14.5)
    return it


# ================================================================== Petersen et al. 2026, Early-BipoLife
def ebl26(n, part):
    _sync()
    it = _lamina(
        n, part, 'Síntomas depresivos que predicen el paso al TB: Early-BipoLife (2026)', 'RIESGO · PRÓDROMO VI',
        'E · P1130 (cohorte prospectiva multicéntrica, 1.083 personas en riesgo, Journal of Affective Disorders, 2026) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('barlong'), pg_new('zesch13')),
        'En dos años de seguimiento de 1.083 personas en riesgo, la carga depresiva y sobre todo la suicidalidad basal '
        'predijeron el paso al TB o la prescripción de un eutimizante.',
        'Diseño y resultados (P1130)',
        [('Diseño', '1.083 personas en riesgo de TB seguidas dos años en centros alemanes, con visitas a los 0, 6, 12, 18 y 24 '
                    'meses; 880 cumplían criterios de depresión mayor de por vida (SCID).'),
         ('Desenlace', 'Pasaron al TB 31 (2,9 %); con la prescripción de litio, lamotrigina, valproato, carbamazepina o '
                       'quetiapina como desenlace combinado, 57 (5,3 %).'),
         ('Depresión', 'La depresión mayor de por vida elevó el desenlace combinado (OR 2,87; IC 95 % 1,03–8,04), y cada punto '
                       'de la QIDS-SR16 lo aumentó un 7 % (OR 1,07; 1,01–1,13).'),
         ('Suicidalidad', 'Predijo con todos los instrumentos: ideas suicidas en la EPIbipolar (OR 3,34), suicidalidad en la '
                          'QIDS-SR16 (3,54; 3,43 con el TB solo) e ideación suicida en la IDS-C (2,03).'),
         ('Estado', 'Parcial. Pocos casos, intervalos amplios y un desenlace que incluye fármacos que pueden recetarse por la '
                    'propia suicidalidad (E4).', ESTADO['Parcial'])],
        'Predictores basales del desenlace combinado, OR (IC 95 %) (P1130)',
        [('Predictor', 524), ('OR (IC 95 %)', 740), ('Instrumento', 1010)],
        [['Depresión mayor de por vida', '2,87 (1,03–8,04)', 'SCID'],
         ['Carga depresiva, por punto', '1,07 (1,01–1,13)', 'QIDS-SR16'],
         ['Suicidalidad', '3,54 (1,77–7,09)', 'QIDS-SR16'],
         ['Ideas suicidas', '3,34 (1,17–9,53)', 'EPIbipolar'],
         ['Calidad del ánimo', '3,77 (1,58–9,00)', 'IDS-C'],
         ['Cambio del apetito', '3,40 (1,64–7,05)', 'IDS-C'],
         ['Ánimo triste', '0,28 (0,12–0,67)', 'IDS-C']],
        [dict(title='Solo el TB', pill='E · P1130', body=[
            'Con el TB como único desenlace, siguieron prediciendo la suicidalidad de la QIDS-SR16 (OR 3,43; 1,24–9,44) y el '
            'cambio del apetito (2,71); la carga depresiva dejó de ser significativa (1,05 y 1,02).']),
         dict(title='Asociaciones inversas', pill='E · P1130', body=[
            'El ánimo triste y los síntomas de pánico o fobia (OR 0,45) se asociaron a menos transiciones. El grupo con '
            'depresión de por vida tenía menos antecedente familiar de TB (6,7 frente a 12,3 %).']),
         dict(title='Lectura', pill='I', body=[
            'Los autores advierten que la guía alemana S3 aconseja litio ante la suicidalidad, lo que puede inflar el '
            'desenlace combinado. Las transiciones son bajas, como con los criterios BAR (p. %d).' % pg_new('barlong')])],
        'ebl26')
    _extra(it, 401, 'Predictores basales, OR del desenlace combinado (P1130)',
           [('Calidad del ánimo, IDS-C', 3.77, '3,77'), ('Suicidalidad, QIDS-SR16', 3.54, '3,54'),
            ('Cambio del apetito, IDS-C', 3.40, '3,40'), ('Ideas suicidas, EPIbipolar', 3.34, '3,34'),
            ('Depresión de por vida', 2.87, '2,87'), ('Ideación suicida, IDS-C', 2.03, '2,03')],
           5.0, 330, NAVY,
           'Regresiones logísticas binarias, una por síntoma; desenlace: TB o prescripción de un eutimizante en dos años.',
           'ebl26', pitch=14.5)
    return it


for _f in (egel00, corr14r, corr14p, zesch13, akis95j, ebl26):
    _f.nofix = True

PLACE = [('7', 'yang23', egel00), ('7', 'egel00', corr14r), ('7', 'corr14r', corr14p), ('7', 'corr14p', zesch13),
         ('7', 'zesch13', akis95j), ('7', 'akis95j', ebl26)]
