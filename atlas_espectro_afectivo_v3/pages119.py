"""Atlas v4.41 · psicopatología de la manía, lote 2: manía unipolar (P990–P993).

Tres láminas con la ficha común (pages48), en el cap. 1, tras la estructura factorial de la manía:
1. Manía unipolar: historia, familia y mortalidad (P990, 2015).
2. Manía unipolar frente a bipolar I en nueve estudios poblacionales (P991, 2019).
3. Manía unipolar en dos grandes cohortes clínicas: India e Italia (P992, 2021; P993, 2025).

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


# ================================================================== Angst y Grobler 2015
def umhist(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía unipolar: historia, familia y mortalidad (2015)', 'MANÍA · UNIPOLAR',
        'E · P990 (revisión narrativa, 2015) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('kraepcrit'), pg_new('crdcbp')),
        'La manía sin depresión tiene historia, transmisión familiar y mortalidad propias, pero el DSM-5 la sigue incluyendo en el bipolar I.',
        'Argumentos y datos (P990)',
        [('Historia', 'Wernicke separó manía y melancolía; Kleist propuso la dicotomía unipolar-bipolar, Leonhard (1948) acuñó '
                      'los términos y Neele (1949) publicó el estudio genético que separaba las formas.'),
         ('Espectro', 'Desde 1978, Angst separa la manía con depresión leve (Md) del bipolar I (MD): un continuo D, Dm, MD, Md y '
                      'M, con la manía pura (M) en un extremo.'),
         ('Población', 'En el EDSP (Múnich, 3.021 jóvenes, 10 años), la mitad de los maníacos tuvo después depresión mayor; la '
                       'manía unipolar final fue del 1,5 % y la hipomanía unipolar del 3,6 %.'),
         ('Familia', 'En el estudio familiar del NIMH, la manía se agregó en familias (OR 8,3; h² 0,83) más que la depresión '
                     '(OR 2,5), sin transmisión cruzada; en Lausana, OR 6,4 frente a 2,0.'),
         ('Estado', 'Parcial. Revisión narrativa sin búsqueda sistemática; casi todos los estudios clínicos son retrospectivos y '
                    'pequeños, y ninguno no occidental es prospectivo.', ESTADO['Parcial'])],
        'Manía unipolar entre los bipolares en series clínicas (P990, tablas 1–3)',
        [('Conjunto de estudios', 524), ('Pacientes', 820), ('Manía unipolar', 1000)],
        [['Occidentales, todos', '1.525', '19,3 %'],
         ['Occidentales, retrospectivos', '1.086', '23,1 %'],
         ['Occidentales, tres prospectivos', '439', '11,0 %'],
         ['No occidentales, todos', '2.048', '36,8 %'],
         ['Estable a 10 años (Xu y Chen)', '24', '75,0 %'],
         ['Estable con ≥ 4 manías (Yazici)', '34', '88,2 %']],
        [dict(title='Adolescentes de EE. UU.', pill='E · P990', body=[
            'En la NCS-A (10.123 adolescentes), la manía sin depresión mayor tuvo una prevalencia vital del 1,7 % frente al 2,5 % '
            'del bipolar I o II, con inicio más precoz, menos episodios y menos ansiedad.']),
         dict(title='Clínica y tratamiento', pill='E · P990', body=[
            'Más psicosis, más temperamento hipertímico y más antipsicóticos; peor respuesta preventiva al litio en Turquía (13 de '
            '24, 54 %, frente a 63 de 76, 83 %), sin diferencia con valproato.']),
         dict(title='Criterios que proponen', pill='E · P990', body=[
            'Criterio A más amplio (actividad, ánimo elevado o irritable) y sin criterio de exclusión D; diagnósticos de manía (M) '
            'y de manía con depresión menor (Md) codificados en la CIE y el DSM.'])],
        'umhist')
    _extra(it, 405, 'Mortalidad cardiovascular a 50 años de 403 ingresos: razón estandarizada (P990)',
           [('Depresión mayor', 1.32, '1,32'), ('Bipolar II', 1.60, '1,60'), ('Bipolar I', 1.99, '1,99'),
            ('Manía (M, Md)', 3.17, '3,17')],
           3.5, 330, RED,
           'La mortalidad cardiovascular crece a lo largo del espectro y es máxima en la manía unipolar; los autores la atribuyen '
           'a la carga de la manía (actividad excesiva, poco sueño, estilo de vida).',
           'umhist', pitch=14.5)
    return it


# ================================================================== Angst et al. 2019: nueve estudios
def umcomm(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía unipolar frente a bipolar I en nueve encuestas (2019)', 'MANÍA · UNIPOLAR',
        'E · P991 (nueve estudios poblacionales en cinco países, análisis conjunto, 2019) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('umhist'), pg_new('polthermo')),
        'En la población, la manía unipolar es más masculina y tiene la mitad de intentos de suicidio y menos ansiedad que el bipolar I.',
        'Diseño y resultados (P991)',
        [('Estudios', 'Siete de adultos (Zúrich, ZInEP, São Paulo, Pelotas, NCS-R, PsyCoLaus, NESDA) y dos de adolescentes (EDSP, '
                      'NCS-A), en Suiza, Brasil, EE. UU., Países Bajos y Alemania.'),
         ('Grupos', 'Manía unipolar (M o Md, sin depresión mayor): 109 adultos y 195 adolescentes; bipolar I con manía y '
                    'depresión: 323 adultos y 182 adolescentes.'),
         ('Prevalencia', 'La manía unipolar fue cerca de un tercio de la del bipolar I, salvo en los dos estudios de Zúrich, con '
                         'cifras parecidas; en la NCS-A superó al bipolar I.'),
         ('Sin diferencias', 'Edad, edad de inicio de la manía, temperamento hipertímico o ansioso, antecedentes familiares, '
                             'alcohol y sedantes.'),
         ('Estado', 'Parcial. Entrevistas y criterios distintos entre estudios y riesgo de mala clasificación: parte de los '
                    'unipolares, sobre todo adolescentes, tendrá depresiones más tarde.', ESTADO['Parcial'])],
        'Adultos: manía unipolar (n = 109) frente a bipolar I (n = 323) (P991)',
        [('Variable', 524), ('Unipolar', 800), ('Bipolar I', 920), ('OR', 1000)],
        [['Hombres', '52,3 %', '39,9 %', '1,78'],
         ['Intentos de suicidio', '19,3 %', '38,3 %', '0,38'],
         ['Ansiedad generalizada o pánico', '40,4 %', '60,0 %', '0,46'],
         ['Bulimia o atracones', '6,5 %', '15,3 %', '0,38'],
         ['Trastorno por drogas', '22,4 %', '32,8 %', '0,50'],
         ['Alcohol', '43,1 %', '34,6 %', 'n. s.']],
        [dict(title='Adolescentes', pill='E · P991', body=[
            'Las mismas direcciones: más varones y menos ansiedad; los intentos de suicidio fueron del 5,6 % frente al 22,0 %.']),
         dict(title='NESARC', pill='E · P991', body=[
            'En la encuesta de EE. UU., la manía unipolar rondó el 0,2 %; la ansiedad generalizada y el TDAH predijeron el paso '
            'a bipolar.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores piden un diagnóstico propio, para clínica e investigación: mezclarla con el bipolar I hace más '
            'heterogéneas las muestras.'])],
        'umcomm')
    _extra(it, 405, 'Adultos: intentos de suicidio y ansiedad, en % (P991)',
           [('Suicidio, unipolar', 19.3, '19,3'), ('Suicidio, bipolar I', 38.3, '38,3'),
            ('Ansiedad, unipolar', 40.4, '40,4'), ('Ansiedad, bipolar I', 60.0, '60,0')],
           70, 330, PURPLE,
           'Modelos lineales mixtos ajustados por sexo, edad y estudio de origen. Ansiedad: ansiedad generalizada o pánico a lo '
           'largo de la vida.',
           'umcomm', pitch=14.5)
    return it


# ================================================================== Grover et al. 2021 y Manchia et al. 2025
def umclin(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía unipolar en dos cohortes clínicas: India e Italia (2021–2025)', 'MANÍA · UNIPOLAR',
        'E · P992 (14 centros de la India, 773 pacientes, 2021) y P993 (centros Lucio Bini de Cagliari y Roma, 1.273 pacientes, 2025) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('umcomm'), pg_new('adthermo')),
        'La cifra de manía unipolar depende de la definición y del seguimiento: cuanto más se observa, menos pacientes la conservan.',
        'Diseño y resultados (P992, P993)',
        [('India', 'BiD-CoIN: bipolares con al menos 10 años de enfermedad en 14 hospitales generales; 714 analizados. La manía '
                   'unipolar bajó del 20,3 al 5,4 % al exigir ≥ 4 manías y ≥ 5 años de seguimiento (P992).'),
         ('Italia', '63 manías unipolares entre 1.273 bipolares (4,95 %) en 18,2 años de riesgo; solo hipomanías, el 0,31 %. '
                     'La proporción observada cayó al alargarse el seguimiento (P993).'),
         ('Perfil', 'En Italia, 65,1 % de varones frente a 41,9 %; 59 de los 63 eran bipolares I. Primer episodio psicótico, '
                    '45,9 frente a 7,01 %; depresivo, 0 frente a 57,5 % (P993).'),
         ('Carga', 'Antes del centro, 49,5 % del tiempo en (hipo)manía frente a 12,0 % y 1,25 frente a 0,27 ingresos al año; en '
                   'el seguimiento, 13,9 frente a 7,19 %. Más desempleo (25,9 frente a 12,1 %) (P993).'),
         ('Estado', 'Parcial. Cohortes de centros terciarios y datos en parte retrospectivos; las definiciones de manía '
                    'unipolar no coinciden entre estudios.', ESTADO['Parcial'])],
        'India: manía unipolar (n = 42) frente a bipolar (n = 672) (P992)',
        [('Variable', 524), ('Unipolar', 860), ('Bipolar', 1000)],
        [['Intentos de suicidio', '7,1 %', '33,6 %'],
         ['Algún episodio psicótico', '64,3 %', '38,8 %'],
         ['Algún ingreso', '83,3 %', '50,2 %'],
         ['Manías por año de enfermedad', '0,40', '0,21'],
         ['Duración del episodio, meses', '1,74', '2,95'],
         ['Solo eutimizante', '30,9 %', '14,4 %']],
        [dict(title='Suicidio y comorbilidad', pill='E · P993', body=[
            'Actos suicidas en el 4,84 % frente al 23,1 % y comorbilidad médica en el 32,0 % frente al 61,3 %; en el análisis '
            'multivariante, no ser suicida dio OR 6,34.']),
         dict(title='Tratamiento', pill='E · P993', body=[
            'Litio, 52,8 frente a 33,7 %; antipsicóticos, 63,6 frente a 31,0 %; antidepresivos, 2,22 frente a 60,1 %. En la '
            'India, dosis de litio de 946 frente a 800 mg/d (P992).']),
         dict(title='Lectura', pill='I', body=[
            'Las series occidentales dan cifras bajas con seguimientos largos; en la India, la definición estricta deja el 5,4 %%. '
            'Los hallazgos coinciden con los poblacionales (p. %d): menos suicidio y más carga maníaca.' % pg_new('umcomm')])],
        'umclin')
    _extra(it, 405, 'Italia: manía unipolar frente al resto de bipolares, en % (P993)',
           [('1.er episodio psicótico, UPM', 45.9, '45,9'), ('1.er episodio psicótico, TB', 7.01, '7,01'),
            ('Actos suicidas, UPM', 4.84, '4,84'), ('Actos suicidas, TB', 23.1, '23,1'),
            ('Antidepresivos, UPM', 2.22, '2,22'), ('Antidepresivos, TB', 60.1, '60,1')],
           70, 330, TEAL,
           'UPM: manía unipolar recurrente sin episodios depresivos mayores. TB: los demás bipolares de los mismos centros.',
           'umclin', pitch=13.0)
    return it


for _f in (umhist, umcomm, umclin):
    _f.nofix = True

PLACE = [('1', 'gpinto03', umhist), ('1', 'umhist', umcomm), ('1', 'umcomm', umclin)]
