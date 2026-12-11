"""Atlas v4.81 · rediseño de las láminas con odds ratio o hazard ratio (dieciocho láminas de las versiones 4.29–4.74).

Las láminas añadidas entre la v4.26 y la v4.74 seguían un molde común: ficha a la izquierda y, a la derecha, una tabla con
tres a seis barras pequeñas debajo. Este módulo conserva el título, la cabecera, el subtítulo, la ficha y las tarjetas de
cada lámina tal como las escribe su módulo de origen, y sustituye la tabla y las barras por una figura a toda la altura del
panel, elegida según el dato: gráfico de bosque para OR y HR, bosque pareado para dos modelos o dos subgrupos, mancuernas
para pares de proporciones, curvas de ajuste y escalas de edad. Las cifras de cada figura son las de la tabla y las barras
originales, que proceden del texto completo de cada artículo.

Mecanismo: `rehacer(mod, fn, fig, titulo)` envuelve la función original, intercepta `_lamina` y `_extra` mientras se
ejecuta, recoge sus argumentos y compone la página con `pages153._lamf`. El nombre de la función y su atributo `nofix` se
conservan, de modo que el orden, las remisiones y la síntesis no cambian.
"""
import functools
import math

import pages153 as _P153
from pages41 import para, ctext
from pages33 import dot, arrow
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
from build_v3 import path, rrect_ops, Y
import layout31 as L

REDO = {}          # nombre de la función -> (figura, título del panel)


# ------------------------------------------------------------------ mecanismo
def rehacer(name, fig, titulo=None):
    REDO[name] = (fig, titulo)


def _wrap(mod, fn, fig, titulo):
    @functools.wraps(fn)
    def w(n, part):
        cap, ext = {}, []

        def lam(n, part, title, rt, tag, sub, ft, ficha, tt, cols, rows, cards, where, fs=11.0):
            cap.update(dict(title=title, rt=rt, tag=tag, sub=sub, ft=ft, ficha=ficha, tt=tt, cols=cols, rows=rows,
                            cards=cards, where=where, fs=fs))
            return []

        def extra(it, top, head, rows, vmax, width, color, note, where, pitch=17.5):
            ext.append(dict(head=head, rows=rows, vmax=vmax, color=color, note=note))

        def nota(it, top, head, body, where):
            ext.append(dict(kind='note', head=head, body=list(body)))

        def texto(it, top, head, body, where):
            ext.append(dict(kind='note', head=head, body=[body]))

        subs = dict(_lamina=lam, _extra=extra, _note=nota, _texto=texto)
        old = {k: mod.__dict__.get(k) for k in subs}
        for k, v in subs.items():
            if k == '_lamina' or old[k] is not None:
                setattr(mod, k, v)
        try:
            it = fn(n, part)
        finally:
            for k in subs:
                if k == '_lamina' or old[k] is not None:
                    setattr(mod, k, old[k])
        if it:
            L.WARN.append('%s: la lámina dibujaba elementos que el rediseño no traslada' % fn.__name__)
        _P153.PG, _P153.POS = mod.PG, mod.POS
        _P153._sync()

        def figure(it, x0, t0, x1, t1):
            return fig(it, x0, t0, x1, t1, cap, ext)
        return _P153._lamf(n, part, cap['title'], cap['rt'], cap['tag'], cap['sub'], cap['ft'], cap['ficha'],
                           titulo or cap['tt'], figure, cap['cards'], cap['where'], fs=cap['fs'])
    return w


def aplicar(mods):
    """Sustituye en PLACE de cada módulo las funciones registradas en REDO. Devuelve los nombres rehechos."""
    hechos = []
    for m in mods:
        for k, (c, a, fn) in enumerate(m.PLACE):
            if fn.__name__ in REDO:
                fig, titulo = REDO[fn.__name__]
                m.PLACE[k] = (c, a, _wrap(m, fn, fig, titulo))
                hechos.append(fn.__name__)
    falta = sorted(set(REDO) - set(hechos))
    assert not falta, falta
    return hechos


# ------------------------------------------------------------------ utilidades de dibujo
def f(v, d=2):
    return ('%.*f' % (d, v)).replace('.', ',').replace('-', '−')


def head(it, x, base, s, col=NAVY):
    it.append(text(x, base, s, 'Roboto-Bold', 10.4, col))


def rtext(it, xr, base, s, font='Roboto-Regular', size=9.4, col=INK):
    it.append(text(xr - sw(s, font, size), base, s, font, size, col))


def scale(x0, x1, lo, hi, log=False):
    if log:
        a, b = math.log(lo), math.log(hi)
        return lambda v: x0 + (math.log(v) - a) / (b - a) * (x1 - x0)
    return lambda v: x0 + (v - lo) / float(hi - lo) * (x1 - x0)


def grid(it, X, ticks, top, bot, fmt=None, ref=None, size=8.8, suffix=''):
    for t in ticks:
        strong = ref is not None and abs(t - ref) < 1e-9
        it.append(line_top(X(t), top, X(t), bot, stroke=INK if strong else LINE, lw=1.1 if strong else 0.55))
        s = (fmt(t) if fmt else ('%g' % t).replace('.', ',').replace('-', '−')) + suffix
        ctext(it, X(t), bot + 12, s, 'Roboto-Regular', size, GRAY)
    if ref is not None and not any(abs(t - ref) < 1e-9 for t in ticks):
        it.append(line_top(X(ref), top, X(ref), bot, stroke=INK, lw=1.1))


def mark(it, x, y, col, shape='sq', full=True, r=4.8):
    if shape == 'sq':
        if full:
            it.append(path(rrect_ops(x - r, Y(y + r), x + r, Y(y - r), 0), fill=col, stroke=col))
        else:
            it.append(path(rrect_ops(x - r, Y(y + r), x + r, Y(y - r), 0), fill=WHITE, stroke=col, lw=1.6))
    elif shape == 'di':
        ops = [('m', x, Y(y - r - 1.5)), ('l', x + r + 1.5, Y(y)), ('l', x, Y(y + r + 1.5)), ('l', x - r - 1.5, Y(y)), ('h',)]
        it.append(path(ops, fill=col if full else WHITE, stroke=col, lw=1.4))
    else:
        if full:
            dot(it, x, y, r, col)
        else:
            dot(it, x, y, r, WHITE, stroke=col, lw=1.7)


def whisk(it, X, y, lo, hi, col, lw=1.8):
    it.append(line_top(X(lo), y, X(hi), y, stroke=col, lw=lw))
    for v in (lo, hi):
        it.append(line_top(X(v), y - 4, X(v), y + 4, stroke=col, lw=lw))


def band(it, x0, x1, y, h=9.0, fill=INFOFILL):
    it.append(rect_top(x0, y - h, x1, y + h, 0, fill=fill, stroke=fill, lw=0.3))


def legend(it, x, base, items, size=9.0):
    """items: (texto, color, forma, lleno)."""
    for s, col, shape, full in items:
        mark(it, x + 4, base - 3.2, col, shape, full, r=4.2)
        it.append(text(x + 13, base, s, 'Roboto-Regular', size, INK))
        x += sw(s, 'Roboto-Regular', size) + 32
    return x


def dirs(it, X, ref, lo_v, hi_v, y, lo_s, hi_s, col_lo=TEAL, col_hi=RED, size=8.8):
    """Flechas de dirección bajo el eje de un bosque."""
    arrow(it, X(ref) - 6, y, X(lo_v), y, color=col_lo, lw=1.1, head=5.0)
    rtext(it, X(ref) - 8, y + 13, lo_s, 'Roboto-Medium', size, col_lo)
    arrow(it, X(ref) + 6, y, X(hi_v), y, color=col_hi, lw=1.1, head=5.0)
    it.append(text(X(ref) + 8, y + 13, hi_s, 'Roboto-Medium', size, col_hi))


def note(it, x0, base, s, x1, size=9.0, col=GRAY):
    return para(it, x0, base, s, x1 - x0, size=size, lead=size + 3.2, color=col)


def textnote(it, x0, base, e, x1, size=9.2):
    """Texto de contexto capturado de `_note` (título y párrafos)."""
    head(it, x0, base, e['head'])
    y = base + 18
    for p in e['body']:
        y = para(it, x0, y, p, x1 - x0, size=size, lead=size + 3.4, color=GRAY) + 5
    return y


