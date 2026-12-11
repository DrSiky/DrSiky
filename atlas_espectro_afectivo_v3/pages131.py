"""Atlas v4.53 · depresión bipolar frente a unipolar, lote 4: depresión atípica (P1059–P1062).

Cuatro láminas con la ficha común (pages48), en el cap. 2 tras akben05:
1. Depresión atípica y TB II blando en Pisa (P1059, 1998).
2. Depresión atípica, trastorno límite y TB II: la diátesis ciclotímica (P1060, 2011).
3. Cronicidad de la depresión atípica, unipolar frente a TB II (P1061, 1999).
4. Manía del TB I y depresión atípica: un capítulo de revisión (P1062, 2021), opinión de experto.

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


# ================================================================== Perugi et al. 1998
def perugi98(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión atípica y TB II blando en Pisa (1998)', 'DEPRESIÓN ATÍPICA · ESPECTRO',
        'E · P1059 (86 pacientes consecutivos con depresión atípica DSM-IV, hospital de día y consulta, Pisa, 1998) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('akben05'), pg_new('cycperugi')),
        'De 86 depresiones atípicas, el 72 % cumplía criterios de TB II o de bipolaridad blanda; solo el TB II con hipomanías de '
        'cuatro días ya era un tercio.',
        'Diseño y resultados (P1059)',
        [('Muestra', '86 pacientes (86 % mujeres, 31,9 años, inicio a los 22,9) con un episodio depresivo mayor con rasgos atípicos '
                     'del DSM-IV; 20 en hospital de día y 66 ambulatorios.'),
         ('Método', 'SCID y entrevista semiestructurada de Pisa–San Diego; hipomanía según Akiskal, con umbral de dos días, aunque '
                    'ninguna duró menos de cuatro; temperamentos ciclotímico e hipertímico.'),
         ('Diagnóstico', 'TB II, 28 (32,6 %); espectro blando, es decir, depresión sobre un temperamento ciclotímico o hipertímico, '
                         '34 (39,5 %); unipolar estricto, 24 (27,9 %).'),
         ('Curso', 'Episodio actual de 12,6 meses, crónico en el 36 %; residuo entre episodios en el 82 %; algún intento de suicidio '
                   'en la vida en el 48,8 %.'),
         ('Estado', 'Parcial. Muestra grave de un solo centro, sin grupo no atípico en el mismo estudio, e historia familiar '
                    'recogida sin ciego (E4).', ESTADO['Parcial'])],
        'Rasgos que separaron los tres grupos (P1059, tablas 1 y 2)',
        [('Rasgo', 524), ('Unipolar', 800), ('Blando', 920), ('TB II', 1040)],
        [['Historia familiar de TB', '0 %', '20,6 %', '21,4 %'],
         ['Fobia social', '54,2 %', '20,6 %', '21,4 %'],
         ['Personalidad evitativa', '87,5 %', '44,1 %', '60,7 %'],
         ['Personalidad histriónica', '0 %', '32,4 %', '21,4 %']],
        [dict(title='Lo que no separa', pill='E · P1059', body=[
            'Reactividad (100 %), sensibilidad al rechazo (94 %), parálisis plúmbea (90 %), aumento de peso (65 %) e hipersomnia '
            '(50 %) fueron iguales en los tres grupos.']),
         dict(title='Comparación', pill='E · P1059', body=[
            'Con las mismas definiciones, la bipolaridad llegó al 29,1 % en 687 deprimidos consecutivos del mismo centro; en las '
            'depresiones atípicas, al 72 %.']),
         dict(title='Lectura', pill='I', body=[
            'Al unipolar no lo separa el síntoma atípico, sino el temperamento y la familia. La gravedad de la muestra puede inflar '
            'la cifra; la réplica de 2011 dio un 77,6 %% (p. %d).' % pg_new('perugi11')])],
        'perugi98')
    _extra(it, 405, 'Diagnóstico en las 86 depresiones atípicas (P1059)',
           [('TB II', 32.6, '32,6 %'), ('Blando: temperamento ciclotímico', 29.1, '29,1 %'),
            ('Blando: temperamento hipertímico', 10.5, '10,5 %'), ('Unipolar estricto', 27.9, '27,9 %')],
           40.0, 330, PURPLE,
           'Alcohol o sustancias, 4,2 % en los unipolares frente a 29,4 y 25,0 % en los bipolares (p 0,05); el trastorno límite no '
           'difirió (29 a 46 %).',
           'perugi98')
    return it


# ================================================================== Perugi, Fornaro y Akiskal 2011
def perugi11(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión atípica, límite y TB II: diátesis ciclotímica (2011)', 'DEPRESIÓN ATÍPICA · TEMPERAMENTO',
        'E · P1060 (107 pacientes consecutivos con depresión atípica DSM-IV, Pisa, 2011) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('perugi98'), pg_new('bpd')),
        'En 107 depresiones atípicas, el 43 % tenía además un trastorno límite; el temperamento ciclotímico explicó buena parte '
        'del solapamiento.',
        'Diseño y resultados (P1060)',
        [('Muestra', '107 pacientes (93 mujeres, 31,5 años) con un episodio depresivo mayor con rasgos atípicos; SCID, entrevista '
                     'de Pisa–San Diego, SCID-II, escala ADDS y HSCL-90.'),
         ('Bipolaridad', 'TB I o II, 24,3 %; con la hipomanía farmacológica, 31,8 %; con los temperamentos ciclotímico o '
                         'hipertímico, 77,6 %.'),
         ('Límite', '46 pacientes (43 %) con TLP. La bipolaridad, estrecha o amplia, no los distinguió (espectro, 84,8 frente a '
                    '72,1 %; p 0,06).'),
         ('Regresión', 'Predijeron el TLP el temperamento ciclotímico (OR 2,02) y las personalidades narcisista (1,81), evitativa '
                       '(1,62) y dependiente (1,50).'),
         ('Estado', 'Parcial. Transversal, de un solo centro y del grupo que defiende la hipótesis; la diátesis común es una '
                    'propuesta, no un hallazgo (E4).', ESTADO['Parcial'])],
        'Con TLP frente a sin TLP (P1060, tablas 1 y 2)',
        [('Rasgo', 524), ('Con TLP (46)', 860), ('Sin TLP (61)', 1000)],
        [['Temperamento ciclotímico', '58,7 %', '27,9 %'],
         ['Personalidad dependiente', '63,0 %', '34,4 %'],
         ['Trastorno dismórfico corporal', '55,8 %', '36,1 %'],
         ['TDM recurrente no bipolar', '8,7 %', '24,6 %']],
        [dict(title='Seis de nueve', pill='E · P1060', body=[
            'El temperamento ciclotímico predijo seis criterios de TLP: miedo al abandono, relaciones inestables, identidad, '
            'impulsividad, autolesión e inestabilidad afectiva. No el vacío, la ira ni la paranoia.']),
         dict(title='Perfil', pill='E · P1060', body=[
            'Con TLP, más hostilidad en la HSCL-90 (1,7 frente a 0,9), ideación paranoide y ansiedad, y un episodio más corto (7,3 '
            'frente a 14,0 meses). Los síntomas vegetativos no difirieron.']),
         dict(title='Lectura', pill='I', body=[
            'La labilidad del límite y la sensibilidad al rechazo del atípico serían una misma matriz ciclotímica. Antes de hablar '
            'de personalidad conviene medir el temperamento (p. %d).' % pg_new('cycperugi')])],
        'perugi11')
    _extra(it, 405, 'Odds ratio de TLP en la regresión logística (P1060, tabla 4)',
           [('Temperamento ciclotímico', 2.02, '2,02'), ('Personalidad narcisista', 1.81, '1,81'),
            ('Personalidad evitativa', 1.62, '1,62'), ('Personalidad dependiente', 1.50, '1,50')],
           2.5, 330, NAVY,
           'Regresión escalonada hacia atrás con temperamentos y personalidades como predictores: solo estos cuatro quedaron en '
           'el modelo.',
           'perugi11')
    return it


# ================================================================== Benazzi 1999
def benazzi99(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cronicidad de la depresión atípica: unipolar frente a TB II (1999)', 'DEPRESIÓN ATÍPICA · CURSO',
        'E · P1061 (transversal, 326 pacientes ambulatorios consecutivos, consulta privada, Forlì, 1999) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('akben05'), pg_new('perugi98')),
        'La depresión atípica fue más crónica solo en el unipolar; en el TB II, atípica o no, la cronicidad fue la misma.',
        'Diseño y resultados (P1061)',
        [('Muestra', '326 pacientes con un episodio depresivo mayor: 164 con TB II y 162 unipolares (TDM o distimia); sin TB I, abuso '
                     'de sustancias ni trastornos graves de personalidad.'),
         ('Definiciones', 'Especificador atípico del DSM-IV, con la SCID-CV; crónico, un episodio de más de dos años o más de dos '
                          'años sin recuperación completa entre episodios.'),
         ('Atípicos', '164 (50,3 %), de los que el 64,6 % eran TB II, frente al 35,8 % de los no atípicos; inicio más precoz (25,7 '
                      'frente a 32,2 años) y más recurrencias.'),
         ('Cronicidad', 'Sin diferencia global (46,3 frente a 40,5 %). Unipolar atípico, 58,6 %, frente al 38 % del unipolar no '
                        'atípico (p 0,012) y al 39,6 % del TB II atípico (p 0,020).'),
         ('Estado', 'Parcial. Un solo entrevistador, no ciego, en consulta privada; cronicidad y diagnóstico de TB II reconstruidos '
                    'de forma retrospectiva (E4).', ESTADO['Parcial'])],
        'Atípicos frente a no atípicos (P1061, tabla 2)',
        [('Variable', 524), ('Atípicos (164)', 860), ('No atípicos (162)', 1000)],
        [['Edad de inicio', '25,7 años', '32,2 años'],
         ['Más de tres episodios', '76,8 %', '66,2 %'],
         ['MADRS media', '27,5', '30,7'],
         ['Comorbilidad del eje I', '69,5 %', '58,6 %']],
        [dict(title='Atípicos crónicos', pill='E · P1061', body=[
            'Frente a los no crónicos, los 76 atípicos crónicos llevaban más años enfermos, tenían más recurrencias (90,7 frente a '
            '64,7 % con más de tres) y eran más a menudo unipolares (44,7 frente a 27,2 %).']),
         dict(title='Gravedad', pill='E · P1061', body=[
            'La MADRS fue menor en los atípicos, pero la GAF fue igual (55,0 frente a 54,8): la escala no recoge los síntomas '
            'atípicos. Rasgos psicóticos, 4,8 frente a 10,4 % (p 0,056).']),
         dict(title='Lectura', pill='I', body=[
            'La cronicidad que el DSM-IV atribuye a lo atípico se cumple en el unipolar. En el TB II el curso no cambia con la '
            'atipicidad, lo que apoya separar dos subtipos de depresión atípica.'])],
        'benazzi99')
    _extra(it, 405, 'Episodio crónico por grupo (P1061, tabla 1)',
           [('Unipolar atípico (58)', 58.6, '58,6 %'), ('TB II no atípico (58)', 45.0, '45 %'),
            ('TB II atípico (106)', 39.6, '39,6 %'), ('Unipolar no atípico (104)', 38.0, '38 %')],
           70.0, 330, PURPLE,
           'La cronicidad no predijo la atipicidad en la regresión logística (OR 1,26; p 0,30). Hubo 28 comparaciones sin '
           'corrección; 11 de las 13 significativas tuvieron p menor de 0,02.',
           'benazzi99')
    return it


# ================================================================== Mallmann, Lopes y Veras 2021
def mallmann21(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía del TB I y depresión atípica: un capítulo de revisión (2021)', 'DEPRESIÓN ATÍPICA · OPINIÓN',
        'E · P1062 (capítulo de libro: revisión narrativa con un caso de ficción, Elsevier, 2021) | E · P1059 y P1060 (barras) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('perugi98'), pg_new('switch26')),
        'Un capítulo sostiene que la fase depresiva del TB I suele ser atípica y propone tratarla con un ISRS sobre el '
        'antimaníaco; es opinión de experto.',
        'Tesis y apoyos (P1062)',
        [('Definición', 'Especificador del DSM-5: reactividad del ánimo y dos de cuatro rasgos (más apetito o peso, hipersomnia, '
                        'parálisis plúmbea y sensibilidad duradera al rechazo), sin rasgos melancólicos.'),
         ('Frecuencia', 'Citan entre el 15,7 y el 43 % de los deprimidos clínicos y un 6,5 % de los deprimidos de la comunidad, con '
                        'predominio de mujeres jóvenes.'),
         ('Bipolaridad', 'Recogen las cifras de Pisa (24 % de bipolares con criterios estrictos, P1060; 72 % con criterios amplios, '
                         'P1059) y más TB I en la depresión atípica de una encuesta poblacional.'),
         ('Rechazo', 'La sensibilidad al rechazo, núcleo de lo atípico, aparece también en el TLP y en el continuo psicótico; la '
                     'proponen como rasgo bipolar blando.'),
         ('Estado', 'Propuesta. Opinión de experto (E6), sin búsqueda sistemática, con un caso de ficción y una pauta de '
                    'antidepresivos que no recogen las guías.', ESTADO['Propuesta'])],
        'Pauta que propone el capítulo (P1062)',
        [('Paso', 524), ('Propuesta', 700)],
        [['Primero', 'Tratar y prevenir la manía; el litio, de elección'],
         ['Depresión', 'ISRS añadido al antimaníaco, con visitas frecuentes'],
         ['Alternativas', 'Bupropión, lamotrigina o lurasidona'],
         ['Psicoterapia', 'TCC para la depresión y para el TLP asociado']],
        [dict(title='Caso de ficción', pill='E · P1062', body=[
            'Mujer de 20 años con depresión atípica estacional desde los 13 y gran sensibilidad al rechazo, que debuta con una manía '
            'delirante; litio y, un mes después, fluoxetina y buspirona.']),
         dict(title='Hibernación', pill='E · P1062', body=[
            'Como hipótesis evolutiva, la depresión atípica remedaría la hibernación y la manía, su despertar; la apoyan en la '
            'estacionalidad y la luz, sin datos propios.']),
         dict(title='Lectura', pill='I', body=[
            'El vínculo con el TB I descansa en pocos datos, y la pauta de ISRS choca con las guías y con el riesgo de viraje (p. '
            '%d). En el atlas cuenta solo como opinión.' % pg_new('switch26')])],
        'mallmann21')
    _extra(it, 405, 'Bipolaridad en la depresión atípica según la definición (P1059, P1060)',
           [('TB I o II, DSM-IV (2011)', 24.3, '24,3 %'), ('Con hipomanía farmacológica (2011)', 31.8, '31,8 %'),
            ('TB II de cuatro días (1998)', 32.6, '32,6 %'), ('Espectro amplio (1998)', 72.1, '72,1 %'),
            ('Espectro amplio (2011)', 77.6, '77,6 %')],
           90.0, 330, TEAL,
           'Mismo grupo de Pisa: la cifra se triplica al pasar del DSM-IV al espectro blando. En 687 deprimidos del mismo centro, '
           'sin seleccionar atípicos, la bipolaridad amplia fue del 29,1 %.',
           'mallmann21', pitch=14.5)
    return it


for _f in (perugi98, perugi11, benazzi99, mallmann21):
    _f.nofix = True

PLACE = [('2', 'akben05', perugi98), ('2', 'perugi98', perugi11), ('2', 'perugi11', benazzi99), ('2', 'benazzi99', mallmann21)]
