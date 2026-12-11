"""Atlas v4.98 · genética clásica: familias, adopción, heredabilidad, descubrimiento de loci y modelos (P1227–P1237, L29).

Seis láminas en el cap. 10, tras el GWAS de la manía irritable (gwasirr): el riesgo por parentesco en las familias
suecas (P1227, 2009), genes frente a crianza en las adopciones suecas (P1228, 2020; P1229, 2026), la brecha entre la
heredabilidad y lo que explican los marcadores (P1230, 2020), la curva de descubrimiento de loci (P1231, 2024, con
P1232–P1234), los genes candidatos de la psicosis ante el GWAS (P1235, 2008; P1236, 2017) y los modelos de herencia
heterogénea frente a poligénica (P1237, 2006). Contraste con el capítulo de Hou y McMahon (L29, 2016).

Figuras según el dato: pendientes del riesgo relativo por grado de parentesco, forest de OR por tipo de relación
paterno-filial, intervalos de heredabilidad por método frente a la varianza explicada, curva logarítmica de loci
frente a casos, continuo de genes candidatos con su veredicto y esquema de tres modelos de herencia. El estado lo
asigna el atlas (I).
"""
from math import log10
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages41 import para
from pages33 import dot, ctext
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401

PG = None
POS = {}
TAG = 'GENÉTICA · HERENCIA'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _mix(c, t):
    return tuple(1.0 - t * (1.0 - v) for v in c)


def _legend(it, x, y, items, size=8.4):
    for lab, col, kind in items:
        if kind == 'dot':
            dot(it, x + 4, y - 3, 4.0, col)
        elif kind == 'open':
            _mark(it, x + 4, y - 3, col, False, 4.0)
        elif kind == 'sq':
            it.append(rect_top(x, y - 7, x + 8, y + 1, 1, fill=col, stroke=col, lw=0.5))
        it.append(text(x + 13, y, lab, 'Roboto-Regular', size, INK))
        x += sw(lab, 'Roboto-Regular', size) + 28
    return x


def _logx(g0, g1, lo, hi):
    a, b = log10(lo), log10(hi)
    return lambda v: g0 + (log10(v) - a) / (b - a) * (g1 - g0)


def _n(v):
    """Entero con punto de millar."""
    return '{:,}'.format(v).replace(',', '.')


