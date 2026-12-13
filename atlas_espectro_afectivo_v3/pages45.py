"""Atlas v4.0 · prototipo de lámina monográfica: asenapina (dos pliegos A3).

Pliego A: banda temporal local con tres carriles (evidencia; autorizaciones y guías; discurso de los manuales).
Pliego B: origen estructural, receptorama de fuente única (ficha de la FDA, N7) y estado de la evidencia en depresión.

Fuentes en refs45 (P309–P327, N7–N10, L07–L12) y claves ya existentes (P83, P91, P142, L01, L03, D11).
Datos verificados en PubMed, fichas técnicas y ClinicalTrials.gov el 29-nov-2026. Claves de etiqueta: E = ensayo,
revisión u opinión de experto fechada; F = ficha o documento regulatorio; G = guía; H = hipótesis mecanicista;
I = lectura del atlas. No prescriptivo.
"""
import math

from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para, chip, GREEN, DEP, MAN, SOFT  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED

# ------------------------------------------------------------------ escala temporal (rota en 2008)
TX0, TXB0, TXB1, TX1 = 196.0, 316.0, 334.0, 1128.0      # 1988–2008 comprimido; 2008–2026 lineal
Y0, YB, Y1 = 1988.0, 2008.0, 2026.5


def tx(y):
    if y <= YB:
        return TX0 + (y - Y0) * (TXB0 - TX0) / (YB - Y0)
    return TXB1 + (y - YB) * (TX1 - TXB1) / (Y1 - YB)


def lane(it, t0, t1, label, sub, col, events, width=118, rowh=None, size=8.7, lead=10.6):
    """Carril con eventos. events: (año, texto, clave[, fila forzada]). Asignación de filas voraz."""
    it.append(rect_top(50, t0, 1141, t1, 8, fill=WHITE, stroke=LINE, lw=0.9))
    it.append(rect_top(50, t0, 55, t1, 2, fill=col))
    yy = para(it, 66, t0 + 24, label, 116, size=12.5, color=NAVY, lead=15, font='Roboto-Bold')
    para(it, 66, yy + 4, sub, 116, size=8.8, color=GRAY, lead=11.4)
    # rejilla de años
    for y in (1990, 2000) + tuple(range(2009, 2027)):
        it.append(line_top(tx(y), t0 + 8, tx(y), t1 - 8, stroke=(0.92, 0.91, 0.88), lw=0.6))
    it.append(line_top(TXB0 + 3, t0 + 8, TXB1 - 3, t1 - 8, stroke=LINE, lw=0.8, dash=[2, 2]))
    placed = []
    need = t0
    for ev in sorted(events, key=lambda e: e[0]):
        y, s, key = ev[0], ev[1], ev[2]
        x = tx(y)
        lines = wrap(s, 'Roboto-Regular', size, width - 8)
        h = 13 + len(lines) * lead + 2
        best = None
        for dx in (0, 12, 24, 36, 48, 60, 72):
            xx = min(x + dx, 1136 - width)
            top = t0 + 8
            moved = True
            while moved:
                moved = False
                for (a0, a1, b0, b1) in placed:
                    if xx < a1 + 4 and xx + width > a0 and top < b1 + 6 and top + h > b0:
                        top = b1 + 6
                        moved = True
            if best is None or top < best[1] - 0.5:
                best = (xx, top)
        xx, top = best
        placed.append((xx, xx + width, top, top + h))
        need = max(need, top + h + 6)
        it.append(line_top(xx, top + 2, xx, top + h - 2, stroke=col, lw=1.6))
        if xx - x > 0.5:
            it.append(line_top(x, top + 2, xx, top + 2, stroke=col, lw=0.9))
            dot(it, x, top + 2, 2.2, col)
        x = xx
        ys = '%d' % int(y)
        it.append(text(x + 5, top + 11, ys, 'Roboto-Bold', 8.6, col))
        it.append(text(x + 5 + sw(ys, 'Roboto-Bold', 8.6) + 5, top + 11, key, 'Roboto-Medium', 8.2, GRAY))
        for k, ln in enumerate(lines):
            it.append(text(x + 5, top + 11 + lead * (k + 1), ln, 'Roboto-Regular', size, INK))
    if need > t1:
        L.WARN.append('carril %s: necesita %.0f pt y dispone de %.0f' % (label, need - t0, t1 - t0))
    return need - t0


