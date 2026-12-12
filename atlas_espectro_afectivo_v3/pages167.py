"""Atlas v4.89 · rediseño de láminas del molde antiguo (VIII): depresión mixta, escalas de cribado y de manía, y
pistas de bipolaridad en la depresión.

Usa el mecanismo de pages159 y los paneles de pages160 a pages166, y añade un intervalo sin punto central y unas curvas
por punto de corte. Las cifras y los textos son los de la tabla, las barras y la ficha de cada lámina, que proceden del
mismo texto completo.
"""
from pages159 import rehacer, head, rtext, scale, grid, mark, note  # noqa: F401
from pages160 import P_multi, P_stack, P_lolli  # noqa: F401
from pages161 import P_gbars, P_matrix  # noqa: F401
from pages163 import P_list
from pages164 import P_chips2
from pages41 import ctext
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, INFOFILL  # noqa: F401


# ------------------------------------------------------------------ paneles nuevos
def P_span(it, x0, x1, b, title, rows, lo, hi, ticks, suffix='', lw=170, pitch=24.0, rpad=110):
    """Intervalos sin punto central, con una marca opcional. rows: (etiqueta, min, max, marca o None, color, texto)."""
    head(it, x0, b, title)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi)
    top = b + 30
    bot = top + pitch * (len(rows) - 1) + 14
    grid(it, X, ticks, top - 16, bot, suffix=suffix)
    for k, (lab, mn, mx, mk, col, s) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        it.append(rect_top(X(mn), y - 6, X(mx), y + 6, 3, fill=INFOFILL, stroke=col, lw=1.2))
        if mk is not None:
            mark(it, X(mk), y, col, 'o', True, r=4.6)
        it.append(text(a1 + 12, y + 3.3, s, 'Roboto-Medium', 8.8, col))
    return bot + 14


def P_lines(it, x0, x1, b, title, xs, series, xlo, xhi, xticks, ylo, yhi, yticks, h=150, lw=40, rpad=110, xlab='',
            ylabfmt=None, xticklabels=None):
    """Curvas sobre un eje continuo. series: (nombre, color, [valores en xs])."""
    head(it, x0, b, title)
    a0, a1 = x0 + lw, x1 - rpad
    X = scale(a0, a1, xlo, xhi)
    top, bot = b + 16, b + 16 + h
    Yv = lambda v: bot - (v - ylo) / float(yhi - ylo) * h  # noqa: E731
    for t in yticks:
        it.append(line_top(a0, Yv(t), a1, Yv(t), stroke=INFOFILL if t != ylo else GRAY, lw=0.55 if t != ylo else 0.8))
        rtext(it, a0 - 6, Yv(t) + 3, ylabfmt(t) if ylabfmt else ('%g' % t).replace('.', ','), 'Roboto-Regular', 8.6, GRAY)
    for i, t in enumerate(xticks):
        it.append(line_top(X(t), top, X(t), bot, stroke=INFOFILL, lw=0.55))
        ctext(it, X(t), bot + 12, xticklabels[i] if xticklabels else ('%g' % t).replace('.', ','), 'Roboto-Regular',
              8.8, GRAY)
    if xlab:
        ctext(it, (a0 + a1) / 2, bot + 25, xlab, 'Roboto-Regular', 8.8, GRAY)
    ends = []
    for nm, col, vals in series:
        pts = [(X(x), Yv(v)) for x, v in zip(xs, vals)]
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            it.append(line_top(xa, ya, xb, yb, stroke=col, lw=1.8))
        for (xa, ya) in pts:
            mark(it, xa, ya, col, 'o', True, r=3.2)
        ends.append([pts[-1][1], nm, col])
    ends.sort(key=lambda e: e[0])
    for i in range(1, len(ends)):  # separa los rótulos finales que coinciden
        ends[i][0] = max(ends[i][0], ends[i - 1][0] + 11)
    for ye, nm, col in ends:
        it.append(text(a1 + 10, ye + 3, nm, 'Roboto-Medium', 9.0, col))
    return bot + (32 if xlab else 18)


