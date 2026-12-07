"""Atlas v4.0 · lote 13 · monografía de la quetiapina (tres láminas, patrón de la asenapina, del litio y de la lamotrigina).

QUETIAPINA I (quettime): carril de la evidencia, 1993–2026, por año de publicación.
QUETIAPINA II (quetguides): autorizaciones y guías; discurso fechado de manuales.
QUETIAPINA III (quetfile): ficha de fuente única (FDA, N19 y N20), receptorama de la misma ficha (Ki de quetiapina y
norquetiapina), las dos fichas frente a frente (FDA y AEMPS) y tres discrepancias.

Fuentes en refs58 (P353–P364, N17–N21) y claves ya existentes (P91, P336, P340, P352, N13, L13, L14). Datos verificados en
PubMed, en DailyMed, en Drugs@FDA, en CIMA y en NICE (sinopsis de IQWiG) el 1-dic-2026. Claves: E = ensayo, revisión u opinión
de experto fechada; F = ficha o documento regulatorio; G = guía; I = lectura del atlas. No prescriptivo.
"""
import math
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE
from pages54 import _tab
from pages57 import axis, lane

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ carriles
EVID = [
    (2004.4, 'Manía, añadida a litio o valproato, 191 aleatorizados, 3 semanas: YMRS −13,76 frente a −9,93; respuesta 54,3 '
             'frente a 32,6 %.', 'P353'),
    (2005.0, 'Manía en monoterapia, frente a litio y placebo, 302: YMRS −14,6 frente a −6,7 el día 21; respuesta 53,3 frente '
             'a 27,4 %; el litio, similar.', 'P354'),
    (2005.5, 'BOLDER I, depresión bipolar I y II, 542, 8 semanas: respuesta 58,2 y 57,6 % (600 y 300 mg) frente a 36,1 %; '
             'manía emergente 3,2 frente a 3,9 %.', 'P356'),
    (2005.8, 'Manía, frente a haloperidol y placebo, 302: YMRS −12,29 frente a −8,32; extrapiramidales 12,7 %, 59,6 % con '
             'haloperidol y 15,8 % con placebo.', 'P355'),
    (2006.9, 'BOLDER II, 509, 8 semanas: tamaño del efecto 0,61 con 300 mg y 0,54 con 600 mg; menos viraje que con placebo.', 'P357'),
    (2008.6, 'Ensayo 126, mantenimiento añadida a litio o valproato: episodios 18,5 frente a 49,0 %; HR 0,28 (manía 0,30, '
             'depresión 0,26). Muestra enriquecida.', 'P358'),
    (2009.3, 'Ensayo 127, Norteamérica, 628 aleatorizados de 1.953: 20,3 frente a 52,1 %; HR 0,32 (manía 0,30, depresión 0,33).', 'P359'),
    (2010.0, 'EMBOLDEN II, 740: MADRS −16,19 y −16,31 frente a −12,60; la paroxetina (−13,76) no separó del placebo (p = 0,313).', 'P360'),
    (2010.1, 'EMBOLDEN I: MADRS −15,4 y −16,1 frente a −11,8; con 600 mg superó también al litio (p = 0,013).', 'P336'),
    (2010.2, 'Forma prolongada, 300 mg, 270 pacientes, 8 semanas: MADRS −17,4 frente a −11,9.', 'P361'),
    (2011.9, 'Ensayo 144: de 2.438 en fase abierta, 1.226 aleatorizados; cualquier episodio, HR 0,29 (quetiapina) y 0,46 (litio); '
             'depresión, 0,30 y 0,59.', 'P362'),
    (2014.6, 'Depresión bipolar de 10 a 17 años, forma prolongada, 193: CDRS-R −29,6 frente a −27,3 (p = 0,25), negativo.', 'P363'),
    (2016.0, 'Bipolar CHOICE, 482 pacientes, 6 meses: litio y quetiapina sin diferencia; el litio se tolera mejor.', 'P340'),
    (2016.1, 'CEQUEL: añadir lamotrigina a la quetiapina da QIDS −1,73 a las 12 semanas (p = 0,066).', 'P352'),
]
REG = [
    (1997.7, 'FDA: Seroquel aprobado el 26 de septiembre, en la esquizofrenia.', 'N21'),
    (2000.3, 'España: Seroquel 100 mg autorizado el 12 de abril; la sección 9 de la ficha dice marzo.', 'N17'),
    (2004.0, 'FDA, S016–S017, 12-ene-2004: manía del TB-I, en monoterapia y añadida a litio o valproato.', 'N21'),
    (2006.8, 'FDA, S026, 20-oct-2006: depresión bipolar en monoterapia, TB-I y TB-II.', 'N21'),
    (2007.4, 'FDA: Seroquel XR, 17-may-2007, en la esquizofrenia.', 'N21'),
    (2008.1, 'España: Seroquel Prolong autorizado en febrero.', 'N18'),
    (2008.4, 'FDA, S037, 13-may-2008: mantenimiento del TB-I, solo añadida a litio o valproato.', 'N21'),
    (2008.8, 'FDA, XR S006–S008, 8-oct-2008: indicaciones bipolares de la forma prolongada.', 'N21'),
    (2009.9, 'FDA, 2-dic-2009: indicaciones pediátricas (S045–S046) y, en la forma XR, coadyuvante en la depresión mayor (S011).', 'N21'),
    (2014.7, 'NICE: en la manía, haloperidol, olanzapina, quetiapina o risperidona; en la depresión bipolar, olanzapina-fluoxetina '
             'o quetiapina sola.', 'N13'),
    (2018.2, 'CANMAT/ISBD: primera línea en la manía, en la depresión bipolar I y II y en el mantenimiento.', 'P91'),
    (2024.5, 'AEMPS, ficha de julio: manía moderada a grave, depresión del TB y prevención en respondedores; no en menores de 18.', 'N17'),
    (2025.3, 'FDA, 4/2025: revisión del aviso de hiperprolactinemia (5.15) en ambas fichas.', 'N19'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: dos ensayos de monoterapia en la manía hospitalaria; antes, solo casos y series retrospectivas '
             'de su uso añadido.', 'L13 · pág. 740'),
    (2007.3, 'Goodwin y Jamison: «robust antidepressant effects» en dos ensayos de 8 semanas, con las cifras de uno solo.', 'L13 · pág. 782'),
    (2007.6, 'Goodwin y Jamison: en su algoritmo, si no hay respuesta en la semana 4, añadir quetiapina; olanzapina-fluoxetina '
             'como alternativa.', 'L13 · pág. 752'),
    (2015.0, 'Fountoulakis: frente a haloperidol, la quetiapina no separó del placebo en los pacientes con síntomas psicóticos.', 'L14 · pág. 492'),
    (2015.3, 'Fountoulakis: BOLDER y EMBOLDEN II; la paroxetina no fue eficaz en ningún subgrupo.', 'L14 · págs. 536–537'),
    (2015.6, 'Fountoulakis: el ensayo 144 es el único publicado de monoterapia de mantenimiento.', 'L14 · pág. 563'),
    (2015.9, 'Fountoulakis: los ensayos 126 y 127, los primeros en prevenir ambos polos sea cual sea el episodio índice.', 'L14 · pág. 572'),
]


