"""Atlas v4.0 · lote 21 · trastorno límite, identidad y TOC en el trastorno bipolar (lote de PDF del 1-dic-2026).

LÍMITE II (bpdcrit, cap. 5): eficiencia diagnóstica de cada criterio DSM del límite frente al bipolar (P450, tablas 2 y 3 del
    texto completo), con un plano sensibilidad–especificidad.
LÍMITE III (bpdcourse, cap. 5): cuánto se solapan los dos cuadros (P447, P452, P453), en qué orden aparecen (P451, P454) y
    qué los separa cuando se suman variables (P448, P449); coste funcional (P455) y marco del límite (P458).
TOC (ocdbp, cap. 5): prevalencia de la comorbilidad TOC–bipolar y validadores de que el TOC «sigue al ánimo» (P460–P466).
Añadido a la lámina replayada «Fenomenología diferencial y frontera con el trastorno límite» (cap. 1, v3.15.1 p. 27), que
tenía libre el tercio inferior: identidad, autoconcepto y autoestima (P456), hipótesis de la ciclación ultrarrápida (P457),
definición de 2024 (P458) y el límite como nodo histeriforme (P459).

Fuentes en refs66 (P447–P466), verificadas en PubMed el 1-dic-2026. Clave F/E/I/H/G del atlas. No prescriptivo.
"""
import math

from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, subtitle, para, card_row, chip, DEP, MAN  # noqa: F401
from pages33 import ctext
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE, PURPLE, LINE, WHITE
from pages54 import _tab

PG = None
POS = {}


def pg_new(name):
    return POS[name]


def pg_old(p151):
    return PG(p151)


def dec(v, fmt='%.2f'):
    return (fmt % v).replace('.', ',')


# ================================================================== LÍMITE II · criterios uno por uno
CRIT = [  # (criterio, % límite, % bipolar, sensibilidad, especificidad, VPP impreso, VPN, exactitud %, etiqueta corta, dx, dy)
    ('Temor al abandono', 67.9, 4.8, 0.68, 0.95, 0.90, 0.82, 85, 'abandono', 8, 4),
    ('Alteración de la identidad', 79.2, 12.0, 0.79, 0.88, 0.81, 0.87, 85, 'identidad', 8, -4),
    ('Disociación o ideación paranoide', 71.7, 12.0, 0.72, 0.88, 0.79, 0.83, 82, 'disociación', -40, -10),
    ('Relaciones inestables (idealización y devaluación)', 88.7, 24.1, 0.89, 0.76, 0.70, 0.91, 81, 'relaciones', 8, 4),
    ('Vacío crónico', 66.0, 15.7, 0.66, 0.84, 0.78, 0.80, 78, 'vacío', 8, 16),
    ('Suicidio o autolesión', 64.2, 14.6, 0.64, 0.85, 0.74, 0.79, 76, 'autolesión', -52, 18),
    ('Ira inapropiada', 49.1, 10.8, 0.49, 0.89, 0.74, 0.73, 74, 'ira', 8, 4),
    ('Impulsividad', 79.2, 37.2, 0.79, 0.62, 0.79, 0.83, 69, 'impulsividad', 8, 4),
    ('Inestabilidad afectiva', 92.5, 60.2, 0.92, 0.40, 0.49, 0.89, 60, 'inestabilidad afectiva', -122, 4),
]
DELTA = {'Impulsividad', 'Vacío crónico'}   # VPP impreso no coherente con sensibilidad, especificidad y prevalencias


