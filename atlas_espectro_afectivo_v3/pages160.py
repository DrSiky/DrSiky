"""Atlas v4.82 · rediseño de láminas del molde antiguo con OR o HR en la ficha o en las tarjetas (I): manía, depresión
mixta y atípica, temperamento y diferencial bipolar-unipolar.

Usa el mecanismo y las utilidades de pages159 y añade paneles genéricos (mancuernas de dos o tres grupos, escalas por fila,
bosques, barras apiladas, curvas). Las cifras de cada figura son las de la tabla y las barras originales; donde se indica,
se añaden las de la ficha de la propia lámina, que proceden del mismo texto completo.
"""
import math

from pages159 import (textnote, rehacer, f, head, rtext, scale, grid, mark, whisk, band, legend, dirs, note, pctrow,  # noqa: F401
                      forest_rows, ci)
from pages41 import ctext
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401


# ------------------------------------------------------------------ paneles genéricos
def P_multi(it, x0, x1, b, title, series, rows, lo, hi, ticks, suffix='', lw=150, pitch=22.0, rpad=90, log=False,
            ref=None, lsize=9.4, vsize=8.6, legx=None, legrow=False, tcol=None):
    """Varios grupos por fila sobre una escala común. series: (nombre, color, forma, lleno); rows: (etiqueta, [valores],
    texto). Devuelve la base inferior (rótulos del eje incluidos)."""
    head(it, x0, b, title)
    if len(series) > 1:
        legend(it, legx or (x1 - sum(sw(s[0], 'Roboto-Regular', 9.0) + 32 for s in series) + 10), b + (18 if legrow else 0),
               series)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi, log=log)
    top = b + (42 if legrow else 28)
    bot = top + pitch * (len(rows) - 1) + 12
    grid(it, X, ticks, top - 14, bot, ref=ref, suffix=suffix)
    for k, (lab, vals, txt) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', lsize, INK)
        vv = [v for v in vals if v is not None]
        if len(vv) > 1:
            it.append(line_top(X(min(vv)), y, X(max(vv)), y, stroke=LINE, lw=3.0))
        for (nm, col, shape, full), v in reversed(list(zip(series, vals))):
            if v is not None:
                mark(it, X(v), y, col, shape, full, r=4.8)
        if txt:
            it.append(text(a1 + 12, y + 3.3, txt, 'Roboto-Medium' if tcol else 'Roboto-Regular', vsize,
                           (tcol[k] if isinstance(tcol, list) else tcol) if tcol else GRAY))
    return bot + 14


def P_own(it, x0, x1, b, title, series, rows, lw=150, pitch=24.0, rpad=20, lsize=9.4, legx=None, leg=True):
    """Cada fila con su propia escala. rows: (etiqueta, [valores], [textos], lo, hi)."""
    head(it, x0, b, title)
    if leg and len(series) > 1:
        legend(it, legx or (x1 - sum(sw(s[0], 'Roboto-Regular', 9.0) + 32 for s in series) + 10), b, series)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    top = b + 30
    for k, (lab, vals, txts, lo, hi) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', lsize, INK)
        band(it, a0, a1, y, h=8.0)
        X = scale(a0 + 30, a1 - 30, lo, hi)
        vv = [v for v in vals if v is not None]
        it.append(line_top(X(min(vv)), y, X(max(vv)), y, stroke=LINE, lw=3.0))
        order = sorted(range(len(vals)), key=lambda i: vals[i] if vals[i] is not None else 0)
        for i in range(len(vals)):
            if vals[i] is None:
                continue
            nm, col, shape, full = series[i]
            mark(it, X(vals[i]), y, col, shape, full, r=4.8)
        # rótulos: el menor a la izquierda, el mayor a la derecha, el central encima
        for j, i in enumerate(order):
            if vals[i] is None:
                continue
            col = series[i][1]
            s = txts[i]
            if j == 0:
                rtext(it, X(vals[i]) - 9, y + 3.3, s, 'Roboto-Medium', 8.8, col)
            elif j == len(order) - 1:
                it.append(text(X(vals[i]) + 9, y + 3.3, s, 'Roboto-Medium', 8.8, col))
            else:
                ctext(it, X(vals[i]), y - 8, s, 'Roboto-Medium', 8.4, col)
    bot = top + pitch * (len(rows) - 1) + 12
    it.append(text(a0, bot + 6, 'Cada fila tiene su propia escala.', 'Roboto-Regular', 8.4, GRAY))
    return bot + 10


