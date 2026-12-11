"""Atlas v5.03 · psicosis, curso, TDAH, TOC y diagnóstico en la genética del TB (P1278–P1285).

Siete láminas en el cap. 10, tras la carga bipolar en la depresión mayor (wist14): modelos genéticos de la psicosis
(P1278, 2009), GWAS de la psicosis no congruente (P1279, 2012), puntuaciones poligénicas y curso (P1280, 2024), TDAH
infantil (P1281, 2022), inicio del trastorno del ánimo en hijos de alto riesgo (P1282, 2025), año del diagnóstico
(P1283, 2024) y TOC (P1284, 2020; P1285, 2019).

Figuras según el dato: escalera de modelos sobre un eje, bosque de metaanálisis con línea de umbrales, mapa de calor
de OR con barras de β, puntos pareados con barras de respuesta, bosque doble con escalera de estadístico C, matriz de
flechas de cambio acumulado y barras de centralidad con mapa de factores. El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _logx, _n  # noqa: F401

PG = None
POS = {}
TAGP = 'GENÉTICA · PSICOSIS'
TAGC = 'GENÉTICA · CURSO'
TAGM = 'GENÉTICA · COMORBILIDAD'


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


def _ell(it, xa, xb, y, col, h=9, full=True):
    it.append(rect_top(xa, y - h, xb, y + h, h, fill=_mix(col, 0.35) if full else WHITE, stroke=col, lw=1.2))


# ================================================================== Craddock 2009: modelos de la psicosis
_MOD = [('1 · Una sola psicosis', 'Rechazado', RED, [(0.0, 1.0, NAVY)]),
        ('2 · Dos procesos sin solapamiento', 'Rechazado', RED, [(0.0, 0.48, OCHRE), (0.52, 1.0, PURPLE)]),
        ('3 · Dos procesos con solapamiento', 'Dudoso', OCHRE, [(0.0, 0.62, OCHRE), (0.38, 1.0, PURPLE)]),
        ('4 · Varias entidades, una mixta', 'Posible', TEAL, [(0.0, 0.4, OCHRE), (0.32, 0.68, RED), (0.6, 1.0, PURPLE)]),
        ('5 · Continuo con estructura', 'Posible', TEAL, [(0.0, 0.24, OCHRE), (0.19, 0.43, OCHRE), (0.38, 0.62, RED),
                                                         (0.57, 0.81, PURPLE), (0.76, 1.0, PURPLE)])]


def _fig_crad(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Modelos genético-biológicos sobre el eje esquizofrenia–TB, de menor a mayor complejidad')
    g0, g1 = x0 + 200, x1 - 80
    y = t0 + 26
    ctext(it, g0 + 10, y, 'esquizofrenia', 'Roboto-Medium', 8.0, OCHRE)
    ctext(it, (g0 + g1) / 2, y, 'mixta', 'Roboto-Medium', 8.0, RED)
    ctext(it, g1 - 10, y, 'trastorno bipolar', 'Roboto-Medium', 8.0, PURPLE)
    for lab, verdict, vcol, procs in _MOD:
        y += 36
        it.append(text(x0, y + 3, lab, 'Roboto-Medium', 8.4, INK))
        it.append(line_top(g0, y, g1, y, stroke=LINE, lw=0.8))
        for k, (a, b, col) in enumerate(procs):
            yy = y - 5 + (k % 2) * 10 if len(procs) > 1 else y
            _ell(it, g0 + a * (g1 - g0), g0 + b * (g1 - g0), yy, col, h=7)
        it.append(rect_top(x1 - 68, y - 9, x1, y + 9, 4, fill=_mix(vcol, 0.15), stroke=vcol, lw=0.8))
        ctext(it, x1 - 34, y + 3, verdict, 'Roboto-Bold', 8.0, vcol)
    y += 28
    it.append(text(x0, y, 'Cada elipse es un conjunto de genes y vías que da lugar a un tramo del espectro clínico. '
                          'Esquema del atlas a partir de la fig. 1 de P1278.', 'Roboto-Regular', 7.6, GRAY))
    y += 26
    _sub(it, x0, y, 'Datos que en 2009 descartaban la dicotomía de Kraepelin')
    w = (x1 - x0 - 20) / 3.0
    bt = y + 10
    for i, lines in enumerate((['Familias suecas', '> 2 millones de núcleos', 'familiares: riesgo cruzado',
                                'de esquizofrenia y TB'],
                               ['Variantes comunes', 'CACNA1C y ZNF804A con', 'efecto a ambos lados', 'del eje'],
                               ['Esquizoafectivo bipolar', 'Genes del receptor GABA-A', 'asociados en bloque; no', 'en TB I ni en esquizofrenia'])):
        _box(it, x0 + i * (w + 10), bt, x0 + i * (w + 10) + w, bt + 76, lines, _mix(NAVY, 0.04),
             [NAVY, PURPLE, RED][i], 8.0)
    return bt + 82


def crad09(n, part):
    _sync()
    return _lamf(
        n, part, 'Genética de la psicosis: de la dicotomía a un espectro con estructura (2009)', TAGP,
        _rel('E · P1278 (revisión de Craddock, O\'Donovan y Owen sobre epidemiología genética, GWAS y CNV hasta 2009; '
             'opinión de experto)', 'wist14', 'goes12'),
        'Los datos genéticos ya no permitían sostener dos psicosis separadas; los autores proponen reconocer las formas '
        'mixtas y medir dimensiones junto a las categorías.',
        'Cinco modelos y tres pruebas (P1278)',
        [('Rechazados', 'Una sola psicosis sin especificidad, y dos enfermedades sin solapamiento: ambas chocan con '
                        'los estudios de familias, gemelos y genética molecular.'),
         ('Dudoso', 'Dos procesos solapados no se descartan, pero no explican la especificidad genética hallada en '
                    'las formas con rasgos de ambos trastornos.'),
         ('Esquizoafectivo', 'En el WTCCC, los casos esquizoafectivos bipolares (criterios RDC) mostraron más señales '
                             'fuertes que el TB I o el TB II.'),
         ('Propuesta', 'Ampliar el esquizoafectivo, que la DSM-IV define como diagnóstico de exclusión, y medir '
                       'dimensiones (manía, depresión, psicosis) como en la escala BADDS.'),
         ('Estado', 'Marco (E6): modelo conceptual coherente con los datos posteriores (pp. siguientes), no una '
                    'prueba empírica en sí.', ESTADO['Marco'])],
        'Escalera de modelos sobre un eje (P1278)', _fig_crad,
        [dict(title='CNV', pill='E · P1278', body=[
            'En 2009 las CNV raras solo aumentaban claramente en la esquizofrenia; su papel en las formas afectivas '
            'quedaba por estudiar.']),
         dict(title='Otros ejes', pill='E · P1278', body=[
            'Además del eje esquizofrenia–TB, señalan el de esquizofrenia y autismo y el de TB y depresión unipolar.']),
         dict(title='Lectura', pill='I', body=[
            'La versión de 2005, en la p. %d; las CNV del esquizoafectivo, en la p. %d.'
            % (pg_new('crad05'), pg_new('char17'))])],
        'crad09')


# ================================================================== Goes 2012: GWAS de la psicosis no congruente
_GLOC = [('rs1171113 · PRSS35/SNAP91 (6q14)', 1.23, 1.15, 1.31, '9,7 × 10⁻⁸', 1.14, '0,014'),
         ('rs9834970 · TRANK1 (3p22)', 0.82, 0.75, 0.90, '9,7 × 10⁻⁸', 1.04, '0,42'),
         ('rs2333194 · NUMB (14q24)', 0.83, 0.76, 0.91, '7,0 × 10⁻⁷', 1.12, '0,02')]
_GZ = [('0,05', 2.59), ('0,1', 2.59), ('0,2', 3.00), ('0,3', 2.91), ('0,4', 2.86), ('0,5', 2.76)]
_GPCT = [('NIMH', 960, 43.8), ('WTCCC', 873, 46.7), ('Alemania', 363, 56.3)]


def _fig_goes(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Tres señales sugestivas: OR del metaanálisis frente a controles (IC 95 %, escala log.)')
    g0, g1 = x0 + 200, x0 + 430
    X = _logx(g0, g1, 0.7, 1.4)
    y = t0 + 14
    ytop = y
    for lab, v, lo, hi, p, oc, pc in _GLOC:
        y += 26
        col = PURPLE if v > 1 else TEAL
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.0, INK)
        _whisk(it, X, y, lo, hi, col, lw=1.4)
        _mark(it, X(v), y, col, True, 4.6)
        it.append(text(X(hi) + 6, y + 3, '%s · p = %s' % (_f(v, 2), p), 'Roboto-Medium', 7.6, col))
        sig = float(pc.replace(',', '.')) < 0.05
        _rtext(it, x1, y + 3, '%s (p = %s)' % (_f(oc, 2), pc), 'Roboto-Bold' if sig else 'Roboto-Regular', 7.8,
               RED if sig else GRAY)
    y += 14
    it.append(line_top(X(1.0), ytop + 10, X(1.0), y, stroke=GRAY, lw=0.8))
    for v in (0.7, 0.85, 1.0, 1.2, 1.4):
        ctext(it, X(v), y + 11, _f(v, 2) if v == 0.85 else _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    _rtext(it, x1, ytop + 6, 'Caso-caso (no congruente', 'Roboto-Bold', 7.6, NAVY)
    _rtext(it, x1, ytop + 16, 'frente al resto del TB)', 'Roboto-Bold', 7.6, NAVY)
    y += 24
    it.append(text(x0, y, 'Ningún marcador alcanzó p < 5 × 10⁻⁸; la potencia solo bastaba para OR en torno a 1,3.',
                   'Roboto-Regular', 7.8, GRAY))
    # Z frente a umbrales
    y += 30
    _sub(it, x0, y, 'Carga poligénica de esquizofrenia (PGC) en el TB no congruente: Z caso-caso según el umbral')
    ya, yb = y + 14, y + 124
    Xp = _scale(x0 + 50, x0 + 360, 0, 5)
    Yz = _scale(yb, ya, 2.0, 3.2)
    for v in (2.0, 2.5, 3.0):
        it.append(line_top(x0 + 50, Yz(v), x0 + 360, Yz(v), stroke=LINE, lw=0.5))
        _rtext(it, x0 + 42, Yz(v) + 3, _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    zs = Yz(1.96)
    it.append(line_top(x0 + 50, min(zs, yb), x0 + 360, min(zs, yb), stroke=RED, lw=0.8))
    for i in range(5):
        it.append(line_top(Xp(i), Yz(_GZ[i][1]), Xp(i + 1), Yz(_GZ[i + 1][1]), stroke=OCHRE, lw=1.8))
    for i, (thr, z) in enumerate(_GZ):
        _mark(it, Xp(i), Yz(z), OCHRE, True, 4.0)
        ctext(it, Xp(i), Yz(z) - 8, _f(z, 2), 'Roboto-Medium', 7.4, OCHRE)
        ctext(it, Xp(i), yb + 12, 'p < ' + thr, 'Roboto-Regular', 7.4, GRAY)
    it.append(text(x0 + 52, yb - 4, 'eje desde Z = 2,0 (p ≈ 0,05)', 'Roboto-Regular', 7.2, RED))
    # porcentajes
    bx = x0 + 400
    it.append(text(bx, ya, 'Psicosis no congruente en', 'Roboto-Bold', 8.2, NAVY))
    it.append(text(bx, ya + 11, 'cada muestra de TB', 'Roboto-Bold', 8.2, NAVY))
    yy = ya + 18
    Wp = _scale(bx + 64, x1 - 30, 0, 60)
    for lab, nn, pct in _GPCT:
        yy += 22
        _rtext(it, bx + 58, yy + 3, lab, 'Roboto-Regular', 7.8, INK)
        it.append(rect_top(bx + 64, yy - 7, Wp(pct), yy + 7, 2, fill=_mix(RED, 0.5), stroke=RED, lw=0.5))
        it.append(text(Wp(pct) + 4, yy + 3, '%s %%' % _f(pct, 1), 'Roboto-Medium', 7.6, RED))
    return yb + 22


def goes12(n, part):
    _sync()
    return _lamf(
        n, part, 'La psicosis no congruente en el TB: un GWAS y una carga poligénica (2012)', TAGP,
        _rel('E · P1279 (NIMH, WTCCC y muestra alemana: 2.196 casos con psicosis no congruente y 8.148 controles; '
             'metaanálisis de efectos fijos)', 'crad09', 'allar18'),
        'Ningún locus alcanzó la significación genómica, pero la carga poligénica de esquizofrenia fue mayor en el TB '
        'con psicosis no congruente que en el resto del TB.',
        'Subfenotipo de psicosis no congruente (P1279)',
        [('Definición', 'Delirios o alucinaciones de contenido ajeno a los temas maníacos o depresivos, o inserción, '
                        'difusión y control del pensamiento (DSM-IV).'),
         ('Frecuencia', 'Entre el 44 y el 56 % de cada muestra de TB; en la literatura previa, de un tercio a la mitad '
                        'de la psicosis bipolar.'),
         ('Loci', 'SNAP91 (OR 1,23) y NUMB se enriquecieron también frente al resto del TB; TRANK1 no, y parece una '
                  'señal del TB en general.'),
         ('Poligénico', 'Más alelos de riesgo de esquizofrenia en el TB no congruente, en todos los umbrales (p mínima '
                        '0,003 con p < 0,2); diseño caso-caso por controles compartidos con el PGC.'),
         ('Estado', 'Parcial (E4): sin locus genómico; la carga de esquizofrenia se reprodujo después con muestras '
                    'mayores (p. %d).' % pg_new('allar18'), ESTADO['Parcial'])],
        'Bosque de loci, línea de umbrales y frecuencias (P1279)', _fig_goes,
        [dict(title='Clínica', pill='E · P1279', body=[
            'La psicosis no congruente se asocia a peor evolución, peor respuesta al litio y más intentos de '
            'suicidio en los estudios citados.']),
         dict(title='SNAP91', pill='E · P1279', body=[
            'Proteína presináptica del reciclaje de vesículas que inhibe la fosfolipasa C-γ1, vía del inositol '
            'relacionada con el litio (hipótesis).']),
         dict(title='Lectura', pill='I', body=[
            'El gradiente de la carga de esquizofrenia, en la p. %d; la psicosis maníaca frente a la depresiva, en '
            'la p. %d.' % (pg_new('allar18'), pg_new('mark18'))])],
        'goes12')


# ================================================================== Song 2024: carga poligénica y curso
_SONG = {  # (fila, columna): (OR, lo, hi) o texto
    (0, 0): (1.16, 1.10, 1.23), (0, 1): (0.91, 0.86, 0.96), (0, 2): (0.84, 0.80, 0.89),
    (1, 0): 'heterogéneo', (1, 1): (1.19, 1.12, 1.26), (1, 2): 'n. s.',
    (2, 0): (0.88, 0.83, 0.93), (2, 1): '—', (2, 2): (1.15, 1.09, 1.21)}
_SROW = ['Remisión completa entre episodios', 'Psicosis en los episodios', 'Trastorno de ansiedad comórbido']
_SCOL = [('TB', PURPLE), ('esquizofrenia', OCHRE), ('depresión mayor', GRAY)]
_SGAF = [('TB', 0.78, 0.38, 1.17, PURPLE, True), ('esquizofrenia', -0.49, -0.88, -0.11, OCHRE, False),
         ('depresión mayor', -0.70, -1.00, -0.40, GRAY, True)]


def _fig_song(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR por DE de cada puntuación poligénica (metaanálisis Suecia + Reino Unido, IC 95 %)')
    c0 = x0 + 190
    cw = (x1 - c0) / 3.0
    y = t0 + 30
    for j, (lab, col) in enumerate(_SCOL):
        ctext(it, c0 + cw * (j + 0.5), y, 'Puntuación de ' + lab, 'Roboto-Bold', 8.2, col)
    y += 8
    for i, rlab in enumerate(_SROW):
        yt = y + i * 46
        _rtext(it, c0 - 10, yt + 26, rlab, 'Roboto-Medium', 8.2, INK)
        for j in range(3):
            v = _SONG[(i, j)]
            cx0 = c0 + cw * j + 3
            if isinstance(v, tuple):
                o, lo, hi = v
                col = PURPLE if o > 1 else TEAL
                it.append(rect_top(cx0, yt + 4, cx0 + cw - 6, yt + 42, 4, fill=_mix(col, 0.12 + abs(o - 1) * 2.2),
                                   stroke=col, lw=0.8))
                ctext(it, cx0 + (cw - 6) / 2, yt + 21, _f(o, 2), 'Roboto-Bold', 10.0, INK)
                ctext(it, cx0 + (cw - 6) / 2, yt + 34, '%s–%s' % (_f(lo, 2), _f(hi, 2)), 'Roboto-Regular', 7.6, INK)
            else:
                it.append(rect_top(cx0, yt + 4, cx0 + cw - 6, yt + 42, 4, fill=WHITE, stroke=LINE, lw=0.8))
                ctext(it, cx0 + (cw - 6) / 2, yt + 27, v, 'Roboto-Regular', 8.0, GRAY)
    y += 3 * 46 + 16
    _legend(it, c0, y, [('más probable con más carga', _mix(PURPLE, 0.5), 'sq'),
                        ('menos probable', _mix(TEAL, 0.5), 'sq')], size=7.6)
    it.append(text(x0, y + 14, 'Heterogéneo: OR 1,21 en el Reino Unido y 1,02 en Suecia. —: sin asociación comunicada.',
                   'Roboto-Regular', 7.4, GRAY))
    # GAF
    y += 44
    _sub(it, x0, y, 'Funcionamiento global (GAF-función): β por DE de cada puntuación (IC 95 %)')
    g0, g1 = c0, x1 - 60
    X = _scale(g0, g1, -1.2, 1.3)
    ytop = y + 4
    for lab, b, lo, hi, col, sig in _SGAF:
        y += 22
        _rtext(it, g0 - 10, y + 3, 'Puntuación de ' + lab, 'Roboto-Regular', 8.0, INK)
        it.append(rect_top(min(X(0), X(b)), y - 6, max(X(0), X(b)), y + 6, 2, fill=_mix(col, 0.55 if sig else 0.2),
                           stroke=col, lw=0.6))
        _whisk(it, X, y, lo, hi, INK, lw=1.0)
        it.append(text(max(X(hi), X(0)) + 6, y + 3, ('+' if b > 0 else '') + _f(b, 2) + ('' if sig else ' (n. s.)'),
                       'Roboto-Medium', 7.8, col))
    y += 12
    it.append(line_top(X(0), ytop + 8, X(0), y, stroke=GRAY, lw=0.8))
    for v in (-1, -0.5, 0, 0.5, 1):
        ctext(it, X(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    return y + 16


def song24(n, part):
    _sync()
    return _lamf(
        n, part, 'Tres cargas poligénicas, tres cursos del TB: el eco de Kraepelin (2024)', TAGC,
        _rel('E · P1280 (SWEBIC, 5.180 casos, y BDRN, 2.577; PRS-CS de TB, esquizofrenia y depresión en un mismo '
             'modelo; coagregación en registros suecos)', 'goes12', 'coom20'),
        'Más carga de TB se asocia a remisión completa y mejor funcionamiento; más carga de esquizofrenia o de '
        'depresión, a remisión incompleta; la de esquizofrenia, además, a psicosis.',
        'Subfenotipos del curso y genética (P1280)',
        [('Diseño', 'Solo casos de TB; las tres puntuaciones entran juntas, de modo que cada efecto es neto de las '
                    'otras dos; metaanálisis de efectos aleatorios.'),
         ('Remisión', 'OR de remisión completa de 1,16 por DE de carga de TB, de 0,91 por la de esquizofrenia y de '
                      '0,84 por la de depresión mayor.'),
         ('Comorbilidad', 'La carga de TB protege frente a la ansiedad comórbida (OR 0,88) y la de depresión la '
                          'favorece (OR 1,15).'),
         ('Familia', 'Con un familiar con TB, más GAF y menos ansiedad que con un familiar con esquizofrenia o '
                     'depresión; menos psicosis que con esquizofrenia en la familia.'),
         ('Estado', 'Apoyada (E4): dos cohortes de dos países y una prueba familiar independiente; poder predictivo '
                    'escaso para un paciente.', ESTADO['Apoyada'])],
        'Mapa de calor de OR y barras de β (P1280)', _fig_song,
        [dict(title='Gravedad', pill='E · P1280', body=[
            'Más carga de TB no significa episodios más leves: en SWEBIC se asoció a más ingresos. Indica un TB más '
            'típico, episódico.']),
         dict(title='Subtipos', pill='E · P1280', body=[
            'Los resultados se mantuvieron en el TB I; en el TB II solo persistió la menor remisión con más carga de '
            'depresión (OR 0,87).']),
         dict(title='Lectura', pill='I', body=[
            'Doce puntuaciones frente a cuatro rasgos, en la p. %d; la psicosis no congruente, en la p. %d.'
            % (pg_new('coom20'), pg_new('goes12'))])],
        'song24')


# ================================================================== Nunez 2022: TDAH de inicio infantil
_NGRP = [('TDAH infantil (234)', RED), ('Sin TDAH (963)', GRAY), ('Déficit de inicio adulto (178)', OCHRE)]
_NADHD = [(1.51, 1.28, 1.77), (1.23, 1.10, 1.36), (1.32, 1.11, 1.57)]
_NBD = [(1.51, 1.27, 1.79), (1.70, 1.52, 1.90), (1.60, 1.32, 1.94)]
_NALDA = [('Litio', 4.7, 5.6, 4.4, '0,005'), ('Lamotrigina', 4.5, 5.6, 4.4, '0,007'),
          ('Antipsicóticos', 4.1, 5.5, 3.6, '0,020'), ('Valproato', 4.9, 5.2, 4.6, '0,47')]


def _fig_nune(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR de cada puntuación poligénica frente a 777 controles sin TB (IC 95 %, escala log.)')
    g0, g1 = x0 + 190, x1 - 60
    X = _logx(g0, g1, 1.0, 2.0)
    y = t0 + 18
    ytop = y
    for (lab, col), a, b in zip(_NGRP, _NADHD, _NBD):
        y += 18
        _rtext(it, g0 - 10, y + 10, lab, 'Roboto-Medium', 8.2, INK)
        for (v, lo, hi), dy, c, full in ((a, 0, BLUE, True), (b, 14, PURPLE, False)):
            _whisk(it, X, y + dy, lo, hi, c, lw=1.2)
            _mark(it, X(v), y + dy, c, full, 4.0)
            it.append(text(X(hi) + 5, y + dy + 3, _f(v, 2), 'Roboto-Medium', 7.4, c))
        it.append(rect_top(g0 - 180, y - 8, g0 - 176, y + 22, 1, fill=col, stroke=col, lw=0.4))
        y += 22
    y += 8
    for v in (1.0, 1.25, 1.5, 2.0):
        it.append(line_top(X(v), ytop + 8, X(v), y, stroke=GRAY if v == 1.0 else LINE, lw=0.8 if v == 1.0 else 0.5))
        ctext(it, X(v), y + 11, _f(v, 2) if v == 1.25 else _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    y += 26
    _legend(it, g0, y, [('puntuación de TDAH', BLUE, 'dot'), ('puntuación de TB', PURPLE, 'open')], size=7.8)
    y += 16
    it.append(text(x0, y, 'Entre casos: TDAH infantil frente a sin TDAH, OR 1,20 para la puntuación de TDAH (p = 0,012); '
                          'inicio adulto, 1,07 (p = 0,38).', 'Roboto-Bold', 7.8, RED))
    y += 12
    it.append(text(x0, y, 'La puntuación de TB no difirió entre los tres grupos de casos.', 'Roboto-Regular', 7.8,
                   GRAY))
    # Alda
    y += 22
    _sub(it, x0, y, 'Respuesta profiláctica (escala de Alda, subescala A, media; p del TDAH infantil frente a sin TDAH)')
    y += 6
    Wd = _scale(g0, g1 - 40, 0, 6)
    for lab, a, b, c, p in _NALDA:
        y += 30
        _rtext(it, g0 - 10, y + 2, lab, 'Roboto-Medium', 8.2, INK)
        for k, (v, (gl, col)) in enumerate(zip((a, b, c), _NGRP)):
            yy = y - 10 + k * 9
            it.append(rect_top(g0, yy - 3.5, Wd(v), yy + 3.5, 1, fill=_mix(col, 0.65), stroke=col, lw=0.4))
            it.append(text(Wd(v) + 4, yy + 3, _f(v, 1), 'Roboto-Regular', 7.0, col))
        sig = float(p.replace(',', '.')) < 0.05
        _rtext(it, x1, y + 2, 'p = ' + p, 'Roboto-Bold' if sig else 'Roboto-Regular', 7.8, RED if sig else GRAY)
    return y + 14


def nune22(n, part):
    _sync()
    return _lamf(
        n, part, 'TB con TDAH infantil: más carga genética de TDAH y peor respuesta (2022)', TAGM,
        _rel('E · P1281 (Biobanco Bipolar de la Clínica Mayo: 2.198 casos, 1.443 genotipados, y 777 controles; '
             'LDpred2 con los GWAS del PGC)', 'song24', 'free25'),
        'Solo el TDAH diagnosticado en la infancia eleva la puntuación de TDAH dentro del TB; el déficit atencional de '
        'inicio adulto se parece genéticamente al TB sin TDAH.',
        'TDAH infantil, déficit adulto y TB (P1281)',
        [('Grupos', '350 con TDAH infantil, 254 con déficit atencional de inicio adulto y 1.594 sin TDAH; TB '
                    'confirmado con SCID, TDAH por historia clínica.'),
         ('Clínica', 'Con TDAH infantil, más jóvenes, más varones, más ansiedad y más dependencia de alcohol y '
                     'nicotina (p < 0,001); igual tipo de TB, psicosis y suicidio.'),
         ('Genética', 'Todos los grupos superan a los controles en carga de TDAH y de TB; solo el TDAH infantil '
                      'supera al TB sin TDAH en carga de TDAH.'),
         ('Respuesta', 'Peor respuesta al litio (4,7 frente a 5,6) y a la lamotrigina (4,5 frente a 5,6) con TDAH '
                       'infantil; el grupo adulto también respondió peor.'),
         ('Estado', 'Parcial (E4): un biobanco, TDAH no evaluado con entrevista estructurada y potencia limitada en '
                    'el grupo adulto.', ESTADO['Parcial'])],
        'Puntos pareados y barras de respuesta (P1281)', _fig_nune,
        [dict(title='Déficit adulto', pill='E · P1281', body=[
            'Los autores sugieren que la inatención de inicio adulto sin TDAH infantil puede ser un síntoma del propio '
            'TB.']),
         dict(title='Estimulantes', pill='E · P1281', body=[
            'Los tomaban el 70 % con TDAH infantil y el 75 % del grupo adulto, frente al 54 % sin TDAH.']),
         dict(title='Lectura', pill='I', body=[
            'TDAH y TB en la clínica, en la p. %d; el TDAH como predictor del inicio, en la p. %d.'
            % (pg_new('adhdbd'), pg_new('free25'))])],
        'nune22')


# ================================================================== Freeman 2025: inicio en hijos de alto riesgo
_FHR = [('Autorregulación', 1.19, 1.06, 1.34, 1.49, 1.20, 1.85), ('TDAH', 1.19, 1.06, 1.34, 1.42, 1.16, 1.75),
        ('Riesgo de adicción', 1.16, 1.04, 1.30, 1.33, 1.08, 1.63), ('TB', 1.14, 1.02, 1.28, 1.33, 1.08, 1.64),
        ('Neuroticismo', 1.18, 1.06, 1.32, None, None, None), ('Depresión mayor', 1.17, 1.04, 1.31, None, None, None),
        ('Ansiedad', 1.15, 1.02, 1.28, 1.14, 0.93, 1.41), ('Bienestar subjetivo', 0.89, 0.79, 0.99, 0.98, 0.79, 1.20),
        ('Talla (control)', 0.96, 0.86, 1.09, None, None, None)]
_FC = [('Puntuaciones solas', 0.60), ('Antecedente familiar de TB', 0.63), ('Psicopatología precoz', 0.65),
       ('Familia + psicopatología', 0.68), ('Las tres juntas', 0.70)]


def _fig_free(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'HR por DE, ajustado por antecedente familiar y psicopatología precoz (IC 95 %, log.)')
    g0, g1 = x0 + 130, x0 + 390
    X = _logx(g0, g1, 0.75, 1.9)
    y = t0 + 12
    ytop = y
    for lab, a, alo, ahi, b, blo, bhi in _FHR:
        y += 24
        _rtext(it, g0 - 8, y + 6, lab, 'Roboto-Regular', 8.0, INK)
        _whisk(it, X, y, alo, ahi, NAVY, lw=1.1)
        _mark(it, X(a), y, NAVY, alo > 1 or ahi < 1, 3.6)
        if b is not None:
            sig = blo > 1 or bhi < 1
            _whisk(it, X, y + 10, blo, bhi, PURPLE, lw=1.1)
            _mark(it, X(b), y + 10, PURPLE, sig, 3.6)
            it.append(text(X(bhi) + 4, y + 13, _f(b, 2), 'Roboto-Medium', 7.2, PURPLE))
    y += 20
    it.append(line_top(X(1.0), ytop + 10, X(1.0), y, stroke=GRAY, lw=0.8))
    for v in (0.8, 1.0, 1.25, 1.5):
        ctext(it, X(v), y + 11, _f(v, 2) if v == 1.25 else _f(v, 1), 'Roboto-Regular', 7.2, GRAY)
    y += 26
    _legend(it, g0 - 120, y, [('cualquier inicio afectivo (399)', NAVY, 'dot'), ('inicio de TB (104)', PURPLE, 'dot'),
                              ('vacío: n. s.', GRAY, 'open')], size=7.6)
    # C
    cx0 = x0 + 420
    it.append(text(cx0, t0 + 24, 'Discriminación (estadístico C)', 'Roboto-Bold', 8.4, NAVY))
    Yc = _scale(t0 + 190, t0 + 42, 0.5, 0.75)
    for v in (0.5, 0.6, 0.7):
        it.append(line_top(cx0 + 20, Yc(v), x1, Yc(v), stroke=LINE, lw=0.5))
        _rtext(it, cx0 + 16, Yc(v) + 3, _f(v, 1), 'Roboto-Regular', 7.2, GRAY)
    bw = (x1 - cx0 - 30) / 5.0
    for i, (lab, c) in enumerate(_FC):
        bx = cx0 + 24 + i * bw
        col = OCHRE if i == 0 else (NAVY if i < 4 else PURPLE)
        it.append(rect_top(bx, Yc(c), bx + bw - 6, Yc(0.5), 2, fill=_mix(col, 0.55), stroke=col, lw=0.5))
        ctext(it, bx + (bw - 6) / 2, Yc(c) - 5, _f(c, 2), 'Roboto-Bold', 7.6, col)
        ctext(it, bx + (bw - 6) / 2, Yc(0.5) + 12, str(i + 1), 'Roboto-Medium', 7.4, INK)
    yy = Yc(0.5) + 24
    for i, (lab, _c) in enumerate(_FC):
        it.append(text(cx0, yy + i * 11, '%d · %s' % (i + 1, lab), 'Roboto-Regular', 7.2, INK))
    yy += 5 * 11 + 6
    it.append(text(cx0, yy, 'Añadir las puntuaciones a 4: p = 0,12', 'Roboto-Bold', 7.4, RED))
    _box(it, cx0, yy + 8, x1, yy + 62, ['HR de los factores clínicos', 'Familiar con TB: 2,99',
                                         'TDAH previo: 3,32', 'Ansiedad previa: 2,55'], _mix(NAVY, 0.05), NAVY, 7.8)
    return max(y + 6, yy + 66)


def free25(n, part):
    _sync()
    return _lamf(
        n, part, 'Hijos de alto riesgo: genes, familia y síntomas previos ante el inicio (2025)', TAGC,
        _rel('E · P1282 (siete cohortes prospectivas de cinco países: 1.064 jóvenes, 660 con un familiar de primer '
             'grado con TB; 399 inicios en 6,3 años de media)', 'nune22', 'jons24'),
        'Ocho puntuaciones predicen el inicio afectivo más allá de la familia y del TDAH o la ansiedad previos; las de '
        'autorregulación, TDAH y adicción pesan más para el TB.',
        'Predicción del primer episodio afectivo (P1282)',
        [('Muestra', 'Hijos y hermanos de pacientes con TB y controles sin antecedente afectivo, seguidos de 1992 a '
                     '2023 con entrevistas y consenso diagnóstico.'),
         ('Clínica', 'El antecedente familiar de TB (HR 2,99), el TDAH previo (3,32) y la ansiedad previa (2,55) '
                     'fueron los predictores más fuertes.'),
         ('Genética', 'Con todo ajustado, HR de 1,14 a 1,19 por DE; la talla, control negativo, no se asoció. En el TB, '
                      'autorregulación 1,49 y TDAH 1,42.'),
         ('Interacción', 'Las cargas de TB, ansiedad y adicción predicen más sin antecedente familiar; las de TDAH y '
                         'autorregulación, solo con él.'),
         ('Estado', 'Parcial (E4): prospectivo y multicéntrico, pero las puntuaciones no mejoran la discriminación '
                    'del modelo clínico completo.', ESTADO['Parcial'])],
        'Bosque doble y escalera de discriminación (P1282)', _fig_free,
        [dict(title='Utilidad', pill='E · P1282', body=[
            'Las puntuaciones solas discriminan poco (C 0,60); en jóvenes sin antecedente familiar llegan a 0,69.']),
         dict(title='Especificidad', pill='E · P1282', body=[
            'Ansiedad y bienestar subjetivo predicen el inicio afectivo en general, pero no el del TB.']),
         dict(title='Lectura', pill='I', body=[
            'El TDAH infantil dentro del TB, en la p. %d; la evolución de los hijos de alto riesgo, en la p. %d.'
            % (pg_new('nune22'), pg_new('barlong'))])],
        'free25')


# ================================================================== Jonsson 2024: año del diagnóstico
_JPGS = [('Puntuación de TB', PURPLE), ('Puntuación de TB I', NAVY), ('Puntuación de depresión', GRAY),
         ('Puntuación de TDAH', BLUE)]
_JSUB = ['Todo el TB (3.818)', 'TB I (1.913)', 'TB II (973)', 'TB no especificado (800)']
_JB = {(0, 0): -0.0076, (1, 0): -0.0092, (2, 0): 0.0054, (3, 0): 0.0082,
       (1, 1): -0.0060, (3, 1): 0.0060,
       (0, 2): -0.0088, (1, 2): -0.0093, (2, 2): 0.010, (3, 2): 0.012,
       (0, 3): -0.012, (1, 3): -0.013, (3, 3): 0.011}


def _fig_jons(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cambio acumulado de la puntuación media entre 1972 y 2016 (β anual × 44 años, en DE)')
    c0 = x0 + 140
    cw = (x1 - c0) / 4.0
    y = t0 + 30
    for j, s in enumerate(_JSUB):
        w = s.split(' (')
        ctext(it, c0 + cw * (j + 0.5), y, w[0], 'Roboto-Bold', 8.2, NAVY)
        ctext(it, c0 + cw * (j + 0.5), y + 11, '(' + w[1], 'Roboto-Regular', 7.6, GRAY)
    y += 24
    rh = 60
    S = 70.0  # px por DE
    for i, (lab, col) in enumerate(_JPGS):
        yc = y + i * rh + rh / 2
        _rtext(it, c0 - 10, yc + 3, lab, 'Roboto-Medium', 8.2, INK)
        it.append(line_top(c0, yc, x1, yc, stroke=LINE, lw=0.5))
        for j in range(4):
            cx = c0 + cw * (j + 0.5)
            if (i, j) in _JB:
                d = _JB[(i, j)] * 44
                yt = yc - d * S
                arrow(it, cx, yc, cx, yt, color=col, lw=2.4, head=7.0)
                it.append(text(cx + 8, (yc + yt) / 2 + 3, ('+' if d > 0 else '−') + _f(abs(d), 2), 'Roboto-Bold',
                               8.0, col))
            else:
                dot(it, cx, yc, 2.2, GRAY)
                it.append(text(cx + 6, yc + 3, 'n. s.', 'Roboto-Regular', 7.4, GRAY))
    y += 4 * rh + 14
    it.append(text(x0, y, 'Flecha hacia arriba: la carga media aumenta en quienes se diagnosticaron más tarde. Punto: '
                          'sin cambio significativo (Bonferroni, p < 0,010).', 'Roboto-Regular', 7.6, GRAY))
    y += 12
    it.append(text(x0, y, 'La puntuación de esquizofrenia no cambió de forma significativa. Primer diagnóstico '
                          'hospitalario en registro (CIE-8, 9 y 10).', 'Roboto-Regular', 7.6, GRAY))
    return y + 6


def jons24(n, part):
    _sync()
    return _lamf(
        n, part, 'El TB que se diagnostica hoy tiene otra genética que en 1972 (2024)', TAGC,
        _rel('E · P1283 (SWEBIC y PREFECT, Suecia: 3.818 casos con primer ingreso por TB entre 1972 y 2016; PRS-CS, '
             'metaanálisis por lote de genotipado)', 'free25', 'hami20'),
        'Con cada año de diagnóstico más reciente baja la carga de TB y sube la de depresión y TDAH; el TB I apenas '
        'cambia y el TB II y el no especificado concentran el cambio.',
        'Puntuaciones poligénicas y época diagnóstica (P1283)',
        [('Pregunta', 'Si los criterios y su aplicación han cambiado, el perfil poligénico de quienes reciben el '
                      'diagnóstico de TB también debería haber cambiado.'),
         ('Resultado', 'β anual de −0,0076 para la carga de TB y de +0,0082 para la de TDAH; en 44 años, una tercera '
                       'parte de DE en cada sentido.'),
         ('Subtipos', 'En el TB I solo bajan la carga de TB I y sube la de TDAH; en el TB II cambian las cuatro, con '
                      'la de depresión en aumento.'),
         ('Lectura', 'Coherente con la ampliación del espectro hacia casos antes diagnosticados de depresión mayor y '
                     'con el solapamiento clínico con el TDAH.'),
         ('Estado', 'Parcial (E4): una sola cohorte, solo vivos en 2009–2017 y solo diagnósticos hospitalarios; '
                    'cambio poblacional, no individual.', ESTADO['Parcial'])],
        'Matriz de flechas de cambio acumulado (P1283)', _fig_jons,
        [dict(title='Litio', pill='E · P1283', body=[
            'La carga de depresión se asocia a peor respuesta al litio: un TB de perfil distinto podría responder '
            'peor en los estudios recientes.']),
         dict(title='Investigación', pill='E · P1283', body=[
            'Los GWAS y las puntuaciones dependen de cuándo y cómo se diagnosticaron los casos que los '
            'alimentan.']),
         dict(title='Lectura', pill='I', body=[
            'La estabilidad del diagnóstico, en la p. %d; carga bipolar en la depresión, en la p. %d.'
            % (pg_new('dxstab19'), pg_new('wist14'))])],
        'jons24')


# ================================================================== Hamidian 2020 y PGC 2019: TOC y TB
_HGEN = [('CACNA1C', 0.338), ('GRIA1', 0.157), ('DRD2', 0.114), ('NOS1', 0.090), ('SLC18A1', 0.066),
         ('HTR2A', 0.066), ('DRD1', 0.050), ('GRIK2', 0.048), ('DRD5', 0.046), ('HTR1A', 0.044)]
_FACT = [('Compulsivo', TEAL, ['anorexia nerviosa', 'TOC', 'Tourette (débil)']),
         ('Ánimo y psicosis', PURPLE, ['depresión mayor', 'TB', 'esquizofrenia']),
         ('Neurodesarrollo', OCHRE, ['autismo', 'TDAH', 'Tourette', 'depresión mayor'])]


def _fig_hami(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Genes candidatos compartidos: de la literatura a la red (P1284)')
    y = t0 + 30
    g0 = x0 + 60
    W = _scale(g0, g0 + 200, 0, 400)
    for lab, v, col in (('TB', 397, PURPLE), ('TOC', 148, TEAL), ('Ambos', 58, NAVY), ('En la red', 34, RED)):
        _rtext(it, g0 - 8, y + 3, lab, 'Roboto-Medium', 8.0, INK)
        it.append(rect_top(g0, y - 7, W(v), y + 7, 2, fill=_mix(col, 0.55), stroke=col, lw=0.5))
        it.append(text(W(v) + 5, y + 3, str(v), 'Roboto-Bold', 8.0, col))
        y += 20
    it.append(text(x0, y + 4, 'Genes con alguna asociación publicada', 'Roboto-Regular', 7.4, GRAY))
    it.append(text(x0, y + 14, '(candidatos, ligamiento y GWAS).', 'Roboto-Regular', 7.4, GRAY))
    # centralidad
    bx0 = x0 + 330
    it.append(text(bx0 - 60, t0 + 22, 'Centralidad de intermediación en la red', 'Roboto-Bold', 8.4, NAVY))
    Bc = _scale(bx0, x1 - 30, 0, 0.36)
    yy = t0 + 26
    for lab, v in _HGEN:
        yy += 13
        _rtext(it, bx0 - 6, yy + 3, lab, 'Roboto-Medium', 7.6, INK)
        it.append(rect_top(bx0, yy - 4.5, Bc(v), yy + 4.5, 1, fill=_mix(NAVY, 0.5), stroke=NAVY, lw=0.4))
        it.append(text(Bc(v) + 4, yy + 3, _f(v, 3), 'Roboto-Regular', 7.0, NAVY))
    # PGC 2019
    y = max(y + 24, yy + 22)
    _sub(it, x0, y, 'La genómica a gran escala: tres factores genéticos en ocho trastornos (P1285, 2019)')
    w = (x1 - x0 - 20) / 3.0
    bt = y + 10
    for i, (name, col, members) in enumerate(_FACT):
        bx = x0 + i * (w + 10)
        it.append(rect_top(bx, bt, bx + w, bt + 104, 6, fill=_mix(col, 0.08), stroke=col, lw=1.4))
        ctext(it, bx + w / 2, bt + 16, name, 'Roboto-Bold', 8.8, col)
        for k, m in enumerate(members):
            bold = m in ('TB', 'TOC')
            ctext(it, bx + w / 2, bt + 36 + k * 16, m, 'Roboto-Bold' if bold else 'Roboto-Regular', 8.4,
                  RED if bold else INK)
    y = bt + 122
    it.append(text(x0, y, '232.964 casos y 494.162 controles; los tres factores explican el 51 % de la varianza '
                          'genética; 109 loci pleiotrópicos.', 'Roboto-Regular', 7.8, INK))
    y += 12
    it.append(text(x0, y, 'TB y TOC caen en factores distintos: el solapamiento clínico no se traduce en un factor '
                          'genético común.', 'Roboto-Bold', 7.8, RED))
    return y + 6


def hami20(n, part):
    _sync()
    return _lamf(
        n, part, 'TOC y TB: red de genes candidatos frente a la genómica a gran escala', TAGM,
        _rel('E · P1284 (enriquecimiento de 58 genes compartidos tomados de la literatura; WebGestalt y Cytoscape) y '
             'P1285 (PGC: ocho trastornos, 232.964 casos)', 'jons24', 'ocon21'),
        'La red de candidatos apunta a la sinapsis dopaminérgica y a CACNA1C; el GWAS transdiagnóstico sitúa al TB y '
        'al TOC en factores genéticos distintos.',
        'Comorbilidad obsesiva y genética (P1284, P1285)',
        [('Clínica', 'Entre el 12 y el 23 % de los pacientes con TOC tienen TB, y entre el 21 y el 35 % de los TB '
                     'tienen síntomas obsesivos (cifras citadas en P1284).'),
         ('Red', '34 genes, 7 vías y 3 regiones; las vías más centrales, la sinapsis dopaminérgica (FDR 3,9 × 10⁻⁸) '
                 'y la señal del AMPc.'),
         ('Límite', 'Las listas de partida mezclan genes candidatos no replicados con hallazgos de GWAS; el '
                    'enriquecimiento hereda ese sesgo de selección.'),
         ('PGC 2019', 'El TB se agrupa con la depresión y la esquizofrenia; el TOC, con la anorexia y el Tourette. 23 '
                      'loci afectan a cuatro o más trastornos.'),
         ('Estado', 'Propuesta (E7) para la red de candidatos; el marco del PGC (E4) no apoya una base genética '
                    'específica de la comorbilidad.', ESTADO['Propuesta'])],
        'Barras de genes y mapa de factores (P1284, P1285)', _fig_hami,
        [dict(title='Antagonismo', pill='E · P1285', body=[
            'Once loci tienen efectos opuestos según el trastorno: un mismo alelo puede subir un riesgo y bajar '
            'otro.']),
         dict(title='Desarrollo', pill='E · P1285', body=[
            'Los loci pleiotrópicos se expresan más en el cerebro desde el segundo trimestre de gestación.']),
         dict(title='Lectura', pill='I', body=[
            'TOC y TB en la clínica, en la p. %d; el TB y otros trastornos en el genoma, en la p. %d.'
            % (pg_new('ocdbp'), pg_new('ocon21'))])],
        'hami20')


PLACE = [('10', 'wist14', crad09), ('10', 'crad09', goes12), ('10', 'goes12', song24), ('10', 'song24', nune22),
         ('10', 'nune22', free25), ('10', 'free25', jons24), ('10', 'jons24', hami20)]
