"""Atlas v4.0 · pliego del modelo de dianas antidepresivas en la depresión bipolar (Fountoulakis, Kelsoe y Akiskal): dos láminas.

Fuentes primarias: P322 (Fountoulakis, Kelsoe y Akiskal, J Affect Disord 2012;138:222-38, revisión sistemática que construye el
modelo) y P328 (Fountoulakis, Gazouli, Kelsoe y Akiskal, Eur Neuropsychopharmacol 2015;25:335-42, que lo contrasta con la
lurasidona; manuscrito aceptado aportado por el usuario: fig. 1, el modelo de círculos concéntricos, y tabla 1, el perfil de
receptores). La figura se redibuja sin añadir elementos; la tabla se transcribe celda a celda. Los datos farmacodinámicos son,
sobre todo, preclínicos (lo dicen los autores); el modelo es una hipótesis mecanicista (H) derivada de ensayos clínicos, no un
resultado de ensayo. Se marcan dos discrepancias internas de las fuentes."""
import math
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, card_row, subtitle, para, GREEN, SOFT, MANL  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, PURPLE, INFOFILL
from build_v3 import path, Y

PG = None
POS = {}


def pg_old(p151):
    return PG(p151)


def pg_new(name):
    return POS[name]


def _ellipse(cx, cy, rx, ry, rot=0.0, n=96):
    """Elipse como polilínea, en coordenadas «top» (y hacia abajo); rot en grados."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    ops = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        X, T = cx + x * c - y * s, cy + x * s + y * c
        ops.append(('m' if k == 0 else 'l', X, Y(T)))
    return ops


def _ctext(it, x, y, s, font='Roboto-Bold', size=11.0, col=INK):
    it.append(text(x - sw(s, font, size) / 2, y, s, font, size, col))


# ================================================================== lámina 1 · el modelo de círculos
def fkcircles(n, part):
    it = new_page('Depresión bipolar: el modelo de círculos de Fountoulakis', 'PARTE %s  ·  EFICACIA · MECANISMO' % part,
                  tag_ok('H · P322 (2012) y P328 (2015), fig. 1 redibujada | E · ensayos clínicos de 9 tratamientos y datos de receptores, sobre todo preclínicos | relación con pp. %d y %d'
                         % (pg_new('fk_dep'), pg_old(129))), n)
    subtitle(it, 'Un modelo derivado de ensayos y de afinidades por receptor: ninguna diana basta por sí sola y la recaptación de serotonina no explica el efecto.')
    t0, t1 = 128.0, 690.0
    panel(it, 50, t0, 620, t1, 'Tres niveles y tres puentes (fig. 1 de P328, 2015)', accent=PURPLE)
    sc = 1.05

    def T(px, py):  # coordenadas medidas sobre la fig. 1 original -> página
        return 360.0 + (px - 372) * sc, 400.0 + (py - 290) * sc
    for (px, py, r), w in (((372, 290, 182), 1.6), ((396, 297, 121), 1.4), ((412, 290, 80), 1.4)):
        X, Tt = T(px, py)
        it.append(path(_ellipse(X, Tt, r * sc, r * sc), stroke=NAVY, lw=w))
    # puentes (óvalos) como en el original: ACh/DA punteado vertical, NA/ACh discontinuo inclinado, NA/5-HT raya-punto horizontal
    X, Tt = T(340, 290); it.append(path(_ellipse(X, Tt, 44 * sc, 205 * sc), stroke=OCHRE, lw=1.6, dash=[1.5, 3]))
    X, Tt = T(347, 344); it.append(path(_ellipse(X, Tt, 146 * sc, 38 * sc, rot=-31), stroke=BLUE, lw=1.6, dash=[7, 4]))
    X, Tt = T(388, 402); it.append(path(_ellipse(X, Tt, 168 * sc, 45 * sc, rot=-2), stroke=RED, lw=1.6, dash=[8, 3, 1.5, 3]))
    for px, py, l1, l2 in ((407, 282, 'Recaptación', 'de NA'), (488, 282, 'Agonismo', '5-HT1A'), (330, 336, 'Bloqueo', 'M'),
                           (270, 393, 'Bloqueo', 'α1'), (330, 434, 'Bloqueo', 'D2/D3'), (485, 395, 'Bloqueo', '5-HT2A'),
                           (330, 124, 'Bloqueo', 'D1'), (447, 88, 'Bloqueo', 'H1')):
        X, Tt = T(px, py)
        _ctext(it, X, Tt, l1, size=10.2); _ctext(it, X, Tt + 13, l2, size=10.2)
    for (px, py, r), lab in (((412, 290, 80), 'nivel 1'), ((396, 297, 121), 'nivel 2'), ((372, 290, 182), 'nivel 3')):
        X, Tt = T(px, py)
        it.append(text(X + r * sc * 0.72 + 4, Tt - r * sc * 0.72 - 2, lab, 'Roboto-Medium', 9.0, GRAY))
    # eje antimaníaco / antidepresivo (a la izquierda, como en el original)
    ax = 78
    ya, yb, ym = T(0, 186)[1], T(0, 404)[1], T(0, 292)[1]
    it.append(line_top(ax, ya + 6, ax, yb - 6, INK, 1.2))
    it.append(path([('m', ax, Y(ya)), ('l', ax - 4.5, Y(ya + 10)), ('l', ax + 4.5, Y(ya + 10)), ('h',)], fill=INK))
    it.append(path([('m', ax, Y(yb)), ('l', ax - 4.5, Y(yb - 10)), ('l', ax + 4.5, Y(yb - 10)), ('h',)], fill=INK))
    it.append(line_top(ax, ym, ax + 8, ym, INK, 1.2))
    it.append(text(ax + 10, T(0, 222)[1], 'antimaníaco', 'Roboto-Bold', 9.8, RED))
    it.append(text(ax + 10, T(0, 370)[1], 'antidepresivo', 'Roboto-Bold', 9.8, BLUE))
    # leyenda de puentes
    ly = 636
    for k, (col, dash, lab) in enumerate(((OCHRE, [1.5, 3], 'equilibrio acetilcolina/dopamina'),
                                          (BLUE, [7, 4], 'equilibrio noradrenalina/acetilcolina'),
                                          (RED, [8, 3, 1.5, 3], 'interacción noradrenalina/serotonina'))):
        x = 68 + k * 182
        it.append(line_top(x, ly, x + 26, ly, col, 1.8, dash=dash))
        para(it, x + 32, ly + 4, lab, 146, size=9.2, lead=11.4)
    para(it, 68, 666, 'Círculos: niveles de actividad propuestos; óvalos: puentes entre sistemas de receptores (pie de la fig. 1 de P328). '
         'NA, noradrenalina; M, muscarínico.', 534, size=9.2, color=GRAY, lead=11.6)
    # ficha
    panel(it, 634, t0, 1141, t1, 'Ficha del modelo', accent=BLUE)
    rows = [('Tipo', 'Hipótesis mecanicista (H) obtenida de forma inductiva: los autores la presentan como el primer modelo derivado solo de datos clínicos y '
                     'preclínicos, sin aportes de teoría ni de opinión (P328, 2015).', NAVY),
            ('Cómo se construyó', 'Una revisión sistemática identificó los tratamientos con resultados claramente positivos o negativos en la depresión bipolar; otra '
                                  'recogió sus propiedades farmacodinámicas, y se compararon (P322, 2012).', NAVY),
            ('Nivel 1', 'Recaptación de noradrenalina y agonismo 5-HT1A, «centrales y más cerca del déficit nuclear»: hipoactividad noradrenérgica y serotoninérgica (P328).', NAVY),
            ('Nivel 2', 'Bloqueo 5-HT2A; bloqueo muscarínico, que desplazaría el equilibrio hacia la noradrenalina sin un exceso que facilite el viraje; '
                        'bloqueo D2/D3 como mecanismo antidepresivo o protector (P328).', NAVY),
            ('Nivel 3', 'Bloqueo α1, que aumenta la función noradrenérgica; bloqueo D1, antimaníaco; el papel histamínico lo ponen en duda los datos '
                        'de la lurasidona (P328).', NAVY),
            ('Tratamientos de partida', 'Con eficacia: quetiapina y olanzapina-fluoxetina (más la lurasidona en 2015). Sin eficacia: aripiprazol, bupropión, '
                                        'lamotrigina, paroxetina, ziprasidona, olanzapina y fluoxetina en monoterapia (P328, tabla 1).', NAVY),
            ('Estado', 'Propuesta no contrastada prospectivamente. La lurasidona encaja (5-HT1A, α1, 5-HT2A, D1–D3), pero no se sabe si inhibe la '
                       'recaptación de noradrenalina, y el 5-HT7 no pudo evaluarse (P328).', PURPLE),
            ('Implicación', 'Desplaza el foco de la recaptación de serotonina: ningún antidepresivo, salvo la fluoxetina, mostró efecto en el TB '
                            'en monoterapia ni combinado, según los autores (P328).', NAVY)]
    y = t0 + 52
    for lab, body, col in rows:
        it.append(text(652, y, lab, 'Roboto-Bold', 11.0, col))
        y = para(it, 652, y + 15, body, 472, size=10.4, lead=13.8) + 9
    if y > t1 - 6:
        import layout31 as L
        L.WARN.append('fkcircles: ficha hasta %.0f' % y)
    note(it, 50, 702, 1141, 'Lectura y límites',
         ['Mecanicista, no empírico de ensayo: los datos de receptores son sobre todo de animales y la eficacia procede de 8 fármacos y una combinación; '
          'el ensayo de lurasidona duró 6 semanas, y los de aripiprazol y ziprasidona fueron positivos a las 6 y se perdieron después (P328, 2015).'],
         t1=786, where='fkcircles')
    return it


# ================================================================== lámina 2 · el perfil de receptores (tabla 1)
AG = ['Aripiprazol', 'Bupropión', 'Lamotrigina', 'Paroxetina', 'Ziprasidona', 'Olanzapina', 'Fluoxetina', 'Quetiapina', 'OFC', 'Lurasidona']
# fila: (etiqueta, [10 celdas], %positivos, %negativos, diferencia)
TAB = [
    ('Recaptación 5-HT', ['+', '-', '+', '+', '+', '-', '+', '-', '+', '-'], '50', '71', '21'),
    ('Recaptación NA', ['-', '+', '+', '+', '+', '-', '+', '+', '+', '?'], '100', '71', '29'),
    ('Recaptación DA', ['-', '+', '+', '-', '-', '-', '-', '-', '-', '-'], '0', '29', '29'),
    ('5-HT1A', ['Pa', 'A', 'A', '-', 'A', 'A', '-', 'A', 'A', 'Pa'], '100', '71', '29'),
    ('5-HT1B', ['-', '-', '-', '-', 'Pa', 'B', '-', '-', 'B', '-'], '50', '14', '36'),
    ('5-HT2A', ['B', '-', '-', '-', 'B', 'B', '-', 'B', 'B', 'B'], '100', '43', '57'),
    ('5-HT2C', ['B', '-', '-', '-', 'B', 'B', 'B', '-', 'B', '-'], '50', '57', '7'),
    ('5-HT3', ['-', '-', '-', '-', '-', 'B', 'B', '-', 'B', '-'], '50', '29', '21'),
    ('α1', ['B', '-', 'A', '-', '-', 'B', '-', 'B', 'B', 'B'], '100', '29', '71'),
    ('α2', ['B', 'A', 'A', '-', '-', '-', 'A', 'B', 'A', 'B'], '', '', ''),
    ('β1', ['-', '-', '-', '-', '-', 'A', '-', '-', 'A', '-'], '50', '14', '36'),
    ('β2', ['-', '-', '-', '-', '-', 'A', '-', '-', 'A', '-'], '50', '14', '36'),
    ('Muscarínico', ['-', '-', '-', 'B', '-', 'B', 'B', 'B', 'B', 'B'], '100', '43', '57'),
    ('Nicotínico', ['-', 'B', 'A', 'B', '-', '-', 'B', '-', 'B', '-'], '50', '43', '7'),
    ('D1', ['-', '-', '-', '-', 'B', 'B', '-', 'B', 'B', 'B'], '100', '29', '71'),
    ('D2', ['Pb', '-', '-', '-', 'B', 'B', '-', 'B', 'B', 'B'], '100', '43', '57'),
    ('D3', ['Pb', '-', '-', '-', 'B', 'B', '-', 'B', 'B', 'B'], '100', '43', '57'),
    ('H1', ['B', '-', '-', '-', '-', 'B', '-', 'B', 'B', '-'], '100', '29', '71'),
    ('GABA-A', ['-', '-', 'B', '-', '-', 'B', 'B', '-', 'B', '-'], '50', '43', '7'),
    ('GABA-B', ['-', '-', '-', '-', '-', '-', 'B', '-', 'B', '-'], '50', '14', '36'),
    ('MAO-A', ['-', '-', '-', '-', '-', '-', 'B', '-', 'B', '-'], '50', '14', '36'),
    ('MAO-B', ['-', '-', '-', '-', '-', '-', 'B', '-', 'B', '-'], '50', '14', '36'),
    ('AChE', ['-', '-', '-', 'B', '-', '-', 'B', '-', 'B', '-'], '50', '29', '21'),
    ('AMPA', ['-', '-', 'B', '-', '-', '-', '-', '-', '-', '-'], '0', '14', '14'),
    ('NMDA', ['-', '-', 'B', 'B', '-', '-', 'B', '-', 'B', '-'], '50', '43', '7'),
    ('Sigma-1', ['-', 'A', '-', 'A', '-', '-', 'A', '-', 'A', '-'], '50', '43', '7'),
    ('Canales de Na', ['-', '-', 'B', 'B', '-', '-', 'B', '-', 'B', '-'], '50', '43', '7'),
    ('Canales de Ca', ['-', '-', 'B', '-', '-', '-', 'B', '-', 'B', '-'], '50', '29', '21'),
]
CST = {'A': (GREEN, WHITE), 'Pa': ((0.84, 0.91, 0.85), GREEN), 'B': (BLUE, WHITE), 'Pb': (INFOFILL, NAVY),
       '+': (PURPLE, WHITE), '?': (SOFT, GRAY)}


def fkreceptors(n, part):
    it = new_page('Perfil de receptores de los tratamientos con y sin eficacia en la depresión bipolar', 'PARTE %s  ·  EFICACIA · MECANISMO' % part,
                  tag_ok('E · P328 (2015), tabla 1, que reproduce P322 (2012) y añade la lurasidona | E · afinidades sobre todo preclínicas | I · lectura del atlas'), n)
    subtitle(it, 'La diferencia de porcentajes entre tratamientos eficaces e ineficaces ordena las dianas: α1, D1 y H1 primero; recaptación de NA y 5-HT1A, después.')
    t0, t1 = 128.0, 690.0
    panel(it, 50, t0, 860, t1, 'Tabla 1 de P328: propiedad por fármaco y diferencia entre grupos', accent=NAVY)
    x0, lw, cw, pw = 66, 118, 47, 46
    y0 = t0 + 50
    # cabecera: grupos
    xs = x0 + lw
    it.append(rect_top(xs + 2, y0 - 12, xs + 7 * cw - 2, y0 + 2, 4, fill=MANL))
    _ctext(it, xs + 3.5 * cw, y0, 'sin eficacia en ensayos (7)', 'Roboto-Bold', 9.4, RED)
    it.append(rect_top(xs + 7 * cw + 2, y0 - 12, xs + 10 * cw - 2, y0 + 2, 4, fill=(0.84, 0.91, 0.85)))
    _ctext(it, xs + 8.5 * cw, y0, 'con eficacia (3)', 'Roboto-Bold', 9.4, GREEN)
    _ctext(it, xs + 10 * cw + 1.5 * pw, y0, '% y diferencia *', 'Roboto-Bold', 9.4, NAVY)
    yh = y0 + 30
    for k, a in enumerate(AG):
        cxk = xs + k * cw + cw / 2
        _ctext(it, cxk, yh - 8, a[:5] + ('.' if len(a) > 5 else ''), 'Roboto-Bold', 8.6, NAVY)
    for k, h in enumerate(('% efic.', '% inef.', 'dif.')):
        _ctext(it, xs + 10 * cw + k * pw + pw / 2, yh - 8, h, 'Roboto-Bold', 8.6, NAVY)
    it.append(text(x0, yh - 8, 'Diana', 'Roboto-Bold', 9.4, NAVY))
    rh = 15.0
    y = yh
    xe = xs + 10 * cw + 3 * pw
    it.append(line_top(x0, y, xe, y, LINE, 0.8))
    for i, (lab, cells, pp, pn, d) in enumerate(TAB):
        if i % 2:
            it.append(rect_top(x0, y, xe, y + rh, 0, fill=(0.975, 0.97, 0.955)))
        it.append(text(x0 + 2, y + rh * 0.7, lab, 'Roboto-Regular', 9.8, INK))
        for k, v in enumerate(cells):
            a0 = xs + k * cw
            if v in CST:
                f, fg = CST[v]
                it.append(rect_top(a0 + 4, y + 2, a0 + cw - 4, y + rh - 2, 4, fill=f))
                _ctext(it, a0 + cw / 2, y + rh * 0.7, v, 'Roboto-Bold', 9.0, fg)
            else:
                _ctext(it, a0 + cw / 2, y + rh * 0.7, '–', 'Roboto-Regular', 9.0, LINE)
        for k, v in enumerate((pp, pn, d)):
            a0 = xs + 10 * cw + k * pw
            if k == 2 and v:
                dv = int(v)
                sign_pos = int(pp) > int(pn)
                col = GREEN if sign_pos else RED
                it.append(rect_top(a0 + 4, y + 2, a0 + 4 + (pw - 8) * dv / 71.0, y + rh - 2, 3, fill=col, alpha=0.30))
            _ctext(it, a0 + pw / 2, y + rh * 0.7, v or '—', 'Roboto-Bold' if k == 2 else 'Roboto-Regular', 9.0, INK)
        y += rh
    it.append(line_top(x0, y, xe, y, LINE, 0.8))
    it.append(line_top(xs + 7 * cw, yh - 20, xs + 7 * cw, y, OCHRE, 1.0, dash=[3, 3]))
    it.append(line_top(xs + 10 * cw, yh - 20, xs + 10 * cw, y, NAVY, 1.0, dash=[3, 3]))
    para(it, x0, y + 16, 'A, agonista; Pa, agonista parcial; B, bloqueante; Pb, bloqueante parcial; +, inhibición; ?, sin datos. OFC, olanzapina-fluoxetina. '
         '* Los porcentajes excluyen la lurasidona; en el grupo eficaz se calculan con dos tratamientos (quetiapina y OFC), así que solo pueden valer 0, 50 o 100. '
         'Barra verde: más frecuente en los eficaces; roja: en los ineficaces. Se omiten las filas sin ningún efecto (recaptación de glutamato y de GABA, '
         'melatonina M1 y M2) y la de actividad epiléptica.', 776, size=8.8, color=GRAY, lead=11.0)
    panel(it, 874, t0, 1141, t1, 'Cómo leer la tabla', accent=OCHRE)
    yy = t0 + 52
    for lab, body, col in (
            ('Orden de 2012', 'Diferencia de 71 puntos: α1, D1 e H1; de 57: 5-HT2A, muscarínico, D2 y D3; de 29: recaptación de NA y 5-HT1A. Es el orden que '
                              'el resumen de P322 da como «predictores» (2012).', NAVY),
            ('Relectura de 2015', 'P328 sitúa en el centro la recaptación de NA y el 5-HT1A, que la tabla coloca en el último escalón: es una interpretación '
                                  'de los autores, no una nueva cifra.', PURPLE),
            ('La serotonina', 'La recaptación de 5-HT es más frecuente en los ineficaces (71 %) que en los eficaces (50 %).', NAVY),
            ('Discrepancia', 'En la tabla, la lurasidona figura con bloqueo muscarínico; el texto del mismo artículo le atribuye una afinidad muscarínica '
                             'despreciable. Se transcribe la tabla y se señala.', RED),
            ('Clasificación', 'Olanzapina y fluoxetina figuran como ineficaces en monoterapia; su combinación, como eficaz.', NAVY),
            ('Lo que no recoge', 'El receptor 5-HT7, de alta afinidad para la lurasidona, no está en el modelo: sin datos de los demás fármacos, su papel '
                                 'antidepresivo no puede probarse ni descartarse (P328).', NAVY)):
        it.append(text(892, yy, lab, 'Roboto-Bold', 10.6, col))
        yy = para(it, 892, yy + 14, body, 232, size=9.8, lead=12.8) + 9
    if yy > t1 - 6:
        import layout31 as L
        L.WARN.append('fkreceptors: lectura hasta %.0f' % yy)
    note(it, 50, 702, 1141, 'Lectura y límites',
         ['Con dos tratamientos eficaces en el denominador, una diferencia de porcentajes no es una medida de asociación: ordena hipótesis. Los autores '
          'reconocen sesgo de publicación, datos sobre todo animales y efectos que dependen de la región cerebral (P328, 2015).'], t1=786, where='fkreceptors')
    return it


for _f in (fkcircles, fkreceptors):
    _f.nofix = True

NEW50 = [fkcircles, fkreceptors]
PLACE = [('12', 'fk_dep', fkcircles), ('12', 'fkcircles', fkreceptors)]
