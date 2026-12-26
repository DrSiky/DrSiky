"""Atlas v5.20 · paneles añadidos al pie de veinte láminas (P1416–P1437, L31).

Cada panel completa la lámina que ya trataba el asunto y ocupa el espacio libre bajo sus tarjetas. La figura se elige según el
dato: bosque para HR, diferencias y prevalencias con intervalo; pares de puntos para dos grupos; barras apiladas para repartos;
trayectorias para medidas repetidas y matrices para fases, redes o presentaciones. apply() se ejecuta cuando todas las láminas
están ya compuestas, de modo que no cambia la numeración.
"""
from math import log
from pages41 import para
from pages33 import dot, ctext, curve
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE
from build_v3 import wrap
from pages157 import _rtext, _whisk
from pages177 import _mix

X0, X1, T1 = 50, 1141, 789
POS = {}
B, M, R = 'Roboto-Bold', 'Roboto-Medium', 'Roboto-Regular'


def _low(items):
    """Borde inferior (en coordenadas desde arriba) del contenido, sin contar el pie."""
    lo = 0
    for x in items:
        if x['k'] == 'text':
            if x['y'] > 50:
                lo = max(lo, 842 - x['y'])
        elif x['k'] == 'path':
            ys = [v for op in x['ops'] for v in op[2::2]]
            if ys and min(ys) > 50:
                lo = max(lo, 842 - min(ys))
    return lo


def _head(it, x, y, s, col=GRAY):
    it.append(text(x, y, s, B, 8.4, col))


def _tabla(it, x, y, cols, rows, lead=13.0, size=8.6, heads=True, colors=None):
    """cols: [(rótulo, desplazamiento)]; la primera columna va en negrita."""
    if heads:
        for h, dx in cols:
            _head(it, x + dx, y, h)
        y += 4
        it.append(line_top(x, y, 1125, y, stroke=LINE, lw=0.7))
        y += lead - 2
    for k, r in enumerate(rows):
        for j, ((_h, dx), v) in enumerate(zip(cols, r)):
            c = colors[k] if colors and j == 0 else (NAVY if j == 0 else INK)
            it.append(text(x + dx, y, v, M if j == 0 else R, size, c))
        y += lead
    return y


def _eje(it, X, y0, y1, ticks, ref=None, fmt=None):
    fmt = fmt or (lambda v: ('%g' % v).replace('.', ',').replace('-', '−'))
    for v in ticks:
        it.append(line_top(X(v), y0, X(v), y1, stroke=GRAY if v == ref else LINE, lw=0.9 if v == ref else 0.5))
        ctext(it, X(v), y1 + 9, fmt(v), R, 7.4, GRAY)


def _lin(g0, g1, a, z):
    return lambda v: g0 + (g1 - g0) * (v - a) / (z - a)


def _logx(g0, g1, a, z):
    return lambda v: g0 + (g1 - g0) * (log(v) - log(a)) / (log(z) - log(a))


def _bosque(it, y, X, rows, xl, xr, ticks, ref=None, lead=15.0):
    """rows: (rótulo, valor, inferior, superior, texto, color)"""
    _eje(it, X, y - 9, y + lead * len(rows) - 6, ticks, ref)
    for lab, v, a, z, s, c in rows:
        it.append(text(xl, y + 3, lab, M, 8.6, INK))
        _whisk(it, X, y, a, z, c, lw=1.3)
        dot(it, X(v), y, 3.8, c)
        it.append(text(xr, y + 3, s, M, 8.4, c))
        y += lead


def _pares(it, y, X, rows, xl, xr, ticks, ca, cb, lead=14.0):
    """rows: (rótulo, valor a, valor b, texto)"""
    _eje(it, X, y - 8, y + lead * len(rows) - 6, ticks)
    for lab, a, b, s in rows:
        it.append(text(xl, y + 3, lab, M, 8.5, INK))
        it.append(line_top(X(a), y, X(b), y, stroke=LINE, lw=2))
        dot(it, X(a), y, 3.9, ca)
        dot(it, X(b), y, 3.9, WHITE, stroke=cb, lw=1.5)
        it.append(text(xr, y + 3, s, R, 8.4, INK))
        y += lead


def _leg(it, x, y, pares):
    for s, c, hueco in pares:
        dot(it, x + 4, y - 3, 3.6, WHITE if hueco else c, stroke=c, lw=1.4)
        it.append(text(x + 11, y, s, M, 8.0, INK))
        x += 11 + sw(s, M, 8.0) + 14


