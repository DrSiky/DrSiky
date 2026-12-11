"""Atlas v4.54 · depresión bipolar frente a unipolar, lote 5: depresión mixta (I) (P1063–P1067).

Cinco láminas con la ficha común (pages48), en el cap. 4 tras daia22:
1. La definición de Koukopoulos validada en ambulatorios (P1063, 2004).
2. TB II y depresión mixta: el seminario de The Lancet (P1064, 2007), opinión de experto.
3. Validadores bipolares en el TDM: la edad de inicio (P1065, 2008).
4. Tres umbrales de síntomas no solapados (P1066, 2016).
5. Depresión mixta en la Stanley Bipolar Network (P1067, 2016).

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


# ================================================================== Benazzi, Koukopoulos y Akiskal 2004
def benazzi04(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión mixta según Koukopoulos en ambulatorios (2004)', 'DEPRESIÓN MIXTA · DEFINICIÓN',
        'E · P1063 (336 ambulatorios consecutivos con un episodio depresivo mayor y sin historia de manía, consulta privada, '
        '2004) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kraepmixed'), pg_new('mixbenazzi')),
        'Con la definición de Koukopoulos, dos de tres signos de excitación, hasta el 38,6 % de 336 depresiones fue mixta; el '
        '77 % de esas, en el TB II.',
        'Diseño y resultados (P1063)',
        [('Muestra', '336 ambulatorios consecutivos con un episodio depresivo mayor, sin historia de manía y sin psicofármacos '
                     'salvo benzodiacepinas: TB II 206 (61,3 %) y TDM 130.'),
         ('Definición', 'Episodio depresivo mayor con dos de tres signos: tensión psíquica interna (irritabilidad), agitación '
                        'psicomotora y pensamientos agolpados o acelerados, de una semana o más y presentes en la entrevista.'),
         ('Frecuencia', 'Tensión y pensamientos agolpados, 38,6 % (130); tensión y agitación, 15,4 %; agitación y pensamientos, '
                        '15,1 %; los tres signos a la vez, 12,5 %.'),
         ('Validadores', 'En regresión multivariante, todas las combinaciones se asociaron al TB II, a un inicio más precoz y a '
                         'la historia familiar bipolar; las que incluían agitación, también a la recurrencia.'),
         ('Estado', 'Parcial. Un solo clínico no ciego, consulta privada y diseño transversal; la validez descansa en '
                    'validadores, no en el curso posterior (E4).', ESTADO['Parcial'])],
        'Síntomas B en cada par (T tensión, A agitación, P pensamientos; P1063)',
        [('Síntoma', 524), ('T + P', 800), ('T + A', 920), ('A + P', 1040)],
        [['Distraibilidad', '73,8 %', '76,9 %', '82,3 %'],
         ['Más locuacidad', '24,6 %', '42,3 %', '41,1 %'],
         ['Conductas de riesgo', '15,3 %', '17,3 %', '15,6 %'],
         ['Más actividad dirigida', '3,0 %', '3,8 %', '5,8 %']],
        [dict(title='Sin euforia', pill='E · P1063', body=[
            'Ánimo elevado, grandiosidad y fuga de ideas faltaron en todas las combinaciones, y la menor necesidad de sueño no '
            'pasó del 3,8 %: la excitación es disfórica y se ve en la tensión, el habla y la mente.']),
         dict(title='Tratamiento', pill='E · P1063', body=[
            'Los autores proponen estabilizadores o antipsicóticos atípicos, y añadir el antidepresivo solo tras controlar la '
            'excitación, o no usarlo. Es una propuesta clínica, no un ensayo.']),
         dict(title='Lectura', pill='I', body=[
            'La depresión agitada ambulatoria cabe en el espectro bipolar, como sostenía Kraepelin. El DSM-5 excluye la '
            'irritabilidad y la agitación por «solapadas» (p. %d).' % pg_new('kim16')])],
        'benazzi04')
    _extra(it, 405, 'Frecuencia de la depresión mixta según la combinación (P1063)',
           [('Tensión y pensamientos agolpados', 38.6, '38,6 %'), ('Tensión y agitación', 15.4, '15,4 %'),
            ('Agitación y pensamientos', 15.1, '15,1 %'), ('Los tres signos', 12.5, '12,5 %')],
           45.0, 330, PURPLE,
           'De los 130 casos con tensión y pensamientos agolpados, el 76,9 % tenía un TB II y el 23,0 % un TDM.',
           'benazzi04')
    return it


# ================================================================== Benazzi 2007 (seminario)
def benazzi07(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB II y depresión mixta: el seminario de The Lancet (2007)', 'DEPRESIÓN MIXTA · CRITERIOS',
        'E · P1064 (revisión narrativa de MEDLINE de diez años; seminario, 2007), opinión de experto | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('benazzi04'), pg_new('mixspec')),
        'Benazzi propone diagnosticar la depresión mixta con dos o tres síntomas hipomaníacos dentro del episodio depresivo, y '
        'especificar su origen y su contexto.',
        'Contenido (P1064)',
        [('Prevalencia', 'En la comunidad, TB I 0–2,4 %, TB II 0,3–4,8 %, ciclotimia 0,5–6,3 % y espectro bipolar 0,8–13,5 % (5 % '
                         'el valor más probable); cerca de la mitad de los ambulatorios deprimidos.'),
         ('Por qué crece', 'Entrevista semiestructurada por clínicos, hipomanía de dos días, no detenerse en la pregunta raíz del '
                           'SCID y buscar la hiperactividad antes que el cambio de ánimo.'),
         ('Criterios', '(A) Episodio depresivo mayor del DSM-IV-TR; (B) dos a tres o más síntomas maníacos o hipomaníacos '
                       'concurrentes. El umbral de tres síntomas es el más validado.'),
         ('Frecuencia', 'Del 20 al 70 % según el contexto, el método y la definición; mayor en el TB I y II, pero cerca del 30 % de '
                        'los ambulatorios con TDM.'),
         ('Estado', 'Marco. Revisión narrativa de un autor que defiende el continuo; los paneles reúnen líneas de evidencia sin '
                    'ponderarlas (E6).', ESTADO['Marco'])],
        'Especificadores propuestos (P1064, panel 2)',
        [('Eje', 524), ('Opciones', 760)],
        [['Origen', 'Transición en el ciclado o episodio independiente'],
         ['Forma', 'Con agitación psicomotora (depresión agitada)'],
         ['Fármaco', 'Asociada a antidepresivos'],
         ['Diagnóstico', 'En el TB I, en el TB II o en el TDM']],
        [dict(title='Síntomas', pill='E · P1064', body=[
            'Los más frecuentes son la irritabilidad y la hiperactividad mental (pensamientos acelerados o agolpados) y '
            'conductual (agitación, locuacidad): la «base maníaca» de Kraepelin.']),
         dict(title='Prudencia', pill='E · P1064', body=[
            'Los antidepresivos solos pueden empeorar la agitación y los pensamientos acelerados; propone controlar antes la '
            'excitación con un estabilizador. La evidencia es retrospectiva.']),
         dict(title='Lectura', pill='I', body=[
            'La depresión agitada no mixta no difiere de la no agitada: la agitación sola no basta. Sin bimodalidad, el corte '
            'es clínico, no natural (p. %d).' % pg_new('kim16')])],
        'benazzi07')
    _extra(it, 405, 'Prevalencia comunitaria, límite superior del intervalo (P1064)',
           [('TB I', 2.4, '2,4 %'), ('TB II', 4.8, '4,8 %'), ('Ciclotimia', 6.3, '6,3 %'),
            ('Espectro bipolar', 13.5, '13,5 %')],
           15.0, 330, NAVY,
           'Intervalos de 0–2,4, 0,3–4,8, 0,5–6,3 y 0,8–13,5 %; el autor da el 5 % como valor más probable del espectro.',
           'benazzi07')
    return it


# ================================================================== Benazzi y Akiskal 2008
def benakis08(n, part):
    _sync()
    it = _lamina(
        n, part, 'Validadores bipolares en el TDM: la edad de inicio (2008)', 'DEPRESIÓN MIXTA · VALIDADORES',
        'E · P1065 (560 ambulatorios consecutivos en un episodio depresivo mayor, 336 TB II y 224 TDM, consulta privada, 2008) '
        '| I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('benazzi04'), pg_new('ageonset')),
        'Entre los TDM, solo el inicio antes de los 21 años delimitó un subgrupo con más recurrencia, más depresión mixta y más '
        'historia familiar bipolar.',
        'Diseño y resultados (P1065)',
        [('Muestra', '560 ambulatorios consecutivos sin fármacos durante seis años: TB II 336 (60 %) y TDM 224; hipomanía con '
                     'umbral de dos días; excluidos el abuso de sustancias y el trastorno límite.'),
         ('Validadores', 'Inicio del primer episodio antes de los 21 años, más de cuatro episodios, depresión mixta (tres o más '
                         'síntomas hipomaníacos no eufóricos) e historia familiar de TB I o II.'),
         ('TB II y TDM', 'Los cuatro fueron predictores independientes; inicio precoz 59,2 frente a 25,0 % (OR ajustada 2,96) y '
                         'mixta 72,3 frente a 39,7 % (3,02).'),
         ('Dentro del TDM', 'El inicio precoz se asoció a los otros tres validadores; la recurrencia alta no se asoció ni a la '
                            'mixta ni a la historia familiar.'),
         ('Estado', 'Parcial. Transversal, con un solo entrevistador; el subgrupo próximo al TB II es una hipótesis que solo un '
                    'seguimiento confirmaría (E4).', ESTADO['Parcial'])],
        'TDM tardío y precoz frente a TB II (P1065, tablas 2 y 3)',
        [('Validador', 524), ('Tardío (168)', 790), ('Precoz (56)', 915), ('TB II (336)', 1035)],
        [['Más de cuatro episodios', '50,5 %', '66,0 %', '77,0 %'],
         ['Depresión mixta', '33,9 %', '57,1 %', '72,3 %'],
         ['Historia familiar bipolar', '13,6 %', '32,1 %', '44,0 %']],
        [dict(title='Dosis-respuesta', pill='E · P1065', body=[
            'En el TDM, la historia familiar bipolar creció con el número de validadores: razón de verosimilitud positiva de '
            '1,05 con uno, 1,83 con dos y 3,65 con tres.']),
         dict(title='Cercanía', pill='E · P1065', body=[
            'El TDM de inicio precoz, un 25 % del TDM, no difirió del TB II en recurrencia (p 0,07) ni en historia familiar '
            '(p 0,095); sí en la depresión mixta (p 0,021).']),
         dict(title='Lectura', pill='I', body=[
            '«El primer episodio siempre precede a la recurrencia»: la edad de inicio avisa antes que el recuento de '
            'episodios (p. %d).' % pg_new('firstep')])],
        'benakis08')
    _extra(it, 405, 'Odds ratio ajustada de TB II frente a TDM (P1065, tabla 1)',
           [('Depresión mixta', 3.02, '3,02'), ('Inicio antes de los 21 años', 2.96, '2,96'),
            ('Historia familiar bipolar', 2.46, '2,46'), ('Más de cuatro episodios', 2.15, '2,15')],
           3.5, 330, TEAL,
           'Regresión logística multivariante; los cuatro validadores fueron independientes. Para el inicio precoz, área bajo la '
           'curva ROC de 0,77.',
           'benakis08')
    return it


# ================================================================== Kim et al. 2016
def kim16(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión mixta: tres umbrales de síntomas no solapados (2016)', 'DEPRESIÓN MIXTA · UMBRAL',
        'E · P1066 (153 bipolares en un episodio depresivo mayor, de 503 ambulatorios de la clínica de Stanford, 2000–2011) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('mixthreshold'), pg_new('miller16')),
        'Con un solo síntoma de elevación no solapado, la depresión mixta pasó del 7,2 al 34,6 %, y aparecieron correlatos que el '
        'umbral del DSM-5 no detectaba.',
        'Diseño y resultados (P1066)',
        [('Muestra', '153 de 503 ambulatorios con TB I o II (30,4 %) en un episodio depresivo mayor al ingreso, evaluados con la '
                     'ADE del STEP-BD; 61,4 % con TB II y 18,7 años de enfermedad.'),
         ('Umbrales', 'Síntomas no solapados (ánimo elevado, grandiosidad, verborrea, fuga de ideas, actividad dirigida, riesgo, '
                      'menos sueño): tres o más (DSM-5), dos o más y uno o más.'),
         ('Frecuencia', '7,2 % (11), 15,0 % (23) y 34,6 % (53); los dos umbrales bajos difirieron del DSM-5 en la prueba de '
                        'McNemar.'),
         ('Correlatos', 'Con uno o más síntomas, más ansiedad, irritabilidad, TB II, inicio en la infancia y diez o más '
                        'episodios, y menos antidepresivos; con tres, solo más trastorno de personalidad.'),
         ('Estado', 'Parcial. Clínica especializada con pacientes muy graves, sin corrección por comparaciones múltiples y con '
                    'poca potencia en el grupo DSM-5 (E4).', ESTADO['Parcial'])],
        'Mixta frente a pura con un síntoma o más (P1066, tabla 1)',
        [('Rasgo', 524), ('Mixta (53)', 860), ('Pura (100)', 1000)],
        [['Trastorno de ansiedad en la vida', '86,8 %', '72,0 %'],
         ['Irritabilidad actual', '75,5 %', '44,0 %'],
         ['Antidepresivo actual', '30,2 %', '52,0 %'],
         ['Ciclación rápida en el último año', '40,4 %', '23,2 %']],
        [dict(title='Con el DSM-5', pill='E · P1066', body=[
            'Ansiedad 90,9 frente a 76,1 %, irritabilidad 81,8 frente a 52,8 % y antidepresivos 18,2 frente a 46,5 %: '
            'diferencias de 15 a 30 puntos sin significación con 11 casos.']),
         dict(title='Otras cifras', pill='E · P1066', body=[
            'En la STEP-BD, 14,5 % de mixtos plenos y 54,0 % de subsindrómicos entre 1.380 depresiones; en el BRIDGE, 7,5 % '
            'con el DSM-5. El patrón fue el mismo en el TB I y el TB II.']),
         dict(title='Lectura', pill='I', body=[
            'Parte de la ventaja del umbral bajo es potencia estadística. La irritabilidad y la agitación, síntomas solapados, '
            'quedaron fuera del recuento (p. %d).' % pg_new('miller16')])],
        'kim16')
    _extra(it, 405, 'Depresión mixta según el umbral (P1066)',
           [('Uno o más síntomas', 34.6, '34,6 %'), ('Dos o más síntomas', 15.0, '15,0 %'),
            ('Tres o más (DSM-5)', 7.2, '7,2 %')],
           40.0, 330, PURPLE,
           'Con uno o más síntomas, la edad de inicio fue de 15,0 frente a 18,3 años y el inicio en la infancia, del 34,0 frente '
           'al 17,0 %.',
           'kim16')
    return it


# ================================================================== Miller et al. 2016
def miller16(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión mixta en 14.310 visitas de la Stanley Network (2016)', 'DEPRESIÓN MIXTA · PREVALENCIA',
        'E · P1067 (907 ambulatorios bipolares de la Stanley Foundation Bipolar Network seguidos de 1995 a 2002, 14.310 '
        'visitas) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kim16'), pg_new('mixprev')),
        'Casi la mitad de las visitas depresivas tuvo síntomas hipomaníacos, y el 64 % de los pacientes pasó alguna vez por una '
        'depresión mixta.',
        'Diseño y resultados (P1067)',
        [('Muestra', '907 ambulatorios (TB I 680, TB II 187 y otros 40; 506 mujeres; 41,2 años) en siete centros; IDS-C y YMRS '
                     'en cada visita; mediana de 15 meses y de 16 visitas.'),
         ('Definición', 'Depresión con IDS-C de 15 o más y YMRS menor de 12; pura con YMRS de 0 a 2 y mixta de 3 a 11. '
                        'Versiones DSM-5 con dos o tres ítems YMRS no solapados.'),
         ('Visitas', 'Eutimia 58,4 %; depresión pura 19,4 % y mixta 14,9 % (43,5 % de las depresivas); hipomanía o manía '
                     '7,3 %.'),
         ('Correlatos', 'Más en mujeres (40,7 frente a 34,4 %) e igual en TB I y TB II; quien tuvo una mixta tuvo más visitas '
                        'sintomáticas y más hipomanías mixtas (39,0 frente a 15,2 %).'),
         ('Estado', 'Apoyada como frecuencia: cohorte prospectiva amplia con escalas fiables, aunque una definición por '
                    'puntuaciones no equivale a un episodio DSM (E4).', ESTADO['Apoyada'])],
        'Ítems YMRS que más separan la mixta de la pura (P1067, fig. 4)',
        [('Ítem', 524), ('d de Cohen', 960)],
        [['Irritabilidad', '1,2'],
         ['Trastorno del lenguaje y del pensamiento', '1,1'],
         ['Habla: ritmo y cantidad', '0,9'],
         ['Actividad motora y energía', '0,9']],
        [dict(title='Con el DSM-5', pill='E · P1067', body=[
            'Tres ítems no solapados: 6,3 % de las visitas y 42,2 % de los pacientes; dos ítems: 10,8 % y 54,5 %. Los vínculos '
            'con el sexo y con el curso se mantuvieron.']),
         dict(title='Polo depresivo', pill='E · P1067', body=[
            'En la IDS-C solo el ánimo irritable separó con claridad la mixta de la pura (d 0,5): el polo depresivo apenas '
            'cambia; lo que cambia es la excitación.']),
         dict(title='Lectura', pill='I', body=[
            'Lenguaje, habla y actividad motora predijeron la manía con antidepresivos en la misma red: en la depresión mixta, '
            'más cautela con ellos (p. %d).' % pg_new('mixthermo')])],
        'miller16')
    _extra(it, 405, 'Visitas con depresión mixta según la definición (P1067)',
           [('YMRS de 3 a 11', 14.9, '14,9 %'), ('Dos ítems DSM-5', 10.8, '10,8 %'), ('Tres ítems DSM-5', 6.3, '6,3 %'),
            ('Tres ítems con IDS-C de 25 o más', 2.6, '2,6 %')],
           16.0, 330, RED,
           'El 66 % de los pacientes con alguna mixta tuvo tres visitas mixtas o menos; aun así, su curso fue más sintomático.',
           'miller16')
    return it


for _f in (benazzi04, benazzi07, benakis08, kim16, miller16):
    _f.nofix = True

PLACE = [('4', 'daia22', benazzi04), ('4', 'benazzi04', benazzi07), ('4', 'benazzi07', benakis08),
         ('4', 'benakis08', kim16), ('4', 'kim16', miller16)]
