"""Atlas v4.84 · rediseño de láminas del molde antiguo con OR o HR en la ficha o en las tarjetas (III): estacionalidad,
ciclación rápida, recuperación y recurrencia, no remisión, juventud, genética e inflamación.

Usa el mecanismo de pages159 y los paneles de pages160 y pages161, y añade una línea de tiempo de estudios y un panel de
recurrencia por plazo. Las cifras son las de la tabla, las barras, la ficha y las tarjetas de cada lámina, que proceden del
mismo texto completo.
"""
import math

from pages159 import textnote, rehacer, f, head, rtext, scale, grid, mark, whisk, band, legend, dirs, note  # noqa: F401
from pages160 import P_multi, P_own, P_forest, P_stack, P_lolli, S2  # noqa: F401
from pages161 import P_pforest, P_gbars  # noqa: F401
from pages41 import ctext
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401


def FR(lab, est, l=None, h=None, col=PURPLE, txt=None, shape='sq', full=True):
    """Fila de bosque con el texto por defecto: estimación e intervalo."""
    if txt is None:
        txt = f(est, 2) + (' (%s–%s)' % (f(l, 2), f(h, 2)) if l is not None else '')
    return (lab, est, l, h, col, shape, full, txt)


# ------------------------------------------------------------------ paneles nuevos
def P_timeline(it, x0, x1, b, title, events, y0, y1, col=NAVY, w=128):
    """Línea de tiempo de estudios, a intervalos iguales y en orden. events: (año, rótulo, [líneas])."""
    head(it, x0, b, title)
    a0, a1 = x0 + w / 2 + 6, x1 - w / 2 - 6
    yl = b + 26
    it.append(line_top(x0 + 4, yl, x1 - 4, yl, stroke=LINE, lw=2.0))
    for k, (yr, lab, lines) in enumerate(events):
        x = a0 + (a1 - a0) * k / max(1, len(events) - 1)
        mark(it, x, yl, col, 'o', True, r=5.5)
        ctext(it, x, yl - 9, str(yr), 'Roboto-Bold', 9.2, col)
        it.append(rect_top(x - w / 2, yl + 12, x + w / 2, yl + 16 + 12 * (len(lines) + 1), 4, fill=INFOFILL,
                           stroke=INFOFILL, lw=0.3))
        ctext(it, x, yl + 25, lab, 'Roboto-Bold', 9.0, INK)
        for k, s in enumerate(lines):
            ctext(it, x, yl + 37 + 12 * k, s, 'Roboto-Regular', 8.4, INK)
    return yl + 16 + 12 * (max(len(e[2]) for e in events) + 1) + 14


def P_byterm(it, x0, x1, b, title, rows, lo=0, hi=5, lw=200, pitch=20.0, rpad=30, col=NAVY):
    """Recurrencia por plazo en cada cohorte. rows: (etiqueta, [(años, %)], color)."""
    head(it, x0, b, title)
    lx, a0, a1 = x0 + lw, x0 + lw + 22, x1 - rpad
    X = scale(a0, a1, lo, hi)
    top = b + 28
    bot = top + pitch * (len(rows) - 1) + 12
    grid(it, X, list(range(lo, hi + 1)), top - 14, bot, fmt=lambda v: '%d año%s' % (v, '' if v == 1 else 's'))
    for k, (lab, pts, c) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.2, INK)
        if len(pts) > 1:
            it.append(line_top(X(pts[0][0]), y, X(pts[-1][0]), y, stroke=LINE, lw=2.4))
        for t, v, s in pts:
            mark(it, X(t), y, c, 'o', True, r=4.6)
            it.append(text(X(t) + 7, y - 4, s, 'Roboto-Medium', 8.4, c))
    return bot + 14