def axis(it, top):
    it.append(line_top(TX0, top, TXB0, top, stroke=INK, lw=0.9))
    it.append(line_top(TXB1, top, TX1, top, stroke=INK, lw=0.9))
    for y in (1990, 2000):
        it.append(line_top(tx(y), top - 4, tx(y), top + 4, stroke=INK, lw=0.9))
        s = '%d' % y
        it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
    for y in range(2009, 2027):
        it.append(line_top(tx(y), top - 4, tx(y), top + 4, stroke=INK, lw=0.9))
        s = '%d' % y
        it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
    it.append(text(TXB0 - 6, top + 16, '//', 'Roboto-Medium', 9, GRAY))
    it.append(text(66, top + 4, 'Escala rota en 2008', 'Roboto-Regular', 8.8, GRAY))
    it.append(text(66, top + 16, '1988–2008 comprimido', 'Roboto-Regular', 8.8, GRAY))


# ------------------------------------------------------------------ carriles (texto completo, clave al final)
EVID = [
    (1990, 'Org 5222, de Organon: antagonista D2, D1, 5-HT2 e histamínico, sin efecto anticolinérgico (estudios en animales).', 'P309 · P310'),
    (2009.0, 'Manía o mixto, 3 semanas, n = 488: YMRS −10,8 con asenapina frente a −5,5 con placebo.', 'P312'),
    (2009.5, 'Extensiones doble ciego de 9 y de 40 semanas frente a olanzapina.', 'P314 · P315'),
    (2010.0, 'Segundo ensayo de 3 semanas, n = 488: YMRS −11,5 frente a −7,8; la respuesta no superó al placebo.', 'P313'),
    (2011.0, 'Red de antimaníacos: DME −0,30 (−0,53 a −0,07), por debajo de haloperidol y risperidona.', 'P83'),
    (2011.5, 'Post hoc de los dos ensayos: menor MADRS en mixtos y en manía con síntomas depresivos.', 'P316'),
    (2012.1, 'Adición a litio o valproato, n = 324: mejora la manía; MADRS sin diferencia con placebo.', 'P317'),
    (2014.4, 'Adición en depresión mayor, n = 46: MADRS −14,3 frente a −11,6, sin análisis comparativo; completó el 61 % frente al 100 %.', 'NCT01670019'),
    (2015.4, 'Post hoc en depresión mixta (MADRS ≥ 20): mejor que placebo en el día 21.', 'P318'),
    (2015.9, 'Pediatría, 10–17 años, n = 403: superior en YMRS; más peso e insulina.', 'P319'),
    (2016.0, 'Dosis fijas de 5 y 10 mg/12 h: ambas superan al placebo, sin ganancia con 10 mg.', 'P320 · N10'),
    (2017.5, 'Único ensayo en depresión bipolar (51 de 86 previstos): se interrumpe por reclutamiento, sin resultados.', 'NCT01807741'),
    (2018.0, 'Retirada aleatorizada, 549 abiertos y 253 aleatorizados: recurrencia de cualquier episodio HR 0,22 (0,11–0,43).', 'P321 · D11'),
]
REG = [
    (2009.6, 'FDA: esquizofrenia y episodio maníaco o mixto del TB-I en adultos (13 de agosto).', 'N7'),
    (2010.4, 'EMA y AEMPS (Sycrest): solo episodios maníacos del TB-I; se rechaza la esquizofrenia por falta de eficacia.', 'N9 · N10'),
    (2010.9, 'FDA: adición a litio o valproato y mantenimiento en la esquizofrenia.', 'L12'),
    (2013.0, 'CANMAT: primera línea en manía, sola o añadida; tercera línea en mantenimiento.', 'P323'),
    (2015.2, 'FDA: manía pediátrica, de 10 a 17 años.', 'N7 · P319'),
    (2017.0, 'FDA: mantenimiento del TB-I en monoterapia, adultos, tras el ensayo de retirada.', 'N8'),
    (2018.2, 'CANMAT: primera línea en manía y en mantenimiento; en depresión TB-I, tercera línea y solo añadida (nivel 4).', 'P91'),
    (2019.8, 'FDA: parche transdérmico (Secuado), solo para la esquizofrenia.', 'L12'),
    (2021.4, 'CANMAT rasgos mixtos: opción en el episodio mixto DSM-IV; ninguna en la depresión mixta.', 'P142'),
    (2025.0, 'Ficha FDA vigente: sin indicación en depresión; mecanismo «desconocido».', 'N7'),
]
DISC = [
    (2008.0, 'Stahl, 3.ª ed.: «relacionada con la mirtazapina», con «posibles acciones antidepresivas»; futuro estabilizador.', 'L07 · H', 0),
    (2008.6, 'Ghaemi, Mood Disorders, 2.ª ed.: no la menciona.', 'L01 · H', 2),
    (2010.0, 'Stahl, Illustrated: 5-HT2C y α2 «sugieren» acción antidepresiva; «hace falta más investigación».', 'L11 · H', 1),
    (2013.0, 'Stahl, 4.ª ed.: perfil antidepresivo «teórico» y «convincente», pendiente de estudio; «solo se han probado» acciones antipsicóticas y antimaníacas.', 'L08 · H'),
    (2019.0, 'Ghaemi: probada en manía, no en depresión bipolar; mejora síntomas depresivos en los mixtos.', 'L03 · H'),
    (2021.0, 'Stahl, 5.ª ed.: desaparece el párrafo antidepresivo; ganan la vía sublingual y la tolerancia.', 'L09 · H', 0),
    (2021.5, 'Prescriber\'s Guide, 7.ª ed.: conserva la «perla» del uso potencial en depresión resistente y bipolar.', 'L10 · H', 1),
    (2024.0, 'Schatzberg, 6.ª ed.: formulaciones, cinética y ensayos de manía; sin apartado de depresión.', 'L12 · H', 2),
]


