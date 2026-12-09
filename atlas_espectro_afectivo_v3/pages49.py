"""Atlas v4.0 · mapa de evidencia por fase según Fountoulakis (2015): cuatro láminas nativas de la v4.0.

Fuente única: Fountoulakis KN, *Bipolar Disorder: An Evidence-Based Guide to Manic Depression*, Springer-Verlag, Berlín y
Heidelberg, 2015 (L14), capítulo 16, «Biological Therapies», tablas 16.1–16.9 (págs. 470–478). El autor declara que la búsqueda
bibliográfica llega hasta agosto de 2014 y que gradúa los datos con una modificación del método PORT, solo por eficacia (pág. 470).
Las tablas se transcriben celda a celda; el atlas solo traduce los nombres, ordena alfabéticamente en español y omite, en las
tablas de combinación, las filas sin ningún dato (se enumeran al pie). Los grados son del autor (E, 2014); la lectura es del atlas
(I). No son recomendaciones.

Las remisiones de página se resuelven al construir (`PG`, `POS`), como en pages48."""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, card_row, subtitle, para, GREEN, SOFT, MANL  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, INFOFILL

PG = None
POS = {}


def pg_old(p151):
    return PG(p151)


GREENL = (0.84, 0.91, 0.85)
SRC = 'L14 (Fountoulakis, 2015; datos hasta agosto de 2014)'

# celda → (relleno, color del texto, texto mostrado)
STYLE = {
    'A': (GREEN, WHITE, 'A'), 'B': (TEAL, WHITE, 'B'), 'Eq': (OCHRE, WHITE, 'Eq'), 'C': (INFOFILL, NAVY, 'C'),
    'D': (SOFT, GRAY, 'D'), 'Neg': (RED, WHITE, 'Neg'), 'Neg*': (RED, WHITE, 'Neg*'), 'Sí': (GREENL, GREEN, 'Sí'), 'No': (MANL, RED, 'No'),
}


def _cell(it, x0, x1, top, h, v, fs):
    if v in ('', '–', '-'):
        it.append(text((x0 + x1) / 2 - 3, top + h * 0.68, '–', 'Roboto-Regular', fs, LINE))
        return
    if v in STYLE:
        fill, fg, s = STYLE[v]
        it.append(rect_top(x0 + 3, top + 2, x1 - 3, top + h - 2, 4, fill=fill))
        it.append(text((x0 + x1) / 2 - sw(s, 'Roboto-Bold', fs) / 2, top + h * 0.68, s, 'Roboto-Bold', fs, fg))
        return
    it.append(text((x0 + x1) / 2 - sw(v, 'Roboto-Medium', fs) / 2, top + h * 0.68, v, 'Roboto-Medium', fs, INK))


def _grid(it, x0, y0, label_w, cols, rows, rh=17.0, fs=10.2, hfs=9.6):
    """cols = [(cabecera con \\n, ancho)]; rows = [(etiqueta, [celdas])]. Devuelve la y final."""
    hl = max(len(c[0].split('\n')) for c in cols)
    x = x0 + label_w
    for ttl, w in cols:
        for k, ln in enumerate(ttl.split('\n')):
            it.append(text(x + w / 2 - sw(ln, 'Roboto-Bold', hfs) / 2, y0 + k * 12, ln, 'Roboto-Bold', hfs, NAVY))
        x += w
    it.append(text(x0, y0 + (hl - 1) * 12, 'Fármaco o modalidad', 'Roboto-Bold', hfs, NAVY))
    y = y0 + (hl - 1) * 12 + 8
    x1 = x0 + label_w + sum(w for _, w in cols)
    it.append(line_top(x0, y, x1, y, LINE, 0.8))
    for i, (lab, cells) in enumerate(rows):
        if i % 2 == 1:
            it.append(rect_top(x0, y, x1, y + rh, 0, fill=(0.975, 0.97, 0.955)))
        it.append(text(x0 + 2, y + rh * 0.68, lab, 'Roboto-Regular', fs, INK))
        x = x0 + label_w
        for (ttl, w), v in zip(cols, cells):
            _cell(it, x, x + w, y, rh, v, fs - 0.6)
            x += w
        y += rh
    it.append(line_top(x0, y, x1, y, LINE, 0.8))
    return y