# ================================================================== Lichtenstein et al. 2009, familias suecas
def _fig_lich(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Riesgo relativo en hermanos según la proporción de genes compartidos (IC 95 %, escala log.)')
    # pendientes
    p0, p1 = x0 + 120, x0 + 330
    ytop, ybot = t0 + 40, t0 + 300
    Y = lambda v: ybot - (log10(v) - log10(1.5)) / (log10(14) - log10(1.5)) * (ybot - ytop)  # noqa: E731
    for v in (2, 3, 5, 8, 12):
        it.append(line_top(p0 - 20, Y(v), p1 + 20, Y(v), stroke=LINE, lw=0.5))
        _rtext(it, p0 - 26, Y(v) + 3, str(v), 'Roboto-Regular', 7.8, GRAY)
    it.append(text(p0 - 40, ytop - 12, 'riesgo relativo', 'Roboto-Regular', 7.8, GRAY))
    ctext(it, p0, ybot + 16, 'medio hermanos', 'Roboto-Bold', 8.4, NAVY)
    ctext(it, p0, ybot + 27, '25 % de genes', 'Roboto-Regular', 8.0, GRAY)
    ctext(it, p1, ybot + 16, 'hermanos completos', 'Roboto-Bold', 8.4, NAVY)
    ctext(it, p1, ybot + 27, '50 % de genes', 'Roboto-Regular', 8.0, GRAY)
    full = {'TB': (7.9, 7.1, 8.8), 'EQ': (9.0, 8.5, 11.6)}
    half = [('TB', 'materno', 4.5, 2.7, 7.4, PURPLE, -9), ('TB', 'paterno', 2.4, 1.4, 4.1, PURPLE, 9),
            ('EQ', 'materno', 3.6, 2.3, 5.5, TEAL, -27), ('EQ', 'paterno', 2.7, 1.9, 3.8, TEAL, 27)]
    for dis, side, v, lo, hi, col, dx in half:
        fv, flo, fhi = full[dis]
        xa, xb = p0 + dx, p1 + (-6 if dis == 'TB' else 6)
        it.append(line_top(xa, Y(v), xb, Y(fv), stroke=_mix(col, 0.55), lw=1.2))
        it.append(line_top(xa, Y(max(lo, 1.5)), xa, Y(hi), stroke=col, lw=1.3))
        _mark(it, xa, Y(v), col, side == 'materno', 4.4)
        lab = '%s %s' % (_f(v, 1), 'm' if side == 'materno' else 'p')
        if dx < 0:
            _rtext(it, xa - 7, Y(v) + 3, lab, 'Roboto-Regular', 7.8, col)
        else:
            it.append(text(xa + 7, Y(v) + 3, lab, 'Roboto-Regular', 7.8, col))
    for dis, col, dx in (('TB', PURPLE, -6), ('EQ', TEAL, 6)):
        fv, flo, fhi = full[dis]
        xb = p1 + dx
        it.append(line_top(xb, Y(flo), xb, Y(fhi), stroke=col, lw=1.6))
        dot(it, xb, Y(fv), 5.2, col)
        if dx < 0:
            _rtext(it, xb - 9, Y(fv) + 3, _f(fv, 1), 'Roboto-Bold', 8.4, col)
        else:
            it.append(text(xb + 9, Y(fv) + 3, _f(fv, 1), 'Roboto-Bold', 8.4, col))
    _legend(it, x0, ybot + 50, [('trastorno bipolar', PURPLE, 'dot'), ('esquizofrenia', TEAL, 'dot'),
                                ('lleno: medio hermano materno (m)', GRAY, 'dot'),
                                ('hueco: paterno (p)', GRAY, 'open')], size=7.8)
    # columna derecha: varianza
    c0 = x0 + 400
    it.append(text(c0, t0 + 36, 'Fuentes de la variación de la propensión', 'Roboto-Bold', 9.0, NAVY))
    B = _scale(c0, x1 - 8, 0, 100)
    y = t0 + 56
    for lab, h, c, col in (('Trastorno bipolar', 59, 3.4, PURPLE), ('Esquizofrenia', 64, 4.5, TEAL)):
        it.append(text(c0, y, lab, 'Roboto-Medium', 8.6, col))
        y += 8
        it.append(rect_top(B(0), y, B(h), y + 14, 0, fill=col, stroke=col, lw=0.4))
        it.append(rect_top(B(h), y, B(h + c), y + 14, 0, fill=OCHRE, stroke=OCHRE, lw=0.4))
        it.append(rect_top(B(h + c), y, B(100), y + 14, 0, fill=_mix(GRAY, 0.25), stroke=GRAY, lw=0.4))
        it.append(text(B(0) + 4, y + 10.5, 'genes %d %%' % h, 'Roboto-Bold', 8.0, WHITE))
        _rtext(it, B(100) - 4, y + 10.5, 'no compartido', 'Roboto-Regular', 7.6, INK)
        it.append(text(B(h) + 1, y + 25, 'ambiente común %s %%' % _f(c, 1), 'Roboto-Regular', 7.6, OCHRE))
        y += 44
    y += 6
    it.append(text(c0, y, 'Comorbilidad entre ambos trastornos', 'Roboto-Bold', 9.0, NAVY))
    y += 8
    it.append(rect_top(B(0), y, B(63), y + 16, 0, fill=NAVY, stroke=NAVY, lw=0.4))
    it.append(rect_top(B(63), y, B(100), y + 16, 0, fill=_mix(GRAY, 0.25), stroke=GRAY, lw=0.4))
    it.append(text(B(0) + 4, y + 11.5, 'genes comunes 63 %', 'Roboto-Bold', 7.8, WHITE))
    it.append(text(B(0), y + 27, 'efectos genéticos aditivos compartidos por ambos trastornos', 'Roboto-Regular', 7.6, GRAY))
    y += 46
    y = para(it, c0, y, 'Los hijos adoptados de un progenitor biológico con trastorno bipolar también tuvieron más '
             'esquizofrenia que la población.', x1 - c0, size=8.4, color=INK, lead=11.6)
    y = para(it, c0, y + 4, '9.009.202 personas de dos millones de familias nucleares, 1973–2004; 40.487 probandos con '
             'TB y 35.985 con esquizofrenia (registro de altas).', x1 - c0, size=8.0, color=GRAY, lead=11.0)
    return max(y, ybot + 56)


def lich09(n, part):
    _sync()
    return _lamf(
        n, part, 'Esquizofrenia y TB en las familias suecas (2009)', TAG,
        _rel('E · P1227 (9.009.202 personas en registros nacionales suecos, 1973–2004)', 'gwasirr', 'kend20'),
        'El riesgo cae a la mitad cuando el hermano comparte un 25 % de genes en lugar de un 50 %, y dos tercios de la '
        'comorbilidad entre ambos trastornos son genéticos.',
        'Registro multigeneracional sueco (P1227)',
        [('Diseño', 'Enlace del registro multigeneracional con el de altas hospitalarias psiquiátricas: padres '
                    'biológicos y adoptivos, hijos, hermanos y medio hermanos de cada probando; modelo lineal '
                    'generalizado mixto multivariante.'),
         ('Hermanos', 'TB: 7,9 en hermanos completos y 4,5 o 2,4 en medio hermanos por vía materna o paterna. '
                      'Esquizofrenia: 9,0, 3,6 y 2,7.'),
         ('Heredabilidad', '59 % en el TB y 64 % en la esquizofrenia; ambiente compartido, 3,4 % y 4,5 %.'),
         ('Contraste', 'Los estudios familiares clásicos no hallaban más esquizofrenia en los familiares de bipolares; '
                       'L29 (p. 74) lo atribuye a muestras pequeñas y a una recogida incompleta.'),
         ('Estado', 'Apoyada (E4): replicado en el registro sueco con otros diseños (P104, 2015; P1228, 2020). '
                    'Diagnósticos de alta hospitalaria, sin el TB II ambulatorio.', ESTADO['Apoyada'])],
        'Parentesco, heredabilidad y comorbilidad (P1227)', _fig_lich,
        [dict(title='Vía materna', pill='E · P1227', body=[
            'El exceso de riesgo en medio hermanos maternos frente a paternos (4,5 frente a 2,4 en el TB) apunta a '
            'un efecto del ambiente compartido con la madre, pequeño en el modelo.']),
         dict(title='Dicotomía', pill='E · P1227', body=[
            'Los autores concluyen que el hallazgo cuestiona la dicotomía kraepeliniana, aunque los mantienen como '
            'entidades diagnósticas distintas.']),
         dict(title='Lectura', pill='I', body=[
            'Adopciones suecas, en la p. %d; la genómica de ambos trastornos, en la p. %d.'
            % (pg_new('kend20'), pg_new('pgc18'))])],
        'lich09')


# ================================================================== Kendler et al. 2020 y 2026, adopciones suecas
_KEND = [
    ('TB en el padre o la madre y TB en el hijo', [
        ('genes y crianza', 5.20, 4.91, 5.50), ('solo genes', 3.66, 2.97, 4.51), ('solo crianza', 1.63, 0.96, 2.78)]),
    ('TB en el progenitor y esquizofrenia amplia en el hijo', [
        ('genes y crianza', 1.95, 1.93, 1.97), ('solo genes', 2.04, 1.75, 2.38), ('solo crianza', 0.76, 0.43, 1.35)]),
    ('TB en el progenitor y depresión mayor en el hijo', [
        ('genes y crianza', 1.53, 1.50, 1.57), ('solo genes', 1.23, 1.13, 1.34), ('solo crianza', 1.25, 1.09, 1.42)])]
_KCOL = {'genes y crianza': NAVY, 'solo genes': PURPLE, 'solo crianza': OCHRE}


def _fig_kend(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR de transmisión de padres a hijos según el tipo de familia (IC 95 %, escala logarítmica)')
    g0, g1 = x0 + 230, x1 - 110
    X = _logx(g0, g1, 0.4, 6)
    y = t0 + 20
    ytop = y + 8
    yend = ytop + 3 * 18 + 9 * 19 + 6
    for v in (0.5, 1, 2, 4, 6):
        it.append(line_top(X(v), ytop, X(v), yend, stroke=GRAY if v == 1 else LINE, lw=0.9 if v == 1 else 0.5))
    for title, rows in _KEND:
        y += 18
        it.append(text(x0, y + 4, title, 'Roboto-Bold', 8.8, NAVY))
        for lab, v, lo, hi in rows:
            y += 19
            col = _KCOL[lab]
            _rtext(it, g0 - 12, y + 3, lab, 'Roboto-Regular', 8.8, col)
            _whisk(it, X, y, lo, hi, col)
            sig = lo > 1
            _mark(it, X(v), y, col, sig, 4.8)
            it.append(text(g1 + 8, y + 3, '%s (%s–%s)' % (_f(v), _f(lo), _f(hi)), 'Roboto-Regular', 8.0, INK))
    for v in (0.5, 1, 2, 4, 6):
        ctext(it, X(v), yend + 11, _f(v, 1) if v < 1 else str(v), 'Roboto-Regular', 7.8, GRAY)
    it.append(text(x0, yend + 11, 'hueco: el IC incluye el 1', 'Roboto-Regular', 7.6, GRAY))
    y = yend + 30
    bw = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + bw, y + 64, ['Estimaciones del modelo (P1228)', 'Heredabilidad del TB 0,44 (0,36–0,48)',
                                      'r genética con esquizofrenia amplia 0,57', 'r genética con depresión mayor 0,30'],
         fill=INFOFILL, stroke=NAVY, size=8.4)
    _box(it, x0 + bw + 16, y, x1, y + 64, ['Riesgo genético familiar del padre (P1229)', 'HR del TB en el hijo:',
                                            'genes y crianza 1,19 · solo genes 1,17', 'solo crianza 1,01 (0,98–1,05)'],
         fill=NOTEFILL, stroke=PURPLE, size=8.4)
    return y + 66


def kend20(n, part):
    _sync()
    return _lamf(
        n, part, 'Genes y crianza: las adopciones suecas (2020 y 2026)', TAG,
        _rel('E · P1228 (2.417.104 hijos de cuatro tipos de familia, nacidos en 1960–1990) y P1229 (2.584.384, '
             'diseño con riesgo genético familiar)', 'lich09', 'gord20'),
        'El TB pasa de padres a hijos por los genes; la crianza sola no transmite el TB ni la esquizofrenia, y sí '
        'algo de depresión.',
        'Adopciones nacionales suecas (P1228, P1229)',
        [('Diseño', 'Cuatro tipos de familia: intactas (genes y crianza), padre biológico que no convivió y padres '
                    'biológicos de adoptados (solo genes), padrastro y padres adoptivos (solo crianza). Correlación '
                    'tetracórica y OR; diagnósticos de los registros nacionales.'),
         ('TB a TB', 'Correlaciones de 0,25 con genes y crianza, 0,22 solo con genes y 0,07 solo con crianza (IC '
                     'de −0,01 a 0,15), homogéneas entre madres y padres.'),
         ('2026', 'Con la puntuación de riesgo genético familiar del padre, el TB del hijo no se predijo en las '
                  'relaciones solo de crianza (HR 1,01).'),
         ('Contraste', 'L29 (p. 76) apoya la contribución genética en dos adopciones clásicas pequeñas (1977 y '
                       '1986); el registro sueco la confirma con más de dos millones de hijos.'),
         ('Estado', 'Apoyada (E4): registros nacionales de un solo país, con diagnósticos clínicos no '
                    'estandarizados.', ESTADO['Apoyada'])],
        'Transmisión por genes, por crianza o por ambos (P1228)', _fig_kend,
        [dict(title='Heredabilidad', pill='E · P1228', body=[
            'La adopción da una heredabilidad del 44 %, más baja que la de gemelos y familias; los métodos no miden '
            'exactamente lo mismo.']),
         dict(title='Depresión', pill='E · P1228', body=[
            'Entre TB y depresión mayor, genes y crianza pesan lo mismo; entre TB y esquizofrenia, solo los genes.']),
         dict(title='Lectura', pill='I', body=[
            'Las familias suecas, en la p. %d; la heredabilidad según el método, en la p. %d.'
            % (pg_new('lich09'), pg_new('gord20'))])],
        'kend20')


# ================================================================== Gordovez y McMahon 2020, la brecha de heredabilidad
_H2 = [('Gemelos, 1930–2004', 80, 90, None, 'L29, p. 75', NAVY),
       ('Gemelos, heredabilidad estricta', None, None, 70, 'P1230', NAVY),
       ('Gemelos suecos, 2019', None, None, 60.4, 'P714', NAVY),
       ('Familias suecas, 2009 y 2015', 58, 59, None, 'P1227, P104', PURPLE),
       ('Adopción sueca, 2020', 36, 48, 44, 'P1228', PURPLE),
       ('SNP comunes', 25, 45, None, 'P1230', TEAL)]
_PRS = [('2014 (citado en 2016)', 2.0, 'L29, p. 79'), ('2021 (citado en 2024)', 4.75, 'P1231'),
        ('2025, 158.036 casos', 9.0, 'P183')]


def _fig_gord(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cuánto del TB es heredable y cuánto explican hoy los marcadores (%)')
    g0, g1 = x0 + 200, x1 - 70
    X = _scale(g0, g1, 0, 100)
    y = t0 + 30
    it.append(text(x0, y, 'Heredabilidad estimada según el método', 'Roboto-Bold', 9.0, NAVY))
    ytop = y + 8
    for lab, lo, hi, pt, src, col in _H2:
        y += 22
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.8, INK)
        if lo is not None:
            it.append(rect_top(X(lo), y - 5, X(hi), y + 5, 2, fill=_mix(col, 0.45), stroke=col, lw=0.6))
        if pt is not None:
            dot(it, X(pt), y, 4.6, col)
        val = ('%s–%s %%' % (_f(lo, 0), _f(hi, 0))) if lo is not None else ('%s %%' % _f(pt, 1 if pt % 1 else 0))
        if lo is not None and pt is not None:
            val = '%s %% (%s–%s)' % (_f(pt, 0), _f(lo, 0), _f(hi, 0))
        it.append(text(g1 + 6, y + 3, src, 'Roboto-Regular', 7.6, GRAY))
        xr = X(hi if hi is not None else pt)
        it.append(text(xr + 8, y + 3, val, 'Roboto-Medium', 8.0, col))
    y += 26
    it.append(text(x0, y, 'Varianza del riesgo explicada por la puntuación poligénica', 'Roboto-Bold', 9.0, NAVY))
    for lab, v, src in _PRS:
        y += 22
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.8, INK)
        it.append(rect_top(X(0), y - 5, X(v), y + 5, 1, fill=RED, stroke=RED, lw=0.5))
        it.append(text(X(v) + 6, y + 3, '%s %%' % _f(v, 2 if v % 1 else 0), 'Roboto-Medium', 8.0, RED))
        it.append(text(g1 + 6, y + 3, src, 'Roboto-Regular', 7.6, GRAY))
    ybot = y + 12
    for v in range(0, 101, 20):
        it.append(line_top(X(v), ytop, X(v), ybot, stroke=LINE, lw=0.5))
        ctext(it, X(v), ybot + 11, str(v), 'Roboto-Regular', 7.8, GRAY)
    y = ybot + 30
    it.append(text(x0, y, 'Tamaño del efecto por variante (OR)', 'Roboto-Bold', 9.0, NAVY))
    L = _logx(g0, g1, 1, 10)
    y += 22
    _rtext(it, g0 - 10, y + 3, 'Variantes comunes del GWAS', 'Roboto-Regular', 8.8, INK)
    it.append(rect_top(L(1.1), y - 5, L(1.3), y + 5, 2, fill=_mix(TEAL, 0.45), stroke=TEAL, lw=0.6))
    it.append(text(L(1.3) + 8, y + 3, '1,1–1,3', 'Roboto-Medium', 8.0, TEAL))
    y += 20
    _rtext(it, g0 - 10, y + 3, 'Duplicación 16p11.2 (rara)', 'Roboto-Regular', 8.8, INK)
    _whisk(it, L, y, 2.12, 9.0, RED)
    dot(it, L(4.37), y, 4.6, RED)
    it.append(text(L(9.0) + 8, y + 3, '4,37 (2,12–9,00)', 'Roboto-Medium', 8.0, RED))
    for v in (1, 2, 5, 10):
        ctext(it, L(v), y + 16, str(v), 'Roboto-Regular', 7.8, GRAY)
    return y + 18