def asenatime(n, part):
    it = new_page('Asenapina: evidencia, autorizaciones y discurso (1990–2026)', 'PARTE %s  ·  MONOGRAFÍA · ASENAPINA I' % part,
                  tag_ok('E · P309–P321, P83 | F · N7–N10 | G · P91, P142, P323 | H · manuales L01, L03, L07–L12, fechados | I · cada carril por separado | relación con p. 93 y D11'), n)
    subtitle(it, 'Lo probado es antimaníaco y preventivo; lo autorizado lo sigue con años de retraso; el discurso antidepresivo nace del receptorama y se apaga a medias.')
    axis(it, 140)
    lane(it, 158, 424, 'Evidencia', 'Ensayos, post hoc y redes. Año de publicación o de registro.', RED, EVID, width=134)
    lane(it, 430, 610, 'Autorizaciones y guías', 'FDA, EMA, AEMPS y CANMAT.', TEAL, REG, width=124)
    lane(it, 616, 790, 'Discurso de los manuales', 'Opinión de experto fechada (H).', OCHRE, DISC, width=150)
    return it


# ------------------------------------------------------------------ pliego B
KI = [  # receptor, Ki (nM) según N7 (ficha FDA, rev. 1/2025), grupo
    ('5-HT2C', 0.03, 'ad'), ('5-HT2A', 0.07, 'core'), ('5-HT7', 0.11, 'ad'), ('5-HT2B', 0.18, 'o'), ('5-HT6', 0.25, 'o'),
    ('α2B', 0.33, 'ad'), ('D3', 0.42, 'o'), ('H1', 1.0, 'fk'), ('D4', 1.1, 'o'), ('α1A', 1.2, 'fk'), ('α2A', 1.2, 'ad'),
    ('α2C', 1.2, 'ad'), ('D2', 1.3, 'core'), ('D1', 1.4, 'fk'), ('5-HT5A', 1.6, 'o'), ('5-HT1A', 2.5, 'ad'), ('5-HT1B', 2.7, 'ad'),
    ('H2', 6.2, 'o'), ('M1', 8128.0, 'o')]
GCOL = {'core': NAVY, 'ad': OCHRE, 'fk': TEAL, 'o': (0.72, 0.71, 0.68)}


def pki(k):
    return 9.0 - math.log10(k)