def _legend(it, x0, x1, y, compact=False):
    """Escala de la tabla 16.1 (pág. 471) y clasificación binaria (pág. 470)."""
    items = [('A', 'Al menos un ensayo controlado con placebo de tamaño suficiente; si hay ensayos con comparador de resultado distinto, solo cuenta el de placebo.'),
             ('B', 'Al menos un ensayo aleatorizado y doble ciego que no cumple todo lo anterior (muestra muy pequeña o sin placebo).'),
             ('Eq', 'Datos equívocos: un ensayo positivo y otro negativo, solo ensayos fallidos pero no negativos, metaanálisis positivo; está por encima de C.'),
             ('C', 'Un doble ciego de diseño especial (ABA, discontinuación), un abierto con comparador o prospectivo, o dos abiertos de más de 10 pacientes.'),
             ('D', 'Series prospectivas de al menos 10 pacientes o grandes revisiones retrospectivas, con apoyo de opinión experta.'),
             ('Neg', 'Datos negativos.'),
             ('Sí', 'Clasificación binaria por dominio: eficaz («sí») o probado que no lo es («no»); «–», sin datos (pág. 470).')]
    if compact:
        items = items[:6] + [('Sí', 'Eficaz en ese dominio; «No», probado que no; «–», sin datos (pág. 470).')]
    for k, body in items:
        fill, fg, s = STYLE[k]
        it.append(rect_top(x0, y - 11, x0 + 34, y + 5, 4, fill=fill))
        it.append(text(x0 + 17 - sw(s, 'Roboto-Bold', 9.6) / 2, y + 1, s, 'Roboto-Bold', 9.6, fg))
        y = para(it, x0 + 44, y, body, x1 - x0 - 44, size=9.2 if compact else 9.8, lead=11.6 if compact else 12.6) + (4 if compact else 6)
    return y


def _foot_empty(it, x0, x1, y, names, what):
    return para(it, x0, y, '%s sin ningún dato en la tabla original, omitidos aquí: %s.' % (what, ', '.join(names)),
                x1 - x0, size=9.4, color=GRAY, lead=12.4)


