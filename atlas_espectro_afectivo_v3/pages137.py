"""Atlas v4.59 · depresión bipolar frente a unipolar, lote 10: temperamento, estilos cognitivos, impulsividad,
personalidad e insight (P1084–P1089).

Seis láminas con la ficha común (pages48), en el cap. 2 tras akis06 (temperamento en eutimia): TEMPS-A en la clínica
japonesa (P1084, 2020), estilos cognitivos en jóvenes eutímicos (P1085, 2015), impulsividad rasgo (P1086, 2013), cinco
factores de personalidad (P1087, 1997), autoasociaciones implícitas y explícitas en NESDA (P1088, 2014) y conciencia de
enfermedad según la fase (P1089, 2002).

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


# ================================================================== Morishita et al. 2020
def mor20(n, part):
    _sync()
    it = _lamina(
        n, part, 'TEMPS-A en la clínica: depresión mayor, TB I y TB II (2020)', 'NOSOLOGÍA · RASGOS',
        'E · P1084 (transversal, 346 pacientes ambulatorios e ingresados de cuatro centros japoneses, PLoS ONE, 2020) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('akis06'), pg_new('tempsub')),
        'El temperamento ciclotímico separó a los dos tipos bipolares de la depresión mayor y el hipertímico al TB I del TB II, '
        'pero ningún modelo pasó de una sensibilidad del 32 %.',
        'Diseño y resultados (P1084)',
        [('Muestra', '176 depresiones mayores, 112 TB II y 58 TB I (DSM-IV-TR); se excluyó cualquier diagnóstico del eje II. '
                     'Cerca del 30 % de cada grupo estaba en remisión al rellenar la escala.'),
         ('Medida', 'TEMPS-A japonés de 110 ítems, puntuado como media por subescala (de 1 a 2), con el PHQ-9 y la YMRS el mismo '
                    'día para tener en cuenta el estado afectivo.'),
         ('Modelo', 'Regresión logística por pasos con los cinco temperamentos, el PHQ-9 y la YMRS. Las medias del depresivo, '
                    'el irritable y el ansioso no difirieron entre los tres grupos.'),
         ('Entrada forzada', 'Con todas las variables a la vez, solo el ciclotímico separa a los dos tipos bipolares de la '
                             'depresión mayor; el hipertímico se mantiene para el TB I frente al TB II.'),
         ('Estado', 'Parcial. Transversal, con posibles bipolares no reconocidos en el grupo unipolar y sin seguimiento que '
                    'confirme el diagnóstico (E4).', ESTADO['Parcial'])],
        'Modelos por pasos (P1084, tablas 2 a 4)',
        [('Comparación', 524), ('Predictor', 760), ('OR', 920), ('AUC', 1040)],
        [['TB I frente a TDM', 'Ciclotímico', '39,52', '0,71'],
         ['TB II frente a TDM', 'Ciclotímico', '18,32', '0,66'],
         ['TB I y TB II frente a TDM', 'Ansioso', '0,09 y 0,17', '-'],
         ['TB I frente a TB II', 'Hipertímico', '7,44', '0,57']],
        [dict(title='Escala', pill='E · P1084', body=[
            'Las OR se expresan por unidad de una escala que va de 1 a 2, es decir, por todo su recorrido. La media del '
            'ciclotímico fue 1,29 en la depresión mayor, 1,40 en el TB II y 1,43 en el TB I.']),
         dict(title='Ansiedad', pill='E · P1084', body=[
            'El temperamento ansioso entró con OR menores de 1, es decir, menos ansiedad temperamental en el TB, con medias '
            'idénticas en los tres grupos; con entrada forzada dejó de ser significativo.']),
         dict(title='Lectura', pill='I', body=[
            'Especificidad alta y sensibilidad baja: el ciclotímico elevado orienta hacia el TB, pero su ausencia no lo '
            'descarta. Los autores lo sitúan junto al metaanálisis de Solmi de 2016.'])],
        'mor20')
    _extra(it, 401, 'Sensibilidad y especificidad de cada modelo (P1084)',
           [('TB I y TDM: sensibilidad', 0.17, '0,17'), ('TB I y TDM: especificidad', 0.96, '0,96'),
            ('TB II y TDM: sensibilidad', 0.32, '0,32'), ('TB II y TDM: especificidad', 0.89, '0,89'),
            ('TB I y TB II: sensibilidad', 0.16, '0,16'), ('TB I y TB II: especificidad', 0.97, '0,97')],
           1.0, 330, TEAL,
           'Valores predictivos positivos de 0,56 (TB I y TDM), 0,66 (TB II y TDM) y 0,75 (TB I y TB II); los negativos, de '
           '0,67 a 0,78.',
           'mor20', pitch=14.5)
    return it


# ================================================================== Shapero et al. 2015
def shap15(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estilos cognitivos en jóvenes eutímicos: bipolar frente a unipolar (2015)', 'NOSOLOGÍA · RASGOS',
        'E · P1085 (transversal, 381 jóvenes eutímicos del proyecto de riesgo BAS de Temple, International Journal of Cognitive '
        'Therapy, 2015) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('mor20'), pg_new('akis06')),
        'Fuera de los episodios, el joven bipolar se distingue del unipolar sobre todo por rumiar el afecto positivo y por la '
        'autoconciencia pública; ninguna medida supera un área bajo la curva de 0,69.',
        'Diseño y resultados (P1085)',
        [('Muestra', '9.991 escolares y universitarios cribados con escalas BIS/BAS; de los seleccionados por BAS alto o '
                     'moderado, 381 de 14 a 21 años: 31 TB (el 19 % TB I, todos con depresión previa), 122 TDM y 228 sin '
                     'trastorno afectivo.'),
         ('Eutimia', 'Dos meses o más sin criterios de episodio (SADS-L); la manía y la depresión actuales (ASRM y BDI), la '
                     'edad y la sensibilidad BAS entraron como covariables.'),
         ('Batería', 'Metas extremas (WASSUP), sobregeneralización positiva, autoconciencia (SCS), respuesta al afecto '
                     'positivo (RPAS), rumiación (RRS) y estilos depresivos (DEQ).'),
         ('Resultado', 'MANCOVA significativa (lambda de Wilks 0,76; p 0,04). Frente al TDM, el TB puntuó más en '
                       'autoconciencia pública y en la respuesta al afecto positivo centrada en la emoción.'),
         ('Estado', 'Parcial. Muestra seleccionada por sensibilidad a la recompensa, no clínica, con solo 31 bipolares; las '
                    'diferencias son moderadas (E4).', ESTADO['Parcial'])],
        'Medias por grupo (P1085, tabla 2)',
        [('Escala', 524), ('Control', 800), ('TDM', 920), ('TB', 1040)],
        [['SCS, autoconciencia pública', '19,46', '19,87', '22,30'],
         ['RPAS, centrada en la emoción', '14,11', '14,44', '16,13'],
         ['RPAS, amortiguación', '13,89', '15,13', '15,84'],
         ['DEQ, autocrítica', '-0,35', '-0,13', '0,18']],
        [dict(title='Inesperado', pill='E · P1085', body=[
            'También los estilos depresivos (amortiguar el afecto positivo, la reflexión y la autocrítica) fueron algo mayores '
            'en el TB que en el TDM, con áreas de 0,60 a 0,63 y sin significación.']),
         dict(title='Sin diferencia', pill='E · P1085', body=[
            'La sobregeneralización positiva y casi todas las metas ambiciosas no separaron a los grupos; solo las metas '
            'familiares rozaron la significación (AUC 0,64; p 0,06).']),
         dict(title='Lectura', pill='I', body=[
            'El TB juvenil combina estilos del polo positivo y del negativo; como el temperamento (p. %d), ninguno discrimina '
            'lo bastante para el diagnóstico individual.' % pg_new('mor20')])],
        'shap15')
    _extra(it, 401, 'Área bajo la curva, TDM frente a TB (P1085, tabla 4)',
           [('SCS, autoconciencia pública', 0.69, '0,69'), ('RPAS, emoción', 0.66, '0,66'),
            ('WASSUP, metas familiares', 0.64, '0,64'), ('RPAS, amortiguación', 0.63, '0,63'),
            ('DEQ, autocrítica', 0.63, '0,63'), ('RRS, reflexión', 0.60, '0,60')],
           1.0, 330, PURPLE,
           'Solo las dos primeras son significativas (p 0,01 y 0,03). Frente a los controles, el TB alcanzó 0,70 o 0,71 en '
           'autoconciencia pública, emoción y autocrítica.',
           'shap15', pitch=14.5)
    return it


# ================================================================== Henna et al. 2013
def henna13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Impulsividad rasgo en eutimia: bipolar, unipolar y familiares (2013)', 'NOSOLOGÍA · RASGOS',
        'E · P1086 (transversal, 54 TB, 25 unipolares, 14 familiares y 136 controles, Bipolar Disorders, 2013) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('shap15'), pg_new('impulsud')),
        'En eutimia, la impulsividad de la escala de Barratt fue igual en el TB y en la depresión unipolar, y en ambos mayor que '
        'en los controles: no sirve para separar los dos polos.',
        'Diseño y resultados (P1086)',
        [('Muestra', 'Dos centros universitarios de Texas y Carolina del Norte; eutimia de un mes como mínimo (HAM-D y YMRS '
                     'menores de 6) y sin psicofármacos, salvo benzodiacepinas, en las dos semanas previas.'),
         ('Medida', 'BIS-11A de 21 ítems con tres subescalas (motora, atencional y no planificación); comparaciones por pares '
                    'con la prueba de Games-Howell.'),
         ('TB y unipolar', 'Sin diferencias en ninguna subescala; ambos superan a controles y familiares en la puntuación total '
                           'y en la no planificación.'),
         ('Modificadores', 'El consumo pasado de sustancias elevó la impulsividad (TB 76,4 frente a 66,8; unipolar 90,7 frente '
                           'a 63,0); el antecedente de intento de suicidio no la modificó.'),
         ('Estado', 'Parcial. Grupos pequeños y desiguales, sin emparejar por edad ni por centro y sin control de la ansiedad o '
                    'la personalidad (E4).', ESTADO['Parcial'])],
        'BIS-11A por grupo (P1086, tabla 1)',
        [('Escala', 524), ('TB', 780), ('Unipolar', 860), ('Familiares', 950), ('Controles', 1050)],
        [['Total', '73,9', '67,4', '54,6', '53,2'],
         ['Motora', '26,1', '22,8', '19,7', '19,4'],
         ['Atencional', '21,1', '19,0', '19,8', '14,0'],
         ['No planificación', '26,6', '25,7', '15,0', '19,7']],
        [dict(title='Familiares', pill='E · P1086', body=[
            'Los familiares no afectados igualaron a los pacientes en impulsividad atencional y puntuaron menos que los '
            'controles en no planificación (p 0,02): los autores lo leen como vulnerabilidad atencional y protección.']),
         dict(title='Suicidio', pill='E · P1086', body=[
            'De los bipolares con datos, 13 de 41 habían intentado suicidarse; la impulsividad de cuestionario no los distinguió, '
            'como tampoco en el grupo unipolar (3 intentos de 25).']),
         dict(title='Lectura', pill='I', body=[
            'La impulsividad es un rasgo compartido por ambos polos y persistente fuera de los episodios; su relación con el '
            'consumo y la agresión se trata en la p. %d.' % pg_new('impulsud')])],
        'henna13')
    _extra(it, 405, 'Puntuación total del BIS-11A (P1086)',
           [('Bipolar (54)', 73.9, '73,9'), ('Unipolar (25)', 67.4, '67,4'),
            ('Familiares no afectados (14)', 54.6, '54,6'), ('Controles sanos (136)', 53.2, '53,2')],
           120.0, 330, RED,
           'Rango posible de 30 a 120. Los familiares procedían de un solo centro y eran mayores (edad media 49,9 años, frente '
           'a 35 a 37 en los demás grupos).',
           'henna13')
    return it


# ================================================================== Bagby et al. 1997
def bagby97(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cinco factores de personalidad: unipolar, bipolar y esquizofrenia (1997)', 'NOSOLOGÍA · RASGOS',
        'E · P1087 (transversal, 137 pacientes fuera de episodio con el inventario NEO, Psychiatry Research, 1997) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('akis06'), pg_new('persdis')),
        'El neuroticismo fue igual de alto en los tres diagnósticos; lo que separó al bipolar del unipolar fue la emotividad '
        'positiva, baja en el unipolar y normal en el bipolar.',
        'Diseño y resultados (P1087)',
        [('Muestra', 'Toronto y Hamilton: 62 unipolares recuperados (HRSD menor de 10 tras 5 a 12 semanas de tratamiento), 34 '
                     'bipolares eutímicos durante un mes o más y 41 esquizofrénicos en fase residual.'),
         ('Medida', 'NEO PI en los unipolares y NEO PI-R en los demás, puntuados sobre los 167 ítems comunes; facetas solo de '
                    'neuroticismo, extraversión y apertura.'),
         ('Neuroticismo', 'T de 62,5 en el unipolar, 59,3 en el bipolar y 66,3 en la esquizofrenia, sin diferencias: cerca de '
                          'una desviación típica sobre la norma en todos.'),
         ('Emoción positiva', 'Faceta E6: T de 41,8 en el unipolar frente a 49,4 en el bipolar (F 4,48; p < 0,01); más allá de la '
                              'HRSD residual, explica un 6 % más de varianza al separar ambos grupos.'),
         ('Estado', 'Parcial. Dos versiones del inventario según el grupo, reclutamientos de épocas distintas y sin controles '
                    'sanos propios, solo normas (E4).', ESTADO['Parcial'])],
        'Puntuaciones T por diagnóstico (P1087, tabla 2)',
        [('Dimensión', 524), ('Unipolar', 800), ('Bipolar', 920), ('Esquizofrenia', 1030)],
        [['Neuroticismo', '62,5', '59,3', '66,3'],
         ['Extraversión', '44,4', '48,2', '44,0'],
         ['Emociones positivas (E6)', '41,8', '49,4', '47,3'],
         ['Apertura', '52,3', '57,0', '48,8']],
        [dict(title='Apertura', pill='E · P1087', body=[
            'El bipolar puntuó más en apertura, pero la diferencia desapareció al controlar la educación y el nivel '
            'socioeconómico; la esquizofrenia quedó por debajo en sentimientos, acciones y valores.']),
         dict(title='Sin diferencia', pill='E · P1087', body=[
            'Ni la responsabilidad ni la amabilidad separaron al bipolar del unipolar; el unipolar solo fue más amable que el '
            'esquizofrénico.']),
         dict(title='Lectura', pill='I', body=[
            'Replica, según los autores, la baja emotividad positiva del unipolar descrita por Hirschfeld en 1986; el '
            'neuroticismo apunta a una vulnerabilidad general, no a un polo.'])],
        'bagby97')
    _extra(it, 405, 'Emociones positivas (E6), puntuación T (P1087)',
           [('Unipolar recuperado (62)', 41.8, '41,8'), ('Bipolar eutímico (34)', 49.4, '49,4'),
            ('Esquizofrenia residual (41)', 47.3, '47,3'), ('Media normativa', 50.0, '50')],
           70.0, 330, NAVY,
           'Puntuación T: media de 50 y desviación típica de 10 en la población normativa del inventario.',
           'bagby97')
    return it


# ================================================================== Jabben et al. 2014 (NESDA)
def jab14(n, part):
    _sync()
    it = _lamina(
        n, part, 'Autoimagen implícita y explícita: la cohorte NESDA (2014)', 'NOSOLOGÍA · RASGOS',
        'E · P1088 (transversal dentro de la cohorte NESDA, 1.722 participantes, Psychiatry Research, 2014) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('shap15'), pg_new('bagby97')),
        'La asociación automática del yo con «deprimido» es común a todos los trastornos afectivos; lo propio del bipolar es que '
        'no concuerda con lo que el paciente declara de sí mismo.',
        'Diseño y resultados (P1088)',
        [('Muestra', 'Cohorte NESDA de los Países Bajos a los dos años, con diagnóstico por CIDI: 387 controles, 1.236 '
                     'unipolares sin síntomas maníacos subumbral y 99 bipolares (86 TB I).'),
         ('Medida', 'Test de asociación implícita «yo/otro» con «deprimido/eufórico» y valoración explícita de las mismas '
                    'palabras; ajuste por edad, sexo y educación.'),
         ('Implícito', 'Los dos grupos bipolares mostraron una asociación más depresiva que los controles y no difirieron de los '
                       'unipolares en el mismo estado (F 50,37).'),
         ('Concordancia', 'La correlación entre lo implícito y lo explícito fue significativa en controles y unipolares y nula en '
                          'el bipolar remitido (r 0,01); frente al unipolar remitido, Z 3,52 (p < 0,001).'),
         ('Estado', 'Parcial. Diagnóstico solo por entrevista estructurada y pocos bipolares sintomáticos (32); el test mide '
                    'asociaciones, no esquemas (E4).', ESTADO['Parcial'])],
        'Autoimagen por grupo (P1088, tabla 1)',
        [('Grupo', 524), ('IAT (D)', 800), ('Explícita', 920), ('Discrepancia', 1030)],
        [['Controles (387)', '0,43', '2,87', '0,29'],
         ['Unipolar remitido (966)', '0,27', '1,81', '0,05'],
         ['Bipolar remitido (55)', '0,38', '1,73', '0,00'],
         ['Unipolar sintomático (270)', '0,08', '0,14', '0,61'],
         ['Bipolar sintomático (32)', '0,04', '0,51', '0,95']],
        [dict(title='Sintomáticos', pill='E · P1088', body=[
            'Con síntomas, el bipolar se valoró explícitamente peor de lo que indicaba su asociación implícita (discrepancia '
            '0,95 frente a 0,29 en controles; p < 0,001); frente al unipolar sintomático fue solo una tendencia (p 0,09).']),
         dict(title='Ajuste', pill='E · P1088', body=[
            'Al ajustar por la intensidad depresiva (IDS-SR) desaparecieron la diferencia implícita entre sintomáticos y '
            'remitidos y la explícita entre bipolares y unipolares sintomáticos.']),
         dict(title='Lectura', pill='I', body=[
            'Sugiere una autoimagen poco integrada en el bipolar; encaja con la mezcla de estilos de ambos polos descrita en '
            'jóvenes (p. %d).' % pg_new('shap15')])],
        'jab14')
    _extra(it, 401, 'Correlación entre autoimagen implícita y explícita (P1088)',
           [('Controles', 0.25, '0,25'), ('Unipolar remitido', 0.28, '0,28'), ('Bipolar remitido', 0.01, '0,01'),
            ('Unipolar sintomático', 0.35, '0,35'), ('Bipolar sintomático', 0.19, '0,19')],
           0.5, 330, TEAL,
           'Significativa en controles y unipolares, no en los bipolares. En el IAT y en la valoración explícita, un valor más '
           'alto indica una autoimagen menos depresiva.',
           'jab14', pitch=14.5)
    return it


# ================================================================== Dell'Osso et al. 2002
def dell02(n, part):
    _sync()
    it = _lamina(
        n, part, 'Conciencia de enfermedad según la fase: manía, mixta y depresión (2002)', 'NOSOLOGÍA · RASGOS',
        'E · P1089 (transversal, 177 ingresados con síntomas psicóticos, Pisa, Bipolar Disorders, 2002) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('jab14'), pg_new('mor20')),
        'Al alta de un episodio psicótico, el insight depende de la polaridad: la manía pura lo tiene peor que la mixta y que '
        'las depresiones, con valores próximos entre la depresión bipolar y la unipolar.',
        'Diseño y resultados (P1089)',
        [('Muestra', '55 manías, 62 manías mixtas, 30 depresiones bipolares y 30 depresiones unipolares, todas con síntomas '
                     'psicóticos (DSM-III-R, SCID-P), evaluadas la semana anterior al alta.'),
         ('Medida', 'Escala de Amador de falta de conciencia del trastorno mental (SUMD, de 1 a 5; más alto, peor insight) y '
                    'BPRS; MANCOVA con la GAF como covariable.'),
         ('Polaridad', 'La manía puntuó peor en conciencia del trastorno, del beneficio del tratamiento, de las consecuencias '
                       'sociales y de las malas relaciones.'),
         ('Síntomas', 'Ni el número ni el tipo de síntomas maníacos, incluida la grandiosidad, explicaron el insight; en la '
                      'manía, los delirios incongruentes explicaron el 17 % de la conciencia retrospectiva de las consecuencias '
                      'sociales.'),
         ('Estado', 'Parcial. Evaluadores no ciegos, sin escalas de manía ni de depresión y grupos desiguales; solo ingresados '
                    'psicóticos (E4).', ESTADO['Parcial'])],
        'Falta de conciencia actual, SUMD (P1089)',
        [('Dominio', 524), ('Manía', 800), ('Mixta', 880), ('Dep. TB', 960), ('Dep. UP', 1040)],
        [['Trastorno mental', '3,5', '2,9', '2,3', '2,1'],
         ['Beneficio del tratamiento', '3,4', '2,7', '2,3', '2,2'],
         ['Consecuencias sociales', '3,8', '2,7', '2,4', '1,9'],
         ['Delirios (sin diferencia)', '4,1', '3,8', '3,1', '3,3']],
        [dict(title='Pasado', pill='E · P1089', body=[
            'La conciencia de los delirios pasados siguió el mismo orden (4,0 en la manía, 3,7 en la mixta y 2,5 en ambas '
            'depresiones; p 0,022): la manía reconoce peor también lo ya vivido.']),
         dict(title='Hipótesis', pill='E · P1089', body=[
            'Los autores atribuyen la falta de relación con los síntomas a la persistencia de síntomas subsindrómicos en quien '
            'sale de una manía.']),
         dict(title='Lectura', pill='I', body=[
            'La manía mixta ocupa un lugar intermedio; para distinguir la depresión bipolar de la unipolar, el insight no '
            'aporta.'])],
        'dell02')
    _extra(it, 405, 'Funcionamiento global al alta, GAF (P1089)',
           [('Manía (55)', 28.3, '28,3'), ('Manía mixta (62)', 29.9, '29,9'),
            ('Depresión bipolar (30)', 31.4, '31,4'), ('Depresión unipolar (30)', 38.3, '38,3')],
           100.0, 330, PURPLE,
           'GAF de 0 a 100, medida en la semana previa al alta; entró como covariable al comparar el insight entre los grupos.',
           'dell02')
    return it


for _f in (mor20, shap15, henna13, bagby97, jab14, dell02):
    _f.nofix = True

PLACE = [('2', 'akis06', mor20), ('2', 'mor20', shap15), ('2', 'shap15', henna13), ('2', 'henna13', bagby97),
         ('2', 'bagby97', jab14), ('2', 'jab14', dell02)]
