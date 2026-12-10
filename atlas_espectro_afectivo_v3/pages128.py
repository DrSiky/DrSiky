"""Atlas v4.50 · depresión bipolar frente a unipolar, lote 1: diferencial clínico (P1040–P1045).

Seis láminas con la ficha común (pages48), en el cap. 5, tras «De depresión a TB tras un antidepresivo» (pradier21):
1. Inicio, familia e hiperactividad infantil en el NIMH (P1040, 1993).
2. La «firma» de la depresión bipolar (P1041, 2004).
3. Una depresión distinta: indicios e infradiagnóstico (P1042, 2005).
4. Ocho indicadores en 104 deprimidos eslovacos (P1043, 2013).
5. Cinco predictores de bipolaridad blanda en Japón (P1044, 2013).
6. Siete rasgos que separan el TB I del TDM, con replicación (P1045, 2015).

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


# ================================================================== Winokur et al. 1993
def wino93(n, part):
    _sync()
    it = _lamina(
        n, part, 'Inicio, familia e infancia: bipolar frente a unipolar (1993)', 'DIFERENCIAL · POLARIDAD',
        'E · P1040 (189 TB I o esquizoafectivos maníacos y 218 unipolares primarios, NIMH, 5 años, 1993) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('bpup'), pg_new('leonp15')),
        'Los bipolares enfermaron antes y más bruscamente, con más episodios, más manía familiar y más hiperactividad infantil; '
        'los unipolares, con más enfermedad médica.',
        'Diseño y resultados (P1040)',
        [('Muestra', 'Ingresos consecutivos en cinco centros del NIMH, con SADS, criterios RDC y entrevistas cada 6 meses durante '
                     '5 años; sin TB II, por su fiabilidad dudosa. Edad a la entrada: 36,8 frente a 41,8 años.'),
         ('Curso', 'Edad de inicio de 24,7 frente a 32,1 años y 8,7 frente a 4,0 episodios. Llegaron al centro en 6 semanas o '
                   'menos desde el inicio del episodio el 22,75 % de los bipolares y el 5,05 % de los unipolares.'),
         ('Familia', 'Antecedente familiar de TB en el 21,7 frente al 8,3 % (OR 3,08); la depresión mayor de los familiares no '
                     'difirió, y el alcoholismo familiar fue mayor en el TB, pero sin significación.'),
         ('Independencia', 'En la regresión, el sexo, el inicio, el antecedente familiar, el número de episodios y la agudeza se '
                           'asociaron cada uno por separado con la polaridad; juntos explicaron el 39 % de la varianza.'),
         ('Estado', 'Parcial. Sólido para el curso y la familia; la infancia y la historia médica son retrospectivas y '
                    'exploratorias, y los autores piden replicarlas (E4).', ESTADO['Parcial'])],
        'Hiperactividad infantil referida (P1040, tabla 3)',
        [('Grupo y rasgo', 524), ('TB', 800), ('Unipolar', 920), ('p', 1040)],
        [['Probandos: síndrome hiperactivo', '21,3 %', '8,8 %', '0,0001'],
         ['Familiares enfermos: síndrome', '18,9 %', '7,2 %', '0,004'],
         ['Familiares: hiperactividad', '15,1 %', '3,8 %', '< 0,0001'],
         ['Familiares: inquietud', '13,2 %', '8,1 %', '0,21']],
        [dict(title='Síndrome definido', pill='E · P1040', body=[
            'Al menos dos de cinco rasgos en la infancia: inquietud, hiperactividad, impulsividad, atención breve y «mecha corta» '
            'para la ira. Lo cumplía el 6,1 % de los controles y un 4 % de los familiares nunca enfermos.']),
         dict(title='Historia médica', pill='E · P1040', body=[
            'Los unipolares sumaron más ingresos médico-quirúrgicos (3,19 frente a 2,08) y más afecciones ambulatorias en el '
            'último año, también al ajustar por la edad; el infarto dejó de diferir con ese ajuste.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores sugieren que la hiperactividad referida puede ser un temperamento ciclotímico o hipertímico mal nombrado, '
            'y que parte del exceso médico unipolar refleja depresiones reactivas a la enfermedad física.'])],
        'wino93')
    _extra(it, 405, 'Sexo, familia y agudeza del inicio, % de cada grupo (P1040, tabla 1)',
           [('Mujeres: unipolares', 64.2, '64,2'), ('Mujeres: bipolares', 51.9, '51,9'),
            ('Antecedente de TB: bipolares', 21.7, '21,7'), ('Antecedente de TB: unipolares', 8.3, '8,3'),
            ('Llegada en 6 semanas: bipolares', 22.75, '22,75'), ('Llegada en 6 semanas: unipolares', 5.05, '5,05')],
           70.0, 330, PURPLE,
           'La llegada al centro en 6 semanas o menos mide lo brusco del inicio; a las 2 semanas la diferencia no fue significativa.',
           'wino93', pitch=14.5)
    return it


# ================================================================== Mitchell y Malhi 2004
def mitch04(n, part):
    _sync()
    it = _lamina(
        n, part, 'La «firma» de la depresión bipolar (2004)', 'DIFERENCIAL · POLARIDAD',
        'E · P1041 (revisión de Mitchell y Malhi, 2004, con dos estudios propios de Sídney) | I · diferencias de grupo, no signos '
        'individuales | relación con pp. %d y %d' % (pg_new('bpup'), pg_old(45)),
        'Frente a la unipolar, la depresión bipolar I mostró más enlentecimiento, melancolía, rasgos atípicos y psicosis previa, y '
        'menos ansiedad e insomnio inicial.',
        'Lo que reúne la revisión (P1041)',
        [('Peso de la depresión', 'En el NIMH, el TB I pasó el 32 % de 12,8 años con síntomas depresivos y el 9 % con '
                                  '(hipo)manía; el TB II, el 50 % frente al 1 % en 13,4 años, casi siempre en depresión menor o '
                                  'subsindrómica.'),
         ('Melancolía', 'En 83 bipolares y 904 unipolares de Sídney, la melancolía fue más frecuente en el TB con los tres '
                        'sistemas: DSM, 69 frente a 37 %; CORE, 59 frente a 33 %; juicio clínico, 70 frente a 29 %.'),
         ('Emparejados', '39 TB I frente a 39 unipolares de igual edad, sexo y melancolía, con la misma HAM-D: el TB I puntuó más '
                         'en el retardo del CORE, sin diferencias en la agitación.'),
         ('Duración', 'A las 8 semanas se habían recuperado el 44 % de las depresiones bipolares y el 61 % de las manías; al año, '
                      'el 78 y el 93 %. Las depresiones bipolares duran menos que las unipolares.'),
         ('Estado', 'Parcial. Revisión narrativa (E6) que apoya la firma en dos muestras propias de TB I (E4); en el TB II, '
                    'Benazzi halló más rasgos atípicos, pero no más retardo.', ESTADO['Parcial'])],
        'La firma de la depresión bipolar (P1041, tabla 2)',
        [('Dominio', 524), ('Más en el TB I', 650), ('Más en la unipolar', 890)],
        [['Ánimo', 'Persistente, invariable, no reactivo', 'Llanto'],
         ['Síntomas', 'Inutilidad, anhedonia, inquietud subjetiva', 'Ansiedad; culpar a otros'],
         ['Sueño y cuerpo', 'Hipersomnia, parálisis plúmbea', 'Insomnio inicial'],
         ['Psicomotricidad', 'Latencia verbal, lentitud, cara inmóvil', 'Agitación: sin diferencias']],
        [dict(title='Con igual gravedad', pill='E · P1041', body=[
            'Con la misma HAM-D, los 39 TB I habían tenido más a menudo una depresión psicótica y referían más inutilidad, '
            'anhedonia, inquietud, parálisis plúmbea e hipersomnia, y menos llanto y ansiedad.']),
         dict(title='Conversión', pill='E · P1041', body=[
            'En el NIMH, quienes viraron a TB I habían estado más a menudo psicóticos u hospitalizados; la labilidad del ánimo '
            'durante la depresión fue el predictor más específico del paso a TB II.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores añaden, sin datos formales, la anergia sin tristeza y el vacío emocional como formas frecuentes. La firma '
            'sirve de lista de alerta, no de criterio diagnóstico.'])],
        'mitch04')
    _extra(it, 405, 'Melancolía según el sistema, % (P1041; 83 TB y 904 unipolares)',
           [('DSM: bipolares', 69, '69'), ('DSM: unipolares', 37, '37'), ('CORE: bipolares', 59, '59'),
            ('CORE: unipolares', 33, '33'), ('Juicio clínico: bipolares', 70, '70'), ('Juicio clínico: unipolares', 29, '29')],
           80.0, 330, TEAL,
           'En la regresión logística, el TB se asoció sobre todo al retardo psicomotor y a la culpa patológica.',
           'mitch04', pitch=14.5)
    return it


# ================================================================== Bowden 2005
def bowden05(n, part):
    _sync()
    it = _lamina(
        n, part, 'Una depresión distinta: indicios e infradiagnóstico (2005)', 'DIFERENCIAL · POLARIDAD',
        'E · P1042 (revisión narrativa de Bowden, 2005, con apoyo de la industria) | I · el estado lo asigna el atlas | relación '
        'con pp. %d y %d' % (pg_old(47), pg_new('mitch04')),
        'Sexo, edad de inicio, familia y conducta durante el episodio orientan hacia la bipolaridad; la pieza decisiva sigue siendo '
        'la historia de hipomanía o manía.',
        'Lo que reúne la revisión (P1042)',
        [('Infradiagnóstico', 'Alrededor del 40 % de los bipolares había recibido antes un diagnóstico unipolar, con 7,5 años de '
                              'media entre el primer contacto y el diagnóstico correcto (Ghaemi, 1999 y 2000).'),
         ('Búsqueda activa', 'En 250 episodios depresivos (EPIDEP), la entrevista sistemática elevó el TB del 28 al 45 %; de 559 '
                             'deprimidos seguidos 11 años en el NIMH, el 3,9 % pasó a TB I y el 8,6 % a TB II.'),
         ('Paciente', 'Razón mujer:varón de 2,6 en la depresión unipolar frente a 1,2 en el TB I, y similar a la unipolar en el '
                      'TB II; inicio a los 18,1 frente a 25,6 años en la cohorte de EE. UU. (1996).'),
         ('Episodio', 'Más retirada, enlentecimiento e hipersomnia; menos ansiedad, quejas físicas, ira, agitación y pérdida de '
                      'peso. La labilidad habitual del ánimo predijo el viraje a la (hipo)manía.'),
         ('Estado', 'Parcial. Revisión sin búsqueda sistemática, financiada por un laboratorio; reúne estudios pequeños que, según '
                    'el autor, pueden haber hallado diferencias por azar (E6).', ESTADO['Parcial'])],
        'Indicios de bipolaridad en la depresión (P1042)',
        [('Ámbito', 524), ('Indicio', 650), ('Dato citado', 890)],
        [['Familia', 'TB o respuesta al litio en primer grado', 'Tres familiares o tres generaciones'],
         ['Curso', 'Inicio precoz; depresión posparto', 'Inicio a los 18,1 frente a 25,6 años'],
         ['Episodio', 'Rasgos atípicos; hipomanía intradepresiva', 'Depresión mixta en el TB II'],
         ['Temperamento', 'Labilidad habitual del ánimo', 'Especificidad del 86 % para el TB II']],
        [dict(title='Cómo preguntar', pill='E · P1042', body=[
            'Sondear todas las conductas hipomaníacas pasadas, sea cual sea la respuesta a la pregunta por el ánimo, aumentó un '
            '16 % neto los diagnósticos de TB II (2003); la hiperactividad se recuerda mejor que la euforia.']),
         dict(title='Antidepresivos', pill='E · P1042', body=[
            'Entre los mal diagnosticados como unipolares y tratados con antidepresivos, el 23 % tuvo una ciclación rápida nueva o '
            'peor (2000); en 51 cicladores rápidos, el 73 % los tomaba al empezar a ciclar (1988).']),
         dict(title='Lectura', pill='I', body=[
            'Los indicios demográficos describen grupos y apenas ayudan con un paciente; la familia y la historia de activación '
            'sí. La parte terapéutica de la revisión es de 2003 y no se resume aquí.'])],
        'bowden05')
    _extra(it, 405, 'Infradiagnóstico y búsqueda activa, % (fuentes de P1042)',
           [('Bipolares tratados antes como unipolares', 40, '~40'), ('Depresión inicial tomada por unipolar', 33, '33'),
            ('TB en EPIDEP, entrevista habitual', 28, '28'), ('TB en EPIDEP, entrevista sistemática', 45, '45')],
           50.0, 330, NAVY,
           'Cifras de 1994 a 2000 que cita la revisión; el 40 % procede de dos muestras pequeñas de Ghaemi y el 33 %, de una '
           'encuesta a socios de una asociación de pacientes.',
           'bowden05', pitch=14.5)
    return it


# ================================================================== Motovsky y Pečeňák 2013
def moto13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ocho indicadores de bipolaridad en 104 deprimidos (2013)', 'DIFERENCIAL · POLARIDAD',
        'E · P1043 (52 TB y 52 TDM con un episodio depresivo mayor, hospital de Trenčín, IDS-C, 2013) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('mitch04'), pg_new('isbddx')),
        'Cinco de los ocho indicadores fueron más frecuentes en la depresión bipolar; el insomnio de madrugada, en la unipolar; la '
        'hipersomnia no separó a los grupos.',
        'Diseño y resultados (P1043)',
        [('Muestra', 'Pacientes consecutivos de 18 a 65 años, 75 % mujeres, sin psicosis; diagnóstico clínico confirmado con la '
                     'MINI. Ocho derivados como TDM pasaron al grupo bipolar por hipomanías previas.'),
         ('Medida', 'Ítems del IDS-C puntuados como presentes (1 a 3) o ausentes (0); cada bipolar incluido se emparejó con el '
                    'siguiente unipolar que cumpliera los criterios.'),
         ('Resultado', 'El enlentecimiento dio la mayor diferencia (83 frente a 52 %; rho 0,42), seguido de la falta de energía, '
                       'el autorreproche, el apetito y el peso. Insomnio de madrugada: 44 frente a 67 %.'),
         ('Inicio', 'El primer episodio depresivo apareció antes de los 25 años en el 48 % de los bipolares y en el 31 % de los '
                    'unipolares; las variables sociodemográficas no difirieron de forma significativa.'),
         ('Estado', 'Parcial. Muestra pequeña de un centro; los bipolares tomaban más antipsicóticos (37 frente a 10 %) y '
                    'eutimizantes (50 frente a 13 %), que aumentan el apetito, el peso y el sueño (E4).', ESTADO['Parcial'])],
        'Indicadores presentes en cada grupo (P1043, tabla 3)',
        [('Indicador', 524), ('TB', 800), ('TDM', 920), ('p < 0,05', 1040)],
        [['Enlentecimiento psicomotor', '83 %', '52 %', 'Sí'],
         ['Autorreproche o inutilidad', '52 %', '29 %', 'Sí'],
         ['Insomnio de madrugada', '44 %', '67 %', 'Sí'],
         ['Hipersomnia', '27 %', '17 %', 'No']],
        [dict(title='Comparación', pill='E · P1043', body=[
            'Los autores citan diferencias parecidas en el enlentecimiento del TB I (2001) y del TB II (Zúrich, 2009: 60,7 frente '
            'a 36,6 %), aunque en muestras comunitarias la frecuencia absoluta fue la mitad.']),
         dict(title='Insomnio de madrugada', pill='E · P1043', body=[
            'Fue el único indicador más frecuente en la depresión unipolar; la guía probabilística de 2008 recogía el insomnio de '
            'conciliación y el sueño reducido, no el despertar precoz.']),
         dict(title='Lectura', pill='I', body=[
            'En pacientes ingresados y medicados, el apetito, el peso, el sueño y la lentitud pueden ser efectos adversos; el '
            'estudio no ajustó por fármacos ni por gravedad.'])],
        'moto13')
    _extra(it, 405, 'Otros indicadores, % de cada grupo (P1043, tabla 3)',
           [('Falta de energía: TB', 87, '87'), ('Falta de energía: TDM', 69, '69'),
            ('Sensibilidad interpersonal: TB', 81, '81'), ('Sensibilidad interpersonal: TDM', 65, '65'),
            ('Aumento de apetito: TB', 25, '25'), ('Aumento de apetito: TDM', 10, '10')],
           100.0, 330, NAVY,
           'Aumento de peso: 19 frente a 6 %. La sensibilidad interpersonal no difirió de forma significativa.',
           'moto13', pitch=14.5)
    return it


# ================================================================== Takeshima y Oka 2013
def take13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cinco predictores de bipolaridad blanda (Japón, 2013)', 'DIFERENCIAL · POLARIDAD',
        'E · P1044 (199 episodios depresivos mayores: 80 TB II o TB-NOS y 119 TDM, dos centros no terciarios, 2013) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('dmx25'), pg_new('mixbenazzi')),
        'Recurrencia, familia, ciclotimia, inicio precoz y depresión mixta predijeron la bipolaridad blanda; con dos o más, la '
        'especificidad fue del 97,5 %.',
        'Diseño y resultados (P1044)',
        [('Muestra', 'Pacientes consecutivos de 2010 a 2012 en un hospital general y una consulta privada; DSM-IV-TR con '
                     'entrevista no estructurada e informantes. TB-NOS: hipomanías de menos de 4 días.'),
         ('Indicios', 'Doce propuestos (Ghaemi, 2001, y otros), con el temperamento ciclotímico y la depresión mixta: tres o más '
                      'síntomas (hipo)maníacos durante al menos una semana del episodio.'),
         ('Resultado', 'OR ajustadas: episodios recurrentes (más de 3), 11,2; antecedente familiar de TB, 8,8; ciclotimia, 7,3; '
                       'inicio antes de los 25 años, 6,2; depresión mixta, 5,6.'),
         ('Combinación', 'Número de predictores: AUC 0,911. Uno o más: sensibilidad del 92,5 % y especificidad del 73,1 %; dos o '
                         'más: 70,0 y 97,5 %.'),
         ('Estado', 'Parcial. Retrospectivo, sin entrevista estructurada y con dos métodos para el temperamento; IC muy amplios '
                    'y sin validación en otra muestra (E4).', ESTADO['Parcial'])],
        'Frecuencia de cada predictor (P1044, tabla 2)',
        [('Predictor', 524), ('TB blando', 800), ('TDM', 920), ('OR ajustada', 1040)],
        [['Depresión mixta', '61,3 %', '13,4 %', '5,57'],
         ['Temperamento ciclotímico', '50,0 %', '7,6 %', '7,32'],
         ['Inicio antes de los 25 años', '58,8 %', '5,9 %', '6,22'],
         ['Episodios recurrentes (más de 3)', '31,3 %', '2,5 %', '11,22']],
        [dict(title='Por qué no los atípicos', pill='E · P1044', body=[
            'Los autores lo atribuyen a la amplitud de edades (16 a 92 años), porque los rasgos atípicos predominan en los '
            'bipolares jóvenes. El viraje con antidepresivos rozó la significación (OR 4,51; IC 0,96 a 21,14).']),
         dict(title='Hipertimia', pill='E · P1044', body=[
            'No se asoció al TB blando (13,8 frente a 21,8 %). Con Akiskal y Pinto (1999), los autores ven la depresión sobre un '
            'temperamento hipertímico como una entidad propia del espectro.']),
         dict(title='Lectura', pill='I', body=[
            'Dos o más indicios casi descartan el TDM en esta muestra, pero la regla no se validó fuera de ella; confirmar la '
            'hipomanía sigue siendo imprescindible para el diagnóstico.'])],
        'take13')
    _extra(it, 405, 'Indicios sin valor independiente, % (P1044, tabla 2)',
           [('Rasgos atípicos: TB blando', 37.5, '37,5'), ('Rasgos atípicos: TDM', 7.6, '7,6'),
            ('Hipertimia: TB blando', 13.8, '13,8'), ('Hipertimia: TDM', 21.8, '21,8'),
            ('Rasgos psicóticos: TB blando', 13.8, '13,8'), ('Rasgos psicóticos: TDM', 12.6, '12,6')],
           70.0, 330, PURPLE,
           'Antecedente familiar de TB: 18,8 frente a 1,7 %. Los rasgos atípicos y el viraje solo fueron significativos sin ajustar.',
           'take13', pitch=14.5)
    return it


# ================================================================== Leonpacher et al. 2015
def leonp15(n, part):
    _sync()
    it = _lamina(
        n, part, 'Siete rasgos que separan el TB I del TDM (2015)', 'DIFERENCIAL · POLARIDAD',
        'E · P1045 (descubrimiento: 386 TB I, 158 TB II y 684 TDM; replicación: 1.000 TB I y 1.000 TDM; DIGS, 2015) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('mitch04'), pg_new('take13')),
        'Siete rasgos clínicos distinguieron el TB I del TDM con un AUC de 0,83 en una muestra independiente; frente al TB II '
        'apenas discriminaron (AUC 0,63).',
        'Diseño y resultados (P1045)',
        [('Muestras', 'Colecciones genéticas del NIMH (TB) y GenRED (TDM recurrente iniciado antes de los 31 años), con la misma '
                      'entrevista y diagnóstico por consenso; un familiar por familia y ningún probando.'),
         ('Análisis', '34 rasgos del peor episodio, del curso y de la comorbilidad; corrección de Bonferroni (p < 0,0014) y '
                      'regresión ajustada por edad y sexo; el modelo final se probó en la muestra de replicación.'),
         ('Modelo', 'OR multivariantes: viraje tras tratar la depresión, 5,92; delirios, 4,27; incapacitación, 2,94; '
                    'enlentecimiento, 1,62; cada síntoma mixto, 1,32; más episodios y episodios más cortos.'),
         ('Rendimiento', 'AUC de 0,84 en el descubrimiento y de 0,83 (0,82 a 0,85) en la replicación, con sensibilidad del 75,6 % '
                         'y especificidad del 77,8 %; el curso (0,78) pesó como los síntomas (0,74).'),
         ('Estado', 'Apoyada para el TB I: replicada en una muestra independiente, aunque transversal y con el peor episodio '
                    'recordado (E4). Frente al TB II solo contaron los síntomas mixtos y el viraje.', ESTADO['Apoyada'])],
        'Peor episodio depresivo: TB I frente a TDM (P1045, tablas 2 y 3)',
        [('Rasgo', 524), ('TB I', 800), ('TDM', 920), ('OR', 1040)],
        [['Delirios', '22,0 %', '3,8 %', '7,72'],
         ['Incapacitación', '72,5 %', '36,0 %', '5,00'],
         ['Enlentecimiento psicomotor', '51,3 %', '31,1 %', '2,51'],
         ['Tres o más síntomas mixtos', '21,0 %', '4,4 %', '6,05']],
        [dict(title='TB II', pill='E · P1045', body=[
            'Ningún síntoma separó el TB II del TDM tras la corrección; solo el número de síntomas mixtos (OR 1,48), el viraje '
            '(3,41) y el alcohol, con un AUC de 0,63 que no justificó la replicación.']),
         dict(title='Lo que no difirió', pill='E · P1045', body=[
            'La anhedonia (93,0 frente a 93,9 %), la fatiga, la culpa, la inutilidad y la concentración fueron casi idénticas; '
            'la hipersomnia (56,5 frente a 49,4 %) no superó la corrección.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores proponen estos rasgos como base clínica sobre la que medir cualquier biomarcador. La muestra de TDM, de '
            'inicio precoz, impidió evaluar la edad de inicio.'])],
        'leonp15')
    _extra(it, 405, 'Curso y comorbilidad, % (P1045, tabla 3)',
           [('Viraje tras tratar: TB I', 27.7, '27,7'), ('Viraje tras tratar: TDM', 6.2, '6,2'),
            ('Ingreso por depresión: TB I', 41.7, '41,7'), ('Ingreso por depresión: TDM', 17.4, '17,4'),
            ('Alcoholismo: TB I', 35.2, '35,2'), ('Alcoholismo: TDM', 23.8, '23,8')],
           50.0, 330, RED,
           'Peor episodio: 8,2 frente a 16,8 meses; episodios depresivos a lo largo de la vida: 14,2 frente a 6,7.',
           'leonp15', pitch=14.5)
    return it


for _f in (wino93, mitch04, bowden05, moto13, take13, leonp15):
    _f.nofix = True

PLACE = [('5', 'pradier21', wino93), ('5', 'wino93', mitch04), ('5', 'mitch04', bowden05), ('5', 'bowden05', moto13),
         ('5', 'moto13', take13), ('5', 'take13', leonp15)]
