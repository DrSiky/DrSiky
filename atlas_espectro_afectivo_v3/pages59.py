"""Atlas v4.0 · lote 14 · monografía de la oxcarbazepina (tres láminas, patrón de la asenapina, del litio, de la lamotrigina y
de la quetiapina).

OXCARBAZEPINA I (oxctime): carril de la evidencia, 1980–2026, por año de publicación (escala propia, porque los primeros datos
son de 1983).
OXCARBAZEPINA II (oxcguides): autorizaciones y guías; discurso fechado de manuales.
OXCARBAZEPINA III (oxcfile): ficha de fuente única (FDA, N23), cifras de seguridad según la fuente, las dos fichas frente a
frente (FDA y AEMPS) y tres discrepancias. No hay receptorama: las dos fichas declaran que la oxcarbazepina y su metabolito
activo no se unen de forma significativa a receptores de neurotransmisores.

Fuentes en refs59 (P365–P377, N22–N23) y claves ya existentes (P89, N13, L13, L14). Datos verificados en PubMed, en DailyMed, en
CIMA y en NICE el 1-dic-2026. Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento regulatorio;
G = guía; I = lectura del atlas. No prescriptivo.
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, RED
from pages54 import _tab

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ escala temporal lineal, 1980–2026
TX0, TX1 = 196.0, 1128.0
Y0, Y1 = 1979.5, 2026.5
GRID = tuple(range(1980, 2027))


def tx(y):
    return TX0 + (y - Y0) * (TX1 - TX0) / (Y1 - Y0)


def axis(it, top):
    it.append(line_top(TX0, top, TX1, top, stroke=INK, lw=0.9))
    for y in GRID:
        lab = y % 4 == 0
        it.append(line_top(tx(y), top - (4 if lab else 2), tx(y), top + (4 if lab else 2), stroke=INK, lw=0.9))
        if lab:
            s = '%d' % y
            it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
    it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
    it.append(text(66, top + 16, '1980–2026', 'Roboto-Regular', 8.8, GRAY))


def lane(it, t0, t1, label, sub, col, events, width=170, size=9.2, lead=11.2):
    """Carril con eventos (año, texto, clave): primero la posición más cercana a su año que quepa en el carril."""
    it.append(rect_top(50, t0, 1141, t1, 8, fill=WHITE, stroke=LINE, lw=0.9))
    it.append(rect_top(50, t0, 55, t1, 2, fill=col))
    yy = para(it, 66, t0 + 24, label, 116, size=12.5, color=NAVY, lead=15, font='Roboto-Bold')
    para(it, 66, yy + 4, sub, 116, size=8.8, color=GRAY, lead=11.4)
    for y in GRID:
        if y % 2 == 0:
            it.append(line_top(tx(y), t0 + 8, tx(y), t1 - 8, stroke=(0.92, 0.91, 0.88), lw=0.6))
    placed = []
    need = t0
    shifts = (0, 12, 24, 36, 48, 60, 72, 96, 120, 150, 180, 210, 250, 300) + tuple(-d for d in range(30, 760, 30))
    for ev in sorted(events, key=lambda e: e[0]):
        y, s, key = ev[0], ev[1], ev[2]
        x = tx(y)
        lines = wrap(s, 'Roboto-Regular', size, width - 8)
        h = 13 + len(lines) * lead + 2
        best = None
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
    (1983.6, 'Diseño ABA doble ciego con placebo: siete tandas en seis pacientes con manía aguda; mejoría con oxcarbazepina, '
             'como con valproato y no con diazepam.', 'P365'),
    (1985.4, 'El grupo de Múnich resume: efecto antimaníaco agudo «de forma similar» al de la carbamazepina.', 'P366'),
    (2002.9, 'Abierto, en fases con y sin fármaco, 12 pacientes: respuesta en 4 (33 %); la mitad salió antes de tiempo.', 'P377'),
    (2006.5, 'Manía o episodio mixto de 7 a 18 años, 116 aleatorizados, 7 semanas: YMRS −10,90 frente a −9,79, sin diferencia; '
             'abandono por efectos adversos 19 frente a 4 %.', 'P367'),
    (2007.4, 'Hipomanía, 30 pacientes, simple ciego, 8 semanas, frente a divalproato: YMRS −63,8 frente a −79,0 %, sin '
             'diferencia.', 'P368'),
    (2008.1, 'Cochrane, mantenimiento: dos ECA cuyos datos no pudieron extraerse; no hay base para orientar su uso.', 'P370'),
    (2008.4, '55 pacientes en remisión con litio, 52 semanas, añadida frente a placebo: recurrencia 38,5 frente a 58,6 % '
             '(p = 0,135); solo la impulsividad separó (p = 0,044).', 'P369'),
    (2009.0, '52 pacientes con síntomas residuales con litio, 8 semanas: mejoró más que la carbamazepina añadida en las cinco '
             'escalas. Sin placebo.', 'P372'),
    (2009.3, 'Manía, 60 pacientes, 12 semanas, doble ciego frente a divalproato: remisión 80 frente a 90 %, sin diferencia; '
             'efectos adversos 30 frente a 66,7 %.', 'P371'),
    (2011.2, 'Revisión de 35 ECA de manía: los datos de la oxcarbazepina no son concluyentes; los anticonvulsivos no forman '
             'una clase.', 'P373'),
    (2011.9, 'Cochrane, episodios agudos: 7 estudios, 368 pacientes, calidad baja; ningún ensayo con placebo en adultos.', 'P374'),
    (2012.3, 'Índice de polaridad: no puede calcularse con fiabilidad porque su ensayo de mantenimiento fracasó.', 'P89'),
    (2022.3, 'Manía, 6 semanas, doble ciego frente a valproato: sin diferencia en la YMRS ni en los efectos adversos.', 'P375'),
    (2025.1, 'Metaanálisis en red de la manía juvenil, 18 ensayos, 2.844 pacientes: ningún eutimizante superó al placebo; la '
             'oxcarbazepina, más abandonos por efectos adversos.', 'P376'),
]
REG = [
    (2000.0, 'FDA: Trileptal aprobado en 2000, solo en crisis de inicio parcial.', 'N23'),
    (2000.4, 'España: Trileptal autorizado el 22 de mayo, en crisis parciales; nunca en el trastorno bipolar.', 'N22'),
    (2014.7, 'NICE: no figura entre las opciones para la manía, la depresión bipolar ni el tratamiento a largo plazo.', 'N13'),
    (2017.5, 'AEMPS: renovación de la autorización el 12 de julio.', 'N22'),
    (2025.7, 'FDA, 9/2025: cambio en la administración (2.8). Indicación: crisis parciales desde los 2 años, añadida, y desde '
             'los 4, en monoterapia.', 'N23'),
    (2025.8, 'AEMPS, texto de octubre: crisis parciales en adultos y desde los 6 años. Sin indicación psiquiátrica.', 'N22'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: ensayos abiertos alemanes de 2 semanas en los años ochenta; equivalente a haloperidol a 42 mg/día; '
             'sin placebo, conclusiones «tentativas».', 'L13 · págs. 734–735'),
    (2007.2, 'Goodwin y Jamison: falta aún un ensayo con placebo de potencia suficiente en la manía.', 'L13 · pág. 735'),
    (2007.4, 'Goodwin y Jamison: sin ensayos aleatorizados en la depresión bipolar; dos estudios abiertos.', 'L13 · pág. 763'),
    (2007.6, 'Goodwin y Jamison: sin agranulocitosis ni anemia aplásica; dosis eficaces de un tercio a la mitad mayores; '
             'quizá más hiponatremia que con carbamazepina.', 'L13 · págs. 734, 810'),
    (2007.8, 'Goodwin y Jamison: «no ha habido ensayos controlados de profilaxis».', 'L13 · pág. 831'),
    (2008.0, 'Goodwin y Jamison: el ensayo pediátrico, negativo; respuesta 42 frente a 26 %, con abandonos del 19 %.', 'L13 · pág. 927'),
    (2015.0, 'Fountoulakis: manía en monoterapia, grado C; añadida al litio en manía y en depresión, grado B; mantenimiento '
             'añadida al litio, negativo.', 'L14 · págs. 471–476'),
    (2015.3, 'Fountoulakis: la evidencia en la manía es insuficiente, aunque haya datos positivos.', 'L14 · pág. 528'),
    (2015.6, 'Fountoulakis: en la depresión con litio es «apropiado» añadir lamotrigina u oxcarbazepina.', 'L14 · págs. 546, 551'),
    (2015.9, 'Fountoulakis: el mantenimiento añadido al litio, sin diferencia; solo la impulsividad.', 'L14 · págs. 574, 579'),
]


def oxctime(n, part):
    it = new_page('Oxcarbazepina: la evidencia, de Múnich a los metaanálisis', 'PARTE %s  ·  MONOGRAFÍA · OXCARBAZEPINA I' % part,
                  tag_ok(f'E · P365–P377, P89, con año de publicación | I · un solo carril, sin guías ni opiniones | relación con pp. {pg_new("oxcguides")}, {pg_new("oxcfile")} y {pg_new("quettime")}'), n)
    subtitle(it, 'Cuarenta años de uso y ningún ensayo con placebo positivo en el trastorno bipolar: el único, en la manía juvenil, '
                 'fue negativo; el resto son comparativos pequeños.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos y revisiones, por año de publicación. Cifras tal como las da cada artículo.', RED,
         EVID, width=196, size=9.2, lead=11.2)
    return it


def oxcguides(n, part):
    it = new_page('Oxcarbazepina: autorizaciones, guías y discurso (1983–2025)', 'PARTE %s  ·  MONOGRAFÍA · OXCARBAZEPINA II' % part,
                  tag_ok(f'F · N22, N23 | G · N13 | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("oxctime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'Ninguna agencia la ha autorizado en el trastorno bipolar. Su lugar en la clínica procede de los manuales y de la '
                 'analogía con la carbamazepina, no de un expediente regulatorio.')
    axis(it, 140)
    lane(it, 158, 380, 'Autorizaciones y guías', 'FDA, AEMPS y NICE.', TEAL, REG, width=196, size=9.0, lead=10.9)
    lane(it, 386, 790, 'Discurso de manuales', 'Opinión de experto fechada (H).', OCHRE, DISC, width=186)
    return it


# ------------------------------------------------------------------ lámina III
SAFE = [  # etiqueta, valor (%), valor de comparación o None, fuente
    ('Sodio < 125 mmol/L, ensayos de epilepsia', 2.5, None, 'N23 · 38/1.524'),
    ('Sodio < 125 mmol/L, «hasta»', 2.7, None, 'N22'),
    ('Abandono por efectos adversos, epilepsia', 23, None, 'N23 · 1.537 adultos'),
    ('Abandono por efectos adversos, TB juvenil', 19, 4, 'P367 · comparador, placebo'),
    ('Hipersensibilidad cruzada con carbamazepina', 30, None, 'N23, L13 · 25–30'),
    ('Pequeño para la edad gestacional', 15.2, 10.9, 'N22 · comparador, epilepsia sin fármaco'),
]


def oxcfile(n, part):
    it = new_page('Oxcarbazepina: la ficha, la seguridad y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · OXCARBAZEPINA III' % part,
                  tag_ok('F · N23 (fuente única de la ficha), N22 | E · P367–P376, L13, L14 | I · sin receptorama: las fichas no describen unión a receptores'), n)
    subtitle(it, 'Las dos fichas son de un antiepiléptico. Lo psiquiátrico queda fuera de ellas; lo que sí comparten es el sodio, '
                 'la piel, los anticonceptivos y la hipersensibilidad cruzada con la carbamazepina.')
    # ---- ficha FDA
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N23; 9/2025)', accent=NAVY)
    rows = [
        ('Indicación', 'Crisis de inicio parcial: monoterapia o añadida en adultos; monoterapia desde 4 años y añadida desde 2. '
                       'Ninguna indicación psiquiátrica.'),
        ('Dosis', 'Añadida, 600 mg/día en dos tomas, máximo recomendado 1.200; con 2.400 mg/día la mayoría no toleró los efectos '
                  'centrales.'),
        ('Avisos', 'Hiponatremia; anafilaxia y angioedema; hipersensibilidad cruzada con carbamazepina (25–30 %); SJS/NET y '
                   'HLA-B*1502; suicidalidad de los antiepilépticos (RR 1,8); DRESS; hematológicos.'),
        ('Interacción', 'Inhibe CYP2C19 (fenitoína hasta +40 %); induce CYP3A4/5: etinilestradiol −48 a −52 %, levonorgestrel '
                        '−32 a −52 %. La carbamazepina baja el metabolito un 40 %.'),
        ('Cinética', 'Actúa sobre todo por el metabolito MHD (70 % del plasma). Semivida de 2 h (fármaco) y 9 h (MHD); 19 h si '
                     'aclaramiento < 30 mL/min. Sin autoinducción.'),
        ('Mecanismo', 'Bloqueo de canales de sodio dependientes de voltaje; quizá potasio y calcio. Sin interacción significativa '
                      'con receptores.'),
    ]
    _tab(it, 68, t0 + 52, [76, 398], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.6,
         where='oxcfile-ficha', ymax=t1 - 8)
    # ---- seguridad según la fuente, barras horizontales 0–35 %
    panel(it, 571, t0, 1141, t1, 'Seguridad según la fuente (% de pacientes)', accent=PURPLE)
    xb0, xb1, vmax = 830, 1060, 35.0

    def X(v):
        return xb0 + (xb1 - xb0) * v / vmax
    top = t0 + 58
    dot(it, 830, top - 16, 3.4, PURPLE)
    it.append(text(837, top - 13, 'oxcarbazepina', 'Roboto-Regular', 8.4, INK))
    dot(it, 930, top - 16, 3.4, OCHRE)
    it.append(text(937, top - 13, 'comparador', 'Roboto-Regular', 8.4, INK))
    pitch = 31.0
    for k, (lab, v, c, src) in enumerate(SAFE):
        yb = top + 6 + k * pitch
        assert sw(lab, 'Roboto-Regular', 8.8) < 236, lab
        it.append(text(589, yb - 2, lab, 'Roboto-Regular', 8.8, INK))
        it.append(text(589, yb + 9, src, 'Roboto-Medium', 7.8, GRAY))
        it.append(rect_top(xb0, yb - 6, X(v), yb + 1, 1, fill=PURPLE))
        sv = ('%g' % v).replace('.', ',')
        if c is not None:
            it.append(rect_top(xb0, yb + 3, X(c), yb + 10, 1, fill=OCHRE))
            sv += ' / ' + ('%g' % c).replace('.', ',')
        it.append(text(X(max(v, c or 0)) + 6, yb + 2, sv, 'Roboto-Regular', 8.4, GRAY))
    base = top + 6 + len(SAFE) * pitch - 12
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 10, 20, 30):
        s = '%d' % v
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 13, s, 'Roboto-Regular', 8.4, GRAY))
    # ---- fichas frente a frente
    t2 = 416.0
    panel(it, 50, t2, 1141, 616, 'Las dos fichas frente a frente', accent=TEAL)
    rows2 = [
        ['Indicación', 'Crisis parciales; monoterapia desde 4 años, añadida desde 2.',
         'Crisis parciales; monoterapia o combinada en adultos y desde 6 años.', 'Ninguna incluye el trastorno bipolar.'],
        ['Hiponatremia', '2,5 % (38/1.524) con sodio < 125 en 14 ensayos; considerar medirlo en el mantenimiento.',
         'Hasta 2,7 %; en riesgo, sodio basal, a las 2 semanas y mensual los 3 primeros meses.',
         'La AEMPS fija un calendario; la FDA, no.'],
        ['Genética HLA', 'B*1502: considerar el genotipado en ascendencias de riesgo; evitar si es positivo, salvo beneficio claro.',
         'B*1502 y, además, A*3101, con datos insuficientes para pedirlo de rutina.', 'La AEMPS añade un alelo.'],
        ['Embarazo', 'Cohorte nórdica: malformaciones mayores, RR ajustado 1,09 frente a lamotrigina (1.313 embarazos).',
         'Sin aumento global (300–1000 embarazos); pequeño para la edad gestacional 15,2 frente a 10,9 %.',
         'Mismo origen nórdico, desenlaces distintos.'],
    ]
    _tab(it, 68, t2 + 50, [126, 312, 344, 268], ['Aspecto', 'FDA · N23, 9/2025', 'AEMPS · N22, 10/2025', 'Lectura (I)'], rows2,
         size=9.1, lead=11.3, pad=3.9, where='oxcfile-fichas', ymax=608)
    # ---- discrepancias
    t3 = 628.0
    tq = card_row(it, [
        dict(title='Manía en adultos', pill='E', body=[
            'No hay ensayo con placebo en adultos (P374). Los comparativos con valproato o divalproato (P368, P371, P375) no tienen '
            'potencia de no inferioridad, y el único con placebo, juvenil, fue negativo (P367), como confirma el metaanálisis '
            'de 2025 (P376).']),
        dict(title='La ventaja que se le atribuye', pill='E · F', body=[
            'Frente a la carbamazepina tiene menos interacciones y no se asocia a agranulocitosis (L13, pág. 810), pero quizá da más '
            'hiponatremia (L13, pág. 734). La ventaja es farmacocinética; la eficacia no se hereda: los anticonvulsivos no son '
            'una clase (P373).']),
        dict(title='Errores de fuente', pill='I', body=[
            'Fountoulakis da el divalproato por superior a la oxcarbazepina (L14, pág. 509) y luego llama «fallido» al mismo '
            'ensayo (pág. 510); el artículo describe eficacia comparable (P371). Goodwin y Jamison sitúan el ensayo juvenil en 6 '
            'semanas (pág. 927); fueron 7 (P367).'])],
        t3, X3, where='oxcfile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('oxcfile: tarjetas hasta %.0f' % tq)
    return it


NEW59 = [oxctime, oxcguides, oxcfile]
PLACE = [
    ('14', 'quetfile', oxctime),
    ('14', 'oxctime', oxcguides),
    ('14', 'oxcguides', oxcfile),
]
