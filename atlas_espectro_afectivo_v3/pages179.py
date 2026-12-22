"""Atlas v5.00 · GWAS, dimensiones, ancestría y función de los genes de riesgo (P1246–P1254).

Ocho láminas en el cap. 10. Una tras los genes candidatos (ivle08): los genes circadianos candidatos (P1252, 2006).
Siete tras las variantes raras (palm22): CNV y puntuación poligénica (P1246, 2023), componentes genéticos y síntomas
(P1247, 2022; P1254, 2021), depresión amplia bivariante (P1249, 2020), ancestría y DRD2 (P1248, 2023; P1251, 2021),
CACNA1C del SNP al canal (P1251, P1250), el embudo de la genómica funcional (P1253, 2022; P1251) y los genes del GWAS
en el ratón (P1250, 2022).

Figuras según el dato: matriz de pruebas con puntos de p nominales, gráfico de muestras de CNV con escala de OR,
bosques de β por componente y síntoma, barras de rg con error estándar y embudo de loci, bosque de OR por ancestría
con barras de −log10 p, diagrama de flujo de CACNA1C, embudo de cribado funcional y matriz gen × hallazgo en el ratón.
El estado lo asigna el atlas (I).
"""
from math import log10
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages41 import para
from pages33 import dot, ctext, arrow
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _logx, _n

PG = None
POS = {}
TAGG = 'GENÉTICA · GWAS'
TAGD = 'GENÉTICA · DIMENSIONES'
TAGF = 'GENÉTICA · FUNCIÓN'
TAGC = 'GENÉTICA · CANDIDATOS'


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


# ================================================================== Mansour et al. 2006, genes circadianos
_CIRC = [('ARNTL (BMAL1)', 10, '+', '+', '−', '−'), ('CLOCK', 10, '−', '−', '−', '−'), ('PER1', 6, '−', '−', '−', '−'),
         ('PER2', 2, '−', '−', '−', '−'), ('PER3', 6, '+', '−', '+', '+'), ('CRY1', 4, '−', '−', 'NA', 'NA'),
         ('CRY2', 2, '−', '−', 'NA', 'NA'), ('TIMELESS', 4, '−', '+', '−', '+')]
_PNOM = [('ARNTL rs4757142', 'TB I, casos-controles', 0.0008, PURPLE),
         ('ARNTL rs1982350', 'TB I, casos-controles', 0.005, PURPLE),
         ('ARNTL rs895682', 'TB I, familias', 0.0082, PURPLE),
         ('PER3 rs2859387', 'esquizofrenia, familias', 0.020, TEAL),
         ('TIMELESS rs2291738', 'TB I, familias', 0.0296, PURPLE),
         ('PER3 rs2859387', 'TB I, casos-controles', 0.039, PURPLE),
         ('TIMELESS rs774026', 'esquizofrenia, familias', 0.039, TEAL)]


