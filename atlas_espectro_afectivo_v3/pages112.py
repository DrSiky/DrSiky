"""Atlas v4.34 · capítulo 2: TB I frente a TB II, lote 2 (P969–P971).

Tres láminas con la ficha común (pages48):
1. Del TDM al TB II: predictores clínicos y temperamentales de la conversión en 11 años (P969, 1995).
2. Perfiles temperamentales del TB I, el TB II y la depresión unipolar en eutimia (P970, 2006).
3. Hipomanía breve en la cohorte de Zúrich: prevalencia y validadores (P971, 1998).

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


# ================================================================== Akiskal 1995: conversión al TB II
def akis95(n, part):
    _sync()
    it = _lamina(
        n, part, 'Del TDM al TB II: quién cambia de polaridad en 11 años (1995)', 'NOSOLOGÍA · TB I Y TB II',
        'E · P969 (cohorte prospectiva, 559 pacientes, 1995) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('vieta97'), pg_new('akis06')),
        'En el estudio colaborativo del NIMH, los deprimidos que viraron al TB II se describían lábiles, enérgicos y soñadores ya '
        'durante la depresión; los que viraron al TB I solo se distinguían por la gravedad.',
        'Diseño y resultados (P969)',
        [('Muestra', '559 pacientes con depresión mayor «unipolar» al ingreso, evaluados con la SADS y 17 escalas autoaplicadas de '
                     'personalidad; hipomanías y manías registradas de forma prospectiva durante hasta 11 años.'),
         ('Conversión', '48 pacientes pasaron al TB II (8,6 %) y 22 al TB I (3,9 %). Los conversores al TB I solo se distinguían por un '
                        'inicio más agudo, más gravedad y más síntomas psicóticos.'),
         ('TB II', 'Primer episodio depresivo más temprano (25,4 frente a 31,3 años), riesgo de ruptura conyugal 1,7 veces mayor, más '
                   'consumo de sustancias, actos antisociales menores y un curso tormentoso con intervalos libres más cortos.'),
         ('Rasgos', 'Tres factores derivados, labilidad del ánimo, energía-actividad y ensoñación, separaban a los conversores al '
                    'TB II de los que siguieron unipolares y de los que viraron al TB I.'),
         ('Estado', 'Parcial. Cohorte prospectiva (E4) con autoinforme recogido durante la depresión, que puede mezclar rasgo y '
                    'estado; los autores lo discuten y lo consideran poco probable como explicación.', ESTADO['Parcial'])],
        'Conversores al TB II frente a los que siguieron unipolares (P969)',
        [('Rasgo', 524), ('TB II (48)', 860), ('Unipolares', 1000)],
        [['Edad del primer episodio depresivo', '25,4 años', '31,3 años'],
         ['Casado o en pareja al ingreso', '31,2 %', '50,9 %'],
         ['Separado, viudo o divorciado', '33,3 %', '20,9 %'],
         ['Nunca casado', '35,4 %', '28,1 %'],
         ['Mal ajuste laboral o académico', '37,5 %', '23,9 %'],
         ['Psicopatología miscelánea (SADS)', '26,2', '24,2']],
        [dict(title='Sensibilidad o especificidad', pill='E · P969', body=[
            'Los tres factores juntos (23 ítems) detectaron al 90,7 % de los futuros TB II, con una especificidad del 44,9 %. Los nueve '
            'ítems de labilidad, todos presentes, dieron una especificidad del 86 % y una sensibilidad del 42 %.']),
         dict(title='Rasgo y estado', pill='E · P969', body=[
            'El perfil no era propio de los conversores al TB I ni de la mayoría que no cambió de polaridad. Si fuera efecto de la '
            'depresión, la labilidad y la hiperenergía deberían haberse apagado también en el TB II.']),
         dict(title='Lectura', pill='I', body=[
            'Para los autores, ese temperamento define el TB II mejor que los episodios hipomaníacos del DSM-IV. La misma cohorte, '
            'evaluada en eutimia, mostró después el mismo perfil (p. %d).' % pg_new('akis06')])],
        'akis95')
    _extra(it, 405, 'Predicción del viraje al TB II (P969)',
           [('Tres factores: sensibilidad', 90.7, '90,7 %'), ('Tres factores: especificidad', 44.9, '44,9 %'),
            ('Labilidad: sensibilidad', 42.0, '42 %'), ('Labilidad: especificidad', 86.0, '86 %')],
           100.0, 330, NAVY,
           'Labilidad: los nueve ítems del factor presentes a la vez (I).',
           'akis95')
    return it


# ================================================================== Akiskal 2006: perfiles temperamentales
def akis06(n, part):
    _sync()
    it = _lamina(
        n, part, 'Temperamento en eutimia: TB I, TB II y unipolar (2006)', 'NOSOLOGÍA · TB I Y TB II',
        'E · P970 (transversal, 413 pacientes y 617 controles, 2006) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('akis95'), pg_new('tempsub')),
        'Fuera de los episodios, el TB I se describe casi sanguíneo, el TB II lábil, enérgico y a la vez sensible, y el unipolar '
        'tímido y rumiador. Solo el TB II se aparta más de una desviación típica de las normas.',
        'Diseño y resultados (P970)',
        [('Muestra', '98 TB I, 64 TB II y 251 deprimidos unipolares del estudio colaborativo del NIMH, recuperados de sus episodios, y '
                     '617 familiares, cónyuges o conocidos sin diagnóstico; 17 escalas autoaplicadas con 436 ítems.'),
         ('Factores', 'De los 103 ítems que separaban a los tres grupos salieron cuatro dimensiones: labilidad del ánimo, '
                      'energía-asertividad, sensibilidad-rumiación y ansiedad social.'),
         ('Neuroticismo', 'Bajo en el TB I y alto en el TB II y en el unipolar, pero por razones distintas: labilidad bifásica en el TB II '
                          'y rasgos subdepresivos en el unipolar, sobre todo con distimia de base.'),
         ('Sustancias', 'En los varones, el trastorno por consumo de drogas fue del 21,7 % en el TB II, frente al 2,6 % en el TB I y el '
                        '4,0 % en el unipolar.'),
         ('Estado', 'Parcial. Estudio transversal (E4) con escalas autoaplicadas; los propios autores admiten que el TB I puede '
                    'sobrevalorar su «sanguinidad».', ESTADO['Parcial'])],
        'Ítems marcados por grupo (P970, tabla 4 y texto)',
        [('Factor o ítem', 524), ('TB I', 812), ('TB II', 890), ('Unipolar', 968), ('Control', 1060)],
        [['Labilidad (media de 15 ítems)', '5,8', '10,1', '7,0', '2,9'],
         ['Energía-asertividad (de 11)', '3,6', '4,6', '3,4', '2,8'],
         ['Sensibilidad-rumiación (de 12)', '5,5', '7,9', '7,0', '3,8'],
         ['Cambios de humor sin saber por qué', '33,3 %', '66,7 %', '39,7 %', '6,5 %'],
         ['Altibajos frecuentes del ánimo', '37,8 %', '73,4 %', '45,0 %', '10,7 %'],
         ['Ánimo bastante uniforme', '67,8 %', '45,1 %', '61,2 %', '96,4 %']],
        [dict(title='Tres perfiles', pill='E · P970', body=[
            'TB I: estable y extravertido, casi normal. TB II: lábil, enérgico y asertivo, pero sensible y rumiador. Unipolar: '
            'socialmente tímido, sensible y rumiador. La edad y el sexo apenas cambiaron estos perfiles.']),
         dict(title='Del rasgo al síntoma', pill='E · P970', body=[
            'Los TB II marcaron más los ítems de hipomanía y de cambios bifásicos del GBI. Los autores concluyen que es quizá imposible '
            'separar la personalidad de la sintomatología afectiva intermitente y subumbral.']),
         dict(title='Lectura', pill='I', body=[
            'Confirma en eutimia el perfil que predijo el viraje al TB II (p. %d) y lo lee como variante del temperamento normal, en '
            'la línea de Kraepelin y contra el eje II del DSM-IV.' % pg_new('akis95')])],
        'akis06')
    _extra(it, 405, 'Labilidad del ánimo: ítems marcados de 15 (P970)',
           [('TB I', 5.8, '5,8'), ('TB II', 10.1, '10,1'), ('Unipolar', 7.0, '7,0'), ('Control', 2.9, '2,9')],
           15.0, 330, PURPLE,
           'Media de ítems marcados; los tres grupos de pacientes superan al de comparación (I).',
           'akis06')
    return it


# ================================================================== Angst 1998: hipomanía breve en Zúrich
def angst98(n, part):
    _sync()
    it = _lamina(
        n, part, 'Hipomanía breve en Zúrich: prevalencia y validadores (1998)', 'NOSOLOGÍA · ESPECTRO',
        'E · P971 (cohorte comunitaria, 1998) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('subthr99'), pg_old(10)),
        'Hasta los 35 años, el 5,5 % de la cohorte tuvo hipomanía o manía DSM-IV y otro 2,8 % hipomanías de 1 a 3 días, con los mismos '
        'validadores: familia, suicidio, tratamiento y comorbilidad.',
        'Diseño y resultados (P971)',
        [('Muestra', 'Cribado de 4547 jóvenes del cantón de Zúrich en 1978, a los 19 o 20 años, con selección de los de alto riesgo y de '
                     'controles al azar; entrevista SPIKE a los 22, 27, 29 y 34 años, cada una sobre los 12 meses previos.'),
         ('Definición', 'Cuatro de siete síntomas DSM-IV y comentarios del entorno sobre el cambio. Hipomanía DSM-IV si dura 4 días o más; '
                        'breve si dura de 1 a 3 días, recurrente (al menos mensual durante un año) o esporádica.'),
         ('Prevalencias', 'Hipomanía o manía DSM-IV, 5,5 %; breve recurrente, 1,5 %; breve esporádica, 1,3 %. Otro 11,3 % tuvo síntomas '
                          'hipomaníacos sin llegar al síndrome.'),
         ('Validez', 'Antecedente familiar de manía en el 21,1 % de las hipomanías DSM-IV frente al 4,6 % de los controles; intentos de '
                     'suicidio de tres a cinco veces más frecuentes en todos los subgrupos (2,9 % en controles).'),
         ('Estado', 'Parcial. Cohorte comunitaria (E4) con subgrupos pequeños y sin acceso directo a los allegados, por lo que no '
                    'pudo separarse bien hipomanía de manía.', ESTADO['Parcial'])],
        'Validadores y comorbilidad (P971, tabla 6)',
        [('Rasgo', 524), ('DSM-IV (41)', 820), ('Breve rec. (18)', 920), ('Control (245)', 1040)],
        [['Antecedente familiar de manía', '21,1 %', '11,8 %', '4,6 %'],
         ['Alguna depresión', '70,7 %', '94,4 %', '—'],
         ['Intentos de suicidio', '9,8 %', '16,7 %', '2,9 %'],
         ['Abuso de alcohol', '23,1 %', '22,2 %', '7,6 %'],
         ['Trastorno de pánico', '12,2 %', '22,2 %', '1,2 %'],
         ['Fobia social', '9,8 %', '33,3 %', '9,4 %']],
        [dict(title='Tratados por depresión', pill='E · P971', body=[
            'A lo largo de la vida, el 43,9 % de las hipomanías DSM-IV y el 77,8 % de las breves recurrentes se trataron por '
            'depresión, frente al 13,1 % de los controles. Ninguna hipomanía breve se trató como tal.']),
         dict(title='La literatura previa', pill='E · P971', body=[
            'Angst reúne prevalencias vitales de TB I del 0,0 al 1,7 %, de TB II del 0,5 al 1,9 % (con un valor atípico del 3,0 %) y '
            'del espectro bipolar del 3 al 6,5 %, que considera mínimas porque la hipomanía se infradeclara.']),
         dict(title='Lectura', pill='I', body=[
            'Propone añadir la hipomanía breve a la clasificación. El DSM-5 la dejó en «otro trastorno bipolar especificado», con '
            'hipomanías de 2 a 3 días. Las cifras de esta cohorte reaparecen en p. %d.' % pg_old(10)])],
        'angst98')
    _extra(it, 405, 'Prevalencia hasta los 35 años (P971, %)',
           [('Hipomanía o manía DSM-IV', 5.5, '5,5'), ('Breve recurrente', 1.5, '1,5'),
            ('Breve esporádica', 1.3, '1,3'), ('Síntomas sin síndrome', 11.3, '11,3')],
           15.0, 330, TEAL,
           'Prevalencias ponderadas de la cohorte, no de la población general (I).',
           'angst98')
    return it


for _f in (akis95, akis06, angst98):
    _f.nofix = True

PLACE = [('2', 'subthr99', angst98), ('2', 'vieta97', akis95), ('2', 'akis95', akis06)]