# ================================================================== daia22
def _fig_daia22(it, x0, t0, x1, t1, cap, ext):
    s3 = [('TDM', BLUE, 'o', True), ('TB II', PURPLE, 'o', True), ('TB I', RED, 'o', True)]
    rows = [('Distraibilidad', [93.0, 70.0, 94.1], '93,0 · 70,0 · 94,1'), ('Ansiedad', [83.7, 53.3, 82.3], '83,7 · 53,3 · 82,3'),
            ('Agitación', [34.8, 23.3, 23.5], '34,8 · 23,3 · 23,5'), ('Irritabilidad', [9.3, 20.0, 17.6], '9,3 · 20,0 · 17,6')]
    y = P_multi(it, x0, x1, t0 + 2, 'Frecuencia de cada DAIA por diagnóstico en la depresión mixta, % (P1057, tabla 1)', s3,
                rows, 0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=150, rpad=130, pitch=20.0, legrow=True, legx=x0 + 160)
    lr = [('Ansiedad', 3.12, PURPLE, '3,12'), ('Irritabilidad', 2.41, PURPLE, '2,41'), ('Agitación', 1.79, PURPLE, '1,79'),
          ('Distraibilidad', 1.45, PURPLE, '1,45'), ('Tres o cuatro DAIA, muestra total', 3.57, NAVY, '3,57'),
          ('Dos DAIA, solo bipolares', 3.75, RED, '3,75')]
    y = P_lolli(it, x0, x1, y + 20, 'Puntos de YMRS asociados a los DAIA (P1057)', lr, 0, 4, [0, 1, 2, 3, 4], lw=220,
                pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('daia22', _fig_daia22, 'DAIA y gravedad de la depresión mixta (P1057)')


# ================================================================== benazzi04
def _fig_benazzi04(it, x0, t0, x1, t1, cap, ext):
    lr = [('Tensión y pensamientos agolpados', 38.6, PURPLE, '38,6 %'), ('Tensión y agitación', 15.4, RED, '15,4 %'),
          ('Agitación y pensamientos', 15.1, OCHRE, '15,1 %'), ('Los tres signos', 12.5, NAVY, '12,5 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Depresión mixta según la combinación de signos, 336 ambulatorios (P1063)', lr, 0, 50,
                [0, 10, 20, 30, 40, 50], suffix=' %', lw=210, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    s3 = [('T + P', PURPLE, 'o', True), ('T + A', RED, 'o', True), ('A + P', OCHRE, 'o', True)]
    rows = [('Distraibilidad', [73.8, 76.9, 82.3], '73,8 · 76,9 · 82,3'),
            ('Más locuacidad', [24.6, 42.3, 41.1], '24,6 · 42,3 · 41,1'),
            ('Conductas de riesgo', [15.3, 17.3, 15.6], '15,3 · 17,3 · 15,6'),
            ('Más actividad dirigida', [3.0, 3.8, 5.8], '3,0 · 3,8 · 5,8')]
    y = P_multi(it, x0, x1, y + 20, 'Síntomas B en cada par, % (T tensión, A agitación, P pensamientos; P1063)', s3, rows,
                0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=210, rpad=130, pitch=19.0, legrow=True, legx=x0 + 220)
    return y


rehacer('benazzi04', _fig_benazzi04, 'Depresión mixta según Koukopoulos en ambulatorios (P1063)')


# ================================================================== benazzi07
def _fig_benazzi07(it, x0, t0, x1, t1, cap, ext):
    rows = [('TB I', 0, 2.4, None, RED, '0–2,4 %'), ('TB II', 0.3, 4.8, None, PURPLE, '0,3–4,8 %'),
            ('Ciclotimia', 0.5, 6.3, None, OCHRE, '0,5–6,3 %'),
            ('Espectro bipolar', 0.8, 13.5, 5.0, NAVY, '0,8–13,5 % (≈ 5 %)')]
    y = P_span(it, x0, x1, t0 + 2, 'Prevalencia comunitaria: intervalo de los estudios (P1064)', rows, 0, 15,
               [0, 5, 10, 15], suffix=' %', lw=150, pitch=22.0, rpad=130)
    y = note(it, x0, y + 14, 'El punto marca el valor más probable del espectro según el autor. Depresión mixta: del 20 al 70 % '
             'de las depresiones, según el contexto, el método y la definición.', x1)
    rows = [('Origen', 'Transición en el ciclado o episodio independiente.', PURPLE),
            ('Forma', 'Con agitación psicomotora (depresión agitada).', PURPLE),
            ('Fármaco', 'Asociada a antidepresivos.', PURPLE),
            ('Diagnóstico', 'En el TB I, en el TB II o en el TDM.', PURPLE)]
    return P_list(it, x0, x1, y + 16, 'Especificadores propuestos para la depresión mixta (P1064, panel 2)', rows, lw=120,
                  gap=5.0)


rehacer('benazzi07', _fig_benazzi07, 'TB II y depresión mixta: prevalencias y especificadores (P1064)')


# ================================================================== kim16
def _fig_kim16(it, x0, t0, x1, t1, cap, ext):
    lr = [('Uno o más síntomas', 34.6, PURPLE, '34,6 % (53)'), ('Dos o más síntomas', 15.0, PURPLE, '15,0 % (23)'),
          ('Tres o más (DSM-5)', 7.2, NAVY, '7,2 % (11)')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Depresión mixta en 153 bipolares deprimidos según el umbral (P1066)', lr, 0, 40,
                [0, 10, 20, 30, 40], suffix=' %', lw=180, pitch=18.0, rpad=90)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    s2 = [('Mixta (53)', PURPLE, 'o', True), ('Pura (100)', BLUE, 'o', False)]
    rows = [('Trastorno de ansiedad en la vida', [86.8, 72.0], '86,8 y 72,0'),
            ('Irritabilidad actual', [75.5, 44.0], '75,5 y 44,0'), ('Antidepresivo actual', [30.2, 52.0], '30,2 y 52,0'),
            ('Ciclación rápida en el último año', [40.4, 23.2], '40,4 y 23,2')]
    return P_multi(it, x0, x1, y + 20, 'Mixta frente a pura con un síntoma o más, % (P1066, tabla 1)', s2, rows, 0, 100,
                   [0, 25, 50, 75, 100], suffix=' %', lw=210, rpad=90, pitch=20.0, legrow=True, legx=x0 + 220)


rehacer('kim16', _fig_kim16, 'Depresión mixta: tres umbrales de síntomas no solapados (P1066)')


# ================================================================== dils05
def _fig_dils05(it, x0, t0, x1, t1, cap, ext):
    segs = [('Bipolares mixtos 82 (33,2 %)', 33.2, PURPLE), ('No mixtos 18', 7.3, RED),
            ('Depresión mayor 147 (59,5 %)', 59.5, BLUE)]
    y = P_stack(it, x0, x1, t0 + 2, '247 adolescentes con un episodio depresivo mayor (P1070)', segs, h=24)
    s3 = [('Chicos (46)', BLUE, 'o', True), ('Chicas (36)', RED, 'o', True), ('Total (82)', NAVY, 'sq', False)]
    rows = [('Ideación suicida', [52.2, 86.1, 67.1], '52,2 · 86,1 · 67,1'),
            ('Autolesiones', [28.3, 80.6, 51.2], '28,3 · 80,6 · 51,2'),
            ('Rasgos psicóticos', [58.7, 50.0, 54.9], '58,7 · 50,0 · 54,9'),
            ('Historia familiar de TB', [28.3, 36.1, 31.7], '28,3 · 36,1 · 31,7')]
    y = P_multi(it, x0, x1, y + 16, 'Los 82 adolescentes en estado mixto, por sexo, % (P1070)', s3, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, rpad=130, pitch=24.0, legrow=True, legx=x0 + 180)
    return note(it, x0, y + 8, ext[0]['note'] + ' Porcentajes de la barra calculados sobre los 247.', x1)


rehacer('dils05', _fig_dils05, 'Estados mixtos en adolescentes bipolares deprimidos (P1070)')


# ================================================================== fagmix
def _fig_fagmix(it, x0, t0, x1, t1, cap, ext):
    lr = [('Corea, DSM-IV-TR', 6.0, GRAY, '6,0 %'), ('Corea, DSM-5', 19.6, PURPLE, '19,6 %'),
          ('BRIDGE-II-MIX, DSM-5', 7.5, GRAY, '7,5 %'), ('BRIDGE-II-MIX, investigación', 29.1, PURPLE, '29,1 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Prevalencia de lo mixto según la definición (P974, P35)', lr, 0, 40,
                [0, 10, 20, 30, 40], suffix=' %', lw=200, pitch=17.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    s2 = [('Mixto', PURPLE, 'o', True), ('Depresión bipolar', BLUE, 'o', False)]
    rows = [('Respuesta global (CGI ≤ 2)', [76.0, 67.4], '76,0 y 67,4'),
            ('Remisión global (CGI ≤ 1)', [34.8, 41.3], '34,8 y 41,3'),
            ('Respuesta HAM-D (≥ 50 %)', [66.0, 69.6], '66,0 y 69,6'), ('Remisión HAM-D (≤ 8)', [30.0, 26.1], '30,0 y 26,1')]
    y = P_multi(it, x0, x1, y + 20, 'TEC en estados mixtos frente a depresión bipolar, % (Medda 2010, citado en P974)', s2,
                rows, 0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=200, rpad=90, pitch=18.0, legrow=True,
                legx=x0 + 210)
    return note(it, x0, y + 8, 'Devanand 2000: 9,3 frente a 7,1 sesiones y 30,0 frente a 9,0 días de hospitalización.', x1)


rehacer('fagmix', _fig_fagmix, 'Estados mixtos: prevalencia según la definición y respuesta a la TEC (P974)')


# ================================================================== troger26
def _fig_troger26(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Alfa, inicio', NAVY, 'sq', True), ('Alfa, 3 meses', NAVY, 'sq', False), ('Test-retest (rs)', RED, 'o', True)]
    rows = [('MDQ', [0.531, 0.647, 0.582], '0,531 · 0,647 · 0,582'), ('HCL-32', [0.815, 0.815, 0.725], '0,815 · 0,815 · 0,725')]
    y = P_multi(it, x0, x1, t0 + 2, 'Consistencia y estabilidad de cada escala; la línea marca el umbral de 0,7 (P980)', s3,
                rows, 0.4, 1, [0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1], lw=90, rpad=140, pitch=26.0, legrow=True, legx=x0 + 100,
                ref=0.7)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Umbral de cribado', '7 o más', '14 o más'), ('Media inicial (DE)', '11,8 (1,4)', '25,6 (4,3)'),
            ('Supera el umbral a 3 meses', '99 %', '98,8 %')]
    return P_matrix(it, x0, x1, y + 16, 'Las dos escalas en la misma muestra de 331 bipolares (P980, tablas 2 y 3)',
                    ('MDQ', NAVY), ('HCL-32', RED), rows, lw=170, pitch=27.0)


rehacer('troger26', _fig_troger26, 'MDQ y HCL-32: fiabilidad a tres meses en pacientes con TB (P980)')


# ================================================================== hcl32es
def _fig_hcl32es(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Total', NAVY, 'sq', True), ('Factor 1: energía-actividad', RED, 'o', True),
          ('Factor 2: desinhibición-riesgo', OCHRE, 'o', True)]
    rows = [('TB I (62)', [21.2, 11.9, 6.7], 'total 21,2 (DE 5,6)'), ('TB II (55)', [19.3, 11.5, 5.6], 'total 19,3 (DE 6,2)'),
            ('Depresión mayor (57)', [8.6, 5.8, 2.2], 'total 8,6 (DE 6,6)'), ('Controles (60)', [6.6, 5.2, 0.8],
                                                                             'total 6,6 (DE 6,1)')]
    y = P_multi(it, x0, x1, t0 + 2, 'Respuestas afirmativas y factores por grupo, media (P1014, tablas 2 y 4)', s3, rows, 0,
                25, [0, 5, 10, 15, 20, 25], lw=150, rpad=130, pitch=20.0, legrow=True, legx=x0 + 100)
    lr = [('Sensibilidad, 14 o más', 0.85, RED, '0,85'), ('Especificidad, 14 o más', 0.79, BLUE, '0,79'),
          ('Especificidad, 15 o más', 0.83, BLUE, '0,83'), ('Sensibilidad para el TB II', 0.78, PURPLE, '0,78')]
    y = P_lolli(it, x0, x1, y + 20, 'HCL-32 española: sensibilidad y especificidad (P1014; AUC 0,92)', lr, 0, 1,
                [0, 0.25, 0.5, 0.75, 1], lw=190, pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'] + ' MDQ, IC 95 %: sensibilidad de 0,51 a 0,69 y especificidad de 0,94 a 0,99.',
                x1)


rehacer('hcl32es', _fig_hcl32es, 'HCL-32 en español frente al MDQ: estudio EDHIPO (P1014)')


# ================================================================== msrs71
def _fig_msrs71(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Factor de manía', RED), ('Factor de psicosis', PURPLE)]
    rows = [('TB, maníaco o mixto (32)', [22.59, 5.31], ['22,59', '5,31']),
            ('Esquizoafectivo (14)', [8.71, 9.00], ['8,71', '9,00']),
            ('Esquizofrenia (24)', [4.13, 8.92], ['4,13', '8,92']), ('Depresión mayor (26)', [2.77, 1.12], ['2,77', '1,12'])]
    y = P_gbars(it, x0, x1, t0 + 2, 'CARS-M: factores por diagnóstico, media basal (P1012, tabla 3)', s2, rows, 0, 25,
                [0, 5, 10, 15, 20, 25], lw=180, rpad=50, pitch=26.0, bh=9.0)
    lr = [('Distraibilidad', 0.928, RED, '0,93'), ('Mal juicio', 0.924, RED, '0,92'),
          ('Saltar de un tema a otro', 0.922, RED, '0,92'), ('Discute', 0.916, RED, '0,92'),
          ('Parece alegre', 0.598, OCHRE, '0,60'), ('Descuido del aseo', 0.217, GRAY, '0,22')]
    y = P_lolli(it, x0, x1, y + 12, 'MSRS: correlación de cada ítem con la escala global de los psiquiatras, r (P1011)', lr,
                0, 1, [0, 0.25, 0.5, 0.75, 1], lw=180, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('msrs71', _fig_msrs71, 'De la planta a la entrevista: MSRS (1971) y CARS-M (1994) (P1011, P1012)')


# ================================================================== ymrs25
def _fig_ymrs25(it, x0, t0, x1, t1, cap, ext):
    xs = [10, 20, 22, 25, 30, 40]
    ser = [('Sensibilidad', RED, [0.993, 0.906, 0.855, 0.750, 0.535, 0.156]),
           ('Especificidad', BLUE, [0.088, 0.515, 0.600, 0.761, 0.907, 0.998]),
           ('VPP', PURPLE, [0.631, 0.746, 0.771, 0.832, 0.900, 0.994]),
           ('VPN', TEAL, [0.889, 0.776, 0.725, 0.659, 0.554, 0.429])]
    y = P_lines(it, x0, x1, t0 + 2, 'Rendimiento de cada punto de corte de la YMRS frente a una CGI-BP de 5 o más (P1013)', xs,
                ser, 10, 40, [10, 20, 22, 25, 30, 40], 0, 1, [0, 0.25, 0.5, 0.75, 1], h=140, lw=40, rpad=100,
                xlab='Punto de corte de la YMRS')
    y = note(it, x0, y + 2, 'Con 25, sensibilidad 0,750 y especificidad 0,761; área bajo la curva de 0,833.', x1)
    lr = [('CGI-BP de manía < 5 (1.247)', 19.6, OCHRE, '19,6'), ('CGI-BP de manía 5 o más (2.008)', 30.7, RED, '30,7'),
          ('Toda la cohorte, basal', 26.4, NAVY, '26,4'), ('Toda la cohorte, 12 semanas', 6.4, TEAL, '6,4')]
    y = P_lolli(it, x0, x1, y + 16, 'YMRS media según la gravedad global y a las 12 semanas (P1013)', lr, 0, 40,
                [0, 10, 20, 30, 40], lw=210, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('ymrs25', _fig_ymrs25, 'YMRS: umbral de gravedad en 3.255 manías de EMBLEM (P1013)')


# ================================================================== pradier21
def _fig_pradier21(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Sitio A', NAVY, 'o', True), ('Sitio B', TEAL, 'o', False)]
    rows = [('Total', [1.49, 1.14], '1,49 y 1,14'), ('Atención primaria', [1.22, 1.06], '1,22 y 1,06'),
            ('Psiquiatría', [4.20, 2.01], '4,20 y 2,01'), ('Hombres', [2.0, 1.4], '2,0 y 1,4'),
            ('Mujeres', [1.2, 1.0], '1,2 y 1,0')]
    y = P_multi(it, x0, x1, t0 + 2, 'Cambio a TB en tres meses según el subgrupo, % (P978, tabla 1)', s2, rows, 0, 5,
                [0, 1, 2, 3, 4, 5], suffix=' %', lw=170, rpad=90, pitch=19.0, legrow=True, legx=x0 + 180)
    y = note(it, x0, y + 8, 'Edad media de quienes cambiaron frente al total: 42 y 47 años en el sitio A; 43 y 48 en el B.', x1)
    lr = [('ISRS', 1.23, BLUE, '1,23 %'), ('IRSN', 1.93, RED, '1,93 %'), ('Otros', 1.73, OCHRE, '1,73 %')]
    y = P_lolli(it, x0, x1, y + 20, 'Cambio a TB en tres meses según el antidepresivo inicial (P978)', lr, 0, 2.5,
                [0, 0.5, 1, 1.5, 2, 2.5], suffix=' %', lw=170, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('pradier21', _fig_pradier21, 'De depresión a TB tras iniciar un antidepresivo: 67.807 adultos (P978)')


# ================================================================== mitch04
def _fig_mitch04(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Bipolares (83)', RED, 'o', True), ('Unipolares (904)', BLUE, 'o', False)]
    rows = [('DSM', [69, 37], '69 y 37'), ('CORE', [59, 33], '59 y 33'), ('Juicio clínico', [70, 29], '70 y 29')]
    y = P_multi(it, x0, x1, t0 + 2, 'Melancolía según el sistema, % (P1041)', s2, rows, 0, 100, [0, 25, 50, 75, 100],
                suffix=' %', lw=130, rpad=90, pitch=20.0, legrow=True, legx=x0 + 140)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Ánimo', 'Persistente, invariable, no reactivo', 'Llanto'),
            ('Síntomas', 'Inutilidad, anhedonia, inquietud subjetiva', 'Ansiedad; culpar a otros'),
            ('Sueño y cuerpo', 'Hipersomnia, parálisis plúmbea', 'Insomnio inicial'),
            ('Psicomotricidad', 'Latencia verbal, lentitud, cara inmóvil', 'Agitación: sin diferencias')]
    return P_matrix(it, x0, x1, y + 16, 'La firma de la depresión bipolar (P1041, tabla 2)', ('Más en el TB I', RED),
                    ('Más en la unipolar', BLUE), rows, lw=120, pitch=26.0)


rehacer('mitch04', _fig_mitch04, 'La «firma» de la depresión bipolar (P1041)')


# ================================================================== bowden05
def _fig_bowden05(it, x0, t0, x1, t1, cap, ext):
    lr = [('Bipolares tratados antes como unipolares', 40, RED, '≈ 40 %'),
          ('Depresión inicial tomada por unipolar', 33, RED, '33 %'),
          ('TB en EPIDEP, entrevista habitual', 28, GRAY, '28 %'),
          ('TB en EPIDEP, entrevista sistemática', 45, PURPLE, '45 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Infradiagnóstico y búsqueda activa (fuentes de P1042)', lr, 0, 50, [0, 10, 20, 30, 40, 50],
                suffix=' %', lw=240, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Familia', 'TB o respuesta al litio en primer grado; tres familiares o tres generaciones.', PURPLE),
            ('Curso', 'Inicio precoz y depresión posparto; inicio a los 18,1 frente a 25,6 años.', PURPLE),
            ('Episodio', 'Rasgos atípicos e hipomanía intradepresiva; depresión mixta en el TB II.', PURPLE),
            ('Temperamento', 'Labilidad habitual del ánimo; especificidad del 86 % para el TB II.', PURPLE)]
    return P_list(it, x0, x1, y + 16, 'Indicios de bipolaridad en la depresión y dato citado (P1042)', rows, lw=120, gap=5.0)


rehacer('bowden05', _fig_bowden05, 'Una depresión distinta: indicios e infradiagnóstico (P1042)')


# ================================================================== moto13
def _fig_moto13(it, x0, t0, x1, t1, cap, ext):
    s2 = [('TB', RED, 'o', True), ('TDM', BLUE, 'o', False)]
    rows = [('Falta de energía', [87, 69], '87 y 69'), ('Enlentecimiento psicomotor', [83, 52], '83 y 52 (p < 0,05)'),
            ('Sensibilidad interpersonal', [81, 65], '81 y 65 (n. s.)'),
            ('Autorreproche o inutilidad', [52, 29], '52 y 29 (p < 0,05)'),
            ('Insomnio de madrugada', [44, 67], '44 y 67 (p < 0,05)'), ('Hipersomnia', [27, 17], '27 y 17 (n. s.)'),
            ('Aumento de apetito', [25, 10], '25 y 10')]
    y = P_multi(it, x0, x1, t0 + 2, 'Indicadores presentes en cada grupo, % (P1043, tabla 3)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=200, rpad=130, pitch=22.0, legrow=True, legx=x0 + 210)
    return note(it, x0, y + 8, ext[0]['note'] + ' El insomnio de madrugada fue el único indicador más frecuente en la '
                'depresión unipolar.', x1)


rehacer('moto13', _fig_moto13, 'Ocho indicadores de bipolaridad en 104 deprimidos (P1043)')


# ================================================================== ramsley07
def _fig_ramsley07(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Sensibilidad', RED, 'o', True), ('Especificidad', BLUE, 'o', False)]
    rows = [('MDQ: ambulatorios psiquiátricos (2000)', [70, 90], '≈ 70 y ≈ 90'),
            ('MDQ: población general (2003)', [30, None], '≈ 30; especificidad algo mayor'),
            ('BSDS: TB I (2005)', [75, 85], '75 y 85'), ('BSDS: TB II (2005)', [79, 85], '79 y 85')]
    y = P_multi(it, x0, x1, t0 + 2, 'Rendimiento de los dos cuestionarios, % (validaciones citadas por P1046)', s2, rows, 0,
                100, [0, 25, 50, 75, 100], suffix=' %', lw=230, rpad=160, pitch=22.0, legrow=True, legx=x0 + 240)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    chips = [('tres matrimonios', OCHRE), ('tres antidepresivos fallidos', OCHRE), ('tres empleos a la vez', OCHRE),
             ('signo rojo: vestimenta u objetos llamativos', RED)]
    y = P_chips2(it, x0, x1, y + 16, 'Pistas de conducta: la «regla de tres» y el «signo rojo» de Akiskal (P777)', chips)
    lr = [('Toda la muestra (n 240)', 60, RED, '60 %; especificidad 0,40'), ('Solo TDM', 54, OCHRE, '54 %'),
          ('TDM con fobia social', 78, RED, '78 %; OR 2,41 (1,24 a 4,75)')]
    y = P_lolli(it, x0, x1, y + 12, 'BSDS ≥ 13 en jóvenes deprimidos sin TB: falsos positivos, % (P1375, 2025)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=230, pitch=15.0, rpad=160)
    return note(it, x0, y + 6, '15–25 años, sin TB ni psicosis; el 17 % puntuó más de 19 y ninguno viró a TB en 26 semanas. Sin '
                'grupo bipolar no pudo estimarse la sensibilidad.', x1)


rehacer('ramsley07', _fig_ramsley07, 'Pistas, regla de tres y cribado en atención primaria (P1046)')
