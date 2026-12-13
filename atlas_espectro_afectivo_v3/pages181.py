"""Atlas v5.02 · subtipos clínicos del TB y carga poligénica (P1269–P1277, con P106 y P110).

Siete láminas en el cap. 10, tras el GWAS caso-caso de TB frente a depresión (pana25): heredabilidad, CNV y
esquizoafectivo (P110, 2017; P1270 y P1277, 2019), TB I frente a TB II con MiXeR (P1274, P1275, 2022), el gradiente
de la carga de esquizofrenia según la psicosis (P1269, 2018), la psicosis maníaca frente a la depresiva (P1271, 2018),
varias puntuaciones poligénicas frente a los subfenotipos (P1272, 2020), las dimensiones sintomáticas
transdiagnósticas (P1276, 2023) y la carga bipolar en la depresión mayor (P1273, 2014).

Figuras según el dato: diagrama de puntos de −log10 p con umbral corregido, barras de poligenicidad con pesas de rg,
columnas escalonadas con IC, franjas de medias estandarizadas, cuatro bosques pequeños, matriz de burbujas con
réplica y líneas de OR a lo largo de umbrales. El estado lo asigna el atlas (I).
"""
from math import log10
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _logx, _n  # noqa: F401

PG = None
POS = {}
TAGS = 'GENÉTICA · SUBTIPOS'
TAGP = 'GENÉTICA · PSICOSIS'
TAGD = 'GENÉTICA · DIMENSIONES'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _sub(it, x, y, s):
    it.append(text(x, y, s, 'Roboto-Bold', 9.0, NAVY))


def _sq(it, x, y, r, col, full=True):
    it.append(rect_top(x - r, y - r, x + r, y + r, 1, fill=col if full else WHITE, stroke=col, lw=1.6))


# ================================================================== Charney 2017 y 2019: heredabilidad, CNV y esquizoafectivo
_CNV = [('TB I con psicosis frente a TB I sin ella', None, 0.005),
        ('Esquizoafectivo frente a TB I sin psicosis', 0.0004, 3.9e-5),
        ('Esquizoafectivo frente a TB I con psicosis', 0.0007, 0.004),
        ('Esquizoafectivo frente a TB II', 0.0007, None),
        ('Esquizoafectivo frente a TB I', 0.0003, None),
        ('Esquizoafectivo frente a controles', 0.001, None)]


def _fig_char(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Heredabilidad por SNP y correlación genética entre subtipos (P110, 2017)')
    y = t0 + 30
    g0 = x0 + 120
    X = _scale(g0, g0 + 300, 0, 0.4)
    for lab, v, col in (('TB I', 0.35, PURPLE), ('TB II', 0.25, TEAL)):
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.6, INK)
        it.append(rect_top(g0, y - 8, X(v), y + 8, 2, fill=_mix(col, 0.7), stroke=col, lw=0.5))
        it.append(text(X(v) + 6, y + 3, 'h² SNP = %s' % _f(v, 2), 'Roboto-Medium', 8.2, col))
        y += 24
    it.append(text(g0, y + 2, 'Diferencia p = 0,02 (6.447 casos y 12.639 controles del ICCBD).', 'Roboto-Regular',
                   7.8, GRAY))
    # rg
    bx = x1 - 150
    it.append(rect_top(bx, t0 + 18, x1, t0 + 76, 4, fill=_mix(NAVY, 0.06), stroke=NAVY, lw=0.6))
    ctext(it, bx + 75, t0 + 34, 'rg TB I · TB II', 'Roboto-Bold', 8.4, NAVY)
    ctext(it, bx + 75, t0 + 52, '0,78 entre cohortes puras', 'Roboto-Medium', 8.0, INK)
    ctext(it, bx + 75, t0 + 67, '0,97 entre cohortes mixtas', 'Roboto-Regular', 8.0, GRAY)
    # puntos −log10 p
    y += 30
    _sub(it, x0, y, 'CNV raras frente a carga poligénica de esquizofrenia (P1270, 2019; −log10 p)')
    y += 8
    g0, g1 = x0 + 250, x1 - 20
    L = _scale(g0, g1, 0, 5)
    ytop = y
    for lab, pc, pp in _CNV:
        y += 22
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        it.append(line_top(g0, y, g1, y, stroke=_mix(GRAY, 0.25), lw=0.5))
        if pc:
            _sq(it, L(-log10(pc)), y, 4.2, OCHRE)
        if pp:
            _mark(it, L(-log10(pp)), y, PURPLE, True, 4.6)
    y += 12
    for v in range(0, 6):
        it.append(line_top(L(v), ytop + 10, L(v), y, stroke=LINE, lw=0.5))
        ctext(it, L(v), y + 11, str(v), 'Roboto-Regular', 7.6, GRAY)
    xs = L(-log10(0.002))
    for k in range(int(ytop + 10), int(y), 6):
        it.append(line_top(xs, k, xs, min(k + 3, y), stroke=RED, lw=0.9))
    it.append(text(xs + 4, ytop + 8, 'p = 0,002 (276 pruebas)', 'Roboto-Regular', 7.4, RED))
    y += 26
    x = _legend(it, g0, y, [('carga de CNV raras (≥ 100 kb, < 1 %)', OCHRE, 'sq'),
                            ('puntuación poligénica de esquizofrenia', PURPLE, 'dot')], size=7.8)
    y += 16
    it.append(text(x0, y, 'Sin punto: comparación sin diferencia o no publicada en el resumen. TB frente a controles: '
                          'sin aumento de CNV.', 'Roboto-Regular', 7.6, GRAY))
    return y + 6