def _fig_mans(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Asociación nominal (p < 0,05) por gen y por análisis (P1252, tabla 1)')
    cols = ['TB I · casos', 'TB I · familias', 'Esq. · casos', 'Esq. · familias']
    c0 = x0 + 190
    cw = (x1 - c0) / 4.0
    y = t0 + 26
    it.append(text(x0, y, 'Gen (SNP analizados)', 'Roboto-Bold', 8.2, GRAY))
    for k, c in enumerate(cols):
        ctext(it, c0 + cw * (k + 0.5), y, c, 'Roboto-Bold', 8.2, GRAY)
    y += 8
    for g, nsnp, *res in _CIRC:
        y += 19
        it.append(line_top(x0, y + 7, x1, y + 7, stroke=LINE, lw=0.4))
        it.append(text(x0, y + 3, '%s (%d)' % (g, nsnp), 'Roboto-Medium', 8.8, INK))
        for k, r in enumerate(res):
            cx = c0 + cw * (k + 0.5)
            col = PURPLE if k < 2 else TEAL
            if r == '+':
                dot(it, cx, y, 5.4, col)
            elif r == '−':
                dot(it, cx, y, 4.0, WHITE, stroke=LINE, lw=1.2)
            else:
                ctext(it, cx, y + 3, 'no analizado', 'Roboto-Regular', 7.2, GRAY)
    y += 22
    _legend(it, x0, y, [('asociación nominal en TB I', PURPLE, 'dot'),
                        ('en esquizofrenia o esquizoafectivo', TEAL, 'dot'), ('sin asociación', LINE, 'open')],
            size=7.8)
    # p nominales en escala logarítmica
    y += 22
    _sub(it, x0, y, 'Valores de p de siete SNP asociados, sin corrección por comparaciones múltiples')
    g0, g1 = x0 + 250, x1 - 30
    X = lambda p: g0 + (-log10(p) - 1.0) / (3.3 - 1.0) * (g1 - g0)  # noqa: E731
    y += 14
    ytop = y
    for lab, ana, p, col in _PNOM:
        y += 14
        _rtext(it, g0 - 10, y + 3, '%s · %s' % (lab, ana), 'Roboto-Regular', 7.8, INK)
        dot(it, X(p), y, 3.8, col)
        it.append(text(X(p) + 7, y + 3, _f(p, 4).rstrip('0').rstrip(','), 'Roboto-Medium', 7.4, col))
    y += 12
    for p, lab in ((0.1, '0,1'), (0.05, '0,05'), (0.01, '0,01'), (0.001, '0,001')):
        it.append(line_top(X(p), ytop + 4, X(p), y, stroke=GRAY if p == 0.05 else LINE, lw=0.9 if p == 0.05 else 0.5))
        ctext(it, X(p), y + 11, lab, 'Roboto-Regular', 7.6, GRAY)
    return y + 14


def mans06(n, part):
    _sync()
    return _lamf(
        n, part, 'Genes circadianos candidatos: señales nominales (2006)', TAGC,
        _rel('E · P1252 (234 casos de TB I, 138 de Pittsburgh y 96 tríos del NIMH; 180 controles de cordón; 331 '
             'casos de esquizofrenia o esquizoafectivo)', 'ivle08', 'askl06'),
        'Se estudiaron 44 SNP de ocho genes del reloj circadiano: ARNTL, TIMELESS y PER3 dieron asociaciones modestas, '
        'con SNP distintos según el diseño y sin corregir por comparaciones múltiples.',
        'Ocho genes del reloj en el TB I (P1252)',
        [('Hipótesis', 'La recurrencia del TB I y sus cambios de sueño, actividad y ritmos hormonales sugieren un fallo '
                       'del reloj; los eutimizantes modifican los ritmos circadianos.'),
         ('Diseño', 'Se resecuenciaron los ocho genes en mezclas de ADN de 93 casos y 93 controles; se genotiparon 44 '
                    'SNP informativos y se combinaron análisis de familias y de casos y controles.'),
         ('TB I', 'ARNTL se asoció en ambos diseños, con SNP distintos; TIMELESS, en familias, con un haplotipo '
                  'significativo en la prueba global (p = 0,02); PER3, solo frente a controles.'),
         ('Esquizofrenia', 'PER3 y TIMELESS mostraron transmisión desigual en las familias; el haplotipo de TIMELESS '
                           'era el mismo que en el TB I.'),
         ('Estado', 'Parcial (E4): asociaciones exploratorias que los autores llaman provisionales; requieren '
                    'replicación en muestras mayores.', ESTADO['Parcial'])],
        'Matriz de resultados y valores de p (P1252)', _fig_mans,
        [dict(title='Controles', pill='E · P1252', body=[
            'Sangre de cordón de recién nacidos sin cribar: con una prevalencia del 1 %, la pérdida de potencia es '
            'mínima y no aumenta los falsos positivos.']),
         dict(title='Matutinidad', pill='E · P1252', body=[
            'La preferencia matutina o vespertina es heredable (44 % en gemelos) y los pacientes jóvenes con TB I y '
            'ciclos rápidos puntuaban más bajo.']),
         dict(title='Lectura', pill='I', body=[
            'Los genes candidatos previos al GWAS, en la p. %d; la curva de loci del GWAS, en la p. %d.'
            % (pg_new('ivle08'), pg_new('kong24'))])],
        'mans06')


# ================================================================== Hara et al. 2023, CNV y puntuación poligénica
_CNV = [('Priebe 2013', 882, 872, True, 'Más microduplicaciones en el inicio precoz'),
        ('Noor 2014', 936, 940, False, 'Sin exceso de carga de CNV'),
        ('Green 2016', 2591, 8842, False, 'Sin exceso; tendencia en la duplicación 16p11.2'),
        ('Charney 2019', 6353, 8656, False, 'Exceso solo en el esquizoafectivo'),
        ('Calle Sánchez 2022', 1272, 30000, False, 'Sin exceso; deleción 1q21.1 según el sexo')]


def _fig_hara(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Estudios de variantes en el número de copias (CNV) en el TB (P1246, tabla 1)')
    g0, g1 = x0 + 118, x0 + 318
    X = _logx(g0, g1, 500, 40000)
    y = t0 + 26
    ytop = y
    for lab, ca, co, pos, res in _CNV:
        y += 26
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.4, INK)
        it.append(line_top(X(ca), y, X(co), y, stroke=_mix(NAVY, 0.4), lw=2.0))
        _mark(it, X(co), y, NAVY, False, 4.2)
        _mark(it, X(ca), y, PURPLE if pos else NAVY, True, 4.8)
        it.append(text(g1 + 18, y + 3, res, 'Roboto-Regular' if not pos else 'Roboto-Medium', 8.2,
                       PURPLE if pos else INK))
    yend = y + 12
    for v, s in ((500, '500'), (2000, '2.000'), (10000, '10.000'), (40000, '40.000')):
        it.append(line_top(X(v), ytop + 10, X(v), yend, stroke=LINE, lw=0.5))
        ctext(it, X(v), yend + 11, s, 'Roboto-Regular', 7.6, GRAY)
    _legend(it, x0, yend + 30, [('casos', NAVY, 'dot'), ('controles', NAVY, 'open'),
                                ('hallazgo positivo en un subgrupo', PURPLE, 'dot')], size=7.8)
    # efecto de una variante frente a la puntuación
    y = yend + 56
    _sub(it, x0, y, 'Una variante común frente a toda la puntuación poligénica (OR, escala logarítmica)')
    g0, g1 = x0 + 250, x1 - 70
    L = _logx(g0, g1, 1, 60)
    y += 26
    rows = [('SNP de mayor efecto (GWAS de 2021)', None, None, 1.15, TEAL),
            ('Decil superior frente al inferior de la puntuación', 1.7, 49.3, 9.3, PURPLE)]
    ya = y
    for lab, lo, hi, v, col in rows:
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        if lo:
            _whisk(it, L, y, lo, hi, col)
        _mark(it, L(v), y, col, True, 5.0)
        it.append(text(L(v) + 8, y - 6, _f(v, 2 if v < 2 else 1), 'Roboto-Medium', 8.0, col))
        y += 22
    for v in (1, 2, 5, 10, 20, 50):
        it.append(line_top(L(v), ya - 10, L(v), y - 10, stroke=GRAY if v == 1 else LINE, lw=0.8 if v == 1 else 0.5))
        ctext(it, L(v), y + 1, str(v), 'Roboto-Regular', 7.6, GRAY)
    y += 14
    bw = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + bw, y + 54, ['Depresión que acaba en TB', '19,6 % en 17,5 años de seguimiento medio',
                                      '(7,5 % a TB I y 12,2 % a TB II)'], fill=INFOFILL, stroke=NAVY, size=8.2)
    _box(it, x0 + bw + 16, y, x1, y + 54, ['Heredabilidad por SNP: ≈ 20 %', 'frente al 65–80 % de los estudios',
                                            'epidemiológicos (GWAS de 2021)'], fill=NOTEFILL, stroke=PURPLE, size=8.2)
    return y + 56


