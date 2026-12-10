"""Atlas v4.57 · depresión bipolar frente a unipolar, lote 8: melancolía (P1077).

Una lámina con la ficha común (pages48), en el cap. 1 tras melanch: la melancolía definida por la alteración psicomotora,
según el comité australiano MAC (P1077, 2017), opinión de experto.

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


# ================================================================== Parker et al. 2017, comité MAC
def parkmel17(n, part):
    _sync()
    it = _lamina(
        n, part, 'La melancolía, trastorno del movimiento y del ánimo (2017)', 'CRITERIOS · MELANCOLÍA',
        'E · P1077 (debate del comité australiano MAC, 13 autores, Bipolar Disorders, 2017) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('melanch'), pg_new('mitch04')),
        'El comité MAC pide tratar la melancolía como un subtipo categorial y definirla ante todo por la alteración psicomotora, '
        'no por síntomas que comparte con la depresión mayor.',
        'El argumento (P1077)',
        [('Problema', 'El especificador del DSM-5 exige 4 de 8 síntomas, y cuatro de ellos (anhedonia, alteración psicomotora, '
                      'pérdida de peso y culpa) son ya criterios de depresión mayor: separa poco.'),
         ('Movimiento', 'Durante unos 2.000 años la melancolía se vio como un trastorno del movimiento. La escala CORE, basada en '
                        'signos, resultó necesaria y suficiente para definirla.'),
         ('Validez', 'Cuanto más alta la puntuación CORE, mayor la no supresión con dexametasona y mejor la respuesta a la TEC; '
                     'pero la escala distingue menos en jóvenes y fuera del peor momento del episodio.'),
         ('Polo bipolar', 'Las depresiones del TB son con más constancia melancólicas, aunque a menudo con hiperfagia e '
                          'hipersomnia en los jóvenes; la psicótica suele ser melancólica.'),
         ('Estado', 'Marco. Opinión de un comité de expertos sin datos nuevos (E6), con apoyo logístico de Servier; las cifras '
                    'proceden de trabajos previos del primer autor.', ESTADO['Marco'])],
        'Lo que conviene pesar en la clínica (P1077)',
        [('Rasgo', 524), ('Qué buscar', 700)],
        [['Psicomotricidad', 'Lentitud o agitación sin causa orgánica; anergia'],
         ['Ánimo', 'Anhedonia y falta de reactividad, absolutas o distintivas'],
         ['Ritmo diurno', 'Mejoría a lo largo del día; algunos, peor al atardecer'],
         ['Concentración', 'Pensamiento lento y «nublado», no rumiación dispersa'],
         ['Atribución', 'Depresión vivida como impuesta; historia familiar de depresión o suicidio']],
        [dict(title='Tratamiento', pill='E · P1077', body=[
            'Gradiente de eficacia: menor con los ISRS, intermedia con los duales y mayor con tricíclicos e IMAO; la TEC es aún '
            'más potente. El antidepresivo superó a la TCC desde la cuarta semana en un ensayo.']),
         dict(title='Biología', pill='E · P1077', body=[
            'No supresión con dexametasona, latencia REM acortada y menor implicación de la red ejecutiva en la resonancia '
            'funcional, ligada a la anhedonia y a la falta de reactividad.']),
         dict(title='Lectura', pill='I', body=[
            'Frente a la propuesta de 2010 (p. %d), el núcleo pasa de la lista de síntomas al signo psicomotor, el mismo que la '
            'revisión de Sídney de 2004 asoció a la depresión bipolar I (p. %d).' % (pg_new('melanch'), pg_new('mitch04'))])],
        'parkmel17')
    _extra(it, 405, 'Cifras que recoge el comité (P1077)',
           [('Placebo en la melancolía', 10.0, '10 %'), ('Placebo en ensayos de depresión mayor', 60.0, '40–60 %'),
            ('Acierto de los síntomas solos', 65.0, '65 %'), ('Acierto del índice prototípico de Sídney', 80.0, '~80 %')],
           100.0, 330, PURPLE,
           'La barra de la depresión mayor marca el extremo superior del intervalo. El índice añade correlatos de la enfermedad '
           'a los síntomas para separar melancolía y depresión no melancólica.',
           'parkmel17')
    return it


for _f in (parkmel17,):
    _f.nofix = True

PLACE = [('1', 'melanch', parkmel17)]