def P_forest(it, x0, x1, b, title, rows, lo, hi, ticks, lw=170, pitch=22.0, rpad=110, log=True, ref=1, d=None,
             lsize=9.4, sub=None):
    """rows: (etiqueta, est, l, h, color, forma, lleno, texto). d: (izquierda, derecha) para las flechas."""
    head(it, x0, b, title)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi, log=log)
    top = b + 28
    bot = top + pitch * (len(rows) - 1) + 12
    grid(it, X, ticks, top - 14, bot, ref=ref)
    for k, r in enumerate(rows):
        lab, est, l, h, col, shape, full, txt = r
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', lsize, INK)
        if l is not None:
            whisk(it, X, y, l, h, col)
        mark(it, X(est), y, col, shape, full)
        if txt:
            it.append(text(a1 + 12, y + 3.3, txt, 'Roboto-Medium', 8.8, col))
    y = bot + 14
    if d:
        span = (math.log(hi) - math.log(lo)) if log else (hi - lo)
        if log:
            lv, hv = math.exp(math.log(ref) - span * 0.18), math.exp(math.log(ref) + span * 0.18)
        else:
            lv, hv = ref - span * 0.18, ref + span * 0.18
        lv, hv = max(lv, lo), min(hv, hi)
        dirs(it, X, ref, lv, hv, bot + 28, d[0], d[1], col_lo=TEAL, col_hi=RED)
        y = bot + 44
    if sub:
        it.append(text(a0, y + 4, sub, 'Roboto-Regular', 8.6, GRAY))
        y += 10
    return y


def P_stack(it, x0, x1, b, title, segs, h=22):
    """segs: (texto, valor %, color)."""
    head(it, x0, b, title)
    by, bw, cx = b + 14, x1 - x0, x0
    below = []
    for s, v, col in segs:
        w = bw * v / 100.0
        it.append(rect_top(cx, by, cx + w, by + h, 0, fill=col, stroke=WHITE, lw=1.0))
        if w > sw(s, 'Roboto-Bold', 9.0) + 10:
            ctext(it, cx + w / 2, by + h / 2 + 3.3, s, 'Roboto-Bold', 9.0, WHITE)
        else:
            below.append((cx + w / 2, s, col))
        cx += w
    for k, (xc, s, col) in enumerate(below):
        half = sw(s, 'Roboto-Bold', 8.8) / 2
        xc = min(max(xc, x0 + half), x1 - half)
        ctext(it, xc, by + h + 13 + (k % 2) * 12, s, 'Roboto-Bold', 8.8, col)
    return by + h + (14 + 12 * min(len(below), 2) if below else 6)


def P_lolli(it, x0, x1, b, title, rows, lo, hi, ticks, suffix='', lw=170, pitch=20.0, rpad=40, ref=None, bands=None):
    """rows: (etiqueta, valor, color, texto)."""
    head(it, x0, b, title)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi)
    top = b + 28
    bot = top + pitch * (len(rows) - 1) + 12
    if bands:
        for (v0, v1, s) in bands:
            it.append(rect_top(X(v0), top - 14, X(v1), bot, 0, fill=INFOFILL if bands.index((v0, v1, s)) % 2 == 0
                               else NOTEFILL, stroke=WHITE, lw=0.3))
            ctext(it, (X(v0) + X(v1)) / 2, top - 17, s, 'Roboto-Regular', 8.2, GRAY)
    grid(it, X, ticks, top - 14, bot, ref=ref, suffix=suffix)
    for k, (lab, v, col, txt) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        it.append(line_top(X(lo if ref is None else ref), y, X(v), y, stroke=col, lw=2.2))
        mark(it, X(v), y, col, 'o', True, r=5.0)
        it.append(text(X(v) + 9, y + 3.3, txt, 'Roboto-Medium', 9.0, col))
    return bot + 14


S2 = lambda a, b, ca=PURPLE, cb=GRAY: [(a, ca, 'o', True), (b, cb, 'o', False)]  # noqa: E731


# ================================================================== umhist
def _fig_umhist(it, x0, t0, x1, t1, cap, ext):
    rows = [('Occidentales, todos (1.525)', [19.3], '19,3 %'), ('Occidentales, retrospectivos (1.086)', [23.1], '23,1 %'),
            ('Occidentales, tres prospectivos (439)', [11.0], '11,0 %'), ('No occidentales, todos (2.048)', [36.8], '36,8 %'),
            ('Estable a 10 años, Xu y Chen (24)', [75.0], '75,0 %'), ('Estable con ≥ 4 manías, Yazici (34)', [88.2], '88,2 %')]
    head(it, x0, t0 + 2, 'Manía unipolar entre los bipolares de series clínicas, % (tablas 1–3; pacientes entre paréntesis)')
    lx, a0, a1 = x0 + 214, x0 + 226, x1 - 60
    X = scale(a0, a1, 0, 100)
    top, pitch = t0 + 30, 21.0
    bot = top + pitch * 5 + 12
    grid(it, X, [0, 25, 50, 75, 100], top - 14, bot, suffix=' %')
    for k, (s, v, txt) in enumerate(rows):
        y = top + k * pitch + (8 if k >= 4 else 0)
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        pctrow(it, X, y, v[0], OCHRE if k >= 4 else (TEAL if k == 3 else NAVY), label=txt)
    b = bot + 40
    rows2 = [('Depresión mayor', 1.32, None, None, BLUE, 'o', True, '1,32'),
             ('Bipolar II', 1.60, None, None, PURPLE, 'o', True, '1,60'),
             ('Bipolar I', 1.99, None, None, PURPLE, 'o', True, '1,99'),
             ('Manía (M, Md)', 3.17, None, None, RED, 'o', True, '3,17')]
    y = P_forest(it, x0, x1, b, 'Mortalidad cardiovascular a 50 años de 403 ingresos: razón estandarizada (P990)', rows2,
                 0.5, 3.5, [0.5, 1, 1.5, 2, 2.5, 3, 3.5], lw=214, rpad=60, log=False, ref=1, pitch=20.0)
    return note(it, x0, y + 10, ext[0]['note'], x1)


