"""Atlas v5.11 · psicoeducación, actitudes y adherencia (P1364–P1366) y nutracéuticos en red (P1367).

Una lámina en el cap. 11, tras los ensayos de psicoeducación y TCC: la revisión sistemática de 47 estudios de
psicoeducación (P1364), el metaanálisis de la psicoeducación y la TCC grupales (P1365), la revisión de las actitudes ante
el tratamiento (P1366) y, como contraste, la red de 2026 de nutracéuticos (P1367).

Figura según el dato: bosque de OR en escala logarítmica, matriz de desenlaces por destinatario y diagrama de los
correlatos de la actitud. El estado lo asigna el atlas (I).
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


# ================================================================== psicoeducación y adherencia
def _fig_psico22(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Terapia de grupo añadida al tratamiento habitual: 11 ECA, 601 frente a 590 (P1365, 2022)')
    L = math.log
    lx, rx = x0 + 250, x1 - 130
    R0 = _scale(lx, rx, L(0.2), L(2.0))

    def R(v):
        return R0(L(v))
    y = t0 + 10
    ytop = y
    y += 22
    it.append(text(x0 + 4, y + 3, 'Psicoeducación grupal · recaídas (OR)', 'Roboto-Regular', 8.6, INK))
    it.append(line_top(R(0.28), y, R(0.62), y, stroke=TEAL, lw=1.6))
    for v in (0.28, 0.62):
        it.append(line_top(R(v), y - 4, R(v), y + 4, stroke=TEAL, lw=1.6))
    _mark(it, R(0.43), y, TEAL, True, 4.6)
    it.append(text(rx + 12, y + 3, '0,43 (0,28 a 0,62); I² 41 %', 'Roboto-Regular', 8.2, INK))
    for lab in ('Psicoeducación grupal · síntomas depresivos o maníacos', 'TCC grupal · recaídas y síntomas'):
        y += 22
        it.append(text(x0 + 4, y + 3, lab, 'Roboto-Regular', 8.6, INK))
        w = sw('sin diferencia', 'Roboto-Medium', 7.8) + 14
        it.append(rect_top(R(1.0) - w / 2, y - 7, R(1.0) + w / 2, y + 7, 3, fill=_mix(GRAY, 0.12),
                           stroke=_mix(GRAY, 0.5), lw=0.6))
        ctext(it, R(1.0), y + 3, 'sin diferencia', 'Roboto-Medium', 7.8, GRAY)
        it.append(text(rx + 12, y + 3, 'no significativo', 'Roboto-Regular', 8.2, GRAY))
    it.append(line_top(R(1.0), ytop + 12, R(1.0), ytop + 26, stroke=GRAY, lw=0.9))
    y += 14
    it.append(line_top(lx, y, rx, y, stroke=LINE, lw=0.6))
    for v in (0.25, 0.5, 1.0, 2.0):
        ctext(it, R(v), y + 10, _f(v, 2 if v == 0.25 else 1).replace(',0', ''), 'Roboto-Regular', 7.4, GRAY)
    it.append(text(lx, y + 21, 'menos recaídas con el grupo', 'Roboto-Regular', 7.2, GRAY))
    # matriz de desenlaces
    y += 34
    _head(it, x0, y, 'Psicoeducación según a quién va dirigida: 47 estudios hasta abril de 2021 (P1364)')
    cols = [('Pacientes (38)', x0 + 330), ('Familiares (9)', x0 + 460)]
    y += 16
    for lab, cx in cols:
        ctext(it, cx, y, lab, 'Roboto-Bold', 8.4, INK)
    mrows = [('Nuevos episodios', 'menos', 'menos'),
             ('Número y duración de los ingresos', 'menos', 'menos'),
             ('Adherencia a la medicación', 'mejor', 'igual'),
             ('Gravedad de la manía o la depresión', 'igual', 'igual'),
             ('Calidad de vida y funcionamiento', 'igual', 'igual')]
    for lab, a, b in mrows:
        y += 17
        it.append(text(x0 + 4, y + 3, lab, 'Roboto-Regular', 8.4, INK))
        for (clab, cx), v in zip(cols, (a, b)):
            col = GRAY if v == 'igual' else TEAL
            w = sw(v, 'Roboto-Medium', 8.0) + 18
            it.append(rect_top(cx - w / 2, y - 7, cx + w / 2, y + 7, 3, fill=_mix(col, 0.15), stroke=_mix(col, 0.6),
                               lw=0.6))
            ctext(it, cx, y + 3, v, 'Roboto-Medium', 8.0, col)
    # correlatos de la actitud
    y += 26
    _head(it, x0, y, 'Qué moldea la actitud ante el tratamiento: 163 estudios (P1366, 2019)')
    y += 10
    cors = ['Actitud de la familia', 'Alianza con el clínico', 'Apoyo social', 'Conocimiento del TB']
    bw, bh = 150, 18
    for k, c in enumerate(cors):
        by = y + k * (bh + 5)
        _box(it, x0, by, x0 + bw, by + bh, [c], _mix(BLUE, 0.08), BLUE, 8.0)
        it.append(line_top(x0 + bw, by + bh / 2, x0 + 214, y + 2 * (bh + 5) - 2.5, stroke=_mix(NAVY, 0.5), lw=0.8))
    my = y + 2 * (bh + 5) - 2.5
    _box(it, x0 + 214, my - 16, x0 + 334, my + 16, ['Actitud', 'ventajas y temores'], _mix(PURPLE, 0.10), PURPLE, 8.0)
    it.append(line_top(x0 + 334, my, x0 + 372, my, stroke=_mix(NAVY, 0.6), lw=1.2))
    _box(it, x0 + 372, my - 16, x0 + 472, my + 16, ['Adherencia', 'asociación positiva'], _mix(TEAL, 0.12), TEAL, 8.0)
    _para(it, x0 + 484, my - 12, 'Las intervenciones dirigidas a la actitud mejoraron la adherencia; datos escasos.',
          x1 - x0 - 484, size=7.6, col=GRAY)
    return y + 4 * (bh + 5)


def psico22(n, part):
    _sync()
    return _lamf(
        n, part, 'Psicoeducación, actitudes y adherencia: revisiones de 2019 a 2022', 'TRATAMIENTO · PSICOSOCIAL',
        'E · P1365 (metaanálisis de ECA, 2022), P1364 y P1366 (revisiones sistemáticas, 2019–2021) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('psytrials1'), pg_new('adherence')),
        'La psicoeducación en grupo reduce las recaídas sin mover los síntomas; la TCC en grupo no demostró efecto, y la '
        'adherencia depende sobre todo de la actitud.',
        'Tres revisiones (P1364–P1366)',
        [('Grupos', 'Once ECA de adultos con TB: la psicoeducación grupal redujo las recaídas (OR 0,43); ni ella cambió '
                    'los síntomas ni la TCC grupal ningún desenlace (P1365, búsqueda hasta marzo de 2022).'),
         ('Destinatario', 'En 47 estudios, la psicoeducación de pacientes y familiares redujo episodios e ingresos; solo '
                          'la de pacientes mejoró la adherencia (P1364, 2021).'),
         ('Actitudes', 'En 163 estudios, la actitud ante el tratamiento se asoció a la adherencia; la negación, el miedo '
                       'a los efectos y el estigma eran frecuentes, pero muchos pacientes veían el tratamiento necesario '
                       '(P1366, 2019).'),
         ('Calidad', 'Estudios heterogéneos, de calidad regular o pobre y riesgo de sesgo moderado o alto (P1366).'),
         ('Estado', 'Apoyada (E2) en las recaídas para la psicoeducación grupal; sin probar para la TCC grupal.',
          ESTADO['Apoyada'])],
        'Bosque, matriz por destinatario y correlatos (P1364–P1366)', _fig_psico22,
        [dict(title='Recaídas, no síntomas', pill='E2 · P1365', body=[
            'El efecto es preventivo: la psicoeducación no acorta el episodio en curso, sino que alarga el intervalo '
            'hasta el siguiente.']),
         dict(title='Nutracéuticos en red', pill='E2 · P1367', body=[
            'En 28 ECA y 22 tratamientos, ninguno superó al placebo en la depresión; en la manía, solo con certeza baja '
            'o muy baja (2026).']),
         dict(title='Lectura', pill='I', body=[
            'Los ensayos de 1984 a 2006, en la p. %d; la adherencia al litio, en la p. %d.'
            % (pg_new('psytrials1'), pg_new('adherence'))])],
        'psico22')


PLACE = [('11', 'psytrials1', psico22)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True   # remisiones ya en la paginación final