def _barra(it, x, y, w, partes, h=13):
    """partes: (valor en %, rótulo, color, color del texto)"""
    for v, s, c, ct in partes:
        d = w * v / 100.0
        it.append(rect_top(x, y, x + d, y + h, 1, fill=c, stroke=WHITE, lw=0.6))
        if s:
            ctext(it, x + d / 2, y + h - 3.6, s, B, 8.0, ct)
        x += d


# ------------------------------------------------------------------ contenido: (título, texto, ancho del texto, color, figura)
def f_cidival(it, x, y):
    _head(it, x, y, 'Prevalencia vital de bipolaridad (SCID), % (IC 95 %)')
    X = _lin(x + 205, x + 415, 0, 9)
    _bosque(it, y + 14, X, [('Aportan los TB según la CIDI', 1.0, 0.7, 1.3, '1,0 (0,7–1,3)', BLUE),
                            ('Aportan los TDM según la CIDI', 4.2, 1.6, 6.9, '4,2 (1,6–6,9)', RED),
                            ('Total', 5.2, 2.2, 8.1, '5,2 (2,2–8,1)', NAVY),
                            ('De ellos, TB I', 2.0, 0.1, 4.1, '2,0 (0,1–4,1)', GRAY)], x, x + 430, (0, 3, 6, 9), lead=14)


def f_johnson(it, x, y):
    _tabla(it, x, y, [('Qué predice a qué, en la misma semana', 0), ('Efecto lineal', 225), ('Efecto curvilíneo', 310),
                      ('Lectura', 410)],
           [('Depresión sobre manía', '+0,050', '−0,014', 'positivo y mínimo'),
            ('Manía sobre depresión', '+0,102', '−0,026', 'positivo y mínimo')])
    para(it, x, y + 53, 'Dos polos opuestos darían un signo negativo. El término curvilíneo indica que la asociación se aplana '
                        'cuando los síntomas son graves.', 520, size=8.6, lead=11.6, color=GRAY)


def f_latency(it, x, y):
    _head(it, x, y, 'HR de recibir antes el diagnóstico o el tratamiento (IC 95 %, escala logarítmica)')
    X = _logx(x + 235, x + 415, 0.25, 8)
    _bosque(it, y + 14, X, [('Ingreso involuntario: tratamiento', 4.40, 3.63, 5.62, '4,40 (3,63–5,62)', TEAL),
                            ('Ingreso involuntario: diagnóstico', 2.58, 2.18, 3.06, '2,58 (2,18–3,06)', TEAL),
                            ('Alcohol previo: diagnóstico', 0.48, 0.33, 0.71, '0,48 (0,33–0,71)', RED),
                            ('Otras sustancias previas: diagnóstico', 0.44, 0.31, 0.61, '0,44 (0,31–0,61)', RED)],
            x, x + 430, (0.25, 0.5, 1, 2, 4, 8), ref=1, lead=14)


def f_saunders(it, x, y):
    _head(it, x, y, 'Acuerdo entre la entrevista MINI y el clínico, %')
    for k, (lab, a, b) in enumerate((('Depresión mayor', 63, 87), ('Trastorno bipolar', 75, 28))):
        yy = y + 11 + 27 * k
        it.append(text(x, yy + 14, lab, B, 8.8, NAVY))
        for j, (s, v, c) in enumerate((('primera visita', a, BLUE), ('discordantes que coinciden después', b, OCHRE))):
            t = yy + 11.5 * j
            it.append(rect_top(x + 105, t, x + 105 + 2.0 * v, t + 9, 1, fill=c, stroke=None, lw=0))
            it.append(text(x + 111 + 2.0 * v, t + 7.6, '%d %%  %s' % (v, s), M, 8.2, INK))


def f_delta(it, x, y):
    _head(it, x, y, 'Diagnóstico con la CIDI en personas con ánimo bajo')
    G2 = _mix(GRAY, 0.45)
    for k, (lab, sub, pp) in enumerate((
            ('Sin diagnóstico previo', 'n = 429', [(24, 'TB 24 %', RED, WHITE), (36, 'TDM 36 %', BLUE, WHITE), (40, 'ninguno de los dos', G2, INK)]),
            ('Con TDM reciente', 'n = 441; 5 años o menos', [(31, 'TB 31 %', RED, WHITE), (69, 'sin TB', G2, INK)]))):
        t = y + 12 + 32 * k
        it.append(text(x, t + 7, lab, B, 8.8, NAVY))
        it.append(text(x, t + 17, sub, R, 8.0, GRAY))
        _barra(it, x + 130, t, 390, pp, h=17)


