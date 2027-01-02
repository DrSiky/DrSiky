"""Atlas v4.45 · psicopatología de la manía, lote 6: escalas de manía e hipomanía (P1011–P1018).

Seis láminas con la ficha común (pages48):
1. Escala de Beigel-Murphy (MSRS, P1011, 1971) y CARS-M (P1012, 1994), cap. 5, tras el cribado.
2. Umbral de gravedad y diferencia mínima de la YMRS en EMBLEM (P1013, 2013), cap. 5.
3. HCL-32 en español frente al MDQ (P1014, 2007), cap. 5, tras la fiabilidad del MDQ y la HCL-32.
4. Autoevaluación de la manía disfórica en EPIMAN (P1015, 2001), cap. 1, tras EPIMAN.
5. YMRS de padres y de clínicos en niños y adolescentes (P1016, 2003), cap. 7.
6. K-SADS-MRS (P1017, 2003) y P-GBI de 10 ítems (P1018, 2008), cap. 7.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Beigel et al. 1971 y Altman et al. 1994
def msrs71(n, part):
    _sync()
    it = _lamina(
        n, part, 'De la planta a la entrevista: MSRS (1971) y CARS-M (1994)', 'MANÍA · ESCALAS',
        'E · P1011 (13 ingresados, 1971) y P1012 (96 pacientes, 1994) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('scales'), pg_new('epiman')),
        'La MSRS nació de la observación de enfermería en planta; la CARS-M, de la SADS, con preguntas estandarizadas y un factor de '
        'psicosis aparte.',
        'Diseño y resultados (P1011, P1012)',
        [('MSRS', 'Escala de Beigel, Murphy y Bunney (NIMH): 26 ítems puntuados por enfermería tras un turno de 8 horas, frecuencia '
                  '(0–5) por intensidad (0–5); 13 pacientes, 6 de ellos en manía o hipomanía.'),
         ('Validez', 'Correlación intraclase entre enfermeras de 0,86 a 0,996; 22 de 25 ítems se correlacionaron con la escala global '
                     'de los psiquiatras. No lo hicieron los dos ítems depresivos ni el de aseo.'),
         ('CARS-M', 'Altman y cols.: 15 ítems tomados de la SADS (14 de 0 a 5 y uno de 0 a 4), con preguntas estandarizadas, en 15–30 '
                    'minutos; 96 pacientes de cuatro diagnósticos, antes y después del tratamiento.'),
         ('Fiabilidad', 'Correlación intraclase media de 0,81 por paciente y de 0,93 en el total (YMRS: 0,78 y 0,84); test-retest de '
                        '0,78 a 0,95; correlación con la YMRS de 0,94.'),
         ('Estado', 'Parcial. Muestras pequeñas de un solo centro; en la CARS-M los puntos de corte se derivaron de solo 32 maníacos '
                    '(E4).', ESTADO['Parcial'])],
        'Factores de la CARS-M por diagnóstico, media basal (P1012, tabla 3)',
        [('Grupo', 524), ('n', 790), ('Manía', 890), ('Psicosis', 1010)],
        [['TB, episodio maníaco o mixto', '32', '22,59', '5,31'],
         ['Esquizoafectivo', '14', '8,71', '9,00'],
         ['Esquizofrenia', '24', '4,13', '8,92'],
         ['Depresión mayor', '26', '2,77', '1,12']],
        [dict(title='Seis ítems de cambio', pill='E · P1011', body=[
            'En los seis maníacos, los ítems que mejor siguieron la gravedad fueron moverse de un sitio a otro, mal juicio, '
            'distraibilidad, actividad, ira y saltar de un tema a otro (r de 0,85 a 0,92).']),
         dict(title='Cortes de la CARS-M', pill='E · P1012', body=[
            'Factor de manía: 0–7 ausente o dudosa, 8–15 leve, 16–25 moderada, 26 o más grave. De los 32 maníacos, el 9,4 % fue '
            'leve, el 62,5 % moderado y el 28,1 % grave; de los 64 restantes, el 81,3 % no tenía manía.']),
         dict(title='Lectura', pill='I', body=[
            'La escala de Beigel-Murphy, en su versión francesa, fue la del clínico en EPIMAN (p. %d). La CARS-M separa la psicosis '
            'de la manía; en la YMRS ambas suman en un único total.' % pg_new('epiman')])],
        'msrs71')
    _extra(it, 405, 'MSRS: correlación de cada ítem con la escala global de los psiquiatras, r (P1011)',
           [('Distraibilidad', 0.928, '0,93'), ('Mal juicio', 0.924, '0,92'), ('Saltar de un tema a otro', 0.922, '0,92'),
            ('Discute', 0.916, '0,92'), ('Parece alegre', 0.598, '0,60'), ('Descuido del aseo', 0.217, '0,22')],
           1.0, 330, TEAL,
           'Trece pacientes; los ítems depresivos y el de aseo no fueron significativos. El total correlacionó en torno a 0,96.',
           'msrs71', pitch=14.5)
    return it


# ================================================================== Lukasiewicz et al. 2013
def ymrs25(n, part):
    _sync()
    it = _lamina(
        n, part, 'YMRS: umbral de gravedad y diferencia mínima (EMBLEM, 2013)', 'MANÍA · ESCALAS',
        'E · P1013 (3.255 pacientes en manía o estado mixto, cohorte EMBLEM, 2013) | I · el estado lo asigna el atlas | relación con '
        'pp. %d y %d' % (pg_new('msrs71'), pg_new('scales')),
        'Una YMRS de 25 o más señala al paciente al menos «notablemente enfermo»; un punto de la CGI-BP de manía equivale a unos 6,6 '
        'puntos de YMRS.',
        'Diseño y resultados (P1013)',
        [('Muestra', 'EMBLEM: estudio observacional en 14 países europeos (2002–2004) de la manía o el estado mixto agudos; 3.255 con '
                     'YMRS y CGI-BP basales, edad media de 44,7 años, 55,6 % mujeres y 60,6 % ambulatorios.'),
         ('Método', 'Curva ROC frente a una CGI-BP de manía de 5 o más en una mitad aleatoria (1.628) y validación en la otra '
                    '(1.627); regresión lineal de la YMRS sobre la CGI-BP basal.'),
         ('Basal', 'YMRS media de 26,4 (DE 9,9) y CGI-BP de 4,8; el 61,7 % tenía una CGI-BP de 5 o más, el 74,1 % una YMRS de 20 o '
                   'más y el 55,4 % de 25 o más.'),
         ('Resultado', 'Área bajo la curva de 0,833. Umbral de 25: VPP 0,832, VPN 0,659 y precisión 0,754; en la mitad de '
                       'validación, 0,825, 0,632 y 0,739. Pendiente de 6,6 puntos por punto de CGI.'),
         ('Estado', 'Parcial. Diferencia mínima estimada solo con datos basales y transversales, sin pacientes con CGI-BP de 1 o 2; '
                    'estudio de Lilly (E4).', ESTADO['Parcial'])],
        'Rendimiento de cada punto de corte de la YMRS (P1013, tabla 2)',
        [('YMRS', 524), ('VPP', 700), ('VPN', 810), ('Sensib.', 920), ('Especif.', 1030)],
        [['40', '0,994', '0,429', '0,156', '0,998'],
         ['30', '0,900', '0,554', '0,535', '0,907'],
         ['25', '0,832', '0,659', '0,750', '0,761'],
         ['22', '0,771', '0,725', '0,855', '0,600'],
         ['20', '0,746', '0,776', '0,906', '0,515'],
         ['10', '0,631', '0,889', '0,993', '0,088']],
        [dict(title='El umbral de los ensayos', pill='E · P1013', body=[
            'Con 20, el criterio habitual de inclusión en los ensayos, el 74,6 % de los incluidos estaría al menos notablemente '
            'enfermo; las medias basales de los ensayos con antipsicóticos atípicos (28–32) superan el umbral de 25.']),
         dict(title='Gravedad y clínica', pill='E · P1013', body=[
            'Con 25 o más hubo más psicosis (55,1 frente a 20,3 %), más ingresos involuntarios (44,9 frente a 21,7 %) y peor '
            'adherencia, y menos ciclación rápida (13,8 frente a 21,2 %).']),
         dict(title='Lectura', pill='I', body=[
            'Los 6,6 puntos son una media poblacional que los autores piden confirmar con datos longitudinales; no sirven como '
            'criterio de respuesta individual.'])],
        'ymrs25')
    _extra(it, 405, 'YMRS media según la gravedad global y a las 12 semanas (P1013)',
           [('CGI-BP de manía < 5 (1.247)', 19.6, '19,6'), ('CGI-BP de manía 5 o más (2.008)', 30.7, '30,7'),
            ('Toda la cohorte, basal', 26.4, '26,4'), ('Toda la cohorte, 12 semanas', 6.4, '6,4')],
           40.0, 330, RED,
           'Rangos basales de 0 a 44 en el grupo menos grave y de 7 a 60 en el más grave (figura 1). La CGI-BP de manía bajó de 4,8 '
           'a 2,2 en 12 semanas.',
           'ymrs25', pitch=14.5)
    return it


# ================================================================== Vieta et al. 2007
def hcl32es(n, part):
    _sync()
    it = _lamina(
        n, part, 'HCL-32 en español frente al MDQ (EDHIPO, 2007)', 'NOSOLOGÍA · CRIBADO',
        'E · P1014 (236 participantes de 15 centros españoles, 2007) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('troger26'), pg_new('scales')),
        'Con 14 respuestas afirmativas, la HCL-32 detectó a ocho de cada diez bipolares estables; fue más sensible y menos '
        'específica que el MDQ.',
        'Diseño y resultados (P1014)',
        [('Muestra', '62 TB I, 56 TB II, 58 depresiones mayores y 60 controles sanos, eutímicos (YMRS de 6 o menos, HDRS-17 de 8 o '
                     'menos), de consultas de 15 hospitales (2004–2005); 226 repitieron a las cuatro semanas.'),
         ('Fiabilidad', 'Alfa de Cronbach de 0,94 (MDQ, 0,90); test-retest de 0,90, y de 0,92 sin los 48 que cambiaron o sufrieron '
                        'acontecimientos vitales (MDQ, 0,93).'),
         ('Rendimiento', 'Área bajo la curva de 0,92. Con 14 o más, sensibilidad 0,85 y especificidad 0,79; con 15, especificidad '
                         '0,83 con igual sensibilidad. Para el TB II solo, 0,78 y 0,79.'),
         ('MDQ', 'IC 95 % del MDQ: sensibilidad de 0,51 a 0,69 y especificidad de 0,94 a 0,99; los valores de la HCL-32 quedan '
                 'fuera de ambos. Correlación entre las dos escalas de 0,84.'),
         ('Estado', 'Parcial. Pacientes estables con diagnóstico establecido y muchos bipolares, lo que favorece el rendimiento; no '
                    'separa TB I y TB II. Financiado por GSK (E4).', ESTADO['Parcial'])],
        'Respuestas afirmativas y factores, por grupo, media (P1014, tablas 2 y 4)',
        [('Grupo', 524), ('Total (DE)', 770), ('Factor 1', 900), ('Factor 2', 1010)],
        [['TB I (62)', '21,2 (5,6)', '11,9', '6,7'],
         ['TB II (55)', '19,3 (6,2)', '11,5', '5,6'],
         ['Depresión mayor (57)', '8,6 (6,6)', '5,8', '2,2'],
         ['Controles (60)', '6,6 (6,1)', '5,2', '0,8']],
        [dict(title='Dos factores', pill='E · P1014', body=[
            'Energía-actividad (14 ítems: energía, confianza, sociabilidad, ideas, habla) y desinhibición-riesgo (12: menos sueño, '
            'gasto, riesgos, irritabilidad, distraibilidad, café, tabaco y alcohol); 44,5 % de la varianza.']),
         dict(title='Falsos positivos', pill='E · P1014', body=[
            'El 26 % de los unipolares y el 15 % de los controles puntuaron 14 o más; los autores lo leen como falsos positivos o '
            'como hipomanía blanda en depresiones «unipolares».']),
         dict(title='Lectura', pill='I', body=[
            'La HCL-32 sirve para sospechar, no para confirmar: el 26 %% de los unipolares y el 15 %% de los '
            'controles dieron positivo (P1014). Su estabilidad en bipolares, en la p. %d.' % (pg_new('troger26'))])],
        'hcl32es')
    _extra(it, 405, 'HCL-32 española: sensibilidad y especificidad (P1014)',
           [('Sensibilidad, 14 o más', 0.85, '0,85'), ('Especificidad, 14 o más', 0.79, '0,79'),
            ('Especificidad, 15 o más', 0.83, '0,83'), ('Sensibilidad para el TB II', 0.78, '0,78')],
           1.0, 330, TEAL,
           'Todos los bipolares frente a depresiones y controles, salvo la última barra (TB II frente a depresiones y controles).',
           'hcl32es', pitch=14.5)
    return it


# ================================================================== Hantouche et al. 2001
def mvas01(n, part):
    _sync()
    it = _lamina(
        n, part, 'EPIMAN: la manía disfórica vista por el paciente (2001)', 'MANÍA · DIMENSIONES',
        'E · P1015 (104 maníacos ingresados en Francia, 2001) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('epiman'), pg_new('fagmix')),
        'En la autoevaluación, el maníaco disfórico se sitúa más cerca del polo depresivo en cinco de siete factores; el '
        'temperamento depresivo atenúa la manía.',
        'Diseño y resultados (P1015)',
        [('Muestra', '104 ingresados consecutivos por manía DSM-IV en cuatro centros universitarios franceses (23 psiquiatras); '
                     '65,4 % mujeres, edad media de 42,9 años; el 90 % con TB recurrente.'),
         ('Escala', 'Escalas analógicas múltiples de Ahearn y Carroll (MVAS-BP, 26 ítems), autoaplicadas en la fase aguda, de 0 '
                    '(polo depresivo) a 100 (polo maníaco); gravedad clínica con la escala de Beigel-Murphy.'),
         ('Disforia', 'Dos o más síntomas depresivos según los criterios de McElroy, sin sueño ni agitación: 37 pacientes '
                      '(35,5 %); la HAM-D se puntuó también sin esos tres ítems.'),
         ('Temperamento', 'Evaluado al ceder la manía: el depresivo se correlacionó con expansividad (−0,33), activación (−0,30), '
                          'desinhibición social (−0,33) y ansiedad-depresión (0,39).'),
         ('Estado', 'Parcial. Transversal y correlacional, sin validación longitudinal; definición amplia de disforia y autores de '
                    'Sanofi (E4).', ESTADO['Parcial'])],
        'Factores autoevaluados: manía pura frente a disfórica (P1015, tabla 1)',
        [('Factor', 524), ('Pura (67)', 800), ('Disfórica (37)', 920), ('p', 1060)],
        [['F1 Expansividad', '414', '339', '0,001'],
         ['F2 Activación', '609', '508', '0,0001'],
         ['F3 Aceleración psicomotora', '287', '249', '0,004'],
         ['F4 Ansiedad-depresión', '187', '120', '0,0001'],
         ['F5 Desinhibición social', '215', '171', '0,0001'],
         ['F6 Sueño', '56', '54', '0,70']],
        [dict(title='Sexo', pill='E · P1015', body=[
            'Las mujeres puntuaron más hacia lo depresivo en ansiedad-depresión (150 frente a 186; p = 0,02) y los varones, más '
            'alto en desinhibición social (214 frente a 191; p = 0,04).']),
         dict(title='Carroll y Klein', pill='E · P1015', body=[
            'Las cuatro dimensiones del modelo también separaron los subtipos, más bajas en la disfórica: recompensa consumatoria '
            '494 frente a 395 y dolor central 480 frente a 353.']),
         dict(title='Lectura', pill='I', body=[
            'El paciente reconoce lo depresivo de su manía mixta, que una entrevista apresurada puede pasar por alto. Factores del '
            'clínico y del paciente, en la p. %d.' % pg_new('epiman')])],
        'mvas01')
    _extra(it, 405, 'Temperamento y factores autoevaluados, |r| (P1015, tablas 3 y 4)',
           [('Depresivo y dolor central', 0.43, '0,43'), ('Depresivo y ansiedad-depresión', 0.39, '0,39'),
            ('Depresivo y recompensa consumatoria', 0.38, '−0,38'), ('Hipertímico y presión psicomotora', 0.32, '0,32'),
            ('Hipertímico y sueño', 0.31, '0,31')],
           0.6, 330, PURPLE,
           'Correlaciones significativas (p ≤ 0,01). Los temperamentos ciclotímico e irritable no se correlacionaron con ninguna '
           'dimensión. F7 (ira): 47 en ambos subtipos.',
           'mvas01', pitch=14.5)
    return it


# ================================================================== Youngstrom et al. 2003
def ymrspar(n, part):
    _sync()
    it = _lamina(
        n, part, 'YMRS en niños y adolescentes: padres frente a clínicos (2003)', 'INFANCIA · DIAGNÓSTICO',
        'E · P1016 (117 jóvenes de 5 a 17 años, 2003) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('ymrsyouth'), pg_new('bpnosyouth')),
        'Los padres puntúan unos seis puntos más que el clínico, sobre todo en irritabilidad y agresividad; la versión del clínico '
        'discrimina mejor y la de los padres no le añade información.',
        'Diseño y resultados (P1016)',
        [('Muestra', '117 jóvenes de un centro Stanley de Cleveland, edad media de 12,4 años, con K-SADS: 39 TB I, 19 otros TB, 31 '
                     'depresiones, 18 trastornos de conducta disruptiva y 10 sin estos diagnósticos.'),
         ('Escalas', 'YMRS del clínico sobre la última semana (alfa 0,90) y versión para padres de Gracious, autoaplicada en unos '
                     'cinco minutos (alfa 0,72). El 76,9 % de los TB I tenía también TDAH.'),
         ('Acuerdo', 'Correlación padres-clínico de 0,65 en el total (mediana de 0,44 por ítem); los padres puntuaron 6,2 puntos '
                     'más: irritabilidad 3,86 frente a 2,19 y agresividad 3,44 frente a 1,95.'),
         ('Discriminación', 'Área bajo la curva para cualquier TB frente al resto de 0,85 con los padres y de 1,00 con el clínico; '
                            'los padres no añadieron nada a la puntuación del clínico.'),
         ('Estado', 'Parcial. El mismo evaluador hizo la K-SADS y la YMRS, sin ciego, con muchos bipolares y evaluadores expertos: '
                    'los autores lo llaman el mejor escenario posible (E4).', ESTADO['Parcial'])],
        'YMRS total por grupo diagnóstico, media (P1016, tabla 2)',
        [('Grupo', 524), ('n', 800), ('Padres', 890), ('Clínico', 1010)],
        [['TB I', '39', '25,40', '26,82'],
         ['Otros TB', '19', '20,21', '14,58'],
         ['Conducta disruptiva', '18', '13,44', '0,16'],
         ['Depresión', '31', '11,11', '0,89'],
         ['Sin estos diagnósticos', '10', '10,75', '0,00']],
        [dict(title='Puntos de corte', pill='E · P1016', body=[
            'Para cualquier TB frente al resto, el corte más eficiente de los padres fue 17 (sensibilidad 0,79, especificidad 0,78); '
            '27 o más dio una especificidad de 0,98, y de 0 a 2 descarta la manía con gran exactitud.']),
         dict(title='Ítems que separan', pill='E · P1016', body=[
            'La actividad motora, la presión del habla y el interés sexual fueron los ítems que más información propia aportaron '
            'para separar el espectro bipolar de los demás diagnósticos.']),
         dict(title='Lectura', pill='I', body=[
            'La irritabilidad que refieren los padres es poco específica. La versión de padres se generaliza mejor que la del '
            'clínico experto, casi perfecta por el diseño. Adolescentes deprimidos, en la p. %d.' % pg_new('ymrsyouth')])],
        'ymrspar')
    _extra(it, 405, 'Diferencia por ítem entre padres y clínico, puntos (P1016, tabla 1)',
           [('Irritabilidad', 1.67, '1,67'), ('Agresividad', 1.48, '1,48'), ('Introspección', 0.83, '0,83'),
            ('Aspecto', 0.71, '0,71'), ('Contenido', 0.56, '0,56'), ('Habla', 0.45, '0,45')],
           2.0, 330, PURPLE,
           'Total de 17,68 en los padres frente a 11,49 en el clínico (p < 0,00005). La actividad motora no difirió (1,46 frente a '
           '1,45).',
           'ymrspar', pitch=14.5)
    return it


# ================================================================== Axelson et al. 2003 y Youngstrom et al. 2008
def pedmrs(n, part):
    _sync()
    it = _lamina(
        n, part, 'Dos escalas pediátricas: K-SADS-MRS (2003) y P-GBI-10 (2008)', 'INFANCIA · DIAGNÓSTICO',
        'E · P1017 (45 pacientes con TB, 2003) y P1018 (637 jóvenes, 2008) | I · el estado lo asigna el atlas | relación con pp. %d '
        'y %d' % (pg_new('ymrspar'), pg_new('vmcyc')),
        'Una entrevista que mide la gravedad en jóvenes ya diagnosticados y un cuestionario breve para padres que orienta la '
        'sospecha; la euforia distingue más que la irritabilidad.',
        'Diseño y resultados (P1017, P1018)',
        [('K-SADS-MRS', 'Pittsburgh: 13 ítems de 1 a 6 (diez de manía de la K-SADS-P, alucinaciones, delirios y uno nuevo de '
                        'labilidad), total de 0 a 64; dos muestras de 22 y 23 jóvenes con TB, de 5 a 18 años.'),
         ('Resultados', 'Correlación intraclase de 0,97 y alfa de 0,94; con 12 o más, sensibilidad 0,87 y especificidad 0,81 en la '
                        'segunda muestra. Los respondedores bajaron 15,6 puntos; los no respondedores, 0,3.'),
         ('P-GBI-10', 'Cleveland: de los 73 ítems del inventario de conducta general para padres se eligieron los 10 que más '
                      'separaban TB de no TB; 637 jóvenes de 5 a 17 años, el 46 % con algún TB por K-SADS.'),
         ('Resultados', 'Alfa de 0,92 y correlación de 0,95 con la escala hipomaníaca de 28 ítems; área bajo la curva de 0,856 '
                        '(frente a 0,832), de 0,82 frente al TDAH y de 0,85 frente a la depresión unipolar.'),
         ('Estado', 'Parcial. K-SADS-MRS: muestras pequeñas, casi solo bipolares, sin test-retest. P-GBI-10: ítems analizados '
                    'dentro del cuestionario largo, en un centro con mucha bipolaridad (E4).', ESTADO['Parcial'])],
        'Razones de verosimilitud del P-GBI-10 por tramo (P1018, tabla 4)',
        [('Puntuación', 524), ('Riesgo', 690), ('RV', 850), ('Sensib.', 940), ('Especif.', 1040)],
        [['0', 'Muy bajo', '0,01', '100 %', '0 %'],
         ['1 a 4,9', 'Bajo', '0,16', '100 %', '21 %'],
         ['5 a 9,9', 'Bajo a neutro', '0,56', '94 %', '54 %'],
         ['10 a 14,9', 'Neutro', '1,55', '78 %', '78 %'],
         ['15 a 17,9', 'Alto', '2,67', '56 %', '90 %'],
         ['18 a 30', 'Muy alto', '7,25', '39 %', '95 %']],
        [dict(title='Lo que ven los padres', pill='E · P1018', body=[
            'La euforia aparece en ocho de los diez ítems; la irritabilidad, en tres, siempre unida a un ánimo elevado o deprimido. '
            'Ningún ítem depresivo ni de grandiosidad estuvo entre los mejores.']),
         dict(title='Prevalencia', pill='E · P1018', body=[
            'Con una prevalencia de TB del 13 %, una puntuación de 18 o más solo da un valor predictivo positivo del 51 %; por '
            'debajo de esa prevalencia, la mayoría de los positivos no tiene un TB.']),
         dict(title='Lectura', pill='I', body=[
            'La K-SADS-MRS mide gravedad y cambio en quien ya tiene el diagnóstico; el P-GBI-10 orienta la sospecha. En la tabla, '
            'sensibilidad y especificidad corresponden al límite inferior de cada tramo.'])],
        'pedmrs')
    _extra(it, 405, 'K-SADS-MRS: correlación de cada ítem con el total, r (P1017)',
           [('Actividad aumentada', 0.94, '0,92–0,94'), ('Energía inusual', 0.89, '0,87–0,89'), ('Ánimo elevado', 0.85, '0,84–0,85'),
            ('Alucinaciones', 0.68, '0,55–0,68'), ('Irritabilidad', 0.64, '0,55–0,64')],
           1.0, 330, TEAL,
           'Rango entre los dos evaluadores; la barra marca el valor alto. Los delirios no se correlacionaron con el total (−0,06 a '
           '0,03).',
           'pedmrs', pitch=14.5)
    return it


for _f in (msrs71, ymrs25, hcl32es, mvas01, ymrspar, pedmrs):
    _f.nofix = True

PLACE = [('5', 'troger26', hcl32es), ('5', 'hcl32es', msrs71), ('5', 'msrs71', ymrs25), ('1', 'epiman', mvas01),
         ('7', 'ymrsyouth', ymrspar), ('7', 'ymrspar', pedmrs)]
