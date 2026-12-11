"""Atlas v4.77 · pronóstico y cognición, lote 4: cognición en el TB, magnitud, perfil y prevalencia (P1182–P1187).

Seis láminas en el cap. 6, tras la comparación de la cognición en el bipolar I y II (cogbp): la revisión de metaanálisis en TB
y esquizofrenia (P1182, 2015), el perfil neurocognitivo de los trastornos del ánimo (P1183, 2015), la función ejecutiva en el
TB I y II (P1184, 2017), los subgrupos clínicos (P1185, 2018), la prevalencia del déficit según cuatro definiciones (P1186,
2018) y la revisión de 38 revisiones sistemáticas y metaanálisis (P1187, 2021).

Cada figura se elige según el dato: barras de rango del tamaño del efecto por población, curva de la deriva del tamaño del
efecto, gráficos de bosque pareados por dominio, halteras de prevalencia frente a los controles y barras de rango de
prevalencia. Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import para, ctext
from pages33 import dot
from pages34 import lforest, dumbbell
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153

PG = None
POS = {}
TAG = 'RESIDUO · COGNICIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _f(v, d=2):
    return ('%.*f' % (d, v)).replace('.', ',').replace('-', '−')


def _rtext(it, xr, base, s, font, size, col):
    it.append(text(xr - sw(s, font, size), base, s, font, size, col))


def _sq(it, cx, cy, r, col):
    it.append(rect_top(cx - r, cy - r, cx + r, cy + r, 1, fill=col, stroke=col, lw=0.8))


def _scale(x0, x1, lo, hi):
    return lambda v: x0 + (v - lo) / float(hi - lo) * (x1 - x0)


def _grid(it, X, ticks, top, bot, fmt=lambda t: _f(t, 1), bold=None):
    for t in ticks:
        it.append(line_top(X(t), top, X(t), bot, stroke=INK if t == bold else LINE, lw=1.1 if t == bold else 0.5))
        ctext(it, X(t), bot + 12, fmt(t), 'Roboto-Regular', 8.8, GRAY)


def _bands(it, X, top, bot, cuts=(0.2, 0.5, 0.8), labs=('pequeño', 'mediano', 'grande')):
    """Umbrales de Cohen: líneas discontinuas y rótulo encima."""
    for c, s in zip(cuts, labs):
        for y in range(int(top), int(bot), 6):
            it.append(line_top(X(c), y, X(c), min(y + 3, bot), stroke=GRAY, lw=0.6))
        it.append(text(X(c) + 3, top - 3, s, 'Roboto-Regular', 8.2, GRAY))


def _rbar(it, X, y, lo, hi, col, lab, lsize=9.4, lx=None, val=None):
    """Barra de rango (lo–hi) o punto si lo == hi; etiqueta a la izquierda, valor a la derecha."""
    if lab:
        _rtext(it, lx, y + 3.4, lab, 'Roboto-Regular', lsize, INK)
    if hi - lo < 1e-9:
        dot(it, X(lo), y, 5.2, col)
    else:
        it.append(rect_top(X(lo), y - 5, X(hi), y + 5, 3, fill=col, stroke=col, lw=0.6))
    s = val if val is not None else ('%s–%s' % (_f(lo), _f(hi)) if hi - lo > 1e-9 else _f(lo))
    it.append(text(X(hi) + 8, y + 3.4, s, 'Roboto-Medium', 9.0, INK))


def _pf_row(it, X, y, est, l, h, col, shape):
    """Fila de bosque: IC y marcador; si est es None no dibuja nada."""
    it.append(line_top(X(l), y, X(h), y, stroke=col, lw=1.8))
    for v in (l, h):
        it.append(line_top(X(v), y - 3.5, X(v), y + 3.5, stroke=col, lw=1.8))
    if shape == 'sq':
        _sq(it, X(est), y, 4.2, col)
    else:
        dot(it, X(est), y, 4.4, col)
    it.append(text(X(h) + 7, y + 3.2, '%s [%s a %s]' % (_f(est), _f(l), _f(h)), 'Roboto-Medium', 8.6, INK))


# ================================================================== Bortolato et al. 2015, revisión de metaanálisis
def _fig_bort(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Déficit frente a controles sanos, por población (d de Cohen; rango de los dominios)')
    lx, gx0, gx1 = x0 + 226, x0 + 238, x1 - 78
    X = _scale(gx0, gx1, 0, 1.2)
    rows = [('Primer episodio (22 estudios, 605)', 0.26, 0.80, TEAL, None),
            ('Eutimia, datos individuales (2.876)', 0.26, 0.63, BLUE, None),
            ('Eutimia, memoria verbal (60 estudios)', 0.80, 0.92, BLUE, None),
            ('Edad avanzada eutímica (382; 69 años)', 0.61, 0.88, PURPLE, None),
            ('Pediátrico (10 estudios)', 0.33, 0.77, OCHRE, None),
            ('Esquizofrenia, media global (100 est.)', 1.03, 1.03, RED, 'g 1,03')]
    top = t0 + 34
    pitch = 18.5
    bot = top + pitch * (len(rows) - 1) + 12
    _grid(it, X, (0, 0.4, 0.8, 1.2), top - 12, bot, bold=0)
    _bands(it, X, top - 12, bot)
    for k, (lab, lo, hi, col, val) in enumerate(rows):
        _rbar(it, X, top + k * pitch, lo, hi, col, lab, lx=lx, val=val)
    b = bot + 34
    _head(it, x0, b, 'TB frente a esquizofrenia: ventaja del TB por dominio (31 estudios, 2005; d)')
    rows2 = [('Fluidez verbal', 0.63), ('Memoria de trabajo verbal', 0.60), ('Control ejecutivo', 0.55),
             ('Memoria visual diferida', 0.51), ('Velocidad mental', 0.50), ('Memoria verbal inmediata', 0.43),
             ('CI', 0.36), ('Formación y cambio de concepto', 0.34), ('Memoria verbal diferida', 0.34)]
    base = b + 28
    pos = lforest(it, gx0, gx1, base, 13.5, [(lab, v, None, None, NAVY, 'dot') for lab, v in rows2], 0, 1.2,
                  [0, 0.4, 0.8, 1.2], zero=0.0, fmt='%.2f', lsize=9.4)
    del pos
    yb = base + 13.5 * (len(rows2) - 1) + 12 + 26
    yb = para(it, x0, yb, 'En el primer episodio, la esquizofrenia rinde por debajo del TB con d 0,05–0,63 en casi todos los '
              'dominios y en el CI actual y premorbido.', x1 - x0, size=9.2, lead=12.4, color=INK)
    return yb


def bort15(n, part):
    _sync()
    return _lamf(
        n, part, 'Cognición en TB y esquizofrenia: revisión de metaanálisis (2015)', TAG,
        _rel('E · P1182 (revisión sistemática de 58 metaanálisis neuropsicológicos en TB y esquizofrenia, 2015)',
             'neurotests', 'cogbp'),
        'El TB eutímico rinde entre 0,3 y 0,9 DE por debajo de los controles, sin deterioro progresivo demostrado; la '
        'esquizofrenia queda más abajo en casi todos los dominios.',
        'Revisión y hallazgos (P1182)',
        [('Diseño', 'PubMed hasta agosto de 2015: 58 metaanálisis (14 de TB o familiares, 24 de esquizofrenia, 7 comparativos y '
                    '13 de riesgo clínico o familiar de psicosis), con el tamaño del efecto en d de Cohen.'),
         ('Eutimia', 'Déficits medianos o grandes en atención, velocidad, memoria episódica y función ejecutiva. Con datos '
                     'individuales de 2.876 pacientes, d 0,26–0,63 tras ajustar por edad, sexo y CI.'),
         ('Curso', 'Doce estudios longitudinales (357 pacientes, al menos un año de seguimiento) no hallaron cambio test-retest '
                   'ni diferencia con los controles: no hay prueba de un deterioro progresivo.'),
         ('CI previo', 'En la esquizofrenia, d 0,60 antes del inicio y 1,37 después. En el TB, el déficit premorbido es pequeño '
                       'y solo aparece cuando se mide de forma retrospectiva.'),
         ('Estado', 'Apoyada: convergen decenas de metaanálisis, aunque la revisión no añade metaanálisis propio ni evalúa la '
                    'calidad de los incluidos (E2).', ESTADO['Apoyada'])],
        'Déficit por población y ventaja del TB sobre la esquizofrenia (P1182)', _fig_bort,
        [dict(title='Familiares y función', pill='E · P1182', body=[
            'Los familiares de primer grado muestran déficits pequeños en memoria verbal y función ejecutiva. La memoria de '
            'trabajo fue el dominio más ligado a la función (r 0,29); hasta dos tercios no recuperan su nivel funcional.']),
         dict(title='Subgrupos', pill='E · P1182', body=[
            'Con antecedente de psicosis, d 0,20 global y 0,39 en memoria verbal (11 estudios). El TB I rindió peor que el '
            'TB II en memoria verbal (d 0,52; 11 estudios).']),
         dict(title='Lectura', pill='I', body=[
            'Las pruebas neuropsicológicas por dominio están en la p. %d; la comparación del bipolar I y II con su función, '
            'en la p. %d.' % (pg_new('neurotests'), pg_new('cogbp'))])],
        'bort15')


# ================================================================== Porter et al. 2015, perfil neurocognitivo
def _fig_port(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Dígitos inversos en el TB eutímico: d de cada metaanálisis, por año de publicación')
    px0, px1, pt0, pt1 = x0 + 40, x1 - 60, t0 + 24, t0 + 136
    X = _scale(px0, px1, 2005, 2014)
    Y = _scale(pt1, pt0, 0, 1.2)
    for v in (0, 0.4, 0.8, 1.2):
        it.append(line_top(px0, Y(v), px1, Y(v), stroke=INK if v == 0 else LINE, lw=1.0 if v == 0 else 0.5))
        _rtext(it, px0 - 6, Y(v) + 3.2, _f(v, 1), 'Roboto-Regular', 8.8, GRAY)
    for yr in range(2005, 2015, 1):
        ctext(it, X(yr), pt1 + 13, str(yr), 'Roboto-Regular', 8.6, GRAY)
    pts = [(2006, 0.98, 'Robinson', -1), (2008, 1.02, 'Arts', -1), (2009.0, 0.75, 'Bora', -1),
           (2009.5, 0.65, 'Kurtz y Gerraty', 1), (2013, 0.60, 'Bourne (datos individuales)', 1)]
    for (a, b, _, _), (c, d, _, _) in zip(pts, pts[1:]):
        it.append(line_top(X(a), Y(b), X(c), Y(d), stroke=NAVY, lw=1.2))
    for yr, v, lab, side in pts:
        dot(it, X(yr), Y(v), 4.8, NAVY)
        s = '%s %s' % (lab, _f(v))
        if side < 0:
            ctext(it, X(yr), Y(v) - 9, s, 'Roboto-Medium', 8.8, INK)
        else:
            it.append(text(X(yr) + 4, Y(v) + 16, s, 'Roboto-Medium', 8.8, INK))
    yb = para(it, x0, pt1 + 34, 'Causas propuestas de la deriva: sesgo de publicación de los estudios pequeños antiguos y '
              'exclusión, en los análisis recientes, de muestras más graves.', x1 - x0, size=9.0, lead=12.0, color=INK)
    b = yb + 14
    _head(it, x0, b, 'Déficit frente a controles por estado clínico y grupo (d de Cohen; rango)')
    lx, gx0, gx1 = x0 + 226, x0 + 238, x1 - 78
    X2 = _scale(gx0, gx1, 0, 1.5)
    rows = [('Manía: aprendizaje verbal', 1.05, 1.43, RED, None),
            ('Depresión bipolar (3–5 estudios)', 0.64, 1.20, BLUE, None),
            ('TB eutímico (metaanálisis)', 0.40, 0.70, TEAL, None),
            ('Depresión unipolar eutímica (27)', 0.40, 0.60, GRAY, None),
            ('Depresión unipolar, CANTAB (24)', 0.34, 0.65, GRAY, None),
            ('Familiares de TB (17 estudios)', 0.17, 0.38, OCHRE, '')]
    top = b + 28
    pitch = 18.0
    bot = top + pitch * (len(rows) - 1) + 11
    _grid(it, X2, (0, 0.5, 1.0, 1.5), top - 12, bot, bold=0)
    for k, (lab, lo, hi, col, val) in enumerate(rows):
        _rbar(it, X2, top + k * pitch, lo, hi, col, lab, lx=lx, val=val)
    dot(it, X2(0.51), top + 5 * pitch, 3.4, WHITE, stroke=OCHRE, lw=1.6)
    it.append(text(X2(0.51) + 8, top + 5 * pitch + 3.4, '0,17–0,38; Stroop 0,51 (punto hueco)', 'Roboto-Medium', 9.0, INK))
    return bot + 16


def port15(n, part):
    _sync()
    return _lamf(
        n, part, 'Perfil neurocognitivo de los trastornos del ánimo (2015)', TAG,
        _rel('H · P1183 (revisión de metaanálisis en TB y depresión unipolar, suplemento de Bipolar Disorders, 2015)',
             'cogphase', 'bort15'),
        'No hay un perfil de dominio propio del TB ni de la depresión: el déficit es amplio y moderado, y su tamaño estimado ha '
        'bajado con cada metaanálisis.',
        'Argumentos de la revisión (P1183)',
        [('Método', 'Pruebas poco específicas, efectos techo y fiabilidad desigual pueden fabricar perfiles: una diferencia '
                    'significativa en una prueba y no en otra no demuestra un déficit diferencial.'),
         ('Jerarquía', 'Parte del déficit amplio sería secundario a procesos básicos: en gemelos con TB I, la velocidad de '
                       'procesamiento medió la memoria; en otra serie, la función ejecutiva explicó la memoria verbal.'),
         ('Por fase', 'El aprendizaje verbal empeora en la manía y en la depresión frente a la eutimia, y la fluidez fonética, en la '
                      'depresión; los grupos proceden de estudios distintos y no son comparables sin más.'),
         ('TB I y II', 'El TB I rinde peor, sobre todo en memoria, inhibición y cambio de tarea (d 0,02–0,37 en un estudio '
                       'directo); con 20 a 50 pacientes por grupo, los estudios no detectan efectos de ese tamaño.'),
         ('Estado', 'Marco: revisión narrativa de autores del campo, sin búsqueda sistemática declarada; razona sobre '
                    'metaanálisis ya publicados (E6).', ESTADO['Marco'])],
        'Deriva del tamaño del efecto y déficit por estado clínico (P1183)', _fig_port,
        [dict(title='Episodios y memoria', pill='H · P1183', body=[
            'En 8.229 pacientes con depresión unipolar, cada episodio previo restó un 2–3 % de memoria verbal hasta el '
            'cuarto. En el TB, la relación con el número de episodios es incoherente entre metaanálisis.']),
         dict(title='Seguimiento', pill='H · P1183', body=[
            'Doce estudios con más de un año de intervalo no hallaron cambios; solo el de seguimiento más largo (8,9 años) vio '
            'caer la función ejecutiva. Los antipsicóticos se asociaron a peor aprendizaje verbal.']),
         dict(title='Lectura', pill='I', body=[
            'La cognición por fase está en la p. %d; la revisión de metaanálisis en TB y esquizofrenia, en la p. %d.'
            % (pg_new('cogphase'), pg_new('bort15'))])],
        'port15')


# ================================================================== Dickinson et al. 2017, función ejecutiva en TB I y II
def _fig_dick(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Efecto combinado frente a controles (d; positivo = peor el TB; ensayos entre paréntesis)')
    gx0, gx1 = x0 + 200, x1 - 112
    X = _scale(gx0, gx1, -0.5, 1.5)
    dom = [('Fluidez verbal', (0.77, 0.50, 1.04, 30), (0.56, 0.37, 0.74, 12)),
           ('Memoria de trabajo', (0.55, 0.31, 0.78, 19), (0.77, 0.49, 1.05, 2)),
           ('Cambio de tarea', None, (0.38, 0.15, 0.60, 20)),
           ('Planificación', (0.40, 0.20, 0.61, 20), (0.75, 0.08, 1.39, 3)),
           ('Atención', (0.22, -0.02, 0.47, 48), (0.39, -0.13, 0.92, 22)),
           ('Inhibición', (0.54, -0.36, 1.45, 7), 'sin datos')]
    pitch, gap = 15.5, 9.0
    top = t0 + 30
    nrows = 2 * len(dom)
    bot = top + pitch * (nrows - 1) + gap * (len(dom) - 1) + 10
    _grid(it, X, (-0.5, 0, 0.5, 1.0, 1.5), top - 12, bot, bold=0)
    y = top
    for name, a, b in dom:
        it.append(text(x0, y + 3.2, name, 'Roboto-Medium', 9.4, INK))
        for sub, v, col, shape in (('TB I', a, NAVY, 'sq'), ('TB II', b, OCHRE, 'dot')):
            _rtext(it, gx0 - 10, y + 3.2, sub + ('' if not isinstance(v, tuple) else ' (%d)' % v[3]), 'Roboto-Regular',
                   8.8, GRAY)
            if isinstance(v, tuple):
                _pf_row(it, X, y, v[0], v[1], v[2], col, shape)
            elif v is None:
                it.append(text(X(-0.45), y + 3.2, '60 ensayos; I² 0,92; efecto combinado no informado', 'Roboto-Regular',
                               8.6, GRAY))
            else:
                it.append(text(X(-0.45), y + 3.2, v, 'Roboto-Regular', 8.6, GRAY))
            y += pitch
        y += gap
    ly = bot + 30
    _sq(it, x0 + 6, ly - 3, 4.2, NAVY)
    it.append(text(x0 + 16, ly, 'TB I frente a controles', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 186, ly - 3, 4.4, OCHRE)
    it.append(text(x0 + 196, ly, 'TB II frente a controles', 'Roboto-Regular', 9.0, INK))
    yb = para(it, x0, ly + 22, 'TB I frente a TB II: fluidez 0,04, memoria de trabajo 0,40 (2 ensayos), cambio de tarea '
              '0,01, planificación 0,09 y atención 0,02 en valor absoluto; todos los intervalos incluyen el cero.', x1 - x0,
              size=9.2, lead=12.4, color=INK)
    return yb


def dick17(n, part):
    _sync()
    return _lamf(
        n, part, 'Función ejecutiva en el TB I y el TB II eutímicos (2017)', TAG,
        _rel('E · P1184 (revisión sistemática y metaanálisis de 36 estudios de casos y controles en TB remitido, 2017)',
             'neurotests', 'bora18'),
        'El TB I rinde peor que los controles en los seis dominios ejecutivos y el TB II en cuatro; entre ambos subtipos no '
        'aparece una diferencia consistente.',
        'Metaanálisis (P1184)',
        [('Muestra', 'Treinta y seis estudios de 1999 a 2014 con adultos de 16 a 65 años remitidos según el DSM-IV: 35 con TB I, '
                     '8 con TB II y 7 con ambos, siempre frente a controles sanos.'),
         ('Dominios', 'Cambio de tarea (TMT-B, WCST), atención, fluidez verbal, memoria de trabajo, planificación e inhibición: '
                      '31 pruebas distintas, cinco de ellas con más del 60 % de las aplicaciones.'),
         ('Dispersión', 'La heterogeneidad fue alta en casi todos los análisis (I² de 0,44 a 0,95); los autores piden leer los '
                        'estudios uno a uno y no el efecto combinado.'),
         ('Remisión', 'La mitad de los estudios no excluyó la comorbilidad psiquiátrica; el criterio más usado fue HDRS 7 o '
                      'menos e YMRS 6 o menos, y el 39 % no fijó cuánto debía durar la remisión.'),
         ('Estado', 'Parcial: el déficit frente a controles es consistente, pero hay pocos estudios de TB II, heterogeneidad '
                    'alta y ningún análisis de moderadores (E2).', ESTADO['Parcial'])],
        'Seis dominios ejecutivos, TB I y TB II frente a controles (P1184)', _fig_dick,
        [dict(title='Pruebas', pill='E · P1184', body=[
            'Con la fluidez fonética, 15 de 19 estudios hallaron peor rendimiento significativo del TB I (d 0,16 a 0,91). '
            'Con el TMT-B, todas las comparaciones salvo dos fueron significativas.']),
         dict(title='Discrepancias', pill='E · P1184', body=[
            'La memoria de trabajo espacial (dos estudios) y la Torre de Londres no mostraron déficit en el TB I; los autores '
            'lo atribuyen a qué variante del constructo mide cada prueba.']),
         dict(title='Lectura', pill='I', body=[
            'Las pruebas por dominio están en la p. %d; el metaanálisis de los subgrupos clínicos, en la p. %d.'
            % (pg_new('neurotests'), pg_new('bora18'))])],
        'dick17')


# ================================================================== Bora 2018, subgrupos clínicos
def _fig_bora(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Diferencia por dominio (d e IC 95 %; positivo = peor el TB I o el TB con psicosis)')
    gx0, gx1 = x0 + 176, x1 - 128
    X = _scale(gx0, gx1, -0.3, 0.6)
    dom = [('Global', (0.17, 0.07, 0.27), (0.19, 0.09, 0.29)),
           ('Memoria verbal', (0.26, 0.11, 0.41), (0.28, 0.16, 0.40)),
           ('Velocidad de procesamiento', (0.21, 0.09, 0.32), (0.16, 0.04, 0.28)),
           ('Ejecutiva: velocidad', (0.16, 0.00, 0.32), (0.15, 0.03, 0.26)),
           ('Ejecutiva: precisión', (0.17, 0.03, 0.33), (0.20, 0.06, 0.35)),
           ('Memoria de trabajo', (0.02, -0.13, 0.17), (0.13, 0.02, 0.24)),
           ('Cognición social', (0.03, -0.17, 0.23), (0.22, 0.01, 0.43)),
           ('Atención', (0.17, -0.07, 0.41), (0.14, -0.02, 0.31)),
           ('Memoria visual', (0.15, -0.10, 0.41), (-0.02, -0.19, 0.16))]
    pitch, gap = 14.0, 5.0
    top = t0 + 30
    bot = top + pitch * (2 * len(dom) - 1) + gap * (len(dom) - 1) + 10
    _grid(it, X, (-0.2, 0, 0.2, 0.4, 0.6), top - 12, bot, bold=0)
    y = top
    for name, a, b in dom:
        it.append(text(x0, y + 3.2 + pitch / 2, name, 'Roboto-Medium', 9.3, INK))
        _pf_row(it, X, y, a[0], a[1], a[2], NAVY, 'sq')
        y += pitch
        _pf_row(it, X, y, b[0], b[1], b[2], RED, 'dot')
        y += pitch + gap
    ly = bot + 26
    _sq(it, x0 + 6, ly - 3, 4.2, NAVY)
    it.append(text(x0 + 16, ly, 'TB I frente a TB II (1.211 y 836; 23 estudios)', 'Roboto-Regular', 9.0, INK))
    dot(it, x0 + 306, ly - 3, 4.4, RED)
    it.append(text(x0 + 316, ly, 'con frente a sin psicosis (1.017 y 744)', 'Roboto-Regular', 9.0, INK))
    return ly + 6


def bora18(n, part):
    _sync()
    return _lamf(
        n, part, 'TB I frente a II y psicosis previa: cognición por subgrupo (2018)', TAG,
        _rel('E · P1185 (metaanálisis de 41 estudios y 48 informes sobre subgrupos clínicos del TB, 2018)', 'cogbp', 'dick17'),
        'El TB I y la psicosis previa añaden poco déficit, d 0,17 y 0,19 globales: los subtipos explican una parte pequeña de la '
        'heterogeneidad cognitiva.',
        'Metaanálisis (P1185)',
        [('Búsqueda', 'PubMed y Scopus de 1980 a agosto de 2017, con modelo de efectos aleatorios; ocho dominios, de la memoria '
                      'verbal a la cognición social.'),
         ('TB I y II', 'Sin diferencias de edad, edad de inicio, depresión ni duración entre los grupos. El TB I rindió peor en '
                       'memoria verbal, velocidad y función ejecutiva (d 0,15–0,26).'),
         ('Psicosis', 'Quienes habían tenido psicosis enfermaron antes (d 0,26) y tenían menos estudios (d 0,27); rindieron peor '
                      'en seis de los ocho dominios.'),
         ('Moderadores', 'Más ingresos se asociaron a mayor diferencia en memoria verbal y velocidad ejecutiva; los antipsicóticos, '
                         'el estado de ánimo y el número de episodios no influyeron.'),
         ('Estado', 'Apoyada: metaanálisis amplio; las diferencias son sutiles, transversales y en parte explicables por la '
                    'gravedad del curso (E2).', ESTADO['Apoyada'])],
        'Dos comparaciones por dominio: TB I frente a II y psicosis previa (P1185)', _fig_bora,
        [dict(title='Pruebas', pill='E · P1185', body=[
            'La diferencia más clara fue el aprendizaje de listas: d 0,28 entre TB I y II y 0,39 según la psicosis. Con ajuste '
            'por sesgo de publicación, la del WCST según la psicosis dejó de ser significativa.']),
         dict(title='Magnitud', pill='I', body=[
            'Con d 0,2, las distribuciones de ambos grupos se solapan en más del 90 %: el subtipo no permite anticipar la '
            'cognición de un paciente concreto.']),
         dict(title='Lectura', pill='I', body=[
            'La comparación del bipolar I y II con su función está en la p. %d; la función ejecutiva por subtipo, en la '
            'p. %d.' % (pg_new('cogbp'), pg_new('dick17'))])],
        'bora18')


# ================================================================== Douglas et al. 2018, prevalencia del déficit
def _fig_doug(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Pacientes (punto lleno) y controles (punto hueco) con déficit, a 1,5 DE')
    lx, dx0, dx1 = x0 + 196, x0 + 214, x1 - 50
    X = _scale(dx0, dx1, 0, 80)
    groups = [('Al menos un dominio alterado', [(58.9, 18.0), (23.3, 13.7), (46.5, 13.2), (38.1, 6.4)]),
              ('Dos o más dominios alterados', [(37.5, 4.0), (8.9, 3.4), (17.9, 1.9), (20.6, 1.6)]),
              ('Compuesto cognitivo global', [(18.9, 0.0), (2.9, 0.0), (12.5, 1.9), (14.3, 1.6)]),
              ('Dos o más variables sueltas', [(60.3, 14.0), (47.1, 25.8), (46.4, 13.2), (77.8, 49.2)])]
    samples = [('Ingresados, depresión grave', GRAY), ('Ambulatorios, sin medicación', GRAY),
               ('Depresión bipolar', BLUE), ('TB eutímico', TEAL)]
    pitch, ghead, ggap = 14.0, 16.0, 8.0
    top = t0 + 26
    y = top
    first = y + ghead
    for name, vals in groups:
        it.append(text(x0, y + 3, name, 'Roboto-Bold', 9.2, NAVY))
        y += ghead
        for (lab, col), (p, c) in zip(samples, vals):
            _rtext(it, lx, y + 3.2, lab, 'Roboto-Regular', 8.8, INK if col != GRAY else GRAY)
            dumbbell(it, dx0, dx1, y, 0, 80, p, c, col, GRAY)
            it.append(text(X(max(p, c)) + 9, y + 3.2, _f(p, 1).replace(',0', '') + ' %', 'Roboto-Medium', 8.6, INK))
            y += pitch
        y += ggap
    bot = y - ggap - pitch + 10
    for t in range(0, 81, 20):
        it.append(line_top(X(t), first - 10, X(t), bot, stroke=LINE, lw=0.5))
        ctext(it, X(t), bot + 12, '%d %%' % t, 'Roboto-Regular', 8.6, GRAY)
    return bot + 16


def doug18(n, part):
    _sync()
    return _lamf(
        n, part, 'Cuántos pacientes tienen déficit: cuatro definiciones (2018)', TAG,
        _rel('E · P1186 (cuatro muestras de Christchurch y Newcastle con controles emparejados, 2018)', 'kera21', 'bort15'),
        'Según la definición, el déficit del TB eutímico va del 3 % al 94 % de los pacientes: el umbral elegido decide a quién '
        'se incluye en un ensayo procognitivo.',
        'Muestras y método (P1186)',
        [('Muestras', '58 ingresados por depresión grave (8 bipolares), 69 ambulatorios sin medicación (5 TB II), 56 con '
                      'depresión bipolar y 63 con TB eutímico confirmado durante un mes; cada grupo con sus controles.'),
         ('Método', 'Puntuaciones z frente a los controles en cuatro dominios (memoria verbal, memoria visoespacial, función '
                    'ejecutiva y atención, velocidad psicomotora), con umbrales de 1, 1,5 y 2 DE.'),
         ('Extremos', 'En el TB eutímico, el 3,2 % superó 2 DE en el compuesto global y el 93,7 %, 1 DE en dos variables; con '
                      'esta última regla, también el 79,4 % de sus controles.'),
         ('CI previo', 'Restar el CI estimado con el NART subió el déficit global de los ingresados del 18,9 % al 41,5 %; 15 de '
                       'los 16 reclasificados tenían CI mayor de 100. En las muestras bipolares apenas cambió.'),
         ('Estado', 'Apoyada como demostración de método: las baterías difieren entre muestras y los controles voluntarios '
                    'tienen la cola baja recortada (E4).', ESTADO['Apoyada'])],
        'Porcentaje con déficit según la definición elegida (P1186)', _fig_doug,
        [dict(title='Por dominio', pill='E · P1186', body=[
            'En las tres muestras deprimidas, la memoria verbal fue el dominio más alterado (17–36 % a 1,5 DE). En el TB '
            'eutímico destacó la velocidad psicomotora (29,0 %, frente al 1,6 % de sus controles).']),
         dict(title='Tratamiento', pill='E · P1186', body=[
            'Responder al tratamiento apenas cambió la prevalencia. Solo en los ingresados, la velocidad psicomotora quedó '
            'alterada en el 18,2 % de los no respondedores y en ninguno de los respondedores.']),
         dict(title='Lectura', pill='I', body=[
            'Las prevalencias de otros estudios y los subgrupos cognitivos están en la p. %d; los tamaños del efecto por '
            'población, en la p. %d.' % (pg_new('kera21'), pg_new('bort15'))])],
        'doug18')


# ================================================================== Keramatian et al. 2021, lo que se sabe
def _fig_kera(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Porcentaje de pacientes eutímicos con déficit, por dominio (umbral 1,64 DE; rango entre estudios)')
    lx, gx0, gx1 = x0 + 214, x0 + 226, x1 - 92
    X = _scale(gx0, gx1, 0, 60)
    rows = [('Función ejecutiva', 5.3, 57.7, NAVY), ('Atención y memoria de trabajo', 9.6, 51.9, NAVY),
            ('Velocidad y tiempo de reacción', 23.3, 44.2, NAVY), ('Memoria verbal', 8.2, 42.1, NAVY),
            ('Memoria visual', 11.5, 32.9, NAVY)]
    top = t0 + 34
    pitch = 24.0
    bot = top + pitch * (len(rows) - 1) + 11
    _grid(it, X, (0, 20, 40, 60), top - 12, bot, fmt=lambda t: '%d %%' % t, bold=0)
    for k, (lab, lo, hi, col) in enumerate(rows):
        _rbar(it, X, top + k * pitch, lo, hi, col, lab, lx=lx, val='%s–%s %%' % (_f(lo, 1), _f(hi, 1)))
    b = bot + 40
    _head(it, x0, b, 'Otras dos medidas de la heterogeneidad (%)')
    top2 = b + 28
    bot2 = top2 + 24 + 11
    _grid(it, X, (0, 20, 40, 60), top2 - 12, bot2, fmt=lambda t: '%d %%' % t, bold=0)
    _rbar(it, X, top2, 14, 50, TEAL, 'Subgrupo intacto (8 estudios)', lx=lx, val='14–50 %')
    _rbar(it, X, top2 + 24, 49.2, 49.2, OCHRE, 'Quejas subjetivas (FAST, 13)', lx=lx, val='49,2 %')
    b3 = bot2 + 40
    _head(it, x0, b3, 'Correlación de la cognición con la función diaria (22 estudios; r)')
    y3 = b3 + 32
    X3s = _scale(gx0, gx1, 0, 0.4)
    it.append(line_top(X3s(0), y3, X3s(0.4), y3, stroke=INK, lw=1.0))
    for t in (0, 0.1, 0.2, 0.3, 0.4):
        it.append(line_top(X3s(t), y3 - 3, X3s(t), y3 + 3, stroke=INK, lw=0.8))
        ctext(it, X3s(t), y3 + 15, _f(t, 1), 'Roboto-Regular', 8.6, GRAY)
    for v, lab, up in ((0.21, 'memoria visual', True), (0.29, 'memoria de trabajo', False), (0.33, 'compuesto', True)):
        dot(it, X3s(v), y3, 5.0, PURPLE)
        s = '%s %s' % (lab, _f(v))
        if up:
            ctext(it, X3s(v), y3 - 10, s, 'Roboto-Medium', 8.8, INK)
        else:
            ctext(it, X3s(v), y3 + 28, s, 'Roboto-Medium', 8.8, INK)
    return y3 + 32


def kera21(n, part):
    _sync()
    return _lamf(
        n, part, 'Lo que se sabe y lo que no de la cognición en el TB (2021)', TAG,
        _rel('H · P1187 (revisión narrativa de 38 revisiones sistemáticas y metaanálisis, MEDLINE hasta octubre de 2021)',
             'doug18', 'cogmeds'),
        'Déficit en todas las fases, heterogéneo y sin perfil propio: no progresa tras el primer episodio y pesa en la función '
        'tanto como en la esquizofrenia.',
        'Síntesis (P1187)',
        [('Magnitud', 'Efectos moderados o grandes en la eutimia, mayores en memoria verbal y función ejecutiva; con datos '
                      'individuales y ajuste, d 0,26–0,63. Los episodios agravan el aprendizaje verbal.'),
         ('Moderadores', 'El trauma infantil, los síntomas depresivos residuales, el curso desfavorable y más episodios maníacos '
                         'empeoran el rendimiento; los antipsicóticos, el aprendizaje verbal.'),
         ('Diagnóstico', 'Frente a la depresión mayor eutímica, solo la memoria verbal fue peor en el TB (g 0,64). La '
                         'esquizofrenia de primer episodio rindió peor que el TB (d 0,33–0,50).'),
         ('Curso', 'Sin deterioro en 17 meses tras el inicio ni en 33 en la edad avanzada; algunos mejoran tras el primer '
                   'episodio maníaco y parte del déficit precede al inicio.'),
         ('Estado', 'Marco: revisión narrativa de revisiones, sin metaanálisis propio ni evaluación de la calidad de las fuentes '
                    '(E6).', ESTADO['Marco'])],
        'Prevalencia del déficit y peso de la cognición en la función (P1187)', _fig_kera,
        [dict(title='Intervenciones', pill='H · P1187', body=[
            'Hay señales procognitivas en ensayos pequeños con remediación cognitiva, eritropoyetina, insulina intranasal, '
            'lurasidona, mifepristona, EMTr y tDCS; de seis ensayos de remediación (345 pacientes), dos fueron negativos.']),
         dict(title='Litio', pill='H · P1187', body=[
            'Un metaanálisis de 2009 halló un efecto negativo menor en aprendizaje y memoria y moderado en velocidad '
            'psicomotora; los respondedores excelentes al litio rinden como los controles.']),
         dict(title='Lectura', pill='I', body=[
            'La prevalencia según cuatro definiciones está en la p. %d; la cognición y el tratamiento, en la p. %d.'
            % (pg_new('doug18'), pg_new('cogmeds'))])],
        'kera21')


for _f2 in (bort15, port15, dick17, bora18, doug18, kera21):
    _f2.nofix = True

PLACE = [('6', 'cogbp', bort15), ('6', 'bort15', port15), ('6', 'port15', dick17), ('6', 'dick17', bora18),
         ('6', 'bora18', doug18), ('6', 'doug18', kera21)]
