"""Atlas v4.78 · pronóstico y cognición, lote 5: cognición por fase, psicosis y continuo con la esquizofrenia (P1188–P1192).

Cinco láminas en el cap. 6, tras la revisión de lo que se sabe de la cognición en el TB (kera21): la cognición en la
depresión y en la manía o hipomanía (P1188, 2016), la psicosis previa en el TB I eutímico (P1189, 2007), el continuo
cognitivo entre el TB psicótico y la esquizofrenia en el B-SNIP (P1190, 2013), la revisión de 36 estudios comparativos
(P1191, 2016) y la jerarquía cognitiva de los trastornos del ánimo (P1192, 2025).

Figuras según el dato: perfil por prueba en dos fases, halteras por prueba con y sin psicosis, eje de z con bosque pareado
de heredabilidad, barras divergentes de recuento de estudios y cascada de varianza con franja de R². Las d de P1188 y
P1189 las calcula el atlas a partir de las medias y DE publicadas. El estado de cada elemento lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages41 import para, ctext
from pages33 import dot
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL  # noqa: F401
import pages153 as _P153

PG = None
POS = {}
TAG = 'RESIDUO · COGNICIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _f(v, d=2):
    return ('%.*f' % (d, v)).replace('.', ',').replace('-', '−')


def _rtext(it, xr, base, s, font, size, col):
    it.append(text(xr - sw(s, font, size), base, s, font, size, col))


def _sq(it, cx, cy, r, col):
    it.append(rect_top(cx - r, cy - r, cx + r, cy + r, 1, fill=col, stroke=col, lw=0.8))


def _scale(x0, x1, lo, hi):
    return lambda v: x0 + (v - lo) / float(hi - lo) * (x1 - x0)


def _mark(it, x, y, col, full, r=4.6):
    if full:
        dot(it, x, y, r, col)
    else:
        dot(it, x, y, r, WHITE, stroke=col, lw=1.8)


def _dash_v(it, x, top, bot, col=GRAY):
    for y in range(int(top), int(bot), 6):
        it.append(line_top(x, y, x, min(y + 3, bot), stroke=col, lw=0.6))


def _pf_row(it, X, y, est, l, h, col, shape):
    it.append(line_top(X(l), y, X(h), y, stroke=col, lw=1.8))
    for v in (l, h):
        it.append(line_top(X(v), y - 3.5, X(v), y + 3.5, stroke=col, lw=1.8))
    if shape == 'sq':
        _sq(it, X(est), y, 4.0, col)
    else:
        dot(it, X(est), y, 4.2, col)
    it.append(text(X(h) + 7, y + 3.2, '%s [%s–%s]' % (_f(est), _f(l), _f(h)), 'Roboto-Medium', 8.4, INK))


# ================================================================== Świtalska 2016, depresión frente a manía
def _fig_swit(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Distancia a los controles por prueba (d calculada por el atlas; positivo = peor)')
    tests = [('WCST', 'categorías'), ('WCST', 'persever.'), ('WCST', 'nivel conc.'), ('WCST', '1.ª categ.'),
             ('Stroop', 'A'), ('Stroop', 'B'), ('TMT', 'A'), ('TMT', 'B'), ('Fluidez', 'FAS'), ('N-back', 'aciertos'),
             ('N-back', 'TR')]
    D = [0.65, 0.34, 0.27, 0.43, 0.99, 0.97, 0.70, 0.72, 1.35, 0.75, 0.82]
    M = [1.26, 1.03, 1.00, 0.77, 0.83, 0.90, 0.55, 0.70, 0.67, 1.24, 0.53]
    dfull = [False, False, False, False, True, True, True, True, True, True, False]
    mfull = [True, True, True, True, True, True, False, True, True, True, False]
    px0, px1, pt0, pt1 = x0 + 44, x1 - 14, t0 + 40, t0 + 226
    step = (px1 - px0) / float(len(tests))
    XC = [px0 + step * (k + 0.5) for k in range(len(tests))]
    Y = _scale(pt1, pt0, 0, 1.4)
    it.append(rect_top(px0 + 1, pt0 - 14, px0 + 4 * step - 1, pt1, 2, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
    it.append(text(px0 + 6, pt0 - 3, 'Solo aquí difieren las fases: manía peor que depresión (*)', 'Roboto-Medium', 8.6, NAVY))
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4):
        it.append(line_top(px0, Y(v), px1, Y(v), stroke=INK if v == 0 else LINE, lw=1.0 if v == 0 else 0.5))
        _rtext(it, px0 - 6, Y(v) + 3.2, _f(v, 1), 'Roboto-Regular', 8.6, GRAY)
    for v, s in ((0.5, 'mediano'), (0.8, 'grande')):
        for xx in range(int(px0), int(px1), 7):
            it.append(line_top(xx, Y(v), min(xx + 3, px1), Y(v), stroke=GRAY, lw=0.6))
        it.append(text(px0 + 3, Y(v) - 3, s, 'Roboto-Regular', 8.0, GRAY))
    for serie, col in ((D, BLUE), (M, RED)):
        for k in range(len(tests) - 1):
            it.append(line_top(XC[k], Y(serie[k]), XC[k + 1], Y(serie[k + 1]), stroke=col, lw=1.4))
    for k, (a, b) in enumerate(tests):
        _mark(it, XC[k], Y(D[k]), BLUE, dfull[k])
        _mark(it, XC[k], Y(M[k]), RED, mfull[k])
        if k < 3:
            ctext(it, XC[k], Y(M[k]) - 9, '*', 'Roboto-Bold', 12, RED)
        ctext(it, XC[k], pt1 + 13, a, 'Roboto-Medium', 8.4, INK)
        ctext(it, XC[k], pt1 + 24, b, 'Roboto-Regular', 8.2, GRAY)
    ly = pt1 + 48
    dot(it, x0 + 8, ly - 3, 4.6, BLUE)
    it.append(text(x0 + 18, ly, 'Depresión bipolar (30)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 172, ly - 3, 4.6, RED)
    it.append(text(x0 + 182, ly, 'Manía o hipomanía (30)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 342, ly - 3, 4.6, WHITE, stroke=GRAY, lw=1.8)
    it.append(text(x0 + 352, ly, 'hueco: no difiere de los controles', 'Roboto-Regular', 9.0, INK))
    yb = para(it, x0, ly + 20, 'd con la DE combinada del grupo y de los controles (30), a partir de las medias y DE de la tabla '
              '2; la significación es la del análisis post hoc del artículo.', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def swit16(n, part):
    _sync()
    return _lamf(
        n, part, 'Cognición en la depresión y en la manía o hipomanía bipolares (2016)', TAG,
        _rel('E · P1188 (estudio transversal de 30 pacientes deprimidos, 30 maníacos o hipomaníacos y 30 controles, 2016)',
             'cogphase', 'cogman'),
        'Ambas fases rinden por debajo de los controles en velocidad, inhibición, fluidez y memoria de trabajo; solo el WCST '
        'separa la manía de la depresión.',
        'Diseño y hallazgos (P1188)',
        [('Muestra', 'Łódź: 30 pacientes con TB en depresión (HDRS 11 o más), 30 en manía o hipomanía (YMRS 11 o más) y 30 '
                     'controles, sin diferencias de edad, sexo ni estudios; se excluyeron la psicosis actual y la manía grave.'),
         ('Pruebas', 'WCST, Stroop A y B, TMT A y B, fluidez fonética (FAS) y N-back, con ANOVA y comparaciones post hoc por '
                     'pares entre los tres grupos.'),
         ('Fases', 'La manía rindió peor que la depresión y que los controles en categorías, perseveraciones y nivel '
                   'conceptual del WCST; en las demás pruebas, ambas fases quedaron a una distancia parecida de los controles.'),
         ('Medicación', 'Todos tomaban un eutimizante; antidepresivos, el 79 % de los deprimidos y el 7 % de los maníacos; '
                        'neurolépticos, el 36 % y el 86 %.'),
         ('Estado', 'Parcial: grupos pequeños y transversales, con fármacos distintos según la fase; el artículo no da tamaños '
                    'del efecto (E4).', ESTADO['Parcial'])],
        'Perfil del déficit en la depresión y en la manía frente a controles (P1188)', _fig_swit,
        [dict(title='Composición', pill='E · P1188', body=[
            'Los grupos no eran equivalentes: en la manía, 27 de 30 tenían TB I y el 57 % había tenido psicosis; en la '
            'depresión, 12 de 30 y el 33 %. El peor WCST de la manía puede deberse en parte a ello.']),
         dict(title='Fases iguales', pill='I', body=[
            'Fuera del WCST, depresión y manía muestran déficits de tamaño parecido, entre medianos y grandes: el déficit de '
            'la fase aguda no pertenece a un solo polo.']),
         dict(title='Lectura', pill='I', body=[
            'La cognición por fase en otros estudios está en la p. %d; la cognición en la manía, en la p. %d.'
            % (pg_new('cogphase'), pg_new('cogman'))])],
        'swit16')


# ================================================================== Bora et al. 2007, psicosis previa
def _fig_bora07(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Distancia a los controles por prueba (d calculada por el atlas; positivo = peor)')
    rows = [('WCST categorías', 0.31, 0.88, False, True), ('WCST perseveraciones', 0.43, 0.73, False, True),
            ('Stroop, interferencia', 0.83, 0.82, True, True), None,
            ('TMT A', 0.58, 0.87, True, True), ('TMT B', 0.78, 1.04, True, True), None,
            ('Fluidez semántica', 0.96, 1.03, True, True), ('Fluidez fonética', 0.77, 0.74, True, True),
            ('Cubos (WAIS-R)', 0.42, 0.91, False, True), None,
            ('RAVLT, ensayos 1–5', 0.50, 0.65, False, True), ('RAVLT, recuerdo', 0.65, 0.84, False, True),
            ('RAVLT, diferido', 0.51, 0.75, False, True), ('RAVLT, reconocimiento', 0.42, 0.64, False, False), None,
            ('CPT, omisiones', 0.71, 0.84, True, True), ('CPT, comisiones', 0.38, 0.70, False, True),
            ('CPT, variabilidad', 0.70, 0.92, True, True)]
    lx, gx0, gx1 = x0 + 150, x0 + 162, x1 - 40
    X = _scale(gx0, gx1, 0, 1.2)
    pitch, gap = 14.6, 6.0
    top = t0 + 34
    y = top
    ys = []
    for r in rows:
        if r is None:
            y += gap
        else:
            ys.append(y)
            y += pitch
    bot = ys[-1] + 10
    it.append(rect_top(x0, ys[0] - 7, x1, ys[0] + 7, 2, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
    for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2):
        it.append(line_top(X(t), top - 12, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, _f(t, 1), 'Roboto-Regular', 8.6, GRAY)
    for c, s in ((0.5, 'mediano'), (0.8, 'grande')):
        _dash_v(it, X(c), top - 12, bot)
        it.append(text(X(c) + 3, top - 15, s, 'Roboto-Regular', 8.0, GRAY))
    k = 0
    for r in rows:
        if r is None:
            continue
        lab, np_, p, npf, pf = r
        yy = ys[k]
        k += 1
        _rtext(it, lx, yy + 3.2, lab, 'Roboto-Regular', 9.0, INK)
        it.append(line_top(X(min(np_, p)), yy, X(max(np_, p)), yy, stroke=GRAY, lw=2.2))
        _mark(it, X(np_), yy, NAVY, npf, 4.4)
        _mark(it, X(p), yy, RED, pf, 4.4)
    it.append(text(X(0.88) + 9, ys[0] + 3.2, 'psicosis peor que sin psicosis', 'Roboto-Medium', 8.4, RED))
    ly = bot + 32
    dot(it, x0 + 8, ly - 3, 4.4, NAVY)
    it.append(text(x0 + 18, ly, 'Sin psicosis previa (25)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 178, ly - 3, 4.4, RED)
    it.append(text(x0 + 188, ly, 'Con psicosis previa (40)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 346, ly - 3, 4.4, WHITE, stroke=GRAY, lw=1.8)
    it.append(text(x0 + 356, ly, 'hueco: no difiere de los controles', 'Roboto-Regular', 9.0, INK))
    yb = para(it, x0, ly + 18, 'd sin ajustar frente a 30 controles; la significación es la del ANCOVA del artículo (edad, '
              'estudios y síntomas residuales).', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def bora07(n, part):
    _sync()
    return _lamf(
        n, part, 'Psicosis previa y cognición en el TB I eutímico (2007)', TAG,
        _rel('E · P1189 (estudio transversal de 65 pacientes con TB I eutímico, con y sin psicosis previa, y 30 controles, '
             '2007)', 'bora18', 'swit16'),
        'Con o sin psicosis previa, el TB I eutímico rinde peor que los controles en atención, velocidad, inhibición y '
        'fluidez; la psicosis solo añade déficit en el WCST.',
        'Diseño y hallazgos (P1189)',
        [('Muestra', 'Esmirna: TB I eutímico durante al menos cuatro meses y con dos o más episodios maníacos o mixtos, 40 con '
                     'psicosis previa y 25 sin ella, frente a 30 controles; el 95 % tomaba litio.'),
         ('Grupos', 'Igual edad de inicio (23 años) y duración parecida (187 y 164 meses); quienes habían tenido psicosis '
                    'habían ingresado más (2,21 frente a 1,12 ingresos).'),
         ('Resultados', 'Con ANCOVA, 14 de 17 medidas difirieron entre los tres grupos; solo las categorías del WCST separaron '
                        'a los pacientes con psicosis previa de los que no la habían tenido.'),
         ('Correlatos', 'El TMT A se asoció a la duración y al número de episodios (r 0,41 y 0,45). La edad de inicio, la '
                        'litemia y los años de estudio explicaron juntos el 57 % de la varianza del aprendizaje verbal.'),
         ('Estado', 'Parcial: grupos pequeños y litio casi universal; la psicosis previa coincide con más ingresos y puede '
                    'reflejar gravedad del curso (E4).', ESTADO['Parcial'])],
        'Déficit por prueba, con y sin psicosis previa (P1189)', _fig_bora07,
        [dict(title='Atención sostenida', pill='E · P1189', body=[
            'Las omisiones y la variabilidad del CPT estaban alteradas en ambos grupos: los autores proponen el déficit de '
            'atención sostenida como marcador de rasgo del TB I, con o sin psicosis.']),
         dict(title='Tipo de psicosis', pill='E · P1189', body=[
            'Ni la polaridad del episodio psicótico (maníaco, depresivo o ambos) ni su congruencia con el estado de ánimo '
            'cambiaron el rendimiento.']),
         dict(title='Lectura', pill='I', body=[
            'El metaanálisis de la psicosis previa y del TB I frente al II está en la p. %d; la cognición en la fase aguda, '
            'en la p. %d.' % (pg_new('bora18'), pg_new('swit16'))])],
        'bora07')


# ================================================================== Hill et al. 2013, B-SNIP
def _fig_hill(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Compuesto BACS de los probandos (z frente a normas publicadas)')
    ax0, ax1 = x0 + 30, x1 - 30
    X = _scale(ax0, ax1, 0, -1.6)
    ya = t0 + 52
    it.append(line_top(ax0, ya, ax1, ya, stroke=INK, lw=1.0))
    for t in (0, -0.4, -0.8, -1.2, -1.6):
        it.append(line_top(X(t), ya - 3, X(t), ya + 3, stroke=INK, lw=0.8))
        ctext(it, X(t), ya + 15, _f(t, 1), 'Roboto-Regular', 8.6, GRAY)
    pts = [(-0.77, 'TB con psicosis (227)', BLUE, True), (-1.08, 'Esquizoafectivo maníaco (110)', PURPLE, False),
           (-1.25, 'Esquizoafectivo depresivo (55)', PURPLE, True), (-1.42, 'Esquizofrenia (293)', RED, False)]
    for v, lab, col, up in pts:
        dot(it, X(v), ya, 5.4, col)
        s = '%s %s' % (lab, _f(v))
        if up:
            ctext(it, X(v), ya - 11, s, 'Roboto-Medium', 8.6, INK)
        elif v > -1.2:
            _rtext(it, X(v) + 6, ya + 30, s, 'Roboto-Medium', 8.6, INK)
        else:
            it.append(text(X(v) - 6, ya + 30, s, 'Roboto-Medium', 8.6, INK))
    b = ya + 56
    _head(it, x0, b, 'Familiaridad (h² e IC 90 %) en las familias con esquizofrenia y con TB')
    rows = [('Compuesto BACS', (0.50, 0.37, 0.63), (0.61, 0.42, 0.79)),
            ('Memoria verbal', (0.51, 0.35, 0.67), (0.42, 0.26, 0.58)),
            ('Secuencia de dígitos', (0.49, 0.34, 0.64), (0.51, 0.35, 0.67)),
            ('Fichas motoras', (0.32, 0.16, 0.48), (0.39, 0.21, 0.57)),
            ('Fluidez', (0.33, 0.17, 0.49), (0.52, 0.34, 0.70)),
            ('Claves de símbolos', (0.40, 0.22, 0.58), (0.47, 0.29, 0.65)),
            ('Torre de Londres', (0.29, 0.16, 0.42), (0.45, 0.27, 0.63))]
    gx0, gx1 = x0 + 150, x1 - 116
    X2 = _scale(gx0, gx1, 0, 1.0)
    pitch, gap = 11.6, 4.0
    top = b + 26
    bot = top + pitch * (2 * len(rows) - 1) + gap * (len(rows) - 1) + 8
    for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        it.append(line_top(X2(t), top - 10, X2(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X2(t), bot + 12, _f(t, 1), 'Roboto-Regular', 8.6, GRAY)
    y = top
    for name, ez, tb in rows:
        it.append(text(x0, y + 3.2 + pitch / 2, name, 'Roboto-Medium', 9.0, INK))
        _pf_row(it, X2, y, ez[0], ez[1], ez[2], RED, 'sq')
        y += pitch
        _pf_row(it, X2, y, tb[0], tb[1], tb[2], BLUE, 'dot')
        y += pitch + gap
    ly = bot + 30
    _sq(it, x0 + 6, ly - 3, 4.0, RED)
    it.append(text(x0 + 16, ly, 'Familias con esquizofrenia', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 196, ly - 3, 4.2, BLUE)
    it.append(text(x0 + 206, ly, 'Familias con TB con psicosis', 'Roboto-Regular', 9.0, INK))
    return ly + 6


def hill13(n, part):
    _sync()
    return _lamf(
        n, part, 'Del TB psicótico a la esquizofrenia: un continuo cognitivo (2013)', TAG,
        _rel('E · P1190 (B-SNIP: 685 probandos psicóticos, 772 familiares de primer grado y 295 controles, 2013)',
             'bort15', 'kusw16'),
        'El TB con psicosis rinde 0,8 DE por debajo de la norma y la esquizofrenia 1,4, con el mismo perfil por subtest; en '
        'ambos, el déficit es familiar.',
        'Diseño y hallazgos (P1190)',
        [('Muestra', 'Cinco centros de EE. UU.: 293 probandos con esquizofrenia, 227 con TB con psicosis y 165 '
                     'esquizoafectivos (110 maníacos y 55 depresivos), con sus familiares de primer grado y 295 controles.'),
         ('Medida', 'BACS de seis subtests (memoria verbal, dígitos, fichas motoras, fluidez, claves y Torre de Londres), en z '
                    'frente a normas publicadas; la lectura WRAT-4 estima el CI premorbido.'),
         ('Perfil', 'Entre probandos, la interacción grupo × subtest no fue significativa: el déficit es general y difiere en '
                    'grado, no en forma. El compuesto se asoció a la función social (r 0,27 y 0,31).'),
         ('Familiares', 'Los de esquizofrenia rindieron peor que los controles con o sin rasgos de personalidad del grupo A o '
                        'B; los de TB, solo cuando presentaban esos rasgos.'),
         ('Estado', 'Apoyada: muestra grande y bien caracterizada; fármacos, centro y síntomas explican menos del 5 % de la '
                    'varianza cognitiva (E4).', ESTADO['Apoyada'])],
        'Gradiente del déficit y familiaridad por subtest (P1190)', _fig_hill,
        [dict(title='Lectura premorbida', pill='E · P1190', body=[
            'La familiaridad de la lectura WRAT-4 fue 0,75 en las familias con esquizofrenia y 0,70 en las de TB, la más alta '
            'de las medidas; la del compuesto, 0,50 y 0,61.']),
         dict(title='Dimensión', pill='I', body=[
            'El orden TB, esquizoafectivo y esquizofrenia apoya un eje cognitivo que atraviesa las psicosis, pero el '
            'compuesto se correlacionó poco con la escala esquizo-bipolar (r −0,25).']),
         dict(title='Lectura', pill='I', body=[
            'La revisión de metaanálisis en TB y esquizofrenia está en la p. %d; los 36 estudios comparativos, en la p. %d.'
            % (pg_new('bort15'), pg_new('kusw16'))])],
        'hill13')


# ================================================================== Kuswanto et al. 2016, 36 estudios comparativos
def _fig_kusw(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Estudios que hallan la esquizofrenia peor que el TB, frente a los que no hallan diferencia')
    rows = [('Memoria verbal', 17, 15), ('Memoria de trabajo', 7, 17), ('Velocidad motora', 3, 6),
            ('Fluidez verbal', 10, 15), ('Atención y velocidad', 14, 13), ('Función ejecutiva', 15, 22)]
    cx0, cx1 = x0 + 232, x0 + 368
    unit = 9.4
    top = t0 + 52
    pitch = 34.0
    ctext(it, (x0 + cx0) / 2.0 + 30, top - 22, 'Esquizofrenia peor que TB', 'Roboto-Bold', 9.2, RED)
    ctext(it, (cx1 + x1) / 2.0 - 20, top - 22, 'Sin diferencia', 'Roboto-Bold', 9.2, TEAL)
    for k, (lab, a, b) in enumerate(rows):
        y = top + k * pitch
        ctext(it, (cx0 + cx1) / 2.0, y + 3.4, lab, 'Roboto-Medium', 9.4, INK)
        it.append(rect_top(cx0 - 6 - a * unit, y - 8, cx0 - 6, y + 8, 2, fill=RED, stroke=RED, lw=0.5))
        it.append(rect_top(cx1 + 6, y - 8, cx1 + 6 + b * unit, y + 8, 2, fill=TEAL, stroke=TEAL, lw=0.5))
        pct = int(round(100.0 * a / (a + b)))
        _rtext(it, cx0 - 12 - a * unit, y + 3.4, '%d (%d %%)' % (a, pct), 'Roboto-Medium', 9.0, INK)
        it.append(text(cx1 + 12 + b * unit, y + 3.4, '%d' % b, 'Roboto-Medium', 9.0, INK))
    bot = top + (len(rows) - 1) * pitch + 14
    for v in (5, 10, 15):
        for xx in (cx0 - 6 - v * unit, cx1 + 6 + v * unit):
            _dash_v(it, xx, top - 12, bot, LINE)
            ctext(it, xx, bot + 12, str(v), 'Roboto-Regular', 8.4, GRAY)
    yb = para(it, x0, bot + 34, 'Recuento de estudios, no metaanálisis. Un mismo estudio puede figurar en ambos lados si usó '
              'varias pruebas del dominio; entre paréntesis, el porcentaje de comparaciones del dominio en que la '
              'esquizofrenia rindió peor.', x1 - x0, size=9.0, lead=12.0, color=INK)
    yb = para(it, x0, yb + 8, 'Treinta y seis estudios de 2000 a 2015: 2.605 pacientes con esquizofrenia, 1.972 con TB '
              '(741 con TB psicótico en 14 estudios) y 2.512 controles.', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def kusw16(n, part):
    _sync()
    return _lamf(
        n, part, 'Esquizofrenia y TB frente a frente: 36 estudios comparativos (2016)', TAG,
        _rel('E · P1191 (revisión sistemática de 36 estudios con comparación directa en adultos, 2000–2015)', 'hill13',
             'bora07'),
        'La esquizofrenia rinde peor que el TB sobre todo en memoria verbal y en atención; en memoria de trabajo y fluidez '
        'predominan los estudios sin diferencia.',
        'Revisión (P1191)',
        [('Búsqueda', 'PRISMA, de enero de 2000 a julio de 2015: 139 registros, 61 leídos a texto completo y 36 incluidos, '
                      'todos con comparación directa entre esquizofrenia y TB en adultos.'),
         ('Muestras', 'Catorce estudios incluían TB psicótico y siete, esquizoafectivos (295 pacientes); seis carecían de '
                      'controles. No hay metaanálisis: el resultado se expresa en número de estudios.'),
         ('Ajuste', 'En fluidez, 15 de 22 estudios no hallaron diferencia tras ajustar por edad, sexo y CI; en las categorías '
                    'del WCST, el TB rindió mejor en 5 estudios e igual en 8.'),
         ('Correlatos', 'Peor cognición con menos estudios, más ingresos, más duración, síntomas negativos, falta de remisión y '
                        'antipsicóticos; los anticolinérgicos, con peor memoria verbal en la esquizofrenia.'),
         ('Estado', 'Parcial: el recuento de estudios no pondera el tamaño muestral ni la calidad, y las baterías difieren '
                    'entre estudios (E2).', ESTADO['Parcial'])],
        'Recuento de estudios por dominio cognitivo (P1191)', _fig_kusw,
        [dict(title='Remisión', pill='E · P1191', body=[
            'En un estudio (Meesters 2013), la esquizofrenia solo rindió peor que el TB cuando no estaba remitida: parte de '
            'la distancia entre ambos depende del estado clínico.']),
         dict(title='Litio y función', pill='E · P1191', body=[
            'Un estudio asoció el litio a peor cognición (Depp 2007) y otro no halló efecto (Altshuler 2004). La GAF fue más '
            'alta en el TB y se asoció a mejor cognición en ambos trastornos.']),
         dict(title='Lectura', pill='I', body=[
            'El gradiente del B-SNIP está en la p. %d; la psicosis previa en el TB I eutímico, en la p. %d.'
            % (pg_new('hill13'), pg_new('bora07'))])],
        'kusw16')


# ================================================================== Schandorff et al. 2025, jerarquía cognitiva
def _fig_scha(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Varianza de la memoria verbal explicada por el grupo, al añadir dominios nucleares (%)')
    rows = [('Grupo, sin mediadores', 4.7, None), ('+ función ejecutiva', 2.7, 42), ('+ atención y velocidad', 1.9, 60),
            ('+ memoria de trabajo', 1.4, 69), ('+ memoria de trabajo y atención', 0.8, 83), ('+ los tres dominios', 0.8, 83)]
    lx, gx0, gx1 = x0 + 196, x0 + 208, x1 - 120
    X = _scale(gx0, gx1, 0, 5.0)
    top = t0 + 34
    pitch = 20.0
    bot = top + pitch * (len(rows) - 1) + 12
    for t in range(0, 6):
        it.append(line_top(X(t), top - 12, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, '%d %%' % t, 'Roboto-Regular', 8.6, GRAY)
    for k, (lab, v, red) in enumerate(rows):
        y = top + k * pitch
        _rtext(it, lx, y + 3.4, lab, 'Roboto-Regular', 9.2, INK)
        if red is not None:
            it.append(rect_top(X(0), y - 7, X(4.7), y + 7, 2, fill=WHITE, stroke=GRAY, lw=0.8))
        it.append(rect_top(X(0), y - 7, X(v), y + 7, 2, fill=NAVY if red is None else TEAL, stroke=NAVY if red is None
                           else TEAL, lw=0.5))
        s = _f(v, 1) + ' %' + ('' if red is None else '  (−%d %%)' % red)
        it.append(text(X(4.7) + 8, y + 3.4, s, 'Roboto-Medium', 9.0, INK))
    yb = para(it, x0, bot + 30, 'Contorno gris: la varianza inicial del 4,7 %. Mediación parcial; en remisión completa (591), del '
              '4,9 % al 1 %.', x1 - x0, size=9.0, lead=12.0, color=INK)
    b = yb + 16
    _head(it, x0, b, 'Función diaria (FAST): R² ajustada de cada dominio por separado y de los cuatro juntos (%)')
    ax0, ax1 = x0 + 30, x1 - 40
    X2 = _scale(ax0, ax1, 0, 7)
    ya = b + 48
    it.append(line_top(ax0, ya, ax1, ya, stroke=INK, lw=1.0))
    for t in range(0, 8):
        it.append(line_top(X2(t), ya - 3, X2(t), ya + 3, stroke=INK, lw=0.8))
        ctext(it, X2(t), ya + 15, '%d %%' % t, 'Roboto-Regular', 8.6, GRAY)
    pts = [(1.2, 'ejecutiva', GRAY, True), (2.2, 'memoria verbal', GRAY, False), (4.1, 'atención', PURPLE, True),
           (4.7, 'memoria de trabajo', PURPLE, False), (6.5, 'los cuatro', NAVY, True)]
    for v, lab, col, up in pts:
        dot(it, X2(v), ya, 5.2, col)
        s = '%s %s %%' % (lab, _f(v, 1))
        ctext(it, X2(v), ya - 11 if up else ya + 29, s, 'Roboto-Medium', 8.8, INK)
    return ya + 36


def scha25(n, part):
    _sync()
    return _lamf(
        n, part, 'Jerarquía cognitiva: la memoria de trabajo como núcleo (2025)', TAG,
        _rel('E · P1192 (datos agrupados de 10 estudios: 900 pacientes remitidos con TB o depresión mayor y 605 controles, '
             '2025)', 'kusw16', 'kera21'),
        'Tres dominios nucleares explican el 83 % del déficit de memoria verbal ligado al diagnóstico; la memoria de trabajo y '
        'la atención son los que más pesan en la función diaria.',
        'Datos y análisis (P1192)',
        [('Muestra', 'Copenhague, 2008–2024: 763 pacientes con TB (41 % TB I) y 137 con depresión mayor, en remisión completa '
                     'o parcial, y 605 controles emparejados en edad, sexo y CI verbal.'),
         ('Déficit', 'En z frente a los controles: memoria de trabajo −0,5, memoria verbal −0,4, atención y velocidad −0,4 y '
                     'función ejecutiva −0,3, todos con p < 0,001.'),
         ('Redes', 'En los pacientes, los dominios están más intercorrelacionados que en los controles (atención y ejecutiva, '
                   '0,38); la memoria verbal se une a los dominios nucleares con correlaciones parciales de 0,15–0,21.'),
         ('Función', 'Con la FAST, solo la memoria de trabajo y la atención añadieron varianza en cualquier orden de entrada; '
                     'los cuatro dominios juntos explicaron el 6,5 %.'),
         ('Estado', 'Parcial: mediación transversal en un solo centro; la jerarquía es estadística y no demuestra causalidad '
                    '(E4).', ESTADO['Parcial'])],
        'Mediación de la memoria verbal y peso de cada dominio en la función (P1192)', _fig_scha,
        [dict(title='Medicación', pill='E · P1192', body=[
            'El 83 % tomaba fármacos: litio y anticonvulsivos, el 42 % cada uno; antipsicóticos, el 35 %, y antidepresivos, '
            'el 23 %. La mediana de duración de la enfermedad era de 8 años.']),
         dict(title='Dianas', pill='E · P1192', body=[
            'Los autores proponen abordar la cognición de forma amplia en las intervenciones procognitivas, con prioridad para '
            'la memoria de trabajo y la atención; la propuesta no se ha probado en ensayos.']),
         dict(title='Lectura', pill='I', body=[
            'La comparación con la esquizofrenia está en la p. %d; la prevalencia y el peso funcional del déficit, en la '
            'p. %d.' % (pg_new('kusw16'), pg_new('kera21'))])],
        'scha25')


for _f2 in (swit16, bora07, hill13, kusw16, scha25):
    _f2.nofix = True

PLACE = [('6', 'kera21', swit16), ('6', 'swit16', bora07), ('6', 'bora07', hill13), ('6', 'hill13', kusw16),
         ('6', 'kusw16', scha25)]