# ================================================================== manía aguda (tablas 16.2 y 16.3)
MANIA = [  # inicio del efecto (día), global, núcleo maníaco, síntomas depresivos, psicóticos, agitación
    ('Amisulprida', ['–', 'C', '–', '–', '–', '–']),
    ('Aripiprazol', ['2–4', 'A', '–', 'Sí', 'Sí', '–']),
    ('Asenapina', ['2', 'A', '–', 'Eq', '–', '–']),
    ('Carbamazepina', ['14', 'A', 'Sí', 'Sí', '–', '–']),
    ('Cariprazina', ['4', 'A', 'Sí', 'No', '–', '–']),
    ('Clorpromazina', ['–', 'B', '–', '–', '–', '–']),
    ('Clozapina', ['–', 'C', '–', '–', '–', '–']),
    ('EMT', ['–', 'C', '–', '–', '–', '–']),
    ('Eslicarbazepina', ['–', 'Neg', '–', '–', '–', '–']),
    ('Gabapentina', ['–', 'Neg', '–', '–', '–', '–']),
    ('Haloperidol', ['4', 'A', 'No', 'No', 'Sí', 'Sí']),
    ('Lamotrigina', ['–', 'Neg', '–', '–', '–', '–']),
    ('Licarbazepina', ['–', 'Neg', '–', '–', '–', '–']),
    ('Litio', ['7', 'A', 'Eq', 'No', 'No', '–']),
    ('Loxapina inhalada', ['–', '–', '–', '–', '–', 'Sí']),
    ('Olanzapina', ['2–7', 'A', 'Sí', 'Sí', 'Sí', 'Sí']),
    ('Oxcarbazepina', ['–', 'C', '–', '–', '–', '–']),
    ('Paliperidona', ['2', 'A', '–', '–', '–', '–']),
    ('Perfenazina', ['–', '–', '–', '–', '–', '–']),
    ('Quetiapina', ['4', 'A', '–', 'Sí', 'Sí', '–']),
    ('Risperidona', ['3', 'A', '–', 'Sí', 'Sí', '–']),
    ('Tamoxifeno', ['5', 'A', 'Sí', 'No', 'Sí', '–']),
    ('TEC', ['–', 'C', '–', '–', '–', '–']),
    ('Topiramato', ['–', 'Neg', '–', '–', '–', '–']),
    ('Valproato', ['5–15', 'A', 'No', 'No', '–', 'Sí']),
    ('Verapamilo', ['–', 'Neg', '–', '–', '–', '–']),
    ('Ziprasidona', ['2', 'A', 'Sí', 'Eq', 'Sí', '–']),
]
MANIA_COMB = [  # con estabilizador (MS), carbamazepina, lamotrigina, litio, valproato, antipsicótico de primera generación
    ('Aripiprazol', ['A', '–', '–', 'A', 'A', '–']),
    ('Asenapina', ['A', '–', '–', 'A', 'A', '–']),
    ('Gabapentina', ['Neg', '–', '–', '–', '–', '–']),
    ('Haloperidol', ['–', 'B', '–', 'A', 'A', '–']),
    ('Litio', ['–', 'B', '–', '–', '–', '–']),
    ('Olanzapina', ['Sí', 'Neg', '–', 'A', 'A', '–']),
    ('Oxcarbazepina', ['–', '–', '–', 'B', '–', '–']),
    ('Paliperidona', ['Neg', '–', '–', 'Neg', 'Neg', '–']),
    ('Quetiapina', ['A', '–', '–', 'A', 'A', '–']),
    ('Risperidona', ['–', 'A', '–', 'A', 'A', '–']),
    ('Topiramato', ['Neg', '–', '–', '–', '–', '–']),
    ('Valproato', ['–', '–', '–', '–', '–', 'Sí']),
    ('Ziprasidona', ['A', '–', '–', 'Neg', '–', '–']),
]
MANIA_COMB_EMPTY = ['amisulprida', 'carbamazepina', 'cariprazina', 'clorpromazina', 'clozapina', 'TEC', 'eslicarbazepina', 'lamotrigina',
                    'licarbazepina', 'loxapina inhalada', 'perfenazina', 'tamoxifeno', 'EMT']
COMB_COLS = [('con\nestab.', 41), ('con\nCBZ', 41), ('con\nLTG', 41), ('con\nlitio', 41), ('con\nVPA', 41), ('con\nAPG', 41)]


