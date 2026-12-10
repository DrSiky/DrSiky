"""Atlas v4.62 · curso de las fases y polaridad dominante, lote 1: polaridad predominante (P1098–P1102).

Cinco láminas con la ficha común (pages48), en el cap. 6 tras polcohorts: metaanálisis de prevalencia y correlatos
(P1098, 2024), revisión sistemática del especificador (P1099, 2014), revisión de alcance de definiciones e índice de
polaridad (P1100, 2019), tendencia mixta (P1101, 2023) y estadio y polaridad en Bipolar CHOICE (P1102, 2021).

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


# ================================================================== Bartoli et al. 2024
def bartoli24(n, part):
    _sync()
    it = _lamina(
        n, part, 'Polaridad predominante: metaanálisis de prevalencia y correlatos (2024)', 'CURSO · POLARIDAD VI',
        'E · P1098 (revisión sistemática y metaanálisis, 28 estudios con la regla de Colom, BJPsych Open, 2024) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('polcohorts'), pg_new('firstep')),
        'Con la regla de los dos tercios, un 30 % de los pacientes tiene polaridad maníaca y un 28,5 % depresiva; el reparto se '
        'invierte entre Europa y Asia.',
        'Diseño y resultados (P1098)',
        [('Búsqueda', 'Protocolo registrado (OSF); Embase, PubMed, PsycInfo y Emcare hasta el 8 de diciembre de 2023. Solo '
                      'estudios con la regla de Colom (dos tercios de los episodios vitales de un polo) y al menos diez '
                      'pacientes por grupo.'),
         ('Muestra', '28 estudios de 12 países publicados entre 2009 y 2023; 24 aportan prevalencias (7.381 pacientes). '
                     'Correlatos con al menos cinco estudios de muestras no solapadas.'),
         ('Prevalencia', 'Maníaca 30,0 % (23,1–37,4) y depresiva 28,5 % (23,7–33,7), sin diferencia global. En Europa '
                         'predomina la depresiva (33,2 frente a 20,1 %); en Asia, la maníaca (52,7 frente a 20,5 %).'),
         ('Sin diferencias', 'Estudios, paro, duración de la enfermedad, primer episodio mixto, ciclación rápida, ingresos, '
                             'consumo de alcohol o drogas y antecedentes familiares de TB, de trastorno afectivo o de suicidio.'),
         ('Estado', 'Apoyada para el sexo, la edad de inicio y los intentos de suicidio (calidad alta); el resto es de calidad '
                    'moderada o baja por heterogeneidad o imprecisión (E2).', ESTADO['Apoyada'])],
        'Correlatos de cada polaridad (P1098)',
        [('Correlato', 524), ('Efecto (IC 95 %)', 790), ('k', 960), ('Calidad', 1040)],
        [['Maníaca: primer episodio maníaco', 'OR 13,54 (5,83–31,46)', '8', 'moderada'],
         ['Maníaca: TB I', 'OR 4,82 (2,27–10,24)', '12', 'moderada'],
         ['Maníaca: sexo masculino', 'OR 1,39 (1,10–1,76)', '19', 'alta'],
         ['Maníaca: inicio más precoz', '−1,57 años', '13', 'alta'],
         ['Depresiva: primer episodio depresivo', 'OR 12,09 (6,38–22,90)', '9', 'moderada'],
         ['Depresiva: intentos de suicidio', 'OR 2,09 (1,49–2,93)', '10', 'alta']],
        [dict(title='Más correlatos', pill='E · P1098', body=[
            'La maníaca se asoció además a menor edad (3,2 años) y a psicosis (OR 1,56, calidad baja); la depresiva, a un episodio '
            'más de media y a vivir en pareja (OR 1,98, calidad baja).']),
         dict(title='Geografía', pill='E · P1098', body=[
            'Los autores atribuyen la inversión entre Europa y Asia a factores genéticos, culturales y ambientales, a la distinta '
            'proporción de TB I y TB II y al acceso desigual a la atención durante la depresión.']),
         dict(title='Lectura', pill='I', body=[
            'Sumadas, las dos polaridades definidas abarcan algo menos de seis de cada diez pacientes. El dato más útil es la '
            'concordancia con el polo del primer episodio (p. %d).' % pg_new('firstep')])],
        'bartoli24')
    _extra(it, 401, 'Prevalencia ponderada por región (P1098, tabla 2)',
           [('Europa: maníaca (k 13)', 20.1, '20,1 %'), ('Europa: depresiva', 33.2, '33,2 %'),
            ('Asia: maníaca (k 5)', 52.7, '52,7 %'), ('Asia: depresiva', 20.5, '20,5 %'),
            ('Sudamérica: maníaca (k 4)', 42.7, '42,7 %'), ('Sudamérica: depresiva', 23.7, '23,7 %')],
           60.0, 330, PURPLE,
           'En Sudamérica la diferencia no fue significativa (P 0,11), con solo 568 pacientes.',
           'bartoli24', pitch=14.5)
    return it


# ================================================================== Carvalho et al. 2014
def carv14(n, part):
    _sync()
    it = _lamina(
        n, part, 'Polaridad predominante como especificador: revisión sistemática (2014)', 'CURSO · POLARIDAD VII',
        'E · P1099 (revisión sistemática de 19 estudios originales hasta octubre de 2013, Journal of Affective Disorders, '
        '2014) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('polarity5'), pg_old(131)),
        'Una polaridad definida aparece en la mitad de los pacientes; la maníaca domina en muestras de TB I y la depresiva en las '
        'que incluyen TB II.',
        'Diseño y resultados (P1099)',
        [('Historia', 'Leonhard (1963, 117 pacientes) describió curso con coloración maníaca, depresiva o equilibrada; Angst '
                      '(1978, 95 pacientes seguidos de 1959 a 1975) distinguió los tipos MD nuclear, Dm y Md.'),
         ('Búsqueda', 'MEDLINE, EMBASE y Web of Science hasta el 6 de octubre de 2013, sin límite de idioma; estudios con 70 '
                      'o más pacientes. De 1.808 títulos se revisaron 54 textos completos y se incluyeron 19 estudios.'),
         ('Definiciones', 'Unos estudios usan «más episodios de un polo»; otros, la regla de dos tercios de Colom. En 928 '
                          'pacientes con TB I, ampliar al 50 % clasificó a más pacientes sin mejorar los correlatos.'),
         ('Tratamiento', 'En un ensayo de olanzapina, olanzapina-fluoxetina o placebo (788 deprimidos), la polaridad maníaca '
                         'predijo más respuesta; en 604 pacientes, el tratamiento real seguía la polaridad.'),
         ('Estado', 'Parcial. Sin metaanálisis, con definiciones dispares, estudios casi siempre retrospectivos y sin datos '
                    'genéticos ni de biomarcadores (E2).', ESTADO['Parcial'])],
        'Prevalencia en los 19 estudios (P1099)',
        [('Medida', 524), ('Rango', 840), ('Mediana', 1000)],
        [['Alguna polaridad definida', '42,4–71,8 %', '52,7 %'],
         ['Polaridad depresiva', '17,0–34,1 %', '21,4 %'],
         ['Polaridad maníaca', '12,4–55,0 %', '26,0 %']],
        [dict(title='Polaridad depresiva', pill='E · P1099', body=[
            'Se asocia a inicio depresivo, más años hasta el diagnóstico, TB II, intentos de suicidio, más episodios mixtos y '
            'melancolía. Al sumar los mixtos, el RR de actos suicidas pasó de 2,48 a 4,62.']),
         dict(title='Polaridad maníaca', pill='E · P1099', body=[
            'Se asocia a inicio más precoz, primer episodio maníaco o psicótico y consumo de sustancias anterior al primer '
            'episodio. No difiere en comorbilidad de ejes I y II, TOC ni, en general, ciclación rápida.']),
         dict(title='Lectura', pill='I', body=[
            'Choca con el seguimiento semanal de Judd, donde domina la depresión en TB I y II: la polaridad cuenta episodios y '
            'deja fuera la morbilidad subsindrómica. El DSM-5 no la incluyó.'])],
        'carv14')
    _extra(it, 405, 'Curso en 117 pacientes de Leonhard, 1963 (P1099)',
           [('Coloración maníaca predominante', 17.9, '17,9 %'), ('Coloración depresiva predominante', 25.6, '25,6 %'),
            ('Ambos polos por igual', 56.4, '56,4 %')],
           60.0, 330, TEAL,
           'Angst (1978) halló en el tipo Md más muertes cardiovasculares y en el componente depresivo, más suicidios (2013).',
           'carv14')
    return it


# ================================================================== Pal 2019
def pal19(n, part):
    _sync()
    it = _lamina(
        n, part, 'Barcelona, Harvard e índice de polaridad: revisión de alcance (2019)', 'CURSO · POLARIDAD VIII',
        'E · P1100 (revisión de alcance de 17 estudios originales, un autor, Indian Journal of Psychological Medicine, 2019) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('polcohorts'), pg_old(131)),
        'La regla de Barcelona deja sin polaridad a casi la mitad de los pacientes; la de Harvard clasifica a más, pero es menos '
        'estable. La cifra cambia con la regla y el país.',
        'Definiciones y hallazgos (P1100)',
        [('Barcelona', 'Propuesta estricta de Colom (2006): dos tercios de los episodios vitales de un polo. Con tres episodios '
                       'maníacos y uno depresivo, la polaridad es maníaca; sin mayoría de dos tercios, indeterminada.'),
         ('Harvard', 'Propuesta laxa: basta la mayoría simple de episodios de un polo. Clasifica a más pacientes, pero con '
                     'menos estabilidad diagnóstica y sin mejorar la información pronóstica.'),
         ('Mixtos', 'Unos estudios los cuentan en el denominador sin asignarlos a ningún polo; otros los suman a los episodios '
                    'de tipo maníaco. El especificador de rasgos mixtos del DSM-5 obliga a asignar un polo.'),
         ('Hallazgos', 'En 55 eutímicos, la polaridad maníaca rindió peor en atención alternante, fluidez verbal y memoria '
                       'diferida. En 9.619 ingresados de Taiwán, la depresiva tuvo más estacionalidad.'),
         ('Estado', 'Marco. Un solo autor, solo PubMed y artículos en inglés accesibles, sin evaluación de calidad; útil como '
                    'mapa de definiciones (E6).', ESTADO['Marco'])],
        'Reparto de polaridades en cuatro muestras (P1100, P1101)',
        [('Muestra', 524), ('n', 820), ('Maníaca', 920), ('Depresiva', 1040)],
        [['India, TB I (Rangappa 2016)', '285', '79,3 %', '13,7 %'],
         ['Alemania, TB I y II (Volkert 2014)', '336', '13,7 %', '50,3 %'],
         ['Barcelona, con polaridad (Colom 2006)', '224', '39,7 %', '60,3 %'],
         ['Barcelona, TB I y II (Fico 2023)', '701', '19,3 %', '18,8 %']],
        [dict(title='Índice de polaridad', pill='E · P1100', body=[
            'Cociente entre el NNT para prevenir depresión y el NNT para prevenir manía. En 604 pacientes, la polaridad maníaca '
            'recibía fármacos de índice mayor; en Alemania no hubo diferencia.']),
         dict(title='Límites del índice', pill='E · P1100', body=[
            'No se calcula cuando un NNT es negativo, como el de la paliperidona en la depresión, ni distingue un fármaco eficaz '
            'en ambos polos de otro ineficaz en los dos.']),
         dict(title='Lectura', pill='I', body=[
            'La India y Alemania dan repartos opuestos con la misma regla. Antes de usar la polaridad para elegir el '
            'mantenimiento hay que saber qué regla y qué población la definen.'])],
        'pal19')
    _extra(it, 405, 'Sin polaridad definida con la regla de Barcelona (P1100, P1101)',
           [('Barcelona, 701 (2023)', 61.9, '61,9 %'), ('Cinco centros, 928 TB I (2012)', 47.3, '47,3 %'),
            ('Alemania, 336 (2014)', 36.0, '36,0 %'), ('India, 285 TB I (2016)', 7.0, '7,0 %')],
           70.0, 330, NAVY,
           'Porcentajes de indeterminados calculados como el resto de cada reparto publicado.',
           'pal19')
    return it


# ================================================================== Fico et al. 2023
def fico23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tendencia mixta: integrar los episodios mixtos en la polaridad (2023)', 'CURSO · POLARIDAD IX',
        'E · P1101 (transversal de una cohorte de 701 eutímicos, Hospital Clínic de Barcelona, Journal of Clinical Medicine, '
        '2023) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('mixsubtypes'), pg_new('polarity5')),
        'La tendencia mixta es la fracción de episodios mixtos sobre el total; por encima de 0,228 define un fenotipo mixto, '
        'que cae casi siempre en la polaridad indeterminada.',
        'Diseño y resultados (P1101)',
        [('Muestra', '701 pacientes eutímicos atendidos de 2000 a 2021: 501 TB I y 200 TB II, edad media de 45 años y 15,2 '
                     'episodios de media. 157 (22,4 %) tuvieron al menos un episodio mixto.'),
         ('Medida', 'Mixto DSM-IV-TR o episodio DSM-5 con rasgos mixtos. Los mixtos cuentan en el total, pero no para ningún '
                    'polo; la tendencia mixta media fue de 0,04.'),
         ('Asociaciones', 'Tras corregir por comparaciones múltiples: TB I, intentos de suicidio, autoagresión y cinco o más '
                          'episodios. Inicio precoz, ciclación rápida y psicosis maníaca no resistieron la corrección.'),
         ('Umbral', 'Curva ROC en los 157 con algún mixto: AUC de 0,698 (0,541–0,854); punto de corte de 0,228, con '
                    'sensibilidad de 0,66 y especificidad de 0,63. Cumplen el fenotipo 56 pacientes (7,9 %).'),
         ('Estado', 'Propuesta. Un solo centro, datos retrospectivos y un fenotipo definido con las mismas variables que '
                    'validan el corte (E4).', ESTADO['Propuesta'])],
        'Fenotipo mixto según la polaridad (P1101)',
        [('Polaridad (Barcelona)', 524), ('n', 820), ('Con fenotipo mixto', 920), ('%', 1060)],
        [['Indeterminada', '434', '49', '11,3'],
         ['Depresiva', '132', '6', '4,5'],
         ['Maníaca', '135', '1', '0,7'],
         ['Total', '701', '56', '7,9']],
        [dict(title='Tratamiento', pill='E · P1101', body=[
            'Solo la quetiapina se asoció a la tendencia mixta tras la corrección. Clozapina, aripiprazol, asenapina y TEC lo '
            'hicieron sin corrección; el litio y el valproato, no.']),
         dict(title='Hipótesis', pill='E · P1101', body=[
            'Los autores proponen que el fenotipo mixto se beneficiaría de fármacos con índice de polaridad cercano a 1, como la '
            'quetiapina. No lo han probado de forma prospectiva.']),
         dict(title='Lectura', pill='I', body=[
            'Contar los mixtos sin asignarles polo infla la polaridad indeterminada (61,9 % en esta cohorte). Medir aparte la '
            'tendencia mixta separa un subgrupo grave dentro de ella.'])],
        'fico23')
    _extra(it, 405, 'Rendimiento del punto de corte de 0,228 (P1101)',
           [('Área bajo la curva', 0.698, '0,698'), ('Sensibilidad', 0.66, '0,66'), ('Especificidad', 0.63, '0,63')],
           1.0, 330, RED,
           'Discriminación modesta, con un intervalo de confianza amplio; falta validación en cohortes longitudinales.',
           'fico23')
    return it


# ================================================================== Kamali et al. 2021
def kamali21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estadio, polaridad y respuesta a litio o quetiapina: Bipolar CHOICE (2021)', 'CURSO · POLARIDAD X',
        'E · P1102 (análisis secundario de un ensayo comparativo de 482 pacientes en 11 centros, Journal of Psychiatric '
        'Research, 2021) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('stagemodels'), pg_new('polcohorts')),
        'Ni el número de episodios ni la polaridad modificaron la respuesta a litio frente a quetiapina en una muestra con más de '
        'setenta episodios de media.',
        'Diseño y resultados (P1102)',
        [('Ensayo', 'Bipolar CHOICE: litio o quetiapina más tratamiento complementario personalizado durante seis meses; 482 '
                    'adultos (59 % mujeres, 68 % TB I) con 23 años de enfermedad de media.'),
         ('Medidas', 'Polaridad como logaritmo del cociente entre episodios depresivos y maníacos más uno, sin umbral; estadio '
                     'como número de episodios vitales autorreferidos (37,7 hipomaníacos y 39,5 depresivos de media).'),
         ('Estadio', 'Solo 12 pacientes tenían cinco episodios o menos; casi todos estarían en los estadios avanzados del '
                     'modelo de Berk. Más episodios se asociaron a inicio precoz y a abuso infantil.'),
         ('Desenlace', 'Remisión sostenida (CGI-BP de 2 o menos durante ocho semanas) en 103 (21 %). Por cada categoría más de '
                       'episodios depresivos en el último año, la probabilidad bajó un 27 % (p 0,056).'),
         ('Estado', 'Sin diferencias en la moderación del efecto del fármaco (p mayor de 0,26). Análisis exploratorio, sin '
                    'corrección múltiple y con episodios autorreferidos (E4).', ESTADO['Sin diferencias'])],
        'Correlatos del estadio y de la polaridad (P1102)',
        [('Variable', 524), ('Más episodios', 840), ('Polaridad depresiva', 980)],
        [['Inicio más precoz', 'sí', 'no (p 0,061)'],
         ['Abuso en la infancia', 'sí (p 0,036)', 'no'],
         ['Ansiedad comórbida', 'sí, si son depresivos', 'sí'],
         ['Antidepresivos de por vida', 'sí, si son depresivos', 'sí'],
         ['Intentos de suicidio', 'no', 'no'],
         ['Litio frente a quetiapina', 'sin moderación', 'sin moderación']],
        [dict(title='Polaridad del último año', pill='E · P1102', body=[
            'La polaridad depresiva reciente se asoció a más años de enfermedad, ansiedad, peor calidad de vida (Q-LES-Q) y más '
            'psicofármacos al inicio, y a menor probabilidad de entrar en el ensayo hipomaníaco.']),
         dict(title='Sin relación', pill='E · P1102', body=[
            'Ni el estadio ni la polaridad se asociaron al tipo de TB, al sexo, al empleo, a los intentos de suicidio, a los '
            'antimaníacos recibidos ni al funcionamiento medido con la LIFE-RIFT.']),
         dict(title='Lectura', pill='I', body=[
            'El resultado negativo puede deberse a que la muestra estaba casi entera en fase avanzada: no contradice que la '
            'respuesta sea mejor en estadios iniciales, sino que no lo pone a prueba.'])],
        'kamali21')
    _extra(it, 405, 'Polo del primer episodio en 476 pacientes (P1102, tabla 1)',
           [('Depresivo', 58.0, '58 %'), ('Maníaco o hipomaníaco', 15.0, '15 %'), ('Ambos en el primer año', 26.0, '26 %')],
           70.0, 330, PURPLE,
           'Al entrar, el 56 % estaba en episodio depresivo mayor, el 17 % mixto y el 12 % hipomaníaco o maníaco.',
           'kamali21')
    return it


for _f in (bartoli24, carv14, pal19, fico23, kamali21):
    _f.nofix = True

PLACE = [('6', 'polcohorts', bartoli24), ('6', 'bartoli24', carv14), ('6', 'carv14', pal19),
         ('6', 'pal19', fico23), ('6', 'fico23', kamali21)]
