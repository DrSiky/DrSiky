"""Atlas v5.21 · dos paneles al pie de láminas existentes (P1438–P1441).

1. crad05 (cap. 10): dos lecturas de los estudios de familias, el gradiente de 1982 y la transmisión separada de 2014.
2. kraepeds (cap. 2): cómo se apartó Kraepelin del modelo de Kirn entre la primera y la sexta edición.
"""
from pages194 import componer, _head, _bosque, _logx, _lin, text, rect_top, line_top, ctext
from pages194 import B, M, R, NAVY, PURPLE, TEAL, OCHRE, INK, GRAY, LINE, WHITE


def f_familias(it, x, y):
    _head(it, x, y, 'Trastorno afectivo mayor en familiares, 1982 (P1438)')
    X = _lin(x + 88, x + 248, 0, 40)
    yy = y + 9
    for lab, v, c in (('Esquizoafectivo', 37, PURPLE), ('Bipolar I', 24, PURPLE), ('Bipolar II', 25, PURPLE),
                      ('Unipolar', 20, PURPLE), ('Controles', 7, GRAY)):
        it.append(text(x, yy + 8, lab, M, 8.5, INK))
        it.append(rect_top(X(0), yy, X(v), yy + 10, 1, fill=c, stroke=None, lw=0))
        it.append(text(X(v) + 5, yy + 8, '%d %%' % v, B, 8.4, c))
        yy += 14
    it.append(text(x, yy + 8, 'Filas: diagnóstico del probando.', R, 7.6, GRAY))
    g = x + 272
    _head(it, g, y, 'OR de agregación familiar, 2014 (IC 95 %)')
    X = _logx(g + 158, g + 288, 0.5, 21)
    _bosque(it, y + 14, X, [('Bipolar I (P1439)', 8.40, 3.27, 20.97, '8,40 (3,27–20,97)', TEAL),
                            ('Manía (P1440)', 6.4, 2.2, 18.7, '6,4 (2,2–18,7)', TEAL),
                            ('Depresión mayor (P1439)', 2.26, 1.58, 3.22, '2,26 (1,58–3,22)', TEAL),
                            ('Episodio depresivo (P1440)', 2.0, 1.5, 2.7, '2,0 (1,5–2,7)', TEAL),
                            ('Cruce manía–depresión (P1440)', 0.7, 0.5, 1.1, '0,7 (0,5–1,1)', OCHRE)],
            g, g + 296, (0.5, 1, 2, 5, 10, 20), ref=1, lead=14)


def f_kirn(it, x, y):
    pasos = [('I · 1883', 'Sigue a Kirn: psicosis raras,', 'crónicas y con deterioro', WHITE),
             ('II–IV · 1887–1893', 'Duda del modelo; manía y', 'melancolía, capítulos aparte', WHITE),
             ('V · 1896', 'Critica a Kirn; caen esos dos', 'capítulos, quedan tres formas', WHITE),
             ('VI · 1899', 'Reúne los cuadros y rechaza', 'las premisas de Kirn', PURPLE)]
    w, gap = 124, 13
    for k, (t, a, b, f) in enumerate(pasos):
        x0 = x + k * (w + gap)
        c1, c2 = (WHITE, WHITE) if f == PURPLE else (PURPLE, INK)
        it.append(rect_top(x0, y - 6, x0 + w, y + 34, 4, fill=f, stroke=PURPLE, lw=1))
        ctext(it, x0 + w / 2, y + 5.5, t, B, 8.8, c1)
        ctext(it, x0 + w / 2, y + 17, a, R, 8.0, c2)
        ctext(it, x0 + w / 2, y + 27, b, R, 8.0, c2)
        if k:
            ym = y + 14
            it.append(line_top(x0 - gap + 1.5, ym, x0 - 2, ym, stroke=PURPLE, lw=1.2))
            it.append(line_top(x0 - 5.5, ym - 3, x0 - 2, ym, stroke=PURPLE, lw=1.2))
            it.append(line_top(x0 - 5.5, ym + 3, x0 - 2, ym, stroke=PURPLE, lw=1.2))


PANELES = [
    ('kraepeds', 'P1441 (2027)', PURPLE, 486, 'De Kirn a la sexta edición: cómo se formó el concepto (P1441, 2027)',
     'Kendler cotejó las seis primeras ediciones con Falret y Baillarger (1854) y con la monografía de Kirn sobre las psicosis periódicas (1878). '
     'Kraepelin admitió que al principio había seguido a Kirn más por convención que por convicción.', f_kirn),
    ('crad05', 'P1438 (1982), P1439 y P1440 (2014)', TEAL, 352, '¿Una vulnerabilidad o dos? Estudios de familias (P1438–P1440)',
     'En 1.254 familiares, Gershon vio un gradiente compatible con umbrales de una misma vulnerabilidad. En 2.082 (Merikangas) y '
     '1.734 (Lausana), manía y depresión se agregaron por separado, y el bipolar II o la hipomanía, sin especificidad. No miden lo '
     'mismo: el primero suma todo trastorno afectivo; los otros separan episodios. Los gemelos (p. %(twins)d) y las familias suecas '
     '(p. %(rg)d) sí muestran solapamiento: la cuestión sigue abierta (E4, I).', f_familias),
]


def apply(pages, pos):
    return componer(pages, dict(pos, rg=pos['twins'] + 1), PANELES, tope=728)
