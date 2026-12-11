"""Atlas v4.83 · rediseño de láminas del molde antiguo con OR o HR en la ficha o en las tarjetas (II): indicios de
bipolaridad en la depresión, secuencias de los ciclos, edad de inicio, polaridad predominante y estacionalidad.

Usa el mecanismo de pages159 y los paneles de pages160, y añade mancuernas dobles por fila, bosques pareados, barras
agrupadas, rangos con mediana y matrices de comparación. Las cifras son las de la tabla, las barras, la ficha y las
tarjetas de cada lámina, que proceden del mismo texto completo.
"""
import math

from pages159 import textnote, rehacer, f, head, rtext, scale, grid, mark, whisk, band, legend, dirs, note  # noqa: F401
from pages160 import P_multi, P_own, P_forest, P_stack, P_lolli, S2  # noqa: F401
from pages41 import ctext
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401


# ------------------------------------------------------------------ paneles nuevos
def P_pforest(it, x0, x1, b, title, series, rows, lo, hi, ticks, lw=170, pitch=26.0, rpad=150, log=True, ref=1,
              d=None, off=5.0):
    """Bosque pareado: dos estimaciones por fila. series: (nombre, color, forma, lleno) x 2;
    rows: (etiqueta, [(est, l, h, texto) o None, (est, l, h, texto) o None])."""
    head(it, x0, b, title)
    legend(it, x1 - sum(sw(s[0], 'Roboto-Regular', 9.0) + 32 for s in series) + 10, b, series)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi, log=log)
    top = b + 30
    bot = top + pitch * (len(rows) - 1) + 14
    grid(it, X, ticks, top - 16, bot, ref=ref)
    for k, (lab, pair) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        for j, e in enumerate(pair):
            yy = y + (-off if j == 0 else off)
            nm, col, shape, full = series[j]
            tx = a1 + 12 + j * 72
            if e is None:
                it.append(text(tx, y + 3.3, '—', 'Roboto-Regular', 8.6, GRAY))
                continue
            est, l, h, s = e
            if est is None:
                it.append(text(tx, y + 3.3, s, 'Roboto-Regular', 8.6, GRAY))
                continue
            if l is not None:
                whisk(it, X, yy, l, h, col, lw=1.5)
            mark(it, X(est), yy, col, shape, full, r=4.2)
            it.append(text(tx, y + 3.3, s, 'Roboto-Medium', 8.6, col))
    y = bot + 14
    if d:
        span = (math.log(hi) - math.log(lo)) if log else (hi - lo)
        lv = math.exp(math.log(ref) - span * 0.16) if log else ref - span * 0.16
        hv = math.exp(math.log(ref) + span * 0.16) if log else ref + span * 0.16
        dirs(it, X, ref, max(lv, lo), min(hv, hi), bot + 28, d[0], d[1], col_lo=TEAL, col_hi=RED)
        y = bot + 44
    return y


def P_pair(it, x0, x1, b, title, groups, rows, lo, hi, ticks, suffix='', lw=170, pitch=30.0, rpad=60, off=6.0):
    """Dos mancuernas por fila (una por grupo). groups: [(nombre, color)] x 2, cada una «con» (lleno) frente a «sin»
    (hueco); rows: (etiqueta, [(con, sin), (con, sin)])."""
    head(it, x0, b, title)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi)
    top = b + 30
    bot = top + pitch * (len(rows) - 1) + 16
    grid(it, X, ticks, top - 16, bot, suffix=suffix)
    for k, (lab, pair) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        for j, (a, bb) in enumerate(pair):
            yy = y + (-off if j == 0 else off)
            col = groups[j][1]
            it.append(line_top(X(min(a, bb)), yy, X(max(a, bb)), yy, stroke=LINE, lw=2.6))
            mark(it, X(bb), yy, col, 'o', False, r=4.2)
            mark(it, X(a), yy, col, 'o', True, r=4.4)
            it.append(text(a1 + 10, yy + 3.0, '%s · %s' % (f(a, 1), f(bb, 1)), 'Roboto-Medium', 8.2, col))
    return bot + 14


