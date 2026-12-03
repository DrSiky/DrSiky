"""Atlas v4.0 · lote 64 · capítulo 11: mapa de metro de las guías del trastorno bipolar, 2002–2026.

Una línea por organismo y una estación por edición (año de publicación). Las estaciones numeradas remiten a la tabla inferior,
que dice qué fármaco sube o baja de línea y en qué fase, solo cuando la fuente del atlas lo documenta: P91 (CANMAT/ISBD 2018,
texto completo, que fecha también las ediciones de 2005, 2007, 2009 y 2013), P323 (2013), P142 (2021), P201 (2023), N13 (NICE
CG185, 2014, actualizada en 2025), P300 (BAP 2016), P552–P558 (WFSBP), P547–P551 (CINP), P135 y P136 (RANZCP 2020) y L14
(Fountoulakis 2015, tabla 18.1 y §18.2–18.4, para APA, NICE 2006, BAP 2003 y 2009 y CANMAT 2013). No prescriptivo."""
from pages43 import tag_ok
from pages41 import panel, subtitle, para
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, PURPLE

PG = None
POS = {}

Y0, Y1 = 2002, 2026

# (organismo, color, [(año, nota o None, borrador)], vigente)
LINES = [
    ('CANMAT y CANMAT/ISBD', RED, [(2005, None, 0), (2007, None, 0), (2009, None, 0), (2013, 1, 0), (2018, 2, 0), (2021, 3, 0), (2023, 4, 0)], True),
    ('NICE (Reino Unido)', BLUE, [(2006, None, 0), (2014, 5, 0), (2025, 6, 0)], True),
    ('BAP (Reino Unido)', TEAL, [(2003, None, 0), (2009, 7, 0), (2016, 8, 0)], True),
    ('WFSBP', OCHRE, [(2002, None, 0), (2003, None, 0), (2004, None, 0), (2009, 9, 0), (2010, None, 0), (2013, 10, 0), (2018, 11, 0)], True),
    ('CINP', NAVY, [(2017, 12, 0), (2020, 13, 0)], True),
    ('RANZCP (Australia y N. Zelanda)', PURPLE, [(2020, 14, 0)], True),
    ('APA (EE. UU.)', GRAY, [(2002, 15, 0), (2008, None, 1)], False),
]

NOTES = [
    (1, 'CANMAT/ISBD 2013 (P323; L14, pág. 646).', 'Manía: la asenapina entra en primera línea, sola o añadida; en el mantenimiento queda en tercera. Depresión: lurasidona, segunda línea.', RED),
    (2, 'CANMAT/ISBD 2018 (P91).', 'Manía: entra la cariprazina en primera línea y la olanzapina baja a segunda. Depresión TB I: la lurasidona sube a primera. Mantenimiento: la asenapina sube a primera.', RED),
    (3, 'CANMAT/ISBD 2021, presentaciones mixtas (P142).', 'Guía aparte para los rasgos mixtos del DSM-5; la lurasidona queda en segunda línea en la depresión con rasgos mixtos.', RED),
    (4, 'Actualización de 2023 (P201).', 'De autores, no edición oficial: la cariprazina sube a primera línea en la depresión TB I y entra la lumateperona en segunda; vínculos declarados con ambos fabricantes.', RED),
    (5, 'NICE CG185, 2014 (N13).', 'Litio, primera línea a largo plazo; depresión: olanzapina con fluoxetina o quetiapina, y lamotrigina si no responde. Excluye aripiprazol y asenapina por coste (L14).', BLUE),
    (6, 'NICE, actualización de septiembre de 2025 (N13).', 'La recomendación del litio sigue siendo la de 2014.', BLUE),
    (7, 'BAP 2009 (L14, pág. 650).', 'Primera guía que elige el mantenimiento por la polaridad predominante: lamotrigina o quetiapina si es depresiva.', TEAL),
    (8, 'BAP 2016, GRADE (P300).', 'Depresión: quetiapina, lurasidona u olanzapina en monoterapia. Largo plazo: litio si hay buena adherencia. La psicoeducación, primera línea.', TEAL),
    (9, 'WFSBP 2009, manía (P555).', 'La escala pasa de cuatro niveles (2002–2004) a seis, traducidos en grados de recomendación; cambia el grado sin datos nuevos.', OCHRE),
    (10, 'WFSBP 2013, largo plazo (P557).', 'Recomendaciones separadas para prevenir manía, depresión o cualquier episodio; el litio tiene la base más amplia.', OCHRE),
    (11, 'WFSBP 2018, estados mixtos (P558).', 'Síntomas maníacos: varios atípicos, con la mejor evidencia para la olanzapina; síntomas depresivos: ziprasidona añadida, con base limitada.', OCHRE),
    (12, 'CINP 2017 (P547–P550).', 'Solo ensayos aleatorizados y sus metaanálisis; algoritmo de cinco pasos con la monoterapia antes que la combinación.', NAVY),
    (13, 'CINP 2020 (P551).', 'Primera guía del trastorno bipolar resistente, con criterios operativos para cada fase.', NAVY),
    (14, 'RANZCP 2020 (P135, P136).', 'Litio en primera posición; en la depresión, estabilizadores antes que antipsicóticos. Psicoeducación y psicoterapia, acciones obligatorias.', PURPLE),
    (15, 'APA 2002 (L14, págs. 645–646).', 'Suprime el término «estabilizador» por falta de definición consensuada; el borrador de 2008 no llegó a publicarse.', GRAY),
]


def X(yr):
    return 236 + (yr - Y0) * (1112 - 236) / float(Y1 - Y0)