def _plane(it, x0, t0, x1, t1):
    """Plano sensibilidad (x) frente a especificidad (y), 0,4–1,0 y 0,3–1,0."""
    def X(v):
        return x0 + (x1 - x0) * (v - 0.4) / 0.6

    def T(v):
        return t1 - (t1 - t0) * (v - 0.3) / 0.7
    for v in (0.4, 0.6, 0.8, 1.0):
        it.append(line_top(X(v), t0, X(v), t1, stroke=LINE, lw=0.6))
        ctext(it, X(v), t1 + 14, dec(v, '%.1f'), 'Roboto-Regular', 8.8, GRAY)
    for v in (0.3, 0.5, 0.7, 0.9):
        it.append(line_top(x0, T(v), x1, T(v), stroke=LINE, lw=0.6))
        s = dec(v, '%.1f')
        it.append(text(x0 - 6 - sw(s, 'Roboto-Regular', 8.8), T(v) + 3, s, 'Roboto-Regular', 8.8, GRAY))
    it.append(line_top(x0, t1, x1, t1, stroke=INK, lw=0.8))
    it.append(line_top(x0, t0, x0, t1, stroke=INK, lw=0.8))
    ctext(it, (x0 + x1) / 2, t1 + 30, 'sensibilidad para el límite', 'Roboto-Medium', 9.4, INK)
    it.append(text(x0, t0 - 8, 'especificidad frente al bipolar', 'Roboto-Medium', 9.4, INK))
    for c in CRIT:
        col = TEAL if c[7] >= 80 else (OCHRE if c[7] >= 70 else RED)
        dot(it, X(c[3]), T(c[4]), 5.0, col)
        it.append(text(X(c[3]) + c[9], T(c[4]) + c[10], c[8], 'Roboto-Regular', 9.2, INK))


