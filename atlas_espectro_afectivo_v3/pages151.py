"""Atlas v4.73 · curso de las fases y polaridad dominante, lote 12: instrumentos y cohortes (P1156–P1163).

Nueve láminas con la ficha común (pages48), en el cap. 6 tras las cohortes clásicas de historia natural (alm16): la
metodología longitudinal de la red Stanley (P1160, 2001), las variables de curso del life chart prospectivo y el recuento de
episodios y virajes (P1156, 2015), la validación de la entrevista LIFE (P1157, 2022), los síntomas subsindrómicos en el life
chart de McMaster (P1158, 2003), los tres tipos de curso y sus redes de síntomas (P1163, 2015), el curso con remisión completa
y la respuesta al litio en familias (P1162, 2024), la cohorte Prechter (P1159, 2023) y las subclases fenotípicas para
estudios longitudinales (P1161, 2022).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages41 import para
import layout31 as L
from layout31 import text, PURPLE, TEAL, NAVY, RED, OCHRE  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def _rel(src, a, b):
    return '%s | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (src, pg_new(a), pg_new(b))


# ================================================================== Leverich et al. 2001, red Stanley
def leve01(n, part):
    _sync()
    it = _lamina(
        n, part, 'Red Stanley: el curso diario como medida principal (2001)', 'CURSO · INSTRUMENTOS',
        _rel('E · P1160 (diseño y métodos de la Stanley Foundation Bipolar Network, Journal of Affective Disorders, 2001)',
             'poltime', 'koen15a'),
        'La red se construyó alrededor del life chart diario: la evaluación longitudinal primaba sobre cualquier otra medida, '
        'con ensayos en cinco niveles de rigor.',
        'Diseño de la red (P1160)',
        [('Origen', 'En 1991, solo 3 de los 133 estudios de tratamiento financiados por el NIMH trataban el TB. La Stanley '
                    'Foundation financió una red de cinco sedes: Bethesda, Los Ángeles, Dallas, Cincinnati y Utrecht.'),
         ('Niveles', 'I, doble ciego con escalas completas; II, aleatorizado abierto; III, aleatorizado con medidas globales '
                     'en la práctica comunitaria; IV, casos con fármacos nuevos; V, observación naturalística.'),
         ('Diagnóstico', 'SCID-DSM-IV ampliada: la manía de menos de 7 días con incapacidad completa cuenta como TB I; la '
                         'hipomanía de 24 h a 4 días, como TB II, y la de menos de 24 h, como TB no especificado.'),
         ('Comorbilidad', 'En los primeros 261 pacientes, más del 60 % tenía otro trastorno del eje I de por vida; el 42 %, '
                          'abuso de sustancias, y otro 42 %, un trastorno de ansiedad.'),
         ('Estado', 'Apoyada como método: descrito con detalle y validado frente a escalas transversales dentro de la propia '
                    'red; el artículo no aporta resultados de curso (E6).', ESTADO['Apoyada'])],
        'Validez del life chart prospectivo (P1160)',
        [('Comparación', 524), ('Muestra', 760), ('r', 1010)],
        [['LCM-depresión y Ham-D', 'Denicoff 1997', '0,86'],
         ['LCM-manía e YMRS', 'Denicoff 1997', '0,61'],
         ['LCM y escala GAS', 'Denicoff 1997', '0,81'],
         ['LCM-depresión (7 días) e IDS-C', '270 pacientes de la red', '0,76'],
         ['LCM-manía (2 días) e YMRS', '270 pacientes de la red', '0,71'],
         ['Acuerdo entre evaluadores', 'entrevistas grabadas, 7 días', '>0,9']],
        [dict(title='Por qué el life chart', pill='E · P1160', body=[
            'Recoge ciclos ultradianos, dibuja el curso sin criterios previos de episodio, mide la gravedad por la disfunción y '
            'tiene versión autoaplicada que implica al paciente.']),
         dict(title='CGI-BP', pill='E · P1160', body=[
            'Variante de la CGI para el TB: puntúa por separado manía, depresión y global, con gravedad de 0 a 9 y cambio frente '
            'a la fase previa y frente a la peor fase.']),
         dict(title='Lectura', pill='I', body=[
            'Pasar al paciente la carga de puntuar permitió reclutar en la práctica comunitaria. El tiempo en cada polo está en '
            'la p. %d; las variables del life chart, en la p. %d.' % (pg_new('poltime'), pg_new('koen15a'))])],
        'leve01')
    _extra(it, 401, 'Respuesta en observaciones abiertas de nivel IV, % (P1160)',
           [('Gabapentina añadida (n = 28)', 72.0, '72'), ('Lamotrigina añadida (n = 17)', 65.0, '65'),
            ('Olanzapina (n = 14)', 57.0, '57'), ('Topiramato añadido (22 de 41)', 54.0, '54')],
           100.0, 330, OCHRE,
           'Mejoría moderada o marcada en la CGI-BP. La gabapentina ciega en monoterapia no superó al placebo (Frye 2000): el '
           'nivel IV solo genera hipótesis para los niveles I a III.',
           'leve01', pitch=14.5)
    return it


# ================================================================== Koenders et al. 2015, variables del LCM-p
def koen15a(n, part):
    _sync()
    it = _lamina(
        n, part, 'Life chart prospectivo: cuatro variables de curso (2015)', 'CURSO · INSTRUMENTOS',
        _rel('E · P1156 (revisión sistemática de 21 estudios con el life chart prospectivo diario del NIMH, 1996–2014, '
             'Journal of Affective Disorders, 2015)', 'leve01', 'koen15b'),
        'De un mismo life chart diario salen cuatro medidas; las dos globales se calculan igual en todos los estudios, pero '
        'ninguna de ellas recoge el patrón de ciclación.',
        'Revisión sistemática (P1156)',
        [('Búsqueda', 'Nueve bases de datos, de enero de 1996 a diciembre de 2014: 1.352 registros y 21 estudios con life chart '
                      'diario, TB I o II en adultos, 30 pacientes o más y 3 meses o más de seguimiento.'),
         ('Estudios', 'Doce sobre curso y predictores, seis sobre efectos de la medicación y tres sobre validez; proceden de '
                      'siete poblaciones y el 76 % usó a la vez la versión del clínico y la del paciente.'),
         ('Gravedad', 'Cada día se puntúa por el deterioro funcional en cuatro niveles por polo: leve, moderado bajo, moderado '
                      'alto y grave. Las versiones del clínico y del paciente están validadas; la retrospectiva, no.'),
         ('Cumplimiento', 'Muy variable, del 10 % al 91 %. El autorregistro diario pesa y se abandona; los autores citan las '
                          'versiones electrónicas como posible remedio.'),
         ('Estado', 'Apoyada: revisión con criterios explícitos; demuestra el desacuerdo entre definiciones, no la '
                    'superioridad de ninguna (E2).', ESTADO['Apoyada'])],
        'Variables de curso en los 21 estudios (P1156)',
        [('Variable', 524), ('Definición más usada', 720), ('Estudios', 1040)],
        [['Gravedad media', 'días ponderados por nivel / días observados', '14 (66 %)'],
         ['Tiempo con deterioro', 'días con deterioro / días observados', '12 (57 %)'],
         ['Episodios DSM', 'depresión 2 semanas; hipomanía 4 días; manía 1 semana', '9 (43 %)'],
         ['Episodios leapfrog', 'umbrales de 1–2 días; cierre tras 2 semanas eutímicas', '8 (38 %)'],
         ['Virajes', 'paso a un estado sostenido o cruce de la línea media', '6 (29 %)']],
        [dict(title='Gravedad media', pill='E · P1156', body=[
            'Fórmula de Denicoff (1997): días graves × 10, moderados altos × 7,5, moderados bajos × 5 y leves × 2,5, divididos '
            'por los días observados, para cada polo.']),
         dict(title='Días mixtos', pill='E · P1156', body=[
            'El manual del life chart suma el día mixto a los dos polos; Denicoff (2002) lo cuenta solo como maníaco si cumple '
            'criterios de (hipo)manía. La regla cambia el tiempo deprimido.']),
         dict(title='Lectura', pill='I', body=[
            'Tiempo con deterioro y gravedad media resumen la carga, pero no separan al que cicla rápido del que tiene episodios '
            'largos. El recuento de episodios se compara en la p. %d.' % pg_new('koen15b')])],
        'koen15a')
    _extra(it, 401, 'Siguen con el life chart diario, % (un estudio de 1 a 4 años, P1156)',
           [('Primer año', 91.0, '91'), ('Segundo año', 55.0, '55'), ('Tercer año', 34.0, '34'), ('Cuarto año', 26.0, '26')],
           100.0, 330, TEAL,
           'Ejemplo de la tabla 1 de la revisión. En otros estudios, el abandono superó el 90 % (Goldberg 2008) o el 66 % '
           '(registro durante el ciclo menstrual).',
           'koen15a', pitch=14.5)
    return it


# ================================================================== Koenders et al. 2015, episodios y virajes
def koen15b(n, part):
    _sync()
    it = _lamina(
        n, part, 'Contar episodios en el life chart: DSM frente a leapfrog (2015)', 'CURSO · INSTRUMENTOS',
        _rel('E · P1156 (revisión sistemática, 2015; datos de Kupka 2005, van Zaane 2010, Post 2001 y Leverich 2006)',
             'koen15a', 'rapidcyc'),
        'La regla leapfrog, pensada para no inflar el recuento, detecta en la práctica más episodios que el DSM, porque '
        'admite episodios de uno o dos días.',
        'Reglas de recuento (P1156)',
        [('DSM', 'En Kupka 2005 y 2007, Post 2010 y van Zaane 2010: depresión de 2 semanas o más y gravedad moderada baja; '
                 'hipomanía de 4 días, leve; manía de 1 semana, moderada baja o con ingreso.'),
         ('Leapfrog', 'Denicoff 1997: manía con 1 día moderado o grave; hipomanía con 2 días leves; depresión con 2 días '
                      'moderados o 1 grave. Solo es aplicable al life chart prospectivo diario.'),
         ('Cierre', 'El episodio termina con un cambio de polaridad o 2 semanas eutímicas; si la eutimia dura menos que el '
                    'tramo afectivo contiguo más largo, el episodio se prolonga.'),
         ('Virajes', 'Tres definiciones: paso a un episodio completo, paso a una hipomanía breve de 1 día o más (Post 2001, '
                     'Leverich 2006) o cualquier cruce de la línea media del gráfico.'),
         ('Estado', 'Parcial: las diferencias entre reglas están documentadas, pero no hay patrón oro para decidir cuál refleja '
                    'mejor el curso real (E2).', ESTADO['Parcial'])],
        'Episodios que añade la regla leapfrog (P1156)',
        [('Estudio', 524), ('Comparación con el recuento DSM', 700), ('Más', 1040)],
        [['Kupka 2005', 'cicladores rápidos, media de episodios', '+9'],
         ['van Zaane 2010', 'manías', '+6,4'],
         ['van Zaane 2010', 'depresiones', '+2,5'],
         ['van Zaane 2010', 'hipomanías', '+1,5']],
        [dict(title='Ejemplo de 31 días', pill='E · P1156', body=[
            'En el gráfico ficticio de la revisión, los criterios completos no dan ningún viraje; con hipomanía breve hay dos, y '
            'con el cruce de la línea media, tres. El mismo curso da tres cifras.']),
         dict(title='Para qué sirve cada una', pill='H · P1156', body=[
            'Los criterios DSM captan el patrón general y los episodios completos; las reglas breves, la ciclación rápida o '
            'ultrarrápida y los virajes inducidos por antidepresivos.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores piden declarar y justificar la regla usada. Al comparar la ciclación rápida (p. %d) o el viraje (p. %d), '
            'la definición pesa tanto como la muestra.' % (pg_new('rapidcyc'), pg_new('bunn72a'))])],
        'koen15b')
    _extra(it, 401, 'Virajes durante el tratamiento antidepresivo, % de pacientes (Post 2001)',
           [('A hipomanía o manía completa', 14.0, '14'), ('Solo ultradiano o hipomanía breve', 18.0, '18'),
            ('Con algún viraje', 32.0, '32')],
           50.0, 330, RED,
           'Citado en P1156. Con criterios de episodio completo se ve menos de la mitad de los virajes: las hipomanías breves '
           'y los virajes ultradianos duplican la cifra.',
           'koen15b', pitch=14.5)
    return it


# ================================================================== Porter et al. 2022, validación de la LIFE
def port22(n, part):
    _sync()
    it = _lamina(
        n, part, 'Entrevista LIFE retrospectiva frente a escalas simultáneas (2022)', 'CURSO · INSTRUMENTOS',
        _rel('E · P1157 (análisis secundario de dos ECA de terapia interpersonal y de ritmos sociales, Christchurch, 137 '
             'pacientes, Brain Sciences, 2022)', 'koen15a', 'yocu23'),
        'Reconstruir seis meses de ánimo semana a semana funciona bien para la depresión (r = 0,57), peor para la manía '
        '(r = 0,40) y empeora si el paciente está deprimido.',
        'Validación (P1157)',
        [('LIFE', 'Entrevista de Keller (1987), telefónica y ciega, cada 6 meses: puntúa cada semana de 1 (sin síntomas) a 6 '
                  '(criterios con psicosis o deterioro extremo). Lleva de 20 a 30 minutos.'),
         ('Muestra', 'Dos ECA de 18 meses: 95 pacientes de 15 a 36 años y 42 de 18 a 64, eutímicos al entrar; TB I en el 82 % y '
                     'el 67 %. MADRS e YMRS por psiquiatras cada 8–9 semanas: 1.232 pares.'),
         ('Correlación', 'Bruta de 0,57 para la depresión y de 0,40 para la manía; no cambia con el subtipo. Es mejor al '
                         'principio y al final del semestre que en medio, donde faltan anclas.'),
         ('Ánimo actual', 'Con MADRS de 8 o menos al hacer la entrevista, r = 0,57 (617 pares); con MADRS mayor de 8, r = 0,45 '
                          '(297): deprimido, el paciente recuerda peor su semestre.'),
         ('Estado', 'Parcial: buena validez para la carga depresiva; la manía fue rara y leve, y el análisis es secundario '
                    '(E4).', ESTADO['Parcial'])],
        'MADRS media por nivel de la LIFE-depresión (P1157)',
        [('LIFE', 524), ('Significado del nivel', 600), ('MADRS', 1040)],
        [['1', 'sin síntomas (720 semanas)', '4,6'],
         ['2', 'síntomas residuales', '9,2'],
         ['3', 'remisión parcial', '12,9'],
         ['4', 'síntomas importantes sin criterios DSM', '17,7'],
         ['5', 'criterios DSM de episodio', '20,4'],
         ['6', 'con psicosis o deterioro extremo (2 semanas)', '26,5']],
        [dict(title='Umbral', pill='E · P1157', body=[
            'Para «depresión leve» (MADRS mayor de 12), el área bajo la curva fue 0,78; una LIFE de 3 o más dio una sensibilidad '
            'del 70 % y una especificidad del 80 %.']),
         dict(title='El centro del semestre', pill='H · P1157', body=[
            'El evaluador ancla primero los sucesos del semestre; la semana tras la última entrevista y las recientes se recuerdan '
            'mejor. Una LIFE trimestral concordaría más, con más carga.']),
         dict(title='Lectura', pill='I', body=[
            'La LIFE sostiene el seguimiento semanal del NIMH (p. %d) y se aplica cada dos años en la cohorte Prechter (p. %d).'
            % (pg_new('judd02'), pg_new('yocu23'))])],
        'port22')
    _extra(it, 401, 'YMRS media por nivel de la LIFE-manía (P1157)',
           [('Nivel 1 (994 semanas)', 1.2, '1,2'), ('Nivel 2 (45)', 3.6, '3,6'), ('Nivel 3 (96)', 4.4, '4,4'),
            ('Nivel 4 (43)', 6.3, '6,3'), ('Nivel 5 (6)', 11.0, '11')],
           15.0, 330, PURPLE,
           'El nivel 6 (3 semanas) dio 4,7. Casi no hubo YMRS mayores de 8, así que no se calculó la curva ROC para la manía.',
           'port22', pitch=14.5)
    return it


# ================================================================== MacQueen et al. 2003, síntomas subsindrómicos
def macq03(n, part):
    _sync()
    it = _lamina(
        n, part, 'Síntomas subsindrómicos en el life chart: un año en McMaster (2003)', 'CURSO · INSTRUMENTOS',
        _rel('E · P1158 (138 ambulatorios con TB I o II seguidos de forma prospectiva una media de tres años, Bipolar '
             'Disorders, 2003)', 'judd02', 'subsyn08'),
        'Un año sin episodios no es un año sano: con síntomas subsindrómicos se funciona peor que eutímico y se gastan tantas '
        'consultas y fármacos como con episodios.',
        'Cohorte de McMaster (P1158)',
        [('Método', 'Ambulatorios consecutivos de 1994 a 1999, TB I o II por SCID, de 18 a 65 años. Life chart del NIMH '
                    'modificado y anclado en la Ham-D y la YMRS, de −3 a +3, por la enfermera de referencia.'),
         ('Grupos', 'Según el último año: eutímico (una semana en ±1 como mucho), subsindrómico (±1 más de una semana, o '
                    'depresión de menos de 2 semanas) y sindrómico (episodio con criterios o ingreso).'),
         ('Reparto', '44 eutímicos (31,9 %), 36 subsindrómicos (26,1 %) y 58 sindrómicos (42,0 %). Ciclación rápida en el '
                     '13,6 %, el 33,3 % y el 39,7 %; mujeres, el 83 % de los subsindrómicos.'),
         ('Recursos', 'Contactos clínicos: 35, 58 y 61; ensayos de fármaco al año: 0,69, 1,85 y 2,82; antidepresivos: 0,6, '
                      '2,5 y 2,9. TEC aguda en el 22,4 % de los sindrómicos.'),
         ('Estado', 'Parcial: cohorte naturalística de un centro; la comorbilidad se midió al entrar y el grupo depende de '
                    'un solo año (E4).', ESTADO['Parcial'])],
        'Comorbilidad por grupo, % (P1158)',
        [('Trastorno', 524), ('Eutímico / subsindrómico / sindrómico', 720), ('p', 1040)],
        [['Cualquier ansiedad', '38,6 / 80,6 / 53,4', '<0,01'],
         ['Trastorno de pánico', '22,7 / 47,2 / 17,2', '<0,01'],
         ['Ansiedad generalizada', '15,9 / 52,8 / 29,3', '<0,01'],
         ['Cualquier TCA', '4,5 / 27,8 / 15,5', '<0,02'],
         ['Abuso de sustancias previo', '25,0 / 33,3 / 29,3', 'ns']],
        [dict(title='Ansiedad', pill='E · P1158', body=[
            'Cuatro de cada cinco subsindrómicos tenían un trastorno de ansiedad, frente a dos de cada cinco eutímicos. Los '
            'autores creen que tratar solo el ánimo no basta.']),
         dict(title='Sin predictores', pill='E · P1158', body=[
            'Ni el sexo (tendencia, p < 0,06), ni la edad de inicio, ni la duración de la enfermedad separaron a los grupos; solo '
            'lo hicieron la ciclación rápida y la comorbilidad.']),
         dict(title='Lectura', pill='I', body=[
            'Concuerda con el curso semanal del NIMH, dominado por semanas subsindrómicas (p. %d), y con los síntomas residuales '
            'en remisión (p. %d).' % (pg_new('judd02'), pg_new('subsyn08'))])],
        'macq03')
    _extra(it, 401, 'GAF media del último año (P1158)',
           [('Eutímicos (44)', 75.7, '75,7'), ('Subsindrómicos (36)', 69.0, '69,0'), ('Sindrómicos (58)', 63.6, '63,6')],
           100.0, 330, TEAL,
           'Los tres grupos difieren entre sí (p < 0,001). En la GAF máxima del año, los subsindrómicos (75,8) quedan por debajo '
           'de los eutímicos (78,2) y a la altura de los sindrómicos (76,0).',
           'macq03', pitch=14.5)
    return it


# ================================================================== Koenders et al. 2015, tipos de curso y redes
def koen15n(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tres tipos de curso y sus redes de síntomas (La Haya, 2015)', 'CURSO · INSTRUMENTOS',
        _rel('E · P1163 (125 ambulatorios con TB I o II seguidos dos años con life chart mensual, PLoS One, 2015)',
             'koen15a', 'polcohorts'),
        'Dos años de life chart separan tres cursos, estable, depresivo y ciclante; en los ciclantes, los síntomas maníacos y '
        'depresivos forman la red más densa.',
        'Cohorte y método (P1163)',
        [('Muestra', '173 ambulatorios de La Haya con TB I o II (MINI-PLUS); 125 completaron las ocho visitas trimestrales. '
                     'Edad media de 50,6 años, 60 % mujeres, 72 % TB I y 73 % con litio.'),
         ('Tipos', 'Poco afectado: estable más del 90 % del tiempo o leve un tercio como mucho. Depresivo: deterioro depresivo '
                   'más de un tercio. Ciclante: más de un cuarto en cada polo, o predominio maníaco o mixto.'),
         ('Red', 'Catorce síntomas de la QIDS-SR y la YMRS en la visita más sintomática, unidos por correlaciones de Spearman; '
                 'densidad y centralidad con intervalos por remuestreo.'),
         ('Centralidad', 'Ciclantes: concentración y suicidalidad. Depresivos: autoestima baja y enlentecimiento. Estables: '
                         'verborrea y ánimo elevado. La pérdida de energía es central en los tres.'),
         ('Estado', 'Parcial: análisis exploratorio con unos 40 pacientes por grupo, síntomas leves y redes transversales; '
                    'los autores piden replicación (E4).', ESTADO['Parcial'])],
        'Tipos de curso a dos años (P1163)',
        [('Tipo (pacientes)', 524), ('Meses con deterioro: depresivo / maníaco', 700), ('Densidad', 1040)],
        [['Poco afectado (47)', '2,7 / 1,4', '0,186'],
         ['Depresivo (42)', '12,2 / 1,3', '0,171'],
         ['Ciclante (36)', '7,7 / 3,3', '0,250']],
        [dict(title='Ciclantes', pill='E · P1163', body=[
            'Más jóvenes (45,8 años frente a 53,1 y 51,9). La red densa sugiere un repertorio homogéneo: quien tiene un síntoma '
            'suele tener los demás, lo que encaja con mixtos y virajes.']),
         dict(title='Depresivos', pill='E · P1163', body=[
            'La red menos densa pese a síntomas intensos (QIDS de 12,9): más combinaciones individuales. En ningún grupo los '
            'síntomas de cada polo forman racimos aislados.']),
         dict(title='Lectura', pill='H · P1163', body=[
            'El mejor predictor del curso futuro es el pasado; los síntomas centrales serían dianas de vigilancia. La polaridad '
            'predominante por cohortes está en la p. %d.' % pg_new('polcohorts')])],
        'koen15n')
    _extra(it, 401, 'Densidad de la red con las cinco visitas semestrales (P1163)',
           [('Poco afectado', 0.159, '0,159'), ('Depresivo', 0.141, '0,141'), ('Ciclante', 0.227, '0,227')],
           0.3, 330, PURPLE,
           'Análisis de sensibilidad con la media de las cinco evaluaciones: se mantiene el orden, con la red ciclante más densa '
           'y la depresiva menos. Densidad = media de las correlaciones entre síntomas.',
           'koen15n', pitch=14.5)
    return it


# ================================================================== Duffy y Grof 2024, curso, familias y litio
def duff24(n, part):
    _sync()
    it = _lamina(
        n, part, 'Curso con remisión completa y respuesta al litio en familias (2024)', 'CURSO · INSTRUMENTOS',
        _rel('H · P1162 (revisión narrativa de seis décadas de seguimiento de pacientes y familias, Ottawa y Halifax, 2024)',
             'koen15n', 'lithhist'),
        'Para Duffy y Grof, la forma del curso es el mejor marcador: el curso episódico con remisión completa predice la '
        'respuesta al litio y se repite en padres e hijos.',
        'Programa y definiciones (P1162)',
        [('Origen', 'Grof sigue pacientes desde 1962 y el programa clínico existe desde 1968, con litio desde 1966; '
                    'seguimientos de 3 a 55 años, con diagnóstico SADS-L por consenso ciego y la tradición de Angst.'),
         ('Definiciones', 'Respondedor al litio: alto riesgo previo y ninguna recurrencia durante más de 3 años o dos '
                          'longitudes de ciclo con litemias adecuadas. No respondedor: dos recurrencias con litemias adecuadas.'),
         ('Perfil', 'Curso recurrente con intervalos libres completos, predominio depresivo, poca comorbilidad y familiares '
                    'con trastornos episódicos; con ese perfil la respuesta se predice en más del 80 % (Grof, 1983).'),
         ('Descendientes', 'Hijos seguidos hasta 20 años con K-SADS-PL: la ansiedad y los trastornos del sueño infantiles '
                           'predicen episodios afectivos en ambos grupos; el debut es depresivo en más del 85 %.'),
         ('Estado', 'Propuesta: síntesis de un grupo con datos propios, en parte no publicados; fuera del alcance de una '
                    'revisión sistemática (E6).', ESTADO['Propuesta'])],
        'Respondedores y no respondedores al litio (P1162)',
        [('Rasgo', 524), ('Respondedor al litio', 680), ('No respondedor', 900)],
        [['Curso', 'Episódico, remisión completa', 'Fluctuación crónica'],
         ['Familia', 'Solo trastornos episódicos', 'Otro espectro de trastornos'],
         ['Hijos: desarrollo', 'Normal o brillante', 'Problemas académicos y sociales'],
         ['Hijos: ansiedad y sueño', 'Episódicos y remitentes', 'Crónicos o parciales'],
         ['Hijos: psicosis inicial', 'Menos que en el otro grupo', 'Menos del 30 % de episodios'],
         ['Estabilizador útil', 'Litio, como el progenitor', 'Otro, como el progenitor']],
        [dict(title='Remisión real', pill='H · P1162', body=[
            'Hay que separar la respuesta verdadera, con remisión completa y fin de las recurrencias, de la mejoría parcial con '
            'fluctuación: confundir recuperación funcional con remisión mantiene tratamientos insuficientes.']),
         dict(title='Familias', pill='E · P1162', body=[
            'Los familiares afectados reciben diagnósticos distintos, pero comparten el perfil de curso y la respuesta al mismo '
            'estabilizador; los autores piden incluir la historia familiar en las guías.']),
         dict(title='Lectura', pill='I', body=[
            'Es la tesis kraepeliniana del curso como criterio, frente al corte transversal del DSM-III. Las redes por tipo de '
            'curso están en la p. %d y la historia del litio en la p. %d.' % (pg_new('koen15n'), pg_new('lithhist'))])],
        'duff24')
    return it


# ================================================================== Yocum et al. 2023, cohorte Prechter
def yocu23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cohorte Prechter: 17 años de seguimiento bimestral (Michigan, 2023)', 'CURSO · INSTRUMENTOS',
        _rel('E · P1159 (actualización del perfil de la cohorte longitudinal Prechter, Universidad de Michigan, 2023)',
             'port22', 'mcin22'),
        'Una cohorte abierta de 1.393 personas con autoinformes cada dos meses durante hasta 17 años: el curso se mide como '
        'serie temporal, no como suma de episodios.',
        'Cohorte (P1159, corte a 31 de diciembre de 2022)',
        [('Diseño', 'Cohorte abierta desde 2006 en Ann Arbor, con controles; se sigue a quien cambia de diagnóstico. Unas '
                    '182.000 evaluaciones bimestrales, 30.000 semestrales y 84.000 anuales.'),
         ('Participantes', '962 del espectro bipolar (660 TB I, 187 TB II, 81 no especificado y 34 esquizoafectivos), 288 '
                           'controles y 143 con otros diagnósticos; edad media de ingreso de 38,9 años y 64 % mujeres.'),
         ('Seguimiento', 'Mediana de 8 años (0 a 17) y retención del 65 %: 899 activos, 254 abandonos, 176 sin respuesta en '
                         'tres años, 15 retiran sus datos y 64 muertes.'),
         ('Mortalidad', 'Murió el 5,5 % con TB I, el 4,3 % con TB II y el 14,8 % con TB no especificado, frente a menos del '
                        '1,7 % de los controles.'),
         ('Estado', 'Parcial: cohorte de ciudad universitaria, 80 % caucásica y con ingreso tardío; diagnóstico aún según el '
                    'DSM-IV (E4).', ESTADO['Parcial'])],
        'Instrumentos de seguimiento (P1159)',
        [('Instrumento', 524), ('Frecuencia y medidas', 680), ('Cumplim.', 1010)],
        [['PHQ-9', 'Bimestral, 41.419', '74 %'],
         ['ASRM', 'Bimestral, 41.834', '74 %'],
         ['GAD-7', 'Bimestral, 30.020', '65 %'],
         ['LIFE', 'Bienal desde 2008, 4.140', '91 %'],
         ['HDRS / YMRS', 'Anual, 9.924 / 9.961', '64 / 94 %'],
         ['Neuropsicología', 'Basal 1.324; 428 a 5 y 120 a 10 años', '—']],
        [dict(title='Hallazgos', pill='E · P1159', body=[
            'El cronotipo tardío predice más depresión a cinco años; cognición y personalidad son estables, con rendimiento menor '
            'que los controles pero el mismo ritmo de declive.']),
         dict(title='Inestabilidad', pill='E · P1159', body=[
            'En el modelo de Yee (2021) los episodios no siguen un ritmo: surgen de una inestabilidad afectiva persistente, con '
            'un retorno lento y desregulado al punto de equilibrio.']),
         dict(title='Lectura', pill='I', body=[
            'El ingreso a los 38,6 años, frente a un primer episodio a los 17,6, deja fuera las fases tempranas. La validación '
            'del LIFE está en la p. %d.' % pg_new('port22')])],
        'yocu23')
    _extra(it, 401, 'Situación de los 1.393 participantes, % (P1159)',
           [('Activos', 64.5, '64,5'), ('Abandonan', 18.2, '18,2'), ('Sin respuesta', 12.6, '12,6'), ('Fallecidos', 4.6, '4,6')],
           70.0, 330, TEAL,
           'El 94 % de quienes abandonan permite seguir usando sus datos. Desde 2020 se prioriza reclutar casos de inicio '
           'reciente y minorías (31 % de los 74 incluidos).',
           'yocu23', pitch=14.5)
    return it


# ================================================================== McInnis et al. 2022, siete subclases fenotípicas
def mcin22(n, part):
    _sync()
    it = _lamina(
        n, part, 'Siete subclases fenotípicas para estudios longitudinales (2022)', 'CURSO · INSTRUMENTOS',
        _rel('H · P1161 (revisión y propuesta de un grupo internacional de 18 autores, Bipolar Disorders, 2022)',
             'yocu23', 'duff24'),
        'Sin biomarcadores ni etiología conocida, los autores proponen grandes cohortes globales que midan siete dominios con '
        'un marco ontológico común y ciencia abierta.',
        'Argumento (P1161)',
        [('Diagnóstico', 'La etiología se desconoce y no hay biomarcadores fiables, en parte por muestras clínicas pequeñas, '
                         'poco representativas y transversales; el espectro alcanza el 4,4 % con las formas subumbrales.'),
         ('Marco', 'Ordenan los datos según el paradigma de Kuhn: ontología, epistemología, metodología y axiología. Cada '
                   'subclase admite datos categóricos, dimensionales o ambos.'),
         ('Curso', 'Los pacientes están eutímicos menos de la mitad del tiempo; los déficits cognitivos preceden al inicio en '
                   'unos y aparecen por neuroprogresión en otros.'),
         ('Programa', 'Redes mundiales con protocolos compartidos y modelado matemático de los patrones individuales para '
                      'estratificar y predecir; el esquema ya se aplica en la cohorte Prechter.'),
         ('Estado', 'Propuesta: marco metodológico sin datos nuevos y con conflictos de interés amplios (E6).',
          ESTADO['Propuesta'])],
        'Subclases fenotípicas (P1161)',
        [('Subclase', 524), ('Qué describe y tipo de dato', 680), ('Cómo se mide', 900)],
        [['Enfermedad', 'Qué tiene: categórica', 'Entrevista clínica'],
         ['Neurocognición', 'Cómo funciona: dimensional', 'Evaluación de laboratorio'],
         ['Personalidad', 'Quién es: dimensional', 'Autoinforme'],
         ['Historia vital', 'Qué le pasó: categórica y dimensional', 'Autoinforme'],
         ['Conductas motivadas', 'Qué hace: categórica y dimensional', 'Clínica y autoinforme'],
         ['Sueño y ritmos', 'Su ritmo diario: categórica y dimensional', 'Clínica, laboratorio y autoinforme'],
         ['Evolución y respuesta', 'Trayectoria y respuesta: categórica y dimensional', 'Clínica, laboratorio y autoinforme']],
        [dict(title='Sustancias', pill='E · P1161', body=[
            'Al menos la mitad de los pacientes tiene un trastorno por uso de sustancias a lo largo de la vida; sustancias, comida '
            'y juego entran en la subclase de conductas motivadas, según McHugh y Slavney.']),
         dict(title='Subtipos', pill='H · P1161', body=[
            'Recogen la hipótesis de que el TB II esté más cerca del trastorno depresivo mayor que del TB I, una pregunta que '
            'solo resolverían cohortes amplias y mixtas.']),
         dict(title='Lectura', pill='I', body=[
            'Es el armazón teórico de la cohorte Prechter (p. %d) y coincide con Duffy y Grof en medir el curso y la respuesta '
            'como fenotipo (p. %d).' % (pg_new('yocu23'), pg_new('duff24'))])],
        'mcin22')
    return it


for _f in (leve01, koen15a, koen15b, port22, macq03, koen15n, duff24, yocu23, mcin22):
    _f.nofix = True

PLACE = [('6', 'alm16', leve01), ('6', 'leve01', koen15a), ('6', 'koen15a', koen15b), ('6', 'koen15b', port22),
         ('6', 'port22', macq03), ('6', 'macq03', koen15n), ('6', 'koen15n', duff24), ('6', 'duff24', yocu23),
         ('6', 'yocu23', mcin22)]
