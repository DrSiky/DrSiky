"""Atlas v5.21 y v5.22 · paneles al pie de láminas existentes (P1438–P1441).

1. crad05 (cap. 10): dos lecturas de los estudios de familias, el gradiente de 1982 y la transmisión separada de 2014.
2. kraepeds (cap. 2): cómo se apartó Kraepelin del modelo de Kirn entre la primera y la sexta edición.
"""
from pages194 import componer, _logx, _lin, _whisk, dot, text, rect_top, line_top, ctext
from pages194 import B, M, R, PURPLE, TEAL, OCHRE, INK, GRAY, LINE


def f_familias(it, x, y):
    s = 10.2
    it.append(text(x, y, 'Trastorno afectivo mayor en familiares, 1982 (P1438)', B, s, GRAY))
    X = _lin(x + 88, x + 222, 0, 40)
    yy = y + 24
    for lab, v, c in (('Esquizoafectivo', 37, PURPLE), ('Bipolar I', 24, PURPLE), ('Bipolar II', 25, PURPLE),
                      ('Unipolar', 20, PURPLE), ('Controles', 7, GRAY)):
        it.append(text(x, yy + 3.5, lab, M, s, INK))
        it.append(rect_top(X(0), yy - 7, X(v), yy + 7, 1, fill=c, stroke=None, lw=0))
        it.append(text(X(v) + 6, yy + 3.5, '%d %%' % v, B, s, c))
        yy += 22
    it.append(text(x, yy + 6, 'Cada fila, el diagnóstico del probando.', R, 9.4, GRAY))
    g = x + 284
    it.append(text(g, y, 'OR de agregación familiar, 2014 (IC 95 %, escala logarítmica)', B, s, GRAY))
    X = _logx(g + 166, g + 306, 0.5, 21)
    y0 = y + 24
    for v in (0.5, 1, 2, 5, 10, 20):
        it.append(line_top(X(v), y0 - 12, X(v), y0 + 100, stroke=GRAY if v == 1 else LINE, lw=1.0 if v == 1 else 0.5))
        ctext(it, X(v), y0 + 112, ('%g' % v).replace('.', ','), R, 9.0, GRAY)
    for lab, v, a, z, t, c in (('Bipolar I (P1439)', 8.40, 3.27, 20.97, '8,40 (3,27–20,97)', TEAL),
                               ('Manía (P1440)', 6.4, 2.2, 18.7, '6,4 (2,2–18,7)', TEAL),
                               ('Depresión mayor (P1439)', 2.26, 1.58, 3.22, '2,26 (1,58–3,22)', TEAL),
                               ('Episodio depresivo (P1440)', 2.0, 1.5, 2.7, '2,0 (1,5–2,7)', TEAL),
                               ('Manía y depresión (P1440)', 0.7, 0.5, 1.1, '0,7 (0,5–1,1)', OCHRE)):
        it.append(text(g, y0 + 3.5, lab, M, s, INK))
        _whisk(it, X, y0, a, z, c, lw=1.6)
        dot(it, X(v), y0, 4.6, c)
        it.append(text(g + 316, y0 + 3.5, t, M, s, c))
        y0 += 22


PANELES = [
    ('kraepeds', 'P1441 (2027)', PURPLE, 1045, 'De Kirn a la sexta edición: cómo se formó el concepto (P1441, 2027)',
     'Kendler cotejó las seis primeras ediciones con la monografía de Kirn sobre las psicosis periódicas (1878), y con Falret y Baillarger '
     '(1854). En 1883, Kraepelin las ve como Kirn: raras, crónicas y con deterioro. Reconoció haberlo seguido más por convención que por '
     'convicción; en 1896 lo critica, pero conserva las tres formas periódicas, y en 1899 rechaza sus premisas.', None),
    ('crad05', 'P1438 (1982), P1439 y P1440 (2014)', TEAL, 318, '¿Una vulnerabilidad o dos? Estudios de familias (P1438–P1440)',
     'En 1.254 familiares, Gershon vio un gradiente compatible con umbrales de una misma vulnerabilidad. En 2.082 (Merikangas) y '
     '1.734 (Lausana), manía y depresión se agregaron por separado, y el bipolar II o la hipomanía, sin especificidad. No miden lo '
     'mismo: el primero suma todo trastorno afectivo; los otros separan episodios; «manía y depresión» es la agregación cruzada. Los gemelos (p. %(twins)d) y las familias suecas '
     '(p. %(rg)d) sí muestran solapamiento: la cuestión sigue abierta (E4, I).', f_familias),
]


def apply(pages, pos):
    return componer(pages, dict(pos, rg=pos['twins'] + 1), PANELES, tope=728, piso=600)