def bpdcrit(n, part):
    it = new_page('Límite frente a bipolar: los criterios DSM uno por uno', 'PARTE %s  ·  DIFERENCIAL · LÍMITE II' % part,
                  tag_ok(f'E · P450 (2020), tablas 2 y 3 del texto completo | I · eficiencia en una muestra clínica, no en la '
                         f'población | relación con pp. {pg_new("bpd")}, {pg_new("bpdcourse")} y {pg_old(27)}'), n)
    subtitle(it, 'Separan el temor al abandono y la alteración de la identidad; la inestabilidad afectiva, el criterio más '
                 'frecuente del límite, es el que peor discrimina.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 760, t1, 'Bayes y Parker, 2020 (P450): 53 con límite frente a 83 con bipolar', accent=BLUE)
    rows = []
    for c in CRIT:
        vpp = dec(c[5]) + (' [δ]' if c[0] in DELTA else '')
        rows.append([c[0], dec(c[1], '%.1f'), dec(c[2], '%.1f'), dec(c[3]), dec(c[4]), vpp, dec(c[6]), '%d' % c[7]])
    y = _tab(it, 68, t0 + 50, [214, 54, 58, 50, 50, 62, 48, 56],
             ['Criterio DSM del límite', '% en el límite', '% en el bipolar', 'Sensib.', 'Especif.', 'VPP', 'VPN',
              'Exactitud %'], rows, size=10.0, lead=12.4, hsize=9.4, pad=6.2, where='bpdcrit', ymax=t1 - 70)
    para(it, 68, y + 22, 'Ordenados por exactitud de clasificación. Excluidos los pacientes con ambos diagnósticos. Media de '
         'criterios cumplidos: 6,6 (DE 1,0) en el límite y 1,9 (DE 1,3) en el bipolar. VPP y VPN dependen de la proporción de '
         'cada grupo en la muestra (39 % con límite) y no se trasladan a otra consulta.', 674, size=9.6, lead=12.8, color=GRAY)
    panel(it, 771, t0, 1141, t1, 'Plano de discriminación', accent=PURPLE)
    _plane(it, 812, t0 + 78, 1116, t0 + 366)
    lx, ly = 790, t0 + 426
    for lb, col in (('exactitud ≥ 80 %', TEAL), ('70–79 %', OCHRE), ('< 70 %', RED)):
        dot(it, lx + 4, ly - 3, 4.2, col)
        it.append(text(lx + 13, ly, lb, 'Roboto-Regular', 9.0, INK))
        lx += 26 + sw(lb, 'Roboto-Regular', 9.0)
    para(it, 790, ly + 20, 'Arriba a la derecha, los criterios que el límite cumple y el bipolar no. La inestabilidad afectiva '
         'queda abajo: la cumple el 60 % de los bipolares.', 334, size=9.4, lead=12.4, color=GRAY)
    card_row(it, [
        dict(title='Qué pregunta discrimina', pill='E · P450', body=[
            'El temor al abandono tiene la especificidad más alta (0,95) y el mayor VPP (0,90); la ausencia de relaciones '
            'inestables tiene el mayor VPN (0,91). Identidad y abandono clasifican bien al 85 %.']),
        dict(title='Por qué falla la labilidad', pill='I', body=[
            'La inestabilidad afectiva es transdiagnóstica: muy sensible (0,92) y poco específica (0,40). Una hipomanía irritable '
            'puede leerse como labilidad o ira y llevar a un falso diagnóstico de límite.']),
        dict(title='Comprobación del atlas [δ]', pill='I', body=[
            'Con su sensibilidad, especificidad y prevalencias, el VPP de la impulsividad sería ≈0,57 (la tabla imprime 0,79) y '
            'el del vacío ≈0,73 (imprime 0,78). Las demás cifras cuadran; se reproducen las impresas.'])],
        612, X3, where='bpdcrit', bsize=11.0, lead=15.4)
    return it


# ================================================================== LÍMITE III · solapamiento, orden y coste
def _pairs(it, x0, base, rows, width, label_w, vmax=100.0, pitch=34.0):
    """rows: (etiqueta, valor con, valor sin, texto con, texto sin). Dos barras por fila."""
    xb = x0 + label_w
    for k, (lab, a, b, ta, tb) in enumerate(rows):
        yb = base + pitch * k
        for j, ln in enumerate(wrap(lab, 'Roboto-Regular', 9.8, label_w - 10)[:2]):
            it.append(text(x0, yb - 2 + 12 * j, ln, 'Roboto-Regular', 9.8, INK))
        La = (width - label_w - 64) * a / vmax
        Lb = (width - label_w - 64) * b / vmax
        it.append(rect_top(xb, yb - 11, xb + La, yb - 2, 1.5, fill=MAN))
        it.append(text(xb + La + 5, yb - 3, ta, 'Roboto-Medium', 8.8, INK))
        it.append(rect_top(xb, yb, xb + Lb, yb + 9, 1.5, fill=GRAY))
        it.append(text(xb + Lb + 5, yb + 8, tb, 'Roboto-Medium', 8.8, INK))
    return base + pitch * len(rows)


def bpdcourse(n, part):
    it = new_page('Bipolar y límite: solapamiento, orden de aparición y coste', 'PARTE %s  ·  DIFERENCIAL · LÍMITE III' % part,
                  tag_ok(f'E · P447 (2013), P448 (2016), P449 (2017), P451 (2009), P452 (2021), P453 (2024), P455 (2012), '
                         f'P458 (2024) | H · P454 (2006) | relación con pp. {pg_new("bpd")} y {pg_new("bpdcrit")}'), n)
    subtitle(it, 'Uno de cada cinco bipolares cumple criterios de límite y casi nueve de cada diez tienen algún rasgo; la '
                 'comorbilidad depende de cómo se diagnostique.')
    t0, t1 = 128.0, 604.0
    panel(it, 50, t0, 590, t1, 'Cuánto se solapan', accent=MAN)
    it.append(text(68, t0 + 58, 'BRIDGE, 2013 (P447): 5.635 pacientes con episodio depresivo mayor en 18 países', 'Roboto-Medium',
                   10.0, NAVY))
    para(it, 68, t0 + 76, 'El 9,3 % (532) cumplía criterios de límite. En ellos, la bipolaridad fue más frecuente:', 504,
         size=9.6, lead=12.6, color=INK)
    y = _pairs(it, 68, t0 + 116, [
        ('Especificador bipolar (sin duración mínima)', 72.6, 44.5, '72,6 % con límite', '44,5 % sin límite'),
        ('DSM-IV modificado (sin criterios de exclusión)', 48.8, 29.7, '48,8 %', '29,7 %'),
    ], 504, 186)
    it.append(rect_top(68, y - 6, 78, y + 3, 1.5, fill=MAN))
    it.append(text(83, y + 2, 'con límite', 'Roboto-Regular', 8.8, INK))
    it.append(rect_top(150, y - 6, 160, y + 3, 1.5, fill=GRAY))
    it.append(text(165, y + 2, 'sin límite', 'Roboto-Regular', 8.8, INK))
    para(it, 68, y + 24, 'Con los criterios DSM-IV-TR sin modificar, la diferencia no fue significativa (18,9 % frente a 15,8 %). '
         'La muestra se reclutó por tener un trastorno del ánimo, lo que sesga hacia el vínculo.', 504, size=9.2, lead=12.2)
    yy = y + 76
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    it.append(text(68, yy + 22, 'Rasgos frente a categoría', 'Roboto-Medium', 10.0, NAVY))
    for k, (lab, s) in enumerate((
            ('86,2 %', 'refiere al menos un rasgo límite (1.447 bipolares, cuestionario BEST; P452). Incluye rasgos que no se '
                       'solapan con el bipolar, como el temor al abandono; son más frecuentes y graves en el bipolar II.'),
            ('≈ 20 %', 'cumple el diagnóstico categorial según las revisiones sistemáticas que citan P452 y P453.'),
            ('6 de 15', 'bipolares II ingresados con depresión cumplían criterios de límite, frente a 0 de 24 unipolares '
                        '(P454, 2006).'))):
        b = yy + 50 + 58 * k
        it.append(text(68, b, lab, 'Roboto-Bold', 13.0, MAN))
        para(it, 148, b - 2, s, 424, size=9.2, lead=12.0, color=INK)
    panel(it, 601, t0, 1141, t1, 'Orden de aparición y qué los separa', accent=PURPLE)
    para(it, 619, t0 + 58, 'Edad de inicio (P451, 2009; 100 adultos de una consulta especializada): cada año más de edad de '
         'inicio del bipolar reduce la probabilidad de límite comórbido.', 504, size=9.6, lead=12.6, color=INK)
    it.append(text(619, t0 + 112, 'OR 0,91 por año', 'Roboto-Bold', 15.0, PURPLE))
    it.append(text(762, t0 + 112, 'IC 95 % 0,83–0,99 · ajustado por trauma infantil grave', 'Roboto-Regular', 9.4, GRAY))
    para(it, 619, t0 + 134, 'Los estudios prospectivos de bipolaridad nueva en pacientes con límite subestiman la comorbilidad '
         'si no cubren la ventana de riesgo previa al final de la adolescencia.', 504, size=9.2, lead=12.2)
    para(it, 619, t0 + 178, 'H · Efecto de estado (P454): en el ingreso, los rasgos límite aparecieron solo en bipolares II. Los '
         'autores sugieren que parte del límite sea expresión del estado bipolar. Muestra muy pequeña.', 504, size=9.2,
         lead=12.2, color=GRAY)
    yy = t0 + 236
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    it.append(text(619, yy + 22, 'Clasificación correcta al sumar variables (P448, 2016)', 'Roboto-Medium', 10.0, NAVY))
    steps = [('Solo personalidad', 81, 84, '81–84 %'), ('+ historia, infancia y familia', 88, 88, '88 %'),
             ('+ presencia o ausencia de hipomanía o manía', 92, 95, '92–95 %')]
    for k, (lab, a, b, s) in enumerate(steps):
        base = yy + 48 + 28 * k
        it.append(text(619, base, lab, 'Roboto-Regular', 9.6, INK))
        xb = 868
        La = 190 * (a - 70) / 30
        Lb = 190 * (b - 70) / 30
        it.append(rect_top(xb, base - 10, xb + La, base + 1, 1.5, fill=PURPLE))
        if Lb > La:
            it.append(rect_top(xb + La, base - 10, xb + Lb, base + 1, 1.5, fill=(0.75, 0.70, 0.80)))
        it.append(text(xb + Lb + 6, base, s, 'Roboto-Medium', 9.2, INK))
    it.append(text(868, yy + 140, 'escala desde el 70 %', 'Roboto-Regular', 8.4, GRAY))
    para(it, 619, yy + 162, 'Predictores más constantes del límite: abuso sexual infantil, despersonalización en la infancia, '
         'dificultad en las relaciones, sensibilidad a la crítica y ausencia de historia familiar bipolar.', 504, size=9.2,
         lead=12.2, color=INK)
    para(it, 619, yy + 206, 'P449 (2017): el DSM sobreestima la comorbilidad frente al juicio clínico, y relajar la duración de '
         'la hipomanía no aumentó los falsos bipolares entre los pacientes con límite, contra lo esperado.', 504, size=9.2,
         lead=12.2)
    card_row(it, [
        dict(title='El mismo coste laboral', pill='E · P455', body=[
            'MIDAS (Rhode Island, 2012): la depresión con límite (181) y la depresión bipolar sin límite (84) se asociaron por '
            'igual a desempleo persistente, más que la depresión sin límite (1.068).']),
        dict(title='Sin ensayos para el grupo comórbido', pill='E · P453', body=[
            'Curso más grave y fenomenología distinta; no hay ensayos ni guías específicos (2024). Se propone integrar los '
            'tratamientos psicosociales validados para cada trastorno.']),
        dict(title='El límite en 2024', pill='E · P458', body=[
            'Prevalencia vital 0,7–2,7 %; ≈12 % en consulta externa y ≈22 % en hospitalización. Psicoterapia de elección; ningún '
            'fármaco ha mostrado eficacia constante sobre el núcleo del trastorno.'])],
        616, X3, where='bpdcourse', bsize=10.8, lead=15.0)
    return it


# ================================================================== TOC y trastorno bipolar
def _ranges(it, x0, base, rows, width, label_w, vmax=25.0, pitch=30.0):
    """rows: (etiqueta, mínimo, máximo, texto, color). Barra de intervalo o punto."""
    xb = x0 + label_w
    sc = (width - label_w - 90) / vmax
    for v in (0, 5, 10, 15, 20, 25):
        it.append(line_top(xb + sc * v, base - 16, xb + sc * v, base + pitch * (len(rows) - 1) + 8, stroke=LINE, lw=0.5))
        ctext(it, xb + sc * v, base + pitch * (len(rows) - 1) + 22, '%d %%' % v, 'Roboto-Regular', 8.6, GRAY)
    for k, (lab, a, b, s, col) in enumerate(rows):
        yb = base + pitch * k
        lines = wrap(lab, 'Roboto-Regular', 9.6, label_w - 10)
        for j, ln in enumerate(lines[:2]):
            it.append(text(x0, yb + 3 - 6 * (len(lines[:2]) - 1) + 12 * j, ln, 'Roboto-Regular', 9.6, INK))
        if b > a:
            it.append(rect_top(xb + sc * a, yb - 5, xb + sc * b, yb + 3, 3, fill=col))
        else:
            dot(it, xb + sc * a, yb - 1, 5.0, col)
        it.append(text(xb + sc * max(a, b) + 9, yb + 3, s, 'Roboto-Medium', 9.0, INK))
    return base + pitch * len(rows) + 22


def ocdbp(n, part):
    it = new_page('TOC y trastorno bipolar: comorbilidad o síntoma del ánimo', 'PARTE %s  ·  DIFERENCIAL · TOC' % part,
                  tag_ok(f'E · P460 (2014, revisión sistemática), P461–P466 | E · opinión de Ghaemi en P460 | I · el TOC sigue '
                         f'al ánimo | relación con pp. {pg_new("psycom")}, {pg_new("switchrates")} y {pg_new("kidcomorb")}'), n)
    subtitle(it, 'Entre el 11 % y el 21 % de los bipolares tiene TOC a lo largo de la vida; en ellos, los síntomas obsesivos '
                 'suelen ser episódicos y seguir la polaridad.')
    t0, t1 = 128.0, 590.0
    panel(it, 50, t0, 590, t1, 'Cuánto coinciden: series de 1947 a 2014', accent=TEAL)
    y = _ranges(it, 68, t0 + 72, [
        ('TOC en bipolares · revisión de 64 estudios (P460)', 11, 21, '11–21 %', TEAL),
        ('Bipolaridad en TOC · misma revisión (P460)', 6, 10, '6–10 %', TEAL),
        ('Bipolaridad en TOC · Turín 1998–2002, 204 (P462)', 10.3, 10.3, '10,3 % (TB I 2,0; TB II 8,3)', BLUE),
        ('Bipolaridad en TOC · NIMH, 605 (P464)', 13.1, 13.1, '13,1 %', BLUE),
        ('Ambos en bipolares de 6–17 años · Boston (P463)', 21, 21, '21 % (17/82)', OCHRE),
        ('Ambos en TOC de 6–17 años · Boston (P463)', 15, 15, '15 % (19/125)', OCHRE),
        ('TB I en TOC · Gotemburgo, ingresos 1947–1953 (P466)', 2.1, 2.1, '2,1 % (3/144)', GRAY),
    ], 504, 236, pitch=36)
    para(it, 68, y + 6, 'La cohorte de Gotemburgo (seguimiento medio de 47 años; TOC con criterios de Schneider) solo registra '
         'bipolar I. La distancia con las series de 2004–2014 puede deberse a la época, a los criterios o a cómo se buscó la '
         'hipomanía; el estudio no permite separarlas.', 504, size=9.0, lead=11.8, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Validadores: comórbidos frente a no comórbidos', accent=MAN)
    yy = _pairs(it, 619, t0 + 74, [
        ('Curso episódico de los síntomas obsesivos (P460)', 75, 3, 'hasta 75 %', '3 %'),
        ('Manía o hipomanía inducida por antidepresivo (P460)', 39, 9, '39 %', '9 %'),
        ('Manía emergente con el tratamiento · 30 mujeres (P461)', 86, 40, '86 %', '40 %'),
    ], 504, 210, pitch=40)
    it.append(rect_top(619, yy - 8, 629, yy + 1, 1.5, fill=MAN))
    it.append(text(634, yy, 'bipolar con TOC', 'Roboto-Regular', 8.8, INK))
    it.append(rect_top(730, yy - 8, 740, yy + 1, 1.5, fill=GRAY))
    it.append(text(745, yy, 'sin la comorbilidad', 'Roboto-Regular', 8.8, INK))
    b = yy + 30
    for lab, s in (('8,9 frente a 4,1', 'episodios depresivos de media (± 4,2 y ± 2,7; P460).'),
                   ('78 % y 64 %', 'empeoran en la depresión y mejoran en la hipomanía o la manía (P460).')):
        it.append(text(619, b, lab, 'Roboto-Bold', 12.0, MAN))
        para(it, 760, b - 1, s, 364, size=9.2, lead=12.0, color=INK)
        b += 34
    para(it, 619, b + 4, 'Conclusión de la revisión, con Ghaemi como último autor: los síntomas obsesivos suelen ser '
         'secundarios al bipolar y no una enfermedad separada. Opinión de experto apoyada en estudios pequeños y '
         'transversales.', 504, size=9.2, lead=12.2, color=GRAY)
    card_row(it, [
        dict(title='Tratamiento: el riesgo de viraje', pill='E · P460', body=[
            'No hay ensayos aleatorizados en el grupo comórbido (búsqueda hasta 2013). En un estudio, la clomipramina se asoció a '
            'viraje en el 39,1 % (frente al 4,1 %) y los ISRS en el 13,9 % (frente al 0 %); el viraje fue más frecuente sin '
            'eutimizante (38,7 % frente a 8,8 %).']),
        dict(title='Más gravedad y otra forma de TOC', pill='E · P462, P464, P465', body=[
            'Gradiente de gravedad bipolar > depresivo > sin trastorno afectivo (605 TOC, 2012). Con bipolaridad: curso episódico, '
            'más suicidalidad e ingresos, peor introspección (2011) y más trastornos de personalidad A y B (2007).']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Ante un TOC episódico que empeora en la depresión, conviene explorar la hipomanía antes de subir el antidepresivo. '
            'Las cifras de viraje proceden de muestras pequeñas y de una revisión de 2014.'])],
        602, X3, where='ocdbp', bsize=10.8, lead=15.0)
    return it


# ================================================================== añadido a la lámina replayada de la p. 27 (v3.15.1)
OLD_TITLE = 'Fenomenología diferencial y frontera con el trastorno límite'
OLD_TAG0 = 'F · EASE (P132), EAWE (P133) | E · P117, P118, P134 |'


def self_panel(items, n):
    """Llena el tercio inferior libre (t ≥ 566) de la lámina de fenomenología y frontera límite."""
    tags = [x for x in items if x['k'] == 'text' and x['text'].startswith(OLD_TAG0)]
    assert len(tags) == 1, n
    tags[0]['text'] = tags[0]['text'].replace('| E · P117, P118, P134 |', '| E · P117, P118, P134, P456, P458, P459 | H · P457 |')
    assert sw(tags[0]['text'], tags[0]['font'], tags[0]['size']) < 1095, tags[0]['text']
    low = [x for x in items if x['k'] == 'text' and 560 < (842 - x['y']) < 790 and x['size'] > 9.5]
    assert not low, ('p. %d: el tercio inferior no está libre' % n, [x['text'] for x in low][:3])
    t0, t1 = 566.0, 776.0
    panel(items, 50, t0, 1141, t1, 'Identidad y autoconcepto: dónde separa la fenomenología (2006–2026)', accent=PURPLE)
    cols = [
        (68, 'Límite · P456 (2022)', DEP, 'Difusión de identidad documentada; autoconcepto predominantemente negativo; los cambios '
         'del autoconcepto y la autoestima siguen a desencadenantes interpersonales.'),
        (420, 'Bipolar · P456 (2022)', MAN, 'El paciente lucha con su identidad, pero la identidad narrativa parece menos '
         'comprometida; los cambios del autoconcepto siguen a factores internos, el ánimo y la motivación.'),
        (772, 'H · Un mismo mecanismo · P457 (2006)', GRAY, 'La labilidad del límite sería una ciclación ultrarrápida, quizá con '
         'raíz genética común; las conductas «límite» se desarrollarían a partir de estados de ánimo inestables.'),
    ]
    for x, head, col, body in cols:
        chip(items, x, t0 + 58, head, col, size=9.4)
        para(items, x, t0 + 82, body, 336, size=9.6, lead=12.8, color=INK)
    yy = t0 + 150
    items.append(line_top(68, yy, 1123, yy, stroke=LINE, lw=0.6))
    para(items, 68, yy + 20, 'La definición de 2024 sitúa la inestabilidad de la autoimagen junto a la de las relaciones y los '
         'afectos (P458). En el diferencial cuantificado, la alteración de la identidad separa el límite del bipolar mejor que '
         'la labilidad: especificidad 0,88 frente a 0,40 (p. ' + str(pg_new('bpdcrit')) + '). Fuera del eje afectivo, el límite aparece como nodo de los '
         'cuadros histeriformes: el 57,7 % de los pacientes con trastorno disociativo lo cumple (P459, 2026).', 1050, size=9.6, lead=12.8, color=GRAY)


ADD_OLD = {OLD_TITLE: self_panel}

NEW66 = [bpdcrit, bpdcourse, ocdbp]
for _f in NEW66:   # las remisiones ya salen en numeración v4.0 (pg_new, pg_old): sin la reasignación de fix_page
    _f.nofix = True
PLACE = [
    ('5', 'bpd', bpdcrit),
    ('5', 'bpdcrit', bpdcourse),
    ('5', 'bpdcourse', ocdbp),
]