def gord20(n, part):
    _sync()
    return _lamf(
        n, part, 'La brecha de la heredabilidad (2020)', TAG,
        _rel('E · P1230 (revisión de expertos del NIMH; contraste con L29, 2016)', 'kend20', 'kong24'),
        'Gemelos y familias atribuyen a los genes entre el 44 % y el 90 % del riesgo; los SNP comunes captan un 25–45 %, '
        'y la puntuación poligénica explica todavía menos del 10 %.',
        'Revisión de Gordovez y McMahon (P1230)',
        [('Gemelos', 'Heredabilidad estricta de alrededor del 70 % en el texto; los estudios de 1930 a 2004 dan del '
                     '80 % al 90 % según el capítulo de los mismos autores (L29, p. 75).'),
         ('Sesgos', 'El diseño de gemelos puede sobrestimarla si se viola el supuesto de ambientes iguales o hay '
                    'correlación gen-ambiente; los métodos sin esos supuestos dan cifras parecidas.'),
         ('Brecha', 'Los SNP comunes explican un 25–45 %; la diferencia («heredabilidad perdida») puede deberse a '
                    'variantes raras, interacciones o sobrestimación de los gemelos.'),
         ('Efectos', 'Cada locus del GWAS tiene una OR de 1,1 a 1,3. La duplicación 16p11.2, rara, llega a 4,37 y se '
                     'comparte con esquizofrenia, autismo y discapacidad intelectual.'),
         ('Estado', 'Marco (E6): revisión narrativa; las cifras proceden de los estudios citados en la figura.',
          ESTADO['Marco'])],
        'Heredabilidad, puntuación poligénica y tamaño del efecto (P1230)', _fig_gord,
        [dict(title='No es un riesgo individual', pill='I', body=[
            'Una heredabilidad del 60 % describe la variación en una población; no significa que el 60 % del '
            'riesgo de una persona sea genético.']),
         dict(title='Fármacos', pill='E · P1230', body=[
            'El único uso clínico asentado es el HLA ante la carbamazepina, por las reacciones cutáneas graves, no '
            'la elección del eutimizante.']),
         dict(title='Lectura', pill='I', body=[
            'Las adopciones, en la p. %d; la curva de descubrimiento de loci, en la p. %d.'
            % (pg_new('kend20'), pg_new('kong24'))])],
        'gord20')


