"""Atlas v4.79 · pronóstico y cognición, lote 6: cognición subjetiva, reserva cognitiva y neurodegeneración (P1193–P1199).

Siete láminas en el cap. 6, tras la jerarquía cognitiva de los trastornos del ánimo (scha25): la escala COBRA de quejas
cognitivas (P1193, 2013), las quejas en el TB frente a la depresión unipolar (P1194, 2012), los correlatos afectivos y del
sueño de la cognición subjetiva (P1195, 2022), la reserva cognitiva como moderadora (P1196, 2017), el solapamiento entre
el TB y la demencia frontotemporal (P1197, 2019), la propuesta del tipo VI del espectro bipolar (P1198, 2008) y la
resistencia a la insulina en el TB eutímico (P1199, 2022).

Figuras según el dato: franja de puntuaciones con punto de corte y piruletas de |rho|, halteras por ítem en dos niveles de
remisión con barras de β, franja de T con bosque de β por resultado, halteras de z por prueba según la reserva, flujo de
diagnóstico y matriz de solapamiento, diagrama de flujo de la serie de casos y gráfico de interacción. El error estándar
de P1199 lo calcula el atlas; la significación que se marca es la del artículo. El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages41 import para, ctext
from pages33 import dot, arrow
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
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _f(v, d=2):
    return ('%.*f' % (d, v)).replace('.', ',').replace('-', '−')


def _rtext(it, xr, base, s, font, size, col):
    it.append(text(xr - sw(s, font, size), base, s, font, size, col))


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


def _whisk(it, X, y, lo, hi, col, lw=1.6):
    it.append(line_top(X(lo), y, X(hi), y, stroke=col, lw=lw))
    for v in (lo, hi):
        it.append(line_top(X(v), y - 3.5, X(v), y + 3.5, stroke=col, lw=lw))


# ================================================================== Rosa et al. 2013, COBRA
def _fig_rosa(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Puntuación COBRA (0–48): media ± DE de controles y pacientes, y punto de corte')
    lx, ax0, ax1 = x0 + 118, x0 + 128, x1 - 70
    X = _scale(ax0, ax1, 0, 30)
    y1, y2, ya = t0 + 26, t0 + 46, t0 + 62
    it.append(line_top(ax0, ya, ax1, ya, stroke=INK, lw=1.0))
    for v in range(0, 31, 5):
        it.append(line_top(X(v), ya - 3, X(v), ya + 3, stroke=INK, lw=0.8))
        ctext(it, X(v), ya + 14, str(v), 'Roboto-Regular', 8.6, GRAY)
    _dash_v(it, X(10), y1 - 12, ya, OCHRE)
    it.append(text(X(10) + 4, y1 - 6, 'corte: más de 10', 'Roboto-Medium', 8.4, OCHRE))
    for y, lab, m, d, col in ((y1, 'Controles (124)', 8.67, 5.30, NAVY), (y2, 'Pacientes (91)', 16.69, 9.80, RED)):
        _rtext(it, lx, y + 3.2, lab, 'Roboto-Regular', 9.2, INK)
        _whisk(it, X, y, max(0, m - d), m + d, col)
        dot(it, X(m), y, 5.0, col)
        it.append(text(X(m + d) + 7, y + 3.2, '%s (%s)' % (_f(m), _f(d)), 'Roboto-Medium', 8.8, INK))
    para(it, x0, ya + 30, 'Área bajo la curva ROC 0,748 (IC 95 % 0,679–0,816); con más de 10 puntos, sensibilidad 68,1 % y '
         'especificidad 68,5 %. Consistencia interna α 0,913; con el cuestionario de Frankfurt, rho 0,888.', x1 - x0, size=9.0,
         lead=12.0, color=INK)
    b = ya + 66
    _head(it, x0, b, 'Correlación de la COBRA con las pruebas y con el curso, en los pacientes (|rho|)')
    tests = [('Memoria de trabajo (WAIS)', 0.437, 1), ('Figura de Rey, memoria', 0.327, 1), ('WCST, perseveraciones', 0.278, 1),
             ('CVLT diferido, claves', 0.261, 1), ('CVLT, lista A', 0.251, 1), ('CVLT diferido, libre', 0.241, 0),
             ('TMT B', 0.239, 0), ('Figura de Rey, plan', 0.222, 0), ('Velocidad (WAIS)', 0.202, 0), ('TMT A', 0.170, 0),
             ('CI premórbido', 0.150, 0), ('Stroop', 0.081, 0)]
    course = [('HAM-D residual', 0.297, 1), ('Episodios hipomaníacos', 0.267, 1), ('Total de episodios', 0.240, 1),
              ('Episodios depresivos', 0.204, 0), ('Episodios mixtos', 0.194, 0), ('Episodios maníacos', 0.180, 0),
              ('Edad', 0.175, 0), ('Ingresos', 0.079, 0), ('YMRS', 0.028, 0)]
    pitch, top = 13.0, b + 32
    bot = top + pitch * 11 + 8
    for (cx0, cx1, rows, sub, col) in ((x0, x0 + 290, tests, 'Pruebas neuropsicológicas (12)', PURPLE),
                                         (x0 + 309, x1, course, 'Variables del curso (9)', TEAL)):
        lx2, g0, g1 = cx0 + 128, cx0 + 136, cx1 - 34
        Xc = _scale(g0, g1, 0, 0.45)
        it.append(text(cx0, b + 18, sub, 'Roboto-Medium', 9.2, col))
        for t in (0, 0.1, 0.2, 0.3, 0.4):
            it.append(line_top(Xc(t), top - 9, Xc(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
            ctext(it, Xc(t), bot + 11, _f(t, 1), 'Roboto-Regular', 8.4, GRAY)
        for k, (lab, v, sig) in enumerate(rows):
            y = top + k * pitch
            _rtext(it, lx2, y + 3.1, lab, 'Roboto-Regular', 8.8, INK)
            it.append(line_top(Xc(0), y, Xc(v), y, stroke=col, lw=1.6))
            _mark(it, Xc(v), y, col, sig, 4.0)
            it.append(text(Xc(v) + 7, y + 3.1, _f(v, 3)[1:] if v < 1 else _f(v, 3), 'Roboto-Regular', 8.2, GRAY))
    yb = para(it, x0, bot + 28, 'Relleno: p < 0,05. La tabla del artículo no da el signo de rho; se representan magnitudes '
              '(más quejas con peor rendimiento y con más síntomas y episodios).', x1 - x0, size=8.8, lead=11.6, color=INK)
    return yb


def rosa13(n, part):
    _sync()
    return _lamf(
        n, part, 'Quejas cognitivas subjetivas: la escala COBRA (2013)', TAG,
        _rel('E · P1193 (validación en 91 pacientes con TB eutímico y 124 controles, 2013)', 'cogbp', 'scha25'),
        'Una escala breve y autoaplicada separa a pacientes y controles, pero solo se correlaciona en parte con las pruebas '
        'y más con la depresión residual y el número de episodios.',
        'Diseño y hallazgos (P1193)',
        [('Muestra', 'Barcelona: 91 pacientes con TB eutímicos durante tres meses o más (70 TB I y 21 TB II, 41,8 años) y 124 '
                     'controles; el 78,6 % tomaba eutimizantes y el 42,4 %, antidepresivos.'),
         ('Escala', 'COBRA: 16 ítems de 0 a 3 sobre memoria, atención, función ejecutiva, velocidad y orientación; un solo '
                    'factor y α 0,913. Los pacientes puntuaron 16,7 y los controles 8,7 (p < 0,001).'),
         ('Pruebas', 'Las quejas se correlacionaron con la memoria de trabajo, la memoria visual, las perseveraciones del WCST '
                     'y el recuerdo verbal (rho 0,25–0,44); no con la velocidad, el TMT A ni el Stroop.'),
         ('Curso', 'Más quejas con depresión residual, más hipomanías y más episodios totales, y en el TB II; menos con '
                   'empleo, más estudios y sin abuso de sustancias.'),
         ('Estado', 'Apoyada como instrumento de cribado de quejas (E4): transversal, sin fiabilidad test-retest y con la '
                    'medicación como posible factor de confusión.', ESTADO['Apoyada'])],
        'Discriminación de la COBRA y sus correlatos (P1193)', _fig_rosa,
        [dict(title='Discordancia', pill='E · P1193', body=[
            'La queja y el rendimiento medido solo se solapan en parte: una COBRA baja no descarta el déficit objetivo ni una '
            'alta lo confirma; la escala orienta hacia la evaluación neuropsicológica.']),
         dict(title='Depresión residual', pill='I', body=[
            'La correlación con la HAM-D, a pesar de la eutimia, indica que parte de la queja refleja síntomas depresivos '
            'subumbral, que son tratables.']),
         dict(title='Lectura', pill='I', body=[
            'La magnitud del déficit objetivo está en la p. %d; la jerarquía de dominios y su peso funcional, en la p. %d.'
            % (pg_new('cogbp'), pg_new('scha25'))])],
        'rosa13')


# ================================================================== Miskowiak et al. 2012, quejas en TB y depresión unipolar
def _fig_misk(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Media por ítem del CPFQ (1 mejor de lo normal a 6 ausente; más alto = peor)')
    items = [('Motivación', 3.6, 3.3, 3.0, 2.8), ('Alerta', 3.2, 3.0, 3.0, 2.6), ('Energía', 3.6, 3.3, 3.1, 2.7),
             ('Atención', 3.4, 3.2, 3.0, 2.7), ('Memoria', 3.5, 3.2, 3.0, 2.8), ('Encontrar palabras', 3.0, 2.9, 2.7, 2.4),
             ('Agudeza mental', 3.1, 3.0, 2.7, 2.7)]
    lx = x0 + 112
    blocks = [(x0 + 124, x0 + 344, 'Remisión parcial: 45 UD y 54 TB', 1), (x0 + 376, x1 - 14,
              'Remisión completa: 23 UD y 27 TB', 3)]
    top, pitch = t0 + 50, 18.0
    bot = top + pitch * 6 + 9
    for g0, g1, ttl, j in blocks:
        X = _scale(g0, g1, 2.2, 3.8)
        it.append(text(g0, t0 + 24, ttl, 'Roboto-Medium', 9.0, NAVY))
        for t in (2.4, 2.8, 3.2, 3.6):
            it.append(line_top(X(t), top - 10, X(t), bot, stroke=LINE, lw=0.5))
            ctext(it, X(t), bot + 11, _f(t, 1), 'Roboto-Regular', 8.4, GRAY)
        for k, r in enumerate(items):
            y = top + k * pitch
            ud, tb = r[j], r[j + 1]
            it.append(line_top(X(min(ud, tb)), y, X(max(ud, tb)), y, stroke=GRAY, lw=2.0))
            dot(it, X(ud), y, 4.4, TEAL)
            dot(it, X(tb), y, 4.4, RED)
    for k, r in enumerate(items):
        _rtext(it, lx, top + k * pitch + 3.2, r[0], 'Roboto-Regular', 9.0, INK)
    ly = bot + 30
    dot(it, x0 + 8, ly - 3, 4.4, TEAL)
    it.append(text(x0 + 18, ly, 'Depresión unipolar (UD)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 190, ly - 3, 4.4, RED)
    it.append(text(x0 + 200, ly, 'TB', 'Roboto-Regular', 9.0, INK))
    it.append(text(x0 + 240, ly, 'Total: 23,4 frente a 22,0 (p > 0,3); remisión completa: 20,3 y 18,8.', 'Roboto-Regular',
                   9.0, INK))
    b = ly + 28
    _head(it, x0, b, 'Qué predice el total del CPFQ (β estandarizada)')
    rows = [('Depresión (HDRS, ítems depresivos)', 0.39, NAVY), ('Ansiedad (HDRS, ítems de ansiedad)', 0.33, NAVY),
            ('Manía (MAS)', -0.22, NAVY), ('Remisión completa: depresión (HDRS)', 0.36, PURPLE)]
    lx2, g0, g1 = x0 + 214, x0 + 224, x1 - 60
    X2 = _scale(g0, g1, -0.3, 0.5)
    top2 = b + 22
    bot2 = top2 + 18 * 3 + 9
    for t in (-0.2, 0, 0.2, 0.4):
        it.append(line_top(X2(t), top2 - 10, X2(t), bot2, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X2(t), bot2 + 11, _f(t, 1), 'Roboto-Regular', 8.4, GRAY)
    for k, (lab, v, col) in enumerate(rows):
        y = top2 + k * 18
        _rtext(it, lx2, y + 3.2, lab, 'Roboto-Regular', 9.0, INK)
        it.append(rect_top(min(X2(0), X2(v)), y - 6, max(X2(0), X2(v)), y + 6, 1.5, fill=col, stroke=col, lw=0.5))
        s = _f(v, 2)
        if v >= 0:
            it.append(text(X2(v) + 6, y + 3.2, s, 'Roboto-Medium', 8.8, INK))
        else:
            _rtext(it, X2(v) - 6, y + 3.2, s, 'Roboto-Medium', 8.8, INK)
    yb = para(it, x0, bot2 + 28, 'Todos los pacientes: R² ajustada 0,45; remisión completa (morado): R² ajustada 0,30. El '
              'diagnóstico, la edad, el sexo y el consumo de alcohol no predijeron la queja.', x1 - x0, size=9.0, lead=12.0,
              color=INK)
    return yb


def misk12(n, part):
    _sync()
    return _lamf(
        n, part, 'Quejas cognitivas en el TB y en la depresión unipolar (2012)', TAG,
        _rel('E · P1194 (estudio transversal de 54 pacientes con TB y 45 con depresión unipolar en remisión, 2012)',
             'rosa13', 'cogbp'),
        'TB y depresión unipolar en remisión refieren las mismas quejas cognitivas, leves o moderadas; las predicen los '
        'síntomas depresivos y ansiosos, no el diagnóstico.',
        'Diseño y hallazgos (P1194)',
        [('Muestra', 'Copenhague: pacientes derivados a la clínica ambulatoria tras el alta de un primer a tercer ingreso; 54 '
                     'con TB y 45 con depresión unipolar en remisión parcial (HDRS 14 o menos y MAS 9 o menos).'),
         ('Escala', 'CPFQ de Fava: siete ítems de motivación, alerta, energía, atención, memoria, búsqueda de palabras y '
                    'agudeza mental, de 1 (mejor de lo normal) a 6 (ausente).'),
         ('Resultados', 'Sin diferencias entre diagnósticos en el total ni en ningún ítem, tampoco en remisión completa. '
                        'Motivación, energía, atención y memoria fueron las peor puntuadas.'),
         ('Predictores', 'La queja se correlacionó con la HDRS (rho 0,62); en la regresión, los ítems depresivos y ansiosos '
                         'de la HDRS la aumentaron y la manía subclínica la redujo.'),
         ('Estado', 'Apoyada en cuanto a la falta de diferencias en la queja (E4); sin pruebas objetivas ni datos de '
                    'medicación, el estudio no compara queja con rendimiento.', ESTADO['Apoyada'])],
        'Quejas por ítem en dos niveles de remisión y sus predictores (P1194)', _fig_misk,
        [dict(title='Discordancia', pill='E · P1194', body=[
            'Los autores contrastan la igualdad de quejas con el mayor déficit objetivo descrito en el TB y recomiendan '
            'evaluar la cognición con pruebas, no solo con la queja.']),
         dict(title='Manía subclínica', pill='I', body=[
            'El signo negativo de la MAS concuerda con la menor conciencia del déficit en la vertiente hipomaníaca; el '
            'artículo lo presenta como tendencia y el coeficiente es pequeño.']),
         dict(title='Lectura', pill='I', body=[
            'La escala COBRA y sus correlatos están en la p. %d; el déficit objetivo en el TB eutímico, en la p. %d.'
            % (pg_new('rosa13'), pg_new('cogbp'))])],
        'misk12')


# ================================================================== Siegel-Ramsay et al. 2022, PROMIS
def _fig_sieg(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'PROMIS cognitivo: T media ± DE de 140 pacientes frente a la población (50; DE 10)')
    lx, ax0, ax1 = x0 + 186, x0 + 196, x1 - 70
    X = _scale(ax0, ax1, 20, 65)
    y1, y2, ya = t0 + 30, t0 + 50, t0 + 68
    it.append(rect_top(X(40), y1 - 12, X(60), ya, 2, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
    it.append(line_top(X(50), y1 - 12, X(50), ya, stroke=GRAY, lw=1.0))
    it.append(text(X(50) + 4, y1 - 4, 'población ± 1 DE', 'Roboto-Regular', 8.2, GRAY))
    it.append(line_top(ax0, ya, ax1, ya, stroke=INK, lw=1.0))
    for v in range(20, 66, 5):
        it.append(line_top(X(v), ya - 3, X(v), ya + 3, stroke=INK, lw=0.8))
        ctext(it, X(v), ya + 14, str(v), 'Roboto-Regular', 8.6, GRAY)
    for y, lab, m, d, col in ((y1, 'Impacto diario (CF 8a)', 38.1, 9.6, NAVY),
                              (y2, 'Capacidad percibida (CF-Abilities)', 36.0, 8.8, PURPLE)):
        _rtext(it, lx, y + 3.2, lab, 'Roboto-Regular', 9.2, INK)
        _whisk(it, X, y, m - d, m + d, col)
        dot(it, X(m), y, 5.0, col)
        _rtext(it, X(m - d) - 7, y + 3.2, '%s (%s)' % (_f(m, 1), _f(d, 1)), 'Roboto-Medium', 8.8, INK)
    b = ya + 46
    _head(it, x0, b, 'Predictores de cada medida en el modelo de 12 variables (β estandarizada)')
    rows = [('Depresión (ASRS)', (-0.3, True, '0,005'), (-0.2, True, '0,04')),
            ('Ansiedad (GAD-7)', (-0.4, True, '0,02'), (-0.1, False, '0,49')),
            ('Alteración del sueño (PROMIS)', (-0.3, True, '0,01'), (-0.2, False, '0,05')),
            ('Manía (ASRS)', (0.1, False, '0,39'), None)]
    lx2, g0, g1 = x0 + 186, x0 + 196, x1 - 110
    X2 = _scale(g0, g1, -0.5, 0.2)
    top, blk = b + 30, 38.0
    bot = top + blk * 3 + 22
    for t in (-0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2):
        it.append(line_top(X2(t), top - 12, X2(t), bot, stroke=INK if abs(t) < 1e-9 else LINE,
                           lw=1.0 if abs(t) < 1e-9 else 0.5))
        ctext(it, X2(t), bot + 11, _f(t, 1), 'Roboto-Regular', 8.4, GRAY)
    for k, (lab, a, c) in enumerate(rows):
        y = top + k * blk
        _rtext(it, lx2, y + 10, lab, 'Roboto-Regular', 9.2, INK)
        for j, (val, col) in enumerate(((a, NAVY), (c, PURPLE))):
            if val is None:
                continue
            yy = y + j * 14
            v, sig, p = val
            it.append(line_top(X2(0), yy, X2(v), yy, stroke=col, lw=1.4))
            _mark(it, X2(v), yy, col, sig, 4.4)
            it.append(text(g1 + 10, yy + 3.2, '%s   p %s' % (_f(v, 1), p), 'Roboto-Regular', 8.6, INK))
    ly = bot + 30
    dot(it, x0 + 8, ly - 3, 4.4, NAVY)
    it.append(text(x0 + 18, ly, 'Impacto diario (R² aj. 0,33)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 200, ly - 3, 4.4, PURPLE)
    it.append(text(x0 + 210, ly, 'Capacidad percibida (R² aj. 0,30)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 420, ly - 3, 4.4, WHITE, stroke=GRAY, lw=1.8)
    it.append(text(x0 + 430, ly, 'hueco: p ≥ 0,05', 'Roboto-Regular', 9.0, INK))
    yb = para(it, x0, ly + 18, 'Sin efecto del tipo de TB, la edad, el sexo, la discapacidad (Sheehan) ni el centro. El '
              'coeficiente de la manía para la capacidad percibida no se representa.', x1 - x0, size=9.0, lead=12.0,
              color=INK)
    return yb


def sieg22(n, part):
    _sync()
    return _lamf(
        n, part, 'Quejas cognitivas, sueño, ansiedad y depresión en el TB (2022)', TAG,
        _rel('E · P1195 (revisión retrospectiva de 140 pacientes ambulatorios con TB, sin controles, 2022)', 'rosa13',
             'misk12'),
        'La cognición subjetiva queda más de una DE por debajo de la población y se asocia a la depresión, la ansiedad y el '
        'mal sueño, no al tipo de TB ni a la manía.',
        'Diseño y hallazgos (P1195)',
        [('Muestra', 'Austin (Texas), 2017–2020: 140 pacientes menores de 65 años de dos centros (TB I 77 %, TB II 17 %; '
                     '33,5 años), con comorbilidad frecuente: ansiedad 44 %, TEPT 22 % y TOC 13 %.'),
         ('Medidas', 'PROMIS Cognitive Function 8a (impacto en la vida diaria) y Cognitive Function-Abilities 8a (capacidad '
                     'percibida), en T; ASRS para manía y depresión, GAD-7, sueño PROMIS y Sheehan.'),
         ('Resultados', 'T de 38,1 y 36,0. Para el impacto diario, depresión, ansiedad y sueño fueron independientes; para la '
                        'capacidad percibida, depresión y sueño.'),
         ('Límites', 'Sin controles ni pruebas objetivas; todas las medidas son autoaplicadas y de un mismo momento, lo que '
                     'favorece las correlaciones entre ellas.'),
         ('Estado', 'Parcial: asociación transversal (E4); los autores proponen tratar el sueño y la ansiedad para mejorar '
                    'la cognición percibida, sin datos de intervención.', ESTADO['Parcial'])],
        'Cognición subjetiva frente a la población y sus predictores (P1195)', _fig_sieg,
        [dict(title='Diana tratable', pill='E · P1195', body=[
            'El sueño y la ansiedad pesan tanto como la depresión en la queja: son síntomas que la clínica puede abordar '
            'aunque el déficit objetivo persista.']),
         dict(title='Tres estudios', pill='I', body=[
            'Con escalas distintas (COBRA, CPFQ y PROMIS), los tres trabajos coinciden: la queja cognitiva sigue más al '
            'estado afectivo que al diagnóstico o al rendimiento.']),
         dict(title='Lectura', pill='I', body=[
            'La escala COBRA está en la p. %d; la comparación con la depresión unipolar, en la p. %d.'
            % (pg_new('rosa13'), pg_new('misk12'))])],
        'sieg22')


# ================================================================== Grande et al. 2017, reserva cognitiva
def _fig_gran(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'z frente a 32 controles, por prueba: reserva cognitiva baja (46) y alta (56)')
    rows = [('WCST, categorías', -0.59, -0.24, ''), ('WCST, perseveraciones', -1.97, -0.90, ''),
            ('Stroop, interferencia', -0.39, -0.51, ''), None,
            ('Dígitos directos', -0.94, -0.57, 'A 0,039'), ('TMT A', -2.43, -1.09, 'S < 0,001'),
            ('Dígitos inversos', -0.83, -0.72, ''), ('TMT B', -1.77, -0.64, 'S 0,015'), None,
            ('Fluidez fonética (FAS)', -1.04, -0.15, 'A 0,004'), ('Fluidez semántica', -1.03, -0.47, 'A 0,006'), None,
            ('CVLT, aprendizaje', -1.32, -0.66, 'S 0,002'), ('CVLT, libre corto', -0.90, -0.48, ''),
            ('CVLT, claves corto', -1.22, -0.57, 'A 0,046'), ('CVLT, diferido libre', -1.16, -0.76, ''),
            ('CVLT, diferido claves', -1.16, -0.84, ''), ('CVLT, reconocimiento', -1.24, -0.54, 'S 0,035')]
    lx, g0, g1 = x0 + 150, x0 + 162, x1 - 112
    X = _scale(g0, g1, -2.6, 0.2)
    pitch, gap = 14.6, 7.0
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
    for t in (-2.5, -2.0, -1.5, -1.0, -0.5, 0):
        it.append(line_top(X(t), top - 12, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, _f(t, 1), 'Roboto-Regular', 8.6, GRAY)
    it.append(text(g1 + 10, top - 15, 'p de la diferencia', 'Roboto-Medium', 8.2, GRAY))
    k = 0
    for r in rows:
        if r is None:
            continue
        lab, lo, hi, p = r
        yy = ys[k]
        k += 1
        adj = p.startswith('A')
        _rtext(it, lx, yy + 3.2, lab, 'Roboto-Bold' if adj else 'Roboto-Regular', 9.0, NAVY if adj else INK)
        it.append(line_top(X(min(lo, hi)), yy, X(max(lo, hi)), yy, stroke=GRAY, lw=2.2))
        dot(it, X(lo), yy, 4.4, RED)
        dot(it, X(hi), yy, 4.4, TEAL)
        if p:
            it.append(text(g1 + 10, yy + 3.2, ('ajust. ' if adj else 'sin ajustar ') + p[2:],
                           'Roboto-Bold' if adj else 'Roboto-Regular', 8.6, NAVY if adj else GRAY))
    ly = bot + 34
    dot(it, x0 + 8, ly - 3, 4.4, RED)
    it.append(text(x0 + 18, ly, 'Reserva baja', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 128, ly - 3, 4.4, TEAL)
    it.append(text(x0 + 138, ly, 'Reserva alta', 'Roboto-Regular', 9.0, INK))
    it.append(text(x0 + 246, ly, 'Negrita: diferencia que resiste el ajuste.', 'Roboto-Bold', 9.0, NAVY))
    yb = para(it, x0, ly + 18, 'Ajuste por ingresos y psicosis previa (Pillai V 0,577; p 0,021): de 8 diferencias sin ajustar '
              'quedan 4. Valores negativos = peor que los controles.', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def gran17(n, part):
    _sync()
    return _lamf(
        n, part, 'Reserva cognitiva alta como moderadora del déficit en el TB (2017)', TAG,
        _rel('E · P1196 (estudio transversal de 102 pacientes con TB eutímico y 32 controles, 2017)', 'bora07', 'cogbp'),
        'Con reserva cognitiva alta, el TB eutímico rinde mejor en atención, fluidez y memoria verbal, aun tras ajustar por '
        'ingresos y psicosis previa.',
        'Diseño y hallazgos (P1196)',
        [('Muestra', 'Barcelona: 102 pacientes con TB I o II eutímicos durante seis meses (YMRS 6 o menos y HDRS 8 o menos), '
                     'sin abuso en el último año ni CI inferior a 85, y 32 controles.'),
         ('Reserva', 'Puntuación de reserva cognitiva por rangos del CI premórbido (vocabulario), los años de estudio y el '
                     'prestigio ocupacional; la mediana separó reserva alta (56) y baja (46).'),
         ('Clínica', 'Con reserva baja, más ingresos (2,8 frente a 1,3), más psicosis previa (73 % frente a 49 %) y más '
                     'litio; con reserva alta, más hipomanías (5,2 frente a 2,1).'),
         ('Resultados', 'Sin ajustar, la reserva alta rindió mejor en 8 de 15 medidas; con el ajuste, en dígitos directos, '
                        'fluidez fonética y semántica y recuerdo verbal con claves.'),
         ('Estado', 'Parcial: transversal y con grupos pequeños; la reserva se mide en parte con el rendimiento actual '
                    '(vocabulario), lo que acerca predictor y resultado (E4).', ESTADO['Parcial'])],
        'Déficit por prueba según la reserva cognitiva (P1196)', _fig_gran,
        [dict(title='Tolerancia', pill='E · P1196', body=[
            'Los autores interpretan que la reserva alta permite soportar más episodios (más hipomanías y depresiones) con '
            'mejor rendimiento, como ocurre con la reserva en las demencias.']),
         dict(title='Qué mide la reserva', pill='E · P1196', body=[
            'La reserva se midió en parte con el rendimiento actual (vocabulario), lo que acerca el predictor al '
            'resultado: el orden causal queda sin resolver (P1196).']),
         dict(title='Lectura', pill='I', body=[
            'El efecto de la psicosis previa está en la p. %d; la magnitud del déficit en el TB eutímico, en la p. %d.'
            % (pg_new('bora07'), pg_new('cogbp'))])],
        'gran17')


# ================================================================== Nascimento et al. 2019, TB y demencia frontotemporal
def _fig_nasc(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Primer diagnóstico en la DFT variante conductual (datos de Woolley 2011)')
    _box(it, x0, t0 + 20, x0 + 168, t0 + 72, ['DFT variante', 'conductual (DFTvc)'], stroke=RED, size=9.4, lw=1.6)
    _box(it, x0 + 206, t0 + 20, x0 + 392, t0 + 72, ['51 %', 'primer diagnóstico', 'de trastorno del ánimo'], stroke=PURPLE,
         size=9.2, lw=1.6)
    _box(it, x0 + 432, t0 + 14, x1, t0 + 42, ['Depresión mayor: 60 %'], stroke=NAVY, size=9.4, lw=1.4)
    _box(it, x0 + 432, t0 + 50, x1, t0 + 78, ['TB: 18 %'], stroke=BLUE, size=9.4, lw=1.4)
    arrow(it, x0 + 170, t0 + 46, x0 + 203, t0 + 46, color=GRAY, lw=1.2, head=6.0)
    arrow(it, x0 + 394, t0 + 40, x0 + 429, t0 + 28, color=GRAY, lw=1.2, head=6.0)
    arrow(it, x0 + 394, t0 + 52, x0 + 429, t0 + 64, color=GRAY, lw=1.2, head=6.0)
    para(it, x0, t0 + 98, 'Revisión ciega de historias, citada por la revisión. La psicosis llega al 32 % en 97 casos de DFT '
         'con confirmación neuropatológica (delirios 21 %, alucinaciones 18 %).', x1 - x0, size=9.0, lead=12.0, color=INK)
    b = t0 + 146
    _head(it, x0, b, 'Qué separa y qué comparten el TB y la DFTvc, según la revisión')
    w = (x1 - x0 - 24) / 3.0
    cols = [('Solo TB', BLUE, ['Sin mutación mendeliana', 'conocida', 'Riesgo de demencia ligado', 'al número de episodios',
                                'Sin firma de Alzheimer en', 'el LCR; APOE4 no influye']),
            ('Compartido', PURPLE, ['Desinhibición, cambios de', 'dieta, menos conciencia', 'social y estereotipias',
                                    'Progranulina y NGF bajos;', 'IL-6 y TNF-α altos;', 'variantes HLA']),
            ('Solo DFTvc', RED, ['Tres causas genéticas:', 'MAPT, GRN y C9ORF72', 'Neurodegeneración en RM',
                                 'y PET, que puede faltar', 'al inicio', 'Curso progresivo'])]
    for k, (ttl, col, lines) in enumerate(cols):
        bx0 = x0 + k * (w + 12)
        it.append(rect_top(bx0, b + 14, bx0 + w, b + 36, 4, fill=col, stroke=col, lw=0.8))
        ctext(it, bx0 + w / 2, b + 29, ttl, 'Roboto-Bold', 9.6, WHITE)
        _box(it, bx0, b + 40, bx0 + w, b + 142, lines, stroke=col, size=9.0, lw=1.2)
    b2 = b + 166
    _head(it, x0, b2, 'Casos puente')
    yb = para(it, x0, b2 + 18, 'Fenocopia (Dols 2016): cuatro pacientes con TB con un cuadro de DFTvc posible y sin '
              'neurodegeneración en la imagen a los diez años. Mutación GRN en un TB de inicio tardío que evolucionó a DFTvc '
              '(Rubino 2017); expansión C9ORF72 en un TB cuyo padre, portador, tuvo DLFT en la autopsia (Meisler 2013).',
              x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def nasc19(n, part):
    _sync()
    return _lamf(
        n, part, 'TB y demencia frontotemporal: clínica y biología compartidas (2019)', TAG,
        _rel('E · P1197 (revisión narrativa de la clínica y los marcadores moleculares del TB y la DFT, 2019)', 'demman',
             'cogbp'),
        'La DFT variante conductual empieza con cambios de conducta que imitan la manía o la depresión; la mitad recibe '
        'primero un diagnóstico afectivo.',
        'Contenido de la revisión (P1197)',
        [('Clínica', 'La DFTvc empieza sin deterioro cognitivo, con desinhibición, cambios de dieta, pérdida de conciencia '
                     'social y estereotipias: rasgos que se confunden con la manía y, al principio, con la depresión.'),
         ('TB y demencia', 'El TB se asocia a más riesgo de demencia en la vejez, ligado al número de episodios con ingreso; '
                           'los seguimientos de 5 y 9 años de mayores con TB muestran poco declive añadido.'),
         ('Diferencial', 'La cognición social y la función ejecutiva separan la DFTvc de la depresión, no de la manía. Estudio '
                         'genético si hay demencia precoz, psicosis o manía en la familia.'),
         ('Biología', 'Progranulina plasmática baja, IL-6 y TNF-α altos y NGF bajo en ambos trastornos; los autores proponen '
                      'un envejecimiento cerebral acelerado como nexo, hipótesis sin probar.'),
         ('Estado', 'Marco: revisión narrativa sin búsqueda sistemática salvo para los marcadores; los datos moleculares en el '
                    'TB proceden de pocos estudios (E6).', ESTADO['Marco'])],
        'Primer diagnóstico de la DFTvc y matriz de solapamiento (P1197)', _fig_nasc,
        [dict(title='Alarma clínica', pill='E · P1197', body=[
            'Un primer episodio maníaco o una conducta desinhibida en la edad media o avanzada, sin antecedentes afectivos, '
            'obliga a pensar en una DFTvc y a seguir la evolución cognitiva.']),
         dict(title='Prudencia', pill='I', body=[
            'Los casos puente son anecdóticos y la fenocopia no progresa: el solapamiento no prueba una enfermedad común, '
            'sino la necesidad de un diagnóstico diferencial longitudinal.']),
         dict(title='Lectura', pill='I', body=[
            'La manía en las demencias está en la p. %d; el déficit cognitivo del TB eutímico, en la p. %d.'
            % (pg_new('demman'), pg_new('cogbp'))])],
        'nasc19')


# ================================================================== Ng et al. 2008, tipo VI
def _fig_ng(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Serie de 10 casos: del temperamento a la respuesta al tratamiento')
    xm = (x0 + x1) / 2.0
    hw = (x1 - x0 - 30) / 2.0
    L0, L1, R0, R1 = x0, x0 + hw, x1 - hw, x1
    _box(it, x0, t0 + 16, x1, t0 + 54, ['10 ancianos con síntomas afectivos de inicio tardío y declive cognitivo',
                                        'sin TB I ni II previo claro; revisión retrospectiva (California y Brasil)'],
         stroke=NAVY, size=9.2, lw=1.4)
    _box(it, L0, t0 + 76, L1, t0 + 116, ['Temperamento premórbido', 'hipertímico, ciclotímico o irritable: 10 de 10'],
         stroke=OCHRE, size=9.2, lw=1.4)
    _box(it, R0, t0 + 76, R1, t0 + 116, ['Antecedentes familiares', 'TB en 3; TB o trastornos afines en 7 de 10'],
         stroke=OCHRE, size=9.2, lw=1.4)
    _box(it, L0, t0 + 140, L1, t0 + 190, ['Casos 1–5', 'demencia con inestabilidad', 'afectiva secundaria'],
         stroke=BLUE, size=9.2, lw=1.6)
    _box(it, R0, t0 + 140, R1, t0 + 190, ['Casos 6–10', 'inestabilidad afectiva con síntomas', 'cognitivos secundarios'],
         stroke=PURPLE, size=9.2, lw=1.6)
    _box(it, L0, t0 + 214, L1, t0 + 264, ['Antidepresivos e inhibidores', 'de la colinesterasa:', 'ineficaces o empeoran'],
         stroke=RED, size=9.2, lw=1.6)
    _box(it, R0, t0 + 214, R1, t0 + 264, ['Eutimizantes o atípicos', 'mejora conductual en todos los tratados;',
                                          'recuperación cognitiva marcada en 5'], stroke=TEAL, size=9.2, lw=1.6)
    _box(it, x0 + 60, t0 + 288, x1 - 60, t0 + 326, ['Propuesta: TB tipo VI', 'la demencia o el envejecimiento liberarían '
                                                    'una bipolaridad latente'], fill=INFOFILL, stroke=NAVY, size=9.2, lw=1.4)
    cl, cr = (L0 + L1) / 2.0, (R0 + R1) / 2.0
    for cx in (cl, cr):
        arrow(it, cx, t0 + 56, cx, t0 + 73, color=GRAY, lw=1.2, head=6.0)
        arrow(it, cx, t0 + 118, cx, t0 + 137, color=GRAY, lw=1.2, head=6.0)
    for sx in (cl, cr):
        for tx in (cl, cr):
            arrow(it, sx, t0 + 192, tx + (sx - tx) * 0.08, t0 + 211, color=GRAY, lw=1.0, head=5.5)
    arrow(it, xm, t0 + 266, xm, t0 + 285, color=GRAY, lw=1.2, head=6.0)
    yb = para(it, x0, t0 + 346, 'Presentación más frecuente: mixta o depresiva. Fármacos útiles: lamotrigina, quetiapina, '
              'olanzapina y litio.', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def ng08(n, part):
    _sync()
    return _lamf(
        n, part, 'Demencia y espectro bipolar: la propuesta del tipo VI (2008)', TAG,
        _rel('E · P1198 (serie retrospectiva de 10 casos de inicio tardío, 2008)', 'demman', 'nasc19'),
        'En ancianos con declive cognitivo e inestabilidad afectiva, el temperamento y la familia apuntan a una bipolaridad '
        'latente que responde a eutimizantes, no a antidepresivos.',
        'Diseño y hallazgos (P1198)',
        [('Casos', '10 pacientes mayores, cinco de un centro de día hispano de California y cinco de una consulta privada '
                   'de Brasil, con síntomas afectivos o conductuales de inicio tardío y deterioro cognitivo.'),
         ('Rasgos', 'Todos tenían un temperamento premórbido hipertímico, ciclotímico o irritable; la mayoría, antecedentes '
                    'familiares de TB o de trastornos afines. Predominaban los cuadros mixtos y depresivos.'),
         ('Dos perfiles', 'En unos, una demencia con inestabilidad afectiva secundaria; en otros, la inestabilidad afectiva '
                          'precede y los síntomas cognitivos son secundarios (seudodemencia bipolar).'),
         ('Tratamiento', 'Antidepresivos e inhibidores de la colinesterasa fueron ineficaces o empeoraron la conducta; '
                         'eutimizantes y atípicos la mejoraron en todos los tratados, con recuperación cognitiva en cinco.'),
         ('Estado', 'Propuesta: serie retrospectiva sin grupo de comparación ni evaluación ciega; el tipo VI es una hipótesis '
                    'nosológica (E5).', ESTADO['Propuesta'])],
        'Flujo de la serie y propuesta nosológica (P1198)', _fig_ng,
        [dict(title='Tipo VI', pill='E · P1198', body=[
            'Los autores amplían los tipos del espectro de Akiskal y Pinto con una bipolaridad de inicio tardío que la '
            'demencia o el envejecimiento harían aflorar en personas con temperamento predispuesto.']),
         dict(title='Temperamento y familia', pill='E · P1198', body=[
            'En la serie, los diez tenían un temperamento hipertímico, ciclotímico o irritable y siete, antecedentes '
            'de TB o de trastornos afines (P1198). La evidencia es solo de casos.']),
         dict(title='Lectura', pill='I', body=[
            'La manía en las demencias está en la p. %d; el solapamiento entre TB y demencia frontotemporal, en la p. %d.'
            % (pg_new('demman'), pg_new('nasc19'))])],
        'ng08')


# ================================================================== Chang et al. 2022, resistencia a la insulina
def _fig_chan(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'WCST, errores perseverativos por grupo y resistencia a la insulina (media ± EE)')
    px0, px1, pt0, pt1 = x0 + 34, x0 + 340, t0 + 36, t0 + 262
    Y = _scale(pt1, pt0, 0, 18)
    for v in range(0, 19, 3):
        it.append(line_top(px0, Y(v), px1, Y(v), stroke=INK if v == 0 else LINE, lw=1.0 if v == 0 else 0.5))
        _rtext(it, px0 - 6, Y(v) + 3.2, str(v), 'Roboto-Regular', 8.6, GRAY)
    xa, xb = px0 + 72, px1 - 72
    ser = [('TB', RED, (9.45, 6.36, 29), (14.82, 11.56, 33)), ('Controles', NAVY, (8.71, 5.83, 34), (7.96, 5.71, 28))]
    for lab, col, a, b in ser:
        it.append(line_top(xa, Y(a[0]), xb, Y(b[0]), stroke=col, lw=1.8))
        for xx, (m, d, n), side in ((xa, a, -1), (xb, b, 1)):
            ee = d / n ** 0.5
            it.append(line_top(xx, Y(m - ee), xx, Y(m + ee), stroke=col, lw=1.6))
            for v in (m - ee, m + ee):
                it.append(line_top(xx - 4, Y(v), xx + 4, Y(v), stroke=col, lw=1.6))
            dot(it, xx, Y(m), 5.0, col)
            s = '%s (%d)' % (_f(m), n)
            if side < 0:
                _rtext(it, xx - 10, Y(m) + (-4.0 if lab == 'TB' else 10.0), s, 'Roboto-Medium', 8.8, col)
            else:
                it.append(text(xx + 10, Y(m) + 3.2, s, 'Roboto-Medium', 8.8, col))
    ctext(it, xa, pt1 + 14, 'Sin resistencia', 'Roboto-Medium', 9.0, INK)
    ctext(it, xa, pt1 + 26, 'HOMA-IR < 2,6', 'Roboto-Regular', 8.6, GRAY)
    ctext(it, xb, pt1 + 14, 'Con resistencia', 'Roboto-Medium', 9.0, INK)
    ctext(it, xb, pt1 + 26, 'HOMA-IR ≥ 2,6', 'Roboto-Regular', 8.6, GRAY)
    it.append(text(px0 + 8, pt0 - 4, 'Interacción grupo × resistencia: p 0,010', 'Roboto-Bold', 9.0, NAVY))
    ly = pt1 + 46
    dot(it, px0, ly - 3, 4.6, RED)
    it.append(text(px0 + 10, ly, 'TB (62)', 'Roboto-Regular', 9.0, INK))
    dot(it, px0 + 90, ly - 3, 4.6, NAVY)
    it.append(text(px0 + 100, ly, 'Controles (62)', 'Roboto-Regular', 9.0, INK))
    rx = x0 + 372
    it.append(rect_top(rx - 10, t0 + 22, x1, ly + 6, 4, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
    it.append(text(rx, t0 + 40, 'TB frente a controles', 'Roboto-Bold', 9.6, NAVY))
    rows = [('HOMA-IR', '3,89 frente a 2,90 (p 0,048)'), ('Resistencia (HOMA-IR ≥ 2,6)', '53,2 % frente a 45,2 % (p 0,37)'),
            ('Insulina en ayunas, µUI/ml', '16,2 frente a 12,8 (p 0,062)'),
            ('WCST, perseverativos', '12,3 frente a 8,4 (p 0,007)'), ('WCST, categorías', '2,7 frente a 3,5 (p 0,004)'),
            ('Años de estudio', '14,9 frente a 16,2 (p 0,006)'), ('IMC (emparejado)', '26,4 frente a 25,2 (p 0,20)')]
    for k, (a, b) in enumerate(rows):
        y = t0 + 64 + k * 31
        it.append(text(rx, y, a, 'Roboto-Medium', 8.8, INK))
        it.append(text(rx, y + 13, b, 'Roboto-Regular', 8.8, GRAY))
    yb = para(it, x0, ly + 26, 'EE calculado por el atlas con las DE y los tamaños de la tabla 2; la interacción es la del '
              'artículo, ajustada por años de estudio (p 0,009 si se añade el IMC). Las categorías completadas no mostraron '
              'interacción.', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def chan22(n, part):
    _sync()
    return _lamf(
        n, part, 'Resistencia a la insulina y función ejecutiva en el TB (2022)', TAG,
        _rel('E · P1199 (estudio transversal de 62 pacientes con TB eutímico y 62 controles emparejados, 2022)', 'miol23t',
             'cogbp'),
        'En el TB eutímico, la resistencia a la insulina se asocia a más errores perseverativos; en los controles, no '
        'cambia el rendimiento.',
        'Diseño y hallazgos (P1199)',
        [('Muestra', 'Tainan (Taiwán): 62 pacientes con TB eutímico (HDRS y YMRS de 8 o menos; 52 % TB I) con el mismo '
                     'tratamiento durante tres meses o más, y 62 controles emparejados por edad, sexo e IMC.'),
         ('Medidas', 'HOMA-IR con glucosa e insulina en ayunas en un único laboratorio (resistencia con 2,6 o más) y WCST '
                     'informatizado de 64 tarjetas; solo dos pacientes tenían diabetes tipo 2.'),
         ('Resultados', 'HOMA-IR más alto en el TB (3,89 frente a 2,90), con igual proporción de resistencia. Con '
                        'resistencia, el TB cometió 14,8 errores perseverativos frente a 9,5 sin ella.'),
         ('Fármacos', 'Valproato solo, 34 %; valproato con antipsicótico, 31 %; litio con antipsicótico, 19 %; '
                      'antipsicótico solo, 16 %. El artículo no compara la cognición por fármaco.'),
         ('Estado', 'Parcial: transversal, pequeño y con fármacos que alteran la insulina; no muestra que mejorar la '
                    'resistencia mejore la cognición (E4).', ESTADO['Parcial'])],
        'Interacción entre diagnóstico y resistencia a la insulina (P1199)', _fig_chan,
        [dict(title='Mecanismo', pill='E · P1199', body=[
            'Los autores invocan la carga alostática, la inflamación y la barrera hematoencefálica; la PCR se asoció al '
            'HOMA-IR en ambos grupos, sin diferir entre ellos ni interactuar con el diagnóstico.']),
         dict(title='Factor modificable', pill='I', body=[
            'La resistencia a la insulina es medible y tratable; el artículo cita la metformina, la liraglutida y la insulina '
            'intranasal como candidatas, pero un beneficio cognitivo en el TB exige ensayos.']),
         dict(title='Lectura', pill='I', body=[
            'La resistencia a la insulina y la ciclación rápida están en la p. %d; la magnitud del déficit en el TB '
            'eutímico, en la p. %d.' % (pg_new('miol23t'), pg_new('cogbp'))])],
        'chan22')


for _f2 in (rosa13, misk12, sieg22, gran17, nasc19, ng08, chan22):
    _f2.nofix = True

PLACE = [('6', 'scha25', rosa13), ('6', 'rosa13', misk12), ('6', 'misk12', sieg22), ('6', 'sieg22', gran17),
         ('6', 'gran17', nasc19), ('6', 'nasc19', ng08), ('6', 'ng08', chan22)]