def f_impman(it, x, y):
    _head(it, x, y, 'BIS-11 total: de la manía a la eutimia o a la depresión')
    a, z = x + 175, x + 395
    Yv = lambda v: y + 72 - (v - 48) * 1.95
    for v in (50, 60, 70, 80):
        it.append(line_top(a, Yv(v), z, Yv(v), stroke=LINE, lw=0.5))
        _rtext(it, a - 7, Yv(v) + 2.6, str(v), R, 7.4, GRAY)
    for v0, v1, c, s in ((76, 76, RED, 'pasan a depresión (26): 76 y 76'), (64, 61, TEAL, 'pasan a eutimia (31): 64 y 61'),
                         (52, 51, GRAY, 'controles (48): 52 y 51')):
        it.append(line_top(a + 12, Yv(v0), z - 12, Yv(v1), stroke=c, lw=1.8))
        dot(it, a + 12, Yv(v0), 3.6, c)
        dot(it, z - 12, Yv(v1), 3.6, c)
        it.append(text(z + 4, Yv(v1) + 3, s, M, 8.4, c))
    ctext(it, a + 12, Yv(48) + 9, 'manía o mixto', R, 7.8, GRAY)
    ctext(it, z - 12, Yv(48) + 9, 'seguimiento', R, 7.8, GRAY)


def f_han(it, x, y):
    _leg(it, x + 200, y, [('con antidepresivo (62)', RED, False), ('sin él (62)', BLUE, True)])
    _head(it, x, y, 'Escala de Barratt en eutimia')
    X = _lin(x + 120, x + 380, 10, 70)
    _pares(it, y + 14, X, [('Total', 61.4, 57.2, '61,4 y 57,2; p = 0,011'), ('No planificación', 25.0, 22.7, '25,0 y 22,7; p = 0,010'),
                           ('Motora', 23.1, 22.4, '23,1 y 22,4; n. s.'), ('Atencional', 13.3, 12.1, '13,3 y 12,1; p = 0,035')],
           x, x + 395, (10, 30, 50, 70), RED, BLUE)


def f_autismo(it, x, y):
    _head(it, x, y, 'Jóvenes con TB en la cohorte COBY, % (P1423)')
    _leg(it, x + 235, y, [('con autismo (30)', RED, False), ('sin autismo (338)', BLUE, True)])
    X = _lin(x + 225, x + 425, 0, 100)
    _pares(it, y + 14, X, [('Baja reactividad del ánimo negativo', 93, 68, '93 y 68'), ('Ánimo deprimido', 60, 42, '60 y 42'),
                           ('Retraimiento social', 57, 32, '57 y 32'),
                           ('Años 2 a 4, enfermos casi siempre', 50, 25, '50 y 25')], x, x + 440, (0, 25, 50, 75, 100), RED, BLUE)


def f_bieder(it, x, y):
    _tabla(it, x, y, [('Qué dificulta el diagnóstico en el niño', 0), ('En qué se aparta del adulto', 200)],
           [('Comorbilidad', 'solapamiento con el TDAH, la agresividad y el trastorno de conducta'),
            ('Consumo', 'solapamiento con el uso de sustancias'),
            ('Trauma', 'la manía precedió al trauma en una muestra longitudinal de varones'),
            ('Tratamiento', 'respuesta atípica para lo esperable en el adulto')], lead=12.6)


def f_raio(it, x, y):
    _head(it, x, y, 'Exactitud equilibrada al separar TB (59) de controles (95), %')
    for k, (s, v, c) in enumerate((('Cognición y cognición social', 80.0, PURPLE), ('Solo cognición', 79.8, BLUE),
                                   ('Solo cognición social', 74.4, TEAL))):
        t = y + 11 + 16 * k
        it.append(text(x, t + 9, s, M, 8.6, INK))
        it.append(rect_top(x + 150, t, x + 150 + 3.0 * v, t + 11, 1, fill=c, stroke=None, lw=0))
        it.append(text(x + 156 + 3.0 * v, t + 9, ('%.1f' % v).replace('.', ','), B, 8.8, c))
    it.append(line_top(x + 300, y + 7, x + 300, y + 60, stroke=INK, lw=0.8, dash=[2, 2]))
    ctext(it, x + 300, y + 69, '50: azar', R, 7.6, GRAY)


