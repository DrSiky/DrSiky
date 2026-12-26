"""Atlas v4.0 · lote 11 · monografía del litio (dos pliegos, patrón de la asenapina).

Pliego A (lithtime): banda temporal local de 1949 a 2026 con tres carriles (evidencia; autorizaciones y guías; discurso de
manuales y consensos), escala rota en 1992.
Pliego B (lithfile): ficha de fuente única (FDA, N12), litemia objetivo según cinco fuentes, las dos fichas frente a frente
(FDA y AEMPS) y tres discrepancias (depresión aguda, suicidio, prevención de la depresión).

Fuentes en refs56 (P329–P340, N11–N13) y claves ya existentes (P83, P88, P91, P100, P101, P272, P300, P302, P303, L13, L14).
Datos verificados en PubMed, en la ficha de la FDA, en CIMA y en NICE el 1-dic-2026. Claves: E = ensayo, revisión u opinión de
experto fechada; F = ficha o documento regulatorio; G = guía; I = lectura del atlas. No prescriptivo.
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para, DEP, MAN  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED
from pages54 import _tab

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ escala temporal (rota en 1992)
TX0, TXB0, TXB1, TX1 = 196.0, 372.0, 390.0, 1128.0
Y0, YB, Y1 = 1948.0, 1992.0, 2026.5
GRID = (1950, 1960, 1970, 1980, 1990) + tuple(range(1993, 2027))


def tx(y):
    if y <= YB:
        return TX0 + (y - Y0) * (TXB0 - TX0) / (YB - Y0)
    return TXB1 + (y - YB) * (TX1 - TXB1) / (Y1 - YB)


def lane(it, t0, t1, label, sub, col, events, width=118, size=8.7, lead=10.6, back=False):
    """Carril con eventos (año, texto, clave). Asignación de filas voraz, como en la asenapina."""
    it.append(rect_top(50, t0, 1141, t1, 8, fill=WHITE, stroke=LINE, lw=0.9))
    it.append(rect_top(50, t0, 55, t1, 2, fill=col))
    yy = para(it, 66, t0 + 24, label, 116, size=12.5, color=NAVY, lead=15, font='Roboto-Bold')
    para(it, 66, yy + 4, sub, 116, size=8.8, color=GRAY, lead=11.4)
    for y in GRID:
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
        shifts = (0, 12, 24, 36, 48, 60, 72, 96, 120, 150, 180, 210)
        if back:
            shifts += tuple(-d for d in range(30, 760, 30))
        for dx in shifts:
            xx = max(TX0 - 4, min(x + dx, 1136 - width))
            top = t0 + 8
            moved = True
            while moved:
                moved = False
                for (a0, a1, b0, b1) in placed:
                    if xx < a1 + 4 and xx + width > a0 and top < b1 + 6 and top + h > b0:
                        top = b1 + 6
                        moved = True
            if back:
                # primero la posición más cercana a su año que quepa en el carril
                if top + h <= t1 - 8:
                    best = (xx, top)
                    break
                if best is None or top < best[1] - 0.5:
                    best = (xx, top)
            elif best is None or top < best[1] - 0.5:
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


def axis(it, top):
    it.append(line_top(TX0, top, TXB0, top, stroke=INK, lw=0.9))
    it.append(line_top(TXB1, top, TX1, top, stroke=INK, lw=0.9))
    for y in GRID:
        lab = y < YB or y % 2 == 0
        it.append(line_top(tx(y), top - (4 if lab else 2), tx(y), top + (4 if lab else 2), stroke=INK, lw=0.9))
        if lab:
            s = '%d' % y
            it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
    it.append(text(TXB0 - 2, top + 16, '//', 'Roboto-Medium', 9, GRAY))
    it.append(text(66, top + 4, 'Escala rota en 1992', 'Roboto-Regular', 8.8, GRAY))
    it.append(text(66, top + 16, '1948–1992 comprimido', 'Roboto-Regular', 8.8, GRAY))


# ------------------------------------------------------------------ carriles
EVID = [
    (1949, 'Cade: diez maníacos tratados con sales de litio en Melbourne; serie abierta, sin grupo control.', 'P329'),
    (1970, 'Primera retirada doble ciego frente a placebo; L14 la cuenta entre los estudios difíciles de interpretar (pág. 556).', 'P330'),
    (1973, 'VA-NIMH, 205 hospitalizados por manía: la ventaja del litio procede sobre todo de las recaídas maníacas (L14, pág. 556).', 'P331'),
    (1994, 'Manía, 3 semanas, n = 179: mejora de al menos el 50 % en el 49 % con litio y el 25 % con placebo.', 'P332'),
    (2000, 'Mantenimiento de 12 meses, n = 372: litio, valproato y placebo no difieren en el tiempo hasta cualquier episodio.', 'P333'),
    (2004, 'Metaanálisis de 5 ECA (770): RR 0,65 para cualquier recaída, 0,62 maníaca y 0,72 (0,49–1,07) depresiva.', 'P334'),
    (2009.6, 'BALANCE, 330 pacientes, abierto: litio frente a valproato, HR 0,71 (0,51–1,00) para una nueva intervención.', 'P335'),
    (2010.1, 'EMBOLDEN I, depresión bipolar, 8 semanas: MADRS −13,6 con litio y −11,8 con placebo (p = 0,123).', 'P336'),
    (2011.6, 'Red de antimaníacos: DME −0,37 (−0,63 a −0,11), por debajo del haloperidol (−0,56).', 'P83'),
    (2012.1, 'Toxicidad, 385 estudios: hipotiroidismo OR 5,78; tratamiento renal sustitutivo en 18 de 3.369 (0,5 %).', 'P337'),
    (2013.0, 'LiTMUS, 283 pacientes, 6 meses: añadir litio a dosis moderada no mejora la gravedad; menos antipsicóticos (48 % frente a 63 %).', 'P338'),
    (2013.5, 'Suicidio, 48 ECA: OR 0,13 (0,03–0,66) frente a placebo; autolesiones sin diferencia clara.', 'P100'),
    (2014.9, 'Actualización, 7 ECA (1.580): RR 0,66; maníaca 0,52; depresiva 0,78 (0,59–1,03) con efectos aleatorios y 0,73 con fijos.', 'P88'),
    (2015.8, 'Pediatría, 7 a 17 años, n = 81: YMRS 5,5 puntos mejor que con placebo (0,5 a 10,5).', 'P339'),
    (2016.0, 'Bipolar CHOICE, 482 pacientes, 6 meses: litio y quetiapina sin diferencia; el litio se tolera mejor.', 'P340'),
    (2022.0, 'VA, 519 veteranos tras conducta suicida o ingreso para evitarla: HR 1,10 (0,77–1,55); futilidad; litemias de 0,46–0,54.', 'P101'),
]
REG = [
    (1970.1, 'España: Plenur, autorizado el 10 de marzo según la ficha; el 28 de febrero según la ficha de registro de CIMA.', 'N11'),
    (1970.6, 'FDA: aprobación inicial en EE. UU.', 'N12'),
    (1974, 'La aplicación se extiende a la prevención de la enfermedad maníaco-depresiva (L14, págs. 465–466, sin precisar país).', 'L14'),
    (2014.7, 'NICE CG185: primera línea a largo plazo, «el más eficaz»; litemia de 0,6 a 0,8 mmol/L al empezar.', 'N13'),
    (2016.4, 'BAP, 3.ª revisión: coincide con NICE en el litio como primera línea a largo plazo.', 'P300'),
    (2018.2, 'CANMAT/ISBD: primera línea en manía, en depresión bipolar I y en mantenimiento.', 'P91'),
    (2022.8, 'FDA, ficha vigente: monoterapia de manía o mixto y mantenimiento del TB-I desde los 7 años; mecanismo «desconocido».', 'N12'),
    (2024.5, 'AEMPS, ficha de Plenur: añade la depresión mayor resistente; «no hay experiencia en niños».', 'N11'),
    (2025.7, 'NICE actualiza la guía en septiembre; la recomendación del litio sigue siendo la de 2014.', 'N13'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: el litio sigue siendo el «gold standard», pese al uso creciente de fármacos menos probados; su declive se anunció antes de tiempo.', 'L13 · págs. xxiv, 823'),
    (2007.6, 'Goodwin y Jamison: «strong choice» en monoterapia para la depresión bipolar I sin tratamiento previo y «powerful antisuicide agent».', 'L13 · págs. 751, 967'),
    (2015.0, 'Fountoulakis: pese a la creencia extendida, «no hay datos» a favor del litio en la depresión bipolar; solo EMBOLDEN I es riguroso.', 'L14 · pág. 530'),
    (2015.6, 'Fountoulakis: los ensayos profilácticos antiguos son difíciles de interpretar; Prien 1973 pone en duda la prevención de la depresión.', 'L14 · pág. 556'),
    (2023.9, 'Consenso italiano: el litio debe ser la primera elección y tiene propiedades antisuicidas; su prescripción cae desde hace 20 años.', 'P302 · H'),
    (2025.4, 'Delphi, 100 psiquiatras italianos: consenso casi completo en el litio como primera elección y en la prevención de ambas polaridades.', 'P303 · H'),
    (2025.8, 'Revisión de 2025: mantener la litemia en el nivel terapéutico más bajo de cada paciente, con vigilancia estrecha.', 'P272 · H'),
]


def lithtime(n, part):
    it = new_page('Litio: la evidencia, de Cade a los ensayos pragmáticos', 'PARTE %s  ·  MONOGRAFÍA · LITIO I' % part,
                  tag_ok(f'E · P329–P340, P83, P88, P100, P101, con año de publicación | I · un solo carril, sin mezclar con guías ni opiniones | relación con pp. {pg_new("lithhist")}, {pg_new("lithguides")} y D01'), n)
    subtitle(it, 'Lo probado es antimaníaco y preventivo de la manía; en la depresión aguda y en el suicidio, los ensayos diseñados para ello no confirman lo esperado.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos, metaanálisis y redes, por año de publicación. Cifras tal como las da cada artículo.', RED, EVID,
         width=176, size=9.4, lead=11.6)
    return it


def lithguides(n, part):
    it = new_page('Litio: autorizaciones, guías y discurso (1970–2025)', 'PARTE %s  ·  MONOGRAFÍA · LITIO II' % part,
                  tag_ok(f'F · N11, N12 | G · N13, P91, P300 | H · L13 (2007), L14 (2015), P272, P302, P303, fechados | I · cada carril por separado | relación con pp. {pg_new("lithtime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'Las fichas apenas cambian en medio siglo; las guías lo mantienen en cabeza en todas las fases; los manuales y consensos defienden más de lo que los ensayos sostienen.')
    axis(it, 140)
    lane(it, 158, 470, 'Autorizaciones y guías', 'FDA, AEMPS, NICE, BAP y CANMAT.', TEAL, REG, width=164, size=9.2, lead=11.2, back=True)
    lane(it, 476, 790, 'Discurso de manuales y consensos', 'Opinión de experto fechada (H).', OCHRE, DISC, width=176, size=9.2, lead=11.2, back=True)
    return it


# ------------------------------------------------------------------ pliego B
LEV = [  # etiqueta, desde, hasta, color, clave, tipo
    ('FDA · manía o mixto', 0.8, 1.2, RED, 'N12 · 2022', 'bar'),
    ('FDA · mantenimiento', 0.8, 1.0, RED, 'N12 · 2022', 'bar'),
    ('AEMPS · Plenur', 0.5, 1.2, TEAL, 'N11 · 2024', 'bar'),
    ('AEMPS · mínima eficaz', 0.5, 0.8, TEAL, 'N11 · 2024', 'thin'),
    ('NICE · al empezar', 0.6, 0.8, BLUE, 'N13 · 2014', 'bar'),
    ('NICE · tras recaída', 0.8, 1.0, BLUE, 'N13 · 2014', 'bar'),
    ('Fountoulakis', 0.4, 1.2, OCHRE, 'L14 · pág. 466', 'bar'),
    ('BALANCE · protocolo', 0.4, 1.0, GRAY, 'P335 · 2010', 'bar'),
    ('VA · media alcanzada', 0.46, 0.54, GRAY, 'P101 · 2022', 'pts'),
]


def lithfile(n, part):
    it = new_page('Litio: la ficha, la litemia y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · LITIO III' % part,
                  tag_ok('F · N12 (fuente única de la ficha), N11 | G · N13, P91 | E · P88, P100, P101, P334–P336, P339, L13, L14 | I · litemia ≠ respuesta; una ficha no es una guía'), n)
    subtitle(it, 'Las fichas de la FDA y de la AEMPS describen el mismo ion con indicaciones, edades y litemias distintas; en depresión y suicidio, la opinión va por delante de los ensayos.')
    # ---- ficha FDA
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N12, rev. 10/2022)', accent=NAVY)
    rows = [
        ('Indicación', 'Monoterapia del trastorno bipolar I: episodio maníaco o mixto agudo y mantenimiento, desde los 7 años.'),
        ('Recuadro', 'La toxicidad depende de la litemia y aparece con valores cercanos a los terapéuticos; tóxica desde 1,5 mEq/L; '
                     'por encima de 3, convulsiones, coma y daño cerebral irreversible.'),
        ('Cinética', 'Absorción completa; Tmáx de 0,25 a 3 h (liberación inmediata) y de 2 a 6 h (prolongada); Vd 0,7–1 L/kg; '
                     'no se une a proteínas ni se metaboliza; el túbulo proximal reabsorbe el 80 % de lo filtrado; semivida de 18 a 36 h.'),
        ('Mecanismo', '«Desconocido» (sección 12.1).'),
        ('Muestra', 'A los 3 días, 12 h después de la última dosis, y tras cada cambio de dosis o de fármaco que interactúe.'),
        ('Riñón', 'Evitar con aclaramiento < 30 mL/min; entre 30 y 89, dosis menores y titulación lenta.'),
        ('Vigilancia', 'Función renal, tiroides (antes, a los 3 meses y cada 6–12 meses) y calcio; síndrome de Brugada; seudotumor cerebral.'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.3, lead=11.6, pad=4.2,
         where='lithfile-ficha', ymax=t1 - 8)
    # ---- litemia
    panel(it, 571, t0, 1141, t1, 'Litemia objetivo según la fuente (mmol/L = mEq/L)', accent=TEAL)
    xl, xb0, xb1 = 589, 722, 1010
    lo, hi = 0.2, 1.8

    def X(v):
        return xb0 + (xb1 - xb0) * (v - lo) / (hi - lo)
    top = t0 + 56
    pitch = 19.0
    ybot = top + len(LEV) * pitch - 8
    it.append(rect_top(X(1.5), top - 14, X(1.8), ybot, 0, fill=(0.98, 0.91, 0.90)))
    it.append(text(X(1.5) + 4, top - 18, 'tóxica ≥ 1,5 (N11, N12)', 'Roboto-Medium', 8.4, RED))
    for k, (lab, a, b, col, key, kind) in enumerate(LEV):
        yb = top + k * pitch
        it.append(text(xl, yb + 4, lab, 'Roboto-Medium', 9.4, INK))
        if kind == 'pts':
            dot(it, X(a), yb, 3.4, col)
            dot(it, X(b), yb, 3.4, col)
        else:
            hh = 3 if kind == 'thin' else 6
            it.append(rect_top(X(a), yb - hh, X(b), yb + hh, 2, fill=col))
        s = '%s–%s' % (('%g' % a).replace('.', ','), ('%g' % b).replace('.', ','))
        it.append(text(X(b) + 6, yb + 3.5, s, 'Roboto-Regular', 8.6, GRAY))
        it.append(text(1128 - sw(key, 'Roboto-Regular', 8.4), yb + 3.5, key, 'Roboto-Regular', 8.4, GRAY))
    base = ybot + 4
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = ('%.1f' % v).replace('.', ',')
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    para(it, 589, base + 28, 'Solo la FDA en mantenimiento y NICE tras una recaída coinciden (0,8–1,0). La ficha española '
         'admite de 0,5 a 0,8, que la FDA no recoge; NICE empieza por debajo. En el ensayo de suicidio la litemia media fue baja (P101).', 530, size=9.2, lead=12.2, color=INK)
    # ---- fichas frente a frente
    t2 = 416.0
    panel(it, 50, t2, 1141, 610, 'Las dos fichas frente a frente', accent=PURPLE)
    rows2 = [
        ['Autorización', 'EE. UU., 1970.', '10-mar-1970 en la ficha; 28-feb-1970 en la ficha de registro de CIMA.',
         'Dos fechas para una misma autorización dentro de la propia AEMPS.'],
        ['Indicaciones', 'Manía o mixto agudo y mantenimiento del TB-I, en monoterapia.',
         'Tratamiento y prevención de los episodios maniacodepresivos; coadyuvante en la depresión mayor resistente.',
         'Solo la ficha española recoge la potenciación antidepresiva.'],
        ['Edad', 'Desde los 7 años, tras el ensayo pediátrico (P339).', '«No hay experiencia en niños».',
         'El ensayo de 2015 no ha llegado a la ficha española (rev. 7/2024).'],
        ['Clase y cinética', '«Agente estabilizador del ánimo»; Tmáx de 2 a 6 h en liberación prolongada.',
         'ATC N05AN01, dentro de los antipsicóticos; Tmáx > 5 h; biodisponibilidad del 60 al 90 %; acción a los 5–7 días.',
         'El grupo ATC es una convención de clasificación, no una afirmación clínica.'],
    ]
    _tab(it, 68, t2 + 50, [118, 286, 376, 270], ['Aspecto', 'FDA · N12, 2022', 'AEMPS · Plenur, N11, 2024', 'Lectura (I)'], rows2,
         size=9.3, lead=11.6, pad=4.2, where='lithfile-fichas', ymax=602)
    # ---- discrepancias
    t3 = 622.0
    tq = card_row(it, [
        dict(title='Depresión bipolar aguda', pill='E · G', body=[
            'EMBOLDEN I, el único ensayo grande con placebo, no separó el litio del placebo (P336, 2010). Goodwin y Jamison lo llamaban '
            '«strong choice» en 2007 (L13, pág. 751); Fountoulakis no halla datos a favor en 2015 (L14, pág. 530); CANMAT 2018 lo '
            'mantiene en primera línea (P91).']),
        dict(title='Suicidio', pill='E', body=[
            'En 48 ECA, OR 0,13 (0,03–0,66) frente a placebo para el suicidio consumado (P100, 2013). El mayor ECA diseñado para ese '
            'fin, añadido al tratamiento habitual tras una conducta suicida o un ingreso para evitarla, se detuvo por futilidad: HR 1,10 (0,77–1,55) (P101, 2022). '
            'Población, litemia y desenlace no coinciden.']),
        dict(title='Prevención de la depresión', pill='E', body=[
            'En 2004, RR 0,72 (0,49–1,07), sin significación (P334). En 2014, con dos ensayos más, RR 0,78 (0,59–1,03) con efectos '
            'aleatorios y 0,73 (0,60–0,88) con fijos (P88). El resultado depende del modelo; la protección antimaníaca (RR 0,52) '
            'es firme en ambos.'])],
        t3, X3, where='lithfile', bsize=10.0, lead=13.6)
    if tq > 790:
        L.WARN.append('lithfile: tarjetas hasta %.0f' % tq)
    return it


NEW56 = [lithtime, lithguides, lithfile]
PLACE = [
    ('14', 'lithhist', lithtime),
    ('14', 'lithtime', lithguides),
    ('14', 'lithguides', lithfile),
]
