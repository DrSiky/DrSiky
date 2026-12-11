"""Atlas v4.66 · curso de las fases y polaridad dominante, lote 5: edad de inicio (P1119–P1124).

Seis láminas con la ficha común (pages48), en el cap. 6 tras la edad de inicio y la duración de la hipomanía: distribución
trimodal en una revisión sistemática (P1119, 2021), validez de los subgrupos por edad de inicio (P1120, 2005), metaanálisis
de los correlatos del inicio precoz (P1121, 2016), inicio retrospectivo y curso prospectivo en STEP-BD (P1122, 2009),
subgrupo no familiar con primer ingreso a partir de los 50 años (P1123, 2003) y temperamento y respuesta al litio según la
edad de inicio (P1124, 2003).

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


# ================================================================== Bolton 2021
def bolt21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Edad de inicio trimodal: revisión sistemática de 21 estudios (2021)', 'CURSO · EDAD DE INICIO I',
        'E · P1119 (revisión sistemática de análisis de mezclas, 22.981 TB, Bipolar Disorders, 2021) | H · propuesta de los '
        'autores | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('ageonset'), pg_new('kalm21')),
        'Dos de cada tres estudios hallaron tres subgrupos, con el más frecuente en torno a los 17 años; los autores proponen '
        'leerlos como etapas de la vida y no como inicio «precoz» o «tardío».',
        'Diseño y resultados (P1119)',
        [('Búsqueda', '9.454 publicaciones cribadas en nueve bases; se incluyeron solo los 21 estudios que definían los '
                      'subgrupos a partir de los datos (sobre todo análisis de mezclas), no con cortes fijados de antemano.'),
         ('Trimodal', '14 estudios (13.626 TB): inicio precoz a los 17,3 años (45 %), intermedio a los 26,0 (35 %) y tardío a '
                      'los 41,9 (20 %). La exclusión de las muestras solapadas no cambió el resultado.'),
         ('Bimodal', '5 estudios, de muestras más pequeñas (1.422 TB): precoz a los 22,5 años (63 %) y tardío a los 40,8 (37 %), '
                     'con dispersiones mucho mayores que en el modelo de tres grupos.'),
         ('Cohorte', 'En los 2 estudios de cohorte de nacimiento (7.933 TB I), el modelo trimodal ganó con toda la muestra y el '
                     'bimodal al separar por cohortes, lo que puede truncar los datos.'),
         ('Estado', 'Apoyada la existencia de subgrupos, con un 97 % de TB I, edades de inicio retrospectivas y probable '
                    'infrarrepresentación del inicio tardío (E2).', ESTADO['Apoyada'])],
        'Subgrupos por modelo (P1119, tablas 1–3 y figuras 2–3)',
        [('Modelo', 524), ('Medias, años (DE)', 740), ('Reparto', 1010)],
        [['Trimodal, 14 estudios', '17,3 (1,2) · 26,0 (1,7) · 41,9 (6,2)', '45 · 35 · 20 %'],
         ['Bimodal, 5 estudios', '22,5 (7,3) · 40,8 (16,9)', '63 · 37 %'],
         ['Cohortes, 2 estudios', '18,7 (1,5) · 25,5 (1,5) · 29,4 (2,2)', '48,5 · 12 · 39,5 %'],
         ['Solo TB I, 14 estudios', '9 trimodales, 3 bimodales, 2 cohortes', '97 % de la muestra'],
         ['Con TB II, 5 estudios', '3 trimodales y 2 bimodales', '3 % de la muestra'],
         ['Europa y Norteamérica', '8 y 3 trimodales; 2 y 3 bimodales', '11 y 6 estudios']],
        [dict(title='Primera etapa de la vida', pill='H · P1119', body=[
            'La mayoría empieza entre los 14 y los 21 años; proponen reservar «inicio precoz» para el anterior a los 14, que '
            'sería raro, y definir el inicio como el primer episodio que cumple criterios.']),
         dict(title='Inicio tardío', pill='E · P1119', body=[
            'Solo un 20 % empezó después de los 40. La edad media de entrada fue de 43,2 años y el TB de la vejez puede '
            'confundirse con otros trastornos, así que el subgrupo tardío está probablemente infradeclarado.']),
         dict(title='Lectura', pill='I', body=[
            'Las tres modas coinciden con las de Bellivier (p. %d). STEP-BD (p. %d) quedó fuera por usar cortes fijos de 13 y '
            '18 años.' % (pg_new('ageonset'), pg_new('perl09'))])],
        'bolt21')
    _extra(it, 401, 'Media de cada subgrupo, años (P1119)',
           [('Trimodal, precoz', 17.3, '17,3'), ('Trimodal, intermedio', 26.0, '26,0'),
            ('Trimodal, tardío', 41.9, '41,9'), ('Bimodal, precoz', 22.5, '22,5'),
            ('Bimodal, tardío', 40.8, '40,8')],
           50.0, 330, TEAL,
           'Medias de las medias de cada estudio; el modelo bimodal tuvo DE de 7 y 17 años frente a 1–6 en el trimodal.',
           'bolt21', pitch=14.5)
    return it


# ================================================================== Leboyer 2005
def lebo05(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tres subgrupos por edad de inicio y su validez clínica: revisión (2005)', 'CURSO · EDAD DE INICIO II',
        'E · P1120 (revisión del grupo de Créteil con los criterios de validez de Kendell, Bipolar Disorders, 2005) | H · '
        'opinión de expertos | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('ageonset'), pg_new('kidmania')),
        'La edad de inicio superó casi todas las pruebas de validez de un subgrupo clínico; el inicio precoz se asocia a más '
        'carga familiar, conducta suicida, psicosis y comorbilidad.',
        'Contenido de la revisión (P1120)',
        [('Mezcla', 'Picos en 17, 27 y 46 años en una muestra epidemiológica, replicados con las mismas medias en 368 TB I '
                    'independientes; ahí el reparto estimado fue del 28, 50 y 22 %.'),
         ('Familia', 'Los hermanos bipolares tienden a caer en el mismo subgrupo (p 0,0001) y su edad de inicio se correlaciona '
                     '(r 0,42). Los familiares del inicio precoz tienen de 1,1 a 3,9 veces más trastorno afectivo.'),
         ('Clínica', 'El subgrupo precoz reúne historia familiar afectiva, conducta suicida, psicosis y ansiedad, sin diferir en '
                     'sexo ni en la proporción de TB I y TB II.'),
         ('Cohorte', 'En su muestra, el reparto de los tres subgrupos fue igual en los nacidos antes de 1930 y entre 1930 y 1949 '
                     '(p 0,37); el efecto de la edad de inicio no se explicaría por la cohorte.'),
         ('Estado', 'Marco. Revisión narrativa de autores que proponen el modelo, con estudios moleculares iniciales y sin '
                    'replicar; útil para ordenar la validez (E6).', ESTADO['Marco'])],
        'La edad de inicio frente a los criterios de Kendell (P1120)',
        [('Criterio', 524), ('Hallazgo', 740), ('Fuente citada', 1010)],
        [['Distribución', 'Tres subgrupos por análisis de mezclas', 'Bellivier 2001–03'],
         ['Agregación familiar', 'Riesgo 1,1–3,9 veces en familiares', 'Strober 1992'],
         ['Inicio juvenil (<15)', 'TB en 18–29,4 % de familiares (5–7,4)', 'Strober y otros'],
         ['Hermanos', 'Edad de inicio correlacionada, r 0,42', 'Leboyer 1998'],
         ['Inicio en la infancia', 'Referido por el 20–40 % de adultos', 'Adultos con TB'],
         ['Comorbilidad juvenil', 'TDAH 60–90 %; disocial hasta 69 %', 'TB pediátrico'],
         ['Genes candidatos', 'APOE ε4, 5-HTTLPR corto; TH, tardío', 'Sin replicar']],
        [dict(title='Infancia', pill='E · P1120', body=[
            'El TB de inicio muy precoz se describe con irritabilidad grave, curso crónico más que episódico y comorbilidad '
            'compleja; el solapamiento con el TDAH complica el diagnóstico diferencial.']),
         dict(title='Opinión de los autores', pill='H · P1120', body=[
            'No hay umbrales exactos validados; los tres subgrupos deberían usarse para reducir la heterogeneidad genética, '
            'empezando por el inicio precoz, de mayor carga familiar.']),
         dict(title='Lectura', pill='I', body=[
            'Es el marco que la revisión sistemática de 2021 (p. %d) confirmó con más datos; el TB pediátrico está en la p. %d.'
            % (pg_new('bolt21'), pg_new('kidmania'))])],
        'lebo05')
    _extra(it, 401, 'Indicadores del inicio precoz, % (P1120)',
           [('Subgrupo precoz (368 TB I)', 28.0, '28 %'), ('Intermedio', 50.0, '50 %'), ('Tardío', 22.0, '22 %'),
            ('Familiares con TB, inicio <15', 29.4, 'hasta 29,4 %'), ('Familiares con TB, tardío', 7.4, 'hasta 7,4 %'),
            ('TDAH en TB pediátrico', 90.0, '60–90 %')],
           100.0, 330, NAVY,
           'Cifras citadas en la revisión; los repartos proceden de la réplica de Bellivier (2003) y los demás de estudios '
           'previos.',
           'lebo05', pitch=14.5)
    return it


# ================================================================== Joslyn 2016
def josl16(n, part):
    _sync()
    it = _lamina(
        n, part, 'Inicio precoz y gravedad: metaanálisis de 15 estudios y 7.370 TB (2016)', 'CURSO · EDAD DE INICIO III',
        'E · P1121 (metaanálisis de efectos aleatorios, Bipolar Disorders, 2016) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('ageonset'), pg_new('sudbp')),
        'Empezar antes de los 18–21 años se asoció a más intentos de suicidio, sustancias, ansiedad, depresión más grave y '
        'más retraso del tratamiento, pero no a más psicosis ni mixtos.',
        'Diseño y resultados (P1121)',
        [('Estudios', '15 estudios con diagnóstico estructurado de TB I, II o no especificado (N = 7.370; 57 % mujeres); diez '
                      'retrospectivos y cinco prospectivos, con seguimiento mediano de dos años.'),
         ('Definición', 'Inicio precoz a los 18 años o antes, ampliado a 20–21 cuando los grupos originales lo exigían; los '
                        'grupos de menos de 13 y de 13 a 18 se sumaron. Edad media de inicio, 22,8 años.'),
         ('Asociados', 'Intento de suicidio (OR 1,68), abuso de sustancias (1,80), ansiedad (1,72), depresión más grave '
                       '(g 0,42) y retraso del tratamiento (g 0,39).'),
         ('Sin relación', 'Psicosis (8 estudios), ciclación rápida (5), episodios mixtos DSM-IV (3) y gravedad de la manía no '
                          'difirieron en el análisis principal.'),
         ('Estado', 'Apoyada para suicidio, sustancias y ansiedad, robustas en el análisis de sensibilidad; heterogeneidad alta '
                    'y pocos estudios en las demás (E2).', ESTADO['Apoyada'])],
        'Odds ratio del inicio precoz (P1121, figuras 2–5 y sensibilidad)',
        [('Variable', 524), ('Principal, IC 95 %', 790), ('Solo multivariantes', 1020)],
        [['Intento de suicidio (6)', '1,68 (1,29–2,18)', '1,60 (1,20–2,14)'],
         ['Abuso de sustancias (10)', '1,80 (1,39–2,35)', '2,03 (1,51–2,72)'],
         ['Abuso de alcohol (9)', '1,35 (1,04–1,76)', 'No robusto'],
         ['Ansiedad comórbida (10)', '1,72 (1,34–2,19)', '1,64 (1,23–2,19)'],
         ['Trastorno de personalidad (4)', '2,34 (1,85–2,95)', '2,38 (1,88–3,01)'],
         ['Ciclación rápida (5)', 'ns', '2,27 (1,49–3,47)'],
         ['Psicosis (8)', 'ns', '—']],
        [dict(title='Gravedad y retraso', pill='E · P1121', body=[
            'Depresión más grave en tres estudios (g 0,42; I² 87 %) y más años hasta el tratamiento en otros tres (g 0,39); '
            'la gravedad de la manía no difirió.']),
         dict(title='Confusión', pill='E · P1121', body=[
            'La duración de la enfermedad, y en especial la no tratada, puede explicar parte de la asociación con el suicidio '
            'y la comorbilidad; por eso repitieron el análisis solo con estudios multivariantes.']),
         dict(title='Lectura', pill='I', body=[
            'Lo que más se asocia al inicio precoz (ansiedad, sustancias, suicidio) es tratable; la psicosis no lo marca. La '
            'comorbilidad con sustancias está en la p. %d.' % pg_new('sudbp')])],
        'josl16')
    _extra(it, 401, 'Odds ratio del inicio precoz (P1121)',
           [('Trastorno de personalidad', 2.34, '2,34'), ('Abuso de sustancias', 1.80, '1,80'),
            ('Ansiedad comórbida', 1.72, '1,72'), ('Intento de suicidio', 1.68, '1,68'),
            ('Abuso de alcohol', 1.35, '1,35'), ('Ciclación rápida, sensibilidad', 2.27, '2,27')],
           3.0, 330, PURPLE,
           'Efectos aleatorios; personalidad y alcohol no fueron robustos frente al sesgo de publicación.',
           'josl16', pitch=14.5)
    return it


# ================================================================== Perlis 2009
def perl09(n, part):
    _sync()
    it = _lamina(
        n, part, 'Inicio en la infancia o la adolescencia y curso adulto: STEP-BD (2009)', 'CURSO · EDAD DE INICIO IV',
        'E · P1122 (3.658 TB I y II adultos, seguimiento naturalista de hasta dos años, Bipolar Disorders, 2009) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('bolt21'), pg_new('rapidcyc')),
        'Dos de cada tres adultos refirieron un inicio antes de los 18 años; ese inicio predijo recurrencias más tempranas, '
        'menos días eutímicos y peor funcionamiento.',
        'Diseño y resultados (P1122)',
        [('Muestra', '3.658 adultos ambulatorios con TB I o II de STEP-BD; edad de inicio retrospectiva, dada por el clínico: '
                     'antes de los 13 años en 1.068, de 13 a 18 en 1.403 y después de los 18 en 1.187.'),
         ('Basal', 'El inicio en la infancia se asoció a más mujeres, TB II, ciclación rápida, sustancias, ansiedad y TDAH; '
                   'el 76 % había empezado antes de los 21 años.'),
         ('Recurrencia', 'En 2.237 con remisión de 8 semanas, mediana de 308, 418 y 542 días hasta recaer; inicio a los 18 o '
                         'antes, HR 1,17 (1,03–1,38), sin riesgo adicional antes de los 13.'),
         ('Cronicidad', 'Días eutímicos el primer año: 42,0, 47,1 y 54,0 %, con diferencias entre los tres grupos que se '
                        'mantuvieron al ajustar por estado inicial, duración y tipo de TB.'),
         ('Estado', 'Apoyada (muestra muy amplia y ajustes), aunque la edad de inicio retrospectiva y la selección de casos '
                    'adultos pueden sesgarla (E4).', ESTADO['Apoyada'])],
        'Rasgos basales por edad de inicio, % (P1122, tabla 1)',
        [('Rasgo', 524), ('Antes de 13', 820), ('13–18', 920), ('Después de 18', 1020)],
        [['Mujeres', '61,1', '58,1', '52,4'],
         ['TB I', '68,4', '70,8', '74,0'],
         ['Ciclación rápida, último año', '59,6', '46,5', '32,1'],
         ['Intento de suicidio', '49,3', '39,0', '26,0'],
         ['Ansiedad actual', '47,4', '33,9', '25,2'],
         ['Trastorno por sustancias', '18,5', '17,0', '9,2'],
         ['TDAH actual', '17,1', '7,4', '4,1']],
        [dict(title='Polo de la recaída', pill='E · P1122', body=[
            'En los tres grupos, unas tres cuartas partes de las recurrencias fueron depresivas (72–74 %); las maníacas, del '
            '7 al 11 %, sin diferencias. Ajustar por las variables basales no cambió el riesgo.']),
         dict(title='Funcionamiento', pill='E · P1122', body=[
            'El inicio en la infancia partió con peor funcionamiento y calidad de vida; los tres grupos mejoraron al mismo '
            'ritmo en dos años, sin cerrar la distancia.']),
         dict(title='Lectura', pill='I', body=[
            'El inicio precoz añade cronicidad además de recurrencia; la ciclación rápida asociada está en la p. %d y la '
            'distribución de la edad de inicio, en la p. %d.' % (pg_new('rapidcyc'), pg_new('bolt21'))])],
        'perl09')
    _extra(it, 401, 'Días eutímicos y recurrencia (P1122)',
           [('Eutimia, inicio antes de 13', 42.0, '42,0 %'), ('Eutimia, inicio 13–18', 47.1, '47,1 %'),
            ('Eutimia, inicio después de 18', 54.0, '54,0 %'), ('Días a recaer, antes de 13', 30.8, '308 días'),
            ('Días a recaer, 13–18', 41.8, '418 días'), ('Días a recaer, después de 18', 54.2, '542 días')],
           70.0, 330, RED,
           'Porcentaje de días eutímicos el primer año; medianas de días hasta la recurrencia, en decenas para la escala.',
           'perl09', pitch=14.5)
    return it


# ================================================================== Moorhead y Young 2003
def moor03(n, part):
    _sync()
    it = _lamina(
        n, part, 'Un subgrupo no familiar con primer ingreso desde los 50 años (2003)', 'CURSO · EDAD DE INICIO V',
        'E · P1123 (registro de casos de Nottingham, 277 TB I, Journal of Affective Disorders, 2003) | H · interpretación '
        'de los autores | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('bolt21'), pg_new('agesex')),
        'Sin antecedentes familiares, el primer ingreso fue más tardío y se concentró a partir de los 50 años; los autores '
        'proponen un subgrupo etiológico distinto.',
        'Diseño y resultados (P1123)',
        [('Muestra', 'Todos los dados de alta con TB I en un distrito durante siete años (277; 124 varones y 153 mujeres), con '
                     'diagnóstico DSM-III-R confirmado; edad del primer ingreso como sustituto del inicio.'),
         ('Familia', 'Historia psiquiátrica familiar en 129 (familiares) y ausente en 148 (no familiares), recogida de las '
                     'historias clínicas.'),
         ('Edad', 'Primer ingreso a los 27 años de mediana en los familiares frente a 29 en los no familiares (p 0,029), y a '
                  'los 25 frente a 28 con un familiar de primer grado con TB I (p 0,04).'),
         ('Corte', 'El nodo de la distribución estaba en los 49 años; sin los mayores de esa edad, las medias (27,7 frente a '
                   '28,6) dejaron de diferir.'),
         ('Estado', 'Parcial. Edad de ingreso y no de inicio, historia familiar de las notas clínicas y una sola muestra '
                    'hospitalaria (E4).', ESTADO['Parcial'])],
        'Familiares frente a no familiares (P1123)',
        [('Medida', 524), ('Familiares', 820), ('No familiares', 1010)],
        [['Pacientes', '129', '148'],
         ['Mediana del primer ingreso', '27 años', '29 años (p 0,029)'],
         ['Primer ingreso a los 50 o más', '7 (5,4 %)', '23 (15,5 %)'],
         ['Prueba', 'χ² 7,30', 'p 0,007'],
         ['Sin los mayores de 49', '27,7 años', '28,6 años (ns)'],
         ['Familiar 1.er grado TB I / ninguno', '25 años', '28 años (p 0,04)'],
         ['Toda la muestra', 'mediana 28,0', 'media 31,7']],
        [dict(title='Cortes previos', pill='E · P1123', body=[
            'Los estudios anteriores fijaron el inicio tardío entre los 25 y los 70 años según el autor; aquí el corte se tomó '
            'de la propia distribución.']),
         dict(title='Propuesta', pill='H · P1123', body=[
            'Como en el alzhéimer o la artrosis, la edad separaría subgrupos etiológicos; piden analizar aparte, en los '
            'estudios genéticos, a quienes ingresan por primera vez antes y después de los 50 años.']),
         dict(title='Lectura', pill='I', body=[
            'Coincide con el 20 %% de inicio tardío y menor carga familiar de los análisis de mezclas (p. %d); el TB de la vejez '
            'está en la p. %d.' % (pg_new('bolt21'), pg_new('agesex'))])],
        'moor03')
    _extra(it, 401, 'Primer ingreso a los 50 años o más, % (P1123)',
           [('No familiares', 15.5, '23 de 148'), ('Familiares', 5.4, '7 de 129'),
            ('Toda la muestra', 10.8, '30 de 277')],
           20.0, 330, TEAL,
           'Porcentajes calculados por el atlas a partir de los recuentos del artículo.',
           'moor03', pitch=14.5)
    return it


# ================================================================== Engström 2003
def engs03(n, part):
    _sync()
    it = _lamina(
        n, part, 'Temperamento y respuesta al litio según la edad de inicio (2003)', 'CURSO · EDAD DE INICIO VI',
        'E · P1124 (100 TB tratados con litio y 100 controles, norte de Suecia, Bipolar Disorders, 2003) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('josl16'), pg_new('liearly')),
        'Con inicio a los 30 años o antes, el litio redujo menos los episodios, hubo más intentos de suicidio e historia '
        'familiar y algo más de evitación del daño.',
        'Diseño y resultados (P1124)',
        [('Muestra', '100 TB I y II eutímicos en monoterapia con litio de las clínicas de litio del norte de Suecia y 100 '
                     'controles; inicio precoz a los 30 años o antes (57) y tardío después (43).'),
         ('Litio', 'Episodios por año antes del litio, 1,0 frente a 1,4; con litio, 0,5 frente a 0,3. La reducción fue del 50 '
                   'y del 79 %, sin diferencias en la litemia.'),
         ('Clínica', 'Con inicio precoz, más mujeres (71,9 frente a 44,2 %), historia familiar (77,2 frente a 53,5 %) e '
                     'intentos de suicidio (35,1 frente a 7,0 %).'),
         ('Temperamento', 'Evitación del daño 18,0 frente a 15,2 (p 0,045, efecto débil), por más miedo a la incertidumbre y '
                          'timidez; en el TB I, 17,6 frente a 13,8 (p 0,019).'),
         ('Estado', 'Parcial. Muestra pequeña de respondedores al litio, edad de inicio retrospectiva y diferencias de '
                    'temperamento débiles; en el TB II, grupos mínimos (E4).', ESTADO['Parcial'])],
        'Inicio precoz frente a tardío (P1124, tablas 1 y 2)',
        [('Medida', 524), ('Hasta 30 años', 820), ('Más de 30', 920), ('p', 1020)],
        [['Edad de inicio, años', '23,4', '39,6', '<0,001'],
         ['Episodios/año antes del litio', '1,0', '1,4', '0,011'],
         ['Episodios/año con litio', '0,5', '0,3', '0,028'],
         ['Respuesta al tratamiento, %', '40,3', '69,5', '0,005'],
         ['Historia familiar, %', '77,2', '53,5', '0,013'],
         ['Intento de suicidio, %', '35,1', '7,0', '0,001'],
         ['Evitación del daño (TCI)', '18,0', '15,2', '0,045']],
        [dict(title='Tiempo sin litio', pill='E · P1124', body=[
            'El inicio precoz tardó más en recibir litio (13,9 frente a 7,4 años) y acumuló más manías antes de él; el tardío '
            'tuvo más depresiones por año.']),
         dict(title='Carácter', pill='E · P1124', body=[
            'El inicio tardío tuvo menos cooperación que los controles (d −0,76). Un análisis discriminante con el TCI '
            'clasificó bien al 68 %, sin significación.']),
         dict(title='Lectura', pill='I', body=[
            'La peor respuesta del inicio precoz concuerda con el metaanálisis (p. %d); el litio precoz en el curso está en la '
            'p. %d.' % (pg_new('josl16'), pg_new('liearly'))])],
        'engs03')
    _extra(it, 401, 'Litio: reducción de episodios y respuesta, % (P1124)',
           [('Inicio hasta 30 años', 50.0, '50 %'), ('Inicio después de 30', 79.0, '79 %'),
            ('Respuesta, inicio precoz', 40.3, '40,3 %'), ('Respuesta, inicio tardío', 69.5, '69,5 %')],
           100.0, 330, NAVY,
           'Reducción de la media de episodios por año antes y durante el litio; respuesta según la tabla 1.',
           'engs03', pitch=14.5)
    return it


for _f in (bolt21, lebo05, josl16, perl09, moor03, engs03):
    _f.nofix = True

PLACE = [('6', 'hipodur', bolt21), ('6', 'bolt21', lebo05), ('6', 'lebo05', josl16), ('6', 'josl16', perl09),
         ('6', 'perl09', moor03), ('6', 'moor03', engs03)]