def char17(n, part):
    _sync()
    return _lamf(
        n, part, 'Subtipos del TB en el genoma: TB I, TB II y esquizoafectivo (2017–2019)', TAGS,
        _rel('E · P110 (GWAS del ICCBD, 6.447 casos, 2017), P1270 (6.353 casos y 8.656 controles, CNV raras, 2019) y '
             'P1277 (comentario de 2019)', 'pana25', 'pgc18'),
        'El TB I es más heredable que el TB II y carga más alelos de esquizofrenia; las CNV raras solo aumentan en el '
        'esquizoafectivo bipolar, no en el TB en conjunto.',
        'Heredabilidad, CNV y psicosis (P110, P1270)',
        [('Heredabilidad', 'En el ICCBD, la heredabilidad por SNP fue de 0,35 en el TB I y de 0,25 en el TB II '
                           '(p = 0,02); la correlación genética entre ambos, de 0,78.'),
         ('Esquizofrenia', 'El TB I tuvo más alelos de riesgo de esquizofrenia y de TB que el TB II, y el '
                           'esquizoafectivo bipolar más que ambos.'),
         ('CNV raras', 'En 6.353 casos la carga de CNV no difirió del control; solo el esquizoafectivo (579 casos) la '
                       'tuvo aumentada frente a controles, TB I y TB II.'),
         ('Psicosis', 'Dentro del TB I, la psicosis elevó la puntuación de esquizofrenia (p = 0,005) pero no la carga '
                      'de CNV: variantes comunes y raras siguen caminos distintos.'),
         ('Estado', 'Apoyada (E4): replicado en la cohorte más grande de subtipos de su época; las cifras de '
                    'heredabilidad dependen del método y de la muestra.', ESTADO['Apoyada'])],
        'Dos estudios del mismo consorcio (P110, P1270)', _fig_char,
        [dict(title='Corrección múltiple', pill='E · P1277', body=[
            'De 252 pruebas de carga, solo las del esquizoafectivo superaron el umbral; de 27 CNV publicadas antes, '
            'solo 2 fueron nominales.']),
         dict(title='Psicosis o diagnóstico', pill='E · P1270', body=[
            'El esquizoafectivo superó en CNV tanto al TB I con psicosis como sin ella: el exceso no se explica solo '
            'por haber tenido síntomas psicóticos.']),
         dict(title='Lectura', pill='I', body=[
            'La CNV en el TB, en la p. %d; el PGC de 2018 con 28 subfenotipos, en la p. %d.'
            % (pg_new('hara23'), pg_new('pgc18'))])],
        'char17')


# ================================================================== Li 2022 y Huang 2022: TB I frente a TB II
_POLY = [('TB II', 22.37, TEAL), ('Depresión mayor', 12.43, GRAY), ('Esquizofrenia', 10.41, OCHRE),
         ('TB I', 7.87, PURPLE)]
_RGS = [('con esquizofrenia', (0.66, 0.54), (0.70, 0.61)), ('con depresión mayor', (0.34, 0.66), (0.39, 0.68))]
_LOCI = [('TB I y esquizofrenia', 227, PURPLE), ('TB I y depresión mayor', 19, PURPLE), ('TB II y depresión mayor', 3, TEAL),
         ('TB I y TB II', 2, NAVY), ('TB II y esquizofrenia', 1, TEAL)]


