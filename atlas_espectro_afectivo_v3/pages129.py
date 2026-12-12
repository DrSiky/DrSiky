"""Atlas v4.51 · depresión bipolar frente a unipolar, lote 2: diferencial práctico (P1046–P1052).

Seis láminas con la ficha común (pages48) en el cap. 5, tras «Siete rasgos que separan el TB I del TDM» (leonp15), y una en el
cap. 10, tras la neuroanatomía funcional de la manía (neuroman):
1. Pistas, regla de tres y cribado en atención primaria (P1046, 2007).
2. El diferencial en una revisión de 2014: indicadores y escalas (P1047).
3. Atención primaria y depresión bipolar (P1048, 2020).
4. Cincuenta indicios de bipolaridad: bibliografía y experiencia (P1049, 2021).
5. Tres clases latentes: TB I, TB II y unipolar (P1050, 2021).
6. TB II frente a TDM en 3.246 pacientes de Cagliari (P1051, 2023).
7. Ocho estudios de neuroimagen que comparan las dos depresiones (P1052, 2013).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages110 import _note  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Ramsley 2007
def ramsley07(n, part):
    _sync()
    it = _lamina(
        n, part, 'Pistas, regla de tres y cribado en atención primaria (2007)', 'DIFERENCIAL · PRÁCTICA',
        'E · P1046 (revisión práctica para enfermería de atención primaria, 2007); E · P1375 (BSDS en jóvenes, 2025) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_old(43), pg_new('hirsch14')),
        'Entre una quinta y una cuarta parte de los deprimidos de atención primaria tendrían un TB; las pistas biográficas y dos '
        'cuestionarios breves ayudan a no pasarlo por alto.',
        'Lo que propone la revisión (P1046)',
        [('Magnitud', 'Entre el 21 y el 26 % de quienes consultan por depresión en atención primaria tendrían un TB (Hirschfeld, '
                      '2006). La revisión parte del aviso de la FDA de 2004 sobre el viraje con antidepresivos.'),
         ('Pistas', 'Antecedente familiar, primer episodio depresivo antes de los 20 años, inicio agudo, psicosis, hipersomnia, '
                    'estacionalidad, síntomas (hipo)maníacos justo antes o después del episodio, posparto y consumo activo.'),
         ('Conducta', 'La «regla de tres» y el «signo rojo» de Akiskal (P777): tres matrimonios, tres antidepresivos fallidos o tres '
                      'empleos a la vez, y una vestimenta o unos objetos llamativos, impropios de un ánimo deprimido.'),
         ('Cribado', 'Propone usar juntos el MDQ (P19) y la BSDS (P21), autoaplicados y de dominio público; la BSDS describe en 19 '
                     'frases cambios de energía e impulso más que de ánimo.'),
         ('Estado', 'Parcial. Revisión narrativa sin búsqueda sistemática (E6); las cifras de sensibilidad proceden de los estudios '
                    'de validación que cita.', ESTADO['Parcial'])],
        'Rendimiento de los dos cuestionarios (fuentes de P1046)',
        [('Instrumento y muestra', 524), ('Sensibilidad', 800), ('Especificidad', 920), ('Año', 1040)],
        [['MDQ: ambulatorios psiquiátricos', '~70 %', '~90 %', '2000'],
         ['MDQ: población general', '~30 %', 'Algo mayor', '2003'],
         ['BSDS: TB I', '75 %', '85 %', '2005'],
         ['BSDS: TB II', '79 %', '85 %', '2005']],
        [dict(title='DIGFAST', pill='E · P1046', body=[
            'Mnemotecnia de la manía: distraibilidad, insomnio, grandiosidad, fuga de ideas, actividad aumentada, habla acelerada '
            'e imprudencia. El paciente suele vivir la hipomanía como su yo verdadero, no como enfermedad.']),
         dict(title='TIES', pill='E · P1046', body=[
            'Al pautar un antidepresivo, avisar de que consulte si aparecen pensamientos inusuales, irritabilidad marcada, exceso '
            'de energía o problemas graves de sueño. Una respuesta demasiado buena o rápida también es una pista.']),
         dict(title='Lectura', pill='I', body=[
            'La sensibilidad del MDQ cae a un tercio fuera de las consultas psiquiátricas; la BSDS se diseñó para el TB II. La '
            'información de familiares capta mejor la hipomanía que el propio paciente.'])],
        'ramsley07')
    _extra(it, 405, 'Sensibilidad y especificidad, % (validaciones citadas por P1046)',
           [('MDQ, ambulatorios: sensibilidad', 70.0, '~70'), ('MDQ, ambulatorios: especificidad', 90.0, '~90'),
            ('MDQ, población: sensibilidad', 30.0, '~30'), ('BSDS, TB I: sensibilidad', 75.0, '75'),
            ('BSDS, TB II: sensibilidad', 79.0, '79'), ('BSDS: especificidad', 85.0, '85')],
           100.0, 330, TEAL,
           'BSDS: 73 bipolares y 20 unipolares, punto de corte 13 sobre 25. MDQ en población: 695 adultos con SCID abreviada.',
           'ramsley07', pitch=14.5)
    return it


# ================================================================== Hirschfeld 2014
def hirsch14(n, part):
    _sync()
    it = _lamina(
        n, part, 'El diferencial en una revisión de 2014: indicadores y escalas', 'DIFERENCIAL · PRÁCTICA',
        'E · P1047 (revisión narrativa de Hirschfeld, 2014, con apoyo editorial de la industria) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('scales'), pg_new('rolin20')),
        'El TDM es tres veces y media más prevalente que el espectro bipolar y su episodio depresivo es casi igual: sin cribado, '
        'muchos bipolares se diagnostican como unipolares.',
        'Lo que reúne la revisión (P1047)',
        [('Peso de la depresión', 'En 146 TB I seguidos 13 años, los pacientes estuvieron sintomáticos casi la mitad del tiempo, '
                                  'deprimidos casi el 40 % y (hipo)maníacos menos del 10 %; en el TB II, la depresión pesó más.'),
         ('Bipolares ocultos', 'De 85.358 adultos de EE. UU., casi el 4 % dio positivo en el MDQ, y casi un tercio de ellos tenía un '
                               'diagnóstico de depresión unipolar; en una consulta de medicina de familia, el 21 % de los tratados '
                               'por depresión.'),
         ('Antidepresivos', 'Como coadyuvantes, eficacia modesta como mucho, salvo la combinación de olanzapina y fluoxetina; en '
                            'STEP-BD, paroxetina y bupropión no superaron al placebo. Con los ISRS, el viraje a corto plazo no '
                            'aumentó.'),
         ('Clínica', 'Más reactividad del ánimo, síntomas (hipo)maníacos intradepresivos, hipersomnia, aumento de apetito y peso, '
                     'psicosis y deterioro cognitivo; en la unipolar, insomnio, tristeza, quejas somáticas y ansiedad.'),
         ('Estado', 'Parcial. Revisión sin búsqueda sistemática; Teva originó la idea y Sunovion financió la publicación. Las '
                    'diferencias son de grupo (E6).', ESTADO['Parcial'])],
        'Prevalencia en la vida (P1047, tabla 1; NCS-R)',
        [('Trastorno', 524), ('Prevalencia', 800), ('Fuente', 920), ('Año', 1040)],
        [['Trastorno bipolar I', '1,0 %', 'Merikangas', '2007'],
         ['Trastorno bipolar II', '1,1 %', 'Merikangas', '2007'],
         ['Bipolar subumbral', '2,4 %', 'Merikangas', '2007'],
         ['Depresión mayor', '16,2 %', 'Kessler', '2003']],
        [dict(title='Diez indicadores', pill='E · P1047', body=[
            'Tomados de Goodwin y Jamison: antecedente familiar, inicio precoz (22 frente a 26 años), estacionalidad, muchos '
            'episodios, ingresos, estados mixtos, reactividad, resistencia, viraje con antidepresivos e intento de suicidio.']),
         dict(title='Escalas de depresión', pill='E · P1047', body=[
            'PHQ-9, BDI-II, IDS y QIDS, HAM-D y MADRS miden la gravedad depresiva, pero ninguna distingue la polaridad; el PHQ-9 '
            'tiene una sensibilidad y una especificidad del 88 % para el episodio, no para el tipo.']),
         dict(title='Lectura', pill='I', body=[
            'El autor concluye que los ISRS en el TB «no son especialmente eficaces, pero quizá no tan peligrosos» como se creyó; '
            'esa tesis se contrasta en el cap. 8 con los ensayos y metaanálisis posteriores.'])],
        'hirsch14')
    _extra(it, 405, 'Cribado de bipolaridad: sensibilidad y especificidad, % (P1047, tabla 3)',
           [('MDQ: sensibilidad', 73.0, '73'), ('MDQ: especificidad', 90.0, '90'),
            ('HCL-32: sensibilidad', 80.0, '80'), ('HCL-32: especificidad', 51.0, '51'),
            ('PHQ-9 (solo episodio): sensibilidad', 88.0, '88'), ('PHQ-9 (solo episodio): especificidad', 88.0, '88')],
           100.0, 330, NAVY,
           'MDQ: 7 o más de 13 síntomas, agrupados y con problema moderado o grave (P19). HCL-32: 14 o más de 32 (P20).',
           'hirsch14', pitch=14.5)
    return it


# ================================================================== Rolin, Whelan y Montano 2020
def rolin20(n, part):
    _sync()
    it = _lamina(
        n, part, 'Atención primaria y depresión bipolar (2020)', 'DIFERENCIAL · PRÁCTICA',
        'E · P1048 (revisión narrativa para atención primaria, patrocinada por un laboratorio, 2020) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('hirsch14'), pg_new('ozcan21')),
        'La revisión propone tratar el TDM como diagnóstico de exclusión: descartar antes el TB con la historia, el cribado y, a '
        'ser posible, un familiar.',
        'Lo que reúne la revisión (P1048)',
        [('Atención primaria', 'Hasta el 64 % de las consultas por depresión ocurren en atención primaria, y casi el 40 % de los '
                               'bipolares se trata solo allí; al menos la mitad debuta con un episodio depresivo.'),
         ('Error diagnóstico', 'El 60 % de los bipolares recibe primero un diagnóstico de TDM y solo el 20 % se identifica en el '
                               'primer año; el retraso medio citado es de 10 años.'),
         ('Cribado fallido', 'De los cribados positivos de Frye (2005), el 18 % tenía un diagnóstico previo de TB, el 42 % otro y '
                             'el 41 % ninguno; fallaron el 53 % de los psiquiatras y el 78 % de los médicos de atención primaria.'),
         ('Sospechar', 'Ansiedad, consumo, síntomas posparto, obesidad o trastorno alimentario, depresión estacional, TDAH, '
                       'trastorno límite y temperamento ciclotímico; rasgos mixtos en el 25 al 35 % de los episodios depresivos.'),
         ('Estado', 'Parcial. Revisión narrativa financiada por Allergan, con autores vinculados a la industria; recoge cifras de '
                    'segunda mano (E6).', ESTADO['Parcial'])],
        'Fármacos prescritos para el TB en EE. UU. (P1048; IQVIA, 2018)',
        [('Grupo', 524), ('Proporción', 800), ('Valoración de los autores', 920)],
        [['Antidepresivos', '47 %', 'Ineficaces en el TB'],
         ['Estabilizadores', '31 %', 'Litio y anticonvulsivos'],
         ['Antagonistas o agonistas parciales D2', '22 %', 'Cuatro aprobados'],
         ['Sin tratamiento aprobado', 'Estados mixtos', 'Individualizar']],
        [dict(title='Aprobados en 2020', pill='E · P1048', body=[
            'Para la depresión bipolar I, la FDA había aprobado cariprazina (2019), olanzapina con fluoxetina, lurasidona y '
            'quetiapina; solo cariprazina y quetiapina tratan también la manía.']),
         dict(title='Comorbilidad', pill='E · P1048', body=[
            'El TDAH aparece en el 10 al 21 % de los bipolares y el TB en el 5 al 47 % de los TDAH. La AHA considera el TB '
            'adolescente un factor de riesgo independiente de enfermedad cardiovascular precoz.']),
         dict(title='Lectura', pill='I', body=[
            'La revisión resume bien el problema práctico, pero el patrocinio orienta el apartado terapéutico; las cifras de '
            'error diagnóstico son las clásicas de la encuesta de 2000 y de Frye 2005.'])],
        'rolin20')
    _extra(it, 405, 'Infradiagnóstico en las fuentes citadas por P1048, %',
           [('Bipolares tomados primero por TDM', 60.0, '60'), ('Identificados en el primer año', 20.0, '20'),
            ('Cribado positivo con diagnóstico de TB', 18.0, '18'), ('Fallo de los psiquiatras', 53.0, '53'),
            ('Fallo en atención primaria', 78.0, '78'), ('Bipolares tratados solo en primaria', 40.0, '~40')],
           100.0, 330, PURPLE,
           'Hirschfeld 2003 para las dos primeras cifras; Frye 2005 para el cribado; Kilbourne 2012 para la atención primaria.',
           'rolin20', pitch=14.5)
    return it


# ================================================================== Ozcan y Takim 2021
def ozcan21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cincuenta indicios de bipolaridad: bibliografía y experiencia (2021)', 'DIFERENCIAL · PRÁCTICA',
        'E · P1049 (carta al editor con una tabla de 50 rasgos, hospital de referencia del este de Turquía, 2021) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('bowden05'), pg_new('take13')),
        'Una lista de 50 rasgos a favor de la bipolaridad en la depresión, 31 con cita bibliográfica y 19 con aportaciones de la '
        'experiencia clínica de los autores.',
        'Cómo se hizo la lista (P1049)',
        [('Fuentes', 'Más de 100 artículos en inglés y turco y la experiencia de un hospital público de referencia, donde un '
                     'psiquiatra ve entre 20 y 80 pacientes al día; los aportes propios van marcados como opinión de experto.'),
         ('Curso', 'Inicio antes de los 25 años, comienzo y final bruscos en pocos días, depresiones breves al principio y crónicas '
                   'después, muchas fases e ingresos, estacionalidad otoñal o invernal y cronotipo vespertino.'),
         ('Episodio', 'Enlentecimiento, rasgos atípicos, catatonía en jóvenes, psicosis antes de los 30 años o en los tres meses '
                      'del posparto, hipersomnia e hiperfagia, y entumecimiento y anhedonia más que tristeza o culpa.'),
         ('Fármacos', 'Irritabilidad o viraje con antidepresivos, respuesta en menos de 4 semanas, resistencia, pérdida rápida de '
                      'la eficacia al menos tres veces, empeoramiento y buena respuesta a estabilizadores o antipsicóticos.'),
         ('Estado', 'Parcial. Lista narrativa sin ponderar; varias citas son páginas web divulgativas y 8 rasgos descansan solo en '
                    'la experiencia de los autores (E6).', ESTADO['Parcial'])],
        'Rasgos propuestos solo por la experiencia de los autores (P1049)',
        [('Rasgo', 524), ('Ámbito', 800), ('Nº', 1040)],
        [['No parecer deprimido en la entrevista', 'Exploración', '19'],
         ['Síntomas físicos atípicos en jóvenes', 'Somático', '23'],
         ['Gravedad parecida de día y de noche', 'Curso diario', '34'],
         ['Menos sueños y pesadillas', 'Sueño', '43']],
        [dict(title='Sociodemografía', pill='E · P1049', body=[
            'Medio urbano, soltería o divorcios, problemas legales, relaciones e historial laboral inestables, e ingresos y '
            'estudios menores que los de la población pero mayores que los de los unipolares.']),
         dict(title='Comorbilidad', pill='E · P1049', body=[
            'TOC, TDAH, ansiedad, consumo y TEA; migraña, obesidad, hipertensión, diabetes y tiroides; irregularidad menstrual y '
            'síndrome premenstrual; irritabilidad infantil y mal control de impulsos.']),
         dict(title='Lectura', pill='I', body=[
            'Es una lista de comprobación, no una escala validada; su valor está en reunir rasgos dispersos. Los rasgos de '
            'experiencia son hipótesis para contrastar, no criterios diagnósticos.'])],
        'ozcan21')
    _extra(it, 405, 'Base de los 50 rasgos de la tabla (P1049)',
           [('Solo con cita bibliográfica', 31.0, '31'), ('Cita más matiz de experto', 11.0, '11'),
            ('Solo opinión de experto', 8.0, '8')],
           35.0, 330, RED,
           'Recuento del atlas sobre la tabla 1, según la marca de opinión de experto que ponen los autores en cada rasgo.',
           'ozcan21', pitch=14.5)
    return it


# ================================================================== Parker et al. 2021
def parker21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tres clases latentes: TB I, TB II y unipolar (2021)', 'DIFERENCIAL · CATEGORÍAS',
        'E · P1050 (análisis de clases latentes y de mezcla, 69 TB I, 96 TB II y 29 unipolares, grupo AREDOC, 2021) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('aredoc'), pg_new('bp1bp2')),
        'Los síntomas (hipo)maníacos se agruparon en tres clases y su suma dibujó una distribución trimodal: un argumento a favor '
        'de categorías y no de un continuo.',
        'Diseño y resultados (P1050)',
        [('Muestra', 'Bipolares reclutados por clínicos del grupo AREDOC en varios países; unipolares de una consulta de Sídney, '
                     'sin rasgos hipomaníacos en la vida. Edad media de 43,2 frente a 45,5 años; la mitad, mujeres.'),
         ('Método', 'Una lista de 96 síntomas (hipo)maníacos; los unipolares la puntuaron para sus periodos de «muy feliz». Se '
                    'analizaron 15 síntomas (modelo A) y 30 síntomas (modelo B).'),
         ('Modelo A', 'Tres clases (entropía 0,96): la primera reunió el 72,5 % de los TB I, la segunda el 58,3 % de los TB II y la '
                      'tercera el 79,3 % de los unipolares; la mezcla de puntuaciones fue trimodal.'),
         ('Modelo B', 'De nuevo tres clases (entropía 0,94); la tercera reunió el 86,2 % de los unipolares. Frente a ella, la clase '
                      'TB II afirmó todos los síntomas mucho más, con OR de 3,0 a 34,2.'),
         ('Estado', 'Parcial. Primer hallazgo trimodal en una muestra mixta, pero con pocos unipolares de una sola consulta, sin '
                    'registrar el ánimo actual (E4).', ESTADO['Parcial'])],
        'Probabilidad de cada síntoma por clase (P1050, tabla 1)',
        [('Síntoma', 524), ('TB I', 800), ('TB II', 920), ('Unipolar', 1040)],
        [['Delirios', '0,80', '0,19', '0,00'],
         ['Juicio alterado', '0,97', '0,77', '0,13'],
         ['Sin atenerse a la etiqueta', '0,88', '0,38', '0,02'],
         ['No cansado pese a dormir menos', '0,96', '0,74', '0,36']],
        [dict(title='Falsos positivos', pill='E · P1050', body=[
            'En sus momentos felices, los unipolares también afirman creatividad, actividad dirigida, menos sueño sin cansancio, '
            'más libido, claridad mental e irritación; esos ítems discriminan poco.']),
         dict(title='Mejores discriminadores', pill='E · P1050', body=[
            'Frente a la felicidad: desinhibición, ignorar la etiqueta y las reglas, juicio alterado, ver coincidencias, menos '
            'conciencia de las señales sociales, hablar alto, ira inusual y gasto excesivo.']),
         dict(title='Lectura', pill='I', body=[
            'La psicosis separa sobre todo el TB I; la frontera TB II y unipolar se apoya en síntomas de conducta. Los '
            'unipolares, además, tenían más edad al primer episodio depresivo y depresiones más largas.'])],
        'parker21')
    _extra(it, 405, 'Diagnóstico clínico recogido por su clase latente, % (P1050)',
           [('Modelo A: TB I en su clase', 72.5, '72,5'), ('Modelo A: TB II en su clase', 58.3, '58,3'),
            ('Modelo A: unipolares en su clase', 79.3, '79,3'), ('Modelo B: TB I en su clase', 52.2, '52,2'),
            ('Modelo B: TB II en su clase', 59.4, '59,4'), ('Modelo B: unipolares en su clase', 86.2, '86,2')],
           100.0, 330, PURPLE,
           'Entre ambos modelos cambiaron de clase 24 pacientes, casi todos entre las dos clases bipolares (17 de TB I a TB II).',
           'parker21', pitch=14.5)
    return it


# ================================================================== Miola et al. 2023
def miola23(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB II frente a TDM en 3.246 pacientes de Cagliari (2023)', 'DIFERENCIAL · POLARIDAD',
        'E · P1051 (706 TB II y 2.540 TDM DSM-5-TR, seguidos 4 años por el mismo experto, Centro Lucio Bini, 2023) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('leonp15'), pg_new('bp1bp2')),
        'El TB II se separó del TDM por el viraje con antidepresivos, la ciclación rápida, un primer episodio no depresivo, el '
        'suicidio y el consumo; el TDM, por más tiempo deprimido.',
        'Diseño y resultados (P1051)',
        [('Muestra', 'Pacientes adultos consecutivos de una clínica especializada, evaluados una y otra vez con entrevistas '
                     'semiestructuradas en uso desde 1977; el 56,3 % de los TB II había tenido antes un diagnóstico de TDM.'),
         ('Curso', 'Inicio a los 30,2 frente a 35,8 años, 1,81 frente a 1,06 episodios al año y depresiones más cortas (5,6 frente a '
                   '6,6 meses); el TB II pasó deprimido el 50,9 % del tiempo y el TDM, el 66,7 %.'),
         ('Suicidio', 'Intentos en el 20,4 frente al 5,84 % y actos violentos en el 9,64 frente al 5,29 %; en el TDM fue más '
                      'frecuente la ideación sin actos (76,3 frente a 63,1 %).'),
         ('HDRS', 'En la regresión, el TB II puntuó más en suicidio, paranoidismo, anhedonia, culpa y variación circadiana; el TDM, '
                  'en ansiedad somática, ánimo deprimido, conciencia, hipocondría, agitación e insomnio medio.'),
         ('Estado', 'Apoyada. Muestra grande y seguida con el mismo método, aunque de un solo centro y un solo evaluador, con '
                    'comparaciones bivariadas múltiples (p < 0,01) (E4).', ESTADO['Apoyada'])],
        'Las mayores diferencias (P1051, tabla 2)',
        [('Rasgo', 524), ('TB II', 800), ('TDM', 920), ('RR', 1040)],
        [['Viraje hipomaníaco con antidepresivo', '45,5 %', '1,26 %', '36,1'],
         ['Ciclación rápida o continua', '21,2 %', '1,07 %', '19,8'],
         ['Primer episodio hipomaníaco, mixto o de pánico', '17,5 %', '1,25 %', '14,0'],
         ['Intento de suicidio', '20,4 %', '5,84 %', '3,49']],
        [dict(title='Consumo', pill='E · P1051', body=[
            'Abuso de cualquier sustancia en el 45,5 frente al 15,5 %, de drogas en el 14,9 frente al 3,3 % y tabaquismo en el '
            '61,2 frente al 40,6 %. La enfermedad posparto fue del 47,1 frente al 30,4 %.']),
         dict(title='Tratamiento recibido', pill='E · P1051', body=[
            'Litio en el 50,4 frente al 15,7 % y anticonvulsivos en el 55,5 frente al 12,0 %; antidepresivos en el 30,9 frente al '
            '42,7 % y benzodiacepinas en el 16,6 frente al 25,1 %.']),
         dict(title='Lectura', pill='I', body=[
            'El TB II solo estuvo hipomaníaco el 6,5 % del tiempo y siguió más a menudo el curso depresión-hipomanía-intervalo '
            '(37,8 %) que el inverso (21,2 %). Estacionalidad, ingresos y GAF no difirieron.'])],
        'miola23')
    _extra(it, 405, 'Curso y sustancias, % de cada grupo (P1051, tablas 2 y 4)',
           [('Primer episodio depresivo: TB II', 65.4, '65,4'), ('Primer episodio depresivo: TDM', 90.6, '90,6'),
            ('Tiempo deprimido: TB II', 50.9, '50,9'), ('Tiempo deprimido: TDM', 66.7, '66,7'),
            ('Abuso de sustancias: TB II', 45.5, '45,5'), ('Abuso de sustancias: TDM', 15.5, '15,5')],
           100.0, 330, RED,
           'Intervalo entre los dos primeros episodios: 2,97 frente a 5,92 años. MDQ al ingreso: 9,53 frente a 5,89 puntos.',
           'miola23', pitch=14.5)
    return it


# ================================================================== de Almeida y Phillips 2013
def almeida13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Neuroimagen de las dos depresiones: ocho estudios (2013)', 'NEUROIMAGEN · POLARIDAD',
        'E · P1052 (revisión de los estudios de RM que comparan directamente TB y TDM en episodio depresivo, 2000–2012) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('neuroman'), pg_new('miola23')),
        'Solo ocho estudios, pequeños, compararon de forma directa las dos depresiones: más lesión de sustancia blanca y menos '
        'habénula en el TB, y circuitos de regulación distintos.',
        'Lo que reúne la revisión (P1052)',
        [('Búsqueda', 'MEDLINE, EMBASE y PsycINFO, de enero de 2000 a febrero de 2012: ocho estudios de RM, cuatro estructurales y '
                      'cuatro funcionales, casi todos en adultos con TB I, con grupos de 10 a 37 pacientes.'),
         ('Sustancia blanca', 'Más hiperintensidades profundas en el TB (13 frente a 11 pacientes) y menor anisotropía fraccional '
                              'bilateral en el TB, frente a una alteración solo izquierda en el TDM (15 frente a 16).'),
         ('Habénula', 'Menor volumen de la habénula en 22 bipolares sin medicar, no en los medicados ni en el TDM; la habénula '
                      'frena la dopamina mesencefálica cuando falta la recompensa esperada.'),
         ('Funcional', 'En el TB, más amígdala izquierda ante caras tristes leves y menos conexión ascendente amígdala-prefrontal '
                       'ante caras alegres; en el TDM, más reclutamiento prefrontal y cingulado de control atencional.'),
         ('Estado', 'Parcial. Hallazgos preliminares de estudios pequeños, con medicación heterogénea y grupos mal emparejados; los autores lo '
                    'presentan como una llamada a investigar (E6).', ESTADO['Parcial'])],
        'Los cuatro estudios estructurales (P1052, tabla 1)',
        [('Estudio', 524), ('Muestra', 800), ('Hallazgo en el TB', 920)],
        [['Silverstone 2003', '13 TB I, 11 TDM', 'Más hiperintensidades'],
         ['Versace 2010 (DTI)', '15 TB I, 16 TDM', 'FA bilateral menor'],
         ['Savitz 2011', '37 TB, 28 TDM', 'Habénula menor'],
         ['MacMaster 2008', '10 y 10 adolescentes', 'Sin diferencia']],
        [dict(title='Por qué es difícil', pill='E · P1052', body=[
            'En el NIMH, los síntomas (hipo)maníacos ocuparon el 9 % del tiempo en el TB I y el 1 % en el TB II, y hay síntomas '
            'hipomaníacos subumbral en el 30 al 55 % de los episodios depresivos.']),
         dict(title='Espectro', pill='E · P1052', body=[
            'En la cohorte EDSP, seguida 10 años, el 41,4 % de los diagnosticados de TDM tenía síntomas hipomaníacos; los autores '
            'proponen enfoques dimensionales, como RDoC, y estudios de alto riesgo.']),
         dict(title='Lectura', pill='I', body=[
            'Las hiperintensidades, seis veces más frecuentes en el TB que en sanos, pueden reflejar su comorbilidad vascular y '
            'metabólica, el consumo o las manías, y no un marcador propio de polaridad.'])],
        'almeida13')
    _extra(it, 405, 'Tamaño de los grupos de TB deprimidos en los ocho estudios (P1052)',
           [('Silverstone 2003', 13.0, '13'), ('Versace 2010', 15.0, '15'), ('Savitz 2011 (sin medicar)', 22.0, '22'),
            ('Taylor Tavares 2008', 12.0, '12'), ('Almeida 2009 y 2010', 15.0, '15'), ('Bertocci 2011 (mujeres)', 18.0, '18')],
           25.0, 330, NAVY,
           'MacMaster 2008 estudió 10 adolescentes bipolares; Almeida 2009 y 2010 compartían muestra. Ningún grupo pasó de 22.',
           'almeida13', pitch=14.5)
    return it


for _f in (ramsley07, hirsch14, rolin20, ozcan21, parker21, miola23, almeida13):
    _f.nofix = True

PLACE = [('5', 'leonp15', ramsley07), ('5', 'ramsley07', hirsch14), ('5', 'hirsch14', rolin20), ('5', 'rolin20', ozcan21),
         ('5', 'ozcan21', parker21), ('5', 'parker21', miola23), ('10', 'neuroman', almeida13)]
