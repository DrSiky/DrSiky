"""Atlas v5.15 · bipolaridad juvenil: el diagnóstico en la práctica y su experiencia subjetiva (P1377–P1381, L30).

Dos láminas en el cap. 9, tras la historia del DMDD (dmddhist):

1. dxyouth23: la propuesta de Malhi, Jadidi y Bell (P1377, 2023), las tendencias diagnósticas tras el DSM-5 (P1379, 2020;
   P1380, 2022), la red de síntomas de Weintraub (P1378, 2020) y la solución de la CIE-11 para la irritabilidad crónica
   (P1381, 2017). Figura según el dato: líneas por año (tabla 1 de P1379) y fuerza de los nodos centrales (P1378).
2. pdm3bp: la bipolaridad juvenil en la tercera edición del manual psicodinámico (L30, 2026): dónde la trata por etapas
   vitales, la experiencia subjetiva que describe en la infancia y en la adolescencia y su lectura de la manía. Señala una
   errata del propio manual (p. 302) sin reproducirla.

El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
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
    return ('%.*f' % (d, v)).replace('.', ',')


# ================================================================== diagnóstico juvenil en la práctica
LE20 = [  # tabla 1 de P1379: % de la cohorte anual con el diagnóstico solo (2012–2017)
    ('DMDD', RED, [0.06, 0.08, 0.10, 0.23, 0.51, 0.67]),
    ('Ánimo no especificado', OCHRE, [1.25, 1.29, 1.36, 1.15, 0.67, 0.55]),
    ('TB', BLUE, [0.34, 0.32, 0.26, 0.25, 0.26, 0.23]),
    ('No especificado + TB', GRAY, [0.17, 0.17, 0.16, 0.14, 0.07, 0.06]),
]


def _fig_dxyouth(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Diagnósticos en Medicaid de Kentucky, menores de 18 años, 2012–2017 (P1379)')
    lx, rx = x0 + 44, x1 - 150
    top, bot = t0 + 36, t0 + 142
    vmax = 1.5

    def X(yr):
        return lx + (yr - 2012) / 5.0 * (rx - lx)

    def Y(v):
        return bot - v / vmax * (bot - top)
    for v in (0.0, 0.5, 1.0, 1.5):
        it.append(line_top(lx, Y(v), rx, Y(v), stroke=LINE, lw=0.5))
        it.append(text(lx - 28, Y(v) + 3, _f(v, 1) + ' %', 'Roboto-Regular', 7.8, GRAY))
    for yr in range(2012, 2018):
        ctext(it, X(yr), bot + 13, str(yr), 'Roboto-Regular', 8.2, GRAY)
    for yr, lab in ((2013.37, 'DSM-5, mayo de 2013'), (2015.75, 'CIE-10-MC, octubre de 2015')):
        it.append(line_top(X(yr), top - 16, X(yr), bot, stroke=_mix(NAVY, 0.45), lw=0.8, dash=[3, 2]))
        it.append(text(X(yr) + 4, top - 8, lab, 'Roboto-Regular', 7.6, NAVY))
    ends = []
    for lab, col, vals in LE20:
        for k in range(5):
            it.append(line_top(X(2012 + k), Y(vals[k]), X(2013 + k), Y(vals[k + 1]), stroke=col, lw=2.0))
        for k, v in enumerate(vals):
            dot(it, X(2012 + k), Y(v), 3.0, col)
        ends.append([Y(vals[-1]), lab, col, vals[0], vals[-1]])
    ends.sort()
    for k in range(1, len(ends)):              # separa las etiquetas finales
        if ends[k][0] - ends[k - 1][0] < 12:
            ends[k][0] = ends[k - 1][0] + 12
    for yy, lab, col, a, b in ends:
        it.append(text(rx + 10, yy + 3, '%s  del %s al %s %%' % (lab, _f(a), _f(b)), 'Roboto-Medium', 7.9, col))
    _para(it, x0, bot + 30, 'Porcentaje de cada cohorte anual (470.918 a 535.814 menores) con el diagnóstico solo (tabla 1). '
          'El negativista desafiante subió del 1,84 al 2,14 %.', x1 - x0, size=8.0, col=GRAY)
    # red de síntomas
    y = bot + 66
    _head(it, x0, y, 'Síntomas más centrales en 272 adolescentes con TB o en alto riesgo: fuerza, z (P1378, 2020)')
    rows = [('Ánimo deprimido', 2.0, BLUE), ('Fatiga', 1.8, BLUE), ('Hiperactividad motora', 1.4, RED),
            ('Pensamiento acelerado o fuga de ideas', 1.3, RED), ('Euforia', 0.8, RED)]
    a0, a1 = x0 + 230, x0 + 470

    def Z(v):
        return a0 + v / 2.0 * (a1 - a0)
    y += 18
    for k, (lab, v, col) in enumerate(rows):
        yy = y + k * 16
        it.append(text(x0 + 4, yy + 3, lab, 'Roboto-Regular', 8.4, INK))
        it.append(line_top(a0, yy, Z(v), yy, stroke=_mix(col, 0.6), lw=1.6))
        dot(it, Z(v), yy, 4.2, col)
        it.append(text(Z(v) + 9, yy + 3, _f(v, 1), 'Roboto-Medium', 8.2, col))
    it.append(text(a1 + 44, y + 3, 'azul: polo depresivo', 'Roboto-Regular', 7.6, BLUE))
    it.append(text(a1 + 44, y + 15, 'rojo: polo maníaco', 'Roboto-Regular', 7.6, RED))
    it.append(text(a1 + 44, y + 27, 'estabilidad de la fuerza:', 'Roboto-Regular', 7.6, GRAY))
    it.append(text(a1 + 44, y + 39, 'CS 0,52 (buena)', 'Roboto-Regular', 7.6, GRAY))
    # puente
    y += 5 * 16 + 4
    bw = 150
    _box(it, x0, y, x0 + bw, y + 30, ['Polo depresivo', 'una comunidad'], _mix(BLUE, 0.08), BLUE, 8.2)
    mx = (x0 + x1 - bw) / 2 - 20
    _box(it, mx, y, mx + bw + 40, y + 30, ['Labilidad e irritabilidad', 'síntomas puente'], _mix(PURPLE, 0.10), PURPLE, 8.2)
    _box(it, x1 - bw, y, x1, y + 30, ['Polo maníaco', 'tres comunidades'], _mix(RED, 0.08), RED, 8.2)
    arrow(it, mx - 3, y + 15, x0 + bw + 3, y + 15, color=GRAY, lw=1.1, head=5.5)
    arrow(it, mx + bw + 43, y + 15, x1 - bw - 3, y + 15, color=GRAY, lw=1.1, head=5.5)
    _para(it, x0, y + 44, 'La cercanía y la intermediación, que señalan los puentes, fueron inestables (CS 0,05): el papel de '
          'puente es una hipótesis que pide réplica.', x1 - x0, size=8.0, col=GRAY)
    return y + 56


def dxyouth23(n, part):
    _sync()
    return _lamf(
        n, part, 'Bipolaridad juvenil: diagnóstico en la práctica y síntomas puente (2017–2023)', 'EDAD · DIAGNÓSTICO',
        'E · P1379 (2020) y P1380 (2022), datos administrativos; P1378 (red, 2020) | H · P1377 (2023), P1381 (2017) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('dmddhist'), pg_new('lability21')),
        'Tras el DSM-5, el DMDD absorbió sobre todo el diagnóstico no especificado; la propuesta de 2023 reserva el TB para '
        'después de la pubertad y la red sitúa la labilidad y la irritabilidad entre los dos polos.',
        'Propuesta, práctica y síntomas',
        [('Propuesta', 'Malhi, Jadidi y Bell proponen hablar de TB del adolescente solo tras la pubertad; antes, tratar los '
                       'síntomas y revisarlos en el tiempo sin fijar el diagnóstico (P1377, 2023).'),
         ('Práctica', 'En Medicaid de Kentucky, el DMDD pasó del 0,06 al 0,67 % entre 2012 y 2017; el TB solo bajó del 0,34 '
                      'al 0,23 % y el ánimo no especificado, del 1,25 al 0,55 % (P1379, 2020).'),
         ('Prescripción', 'En 2016–2018, con DMDD recibían fármacos el 81,9 % y antipsicóticos el 58,9 %, frente al 69,4 y '
                          'el 51,0 % con TB; ingresaron el 45,0 frente al 33,0 % (P1380, 2022).'),
         ('Síntomas', 'En 272 adolescentes, la fatiga, el ánimo deprimido y la hiperactividad motora fueron los más '
                      'centrales; la labilidad y la irritabilidad unían los dos polos (P1378, 2020).'),
         ('Límites', 'Reclamaciones de un solo estado, en las que basta una al año para contar un diagnóstico (P1379); '
                     'la red es transversal y procede de jóvenes que buscaban tratamiento (P1378).'),
         ('Estado', 'Parcial. Propuesta de expertos (E6), datos administrativos de EE. UU. (E4) y una red transversal (E4) '
                    'con índices de puente inestables.', ESTADO['Parcial'])],
        'Tendencias por año y red de síntomas (P1378, P1379)', _fig_dxyouth,
        [dict(title='CIE-11: un subtipo, no un trastorno', pill='H · P1381', body=[
            'La revisión preparatoria de la CIE-11 descartó el DMDD y propuso el negativista desafiante con irritabilidad-ira '
            'crónica, más coherente con la evidencia y aplicable entre culturas (2017).']),
         dict(title='Prescripción y comorbilidad', pill='E4 · P1380', body=[
            'Historias electrónicas de 2008 a 2018, jóvenes de 10 a 17 años; estudio del fabricante. Negativista desafiante: '
            '35,9 % con DMDD frente a 20,5 % con TB.']),
         dict(title='Lectura', pill='I', body=[
            'El DMDD sustituyó a una etiqueta inespecífica sin reducir los antipsicóticos. La historia del DMDD, en la p. %d; '
            'la labilidad como predictor, en la p. %d.' % (pg_new('dmddhist'), pg_new('lability21'))])],
        'dxyouth23', fs=10.6)


# ================================================================== el PDM-3 y la experiencia subjetiva
STAGES = [
    ('0–3 años', 'IEC06 · pp. 64–66', ['Desregulación del ánimo', 'diferencial por la', 'periodicidad'], TEAL),
    ('4–11 años', 'SC7 · pp. 295–308', ['SC7.2 DMDD y SC7.3', 'patrones bipolares;', 'viñeta de 5 años'], BLUE),
    ('12–19 años', 'SA3 y PA · pp. 485–554', ['SA34 bipolar, SA36 DMDD;', 'personalidad hipomaníaca', 'emergente'], PURPLE),
    ('Adultez', 'S2 · pp. 785–792', ['Ciclotimia con personalidad', 'cicloide; hipomanía tomada', 'por narcisismo'], NAVY),
]

SUBJ = [  # (dimensión, infancia SC7.3, adolescencia SA34)
    ('Afectos', 'Afecto extremo sin placer que el niño no regula ni entiende.',
     'Estados mixtos casi siempre; irritabilidad como tensión e hipersensibilidad a la crítica.'),
    ('Pensamiento', 'Se ve más en la acción que en la fantasía; la grandiosidad pasa al acto.',
     'Yo inestable entre fuerza y debilidad; déficit cognitivo aun en eutimia.'),
    ('Cuerpo', 'Inquietud, incomodidad en el propio cuerpo, propensión a lesiones.',
     'Ritmos biológicos alterados; hiperactivación con irritabilidad y ansiedad.'),
    ('Relaciones', 'Menos calidez materna; conflicto con padres, hermanos y compañeros.',
     'Vínculos caóticos e impulsivos; mala lectura de las señales sociales.'),
    ('Terapeuta', 'En la viñeta, cada sesión se vuelve una lucha por el control.',
     'Alianza difícil; los cambios de ánimo despiertan respuestas negativas intensas.'),
]


def _fig_pdm3(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Dónde trata el manual el espectro bipolar, por etapas vitales (L30)')
    n = len(STAGES)
    gap = 10
    w = (x1 - x0 - gap * (n - 1)) / n
    y = t0 + 14
    for k, (age, where, lines, col) in enumerate(STAGES):
        bx = x0 + k * (w + gap)
        it.append(rect_top(bx, y, bx + w, y + 76, 5, fill=_mix(col, 0.08), stroke=col, lw=1.2))
        it.append(text(bx + 8, y + 14, age, 'Roboto-Bold', 9.2, col))
        it.append(text(bx + 8, y + 27, where, 'Roboto-Medium', 7.8, INK))
        for j, s in enumerate(lines):
            it.append(text(bx + 8, y + 41 + j * 11, s, 'Roboto-Regular', 7.8, INK))
        if k:
            arrow(it, bx - gap + 1, y + 38, bx - 1, y + 38, color=GRAY, lw=1.0, head=4.0)
    # matriz de experiencia subjetiva
    y += 98
    _head(it, x0, y, 'Experiencia subjetiva que describe el manual (consenso clínico, E6)')
    c0, c1, c2 = x0, x0 + 86, x0 + 86 + (x1 - x0 - 86) / 2
    cw = (x1 - x0 - 86) / 2 - 10
    y += 16
    it.append(text(c1, y, 'Infancia · SC7.3 (pp. 303–304)', 'Roboto-Bold', 8.4, BLUE))
    it.append(text(c2, y, 'Adolescencia · SA34 (pp. 551–553)', 'Roboto-Bold', 8.4, PURPLE))
    it.append(line_top(x0, y + 5, x1, y + 5, stroke=LINE, lw=0.7))
    y += 17
    for lab, a, b in SUBJ:
        it.append(text(c0, y, lab, 'Roboto-Medium', 8.2, NAVY))
        ya = _para(it, c1, y, a, cw, size=7.9, lead=10.4)
        yb = _para(it, c2, y, b, cw, size=7.9, lead=10.4)
        y = max(ya, yb) + 4
    # lectura psicodinámica de la manía
    y += 8
    _head(it, x0, y, 'La manía leída como defensa (SA34, pp. 551–552)')
    y += 10
    bw = (x1 - x0 - 2 * 26) / 3
    boxes = [(['Defensa maníaca', 'negación y control omnipotente', 'frente a la depresión'], PURPLE),
             (['Separación e individuación', 'negar la pérdida del objeto', 'al salir de la familia'], BLUE),
             (['Indicación', 'atender síntomas y dinámica', 'intrapsíquica e intersubjetiva'], TEAL)]
    for k, (lines, col) in enumerate(boxes):
        bx = x0 + k * (bw + 26)
        _box(it, bx, y, bx + bw, y + 42, lines, _mix(col, 0.08), col, 8.0)
        if k:
            arrow(it, bx - 24, y + 21, bx - 3, y + 21, color=GRAY, lw=1.1, head=5.0)
    return y + 44


def pdm3bp(n, part):
    _sync()
    return _lamf(
        n, part, 'La experiencia subjetiva de la bipolaridad juvenil según el PDM-3 (2026)', 'EDAD · CLÍNICA',
        'H · L30 (manual de consenso, 2026), que sigue a P1377 y P1378 | I · el estado lo asigna el atlas; errata de la p. 302 '
        'señalada | relación con pp. %d y %d' % (pg_new('dxyouth23'), pg_new('kidmania')),
        'El manual psicodinámico no redefine el TB juvenil: describe cómo lo viven el niño, el adolescente y su familia, y qué '
        'despierta en el clínico.',
        'Qué aporta el manual (L30)',
        [('Obra', 'Manual de consenso ordenado por etapas vitales. Su eje de síntomas remite al DSM-5-TR y a la CIE-11 y '
                  'describe la experiencia subjetiva, no criterios propios (L30, pp. 10 y 256–257).'),
         ('Infancia', 'Llama «denominación errónea» al «TB pediátrico» que mezcla niños y adolescentes; la validez en '
                      'preescolares no está establecida; trata juntos al niño y a los padres (pp. 301–304).'),
         ('Adolescencia', 'Sigue a P1377: diagnóstico discutido antes de la pubertad y, después, provisional, con umbral '
                          'más alto que en el adulto y evaluaciones repetidas (p. 550).'),
         ('Diferencial', 'La episodicidad separa el TB de las personalidades emergentes límite, antisocial y narcisista '
                         '(pp. 550–551); en el adulto, tomar la hipomanía por narcisismo o histrionismo es un error '
                         'frecuente (p. 791).'),
         ('Estado', 'Propuesta (E6). Consenso clínico; en la infancia, la bibliografía es temática y ninguna afirmación '
                    'lleva cita en el texto.', ESTADO['Propuesta'])],
        'Etapas, experiencia subjetiva y lectura dinámica (L30)', _fig_pdm3,
        [dict(title='Una errata del manual', pill='I · L30', body=[
            'La p. 302 dice que en el DMDD la irritabilidad es periódica y en el TB, persistente: lo contrario de las pp. 64, '
            '299 y 553 del mismo manual. El atlas sigue estas últimas y el DSM-5.']),
         dict(title='Lo que no se toma del capítulo infantil', pill='I', body=[
            'La irritabilidad como «complemento» infantil de la euforia (p. 302) es el fenotipo amplio que el DSM-5 descartó '
            '(p. 550); el reparto igual por sexos y el riesgo familiar de 4 a 6 veces van sin fuente.']),
         dict(title='Lectura', pill='I', body=[
            'Aporta lo que los criterios callan: la vivencia y la contratransferencia. La manía como defensa es una '
            'hipótesis (H), no una causa. Datos en las pp. %d y %d.' % (pg_new('dxyouth23'), pg_new('isbd9'))])],
        'pdm3bp', fs=10.6)


PLACE = [('9', 'dmddhist', dxyouth23), ('9', 'dxyouth23', pdm3bp)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True   # remisiones ya en la paginación final
