"""Atlas v4.85 · rediseño de láminas del molde antiguo (IV): clasificaciones, criterio A, melancolía y estructura
factorial de la manía.

Usa el mecanismo de pages159 y los paneles de pages160 a pages162, y añade una lista de rasgos con su descripción (para las
láminas cuyo dato es texto), una fila de etiquetas y un esquema de división en dos ramas. Las cifras y los textos son los
de la tabla, las barras, la ficha y las tarjetas de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import textnote, rehacer, f, head, rtext, scale, grid, mark, whisk, band, legend, dirs, note  # noqa: F401
from pages160 import P_multi, P_own, P_forest, P_stack, P_lolli, S2  # noqa: F401
from pages161 import P_pforest, P_gbars, P_matrix  # noqa: F401
from pages162 import P_timeline, FR  # noqa: F401
from pages41 import ctext, para
from pages33 import arrow
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401


# ------------------------------------------------------------------ paneles nuevos
def P_list(it, x0, x1, b, title, rows, lw=170, col=NAVY, size=9.2, gap=6.0, cols=None):
    """Rasgo y descripción. rows: (rótulo, texto) o (rótulo, texto, color)."""
    head(it, x0, b, title)
    y = b + 16
    for r in rows:
        lab, s = r[0], r[1]
        c = r[2] if len(r) > 2 else col
        lines_y = para(it, x0 + lw + 12, y + 12.5, s, x1 - x0 - lw - 12, size=size, color=INK, lead=size + 3.0)
        h = max(20.0, lines_y - y - 4)
        it.append(rect_top(x0, y, x0 + lw, y + h, 4, fill=INFOFILL, stroke=c, lw=1.1))
        ctext(it, x0 + lw / 2, y + h / 2 + 3.4, lab, 'Roboto-Medium', 9.2, c)
        y += h + gap
    return y + 8


def P_chips(it, x0, x1, b, title, chips, col=PURPLE, size=9.0):
    """Etiquetas en una o varias filas."""
    head(it, x0, b, title)
    x, y = x0, b + 14
    for s in chips:
        w = sw(s, 'Roboto-Medium', size) + 18
        if x + w > x1:
            x, y = x0, y + 26
        it.append(rect_top(x, y, x + w, y + 20, 10, fill=WHITE, stroke=col, lw=1.1))
        ctext(it, x + w / 2, y + 13.6, s, 'Roboto-Medium', size, col)
        x += w + 8
    return y + 20 + 16


def P_split(it, x0, x1, b, title, src, dsts, col=NAVY, cols=None):
    """Una categoría que se divide en dos o más. src: (rótulo, [líneas]); dsts: [(rótulo, [líneas])]."""
    head(it, x0, b, title)
    top = b + 16
    n = len(dsts)
    bh = 18 + 12 * max(len(d[1]) for d in dsts)
    sh = max(18 + 12 * len(src[1]), bh)
    sx1 = x0 + 190
    it.append(rect_top(x0, top, sx1, top + sh, 5, fill=INFOFILL, stroke=col, lw=1.2))
    ctext(it, (x0 + sx1) / 2, top + 14, src[0], 'Roboto-Bold', 9.4, col)
    for k, s in enumerate(src[1]):
        ctext(it, (x0 + sx1) / 2, top + 27 + 12 * k, s, 'Roboto-Regular', 8.6, INK)
    dx0 = sx1 + 70
    tot = n * bh + (n - 1) * 10
    sh = max(sh, tot)
    y = top + sh / 2 - tot / 2
    for k, (lab, lines) in enumerate(dsts):
        c = cols[k] if cols else col
        yy = y + k * (bh + 10)
        arrow(it, sx1 + 4, top + sh / 2, dx0 - 4, yy + bh / 2, color=c, lw=1.2, head=6.0)
        it.append(rect_top(dx0, yy, x1, yy + bh, 5, fill=WHITE, stroke=c, lw=1.2))
        it.append(text(dx0 + 10, yy + 14, lab, 'Roboto-Bold', 9.4, c))
        for j, s in enumerate(lines):
            it.append(text(dx0 + 10, yy + 27 + 12 * j, s, 'Roboto-Regular', 8.6, INK))
    return max(top + sh, y + tot) + 14


# ================================================================== dsmhist
def _fig_dsmhist(it, x0, t0, x1, t1, cap, ext):
    ev = [(1952, 'DSM-I', ['Reacción', 'maníaco-depresiva', 'entre las psicosis;', 'tres tipos']),
          (1968, 'DSM-II', ['Enfermedad', 'maníaco-depresiva', 'trastorno afectivo;', 'tipo circular']),
          (1980, 'DSM-III', ['Trastorno bipolar', 'criterios por', 'episodio;', 'hipomanía']),
          (1987, 'DSM-III-R', ['Trastorno bipolar', 'síndrome', 'hipomaníaco', '']),
          (1994, 'DSM-IV', ['Trastorno bipolar', 'episodios mixto', 'e hipomaníaco', '']),
          (2013, 'DSM-5', ['Bipolares y', 'relacionados', 'actividad o energía', 'en el criterio A'])]
    y = P_timeline(it, x0, x1, t0 + 2, 'Nombre y novedad principal de cada edición (P953)', ev, 0, 1, w=94)
    segs = [('Trastorno psicótico 41,5 %', 41.5, PURPLE), ('Episodio maníaco 37,3 %', 37.3, RED),
            ('Trastorno bipolar 16,9 %', 16.9, OCHRE), ('Otro 3,5 %', 3.5, GRAY)]
    y = P_stack(it, x0, x1, y + 10, 'Viñeta de manía DSM-IV con alucinaciones auditivas: diagnóstico de los psiquiatras',
                segs, h=24)
    return note(it, x0, y + 14, ext[0]['note'], x1)


rehacer('dsmhist', _fig_dsmhist, 'Del DSM-I al DSM-5: cómo se definió el trastorno bipolar (P953)')


# ================================================================== dsmicd11
def _fig_dsmicd11(it, x0, t0, x1, t1, cap, ext):
    rows = [('Actividad o energía en el A', 'Requisito', 'Requisito'), ('Bipolar II', 'Se mantiene', 'Categoría nueva'),
            ('Episodio mixto', 'Pasa a especificador', 'Se mantiene'),
            ('Espectro subumbral', '«Otros especificados»', 'No se considera'),
            ('Duelo y depresión mayor', 'Ya no excluye', 'Excluye'),
            ('Mixto ansioso-depresivo', 'Eliminado', 'Se mantiene')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Seis puntos de encuentro y desencuentro (tablas 1 y 2)', ('DSM-5 (2013)', NAVY),
                 ('CIE-11 beta (2014)', TEAL), rows, lw=170, pitch=25.0)
    lr = [('Bipolar I', 0.56, NAVY, 'κ 0,56'), ('Bipolar II', 0.40, NAVY, 'κ 0,40'),
          ('Depresión mayor', 0.28, GRAY, 'κ 0,28'), ('Desregulación disruptiva del ánimo', 0.25, GRAY, 'κ 0,25')]
    y = P_lolli(it, x0, x1, y + 6, 'Fiabilidad test-retest en los ensayos de campo del DSM-5, kappa', lr, 0, 1,
                [0, 0.2, 0.4, 0.6, 0.8, 1], lw=200, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('dsmicd11', _fig_dsmicd11, 'DSM-5 y el borrador de la CIE-11: convergencias y divergencias (P952)')


# ================================================================== energya
def _fig_energya(it, x0, t0, x1, t1, cap, ext):
    lr = [('STEP-BD (2017), 310 episodios', 52, RED, '52 %'), ('BCN (2019), 907 pacientes', 66, RED, '66 %'),
          ('BDRN (2017), TB I de por vida', 94, NAVY, '94 %'), ('BDRN (2017), TB II de por vida', 93, NAVY, '93 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Diagnósticos que se conservan al exigir actividad o energía, %', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=210, pitch=19.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    lr2 = [('Ánimo alterado con más actividad', 12, NAVY, '12 %'), ('Solo ánimo alto o irritable', 24, RED, '24 %')]
    y = P_lolli(it, x0, x1, y + 14, 'Registro diario por móvil en 117 pacientes (2020), %', lr2, 0, 30,
                [0, 10, 20, 30], suffix=' %', lw=210, pitch=19.0, rpad=60)
    y = note(it, x0, y + 8, 'El ánimo alto o irritable sin más actividad ocupó el doble de tiempo que la combinación '
             'exigida. En STEP-BD, al año, sin diferencias en GAF ni CGI entre quienes cumplían uno u otro criterio.', x1,
             col=INK)
    return y


rehacer('energya', _fig_energya, 'Energía o actividad en el criterio A: cuántos diagnósticos se pierden (P951)')


# ================================================================== aredoc
def _fig_aredoc(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('TB I (74)', 'TB II (104)', RED, PURPLE)
    rows = [('Acepta el criterio A propuesto', [94.6, 97.1], '94,6 y 97,1 %'),
            ('Delirios o alucinaciones', [90.5, 36.5], '90,5 y 36,5 %'),
            ('Hospitalizado en una elevación', [85.1, 15.5], '85,1 y 15,5 %'),
            ('Mejoría del funcionamiento', [75.7, 86.3], '75,7 y 86,3 %'),
            ('Se siente más religioso', [60.8, 22.3], '60,8 y 22,3 %'),
            ('Parte del año en eutimia', [52.2, 32.6], '52,2 y 32,6 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'Bipolar I frente a bipolar II asignados por el clínico, % (tablas 2 y 3)', s2, rows,
                0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=190, rpad=100, pitch=17.0, legrow=True, legx=x0 + 200)
    y = note(it, x0, y + 8, 'De la primera elevación al diagnóstico: 2,0 años en el TB I y 9,2 en el TB II.', x1, col=INK)
    lr = [('Bipolar I', 43.9, RED, '43,9'), ('Bipolar II', 41.3, PURPLE, '41,3'), ('Bipolar, conjunto', 42.4, NAVY, '42,4'),
          ('Unipolar, en un momento feliz', 12.1, GRAY, '12,1')]
    y = P_lolli(it, x0, x1, y + 14, 'Ítems hipomaníacos afirmados, de media', lr, 0, 50, [0, 10, 20, 30, 40, 50], lw=190,
                pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('aredoc', _fig_aredoc, 'AREDOC: criterios bipolares reescritos con datos de pacientes (P950)')


# ================================================================== adhypo
def _fig_adhypo(it, x0, t0, x1, t1, cap, ext):
    lr = [('60 ensayos aleatorizados (6.996), ISRS', 0, GRAY, '0 casos'),
          ('Placebo, análisis agrupado de Peet', 0.21, GRAY, '0,21 %'),
          ('Tricíclicos, análisis agrupado de Peet', 0.52, OCHRE, '0,52 %'),
          ('ISRS, análisis agrupado de Peet', 0.72, OCHRE, '0,72 %'),
          ('Venlafaxina, dos revisiones', 0.5, OCHRE, '0,4 y 0,5 %'),
          ('ISRS, serie abierta de Benazzi (103)', 4.9, OCHRE, '4,9 %'),
          ('Ídem, solo TB II', 17.3, RED, '17,3 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Viraje con antidepresivos en unipolares tratados, % (tabla 2 y texto)', lr, 0, 30,
                [0, 5, 10, 15, 20, 25, 30], suffix=' %', lw=230, pitch=16.0, rpad=70)
    lr2 = [('Coryell, 381 pacientes, 10 años', 5.0, PURPLE, '5,0 %'),
           ('Akiskal, 559 pacientes, 11 años (a TB II)', 8.6, PURPLE, '8,6 %'),
           ('Mediana de los estudios (0 a 37,5 %)', 9.7, NAVY, '9,7 %'),
           ('Goldberg, 74 jóvenes ingresados, 15 años', 27.0, PURPLE, '27 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Conversión espontánea de depresión unipolar a bipolar, %', lr2, 0, 30,
                [0, 5, 10, 15, 20, 25, 30], suffix=' %', lw=230, pitch=16.0, rpad=70)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('adhypo', _fig_adhypo, 'Hipomanía con antidepresivos: ¿efecto adverso o bipolaridad? (P955)')


# ================================================================== ogasdsm
def _fig_ogasdsm(it, x0, t0, x1, t1, cap, ext):
    y = P_split(it, x0, x1, t0 + 2, 'Los trastornos del estado de ánimo se parten en dos capítulos',
                ('Trastornos del estado', ['de ánimo (DSM-IV)']),
                [('Trastorno bipolar y relacionados', ['tras la esquizofrenia, por su parentesco familiar y genético']),
                 ('Trastornos depresivos', ['el TDM solo exige no haber tenido una hipomanía completa'])],
                cols=[RED, BLUE])
    rows = [('Hipomanía de 2–3 días', 'Otro TB especificado: útil, pero se solapa con la categoría de la sección III.'),
            ('Sin exclusión por duelo', 'Válida; obliga a valorar el contexto psicosocial.'),
            ('Con ansiedad', 'Alerta de un TB oculto tras la ansiedad.'),
            ('Periparto', 'Coherente: la depresión empieza a menudo en el embarazo.'),
            ('TDDEA en la infancia', 'Sin estudios de validez publicados al crearse.'),
            ('TB I frente a TB II', 'Se decide por ingreso, deterioro y duración, no por síntomas.')]
    return P_list(it, x0, x1, y + 6, 'Cambios del DSM-5 y valoración de los autores (P964)', rows, lw=160, col=NAVY)


rehacer('ogasdsm', _fig_ogasdsm, 'El DSM-5 en los trastornos del ánimo: logros y huecos (P964)')


# ================================================================== melanch
def _fig_melanch(it, x0, t0, x1, t1, cap, ext):
    y = P_chips(it, x0, x1, t0 + 2, 'Un mismo síndrome con nombres distintos a lo largo del siglo XX',
                ['endógena', 'endogenomorfa', 'autónoma', 'tipo A', 'psicótica', 'típica'], col=PURPLE)
    rows = [('Afecto', 'Desproporcionado al estrés, no reactivo, con anhedonia pervasiva.'),
            ('Psicomotricidad', 'Enlentecimiento o agitación espontánea, con estereotipias.'),
            ('Cognición', 'Peor concentración y memoria de trabajo.'),
            ('Vegetativo', 'Insomnio interrumpido, anorexia, adelgazamiento, peor por la mañana.'),
            ('Psicosis', 'Frecuente: nihilismo, culpa, pecado, ruina, enfermedad.'),
            ('Marcadores', 'No supresión con dexametasona, escala CORE, latencia REM corta.'),
            ('Respuesta', 'Mejor a tricíclicos de acción amplia que a ISRS, y a la TEC; rara vez al placebo o a la '
                          'psicoterapia.', TEAL)]
    return P_list(it, x0, x1, y + 8, 'Rasgos clínicos, marcadores y respuesta (P963)', rows, lw=130, col=PURPLE)


rehacer('melanch', _fig_melanch, 'La melancolía como trastorno propio: la propuesta de 2010 (P963)')


# ================================================================== parkmel17
def _fig_parkmel17(it, x0, t0, x1, t1, cap, ext):
    rows = [('Psicomotricidad', 'Lentitud o agitación sin causa orgánica; anergia.'),
            ('Ánimo', 'Anhedonia y falta de reactividad, absolutas o distintivas.'),
            ('Ritmo diurno', 'Mejoría a lo largo del día; algunos, peor al atardecer.'),
            ('Concentración', 'Pensamiento lento y «nublado», no rumiación dispersa.'),
            ('Atribución', 'Depresión vivida como impuesta; historia familiar de depresión o suicidio.')]
    y = P_list(it, x0, x1, t0 + 2, 'Lo que conviene pesar en la clínica (P1077)', rows, lw=130, col=PURPLE)
    lr = [('Placebo en la melancolía', 10, PURPLE, '10 %'), ('Placebo en ensayos de depresión mayor', 60, GRAY, '40–60 %'),
          ('Acierto de los síntomas solos', 65, NAVY, '65 %'), ('Acierto del índice prototípico de Sídney', 80, TEAL, '~80 %')]
    y = P_lolli(it, x0, x1, y + 4, 'Cifras que recoge el comité, %', lr, 0, 100, [0, 25, 50, 75, 100], suffix=' %', lw=230,
                pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('parkmel17', _fig_parkmel17, 'La melancolía, trastorno del movimiento y del ánimo (P1077)')


# ================================================================== martino20
def _fig_martino20(it, x0, t0, x1, t1, cap, ext):
    lr = [('Hiperactividad', 9, RED, '9 de 12 (carga más alta en 6)'), ('Ánimo elevado', 5, OCHRE, '5'),
          ('Irritabilidad', 3, PURPLE, '3'), ('Depresivo-ansioso', 2, BLUE, '2')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Rasgo que encabeza el primer factor: número de estudios de 12', lr, 0, 12,
                [0, 3, 6, 9, 12], lw=170, pitch=18.0, rpad=170)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Núcleo maníaco', 'Hiperactividad, habla, pensamiento: primer factor en 9 de 12.', RED),
            ('Ánimo elevado', 'A menudo con el núcleo: primer factor en 5.', OCHRE),
            ('Irritable-agresiva', 'Irritabilidad, agresividad: primer factor en 3.', PURPLE),
            ('Depresivo-ansiosa', 'Tristeza, culpa, ansiedad: primer factor en 2 y segundo en 3.', BLUE),
            ('Psicosis', 'Grandiosidad, falta de insight, mal juicio: frecuente.', NAVY),
            ('Sueño', 'Insomnio, menos sueño: factor aislado.', GRAY)]
    return P_list(it, x0, x1, y + 12, 'Dimensiones que se repiten en los estudios (P985)', rows, lw=150, gap=4.0)


rehacer('martino20', _fig_martino20, 'La estructura de la manía en 12 estudios factoriales (P985)')


# ================================================================== sato02
def _fig_sato02(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Suicidalidad', BLUE), ('Mixto DSM-IV', PURPLE)]
    rows = [('Pura (224) · GAF 73,3', [4, 2], ['4 %', '2 %']), ('Agresiva (177) · GAF 65,2', [4, 0], ['4 %', '0 %']),
            ('Psicótica (107) · GAF 65,8', [9, 12], ['9 %', '12 %']),
            ('Depresiva o mixta (68) · GAF 64,9', [25, 60], ['25 %', '60 %'])]
    y = P_gbars(it, x0, x1, t0 + 2, 'Cuatro subtipos de manía aguda (tabla 3; GAF al alta)', s2, rows, 0, 70,
                [0, 10, 20, 30, 40, 50, 60, 70], lw=210, rpad=50, pitch=22.0, bh=8.0, fmt=lambda v: '%d %%' % v)
    lr = [('Ánimo depresivo', 13.6, BLUE, '13,6 %'), ('Agresividad irritable', 9.7, PURPLE, '9,7 %'),
          ('Insomnio', 6.9, GRAY, '6,9 %'), ('Inhibición', 5.8, GRAY, '5,8 %'), ('Manía pura', 5.2, RED, '5,2 %'),
          ('Labilidad-agitación', 5.0, GRAY, '5,0 %'), ('Psicosis', 4.7, NAVY, '4,7 %')]
    y = P_lolli(it, x0, x1, y + 20, 'Varianza explicada por cada factor (tabla 1; 50,9 % en total)', lr, 0, 15,
                [0, 5, 10, 15], suffix=' %', lw=210, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('sato02', _fig_sato02, 'Siete síndromes y cuatro subtipos en 576 maníacos (P986)')


# ================================================================== epiman
def _fig_epiman(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Pura (68)', 'Disfórica (36)', RED, PURPLE)
    rows = [('F1 Desinhibición', [92, 84], '92 y 84'), ('F3 Déficit', [30, 23], '30 y 23 (p = 0,04)'),
            ('F2 Hostilidad', [26, 28], '26 y 28'), ('F5 Euforia', [26, 18], '26 y 18 (p = 0,003)'),
            ('F6 Depresión', [12, 23], '12 y 23')]
    y = P_multi(it, x0, x1, t0 + 2, 'Factores del clínico (Beigel-Murphy): pura frente a disfórica (tabla 7)', s2, rows,
                0, 100, [0, 25, 50, 75, 100], lw=170, rpad=130, pitch=18.0, legrow=True, legx=x0 + 180)
    y = note(it, x0, y + 8, 'Total de la escala: 219 en la pura y 201 en la disfórica. Depresión: el factor que más coincidió '
             'entre clínico y paciente.', x1, col=INK)
    lr = [('Recompensa consumatoria · expansividad', 0.93, NAVY, '0,93'),
          ('Presión psicomotora · aceleración', 0.85, NAVY, '0,85'),
          ('Recompensa incentiva · activación', 0.84, NAVY, '0,84'),
          ('Dolor central · ansiedad-depresión', 0.84, NAVY, '0,84')]
    y = P_lolli(it, x0, x1, y + 14, 'Autoevaluación frente al modelo de Carroll y Klein: r (P988, tabla 3)', lr, 0, 1,
                [0, 0.25, 0.5, 0.75, 1], lw=230, pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('epiman', _fig_epiman, 'EPIMAN: la manía según el clínico y el paciente (P987, P988)')


# ================================================================== mvas01
def _fig_mvas01(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Pura (67)', 'Disfórica (37)', RED, PURPLE)
    rows = [('F2 Activación', [609, 508], 'p 0,0001'), ('F1 Expansividad', [414, 339], 'p 0,001'),
            ('F3 Aceleración psicomotora', [287, 249], 'p 0,004'), ('F5 Desinhibición social', [215, 171], 'p 0,0001'),
            ('F4 Ansiedad-depresión', [187, 120], 'p 0,0001'), ('F6 Sueño', [56, 54], 'p 0,70')]
    y = P_multi(it, x0, x1, t0 + 2, 'Factores autoevaluados (MVAS-BP): pura frente a disfórica (tabla 1)', s2, rows, 0, 700,
                [0, 100, 200, 300, 400, 500, 600, 700], lw=190, rpad=80, pitch=17.0, legrow=True, legx=x0 + 200,
                tcol=[PURPLE, PURPLE, PURPLE, PURPLE, PURPLE, GRAY])
    y = note(it, x0, y + 8, 'Más bajo, más hacia el polo depresivo. F7 (ira): 47 en ambos subtipos.', x1)
    lr = [('Depresivo y dolor central', 0.43, BLUE, '0,43'), ('Depresivo y ansiedad-depresión', 0.39, BLUE, '0,39'),
          ('Depresivo y recompensa consumatoria', 0.38, BLUE, '−0,38'),
          ('Hipertímico y presión psicomotora', 0.32, OCHRE, '0,32'), ('Hipertímico y sueño', 0.31, OCHRE, '0,31')]
    y = P_lolli(it, x0, x1, y + 14, 'Temperamento y factores autoevaluados, |r| (tablas 3 y 4)', lr, 0, 0.5,
                [0, 0.1, 0.2, 0.3, 0.4, 0.5], lw=230, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, 'Correlaciones con p ≤ 0,01; el ciclotímico y el irritable no se correlacionaron con ninguna '
                'dimensión.', x1)


rehacer('mvas01', _fig_mvas01, 'EPIMAN: la manía disfórica vista por el paciente (P1015)')


# ================================================================== gpinto03
def _fig_gpinto03(it, x0, t0, x1, t1, cap, ext):
    lr = [('1 Depresión', 15.2, BLUE, '15,2 % · ánimo, ideación suicida, culpa (0,80)'),
          ('2 Disforia', 13.9, PURPLE, '13,9 % · agresividad, irritabilidad, insight (0,87)'),
          ('5 Activación', 11.3, RED, '11,3 % · habla, actividad motora (0,83)'),
          ('3 Hedonismo', 11.2, OCHRE, '11,2 % · aspecto, interés sexual, euforia (0,74)'),
          ('4 Psicosis', 9.1, NAVY, '9,1 % · contenido frente a ansiedad (0,80)')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Varianza de cada factor e ítems con más carga (tabla 2; 61 % en total)', lr, 0, 20,
                [0, 5, 10, 15, 20], suffix=' %', lw=110, pitch=22.0, rpad=250)
    y = note(it, x0, y + 8, 'Entre paréntesis, la carga más alta del factor en valor absoluto. ' + ext[0]['note'], x1)
    rows = [('Depresión', 'Bimodal: presente solo en una parte de los maníacos.', BLUE),
            ('Disforia', 'Unimodal.', PURPLE), ('Hedonismo', 'Unimodal.', OCHRE), ('Activación', 'Unimodal.', RED),
            ('Psicosis', 'Concentrada en una parte de los pacientes.', NAVY)]
    return P_list(it, x0, x1, y + 14, 'Distribución de cada factor en los 103 pacientes', rows, lw=110, gap=4.0)


rehacer('gpinto03', _fig_gpinto03, 'Cinco dimensiones de la manía con la YMRS y la HDRS (P989)')


# ================================================================== schn88
def _fig_schn88(it, x0, t0, x1, t1, cap, ext):
    lr = [('Euforia', 72, RED, '72 %'), ('Aumento del impulso psicomotor', 67, RED, '67 %'),
          ('Fuga de ideas', 57, RED, '57 %'), ('Irritabilidad', 56, PURPLE, '56 %'), ('Logorrea', 50, RED, '50 %'),
          ('Delirios, todos congruentes', 11, NAVY, '11 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Síntomas más frecuentes en 107 manías de Schneider (P1008)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=200, pitch=16.0, rpad=60)
    y = note(it, x0, y + 8, 'Ninguna alucinación, ningún trastorno del yo y ningún síntoma de primer rango. ' + ext[0]['note'],
             x1)
    s2 = S2('Manía (107)', 'Esquizofrenia (1.208)', RED, GRAY)
    rows = [('Varones', [59, 33], '59 y 33 %'), ('Casados', [58, 43], '58 y 43 %'),
            ('Primer ingreso después de los 40', [49, 33], '49 y 33 %'), ('Solteros', [29, 45], '29 y 45 %'),
            ('Estudios universitarios', [28, 6], '28 y 6 %'), ('Altos cargos administrativos', [19, 2], '19 y 2 %')]
    return P_multi(it, x0, x1, y + 14, 'Rasgos no psicopatológicos frente a la esquizofrenia, % (P1009)', s2, rows, 0, 100,
                   [0, 25, 50, 75, 100], suffix=' %', lw=200, rpad=80, pitch=16.0)


rehacer('schn88', _fig_schn88, 'La manía de Kurt Schneider: Colonia, 1950–1979 (P1008, P1009)')


# ================================================================== umcomm
def _fig_umcomm(it, x0, t0, x1, t1, cap, ext):
    s2 = S2('Manía unipolar (109)', 'Bipolar I (323)', OCHRE, RED)
    rows = [('Ansiedad generalizada o pánico', [40.4, 60.0], 'OR 0,46'), ('Hombres', [52.3, 39.9], 'OR 1,78'),
            ('Alcohol', [43.1, 34.6], 'n. s.'), ('Intentos de suicidio', [19.3, 38.3], 'OR 0,38'),
            ('Trastorno por drogas', [22.4, 32.8], 'OR 0,50'), ('Bulimia o atracones', [6.5, 15.3], 'OR 0,38')]
    y = P_multi(it, x0, x1, t0 + 2, 'Adultos de siete encuestas: manía unipolar frente a bipolar I, % (P991)', s2, rows, 0,
                80, [0, 20, 40, 60, 80], suffix=' %', lw=190, rpad=80, pitch=18.0, legrow=True, legx=x0 + 200,
                tcol=[OCHRE, OCHRE, GRAY, OCHRE, OCHRE, OCHRE])
    fr = [FR('Hombres', 1.78, col=OCHRE), FR('Trastorno por drogas', 0.50, col=TEAL),
          FR('Ansiedad generalizada o pánico', 0.46, col=TEAL), FR('Intentos de suicidio', 0.38, col=TEAL),
          FR('Bulimia o atracones', 0.38, col=TEAL)]
    y = P_forest(it, x0, x1, y + 18, 'OR de la manía unipolar frente al bipolar I (modelos mixtos)', fr, 0.25, 4,
                 [0.25, 0.5, 1, 2, 4], lw=190, pitch=15.0, rpad=80, d=('menos en la unipolar', 'más en la unipolar'))
    return note(it, x0, y + 20, 'Adolescentes, mismas direcciones: intentos de suicidio del 5,6 frente al 22,0 %. '
                + ext[0]['note'], x1)


rehacer('umcomm', _fig_umcomm, 'Manía unipolar frente a bipolar I en nueve encuestas (P991)')