def P_gbars(it, x0, x1, b, title, series, rows, lo, hi, ticks, lw=150, pitch=34.0, rpad=40, bh=9.0, fmt=None):
    """Barras horizontales agrupadas. series: (nombre, color); rows: (etiqueta, [valor o None], [texto])."""
    head(it, x0, b, title)
    legend(it, x1 - sum(sw(s[0], 'Roboto-Regular', 9.0) + 32 for s in series) + 10, b,
           [(s[0], s[1], 'sq', True) for s in series])
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi)
    n = len(series)
    top = b + 26
    bot = top + pitch * len(rows) - 6
    grid(it, X, ticks, top - 8, bot, fmt=fmt)
    for k, (lab, vals, txts) in enumerate(rows):
        yc = top + k * pitch + (pitch - 6) / 2
        rtext(it, lx, yc + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        for j, v in enumerate(vals):
            yb = yc - n * bh / 2 + j * bh
            col = series[j][1]
            if v is None:
                continue
            it.append(rect_top(X(lo), yb + 0.5, X(v), yb + bh - 0.5, 0, fill=col, stroke=col, lw=0.3))
            it.append(text(X(v) + 6, yb + bh - 1.6, txts[j], 'Roboto-Medium', 8.4, col))
    return bot + 18


def P_range(it, x0, x1, b, title, rows, lo, hi, ticks, suffix='', lw=170, pitch=26.0, rpad=110):
    """Rango con mediana. rows: (etiqueta, min, max, mediana, color, texto)."""
    head(it, x0, b, title)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi)
    top = b + 30
    bot = top + pitch * (len(rows) - 1) + 14
    grid(it, X, ticks, top - 16, bot, suffix=suffix)
    for k, (lab, mn, mx, md, col, s) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        it.append(rect_top(X(mn), y - 6, X(mx), y + 6, 3, fill=INFOFILL, stroke=col, lw=1.2))
        it.append(line_top(X(md), y - 9, X(md), y + 9, stroke=col, lw=2.6))
        it.append(text(a1 + 12, y + 3.3, s, 'Roboto-Medium', 8.8, col))
    return bot + 14


def P_matrix(it, x0, x1, b, title, ca, cb, rows, lw=150, pitch=27.0):
    """Matriz de comparación en dos columnas. ca, cb: (nombre, color); rows: (dimensión, texto a, texto b)."""
    head(it, x0, b, title)
    lx = x0 + lw
    c1 = lx + 12
    bw = (x1 - c1 - 16) / 2
    c2 = c1 + bw + 16
    ctext(it, c1 + bw / 2, b + 24, ca[0], 'Roboto-Bold', 10.0, ca[1])
    ctext(it, c2 + bw / 2, b + 24, cb[0], 'Roboto-Bold', 10.0, cb[1])
    top = b + 34
    for k, (d, a, bb) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 14, d, 'Roboto-Medium', 9.6, INK)
        it.append(rect_top(c1, y, c1 + bw, y + 21, 5, fill=WHITE, stroke=ca[1], lw=1.3))
        it.append(rect_top(c2, y, c2 + bw, y + 21, 5, fill=WHITE, stroke=cb[1], lw=1.3))
        ctext(it, c1 + bw / 2, y + 14.5, a, 'Roboto-Regular', 9.2, INK)
        ctext(it, c2 + bw / 2, y + 14.5, bb, 'Roboto-Regular', 9.2, INK)
    return top + pitch * (len(rows) - 1) + 21 + 16