def pctrow(it, X, y, v, col, label=None, full=True, shape='o', vfmt=None, track=None):
    if track:
        band(it, X(track[0]), X(track[1]), y, h=7.0)
    it.append(line_top(X(0), y, X(v), y, stroke=col, lw=2.2))
    mark(it, X(v), y, col, shape, full, r=5.0)
    if label is not False:
        s = label if label else (vfmt(v) if vfmt else f(v, 1).replace(',0', '') + ' %')
        it.append(text(X(v) + 9, y + 3.3, s, 'Roboto-Medium', 9.2, col))


def dumb(it, X, y, a, b, ca, cb, la=None, lb=None, size=9.0):
    """Mancuerna: a (lleno) frente a b (hueco)."""
    it.append(line_top(X(min(a, b)), y, X(max(a, b)), y, stroke=LINE, lw=3.2))
    mark(it, X(b), y, cb, 'o', False, r=5.0)
    mark(it, X(a), y, ca, 'o', True, r=5.2)
    left_a = a < b
    if la:
        if left_a:
            rtext(it, X(a) - 9, y + 3.3, la, 'Roboto-Medium', size, ca)
        else:
            it.append(text(X(a) + 9, y + 3.3, la, 'Roboto-Medium', size, ca))
    if lb:
        if left_a:
            it.append(text(X(b) + 9, y + 3.3, lb, 'Roboto-Regular', size, cb))
        else:
            rtext(it, X(b) - 9, y + 3.3, lb, 'Roboto-Regular', size, cb)


def forest_rows(it, X, top, pitch, rows, lx, size=9.4, vx=None, vsize=9.0):
    """rows: (etiqueta, est, l, h, color, forma, lleno, texto_valor). Devuelve la base de la última fila."""
    for k, r in enumerate(rows):
        lab, est, l, h, col = r[:5]
        shape = r[5] if len(r) > 5 else 'sq'
        full = r[6] if len(r) > 6 else True
        vs = r[7] if len(r) > 7 else None
        y = top + k * pitch
        if lab:
            rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', size, INK)
        if l is not None:
            whisk(it, X, y, l, h, col)
        if est is not None:
            mark(it, X(est), y, col, shape, full)
        if vs:
            if vx is None:
                it.append(text(X(h if h is not None else est) + 9, y + 3.3, vs, 'Roboto-Medium', vsize, col))
            else:
                it.append(text(vx, y + 3.3, vs, 'Roboto-Medium', vsize, col))
    return top + (len(rows) - 1) * pitch


def ci(est, l=None, h=None, d=2):
    s = f(est, d)
    if l is not None:
        s += ' (%s–%s)' % (f(l, d), f(h, d))
    return s


# ================================================================== perich16 · clases latentes de la depresión bipolar
def _fig_perich16(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Clase ansiosa frente a clase de inicio precoz: odds ratio de cada síntoma (tabla 2)')
    rows = [('Empeoramiento vespertino', 19.3), ('Ideación suicida', 11.1), ('Ansiedad', 7.2),
            ('Enlentecimiento psicomotor', 5.9), ('Pérdida de apetito o peso', 5.5), ('Irritabilidad', 5.2)]
    lx, a0, a1 = x0 + 178, x0 + 190, x1 - 60
    X = scale(a0, a1, 1, 30, log=True)
    top, pitch = t0 + 30, 20.0
    bot = top + pitch * (len(rows) - 1) + 12
    grid(it, X, [1, 2, 5, 10, 20, 30], top - 16, bot, ref=1)
    forest_rows(it, X, top, pitch, [(s, v, None, None, PURPLE, 'sq', True, f(v, 1)) for s, v in rows], lx)
    it.append(text(a0, bot + 26, 'Escala logarítmica; estimaciones puntuales. Todas favorecen a la clase ansiosa (OR > 1).',
                   'Roboto-Regular', 8.8, GRAY))
    # curva de ajuste
    b = bot + 48
    head(it, x0, b, 'Ajuste de los modelos de una a cuatro clases (tabla 1): BIC, VLMR y entropía')
    g0, g1 = x0 + 70, x1 - 40
    cls = [('Una', 4855.6, None, None), ('Dos', 4796.6, '0,016', '0,872'), ('Tres', 4794.7, '0,033', '0,798'),
           ('Cuatro', 4822.1, '0,102', '0,829')]
    Xc = scale(g0, g1, 0, 3)
    Yt, Yb = b + 24, b + 86
    Yv = lambda v: Yb - (v - 4780.0) / (4870.0 - 4780.0) * (Yb - Yt)  # noqa: E731
    for v in (4790, 4820, 4850):
        it.append(line_top(g0 - 10, Yv(v), g1 + 10, Yv(v), stroke=LINE, lw=0.5))
        rtext(it, g0 - 14, Yv(v) + 3, '{:,}'.format(v).replace(',', '.'), 'Roboto-Regular', 8.4, GRAY)
    pts = [(Xc(k), Yv(c[1])) for k, c in enumerate(cls)]
    for k in range(3):
        it.append(line_top(pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], stroke=NAVY, lw=1.6))
    for k, (lab, bic, p, e) in enumerate(cls):
        col = RED if lab == 'Tres' else NAVY
        mark(it, pts[k][0], pts[k][1], col, 'o', True, r=5.2)
        ctext(it, pts[k][0], pts[k][1] - 9, f(bic, 1).replace('4855', '4.855').replace('4796', '4.796')
              .replace('4794', '4.794').replace('4822', '4.822'), 'Roboto-Medium', 8.8, col)
        ctext(it, pts[k][0], Yb + 16, '%s clase%s' % (lab, '' if lab == 'Una' else 's'), 'Roboto-Bold', 9.0, col)
        ctext(it, pts[k][0], Yb + 29, 'VLMR p %s · entropía %s' % (p, e) if p else 'VLMR y entropía: no aplica',
              'Roboto-Regular', 8.4, GRAY)
    yb = note(it, x0, Yb + 46, ext[0]['note'] + ' El BIC más bajo, señalado en rojo, corresponde a la solución de tres '
              'clases.', x1)
    return yb


rehacer('perich16', _fig_perich16, 'Síntomas que separan las clases y ajuste de los modelos (P1053)')