def asenareceptors(n, part):
    it = new_page('Asenapina: origen, receptorama y depresión', 'PARTE %s  ·  MONOGRAFÍA · ASENAPINA II' % part,
                  tag_ok('E · P309–P311, P316–P318, P321, P322, P324–P327, P1376 | F · N7 (fuente única de Ki), N10 | H · L03, L07–L11 | H · predicción por afinidad | I · Ki ≠ efecto'), n)
    subtitle(it, 'El receptorama reúne las dianas antidepresivas de los manuales y las de la revisión de 2012 (P322); en la clínica solo lo apoya un subgrupo de 9 pacientes (2020).')
    # ---- origen
    t0, t1 = 128.0, 336.0
    panel(it, 50, t0, 470, t1, 'Origen estructural', accent=PURPLE)
    bx = [(68, 'Mianserina', 'antidepresivo, punto de partida · P311'), (200, 'Org 5222', 'Oss, 1990 · P309, P310'),
          (332, 'Asenapina', 'FDA 2009 · EMA 2010')]
    for k, (x, a, b) in enumerate(bx):
        it.append(rect_top(x, t0 + 46, x + 120, t0 + 100, 8, fill=(0.95, 0.93, 0.97), stroke=PURPLE, lw=1.0))
        it.append(text(x + 10, t0 + 66, a, 'Roboto-Bold', 11.5, NAVY))
        para(it, x + 10, t0 + 82, b, 104, size=8.6, lead=10.4)
        if k < 2:
            it.append(line_top(x + 122, t0 + 73, x + 130, t0 + 73, stroke=PURPLE, lw=1.4))
    para(it, 68, t0 + 126, 'Organon la obtuvo modificando la estructura de la mianserina (P311). En 1990 se describió como compuesto tetracíclico con '
         'antagonismo D2, D1, serotoninérgico e histamínico y sin acción anticolinérgica (P309, P310). Los manuales no nombran la mianserina: la '
         'emparentan con la mirtazapina, y de ese parentesco deducen el potencial antidepresivo (L07, L08, L11).', 384, size=10.0, lead=13.8, color=INK)
    # ---- receptorama
    panel(it, 482, t0, 1141, 548, 'Receptorama · pKi según la ficha de la FDA (N7, 2025)', accent=NAVY)
    xl, xb0, xb1 = 500, 556, 940
    lo, hi = 5.0, 11.0
    top = t0 + 52
    pitch = 17.6
    for k, (r, ki, g) in enumerate(KI):
        yb = top + k * pitch
        v = pki(ki)
        it.append(text(xl, yb + 4, r, 'Roboto-Medium', 9.6, INK))
        L = (xb1 - xb0) * (v - lo) / (hi - lo)
        it.append(rect_top(xb0, yb - 5, xb0 + L, yb + 5, 2, fill=GCOL[g]))
        s = '%s · Ki %s nM' % (('%.2f' % v).replace('.', ','), (('{:,}'.format(int(ki)).replace(',', '.') if ki >= 1000 and ki == int(ki) else ('%g' % ki).replace('.', ','))))
        it.append(text(xb0 + L + 6, yb + 3.5, s, 'Roboto-Regular', 8.6, GRAY))
    base = top + len(KI) * pitch + 4
    for v in range(5, 12):
        x = xb0 + (xb1 - xb0) * (v - lo) / (hi - lo)
        it.append(line_top(x, base - 6, x, base, stroke=INK, lw=0.7))
        it.append(text(x - 3, base + 11, '%d' % v, 'Roboto-Regular', 8.6, GRAY))
    it.append(line_top(xb0, base - 3, xb1, base - 3, stroke=INK, lw=0.7))
    it.append(text(xb0, base + 24, 'pKi = −log10 Ki (M). Antagonista in vitro en todos los receptores listados, también en 5-HT1A (N7).',
                   'Roboto-Regular', 8.8, GRAY))
    lx, ly = 1010, top - 2
    for col, s in [(NAVY, 'Base antipsicótica'), (OCHRE, 'Hipótesis antidepresiva'), (OCHRE, 'de los manuales'),
                   (TEAL, 'Mejores predictores de'), (TEAL, 'Fountoulakis 2012'), (GCOL['o'], 'Otros')]:
        if s not in ('de los manuales', 'Fountoulakis 2012'):
            it.append(rect_top(lx, ly - 7, lx + 10, ly + 3, 2, fill=col))
        it.append(text(lx + 15, ly + 2, s, 'Roboto-Regular', 8.6, INK))
        ly += 14
    para(it, 1010, ly + 14, 'Los manuales apoyan la hipótesis en 5-HT2C, 5-HT7, α2 y 5-HT1A/1B (L08, L10, L11). En la revisión P322, los mejores '
         'predictores de eficacia en depresión bipolar fueron el antagonismo α1, D1 y H1, y ninguna diana resultó necesaria ni suficiente.',
         118, size=8.6, lead=11.2, color=INK)
    # ---- termómetro de discrepancia (5-HT1A)
    t2 = 348.0
    panel(it, 50, t2, 470, 548, 'Discrepancia de fuentes · 5-HT1A', accent=OCHRE)
    yy = para(it, 68, t2 + 52, 'Ghaemi la presenta como agonista parcial serotoninérgico, igual que la lurasidona, y de ahí deduce beneficio sobre los '
              'síntomas depresivos (L03, pág. 125, 2019). La ficha de la FDA la describe como antagonista in vitro en 5-HT1A (N7, 2025).', 384,
              size=10.0, lead=13.8, color=INK)
    yy = para(it, 68, yy + 8, 'En electrofisiología de rata se observó agonismo parcial (P324, 2009; P325, 2015), pero otro estudio en rata halló '
              'antagonismo in vivo y ningún efecto en la natación forzada (P326, 2017), y en membranas de cerebro humano el agonismo fue '
              'despreciable (P327, 2023).', 384, size=10.0, lead=13.8, color=INK)
    para(it, 68, yy + 8, 'Lectura (I): el dato preclínico es discordante y no sirve para predecir un efecto clínico; la opinión de 2019 '
         'coincide con su parte favorable.', 384, size=10.0, lead=13.8, color=GRAY)
    # ---- depresión: estado de la evidencia
    t3 = 560.0
    _tq = card_row(it, [
        dict(title='Depresión bipolar en monoterapia', pill='E', body=[
            'NCT01807741 (8 semanas frente a placebo) se interrumpió en 2017 sin resultados. De un ensayo de 8 semanas cortado por el promotor '
            'se publicó un subgrupo de 9 pacientes (P1376, 2020): MADRS −19,8 con asenapina (n 4) frente a −3,8 con placebo (n 5), d ≈ 1,8; '
            'efecto clínico muy grande, con muestra mínima y tratamiento previo mantenido (E5). CANMAT 2018: tercera línea, añadida (P91).']),
        dict(title='Síntomas depresivos dentro de la manía', pill='E', body=[
            'Dos análisis post hoc de los ensayos de manía mostraron menor MADRS con asenapina en mixtos (P316, 2011; P318, 2015). Son exploratorios '
            'y financiados por el fabricante; los propios autores advierten que no se extrapolan a la depresión no mixta (P318). En adición a litio o '
            'valproato, la MADRS no difirió del placebo (P317, 2012).']),
        dict(title='Prevención de la depresión', pill='E · I', body=[
            'En la retirada aleatorizada, el análisis post hoc de recurrencia depresiva da HR 0,35 (0,12–1,02) según el dosier (D11 · T4); los '
            'autores lo describen como significativo (P321, 2018). La profilaxis demostrada es sobre todo antimaníaca; la depresiva queda como '
            'dato secundario y de muestra enriquecida.'])],
        t3, X3, where='asenadep', bsize=10.3, lead=14.2)
    tq = _tq
    note(it, 50, tq + 12, 1141, 'Qué prevalece',
         ['Lectura (I): la banda separa tres planos. Para la manía y la prevención, los ensayos (P312, P313, P321) y la red P83 '
          'prevalecen sobre cualquier opinión. Para la depresión solo hay un subgrupo de 9 pacientes con efecto grande (P1376); la expectativa antidepresiva es una hipótesis mecanicista (H) que '
          'los manuales formulan desde 2008, que la 5.ª edición de Stahl retira en 2021 y que la Prescriber\'s Guide del mismo año conserva.'], kind='info', where='asenatime')
    return it


NEW45 = [asenatime, asenareceptors]


# ------------------------------------------------------------------ inserción en la v3.15.1 (numeración de la v3.11)
# Tras la lámina de manía aguda (v3.11, p. 93). El orden de las inserciones previas se conserva.
import pages44 as P44  # noqa: E402
INSERT = sorted(P44.INSERT + [(93, asenatime), (93, asenareceptors)], key=lambda t: t[0])
assert len(INSERT) == len(P44.INSERT) + len(NEW45)
