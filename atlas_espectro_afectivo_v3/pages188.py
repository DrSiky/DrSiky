"""Atlas v5.09 · litio en 2026 (P1353–P1358).

Una lámina en el cap. 14, tras «Litio: empezar pronto y vigilar el riñón»: seis revisiones sistemáticas de 2026 sobre
el riñón en la edad avanzada (P1353), la cognición por dominios (P1354), la demencia (P1355, P1356), la glucosa
(P1357) y la neuroimagen (P1358).

Figura según el dato: dos bosques (HR en escala logarítmica; d de Cohen en escala lineal) y cuatro veredictos con su
número de estudios. El estado lo asigna el atlas (I).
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


# ================================================================== litio en 2026
def _forest_row(it, x0, xl, y, lab, m, lo, hi, X, col, xv, size=8.8):
    it.append(text(x0 + 4, y + 3, lab, 'Roboto-Regular', size, INK))
    it.append(line_top(X(lo), y, X(hi), y, stroke=col, lw=1.6))
    for v in (lo, hi):
        it.append(line_top(X(v), y - 4, X(v), y + 4, stroke=col, lw=1.6))
    _mark(it, X(m), y, col, True, 4.4)
    it.append(text(xv, y + 3, '%s (%s a %s)' % (_f(m), _f(lo), _f(hi)), 'Roboto-Regular', 8.2, INK))


def _fig_lit26(it, x0, t0, x1, t1):
    # --- riñón: HR en escala logarítmica
    _head(it, x0, t0 + 2, 'Riñón en mayores de 50 años: enfermedad renal crónica, HR (P1353)')
    L = math.log
    lx, rx = x0 + 250, x1 - 130
    R0 = _scale(lx, rx, L(0.6), L(3.2))

    def R(v):
        return R0(L(v))
    rows = [('Litio frente a no litio (6 cohortes)', 1.62, 1.25, 2.11, RED),
            ('Litemia alta frente a baja (5 cohortes)', 2.07, 1.47, 2.91, RED),
            ('Litio frente a valproato', 1.39, 0.77, 2.51, GRAY)]
    y = t0 + 16
    ytop = y
    for lab, m, lo, hi, col in rows:
        y += 22
        _forest_row(it, x0, lx, y, lab, m, lo, hi, R, col, rx + 12)
    it.append(line_top(R(1.0), ytop + 8, R(1.0), y + 10, stroke=GRAY, lw=0.9))
    y += 14
    it.append(line_top(lx, y, rx, y, stroke=LINE, lw=0.6))
    for v in (0.75, 1.0, 1.5, 2.0, 3.0):
        ctext(it, R(v), y + 10, _f(v, 2 if v == 0.75 else 1).replace(',0', ''), 'Roboto-Regular', 7.4, GRAY)
    it.append(text(R(1.0) + 4, y + 21, 'más riesgo con litio', 'Roboto-Regular', 7.2, GRAY))
    _para(it, x0 + 4, y + 10, 'Solo la litemia alta tiene un intervalo de predicción entero por encima de 1.', 236,
          size=7.6, col=RED)
    # --- cognición: d de Cohen
    y += 44
    _head(it, x0, y, 'Cognición por dominios: litio frente a no litio, d de Cohen (P1354; 30 estudios, N = 4.656)')
    C = _scale(lx, rx, -0.5, 0.8)
    crows = [('Memoria de trabajo (N = 445)', 0.37, 0.17, 0.57, TEAL),
             ('Aprendizaje y memoria visual (N = 459)', 0.44, 0.13, 0.75, TEAL),
             ('Aprendizaje y memoria verbal (N = 1.511)', 0.16, 0.04, 0.29, TEAL),
             ('Velocidad de procesamiento (N = 2.247)', -0.21, -0.34, -0.08, OCHRE)]
    y += 6
    ytop = y
    for lab, m, lo, hi, col in crows:
        y += 22
        _forest_row(it, x0, lx, y, lab, m, lo, hi, C, col, rx + 12)
    it.append(line_top(C(0), ytop + 8, C(0), y + 10, stroke=GRAY, lw=0.9))
    y += 14
    it.append(line_top(lx, y, rx, y, stroke=LINE, lw=0.6))
    for v in (-0.4, 0, 0.4, 0.8):
        ctext(it, C(v), y + 10, _f(v, 1).replace('0,0', '0'), 'Roboto-Regular', 7.4, GRAY)
    it.append(text(C(0) + 4, y + 21, 'mejor con litio', 'Roboto-Regular', 7.2, GRAY))
    _rtext(it, C(0) - 4, y + 21, 'peor con litio', 'Roboto-Regular', 7.2, GRAY)
    _para(it, x0 + 4, y + 10, 'Sin diferencia: atención, razonamiento, cognición social y medidas compuestas.', 236,
          size=7.6, col=GRAY)
    # --- cuatro veredictos
    y += 42
    _head(it, x0, y, 'Otras cuatro revisiones sistemáticas de 2026')
    ev = [('Demencia · 8 ECA', ['TB: efecto neutro (4 ECA)', 'DCL y Alzheimer: menos', 'declive en 3 de 4', '(P1355)'], TEAL),
          ('Mayores · 9 estudios', ['8 de 9 sin más riesgo', 'de trastorno', 'neurocognitivo', '(P1356)'], TEAL),
          ('Glucosa · 16 estudios', ['Sin efecto constante', 'en la glucemia', 'en ayunas', '(P1357)'], BLUE),
          ('Neuroimagen · 115', ['Más volumen en hipocampo,', 'amígdala, cingulado y', 'prefrontal; certeza', 'baja o moderada (P1358)'],
           PURPLE)]
    w4 = (x1 - x0 - 30) / 4.0
    for k, (ttl, body, col) in enumerate(ev):
        bx = x0 + k * (w4 + 10)
        _box(it, bx, y + 8, bx + w4, y + 78, [ttl] + body, _mix(col, 0.08), col, 8.0)
    return y + 80


def lit26(n, part):
    _sync()
    return _lamf(
        n, part, 'Litio en 2026: riñón, cognición, demencia, glucosa y cerebro', 'LITIO · SEGURIDAD Y CEREBRO',
        'E · P1353 y P1354 (metaanálisis, 2026), P1355–P1358 (revisiones sistemáticas, 2026) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('liearly'), pg_new('lidose')),
        'En los mayores, el riesgo renal del litio crece con la litemia; en la cognición, mejora la memoria y enlentece '
        'algo el procesamiento, sin más demencia.',
        'Seis revisiones de 2026 (P1353–P1358)',
        [('Riñón', 'Seis cohortes de adultos de 50 años o más: HR 1,62 frente a no tomar litio y 2,07 con litemias altas '
                   'frente a bajas; frente al valproato, 1,39, no significativo. Ningún estudio con bajo riesgo de sesgo '
                   '(P1353).'),
         ('Cognición', 'Metaanálisis del grupo de cognición de la ISBD: mejor memoria de trabajo, visual y verbal, y '
                       'menor velocidad de procesamiento; diseño transversal, con posible confusión por indicación '
                       '(P1354).'),
         ('Demencia', 'En el TB, ocho ECA no muestran mejora ni deterioro; en el deterioro cognitivo leve y el '
                      'Alzheimer, dosis bajas durante 12 meses o más frenan el declive. Nueve estudios en mayores no '
                      'asocian el litio a más demencia (P1355, P1356).'),
         ('Metabolismo y cerebro', 'Sin efecto constante sobre la glucemia en ayunas (P1357). Mayor volumen '
                                   'frontolímbico en 115 estudios de neuroimagen (P1358).'),
         ('Estado', 'Parcial (E2): datos observacionales o transversales casi siempre; ECA pequeños en demencia.',
          ESTADO['Parcial'])],
        'Riñón y cognición en bosque; cuatro veredictos (P1353–P1358)', _fig_lit26,
        [dict(title='Litemia más baja, no retirar', pill='E2 · P1353', body=[
            'Los autores concluyen que el riesgo renal pide minimizar la litemia y vigilar el filtrado con umbrales '
            'propios de la edad, no evitar el litio.']),
         dict(title='Confusión por indicación', pill='I', body=[
            'Quien sigue con litio suele responder mejor y estar más estable: parte de la ventaja cognitiva puede '
            'deberse a la enfermedad, no al fármaco.']),
         dict(title='Lectura', pill='I', body=[
            'La suspensión con enfermedad renal ya presente, en la p. %d; las litemias por polo, en la p. %d.'
            % (pg_new('liearly'), pg_new('lidose'))])],
        'lit26')


PLACE = [('14', 'liearly', lit26)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True   # remisiones ya en la paginación final