# ================================================================== take13
def _fig_take13(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('TB blando', 'TDM', PURPLE, GRAY)
    rows = [('Episodios recurrentes (más de 3)', [31.3, 2.5], 'OR 11,22'),
            ('Antecedente familiar de TB', [18.8, 1.7], 'OR 8,8'),
            ('Temperamento ciclotímico', [50.0, 7.6], 'OR 7,32'),
            ('Inicio antes de los 25 años', [58.8, 5.9], 'OR 6,22'),
            ('Depresión mixta', [61.3, 13.4], 'OR 5,57')]
    y = P_multi(it, x0, x1, t0 + 2, 'Los cinco predictores independientes: frecuencia, % y OR ajustada (tabla 2)', s2,
                rows, 0, 70, [0, 10, 20, 30, 40, 50, 60, 70], suffix=' %', lw=190, rpad=90, pitch=21.0,
                legrow=True, legx=x0 + 200, tcol=PURPLE)
    rows2 = [('Rasgos atípicos', [37.5, 7.6], '37,5 y 7,6 %'), ('Hipertimia', [13.8, 21.8], '13,8 y 21,8 %'),
             ('Rasgos psicóticos', [13.8, 12.6], '13,8 y 12,6 %')]
    y = P_multi(it, x0, x1, y + 20, 'Indicios sin valor independiente, % (tabla 2)', s2, rows2, 0, 70,
                [0, 10, 20, 30, 40, 50, 60, 70], suffix=' %', lw=190, rpad=90, pitch=20.0)
    y = note(it, x0, y + 8, 'Número de predictores: AUC 0,911. Uno o más: sensibilidad del 92,5 % y especificidad del '
             '73,1 %; dos o más: 70,0 y 97,5 %.', x1, col=INK)
    return note(it, x0, y + 2, ext[0]['note'], x1)


rehacer('take13', _fig_take13, 'Cinco predictores de bipolaridad blanda en la depresión (P1044)')


# ================================================================== leonp15
def _fig_leonp15(it, x0, t0, x1, t1, cap, ext):
    fr = [('Viraje tras tratar la depresión', 5.92, None, None, PURPLE, 'sq', True, '5,92'),
          ('Delirios', 4.27, None, None, PURPLE, 'sq', True, '4,27'),
          ('Incapacitación', 2.94, None, None, PURPLE, 'sq', True, '2,94'),
          ('Enlentecimiento psicomotor', 1.62, None, None, PURPLE, 'sq', True, '1,62'),
          ('Cada síntoma mixto', 1.32, None, None, PURPLE, 'sq', True, '1,32')]
    y = P_forest(it, x0, x1, t0 + 2, 'Modelo multivariante, TB I frente a TDM: OR ajustada por edad y sexo', fr, 0.8, 8,
                 [1, 2, 4, 8], lw=190, pitch=19.0, rpad=60)
    s2 = S2('TB I', 'TDM', PURPLE, GRAY)
    rows = [('Delirios', [22.0, 3.8], 'OR 7,72'), ('Incapacitación', [72.5, 36.0], 'OR 5,00'),
            ('Enlentecimiento psicomotor', [51.3, 31.1], 'OR 2,51'), ('Tres o más síntomas mixtos', [21.0, 4.4], 'OR 6,05'),
            ('Viraje tras tratar', [27.7, 6.2], ''), ('Ingreso por depresión', [41.7, 17.4], ''),
            ('Alcoholismo', [35.2, 23.8], '')]
    y = P_multi(it, x0, x1, y + 22, 'Peor episodio y curso, % y OR univariante (tablas 2 y 3)', s2, rows, 0, 80,
                [0, 20, 40, 60, 80], suffix=' %', lw=190, rpad=80, pitch=18.0, tcol=PURPLE)
    y = note(it, x0, y + 8, 'AUC de 0,84 en el descubrimiento y de 0,83 (0,82 a 0,85) en la replicación; sensibilidad del '
             '75,6 % y especificidad del 77,8 %.', x1, col=INK)
    return note(it, x0, y + 2, ext[0]['note'], x1)


rehacer('leonp15', _fig_leonp15, 'Siete rasgos que separan el TB I del TDM (P1045)')


# ================================================================== parker21
def _fig_parker21(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Clase TB I', RED, 'sq', True), ('Clase TB II', PURPLE, 'di', True), ('Clase unipolar', GRAY, 'o', False)]
    rows = [('Delirios', [0.80, 0.19, 0.00], '0,80 · 0,19 · 0,00'),
            ('Juicio alterado', [0.97, 0.77, 0.13], '0,97 · 0,77 · 0,13'),
            ('Sin atenerse a la etiqueta', [0.88, 0.38, 0.02], '0,88 · 0,38 · 0,02'),
            ('No cansado pese a dormir menos', [0.96, 0.74, 0.36], '0,96 · 0,74 · 0,36')]
    y = P_multi(it, x0, x1, t0 + 2, 'Probabilidad de cada síntoma según la clase latente (tabla 1)', s3, rows, 0, 1,
                [0, 0.25, 0.5, 0.75, 1], lw=190, rpad=110, pitch=24.0, legrow=True, legx=x0 + 200)
    s2 = [('Modelo A, 15 síntomas', NAVY), ('Modelo B, 30 síntomas', TEAL)]
    rows2 = [('TB I en su clase', [72.5, 52.2], ['72,5 %', '52,2 %']),
             ('TB II en su clase', [58.3, 59.4], ['58,3 %', '59,4 %']),
             ('Unipolares en su clase', [79.3, 86.2], ['79,3 %', '86,2 %'])]
    y = P_gbars(it, x0, x1, y + 22, 'Diagnóstico clínico recogido por su clase latente, %', s2, rows2, 0, 100,
                [0, 25, 50, 75, 100], lw=190, rpad=60, pitch=26.0, bh=9.0, fmt=lambda v: '%d %%' % v)
    y = note(it, x0, y + 4, 'Frente a la clase unipolar, la clase TB II afirmó todos los síntomas mucho más (OR de 3,0 a 34,2, '
             'modelo B). Entropía de 0,96 y 0,94.', x1, col=INK)
    return note(it, x0, y + 2, ext[0]['note'], x1)


rehacer('parker21', _fig_parker21, 'Tres clases latentes de síntomas: TB I, TB II y unipolar (P1050)')


# ================================================================== adhdbd
def _fig_adhdbd(it, x0, t0, x1, t1, cap, ext):
    rows = [('Rabietas', 'Intensas, más de una hora', 'Breves, menos intensas'),
            ('Actividad', 'Fluctúa a lo largo del día', 'Constante, peor en tareas'),
            ('Sueño', 'Menor necesidad de dormir', 'Sin menor necesidad'),
            ('Ánimo', 'Disfórico, cambios rápidos', 'Ligado a la escuela'),
            ('Psicosis', 'Posible', 'Ausente'),
            ('Litio y estabilizadores', 'Mejoran', 'Sin efecto')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Rasgos que orientan el diferencial (tabla 1)', ('TB', PURPLE), ('TDAH', OCHRE), rows,
                 lw=140, pitch=26.0)
    lr = [('Ansiedad', 54, PURPLE, '54 %'), ('TDAH', 48, PURPLE, '48 %'), ('Conducta disruptiva', 31, PURPLE, '31 %'),
          ('Consumo', 31, PURPLE, '31 %')]
    y = P_lolli(it, x0, x1, y + 8, 'Comorbilidad en el TB juvenil, prevalencia media ponderada', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=140, pitch=19.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('adhdbd', _fig_adhdbd, 'TB y TDAH en la infancia: rasgos diferenciales y comorbilidad (P982)')


# ================================================================== kouk13
def _fig_kouk13(it, x0, t0, x1, t1, cap, ext):
    st = [('Kukopulos 1980', 29.0, '29 %', NAVY), ('Grof 1987', 39.0, '39 %', NAVY), ('Haag 1987', 42.0, '42 %', NAVY),
          ('Maj 1989', 42.0, '42 %', NAVY), ('Faedda 1991', 23.0, '23 % (ns)', GRAY),
          ('Koukopoulos 2013', 14.0, '14 %', NAVY)]
    fr = [(s, v, None, None, c, 'sq', c != GRAY, t) for s, v, t, c in st]
    fr.append(('Combinado, efectos aleatorios', 29.0, 18.0, 40.0, RED, 'di', True, '29 % (18–40)'))
    y = P_forest(it, x0, x1, t0 + 2, 'Peor respuesta del DMI frente al MDI: diferencia en puntos (tabla 4)', fr, 0, 50,
                 [0, 10, 20, 30, 40, 50], lw=190, pitch=17.0, rpad=110, log=False, ref=0)
    s2 = S2('DMI (234)', 'MDI (255)', PURPLE, RED)
    rows = [('Primer episodio depresivo o ansioso', [91.2, 47.3], 'OR 9,34'), ('Mujeres', [63.4, 51.8], ''),
            ('TB II', [57.9, 34.9], 'OR 1,73'), ('Abuso de sustancias', [19.3, 34.8], ''),
            ('Tiempo enfermo con estabilizador', [31.0, 20.4], ''),
            ('Tiempo deprimido con estabilizador', [21.1, 12.7], '')]
    y = P_multi(it, x0, x1, y + 20, 'DMI frente a MDI, % (tabla 2 y modelo multivariante)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=190, rpad=80, pitch=17.0, tcol=PURPLE)
    y = note(it, x0, y + 8, 'OR del modelo multivariante para el DMI: primer episodio depresivo o ansioso, 9,34 (4,95–17,6); '
             'TB II, 1,73. NNT de 3,4 en el metaanálisis.', x1, col=INK)
    return y


rehacer('kouk13', _fig_kouk13, 'DMI frente a MDI: 855 pacientes y metaanálisis de respuesta (P1104)')


# ================================================================== teob21
def _fig_teob21(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('MDI (254)', 'DMI (129)', RED, PURPLE)
    rows = [('Inicio (hipo)maníaco', [61.0, 7.1], 'OR 6,85'), ('Primer diagnóstico de TDM', [45.7, 80.8], ''),
            ('Ingresos involuntarios', [34.9, 17.3], ''), ('Intentos de suicidio', [22.1, 27.9], 'ns'),
            ('Litio actual', [69.2, 56.2], ''), ('Litio abandonado', [25.8, 38.3], '')]
    y = P_multi(it, x0, x1, t0 + 2, 'MDI frente a DMI en Turín, % (tabla 2)', s2, rows, 0, 100, [0, 25, 50, 75, 100],
                suffix=' %', lw=170, rpad=70, pitch=19.0, tcol=RED)
    y = note(it, x0, y + 8, 'Edad al diagnóstico de TB: 40,4 frente a 45,6 años; enfermedad sin tratar: 12,1 frente a 15,6 '
             'años. Inicio maníaco: OR 6,85 (2,21–21,27).', x1, col=INK)
    s3 = [('Roma y Cagliari', NAVY), ('Turín', TEAL)]
    rows2 = [('MDI', [29.8, 31.5], ['29,8 %', '31,5 %']), ('DMI', [27.2, 16.0], ['27,2 %', '16,0 %']),
             ('Irregular', [17.4, 50.3], ['17,4 %', '50,3 %'])]
    y = P_gbars(it, x0, x1, y + 16, 'Secuencias en dos cohortes italianas, % (P1104, P1105)', s3, rows2, 0, 60,
                [0, 15, 30, 45, 60], lw=170, rpad=60, pitch=24.0, bh=8.5, fmt=lambda v: '%d %%' % v)
    return note(it, x0, y + 4, ext[0]['note'], x1)


rehacer('teob21', _fig_teob21, 'Ciclos MDI y DMI en 806 pacientes de Turín: perfiles clínicos (P1105)')


# ================================================================== xu22
def _fig_xu22(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Bipolar (68)', 'Unipolar (70)', PURPLE, GRAY)
    rows = [('Edad de inicio, años', [32.8, 46.0], ['32,8', '46,0'], 25, 50),
            ('Varones, pacientes', [28, 18], ['28', '18'], 10, 35),
            ('Síntomas psicóticos, pacientes', [11, 3], ['11', '3'], 0, 15),
            ('Intento de suicidio, pacientes', [33, 47], ['33', '47'], 25, 50)]
    y = P_own(it, x0, x1, t0 + 2, 'Perfil clínico de los dos grupos (tabla 1)', s2, rows, lw=190, pitch=26.0)
    y = note(it, x0, y + 10, 'Edad de inicio, único predictor de la regresión logística: OR 0,950 por año (0,927 a 0,974); '
             'p < 0,001, 0,054, 0,021 y 0,027 en las cuatro filas.', x1, col=INK)
    lr = [('Modelo clínico', 0.792, NAVY, 'AUC 0,792'), ('Clínico y 11 polimorfismos', 0.779, TEAL, 'AUC 0,779'),
          ('Validación cruzada quíntuple', 0.767, GRAY, 'AUC 0,767')]
    y = P_lolli(it, x0, x1, y + 14, 'Capacidad discriminativa de los modelos', lr, 0.5, 1.0, [0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
                lw=190, pitch=20.0, rpad=70)
    return note(it, x0, y + 8, 'Precisión del 71 % en la validación cruzada. ' + ext[0]['note'], x1)


rehacer('xu22', _fig_xu22, 'Conversión tras un ingreso por depresión: clínica y genes circadianos (P1078)')


# ================================================================== josl16
def _fig_josl16(it, x0, t0, x1, t1, cap, ext):
    ser = [('Análisis principal', RED, 'sq', True), ('Solo multivariantes', NAVY, 'o', True)]
    rows = [('Trastorno de personalidad (4)', [(2.34, 1.85, 2.95, '2,34'), (2.38, 1.88, 3.01, '2,38')]),
            ('Abuso de sustancias (10)', [(1.80, 1.39, 2.35, '1,80'), (2.03, 1.51, 2.72, '2,03')]),
            ('Ansiedad comórbida (10)', [(1.72, 1.34, 2.19, '1,72'), (1.64, 1.23, 2.19, '1,64')]),
            ('Intento de suicidio (6)', [(1.68, 1.29, 2.18, '1,68'), (1.60, 1.20, 2.14, '1,60')]),
            ('Abuso de alcohol (9)', [(1.35, 1.04, 1.76, '1,35'), (None, None, None, 'no robusto')]),
            ('Ciclación rápida (5)', [(None, None, None, 'ns'), (2.27, 1.49, 3.47, '2,27')]),
            ('Psicosis (8)', [(None, None, None, 'ns'), None])]
    y = P_pforest(it, x0, x1, t0 + 2, 'Inicio precoz: OR (IC 95 %) con efectos aleatorios (figuras 2–5)', ser, rows,
                  0.8, 4, [1, 1.5, 2, 3, 4], lw=180, pitch=24.0, rpad=150,
                  d=('menos con inicio precoz', 'más con inicio precoz'))
    lr = [('Depresión más grave (3)', 0.42, PURPLE, 'g 0,42'), ('Retraso del tratamiento (3)', 0.39, PURPLE, 'g 0,39')]
    y = P_lolli(it, x0, x1, y + 22, 'Diferencias de medias, g de Hedges', lr, 0, 0.8, [0, 0.2, 0.4, 0.6, 0.8], lw=180,
                pitch=20.0, rpad=150)
    return note(it, x0, y + 8, ext[0]['note'] + ' Entre paréntesis, número de estudios.', x1)


rehacer('josl16', _fig_josl16, 'Inicio precoz y gravedad: metaanálisis de 15 estudios y 7.370 TB (P1121)')


# ================================================================== perl09
def _fig_perl09(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Antes de 13', RED, 'o', True), ('13–18', OCHRE, 'di', True), ('Después de 18', GRAY, 'o', False)]
    rows = [('Mujeres', [61.1, 58.1, 52.4], '61,1 · 58,1 · 52,4'), ('TB I', [68.4, 70.8, 74.0], '68,4 · 70,8 · 74,0'),
            ('Ciclación rápida, último año', [59.6, 46.5, 32.1], '59,6 · 46,5 · 32,1'),
            ('Intento de suicidio', [49.3, 39.0, 26.0], '49,3 · 39,0 · 26,0'),
            ('Ansiedad actual', [47.4, 33.9, 25.2], '47,4 · 33,9 · 25,2'),
            ('Trastorno por sustancias', [18.5, 17.0, 9.2], '18,5 · 17,0 · 9,2'),
            ('TDAH actual', [17.1, 7.4, 4.1], '17,1 · 7,4 · 4,1')]
    y = P_multi(it, x0, x1, t0 + 2, 'Rasgos basales por edad de inicio, % (tabla 1)', s3, rows, 0, 80,
                [0, 20, 40, 60, 80], suffix=' %', lw=180, rpad=110, pitch=18.0)
    rows2 = [('Días eutímicos el primer año, %', [42.0, 47.1, 54.0], ['42,0', '47,1', '54,0'], 35, 60),
             ('Mediana hasta recaer, días', [308, 418, 542], ['308', '418', '542'], 250, 600)]
    y = P_own(it, x0, x1, y + 18, 'Cronicidad y recurrencia (2.237 con remisión de 8 semanas)', s3, rows2, lw=180,
              pitch=26.0, leg=False)
    return note(it, x0, y + 10, 'Inicio a los 18 años o antes: HR de recurrencia 1,17 (1,03–1,38), sin riesgo adicional '
                'antes de los 13. Diferencias de eutimia mantenidas al ajustar por estado inicial, duración y tipo de TB.',
                x1, col=INK)


rehacer('perl09', _fig_perl09, 'Inicio en la infancia o la adolescencia y curso adulto: STEP-BD (P1122)')


# ================================================================== engs03
def _fig_engs03(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Inicio hasta 30 años (57)', 'Después de 30 (43)', RED, GRAY)
    rows = [('Edad de inicio, años', [23.4, 39.6], ['23,4', '39,6'], 15, 45),
            ('Episodios/año antes del litio', [1.0, 1.4], ['1,0', '1,4'], 0.5, 1.8),
            ('Episodios/año con litio', [0.5, 0.3], ['0,5', '0,3'], 0.1, 0.7),
            ('Historia familiar, %', [77.2, 53.5], ['77,2', '53,5'], 40, 90),
            ('Intento de suicidio, %', [35.1, 7.0], ['35,1', '7,0'], 0, 45),
            ('Evitación del daño (TCI)', [18.0, 15.2], ['18,0', '15,2'], 13, 20)]
    y = P_own(it, x0, x1, t0 + 2, 'Inicio precoz frente a tardío (tablas 1 y 2)', s2, rows, lw=180, pitch=24.0)
    y = note(it, x0, y + 8, 'p < 0,001; 0,011; 0,028; 0,013; 0,001 y 0,045, por filas.', x1)
    rows2 = [('Reducción de episodios con litio', [50.0, 79.0], '50 y 79 %'),
             ('Respuesta al tratamiento', [40.3, 69.5], '40,3 y 69,5 %')]
    y = P_multi(it, x0, x1, y + 14, 'Litio: reducción de episodios y respuesta, %', s2, rows2, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=180, rpad=90, pitch=20.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('engs03', _fig_engs03, 'Temperamento y respuesta al litio según la edad de inicio (P1124)')


# ================================================================== benz09
def _fig_benz09(it, x0, t0, x1, t1, cap, ext):
    fr = [('5 o más episodios', 4.00, None, None, PURPLE, 'sq', True, '4,00'),
          ('Hipomanía previa', 2.63, None, None, PURPLE, 'sq', True, '2,63'),
          ('Rasgos atípicos', 2.00, None, None, PURPLE, 'sq', True, '2,00'),
          ('Hipersomnia', 1.72, None, None, PURPLE, 'sq', True, '1,72'),
          ('TB en familiares', 1.61, None, None, PURPLE, 'sq', True, '1,61'),
          ('Comorbilidad del eje I', 1.21, None, None, GRAY, 'sq', False, '1,21 ns')]
    y = P_forest(it, x0, x1, t0 + 2, 'Inicio temprano (20 años o antes): OR en el modelo conjunto (tabla 2)', fr, 0.8, 5,
                 [1, 2, 3, 4, 5], lw=170, pitch=18.0, rpad=70)
    s2 = S2('Temprano (321)', 'Tardío (409)', PURPLE, GRAY)
    rows = [('5 o más episodios depresivos', [81.9, 58.3], '81,9 y 58,3 %'), ('Hipomanía previa', [77.8, 46.6], '77,8 y 46,6 %'),
            ('Rasgos atípicos', [56.6, 31.2], '56,6 y 31,2 %'), ('Comorbilidad del eje I', [59.8, 44.6], '59,8 y 44,6 %'),
            ('TB en familiares', [44.7, 24.5], '44,7 y 24,5 %'), ('Hipersomnia', [42.3, 22.4], '42,3 y 22,4 %'),
            ('Síntomas psicóticos', [7.7, 8.0], '7,7 y 8,0 %')]
    y = P_multi(it, x0, x1, y + 20, 'Frecuencia en el inicio temprano y en el tardío, % (tabla 1)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, rpad=100, pitch=17.0)
    return note(it, x0, y + 8, 'El modelo clasificó bien al 79 % (sensibilidad 74 %, especificidad 76 %). '
                + ext[0]['note'], x1)


rehacer('benz09', _fig_benz09, 'Inicio antes de los 21 años en 730 TB II y depresiones unipolares (P1117)')


# ================================================================== carv14
def _fig_carv14(it, x0, t0, x1, t1, cap, ext):
    rr = [('Alguna polaridad definida', 42.4, 71.8, 52.7, NAVY, 'mediana 52,7 %'),
          ('Polaridad maníaca', 12.4, 55.0, 26.0, RED, 'mediana 26,0 %'),
          ('Polaridad depresiva', 17.0, 34.1, 21.4, BLUE, 'mediana 21,4 %')]
    y = P_range(it, x0, x1, t0 + 2, 'Prevalencia en los 19 estudios: rango y mediana, %', rr, 0, 80,
                [0, 20, 40, 60, 80], suffix=' %', lw=170, pitch=26.0)
    segs = [('Ambos polos por igual 56,4 %', 56.4, GRAY), ('Depresiva 25,6 %', 25.6, BLUE), ('Maníaca 17,9 %', 17.9, RED)]
    y = P_stack(it, x0, x1, y + 22, 'Coloración del curso en 117 pacientes de Leonhard (1963)', segs, h=24)
    y = note(it, x0, y + 14, 'Polaridad depresiva y actos suicidas: al sumar los episodios mixtos, el RR pasó de 2,48 a '
             '4,62. La regla de Colom exige dos tercios de los episodios en un polo; con el 50 % se clasifica a más '
             'pacientes sin mejorar los correlatos.', x1, col=INK)
    return note(it, x0, y + 2, ext[0]['note'], x1)


rehacer('carv14', _fig_carv14, 'Polaridad predominante como especificador: revisión sistemática (P1099)')


# ================================================================== kimsea15
def _fig_kimsea15(it, x0, t0, x1, t1, cap, ext):
    gr = [('TB I', BLUE), ('TB II', PURPLE)]
    legend(it, x1 - 360, t0 + 2, [('TB I con · sin', BLUE, 'o', True), ('TB II con · sin', PURPLE, 'o', True),
                                  ('estacionalidad: lleno · hueco', GRAY, 'o', False)])
    rows = [('Mujeres', [(63.9, 58.8), (78.5, 64.7)]), ('Predominio depresivo', [(16.0, 21.2), (52.9, 38.8)]),
            ('Trastorno disfórico premenstrual', [(22.4, 10.0), (33.7, 18.2)]),
            ('Intento de suicidio', [(22.0, 10.6), (28.7, 25.9)])]
    y = P_pair(it, x0, x1, t0 + 2, 'Con y sin estacionalidad, % (tabla 2)', gr, rows, 0, 100, [0, 25, 50, 75, 100],
               suffix=' %', lw=190, pitch=28.0, rpad=80)
    s2 = [('TB I (204)', BLUE), ('TB II (308)', PURPLE)]
    rows2 = [('Estacionalidad (SPAQ)', [58.3, 72.4], ['58,3 %', '72,4 %']),
             ('Trastorno estacional', [41.2, 51.3], ['41,2 %', '51,3 %'])]
    y = P_gbars(it, x0, x1, y + 14, 'Estacionalidad según el SPAQ, %', s2, rows2, 0, 100, [0, 25, 50, 75, 100], lw=190,
                rpad=60, pitch=24.0, bh=8.5, fmt=lambda v: '%d %%' % v)
    y = note(it, x0, y + 4, 'En el TB II predijeron la estacionalidad el trastorno disfórico premenstrual en las mujeres '
             '(OR 2,29), el sexo femenino (1,90) y el predominio depresivo (1,69), con un 4,6 % de varianza explicada.', x1,
             col=INK)
    return note(it, x0, y + 2, ext[0]['note'], x1)


rehacer('kimsea15', _fig_kimsea15, 'Estacionalidad en el TB I y el TB II: el SPAQ en Corea (P1091)')


# ================================================================== geof14b
def _fig_geof14b(it, x0, t0, x1, t1, cap, ext):
    lr = [('Hunt 1992 · manía, DSM-III, 6 años', 15, RED, '15 %'),
          ('Faedda 1993 · recurrencias, clínica', 10, GRAY, '10 %'),
          ('Schaffer 2003 · depresión, DSM-IV', 23, BLUE, '23 %'),
          ('Goikolea 2007 · depresión, 10 años', 26, BLUE, '26 %'),
          ('Geoffroy 2013 · depresión, DSM-IV', 23, BLUE, '23 %'),
          ('Shand 2011 · criterios de TAE, SPAQ', 27, TEAL, '27 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Prevalencia del patrón estacional según la definición, % (P1151)', lr, 0, 40,
                [0, 10, 20, 30, 40], suffix=' %', lw=230, pitch=21.0, rpad=60)
    y = note(it, x0, y + 8, 'Rojo, manía estacional; azul, depresión estacional (DSM-IV); verde, nivel dimensional por el '
             'SPAQ, con OR ajustada de 3,73 frente a atención primaria. Las series prospectivas (Christensen 2008, Bauer '
             '2009, Murray 2011) no hallaron variación sistemática; STEP-BD, solo un efecto de mes en el TB II.', x1)
    return textnote(it, x0, y + 18, ext[0], x1)


rehacer('geof14b', _fig_geof14b, 'Patrón estacional del DSM y síntomas: tres niveles (P1151)')


# ================================================================== bull14
def _fig_bull14(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Estacionalidad (SPAQ)', TEAL), ('Vespertinidad (MEQ)', NAVY)]
    rows = [('GBI total', [0.27, 0.17], ['0,27 · 7 %', '0,17']), ('GBI depresión', [0.24, 0.18], ['0,24 · 5 %', '0,18']),
            ('GBI manía', [0.30, 0.12], ['0,30 · 9 %', '0,12 ns'])]
    y = P_gbars(it, x0, x1, t0 + 2, 'Regresiones jerárquicas: β estandarizado y varianza única', s2, rows, 0, 0.4,
                [0, 0.1, 0.2, 0.3, 0.4], lw=150, rpad=90, pitch=28.0, bh=9.5, fmt=lambda v: f(v, 1))
    y = note(it, x0, y + 4, 'Con el sexo controlado, ambas explican el 10 % del GBI total (p < 0,001). SPAQ medio de 9,29 '
             'sobre 24 (DE 4,87); MEQ medio de 49,6.', x1, col=INK)
    segs = [('Leve 43,2 %', 43.2, TEAL), ('Moderada 28,4 %', 28.4, OCHRE), ('Marcada 23,0 %', 23.0, RED),
            ('Grave 5,4 %', 5.4, PURPLE)]
    y = P_stack(it, x0, x1, y + 18, 'Gravedad de los cambios estacionales en quienes los viven como problema (29,5 %)',
                segs, h=24)
    return note(it, x0, y + 14, ext[0]['note'], x1)


rehacer('bull14', _fig_bull14, 'Vespertinidad y estacionalidad en el rasgo de vulnerabilidad (P1154)')
