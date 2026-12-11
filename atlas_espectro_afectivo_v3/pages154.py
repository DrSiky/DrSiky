"""Atlas v4.76 · pronóstico y cognición, lote 3: predicción del inicio del TB (P1174–P1181).

Ocho láminas en el cap. 7, tras el glutamato prefrontal y la hipomanía (whit21): la conversión desde el riesgo clínico de TB
(P1174, 2023), la calculadora de riesgo en hijos de padres bipolares (P1175, 2017), el árbol de decisión de la cohorte LAMS
(P1176, 2014), el modelo conjunto de riesgo de psicosis y TB en las historias clínicas de Londres (P1177, 2025), la psiquiatría
infantojuvenil como sistema de alto riesgo (P1178, 2022), las trayectorias de ocho años de la cohorte COBY (P1179, 2014), la
calidad del sueño y el ánimo en adolescentes con TB (P1180, 2024) y el modelo de desregulación del sistema de aproximación
conductual (P1181, 2009).

Cada figura se elige según el dato: dispersión de la conversión por años, curvas de umbral, árbol de decisión, flujo del
modelo con gráfico de bosque y matriz de iconos, plano de riesgo y capacidad, barras apiladas de trayectorias, rejilla de
retardos cruzados y cadena de predictores. Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna
el atlas (I). No prescriptivo.
"""
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import para, ctext
from pages33 import arrow, dot
from pages34 import lforest, dumbbell
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153

PG = None
POS = {}
TAG = 'RIESGO · PREDICCIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _f(v, d=1):
    return ('%.*f' % (d, v)).replace('.', ',').replace('-', '−')


def _rtext(it, xr, base, s, font, size, col):
    it.append(text(xr - sw(s, font, size), base, s, font, size, col))


def _sq(it, cx, cy, r, col):
    it.append(rect_top(cx - r, cy - r, cx + r, cy + r, 1, fill=col, stroke=col, lw=0.8))


