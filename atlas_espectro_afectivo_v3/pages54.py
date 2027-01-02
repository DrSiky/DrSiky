"""Atlas v4.0 · lote 9: trece láminas nativas tomadas de Goodwin y Jamison (L13, 2.ª ed., 2007) para los capítulos 2, 6, 8, 9,
10, 11 y 13, con los capítulos del libro que el lote 8 no había usado: niños y adolescentes (caps. 6 y 23), personalidad y
funcionamiento interpersonal (cap. 10), creatividad (cap. 12), neuroimagen (cap. 15), sueño y ritmos circadianos (cap. 16) y
psicoterapia (cap. 22).

Fuente única: Goodwin FK, Jamison KR, *Manic-Depressive Illness: Bipolar Disorders and Recurrent Depression*, 2.ª ed., Oxford
University Press, 2007 (L13). Cada cifra se cita con el año del estudio original y la página impresa del libro («pág. N»). Se
transcribe lo que dice el libro; donde el texto y la tabla no coinciden, se señala. Las remisiones «p. N» a otras láminas del
atlas salen ya en numeración final (funciones `nofix`).

  kidmania     · cap. 9  · manía en la infancia: lo normal y lo maníaco; paso de depresión a bipolar (tabla 6–1, pág. 191)
  kidcomorb    · cap. 9  · comorbilidad en siete muestras pediátricas (tablas 6–2 a 6–4)
  kidtx        · cap. 9  · evidencia farmacológica pediátrica en 2007 y ensayos de litio con placebo (tablas 23–2 y 23–4)
  persdis      · cap. 8  · trastornos de la personalidad en el bipolar I (tabla 10–1)
  socialpred   · cap. 8  · predictores sociales de peor evolución (tabla 10–2)
  creatwriters · cap. 2  · creatividad: trastornos del ánimo en escritores y artistas (tablas 12–1, 12–3 y 12–4)
  creatfamily  · cap. 2  · creatividad: familiares y adoptados (tablas 12–5 y 12–6)
  seasonal     · cap. 6  · patrón estacional: criterios y picos del año (tabla 16–2; esquema de Zis y Goodwin)
  ventricles   · cap. 10 · ventrículos y surcos: los metaanálisis clásicos (tabla 15–2)
  psytrials1   · cap. 11 · ensayos de psicoeducación y de terapia cognitivo-conductual (tablas 22–1 y 22–2)
  psytrials2   · cap. 11 · ensayos de IPSRT y de terapia familiar o de pareja (tablas 22–3 y 22–4)
  chrono       · cap. 11 · cronoterapia: privación de sueño, avance de fase y luz (tabla 16–1)
  lithcreat    · cap. 13 · litio, productividad y creatividad (tabla 12–9)
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, card_row, subtitle, para, DEP, MAN, GREEN  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, PURPLE  # noqa: F401
from pages53 import _hb, _legend, _fmt
import layout31 as L


def HX(h):
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (1, 3, 5))

PG = None
POS = {}


def pg_old(p151):
    return PG(p151)


def pg_new(name):
    return POS[name]


MARKC = {'+': GREEN, '=': GRAY, '±': OCHRE, '·': None}


def _mark(it, cx, base, m):
    col = MARKC[m]
    if col is None:
        it.append(rect_top(cx - 5, base - 9, cx + 5, base + 1, 5, fill=WHITE, stroke=LINE, lw=1.0))
    else:
        it.append(rect_top(cx - 5, base - 9, cx + 5, base + 1, 5, fill=col))
        it.append(text(cx - sw(m, 'Roboto-Bold', 8.4) / 2, base - 1.2, m, 'Roboto-Bold', 8.4, WHITE))


def _tab(it, x0, t, widths, head, rows, size=9.4, lead=12.0, hsize=9.4, pad=5.0, bold0=True, where='tab', ymax=None):
    """Tabla de celdas con ajuste de línea. Una celda puede ser texto o ('mark', '+'|'='|'±'|'·')."""
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    y = t
    hl = 1
    for k, h in enumerate(head):
        lines = wrap(h, 'Roboto-Bold', hsize, widths[k] - 8)
        hl = max(hl, len(lines))
        for j, ln in enumerate(lines):
            it.append(text(xs[k], y + j * (hsize + 2), ln, 'Roboto-Bold', hsize, NAVY))
    y += (hl - 1) * (hsize + 2) + 7
    it.append(line_top(x0, y, xs[-1], y, NAVY, 0.8))
    y += pad + size
    for row in rows:
        if isinstance(row, str):   # rótulo de grupo
            it.append(text(x0, y + 1, row, 'Roboto-Bold', size + 0.4, PURPLE))
            y += lead + pad
            continue
        nl = 1
        for k, c in enumerate(row):
            if isinstance(c, tuple):
                _mark(it, xs[k] + 12, y, c[1])
                continue
            font = 'Roboto-Medium' if (k == 0 and bold0) else 'Roboto-Regular'
            lines = wrap(c, font, size, widths[k] - 8)
            nl = max(nl, len(lines))
            for j, ln in enumerate(lines):
                it.append(text(xs[k], y + j * lead, ln, font, size, INK))
        y += (nl - 1) * lead + pad
        it.append(line_top(x0, y, xs[-1], y, LINE, 0.5))
        y += pad + size
    if ymax is not None and y - size > ymax:
        L.WARN.append('%s: tabla hasta %.0f (límite %.0f)' % (where, y - size, ymax))
    return y - size


def _marklegend(it, x, base, size=9.0):
    for m, lab in (('+', 'mejor que el control'), ('±', 'parcial'), ('=', 'sin diferencia'), ('·', 'no medido o sin control')):
        _mark(it, x + 5, base, m)
        it.append(text(x + 15, base, lab, 'Roboto-Regular', size, INK))
        x += 15 + sw(lab, 'Roboto-Regular', size) + 18
    return x


# ================================================================== cap. 9 · manía en la infancia
def kidmania(n, part):
    it = new_page('Manía en la infancia: síntomas y paso de la depresión', 'PARTE %s  ·  POBLACIONES · INFANCIA' % part,
                  tag_ok(f'E · L13 (2007), tabla 6–1 (pág. 189; adaptada de Geller 2002) y págs. 189–191 | I · ejemplos ilustrativos, no criterios | relación con pp. {pg_old(99)} y {pg_new("kidcomorb")}'), n)
    subtitle(it, 'La manía infantil se reconoce comparando con la conducta normal de la misma edad; el paso de la depresión infantil a bipolar va del 1 % al 49 %.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 760, t1, 'Lo normal y lo maníaco a la misma edad · tabla 6–1 (pág. 189)', accent=MAN)
    rows = [
        ('Ánimo eufórico',
         'Muy contento el día que la familia fue a Disneyland, en Navidad o con la visita de los abuelos: alegría propia del contexto, sin deterioro.',
         'Niño de 7 años llevado una y otra vez al director por hacer el payaso y reírse en clase. Niña de 9 años que, tras ser expulsada, bailaba por casa '
         'diciendo «estoy en lo más alto».'),
        ('Grandiosidad',
         'Niño de 7 años que, al salir del colegio, juega a ser bombero y dirige el rescate; no llama al parque de bomberos para darles órdenes.',
         'Niño de 7 años que robó un kart porque lo quería: sabía que robar estaba mal, pero no que lo estuviera para él. Niña de 8 años que suspendía y '
         'ensayaba cada tarde para ser la primera presidenta.'),
        ('Menos necesidad de sueño',
         'Duerme de 8 a 10 horas y al día siguiente está cansado si ha dormido menos.',
         'Niño de 8 años que se acostaba a las 2 tras reordenar los muebles, se levantaba a las 6 y pasaba el día lleno de energía, sin fatiga.'),
        ('Juicio: hipersexualidad',
         'Niño de 7 años que juega a médicos con un amigo de su edad; niño de 12 que hojea las revistas pornográficas del padre.',
         'Niña de 7 años que tocó los pechos de la maestra e hizo proposiciones a sus compañeros; niño de 10 que usaba lenguaje sexual explícito en '
         'restaurantes y lugares públicos.'),
        ('Pensamiento acelerado',
         'Los niños sin trastorno no lo refieren.',
         'Lo describen de forma concreta: «necesito un semáforo aquí arriba», señalando la frente; «mis pensamientos se saltaron el límite de velocidad».'),
    ]
    _tab(it, 68, t0 + 50, [130, 250, 294], ['Síntoma', 'Niño sin trastorno', 'Niño con manía'], rows, size=9.4, lead=12.4, pad=6,
         where='kidmania', ymax=t1 - 30)
    para(it, 68, t1 - 18, 'Ejemplos reales recogidos por Geller (2002) en su serie de 93 niños; ilustran la diferencia, no sustituyen a los criterios.', 674, size=9.0)
    panel(it, 771, t0, 1141, t1, 'De la depresión infantil al trastorno bipolar (pág. 191)', accent=DEP)
    data = [('Geller 1994 · 79 niños con depresión grave · 2–5 años', 32, MAN, '32 %'),
            ('Geller 2001 · los mismos, a los 21 años de media', 49, MAN, '49 % (33 % bipolar I)'),
            ('Weissman 1999 · ambulatorios prepúberes · 11 años', 6, DEP, '6 %'),
            ('Lewinsohn 2000 · adolescentes de la comunidad', 1, GRAY, 'menos del 1 %')]
    y = t0 + 58
    for lab, v, col, s in data:
        it.append(text(789, y, lab, 'Roboto-Regular', 9.4, INK))
        it.append(rect_top(789, y + 7, 789 + 2.6 * v + 1.5, y + 19, 2, fill=col))
        it.append(text(789 + 2.6 * v + 8, y + 17, s, 'Roboto-Medium', 9.4, INK))
        y += 52
    para(it, 789, y + 2, 'El libro advierte que la muestra de Geller pudo estar sesgada por derivaciones con sospecha de bipolaridad; en muestras '
         'ambulatorias típicas la tasa sería mucho menor. Predijo el paso la manía en padres y abuelos (pág. 191).', 334, size=9.4, lead=12.6)
    card_row(it, [
        dict(title='Una cifra que se cita mal', pill='E · L13', body=[
            'El 33 % de paso a bipolar I de Geller se repite como si valiera para toda depresión infantil. Las diferencias entre estudios dependen de los '
            'criterios, de la gravedad, del antecedente familiar y del consumo de alcohol, estimulantes o antidepresivos (pág. 191).']),
        dict(title='Depresión preescolar', pill='E · L13', body=[
            'Luby y Mrakotsky (2003) compararon preescolares deprimidos con y sin antecedente familiar de bipolaridad: solo la inquietud motora («se mueve '
            'mucho») separó los grupos, y no se sabe si anuncia la bipolaridad (pág. 191).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Las series pediátricas son pequeñas y los criterios cambian de un estudio a otro. La prevalencia comunitaria y el ensayo TEAM están en la p. {pg_old(99)}; '
            f'la comorbilidad, en la p. {pg_new("kidcomorb")}.'])],
        576, X3, where='kidmania', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 9 · comorbilidad pediátrica
KIDS = [  # estudio, ámbito, n, edad, % varón, TDAH, TND, TD, ansiedad, TOC, sustancias, psicosis
    ('Faraone 1997', 'niños, ambulatorio', 68, '7,9', 78, 93, 91, 38, 56, 10, None, 31),
    ('Carlson y Kelly 1998', 'niños, hospital', 60, '8,7', 91, 66, 75, 54, 14, None, 0, 10),
    ('Tillman 2003', 'niños, ambulatorio', 93, '10,9', 61, 87, 79, None, 23, None, None, None),
    ('Faraone 1997', 'adolescentes, ambulatorio', 17, '15,8', 65, 59, 71, 35, 59, 38, 35, 35),
    ('Kafantaris 1998', 'adolescentes, hospital', 28, '15,8', 44, 21, None, None, 33, None, 'excl.', 48),
    ('Kowatch 2000', 'mixta, ambulatorio', 42, '11', 62, 71, 38, 7, 17, None, 2, None),
    ('Frazier 2001', 'mixta, ensayo de olanzapina', 23, '10,2', 57, 78, 100, 35, 57, 35, None, 44),
]


def kidcomorb(n, part):
    it = new_page('Manía pediátrica: comorbilidad en siete muestras', 'PARTE %s  ·  POBLACIONES · INFANCIA' % part,
                  tag_ok(f'E · L13 (2007), tablas 6–2 (pág. 192), 6–3 (pág. 202) y 6–4 (pág. 203): muestras de 1997 a 2003 con KSADS | I · muestras pequeñas y clínicas | relación con pp. {pg_new("kidmania")} y {pg_old(99)}'), n)
    subtitle(it, 'Casi ningún niño con manía tiene solo manía: el TDAH va del 21 al 93 % y el trastorno negativista desafiante, del 38 al 100 %.')
    t0, t1 = 128.0, 520.0
    panel(it, 50, t0, 1141, t1, 'Porcentaje con cada diagnóstico comórbido, por muestra (tablas 6–2 a 6–4)', accent=MAN)
    cols = ['TDAH', 'Negativista desafiante', 'Disocial', 'Ansiedad', 'TOC', 'Sustancias', 'Psicosis']
    x_lab, x_c0, cw = 68, 400, 104
    yh = t0 + 52
    for k, c in enumerate(cols):
        for j, ln in enumerate(wrap(c, 'Roboto-Bold', 9.4, cw - 10)):
            it.append(text(x_c0 + k * cw + 4, yh + j * 11, ln, 'Roboto-Bold', 9.4, NAVY))
    it.append(text(x_lab, yh, 'Muestra (n · edad media · % varones)', 'Roboto-Bold', 9.4, NAVY))
    it.append(line_top(x_lab, yh + 18, 1123, yh + 18, NAVY, 0.8))
    y = yh + 26
    for st, amb, nn, age, male, *vals in KIDS:
        it.append(text(x_lab, y + 12, '%s · %s' % (st, amb), 'Roboto-Medium', 9.6, INK))
        it.append(text(x_lab, y + 25, '%d niños · %s años · %d %% varones' % (nn, age, male), 'Roboto-Regular', 8.8, GRAY))
        for k, v in enumerate(vals):
            x = x_c0 + k * cw
            if v is None:
                it.append(text(x + 6, y + 18, 'no consta', 'Roboto-Regular', 8.6, GRAY))
                continue
            if isinstance(v, str):
                it.append(text(x + 6, y + 18, 'excluido', 'Roboto-Regular', 8.6, GRAY))
                continue
            lvl = v / 100.0
            col = MAN if v >= 50 else (OCHRE if v >= 25 else LINE)
            it.append(rect_top(x, y + 2, x + cw - 8, y + 30, 3, fill=col if v > 0 else WHITE, stroke=LINE, lw=0.6))
            it.append(text(x + (cw - 8) / 2 - sw('%d %%' % v, 'Roboto-Bold', 10) / 2, y + 21, '%d %%' % v, 'Roboto-Bold', 10, WHITE if v >= 25 else INK))
            del lvl
        y += 38
    if y > t1 - 30:
        L.WARN.append('kidcomorb: rejilla hasta %.0f' % y)
    para(it, 68, t1 - 26, 'Tillman (2003) da negativista y disocial juntos (79 %). Carlson y Kelly: ningún caso con consumo y ninguno sin comorbilidad. Color: rojo, 50 % o más; '
         'ocre, del 25 al 49 %; claro, menos del 25 %.', 1040, size=9.0, lead=11.8)
    card_row(it, [
        dict(title='¿Comorbilidad o solapamiento?', pill='E · L13', body=[
            'El libro expone tres lecturas del solapamiento entre manía y TDAH: dos trastornos que coexisten, quizá un subtipo genético; un artefacto de la gravedad, '
            'no específico de la bipolaridad; o una forma evolutiva de la manía en el niño. Ninguna está resuelta (pág. 192).']),
        dict(title='TDAH que acaba en manía', pill='E · L13', body=[
            'Biederman (1996) siguió a niños derivados por TDAH: el 11 % cumplía criterios de manía al inicio y otro 12 % a los cuatro años. Otros grupos hallaron tasas '
            'de TDAH mucho más bajas en la manía pediátrica (pág. 191). El bipolar II infantil tendría más ansiedad que el I (Axelson 2006; pág. 191).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Son muestras clínicas de 17 a 93 niños, casi todas de centros especializados. El texto da un 98 % de TDAH para la muestra de Geller (2000) y la tabla, '
            'un 87 % para la de Tillman (2003), de 93 niños; el libro no aclara si se solapan (págs. 191–192).'])],
        536, X3, where='kidcomorb', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 9 · tratamiento pediátrico en 2007
KIDTX = [
    ('Litio', 'Aprobado en la manía del adulto y desde los 12 años', 'Ensayos con placebo en muestras que incluían algunos jóvenes, sin estudiar la manía aguda; abiertos y de retirada, casi todos positivos', '±'),
    ('Divalproato', 'Aprobado en la manía del adulto', 'Abiertos, de retirada, de añadido y comparativos aleatorizados positivos; el único con placebo (liberación prolongada) fue negativo', '±'),
    ('Carbamazepina', 'Fuera de ficha', 'Un ensayo abierto aleatorizado y casos, positivos', '·'),
    ('Topiramato', 'Fuera de ficha', 'Un ensayo con placebo de 6 a 17 años, no concluyente por falta de potencia', '='),
    ('Oxcarbazepina', 'Fuera de ficha', 'Casos aislados', '·'),
    ('Risperidona', 'Aprobada en la manía del adulto', 'Series, abiertos y un añadido positivos; ensayo de la industria en curso (10–17 años)', '·'),
    ('Olanzapina', 'Aprobada en la manía del adulto', 'Diez abiertos positivos y un ensayo controlado mejor que placebo', '+'),
    ('Quetiapina', 'Aprobada en la manía del adulto', 'Añadido positivo y comparación aleatorizada con divalproato; ensayo en curso', '+'),
    ('Ziprasidona · aripiprazol', 'Aprobados en la manía del adulto', 'Revisiones de historias y series; ensayos controlados en curso (10–17 años)', '·'),
    ('Lamotrigina', 'Mantenimiento del bipolar I adulto', 'Revisión de historias y un abierto positivo en la depresión bipolar adolescente', '·'),
    ('Olanzapina con fluoxetina', 'Depresión bipolar del adulto', 'Sin estudios en jóvenes', '·'),
]


def kidtx(n, part):
    it = new_page('Manía pediátrica: lo que se sabía de los fármacos en 2007', 'PARTE %s  ·  POBLACIONES · INFANCIA' % part,
                  tag_ok(f'E · L13 (2007), tabla 23–2 (pág. 918) y tabla 23–4 (pág. 922; ensayos de 1992 a 2004) | F · autorizaciones de la FDA en 2007 | relación con pp. {pg_old(99)} y {pg_new("kidcomorb")}'), n)
    subtitle(it, 'En 2007 solo el litio tenía autorización pediátrica, desde los 12 años; los ensayos con placebo eran pocos, pequeños y con resultados mixtos.')
    t0, t1 = 128.0, 572.0
    panel(it, 50, t0, 772, t1, 'Estado de cada fármaco en la manía de niños y adolescentes · tabla 23–2', accent=MAN)
    rows = [(a, b, c, ('mark', m)) for a, b, c, m in KIDTX]
    _tab(it, 68, t0 + 50, [118, 172, 330, 64], ['Fármaco', 'Situación en adultos (FDA)', 'Mejor evidencia en jóvenes', 'Con placebo'],
         rows, size=9.0, lead=11.4, pad=4.2, where='kidtx', ymax=t1 - 30)
    _marklegend(it, 68, t1 - 14, size=8.8)
    panel(it, 783, t0, 1141, t1, 'Litio frente a placebo · tabla 23–4', accent=DEP)
    y = t0 + 52
    it.append(text(801, y, 'Geller 1998 · 25 adolescentes con consumo', 'Roboto-Medium', 9.6, INK))
    it.append(text(801, y + 13, 'y bipolar o depresión con riesgo · 6 semanas', 'Roboto-Regular', 9.0, GRAY))
    for k, (lab, v, col, s) in enumerate([('Litio', 60, DEP, '6 de 10 (60 %)'), ('Placebo', 9.3, GRAY, '1 de 12 (impreso: 9,3 %)')]):
        yy = y + 36 + k * 22
        it.append(text(801, yy, lab, 'Roboto-Regular', 9.4, INK))
        it.append(rect_top(860, yy - 9, 860 + 2.6 * v, yy + 1, 2, fill=col))
        it.append(text(860 + 2.6 * v + 6, yy, s, 'Roboto-Medium', 9.2, INK))
    y += 96
    it.append(text(801, y, 'Kafantaris 2004 · 40 adolescentes con manía', 'Roboto-Medium', 9.6, INK))
    it.append(text(801, y + 13, 'retirada a ciegas tras 4 semanas abiertas · 2 semanas', 'Roboto-Regular', 9.0, GRAY))
    for k, (lab, v, col, s) in enumerate([('Litio (19)', 52.6, DEP, '52,6 % empeoran'), ('Placebo (21)', 61.9, GRAY, '61,9 % empeoran')]):
        yy = y + 36 + k * 22
        it.append(text(801, yy, lab, 'Roboto-Regular', 9.4, INK))
        it.append(rect_top(880, yy - 9, 880 + 2.2 * v, yy + 1, 2, fill=col))
        it.append(text(880 + 2.2 * v + 6, yy, s, 'Roboto-Medium', 9.2, INK))
    y += 96
    it.append(text(801, y, 'Carlson 1992 · 11 niños de 6 a 12 años', 'Roboto-Medium', 9.6, INK))
    para(it, 801, y + 15, 'Ocho semanas con litio, metilfenidato y ambos: cambios modestos en la YMRS y ninguna recaída al retirar el litio, por lo que no pudo '
         'separarse su efecto del de la planta (pág. 922).', 322, size=9.2, lead=12.2)
    card_row(it, [
        dict(title='La retirada que no protegió', pill='E · L13', body=[
            'En Kafantaris (2004), la YMRS bajó de 25,6 a 8,5 en la fase abierta, pero la retirada no separó litio y placebo. Los autores sospechan que se retiró del '
            'ensayo a los pacientes con síntomas leves por si tomaban placebo, y los que recayeron con litio se estabilizaron después con litio abierto (pág. 919).']),
        dict(title='Una cifra que no cuadra', pill='E · L13', body=[
            'La tabla 23–4 da para Geller (1998) 21 pacientes que completaron el estudio, pero 6 de 10 con litio y 1 de 12 con placebo suman 22, y 1 de 12 es un 8,3 %, '
            'no el 9,3 % impreso. El libro añade que el ensayo no trató la bipolaridad pura y no midió el ánimo (pág. 922).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Es la situación de 2007: las autorizaciones pediátricas posteriores no figuran aquí. El ensayo TEAM (risperidona frente a litio y divalproato) está en la '
            f'p. {pg_old(99)}. «Con placebo» resume solo los ensayos controlados con placebo que cita la tabla.'])],
        588, X3, where='kidtx', bsize=10.0, lead=13.6)
    return it


# ================================================================== cap. 8 · trastornos de la personalidad
PERS = [  # estudio, muestra, estado, %, comparación, diagnósticos
    ('Kutcher 1990', '20 adolescentes', 'eutimia', 35, None, 'límite, narcisista'),
    ('Pica 1990', '26 ingresados', 'síntomas sin controlar', 62, None, 'histriónico, antisocial, límite'),
    ("O'Connell 1991", '50 ambulatorios', '«estables»', 58, None, 'límite, histriónico'),
    ('Carpenter 1995', '23 con pareja', 'pocos síntomas', 22, None, 'dependiente, límite, obsesivo'),
    ('Peselow 1995 · manía', '66 pacientes', 'manía o hipomanía', 53, None, 'límite, esquizoide, histriónico'),
    ('Peselow 1995 · eutimia', 'los mismos', 'eutimia', 45, None, ''),
    ('Dunayevich 1996', '59 ingresados', '—', 48, None, 'evitativo, grupo B'),
    ('Barbato y Hafner 1998', '42 ambulatorios', 'remisión', 45, None, 'histriónico, límite, evitativo'),
    ('Ucok 1998', '90 ambulatorios', 'eutimia', 48, ('controles sanos', 16), 'histriónico, obsesivo, paranoide'),
    ('Kay 1999', '61 veteranos', 'eutimia', 38, None, 'grupos A y C; más con alcohol'),
    ('Brieger 2003', '60 ingresados', 'casi en remisión', 38, ('unipolares', 51), 'obsesivo, narcisista, límite'),
    ('George 2003', '52 ambulatorios', 'remisión', 29, None, 'histriónico, obsesivo'),
]


def persdis(n, part):
    it = new_page('Trastornos de la personalidad en el bipolar I', 'PARTE %s  ·  MODULADORES · PERSONALIDAD' % part,
                  tag_ok(f'E · L13 (2007), tabla 10–1 (pág. 335; once estudios, 1990–2003) y págs. 334–335 | I · el estado de ánimo infla la cifra | relación con pp. {pg_old(51)} y {pg_old(97)}'), n)
    subtitle(it, 'Entre el 22 y el 62 % de los pacientes con bipolar I cumplen criterios de algún trastorno de la personalidad, más que en la población general.')
    t0, t1 = 128.0, 536.0
    panel(it, 50, t0, 1141, t1, 'Prevalencia de cualquier trastorno de la personalidad por estudio (%) · tabla 10–1', accent=PURPLE)
    xb, span = 470, 330
    y = t0 + 52
    it.append(rect_top(xb + span * 0.10, y - 10, xb + span * 0.23, y + 15.4 * len(PERS) + 4, 0, fill=HX('#EFE9F5')))
    it.append(text(xb + span * 0.10 + 3, y - 14, 'población general 10–23 %', 'Roboto-Medium', 8.4, PURPLE))
    for st, smp, state, v, comp, dx in PERS:
        it.append(text(68, y + 3, st, 'Roboto-Medium', 9.4, INK))
        it.append(text(212, y + 3, '%s · %s' % (smp, state), 'Roboto-Regular', 8.8, GRAY))
        col = MAN if 'manía' in st else PURPLE
        it.append(rect_top(xb, y - 6, xb + span * v / 100.0, y + 4, 2, fill=col))
        it.append(text(xb + span * v / 100.0 + 5, y + 3, '%d %%' % v, 'Roboto-Medium', 9.2, INK))
        if comp:
            it.append(text(xb + span * v / 100.0 + 42, y + 3, '(%s: %d %%)' % comp, 'Roboto-Regular', 8.6, GRAY))
        it.append(text(912, y + 3, dx, 'Roboto-Regular', 8.8, INK))
        y += 25
    it.append(text(912, t0 + 38, 'Diagnósticos más frecuentes', 'Roboto-Bold', 9.2, NAVY))
    para(it, 68, t1 - 26, 'Instrumentos: entrevistas (PDE, SIDP, SCID-II, IPDE) o cuestionarios (PDQ-R). En muestras clínicas generales, cada trastorno de la personalidad '
         'aparece en el 5–40 % (Widiger y Rogers 1989); en la comunidad, en el 10–23 % (Weissman 1993).', 1040, size=9.0, lead=11.8)
    card_row(it, [
        dict(title='Qué eleva la cifra', pill='E · L13', body=[
            'Las tasas fueron algo mayores con más episodios previos, con antecedente de abuso de alcohol y cuando se evaluó por cuestionario o por informante en lugar '
            'de entrevista clínica. Dos estudios asociaron más síntomas depresivos con más trastornos de la personalidad (Brieger 2003; George 2003; pág. 335).']),
        dict(title='El estado contamina el rasgo', pill='E · L13', body=[
            'Peselow (1995) evaluó a los mismos 66 pacientes en manía o hipomanía (53 %) y otra vez en eutimia (45 %). La edad de inicio no se ha estudiado y podría '
            'predecir la patología del eje II; muchas muestras proceden de centros terciarios, con casos más graves (pág. 335).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Varias muestras no son generalizables: solo adolescentes (Kutcher), solo personas con pareja (Carpenter) o solo veteranos varones (Kay). La frontera '
            f'entre bipolar II y trastorno límite está en la p. {pg_old(51)}; los rasgos límite y el consumo, en la p. {pg_old(97)}.'])],
        552, X3, where='persdis', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 8 · predictores sociales
SOC = [
    ("O'Connell 1985", '60 bipolar I, ambulatorios', '1 año', 'Menos apoyo social y peor ajuste social; pesaron más que las variables demográficas y clínicas', '—'),
    ('Miklowitz 1988', '23 ingresados', '9 meses', 'Emoción expresada negativa y estilo afectivo familiar, con independencia de lo clínico', '—'),
    ('Gitlin 1995', '52 bipolar I, ambulatorios', '4 años', 'Peor ajuste social, además de los episodios previos', 'depresión'),
    ('Stefos 1996', '14 bipolar I y 7 bipolar II', '4 años', 'Menos apoyo, ocio pobre y malas relaciones con la familia extensa; sin predictores clínicos', '—'),
    ('Coryell 1998', '113 con manía', '15 años', 'Mal ajuste social previo y depresión persistente en los dos primeros años', 'depresión'),
    ('Kulhara 1999', '118 bipolar I, ambulatorios', '—', 'Más acontecimientos vitales y menos apoyo, junto a más depresiones antes del litio', '—'),
    ('Johnson 2000', '59 bipolar I', '2 años', 'Menos apoyo: recuperación más lenta y más síntomas depresivos, no maníacos', 'depresión'),
    ('Johnson 2003', '94 pacientes', '12 meses', 'Menor apoyo percibido entre los que recayeron, y más remisión parcial previa', '—'),
    ('Cohen 2004', '52 bipolar I, ambulatorios', '1 año', 'Poco apoyo y acontecimientos vitales, controlando lo clínico', 'más depresión'),
    ('Kim y Miklowitz 2004', '125 ambulatorios', '2 años', 'Emoción expresada alta: no más recaídas, sí más depresión', 'depresión'),
    ('Yan 2004', '47 bipolar I, ambulatorios', '—', 'Emoción expresada alta en allegados: cinco veces más recurrencia depresiva, no maníaca', 'depresión'),
]


def socialpred(n, part):
    it = new_page('Apoyo social y emoción expresada: predictores del curso', 'PARTE %s  ·  MODULADORES · CONTEXTO' % part,
                  tag_ok(f'E · L13 (2007), tabla 10–2 (págs. 342–343; once estudios, 1985–2004) | I · asociaciones observacionales | relación con pp. {pg_old(98)} y {pg_new("psytrials2")}'), n)
    subtitle(it, 'El poco apoyo social y la emoción expresada predicen peor evolución, sobre todo depresiva; casi ningún estudio los asoció con la manía.')
    t0, t1 = 128.0, 548.0
    panel(it, 50, t0, 1141, t1, 'Predictores sociales de peor evolución · tabla 10–2', accent=TEAL)
    rows = [(a, b, c, d, e) for a, b, c, d, e in SOC]
    _tab(it, 68, t0 + 50, [150, 190, 76, 520, 120], ['Estudio', 'Muestra', 'Seguimiento', 'Predictor social de peor evolución', 'Polo afectado'],
         rows, size=9.2, lead=11.6, pad=4.4, where='socialpred', ymax=t1 - 10)
    card_row(it, [
        dict(title='Un patrón por polo', pill='E · L13', body=[
            'Donde se separaron los polos, el apoyo social y la emoción expresada predijeron depresión y no manía (Johnson 2000; Kim y Miklowitz 2004; Yan 2004; '
            'pág. 343). Coryell (1998) halló que los síntomas maníacos tempranos no se relacionaban con la evolución a 15 años.']),
        dict(title='¿Antes o después del primer episodio?', pill='E · L13', body=[
            'No se sabe si el déficit social precede a la enfermedad o la sigue. Cannon (1997) halló, por el relato retrospectivo de las madres, peor ajuste social en '
            'la infancia de los futuros pacientes, con subgrupos de funcionamiento excepcionalmente bueno (pág. 343).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Son estudios observacionales de 21 a 125 pacientes: muestran asociación, no causa. Las terapias que actúan sobre la familia están en la '
            f'p. {pg_new("psytrials2")}; el estrés de minorías, en la p. {pg_old(98)}.'])],
        564, X3, where='socialpred', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 2 · creatividad (1)
def creatwriters(n, part):
    it = new_page('Creatividad y trastorno del ánimo: escritores y artistas', 'PARTE %s  ·  ESPECTRO · TEMPERAMENTO Y CREATIVIDAD' % part,
                  tag_ok(f'E · L13 (2007), tablas 12–1 (págs. 384–385), 12–3 (pág. 389; Ludwig 1992) y 12–4 (pág. 391; Andreasen 1987) | I · muestras seleccionadas por eminencia | relación con pp. {pg_old(12)} y {pg_new("creatfamily")}'), n)
    subtitle(it, 'En escritores y artistas destacados, la depresión, la bipolaridad y el suicidio son más frecuentes que en la población y que en controles emparejados.')
    t0, t1 = 128.0, 512.0
    panel(it, 50, t0, 600, t1, 'Prevalencia vital por grupo (%) · tabla 12–3 (Ludwig 1992)', accent=PURPLE)
    grp = [('Poetas · 53', 77, 13, 17, 20), ('Novelistas · 180', 59, 9, 7, 4), ('Ensayistas · 64', 47, 11, 8, 1),
           ('Artistas plásticos · 70', 50, 9, 4, 6), ('Compositores · 48', 46, 6, 10, 0)]
    _legend(it, 68, t0 + 50, [('Depresión', DEP), ('Manía', MAN), ('Psicosis', PURPLE), ('Suicidio', NAVY)], size=9.0)
    y = t0 + 80
    for nm, *vals in grp:
        it.append(text(68, y + 14, nm, 'Roboto-Medium', 9.6, INK))
        for k, (v, col) in enumerate(zip(vals, [DEP, MAN, PURPLE, NAVY])):
            yy = y + k * 11
            it.append(rect_top(220, yy, 220 + 3.3 * v + 1, yy + 8, 1.5, fill=col))
            it.append(text(220 + 3.3 * v + 5, yy + 8, '%d' % v, 'Roboto-Medium', 8.4, INK))
        y += 56
    para(it, 68, t1 - 24, 'Ludwig estudió 1.004 biografías de personas eminentes; estas filas son los grupos creativos.', 514, size=9.0)
    panel(it, 611, t0, 1141, t1, 'Escritores de Iowa frente a controles · tabla 12–4 (Andreasen 1987)', accent=MAN)
    rows = [('Cualquier trastorno afectivo', 80, 30, '0,001'), ('Cualquier trastorno bipolar', 43, 10, '0,01'), ('Bipolar I', 13, 0, 'NS'),
            ('Bipolar II', 30, 10, 'NS'), ('Depresión mayor', 37, 17, 'NS'), ('Alcoholismo', 30, 7, '0,05'), ('Abuso de drogas', 7, 7, 'NS'),
            ('Suicidio', 7, 0, 'NS'), ('Esquizofrenia', 0, 0, 'NS')]
    _legend(it, 629, t0 + 50, [('30 escritores', MAN), ('30 controles', GRAY)], size=9.0)
    it.append(text(1090, t0 + 50, 'p', 'Roboto-Bold', 9.4, NAVY))
    y = t0 + 78
    for lab, a, b, p in rows:
        it.append(text(629, y + 8, lab, 'Roboto-Regular', 9.4, INK))
        it.append(rect_top(800, y, 800 + 2.6 * a + 1, y + 8, 1.5, fill=MAN))
        it.append(text(800 + 2.6 * a + 5, y + 8, '%d' % a, 'Roboto-Medium', 8.6, INK))
        it.append(rect_top(800, y + 10, 800 + 2.6 * b + 1, y + 18, 1.5, fill=GRAY))
        it.append(text(800 + 2.6 * b + 5, y + 18, '%d' % b, 'Roboto-Medium', 8.6, INK))
        it.append(text(1090, y + 13, p, 'Roboto-Medium' if p != 'NS' else 'Roboto-Regular', 9.0, RED if p != 'NS' else GRAY))
        y += 31
    para(it, 629, t1 - 24, 'Controles emparejados por edad, educación y sexo, fuera de las artes; criterios RDC.', 494, size=9.0)
    card_row(it, [
        dict(title='Las biografías clásicas', pill='E · L13', body=[
            'En 36 poetas británicos e irlandeses nacidos entre 1705 y 1805, el 17 % estuvo internado en un manicomio, el 22 % tuvo psicosis y el 6 % se suicidó '
            '(Jamison 1993). En 21 poetas húngaros, el 14 % tendría bipolar I y el 53 % bipolar II (Czeizel 2001). Las tasas de suicidio fueron altas en todas las series '
            '(págs. 384–389).']),
        dict(title='Premiados británicos', pill='E · L13', body=[
            'De los escritores y artistas británicos premiados que estudió Jamison (1989), el 38 % había recibido tratamiento por un trastorno afectivo. Los poetas '
            'tomaron más antidepresivos (33 %) y fueron los únicos tratados por manía (17 %): la mitad de ellos había recibido fármacos o ingreso (págs. 390–391).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Las biografías se apoyan en fuentes subjetivas, salvo el suicidio, la psicosis y el internamiento. El estudio de Iowa tiene 30 escritores de nivel desigual, '
            'y el 30 % de sus controles tenía también un trastorno afectivo, más de lo esperado en la población (pág. 390).'])],
        528, X3, where='creatwriters', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 2 · creatividad (2)
def creatfamily(n, part):
    it = new_page('Creatividad y trastorno del ánimo: familiares y adoptados', 'PARTE %s  ·  ESPECTRO · TEMPERAMENTO Y CREATIVIDAD' % part,
                  tag_ok(f'E · L13 (2007), tabla 12–5 (pág. 395; Andreasen 1987) y tabla 12–6 (pág. 396; McNeil 1971) | H · el vínculo sería familiar | relación con pp. {pg_new("creatwriters")} y {pg_old(12)}'), n)
    subtitle(it, 'Los familiares de escritores tienen más trastornos afectivos que los de controles, y los adoptados muy creativos, más enfermedad en sus padres biológicos.')
    t0, t1 = 128.0, 512.0
    panel(it, 50, t0, 640, t1, 'Familiares de primer grado de 30 escritores y 30 controles (%) · tabla 12–5', accent=MAN)
    rows = [('Cualquier trastorno afectivo', 18, 2, '0,001'), ('Trastorno bipolar', 3, 0, '0,056'), ('Depresión mayor', 15, 2, '0,01'),
            ('Alcoholismo', 7, 6, 'NS'), ('Suicidio', 3, 0, 'NS'), ('Cualquier enfermedad mental', 42, 8, '0,0001')]
    _legend(it, 68, t0 + 50, [('116 familiares de escritores', MAN), ('121 familiares de controles', GRAY)], size=9.0)
    it.append(text(586, t0 + 50, 'p', 'Roboto-Bold', 9.4, NAVY))
    y = t0 + 80
    for lab, a, b, p in rows:
        it.append(text(68, y + 9, lab, 'Roboto-Regular', 9.6, INK))
        it.append(rect_top(250, y, 250 + 6.2 * a + 1, y + 9, 1.5, fill=MAN))
        it.append(text(250 + 6.2 * a + 5, y + 9, '%d' % a, 'Roboto-Medium', 8.8, INK))
        it.append(rect_top(250, y + 11, 250 + 6.2 * b + 1, y + 20, 1.5, fill=GRAY))
        it.append(text(250 + 6.2 * b + 5, y + 20, '%d' % b, 'Roboto-Medium', 8.8, INK))
        it.append(text(586, y + 15, p, 'Roboto-Medium' if p != 'NS' else 'Roboto-Regular', 9.0, RED if p != 'NS' else GRAY))
        y += 40
    para(it, 68, t1 - 50, 'Por separado, padres (60 frente a 60) y hermanos dan el mismo patrón: cualquier enfermedad, 42 frente a 8 % en los padres y 43 frente a 8 % en los '
         'hermanos. La tabla imprime n = 121 para los hermanos de los controles, el mismo número que para todos sus familiares.', 554, size=9.0, lead=11.8)
    panel(it, 651, t0, 1141, t1, 'Adoptados según su creatividad · tabla 12–6 (McNeil 1971)', accent=PURPLE)
    _legend(it, 669, t0 + 50, [('Adoptados', PURPLE), ('Padres biológicos', MAN), ('Padres adoptivos', GRAY)], size=9.0)
    y = t0 + 86
    for lab, a, b, c in [('Muy creativos', 30, 27.7, 5.3), ('Por encima de la media', 10, 8.3, 5.0), ('Poco creativos', 0, 12.1, 5.1)]:
        it.append(text(669, y, lab, 'Roboto-Medium', 9.8, INK))
        for k, (v, col) in enumerate([(a, PURPLE), (b, MAN), (c, GRAY)]):
            yy = y + 10 + k * 14
            it.append(rect_top(669, yy, 669 + 11 * v + 1.5, yy + 10, 1.5, fill=col))
            it.append(text(669 + 11 * v + 6, yy + 9, _fmt(v) + ' %', 'Roboto-Medium', 8.8, INK))
        y += 76
    para(it, 669, t1 - 50, 'Porcentaje con enfermedad mental. Los padres adoptivos rondan el 5 % en los tres grupos; la enfermedad sigue a los padres biológicos, '
         'lo que el libro lee como un efecto genético y no de crianza (pág. 396).', 454, size=9.0, lead=11.8)
    card_row(it, [
        dict(title='Del rasgo al rendimiento', pill='H · L13', body=[
            'El libro propone que lo que une enfermedad y creatividad son rasgos del propio trastorno: la aceleración del pensamiento, la fluidez de asociaciones, la '
            'energía y la intensidad emocional de los estados hipomaníacos, más la experiencia de haber estado enfermo (págs. 397–399).']),
        dict(title='Poetas, científicos y jazz', pill='E · L13', body=[
            'Post (1996) halló depresión grave en el 36 % de 50 escritores, el 18 % de 45 científicos, el 15 % de 52 compositores y el 8 % de 48 artistas plásticos. En 40 '
            'músicos de jazz modernos, el 28,5 % tuvo una enfermedad afectiva mayor (Wills 2003; pág. 385).']),
        dict(title='Lectura y límites', pill='I', body=[
            'El estudio familiar tiene 30 escritores y el de adopción no especifica el diagnóstico afectivo. Es una asociación de grupo: no dice que la enfermedad haga '
            f'creativo a nadie ni justifica no tratarla. El efecto del litio sobre la productividad está en la p. {pg_new("lithcreat")}.'])],
        528, X3, where='creatfamily', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 6 · patrón estacional
def seasonal(n, part):
    it = new_page('Patrón estacional: criterios y picos del año', 'PARTE %s  ·  CURSO · ESTACIONALIDAD' % part,
                  tag_ok(f'F · L13 (2007), tabla 16–2 (pág. 683): Rosenthal 1984 y DSM-IV 1994 | E · págs. 679–683 | G · esquema anual de Zis y Goodwin (1979) | relación con p. {pg_new("rapidcyc")}'), n)
    subtitle(it, 'La depresión unipolar tiende a un pico primaveral, la bipolar a uno otoñal e invernal y la manía al verano; el especificador estacional del DSM es más amplio que el TAE.')
    t0, t1 = 128.0, 532.0
    panel(it, 50, t0, 640, t1, 'Dos definiciones · tabla 16–2', accent=BLUE)
    rows = [('1', 'Depresiones recurrentes de otoño e invierno.', 'Relación temporal regular entre el inicio del episodio y un periodo concreto de 60 días del año.'),
            ('2', 'Sin variables psicosociales estacionales que las expliquen.', 'Se excluyen los estresores estacionales evidentes, como quedarse sin trabajo cada invierno.'),
            ('3', 'Periodos sin depresión, de forma regular, en primavera y verano.', 'Remisión completa, o paso a hipomanía o manía, en una época característica del año.'),
            ('4', 'Al menos dos de las depresiones en años consecutivos.', 'En los dos últimos años, dos episodios depresivos mayores con esa relación y ninguno no estacional.'),
            ('5', 'Al menos una cumplió criterios RDC de depresión mayor.', 'Implícito: es un especificador del trastorno bipolar o de la depresión mayor recurrente.'),
            ('6', 'Sin otro trastorno del eje I.', 'Los episodios estacionales superan con mucho a los no estacionales.')]
    _tab(it, 68, t0 + 50, [24, 250, 280], ['', 'Trastorno afectivo estacional (Rosenthal 1984)', 'Patrón estacional (DSM-IV, 1994)'], rows,
         size=9.2, lead=11.8, pad=5, bold0=True, where='seasonal', ymax=t1 - 30)
    para(it, 68, t1 - 22, 'Los autores prefieren los criterios de Rosenthal porque reflejan mejor la biología y el curso (pág. 683).', 554, size=9.0)
    panel(it, 651, t0, 1141, t1, 'A lo largo del año · esquema de Zis y Goodwin (1979)', accent=OCHRE)
    months = 'E F M A M J J A S O N D'.split()
    x0, x1 = 700, 1121
    cw = (x1 - x0) / 12.0
    yt = t0 + 58
    for k, m in enumerate(months):
        it.append(text(x0 + k * cw + cw / 2 - sw(m, 'Roboto-Bold', 9) / 2, yt, m, 'Roboto-Bold', 9, NAVY))
    bands = [('Suicidio', [(3, 5), (8, 10)], NAVY), ('Depresión mayor', [(2, 5), (8, 11)], DEP),
             ('Depresión bipolar I', [(3, 4.5), (9, 10.5)], PURPLE), ('Depresión invernal (¿bipolar II?)', [(0, 2), (11, 12)], BLUE),
             ('Manía e hipomanía', [(4.5, 8)], MAN)]
    y = yt + 22
    for lab, segs, col in bands:
        it.append(text(669, y - 4, lab, 'Roboto-Regular', 9.2, INK))
        for a, b in segs:
            it.append(rect_top(x0 + a * cw, y + 2, x0 + b * cw, y + 13, 3, fill=col))
        y += 36
    it.append(line_top(x0, y - 6, x1, y - 6, LINE, 0.6))
    it.append(text(669, y + 8, 'Fotoperiodo: máximo en verano y mínimo en invierno; su ritmo de cambio es máximo al final', 'Roboto-Regular', 8.8, GRAY))
    it.append(text(669, y + 20, 'del invierno y del verano, cuando se agrupan los picos de depresión y suicidio (pág. 681).', 'Roboto-Regular', 8.8, GRAY))
    para(it, 669, t1 - 34, 'G · franjas aproximadas leídas del esquema del libro; no son frecuencias. La manía pura ingresó más en primavera y los episodios mixtos '
         'al final del verano (Cassidy y Carroll 2002; pág. 681).', 454, size=8.8, lead=11.4)
    card_row(it, [
        dict(title='Bipolaridad y TAE', pill='E · L13', body=[
            'Cuando se escribió la primera edición, cerca de la mitad de las personas con trastorno afectivo estacional eran bipolares, sobre todo de tipo II. Con la '
            'definición más amplia del DSM-IV la proporción estimada es menor y no hay consenso (pág. 683).']),
        dict(title='Prevalencia y latitud', pill='E · L13', body=[
            'En 20 estudios con el cuestionario SPAQ, la prevalencia del trastorno estacional fue del 0 al 9,7 %, con predominio invernal salvo en China, Japón y el '
            'trópico (Magnusson 2000). El efecto de la latitud no se confirmó con criterios DSM-IV en grandes poblaciones (pág. 683).']),
        dict(title='Lectura y límites', pill='I', body=[
            'En Sato (2006), 958 ingresos por depresión mayor, los estados mixtos depresivos siguieron el patrón estacional bipolar y no el unipolar (pág. 681). Las '
            f'curvas de ciclación rápida están en la p. {pg_new("rapidcyc")}.'])],
        548, X3, where='seasonal', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 10 · ventrículos
def ventricles(n, part):
    it = new_page('Ventrículos y surcos: los metaanálisis clásicos', 'PARTE %s  ·  BIOLOGÍA · NEUROIMAGEN CLÁSICA' % part,
                  tag_ok(f'E · L13 (2007), tabla 15–2 (pág. 615; Elkis 1995) y págs. 614–616 (McDonald 2004) | I · efectos de grupo moderados o pequeños | relación con pp. {pg_old(108)} y {pg_old(111)}'), n)
    subtitle(it, 'Los trastornos del ánimo tienen ventrículos laterales y surcos corticales algo mayores que los controles, con efectos moderados y menores que en la esquizofrenia.')
    t0, t1 = 128.0, 520.0
    panel(it, 50, t0, 740, t1, 'Metaanálisis de Elkis (1995) · tabla 15–2', accent=PURPLE)
    hyp = [('Más dilatación ventricular que los controles', 29, '58,4', 11, 15, 3, 0.437, '0,001'),
           ('Más prominencia de surcos que los controles', 10, '58,5', 3, 5, 2, 0.421, '0,001'),
           ('Menos dilatación ventricular que en la esquizofrenia', 11, '31,3', 0, 11, 0, -0.201, '0,002'),
           ('Menos prominencia de surcos que en la esquizofrenia', 3, '—', 0, 3, 0, None, 'datos insuficientes')]
    it.append(text(68, t0 + 50, 'Hipótesis', 'Roboto-Bold', 9.4, NAVY))
    it.append(text(330, t0 + 50, 'Estudios (significativos · no · sin dato)', 'Roboto-Bold', 9.4, NAVY))
    it.append(text(580, t0 + 50, 'Efecto compuesto', 'Roboto-Bold', 9.4, NAVY))
    it.append(line_top(68, t0 + 58, 722, t0 + 58, NAVY, 0.8))
    y = t0 + 84
    for h, ns, pu, s, nsg, nr, es, p in hyp:
        for j, ln in enumerate(wrap(h, 'Roboto-Medium', 9.6, 240)):
            it.append(text(68, y + j * 12, ln, 'Roboto-Medium', 9.6, INK))
        it.append(text(68, y + 26, '%d estudios · %s %% unipolares' % (ns, pu) if pu != '—' else '%d estudios' % ns, 'Roboto-Regular', 8.6, GRAY))
        x = 330
        for cnt, col in ((s, PURPLE), (nsg, HX('#C9BEDB')), (nr, LINE)):
            for _ in range(cnt):
                it.append(rect_top(x, y - 8, x + 6.5, y + 2, 1.2, fill=col))
                x += 8
        if es is not None:
            zx = 640
            it.append(line_top(zx, y - 12, zx, y + 8, GRAY, 0.6))
            it.append(rect_top(min(zx, zx + 120 * es), y - 7, max(zx, zx + 120 * es), y + 1, 1.5, fill=PURPLE if es > 0 else BLUE))
            it.append(text(580, y + 22, '%s%s · p = %s' % ('+' if es > 0 else '−', ('%.3f' % abs(es)).replace('.', ','), p), 'Roboto-Medium', 9.0, INK))
        else:
            it.append(text(580, y, p, 'Roboto-Regular', 9.0, GRAY))
        y += 74
    para(it, 68, t1 - 34, 'Cuadros: estudios significativos (oscuro), no significativos (claro) y sin dato (gris). El efecto compuesto no se relacionó de forma '
         'sistemática con el sexo ni con la polaridad (págs. 614–616).', 654, size=9.0, lead=11.8)
    panel(it, 751, t0, 1141, t1, 'Solo bipolares frente a controles (McDonald 2004)', accent=MAN)
    y = t0 + 60
    for lab, v, p, sig in [('Ventrículo lateral derecho · 5 estudios', 14, '0,03', True), ('Ventrículo lateral izquierdo · 5 estudios', 8, '0,32', False),
                           ('Ambos ventrículos laterales · 6 estudios', 17, '0,06', False)]:
        it.append(text(769, y, lab, 'Roboto-Regular', 9.4, INK))
        it.append(rect_top(769, y + 8, 769 + 14 * v, y + 20, 2, fill=MAN if sig else HX('#E3B8AE')))
        it.append(text(769 + 14 * v + 6, y + 18, '+%d %% · p = %s' % (v, p), 'Roboto-Medium', 9.2, INK))
        y += 54
    para(it, 769, y + 6, 'Con umbrales de inclusión más estrictos, solo el aumento del ventrículo derecho fue significativo. En un recuento de 57 estudios controlados, '
         'cerca de la mitad fue positiva, casi todos hallaron al menos un aumento no significativo y solo uno una disminución significativa (págs. 614–615).',
         354, size=9.2, lead=12.4)
    card_row(it, [
        dict(title='¿Hipoplasia o atrofia?', pill='H · L13', body=[
            'El libro deja abierto si estos déficits de volumen, poco específicos de región, reflejan un problema del desarrollo previo a la enfermedad o un proceso '
            'atrófico posterior. La dilatación podría aumentar con la edad en los bipolares (págs. 615–616).']),
        dict(title='Sin correlato clínico firme', pill='E · L13', body=[
            'Unos estudios relacionan la dilatación con la psicosis o con el déficit cognitivo y otros no, tanto en el bipolar como en la depresión mayor; no había '
            'metaanálisis de esas relaciones en 2007 (pág. 616).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Los metaanálisis mezclan unipolares (casi el 60 %) y bipolares, con TC y RM de los años setenta a noventa. La neuroimagen actual, con muestras mucho '
            f'mayores, está en las pp. {pg_old(108)} y {pg_old(111)}.'])],
        536, X3, where='ventricles', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 11 · psicoterapia (1)
PSY1 = [
    'Psicoeducación breve · tabla 22–1',
    ('Haas 1988', 'Psicoeducación familiar en el ingreso (unas 6 sesiones)', '12 / 8', '18 m', ('mark', '·'), ('mark', '·'), 'Mejor función de rol en las mujeres; mejores actitudes familiares'),
    ('Peet y Harvey 1991', 'Vídeo sobre el litio y visita domiciliaria (2)', '30 / 30', '6 m', ('mark', '·'), ('mark', '+'), 'Más conocimiento del litio; estado clínico no evaluado'),
    ('Van Gent y Zwart 1991', 'Grupo de parejas (5)', '14 / 12', '6–12 m', ('mark', '·'), ('mark', '='), 'Las parejas saben más; adherencia igual a los 12 meses'),
    ('Honig 1997', 'Grupo multifamiliar (6)', '29 / 23*', '3 m', ('mark', '='), ('mark', '='), 'Más familias pasan de emoción expresada alta a baja'),
    ('Miller 2004', 'Grupo multifamiliar (6) o terapia familiar (12)', '30 / 33 / 29', '—', ('mark', '='), ('mark', '·'), 'Recuperación igual; sin medida de recurrencia'),
    'Terapia cognitivo-conductual · tabla 22–2',
    ('Cochran 1984', 'Individual para la adherencia (6)', '14 / 14', '6 m', ('mark', '='), ('mark', '+'), 'Episodios iguales; menos ingresos'),
    ('Hirschfeld-Becker 1998', 'Grupo (11)', '15 / 15', '3 m', ('mark', '+'), ('mark', '·'), 'Más eutimia y menos episodios nuevos'),
    ('Perry 1999', 'Reconocer pródromos y pedir ayuda (7–12)', '34 / 35', '18 m', ('mark', '±'), ('mark', '='), 'Menos recaídas maníacas, no depresivas'),
    ('Weiss 2000', 'Grupo con consumo comórbido (12–20)', '21 / 24*', '3 m', ('mark', '='), ('mark', '·'), 'Menos gravedad del consumo y más abstinencia'),
    ('Lam 2000', 'Individual (12–20)', '13 / 12', '6 m', ('mark', '+'), ('mark', '+'), 'Menos hipomanías y episodios; evaluadores no ciegos'),
    ('Scott 2001', 'Individual (25) frente a lista de espera', '21 / 21', '12 m', ('mark', '·'), ('mark', '·'), 'Menos síntomas y menos ingresos'),
    ('Colom 2003a', 'Psicoeducación en grupo (21)', '60 / 60', '28 m', ('mark', '+'), ('mark', '·'), 'Menos recaídas maníacas, hipomaníacas y depresivas'),
    ('Colom 2003b', 'La misma, en pacientes ya adherentes', '25 / 25', '28 m', ('mark', '+'), ('mark', '·'), 'Menos recurrencias: el efecto no es solo adherencia'),
    ('Lam 2003 y 2005', 'Individual (12–18 y 2 de refuerzo)', '51 / 52', '30 m', ('mark', '+'), ('mark', '+'), '110 días menos en episodio de 900; sobre todo el primer año'),
    ('Ball 2006', 'Individual con técnicas emotivas (18–20)', '25 / 27', '12 m', ('mark', '='), ('mark', '='), 'Menos depresión; solo tendencia en la recaída'),
    ('Scott 2006', 'Individual (20 y 2 de refuerzo)', '127 / 126', '18 m', ('mark', '='), ('mark', '='), 'Sin diferencias; mejor con menos episodios previos'),
]


def psytrials1(n, part):
    it = new_page('Psicoterapias (1): psicoeducación y terapia cognitivo-conductual', 'PARTE %s  ·  TRATAMIENTO · PSICOSOCIAL' % part,
                  tag_ok(f'E · L13 (2007), tablas 22–1 (págs. 890–891) y 22–2 (págs. 892–895): ensayos de 1984 a 2006 | I · la casilla la asigna el atlas a partir del texto de la tabla | relación con pp. {pg_old(114)} y {pg_new("psytrials2")}'), n)
    subtitle(it, 'La psicoeducación estructurada y la terapia cognitiva redujeron las recaídas en ensayos medianos; el ensayo más grande, con pacientes heterogéneos, no.')
    t0, t1 = 128.0, 624.0
    panel(it, 50, t0, 1141, t1, 'Ensayos controlados, uno por fila · el control es el tratamiento habitual salvo que se indique', accent=GREEN)
    _tab(it, 68, t0 + 48, [150, 270, 92, 60, 70, 70, 343],
         ['Estudio', 'Intervención (sesiones)', 'n (activo / control)', 'Seguim.', 'Recaídas', 'Adherencia', 'Resultado principal'],
         PSY1, size=9.0, lead=11.2, pad=3.4, where='psytrials1', ymax=t1 - 30)
    _marklegend(it, 68, t1 - 12, size=8.8)
    it.append(text(700, t1 - 12, '* sin asignación aleatoria (orden de llegada o bloques).  m = meses.', 'Roboto-Regular', 8.8, GRAY))
    card_row(it, [
        dict(title='Más allá de la adherencia', pill='E · L13', body=[
            'En Colom (2003b), los pacientes ya eran adherentes al empezar y aun así la psicoeducación redujo las recurrencias y los episodios depresivos: su mecanismo '
            'iría más allá de mejorar la toma de la medicación (pág. 894).']),
        dict(title='El ensayo grande y negativo', pill='E · L13', body=[
            'Scott (2006) aleatorizó a 253 pacientes: el 32 % estaba en un episodio agudo, el 25 % había tenido 30 episodios o más y el 40 % no completó la terapia. No '
            'hubo diferencias, salvo en quienes tenían menos episodios previos (pág. 895).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Los efectos se diluyen al acabar la terapia (Lam 2005; Ball 2006), lo que sugiere sesiones de refuerzo. La posición de cada terapia en la guía canadiense '
            f'está en la p. {pg_old(114)}.'])],
        640, X3, where='psytrials1', bsize=9.8, lead=13.2)
    return it


# ================================================================== cap. 11 · psicoterapia (2)
PSY2 = [
    'Terapia interpersonal y de ritmos sociales (IPSRT) · tabla 22–3',
    ('Frank 1999 y 2000', 'IPSRT frente a manejo clínico de igual frecuencia, reasignados tras estabilizar', '45 / 45', '2 años', ('mark', '±'), ('mark', '·'), 'Recuperación igual; más tiempo en eutimia y rutinas más regulares'),
    ('Frank 2005', 'IPSRT o manejo clínico intensivo, en fase aguda y de mantenimiento (4 brazos)', '175', '2 años', ('mark', '+'), ('mark', '·'), 'Con IPSRT en la fase aguda, más tiempo sin un nuevo episodio'),
    'Terapia familiar o de pareja · tabla 22–4',
    ('Miller 1991', 'Grupo familiar desde el ingreso (8–12)', '7 / 7', '2 años', ('mark', '+'), ('mark', '·'), 'Menos ingresos y recaídas'),
    ('Clarkin 1998', 'Terapia de pareja (25 en 11 meses)', '19 / 23', 'ninguno', ('mark', '='), ('mark', '+'), 'Síntomas iguales; mejor adherencia y funcionamiento'),
    ('Miklowitz 2000', 'Terapia focalizada en la familia (21 en 9 meses)', '31 / 70', '1 año', ('mark', '+'), ('mark', '·'), 'Menos recaídas depresivas; efecto independiente de la adherencia'),
    ('Miklowitz 2003', 'La misma, frente a manejo de crisis (2)', '31 / 70', '2 años', ('mark', '+'), ('mark', '+'), 'Menos recaídas, más tiempo sin ellas y mejor adherencia'),
    ('Rea 2003', 'La misma, frente a terapia individual (21)', '28 / 25', '2 años', ('mark', '+'), ('mark', '='), 'Menos reingresos y recaídas; efecto mayor tras acabar'),
]


def psytrials2(n, part):
    it = new_page('Psicoterapias (2): ritmos sociales y familia', 'PARTE %s  ·  TRATAMIENTO · PSICOSOCIAL' % part,
                  tag_ok(f'E · L13 (2007), tablas 22–3 (pág. 896) y 22–4 (pág. 897): ensayos de 1991 a 2005 | I · la casilla la asigna el atlas a partir del texto de la tabla | relación con pp. {pg_new("psytrials1")}, {pg_new("socialpred")} y {pg_new("rhythms")}'), n)
    subtitle(it, 'La terapia focalizada en la familia redujo las recaídas frente al manejo de crisis y frente a la terapia individual; la IPSRT alargó el tiempo sin episodio.')
    t0, t1 = 128.0, 420.0
    panel(it, 50, t0, 1141, t1, 'Ensayos controlados, uno por fila', accent=TEAL)
    _tab(it, 68, t0 + 48, [130, 320, 76, 60, 70, 70, 329],
         ['Estudio', 'Intervención (sesiones)', 'n (activo / control)', 'Seguim.', 'Recaídas', 'Adherencia', 'Resultado principal'],
         PSY2, size=9.2, lead=11.6, pad=4.0, where='psytrials2', ymax=t1 - 26)
    _marklegend(it, 68, t1 - 12, size=8.8)
    it.append(text(700, t1 - 12, 'Miklowitz 2000 y 2003 son el mismo ensayo, a 1 y a 2 años.', 'Roboto-Regular', 8.8, GRAY))
    panel(it, 50, 432, 1141, 560, 'Recuento de las dos láminas: ensayos con menos recaídas o episodios que el control', accent=NAVY)
    tally = [('Psicoeducación breve', 0, 2, 3, GRAY), ('Terapia cognitivo-conductual', 5, 4, 2, GREEN),
             ('IPSRT', 1, 1, 0, OCHRE), ('Familia o pareja', 3, 1, 0, TEAL)]
    x = 68
    for lab, pos, other, nm, col in tally:
        it.append(text(x, 476, lab, 'Roboto-Bold', 10, NAVY))
        it.append(text(x, 496, '%d con menos recaídas' % pos, 'Roboto-Medium', 9.6, col if pos else GRAY))
        it.append(text(x, 512, '%d parciales o sin diferencia' % other, 'Roboto-Regular', 9.2, INK))
        it.append(text(x, 528, '%d sin medida de recaída' % nm, 'Roboto-Regular', 9.2, GRAY))
        x += 268
    it.append(text(68, 550, 'Cada ensayo cuenta una vez (Lam 2003 y 2005, y Miklowitz 2000 y 2003, como un solo ensayo). Recuento del atlas.', 'Roboto-Regular', 8.8, GRAY))
    card_row(it, [
        dict(title='Estabilidad del tratamiento', pill='E · L13', body=[
            'En el primer ensayo de Frank, cambiar de modalidad al estabilizarse, fuera a IPSRT o al control, se asoció con recurrencias más rápidas y más síntomas: la '
            'estabilidad del tratamiento importaría por sí misma (pág. 896).']),
        dict(title='Quién se beneficia más', pill='E · L13', body=[
            'En Frank (2005), los pacientes casados, sin enfermedad médica ni ansiedad comórbida, fueron los que más se beneficiaron. En Miklowitz (2000), los de familias '
            'con emoción expresada alta tuvieron la mayor reducción de síntomas (págs. 896–897).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Son ensayos de 14 a 175 pacientes, con controles distintos. La emoción expresada como predictor está en la p. {pg_new("socialpred")}; la hipótesis de '
            f'los ritmos sociales, en la p. {pg_new("rhythms")}.'])],
        576, X3, where='psytrials2', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 11 · cronoterapia
CHR = [  # terapia, latencia (0 horas, 1 días, 2 semanas), duración (0 un día, 1 días-semanas, 2 semanas, 3 semanas-meses, 4 meses, 5 todo el mantenimiento)
    ('Privación total de sueño', 0, 0), ('Privación parcial (segunda mitad de la noche)', 0, 0), ('Privación total o parcial repetida', 0, 1),
    ('Repetida, con antidepresivos', 0, 3), ('Avance de fase del sueño', 0.8, 1.6), ('Privación total y avance de fase', 0, 1.6),
    ('Privación y luz', 0, 2), ('Privación, avance de fase y luz', 0, 2), ('Privación con litio, pindolol o ISRS', 0, 4),
    ('Luz: depresión estacional invernal', 1, 3), ('Luz: depresión no estacional', 2, 3), ('Luz con ISRS: depresión no estacional', 1.6, 3),
    ('Oscuridad o reposo (ciclación rápida o manía)', 1, 5),
]


def chrono(n, part):
    it = new_page('Cronoterapia: privación de sueño, avance de fase y luz', 'PARTE %s  ·  TRATAMIENTO · NO FARMACOLÓGICO' % part,
                  tag_ok(f'E · L13 (2007), tabla 16–1 (pág. 674; Wirz-Justice 2005) y págs. 674–676 | F · recomendaciones ISAD 2004 | E · P1495 (2008) | I · latencias y duraciones ordinales | relación con pp. {pg_new("rhythms")} y {pg_old(75)}'), n)
    subtitle(it, 'La privación de sueño mejora en horas a la mitad o más de los deprimidos, pero casi todos recaen tras dormir; la luz, el litio o el avance de fase prolongan el efecto.')
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 700, t1, 'Cuándo actúa y cuánto dura cada técnica · tabla 16–1', accent=BLUE)
    lat = ['horas', 'días', 'semanas']
    dur = ['un día', 'días', 'semanas', 'semanas a meses', 'meses', 'mantenimiento']
    xl0, xl1 = 325, 415
    xd0, xd1 = 475, 655
    y = t0 + 50
    it.append(text(68, y, 'Técnica', 'Roboto-Bold', 9.4, NAVY))
    it.append(text(xl0 - 6, y, 'Latencia', 'Roboto-Bold', 9.4, NAVY))
    it.append(text(xd0, y, 'Duración de la respuesta', 'Roboto-Bold', 9.4, NAVY))
    for k, s in enumerate(lat):
        x = xl0 + k * (xl1 - xl0) / 2.0
        it.append(text(x - sw(s, 'Roboto-Regular', 8.2) / 2, y + 14, s, 'Roboto-Regular', 8.2, GRAY))
    for k, s in enumerate(dur):
        x = xd0 + k * (xd1 - xd0) / 5.0
        it.append(text(x - sw(s, 'Roboto-Regular', 8.0) / 2, y + 14 + (k % 2) * 10, s, 'Roboto-Regular', 8.0, GRAY))
    y += 40
    it.append(line_top(68, y - 12, 682, y - 12, NAVY, 0.8))
    for lab, la, du in CHR:
        it.append(text(68, y + 3, lab, 'Roboto-Regular', 9.2, INK))
        it.append(line_top(xl0, y, xl1, y, LINE, 0.6))
        it.append(line_top(xd0, y, xd1, y, LINE, 0.6))
        cx = xl0 + la * (xl1 - xl0) / 2.0
        it.append(rect_top(cx - 5, y - 5, cx + 5, y + 5, 5, fill=OCHRE))
        dx = xd0 + du * (xd1 - xd0) / 5.0
        it.append(rect_top(xd0, y - 3, dx, y + 3, 1.5, fill=HX('#BBD3EA')))
        it.append(rect_top(dx - 5, y - 5, dx + 5, y + 5, 5, fill=BLUE))
        y += 23.0
    para(it, 68, t1 - 26, 'Posición ordinal, no a escala: la tabla da «horas», «~3 días», «1–2 semanas», «semanas/meses», etc. ISRS: inhibidores selectivos de la recaptación de serotonina.', 614, size=8.8)
    panel(it, 711, t0, 1141, t1, 'Las cifras del capítulo', accent=OCHRE)
    facts = [('≈ 60 %', 'de los deprimidos, sea cual sea el subtipo, mejora de forma marcada en horas con la privación de sueño, según el comité de la ISAD (2004).'),
             ('50–60 %', 'mejora de forma transitoria tras una noche sin dormir, y el 80 % recae tras una noche de sueño (metaanálisis de Wu y Bunney 1990).'),
             ('50 %', 'recae incluso con una siesta, peor por la mañana que por la tarde (Wiegand 1987 y 1993).'),
             ('4,85 % · 5,83 %', 'viraron a manía y a hipomanía, respectivamente, 206 deprimidos bipolares con tres noches de privación alternas (Colombo 1999). La '
              'estimación previa de uno de cada cuatro procedía de cicladores rápidos.')]
    y = t0 + 56
    for big, s in facts:
        it.append(text(729, y + 4, big, 'Roboto-Bold', 15, OCHRE))
        y = para(it, 729, y + 22, s, 394, size=9.6, lead=13.0) + 16
    y = 424.0
    it.append(line_top(729, y, 1123, y, LINE, 0.8))
    it.append(text(729, y + 17, 'Respuesta final según el genotipo HTR2A rs6313 (P1495, 2008)', 'Roboto-Bold', 10.4, NAVY))
    for k, (g, lab, v, col) in enumerate((('T/T', '13 de 16 · 81,3 %', 81.3, OCHRE), ('T/C', '19 de 46 · 41,3 %', 41.3, BLUE), ('C/C', '10 de 18 · 55,6 %', 55.6, BLUE))):
        yb = y + 27 + k * 16
        it.append(text(729, yb + 9, g, 'Roboto-Medium', 9.4, INK))
        it.append(rect_top(757, yb, 757 + 2.5 * 100, yb + 11, 2, fill=HX('#ECEFF2')))
        it.append(rect_top(757, yb, 757 + 2.5 * v, yb + 11, 2, fill=col))
        it.append(text(1017, yb + 9, lab, 'Roboto-Medium', 9.4, INK))
    yb = para(it, 729, y + 88, '80 ingresados con depresión bipolar I sin psicosis, tres ciclos de privación total; respuesta: HDRS < 8 (p = 0,0215). El grupo T/T partía de '
              'menor gravedad (18,75 frente a unos 22). Un solo centro, sin placebo: no permite elegir el tratamiento por el genotipo.', 394, size=8.8, lead=11.6)
    if yb > t1:
        L.WARN.append('chrono: genotipo hasta %.0f' % yb)
    card_row(it, [
        dict(title='Más respuesta en el bipolar', pill='E · L13', body=[
            'Barbini (1998) halló más respuesta en los bipolares que en los unipolares a tres ciclos de privación total, y ningún unipolar viró. La mejoría subjetiva solo '
            'apareció en el grupo bipolar (pág. 675). La privación de sueño induce manía en bipolares predispuestos (Wehr y Sack 1988).']),
        dict(title='Luz y avance de fase', pill='F · L13', body=[
            'La ISAD (2004) considera la luz eficaz también en la depresión no estacional y, añadida al litio en el bipolar, acelera la respuesta. Recomendó ensayos '
            'de privación de sueño y luz con seguimiento de las recurrencias (pág. 675).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'La tabla mezcla depresión unipolar y bipolar y no da tamaños de efecto. Los autores atribuyen el escaso interés a las recaídas tras dormir y a la falta '
            f'de financiación no farmacológica (pág. 674). Los ritmos como modelo están en la p. {pg_new("rhythms")}; los pródromos y el sueño, en la p. {pg_old(75)}.'])],
        572, X3, where='chrono', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 13 · litio y creatividad
def lithcreat(n, part):
    it = new_page('Litio, productividad y creatividad', 'PARTE %s  ·  FARMACOLOGÍA · ADHERENCIA' % part,
                  tag_ok(f'E · L13 (2007), tabla 12–9 (pág. 405; Marshall 1970 y Schou 1979) y págs. 403–405 | I · series abiertas sin control | relación con pp. {pg_new("adherence")} y {pg_new("creatfamily")}'), n)
    subtitle(it, 'Tres de cada cuatro artistas y escritores con litio dijeron producir igual o más; uno de cada seis lo dejó por sus efectos sobre el trabajo.')
    t0, t1 = 128.0, 512.0
    panel(it, 50, t0, 560, t1, 'Productividad con litio · tabla 12–9', accent=OCHRE)
    series = [('Marshall 1970 · 6 artistas y empresarios', 5, 0, 1, 1, 6), ('Schou 1979 · 24 artistas y escritores', 12, 6, 6, 4, 24),
              ('Total · 30', 17, 6, 7, 5, 30)]
    _legend(it, 68, t0 + 50, [('Aumentó', GREEN), ('Sin cambios', GRAY), ('Disminuyó', MAN)], size=9.0)
    y = t0 + 80
    W = 400
    for lab, a, b, c, ref, tot in series:
        it.append(text(68, y, lab, 'Roboto-Medium', 9.8, INK))
        x = 68
        for v, col in ((a, GREEN), (b, GRAY), (c, MAN)):
            w = W * v / tot
            if v:
                it.append(rect_top(x, y + 8, x + w, y + 28, 0, fill=col))
                s = '%d' % v
                it.append(text(x + w / 2 - sw(s, 'Roboto-Bold', 10) / 2, y + 22, s, 'Roboto-Bold', 10, WHITE))
            x += w
        it.append(text(68 + W + 8, y + 22, 'dejaron: %d' % ref, 'Roboto-Regular', 9.0, INK))
        y += 62
    para(it, 68, y + 2, 'Total: aumentó el 57 %, sin cambios el 20 % y disminuyó el 23 %; el 17 % rechazó seguir con el litio. La mayoría vivía de su trabajo creativo, '
         'pero no estaba en lo más alto de su disciplina (pág. 404).', 474, size=9.4, lead=12.6)
    panel(it, 571, t0, 1141, t1, 'Lo que añaden otros estudios (págs. 403–404)', accent=PURPLE)
    rows = [('Schou 1968', '3 investigadores sanos, ensayo corto', 'Indiferencia y malestar leve; menos iniciativa, concentración y memoria, con el razonamiento intacto'),
            ('Polatin y Fieve 1971', 'Experiencia clínica', 'Los creativos que trabajan en hipomanía describen el litio como un «freno» y algunos prefieren los altibajos'),
            ('Judd 1977', 'Voluntarios sanos, ensayo corto', 'Sin efecto sobre la creatividad'),
            ('Shaw 1986', 'Bipolares como sus propios controles', 'Peor productividad asociativa y menos originalidad con litio'),
            ('Kocsis 1993', 'Retirada del litio', 'Mejoran la memoria, la creatividad y la motricidad; no las asociaciones idiosincrásicas'),
            ('Stoll 1996', '7 pacientes, serie abierta', 'Sustituir parcial o totalmente el litio por divalproato redujo el embotamiento atribuido al litio')]
    _tab(it, 589, t0 + 50, [120, 150, 264], ['Estudio', 'Diseño', 'Hallazgo'], rows, size=9.2, lead=11.6, pad=4.6, where='lithcreat', ymax=t1 - 12)
    card_row(it, [
        dict(title='Por qué los resultados divergen', pill='E · L13', body=[
            'El efecto del litio sobre la cognición es probablemente distinto en bipolares y en sanos (Pons 1985), lo que explicaría la discordancia entre Judd y Shaw. '
            'Además, el litio actúa sobre el impulso y la personalidad, no solo sobre la cognición (pág. 404).']),
        dict(title='Lo que pide el libro', pill='E · L13', body=[
            'Los artistas y escritores son un grupo de alto riesgo que debe evaluarse y aconsejarse como tal. El clínico ha de sopesar los posibles beneficios del ánimo '
            'para la obra frente al riesgo de suicidio, ingreso y consumo, y usar la dosis eficaz más baja posible (pág. 405).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'No hay estudios controlados de productividad con litio; la tabla reúne 30 casos de dos series abiertas. «Me siento menos creativo» es el cuarto motivo de '
            f'abandono para los pacientes en la p. {pg_new("adherence")}.'])],
        528, X3, where='lithcreat', bsize=10.2, lead=14.0)
    return it


for _f in (kidmania, kidcomorb, kidtx, persdis, socialpred, creatwriters, creatfamily, seasonal, ventricles,
           psytrials1, psytrials2, chrono, lithcreat):
    _f.nofix = True

PLACE = [('2', 'tempclin', creatwriters), ('2', 'creatwriters', creatfamily),
         ('6', 'rapidcyc', seasonal),
         ('8', 97, persdis), ('8', 98, socialpred),
         ('9', 100, kidmania), ('9', 'kidmania', kidcomorb), ('9', 'kidcomorb', kidtx),
         ('10', 108, ventricles),
         ('11', 114, psytrials1), ('11', 'psytrials1', psytrials2), ('11', 'psytrials2', chrono),
         ('13', 'adherence', lithcreat)]
