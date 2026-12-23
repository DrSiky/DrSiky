"""Atlas v5.16 · fármacos sin indicación en el TB y antiinflamatorios añadidos en la depresión bipolar (P1382–P1400, N79).

Dos láminas:

1. offlab26 (cap. 14, tras aedhist): antidepresivos (agomelatina, moclobemida, tianeptina, mianserina, reboxetina) y
   antipsicóticos (amisulprida, sulpirida, sertindol) sin el TB entre sus indicaciones en España (N79). Figura según el
   dato: línea de tiempo de los estudios en el TB, por diseño, tamaño y resultado (P1391–P1400), y el viraje de la
   moclobemida frente a la imipramina (P1393).
2. antiinf26 (cap. 16, tras eskbd): antiinflamatorios y antioxidantes añadidos en la depresión bipolar. Bosque con los
   metaanálisis (P1382, P1383) y los ensayos mayores (P1384–P1386), y los dos ensayos opuestos de pioglitazona (P1388,
   P1389).

El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new, GREEN  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow  # noqa: F401
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
from build_v3 import wrap
import pages153 as _P153
from pages177 import _mix  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _para(it, x, y, s, width, font='Roboto-Regular', size=8.4, col=INK, lead=None):
    lead = lead or size + 3.2
    for ln in wrap(s, font, size, width):
        it.append(text(x, y, ln, font, size, col))
        y += lead
    return y


def _f(v, d=2):
    return ('%.*f' % (d, v)).replace('.', ',').replace('-', '−')


# ================================================================== fármacos sin indicación en el TB
# (fila, año, n, diseño: 'eca' | 'abierto', resultado: 'pos' | 'nulo' | 'viraje' | 'pc', etiqueta, polo)
OFF = [  # (fila, año, n, diseño, resultado, etiqueta, clave, posición de la etiqueta)
    ('Mianserina', 1977, 13, 'abierto', 'viraje', '6 de 10 con manía en 3 meses', 'P1395', 'r'),
    ('Sulpirida', 1989, 8, 'abierto', 'pos', 'manía: 8 de 8 responden', 'P1400', 'a'),
    ('Sulpirida', 1993, 30, 'eca', 'pos', 'L-sulpirida = amitriptilina', 'P1399', 'b'),
    ('Moclobemida', 2001, 156, 'eca', 'pos', '= imipramina; menos viraje', 'P1393', 'r'),
    ('Amisulprida', 2005, 20, 'abierto', 'pos', 'manía: mejora la YMRS', 'P1398', 'A'),
    ('Agomelatina', 2007, 21, 'abierto', 'pos', '81 % de respuesta', 'P1392', 'A'),
    ('Amisulprida', 2008, 123, 'abierto', 'nulo', '72,6 % = 65,5 % con haloperidol', 'P1396', 'b'),
    ('Agomelatina', 2016, 344, 'eca', 'nulo', 'sin diferencias a 8 y 52 semanas', 'P1391', 'R'),
    ('Tianeptina', 2019, 69, 'eca', 'nulo', 'mantenimiento: sin diferencias', 'P1394', 'l'),
    ('Amisulprida', 2022, 337, 'eca', 'pc', 'no racémica: TE 0,31 y 0,29', 'P1397', 'R'),
]
ROWS = ['Mianserina', 'Moclobemida', 'Agomelatina', 'Tianeptina', 'Sulpirida', 'Amisulprida']
RCOL = {'pos': TEAL, 'nulo': GRAY, 'viraje': RED, 'pc': OCHRE}


def _fig_offlab(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Estudios en el TB por año, diseño y tamaño (P1391–P1400)')
    lx, rx = x0 + 92, x1 - 8
    y0, step = t0 + 34, 30.0
    lo, hi = 1975, 2025

    def X(yr):
        return lx + (yr - lo) / float(hi - lo) * (rx - lx)
    ybot = y0 + step * (len(ROWS) - 1) + 16
    for yr in range(1975, 2026, 10):
        it.append(line_top(X(yr), y0 - 14, X(yr), ybot, stroke=LINE, lw=0.5))
        ctext(it, X(yr), ybot + 12, str(yr), 'Roboto-Regular', 8.0, GRAY)
    for k, r in enumerate(ROWS):
        yy = y0 + k * step
        col = TEAL if k < 4 else NAVY
        it.append(text(x0, yy + 3, r, 'Roboto-Medium', 8.6, col))
        it.append(line_top(lx, yy, rx, yy, stroke=_mix(LINE, 0.7), lw=0.4))
    it.append(line_top(x0, y0 + 3.5 * step, rx, y0 + 3.5 * step, stroke=GRAY, lw=0.6, dash=[3, 2]))
    for row, yr, n, des, res, lab, key, pos in OFF:
        yy = y0 + ROWS.index(row) * step
        r = 3.2 + 7.0 * (n / 344.0) ** 0.5
        col = RCOL[res]
        if des == 'eca':
            dot(it, X(yr), yy, r, col)
        else:
            dot(it, X(yr), yy, r, WHITE, stroke=col, lw=1.6)
        lb = '%s · n %d' % (lab, n)
        w = sw(lb, 'Roboto-Regular', 7.4)
        up, dn = yy - r - 2.5, yy + r + 8.5
        tx, ty = {'r': (X(yr) + r + 4, yy + 2.6), 'l': (X(yr) - r - 4 - w, yy + 2.6), 'a': (X(yr) - 4, up),
                  'A': (X(yr) + 4 - w, up), 'b': (X(yr) - 4, dn), 'R': (rx - w, up)}[pos]
        it.append(text(tx, ty, lb, 'Roboto-Regular', 7.4, INK))
    # leyenda
    ly = ybot + 30
    dot(it, x0 + 6, ly - 3, 4.5, GRAY)
    it.append(text(x0 + 15, ly, 'doble ciego', 'Roboto-Regular', 7.8, INK))
    dot(it, x0 + 86, ly - 3, 4.5, WHITE, stroke=GRAY, lw=1.6)
    it.append(text(x0 + 95, ly, 'abierto (2008: aleatorizado)', 'Roboto-Regular', 7.8, INK))
    lx2 = x0 + 250
    for k, (lab, c) in enumerate((('favorable', TEAL), ('sin diferencias', GRAY), ('prueba de concepto', OCHRE),
                                  ('viraje', RED))):
        xx = lx2 + k * 88
        dot(it, xx, ly - 3, 4.0, c)
        it.append(text(xx + 8, ly, lab, 'Roboto-Regular', 7.8, INK))
    _para(it, x0, ly + 16, 'Filas verdes, antidepresivos; azules, antipsicóticos. Área proporcional a n. Comparadores: amitriptilina (1993), imipramina (2001), haloperidol con valproato '
          '(2008); el resto, placebo o sin control. La reboxetina y el sertindol no tienen estudios en el TB en esta serie.',
          x1 - x0, size=7.8, col=GRAY, lead=10.4)
    # viraje
    y = ly + 52
    _head(it, x0, y, 'Retirados por síntomas maníacos, depresión bipolar, 8 semanas (P1393, 2001)')
    y += 14
    a0, a1 = x0 + 150, x0 + 470

    def B(v):
        return a0 + v / 12.0 * (a1 - a0)
    for k, (lab, v, c) in enumerate((('Moclobemida', 3.7, TEAL), ('Imipramina', 11.0, RED))):
        yy = y + k * 20
        it.append(text(x0 + 4, yy + 11, lab, 'Roboto-Regular', 8.4, INK))
        it.append(rect_top(a0, yy + 2, B(v), yy + 14, 2, fill=_mix(c, 0.55), stroke=c, lw=0.8))
        it.append(text(B(v) + 6, yy + 11, _f(v, 1) + ' %', 'Roboto-Medium', 8.4, c))
    it.append(text(a1 + 22, y + 11, '2 frente a 6 pacientes;', 'Roboto-Regular', 7.8, GRAY))
    it.append(text(a1 + 22, y + 23, 'diferencia no significativa', 'Roboto-Regular', 7.8, GRAY))
    return y + 44


def offlab26(n, part):
    _sync()
    return _lamf(
        n, part, 'Sin indicación en el TB: agomelatina, amisulprida y otros (1977–2022)',
        'MONOGRAFÍAS · SIN INDICACIÓN',
        'E · P1391, P1393, P1394, P1397, P1399 (ECA); P1392, P1395, P1396, P1398, P1400 (abiertos) | F · N79 (CIMA, 15-dic-2026) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('ssritime'), pg_new('lumabd')),
        'Ocho fármacos de uso psiquiátrico sin el TB en su ficha española: sus estudios en el TB son pocos, pequeños o '
        'negativos, y ninguno se replicó.',
        'Ficha, ensayos y estado',
        [('Fichas', 'Agomelatina, moclobemida, tianeptina, mianserina y reboxetina: depresión mayor. Amisulprida y sertindol: '
                    'esquizofrenia. Sulpirida: depresión psicótica o resistente, vértigo y psicosis (N79, 2019–2025).'),
         ('Agomelatina', 'Añadida a litio o valpromida, 81 % de respuesta en 21 abiertos (P1392, 2007); en el ECA, 172 frente a '
                         '172, sin diferencias a 8 ni a 52 semanas (P1391, 2016). Su ficha pide precaución en el TB.'),
         ('Moclobemida', 'Frente a imipramina en 156 pacientes, igual eficacia: HAMD de 23,0 a 13,1 frente a 22,5 a 9,5; menos '
                         'efectos anticolinérgicos (P1393, 2001).'),
         ('Tianeptina', 'De 161 en fase abierta, 69 respondedores aleatorizados: sin diferencias en el tiempo hasta un episodio '
                        'a 24 semanas (P1394, 2019).'),
         ('Amisulprida', 'Dos estudios abiertos en la manía (P1398, 2005; P1396, 2008). La forma no racémica, 85:15, 5-HT7 y D2: '
                         'TE 0,31 y 0,29 en el TB I deprimido, p 0,054 en el análisis principal (P1397, 2022).'),
         ('Estado', 'Sin probar. Un ECA negativo por fármaco, o ninguno; la amisulprida no racémica es una prueba de concepto '
                    'que pide confirmación.', ESTADO['Sin probar'])],
        'Línea de tiempo de los estudios y viraje (P1391–P1400)', _fig_offlab,
        [dict(title='Mianserina y sulpirida', pill='E5 · P1395, P1400', body=[
            'Mianserina en 13 pacientes antes mantenidos con litio: 6 de 10 con manía en 3 meses (1977). Sulpirida en la manía: 8 de 8 sin otro '
            'antipsicótico (1989). Ambas, series sin control.']),
         dict(title='Sertindol y reboxetina', pill='F · N79', body=[
            'El sertindol queda, por su seguridad cardiovascular, para intolerantes al menos a otro antipsicótico. La reboxetina '
            'se autoriza en la depresión mayor aguda y en su mantenimiento.']),
         dict(title='Lectura', pill='I', body=[
            'Ningún ECA con placebo fue positivo: la amisulprida no racémica quedó en p 0,054; la moclobemida y la L-sulpirida '
            'solo se compararon con tricíclicos. ISRS, p. %d; lumateperona, p. %d.' % (pg_new('ssritime'), pg_new('lumabd'))])],
        'offlab26', fs=10.4)


# ================================================================== antiinflamatorios añadidos en la depresión bipolar
POOL = [  # (etiqueta, estimación, li, ls, color, texto)
    ('Antiinflamatorios, 8 ECA · n 312 (P1382, 2016)', -0.40, -0.65, -0.14, PURPLE, '−0,40 (−0,65 a −0,14) · I² 14 %'),
    ('N-acetilcisteína, red (P1383, 2023)', -0.65, -0.99, -0.31, TEAL, '−0,65 (−0,99 a −0,31)'),
]
TRIALS = [  # diferencia frente a placebo en puntos de escala (negativo: a favor del fármaco)
    ('NAC 24 sem., MADRS · n 75 (P1384, 2008)', -8.05, -13.16, -2.95, TEAL, '−8,05 (−13,16 a −2,95)'),
    ('NAC 20 sem., MADRS · n 80 (P1385, 2019)', 0.5, -7.0, 5.9, TEAL, '0,5 (−7,0 a 5,9)'),
    ('Minociclina, HAMD · n 266 (P1386, 2020)', 1.48, -0.41, 3.36, OCHRE, '1,48 (−0,41 a 3,36)'),
    ('Celecoxib, HAMD · n 266 (P1386, 2020)', -0.74, -2.61, 1.14, RED, '−0,74 (−2,61 a 1,14)'),
]


def _forest(it, x0, y, x1, rows, lo, hi, ticks, unit, lw_lab=230):
    a0, a1 = x0 + lw_lab, x1 - 120

    def X(v):
        return a0 + (v - lo) / float(hi - lo) * (a1 - a0)
    h = 18.0
    top = y
    for k, (lab, est, li, ls, col, s) in enumerate(rows):
        yy = y + k * h
        it.append(text(x0, yy + 3, lab, 'Roboto-Regular', 8.0, INK))
        it.append(line_top(X(li), yy, X(ls), yy, stroke=col, lw=1.6))
        dot(it, X(est), yy, 3.8, col)
        it.append(text(a1 + 8, yy + 3, s, 'Roboto-Medium', 7.8, col))
    bot = y + (len(rows) - 1) * h + 10
    it.append(line_top(X(0), top - 10, X(0), bot, stroke=INK, lw=0.8))
    it.append(line_top(a0, bot, a1, bot, stroke=GRAY, lw=0.6))
    for v in ticks:
        ctext(it, X(v), bot + 11, _f(v, 1 if abs(v) < 2 else 0), 'Roboto-Regular', 7.6, GRAY)
    it.append(text(a0, bot + 23, '← a favor del fármaco', 'Roboto-Regular', 7.6, GRAY))
    s = unit
    it.append(text(a1 - sw(s, 'Roboto-Regular', 7.6), bot + 23, s, 'Roboto-Regular', 7.6, GRAY))
    return bot + 23


def _fig_antiinf(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Metaanálisis: diferencia de medias estandarizada frente a placebo')
    y = _forest(it, x0, t0 + 24, x1, POOL, -1.2, 0.4, (-1.0, -0.5, 0.0), 'DME')
    _para(it, x0, y + 14, 'Omega-3 en la depresión bipolar: g 0,34, p 0,029, 5 conjuntos con 291 pacientes; los estudios '
          'pequeños daban efectos mayores (P1390, 2012). En la red, el CoQ10 dio respuesta OR 18,85 (2,63–135,00) (P1383).',
          x1 - x0, size=7.8, col=GRAY, lead=10.4)
    y += 50
    _head(it, x0, y, 'Ensayos mayores: diferencia frente a placebo en puntos de escala')
    y = _forest(it, x0, y + 22, x1, TRIALS, -14, 7, (-12, -6, 0, 6), 'puntos')
    _para(it, x0, y + 14, 'P1386 es factorial 2×2: efecto principal de cada fármaco; los dos intervalos incluyen el cero. En '
          'P1385 respondió al placebo el 55,6 %.', x1 - x0, size=7.8, col=GRAY, lead=10.4)
    # pioglitazona
    y += 46
    _head(it, x0, y, 'Pioglitazona: dos ensayos de signo opuesto')
    y += 10
    bw = (x1 - x0 - 24) / 2
    _box(it, x0, y, x0 + bw, y + 44, ['Con litio, 6 semanas · n 44 (P1388, 2015)', 'HDRS mejor que con placebo',
                                      'desde la semana 2'], _mix(TEAL, 0.08), TEAL, 8.0)
    _box(it, x1 - bw, y, x1, y + 44, ['Con tratamiento libre, 8 semanas · n 37 (P1389, 2019)', 'IDS-C30 −6,59 frente a −11,63',
                                      'con placebo; p 0,056'], _mix(RED, 0.08), RED, 8.0)
    return y + 46


def antiinf26(n, part):
    _sync()
    return _lamf(
        n, part, 'Antiinflamatorios añadidos en la depresión bipolar (2008–2023)',
        'RESISTENCIA · COADYUVANTES',
        'E · P1382 (2016), P1383 (2023), P1390 (2012), metaanálisis; P1384–P1389, ECA | H · hipótesis inflamatoria | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('psico22'), pg_new('trbd22')),
        'Los metaanálisis de ensayos pequeños dan un efecto moderado; los ensayos mayores de N-acetilcisteína, minociclina y '
        'celecoxib no separaron del placebo.',
        'Hipótesis, síntesis y ensayos',
        [('Hipótesis', 'La inflamación interviene en el riesgo, la fisiopatología y la progresión de los trastornos del ánimo; de '
                       'ahí probar fármacos antiinflamatorios como coadyuvantes (P1382, 2016).'),
         ('2016', 'Ocho ECA con 312 pacientes (AINE 53, omega-3 140, NAC 76, pioglitazona 44): DME −0,40, I² 14 %, sin '
                  'viraje; búsqueda hasta mayo de 2015 (P1382).'),
         ('2023', 'En red, la NAC superó al placebo en puntuación, respuesta (OR 3,42) y remisión (OR 4,94; 1,03–41,38); los AINE, '
                  'solo en remisión (OR 3,93) (P1383).'),
         ('Ensayos', 'NAC en mantenimiento: −8,05 en la MADRS (P1384, 2008). En depresión aguda, NAC sin efecto (P1385, 2019) '
                     'y, en 266 pacientes, minociclina y celecoxib tampoco (P1386, 2020).'),
         ('Estado', 'Sin diferencias en los ensayos mayores. El efecto agrupado procede de ensayos pequeños e intervalos muy '
                    'anchos; ninguno tiene indicación en el TB.', ESTADO['Sin diferencias'])],
        'Bosque de metaanálisis y ensayos; pioglitazona (P1382–P1390)', _fig_antiinf,
        [dict(title='Minociclina con aspirina', pill='E3 · P1387', body=[
            'Ensayo adaptativo 2×2 de 6 semanas, 95 analizados: respuesta OR 2,93 con las dos frente a doble placebo (p unilateral '
            '0,034); efecto principal de la aspirina, OR 3,67.']),
         dict(title='Qué cambia con el tamaño', pill='I', body=[
            'La NAC pasó de −8,05 puntos en 75 pacientes de mantenimiento a 0,5 en 80 con depresión aguda. El ensayo mayor, '
            'en Pakistán, con 266, fue negativo para los dos fármacos.']),
         dict(title='Lectura', pill='I', body=[
            'Hipótesis mecanicista con apoyo empírico inconstante: no es una pauta. Los nutracéuticos en red, en la p. %d; los '
            'ensayos con dos fracasos previos, en la p. %d.' % (pg_new('psico22'), pg_new('trbd22'))])],
        'antiinf26', fs=10.4)


PLACE = [('14', 'aedhist', offlab26), ('16', 'eskbd', antiinf26)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True   # remisiones ya en la paginación final
