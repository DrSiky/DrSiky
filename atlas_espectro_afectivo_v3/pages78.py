"""Atlas v4.0 · lote 55 · monografía de la carbamazepina (tres láminas, patrón de pages77).

CARBAMAZEPINA I (cbztime): dos carriles, 1963–2026: ensayos con placebo y extensiones; comparaciones con el litio, síntesis y
seguridad.
CARBAMAZEPINA II (cbzguides): autorizaciones y guías; discurso fechado de manuales.
CARBAMAZEPINA III (cbzfile): ficha de fuente única (FDA, Equetro, N65), autoinducción y niveles, las dos fichas frente a frente
(FDA y AEMPS, N66) y tres discrepancias.

Fuentes en refs78 (P745–P759, N65–N66) y claves ya existentes (P91, D03, L13, L14). Lo que solo se conoce a través de un
manual se marca «citado en L13/L14». Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento
regulatorio; G = guía; I = lectura del atlas. No prescriptivo.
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


# ------------------------------------------------------------------ escala 1963–2026
Y0, GRID = 1962.5, tuple(range(1963, 2027))


Y0B, GRIDB = 1989.5, tuple(range(1990, 2027))   # lámina II: escala 1990–2026
_SC = [Y0, GRID]


def _ranged(fn, *a, **k):
    old = P57.Y0, P57.GRID
    P57.Y0, P57.GRID = _SC
    try:
        return fn(*a, **k)
    finally:
        P57.Y0, P57.GRID = old


def X(y):
    return P57.TX0 + (y - _SC[0]) * (P57.TX1 - P57.TX0) / (P57.Y1 - _SC[0])


def axis(it, top):
    def draw():
        tx = P57.tx
        it.append(line_top(P57.TX0, top, P57.TX1, top, stroke=INK, lw=0.9))
        for y in _SC[1]:
            lab = y % (4 if _SC[0] < 1980 else 2) == 0
            it.append(line_top(tx(y), top - (4 if lab else 2), tx(y), top + (4 if lab else 2), stroke=INK, lw=0.9))
            if lab:
                s = '%d' % y
                it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
        it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
        it.append(text(66, top + 16, '%d–2026' % (_SC[0] + 0.5), 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def lane(*a, **k):
    return _ranged(P57.lane, *a, **k)


# ------------------------------------------------------------------ carriles
EVID = [
    (1973.5, 'Okuma, informe preliminar japonés: efecto antimaníaco y profiláctico (publicación sin resumen).', 'P746'),
    (1980.5, 'Doble ciego con placebo intercalado: respuesta parcial o marcada en 7 de 9 maníacos y mejoría en 5 de 13 '
             'deprimidos, con 600–1.600 mg/día y niveles de 8–12 µg/mL; recaídas al sustituirla por placebo.', 'P745'),
    (1981.2, 'Profilaxis de 1 año, 22 pacientes con placebo inerte: eficaz en el 60 frente al 22,2 % (p < 0,10).', 'P747'),
    (1987.5, 'Diseño ABAB, 19 maníacos, 1.240 mg/día: mejoría rápida en 12; mejor con disforia y ciclación rápida.',
     'citado en L14'),
    (2004.3, 'Forma ER, 204 maníacos o mixtos, 3 semanas: respuesta del 41,5 frente al 22,4 %; completó el 47,1 %; 756 mg y '
             '8,9 µg/mL al final.', 'P752'),
    (2004.45, 'Extensión abierta de 6 meses, 77 analizados: recayó el 14,3 %; abandonó el 68,8 %, el 23,4 % por efectos '
              'adversos.', 'P755'),
    (2005.2, 'Forma ER, 239 hospitalizados: separación desde el día 7; mareo 39,3 %, somnolencia 30,3 %, náuseas 23,8 %; sube '
             'el colesterol total.', 'P753'),
    (2006.2, 'Análisis conjunto, 443: abandono por ineficacia 10 frente a 22 %; en los mixtos, HAM-D −4,8 frente a −2,3; '
             'efectos adversos 90 frente a 64 %.', 'P754'),
    (2007.3, 'China, 12 semanas, en monoterapia frente a placebo: respuesta del 63,8 frente al 34,8 % en la depresión y del '
             '87,8 frente al 57,1 % en la manía.', 'P756'),
]
COMP = [
    (1990.4, 'Frente al litio en la manía, 105, 4 semanas: mejoría del 62 frente al 59 %, con litemia de 0,46 mEq/L y un 80 % '
             'con antipsicóticos.', 'P748', 0),
    (1997.3, 'MAP, 144 durante 2,5 años: sin diferencia en hospitalizaciones ni recurrencias; ventaja del litio al contar '
             'comedicación (p = 0,041) o efectos adversos (p = 0,007).', 'P749', 0),
    (1997.6, 'Denicoff, 52, litio, carbamazepina y combinación en cruce: la combinación, mejor en la ciclación rápida.',
     'citado en L13 · L14', 0),
    (2003.1, 'LitCar, 94 sin tratamiento previo, 2 años: episodios en 12/44 con litio y 21/50 con carbamazepina, un 40 % al '
             'año.', 'P751', 0),
    (2003.5, 'Greil y Kleindienst: el litio, específico del TB clásico; la carbamazepina, quizá mejor en el no clásico.',
     'P750', 0),
    (2004.25, 'HLA-B*1502 y síndrome de Stevens-Johnson por carbamazepina en población han.', 'P759', 0),
    (2014.8, 'Red de mantenimiento, 33 ECA: recurrencia RR 0,68 (0,44–1,06) frente a placebo; peor tolerada que la '
             'lamotrigina.', 'P757', 0),
    (2026.3, 'Red por dosis, 44 ECA: 400 y 650 mg/día superan al placebo en el análisis de bajo riesgo de sesgo.', 'P758', 0),
]


def cbztime(n, part):
    it = new_page('Carbamazepina: la evidencia, de Okuma (1973) a 2026', 'PARTE %s  ·  MONOGRAFÍA · CARBAMAZEPINA I' % part,
                  tag_ok(f'E · P745–P759, con año de publicación; Post 1987 y Denicoff 1997 citados en L13/L14 | I · dos carriles | relación con pp. {pg_new("cbzguides")}, {pg_new("cbzfile")} y {pg_new("lithtime")}'), n)
    subtitle(it, 'Estudiada en Japón en los setenta, sin litio disponible; los ensayos modernos con placebo son de 2004–2006. '
                 'Frente al litio empata en la manía y pierde en la prevención.')
    axis(it, 140)
    lane(it, 158, 488, 'Ensayos con placebo', 'Por año de publicación. Cifras tal como las da cada artículo.', RED,
         EVID, width=200, size=9.1, lead=11.0)
    lane(it, 494, 790, 'Litio, síntesis y seguridad', 'Comparaciones directas, redes y farmacogenética.', PURPLE, COMP,
         width=190, size=9.0, lead=10.9)
    return it


REG = [
    (2004.9, 'FDA, 10-dic-2004: aprueba Equetro en los episodios maníacos o mixtos del TB I por dos ensayos de 3 semanas.',
     'N65'),
    (2006.5, 'FDA, ficha de Equetro de 2006: el uso prolongado y profiláctico no se había evaluado de forma sistemática.', 'N65'),
    (2009.5, 'FDA, Equetro S-006: genotipado de HLA-B*1502 antes de empezar en ascendencias de riesgo.', 'N65'),
    (2013.1, 'CANMAT/ISBD 2013, según Fountoulakis: monoterapia de segunda línea en la manía.', 'L14 · pág. 646'),
    (2014.5, 'NICE CG185, según D03: no figura entre las opciones nombradas.', 'D03'),
    (2018.2, 'CANMAT/ISBD 2018: segunda línea en la manía y el mantenimiento; tercera en la depresión TB I.', 'P91 · D03'),
    (2022.8, 'FDA, Equetro S-018 (10/2022): recuadro de SSJ/NET, HLA-B*1502, anemia aplásica y agranulocitosis.', 'N65'),
    (2023.4, 'VA/DoD 2023, según D03: recomendación débil en la manía; evidencia insuficiente en el mantenimiento; en contra si '
             'cabe el embarazo.', 'D03'),
    (2025.6, 'IPS 2025/2026, según D03: mismas líneas que CANMAT.', 'D03'),
    (2026.5, 'AEMPS, Tegretol (17-sep-2026): manía y profilaxis; HLA-B*1502 en población han y tailandesa.', 'N66'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: los estudios japoneses empezaron porque allí no había litio.', 'L13 · pág. 830'),
    (2007.15, 'Goodwin y Jamison: en Okuma 1990 la litemia de 0,46 impide juzgar la comparación.', 'L13 · pág. 733'),
    (2007.3, 'Goodwin y Jamison: con Denicoff, menos del 20 % de los cicladores rápidos siguió en remisión durante un año.',
     'L13 · pág. 733'),
    (2007.45, 'Goodwin y Jamison: seis ECA pequeños en la depresión, respuesta media del 44 %.', 'L13 · pág. 763'),
    (2007.6, 'Goodwin y Jamison: exantema benigno hasta en el 15 %; SSJ/NET 1,4 por 10.000 en el registro alemán.',
     'L13 · pág. 810'),
    (2007.75, 'Goodwin y Jamison: el litio, mejor en el TB clásico (Kleindienst y Greil, 2002).', 'L13 · pág. 831'),
    (2015.0, 'Fountoulakis: tres ensayos positivos y un NNT de unos 5; efecto sobre la psicosis desconocido.',
     'L14 · págs. 484–485'),
    (2015.2, 'Fountoulakis: Weisler 2004 solo publicó gráficas; la publicación es incompleta.', 'L14 · págs. 483–484'),
    (2015.4, 'Fountoulakis: igual que el litio en la manía, con más efectos adversos y eficacia en un subgrupo indefinido.',
     'L14 · pág. 509'),
    (2015.6, 'Fountoulakis: solo dos estudios en la depresión bipolar.', 'L14 · pág. 532'),
    (2015.8, 'Fountoulakis: el litio tiene eficacia global; la carbamazepina, quizá solo en los no clásicos.', 'L14 · pág. 566'),
]


def cbzguides(n, part):
    it = new_page('Carbamazepina: autorizaciones, guías y discurso (2004–2026)', 'PARTE %s  ·  MONOGRAFÍA · CARBAMAZEPINA II' % part,
                  tag_ok(f'F · N65, N66 | G · P91, D03 | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("cbztime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'España autoriza la profilaxis; en EE. UU. solo la forma ER, y solo en la manía aguda. Las guías la dejan en '
                 'segunda línea por tolerancia e interacciones.')
    _SC[:] = [Y0B, GRIDB]
    try:
        axis(it, 140)
        cols = [451, 623, 623, 795, 795, 795, 968, 968, 968, 968]
        reg = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(cols, sorted(REG, key=lambda e: e[0]))]
        lane(it, 158, 440, 'Autorizaciones y guías', 'FDA, AEMPS, CANMAT, NICE, VA/DoD e IPS. Antes de la escala: '
             'Tegretol, autorizado en España en 1964 (N66); primera aprobación en EE. UU., 1968 (N65).', TEAL, reg,
             width=168, size=9.0, lead=10.9)
        disc = [(e[0], e[1], e[2], (649 if e[0] < 2010 else 856) - X(e[0])) for e in DISC]
        lane(it, 446, 790, 'Discurso de manuales', 'Opinión de experto fechada (H): Goodwin y Jamison (2007) a la izquierda; '
             'Fountoulakis (2015) a la derecha.', OCHRE, disc, width=200, size=9.0, lead=10.9)
    finally:
        _SC[:] = [Y0, GRID]
    return it


# ------------------------------------------------------------------ lámina III
def cbzfile(n, part):
    it = new_page('Carbamazepina: la ficha, la autoinducción y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · CARBAMAZEPINA III' % part,
                  tag_ok('F · N65 (fuente única de la ficha FDA), N66 (ficha española) | E · P745–P759, P91, L13, L14 | I · la semivida cae a la mitad en semanas'), n)
    subtitle(it, 'Las fichas difieren en la profilaxis; coinciden en el riesgo ligado al HLA-B*1502, el hematológico y la '
                 'pérdida de eficacia anticonceptiva.')
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA, Equetro (N65; 10/2022)', accent=NAVY)
    rows = [
        ('Indicación', 'Episodios maníacos o mixtos agudos del TB I, por dos ensayos de 3 semanas. Solo la forma ER.'),
        ('Dosis', '200 mg dos veces al día, subiendo 200 mg/día; por encima de 1.600 mg no se estudió en la manía.'),
        ('Recuadro', 'SSJ/NET (1–6 por 10.000 en caucásicos, unas 10 veces más en Asia); anemia aplásica y agranulocitosis, '
                     '5–8 veces la población general.'),
        ('Ensayos', 'YMRS −7,8 frente a −4,8 (diferencia −3,5; p = 0,033) y −14,8 frente a −7,0 (−8,0; p < 0,0001); dosis '
                    'medias de 952 y 726 mg/día.'),
        ('Efectos', 'Mareo 44 frente a 12 %; somnolencia 32/13; náuseas 29/10; vómitos 18/3; ataxia 15/0,4; exantema 7/4.'),
        ('Interacciones', 'Valproato y quetiapina inhiben la epóxido hidrolasa; el aripiprazol requiere doblar la dosis; '
                          'reduce los anticonceptivos hormonales.'),
        ('Embarazo', 'Registros: NAAED 3,0 % (RR 2,7), EURAP 5,5 %, Reino Unido 2,6 %. Puede alterar la fertilidad masculina.'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.4,
         where='cbzfile-ficha', ymax=t1 - 8)
    # ---- autoinducción y niveles
    panel(it, 571, t0, 1141, t1, 'Autoinducción y niveles · las dos fichas y los ensayos', accent=PURPLE)
    xa0, xa1 = 700, 1110

    def H(v):
        return xa0 + (xa1 - xa0) * v / 45.0
    bars = [('Dosis única', [(35, 40, 'FDA', NAVY), (36, 36, 'AEMPS', TEAL)]),
            ('Dosis repetidas', [(12, 17, 'FDA', NAVY), (16, 24, 'AEMPS', TEAL)]),
            ('Con inductores', [(9, 10, 'AEMPS', TEAL)])]
    y = t0 + 52
    it.append(text(589, y - 6, 'Semivida (h)', 'Roboto-Medium', 8.8, INK))
    for lab, segs in bars:
        it.append(text(589, y + 14, lab, 'Roboto-Regular', 8.8, INK))
        for k, (a, b, who, col) in enumerate(segs):
            yy = y + 4 + k * 12
            b2 = b if b > a else a + 0.6
            it.append(rect_top(H(a), yy, H(b2), yy + 8, 2, fill=col))
            s = ('%d–%d h' % (a, b) if b > a else '%d h' % a) + ' · ' + who
            it.append(text(H(b2) + 4, yy + 7.5, s, 'Roboto-Regular', 8.2, GRAY))
        y += 12 * len(segs) + 10
    base = y + 2
    it.append(line_top(xa0, base, xa1, base, stroke=INK, lw=0.7))
    for v in range(0, 46, 5):
        it.append(line_top(H(v), base - 3, H(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(H(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    # niveles en los ensayos
    y = base + 30
    xb0, xb1 = 700, 1110

    def C(v):
        return xb0 + (xb1 - xb0) * v / 14.0
    it.append(text(589, y + 2, 'Niveles (µg/mL)', 'Roboto-Medium', 8.8, INK))
    it.append(rect_top(C(4), y + 8, C(12), y + 18, 2, fill=(0.85, 0.92, 0.90)))
    it.append(text(C(4), y + 4, 'Ficha española: 4–12 (epilepsia)', 'Roboto-Regular', 8.2, TEAL))
    pts = [(6.6, 'P755'), (7.3, 'P748'), (8.9, 'P752'), (10.4, 'Post')]
    for v, lab in pts:
        dot(it, C(v), y + 13, 2.6, RED)
        it.append(text(C(v) - sw(lab, 'Roboto-Regular', 7.8) / 2, y + 30, lab, 'Roboto-Regular', 7.8, GRAY))
    it.append(line_top(C(8), y + 36, C(12), y + 36, stroke=OCHRE, lw=2))
    it.append(text(C(12) + 4, y + 39, 'P745: 8–12', 'Roboto-Regular', 7.8, OCHRE))
    base2 = y + 46
    it.append(line_top(xb0, base2, xb1, base2, stroke=INK, lw=0.7))
    for v in range(0, 15, 2):
        it.append(line_top(C(v), base2 - 3, C(v), base2 + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(C(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base2 + 13, s, 'Roboto-Regular', 8.2, GRAY))
    para(it, 589, base2 + 28, 'Estado estacionario en 1–2 semanas; el epóxido, activo, ronda el 30 % del fármaco (N66). Unión a '
         'proteínas del 76 % según la FDA y del 70–80 % según la AEMPS. Post 1987 (10,4 µg/mL), citado en L14.', 534, size=9.0,
         lead=11.6, color=INK)
    # ---- fichas frente a frente
    t2 = 416.0
    panel(it, 50, t2, 1141, 616, 'Las dos fichas frente a frente', accent=TEAL)
    rows2 = [
        ['Indicación en el TB', 'Episodios maníacos o mixtos agudos del TB I (solo Equetro).',
         'Manía y tratamiento profiláctico de la enfermedad maníaco-depresiva.', 'España autoriza la profilaxis; EE. UU., no.'],
        ['Dosis', '200 mg/12 h, +200 mg/día; hasta 1.600 mg.', '400–1.600 mg/día, por lo general 400–600 en 2–3 tomas; subida '
         'rápida en la manía.', 'Rangos iguales; la AEMPS da una dosis habitual.'],
        ['HLA', 'Genotipar HLA-B*1502 en ascendencias de riesgo (recuadro); cita HLA-A*3101.', 'HLA-B*1502 en población han y '
         'tailandesa.', 'Misma alerta, distinta población nombrada.'],
        ['Sangre', 'Anemia aplásica y agranulocitosis, 5–8 veces la población general.', 'Agranulocitosis 4,7 y anemia aplásica '
         '2,0 por millón y año en la población general.', 'Una da un múltiplo; otra, la tasa basal.'],
        ['Embarazo', 'Registros NAAED, EURAP y Reino Unido; reduce anticonceptivos.', 'Malformaciones 2–3 veces; anticoncepción '
         'eficaz hasta 2 semanas después.', 'Una da registros; otra, el múltiplo.'],
    ]
    _tab(it, 68, t2 + 50, [126, 312, 344, 268], ['Aspecto', 'FDA · N65, 10/2022', 'AEMPS · N66, 9/2026', 'Lectura (I)'], rows2,
         size=9.1, lead=11.3, pad=3.6, where='cbzfile-fichas', ymax=608)
    t3 = 628.0
    tq = card_row(it, [
        dict(title='Profilaxis: sí en España, no en la FDA', pill='E · F · G', body=[
            'La AEMPS la autoriza (N66) y la FDA no (N65). MAP y LitCar favorecen al litio (P749, P751); en la red de 2014 el '
            'intervalo cruza 1 (P757) y en la de 2026, 400 y 650 mg superan al placebo (P758). CANMAT, segunda línea (P91).']),
        dict(title='Antimaníaca en segunda línea', pill='E · G', body=[
            'Tres ensayos con placebo positivos (P752, P753, P756) y un NNT de unos 5 (L14). Las guías la relegan por la '
            'tolerancia (efectos adversos 90 frente a 64 %, P754), la autoinducción y las interacciones (N65).']),
        dict(title='Cifras que no casan', pill='I', body=[
            'Okuma 1981: el resumen publicado da 60 frente a 22,2 % sin denominador claro; Goodwin y Jamison, 6/10 frente a 2/9 (pág. '
            '830). De Denicoff, Goodwin y Jamison dan menos del 20 % de cicladores en remisión y Fountoulakis, mejoría del 28, 19 y 56 %: '
            'desenlaces distintos.'])],
        t3, X3, where='cbzfile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('cbzfile: tarjetas hasta %.0f' % tq)
    return it


for _f in (cbztime, cbzguides, cbzfile):
    _f.nofix = True
PLACE = [
    ('14', 'valfile', cbztime),
    ('14', 'cbztime', cbzguides),
    ('14', 'cbzguides', cbzfile),
]