# ================================================================== Kong et al. 2024 y GWAS, curva de descubrimiento
_GWAS = [(2008, 4387, 1, 'ANK3', 'P1232'), (2011, 11974, 2, 'CACNA1C, ODZ4', 'P1233'),
         (2019, 29764, 30, '20 nuevos', 'P1234'), (2021, 41917, 64, '30 nuevos', 'P106'),
         (2025, 158036, 298, '267 nuevos', 'P183')]


def _fig_kong(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Loci con significación genómica según el número de casos (ejes logarítmicos)')
    g0, g1 = x0 + 60, x0 + 400
    ytop, ybot = t0 + 30, t0 + 300
    X = _logx(g0, g1, 3000, 200000)
    Ylg = lambda v: ybot - (log10(v) - 0) / (log10(400) - 0) * (ybot - ytop)  # noqa: E731
    for v in (1, 3, 10, 30, 100, 300):
        it.append(line_top(g0, Ylg(v), g1, Ylg(v), stroke=LINE, lw=0.5))
        _rtext(it, g0 - 6, Ylg(v) + 3, str(v), 'Roboto-Regular', 7.8, GRAY)
    for v, lab in ((3000, '3.000'), (10000, '10.000'), (30000, '30.000'), (100000, '100.000'), (200000, '200.000')):
        it.append(line_top(X(v), ytop, X(v), ybot, stroke=LINE, lw=0.5))
        ctext(it, X(v), ybot + 12, lab, 'Roboto-Regular', 7.8, GRAY)
    ctext(it, (g0 + g1) / 2, ybot + 25, 'casos de TB en el análisis combinado', 'Roboto-Regular', 7.8, GRAY)
    it.append(text(x0, ytop - 8, 'loci', 'Roboto-Regular', 7.8, GRAY))
    prev = None
    for yr, nc, nl, lab, src in _GWAS:
        px, py = X(nc), Ylg(nl)
        if prev:
            it.append(line_top(prev[0], prev[1], px, py, stroke=_mix(PURPLE, 0.5), lw=1.4))
        prev = (px, py)
    for yr, nc, nl, lab, src in _GWAS:
        px, py = X(nc), Ylg(nl)
        dot(it, px, py, 5.4, PURPLE)
        s1 = '%d · %s loci' % (yr, _n(nl)) if nl > 1 else '%d · 1 locus' % yr
        s2 = '%s casos · %s' % (_n(nc), src)
        if yr == 2025:
            _rtext(it, px - 10, py + 3, s1, 'Roboto-Bold', 8.2, NAVY)
            _rtext(it, px - 46, py + 14, s2, 'Roboto-Regular', 7.6, GRAY)
            _rtext(it, px - 58, py + 24, lab, 'Roboto-Regular', 7.6, PURPLE)
        elif yr == 2008:
            it.append(text(px + 4, py - 62, s1, 'Roboto-Bold', 8.2, NAVY))
            it.append(text(px + 4, py - 52, s2, 'Roboto-Regular', 7.6, GRAY))
            it.append(text(px + 4, py - 42, lab, 'Roboto-Regular', 7.6, PURPLE))
        else:
            it.append(text(px + 9, py + 3, s1, 'Roboto-Bold', 8.2, NAVY))
            it.append(text(px + 9, py + 13, s2, 'Roboto-Regular', 7.6, GRAY))
            it.append(text(px + 9, py + 23, lab, 'Roboto-Regular', 7.6, PURPLE))
    # columna derecha
    c0 = g1 + 36
    w = x1 - c0
    it.append(text(c0, t0 + 32, 'Qué genes señalan', 'Roboto-Bold', 9.0, NAVY))
    y = para(it, c0, t0 + 48, 'Canales iónicos y transportadores (CACNA1C, GRIN2A, SCN2A), proteínas sinápticas '
             '(ANK3, RIMS1, SYNE1) y microARN; la mayoría de los SNP principales caen en regiones no codificantes '
             '(P1231).', w, size=8.4, color=INK, lead=11.6)
    it.append(text(c0, y + 10, 'Transferencia entre poblaciones', 'Roboto-Bold', 9.0, NAVY))
    B = _scale(c0, x1 - 30, 0, 5)
    y += 26
    for lab, v in (('ascendencia europea', 4.75), ('Asia oriental', 2.0), ('afroamericanos', 1.0)):
        it.append(text(c0, y, lab, 'Roboto-Regular', 8.2, INK))
        it.append(rect_top(B(0), y + 4, B(v), y + 14, 1, fill=TEAL, stroke=TEAL, lw=0.4))
        it.append(text(B(v) + 4, y + 13, '%s %%' % _f(v, 2 if v % 1 else 0), 'Roboto-Medium', 8.0, TEAL))
        y += 28
    y = para(it, c0, y + 2, 'Varianza explicada por la puntuación poligénica europea en cada población, según la '
             'revisión de 2024 (P1231).', w, size=7.8, color=GRAY, lead=10.6)
    return max(y, ybot + 28)


def kong24(n, part):
    _sync()
    return _lamf(
        n, part, 'De un locus a casi trescientos: la curva del GWAS', TAG,
        _rel('E · P1231 (revisión de 2024) con los GWAS P1232–P1234, P106 y P183; contraste con L29', 'gord20',
             'ivle08'),
        'Cada vez que se multiplicó la muestra aparecieron decenas de loci nuevos; ninguno tiene un efecto grande y la '
        'puntuación poligénica pierde fuerza fuera de Europa.',
        'Revisión de Kong et al. y GWAS de referencia (P1231)',
        [('Serie', 'ANK3 con 4.387 casos (2008); CACNA1C y ODZ4 con 11.974 (2011); 30 loci con 29.764 (2019); 64 con '
                   '41.917 (2021); 298 con 158.036 (2025).'),
         ('Contraste', 'En 2016 se contaban unos 16 loci (L29, p. 79, fig. 5.1), con CACNA1C, ANK3, TRANK1 y una '
                       'región de 3p; cada marcador aumentaba el riesgo un 1–3 %.'),
         ('Población', 'Los loci de 10q26.13 y 11q12.2 (FADS1, FADS2) aparecieron en Asia oriental; el primero no '
                       'se ha visto en Europa (P1231).'),
         ('Errata', 'P1231 da al estudio familiar sueco una heredabilidad del 44 %, que corresponde a la adopción '
                    '(P1228); el estudio de familias da el 58 % (P104) y el 59 % (P1227).'),
         ('Estado', 'Apoyada (E4): los loci se replican en muestras independientes; su función, en su mayoría, '
                    'se desconoce.', ESTADO['Apoyada'])],
        'Loci frente a tamaño muestral (P1231, P1232–P1234, P106, P183)', _fig_kong,
        [dict(title='Potencia', pill='E · P1234', body=[
            'En 2019, ocho de las 19 variantes significativas en el descubrimiento dejaron de serlo en el análisis '
            'combinado: efectos pequeños y heterogeneidad.']),
         dict(title='Subtipos', pill='E · P1234', body=[
            'El TB I se correlaciona genéticamente con la esquizofrenia, por la psicosis; el TB II, con la '
            'depresión mayor.']),
         dict(title='Lectura', pill='I', body=[
            'La genómica de TB y esquizofrenia, en la p. %d; los genes candidatos previos al GWAS, en la p. %d.'
            % (pg_new('pgc18'), pg_new('ivle08'))])],
        'kong24')


# ================================================================== Ivleva et al. 2008, genes candidatos
_IVL = [('Esquizofrenia', ['COMT', 'RGS4'], TEAL),
        ('Psicosis o fenotipo mixto', ['NRG1', 'DISC1', 'disbindina'], NAVY),
        ('Síntomas afectivos', ['DAOA (G72/G30)', 'BDNF'], PURPLE),
        ('Ritmo circadiano en el TB', ['CLOCK', 'BMAL1', 'TIMELESS', 'PER3'], OCHRE)]


def _fig_ivle(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Genes candidatos en el continuo psicótico según P1235 (2008) y su suerte en el GWAS')
    y = t0 + 30
    # banda del continuo
    it.append(rect_top(x0, y, x1, y + 22, 4, fill=_mix(NAVY, 0.12), stroke=NAVY, lw=0.8))
    it.append(text(x0 + 10, y + 15, 'Esquizofrenia', 'Roboto-Bold', 9.0, TEAL))
    ctext(it, (x0 + x1) / 2, y + 15, 'continuo de la psicosis', 'Roboto-Medium', 8.6, NAVY)
    _rtext(it, x1 - 10, y + 15, 'Trastornos del ánimo', 'Roboto-Bold', 9.0, PURPLE)
    y += 40
    cw = (x1 - x0 - 3 * 12) / 4.0
    for k, (title, genes, col) in enumerate(_IVL):
        cx0 = x0 + k * (cw + 12)
        it.append(rect_top(cx0, y, cx0 + cw, y + 20, 3, fill=col, stroke=col, lw=0.5))
        ctext(it, cx0 + cw / 2, y + 14, title, 'Roboto-Bold', 8.4, WHITE)
        gy = y + 30
        for g in genes:
            it.append(rect_top(cx0 + 10, gy, cx0 + cw - 10, gy + 20, 3, fill=WHITE, stroke=col, lw=1.0))
            ctext(it, cx0 + cw / 2, gy + 14, g, 'Roboto-Medium', 8.8, col)
            gy += 26
    y += 30 + 4 * 26 + 6
    it.append(line_top(x0, y, x1, y, stroke=LINE, lw=0.8))
    y += 18
    it.append(text(x0, y, 'Lo que mostró después el análisis genómico', 'Roboto-Bold', 9.4, NAVY))
    bw = (x1 - x0 - 16) / 2.0
    y += 10
    _box(it, x0, y, x0 + bw, y + 92,
         ['Esquizofrenia (P1236, 2017)', '25 polimorfismos candidatos históricos: no más', 'asociados que lo esperado por azar',
          'Los genes candidatos, como grupo, no más', 'que conjuntos de genes no candidatos'],
         fill=_mix(RED, 0.08), stroke=RED, size=8.4)
    _box(it, x0 + bw + 16, y, x1, y + 92,
         ['Trastorno bipolar (L29, 2016, p. 79)', 'Ningún locus del GWAS era un gen candidato', 'y ningún resultado de genes candidatos',
          'se replicó; los loci reproducibles:', 'CACNA1C, ANK3, TRANK1 y una región de 3p'],
         fill=_mix(RED, 0.08), stroke=RED, size=8.4)
    return y + 94


def ivle08(n, part):
    _sync()
    return _lamf(
        n, part, 'Genes candidatos de la psicosis: antes y después del GWAS', TAG,
        _rel('E · P1235 (revisión de 2008) frente a P1236 (gen set sobre el GWAS de esquizofrenia, 2017) y L29',
             'kong24', 'askl06'),
        'En 2008, NRG1, DISC1, disbindina o DAOA se proponían como genes de dimensiones que cruzan la frontera de '
        'Kraepelin; el GWAS no los ha confirmado.',
        'Revisión de Ivleva, Thaker y Tamminga (P1235)',
        [('Propuesta', 'La psicosis como componente sintomático con bases genéticas propias, presente en la '
                       'esquizofrenia y en el TB I psicótico; la propensión familiar a la psicosis cruza las '
                       'categorías del DSM-IV.'),
         ('Familias', 'Familiares de primer grado de pacientes con TB I: TB I en el 4–24 %, TB II en el 1–5 % y '
                      'depresión mayor en el 4–24 %; en la esquizofrenia, riesgo multiplicado por 8–12.'),
         ('Gemelos', 'Concordancia en la esquizofrenia del 47–56 % en monocigóticos y del 12–16 % en '
                     'dicigóticos.'),
         ('Ligamiento', 'Regiones compartidas en meta-análisis de ligamiento: 1q32, 10p11-15, 13q32, 18p11.2 y '
                        '22q11-13; en el TB solo, ninguna alcanzó el umbral a priori.'),
         ('Estado', 'No apoyada (E4) para los genes candidatos; la idea de una genética compartida por dimensiones '
                    'sí lo está (P852, 2018).', ESTADO['No apoyada'])],
        'Del gen candidato al locus del GWAS (P1235, P1236, L29)', _fig_ivle,
        [dict(title='Dimensiones', pill='E · P1235', body=[
            'La manía en el probando predijo psicosis afectiva en los familiares; los síntomas negativos y el inicio '
            'insidioso, esquizofrenia.']),
         dict(title='Advertencia', pill='E · P1236', body=[
            'Los autores de 2017 lo presentan como aviso para otros fenotipos: las hipótesis de genes candidatos '
            'más estudiadas no se sostienen.']),
         dict(title='Lectura', pill='I', body=[
            'La disección genómica de TB y esquizofrenia, en la p. %d; los modelos de herencia, en la p. %d.'
            % (pg_new('pgc18'), pg_new('askl06'))])],
        'ivle08')


# ================================================================== Askland 2006, modelos de herencia
def _genes(it, x, y, n, col, filled, w=30, h=14, gap=6):
    for k in range(n):
        gx = x + k * (w + gap)
        it.append(rect_top(gx, y, gx + w, y + h, 2, fill=col if filled[k] else WHITE, stroke=col, lw=0.9))
    return x + n * (w + gap) - gap


def _fig_askl(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Tres modelos de herencia: qué produce la enfermedad en una persona (P1237, fig. 1)')
    cw = (x1 - x0 - 2 * 14) / 3.0
    y = t0 + 24
    mods = [('A · Monogénico', 'una alteración en un solo gen', NAVY),
            ('B · Heterogéneo', 'una alteración entre muchas posibles', PURPLE),
            ('C · Interactivo, poligénico', 'muchas variantes de efecto pequeño', TEAL)]
    for k, (title, sub, col) in enumerate(mods):
        cx0 = x0 + k * (cw + 14)
        cx1 = cx0 + cw
        it.append(rect_top(cx0, y, cx1, y + 226, 5, fill=_mix(col, 0.07), stroke=col, lw=1.0))
        ctext(it, (cx0 + cx1) / 2, y + 18, title, 'Roboto-Bold', 9.4, col)
        ctext(it, (cx0 + cx1) / 2, y + 32, sub, 'Roboto-Regular', 8.0, INK)
        for j in range(3):
            py = y + 54 + j * 38
            it.append(text(cx0 + 10, py + 11, 'persona %d' % (j + 1), 'Roboto-Regular', 7.8, GRAY))
            if k == 0:
                fl = [True, False, False, False]
            elif k == 1:
                fl = [j == 0, j == 1, j == 2, False]
            else:
                fl = [[True, True, False, True, True], [True, False, True, True, True],
                      [False, True, True, True, True]][j]
            nn = len(fl)
            gw = 16 if nn == 5 else 21
            xe = _genes(it, cx0 + 56, py, nn, col, fl, w=gw, gap=5)
            it.append(line_top(xe + 4, py + 7, cx1 - 22, py + 7, stroke=GRAY, lw=0.6))
            dot(it, cx1 - 15, py + 7, 5.0, RED)
        ctext(it, (cx0 + cx1) / 2, y + 180, 'relleno: gen alterado · punto rojo: enfermo', 'Roboto-Regular', 7.4, GRAY)
        note = ['mismo gen en todas las familias', 'un gen distinto en cada familia; Askland lo', 'suma de muchos alelos por encima']
        note2 = ['', 'propone como causa principal', 'de un umbral; el GWAS lo apoya']
        ctext(it, (cx0 + cx1) / 2, y + 200, note[k], 'Roboto-Medium', 8.0, col)
        ctext(it, (cx0 + cx1) / 2, y + 212, note2[k], 'Roboto-Medium', 8.0, col)
    y += 244
    it.append(text(x0, y, 'Los dos ejes del modelo biaxial', 'Roboto-Bold', 9.2, NAVY))
    y = para(it, x0, y + 14, 'Genes neuroeléctricos (canales iónicos, bomba de sodio y potasio) fijarían la tonicidad '
             'afectiva; genes neuroquímicos, el rango. La clase alterada definiría el tipo de trastorno, y el alelo, '
             'la dirección del cambio.', x1 - x0, size=8.6, color=INK, lead=12.0)
    return y


def askl06(n, part):
    _sync()
    return _lamf(
        n, part, 'Herencia heterogénea o poligénica: el modelo biaxial (2006)', TAG,
        _rel('E · P1237 (revisión teórica de 2006); contraste con L29 y P1230', 'ivle08', 'pgc18'),
        'Askland propuso que, en la mayoría de los pacientes, el TB lo causa una sola alteración de efecto grande; '
        'el GWAS ha encontrado lo contrario.',
        'Modelo de Askland (P1237)',
        [('Hipótesis', 'La variabilidad poblacional se explica por heterogeneidad de locus, de alelo y de rasgo; las '
                       'interacciones entre genes modularían el fenotipo, pero no causarían la enfermedad.'),
         ('Predicción', 'Determinación mono o bigénica dentro de cada persona o familia; la clase de gen alterado '
                        'indicaría el fármaco más adecuado.'),
         ('Contraste', 'El modelo poligénico de umbral es el que mejor se ajusta a los datos familiares, de '
                       'ligamiento y de asociación (L29, p. 81); las variantes raras de efecto mayor, como la '
                       'duplicación 16p11.2, afectan a una minoría (P1230).'),
         ('Antecedente', 'Desarrolla el modelo biaxial de rango y tonicidad publicado en el mismo número.'),
         ('Estado', 'No apoyada (E6) en su forma fuerte; las variantes raras de gran efecto existen, pero no '
                    'explican la mayoría de los casos.', ESTADO['No apoyada'])],
        'Monogénico, heterogéneo e interactivo (P1237)', _fig_askl,
        [dict(title='Canales iónicos', pill='E · P1237', body=[
            'Su apuesta por los canales iónicos coincide con loci posteriores como CACNA1C, aunque por efectos '
            'pequeños y no mendelianos.']),
         dict(title='Familias', pill='L29', body=[
            'La mayoría de los pacientes con TB tiene un familiar de primer grado con TB o depresión mayor, a '
            'diferencia de la esquizofrenia o el autismo.']),
         dict(title='Lectura', pill='I', body=[
            'El modelo biaxial de rango y tonicidad, en la p. %d; la genómica de TB y esquizofrenia, en la p. %d.'
            % (pg_new('biaxial'), pg_new('pgc18'))])],
        'askl06')


for _f2 in (lich09, kend20, gord20, kong24, ivle08, askl06):
    _f2.nofix = True

PLACE = [('10', 'gwasirr', lich09), ('10', 'lich09', kend20), ('10', 'kend20', gord20), ('10', 'gord20', kong24),
         ('10', 'kong24', ivle08), ('10', 'ivle08', askl06)]
