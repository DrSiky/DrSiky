"""Atlas v5.01 · rasgos compartidos, replicación, vías, isoformas y genes candidatos clásicos (P1255–P1268).

Ocho láminas en el cap. 10. Dos tras los genes circadianos candidatos (mans06): la genética de las psicosis antes del
GWAS (P1264, 2005) y los genes candidatos clásicos frente a sus metaanálisis (P1263, P1265–P1268, P1262). Seis tras
los genes del GWAS en el ratón (li22): la replicación independiente (P1260, 2013), el análisis de vías (P1259, 2009),
la isoforma menor de ANK3 (P1258, 2016; P1257, 2022), el solapamiento con la inteligencia (P1255, 2022), con la
propensión al riesgo (P1256, 2021) y la diferencia genética entre TB y depresión mayor (P1261, 2025).

Figuras según el dato: escalera de riesgo familiar y mapa de regiones en tres columnas, bosque de OR con tamaño de
muestra, gráfico de pendiente descubrimiento-replicación, mapa de calor de conjuntos de genes, esquema del gen con
barras de cambio, diagrama de Venn de variantes con barras apiladas de loci, barras de especificidad con matriz de
convergencia y gráfico de puntos de AUC con barras de rg. El estado lo asigna el atlas (I).
"""
from math import log10, sqrt
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages41 import para
from pages33 import dot, ctext, arrow
from layout31 import text, rect_top, line_top, sw, path, rrect_ops, Y  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _logx, _n

PG = None
POS = {}
TAGG = 'GENÉTICA · GWAS'
TAGP = 'GENÉTICA · PLEIOTROPÍA'
TAGF = 'GENÉTICA · FUNCIÓN'
TAGC = 'GENÉTICA · CANDIDATOS'
TAGH = 'GENÉTICA · HISTORIA'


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


def _disc(it, cx, cy, r, col, alpha=0.16, lw=1.6):
    it.append(path(rrect_ops(cx - r, Y(cy + r), cx + r, Y(cy - r), r), fill=col, alpha=alpha))
    it.append(path(rrect_ops(cx - r, Y(cy + r), cx + r, Y(cy - r), r), stroke=col, lw=lw))


_SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


def _sci(p):
    m, e = ('%.1e' % p).split('e')
    return '%s × 10⁻%s' % (m.replace('.', ','), str(int(e[1:])).translate(_SUP))


def _chip(it, x, y, s, col, size=8.2):
    w = sw(s, 'Roboto-Medium', size) + 12
    it.append(rect_top(x, y - 10, x + w, y + 4, 4, fill=_mix(col, 0.14), stroke=col, lw=0.8))
    it.append(text(x + 6, y, s, 'Roboto-Medium', size, col))
    return x + w + 6


# ================================================================== Craddock et al. 2005, disecar la psicosis
_RISK = [('Población general', 0.5, 1.5), ('Familiar de primer grado', 5, 10), ('Gemelo monocigótico', 40, 70)]
_REG = [('Solo trastorno bipolar', BLUE, ['12q23–q24', '9p22–p21', '10q21–q22', '14q24–q32'], ['BDNF', 'MAOA', '5HTT']),
        ('Ambos', PURPLE, ['13q32–q34', '22q11', '6q16–q25', '18', '1q42'], ['DAOA (G72)/G30', 'DISC1', 'NRG1', 'COMT']),
        ('Solo esquizofrenia', TEAL, ['6p24–p22', '1q21–q22', '8p21–p22', '5q21–q33', '10p15–p11'], ['DTNBP1', 'DAO', 'RGS4'])]