# ================================================================== Salazar de Pablo et al. 2023, riesgo clínico de TB
def _fig_salp(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Porcentaje que convierte desde el riesgo clínico, según el desenlace y los años de seguimiento')
    px0, px1, pt0, pt1 = x0 + 42, x1 - 46, t0 + 24, t0 + 196

    def X(v):
        return px0 + v / 12.0 * (px1 - px0)

    def Yv(v):
        return pt1 - v / 70.0 * (pt1 - pt0)
    for t in range(0, 71, 10):
        y = Yv(t)
        it.append(line_top(px0, y, px1, y, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        _rtext(it, px0 - 6, y + 3.2, '%d %%' % t, 'Roboto-Regular', 8.8, GRAY)
    for t in (0, 2, 4, 6, 8, 10, 12):
        ctext(it, X(t), pt1 + 13, str(t), 'Roboto-Regular', 8.8, GRAY)
    ctext(it, (px0 + px1) / 2, pt1 + 26, 'años de seguimiento', 'Roboto-Regular', 9.0, GRAY)
    # series de una misma cohorte
    for ser, col in (([(2, 10), (4, 18.4), (8, 22), (11.5, 40)], OCHRE), ([(8, 23), (11.5, 22.5)], RED),
                     ([(2, 23.4), (4.6, 15.6)], NAVY)):
        for (a, b), (c, d) in zip(ser, ser[1:]):
            it.append(line_top(X(a), Yv(b), X(c), Yv(d), stroke=col, lw=1.1))
    pts = [  # (años, %, tipo, etiqueta, dx, dy, a la derecha)
        (2, 7.1, 'any', '7,1 (NEMESIS)', 8, 12, True), (2, 23.4, 'any', '23,4 (SIBARS)', -8, 3.5, False),
        (4.6, 15.6, 'any', '15,6', 8, 3.5, True), (8, 13, 'any', '13 (Papachristou)', 8, 3.5, True),
        (4, 3.4, 'i', '3,4 (Shankman)', 8, 3.5, True), (8, 23, 'i', '23', -8, -4, False),
        (11.5, 22.5, 'i', '22,5', 8, -3, True),
        (2, 10, 'ii', '10', -8, 3.5, False), (4, 18.4, 'ii', '18,4', -6, -6, False), (8, 22, 'ii', '22', 8, 9, True),
        (11.5, 40, 'ii', '40', 8, -4, True), (4, 63.8, 'ii', '63,8 (Kochman)', 8, 3.5, True),
        (4.5, 42.1, 'ii', '42,1 (LIBS)', 8, 3.5, True)]
    cols = {'any': NAVY, 'i': RED, 'ii': OCHRE}
    for a, b, k, lab, dx, dy, right in pts:
        cx, cy = X(a), Yv(b)
        if k == 'any':
            dot(it, cx, cy, 4.8, NAVY)
        elif k == 'i':
            _sq(it, cx, cy, 4.3, RED)
        else:
            dot(it, cx, cy, 4.6, WHITE, stroke=OCHRE, lw=2.0)
        if right:
            it.append(text(cx + dx, cy + dy, lab, 'Roboto-Medium', 9.0, cols[k]))
        else:
            _rtext(it, cx + dx, cy + dy, lab, 'Roboto-Medium', 9.0, cols[k])
    lx, ly = X(7.4), Yv(66)
    dot(it, lx, ly, 4.6, NAVY)
    it.append(text(lx + 10, ly + 3.4, 'Cualquier TB', 'Roboto-Regular', 9.2, INK))
    _sq(it, lx, ly + 16, 4.2, RED)
    it.append(text(lx + 10, ly + 19.4, 'TB I', 'Roboto-Regular', 9.2, INK))
    dot(it, lx, ly + 32, 4.4, WHITE, stroke=OCHRE, lw=2.0)
    it.append(text(lx + 10, ly + 35.4, 'TB II', 'Roboto-Regular', 9.2, INK))
    it.append(line_top(lx - 6, ly + 48, lx + 6, ly + 48, stroke=GRAY, lw=1.1))
    it.append(text(lx + 10, ly + 51.4, 'línea: misma cohorte (COBY, SIBARS)', 'Roboto-Regular', 9.2, INK))
    b = pt1 + 46
    _head(it, x0, b, 'Predictores de la conversión, sin replicar: HR u OR (IC 95 % solo donde consta)')
    rows = [('Manía subumbral más grave (HR)', 5.0, None, None, NAVY),
            ('Mujer, en TB no especificado (OR)', 3.2, 1.33, 7.50, NAVY),
            ('Antecedente familiar de manía (HR)', 3.08, None, None, NAVY),
            ('Ingreso psiquiátrico previo (HR)', 2.48, None, None, NAVY)]
    base = b + 26
    lforest(it, x0 + 214, x1 - 118, base, 17.0, rows, 0.8, 10.0, [1, 2, 5, 10], zero=1.0, log=True, fmt='%g', lsize=9.6)
    return base + 17.0 * 3 + 26


def salp23(n, part):
    _sync()
    return _lamf(
        n, part, 'Riesgo clínico de TB: cuántos convierten a TB I o II (2023)', TAG,
        _rel('E · P1174 (revisión sistemática prerregistrada de 13 estudios y 9 cohortes prospectivas, King\'s College, 2023)',
             'barrisk', 'bpnosyouth'),
        'En 678 jóvenes con criterios de riesgo clínico de TB, la conversión a TB I o II va del 7 % a dos años al 64 % a cuatro, '
        'según el criterio y la cohorte.',
        'Revisión y conversiones (P1174)',
        [('Diseño', 'Revisión sistemática prerregistrada (PRISMA) hasta abril de 2022: 13 estudios de 9 cohortes prospectivas, '
                    '678 personas de 15,7 años de media (54,2 % mujeres), sin metaanálisis.'),
         ('Criterios', 'Manía subumbral en el 55,5 % de las cohortes, TB no especificado en el 33,3 % y ciclotimia en el 22,2 %. '
                       'El TB no especificado de COBY exige 4 horas en 4 días acumulados.'),
         ('Conversión', 'A cualquier TB, del 7,1 % al 23,4 % a dos años; a TB I, del 3,4 % a cuatro años al 23 % a ocho; a TB '
                        'II, del 10 % a dos años al 63,8 % a cuatro.'),
         ('Magnitud', 'El 23 % a ocho años equivale, según los autores, a unas 550 veces la incidencia poblacional (5,2 por '
                      '100.000 al año). Calidad moderada: Newcastle-Ottawa 5,2 sobre 8.'),
         ('Estado', 'Parcial: pocas cohortes, criterios heterogéneos y predictores sin replicar; solo el 14,3 % emparejó o '
                    'ajustó (E2).', ESTADO['Parcial'])],
        'Conversión por desenlace y tiempo, y predictores (P1174)', _fig_salp,
        [dict(title='Comorbilidad', pill='E · P1174', body=[
            'En las personas en riesgo clínico de TB, el TDAH va del 11,9 % al 62,9 % según la cohorte y la ansiedad, del 3 % al '
            '38,6 %. El TB no especificado recuerda a los síntomas psicóticos breves del riesgo de psicosis.']),
         dict(title='Otros predictores', pill='E · P1174', body=[
            'Psicosis subclínica o rasgos psicóticos, búsqueda de diversión (OR 1,24 a 1,44), impulsividad (OR 1,08) y menor '
            'regularidad de los ritmos sociales; ninguno se ha replicado en otra cohorte.']),
         dict(title='Lectura', pill='I', body=[
            'Los criterios BAR de la p. %d y el TB no especificado juvenil de COBY y LAMS (p. %d) son dos de las puertas de '
            'entrada que esta revisión compara.' % (pg_new('barrisk'), pg_new('bpnosyouth'))])],
        'salp23')


# ================================================================== Hafeman et al. 2017, calculadora de riesgo (BIOS)
def _fig_hafe(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cuatro métricas según el umbral de riesgo predicho a 5 años (por visita)')
    px0, px1, pt0, pt1 = x0 + 40, x1 - 150, t0 + 26, t0 + 176
    ths = [0.05, 0.10, 0.15, 0.20]

    def X(v):
        return px0 + 30 + (v - 0.05) / 0.15 * (px1 - px0 - 60)

    def Yv(v):
        return pt1 - v / 100.0 * (pt1 - pt0)
    for t in range(0, 101, 25):
        y = Yv(t)
        it.append(line_top(px0, y, px1, y, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        _rtext(it, px0 - 6, y + 3.2, '%d %%' % t, 'Roboto-Regular', 8.8, GRAY)
    for t in ths:
        ctext(it, X(t), pt1 + 13, _f(t, 2), 'Roboto-Regular', 8.8, GRAY)
    ctext(it, (px0 + px1) / 2, pt1 + 26, 'umbral de riesgo predicho', 'Roboto-Regular', 9.0, GRAY)
    ser = [('especificidad', [49, 80, 91, 95], TEAL, [(6, 12), (-6, -6), (-6, -6)]),
           ('sensibilidad', [82, 53, 37, 21], RED, [(6, -6), (6, -6), (6, -6)]),
           ('visitas por encima', [54, 23, 12, 6], GRAY, [(6, -5), (-6, -6), (6, 13)]),
           ('VPP', [15, 22, 30, 32], NAVY, [(6, 13), (6, 13), (6, 13)])]
    for name, vals, col, offs in ser:
        for a, b, c, d in zip(ths, vals, ths[1:], vals[1:]):
            it.append(line_top(X(a), Yv(b), X(c), Yv(d), stroke=col, lw=1.8))
        for k, (t, v) in enumerate(zip(ths, vals)):
            if name == 'visitas por encima':
                dot(it, X(t), Yv(v), 4.0, WHITE, stroke=col, lw=1.8)
            else:
                dot(it, X(t), Yv(v), 4.0, col)
            if k < 3:
                dx, dy = offs[k]
                s = '%d' % v
                if dx > 0:
                    it.append(text(X(t) + dx, Yv(v) + dy, s, 'Roboto-Medium', 9.0, col))
                else:
                    _rtext(it, X(t) + dx, Yv(v) + dy, s, 'Roboto-Medium', 9.0, col)
        it.append(text(X(0.20) + 10, Yv(vals[-1]) + 3.4, '%d %%  %s' % (vals[-1], name), 'Roboto-Medium', 9.2, col))
    b = pt1 + 48
    _head(it, x0, b, 'Discriminación a 5 años: AUC con validación interna (IC 95 % solo para el modelo)')
    rows = [('Modelo completo', 0.76, 0.71, 0.82, NAVY),
            ('Síntomas maníacos (KMRS)', 0.70, None, None, GRAY, 'dot'),
            ('Funcionamiento (CGAS)', 0.69, None, None, GRAY, 'dot'),
            ('Síntomas depresivos (KDRS)', 0.68, None, None, GRAY, 'dot'),
            ('Edad de inicio del progenitor', 0.68, None, None, GRAY, 'dot'),
            ('Labilidad (CALS) o ansiedad (SCARED)', 0.66, None, None, GRAY, 'dot')]
    base = b + 26
    lforest(it, x0 + 214, x1 - 118, base, 16.0, rows, 0.5, 0.9, [0.5, 0.6, 0.7, 0.8, 0.9], zero=0.5, lsize=9.6)
    return base + 16.0 * 5 + 26


def hafe17(n, part):
    _sync()
    return _lamf(
        n, part, 'Calculadora de riesgo a 5 años en hijos de padres bipolares (2017)', TAG,
        _rel('E · P1175 (Pittsburgh Bipolar Offspring Study, cohorte de hijos de padres con TB I o II, 2017)',
             'fraz14', 'salp23'),
        'Con seis medidas clínicas y la edad de inicio del progenitor, la calculadora separa a los hijos que convierten en 5 '
        'años con un AUC de 0,76.',
        'Cohorte y modelo (P1175)',
        [('Cohorte', 'Hijos de 6 a 17 años de padres con TB I o II, sin espectro bipolar al inicio, reclutados entre 2001 y 2007 '
                     'y seguidos más de 9 años de mediana, con visitas cada 2 años.'),
         ('Muestra', '412 hijos; 54 (13,1 %) desarrollaron el espectro bipolar, 18 de ellos TB I o II, a los 14,2 años de media. '
                     'Cada una de las 1.058 visitas cuenta como unidad.'),
         ('Modelo', 'Síntomas depresivos, maníacos, labilidad, ansiedad, funcionamiento, edad de inicio del progenitor y edad en '
                    'la visita; AUC dependiente del tiempo con 1.000 remuestreos.'),
         ('Calibración', 'Buena (Hosmer-Lemeshow p 0,63): riesgo predicho mediano de 0,05 frente a 0,06 observado. Sin el TB no '
                         'especificado como desenlace, el AUC fue el mismo (0,76).'),
         ('Estado', 'Parcial: modelo con validación solo interna, en hijos de bipolares y con pocos TB I o II (E4).',
          ESTADO['Parcial'])],
        'Umbrales de decisión y discriminación (P1175)', _fig_hafe,
        [dict(title='El progenitor', pill='E · P1175', body=[
            'Los hijos que convirtieron tenían padres que habían enfermado antes (15,9 frente a 20,1 años). Los cuatro tríos de '
            'variables que, al retirarse, bajan el AUC incluyen esta edad.']),
         dict(title='Elegir umbral', pill='E · P1175', body=[
            'Con un umbral de 0,10, se señala el 23 % de las visitas y se captan la mitad de las conversiones, con un VPP del '
            '22 %. Añadir el nivel socioeconómico, el abuso o la depresión previa no mejora el modelo.']),
         dict(title='Lectura', pill='I', body=[
            'El árbol de decisión de LAMS (p. %d) busca lo mismo en niños de consulta; la conversión desde el riesgo clínico '
            'está en la p. %d.' % (pg_new('fraz14'), pg_new('salp23'))])],
        'hafe17')


# ================================================================== Frazier et al. 2014, árbol de clasificación (LAMS)
def _fig_fraz(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Árbol de clasificación: probabilidad de espectro bipolar en cada hoja (tasa base, 24 %)')
    c = [x0 + 37.5 + i * 74.9 for i in range(8)]
    lt, lh = t0 + 214, 50

    def node(cx, top, lines, w=112, col=NAVY):
        _box(it, cx - w / 2, top, cx + w / 2, top + 26, lines, stroke=col, size=8.8, lw=1.2)

    def link(xp, yp, xc, yc, ym=None):
        ym = (yp + yc) / 2 if ym is None else ym
        it.append(line_top(xp, yp, xp, ym, stroke=GRAY, lw=1.0))
        it.append(line_top(xp, ym, xc, ym, stroke=GRAY, lw=1.0))
        it.append(line_top(xc, ym, xc, yc, stroke=GRAY, lw=1.0))
    lv = [t0 + 20, t0 + 68, t0 + 116, t0 + 164]
    root = (c[0] + c[7]) / 2
    A, B = c[2], c[6]
    A1, A2, B1 = c[1], (c[3] + c[4]) / 2, (c[5] + c[6]) / 2
    A1a = (c[0] + c[1]) / 2
    _box(it, root - 104, lv[0], root + 104, lv[0] + 30, ['PGBI-10M de cribado', '148 de 629 con espectro bipolar (24 %)'],
         stroke=NAVY, size=8.8, lw=1.4)
    for xc in (A, B):
        link(root, lv[0] + 30, xc, lv[1])
    node(A, lv[1], ['Cribado ≤ 21,5'])
    node(B, lv[1], ['Cribado > 21,5'])
    for xc in (A1, A2):
        link(A, lv[1] + 26, xc, lv[2])
    node(A1, lv[2], ['Basal ≤ 9,5'], w=104)
    node(A2, lv[2], ['Basal > 9,5'], w=104)
    link(B, lv[1] + 26, B1, lv[2], ym=t0 + 105)
    node(B1, lv[2], ['Basal ≤ 17,5'], w=104)
    link(B, lv[1] + 26, c[7], lt, ym=t0 + 105)
    link(A1, lv[2] + 26, A1a, lv[3], ym=t0 + 153)
    node(A1a, lv[3], ['PHM −'], w=90)
    link(A1, lv[2] + 26, c[2], lt, ym=t0 + 153)
    for k in (0, 1):
        link(A1a, lv[3] + 26, c[k], lt)
    for k in (3, 4):
        link(A2, lv[2] + 26, c[k], lt)
    for k in (5, 6):
        link(B1, lv[2] + 26, c[k], lt)
    leaves = [('SLES ≤ 9,5', 3, 121, 2), ('SLES > 9,5', 4, 50, 8), ('PHM +', 6, 26, 23), ('PHM −', 56, 219, 26),
              ('PHM +', 23, 53, 43), ('basal ≤ 11,5', 2, 31, 6), ('basal > 11,5', 12, 38, 32), ('basal > 17,5', 42, 91, 46)]
    for k, (cond, a, nn, pc) in enumerate(leaves):
        col = TEAL if pc < 10 else (OCHRE if pc < 40 else RED)
        it.append(rect_top(c[k] - 35, lt, c[k] + 35, lt + lh, 6, fill=WHITE, stroke=col, lw=1.8))
        ctext(it, c[k], lt + 13, cond, 'Roboto-Regular', 8.6, INK)
        ctext(it, c[k], lt + 26, '%d de %d' % (a, nn), 'Roboto-Regular', 8.6, GRAY)
        ctext(it, c[k], lt + 43, '%d %%' % pc, 'Roboto-Bold', 12.0, col)
    it.append(text(x0, lt + lh + 15, 'PHM: antecedente parental de manía. SLES: acontecimientos vitales estresantes. Basal: '
                   'PGBI-10M de la entrevista de entrada.', 'Roboto-Regular', 8.6, GRAY))
    b = lt + lh + 40
    ax0, ax1 = x0 + 20, x1 - 20

    def P(v):
        return ax0 + v / 50.0 * (ax1 - ax0)
    it.append(line_top(ax0, b + 18, ax1, b + 18, stroke=INK, lw=1.0))
    for t in range(0, 51, 10):
        it.append(line_top(P(t), b + 14, P(t), b + 22, stroke=INK, lw=0.8))
        ctext(it, P(t), b + 34, '%d %%' % t, 'Roboto-Regular', 8.8, GRAY)
    it.append(line_top(P(24), b - 6, P(24), b + 26, stroke=INK, lw=1.0, dash=[3, 2]))
    ctext(it, P(24), b - 10, 'tasa base 24 %', 'Roboto-Medium', 8.8, INK)
    for k, (cond, a, nn, pc) in enumerate(leaves):
        col = TEAL if pc < 10 else (OCHRE if pc < 40 else RED)
        dot(it, P(pc), b + 18, 4.6, col)
        ctext(it, P(pc), b + 6, '%d' % pc, 'Roboto-Medium', 8.8, col)
    return b + 36


def fraz14(n, part):
    _sync()
    return _lamf(
        n, part, 'Árbol de decisión del espectro bipolar en niños de consulta (2014)', TAG,
        _rel('E · P1176 (cohorte LAMS, 629 niños de 6 a 12 años de nueve consultas externas, análisis transversal, 2014)',
             'lams13', 'hafe17'),
        'Con la escala de manía para padres, el antecedente parental y el estrés, un árbol baja la probabilidad del 24 % al 2 % o '
        'la sube al 46 %.',
        'Muestra y comparación de modelos (P1176)',
        [('Muestra', 'Cohorte LAMS: niños de 6 a 12 años cribados en consulta con la escala de manía para padres (PGBI-10M); '
                     '629 analizados, 148 (24 %) con espectro bipolar.'),
         ('Predictores', 'PGBI-10M de cribado y de entrada, antecedente parental de manía, estrés parental (PSS) y '
                         'acontecimientos vitales estresantes (SLES). El PSS no entró en el árbol.'),
         ('Rendimiento', 'Árbol frente a regresión logística: exactitud 0,75 frente a 0,78; sensibilidad 0,28 frente a 0,18; '
                         'especificidad 0,90 frente a 0,96; VPP 0,46 frente a 0,57; VPN 0,80 frente a 0,79.'),
         ('Descartar', 'Las tres ramas bajas reunieron 202 niños con solo 9 casos: con tres o cuatro signos negativos, el VPN '
                       'llegó a 0,96.'),
         ('Estado', 'Parcial: análisis transversal del diagnóstico de entrada, sin seguimiento ni validación externa (E4).',
          ESTADO['Parcial'])],
        'Árbol de clasificación y probabilidad de cada hoja (P1176)', _fig_fraz,
        [dict(title='El antecedente', pill='E · P1176', body=[
            'El antecedente parental de manía solo cuenta cuando la escala de cribado es baja: con cribado bajo y entrada baja, '
            'sube la probabilidad del 2 % u 8 % al 23 %.']),
         dict(title='Quiénes', pill='E · P1176', body=[
            'Los niños con espectro bipolar eran algo mayores (9,7 frente a 9,0 años), con menos varones (58,1 % frente a 72,3 %) y '
            'menos trastornos de conducta disruptiva (42,6 % frente a 54,7 %).']),
         dict(title='Lectura', pill='I', body=[
            'El árbol sirve más para descartar que para confirmar. La cohorte LAMS y su TB no especificado están en la p. %d; '
            'la calculadora longitudinal, en la p. %d.' % (pg_new('lams13'), pg_new('hafe17'))])],
        'fraz14')


# ================================================================== Arribas et al. 2025, modelo conjunto (SLaM)
def _fig_arri(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Del registro clínico electrónico al riesgo individual a 6 años')
    ins = [('Sociodemográficos y clínicos', '5'), ('Medicación', '4'), ('Ingresos', '2'), ('Signos y consumos (PLN)', '66')]
    top, h, g = t0 + 18, 22.0, 5.0
    for k, (lab, nn) in enumerate(ins):
        tt = top + k * (h + g)
        it.append(rect_top(x0, tt, x0 + 196, tt + h, 5, fill=WHITE, stroke=GRAY, lw=1.0))
        it.append(text(x0 + 8, tt + 14.5, lab, 'Roboto-Regular', 9.0, INK))
        _rtext(it, x0 + 188, tt + 14.5, nn, 'Roboto-Bold', 9.4, NAVY)
        arrow(it, x0 + 198, tt + h / 2, x0 + 226, top + 2 * (h + g) - g / 2, color=GRAY, lw=1.0, head=5.0)
    mid = top + 2 * (h + g) - g / 2
    _box(it, x0 + 230, mid - 26, x0 + 340, mid + 26, ['Cox con LASSO', '77 candidatos', 'ventana de 6 meses'], size=8.8)
    arrow(it, x0 + 342, mid, x0 + 362, mid, color=GRAY, lw=1.2, head=5.5)
    _box(it, x0 + 366, mid - 26, x0 + 462, mid + 26, ['28', 'predictores', 'en el modelo final'], size=8.8)
    arrow(it, x0 + 464, mid, x0 + 484, mid, color=GRAY, lw=1.2, head=5.5)
    _box(it, x0 + 488, mid - 26, x1, mid + 26, ['Riesgo de psicosis', 'o de TB', 'a 6 años'], stroke=RED, size=8.8, lw=1.6)
    b = top + 4 * (h + g) + 24
    _head(it, x0, b, 'Discriminación en la validación interna-externa: índice C (IC 95 %); 0,5 es el azar')
    rows = [('Modelo conjunto', 0.80, 0.78, 0.81, NAVY),
            ('Modelo específico de psicosis', 0.82, 0.82, 0.83, GRAY),
            ('Modelo específico de TB', 0.73, 0.71, 0.76, OCHRE),
            ('Conjunto, aplicado solo al TB', 0.72, 0.67, 0.77, OCHRE)]
    base = b + 26
    lforest(it, x0 + 214, x1 - 118, base, 20.0, rows, 0.5, 0.9, [0.5, 0.6, 0.7, 0.8, 0.9], zero=0.5, lsize=9.6)
    b2 = base + 20.0 * 3 + 50
    _head(it, x0, b2, 'Con un umbral del 10 %: tres casos más detectados por cada 100 evaluados')
    pitch, r = 11.6, 4.2
    for k in range(100):
        row, colm = divmod(k, 50)
        cx, cy = x0 + 6 + colm * pitch, b2 + 18 + row * 13
        if k < 3:
            dot(it, cx, cy, r, RED)
        else:
            dot(it, cx, cy, r, WHITE, stroke=LINE, lw=1.0)
    para(it, x0, b2 + 52, 'Riesgo acumulado a 6 años, 8,27 %. Calibración: pendiente 1,02 y calibración global 0,06. El beneficio '
         'neto frente a evaluar a todos aparece por encima del 1 % de riesgo.', x1 - x0, size=9.2, lead=12.4)
    return b2 + 66


def arri25(n, part):
    _sync()
    return _lamf(
        n, part, 'Detectar a la vez el riesgo de psicosis y de TB: modelo SLaM (2025)', TAG,
        _rel('E · P1177 (modelo pronóstico en 127.868 historias clínicas de South London and Maudsley, Lancet Psychiatry, 2025)',
             'lang22', 'salp23'),
        'Un modelo único sobre las historias clínicas de la red de Londres predice la psicosis o el TB a 6 años con un índice C '
        'de 0,80; para el TB solo, de 0,72.',
        'Datos, modelo y rendimiento (P1177)',
        [('Datos', 'Historias de South London and Maudsley de 2008 a 2021: pacientes de cualquier edad con un diagnóstico índice '
                   'no orgánico, no psicótico y no bipolar; 127.868, de 33,4 años de media.'),
         ('Eventos', '3.150 (2,5 %): 2.466 psicosis y 809 TB, con un seguimiento medio de 622 días. Riesgo acumulado a 6 años del '
                     '8,27 %.'),
         ('Validación', 'Interna-externa, dejando fuera cada vez uno de los cinco distritos: índice C de 0,79 a 0,82 y pendiente de '
                        'calibración 1,02. Igual rendimiento por etnia, género y edad.'),
         ('Para el TB', 'El modelo específico de TB (C 0,73) no superó al conjunto aplicado al TB (C 0,72; p 0,312): un solo '
                        'modelo sirve para los dos desenlaces.'),
         ('Estado', 'Parcial: falta validación externa independiente y el seguimiento medio es corto frente al horizonte de 6 '
                    'años (E4).', ESTADO['Parcial'])],
        'Flujo del modelo, discriminación y beneficio neto (P1177)', _fig_arri,
        [dict(title='Lenguaje natural', pill='E · P1177', body=[
            'De los 66 signos, síntomas y consumos extraídos del texto libre, 28 no tenían varianza. Retirar la etnia o el '
            'procesamiento del lenguaje no cambió el rendimiento.']),
         dict(title='Lo que falta', pill='E · P1177', body=[
            'El TB no especificado previo no pudo entrar como predictor, y el modelo depende de cómo se escriben las historias '
            'en una sola red de servicios.']),
         dict(title='Lectura', pill='I', body=[
            'Es el paso siguiente a la psiquiatría infantojuvenil como sistema de alto riesgo (p. %d) y amplía la detección más '
            'allá de los criterios de riesgo clínico (p. %d).' % (pg_new('lang22'), pg_new('salp23'))])],
        'arri25')


# ================================================================== Lång et al. 2022, psiquiatría infantojuvenil (Finlandia)
def _fig_lang(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Riesgo absoluto a los 28 años y porcentaje de todos los casos captados por cada grupo')
    px0, px1, pt0, pt1 = x0 + 42, x1 - 20, t0 + 24, t0 + 186

    def X(v):
        return px0 + v / 40.0 * (px1 - px0)

    def Yv(v):
        return pt1 - v / 60.0 * (pt1 - pt0)
    for t in range(0, 61, 10):
        y = Yv(t)
        it.append(line_top(px0, y, px1, y, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        _rtext(it, px0 - 6, y + 3.2, '%d %%' % t, 'Roboto-Regular', 8.8, GRAY)
    for t in range(0, 41, 10):
        ctext(it, X(t), pt1 + 13, '%d %%' % t, 'Roboto-Regular', 8.8, GRAY)
    ctext(it, (px0 + px1) / 2, pt1 + 26, 'riesgo absoluto de psicosis o TB a los 28 años', 'Roboto-Regular', 9.0, GRAY)
    for v, lab, dy in ((13.7, 'servicio de riesgo clínico de psicosis, Melbourne: 13,7 %', -4),
                       (4.4, 'servicio de riesgo clínico de psicosis, Londres: 4,4 %', 11)):
        it.append(line_top(px0, Yv(v), px1, Yv(v), stroke=PURPLE, lw=1.0, dash=[3, 2]))
        _rtext(it, px1 - 2, Yv(v) + dy, lab, 'Roboto-Regular', 8.6, PURPLE)
    pts = [(1.8, 49.8, GRAY, 'Sin contacto: 1,8 %', 0, -10, 'c'),
           (12.8, 50.2, NAVY, 'Algún contacto: 12,8 %', 0, -10, 'c'),
           (24.0, 30.4, RED, 'Algún ingreso: 24,0 %', 9, 3.5, 'r'),
           (36.5, 23.1, RED, 'Ingreso de 13 a 17 años: 36,5 %', -9, 3.5, 'l'),
           (11.5, 7.3, OCHRE, 'Ingreso antes de los 13: 11,5 %', 9, 3.5, 'r')]
    for a, b, col, lab, dx, dy, al in pts:
        cx, cy = X(a), Yv(b)
        dot(it, cx, cy, 5.2, col)
        if al == 'c':
            w = sw(lab, 'Roboto-Medium', 9.0)
            xs = min(max(cx - w / 2, px0 + 2), px1 - w)
            it.append(text(xs, cy + dy, lab, 'Roboto-Medium', 9.0, col))
        elif al == 'l':
            _rtext(it, cx + dx, cy + dy, lab, 'Roboto-Medium', 9.0, col)
        else:
            it.append(text(cx + dx, cy + dy, lab, 'Roboto-Medium', 9.0, col))
    b = pt1 + 46
    _head(it, x0, b, 'Diagnóstico de la primera consulta y paso posterior a psicosis o TB: OR (IC 99,5 %)')
    rows = [('Depresión u otro trastorno afectivo', 2.3, 1.6, 3.0, RED),
            ('Conducta disruptiva', 1.7, 1.2, 2.5, RED),
            ('Ansiedad', 1.1, 0.8, 1.5, GRAY),
            ('Sin diagnóstico (frente a con él)', 0.9, 0.7, 1.1, GRAY),
            ('Trastorno del neurodesarrollo', 0.6, 0.4, 0.8, TEAL)]
    base = b + 26
    lforest(it, x0 + 214, x1 - 118, base, 16.0, rows, 0.3, 4.0, [0.5, 1, 2, 4], zero=1.0, log=True, fmt='%.1f', lsize=9.6)
    return base + 16.0 * 4 + 26


def lang22(n, part):
    _sync()
    return _lamf(
        n, part, 'Psiquiatría infantojuvenil como sistema de alto riesgo (2022)', TAG,
        _rel('E · P1178 (cohorte de registro de todos los nacidos en Finlandia en 1987, seguidos hasta los 28 años, 2022)',
             'arri25', 'mant08'),
        'La mitad de las psicosis y de los TB diagnosticados a los 28 años había pasado antes por psiquiatría infantojuvenil: '
        'un sistema de alto riesgo y de gran capacidad.',
        'Cohorte y riesgos (P1178)',
        [('Cohorte', 'Todos los nacidos en Finlandia en 1987 (55.875 tras exclusiones), con los registros enlazados desde el '
                     'nacimiento hasta los 28 años; 7.011 (12,5 %) pasaron por psiquiatría infantojuvenil.'),
         ('Casos', '1.785 psicosis o TB a los 28 años (3,2 %), 673 de ellos TB. El 80,6 % de los casos, y el 90,6 % de los TB, se '
                   'diagnosticó después de los 18 años.'),
         ('Riesgo', 'Con algún contacto, 12,8 % frente a 1,8 % (OR 7,9); con ingreso entre los 13 y los 17 años, 36,5 % (OR 24,2). '
                    'Solo el TB: 5,0 % frente a 0,7 % (OR 7,9).'),
         ('Latencia', 'El 83,4 % se diagnosticó más de 3 meses después del contacto, con una mediana de 6,5 años (7,3 en el TB): '
                      'hay margen para intervenir.'),
         ('Estado', 'Apoyada: cohorte poblacional completa, aunque con OR sin ajustar, solo servicios especializados y riesgo '
                    'infraestimado por el corte a los 28 años (E4).', ESTADO['Apoyada'])],
        'Riesgo frente a capacidad y diagnóstico de entrada (P1178)', _fig_lang,
        [dict(title='Sin diagnóstico', pill='E · P1178', body=[
            'Los que pasaron por la consulta sin recibir un diagnóstico tuvieron el mismo riesgo que los diagnosticados (OR 0,9). '
            'Con ingreso, el riesgo de TB solo fue del 7,9 % frente al 0,9 % (OR 9,2).']),
         dict(title='Capacidad', pill='E · P1178', body=[
            'Los servicios de riesgo clínico de psicosis captan del 4,4 % al 13,7 % de los casos futuros; la psiquiatría '
            'infantojuvenil captó el 50,2 %, y el 52,0 % de los TB.']),
         dict(title='Lectura', pill='I', body=[
            'El modelo de Londres (p. %d) automatiza esta detección en adultos; el TB que se pasa por alto en la consulta '
            'psiquiátrica está en la p. %d.' % (pg_new('arri25'), pg_new('mant08'))])],
        'lang22')


# ================================================================== Birmaher et al. 2014, trayectorias (COBY)
def _fig_birm(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Porcentaje del seguimiento en cada estado, por clase de trayectoria')
    cls = [('Clase 1 · eutímica', 88, 24.0, 84.4, 12.7, 2.9, 51.1),
           ('Clase 2 · moderada', 127, 34.6, 47.3, 38.4, 14.3, 92.1),
           ('Clase 3 · mejora', 70, 19.1, 42.8, 41.8, 15.4, 84.3),
           ('Clase 4 · enferma', 82, 22.3, 11.5, 61.6, 26.9, 91.5)]
    bx0, bx1 = x0 + 196, x1 - 44
    for k, (lab, nn, pc, eu, sub, syn, newe) in enumerate(cls):
        tt = t0 + 22 + k * 34
        it.append(text(x0, tt + 9, '%s (%s %%)' % (lab, _f(pc)), 'Roboto-Medium', 9.4, INK))
        it.append(text(x0, tt + 21, 'nuevos episodios: %s %%' % _f(newe), 'Roboto-Regular', 8.6, GRAY))
        xa = bx0
        for v, col in ((eu, TEAL), (sub, OCHRE), (syn, RED)):
            xb = xa + (bx1 - bx0) * v / 100.0
            it.append(rect_top(xa, tt, xb, tt + 22, 0, fill=col, stroke=WHITE, lw=0.8))
            if col != RED and xb - xa > 30:
                ctext(it, (xa + xb) / 2, tt + 15, _f(v), 'Roboto-Bold', 9.2, WHITE)
            xa = xb
        it.append(text(bx1 + 6, tt + 15, _f(syn), 'Roboto-Bold', 9.2, RED))
    lb = t0 + 22 + 4 * 34 + 10
    for k, (lab, col) in enumerate((('eutimia', TEAL), ('subsindrómico', OCHRE), ('sindrómico', RED))):
        lx = bx0 + k * 130
        it.append(rect_top(lx, lb - 8, lx + 12, lb + 2, 2, fill=col, stroke=col, lw=0.6))
        it.append(text(lx + 18, lb + 1, lab, 'Roboto-Regular', 9.0, INK))
    b = lb + 32
    _head(it, x0, b, 'Clase 1 frente a clase 4: OR multivariante (IC 95 %); por debajo de 1, aleja de la clase eutímica')
    rows = [('Edad de inicio (por año)', 1.28, 1.16, 1.41, TEAL),
            ('Depresión basal (por punto)', 0.95, 0.91, 0.99, RED),
            ('Intento de suicidio previo', 0.34, 0.14, 0.81, RED),
            ('Antecedente familiar de TB', 0.31, 0.15, 0.67, RED),
            ('Antecedente familiar de sustancias', 0.22, 0.09, 0.54, RED),
            ('Abuso sexual', 0.06, 0.007, 0.55, RED)]
    base = b + 26
    lforest(it, x0 + 214, x1 - 132, base, 17.0, rows, 0.005, 2.0, [0.01, 0.1, 0.5, 1, 2], zero=1.0, log=True, fmt='%g',
            lsize=9.6)
    return base + 17.0 * 5 + 26


def birm14(n, part):
    _sync()
    return _lamf(
        n, part, 'Cuatro trayectorias del TB juvenil en ocho años (COBY, 2014)', TAG,
        _rel('E · P1179 (cohorte COBY, 367 jóvenes con espectro bipolar seguidos 93 meses de media, 2014)',
             'bpnosyouth', 'hafe17'),
        'Una cuarta parte de los jóvenes con TB pasa el 84 % del tiempo eutímica y otra, solo el 12 %; el inicio tardío y '
        'sin carga familiar predice el mejor curso.',
        'Cohorte y clases (P1179)',
        [('Cohorte', 'Course and Outcome of Bipolar Youth: 367 jóvenes ambulatorios con al menos 4 años de seguimiento (218 TB I, '
                     '26 TB II y 123 no especificados), de 12,6 años de media al entrar.'),
         ('Método', 'Diez entrevistas de media en 93 meses; estado semanal con la escala PSR. Análisis de clases latentes del '
                    'porcentaje de semanas eutímicas por semestre.'),
         ('Clases', 'Eutímica (24,0 %), moderadamente eutímica (34,6 %), enferma con mejoría (19,1 %) y predominantemente enferma '
                    '(22,3 %); la clase 3 mejora hacia los 36 meses.'),
         ('Al final', 'Las clases 1 y 3, el 43 % de la muestra, estaban eutímicas la mayor parte del tiempo, pero más de la mitad '
                      'de la clase 1 siguió teniendo episodios sindrómicos nuevos.'),
         ('Estado', 'Apoyada: cohorte prospectiva larga, aunque con recuerdo retrospectivo semanal, pocos TB II y mayoría de '
                    'blancos ambulatorios (E4).', ESTADO['Apoyada'])],
        'Tiempo en cada estado y predictores de la clase eutímica (P1179)', _fig_birm,
        [dict(title='Inicio y entorno', pill='E · P1179', body=[
            'Los síntomas empezaron a los 10,4 años en la clase 1 y a los 6,9 en la 4. Con un nivel socioeconómico bajo, la edad '
            'de inicio dejó de proteger; con uno alto, la depresión basal dejó de pesar.']),
         dict(title='Sin diferencias', pill='E · P1179', body=[
            'Los subtipos TB I, TB II y no especificado se repartieron por igual entre las clases. Los meses eutímicos seguidos '
            'fueron 44,2 en la clase 1 y 5,5 en la 4.']),
         dict(title='Lectura', pill='I', body=[
            'El TB no especificado juvenil de COBY está en la p. %d; la calculadora de riesgo de los hijos de padres '
            'bipolares, en la p. %d.' % (pg_new('bpnosyouth'), pg_new('hafe17'))])],
        'birm14')


# ================================================================== Stepan et al. 2024, sueño y ánimo en adolescentes
def _fig_step(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Modelos de retardo: coeficientes β por visita (significativo, marginal o nulo)')
    vis = ['basal', '3 m', '6 m', '9 m', '12 m', '18 m', '24 m']
    cx0 = x0 + 168
    cw = (x1 - cx0) / 7.0
    for j, v in enumerate(vis):
        ctext(it, cx0 + (j + 0.5) * cw, t0 + 24, v, 'Roboto-Medium', 9.0, GRAY)
    S, M, N, NA = 's', 'm', 'n', '-'
    groups = [('El PSQI predice el mes siguiente', [
        ('depresión', [N, N, (S, .30), (M, .24), N, (M, .28), NA]),
        ('hipomanía', [N, N, (S, .32), N, N, N, NA]),
        ('ideación suicida', [N, N, (S, .29), (M, .28), N, (M, .25), NA])]),
        ('El ánimo predice el PSQI siguiente', [
            ('depresión', [(S, .32), (S, .23), N, N, N, (S, .28), NA]),
            ('hipomanía', [N, N, N, N, N, N, NA]),
            ('ideación suicida', [(S, .33), N, N, N, (S, .24), (S, .26), NA])])]
    tt = t0 + 36
    for g, rows in groups:
        it.append(text(x0, tt + 10, g, 'Roboto-Bold', 9.4, NAVY))
        tt += 16
        for lab, cells in rows:
            it.append(text(x0 + 12, tt + 13.5, lab, 'Roboto-Regular', 9.4, INK))
            for j, cell in enumerate(cells):
                a, b = cx0 + j * cw + 3, cx0 + (j + 1) * cw - 3
                if cell == NA:
                    ctext(it, (a + b) / 2, tt + 14, '—', 'Roboto-Regular', 9.4, GRAY)
                elif cell == N:
                    it.append(rect_top(a, tt + 1, b, tt + 19, 3, fill=WHITE, stroke=LINE, lw=0.8))
                    ctext(it, (a + b) / 2, tt + 14, 'ns', 'Roboto-Regular', 8.8, GRAY)
                else:
                    k, v = cell
                    if k == S:
                        it.append(rect_top(a, tt + 1, b, tt + 19, 3, fill=PURPLE, stroke=PURPLE, lw=0.8))
                        ctext(it, (a + b) / 2, tt + 14, _f(v, 2), 'Roboto-Bold', 9.2, WHITE)
                    else:
                        it.append(rect_top(a, tt + 1, b, tt + 19, 3, fill=INFOFILL, stroke=PURPLE, lw=0.8))
                        ctext(it, (a + b) / 2, tt + 14, _f(v, 2), 'Roboto-Medium', 9.2, PURPLE)
            tt += 22
        tt += 6
    lb = tt + 8
    for k, (lab, fill, st, tc) in enumerate((('p < 0,05', PURPLE, PURPLE, WHITE), ('p < 0,10', INFOFILL, PURPLE, PURPLE),
                                             ('ns: no significativo', WHITE, LINE, GRAY), ('—: no aplicable', None, None, GRAY))):
        lx = x0 + 12 + k * 148
        if fill:
            it.append(rect_top(lx, lb - 9, lx + 16, lb + 3, 2, fill=fill, stroke=st, lw=0.8))
        it.append(text(lx + (22 if fill else 0), lb + 1, lab, 'Roboto-Regular', 9.0, INK))
    b = lb + 30
    _head(it, x0, b, 'Mala calidad del sueño (PSQI > 5): porcentaje de cada grupo')
    ax0, ax1 = x0 + 20, x1 - 20

    def P(v):
        return ax0 + v / 100.0 * (ax1 - ax0)
    ya = b + 34
    it.append(line_top(ax0, ya, ax1, ya, stroke=INK, lw=1.0))
    for t in range(0, 101, 20):
        it.append(line_top(P(t), ya - 4, P(t), ya + 4, stroke=INK, lw=0.8))
    for v, lab, col, al in ((18, 'controles 18 %', GRAY, 'b'), (75.9, 'TB basal 75,9 %', PURPLE, 'ur'),
                            (61.5, 'TB a 12 meses 61,5 %', PURPLE, 'ul'), (71.4, 'TB a 24 meses 71,4 %', PURPLE, 'b')):
        dot(it, P(v), ya, 5.0, col)
        if al == 'b':
            ctext(it, P(v), ya + 18, lab, 'Roboto-Medium', 9.0, col)
        elif al == 'ur':
            it.append(text(P(v) - 6, ya - 10, lab, 'Roboto-Medium', 9.0, col))
        else:
            _rtext(it, P(v) + 6, ya - 10, lab, 'Roboto-Medium', 9.0, col)
    for t in (0, 50, 100):
        ctext(it, P(t), ya + 18, '%d %%' % t, 'Roboto-Regular', 8.6, GRAY)
    return ya + 22


def step24(n, part):
    _sync()
    return _lamf(
        n, part, 'Calidad del sueño y ánimo en adolescentes con TB (2024)', TAG,
        _rel('E · P1180 (análisis secundario de un ensayo de 2 años de terapia dialéctica conductual, Pittsburgh, 2024)',
             'birm14', 'allo09'),
        'En adolescentes con TB, dormir mal a los 6 meses predijo más depresión, hipomanía e ideación suicida el mes siguiente; '
        'el ánimo también predijo el sueño.',
        'Muestra y resultados (P1180)',
        [('Muestra', 'Adolescentes de 12 a 18 años con TB I, II o no especificado, en un ensayo de 2 años de terapia dialéctica '
                     'conductual frente a la atención habitual: 75 analizados y 50 controles.'),
         ('Medidas', 'Índice de calidad del sueño de Pittsburgh (PSQI) en siete visitas y estado afectivo semanal con la escala '
                     'PSR, puntuada de forma retrospectiva por un evaluador independiente.'),
         ('Basal', 'PSQI global de 8,86 frente a 3,56 en los controles (d 1,52); las mayores diferencias, en somnolencia diurna (d '
                   '1,43) y uso de hipnóticos (d 1,24).'),
         ('Curso', 'El PSQI mejoró entre la visita basal y los 3 meses y después se mantuvo; a los 24 meses, el 71,4 % seguía '
                   'durmiendo mal.'),
         ('Estado', 'Parcial: análisis secundario de un ensayo, con el ánimo puntuado de forma retrospectiva y una muestra con '
                    'muchos intentos de suicidio (E4).', ESTADO['Parcial'])],
        'Retardos cruzados entre sueño y ánimo, y mal sueño por grupo (P1180)', _fig_step,
        [dict(title='Suicidio', pill='E · P1180', body=[
            'El 37 % hizo al menos un intento en los 2 años. Su PSQI medio era peor (8,15 frente a 6,49; d 0,57), aunque la '
            'diferencia pierde la significación al ajustar por la depresión.']),
         dict(title='Magnitud', pill='E · P1180', body=[
            'Cada punto de PSQI añade de 0,04 a 0,12 puntos a la escala PSR del mes siguiente. A los 6 meses, el efecto sobre la '
            'ideación suicida deja de ser significativo al ajustar por la depresión.']),
         dict(title='Lectura', pill='I', body=[
            'El sueño es un blanco tratable del curso juvenil descrito en la p. %d; la ruptura de los ritmos dentro del modelo '
            'del sistema de aproximación, en la p. %d.' % (pg_new('birm14'), pg_new('allo09'))])],
        'step24')


# ================================================================== Alloy et al. 2009, modelo de desregulación del BAS
def _fig_allo(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Predictores del episodio, de los más distales a los más próximos')
    w, g = 112.0, 18.0
    chain = [('Temperamento', 'sensibilidad', 'del BAS'), ('Estilos', 'cognitivos', ''),
             ('Acontecimientos', 'de logro, pérdida', 'o ritmo'), ('Pródromos', 'sueño y', 'actividad')]
    top = t0 + 24
    for k, ln in enumerate(chain):
        a = x0 + k * (w + g)
        _box(it, a, top, a + w, top + 50, [s for s in ln if s], stroke=NAVY, size=9.0, lw=1.4)
        if k:
            arrow(it, a - g + 2, top + 25, a - 3, top + 25, color=GRAY, lw=1.2, head=5.5)
    ex = x0 + 4 * (w + g) - g
    _box(it, ex + 22, top - 4, x1, top + 20, ['(Hipo)manía'], stroke=RED, size=9.0, lw=1.6)
    _box(it, ex + 22, top + 30, x1, top + 54, ['Depresión'], stroke=BLUE, size=9.0, lw=1.6)
    arrow(it, ex + 2, top + 25, ex + 19, top + 8, color=RED, lw=1.2, head=5.0)
    arrow(it, ex + 2, top + 25, ex + 19, top + 42, color=BLUE, lw=1.2, head=5.0)
    ya = top + 68
    arrow(it, x0, ya, ex, ya, color=GRAY, lw=1.0, head=5.0)
    it.append(text(x0, ya + 13, 'distal', 'Roboto-Regular', 8.8, GRAY))
    _rtext(it, ex, ya + 13, 'proximal', 'Roboto-Regular', 8.8, GRAY)
    notes = ['BAS alto: 6 veces más espectro bipolar de por vida y menos tiempo hasta la (hipo)manía en 3 años.',
             'Perfeccionismo, autonomía, autocrítica y metas ambiciosas; no la dependencia ni la búsqueda de aprobación.',
             'Exámenes finales: hipomanía nueva en el 42 % frente al 4 %. Estrés alto: recaída 4,5 veces más probable.',
             'Antes de la manía: menos sueño (58,3 %) y más actividad dirigida a metas (55,5 %).']
    yb = 0
    for k, s in enumerate(notes):
        yb = max(yb, para(it, x0 + k * (w + g), ya + 32, s, w, size=8.8, lead=11.6, color=INK))
    b = yb + 16
    _head(it, x0, b, 'Recaída a 18 meses según cómo se afronta el pródromo (Lam y cols., 2001)')
    dx0, dx1 = x0 + 230, x1 - 30
    rows = [('Manía: reducen la actividad, o no', 12.5, 45.5, RED), ('Depresión: la aumentan, o no', 8.3, 46.2, BLUE)]
    base = b + 34
    for k, (lab, a, c, col) in enumerate(rows):
        yy = base + k * 36
        it.append(text(x0, yy + 3.5, lab, 'Roboto-Regular', 9.4, INK))
        dumbbell(it, dx0, dx1, yy, 0, 50, a, c, col, GRAY, lab_a=_f(a) + ' %', lab_b=None)
        pos = dx0 + c / 50.0 * (dx1 - dx0)
        it.append(text(pos + 9, yy + 3.5, _f(c) + ' %', 'Roboto-Regular', 9.0, GRAY))
    yt = base + 36 + 16
    for t in range(0, 51, 10):
        xx = dx0 + t / 50.0 * (dx1 - dx0)
        it.append(line_top(xx, base - 14, xx, yt - 4, stroke=LINE, lw=0.5))
        ctext(it, xx, yt + 8, '%d %%' % t, 'Roboto-Regular', 8.6, GRAY)
    ly = yt + 28
    dot(it, dx0 + 6, ly - 3, 5.0, INK)
    it.append(text(dx0 + 18, ly, 'afrontan el pródromo', 'Roboto-Regular', 9.0, INK))
    dot(it, dx0 + 186, ly - 3, 4.6, WHITE, stroke=GRAY, lw=1.8)
    it.append(text(dx0 + 198, ly, 'no lo afrontan', 'Roboto-Regular', 9.0, INK))
    return ly + 6


def allo09(n, part):
    _sync()
    return _lamf(
        n, part, 'Predictores psicosociales y desregulación del BAS (2009)', TAG,
        _rel('H · P1181 (revisión narrativa de los predictores longitudinales del espectro bipolar, Temple University, 2009)',
             'step24', 'duff14'),
        'Del temperamento al pródromo: la revisión ordena los predictores del episodio y los integra en un sistema de '
        'aproximación conductual (BAS) hipersensible.',
        'Modelo y pruebas (P1181)',
        [('Modelo', 'Un BAS hipersensible responde en exceso a las señales de meta y recompensa: el logro lo activa hacia la '
                    '(hipo)manía y la pérdida lo desactiva hacia la depresión.'),
         ('Pródromos', 'Antes de la depresión: menos motivación (82 %), menos energía (71 % a 86 %) y anhedonia (45 % a 82 %). '
                       'Afrontar el pródromo con conducta reduce la recaída.'),
         ('Sucesos', 'Un suceso grave precedió al 19 % de 52 recaídas en el mes previo, frente al 5 % en otros periodos; la '
                     'ruptura de ritmos (Ramadán) desencadenó sobre todo manías.'),
         ('Kindling', 'El único estudio prospectivo de la sensibilización (Hammen y Gitlin, 1997) va en contra: más sucesos graves '
                      'antes de recaer en quienes tenían más episodios.'),
         ('Estado', 'Marco: revisión narrativa de autores del modelo; pocos estudios controlan el ánimo basal o la carga '
                    'genética (E6).', ESTADO['Marco'])],
        'Cadena de predictores y afrontamiento del pródromo (P1181)', _fig_allo,
        [dict(title='Asimetría frontal', pill='H · P1181', body=[
            'La mayor activación frontal izquierda del EEG, marcador de aproximación, se asoció a menos tiempo hasta la '
            '(hipo)manía. En 18 meses, la recaída maníaca se dio con un BAS más alto y la depresiva, con uno más bajo.']),
         dict(title='Tratamiento', pill='H · P1181', body=[
            'El modelo sugiere regular las metas y los ritmos sociales y reconocer el pródromo; la terapia cognitiva adaptada '
            'redujo las recaídas a un año en el estudio de Lam de 2003.']),
         dict(title='Lectura', pill='I', body=[
            'El sueño como predictor prospectivo en adolescentes con TB está en la p. %d; la secuencia de ansiedad, depresión y '
            'activación en hijos de padres bipolares, en la p. %d.' % (pg_new('step24'), pg_new('duff14'))])],
        'allo09')


for _f2 in (salp23, hafe17, fraz14, arri25, lang22, birm14, step24, allo09):
    _f2.nofix = True

PLACE = [('7', 'whit21', salp23), ('7', 'salp23', hafe17), ('7', 'hafe17', fraz14), ('7', 'fraz14', arri25),
         ('7', 'arri25', lang22), ('7', 'lang22', birm14), ('7', 'birm14', step24), ('7', 'step24', allo09)]
