"""Atlas v4.49 · psicopatología de la manía, lote 10: manía inducida (P1037–P1039).

Dos láminas con la ficha común (pages48), en el cap. 8, tras la revisión del viraje de 2026:
1. Metilfenidato y manía emergente con el tratamiento: el registro sueco (P1037, 2017).
2. CYP2D6 y viraje con antidepresivos: editorial (P1038, 2016) y serie de Salamanca (P1039, 2016, por su resumen).

Las cifras de P1037 y P1038 proceden del texto completo; las de P1039, de su resumen. El estado de cada elemento lo asigna el atlas
(I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages110 import _note  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Viktorin et al. 2017
def stimman(n, part):
    _sync()
    it = _lamina(
        n, part, 'Metilfenidato y manía: el registro sueco (2017)', 'VIRAJE · ESTIMULANTES',
        'E · P1037 (2.307 adultos con TB que iniciaron metilfenidato, registros suecos, diseño intraindividual, 2017) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('switch26'), pg_new('adhdbd')),
        'Sin estabilizador, el metilfenidato multiplicó el riesgo de manía en los seis meses siguientes; con estabilizador, el '
        'riesgo no aumentó, e incluso bajó al principio.',
        'Diseño y resultados (P1037)',
        [('Cohorte', 'De 65.683 TB del registro nacional, 5.506 (8,4 %) recibieron metilfenidato entre 2005 y 2013; 2.307 lo '
                     'iniciaron tras nueve meses sin él: 718 sin estabilizador y 1.103 con él.'),
         ('Diseño', 'Cada paciente es su propio control: Cox estratificado por individuo, seis meses antes frente a seis después del '
                    'inicio, en tramos de 0–3 y 3–6 meses; se ajustan así la gravedad, los genes y el entorno estables.'),
         ('Desenlace', 'Ingreso por manía o nueva dispensación de litio, valproato o antipsicótico en dosis antimaníaca, o solo el '
                       'ingreso. Estabilizadores: litio, valproato, olanzapina, quetiapina y aripiprazol.'),
         ('Resultado', 'Sin estabilizador, HR 6,7 (IC 95 %: 2,0 a 22,4) a 0–3 meses y 9,7 (2,9 a 31,7) a 3–6; con estabilizador, '
                       '0,6 (0,4 a 0,9) y 0,9 (0,5 a 1,7). Con solo ingresos, 3,3 (0,9 a 12,1; p = 0,067).'),
         ('Estado', 'Parcial. Observacional: no ajusta los cambios durante el seguimiento, no distingue TB I de TB II ni capta la '
                    'hipomanía, y el exceso puede deberse a bipolaridad no tratada (E4).', ESTADO['Parcial'])],
        'Hazard ratio de manía tras iniciar metilfenidato (P1037, tablas 2 y 3)',
        [('Grupo y desenlace', 524), ('0–3 meses', 800), ('3–6 meses', 920), ('Eventos', 1040)],
        [['Sin estabilizador: ingreso o fármaco', '6,67', '9,67', '61'],
         ['Sin estabilizador: solo ingreso', '3,33', '1,00', '24'],
         ['Con estabilizador: ingreso o fármaco', '0,56', '0,91', '195'],
         ['Con estabilizador: solo ingreso', '0,48', '0,86', '144']],
        [dict(title='Población', pill='E · P1037', body=[
            'Varones, 36,8 %; de 25 a 39 años, 46,8 %; primer diagnóstico de TB hacia los 32 años. Otros 486 pacientes (21,1 %), '
            'con exposición dudosa al estabilizador, quedaron fuera del análisis.']),
         dict(title='Tasas absolutas', pill='E · P1037', body=[
            'La proporción con manía en 12 meses fue menor sin estabilizador (0,08) que con él (0,18): quien no lo tomaba tenía '
            'menos manías previas, y el riesgo relativo no equivale al absoluto.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores piden descartar un TB antes de un estimulante en monoterapia; con estabilizador no hallaron asociación. '
            'No se midió la eficacia sobre el TDAH, comórbido en el TB (p. %d).' % pg_new('adhdbd')])],
        'stimman')
    _extra(it, 405, 'Metilfenidato y antidepresivos: HR a 0–3 meses (P1037, figura 2)',
           [('Metilfenidato sin estabilizador', 6.67, '6,67'), ('Antidepresivo sin estabilizador', 2.83, '2,83'),
            ('Antidepresivo con estabilizador', 0.79, '0,79'), ('Metilfenidato con estabilizador', 0.56, '0,56')],
           7.0, 330, RED,
           'Antidepresivos: registro sueco con el mismo método (P38, 2014); solo con ingresos, el metilfenidato aislado dio 3,33.',
           'stimman', pitch=14.5)
    return it


# ================================================================== Sánchez-Martín et al. 2016; Sánchez-Iglesias et al. 2016
def cyp2d6(n, part):
    _sync()
    it = _lamina(
        n, part, 'CYP2D6 y viraje con antidepresivos (2016)', 'VIRAJE · FARMACOGENÉTICA',
        'H · P1038 (editorial, 2016) | E · P1039 (224 pacientes psiquiátricos genotipados, Salamanca, 2016; resumen) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('switch26'), pg_new('stimman')),
        'En una serie de Salamanca, todos los bipolares metabolizadores lentos de CYP2D6 viraron a manía con ISRS; los autores '
        'proponen genotipar antes de tratar.',
        'La propuesta y su base (P1038, P1039)',
        [('Viraje', 'Casi todos los antidepresivos se han asociado al viraje afectivo emergente con el tratamiento, observado en el '
                    '10 al 70 % según el diseño, la medicación concomitante y el análisis; en el TB II es menos frecuente.'),
         ('CYP2D6', 'Metaboliza en torno al 25 % de los fármacos de uso común y cerca de la mitad de los que se prescriben en el '
                    'TB, antidepresivos y antipsicóticos; tiene más de 100 variantes alélicas.'),
         ('Fenotipos', 'Metabolizador lento, intermedio, normal y ultrarrápido. El lento va del 0 al 2 % en Asia y Oceanía al 2–11 % '
                       'en Europa; el ultrarrápido, del 0 al 22 % según la población.'),
         ('Serie (P1039)', '224 pacientes con psicosis, depresión, TB o ansiedad, genotipados con AmpliChip (33 alelos): todos los '
                           'bipolares metabolizadores lentos viraron a manía con sustratos de CYP2D6 como los ISRS.'),
         ('Estado', 'Sin probar. Editorial y una serie descriptiva sin grupo control; el resumen no da el número de bipolares lentos, '
                    'y genotipar antes de tratar no se ha probado en ensayos (E5–E6).', ESTADO['Sin probar'])],
        'Qué cambia según el fenotipo (P1038)',
        [('Fenotipo', 524), ('Con un sustrato de CYP2D6', 690), ('Propuesta de los autores', 920)],
        [['Lento', 'Respuesta exagerada o toxicidad; viraje con ISRS en la serie', 'Reducir la dosis (CPIC) o cambiar de fármaco'],
         ['Intermedio', 'Posible respuesta exagerada', 'Vigilar las combinaciones'],
         ['Normal con paroxetina o fluoxetina', 'Fenocopia: el inhibidor lo convierte en lento', 'Vigilar las combinaciones'],
         ['Ultrarrápido', 'No alcanza el nivel diana y puede no responder', 'Ajustar el fármaco o la dosis']],
        [dict(title='Alternativas', pill='H · P1038', body=[
            'Los autores usan escitalopram, sertralina o mirtazapina, que no dependen de CYP2D6; como varios ISRS pasan por CYP2C19, '
            'también polimórfico, aconsejan conocer ese genotipo.']),
         dict(title='Cuándo genotipar', pill='H · P1038', body=[
            'Suele hacerse a posteriori, para explicar un efecto adverso o un fracaso; los autores defienden hacerlo antes de empezar '
            'y sostienen que el coste se compensa con visitas e ingresos evitados.']),
         dict(title='Lectura', pill='I', body=[
            'Es una hipótesis farmacocinética del viraje, apoyada en una sola serie sin control; los datos clínicos del viraje con '
            'antidepresivos se revisan en la p. %d.' % pg_new('switch26')])],
        'cyp2d6')
    _extra(it, 405, 'Metabolizadores lentos de CYP2D6 por población, % (P1038)',
           [('Asia y Oceanía', 2.0, '0–2'), ('África y afroamericanos', 6.0, '1–6'), ('América', 8.0, '0–8'),
            ('Europa', 11.0, '2–11')],
           12.0, 330, PURPLE,
           'La barra marca el extremo superior del intervalo; el ultrarrápido llega al 22 % en algunas poblaciones.',
           'cyp2d6', pitch=14.5)
    return it


for _f in (stimman, cyp2d6):
    _f.nofix = True

PLACE = [('8', 'switch26', stimman), ('8', 'stimman', cyp2d6)]