def fk_mania(n, part):
    it = new_page('Manía aguda: grados de evidencia por fármaco según Fountoulakis (2015)', 'PARTE %s  ·  EFICACIA · MANÍA' % part,
                  tag_ok('E · L14, tablas 16.1–16.3 (págs. 471–472), datos hasta agosto de 2014 | I · transcripción; no es una recomendación | relación con pp. %d y %d'
                         % (pg_old(125), pg_old(128))), n)
    subtitle(it, 'Trece fármacos alcanzan el grado A en monoterapia y seis tienen datos negativos; el autor separa la eficacia global de la de cada dominio sintomático.')
    t0, t1 = 128.0, 690.0
    panel(it, 50, t0, 700, t1, 'Monoterapia (tabla 16.2, pág. 471)', accent=RED)
    cols = [('Inicio del\nefecto (día)', 78), ('Global', 66), ('Núcleo\nmaníaco', 72), ('Síntomas\ndepresivos', 78), ('Síntomas\npsicóticos', 78), ('Agitación', 72)]
    _grid(it, 68, t0 + 52, 188, cols, MANIA, rh=17.6)
    panel(it, 714, t0, 1141, 474, 'Combinación (tabla 16.3, pág. 472)', accent=OCHRE)
    y = _grid(it, 732, t0 + 52, 138, COMB_COLS, MANIA_COMB, rh=17.6)
    _foot_empty(it, 732, 1123, y + 18, MANIA_COMB_EMPTY, 'Fármacos')
    panel(it, 714, 486, 1141, t1, 'Escala del autor (tabla 16.1, pág. 471)', accent=NAVY)
    _legend(it, 732, 1123, 526, compact=True)
    note(it, 50, 702, 1141, 'Lectura y límites',
         ['El grado A global del litio coexiste con «Eq» en el núcleo maníaco y «No» en síntomas depresivos y psicóticos: el grado global no informa de los dominios. '
          'APG, antipsicótico de primera generación; CBZ, carbamazepina; LTG, lamotrigina; VPA, valproato. Fuente única de 2014.'], t1=786, where='fk_mania')
    return it


# ================================================================== depresión bipolar aguda (tablas 16.4, 16.5 y 16.9)
DEP = [  # monoterapia, TB I, TB II, núcleo depresivo | ansiedad, ciclación rápida, riesgo de viraje (tabla 16.9)
    ('Aripiprazol', ['Eq', '–', '–', '–', '–', '–', 'No']),
    ('Bupropión', ['–', '–', '–', '–', '–', '–', 'No']),
    ('Carbamazepina', ['Eq', '–', '–', '–', '–', '–', '–']),
    ('Desipramina', ['–', '–', '–', '–', '–', '–', 'Sí']),
    ('Escitalopram', ['C', '–', 'C', '–', '–', '–', 'No']),
    ('Fluoxetina', ['A', '–', '–', '–', '–', '–', '–']),
    ('Gabapentina', ['Neg', '–', '–', '–', '–', '–', '–']),
    ('Imipramina', ['C', '–', '–', '–', '–', '–', 'Sí']),
    ('Lamotrigina', ['Eq', '–', 'Eq', 'Sí', '–', '–', '–']),
    ('Litio', ['Neg', '–', 'Eq', '–', 'Neg', 'Eq', '–']),
    ('Lurasidona', ['A', '–', '–', 'Sí', 'Sí', '–', '–']),
    ('Olanzapina', ['Eq', 'Eq', '–', 'Eq', '–', '–', 'No']),
    ('Olanzapina-fluoxetina', ['A', 'Sí', '–', 'Sí', '–', '–', 'No']),
    ('Paroxetina', ['Neg', 'No', 'No', '–', 'Sí', 'No', 'No']),
    ('Quetiapina', ['A', 'Sí', 'Sí', 'Sí', 'Sí', 'Sí', 'No']),
    ('Risperidona', ['–', '–', '–', '–', 'No', '–', '–']),
    ('TEC', ['D', '–', '–', '–', '–', '–', '–']),
    ('Valproato', ['Eq', 'Eq', '–', 'Eq', 'Eq', 'Neg', '–']),
    ('Venlafaxina', ['–', '–', '–', '–', '–', '–', 'Sí']),
    ('Ziprasidona', ['Neg', '–', '–', '–', '–', '–', '–']),
]
DEP_EMPTY = ['amisulprida', 'asenapina', 'clorpromazina', 'clozapina', 'haloperidol', 'ketamina', 'levetiracetam', 'oxcarbazepina', 'paliperidona',
             'perfenazina', 'privación de sueño', 'tamoxifeno', 'EMT', 'topiramato', 'TCC', 'psicoeducación']
