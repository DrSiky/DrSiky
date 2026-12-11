"""Atlas v4.61 · depresión bipolar frente a unipolar, lote 12: biología comparada (P1093–P1097).

Cinco láminas con la ficha común (pages48), en el cap. 10 tras almeida13: anisotropía fraccional en las dos depresiones
(P1093, 2017), señalización por proteínas G post mortem (P1094, 2013), vía de la melatonina (P1095, 2021), inflamación y
fenotipo de la depresión bipolar (P1096, 2023) y revisión sistemática de metabolómica (P1097, 2019).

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


# ================================================================== Repple et al. 2017
def repple17(n, part):
    _sync()
    it = _lamina(
        n, part, 'Anisotropía fraccional en las dos depresiones: DTI en Münster (2017)', 'NEUROIMAGEN · POLARIDAD',
        'E · P1093 (transversal con DTI, 39 TB y 43 TDM en episodio depresivo y 42 controles, Bipolar Disorders, 2017) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('almeida13'), pg_new('neuroman')),
        'En plena depresión, el TB tuvo menos anisotropía que el TDM en el haz corticoespinal y el fascículo longitudinal '
        'superior derechos y en la rodilla del cuerpo calloso.',
        'Diseño y resultados (P1093)',
        [('Muestra', 'Münster: 39 TB (28 TB I y 11 TB II), 43 TDM y 42 controles de edad y sexo similares; todos los pacientes '
                     'en un episodio depresivo mayor (SCID, DSM-IV), con HAM-D de 23,0 y 22,2.'),
         ('Método', 'DTI a 3 T con 20 direcciones; análisis por vóxel de la sustancia blanca (FA mayor de 0,2) con p de 0,001 y '
                    'corrección por tamaño de clúster, más regiones de interés definidas a priori.'),
         ('Perfil', 'El grupo bipolar tenía más episodios depresivos (6,8 frente a 3,6) y más tiempo de enfermedad (151 frente '
                    'a 94 meses), y tomaba más eutimizantes y antipsicóticos.'),
         ('Sustancia gris', 'Análisis exploratorio: menos FA en los giros frontal medio izquierdo y frontal inferior derecho en '
                            'el TDM, y en el giro medial superior izquierdo en el TB; sin diferencia entre ambos.'),
         ('Estado', 'Parcial. Muestra pequeña, de un solo centro y medicada de forma distinta; clústeres pequeños y '
                    'correlaciones clínicas sin corregir (E4).', ESTADO['Parcial'])],
        'Menor anisotropía fraccional: hallazgos (P1093)',
        [('Comparación', 524), ('Región', 760), ('k', 960), ('Z', 1050)],
        [['TDM frente a controles', 'corticoespinal derecho', '16', '4,34'],
         ['TB frente a TDM, vóxel', 'corticoespinal y FLS dcho.', '16', '3,87'],
         ['TB frente a TDM, ROI', 'rodilla callosa izquierda', '49', '3,57'],
         ['TB frente a TDM, ROI', 'rodilla callosa derecha', '61', '3,27']],
        [dict(title='Frente a controles', pill='E · P1093', body=[
            'El TB tuvo menos FA en el haz corticoespinal y el fascículo longitudinal superior derechos, y ambos grupos en la '
            'cápsula interna derecha. Con un umbral más laxo, el TB también difirió del TDM en el cíngulo posterior.']),
         dict(title='Covariables', pill='E · P1093', body=[
            'Las diferencias se mantuvieron al añadir episodios, tiempo de enfermedad y carga de medicación. En el TB, la FA '
            'callosa se relacionó con el tiempo desde el inicio, sin corrección múltiple.']),
         dict(title='Lectura', pill='I', body=[
            'Encaja con el patrón bilateral y callosal de la revisión de 2013 (p. %d), pero no es un marcador diagnóstico: no se '
            'describe el solapamiento individual y la cronicidad del TB confunde.' % pg_new('almeida13')])],
        'repple17')
    _extra(it, 405, 'Medicación en el momento del estudio (P1093, tabla 1)',
           [('TB: eutimizante (23 de 39)', 59.0, '59 %'), ('TDM: eutimizante (5 de 43)', 11.6, '12 %'),
            ('TB: antipsicótico (34 de 39)', 87.2, '87 %'), ('TDM: antipsicótico (10 de 43)', 23.3, '23 %')],
           100.0, 330, PURPLE,
           'IRSN en 8 TB y 22 TDM. Según los autores, la carga global de medicación (3,1 frente a 2,1) no difirió (p 0,25).',
           'repple17')
    return it


# ================================================================== Tomita et al. 2013
def tomita13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Señalización por proteínas G en el cerebro: TB frente a TDM (2013)', 'BIOLOGÍA · POST MORTEM',
        'E · P1094 (post mortem, cingulado anterior y prefrontal dorsolateral, 6 TB I, 14 TDM y 14 controles, Frontiers in '
        'Genetics, 2013) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('almeida13'), pg_new('markers')),
        'En el cingulado anterior, los transcritos que frenan la vía del AMPc subieron en el TB y bajaron en el TDM; dos '
        'receptores huérfanos, GPR37 y GPRC5B, cambiaron en sentido opuesto.',
        'Diseño y resultados (P1094)',
        [('Muestra', 'Banco de cerebros de Irvine, con muerte súbita (agonía menor de 1 h), pH mayor de 6,6 y ARN íntegro: 6 TB '
                     'I, 9 TDM y 7 controles, más una cohorte de réplica de 5 TDM y 7 controles.'),
         ('Método', 'Micromatrices por duplicado en dos laboratorios, 445 genes de la señalización por proteínas G, FDR del 5 % '
                    'y confirmación por PCR cuantitativa de los cambios mayores del 20 %.'),
         ('AMPc', 'En el TB subieron seis de 39 transcritos que reprimen la vía (GNAI1 +40 %, PDE1A +24 %, PKIA +17 %); en el '
                  'TDM bajaron RGS20 (−29 %), PDE8A (−23 %) y PPP1R3C (−63 %).'),
         ('Fosfoinosítidos', 'En el TB subieron INPP1 (+25 %), diana del litio, y las PI3K; en el TDM cambiaron PRKCB1, ITPR1, '
                             'INPP5F e ITPKB, y bajó el receptor B de la endotelina (−31 %).'),
         ('Estado', 'Parcial. Seis casos bipolares sin réplica, muchas muertes por suicidio y medicación heterogénea; los '
                    'enriquecimientos por vía solo son nominales (q 0,36) (E4).', ESTADO['Parcial'])],
        'PCR cuantitativa en el cingulado anterior (P1094, tabla 3)',
        [('Gen', 524), ('Función', 700), ('TB', 920), ('TDM', 1040)],
        [['GPR37', 'receptor huérfano', '+54 %', '−63 %'],
         ['GPRC5B', 'receptor huérfano', '+47 %', '−54 %'],
         ['NPY', 'neuropéptido Y', '+38 %', 'no medido'],
         ['RGS20 y PPP1R3C', 'frenos del AMPc', 'no medido', '−37 y −46 %']],
        [dict(title='Huérfanos', pill='E · P1094', body=[
            'GPR37 y GPRC5B fueron los más constantes: subieron en el TB y bajaron en el TDM en las dos cohortes. La hibridación '
            'in situ situó GPR37 sobre todo en la sustancia blanca subcortical.']),
         dict(title='Litio', pill='E · P1094', body=[
            'INPP1 subió un 22 % en el TB por PCR. Los tres pacientes que tomaban litio tenían señales algo menores de INPP1 y '
            'PIK3C2B, sin significación.']),
         dict(title='Lectura', pill='I', body=[
            'La hipótesis de un AMPc «activado» en el TB y «embotado» en el TDM es sugerente pero frágil: seis casos, una '
            'región con casi todo el efecto y sin medida de proteína ni de función.'])],
        'tomita13')
    _extra(it, 405, 'Genes que superan el FDR (P1094)',
           [('TB, cingulado anterior', 10, '10'), ('TDM, cingulado anterior', 10, '10'),
            ('TB, prefrontal dorsolateral', 1, '1'), ('TDM, prefrontal dorsolateral', 5, '5')],
           12.0, 330, TEAL,
           'Unas tres veces más cambios en el cingulado anterior que en la corteza prefrontal dorsolateral, de 445 genes '
           'estudiados.',
           'tomita13')
    return it


# ================================================================== Dmitrzak-Weglarz et al. 2021
def dmit21(n, part):
    _sync()
    it = _lamina(
        n, part, 'La vía de la melatonina en la depresión bipolar y la unipolar (2021)', 'BIOLOGÍA · RITMOS',
        'E · P1095 (casos y controles, 53 TB y 41 TDM ingresados por depresión y 84 controles, Frontiers in Pharmacology, 2021) '
        '| I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('chrono'), pg_new('seasonal')),
        'La melatonina sérica matinal fue más baja en las dos depresiones y siguió baja tras la respuesta; serotonina y enzimas '
        'solo se alteraron en el TB, sin diferencia directa entre ambos.',
        'Diseño y resultados (P1095)',
        [('Muestra', 'Poznań, de 2017 a 2019: 53 TB (CIE-10 F31) y 41 depresiones recurrentes (F33) ingresados con HDRS mayor '
                     'de 20, al menos en su segundo episodio, y 84 controles sanos de edad similar.'),
         ('Perfil', 'El TB empezó antes (27,6 frente a 35,2 años), tenía más ingresos (7,4 frente a 1,9) y un BDI algo mayor; '
                    'la HDRS inicial fue igual (25,9 y 25,5).'),
         ('Medida', 'Sangre de 7 a 9 h en ayunas, al ingreso y tras la respuesta: serotonina, AANAT, ASMT y melatonina por '
                    'ELISA, y 15 polimorfismos de seis genes de la vía.'),
         ('Genética', 'Frente a los controles, el TB se asoció a dos variantes de AANAT (rs8150, p 0,028; rs3760138, p 0,043), '
                      'sin corrección por comparaciones múltiples.'),
         ('Estado', 'Parcial. Muestra pequeña, una sola toma matinal, ELISA de uso en investigación y tratamiento libre; TB y '
                    'TDM nunca difirieron de forma significativa (E4).', ESTADO['Parcial'])],
        'Suero al ingreso, medias (P1095, tabla 3)',
        [('Marcador', 524), ('TB', 800), ('TDM', 920), ('Controles', 1040)],
        [['Serotonina (ng/ml)', '26,0', '31,3', '36,7'],
         ['AANAT (ng/ml)', '2,07', '2,29', '1,60'],
         ['ASMT (ng/ml)', '5,97', '5,19', '4,01'],
         ['Melatonina (pg/ml)', '1.268', '1.508', '2.329']],
        [dict(title='Al ingreso', pill='E · P1095', body=[
            'En el TB, las cuatro cifras difirieron de los controles (serotonina y melatonina más bajas, enzimas más altas); en '
            'el TDM, solo la melatonina. TB frente a TDM: ninguna diferencia significativa.']),
         dict(title='Tras la respuesta', pill='E · P1095', body=[
            'La melatonina subió en los dos grupos (TB 1.874; TDM 2.266 pg/ml), pero siguió por debajo de los controles; en el '
            'TDM, AANAT y ASMT quedaron por encima de ellos.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores ven una alteración más grave en el TB, pero la comparación directa no fue significativa. Las cifras '
            'absolutas dependen del ELISA y no son trasladables a otros laboratorios.'])],
        'dmit21')
    _extra(it, 401, 'Melatonina sérica, pg/ml (P1095, tabla 3)',
           [('TB al ingreso', 1268, '1.268'), ('TDM al ingreso', 1508, '1.508'), ('TB tras la respuesta', 1874, '1.874'),
            ('TDM tras la respuesta', 2266, '2.266'), ('Controles', 2329, '2.329')],
           2500.0, 330, NAVY,
           'Frente a los controles: TB p menor de 0,0001 al ingreso y 0,0001 después; TDM menor de 0,0001 y 0,016. Un estudio '
           'piloto con agomelatina mostró vías inflamatorias reprimidas.',
           'dmit21', pitch=14.5)
    return it


# ================================================================== Jones et al. 2023
def jones23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Inflamación y fenotipo de la depresión bipolar en Pakistán (2023)', 'BIOLOGÍA · INFLAMACIÓN',
        'E · P1096 (análisis transversal del ensayo MINDCARE, 266 TB I y II en episodio depresivo, CNS Spectrums, 2023) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('biocourse'), pg_new('markers')),
        'El 71 % tenía una PCR mayor de 3 mg/l; la inflamación se asoció al retardo motor, la hipersomnia, la fatiga y la '
        'anhedonia, y a menos ideación suicida.',
        'Diseño y resultados (P1096)',
        [('Muestra', 'Pacientes ambulatorios de cuatro ciudades de Pakistán (2016 a 2019), de 18 a 65 años, con TB I o II en '
                     'episodio depresivo y al menos dos psicotropos: 266, el 71 % varones; PCR basal en 237.'),
         ('Medida', 'PCR por aglutinación en látex; inflamación de bajo grado por encima de 3 mg/l. Ítems y agrupaciones de la '
                    'HDRS-24, con ajuste por IMC, nivel socioeconómico, edad y sexo.'),
         ('Contexto', 'El ensayo original no halló beneficio de la minociclina ni del celecoxib frente a placebo; este análisis '
                      'busca qué perfil clínico podría responder a un antiinflamatorio.'),
         ('Fármacos', 'Tomar un antipsicótico se asoció a menos inflamación (OR 0,39) y tomar una benzodiacepina, a más (OR '
                      '2,70).'),
         ('Estado', 'Parcial. Transversal, solo PCR y por un método poco sensible, sin grupo unipolar y con agrupaciones de '
                    'síntomas definidas a partir de los propios resultados (E4).', ESTADO['Parcial'])],
        'Síntomas e inflamación de bajo grado, OR ajustada (P1096)',
        [('Ítem o agrupación de la HDRS-24', 524), ('OR', 880), ('IC 95 %', 1000)],
        [['Retardo motor (ítem 23)', '2,33', '1,58 a 3,43'],
         ['Hipersomnia (ítem 14)', '2,20', '1,12 a 4,36'],
         ['Agrupación de energía', '1,82', '1,39 a 2,39'],
         ['Suicidalidad (ítem 18)', '0,68', '0,51 a 0,90']],
        [dict(title='Otros síntomas', pill='E · P1096', body=[
            'También se asociaron la anhedonia (OR 1,41), los síntomas gastrointestinales (2,11), el ansia de carbohidratos (1,72) '
            'y la fatigabilidad (1,51); el insomnio medio, en sentido inverso (0,61).']),
         dict(title='Prevalencia', pill='E · P1096', body=[
            'El 70,9 % supera con mucho el 10,1 % de una muestra bipolar china y el 20 a 40 % de las series occidentales que '
            'citan los autores; el tratamiento y el nivel socioeconómico pueden pesar.']),
         dict(title='Lectura', pill='I', body=[
            'El perfil se parece al descrito en el TDM (energía, apetito, sueño, anhedonia): no separa las dos depresiones, pero '
            'orienta a qué pacientes incluir en los ensayos con antiinflamatorios.'])],
        'jones23')
    _extra(it, 401, 'Media del ítem según la PCR (P1096, tabla 2)',
           [('Retardo motor, PCR menor de 3', 0.46, '0,46'), ('Retardo motor, PCR mayor de 3', 1.21, '1,21'),
            ('Hipersomnia, PCR menor de 3', 0.09, '0,09'), ('Hipersomnia, PCR mayor de 3', 0.32, '0,32'),
            ('Suicidalidad, PCR menor de 3', 1.64, '1,64'), ('Suicidalidad, PCR mayor de 3', 1.13, '1,13')],
           2.0, 330, RED,
           'Puntuaciones de cada ítem de la HDRS-24 (69 con PCR de hasta 3 mg/l y 168 por encima). Diferencias con p de 0,001 '
           'o menos, 0,019 y 0,002.',
           'jones23', pitch=14.5)
    return it


# ================================================================== MacDonald et al. 2019
def macd19(n, part):
    _sync()
    it = _lamina(
        n, part, 'Metabolómica de la depresión mayor y del TB: revisión sistemática (2019)', 'BIOLOGÍA · MARCADORES',
        'E · P1097 (revisión sistemática de 266 estudios de metabolómica y espectroscopia, sin metaanálisis, Am J Med Genet B, '
        '2019) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('markers'), pg_new('almeida13')),
        'De 249 metabolitos alterados, la mayoría sin dirección constante: en ambos trastornos sube la alanina y baja la '
        'fenilalanina, y la vía glutamatérgica encabeza las dos listas.',
        'Lo que reúne la revisión (P1097)',
        [('Búsqueda', 'Diez bases hasta octubre de 2017: 7.590 registros cribados y 266 estudios incluidos con espectroscopia, '
                      'cromatografía, espectrometría de masas o RMN en sangre, orina o LCR.'),
         ('Recuento', 'Un metabolito se contó como alterado en una dirección si lo apoyaban al menos dos estudios y los estudios '
                      'a favor superaban en dos o más a los contrarios.'),
         ('Espectroscopia', 'En ambos, menos N-acetilaspartato y creatina y más colina y lactato; en el TDM, además, menos '
                            'glutamato, GABA, glutatión y fosfocreatina, y en el TB, menos fosfato inorgánico.'),
         ('Comunes', 'De 29 metabolitos alterados en los dos trastornos, 15 tuvieron la misma dirección; solo el piruvato fue '
                     'opuesto, alto en el TB y bajo en el TDM.'),
         ('Estado', 'Parcial. Recuento de votos sin tamaño del efecto ni evaluación de calidad, con fases y tejidos mezclados y '
                    'una búsqueda centrada en la depresión (E2).', ESTADO['Parcial'])],
        'Candidatos a separar las dos depresiones (P1097)',
        [('Metabolito', 524), ('Trastorno', 840), ('Estudios', 980)],
        [['Glutamato, citrato y formiato (suben)', 'TDM', '6 o más'],
         ['Valina (baja)', 'TDM', '6 o más'],
         ['Ácido eicosapentaenoico', 'TB', '3 o más'],
         ['5-hidroxihexanoico y adípico (suben)', 'TB', '3 o más']],
        [dict(title='Panel propuesto', pill='E · P1097', body=[
            'Proponen 16 marcadores: nueve comunes citados siete o más veces (lactato, alanina, glicina, fenilalanina, tirosina, '
            'sorbitol, piroglutamato, aminoetanol e hipurato) y los siete de la tabla.']),
         dict(title='Vías', pill='E · P1097', body=[
            'De 22 vías significativas, 10 son compartidas; encabeza todas la de alanina, aspartato y glutamato. Solo en el TB '
            'aparecen la β-alanina, los glicerofosfolípidos y la tirosina.']),
         dict(title='Lectura', pill='I', body=[
            'Es un inventario, no una prueba: ningún metabolito se ha validado de forma prospectiva para distinguir el TB del TDM, '
            'y muchos cambian de dirección según el tejido.'])],
        'macd19')
    _extra(it, 405, 'Metabolitos alterados por trastorno (P1097)',
           [('TDM: en algún estudio', 232, '232'), ('TDM: en más de un estudio', 111, '111'),
            ('TB: en algún estudio', 90, '90'), ('TB: en más de un estudio', 48, '48')],
           250.0, 330, NAVY,
           'Hay muchos menos estudios del TB. Los autores cuentan 249 metabolitos distintos en total.',
           'macd19')
    return it


for _f in (repple17, tomita13, dmit21, jones23, macd19):
    _f.nofix = True

PLACE = [('10', 'almeida13', repple17), ('10', 'repple17', tomita13), ('10', 'tomita13', dmit21),
         ('10', 'dmit21', jones23), ('10', 'jones23', macd19)]
