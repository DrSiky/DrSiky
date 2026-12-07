"""Atlas v4.0 · lote 15 · monografía de la ziprasidona (tres láminas, patrón de la asenapina, del litio, de la lamotrigina, de
la quetiapina y de la oxcarbazepina).

ZIPRASIDONA I (ziptime): carril de la evidencia, 1993–2026 (escala de pages57), por año de publicación.
ZIPRASIDONA II (zipguides): autorizaciones y guías; discurso fechado de manuales.
ZIPRASIDONA III (zipfile): ficha de fuente única (FDA, N25), receptorama de la misma ficha (Ki), las dos fichas frente a frente
(FDA y AEMPS) y tres discrepancias.

Fuentes en refs60 (P378–P389, N24–N26) y claves ya existentes (P83, P91, P252–P254, P323, N13, L13, L14). Datos verificados en
PubMed (incluido el texto completo de P91 en PMC), en DailyMed, en Drugs@FDA y en CIMA el 1-dic-2026. Claves: E = ensayo,
revisión u opinión de experto fechada; F = ficha o documento regulatorio; G = guía; I = lectura del atlas. No prescriptivo.
"""
import math
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED
from pages54 import _tab
from pages57 import axis, lane

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ carriles
EVID = [
    (2003.3, 'Manía, 210 aleatorizados 2:1, 3 semanas, 80–160 mg/día: separa del placebo en la escala de manía del SADS-C '
             'desde el día 2.', 'P378'),
    (2005.5, 'Réplica de 21 días, 137 frente a 65: escala de manía −11,1 frente a −5,6; abandono por efectos adversos 5,8 '
             'frente a 1,5 %.', 'P379'),
    (2009.4, 'Extensión abierta de 52 semanas de la réplica, 62 pacientes: respondedores, el 86 %, sin grupo control.', 'P380'),
    (2010.1, 'Mantenimiento añadida a litio o valproato, 6 meses, 127 frente a 113: necesidad de intervención 19,7 frente a '
             '32,4 % (p = 0,0104).', 'P382'),
    (2010.3, 'Manía, 12 semanas, 438, con haloperidol de referencia: respuesta en la semana 3 del 36,9, 54,7 y 20,5 % '
             '(ziprasidona, haloperidol, placebo).', 'P381'),
    (2011.1, 'ZODIAC, esquizofrenia, 18.154 aleatorizados en abierto: mortalidad no suicida 0,91 frente a 0,90 % con '
             'olanzapina; RR 1,02 (0,76–1,39).', 'P384'),
    (2011.3, 'El ensayo de 12 semanas por países: más respuesta al placebo en Estados Unidos que en Rusia y la India.', 'P383'),
    (2011.6, 'Metaanálisis en red de la manía: DME −0,20 (−0,37 a −0,03), la última de los fármacos eficaces.', 'P83'),
    (2011.8, 'Depresión bipolar I, añadida, 298: MADRS −13,2 frente a −12,9 (p = 0,792), negativo.', 'P252'),
    (2012.1, 'Mantenimiento: síndrome metabólico basal en el 23 % de 584; peso y metabolismo como con placebo.', 'P385'),
    (2012.4, 'Dos ensayos de 6 semanas en depresión bipolar I, en monoterapia: ambos negativos.', 'P253'),
    (2012.6, 'Depresión con rasgos mixtos (TB-II y depresión mayor), 73 pacientes: positivo (p = 0,0038).', 'P254'),
    (2012.9, 'Manía añadida a litio o divalproato, 680, 3 semanas: YMRS −10,2 y −11,0 frente a −9,5, negativo.', 'P386'),
    (2013.4, 'Nueve ensayos agrupados: en la manía, acatisia y extrapiramidales con NNTH de 12, somnolencia de 7; peso sin '
             'diferencia.', 'P387'),
    (2013.8, 'Manía de 10 a 17 años, 237, 4 semanas: YMRS −13,83 frente a −8,61 (p = 0,0005); sedación, 32,9 %.', 'P388'),
    (2022.3, 'Réplica juvenil con criterios DSM-5, 171: diferencia −4,23 (p = 0,005); tamaño del efecto 0,58.', 'P389'),
]
REG = [
    (2001.1, 'FDA: Geodon aprobado en 2001, en la esquizofrenia.', 'N25'),
    (2002.5, 'España: Zeldox autorizado los días 19 y 24 de junio.', 'N24'),
    (2007.4, 'FDA, revisión del S-021: no había datos sistemáticos de la manía más allá de 3 semanas.', 'N26'),
    (2009.9, 'FDA, S-034, 20-nov-2009: mantenimiento del TB-I, solo añadida a litio o valproato.', 'N26'),
    (2010.6, 'AEMPS: renovación de la autorización el 1 de agosto.', 'N24'),
    (2013.1, 'CANMAT/ISBD 2013, según Fountoulakis: primera línea en la manía; no recomendada en la depresión; mantenimiento '
             'añadido, primera línea.', 'P323 · L14'),
    (2014.5, 'FDA, S-053: se añade el DRESS a la ficha.', 'N26'),
    (2014.8, 'NICE: no la valora porque no se comercializa en el Reino Unido.', 'N13 · L14'),
    (2018.2, 'CANMAT/ISBD 2018: manía, segunda línea pese al nivel 1, por seguridad; depresión bipolar I, no recomendada '
             '(nivel 1 negativo); mantenimiento añadido, segunda línea.', 'P91'),
    (2022.8, 'AEMPS, texto de octubre: manía o mixtos moderados en adultos y de 10 a 17 años; «no se ha establecido la '
             'prevención».', 'N24'),
    (2025.0, 'FDA, 1/2025: síndrome serotoninérgico y contraindicación con IMAO, linezolid y azul de metileno intravenoso.', 'N25'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: aprobada como antimaníaco por la FDA, no por la agencia europea; el inicio «más rápido» es '
             'un artefacto de valorar el día 1 o 2.', 'L13 · pág. 727'),
    (2007.2, 'Goodwin y Jamison: somnolencia 37 frente a 13 % y mareo 22 frente a 10 % en el primer ensayo.', 'L13 · págs. 740–741'),
    (2007.4, 'Goodwin y Jamison: QTc de significado clínico «cuestionable»; el menor riesgo metabólico del grupo.',
     'L13 · págs. 807, 813'),
    (2007.6, 'Goodwin y Jamison: desaconsejan empezar con dosis bajas, porque a esas dosis activa.', 'L13 · pág. 845'),
    (2007.8, 'Goodwin y Jamison: en jóvenes, solo revisiones de historias; un ECA de 10 a 17 años en curso.', 'L13 · pág. 918'),
    (2015.0, 'Fountoulakis: manía en monoterapia, grado A; depresión, negativo; mantenimiento añadido, sí.', 'L14 · págs. 471–477'),
    (2015.3, 'Fountoulakis: en el primer ensayo, escala de manía −12,4 frente a −7,8 y respuesta 50 frente a 35 %; NNT de '
             'unos 6.', 'L14 · págs. 496–497'),
    (2015.6, 'Fountoulakis: en la depresión con estabilizador «no es apropiado» añadirla.', 'L14 · págs. 549, 551'),
    (2015.9, 'Fountoulakis: somnolencia, acatisia, extrapiramidales y QTc; sin síndrome metabólico.', 'L14 · pág. 589'),
]


