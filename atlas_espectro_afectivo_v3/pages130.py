"""Atlas v4.52 · depresión bipolar frente a unipolar, lote 3: subtipos, dimensiones y estabilidad (P1053–P1058).

Seis láminas con la ficha común (pages48):
1. Subtipos de depresión bipolar por clases latentes (P1053, 2016), cap. 1, tras bpdepsx.
2. Dos depresiones bipolares: hiporreactiva e hiperreactiva (P1054, 2007), cap. 1.
3. Qué síntomas se repiten de un episodio depresivo a otro (P1055, STEP-BD, 2009), cap. 1.
4. Distraibilidad, ansiedad, irritabilidad y agitación en la depresión mixta (P1057, 2022), cap. 4, tras mixbenazzi.
5. La hipomanía y la depresión contadas desde el TB II (P1058, 2013), cap. 6, tras los pródromos (p. 75 antigua).
6. Síntomas subumbral en la remisión: TB frente a TDM (P1056, 2008), cap. 6, tras resid24.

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


# ================================================================== Perich et al. 2016
def perich16(n, part):
    _sync()
    it = _lamina(
        n, part, 'Subtipos de depresión bipolar por clases latentes (2016)', 'DEPRESIÓN · SUBTIPOS',
        'E · P1053 (análisis de clases latentes, 243 TB de una clínica terciaria de Sídney, 2016) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('bpdepsx'), pg_new('henry07')),
        'En el peor episodio depresivo de 243 bipolares aparecieron dos o tres clases; una, ansiosa e insomne, se asoció a una '
        'mayor dependencia de prestaciones públicas.',
        'Diseño y resultados (P1053)',
        [('Muestra', '170 TB I y 73 TB II de la clínica del Black Dog Institute; edad media de 39 años y un 62 % de mujeres; primer '
                     'episodio depresivo a los 18,6 años y primer episodio (hipo)maníaco a los 22,7.'),
         ('Método', 'Clases latentes sobre 18 rasgos: los síntomas del episodio depresivo más grave de la vida (SCID), la edad de '
                    'inicio de cada polo, antes o después de los 25 años, y los antecedentes familiares de TB y de depresión.'),
         ('Dos clases', 'La mayor (73,5 %) reunió pérdida de apetito y peso e inicio precoz de ambos polos; la menor (26,5 %), '
                        'hipersomnia, aumento de apetito y peso y agitación psicomotora.'),
         ('Tres clases', 'Una con aumento de apetito, hipersomnia y agitación (28,9 %); otra ansiosa, insomne, irritable y '
                         'enlentecida, con culpa e ideación suicida (44,3 %); y otra de inicio precoz, con indecisión (26,8 %).'),
         ('Estado', 'Parcial. Una sola clínica terciaria, recuerdo retrospectivo del peor episodio y correlatos sin corrección por '
                    'comparaciones múltiples (E4).', ESTADO['Parcial'])],
        'Ajuste de los modelos (P1053, tabla 1)',
        [('Clases', 524), ('BIC', 800), ('p de VLMR', 920), ('Entropía', 1040)],
        [['Una', '4.855,6', 'no aplica', 'no aplica'],
         ['Dos', '4.796,6', '0,016', '0,872'],
         ['Tres', '4.794,7', '0,033', '0,798'],
         ['Cuatro', '4.822,1', '0,102', '0,829']],
        [dict(title='Lo que no apareció', pill='E · P1053', body=[
            'No surgió una clase que reuniera los rasgos de la propuesta probabilística de 2008 (P63): la hipersomnia cayó junto '
            'a la agitación. Ninguna clase se asoció con el tipo I o el II.']),
         dict(title='Correlatos', pill='E · P1053', body=[
            'La clase ansiosa e insomne cobraba más prestaciones públicas (36 % frente a 21 y 18 %) y recibía menos lamotrigina '
            '(8 % frente a 22 y 18 %), que en Australia no estaba subvencionada.']),
         dict(title='Lectura', pill='I', body=[
            'Las clases se separan sobre todo por el eje vegetativo y la edad de inicio. Sin seguimiento no se sabe si un paciente '
            'conserva su clase de un episodio a otro (p. %d).' % pg_new('perlis09')])],
        'perich16')
    _extra(it, 405, 'Clase ansiosa frente a clase de inicio precoz: odds ratio (P1053, tabla 2)',
           [('Empeoramiento vespertino', 19.3, '19,3'), ('Ideación suicida', 11.1, '11,1'), ('Ansiedad', 7.2, '7,2'),
            ('Enlentecimiento psicomotor', 5.9, '5,9'), ('Pérdida de apetito o peso', 5.5, '5,5'), ('Irritabilidad', 5.2, '5,2')],
           20.0, 330, PURPLE,
           'Solución de tres clases. Por separado, TB I y TB II no dieron soluciones consistentes, quizá por el tamaño de cada '
           'muestra.',
           'perich16', pitch=14.5)
    return it


# ================================================================== Henry et al. 2007
def henry07(n, part):
    _sync()
    it = _lamina(
        n, part, 'Dos depresiones bipolares: hiporreactiva e hiperreactiva (2007)', 'DEPRESIÓN · DIMENSIONES',
        'E · P1054 (conglomerados de la escala MAThyS en 60 TB deprimidos, Burdeos, 2007) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('perich16'), pg_new('mixbenazzi')),
        'La tristeza no separó a los deprimidos bipolares; la reactividad emocional sí: una depresión inhibida en todo y otra '
        'sobreactivada, más cercana a lo mixto.',
        'Diseño y resultados (P1054)',
        [('Muestra', '60 pacientes con TB I o TB II en un episodio depresivo mayor DSM-IV, ingresados y ambulatorios; el 60 % con '
                     'TB II, una MADRS media de 22 y un 25 % con intentos de suicidio previos.'),
         ('MAThyS', 'Escala visual analógica de 20 ítems, autoaplicada con ayuda, que mide de la inhibición a la excitación cinco '
                    'dimensiones: reactividad emocional, pensamiento, psicomotricidad, motivación y percepción sensorial.'),
         ('Conglomerados', 'Tres métodos coincidieron: un grupo hiporreactivo (38, 63 %), inhibido en todas las dimensiones, y otro '
                           'hiperreactivo (22, 37 %), por encima de los controles en todas salvo la motivación.'),
         ('Emociones', 'La tristeza fue igual de frecuente en ambos grupos (p 0,052); el hiperreactivo sentía más a menudo '
                       'irritabilidad, pánico, ansiedad, ira y exaltación.'),
         ('Estado', 'Parcial. Muestra pequeña y transversal, sin grupo unipolar; la relación con la respuesta a los fármacos es '
                    'una hipótesis de los autores (E4).', ESTADO['Parcial'])],
        'Los dos grupos (P1054, tabla 2)',
        [('Medida', 524), ('Hiporreactivo', 800), ('Hiperreactivo', 920), ('p', 1040)],
        [['MADRS', '24,2', '17,9', '0,0001'],
         ['Escala de manía de Bech', '1,8', '7,6', '0,0001'],
         ['Intento de suicidio', '15,8 %', '40,9 %', '0,03'],
         ['TB II', '52,6 %', '72,7 %', '0,13']],
        [dict(title='Paradoja de gravedad', pill='E · P1054', body=[
            'El grupo hiperreactivo puntuaba menos en la MADRS y más en la escala de manía, pero había intentado suicidarse más '
            'veces: la escala depresiva no recoge su riesgo.']),
         dict(title='Propuesta', pill='E · P1054', body=[
            'Los autores sitúan la depresión hiperreactiva en el espectro de los estados mixtos y piden que los ensayos estratifiquen '
            'por reactividad para predecir la respuesta o el empeoramiento con antidepresivos.']),
         dict(title='Lectura', pill='I', body=[
            'Se parece a la clase ansiosa e irritable de las clases latentes (p. %d), aunque allí había enlentecimiento; enlaza con '
            'la depresión mixta del cap. 4 (p. %d).' % (pg_new('perich16'), pg_new('daia22'))])],
        'henry07')
    _extra(it, 405, 'Puntuación por dimensión de la MAThyS (P1054, tabla 2)',
           [('Reactividad: hiporreactivo', 14.35, '14,4'), ('Reactividad: hiperreactivo', 31.34, '31,3'),
            ('Psicomotricidad: hiporreactivo', 6.97, '7,0'), ('Psicomotricidad: hiperreactivo', 19.32, '19,3'),
            ('Motivación: hiporreactivo', 8.49, '8,5'), ('Motivación: hiperreactivo', 18.05, '18,1')],
           35.0, 330, NAVY,
           'Total de la escala: 61,4 frente a 122,5. Pensamiento: 12,5 frente a 23,7; percepción sensorial: 18,1 frente a 31,2.',
           'henry07', pitch=14.5)
    return it


# ================================================================== Perlis et al. 2009
def perlis09(n, part):
    _sync()
    it = _lamina(
        n, part, 'Qué síntomas se repiten de un episodio depresivo a otro (2009)', 'DEPRESIÓN · ESTABILIDAD',
        'E · P1055 (cohorte prospectiva STEP-BD: 583 bipolares con dos episodios depresivos observados, 2009) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('perich16'), pg_new('henry07')),
        'En 583 bipolares con dos depresiones observadas se repitieron la ideación suicida, los síntomas vegetativos y la psicosis; '
        'la estructura de los síntomas, no.',
        'Diseño y resultados (P1055)',
        [('Cohorte', 'De 3.750 TB I y TB II de STEP-BD (EE. UU., 1999–2005), 583 tuvieron un episodio depresivo, una recuperación de '
                     '8 semanas o más y un segundo episodio; 149, un tercero. El 66 % eran TB I.'),
         ('Método', 'Cada síntoma DSM-IV se puntuó en cada visita como ausente, subumbral o umbral; concordancia con kappa ponderado '
                    'y asociación con regresión logística ajustada por la gravedad.'),
         ('Estables', 'Ideación suicida (OR 3,6), hipersomnia (2,3), ánimo deprimido (2,0), síntomas psicomotores, apetito e '
                      'insomnio; también los días con ansiedad o irritabilidad y la gravedad global.'),
         ('Inestables', 'La pérdida de interés (en el 89 y el 83 % de los episodios) y la falta de energía no se repitieron más de lo '
                        'esperado; con un año o más entre episodios, o en el tercero, la concordancia bajó.'),
         ('Estado', 'Apoyada. Cohorte prospectiva grande, evaluada igual en cada visita; la concordancia es modesta (kappa de 0,1 a '
                    '0,3) y la muestra, ambulatoria y casi toda blanca (E4).', ESTADO['Apoyada'])],
        'Primer frente a segundo episodio (P1055, tabla 1)',
        [('Síntoma', 524), ('Prevalencia', 800), ('Kappa', 920), ('OR', 1040)],
        [['Ideación suicida', '18 y 20 %', '0,29', '3,59'],
         ['Hipersomnia', '36 y 38 %', '0,23', '2,25'],
         ['Distraibilidad', '33 y 41 %', '0,24', '2,50'],
         ['Pérdida de interés', '89 y 83 %', '-0,01', '0,96']],
        [dict(title='Psicosis', pill='E · P1055', body=[
            'Solo apareció en el 3 % de los episodios, pero fue lo más estable: delirios con una OR de 56 y alucinaciones de 11,4 '
            'entre el primer y el segundo episodio, no ya hasta el tercero.']),
         dict(title='Dimensiones', pill='E · P1055', body=[
            'Tres factores (interés, sueño y culpa) ajustaban bien el primer episodio, pero no el segundo: las correlaciones entre '
            'síntomas cambian, y con ellas cualquier subtipo hecho de grupos de síntomas.']),
         dict(title='Lectura', pill='I', body=[
            'La ideación suicida tendió a repetirse en el episodio siguiente (OR 3,59; P1055). Para los subtipos (pp. %d y %d), lo '
            'estable es el síntoma suelto, no el perfil.' % (pg_new('perich16'), pg_new('henry07'))])],
        'perlis09')
    _extra(it, 401, 'Odds ratio de repetir el síntoma en el segundo episodio (P1055)',
           [('Ideación suicida', 3.59, '3,59'), ('Fuga de ideas', 3.58, '3,58'), ('Distraibilidad', 2.50, '2,50'),
            ('Hipersomnia', 2.25, '2,25'), ('Ánimo deprimido', 2.02, '2,02'), ('Pérdida de interés', 0.96, '0,96')],
           4.0, 330, TEAL,
           'OR crudas; ajustadas por gravedad apenas cambian. Con un año o más entre episodios, la del ánimo deprimido bajó a 1,20 y '
           'dejó de ser significativa.',
           'perlis09', pitch=14.5)
    return it


# ================================================================== Tavares et al. 2022
def daia22(n, part):
    _sync()
    it = _lamina(
        n, part, 'DAIA y gravedad de la depresión mixta (2022)', 'MIXTICIDAD · DEPRESIÓN',
        'E · P1057 (análisis secundario de un ensayo de estimulación theta-burst, 100 pacientes con depresión mixta, São Paulo, '
        '2022) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_old(34), pg_new('henry07')),
        'Distraibilidad, ansiedad, irritabilidad y agitación, excluidas del especificador mixto del DSM-5, se asociaron a una '
        'depresión mixta más grave, sobre todo en el TB.',
        'Diseño y resultados (P1057)',
        [('Muestra', 'Pacientes de 18 a 65 años con TB I, TB II o TDM en un episodio depresivo con rasgos mixtos (MADRS mayor de 20 '
                     'y tres o más ítems de la YMRS), sin psicosis ni ideación suicida aguda.'),
         ('Definiciones', 'Distraibilidad, irritabilidad y agitación por los ítems 7, 5 y 2 de la YMRS, y ansiedad por una HAM-A de '
                          '18 o más. Distraibilidad y ansiedad fueron las más frecuentes en los tres diagnósticos.'),
         ('Depresión', 'En los bipolares, dos DAIA sumaron 3,3 puntos de MADRS y tres o cuatro, 4,9; el efecto dependió de la '
                       'ansiedad (5,3 puntos). En los unipolares no hubo asociación.'),
         ('Manía', 'En los bipolares, dos DAIA ya sumaban 3,8 puntos de YMRS; en los unipolares hicieron falta tres o cuatro (4,0). '
                   'Cada DAIA por separado se asoció a una YMRS mayor.'),
         ('Estado', 'Parcial. Análisis secundario y transversal de una muestra modesta; tres DAIA salen de la propia YMRS, lo que '
                    'infla su asociación con ella (E4).', ESTADO['Parcial'])],
        'Frecuencia de cada DAIA por diagnóstico (P1057, tabla 1)',
        [('Síntoma', 524), ('TDM', 800), ('TB II', 920), ('TB I', 1040)],
        [['Distraibilidad', '93,0 %', '70,0 %', '94,1 %'],
         ['Ansiedad', '83,7 %', '53,3 %', '82,3 %'],
         ['Agitación', '34,8 %', '23,3 %', '23,5 %'],
         ['Irritabilidad', '9,3 %', '20,0 %', '17,6 %']],
        [dict(title='Punto de partida', pill='E · P1057', body=[
            'MADRS media de 34,9, YMRS de 9,9 y HAM-A de 21,2; el 86 % de los episodios eran melancólicos y el 61 % de los '
            'pacientes tenía un trastorno de ansiedad comórbido.']),
         dict(title='Tesis', pill='E · P1057', body=[
            'Los DAIA funcionarían como índices de gravedad más que como marcadores del estado mixto, porque aparecen tanto en la '
            'depresión mixta como en la (hipo)manía mixta.']),
         dict(title='Lectura', pill='I', body=[
            'El TB necesitó menos DAIA que el TDM para el mismo aumento de gravedad. La ansiedad, que el DSM-5 trata como '
            'especificador aparte, pesó en los dos polos del episodio.'])],
        'daia22')
    _extra(it, 401, 'Puntos de YMRS asociados a los DAIA (P1057)',
           [('Ansiedad', 3.12, '3,12'), ('Irritabilidad', 2.41, '2,41'), ('Agitación', 1.79, '1,79'),
            ('Distraibilidad', 1.45, '1,45'), ('Tres o cuatro DAIA, muestra total', 3.57, '3,57'),
            ('Dos DAIA, solo bipolares', 3.75, '3,75')],
           4.0, 330, PURPLE,
           'Modelos ajustados por edad, sexo, diagnóstico y tratamiento. La ansiedad fue el único DAIA que sumó también puntos de '
           'MADRS en los bipolares.',
           'daia22', pitch=14.5)
    return it


# ================================================================== Fletcher, Parker y Manicavasagar 2013
def fletch13(n, part):
    _sync()
    it = _lamina(
        n, part, 'La hipomanía y la depresión contadas desde el TB II (2013)', 'CURSO · VIVENCIA',
        'E · P1058 (estudio cualitativo con análisis fenomenológico interpretativo, 13 pacientes con TB II, Sídney, 2013) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_old(75), pg_new('subsyn08')),
        'Trece pacientes con TB II describieron la hipomanía como su mejor yo y la depresión como un extraño temido; casi todos '
        'reconocían los pródromos.',
        'Diseño y resultados (P1058)',
        [('Método', 'Entrevistas semiestructuradas de una hora hasta saturar los temas, en una clínica terciaria de Sídney; TB II '
                    'confirmado con la MINI y un MDQ de 7 o más, sin psicosis. Análisis guiado por el modelo cognitivo del TB.'),
         ('Pródromos', 'Detectaban la hipomanía 11 y la depresión 10. Avisos de hipomanía: más energía, habla rápida y menos sueño; '
                       'de depresión: pensamiento negativo, no poder levantarse, ansiedad y enlentecimiento.'),
         ('Respuestas', 'Ante la hipomanía, 7 la alimentaban (salir, arriesgar, consumir) y 6 la frenaban (menos estímulos, calma, '
                        'higiene del sueño); ninguno citó la medicación, que solo 3 mencionaron ante la depresión.'),
         ('Temas', 'La hipomanía, egosintónica y preferible, pero anuncio de la caída; la depresión, egodistónica («el Monstruo»), '
                   'temida y a veces seductora; con los años, respuestas más adaptativas.'),
         ('Estado', 'Parcial. Estudio cualitativo de 13 pacientes, con diagnósticos recientes y estados de ánimo distintos al '
                    'entrevistarlos, sin grupo TB I; describe, no mide (E5).', ESTADO['Parcial'])],
        'Respuestas más citadas a los pródromos (P1058)',
        [('Respuesta', 524), ('Polo', 800), ('Pacientes de 13', 1040)],
        [['Buscar estimulación social', 'Hipomanía', '9'],
         ['Conductas de riesgo', 'Hipomanía', '8'],
         ['Ejercicio físico', 'Depresión', '10'],
         ['Quedarse en la cama', 'Depresión', '8']],
        [dict(title='Ascenso', pill='E · P1058', body=[
            'La hipomanía da identidad privada, laboral y social: «todo lo que no te gusta de ti desaparece». Los conocidos la '
            'refuerzan; los allegados la soportan peor.']),
         dict(title='Descenso', pill='E · P1058', body=[
            '«Cuando me pongo muy acelerado, sé que vendrá una caída enorme». Esa certeza convive con la ambivalencia de dejarse '
            'llevar porque es agradable.']),
         dict(title='Lectura', pill='I', body=[
            'Ante los primeros signos de hipomanía, siete de los 13 la alimentaron y seis la frenaron; ninguno citó '
            'la medicación (P1058). La psicoterapia del TB II, en el cap. 11.'])],
        'fletch13')
    _extra(it, 401, 'Avisos de cada polo: pacientes que los citan, de 13 (P1058)',
           [('Hipomanía: más energía', 9.0, '9'), ('Hipomanía: habla rápida', 8.0, '8'), ('Hipomanía: menos sueño', 8.0, '8'),
            ('Depresión: pensamiento negativo', 10.0, '10'), ('Depresión: no levantarse, dormir más', 7.0, '7'),
            ('Depresión: ansiedad', 6.0, '6')],
           13.0, 330, PURPLE,
           'Respuestas desadaptativas ante la depresión: quedarse en la cama o dormir para escapar (8), aislarse (7) y beber o '
           'consumir drogas (7).',
           'fletch13', pitch=14.5)
    return it


# ================================================================== Vieta et al. 2008
def subsyn08(n, part):
    _sync()
    it = _lamina(
        n, part, 'Síntomas subumbral en la remisión: TB frente a TDM (2008)', 'RESIDUO · POLARIDAD',
        'E · P1056 (análisis post hoc del estudio EDHIPO: 176 pacientes en remisión y 60 sanos, España, 2008, financiado por la '
        'industria) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('resid24'), pg_new('fletch13')),
        'Tras seis meses estables, bipolares y unipolares seguían con síntomas depresivos leves; los unipolares, más ansiosos y '
        'con más quejas somáticas.',
        'Diseño y resultados (P1056)',
        [('Muestra', '62 TB I, 56 TB II y 58 TDM en remisión, y 60 sanos, evaluados por psiquiatras expertos en la visita basal del '
                     'estudio de validación española del HCL-32.'),
         ('Remisión', 'Seis meses estables según la CGI-BP-M, con una YMRS de 6 o menos y una HDRS-17 de 8 o menos en la misma '
                      'visita.'),
         ('Puntuaciones', 'HDRS media de 3,4 en el TDM, 2,2 en el TB y 1,2 en los sanos; el TDM superó al TB (p 0,006) y el TB a '
                          'los sanos (p 0,001).'),
         ('Perfil', 'Ocho de los 17 ítems separaron los grupos. Ansiedad somática, síntomas gastrointestinales, ánimo deprimido y '
                    'ansiedad psíquica, más frecuentes en el TDM; enlentecimiento y agitación, igual en ambos.'),
         ('Estado', 'Parcial. Análisis post hoc y transversal, con grupos de igual tamaño fijados por diseño y financiación de '
                    'GlaxoSmithKline; los autores admiten un efecto pequeño (E4).', ESTADO['Parcial'])],
        'Características de los grupos (P1056, tabla 1)',
        [('Grupo', 524), ('Edad de inicio', 800), ('Evolución', 920), ('HDRS', 1040)],
        [['TB I (62)', '25,0 años', '15,4 años', '2,2'],
         ['TB II (56)', '28,4 años', '15,6 años', '2,3'],
         ['TDM (58)', '40,4 años', '10,4 años', '3,4'],
         ['Sanos (60)', 'no aplica', 'no aplica', '1,2']],
        [dict(title='Regresión', pill='E · P1056', body=[
            'Frente al TDM, no tener ansiedad somática hizo unas cinco veces más probable el TB II (OR 0,20); en el TB I, también no '
            'tener ánimo deprimido (OR 0,27). TB I y TB II no se distinguieron.']),
         dict(title='Sin relación', pill='E · P1056', body=[
            'En el TB, el residuo no dependió de la polaridad del último episodio ni de los años de enfermedad, 15,5 de media. Los '
            'autores ven ahí parte de la brecha entre recuperación sindrómica y funcional.']),
         dict(title='Lectura', pill='I', body=[
            'Proponen buscar hipomanía en el «unipolar» remitido sin quejas ansiosas ni somáticas. El grupo TDM tenía más edad (51 '
            'frente a 40 y 44 años), lo que puede explicar parte de lo somático.'])],
        'subsyn08')
    _extra(it, 405, 'HDRS-17 media en la remisión (P1056)',
           [('TDM', 3.4, '3,4'), ('TB II', 2.3, '2,3'), ('TB I', 2.2, '2,2'), ('Sanos', 1.2, '1,2')],
           4.0, 330, TEAL,
           'Una HDRS-17 de 8 o menos era requisito de remisión: todo el residuo medido cabe por debajo del umbral clínico '
           'habitual.',
           'subsyn08', pitch=14.5)
    return it


for _f in (perich16, henry07, perlis09, daia22, fletch13, subsyn08):
    _f.nofix = True

PLACE = [('1', 'bpdepsx', perich16), ('1', 'perich16', henry07), ('1', 'henry07', perlis09), ('4', 'mixbenazzi', daia22),
         ('6', 76, fletch13), ('6', 'resid24', subsyn08)]
