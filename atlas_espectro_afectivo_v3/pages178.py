"""Atlas v4.99 · genética clásica (segunda parte) y variantes raras (P1238–P1245).

Cinco láminas en el cap. 10, tras el modelo biaxial de herencia (askl06): los gemelos de Maudsley y la relación
genética entre manía y depresión (P1238, 2003), los modelos genéticos del espectro bipolar (P1240, 2003), la era del
ligamiento y su metaanálisis (P1239, 2001; P1241, 2011; P1242, 2014), el solapamiento genético con ocho trastornos y
con el consumo de sustancias (P1243, 2021) y las variantes raras de efecto grande (P1242, P1244, P1245).

Figuras según el dato: concordancias de gemelos en pesas con la partición de la varianza de la manía y la depresión,
tres esquemas de modelos de herencia del espectro, gráfico de lod por estudio con el umbral de significación, pesas
de correlación genética entre 2013 y 2019 y escala logarítmica de OR de variantes comunes y raras. El estado lo
asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages41 import para
from pages33 import dot, ctext
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _logx, _n

PG = None
POS = {}
TAG = 'GENÉTICA · HERENCIA'
TAGV = 'GENÉTICA · VARIANTES'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


# ================================================================== McGuffin et al. 2003, gemelos de Maudsley
_CONC = [('Probando TB: cogemelo con TB', 40.0, 5.4, PURPLE),
         ('Probando TB: cogemelo con TB o unipolar', 66.7, 18.9, PURPLE),
         ('Probando unipolar: cogemelo con unipolar o TB', 45.6, 20.2, TEAL),
         ('Bertelsen 1977, probando TB, definición amplia', 79.0, 19.0, GRAY)]


def _stack(it, x, y, X, parts, h=20):
    """Barra apilada: parts = [(valor 0–1, color, etiqueta)]."""
    acc = 0.0
    for v, col, lab in parts:
        xa, xb = X(acc), X(acc + v)
        it.append(rect_top(xa, y, xb, y + h, 1, fill=col, stroke=WHITE, lw=0.8))
        if lab:
            ctext(it, (xa + xb) / 2, y + h / 2 + 3.2, lab, 'Roboto-Medium', 8.0, WHITE if col != LINE else INK)
        acc += v


def _fig_mcgu(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Concordancia por probando en gemelos y partición de la varianza (P1238)')
    # pesas de concordancia
    g0, g1 = x0 + 222, x1 - 40
    X = _scale(g0, g1, 0, 100)
    y = t0 + 30
    for v in (0, 25, 50, 75, 100):
        it.append(line_top(X(v), y - 6, X(v), y + 4 * 26 - 8, stroke=LINE, lw=0.5))
        ctext(it, X(v), y + 4 * 26 + 4, '%d %%' % v, 'Roboto-Regular', 7.8, GRAY)
    for lab, mz, dz, col in _CONC:
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.4, INK)
        it.append(line_top(X(dz), y, X(mz), y, stroke=_mix(col, 0.45), lw=2.2))
        _mark(it, X(dz), y, col, False, 4.6)
        _mark(it, X(mz), y, col, True, 4.8)
        ctext(it, X(mz), y - 7, _f(mz, 1 if mz % 1 else 0), 'Roboto-Medium', 7.8, col)
        ctext(it, X(dz), y - 7, _f(dz, 1 if dz % 1 else 0), 'Roboto-Regular', 7.8, col)
        y += 26
    _legend(it, x0, y + 16, [('monocigóticos', PURPLE, 'dot'), ('dicigóticos', PURPLE, 'open')], size=8.0)
    # partición de la varianza
    y += 42
    it.append(text(x0, y, 'Varianza de la propensión en el modelo de propensiones correlacionadas', 'Roboto-Bold',
                   9.0, NAVY))
    B = _scale(x0 + 90, x1 - 10, 0, 1)
    y += 14
    it.append(text(x0, y + 14, 'Manía', 'Roboto-Bold', 9.0, PURPLE))
    _stack(it, 0, y, B, [(0.25, _mix(PURPLE, 0.55), 'genes comunes 25 %'), (0.60, PURPLE, 'genes propios 60 %'),
                         (0.15, LINE, 'ambiente 15 %')])
    y += 34
    it.append(text(x0, y + 14, 'Depresión', 'Roboto-Bold', 9.0, TEAL))
    _stack(it, 0, y, B, [(0.72, TEAL, 'genes 72 % (60–81)'), (0.28, LINE, 'ambiente 28 %')])
    y += 34
    bw = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + bw, y + 58, ['Correlaciones entre manía y depresión', 'genética 0,65 (0,58–0,75)',
                                      'ambiente no familiar 0,59 (0,15–0,84)'], fill=INFOFILL, stroke=NAVY, size=8.4)
    _box(it, x0 + bw + 16, y, x1, y + 58, ['Varianza genética de la manía', 'propia de la manía: 0,60 / 0,85',
                                            '= 71 %, no compartida con la depresión'],
         fill=NOTEFILL, stroke=PURPLE, size=8.4)
    return y + 60


def mcgu03(n, part):
    _sync()
    return _lamf(
        n, part, 'Gemelos de Maudsley: la manía tiene genes propios (2003)', TAG,
        _rel('E · P1238 (67 parejas con probando TB y 177 con probando unipolar, registro de gemelos del Maudsley, '
             '1948–1992)', 'askl06', 'kels03'),
        'La heredabilidad del TB es del 85 %; la manía y la depresión comparten parte de sus genes, pero el 71 % de la '
        'carga genética de la manía le es propia.',
        'Registro de gemelos del Maudsley (P1238)',
        [('Muestra', '30 parejas monocigóticas y 37 dicigóticas con probando TB (TB I y TB II juntos), diagnósticos '
                     'DSM-IV ciegos a la cigosidad; se añaden 68 y 109 parejas con probando unipolar.'),
         ('Heredabilidad', '85 % (73–93) con concordancia estricta y 89 % (61–100) con concordancia amplia; el '
                           'ambiente compartido por la familia no aportó varianza.'),
         ('Dos umbrales', 'Se rechazó que el TB sea una forma más grave de la depresión unipolar sobre un mismo '
                          'continuo de propensión, y también que sean independientes.'),
         ('Contraste', 'Las concordancias se parecen a las de Bertelsen (1977): 67 frente a 79 % en monocigóticos y '
                       '19 % en dicigóticos en ambos estudios.'),
         ('Estado', 'Apoyada (E4): muestra clínica pequeña; los intervalos son amplios y la ausencia de ambiente '
                    'compartido no se puede descartar.', ESTADO['Apoyada'])],
        'Concordancias y partición genética (P1238)', _fig_mcgu,
        [dict(title='Ambiente', pill='E · P1238', body=[
            'El 15 % de la varianza de la manía es ambiental no familiar y se correlaciona con el de la depresión '
            '(0,59): los mismos sucesos podrían pesar en ambos polos.']),
         dict(title='Riesgo de la población', pill='E · P1238', body=[
            'Con un riesgo poblacional del 1 % en lugar del 0,32 %, la heredabilidad baja al 80 % y el patrón no '
            'cambia.']),
         dict(title='Lectura', pill='I', body=[
            'La heredabilidad según el método, en la p. %d; los modelos genéticos del espectro, en la p. %d.'
            % (pg_new('gord20'), pg_new('kels03'))])],
        'mcgu03')


# ================================================================== Kelsoe 2003, genética del espectro bipolar
def _fig_kels(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Tres maneras de relacionar genes y fenotipos del espectro (P1240) y lo que midió el GWAS')
    cw = (x1 - x0 - 2 * 14) / 3.0
    y = t0 + 22
    h = 214
    cols = [('A · Continuo con umbrales', NAVY), ('B · Conjuntos de genes solapados', PURPLE),
            ('C · Lo que midió el GWAS (2019)', TEAL)]
    for k, (title, col) in enumerate(cols):
        cx0 = x0 + k * (cw + 14)
        it.append(rect_top(cx0, y, cx0 + cw, y + h, 5, fill=_mix(col, 0.06), stroke=col, lw=1.0))
        ctext(it, cx0 + cw / 2, y + 17, title, 'Roboto-Bold', 9.2, col)
    # A: eje de propensión
    cx0 = x0
    ax0, ax1 = cx0 + 14, cx0 + cw - 14
    ya = y + 70
    n = 12
    for i in range(n):
        xa = ax0 + i * (ax1 - ax0) / n
        it.append(rect_top(xa, ya, xa + (ax1 - ax0) / n + 0.5, ya + 12, 0, fill=_mix(NAVY, 0.1 + 0.07 * i),
                           stroke=_mix(NAVY, 0.1 + 0.07 * i), lw=0.2))
    ctext(it, (ax0 + ax1) / 2, ya - 8, 'propensión genética', 'Roboto-Regular', 7.6, GRAY)
    labs = ['ciclotimia', 'TB II', 'TB I', 'esquizoafectivo']
    for i, lab in enumerate(labs):
        xt = ax0 + (i + 1) * (ax1 - ax0) / 5.0
        it.append(line_top(xt, ya - 2, xt, ya + 30 + (i % 2) * 14, stroke=NAVY, lw=0.9))
        ctext(it, xt, ya + 40 + (i % 2) * 14, lab, 'Roboto-Medium', 7.8, NAVY)
    para(it, cx0 + 12, y + 140, 'Un mismo conjunto de genes; cada umbral separa una forma más grave y más rara. '
         'Predice que los familiares de las formas graves tengan más formas leves.', cw - 24, size=7.8, color=INK,
         lead=10.4)
    # B: tres conjuntos
    cx0 = x0 + cw + 14
    cx = cx0 + cw / 2
    cy = y + 92
    r = 36
    for dx, dy, lab, c in ((-22, -12, 'TB I', NAVY), (22, -12, 'TB II', PURPLE), (0, 24, 'unipolar', TEAL)):
        dot(it, cx + dx, cy + dy, r, _mix(c, 0.16), stroke=c, lw=1.0)
    for dx, dy, lab, c in ((-38, -26, 'TB I', NAVY), (38, -26, 'TB II', PURPLE), (0, 46, 'unipolar', TEAL)):
        ctext(it, cx + dx, cy + dy, lab, 'Roboto-Bold', 8.0, c)
    dot(it, cx, cy - 2, 3.4, INK)
    para(it, cx0 + 12, y + 172, 'Genes comunes a TB I y TB II, otros propios de cada fenotipo y un conjunto más '
         'frecuente que predispone sobre todo al TB II.', cw - 24, size=7.8, color=INK, lead=10.4)
    # C: datos del GWAS de 2019
    cx0 = x0 + 2 * (cw + 14)
    B = _scale(cx0 + 54, cx0 + cw - 30, 0, 30)
    yb = y + 46
    it.append(text(cx0 + 12, yb, 'heredabilidad por SNP', 'Roboto-Regular', 7.8, GRAY))
    for lab, v in (('TB I', 25), ('TB II', 11)):
        yb += 22
        it.append(text(cx0 + 12, yb + 9, lab, 'Roboto-Bold', 8.4, TEAL))
        it.append(rect_top(B(0), yb, B(v), yb + 13, 1, fill=TEAL, stroke=TEAL, lw=0.4))
        it.append(text(B(v) + 4, yb + 10, '%d %%' % v, 'Roboto-Medium', 8.0, TEAL))
    yb += 36
    ctext(it, cx0 + cw / 2, yb, 'correlación genética TB I–TB II', 'Roboto-Regular', 7.8, GRAY)
    ctext(it, cx0 + cw / 2, yb + 22, '0,89', 'Roboto-Bold', 18.0, TEAL)
    para(it, cx0 + 12, y + 186, 'Muy relacionados, pero no idénticos (P1234, resumido en P1243).', cw - 24,
         size=7.8, color=INK, lead=10.4)
    y += h + 18
    it.append(text(x0, y, 'Datos de familias que discute la revisión', 'Roboto-Bold', 9.2, NAVY))
    y = para(it, x0, y + 14, 'En los familiares de primer grado de probandos con TB I, el TB I y el TB II tuvieron una '
             'frecuencia parecida (8,5 y 6,1 %; Coryell, 1984). En los familiares de probandos con TB II predominó '
             'el TB II, lo que sugiere que esta forma «se transmite fiel» y no es solo un grado menor del TB I.',
             x1 - x0, size=8.6, color=INK, lead=12.0)
    return y


def kels03(n, part):
    _sync()
    return _lamf(
        n, part, 'Genes del espectro bipolar: ¿un continuo o conjuntos solapados? (2003)', TAG,
        _rel('E · P1240 (revisión de 2003); contraste con P1238, P1234 y P1243', 'mcgu03', 'baro01'),
        'Kelsoe propuso que el espectro no es un solo continuo genético: hay genes compartidos y genes propios de '
        'cada forma; el GWAS de 2019 encaja con esa idea.',
        'Argumentos genéticos del espectro (P1240)',
        [('Observación', 'Los familiares de probandos bipolares presentan muchos fenotipos del espectro: TB I, TB II, '
                         'depresión, ciclotimia, temperamentos afectivos y, a veces, psicosis.'),
         ('Gemelos', 'Entre los cogemelos de 69 probandos monocigóticos de Bertelsen hubo 46 con trastorno bipolar '
                     'y otros 14 con otra psicosis, trastorno afectivo, trastorno de personalidad o suicidio.'),
         ('Modelo', 'Una parte cuantitativa (genes comunes que gradúan la gravedad) y otra categórica (genes más '
                    'específicos de cada fenotipo).'),
         ('Contraste', 'Los gemelos de Maudsley rechazaron el modelo de dos umbrales entre la depresión unipolar y '
                       'el TB (P1238), y el GWAS separa TB I y TB II con una correlación de 0,89 (P1234).'),
         ('Estado', 'Parcial (E6): modelo de experto que los datos genómicos posteriores apoyan en parte; el '
                    'continuo con umbrales único no se sostiene.', ESTADO['Parcial'])],
        'Continuo, conjuntos solapados y datos (P1240, P1234)', _fig_kels,
        [dict(title='Temperamentos', pill='E · P1240', body=[
            'El temperamento ciclotímico se observa en torno al 6 % de la población general, frente al 1 % del '
            'TB; serían los mismos genes en menor número.']),
         dict(title='Psicosis', pill='E · P1240', body=[
            'El solapamiento de regiones del genoma con la esquizofrenia fue el hallazgo más inesperado del '
            'ligamiento; el GWAS lo confirmó después (P105).']),
         dict(title='Lectura', pill='I', body=[
            'Los gemelos de Maudsley, en la p. %d; TB y esquizofrenia en el PGC de 2018, en la p. %d.'
            % (pg_new('mcgu03'), pg_new('pgc18'))])],
        'kels03')


# ================================================================== Baron 2001 y Tang et al. 2011, la era del ligamiento
_LOD = [('Winokur 1969', 3.3, None, 'Xq28', NAVY), ('Mendlewicz 1974', 8.1, None, 'Xq28', NAVY),
        ('Mendlewicz 1980', 4.0, None, 'Xq28', NAVY), ('Baron 1987', 6.64, None, 'Xq28', NAVY),
        ('Baron 1993', 3.55, 5.33, 'Xq28', NAVY), ('Straub 1994', 3.41, None, '21q22', TEAL),
        ('Smyth 1997', 3.87, None, '21q22', TEAL), ('Aita 1999', 3.35, None, '21q22', TEAL)]
_META = [('MSP', '5q14.3–q23.3', 'p = 4,6 × 10⁻⁸'), ('MSP', '14q11.2–q13.1', 'p = 6,0 × 10⁻⁸'),
         ('MSP', '5p13.3–q13.3', 'p = 3,6 × 10⁻⁷'), ('GSMA', '3p25.3–p22.1', 'p = 0,006'),
         ('GSMA', '10p14–q11.21', 'p = 0,013')]


def _fig_baro(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Lod máximos publicados por región (P1239) y metaanálisis de 13 rastreos (P1241)')
    g0, g1 = x0 + 26, x0 + 352
    ytop, ybot = t0 + 30, t0 + 236
    Y = _scale(ybot, ytop, 0, 9)
    for v in range(0, 10, 3):
        it.append(line_top(g0, Y(v), g1, Y(v), stroke=LINE, lw=0.5))
        _rtext(it, g0 - 6, Y(v) + 3, str(v), 'Roboto-Regular', 7.8, GRAY)
    it.append(text(x0, ytop - 10, 'lod', 'Roboto-Regular', 7.8, GRAY))
    it.append(line_top(g0, Y(3.3), g1, Y(3.3), stroke=RED, lw=1.0))
    it.append(text(g1 + 3, Y(3.3) - 2, 'umbral', 'Roboto-Medium', 7.0, RED))
    it.append(text(g1 + 3, Y(3.3) + 7, '3,3', 'Roboto-Medium', 7.0, RED))
    step = (g1 - g0) / float(len(_LOD))
    for i, (lab, v, v2, reg, col) in enumerate(_LOD):
        xc = g0 + step * (i + 0.5)
        if v2:
            it.append(rect_top(xc - 5, Y(v2), xc + 5, Y(v), 2, fill=_mix(col, 0.35), stroke=col, lw=0.8))
            ctext(it, xc, Y(v2) - 6, '%s–%s' % (_f(v, 2), _f(v2, 2)), 'Roboto-Medium', 7.4, col)
        else:
            it.append(line_top(xc, Y(0), xc, Y(v), stroke=col, lw=2.0))
            dot(it, xc, Y(v), 4.6, col)
            ctext(it, xc, Y(v) - 8, _f(v, 2 if v * 100 % 10 else 1), 'Roboto-Medium', 7.6, col)
        yr = lab.split()[1]
        ctext(it, xc, ybot + 12, lab.split()[0], 'Roboto-Regular', 6.8, INK)
        ctext(it, xc, ybot + 22, yr, 'Roboto-Regular', 7.2, GRAY)
    _legend(it, g0, ybot + 42, [('Xq28 (marcadores fenotípicos)', NAVY, 'dot'), ('21q22', TEAL, 'dot')], size=7.8)
    # columna derecha
    c0 = g1 + 34
    w = x1 - c0
    it.append(text(c0, t0 + 32, 'Metaanálisis de 2011', 'Roboto-Bold', 9.0, NAVY))
    y = para(it, c0, t0 + 46, 'Dos métodos sobre los mismos 13 rastreos de TB señalan regiones casi distintas.', w,
             size=8.0, color=INK, lead=10.8)
    y += 4
    for meth, reg, p in _META:
        y += 17
        col = PURPLE if meth == 'MSP' else OCHRE
        it.append(rect_top(c0, y - 10, c0 + 36, y + 3, 2, fill=_mix(col, 0.2), stroke=col, lw=0.7))
        ctext(it, c0 + 18, y - 0.5, meth, 'Roboto-Bold', 7.4, col)
        it.append(text(c0 + 42, y, reg, 'Roboto-Medium', 8.0, INK))
        _rtext(it, x1, y, p, 'Roboto-Regular', 7.8, GRAY)
    y = para(it, c0, y + 18, 'Los tres primeros superan el umbral de significación de Lander y Kruglyak.', w,
             size=7.6, color=GRAY, lead=10.2)
    y = max(y, ybot + 50) + 14
    bw = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + bw, y + 58, ['18p11 (Berrettini, 1994 y 1997)', 'p < 0,00001 en la muestra original;',
                                      'sin replicación en muestras con potencia'], fill=NOTEFILL, stroke=RED, size=8.4)
    _box(it, x0 + bw + 16, y, x1, y + 58, ['1986–2006 (P1242)', 'linkage y genes candidatos:',
                                            'ningún hallazgo replicado de forma robusta'],
         fill=INFOFILL, stroke=NAVY, size=8.4)
    return y + 60


def baro01(n, part):
    _sync()
    return _lamf(
        n, part, 'La era del ligamiento: lod altos que no se replicaron (1969–2011)', 'GENÉTICA · LIGAMIENTO',
        _rel('E · P1239 (carta de 2001 sobre Xq28, 18p11 y 21q22), P1241 (metaanálisis de 2011) y P1242 (2014)',
             'kels03', 'ocon21'),
        'Varios estudios familiares superaron el umbral de ligamiento, pero ninguna región se confirmó de forma '
        'consistente; el GWAS los sustituyó a partir de 2007.',
        'Ligamiento en familias con TB (P1239, P1241)',
        [('Xq28', 'Daltonismo y déficit de G6PD dieron lod de 3,3 a 8,1 entre 1969 y 1987; con ADN se estudiaron tres '
                  'de las cuatro familias israelíes y solo una mantuvo un lod positivo (2,09).'),
         ('18p11', 'Ligamiento limitado a las familias con transmisión paterna; el taller de 1999 concluyó que ningún '
                   'estudio mostraba un ligamiento significativo.'),
         ('21q22', 'Lod de 3,41 (1994) y 3,35 (1999) en las mismas familias; la región 21q21, a unos 50 cM, no '
                   'es compatible con un único locus.'),
         ('Umbral', 'El lod de 3,3 de 1995 conlleva un 5 % de falsos positivos por rastreo, que crece con modelos '
                    'diagnósticos y genéticos múltiples.'),
         ('Estado', 'No apoyada (E4) para las regiones concretas; el ligamiento no encontró genes de efecto grande, '
                    'coherente con la herencia poligénica.', ESTADO['No apoyada'])],
        'Lod por estudio y regiones del metaanálisis (P1239, P1241)', _fig_baro,
        [dict(title='Replicación', pill='E · P1239', body=[
            'Una vez alcanzado el umbral, bastaba p < 0,01 en otra muestra para «confirmar»; relajar así el '
            'criterio eleva los falsos positivos.']),
         dict(title='Variantes raras', pill='E · P1241', body=[
            'Los autores proponen reutilizar los datos de ligamiento para buscar variantes poco frecuentes '
            '(1–5 %) y raras (menos del 1 %).']),
         dict(title='Lectura', pill='I', body=[
            'La curva de loci del GWAS, en la p. %d; las variantes raras, en la p. %d.'
            % (pg_new('kong24'), pg_new('palm22'))])],
        'baro01')


# ================================================================== O'Connell y Coombes 2021, solapamiento genético
_RG = [('Esquizofrenia', 0.68, 0.70), ('Depresión mayor', 0.47, 0.36), ('TOC', None, 0.31),
       ('Anorexia nerviosa', None, 0.21), ('TDAH', None, 0.14), ('Autismo', None, 0.14)]
_RGS = [('Trastorno por consumo de alcohol', 0.30), ('Consumo de cannabis', 0.27), ('Consumo de tabaco', 0.10)]


def _fig_ocon(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Correlación genética del TB con otros trastornos con SNP comunes: 2013 frente a 2019')
    g0, g1 = x0 + 190, x1 - 60
    X = _scale(g0, g1, 0, 0.8)
    y = t0 + 32
    yend = y + len(_RG) * 22 + len(_RGS) * 22 + 40
    for v in (0, 0.2, 0.4, 0.6, 0.8):
        it.append(line_top(X(v), y - 10, X(v), yend - 10, stroke=LINE, lw=0.5))
        ctext(it, X(v), yend + 2, _f(v, 1), 'Roboto-Regular', 7.8, GRAY)
    it.append(text(x0, y - 2, 'Trastornos psiquiátricos', 'Roboto-Bold', 8.8, NAVY))
    for lab, a, b in _RG:
        y += 22
        _rtext(it, g0 - 12, y + 3, lab, 'Roboto-Regular', 8.6, INK)
        if a is not None:
            it.append(line_top(X(a), y, X(b), y, stroke=_mix(PURPLE, 0.45), lw=2.0))
            _mark(it, X(a), y, GRAY, False, 4.4)
        _mark(it, X(b), y, PURPLE, True, 4.8)
        s = _f(b, 2) if a is None else '%s → %s' % (_f(a, 2), _f(b, 2))
        it.append(text(g1 + 8, y + 3, s.replace('→', 'a'), 'Roboto-Regular', 8.0, INK))
    y += 26
    it.append(text(x0, y - 2, 'Consumo de sustancias', 'Roboto-Bold', 8.8, NAVY))
    for lab, b in _RGS:
        y += 22
        _rtext(it, g0 - 12, y + 3, lab, 'Roboto-Regular', 8.6, INK)
        _mark(it, X(b), y, OCHRE, True, 4.8)
        it.append(text(g1 + 8, y + 3, _f(b, 2), 'Roboto-Regular', 8.0, INK))
    _legend(it, x0, yend + 22, [('5 trastornos, 2013 (P105)', GRAY, 'open'), ('8 trastornos, 2019 (P1243)', PURPLE,
                                                                             'dot'),
                                ('sustancias, 2019–2020 (P1243)', OCHRE, 'dot')], size=7.8)
    y = yend + 40
    bw = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + bw, y + 52, ['Variantes estructurales (P1243)', 'una sola CNV robusta: duplicación 16p11.2;',
                                      '1q21.1 y 3q29, sin significación genómica'],
         fill=INFOFILL, stroke=NAVY, size=8.2)
    _box(it, x0 + bw + 16, y, x1, y + 52, ['Subfenotipos (P1243)', 'intento suicida: más carga de depresión;',
                                            'TDAH infantil previo: más carga de TDAH'],
         fill=NOTEFILL, stroke=PURPLE, size=8.2)
    return y + 54


def ocon21(n, part):
    _sync()
    return _lamf(
        n, part, 'Solapamiento genético del TB con ocho trastornos y con las sustancias (2021)', TAG,
        _rel("E · P1243 (revisión de 2021, con el análisis de ocho trastornos de 2019); contraste con P105 (2013)",
             'baro01', 'palm22'),
        'Con más muestra, la correlación con la esquizofrenia se mantiene alrededor de 0,7 y la de la depresión baja '
        'a 0,36; aparecen solapamientos con el TOC, la anorexia y el alcohol.',
        "Revisión de O'Connell y Coombes (P1243)",
        [('Heredabilidad', 'Entre el 60 y el 90 % en gemelos, del 44 % en las adopciones suecas y del 18,6 % con '
                           'SNP comunes en el GWAS publicado en 2021 (P106).'),
         ('Psiquiatría', 'Correlaciones de 0,70 con la esquizofrenia, 0,36 con la depresión mayor, 0,31 con el '
                         'TOC, 0,21 con la anorexia nerviosa y 0,14 con el TDAH y el autismo.'),
         ('Sustancias', 'Trastorno por consumo de alcohol 0,30, consumo de cannabis 0,27 y de tabaco 0,10; parte de la '
                        'comorbilidad tendría una base genética común.'),
         ('Litio', 'Más carga genética de depresión o de esquizofrenia se asoció a peor respuesta al litio en dos '
                  'estudios de 2018 y 2020.'),
         ('Estado', 'Apoyada (E2): síntesis de consorcios con cientos de miles de personas, casi todas de '
                    'ascendencia europea.', ESTADO['Apoyada'])],
        'Correlaciones genéticas en 2013 y 2019 (P105, P1243)', _fig_ocon,
        [dict(title='Depresión', pill='E · P1243', body=[
            'La correlación con la depresión mayor bajó de 0,47 (2013) a 0,36 (2019); la de la esquizofrenia apenas '
            'cambió (0,68 y 0,70).']),
         dict(title='CNV', pill='E · P1243', body=[
            'El TB tiene menos CNV que la esquizofrenia; las mismas CNV causan déficit cognitivo, menos marcado en '
            'el TB.']),
         dict(title='Lectura', pill='I', body=[
            'El mapa de correlaciones de 2013, en la p. %d; las variantes raras, en la p. %d.'
            % (pg_new('pgc18') - 1, pg_new('palm22'))])],
        'ocon21')


# ================================================================== Palmer et al. 2022 y Thorgeirsson et al. 2025
_OR = [('Variantes comunes del GWAS', 1.1, 1.3, None, 'P1230', TEAL),
       ('Duplicación 16p11.2 (CNV)', 2.12, 9.0, 4.37, 'P1230', NAVY),
       ('Variantes truncantes ultrarraras en AKAP11', None, None, 7.06, 'P1244', PURPLE)]
_SEQ = [(2014, 'Consorcio de secuenciación', 'unos 3.500 casos con exoma', 'P1242'),
        (2022, 'BipEx', '13.933 casos y 14.422 controles', 'P1244'),
        (2025, 'Islandia y UK Biobank', '6.078 casos y más de 600.000 controles', 'P1245')]


def _fig_palm(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Tamaño del efecto de variantes comunes y raras (OR, escala logarítmica)')
    g0, g1 = x0 + 220, x1 - 50
    X = _logx(g0, g1, 1, 12)
    y = t0 + 30
    yend = y + len(_OR) * 30 + 2
    for v in (1, 2, 4, 8, 12):
        it.append(line_top(X(v), y - 8, X(v), yend, stroke=GRAY if v == 1 else LINE, lw=0.9 if v == 1 else 0.5))
        ctext(it, X(v), yend + 11, str(v), 'Roboto-Regular', 7.8, GRAY)
    for lab, lo, hi, v, src, col in _OR:
        y += 30
        _rtext(it, g0 - 12, y - 6, lab, 'Roboto-Regular', 8.6, INK)
        _rtext(it, g0 - 12, y + 5, src, 'Roboto-Regular', 7.4, GRAY)
        if lo is not None and v is None:
            it.append(rect_top(X(lo), y - 6, X(hi), y + 6, 2, fill=_mix(col, 0.4), stroke=col, lw=0.8))
            it.append(text(X(hi) + 8, y + 3, '%s–%s' % (_f(lo, 1), _f(hi, 1)), 'Roboto-Medium', 8.0, col))
        else:
            if lo is not None:
                _whisk(it, X, y, lo, hi, col)
            _mark(it, X(v), y, col, True, 5.2)
            it.append(text(X(v) + 8, y - 6, _f(v, 2), 'Roboto-Medium', 8.0, col))
    y = yend + 34
    it.append(text(x0, y, 'Muestras de secuenciación del TB', 'Roboto-Bold', 9.0, NAVY))
    T = _scale(x0 + 30, x1 - 30, 2012, 2026)
    yl = y + 44
    it.append(line_top(T(2012), yl, T(2026), yl, stroke=GRAY, lw=1.0))
    for yr in (2014, 2018, 2022, 2026):
        ctext(it, T(yr), yl + 14, str(yr), 'Roboto-Regular', 7.6, GRAY)
    for yr, name, sz, src in _SEQ:
        dot(it, T(yr), yl, 5.0, PURPLE)
        xa = T(yr)
        if yr == 2025:
            _rtext(it, xa + 8, yl - 22, name + ' (' + src + ')', 'Roboto-Bold', 8.0, NAVY)
            _rtext(it, xa + 8, yl - 11, sz, 'Roboto-Regular', 7.8, INK)
        else:
            it.append(text(xa - 6, yl + 30, name + ' (' + src + ')', 'Roboto-Bold', 8.0, NAVY))
            it.append(text(xa - 6, yl + 41, sz, 'Roboto-Regular', 7.8, INK))
    y = yl + 60
    bw = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + bw, y + 58, ['CNV de novo (P1242)', '4,3 % de los casos frente al 2,0 % de los',
                                      'controles; un tercio del tamaño que en la esquizofrenia'],
         fill=INFOFILL, stroke=NAVY, size=8.2)
    _box(it, x0 + bw + 16, y, x1, y + 58, ['GSK3β, la diana del litio', 'las proteínas de AKAP11 y HECTD2',
                                            'interactúan con ella (P1244, P1245)'],
         fill=NOTEFILL, stroke=PURPLE, size=8.2)
    return y + 60


def palm22(n, part):
    _sync()
    return _lamf(
        n, part, 'Variantes raras de efecto grande: AKAP11 y HECTD2 (2022–2025)', TAGV,
        _rel('E · P1244 (exomas de 13.933 casos, 2022), P1245 (genomas de 6.078 casos, 2025) y P1242 (2014)',
             'ocon21', 'kong24'),
        'La secuenciación encontró genes raros con OR de 4 a 7, frente a 1,1–1,3 de las variantes comunes; son '
        'pocos portadores y explican una minoría de los casos.',
        'Exomas y genomas en el TB (P1244, P1245)',
        [('BipEx, 2022', 'Exceso de variantes truncantes ultrarraras en genes intolerantes a la pérdida de función, '
                         'en TB I y en TB II; los genes del GWAS no están enriquecidos.'),
         ('AKAP11', 'Al combinar con el metaanálisis de exomas de la esquizofrenia, OR de 7,06 (p = 2,83 × 10⁻⁹): '
                    'gen de riesgo definitivo compartido por ambos trastornos.'),
         ('2025', 'La carga de variantes con pérdida de función en HECTD2 se asoció al TB en Islandia y UK Biobank y '
                  'se confirmó en BipEx; AKAP11 se replicó en el metaanálisis.'),
         ('2014', 'El consorcio de secuenciación reunía unos 3.500 exomas y 162 familias; el coste por megabase '
                  'había caído de 5.000 a 0,05 dólares desde 2001.'),
         ('Estado', 'Apoyada (E4): dos genes replicados; su utilidad clínica aún no se ha estudiado.',
          ESTADO['Apoyada'])],
        'Efecto, tamaño de muestra y diana común (P1230, P1242, P1244, P1245)', _fig_palm,
        [dict(title='Litio', pill='E · P1244', body=[
            'Que dos genes de riesgo converjan en la GSK3β enlaza la genética con el mecanismo propuesto del '
            'litio; no se ha estudiado si predice la respuesta.']),
         dict(title='Poligenia', pill='E · P1244', body=[
            'Las variantes raras se suman a las comunes: el TB sigue siendo poligénico, también en su parte '
            'rara.']),
         dict(title='Lectura', pill='I', body=[
            'La curva de loci comunes, en la p. %d; la brecha de la heredabilidad, en la p. %d.'
            % (pg_new('kong24'), pg_new('gord20'))])],
        'palm22')


for _f2 in (mcgu03, kels03, baro01, ocon21, palm22):
    _f2.nofix = True

PLACE = [('10', 'askl06', mcgu03), ('10', 'mcgu03', kels03), ('10', 'kels03', baro01), ('10', 'baro01', ocon21),
         ('10', 'ocon21', palm22)]
