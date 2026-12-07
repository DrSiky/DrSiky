"""Atlas v4.0 · lote 12 · monografía de la lamotrigina (tres láminas, patrón de la asenapina y del litio).

LAMOTRIGINA I (lamotime): carril de la evidencia, 1993–2026, por año de publicación.
LAMOTRIGINA II (lamoguides): autorizaciones y guías; discurso fechado de manuales.
LAMOTRIGINA III (lamofile): ficha de fuente única (FDA, N15), riesgo de exantema grave según la fuente, las dos fichas frente a
frente (FDA y AEMPS) y tres discrepancias (depresión aguda, prevención de la manía, errores de fuente).

Fuentes en refs57 (P341–P352, N14–N16) y claves ya existentes (P91, N13, L13, L14). Datos verificados en PubMed, en DailyMed,
en Drugs@FDA, en CIMA y en NICE el 1-dic-2026. Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento
regulatorio; G = guía; I = lectura del atlas. No prescriptivo.
"""
import math
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED
from pages54 import _tab

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ escala temporal lineal, 1993–2026
TX0, TX1 = 196.0, 1128.0
Y0, Y1 = 1992.5, 2026.5
GRID = tuple(range(1993, 2027))


def tx(y):
    return TX0 + (y - Y0) * (TX1 - TX0) / (Y1 - Y0)


def axis(it, top):
    it.append(line_top(TX0, top, TX1, top, stroke=INK, lw=0.9))
    for y in GRID:
        lab = y % 2 == 0
        it.append(line_top(tx(y), top - (4 if lab else 2), tx(y), top + (4 if lab else 2), stroke=INK, lw=0.9))
        if lab:
            s = '%d' % y
            it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
    it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
    it.append(text(66, top + 16, '1993–2026', 'Roboto-Regular', 8.8, GRAY))


def lane(it, t0, t1, label, sub, col, events, width=170, size=9.2, lead=11.2):
    """Carril con eventos (año, texto, clave): primero la posición más cercana a su año que quepa en el carril."""
    it.append(rect_top(50, t0, 1141, t1, 8, fill=WHITE, stroke=LINE, lw=0.9))
    it.append(rect_top(50, t0, 55, t1, 2, fill=col))
    yy = para(it, 66, t0 + 24, label, 116, size=12.5, color=NAVY, lead=15, font='Roboto-Bold')
    para(it, 66, yy + 4, sub, 116, size=8.8, color=GRAY, lead=11.4)
    for y in GRID:
        it.append(line_top(tx(y), t0 + 8, tx(y), t1 - 8, stroke=(0.92, 0.91, 0.88), lw=0.6))
    placed = []
    need = t0
    shifts = (0, 12, 24, 36, 48, 60, 72, 96, 120, 150, 180, 210) + tuple(-d for d in range(30, 760, 30))
    for ev in sorted(events, key=lambda e: e[0]):
        y, s, key = ev[0], ev[1], ev[2]
        x = tx(y)
        lines = wrap(s, 'Roboto-Regular', size, width - 8)
        h = 13 + len(lines) * lead + 2
        best = None
        for dx in ((ev[3],) if len(ev) > 3 else shifts):   # lote 54: desplazamiento fijado a mano
            xx = max(TX0 - 4, min(x + dx, 1136 - width))
            top = t0 + 8
            moved = True
            while moved:
                moved = False
                for (a0, a1, b0, b1) in placed:
                    if xx < a1 + 4 and xx + width > a0 and top < b1 + 6 and top + h > b0:
                        top = b1 + 6
                        moved = True
            if top + h <= t1 - 8:
                best = (xx, top)
                break
            if best is None or top < best[1] - 0.5:
                best = (xx, top)
        xx, top = best
        placed.append((xx, xx + width, top, top + h))
        need = max(need, top + h + 6)
        it.append(line_top(xx, top + 2, xx, top + h - 2, stroke=col, lw=1.6))
        if abs(xx - x) > 0.5:
            it.append(line_top(x, top + 2, xx, top + 2, stroke=col, lw=0.9))
            dot(it, x, top + 2, 2.2, col)
        ys = '%d' % int(y)
        it.append(text(xx + 5, top + 11, ys, 'Roboto-Bold', 8.6, col))
        it.append(text(xx + 5 + sw(ys, 'Roboto-Bold', 8.6) + 5, top + 11, key, 'Roboto-Medium', 8.2, GRAY))
        for k, ln in enumerate(lines):
            it.append(text(xx + 5, top + 11 + lead * (k + 1), ln, 'Roboto-Regular', size, INK))
    if need > t1:
        L.WARN.append('carril %s: necesita %.0f pt y dispone de %.0f' % (label, need - t0, t1 - t0))
    return need - t0


