"""Atlas v4.0 · lote 30 · densificación (fase 4): añadidos a tres láminas replayadas con hueco grande.

Medición del 2-dic-2026 sobre el PDF de 708 pp. (criterio de inventario_v40.py: fin del cuerpo < 67 % de la página): 14 láminas
con hueco grande y 52 con hueco medio. Este lote rellena tres de las grandes, en prosa completa y con fuentes verificadas:

· «Espectro: epidemiología y carga depresiva» (cap. 2): cuánto mide el espectro según cómo se defina, con las cifras de Goodwin y
  Jamison (L13, pp. 174–175) frente a las de Merikangas (P155), y la discrepancia entre las dos lecturas de la NCS-R.
· «Funcionamiento, cognición y síntomas residuales en la eutimia» (cap. 6): lo que cuantifica la revisión de Gitlin y Miklowitz
  (P294, texto completo en PMC7213058), con la diferencia frente a la tabla 4-5 de Goodwin y Jamison (L13, p. 142).
· «Cuando los ensayos discrepan: cómo razona una guía» (cap. 11): las tablas 1 y 2 de CANMAT/ISBD 2018 (P91, texto completo en
  PMC5947163), nivel de evidencia y línea de tratamiento.

No se añaden claves nuevas. No prescriptivo.
"""
from pages41 import panel, para
from layout31 import text, rect_top, line_top, sw
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, PURPLE, LINE
from pages54 import _tab
import layout31 as L


def _retag(items, prefix, old, new):
    tags = [x for x in items if x['k'] == 'text' and x['text'].startswith(prefix)]
    assert len(tags) == 1, (prefix, len(tags))
    assert old in tags[0]['text'], (old, tags[0]['text'])
    tags[0]['text'] = tags[0]['text'].replace(old, new, 1)
    assert sw(tags[0]['text'], tags[0]['font'], tags[0]['size']) < 1095, tags[0]['text']


def _free(items, t0, n):
    low = [x for x in items if x['k'] == 'text' and t0 - 4 < (842 - x['y']) < 790]
    assert not low, ('p. %d: la franja inferior no está libre' % n, [x['text'] for x in low][:3])


# ------------------------------------------------------------------ cap. 2 · espectro
T_SPEC = 'Espectro: epidemiología y carga depresiva'