def f_nimarko(it, x, y):
    _tabla(it, x, y, [('Jóvenes sanos (edad media, 13 años)', 0), ('n', 190), ('Tálamo al anticipar la ganancia', 225),
                      ('Conexión del tálamo', 390)],
           [('Riesgo familiar de TB', '40', 'activación menor (p = 0,04)', 'menor con el giro frontal'),
            ('Riesgo familiar de TDM', '41', 'sin esa reducción', 'referencia'),
            ('Sin riesgo familiar', '45', 'sin esa reducción', 'no se contrastó')])


def f_engs(it, x, y):
    _head(it, x, y, 'Evitación del daño (TCI), media según intento propio y suicidio en la familia')
    for k, (s, n, v, c) in enumerate((('Ni intento ni familia', 63, 15.3, GRAY), ('Solo familia', 14, 17.8, OCHRE),
                                      ('Solo intento', 16, 19.8, RED), ('Intento y familia', 7, 21.3, PURPLE))):
        t = y + 9 + 15.5 * k
        it.append(text(x, t + 9, '%s (%d)' % (s, n), M, 8.6, INK))
        it.append(rect_top(x + 150, t, x + 150 + 14.0 * v, t + 11, 1, fill=c, stroke=None, lw=0))
        it.append(text(x + 156 + 14.0 * v, t + 9, ('%.1f' % v).replace('.', ','), B, 8.8, c))


def f_vieta(it, x, y):
    _leg(it, x + 200, y, [('con comorbilidad (40)', RED, False), ('sin ella (89)', BLUE, True)])
    _head(it, x, y, 'TB I en remisión, %')
    X = _lin(x + 190, x + 400, 0, 100)
    _pares(it, y + 15, X, [('Ideación suicida', 88.9, 54.0, '88,9 y 54,0'), ('Primer episodio depresivo', 75.0, 39.3, '75,0 y 39,3'),
                           ('Suceso vital al inicio', 66.7, 43.8, '66,7 y 43,8'),
                           ('Intentos de suicidio', 37.5, 23.3, '37,5 y 23,3')], x, x + 415, (0, 25, 50, 75, 100), RED, BLUE, lead=16)


def _chip(it, x, y, s, c, w=78):
    it.append(rect_top(x, y - 9, x + w, y + 3, 5, fill=_mix(c, 0.20), stroke=c, lw=0.7))
    ctext(it, x + w / 2, y, s, B, 7.9, c)


def f_redes(it, x, y):
    for s, dx in (('Red en reposo', 0), ('Dopamina', 135), ('Serotonina', 225), ('Vía dopaminérgica propuesta', 320)):
        _head(it, x + dx, y, s)
    it.append(line_top(x, y + 4, 1125, y + 4, stroke=LINE, lw=0.7))
    for k, (s, d, h, v) in enumerate((('Sensoriomotora', 'aumenta', 'disminuye', 'nigroestriada'),
                                      ('Prominencia', 'aumenta', '', 'mesocorticolímbica'),
                                      ('Por defecto', 'disminuye', 'aumenta', ''))):
        t = y + 18 + 16.5 * k
        it.append(text(x, t, s, M, 8.8, NAVY))
        for w, dx in ((d, 135), (h, 225)):
            if w:
                _chip(it, x + dx, t, w, RED if w == 'aumenta' else BLUE)
            else:
                ctext(it, x + dx + 39, t, 'sin efecto descrito', R, 7.8, GRAY)
        it.append(text(x + 320, t, v or 'no se atribuye a una vía', R, 8.4, INK if v else GRAY))


def f_chen(it, x, y):
    _tabla(it, x, y, [('Temperamento', 0), ('Actividad en reposo: prefrontal medial y red por defecto', 95), ('Dopamina en plaquetas', 345)],
           [('Hipertímico', 'menor', 'mayor'), ('Depresivo', 'mayor', 'menor'), ('Ciclotímico e irritable', 'sin asociación', 'sin asociación')],
           lead=12.4)


def f_akiskal(it, x, y):
    _tabla(it, x, y, [('En la ciclotimia (L31)', 0), ('Fase alta', 125), ('Fase baja', 330)],
           [('Vitalidad', 'bienestar', 'falta de energía'), ('Trato', 'busca a los demás', 'ensimismamiento'),
            ('Pensamiento', 'agudo', 'paralizado'), ('Habla', 'locuaz', 'lacónica'),
            ('Confianza en sí', 'excesiva', 'escasa')])