DEP_COMB = [  # con estabilizador, carbamazepina, lamotrigina, litio, valproato
    ('Aripiprazol', ['–', '–', '–', 'Neg', '–']),
    ('Bupropión', ['Neg', 'Neg', '–', 'Neg', 'Neg']),
    ('Imipramina', ['–', '–', '–', 'Neg', '–']),
    ('Ketamina', ['–', '–', '–', 'B', 'B']),
    ('Lamotrigina', ['–', '–', '–', 'A', '–']),
    ('Levetiracetam', ['Neg', '–', '–', '–', '–']),
    ('Litio', ['–', '–', 'A', '–', '–']),
    ('Lurasidona', ['–', '–', '–', 'A', 'A']),
    ('Oxcarbazepina', ['–', '–', '–', 'B', '–']),
    ('Paroxetina', ['Neg', 'Neg', '–', 'Neg', 'Neg']),
    ('Ziprasidona', ['Neg', '–', 'Neg', 'Neg', 'Neg']),
]


def fk_dep(n, part):
    it = new_page('Depresión bipolar aguda: grados de evidencia según Fountoulakis (2015)', 'PARTE %s  ·  EFICACIA · DEPRESIÓN' % part,
                  tag_ok('E · L14, tablas 16.4, 16.5 y 16.9 (págs. 473, 474 y 478), datos hasta agosto de 2014 | I · transcripción; no es una recomendación | relación con pp. %d y %d'
                         % (pg_old(129), pg_old(88))), n)
    subtitle(it, 'Grado A en monoterapia solo para fluoxetina, lurasidona, olanzapina-fluoxetina y quetiapina; la mayoría de los cruces no tiene datos.')
    t0, t1 = 128.0, 690.0
    panel(it, 50, t0, 700, t1, 'Monoterapia y riesgos (tablas 16.4 y 16.9)', accent=BLUE)
    cols = [('Mono-\nterapia', 60), ('TB I', 50), ('TB II', 50), ('Núcleo\ndepresivo', 66), ('Ansiedad\ncomórbida', 70), ('Ciclación\nrápida', 64), ('Riesgo\nde viraje', 64)]
    y = _grid(it, 68, t0 + 52, 158, cols, DEP, rh=17.6)
    it.append(line_top(68 + 158 + 226, t0 + 44, 68 + 158 + 226, y, OCHRE, 1.2, dash=[3, 3]))
    y = _foot_empty(it, 68, 682, y + 18, DEP_EMPTY, 'Fármacos o modalidades')
    para(it, 68, y + 4, 'A la derecha de la línea, la tabla 16.9 (pág. 478): ansiedad comórbida, eficacia en ciclación rápida y riesgo de viraje; en la última columna «Sí» '
         'significa que hay riesgo de viraje, no que el fármaco sea eficaz.', 614, size=9.4, color=GRAY, lead=12.4)
    panel(it, 714, t0, 1141, 432, 'Combinación (tabla 16.5, pág. 474)', accent=OCHRE)
    y = _grid(it, 732, t0 + 52, 150, COMB_COLS[:5], DEP_COMB, rh=17.6)
    para(it, 732, y + 18, 'Las demás filas de la tabla 16.5 no tienen datos. Leer «con litio» como el fármaco de la fila añadido al litio.', 391, size=9.4, color=GRAY, lead=12.4)
    panel(it, 714, 446, 1141, t1, 'Escala del autor (tabla 16.1, pág. 471)', accent=NAVY)
    _legend(it, 732, 1123, 490, compact=True)
    note(it, 50, 702, 1141, 'Lectura y límites',
         ['Fluoxetina, A, y paroxetina, «Neg»; riesgo de viraje para desipramina, imipramina y venlafaxina, no para bupropión, escitalopram ni paroxetina; litio en monoterapia aguda, «Neg». '
          'Fuente única de 2014, anterior a la aprobación de la cariprazina en depresión bipolar. TCC, terapia cognitivo-conductual; EMT, estimulación magnética transcraneal.'],
         t1=786, where='fk_dep')
    return it