rehacer('umhist', _fig_umhist, 'Frecuencia, estabilidad y mortalidad de la manía unipolar (P990)')


# ================================================================== umclin
def _fig_umclin(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Unipolar', 'Bipolar', RED, GRAY)
    rows = [('Intentos de suicidio', [7.1, 33.6], '7,1 y 33,6 %'), ('Algún episodio psicótico', [64.3, 38.8], '64,3 y 38,8 %'),
            ('Algún ingreso', [83.3, 50.2], '83,3 y 50,2 %'), ('Solo eutimizante', [30.9, 14.4], '30,9 y 14,4 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'India: manía unipolar (42) frente a bipolar (672), % (P992)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=160, rpad=96)
    rows2 = [('Manías por año de enfermedad', [0.40, 0.21], ['0,40', '0,21'], 0.1, 0.5),
             ('Duración del episodio, meses', [1.74, 2.95], ['1,74', '2,95'], 1.0, 3.5)]
    y = P_own(it, x0, x1, y + 20, 'India: frecuencia y duración de los episodios', s2, rows2, lw=160, pitch=20.0, leg=False)
    s3 = S2('UPM', 'TB', RED, GRAY)
    rows3 = [('1.er episodio psicótico', [45.9, 7.01], '45,9 y 7,01 %'), ('Actos suicidas', [4.84, 23.1], '4,84 y 23,1 %'),
             ('Antidepresivos', [2.22, 60.1], '2,22 y 60,1 %')]
    y = P_multi(it, x0, x1, y + 18, 'Italia: manía unipolar frente al resto de bipolares, % (P993)', s3, rows3, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=160, rpad=96)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('umclin', _fig_umclin, 'Manía unipolar frente a bipolar en India e Italia (P992 y P993)')


# ================================================================== psicoman
def _fig_psicoman(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Con psicosis (90)', 'Sin psicosis (49)', RED, GRAY)
    rows = [('Edad media, años', [35.3, 41.4], ['35,3', '41,4'], 30, 45),
            ('Ánimo elevado (SADS)', [4.7, 3.8], ['4,7', '3,8'], 3, 5.5),
            ('Grandiosidad (SADS)', [4.5, 2.9], ['4,5', '2,9'], 2, 5.5),
            ('Recuperación, mediana en semanas', [8.5, 7.0], ['8,5', '7,0'], 5, 10),
            ('Hasta el nuevo episodio, semanas', [80, 90], ['80', '90'], 70, 100),
            ('Intentos de suicidio en el seguimiento', [21.1, 20.4], ['21,1 %', '20,4 %'], 15, 26)]
    y = P_own(it, x0, x1, t0 + 2, 'Manía con y sin psicosis al ingreso (P1000)', s2, rows, lw=200, pitch=25.0)
    rows2 = [('NIMH, ingresos de 1978–1981', 64.7, NAVY, '64,7 %'), ('Ensayos de risperidona, 2008', 50.7, NAVY, '50,7 %'),
             ('Barcelona, ingresos de 2015–2019', 73.6, NAVY, '73,6 %'), ('Primera manía juvenil, 2007', 65.4, NAVY, '65,4 %')]
    y = P_lolli(it, x0, x1, y + 26, 'Rasgos psicóticos según la muestra de manía, % (P1000, P1001, P1004, P1005)', rows2,
                0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=200, pitch=20.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('psicoman', _fig_psicoman, 'Manía con y sin psicosis, y frecuencia de la psicosis (P1000–P1005)')


# ================================================================== prodman
def _fig_prodman(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Manía', 'Control', RED, GRAY)
    rows = [('Síntomas maníacos subumbral', [58.8, 0], '58,8 y 0 %'), ('Antidepresivos', [76.5, 38.5], '76,5 y 38,5 %'),
            ('Depresión mayor', [76.5, 54.5], '76,5 y 54,5 %'), ('Cannabis', [64.7, 64.3], '64,7 y 64,3 %'),
            ('Antecedente familiar de TB', [23.5, 0], '23,5 y 0 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'Jóvenes en riesgo de psicosis que hicieron una manía, al inicio, % (P1006)', s2, rows,
                0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=180, rpad=96, pitch=20.0)
    it.append(text(x0 + 192, y + 14, 'GAF media: 55,6 en quienes hicieron la manía y 62,3 en los controles.', 'Roboto-Regular',
                   8.8, INK))
    s3 = [('Manía juvenil (P1005)', OCHRE, 'o', True), ('Esquizofrenia (Häfner)', BLUE, 'sq', True)]
    rows3 = [('Insidioso, más de un año', [51.9, 67.7], '51,9 y 67,7 %'), ('Subagudo, de uno a doce meses', [44.2, None], '44,2 %'),
             ('Agudo, menos de un mes', [3.8, 17.7], '3,8 y 17,7 %')]
    y = P_multi(it, x0, x1, y + 36, 'Forma de inicio del pródromo, %', s3, rows3, 0, 100, [0, 25, 50, 75, 100], suffix=' %',
                lw=180, rpad=96, pitch=22.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('prodman', _fig_prodman, 'Rasgos previos a la primera manía y forma de inicio (P1005 y P1006)')


# ================================================================== benbridge07
def _fig_benbridge07(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('TB II', 'TDM', PURPLE, GRAY)
    rows = [('Irritabilidad', [61.6, 34.8], 'OR 3,0'), ('Pensamientos acelerados o agolpados', [76.8, 54.7], 'OR 2,7'),
            ('Agitación psicomotora', [35.9, 17.6], 'OR 2,6'), ('Locuacidad', [24.9, 9.5], 'OR 3,1'),
            ('Tres síntomas hipomaníacos o más', [64.5, 32.1], 'OR 3,8')]
    head(it, x0, t0 + 2, 'Síntomas hipomaníacos dentro del episodio depresivo, % y OR (tabla 2)')
    legend(it, x1 - 150, t0 + 2, s2)
    lx, a0, a1 = x0 + 200, x0 + 212, x1 - 70
    X = scale(a0, a1, 0, 100)
    top, pitch = t0 + 32, 26.0
    bot = top + pitch * 4 + 12
    grid(it, X, [0, 25, 50, 75, 100], top - 16, bot, suffix=' %')
    for k, (s, (a, bb), orr) in enumerate(rows):
        y = top + k * pitch + (6 if k == 4 else 0)
        rtext(it, lx, y + 3.3, s, 'Roboto-Medium' if k == 4 else 'Roboto-Regular', 9.2, INK)
        from pages159 import dumb
        dumb(it, X, y, a, bb, PURPLE, GRAY, f(a, 1), f(bb, 1), size=8.6)
        it.append(text(a1 + 14, y + 3.3, orr, 'Roboto-Medium', 9.0, PURPLE))
    rows2 = [('Ocho o más', 1.40, BLUE, '1,40'), ('Diez o más', 2.55, BLUE, '2,55'), ('Once o más', 3.7, BLUE, '3,7'),
             ('Doce o más', 5.6, RED, '5,6')]
    y = P_lolli(it, x0, x1, bot + 34, 'Depresión mixta según el número de síntomas depresivos: cociente de probabilidad '
                'positivo (tabla 3)', rows2, 0, 6, [0, 1, 2, 3, 4, 5, 6], lw=200, pitch=20.0, rpad=70, ref=1)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('benbridge07', _fig_benbridge07, 'Hipomanía dentro de la depresión: TB II frente a TDM (P1076)')


# ================================================================== mor20
def _fig_mor20(it, x0, t0, x1, t1, cap, ext):
    rows = [('TB I frente a TDM · ciclotímico', 39.52, None, None, RED, 'sq', True, '39,52 · AUC 0,71'),
            ('TB II frente a TDM · ciclotímico', 18.32, None, None, PURPLE, 'sq', True, '18,32 · AUC 0,66'),
            ('TB I frente a TDM · ansioso', 0.09, None, None, TEAL, 'o', True, '0,09'),
            ('TB II frente a TDM · ansioso', 0.17, None, None, TEAL, 'o', True, '0,17'),
            ('TB I frente a TB II · hipertímico', 7.44, None, None, OCHRE, 'sq', True, '7,44 · AUC 0,57')]
    y = P_forest(it, x0, x1, t0 + 2, 'Modelos por pasos: OR por todo el recorrido de la escala (tablas 2 a 4)', rows, 0.05, 60,
                 [0.05, 0.1, 0.5, 1, 5, 10, 50], lw=210, rpad=120, pitch=24.0, d=('menos en el primer grupo', 'más en el primer grupo'))
    head(it, x0, y + 16, 'Sensibilidad y especificidad de cada modelo (P1084)')
    s2 = [('Sensibilidad', RED, 'o', True), ('Especificidad', NAVY, 'sq', True)]
    legend(it, x1 - 230, y + 16, s2)
    lx, a0, a1 = x0 + 210, x0 + 222, x1 - 120
    X = scale(a0, a1, 0, 1)
    top = y + 44
    bot = top + 22 * 2 + 12
    grid(it, X, [0, 0.25, 0.5, 0.75, 1], top - 14, bot, fmt=lambda t: f(t, 2))
    for k, (s, se, sp) in enumerate([('TB I y TDM', 0.17, 0.96), ('TB II y TDM', 0.32, 0.89), ('TB I y TB II', 0.16, 0.97)]):
        yy = top + 22 * k
        rtext(it, lx, yy + 3.3, s, 'Roboto-Regular', 9.2, INK)
        it.append(line_top(X(se), yy, X(sp), yy, stroke=LINE, lw=3.0))
        mark(it, X(se), yy, RED, 'o', True)
        mark(it, X(sp), yy, NAVY, 'sq', True)
        it.append(text(a1 + 12, yy + 3.3, '%s · %s' % (f(se), f(sp)), 'Roboto-Regular', 8.8, GRAY))
    return note(it, x0, bot + 26, ext[0]['note'], x1)


rehacer('mor20', _fig_mor20, 'Temperamentos que separan TB y TDM, y precisión de los modelos (P1084)')


# ================================================================== akben05
def _fig_akben05(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Atípica (259)', 'No atípica (343)', PURPLE, GRAY)
    rows = [('Diagnóstico de TB II', [71.0, 47.8], '71,0 y 47,8 %'), ('Mujeres', [73.3, 58.8], '73,3 y 58,8 %'),
            ('Estado mixto depresivo', [65.2, 38.7], '65,2 y 38,7 %'), ('Rasgos psicóticos', [3.8, 11.9], '3,8 y 11,9 %'),
            ('Antecedente familiar bipolar', [45.5, 24.1], '45,5 y 24,1 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'Depresión atípica frente a no atípica, % (tabla 2)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, rpad=96, pitch=20.0)
    it.append(text(x0 + 182, y + 14, 'Edad de inicio: 22,9 años con depresión atípica y 29,5 sin ella.', 'Roboto-Regular', 8.8,
                   INK))
    b = y + 36
    head(it, x0, b, 'Antecedente familiar bipolar según el número de síntomas atípicos, % (P972)')
    g0, g1 = x0 + 60, x1 - 40
    Xn = scale(g0, g1, 0, 6)
    Yt, Yb = b + 24, b + 112
    Yv = lambda v: Yb - (v - 10.0) / 50.0 * (Yb - Yt)  # noqa: E731
    for v in (10, 20, 30, 40, 50, 60):
        it.append(line_top(g0 - 10, Yv(v), g1 + 10, Yv(v), stroke=LINE, lw=0.5))
        rtext(it, g0 - 14, Yv(v) + 3, '%d %%' % v, 'Roboto-Regular', 8.4, GRAY)
    vals = [27.5, 21.9, 26.7, 41.0, 51.3, 41.5, 48.2]
    pts = [(Xn(k), Yv(v)) for k, v in enumerate(vals)]
    for k in range(6):
        it.append(line_top(pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], stroke=PURPLE, lw=1.8))
    for k, v in enumerate(vals):
        mark(it, pts[k][0], pts[k][1], PURPLE, 'o', True, r=4.8)
        ctext(it, pts[k][0], pts[k][1] - 9, f(v, 1), 'Roboto-Medium', 8.6, PURPLE)
        ctext(it, pts[k][0], Yb + 14, str(k), 'Roboto-Regular', 8.8, INK)
    ctext(it, (g0 + g1) / 2, Yb + 27, 'síntomas atípicos', 'Roboto-Regular', 8.4, GRAY)
    return note(it, x0, Yb + 46, ext[0]['note'], x1)


rehacer('akben05', _fig_akben05, 'Depresión atípica, TB II y carga familiar (P972)')


# ================================================================== perugi11
def _fig_perugi11(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Con TLP (46)', 'Sin TLP (61)', RED, GRAY)
    rows = [('Temperamento ciclotímico', [58.7, 27.9], '58,7 y 27,9 %'), ('Personalidad dependiente', [63.0, 34.4], '63,0 y 34,4 %'),
            ('Trastorno dismórfico corporal', [55.8, 36.1], '55,8 y 36,1 %'), ('TDM recurrente no bipolar', [8.7, 24.6], '8,7 y 24,6 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'Depresión atípica con y sin trastorno límite, % (tablas 1 y 2)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=180, rpad=96, pitch=26.0)
    rows2 = [('Temperamento ciclotímico', 2.02, None, None, RED, 'sq', True, '2,02'),
             ('Personalidad narcisista', 1.81, None, None, PURPLE, 'sq', True, '1,81'),
             ('Personalidad evitativa', 1.62, None, None, PURPLE, 'sq', True, '1,62'),
             ('Personalidad dependiente', 1.50, None, None, PURPLE, 'sq', True, '1,50')]
    y = P_forest(it, x0, x1, y + 30, 'Odds ratio de TLP en la regresión logística (tabla 4)', rows2, 0.8, 2.5,
                 [1, 1.5, 2, 2.5], lw=180, rpad=96, pitch=26.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('perugi11', _fig_perugi11, 'Rasgos del TLP en la depresión atípica (P1060)')


# ================================================================== ndpface
def _fig_ndpface(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Los nueve rasgos del subfenotipo, en tres grupos, y los no retenidos (P962)')
    groups = [('Edad de los padres', ['Edad paterna avanzada', 'Edad materna avanzada'], BLUE),
              ('Inicio temprano', ['TB antes de los 18 años', 'Ansiedad, TCA o TUS antes de los 16'], PURPLE),
              ('Infancia', ['Maltrato infantil', 'TDAH (WURS)', 'Trastornos del aprendizaje'], OCHRE)]
    w = (x1 - x0 - 20) / 3.0
    by = t0 + 16
    for k, (g, items, col) in enumerate(groups):
        bx = x0 + k * (w + 10)
        it.append(rect_top(bx, by, bx + w, by + 92, 6, fill=WHITE, stroke=col, lw=1.6))
        it.append(rect_top(bx, by, bx + w, by + 22, 6, fill=col, stroke=col, lw=1.0))
        ctext(it, bx + w / 2, by + 15, g, 'Roboto-Bold', 9.4, WHITE)
        for j, s in enumerate(items):
            mark(it, bx + 12, by + 38 + j * 17 - 3, col, 'o', True, r=3.2)
            it.append(text(bx + 22, by + 38 + j * 17, s, 'Roboto-Regular', 8.8, INK))
    yb = by + 104
    it.append(rect_top(x0, yb, x1, yb + 24, 5, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
    it.append(text(x0 + 10, yb + 16, 'No retenidos: psicosis, antecedente familiar, lateralidad, cesárea, ingreso neonatal',
                   'Roboto-Regular', 9.0, GRAY))
    s2 = [('TB I', NAVY, 'sq', True), ('TB II', PURPLE, 'o', True)]
    rows = [('Submuestra de entrenamiento', [0.40, 0.47], '0,40 y 0,47'), ('Submuestra de prueba', [0.38, 0.46], '0,38 y 0,46')]
    y = P_multi(it, x0, x1, yb + 52, 'Carga media del neurodesarrollo según el tipo de TB (0 a 1; p < 0,01)', s2, rows, 0.3,
                0.5, [0.3, 0.35, 0.4, 0.45, 0.5], lw=180, rpad=96, pitch=26.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('ndpface', _fig_ndpface, 'Rasgos del subfenotipo y carga por tipo de TB (P962)')


# ================================================================== htamood
def _fig_htamood(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Manía e hipertensión, dimensión a dimensión (P1033)')
    rows = [('Catecolaminas centrales', 'Aumentadas', 'Aumentadas', True),
            ('Privación de sueño y estrés', 'Desencadenan', 'Desencadenan', True),
            ('Edad de inicio', 'Temprana', 'Tardía', False), ('Curso', 'Episódico', 'Crónico', False),
            ('Pico estacional', 'Verano', 'Invierno', False), ('Colinomiméticos', 'Antimaníacos', 'Hipertensores', False)]
    lx = x0 + 170
    c1, c2 = x0 + 190, x0 + 400
    bw = 150
    ctext(it, c1 + bw / 2, t0 + 28, 'Manía', 'Roboto-Bold', 10.0, RED)
    ctext(it, c2 + bw / 2, t0 + 28, 'Hipertensión', 'Roboto-Bold', 10.0, BLUE)
    top, pitch = t0 + 40, 28.0
    for k, (d, a, b, same) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 14, d, 'Roboto-Medium', 9.6, INK)
        fill = INFOFILL if same else WHITE
        it.append(rect_top(c1, y, c1 + bw, y + 22, 5, fill=fill, stroke=RED, lw=1.4))
        it.append(rect_top(c2, y, c2 + bw, y + 22, 5, fill=fill, stroke=BLUE, lw=1.4))
        ctext(it, c1 + bw / 2, y + 15, a, 'Roboto-Regular', 9.4, INK)
        ctext(it, c2 + bw / 2, y + 15, b, 'Roboto-Regular', 9.4, INK)
        xm = (c1 + bw + c2) / 2
        if same:
            it.append(line_top(c1 + bw + 4, y + 8, c2 - 4, y + 8, stroke=TEAL, lw=1.6))
            it.append(line_top(c1 + bw + 4, y + 14, c2 - 4, y + 14, stroke=TEAL, lw=1.6))
            it.append(text(c2 + bw + 14, y + 15, 'igual', 'Roboto-Bold', 9.4, TEAL))
        else:
            it.append(line_top(c1 + bw + 4, y + 11, c2 - 4, y + 11, stroke=LINE, lw=1.0, dash=[3, 3]))
            ctext(it, xm, y + 7, '≠', 'Roboto-Bold', 11.0, RED)
            it.append(text(c2 + bw + 14, y + 15, 'distinto', 'Roboto-Bold', 9.4, RED))
    yb = top + pitch * 6 + 10
    yb = note(it, x0, yb, 'Fondo azul y doble línea: la dimensión coincide; fondo blanco: difiere.', x1)
    return textnote(it, x0, yb + 16, ext[0], x1)


rehacer('htamood', _fig_htamood, 'Semejanzas y diferencias entre manía e hipertensión (P1033)')


# ================================================================== benakis08
def _fig_benakis08(it, x0, t0, x1, t1, cap, ext):
    s3 = [('TDM tardío (168)', GRAY, 'o', False), ('TDM precoz (56)', BLUE, 'o', True), ('TB II (336)', PURPLE, 'sq', True)]
    rows = [('Más de cuatro episodios', [50.5, 66.0, 77.0], '50,5 · 66,0 · 77,0 %'),
            ('Depresión mixta', [33.9, 57.1, 72.3], '33,9 · 57,1 · 72,3 %'),
            ('Historia familiar bipolar', [13.6, 32.1, 44.0], '13,6 · 32,1 · 44,0 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'El TDM de inicio precoz se sitúa entre el tardío y el TB II, % (tablas 2 y 3)', s3, rows,
                0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=160, rpad=120, pitch=28.0, legx=x0 + 160, legrow=True)
    rows2 = [('Depresión mixta', 3.02, None, None, PURPLE, 'sq', True, '3,02'),
             ('Inicio antes de los 21 años', 2.96, None, None, PURPLE, 'sq', True, '2,96'),
             ('Historia familiar bipolar', 2.46, None, None, PURPLE, 'sq', True, '2,46'),
             ('Más de cuatro episodios', 2.15, None, None, PURPLE, 'sq', True, '2,15')]
    y = P_forest(it, x0, x1, y + 34, 'Odds ratio ajustada de TB II frente a TDM (tabla 1)', rows2, 0.8, 4, [1, 2, 3, 4],
                 lw=160, rpad=120, pitch=24.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('benakis08', _fig_benakis08, 'Validadores bipolares y edad de inicio del TDM (P1065)')


# ================================================================== miller16
def _fig_miller16(it, x0, t0, x1, t1, cap, ext):
    rows = [('Irritabilidad', 1.2, RED, '1,2'), ('Trastorno del lenguaje y del pensamiento', 1.1, RED, '1,1'),
            ('Habla: ritmo y cantidad', 0.9, RED, '0,9'), ('Actividad motora y energía', 0.9, RED, '0,9')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Ítems YMRS que más separan la depresión mixta de la pura: d de Cohen (fig. 4)', rows, 0,
                1.5, [0, 0.2, 0.5, 0.8, 1.0, 1.5], lw=230, pitch=24.0, rpad=40,
                bands=[(0.2, 0.5, 'pequeño'), (0.5, 0.8, 'mediano'), (0.8, 1.5, 'grande')])
    rows2 = [('YMRS de 3 a 11', 14.9, PURPLE, '14,9 %'), ('Dos ítems DSM-5', 10.8, PURPLE, '10,8 %'),
             ('Tres ítems DSM-5', 6.3, PURPLE, '6,3 %'), ('Tres ítems con IDS-C de 25 o más', 2.6, PURPLE, '2,6 %')]
    y = P_lolli(it, x0, x1, y + 30, 'Visitas con depresión mixta según la definición, de la más amplia a la más estricta (P1067)',
                rows2, 0, 16, [0, 4, 8, 12, 16], suffix=' %', lw=230, pitch=24.0, rpad=40)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('miller16', _fig_miller16, 'Lo que distingue la depresión mixta y cuánto abunda (P1067)')


# ================================================================== tundo23
def _fig_tundo23(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Ansiosa', TEAL, 'o', True), ('Mixta', RED, 'sq', True), ('Ambas', PURPLE, 'di', True)]
    rows = [('Temperamento irritable (TEMPS-M)', [0.36, 0.58, 0.44], ['0,36', '0,58', '0,44'], 0.3, 0.65),
            ('YMRS al ingreso', [0.96, 3.5, 2.8], ['0,96', '3,5', '2,8'], 0.5, 4.0),
            ('Primer episodio mixto', [4, 52, 22.8], ['4 %', '52 %', '22,8 %'], 0, 60),
            ('Respuesta a 12 semanas', [75.9, 50.0, 36.0], ['75,9 %', '50,0 %', '36,0 %'], 30, 80)]
    y = P_own(it, x0, x1, t0 + 2, 'Perfil por grupo (tablas 1 a 4)', s3, rows, lw=200, pitch=30.0)
    segs = [('Ambas 37 %', 37, PURPLE), ('Ninguna (puro) 31 %', 31, GRAY), ('Solo distrés ansioso 22 %', 22, TEAL),
            ('Solo mixta 10 %', 10, RED)]
    y = P_stack(it, x0, x1, y + 26, 'Reparto de los 241 episodios depresivos (P1068)', segs, h=26)
    return note(it, x0, y + 16, ext[0]['note'], x1)


rehacer('tundo23', _fig_tundo23, 'Depresión ansiosa, mixta o ambas: perfil y reparto (P1068)')


# ================================================================== mazz18
def _fig_mazz18(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Recurrencia alta', 'Baja', RED, GRAY)
    rows = [('Bipolaridad (RBDC)', [41.5, 16.8], 'OR 3,51'), ('TB I (RBDC)', [24.1, 6.5], 'OR 4,52'),
            ('Depresión mixta (RBDC)', [28.7, 21.0], 'OR 1,51'), ('Depresión mixta (DSM-5)', [7.9, 2.9], 'OR 2,92')]
    head(it, x0, t0 + 2, 'Especificadores con recurrencia alta y baja, % y OR (tabla 3)')
    legend(it, x1 - 210, t0 + 2, s2)
    lx, a0, a1 = x0 + 170, x0 + 182, x1 - 70
    X = scale(a0, a1, 0, 50)
    top, pitch = t0 + 32, 26.0
    bot = top + pitch * 3 + 12
    grid(it, X, [0, 10, 20, 30, 40, 50], top - 16, bot, suffix=' %')
    from pages159 import dumb
    for k, (s, (a, bb), orr) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        dumb(it, X, y, a, bb, RED, GRAY, f(a, 1), f(bb, 1), size=8.6)
        it.append(text(a1 + 14, y + 3.3, orr, 'Roboto-Medium', 9.0, RED))
    rows2 = [('Historia familiar bipolar', [16.9, 9.1], '16,9 y 9,1 %'), ('Rasgos atípicos', [8.4, 4.2], '8,4 y 4,2 %'),
             ('Intentos de suicidio', [28.2, 13.5], '28,2 y 13,5 %'),
             ('Viraje o labilidad con antidepresivos', [24.9, 6.9], '24,9 y 6,9 %'),
             ('Resistencia', [39.1, 15.2], '39,1 y 15,2 %')]
    y = P_multi(it, x0, x1, bot + 34, 'Perfil y curso con recurrencia alta y baja, % (P1069)', s2, rows2, 0, 50,
                [0, 10, 20, 30, 40, 50], suffix=' %', lw=170, rpad=96, pitch=20.0)
    it.append(text(x0 + 182, y + 14, 'Viraje o labilidad con antidepresivos: OR 4,47.', 'Roboto-Regular', 8.8, INK))
    return note(it, x0, y + 32, ext[0]['note'], x1)


rehacer('mazz18', _fig_mazz18, 'Recurrencia del TDM, bipolaridad y rasgos mixtos (P1069)')


# ================================================================== wino93
def _fig_wino93(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('TB', 'Unipolar', PURPLE, GRAY)
    rows = [('Probandos: síndrome hiperactivo', [21.3, 8.8], 'p 0,0001'), ('Familiares enfermos: síndrome', [18.9, 7.2], 'p 0,004'),
            ('Familiares: hiperactividad', [15.1, 3.8], 'p < 0,0001'), ('Familiares: inquietud', [13.2, 8.1], 'p 0,21')]
    head(it, x0, t0 + 2, 'Hiperactividad infantil referida, % (tabla 3)')
    legend(it, x1 - 170, t0 + 2, s2)
    lx, a0, a1 = x0 + 190, x0 + 202, x1 - 80
    X = scale(a0, a1, 0, 30)
    top, pitch = t0 + 32, 26.0
    bot = top + pitch * 3 + 12
    grid(it, X, [0, 5, 10, 15, 20, 25, 30], top - 16, bot, suffix=' %')
    from pages159 import dumb
    for k, (s, (a, bb), p) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        dumb(it, X, y, a, bb, PURPLE if p != 'p 0,21' else GRAY, GRAY, f(a, 1), f(bb, 1), size=8.6)
        it.append(text(a1 + 14, y + 3.3, p, 'Roboto-Medium', 9.0, PURPLE if p != 'p 0,21' else GRAY))
    rows2 = [('Mujeres', [51.9, 64.2], '51,9 y 64,2 %'), ('Antecedente familiar de TB', [21.7, 8.3], '21,7 y 8,3 %'),
             ('Llegada en 6 semanas o menos', [22.75, 5.05], '22,75 y 5,05 %')]
    y = P_multi(it, x0, x1, bot + 34, 'Sexo, familia y agudeza del inicio, % de cada grupo (tabla 1)', s2, rows2, 0, 70,
                [0, 10, 20, 30, 40, 50, 60, 70], suffix=' %', lw=190, rpad=100, pitch=24.0)
    it.append(text(x0 + 202, y + 14, 'Antecedente familiar de TB: OR 3,08.', 'Roboto-Regular', 8.8, INK))
    return note(it, x0, y + 32, ext[0]['note'], x1)


rehacer('wino93', _fig_wino93, 'Hiperactividad infantil, familia e inicio: TB frente a unipolar (P1040)')