def ziptime(n, part):
    it = new_page('Ziprasidona: la evidencia, de la manía a la réplica juvenil', 'PARTE %s  ·  MONOGRAFÍA · ZIPRASIDONA I' % part,
                  tag_ok(f'E · P378–P389, P83, P252–P254, con año de publicación | I · un solo carril | relación con pp. {pg_new("zipguides")}, {pg_new("zipfile")} y {pg_new("oxctime")}'), n)
    subtitle(it, 'Antimaníaca en monoterapia, en adultos y en jóvenes; negativa en la depresión bipolar, salvo un ensayo pequeño '
                 'de depresión mixta, y negativa añadida en la manía.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos y revisiones, por año de publicación. Cifras tal como las da cada artículo.', RED,
         EVID, width=196, size=9.1, lead=11.0)
    return it


def zipguides(n, part):
    it = new_page('Ziprasidona: autorizaciones, guías y discurso (2001–2025)', 'PARTE %s  ·  MONOGRAFÍA · ZIPRASIDONA II' % part,
                  tag_ok(f'F · N24–N26 | G · P91, P323, N13 | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("ziptime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'La FDA la autorizó en la manía y en el mantenimiento añadido; la AEMPS, en la manía de adultos y jóvenes. Las '
                 'guías la relegan por su seguridad, no por su eficacia.')
    axis(it, 140)
    lane(it, 158, 420, 'Autorizaciones y guías', 'FDA, AEMPS, CANMAT y NICE.', TEAL, REG, width=196, size=9.0, lead=10.9)
    lane(it, 426, 790, 'Discurso de manuales', 'Opinión de experto fechada (H).', OCHRE, DISC, width=186)
    return it


# ------------------------------------------------------------------ lámina III
KI = [  # receptor, Ki en nM (ficha FDA, 12.1)
    ('5-HT2A', 0.4), ('5-HT2C', 1.3), ('5-HT1D', 2), ('5-HT1A', 3.4), ('D2', 4.8), ('D3', 7.2), ('α1', 10), ('H1', 47),
]


def zipfile(n, part):
    it = new_page('Ziprasidona: la ficha, el receptorama y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · ZIPRASIDONA III' % part,
                  tag_ok('F · N25 (fuente única de la ficha y del receptorama), N24 | E · P378–P389, P83, P91, L13, L14 | I · una afinidad no es un efecto'), n)
    subtitle(it, 'Las dos fichas difieren en la edad, en el mantenimiento y en la interacción serotoninérgica; coinciden en el QT, '
                 'que es la razón de que las guías la releguen.')
    # ---- ficha FDA
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N25; 1/2025)', accent=NAVY)
    rows = [
        ('Indicación', 'Manía o episodio mixto agudo en monoterapia; mantenimiento solo añadido a litio o valproato. Por el QT, '
                       'en muchos casos deben probarse antes otros fármacos.'),
        ('Dosis', 'Manía: 40 mg cada 12 h con comida; de 60 a 80 mg cada 12 h desde el día 2.'),
        ('Contraindicación', 'QT largo, infarto reciente, insuficiencia cardiaca descompensada, otros fármacos que alargan el QT '
                             'y, desde 2025, IMAO.'),
        ('QTc', 'Unos 10 ms más que el placebo con 160 mg/día; de 9 a 14 ms más que otros antipsicóticos. QTc > 500 ms: '
                '2 de 2.988 frente a 1 de 440.'),
        ('Efectos (TB)', 'Somnolencia 31 frente a 12 %; extrapiramidales 31 frente a 12 %; acatisia 10 frente a 5 %; abandono '
                         '6,5 frente a 3,7 %.'),
        ('Peso', 'Aumento ≥ 7 %: 4,4 % (60–80 mg cada 12 h), 2,4 % (20–40 mg) y 1,8 % con placebo.'),
        ('Cinética', 'Semivida de unas 7 h. El ketoconazol sube el AUC un 35–40 %; la carbamazepina lo baja un 35 %.'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.4,
         where='zipfile-ficha', ymax=t1 - 8)
    # ---- receptorama, escala logarítmica de Ki
    panel(it, 571, t0, 1141, t1, 'Receptorama · Ki de la ficha FDA (nM, escala logarítmica)', accent=PURPLE)
    xl, xb0, xb1 = 589, 680, 1060
    lo, hi = 0.1, 100.0

    def X(v):
        return xb0 + (xb1 - xb0) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    top = t0 + 56
    it.append(text(xb0, top - 12, '← más afinidad', 'Roboto-Regular', 8.4, GRAY))
    dot(it, 960, top - 15, 3.4, PURPLE)
    it.append(text(967, top - 12, 'ziprasidona', 'Roboto-Regular', 8.4, INK))
    pitch = 19.0
    for k, (lab, v) in enumerate(KI):
        yb = top + 6 + k * pitch
        it.append(text(xl, yb + 4, lab, 'Roboto-Medium', 9.2, INK))
        it.append(line_top(xb0, yb, xb1, yb, stroke=(0.9, 0.89, 0.86), lw=0.6))
        it.append(line_top(xb0, yb, X(v), yb, stroke=GRAY, lw=0.9))
        dot(it, X(v), yb, 3.6, PURPLE)
        s = ('%g' % v).replace('.', ',')
        it.append(text(1128 - sw(s, 'Roboto-Regular', 8.4), yb + 3.5, s, 'Roboto-Regular', 8.4, GRAY))
    base = top + 6 + len(KI) * pitch - 4
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v, s in ((0.1, '0,1'), (1, '1'), (10, '10'), (100, '100')):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    para(it, 589, base + 26, 'La afinidad 5-HT2A es unas 12 veces la D2. La ficha española añade la PET: con 40 mg, ocupación '
         'de más del 80 % de 5-HT2A y más del 50 % de D2, agonismo 5-HT1A e inhibición de la recaptación de serotonina y '
         'noradrenalina (N24).', 530, size=9.0, lead=11.8, color=INK)
    # ---- fichas frente a frente
    t2 = 416.0
    panel(it, 50, t2, 1141, 616, 'Las dos fichas frente a frente', accent=TEAL)
    rows2 = [
        ['Manía, 10–17 años', 'Eficacia no establecida; el ensayo de 4 semanas se juzga insuficiente.',
         'Autorizada, con dos ensayos positivos (237 y 171 pacientes).', 'La AEMPS incorpora la réplica de 2022 (P389).'],
        ['Mantenimiento', 'Añadida a litio o valproato desde 2009, por el ensayo de 6 meses (P382).',
         '«No se ha establecido la prevención»; dice que no hay ensayos a largo plazo en adultos.', 'Mismo ensayo, decisión opuesta.'],
        ['Serotonina', 'Síndrome serotoninérgico (5.4) y contraindicación con IMAO desde 1/2025.',
         'Solo «casos aislados», en interacciones (4.5).', 'El texto español es de 2022.'],
        ['QTc y cinética', 'QTc > 500 ms en el 0,06 %; semivida de 7 h; Vd 1,5 L/kg.',
         'QTc > 500 ms en el 0,1 % (3 de 3.266); semivida de 6,6 h; Vd 1,1 L/kg.', 'Bases de datos distintas.'],
    ]
    _tab(it, 68, t2 + 50, [126, 312, 344, 268], ['Aspecto', 'FDA · N25, 1/2025', 'AEMPS · N24, 10/2022', 'Lectura (I)'], rows2,
         size=9.1, lead=11.3, pad=3.9, where='zipfile-fichas', ymax=608)
    # ---- discrepancias
    t3 = 628.0
    tq = card_row(it, [
        dict(title='Manía: eficaz y relegada', pill='E · G', body=[
            'Dos ensayos con placebo positivos (P378, P379), pero en el de 12 semanas el haloperidol la superó (P381) y en la red '
            'de 2011 es la última de los eficaces (P83). Añadida a litio o divalproato fracasó (P386). CANMAT la baja a segunda '
            'línea por seguridad (P91).']),
        dict(title='Depresión y prevención', pill='E · F', body=[
            'Tres ensayos negativos en la depresión bipolar I (P252, P253) frente a uno pequeño positivo en la depresión mixta '
            '(P254). La prevención se apoya en un solo ensayo enriquecido: 584 estabilizados en abierto con ziprasidona, 240 '
            'aleatorizados (P382, P385).']),
        dict(title='Errores de fuente', pill='I', body=[
            'Goodwin y Jamison citan la YMRS; el primer ensayo usó la escala de manía del SADS-C (L13, pág. 741; P378). '
            'Fountoulakis invierte las respuestas del ensayo de 12 semanas (pág. 497; bien en las págs. 487 y 513) y llama '
            '«no publicados» a los de Lombardo (pág. 539; P253).'])],
        t3, X3, where='zipfile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('zipfile: tarjetas hasta %.0f' % tq)
    return it


NEW60 = [ziptime, zipguides, zipfile]
PLACE = [
    ('14', 'oxcfile', ziptime),
    ('14', 'ziptime', zipguides),
    ('14', 'zipguides', zipfile),
]