# ================================================================== mantenimiento (tablas 16.6 y 16.7)
MAINT = [  # episodio índice, muestra enriquecida, manía, depresión, mixto | riesgo de viraje (tabla 16.7)
    ('Aripiprazol', ['m*', 'Sí', 'Sí', 'No', '–', 'No']),
    ('Asenapina', ['–', '–', '–', '–', '–', 'No']),
    ('Carbamazepina', ['–', '–', '–', '–', '–', 'No']),
    ('Fenitoína', ['eut.', 'No', '–', '–', '–', '–']),
    ('Fluoxetina', ['d', 'Sí', '–', 'Eq', '–', 'No']),
    ('Haloperidol', ['–', '–', '–', '–', '–', 'Eq']),
    ('Imipramina', ['d', '?', '–', 'Eq', '–', 'Sí']),
    ('Lamotrigina', ['m/d', 'Sí', 'Sí', 'Sí', '–', 'No']),
    ('Litio', ['m/d', 'No', 'Sí', 'Sí', '–', 'No']),
    ('N-acetilcisteína', ['d', 'Sí', '–', '–', '–', '–']),
    ('Olanzapina', ['m', 'Sí/no', 'Sí', 'Sí', 'Sí', 'No']),
    ('Olanzapina-fluoxetina', ['–', '–', '–', 'Sí', '–', 'No']),
    ('Paliperidona', ['m', 'Sí', 'Sí', 'No', '–', 'No']),
    ('Paroxetina', ['–', '–', '–', '–', '–', 'No']),
    ('Perfenazina', ['m', 'Sí', '–', '–', '–', 'Sí']),
    ('Pramipexol', ['eut.', 'No', '–', '–', '–', '–']),
    ('Quetiapina', ['m/d', 'Sí', 'Sí', 'Sí', '–', 'No']),
    ('Risperidona inyectable', ['m', 'Sí', 'Sí', 'No', '–', 'No']),
    ('Sertralina', ['–', '–', '–', '–', '–', 'No']),
    ('Valproato', ['m', 'Sí', 'Neg', 'Eq', '–', 'No']),
    ('Ziprasidona', ['m', 'Sí', '–', '–', '–', 'No']),
    ('TCC', ['d', 'No', '–', '–', '–', '–']),
    ('Psicoeducación', ['m/d', 'No', '–', '–', '–', '–']),
]
MAINT_EMPTY = ['amisulprida', 'clorpromazina', 'clozapina', 'TEC', 'gabapentina (sí tiene datos en combinación)', 'oxcarbazepina (ídem)',
               'privación de sueño', 'tamoxifeno', 'EMT', 'topiramato']
MAINT_COMB = [  # con tratamiento habitual, carbamazepina, lamotrigina, litio, valproato | ciclación rápida
    ('Aripiprazol', ['–', '–', 'Neg', 'Sí', 'Sí', 'Sí']),
    ('Carbamazepina', ['–', '–', '–', 'Neg', '–', '+ litio']),
    ('Gabapentina', ['–', 'Sí', '–', 'Sí', 'Sí', '–']),
    ('Imipramina', ['–', '–', '–', 'Neg', '–', '–']),
    ('Lamotrigina', ['–', '–', '–', 'Neg', 'Neg', 'Neg']),
    ('Litio', ['–', '–', 'Neg', '–', '–', '+ CBZ']),
    ('N-acetilcisteína', ['Neg', '–', '–', '–', '–', '–']),
    ('Olanzapina', ['–', '–', '–', 'Eq', 'Eq', '–']),
    ('Oxcarbazepina', ['–', '–', '–', 'Neg', '–', '–']),
    ('Paroxetina', ['–', '–', '–', '–', 'Sí', '–']),
    ('Perfenazina', ['–', 'Neg', '–', 'Neg', 'Neg', '–']),
    ('Fenitoína', ['Sí', '–', '–', '–', '–', '–']),
    ('Pramipexol', ['Neg', '–', '–', '–', '–', '–']),
    ('Quetiapina', ['–', '–', '–', 'm/d', 'm/d', '+ VPA/Li']),
    ('Risperidona inyect.', ['m', '–', '–', '–', '–', '+ habitual']),
    ('Sertralina', ['–', '–', '–', '–', 'Sí', '–']),
    ('Ziprasidona', ['–', 'm', '–', 'm', 'm', '–']),
    ('TCC', ['d', '–', '–', '–', '–', '–']),
    ('Psicoeducación', ['m/d', '–', '–', '–', '–', '–']),
]


