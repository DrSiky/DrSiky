"""Atlas v4.39 · psicopatología de la manía, lote 1: estructura factorial (P985–P989).

Cuatro láminas con la ficha común (pages48), todas en el cap. 1, tras la clínica clásica de la manía:
1. La estructura de la manía en 12 estudios factoriales (P985, 2020).
2. Siete síndromes y cuatro subtipos en 576 maníacos de Múnich (P986, 2002).
3. EPIMAN: la manía vista por el clínico y por el paciente (P987, 2003; P988, 2001).
4. Cinco dimensiones con la YMRS y la HDRS en Vitoria (P989, 2003).

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Martino, Valerio y Parker 2020
def martino20(n, part):
    _sync()
    it = _lamina(
        n, part, 'La estructura de la manía en 12 estudios factoriales (2020)', 'MANÍA · ESTRUCTURA',
        'E · P985 (revisión de 12 estudios de análisis factorial, 3.039 pacientes, 2020) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('maniamood'), pg_new('energya')),
        'La hiperactividad, no el ánimo elevado, es el rasgo que más se repite en el primer factor de los estudios de manía.',
        'Diseño y resultados (P985)',
        [('Diseño', 'PubMed y PsycINFO hasta agosto de 2019: 12 estudios con 3.039 adultos en episodio maníaco, evaluados con '
                    'escalas del clínico y analizados con componentes principales o análisis factorial exploratorio.'),
         ('Armonización', 'Los ítems de cada escala se tradujeron a 37 rasgos comunes y solo se aceptaron cargas mayores de 0,4. '
                          'Solo seis rasgos estaban en todos los estudios.'),
         ('Hallazgo', 'La hiperactividad apareció en el primer factor en 9 estudios y tuvo la carga más alta en 6; el habla y el '
                      'pensamiento acelerados la acompañaban con cargas mayores que las del ánimo.'),
         ('Otras dimensiones', 'Lo depresivo-ansioso y lo irritable-agresivo formaron dimensiones propias; el sueño quedó aislado y '
                               'la psicosis se agrupó con grandiosidad, falta de insight y mal juicio.'),
         ('Estado', 'Parcial. Revisión sin metaanálisis de estudios en su mayoría hospitalarios y medicados; los autores piden '
                    'leerla como indicativa y no extenderla a la hipomanía.', ESTADO['Parcial'])],
        'Dimensiones que se repiten en los estudios (P985)',
        [('Dimensión', 524), ('Rasgos que la forman', 760), ('Frecuencia', 1000)],
        [['Núcleo maníaco', 'Hiperactividad, habla, pensamiento', 'F1 en 9 de 12'],
         ['Ánimo elevado', 'Con el núcleo, a menudo', 'F1 en 5'],
         ['Irritable-agresiva', 'Irritabilidad, agresividad', 'F1 en 3'],
         ['Depresivo-ansiosa', 'Tristeza, culpa, ansiedad', 'F1 en 2, F2 en 3'],
         ['Psicosis', 'Grandiosidad, insight, juicio', 'Frecuente'],
         ['Sueño', 'Insomnio, menos sueño', 'Factor aislado']],
        [dict(title='Criterios que proponen', pill='E · P985', body=[
            'Cinco o más rasgos durante una semana: al menos uno de actividad, habla o pensamiento; al menos uno de reactividad del '
            'ánimo (elevado, irritable o depresivo), y otros rasgos maníacos.']),
         dict(title='Manía y estados mixtos', pill='E · P985', body=[
            'En los dos estudios mayores, la estructura factorial de los episodios maníacos y mixtos no difirió, lo que apoya el '
            'especificador mixto del DSM-5 frente al episodio mixto.']),
         dict(title='Lectura', pill='I', body=[
            'Coincide con la energía o actividad que el DSM-5 añadió al criterio A (p. %d); el ánimo es heterogéneo, una '
            'reactividad aumentada más que una tonalidad.' % pg_new('energya')])],
        'martino20')
    _extra(it, 395, 'Rasgo que encabeza el primer factor: n.º de estudios de 12 (P985)',
           [('Hiperactividad', 9, '9'), ('Ánimo elevado', 5, '5'), ('Irritabilidad', 3, '3'),
            ('Depresivo-ansioso', 2, '2')],
           12, 330, NAVY,
           'Un rasgo puede aparecer en el primer factor junto con otros. La hiperactividad tuvo además la carga más alta en 6 '
           'de los 12 estudios.',
           'martino20', pitch=14.5)
    return it


# ================================================================== Sato et al. 2002: Múnich
def sato02(n, part):
    _sync()
    it = _lamina(
        n, part, 'Siete síndromes y cuatro subtipos en 576 maníacos (2002)', 'MANÍA · SUBTIPOS',
        'E · P986 (cohorte hospitalaria, 576 pacientes, Múnich 1980–1997, 2002) | I · el estado lo asigna el atlas | relación '
        'con pp. %d y %d' % (pg_new('martino20'), pg_new('mixsubtypes')),
        'Depresión, agresividad y psicosis no se suman en la manía: cada una define un subtipo distinto junto a la manía pura.',
        'Diseño y resultados (P986)',
        [('Muestra', '576 ingresos consecutivos con episodio maníaco DSM-IV, mixto o no; 51 % mujeres, edad media de 38,6 años y '
                     '58 (10 %) mixtos según el DSM-IV.'),
         ('Método', '37 síntomas del sistema AMDP al ingreso; componentes principales con rotación varimax, análisis factorial '
                    'confirmatorio y conglomerados de Ward.'),
         ('Factores', 'Siete factores explicaron el 50,9 % de la varianza: ánimo depresivo, agresividad irritable, insomnio, '
                      'inhibición psicomotora y del pensamiento, manía pura, labilidad-agitación y psicosis.'),
         ('Subtipos', 'Pura (224), agresiva (177), psicótica (107) y depresiva o mixta (68); la inhibición depresiva marcó a la '
                      'mixta, como en los estados mixtos de Kraepelin.'),
         ('Estado', 'Parcial. Un solo centro, evaluación al ingreso y pacientes medicados; los subtipos no se siguieron a lo largo '
                    'del episodio.', ESTADO['Parcial'])],
        'Cuatro subtipos de manía aguda (P986, tabla 3)',
        [('Subtipo', 524), ('Suicidalidad', 700), ('Mixto DSM-IV', 860), ('GAF al alta', 1000)],
        [['Pura (n = 224)', '4 %', '2 %', '73,3'],
         ['Agresiva (n = 177)', '4 %', '0 %', '65,2'],
         ['Psicótica (n = 107)', '9 %', '12 %', '65,8'],
         ['Depresiva o mixta (n = 68)', '25 %', '60 %', '64,9']],
        [dict(title='Inhibición depresiva', pill='E · P986', body=[
            'Pensamiento enlentecido e inhibido, inhibición psicomotora y del impulso formaron un factor propio, separado del ánimo '
            'depresivo: un maníaco no siempre está acelerado.']),
         dict(title='Mujeres y psicosis', pill='E · P986', body=[
            'Las mujeres fueron el 64 % del subtipo psicótico y el 42 % del agresivo; la manía pura tuvo el mejor funcionamiento '
            'al alta y menos síntomas residuales que la agresiva.']),
         dict(title='Lectura', pill='I', body=[
            'Solo el 60 % del subtipo mixto cumplía el episodio mixto del DSM-IV: la definición categórica deja fuera manías con '
            'carga depresiva clara.'])],
        'sato02')
    _extra(it, 395, 'Varianza explicada por cada factor, en % (P986, tabla 1)',
           [('Ánimo depresivo', 13.6, '13,6'), ('Agresividad irritable', 9.7, '9,7'), ('Insomnio', 6.9, '6,9'),
            ('Inhibición', 5.8, '5,8'), ('Manía pura', 5.2, '5,2'), ('Labilidad-agitación', 5.0, '5,0'),
            ('Psicosis', 4.7, '4,7')],
           15.0, 330, PURPLE,
           'Ajuste confirmatorio aceptable (RMSEA 0,048), estable entre sexos y entre menores y mayores de 40 años.',
           'sato02', pitch=13.0)
    return it


# ================================================================== EPIMAN: Akiskal et al. 2001 y 2003
def epiman(n, part):
    _sync()
    it = _lamina(
        n, part, 'EPIMAN: la manía según el clínico y el paciente (2001–2003)', 'MANÍA · DIMENSIONES',
        'E · P987 (2003) y P988 (2001), 104 ingresados en Francia | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('sato02'), pg_new('fagmix')),
        'La activación es el eje de la manía; la «disforia» encubre dos cosas distintas, lo depresivo y lo irritable-hostil.',
        'Diseño y resultados (P987, P988)',
        [('Muestra', '104 maníacos DSM-IV ingresados en cuatro centros franceses; 65,4 % mujeres, edad media de 43 años; 64,5 % '
                     'manía pura y 35,5 % disfórica (dos o más síntomas depresivos).'),
         ('Clínico', 'La escala de Beigel-Murphy dio siete factores: desinhibición-inestabilidad, paranoia-hostilidad, déficit, '
                     'grandiosidad-psicosis, euforia, depresión e hipersexualidad (P987).'),
         ('Paciente', 'Las escalas analógicas de Ahearn y Carroll dieron otros siete: expansividad, activación, aceleración, '
                      'ansiedad-depresión, desinhibición social, sueño e ira (P988).'),
         ('Coincidencia', 'La depresión fue lo que más coincidió entre clínico y paciente; el paciente detecta mejor lo ansioso y lo '
                          'depresivo, y no reconoce su distraibilidad.'),
         ('Estado', 'Parcial. Muestra pequeña para el número de ítems y análisis transversales; los autores la consideran '
                    'infrapotente. Estudio financiado por Sanofi.', ESTADO['Parcial'])],
        'Factores del clínico: manía pura frente a disfórica (P987, tabla 7)',
        [('Factor', 524), ('Pura (n = 68)', 820), ('Disfórica (n = 36)', 1000)],
        [['F1 Desinhibición', '92', '84'],
         ['F2 Hostilidad', '26', '28'],
         ['F3 Déficit', '30', '23 (p = 0,04)'],
         ['F5 Euforia', '26', '18 (p = 0,003)'],
         ['F6 Depresión', '12', '23'],
         ['Total de la escala', '219', '201']],
        [dict(title='Temperamento', pill='E · P987', body=[
            'El factor depresivo se asoció a los temperamentos depresivo (r = 0,38) y ciclotímico (r = 0,32); ningún factor se '
            'asoció al funcionamiento global.']),
         dict(title='Redefinición que proponen', pill='E · P988', body=[
            'Activación psicomotora como criterio troncal; ánimo especificado como eufórico, depresivo, ansioso o irritable; '
            'gregariedad patológica como signo propio, y falta de insight y mal juicio.']),
         dict(title='Lectura', pill='I', body=[
            'La disfórica no es una manía más grave: su total fue algo menor y la hostilidad no la distinguió de la pura. La '
            'falta de insight cargó con el déficit, no con la psicosis.'])],
        'epiman')
    _extra(it, 395, 'Autoevaluación frente al modelo de Carroll y Klein: r (P988, tabla 3)',
           [('Recompensa consumatoria', 0.93, '0,93'), ('Recompensa incentiva', 0.84, '0,84'),
            ('Presión psicomotora', 0.85, '0,85'), ('Dolor central', 0.84, '0,84')],
           1.0, 330, TEAL,
           'Cada dimensión del modelo frente a su factor autoevaluado: expansividad, activación, aceleración y ansiedad-depresión. '
           'La activación correlacionó al menos 0,70 con las cuatro.',
           'epiman', pitch=14.5)
    return it


# ================================================================== González-Pinto et al. 2003: Vitoria
def gpinto03(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cinco dimensiones de la manía con la YMRS y la HDRS (2003)', 'MANÍA · DIMENSIONES',
        'E · P989 (cohorte hospitalaria, 103 pacientes, Vitoria 1997–1999, 2003) | I · el estado lo asigna el atlas | relación '
        'con pp. %d y %d' % (pg_new('epiman'), pg_new('scales')),
        'Al puntuar a la vez la manía y la depresión aparece un factor depresivo con distribución bimodal: dos estados en la manía.',
        'Diseño y resultados (P989)',
        [('Muestra', '103 ingresos consecutivos de la única unidad de un área de 350.000 habitantes: 78 maníacos y 25 mixtos '
                     'DSM-IV, 20 en su primer episodio; edad media de 36,9 años.'),
         ('Método', 'SCID-I, YMRS y HDRS-21 al día siguiente del ingreso (κ 0,80–0,88). Componentes principales con los 11 ítems '
                    'de la YMRS y 5 de la HDRS seleccionados en un primer análisis.'),
         ('Factores', 'Cinco factores explicaron el 61 % de la varianza: depresión, disforia, hedonismo, psicosis y activación.'),
         ('Distribución', 'El factor depresivo fue bimodal; la disforia, el hedonismo y la activación fueron unimodales y la '
                          'psicosis se concentró en una parte de los pacientes.'),
         ('Estado', 'Parcial. Pacientes ingresados y medicados de un solo centro; no se aplica a manías moderadas ni '
                    'ambulatorias.', ESTADO['Parcial'])],
        'Cargas principales de cada factor (P989, tabla 2)',
        [('Factor', 524), ('Ítems con más carga', 740), ('Varianza', 1000)],
        [['1 Depresión', 'Ánimo, ideación suicida, culpa', '15,2 %'],
         ['2 Disforia', 'Agresividad, irritabilidad, insight', '13,9 %'],
         ['3 Hedonismo', 'Aspecto, interés sexual, euforia', '11,2 %'],
         ['4 Psicosis', 'Contenido frente a ansiedad', '9,1 %'],
         ['5 Activación', 'Habla, actividad motora', '11,3 %']],
        [dict(title='Obsesiones y ansiedad', pill='E · P989', body=[
            'Las obsesiones y la ansiedad psíquica cargaron con el factor depresivo y en sentido contrario a la psicosis.']),
         dict(title='En los ensayos de manía', pill='E · P989', body=[
            'Proponen medir los síntomas depresivos nucleares y no el total de la HDRS, porque el insomnio y la agitación son '
            'comunes a ambos polos y enmascaran el cambio.']),
         dict(title='Lectura', pill='I', body=[
            'Coincide con Sato (p. %d) y EPIMAN (p. %d): un eje depresivo separado del irritable, presente solo en una parte de '
            'los maníacos.' % (pg_new('sato02'), pg_new('epiman'))])],
        'gpinto03')
    _extra(it, 395, 'Carga más alta de cada factor, en valor absoluto (P989, tabla 2)',
           [('Ánimo depresivo', 0.80, '0,80'), ('Agresividad', 0.87, '0,87'), ('Aspecto', 0.74, '0,74'),
            ('Psicosis', 0.80, '0,80'), ('Habla acelerada', 0.83, '0,83')],
           1.0, 330, NAVY,
           'Ánimo depresivo y psicosis cargaron en negativo en sus factores; el signo depende de la rotación.',
           'gpinto03', pitch=14.5)
    return it


for _f in (martino20, sato02, epiman, gpinto03):
    _f.nofix = True

PLACE = [('1', 'maniastages', martino20), ('1', 'martino20', sato02), ('1', 'sato02', epiman), ('1', 'epiman', gpinto03)]
