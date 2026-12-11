"""Atlas v4.97 · pronóstico: función, discapacidad, calidad de vida e introspección (P1218–P1226).

Nueve láminas en el cap. 6, tras los síntomas distintivos como dianas (zahn25): las dimensiones del resultado en el
TB I (P1218, 2007), la discapacidad del espectro subumbral en el ECA (P1219, 2003), los patrones de un año de la red
Stanley (P1220, 2003), los predictores de la pensión de incapacidad en PREBIS (P1221, 2013), la calidad de vida con
dependencia de sustancias (P1222, 2005), el tabaco en FACE-BD (P1223, 2017), el tratamiento del deterioro funcional
(P1224, 2017), predictores y moderadores de la respuesta a la psicoterapia (P1225, 2024) y la introspección en
remisión en BiD-CoIN (P1226, 2023).

Figuras según el dato: barras de cargas por componente, escala logarítmica de OR por umbral, composición de los
patrones anuales, forest de OR con línea de tiempo de la recurrencia, perfil de calidad de vida respecto a controles,
columnas agrupadas por hábito tabáquico, escalera de pasos terapéuticos, esquema de predictor frente a moderador y
matriz de correlaciones. El estado lo asigna el atlas (I).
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
TAG = 'RESIDUO · FUNCIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head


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


# ================================================================== Brieger et al. 2007, dimensiones del resultado
_BRIE = [
    ('Componente 1 · subjetivo general', '32,2 % de la varianza', [
        ('BDI, depresión autoinformada', -0.82, True), ('WHOQOL, salud física', 0.78, True),
        ('WHOQOL, psicológico', 0.86, True), ('WHOQOL, relaciones sociales', 0.74, True),
        ('WHOQOL, entorno', 0.78, True), ('WHOQOL, global', 0.83, True),
        ('CDRS, depresión heteroevaluada', -0.52, False)]),
    ('Componente 2 · función y discapacidad', '23,3 % de la varianza', [
        ('CDRS, depresión heteroevaluada', 0.56, False), ('PANSS, síntomas negativos', 0.87, False),
        ('SOFAS, funcionamiento', -0.82, False), ('WHO/DAS, discapacidad', 0.83, False),
        ('PANSS, psicopatología general', 0.66, False)]),
    ('Componente 3 · síntomas maníacos y psicóticos', '13,5 % de la varianza', [
        ('PANSS, psicopatología general', 0.40, False), ('YMRS, manía heteroevaluada', 0.89, False),
        ('PANSS, síntomas positivos', 0.82, False), ('MSS, manía autoinformada', 0.42, True)])]


def _fig_brie(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Catorce criterios de resultado en 121 pacientes con TB I: cargas de cada componente')
    lab_r, g0, g1 = x0 + 168, x0 + 178, x1 - 40
    X = _scale(g0, g1, -1, 1)
    y = t0 + 22
    _legend(it, x0, y, [('autoinforme', TEAL, 'sq'), ('heteroevaluación', NAVY, 'sq'),
                        ('trazo claro: carga absoluta inferior a 0,6', _mix(GRAY, 0.4), 'sq')])
    y += 12
    ytop = y + 22
    for title, var, rows in _BRIE:
        it.append(text(x0, y + 12, title, 'Roboto-Bold', 9.0, NAVY))
        _rtext(it, x1, y + 12, var, 'Roboto-Medium', 8.6, GRAY)
        it.append(line_top(x0, y + 16, x1, y + 16, stroke=LINE, lw=0.5))
        y += 28
        for lab, v, selfr in rows:
            col = TEAL if selfr else NAVY
            fill = col if abs(v) >= 0.6 else _mix(col, 0.35)
            a, b = sorted((X(0), X(v)))
            it.append(rect_top(a, y - 6, b, y + 4, 1, fill=fill, stroke=col, lw=0.5))
            _rtext(it, lab_r, y + 2.5, lab, 'Roboto-Regular', 8.6, INK)
            s = _f(v)
            if v >= 0:
                it.append(text(X(v) + 4, y + 2.5, s, 'Roboto-Medium', 8.2, col))
            else:
                _rtext(it, X(v) - 4, y + 2.5, s, 'Roboto-Medium', 8.2, col)
            y += 13.5
        y += 2
    it.append(line_top(X(0), ytop, X(0), y - 6, stroke=GRAY, lw=0.8))
    it.append(line_top(g0, y - 2, g1, y - 2, stroke=LINE, lw=0.6))
    for v in (-1, -0.5, 0, 0.5, 1):
        ctext(it, X(v), y + 9, _f(v, 1) if v else '0', 'Roboto-Regular', 7.8, GRAY)
    ctext(it, (g0 + g1) / 2, y + 20, 'carga factorial (componentes principales, rotación varimax; 69 % de la varianza)',
          'Roboto-Regular', 7.8, GRAY)
    return y + 22


def brie07(n, part):
    _sync()
    return _lamf(
        n, part, 'Tres dimensiones del resultado en el TB I (2007)', TAG,
        _rel('E · P1218 (121 pacientes con TB I y al menos tres episodios, Halle, reevaluados 4,8 años tras el alta)',
             'zahn25', 'judd03'),
        'La calidad de vida subjetiva, la discapacidad y los síntomas maníaco-psicóticos son dimensiones independientes: '
        'medir una no informa de las otras.',
        'Cohorte de Halle (P1218)',
        [('Muestra', '276 ingresados por TB entre 1993 y 2000; 182 reevaluados; 121 con TB I según el DSM-IV, tres o más '
                     'episodios y datos completos. Edad media de 47 años, 17 de enfermedad y 8,7 episodios previos.'),
         ('Método', 'Catorce medidas de resultado (WHOQOL-BREF, BDI, CDRS, MSS, YMRS, PANSS, SOFAS, WHO/DAS) en un '
                    'análisis de componentes principales; correlaciones con corrección de Bonferroni (×16).'),
         ('Correlatos', 'Subjetiva: neuroticismo (r −0,65), comorbilidad ansiosa y de la personalidad. Discapacidad: '
                        'mal ajuste premórbido (0,61), pensión (0,51) y más episodios (0,33). Síntomas: no tomar '
                        'fármacos (0,24).'),
         ('Contexto', 'El 72 % cobraba una pensión por discapacidad y el 24 % había ingresado en el último año.'),
         ('Estado', 'Parcial (E4): transversal y sin replicar; no sabe si las dimensiones son estables en el tiempo.',
          ESTADO['Parcial'])],
        'Cargas factoriales por componente (P1218)', _fig_brie,
        [dict(title='Autoinforme', pill='E · P1218', body=[
            'La dimensión subjetiva la forman solo escalas autoaplicadas: es la perspectiva del paciente, que los '
            'estudios centrados en la manía dejan fuera.']),
         dict(title='Discapacidad', pill='E · P1218', body=[
            'Los síntomas negativos cargan junto a la discapacidad; los autores suponen que los tratamientos de la '
            'manía apenas la modifican.']),
         dict(title='Lectura', pill='I', body=[
            'La discapacidad del espectro en población general, en la p. %d; la carga social y los factores '
            'protectores, en la p. %d.' % (pg_new('judd03'), pg_new('socload'))])],
        'brie07')


# ================================================================== Judd y Akiskal 2003, espectro en el ECA
_JUDD = [
    ('Uso de servicios en la vida', [
        ('Atención ambulatoria', 4.0, 10.5, 14.0), ('Ambulatorio médico', 3.8, 10.2, 13.9),
        ('Ambulatorio psiquiátrico', 3.9, 8.3, 9.4), ('Urgencias', 5.0, 21.3, 16.5),
        ('Hospitalización', 4.8, 16.4, 16.1)]),
    ('Prestaciones', [('Asistencia social', 2.0, 2.4, 2.1), ('Pensión por discapacidad', 2.0, 2.6, 3.6)]),
    ('Conducta suicida', [('Pensamientos de muerte', 5.4, 17.6, 9.4), ('Ideación suicida', 4.5, 17.6, 11.5),
                          ('Intento de suicidio', 4.3, 25.1, 14.3)])]


def _fig_judd(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'OR ajustada frente a quien no tiene trastorno mental (ECA, 18.252 adultos; escala logarítmica)')
    g0, g1 = x0 + 150, x1 - 14
    X = _logx(g0, g1, 1, 30)
    y = t0 + 22
    _legend(it, x0, y, [('síntomas maníacos subumbral', OCHRE, 'dot'), ('hipomanía', PURPLE, 'dot'),
                        ('manía', RED, 'dot')])
    y += 8
    ytop = y + 6
    for v in (1, 2, 5, 10, 20, 30):
        it.append(line_top(X(v), ytop, X(v), ytop + 262, stroke=LINE, lw=0.5))
    for grp, rows in _JUDD:
        y += 18
        it.append(text(x0, y, grp, 'Roboto-Bold', 9.0, NAVY))
        y += 4
        for lab, a, h, m in rows:
            y += 19
            _rtext(it, g0 - 10, y + 3, lab, 'Roboto-Regular', 8.6, INK)
            lo, hi = min(a, h, m), max(a, h, m)
            it.append(line_top(X(lo), y, X(hi), y, stroke=_mix(GRAY, 0.5), lw=1.0))
            for v, col in ((a, OCHRE), (h, PURPLE), (m, RED)):
                dot(it, X(v), y, 4.6, col)
            _rtext(it, X(lo) - 8, y + 3, _f(lo, 1), 'Roboto-Regular', 7.6, GRAY)
            it.append(text(X(hi) + 8, y + 3, _f(hi, 1), 'Roboto-Regular', 7.6, GRAY))
    yb = ytop + 262
    it.append(line_top(g0, yb, g1, yb, stroke=GRAY, lw=0.6))
    for v in (1, 2, 5, 10, 20, 30):
        ctext(it, X(v), yb + 11, str(v), 'Roboto-Regular', 7.8, GRAY)
    # prevalencias y suicidio
    y = yb + 28
    it.append(text(x0, y, 'Prevalencia en la vida', 'Roboto-Bold', 8.8, NAVY))
    for k, (lab, v, col) in enumerate((('subumbral', '5,1 %', OCHRE), ('hipomanía', '0,5 %', PURPLE),
                                       ('manía', '0,8 %', RED), ('espectro', '6,4 %', NAVY))):
        xx = x0 + k * 66
        it.append(text(xx, y + 16, v, 'Roboto-Bold', 10.0, col))
        it.append(text(xx, y + 27, lab, 'Roboto-Regular', 7.6, GRAY))
    hx0 = x0 + 290
    it.append(text(hx0, y, 'Intento de suicidio en la vida', 'Roboto-Bold', 8.8, NAVY))
    S = _scale(hx0 + 74, x1 - 30, 0, 40)
    for k, (lab, v, col) in enumerate((('sin trastorno', 2, GRAY), ('subumbral', 8, OCHRE),
                                       ('hipomanía', 34, PURPLE), ('manía', 24, RED))):
        yy = y + 10 + k * 8.5
        _rtext(it, hx0 + 68, yy + 3, lab, 'Roboto-Regular', 7.4, INK)
        it.append(rect_top(S(0), yy - 3, S(v), yy + 3, 1, fill=col, stroke=col, lw=0.4))
        it.append(text(S(v) + 4, yy + 3, '%d %%' % v, 'Roboto-Regular', 7.4, col))
    return y + 44


def judd03(n, part):
    _sync()
    return _lamf(
        n, part, 'El espectro subumbral también incapacita: el ECA (2003)', TAG,
        _rel('E · P1219 (reanálisis de la primera entrevista del ECA, cinco sedes de EE. UU., criterios DSM-III)', 'brie07',
             'post03'),
        'Dos síntomas maníacos durante una semana, sin llegar al umbral, ya multiplican por cuatro el uso de servicios y '
        'la conducta suicida.',
        'Reanálisis del ECA (P1219)',
        [('Muestra', '18.252 adultos de hogares de cinco sedes del Epidemiologic Catchment Area, entrevistados con el DIS '
                     'según el DSM-III a comienzos de los años ochenta.'),
         ('Grupos', 'Manía (0,8 %), hipomanía (0,5 %) y síntomas maníacos subumbral (5,1 %): al menos dos síntomas '
                    'durante una semana sin cumplir criterios. Comparados con quien no tiene trastorno alguno.'),
         ('Hallazgo', 'Los tres grupos usan más servicios, cobran más prestaciones y tienen más conducta suicida. La '
                      'hipomanía iguala o supera a la manía en urgencias e intentos (OR 25,1 frente a 14,3).'),
         ('Límites', 'Recuerdo de toda la vida y sin control de la comorbilidad, que los propios autores señalan como '
                     'posible fuente de parte de la discapacidad.'),
         ('Estado', 'Parcial (E4): la asociación es sólida en tamaño, pero no separa el espectro de sus comorbilidades.',
          ESTADO['Parcial'])],
        'Discapacidad por umbral de síntomas maníacos (P1219)', _fig_judd,
        [dict(title='Umbral', pill='E · P1219', body=[
            'Los casos subumbral son cinco veces más que los que cumplen criterios, y su riesgo relativo ya es de 2 a '
            '5 en todos los resultados.']),
         dict(title='Hipomanía', pill='E · P1219', body=[
            'La mayor conducta suicida corresponde a la hipomanía (TB II), aunque la diferencia con la manía no es '
            'significativa.']),
         dict(title='Lectura', pill='I', body=[
            'Las dimensiones del resultado en el TB I, en la p. %d; la discapacidad según el nivel de síntomas, en la '
            'p. %d.' % (pg_new('brie07'), pg_new('mich08'))])],
        'judd03')


# ================================================================== Post et al. 2003, red Stanley (parte I)
_POST = [
    ('Mínimamente enfermos en el año', 32.9, TEAL, [
        (11.2, ('prácticamente', 'bien todo el año')), (10.1, ('solo depresión', 'leve')),
        (7.0, ('enfermo el primer', 'tercio, luego bien')), (4.6, ('solo', 'hipomanía leve'))]),
    ('Enfermos de forma intermitente', 40.7, OCHRE, [
        (19.0, ('depresiones con', 'hipomanías')), (10.1, ('depresiones', 'con manías')),
        (5.8, ('solo', 'depresiones')), (5.8, ('solo', 'manías'))]),
    ('Enfermos tres cuartas partes del año o más', 26.4, RED, [
        (9.3, ('ciclación rápida,', 'predominio depresivo')), (6.6, ('ultrarrápidos', 'y ultradianos')),
        (6.6, ('depresión', 'crónica')), (3.9, ('predominio', 'maníaco'))])]


def _fig_post(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Patrón de un año de calificación diaria (NIMH-LCM) en 258 ambulatorios tratados')
    k = (x1 - x0) / 41.0
    y = t0 + 30
    for title, tot, col, segs in _POST:
        it.append(text(x0, y, title, 'Roboto-Bold', 9.0, col))
        _rtext(it, x0 + tot * k, y, _f(tot, 1) + ' %', 'Roboto-Bold', 9.0, col)
        y += 8
        x = x0
        for j, (v, lab) in enumerate(segs):
            w = v * k
            f = _mix(col, (0.95, 0.7, 0.5, 0.32)[j])
            it.append(rect_top(x + 0.5, y, x + w - 0.5, y + 20, 1, fill=f, stroke=col, lw=0.5))
            ctext(it, x + w / 2, y + 13.5, _f(v, 1), 'Roboto-Bold', 8.4, WHITE if j < 2 else INK)
            ctext(it, x + w / 2, y + 31, lab[0], 'Roboto-Regular', 7.4, INK)
            ctext(it, x + w / 2, y + 40, lab[1], 'Roboto-Regular', 7.4, INK)
            x += w
        y += 66
    # días por año
    it.append(text(x0, y, 'Días de síntomas por paciente y año, con tratamiento activo', 'Roboto-Bold', 9.0, NAVY))
    y += 8
    D = _scale(x0, x1, 0, 365)
    it.append(rect_top(D(0), y, D(40), y + 16, 1, fill=RED, stroke=RED, lw=0.4))
    it.append(rect_top(D(40), y, D(161), y + 16, 1, fill=BLUE, stroke=BLUE, lw=0.4))
    it.append(rect_top(D(161), y, D(365), y + 16, 1, fill=NOTEFILL, stroke=LINE, lw=0.4))
    ctext(it, (D(0) + D(40)) / 2, y + 11.5, '40', 'Roboto-Bold', 8.4, WHITE)
    ctext(it, (D(40) + D(161)) / 2, y + 11.5, '121 días de depresión', 'Roboto-Bold', 8.4, WHITE)
    ctext(it, (D(161) + D(365)) / 2, y + 11.5, 'resto del año', 'Roboto-Regular', 8.2, GRAY)
    it.append(text(x0, y + 28, 'Hipomanía o manía: 40 días. La depresión residual triplica a la hipomanía y la manía.',
                   'Roboto-Regular', 7.8, GRAY))
    y += 46
    it.append(text(x0, y, 'Tratamiento recibido (media de 4,1 fármacos)', 'Roboto-Bold', 9.0, NAVY))
    x = x0
    for lab, v in (('eutimizantes', 97), ('antidepresivos', 53), ('benzodiacepinas', 49), ('atípicos', 21),
                   ('típicos', 17)):
        s = '%s %d %%' % (lab, v)
        w = sw(s, 'Roboto-Medium', 8.2) + 14
        it.append(rect_top(x, y + 7, x + w, y + 23, 8, fill=INFOFILL, stroke=BLUE, lw=0.5))
        it.append(text(x + 7, y + 18.5, s, 'Roboto-Medium', 8.2, NAVY))
        x += w + 8
    return y + 26


def post03(n, part):
    _sync()
    return _lamf(
        n, part, 'Un año de curso tratado en la red Stanley (2003)', TAG,
        _rel('E · P1220 (revisión de los hallazgos de la Stanley Foundation Bipolar Network: 4 sedes en EE. UU. y 3 en '
             'Europa)', 'judd03', 'gran13'),
        'Con tratamiento intensivo, solo uno de cada nueve pacientes pasa el año prácticamente bien, y uno de cada '
        'cuatro está enfermo la mayor parte del tiempo.',
        'Revisión de la red Stanley (P1220)',
        [('Muestra', 'Los primeros 258 ambulatorios con calificación diaria prospectiva durante 12 meses; el 76 % con TB '
                     'I; excluido el abuso activo de sustancias que exigiera otro tratamiento.'),
         ('Carga', 'Media de 40 días de hipomanía o manía y 121 de depresión al año, pese a eutimizantes en el 97 %. '
                   'La depresión, no la manía, es el problema principal a largo plazo.'),
         ('Antidepresivos', 'Viraje en el 12,6 % (manía) y otro 12,6 % (hipomanía) en la fase aguda de 10 semanas; '
                            'solo el 19,2 % completó el año de continuación.'),
         ('Cifras', 'El texto da 40,3 % de intermitentes, 9,7 % con manías y 7 % de depresión crónica; la figura de '
                    'origen, 40,7 %, 10,1 % y 6,6 %. Se muestran las de la figura, que suman 100.'),
         ('Estado', 'Apoyada (E4): coincide con la morbilidad depresiva residual de los seguimientos de Judd.',
          ESTADO['Apoyada'])],
        'Distribución de los patrones anuales (P1220)', _fig_post,
        [dict(title='Resistencia', pill='E · P1220', body=[
            'Los autores atribuyen el mal curso a una muestra académica muy comórbida y piden diagnóstico e '
            'intervención mucho más tempranos.']),
         dict(title='Adversidad', pill='E · P1220', body=[
            'El abuso físico y sexual en la infancia se asocia a inicio más temprano y más intentos de suicidio '
            '(57,4 % con ambos frente a 25 % sin ninguno).']),
         dict(title='Lectura', pill='I', body=[
            'El método del life chart de la red, en la p. %d; la pensión de incapacidad en PREBIS, en la p. %d.'
            % (pg_new('leve01'), pg_new('gran13'))])],
        'post03')


# ================================================================== Grande et al. 2013, PREBIS
def _fig_gran(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Quién cobra la pensión por incapacidad grave: OR ajustada (IC 95 %, escala logarítmica)')
    g0, g1 = x0 + 200, x1 - 96
    X = _logx(g0, g1, 0.8, 8)
    rows = [('Comorbilidad del eje II', 2.94, 1.26, 6.86), ('Sin pareja estable', 2.44, 1.34, 4.44),
            ('Cada episodio maníaco previo', 1.21, 1.10, 1.34), ('Cada año de edad', 1.08, 1.05, 1.12)]
    y = t0 + 24
    yt = y
    for v in (1, 2, 4, 8):
        it.append(line_top(X(v), yt + 18, X(v), yt + 186, stroke=LINE if v != 1 else GRAY, lw=0.5 if v != 1 else 0.9))
    it.append(text(x0, y + 10, 'Regresión logística (101 con pensión frente a 226 con empleo)', 'Roboto-Bold', 8.8,
                   NAVY))
    y += 18
    for lab, v, lo, hi in rows:
        y += 26
        _rtext(it, g0 - 12, y + 3, lab, 'Roboto-Regular', 9.0, INK)
        _whisk(it, X, y, lo, hi, PURPLE)
        it.append(rect_top(X(v) - 5, y - 5, X(v) + 5, y + 5, 0, fill=PURPLE, stroke=PURPLE, lw=0.5))
        it.append(text(g1 + 8, y + 3, '%s (%s–%s)' % (_f(v), _f(lo), _f(hi)), 'Roboto-Regular', 8.2, INK))
    y += 30
    it.append(text(x0, y, 'Seguimiento a un año (Cox)', 'Roboto-Bold', 8.8, NAVY))
    y += 20
    _rtext(it, g0 - 12, y + 3, 'Recurrencia, pensión frente a empleo', 'Roboto-Regular', 9.0, INK)
    _whisk(it, X, y, 1.23, 2.97, RED)
    dot(it, X(1.91), y, 5.5, RED)
    it.append(text(g1 + 8, y + 3, 'HR 1,91 (1,23–2,97)', 'Roboto-Regular', 8.2, INK))
    yb = yt + 186
    for v in (1, 2, 4, 8):
        ctext(it, X(v), yb + 11, str(v), 'Roboto-Regular', 7.8, GRAY)
    # línea de tiempo
    y = yb + 34
    it.append(text(x0, y, 'Meses hasta que recae el 25 % de cada grupo', 'Roboto-Bold', 8.8, NAVY))
    T = _scale(x0 + 200, x1 - 70, 0, 14)
    for lab, m, col, rec, yy in (('con pensión', 6.08, RED, '35,6 % recayó en el año', y + 22),
                                 ('con empleo', 13.08, TEAL, '19,9 % recayó en el año', y + 46)):
        _rtext(it, T(0) - 10, yy + 3, '%s · %s' % (lab, rec), 'Roboto-Medium', 8.4, col)
        it.append(rect_top(T(0), yy - 4, T(m), yy + 4, 2, fill=_mix(col, 0.35), stroke=col, lw=0.5))
        dot(it, T(m), yy, 4.5, col)
        it.append(text(T(m) + 8, yy + 3, '%s meses' % _f(m), 'Roboto-Regular', 8.0, INK))
    ya = y + 60
    it.append(line_top(T(0), ya, T(14), ya, stroke=GRAY, lw=0.6))
    for v in (0, 2, 4, 6, 8, 10, 12, 14):
        ctext(it, T(v), ya + 11, str(v), 'Roboto-Regular', 7.8, GRAY)
    return ya + 14


def gran13(n, part):
    _sync()
    return _lamf(
        n, part, 'Incapacidad laboral y recurrencia: PREBIS (2013)', TAG,
        _rel('E · P1221 (cohorte española PREBIS, 69 centros, 2007–2009, un año de seguimiento)', 'post03', 'sing05'),
        'La pensión por incapacidad grave se asocia a un trastorno de la personalidad, a vivir sin pareja, a más manías '
        'previas y a recaer antes.',
        'Estudio PREBIS (P1221)',
        [('Muestra', '327 pacientes con TB I o II considerados eutímicos, de los 593 de PREBIS: 226 con empleo y 101 con '
                     'pensión por incapacidad grave. Promotor: AstraZeneca (NCT00690859).'),
         ('Perfil', 'Los pensionistas tenían más edad (49 frente a 41 años) y más episodios (14,5 frente a 7,8). Un '
                    'tercio de cada grupo estaba en síntomas subsindrómicos, no en eutimia plena.'),
         ('Recaídas', 'Recayó el 35,6 % de los pensionistas y el 19,9 % de los empleados, sin diferencia en la '
                      'polaridad de la recaída.'),
         ('Errata', 'El texto da para los 6,08 meses el IC de la edad (1,05–1,12); el resumen da 4,44–11,77.'),
         ('Estado', 'Parcial (E4): asociación sin dirección causal; la pensión puede ser causa y efecto del mal curso.',
          ESTADO['Parcial'])],
        'Predictores de la pensión y tiempo a la recaída (P1221)', _fig_gran,
        [dict(title='Manías', pill='E · P1221', body=[
            'Cada episodio maníaco previo suma un 21 % de probabilidad de pensión; los depresivos no entraron en el '
            'modelo final.']),
         dict(title='Pareja', pill='E · P1221', body=[
            'Vivir sin pareja estable duplica la probabilidad de pensión; los autores lo leen como pérdida de apoyo '
            'social.']),
         dict(title='Lectura', pill='I', body=[
            'Empleo, estudios e ingresos en otros estudios, en la p. %d; la calidad de vida con dependencia de '
            'sustancias, en la p. %d.' % (pg_new('socload'), pg_new('sing05'))])],
        'gran13')


# ================================================================== Singh et al. 2005, calidad de vida y sustancias
_SING_DOM = ['Física', 'Psicológica', 'Relaciones\nsociales', 'Entorno', 'Bienestar\ngeneral', 'Total']
_SING_NC = [27.92, 22.50, 11.77, 28.75, 7.57, 98.32]
_SING = [('TB con dependencia (dual)', RED, [22.80, 18.80, 8.65, 26.07, 6.77, 83.10]),
         ('Dependencia sola', OCHRE, [24.62, 20.27, 11.05, 27.42, 7.17, 90.55]),
         ('TB solo, eutímico', TEAL, [25.02, 22.90, 11.32, 28.75, 7.42, 95.42])]


def _fig_sing(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'WHOQOL-BREF por dominio, en porcentaje de la media de los controles sanos (4 grupos de 40)')
    g0, g1 = x0 + 46, x1 - 128
    Y = _scale(t0 + 268, t0 + 34, 70, 105)
    for v in (70, 75, 80, 85, 90, 95, 100, 105):
        it.append(line_top(g0, Y(v), g1, Y(v), stroke=GRAY if v == 100 else LINE, lw=0.9 if v == 100 else 0.5))
        _rtext(it, g0 - 6, Y(v) + 3, '%d' % v, 'Roboto-Regular', 7.8, GRAY)
    it.append(text(g1 + 6, Y(100) + 3, 'controles = 100', 'Roboto-Medium', 8.2, GRAY))
    step = (g1 - g0) / (len(_SING_DOM) - 0.4)
    xs = [g0 + step * (k + 0.3) for k in range(len(_SING_DOM))]
    for k, lab in enumerate(_SING_DOM):
        for j, ln in enumerate(lab.split('\n')):
            ctext(it, xs[k], Y(70) + 14 + j * 10, ln, 'Roboto-Medium' if k == 5 else 'Roboto-Regular', 8.2, INK)
    it.append(line_top(xs[5] - step / 2, Y(105), xs[5] - step / 2, Y(70), stroke=LINE, lw=0.6, dash=[2, 2]))
    for name, col, vals in _SING:
        pts = [(xs[k], Y(100.0 * v / _SING_NC[k])) for k, v in enumerate(vals)]
        for k in range(4):
            it.append(line_top(pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], stroke=col, lw=1.6))
        for k, (px, py) in enumerate(pts):
            dot(it, px, py, 4.2, col)
        it.append(text(pts[5][0] + 10, pts[5][1] + 3, name, 'Roboto-Medium', 8.2, col))
    y = Y(70) + 40
    it.append(text(x0, y, 'Puntuación total (media y DE)', 'Roboto-Bold', 8.8, NAVY))
    x = x0
    for lab, s, col in (('dual', '83,1 ± 6,6', RED), ('dependencia', '90,6 ± 16,6', OCHRE),
                        ('TB', '95,4 ± 15,5', TEAL), ('controles', '98,3 ± 17,9', GRAY)):
        it.append(text(x, y + 16, s, 'Roboto-Bold', 9.4, col))
        it.append(text(x, y + 27, lab, 'Roboto-Regular', 7.6, GRAY))
        x += 82
    hx = x0 + 340
    it.append(text(hx, y, 'Dependencia y calidad de vida (r)', 'Roboto-Bold', 8.8, NAVY))
    for k, s in enumerate(('gravedad alcohólica (SADQ) y total: −0,44',
                           'gravedad alcohólica y dominio psicológico: −0,52',
                           'días de consumo y bienestar general: −0,31')):
        it.append(text(hx, y + 14 + k * 11, s, 'Roboto-Regular', 7.8, INK))
    return y + 46


def sing05(n, part):
    _sync()
    return _lamf(
        n, part, 'Calidad de vida con TB y dependencia de sustancias (2005)', TAG,
        _rel('E · P1222 (estudio transversal de Chandigarh, India: cuatro grupos de 40, WHOQOL-BREF en hindi)', 'gran13',
             'icic17'),
        'El diagnóstico dual resta calidad de vida en todos los dominios, sobre todo en las relaciones sociales; el TB '
        'eutímico solo apenas se separa de los controles.',
        'Diagnóstico dual en Chandigarh (P1222)',
        [('Grupos', 'TB eutímico con dependencia de sustancias, TB solo, dependencia sola y controles sanos, 40 en cada '
                    'uno. Los grupos con dependencia eran todos varones; la sustancia principal, el alcohol.'),
         ('Hallazgo', 'El grupo dual puntúa menos que todos los demás en el total y en los cuatro dominios. El '
                      'bienestar general (dos ítems) no difiere entre grupos.'),
         ('Correlatos', 'A más gravedad de la dependencia alcohólica, peor calidad de vida total y psicológica.'),
         ('Cálculo', 'Los porcentajes respecto a los controles los calcula el atlas a partir de las medias publicadas.'),
         ('Estado', 'Parcial (E4): muestra pequeña y de un solo centro, con grupos que difieren en sexo.',
          ESTADO['Parcial'])],
        'Perfil de calidad de vida por grupo (P1222)', _fig_sing,
        [dict(title='Social', pill='E · P1222', body=[
            'El dominio de relaciones sociales es el más dañado en el grupo dual: tres cuartas partes del valor de los '
            'controles.']),
         dict(title='Eutimia', pill='E · P1222', body=[
            'El TB eutímico sin consumo queda entre el 90 y el 102 % de los controles en todos los dominios.']),
         dict(title='Lectura', pill='I', body=[
            'El tabaco y la carga física en FACE-BD, en la p. %d; la pensión de incapacidad, en la p. %d.'
            % (pg_new('icic17'), pg_new('gran13'))])],
        'sing05')


# ================================================================== Icick et al. 2017, tabaco en FACE-BD
_ICI = [('Cualquier TUS', 12, 31, 44), ('Alcohol', 6, 21, 26), ('Cannabis', 4, 12, 25),
        ('Otras sustancias', 5, 12, 15), ('Diabetes', 2.3, 8, 2.9), ('Atípico actual', 21, 19, 35)]


def _fig_icick(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Comorbilidad y tratamiento según el hábito tabáquico (FACE-BD, 616 pacientes con TB I o II)')
    y = t0 + 22
    comp = (('nunca fumadores 238 (39 %)', 238, TEAL), ('ex 78 (13 %)', 78, OCHRE),
            ('fumadores actuales 300 (49 %)', 300, RED))
    C = _scale(x0, x1, 0, 616)
    acc = 0
    for lab, v, col in comp:
        it.append(rect_top(C(acc) + 0.5, y, C(acc + v) - 0.5, y + 18, 1, fill=col, stroke=col, lw=0.4))
        ctext(it, (C(acc) + C(acc + v)) / 2, y + 12.5, lab, 'Roboto-Medium', 8.2, WHITE)
        acc += v
    gy0, gy1 = y + 52, y + 262
    V = _scale(gy1, gy0, 0, 50)
    g0 = x0 + 30
    for v in (0, 10, 20, 30, 40, 50):
        it.append(line_top(g0, V(v), x1, V(v), stroke=LINE if v else GRAY, lw=0.5 if v else 0.8))
        _rtext(it, g0 - 6, V(v) + 3, '%d %%' % v, 'Roboto-Regular', 7.6, GRAY)
    slot = (x1 - g0) / len(_ICI)
    bw = 21
    for k, (lab, a, b, c) in enumerate(_ICI):
        cx = g0 + slot * (k + 0.5)
        if k == 4:
            it.append(line_top(g0 + slot * k, gy0 - 8, g0 + slot * k, gy1, stroke=LINE, lw=0.6, dash=[2, 2]))
        for j, (v, col) in enumerate(((a, TEAL), (b, OCHRE), (c, RED))):
            xx = cx + (j - 1.5) * (bw + 3)
            it.append(rect_top(xx, V(v), xx + bw, V(0), 1, fill=col, stroke=col, lw=0.4))
            s = _f(v, 1) if v != int(v) else '%d' % v
            ctext(it, xx + bw / 2, V(v) - 4, s, 'Roboto-Regular', 7.6, col)
        ctext(it, cx, gy1 + 13, lab, 'Roboto-Medium', 8.4, INK)
    ctext(it, g0 + slot * 2, gy0 - 12, 'Trastornos por uso de sustancias en la vida', 'Roboto-Bold', 8.6, NAVY)
    ctext(it, g0 + slot * 5, gy0 - 12, 'Salud física y fármacos', 'Roboto-Bold', 8.6, NAVY)
    y = gy1 + 34
    it.append(text(x0, y, 'Regresión multinomial frente a nunca fumadores (OR ajustada por edad y sexo)', 'Roboto-Bold',
                   8.8, NAVY))
    x = x0
    for s, col in (('TUS: actuales 5,18 · ex 6,32', NAVY), ('TB I: actuales 2,09', RED),
                   ('cintura, por cm: actuales 0,97 · ex 1,03', OCHRE)):
        w = sw(s, 'Roboto-Medium', 8.2) + 14
        it.append(rect_top(x, y + 7, x + w, y + 23, 8, fill=WHITE, stroke=col, lw=0.8))
        it.append(text(x + 7, y + 18.5, s, 'Roboto-Medium', 8.2, col))
        x += w + 8
    return y + 26


def icic17(n, part):
    _sync()
    return _lamf(
        n, part, 'Fumar y la carga física y mental del TB (2017)', TAG,
        _rel('E · P1223 (red francesa de centros expertos FACE-BD, evaluación estandarizada)', 'sing05', 'sanc17'),
        'Fumadores y exfumadores acumulan cinco o seis veces más trastornos por uso de sustancias; el exfumador, además, '
        'más cintura y más diabetes.',
        'Tabaco en FACE-BD (P1223)',
        [('Muestra', '616 pacientes con TB I o II de los centros expertos franceses, clasificados con fiabilidad como '
                     'fumadores actuales, exfumadores o nunca fumadores.'),
         ('Hallazgo', 'Los fumadores actuales tienen más TB I y más TUS; los exfumadores, más TUS y más obesidad '
                      'abdominal (cintura de 99 cm frente a 92 en los nunca fumadores; IMC de 27,9 frente a 25,7).'),
         ('Función', 'El FAST es similar en los tres grupos (20,8 a 22,7); el tabaco no se asocia a peor '
                     'funcionamiento en este corte.'),
         ('Límites', 'Muestra europea blanca, pocos exfumadores, análisis bivariados sin corrección; los IC de las OR '
                     'solo están en el material suplementario. Financiación: Fundación FondaMental.'),
         ('Estado', 'Parcial (E4): transversal; no distingue si el tabaco causa la carga o la acompaña.',
          ESTADO['Parcial'])],
        'Prevalencias por grupo tabáquico (P1223)', _fig_icick,
        [dict(title='Exfumador', pill='E · P1223', body=[
            'Dejar de fumar no borra el riesgo: el exfumador tiene la mayor tasa de TUS y la peor salud metabólica, '
            'quizá por aumento de peso tras el abandono.']),
         dict(title='Atípicos', pill='E · P1223', body=[
            'El 35 % de los fumadores actuales toma un antipsicótico atípico, frente al 19–21 % del resto, en '
            'consonancia con su mayor proporción de TB I.']),
         dict(title='Lectura', pill='I', body=[
            'La calidad de vida con dependencia de sustancias, en la p. %d; cómo tratar el deterioro funcional, en la '
            'p. %d.' % (pg_new('sing05'), pg_new('sanc17'))])],
        'icic17')


# ================================================================== Sánchez-Moreno et al. 2017, tratar la función
_SANC = [('Remisión', 'tras el', 'episodio'), ('Depresión', 'subumbral'), ('Comorbilidad',),
         ('Uso racional', 'de fármacos'), ('Ejercicio', 'físico'), ('Potenciadores', 'cognitivos'),
         ('Remediación', 'cognitiva y', 'funcional'), ('Prevenir el', 'deterioro', 'cognitivo')]


def _fig_sanc(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Pasos para restaurar la cognición y la función (tabla 2 de la revisión)')
    w = (x1 - x0) / 8.0
    base = t0 + 178
    for k, lines in enumerate(_SANC):
        bx0, bx1 = x0 + k * w + 2, x0 + (k + 1) * w - 2
        top = base - k * 17 - 46
        col = TEAL if k < 3 else (BLUE if k < 6 else PURPLE)
        it.append(rect_top(bx0, top, bx1, base, 4, fill=_mix(col, 0.18 + 0.06 * k), stroke=col, lw=0.8))
        ctext(it, (bx0 + bx1) / 2, top + 14, str(k + 1), 'Roboto-Bold', 10.0, col)
        for j, ln in enumerate(lines):
            ctext(it, (bx0 + bx1) / 2, top + 27 + j * 10, ln, 'Roboto-Medium', 7.8, INK)
    ctext(it, x0 + 1.5 * w, base + 13, 'tratar el estado clínico', 'Roboto-Regular', 7.8, TEAL)
    ctext(it, x0 + 4.5 * w, base + 13, 'cuidar el cuerpo y los fármacos', 'Roboto-Regular', 7.8, BLUE)
    ctext(it, x0 + 7 * w, base + 13, 'intervenir y prevenir', 'Roboto-Regular', 7.8, PURPLE)
    y = base + 26
    it.append(rect_top(x0, y, x1, y + 28, 5, fill=NOTEFILL, stroke=OCHRE, lw=0.6))
    it.append(text(x0 + 8, y + 12, 'Prevención (paso 8):', 'Roboto-Bold', 8.2, OCHRE))
    it.append(text(x0 + 8, y + 23, 'fármacos eficaces contra la recaída · psicoeducación · hábitos sanos (dieta, '
                   'ejercicio, sueño, no fumar) · reserva cognitiva', 'Roboto-Regular', 8.0, INK))
    y += 46
    it.append(text(x0, y, 'Magnitud del deterioro funcional en las cohortes que cita', 'Roboto-Bold', 8.8, NAVY))
    P = _scale(x0 + 236, x1 - 40, 0, 100)
    for k, (lab, v, s, col) in enumerate((
            ('McLean-Harvard, 2 años tras el primer ingreso', 57, '57 % sin recuperación funcional', RED),
            ('Red Stanley, varios episodios', 62, '62 % con déficit moderado o grave', RED),
            ('EMBLEM, ~3.500 en manía, año previo', 68, '68 % con gran deterioro laboral (21 % no trabaja)', RED))):
        yy = y + 16 + k * 16
        _rtext(it, P(0) - 8, yy + 3, lab, 'Roboto-Regular', 8.0, INK)
        it.append(rect_top(P(0), yy - 5, P(100), yy + 5, 1, fill=NOTEFILL, stroke=LINE, lw=0.4))
        it.append(rect_top(P(0), yy - 5, P(v), yy + 5, 1, fill=_mix(col, 0.7), stroke=col, lw=0.4))
        it.append(text(P(0) + 5, yy + 3, s, 'Roboto-Medium', 7.8, WHITE))
    y += 72
    it.append(text(x0, y, 'Ensayo de remediación funcional (CIBERSAM, NCT01370668)', 'Roboto-Bold', 8.8, NAVY))
    x = x0
    for s in ('239 eutímicos con FAST ≥ 18', '10 centros', '21 sesiones semanales en grupo',
              'frente a psicoeducación y TAU', 'mejor FAST a 6 meses; se mantiene al año'):
        ww = sw(s, 'Roboto-Medium', 7.8) + 12
        it.append(rect_top(x, y + 6, x + ww, y + 21, 7, fill=INFOFILL, stroke=BLUE, lw=0.5))
        it.append(text(x + 6, y + 17, s, 'Roboto-Medium', 7.8, NAVY))
        x += ww + 5
    return y + 24


def sanc17(n, part):
    _sync()
    return _lamf(
        n, part, 'Tratar el deterioro funcional en el TB (2017)', TAG,
        _rel('E · P1224 (revisión narrativa del programa de trastornos bipolares del Hospital Clínic de Barcelona)',
             'icic17', 'swar24'),
        'La meta pasa de la remisión clínica a la recuperación funcional: primero el estado clínico, después el cuerpo y '
        'los fármacos, al final remediar y prevenir.',
        'Revisión de Barcelona (P1224)',
        [('Medida', 'Recomiendan medir la función con instrumentos específicos, en especial el FAST (24 ítems, más es '
                    'peor), y no solo con escalas globales.'),
         ('Factores', 'Síntomas subdepresivos, déficit cognitivo, número de episodios, comorbilidad y fármacos con carga '
                      'cognitiva figuran entre los predictores de mal funcionamiento.'),
         ('Fármacos', 'Galantamina, donepezilo, memantina, mifepristona, insulina intranasal, pramipexol y EPO tienen '
                      'pruebas limitadas; la N-acetilcisteína no mejoró la cognición.'),
         ('Remediación', 'El ensayo de remediación funcional fue el primero con la función como variable principal; '
                         'un ensayo informático de 12 sesiones en 46 pacientes no mejoró ni cognición ni función.'),
         ('Estado', 'Marco (E6): ordena la intervención; la eficacia descansa en el ensayo de remediación (E3).',
          ESTADO['Marco'])],
        'Escalera terapéutica y carga funcional (P1224)', _fig_sanc,
        [dict(title='TB II', pill='E · P1224', body=[
            'En el TB II, la remediación funcional mejoró el funcionamiento global y redujo los síntomas depresivos '
            'subsindrómicos.']),
         dict(title='Precocidad', pill='E · P1224', body=[
            'Los participantes eran crónicos, de unos 40 años; los autores suponen más margen de mejora en fases '
            'tempranas.']),
         dict(title='Lectura', pill='I', body=[
            'Los ensayos de remediación cognitiva, en la p. %d; predictores de respuesta a la psicoterapia, en la p. '
            '%d.' % (pg_new('straw21'), pg_new('swar24'))])],
        'sanc17')


# ================================================================== Swartz 2024, predictores y moderadores
def _mini(it, x0, t0, x1, t1, title, cross, col1, col2):
    it.append(text(x0, t0, title, 'Roboto-Bold', 9.0, NAVY))
    a0, a1, b0, b1 = x0 + 14, x1 - 74, t0 + 16, t1
    it.append(line_top(a0, b0, a0, b1, stroke=GRAY, lw=0.8))
    it.append(line_top(a0, b1, a1, b1, stroke=GRAY, lw=0.8))
    ctext(it, (a0 + a1) / 2, b1 + 12, 'variable basal (p. ej., atención)', 'Roboto-Regular', 7.8, GRAY)
    it.append(text(a0 + 4, b0 + 6, 'mejoría', 'Roboto-Regular', 7.8, GRAY))
    h = b1 - b0
    if cross:
        l1 = (a0, b1 - 0.25 * h, a1, b0 + 0.15 * h)
        l2 = (a0, b0 + 0.35 * h, a1, b1 - 0.2 * h)
    else:
        l1 = (a0, b0 + 0.25 * h, a1, b1 - 0.35 * h)
        l2 = (a0, b0 + 0.55 * h, a1, b1 - 0.08 * h)
    it.append(line_top(*l1, stroke=col1, lw=2.0))
    it.append(line_top(*l2, stroke=col2, lw=2.0))
    it.append(text(a1 + 6, l1[3] + 3, 'IPSRT', 'Roboto-Medium', 8.2, col1))
    it.append(text(a1 + 6, l2[3] + 3, 'IPSRT + RC', 'Roboto-Medium', 8.2, col2))


def _fig_swartz(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Qué distingue un predictor de un moderador, y qué halló el análisis secundario comentado')
    mid = (x0 + x1) / 2
    _mini(it, x0, t0 + 24, mid - 10, t0 + 128, 'Predictor: misma pendiente en ambas ramas', False, TEAL, PURPLE)
    _mini(it, mid + 10, t0 + 24, x1, t0 + 128, 'Moderador: la rama cambia el efecto', True, TEAL, PURPLE)
    y = t0 + 162
    it.append(rect_top(x0, y, x1, y + 30, 5, fill=INFOFILL, stroke=BLUE, lw=0.6))
    it.append(text(x0 + 8, y + 12, 'Groves et al. 2024: 58 pacientes (36 TB, 22 TDM) del ECA de IPSRT frente a IPSRT + '
                   'remediación cognitiva', 'Roboto-Medium', 8.2, NAVY))
    it.append(text(x0 + 8, y + 24, 'Puntuaciones basales convertidas a z con controles sanos y ajustadas por variables '
                   'demográficas y clínicas', 'Roboto-Regular', 8.0, INK))
    y += 48
    rows = [('found', 'Atención y función ejecutiva basales peores', 'menor cambio en la carga acumulada de síntomas'),
            ('found', 'Más gravedad afectiva basal', 'más mejoría del ánimo (más margen de mejora)'),
            ('none', 'Cognición objetiva basal', 'sin relación con la función final'),
            ('none', 'Cognición subjetiva basal', 'sin relación con el cambio afectivo'),
            ('na', 'Moderadores (rama × variable)', 'no evaluables: potencia insuficiente')]
    for kind, a, b in rows:
        if kind == 'found':
            dot(it, x0 + 6, y - 3, 4.6, TEAL)
        elif kind == 'none':
            _mark(it, x0 + 6, y - 3, GRAY, False, 4.2)
        else:
            it.append(rect_top(x0 + 2, y - 7, x0 + 10, y + 1, 1, fill=LINE, stroke=GRAY, lw=0.5))
        it.append(text(x0 + 18, y, a, 'Roboto-Medium', 8.6, INK))
        it.append(text(mid + 6, y, b, 'Roboto-Regular', 8.6, INK))
        it.append(line_top(x0, y + 6, x1, y + 6, stroke=LINE, lw=0.4))
        y += 19
    y += 6
    _legend(it, x0, y, [('hallado', TEAL, 'dot'), ('no hallado', GRAY, 'open'), ('no evaluable', LINE, 'sq')], 8.0)
    return y + 4


def swar24(n, part):
    _sync()
    return _lamf(
        n, part, 'Qué funciona y para quién: predictores de la psicoterapia (2024)', TAG,
        _rel('E · P1225 (comentario editorial sobre el análisis secundario de Groves et al., Bipolar Disorders, 2024)',
             'sanc17', 'grov23'),
        'Un predictor anticipa el resultado con cualquier tratamiento; un moderador indica qué tratamiento elegir. Con '
        'muestras pequeñas solo se alcanzan los primeros.',
        'Comentario de Swartz (P1225)',
        [('Contexto', 'La búsqueda de predictores y moderadores de la psicoterapia es el «santo grial» del campo; la '
                      'heterogeneidad de los trastornos y la falta de muestras grandes la frenan.'),
         ('Ensayo', 'El ECA original (Douglas et al., 2022) halló que añadir remediación cognitiva a la IPSRT '
                    'empeoraba la depresión y la función al año; se cerró antes de tiempo y con poca potencia.'),
         ('Atención', 'Peor atención basal predijo menos cambio: puede reflejar un control cortical descendente '
                      'deficitario o dificultad para seguir una terapia de varios pasos.'),
         ('Gravedad', 'Que más gravedad prediga más mejoría contradice otros estudios en depresión mayor, aunque no '
                      'todos.'),
         ('Estado', 'Marco (E6): comentario de experta; los hallazgos que discute son E4 (análisis secundario).',
          ESTADO['Marco'])],
        'Predictor frente a moderador (P1225)', _fig_swartz,
        [dict(title='Componentes', pill='E · P1225', body=[
            'La IPSRT combina terapia interpersonal y regulación de ritmos sociales: cada componente puede exigir '
            'capacidades cognitivas distintas.']),
         dict(title='Clínica', pill='E · P1225', body=[
            'El déficit atencional puede orientar la elección de una terapia menos exigente en pasos.']),
         dict(title='Lectura', pill='I', body=[
            'El ensayo CRiB de remediación, en la p. %d; la introspección y sus correlatos, en la p. %d.'
            % (pg_new('straw21'), pg_new('grov23'))])],
        'swar24')


# ================================================================== Grover et al. 2023, introspección en BiD-CoIN
_GROV = [
    ('Edad de inicio', (-0.008, 0.82), (0.064, 0.07), (-0.005, 0.88)),
    ('Duración de la enfermedad', (-0.026, 0.46), (0.006, 0.86), (0.008, 0.82)),
    ('Tiempo en episodios', (0.14, 0.0005), (-0.054, 0.13), (-0.035, 0.32)),
    ('Episodios en la vida', (0.138, 0.0005), (-0.094, 0.009), (-0.086, 0.017)),
    ('Episodios por año de enfermedad', (0.149, 0.0005), (-0.090, 0.009), (-0.077, 0.033)),
    ('Duración de la remisión actual', (-0.191, 0.0005), (-0.080, 0.026), (-0.138, 0.0005)),
    ('Episodios depresivos por año', (0.182, 0.0005), (0.042, 0.24), (0.024, 0.50)),
    ('Tiempo en depresión', (0.149, 0.0005), (0.174, 0.0005), (0.027, 0.44)),
    ('Gravedad media de la depresión', (0.054, 0.13), (0.043, 0.233), (-0.046, 0.20)),
    ('Morbilidad afectiva depresiva', (0.232, 0.0005), (0.088, 0.015), (0.050, 0.16)),
    ('Episodios maníacos por año', (0.128, 0.0005), (-0.115, 0.001), (-0.075, 0.037)),
    ('Tiempo en manía, hipomanía o mixto', (-0.023, 0.53), (0.216, 0.0005), (0.143, 0.0005)),
    ('Gravedad media de la manía', (0.083, 0.021), (0.011, 0.76), (-0.095, 0.008)),
    ('HDRS residual', (0.187, 0.0005), (0.44, 0.0005), (0.323, 0.0005)),
    ('YMRS residual', (0.145, 0.0005), (0.33, 0.0005), (0.520, 0.0005)),
    ('Queja cognitiva (COBRA)', (0.260, 0.0005), (0.19, 0.0005), (0.194, 0.0005)),
    ('Discapacidad (IDEAS)', (0.476, 0.0005), (0.147, 0.0005), (0.194, 0.0005))]


def _rho_fill(r):
    t = min(abs(r) / 0.5, 1.0)
    return _mix(RED if r > 0 else BLUE, 0.08 + 0.82 * t)


def _fig_grover(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Peor introspección y curso: rho de Spearman (773 pacientes en remisión, 14 centros)')
    m0 = x0 + 184
    cw, rh = 52, 16.6
    y = t0 + 34
    for j, lab in enumerate(('ISAD-17', 'ítem HDRS', 'ítem YMRS')):
        ctext(it, m0 + cw * (j + 0.5), y - 6, lab, 'Roboto-Bold', 8.4, NAVY)
    for lab, *cells in _GROV:
        _rtext(it, m0 - 8, y + rh / 2 + 3, lab, 'Roboto-Regular', 8.2, INK)
        for j, (r, p) in enumerate(cells):
            cx0 = m0 + cw * j
            sig = p <= 0.002
            it.append(rect_top(cx0 + 1, y + 1, cx0 + cw - 1, y + rh - 1, 1, fill=_rho_fill(r),
                               stroke=INK if sig else WHITE, lw=1.0 if sig else 0.3))
            col = WHITE if abs(r) >= 0.3 else INK
            ctext(it, cx0 + cw / 2, y + rh / 2 + 3, _f(r), 'Roboto-Bold' if sig else 'Roboto-Regular', 7.6, col)
        y += rh
    it.append(text(x0, y + 14, 'Recuadro: p ≤ 0,002 (umbral corregido de los autores). Rojo: a más valor, peor '
                   'introspección.', 'Roboto-Regular', 7.6, GRAY))
    # distribuciones de los ítems
    s0 = m0 + cw * 3 + 34
    ctext(it, (s0 + x1) / 2, t0 + 28, 'Respuesta al ítem de introspección', 'Roboto-Bold', 8.4, NAVY)
    hb0, hb1 = t0 + 44, t0 + 300
    H = _scale(hb0, hb1, 0, 100)
    for k, (name, parts) in enumerate((
            ('HDRS', [(72.2, 'sin pérdida'), (26.0, 'parcial o dudosa'), (1.8, 'pérdida')]),
            ('YMRS', [(70.5, 'se sabe enfermo'), (23.8, 'posiblemente'), (3.4, 'cambio, niega'),
                      (0.9, 'posible cambio, niega'), (1.4, 'niega todo cambio')]))):
        bx0 = s0 + k * 98
        bx1 = bx0 + 26
        ctext(it, (bx0 + bx1) / 2, hb1 + 12, name, 'Roboto-Bold', 8.4, NAVY)
        acc = 0
        last = -99
        for j, (v, lab) in enumerate(parts):
            f = _mix(PURPLE, (0.15, 0.45, 0.75, 0.9, 1.0)[j])
            it.append(rect_top(bx0, H(acc), bx1, H(acc + v), 0, fill=f, stroke=PURPLE, lw=0.4))
            mid = (H(acc) + H(acc + v)) / 2
            ly = max(mid + 3, last + 10)
            it.append(text(bx1 + 4, ly, '%s %%' % _f(v, 1), 'Roboto-Bold', 7.4, INK))
            it.append(text(bx1 + 4, ly + 8.5, lab, 'Roboto-Regular', 6.9, GRAY))
            last = ly + 9
            acc += v
    return max(y + 18, hb1 + 16)


def grov23(n, part):
    _sync()
    return _lamf(
        n, part, 'La introspección en remisión y sus correlatos (2023)', TAG,
        _rel('E · P1226 (estudio multicéntrico BiD-CoIN, India: TB con al menos 10 años de evolución, en remisión)',
             'swar24', 'brie07'),
        'Cuánto falta la introspección depende de la escala; en todas ellas, se asocia a más síntomas residuales, más '
        'queja cognitiva y más discapacidad.',
        'Estudio BiD-CoIN (P1226)',
        [('Muestra', '773 pacientes de 14 centros, edad media de 45,7 años, 19 años de enfermedad, en remisión clínica '
                     '(HDRS y YMRS ≤ 7). El 65,7 % tenía empleo remunerado.'),
         ('Medidas', 'ISAD de 17 ítems (desdoblada en 29), ítem 17 de la HDRS e ítem 11 de la YMRS; COBRA para la queja '
                     'cognitiva e IDEAS para la discapacidad. Umbral de p de 0,002 por 28 comparaciones.'),
         ('Curso', 'Con la ISAD, peor introspección cuanto más episodios, más morbilidad depresiva y menos remisión; '
                   'con los ítems de la HDRS y la YMRS, las asociaciones de curso cambian o desaparecen.'),
         ('Aviso', 'El texto dice que con la HDRS más episodios maníacos se asocian a peor introspección, pero su tabla '
                   'da rho −0,115: más episodios, mejor introspección.'),
         ('Estado', 'Parcial (E4): transversal; la correlación con los totales de HDRS y YMRS es en parte circular, porque '
                    'el ítem forma parte de la escala.', ESTADO['Parcial'])],
        'Correlaciones y distribución de la introspección (P1226)', _fig_grover,
        [dict(title='Escala', pill='E · P1226', body=[
            'Una escala específica de trastornos afectivos (ISAD) capta asociaciones de curso que los ítems sueltos de '
            'la HDRS y la YMRS no captan.']),
         dict(title='Discapacidad', pill='E · P1226', body=[
            'La discapacidad es el correlato más fuerte de la ISAD (rho 0,48): la falta de introspección acompaña al '
            'peor funcionamiento.']),
         dict(title='Lectura', pill='I', body=[
            'Las dimensiones del resultado, en la p. %d; la polaridad predominante en la misma cohorte india, en la p. '
            '%d.' % (pg_new('brie07'), pg_new('polcohorts'))])],
        'grov23')


for _f2 in (brie07, judd03, post03, gran13, sing05, icic17, sanc17, swar24, grov23):
    _f2.nofix = True

PLACE = [('6', 'zahn25', brie07), ('6', 'brie07', judd03), ('6', 'judd03', post03), ('6', 'post03', gran13),
         ('6', 'gran13', sing05), ('6', 'sing05', icic17), ('6', 'icic17', sanc17), ('6', 'sanc17', swar24),
         ('6', 'swar24', grov23)]