def f_pacch(it, x, y):
    _tabla(it, x, y, [('Presentación', 0), ('Frecuencia', 112), ('Qué implica al elegir', 262)],
           [('Con psicosis', '≈ 75 % de las manías', 'eutimizante y antipsicótico si es incongruente (hasta el 30 %)'),
            ('Mixta', '30 %', 'aripiprazol, asenapina, carbamazepina, olanzapina o ziprasidona'),
            ('Ansiosa', 'muy frecuente', 'valproato, carbamazepina, olanzapina o quetiapina'),
            ('Ciclación rápida', '≥ 1/3 de los TB I', 'ningún fármaco superior en la manía; combinar en mantenimiento'),
            ('Polaridad dominante', '≈ 50 %', 'orienta el mantenimiento, no la fase aguda'),
            ('Estacional', '> 20 %', 'no ayuda a elegir el fármaco')], lead=12.0, size=8.3)


def f_singh(it, x, y):
    rows = [('Manía', 'aripiprazol, asenapina*, carbamazepina, cariprazina, clorpromazina, haloperidol, litio, olanzapina*, quetiapina*, '
                      'risperidona, valproato y ziprasidona', RED),
            ('Mixto', 'aripiprazol, asenapina, carbamazepina, cariprazina, olanzapina, quetiapina, risperidona*, valproato y ziprasidona', PURPLE),
            ('Depresión', 'cariprazina, lamotrigina, litio, lumateperona, lurasidona*, olanzapina con fluoxetina y quetiapina; ISRS o '
                          'bupropión solo añadidos, en segunda línea', BLUE),
            ('Mantenimiento', 'aripiprazol*, asenapina, lamotrigina, litio, olanzapina, quetiapina*, risperidona inyectable, valproato y ziprasidona*', TEAL)]
    for s, v, c in rows:
        it.append(text(x, y, s, B, 8.6, c))
        for ln in wrap(v, R, 8.4, 1125 - x - 78):
            it.append(text(x + 78, y, ln, R, 8.4, INK))
            y += 10.4
        y += 1.6
    it.append(text(x + 78, y, '* también con litio o valproato. La olanzapina con samidorfano figura en manía, mixto y mantenimiento.', R, 7.8, GRAY))


def f_gill(it, x, y):
    _head(it, x, y, 'Diferencia de medias en depresión unipolar, una sesión al 50 % (IC 95 %)')
    X = _lin(x + 90, x + 370, -6, 2)
    _bosque(it, y + 15, X, [('A las 2 h', -2.74, -4.72, -0.76, '−2,74 (−4,72 a −0,76)', TEAL),
                            ('A las 24 h', -3.32, -5.09, -1.55, '−3,32 (−5,09 a −1,55)', TEAL),
                            ('A la semana', -1.52, -4.07, 1.03, '−1,52 (−4,07 a 1,03)', GRAY)],
            x, x + 385, (-6, -4, -2, 0, 2), ref=0, lead=16)


