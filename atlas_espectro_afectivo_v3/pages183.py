"""Atlas v5.04 · farmacogenética de la respuesta al litio (P1286–P1298).

Nueve láminas en el cap. 10, tras la respuesta al litio y los biomarcadores digitales: carga de depresión (P1286,
2021), puntuaciones combinadas (P1287, 2021), TDAH, depresión y antecedentes familiares (P1288, 2021; P1289, 2026),
puntuación propia de respuesta (P1290, 2023), puntuaciones por vías (P1291, 2025), varianza explicada por cada
enfoque (P1292, 2026; P1293, 2022; P1298, 2024), fenotipo clásico (P1294, 2021), TB I frente a TB II (P1295, 2024) e
inmunogenética con el BDNF (P1296, 2024; P1297, 2013).

Figuras según el dato: columnas de OR por decil con bosque por ancestría, columnas de R² con fichas de decil y
solapamiento, tira de β por cohorte, barras de tasa de respuesta por decil, bosque de vías con barras comparadas,
escalera de varianza explicada, pesas clínicas con intervalos de AUC, matriz de asociaciones con barras de
pleiotropía y embudo de genes. El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow  # noqa: F401
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _logx, _n  # noqa: F401

PG = None
POS = {}
TAGL = 'FARMACOGENÉTICA · LITIO'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


def _pgk(k):
    return _P48.PG(112) if k == 'p102' else pg_new(k)


def _rel(src, a, b):
    return '%s | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (src, _pgk(a), _pgk(b))


_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _sub(it, x, y, s):
    it.append(text(x, y, s, 'Roboto-Bold', 9.0, NAVY))


def _vwhisk(it, x, Y, lo, hi, col, lw=1.4):
    it.append(line_top(x, Y(hi), x, Y(lo), stroke=col, lw=lw))
    for v in (lo, hi):
        it.append(line_top(x - 3.5, Y(v), x + 3.5, Y(v), stroke=col, lw=lw))


# ================================================================== Amare 2021: carga de depresión y litio
_ADEC = [(1.49, 0.97, 2.31), (2.09, 1.38, 3.20), (1.68, 1.10, 2.59), (1.80, 1.18, 2.77), (1.43, 0.93, 2.20),
         (1.23, 0.80, 1.92), (1.39, 0.90, 2.15), (1.19, 0.77, 1.85), (1.17, 0.75, 1.81)]
_AQ = [('Multiétnica (2.586)', 1.54, 1.18, 2.01, NAVY), ('Europea (2.366)', 1.75, 1.30, 2.36, PURPLE),
       ('Asiática oriental (220)', 1.71, 0.61, 4.90, GRAY)]


def _fig_amar21(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR de respuesta favorable de cada decil frente al decil 10 (OR ajustada, IC 95 %)')
    ya, yb = t0 + 26, t0 + 176
    g0, g1 = x0 + 46, x1 - 20
    Y = _logx(yb, ya, 0.7, 3.4)
    Xd = _scale(g0 + 22, g1 - 22, 1, 10)
    for v in (0.75, 1.0, 1.5, 2.0, 3.0):
        it.append(line_top(g0, Y(v), g1, Y(v), stroke=RED if v == 1.0 else LINE, lw=0.9 if v == 1.0 else 0.5))
        _rtext(it, g0 - 6, Y(v) + 3, _f(v, 2) if v == 0.75 else _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    for i, (o, lo, hi) in enumerate(_ADEC):
        x = Xd(i + 1)
        sig = lo > 1.0
        col = PURPLE if sig else GRAY
        _vwhisk(it, x, Y, lo, hi, col, lw=1.4)
        _mark(it, x, Y(o), col, sig, 4.6)
        ctext(it, x, Y(hi) - 5, _f(o, 2), 'Roboto-Bold' if sig else 'Roboto-Regular', 7.6, col)
        ctext(it, x, yb + 13, 'D%d' % (i + 1), 'Roboto-Medium', 7.6, INK)
    it.append(rect_top(Xd(10) - 4, Y(1.0) - 4, Xd(10) + 4, Y(1.0) + 4, 1, fill=WHITE, stroke=NAVY, lw=1.4))
    ctext(it, Xd(10), Y(1.0) - 9, 'ref.', 'Roboto-Regular', 7.4, NAVY)
    ctext(it, Xd(10), yb + 13, 'D10', 'Roboto-Medium', 7.6, INK)
    it.append(text(g0, yb + 27, 'Del decil de menor carga poligénica de depresión mayor (D1) al de mayor carga (D10). '
                                'Punto lleno: IC 95 % por encima de 1.', 'Roboto-Regular', 7.4, GRAY))
    # cuartiles por ancestría
    y = yb + 54
    _sub(it, x0, y, 'Cuartil de menor carga frente al de mayor carga, por ancestría (OR ajustada, IC 95 %, escala log.)')
    q0, q1 = x0 + 160, x1 - 110
    X = _logx(q0, q1, 0.5, 5.0)
    ytop = y + 4
    for lab, o, lo, hi, col in _AQ:
        y += 22
        _rtext(it, q0 - 10, y + 3, lab, 'Roboto-Medium', 8.0, INK)
        _whisk(it, X, y, lo, hi, col, lw=1.4)
        _mark(it, X(o), y, col, lo > 1.0, 4.6)
        it.append(text(X(hi) + 6, y + 3, '%s (%s–%s)' % (_f(o, 2), _f(lo, 2), _f(hi, 2)), 'Roboto-Medium', 7.6,
                       col))
    y += 12
    it.append(line_top(X(1.0), ytop + 8, X(1.0), y, stroke=GRAY, lw=0.8))
    for v in (0.5, 1.0, 2.0, 5.0):
        ctext(it, X(v), y + 11, _f(v, 1) if v < 1 else str(int(v)), 'Roboto-Regular', 7.4, GRAY)
    y += 30
    it.append(text(x0, y, 'R² de la puntuación: 0,8 % (escala A continua) y 0,7 % (respondedor sí/no), umbral p < 0,05; '
                          '704 respondedores (27,2 %).', 'Roboto-Medium', 7.8, INK))
    return y + 6


def amar21(n, part):
    _sync()
    return _lamf(
        n, part, 'Más carga genética de depresión, peor respuesta al litio (2021)', TAGL,
        _rel('E · P1286 (ConLi⁺Gen: 2.586 pacientes con litio ≥ 6 meses; puntuación con el GWAS de depresión del PGC, '
             '135.458 casos; escala de Alda)', 'p102', 'schu21'),
        'Los pacientes con menos alelos de riesgo de depresión mayor respondieron mejor al litio; el efecto fue '
        'pequeño, coherente en europeos y no significativo en la muestra asiática.',
        'Carga de depresión y litio (P1286)',
        [('Respuesta', 'Escala de Alda: subescala A (0–10) menos los factores de confusión B; respondedor con total '
                       '≥ 7. Solo el 27 % alcanzó ese umbral.'),
         ('Hallazgo', 'Todas las β fueron negativas; el primer cuartil respondió 1,54 veces más que el cuarto en la '
                      'muestra total y 1,75 veces en los europeos.'),
         ('Ajuste', 'El efecto se mantuvo con las puntuaciones de esquizofrenia y de TB en el modelo; las de densidad '
                    'ósea, control negativo, no se asociaron.'),
         ('Clínica', 'Más carga de depresión, más episodios depresivos a lo largo de la vida (r de 0,08 a 0,12 en '
                     '1.140 pacientes).'),
         ('Estado', 'Parcial (E4): retrospectivo, menos del 1 % de la varianza; los autores descartan su uso como '
                    'prueba clínica.', ESTADO['Parcial'])],
        'Columnas de OR por decil y bosque por ancestría (P1286)', _fig_amar21,
        [dict(title='Kraepelin', pill='E · P1286', body=[
            'Los autores lo leen como apoyo a un biotipo «nuclear» de manía-depresión-intervalo, más sensible al '
            'litio.']),
         dict(title='Precedente', pill='E · P665', body=[
            'La carga de esquizofrenia ya se había asociado a peor respuesta en la misma cohorte (2018).']),
         dict(title='Lectura', pill='I', body=[
            'El GWAS de ConLiGen, en la p. %d; la carga de depresión en el curso, en la p. %d.'
            % (_pgk('p102'), pg_new('song24'))])],
        'amar21')


# ================================================================== Schubert 2021: puntuaciones combinadas
_SR2 = [('TB', None, '0,24'), ('Esquizofrenia', 0.82, '0,0005'), ('Depresión mayor', 0.47, '0,009'),
        ('MET3: esq. + dep. + TB', 0.58, '0,004'), ('MET2: esq. + dep.', 0.91, '0,0003')]
_STILE = [('Esquizofrenia', '1,87', 'D10 · p = 0,04', OCHRE), ('Depresión mayor', '1,61', 'D8 · p = 0,04', GRAY),
          ('MET3', '1,92', 'D10 · p = 0,03', TEAL), ('MET2', '2,54', 'D10 · p = 0,002', RED)]


def _fig_schu21(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Varianza explicada de la respuesta (R² parcial de Nagelkerke, respondedor sí/no)')
    ya, yb = t0 + 24, t0 + 140
    g0 = x0 + 40
    Y = _scale(yb, ya, 0, 1.0)
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        it.append(line_top(g0, Y(v), x1, Y(v), stroke=LINE, lw=0.5))
        _rtext(it, g0 - 6, Y(v) + 3, '%s %%' % _f(v, 2), 'Roboto-Regular', 7.2, GRAY)
    cw = (x1 - g0) / 5.0
    for i, (lab, r2, p) in enumerate(_SR2):
        cx = g0 + cw * (i + 0.5)
        col = [PURPLE, OCHRE, GRAY, TEAL, RED][i]
        if r2 is None:
            ctext(it, cx, Y(0.12), 'n. s.', 'Roboto-Bold', 8.4, GRAY)
            ctext(it, cx, Y(0.12) + 11, 'p = ' + p, 'Roboto-Regular', 7.4, GRAY)
        else:
            it.append(rect_top(cx - 26, Y(r2), cx + 26, yb, 2, fill=_mix(col, 0.55), stroke=col, lw=0.6))
            ctext(it, cx, Y(r2) - 14, '%s %%' % _f(r2, 2), 'Roboto-Bold', 8.4, col)
            ctext(it, cx, Y(r2) - 4, 'p = ' + p, 'Roboto-Regular', 7.2, INK)
        ctext(it, cx, yb + 13, lab, 'Roboto-Medium', 7.6, INK)
    # fichas de decil
    y = yb + 40
    _sub(it, x0, y, 'OR de mala respuesta (Alda ≤ 6) en el decil más cargado con significación, frente al decil 1')
    w = (x1 - x0 - 30) / 4.0
    bt = y + 10
    for i, (lab, o, note, col) in enumerate(_STILE):
        bx = x0 + i * (w + 10)
        it.append(rect_top(bx, bt, bx + w, bt + 54, 5, fill=_mix(col, 0.12), stroke=col, lw=1.0))
        ctext(it, bx + w / 2, bt + 14, lab, 'Roboto-Medium', 7.8, INK)
        ctext(it, bx + w / 2, bt + 34, o, 'Roboto-Bold', 13.0, col)
        ctext(it, bx + w / 2, bt + 47, note, 'Roboto-Regular', 7.2, GRAY)
    # solapamiento
    y = bt + 80
    _sub(it, x0, y, 'Variantes compartidas entre puntuaciones: la de TB no aporta lo que aportan las otras dos')
    cy = y + 40
    for k, (a, b, pct, ca, cb, d) in enumerate((('Esquizofrenia', 'TB', '80 %', OCHRE, PURPLE, 14),
                                                 ('Esquizofrenia', 'Depresión', '13 %', OCHRE, GRAY, 40))):
        cx = x0 + 120 + k * 300
        r = 26
        dot(it, cx - d / 2, cy, r, None, stroke=ca, lw=1.6)
        dot(it, cx + d / 2, cy, r, None, stroke=cb, lw=1.6)
        _rtext(it, cx - d / 2 - r - 6, cy + 3, a, 'Roboto-Medium', 7.8, ca)
        it.append(text(cx + d / 2 + r + 6, cy + 3, b, 'Roboto-Medium', 7.8, cb))
        ctext(it, cx, cy + r + 15, 'variantes compartidas: %s' % pct, 'Roboto-Bold', 8.4, INK)
    return cy + r + 20


def schu21(n, part):
    _sync()
    return _lamf(
        n, part, 'Esquizofrenia más depresión: la puntuación combinada predice mejor (2021)', TAGL,
        _rel('E · P1287 (ConLi⁺Gen: 2.283 pacientes, 637 respondedores; PRS-CS y metaanálisis de GWAS con '
             'METACARPA)', 'amar21', 'coom21'),
        'Las cargas de esquizofrenia y de depresión predicen peor respuesta y la de TB no; combinar las dos primeras '
        'mejora algo la predicción, pero sigue por debajo del 1 %.',
        'Puntuaciones combinadas (P1287)',
        [('Muestra', '2.283 pacientes de ConLi⁺Gen; respondedores (Alda ≥ 7), el 27,9 %; edad media de 50 frente a '
                     '46 años.'),
         ('Hallazgo', 'MET2 explicó el 0,91 % y su decil superior tuvo 2,5 veces más probabilidad de mala respuesta '
                      'que el inferior.'),
         ('TB', 'La carga de TB no se asoció (p = 0,24) pese a una potencia similar a la de esquizofrenia en el '
                'cálculo de los autores.'),
         ('Vías', 'Las variantes compartidas de esquizofrenia y depresión apuntan a histonas y a genes de diabetes y '
                  'metabolismo de la glucosa (exploratorio).'),
         ('Estado', 'Parcial (E4): misma cohorte que las puntuaciones simples; sin réplica externa.',
          ESTADO['Parcial'])],
        'Columnas de R², fichas de decil y solapamiento (P1287)', _fig_schu21,
        [dict(title='Histonas', pill='E · P1287', body=[
            'El litio inhibe las desacetilasas de histonas en modelos animales; la coincidencia sugiere una vía '
            'epigenética.']),
         dict(title='Método', pill='E · P1287', body=[
            'Los autores aconsejan combinar solo los rasgos que ya se asocian por separado: MET3 fue peor que MET2.']),
         dict(title='Lectura', pill='I', body=[
            'La carga de depresión sola, en la p. %d; los modelos con datos clínicos, en la p. %d.'
            % (pg_new('amar21'), pg_new('lirsq'))])],
        'schu21')


# ================================================================== Coombes 2021 y Ercis 2026: TDAH, depresión y familia
_CROWS = [('ConLi⁺Gen · 2.510 pacientes · modelo con las tres puntuaciones (P1288, 2021)', NAVY, [
              ('Puntuación de TDAH', -0.14, -0.24, -0.03, '0,010'),
              ('Puntuación de depresión mayor', -0.16, -0.27, -0.04, '0,005')]),
          ('Biobanco de la Clínica Mayo · 716 pacientes · puntuaciones (P1289, 2026)', PURPLE, [
              ('Puntuación de TB (sola)', 0.22, None, None, '0,041'),
              ('Puntuación de TB (modelo conjunto)', 0.31, None, None, '0,008'),
              ('Puntuación de depresión (sola)', -0.28, None, None, '0,01'),
              ('Puntuación de depresión (conjunto)', -0.29, None, None, '0,020'),
              ('Puntuación de TDAH (sola)', -0.24, None, None, '0,028')]),
          ('Biobanco de la Clínica Mayo · antecedentes en familiares de primer grado (P1289)', OCHRE, [
              ('Familiar con TB (solo)', -0.57, None, None, '0,015'),
              ('Familiar con TB (modelo conjunto)', -0.71, None, None, '0,039'),
              ('Familiar con trastorno por alcohol', -0.44, None, None, '0,045'),
              ('Familiar con ansiedad', -0.61, None, None, '0,050')])]


def _fig_coom21(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'β sobre la respuesta al litio (puntos de la escala de Alda; IC 95 % cuando se publicó)')
    g0, g1 = x0 + 230, x1 - 70
    X = _scale(g0, g1, -0.9, 0.5)
    y = t0 + 12
    ytop = y + 8
    for grp, col, rows in _CROWS:
        y += 20
        it.append(text(x0, y + 3, grp, 'Roboto-Bold', 7.8, col))
        for lab, b, lo, hi, p in rows:
            y += 17
            _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 7.8, INK)
            if lo is not None:
                _whisk(it, X, y, lo, hi, col, lw=1.3)
            _mark(it, X(b), y, col, True, 4.2)
            xr = X(hi) if hi is not None else X(b)
            xl = X(lo) if lo is not None else X(b)
            if b < 0:
                _rtext(it, xl - 7, y + 3, _f(b, 2), 'Roboto-Medium', 7.4, col)
            else:
                it.append(text(xr + 7, y + 3, '+' + _f(b, 2), 'Roboto-Medium', 7.4, col))
            _rtext(it, x1, y + 3, 'p = ' + p, 'Roboto-Regular', 7.2, GRAY)
    y += 12
    it.append(line_top(X(0), ytop, X(0), y, stroke=GRAY, lw=0.8))
    for v in (-0.8, -0.4, 0, 0.4):
        ctext(it, X(v), y + 11, ('+' if v > 0 else '') + _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    ctext(it, X(-0.45), y + 24, '← peor respuesta', 'Roboto-Regular', 7.4, RED)
    ctext(it, X(0.3), y + 24, 'mejor respuesta →', 'Roboto-Regular', 7.4, TEAL)
    y += 40
    _box(it, x0, y, x0 + 270, y + 48, ['Adherencia (P1288)', 'Más carga de esquizofrenia, más incumplimiento:',
                                       'OR 1,61 (1,34–1,93), p = 2 × 10⁻⁷'], _mix(OCHRE, 0.10), OCHRE, 8.0)
    _box(it, x0 + 290, y, x1, y + 48, ['Ajuste clínico (P1289)', 'Con inicio, ciclación rápida y subtipo, solo el',
                                       'alcohol familiar sigue; las puntuaciones, intactas'], _mix(PURPLE, 0.08),
         PURPLE, 8.0)
    return y + 52


def coom21(n, part):
    _sync()
    return _lamf(
        n, part, 'TDAH, depresión y familia: dos cohortes, la misma dirección (2021–2026)', TAGL,
        _rel('E · P1288 (ConLi⁺Gen, 2.510 pacientes; lassosum) y P1289 (biobanco de la Clínica Mayo, 716 pacientes; '
             'antecedentes por cuestionario)', 'schu21', 'amar23'),
        'Las cargas de TDAH y de depresión empeoran la respuesta en ambas cohortes; en la de la Clínica Mayo, la carga '
        'de TB la mejora y un familiar con TB la empeora.',
        'Puntuaciones y antecedentes familiares (P1288, P1289)',
        [('ConLi⁺Gen', 'Con las tres puntuaciones en un modelo, TDAH y depresión predicen peor respuesta; la de '
                       'esquizofrenia actúa a través de la adherencia.'),
         ('Mayo', 'Alda A ajustada por la suma B; la puntuación de TB es la única asociada a mejor respuesta.'),
         ('Paradoja', 'Tener un familiar con TB empeora la respuesta mientras que la carga poligénica de TB la mejora: '
                      'los dos índices no miden lo mismo.'),
         ('Utilidad', 'Los autores proponen combinar historia familiar y puntuaciones, por su papel independiente y '
                      'complementario.'),
         ('Estado', 'Parcial (E4): dirección replicada para depresión y TDAH; el signo de la carga de TB difiere '
                    'entre cohortes (nulo en P1287).', ESTADO['Parcial'])],
        'Tira de β por cohorte y fuente (P1288, P1289)', _fig_coom21,
        [dict(title='Exploratorio', pill='E · P1289', body=[
            'El estudio de la Clínica Mayo se declara exploratorio: sin corrección por pruebas múltiples ni '
            'réplica.']),
         dict(title='Clínica', pill='I', body=[
            'La comorbilidad con TDAH y ansiedad y el alcohol en la familia dibujan el perfil del no respondedor.']),
         dict(title='Lectura', pill='I', body=[
            'El TDAH infantil y el litio, en la p. %d; el fenotipo clásico del respondedor, en la p. %d.'
            % (pg_new('nune22'), pg_new('nune21'))])],
        'coom21')


# ================================================================== Amare 2023: puntuación propia de respuesta
_LDEC = [(44, 236, None), (60, 237, 1.59), (54, 237, 1.32), (70, 237, 1.87), (59, 236, 1.50), (62, 237, 1.83),
         (76, 237, 2.27), (68, 237, 1.91), (78, 237, 2.33), (89, 236, 3.47)]
_LSIG = [False, True, False, True, False, True, True, True, True, True]


def _fig_amar23(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Respondedores (Alda ≥ 7) en cada decil de la puntuación de respuesta al litio (Li⁺PGS)')
    ya, yb = t0 + 34, t0 + 196
    g0, g1 = x0 + 40, x1 - 10
    Y = _scale(yb, ya, 0, 42)
    for v in (0, 10, 20, 30, 40):
        it.append(line_top(g0, Y(v), g1, Y(v), stroke=LINE, lw=0.5))
        _rtext(it, g0 - 6, Y(v) + 3, '%d %%' % v, 'Roboto-Regular', 7.4, GRAY)
    it.append(line_top(g0, Y(27.9), g1, Y(27.9), stroke=RED, lw=0.9))
    it.append(text(g0 + 3, Y(27.9) + 10, 'media 27,9 %', 'Roboto-Bold', 6.8, RED))
    cw = (g1 - g0) / 10.0
    for i, (r, nn, o) in enumerate(_LDEC):
        cx = g0 + cw * (i + 0.5)
        pct = 100.0 * r / nn
        col = PURPLE if _LSIG[i] else GRAY
        if i == 0:
            col = NAVY
        it.append(rect_top(cx - cw * 0.34, Y(pct), cx + cw * 0.34, yb, 2, fill=_mix(col, 0.5), stroke=col, lw=0.6))
        ctext(it, cx, Y(pct) - 4, '%s %%' % _f(pct, 1), 'Roboto-Bold', 7.6, col)
        ctext(it, cx, yb + 12, 'D%d' % (i + 1), 'Roboto-Medium', 7.6, INK)
        ctext(it, cx, yb + 24, 'ref.' if o is None else 'OR ' + _f(o, 2), 'Roboto-Regular', 7.2,
              NAVY if o is None else col)
    it.append(text(g0, yb + 40, 'OR ajustada frente a D1; barra gris: IC 95 % que incluye el 1. Puntuación calculada '
                                'dejando fuera, cada vez, el 20 % que se puntúa.', 'Roboto-Regular', 7.4, GRAY))
    y = yb + 60
    w = (x1 - x0 - 20) / 3.0
    for i, (lines, col) in enumerate(((['Réplica alemana (191)', 'PsyCourse y BipoLife: p = 3,9 × 10⁻⁴,',
                                        'R² 0,9 % (sí/no); continua, n. s.'], TEAL),
                                      (['GWAS de respuesta', 'Un locus junto a STMND1:', 'rs9396756, p = 2,7 × 10⁻⁸'],
                                       NAVY),
                                      (['36 genes candidatos', 'Vías muscarínicas M1 y M3 y del', 'glutamato '
                                        'metabotrópico III'], PURPLE))):
        _box(it, x0 + i * (w + 10), y, x0 + i * (w + 10) + w, y + 56, lines, _mix(col, 0.08), col, 8.0)
    return y + 60


def amar23(n, part):
    _sync()
    return _lamf(
        n, part, 'Una puntuación de la propia respuesta al litio: 3,5 veces en los extremos (2023)', TAGL,
        _rel('E · P1290 (ConLi⁺Gen: 2.367 pacientes europeos de 13 países; GWAS de respuesta y PRS-CS en cinco '
             'particiones; réplica en 191 pacientes alemanes)', 'coom21', 'shar25'),
        'Construida a partir del GWAS de la propia respuesta, la puntuación explica el 1,9–2,6 % y separa bien los '
        'deciles extremos; se replicó solo en la medida categórica.',
        'Puntuación de respuesta (P1290)',
        [('Diseño', 'El GWAS se calcula en el 80 % de la cohorte y la puntuación en el 20 % restante, cinco veces, '
                    'para evitar la circularidad.'),
         ('Hallazgo', 'OR 1,39 (1,26–1,54) por DE; R² del 1,9 % (sí/no, p = 9,8 × 10⁻¹²) y del 2,6 % (continua). El '
                      'decil 10, OR 3,47 frente al decil 1.'),
         ('Biología', 'Las vías muscarínicas activan la proteína cinasa C, central en las hipótesis del TB; el '
                      'glutamato III frena la cascada del AMPc.'),
         ('Límite', 'Sin dosis, litemias ni fármacos que alteren su aclaramiento (IECA, diuréticos, AINE); solo '
                    'ancestría europea.'),
         ('Estado', 'Parcial (E4): replicada en la medida categórica en una muestra pequeña; no prospectiva.',
          ESTADO['Parcial'])],
        'Barras de respuesta por decil y tres hallazgos (P1290)', _fig_amar23,
        [dict(title='Signo', pill='E · P1290', body=[
            'A diferencia de las cargas de esquizofrenia o depresión, aquí más carga significa más respuesta.']),
         dict(title='Precisión', pill='E · P1290', body=[
            'Los autores advierten que una puntuación del 2 % no predice la respuesta de un paciente concreto.']),
         dict(title='Lectura', pill='I', body=[
            'Las vías por separado, en la p. %d; el locus del cromosoma 21 de 2016, en la p. %d.'
            % (pg_new('shar25'), _pgk('p102'))])],
        'amar23')


# ================================================================== Sharew 2025: puntuaciones por vías
_PW = [('Acetilcolina', 1.34, 1.22, 1.49, True, 1.54, ''), ('GABA', 1.15, 1.05, 1.27, True, 0.30, 'replicada'),
       ('Canales de calcio', 1.10, 0.99, 1.21, False, 0.30, ''), ('Mitocondria', 0.82, 0.74, 0.91, True, 1.16, ''),
       ('Glutamato', 0.98, 0.89, 1.08, False, None, ''), ('Ritmo circadiano', 1.09, 0.99, 1.21, False, 0.20,
                                                          'replicada (continua)'),
       ('Dopamina', 1.03, 0.94, 1.14, False, None, ''), ('GSK', 1.09, 0.99, 1.21, False, 0.60, ''),
       ('NMDA', 0.93, 0.84, 1.02, False, None, '')]


def _fig_shar25(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR de buena respuesta por DE de cada puntuación de vía (IC 95 %, escala log.)')
    g0, g1 = x0 + 120, x0 + 360
    X = _logx(g0, g1, 0.7, 1.6)
    y = t0 + 14
    ytop = y + 8
    it.append(text(x0 + 380, y + 4, 'R² continua', 'Roboto-Bold', 7.6, NAVY))
    it.append(text(x0 + 450, y + 4, 'Réplica (207)', 'Roboto-Bold', 7.6, NAVY))
    for lab, o, lo, hi, sig, r2, rep in _PW:
        y += 21
        col = (PURPLE if o > 1 else TEAL) if sig else GRAY
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.0, INK)
        _whisk(it, X, y, lo, hi, col, lw=1.3)
        _mark(it, X(o), y, col, sig, 4.4)
        it.append(text(x0 + 380, y + 3, '—' if r2 is None else '%s %%' % _f(r2, 2),
                       'Roboto-Bold' if r2 is not None and r2 >= 0.3 else 'Roboto-Regular', 7.8,
                       INK if r2 is not None else GRAY))
        if rep:
            it.append(text(x0 + 450, y + 3, rep, 'Roboto-Bold', 7.6, TEAL))
    y += 12
    it.append(line_top(X(1.0), ytop, X(1.0), y, stroke=GRAY, lw=0.8))
    for v in (0.7, 0.85, 1.0, 1.25, 1.6):
        ctext(it, X(v), y + 11, _f(v, 2) if v in (0.85, 1.25) else _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    y += 24
    it.append(text(x0, y, 'Punto lleno: significativo tras Benjamini-Hochberg en la medida categórica. Decil 10 frente '
                          'al 1: acetilcolina, OR 3,03; mitocondria, 0,52.', 'Roboto-Regular', 7.4, GRAY))
    # comparación
    y += 28
    _sub(it, x0, y, 'Vías combinadas frente a la puntuación genómica completa (R², %)')
    W = _scale(x0 + 170, x1 - 60, 0, 4.0)
    for lab, a, b, col in (('Seis vías combinadas', 3.71, 3.18, PURPLE), ('Genoma completo', 2.87, 2.69, NAVY)):
        y += 22
        _rtext(it, x0 + 160, y + 3, lab, 'Roboto-Medium', 8.0, INK)
        it.append(rect_top(x0 + 170, y - 8, W(a), y, 1, fill=_mix(col, 0.6), stroke=col, lw=0.5))
        it.append(rect_top(x0 + 170, y + 1, W(b), y + 8, 1, fill=_mix(col, 0.25), stroke=col, lw=0.5))
        it.append(text(W(a) + 5, y - 1, '%s (sí/no)' % _f(a, 2), 'Roboto-Bold', 7.4, col))
        it.append(text(W(b) + 5, y + 8, '%s (continua)' % _f(b, 2), 'Roboto-Regular', 7.2, col))
    y += 22
    it.append(text(x0, y, 'Diferencia no significativa (p = 0,58 y 0,88): igual rendimiento con 38.933 SNP de 942 genes.',
                   'Roboto-Medium', 7.6, INK))
    return y + 6


def shar25(n, part):
    _sync()
    return _lamf(
        n, part, 'Nueve vías del litio en el genoma: acetilcolina, GABA y mitocondria (2025)', TAGL,
        _rel('E · P1291 (ConLi⁺Gen, 2.367 pacientes europeos; puntuaciones con genes de vías tomadas de la literatura; '
             'cálculo dejando fuera cada país; réplica en 207)', 'amar23', 'lirsq'),
        'Las puntuaciones restringidas a las vías sobre las que actúa el litio rinden como la genómica completa y '
        'se pueden interpretar; solo GABA y el ritmo circadiano se replicaron.',
        'Puntuaciones por vías (P1291)',
        [('Vías', 'Acetilcolina, GABA, glutamato, dopamina, canales de calcio, mitocondria, ritmo circadiano, GSK y '
                  'NMDA, elegidas por revisión narrativa.'),
         ('Hallazgo', 'Más carga en acetilcolina, GABA, calcio, GSK y ritmo circadiano, mejor respuesta; más carga en '
                      'genes mitocondriales, peor.'),
         ('Réplica', 'En PsyCourse y BipoLife (207), GABA (OR 1,53; R² 2,7 %) y circadiano (continua); las demás, no '
                     '(posible error de tipo II).'),
         ('Ventaja', 'Menos variantes y una lectura biológica: posibles dianas y reposicionamiento de fármacos.'),
         ('Estado', 'Parcial (E4): dos vías replicadas; varianza total del 3,7 % como máximo.', ESTADO['Parcial'])],
        'Bosque de vías y barras comparadas (P1291)', _fig_shar25,
        [dict(title='Mitocondria', pill='E · P1291', body=[
            'En las neuronas derivadas de células madre de respondedores, el litio corrige la hiperexcitabilidad; '
            'aquí la carga mitocondrial resta.']),
         dict(title='Acetilcolina', pill='E · P1290', body=[
            'Coincide con las vías muscarínicas halladas con la puntuación genómica de 2023.']),
         dict(title='Lectura', pill='I', body=[
            'Ritmos circadianos y TB, en la p. %d; cuánto explica cada enfoque, en la p. %d.'
            % (pg_new('mans06'), pg_new('lirsq'))])],
        'shar25')


# ================================================================== Escalera de varianza explicada
_LAD = [('Puntuación de depresión mayor', 2021, 0.7, 'P1286', PURPLE),
        ('Puntuación de esquizofrenia', 2021, 0.82, 'P1287', PURPLE),
        ('Esquizofrenia + depresión (MET2)', 2021, 0.91, 'P1287', PURPLE),
        ('Puntuación de respuesta (Li⁺PGS)', 2023, 1.9, 'P1290', PURPLE),
        ('Puntuación genómica (país fuera)', 2025, 2.87, 'P1291', PURPLE),
        ('Seis vías combinadas', 2025, 3.71, 'P1291', PURPLE),
        ('Clínica + puntuaciones, modelo lineal', 2022, 5.1, 'P1293', TEAL),
        ('Solo clínica, bosque aleatorio', 2022, 8.1, 'P1293', OCHRE),
        ('60 rasgos poligénicos (mt-PGS)', 2026, 9.11, 'P1292', PURPLE),
        ('Estratos poligénicos + clínica', 2022, 13.7, 'P1293', TEAL)]


def _fig_lirsq(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Porcentaje de la varianza de la respuesta (escala de Alda) explicado por cada enfoque')
    g0, g1 = x0 + 230, x1 - 70
    W = _scale(g0, g1, 0, 15)
    y = t0 + 18
    ytop = y
    for v in (0, 5, 10, 15):
        it.append(line_top(W(v), ytop, W(v), ytop + 10 * 22 + 8, stroke=LINE, lw=0.5))
    for lab, yr, v, ref, col in _LAD:
        y += 22
        _rtext(it, g0 - 10, y + 3, '%s · %d' % (lab, yr), 'Roboto-Medium', 8.0, INK)
        it.append(rect_top(g0, y - 7, W(v), y + 7, 2, fill=_mix(col, 0.55), stroke=col, lw=0.6))
        it.append(text(W(v) + 6, y + 3, '%s %%' % _f(v, 2 if v < 1 or v in (2.87, 3.71, 9.11) else 1),
                       'Roboto-Bold', 8.0, col))
        _rtext(it, x1, y + 3, ref, 'Roboto-Regular', 7.2, GRAY)
    y += 18
    for v in (0, 5, 10, 15):
        ctext(it, W(v), y, '%d %%' % v, 'Roboto-Regular', 7.4, GRAY)
    y += 18
    _legend(it, x0, y, [('solo genética', _mix(PURPLE, 0.55), 'sq'), ('solo clínica', _mix(OCHRE, 0.55), 'sq'),
                        ('genética y clínica', _mix(TEAL, 0.55), 'sq')], size=7.8)
    y += 22
    it.append(text(x0, y, 'Métricas no idénticas: R² o pseudo-R² según el estudio, en la medida sí/no o continua que '
                          'cada autor destaca. Todas en la cohorte ConLi⁺Gen.', 'Roboto-Regular', 7.4, GRAY))
    y += 14
    w = (x1 - x0 - 10) / 2.0
    _box(it, x0, y, x0 + w, y + 54, ['Discriminación (P1292)', 'mt-PGS: AUC 0,68 (0,65–0,72); el grupo',
                                     'de rasgos psiquiátricos aporta más'], _mix(PURPLE, 0.08), PURPLE, 8.0)
    _box(it, x0 + w + 10, y, x1, y + 54, ['Revisión de 2024 (P1298)', 'Resultados preliminares; la aplicación',
                                          'clínica no se prevé a corto plazo'], _mix(RED, 0.08), RED, 8.0)
    return y + 56


def lirsq(n, part):
    _sync()
    return _lamf(
        n, part, '¿Cuánto explica la genética de la respuesta al litio? Una escalera', TAGL,
        _rel('E · P1286–P1293 (ConLi⁺Gen, 2021–2026; aprendizaje automático con validación por centro y conjunto de '
             'prueba independiente) y P1298 (revisión, 2024)', 'shar25', 'nune21'),
        'Cada puntuación sola explica menos del 3 %; combinar rasgos llega al 9 % y estratificar por genética antes '
        'de modelar la clínica, al 13,7 %, aún sin prueba prospectiva.',
        'Del 1 % al 14 % (P1286–P1298)',
        [('Simple', 'Una puntuación de un solo trastorno explica menos del 1 %; la de la propia respuesta, en torno '
                    'al 2 %.'),
         ('Combinada', 'Sumar rasgos (vías, 60 fenotipos en cinco grupos) multiplica la varianza explicada, hasta '
                       'el 5,7–9,1 % del mt-PGS (P1292).'),
         ('Clínica', 'Con 1.034 pacientes de diez centros, los datos clínicos solos (8,1 %) superaron a la '
                     'combinación lineal con puntuaciones (5,1 %).'),
         ('Estratos', 'Separar primero a los pacientes por su carga de depresión y esquizofrenia y entrenar después '
                      'con la clínica dio el 13,7 % (P1293).'),
         ('Estado', 'Sin probar (E4): ningún modelo se ha validado de forma prospectiva ni en otras ancestrías.',
          ESTADO['Sin probar'])],
        'Escalera de varianza explicada (P1286–P1298)', _fig_lirsq,
        [dict(title='Clínica primero', pill='E · P1293', body=[
            'El predictor más potente sigue siendo la historia clínica; la genética sirve hoy para estratificar, no '
            'para decidir.']),
         dict(title='Comparación', pill='I', body=[
            'Para la esquizofrenia y los antipsicóticos, las puntuaciones explican del 1 al 3 % (citado en P1291).']),
         dict(title='Lectura', pill='I', body=[
            'El fenotipo clásico que mejor separa la genética, en la p. %d; las puntuaciones simples, en la p. %d.'
            % (pg_new('nune21'), pg_new('amar21'))])],
        'lirsq')


# ================================================================== Nunes 2021: ejemplares clínicos
_NEX = [('Curso completamente episódico', 3.4, 100.0), ('Sin ciclación rápida', 47.2, 98.3),
        ('Sin psicosis a lo largo de la vida', 37.1, 83.3), ('Familiar con trastorno del ánimo', 55.3, 35.2),
        ('Ideación suicida a lo largo de la vida', 61.3, 34.0), ('Trastorno de ansiedad generalizada', 41.2, 3.6),
        ('Abuso de sustancias', 37.9, 2.0), ('Trastorno de pánico', 27.9, 2.1), ('Ansiedad social', 26.6, 0.0)]
_NAUC = [('Mejores ejemplares (79)', 0.88, 0.83, 0.98, PURPLE), ('Todos (321)', 0.70, 0.62, 0.75, NAVY),
         ('Peores ejemplares (81)', 0.66, 0.61, 0.80, GRAY)]


def _fig_nune21(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Mejores ejemplares: no respondedores (207) frente a respondedores (110), % con el rasgo')
    g0, g1 = x0 + 246, x1 - 20
    X = _scale(g0, g1, 0, 100)
    y = t0 + 14
    ytop = y + 8
    for lab, nr, lr in _NEX:
        y += 21
        _rtext(it, g0 - 28, y + 3, lab, 'Roboto-Medium', 8.0, INK)
        it.append(line_top(X(nr), y, X(lr), y, stroke=_mix(NAVY, 0.35), lw=2.2))
        _mark(it, X(nr), y, RED, True, 4.6)
        _mark(it, X(lr), y, TEAL, True, 4.6)
        lft, rgt = (nr, lr) if nr < lr else (lr, nr)
        cl, cr = (RED, TEAL) if nr < lr else (TEAL, RED)
        _rtext(it, X(lft) - 8, y + 3, _f(lft, 1).replace(',0', ''), 'Roboto-Regular', 7.2, cl)
        it.append(text(X(rgt) + 8, y + 3, _f(rgt, 1).replace(',0', ''), 'Roboto-Regular', 7.2, cr))
    y += 12
    for v in (0, 25, 50, 75, 100):
        it.append(line_top(X(v), ytop, X(v), y, stroke=LINE, lw=0.4))
        ctext(it, X(v), y + 11, '%d %%' % v, 'Roboto-Regular', 7.4, GRAY)
    _legend(it, x0, y + 28, [('no respondedores', RED, 'dot'), ('respondedores', TEAL, 'dot')], size=7.8)
    it.append(text(x0 + 220, y + 28, 'Inicio: mediana de 19 frente a 28 años (p < 0,00001).', 'Roboto-Medium', 7.8,
                   INK))
    # AUC
    y += 56
    _sub(it, x0, y, 'Clasificación genética de la respuesta según el grupo (AUC, mediana e intervalo intercuartílico)')
    A = _scale(g0, g1, 0.5, 1.0)
    yt = y + 6
    for lab, m, lo, hi, col in _NAUC:
        y += 22
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.0, INK)
        it.append(rect_top(A(lo), y - 6, A(hi), y + 6, 2, fill=_mix(col, 0.3), stroke=col, lw=0.8))
        it.append(line_top(A(m), y - 7, A(m), y + 7, stroke=col, lw=2.0))
        it.append(text(A(hi) + 6, y + 3, _f(m, 2), 'Roboto-Bold', 8.0, col))
    y += 12
    it.append(line_top(A(0.5), yt, A(0.5), y, stroke=GRAY, lw=0.6))
    for v in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        ctext(it, A(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    return y + 16


def nune21(n, part):
    _sync()
    return _lamf(
        n, part, 'El respondedor clásico al litio también se distingue en el genoma (2021)', TAGL,
        _rel('E · P1294 (1.266 pacientes de 7 centros, 180 variables clínicas; bosques aleatorios por centro; 321 '
             'genotipados en Halifax con 47.465 SNP)', 'lirsq', 'herr24c'),
        'Los pacientes cuyo perfil clínico predice la respuesta en todos los centros son también los que mejor separa '
        'la genética: AUC 0,88 frente a 0,66 en los peores ejemplares.',
        'Puntuación de ejemplar clínico (P1294)',
        [('Idea', 'Un modelo por centro predice a cada paciente de los demás; el ejemplar es aquel en el que todos '
                  'los centros aciertan y coinciden.'),
         ('Perfil', 'El mejor respondedor tiene inicio tardío, curso episódico, sin ciclación rápida ni psicosis no '
                    'congruente y poca comorbilidad.'),
         ('Genética', 'Sin usar datos clínicos, la regresión con SNP separa mejor a los ejemplares (MCC 0,58 frente a '
                      '0,29 y 0,32; p = 0,004).'),
         ('Vías', 'Señal muscarínica M1/M3, proteína G q/o, receptor H1 de histamina y secretasa del amiloide (FDR '
                  '< 0,05).'),
         ('Estado', 'Parcial (E4): un solo centro genotipado y 321 pacientes; la AUC puede estar inflada.',
          ESTADO['Parcial'])],
        'Pesas clínicas e intervalos de AUC (P1294)', _fig_nune21,
        [dict(title='Consejo', pill='E · P1294', body=[
            'Litio de primera línea en el perfil del respondedor ejemplar; no en el del no respondedor; prueba '
            'limitada en el resto.']),
         dict(title='Muscarínicos', pill='E · P1294', body=[
            'La misma vía M1/M3 reaparece en la puntuación genómica de 2023 y en la de vías de 2025.']),
         dict(title='Lectura', pill='I', body=[
            'Kraepelin y el subtipo clásico, en la p. %d; la puntuación de respuesta, en la p. %d.'
            % (pg_new('char17'), pg_new('amar23'))])],
        'nune21')


# ================================================================== Herrera-Rivero 2024: TB I frente a TB II
_HROW = [('Episodios maníacos', 'S', (1, 1, 0)), ('Episodios depresivos', 'S', (1, 1, 1)),
         ('Abuso de alcohol', 'S', (1, 1, 0)), ('Abuso de sustancias', 'S', (1, 1, 0)), ('Psicosis', 'S', (1, 1, 0)),
         ('Ideación suicida', 'S', (1, 1, 0)), ('Puntuación de insomnio', 'P', (1, 1, 1)),
         ('Puntuación de diabetes tipo 2', 'P', (1, 1, 0)), ('Puntuación de hipertensión', 'P', (1, 1, 0))]
_HGEN = [('CSMD2', 12), ('RNLS', 12), ('FGD4', 12), ('ADGRD1', 12), ('GRIN2A', 12), ('DNAH14', 11), ('TTC39B', 11),
         ('ALPK1', 10), ('MTSS1', 8), ('ELOVL6', 7), ('TNRC6C', 7)]


def _fig_herr24c(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Asociación inversa de la respuesta al litio (Alda total) con cada rasgo, por subtipo')
    c0 = x0 + 150
    cw = 52
    y = t0 + 28
    for j, lab in enumerate(('Todos', 'TB I', 'TB II')):
        ctext(it, c0 + cw * (j + 0.5), y, lab, 'Roboto-Bold', 8.2, NAVY)
    ctext(it, c0 + cw * 0.5, y + 10, '2.064', 'Roboto-Regular', 7.0, GRAY)
    ctext(it, c0 + cw * 1.5, y + 10, '1.669', 'Roboto-Regular', 7.0, GRAY)
    ctext(it, c0 + cw * 2.5, y + 10, '370', 'Roboto-Regular', 7.0, GRAY)
    y += 14
    for k, (lab, kind, cells) in enumerate(_HROW):
        y += 22
        if k == 6:
            it.append(line_top(x0, y - 12, c0 + 3 * cw, y - 12, stroke=LINE, lw=0.6))
        _rtext(it, c0 - 8, y + 3, lab, 'Roboto-Medium', 7.8, INK)
        for j, v in enumerate(cells):
            cx = c0 + cw * (j + 0.5)
            if v:
                _mark(it, cx, y, PURPLE if kind == 'S' else OCHRE, kind == 'S', 5.0)
            else:
                ctext(it, cx, y + 3, '–', 'Roboto-Regular', 8.0, GRAY)
    y += 22
    _legend(it, x0, y, [('FDR < 0,05 (síntomas, hasta 853)', PURPLE, 'dot'),
                        ('solo nominal (puntuaciones, 2.064)', OCHRE, 'open')], size=7.4)
    # pleiotropía
    bx = c0 + 3 * cw + 50
    it.append(text(bx - 40, t0 + 28, 'Genes de respuesta al litio (P1290) asociados', 'Roboto-Bold', 8.2, NAVY))
    it.append(text(bx - 40, t0 + 39, 'con más rasgos (máximo 12, p < 0,01)', 'Roboto-Bold', 8.2, NAVY))
    B = _scale(bx + 20, x1 - 30, 0, 12)
    yy = t0 + 50
    for g, v in _HGEN:
        yy += 19
        _rtext(it, bx + 14, yy + 3, g, 'Roboto-Medium', 7.8, INK)
        it.append(rect_top(bx + 20, yy - 6, B(v), yy + 6, 2, fill=_mix(NAVY, 0.45), stroke=NAVY, lw=0.5))
        it.append(text(B(v) + 4, yy + 3, str(v), 'Roboto-Bold', 7.6, NAVY))
    y = max(y, yy) + 30
    it.append(text(x0, y, 'Con más respuesta, menos carga de manía, depresión, alcohol, sustancias, psicosis e ideación '
                          'suicida en el TB I; en el TB II, solo de depresión.', 'Roboto-Bold', 7.8, RED))
    y += 14
    it.append(text(x0, y, 'Respondedores: 28,2 % en el TB I y 34,1 % en el TB II, con Alda media casi igual (4,2 y '
                          '4,6).', 'Roboto-Regular', 7.6, INK))
    return y + 6


def herr24c(n, part):
    _sync()
    return _lamf(
        n, part, 'El litio rinde distinto en el TB I y en el TB II: síntomas y genes (2024)', TAGL,
        _rel('E · P1295 (ConLi⁺Gen: 2.064 pacientes, 1.669 TB I y 370 TB II; 9.374 SNP de 34 genes de respuesta; '
             'puntuaciones del PGS Catalog)', 'nune21', 'herr24i'),
        'En el TB I, responder al litio se asocia a menos carga de casi todos los síntomas; en el TB II, solo de '
        'depresión. Los genes de respuesta se asocian también a rasgos clínicos y médicos.',
        'Respuesta, síntomas y comorbilidad médica (P1295)',
        [('Síntomas', 'Seis variables clínicas disponibles en 853 pacientes del primer lote; regresión robusta '
                      'ajustada por sexo, edad e inicio.'),
         ('Médica', 'Más respuesta, menos carga poligénica de diabetes e hipertensión (TB I) y de insomnio (ambos); '
                    'ninguna supera la corrección FDR.'),
         ('Genes', '32 de 34 genes se asocian de forma sugestiva a algún rasgo; renalasa (RNLS), CSMD2 y GRIN2A, los '
                   'más repetidos.'),
         ('RNLS', 'Regula la presión arterial y la función renal y cardíaca, órganos que el litio afecta; sus niveles '
                  'son menores en la esquizofrenia.'),
         ('Estado', 'Propuesta (E4): exploratorio, umbrales nominales y TB II con poca muestra.',
          ESTADO['Propuesta'])],
        'Matriz de asociaciones y barras de pleiotropía (P1295)', _fig_herr24c,
        [dict(title='Manía', pill='E · P1295', body=[
            'Los genes de respuesta se asocian más al número de episodios maníacos que al de depresivos, en ambos '
            'subtipos.']),
         dict(title='Sueño', pill='E · P1295', body=[
            'La carga de insomnio es la única asociada en todos los grupos: posible puente entre litio y ritmos.']),
         dict(title='Lectura', pill='I', body=[
            'El TB II frente al TB I en la clínica, en la p. %d; la genética de la inmunidad, en la p. %d.'
            % (pg_new('bp1bp2'), pg_new('herr24i'))])],
        'herr24c')


# ================================================================== Herrera-Rivero 2024 (inmunidad) y Ehret 2013 (BDNF)
_FUN = [('4.925 genes inmunitarios', 'MSigDB e InnateDB', 1.0, NAVY),
        ('701.031 SNP en 2.111 pacientes', '606 respondedores (28,7 %)', 0.9, NAVY),
        ('0 SNP con p < 5 × 10⁻⁸', 'ninguna señal genómica', 0.78, RED),
        ('3 genes con p < 10⁻⁵', 'FAT3, ADAMTS5 y GRID2', 0.64, OCHRE),
        ('42 genes con p < 10⁻⁴', 'umbral exploratorio', 0.52, PURPLE),
        ('5 genes en varias medidas de respuesta', 'CNTNAP5, DSP, NFIB, BMPR1A, HAS3', 0.42, TEAL)]


def _fig_herr24i(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Del conjunto inmunitario a los candidatos: embudo de la respuesta al litio (P1296)')
    fx0, fx1 = x0, x0 + 380
    cx = (fx0 + fx1) / 2
    y = t0 + 16
    for lab, note, wfr, col in _FUN:
        w = (fx1 - fx0) * wfr
        it.append(rect_top(cx - w / 2, y, cx + w / 2, y + 34, 4, fill=_mix(col, 0.14), stroke=col, lw=1.0))
        ctext(it, cx, y + 15, lab, 'Roboto-Bold', 8.4, col)
        ctext(it, cx, y + 27, note, 'Roboto-Regular', 7.4, INK)
        y += 40
    it.append(text(fx0, y + 6, 'Anchuras esquemáticas, no proporcionales.', 'Roboto-Regular', 7.2, GRAY))
    # columna derecha
    rx = fx1 + 24
    yy = t0 + 16
    it.append(text(rx, yy + 10, 'Puntuaciones inmunitarias', 'Roboto-Bold', 8.4, NAVY))
    for lab, v, col in (('Publicadas', 32, NAVY), ('Nominales (p < 0,05)', 15, OCHRE), ('Tras FDR', 0, RED)):
        yy += 30
        it.append(text(rx, yy, lab, 'Roboto-Regular', 7.8, INK))
        it.append(text(rx + 150, yy, str(v), 'Roboto-Bold', 12.0, col))
    yy += 30
    it.append(text(rx, yy, 'Citocinas, leucocitos y', 'Roboto-Regular', 7.6, GRAY))
    it.append(text(rx, yy + 11, 'autoinmunidad; solapamiento', 'Roboto-Regular', 7.6, GRAY))
    it.append(text(rx, yy + 22, 'de SNP incompleto.', 'Roboto-Regular', 7.6, GRAY))
    yy += 44
    _box(it, rx - 4, yy, x1, yy + 72, ['BDNF Val66Met (P1297)', 'Metaanálisis de 5 estudios:', 'OR 2,67, p = 0,078',
                                       'sin predicción (2013)'], _mix(PURPLE, 0.08), PURPLE, 8.0)
    y = max(y + 26, yy + 92)
    it.append(text(x0, y, 'Vías de la red: adhesión celular, Wnt, neurotrofinas y receptores de linfocitos T y B; '
                          'convergen en la inhibición de GSK-3β por el litio.', 'Roboto-Medium', 7.8, INK))
    return y + 6


def herr24i(n, part):
    _sync()
    return _lamf(
        n, part, 'Inmunidad y litio en el genoma: señales débiles (2024) y el BDNF (2013)', TAGL,
        _rel('E · P1296 (ConLi⁺Gen, 2.374 pacientes; 4.925 genes inmunitarios y 32 puntuaciones; enfoque de genes '
             'candidatos exploratorio) y P1297 (metaanálisis, 5 estudios)', 'herr24c', 'bdnf21'),
        'Los genes inmunitarios no alcanzan la significación genómica en la respuesta al litio ni en la clínica; el '
        'polimorfismo Val66Met del BDNF tampoco predijo la respuesta en 2013.',
        'Inmunogenética y genes candidatos (P1296, P1297)',
        [('Hipótesis', 'El litio modula citocinas y GSK-3β; si su efecto fuera antiinflamatorio, los genes '
                       'inmunitarios deberían influir en la respuesta.'),
         ('Hallazgo', 'Ninguna variante genómica; tres genes sugestivos y 21 priorizados por asociarse a varios '
                      'rasgos, sobre todo de adhesión y desarrollo neural.'),
         ('Clínica', 'En el primer lote, los no respondedores tenían más psicosis (48,6 frente a 24,2 %) e ideación '
                     'suicida (46,0 frente a 25,3 %).'),
         ('BDNF', 'El metaanálisis de 2013 (5 de 71 estudios) no halló efecto del Val66Met en la profilaxis con '
                  'litio (OR 2,67; p = 0,078).'),
         ('Estado', 'No apoyada (E4): la contribución inmunitaria a la respuesta, si existe, es débil; el BDNF, sin '
                    'predicción.', ESTADO['No apoyada'])],
        'Embudo de genes y cifras paralelas (P1296, P1297)', _fig_herr24i,
        [dict(title='Tiroides', pill='E · P1296', body=[
            'Entre las vías de la red aparecen la señal de la TSH y la tiroiditis autoinmune, en línea con el '
            'hipotiroidismo por litio.']),
         dict(title='Precisión', pill='I', body=[
            'Un enfoque de candidatos sobre 4.925 genes hereda el problema de potencia de los estudios previos.']),
         dict(title='Lectura', pill='I', body=[
            'El BDNF en el TB, en la p. %d; la inflamación en el curso, en la p. %d.'
            % (pg_new('bdnf21'), pg_new('biocourse'))])],
        'herr24i')


PLACE = [('10', 112, amar21), ('10', 'amar21', schu21), ('10', 'schu21', coom21), ('10', 'coom21', amar23),
         ('10', 'amar23', shar25), ('10', 'shar25', lirsq), ('10', 'lirsq', nune21), ('10', 'nune21', herr24c),
         ('10', 'herr24c', herr24i)]