# ================================================================== perlis09 · repetición de síntomas entre episodios
def _fig_perlis09(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Odds ratio de repetir el síntoma en el segundo episodio, si estuvo en el primero')
    rows = [('Ideación suicida', 3.59, '18 y 20 %', '0,29'), ('Fuga de ideas', 3.58, '9 y 13 %', None),
            ('Distraibilidad', 2.50, '33 y 41 %', '0,24'), ('Hipersomnia', 2.25, '36 y 38 %', '0,23'),
            ('Ánimo deprimido', 2.02, '77 y 64 %', '0,18'), ('Pérdida de interés', 0.96, '89 y 83 %', '−0,01')]
    lx, a0, a1 = x0 + 128, x0 + 140, x0 + 400
    X = scale(a0, a1, 0.5, 5, log=True)
    top, pitch = t0 + 46, 30.0
    bot = top + pitch * (len(rows) - 1) + 14
    c1, c2 = x0 + 470, x0 + 560
    ctext(it, c1, top - 22, 'Prevalencia', 'Roboto-Bold', 9.0, NAVY)
    ctext(it, c1, top - 11, '1.º y 2.º episodio', 'Roboto-Regular', 8.4, GRAY)
    ctext(it, c2, top - 22, 'Kappa', 'Roboto-Bold', 9.0, NAVY)
    grid(it, X, [0.5, 1, 2, 3, 5], top - 16, bot, ref=1)
    for k, (s, v, pr, kp) in enumerate(rows):
        y = top + k * pitch
        col = GRAY if v < 1.5 else BLUE
        forest_rows(it, X, y, pitch, [(s, v, None, None, col, 'sq', True, f(v, 2))], lx)
        ctext(it, c1, y + 3.3, pr or '—', 'Roboto-Regular', 9.2, INK)
        ctext(it, c2, y + 3.3, kp or '—', 'Roboto-Regular', 9.2, INK)
    dirs(it, X, 1, 0.6, 4.4, bot + 30, 'no se repite', 'se repite', col_lo=GRAY, col_hi=BLUE)
    yb = note(it, x0, bot + 66, ext[0]['note'] + ' Kappa: concordancia entre los dos episodios, más allá del azar.', x1)
    return yb


rehacer('perlis09', _fig_perlis09, 'Síntomas que se repiten: OR, prevalencia y kappa (P1055)')


# ================================================================== subm3y · manía subumbral en NEMESIS-2
def _fig_subm3y(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Comorbilidad y curso a tres años por grupo, % (P959)')
    legend(it, x0 + 330, t0 + 2, [('Leve', BLUE, 'o', True), ('Moderada', RED, 'o', True), ('Sin síntomas', GRAY, 'o', False)])
    rows = [('Depresión o distimia', 36.6, 31.9, 6.0), ('Trastorno de ansiedad', 23.0, 22.3, 3.6),
            ('Uso de sustancias', 12.3, 26.6, 4.6), ('Ideas de suicidio', 5.2, 10.2, 1.8),
            ('Paso a TB manifiesto', 4.0, 7.9, 0.2), ('Sigue subumbral', 18.5, 30.7, None)]
    lx, a0, a1 = x0 + 140, x0 + 152, x1 - 20
    X = scale(a0, a1, 0, 40)
    top, pitch = t0 + 30, 21.0
    bot = top + pitch * (len(rows) - 1) + 12
    grid(it, X, [0, 10, 20, 30, 40], top - 14, bot, suffix=' %')
    for k, (s, a, b, c) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        vals = [v for v in (a, b, c) if v is not None]
        it.append(line_top(X(min(vals)), y, X(max(vals)), y, stroke=LINE, lw=3.0))
        if c is not None:
            mark(it, X(c), y, GRAY, 'o', False, r=4.8)
        mark(it, X(a), y, BLUE, 'o', True, r=5.0)
        mark(it, X(b), y, RED, 'o', True, r=5.0)
        hi = max(vals)
        it.append(text(X(hi) + 9, y + 3.3, '%s · %s · %s' % (f(a, 1), f(b, 1), f(c, 1) if c is not None else '—'),
                       'Roboto-Regular', 8.6, GRAY))
    b = bot + 40
    head(it, x0, b, 'Odds ratio de pasar a TB manifiesto frente a quien no tuvo síntomas (IC 95 %)')
    X2 = scale(a0, a1 - 110, 1, 400, log=True)
    top2 = b + 30
    rows2 = [('Manía subumbral leve', 29, 8.0, 108, BLUE), ('Manía subumbral moderada', 72, 18, 290, RED),
             ('Conjunto', 50, 16, 154, NAVY)]
    bot2 = top2 + 22 * 2 + 12
    grid(it, X2, [1, 10, 100, 400], top2 - 14, bot2, ref=1)
    forest_rows(it, X2, top2, 22.0, [(s, v, l, h, c, 'di' if s == 'Conjunto' else 'sq', True,
                                      'OR %d (%s–%d)' % (v, f(l, 1) if l < 10 else '%d' % l, h)) for s, v, l, h, c in rows2], lx)
    yb = note(it, x0, bot2 + 32, ext[0]['note'], x1)
    return yb


rehacer('subm3y', _fig_subm3y, 'Comorbilidad, curso y riesgo de TB manifiesto (P959)')


# ================================================================== benazzi99 · cronicidad de la depresión atípica
def _fig_benazzi99(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Episodio crónico por diagnóstico y atipicidad, % (tabla 1)')
    legend(it, x0 + 330, t0 + 2, [('Atípico', PURPLE, 'o', True), ('No atípico', GRAY, 'o', False)])
    lx, a0, a1 = x0 + 130, x0 + 150, x1 - 30
    X = scale(a0, a1, 30, 65)
    top, pitch = t0 + 36, 32.0
    bot = top + pitch + 12
    grid(it, X, [30, 40, 50, 60], top - 16, bot, suffix=' %')
    for k, (s, a, na, b, nb) in enumerate([('Unipolar', 58.6, 58, 38.0, 104), ('TB II', 39.6, 106, 45.0, 58)]):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Bold', 9.6, INK)
        dumb(it, X, y, a, b, PURPLE, GRAY, '%s %% (%d)' % (f(a, 1), na), '%s %% (%d)' % (f(b, 1).replace(',0', ''), nb))
    yb = note(it, x0, bot + 30, 'Entre paréntesis, pacientes de cada grupo. En los unipolares, el episodio crónico fue más '
              'frecuente con rasgos atípicos; en el TB II, sin ellos.', x1, col=INK)
    b = yb + 22
    head(it, x0, b, 'Atípicos (164) frente a no atípicos (162), unipolares y TB II juntos (tabla 2)')
    rows = [('Edad de inicio, años', 25.7, 32.2, 20, 36, '25,7', '32,2'),
            ('Más de tres episodios, %', 76.8, 66.2, 60, 80, '76,8', '66,2'),
            ('MADRS media', 27.5, 30.7, 25, 33, '27,5', '30,7'),
            ('Comorbilidad del eje I, %', 69.5, 58.6, 55, 75, '69,5', '58,6')]
    top2, pitch2 = b + 30, 24.0
    for k, (s, a, bb, lo, hi, sa, sb) in enumerate(rows):
        y = top2 + k * pitch2
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        Xr = scale(a0, a1, lo, hi)
        band(it, a0, a1, y, h=8.0)
        dumb(it, Xr, y, a, bb, PURPLE, GRAY, sa, sb)
    yb = top2 + pitch2 * 3 + 14
    it.append(text(a0, yb + 4, 'Cada fila tiene su propia escala, del mínimo al máximo del rango sombreado.',
                   'Roboto-Regular', 8.6, GRAY))
    yb = note(it, x0, yb + 24, ext[0]['note'], x1)
    return yb


rehacer('benazzi99', _fig_benazzi99, 'Cronicidad y rasgos de la depresión atípica (P1061)')


# ================================================================== misdx24 · bipolares que pasaban por unipolares
def _fig_misdx24(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Regresión multinomial frente al TDM: OR de cada factor (tabla 3)')
    legend(it, x0 + 360, t0 + 2, [('TB I', NAVY, 'sq', True), ('TB II', OCHRE, 'o', True), ('hueco: n. s.', GRAY, 'o', False)])
    rows = [('Pánico actual', 4.59, True, 1.78, False), ('Agorafobia sin pánico', 1.88, False, 3.28, True),
            ('Síntomas psicóticos', 2.54, False, 2.86, True), ('Intento de suicidio en la vida', 2.38, True, 1.58, False),
            ('Recurrencia', 1.90, True, 2.07, True), ('Insomnio tardío', 1.01, False, 0.60, True),
            ('Sexo femenino', 0.54, True, 0.78, False), ('Pérdida de peso', 0.36, True, 0.54, True)]
    lx, a0, a1 = x0 + 168, x0 + 180, x1 - 120
    X = scale(a0, a1, 0.25, 6, log=True)
    top, pitch = t0 + 30, 23.0
    bot = top + pitch * (len(rows) - 1) + 12
    grid(it, X, [0.25, 0.5, 1, 2, 4, 6], top - 14, bot, ref=1)
    for k, (s, v1, s1, v2, s2) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        mark(it, X(v1), y - 3.5, NAVY, 'sq', s1, r=4.4)
        mark(it, X(v2), y + 3.5, OCHRE, 'o', s2, r=4.6)
        it.append(text(x1 - 108, y + 3.3, '%s · %s' % (f(v1), f(v2)), 'Roboto-Regular', 9.0, INK))
    ctext(it, x1 - 82, top - 16, 'TB I · TB II', 'Roboto-Bold', 8.8, NAVY)
    dirs(it, X, 1, 0.33, 4.5, bot + 30, 'más en el TDM', 'más en el TB', col_lo=TEAL, col_hi=RED)
    b = bot + 66
    head(it, x0, b, 'Diagnóstico tras la MINI entre los «unipolares» (P973)')
    segs = [('TDM', 85.5, GRAY), ('TB II', 10.5, OCHRE), ('TB I', 4.0, NAVY)]
    bx, by, bw = x0, b + 14, x1 - x0
    cx = bx
    for s, v, col in segs:
        w = bw * v / 100.0
        it.append(rect_top(cx, by, cx + w, by + 22, 0, fill=col, stroke=WHITE, lw=1.0))
        lab = '%s %s %%' % (s, f(v, 1))
        if w > sw(lab, 'Roboto-Bold', 9.2) + 10:
            ctext(it, cx + w / 2, by + 15, lab, 'Roboto-Bold', 9.2, WHITE)
        else:
            ctext(it, cx + w / 2, by + 36, lab, 'Roboto-Bold', 9.0, col)
        cx += w
    yb = note(it, x0, by + 58, ext[0]['note'], x1)
    return yb


rehacer('misdx24', _fig_misdx24, 'Factores del TB oculto y diagnóstico tras la entrevista (P973)')


# ================================================================== pfen16 · depresión que precede a la hipomanía
def _fig_pfen16(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Síntomas del episodio depresivo inicial: OR ajustada de conversión a TB')
    rows = [('Peor por la mañana', 4.30, '85,4', '56,6'), ('Pérdida completa de placer', 2.53, '56,2', '31,4'),
            ('Inutilidad o culpa excesiva', 2.52, '80,1', '56,2'), ('Muerte, ideación, plan o intento', 2.31, None, None),
            ('Hipersomnia', 0.75, '27,4', '30,9'), ('Reactividad del ánimo', 0.40, '43,9', '68,6')]
    lx, a0, a1 = x0 + 178, x0 + 190, x0 + 432
    X = scale(a0, a1, 0.25, 6, log=True)
    top, pitch = t0 + 50, 30.0
    bot = top + pitch * (len(rows) - 1) + 14
    c1, c2 = x0 + 492, x0 + 560
    ctext(it, (c1 + c2) / 2, top - 30, '% con el síntoma', 'Roboto-Bold', 9.0, NAVY)
    ctext(it, c1, top - 16, 'Conversores', 'Roboto-Regular', 8.4, PURPLE)
    ctext(it, c2, top - 16, 'Unipolares', 'Roboto-Regular', 8.4, GRAY)
    grid(it, X, [0.25, 0.5, 1, 2, 4, 6], top - 18, bot, ref=1)
    for k, (s, v, a, b) in enumerate(rows):
        y = top + k * pitch
        col = PURPLE if v > 1 else TEAL
        forest_rows(it, X, y, pitch, [(s, v, None, None, col, 'sq', True, f(v))], lx)
        ctext(it, c1, y + 3.3, a or '—', 'Roboto-Medium', 9.2, PURPLE)
        ctext(it, c2, y + 3.3, b or '—', 'Roboto-Regular', 9.2, GRAY)
    dirs(it, X, 1, 0.3, 5.0, bot + 30, 'más unipolar', 'más de conversores', col_lo=TEAL, col_hi=PURPLE)
    yb = note(it, x0, bot + 68, ext[0]['note'], x1)
    return yb


rehacer('pfen16', _fig_pfen16, 'El episodio depresivo inicial de los conversores (P1079)')


# ================================================================== alm16 · curso benigno
def _fig_alm16(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Recuperación sindrómica frente a funcional tras el episodio (P1114)')
    g0, g1 = x0 + 120, x0 + 300
    Yt, Yb = t0 + 24, t0 + 142
    Yv = lambda v: Yb - v / 100.0 * (Yb - Yt)  # noqa: E731
    for v in (0, 25, 50, 75, 100):
        it.append(line_top(g0 - 12, Yv(v), g1 + 12, Yv(v), stroke=LINE if v else INK, lw=0.5 if v else 1.0))
        rtext(it, g0 - 18, Yv(v) + 3, '%d %%' % v, 'Roboto-Regular', 8.4, GRAY)
    for (s, a, b, col, la, lb) in [('Sindrómica', 50, 86, NAVY, 'cerca del 50 %', '86 %'),
                                   ('Funcional', 17, 43, OCHRE, 'cerca del 17 %', '43 %')]:
        it.append(line_top(g0, Yv(a), g1, Yv(b), stroke=col, lw=2.2))
        mark(it, g0, Yv(a), col, 'o', True, r=5.0)
        mark(it, g1, Yv(b), col, 'o', True, r=5.0)
        it.append(text(g0 + 8, Yv(a) + 14, la, 'Roboto-Medium', 8.8, col))
        it.append(text(g1 + 9, Yv(b) + 3.3, '%s · %s' % (s, lb), 'Roboto-Medium', 9.2, col))
    ctext(it, g0, Yb + 14, '12–16 semanas', 'Roboto-Regular', 8.8, INK)
    ctext(it, g1, Yb + 14, 'un año', 'Roboto-Regular', 8.8, INK)
    # FAST
    fx0 = x0 + 410
    head(it, fx0, t0 + 2, 'Deterioro funcional (FAST)')
    Yf = lambda v: Yb - v / 100.0 * (Yb - Yt)  # noqa: E731
    for k, (s, v, col) in enumerate([('Eutímicos', 60, RED), ('Controles', 13, GRAY)]):
        cx = fx0 + 40 + k * 90
        it.append(rect_top(cx - 20, Yf(v), cx + 20, Yb, 0, fill=col, stroke=col, lw=0.5))
        ctext(it, cx, Yf(v) - 6, '%d %%' % v, 'Roboto-Bold', 9.6, col)
        ctext(it, cx, Yb + 14, s, 'Roboto-Regular', 8.8, INK)
    it.append(line_top(fx0 + 6, Yb, fx0 + 170, Yb, stroke=INK, lw=1.0))
    yb = note(it, x0, Yb + 36, ext[0]['note'], x1)
    b = yb + 22
    head(it, x0, b, 'Cifras citadas en las dos revisiones')
    tiles = [('cerca del 10 %', 'TB I que nunca tiene depresión mayor', 'P1113'),
             ('1 a 6 meses', 'Duración habitual de la manía', 'P1113'),
             ('cerca del 60 %', 'TB atendidos en un momento dado', 'P1113'),
             ('menos del 40 %', 'Remisión de la depresión bipolar con litio', 'P1113'),
             ('HR 2,6', 'Riesgo de demencia', 'P1114'),
             ('más del doble', 'Muerte prematura (31 estudios)', 'P1114')]
    tw, th, gx, gy = (x1 - x0 - 2 * 10) / 3.0, 44.0, 10.0, 8.0
    for k, (v, s, src) in enumerate(tiles):
        cx = x0 + (k % 3) * (tw + gx)
        cy = b + 12 + (k // 3) * (th + gy)
        it.append(rect_top(cx, cy, cx + tw, cy + th, 5, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
        it.append(text(cx + 10, cy + 18, v, 'Roboto-Bold', 11.6, NAVY))
        rtext(it, cx + tw - 8, cy + 16, src, 'Roboto-Regular', 8.2, GRAY)
        it.append(text(cx + 10, cy + 34, s, 'Roboto-Regular', 8.8, INK))
    return b + 12 + 2 * th + gy


rehacer('alm16', _fig_alm16, 'Recuperación, función y cifras del curso (P1113 y P1114)')


# ================================================================== kalm21 · edad y polaridad de inicio
def _fig_kalm21(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Clínica según el inicio en 1.659 TB I: OR (IC 95 %) (tablas 2 y 3)')
    legend(it, x0 + 350, t0 + 2, [('Inicio más tardío', NAVY, 'sq', True), ('Inicio depresivo', OCHRE, 'o', True)])
    rows = [('Delirios', (0.71, 0.64, 0.79), (0.62, 0.49, 0.79)), ('Alucinaciones', (0.83, 0.74, 0.92), None),
            ('Ideación suicida', (0.79, 0.71, 0.88), (1.68, 1.32, 2.13)),
            ('Intento de suicidio', (0.78, 0.69, 0.88), (1.58, 1.24, 2.02)), ('Más estudios', (1.17, 1.06, 1.29), None)]
    lx, a0, a1 = x0 + 118, x0 + 130, x1 - 150
    X = scale(a0, a1, 0.4, 2.5, log=True)
    top, pitch = t0 + 32, 28.0
    bot = top + pitch * (len(rows) - 1) + 14
    grid(it, X, [0.5, 0.75, 1, 1.5, 2, 2.5], top - 16, bot, ref=1)
    for k, (s, a, b) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        whisk(it, X, y - 5, a[1], a[2], NAVY, lw=1.5)
        mark(it, X(a[0]), y - 5, NAVY, 'sq', True, r=4.2)
        txt = ci(*a)
        if b:
            whisk(it, X, y + 5, b[1], b[2], OCHRE, lw=1.5)
            mark(it, X(b[0]), y + 5, OCHRE, 'o', True, r=4.4)
            txt2 = ci(*b)
        else:
            txt2 = 'ns'
        it.append(text(x1 - 140, y - 1.5, txt, 'Roboto-Medium', 8.6, NAVY))
        it.append(text(x1 - 140, y + 9.5, txt2, 'Roboto-Medium', 8.6, OCHRE))
    it.append(text(a0, bot + 28, 'Manías por año de enfermedad: β 0,11 (más) con inicio más tardío; β −0,42 (menos) con '
                   'inicio depresivo.', 'Roboto-Regular', 8.8, INK))
    b = bot + 58
    head(it, x0, b, 'Mediana de la edad de inicio según la definición y el continente (P1115)')
    g0, g1 = x0 + 130, x1 - 30
    Xa = scale(g0, g1, 16, 32)
    y1, y2 = b + 34, b + 72
    for t in range(16, 33, 2):
        it.append(line_top(Xa(t), b + 18, Xa(t), y2 + 12, stroke=LINE, lw=0.5))
        ctext(it, Xa(t), y2 + 24, str(t), 'Roboto-Regular', 8.6, GRAY)
    rtext(it, g0 - 12, y1 + 3.3, 'Definición', 'Roboto-Bold', 9.2, NAVY)
    rtext(it, g0 - 12, y2 + 3.3, 'Continente', 'Roboto-Bold', 9.2, TEAL)
    it.append(line_top(g0, y1, g1, y1, stroke=LINE, lw=1.2))
    it.append(line_top(g0, y2, g1, y2, stroke=LINE, lw=1.2))
    for k, (s, v) in enumerate([('entrevista', 19.0), ('deterioro o ayuda', 23.0), ('primer fármaco', 30.0)]):
        mark(it, Xa(v), y1, NAVY, 'o', True, r=5.0)
        ctext(it, Xa(v), y1 - 9 - (k % 2) * 0, '%s · %s' % (s, f(v, 1).replace(',0', '')), 'Roboto-Medium', 8.6, NAVY)
    for k, (s, v) in enumerate([('Norteamérica', 18.0), ('Australia', 19.5), ('Europa', 24.0)]):
        mark(it, Xa(v), y2, TEAL, 'o', True, r=5.0)
        lab = '%s · %s' % (s, f(v, 1).replace(',0', ''))
        if k == 0:
            rtext(it, Xa(v) + 2, y2 - 9, lab, 'Roboto-Medium', 8.6, TEAL)
        elif k == 1:
            it.append(text(Xa(v) - 2, y2 - 9, lab, 'Roboto-Medium', 8.6, TEAL))
        else:
            ctext(it, Xa(v), y2 - 9, lab, 'Roboto-Medium', 8.6, TEAL)
    yb = note(it, x0, y2 + 46, ext[0]['note'], x1)
    return yb


rehacer('kalm21', _fig_kalm21, 'Inicio tardío o depresivo: clínica y edad de inicio (P1115)')


# ================================================================== bartoli24 · polaridad predominante
def _fig_bartoli24(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Correlatos de cada polaridad predominante: OR (IC 95 %), k y calidad (P1098)')
    rows = [('Primer episodio maníaco', 13.54, 5.83, 31.46, RED, 8, 'moderada'),
            ('TB I', 4.82, 2.27, 10.24, RED, 12, 'moderada'),
            ('Sexo masculino', 1.39, 1.10, 1.76, RED, 19, 'alta'),
            ('Primer episodio depresivo', 12.09, 6.38, 22.90, BLUE, 9, 'moderada'),
            ('Intentos de suicidio', 2.09, 1.49, 2.93, BLUE, 10, 'alta')]
    lx, a0, a1 = x0 + 160, x0 + 172, x1 - 200
    X = scale(a0, a1, 1, 40, log=True)
    top, pitch = t0 + 44, 24.0
    ys = [top, top + pitch, top + 2 * pitch, top + 3 * pitch + 12, top + 4 * pitch + 12]
    bot = ys[-1] + 12
    grid(it, X, [1, 2, 5, 10, 20, 40], top - 26, bot, ref=1)
    it.append(text(x0, top - 18, 'Maníaca', 'Roboto-Bold', 9.4, RED))
    it.append(text(x0, ys[3] - 18, 'Depresiva', 'Roboto-Bold', 9.4, BLUE))
    ctext(it, x1 - 34, top - 18, 'k · calidad', 'Roboto-Bold', 8.8, NAVY)
    for y, (s, v, l, h, col, k, q) in zip(ys, rows):
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        whisk(it, X, y, l, h, col)
        mark(it, X(v), y, col, 'sq', True)
        it.append(text(X(h) + 8, y + 3.3, ci(v, l, h), 'Roboto-Medium', 8.6, col))
        ctext(it, x1 - 34, y + 3.3, '%d · %s' % (k, q), 'Roboto-Regular', 8.8, INK)
    it.append(text(a0, bot + 26, 'Inicio más precoz con polaridad maníaca: −1,57 años (k 13, calidad alta).',
                   'Roboto-Regular', 8.8, INK))
    b = bot + 54
    head(it, x0, b, 'Prevalencia ponderada por región (tabla 2)')
    legend(it, x0 + 300, b, [('Maníaca', RED, 'o', True), ('Depresiva', BLUE, 'o', True)])
    X2 = scale(a0, x1 - 40, 0, 60)
    top2 = b + 30
    reg = [('Europa (k 13)', 20.1, 33.2), ('Asia (k 5)', 52.7, 20.5), ('Sudamérica (k 4)', 42.7, 23.7)]
    bot2 = top2 + 22 * 2 + 12
    grid(it, X2, [0, 20, 40, 60], top2 - 14, bot2, suffix=' %')
    for k, (s, m, d) in enumerate(reg):
        y = top2 + 22 * k
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        it.append(line_top(X2(min(m, d)), y, X2(max(m, d)), y, stroke=LINE, lw=3.0))
        mark(it, X2(m), y, RED, 'o', True, r=5.0)
        mark(it, X2(d), y, BLUE, 'o', True, r=5.0)
        it.append(text(X2(max(m, d)) + 9, y + 3.3, '%s y %s %%' % (f(m, 1), f(d, 1)), 'Roboto-Regular', 8.6, GRAY))
    yb = note(it, x0, bot2 + 30, ext[0]['note'], x1)
    return yb


rehacer('bartoli24', _fig_bartoli24, 'Correlatos y prevalencia regional de cada polaridad (P1098)')


# ================================================================== kong22 · estación del ingreso
def _fig_kong22(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Melancolía y bilirrubina directa por estación del ingreso (P1090)')
    legend(it, x0 + 380, t0 + 2, [('TB', PURPLE, 'o', True), ('Unipolar', GRAY, 'o', False)])
    rows = [('Primavera (124 / 233)', 34.7, 16.1, 2.27, 4.08), ('Verano (115 / 260)', 33.0, 16.5, 2.04, 3.80),
            ('Otoño (122 / 211)', 42.6, 15.2, 2.19, 3.81), ('Invierno (89 / 161)', 27.0, 17.4, 2.11, 3.87)]
    lx = x0 + 128
    m0, m1 = x0 + 140, x0 + 360
    b0, b1 = x0 + 400, x1 - 20
    Xm = scale(m0, m1, 0, 50)
    Xb = scale(b0, b1, 1.5, 4.5)
    top, pitch = t0 + 50, 26.0
    bot = top + pitch * 3 + 12
    ctext(it, (m0 + m1) / 2, top - 26, 'Melancolía, %', 'Roboto-Bold', 9.0, NAVY)
    ctext(it, (b0 + b1) / 2, top - 26, 'Bilirrubina directa, µmol/l', 'Roboto-Bold', 9.0, NAVY)
    grid(it, Xm, [0, 10, 20, 30, 40, 50], top - 14, bot)
    grid(it, Xb, [1.5, 2.5, 3.5, 4.5], top - 14, bot)
    for k, (s, mt, mu, bt, bu) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        dumb(it, Xm, y, mt, mu, PURPLE, GRAY, f(mt, 1), f(mu, 1), size=8.6)
        dumb(it, Xb, y, bt, bu, PURPLE, GRAY, f(bt), f(bu), size=8.6)
    it.append(text(x0, bot + 28, 'Entre paréntesis, ingresos con TB y con depresión unipolar en cada estación.',
                   'Roboto-Regular', 8.6, GRAY))
    b = bot + 56
    head(it, x0, b, 'Ingresados de 15 a 35 años en cada grupo, % (tablas 1 y 6)')
    X2 = scale(m0, x1 - 60, 0, 70)
    top2 = b + 30
    bot2 = top2 + 26 + 12
    grid(it, X2, [0, 20, 40, 60], top2 - 14, bot2, suffix=' %')
    for k, (s, a, bb, na, nb, sa, sb) in enumerate([('Toda la muestra', 56.4, 31.5, 450, 855, 56, 31),
                                                     ('Invierno', 55.1, 30.4, 89, 161, 55, 30)]):
        y = top2 + 26 * k
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        dumb(it, X2, y, a, bb, PURPLE, GRAY, 'TB %d %% (%d)' % (sa, na), 'unipolar %d %% (%d)' % (sb, nb), size=8.6)
    yb = note(it, x0, bot2 + 30, ext[0]['note'], x1)
    return yb


rehacer('kong22', _fig_kong22, 'Estación, melancolía, bilirrubina y edad (P1090)')


# ================================================================== miol23p · ciclación rápida: prevalencia y factores
def _fig_miol23p(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Prevalencia de la ciclación rápida, % (P1138)')
    lx, a0, a1 = x0 + 118, x0 + 130, x1 - 30
    X = scale(a0, a1, 0, 75)
    y1, y2 = t0 + 44, t0 + 96
    bot = y2 + 22
    grid(it, X, [0, 10, 20, 30, 40, 50, 60, 70], t0 + 16, bot, suffix=' %')
    rtext(it, lx, y1 + 3.3, 'Año previo', 'Roboto-Bold', 9.4, NAVY)
    rtext(it, lx, y2 + 3.3, 'De por vida', 'Roboto-Bold', 9.4, PURPLE)
    band(it, X(8), X(56), y1, h=9, fill=INFOFILL)
    band(it, X(12), X(71), y2, h=9, fill=NOTEFILL)
    mark(it, X(22.3), y1, NAVY, 'di', True, r=6.0)
    ctext(it, X(22.3), y1 - 13, 'agrupada 22,3 (12 estudios)', 'Roboto-Medium', 8.6, NAVY)
    mark(it, X(35.5), y2, PURPLE, 'di', True, r=6.0)
    ctext(it, X(35.5), y2 - 13, 'agrupada 35,5 (18 estudios)', 'Roboto-Medium', 8.6, PURPLE)
    singles = [('Kupka 2003', 16.3), ('Tondo 2003', 15.4), ('Tondo y Baldessarini 1998', 24.2), ('Dong 2019', 25.4)]
    for k, (s, v) in enumerate(singles):
        mark(it, X(v), y1, GRAY, 'o', False, r=3.8)
    it.append(text(a0, y1 + 24, 'Estudios citados (círculos): Tondo 2003, 15,4; Kupka 2003, 16,3; Tondo y Baldessarini 1998, '
                   '24,2; Dong 2019, 25,4.', 'Roboto-Regular', 8.4, GRAY))
    yb = note(it, x0, bot + 28, ext[0]['note'] + ' Franjas: rango de los estudios individuales.', x1)
    b = yb + 20
    head(it, x0, b, 'Factores asociados según el nivel de prueba de la meta-revisión')
    lev = [('Nivel 1', NAVY, [('Intentos de suicidio', '47,0 frente a 30,2 % (9 estudios)'),
                              ('Peor respuesta al litio', 'OR 0,30 (9 estudios, 1.442)')]),
           ('Nivel 2', BLUE, [('Maltrato infantil', 'OR 1,89 (8 estudios, 3.010)'), ('Rasgos mixtos', 'OR 2,89 (3 estudios)'),
                              ('Sexo femenino y TB II', 'r de 0,11 y 0,16 (Kupka 2003)')]),
           ('Nivel 3', GRAY, [('Antidepresivos, tiroides', 'estudios contradictorios')])]
    y = b + 22
    for nm, col, items in lev:
        h = 15.0 * len(items) + 8
        it.append(rect_top(x0, y - 11, x0 + 58, y - 11 + h, 4, fill=col, stroke=col, lw=0.5))
        ctext(it, x0 + 29, y - 11 + h / 2 + 3.2, nm, 'Roboto-Bold', 9.0, WHITE)
        for k, (s, d) in enumerate(items):
            yy = y + k * 15.0
            it.append(text(x0 + 70, yy, s, 'Roboto-Medium', 9.2, col if col != GRAY else INK))
            it.append(text(x0 + 250, yy, d, 'Roboto-Regular', 9.2, INK))
        y += h + 6
    return y - 6


rehacer('miol23p', _fig_miol23p, 'Prevalencia y factores de la ciclación rápida (P1138)')


# ================================================================== kilz99 · ciclación rápida, revisión clínica
def _fig_kilz99(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Pronóstico en el seguimiento: cifras de cada estudio, % (P1141)')
    rows = [('Coryell 1992 · 5 años, 39', 'sin ciclación tras el primer año', 64, None),
            ('Coryell 1992 · último año', 'sin síntomas', 25.6, 40.5),
            ('Maj 1994 · 5 años', 'siguen ciclando', 34.8, 2.1),
            ('Bauer 1994 · ≥ 12 meses', 'pasan a ciclos más lentos', 53.4, None),
            ('Wehr 1988 · 5 años, 51', 'remisión en mujeres', 34, 63),
            ('Dunner y Fieve · años 2–3', 'tiempo en remisión', 47, 43)]
    lx, a0, a1 = x0 + 160, x0 + 172, x1 - 20
    X = scale(a0, a1, 0, 100)
    top, pitch = t0 + 30, 25.0
    bot = top + pitch * 5 + 12
    grid(it, X, [0, 25, 50, 75, 100], top - 16, bot, suffix=' %')
    for k, (s, d, a, b) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y - 1, s, 'Roboto-Medium', 9.0, INK)
        rtext(it, lx, y + 9.5, d, 'Roboto-Regular', 8.4, GRAY)
        if b is None:
            pctrow(it, X, y, a, NAVY)
        elif s.startswith('Dunner'):
            dumb(it, X, y, a, b, NAVY, NAVY, '47', '43')
        elif b < 10:
            dumb(it, X, y, a, b, NAVY, GRAY)
            it.append(text(X(a) + 9, y + 3.3, f(a, 1) + ' % · frente a ' + f(b, 1) + ' %', 'Roboto-Medium', 9.0, NAVY))
        else:
            dumb(it, X, y, a, b, NAVY, GRAY, f(a, 1).replace(',0', '') + ' %', 'frente a ' + f(b, 1).replace(',0', '') + ' %')
    it.append(text(a0, bot + 28, 'Punto hueco: la segunda cifra que da la revisión para comparar; en Dunner y Fieve, el '
                   'segundo y el tercer año.', 'Roboto-Regular', 8.6, GRAY))
    b = bot + 50
    head(it, x0, b, 'Patrón DMI en la serie de Koukopoulos (434 pacientes), % (P1141)')
    X2 = scale(a0, a1, 0, 100)
    rows2 = [('DMI en el total', 24), ('DMI con ciclación desde el inicio', 62), ('DMI con ciclación tardía', 47),
             ('TB II entre los DMI', 78), ('TB II en el total', 52)]
    top2 = b + 24
    bot2 = top2 + 16 * 4 + 10
    grid(it, X2, [0, 25, 50, 75, 100], top2 - 12, bot2)
    for k, (s, v) in enumerate(rows2):
        y = top2 + 16 * k
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.0, INK)
        pctrow(it, X2, y, v, OCHRE if 'TB II' in s else PURPLE)
    yb = note(it, x0, bot2 + 26, ext[0]['note'], x1)
    return yb


rehacer('kilz99', _fig_kilz99, 'Pronóstico de la ciclación rápida y patrón DMI (P1141)')


# ================================================================== miol23t · suicidio y respuesta al tratamiento
def _fig_miol23t(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Recurrencias en la ciclación rápida, % de pacientes al mes (Tondo 2003, en P1138)')
    rows = [('Litio', 2.09), ('Carbamazepina', 2.87), ('Valproato', 3.63), ('Lamotrigina', 8.57), ('Placebo', 12.5)]
    lx, a0, a1 = x0 + 118, x0 + 130, x1 - 60
    X = scale(a0, a1, 0, 14)
    top, pitch = t0 + 32, 25.0
    bot = top + pitch * 4 + 12
    grid(it, X, [0, 2, 4, 6, 8, 10, 12, 14], top - 16, bot)
    for k, (s, v) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Medium' if s == 'Placebo' else 'Roboto-Regular', 9.4, INK)
        pctrow(it, X, y, v, GRAY if s == 'Placebo' else TEAL, label=f(v, 2) if v != 12.5 else '12,5')
    yb = note(it, x0, bot + 28, ext[0]['note'], x1)
    b = yb + 22
    head(it, x0, b, 'Tratamientos citados en la meta-revisión (P1138)')
    X2 = scale(a0, a1, 0, 100)
    top2 = b + 34
    bot2 = top2 + 26 + 12
    grid(it, X2, [0, 25, 50, 75, 100], top2 - 16, bot2, suffix=' %')
    for k, (s, d, a, bb, la, lb) in enumerate([
            ('Lamotrigina', 'Calabrese 2000 · estables a 6 meses', 41, 26, '41 %', 'frente a 26 %'),
            ('Litio y lamotrigina', 'Zhihan 2022 · mejoría (OR 4,26)', 82, 54, '82 %', 'frente a 54 %')]):
        y = top2 + 26 * k
        rtext(it, lx, y - 1, s, 'Roboto-Medium', 9.0, INK)
        rtext(it, lx, y + 9.5, d, 'Roboto-Regular', 7.8, GRAY)
        dumb(it, X2, y, a, bb, TEAL, GRAY, la, lb)
    y = bot2 + 30
    for s, d, r in [('Levotiroxina', 'Walshaw 2018', 'beneficio de la T4 en 32 resistentes'),
                    ('Atípicos', 'Fountoulakis 2017', 'eficaces en la manía; dudas después'),
                    ('Antidepresivos', 'Yatham 2018', 'evitarlos o limitarlos')]:
        rtext(it, lx, y, s, 'Roboto-Medium', 9.0, INK)
        it.append(text(a0, y, '%s · %s' % (d, r), 'Roboto-Regular', 9.0, INK))
        y += 15
    return y - 10


rehacer('miol23t', _fig_miol23t, 'Recurrencias por fármaco y tratamientos citados (P1138)')


# ================================================================== niit15 · predictores del viraje en STEP-BD
def _fig_niit15(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Viraje por episodio depresivo con y sin cada predictor, % (P1135)')
    legend(it, x0 + 380, t0 + 2, [('Con él', RED, 'o', True), ('Sin él', GRAY, 'o', False)])
    rows = [('Elevación del ánimo probable, 4–7 días', 12.4, 5.2), ('Elevación del ánimo definida, 4–7 días', 16.7, 5.2),
            ('Dos o más síntomas maníacos moderados', 9.8, 4.7), ('Crisis de pánico', 8.1, 5.2),
            ('Al menos uno de los tres', 8.5, 4.3), ('Los tres a la vez (OR 7,28)', 24.6, 4.3)]
    lx, a0, a1 = x0 + 222, x0 + 234, x1 - 20
    X = scale(a0, a1, 0, 30)
    top, pitch = t0 + 34, 26.0
    bot = top + pitch * 5 + 12
    grid(it, X, [0, 5, 10, 15, 20, 25, 30], top - 18, bot, suffix=' %')
    it.append(line_top(X(5.7), top - 18, X(5.7), bot, stroke=OCHRE, lw=1.2, dash=[3, 2]))
    ctext(it, X(5.7), top - 22, 'todos los episodios 5,7', 'Roboto-Medium', 8.4, OCHRE)
    for k, (s, a, b) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Medium' if 'tres a la vez' in s else 'Roboto-Regular', 9.2, INK)
        dumb(it, X, y, a, b, RED, GRAY, f(a, 1), f(b, 1))
    b = bot + 34
    head(it, x0, b, 'Referencias del mismo análisis')
    y = b + 22
    for s, v, col in [('Ninguno de los tres', 4.3, GRAY), ('Con venlafaxina en curso', 6.5, BLUE)]:
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        pctrow(it, X, y, v, col, label=f(v, 1))
        y += 22
    yb = note(it, x0, y + 14, ext[0]['note'], x1)
    return yb


rehacer('niit15', _fig_niit15, 'Viraje según los predictores presentes (P1135)')


# ================================================================== lability21 · labilidad afectiva
def _fig_lability21(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Proporción que pasó a TB o espectro bipolar; área del círculo según los seguidos (P979)')
    rows = [('Akiskal 1995, TDM', 559, 13, '70 (13 %)', 'TB II, p < 0,001'),
            ('Angst 2003, Zúrich', 591, 15, '86 (15 %)', 'Espectro, OR 3,4'),
            ('Hafeman 2017, hijos', 412, 15, '44 de 299', 'p < 0,05'),
            ('Kochman 2005, TDM juvenil', 80, 43, '35 (43 %)', 'p < 0,001'),
            ('Ratheesh 2015, mixta', 52, 8, '4 (8 %)', 'p = 0,13'),
            ('Egeland 2012, amish', 221, 4, '9 (4 %)', 'Sin prueba')]
    lx, a0, a1 = x0 + 160, x0 + 176, x0 + 410
    X = scale(a0, a1, 0, 50)
    top, pitch = t0 + 52, 36.0
    bot = top + pitch * 5 + 16
    c1, c2 = x0 + 470, x1 - 4
    ctext(it, c1, top - 30, 'Seguidos', 'Roboto-Bold', 9.0, NAVY)
    rtext(it, c2, top - 30, 'Pasan a TB · asociación', 'Roboto-Bold', 9.0, NAVY)
    grid(it, X, [0, 10, 20, 30, 40, 50], top - 22, bot, suffix=' %')
    for k, (s, n, p, conv, asoc) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        r = 2.0 + 13.0 * math.sqrt(n / 600.0)
        sig = 'p <' in asoc or 'OR' in asoc
        dot(it, X(p), y, r, PURPLE if sig else WHITE, stroke=PURPLE, lw=1.6)
        it.append(text(X(p) + r + 6, y + 3.3, '%d %%' % p, 'Roboto-Medium', 9.0, PURPLE))
        ctext(it, c1, y + 3.3, '{:,}'.format(n).replace(',', '.'), 'Roboto-Regular', 9.2, INK)
        rtext(it, c2, y - 1, conv, 'Roboto-Regular', 9.0, INK)
        rtext(it, c2, y + 10, asoc, 'Roboto-Medium', 8.6, PURPLE if sig else GRAY)
    it.append(text(a0, bot + 28, 'Círculo lleno: asociación significativa con la labilidad; hueco: no significativa o '
                   'sin prueba.', 'Roboto-Regular', 8.6, GRAY))
    yb = note(it, x0, bot + 50, ext[0]['note'], x1)
    return yb


rehacer('lability21', _fig_lability21, 'Estudios con más peso: conversión y asociación (P979)')


# ================================================================== ebl26 · Early-BipoLife
def _fig_ebl26(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Predictores basales del desenlace combinado: OR (IC 95 %), una regresión por síntoma')
    rows = [('Calidad del ánimo', 'IDS-C', 3.77, 1.58, 9.00), ('Suicidalidad', 'QIDS-SR16', 3.54, 1.77, 7.09),
            ('Cambio del apetito', 'IDS-C', 3.40, 1.64, 7.05), ('Ideas suicidas', 'EPIbipolar', 3.34, 1.17, 9.53),
            ('Depresión mayor de por vida', 'SCID', 2.87, 1.03, 8.04), ('Ideación suicida', 'IDS-C', 2.03, 1.03, 4.00),
            ('Carga depresiva, por punto', 'QIDS-SR16', 1.07, 1.01, 1.13), ('Ánimo triste', 'IDS-C', 0.28, 0.12, 0.67)]
    lx, a0, a1 = x0 + 176, x0 + 188, x1 - 140
    X = scale(a0, a1, 0.1, 12, log=True)
    top, pitch = t0 + 36, 28.0
    bot = top + pitch * (len(rows) - 1) + 14
    grid(it, X, [0.1, 0.25, 0.5, 1, 2, 5, 10], top - 20, bot, ref=1)
    for k, (s, ins, v, l, h) in enumerate(rows):
        y = top + k * pitch
        col = TEAL if v < 1 else RED
        rtext(it, lx, y - 0.5, s, 'Roboto-Regular', 9.4, INK)
        rtext(it, lx, y + 10, ins, 'Roboto-Regular', 8.0, GRAY)
        if l is not None:
            whisk(it, X, y, l, h, col)
        mark(it, X(v), y, col, 'sq', True)
        it.append(text(x1 - 130, y + 3.3, ci(v, l, h), 'Roboto-Medium', 9.0, col))
    dirs(it, X, 1, 0.2, 6.0, bot + 32, 'menos riesgo', 'más riesgo', col_lo=TEAL, col_hi=RED)
    yb = note(it, x0, bot + 68, ext[0]['note'], x1)
    return yb


rehacer('ebl26', _fig_ebl26, 'Síntomas depresivos que predicen el paso al TB (P1130)')


# ================================================================== vdma22 · dos modelos de estadiaje
def _fig_vdma22(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'Asociación con un estadio más alto: OR (IC 95 %) en los dos modelos (P1167)')
    legend(it, x0 + 400, t0 + 2, [('Modelo A', NAVY, 'sq', True), ('Modelo B', PURPLE, 'o', True)])
    rows = [('Un progenitor afectado', (1.35, 1.04, 1.75), (1.55, 1.12, 2.03)),
            ('Abuso infantil', (1.46, 1.16, 1.85), (1.80, 1.41, 2.30)),
            ('Comorbilidad psiquiátrica', (1.69, 1.32, 2.15), (1.94, 1.51, 2.50)),
            ('Cuatro clases de fármacos', (3.00, 1.63, 5.52), (2.20, 1.18, 4.09))]
    lx, a0, a1 = x0 + 150, x0 + 162, x1 - 150
    X = scale(a0, a1, 0.8, 6, log=True)
    top, pitch = t0 + 34, 32.0
    bot = top + pitch * 3 + 14
    grid(it, X, [1, 1.5, 2, 3, 4, 6], top - 18, bot, ref=1)
    for k, (s, a, b) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.4, INK)
        whisk(it, X, y - 5.5, a[1], a[2], NAVY, lw=1.5)
        mark(it, X(a[0]), y - 5.5, NAVY, 'sq', True, r=4.2)
        whisk(it, X, y + 5.5, b[1], b[2], PURPLE, lw=1.5)
        mark(it, X(b[0]), y + 5.5, PURPLE, 'o', True, r=4.4)
        it.append(text(x1 - 140, y - 2, 'A ' + ci(*a), 'Roboto-Medium', 8.6, NAVY))
        it.append(text(x1 - 140, y + 9, 'B ' + ci(*b), 'Roboto-Medium', 8.6, PURPLE))
    y = bot + 30
    for s, a, b in [('Inicio / duración, por año', '0,97 / 1,04', 'no significativos'),
                    ('CI premórbido, por punto', 'no significativo', '0,98')]:
        rtext(it, lx, y, s, 'Roboto-Regular', 9.2, INK)
        it.append(text(a0, y, 'A: %s' % a, 'Roboto-Medium', 9.0, NAVY))
        it.append(text(a0 + 200, y, 'B: %s' % b, 'Roboto-Medium', 9.0, PURPLE))
        y += 16
    b = y + 18
    head(it, x0, b, 'Fármacos en uso al ingreso en el estudio, % (P1167)')
    X2 = scale(a0, x1 - 60, 0, 100)
    top2 = b + 26
    bot2 = top2 + 18 * 3 + 10
    grid(it, X2, [0, 25, 50, 75, 100], top2 - 12, bot2, suffix=' %')
    for k, (s, v) in enumerate([('Litio', 92.3), ('Antipsicóticos', 74.5), ('Antidepresivos', 52.9), ('Valproato', 28.3)]):
        y = top2 + 18 * k
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        pctrow(it, X2, y, v, TEAL, label=f(v, 1))
    yb = note(it, x0, bot2 + 28, ext[0]['note'], x1)
    return yb


rehacer('vdma22', _fig_vdma22, 'Factores del estadio en los dos modelos y fármacos en uso (P1167)')


# ================================================================== stimman · metilfenidato y manía
def _fig_stimman(it, x0, t0, x1, t1, cap, ext):
    head(it, x0, t0 + 2, 'HR de manía tras iniciar metilfenidato, por periodo (tablas 2 y 3)')
    legend(it, x0 + 360, t0 + 2, [('0–3 meses', RED, 'sq', True), ('3–6 meses', OCHRE, 'o', True)])
    rows = [('Sin estabilizador', 'ingreso o fármaco', 6.67, 9.67, 61), ('', 'solo ingreso', 3.33, 1.00, 24),
            ('Con estabilizador', 'ingreso o fármaco', 0.56, 0.91, 195), ('', 'solo ingreso', 0.48, 0.86, 144)]
    lx, a0, a1 = x0 + 230, x0 + 242, x1 - 110
    X = scale(a0, a1, 0.3, 12, log=True)
    top, pitch = t0 + 36, 30.0
    bot = top + pitch * 3 + 14
    grid(it, X, [0.3, 0.5, 1, 2, 5, 10], top - 20, bot, ref=1)
    ctext(it, x1 - 50, top - 20, 'Eventos', 'Roboto-Bold', 8.8, NAVY)
    for k, (g, s, a, b, ev) in enumerate(rows):
        y = top + k * pitch
        if g:
            it.append(text(x0, y + 3.3, g, 'Roboto-Bold', 9.4, NAVY))
        rtext(it, lx, y + 3.3, s, 'Roboto-Regular', 9.2, INK)
        it.append(line_top(X(min(a, b)), y, X(max(a, b)), y, stroke=LINE, lw=3.0))
        mark(it, X(b), y, OCHRE, 'o', True, r=4.6)
        mark(it, X(a), y, RED, 'sq', True, r=4.6)
        ctext(it, x1 - 50, y + 3.3, str(ev), 'Roboto-Regular', 9.2, INK)
        it.append(text(X(max(a, b)) + 9, y + 3.3, '%s · %s' % (f(a), f(b)), 'Roboto-Regular', 8.6, GRAY))
    dirs(it, X, 1, 0.4, 8.0, bot + 30, 'menos manía', 'más manía', col_lo=TEAL, col_hi=RED)
    b = bot + 66
    head(it, x0, b, 'Metilfenidato y antidepresivos: HR a 0–3 meses (figura 2)')
    top2 = b + 28
    rows2 = [('Metilfenidato sin estabilizador', 6.67, RED), ('Antidepresivo sin estabilizador', 2.83, PURPLE),
             ('Antidepresivo con estabilizador', 0.79, PURPLE), ('Metilfenidato con estabilizador', 0.56, RED)]
    bot2 = top2 + 20 * 3 + 12
    grid(it, X, [0.3, 0.5, 1, 2, 5, 10], top2 - 14, bot2, ref=1)
    forest_rows(it, X, top2, 20.0, [(s, v, None, None, c, 'sq' if 'Metil' in s else 'o', True, f(v)) for s, v, c in rows2], lx)
    yb = note(it, x0, bot2 + 30, ext[0]['note'], x1)
    return yb


rehacer('stimman', _fig_stimman, 'Metilfenidato y manía: HR por periodo y comparación (P1037)')