PANELES = [
    # clave, claves citadas (para la cabecera), color, ancho del texto, título, texto, figura
    ('tempsub', 'P1432 (2025)', PURPLE, 500, 'Temperamento, cerebro en reposo y dopamina (P1432, 2025)',
     'En 122 personas con RMf y 25 con medida plaquetaria, el temperamento hipertímico y el depresivo se asociaron a perfiles opuestos; '
     'la serotonina no mostró relación. Es un correlato transversal, y la dopamina plaquetaria no equivale a la cerebral (E4).', f_chen),
    ('cidival', 'P1416 (2004)', RED, 500, 'La entrevista estructurada se equivoca en los dos sentidos (P1416, 2004)',
     'El estudio holandés NEMESIS volvió a entrevistar con la SCID a parte de su muestra. Confirmó un trastorno del espectro bipolar en 30 de '
     '74 personas con TB según la CIDI (41 %) y lo halló en 8 de 40 con depresión mayor (20 %). Como los deprimidos son muchos más, casi toda la '
     'prevalencia corregida procede de ellos (E4).', f_cidival),
    ('henna13', 'P1425 (2026)', RED, 500, 'Antidepresivos antes del diagnóstico bipolar e impulsividad posterior (P1425, 2026)',
     'De 124 bipolares en eutimia que empezaron por una depresión, los 62 tratados al inicio con antidepresivos de forma sistemática '
     'puntuaron más en impulsividad y en afecto negativo (24,9 frente a 22,1). El diseño transversal no distingue si el fármaco la '
     'aumentó o si se trató más a los más impulsivos (E4).', f_han),
    ('contrapol', 'P1418 (2011)', PURPLE, 480, 'Manía y depresión no son polos opuestos en el curso semanal (P1418, 2011)',
     'En 236 pacientes seguidos 72 semanas (14.045 observaciones con la LIFE-II; 94 % con TB I), los síntomas de un polo no redujeron los del '
     'otro. Cada polo se explicó sobre todo por su propio nivel previo, lo que apoya medirlos por separado (E4).', f_johnson),
    ('reward', 'P1427 (2022)', BLUE, 480, 'La recompensa antes de enfermar: riesgo bipolar frente a riesgo depresivo (P1427, 2022)',
     'En la tarea de incentivo monetario, los jóvenes sanos con familiares bipolares se distinguieron de los que los tenían deprimidos. En los primeros, la menor '
     'conexión del tálamo se asoció a más impulsividad y, a los 4,4 años de media, a menos conducta prosocial (E4).', f_nimarko),
    ('misdx24', 'P1417 (2021)', RED, 500, 'Bipolaridad entre quienes consultan por ánimo bajo: estudio Delta (P1417, 2021)',
     'De 924 británicos reclutados en línea y entrevistados con la CIDI, cumplía criterios de TB casi uno de cada cuatro sin diagnóstico previo y '
     'casi uno de cada tres con depresión mayor reciente. Estos bipolares habían enfermado antes y con más gravedad. La muestra es voluntaria y '
     'la CIDI yerra en ambos sentidos (p. %(cidival)d), de modo que son cifras de sospecha, no de prevalencia (E4, I).', f_delta),
    ('latency', 'P1420 (2015)', TEAL, 480, 'Qué acorta y qué alarga la demora dentro del servicio (P1420, 2015)',
     'En 1.364 adultos del sur de Londres con TB, la mediana desde la primera visita fue de 62 días hasta el diagnóstico (rango '
     'intercuartílico, 17–243) y de 31 hasta el tratamiento (4–122). Un diagnóstico previo de consumo retrasa el de TB (E4).', f_latency),
    ('dxstab19', 'P1421 (2021)', OCHRE, 500, 'El segundo contacto corrige la depresión mejor que la bipolaridad (P1421, 2021)',
     'En 493 pacientes ambulatorios se compararon la MINI y el juicio clínico. En la depresión mayor, los desacuerdos se resolvieron casi todos en '
     'el seguimiento; en el TB, solo una cuarta parte. El acuerdo inicial en el TB fue mayor con menos síntomas y mejor función (E4).', f_saunders),
    ('bpd', 'E6 · L31 (2005) | E · P1433 (2026)', PURPLE, 460, 'Ciclotimia o trastorno límite: la forma de la oscilación (L31, 2005; P1433, 2026)',
     'Akiskal sostiene que la oscilación rápida de la ciclotimia se confunde con el trastorno límite y propone distinguirlas por su forma: '
     'bifásica en la ciclotimia, casi siempre disfórica en el límite. Es opinión de experto (E6). El litio en el trastorno límite apenas se ha estudiado: en un varón de 21 años resistente a otros '
     'fármacos, 300 mg/día se siguieron de remisión de las autolesiones; un caso no permite inferir eficacia (E5).', f_akiskal),
    ('engs03', 'P1428 (2004)', PURPLE, 480, 'Evitación del daño e intentos de suicidio (P1428, 2004)',
     'En 100 bipolares eutímicos tratados con litio, la evitación del daño creció con los intentos de suicidio y con el antecedente familiar de '
     'suicidio. Quienes lo habían intentado habían enfermado antes. Los grupos son pequeños y la medida es posterior al intento (E4).', f_engs),
    ('impman09', 'P1419 (2010)', RED, 480, 'De la manía a la eutimia: qué se normaliza (P1419, 2010)',
     'El mismo grupo siguió a 108 pacientes con TB I. En las tareas de laboratorio la impulsividad se normalizó al remitir la manía; en la escala de '
     'Barratt siguió por encima de los controles, también en eutimia. La impulsividad es, por tanto, estado y rasgo a la vez (E4).', f_impman),
    ('misk21', 'P1426 (2023)', PURPLE, 480, 'La cognición social añade poco a la cognición para clasificar (P1426, 2023)',
     'Un clasificador con pruebas cognitivas y sociocognitivas separó a los bipolares de los controles. El entrenado en TB reconoció también la '
     'esquizofrenia, y a la inversa, y detectó el primer episodio psicótico, pero no el alto riesgo: el déficit es en gran parte común (E4).', f_raio),
    ('persdis', 'P1429 (2001)', RED, 480, 'Comorbilidad en el bipolar I en remisión (P1429, 2001)',
     'De 129 pacientes ambulatorios de Barcelona evaluados con la SCID-I y la SCID-II, 40 (31 %) tenían otro diagnóstico psiquiátrico. Los trastornos '
     'de la personalidad fueron los más frecuentes, sobre todo el histriónico y el límite. Con comorbilidad hubo más episodios depresivos (7,0 '
     'frente a 4,3 de media) y mixtos (1,5 frente a 0,5), más intentos y más inicio depresivo. El diseño es transversal (E4).', f_vieta),
    ('dmddhist', 'P1424 (2000)', OCHRE, 480, 'La tesis de la manía infantil como subtipo del desarrollo (P1424, 2000)',
     'El grupo de Biederman defendió que la manía infantil no es rara, sino difícil de reconocer, y propuso estudiarla como un subtipo del '
     'desarrollo. Esa lectura, sin episodios nítidos, es la que el DMDD vino a contener en 2013 (I). Es una revisión apoyada sobre todo en estudios del propio grupo (E6).', f_bieder),
    ('kidcomorb', 'P1422 (2014), P1423 (2016)', RED, 480, 'Bipolaridad y espectro autista (P1422, 2014; P1423, 2016)',
     'En adultos con síndrome de Asperger, casi siempre de muestras clínicas, el TB fue del 6 al 21,4 %, y en sus familiares cerca del 10 %. Con '
     'ISRS se describió activación o viraje hasta en el 54 % (P1422). En la cohorte COBY, 30 de 368 jóvenes con TB tenían además autismo: '
     'empezaron antes y con más TDAH y TOC, pero su curso mejoró como el del resto (P1423) (E4).', f_autismo),
    ('neuroman', 'P1430 (2020), P1431 (2024)', PURPLE, 470, 'Redes en reposo: dopamina y serotonina en sentidos opuestos (P1430, 2020; P1431, 2024)',
     'En sanos, los dos neurotransmisores modulan las redes al revés, y los autores proponen que ese desequilibrio favorecería la manía o la '
     'depresión: hipótesis mecanicista sin ensayo (P1430). En 43 bipolares y 51 controles, el TB pasó más tiempo en estados con la red por '
     'defecto y la sensoriomotora en oposición y menos en los de conexión global (P1431) (E4).', f_redes),
    ('guidecomp', 'E6 · P1436 (2025)', NAVY, 330, 'Fármacos por fase en 2025: seminario de The Lancet (P1436)',
     'Frente a las guías de 2014, la depresión suma cariprazina y lumateperona. Prevalencia anual del espectro: 1,5 % (TB I, 0,4; TB II, 0,3; '
     'subumbral, 0,8). En mantenimiento, el valproato rindió mejor entre 50 y 74 µg/mL en una cohorte (E6).', f_singh),
    ('guias25', 'E6 · P1435 (2020)', RED, 400, 'Cómo cambia la elección según la presentación de la manía (P1435, 2020)',
     'Las guías ordenan los fármacos por polo; esta revisión de Barcelona los ordena por presentación. La combinación de eutimizante y '
     'antipsicótico queda para la manía grave o con psicosis incongruente, y conviene simplificar en el mantenimiento. Resume ensayos y añade el juicio '
     'de los autores (E6).', f_pacch),
    ('ketabd', 'E2 · P1437 (2025)', TEAL, 480, 'Óxido nitroso, otro antagonista NMDA: sin respaldo en el TB (P1437, 2025)',
     'El metaanálisis reúne siete ensayos y 247 participantes. El alivio de una inhalación se pierde a la semana. En el único ensayo en depresión '
     'bipolar (25 pacientes, al 25 %) no superó al comparador a las 24 horas (−16,2 y −14,6 puntos; p = 0,56). Con '
     'sesiones repetidas, un ensayo de 2025 (n = 81) dio −1,9 puntos (−3,9 a 0,0) en la depresión mayor (E2).', f_gill),
]


