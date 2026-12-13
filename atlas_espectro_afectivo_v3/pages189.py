"""Atlas v5.10 · guías de 2022 a 2025 fuera del eje habitual (P1359–P1363).

Una lámina en el cap. 11, tras el mapa de metro de las guías: el algoritmo coreano KMAP-BP 2022 (P1359, P1360), la
guía de Veteranos y Defensa de EE. UU. de 2023 (P1361, P1362) y la guía india de 2025 (P1363).

Figura según el dato: matriz fase × guía con la primera elección de cada una y la fuerza de la recomendación cuando la
guía la gradúa; franja de método. Las casillas resumen el texto de cada guía (I).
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


# ================================================================== guías 2022–2025
def _fig_guias25(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Primera elección por fase en tres guías recientes')
    lw = 92
    cw = (x1 - x0 - lw - 12) / 3.0
    heads = [('KMAP-BP 2022 · Corea', 'P1359, P1360', BLUE), ('VA/DoD 2023 · EE. UU.', 'P1361, P1362', NAVY),
             ('India 2025', 'P1363', OCHRE)]
    y = t0 + 14
    for k, (h, src, col) in enumerate(heads):
        cx = x0 + lw + k * (cw + 6)
        it.append(rect_top(cx, y, cx + cw, y + 24, 4, fill=_mix(col, 0.85), stroke=col, lw=0.8))
        ctext(it, cx + cw / 2, y + 11, h, 'Roboto-Bold', 8.4, WHITE)
        ctext(it, cx + cw / 2, y + 20, src, 'Roboto-Regular', 6.8, WHITE)
    y += 30
    S = 'fuerte'
    rows = [
        ('Manía', [
            'Eutimizante más antipsicótico atípico (de elección en la psicótica); en monoterapia, litio, valproato, aripiprazol, olanzapina o quetiapina.',
            'Litio o quetiapina (débil); si no, olanzapina, paliperidona o risperidona. En contra (débil): brexpiprazol, topiramato o lamotrigina.',
            'Litio, divalproato, risperidona, quetiapina, aripiprazol, asenapina o cariprazina; combinación con litio o divalproato si es grave o psicótica.']),
        ('Depresión bipolar', [
            'Leve o moderada: litio, valproato, lamotrigina, aripiprazol, quetiapina u olanzapina. Grave: eutimizante más atípico, o lamotrigina añadida.',
            'Quetiapina (%s). Si no, cariprazina, lumateperona, lurasidona u olanzapina (débil). Lamotrigina añadida a litio o quetiapina (débil).' % S,
            'Olanzapina-fluoxetina, quetiapina, lurasidona o cariprazina. El litio no es de primera línea en la fase aguda; TEC si hay alto riesgo suicida.']),
        ('Mantenimiento', [
            'Eutimizante, atípico (aripiprazol, quetiapina, olanzapina) o ambos; para prevenir la depresión, también lamotrigina o dos de los tres.',
            'Contra la manía: litio o quetiapina (%s). Contra la depresión: lamotrigina (%s); litio o quetiapina (débil).' % (S, S),
            'Litio, divalproato, quetiapina o lamotrigina; en el TB II, quetiapina, litio o lamotrigina. Psicoeducación como primera línea.']),
        ('Antidepresivos', [
            'Solo añadidos y en segunda línea; preferidos bupropión, escitalopram, agomelatina y desvenlafaxina.',
            'Ni a favor ni en contra, solos o añadidos: pruebas insuficientes. Lo mismo para la ketamina y la esketamina.',
            'Añadidos si falla la primera línea, con ISRS o bupropión; la monoterapia empeora los estados mixtos.']),
    ]
    for lab, cells in rows:
        hs = []
        for k, s in enumerate(cells):
            hs.append(len(wrap(s, 'Roboto-Regular', 7.9, cw - 14)))
        h = max(hs) * 10.6 + 12
        it.append(text(x0 + 2, y + 13, lab, 'Roboto-Bold', 8.8, INK))
        for k, s in enumerate(cells):
            cx = x0 + lw + k * (cw + 6)
            strong = S in s
            col = heads[k][2]
            it.append(rect_top(cx, y, cx + cw, y + h, 4, fill=_mix(TEAL, 0.14) if strong else _mix(col, 0.05),
                               stroke=TEAL if strong else _mix(col, 0.35), lw=1.0 if strong else 0.5))
            _para(it, cx + 7, y + 13, s, cw - 14, size=7.9, lead=10.6)
        y += h + 5
    _legend(it, x0 + lw, y + 6, [('contiene una recomendación fuerte (GRADE)', TEAL, 'sq')], size=7.6)
    y += 22
    _sub(it, x0, y, 'Cómo se decide la línea')
    ms = [('KMAP-BP 2022', ['Consenso de 87 psiquiatras y 40', 'infantiles; escala RAND de 9 puntos'], BLUE),
          ('VA/DoD 2023', ['GRADE: 45 recomendaciones,', 'fuertes o débiles, a favor o en contra'], NAVY),
          ('India 2025', ['Evidencia, experiencia y consenso;', 'también disponibilidad y coste'], OCHRE)]
    for k, (ttl, body, col) in enumerate(ms):
        cx = x0 + lw + k * (cw + 6)
        _box(it, cx, y + 6, cx + cw, y + 44, [ttl] + body, _mix(col, 0.07), col, 7.8)
    return y + 46


def guias25(n, part):
    _sync()
    return _lamf(
        n, part, 'Tres guías de 2022 a 2025: Corea, Veteranos de EE. UU. e India', 'FICHAS Y GUÍAS · 2022–2025',
        'E1 · P1359–P1363 (guías y su comparación, 2022–2026) | I · casillas resumidas por el atlas | relación con pp. %d '
        'y %d' % (pg_new('guidemetro'), pg_new('guidecomp')),
        'La guía de Veteranos solo da recomendación fuerte a la quetiapina en la depresión, y al litio, la quetiapina y la '
        'lamotrigina en el mantenimiento; la coreana prefiere combinar.',
        'Tres guías fuera del eje habitual',
        [('KMAP-BP 2022', 'Quinta revisión del algoritmo coreano (2002–2022). Recomienda combinar eutimizante y atípico '
                          'más que las demás; los autores lo atribuyen a que el 70 % del panel trabaja en hospitales '
                          'universitarios, con casos resistentes (P1359, P1360).'),
         ('VA/DoD 2023', 'Sustituye a la de 2013 y gradúa con GRADE; recomendación fuerte en contra del valproato, la '
                         'carbamazepina y el topiramato en personas que pueden gestar (P1361, P1362).'),
         ('India 2025', 'Actualiza las de 2017 y 2019 con algoritmos por fase, un apartado propio del TB II y un consenso '
                        'de expertos sobre dilemas prácticos (P1363).'),
         ('Coinciden', 'Ninguna admite el antidepresivo solo; la quetiapina es de primera línea en todas las fases de '
                       'las tres.'),
         ('Estado', 'Marco (E1): cada guía es fuente normativa en su ámbito; la comparación entre ellas es del atlas.', ESTADO['Marco'])],
        'Primera elección por fase y método (P1359–P1363)', _fig_guias25,
        [dict(title='Litio en la depresión aguda', pill='E1 · P1362, P1363', body=[
            'Ni la guía de Veteranos ni la india lo ponen en primera línea en la fase aguda; ambas lo mantienen arriba en la '
            'prevención.']),
         dict(title='Aripiprazol en Corea', pill='E1 · P1360', body=[
            'Es de primera línea en la depresión en el KMAP y de tercera en CANMAT 2018 y CINP 2017, tras ensayos '
            'negativos en monoterapia.']),
         dict(title='Lectura', pill='I', body=[
            'Las siete guías clásicas, en el mapa de metro de la p. %d; NICE, CANMAT y WFSBP en 2014, en la p. %d.'
            % (pg_new('guidemetro'), pg_new('guidecomp'))])],
        'guias25')


PLACE = [('11', 'guidemetro', guias25)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True   # remisiones ya en la paginación final
