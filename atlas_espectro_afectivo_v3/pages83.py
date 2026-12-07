"""Atlas v4.0 · lote 61 · monografía de la risperidona, patrón de pages82.

RISPERIDONA I (rsptime): dos carriles, 1998–2026: la manía aguda y la prevención con la depresión bipolar.
RISPERIDONA II (rspguides): autorizaciones (FDA 2003–2025, AEMPS) y guías; lectura de Goodwin y Jamison (L13) y Fountoulakis
(L14), con página; tabla por fase.
RISPERIDONA III (rspfile): ficha FDA/AEMPS, descenso de la YMRS por ensayo, Risperdal a uno y otro lado del Atlántico y tres
discrepancias.

Fuentes en refs84 (P819–P830, N71) y claves ya existentes (P641, P642, P772, P83, P92, N57, D08). No prescriptivo.
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE  # noqa: F401
from pages54 import _tab
import pages57 as P57

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ escala 1998–2026
Y0, GRID = 1997.5, tuple(range(1998, 2027))


def _ranged(fn, *a, **k):
    old = P57.Y0, P57.GRID
    P57.Y0, P57.GRID = Y0, GRID
    try:
        return fn(*a, **k)
    finally:
        P57.Y0, P57.GRID = old


def X(y):
    return P57.TX0 + (y - Y0) * (P57.TX1 - P57.TX0) / (P57.Y1 - Y0)


def axis(it, top):
    def draw():
        tx = P57.tx
        it.append(line_top(P57.TX0, top, P57.TX1, top, stroke=INK, lw=0.9))
        for y in GRID:
            it.append(line_top(tx(y), top - 4, tx(y), top + 4, stroke=INK, lw=0.9))
            s = '%d' % y
            it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
        it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
        it.append(text(66, top + 16, '1998–2026', 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def lane(*a, **k):
    return _ranged(P57.lane, *a, **k)


# ------------------------------------------------------------------ carriles
MANIA = [
    (1998.4, 'Segal, 45 ingresados, 28 días: risperidona 6 mg, haloperidol 10 mg y litio mejoran por igual; síntomas '
             'extrapiramidales sin diferencia frente al haloperidol.', 'P819'),
    (2002.5, 'Añadida a litio o valproato, frente a haloperidol y placebo, 156, 3 semanas: ambos superan al eutimizante solo; '
             'antiparkinsonianos en 8, 17 y 38 %.', 'P641'),
    (2003.1, 'Añadida, 151: YMRS −14,5 frente a −10,3; con carbamazepina, 40 % menos de fármaco en plasma.', 'P642'),
    (2004.4, 'Hirschfeld, EE. UU., 259, 3 semanas: YMRS −10,6 frente a −4,8; separa desde el día 3.', 'P820'),
    (2005.0, 'Smulevich, 438, frente a haloperidol y placebo: −15,1 y −13,9 frente a −9,4; extrapiramidalismo 17, 40 y 9 %.',
     'P823 · L14'),
    (2005.6, 'Khanna, India, 290 con YMRS basal de 37,2: −23,2 frente a −10,8 a 3 semanas.', 'P824 · D08'),
    (2005.7, 'Mismo ensayo, análisis de remisión sostenida (YMRS ≤ 8): 42 frente a 13 %.', 'P825'),
    (2006.1, 'Cochrane, 6 ECA y 1.343 participantes: −5,75 puntos de YMRS frente a placebo; igual al haloperidol; más peso, '
             'extrapiramidalismo, sedación y prolactina.', 'P826'),
    (2009.85, 'Pediatría, 10 a 17 años, 169: −18,5 (0,5–2,5 mg) y −16,5 (3–6 mg) frente a −9,1; el tramo bajo, mejor balance.',
     'P828'),
    (2011.7, 'Red de antimaníacos: la risperidona, en el grupo más eficaz, por encima de la asenapina.', 'P83'),
    (2012.4, 'TEAM, niños sin tratamiento previo, 279: respuesta del 68,5 % con risperidona y del 24,0 % con divalproato; más '
             'peso y prolactina.', 'P92'),
]
PREV = [
    (2004.4, 'Continuación abierta de 10 semanas, añadida: entran 85 de 156 y completan 48; remiten 38 de ellos (79 %).', 'P821'),
    (2004.9, 'Depresión bipolar, 30 pacientes con eutimizante: risperidona, paroxetina y su combinación, igual de modestas.',
     'P822'),
    (2006.8, 'Cochrane de largo plazo: no encuentra ningún ensayo aleatorizado de prevención con risperidona.', 'P827'),
    (2009.9, 'Inyectable añadido, ≥ 4 episodios en el año previo, 124, 52 semanas: recaen 23,1 frente a 45,8 %.', 'P829'),
    (2010.5, 'Quiroz, inyectable en monoterapia, 303 aleatorizados, hasta 24 meses: retrasa la recurrencia maníaca '
             '(p < 0,001), no la depresiva (p = 0,805); recurren 30 frente a 56 %.', 'P830 · L14'),
    (2012.8, 'Vieta, 18 meses, con brazo de olanzapina: p = 0,057 en el análisis principal; recaída maníaca 19,8 frente a '
             '39,1 %; depresiva sin diferencia.', 'P772 · L14'),
    (2026.0, 'Fornaro, red de mantenimiento, 44 ensayos y 10.867 participantes: el inyectable de 25 mg, entre los superiores al '
             'placebo en el análisis restringido.', 'D08'),
]


def rsptime(n, part):
    it = new_page('Risperidona: la evidencia, de 1998 a 2026', 'PARTE %s  ·  MONOGRAFÍA · RISPERIDONA I' % part,
                  tag_ok(f'E · P819–P830, P641, P642, P772, P83, P92 | I · dos carriles | relación con pp. {pg_new("rspguides")} y {pg_new("rspfile")}'), n)
    subtitle(it, 'Cinco ensayos positivos frente a placebo en la manía, casi todos de Johnson & Johnson; la prevención, solo '
                 'con el inyectable, protege de la manía y no de la depresión.')
    axis(it, 140)
    a = sorted(MANIA, key=lambda e: e[0])
    acol = [222] * 3 + [440] * 3 + [660] * 3 + [880] * 2
    a = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(acol, a)]
    lane(it, 158, 432, 'Manía aguda', 'Ensayos en monoterapia y añadidos, pediatría y metaanálisis, por año.', TEAL, a,
         width=210, size=10.3, lead=12.9)
    b = sorted(PREV, key=lambda e: e[0])
    bcol = [222] * 2 + [440] * 2 + [660] * 2 + [880]
    b = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(bcol, b)]
    lane(it, 438, 652, 'Prevención y depresión', 'Continuación, inyectable de acción prolongada y depresión bipolar.',
         PURPLE, b, width=210, size=10.4, lead=13.0)
    tq = card_row(it, [
        dict(title='1998–2006: la manía', pill='E · F', body=[
            'Tras un ensayo pequeño frente a litio y haloperidol (P819), dos ensayos añadidos (P641, P642) y tres en '
            'monoterapia (P820, P823, P824) sostienen la indicación de 2003 (N71); Cochrane lo resume en 2006 (P826).']),
        dict(title='2006–2012: la prevención', pill='E · I', body=[
            'En 2006 no había ningún ensayo de prevención (P827). Llegaron después con el inyectable, añadido (P829) o solo '
            '(P830, P772): previenen la manía; la depresión, no.']),
        dict(title='2009–2026: niños y síntesis', pill='E · I', body=[
            'En pediatría, dosis bajas bastan (P828) y la risperidona supera al divalproato a costa de peso y prolactina (P92). '
            'Las redes la sitúan entre los antimaníacos más eficaces (P83, D08).'])],
        664, X3, where='rsptime', bsize=9.8, lead=13.0)
    if tq > 790:
        L.WARN.append('rsptime: tarjetas hasta %.0f' % tq)
    return it


REG = [
    (2003.78, 'FDA, 14-oct-2003: primera carta de acción sobre la manía; la respuesta completa llega el 31-oct.', 'N71'),
    (2003.92, 'FDA, 4-dic-2003: manía o episodio mixto del TB I, en monoterapia o añadida a litio o valproato, a corto plazo.',
     'N71'),
    (2004.0, 'Con la aprobación, compromiso de un estudio de eficacia a largo plazo en respondedores, con informe final en '
             'diciembre de 2007.', 'N71'),
    (2007.45, 'FDA, junio de 2007: manía de 10 a 17 años y esquizofrenia de 13 a 17.', 'N71 · P828'),
    (2009.1, 'FDA, 9-feb-2009: carta de acción sobre el inyectable añadido; respuesta completa el 26-mar.', 'N71'),
    (2009.37, 'FDA, 15-may-2009: Risperdal Consta en el mantenimiento del TB I, solo o añadido; exime de estudios '
              'pediátricos.', 'N71 · P829 · P830'),
    (2014.5, 'NICE CG185: entre las opciones antipsicóticas iniciales de la manía; en la prevención, un antipsicótico si el '
             'litio no es adecuado.', 'D08'),
    (2023.3, 'CANMAT/ISBD 2023: oral en primera línea en la manía, sola o con litio o divalproato; el inyectable, segunda línea '
             'de mantenimiento.', 'D08'),
    (2023.5, 'VA/DoD 2023: opción oral si no se eligen las prioritarias; el inyectable, entre las alternativas para prevenir la '
             'manía.', 'D08'),
    (2025.6, 'IPS 2025: entre las opciones iniciales de la manía; destaca el inyectable cada dos semanas.', 'D08'),
    (2025.8, 'FDA, oct-2025: Uzedy, subcutáneo mensual, en el mantenimiento del TB I, por puente regulatorio.', 'D08'),
    (2026.3, 'AEMPS: oral en los episodios maníacos moderados a graves; Consta y Okedi, solo en la esquizofrenia.', 'D08'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: las manías del ensayo de Khanna eran mucho más graves que las de otros ensayos; de ahí el '
             '−23,2.', 'L13 · p. 740'),
    (2007.2, 'Hirschfeld: respuesta del 43 frente al 24 % y remisión del 38 frente al 20 %; el extrapiramidalismo, mayor pero '
             'leve.', 'L13 · p. 740'),
    (2007.4, 'Perlis 2006: risperidona y olanzapina, igual de antimaníacas; la olanzapina alivió más la depresión y dio más '
             'peso.', 'L13 · p. 740'),
    (2007.6, 'En el mantenimiento solo había datos preliminares y abiertos, como la serie de Ghaemi y Sachs (1997).',
     'L13 · p. 836'),
    (2015.0, 'Fountoulakis: el ensayo de Khanna abrió un debate sobre los límites del placebo en la manía.',
     'L14 · pp. 495–496'),
    (2015.2, 'Cuatro estudios positivos, NNT de 3 a 5 y efecto desde el día 3; se desconoce su efecto en la ciclación rápida.',
     'L14 · p. 496'),
    (2015.4, 'En la depresión, Shelton y Stahl no hallaron diferencias entre las tres ramas (HAM-D −5,2, −5,6 y −6,3).',
     'L14 · p. 548'),
    (2015.6, 'Vieta 2012: recaída depresiva del 19,1 % con el inyectable, 9,2 % con olanzapina y 17,3 % con placebo.',
     'L14 · p. 564'),
]


def rspguides(n, part):
    it = new_page('Risperidona: autorizaciones, guías y manuales (2003–2026)', 'PARTE %s  ·  MONOGRAFÍA · RISPERIDONA II' % part,
                  tag_ok(f'F · N57, N71 | G · D08 | E · P819–P830 | H · L13, L14, lectura de manual | I · cada carril por separado | relación con pp. {pg_new("rsptime")} y {pg_new("rspfile")}'), n)
    subtitle(it, 'La FDA aprobó la manía en 2003 y pidió un estudio a largo plazo; el mantenimiento llegó en 2009, pero con el '
                 'inyectable. En España, la indicación bipolar es solo oral y solo de la manía.')
    axis(it, 140)
    cols = [230] * 3 + [460] * 3 + [700] * 3 + [930] * 3
    reg = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(cols, sorted(REG, key=lambda e: e[0]))]
    lane(it, 158, 384, 'Autorizaciones y guías', 'FDA, AEMPS, NICE, CANMAT, VA/DoD e IPS.', TEAL, reg,
         width=210, size=9.8, lead=12.0)
    scol = [230] * 2 + [460] * 2 + [700] * 2 + [930] * 2
    dis = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(scol, sorted(DISC, key=lambda e: e[0]))]
    lane(it, 390, 566, 'Lectura de los manuales', 'Goodwin y Jamison 2007 (L13) y Fountoulakis 2015 (L14), con página.',
         OCHRE, dis, width=210, size=9.8, lead=12.0)
    t2 = 578.0
    panel(it, 50, t2, 1141, 790, 'Cada guía, por fase (G; D08 salvo indicación)', accent=TEAL)
    rows = [
        ['CANMAT/ISBD 2023', 'Oral en primera línea, sola o con litio o divalproato.', 'No establecida.',
         'Inyectable, solo o añadido: segunda línea.'],
        ['VA/DoD 2023', 'Opción oral si no se eligen las prioritarias; también añadida.', '—',
         'Inyectable, entre las alternativas para prevenir la manía.'],
        ['NICE CG185 (2014)', 'Entre las opciones antipsicóticas iniciales.', '—',
         'Un antipsicótico, incluida la risperidona, si el litio no es adecuado.'],
        ['IPS 2025', 'Entre las opciones iniciales.', 'No establecida.',
         'El inyectable cada dos semanas, con la base de ensayos más relevante.'],
        ['AEMPS (ficha)', 'Oral: episodios maníacos moderados a graves.', '—', 'Sin indicación; Consta, solo esquizofrenia.'],
    ]
    _tab(it, 68, t2 + 48, [150, 330, 200, 375], ['Guía', 'Manía aguda', 'Depresión aguda', 'Mantenimiento'], rows,
         size=9.2, lead=11.3, pad=3.4, where='rspguides-fase', ymax=760)
    para(it, 68, 772, '—: la fuente consultada no da una posición para esa fase. «No establecida»: la guía no la recoge como '
         'monoterapia de la depresión bipolar (D08).', 1000, size=8.8, lead=11, color=GRAY)
    return it


# ------------------------------------------------------------------ lámina III
def rspfile(n, part):
    it = new_page('Risperidona: la ficha, la manía y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · RISPERIDONA III' % part,
                  tag_ok('F · N57, N71, D08 | E · P820–P830, P641, P642 | I · la diferencia frente a placebo depende sobre todo de la gravedad basal y de la respuesta al placebo'), n)
    subtitle(it, 'Con risperidona, la YMRS baja de 10 a 23 puntos en 3 semanas; con placebo, de 5 a 11. La gravedad basal y la '
                 'respuesta al placebo explican más diferencias entre ensayos que la dosis.')
    t0, t1 = 128.0, 424.0
    panel(it, 50, t0, 560, t1, 'Ficha · FDA (N57, N71) y AEMPS (D08)', accent=NAVY)
    rows = [
        ('Indicación', 'FDA: esquizofrenia (1993) y manía o episodio mixto del TB I, sola o con litio o valproato, en adultos '
                       'y de 10 a 17 años (N57, N71). AEMPS: episodios maníacos moderados a graves (D08).'),
        ('Dosis', 'CIMA: inicio con 2 mg/día y ajustes de 1 mg cada ≥ 24 h, entre 1 y 6 mg; más de 6 mg no se ha estudiado '
                  'en la manía (D08).'),
        ('Cinética', 'Semivida de 3 h del fármaco y de unas 24 h de la fracción activa; el CYP2D6 cambia su proporción. En '
                     'insuficiencia renal o hepática, mitad de dosis (D08).'),
        ('Prolactina', 'En los ensayos pediátricos de TB y esquizofrenia, elevada en el 82–87 % frente al 3–7 % con placebo '
                       '(N71, ficha de 2007).'),
        ('Tolerancia', 'Más peso, extrapiramidalismo, sedación y prolactina que el placebo; más peso y menos extrapiramidalismo '
                       'que el haloperidol (P826). Peso ≥ 7 % en el 12 frente al 3 % con el inyectable (P830).'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.4, lead=11.8, pad=4.0,
         where='rspfile-ficha', ymax=t1 - 8)
    # ---- YMRS
    panel(it, 571, t0, 1141, t1, 'YMRS a 3 semanas: descenso con risperidona y con placebo', accent=TEAL)
    xa0, xa1 = 800, 1060

    def H(v):
        return xa0 + (xa1 - xa0) * v / 25.0
    pairs = [
        ('Hirschfeld 2004 · EE. UU.', 10.6, 4.8, 'P820'),
        ('Smulevich 2005 · internacional', 15.1, 9.4, 'P823 · L14'),
        ('Khanna 2005 · India', 23.2, 10.8, 'P824 · D08'),
        ('Sachs 2002 · añadida', 14.3, 8.2, 'P821'),
        ('Yatham 2003 · añadida', 14.5, 10.3, 'P642'),
        ('Haas 2009 · 10–17 años, 0,5–2,5 mg', 18.5, 9.1, 'P828'),
    ]
    y = t0 + 46
    for lab, va, vp, src in pairs:
        it.append(text(589, y + 9, lab, 'Roboto-Regular', 8.8, INK))
        it.append(text(589, y + 21, src, 'Roboto-Regular', 8.2, GRAY))
        for v, col, nm, dy in ((va, TEAL, 'risperidona', 0), (vp, GRAY, 'placebo', 12)):
            it.append(rect_top(xa0, y + dy, H(v), y + dy + 9, 2, fill=col))
            s = '−' + ('%.1f' % v).replace('.', ',') + ' · ' + nm
            it.append(text(H(v) + 4, y + dy + 8, s, 'Roboto-Regular', 8.0, GRAY))
        y += 31
    base = y + 2
    it.append(line_top(xa0, base, xa1, base, stroke=INK, lw=0.7))
    for v in range(0, 26, 5):
        it.append(line_top(H(v), base - 3, H(v), base + 3, stroke=INK, lw=0.7))
        s = ('−%d' % v) if v else '0'
        it.append(text(H(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    para(it, 589, base + 26, 'Turquesa: risperidona; gris: placebo. Sachs 2002 se lee en la fase doble ciego del ensayo P641, '
         'tal como la resume P821. Las YMRS basales difieren: la de Khanna era de 37,2.', 534, size=9.0, lead=11.6,
         color=INK)
    # ---- a uno y otro lado
    t2 = 436.0
    panel(it, 50, t2, 1141, 628, 'Risperdal a uno y otro lado del Atlántico', accent=OCHRE)
    rows2 = [
        ['Autorización', 'Esquizofrenia (1993); manía, sola o añadida, desde el 4-dic-2003 (N57, N71).',
         'Oral en los episodios maníacos moderados a graves (D08).', 'La indicación aguda coincide.'],
        ['Mantenimiento', 'Consta, solo o añadido, desde el 15-may-2009 (N71); Uzedy, por puente, desde 2025 (D08).',
         'Sin indicación; Consta y Okedi, solo en la esquizofrenia (D08).',
         'El inyectable en el TB es uso fuera de ficha en España.'],
        ['Pediatría', 'Manía de 10 a 17 años desde junio de 2007 (N71), con el ensayo de 3 semanas (P828).',
         'La fuente consultada no recoge indicación pediátrica en el TB (D08).', 'Datos pediátricos sin traducción en España.'],
        ['Depresión', 'Sin indicación (N57).', 'Sin indicación (D08).',
         'Ninguna guía la recoge como monoterapia de la depresión (D08).'],
    ]
    _tab(it, 68, t2 + 50, [110, 340, 330, 270], ['Aspecto', 'EE. UU. · N57, N71', 'España · D08 (AEMPS)', 'Lectura (I)'],
         rows2, size=9.4, lead=11.8, pad=4.2, where='rspfile-atl', ymax=620)
    t3 = 640.0
    tq = card_row(it, [
        dict(title='El placebo en la India', pill='E · H · I', body=[
            'El ensayo de Khanna (P824) dio el mayor efecto con pacientes muy graves (L13, pág. 740) y abrió un debate sobre la '
            'ética del placebo en la manía (L14, pp. 495–496). Su efecto no es trasladable a manías menos graves.']),
        dict(title='Un mantenimiento prometido en 2003', pill='F · E · I', body=[
            'La FDA pidió en 2003 un estudio a largo plazo en respondedores (N71); en 2006 Cochrane no halló ninguno (P827). '
            'El mantenimiento llegó en 2009 con el inyectable (P829, P830); el oral nunca lo obtuvo.']),
        dict(title='Previene la manía, no la depresión', pill='E · H · I', body=[
            'Quiroz (P830, p = 0,805) y Vieta (P772, p = 0,655) no separan en la recaída depresiva; en Vieta, solo la olanzapina '
            'la redujo (L14, pág. 564). La protección es de polaridad maníaca.'])],
        t3, X3, where='rspfile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('rspfile: tarjetas hasta %.0f' % tq)
    return it


for _f in (rsptime, rspguides, rspfile):
    _f.nofix = True
PLACE = [
    ('14', 'arifile', rsptime),
    ('14', 'rsptime', rspguides),
    ('14', 'rspguides', rspfile),
]