def _cab(items, claves):
    """Añade las claves nuevas a la línea de fuentes de la cabecera, antes de las remisiones."""
    c = [x for x in items if x['k'] == 'text' and 34 < 842 - x['y'] < 60 and x['size'] < 10 and ('relación con' in x['text'] or ' | ' in x['text'])]
    assert len(c) == 1, [x['text'] for x in c]
    x = c[0]
    add = claves if claves[0] == 'E' else 'E · ' + claves
    s = x['text']
    i = s.rfind(' | relación con')
    s = s[:i] + ' | ' + add + s[i:] if i > 0 else s + ' | ' + add
    assert sw(s, x['font'], x['size']) < 1092, (sw(s, x['font'], x['size']), s)
    x['text'] = s


def _clozapina(it):
    """clozed: panel dentro de la tarjeta «Discrepancias entre ediciones», cuyo tercio inferior queda libre."""
    x, y, w = 64, 596, 470
    it.append(line_top(x, y - 18, x + w, y - 18, stroke=LINE, lw=0.8))
    it.append(text(x, y, 'Antes de los manuales: la revisión del NIMH (P1434, 1998)', B, 11, NAVY))
    y = para(it, x, y + 18, 'Frye y colaboradores reunieron las series abiertas de clozapina en el trastorno bipolar y el esquizoafectivo y ya señalaron el '
             'perfil que repiten las ediciones posteriores: más antimaníaca que antidepresiva. En una serie de 25 pacientes con manía resistente '
             '(15 esquizoafectivos y 10 bipolares) respondió el 72 % en monoterapia, con más mejoría en los bipolares y en quienes no ciclaban '
             'con rapidez. Es una revisión narrativa de estudios sin grupo de control (E5 y E6).', w, size=9.4, lead=13, color=GRAY)
    assert y < 765