def _fig_lizb(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Variantes causales estimadas con MiXeR (miles; P1274)')
    y = t0 + 14
    g0 = x0 + 110
    X = _scale(g0, x0 + 300, 0, 24)
    for lab, v, col in _POLY:
        y += 20
        _rtext(it, g0 - 8, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        it.append(rect_top(g0, y - 7, X(v), y + 7, 2, fill=_mix(col, 0.65), stroke=col, lw=0.5))
        it.append(text(X(v) + 5, y + 3, _f(v, 1), 'Roboto-Medium', 8.0, col))
    # rg pesas
    rx0, rx1 = x0 + 340, x1 - 6
    it.append(text(rx0, t0 + 22, 'Correlación genética (rg) del TB I y del TB II', 'Roboto-Bold', 8.6, NAVY))
    lx = rx0 + 62
    R = _scale(lx + 8, rx1 - 12, 0.3, 0.75)
    yy = t0 + 30
    for lab, mul, hua in _RGS:
        yy += 16
        it.append(text(rx0, yy, lab, 'Roboto-Medium', 8.0, INK))
        for src, (a, b), dy in (('P106', mul, 16), ('P1275', hua, 36)):
            yl = yy + dy
            it.append(text(rx0 + 6, yl + 3, src, 'Roboto-Regular', 7.6, GRAY))
            it.append(line_top(R(a), yl, R(b), yl, stroke=_mix(GRAY, 0.5), lw=2.0))
            _mark(it, R(a), yl, PURPLE, True, 4.4)
            _mark(it, R(b), yl, TEAL, True, 4.4)
            for v, col in ((a, PURPLE), (b, TEAL)):
                ctext(it, R(v), yl - 8, _f(v, 2), 'Roboto-Medium', 7.4, col)
        yy += 44
    _legend(it, rx0, yy + 4, [('TB I', PURPLE, 'dot'), ('TB II', TEAL, 'dot')], size=7.8)
    # loci compartidos
    y = max(y, yy) + 34
    _sub(it, x0, y, 'Loci compartidos (conjFDR < 0,01; escala log.) y genes que separan los subtipos')
    g0, g1 = x0 + 150, x0 + 400
    Lx = _logx(g0, g1, 1, 300)
    for lab, v, col in _LOCI:
        y += 20
        _rtext(it, g0 - 8, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        it.append(rect_top(g0, y - 7, max(Lx(v), g0 + 3), y + 7, 2, fill=_mix(col, 0.6), stroke=col, lw=0.5))
        it.append(text(max(Lx(v), g0 + 3) + 5, y + 3, str(v), 'Roboto-Medium', 8.0, col))
    _box(it, x1 - 175, y - 92, x1, y + 8,
         ['P1275 (CC-GWAS)', 'Un solo locus separa', 'TB I de TB II: MAD1L1', '(rs12154473).', 'Comunes: SLC25A17,',
          'ZNF184 y RPL10AP3.'], _mix(NAVY, 0.05), NAVY, 8.0)
    return y + 14


def lizb22(n, part):
    _sync()
    return _lamf(
        n, part, 'TB I y TB II: más cerca de la esquizofrenia o de la depresión (2022)', TAGS,
        _rel('E · P1274 (GWAS del PGC: 25.060 TB I, 6.781 TB II, 69.369 esquizofrenia, 170.756 depresión; MiXeR y '
             'conjFDR) y P1275 (mismos datos; CC-GWAS, TWAS y aleatorización mendeliana)', 'char17', 'ocon21'),
        'El TB I comparte más genética con la esquizofrenia y el TB II con la depresión mayor; el TB II parece mucho '
        'más poligénico, aunque con poca potencia.',
        'Arquitectura comparada de los subtipos (P1274, P1275)',
        [('Partida', 'En el PGC de 2021 la heredabilidad por SNP fue de 0,21 en el TB I y de 0,11 en el TB II, con '
                     'rg de 0,85 entre ambos (P106).'),
         ('Poligenicidad', 'MiXeR estimó 22,4 mil variantes causales para el TB II frente a 7,9 mil para el TB I; el '
                           'modelo bivariante del TB II no ajustó por falta de potencia.'),
         ('Solapamiento', 'El TB I comparte 7,5 mil de 10,7 mil variantes con la esquizofrenia (Dice 0,83) y 7,7 mil '
                          'de 12,5 mil con la depresión (Dice 0,76).'),
         ('Loci', 'De 236 loci compartidos, 227 lo eran entre TB I y esquizofrenia; el 98 % y el 91 % tenían la '
                  'misma dirección que la esquizofrenia y la depresión.'),
         ('Estado', 'Parcial (E4): la orientación de cada subtipo es consistente entre métodos; la cifra del TB II '
                    'es inestable por su muestra pequeña.', ESTADO['Parcial'])],
        'Poligenicidad, rg y loci compartidos (P1274, P1275)', _fig_lizb,
        [dict(title='Clínica', pill='E · P1274', body=[
            'El TB II tiene más episodios depresivos, intentos de suicidio y comorbilidad; el TB I, más ingresos y '
            'episodios eufóricos.']),
         dict(title='Litio', pill='E · P1275', body=[
            'La aleatorización mendeliana no halló relación causal entre la genética de cada subtipo y la respuesta '
            'al litio.']),
         dict(title='Lectura', pill='I', body=[
            'La heredabilidad de los subtipos en el ICCBD, en la p. %d; TB y otros trastornos, en la p. %d.'
            % (pg_new('char17'), pg_new('ocon21'))])],
        'lizb22')


# ================================================================== Allardyce 2018: gradiente según la psicosis
_ALL1 = [('Esquizofrenia', 1.94, 1.86, 2.01, NAVY), ('Esquizoafectivo bipolar', 1.37, 1.22, 1.54, OCHRE),
         ('TB I', 1.30, 1.24, 1.36, PURPLE), ('TB II', 1.04, 0.97, 1.11, TEAL)]
_ALL2 = [('Psicosis no congruente prominente', 1.46, 1.36, 1.57, RED), ('Psicosis congruente', 1.24, 1.17, 1.33, OCHRE),
         ('Sin psicosis', 1.09, 1.04, 1.15, TEAL)]


def _cols(it, x0, x1, yb, Yv, rows, w):
    step = (x1 - x0) / float(len(rows))
    for i, (lab, v, lo, hi, col) in enumerate(rows):
        cx = x0 + step * (i + 0.5)
        it.append(rect_top(cx - w / 2, Yv(v), cx + w / 2, Yv(1.0), 2, fill=_mix(col, 0.6), stroke=col, lw=0.6))
        it.append(line_top(cx, Yv(hi), cx, Yv(lo), stroke=INK, lw=1.1))
        for v2 in (lo, hi):
            it.append(line_top(cx - 4, Yv(v2), cx + 4, Yv(v2), stroke=INK, lw=1.1))
        ctext(it, cx, Yv(hi) - 6, _f(v, 2), 'Roboto-Bold', 8.4, col)
        words = lab.split(' ')
        if len(words) > 2:
            ctext(it, cx, yb + 13, ' '.join(words[:2]), 'Roboto-Regular', 7.8, INK)
            ctext(it, cx, yb + 24, ' '.join(words[2:]), 'Roboto-Regular', 7.8, INK)
        else:
            ctext(it, cx, yb + 13, lab, 'Roboto-Regular', 7.8, INK)


def _fig_allar(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Razón de riesgo por cada DE de la puntuación de esquizofrenia, frente a controles (IC 95 %)')
    ya, yb = t0 + 30, t0 + 230
    Yv = _scale(yb, ya, 0.9, 2.1)
    xm = x0 + 330
    for v in (1.0, 1.2, 1.4, 1.6, 1.8, 2.0):
        it.append(line_top(x0 + 30, Yv(v), x1, Yv(v), stroke=GRAY if v == 1.0 else LINE, lw=0.8 if v == 1.0 else 0.5))
        _rtext(it, x0 + 24, Yv(v) + 3, _f(v, 1), 'Roboto-Regular', 7.6, GRAY)
    _cols(it, x0 + 34, xm - 10, Yv(0.9), Yv, _ALL1, 44)
    it.append(line_top(xm, ya - 8, xm, yb + 26, stroke=LINE, lw=0.8))
    _cols(it, xm + 10, x1, Yv(0.9), Yv, _ALL2, 44)
    it.append(text(x0 + 40, ya - 10, 'Por diagnóstico', 'Roboto-Bold', 8.4, NAVY))
    it.append(text(xm + 16, ya - 10, 'Dentro del TB, según la psicosis', 'Roboto-Bold', 8.4, NAVY))
    y = yb + 50
    it.append(text(x0, y, '4.436 TB, 4.976 esquizofrenia y 9.012 controles del Reino Unido; puntuación con P < 0,05 del '
                          'PGC 2 de esquizofrenia.', 'Roboto-Regular', 7.8, INK))
    y += 14
    it.append(text(x0, y, 'En la escala ordinal de no congruencia del BADDS, la razón de riesgo creció con cada nivel.',
                   'Roboto-Regular', 7.8, INK))
    return y + 6


def allar18(n, part):
    _sync()
    return _lamf(
        n, part, 'Un gradiente de riesgo de esquizofrenia que sigue a la psicosis (2018)', TAGP,
        _rel('E · P1269 (4.436 TB de la Bipolar Disorder Research Network, 4.976 esquizofrenia y 9.012 controles; '
             'regresión multinomial)', 'lizb22', 'pgc18'),
        'La puntuación poligénica de esquizofrenia crece del TB II al TB I, al esquizoafectivo y a la esquizofrenia; '
        'dentro del TB, sube con la psicosis y más si no es congruente.',
        'Carga de esquizofrenia y psicosis bipolar (P1269)',
        [('Pregunta', 'Un tercio de los síntomas psicóticos del TB no son congruentes con el ánimo; se asocian a '
                      'peor pronóstico y peor respuesta al litio.'),
         ('Diseño', 'Entrevista SCAN y escala BADDS; puntuación de esquizofrenia ajustada por 10 componentes y por '
                    'plataforma; casos y controles comparados en un solo modelo.'),
         ('Diagnóstico', 'Razón de riesgo de 1,94 en la esquizofrenia, 1,37 en el esquizoafectivo, 1,30 en el TB I y '
                         '1,04 en el TB II (sin diferencia con el control).'),
         ('Psicosis', 'Dentro del TB, 1,46 con psicosis no congruente prominente, 1,24 con psicosis congruente y '
                      '1,09 sin psicosis; todas las diferencias fueron significativas.'),
         ('Estado', 'Apoyada (E4): gradiente reproducido en otras cohortes (pp. siguientes); explica poca varianza '
                    'y no clasifica pacientes.', ESTADO['Apoyada'])],
        'Escalones de la carga poligénica de esquizofrenia (P1269)', _fig_allar,
        [dict(title='Continuo', pill='E · P1269', body=[
            'Los autores leen el resultado como un continuo de riesgo entre TB y esquizofrenia indexado por la '
            'psicosis, no como dos categorías.']),
         dict(title='Clínica', pill='I', body=[
            'La psicosis no congruente con el ánimo es el rasgo clínico del TB que más se acerca genéticamente a la '
            'esquizofrenia.']),
         dict(title='Lectura', pill='I', body=[
            'La psicosis maníaca frente a la depresiva, en la p. %d; el PGC de 2018, en la p. %d.'
            % (pg_new('mark18'), pg_new('pgc18'))])],
        'allar18')


# ================================================================== Markota 2018: psicosis maníaca frente a depresiva
_MAR = [('Sin psicosis (547)', 0.26, 0.16, 0.37, TEAL), ('Psicosis solo depresiva (64)', 0.20, -0.04, 0.44, OCHRE),
        ('Psicosis maníaca (333)', 0.46, 0.34, 0.58, RED)]
_MARC = [('Psicosis maníaca frente a sin psicosis', 0.20, 0.07, 0.32, '0,003'),
         ('Psicosis maníaca frente a depresiva', 0.26, 0.01, 0.51, '0,043'),
         ('Depresiva frente a sin psicosis', -0.06, -0.31, 0.18, '0,61'),
         ('TB I frente a TB II', 0.09, -0.05, 0.22, '0,21'),
         ('TB I sin psicosis frente a TB II sin psicosis', -0.01, -0.17, 0.15, '0,92')]


def _fig_mark(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Puntuación de esquizofrenia por encima de los 778 controles (DE, IC 95 %)')
    g0, g1 = x0 + 190, x1 - 60
    X = _scale(g0, g1, -0.4, 0.7)
    y = t0 + 16
    ytop = y
    for lab, v, lo, hi, col in _MAR:
        y += 28
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.4, INK)
        it.append(rect_top(X(lo), y - 9, X(hi), y + 9, 4, fill=_mix(col, 0.22), stroke=_mix(col, 0.6), lw=0.6))
        it.append(line_top(X(v), y - 11, X(v), y + 11, stroke=col, lw=2.2))
        it.append(text(X(hi) + 6, y + 3, _f(v, 2), 'Roboto-Bold', 8.4, col))
    y += 16
    for v in (-0.4, -0.2, 0, 0.2, 0.4, 0.6):
        it.append(line_top(X(v), ytop + 10, X(v), y, stroke=GRAY if v == 0 else LINE, lw=0.8 if v == 0 else 0.5))
        ctext(it, X(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.6, GRAY)
    ctext(it, X(0), y + 22, 'controles', 'Roboto-Regular', 7.4, GRAY)
    y += 46
    _sub(it, x0, y, 'Comparaciones entre casos: diferencia de medias estandarizadas (IC 95 %) y p')
    y += 4
    ytop = y
    for lab, v, lo, hi, p in _MARC:
        y += 20
        sig = float(p.replace(',', '.')) < 0.05
        col = RED if sig else GRAY
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.0, INK)
        _whisk(it, X, y, lo, hi, col, lw=1.2)
        _mark(it, X(v), y, col, sig, 4.2)
        _rtext(it, x1, y + 3, 'p = ' + p, 'Roboto-Medium', 7.8, col)
    y += 10
    it.append(line_top(X(0), ytop + 8, X(0), y, stroke=GRAY, lw=0.8))
    return y + 6


def mark18(n, part):
    _sync()
    return _lamf(
        n, part, 'Psicosis maníaca y psicosis depresiva: distinta carga genética (2018)', TAGP,
        _rel('E · P1271 (Biobanco Bipolar de la Clínica Mayo: 957 TB, 696 TB I y 261 TB II, y 778 controles; SCID)',
             'allar18', 'coom20'),
        'Solo la psicosis durante la manía eleva la carga de esquizofrenia; la psicosis limitada a la depresión se '
        'parece al TB sin psicosis, y el TB I sin psicosis al TB II.',
        'Psicosis según el polo del episodio (P1271)',
        [('Hipótesis', 'Si manía y depresión tienen bases genéticas en parte distintas, sus psicosis también deberían '
                       'diferir en carga de esquizofrenia.'),
         ('Muestra', '333 casos con psicosis maníaca (todos TB I), 64 con psicosis solo depresiva y 547 sin '
                     'psicosis; los 40 con ambas se asignaron al grupo maníaco.'),
         ('Resultado', 'La psicosis maníaca superó a la depresiva en 0,26 DE (p = 0,043) y al TB sin psicosis en '
                       '0,20 DE (p = 0,003); la depresiva no difirió del TB sin psicosis.'),
         ('Subtipo', 'TB I y TB II no difirieron (p = 0,21); sin psicosis, eran prácticamente iguales (−0,01 DE): '
                     'la diferencia entre subtipos parece venir de la psicosis maníaca.'),
         ('Estado', 'Parcial (E4): grupo de psicosis depresiva pequeño (potencia del 80 % solo para 0,4 DE) y '
                    'un solo biobanco.', ESTADO['Parcial'])],
        'Franjas de medias estandarizadas y contrastes (P1271)', _fig_mark,
        [dict(title='Varianza', pill='E · P1271', body=[
            'Frente a controles, la puntuación explicó el 6,5 % de la varianza (R² de Nagelkerke) en la psicosis '
            'maníaca y el 0,7 % en la depresiva.']),
         dict(title='Tratamiento', pill='E · P1271', body=[
            'Los casos con psicosis tomaban más antipsicóticos y los de psicosis depresiva más antidepresivos; la '
            'medicación no entra en la puntuación genética.']),
         dict(title='Lectura', pill='I', body=[
            'El gradiente por tipo de psicosis, en la p. %d; varias puntuaciones a la vez, en la p. %d.'
            % (pg_new('allar18'), pg_new('coom20'))])],
        'mark18')


# ================================================================== Coombes 2020: varias puntuaciones poligénicas
_COO = [('Psicosis (980 frente a 880)', [('Esquizofrenia', 1.30, 1.15, 1.48), ('Anhedonia', 0.87, 0.79, 0.95),
                                         ('IMC', 0.87, 0.79, 0.95)]),
        ('Inicio antes de los 19 años', [('Asunción de riesgos', 1.21, 1.09, 1.35), ('Anhedonia', 1.16, 1.05, 1.29)]),
        ('Ciclación rápida', [('TEPT', 1.28, 1.14, 1.44), ('TDAH', 1.23, 1.11, 1.36), ('Depresión mayor', 1.23, 1.11, 1.36),
                              ('Ansiedad', 1.19, 1.07, 1.33), ('TB', 0.80, 0.68, 0.93)]),
        ('Intento de suicidio', [('Depresión mayor', 1.26, 1.15, 1.39), ('Anhedonia', 1.22, 1.12, 1.34),
                                 ('Nivel educativo', 0.87, 0.79, 0.96)])]


def _fig_coom(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR del subfenotipo por cada DE de la puntuación (IC 95 %, escala log.; 1.969 casos)')
    W = (x1 - x0 - 20) / 2.0
    for i, (title, rows) in enumerate(_COO):
        px = x0 + (i % 2) * (W + 20)
        py = t0 + 22 + (i // 2) * 168
        it.append(rect_top(px, py, px + W, py + 154, 4, fill=_mix(NAVY, 0.03), stroke=LINE, lw=0.6))
        it.append(text(px + 8, py + 16, title, 'Roboto-Bold', 8.6, NAVY))
        g0, g1 = px + 110, px + W - 40
        X = _logx(g0, g1, 0.65, 1.55)
        y = py + 22
        ytop = y
        for lab, v, lo, hi in rows:
            y += 21
            col = PURPLE if v > 1 else TEAL
            _rtext(it, g0 - 6, y + 3, lab, 'Roboto-Regular', 7.8, INK)
            _whisk(it, X, y, lo, hi, col, lw=1.2)
            _mark(it, X(v), y, col, True, 3.8)
            it.append(text(X(hi) + 4, y + 3, _f(v, 2), 'Roboto-Medium', 7.4, col))
        ybot = py + 134
        it.append(line_top(X(1.0), ytop + 8, X(1.0), ybot, stroke=GRAY, lw=0.8))
        for v in (0.7, 1.0, 1.4):
            ctext(it, X(v), ybot + 11, _f(v, 1), 'Roboto-Regular', 7.2, GRAY)
    y = t0 + 22 + 2 * 168 + 2
    _legend(it, x0, y, [('más carga en quien tiene el rasgo', PURPLE, 'dot'),
                        ('menos carga en quien tiene el rasgo', TEAL, 'dot')], size=7.8)
    return y + 4


def coom20(n, part):
    _sync()
    return _lamf(
        n, part, 'Cada subfenotipo del TB, una mezcla poligénica distinta (2020)', TAGD,
        _rel('E · P1272 (Mayo, 968 casos, y GAIN, 1.001 casos de TB I; 12 puntuaciones PRS-CS; umbral por '
             'permutación p < 0,005)', 'mark18', 'davi23'),
        'La psicosis se asocia a la carga de esquizofrenia; la ciclación rápida, a la de TDAH, depresión y TEPT; el '
        'intento de suicidio, a la de depresión y anhedonia.',
        'Doce puntuaciones frente a cuatro rasgos (P1272)',
        [('Método', 'Se eligieron rasgos con rg significativa con el TB y potencia suficiente: trastornos, '
                    'personalidad y estilo de vida; el TOC, el insomnio y el alcohol quedaron fuera.'),
         ('Psicosis', 'OR 1,30 por DE de la puntuación de esquizofrenia; menos carga de anhedonia y de IMC. La de '
                      'depresión mayor no se asoció (OR 0,96).'),
         ('Ciclación', 'Más carga de TDAH, depresión, TEPT y ansiedad, y menos de TB (OR 0,80); las cinco explican '
                       'el 3,9 % de la varianza.'),
         ('Suicidio', 'Depresión mayor (OR 1,26), anhedonia (1,22) y menor nivel educativo (0,87); en el modelo '
                      'conjunto solo persistió la depresión.'),
         ('Estado', 'Parcial (E4): coherente en las dos cohortes, transversal y con varianzas de 0,1–0,9 % por '
                    'puntuación; no sirve para decidir en un paciente.', ESTADO['Parcial'])],
        'Cuatro bosques pequeños, uno por subfenotipo (P1272)', _fig_coom,
        [dict(title='TDAH y ciclación', pill='E · P1272', body=[
            'La asociación genética reproduce la observación clínica de más TDAH en la ciclación rápida.']),
         dict(title='IMC', pill='E · P1272', body=[
            'Con psicosis hay menos carga genética de IMC: el aumento de peso en esos pacientes podría deberse sobre '
            'todo a la medicación.']),
         dict(title='Lectura', pill='I', body=[
            'La psicosis maníaca, en la p. %d; las dimensiones transdiagnósticas, en la p. %d.'
            % (pg_new('mark18'), pg_new('davi23'))])],
        'coom20')


# ================================================================== David 2023: dimensiones transdiagnósticas
_DIMS = ['Depresión', 'Síndrome negativo', 'Trastorno formal positivo', 'Paranoide-alucinatorio', 'Apetito aumentado']
_DAV = {('ESQ', 2): (0.102, True), ('ESQ', 3): (0.084, True), ('TB', 0): (-0.084, False), ('TB', 2): (0.129, False)}
_SAMP = [('FOR2107 (1.042)', [(783, GRAY), (134, PURPLE), (125, OCHRE)]),
         ('PsyCourse (816)', [(65, GRAY), (353, PURPLE), (398, OCHRE)])]


def _fig_davi(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Efecto (β) de cada puntuación poligénica sobre cinco dimensiones de síntomas (P1276)')
    c0 = x0 + 150
    cw = (x1 - c0) / 5.0
    y = t0 + 30
    for j, d in enumerate(_DIMS):
        w = d.split(' ')
        cx = c0 + cw * (j + 0.5)
        if len(w) > 1:
            ctext(it, cx, y, w[0], 'Roboto-Medium', 7.8, INK)
            ctext(it, cx, y + 11, ' '.join(w[1:]), 'Roboto-Medium', 7.8, INK)
        else:
            ctext(it, cx, y + 6, d, 'Roboto-Medium', 7.8, INK)
    y += 22
    for lab, key, col in (('Puntuación de TB', 'TB', PURPLE), ('Puntuación de esquizofrenia', 'ESQ', OCHRE),
                          ('Puntuación de depresión', 'TDM', GRAY)):
        y += 44
        _rtext(it, c0 - 10, y + 3, lab, 'Roboto-Medium', 8.4, INK)
        it.append(line_top(c0, y + 22, x1, y + 22, stroke=LINE, lw=0.5))
        for j in range(5):
            cx = c0 + cw * (j + 0.5)
            if (key, j) in _DAV:
                b, rep = _DAV[(key, j)]
                r = 5 + abs(b) * 70
                c = col if b > 0 else TEAL
                dot(it, cx, y, r, _mix(c, 0.75) if rep else WHITE, stroke=c, lw=1.8)
                it.append(text(cx + r + 4, y + 3, ('+' if b > 0 else '') + _f(b, 3), 'Roboto-Bold', 7.8, c))
            else:
                dot(it, cx, y, 1.6, LINE)
    y += 40
    _legend(it, c0, y, [('replicado en PsyCourse', _mix(OCHRE, 0.75), 'dot'), ('no replicado', OCHRE, 'open')],
            size=7.8)
    it.append(text(c0 + 260, y, 'gris: sin asociación significativa', 'Roboto-Regular', 7.8, GRAY))
    # muestras
    y += 30
    _sub(it, x0, y, 'Composición de las dos muestras')
    g0, g1 = x0 + 150, x1 - 10
    for lab, parts in _SAMP:
        y += 22
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.0, INK)
        tot = float(sum(v for v, _ in parts))
        x = g0
        for v, col in parts:
            w = (g1 - g0) * v / tot
            it.append(rect_top(x, y - 7, x + w, y + 7, 1, fill=_mix(col, 0.6), stroke=col, lw=0.4))
            if w > 26:
                ctext(it, x + w / 2, y + 3, str(v), 'Roboto-Medium', 7.6, INK)
            x += w
    y += 18
    _legend(it, g0, y, [('depresión mayor', _mix(GRAY, 0.6), 'sq'), ('TB', _mix(PURPLE, 0.6), 'sq'),
                        ('espectro de la esquizofrenia', _mix(OCHRE, 0.6), 'sq')], size=7.8)
    return y + 6


def davi23(n, part):
    _sync()
    return _lamf(
        n, part, 'Dimensiones de síntomas entre diagnósticos: qué explica el genoma (2023)', TAGD,
        _rel('E · P1276 (FOR2107, 1.042 pacientes con depresión mayor, TB o esquizofrenia; réplica en PsyCourse, '
             '816; PRS-CS y GWAS de cinco dimensiones)', 'coom20', 'rich22'),
        'La carga de esquizofrenia predice el pensamiento formal positivo y lo paranoide-alucinatorio en cualquier '
        'diagnóstico; los efectos de la carga de TB no se replicaron.',
        'Dimensiones transdiagnósticas y genética (P1276)',
        [('Dimensiones', 'Cinco factores obtenidos en la cohorte alemana FOR2107: depresión, síndrome negativo, '
                         'trastorno formal positivo, paranoide-alucinatorio y apetito aumentado.'),
         ('Esquizofrenia', 'β de 0,102 sobre el trastorno formal positivo y de 0,084 sobre lo paranoide-alucinatorio; '
                           'ambos se replicaron en PsyCourse.'),
         ('TB', 'β de 0,129 sobre el trastorno formal positivo y de −0,084 sobre la depresión; ninguno se replicó. La '
                'carga de depresión mayor no se asoció con nada.'),
         ('GWAS', 'Ningún locus de significación genómica para las dimensiones; de 8 variantes sugestivas, ninguna '
                  'se replicó.'),
         ('Estado', 'Parcial (E4): solo el efecto de la esquizofrenia es replicado; cada puntuación explica en torno '
                    'al 1 % de la varianza de una dimensión.', ESTADO['Parcial'])],
        'Matriz de burbujas y muestras (P1276)', _fig_davi,
        [dict(title='Subgrupos', pill='E · P1276', body=[
            'Dentro de cada diagnóstico por separado, los efectos significativos del total desaparecían: la señal '
            'nace de la mezcla de diagnósticos.']),
         dict(title='Estado de los síntomas', pill='E · P1276', body=[
            'Las dimensiones se puntuaron en el episodio actual; cambian a lo largo de la vida, lo que resta '
            'potencia al análisis.']),
         dict(title='Lectura', pill='I', body=[
            'Los componentes genéticos y los síntomas, en la p. %d; varias puntuaciones en el TB, en la p. %d.'
            % (pg_new('rich22'), pg_new('coom20'))])],
        'davi23')


# ================================================================== Wiste 2014: carga bipolar en la depresión mayor
_WFEAT = [('Inicio a los 18 años o antes', 1.20, True), ('Intento de suicidio', 1.21, True),
          ('Al menos un síntoma maníaco', 1.16, True), ('Depresión recurrente', 1.10, False),
          ('Síntoma psicótico', 1.05, False), ('Gravedad', 0.98, False), ('Depresión atípica', 0.96, False)]
_PT = ['0,001', '0,01', '0,05', '0,1', '0,2', '0,3', '0,4', '0,5']
_WMAN = [('STAR*D (1.274)', PURPLE, [1.04, 1.18, 1.14, 1.16, 1.14, 1.14, 1.16, 1.15], [0, 1, 1, 1, 1, 1, 1, 1]),
         ('NESDA (992)', TEAL, [1.04, 1.06, 1.30, 1.25, 1.14, 1.08, 1.10, 1.10], [0, 0, 1, 0, 0, 0, 0, 0]),
         ('Mannheim (583)', OCHRE, [0.97, 0.93, 1.08, 1.06, 1.21, 1.11, 1.06, 1.05], [0] * 8)]


def _fig_wist(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'STAR*D: OR de cada rasgo por DE de la puntuación de TB (umbral 0,1)')
    g0, g1 = x0 + 175, x0 + 400
    X = _scale(g0, g1, 0.9, 1.3)
    y = t0 + 10
    ytop = y
    for lab, v, sig in _WFEAT:
        y += 18
        col = PURPLE if sig else GRAY
        _rtext(it, g0 - 8, y + 3, lab, 'Roboto-Regular', 8.0, INK)
        it.append(line_top(X(1.0), y, X(v), y, stroke=_mix(col, 0.5), lw=2.0))
        _mark(it, X(v), y, col, sig, 4.2)
        it.append(text(max(X(v), X(1.0)) + 8, y + 3, _f(v, 2), 'Roboto-Medium', 7.8, col))
    y += 10
    it.append(line_top(X(1.0), ytop + 8, X(1.0), y, stroke=GRAY, lw=0.8))
    for v in (0.9, 1.0, 1.1, 1.2, 1.3):
        ctext(it, X(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    _box(it, x0 + 430, t0 + 24, x1, t0 + 112,
         ['Réplica del modelo', 'de cinco rasgos', 'Mannheim: nula', 'NESDA: suicidio en', 'sentido contrario',
          '(OR 0,69)'], _mix(RED, 0.06), RED, 8.0)
    # líneas a lo largo de umbrales
    y += 36
    _sub(it, x0, y, 'Síntomas maníacos subclínicos: OR por DE según el umbral de p del GWAS de TB (tres cohortes)')
    ya, yb = y + 14, y + 134
    Xp = _scale(x0 + 40, x1 - 120, 0, 7)
    Yo = _scale(yb, ya, 0.9, 1.35)
    for v in (0.9, 1.0, 1.1, 1.2, 1.3):
        it.append(line_top(x0 + 40, Yo(v), x1 - 120, Yo(v), stroke=GRAY if v == 1.0 else LINE,
                           lw=0.8 if v == 1.0 else 0.5))
        _rtext(it, x0 + 32, Yo(v) + 3, _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    for i, s in enumerate(_PT):
        ctext(it, Xp(i), yb + 12, s, 'Roboto-Regular', 7.4, GRAY)
    for lab, col, vals, sig in _WMAN:
        for i in range(7):
            it.append(line_top(Xp(i), Yo(vals[i]), Xp(i + 1), Yo(vals[i + 1]), stroke=col, lw=1.6))
        for i, v in enumerate(vals):
            _mark(it, Xp(i), Yo(v), col, bool(sig[i]), 3.6)
        it.append(text(x1 - 112, Yo(vals[-1]) + 3 + (8 if col == OCHRE else (-4 if col == TEAL else 0)), lab,
                       'Roboto-Medium', 7.8, col))
    y = yb + 26
    it.append(text(x0, y, 'Punto lleno: p < 0,05. Cada cohorte midió la manía con un instrumento distinto (PDSQ, MDQ, '
                          'OPCRIT).', 'Roboto-Regular', 7.6, GRAY))
    return y + 6


def wist14(n, part):
    _sync()
    return _lamf(
        n, part, 'Carga bipolar en la depresión mayor: una señal sin réplica (2014)', TAGD,
        _rel('E · P1273 (STAR*D, 1.274 pacientes de ascendencia europea; réplica en NESDA, 992, y Mannheim, 583; '
             'puntuación del PGC de TB de 2011)', 'davi23', 'pana25'),
        'En STAR*D, la carga bipolar se asoció al inicio precoz, al intento de suicidio y a síntomas maníacos; dos '
        'cohortes de réplica no lo confirmaron.',
        'Rasgos del espectro bipolar en la depresión (P1273)',
        [('Hipótesis', 'Si los rasgos «bipolares» de una depresión reflejan riesgo de TB, deberían asociarse a la '
                       'carga poligénica de TB en pacientes sin TB.'),
         ('Modelo', 'Prueba conjunta de siete rasgos (F = 2,07; p = 0,04); después, rasgo a rasgo. Cada uno explicó '
                    'del 0,8 al 1,1 % de la varianza como máximo.'),
         ('Réplica', 'El modelo de cinco rasgos fue nulo en Mannheim; en NESDA salió significativo, pero por un '
                     'efecto protector sobre el suicidio, opuesto al de STAR*D.'),
         ('Familia', 'La puntuación no se asoció con tener un familiar de primer grado con TB, en ninguna cohorte '
                     'con ese dato.'),
         ('Estado', 'No apoyada (E4): resultado primario sin réplica, con instrumentos y tipos de pacientes '
                    'distintos entre cohortes.', ESTADO['No apoyada'])],
        'Rasgos en STAR*D y manía subclínica en tres cohortes (P1273)', _fig_wist,
        [dict(title='Heterogeneidad', pill='E · P1273', body=[
            'El inicio precoz fue del 42 % en STAR*D, del 30 % en NESDA y del 7 % en Mannheim: cada cohorte medía '
            'y reclutaba distinto.']),
         dict(title='Manía subclínica', pill='E · P1273', body=[
            'Las OR de las cohortes de réplica fueron de tamaño similar o mayor, pero con menos potencia no '
            'alcanzaron significación.']),
         dict(title='Lectura', pill='I', body=[
            'El GWAS de TB frente a depresión, en la p. %d; las dimensiones de síntomas, en la p. %d.'
            % (pg_new('pana25'), pg_new('davi23'))])],
        'wist14')


PLACE = [('10', 'pana25', char17), ('10', 'char17', lizb22), ('10', 'lizb22', allar18), ('10', 'allar18', mark18),
         ('10', 'mark18', coom20), ('10', 'coom20', davi23), ('10', 'davi23', wist14)]