# ------------------------------------------------------------------ carriles
EVID = [
    (1999.1, 'Depresión bipolar I, 195 ambulatorios, 7 semanas: respuesta CGI-I del 51 % con 200 mg, 41 % con 50 mg y 26 % con '
             'placebo; el resumen publicado la da por superior en la HAM-D.', 'P341'),
    (2000.9, 'Ciclación rápida, 182 aleatorizados: el tiempo hasta otra medicación no difirió; estables 6 meses, 41 % frente a 26 %.', 'P342'),
    (2003.3, 'Tras manía o hipomanía, 175 aleatorizados: lamotrigina y litio superan al placebo; la lamotrigina retrasa la '
             'depresión y el litio la manía.', 'P343'),
    (2003.7, 'Tras depresión, 463 aleatorizados: medianas hasta cualquier intervención de 200, 170 y 93 días (lamotrigina, litio, '
             'placebo).', 'P344'),
    (2004.2, 'Análisis conjunto, 638: medianas de 197, 184 y 86 días; ajustado por la polaridad índice, solo el litio supera al '
             'placebo en la manía.', 'P345'),
    (2006.1, 'STEP-BD, depresión resistente, 66, abierto: recuperación del 23,8 % con lamotrigina, 17,4 % con inositol y 4,6 % con '
             'risperidona, sin diferencia primaria.', 'P346'),
    (2006.5, 'Frente a olanzapina-fluoxetina, 410, 7 semanas: la combinación mejora más la CGI-S (TE 0,26); respuesta MADRS 68,8 '
             'frente a 59,7 % (p = 0,073).', 'P347'),
    (2008.2, 'Cinco ECA de monoterapia en depresión bipolar: ninguno separó del placebo en la variable primaria, tampoco el de '
             '1999.', 'P348'),
    (2009.0, 'Metaanálisis de datos individuales, 1.072: RR de respuesta 1,27 (HAM-D); 1,47 con HAM-D > 24 y 1,07 (n. s.) con ≤ 24.', 'P349'),
    (2009.1, 'Añadida al litio, 124, 8 semanas: MADRS −15,4 frente a −11,0 (p = 0,024); viraje 7,8 frente a 3,3 % (n. s.).', 'P350'),
    (2015.9, 'Pediatría, 10–17 años, 173 aleatorizados: HR 0,63 (p = 0,072), sin significación; en 13–17 años, HR 0,46.', 'P351'),
    (2016.0, 'CEQUEL, añadida a quetiapina, 202: QIDS −1,73 a las 12 semanas (p = 0,066) y −2,69 a las 52; el ácido fólico anula '
             'el efecto.', 'P352'),
]
REG = [
    (1994.0, 'FDA: aprobación inicial de Lamictal, en epilepsia.', 'N15'),
    (1998.3, 'España: Lamictal 5 mg autorizado el 1 de abril, la fecha más antigua que recoge la ficha vigente.', 'N14'),
    (2003.5, 'FDA, suplemento S017: mantenimiento del TB-I; exantema grave del 0,08 % en monoterapia inicial y 0,13 % añadida en '
             'ensayos de trastornos del ánimo.', 'N16'),
    (2014.7, 'NICE 1.6.3: lamotrigina sola si el paciente la prefiere o si no responde a olanzapina-fluoxetina o a quetiapina; '
             'fuera de ficha en 2014.', 'N13'),
    (2018.2, 'CANMAT/ISBD: primera línea en la depresión bipolar I y en el mantenimiento.', 'P91'),
    (2025.3, 'FDA, 4/2025: ajustes de dosis con los anticonceptivos estrogénicos (secc. 2.1, 2.4 y 5.9).', 'N15'),
    (2025.5, 'AEMPS, ficha de junio: solo prevención de episodios depresivos en el TB-I con predominio depresivo; no en menores '
             'de 18 años.', 'N14'),
    (2025.8, 'FDA, recuadro revisado en 10/2025: exantema grave del 0,08 al 0,3 % en adultos; incluye el alelo HLA-B*1502.', 'N15'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: los cinco estudios de depresión aguda son «quite suggestive» de efecto antidepresivo, aunque dos '
             'ensayos no publicados fueron negativos.', 'L13 · pág. 764'),
    (2007.3, 'Goodwin y Jamison: su algoritmo de la depresión bipolar empieza por iniciar o añadir lamotrigina.', 'L13 · pág. 753'),
    (2007.6, 'Goodwin y Jamison: el litio actúa «desde arriba» y la lamotrigina «desde abajo»; en el TB-I deberían combinarse.', 'L13 · pág. 834'),
    (2007.9, 'Goodwin y Jamison: registro alemán, exantema grave en torno a 1 de cada 5.000; no hay rango terapéutico.', 'L13 · pág. 811'),
    (2015.0, 'Fountoulakis: en la depresión bipolar los datos son «negativos», aunque no puede descartarse una señal débil.', 'L14 · pág. 533'),
    (2015.4, 'Fountoulakis: tres ECA de mantenimiento protegen de la depresión, no de la manía; muestras enriquecidas en '
             'respondedores.', 'L14 · pág. 559'),
    (2015.8, 'Fountoulakis: recuadro de la FDA por meningitis aséptica desde diciembre de 2010.', 'L14 · pág. 468'),
]