# ================================================================== rose20
def _fig_rose20(it, x0, t0, x1, t1, cap, ext):
    ev = [(2009, 'Bauer 2009', ['212 pacientes, 5 zonas', 'un año de autorregistro', 'sin estacionalidad']),
          (2012, 'Bauer 2012', ['2.414 pacientes, 24 sedes', 'inicio más precoz si el', 'aumento primaveral es mayor']),
          (2014, 'Bauer 2014', ['4.037 TB I, 36 sedes', 'relación más débil sin', 'historia familiar']),
          (2019, 'Bauer 2019', ['3.365 TB I, 51 países', 'intento de suicidio e', 'insolación invierno/verano'])]
    y = P_timeline(it, x0, x1, t0 + 2, 'Estudios multicéntricos citados (P1155)', ev, 2008.2, 2019.8, w=134)
    lr = [('Febrero–marzo', 40, OCHRE, '40 %'), ('Marzo–abril', 38, OCHRE, '38 %'), ('Abril–mayo', 11, OCHRE, '11 %')]
    y = P_lolli(it, x0, x1, y + 6, 'Mes del máximo aumento de insolación, % de lugares (Bauer 2014)', lr, 0, 50,
                [0, 10, 20, 30, 40, 50], suffix=' %', lw=170, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    fr = [FR('Cociente invierno/verano más alto', -49, col=TEAL, txt='−49 %'),
          FR('Abuso de sustancias', 66, col=RED, txt='+66 %'),
          FR('Sexo masculino', -47, col=TEAL, txt='−47 %')]
    return P_forest(it, x0, x1, y + 14, 'Intento de suicidio en Bauer 2019: cambio en las odds, %', fr, -60, 80,
                    [-60, -40, -20, 0, 20, 40, 60, 80], lw=170, pitch=17.0, rpad=60, log=False, ref=0)


rehacer('rose20', _fig_rose20, 'La velocidad de cambio de la luz solar como señal estacional (P1155)')


# ================================================================== miol23c
def _fig_miol23c(it, x0, t0, x1, t1, cap, ext):
    fr = [FR('Ausencia de abuso de drogas', 3.60, col=RED), FR('Viraje con antidepresivos', 2.81, col=RED),
          FR('TB II', 2.32, col=RED), FR('Episodios al año (por episodio)', 1.21, col=RED),
          FR('Edad (por año)', 1.03, col=RED)]
    y = P_forest(it, x0, x1, t0 + 2, 'Factores independientes de ciclación rápida de por vida: OR', fr, 0.8, 4,
                 [1, 1.5, 2, 3, 4], lw=190, pitch=17.0, rpad=70)
    s2 = S2('Ciclación rápida (118)', 'No rápida', RED, GRAY)
    rows = [('Depresión predominante', [85.0, 58.6], '85,0 y 58,6 %'), ('Viraje con antidepresivo', [77.5, 35.5], '77,5 y 35,5 %'),
            ('Respuesta inferior al tratamiento', [51.8, 16.1], '51,8 y 16,1 %'),
            ('Abuso sexual temprano', [28.6, 15.6], '28,6 y 15,6 %'), ('Actos suicidas', [25.2, 16.7], '25,2 y 16,7 %'),
            ('Abuso de drogas', [11.7, 23.0], '11,7 y 23,0 %')]
    y = P_multi(it, x0, x1, y + 20, 'Diferencias con y sin ciclación rápida, % (tabla 2)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=190, rpad=100, pitch=17.0)
    return note(it, x0, y + 8, 'Ciclación rápida de por vida en el 9,4 % de 1.261 bipolares: TB I 3,7 %, TB II 15,2 %, '
                'mujeres 10,9 % y varones 7,2 %; en 2.926 deprimidos unipolares, 0,8 %. ' + ext[0]['note'], x1)


rehacer('miol23c', _fig_miol23c, 'Ciclación rápida en 1.261 pacientes: frecuencia y estabilidad (P1139)')


# ================================================================== taka23
def _fig_taka23(it, x0, t0, x1, t1, cap, ext):
    fr = [FR('Ciclación en 2016: sigue en 2017', 13.9, col=RED, txt='13,9'),
          FR('Eutimia en 2016: sigue en 2017', 13.8, col=TEAL, txt='13,8'),
          FR('Sigue ciclando: TB I', 2.22, col=RED), FR('Sigue ciclando: ideación suicida', 2.02, col=RED),
          FR('Sigue ciclando: años de enfermedad', 1.03, col=RED, txt='1,03 por año'),
          FR('Ciclación nueva: TEA o TDAH', 2.78, col=OCHRE),
          FR('Eutimia nueva: empleo', 1.72, col=TEAL), FR('Eutimia nueva: trastorno de personalidad', 0.14, col=TEAL)]
    y = P_forest(it, x0, x1, t0 + 2, 'Factores asociados a cada transición entre 2016 y 2017: OR', fr, 0.1, 20,
                 [0.1, 0.2, 0.5, 1, 2, 5, 10, 20], lw=220, pitch=16.0, rpad=80)
    lr = [('Ciclación rápida en 2016', 10.6, RED, '10,6 %'), ('Ciclación rápida los dos años', 3.6, RED, '3,6 %'),
          ('Cicladores de 2016 que siguen en 2017', 33.8, RED, '33,8 %'), ('Ciclación nueva en 2017', 3.5, OCHRE, '3,5 %'),
          ('Eutimia en 2016', 16.4, TEAL, '16,4 %'), ('Eutímicos de 2016 que siguen en 2017', 67.1, TEAL, '67,1 %')]
    y = P_lolli(it, x0, x1, y + 18, 'Ciclación rápida y eutimia en dos años, %', lr, 0, 80, [0, 20, 40, 60, 80],
                suffix=' %', lw=220, pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('taka23', _fig_taka23, 'Ciclación rápida y eutimia durante dos años: registro MUSUBI (P1140)')


# ================================================================== fem03
def _fig_fem03(it, x0, t0, x1, t1, cap, ext):
    lr = [('Recuperación sindrómica', 97.6, NAVY, '97,6 % (mediana 5,6 semanas)'),
          ('Recuperación sintomática', 71.7, TEAL, '71,7 %'), ('Recuperación funcional', 43.1, OCHRE, '43,1 %'),
          ('Viraje sin recuperación', 19.3, GRAY, '19,3 %'), ('Nuevo episodio maníaco o mixto', 20.1, RED, '20,1 %'),
          ('Nuevo episodio depresivo', 20.1, BLUE, '20,1 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Desenlaces a dos años del primer ingreso por manía, % (tabla 2)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=200, pitch=17.0, rpad=150)
    fr = [FR('Nueva manía: presentación maníaca', 3.38, col=RED), FR('Nueva manía: psicosis congruente', 2.79, col=RED),
          FR('Nueva manía: estatus ocupacional bajo', 2.53, col=RED),
          FR('Depresión: estatus ocupacional alto', 5.08, col=BLUE), FR('Depresión: presentación mixta', 4.52, col=BLUE),
          FR('Depresión: comorbilidad', 2.60, col=BLUE)]
    y = P_forest(it, x0, x1, y + 20, 'Predictores del nuevo episodio según su polaridad: HR', fr, 0.8, 6,
                 [1, 2, 3, 4, 6], lw=200, pitch=17.0, rpad=70)
    return note(it, x0, y + 8, 'Recuperación sindrómica más rápida con estancia breve (HR 1,99), sexo femenino (1,72) y '
                'depresión basal baja (1,65); funcional con más de 30 años (OR 3,28) y estancia breve (2,82). '
                + ext[0]['note'], x1)


rehacer('fem03', _fig_fem03, 'Tras el primer ingreso por manía: recuperación y recurrencia (P1019)')


# ================================================================== manpred
def _fig_manpred(it, x0, t0, x1, t1, cap, ext):
    fr = [FR('Estado maníaco basal (ref.: depresivo)', 4.54, 3.13, 6.58, RED),
          FR('Ciclación rápida', 3.86, 2.84, 5.24, RED), FR('Estado mixto basal (ref.: depresivo)', 2.32, 1.65, 3.26, RED),
          FR('Abuso de sustancias', 1.58, 1.02, 2.44, RED), FR('TB II frente a TB I', 0.55, 0.44, 0.68, TEAL)]
    y = P_forest(it, x0, x1, t0 + 2, 'Japón (MUSUBI): manía o hipomanía en un año, OR (tabla 2)', fr, 0.4, 8,
                 [0.5, 1, 2, 4, 8], lw=210, pitch=18.0, rpad=110, d=('menos manía', 'más manía'))
    s2 = [('Litio (104)', NAVY), ('Valproato (150)', TEAL)]
    rows = [('Cualquier causa', [23.1, 13.3], ['23,1 %', '13,3 %']),
            ('Manía o estado mixto', [11.5, 5.3], ['11,5 %', '5,3 %']), ('Depresión', [10.6, 8.0], ['10,6 %', '8,0 %'])]
    y = P_gbars(it, x0, x1, y + 14, 'Corea: reingreso al año del primer episodio maníaco, % (P1020)', s2, rows, 0, 30,
                [0, 10, 20, 30], lw=210, rpad=60, pitch=24.0, bh=8.5, fmt=lambda v: '%d %%' % v)
    return note(it, x0, y + 4, 'Reingreso: CGI-BP de gravedad al alta, HR 1,92; litio, HR 1,80 (p = 0,055). Antidepresivo '
                'basal y manía en Japón: OR 0,87 (0,70–1,08). ' + ext[0]['note'], x1)


rehacer('manpred', _fig_manpred, 'Tras el episodio: reingreso y nuevas manías (P1020, P1021)')


# ================================================================== kess18
def _fig_kess18(it, x0, t0, x1, t1, cap, ext):
    rows = [('Tohen 2003, adultos (166)', [(1, 31.3, '31,3 %'), (2, 59, '59 %')], NAVY),
            ('Strakowski 2007, adultos (103)', [(1, 40, '40 %')], NAVY),
            ('Tohen 1990, adultos (24)', [(1, 42, '42 %'), (4, 58, '58 %')], NAVY),
            ('DelBello 2007, adolescentes', [(1, 52, '52 %')], OCHRE),
            ('Srinath 1998, jóvenes', [(1, 40, '40 %'), (2, 60, '60 %'), (5, 67, '67 %')], OCHRE),
            ('Jairam 2004, desde 6 años', [(2, 30, '30 %'), (4.5, 64, '64 %')], OCHRE)]
    y = P_byterm(it, x0, x1, t0 + 2, 'Recurrencia tras el episodio único en cada cohorte, por plazo (P1146)', rows,
                 lw=200, pitch=19.0)
    fr = [FR('Adultos, al año (3 cohortes)', 35, 30, 41, NAVY, '35 % (30–41)'),
          FR('Adultos, a 2 años (1 cohorte)', 59, None, None, NAVY, '59 %'),
          FR('Jóvenes, al año', 48, 38, 58, OCHRE, '48 % (38–58)'),
          FR('Jóvenes, a 2 años', 46, 33, 60, OCHRE, '46 % (33–60)'),
          FR('Jóvenes, a 4–5 años', 65, 52, 77, OCHRE, '65 % (52–77)')]
    y = P_forest(it, x0, x1, y + 18, 'Recurrencia agrupada, % (IC 95 %, efectos fijos)', fr, 0, 100,
                 [0, 25, 50, 75, 100], lw=200, pitch=17.0, rpad=110, log=False, ref=None)
    return note(it, x0, y + 8, 'La cifra agrupada no crece de forma continua porque en cada plazo entran cohortes '
                'distintas. Litio tras el episodio único (registro danés): HR de no respuesta 0,75 (0,67–0,84).', x1)


rehacer('kess18', _fig_kess18, 'Recurrencia tras un único episodio maníaco o mixto (P1146)')


# ================================================================== tsub20
def _fig_tsub20(it, x0, t0, x1, t1, cap, ext):
    fr = [FR('Peor función social', 6.95, 5.89, 8.20, RED), FR('Alcohol o sustancias', 2.22, 1.43, 3.45, RED),
          FR('Desempleo', 1.59, 1.28, 1.98, RED), FR('Ciclación rápida', 1.56, 1.12, 2.16, RED),
          FR('No tomar litio', 1.49, 1.24, 1.79, RED), FR('Sexo femenino', 1.36, 1.14, 1.64, RED),
          FR('Tomar antidepresivos', 1.25, 1.04, 1.51, OCHRE)]
    y = P_forest(it, x0, x1, t0 + 2, 'Factores independientes de no remisión: OR (IC 95 %, tabla 4)', fr, 0.8, 10,
                 [1, 2, 5, 10], lw=170, pitch=18.0, rpad=110)
    segs = [('Remisión 41,8 %', 41.8, TEAL), ('Depresión 40,3 %', 40.3, BLUE), ('Mixto 9,6 %', 9.6, PURPLE),
            ('Manía o hipomanía 8,3 %', 8.3, RED)]
    y = P_stack(it, x0, x1, y + 20, 'Estado transversal de 3.130 pacientes ambulatorios (MUSUBI, 2016)', segs, h=24)
    return note(it, x0, y + 14, 'Como comparación, el estudio colaborativo del NIMH (Judd 2002): semanas eutímicas, 52,9 % '
                'en el TB I y 46,1 % en el TB II; semanas deprimidas, 31,9 y 50,3 %.', x1)


rehacer('tsub20', _fig_tsub20, 'Quién no remite: 3.130 pacientes ambulatorios en Japón (P1149)')


# ================================================================== elma06
def _fig_elma06(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Viraje', RED), ('Remisión al año sin viraje', TEAL)]
    rows = [('Venlafaxina', [15.1, 17.9], ['15,1 %', '17,9 %']), ('Sertralina', [6.7, 27.4], ['6,7 %', '27,4 %']),
            ('Bupropión', [5.4, 38.1], ['5,4 %', '38,1 %'])]
    y = P_gbars(it, x0, x1, t0 + 2, 'Antidepresivo añadido al eutimizante, red Stanley (P1150)', s2, rows, 0, 50,
                [0, 10, 20, 30, 40, 50], lw=150, rpad=60, pitch=26.0, bh=9.0, fmt=lambda v: '%d %%' % v)
    y = note(it, x0, y + 4, 'Respuesta aguda con los tres, del 53,2 al 59,7 %. Continuar frente a retirar: recaída del 35–36 % '
             'frente al 68–70 %, en un análisis no aleatorizado.', x1, col=INK)
    lr = [('Tricíclicos', 10.0, RED, '10 %'), ('Otros antidepresivos', 3.2, OCHRE, '3,2 %'),
          ('Todos los antidepresivos', 3.8, OCHRE, '3,8 %'), ('«Placebo»', 4.7, GRAY, '4,7 %')]
    y = P_lolli(it, x0, x1, y + 14, 'Viraje a la manía en ensayos aleatorizados, % (Gijsman 2004)', lr, 0, 15,
                [0, 5, 10, 15], suffix=' %', lw=150, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, 'Depresión bipolar aguda con antidepresivo: OR 1,86 (1,49–2,30). En STEP-BD, las recaídas a '
                'depresión (34,7 %) superaron a las maníacas (13,8 %). ' + ext[0]['note'], x1)


rehacer('elma06', _fig_elma06, 'Depresión crónica en el TB y antidepresivos mantenidos (P1150)')


# ================================================================== subsyn08
def _fig_subsyn08(it, x0, t0, x1, t1, cap, ext):
    lr = [('TDM (58)', 3.4, BLUE, '3,4'), ('TB II (56)', 2.3, PURPLE, '2,3'), ('TB I (62)', 2.2, RED, '2,2'),
          ('Sanos (60)', 1.2, GRAY, '1,2')]
    y = P_lolli(it, x0, x1, t0 + 2, 'HDRS-17 media en la remisión (umbral de remisión: 8 o menos)', lr, 0, 8,
                [0, 2, 4, 6, 8], lw=150, pitch=19.0, rpad=60)
    y = note(it, x0, y + 8, 'TDM frente a TB, p 0,006; TB frente a sanos, p 0,001.', x1)
    s2 = [('Edad de inicio, años', NAVY), ('Evolución, años', TEAL)]
    rows = [('TB I', [25.0, 15.4], ['25,0', '15,4']), ('TB II', [28.4, 15.6], ['28,4', '15,6']),
            ('TDM', [40.4, 10.4], ['40,4', '10,4'])]
    y = P_gbars(it, x0, x1, y + 14, 'Características de los grupos (tabla 1)', s2, rows, 0, 50, [0, 10, 20, 30, 40, 50],
                lw=150, rpad=60, pitch=24.0, bh=8.5, fmt=lambda v: '%d' % v)
    return note(it, x0, y + 4, 'Frente al TDM, no tener ansiedad somática hizo unas cinco veces más probable el TB II '
                '(OR 0,20); en el TB I, también no tener ánimo deprimido (OR 0,27). ' + ext[0]['note'], x1)


rehacer('subsyn08', _fig_subsyn08, 'Síntomas subumbral en la remisión: TB frente a TDM (P1056)')


# ================================================================== bpnosyouth
def _fig_bpnosyouth(it, x0, t0, x1, t1, cap, ext):
    segs = [('Conversión a TB I 23 %', 23, RED), ('Solo a TB II 22 %', 22, PURPLE), ('Sin conversión 55 %', 55, GRAY)]
    y = P_stack(it, x0, x1, t0 + 2, 'Destino de los 140 jóvenes con TB no especificado en unos cinco años (P958)', segs,
                h=24)
    y = note(it, x0, y + 14, 'Mediana hasta la conversión, 58 semanas: 39,5 hasta el TB I y 117,5 hasta el TB II.', x1,
             col=INK)
    fr = [FR('Antecedente familiar de manía o hipomanía', 3.08, col=RED), FR('Hospitalización previa', 2.48, col=RED),
          FR('Pico hipomaníaco mayor en el seguimiento', 1.45, col=RED), FR('Psicosis basal', 0.29, col=TEAL)]
    y = P_forest(it, x0, x1, y + 14, 'Predictores de conversión: HR', fr, 0.2, 5, [0.2, 0.5, 1, 2, 5], lw=230,
                 pitch=18.0, rpad=70)
    lr = [('Algún episodio DSM-IV', 76, NAVY, '76 %'), ('Episodio depresivo mayor', 57, BLUE, '57 %'),
          ('Hipomanía', 39, PURPLE, '39 %'), ('Manía o episodio mixto', 26, RED, '26 %')]
    y = P_lolli(it, x0, x1, y + 18, 'Episodios durante el seguimiento, %', lr, 0, 100, [0, 25, 50, 75, 100], suffix=' %',
                lw=230, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'] + ' Acuerdo diagnóstico, kappa 0,74.', x1)


rehacer('bpnosyouth', _fig_bpnosyouth, 'TB no especificado en jóvenes: cinco años de seguimiento (P958)')


# ================================================================== oqu13
def _fig_oqu13(it, x0, t0, x1, t1, cap, ext):
    ser = [('Cualquier trastorno afectivo', NAVY, 'sq', True), ('Trastorno bipolar', RED, 'o', True)]
    rows = [('Progenitor bipolar (frente a unipolar)', [(0.92, 0.58, 1.47, '0,92'), (1.53, 0.51, 4.61, '1,53')]),
            ('Abuso sexual del hijo', [(2.09, None, None, '2,09'), (6.03, 2.08, 17.45, '6,03')]),
            ('Agresividad impulsiva del hijo', [(1.75, None, None, '1,75'), (2.02, None, None, '2,02')]),
            ('Sexo femenino del hijo', [(1.64, None, None, '1,64'), None])]
    y = P_pforest(it, x0, x1, t0 + 2, 'Qué predijo el trastorno del hijo: HR (tabla de Cox con fragilidad)', ser, rows,
                  0.4, 20, [0.5, 1, 2, 5, 10, 20], lw=200, pitch=28.0, rpad=150, d=('menos riesgo', 'más riesgo'))
    return note(it, x0, y + 8, 'Cada año de retraso en el inicio del trastorno del progenitor: HR 0,98 para el trastorno '
                'afectivo del hijo. ' + ext[0]['note'], x1)


rehacer('oqu13', _fig_oqu13, 'Padres bipolares o unipolares: el riesgo afectivo de los hijos (P1080)')


# ================================================================== diler17
def _fig_diler17(it, x0, t0, x1, t1, cap, ext):
    fr = [FR('Distraibilidad', 37.8, col=RED, txt='37,8 · c 0,81'), FR('Habla acelerada', 28.9, col=RED, txt='28,9 · c 0,81'),
          FR('Autolesiones no suicidas', 17.2, col=RED, txt='17,2 · c 0,75'),
          FR('Reactividad del ánimo', 9.7, col=RED, txt='9,7 · c 0,74'),
          FR('Dolores físicos', 0.1, col=BLUE, txt='0,1'), FR('Irritabilidad depresiva', 0.1, col=BLUE, txt='0,1')]
    y = P_forest(it, x0, x1, t0 + 2, 'Síntomas que separan la depresión bipolar de la unipolar: OR', fr, 0.05, 50,
                 [0.05, 0.1, 0.5, 1, 5, 10, 50], lw=170, pitch=18.0, rpad=110, d=('más unipolar', 'más bipolar'))
    s2 = S2('Bipolar (30)', 'Unipolar (59)', RED, BLUE)
    rows = [('Ansiedad', [63, 26], '63 y 26 %'), ('TDAH', [53.3, 10.3], '53,3 y 10,3 %'),
            ('Familiares con manía', [50, 17], '50 y 17 %'), ('Síntomas psicóticos', [40.0, 8.6], '40,0 y 8,6 %')]
    y = P_multi(it, x0, x1, y + 14, 'Frecuencias en los dos grupos, % (tabla 1)', s2, rows, 0, 100, [0, 25, 50, 75, 100],
                suffix=' %', lw=170, rpad=100, pitch=18.0)
    return note(it, x0, y + 8, 'Síntomas maníacos subumbral: 8,4 frente a 1,7 de media. ' + ext[0]['note'], x1)


rehacer('diler17', _fig_diler17, 'Depresión bipolar o unipolar en la juventud: qué las separa (P1081)')


# ================================================================== vinb17
def _fig_vinb17(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('TB II (181)', 'TB I (163)', PURPLE, RED)
    rows = [('Mujeres', [74, 58], '74 y 58 %'), ('Alguna vez ingresados', [53, 85], '53 y 85 %'),
            ('FAST > 11 (deterioro)', [80, 60], '80 y 60 %'), ('SAPAS > 3', [70, 49], '70 y 49 %'),
            ('Litio', [24, 53], '24 y 53 %'), ('Lamotrigina', [37, 16], '37 y 16 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'TB I y TB II al inicio de la enfermedad, %', s2, rows, 0, 100, [0, 25, 50, 75, 100],
                suffix=' %', lw=170, rpad=90, pitch=17.0)
    rows2 = [('FAST total', [25.3, 17.5], '25,3 y 17,5'), ('Laboral', [6.9, 6.0], '6,9 y 6,0 (ns)'),
             ('Cognición', [6.6, 4.6], '6,6 y 4,6'), ('Relaciones', [5.0, 3.0], '5,0 y 3,0'),
             ('Autonomía', [3.1, 2.1], '3,1 y 2,1')]
    y = P_multi(it, x0, x1, y + 16, 'FAST, total y por dominio: más puntuación, peor función', s2, rows2, 0, 30,
                [0, 5, 10, 15, 20, 25, 30], lw=170, rpad=90, pitch=17.0)
    return note(it, x0, y + 8, 'Ajustando por edad, sexo y HDRS (8,0 en el TB I y 10,4 en el TB II), el TB II sigue asociado '
                'a peor FAST (B 4,99), a FAST > 11 (OR 2,2) y a trastorno de la personalidad (OR 2,80).', x1, col=INK)


rehacer('vinb17', _fig_vinb17, 'TB II frente a TB I en los estadios tempranos (P1168)')


# ================================================================== gwasirr
def _fig_gwasirr(it, x0, t0, x1, t1, cap, ext):
    sig = [('13q31 (rs17079247) · irr./resto', 7.3e-8, '—', RED), ('13q31 · irr./euf.', 2.1e-7, '2,39', RED),
           ('13q31 · irr./control', 4e-7, '2,31', RED), ('13q31 · GAIN y TGEN, irr./euf.', 7.7e-6, '1,75', OCHRE),
           ('GRIA3 (Xq25) · irr./euf.', 1e-5, '1,99', NAVY), ('GABRG1 (4p12) · irr./control', 1.3e-5, '3,45', NAVY)]
    ps = {7.3e-8: '7,3 × 10⁻⁸', 2.1e-7: '2,1 × 10⁻⁷', 4e-7: '4 × 10⁻⁷', 7.7e-6: '7,7 × 10⁻⁶', 1e-5: '1 × 10⁻⁵',
          1.3e-5: '1,3 × 10⁻⁵'}
    head(it, x0, t0 + 2, 'Señales de asociación en GAIN: −log10 p y OR (P1029)')
    lx, a0, a1 = x0 + 200, x0 + 212, x1 - 140
    X = scale(a0, a1, 3, 9)
    top, pitch = t0 + 32, 18.0
    bot = top + pitch * (len(sig) - 1) + 12
    grid(it, X, [3, 4, 5, 6, 7, 8, 9], top - 16, bot, fmt=lambda v: '%d' % v)
    gx = X(-math.log10(5e-8))
    it.append(line_top(gx, top - 16, gx, bot, stroke=RED, lw=1.2, dash=[4, 3]))
    ctext(it, gx, top - 20, 'significación genómica (5 × 10⁻⁸)', 'Roboto-Medium', 8.2, RED)
    for k, (lab, p, orr, col) in enumerate(sig):
        y = top + k * pitch
        v = -math.log10(p)
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.2, INK)
        it.append(line_top(X(3), y, X(v), y, stroke=col, lw=2.2))
        mark(it, X(v), y, col, 'o', True, r=4.8)
        it.append(text(a1 + 12, y + 3.3, 'p ' + ps[p], 'Roboto-Medium', 8.6, col))
        it.append(text(a1 + 88, y + 3.3, 'OR ' + orr, 'Roboto-Medium', 8.6, col))
    y = bot + 14
    y = note(it, x0, y + 8, 'Ninguna señal alcanzó la significación genómica; la réplica en TGEN (121 irritables) dio OR 1,3, '
             'en la misma dirección. Heredabilidad de la manía irritable en 569 familias: 32,6 ± 4,8 %.', x1, col=INK)
    s2 = S2('Casos aislados', 'Familias', NAVY, GRAY)
    rows = [('Psicosis', [72.1, 61.8], '72,1 y 61,8 %'), ('Ciclación rápida', [63.9, 50.9], '63,9 y 50,9 %'),
            ('TOC', [12.6, 6.6], '12,6 y 6,6 %')]
    y = P_multi(it, x0, x1, y + 14, 'Comorbilidad en casos aislados frente a familiares, % (tabla 2)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=200, rpad=100, pitch=17.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('gwasirr', _fig_gwasirr, 'Manía irritable frente a eufórica: un GWAS (P1029)')


# ================================================================== jones23
def _fig_jones23(it, x0, t0, x1, t1, cap, ext):
    fr = [FR('Retardo motor (ítem 23)', 2.33, 1.58, 3.43, RED), FR('Hipersomnia (ítem 14)', 2.20, 1.12, 4.36, RED),
          FR('Agrupación de energía', 1.82, 1.39, 2.39, RED), FR('Síntomas gastrointestinales', 2.11, col=RED),
          FR('Ansia de carbohidratos', 1.72, col=RED), FR('Fatigabilidad', 1.51, col=RED), FR('Anhedonia', 1.41, col=RED),
          FR('Insomnio medio', 0.61, col=TEAL), FR('Suicidalidad (ítem 18)', 0.68, 0.51, 0.90, TEAL),
          FR('Tomar una benzodiacepina', 2.70, col=OCHRE), FR('Tomar un antipsicótico', 0.39, col=OCHRE)]
    y = P_forest(it, x0, x1, t0 + 2, 'Inflamación de bajo grado (PCR > 3 mg/l): OR ajustada (P1096)', fr, 0.3, 5,
                 [0.3, 0.5, 1, 2, 5], lw=190, pitch=15.0, rpad=110, d=('menos con PCR alta', 'más con PCR alta'))
    s2 = S2('PCR mayor de 3 (168)', 'Hasta 3 (69)', RED, GRAY)
    rows = [('Retardo motor', [1.21, 0.46], '1,21 y 0,46'), ('Hipersomnia', [0.32, 0.09], '0,32 y 0,09'),
            ('Suicidalidad', [1.13, 1.64], '1,13 y 1,64')]
    y = P_multi(it, x0, x1, y + 12, 'Media del ítem de la HDRS-24 según la PCR (tabla 2)', s2, rows, 0, 2,
                [0, 0.5, 1, 1.5, 2], lw=190, rpad=100, pitch=16.0)
    return note(it, x0, y + 8, 'Diferencias con p de 0,001 o menos, 0,019 y 0,002. Ajuste por IMC, nivel socioeconómico, '
                'edad y sexo.', x1)


rehacer('jones23', _fig_jones23, 'Inflamación y fenotipo de la depresión bipolar en Pakistán (P1096)')