def hara23(n, part):
    _sync()
    return _lamf(
        n, part, 'CNV y puntuación poligénica: lo que añaden (2023)', TAGG,
        _rel('E · P1246 (revisión de 2023 sobre GWAS, exomas y CNV del TB)', 'palm22', 'rich22'),
        'Ninguna variante común supera una OR de 1,15, pero la suma de todas separa a los extremos de la población; las '
        'CNV no aumentan en el TB en conjunto y solo destacan en subgrupos.',
        'Revisión de Hara, Owada y Takata (P1246)',
        [('GWAS', 'El GWAS de 2021 (41.917 casos) halló 64 loci; la OR máxima fue de 1,15 y los SNP comunes explican '
                  'alrededor del 20 % de la varianza del fenotipo.'),
         ('Puntuación', 'En ese GWAS, el decil superior de la puntuación poligénica tuvo 9,3 veces más probabilidad de '
                        'ser caso que el inferior, con un intervalo muy amplio (1,7–49,3).'),
         ('CNV', 'Cinco estudios con 882 a 6.353 casos no hallaron un exceso global de CNV; los positivos fueron '
                 'subgrupos: inicio precoz, esquizoafectivo o una deleción según el sexo.'),
         ('Caso-caso', 'Un GWAS que comparó directamente TB y esquizofrenia halló dos loci significativos; sus genes se '
                       'agrupaban en la respuesta al ion potasio.'),
         ('Clínica', 'En la esquizofrenia, la puntuación no mejoró los modelos de predicción; en el TB se estudia su '
                     'uso para distinguirlo de la depresión mayor.'),
         ('Estado', 'Parcial (E6): revisión narrativa; la puntuación aún no tiene uso clínico validado.',
          ESTADO['Parcial'])],
        'CNV, efecto de las variantes y puntuación (P1246)', _fig_hara,
        [dict(title='Prevención', pill='E · P1246', body=[
            'La gripe perinatal, el tabaco materno en el embarazo y el trauma infantil aumentan el riesgo; los autores '
            'los señalan como objetivos de intervención.']),
         dict(title='Exomas', pill='E · P1246', body=[
            'En la esquizofrenia, diez genes alcanzaron la significación con 24.248 casos; en el TB, solo AKAP11 al '
            'combinar ambos trastornos.']),
         dict(title='Lectura', pill='I', body=[
            'La brecha de la heredabilidad, en la p. %d; las variantes raras, en la p. %d.'
            % (pg_new('gord20'), pg_new('palm22'))])],
        'hara23')


# ================================================================== Richards et al. 2022 y Ren et al. 2021, SEM genómico
_MD = [('Compartido · manía', 0.29, 0.23, 0.34, NAVY), ('Diferencial del TB · manía', 0.14, 0.09, 0.20, PURPLE),
       ('Diferencial de la esquizofrenia · manía', 0.08, 0.03, 0.14, TEAL),
       ('Diferencial del TB · depresión', -0.11, -0.17, -0.06, PURPLE),
       ('Diferencial de la depresión mayor · depresión', 0.07, 0.01, 0.12, OCHRE)]
_PS = [('Compartido · psicosis', 0.05, 0.04, 0.07, NAVY), ('Diferencial de la esquizofrenia · psicosis', 0.03, 0.01,
                                                             0.04, TEAL),
       ('Diferencial del TB · psicosis', 0.02, 0.01, 0.03, PURPLE),
       ('Diferencial de la esquizofrenia · incongruencia', 0.03, 0.01, 0.05, TEAL)]


def _forest(it, x0, x1, y, rows, lo, hi, ticks, g0off=250):
    g0, g1 = x0 + g0off, x1 - 50
    X = _scale(g0, g1, lo, hi)
    ytop = y
    for lab, b, a, c, col in rows:
        y += 19
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        _whisk(it, X, y, a, c, col)
        _mark(it, X(b), y, col, True, 4.6)
        it.append(text(X(c) + 7, y + 3, _f(b, 2), 'Roboto-Medium', 7.8, col))
    y += 12
    for v in ticks:
        it.append(line_top(X(v), ytop + 8, X(v), y, stroke=GRAY if v == 0 else LINE, lw=0.9 if v == 0 else 0.5))
        ctext(it, X(v), y + 10, _f(v, 2), 'Roboto-Regular', 7.4, GRAY)
    return y + 12


