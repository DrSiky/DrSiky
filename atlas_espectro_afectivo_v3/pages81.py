"""Atlas v4.0 · lote 59 · monografía de la lurasidona, patrón de pages79.

LURASIDONA I (luratime): dos carriles, 2010–2026: la depresión bipolar aguda del adulto y el largo plazo, las poblaciones
especiales y la depresión unipolar mixta.
LURASIDONA II (luraguides): autorizaciones y guías; síntesis y metaanálisis fechados.
LURASIDONA III (lurafile): ficha de fuente única (FDA, Latuda, N59), la diferencia frente a placebo por ensayo, Latuda a uno y
otro lado del Atlántico y tres discrepancias.

Fuentes en refs82 (P791–P803, N69) y claves ya existentes (P251, P648, P692, P726, P275, P85, P84, P161, P328, P587, P91,
P142, N59, D06). Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento regulatorio; G = guía;
I = lectura del atlas. No prescriptivo.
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


# ------------------------------------------------------------------ escala 2010–2026
Y0, GRID = 2009.5, tuple(range(2010, 2027))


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
        it.append(text(66, top + 16, '2010–2026', 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def lane(*a, **k):
    return _ranged(P57.lane, *a, **k)


# ------------------------------------------------------------------ carriles
AGUDA = [
    (2014.0, 'PREVAIL 2, monoterapia, 505: MADRS −15,4 con 20–60 y con 80–120 mg frente a −10,7 (TE 0,51 en ambos); '
             'abandonos por efectos adversos del 6–7 % en los tres grupos.', 'P251'),
    (2014.1, 'Añadida a litio o valproato, 348: MADRS −17,1 frente a −13,5 (TE 0,34).', 'P648'),
    (2015.3, 'Post hoc de PREVAIL 2: el 56 % tenía YMRS ≥ 4; en ellos, −15,7 frente a −10,9 (TE 0,48).', 'P792'),
    (2015.8, 'Post hoc de recuperación: remisión de síntomas y función del 33,3 frente al 21,0 % (NNT 9).', 'P793'),
    (2016.4, 'Segundo ensayo añadido, 356: −11,8 frente a −10,4 en la semana 6 (p = 0,176); separa solo en las semanas 2–5.',
     'P791'),
    (2016.8, '≥ 55 años, post hoc: en monoterapia, −14,8 frente a −7,1 (TE 0,83); añadida, −13,9 frente a −11,1, sin '
             'diferencia.', 'P794'),
    (2018.0, 'Red del fabricante, 14 ECA y 6221 pacientes: MADRS −4,70 frente a placebo; mejor que aripiprazol y ziprasidona, '
             'igual que olanzapina y quetiapina.', 'P726'),
    (2020.2, 'Siete estudios de adición juntos: MADRS −4,31 frente a placebo; respuesta RR 1,73.', 'P275'),
    (2020.9, 'Kato, Asia, 525: 20–60 mg, −13,6 frente a −10,6 (TE 0,33; p = 0,007); 80–120 mg, −12,6 (p = 0,057).', 'P798'),
    (2021.4, 'Red financiada por el fabricante: NNT 5 frente a placebo (quetiapina, 6); peso +0,34 kg, con un IC que incluye '
             'el cero.', 'P85'),
    (2023.7, 'Ciclación rápida, 85 de 1.024: TE 0,04 y 0,02, frente a 0,47 y 0,41 sin ciclación rápida.', 'P801'),
    (2024.9, 'Dosis-respuesta, 5 ECA y 2.032 pacientes: el óptimo está en 40–60 mg (DME −0,60 a 50 mg).', 'P803'),
    (2026.3, 'Transdiagnóstico, 14 ECA y 5.239 participantes: −0,26 [−0,37 a −0,15]; sesgo y heterogeneidad altos.', 'P161'),
]
LARGO = [
    (2012.7, 'De Hert, en esquizofrenia y TB: no aumenta de forma significativa el riesgo de ganar un 7 % de peso (RR 1,42); '
             '+0,49 kg a corto plazo.', 'P587'),
    (2015.2, 'Fountoulakis, Gazouli, Kelsoe y Akiskal revisan si el perfil farmacodinámico explica el efecto antidepresivo en '
             'el TB.', 'P328'),
    (2015.9, 'Depresión mayor con rasgos mixtos, 209: MADRS −20,5 frente a −13,0 (TE 0,80). Es depresión unipolar.', 'P692'),
    (2017.7, 'Mantenimiento añadido a litio o valproato, 496, 28 semanas: HR 0,71, sin significación; tras un episodio índice '
             'depresivo, HR 0,57 (p = 0,039).', 'P796'),
    (2017.95, 'De 10 a 17 años, 347, 6 semanas: CDRS-R −21,0 frente a −15,3 (TE 0,45).', 'P795'),
    (2018.1, '≥ 55 años, fase abierta de 6 meses, 141: peso −1,0 kg en monoterapia y −0,4 kg añadida.', 'P797'),
    (2021.1, 'Japón, extensión abierta de 28 semanas: completa el 73,3 % (303 de 413); la acatisia, el efecto adverso más '
             'frecuente.', 'P799'),
    (2021.6, 'Pediatría, 2 años, 306: completa el 54,9 %; peso +6,75 kg, frente a +6,67 kg esperados por edad y sexo.', 'P800'),
    (2023.9, 'Síndrome metabólico nuevo: 13,9 frente a 15,3 % en monoterapia a 6 semanas; 26,2 frente a 30,8 % tras 28 semanas '
             'de mantenimiento.', 'P802'),
]


def luratime(n, part):
    it = new_page('Lurasidona: la evidencia, de 2010 a 2026', 'PARTE %s  ·  MONOGRAFÍA · LURASIDONA I' % part,
                  tag_ok(f'E · P251, P648, P791–P803, P692, P726, P275, P85, P161, P587, P328 | I · dos carriles | relación con pp. {pg_new("luraguides")}, {pg_new("lurafile")} y {pg_new("metab4")}'), n)
    subtitle(it, 'Casi todo el expediente lo diseñó y financió el fabricante. La depresión bipolar aguda tiene tres ensayos '
                 'positivos y uno negativo; la prevención, un ensayo que no alcanzó su objetivo principal.')
    axis(it, 140)
    a = sorted(AGUDA, key=lambda e: e[0])
    acol = [222] * 4 + [440] * 3 + [660] * 3 + [890] * 3
    a = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(acol, a)]
    lane(it, 158, 432, 'Depresión aguda', 'Ensayos, análisis post hoc y metaanálisis en adultos, por año.', TEAL, a, width=210,
         size=9.8, lead=12.0)
    b = sorted(LARGO, key=lambda e: e[0])
    bcol = [222] * 3 + [440] * 3 + [660] * 2 + [890]
    b = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(bcol, b)]
    lane(it, 438, 652, 'Largo plazo y otras poblaciones', 'Mantenimiento, pediatría, mayores, metabolismo y depresión mixta.',
         PURPLE, b, width=210, size=10.0, lead=12.4)
    tq = card_row(it, [
        dict(title='2013–2014: dos ensayos, una indicación', pill='E · F', body=[
            'La FDA autorizó la depresión TB I con PREVAIL 2 (P251) y un ensayo añadido (P648), ambos de 6 semanas, con '
            'efectos de 0,51 y 0,34 y cambios mínimos de peso y metabolismo (N69).']),
        dict(title='2015–2021: los matices', pill='E · I', body=[
            'Llegaron un segundo ensayo añadido negativo (P791), un mantenimiento que no alcanzó su objetivo (P796), el '
            'tramo alto sin significación en Kato (P798) y post hoc favorables en mixtos y mayores (P792, P794).']),
        dict(title='2023–2026: dosis y subgrupos', pill='E · I', body=[
            'En la ciclación rápida la ventaja desaparece (P801); el óptimo está en 40–60 mg (P803); el efecto '
            'transdiagnóstico es modesto (P161). El peso a 2 años en pediatría es el esperado por la edad (P800).'])],
        664, X3, where='luratime', bsize=9.8, lead=13.0)
    if tq > 790:
        L.WARN.append('luratime: tarjetas hasta %.0f' % tq)
    return it


REG = [
    (2010.82, 'FDA, 28-oct-2010: Latuda, aprobada en la esquizofrenia del adulto.', 'N69'),
    (2013.49, 'FDA, 28-jun-2013: depresión del TB I del adulto, sola o añadida a litio o valproato; la ficha dice que la '
              'eficacia en la manía no está establecida.', 'N69 · N59'),
    (2013.6, 'Requisitos pediátricos de 2013: un ensayo controlado y otro abierto de 10 a 17 años; exención por debajo de los 10.',
     'N69'),
    (2014.5, 'NICE CG185: no incluye la lurasidona; quetiapina sola u OFC entre las opciones iniciales.', 'D06'),
    (2018.17, 'FDA, S-029 (fecha objetivo, 5-mar-2018): de 10 a 17 años; CDRS-R −5,7 frente a placebo (IC 95 % −8,4 a −3,0).',
     'N69 · P795'),
    (2018.3, 'CANMAT/ISBD 2018: primera línea en la depresión TB I, sola o añadida.', 'P91 · D06'),
    (2021.8, 'CANMAT/ISBD 2021: segunda línea en la depresión con rasgos mixtos.', 'P142 · D06'),
    (2023.3, 'CANMAT/ISBD 2023: segunda línea en el mantenimiento junto con litio o divalproato; no figura en la lista del TB II.',
     'D06'),
    (2023.5, 'VA/DoD 2023: monoterapia si no se elige quetiapina (débil a favor); añadida a litio o valproato para prevenir '
             'la recurrencia depresiva.', 'D06'),
    (2025.6, 'IPS 2025, publicada en 2026: primera línea en la depresión bipolar aguda.', 'D06'),
    (2026.3, 'KMAP-BP 2026, consenso de expertos: primera línea en la depresión bipolar aguda.', 'D06'),
    (2026.6, 'AEMPS: Latuda, autorizado en la esquizofrenia desde los 13 años; en el TB, uso fuera de ficha.', 'D06'),
]
SYN = [
    (2013.5, 'Revisión FDA de 2013: sin estudios en el TB más allá de la depresión, la ficha diría que la eficacia en el TB '
             'no está establecida y se exigirían esos estudios.', 'N69'),
    (2018.0, 'Ostacher, red del fabricante: supera a aripiprazol (−3,62) y ziprasidona (−3,38); menos peso que olanzapina '
             '(−2,54 kg) y quetiapina.', 'P726'),
    (2020.2, 'Wang: la adición mejora la MADRS (−4,31) y la remisión (RR 1,57); sin diferencia en glucosa.', 'P275'),
    (2021.4, 'Kadakia: la red la financió el fabricante de la lurasidona.', 'P85'),
    (2023.6, 'Yıldız, red de depresión bipolar aguda: la lurasidona, entre los fármacos con beneficio frente a placebo.',
     'P84 · D06'),
    (2024.9, 'Lin: los efectos adversos crecen con la dosis (RR 1,15 a 50 mg; 1,18 a 100 mg); los abandonos, el viraje y la '
             'suicidabilidad, no.', 'P803'),
    (2026.2, 'U-REACH 2026: recoge beneficio en la depresión aguda del adulto.', 'D06'),
    (2026.4, 'Ghenciulescu: efecto sobre síntomas depresivos en tres diagnósticos, con calidad baja.', 'P161'),
]


def luraguides(n, part):
    it = new_page('Lurasidona: autorizaciones, guías y síntesis (2010–2026)', 'PARTE %s  ·  MONOGRAFÍA · LURASIDONA II' % part,
                  tag_ok(f'F · N59, N69 | G · P91, P142, D06 | E · P726, P275, P85, P84, P803, P161, fechados | I · cada carril por separado | relación con pp. {pg_new("luratime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'En EE. UU. es fármaco de la depresión bipolar desde 2013; en España, solo de la esquizofrenia. Las guías van '
                 'de la ausencia (NICE 2014) a la primera línea (CANMAT 2018, IPS 2025).')
    axis(it, 140)
    cols = [230] * 3 + [460] * 3 + [700] * 3 + [930] * 3
    reg = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(cols, sorted(REG, key=lambda e: e[0]))]
    lane(it, 158, 384, 'Autorizaciones y guías', 'FDA, AEMPS, NICE, CANMAT, VA/DoD, IPS y KMAP-BP.', TEAL, reg,
         width=210, size=9.8, lead=12.0)
    scol = [230] * 2 + [460] * 2 + [700] * 2 + [930] * 2
    syn = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(scol, sorted(SYN, key=lambda e: e[0]))]
    lane(it, 390, 566, 'Revisión regulatoria y síntesis', 'Lectura de la FDA y metaanálisis; tres de ellos los financió el '
         'fabricante (P726, P85 y los post hoc).', OCHRE, syn, width=210, size=10.0, lead=12.4)
    t2 = 578.0
    panel(it, 50, t2, 1141, 790, 'Cada guía, por fase (G; D06 salvo indicación)', accent=TEAL)
    rows = [
        ['CANMAT/ISBD 2018', 'Primera línea, sola o añadida (P91).', '—', '—', '—'],
        ['CANMAT/ISBD 2021 y 2023', 'Primera línea; el recuadro 2 de 2023 explicita los usos añadidos.',
         'Segunda línea (2021, P142).', 'Segunda línea con litio o divalproato (2023).', 'No figura en la lista específica.'],
        ['VA/DoD 2023', 'Monoterapia si no se elige quetiapina; recomendación débil a favor.', '—',
         'Añadida a litio o valproato para prevenir la recurrencia depresiva.', '—'],
        ['NICE CG185 (2014)', 'No la incluye; quetiapina sola u OFC entre las opciones iniciales.', '—', 'Prioriza el litio.', '—'],
        ['IPS 2025 · KMAP-BP 2026', 'Primera línea en ambas.', '—', 'IPS: se valora aparte de la fase aguda.',
         'KMAP-BP: preferida por expertos en el mantenimiento tras episodios depresivos.'],
    ]
    _tab(it, 68, t2 + 48, [150, 330, 150, 250, 175], ['Guía', 'Depresión aguda TB I', 'Rasgos mixtos', 'Mantenimiento',
         'TB II'], rows, size=9.2, lead=11.3, pad=3.4, where='luraguides-fase', ymax=760)
    para(it, 68, 772, '—: la fuente consultada no da una posición para esa fase.', 900, size=8.8, lead=11, color=GRAY)
    return it


# ------------------------------------------------------------------ lámina III
def lurafile(n, part):
    it = new_page('Lurasidona: la ficha, la dosis y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · LURASIDONA III' % part,
                  tag_ok('F · N59 (fuente única de la ficha FDA), N69, D06 | E · P251, P648, P791–P803 | I · la ventaja frente a placebo depende del ensayo, de la dosis y del subgrupo'), n)
    subtitle(it, 'La ficha estadounidense admite hasta 120 mg, pero dice que el tramo alto no añadió eficacia; en ciclación '
                 'rápida la ventaja desaparece. En España no hay indicación en el TB.')
    t0, t1 = 128.0, 424.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA, Latuda (N59; 1/2025)', accent=NAVY)
    rows = [
        ('Indicación', 'Esquizofrenia (adultos y 13 a 17 años). Depresión del TB I del adulto, sola o añadida a litio o '
                       'valproato, y de 10 a 17 años sola. La eficacia en la manía no está establecida.'),
        ('Dosis', '20–120 mg/d en una toma, con alimento (≥ 350 kcal). En monoterapia, 80–120 mg no añadieron eficacia a '
                  '20–60 mg. De 10 a 17 años, 20–80 mg.'),
        ('Absorción', 'Con comida, el AUC se duplica y la Cmáx se triplica; semivida media de 18 h tras 40 mg (D06).'),
        ('Interacciones', 'Contraindicada con inhibidores e inductores potentes del CYP3A4; ajuste con los moderados (D06).'),
        ('Prolactina', 'Mediana +1,7 y +3,5 ng/mL con 20–60 y 80–120 mg, frente a +0,3 con placebo, en el ensayo de '
                       'monoterapia (N69, ficha de 2013).'),
        ('Peso', 'Cambios mínimos en peso, lípidos y glucosa en los ensayos de 6 semanas (P251, P648); a 2 años en pediatría, '
                 'lo esperado por edad (P800).'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.4,
         where='lurafile-ficha', ymax=t1 - 8)
    # ---- diferencia frente a placebo
    panel(it, 571, t0, 1141, t1, 'MADRS: ventaja frente a placebo (puntos) · semana 6', accent=TEAL)
    xa0, xa1 = 790, 1080

    def H(v):
        return xa0 + (xa1 - xa0) * (v + 1.0) / 9.0
    bars = [
        ('PREVAIL 2 · 20–60 mg', 4.7, TEAL, 'P251'),
        ('PREVAIL 2 · 80–120 mg', 4.7, TEAL, 'P251'),
        ('Kato · 20–60 mg', 3.0, TEAL, 'P798'),
        ('Kato · 80–120 mg', 2.0, GRAY, 'P798 · n. s.'),
        ('Añadida · Loebel', 3.6, NAVY, 'P648'),
        ('Añadida · Suppes', 1.4, GRAY, 'P791 · n. s.'),
        ('Rasgos mixtos (post hoc)', 4.8, PURPLE, 'P792'),
        ('≥ 55 años · sola (post hoc)', 7.7, PURPLE, 'P794'),
        ('≥ 55 años · añadida (post hoc)', 2.8, GRAY, 'P794 · n. s.'),
        ('Sin ciclación rápida · 20–60 mg', 4.2, PURPLE, 'P801'),
        ('Ciclación rápida · 20–60 mg', -0.5, RED, 'P801 · TE 0,04'),
    ]
    y = t0 + 46
    h0 = H(0)
    for lab, v, col, src in bars:
        it.append(text(589, y + 8, lab, 'Roboto-Regular', 8.8, INK))
        it.append(rect_top(min(h0, H(v)), y, max(h0, H(v)), y + 10, 2, fill=col))
        s = ('%.1f' % v).replace('.', ',').replace('-', '−') + ' · ' + src
        it.append(text(max(h0, H(v)) + 4, y + 8.5, s, 'Roboto-Regular', 8.2, GRAY))
        y += 18
    base = y + 2
    it.append(line_top(xa0, base, xa1, base, stroke=INK, lw=0.7))
    it.append(line_top(h0, t0 + 42, h0, base, stroke=INK, lw=0.5))
    for v in range(-1, 9, 1):
        it.append(line_top(H(v), base - 3, H(v), base + 3, stroke=INK, lw=0.7))
        s = ('%d' % v).replace('-', '−')
        it.append(text(H(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    para(it, 589, base + 28, 'Diferencia calculada con las medias publicadas de cada estudio (lurasidona menos placebo, en '
         'positivo a su favor). Gris: sin significación; rojo: peor que el placebo. Los post hoc no tienen potencia propia.',
         534, size=9.0, lead=11.6, color=INK)
    # ---- a uno y otro lado
    t2 = 436.0
    panel(it, 50, t2, 1141, 628, 'Latuda a uno y otro lado del Atlántico', accent=OCHRE)
    rows2 = [
        ['Autorización', 'Esquizofrenia (2010), depresión TB I del adulto (2013) y de 10 a 17 años (2018) (N69).',
         'Esquizofrenia desde los 13 años; ninguna indicación en el TB (D06).', 'La depresión bipolar es uso fuera de ficha '
         'en España.'],
        ['Unidades', 'Dosis en mg de hidrocloruro: 20, 40, 60, 80 y 120 mg (N59).',
         'Latuda 18,5, 37 y 74 mg, que CIMA declara equivalentes a 18,6, 37,2 y 74,5 mg de lurasidona (D06).',
         'Mismos comprimidos con otro rótulo: sal frente a base.'],
        ['Manía y prevención', 'Eficacia en la manía no establecida; sin indicación de mantenimiento (N59).',
         'Sin indicación (D06). CANMAT/ISBD 2023 la acepta en segunda línea con litio o divalproato (D06).',
         'El único ensayo de mantenimiento falló (P796).'],
        ['Pediatría', 'De 10 a 17 años, por un ensayo de 6 semanas (P795) y una extensión de 2 años (P800).',
         'Solo esquizofrenia, desde los 13 años (D06).', 'Datos pediátricos sin traducción en España.'],
    ]
    _tab(it, 68, t2 + 50, [110, 340, 330, 270], ['Aspecto', 'EE. UU. · N59, N69', 'España · D06 (AEMPS)', 'Lectura (I)'], rows2,
         size=9.1, lead=11.3, pad=3.6, where='lurafile-atl', ymax=620)
    t3 = 640.0
    tq = card_row(it, [
        dict(title='Dos ensayos añadidos', pill='E · I', body=[
            'Loebel 2014 (P648) separa del placebo (TE 0,34) y sostiene la indicación añadida; Suppes 2016 (P791), con 356 '
            'pacientes y el mismo diseño, no lo hace en la semana 6 (p = 0,176). El metaanálisis de Wang (P275) los agrupa.']),
        dict(title='Más dosis no es más eficacia', pill='F · E · I', body=[
            'La ficha admite 120 mg, pero el tramo de 80–120 mg no superó al de 20–60 mg (N59); en Kato 2020 el tramo alto '
            'no fue significativo (P798) y Lin 2024 sitúa el óptimo en 40–60 mg (P803).']),
        dict(title='Un mantenimiento no demostrado', pill='E · G · I', body=[
            'En Calabrese 2017 (P796) la reducción del 29 % del riesgo de recurrencia no fue significativa; solo tras un '
            'episodio depresivo (HR 0,57). Aun así, CANMAT/ISBD 2023 y VA/DoD 2023 la aceptan para prevenir (D06).'])],
        t3, X3, where='lurafile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('lurafile: tarjetas hasta %.0f' % tq)
    return it


for _f in (luratime, luraguides, lurafile):
    _f.nofix = True
PLACE = [
    ('14', 'offile', luratime),
    ('14', 'luratime', luraguides),
    ('14', 'luraguides', lurafile),
]