def lamotime(n, part):
    it = new_page('Lamotrigina: la evidencia, de 1999 a CEQUEL', 'PARTE %s  ·  MONOGRAFÍA · LAMOTRIGINA I' % part,
                  tag_ok(f'E · P341–P352, con año de publicación | I · un solo carril, sin guías ni opiniones | relación con pp. {pg_new("lamoguides")}, {pg_new("lamofile")} y {pg_new("lithtime")}'), n)
    subtitle(it, 'Lo probado es la prevención de la depresión en el TB-I; en la depresión aguda, la monoterapia no separa del placebo y la señal aparece en los graves y añadida a otro fármaco.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos y metaanálisis, por año de publicación. Cifras tal como las da cada artículo.', RED, EVID,
         width=200, size=9.4, lead=11.6)
    return it


def lamoguides(n, part):
    it = new_page('Lamotrigina: autorizaciones, guías y discurso (1994–2025)', 'PARTE %s  ·  MONOGRAFÍA · LAMOTRIGINA II' % part,
                  tag_ok(f'F · N14, N15, N16 | G · N13, P91 | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("lamotime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'Las agencias autorizan solo el mantenimiento; las guías la usan en la depresión aguda, fuera de ficha; los manuales de 2007 y 2015 leen los mismos ensayos en sentidos opuestos.')
    axis(it, 140)
    lane(it, 158, 470, 'Autorizaciones y guías', 'FDA, AEMPS, NICE y CANMAT.', TEAL, REG, width=176)
    lane(it, 476, 790, 'Discurso de manuales', 'Opinión de experto fechada (H).', OCHRE, DISC, width=176)
    return it


# ------------------------------------------------------------------ lámina III
RASH = [  # etiqueta, desde %, hasta %, color, clave, tipo
    ('FDA · adultos', 0.08, 0.3, RED, 'N15 · 2025', 'bar'),
    ('FDA · 2 a 17 años', 0.3, 0.8, RED, 'N15 · 2025', 'bar'),
    ('FDA 2003 · ánimo, monoterapia', 0.08, 0.08, RED, 'N16 · 2003', 'pt'),
    ('FDA 2003 · ánimo, añadida', 0.13, 0.13, RED, 'N16 · 2003', 'pt'),
    ('AEMPS · ensayos de TB', 0.1, 0.1, TEAL, 'N14 · 2025', 'pt'),
    ('AEMPS · epilepsia, adultos', 0.2, 0.2, TEAL, 'N14 · 2025', 'pt'),
    ('AEMPS · niños, ingreso', 0.33, 1.0, TEAL, 'N14 · 2025', 'bar'),
    ('Registro alemán', 0.02, 0.02, OCHRE, 'L13 · pág. 811', 'pt'),
]


def lamofile(n, part):
    it = new_page('Lamotrigina: la ficha, el exantema y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · LAMOTRIGINA III' % part,
                  tag_ok('F · N15 (fuente única de la ficha), N14, N16 | G · N13, P91 | E · P341, P343–P345, P348, P349, P351, L13, L14 | I · una ficha no es una guía'), n)
    subtitle(it, 'Las dos fichas autorizan cosas distintas, retiran el fármaco de forma distinta y cuentan el riesgo cutáneo con denominadores distintos.')
    # ---- ficha FDA
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N15, recuadro 10/2025)', accent=NAVY)
    rows = [
        ('Indicación', 'Mantenimiento del TB-I para retrasar cualquier episodio, tras tratar el agudo con terapia estándar. No en la '
                       'manía o el episodio mixto agudos; eficacia aguda no establecida.'),
        ('Recuadro', 'Exantema grave, incluido el Stevens-Johnson: 0,08–0,3 % en adultos y 0,3–0,8 % de 2 a 17 años. Riesgo mayor '
                     'con valproato, dosis inicial o escalada excesivas y HLA-B*1502.'),
        ('Dosis', 'Objetivo 200 mg/día (100 con valproato; hasta 400 con inductores). 400 mg no añadió beneficio; más de 200 no se recomienda.'),
        ('Escalada', '25 mg/día 2 semanas, 50 mg 2 semanas, 100 mg en la quinta y 200 mg en la sexta (sin valproato ni inductores).'),
        ('Niveles', 'No hay rango plasmático terapéutico; la dosis se ajusta a la respuesta.'),
        ('Retirada', 'Al menos 2 semanas (50 % por semana): 2 crisis tras la retirada brusca en el programa de TB.'),
        ('Avisos', 'Meningitis aséptica (5.7), arritmias y conducción (5.4), discrasias, conducta suicida; anticonceptivos estrogénicos.'),
    ]
    _tab(it, 68, t0 + 52, [76, 398], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.1, lead=11.3, pad=3.8,
         where='lamofile-ficha', ymax=t1 - 8)
    # ---- exantema, escala logarítmica
    panel(it, 571, t0, 1141, t1, 'Exantema grave según la fuente (%, escala logarítmica)', accent=TEAL)
    xl, xb0, xb1 = 589, 760, 1020
    lo, hi = 0.01, 1.0

    def X(v):
        return xb0 + (xb1 - xb0) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    top = t0 + 52
    pitch = 20.0
    for k, (lab, a, b, col, key, kind) in enumerate(RASH):
        yb = top + k * pitch
        it.append(text(xl, yb + 4, lab, 'Roboto-Medium', 9.2, INK))
        if kind == 'pt':
            dot(it, X(a), yb, 3.6, col)
            s = ('%g' % a).replace('.', ',')
            xe = X(a) + 4
        else:
            it.append(rect_top(X(a), yb - 6, X(b), yb + 6, 2, fill=col))
            s = '%s–%s' % (('%g' % a).replace('.', ','), ('%g' % b).replace('.', ','))
            xe = X(b)
        it.append(text(xe + 6, yb + 3.5, s, 'Roboto-Regular', 8.6, GRAY))
        it.append(text(1128 - sw(key, 'Roboto-Regular', 8.4), yb + 3.5, key, 'Roboto-Regular', 8.4, GRAY))
    base = top + len(RASH) * pitch - 6
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v, s in ((0.01, '0,01'), (0.03, '0,03'), (0.1, '0,1'), (0.3, '0,3'), (1.0, '1')):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    para(it, 589, base + 28, 'La FDA da intervalos con ingreso y retirada; la AEMPS, proporciones aproximadas («1 de cada 1000»); '
         'el registro alemán cuenta exposiciones. Las cifras no son comparables entre sí.', 530, size=9.2, lead=12.2, color=INK)
    # ---- fichas frente a frente
    t2 = 416.0
    panel(it, 50, t2, 1141, 610, 'Las dos fichas frente a frente', accent=PURPLE)
    rows2 = [
        ['Indicación', 'Mantenimiento del TB-I para retrasar cualquier episodio, incluida la manía.',
         'Prevención de episodios depresivos en el TB-I con predominio depresivo; no en los episodios agudos.',
         'La AEMPS sigue su propia tabla: la lamotrigina no protegió de la manía (p = 0,339 y 0,280).'],
        ['Retirada en el TB', 'Escalonada, al menos 2 semanas; 2 crisis tras retirada brusca.',
         'Puede interrumpirse sin reducción gradual, porque los ensayos no mostraron más efectos adversos.',
         'Mismos ensayos, conclusión opuesta.'],
        ['Menores de 18', 'Pauta solo para adultos.',
         'No recomendada: estudio de retirada no significativo y conducta suicida en 4 pacientes (5 %) frente a 0.',
         'El artículo (P351) da un 7 % de efectos relacionados con suicidalidad: otra definición.'],
        ['Exantema', '0,08–0,3 % en adultos, en recuadro.', '«Aproximadamente 1 de cada 1000» en los ensayos de TB.',
         'Distinto formato de la misma advertencia.'],
    ]
    _tab(it, 68, t2 + 50, [118, 286, 376, 270], ['Aspecto', 'FDA · N15, 2025', 'AEMPS · Lamictal, N14, 2025', 'Lectura (I)'], rows2,
         size=9.2, lead=11.4, pad=4.0, where='lamofile-fichas', ymax=602)
    # ---- discrepancias
    t3 = 622.0
    tq = card_row(it, [
        dict(title='Depresión bipolar aguda', pill='E · G', body=[
            'El resumen publicado de 1999 la da por superior en la HAM-D (P341); la reunión de los cinco ensayos dice que tampoco ese separó en la '
            'variable primaria (P348, 2008). Goodwin y Jamison la ven «quite suggestive» (L13); Fountoulakis, negativa (L14). NICE la '
            'usa fuera de ficha y CANMAT en primera línea.']),
        dict(title='Prevención de la manía', pill='E · F', body=[
            'El análisis conjunto sin ajustar da ventaja también en la manía (P345, 2004), y L13 la cita así (pág. 834). Ajustado por la '
            'polaridad índice, solo el litio la previene (P345), y la tabla de la AEMPS no da significación en ningún ensayo.']),
        dict(title='Errores de fuente', pill='I', body=[
            'Fountoulakis sitúa la meningitis aséptica en el recuadro de la FDA desde 2010 (L14, pág. 468); en la ficha vigente es el '
            'aviso 5.7 y el recuadro trata solo del exantema. En pediatría, ficha y artículo cuentan la conducta suicida de forma distinta.'])],
        t3, X3, where='lamofile', bsize=10.0, lead=13.6)
    if tq > 790:
        L.WARN.append('lamofile: tarjetas hasta %.0f' % tq)
    return it


NEW57 = [lamotime, lamoguides, lamofile]
PLACE = [
    ('14', 'lithfile', lamotime),
    ('14', 'lamotime', lamoguides),
    ('14', 'lamoguides', lamofile),
]
