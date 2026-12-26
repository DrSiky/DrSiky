"""Atlas v5.21 a v5.24 · paneles al pie de láminas existentes (P1438–P1446; P83 y P559).

1. crad05 (cap. 10): dos lecturas de los estudios de familias, el gradiente de 1982 y la transmisión separada de 2014.
2. kraepeds (cap. 2): cómo se apartó Kraepelin del modelo de Kirn entre la primera y la sexta edición.
3. mania11 (cap. 12): fármacos que la red de 2011 no incluía su lugar en la de 2022 y la iloperidona (P1442).
4. bp2dep (cap. 12): antipsicóticos que han superado al placebo en la depresión del bipolar II y en su forma mixta.
"""
import pages46 as P46
from pages194 import componer, _logx, _lin, _whisk, dot, text, rect_top, line_top, ctext
from pages194 import B, M, R, PURPLE, TEAL, OCHRE, INK, GRAY, LINE, WHITE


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



def f_redes(it, x, y):
    """Fármacos ausentes de la red de 2011: qué dice cada red (S, supera al placebo; N, no lo supera; -, no incluido)."""
    cols = (('Olanzapina', ''), ('Cariprazina', ''), ('Paliperidona', ''), ('Tamoxifeno', ''), ('Brexpiprazol', ''),
            ('Iloperidona', ''), ('Olanzapina-', 'samidorfano'))
    X = [x + 136 + 63 * k for k in range(7)]
    for cx, (a, b) in zip(X, cols):
        ctext(it, cx, y + (0 if b else 5), a, M, 9.0, INK)
        if b:
            ctext(it, cx, y + 10, b, M, 9.0, INK)
    yy = y + 29
    for lab, v in (('Red de 2011 (P83)', 'S------'), ('Red de 2022 (P559)', 'SSSSN--')):
        it.append(line_top(x, yy - 12, X[-1] + 32, yy - 12, stroke=LINE, lw=0.6))
        it.append(text(x, yy + 3.5, lab, B, 9.6, GRAY))
        for cx, s in zip(X, v):
            if s == '-':
                ctext(it, cx, yy + 3.2, 'no figura', R, 8.8, GRAY)
            else:
                dot(it, cx, yy, 5.0, TEAL if s == 'S' else WHITE, stroke=TEAL, lw=1.4)
        yy += 23
    it.append(line_top(x, yy - 12, X[-1] + 32, yy - 12, stroke=LINE, lw=0.6))
    dot(it, x + 5, yy, 4.0, TEAL)
    it.append(text(x + 14, yy + 3.2, 'supera al placebo', R, 9.0, GRAY))
    dot(it, x + 110, yy, 4.0, WHITE, stroke=TEAL, lw=1.4)
    it.append(text(x + 119, yy + 3.2, 'estudiado, sin superarlo', R, 9.0, GRAY))


def f_bp2(it, x, y):
    """Ensayos con placebo por fármaco: población, resultado y qué parte del bipolar II cubren."""
    c = (0, 72, 282, 500, 556)
    for dx, t in zip(c[1:3], ('Ensayo y población', 'MADRS frente a placebo')):
        it.append(text(x + dx, y, t, B, 9.4, GRAY))
    for dx, a in ((c[3], 'TB II'), (c[4], 'TB II mixto')):
        ctext(it, x + dx, y, a, B, 9.4, GRAY)
    yy = y + 18
    for f, e, r, a, b in (
            ('Quetiapina', '351 con TB II, post hoc de dos ECA (P1444)', '−17,1 y −17,9 frente a −13,3', 1, 0),
            ('Lumateperona', '377 con TB I o TB II (P266)', '−4,6 de diferencia; separa en ambos', 1, 0),
            ('Ziprasidona', '73 con TB II o TDM mixtos (P254)', 'p = 0,0038; más efecto en TB II', 0, 1),
            ('Lurasidona', '209 con TDM mixto, sin TB II (P692)', '−20,5 frente a −13,0', 0, 2)):
        it.append(line_top(x, yy - 11, x + 588, yy - 11, stroke=LINE, lw=0.6))
        it.append(text(x, yy + 3.2, f, M, 9.6, INK))
        it.append(text(x + c[1], yy + 3.2, e, R, 9.0, GRAY))
        it.append(text(x + c[2], yy + 3.2, r, R, 9.0, GRAY))
        for dx, v in ((c[3], a), (c[4], b)):
            if v:
                dot(it, x + dx, yy, 4.8, TEAL if v == 1 else WHITE, stroke=TEAL, lw=1.4)
            else:
                ctext(it, x + dx, yy + 3.2, '–', R, 9.0, GRAY)
        yy += 19
    it.append(line_top(x, yy - 11, x + 588, yy - 11, stroke=LINE, lw=0.6))
    dot(it, x + 5, yy, 3.8, TEAL)
    it.append(text(x + 14, yy + 3, 'superó al placebo', R, 9.0, GRAY))
    dot(it, x + 112, yy, 3.8, WHITE, stroke=TEAL, lw=1.4)
    it.append(text(x + 121, yy + 3, 'extrapolación desde el TDM mixto', R, 9.0, GRAY))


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
    ('mania11', 'P559 (2022), P1442 (2024), P1443 (2021)', TEAL, 478, 'Qué fármacos no estaban en la red de 2011 (P83, P559, P1442 y P1443)',
     'La red de 2011 reunió ensayos hasta noviembre de 2010. La de 2022 (p. NMA) confirma los diez y suma cariprazina, paliperidona y tamoxifeno (E2). '
     'Después, la iloperidona superó al placebo en 414 adultos (−4,0 puntos en la YMRS; E3): son, al menos, catorce. La olanzapina-samidorfano se apoya en la '
     'olanzapina oral (D07) y no se cuenta aparte. El brexpiprazol no superó al placebo en dos ensayos; la lurasidona no figura en ninguna red. La lumateperona lo '
     'superó en dos, comunicados por el fabricante en 2026 y aún sin artículo (NCT06462586, NCT06462612). Clozapina y amisulprida solo tienen ensayos abiertos publicados (pp. CLOZ y AMI).', f_redes),
    ('bp2dep', 'P266 (2021), P254 (2012), P692 (2016), P1444 (2008), P1445 (2010), P1446 (2013)', TEAL, 440, 'Antipsicóticos en el bipolar II: qué ha superado al placebo',
     'En la depresión del bipolar II han superado al placebo la quetiapina y la lumateperona; en su forma mixta, también la ziprasidona, en un solo ensayo pequeño. '
     'La lurasidona es eficaz en el bipolar I y en la depresión mayor con rasgos mixtos; en la depresión mixta del bipolar II es una extrapolación razonable (I). La asenapina '
     'se apoya en análisis de episodios mixtos del bipolar I (P318; p. ASEN): como adyuvante en la depresión mixta es también una extrapolación (I). En la hipomanía mixta, la quetiapina añadida mejoró la depresión, no la manía (55 pacientes, P1446), '
     'y el uso de ziprasidona se extrapola de la manía disfórica (P1445).', f_bp2),
]


def apply(pages, pos):
    def pag(v):
        for k, c in (('NMA', 'nma69'), ('CLOZ', 'cloztime'), ('AMI', 'offlab26'), ('ASEN', 'asenareceptors')):
            v = v.replace(k, str(pos[c])) if isinstance(v, str) and k in v else v
        return v
    pan = [tuple(pag(v) for v in p) for p in PANELES]
    return componer(pages, dict(pos, rg=pos['twins'] + 1, mania11=P46.PG(125), bp2dep=P46.PG(129)), pan, tope=728, piso=600)
