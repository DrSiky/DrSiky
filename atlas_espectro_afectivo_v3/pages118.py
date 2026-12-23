"""Atlas v4.40 · capítulos 2 y 9: dos láminas más de la revisión histórica de Mason, Brown y Croarkin 2016 (P953).

1. La dicotomía de Kraepelin y sus críticos, de Kahlbaum a Leonhard (cap. 2, tras hist2).
2. Manía en la infancia: de la folie circulaire al DMDD (cap. 9, tras kidmania).

Las cifras proceden del texto completo de P953; donde la revisión resume estudios primarios, se dice «según P953».
No se cita su fecha de Hipócrates (errónea) ni las prevalencias de manía adolescente con y sin depresión (no cuadran
entre sí en el original). El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages110 import _note
from layout31 import PURPLE, TEAL, NAVY, BLUE  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== la dicotomía y sus críticos
def kraepcrit(n, part):
    _sync()
    it = _lamina(
        n, part, 'La dicotomía de Kraepelin y sus críticos, de Kahlbaum a Leonhard', 'NOSOLOGÍA · HISTORIA',
        'H · E · P953 (revisión, 2016), P138 (2005) | I · el estado lo asigna el atlas | relación con pp. %d, %d y %d'
        % (pg_new('hist2'), pg_new('dsmhist'), pg_new('kraepeds')),
        'La separación entre demencia precoz y locura maníaco-depresiva se discutió desde que se propuso; el propio Kraepelin '
        'dudó de ella, y los estudios modernos la apoyan solo en parte.',
        'Lo que resume la revisión (P953)',
        [('Kahlbaum (1863)', 'Primera clasificación que une síntomas, curso, desenlace, patología y causa: «vecordia», trastorno '
                             'limitado y remitente, frente a «vesania», trastorno completo y progresivo.'),
         ('Kraepelin', 'Agrupa en la locura maníaco-depresiva lo periódico y lo circular, la manía simple, casi toda la melancolía, '
                       'parte de la amencia y las coloraciones leves del ánimo: una sola enfermedad, más amplia que el TB actual.'),
         ('Los críticos', 'Hoche y Bonhoeffer (1912) niegan que una causa produzca un cuadro fijo; Wernicke (1906) propone tres '
                          'sistemas cerebrales; Kleist (1953) y Leonhard (1979) separan las psicosis bipolares de las monopolares.'),
         ('Datos modernos', 'Una cohorte de 413 primeros ingresos seguidos diez años separó la psicosis limitada al episodio '
                            'afectivo de la no afectiva y no apoyó un esquizoafectivo propio, según P953.'),
         ('Estado', 'Marco. Revisión histórica narrativa (E6): ordena el debate, no lo resuelve.',
          ESTADO['Marco'])],
        'Seis propuestas frente al modelo de Kraepelin (P953)',
        [('Autor (año)', 524), ('Propuesta', 690), ('Qué discute', 900)],
        [['Kahlbaum (1863)', 'Vecordia y vesania', 'Precedente: entidad natural'],
         ['Wernicke (1906)', 'Tres sistemas cerebrales', 'Psicosis por sistema dañado'],
         ['Hoche (1912)', 'Complejos sintomáticos', 'Sin relación lineal lesión-síntoma'],
         ['Bonhoeffer (1912)', 'Tipos de reacción', 'Una causa, cuadros distintos'],
         ['Kleist (1953)', 'Bipolar frente a monopolar', 'Manía y depresión, dos enfermedades'],
         ['Leonhard (1979)', 'Clasificación de las psicosis', 'Formas sistemáticas y asistemáticas']],
        [dict(title='Kraepelin contra sí mismo', pill='H · P953', body=[
            'En su obra tardía reconoce que no puede distinguir de forma satisfactoria las dos enfermedades y sospecha que el '
            'problema esté mal planteado; propone entender su estructura antes que ordenarlas en grupos.']),
         dict(title='Biotipos que cruzan fronteras', pill='E · P953', body=[
            'En B-SNIP, los biomarcadores de pacientes con esquizofrenia, esquizoafectivo y TB formaron tres biotipos que no '
            'coinciden con los diagnósticos; los criterios DSM dibujaban más bien un continuo de gravedad.']),
         dict(title='Lectura', pill='I', body=[
            'La crítica de Kleist y Leonhard sigue viva en la distinción entre bipolar y monopolar y en las psicosis cicloides; '
            'el esquizoafectivo es el diagnóstico con peor acuerdo entre clínicos. Cómo creció la categoría, edición a edición, p. %d.'
            % pg_new('kraepeds')])],
        'kraepcrit')
    _note(it, 380, 'Dónde falla el acuerdo diagnóstico (según P953)', [
        'Con rasgos afectivos y psicóticos a la vez, los clínicos discrepan más, sepan o no el diagnóstico de la familia; el '
        'esquizoafectivo DSM-III-R tuvo los peores coeficientes de confusión, mezclado con esquizofrenia, esquizofreniforme y '
        'TB I (Roy et al., 1997).',
        'La revisión propone medir por separado la gravedad depresiva, la psicosis y la activación motora y psíquica: la '
        'activación aumenta siempre en la manía, pero no disminuye en todas las depresiones.'], 'kraepcrit')
    return it


# ================================================================== manía infantil: historia y DMDD
def dmddhist(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía en la infancia: de la folie circulaire al DMDD (1898–2013)', 'EDAD · HISTORIA',
        'H · E · P953 (revisión, 2016) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('kidmania'), pg_new('dsmicd11')),
        'Los criterios de manía infantil siempre fueron detrás de los del adulto; el DSM-5 respondió al aumento de diagnósticos '
        'con un trastorno nuevo, la desregulación disruptiva del estado de ánimo (DMDD).',
        'Lo que resume la revisión (P953)',
        [('Primeros casos', 'En 1898 se publicó el caso de un niño de 13 años con folie circulaire, congruente con el TB I actual. '
                            'Kraepelin y Ziehen admitieron la manía infantil; Ziehen la describió como un cambio brusco de conducta.'),
         ('Siglo XX', 'Bradley la creía rara y desaconsejaba el diagnóstico. Abraham y Klein la leyeron desde el psicoanálisis; los '
                      'primeros analistas veían niños más sanos que los hospitalizados.'),
         ('Criterios', 'El DSM-II dedicó dos páginas a la infancia (reacción hipercinética). Weinberg y Brumback dieron los primeros '
                       'criterios descriptivos de manía infantil; el DSM-III añadió labilidad del ánimo al TDAH.'),
         ('DSM-5 (2013)', 'Especificador de rasgos mixtos, útil porque lo mixto es frecuente en jóvenes, y DMDD: irritabilidad grave '
                          'y persistente con rabietas; no se aplica con más de un día de síntomas hipomaníacos o maníacos.'),
         ('Estado', 'Parcial. Revisión narrativa (E6): no hay prevalencia definitiva del DMDD ni tratamientos con evidencia propia.',
          ESTADO['Parcial'])],
        'Hitos del diagnóstico de manía en niños (P953)',
        [('Año', 524), ('Hito', 640), ('Alcance', 880)],
        [['1898', 'Caso de folie circulaire a los 13 años', 'Equivale a un TB I'],
         ['Años treinta', 'Bradley y la bencedrina', 'Manía rara; diagnóstico desaconsejado'],
         ['1968', 'DSM-II: infancia y adolescencia', 'Reacción hipercinética'],
         ['1980', 'DSM-III: criterios del TDAH', 'Labilidad del ánimo asociada'],
         ['1994–2000', 'DSM-IV y DSM-IV-TR', 'Episodios maníaco, mixto e hipomaníaco'],
         ['2013', 'DSM-5', 'Rasgos mixtos y DMDD']],
        [dict(title='De la desregulación grave al DMDD', pill='E · P953', body=[
            'Leibenluft describió la desregulación grave del ánimo: irritabilidad crónica, hiperactivación e inestabilidad. Difiere '
            'del TB en historia familiar, evolución y neurobiología; el DMDD retira la hiperactivación.']),
         dict(title='Las críticas', pill='E · P953', body=[
            'Falta apoyo empírico para el cambio; el DMDD es muy comórbido con otros trastornos afectivos y de conducta, poco estable '
            'en algunos estudios y de fiabilidad subóptima en consultas externas.']),
         dict(title='Lectura', pill='I', body=[
            'El DMDD evita etiquetar de bipolar la irritabilidad no episódica; la manía episódica, aunque sea breve o mixta, sigue '
            'siendo del espectro bipolar.'])],
        'dmddhist')
    _extra(it, 405, 'Prevalencia de TB en adultos jóvenes en dos encuestas nacionales (según P953, %)',
           [('18–24 años', 5.85, '5,5–6,2 %'), ('25–29 años', 3.25, '3,1–3,4 %')],
           8.0, 330, BLUE,
           'Barras en el punto medio de cada rango. La caída hacia los treinta años sugiere una forma limitada al desarrollo, que '
           'remite sola; en 10.123 adolescentes, la manía casi se duplicó entre los 13–14 y los 17–18 años (I).', 'dmddhist')
    return it


PLACE = [('2', 'hist2', kraepcrit), ('9', 'kidmania', dmddhist)]
for _c, _a, _f in PLACE:
    _f.nofix = True