def _badge(it, cx, cy, k, col, r=7.0):
    it.append(rect_top(cx - r, cy - r, cx + r, cy + r, r, fill=col))
    s = '%d' % k
    it.append(text(cx - sw(s, 'Roboto-Bold', 8.2) / 2, cy + 3, s, 'Roboto-Bold', 8.2, WHITE))


def _note(it, x, y, w, k, head, body, col, size=9.4, lead=12.4):
    _badge(it, x + 7, y - 3, k, col)
    x1 = x + 22
    it.append(text(x1, y, head, 'Roboto-Bold', size, INK))
    hw = sw(head + ' ', 'Roboto-Bold', size)
    words = body.split()
    first = []
    while words and sw(' '.join(first + [words[0]]), 'Roboto-Regular', size) <= w - 22 - hw:
        first.append(words.pop(0))
    it.append(text(x1 + hw, y, ' '.join(first), 'Roboto-Regular', size, GRAY))
    rest = wrap(' '.join(words), 'Roboto-Regular', size, w - 22) if words else []
    for j, ln in enumerate(rest):
        it.append(text(x1, y + (j + 1) * lead, ln, 'Roboto-Regular', size, GRAY))
    return y + (len(rest) + 1) * lead


def guidemetro(n, part):
    it = new_page('Mapa de metro de las guías, 2002–2026: ediciones y cambios de línea', 'PARTE %s  ·  FICHAS Y GUÍAS · CRONOLOGÍA' % part,
                  tag_ok('F · P91, P323, P142, P201, N13, P300, P552–P558, P547–P551, P135, P136 | E · L14 (2015), págs. 644–653 | I · selección de cambios | G · esquema de metro | '
                         'relación con pp. %d, %d y %d' % (PG('guidehist'), PG(119), PG(120))), n)
    subtitle(it, 'Siete organismos, una línea cada uno y una estación por edición; los números marcan dónde la fuente documenta que un fármaco sube o baja de línea.')
    t0, t1 = 128.0, 446.0
    panel(it, 50, t0, 1141, t1, 'Ediciones por organismo (año de publicación)', accent=NAVY)
    yt = t0 + 52
    for yr in range(Y0, Y1 + 1, 2):
        it.append(line_top(X(yr), yt + 8, X(yr), t1 - 40, LINE, 0.5))
        s = '%d' % yr
        it.append(text(X(yr) - sw(s, 'Roboto-Regular', 8.6) / 2, yt, s, 'Roboto-Regular', 8.6, GRAY))
    pitch = 31.0
    for k, (name, col, st, live) in enumerate(LINES):
        y = yt + 30 + k * pitch
        it.append(text(68, y + 3.5, name, 'Roboto-Medium', 9.8, INK))
        a, b = st[0][0], st[-1][0]
        it.append(line_top(X(a), y, X(b), y, col, 5.0))
        if live:   # sin edición posterior en las fuentes del atlas (no afirma vigencia)
            it.append(line_top(X(b), y, X(Y1) + 6, y, col, 2.0, dash=[3, 3]))
        for yr, note, draft in st:
            cx = X(yr)
            if note:
                _badge(it, cx, y, note, col, r=8.0)
            elif draft:
                it.append(rect_top(cx - 6, y - 6, cx + 6, y + 6, 6, fill=WHITE, stroke=col, lw=1.6))
            else:
                it.append(rect_top(cx - 6, y - 6, cx + 6, y + 6, 6, fill=WHITE, stroke=col, lw=2.4))
    yl = t1 - 18
    it.append(rect_top(68, yl - 9, 80, yl + 3, 6, fill=WHITE, stroke=INK, lw=2.0))
    it.append(text(86, yl, 'edición', 'Roboto-Regular', 8.8, INK))
    _badge(it, 140, yl - 3, 1, INK, r=7)
    it.append(text(152, yl, 'edición con cambios documentados (tabla)', 'Roboto-Regular', 8.8, INK))
    it.append(rect_top(354, yl - 9, 366, yl + 3, 6, fill=WHITE, stroke=GRAY, lw=1.2))
    it.append(text(372, yl, 'borrador sin publicar', 'Roboto-Regular', 8.8, INK))
    it.append(line_top(482, yl - 3, 510, yl - 3, INK, 2.0, dash=[3, 3]))
    it.append(text(516, yl, 'sin edición posterior en las fuentes del atlas', 'Roboto-Regular', 8.8, INK))
    it.append(text(740, yl, 'WFSBP: depresión 2002 y 2010, manía 2003 y 2009, mantenimiento 2004 y 2013, mixtos 2018.', 'Roboto-Regular', 8.4, GRAY))
    s0, s1 = 458.0, 798.0
    panel(it, 50, s0, 1141, s1, 'Qué cambia en cada estación numerada, por fase', accent=OCHRE)
    cols = [(68, 586), (614, 1123)]
    half = (len(NOTES) + 1) // 2
    bottoms = []
    for c, chunk in enumerate((NOTES[:half], NOTES[half:])):
        x, xe = cols[c]
        y = s0 + 54
        for k, head, body, col in chunk:
            y = _note(it, x, y, xe - x, k, head, body, col) + 5
        bottoms.append(y)
    para(it, 68, max(bottoms) + 4, 'Lectura (I): el mapa muestra solo los cambios que la fuente fecha y describe; una estación sin número no significa que no hubiera cambios. '
         'Los niveles de cada guía no son comparables entre organismos.', 1050, size=9.0, lead=12.0, color=GRAY)
    if max(bottoms) + 30 > s1:
        import layout31 as L
        L.WARN.append('guidemetro: notas hasta %.0f' % max(bottoms))
    return it


guidemetro.nofix = True
PLACE = [('11', 123, guidemetro)]
