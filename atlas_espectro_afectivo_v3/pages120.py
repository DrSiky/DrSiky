"""Atlas v4.42 · psicopatología de la manía, lote 3: manía confusional y catatonía (P994–P999).

Tres láminas con la ficha común (pages48), en el cap. 1, tras la manía unipolar:
1. Manía confusional (delirious mania): concepto y tratamiento (P994, 2012; P995, 2018; P996, 2023).
2. Manía confusional en la encefalitis anti-NMDAR (P997 y P998, 2020).
3. Catatonía en la fase maníaca: 123 pacientes (P999, 1977).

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


# ================================================================== Bipeta 2012, Chawla 2018, Reinfeld 2023
def delmania(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía confusional (delirious mania): concepto y tratamiento (2012–2023)', 'MANÍA · CONFUSIONAL',
        'E · P994 (caso y revisión, 2012), P995 (caso, 2018) y P996 (revisión de 36 casos, 2023) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('maniastages'), pg_new('maniabehav')),
        'Manía y delirium a la vez: un síndrome grave, ausente del DSM-5 y de la CIE, que responde a lorazepam y a TEC.',
        'Concepto y tratamiento (P994, P996)',
        [('Historia', 'Bell (1849) describió 40 casos entre unos 1.700 ingresos; murió el 75 %. Kraepelin la contó entre las '
                      'formas de manía, y Fink y Taylor la consideran una variante de la catatonía (P994, P996).'),
         ('Clínica', 'Inicio agudo con hiperactividad grave, psicosis, signos catatónicos y confusión intermitente; se diagnostica '
                     'cuando se cumplen a la vez los criterios de manía y de delirium (P994, P996).'),
         ('Frecuencia', 'Del 15 al 25 % de los maníacos ingresados mostraría estos rasgos (P996); otras series hablan de delirium '
                        'en el 5 al 20 % de las manías agudas (P994).'),
         ('Tratamiento', 'Lorazepam de 6 a 20 mg/d (hasta 30) y, si no basta, TEC; se desaconsejan en la fase aguda los '
                         'antipsicóticos, el litio y los anticolinérgicos (P996).'),
         ('Estado', 'Parcial. Solo casos y series pequeñas, sin criterios oficiales; la revisión de 2023 reúne 36 casos de 12 '
                    'artículos, con sesgo de publicación probable.', ESTADO['Parcial'])],
        'Revisión de 36 casos publicados (P996)',
        [('Rasgo', 524), ('Proporción', 1000)],
        [['Mujeres', '55 %'],
         ['Trastorno bipolar de base', '72 %'],
         ['Depresión mayor de base', '8 %'],
         ['Manía, psicosis y delirium', '100 %'],
         ['Respuesta total o parcial a lorazepam', '18 de 36 (50 %)'],
         ['TEC, todos con remisión completa', '21 de 36 (58 %)']],
        [dict(title='Mortalidad', pill='E · P996', body=[
            'Sin tratamiento se citan muertes del 75 al 78 %; en la serie de Mann, del 60 % sin antipsicóticos frente al 78 % con '
            'ellos.']),
         dict(title='Dos casos', pill='E · P994 · P995', body=[
            'Un varón de 29 años bajó de 58 a 7 en la YMRS en 12 días con cuatro TEC bilaterales (P994). Una mujer de 50 años, '
            'desorientada y con MMSE de 9 a 11, mejoró al reintroducir el litio (P995).']),
         dict(title='Antes que nada', pill='E · P995', body=[
            'Es una presentación rara: ante un delirium o una conciencia turbia, primero el estudio médico completo y las '
            'interconsultas; la manía confusional no es la primera hipótesis.'])],
        'delmania')
    _extra(it, 405, 'Tratamiento en 36 casos publicados, en % (P996)',
           [('Respuesta a lorazepam', 50, '50'), ('Tratados con TEC', 58, '58'), ('Remisión completa con TEC', 100, '100')],
           110, 330, RED,
           'Casos publicados, no un ensayo: la remisión con TEC del 100 % refleja también qué casos llegan a publicarse.',
           'delmania', pitch=14.5)
    return it


# ================================================================== Restrepo-Martínez et al. 2020 (dos artículos)
def nmdadm(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía confusional en la encefalitis anti-NMDAR (2020)', 'MANÍA · CONFUSIONAL',
        'E · P997 (cohorte prospectiva, 79 pacientes, México, 2020) y P998 (tres casos, 2020) | I · el estado lo asigna el atlas '
        '| relación con pp. %d y %d' % (pg_new('delmania'), pg_new('maniabehav')),
        'Una de cada cuatro encefalitis anti-NMDAR ingresó con manía confusional: la causa autoinmune entra en el diagnóstico diferencial.',
        'Diseño y resultados (P997)',
        [('Diseño', 'Todos los ingresos con encefalitis anti-NMDAR definida en el Instituto Nacional de Neurología de México, de '
                    'enero de 2014 a abril de 2019: 79 pacientes.'),
         ('Frecuencia', 'Manía confusional, definida por criterios de manía y de delirium a la vez, en 20 de 79 (25,3 %); edad media '
                        '28,9 años, 45 % mujeres.'),
         ('Pruebas', 'Menos EEG anormales que el resto y ningún «extreme delta brush» (0 frente a 22 %); la PET con FDG fue '
                     'anormal en todos los que la tuvieron.'),
         ('Evolución', 'Llegaron más tarde al ingreso (33,5 frente a 23,7 días), estuvieron menos ingresados (35,4 frente a 56,0) '
                       'y mejoraron más en la MoCA (75 frente a 45,5 %); 1 muerte frente a 6.'),
         ('Estado', 'Parcial. Un solo centro de referencia y 20 casos; sin escala propia de manía confusional ni grupo de manía '
                    'primaria para comparar.', ESTADO['Parcial'])],
        'Manía confusional (n = 20) frente al resto (n = 59) (P997)',
        [('Rasgo', 524), ('Con', 820), ('Sin', 1000)],
        [['Catatonía', '95 %', '69,5 %'],
         ['Desinhibición', '80 %', '27,1 %'],
         ['Impulsividad', '80 %', '33,9 %'],
         ['Ideas delirantes de grandeza', '65 %', '13,6 %'],
         ['Alteraciones de memoria', '80 %', '37,3 %'],
         ['Crisis epiléptica única', '35 %', '11,9 %']],
        [dict(title='Tres casos', pill='E · P998', body=[
            'De 32 a 34 años, con catatonía (BFCRS de 10, 19 y 19) e hipometabolismo occipital en la PET; poca respuesta a '
            'lorazepam y remisión con metilprednisolona y plasmaféresis (MoCA de 26 a 27 después).']),
         dict(title='Tratamiento', pill='E · P997', body=[
            'El lorazepam se usó más en el grupo con manía confusional y ninguno recibió TEC; síndrome neuroléptico maligno en el '
            '22,2 frente al 13,1 % (diferencia no significativa).']),
         dict(title='Lectura', pill='I', body=[
            'La manía confusional no es exclusiva del trastorno bipolar: en un primer episodio con catatonía o crisis epilépticas, '
            'la encefalitis autoinmune debe descartarse (p. %d).' % pg_new('delmania')])],
        'nmdadm')
    _extra(it, 405, 'Encefalitis anti-NMDAR: tiempos en días, con y sin manía confusional (P997)',
           [('Hasta el ingreso, con', 33.5, '33,5'), ('Hasta el ingreso, sin', 23.7, '23,7'),
            ('Estancia, con', 35.4, '35,4'), ('Estancia, sin', 56.0, '56,0')],
           62, 330, PURPLE,
           'Medias. El retraso hasta el ingreso fue significativo (p = 0,046); los autores lo atribuyen a que el cuadro se toma '
           'al principio por un trastorno psiquiátrico primario.',
           'nmdadm', pitch=14.5)
    return it


# ================================================================== Taylor y Abrams 1977
def catman77(n, part):
    _sync()
    it = _lamina(
        n, part, 'Catatonía en la fase maníaca: 123 pacientes (1977)', 'MANÍA · CATATONÍA',
        'E · P999 (serie prospectiva de 123 maníacos ingresados, Nueva York, 1977) | I · el estado lo asigna el atlas | relación '
        'con pp. %d y %d' % (pg_new('delmania'), pg_new('maniastages')),
        'Más de un cuarto de los maníacos agudos tuvo signos catatónicos, sin peor respuesta al tratamiento ni otra carga familiar.',
        'Diseño y resultados (P999)',
        [('Diseño', 'Ingresos consecutivos con manía durante 14 meses, hasta julio de 1973, en unidades de agudos de un hospital '
                    'municipal de Nueva York; se excluyó la enfermedad cerebral gruesa y el abuso de estimulantes.'),
         ('Definición', 'Uno o más signos de Fish mantenidos horas: mutismo, estupor, negativismo, obediencia automática, '
                        'posturas, estereotipias, ecolalia o ecopraxia, catalepsia.'),
         ('Frecuencia', 'Signos catatónicos en 34 de 123 (28 %).'),
         ('Sin diferencias', 'Edad (37,6 frente a 40,2 años), inicio (27,7 frente a 27,9), episodios (4,5 frente a 5,8) y '
                             'antecedentes afectivos en familiares de primer grado (56 frente a 60 % de los probandos).'),
         ('Estado', 'Parcial. Criterios anteriores al DSM-III y tratamientos a elección del médico, no aleatorizados; la '
                    'pregunta pronóstica sigue abierta.', ESTADO['Parcial'])],
        'Síntomas con y sin catatonía (P999, tabla 2)',
        [('Síntoma', 524), ('Con (34)', 820), ('Sin (85)', 1000)],
        [['Síntomas de primer rango', '21 %', '7 %'],
         ['Ideas delirantes de grandeza', '50 %', '53 %'],
         ['Ideas persecutorias', '59 %', '68 %'],
         ['Alucinaciones auditivas', '50 %', '46 %'],
         ['Confusión', '26 %', '27 %'],
         ['Violencia', '41 %', '48 %']],
        [dict(title='Respuesta', pill='E · P999', body=[
            'Unas tres cuartas partes de cada grupo lograron respuesta marcada o remisión; ni la catatonía ni los síntomas de '
            'primer rango predijeron peor respuesta al litio, los neurolépticos o la TEC.']),
         dict(title='Historia', pill='E · P999', body=[
            'Kahlbaum (1874) ya ligaba catatonía y manía, y Kirby (1913) la vio en casos maníaco-depresivos típicos; Kraepelin y '
            'Bleuler la mantuvieron en la demencia precoz.']),
         dict(title='Lectura', pill='I', body=[
            'La catatonía es un síndrome inespecífico y frecuente en la manía; cifras cercanas en Bräunig (19 de 61, P200) y '
            'muy superiores al 9 % de las muestras clínicas mixtas (P680).'])],
        'catman77')
    _extra(it, 405, 'Catatonía según la muestra, en % (P999, P200, P680)',
           [('Maníacos ingresados, 1977 (P999)', 28, '28'), ('Maníacos ingresados, 1998 (P200)', 31.1, '31,1'),
            ('Muestras clínicas mixtas (P680)', 9.0, '9,0')],
           40, 330, TEAL,
           'P680: metaanálisis de 74 estudios con todo tipo de diagnósticos, no solo manía; las cifras no son directamente '
           'comparables.',
           'catman77', pitch=14.5)
    return it


for _f in (delmania, nmdadm, catman77):
    _f.nofix = True

PLACE = [('1', 'umclin', delmania), ('1', 'delmania', nmdadm), ('1', 'nmdadm', catman77)]
