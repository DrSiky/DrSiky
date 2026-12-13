"""Atlas v5.08 · metabolismo en red (2024) y antipsicóticos inyectables de liberación prolongada en el trastorno
bipolar (P1346–P1352).

Dos láminas en el cap. 13: tras el metaanálisis de 2012 de cuatro antipsicóticos nuevos, la red de 2024 sobre doce
indicadores metabólicos en el TB (P1346); tras la adherencia al litio, los inyectables de liberación prolongada
(ensayos, P1347; revisiones, P1348–P1350; consenso, P1351; estudios observacionales, P1352).

Figuras según el dato: barras de SUCRA por indicador con el fármaco que encabeza cada uno; bosque de RR en escala
logarítmica por diseño, matriz de polo prevenido por fuente y recuento de ensayos por fármaco. El estado lo asigna el
atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow  # noqa: F401
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
from build_v3 import wrap
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark  # noqa: F401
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


def _para(it, x, y, s, width, font='Roboto-Regular', size=7.9, col=INK, lead=None):
    lead = lead or size + 3.2
    for ln in wrap(s, font, size, width):
        it.append(text(x, y, ln, font, size, col))
        y += lead
    return y


# ================================================================== Kong 2024: red metabólica
def _fig_metab24(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Fármaco que encabeza cada indicador: probabilidad de ser el peor (SUCRA, %)')
    rows = [('Glucemia en ayunas', 'risperidona', 90.7, OCHRE),
            ('Insulina', 'risperidona', 96.6, OCHRE),
            ('HbA1c', 'lurasidona', 82.1, OCHRE),
            ('Colesterol total', 'olanzapina', 93.3, RED),
            ('Triglicéridos', 'olanzapina', 89.6, RED),
            ('Colesterol LDL', 'olanzapina', 94.7, RED),
            ('Descenso del HDL', 'lamotrigina', 82.6, BLUE),
            ('Peso corporal', 'amisulprida', 100.0, PURPLE)]
    gx0, gx1 = x0 + 230, x1 - 60
    X = _scale(gx0, gx1, 0, 100)
    y = t0 + 18
    groups = {OCHRE: 'glucosa', RED: 'lípidos', BLUE: 'lípidos', PURPLE: 'peso'}
    for lab, drug, v, col in rows:
        y += 22
        it.append(text(x0 + 4, y + 3, lab, 'Roboto-Regular', 8.6, INK))
        it.append(text(x0 + 118, y + 3, drug, 'Roboto-Bold', 8.6, col))
        it.append(rect_top(gx0, y - 6, gx1, y + 6, 2, fill=_mix(GRAY, 0.10), stroke=_mix(GRAY, 0.25), lw=0.4))
        it.append(rect_top(gx0, y - 6, X(v), y + 6, 2, fill=_mix(col, 0.55), stroke=col, lw=0.6))
        it.append(text(gx1 + 6, y + 3, _f(v, 1).replace(',0', '') + ' %', 'Roboto-Medium', 8.2, col))
    y += 14
    for v in (0, 50, 100):
        ctext(it, X(v), y + 4, '%d' % v, 'Roboto-Regular', 7.2, GRAY)
    _legend(it, x0 + 4, y + 6, [('glucosa', OCHRE, 'sq'), ('lípidos', RED, 'sq'), ('peso', PURPLE, 'sq')], size=7.6)
    y += 26
    w = (x1 - x0 - 16) / 2.0
    _sub(it, x0, y, 'Subgrupos (P1346)')
    _sub(it, x0 + w + 16, y, 'Cómo leer un SUCRA')
    ya = _para(it, x0, y + 14, 'Quetiapina: glucosa en varones adultos con manía. Lurasidona a largo plazo: glucosa en '
               'mujeres con depresión bipolar. Menores de 18 años: divalproato sobre la glucosa y litio sobre los '
               'lípidos.', w)
    yb = _para(it, x0 + w + 16, y + 14, 'Es la probabilidad de ocupar el primer puesto de la clasificación, no el '
               'tamaño del efecto: un fármaco puede encabezar un indicador con un cambio clínicamente pequeño.', w,
               col=GRAY)
    return max(ya, yb)


def metab24(n, part):
    _sync()
    return _lamf(
        n, part, 'Metabolismo en el trastorno bipolar: red de 41 ensayos (2024)', 'SEGURIDAD · METABOLISMO',
        'E · P1346 (red de ECA, búsqueda hasta el 15-feb-2024) | I · el estado lo asigna el atlas | relación con pp. '
        '%d y %d' % (pg_new('metab4'), pg_new('lai26')),
        'Entre 41 ensayos del TB, los antipsicóticos alteran más el metabolismo que los eutimizantes: risperidona en la '
        'glucosa, olanzapina en los lípidos y amisulprida en el peso.',
        'Ficha de la red (P1346, 2024)',
        [('Búsqueda', 'Seis bases hasta el 15 de febrero de 2024: 5.421 registros y 41 publicaciones de ensayos '
                      'aleatorizados en el TB, con 11.678 participantes que completaron el ensayo.'),
         ('Medidas', 'Doce indicadores metabólicos (glucosa, insulina, HbA1c, lípidos y peso), ordenados por SUCRA.'),
         ('Eficacia', 'La mayoría de los antipsicóticos superaron al placebo en respuesta y remisión, con abandonos '
                      'similares; los eutimizantes no difirieron entre sí.'),
         ('Conclusión', 'Los antipsicóticos alteran el metabolismo más que los eutimizantes; los autores piden '
                        'individualizar la elección.'),
         ('Estado', 'Parcial (E2): ensayos cortos casi siempre; la clasificación no dice cuánto cambia cada valor.',
          ESTADO['Parcial'])],
        'Indicadores, fármaco en cabeza y subgrupos (P1346)', _fig_metab24,
        [dict(title='Lurasidona y HbA1c', pill='E2 · P1346', body=[
            'La lurasidona, con poca ganancia de peso en otros análisis, encabeza aquí la HbA1c: peso y glucosa no '
            'siempre van juntos.']),
         dict(title='Amisulprida', pill='I', body=[
            'Su SUCRA del 100 % en el peso procede de muy pocos ensayos en el TB, donde no tiene indicación '
            'autorizada.']),
         dict(title='Lectura', pill='I', body=[
            'Los cuatro antipsicóticos de 2012, en la p. %d; los inyectables y su perfil, en la p. %d.'
            % (pg_new('metab4'), pg_new('lai26'))])],
        'metab24')


# ================================================================== inyectables de liberación prolongada
def _fig_lai26(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Inyectable frente a oral: recaída u hospitalización en estudios observacionales (P1352, 2026)')
    L = math.log
    lx = x0 + 230
    R0 = _scale(lx, x1 - 120, L(0.15), L(1.5))

    def R(v):
        return R0(L(v))
    rows = [('Cohortes (k = 4)', 0.63, 0.44, 0.90, BLUE),
            ('Cohortes ajustadas por > 5 factores (k = 2)', 0.56, 0.37, 0.84, BLUE),
            ('Espejo (k = 5)', 0.46, 0.28, 0.77, PURPLE),
            ('Espejo · hospitalización psiquiátrica (k = 4)', 0.50, 0.25, 0.99, PURPLE),
            ('Espejo · hospitalización por depresión (k = 2)', 0.46, 0.24, 0.86, PURPLE),
            ('Antipsicóticos de segunda generación (k = 3)', 0.40, 0.20, 0.80, TEAL)]
    y = t0 + 14
    ytop = y
    for lab, m, lo, hi, col in rows:
        y += 19
        it.append(text(x0 + 4, y + 3, lab, 'Roboto-Regular', 8.2, INK))
        it.append(line_top(R(lo), y, R(hi), y, stroke=col, lw=1.4))
        for v in (lo, hi):
            it.append(line_top(R(v), y - 3.5, R(v), y + 3.5, stroke=col, lw=1.4))
        _mark(it, R(m), y, col, True, 4.0)
        it.append(text(x1 - 112, y + 3, '%s (%s a %s)' % (_f(m), _f(lo), _f(hi)), 'Roboto-Regular', 8.0, INK))
    it.append(line_top(R(1.0), ytop + 6, R(1.0), y + 8, stroke=GRAY, lw=0.9))
    y += 12
    it.append(line_top(lx, y, x1 - 120, y, stroke=LINE, lw=0.6))
    for v in (0.25, 0.5, 1.0):
        ctext(it, R(v), y + 10, _f(v, 2 if v == 0.25 else 1), 'Roboto-Regular', 7.2, GRAY)
    it.append(text(lx, y + 21, 'favorece al inyectable', 'Roboto-Regular', 7.0, GRAY))
    _para(it, x0 + 4, y + 10, 'Sin diferencia en cohortes ni espejos de alta calidad; GRADE bajo o muy bajo.',
          200, size=7.2, col=RED)
    # matriz de polo
    y += 44
    _sub(it, x0, y, 'Qué polo previenen, según la fuente')
    cols = [('Manía', x0 + 300), ('Depresión', x0 + 420)]
    for lab, cx in cols:
        ctext(it, cx, y, lab, 'Roboto-Bold', 8.2, INK)
    mrows = [('Risperidona inyectable frente a placebo, 6 ECA (P1347)', 'sí · RR 0,42', 'no'),
             ('Depósitos clásicos y risperidona, 15 estudios (P1348)', 'sí', 'no; pueden empeorarla'),
             ('Aripiprazol mensual, un ECA (P1348)', 'sí', 'sin más depresión'),
             ('Espejo, hospitalización (P1352)', 'n. s.', 'sí · RR 0,46')]
    for lab, a, b in mrows:
        y += 18
        it.append(text(x0 + 4, y + 3, lab, 'Roboto-Regular', 8.0, INK))
        for (clab, cx), v in zip(cols, (a, b)):
            col = TEAL if v.startswith('sí') else (OCHRE if v.startswith('sin') else GRAY)
            w = sw(v, 'Roboto-Medium', 7.8) + 14
            it.append(rect_top(cx - w / 2, y - 7, cx + w / 2, y + 7, 3, fill=_mix(col, 0.15), stroke=_mix(col, 0.6),
                               lw=0.6))
            ctext(it, cx, y + 3, v, 'Roboto-Medium', 7.8, col)
    y += 24
    _sub(it, x0, y, 'Ensayos aleatorizados por fármaco en el TB, hasta noviembre de 2018 (P1349)')
    ev = [('Risperidona', 'varios ECA', 3, TEAL), ('Aripiprazol', 'un ECA', 1, TEAL),
          ('Paliperidona', 'un observacional y una serie', 0, GRAY), ('Olanzapina pamoato', 'un caso', 0, GRAY)]
    w4 = (x1 - x0 - 30) / 4.0
    for k, (d, s, lev, col) in enumerate(ev):
        bx = x0 + k * (w4 + 10)
        _box(it, bx, y + 8, bx + w4, y + 42, [d, s], _mix(col, 0.06 + 0.05 * lev), col, 7.8)
    return y + 44


def lai26(n, part):
    _sync()
    return _lamf(
        n, part, 'Antipsicóticos inyectables de liberación prolongada en el TB (2016–2026)', 'ADHERENCIA · INYECTABLES',
        'E · P1347 (MA de ECA, 2016), P1348–P1350 (revisiones sistemáticas, 2019–2024) y P1352 (MA observacional, '
        '2026) | H · P1351 (consenso, 2025) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('adherence'), pg_new('maintain')),
        'Los inyectables previenen sobre todo la manía; frente al fármaco oral solo ganan en ciclación rápida o en '
        'estudios observacionales, cuya certeza es baja.',
        'Ensayos, revisiones y consenso (P1347–P1352)',
        [('Ensayos', 'Siete ECA con 1.016 pacientes: la risperidona inyectable superó al placebo en la recaída (RR 0,63) '
                     'y en la manía (RR 0,42), con más prolactina y peso (P1347, 2016).'),
         ('Frente a oral', 'Sin diferencia global (I² 74 %); en ciclación rápida o recaídas frecuentes, RR 0,58; no '
                           'superaron a un antipsicótico oral en monoterapia (P1347).'),
         ('Retirada', 'Al suspenderlos, las recaídas tardan más que al suspender el mismo fármaco oral; comparación '
                      'numérica, sin prueba estadística (P1350, 2024).'),
         ('Consenso', 'Se usan tarde y casi solo tras recaídas o falta de adherencia; el panel propone ofrecerlos '
                      'antes y decidirlos con el paciente (P1351, 2025).'),
         ('Estado', 'Parcial (E2): eficacia antimaníaca probada; ventaja sobre el oral, de certeza baja.',
          ESTADO['Parcial'])],
        'Bosque observacional, polo prevenido y ensayos (P1347–P1352)', _fig_lai26,
        [dict(title='Polaridad maníaca', pill='E2 · P1348', body=[
            'La revisión de 2019 los propone de primera línea en el TB I con polaridad predominante maníaca y mala '
            'adherencia.']),
         dict(title='Diseño en espejo', pill='I', body=[
            'Compara al mismo paciente antes y después del cambio: la regresión a la media y el seguimiento más '
            'estrecho inflan el efecto.']),
         dict(title='Lectura', pill='I', body=[
            'La adherencia al litio, en la p. %d; la polaridad del mantenimiento, en la p. %d.'
            % (pg_new('adherence'), pg_new('maintain'))])],
        'lai26')


PLACE = [('13', 'metab4', metab24), ('13', 'adherence', lai26)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True   # remisiones ya en la paginación final
