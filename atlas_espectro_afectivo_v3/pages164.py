"""Atlas v4.86 · rediseño de láminas del molde antiguo (V): historia del concepto, espectro bipolar, cribado y
temperamentos.

Usa el mecanismo de pages159 y los paneles de pages160 a pages163, y añade una línea de tiempo vertical (para hitos con
texto), una escalera de estados y una matriz de comparación de tres columnas. Las cifras y los textos son los de la tabla,
las barras y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, head, rtext, mark, note  # noqa: F401
from pages160 import P_multi, P_stack, P_lolli  # noqa: F401
from pages161 import P_gbars, P_matrix  # noqa: F401
from pages163 import P_list
from pages41 import ctext, para
from pages33 import arrow
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL  # noqa: F401


# ------------------------------------------------------------------ paneles nuevos
def P_vtime(it, x0, x1, b, title, rows, col=NAVY, dw=66, size=9.0, gap=5.0):
    """Línea de tiempo vertical. rows: (fecha, rótulo en negrita o '', texto) o con un color al final."""
    head(it, x0, b, title)
    xl = x0 + dw + 10
    y = b + 18
    idx = len(it)
    y_first = y
    for r in rows:
        fecha, lab, s = r[0], r[1], r[2]
        c = r[3] if len(r) > 3 else col
        rtext(it, x0 + dw, y + 9, fecha, 'Roboto-Bold', size, c)
        mark(it, xl, y + 6, c, 'o', True, r=3.6)
        tx = xl + 12
        if lab:
            it.append(text(tx, y + 9, lab, 'Roboto-Bold', size, c))
            tx += sw(lab, 'Roboto-Bold', size) + 6
        yy = para(it, tx, y + 9, s, x1 - tx, size=size, color=INK, lead=size + 3.0)
        y_last = y
        y = yy - 9 + gap
    it.insert(idx, line_top(xl, y_first + 2, xl, y_last + 10, stroke=LINE, lw=1.6))
    return y + 10


def P_ladder(it, x0, x1, b, title, steps, low='', high='', gap=10):
    """Estados en orden creciente. steps: (rótulo, [líneas], intervención, color)."""
    head(it, x0, b, title)
    n = len(steps)
    w = (x1 - x0 - gap * (n - 1)) / n
    top = b + 14
    nl = max(len(s[1]) for s in steps)
    h = 22 + 12 * nl
    for k, (lab, lines, iv, c) in enumerate(steps):
        bx = x0 + k * (w + gap)
        it.append(rect_top(bx, top + (n - 1 - k) * 4, bx + w, top + h + (n - 1) * 4, 5, fill=INFOFILL, stroke=c, lw=1.3))
        yy = top + (n - 1 - k) * 4
        ctext(it, bx + w / 2, yy + 15, lab, 'Roboto-Bold', 9.4, c)
        for j, s in enumerate(lines):
            ctext(it, bx + w / 2, yy + 28 + 12 * j, s, 'Roboto-Regular', 8.6, INK)
        ctext(it, bx + w / 2, top + h + (n - 1) * 4 + 15, iv, 'Roboto-Medium', 8.8, TEAL)
    ya = top + h + (n - 1) * 4 + 30
    arrow(it, x0 + 4, ya, x1 - 4, ya, color=GRAY, lw=1.2, head=6.0)
    if low:
        it.append(text(x0 + 4, ya + 13, low, 'Roboto-Regular', 8.6, GRAY))
    if high:
        rtext(it, x1 - 4, ya + 13, high, 'Roboto-Regular', 8.6, GRAY)
    return ya + 32


def P_matrix3(it, x0, x1, b, title, cols, rows, lw=130, pitch=25.0):
    """Matriz de comparación de varias columnas. cols: (nombre, color); rows: (dimensión, [textos])."""
    head(it, x0, b, title)
    n = len(cols)
    c1 = x0 + lw + 12
    bw = (x1 - c1 - 10 * (n - 1)) / n
    for j, (nm, c) in enumerate(cols):
        ctext(it, c1 + j * (bw + 10) + bw / 2, b + 24, nm, 'Roboto-Bold', 10.0, c)
    top = b + 32
    for k, (d, vals) in enumerate(rows):
        y = top + k * pitch
        rtext(it, x0 + lw, y + 13.5, d, 'Roboto-Medium', 9.4, INK)
        for j, s in enumerate(vals):
            cx = c1 + j * (bw + 10)
            it.append(rect_top(cx, y, cx + bw, y + 20, 5, fill=WHITE, stroke=cols[j][1], lw=1.2))
            ctext(it, cx + bw / 2, y + 13.8, s, 'Roboto-Regular', 9.2, INK)
    return top + pitch * (len(rows) - 1) + 20 + 16


def P_chips2(it, x0, x1, b, title, chips, size=9.0):
    """Etiquetas con color propio. chips: (texto, color)."""
    head(it, x0, b, title)
    x, y = x0, b + 14
    for s, c in chips:
        w = sw(s, 'Roboto-Medium', size) + 18
        if x + w > x1:
            x, y = x0, y + 26
        it.append(rect_top(x, y, x + w, y + 20, 10, fill=WHITE, stroke=c, lw=1.2))
        ctext(it, x + w / 2, y + 13.6, s, 'Roboto-Medium', size, c)
        x += w + 8
    return y + 20 + 16


# ================================================================== henry07
def _fig_henry07(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Hiporreactivo (38)', BLUE, 'o', True), ('Hiperreactivo (22)', RED, 'o', True)]
    rows = [('Reactividad emocional', [14.35, 31.34], '14,4 y 31,3'), ('Percepción sensorial', [18.1, 31.2], '18,1 y 31,2'),
            ('Pensamiento', [12.5, 23.7], '12,5 y 23,7'), ('Psicomotricidad', [6.97, 19.32], '7,0 y 19,3'),
            ('Motivación', [8.49, 18.05], '8,5 y 18,1')]
    y = P_multi(it, x0, x1, t0 + 2, 'Puntuación por dimensión de la MAThyS (P1054, tabla 2)', s2, rows, 0, 35,
                [0, 5, 10, 15, 20, 25, 30, 35], lw=150, rpad=100, pitch=19.0, legrow=True, legx=x0 + 160)
    y = note(it, x0, y + 8, 'Más alto, más excitación. Total de la escala: 61,4 frente a 122,5.', x1)
    rows = [('MADRS (p 0,0001)', '24,2', '17,9'), ('Manía de Bech (p 0,0001)', '1,8', '7,6'),
            ('Intento de suicidio (p 0,03)', '15,8 %', '40,9 %'), ('TB II (p 0,13)', '52,6 %', '72,7 %')]
    return P_matrix(it, x0, x1, y + 12, 'Los dos grupos (P1054, tabla 2)', ('Hiporreactivo', BLUE), ('Hiperreactivo', RED),
                    rows, lw=170, pitch=25.0)


rehacer('henry07', _fig_henry07, 'Dos depresiones bipolares: hiporreactiva e hiperreactiva (P1054)')


# ================================================================== sassint
def _fig_sassint(it, x0, t0, x1, t1, cap, ext):
    cols = [('Manía', RED), ('Melancolía', BLUE), ('Esquizofrenia', PURPLE)]
    rows = [('Relación buscada', ['Comunión', 'Anhelada', 'Retirada']),
            ('Fusión con el otro', ['Deseada', 'Inalcanzable', 'Temida']),
            ('Evidencia natural', ['Conservada', 'Se pierde', 'Perdida']),
            ('Normas sociales', ['Rebeldía', 'Sumisión', 'Extrañeza']),
            ('Paranoia', ['Ser envidiado', 'Culpa', 'Ontológica']),
            ('Tiempo social', ['Lento', 'Acelerado', 'Desorganizado'])]
    y = P_matrix3(it, x0, x1, t0 + 2, 'Experiencia de los otros, según tipos ideales (P1010)', cols, rows, lw=130, pitch=25.0)
    lr = [('Delirios de grandeza', 60, RED, '60 %'), ('Delirios paranoides', 42, PURPLE, '42 %')]
    y = P_lolli(it, x0, x1, y + 4, 'Delirios en 52 maníacos (Taylor y Abrams, 1973; P1498, citada en P1010)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=150, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    return P_matrix3(it, x0, x1, y + 12, 'El lenguaje en los tres cuadros, según tipos ideales (P1499; E6)', cols,
                     [('Palabra y mundo', ['Conserva el contexto', 'Domina lo inefable', 'Pierde el anclaje'])], lw=130)


rehacer('sassint', _fig_sassint, 'Los otros en la manía, la melancolía y la esquizofrenia (P1010)')


# ================================================================== hist2
def _fig_hist2(it, x0, t0, x1, t1, cap, ext):
    rows = [('Siglo II', 'Areteo:', 'manía y melancolía en la misma persona a lo largo del tiempo.'),
            ('1854', 'Baillarger y Falret:', 'locura de doble forma y locura circular, ante la Academia de París.'),
            ('1877–1881', 'Hecker y Mendel:', 'acuñan «ciclotimia» e «hipomanía».'),
            ('1899', 'Kraepelin:', 'locura maníaco-depresiva frente a demencia precoz.', RED),
            ('1911–1957', 'Kleist y Leonhard:', 'separan las formas monopolares de las bipolares.'),
            ('1921', 'Kretschmer:', 'temperamento ciclotímico, psicopatía cicloide y enfermedad en un continuo.', PURPLE),
            ('1966', 'Angst y Perris:', 'publican, por separado, la distinción entre unipolar y bipolar.'),
            ('1976', 'Dunner:', 'describe el bipolar II.'),
            ('1977–1981', 'Akiskal y Klerman:', 'espectro ciclotímico-bipolar y espectro de la manía.', PURPLE),
            ('1980', 'DSM-III:', 'separa el trastorno bipolar de la depresión mayor por la polaridad.', RED),
            ('1999', 'Akiskal y Pinto:', 'ordenan los tipos de ½ a IV; después se añaden V y VI.', PURPLE)]
    y = P_vtime(it, x0, x1, t0 + 2, 'Hitos del concepto (P933, P934, P936)', rows, dw=66, gap=4.0)
    chips = [('D', BLUE), ('Dm', BLUE), ('MD', PURPLE), ('Md', RED), ('M', RED), ('d', BLUE), ('md', PURPLE), ('m', RED)]
    y = P_chips2(it, x0, x1, y + 8, 'Espectro proporcional (P934): mezcla de depresión (D) y manía (M); en minúscula, '
                 'las formas menores', chips)
    return note(it, x0, y + 2, 'En morado, los hitos del espectro; en rojo, los de la separación por categorías.', x1)


rehacer('hist2', _fig_hist2, 'De Areteo al espectro: hitos del concepto (P933, P934)')


# ================================================================== kraepcrit
def _fig_kraepcrit(it, x0, t0, x1, t1, cap, ext):
    rows = [('1863', 'Kahlbaum · vecordia y vesania.', 'Precedente: entidad natural.', NAVY),
            ('1906', 'Wernicke · tres sistemas cerebrales.', 'Psicosis por sistema dañado.', PURPLE),
            ('1912', 'Hoche · complejos sintomáticos.', 'Sin relación lineal lesión-síntoma.', PURPLE),
            ('1912', 'Bonhoeffer · tipos de reacción.', 'Una causa, cuadros distintos.', PURPLE),
            ('1953', 'Kleist · bipolar frente a monopolar.', 'Manía y depresión, dos enfermedades.', RED),
            ('1979', 'Leonhard · clasificación de las psicosis.', 'Formas sistemáticas y asistemáticas.', RED)]
    y = P_vtime(it, x0, x1, t0 + 2, 'Seis propuestas frente al modelo de Kraepelin: qué discute cada una (P953)', rows,
                dw=50, gap=8.0)
    chips = [('lo periódico y lo circular', NAVY), ('la manía simple', NAVY), ('casi toda la melancolía', NAVY),
             ('parte de la amencia', NAVY), ('las coloraciones leves del ánimo', NAVY)]
    y = P_chips2(it, x0, x1, y + 4, 'Lo que Kraepelin reunió en la locura maníaco-depresiva, más amplia que el TB actual',
                 chips)
    y = note(it, x0, y + 2, 'En rojo, la separación entre formas bipolares y monopolares, que sigue vigente.', x1)
    # v5.18: rediagnóstico de las fichas de Kraepelin (P138)
    y += 22
    it.append(text(x0, y, 'Las fichas de Kraepelin con diagnóstico moderno, CATEGO y CIE-9 (P138, 2005)', 'Roboto-Bold', 10.4, NAVY))
    a0, a1 = x0 + 150, x1 - 6
    for k, (lab, segs) in enumerate((('Maníaco-depresiva', [(98, 'maníaco-depresiva, 98 %', PURPLE), (2, '', GRAY)]),
                                     ('Demencia precoz', [(69, 'esquizofrenia, 69 %', NAVY), (31, 'maníaco-depresiva, 31 %', PURPLE)]))):
        yy = y + 14 + k * 30
        it.append(text(x0, yy + 14, lab, 'Roboto-Medium', 9.2, INK))
        xx = a0
        for v, s, c in segs:
            xe = xx + v / 100.0 * (a1 - a0)
            it.append(rect_top(xx, yy, xe - 1.5, yy + 21, 2, fill=c, stroke=None, lw=0))
            if s:
                it.append(text(xx + 8, yy + 14, s, 'Roboto-Medium', 9.0, WHITE))
            xx = xe
    return y + 82


rehacer('kraepcrit', _fig_kraepcrit, 'Kraepelin y sus críticos, de Kahlbaum a Leonhard (P953)')


# ================================================================== klerman81
def _fig_klerman81(it, x0, t0, x1, t1, cap, ext):
    steps = [('Normal', ['felicidad, placer,', 'alegría'], 'Ninguna', GRAY),
             ('Neurótica', ['personalidad', 'ciclotímica'], 'Psicoterapia', OCHRE),
             ('Hipomaníaca', ['no psicótica', ''], 'Psicoterapia, litio', OCHRE),
             ('Maníaca', ['juicio alterado,', 'delirios'], 'Litio', RED),
             ('Delirante', ['hostil, destructiva,', 'paranoide'], 'Antipsicóticos, litio', RED)]
    y = P_ladder(it, x0, x1, t0 + 2, 'Espectro de las elaciones y su intervención (P1007, tabla 1)', steps,
                 low='Menos intensidad', high='Más intensidad')
    lr = [('DSM-III (1980)', 1, NAVY, '1 semana'), ('Criterios RDC (1978)', 1, NAVY, '1 semana'),
          ('Criterios de Feighner (1972)', 2, PURPLE, '2 semanas')]
    y = P_lolli(it, x0, x1, y + 6, 'Duración mínima del episodio maníaco (P1007, tabla 2)', lr, 0, 3, [0, 1, 2, 3],
                lw=170, pitch=18.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('klerman81', _fig_klerman81, 'El espectro de las elaciones de Klerman (P1007)')


# ================================================================== subthr99
def _fig_subthr99(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Intentos de suicidio', RED), ('Carga familiar bipolar', PURPLE)]
    rows = [('TB I (35) · inicio 28,2 años', [25.7, 22.9], ['25,7 %', '22,9 %']),
            ('TB II (94) · inicio 33,9', [18.1, 10.6], ['18,1 %', '10,6 %']),
            ('Unipolar hipertímico (71) · 41,5', [8.5, 8.5], ['8,5 %', '8,5 %']),
            ('Unipolar (487) · 41,0', [11.1, 2.5], ['11,1 %', '2,5 %'])]
    y = P_gbars(it, x0, x1, t0 + 2, '687 depresiones de Pisa (P941, tabla 1)', s2, rows, 0, 30, [0, 10, 20, 30], lw=210,
                rpad=50, pitch=26.0, bh=9.0, fmt=lambda v: '%d %%' % v)
    lr = [('Bipolar II, definición sindrómica', 5.3, PURPLE, '5,3 %'),
          ('Depresión mayor con síntomas hipomaníacos', 4.7, PURPLE, '4,7 %'),
          ('Bipolar II cierto y sospechoso (según el texto)', 11.0, RED, '11,0 %'),
          ('Depresión mayor pura', 11.4, BLUE, '11,4 %')]
    y = P_lolli(it, x0, x1, y + 14, 'Zúrich: bipolar II cierto y sospechoso frente a depresión mayor pura (P942, % vital)', lr,
                0, 15, [0, 5, 10, 15], suffix=' %', lw=250, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('subthr99', _fig_subthr99, 'Lo subumbral en el espectro: Pisa y Zúrich (P941, P942)')


# ================================================================== angst98
def _fig_angst98(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Hipomanía DSM-IV (41)', RED, 'o', True), ('Breve recurrente (18)', OCHRE, 'o', True),
          ('Control (245)', GRAY, 'o', False)]
    rows = [('Alguna depresión', [70.7, 94.4, None], '70,7 y 94,4'),
            ('Abuso de alcohol', [23.1, 22.2, 7.6], '23,1 · 22,2 · 7,6'),
            ('Fobia social', [9.8, 33.3, 9.4], '9,8 · 33,3 · 9,4'),
            ('Antecedente familiar de manía', [21.1, 11.8, 4.6], '21,1 · 11,8 · 4,6'),
            ('Trastorno de pánico', [12.2, 22.2, 1.2], '12,2 · 22,2 · 1,2'),
            ('Intentos de suicidio', [9.8, 16.7, 2.9], '9,8 · 16,7 · 2,9')]
    y = P_multi(it, x0, x1, t0 + 2, 'Validadores y comorbilidad, % (P971, tabla 6)', s3, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, rpad=110, pitch=18.0, legrow=True, legx=x0 + 180)
    lr = [('Hipomanía o manía DSM-IV', 5.5, RED, '5,5 %'), ('Breve recurrente', 1.5, OCHRE, '1,5 %'),
          ('Breve esporádica', 1.3, OCHRE, '1,3 %'), ('Síntomas sin síndrome', 11.3, GRAY, '11,3 %')]
    y = P_lolli(it, x0, x1, y + 18, 'Prevalencia hasta los 35 años (P971)', lr, 0, 15, [0, 5, 10, 15], suffix=' %',
                lw=170, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('angst98', _fig_angst98, 'Hipomanía breve en Zúrich: prevalencia y validadores (P971)')


# ================================================================== specfig
def _fig_specfig(it, x0, t0, x1, t1, cap, ext):
    segs = [('TB I 8,4 %', 8.4, NAVY), ('TB II 12,4 %', 12.4, RED), ('TB II½ (ciclotímica) 33,5 %', 33.5, PURPLE),
            ('III 5,7 %', 5.7, OCHRE), ('IV 4,5 %', 4.5, TEAL), ('Unipolar estricta 35,5 %', 35.5, BLUE)]
    y = P_stack(it, x0, x1, t0 + 2, 'Reparto de las 493 depresiones mayores de EPIDEP (P928)', segs, h=26)
    rows = [('TB I', 'Antecedente de manía; proporción estable desde la primera visita.', NAVY),
            ('TB II', 'Hipomanía espontánea, sin temperamento ciclotímico.', RED),
            ('TB II½', 'Depresión con temperamento ciclotímico (10 o más rasgos).', PURPLE),
            ('TB III', 'Hipomanía solo con antidepresivos, sin temperamento ciclotímico.', OCHRE),
            ('TB IV', 'Depresión sobre temperamento hipertímico, sin hipomanía franca.', TEAL),
            ('Unipolar estricta', 'Diagnóstico de exclusión: el resto de las depresiones mayores.', BLUE)]
    y = P_list(it, x0, x1, y + 8, 'Definición operativa de cada prototipo en el estudio (15 centros franceses)', rows,
               lw=120, gap=4.0)
    return note(it, x0, y + 2, ext[0]['note'], x1)


rehacer('specfig', _fig_specfig, 'EPIDEP: seis prototipos en 493 depresiones mayores (P928)')


# ================================================================== concobj
def _fig_concobj(it, x0, t0, x1, t1, cap, ext):
    lr = [('Regier, 1988 · EE. UU.', 1.3, PURPLE, '1,3 %'), ('Kessler, 1994 · EE. UU.', 1.6, PURPLE, '1,6 %'),
          ('Weissman, 1996 · varios países', 1.5, PURPLE, '0,3–1,5 %'), ('Szádóczky, 1998 · Hungría', 5.0, PURPLE, '5,0 %'),
          ('Angst, 1998 · Zúrich', 8.3, PURPLE, '8,3 %'), ('Judd y Akiskal, 2003 · EE. UU.', 6.3, PURPLE, '6,3 %'),
          ('Hirschfeld, 2003 · EE. UU.', 3.7, PURPLE, '3,7 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Prevalencia vital del espectro en muestras poblacionales (P935, tabla 2)', lr, 0, 10,
                [0, 2, 4, 6, 8, 10], suffix=' %', lw=200, pitch=17.0, rpad=80)
    lr = [('Tasa base 10 %, especificidad del 70–80 %', 50, OCHRE, '≈ 50 %'),
          ('Tasa base 10 %, especificidad > 95 %', 70, TEAL, '≈ 70 %'), ('Tasa base 50 %', 90, NAVY, '≈ 90 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Valor predictivo positivo de un cribado según la tasa base (P936)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=250, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('concobj', _fig_concobj, 'El espectro amplio y sus objeciones: cifras y valor predictivo (P935, P936)')


# ================================================================== cidival
def _fig_cidival(it, x0, t0, x1, t1, cap, ext):
    s3 = [('AUC', NAVY, 'sq', True), ('Kappa', PURPLE, 'o', True), ('VPP', TEAL, 'o', False)]
    rows = [('TB I', [0.99, 0.88, 0.79], 'VPN 1,0'), ('TB II o subumbral, juntos', [0.96, 0.88, 0.85], 'VPN 0,99'),
            ('Espectro completo', [0.99, 0.94, 0.88], 'VPN 1,0'), ('TB II por separado', [0.83, 0.50, 0.41], 'VPN 0,99'),
            ('Subumbral por separado', [0.73, 0.51, 0.58], 'VPN 0,99')]
    y = P_multi(it, x0, x1, t0 + 2, 'La CIDI frente a la SCID en la NCS-R (P929)', s3, rows, 0, 1,
                [0, 0.25, 0.5, 0.75, 1], lw=170, rpad=80, pitch=19.0, legrow=True, legx=x0 + 180)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    s2 = [('Sensibilidad', RED, 'o', True), ('Especificidad', BLUE, 'o', False)]
    rows = [('HCL-32 (cribado)', [81, 67], '81 y 67 %'), ('MDQ en atención primaria', [43, 95], '43 y 95 %')]
    return P_multi(it, x0, x1, y + 12, 'Dos cribados breves (P569, 2015)', s2, rows, 0, 100, [0, 25, 50, 75, 100],
                   suffix=' %', lw=170, rpad=80, pitch=19.0)


rehacer('cidival', _fig_cidival, 'Cribar y entrevistar: cuánto acierta cada instrumento (P929, P569)')


# ================================================================== epidep2h
def _fig_epidep2h(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Intentos de suicidio', RED), ('Familiar con TB', PURPLE)]
    rows = [('TB II½ · 164 (33,5 %)', [47, 10], ['47 %', '10 %']), ('TB II · 61 (12,4 %)', [33, 13], ['33 %', '13 %']),
            ('TB III · 28 (5,7 %)', [46, 14], ['46 %', '14 %']), ('TB IV · 22 (4,5 %)', [14, 0], ['14 %', '0 %']),
            ('Unipolar estricta · 174 (35,5 %)', [26, 3], ['26 %', '3 %'])]
    y = P_gbars(it, x0, x1, t0 + 2, 'Subgrupos blandos de EPIDEP (P938; suicidio p = 0,0002)', s2, rows, 0, 50,
                [0, 10, 20, 30, 40, 50], lw=200, rpad=50, pitch=24.0, bh=8.5, fmt=lambda v: '%d %%' % v)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    lr = [('TB II½', 23, PURPLE, '23 %'), ('TB II', 15, RED, '15 %'), ('TB III', 39, OCHRE, '39 %')]
    return P_lolli(it, x0, x1, y + 14, 'Viraje en la fase prospectiva (P938)', lr, 0, 50, [0, 10, 20, 30, 40, 50],
                   suffix=' %', lw=200, pitch=17.0, rpad=60)


rehacer('epidep2h', _fig_epidep2h, 'Bipolar II½ en EPIDEP: suicidio, carga familiar y viraje (P938)')


# ================================================================== tempsub
def _fig_tempsub(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Ciclotímico-sensible (49)', PURPLE, 'o', True), ('Hipertímico (40)', OCHRE, 'o', True)]
    rows = [('Episodios depresivos', [4.8, 3.5], '4,8 y 3,5'), ('Episodios hipomaníacos', [3.9, 2.0], '3,9 y 2,0'),
            ('Episodios maníacos', [1.9, 3.2], '1,9 y 3,2'), ('Hospitalizaciones', [1.76, 4.48], '1,76 y 4,48'),
            ('Intentos de suicidio', [0.77, 0.30], '0,77 y 0,30')]
    y = P_multi(it, x0, x1, t0 + 2, 'Curso del bipolar I según el factor temperamental: medias (P947, tabla 3)', s2, rows,
                0, 5, [0, 1, 2, 3, 4, 5], lw=170, rpad=100, pitch=19.0, legrow=True, legx=x0 + 180)
    y = note(it, x0, y + 8, 'Edad de inicio, sin diferencia significativa: 29,4 y 26,3 años.', x1)
    segs = [('Ciclotímico-sensible 46 %', 46, PURPLE), ('Hipertímico 19 %', 19, OCHRE), ('Sin explicar 35 %', 35, GRAY)]
    y = P_stack(it, x0, x1, y + 14, 'Varianza de las escalas TEMPS-A, SASI e IPSM explicada por cada factor (P947)', segs,
                h=24)
    return note(it, x0, y + 10, ext[0]['note'], x1)


rehacer('tempsub', _fig_tempsub, 'Temperamentos afectivos: dos disposiciones en el bipolar I (P947)')


# ================================================================== cycmodels
def _fig_cycmodels(it, x0, t0, x1, t1, cap, ext):
    chips = [('Independencia: temperamento ajeno al TB', BLUE), ('Independencia: trastorno ciclotímico distinto', BLUE),
             ('Interdependencia: continuo', PURPLE), ('estadificación', PURPLE), ('espectro', PURPLE)]
    y = P_chips2(it, x0, x1, t0 + 2, 'Cinco modelos de la relación entre ciclotimia y TB (P975)', chips)
    lr = [('Akiskal 1977 · a TB II en 2–3 años', 28.3, PURPLE, '28,3 %'), ('Akiskal 1977 · a TB I', 6.5, NAVY, '6,5 %'),
          ('Alloy 2011 · no clínica, a TB II', 42.1, PURPLE, '42,1 %'), ('Alloy 2011 · a TB I', 10.5, NAVY, '10,5 %'),
          ('Perugi 2003 · TB II con temperamento ciclotímico', 35.6, PURPLE, '35,6 %'),
          ('Perugi 2003 · TB II sin temperamento ciclotímico', 14.5, GRAY, '14,5 %'),
          ('Lewinsohn 1995 · TB II con ciclotimia previa', 27.3, PURPLE, '27,3 %'),
          ('Hantouche 1998 · TB II con temperamento ciclotímico', 88, PURPLE, '88 %')]
    y = P_lolli(it, x0, x1, y + 2, 'Ciclotimia que precede al TB (estudios citados en P975)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=270, pitch=14.0, rpad=60)
    lr = [('Primer episodio maníaco', 24.3, RED, '24,3 %'), ('Primer episodio depresivo', 54.0, BLUE, '54,0 %'),
          ('Primer episodio mixto', 67.4, PURPLE, '67,4 %')]
    y = P_lolli(it, x0, x1, y + 10, 'Temperamento ciclotímico previo según el primer episodio (1.089 TB I)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=270, pitch=14.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('cycmodels', _fig_cycmodels, 'Ciclotimia: cinco modelos entre temperamento y trastorno (P975)')


# ================================================================== cycperugi
def _fig_cycperugi(it, x0, t0, x1, t1, cap, ext):
    rows = [('Secuencia de los ciclos', 'MDI', 'DMI'), ('Evolución', 'Episódica', 'Inestable'),
            ('Intervalos', 'Libres', 'Ciclación rápida'), ('Tratamiento', 'Litio profiláctico', 'Antidepresivos empeoran')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Dos temperamentos, dos cursos según Koukopoulos (P976, tabla 1)',
                 ('Hipertímico estable', OCHRE), ('Ciclotímico inestable', PURPLE), rows, lw=160, pitch=27.0)
    lr = [('Deprimidos ambulatorios con depresión ciclotímica', 50, PURPLE, '≥ 50 %'),
          ('Deprimidos con rasgos ciclotímicos que eran TB II', 88, RED, '88 %')]
    y = P_lolli(it, x0, x1, y + 6, 'Dos cifras que cita la revisión (P976)', lr, 0, 100, [0, 25, 50, 75, 100],
                suffix=' %', lw=280, pitch=18.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('cycperugi', _fig_cycperugi, 'Ciclotimia: la primacía del temperamento (P976)')


# ================================================================== bp2reply
def _fig_bp2reply(it, x0, t0, x1, t1, cap, ext):
    rows = [('Sin diferencias biológicas', 'Tampoco se conoce la fisiopatología del TB (P967).', RED),
            ('Se solapa con el límite', 'La hipomanía es episódica; pueden coexistir (P967, P968).', RED),
            ('Sobrediagnóstico', 'Pesa más el infradiagnóstico; un 38 % de jóvenes sin tratar (P967).', RED),
            ('Interés de la industria', 'Le convendría fusionar subtipos y ahorrar ensayos (P968).', RED),
            ('Igual respuesta a fármacos', 'Casi no hay ensayos propios del TB II (P967, P968).', RED),
            ('Mejor un espectro', '¿Y la ciclotimia? Propone la polaridad predominante (P968).', RED)]
    y = P_list(it, x0, x1, t0 + 2, 'Las objeciones de Malhi (P846, a la izquierda) y las réplicas de Nierenberg y Vieta',
               rows, lw=200, gap=4.0)
    y = note(it, x0, y + 2, 'Fiabilidad en los ensayos de campo del DSM-5: buena para el TB I y el TB II; no para el TDM '
             'ni la ansiedad generalizada (P968).', x1)
    rows = [('Sin fronteras nítidas', 'Los estudios taxométricos describen un continuo, no categorías separadas.', TEAL),
            ('Riesgo poligénico', 'Factores de riesgo inespecíficos y aditivos, como en otras enfermedades complejas.', TEAL),
            ('Diátesis y estrés', 'El temperamento y los acontecimientos modulan cuándo y cómo se expresa el riesgo.', TEAL),
            ('Validez prospectiva', 'El TB no especificado deteriora como el TDM; más del 30 % de las ciclotimias progresa '
                                    'en 2–4 años.', TEAL)]
    y = P_list(it, x0, x1, y + 14, 'Antes del debate: el espectro, ¿mito o realidad? Argumentos a favor (P1372, 2010)', rows,
               lw=200, gap=4.0)
    return note(it, x0, y - 4, 'En contra: sin definiciones canónicas, invasión diagnóstica, menos eficacia del litio y más '
                'antipsicóticos. Propone intervenciones graduadas y revisar el diagnóstico con el tiempo (P1372).', x1)


rehacer('bp2reply', _fig_bp2reply, 'El TB II no es un mito: objeciones y réplicas (P846, P967, P968)')