def fk_maint(n, part):
    it = new_page('Mantenimiento: polaridad prevenida y viraje según Fountoulakis (2015)', 'PARTE %s  ·  EFICACIA · MANTENIMIENTO' % part,
                  tag_ok('E · L14, tablas 16.6 y 16.7 (págs. 475–476), datos hasta agosto de 2014 | I · transcripción; no es una recomendación | relación con pp. %d y %d'
                         % (pg_old(130), pg_old(132))), n)
    subtitle(it, 'Solo litio, lamotrigina, olanzapina y quetiapina previenen las dos polaridades en monoterapia; en la mayoría de los fármacos con datos, la muestra del ensayo era enriquecida.')
    t0, t1 = 128.0, 690.0
    panel(it, 50, t0, 640, t1, 'Monoterapia (tablas 16.6 y 16.7)', accent=GREEN)
    cols = [('Episodio\níndice', 62), ('Muestra\nenriquec.', 66), ('Previene\nmanía', 62), ('Previene\ndepresión', 66), ('Previene\nmixto', 58), ('Riesgo\nde viraje', 64)]
    y = _grid(it, 68, t0 + 52, 164, cols, MAINT, rh=17.6)
    it.append(line_top(68 + 164 + 314, t0 + 44, 68 + 164 + 314, y, OCHRE, 1.2, dash=[3, 3]))
    y = _foot_empty(it, 68, 622, y + 14, MAINT_EMPTY, 'Sin datos en monoterapia')
    panel(it, 654, t0, 1141, t1, 'Combinación y ciclación rápida (tabla 16.7)', accent=OCHRE)
    cols2 = [('con\nhabitual', 52), ('con\nCBZ', 40), ('con\nLTG', 40), ('con\nlitio', 40), ('con\nVPA', 40), ('Ciclación\nrápida', 82)]
    y = _grid(it, 672, t0 + 52, 140, cols2, MAINT_COMB, rh=17.6, fs=10.0)
    para(it, 672, y + 16, 'Códigos del autor: m, manía o mixto; d, depresión; m/d, ambas; eut., índice eutímico; m*, el aripiprazol es eficaz tras un índice maníaco y no '
         'tras uno mixto. «Sí/no» en olanzapina y «?» en imipramina se transcriben tal cual. En la columna de ciclación rápida figura la combinación con datos. '
         'En la tabla original la ziprasidona con litio aparece como «M»; aquí, «m».', 451, size=9.4, color=GRAY, lead=12.4)
    note(it, 50, 702, 1141, 'Lectura y límites',
         ['El riesgo de viraje sale de la última columna de la tabla 16.7: «Sí» para imipramina y perfenazina, «Eq» para haloperidol. Fuente única de 2014, '
          'sin los ensayos de mantenimiento publicados después de agosto de 2014. Habitual: tratamiento habitual; VPA, valproato.'], t1=786, where='fk_maint')
    return it


