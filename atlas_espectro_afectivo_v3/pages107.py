"""Atlas v4.29 · capítulos 2 y 3: espectro subumbral, vida diaria, contrapolaridad, temperamento y modelo biaxial (P941–P949).

Cinco láminas con la ficha común (pages48):
1. Lo subumbral entra en el espectro: Pisa (P941), Zúrich (P942) y Seattle (P943), 1999–2003.
2. El espectro en la vida diaria: muestreo de experiencias con la Escala de Personalidad Hipomaníaca (P944, P945).
3. Contrapolaridad en la depresión mayor: tres grupos transdiagnósticos con el MOODS-SR (P946).
4. Temperamentos afectivos: dos disposiciones en el bipolar I (P947) y un gradiente que no aparece en 927 sujetos (P948).
5. Modelo biaxial de Askland y Parsons: rango y tonicidad del ánimo (P949), en el capítulo 3.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, OCHRE, TEAL

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== lo subumbral entra en el espectro
def subthr99(n, part):
    _sync()
    it = _lamina(
        n, part, 'Lo subumbral entra en el espectro: Pisa, Zúrich y Seattle (1999–2003)', 'NOSOLOGÍA · ESPECTRO',
        'H · E · P941 (1999), P942 (2002), P943 (2003) | I · el estado lo asigna el atlas | relación con pp. %d, %d y %d'
        % (pg_new('hist2'), pg_old(9), pg_new('concobj')),
        'Entre 1999 y 2003, tres grupos propusieron medir la manía por debajo del umbral del DSM-IV: con una entrevista nueva, con '
        'una hipomanía sin duración mínima y con el cribado sistemático.',
        'Tres propuestas',
        [('Pisa (P941, 1999)', 'La manía leve pasa inadvertida porque no causa sufrimiento, mejora el rendimiento, es egosintónica y '
                               'sigue ritmos diarios o estacionales. Proponen la SCI-MOODS, con cuatro dominios: ritmos, energía, '
                               'ánimo y cognición.'),
         ('Zúrich (P942, 2002)', 'Hipomanía sin duración mínima: hiperactividad, euforia o irritabilidad, más tres de siete síntomas, '
                                 'con consecuencias. Ampliarla no sube la prevalencia de los trastornos del ánimo; solo reduce la de '
                                 'la depresión mayor.'),
         ('Seattle (P943, 2003)', 'El espectro va del TB con manía a la depresión unipolar muy recurrente. Seis estudios dan una '
                                  'prevalencia vital del 2,8 al 6,5 %; el autor estima que puede rondar el 5 %.'),
         ('Estado', 'Parcial. Son revisiones y propuestas de autores del modelo (E6); la SCI-MOODS estaba aún en validación y los '
                    'datos de Zúrich se resumen sin tablas.', ESTADO['Parcial'])],
        'Unipolares con temperamento hipertímico entre 687 depresiones (P941, tabla 1)',
        [('Grupo', 524), ('n', 660), ('Inicio (años)', 760), ('Intentos', 890), ('Carga bipolar', 1010)],
        [['TB I', '35', '28,2', '25,7 %', '22,9 %'],
         ['TB II', '94', '33,9', '18,1 %', '10,6 %'],
         ['Unipolar hipertímico', '71', '41,5', '8,5 %', '8,5 %'],
         ['Unipolar', '487', '41,0', '11,1 %', '2,5 %']],
        [dict(title='El viraje como remisión', pill='H · P942', body=[
            'Angst sostiene que muchos virajes con antidepresivos son la salida natural de una depresión bipolar. Como solo vira quien '
            'mejora, la tasa debería calcularse sobre los respondedores y no sobre todos los tratados; ningún ensayo lo había hecho.']),
         dict(title='El bipolar menor', pill='E · P942', body=[
            'Depresión menor o breve recurrente con hipomanía: 3,2 % en Zúrich, más un 6,2 % de casos sospechosos y un 3,3 % de '
            'hipomanía pura. Lo bipolar subumbral (12 %) igualó a lo depresivo subumbral (13 %), con el triple de manía familiar.']),
         dict(title='Lectura', pill='I', body=[
            'El unipolar hipertímico ocupa un lugar puente: carga familiar bipolar como el TB II, inicio tardío como el unipolar. '
            'Dunner cita que el 40 % de 48 bipolares ingresados recibió antes un diagnóstico unipolar (Ghaemi 1999, según P943); '
            'su revisión la financió GlaxoSmithKline.'])],
        'subthr99')
    _extra(it, 404, 'Zúrich: bipolar II cierto y sospechoso frente a depresión mayor pura (P942, % vital)',
           [('Bipolar II, definición sindrómica', 5.3, '5,3 %'), ('Depresión mayor con síntomas hipomaníacos', 4.7, '4,7 %'),
            ('Bipolar II cierto y sospechoso (según el texto)', 11.0, '11,0 %'), ('Depresión mayor pura', 11.4, '11,4 %')],
           14.0, 330, TEAL,
           'Las cifras no cuadran en el original: 5,3 + 4,7 suman 10,0, no 11,0, y 17,1 − 4,7 dan 12,4, no 11,4. La conclusión de que '
           'la mitad de las depresiones mayores serían bipolares no cambia (I).', 'subthr99')
    return it


# ================================================================== el espectro en la vida diaria
def dailyesm(n, part):
    _sync()
    it = _lamina(
        n, part, 'El espectro en la vida diaria: muestreo de experiencias (2011–2019)', 'ESPECTRO · DINÁMICA AFECTIVA',
        'E · P944 (305 universitarios, 2011), P945 (135 universitarios, 2019) | I · el estado lo asigna el atlas | relación con pp. %d '
        'y %d' % (pg_new('manstruct'), pg_old(10)),
        'Con avisos al azar ocho veces al día durante una semana, la personalidad hipomaníaca se asocia menos a un ánimo alto que a '
        'un afecto negativo más variable, inestable y reactivo.',
        'Diseño y hallazgos',
        [('Método (P944, P945)', 'Universitarios no seleccionados por diagnóstico completan la Escala de Personalidad Hipomaníaca (HPS) '
                                 'y responden en el momento, en una PDA o un móvil, ocho veces al día durante siete días.'),
         ('2011 (P944)', 'Una HPS alta se asoció a entusiasmo enérgico, irritabilidad, disforia, fuga de ideas, grandiosidad leve y '
                         'conducta de riesgo, pero no a más vida social. El entusiasmo y la fuga de ideas no decaían a lo largo del día.'),
         ('Fracaso, no éxito (P944)', 'Sentirse sin éxito aumentaba más la irritabilidad y la conducta problemática en quien puntuaba '
                                      'alto; el éxito no aumentaba más su energía ni su aceleración.'),
         ('2019 (P945)', 'Tras ajustar por el nivel medio, la HPS se asoció a reactividad del afecto negativo, a su variabilidad e '
                         'inestabilidad y a cambios bruscos en ambos afectos; no a la inercia.'),
         ('Estado', 'Parcial. Muestras de estudiantes sin evaluación diagnóstica, una sola semana de registro (E4).', ESTADO['Parcial'])],
        'Índices de dinámica afectiva y personalidad hipomaníaca (P945, tablas 2–4)',
        [('Índice', 524), ('Qué mide', 660), ('Con la HPS', 960)],
        [['Nivel', 'Media de la semana', 'Negativo activado, sí (0,376); positivo, no'],
         ['Reactividad', 'Cambio ante sucesos negativos', 'Mayor en el negativo y en el descontrol'],
         ['Variabilidad', 'Dispersión de las respuestas', 'Negativo; positivo activado'],
         ['Inestabilidad', 'Cambio entre avisos seguidos', 'Negativo y positivo'],
         ['Cambio brusco', 'Subida de más de 1 DT', 'Más probable en ambos'],
         ['Inercia', 'Persistencia entre avisos', 'Sin asociación']],
        [dict(title='Del recuerdo al momento', pill='E · P944', body=[
            'El muestreo de experiencias evita el sesgo retrospectivo y recoge el contexto. En el seguimiento original de la escala, '
            'a 13 años, el 28 % de quienes puntuaban alto tuvo un episodio hipomaníaco, frente al 3 % de los controles '
            '(Kwapil 2000, según P944).']),
         dict(title='Lo negativo pesa', pill='E · P945', body=[
            'La inestabilidad del afecto negativo de alta activación explicó entre el 30 y el 48 % de la varianza de la HPS. Los '
            'autores proponen que los cambios bruscos de afecto negativo podrían anticipar decisiones impulsivas.']),
         dict(title='Lectura', pill='I', body=[
            'Ambos estudios proceden del mismo grupo y miden un rasgo en población no clínica. Encajan con un espectro definido por '
            'la desregulación afectiva más que por la euforia, pero no establecen cuántos participantes tenían un trastorno.'])],
        'dailyesm')
    _extra(it, 400, 'Correlación de la HPS con la variabilidad diaria de cada afecto (P944; r × 100)',
           [('Ansiedad', 36, 'r = 0,36'), ('Entusiasmo enérgico', 33, 'r = 0,33'), ('Disforia', 29, 'r = 0,29'),
            ('Irritabilidad', 27, 'r = 0,27'), ('Alegría', 16, 'r = 0,16')],
           45.0, 330, PURPLE,
           'Todas significativas (p < 0,01 o menos). La variabilidad de la alegría fue la que menos se asoció a la personalidad '
           'hipomaníaca (I).', 'dailyesm')
    return it


# ================================================================== contrapolaridad
def contrapol(n, part):
    _sync()
    it = _lamina(
        n, part, 'Contrapolaridad en la depresión mayor: tres grupos transdiagnósticos (2022)', 'ESPECTRO · CONTRAPOLARIDAD',
        'E · P946 (300 ingresados, cuatro centros italianos, 2022) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('manstruct'), pg_new('dailyesm')),
        'Agrupados por sus síntomas de espectro y no por su diagnóstico, los deprimidos con más síntomas hipomaníacos subumbrales '
        'son los más graves, sean unipolares o bipolares.',
        'Diseño y hallazgos (P946)',
        [('Muestra', '300 adultos ingresados por un episodio depresivo mayor: 155 con depresión mayor y 145 con TB, evaluados con el '
                     'autoinforme MOODS-SR y escalas clínicas.'),
         ('Dos dimensiones', 'Los síntomas depresivos y los maníacos se correlacionaron de forma débil y positiva (rho de Spearman, 0,29), no '
                             'negativa: los autores los leen como dimensiones independientes, no como polos opuestos.'),
         ('Tres grupos', 'Un análisis de k medias separó un grupo leve (98), uno moderado (158) y uno mixto (44), con la misma carga '
                         'depresiva que el moderado y síntomas maníacos intermedios.'),
         ('Umbrales', 'Solo 44 pacientes (14,7 %) cumplían el especificador mixto del DSM-5; 165 (55 %), la depresión mixta de '
                      'Koukopoulos.'),
         ('Estado', 'Parcial. Estudio transversal en ingresados y con autoinforme; los grupos dependen del método de agrupación (E4).',
          ESTADO['Parcial'])],
        'Comparación de los tres grupos (P946, tabla 3)',
        [('Variable', 524), ('Leve (98)', 760), ('Moderado (158)', 880), ('Mixto (44)', 1020)],
        [['Diagnóstico bipolar', '35,7 %', '53,8 %', '56,8 %'],
         ['Especificador mixto DSM-5 (p = 0,08)', '15,3 %', '11,4 %', '25,0 %'],
         ['Depresión mixta de Koukopoulos', '42 de 98', '53,8 %', '77,3 %'],
         ['Trastorno de la personalidad del grupo B', '13,3 %', '17,7 %', '54,5 %'],
         ['Ideación suicida actual', '31,6 %', '59,5 %', '75,0 %'],
         ['Ideación psicótica actual', '12,2 %', '24,7 %', '45,5 %'],
         ['Intentos de suicidio (media)', '0,13', '0,42', '0,77'],
         ['Edad de inicio (años)', '35,5', '28,5', '22,0']],
        [dict(title='El especificador no discrimina', pill='E · P946', body=[
            'El especificador mixto del DSM-5 no distinguió los grupos; la depresión mixta de Koukopoulos sí (77,3 % en el mixto). '
            'En la tabla, el 46,9 % del grupo leve no corresponde a 42 de 98 (42,9 %).']),
         dict(title='Mixto frente a moderado', pill='E · P946', body=[
            'Con la misma carga depresiva, el grupo mixto era más joven, empezó antes y tenía más ideación psicótica, intentos, '
            'ingresos, impulsividad y personalidad del grupo B. El moderado tenía más enlentecimiento psicomotor.']),
         dict(title='Lectura', pill='I', body=[
            'La hipomanía subumbral marca gravedad con independencia del diagnóstico categorial. Que el diagnóstico bipolar solo '
            'difiera entre el grupo leve y los otros dos apoya un continuo, en una muestra hospitalaria.'])],
        'contrapol')
    _extra(it, 418, 'Factor de activación psicomotora maníaca del MOODS-SR (P946, media)',
           [('Leve', 1.78, '1,78'), ('Moderado', 2.62, '2,62'), ('Mixto', 6.90, '6,90')],
           8.0, 330, OCHRE,
           'El grupo mixto puntuó más alto en todos los factores maníacos; leve y moderado solo difirieron en irritabilidad mixta y '
           'euforia (I).', 'contrapol')
    return it


# ================================================================== temperamentos afectivos
def tempsub(n, part):
    _sync()
    it = _lamina(
        n, part, 'Temperamentos afectivos: dos disposiciones y ningún gradiente (2010–2012)',
        'ESPECTRO · TEMPERAMENTO',
        'E · P947 (89 bipolares I en remisión, 2012), P948 (927 sujetos, 2010) | I · el estado lo asigna el atlas | relación con pp. '
        '%d y %d' % (pg_new('tempclin'), pg_new('epidep2h')),
        'Dentro del bipolar I, el temperamento separa un curso depresivo y ansioso de otro maníaco; entre diagnósticos, en cambio, '
        'no ordena del bipolar I a la depresión recurrente.',
        'Dos estudios con el TEMPS-A',
        [('Italia (P947)', '106 bipolares I de varios centros; se evaluó a los 89 que remitieron en 3–6 meses con TEMPS-A, ansiedad de '
                           'separación (SASI) y sensibilidad interpersonal (IPSM).'),
         ('Dos factores (P947)', 'Ciclotímico-sensible (46 % de la varianza): temperamentos depresivo, ciclotímico e irritable, SASI e '
                                 'IPSM. Hipertímico (19 %): el temperamento hipertímico, frente al depresivo y la IPSM.'),
         ('Reino Unido (P948)', '298 TB I, 108 TB II «putativos» (38 del DSM-IV y 70 depresiones recurrentes con HCL-32 de 20 o más), '
                                '312 depresiones recurrentes y 209 controles.'),
         ('Sin gradiente (P948)', 'El TB II puntuó más alto en casi todas las escalas, pero sin significación al ajustar por estado de '
                                  'ánimo, edad y sexo. La escala distímica separó enfermos de controles; la ansiosa, la depresión '
                                  'recurrente de los controles.'),
         ('Estado', 'Parcial. Autoinforme transversal; en P947, evaluación no ciega y muestra pequeña (E4).', ESTADO['Parcial'])],
        'Ciclotímico-sensibles frente a hipertímicos en el bipolar I (P947, tabla 3)',
        [('Variable', 524), ('Ciclotímico-sensible (49)', 790), ('Hipertímico (40)', 1000)],
        [['Episodios depresivos (media)', '4,8', '3,5'],
         ['Episodios maníacos (media)', '1,9', '3,2'],
         ['Episodios hipomaníacos (media)', '3,9', '2,0'],
         ['Hospitalizaciones (media)', '1,76', '4,48'],
         ['Intentos de suicidio (media)', '0,77', '0,30'],
         ['Edad de inicio (años; no significativa)', '29,4', '26,3']],
        [dict(title='Comorbilidad', pill='E · P947', body=[
            'Los ciclotímico-sensibles, más a menudo mujeres, tenían más pánico, agorafobia y ansiedad social, más historia familiar '
            'de trastornos del ánimo y de ansiedad, y cumplían más los criterios 1, 5 y 7 del trastorno límite; los hipertímicos, más '
            'el antisocial.']),
         dict(title='La escala hipertímica', pill='E · P948', body=[
            'Los controles puntuaron más alto que los enfermos, sin diferencia significativa con el TB II. Es el mismo resultado que '
            'en las familias bipolares de la p. %d: el temperamento hipertímico no se comporta como una forma atenuada.'
            % pg_new('epidep2h')]),
         dict(title='Lectura', pill='I', body=[
            'Los dos estudios no se contradicen: el temperamento perfila el curso dentro del bipolar I, pero no ordena los '
            'diagnósticos. La distimia alta en unipolares y bipolares sugiere una depresión común a ambos lados del espectro.'])],
        'tempsub')
    _extra(it, 375, 'Varianza explicada por cada factor temperamental (P947, %)',
           [('Ciclotímico-sensible', 46, '46 %'), ('Hipertímico', 19, '19 %')],
           60.0, 330, TEAL,
           'Juntos explican el 65 % de la varianza de las escalas del TEMPS-A, la SASI y la IPSM. El temperamento hipertímico no se '
           'correlacionó con las demás medidas salvo, en negativo, con el depresivo (I).', 'tempsub')
    return it


# ================================================================== modelo biaxial (capítulo 3)
def biaxial(n, part):
    _sync()
    return _lamina(
        n, part, 'Modelo biaxial: rango y tonicidad del ánimo (Askland y Parsons, 2006)', 'MODELOS · HIPÓTESIS',
        'H · P949 (revisión e hipótesis, 2006) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(17), pg_new('modeltree')),
        'Una hipótesis mecanicista sin ensayo: dos ejes biológicos independientes, uno químico y otro eléctrico, generarían los '
        'fenotipos del espectro y su respuesta a cada estabilizador.',
        'La hipótesis (P949)',
        [('Rango', 'Eje neuroquímico: capacidad de transducción de los neurotransmisores, del déficit al exceso. Cuanto mayor el '
                   'exceso, mayor el rango del ánimo y la tendencia a la hipomanía o la manía.'),
         ('Tonicidad', 'Eje neuroeléctrico: modulación de la excitabilidad por canales iónicos y la ATPasa de Na+/K+. Su alteración se '
                       'expresaría como hipertonicidad o hipotonicidad afectiva.'),
         ('Cuatro niveles', 'Molecular, celular, de sistema y conductual; la variación continua de ambos ejes produciría un número '
                            'finito de fenotipos.'),
         ('Base', 'Revisión de la literatura clínica de 2001–2004 y selectiva de la genética, la neuroimagen y la neuropatología de '
                  '1966–2004; no aporta datos propios.'),
         ('Estado', 'Sin probar. Hipótesis mecanicista sin ensayo ni contraste prospectivo (E7 y E6); los autores piden validarla con '
                    'alteraciones genéticas demostradas.', ESTADO['Sin probar'])],
        'Fenotipos que predice el cruce de los dos ejes (P949, tabla 2)',
        [('Tonicidad', 524), ('Rango deficiente', 680), ('Rango normal', 850), ('Rango excesivo', 1010)],
        [['Hipertónica', 'Bipolar latente IV', '—', 'Bipolar I clásico'],
         ['Normal', 'Depresión sin hipomanía', 'Sin enfermedad', 'Manía unipolar'],
         ['Hipotónica', 'Bipolar latente V', 'Bipolar III', 'Bipolar II'],
         ['Respuesta predicha', 'Hipertónica: litio, valproato, carbamazepina', 'Hipotónica: lamotrigina', '']],
        [dict(title='Bipolaridad latente', pill='H · P949', body=[
            'La depresión muy recurrente que responde al litio y la psicótica serían bipolar IV; la resistente que responde a la '
            'lamotrigina, la unipolar con antecedentes bipolares y la «doble depresión», bipolar V.']),
         dict(title='Bipolar II frente a III', pill='H · P949', body=[
            'El bipolar II sumaría hipotonicidad y exceso de rango, con más hipomanía y quizá un inicio más precoz; el III, la '
            'hipotonicidad sola. Los autores apoyan la distinción en los datos de Akiskal sobre la hipomanía con antidepresivos.']),
         dict(title='Lectura', pill='I', body=[
            'El modelo es contrastable: predice qué fenotipo responde a cada estabilizador. Las pruebas que reúne son indirectas, y '
            'la revisión no identificó ningún locus genético mayor de alcance poblacional para el TB.'])],
        'biaxial')


for _f in (subthr99, dailyesm, contrapol, tempsub, biaxial):
    _f.nofix = True

PLACE = [('2', 'hist2', subthr99), ('2', 'epidep2h', tempsub), ('2', 'manstruct', dailyesm), ('2', 'dailyesm', contrapol),
         ('3', 17, biaxial)]