def _fig_crad(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Riesgo de TB a lo largo de la vida según el parentesco con un caso (P1264)')
    g0, g1 = x0 + 170, x1 - 40
    X = _scale(g0, g1, 0, 80)
    y = t0 + 6
    ytop = y
    for lab, lo, hi in _RISK:
        y += 24
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.6, INK)
        it.append(rect_top(X(lo), y - 6, max(X(hi), X(lo) + 3), y + 6, 2, fill=PURPLE, stroke=PURPLE, lw=0.5))
        it.append(text(max(X(hi), X(lo) + 3) + 8, y + 3, '%s–%s %%' % (_f(lo, 1 if lo < 2 else 0), _f(hi, 1 if hi < 2 else 0)),
                       'Roboto-Medium', 8.2, PURPLE))
    y += 14
    for v in (0, 20, 40, 60, 80):
        it.append(line_top(X(v), ytop + 10, X(v), y, stroke=LINE, lw=0.5))
        ctext(it, X(v), y + 11, '%d %%' % v, 'Roboto-Regular', 7.6, GRAY)
    y += 26
    it.append(text(x0, y, 'Heredabilidad en gemelos: 89 % (Reino Unido, 67 pares) y 93 % (Finlandia, 19.124 pares del mismo sexo).',
                   'Roboto-Regular', 8.4, INK))
    y += 22
    _sub(it, x0, y, 'Regiones de ligamiento y genes con apoyo en 2005, según el trastorno')
    y += 10
    cw = (x1 - x0 - 20) / 3.0
    for k, (lab, col, regs, genes) in enumerate(_REG):
        cx0 = x0 + k * (cw + 10)
        it.append(rect_top(cx0, y, cx0 + cw, y + 142, 6, fill=_mix(col, 0.06), stroke=col, lw=1.2))
        ctext(it, cx0 + cw / 2, y + 18, lab, 'Roboto-Bold', 9.4, col)
        yy = y + 38
        it.append(text(cx0 + 10, yy, 'Regiones', 'Roboto-Bold', 7.8, GRAY))
        for j, r in enumerate(regs):
            it.append(text(cx0 + 14 + (j // 3) * 88, yy + 13 * (j % 3 + 1), r, 'Roboto-Regular', 8.8, INK))
        yy += 39 + 20
        it.append(text(cx0 + 10, yy, 'Genes', 'Roboto-Bold', 7.8, GRAY))
        yy += 16
        xx = cx0 + 10
        for g in genes:
            if xx + sw(g, 'Roboto-Medium', 8.0) + 12 > cx0 + cw - 6:
                xx, yy = cx0 + 10, yy + 18
            xx = _chip(it, xx, yy, g, col, 8.0)
    return y + 144


def crad05(n, part):
    _sync()
    return _lamf(
        n, part, 'Disecar la psicosis: la genética del TB antes del GWAS (2005)', TAGH,
        _rel('E · P1264 (revisión de estudios familiares, de gemelos, de ligamiento y de asociación; metaanálisis de '
             'ligamiento con 370 linajes de TB y 1.208 de esquizofrenia)', 'ivle08', 'pgc18'),
        'Antes del GWAS, la herencia del TB se apoyaba en familias y gemelos; el ligamiento daba regiones poco '
        'consistentes y algunos genes apuntaban a un riesgo compartido con la esquizofrenia.',
        'Genética de las psicosis en 2005 (P1264)',
        [('Riesgo familiar', 'Un familiar de primer grado tiene un riesgo de TB del 5–10 % y un gemelo monocigótico del '
                             '40–70 %; los familiares también tienen dos o tres veces más depresión unipolar.'),
         ('Ligamiento', 'El metaanálisis de 2003 no alcanzó significación genómica; las regiones 6q16–q25 y 12q23–q24 '
                        'eran de las mejor apoyadas. Con 370 linajes, la potencia era menor que en la esquizofrenia.'),
         ('Candidatos', 'Los metaanálisis de MAOA, COMT y del transportador de serotonina eran significativos con OR '
                        'menores de 2; DAOA (G72)/G30 contaba con cinco muestras independientes.'),
         ('Frontera', 'Las familias mezclan TB, esquizofrenia y esquizoafectivo; un estudio de gemelos sin jerarquía '
                      'diagnóstica halló genes comunes y genes propios de cada cuadro.'),
         ('Estado', 'Marco (E6): las cifras de riesgo familiar siguen vigentes; las regiones y los genes candidatos '
                    'deben leerse a la luz de los GWAS posteriores.', ESTADO['Marco'])],
        'Escalera de riesgo y regiones por trastorno (P1264)', _fig_crad,
        [dict(title='Trillizos de Maudsley', pill='E · P1264', body=[
            'Tres trillizos genéticamente idénticos: dos con esquizofrenia y uno con TB a lo largo de la vida. Los mismos '
            'genes se expresaron como dos diagnósticos.']),
         dict(title='Kraepelin', pill='E · P1264', body=[
            'La dicotomía entre demencia precoz y locura maníaco-depresiva sobrevive en el DSM-IV y la CIE-10; los datos '
            'genéticos de 2005 ya la cuestionaban.']),
         dict(title='Lectura', pill='I', body=[
            'El solapamiento medido con GWAS, en la p. %d; los genes candidatos frente a sus metaanálisis, en la '
            'lámina siguiente.' % pg_new('pgc18')])],
        'crad05', t1=492.0)


# ================================================================== BDNF, 5-HTT y HTR2A: candidatos frente a metaanálisis
_CAND = [('BDNF Val66Met · Irán, 2021 (P1265)', '201 / 201', 1.662, 1.021, 2.704, RED, True),
         ('BDNF · metaanálisis de 21 estudios, 2014 (P1266)', '21 estudios', 1.03, 0.98, 1.08, NAVY, True),
         ('BDNF · subgrupo caucásico, 2014 (P1266)', '—', 1.08, 1.00, 1.16, NAVY, True),
         ('BDNF · europeos, 2016 (P1268)', '> 90.000*', 1.136, None, None, NAVY, True),
         ('5-HTTLPR, alelo corto · metaanálisis citado en P1263', '—', 1.13, None, None, TEAL, True)]


def _fig_cand(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Estudio pequeño frente a metaanálisis: OR de susceptibilidad al TB (escala log.)')
    g0, g1 = x0 + 300, x1 - 60
    L = _logx(g0, g1, 0.8, 3.0)
    y = t0 + 24
    it.append(text(x0, y, 'Estudio', 'Roboto-Bold', 8.0, GRAY))
    _rtext(it, g0 - 8, y, 'n casos / controles', 'Roboto-Bold', 8.0, GRAY)
    ytop = y
    for lab, nn, v, lo, hi, col, _ in _CAND:
        y += 24
        it.append(text(x0, y + 3, lab, 'Roboto-Regular', 8.2, INK))
        _rtext(it, g0 - 8, y + 3, nn, 'Roboto-Regular', 8.0, GRAY)
        if lo:
            _whisk(it, L, y, lo, hi, col)
        _mark(it, L(v), y, col, True, 4.8)
        lab2 = _f(v, 2) if lo is None else '%s (%s–%s)' % (_f(v, 2), _f(lo, 2), _f(hi, 2))
        it.append(text((L(hi) if hi else L(v)) + 8, y + 3, lab2, 'Roboto-Medium', 7.8, col))
    y += 14
    for v in (0.8, 1.0, 1.5, 2.0, 3.0):
        it.append(line_top(L(v), ytop + 10, L(v), y, stroke=GRAY if v == 1 else LINE, lw=0.8 if v == 1 else 0.5))
        ctext(it, L(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.6, GRAY)
    y += 26
    it.append(text(x0, y, '* Más de 90.000 personas en el conjunto de fenotipos del ánimo; IC no publicado en el resumen. '
                          'En asiáticos, p = 0,443.', 'Roboto-Regular', 7.8, GRAY))
    y += 16
    it.append(text(x0, y, 'Sin asociación: metaanálisis de 2015 con 9.349 casos y 7.437 controles (P1267) y SLC6A4 con 12 '
                          'polimorfismos en STEP-BD, 545 / 548 (P1263).', 'Roboto-Regular', 7.8, INK))
    # fragilidad del estudio pequeño
    y += 22
    _sub(it, x0, y, 'Dos hallazgos clínicos de estudios pequeños, con el dato que limita su lectura')
    y += 10
    bw = (x1 - x0 - 14) / 2.0
    _box(it, x0, y, x0 + bw, y + 92,
         ['BDNF, suicidio y litio (P1265)', 'Genotipos AA / AG / GG: casos 1 / 44 / 156,', 'controles 3 / 23 / 175.',
          'Las asociaciones con el suicidio y la respuesta', 'al litio dependen de una sola paciente AA.'],
         fill=_mix(RED, 0.06), stroke=RED, size=8.2)
    _box(it, x0 + bw + 14, y, x1, y + 92,
         ['HTR2A y polaridad (P1262)', '138 pacientes (83 TB, 55 depresión mayor).', 'Portadores de C en rs6313: más TB',
          '(p = 0,012); interacción con VPM/plaquetas', 'p = 0,017, solo con poca inflamación.'],
         fill=_mix(OCHRE, 0.08), stroke=OCHRE, size=8.2)
    return y + 94


def bdnf21(n, part):
    _sync()
    return _lamf(
        n, part, 'Genes candidatos clásicos: BDNF, serotonina y polaridad', TAGC,
        _rel('E · P1265 (201 TB I, 201 controles), P1266 (21 estudios), P1267 (9.349 casos), P1268, P1263 (STEP-BD, '
             '545 casos), P1262 (138 pacientes)', 'mans06', 'kong24'),
        'Los estudios pequeños de un solo polimorfismo dan OR de 1,5 o más; los metaanálisis los reducen a casi 1. '
        'Las asociaciones clínicas de estas muestras dependen a veces de uno o dos pacientes.',
        'BDNF, transportador de serotonina y HTR2A',
        [('Hipótesis', 'BDNF regula la plasticidad sináptica y sus niveles bajan en las fases agudas; el sistema '
                       'serotonérgico es la diana de los antidepresivos. Ambos fueron candidatos naturales.'),
         ('BDNF', 'En 2021, el alelo A de rs6265 se asoció al TB I en Irán (OR 1,66). Los metaanálisis no hallan '
                  'efecto global (OR 1,03); en europeos, un efecto pequeño (OR 1,14), y en asiáticos, ninguno.'),
         ('Serotonina', 'El alelo corto de 5-HTTLPR tuvo un OR de 1,13 en un metaanálisis; con 12 polimorfismos de '
                        'SLC6A4 en dos muestras, familias y casos-controles, no hubo asociación.'),
         ('Polaridad', 'En 138 pacientes, rs6313 de HTR2A se asoció al fenotipo bipolar y el índice VPM/plaquetas '
                       'moderó la relación: un diseño transversal sin replicación.'),
         ('Estado', 'No apoyada (E2): ningún gen candidato clásico ha mostrado un efecto robusto en metaanálisis; '
                    'los hallazgos clínicos de las muestras pequeñas no se han replicado.', ESTADO['No apoyada'])],
        'Bosque de OR y fragilidad de los estudios pequeños', _fig_cand,
        [dict(title='Equilibrio de Hardy-Weinberg', pill='I', body=[
            'En P1265, los controles tienen más homocigotos AA que los casos; un OR alélico positivo con tan pocos AA '
            'es inestable.']),
         dict(title='Por qué falla el candidato', pill='E · P1263', body=[
            'Un polimorfismo por gen, muestras de cientos y desequilibrio de ligamiento distinto entre poblaciones '
            'explican la falta de replicación.']),
         dict(title='Lectura', pill='I', body=[
            'Los genes circadianos candidatos, en la p. %d; la curva de loci del GWAS, en la p. %d.'
            % (pg_new('mans06'), pg_new('kong24'))])],
        'bdnf21')


# ================================================================== Green et al. 2013, replicación independiente
_SLOPE = [('ANK3 rs10994336', 1.45, 0.989, RED), ('CACNA1C rs1006737', 1.181, 1.198, PURPLE),
          ('15q14 rs2172835', 0.853, 0.896, TEAL)]
_GWS = [('CACNA1C rs4765913', 1.142, '9,8 × 10⁻¹⁰', PURPLE), ('ODZ4 rs12576775', 0.881, '6,2 × 10⁻⁹', NAVY),
        ('RHEBL1–DHH rs7296288', 0.902, '9,0 × 10⁻⁹', OCHRE), ('TRPC4AP rs3818253', 1.164, '3,9 × 10⁻⁸', OCHRE)]


def _fig_green(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Del descubrimiento a la muestra independiente: OR de tres loci (P1260, tabla 3)')
    L = _logx(t0 + 44, t0 + 200, 1.6, 0.75)
    xa, xb = x0 + 120, x0 + 300
    for v in (0.8, 1.0, 1.2, 1.5):
        it.append(line_top(xa - 20, L(v), xb + 20, L(v), stroke=GRAY if v == 1 else LINE, lw=0.8 if v == 1 else 0.5))
        _rtext(it, xa - 26, L(v) + 3, _f(v, 1), 'Roboto-Regular', 7.6, GRAY)
    ctext(it, xa, t0 + 30, 'Metaanálisis 2008', 'Roboto-Bold', 8.2, GRAY)
    ctext(it, xb, t0 + 30, 'Muestra nueva 2013', 'Roboto-Bold', 8.2, GRAY)
    for lab, a, b, col in _SLOPE:
        it.append(line_top(xa, L(a), xb, L(b), stroke=col, lw=1.8))
        _mark(it, xa, L(a), col, True, 4.6)
        _mark(it, xb, L(b), col, True, 4.6)
        it.append(text(xb + 12, L(b) + 3, '%s: %s · %s' % (lab, _f(a, 2), _f(b, 2)), 'Roboto-Medium', 8.0, col))
    _box(it, x1 - 128, t0 + 128, x1, t0 + 196,
         ['ANK3 no se replica', 'potencia del 97 %', 'p = 0,912'], fill=_mix(RED, 0.06), stroke=RED, size=8.0)
    # loci con significación genómica en el análisis combinado
    y = t0 + 226
    _sub(it, x0, y, 'Loci con significación genómica al combinar la muestra nueva con el PGC-BD (OR, escala log.)')
    g0, g1 = x0 + 170, x1 - 140
    Lx = _logx(g0, g1, 0.8, 1.25)
    y += 8
    ytop = y
    for lab, v, p, col in _GWS:
        y += 20
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.2, INK)
        _mark(it, Lx(v), y, col, True, 4.6)
        it.append(text(Lx(v) + 9, y + 3, _f(v, 3), 'Roboto-Medium', 7.8, col))
        it.append(text(g1 + 14, y + 3, 'p = ' + p, 'Roboto-Regular', 7.8, INK))
    y += 12
    for v in (0.8, 0.9, 1.0, 1.1, 1.2):
        it.append(line_top(Lx(v), ytop + 8, Lx(v), y, stroke=GRAY if v == 1 else LINE, lw=0.8 if v == 1 else 0.5))
        ctext(it, Lx(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.6, GRAY)
    y += 24
    _legend(it, x0, y, [('replicado del PGC-BD', NAVY, 'dot'), ('CACNA1C', PURPLE, 'dot'),
                        ('nuevo en 2013', OCHRE, 'dot')], size=7.8)
    return y + 6


def gree13(n, part):
    _sync()
    return _lamf(
        n, part, 'Replicar un GWAS: lo que resiste y lo que se encoge (2013)', TAGG,
        _rel('E · P1260 (1.218 casos y 2.913 controles nuevos del Reino Unido; ImmunoChip; combinación con el PGC-BD, '
             '7.481 casos y 9.250 controles)', 'li22', 'kong24'),
        'En una muestra nueva, CACNA1C y 15q14 mantuvieron la dirección y el tamaño del efecto; ANK3 se desvaneció. '
        'Al sumar el PGC-BD aparecieron dos loci nuevos con significación genómica.',
        'Replicación británica con ImmunoChip (P1260)',
        [('Muestra', '1.218 casos (63 % TB I, 29 % TB II, 8 % esquizoafectivo de tipo bipolar; 71 % mujeres) y 2.913 '
                     'controles no usados antes; se genotiparon 3.016 SNP con p < 10⁻³ en el metaanálisis de 2008.'),
         ('Dirección', 'De 569 SNP casi independientes, 343 (60 %) tuvieron la misma dirección que en el '
                       'descubrimiento (p = 5,3 × 10⁻⁷): la señal poligénica se replica aunque cada SNP sea débil.'),
         ('CACNA1C', 'rs1006737 se replicó con un OR de 1,20 (p = 4,1 × 10⁻⁴); el mapeo fino señaló rs882194, sin '
                     'una segunda señal independiente.'),
         ('ANK3', 'Los SNP del descubrimiento no se asociaron (p = 0,912) pese a una potencia del 97 %; los autores lo '
                  'atribuyen a la sobrestimación del OR original.'),
         ('Estado', 'Apoyada (E4) para CACNA1C y la dirección poligénica; los dos loci nuevos (TRPC4AP y '
                    'RHEBL1–DHH) proceden de un solo análisis combinado.', ESTADO['Apoyada'])],
        'Gráfico de pendiente y loci combinados (P1260)', _fig_green,
        [dict(title='Maldición del ganador', pill='I', body=[
            'El OR del primer estudio que supera el umbral tiende a ser exagerado; la réplica lo acerca a 1. ANK3 '
            'pasó de 1,45 a 0,99.']),
         dict(title='Después', pill='E · P1257', body=[
            'ANK3 volvió a ser significativo en los tres GWAS del PGC, con uno de los mayores OR; su efecto real es '
            'menor que el de 2008.']),
         dict(title='Lectura', pill='I', body=[
            'CACNA1C del SNP al canal, en la p. %d; la curva de loci del GWAS, en la p. %d.'
            % (pg_new('zhan21'), pg_new('kong24'))])],
        'gree13')


# ================================================================== Askland et al. 2009, análisis de vías
_PBA = [('Actividad de canal iónico activado por voltaje', 2.73e-6, 0.01034, 0.03892),
        ('Actividad de canal iónico', 6.99e-6, 1.27e-5, 0.003276),
        ('Unión de ion potasio', 5.37e-5, 0.01964, None),
        ('Actividad de canal de potasio', 1.46e-4, 0.00122, 0.0427),
        ('Unión de ion calcio', 1.88e-4, 6.58e-5, 2.77e-5),
        ('Canal de potasio activado por voltaje', 3.47e-4, 0.04876, None),
        ('Canal de potasio rectificador retardado', 4.66e-4, 0.02191, None),
        ('Actividad de canal de calcio', 0.001026, 0.007965, 0.002884),
        ('Canal de calcio activado por voltaje', 0.004962, 0.006425, None)]


def _fig_askl(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Conjuntos de genes de función molecular: p de Fisher en tres análisis (P1259, tabla 1)')
    c0 = x0 + 272
    cw = (x1 - c0) / 3.0
    cols = ['NIMH', 'WTCCC bayesiano', 'WTCCC frecuentista']
    y = t0 + 26
    for k, c in enumerate(cols):
        ctext(it, c0 + cw * (k + 0.5), y, c, 'Roboto-Bold', 8.2, GRAY)
    y += 6
    for lab, *ps in _PBA:
        y += 24
        it.append(text(x0, y + 3, lab, 'Roboto-Regular', 8.2, INK))
        for k, p in enumerate(ps):
            cx = c0 + cw * k
            if p is None:
                it.append(rect_top(cx + 3, y - 10, cx + cw - 3, y + 10, 3, fill=WHITE, stroke=LINE, lw=0.6))
                ctext(it, cx + cw / 2, y + 3, 'p ≥ 0,05', 'Roboto-Regular', 7.6, GRAY)
                continue
            t = min(1.0, -log10(p) / 6.0)
            fill = _mix(PURPLE, 0.12 + 0.88 * t)
            it.append(rect_top(cx + 3, y - 10, cx + cw - 3, y + 10, 3, fill=fill, stroke=fill, lw=0.4))
            s = _f(p, 3) if p >= 0.001 else _sci(p)
            ctext(it, cx + cw / 2, y + 3, s, 'Roboto-Medium', 7.8, WHITE if t > 0.55 else INK)
    y += 24
    # escala de color
    it.append(text(x0, y + 3, 'Intensidad: −log10 p', 'Roboto-Regular', 7.8, GRAY))
    for k, v in enumerate((1.3, 2, 3, 4, 5, 6)):
        fill = _mix(PURPLE, 0.12 + 0.88 * min(1.0, v / 6.0))
        bx = x0 + 120 + k * 46
        it.append(rect_top(bx, y - 7, bx + 40, y + 5, 2, fill=fill, stroke=fill, lw=0.4))
        ctext(it, bx + 20, y + 16, _f(v, 1) if v != int(v) else str(int(v)), 'Roboto-Regular', 7.4, GRAY)
    y += 30
    bw = (x1 - x0 - 14) / 2.0
    _box(it, x0, y, x0 + bw, y + 50, ['NIMH: 16 conjuntos con p < 0,01', '9 de ellos de canales o unión de iones'],
         fill=INFOFILL, stroke=NAVY, size=8.2)
    _box(it, x0 + bw + 14, y, x1, y + 50, ['Replicación en el WTCCC', '8 en al menos un análisis y 5 en los dos'],
         fill=NOTEFILL, stroke=PURPLE, size=8.2)
    return y + 52


def askl09(n, part):
    _sync()
    return _lamf(
        n, part, 'Vías antes que genes: los canales iónicos (2009)', TAGG,
        _rel('E · P1259 (resultados de dos GWAS de TB, NIMH y WTCCC; 18.265 genes con valor mínimo de p, conjuntos de la '
             'Gene Ontology, prueba exacta de Fisher y 100.000 permutaciones)', 'gree13', 'zhan21'),
        'Sin SNP significativos, agrupar los genes por función mostró canales iónicos enriquecidos en un GWAS y '
        'replicados en otro, aunque con genes distintos en cada uno.',
        'Análisis de vías en dos GWAS (P1259)',
        [('Problema', 'Los primeros GWAS del TB hallaron uno o dos loci; la arquitectura parecía heterogénea, con '
                      'muchos genes de efecto pequeño y distintos en cada muestra.'),
         ('Método', 'Para cada gen se tomó el menor p de sus SNP; se retuvo el 10 % superior y se buscó qué conjuntos '
                    'funcionales estaban sobrerrepresentados frente al azar.'),
         ('Resultado', 'El conjunto más enriquecido fue el de canales activados por voltaje: 32 de 138 genes con '
                       'p < 0,01 en el NIMH (p = 2,7 × 10⁻⁶), significativo tras Bonferroni para 500 hipótesis.'),
         ('Heterogeneidad', 'Los genes que hacían significativo el conjunto variaban entre análisis: lo replicado es '
                            'la clase de genes, no un gen concreto.'),
         ('Estado', 'Parcial (E4): exploratorio, con muestras previas a los consorcios; el papel de los canales de '
                    'calcio se confirmó después en CACNA1C.', ESTADO['Parcial'])],
        'Mapa de calor de conjuntos de genes (P1259)', _fig_askl,
        [dict(title='Señal de clase', pill='I', body=[
            'Si muchos genes de una misma familia aportan efectos mínimos, cada estudio detecta un subconjunto distinto; '
            'el análisis de vías los suma.']),
         dict(title='Calcio y potasio', pill='E · P1259', body=[
            'La unión de calcio se replicó en ambos análisis del WTCCC (p = 6,6 × 10⁻⁵ y 2,8 × 10⁻⁵); los canales de '
            'potasio, sobre todo en el bayesiano.']),
         dict(title='Lectura', pill='I', body=[
            'La replicación de CACNA1C, en la p. %d; CACNA1C del SNP al canal, en la p. %d.'
            % (pg_new('gree13'), pg_new('zhan21'))])],
        'askl09')


# ================================================================== Hughes 2016, Holmgren 2022, isoforma de ANK3
def _fig_ank3(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Región de empalme alternativo de ANK3 (P1257, fig. 2; esquema sin escala)')
    y = t0 + 46
    it.append(line_top(x0 + 10, y, x1 - 10, y, stroke=GRAY, lw=1.2))
    ex = [(x0 + 30, 'TSS1', NAVY, 'tss'), (x0 + 110, 'TSS2', TEAL, 'tss'), (x0 + 230, 'constitutivo', GRAY, 'ex'),
          (x0 + 330, 'exón M', NAVY, 'ex'), (x0 + 420, 'exón L', RED, 'ex'), (x0 + 520, 'constitutivo', GRAY, 'ex')]
    for xx, lab, col, kind in ex:
        if kind == 'tss':
            it.append(line_top(xx, y, xx, y - 18, stroke=col, lw=1.6))
            arrow(it, xx, y - 18, xx + 22, y - 18, color=col, lw=1.6, head=5.0)
            it.append(text(xx - 6, y + 16, lab, 'Roboto-Bold', 8.2, col))
        else:
            it.append(rect_top(xx - 26, y - 9, xx + 26, y + 9, 2, fill=_mix(col, 0.25), stroke=col, lw=1.2))
            ctext(it, xx, y + 24, lab, 'Roboto-Medium', 8.0, col)
    it.append(line_top(x0 + 420, y - 9, x0 + 420, y - 22, stroke=RED, lw=1.2))
    ctext(it, x0 + 420, y - 26, 'rs41283526*G (pérdida de función)', 'Roboto-Bold', 7.8, RED)
    y += 44
    it.append(text(x0, y, 'Formas de empalme: 0-0 (sin M ni L, dominante en la corteza), M-0 (dominante en el cuerpo calloso) '
                          'y M-L, la isoforma de riesgo.', 'Roboto-Regular', 8.2, INK))
    # efecto protector
    y += 26
    _sub(it, x0, y, 'Efecto protector del alelo que anula el exón L (Noruega, P1258; OR sin IC en el resumen)')
    g0, g1 = x0 + 170, x0 + 470
    L = _logx(g0, g1, 0.1, 1.0)
    y += 8
    ya = y
    for lab, v, col in (('Trastorno bipolar', 0.31, PURPLE), ('Esquizofrenia', 0.21, TEAL)):
        y += 20
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Medium', 8.4, INK)
        it.append(line_top(L(v), y, L(1.0), y, stroke=_mix(col, 0.4), lw=1.6))
        _mark(it, L(v), y, col, True, 5.0)
        it.append(text(L(v) - 30, y + 3, _f(v, 2), 'Roboto-Medium', 8.0, col))
    y += 12
    for v in (0.1, 0.2, 0.5, 1.0):
        it.append(line_top(L(v), ya + 6, L(v), y, stroke=GRAY if v == 1 else LINE, lw=0.8 if v == 1 else 0.5))
        ctext(it, L(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.6, GRAY)
    _box(it, g1 + 30, ya + 2, x1, y, ['402 TB, 293 esquizofrenia', 'y 330 controles; replicado', 'en otras dos muestras'],
         fill=INFOFILL, stroke=NAVY, size=8.0)
    # expresión de M-L
    y += 30
    _sub(it, x0, y, 'Expresión de la isoforma M-L medida con PCR digital en gotas (P1257): cambio medio (veces)')
    g0, g1 = x0 + 260, x1 - 90
    X = _scale(g0, g1, 0, 2.2)
    rows = [('Cuerpo calloso frente a corteza frontal', 1.80, 'p < 10⁻⁴', PURPLE),
            ('Mayores de 10 años frente a niños (41 varones)', 1.97, 'p = 0,005', PURPLE),
            ('TB y esquizofrenia frente a controles (568 cerebros)', 1.0, 'sin diferencia', GRAY)]
    y += 8
    ya = y
    for lab, v, p, col in rows:
        y += 20
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        it.append(rect_top(g0, y - 6, X(v), y + 6, 2, fill=_mix(col, 0.7), stroke=col, lw=0.5))
        it.append(text(X(v) + 8, y + 3, '%s · %s' % (_f(v, 2), p), 'Roboto-Medium', 7.8, col))
    y += 12
    it.append(line_top(X(1.0), ya + 6, X(1.0), y, stroke=GRAY, lw=0.8))
    ctext(it, X(1.0), y + 11, '1 (sin cambio)', 'Roboto-Regular', 7.6, GRAY)
    return y + 14


def holm22(n, part):
    _sync()
    return _lamf(
        n, part, 'ANK3: una isoforma menor que se enciende en la adolescencia', TAGF,
        _rel('E · P1258 (402 TB, 293 esquizofrenia, 330 controles noruegos, 2016) y P1257 (568 cerebros post mortem y '
             '41 varones de 1 a 24 años, 2022)', 'zhan21', 'gree13'),
        'Una variante que anula un exón de ANK3 protege del TB y de la esquizofrenia; su isoforma abunda en la '
        'sustancia blanca y crece tras los 10 años, igual en casos y controles.',
        'ANK3, del GWAS a la isoforma (P1258, P1257)',
        [('Gen', 'ANK3 codifica la anquirina G, que ancla canales de sodio en el segmento inicial del axón y en los '
                 'nodos de Ranvier y ensambla las uniones paranodales de los oligodendrocitos.'),
         ('Variante', 'rs41283526*G impide el empalme correcto del exón L: OR de 0,31 frente al TB y de 0,21 frente a '
                      'la esquizofrenia. El exón L empieza a transcribirse en la adolescencia temprana.'),
         ('Cerebro', 'La forma M-L es 1,8 veces más abundante en el cuerpo calloso que en la corteza frontal, y la '
                     'TSS2 también; en el adulto mayor desciende con la edad.'),
         ('Casos', 'No hubo diferencias entre TB, esquizofrenia y controles en ninguna región; la muestra post mortem '
                   'es de edad media alta, lejos de la edad de inicio.'),
         ('Estado', 'Parcial (E4): el efecto protector y el patrón de desarrollo están descritos; el mecanismo en los '
                    'enfermos no se ha demostrado.', ESTADO['Parcial'])],
        'Esquema del gen, OR protector y expresión (P1258, P1257)', _fig_ank3,
        [dict(title='Mielina', pill='E · P1257', body=[
            'La mielinización continúa hasta los veinte años; los autores proponen que la forma M-L interviene en esa '
            'maduración de la sustancia blanca.']),
         dict(title='Límite', pill='E · P1257', body=[
            'Seguir un locus del GWAS con la expresión de un solo gen o isoforma en cerebro post mortem resultó muy '
            'difícil incluso con PCR digital.']),
         dict(title='Lectura', pill='I', body=[
            'La no replicación de ANK3 en 2013, en la p. %d; CACNA1C del SNP al canal, en la p. %d.'
            % (pg_new('gree13'), pg_new('zhan21'))])],
        'holm22')


# ================================================================== Shang et al. 2022, TB e inteligencia
def _fig_shang(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Variantes causales estimadas con MiXeR: TB e inteligencia (P1255)')
    k = 3.2
    r1, r2 = k * sqrt(8.6) * 6.0, k * sqrt(10.3) * 6.0
    cy = t0 + 118
    c1, c2 = x0 + 120, x0 + 120 + 60
    _disc(it, c1, cy, r1, PURPLE)
    _disc(it, c2, cy, r2, TEAL)
    ctext(it, c1 - r1 + 26, cy + 4, '1,0 mil', 'Roboto-Bold', 9.0, PURPLE)
    ctext(it, (c1 + c2) / 2 + 22, cy - 4, '7,6 mil', 'Roboto-Bold', 11.0, INK)
    ctext(it, (c1 + c2) / 2 + 22, cy + 10, 'compartidas', 'Roboto-Regular', 8.0, INK)
    ctext(it, c2 + r2 - 30, cy + 4, '2,7 mil', 'Roboto-Bold', 9.0, TEAL)
    ctext(it, c1 - 30, cy - r1 - 8, 'TB: 8,6 mil', 'Roboto-Bold', 8.6, PURPLE)
    ctext(it, c2 + 40, cy - r2 - 8, 'Inteligencia: 10,3 mil', 'Roboto-Bold', 8.6, TEAL)
    tx = x0 + 340
    y = t0 + 52
    for big, small, col in (('Dice 0,80', 'proporción de variantes compartidas', PURPLE),
                            ('47 %', 'de las compartidas, con la misma dirección', INK),
                            ('rg = −0,066 (p = 0,062)', 'correlación genética global casi nula', RED)):
        it.append(text(tx, y, big, 'Roboto-Bold', 11.0, col))
        it.append(text(tx, y + 14, small, 'Roboto-Regular', 8.2, INK))
        y += 40
    # loci conjFDR
    y = t0 + 236
    _sub(it, x0, y, '37 loci compartidos (conjFDR < 0,01), según la dirección del efecto en ambos rasgos')
    g0 = x0 + 120
    X = _scale(g0, x1 - 230, 0, 21)
    rows = [('Concordantes (16)', 16, 2, 37, 'sinapsis y calidad del sueño'),
            ('Discordantes (21)', 21, 13, 135, 'adhesión celular, unión de calcio, ansiedad')]
    y += 8
    for lab, tot, scz, ng, enr in rows:
        y += 24
        _rtext(it, g0 - 8, y + 3, lab, 'Roboto-Medium', 8.4, INK)
        it.append(rect_top(g0, y - 8, X(scz), y + 8, 2, fill=TEAL, stroke=TEAL, lw=0.4))
        it.append(rect_top(X(scz), y - 8, X(tot), y + 8, 2, fill=_mix(PURPLE, 0.55), stroke=PURPLE, lw=0.4))
        it.append(text(X(tot) + 8, y + 3, '%d genes eQTL · %s' % (ng, enr), 'Roboto-Regular', 7.8, INK))
    y += 22
    _legend(it, g0, y, [('locus también asociado a la esquizofrenia', TEAL, 'sq'),
                        ('no asociado a la esquizofrenia', _mix(PURPLE, 0.55), 'sq')], size=7.8)
    y += 22
    it.append(text(x0, y, 'Locus principal: MIR2113 (rs1487445), OR 1,077 para TB y β +0,031 para inteligencia; '
                          '24 de los 37 loci no constaban en el GWAS del TB.', 'Roboto-Regular', 8.0, INK))
    return y + 6


def shan22(n, part):
    _sync()
    return _lamf(
        n, part, 'TB e inteligencia: mucho solapamiento, correlación casi nula (2022)', TAGP,
        _rel('E · P1255 (GWAS del TB con 41.917 casos, P106, y de inteligencia con 269.867 personas; MiXeR, conjFDR, '
             'eQTL cerebrales)', 'rich22', 'aman20'),
        'Casi todas las variantes que influyen en el TB también influyen en la inteligencia, pero la mitad la suben y la '
        'otra mitad la bajan: por eso la correlación global es casi cero.',
        'Solapamiento bidireccional con la inteligencia (P1255)',
        [('Contexto', 'En reclutas suecos, el CI se relacionó con la hospitalización por TB en forma de J invertida: '
                      'más riesgo en los extremos de la distribución.'),
         ('Método', 'MiXeR estima cuántas variantes influyen en cada rasgo y cuántas comparten, sin depender del '
                    'signo; conjFDR identifica los loci asociados a ambos rasgos a la vez.'),
         ('Resultado', 'De 10,3 mil variantes de la inteligencia, 7,6 mil influyen en el TB; solo el 47 % lo hace en '
                       'la misma dirección. Se hallaron 37 loci compartidos, 16 concordantes y 21 discordantes.'),
         ('Biología', 'Los loci discordantes comparten más con la esquizofrenia (13 de 21 frente a 2 de 16) y regulan '
                      'genes distintos de los concordantes en el cerebro.'),
         ('Estado', 'Parcial (E4): estadísticos resumen de ascendencia europea; falta saber qué pacientes portan cada '
                    'vector y si eso predice su perfil cognitivo.', ESTADO['Parcial'])],
        'Diagrama de Venn de variantes y loci compartidos (P1255)', _fig_shang,
        [dict(title='Por qué importa', pill='I', body=[
            'Una correlación genética nula no significa genética independiente: efectos de signo opuesto se anulan '
            'en la media y siguen ahí locus a locus.']),
         dict(title='Dos vectores', pill='E · P1255', body=[
            'Los autores proponen que el TB reúne un componente ligado a mayor capacidad cognitiva y otro, cercano a '
            'la esquizofrenia, ligado a menor capacidad.']),
         dict(title='Lectura', pill='I', body=[
            'Los componentes genéticos y los síntomas, en la p. %d; la depresión amplia bivariante, en la p. %d.'
            % (pg_new('rich22'), pg_new('aman20'))])],
        'shan22')


# ================================================================== Pisanu et al. 2021, TB y propensión al riesgo
_CONV = [('CACNA1C', (1, 1, 1, 1)), ('CADM2', (1, 0, 0, 1)), ('SDCCAG8', (1, 0, 0, 1)),
         ('RGS17', (1, 0, 0, 1)), ('FES', (1, 0, 1, 0))]


def _fig_pisa(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, '102 loci compartidos por el TB y la propensión al riesgo (conjFDR < 0,05; P1256)')
    g0, g1 = x0 + 130, x1 - 20
    X = _scale(g0, g1, 0, 102)
    y = t0 + 34
    segs = [[('misma dirección: 89 (87 %)', 89, PURPLE), ('opuesta: 13', 13, GRAY)],
            [('solo TB y riesgo: 62', 62, PURPLE), ('+ esquizofrenia: 30', 30, TEAL), ('+ TDAH: 4', 4, OCHRE),
             ('+ ambos: 6', 6, NAVY)]]
    for lab, row in (('Dirección', segs[0]), ('Especificidad', segs[1])):
        _rtext(it, g0 - 10, y + 4, lab, 'Roboto-Medium', 8.6, INK)
        acc = 0
        for s, v, col in row:
            it.append(rect_top(X(acc), y - 9, X(acc + v), y + 9, 1, fill=_mix(col, 0.8), stroke=WHITE, lw=0.8))
            acc += v
        y += 20
        xx = g0
        for s, v, col in row:
            xx = _legend(it, xx, y, [(s, _mix(col, 0.8), 'sq')], size=7.8) - 10
        y += 26
    # condFDR
    _sub(it, x0, y, 'Loci nuevos al condicionar un rasgo sobre el otro (condFDR < 0,01)')
    y += 8
    for lab, tot, spec, nov, col in (('TB condicionado al riesgo', 128, 45, 15, PURPLE),
                                     ('Riesgo condicionado al TB', 79, 26, 22, TEAL)):
        y += 22
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        Xc = _scale(g0, g0 + 300, 0, 128)
        it.append(rect_top(g0, y - 7, Xc(tot), y + 7, 1, fill=_mix(col, 0.25), stroke=col, lw=0.5))
        it.append(rect_top(g0, y - 7, Xc(spec), y + 7, 1, fill=_mix(col, 0.6), stroke=col, lw=0.5))
        it.append(rect_top(g0, y - 7, Xc(nov), y + 7, 1, fill=col, stroke=col, lw=0.5))
        it.append(text(Xc(tot) + 8, y + 3, '%d loci · %d específicos · %d nuevos' % (tot, spec, nov), 'Roboto-Medium',
                       7.8, col))
    # matriz de convergencia
    y += 34
    _sub(it, x0, y, 'Genes con apoyo de más de un método')
    cols = ['conjFDR', 'covarianza local', 'eQTL génico · TB', 'eQTL génico · riesgo']
    c0 = x0 + 110
    cw = (x1 - c0) / 4.0
    y += 16
    for k, c in enumerate(cols):
        ctext(it, c0 + cw * (k + 0.5), y, c, 'Roboto-Bold', 7.8, GRAY)
    for g, flags in _CONV:
        y += 17
        it.append(text(x0 + 10, y + 3, g, 'Roboto-Medium', 8.4, PURPLE if g == 'CACNA1C' else INK))
        for k, f in enumerate(flags):
            cx = c0 + cw * (k + 0.5)
            if f:
                dot(it, cx, y, 5.0, PURPLE if g == 'CACNA1C' else NAVY)
            else:
                dot(it, cx, y, 3.6, WHITE, stroke=LINE, lw=1.0)
    y += 16
    _legend(it, x0 + 10, y, [('significativo', NAVY, 'dot'), ('no destacado en el artículo', LINE, 'open')], size=7.6)
    return y + 4


def pisa21(n, part):
    _sync()
    return _lamf(
        n, part, 'TB y propensión al riesgo: loci compartidos y CACNA1C (2021)', TAGP,
        _rel('E · P1256 (GWAS del TB, 41.917 casos y 371.549 controles; propensión al riesgo, 466.571 personas del UK '
             'Biobank; contraste con esquizofrenia y TDAH)', 'shan22', 'zhan21'),
        'El TB y la propensión al riesgo comparten 102 loci, casi todos con la misma dirección; 62 no aparecen en la '
        'esquizofrenia ni en el TDAH. CACNA1C fue el único gen apoyado por todos los métodos.',
        'TB y asunción de riesgos (P1256)',
        [('Fenotipo', 'Riesgo autodeclarado: «¿Se describiría como alguien que asume riesgos?». La correlación '
                      'genética previa con el TB era de 0,21.'),
         ('Loci', '102 loci compartidos, 89 con la misma dirección; juntos explican cerca del 1,6 % de la varianza del '
                  'TB. Los específicos se agrupan en la sinapsis glutamatérgica y la potenciación a largo plazo.'),
         ('CACNA1C', 'Significativo en conjFDR, en la covarianza genética local y en la expresión del hemisferio '
                     'cerebeloso para ambos rasgos; es diana de los bloqueantes de canales de calcio.'),
         ('Clínica', 'Los autores proponen estudiar los bloqueantes de calcio en el TB con mucha propensión al riesgo; '
                     'no hay ensayos que lo apoyen.'),
         ('Estado', 'Parcial (E4): el solapamiento genético está demostrado; la consecuencia terapéutica es una '
                    'propuesta sin probar.', ESTADO['Parcial'])],
        'Especificidad, loci nuevos y convergencia (P1256)', _fig_pisa,
        [dict(title='Contraste', pill='E · P112', body=[
            'Otro análisis de 2021 estimó que 6,6 mil de las 8,6–8,7 mil variantes del TB influyen en la toma de '
            'riesgos y halló 206 loci con los fenotipos de riesgo.']),
         dict(title='Riesgo fuera de la manía', pill='E · P1256', body=[
            'La propensión al riesgo es un criterio de manía, pero persiste en la eutimia y se asocia a abuso de '
            'sustancias y suicidio.']),
         dict(title='Lectura', pill='I', body=[
            'La inteligencia como rasgo compartido, en la p. %d; CACNA1C del SNP al canal, en la p. %d.'
            % (pg_new('shan22'), pg_new('zhan21'))])],
        'pisa21')


# ================================================================== Panagiotaropoulou et al. 2025, TB frente a depresión
_AUC = [('TB frente a depresión (caso-caso)', 0.62, 2.29), ('TB frente a controles', 0.63, 4.0),
        ('depresión frente a controles', 0.59, 0.29), ('las tres, combinadas', 0.64, 4.56)]
_RG = [('Caso-caso · TB del PGC', 0.95, None, PURPLE), ('Caso-caso · TB de la propia muestra', 0.88, 0.03, PURPLE),
       ('Caso-caso · depresión del PGC', -0.05, 0.06, TEAL), ('Caso-caso · consumo de alcohol', 0.19, 0.05, OCHRE),
       ('TB del PGC · consumo de alcohol', 0.09, 0.04, GRAY)]


def _fig_pana(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Clasificar TB frente a depresión mayor con puntuaciones poligénicas (AUC media; P1261)')
    g0, g1 = x0 + 230, x1 - 140
    X = _scale(g0, g1, 0.5, 0.70)
    y = t0 + 24
    _rtext(it, x1, y, 'R² ajustado', 'Roboto-Bold', 8.0, GRAY)
    ytop = y
    for lab, auc, r2 in _AUC:
        y += 22
        _rtext(it, g0 - 10, y + 3, 'Puntuación de ' + lab, 'Roboto-Regular', 8.2, INK)
        it.append(line_top(X(0.58), y, X(auc), y, stroke=_mix(PURPLE, 0.45), lw=2.0))
        _mark(it, X(auc), y, PURPLE, True, 5.0)
        it.append(text(X(auc) + 9, y + 3, _f(auc, 2), 'Roboto-Medium', 8.2, PURPLE))
        _rtext(it, x1, y + 3, '%s %%' % _f(r2, 2), 'Roboto-Medium', 8.0, INK)
    y += 12
    for v in (0.5, 0.55, 0.6, 0.65, 0.7):
        it.append(line_top(X(v), ytop + 10, X(v), y, stroke=LINE, lw=0.5))
        ctext(it, X(v), y + 11, _f(v, 2), 'Roboto-Regular', 7.6, GRAY)
    for k in range(int(ytop + 10), int(y), 6):
        it.append(line_top(X(0.58), k, X(0.58), min(k + 3, y), stroke=RED, lw=0.9))
    it.append(text(X(0.58) + 4, y + 24, 'modelo nulo con componentes principales: 0,58', 'Roboto-Regular', 7.6, RED))
    # rg
    y += 46
    _sub(it, x0, y, 'Correlación genética (rg ± EE) de la comparación caso-caso')
    g0, g1 = x0 + 230, x1 - 70
    R = _scale(g0, g1, -0.2, 1.0)
    y += 6
    ya = y
    for lab, v, se, col in _RG:
        y += 20
        _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.2, INK)
        it.append(rect_top(min(R(0), R(v)), y - 6, max(R(0), R(v)), y + 6, 1, fill=_mix(col, 0.7), stroke=col, lw=0.4))
        if se:
            _whisk(it, R, y, v - se, v + se, INK, lw=1.0)
        it.append(text(max(R(v), R(0)) + (14 if se else 8), y + 3, _f(v, 2), 'Roboto-Medium', 7.8, col))
    y += 12
    for v in (-0.2, 0, 0.2, 0.4, 0.6, 0.8, 1.0):
        it.append(line_top(R(v), ya + 8, R(v), y, stroke=GRAY if v == 0 else LINE, lw=0.8 if v == 0 else 0.5))
        ctext(it, R(v), y + 11, _f(v, 1), 'Roboto-Regular', 7.6, GRAY)
    return y + 14


def pana25(n, part):
    _sync()
    return _lamf(
        n, part, 'TB frente a depresión mayor: una genética que los separa (2025)', TAGG,
        _rel('E · P1261 (15.532 TB, 12.920 depresión mayor y 22.697 controles del PGC; réplica en iPSYCH 2015, 25.966 '
             'personas)', 'aman20', 'rich22'),
        'El GWAS directo de TB frente a depresión mayor da una heredabilidad por SNP del 23 % y una puntuación que '
        'los separa algo mejor que el azar, aún lejos del uso diagnóstico.',
        'GWAS caso-caso de TB frente a depresión (P1261)',
        [('Problema', 'El diagnóstico de TB se retrasa unos 7 años; el primer episodio suele ser depresivo y entre el '
                      '10 y el 20 % de las depresiones se convierten en TB en 5–10 años.'),
         ('Diseño', 'Genotipos individuales de cohortes con ambos trastornos y controles; tres GWAS distintos y '
                    'puntuaciones poligénicas evaluadas en 13 grupos de cohortes.'),
         ('Resultado', 'Ningún locus caso-caso alcanzó significación genómica; la heredabilidad por SNP fue de 0,23 '
                       '(0,18 en el TB de inicio depresivo). La puntuación combinada dio un AUC de 0,64.'),
         ('Genética', 'La comparación caso-caso se correlaciona con el TB (0,95) y no con la depresión (−0,05): '
                      'controles, depresión y TB parecen escalones de un mismo continuo de riesgo.'),
         ('Estado', 'Parcial (E4): los trastornos son genéticamente distintos, pero con un AUC de 0,62–0,64 la '
                    'puntuación no sirve todavía para decidir en un paciente.', ESTADO['Parcial'])],
        'AUC de clasificación y correlaciones genéticas (P1261)', _fig_pana,
        [dict(title='Alcohol', pill='E · P1261', body=[
            'El consumo de alcohol se correlacionó más con la comparación caso-caso (0,19) que con el TB (0,09): '
            'podría marcar un riesgo añadido de conversión.']),
         dict(title='Inicio depresivo', pill='E · P1261', body=[
            'La clasificación del TB que empieza con depresión fue similar a la del conjunto; el TB de inicio maníaco '
            'no tenía potencia para analizarse.']),
         dict(title='Lectura', pill='I', body=[
            'La depresión amplia bivariante, en la p. %d; los componentes genéticos y los síntomas, en la p. %d.'
            % (pg_new('aman20'), pg_new('rich22'))])],
        'pana25')


PLACE = [('10', 'mans06', crad05), ('10', 'crad05', bdnf21), ('10', 'li22', gree13), ('10', 'gree13', askl09),
         ('10', 'askl09', holm22), ('10', 'holm22', shan22), ('10', 'shan22', pisa21), ('10', 'pisa21', pana25)]
