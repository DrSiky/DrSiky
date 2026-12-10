"""Atlas v4.47 · psicopatología de la manía, lote 8: manía en niños y adolescentes (P1026–P1028).

Tres láminas con la ficha común (pages48), todas en el cap. 7:
1. Cuatro fenotipos de la manía juvenil, propuesta del NIMH (P1026, 2003), tras la labilidad afectiva como predictor.
2. TB no especificado en la consulta infantil, LAMS (P1027, 2013), tras el TB no especificado en jóvenes (COBY).
3. TB I infantil y trastorno de conducta: evolución conjunta (P1028, 2018), tras la ciclotimia infantil.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages110 import _note
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Leibenluft et al. 2003
def leib03(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cuatro fenotipos de la manía juvenil (NIMH, 2003)', 'INFANCIA · DIAGNÓSTICO',
        'H · P1026 (propuesta de expertos del NIMH, 2003) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('bpnosyouth'), pg_new('dmddhist')),
        'Para ordenar la discusión sobre la manía infantil, el NIMH propuso un fenotipo estrecho, dos intermedios y uno amplio, '
        'definidos por los episodios, su duración y la euforia.',
        'Los cuatro fenotipos (P1026)',
        [('Problema', 'La irritabilidad crónica y la hiperactivación son comunes al TDAH, al trastorno negativista y a la depresión; '
                      'sin acuerdo sobre si bastan para diagnosticar manía, los estudios infantiles no eran comparables.'),
         ('Estrecho', 'Criterios completos del DSM-IV con duración plena (siete días la manía, cuatro la hipomanía), episodios '
                      'demarcados y un síntoma cardinal: ánimo elevado o expansivo, o grandiosidad.'),
         ('Intermedios', '(Hipo)manía no especificada: como el estrecho, pero con episodios de uno a tres días. (Hipo)manía '
                         'irritable: episodios de duración plena con ánimo irritable, no elevado.'),
         ('Amplio', 'Desregulación grave del ánimo: de 7 a 17 años, inicio antes de los 12, ira o tristeza la mitad del día, tres '
                    'signos de hiperactivación y estallidos tres veces por semana, durante doce meses o más.'),
         ('Estado', 'Propuesta. Revisión y consenso de un grupo del NIMH, sin datos propios; los fenotipos son hipótesis que '
                    'debían validarse con seguimiento y estudios familiares (E6).', ESTADO['Propuesta'])],
        'Rasgos que definen cada fenotipo (P1026, figuras 2 a 4)',
        [('Fenotipo', 524), ('Episodios', 800), ('Duración', 920), ('Euforia', 1040)],
        [['Estrecho', 'Sí', 'Plena', 'Sí'],
         ['(Hipo)manía no especificada', 'Sí', '1–3 días', 'Sí'],
         ['(Hipo)manía irritable', 'Sí', 'Plena', 'No'],
         ['Amplio (desregulación grave)', 'No', 'Crónica', 'Excluida']],
        [dict(title='La euforia separa', pill='H · P1026', body=[
            'Siguiendo a Geller, la euforia y la grandiosidad son los síntomas que mejor distinguen la manía del TDAH; la '
            'irritabilidad, en cambio, aparece en casi todos los trastornos infantiles.']),
         dict(title='Reglas de recuento', pill='H · P1026', body=[
            'Un síntoma solo cuenta si empeora con el cambio de ánimo; la menor necesidad de sueño no es insomnio, y la ciclación '
            'rápida exige cuatro episodios de duración plena al año, como en el adulto.']),
         dict(title='Lectura', pill='I', body=[
            'El fenotipo amplio es el antecedente de la desregulación disruptiva del ánimo del DSM-5 (p. %d); los intermedios '
            'se solapan con el TB no especificado de COBY (p. %d).' % (pg_new('dmddhist'), pg_new('bpnosyouth'))])],
        'leib03')
    _note(it, 380, 'Cómo se validarían los fenotipos (P1026, tabla 1)', [
        'Los autores aplican los cinco criterios de Robins y Guze: descripción clínica, pruebas de laboratorio y neuropsicológicas, '
        'delimitación de otros trastornos, seguimiento y estudios familiares.',
        'Como referencia adulta citan que la irritabilidad aparece en torno al 80 % de los maníacos y la disforia en menos de la '
        'mitad, y que entre el 20 y el 30 % de las manías eufóricas tienen además disforia.'],
        'leib03')
    return it


# ================================================================== Hafeman et al. 2013
def lams13(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB no especificado en la consulta infantil: LAMS (2013)', 'INFANCIA · DIAGNÓSTICO',
        'E · P1027 (707 niños de 6 a 12 años de nueve consultas ambulatorias, 2013) | I · el estado lo asigna el atlas | relación '
        'con pp. %d y %d' % (pg_new('bpnosyouth'), pg_new('vmcyc')),
        'Los niños con TB no especificado tenían la misma gravedad maníaca actual que los TB I, pero un peor episodio menos grave, '
        'menos hospitalizaciones y menos manía en los padres.',
        'Diseño y resultados (P1027)',
        [('Muestra', 'LAMS: 2.622 niños cribados con la PGBI-10M; se evaluaron 621 con síntomas maníacos elevados y 86 sin ellos. '
                     'Resultaron 71 TB I, 88 TB no especificado y 545 sin trastorno del espectro.'),
         ('Criterios', 'TB no especificado según COBY: ánimo elevado o irritable con dos síntomas (tres si irritable), cambio de '
                       'funcionamiento, cuatro horas al día durante cuatro días en la vida; 11 tenían ciclotimia.'),
         ('Gravedad', 'Igual que el TB I en la KMRS actual (20,5 frente a 20,9), la YMRS (25,2 frente a 25,9) y la CGAS (51,3 '
                      'frente a 50,9); menor en el peor episodio (KMRS de 21,9 frente a 26,5).'),
         ('Por qué no TB I', 'En 86 de 88 los episodios duraban menos de siete días; el 81 % llegaba al umbral de síntomas solo '
                             'con intensidad leve y el 24 % con intensidad moderada.'),
         ('Estado', 'Parcial. Transversal, en consultas generales y no en servicios de TB; los antecedentes familiares se '
                    'recogieron de los padres, no por entrevista directa (E4).', ESTADO['Parcial'])],
        'Comorbilidad, gravedad y familia, % (P1027, tablas 3 y 4)',
        [('Variable', 524), ('No especif.', 800), ('TB I', 920), ('Sin TBE', 1040)],
        [['Manía en un progenitor', '32,9', '42,2', '15,4'],
         ['Trastorno de conducta', '12,5', '14,1', '6,1'],
         ['Psicosis', '10,2', '22,5', '4,6'],
         ['Ideación suicida', '23,0', '36,6', '15,8'],
         ['Hospitalización psiquiátrica', '5,7', '42,2', '5,3'],
         ['TDAH', '70,4', '62,0', '66,6']],
        [dict(title='Síntomas', pill='E · P1027', body=[
            'En el peor episodio, el TB no especificado tuvo menos irritabilidad (72,7 frente a 91,6 %) y menos reducción del sueño '
            '(40,9 frente a 66,2 %), pero la misma euforia (78,4 frente a 83,1 %).']),
         dict(title='Inicio y sexo', pill='E · P1027', body=[
            'El trastorno empezó a los 6,8 años en el TB no especificado y a los 6,5 en el TB I; había más niñas en el primero '
            '(varones 51,1 frente a 64,8 %).']),
         dict(title='Lectura', pill='I', body=[
            'En una consulta general, el TB no especificado no es una forma leve: iguala la gravedad actual del TB I y su carga '
            'familiar duplica la de los niños sin espectro.'])],
        'lams13')
    _extra(it, 405, 'Síntomas en el peor episodio, % (P1027, tabla 5)',
           [('Irritabilidad, no especificado', 72.7, '72,7'), ('Irritabilidad, TB I', 91.6, '91,6'),
            ('Menos sueño, no especificado', 40.9, '40,9'), ('Menos sueño, TB I', 66.2, '66,2'),
            ('Euforia, no especificado', 78.4, '78,4'), ('Euforia, TB I', 83.1, '83,1')],
           100.0, 330, PURPLE,
           'Irritabilidad y sueño, diferencias significativas tras corregir por comparaciones múltiples (FDR); euforia, sin '
           'diferencia.',
           'lams13', pitch=14.5)
    return it


# ================================================================== Biederman et al. 2018
def biedcd18(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB I infantil y trastorno de conducta: remiten juntos (2018)', 'INFANCIA · CURSO',
        'E · P1028 (240 niños y adolescentes con TB I de cuatro cohortes del MGH, seguidos 6,6 años, 2018) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('lams13'), pg_new('vmcyc')),
        'Cuando el TB I infantil remitía, el trastorno de conducta lo hacía también: solo persistió en el 9 % de los remitidos, '
        'frente al 29 % de los persistentes.',
        'Diseño y resultados (P1028)',
        [('Muestra', 'Cuatro estudios prospectivos del MGH con la misma entrevista (KSADS-E): 15 niños y 15 niñas con TDAH, 105 TB '
                     'I de un estudio controlado y 105 de uno familiar; 11,8 años, 72 % varones y 95 % caucásicos.'),
         ('Seguimiento', 'Volvió el 77 % tras 6,6 años de media; de 176 analizables, el TB I persistía en el 52 % (40 % completo y '
                         '12 % subumbral) y el trastorno de conducta o antisocial en el 19 %.'),
         ('Basal', 'El 53 % tenía trastorno de conducta o de personalidad antisocial (del 33 al 55 % según la cohorte); el 34 % '
                   'había estado hospitalizado.'),
         ('Resultado', 'Trastorno de conducta en el año previo al seguimiento: 9 % de los remitidos frente a 29 % de los '
                       'persistentes (p = 0,001); al inicio, 45 frente a 58 % (p = 0,07).'),
         ('Estado', 'Parcial. Naturalista y sin control del tratamiento; las pérdidas fueron más varones y de nivel '
                    'socioeconómico bajo, y los estudios no se diseñaron para el trastorno de conducta (E4).', ESTADO['Parcial'])],
        'Trastorno de conducta según la evolución del TB I (P1028, tabla 3)',
        [('Grupo', 524), ('n', 820), ('Basal', 920), ('Seguimiento', 1030)],
        [['TB I remitido', '85', '45 %', '9 %'],
         ['TB I persistente', '91', '58 %', '29 %'],
         ['Muestra basal', '240', '53 %', '—'],
         ['Seguidos y analizables', '176', '—', '19 %']],
        [dict(title='Tratamiento', pill='E · P1028', body=[
            'Al inicio, el 44 % recibía medicación y psicoterapia y el 8 %, nada; en el seguimiento, el 18 % de los TB persistentes '
            'seguía sin tratamiento.']),
         dict(title='Por qué importa', pill='E · P1028', body=[
            'Los autores citan los registros suecos: en el TB, el riesgo relativo de delito violento es de 5,0 y el de delito no '
            'violento, de 2,9.']),
         dict(title='Lectura', pill='I', body=[
            'Es una asociación, no una prueba causal: no se sabe si la mejoría maníaca arrastra la conducta o si ambas responden a '
            'un tercer factor, como el tratamiento.'])],
        'biedcd18')
    _extra(it, 405, 'Trastorno de conducta o antisocial, % (P1028)',
           [('Muestra basal', 53.0, '53'), ('Remitidos, al inicio', 45.0, '45'), ('Persistentes, al inicio', 58.0, '58'),
            ('Remitidos, en el seguimiento', 9.0, '9'), ('Persistentes, en el seguimiento', 29.0, '29')],
           100.0, 330, RED,
           'Remitidos (85) frente a persistentes (91): χ² de 10,35 en el seguimiento (p = 0,001) y de 3,22 al inicio (p = 0,07).',
           'biedcd18', pitch=14.5)
    return it


for _f in (leib03, lams13, biedcd18):
    _f.nofix = True

PLACE = [('7', 'lability21', leib03), ('7', 'bpnosyouth', lams13), ('7', 'vmcyc', biedcd18)]