def quettime(n, part):
    it = new_page('Quetiapina: la evidencia, de la manía al ensayo 144', 'PARTE %s  ·  MONOGRAFÍA · QUETIAPINA I' % part,
                  tag_ok(f'E · P353–P363, P336, P340, P352, con año de publicación | I · un solo carril, sin guías ni opiniones | relación con pp. {pg_new("quetguides")}, {pg_new("quetfile")} y {pg_new("lamotime")}'), n)
    subtitle(it, 'Es el único fármaco del capítulo con ensayos positivos en los tres frentes: manía, depresión bipolar y mantenimiento. '
                 'El mantenimiento en monoterapia descansa en un solo ensayo enriquecido.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos, por año de publicación. Cifras tal como las da cada artículo.', RED, EVID,
         width=196, size=9.2, lead=11.2)
    return it


def quetguides(n, part):
    it = new_page('Quetiapina: autorizaciones, guías y discurso (1997–2025)', 'PARTE %s  ·  MONOGRAFÍA · QUETIAPINA II' % part,
                  tag_ok(f'F · N17–N21 | G · N13, P91 | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("quettime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'La FDA añadió una indicación cada pocos años, de 2004 a 2009; la AEMPS autoriza hoy algo más amplio en el '
                 'mantenimiento y algo más estrecho en la edad.')
    axis(it, 140)
    lane(it, 158, 470, 'Autorizaciones y guías', 'FDA, AEMPS, NICE y CANMAT.', TEAL, REG, width=168, size=9.0, lead=10.9)
    lane(it, 476, 790, 'Discurso de manuales', 'Opinión de experto fechada (H).', OCHRE, DISC, width=176)
    return it


# ------------------------------------------------------------------ lámina III
KI = [  # receptor, quetiapina, norquetiapina (nM, ficha FDA 12.2)
    ('H1', 4.4, 1.1),
    ('α1b', 14.6, 46.4),
    ('5-HT2A', 38, 2.9),
    ('D1', 428, 99.8),
    ('D2', 626, 489),
    ('α2', 617, 1.290),
    ('5-HT1A', 1.040, 191),
    ('M1', 1.086, 38.3),
]


def quetfile(n, part):
    it = new_page('Quetiapina: la ficha, el receptorama y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · QUETIAPINA III' % part,
                  tag_ok('F · N19, N20 (fuente única de la ficha y del receptorama), N17, N18 | E · P336, P356–P363, P364, L13, L14 | I · una afinidad no es un efecto'), n)
    subtitle(it, 'Las dos fichas difieren en la dosis antidepresiva, en el mantenimiento sin estabilizador, en la edad y en el '
                 'mecanismo que atribuyen al efecto antidepresivo.')
    # ---- ficha FDA
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N19, N20; 4/2025)', accent=NAVY)
    rows = [
        ('Indicación', 'Manía del TB-I, sola o añadida; depresión bipolar en monoterapia; mantenimiento del TB-I solo añadido a '
                       'litio o valproato. La XR, además, coadyuvante en la depresión mayor.'),
        ('Recuadro', 'Mortalidad en la psicosis de la demencia; pensamientos y conductas suicidas. No aprobada antes de los 10 años.'),
        ('Dosis', 'Manía y mantenimiento, 400–800 mg/día; depresión bipolar, 300 mg al acostarse, que es también el máximo.'),
        ('Pediatría', 'Manía de 10 a 17 años, 400–600 mg/día. En la depresión bipolar menor de 18 años, eficacia no establecida.'),
        ('Metabolismo', 'Mantenimiento: glucemia ≥ 126 mg/dL en el 10,7 % frente al 4,6 %. Depresión: peso ≥ 7 % en el 8 frente al 2 %.'),
        ('Interacción', 'CYP3A4: un sexto de la dosis con inhibidores potentes; hasta 5 veces con inductores.'),
        ('Mecanismo', 'Desconocido; podría mediarlo el antagonismo D2 y 5-HT2 (12.1). Semivida de unas 6 horas.'),
    ]
    _tab(it, 68, t0 + 52, [76, 398], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.6,
         where='quetfile-ficha', ymax=t1 - 8)
    # ---- receptorama, escala logarítmica de Ki
    panel(it, 571, t0, 1141, t1, 'Receptorama · Ki de la ficha FDA (nM, escala logarítmica)', accent=PURPLE)
    xl, xb0, xb1 = 589, 680, 1060
    lo, hi = 1.0, 2000.0

    def X(v):
        return xb0 + (xb1 - xb0) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    top = t0 + 56
    it.append(text(xb0, top - 12, '← más afinidad', 'Roboto-Regular', 8.4, GRAY))
    dot(it, 880, top - 15, 3.4, PURPLE)
    it.append(text(887, top - 12, 'quetiapina', 'Roboto-Regular', 8.4, INK))
    dot(it, 960, top - 15, 3.4, OCHRE)
    it.append(text(967, top - 12, 'norquetiapina', 'Roboto-Regular', 8.4, INK))
    pitch = 19.0
    for k, (lab, q, nq) in enumerate(KI):
        yb = top + 6 + k * pitch
        it.append(text(xl, yb + 4, lab, 'Roboto-Medium', 9.2, INK))
        it.append(line_top(xb0, yb, xb1, yb, stroke=(0.9, 0.89, 0.86), lw=0.6))
        it.append(line_top(X(q), yb, X(nq), yb, stroke=GRAY, lw=0.9))
        dot(it, X(q), yb, 3.6, PURPLE)
        dot(it, X(nq), yb, 3.6, OCHRE)
        s = '%s / %s' % (('%g' % q).replace('.', ','), ('%g' % nq).replace('.', ','))
        it.append(text(1128 - sw(s, 'Roboto-Regular', 8.4), yb + 3.5, s, 'Roboto-Regular', 8.4, GRAY))
    base = top + 6 + len(KI) * pitch - 4
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v, s in ((1, '1'), (10, '10'), (100, '100'), (1000, '1000')):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    para(it, 589, base + 26, 'La ficha FDA no recoge el transportador de noradrenalina. Fuera de ella, la norquetiapina lo inhibe '
         'con Ki de 12 nM, unas 100 veces más que la quetiapina (P364, 2008, preclínico).', 530, size=9.0, lead=11.8, color=INK)
    # ---- fichas frente a frente
    t2 = 416.0
    panel(it, 50, t2, 1141, 616, 'Las dos fichas frente a frente', accent=TEAL)
    rows2 = [
        ['Depresión bipolar', '300 mg/día, que es también el máximo.',
         '300 mg; 600 mg no añadió beneficio, aunque «algunos pacientes» pueden beneficiarse.', 'Mismo dato, techo distinto.'],
        ['Mantenimiento', 'Solo añadida a litio o valproato; la monoterapia «no se ha evaluado sistemáticamente».',
         'Prevención de recurrencias en quien respondió a la quetiapina; describe el ensayo 144 (22,5 frente a 51,5 %).',
         'La FDA no incorpora el ensayo de 2011 (P362).'],
        ['Menores de 18', 'Manía de 10 a 17 años y esquizofrenia de 13 a 17, autorizadas en 2009.',
         'No debe usarse por falta de datos, aunque resume el mismo ensayo de manía (n = 284).', 'Mismos datos, decisión opuesta.'],
        ['Efecto antidepresivo', 'Mecanismo desconocido; solo D2 y 5-HT2.',
         'La inhibición del NET y el agonismo parcial 5-HT1A de la norquetiapina «puede contribuir».',
         'La ficha FDA da Ki 5-HT1A de 191 nM (P364: 10–100).'],
    ]
    _tab(it, 68, t2 + 50, [126, 276, 380, 268], ['Aspecto', 'FDA · N19, N20', 'AEMPS · N17, N18, 2024', 'Lectura (I)'], rows2,
         size=9.1, lead=11.3, pad=3.9, where='quetfile-fichas', ymax=608)
    # ---- discrepancias
    t3 = 628.0
    tq = card_row(it, [
        dict(title='Depresión bipolar aguda', pill='E · F', body=[
            'Cinco ensayos de adultos separaron del placebo (P356, P357, P336, P360, P361) y la paroxetina no (P360). En menores de 18, '
            'la forma prolongada fracasó (P363). Ninguno tuvo como comparador a la lamotrigina ni a la olanzapina-fluoxetina.']),
        dict(title='Mantenimiento sin estabilizador', pill='E · F · G', body=[
            'El ensayo 144 aleatorizó solo a quienes se habían estabilizado con quetiapina y pasó al resto a litio o placebo (P362). '
            'Ese diseño impide leerlo como comparación neutral con el litio. La AEMPS lo recoge; la FDA, no.']),
        dict(title='Errores de fuente', pill='I', body=[
            'Goodwin y Jamison hablan de dos ensayos con 506 pacientes y dan las cifras de BOLDER I, que aleatorizó 542 (L13, pág. 782; '
            'P356). Fountoulakis da −16,9, −16 y −11,9 para EMBOLDEN II; el artículo, −16,19, −16,31, −13,76 y −12,60 (L14, pág. 537).'])],
        t3, X3, where='quetfile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('quetfile: tarjetas hasta %.0f' % tq)
    return it


NEW58 = [quettime, quetguides, quetfile]
PLACE = [
    ('14', 'lamofile', quettime),
    ('14', 'quettime', quetguides),
    ('14', 'quetguides', quetfile),
]
