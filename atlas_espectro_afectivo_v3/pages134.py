"""Atlas v4.56 · depresión bipolar frente a unipolar, lote 7: continuidad entre unipolar y bipolar (P1071–P1076).

Cinco láminas con la ficha común (pages48), en el cap. 2 tras vieta97:
1. Cambio de diagnóstico de la depresión monopolar en Zúrich (P1071, 1978).
2. Estudio de Colonia: subtipos afectivo y esquizoafectivo en cada polo (P1072 y P1073, 1990).
3. Estudio de Colonia: unipolares frente a bipolares (P1074, 1990).
4. Nueve argumentos a favor del continuo entre TB II y TDM (P1075, 2005), opinión de experto.
5. La depresión mixta como puente entre TB II y TDM (P1076, 2007).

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


# ================================================================== Angst, Felder, Frey y Stassen 1978
def angst78(n, part):
    _sync()
    it = _lamina(
        n, part, 'Monopolar, unipolar y bipolar: el cambio de diagnóstico (1978)', 'NOSOLOGÍA · UNIPOLAR Y BIPOLAR',
        'E · P1071 (todas las hospitalizaciones por psicosis afectiva, ICD 296, en la Clínica Universitaria de Zúrich de 1959 a '
        '1963, seguidas hasta 1975) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('akis95'), pg_new('conversion')),
        'En 12 a 16 años, el 10 % de las depresiones monopolares pasó a bipolar y el 6 % a esquizoafectiva; el 70 % de los '
        'virajes llegó en depresiones ya «unipolares».',
        'Diseño y resultados (P1071)',
        [('Muestra', '254 depresiones hospitalizadas (ICD 296); tras 11 pérdidas, 203 monopolares y 40 bipolares, más 28 '
                     'ingresos por manía; controles en 1964, 1970 y 1975 con al menos un informante.'),
         ('Monopolar', 'Diez ya habían tenido hipomanía al final del episodio, con fármacos, y se recontaron como bipolares; '
                       'otros 20 (10 %) hicieron hipomanía o manía y 12 (6 %), un cuadro esquizoafectivo.'),
         ('Unipolar', 'De los 20 virajes, 14 (70 %) llegaron en el cuarto episodio o después, en depresiones que ya cumplían '
                      'la definición de Perris: tres episodios o más.'),
         ('Bipolar', 'Un trastorno bipolar no puede volverse monopolar, pero 3 de 40 (7,5 %) pasaron a esquizoafectivos: '
                     'también el núcleo bipolar resultó heterogéneo.'),
         ('Estado', 'Apoyada como dato de curso: cohorte hospitalaria completa y larga, aunque los controles quinquenales '
                    'pueden pasar por alto hipomanías leves (E4).', ESTADO['Apoyada'])],
        'Episodio del viraje a bipolar según el diagnóstico inicial (P1071, tabla 1)',
        [('Diagnóstico inicial', 524), ('Episodio 2 o 3', 820), ('Episodio 4 o más', 960)],
        [['Depresión maníaco-depresiva (ICD 296.2)', '4', '13'],
         ['Melancolía involutiva (ICD 296.0)', '2', '1'],
         ['Total', '6 (30 %)', '14 (70 %)']],
        [dict(title='Reconocimiento', pill='E · P1071', body=[
            'Tras tres episodios depresivos solo se había reconocido el 70 % de los bipolares, y tras seis, el 83 %: la '
            'polaridad se descubre con el curso.']),
         dict(title='Proporción', pill='E · P1071', body=[
            'Corrigiendo el error de clasificación, los autores estiman que la razón entre depresión unipolar y trastorno '
            'bipolar podría acercarse a 1:1.']),
         dict(title='Lectura', pill='I', body=[
            'Angst propuso usar «unipolar» como sinónimo del «monopolar» de Kleist y Leonhard e incluir los episodios únicos: '
            'restringir la muestra no evita el error (p. %d).' % pg_new('akis95')])],
        'angst78')
    _extra(it, 405, 'Destino de las 203 depresiones monopolares hasta 1975 (P1071)',
           [('Siguen monopolares (161)', 79.3, '79 %'), ('Viraje a bipolar (20)', 9.9, '10 %'),
            ('Esquizoafectiva (12)', 5.9, '6 %'), ('Hipomanía previa, recontada (10)', 4.9, '5 %')],
           85.0, 330, TEAL,
           'Cambió el 16 % de los diagnósticos (32 de 203), sin contar los diez recontados por un cambio de concepto.',
           'angst78')
    return it


# ================================================================== Marneros, Deister y Rohde 1990 (I y II)
def marn90i(n, part):
    _sync()
    it = _lamina(
        n, part, 'Colonia: subtipos afectivo y esquizoafectivo en cada polo (1990)', 'NOSOLOGÍA · UNIPOLAR Y BIPOLAR',
        'E · P1072 y P1073 (Estudio de Colonia: 207 pacientes hospitalizados, afectivos y esquizoafectivos, seguidos una media '
        'de 25 a 28 años) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('marn90iii'), pg_new('psychdep')),
        'Dentro de cada polo, afectivos y esquizoafectivos apenas se distinguieron en datos premórbidos y curso; solo el '
        'resultado favoreció a los afectivos.',
        'Diseño y resultados (P1072 y P1073)',
        [('Muestra', '106 afectivos (76 unipolares y 30 bipolares) y 101 esquizoafectivos (45 y 56); episodio definido por '
                     'tratamiento hospitalario; PSE, WHO/DAS y GAS al final.'),
         ('Polo bipolar', 'Afectivos frente a esquizoafectivos: sin diferencias en sexo, inicio (31,1 frente a 29,0 años), '
                          'personalidad, familia ni curso.'),
         ('Polo unipolar', 'Afectivos frente a esquizoafectivos: inicio 38,1 frente a 32,2 años (p 0,003); el curso no '
                           'difirió en ninguna medida.'),
         ('Resultado', 'Mejor en los afectivos: adaptación excelente en la WHO/DAS 66,7 frente a 48,2 % en el polo bipolar '
                       '(p 0,008) y GAS de 88,3 frente a 77,4 en el unipolar (p 0,005).'),
         ('Estado', 'Parcial. Muestra hospitalaria, personalidad premórbida reconstruida y diagnósticos previos al DSM-IV; '
                    'los subtipos son una propuesta de los autores (E4).', ESTADO['Parcial'])],
        'Curso y resultado por subtipo (A afectivo, SA esquizoafectivo)',
        [('Variable', 524), ('BP-A', 760), ('BP-SA', 850), ('UP-A', 940), ('UP-SA', 1030)],
        [['Edad de inicio (años)', '31,1', '29,0', '38,1', '32,2'],
         ['Curso polifásico', '66,7 %', '75,0 %', '46,1 %', '42,2 %'],
         ['Episodios al año', '0,23', '0,26', '0,12', '0,14'],
         ['GAS al final', '85,1', '75,2', '88,3', '77,4']],
        [dict(title='Propuesta', pill='E · P1072', body=[
            'Hablar de «enfermedad bipolar, subtipo afectivo» y «subtipo esquizoafectivo», y no de trastorno afectivo o '
            'esquizoafectivo de tipo bipolar.']),
         dict(title='Polo unipolar', pill='E · P1073', body=[
            'Las diferencias de inicio y de resultado hacen más difícil que en el polo bipolar una entidad única de '
            '«enfermedades unipolares».']),
         dict(title='Lectura', pill='I', body=[
            'La polaridad agrupó a los pacientes mejor que los síntomas esquizofrénicos: el eje unipolar y bipolar atraviesa '
            'la psicosis (p. %d).' % pg_new('marn90iii')])],
        'marn90i')
    _extra(it, 405, 'Adaptación excelente en la WHO/DAS al final (P1072 y P1073)',
           [('Bipolar afectivo', 66.7, '66,7 %'), ('Bipolar esquizoafectivo', 48.2, '48,2 %'),
            ('Unipolar afectivo', 63.2, '63,2 %'), ('Unipolar esquizoafectivo', 62.2, '62,2 %')],
           75.0, 330, PURPLE,
           'En el polo unipolar la diferencia estuvo en la mala adaptación: 11,1 % de los esquizoafectivos y ninguno de los '
           'afectivos.',
           'marn90i')
    return it


# ================================================================== Marneros, Deister y Rohde 1990 (III)
def marn90iii(n, part):
    _sync()
    it = _lamina(
        n, part, 'Colonia: dos grupos voluminosos, unipolar y bipolar (1990)', 'NOSOLOGÍA · UNIPOLAR Y BIPOLAR',
        'E · P1074 (Estudio de Colonia: 121 unipolares y 86 bipolares, afectivos y esquizoafectivos juntos, seguidos una media '
        'de 28,3 y 24,4 años) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('angst78'), pg_new('marn90i')),
        'Al juntar afectivos y esquizoafectivos, las diferencias clásicas entre unipolares y bipolares se mantuvieron: sexo, '
        'inicio, personalidad y curso.',
        'Diseño y resultados (P1074)',
        [('Muestra', '121 unipolares (76 afectivos y 45 esquizoafectivos) y 86 bipolares (30 y 56); observación mínima de 10 '
                     'años; parámetros de curso con distribución log-normal.'),
         ('Perfil', 'Unipolares: más mujeres (77,7 frente a 58,1 %), inicio más tardío (35,9 frente a 29,7 años) y más '
                    'typus melancholicus (45,8 frente a 19,3 %).'),
         ('Curso', 'Bipolares: más curso polifásico (72,1 frente a 44,6 %), más episodios (5,4 frente a 3,4) y ciclos más '
                   'cortos (20,6 frente a 37,4 meses); el episodio duró lo mismo.'),
         ('Resultado', 'Bipolares: más pérdida de autonomía (21,1 frente a 7,1 %) y menos desarrollo social esperado (69,8 '
                       'frente a 82,6 %); GAS y WHO/DAS sin diferencia significativa.'),
         ('Estado', 'Apoyada para el curso: reproduce las diferencias de Angst y Perris en otra cohorte larga, aunque '
                    'hospitalaria y con premórbido retrospectivo (E4).', ESTADO['Apoyada'])],
        'Unipolar frente a bipolar (P1074, tablas 1, 2 y 4)',
        [('Variable', 524), ('Unipolar', 820), ('Bipolar', 940), ('p', 1050)],
        [['Pródromos de más de seis meses', '32,2 %', '14,0 %', '0,003'],
         ['Episodios al año', '0,13', '0,25', '< 0,001'],
         ['Ciclo medio (meses)', '37,4', '20,6', '< 0,001'],
         ['Inactividad final (años)', '16,0', '11,9', '0,002']],
        [dict(title='Personalidad', pill='E · P1074', body=[
            'La personalidad esténica, segura de sí, fue casi el doble de frecuente en los bipolares (42,2 frente a 22,0 %); '
            'la asténica no difirió.']),
         dict(title='Conclusión', pill='E · P1074', body=[
            'Dos entidades distintas y «voluminosas», heterogéneas en fenomenología y pronóstico, mejor descritas con '
            'subtipos afectivo y esquizoafectivo.']),
         dict(title='Lectura', pill='I', body=[
            'Colonia defiende la discontinuidad con datos de curso y Benazzi el continuo con datos de síntomas: cada '
            'posición elige su validador (p. %d).' % pg_new('benbridge07')])],
        'marn90iii')
    _extra(it, 405, 'Curso polifásico, cuatro episodios o más (P1072 a P1074)',
           [('Bipolar esquizoafectivo', 75.0, '75,0 %'), ('Bipolar afectivo', 66.7, '66,7 %'),
            ('Unipolar afectivo', 46.1, '46,1 %'), ('Unipolar esquizoafectivo', 42.2, '42,2 %')],
           80.0, 330, NAVY,
           'Media de episodios: 5,4 (de 1 a 19) en los bipolares y 3,4 (de 1 a 17) en los unipolares.',
           'marn90iii')
    return it


# ================================================================== Benazzi 2005 (revisión)
def bencont05(n, part):
    _sync()
    it = _lamina(
        n, part, 'TDM y TB: ¿continuo o discontinuo? Nueve argumentos (2005)', 'NOSOLOGÍA · CONTINUIDAD',
        'E · P1075 (revisión narrativa, Current Psychiatry Reports, 2005), opinión de experto | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('benazzi07'), pg_new('unityhet')),
        'Benazzi reúne nueve líneas de evidencia a favor de un continuo entre el TB II y el TDM, desde la depresión mixta '
        'hasta la falta de zonas de rareza.',
        'Contenido (P1075)',
        [('Mixtos', 'La depresión mixta aparece en cerca del 60 % de los TB II y del 30 % de los TDM ambulatorios sin '
                    'fármacos; la hipomanía disfórica, en torno al 15 %.'),
         ('Familia', 'En los familiares de probandos TB I y TB II, el trastorno afectivo más frecuente es el TDM, aunque cada '
                     'tipo bipolar se agrega en su propia familia.'),
         ('Sin rareza', 'El número de síntomas atípicos (0 a 6) y de síntomas hipomaníacos (0 a 8) siguió una distribución '
                        'casi normal, sin el valle que pedían Kendell y Jablensky.'),
         ('Curso', 'Cerca del 40 % de los TDM viró a TB en algunos seguimientos, sobre todo con muchos episodios, inicio '
                   'precoz, historia familiar y depresión mixta.'),
         ('Estado', 'Marco. Revisión de un autor que defiende el continuo; buena parte de las cifras procede de su propia '
                    'consulta (E6).', ESTADO['Marco'])],
        'Las nueve líneas de continuidad (P1075)',
        [('Líneas', 524), ('Argumento', 680)],
        [['1 y 2', 'Mixtos e hipomanía disfórica; TDM en familias bipolares'],
         ['3 y 4', 'Sin zona de rareza; TDM con rasgos bipolares'],
         ['5 a 7', 'Virajes; síntomas y factores hipomaníacos en el TDM'],
         ['8 y 9', 'Recurrencia; predominio depresivo en el TB']],
        [dict(title='Factores', pill='E · P1075', body=[
            'Dentro del episodio depresivo la hipomanía forma dos factores: activación mental (pensamientos agolpados e '
            'irritabilidad) y motora (agitación y locuacidad).']),
         dict(title='TDM puro', pill='E · P1075', body=[
            'Con un criterio de espectro, el TDM sin rasgos bipolares quedaría en torno al 30 % de los deprimidos '
            'ambulatorios.']),
         dict(title='Lectura', pill='I', body=[
            'La agitación sin otros síntomas hipomaníacos no se distinguió de la depresión no agitada: el argumento descansa '
            'en la combinación (p. %d).' % pg_new('benazzi04')])],
        'bencont05')
    _extra(it, 405, 'Cifras aproximadas de la revisión (P1075)',
           [('Depresión mixta en el TB II', 60.0, '60 %'), ('Depresión mixta en el TDM', 30.0, '30 %'),
            ('TDM sin rasgos bipolares', 30.0, '30 %'), ('Hipomanía disfórica', 15.0, '15 %')],
           65.0, 330, PURPLE,
           'Todas se refieren a deprimidos ambulatorios; el autor no da intervalos y las toma sobre todo de sus series.',
           'bencont05')
    return it


# ================================================================== Benazzi 2007 (puente)
def benbridge07(n, part):
    _sync()
    it = _lamina(
        n, part, '¿Tiende la depresión mixta un puente entre TB II y TDM? (2007)', 'NOSOLOGÍA · CONTINUIDAD',
        'E · P1076 (650 ambulatorios consecutivos en un episodio depresivo mayor, 389 TB II y 261 TDM, sin fármacos, consulta '
        'privada, 2007) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('benakis08'), pg_new('bencont05')),
        'Los validadores clásicos separaron el TB II del TDM; la correlación entre síntomas depresivos e hipomaníacos dentro '
        'del episodio apuntó a un continuo.',
        'Diseño y resultados (P1076)',
        [('Muestra', '389 TB II y 261 TDM consecutivos, sin psicofármacos durante dos semanas; SCID-CV modificada, guía de '
                     'hipomanía e historia familiar; hipomanía de dos días o más.'),
         ('Validadores', 'TB II frente a TDM: inicio 22,8 frente a 31,8 años, cinco episodios o más 78,9 frente a 58,2 %, '
                         'atípicos 52,6 frente a 28,7 % e historia familiar bipolar 44,7 frente a 15,3 %.'),
         ('Mixta', 'Tres síntomas hipomaníacos o más en el 64,5 % del TB II y el 32,1 % del TDM (OR 3,8); la gravedad '
                   'global (GAF 50,2 frente a 50,9) no difirió.'),
         ('Correlación', 'El número de síntomas depresivos se correlacionó con el de hipomaníacos (r 0,37), y la mixta creció '
                         'con cada síntoma depresivo añadido.'),
         ('Estado', 'Parcial. Un solo entrevistador interesado en el TB II y diseño transversal; el autor admite que la '
                    'correlación tiene otras lecturas (E4).', ESTADO['Parcial'])],
        'Síntomas hipomaníacos dentro del episodio (P1076, tabla 2)',
        [('Síntoma', 524), ('TB II', 820), ('TDM', 920), ('OR', 1030)],
        [['Irritabilidad', '61,6 %', '34,8 %', '3,0'],
         ['Pensamientos acelerados o agolpados', '76,8 %', '54,7 %', '2,7'],
         ['Agitación psicomotora', '35,9 %', '17,6 %', '2,6'],
         ['Locuacidad', '24,9 %', '9,5 %', '3,1']],
        [dict(title='Asociaciones', pill='E · P1076', body=[
            'Los síntomas hipomaníacos se ligaron sobre todo a los atípicos (aumento de peso, sobreingesta, hipersomnia), a '
            'la culpa y a las ideas de muerte.']),
         dict(title='Tratamiento', pill='E · P1076', body=[
            'El autor aconseja buscar hipomanía en toda depresión y, si hay mixta, controlar antes la excitación con un '
            'estabilizador y añadir el antidepresivo después.']),
         dict(title='Lectura', pill='I', body=[
            'Las diferencias en validadores pueden ser tautológicas, porque el DSM define los grupos por esos mismos rasgos; '
            'la respuesta depende del método (p. %d).' % pg_new('marn90iii')])],
        'benbridge07')
    _extra(it, 405, 'Depresión mixta según el número de síntomas depresivos (P1076, tabla 3)',
           [('Ocho o más: cociente positivo', 1.40, '1,40'), ('Diez o más', 2.55, '2,55'),
            ('Once o más', 3.7, '3,7'), ('Doce o más', 5.6, '5,6')],
           6.0, 330, RED,
           'Con doce síntomas o más la especificidad fue del 99,3 %, pero la sensibilidad cayó al 3,5 %.',
           'benbridge07')
    return it


for _f in (angst78, marn90i, marn90iii, bencont05, benbridge07):
    _f.nofix = True

PLACE = [('2', 'vieta97', angst78), ('2', 'angst78', marn90i), ('2', 'marn90i', marn90iii),
         ('2', 'marn90iii', bencont05), ('2', 'bencont05', benbridge07)]
