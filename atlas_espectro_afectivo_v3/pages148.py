"""Atlas v4.70 · curso de las fases y polaridad dominante, lote 9: ciclación rápida (P1138–P1145).

Nueve láminas con la ficha común (pages48), en el cap. 6 tras la ciclación rápida en la manía hospitalizada (EPIMAN):
prevalencia y factores asociados según la meta-revisión de 2023 (P1138), la cohorte de 1.261 pacientes de Cerdeña (P1139),
el curso a dos años en el registro japonés MUSUBI (P1140), la revisión clínica de Kilzieh y Akiskal (P1141, 1999), el ciclo
continuo sin intervalo libre (P1142, 2018), suicidio y respuesta al tratamiento en la meta-revisión (P1138), la revisión
terapéutica de Cleveland (P1143, 2001), la resistencia con y sin ciclación rápida (P1144, 2003) y la lectura de la escuela de
Leonhard (P1145, 1990).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages41 import para
import layout31 as L
from layout31 import text, PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def _texto(it, top, head, body, where):
    """Texto de contexto bajo la tabla del panel derecho, cuando la fuente no da cifras para barras."""
    it.append(text(524, top, head, 'Roboto-Bold', 10.6, L.NAVY))
    y = para(it, 524, top + 24, body, 590, size=9.8, lead=13.0)
    if y > 550:
        L.WARN.append('%s: texto bajo la tabla hasta %.0f' % (where, y))


# ================================================================== Miola et al. 2023, meta-revisión: prevalencia
def miol23p(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclación rápida: prevalencia y factores (meta-revisión, 2023)', 'CURSO · CICLACIÓN III',
        'E · P1138 (meta-revisión de 22 revisiones sistemáticas y metaanálisis, búsqueda hasta abril de 2022, 2023) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('rapidcyc'), pg_new('rctreat')),
        'Una de cada cinco personas con TB cicla rápido en el último año y una de cada tres lo ha hecho alguna vez; el suicidio '
        'y la mala respuesta a los eutimizantes son las asociaciones más sólidas.',
        'Meta-revisión (P1138)',
        [('Diseño', 'De 146 revisiones, 22 cumplieron criterios (13 sistemáticas y 9 metaanálisis), con 30 estudios y 13.698 '
                    'pacientes, de los que 3.777 (27,6 %) ciclaban rápido. Calidad pobre en 7 y buena en 4.'),
         ('Definición', 'Todas las que la definen exigen cuatro o más episodios en 12 meses, sin tener en cuenta la respuesta al '
                        'tratamiento. Unas lo miden en el año previo y otras en cualquier año de la vida.'),
         ('Prevalencia', 'Agrupada, del 22,3 % en el año previo (12 estudios) y del 35,5 % de por vida (18), con diferencia '
                         'significativa (p = 0,029) y heterogeneidad muy alta (I² del 96–97 %).'),
         ('Sexo', 'En la metarregresión, la proporción de mujeres explicó casi la mitad de la variación de la prevalencia de '
                  'por vida (p = 0,003); la edad no se asoció.'),
         ('Estado', 'Apoyada para la prevalencia, el suicidio y la peor respuesta; el resto de factores tiene pruebas moderadas '
                    'o bajas (E2).', ESTADO['Apoyada'])],
        'Factores asociados y nivel de prueba (P1138)',
        [('Factor', 524), ('Nivel', 740), ('Dato principal', 820)],
        [['Intentos de suicidio', 'nivel 1', '47,0 frente a 30,2 % (9 estudios)'],
         ['Peor respuesta al litio', 'nivel 1', 'OR 0,30 (9 estudios, 1.442)'],
         ['Maltrato infantil', 'nivel 2', 'OR 1,89 (8 estudios, 3.010)'],
         ['Rasgos mixtos', 'nivel 2', 'OR 2,89 (3 estudios)'],
         ['Sexo femenino y TB II', 'nivel 2', 'r de 0,11 y 0,16 (Kupka 2003)'],
         ['Antidepresivos, tiroides', 'nivel 3', 'estudios contradictorios']],
        [dict(title='Lo que se pierde', pill='E · P1138', body=[
            'Contar solo el año previo, como pide el DSM, deja fuera alrededor de un tercio de los casos de por vida: la '
            'ciclación rápida no es un rasgo estable del paciente, sino una etapa.']),
         dict(title='Niveles 3 y 4', pill='E · P1138', body=[
            'Con pruebas bajas, la genética, las alteraciones metabólicas, el hipotiroidismo, los antidepresivos y la polaridad '
            'depresiva; con pruebas muy bajas, la edad de inicio, la duración y la inflamación.']),
         dict(title='Lectura', pill='I', body=[
            'La media ponderada de los estudios clínicos está en la p. %d; los resultados clínicos y la respuesta según esta '
            'misma meta-revisión, en la p. %d.' % (pg_new('rapidcyc'), pg_new('miol23t'))])],
        'miol23p')
    _extra(it, 401, 'Prevalencia de la ciclación rápida según la síntesis, % (P1138)',
           [('Agrupada, año previo (12 estudios)', 22.3, '22,3'), ('Agrupada, de por vida (18 estudios)', 35.5, '35,5'),
            ('Tondo y Baldessarini 1998', 24.2, '24,2'), ('Kupka 2003', 16.3, '16,3'),
            ('Tondo 2003', 15.4, '15,4'), ('Dong 2019', 25.4, '25,4')],
           40.0, 330, NAVY,
           'Los estudios individuales van del 8 al 56 % en el año previo y del 12 al 71 % de por vida; en Tondo 1998, 29,6 % en '
           'mujeres y 16,5 % en varones.',
           'miol23p', pitch=14.5)
    return it


# ================================================================== Miola et al. 2023, cohorte de 1.261 pacientes
def miol23c(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclación rápida en 1.261 pacientes: frecuencia y estabilidad (2023)', 'CURSO · CICLACIÓN IV',
        'E · P1139 (cohorte clínica de los centros Lucio Bini, Cerdeña y Roma, historia y seguimiento prospectivo, 2023) | I · '
        'el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('miol23p'), pg_new('rc08')),
        'Menos de uno de cada diez pacientes había ciclado rápido alguna vez, sobre todo en el TB II, y cuatro de cada cinco '
        'dejaron de hacerlo en el seguimiento.',
        'Cohorte (P1139)',
        [('Muestra', '1.261 pacientes (642 TB I y 619 TB II; 722 mujeres) evaluados al ingreso y seguidos de forma prospectiva '
                     'por un mismo clínico; 870 con al menos un año de seguimiento, de 9 a 11 años de media.'),
         ('Definición', 'Cuatro o más episodios discretos en cualquier periodo de 12 meses entre el inicio y la llegada a la '
                        'clínica: es una definición de por vida, no del año previo.'),
         ('Frecuencia', '118 casos (9,4 %): TB II en mujeres 16,5 %, TB II en varones 13,3 %, TB I en mujeres 5,1 % y TB I en '
                        'varones 2,1 %. En 2.926 deprimidos unipolares, solo el 0,76 %.'),
         ('Estabilidad', 'En el seguimiento, solo el 20,5 % de los antiguos cicladores mantuvo cuatro o más episodios al año, y '
                         'el 48,1 % bajó de dos.'),
         ('Estado', 'Parcial. Cohorte clínica de un solo grupo y un solo evaluador; la ciclación previa se fecha de forma '
                    'retrospectiva (E4).', ESTADO['Parcial'])],
        'Diferencias con y sin ciclación rápida, % (P1139, tabla 2)',
        [('Variable', 524), ('Rápida', 820), ('No rápida', 1000)],
        [['Viraje con antidepresivo', '77,5', '35,5'],
         ['Respuesta inferior al tratamiento', '51,8', '16,1'],
         ['Depresión predominante', '85,0', '58,6'],
         ['Abuso sexual temprano', '28,6', '15,6'],
         ['Actos suicidas', '25,2', '16,7'],
         ['Abuso de drogas', '11,7', '23,0']],
        [dict(title='Regresión', pill='E · P1139', body=[
            'Se asociaron de forma independiente más episodios al año (OR 1,21), mayor edad (1,03), el viraje con '
            'antidepresivos (2,81), el TB II (2,32) y la ausencia de abuso de drogas (3,60).']),
         dict(title='Seguimiento', pill='E · P1139', body=[
            'Los antiguos cicladores tuvieron 2,44 frente a 0,76 episodios al año, pero solo 31,5 frente a 21,5 % del tiempo '
            'enfermos: los episodios eran más cortos. No difirieron la familia, la edad de inicio ni la estacionalidad.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores concluyen que la ciclación rápida no es un rasgo sostenido y que probablemente se asocia a los '
            'antidepresivos. El curso a dos años en Japón está en la p. %d.' % pg_new('taka23')])],
        'miol23c')
    _extra(it, 401, 'Ciclación rápida de por vida, % (P1139)',
           [('Total, 1.261 bipolares', 9.36, '9,4'), ('TB I', 3.74, '3,7'), ('TB II', 15.2, '15,2'),
            ('Mujeres', 10.9, '10,9'), ('Varones', 7.24, '7,2'), ('Depresión unipolar, 2.926', 0.76, '0,8')],
           20.0, 330, PURPLE,
           'TB II frente a TB I, riesgo relativo de 4,06; mujeres frente a varones, de 1,51 (p = 0,025).',
           'miol23c', pitch=14.5)
    return it


# ================================================================== Takano et al. 2023, MUSUBI
def taka23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclación rápida y eutimia durante dos años: registro MUSUBI (2023)', 'CURSO · CICLACIÓN V',
        'E · P1140 (dos cortes de una encuesta en 176 clínicas psiquiátricas de Japón, 2016 y 2017, 2023) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('miol23c'), pg_new('rapidcyc')),
        'Haber ciclado rápido un año multiplica por catorce la probabilidad de repetirlo al siguiente, pero dos de cada tres '
        'cicladores ya no lo eran un año después.',
        'Registro (P1140)',
        [('Diseño', 'Revisión retrospectiva de historias de los mismos pacientes en 2016 y en 2017 (3.084 analizados; edad '
                    'media de 50 años, 46 % mujeres, 35 % TB I), con diagnóstico CIE-10 del psiquiatra.'),
         ('Definiciones', 'Ciclación rápida: cuatro o más episodios en los 12 meses previos. Eutimia: sin síntomas maníacos, '
                          'depresivos ni ideación suicida, y sin recaída, durante al menos 12 meses.'),
         ('Ciclación', 'El 10,6 % ciclaba rápido en 2016 y el 3,6 % los dos años. La ciclación previa predijo la siguiente '
                       '(OR 13,9), pero solo el 33,8 % la mantuvo.'),
         ('Eutimia', 'El 16,4 % estaba eutímico en 2016 y el 11,0 % los dos años; la eutimia fue igual de estable (OR 13,8) '
                     'y el 67,1 % la conservó.'),
         ('Estado', 'Parcial. Dos cortes transversales con datos de historia y sin escalas; la asociación con fármacos no '
                    'permite inferir causa (E4).', ESTADO['Parcial'])],
        'Factores asociados a cada transición (P1140)',
        [('Transición', 524), ('Factor', 700), ('OR', 1000)],
        [['Ciclación que sigue', 'TB I', '2,22'],
         ['Ciclación que sigue', 'ideación suicida', '2,02'],
         ['Ciclación que sigue', 'años de enfermedad', '1,03/año'],
         ['Ciclación nueva', 'TEA o TDAH comórbido', '2,78'],
         ['Eutimia nueva', 'empleo', '1,72'],
         ['Eutimia nueva', 'trastorno de personalidad', '0,14']],
        [dict(title='Fármacos', pill='E · P1140', body=[
            'Con emparejamiento por propensión, la ciclación persistente recibía más litio y antipsicóticos, y la nueva, más '
            'ansiolíticos e hipnóticos. Los antidepresivos no se asociaron a la ciclación.']),
         dict(title='Eutimia', pill='E · P1140', body=[
            'Quienes pasaron a eutimia tomaban más litio y menos antidepresivos, antipsicóticos, ansiolíticos e hipnóticos '
            '(p = 0,001); valproato, lamotrigina y carbamazepina no difirieron.']),
         dict(title='Lectura', pill='I', body=[
            'El TB I como factor contradice la literatura; los autores lo atribuyen a una peculiaridad japonesa o a que el TB '
            'II se diagnostica menos. El litio en la ciclación persistente refleja probablemente su gravedad.'])],
        'taka23')
    _extra(it, 401, 'Ciclación rápida y eutimia en dos años, % (P1140)',
           [('Ciclación rápida en 2016', 10.6, '10,6'), ('Ciclación rápida los dos años', 3.6, '3,6'),
            ('Cicladores de 2016 que siguen en 2017', 33.8, '33,8'), ('Ciclación nueva en 2017', 3.5, '3,5'),
            ('Eutimia en 2016', 16.4, '16,4'), ('Eutímicos de 2016 que siguen en 2017', 67.1, '67,1')],
           80.0, 330, TEAL,
           'Porcentajes sobre 2.650 pacientes (ciclación) y 2.539 (eutimia); la permanencia, sobre los casos de 2016.',
           'taka23', pitch=14.5)
    return it


# ================================================================== Kilzieh y Akiskal 1999
def kilz99(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclación rápida: revisión clínica de Kilzieh y Akiskal (1999)', 'CURSO · CICLACIÓN VI',
        'E/H · P1141 (revisión narrativa con experiencia clínica de los autores, Psychiatric Clinics of North America, 1999) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('rapidcyc'), pg_new('miol23c')),
        'El único hallazgo bien replicado es el predominio femenino; la familia no transmite la ciclación rápida y, con el '
        'tiempo, la mayoría deja de ciclar rápido.',
        'Revisión (P1141)',
        [('Definición', 'Cuatro o más episodios al año, separados por dos meses de remisión o por un viraje. La longitud de '
                        'ciclo se distribuye de forma continua, no bimodal: el corte es arbitrario.'),
         ('Sexo y subtipo', 'Mujeres entre el 70 y el 92 % en casi todas las series; base casi exclusiva de TB II. La '
                            'ciclación unipolar suele ser una bipolaridad con hipomanías mal recogidas.'),
         ('Antidepresivos', 'Causa contribuyente, ni necesaria ni suficiente: hay ciclación sin ellos, por ejemplo tras la '
                            'menopausia. Una serie les atribuye el 35 % de los virajes y una aceleración en el 26 %.'),
         ('Temperamento', 'Los temperamentos ciclotímico e hipertímico predisponen; la ciclotimia, el doble de frecuente en '
                          'mujeres, podría explicar la relación con el sexo.'),
         ('Estado', 'Marco. Revisión narrativa basada en estudios retrospectivos de centros terciarios y en la experiencia '
                    'de los autores (E6).', ESTADO['Marco'])],
        'Pronóstico en el seguimiento (P1141)',
        [('Estudio', 524), ('Seguimiento', 690), ('Resultado', 820)],
        [['Coryell 1992', '5 años, 39', '64 % sin ciclación tras el primer año'],
         ['Coryell 1992', 'último año', 'sin síntomas: 25,6 frente a 40,5 %'],
         ['Maj 1994', '5 años', 'siguen ciclando: 34,8 frente a 2,1 %'],
         ['Bauer 1994', '≥ 12 meses', 'el 53,4 % pasa a ciclos más lentos'],
         ['Wehr 1988', '5 años, 51', 'remisión en mujeres: 34 frente a 63 %'],
         ['Dunner y Fieve', 'años 2–3', '47 y 43 % del tiempo en remisión']],
        [dict(title='Familia', pill='E · P1141', body=[
            'Siete estudios familiares no hallan más carga afectiva en los familiares de cicladores rápidos: la ciclación rápida '
            'no se hereda como tal. Un alelo de baja actividad de la COMT se asoció a la forma ultrarrápida.']),
         dict(title='Tiroides', pill='E · P1141', body=[
            'Resultados mixtos y retrospectivos. En una consulta de endocrinología, la ciclación rápida abundaba entre quienes '
            'tenían anticuerpos antitiroideos altos; la respuesta a la tiroxina no depende del estado tiroideo.']),
         dict(title='Lectura', pill='H · P1141', body=[
            'Para los autores es una fase complicada y transitoria, no una entidad. Proponen evitar antidepresivos, '
            'benzodiacepinas, cafeína, luz intensa y privación de sueño en las fases de excitación.'])],
        'kilz99')
    _extra(it, 401, 'Patrón DMI en la serie de Koukopoulos (434 pacientes), % (P1141)',
           [('DMI en el total', 24.0, '24'), ('DMI entre la ciclación desde el inicio', 62.0, '62'),
            ('DMI entre la ciclación tardía', 47.0, '47'), ('TB II entre los DMI', 78.0, '78'),
            ('TB II en el total', 52.0, '52')],
           100.0, 330, NAVY,
           'DMI: depresión, manía o hipomanía e intervalo libre. Faedda halló peor respuesta al litio en este patrón (OR 4,4).',
           'kilz99', pitch=14.5)
    return it


# ================================================================== Tundo et al. 2018, ciclo continuo
def tund18(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclo continuo sin intervalo libre: respuesta a largo plazo (2018)', 'CURSO · CICLACIÓN VII',
        'E · P1142 (revisión sistemática y metaanálisis de seis estudios observacionales, Journal of Affective Disorders, 2018) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kilz99'), pg_new('rapidcyc')),
        'Tres de cada diez pacientes ciclan sin intervalo libre, y responden peor al tratamiento de mantenimiento que los que '
        'sí lo tienen.',
        'Metaanálisis (P1142)',
        [('Definición', 'Koukopoulos (1980): depresión y (hipo)manía se suceden sin un intervalo libre de al menos un mes. '
                        'Ciclo largo, menos de cuatro episodios al año; ciclo corto, más de cuatro.'),
         ('Diferencias', 'Lo tiene un 27 % de los pacientes (del 6 al 39 %): inicio más tardío y más depresivo, más virajes y '
                         'peor respuesta antidepresiva a corto plazo.'),
         ('Búsqueda', 'PubMed, CENTRAL y Embase hasta marzo de 2018: 1.899 registros, 61 a texto completo y 6 estudios '
                      'observacionales con 671 pacientes (621 bipolares y 50 esquizoafectivos).'),
         ('Resultado', 'Respondió el 34,0 % con ciclo continuo frente al 49,3 % sin él: diferencia de tasas de éxito de −0,17 '
                       '(IC del 95 %, −0,25 a −0,09), con heterogeneidad baja (I² del 3 %).'),
         ('Estado', 'Apoyada, con reservas: seis estudios observacionales, desenlaces sin cegar y definidos de tres maneras '
                    'distintas (E2).', ESTADO['Apoyada'])],
        'Patrones de curso en los 671 pacientes (P1142)',
        [('Patrón', 524), ('Pacientes', 700), ('Secuencia', 840)],
        [['MDI', '181 (27 %)', 'manía, depresión, intervalo libre'],
         ['DMI', '168 (25 %)', 'depresión, manía, intervalo libre'],
         ['Irregular', '125 (19 %)', 'sin orden fijo'],
         ['Ciclo continuo', '197 (29 %)', 'sin intervalo libre de un mes'],
         ['Respondedores', '34 y 49 %', 'con y sin ciclo continuo']],
        [dict(title='Ciclo corto', pill='E · P1142', body=[
            'El ciclo continuo corto no equivale a la ciclación rápida del DSM-IV: es su forma más grave, con intervalo menor '
            'de un mes, patrón estable, mal pronóstico y peor respuesta (Maj 1999).']),
         dict(title='Tratamientos', pill='E · P1142', body=[
            'Litio en monoterapia en cinco estudios (531 pacientes) y polifarmacia en uno (140). Duración de uno a dos años; la '
            'respuesta se definió por ausencia de episodios, por menos gravedad o por menos ingresos.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores proponen que haya o no intervalo libre se use como especificador de curso; ni el DSM ni la CIE lo '
            'recogen. El patrón DMI y su peor respuesta al litio están en la p. %d.' % pg_new('kilz99')])],
        'tund18')
    _texto(it, 401, 'Lectura del resultado (P1142)',
           'La diferencia se mantuvo al dejar solo los dos estudios con la respuesta mejor definida, los más recientes y con '
           'menos riesgo de sesgo (Faedda 1991 y Tundo 2013): −0,18 (IC del 95 %, −0,32 a −0,04), sin heterogeneidad. Una '
           'diferencia de −0,17 significa que, por cada cien pacientes, responden diecisiete menos con ciclo continuo. Los '
           'estudios de litio se publicaron entre 1980 y 1991, con litemias de 0,5 a 1,0 mmol/L donde constan.',
           'tund18')
    return it


# ================================================================== Miola et al. 2023, meta-revisión: resultados
def miol23t(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclación rápida: suicidio y respuesta al tratamiento (2023)', 'CURSO · CICLACIÓN VIII',
        'E · P1138 (meta-revisión de 22 revisiones sistemáticas y metaanálisis, Journal of Psychiatric Research, 2023) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('miol23p'), pg_new('rctreat')),
        'La ciclación rápida se asocia con fuerza a más intentos de suicidio y a peor respuesta al litio; ningún eutimizante '
        'la controla por completo.',
        'Resultados clínicos (P1138)',
        [('Suicidio', 'Pruebas fuertes (nivel 1): intentos de por vida en el 47,0 % con ciclación rápida frente al 30,2 % sin '
                      'ella, en 9 estudios con 6.568 pacientes (Dong 2019).'),
         ('Respuesta', 'Pruebas fuertes de peor respuesta al litio (OR 0,30; 9 estudios, 1.442 pacientes) y probablemente a '
                       'otros eutimizantes; en estudios prospectivos persiste junto al número de ingresos.'),
         ('Mixtos', 'Pruebas moderadas de más rasgos mixtos (OR 2,89 en tres estudios), aunque los cambios muy rápidos son '
                    'difíciles de distinguir de un estado mixto.'),
         ('Biología', 'Tiroides, resistencia a la insulina, inflamación, ritmos circadianos y glutamato son hipótesis con '
                      'pruebas bajas o muy bajas.'),
         ('Estado', 'Apoyada para el suicidio y la peor respuesta; la eficacia comparada de cada fármaco no está probada en '
                    'ensayos específicos (E2).', ESTADO['Apoyada'])],
        'Tratamientos citados en la meta-revisión (P1138)',
        [('Tratamiento', 524), ('Estudio', 700), ('Resultado', 820)],
        [['Lamotrigina', 'Calabrese 2000', 'estables a 6 meses: 41 frente a 26 %'],
         ['Litio y lamotrigina', 'Zhihan 2022', 'mejoría 82 frente a 54 % (OR 4,26)'],
         ['Levotiroxina', 'Walshaw 2018', 'beneficio de la T4 en 32 resistentes'],
         ['Atípicos', 'Fountoulakis 2017', 'eficaces en la manía; dudas después'],
         ['Antidepresivos', 'Yatham 2018', 'evitarlos o limitarlos']],
        [dict(title='Glucosa', pill='E · P1138', body=[
            'La resistencia a la insulina o la diabetes tipo 2 se asocian a más ciclación rápida y más años con ella, incluso '
            'ajustando por el IMC, y a peor respuesta a los eutimizantes.']),
         dict(title='Tiroides', pill='E · P1138', body=[
            'Seis de diez estudios apoyan la disfunción tiroidea, con el efecto menor en el estudio más grande y mejor; se han '
            'descrito anticuerpos antitiroideos altos aun sin hipo ni hipertiroidismo.']),
         dict(title='Lectura', pill='I', body=[
            'El número de episodios define a la vez la ciclación rápida y la falta de respuesta, así que la asociación es en '
            'parte circular. El metaanálisis de ensayos está en la p. %d.' % pg_new('rctreat')])],
        'miol23t')
    _extra(it, 401, 'Recurrencias en la ciclación rápida, % al mes (Tondo 2003, en P1138)',
           [('Litio', 2.09, '2,09'), ('Carbamazepina', 2.87, '2,87'), ('Valproato', 3.63, '3,63'),
            ('Lamotrigina', 8.57, '8,57'), ('Placebo', 12.5, '12,5')],
           14.0, 330, RED,
           'Agregado de 16 informes con 1.856 pacientes; la comparación entre fármacos no es aleatorizada.',
           'miol23t', pitch=14.5)
    return it


# ================================================================== Calabrese et al. 2001
def cala01(n, part):
    _sync()
    it = _lamina(
        n, part, 'Tratamiento de la ciclación rápida: revisión de Cleveland (2001)', 'TRATAMIENTO · CICLACIÓN II',
        'E/H · P1143 (revisión narrativa del programa de trastornos del ánimo de Case Western, Journal of Affective Disorders, '
        '2001) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('rctreat'), pg_new('miol23t')),
        'Hacia el año 2000, la ciclación rápida predecía el fracaso del litio; el divalproato y la lamotrigina parecían las '
        'mejores monoterapias, casi siempre en estudios abiertos.',
        'Revisión (P1143)',
        [('Concepto', 'Modificador de curso validado en 120 cicladores frente a 119 (Bauer 1994): más mujeres y más clase '
                      'social alta, igual historia familiar y más episodios en el seguimiento.'),
         ('Litio', 'La ciclación rápida predice falta de respuesta al litio en monoterapia, en el 72–82 % según la serie. '
                   'Maj 1998: ciclación en el 26 % de los no respondedores y en ningún buen respondedor.'),
         ('Lamotrigina', 'Calabrese 2000 (324 cicladores, 182 aleatorizados): sin diferencia en el desenlace principal; '
                         'estables a 6 meses el 41 % frente al 26 % con placebo, más en el TB II.'),
         ('Divalproato', 'Seis ensayos abiertos (147 pacientes): efecto antimaníaco marcado y antidepresivo moderado. '
                         'Predicen respuesta el TB II, los estados mixtos y no haber tomado litio.'),
         ('Estado', 'Marco. Revisión narrativa con muchos estudios abiertos del propio grupo; los ensayos posteriores '
                    'matizan varias conclusiones (E6).', ESTADO['Marco'])],
        'Respuesta por fármaco en la ciclación rápida (P1143)',
        [('Fármaco', 524), ('Fuente', 680), ('Respuesta', 860)],
        [['Litio', 'Dunner y Fieve 1974', 'fracaso en 82 frente a 41 %'],
         ['Litio', 'Kukopoulos 1980', 'pobre 72 %, buena 16 %'],
         ['Carbamazepina', '23 estudios, 196', 'aguda: depresión 32 %, manía 52 %'],
         ['Lamotrigina', 'Frye 2000, 23', 'antidepresiva: 45 frente a 19 %'],
         ['Divalproato', 'abierto, 94', 'manía 77 %, depresión 38 %'],
         ['Litio y divalproato', 'abierto, 109', 'bimodal en la mitad']],
        [dict(title='Antidepresivos', pill='E · P1143', body=[
            'En la serie de Kukopoulos, 15 de 21 pacientes que pasaron la depresión sin antidepresivo se estabilizaron; Wehr '
            '(1988) mostró con un diseño cruzado que retirarlos mejora la ciclación.']),
         dict(title='Tiroides y clozapina', pill='E · P1143', body=[
            'La tiroxina en dosis altas, hasta 1,5 veces el límite superior de la T4 libre, dio respuesta parcial en 11 '
            'refractarios (Bauer y Whybrow 1990). La clozapina mejoró la manía y la psicosis, no la depresión.']),
         dict(title='Lectura', pill='H · P1143', body=[
            'Los autores recomiendan pasar pronto a combinaciones si falla la primera línea y evitar los antidepresivos en lo '
            'posible. El metaanálisis actual de ensayos está en la p. %d.' % pg_new('rctreat')])],
        'cala01')
    _extra(it, 401, 'Profilaxis con divalproato en 94 cicladores, % (P1143, tabla 1)',
           [('Manía, respuesta marcada', 77.0, '77'), ('Manía, moderada', 17.0, '17'), ('Manía, nula', 6.0, '6'),
            ('Depresión, respuesta marcada', 38.0, '38'), ('Depresión, moderada', 34.0, '34'), ('Depresión, nula', 27.0, '27')],
           100.0, 330, TEAL,
           'Estudio abierto y naturalista de 17,2 meses de media; el 59 % era resistente o intolerante al litio.',
           'cala01', pitch=14.5)
    return it


# ================================================================== Vo y Dunner 2003
def vo03(n, part):
    _sync()
    it = _lamina(
        n, part, 'Bipolares resistentes con y sin ciclación rápida (Seattle, 2003)', 'TRATAMIENTO · CICLACIÓN III',
        'E · P1144 (revisión retrospectiva de historias de una consulta terciaria, CNS Spectrums, 2003) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('cala01'), pg_new('rctreat')),
        'En una consulta terciaria, los cicladores rápidos resistentes seguían ciclando y el resto seguía deprimido; pocos '
        'habían recibido litio de forma adecuada.',
        'Serie de casos (P1144)',
        [('Muestra', '642 consultas de un centro terciario de Seattle (1998–2001): 157 bipolares, de los que 152 eran '
                     'resistentes al tratamiento (91 mujeres; TB I, II y no especificado).'),
         ('Definiciones', 'Ciclación rápida si alguna vez cumplió criterios DSM-IV (102) frente a 50 que nunca los cumplieron. '
                          'Litio adecuado: más de 6 meses con litemia superior a 0,6 mEq/L.'),
         ('Litio', 'Solo el 30 % de los cicladores rápidos y el 24 % del resto lo habían tomado de forma adecuada, sin '
                   'diferencias entre grupos ni por sexo.'),
         ('Forma', 'Con ciclación rápida, la resistencia era sobre todo ciclación continuada (62 %); sin ella, depresión '
                   'resistente (92 %).'),
         ('Estado', 'Sin diferencias en comorbilidad ni en uso de litio. Revisión retrospectiva, muestra pequeña y sin '
                    'pacientes respondedores para comparar (E4).', ESTADO['Sin diferencias'])],
        'Forma de la resistencia y antecedentes, % (P1144)',
        [('Variable', 524), ('Rápida (102)', 820), ('No rápida (50)', 960)],
        [['Ciclación continuada', '62', '0'],
         ['Depresión resistente', '30', '92'],
         ['Recaída en el mantenimiento', '6', '4'],
         ['Manía resistente', '2', '4'],
         ['Litio adecuado', '30', '24'],
         ['Diagnóstico previo de depresión', '18', '34']],
        [dict(title='Comorbilidad', pill='E · P1144', body=[
            'Más abuso de alcohol (30 frente a 14 %), rasgos obsesivo-compulsivos (36 frente a 4 %) y trastornos alimentarios '
            '(22 frente a 8 %) con ciclación rápida; ninguna diferencia resiste la corrección de Bonferroni.']),
         dict(title='Hipótesis', pill='E · P1144', body=[
            'Los autores esperaban menos litio y más comorbilidad en los no cicladores resistentes; no se confirmó. El '
            'diagnóstico previo erróneo de depresión no bipolar fue más frecuente sin ciclación rápida (p = 0,02).']),
         dict(title='Lectura', pill='I', body=[
            'Ciclación de por vida, consultor único y sin grupo de comparación respondedor. Lo más útil es el dato de '
            'infrautilización del litio y de la TEC en la bipolaridad resistente.'])],
        'vo03')
    _extra(it, 401, 'Tratamientos recibidos, % (P1144, tabla 3)',
           [('Antidepresivos, rápida', 93.0, '93'), ('Antidepresivos, no rápida', 90.0, '90'),
            ('Anticonvulsivos, rápida', 73.0, '73'), ('Anticonvulsivos, no rápida', 58.0, '58'),
            ('Atípicos, rápida', 37.0, '37'), ('Atípicos, no rápida', 26.0, '26')],
           100.0, 330, RED,
           'TEC: 13 cicladores rápidos y 7 no rápidos, en torno al 13 % de cada grupo. Ninguna diferencia fue significativa.',
           'vo03', pitch=14.5)
    return it


# ================================================================== Bräunig 1990
def brau90(n, part):
    _sync()
    it = _lamina(
        n, part, 'Viraje y ciclación rápida en las psicosis de Leonhard (1990)', 'CURSO · CICLACIÓN IX',
        'H · P1145 (revisión conceptual de psicopatología desde la escuela de Leonhard, Psychopathology, 1990) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('bunn72a'), pg_new('kilz99')),
        'Para la escuela de Leonhard, la ciclación rápida es una complicación de curso que comparten las psicosis afectivas '
        'bipolares, las cicloides y las esquizofrenias no sistemáticas.',
        'Revisión conceptual (P1145)',
        [('Marco', 'Leonhard agrupa las psicosis afectivas bipolares, las cicloides y las esquizofrenias no sistemáticas como '
                   'psicosis bipolares polimorfas, con labilidad sindrómica, bipolaridad y viraje.'),
         ('Viraje', 'Paso autóctono o inducido de un síndrome ideal a otro: entre episodios, dentro del episodio entre '
                    'síndromes (de la manía a la confusión) o dentro del síndrome (de la manía alegre a la colérica).'),
         ('Distinciones', 'Propone separar la ciclación pasajera de la persistente, con o sin intervalo libre, primaria o '
                          'secundaria, y autóctona o inducida por fármacos o por etapas como el puerperio o la menopausia.'),
         ('Cicloides', 'Seis síndromes básicos en tres continuos bipolares: angustia y elación, confusión excitada e inhibida, '
                       'hiper e hipomotilidad. La labilidad dentro del episodio es el criterio decisivo.'),
         ('Estado', 'Marco. Revisión conceptual sin datos propios; las cifras proceden de los estudios que cita (E6).',
          ESTADO['Marco'])],
        'Episodios por año según el diagnóstico (P1145)',
        [('Diagnóstico', 524), ('Episodios/año', 760), ('Fuente', 860)],
        [['Depresión unipolar', '0,2', 'Angst y Strassen'],
         ['Psicosis afectiva bipolar', '0,4', 'Angst y Strassen'],
         ['Psicosis cicloide', '0,3', 'Cutting y cols.'],
         ['Paranoide remitente con manía', '0,54', 'Abrams y Taylor'],
         ['Esquizofrenia aguda con manía', '0,94', 'Abrams y Taylor'],
         ['Esquizomanía, con o sin primer rango', '0,94 y 0,82', 'Abrams y Taylor']],
        [dict(title='Perfil', pill='E · P1145', body=[
            'Entre el 70 y el 90 % son mujeres, casi siempre con forma bipolar; la ciclación convencional, con ciclos de 3 días '
            'a 6 meses, aparece hacia los 42 años, y el temperamento hipertímico o ciclotímico consta en el 85 %.']),
         dict(title='Bunney', pill='E · P1145', body=[
            'En los estudios longitudinales de casos únicos, el paso de la depresión a la manía es más corto que el de la manía '
            'a la depresión; hacia la hipomanía se interpone un tramo mixto e inestable.']),
         dict(title='Lectura', pill='I', body=[
            'No hay estudios sistemáticos de ciclación rápida en las psicosis cicloides; el autor sugiere que muchos '
            'cicladores rápidos publicados lo serían en el sentido de Leonhard. El viraje de Bunney, en la p. %d.'
            % pg_new('bunn72a')])],
        'brau90')
    _texto(it, 401, 'Ciclos de 48 horas (P1145)',
           'Kleist (1929) atribuía la variabilidad de la longitud de ciclo a una debilidad constitucional de mecanismos '
           'cerebrales, probablemente mesencefálicos. Los ciclos de 48 horas, con solo nueve casos afectivos publicados (siete '
           'bipolares y dos unipolares), son estables, resisten el tratamiento, afectan más a varones y aparecen sobre todo en '
           'la sexta década; cuanto más estable y duradero es el ritmo, más se aleja la psicosis de lo reversible. En 1894, '
           'Näcke describió la catatonía alternante, con fases hipercinéticas e hipocinéticas cada 48 horas.',
           'brau90')
    return it


for _f in (miol23p, miol23c, taka23, kilz99, tund18, miol23t, cala01, vo03, brau90):
    _f.nofix = True

PLACE = [('6', 'rc08', miol23p), ('6', 'miol23p', miol23c), ('6', 'miol23c', taka23), ('6', 'taka23', kilz99),
         ('6', 'kilz99', tund18), ('6', 'tund18', miol23t), ('6', 'miol23t', cala01), ('6', 'cala01', vo03),
         ('6', 'vo03', brau90)]