def _fig_rich(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'β de cada puntuación por componente genético (IC 95 %; 4.429 pacientes con TB)')
    y = t0 + 20
    _sub(it, x0, y, 'Manía y depresión (subescalas de la BADDS)')
    y = _forest(it, x0, x1, y, _MD, -0.2, 0.4, (-0.2, 0.0, 0.2, 0.4))
    y += 10
    _sub(it, x0, y, 'Psicosis e incongruencia afectiva (regresión ordinal: otra escala de β)')
    y = _forest(it, x0, x1, y, _PS, 0.0, 0.08, (0.0, 0.04, 0.08))
    y += 12
    _sub(it, x0, y, 'Factor común de esquizofrenia, TB y depresión mayor: cargas (P1254)')
    B = _scale(x0 + 250, x1 - 150, 0, 0.5)
    for lab, v, col in (('Esquizofrenia', 0.42, TEAL), ('Trastorno bipolar', 0.35, PURPLE),
                        ('Depresión mayor', 0.09, OCHRE)):
        y += 17
        _rtext(it, x0 + 240, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        it.append(rect_top(B(0), y - 5, B(v), y + 5, 1, fill=col, stroke=col, lw=0.4))
        it.append(text(B(v) + 5, y + 3, _f(v, 2), 'Roboto-Medium', 7.8, col))
    it.append(text(x1 - 140, y - 24, 'rs7746199 · ZNF391', 'Roboto-Bold', 8.0, NAVY))
    it.append(text(x1 - 140, y - 13, 'región MHC ampliada', 'Roboto-Regular', 7.8, INK))
    it.append(text(x1 - 140, y - 2, 'p = 4,9 × 10⁻⁸', 'Roboto-Regular', 7.8, INK))
    return y + 8


def rich22(n, part):
    _sync()
    return _lamf(
        n, part, 'Componentes genéticos y síntomas del TB (2021–2022)', TAGD,
        _rel('E · P1247 (4.429 pacientes del Bipolar Disorder Research Network, Reino Unido); P1254 (501 pacientes '
             'y 250 controles chinos)', 'hara23', 'aman20'),
        'La carga compartida con la esquizofrenia y la depresión mayor y la propia del TB se asocian a la manía; la '
        'propia de la esquizofrenia, a la psicosis; la de la depresión mayor, a la depresión.',
        'SEM genómico (P1247, P1254)',
        [('Método', 'Se descompuso el GWAS de esquizofrenia, TB y depresión mayor en un componente compartido y tres '
                    'diferenciales; con cada uno se construyó una puntuación poligénica.'),
         ('Manía', 'El componente diferencial del TB se asoció a la manía con independencia de la psicosis '
                   '(β = 0,14), y no a la psicosis con independencia de la manía.'),
         ('Psicosis', 'El diferencial de la esquizofrenia se asoció a la psicosis con independencia de la manía; la '
                      'incongruencia afectiva, solo a este componente (β = 0,03).'),
         ('Depresión', 'La puntuación diferencial del TB predijo menos depresión (β = −0,11) y la de la depresión '
                       'mayor, más (β = 0,07).'),
         ('Factor común', 'En 2021, el factor común cargó 0,42 en esquizofrenia, 0,35 en TB y 0,09 en depresión '
                          'mayor; su señal en la región MHC apuntó a ZNF391.'),
         ('Estado', 'Apoyada (E4) para los componentes; Propuesta (E4) para los biotipos de ZNF391, con umbral '
                    'nominal y sin replicar.', ESTADO['Apoyada'])],
        'Componentes de la carga y síntomas (P1247, P1254)', _fig_rich,
        [dict(title='Heterogeneidad', pill='E · P1247', body=[
            'La forma clínica de cada TB refleja la cantidad de carga propia y la que procede de los alelos de otros '
            'trastornos.']),
         dict(title='Biotipos', pill='E · P1254', body=[
            'Tres biotipos según la expresión prevista de ZNF391 en ocho regiones difirieron en memoria de trabajo y '
            'en el volumen orbitofrontal derecho, no en el diagnóstico.']),
         dict(title='Lectura', pill='I', body=[
            'El GWAS de manía irritable frente a eufórica, en la p. %d; TB y esquizofrenia, en la p. %d.'
            % (pg_new('gwasirr'), pg_new('pgc18'))])],
        'rich22')


# ================================================================== Amare et al. 2020, depresión amplia bivariante
_RGA = [('Depresión mayor autodeclarada', 0.79, 0.07, OCHRE), ('Trastorno bipolar', 0.53, 0.09, PURPLE),
        ('Esquizofrenia', 0.57, 0.05, TEAL), ('Depresión mayor recurrente', 0.24, 0.08, OCHRE)]
_LOCI = [('con depresión autodeclarada', ['MUC21'], OCHRE),
         ('con esquizofrenia', ['ZNF804A', 'MIR3143', 'PSORS1C2', 'STK19', 'SPATA31D1', 'RTN1', 'TCF4'], TEAL)]


def _fig_amar(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Correlación genética de la depresión amplia con cuatro fenotipos (rg ± EE)')
    g0, g1 = x0 + 200, x1 - 60
    X = _scale(g0, g1, 0, 1)
    y = t0 + 24
    ytop = y
    for lab, rg, se, col in _RGA:
        y += 30
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.6, INK)
        it.append(rect_top(X(0), y - 8, X(rg), y + 8, 1, fill=_mix(col, 0.55), stroke=col, lw=0.6))
        _whisk(it, X, y, rg - se, rg + se, col, lw=1.2)
        it.append(text(X(rg + se) + 6, y + 3, '%s ± %s' % (_f(rg, 2), _f(se, 2)), 'Roboto-Medium', 8.0, col))
    y += 14
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        it.append(line_top(X(v), ytop + 10, X(v), y, stroke=LINE, lw=0.5))
        ctext(it, X(v), y + 10, _f(v, 2), 'Roboto-Regular', 7.4, GRAY)
    # embudo de loci
    y += 34
    _sub(it, x0, y, 'Loci de los cuatro análisis bivariantes')
    y += 12
    steps = [(20, 'significativos en el genoma'), (13, 'replicados en UK Biobank'), (8, 'nuevos para la depresión')]
    bx = x0
    for k, (v, lab) in enumerate(steps):
        w = 60 + v * 4
        it.append(rect_top(bx, y, bx + w, y + 30, 4, fill=_mix(NAVY, 0.25 + 0.25 * k), stroke=NAVY, lw=0.8))
        ctext(it, bx + w / 2, y + 20, str(v), 'Roboto-Bold', 13, NAVY if k < 2 else WHITE)
        ctext(it, bx + w / 2, y + 44, lab, 'Roboto-Regular', 7.6, INK)
        if k < 2:
            arrow(it, bx + w + 6, y + 15, bx + w + 34, y + 15, color=GRAY, lw=1.2, head=5)
        bx += w + 40
    y += 74
    for lab, genes, col in _LOCI:
        it.append(text(x0, y, 'Nuevos ' + lab + ':', 'Roboto-Medium', 8.2, col))
        cx = x0 + sw('Nuevos ' + lab + ':', 'Roboto-Medium', 8.2) + 10
        for g in genes:
            wg = sw(g, 'Roboto-Medium', 8.0) + 12
            it.append(rect_top(cx, y - 10, cx + wg, y + 4, 3, fill=_mix(col, 0.2), stroke=col, lw=0.7))
            ctext(it, cx + wg / 2, y, g, 'Roboto-Medium', 8.0, INK)
            cx += wg + 5
        y += 26
    it.append(text(x0, y, 'Con TB: RPRD2, ITIH3 y CACNA1C; se replicó ITIH3.', 'Roboto-Medium', 8.2, PURPLE))
    return y + 6


# v5.19: heredabilidad según la definición de caso (Cai et al. 2020)
_CAI = [('Consultó a su médico', 'laxa', 113262, 14, 0.81, OCHRE), ('Consultó a un psiquiatra', 'laxa', 36286, 13, 1.18, OCHRE),
        ('Diagnóstico autodeclarado', 'laxa', 19805, 11, 0.85, OCHRE),
        ('Depresión mayor, criterios DSM-5', 'estricta', 16301, 26, 2.15, NAVY),
        ('Depresión mayor recurrente', 'estricta', 10302, 32, 2.56, NAVY)]


def _panel_cai(it):
    x0, x1, t0, t1 = 50, 1141, 666, 788
    it.append(rect_top(x0, t0, x1, t1, 8, fill=WHITE, stroke=LINE, lw=0.8))
    it.append(rect_top(x0, t0, x0 + 5, t1, 2, fill=OCHRE, stroke=None, lw=0))
    it.append(text(x0 + 18, t0 + 20, 'Cuánto cambia la genética según quién cuenta como caso (P1414, 2020)', 'Roboto-Bold', 11.5, NAVY))
    y = para(it, x0 + 18, t0 + 38,
             'Cinco definiciones de depresión en UK Biobank. Con una o pocas preguntas, la heredabilidad por SNP cae a la '
             'mitad, y no porque entren casos más leves: en las simulaciones la explica mejor la mezcla con personas sin '
             'depresión mayor o con otros trastornos. La definición laxa y la estricta se correlacionan en 0,81 ± 0,03, no en '
             '1. Un GWAS de depresión amplia gana muestra a costa de especificidad, y sus loci no son por fuerza propios de '
             'la depresión mayor (I).', 470, size=9.2, lead=12.6, color=GRAY)
    g0, g1 = 850, 1070
    X = _scale(g0, g1, 0, 40)
    it.append(text(585, t0 + 19, 'Definición de caso', 'Roboto-Bold', 8.4, GRAY))
    _rtext(it, 830, t0 + 19, 'casos', 'Roboto-Bold', 8.4, GRAY)
    it.append(text(g0, t0 + 19, 'heredabilidad por SNP (% ± EE)', 'Roboto-Bold', 8.4, GRAY))
    for v in (0, 10, 20, 30, 40):
        it.append(line_top(X(v), t0 + 25, X(v), t0 + 107, stroke=LINE, lw=0.5))
        ctext(it, X(v), t0 + 117, str(v), 'Roboto-Regular', 7.4, GRAY)
    y = t0 + 35
    for lab, _k, nn, h, se, col in _CAI:
        it.append(text(585, y + 3, lab, 'Roboto-Medium', 8.6, col))
        _rtext(it, 830, y + 3, '{:,}'.format(nn).replace(',', '.'), 'Roboto-Regular', 8.4, INK)
        _whisk(it, X, y, h - se, h + se, col, lw=1.2)
        dot(it, X(h), y, 4.0, col)
        it.append(text(X(h + se) + 7, y + 3, str(h), 'Roboto-Bold', 8.6, col))
        y += 16
    return it


def aman20(n, part):
    return _panel_cai(_aman20(n, part))


def _aman20(n, part):
    _sync()
    return _lamf(
        n, part, 'Depresión amplia: correlaciones y loci compartidos (2020)', TAGD,
        _rel('E · P1249 (metaanálisis de GWAS de depresión amplia combinado con los de depresión mayor, TB y '
             'esquizofrenia; replicación en UK Biobank), P1414 (cinco definiciones de caso, 2020)', 'rich22', 'zhan23'),
        'La depresión en sentido amplio se correlaciona en el genoma con el TB (0,53) y la esquizofrenia (0,57); cuanto '
        'más laxa es su definición, menos específica es la señal.',
        'GWAS bivariantes de la depresión amplia (P1249)',
        [('Diseño', 'Cuatro GWAS bivariantes combinaron el metaanálisis de depresión amplia con los de depresión '
                    'mayor autodeclarada, depresión mayor recurrente, TB y esquizofrenia.'),
         ('Correlación', 'Su correlación genética con el TB (0,53) se acerca a la de la esquizofrenia (0,57) y '
                         'duplica la de la depresión mayor recurrente (0,24).'),
         ('Loci', 'De 20 loci significativos en los cuatro análisis, 13 se replicaron; ocho eran nuevos para la '
                  'depresión, siete de ellos en el análisis con esquizofrenia.'),
         ('Control', 'Los análisis con fenotipos negativos dieron alrededor de un locus falso por análisis; el método '
                     'gana potencia sin multiplicar los falsos positivos.'),
         ('Estado', 'Apoyada (E4): 13 de 20 loci replicados en una muestra independiente; la función de los genes '
                    'no se estudió de forma experimental.', ESTADO['Apoyada'])],
        'Correlación genética y loci nuevos (P1249)', _fig_amar,
        [dict(title='ITIH3', pill='E · P1249', body=[
            'De los tres loci del análisis con TB (RPRD2, ITIH3 y CACNA1C), solo el de ITIH3 se replicó en UK '
            'Biobank.']),
         dict(title='Transdiagnóstico', pill='E · P1249', body=[
            'Los autores proponen el análisis conjunto entre trastornos como la vía más rápida para encontrar genes de '
            'la depresión.']),
         dict(title='Lectura', pill='I', body=[
            'La correlación genética entre trastornos, en la p. %d; la depresión bipolar frente a la unipolar, en '
            'la p. %d.' % (pg_new('ocon21'), pg_new('almeida13'))])],
        'aman20')


# ================================================================== Zhang et al. 2023 y Zhang et al. 2021, ancestría
_DRD2 = [('Han, descubrimiento', 1.267, '3,98 × 10⁻⁷'), ('Europa, PGC2', 1.032, '0,020'),
         ('Europa, PGC3', 1.045, '3,53 × 10⁻⁶'), ('Metaanálisis transancestral', 1.052, '2,86 × 10⁻⁸')]
_TMEM = [('Han, descubrimiento', 0.650, '2,49 × 10⁻⁸'), ('Europa, PGC2', 1.016, '0,23'),
         ('Europa, PGC3', 1.006, '0,51')]
_ASIA = [('10q26.13 · rs78089757', 8.28, 0.82), ('11q12.2 (FADS1–2) · rs28456', 8.19, 4.63)]


def _fig_zh23(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR por población (escala logarítmica) y valor de p de cada estudio')
    g0, g1 = x0 + 190, x1 - 120
    X = _logx(g0, g1, 0.6, 1.4)
    y = t0 + 18
    ytop = y
    for title, rows, col in (('DRD2 · rs4245147', _DRD2, PURPLE), ('TMEM108 · rs9863544', _TMEM, TEAL)):
        y += 18
        it.append(text(x0, y, title, 'Roboto-Bold', 8.6, col))
        for lab, orv, p in rows:
            y += 16
            _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.2, INK)
            _mark(it, X(orv), y, col, True, 4.6)
            it.append(text(g1 + 14, y + 3, '%s · p %s' % (_f(orv, 3), p), 'Roboto-Regular', 7.6, col))
    y += 12
    for v in (0.6, 0.8, 1.0, 1.2, 1.4):
        it.append(line_top(X(v), ytop + 8, X(v), y, stroke=GRAY if v == 1.0 else LINE, lw=0.9 if v == 1.0 else 0.5))
        ctext(it, X(v), y + 10, _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    # loci de Asia oriental
    y += 32
    _sub(it, x0, y, 'Loci de Asia oriental: −log10 p en Asia oriental y en Europa (P1251)')
    B = _scale(x0 + 190, x1 - 90, 0, 9)
    yb0 = y + 6
    for lab, ea, eu in _ASIA:
        y += 20
        _rtext(it, x0 + 180, y + 6, lab, 'Roboto-Regular', 8.2, INK)
        it.append(rect_top(B(0), y - 2, B(ea), y + 6, 1, fill=PURPLE, stroke=PURPLE, lw=0.4))
        it.append(rect_top(B(0), y + 8, B(eu), y + 16, 1, fill=_mix(NAVY, 0.5), stroke=NAVY, lw=0.4))
        it.append(text(B(ea) + 5, y + 6, _f(ea, 1), 'Roboto-Medium', 7.6, PURPLE))
        it.append(text(B(eu) + 5, y + 16, _f(eu, 1), 'Roboto-Medium', 7.6, NAVY))
        y += 6
    y += 14
    gw = -log10(5e-8)
    it.append(line_top(B(gw), yb0 + 8, B(gw), y, stroke=RED, lw=1.0))
    it.append(text(B(gw) + 4, yb0 + 4, 'p = 5 × 10⁻⁸', 'Roboto-Regular', 7.4, RED))
    _legend(it, x0, y + 14, [('Asia oriental', PURPLE, 'sq'), ('Europa', _mix(NAVY, 0.5), 'sq')], size=7.8)
    return y + 18


def zhan23(n, part):
    _sync()
    return _lamf(
        n, part, 'Ancestría: DRD2 y los loci de Asia oriental (2021–2023)', TAGG,
        _rel('E · P1248 (GWAS en población han con replicación en PGC2 y PGC3); P1251 (revisión de 2021 con los GWAS '
             'japoneses)', 'aman20', 'zhan21'),
        'Un SNP de DRD2 hallado en población han se replicó en Europa con un efecto menor y alcanzó la significación '
        'en el metaanálisis; otros loci de Asia oriental no aparecen en Europa.',
        'DRD2 y ancestría (P1248, P1251)',
        [('DRD2', 'rs4245147 se asoció al TB en la muestra han (OR 1,27), en PGC2 y en PGC3 (OR 1,03–1,05); el '
                  'metaanálisis de todas las ancestrías alcanzó p = 2,86 × 10⁻⁸.'),
         ('TMEM108', 'rs9863544 fue significativo en la muestra han (OR 0,65) y no se replicó en Europa: un hallazgo '
                     'de descubrimiento sin confirmar.'),
         ('Función', 'El SNP de riesgo regula DRD2 solo en neuronas dopaminérgicas maduras del mesencéfalo (n = 175); '
                     'otro SNP del bloque, rs4936272, actúa como regulador en ensayos de luciferasa.'),
         ('Rasgos', 'rs4245147 también se asoció al neuroticismo (p = 7,9 × 10⁻¹⁴) y a los cambios de humor '
                    '(p = 5,9 × 10⁻⁹).'),
         ('Asia', 'El locus 10q26.13 es significativo en Asia oriental y no en Europa; en 11q12.2 la señal europea '
                  'depende de otro SNP en desequilibrio de ligamiento moderado.'),
         ('Estado', 'Parcial (E4): una carta con replicación transancestral; los efectos en Europa son pequeños.',
          ESTADO['Parcial'])],
        'Efecto por población y loci de Asia (P1248, P1251)', _fig_zh23,
        [dict(title='Dopamina', pill='E · P1248', body=[
            'Los autores presentan la señal de DRD2 como apoyo genético a la hipótesis dopaminérgica del TB, '
            'formulada antes desde la farmacología.']),
         dict(title='Muestras', pill='E · P1251', body=[
            'El locus 10q26.13 se halló en 2.964 casos japoneses y se confirmó en 4.110 de Asia oriental; en 15.094 '
            'casos europeos, p = 0,15.']),
         dict(title='Lectura', pill='I', body=[
            'La hipótesis dopaminérgica, en la p. %d; la puntuación poligénica fuera de Europa, en la p. %d.'
            % (pg_new('dopamine'), pg_new('kong24'))])],
        'zhan23')


# ================================================================== Zhang et al. 2021 y Li et al. 2022, CACNA1C
def _fig_cacn(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Del alelo de riesgo a la conducta: un camino con dos sentidos (P1251, P1250)')
    xm = (x0 + x1) / 2.0
    y = t0 + 16
    _box(it, xm - 170, y, xm + 170, y + 44, ['rs1006737, alelo A (intrón 3 de CACNA1C)',
                                              'GWAS de 2008, replicado en varios GWAS posteriores'],
         fill=INFOFILL, stroke=NAVY, size=8.6)
    arrow(it, xm, y + 46, xm, y + 64, color=GRAY, lw=1.3, head=6)
    y += 66
    _box(it, xm - 220, y, xm + 220, y + 44, ['Potenciador con huella de DNasa (rs4765905, r² = 0,979)',
                                              'contacta con el promotor de CACNA1C en la corteza prefrontal y en neuronas'],
         fill=WHITE, stroke=NAVY, size=8.6)
    arrow(it, xm - 80, y + 46, x0 + 140, y + 70, color=GRAY, lw=1.3, head=6)
    arrow(it, xm + 80, y + 46, x1 - 140, y + 70, color=GRAY, lw=1.3, head=6)
    y += 72
    bw = (x1 - x0 - 20) / 2.0
    _box(it, x0, y, x0 + bw, y + 58, ['Cerebro post mortem', 'menos ARNm de CACNA1C en cerebelo,',
                                      'corteza prefrontal y giro temporal superior'],
         fill=_mix(TEAL, 0.15), stroke=TEAL, size=8.4)
    _box(it, x0 + bw + 20, y, x1, y + 58, ['Neuronas inducidas de 24 personas', 'más ARNm y más corriente de calcio',
                                            'de tipo L en los homocigotos AA'],
         fill=_mix(PURPLE, 0.15), stroke=PURPLE, size=8.4)
    ctext(it, xm, y + 33, '≠', 'Roboto-Bold', 16, RED)
    arrow(it, xm, y + 60, xm, y + 78, color=GRAY, lw=1.3, head=6)
    y += 80
    rows = [('Deleción en neuronas glutamatérgicas del prosencéfalo', 'hiperactividad, conducta ansiolítica, menos '
             'sociabilidad, más vulnerabilidad al estrés'),
            ('Haploinsuficiencia (heterocigotos)', 'menos exploración, menor respuesta a la anfetamina, conducta de '
             'tipo antidepresivo'),
            ('Deleción en el prosencéfalo, adulto', 'déficits sociales y de aprendizaje y memoria')]
    it.append(text(x0, y + 2, 'Ratones modificados en Cacna1c (P1250, tabla 3)', 'Roboto-Bold', 9.0, NAVY))
    for a, b in rows:
        y += 17
        it.append(text(x0 + 8, y + 3, a + ':', 'Roboto-Medium', 8.0, INK))
        it.append(text(x0 + 16 + sw(a + ':', 'Roboto-Medium', 8.0), y + 3, b, 'Roboto-Regular', 8.0, INK))
    y += 22
    it.append(text(x0, y, 'Dianas en DrugBank: topiramato y fenitoína actúan sobre CACNA1C (P1250).',
                   'Roboto-Medium', 8.2, PURPLE))
    return y + 6


def zhan21(n, part):
    _sync()
    return _lamf(
        n, part, 'CACNA1C: de un SNP intrónico al canal de calcio', TAGF,
        _rel('E · P1251 (revisión de 2021 de genómica traslacional) y P1250 (revisión de 2022 de modelos animales)',
             'zhan23', 'chen22'),
        'El alelo de riesgo de CACNA1C actúa sobre un potenciador que regula el gen; el sentido del efecto cambia según '
        'el tejido, y los ratones sin el gen muestran conductas de tipo maníaco y depresivo.',
        'Genómica traslacional de CACNA1C (P1251, P1250)',
        [('Gen', 'CACNA1C codifica la subunidad α1 del canal de calcio de tipo L Cav1.2; tiene más de 50 exones y '
                 'muchas isoformas.'),
         ('Regulación', 'El SNP de riesgo y otro en casi completo desequilibrio de ligamiento están en un potenciador '
                        'que contacta físicamente con el promotor (captura de conformación de cromatina).'),
         ('Sentido', 'En el cerebro post mortem el alelo A reduce la expresión; en neuronas inducidas la aumenta, con '
                     'más corriente de calcio. El efecto dependería del tipo celular.'),
         ('Ratón', 'La pérdida del gen produce hiperactividad, conducta ansiolítica o de tipo antidepresivo según el '
                   'modelo, y menos sociabilidad y memoria.'),
         ('Estado', 'Parcial (E7): mecanismo regulador replicado; la dirección del efecto en el cerebro humano vivo '
                    'no está resuelta.', ESTADO['Parcial'])],
        'Camino del alelo de riesgo (P1251, P1250)', _fig_cacn,
        [dict(title='Neuroimagen', pill='E · P1250', body=[
            'El alelo de riesgo se asoció a cambios de la amígdala y de la conectividad frontolímbica ante caras y '
            'recompensas.']),
         dict(title='Fármacos', pill='E · P1250', body=[
            'Como lamotrigina, carbamazepina y valproato nacieron como antiepilépticos, los autores proponen estudiar '
            'si otros fármacos sobre canales iónicos estabilizan el ánimo.']),
         dict(title='Lectura', pill='I', body=[
            'Genes candidatos previos al GWAS, en la p. %d; el embudo de la genómica funcional, en la p. %d.'
            % (pg_new('ivle08'), pg_new('chen22'))])],
        'zhan21')


# ================================================================== Chen et al. 2022, genómica funcional
_FUN = [(30, 'loci significativos en el GWAS de 2019', NAVY), (2775, 'SNP en desequilibrio de ligamiento (r² > 0,6)',
                                                                  NAVY),
        (16, 'SNP que alteran la unión de 7 factores de transcripción (9 loci)', PURPLE),
        (11, 'con efecto regulador en las tres líneas celulares (16 en al menos una)', PURPLE),
        (1, 'gen diana estudiado en neuronas: PACS1', RED)]


def _fig_chen(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cribado funcional de las variantes de riesgo (P1253)')
    xm = x0 + 160
    y = t0 + 14
    for k, (v, lab, col) in enumerate(_FUN):
        w = 40 + 270 * (log10(v + 1) / log10(2776))
        it.append(rect_top(xm - w / 2, y, xm + w / 2, y + 28, 3, fill=_mix(col, 0.25 + 0.12 * k), stroke=col,
                           lw=0.8))
        ctext(it, xm, y + 19, _n(v), 'Roboto-Bold', 12, INK)
        it.append(text(xm + 165, y + 18, lab, 'Roboto-Regular', 8.2, INK))
        y += 36
    y += 6
    _sub(it, x0, y, 'Factores de transcripción afectados entre los 16 SNP funcionales')
    B = _scale(x0 + 120, x1 - 120, 0, 16)
    for lab, v in (('CTCF', 7), ('REST', 5)):
        y += 18
        _rtext(it, x0 + 110, y + 3, lab, 'Roboto-Medium', 8.4, INK)
        it.append(rect_top(B(0), y - 5, B(v), y + 5, 1, fill=PURPLE, stroke=PURPLE, lw=0.4))
        it.append(text(B(v) + 5, y + 3, '%d de 16' % v, 'Roboto-Medium', 7.8, PURPLE))
    y += 16
    it.append(text(x0 + 120, y + 3, 'Tres SNP alteran dos o más factores (CTCF con TAF1, REST o SMC3).',
                   'Roboto-Regular', 7.8, GRAY))
    y += 16
    bw = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + bw, y + 62, ['PACS1 (rs10896081, rs3862386)', 'su sobreexpresión redujo la densidad',
                                      'de espinas dendríticas en neuronas', 'corticales de ratón'],
         fill=NOTEFILL, stroke=RED, size=8.0)
    _box(it, x0 + bw + 16, y, x1, y + 62, ['Transcriptoma de la corteza (P1251)', '1.119 genes difieren entre 222 TB',
                                            'y 936 controles, pero ninguno se', 'asocia a la puntuación poligénica'],
         fill=INFOFILL, stroke=NAVY, size=8.0)
    return y + 64


def chen22(n, part):
    _sync()
    return _lamf(
        n, part, 'Del locus a la variante funcional: un embudo (2022)', TAGF,
        _rel('E · P1253 (30 loci del GWAS de 2019, ChIP-seq de cerebro y ensayos celulares); P1251 (transcriptoma de '
             'la corteza)', 'zhan21', 'li22'),
        'De 2.775 SNP de 30 loci, 16 alteraban la unión de factores de transcripción; todos regulaban la expresión en '
        'células y uno de sus genes diana modificó las espinas dendríticas.',
        'Genómica funcional de los loci del TB (P1253)',
        [('Problema', 'Cada locus del GWAS contiene decenas de SNP en desequilibrio de ligamiento; el que señala el '
                      'estudio no tiene por qué ser el causal.'),
         ('Cribado', 'Se cruzaron los SNP con los motivos y los picos de ChIP-seq de factores de transcripción en '
                     'cerebro o líneas neuronales: 16 SNP de 9 loci alteraban la unión.'),
         ('Validación', 'Ensayos de luciferasa en tres líneas celulares, expresión alélica específica, silenciamiento '
                        'de factores y edición con CRISPR/Cas9 confirmaron el efecto regulador.'),
         ('Genes diana', 'El análisis de eQTL en cerebro identificó los genes regulados; algunos estaban alterados en '
                         'pacientes con TB frente a controles.'),
         ('Estado', 'Propuesta (E7): estudios celulares y en ratón; no se ha comprobado en pacientes que los SNP '
                    'actúen por esta vía.', ESTADO['Propuesta'])],
        'Embudo de variantes y factores afectados (P1253, P1251)', _fig_chen,
        [dict(title='CTCF y REST', pill='E · P1253', body=[
            'CTCF organiza la arquitectura tridimensional de la cromatina; REST reprime genes neuronales fuera de las '
            'neuronas.']),
         dict(title='Paradoja', pill='E · P1251', body=[
            'El TWAS priorizó 17 genes en 14 loci, pero ninguno se expresaba de forma distinta en la corteza de los '
            'pacientes.']),
         dict(title='Lectura', pill='I', body=[
            'El camino de CACNA1C, en la p. %d; los genes del GWAS en el ratón, en la p. %d.'
            % (pg_new('zhan21'), pg_new('li22'))])],
        'chen22')


# ================================================================== Li et al. 2022, genes del GWAS en el ratón
_MOUSE = [('ANK3', True, True, ''), ('CACNA1C', True, False, 'topiramato, fenitoína'),
          ('CACNA1B', True, False, 'gabapentina'), ('NCAN', True, True, ''),
          ('SHANK2', True, True, ''), ('KCNB1', True, False, ''),
          ('MCHR1', True, False, 'haloperidol'), ('HOMER1', True, False, ''),
          ('SCN2A', False, False, 'lamotrigina, carbamazepina, valproato, fenitoína'),
          ('GRIN2A', None, None, 'aripiprazol, fenobarbital')]


def _fig_li22(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Genes de riesgo del GWAS: modelos de ratón y fármacos (P1250, tabla 3)')
    cols = ['Hiperactividad', 'Revierte con', 'Diana de fármacos (DrugBank)']
    xs = [x0 + 130, x0 + 220, x0 + 280]
    y = t0 + 24
    for k, c in enumerate(cols[:2]):
        ctext(it, xs[k], y, c, 'Roboto-Bold', 7.8, GRAY)
    ctext(it, xs[1], y + 10, 'litio o eutimizante', 'Roboto-Bold', 7.8, GRAY)
    it.append(text(xs[2], y, cols[2], 'Roboto-Bold', 7.8, GRAY))
    y += 14
    for g, hyp, rev, drug in _MOUSE:
        y += 22
        it.append(line_top(x0, y + 9, x1, y + 9, stroke=LINE, lw=0.4))
        it.append(text(x0, y + 4, g, 'Roboto-Bold', 9.0, NAVY))
        for k, v in enumerate((hyp, rev)):
            col = (PURPLE, RED)[k]
            if v:
                dot(it, xs[k], y, 5.4, col)
            elif v is None:
                ctext(it, xs[k], y + 3, 'sin modelo', 'Roboto-Regular', 7.0, GRAY)
            else:
                dot(it, xs[k], y, 4.0, WHITE, stroke=LINE, lw=1.2)
        if drug:
            it.append(text(xs[2], y + 4, drug, 'Roboto-Regular', 8.2, INK))
    y += 26
    para(it, x0, y, 'Puntos rellenos: hallazgo descrito en la revisión en al menos un modelo; círculo vacío: no '
         'descrito. El ratón sin Scn2a muestra déficit de memoria espacial y no hiperactividad; GRIN2A no tiene '
         'modelo en la tabla.', x1 - x0, size=7.8, color=GRAY, lead=10.6)
    return y + 34


def li22(n, part):
    _sync()
    return _lamf(
        n, part, 'Genes del GWAS en el ratón: conductas de tipo maníaco', TAGF,
        _rel('E · P1250 (revisión de 2022 de modelos celulares y animales de los genes del GWAS)', 'chen22', 'palm22'),
        'Alterar en el ratón varios genes de riesgo del GWAS produce hiperactividad, conducta ansiolítica y de tipo '
        'antidepresivo; en ANK3, NCAN y SHANK2 el litio o los eutimizantes la atenúan.',
        'Revisión de Li et al. (P1250)',
        [('Modelos', 'Muchos de estos genes se habían estudiado en animales antes del GWAS; las alteraciones '
                     'reproducen rasgos de la manía y, a veces, el paso a conducta depresiva tras el estrés.'),
         ('ANK3', 'La deleción en neuronas piramidales adultas causa hiperactividad, más riesgo y conducta '
                  'antidepresiva que revierten los eutimizantes; con estrés social repetido aparece conducta '
                  'depresiva.'),
         ('Sinapsis', 'ANK3, HOMER1, HOMER2 y GNL3 intervienen en la formación de espinas dendríticas; CACNA1C y '
                      'KCNB1, en la potenciación a largo plazo del hipocampo.'),
         ('Canales', 'CACNA1B, CACNA1C, CACNB2, SCN2A, KCNB1 y GRIN2A codifican canales iónicos o receptores; SCN2A '
                     'es diana de lamotrigina, carbamazepina y valproato.'),
         ('Estado', 'Propuesta (E7): validez de constructo en animales; la conducta del ratón no equivale a un '
                    'episodio maníaco.', ESTADO['Propuesta'])],
        'Matriz gen × hallazgo (P1250)', _fig_li22,
        [dict(title='MCHR1', pill='E · P1250', body=[
            'Los antagonistas de MCHR1 alivian la conducta depresiva en modelos preclínicos; el haloperidol también '
            'actúa sobre este receptor.']),
         dict(title='Cautela', pill='E · P1250', body=[
            'La mayoría de los loci no tiene función conocida y muchos genes de riesgo aún no se han estudiado en '
            'modelos.']),
         dict(title='Lectura', pill='I', body=[
            'El camino de CACNA1C, en la p. %d; las variantes raras y la GSK3β, en la p. %d.'
            % (pg_new('zhan21'), pg_new('palm22'))])],
        'li22')


for _f2 in (mans06, hara23, rich22, aman20, zhan23, zhan21, chen22, li22):
    _f2.nofix = True

PLACE = [('10', 'ivle08', mans06), ('10', 'palm22', hara23), ('10', 'hara23', rich22), ('10', 'rich22', aman20),
         ('10', 'aman20', zhan23), ('10', 'zhan23', zhan21), ('10', 'zhan21', chen22), ('10', 'chen22', li22)]
