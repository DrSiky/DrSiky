"""Atlas v5.07 · tratamiento farmacológico: redes por dosis de 2026 y depresión bipolar resistente (P1340, P1342–P1345).

Dos láminas: en el cap. 12, tras las redes de 2022 y 2024, las tres redes por dosis de 2026 (depresión, rasgos mixtos y
manía; P1342, P1344, P1345) con la revisión de la red de 2023 (P1343); en el cap. 16, tras la definición de la CINP, la
revisión de la depresión bipolar resistente con criterio estricto de dos fracasos (P1340, 2022).

Figuras según el dato: bosque de DME y bosque de RR en escala logarítmica, con listas de brazos por dosis; cronología de
once definiciones, diagrama de flujo de la selección y mancuernas de respuesta en los ensayos. El estado lo asigna el
atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow  # noqa: F401
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
from build_v3 import wrap
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend  # noqa: F401
import math

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _sub(it, x, y, s):
    it.append(text(x, y, s, 'Roboto-Bold', 9.0, NAVY))


def _para(it, x, y, s, width, font='Roboto-Regular', size=7.6, col=INK, lead=None):
    lead = lead or size + 3.2
    for ln in wrap(s, font, size, width):
        it.append(text(x, y, ln, font, size, col))
        y += lead
    return y


# ================================================================== redes por dosis de 2026
def _fig_redes26(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Depresión bipolar con rasgos mixtos: brazos que superaron al placebo (P1344, 2027)')
    lx = x0 + 150
    # --- DME
    y = t0 + 20
    _sub(it, x0, y, 'Síntomas depresivos · DME (IC 95 %)')
    X = _scale(lx, x1 - 130, -1.2, 0.2)
    rows = [('Asenapina 15 mg', -0.54, -1.06, -0.02), ('Lumateperona 42 mg', -0.50, -0.72, -0.29),
            ('Lurasidona 60 mg', -0.43, -0.72, -0.14), ('Lurasidona 80 mg', -0.39, -0.55, -0.23)]
    y += 8
    ytop = y
    for lab, m, lo, hi in rows:
        y += 17
        it.append(text(x0 + 8, y + 3, lab, 'Roboto-Regular', 8.4, INK))
        _whisk(it, X, y, lo, hi, PURPLE, lw=1.3)
        _mark(it, X(m), y, PURPLE, True, 3.8)
        it.append(text(x1 - 122, y + 3, '%s (%s a %s)' % (_f(m), _f(lo), _f(hi)), 'Roboto-Regular', 8.0, INK))
    it.append(line_top(X(0), ytop + 4, X(0), y + 8, stroke=GRAY, lw=0.8))
    y += 12
    it.append(line_top(lx, y, x1 - 130, y, stroke=LINE, lw=0.6))
    for v in (-1.2, -0.8, -0.4, 0.0):
        ctext(it, X(v), y + 10, _f(v, 1), 'Roboto-Regular', 7.0, GRAY)
    it.append(text(lx, y + 21, 'favorece al fármaco', 'Roboto-Regular', 6.8, GRAY))
    # --- RR
    y += 36
    _sub(it, x0, y, 'Respuesta · RR (IC 95 %, escala logarítmica)')
    L = math.log
    R0 = _scale(lx, x1 - 130, L(0.8), L(5.0))

    def R(v):
        return R0(L(v))
    rows = [('Cariprazina 1,5 mg', 1.23, 1.01, 1.51), ('Cariprazina 3 mg', 1.32, 1.08, 1.60),
            ('Lurasidona 80 mg', 1.36, 1.14, 1.63), ('Olanzapina 12,5 mg', 1.63, 1.07, 2.51),
            ('Olanzapina 6 + fluoxetina 50', 2.61, 1.60, 4.39)]
    y += 8
    ytop = y
    for lab, m, lo, hi in rows:
        y += 17
        it.append(text(x0 + 8, y + 3, lab, 'Roboto-Regular', 8.4, INK))
        it.append(line_top(R(lo), y, R(hi), y, stroke=TEAL, lw=1.3))
        for v in (lo, hi):
            it.append(line_top(R(v), y - 3.5, R(v), y + 3.5, stroke=TEAL, lw=1.3))
        _mark(it, R(m), y, TEAL, True, 3.8)
        it.append(text(x1 - 122, y + 3, '%s (%s a %s)' % (_f(m), _f(lo), _f(hi)), 'Roboto-Regular', 8.0, INK))
    it.append(line_top(R(1.0), ytop + 4, R(1.0), y + 8, stroke=GRAY, lw=0.8))
    y += 12
    it.append(line_top(lx, y, x1 - 130, y, stroke=LINE, lw=0.6))
    for v in (1.0, 2.0, 4.0):
        ctext(it, R(v), y + 10, _f(v, 0), 'Roboto-Regular', 7.0, GRAY)
    y += 30
    # --- depresión y manía
    w = (x1 - x0 - 16) / 2.0
    xa, xb = x0, x0 + w + 16
    _sub(it, xa, y, 'Depresión bipolar (P1342, 2026)')
    _sub(it, xb, y, 'Manía (P1345, 2026)')
    ya = _para(it, xa, y + 13, '103 ECA y 20.941 participantes. Con bajo riesgo de sesgo superaron al placebo '
               'lamotrigina 50 y 200 mg, quetiapina XR 150 y 300 mg y lumateperona 42 mg: de −1,53 (lamotrigina 50 mg) '
               'a −0,36 (lumateperona). Ninguno, en respuesta, remisión, aceptabilidad ni viraje.', w, size=7.9)
    ya = _para(it, xa, ya + 2, 'La revisión de la red de 2023 (P1343) confirma con buena confianza a OFC, quetiapina, '
          'olanzapina, lurasidona, lumateperona, cariprazina y lamotrigina.', w, size=7.9, col=GRAY)
    yb = _para(it, xb, y + 13, '113 ECA y 20.666 participantes; 19 brazos por dosis superaron al placebo en la '
               'puntuación, ninguno en respuesta, remisión ni aceptabilidad.', w, size=7.9)
    yb = _para(it, xb, yb + 2, 'El resumen da cifras inverosímiles: risperidona 3 mg, DME −7,57; rivastigmina, −1,13 con un '
          'IC (−1,06 a −0,58) que no la contiene. Por eso no se representan.', w, size=7.9, col=RED)
    return max(ya, yb)


def redes26(n, part):
    _sync()
    return _lamf(
        n, part, 'Redes por dosis de 2026: depresión, rasgos mixtos y manía', 'EFICACIA · REDES',
        'E · P1342 (red, 2026), P1344 (red, 2027), P1345 (red, 2026) y P1343 (red y revisión, 2026) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('nma69'), pg_new('fk_dep')),
        'Tres redes de 2026 desglosan cada fármaco por dosis: la jerarquía de 2022–2024 se mantiene, y en la '
        'depresión con rasgos mixtos destacan lurasidona y lumateperona.',
        'Redes por dosis (P1342–P1345)',
        [('Método', 'Redes de ensayos aleatorizados con cada dosis como un brazo distinto y análisis por edad; '
                    'búsquedas hasta noviembre de 2025 (depresión), diciembre de 2025 (manía) y mayo de 2026 (mixtos).'),
         ('Depresión', 'Lamotrigina, quetiapina XR y lumateperona superan al placebo en la puntuación, no en la '
                       'respuesta ni en la remisión (P1342).'),
         ('Mixtos', 'En 22 estudios con 5.241 pacientes bipolares superaron al placebo lurasidona 60–80 mg, lumateperona '
                    '42 mg y asenapina 15 mg; en niños y adolescentes, la lurasidona (P1344).'),
         ('Calidad', 'En las redes de mixtos y de manía, cuanto peor la calidad metodológica, mayor el efecto '
                     '(metarregresión con el AMSTAR-Plus).'),
         ('Estado', 'Parcial (E2): confirman la jerarquía previa; las cifras por dosis dependen de pocos ensayos por '
                    'brazo.', ESTADO['Parcial'])],
        'Bosques por dosis y síntesis (P1342–P1345)', _fig_redes26,
        [dict(title='Quetiapina añadida', pill='E2 · P1344', body=[
            'En la depresión mixta, la quetiapina a 530 mg/día añadida al eutimizante tuvo más abandonos que el '
            'placebo.']),
         dict(title='Puntuación y respuesta', pill='I', body=[
            'Superar al placebo en la escala sin hacerlo en la respuesta indica efectos pequeños; la significación se '
            'pierde al dicotomizar.']),
         dict(title='Lectura', pill='I', body=[
            'Las redes de 2022 y 2024, en la p. %d; los antidepresivos, en la p. %d.'
            % (pg_new('nma69'), pg_new('adghaemi'))])],
        'redes26')


# ================================================================== Elsayed 2022: depresión bipolar resistente
def _fig_trbd22(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Once definiciones de resistencia (1996–2020) y la selección de la revisión')
    defs = [('1996', 'Sachs', 'dos antidepresivos de 6 semanas'),
            ('2003', 'Yatham', 'litio 6 semanas a ≥ 0,8 mmol/l'),
            ('2006', 'Nierenberg (STEP-BD)', '12 semanas o dos ensayos'),
            ('2006', 'Gitlin', 'criterio unipolar más eutimizantes'),
            ('2009', 'Gajwani', 'estadios I a IV'),
            ('2009', 'Pacchiarotti', 'sin remisión con litio adecuado'),
            ('2010', 'Lipsman', 'litio y lamotrigina, solos y juntos'),
            ('2012', 'Malhi', 'dos o tres de primera línea'),
            ('2012', 'Poon', 'al menos dos ensayos adecuados'),
            ('2019', 'Hidalgo-Mazzei (consenso)', 'dos ensayos, remisión 8 semanas'),
            ('2020', 'Fountoulakis (CINP)', 'sin mejoría en 10–12 semanas')]
    y = t0 + 20
    lx = x0 + 30
    step = 18.5
    it.append(line_top(lx, y + 2, lx, y + step * (len(defs) - 1) + 2, stroke=LINE, lw=1.4))
    for k, (yr, who, s) in enumerate(defs):
        yy = y + k * step
        col = RED if yr in ('2019', '2020') else BLUE
        dot(it, lx, yy + 2, 3.4, col)
        _rtext(it, lx - 8, yy + 5, yr, 'Roboto-Bold', 7.6, INK)
        it.append(text(lx + 10, yy + 5, who, 'Roboto-Bold', 7.6, col))
        it.append(text(lx + 10 + sw(who, 'Roboto-Bold', 7.6) + 6, yy + 5, s, 'Roboto-Regular', 7.2, GRAY))
    # flujo
    fx0, fx1 = x0 + 368, x1
    fl = [(['Identificados', '758 + 24'], NAVY, '362 duplicados'),
          (['Cribados', '420'], NAVY, '354 por título o resumen'),
          (['Texto completo', '66'], NAVY, '46: sin ECA, sin dos fracasos'),
          (['Incluidos', '20 = 12 ECA + 8 post hoc'], TEAL, None)]
    bw = 112
    fy = y - 4
    for k, (lines, col, exc) in enumerate(fl):
        _box(it, fx0, fy, fx0 + bw + (40 if k == 3 else 0), fy + 34, lines, _mix(col, 0.08), col, 7.6)
        if exc:
            arrow(it, fx0 + bw / 2, fy + 34, fx0 + bw / 2, fy + 52, color=GRAY, lw=1.0, head=4.5)
            arrow(it, fx0 + bw / 2, fy + 43, fx0 + bw + 10, fy + 43, color=GRAY, lw=0.8, head=4.0)
            it.append(text(fx0 + bw + 14, fy + 46, exc, 'Roboto-Regular', 6.9, GRAY))
        fy += 52
    it.append(text(fx0, fy + 2, 'Búsqueda en PubMed del 20 de junio de 2022.', 'Roboto-Regular', 6.9, GRAY))
    # mancuernas
    y = y + step * len(defs) + 16
    _sub(it, x0, y, 'Respuesta en los ensayos con al menos dos fracasos previos (%)')
    gx0, gx1 = x0 + 230, x1 - 20
    X = _scale(gx0, gx1, 0, 100)
    rows = [('Pramipexol añadido (n = 22)', 67, 20, 'placebo'),
            ('Modafinilo añadido (n = 85)', 43.9, 22.7, 'placebo'),
            ('Ketamina i.v., cruzado (n = 15)', 79, 0, 'placebo'),
            ('TEC unilateral derecha (n = 73)', 73.9, 35.0, 'fármacos'),
            ('Lamotrigina, recuperación (n = 66)', 23.8, 4.6, 'risperidona')]
    y += 8
    for lab, a, b, ctl in rows:
        y += 17
        it.append(text(x0 + 8, y + 3, lab, 'Roboto-Regular', 7.6, INK))
        it.append(line_top(X(b), y, X(a), y, stroke=_mix(GRAY, 0.5), lw=2.0))
        _mark(it, X(b), y, GRAY, False, 3.6)
        _mark(it, X(a), y, PURPLE, True, 3.8)
        it.append(text(X(max(a, b)) + 8, y + 3, '%s frente a %s (%s)' % (_f(a, 0 if a == int(a) else 1),
                                                                      _f(b, 0 if b == int(b) else 1), ctl),
                       'Roboto-Regular', 7.0, GRAY))
    y += 11
    it.append(line_top(gx0, y, gx1, y, stroke=LINE, lw=0.6))
    for v in (0, 25, 50, 75, 100):
        ctext(it, X(v), y + 10, '%d' % v, 'Roboto-Regular', 7.0, GRAY)
    _legend(it, x0 + 8, y + 10, [('tratamiento', PURPLE, 'dot'), ('comparador', GRAY, 'open')], size=7.0)
    return y + 16


def trbd22(n, part):
    _sync()
    return _lamf(
        n, part, 'Depresión bipolar resistente: ensayos con dos fracasos previos (2022)', 'RESISTENCIA · ENSAYOS',
        'E · P1340 (revisión de ECA con criterio estricto, 2022) | I · el estado lo asigna el atlas | relación con pp. '
        '%d y %d' % (pg_new('trbd69'), pg_new('ketabd')),
        'Si se exige el fracaso de dos fármacos, quedan doce ensayos pequeños: pramipexol y modafinilo a corto plazo, '
        'ketamina con datos limitados y TEC con más respuesta pero no más remisión.',
        'Ficha de la revisión (P1340, 2022)',
        [('Criterio', 'No hay definición consensuada; el elemento común de once propuestas es el fracaso de dos '
                      'tratamientos adecuados.'),
         ('Selección', 'Solo ECA y sus análisis post hoc que separan la depresión bipolar de la unipolar y exigen '
                       'dos fracasos previos.'),
         ('Fármacos', 'Pramipexol y modafinilo añadidos, con datos a corto plazo; celecoxib con escitalopram y '
                      'metformina en resistentes a la insulina, prometedores.'),
         ('Celecoxib', 'Respuesta OR 4,13 (1,03–18,48) y remisión OR 14,34 (2,59–153,17); intervalos que revelan '
                       'muestras muy pequeñas.'),
         ('Estado', 'Parcial (E3): ensayos únicos, de pocas semanas y sin réplica.', ESTADO['Parcial'])],
        'Definiciones, selección y respuesta (P1340)', _fig_trbd22,
        [dict(title='TEC', pill='E3 · P1340', body=[
            'Respuesta del 73,9 % frente al 35,0 % con fármacos (p = 0,01), pero remisión del 34,8 % frente al 30,0 % '
            '(p = 0,74).']),
         dict(title='Estimulación magnética', pill='E3 · P1340', body=[
            'Tres ensayos no superaron a la estimulación simulada; para la estimulación vagal y la cerebral profunda, '
            'solo hay estudios abiertos.']),
         dict(title='Lectura', pill='I', body=[
            'La lamotrigina comparó la recuperación, no la respuesta. Los añadidos de la CINP, en la p. %d; la '
            'ketamina, en la p. %d.' % (pg_new('trbd69'), pg_new('ketabd'))])],
        'trbd22')


PLACE = [('12', 'nma69', redes26), ('16', 'trbd69', trbd22)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True   # remisiones ya en la paginación final