# ================================================================== episodios mixtos y ciclación rápida (tabla 16.8)
MIXED = [  # componente maníaco, componente depresivo, ciclación rápida (manía o mixto)
    ('Aripiprazol', ['Sí', 'Sí', 'Sí']),
    ('Asenapina', ['Sí', '–', '–']),
    ('Carbamazepina', ['Sí', 'Sí', '–']),
    ('Litio', ['No', '–', 'Neg*']),
    ('Olanzapina', ['Sí', 'Eq', 'Sí']),
    ('Paliperidona', ['Sí', 'No', '–']),
    ('Quetiapina', ['Eq', '–', 'No']),
    ('Risperidona', ['Sí', '–', '–']),
    ('Valproato', ['Sí', 'Eq', 'Neg*']),
    ('Ziprasidona', ['Eq', 'Eq', '–']),
]
MIXED_EMPTY = ['amisulprida', 'cariprazina', 'clorpromazina', 'clozapina', 'TEC', 'eslicarbazepina', 'gabapentina', 'haloperidol', 'lamotrigina',
               'licarbazepina', 'loxapina inhalada', 'oxcarbazepina', 'perfenazina', 'tamoxifeno', 'EMT', 'topiramato', 'verapamilo']


def fk_mixed(n, part):
    it = new_page('Episodios mixtos y ciclación rápida según Fountoulakis (2015)', 'PARTE %s  ·  MIXTICIDAD · TRATAMIENTO' % part,
                  tag_ok('E · L14, tablas 16.8 y 16.9 (págs. 477–478), datos hasta agosto de 2014; episodio mixto del DSM-IV | I · transcripción | relación con pp. %d y %d'
                         % (pg_old(38), pg_old(39))), n)
    subtitle(it, 'Diez de veintisiete fármacos tienen datos en el episodio mixto; solo aripiprazol y carbamazepina constan como eficaces en los dos componentes.')
    t0, t1 = 128.0, 590.0
    panel(it, 50, t0, 600, t1, 'Episodio mixto agudo (tabla 16.8, pág. 477)', accent=OCHRE)
    cols = [('Componente\nmaníaco', 100), ('Componente\ndepresivo', 100), ('Ciclación\nrápida', 100)]
    y = _grid(it, 68, t0 + 52, 200, cols, MIXED, rh=26, fs=11.6, hfs=10.6)
    y = _foot_empty(it, 68, 582, y + 18, MIXED_EMPTY, 'Sin datos')
    para(it, 68, y + 4, '* Neg en ciclación rápida corresponde a la combinación de litio con valproato (nota de la tabla).', 514, size=9.4, color=GRAY, lead=12.4)
    panel(it, 614, t0, 1141, t1, 'Escala del autor (tabla 16.1, pág. 471)', accent=NAVY)
    _legend(it, 632, 1123, t0 + 56)
    card_row(it, [
        dict(title='Depresión con ciclación rápida', pill='E · L14', body=[
            'En la tabla 16.9 (pág. 478), la quetiapina es la única con «Sí» frente a la depresión bipolar aguda en ciclación rápida; el litio figura como «Eq», '
            'el valproato como «Neg» y la paroxetina como «No». El resto de la columna no tiene datos.']),
        dict(title='Qué componente se mide', pill='E · L14', body=[
            'El autor separa la eficacia sobre el componente maníaco y sobre el depresivo del episodio mixto. Los diez tienen datos en el maníaco, siete con «Sí»; '
            'en el depresivo, seis, de los que solo dos constan como eficaces.']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los ensayos de 2014 usaban el episodio mixto del DSM-IV, que exigía criterios completos de manía y depresión; no equivale al especificador '
            'de rasgos mixtos del DSM-5. Fuente única de 2014; no es una recomendación.'])],
        t1 + 16, X3, where='fk_mixed', bsize=11.6, lead=16.0)
    return it


for _f in (fk_mania, fk_dep, fk_maint, fk_mixed):
    _f.nofix = True

NEW49 = [fk_mania, fk_dep, fk_maint, fk_mixed]
# (capítulo, ancla [página v3.15.1, lámina de pages47 o de este módulo], función)
PLACE = [('12', 'maniatrials', fk_mania), ('12', 'depresstrials', fk_dep), ('12', 'maintain', fk_maint), ('4', 39, fk_mixed)]