def componer(pages, pos, paneles, tope=713, piso=640):
    """Compone cada panel en el hueco inferior de su lámina; tope: ordenada máxima admitida para el borde superior."""
    POS.update(pos)
    hechos = []
    for clave, cab, col, ancho, tit, txt, fig in paneles:
        items = pages[pos[clave]]
        t0 = _low(items) + 9
        assert piso < t0 <= tope, (clave, t0)
        it = []
        it.append(rect_top(X0, t0, X1, T1, 8, fill=WHITE, stroke=LINE, lw=0.8))
        it.append(rect_top(X0, t0, X0 + 5, T1, 2, fill=col, stroke=None, lw=0))
        it.append(text(X0 + 18, t0 + 17, tit, B, 11.2, NAVY))
        assert sw(tit, B, 11.2) < 1050
        s = txt
        for k in ('cidival', 'twins', 'rg'):
            s = s.replace('%%(%s)d' % k, str(pos.get(k)))
        aire = T1 - t0
        for size, lead in ((10.8, 14.6), (10.4, 14.0), (10.0, 13.4), (9.4, 12.8), (9.1, 12.2), (8.8, 11.6), (8.5, 11.1), (8.2, 10.6)):
            n = len(wrap(s, R, size, ancho))
            if 32 + lead * (n - 1) + 6 <= aire:
                break
        else:
            raise AssertionError((clave, 'texto', n, aire))
        para(it, X0 + 18, t0 + 32, s, ancho, size=size, lead=lead, color=GRAY)
        fx = X0 + 18 + ancho + 36
        n0 = len(it)
        yf = t0 + (17 if sw(tit, B, 11.2) + X0 + 18 < fx - 12 else 30)
        if fig:
            fig(it, fx, yf)
        sub = it[n0:] or it[-1:]
        lo = _low(sub)
        der = max(x['x'] + sw(x['text'], x['font'], x['size']) for x in sub if x['k'] == 'text')
        if lo > T1 - 3 or der > 1134:
            hechos.append(('EXCESO', clave, round(lo - T1 + 3, 1), round(der - 1134, 1)))
        items.extend(it)
        _cab(items, cab)
        hechos.append((clave, pos[clave], round(aire), size))
    return hechos


def apply(pages, pos):
    hechos = componer(pages, pos, PANELES)
    _clozapina(pages[pos['clozed']])
    _cab(pages[pos['clozed']], 'E5 · P1434 (1998)')
    return hechos