def add_spec(items, n):
    t0, t1 = 562.0, 778.0
    _free(items, t0, n)
    _retag(items, 'E · P118, P144, P147, P155–P157', '| I · definiciones de subumbral', '| L13, pp. 174–175 | I · definiciones de subumbral')
    panel(items, 50, t0, 1141, t1, 'Cuánto mide el espectro según cómo se defina (1998–2007)', accent=PURPLE)
    rows = [
        ['Zúrich (Angst 1998)', 'Hipomanía o manía DSM-IV; cuatro entrevistas en 12 años', '5,5 %'],
        ['Zúrich, ampliado', 'Lo anterior más la hipomanía breve, recurrente o esporádica (2,8 %)', '8,3 %'],
        ['EE. UU., MDQ (Hirschfeld)', 'Cuestionario de cribado en más de 85 000 adultos; fiabilidad incierta', '3,7 %'],
        ['NCS-R (Kessler 2006)', 'I 1,4 + II 1,6 + subumbral 1,4: euforia o irritabilidad con dos síntomas ≥ 4 días e historia '
         'de depresión mayor', '4,4 %'],
        ['NCS-R (Merikangas 2007)', 'I 1,0 + II 1,1 + subumbral 2,4: hipomanía recurrente sin depresión mayor o con menos '
         'síntomas de los exigidos (P155)', '4,5 %'],
    ]
    _tab(items, 68, t0 + 48, [170, 470, 60], ['Estudio', 'Qué se cuenta', 'Vital'], rows, size=8.8, lead=10.8, pad=3.2,
         where='spec-def', ymax=t1 - 6)
    x, w = 806, 318
    y = para(items, x, t0 + 48, 'Goodwin y Jamison recogen prevalencias vitales de 3,0 a 8,3 % para distintos tramos del '
             'espectro y advierten que, cuanto más se extiende, menor es la fiabilidad diagnóstica (L13, p. 175).', w,
             size=9.0, lead=11.6, color=INK)
    y = para(items, x, y + 8, 'Discrepancia de fuente: la misma muestra de la NCS-R da 1,4 % de bipolar I y 1,4 % de '
             'subumbral en la lectura de Kessler (citada por Goodwin y Jamison) y 1,0 % y 2,4 % en la de Merikangas, porque '
             'el subumbral se define de otra manera. En la primera, el subumbral era más frecuente en varones (1,7 frente a '
             '1,0 %).', w, size=9.0, lead=11.6, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_spec: hasta %.0f' % y)


# ------------------------------------------------------------------ cap. 6 · funcionamiento
T_FUNC = 'Funcionamiento, cognición y síntomas residuales en la eutimia'


def add_func(items, n):
    t0, t1 = 542.0, 778.0
    _free(items, t0, n)
    _retag(items, 'E · RN P294 (93 artículos, 2017)', '| relación con', '| L13, p. 142 | relación con')
    panel(items, 50, t0, 1141, t1, 'La función va por detrás: lo que cuantifica la revisión de 2017 (P294, texto completo)',
          accent=TEAL)
    xl, xb0, xb1 = 68, 250, 560

    def X(v):
        return xb0 + (xb1 - xb0) * v / 100.0
    items.append(text(xl, t0 + 52, 'McLean-Harvard, primer episodio maníaco (Tohen 2000)', 'Roboto-Medium', 9.2, INK))
    y = t0 + 64
    for when, arms in (('A los 6 meses', [('sindrómica', 84, TEAL), ('funcional', 30, RED)]),
                       ('A los 2 años', [('sindrómica', 98, TEAL), ('funcional', 38, RED)])):
        items.append(text(xl, y + 12, when, 'Roboto-Medium', 8.8, NAVY))
        for arm, v, col in arms:
            items.append(text(xl + 92, y + 12, arm, 'Roboto-Regular', 8.4, GRAY))
            items.append(rect_top(xb0, y + 3, X(v), y + 14, 2, fill=col))
            items.append(text(X(v) + 5, y + 12, '%d %%' % v, 'Roboto-Regular', 8.4, INK))
            y += 16
        y += 10
    base = y - 6
    items.append(line_top(xb0, t0 + 62, xb0, base, stroke=INK, lw=0.7))
    items.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 50, 100):
        items.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        items.append(text(X(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    y = para(items, xl, base + 30, 'Recuperación sindrómica frente a vuelta al funcionamiento premórbido, según la revisión. '
             'Goodwin y Jamison dan para la misma cohorte, con seguimiento de hasta 4 años, 98 % sindrómica, 72 % sintomática y '
             '43 % funcional (L13, p. 142): el periodo y la definición no coinciden.', 500, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_func: gráfico hasta %.0f' % y)
    x, w = 600, 522
    y = t0 + 52
    for head, body in (
        ('Qué explica la discapacidad', 'En STEP-BD, la gravedad de la depresión explicó el 61 % de la varianza del '
         'funcionamiento global, aunque todos empezaron deprimidos. En un estudio de 4 años, la depresión y una sola medida '
         'cognitiva (el recuerdo diferido libre) explicaron el 36 %; el neuroticismo explicó el 24 % del funcionamiento '
         'social en otro.'),
        ('Cognición en la eutimia', 'Los metaanálisis sitúan el deterioro cognitivo de los pacientes eutímicos entre un 30 y '
         'un 57,7 %, en todos los dominios estudiados, con tamaños de efecto de 0,26 a 0,63.'),
        ('Coste y tratamiento', 'Se estima que el 79 % del coste social del trastorno es indirecto, sobre todo laboral. Las '
         'psicoterapias, casi todas psicoeducativas, redujeron las recaídas (OR 0,57; IC 95 % 0,39–0,82) en una revisión de '
         '2006. Cifras tal como las resume P294, con sus fuentes primarias.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_func: texto hasta %.0f' % y)


# ------------------------------------------------------------------ cap. 11 · cómo razona una guía
T_GUIDE = 'Cuando los ensayos discrepan: cómo razona una guía'


def add_guide(items, n):
    t0, t1 = 506.0, 778.0
    _free(items, t0, n)
    _retag(items, 'F · P91 (figs. 2, 4, 5, 7 y 8', '«Reconciling conflicting data»)', '«Reconciling conflicting data»; tablas 1 y 2)')
    panel(items, 50, t0, 1141, t1, 'Dos escalas que se cruzan: nivel de evidencia y línea de tratamiento (CANMAT/ISBD 2018)',
          accent=NAVY)
    lev = [
        ['1', 'Metaanálisis con intervalo de confianza estrecho, o ECA doble ciego replicado con placebo o comparador activo '
         '(n ≥ 30 por brazo activo).'],
        ['2', 'Metaanálisis con intervalo amplio, o un solo ECA doble ciego con placebo o comparador activo (n ≥ 30 por brazo).'],
        ['3', 'Al menos un ECA doble ciego con n de 10 a 29 por brazo, o datos administrativos del sistema sanitario.'],
        ['4', 'Ensayo no controlado, casos anecdóticos u opinión de expertos.'],
    ]
    _tab(items, 68, t0 + 48, [44, 470], ['Nivel', 'Tabla 1 · qué evidencia de eficacia'], lev, size=8.8, lead=10.8, pad=3.2,
         where='guide-lev', ymax=t1 - 6)
    lin = [
        ['Primera', 'Nivel 1 o 2 de eficacia, apoyo clínico de seguridad y tolerabilidad y sin riesgo de viraje.'],
        ['Segunda', 'Nivel 3 o superior, con apoyo clínico de seguridad y tolerabilidad y riesgo de viraje bajo.'],
        ['Tercera', 'Nivel 4 o superior, con apoyo clínico de seguridad y tolerabilidad.'],
        ['No recomendado', 'Nivel 1 de falta de eficacia, o nivel 2 de falta de eficacia más opinión de expertos.'],
    ]
    _tab(items, 612, t0 + 48, [96, 416], ['Línea', 'Tabla 2 · qué hace falta'], lin, size=8.8, lead=10.8, pad=3.2,
         where='guide-lin', ymax=t1 - 6)
    yy = t0 + 172
    items.append(line_top(68, yy, 1123, yy, stroke=LINE, lw=0.6))
    y = para(items, 68, yy + 18, 'En la edición de 2018 los tamaños muestrales mínimos por nivel son nuevos, y los datos '
             'administrativos cuentan como nivel 3, igual que un ensayo pequeño. Los conflictos mayores entre datos se '
             'explican en recuadros (las figuras que resume esta lámina). Además, la guía puntúa por separado la seguridad, '
             'la tolerabilidad y el riesgo de viraje de cada fármaco, en fase aguda y de mantenimiento, y con todo ello ordena '
             'jerárquicamente las opciones de primera y segunda línea en manía, depresión y mantenimiento del bipolar I (P91).',
             1050, size=9.0, lead=11.8, color=INK)
    y = para(items, 68, y + 6, 'Lectura del atlas: por eso la línea no es un recuento. Un fármaco con nivel 1 puede bajar de '
             'línea por seguridad (la olanzapina en la manía, segunda línea pese a su nivel 1 de eficacia, P91), y uno con nivel 3 puede ser segunda línea si se tolera '
             'bien.', 1050, size=9.0, lead=11.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_guide: hasta %.0f' % y)


ADD_OLD = {T_SPEC: add_spec}                          # lámina replayada de la v3.11
ADD_NEW = {T_FUNC: add_func, T_GUIDE: add_guide}     # láminas de función nueva (pages44, pages41)

# ------------------------------------------------------------------ cap. 8 · comorbilidad (lote 31)
T_COMOR = 'Comorbilidad bipolar: alcohol y ansiedad, con su fecha'


def add_comor(items, n):
    t0, t1 = 548.0, 780.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; ECA 1990', '| E · opinión de expertos, 2007', '| E · P657–P659 (2015–2016) | E · opinión de expertos, 2007')
    panel(items, 50, t0, 1141, t1, 'Las mismas preguntas, nueve años después: tres metaanálisis de 2015 y 2016', accent=OCHRE)
    xl, xb0, xb1 = 68, 300, 540

    def X(v):
        return xb0 + (xb1 - xb0) * v / 60.0
    y = t0 + 44
    for head, rows in (
        ('Encuestas nacionales de población, 9 encuestas, 218 397 personas (P658)',
         [('cualquier trastorno por sustancias', 33, RED), ('trastorno por alcohol', 24, RED), ('drogas ilegales', 17, RED)]),
        ('Pacientes en tratamiento, 78 estudios, 1990–2015 (P657)',
         [('alcohol', 42, RED), ('cannabis', 20, RED), ('otras drogas ilegales', 17, RED)]),
        ('Ansiedad a lo largo de la vida, 40 estudios, 14 914 personas (P659)',
         [('cualquier trastorno de ansiedad', 45, PURPLE)]),
    ):
        items.append(text(xl, y + 10, head, 'Roboto-Medium', 8.8, NAVY))
        y += 15
        for lab, v, col in rows:
            items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
            items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
            items.append(text(X(v) + 5, y + 10, '%d %%' % v, 'Roboto-Regular', 8.4, INK))
            y += 13
        y += 5
    y = para(items, xl, y + 9, 'Prevalencias (%) en personas con trastorno bipolar, sin distinguir subtipos. Estudios transversales.', 480, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_comor: gráfico hasta %.0f' % y)
    x, w = 600, 522
    y = t0 + 44
    for head, body in (
        ('Cuánto más que en la población general', 'En las encuestas de población, tener un trastorno bipolar multiplicaba '
         'por 4,1 la probabilidad de un trastorno por alcohol (OR 4,09; IC 95 % 3,37–4,96) y por 5,0 la de un trastorno por '
         'drogas ilegales (OR 4,96; 3,98–6,17). En cinco muestras con controles, la ansiedad era tres veces más frecuente (RR '
         '3,22; 2,41–4,29).'),
        ('Qué cambia respecto a 2007', 'El 46 % de alcohol del ECA (Regier 1990) se refería solo al TB I; las encuestas '
         'posteriores, que agrupan los subtipos, dan un 24 %, y las muestras clínicas, un 42 %. La cifra de ansiedad apenas se '
         'mueve: 42 % en McElroy 2001 y 45 % (IC 95 % 40–51) en el metaanálisis.'),
        ('Discrepancia por subtipo', 'Mantere 2006 halló más ansiedad en el TB II (56,5 %) que en el TB I (35,6 %), pero el '
         'metaanálisis de 13 estudios con ambos subtipos no encontró diferencia (RR 1,07; 0,96–1,20); tampoco la hubo para las '
         'sustancias en las muestras clínicas. La heterogeneidad entre estudios fue alta y quedó sin explicar.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_comor: texto hasta %.0f' % y)


ADD_NEW[T_COMOR] = add_comor

# ------------------------------------------------------------------ cap. 8 · periparto (lote 32)
T_PERI = 'Periparto: ventana, riesgo y vigilancia'


def add_peri(items, n):
    t0, t1 = 568.0, 782.0
    _free(items, t0, n)
    _retag(items, 'F · ventana según el sistema', '| I · qué registra', '| E · P660–P662 (2006–2013) | I · qué registra')
    panel(items, 50, t0, 1141, t1, 'Cuándo y para quién: tres estudios que fechan el riesgo (2006–2013)', accent=PURPLE)
    xl, xb0, xb1 = 68, 290, 530

    def X(v):
        return xb0 + (xb1 - xb0) * v / 80.0
    items.append(text(xl, t0 + 52, 'Riesgo de un episodio afectivo mayor por embarazo y posparto (P661)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 62
    for lab, v, col in (('Bipolar I (980 mujeres)', 50, PURPLE), ('Bipolar II (232 mujeres)', 40, PURPLE),
                        ('Depresión recurrente (573)', 40, GRAY)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, '≈ %d %%' % v, 'Roboto-Regular', 8.4, INK))
        y += 15
    y = para(items, xl, y + 8, 'Cohorte del Reino Unido, 1785 mujeres con 3017 nacidos vivos. Más de dos tercios tuvieron al menos un '
             'episodio perinatal en la vida. La mayoría empezó en el primer mes tras el parto, y la manía o la psicosis, antes '
             'que la depresión.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_peri: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 48
    for head, body in (
        ('Durante el embarazo', 'En 89 embarazadas con trastorno bipolar, eutímicas al concebir, el 71 % tuvo al menos una '
         'recaída en la gestación. Dejar el eutimizante duplicó el riesgo, acortó más de cuatro veces la latencia y multiplicó '
         'por cinco las semanas de enfermedad; la retirada brusca acortó la latencia once veces respecto a la gradual. El 74 % '
         'de las recaídas fue depresiva o mixta y el 47 %, en el primer trimestre (Viguera 2007, P660).'),
        ('Los días de más riesgo', 'En el registro danés de 1973–2005, las primíparas tuvieron el mayor riesgo de un primer '
         'ingreso psiquiátrico entre los días 10 y 19 tras el parto (RR 7,31; IC 95 % 5,44–9,81); en los padres no hubo '
         'exceso (Munk-Olsen 2006, P662).'),
        ('Lectura con las cifras de arriba', 'El 66 % frente al 23 % del metaanálisis (P41) se refiere al posparto según se '
         'tomara o no profilaxis en el embarazo; el 71 % de Viguera, a la gestación. Son ventanas distintas y no se suman.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 7
    if y > t1 - 4:
        L.WARN.append('add_peri: texto hasta %.0f' % y)


ADD_OLD[T_PERI] = add_peri

# ------------------------------------------------------------------ cap. 12 · redes (lote 32)
T_NMA = 'Metaanálisis en red: manía (2022) y depresión bipolar (2024)'


def add_nma(items, n):
    t0, t1 = 552.0, 780.0
    _free(items, t0, n)
    _retag(items, 'E · P559 (2022), P560 (2024)', 'P560 (2024) |', 'P560 (2024); P83 (2011), P86 (2020), P84 (2023) |')
    panel(items, 50, t0, 1141, t1, 'Cinco redes en orden de publicación: qué se mantiene y qué cambia (2011–2024)', accent=NAVY)
    rows = [
        ['2011 · Cipriani (P83)', 'Manía', '68 · 16 073', 'Diez fármacos superan al placebo; el haloperidol encabeza (DME −0,56). '
         'Gabapentina, lamotrigina y topiramato, no.'],
        ['2020 · Bahji (P86)', 'Depresión', '50 · 11 448', 'Divalproato, olanzapina con fluoxetina, olanzapina, quetiapina, '
         'cariprazina y lamotrigina, sí; litio, aripiprazol e ISRS, no.'],
        ['2022 · Kishi (P559)', 'Manía', '72 · 16 442', 'Trece fármacos superan al placebo en respuesta.'],
        ['2023 · Yildiz (P84)', 'Depresión', '101 · 20 081', 'Con confianza moderada, siete opciones: de olanzapina con fluoxetina '
         '(DME 0,41) a lamotrigina (0,16).'],
        ['2024 · Li (P560)', 'Depresión', '16 · 7 234', 'Solo los cinco antipsicóticos aprobados por la FDA.'],
    ]
    _tab(items, 68, t0 + 46, [140, 70, 80, 400], ['Red', 'Fase', 'ECA · pacientes', 'Resultado principal'], rows, size=8.6,
         lead=10.6, pad=3.0, where='nma', ymax=t1 - 6)
    x, w = 838, 286
    y = t0 + 46
    for head, body in (
        ('Lo que concluía la red de 2011', 'En la manía, los antipsicóticos superaron en conjunto a los eutimizantes, y la '
         'olanzapina, la quetiapina y la risperidona causaron menos abandonos que el litio.'),
        ('Discrepancias', 'El divalproato es eficaz en la red de 2020, pero no figura entre las opciones con confianza '
         'moderada en la de 2023. La lurasidona no alcanza el umbral en el conjunto de 2020, pero sí en el bipolar I. '
         'En 2023, los antidepresivos parecen eficaces como clase, con más viraje que los antipsicóticos.'),
    ):
        y = para(items, x, y, head, w, size=9.6, lead=12.2, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=8.8, lead=11.2, color=INK) + 7
    if y > t1 - 4:
        L.WARN.append('add_nma: texto hasta %.0f' % y)


ADD_NEW[T_NMA] = add_nma

# ------------------------------------------------------------------ cap. 10 · respuesta al litio (lote 33)
T_LIRESP = 'Respuesta al litio y biomarcadores digitales'


def add_liresp(items, n):
    t0, t1 = 572.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · ConLiGen (P107)', '| G · ideograma', '| E · P663–P665 (2002–2018) | G · ideograma')
    panel(items, 50, t0, 1141, t1, 'Antes y después del locus: familia, clínica y carga poligénica (2002–2018)', accent=PURPLE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 80.0
    items.append(text(xl, t0 + 50, 'Respuesta inequívoca al litio profiláctico (Grof 2002, P663)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, col in (('Familiares bipolares de respondedores (24)', 67, PURPLE), ('Serie consecutiva de una clínica (40)', 35, GRAY)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, '%d %%' % v, 'Roboto-Regular', 8.4, INK))
        y += 15
    y = para(items, xl, y + 8, 'Familiares identificados en las familias de 106 respondedores; p = 0,014. La agrupación familiar es el '
             'argumento clínico más antiguo para buscar una base genética de la respuesta.', 470, size=8.4, lead=10.8, color=GRAY)
    y = para(items, xl, y + 8, 'Lo que mejor predecía la respuesta en 2010 seguía siendo el perfil clínico: remisiones completas, '
             'curso episódico, historia familiar bipolar, poca comorbilidad y una presentación próxima a la descripción de '
             'Kraepelin (Grof 2010, P664).', 470, size=8.8, lead=11.4, color=INK)
    if y > t1 - 6:
        L.WARN.append('add_liresp: izquierda hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('Carga poligénica de esquizofrenia', 'En 2586 pacientes de ConLiGen evaluados entre 2008 y 2013, una carga poligénica '
         'baja para esquizofrenia se asoció con mejor respuesta a largo plazo: frente al decil más alto, la OR de respuesta fue '
         '3,46 (IC 95 % 1,42–8,41) en el primer decil y 2,03 (0,86–4,81) en el noveno. El análisis combinado señaló 15 loci, '
         'relacionados con el complejo HLA y con citocinas inflamatorias (Amare 2018, P665).'),
        ('Lectura', 'Las tres líneas apuntan en la misma dirección que la lámina: la respuesta al litio es en parte un rasgo '
         'heredable y se parece más al cuadro clásico. Ninguna ofrece todavía una prueba para decidir en un paciente concreto; '
         'la falta de respuesta llega a cerca del 30 % según el mismo trabajo.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_liresp: texto hasta %.0f' % y)


ADD_OLD[T_LIRESP] = add_liresp

# ------------------------------------------------------------------ cap. 16 · suicidio (lote 33)
T_SUIC = 'Suicidio bipolar: mortalidad estandarizada y riesgo vital'


def add_suic(items, n):
    t0, t1 = 566.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; estudios de 1937 a 2005)', '| E · opinión de expertos, 2007',
           '| E · P666–P668 (2011–2019) | E · opinión de expertos, 2007')
    panel(items, 50, t0, 1141, t1, 'Después de 2007: un metaanálisis de mortalidad, un registro nacional y la tentativa', accent=RED)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 20.0
    items.append(text(xl, t0 + 50, 'Riesgo absoluto de suicidio hasta 36 años tras el primer contacto, Dinamarca (%) (P667)',
                      'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, col in (('Varones con TB y autolesión', 17.08, RED), ('Varones con TB', 7.77, RED),
                        ('Mujeres con TB', 4.78, RED), ('Varones sin trastorno', 0.72, GRAY), ('Mujeres sin trastorno', 0.26, GRAY)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, max(X(v), xb0 + 1.5), y + 12, 2, fill=col))
        items.append(text(max(X(v), xb0 + 1.5) + 5, y + 10, ('%.2f' % v).replace('.', ',') + ' %', 'Roboto-Regular', 8.4, INK))
        y += 14
    y = para(items, xl, y + 8, '176 347 personas nacidas entre 1955 y 1991, seguidas desde su primer contacto con los servicios '
             'especializados (mediana de 18 años), con cinco controles por persona. El abuso de sustancias y la depresión '
             'comórbida también elevaban el riesgo.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_suic: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('Mortalidad estandarizada', 'En 31 estudios, la razón de mortalidad por suicidio fue 14,44 (IC 95 % 12,43–16,78), la '
         'de muerte violenta de otro tipo, 3,68, y la de cualquier causa, 2,05; la heterogeneidad fue muy alta (I² 96 %). '
         'Las causas naturales también estaban elevadas, sobre todo las respiratorias (2,92) y las circulatorias (1,73) '
         '(Hayes 2015, P666).'),
        ('Tentativa', 'En 79 estudios con 33 719 pacientes, un 33,9 % (IC 95 % 31,3–36,6) había hecho al menos una tentativa; la '
         'cifra era mayor en mujeres, en el bipolar I, en el no especificado y en la ciclación rápida (Dong 2019, P668).'),
        ('Discrepancia con las cifras clásicas', 'El riesgo vital del 19 % de las series antiguas (arriba) baja al 4,8–7,8 % '
         'en el registro danés, cuyos autores advierten que sus estimaciones son menores que las más citadas; la razón de '
         'mortalidad metaanalítica queda algo por debajo del intervalo de 15–22.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 7
    if y > t1 - 4:
        L.WARN.append('add_suic: texto hasta %.0f' % y)


ADD_NEW[T_SUIC] = add_suic

# ------------------------------------------------------------------ cap. 16 · genética del suicidio (lote 34)
T_SUIGEN = 'Genética del suicidio: gemelos y adopción'


def add_suigen(items, n):
    t0, t1 = 566.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; tablas 8–2 y 8–3', '| G · % calculados', '| E · P669–P670 (2011–2019) | G · % calculados')
    panel(items, 50, t0, 1141, t1, 'Del gemelo al genoma: un registro nacional y un GWAS (2011–2019)', accent=PURPLE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 4.0
    items.append(text(xl, t0 + 50, 'Suicidio en familiares de 83 951 suicidas, Suecia 1952–2003 (OR frente a controles; P669)',
                      'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, txt in (('Hermanos completos (50 % genético)', 3.1, '3,1 [2,8–3,5]'), ('Hijos (50 % genético)', 2.0, '2,0 [1,9–2,2]'),
                        ('Medio hermanos maternos (25 %)', 1.7, '1,7 [1,1–2,7]')):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=PURPLE))
        items.append(text(X(v) + 5, y + 10, txt, 'Roboto-Regular', 8.4, INK))
        y += 15
    items.append(line_top(X(1), t0 + 60, X(1), y, stroke=GRAY, lw=0.6))
    y = para(items, xl, y + 10, 'A igual parentesco genético, los hermanos (más ambiente compartido) tenían más riesgo que los hijos; '
             'a igual ambiente, los hermanos completos más que los medio hermanos. Los autores concluyen que la agregación es '
             'sobre todo genética, con una parte de ambiente familiar compartido. Población total de 11,4 millones; la línea '
             'marca OR = 1.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_suigen: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('El primer GWAS grande de la tentativa', 'El Psychiatric Genomics Consortium comparó, dentro de cada diagnóstico, a '
         'quienes habían hecho una tentativa con quienes no: en el trastorno bipolar, 3264 frente a 5500. Halló tres loci '
         'significativos, uno de ellos en el bipolar, que no se replicaron en UK Biobank ni en iPSYCH. La carga poligénica de '
         'depresión mayor se asoció con la tentativa en los tres trastornos, pero explicó muy poco: un 0,24 % de la varianza '
         'en el bipolar (Mullins 2019, P670).'),
        ('Lectura', 'Los dos trabajos coinciden con la lámina en que la conducta suicida tiene un componente heredable en parte '
         'distinto del propio trastorno. Ninguno ofrece un marcador individual, y ambos usan definiciones distintas (suicidio '
         'consumado en el registro, tentativa en el GWAS).'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_suigen: texto hasta %.0f' % y)


ADD_NEW[T_SUIGEN] = add_suigen

# ------------------------------------------------------------------ cap. 13 · carga metabólica (lote 34)
T_METAB = 'Carga metabólica y endocrina comparada'


def add_metab(items, n):
    t0, t1 = 574.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · red de Kadakia (P85)', '| I · ensayos cortos', '| E · P671–P672 (2013–2015) | I · ensayos cortos')
    panel(items, 50, t0, 1141, t1, 'Fuera de los ensayos: síndrome metabólico y diabetes en el trastorno bipolar (2013–2015)',
          accent=OCHRE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 70.0
    items.append(text(xl, t0 + 50, 'Síndrome metabólico, 37 publicaciones, 6983 pacientes (%) (P671)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, txt, col in (('Global', 37.3, '37,3', OCHRE), ('Con antipsicótico', 45.3, '45,3', OCHRE),
                             ('Sin antipsicótico', 32.4, '32,4', GRAY), ('Australia y Nueva Zelanda', 64.2, '64,2', OCHRE),
                             ('Norteamérica', 49.3, '49,3', OCHRE)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, txt + ' %', 'Roboto-Regular', 8.4, INK))
        y += 14
    y = para(items, xl, y + 8, 'Cualquier criterio estandarizado. Frente a la población general, OR 1,98 (IC 95 % 1,74–2,25); con '
             'antipsicótico frente a sin él, OR 1,72 (1,24–2,38). La región fue el moderador más fuerte.', 470, size=8.4,
             lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_metab: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('Diabetes tipo 2', 'En 19 estudios con 18 060 personas, la prevalencia fue del 9,4 % (IC 95 % 6,5–12,7), el doble que en '
         'controles de igual edad y sexo (RR 1,98; 1,6–2,4). No se encontraron moderadores; la prevalencia seguía a la de la '
         'población de fondo (Vancampfort 2015, P672).'),
        ('Lectura con los ensayos de arriba', 'Los ensayos de 6–8 semanas miden kilos ganados; estos estudios transversales '
         'miden el resultado acumulado de años de enfermedad, tratamiento y estilo de vida. Que el síndrome metabólico sea '
         'más frecuente con antipsicótico es coherente con el gradiente de la red, pero un diseño transversal no permite '
         'atribuirlo solo al fármaco.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_metab: texto hasta %.0f' % y)


ADD_OLD[T_METAB] = add_metab

# ------------------------------------------------------------------ cap. 4 · mixticidad (lote 35)
T_MIX = 'Estados mixtos: genealogía y definiciones'


def add_mix(items, n):
    t0, t1 = 572.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · P137–P140, P143–P146', '| G · cronología', '| E · P673–P674 (1992, 2021) | G · cronología')
    panel(items, 50, t0, 1141, t1, 'Dos momentos de la misma pregunta: la manía disfórica (1992) y el especificador del DSM-5 (2013–2020)',
          accent=PURPLE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 45.0
    items.append(text(xl, t0 + 50, 'Rasgos mixtos DSM-5, 17 estudios y 20 muestras, 2013–2020 (%) (P674)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 62
    for lab, v, lo, hi, col in (('Episodio depresivo mayor', 11.6, 7.9, 16.7, PURPLE),
                                ('Episodio maníaco o hipomaníaco', 26.8, 17.0, 39.5, RED)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(line_top(X(lo), y + 7, X(hi), y + 7, stroke=INK, lw=0.7))
        items.append(text(X(hi) + 5, y + 10, ('%.1f %% [%.1f–%.1f]' % (v, lo, hi)).replace('.', ','), 'Roboto-Regular', 8.4, INK))
        y += 17
    y = para(items, xl, y + 8, 'En el trastorno depresivo mayor de los países de Asia oriental, la prevalencia fue de 0 a 2,2 %. La '
             'heterogeneidad no se explicó por subgrupos, y la mayoría de los estudios tenía un riesgo de sesgo moderado o alto '
             '(Na 2021).', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_mix: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('1992: la manía disfórica como estado propio', 'McElroy y colaboradores revisaron los estudios de manía disfórica o '
         'mixta. Algunos la hallaban más grave, más frecuente en mujeres, con más suicidalidad, inicio más precoz, más depresión '
         'personal y familiar, más abuso de alcohol o sedantes, peor evolución y peor respuesta al litio; otros no la '
         'distinguían de la manía típica. Atribuyeron la inconsistencia a las definiciones y propusieron criterios operativos '
         'preliminares (P673).'),
        ('Lectura con el gráfico de arriba', 'El 11,6 % metaanalítico casi triplica el 4,6 % de la muestra coreana (P160), y '
         'el 26,8 % de las manías queda por debajo del «al menos 30 %» de P145. Treinta años después de McElroy, la frecuencia '
         'de lo mixto sigue dependiendo sobre todo de la definición, la muestra y la región.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_mix: texto hasta %.0f' % y)


ADD_OLD[T_MIX] = add_mix

# ------------------------------------------------------------------ cap. 2 · WPA 2002 (lote 35)
T_WPA = 'WPA 2002: límites del espectro y pronóstico'


def add_wpa(items, n):
    t0, t1 = 566.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · L15 (2002), cap. 1', '| relación con', '| E · P675–P676 (2003, 2014) | relación con')
    panel(items, 50, t0, 1141, t1, 'Una afirmación de 2002 puesta a prueba: la ciclación rápida en dos revisiones posteriores',
          accent=TEAL)
    xl, xb0, xb1 = 68, 330, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 80.0
    items.append(text(xl, t0 + 50, 'Metaanálisis de 20 estudios clínicos, 1974–2002 (%) (P675)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, col in (('Prevalencia en ingresos consecutivos (2054)', 16.3, TEAL),
                        ('Sin recurrencias con litio · cicladores rápidos', 34, TEAL),
                        ('Sin recurrencias con litio · no rápidos', 47, GRAY),
                        ('Respuesta parcial al litio · cicladores rápidos', 59, TEAL),
                        ('Respuesta parcial al litio · no rápidos', 65, GRAY),
                        ('Ciclación precedida de antidepresivos', 46, OCHRE)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, ('%g %%' % v).replace('.', ','), 'Roboto-Regular', 8.4, INK))
        y += 14
    y = para(items, xl, y + 8, 'Mujeres y bipolar II, con un efecto pequeño pero significativo. El hipotiroidismo solo se asoció '
             'con la ciclación rápida actual, no con la de toda la vida. Del papel causal de los antidepresivos faltan datos '
             'sistemáticos.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_wpa: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('2014: una revisión de 119 artículos', 'La prevalencia anual de ciclación rápida entre todos los pacientes bipolares '
         'oscila entre el 5 y el 33,3 %, y la de toda la vida entre el 25,8 y el 43 %. Se asocia con un curso más largo, un '
         'inicio más precoz, más consumo de alcohol y drogas y más suicidalidad. Parece un fenómeno transitorio, que empeora '
         'el trastorno, y no un subtipo estable (Carvalho y colaboradores, con Fountoulakis, P676).'),
        ('Lectura frente al texto de 2002', 'Las dos revisiones confirman lo que Akiskal daba por consistente, que es una fase '
         'transitoria y más frecuente en el bipolar II. La cifra de «hasta el 20 %» encaja con la prevalencia anual y con el '
         '16,3 % de Kupka, pero no con la de toda la vida, que llega al 43 %. Kupka corrige además la idea de que el litio no '
         'sirve en la ciclación rápida: más de la mitad respondía al menos en parte.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_wpa: texto hasta %.0f' % y)


ADD_NEW[T_WPA] = add_wpa

# ------------------------------------------------------------------ cap. 13 · carga motora (lote 35)
T_MOTOR = 'Seguridad: alertas por fármaco y carga motora'


def add_motor(items, n):
    t0, t1 = 572.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · tablas de acontecimientos adversos y fichas', '| I · porcentajes', '| E · P677 (2008) | I · porcentajes')
    panel(items, 50, t0, 1141, t1, 'El mismo fármaco mueve más en el bipolar: número necesario para dañar frente al placebo (P677)',
          accent=RED)
    rows = [
        ['Haloperidol', 'Acatisia', '4', '7'],
        ['Haloperidol', 'SEP global', '3', '5'],
        ['Haloperidol', 'Anticolinérgicos', '2', '4'],
        ['Ziprasidona', 'SEP global', '11', '19'],
        ['Ziprasidona', 'Anticolinérgicos', '5', '9'],
        ['Risperidona', 'SEP global · anticolinérgicos', '5 · 5', '—'],
        ['Aripiprazol', 'Acatisia', '9 (manía) · 5 (depresión)', '—'],
        ['Quetiapina', 'SEP global', '19 (depresión)', '—'],
    ]
    _tab(items, 68, t0 + 46, [110, 170, 150, 90], ['Fármaco', 'Efecto', 'NND · trastorno bipolar', 'NND · esquizofrenia'], rows,
         size=8.6, lead=10.4, pad=2.6, where='motor', ymax=t1 - 6)
    x, w = 620, 502
    y = t0 + 46
    for head, body in (
        ('De dónde salen', 'Revisión de ensayos doble ciego, controlados con placebo y en monoterapia con dosis comparables: 11 '
         'en manía, 4 en depresión bipolar y 8 en esquizofrenia (Gao y colaboradores, 2008). «—»: sin cifra significativa en '
         'el resumen para esquizofrenia. Cuanto menor es el NND, más frecuente es el daño.'),
        ('Lectura', 'Los autores concluyen que los pacientes bipolares, sobre todo en depresión, son más vulnerables a los '
         'trastornos del movimiento agudos por antipsicóticos que los pacientes con esquizofrenia. Es coherente con las cifras '
         'de acatisia de arriba: la dosis que se tolera en la esquizofrenia no sirve como referencia en el bipolar.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_motor: texto hasta %.0f' % y)


ADD_OLD[T_MOTOR] = add_motor


# ------------------------------------------------------------------ cap. 13 · hoja longitudinal (lote 35)
T_HOJA = 'Hoja longitudinal farmacológica del caso'


def add_hoja(items, n):
    t0, t1 = 548.0, 782.0
    _free(items, t0, n)
    _retag(items, 'I · plantilla sin puntuación validada', '| integra', '| E · P678–P679 (1997, 2000) | integra')
    panel(items, 50, t0, 1141, t1, 'Un registro que sí está validado: el método del gráfico vital prospectivo del NIMH (LCM-p)',
          accent=TEAL)
    rows = [
        ['1997 · P678', '30 pacientes, TB I y II, ensayo doble ciego de litio y carbamazepina (2 años)', 'HAM-D 0,86 · BDI 0,73 · '
         'YMRS 0,61 · GAS −0,81; kappa interobservador satisfactorio hasta 14 días antes de la entrevista'],
        ['2000 · P679', '270 pacientes de cinco centros de la Stanley Foundation Bipolar Network', 'IDS-C −0,785 · YMRS 0,656 · '
         'GAF −0,732 (todas p < 0,001)'],
    ]
    _tab(items, 68, t0 + 46, [90, 330, 330], ['Validación', 'Muestra', 'Correlación con escalas estándar (r)'], rows, size=8.8,
         lead=11.0, pad=3.2, where='lcm', ymax=t1 - 6)
    x, w = 868, 256
    y = t0 + 46
    y = para(items, x, y, 'Qué es', w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
    y = para(items, x, y + 1, 'Una puntuación diaria de la gravedad del ánimo según el grado de deterioro funcional que causa, '
             'continua con el gráfico retrospectivo del curso previo.', w, size=9.0, lead=11.6, color=INK) + 8
    y2 = para(items, 68, t0 + 150, 'Lectura: la hoja de esta lámina es una plantilla editorial sin puntuación validada. Para '
              'cuantificar el curso día a día, el método del NIMH tiene datos de fiabilidad y validez publicados, y su lógica es la '
              'misma que la de las láminas longitudinales del atlas: fechar cada episodio y cada cambio para poder relacionarlos.',
              760, size=9.0, lead=11.6, color=GRAY)
    if max(y, y2) > t1 - 4:
        L.WARN.append('add_hoja: texto hasta %.0f' % max(y, y2))


ADD_OLD[T_HOJA] = add_hoja
