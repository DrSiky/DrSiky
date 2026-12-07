"""Atlas v4.0 · lote 56 · monografía de la olanzapina y de la combinación olanzapina-fluoxetina (OFC), patrón de pages78.

OLANZAPINA I (oftime): dos carriles, 1996–2026: la manía (ensayos con placebo y comparadores) y el mantenimiento, la depresión
y la OFC.
OLANZAPINA II (ofguides): autorizaciones y guías; discurso fechado de manuales.
OLANZAPINA III (offile): ficha de fuente única (FDA, Zyprexa, N56), el peso en la ficha y en los ensayos, la OFC a uno y otro
lado del Atlántico y tres discrepancias.

Fuentes en refs79 (P760–P775, N67–N68) y claves ya existentes (P255, P347, P640, P643, P736, P744, P84, P91, N40, N56, D07,
L13, L14). Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento regulatorio; G = guía; I = lectura
del atlas. No prescriptivo.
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


# ------------------------------------------------------------------ escala 1996–2026
Y0, GRID = 1995.5, tuple(range(1996, 2027))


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
            lab = y % 2 == 0
            it.append(line_top(tx(y), top - (4 if lab else 2), tx(y), top + (4 if lab else 2), stroke=INK, lw=0.9))
            if lab:
                s = '%d' % y
                it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
        it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
        it.append(text(66, top + 16, '1996–2026', 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def lane(*a, **k):
    return _ranged(P57.lane, *a, **k)


# ------------------------------------------------------------------ carriles
MANIA = [
    (1999.4, 'HGEH, 139 maníacos o mixtos, 3 semanas: respuesta del 48,6 frente al 24,2 %; ningún abandono por efectos '
             'adversos con olanzapina.', 'P760'),
    (1999.9, 'Frente al litio, 30 maníacos, 4 semanas: sin diferencias en las escalas principales; mejor en la CGI de '
             'gravedad (p = 0,025).', 'P763'),
    (2000.7, 'HGGW, 115, 4 semanas: YMRS −14,8 frente a −8,1, ya en la semana 1; respuesta del 65 frente al 43 %; peso +2,1 '
             'frente a +0,45 kg; somnolencia 38,2 frente a 8,3 %.', 'P761'),
    (2001.6, 'Intramuscular, 201 agitados: a las 2 h supera al lorazepam y al placebo; a las 24 h, solo al placebo.', 'P762'),
    (2002.0, 'Añadida a litio o valproato, 344 con respuesta parcial, 6 semanas: respuesta del 67,7 frente al 44,7 %.', 'P640'),
    (2002.4, 'Frente a divalproato, 248, 3 semanas: YMRS −13,4 frente a −10,4; peso +2,5 frente a +0,9 kg.', 'P736'),
    (2002.9, 'Frente a divalproato, 120, 12 semanas: sin diferencia de eficacia; peso +4,0 frente a +2,5 kg; una muerte por '
             'cetoacidosis diabética.', 'P764'),
    (2003.1, 'Los dos ensayos con placebo, juntos: remisión estricta (YMRS y HAM-D ≤ 7) del 18 frente al 7 %.', 'P765'),
    (2003.3, 'Manía disfórica, post hoc, 68 de 246: HAM-D −9,9 frente a −5,4 en la primera semana.', 'P766'),
    (2007.8, 'De 13 a 17 años, 161, 3 semanas: respuesta del 44,8 frente al 18,5 %; peso +3,7 frente a +0,3 kg; ganancia ≥ 7 % '
             'en el 41,9 frente al 1,9 %.', 'P770'),
    (2008.8, 'Manía leve o moderada, 521: separa del placebo a las 3 semanas; el divalproato, no.', 'P744'),
    (2012.1, 'Japón, 224, 3 semanas: YMRS −5,62 frente al placebo; viraje a depresión del 2,4 frente al 16,7 % con '
             'haloperidol.', 'P771'),
]
MANT = [
    (2003.5, '47 semanas frente a divalproato, 251: remisión en una mediana de 14 frente a 62 días; recaída 42,3 frente a '
             '56,5 %, sin diferencia.', 'P767'),
    (2003.85, 'Depresión TB I, 833, 8 semanas: MADRS −11,9, −15,0 y −18,5 (placebo, olanzapina, OFC); remisión del 24,5, 32,8 y '
              '48,8 %.', 'P255'),
    (2004.2, 'Añadida al eutimizante, 18 meses: recaída sindrómica sin diferencia; sintomática a los 163 frente a 42 días.',
     'P643'),
    (2005.5, 'Frente al litio, 431, 52 semanas: recaída del 30,0 frente al 38,8 %, no inferior; depresiva 15,7 frente a 10,7 %; '
             'peso +1,8 frente a −1,4 kg.', 'P768'),
    (2006.1, 'Retirada aleatorizada, 361 respondedores, 48 semanas: mediana de 174 frente a 22 días; recaída del 46,7 frente al '
             '80,1 %.', 'P769'),
    (2006.5, 'OFC frente a lamotrigina, 410, 7 semanas: respuesta antes (17 frente a 23 días); más peso y temblor.', 'P347'),
    (2012.3, 'Rama de referencia junto a risperidona inyectable, 18 meses: recaída del 23,8 frente al 56,4 % con placebo.',
     'P772 · L14 pág. 562'),
    (2012.8, 'Depresión TB I, 514, 6 semanas: MADRS −13,82 frente a −11,67; respuesta y remisión, sí; recuperación, no.',
     'P773'),
    (2013.5, 'Los dos ensayos de depresión, 1.214: mejora los ítems nucleares; responde mejor la melancolía.', 'P774'),
    (2015.2, 'OFC de 10 a 17 años, 255, 8 semanas: CDRS-R −28,4 frente a −23,4 (TE 0,46); peso +4,4 frente a +0,5 kg.', 'P775'),
    (2023.6, 'Red de depresión bipolar, 101 ECA: la OFC encabeza, con DME 0,41 frente a placebo.', 'P84'),
]


def oftime(n, part):
    it = new_page('Olanzapina y OFC: la evidencia, de 1999 a 2026', 'PARTE %s  ·  MONOGRAFÍA · OLANZAPINA I' % part,
                  tag_ok(f'E · P760–P775, P255, P347, P640, P643, P736, P744, P84 | I · dos carriles | relación con pp. {pg_new("ofguides")}, {pg_new("offile")} y {pg_new("valtime")}'), n)
    subtitle(it, 'Casi todo el expediente lo diseñó y financió el fabricante entre 1999 y 2007. La manía tiene seis ensayos '
                 'positivos; la prevención, un diseño enriquecido; la depresión, la OFC.')
    axis(it, 140)
    m = sorted(MANIA, key=lambda e: e[0])
    mcol = [222] * 4 + [430] * 5 + [640] * 3
    m = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(mcol, m)]
    lane(it, 158, 452, 'Manía', 'Ensayos con placebo y comparadores, por año de publicación.', RED, m, width=200,
         size=8.9, lead=10.7)
    p = sorted(MANT, key=lambda e: e[0])
    pcol = [470] * 6 + [700] * 4 + [912]
    p = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(pcol, p)]
    lane(it, 458, 790, 'Prevención, depresión y OFC', 'Mantenimiento, depresión bipolar, combinación con fluoxetina y redes.',
         PURPLE, p, width=200, size=8.9, lead=10.7)
    return it


REG = [
    (1996.75, 'FDA, 30-sep-1996: Zyprexa, aprobada en la esquizofrenia.', 'N67'),
    (1998.75, 'FDA, 2-oct-1998: carta de no aprobable para la manía (S-006).', 'N67'),
    (2000.2, 'FDA, 17-mar-2000: manía aguda, por dos ensayos de 3 y 4 semanas.', 'N67'),
    (2003.97, 'FDA, 24-dic-2003: Symbyax, primera indicación en la depresión bipolar; la FDA pidió justificar la falta de un '
              'brazo de fluoxetina sola y lo aceptó.', 'N68'),
    (2004.5, 'FDA: uso añadido a litio o valproato y mantenimiento (S-018, S-019), revisados en 2003–2004.', 'N67'),
    (2009.5, 'FDA, 2009: manía de 13 a 17 años; Symbyax en la depresión resistente.', 'N67 · N68'),
    (2014.5, 'NICE CG185: opción en la manía; OFC o quetiapina en la depresión moderada o grave.', 'D07'),
    (2018.2, 'CANMAT/ISBD 2018: segunda línea en la manía y el mantenimiento; OFC, segunda línea en la depresión TB I.',
     'P91 · D07'),
    (2023.4, 'VA/DoD 2023: opción en monoterapia en manía, depresión y prevención; evidencia insuficiente para añadir un '
             'antidepresivo, OFC incluida.', 'D07'),
    (2025.6, 'IPS 2025/2026: manía y mantenimiento; OFC, primera línea en la depresión TB I.', 'D07'),
    (2026.5, 'AEMPS: olanzapina oral en la manía moderada o grave y en la prevención tras respuesta; la OFC no está '
             'comercializada en España.', 'D07'),
    (2026.75, 'FDA, ficha de 6-oct-2026: la olanzapina sola no está indicada en la depresión bipolar.', 'N56'),
]
DISC_GJ = [
    (2007.0, 'Goodwin y Jamison: en Tohen 1999 la diferencia no aparece hasta la tercera semana, y responde menos de la mitad.',
     'L13 · pág. 738'),
    (2007.1, 'G&J: frente al litio (Berk 1999), una litemia media de 0,74 favorece a la olanzapina.', 'L13 · pág. 739'),
    (2007.2, 'G&J: Tohen 2002 (Lilly) y Zajecka 2002 (Abbott) discrepan por la dosis: 14,7 mg de olanzapina y 2.115 mg de '
             'valproato en el segundo.', 'L13 · pág. 739'),
    (2007.3, 'G&J: en la retirada aleatorizada, el 75 % de las recaídas con placebo llega en 1–2 meses: eficacia de '
             'continuación, no de profilaxis.', 'L13 · págs. 709–710'),
    (2007.4, 'G&J: en Tohen 2004 la ventaja (p = 0,023) es secundaria y se limita a la carga de síntomas.', 'L13 · pág. 709'),
    (2007.5, 'G&J: las curvas de peso frente al divalproato convergen al año porque abandonó el 85 %.', 'L13 · pág. 711'),
    (2007.6, 'G&J: efecto antidepresivo pequeño, por el insomnio, la ansiedad y la irritabilidad; con fluoxetina, más robusto.',
     'L13 · pág. 757'),
]
DISC_FK = [
    (2015.0, 'Fountoulakis: seis ensayos positivos en la manía, NNT de unos 5; respuesta a los 2–7 días; no vira a la depresión.',
     'L14 · pág. 489'),
    (2015.2, 'Fountoulakis: en Tohen 1999 la mejoría se ve desde la semana 1; por ítems, solo difieren sueño e irritabilidad.',
     'L14 · pág. 488'),
    (2015.4, 'Fountoulakis: la OFC es la única combinación con apoyo sólido en la depresión bipolar aguda.', 'L14 · pág. 550'),
    (2015.6, 'Fountoulakis: la eficacia preventiva no parece limitarse a quien respondió en la fase aguda; en la ciclación '
             'rápida, se desconoce.', 'L14 · pág. 562'),
    (2015.8, 'Fountoulakis: todos los preventivos salvo el litio, y quizá la olanzapina, se probaron en muestras enriquecidas.',
     'L14 · pág. 565'),
]


def ofguides(n, part):
    it = new_page('Olanzapina y OFC: autorizaciones, guías y discurso (1996–2026)', 'PARTE %s  ·  MONOGRAFÍA · OLANZAPINA II' % part,
                  tag_ok(f'F · N56, N67, N68 | G · P91, D07 | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("oftime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'En EE. UU. la depresión bipolar se autorizó para la combinación, nunca para la olanzapina sola; en España la '
                 'OFC no existe como producto. Las guías la ponen entre la segunda y la primera línea.')
    axis(it, 140)
    cols = [230] * 3 + [460] * 3 + [720] * 2 + [930] * 4
    reg = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(cols, sorted(REG, key=lambda e: e[0]))]
    lane(it, 158, 440, 'Autorizaciones y guías', 'FDA, AEMPS, NICE, CANMAT, VA/DoD e IPS.', TEAL, reg,
         width=190, size=9.0, lead=10.9)
    disc = [(e[0], e[1], e[2], (230 if k < 4 else 588) - X(e[0])) for k, e in enumerate(DISC_GJ)]
    disc += [(e[0], e[1], e[2], 866 - X(e[0])) for e in DISC_FK]
    lane(it, 446, 790, 'Discurso de manuales', 'Opinión de experto fechada (H): Goodwin y Jamison (G&J, 2007) en las dos columnas '
         'de la izquierda; Fountoulakis (2015) a la derecha.', OCHRE, disc, width=202, size=9.0, lead=10.9)
    return it


# ------------------------------------------------------------------ lámina III
def offile(n, part):
    it = new_page('Olanzapina y OFC: la ficha, el peso y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · OLANZAPINA III' % part,
                  tag_ok('F · N56 (fuente única de la ficha FDA), N40, N68, D07 | E · P760–P775, P255, L13, L14 | I · el peso crece con el tiempo de exposición'), n)
    subtitle(it, 'La ficha estadounidense da el peso por tramos de exposición hasta 36 meses; los ensayos agudos solo ven las '
                 'primeras semanas, y en los adolescentes la ganancia es mayor.')
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA, Zyprexa (N56; 6-oct-2026)', accent=NAVY)
    rows = [
        ('Indicación', 'Manía o episodios mixtos del TB I (dos ensayos de 3–4 semanas) y mantenimiento (uno); de 13 a 17 años, '
                       'un ensayo de 3 semanas, tras considerar otros fármacos por el peso y los lípidos.'),
        ('Añadida', 'A litio o valproato, por dos ensayos de 6 semanas; el mantenimiento combinado no se evaluó de forma '
                    'sistemática.'),
        ('Depresión', 'La olanzapina sola no está indicada; sí la combinación con fluoxetina (N40).'),
        ('Dosis', 'Inicio de 10–15 mg; 5–20 mg/día. OFC: 6/25 mg por la noche; eficaz con 6–12 mg y 25–50 mg.'),
        ('Lípidos', 'Triglicéridos en ayunas +50 mg/dL o más en el 39,6 % hasta 12 semanas (placebo 26,1 %) y en el 61,4 % '
                    'a 48 semanas o más.'),
        ('Glucosa', 'De normal a ≥ 126 mg/dL: 2,2 % hasta 12 semanas (placebo 3,4 %) y 12,8 % a 48 semanas o más.'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.4,
         where='offile-ficha', ymax=t1 - 8)
    # ---- el peso en la ficha y en los ensayos
    panel(it, 571, t0, 1141, t1, 'Peso medio ganado (kg) · ficha y ensayos', accent=PURPLE)
    xa0, xa1 = 760, 1100

    def H(v):
        return xa0 + (xa1 - xa0) * v / 12.0
    bars = [
        ('Ficha · adultos, 6 semanas', 2.6, NAVY, 'N56 · placebo −0,3'),
        ('Ficha · adultos, ≥ 48 semanas', 5.6, NAVY, 'N56 · ≥ 7 % en el 64 %'),
        ('Ficha · adolescentes, 3 semanas', 4.6, TEAL, 'N56 · placebo +0,3'),
        ('Ficha · adolescentes, ≥ 24 semanas', 11.2, TEAL, 'N56'),
        ('HGGW, 4 semanas', 2.1, RED, 'P761'),
        ('Frente a divalproato, 12 semanas', 4.0, RED, 'P764'),
        ('Adolescentes, 3 semanas', 3.7, RED, 'P770'),
        ('Fase abierta, 6–12 semanas', 3.1, RED, 'P769'),
        ('Frente al litio, 52 semanas', 1.8, RED, 'P768 · litio −1,4'),
        ('OFC, 10 a 17 años, 8 semanas', 4.4, RED, 'P775'),
    ]
    y = t0 + 46
    for lab, v, col, src in bars:
        it.append(text(589, y + 8, lab, 'Roboto-Regular', 8.8, INK))
        it.append(rect_top(xa0, y, H(v), y + 10, 2, fill=col))
        s = ('%.1f' % v).replace('.', ',') + ' · ' + src
        it.append(text(H(v) + 4, y + 8.5, s, 'Roboto-Regular', 8.2, GRAY))
        y += 19
    base = y + 2
    it.append(line_top(xa0, base, xa1, base, stroke=INK, lw=0.7))
    for v in range(0, 13, 2):
        it.append(line_top(H(v), base - 3, H(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(H(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    para(it, 589, base + 28, 'Azul oscuro y verde: ficha FDA; rojo: cada ensayo publicado. Duraciones distintas: no es una '
         'comparación. En la ficha, ≥ 7 % de ganancia en el 22,2 % de los adultos (placebo 3 %) y en el 40,6 % de los '
         'adolescentes (placebo 9,8 %).', 534, size=9.0, lead=11.6, color=INK)
    # ---- OFC a uno y otro lado
    t2 = 416.0
    panel(it, 50, t2, 1141, 616, 'La OFC a uno y otro lado del Atlántico', accent=TEAL)
    rows2 = [
        ['Existencia', 'Symbyax, cápsulas de dosis fija, aprobado el 24-dic-2003 (N68); hay genérico (N40).',
         'Sin presentación conjunta en CIMA: se prescriben olanzapina y fluoxetina por separado (D07).',
         'En España la OFC es una pauta, no un producto.'],
        ['Indicación', 'Depresión del TB I en adultos y de 10 a 17 años (P775); depresión resistente desde 2009 (N68).',
         'Olanzapina oral: manía moderada o grave y prevención tras respuesta (D07). Ninguna en la depresión bipolar.',
         'La depresión bipolar es uso fuera de ficha en España.'],
        ['Base', 'Tohen 2003 (P255): brazo de OFC de 86 pacientes frente a 370 con olanzapina sola, sin brazo de fluoxetina.',
         'Sin autorización de la combinación en España (D07).', 'Un brazo pequeño sostiene una indicación.'],
        ['Guías', 'VA/DoD 2023: evidencia insuficiente para añadir un antidepresivo, OFC incluida (D07).',
         'NICE 2014 y CANMAT 2018: opción o segunda línea; IPS 2025/2026: primera línea (D07).', 'Del «insuficiente» a la primera '
         'línea en dos años.'],
    ]
    _tab(it, 68, t2 + 50, [110, 340, 330, 270], ['Aspecto', 'EE. UU. · N68, N40', 'España · D07 (AEMPS)', 'Lectura (I)'], rows2,
         size=9.1, lead=11.3, pad=3.6, where='offile-ofc', ymax=608)
    t3 = 628.0
    tq = card_row(it, [
        dict(title='Prevenir o no recaer al retirar', pill='E · I', body=[
            'La mediana de 22 días con placebo (P769) es, para Goodwin y Jamison, recaída por retirada tras la respuesta aguda '
            '(L13, págs. 709–710). Fountoulakis cree que el efecto no se limita a los respondedores (L14, pág. 562); frente al '
            'litio, se partió de pacientes estabilizados con olanzapina y litio (P768).']),
        dict(title='Una semana o tres', pill='E · I', body=[
            'Del mismo ensayo (P760), Goodwin y Jamison dicen que la diferencia tarda tres semanas (L13, pág. 738) y '
            'Fountoulakis que se ve desde la primera, con YMRS −10,26 frente a −4,88 (L14, pág. 488). El resumen publicado solo da la '
            'respuesta, 48,6 frente a 24,2 %.']),
        dict(title='Quién financia, qué dosis', pill='E · I', body=[
            'Frente al divalproato, el ensayo de Lilly favorece a la olanzapina (P736) y el de Abbott no encuentra diferencias '
            '(P764). Goodwin y Jamison lo atribuyen a la dosis (L13, pág. 739); en ambos la olanzapina engorda más.'])],
        t3, X3, where='offile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('offile: tarjetas hasta %.0f' % tq)
    return it


for _f in (oftime, ofguides, offile):
    _f.nofix = True
PLACE = [
    ('14', 'cbzfile', oftime),
    ('14', 'oftime', ofguides),
    ('14', 'ofguides', offile),
]
