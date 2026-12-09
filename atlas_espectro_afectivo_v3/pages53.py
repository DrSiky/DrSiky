"""Atlas v4.0 · lote 8: once láminas nativas tomadas de Goodwin y Jamison (L13, 2.ª ed., 2007) para los capítulos 1, 2, 4, 5, 10 y 13.

Fuente única: Goodwin FK, Jamison KR, *Manic-Depressive Illness: Bipolar Disorders and Recurrent Depression*, 2.ª ed., Oxford
University Press, 2007 (L13). Las tablas del libro reúnen estudios de 1922 a 2006; cada cifra se cita con el año del estudio
original y la página impresa del libro («pág. N»). Se transcribe lo que dice el libro; donde el texto y la tabla no coinciden, se
señala. Las remisiones «p. N» a otras láminas del atlas salen ya en numeración final (funciones `nofix`).

  maniamood     · cap. 1 · síntomas afectivos y cognitivos de la manía (tablas 2–1 y 2–3)
  maniabehav    · cap. 1 · actividad, conducta y psicosis en la manía (tablas 2–7 y 2–9)
  maniastages   · cap. 1 · las tres fases de la manía de Carlson y Goodwin (tabla 2–2, fig. 2–2)
  bpdepsx       · cap. 1 · síntomas de la depresión bipolar y psicosis por polo (tablas 2–8 y 2–12)
  kraepmixed    · cap. 4 · las seis formas mixtas de Kraepelin (tabla 2–13)
  mixedrates    · cap. 4 · frecuencia y síntomas de los estados mixtos (tablas 2–14 y 2–15)
  bpup          · cap. 5 · depresión bipolar frente a unipolar (tabla 1–3)
  bp1bp2        · cap. 5 · bipolar I frente a bipolar II (tabla 1–4)
  epicross      · cap. 2 · prevalencia del bipolar I en siete países e intentos de suicidio (tablas 5–3, 5–7 y 5–8)
  twins         · cap. 10 · gemelos y adopción (tablas 13–3 y 13–4)
  adherence     · cap. 13 · falta de adherencia y sus motivos (tablas 21–2 y 21–4)
"""
from pages43 import tag_ok, bars, X3  # noqa: F401
from pages41 import panel, card_row, subtitle, para, chip, PALE, DEP, MAN, DEPL, MANL, GREEN  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, PURPLE  # noqa: F401
import layout31 as L

PG = None
POS = {}


def pg_old(p151):
    return PG(p151)


def pg_new(name):
    return POS[name]


def _fmt(v):
    s = ('%.1f' % v) if abs(v - round(v)) > 1e-9 else '%d' % round(v)
    return s.replace('.', ',')


def _hb(it, x0, base0, rows, vmax, width, label_w, pitch=22.0, lsize=10.2, h=11.0, suffix=' %', vsize=9.6):
    """Barras horizontales: rows = (etiqueta, valor, color[, texto]). Devuelve la última línea base."""
    xb = x0 + label_w
    span = width - label_w - 58
    for k, r in enumerate(rows):
        lab, v, col = r[0], r[1], r[2]
        yb = base0 + pitch * k
        it.append(text(x0, yb + 3, lab, 'Roboto-Regular', lsize, INK))
        ln = span * v / vmax
        it.append(rect_top(xb, yb - h / 2 - 1, xb + max(ln, 1.5), yb + h / 2 - 1, 2, fill=col))
        it.append(text(xb + ln + 5, yb + 3, r[3] if len(r) > 3 else _fmt(v) + suffix, 'Roboto-Medium', vsize, INK))
    return base0 + pitch * len(rows)


def _cell(it, x0, t, x1, b, s, size=10.0, col=INK, font='Roboto-Regular', lead=None, align='left'):
    lead = lead or size + 3
    lines = wrap(s, font, size, x1 - x0 - 12)
    hgt = len(lines) * lead
    y = t + (b - t - hgt) / 2 + size
    for ln in lines:
        x = x0 + 6 if align == 'left' else (x0 + x1) / 2 - sw(ln, font, size) / 2
        it.append(text(x, y, ln, font, size, col))
        y += lead
    return len(lines)


def _legend(it, x, base, items, size=9.4):
    for lab, col in items:
        it.append(rect_top(x, base - 8, x + 12, base + 1, 2, fill=col))
        it.append(text(x + 17, base, lab, 'Roboto-Regular', size, INK))
        x += 17 + sw(lab, 'Roboto-Regular', size) + 18
    return x


# ================================================================== cap. 1 · síntomas afectivos y cognitivos de la manía
def maniamood(n, part):
    it = new_page('Manía: síntomas afectivos y cognitivos', 'PARTE %s  ·  FENOMENOLOGÍA · MANÍA' % part,
                  tag_ok('E · L13 (2007), tablas 2–1 y 2–3 (págs. 41 y 44): series de 1945 a 2005 | I · medias ponderadas de estudios heterogéneos | relación con pp. %d y %d'
                         % (pg_old(24), pg_old(25))), n)
    subtitle(it, 'En las series clínicas la irritabilidad es más frecuente que la euforia, y casi la mitad de los pacientes maníacos tiene ánimo depresivo.')
    t0, t1 = 128.0, 448.0
    panel(it, 50, t0, 590, t1, 'Ánimo · tabla 2–1 (pág. 41) · 1.121 pacientes', accent=RED)
    _hb(it, 68, t0 + 66, [
        ('Irritabilidad', 71, MAN), ('Euforia', 63, MAN), ('Expansividad', 60, MAN),
        ('Labilidad', 49, PURPLE), ('Ánimo depresivo', 46, DEP)], 100, 504, 150, pitch=34, h=15)
    para(it, 68, t1 - 64, 'Media ponderada de 16 series publicadas entre 1965 y 2005. La serie de Winokur (1969) se excluye del cálculo porque cuenta '
         'episodios y no pacientes. En la serie de Cassidy (1998; 316 pacientes) se usó un umbral alto para cada síntoma.', 504, size=9.6, lead=12.8)
    panel(it, 601, t0, 1141, t1, 'Cognición sin psicosis · tabla 2–3 (pág. 44) · 968 pacientes', accent=PURPLE)
    _hb(it, 619, t0 + 66, [
        ('Fuga de ideas o pensamiento acelerado', 76, PURPLE), ('Distraibilidad o mala concentración', 75, PURPLE),
        ('Grandiosidad', 73, MAN), ('Confusión (desorientación, fallos de memoria)', 29, GRAY)], 100, 504, 250, pitch=40, h=15)
    para(it, 619, t1 - 64, 'Media ponderada de 13 series publicadas entre 1945 y 2005. La confusión se definió de manera muy desigual: desde no poder seguir el hilo '
         'de una conversación hasta la desorientación y los fallos graves de memoria (pág. 43).', 504, size=9.6, lead=12.8)
    card_row(it, [
        dict(title='La depresión dentro de la manía', pill='E · L13', body=[
            'Winokur (1969) observó ánimo depresivo en el 68 % de sus pacientes maníacos, y las «contaminaciones depresivas breves» fueron más frecuentes en las mujeres '
            '(79 %) que en los hombres (49 %) (pág. 40). Kotin y Goodwin (1972) hallaron en 10 de 20 pacientes más depresión durante la manía que en sus periodos '
            'depresivos, con correlación positiva entre ambas puntuaciones (pág. 43).']),
        dict(title='Un ánimo que cambia de hora en hora', pill='E · L13', body=[
            'En la serie de Winokur, solo el 5 % de los pacientes mantuvo el mismo ánimo durante horas o días (pág. 41). Según el libro, la depresión, la irritabilidad y '
            'la labilidad se ven menos al principio del episodio, aunque pocos estudios precisaron en qué fase o con qué gravedad observaban (pág. 40).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Las series tienen entre 9 y 316 pacientes, casi todas hospitalarias y anteriores a los criterios actuales, y los rangos son amplios: la distraibilidad va del 16 '
            'al 100 % y la confusión del 8 al 58 % (pág. 43). Las medias describen la manía hospitalizada de la segunda mitad del siglo XX, no la frecuencia de cada síntoma '
            'en la consulta actual.'])],
        464, X3, where='maniamood', bsize=10.6, lead=14.8)
    return it


# ================================================================== cap. 1 · actividad, conducta y psicosis
def maniabehav(n, part):
    it = new_page('Manía: actividad, conducta y psicosis', 'PARTE %s  ·  FENOMENOLOGÍA · MANÍA' % part,
                  tag_ok('E · L13 (2007), tabla 2–9 (págs. 61–62; 1922–2005) y tabla 2–7 (págs. 54–56; 33 estudios, 1922–2005) | I · medias ponderadas | relación con pp. %d y %d'
                         % (pg_new('maniamood'), pg_old(52))), n)
    subtitle(it, 'Hiperactividad, verborrea, habla apremiante y menos sueño aparecen en más de ocho de cada diez pacientes; seis de cada diez tienen o han tenido psicosis.')
    t0, t1 = 128.0, 478.0
    panel(it, 50, t0, 590, t1, 'Actividad y conducta · tabla 2–9 · 1.857 pacientes', accent=OCHRE)
    _hb(it, 68, t0 + 54, [
        ('Hiperactividad', 90, OCHRE), ('Verborrea', 89, OCHRE), ('Habla rápida o apremiante', 88, OCHRE),
        ('Sueño reducido (insomnio o menor necesidad)', 83, OCHRE), ('Hipersexualidad', 51, MAN), ('Conducta violenta o agresiva', 47, RED),
        ('Religiosidad', 39, PURPLE), ('Adornos en la cabeza', 34, PURPLE), ('Extravagancia (gasto)', 32, PURPLE),
        ('Desnudez o exhibición sexual', 29, PURPLE), ('Regresión pronunciada', 28, GRAY), ('Catatonía', 24, GRAY),
        ('Incontinencia o embadurnamiento fecal', 13, GRAY)], 100, 504, 250, pitch=21.0, h=10, lsize=9.8)
    para(it, 68, t1 - 22, 'Media ponderada de los estudios que midieron cada conducta (de 1 a 7 por fila).', 504, size=9.4)
    panel(it, 601, t0, 1141, t1, 'Psicosis · tabla 2–7 · 5.973 pacientes', accent=RED)
    _hb(it, 619, t0 + 54, [
        ('Psicosis presente o en la historia', 61, RED), ('Delirios, cualquiera', 53, RED), ('Delirios de grandeza', 31, MAN),
        ('Delirios persecutorios o paranoides', 29, MAN), ('Alucinaciones, cualquiera', 23, PURPLE), ('Trastorno del pensamiento', 19, GRAY),
        ('Alucinaciones auditivas', 18, PURPLE), ('Síntomas de primer rango de Schneider', 18, GRAY), ('Alucinaciones visuales', 12, PURPLE),
        ('Delirios de pasividad', 12, MAN)], 100, 504, 250, pitch=24.0, h=11, lsize=9.8)
    para(it, 619, t1 - 48, 'Medias ponderadas de todos los estudios (fila «all» de la tabla). Si solo se cuentan los datos de toda la vida, los síntomas de primer rango '
         'suben al 34 % y el trastorno del pensamiento baja al 9 % (pág. 56).', 504, size=9.4, lead=12.4)
    card_row(it, [
        dict(title='Catatonía y mixticidad', pill='E · L13', body=[
            'Una de cada cuatro personas en manía presenta catatonía, y más de la mitad es hipersexual (pág. 61). Una nota de la tabla 2–9 recoge que el 62 % de los '
            'pacientes con manía mixta mostró catatonía, frente al 5 % de los que tenían manía pura (pág. 62).']),
        dict(title='Cómo son los delirios y las alucinaciones', pill='E · L13', body=[
            'Los delirios maníacos suelen ser grandiosos y expansivos, a menudo religiosos y no pocas veces paranoides (pág. 57). Las alucinaciones son menos frecuentes '
            'que los delirios, breves, de modalidad cambiante y con frecuencia extáticas; por su forma se parecen más a las psicosis orgánicas que a la esquizofrenia (pág. 59).']),
        dict(title='Pronóstico y activación', pill='E · L13', body=[
            'La relación entre psicosis y curso a largo plazo no está clara, pero hay más acuerdo en que la psicosis incongruente con el ánimo predice peor evolución; la '
            'psicosis no se asoció a más intentos de suicidio (pág. 57). Akiskal (2001) y Bauer (1994) proponen la activación psicomotora, y no la euforia, como núcleo '
            'definitorio de la manía (pág. 60).'])],
        494, X3, where='maniabehav', bsize=10.4, lead=14.6)
    return it


# ================================================================== cap. 1 · las tres fases de la manía
STAGES = [
    ('Fase I', 'equivale a la hipomanía', (0.80, 0.55, 0.30)),
    ('Fase II', 'manía aguda', MAN),
    ('Fase III', 'estado psicótico indiferenciado', RED),
]
SGRID = [
    ('Ánimo', ['Afecto lábil; predomina la euforia; irritabilidad si no se satisfacen sus demandas.',
               'Más disforia y depresión; hostilidad y enfado abiertos.',
               'Claramente disfórico; pánico; desesperanza.']),
    ('Cognición', ['Expansividad, grandiosidad y exceso de confianza; pensamiento coherente pero a veces tangencial; preocupación sexual y religiosa; pensamientos acelerados.',
                   'Fuga de ideas; desorganización cognitiva; delirios.',
                   'Incoherencia y clara pérdida de asociaciones; delirios extraños e idiosincrásicos; alucinaciones en un tercio; desorientación en tiempo y lugar; '
                   'ideas de referencia ocasionales.']),
    ('Conducta', ['Más actividad psicomotora; más iniciativa y velocidad del habla; más gasto, tabaco y uso del teléfono.',
                  'Aceleración psicomotora continuada; habla más apremiante; agresiones ocasionales.',
                  'Actividad psicomotora frenética y a menudo extraña.']),
]
CASE = [
    ('I', 'Habla algo apremiante y tangencial; hiperactivo; contento.'),
    ('II', 'Paranoide, hiperreligioso, verborreico; deambula; muchas llamadas; grandioso.'),
    ('III', 'Delirante («tiene visión de rayos X»); habla con su padre muerto; pánico; lábil; a veces desorientado; muy enfadado.'),
    ('II', 'Aún paranoide, pero más colaborador; inquieto; hipersexual; manipulador; aún enfadado.'),
    ('I', 'Más tranquilo y organizado; habla en exceso; seductor; aún deprimido.'),
    ('Normal', 'Adecuado y realista; se preocupa por los demás.'),
]


def maniastages(n, part):
    it = new_page('Las tres fases de la manía (Carlson y Goodwin, 1973)', 'PARTE %s  ·  FENOMENOLOGÍA · MANÍA' % part,
                  tag_ok('E · L13 (2007), tabla 2–2 y fig. 2–2 (págs. 42–43), de Carlson y Goodwin (1973; 20 pacientes) | I · descripción, no criterio | relación con pp. %d y %d'
                         % (pg_new('maniamood'), pg_new('maniabehav'))), n)
    subtitle(it, 'La manía escala de la euforia a la irritabilidad y al pánico; la actividad crece de forma continua, pero la psicosis aparece de golpe.')
    t0, t1 = 128.0, 452.0
    panel(it, 50, t0, 1141, t1, 'Rasgos clínicos de cada fase (tabla 2–2, pág. 42)', accent=RED)
    x0, lw = 66, 104
    cw = (1125 - x0 - lw) / 3.0
    yh = t0 + 44
    for k, (nm, sub, col) in enumerate(STAGES):
        a0 = x0 + lw + k * cw
        it.append(rect_top(a0 + 4, yh, a0 + cw - 4, yh + 34, 6, fill=col))
        s = '%s · %s' % (nm, sub)
        it.append(text(a0 + cw / 2 - sw(s, 'Roboto-Bold', 11.4) / 2, yh + 22, s, 'Roboto-Bold', 11.4, WHITE))
    y = yh + 42
    for ri, (row, cells) in enumerate(SGRID):
        rh = 78.0 if ri == 1 else 58.0
        it.append(text(x0, y + rh / 2 + 4, row, 'Roboto-Bold', 11.4, NAVY))
        for k, s in enumerate(cells):
            a0 = x0 + lw + k * cw
            it.append(rect_top(a0 + 4, y + 3, a0 + cw - 4, y + rh - 3, 6, fill=PALE))
            _cell(it, a0 + 8, y + 3, a0 + cw - 8, y + rh - 3, s, size=10.2, lead=13.4)
        y += rh
    if y > t1 - 4:
        L.WARN.append('maniastages: rejilla hasta %.0f' % y)
    para(it, x0, t1 - 14, 'Adaptado de Carlson y Goodwin (1973). La fase III se distingue mal, en apariencia, de otras psicosis agudas (pág. 43).', 1050, size=9.4)
    c0, c1 = 466.0, 586.0
    panel(it, 50, c0, 1141, c1, 'Un caso de la serie, días 93 a 115 de ingreso (fig. 2–2, pág. 42)', accent=OCHRE)
    bw = (1125 - 66) / 6.0
    cols = {'I': (0.80, 0.55, 0.30), 'II': MAN, 'III': RED, 'Normal': TEAL}
    for k, (st, s) in enumerate(CASE):
        a0 = 66 + k * bw
        it.append(rect_top(a0 + 3, c0 + 40, a0 + bw - 3, c0 + 58, 5, fill=cols[st]))
        lab = 'Fase ' + st if st != 'Normal' else 'Normal'
        it.append(text(a0 + bw / 2 - sw(lab, 'Roboto-Bold', 10) / 2, c0 + 53, lab, 'Roboto-Bold', 10, WHITE))
        para(it, a0 + 6, c0 + 74, s, bw - 14, size=9.2, color=INK, lead=11.6)
    card_row(it, [
        dict(title='Cómo se definieron las fases', pill='E · L13', body=[
            'Veinte pacientes ingresados, puntuados dos veces al día por consenso del equipo de enfermería y contrastados con las notas de psiquiatras y enfermeras. '
            'El criterio principal fue el ánimo predominante: euforia en la fase I, enfado e irritabilidad en la II y pánico en la III (págs. 42–43).']),
        dict(title='Continuo en la actividad, salto en la psicosis', pill='E · L13', body=[
            'La actividad psicomotora creció sin cortes en las tres fases y el ánimo maníaco en las dos primeras. La fase III empezó de forma relativamente brusca con '
            'alucinaciones, trastorno formal del pensamiento y delirium. Aun en los inicios súbitos, las fases previas estaban presentes, aunque fueran breves (pág. 43).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Es una serie de 20 casos de 1973, anterior a los criterios operativos. El libro hace corresponder la fase I con la hipomanía y la II con la manía aguda; el '
            'esquema describe cómo evoluciona un episodio y no es un criterio diagnóstico.'])],
        600, X3, where='maniastages', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 1 · depresión bipolar
DEPROWS = [
    ('Sueño', None, None, None),
    ('Insomnio', '100', '', ''), ('Alteración global del sueño', '', '', '85'), ('Dificultad para dormirse', '58', '', ''),
    ('Despertar precoz', '27', '', '77'), ('Hipersomnia', '23', '', ''),
    ('Actividad', None, None, None),
    ('Fatiga', '76', '', ''), ('Enlentecimiento psicomotor', '76', '83', ''), ('Aislamiento social', '100', '', ''),
    ('Peso, apetito y libido', None, None, None),
    ('Pérdida de apetito', '97', '50', '45'), ('Aumento de apetito', '', '', '23'), ('Pérdida de peso', '', '', '26'),
    ('Pérdida de interés sexual', '73', '', '77'),
    ('Otros', None, None, None),
    ('Quejas somáticas', '67', '', ''), ('Variación diurna del ánimo', '64', '', '72'),
]
PSY = [  # (estudio, delirios manía, delirios depresión, alucinaciones manía, alucinaciones depresión)
    ('Winokur 1969*', 48, 33, 21, 6),
    ('Carlson y Strober 1979', 56, 66, 33, 50),
    ('Rosenthal 1980', 96, 28, 66, 24),
    ('Black y Nasrallah 1989', 44, 12, 14, 8),
    ('Baethge 2005', None, None, 11, 11),
]


def bpdepsx(n, part):
    it = new_page('Depresión bipolar: síntomas somáticos y psicosis', 'PARTE %s  ·  FENOMENOLOGÍA · DEPRESIÓN' % part,
                  tag_ok('E · L13 (2007), tabla 2–12 (pág. 73; 1969–1985) y tabla 2–8 (pág. 59; 1969–2005) | I · tres series pequeñas | relación con pp. %d y %d'
                         % (pg_old(26), pg_new('psychdep'))), n)
    subtitle(it, 'Sueño alterado, fatiga y enlentecimiento en tres de cada cuatro pacientes; en tres de cuatro series, los delirios son más frecuentes en la manía que en la depresión.')
    t0, t1 = 128.0, 478.0
    panel(it, 50, t0, 590, t1, 'Actividad, conducta y síntomas somáticos (%) · tabla 2–12', accent=DEP)
    cx = [68, 330, 420, 510]
    heads = ['Síntoma', 'Winokur 1969', 'Carlson 1979', 'Casper 1985']
    yh = t0 + 52
    for k, h in enumerate(heads):
        it.append(text(cx[k], yh, h, 'Roboto-Bold', 9.8, NAVY))
    it.append(line_top(68, yh + 6, 572, yh + 6, LINE, 0.8))
    y = yh + 20
    for lab, a, b, c in DEPROWS:
        if a is None:
            it.append(text(68, y, lab, 'Roboto-Bold', 9.6, DEP))
            y += 14.0
            continue
        it.append(text(80, y, lab, 'Roboto-Regular', 9.8, INK))
        for k, v in enumerate((a, b, c)):
            it.append(text(cx[k + 1] + 20, y, v if v else '–', 'Roboto-Medium' if v else 'Roboto-Regular', 9.8, INK if v else LINE))
        y += 14.4
    if y > t1 - 20:
        L.WARN.append('bpdepsx: tabla hasta %.0f' % y)
    para(it, 68, t1 - 14, '* Winokur cuenta 100 episodios de 61 pacientes. El guion indica síntoma no medido.', 504, size=9.2)
    panel(it, 601, t0, 1141, t1, 'Psicosis por polo en los mismos pacientes (%) · tabla 2–8', accent=RED)
    _legend(it, 619, t0 + 50, [('Manía', MAN), ('Depresión', DEP)])
    y = t0 + 76
    for blk, (ia, ib) in (('Delirios', (1, 2)), ('Alucinaciones', (3, 4))):
        it.append(text(619, y, blk, 'Roboto-Bold', 10.2, NAVY))
        y += 16
        for row in PSY:
            if row[ia] is None:
                continue
            it.append(text(631, y + 3, row[0], 'Roboto-Regular', 9.6, INK))
            xb, span = 790, 290
            for j, (v, col) in enumerate(((row[ia], MAN), (row[ib], DEP))):
                yy = y - 5 + j * 9
                it.append(rect_top(xb, yy, xb + span * v / 100.0, yy + 7.5, 1.5, fill=col))
                it.append(text(xb + span * v / 100.0 + 4, yy + 7, '%d' % v, 'Roboto-Medium', 8.6, INK))
            y += 22
        y += 4
    para(it, 619, y + 2, '* Solo alucinaciones auditivas. En Rosenthal, el 96 % incluye delirios en eutimia. Mantere (2004), sin separar delirios y alucinaciones: '
         'psicosis en el 44 % de las manías, el 9 % de las depresiones y el 40 % de los estados mixtos; Baethge (2005): alucinaciones en el 23 % de los mixtos (pág. 59).',
         504, size=9.2, lead=12.0)
    card_row(it, [
        dict(title='Lo que domina en la depresión bipolar', pill='E · L13', body=[
            'Las alteraciones del sueño son marcadas y generalizadas; la fatiga y el enlentecimiento aparecen en unas tres cuartas partes, y son comunes la pérdida de '
            'apetito y de deseo sexual. La mayoría tiene quejas somáticas y variación diurna, con peor ánimo por la mañana. Las mujeres refieren más cambios de peso '
            'y apetito (págs. 72–73).']),
        dict(title='Psicosis depresiva y bipolar I', pill='E · L13', body=[
            'En tres estudios familiares (4.724 sujetos), el bipolar I predijo la psicosis en la depresión frente a la depresión recurrente (OR 4,61); el bipolar II, no '
            '(OR 1,05) (P234, 2007; p. %d). El libro, que citaba el trabajo en prensa, da OR 5,13. Las depresiones bipolares psicóticas tienen un curso más grave y '
            'crónico, con menos rasgos atípicos (pág. 72).' % pg_new('psychdep')]),
        dict(title='Lectura y límites', pill='I', body=[
            'La tabla 2–12 reúne solo tres series (1969–1985) con definiciones distintas, y un guion es un síntoma no medido, no un síntoma ausente. Las cifras de psicosis por '
            'polo proceden de estudios pequeños, salvo Black y Nasrallah (467 pacientes; pág. 55), y no son comparables entre sí.'])],
        494, X3, where='bpdepsx', bsize=10.2, lead=14.2)
    return it


# ================================================================== cap. 4 · las seis formas mixtas de Kraepelin
KFORMS = [
    ('I', 'Manía depresiva o ansiosa', ('D', 'M', 'M'),
     ['Ansiedad; desesperación ansiosa.', 'Gran inquietud; presión de actividad sin sentido.', 'Fuga de ideas; distraído; pasión por escribir sin orden.']),
    ('II', 'Depresión excitada o agitada', ('D', 'M', 'D'),
     ['Ansioso, abatido, lloroso, irritable.', 'Van de un lado a otro, se retuercen las manos; lamentos monótonos.', 'Inhibición; delirios frecuentes; pobreza del pensamiento.']),
    ('III', 'Manía con pobreza de pensamiento', ('M', 'M', 'D'),
     ['Alegre, desinhibido; algo irritable.', 'Muecas, bailes, objetos lanzados; arrebatos breves e impulsivos.', 'Perciben lenta e inexactamente; conversación monótona.']),
    ('IV', 'Estupor maníaco', ('M', 'D', 'D'),
     ['Alegre; sonríe sin causa aparente.', 'Inaccesible y quieto en la cama; a veces catalepsia; arrebatos súbitos.', 'Inhibición; delirios aislados; bien orientados.']),
    ('V', 'Depresión con fuga de ideas', ('D', 'D', 'M'),
     ['Abatido, desesperanzado, ansioso.', 'Casi mudos y rígidos, aunque atentos al entorno.', 'Fuga de ideas visible sobre todo por escrito; ideas de culpa.']),
    ('VI', 'Manía inhibida', ('M', 'D', 'M'),
     ['Exultante, a veces irritable; bromista.', 'Llamativamente quietos, con gran tensión interna; violencia súbita.', 'Charla con fuga de ideas y asociaciones por asonancia.']),
]


def kraepmixed(n, part):
    it = new_page('Las seis formas mixtas de Kraepelin', 'PARTE %s  ·  MIXTICIDAD · GENEALOGÍA' % part,
                  tag_ok('E · L13 (2007), tabla 2–13 (págs. 75–76), de Kraepelin (1921) | I · lectura por dominios | relación con pp. %d, %d y %d'
                         % (pg_old(32), pg_old(31), pg_old(15))), n)
    subtitle(it, 'Kraepelin separó ánimo, actividad y pensamiento: cuando no van en el mismo polo, el estado es mixto, y así describió seis formas.')
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 1141, t1, 'Polo de cada dominio en cada forma (tabla 2–13)', accent=PURPLE)
    _legend(it, 860, t0 + 27, [('Polo maníaco', MAN), ('Polo depresivo', DEP)])
    x0, lw = 66, 104
    cw = (1125 - x0 - lw) / 6.0
    yh = t0 + 44
    for k, (num, nm, pol, desc) in enumerate(KFORMS):
        a0 = x0 + lw + k * cw
        it.append(text(a0 + 6, yh + 12, num, 'Roboto-Bold', 15, PURPLE))
        para(it, a0 + 6, yh + 30, nm, cw - 14, size=10.6, color=NAVY, lead=13.2, font='Roboto-Bold')
    y = yh + 62
    for ri, dom in enumerate(['Ánimo', 'Actividad', 'Pensamiento']):
        rh = 92.0
        it.append(text(x0, y + 22, dom, 'Roboto-Bold', 11.4, NAVY))
        for k, (num, nm, pol, desc) in enumerate(KFORMS):
            a0 = x0 + lw + k * cw
            col = MAN if pol[ri] == 'M' else DEP
            fill = MANL if pol[ri] == 'M' else DEPL
            it.append(rect_top(a0 + 3, y + 3, a0 + cw - 3, y + rh - 3, 6, fill=fill))
            it.append(rect_top(a0 + 3, y + 3, a0 + cw - 3, y + 22, 6, fill=col))
            lab = 'maníaco' if pol[ri] == 'M' else 'depresivo'
            it.append(text(a0 + cw / 2 - sw(lab, 'Roboto-Bold', 9.8) / 2, y + 16.5, lab, 'Roboto-Bold', 9.8, WHITE))
            para(it, a0 + 9, y + 38, desc[ri], cw - 20, size=9.4, color=INK, lead=12.0)
        y += rh
    if y > t1 - 20:
        L.WARN.append('kraepmixed: rejilla hasta %.0f' % y)
    para(it, x0, t1 - 12, 'Descripciones abreviadas de la tabla 2–13; el texto completo cita a Kraepelin (1921). La fila superior de cada celda resume el polo según la propia tabla.', 1050, size=9.2)
    card_row(it, [
        dict(title='La lógica del esquema', pill='I', body=[
            'Tres dominios con dos polos dan ocho combinaciones: las dos concordantes son la manía y la depresión, y las seis restantes son las formas mixtas de la tabla. '
            'Cuatro tienen el ánimo en un polo y la actividad en el otro; las formas III y V solo discrepan en el pensamiento.']),
        dict(title='Antecedentes que cita el libro', pill='E · L13', body=[
            'En 1679 Brouchier describió la alternancia y la combinación de manía y melancolía en una paciente (pág. 72). Heinroth (1818) detalló estados mixtos de '
            'exaltación y depresión (pág. 73). Kraepelin los presentó como formas compuestas de los mismos síntomas que la manía y la melancolía (pág. 73).']),
        dict(title='Relación con el atlas', pill='I', body=[
            'Los mismos tres dominios reaparecen en el modelo ACE (P05, 2013; p. %d), que lee lo mixto como dominios fuera de sincronía (p. %d). La genealogía hasta el '
            'índice cuantitativo está en la p. %d.' % (pg_old(15), pg_old(31), pg_old(32))])],
        572, X3, where='kraepmixed', bsize=10.4, lead=14.6)
    return it


# ================================================================== cap. 4 · frecuencia y síntomas de los estados mixtos
MIXR = [('Winokur 1969', 61, 16), ('Kotin y Goodwin 1972', 20, 65), ('Himmelhoch 1976', 84, 31), ('Akiskal y Puzantian 1979', 60, 25),
        ('Nunn 1979', 112, 36), ('Prien 1988', 103, 67), ('Secunda 1988', 18, 44), ('Post 1989', 48, 46), ("Dell'Osso 1991", 108, 45),
        ('McElroy 1995', 71, 40), ('Perugi 1997*', 261, 50), ('Akiskal 1998', 104, 37), ('Cassidy 1998', 237, 14), ('Dilsaver 1999', 105, 54),
        ('Cassidy 2001', 327, 13), ('Sato 2002', 576, 10), ('Gonzalez-Pinto 2003', 103, 24), ('Krüger 2003', 99, 39)]
MIXS = [('Ánimo', [('Deprimido', 100), ('Eufórico', 100), ('Irritable', 100), ('Lábil', 100), ('Hostil', 79)]),
        ('Cognición y percepción', [('Distraibilidad', 100), ('Grandiosidad', 57), ('Fuga de ideas', 43), ('Delirios depresivos', 36),
                                    ('Delirios no depresivos', 21), ('Alucinaciones auditivas', 14), ('Alucinaciones visuales', 7), ('Desorientación', 7)]),
        ('Actividad y conducta', [('Más actividad psicomotora', 100), ('Insomnio', 93), ('Habla apremiante', 93), ('Menos interés sexual', 63),
                                  ('Amenazas o intentos de suicidio', 43), ('Más consumo de alcohol', 43), ('Crisis de ansiedad', 43), ('Extravagancia', 14)])]


def mixedrates(n, part):
    it = new_page('Estados mixtos: frecuencia y síntomas, 1969–2003', 'PARTE %s  ·  MIXTICIDAD · FRECUENCIA' % part,
                  tag_ok('E · L13 (2007), tabla 2–14 (pág. 79; 18 estudios, 1969–2003) y tabla 2–15 (pág. 80; Winokur 1969) | I · umbrales distintos | relación con pp. %d y %d'
                         % (pg_new('kraepmixed'), pg_new('mixprev'))), n)
    subtitle(it, 'Algo más de una manía de cada cuatro es mixta en los estudios anteriores al DSM-5, pero la cifra va del 10 al 67 % según la definición.')
    t0, t1 = 128.0, 512.0
    panel(it, 50, t0, 560, t1, 'Manías mixtas por estudio (%) · tabla 2–14', accent=PURPLE)
    rows = [('%s · %d' % (nm, nn), v, PURPLE if '*' not in nm else GRAY, ('≥ 50 %' if '*' in nm else None)) for nm, nn, v in MIXR]
    rows = [r[:3] + ((r[3],) if r[3] else ()) for r in rows]
    _hb(it, 68, t0 + 48, rows, 100, 474, 196, pitch=15.2, h=7.6, lsize=9.2, vsize=8.8)
    it.append(text(68, t1 - 40, 'Media ponderada: 28 % (2.497 pacientes); 26 % sin Perugi.', 'Roboto-Bold', 10.4, NAVY))
    para(it, 68, t1 - 22, '* Perugi usó criterios europeos ampliados y umbrales más allá del DSM-IV; el libro asume el mínimo del 50 %.', 474, size=9.2)
    panel(it, 571, t0, 1141, t1, 'Síntomas de 14 episodios mixtos (%) · tabla 2–15', accent=RED)
    y = t0 + 50
    col_x = [589, 866]
    groups = [MIXS[0], MIXS[2], MIXS[1]]
    yy = [y, y]
    for gi, (g, items) in enumerate(groups):
        c = 0 if gi < 2 else 1
        x = col_x[c]
        it.append(text(x, yy[c], g, 'Roboto-Bold', 10.0, NAVY))
        yy[c] += 15
        for lab, v in items:
            it.append(text(x + 6, yy[c] + 3, lab, 'Roboto-Regular', 9.4, INK))
            xb = x + 152
            ln = 82 * v / 100.0
            it.append(rect_top(xb, yy[c] - 5, xb + ln, yy[c] + 3, 1.5, fill=RED if g == 'Ánimo' else (OCHRE if g.startswith('Act') else PURPLE)))
            it.append(text(xb + ln + 4, yy[c] + 3, '%d' % v, 'Roboto-Medium', 8.8, INK))
            yy[c] += 15.6
        yy[c] += 10
    if max(yy) > t1 - 30:
        L.WARN.append('mixedrates: síntomas hasta %.0f' % max(yy))
    para(it, 589, t1 - 22, 'Winokur y colaboradores (1969): 14 episodios de 10 pacientes, con criterios estrictos (pág. 80).', 534, size=9.2)
    card_row(it, [
        dict(title='Curso en la serie de Winokur', pill='E · L13', body=[
            'El 79 % de los estados mixtos se instauró de forma gradual, el 71 % siguió a una depresión clínica y el 64 % tuvo variación diurna. Tardaron de media 24 días '
            'en llegar a la eutimia y el 57 % terminó en depresión. Nueve de los diez pacientes eran mujeres (pág. 80).']),
        dict(title='Sexo, estación y consumo', pill='E · L13', body=[
            'Las mujeres fueron el 60 % en la serie de Nunn (1979) y el 55 % en la de Himmelhoch (1976). En 908 pacientes seguidos 7 años, la hipomanía mixta fue más '
            'frecuente que la eufórica, y más en mujeres (p < 0,001; Suppes 2005). El exceso de abuso de sustancias no se confirmó en los estudios mayores (pág. 80).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Cada estudio usó un umbral distinto, desde los criterios estrictos del DSM-IV hasta definiciones europeas ampliadas, y por eso las cifras no se promedian sin '
            'pérdida. Todas son anteriores al especificador de rasgos mixtos del DSM-5, cuyas prevalencias están en la p. %d.' % pg_new('mixprev')])],
        528, X3, where='mixedrates', bsize=10.4, lead=14.6)
    return it


# ================================================================== cap. 5 · diferencias clínicas (utilidad común)
def _diverge(it, x0, x1, top, rows, lhead, rhead, lcol, rcol, nmax, pitch=21.0):
    """rows: (rasgo, lado 'L'|'R', n estudios, nota). Barras hacia la izquierda o la derecha de un eje central."""
    lab_w = 300
    cx = x0 + lab_w + (x1 - x0 - lab_w) / 2.0
    half = (x1 - x0 - lab_w) / 2.0 - 70
    it.append(text(cx - 12 - sw(lhead, 'Roboto-Bold', 10.2), top, lhead, 'Roboto-Bold', 10.2, lcol))
    it.append(text(cx + 12, top, rhead, 'Roboto-Bold', 10.2, rcol))
    y = top + 22
    it.append(line_top(cx, top + 8, cx, top + 12 + pitch * len(rows), LINE, 1.0))
    for lab, side, k, nt in rows:
        it.append(text(x0, y + 3, lab, 'Roboto-Regular', 9.8, INK))
        ln = half * k / nmax
        if side == 'L':
            it.append(rect_top(cx - ln, y - 6, cx - 1, y + 3, 2, fill=lcol))
            it.append(text(cx - ln - 5 - sw(str(k), 'Roboto-Medium', 9.2), y + 2, str(k), 'Roboto-Medium', 9.2, INK))
        else:
            it.append(rect_top(cx + 1, y - 6, cx + ln, y + 3, 2, fill=rcol))
            it.append(text(cx + ln + 5, y + 2, str(k), 'Roboto-Medium', 9.2, INK))
        if nt:
            tx = cx + 14 if side == 'L' else cx - 14 - sw(nt, 'Roboto-Regular', 8.8)
            it.append(text(tx, y + 2, nt, 'Roboto-Regular', 8.8, GRAY))
        y += pitch
    return y


BPUP = [  # rasgo, lado (L = más en bipolar), estudios, discrepancias
    ('Rasgos psicóticos', 'L', 6, ''), ('Enlentecimiento psicomotor', 'L', 6, '2 en contra'), ('Estados mixtos depresivos', 'L', 6, ''),
    ('Abuso de sustancias comórbido', 'L', 3, ''), ('Sueño REM fragmentado', 'L', 3, ''), ('Labilidad del ánimo en el episodio', 'L', 2, ''),
    ('Variabilidad de síntomas entre episodios', 'L', 2, ''), ('Episodios posparto', 'L', 2, ''), ('Tensión o miedo', 'L', 1, ''),
    ('Insomnio tardío', 'L', 1, ''), ('Hipersomnia', 'L', 1, ''),
    ('Rasgos atípicos (bipolar II)', 'L', 9, '4 sin diferencia'), ('Irritabilidad (bipolar II)', 'L', 5, ''),
    ('Ansiedad', 'R', 6, ''), ('Agitación psicomotora', 'R', 4, ''), ('Quejas somáticas', 'R', 3, ''), ('Insomnio inicial', 'R', 2, ''),
    ('Pérdida de apetito', 'R', 1, ''), ('Pérdida de peso', 'R', 1, ''), ('Sensibilidad al dolor', 'R', 1, ''),
]


def bpup(n, part):
    it = new_page('Depresión bipolar frente a unipolar: qué las distingue', 'PARTE %s  ·  DIFERENCIAL · POLARIDAD' % part,
                  tag_ok('E · L13 (2007), tabla 1–3 (págs. 16–17; estudios de 1959 a 2006) | I · diferencias de grupo, no signos individuales | relación con pp. %d y %d'
                         % (pg_old(45), pg_new('bp1bp2'))), n)
    subtitle(it, 'La depresión bipolar I tiene más labilidad, psicosis, enlentecimiento y consumo; la unipolar, más ansiedad, agitación, insomnio y quejas físicas.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 1141, t1, 'Rasgo más frecuente en cada grupo · número de estudios que lo apoyan (tabla 1–3)', accent=DEP)
    _diverge(it, 68, 1123, t0 + 52, BPUP, 'Más en la depresión bipolar', 'Más en la depresión unipolar', MAN, DEP, 9, pitch=17.6)
    para(it, 68, t1 - 26, 'Las dos filas marcadas «bipolar II» comparan solo el bipolar II con la depresión unipolar. Las notas grises cuentan los estudios con el resultado contrario '
         'o sin diferencias. El recuento es del atlas a partir de las referencias de la tabla.', 1040, size=9.2, lead=12.0)
    card_row(it, [
        dict(title='El retrato más replicado', pill='E · L13', body=[
            'Según los autores, los estudios más replicados dibujan un paciente bipolar I deprimido con más labilidad del ánimo, rasgos psicóticos, enlentecimiento y '
            'abuso de sustancias, y un paciente unipolar con más ansiedad, agitación, insomnio, quejas físicas, anorexia y pérdida de peso (pág. 17).']),
        dict(title='Lo atípico, entre ambos', pill='E · L13', body=[
            'En 602 pacientes ambulatorios con depresión mayor (58 % bipolar II), el 43 % tenía rasgos atípicos; la parálisis plúmbea y la hipersomnia se asociaron con '
            'antecedentes familiares de bipolaridad (Akiskal y Benazzi 2005). Los autores proponen la depresión atípica como puente entre la unipolar y el bipolar II (pág. 17).']),
        dict(title='Lectura y límites', pill='I', body=[
            'La mayoría de los estudios compara la depresión unipolar con el bipolar I, sin controlar la gravedad ni la edad de inicio, y los grupos unipolares son '
            'heterogéneos (pág. 17). Son diferencias de grupo: ningún rasgo aislado decide la polaridad de un paciente.'])],
        616, X3, where='bpup', bsize=10.2, lead=14.0)
    return it


BP12 = [  # rasgo, lado (L = más en bipolar II), estudios, discrepancias
    ('Abuso de alcohol (mujeres)', 'L', 3, ''), ('Ansiedad', 'L', 3, ''), ('Tiempo en depresión (mayor y menor)', 'L', 3, ''),
    ('Número de episodios', 'L', 3, ''), ('Ciclación rápida', 'L', 3, '2 sin diferencia'), ('Suicidio o intento', 'L', 4, '2 sin diferencia'),
    ('Proporción de mujeres', 'L', 2, ''), ('Disforia premenstrual', 'L', 1, ''), ('Intervalos entre episodios más cortos', 'L', 1, ''),
    ('Agitación e irritabilidad', 'R', 3, ''), ('Gravedad de los episodios depresivos', 'R', 3, ''), ('Rasgos psicóticos', 'R', 2, ''),
    ('Hospitalizaciones', 'R', 1, ''), ('Duración del episodio depresivo', 'R', 1, ''), ('Proporción en tratamiento', 'R', 1, ''),
]


def bp1bp2(n, part):
    it = new_page('Bipolar I frente a bipolar II: diferencias clínicas', 'PARTE %s  ·  DIFERENCIAL · SUBTIPOS' % part,
                  tag_ok('E · L13 (2007), tabla 1–4 (pág. 19; estudios de 1976 a 2005) y págs. 17–19 | I · diferencias de grupo | relación con pp. %d y %d'
                         % (pg_new('bpup'), pg_old(60))), n)
    subtitle(it, 'El bipolar II tiene depresiones más frecuentes, crónicas y ansiosas; el bipolar I, depresiones más graves y largas, con psicosis e ingresos.')
    t0, t1 = 128.0, 536.0
    panel(it, 50, t0, 1141, t1, 'Rasgo más frecuente en cada subtipo · número de estudios que lo apoyan (tabla 1–4)', accent=PURPLE)
    _diverge(it, 68, 1123, t0 + 52, BP12, 'Más en el bipolar II', 'Más en el bipolar I', PURPLE, MAN, 4, pitch=19.4)
    para(it, 68, t1 - 14, 'Las notas grises cuentan los estudios sin diferencias. Sin consenso, según el libro: edad de inicio, agitación, irritabilidad y ciclación rápida (pág. 18).', 1040, size=9.2)
    card_row(it, [
        dict(title='Entre el bipolar I y la unipolar', pill='E · L13', body=[
            'El bipolar II se parece a la depresión unipolar en la proporción de mujeres y en el tiempo pasado en depresión, y al bipolar I en el número de episodios y en '
            'el abuso de sustancias (pág. 18). Endicott (1985; 122 bipolares I, 66 bipolares II y 104 unipolares recurrentes) halló edades de inicio parecidas en los dos '
            'grupos bipolares y más tempranas que en la unipolar (pág. 18).']),
        dict(title='Herencia del subtipo', pill='E · L13', body=[
            'Los subtipos tienden a «criar en pureza»: los pacientes con bipolar I tienen familiares con bipolar I y los de bipolar II, familiares con bipolar II (Coryell '
            '1984; Endicott 1985). El riesgo mórbido de bipolar II fue del 6,1 % en los familiares de pacientes con bipolar II y del 1,8 % en los de bipolar I (Heun y Maier '
            '1993) (págs. 17–18).']),
        dict(title='El umbral de la hipomanía', pill='E · L13', body=[
            'El DSM-IV exige cuatro días, pero estudios transversales de Estados Unidos e Italia sugieren que dos días validan igual, y en la población la mayoría de las '
            'hipomanías dura de 1 a 3 días (Wicki y Angst 1991). En el estudio colaborativo del NIMH no hubo diferencias de curso con umbrales de 2 o de 7 días '
            '(Judd 2003) (págs. 18–19).'])],
        552, X3, where='bp1bp2', bsize=10.2, lead=14.0)
    return it


# ================================================================== cap. 2 · prevalencia transnacional del bipolar I
SITES = [  # sitio, prevalencia vital, M/F, edad media de inicio, (con TB, sin TB, OR)
    ('ECA, Estados Unidos, 1980', 0.9, '0,7', '18,1', (23.9, 2.9, '9,6')),
    ('NCS, Estados Unidos, 1990*', 1.7, '0,9', '24,0', (40.5, 4.2, '15,8')),
    ('Edmonton, Canadá', 0.6, '1,4', '17,1', (44.5, 3.6, '25,7')),
    ('Puerto Rico', 0.6, '1,6', '27,2', (24.5, 5.8, '5,6')),
    ('Múnich, Alemania**', 0.5, '–', '29,0', None),
    ('Taiwán', 0.3, '1,0', '22,5', (11.8, 0.7, '18,1')),
    ('Corea', 0.4, '3,0', '23,0', (15.1, 3.1, '5,5')),
    ('Christchurch, Nueva Zelanda', 1.5, '1,4', '18,2', (32.7, 4.0, '13,1')),
]


def epicross(n, part):
    it = new_page('Bipolar I en la población: siete países, 1980–2005', 'PARTE %s  ·  ESPECTRO · EPIDEMIOLOGÍA' % part,
                  tag_ok('E · L13 (2007), tablas 5–3 (pág. 166), 5–7 y 5–8 (pág. 170): encuestas con entrevistadores legos, 1980–2005 | I · métodos no idénticos | relación con p. %d'
                         % pg_old(10)), n)
    subtitle(it, 'La prevalencia vital del bipolar I va del 0,3 % en Taiwán al 1,7 % en Estados Unidos, y en todos los sitios multiplica el riesgo de intento de suicidio.')
    t0, t1 = 128.0, 478.0
    panel(it, 50, t0, 600, t1, 'Prevalencia vital por 100 (tabla 5–7)', accent=BLUE)
    it.append(text(426, t0 + 50, 'H/M', 'Roboto-Bold', 9.6, NAVY))
    it.append(text(476, t0 + 50, 'Inicio (años)', 'Roboto-Bold', 9.6, NAVY))
    y = t0 + 72
    for nm, pv, mf, age, _ in SITES:
        it.append(text(68, y + 3, nm, 'Roboto-Regular', 9.8, INK))
        ln = 140 * pv / 1.8
        it.append(rect_top(250, y - 6, 250 + ln, y + 4, 2, fill=BLUE))
        it.append(text(250 + ln + 5, y + 3, _fmt(pv), 'Roboto-Medium', 9.6, INK))
        it.append(text(432, y + 3, mf, 'Roboto-Regular', 9.6, INK))
        it.append(text(490, y + 3, age, 'Roboto-Regular', 9.6, INK))
        y += 26
    it.append(line_top(68, y - 12, 582, y - 12, LINE, 0.6))
    it.append(text(68, y + 3, 'NCS-R, Estados Unidos, 2005', 'Roboto-Medium', 9.8, INK))
    it.append(rect_top(250, y - 6, 250 + 140 * 1.0 / 1.8, y + 4, 2, fill=TEAL))
    it.append(text(250 + 140 / 1.8 + 5, y + 3, '1,0', 'Roboto-Medium', 9.6, INK))
    it.append(text(432, y + 3, '0,7', 'Roboto-Regular', 9.6, INK))
    it.append(text(490, y + 3, '21,4', 'Roboto-Regular', 9.6, INK))
    para(it, 68, t1 - 36, 'Edades de 18 a 64 años; * 18 a 54; ** 26 a 64, con un solo caso de bipolar. H/M: razón entre hombres y mujeres. NCS-R: tabla 5–3, con razón calculada por el atlas '
         'a partir de 0,8 y 1,1. Cifras estandarizadas a la población del ECA.', 514, size=9.0, lead=11.8)
    panel(it, 611, t0, 1141, t1, 'Intentos de suicidio de por vida (%) · tabla 5–8', accent=RED)
    _legend(it, 629, t0 + 50, [('Con bipolar I', RED), ('Sin bipolar I', GRAY)])
    it.append(text(1082, t0 + 50, 'OR', 'Roboto-Bold', 9.6, NAVY))
    y = t0 + 78
    for nm, pv, mf, age, sui in SITES:
        if not sui:
            continue
        a, b, orr = sui
        it.append(text(629, y + 3, nm.split(',')[0].replace('*', ''), 'Roboto-Regular', 9.6, INK))
        xb, span = 760, 270
        it.append(rect_top(xb, y - 7, xb + span * a / 50.0, y + 1, 1.5, fill=RED))
        it.append(text(xb + span * a / 50.0 + 4, y, _fmt(a), 'Roboto-Medium', 8.8, INK))
        it.append(rect_top(xb, y + 2, xb + span * b / 50.0, y + 9, 1.5, fill=GRAY))
        it.append(text(xb + span * b / 50.0 + 4, y + 9, _fmt(b), 'Roboto-Medium', 8.8, INK))
        it.append(text(1082, y + 4, orr, 'Roboto-Bold', 9.8, RED))
        y += 34
    para(it, 629, t1 - 36, 'OR ajustada por edad y sexo en cada sitio, entre 5,5 y 25,7. En Puerto Rico, Taiwán y Corea, las celdas con bipolar tienen 5 casos o menos.', 494, size=9.0, lead=11.8)
    card_row(it, [
        dict(title='NCS frente a NCS-R', pill='E · L13', body=[
            'La NCS (publicada en 1994; 8.098 personas, DSM-III-R, respuesta del 84 %) dio una prevalencia vital del 1,7 % y la NCS-R (2005; 9.282 personas, DSM-IV, '
            'respuesta del 71 %) del 1,0 %. La edad media de inicio fue de 23,3 y 21,4 años, con medianas de 21 y 19 (tabla 5–3, pág. 166).']),
        dict(title='Inicio, sexo y bipolar II', pill='E · L13', body=[
            'El bipolar I empieza de media unos seis años antes que la depresión mayor. La razón entre sexos es casi igual en Estados Unidos y Taiwán y llega a 3,0 en '
            'Corea. El bipolar II osciló entre el 0,1 y el 0,9 %, cifras que los autores consideran infraestimadas por la dificultad de reconocer hipomanías leves (pág. 167).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Son entrevistas estructuradas aplicadas por legos (DIS o CIDI) con criterios del DSM-III al DSM-IV y rangos de edad distintos; las cifras no se comparan sin '
            'ajuste entre sitios. La NCS-R con el espectro subumbral, del 2,4 %% (P155, 2007), está en la p. %d.' % pg_old(10)])],
        494, X3, where='epicross', bsize=10.2, lead=14.2)
    return it


# ================================================================== cap. 10 · gemelos y adopción
TW = [  # grupo, estudios, pares, MZ, DZ, h
    ('Enfermedad maníaco-depresiva', '6 estudios, 1928–1967', 314, 77, 23, '0,71'),
    ('Trastorno bipolar', 'Bertelsen 1977; Torgersen 1986', 81, 79, 17, '0,74'),
    ('Bipolar I', 'Bertelsen 1977; Cardno 1999', 98, 59, 10, '0,80'),
    ('Bipolar II', 'Bertelsen 1977', 22, 78, 31, '0,68'),
    ('Depresión mayor', '8 estudios, 1977–2000', 10219, 34, 26, '0,34'),
]
AD = [  # estudio, muestra, biológicos de adoptados enfermos, biológicos de controles, adoptivos
    ('Mendlewicz y Rainer 1977 · bipolar I', '299 padres', 31.6, 2.3, 12.2),
    ('Cadoret 1985 · maníaco-depresiva', '443 adoptados', 22.2, 10.1, None),
    ('Wender 1986 · maníaco-depresiva', '1.080 familiares', 5.2, 2.3, 2.8),
    ('von Knorring 1983 · unipolar', 'padres', 5.1, 5.4, 2.7),
]


def twins(n, part):
    it = new_page('Gemelos y adopción: de dónde sale la heredabilidad', 'PARTE %s  ·  GENÉTICA · CLÁSICA' % part,
                  tag_ok('E · L13 (2007), tablas 13–3 (págs. 420–421; 1928–2000) y 13–4 (pág. 422; 1977–1986) | I · la heredabilidad depende de la prevalencia supuesta | relación con pp. %d y %d'
                         % (pg_old(105), pg_old(106))), n)
    subtitle(it, 'Los gemelos idénticos concuerdan en el bipolar en torno al 60–80 % y los fraternos en un 10–30 %; tres de los cuatro estudios de adopción apoyan la vía genética.')
    t0, t1 = 128.0, 478.0
    panel(it, 50, t0, 640, t1, 'Concordancia en gemelos (%) y heredabilidad · tabla 13–3', accent=BLUE)
    _legend(it, 68, t0 + 50, [('Monocigóticos (MZ)', NAVY), ('Dicigóticos (DZ)', (0.62, 0.70, 0.80))])
    it.append(text(574, t0 + 50, 'h²', 'Roboto-Bold', 10, NAVY))
    y = t0 + 80
    for nm, st, pairs, mz, dz, h in TW:
        it.append(text(68, y, nm, 'Roboto-Medium', 10.2, INK))
        it.append(text(68, y + 13, '%s · %s pares' % (st, '{:,}'.format(pairs).replace(',', '.')), 'Roboto-Regular', 8.8, GRAY))
        xb, span = 300, 230
        it.append(rect_top(xb, y - 9, xb + span * mz / 100.0, y + 1, 2, fill=NAVY))
        it.append(text(xb + span * mz / 100.0 + 4, y, '%d' % mz, 'Roboto-Medium', 9.2, INK))
        it.append(rect_top(xb, y + 4, xb + span * dz / 100.0, y + 14, 2, fill=(0.62, 0.70, 0.80)))
        it.append(text(xb + span * dz / 100.0 + 4, y + 13, '%d' % dz, 'Roboto-Medium', 9.2, INK))
        it.append(text(574, y + 6, h, 'Roboto-Bold', 10.4, BLUE))
        y += 50
    para(it, 68, t1 - 34, 'Medias ponderadas de la tabla. Desde 1960 solo entran estudios con entrevista directa a la mayoría de los sujetos. Si el estudio no da la '
         'heredabilidad, el libro calcula la de Holzinger: (MZ − DZ) / (100 − DZ).', 554, size=9.0, lead=11.8)
    panel(it, 651, t0, 1141, t1, 'Adopción: tasa de enfermedad (%) · tabla 13–4', accent=GREEN)
    _legend(it, 669, t0 + 50, [('Biológicos del adoptado enfermo', GREEN), ('Biológicos de control', GRAY), ('Adoptivos', OCHRE)], size=8.8)
    y = t0 + 82
    for nm, smp, a, b, c in AD:
        it.append(text(669, y, nm, 'Roboto-Medium', 9.8, INK))
        it.append(text(669, y + 12, smp, 'Roboto-Regular', 8.8, GRAY))
        xb, span = 860, 230
        for j, (v, col) in enumerate(((a, GREEN), (b, GRAY), (c, OCHRE))):
            yy = y - 8 + j * 10
            if v is None:
                it.append(text(xb, yy + 8, '–', 'Roboto-Regular', 8.8, LINE))
                continue
            it.append(rect_top(xb, yy, xb + span * v / 35.0, yy + 8, 1.5, fill=col))
            it.append(text(xb + span * v / 35.0 + 4, yy + 8, _fmt(v), 'Roboto-Medium', 8.6, INK))
        y += 56
    para(it, 669, t1 - 34, 'Los estudios de Wender y von Knorring usaron registros nacionales sin entrevista directa y categorías como «reacción neurótica depresiva» (pág. 422).',
         454, size=9.0, lead=11.8)
    card_row(it, [
        dict(title='El estudio danés de Bertelsen (1977)', pill='E · L13', body=[
            'Se basó en el registro psiquiátrico central danés; la cigosidad se determinó por serología en la mitad de los pares. Con concordancia por probando (cogemelo con '
            'depresión mayor o bipolar), dio MZ/DZ de 80/13 en el bipolar I y 78/31 en el II; en 7 de 32 pares MZ concordantes, uno tenía bipolar y el otro depresión mayor (pág. 420).']),
        dict(title='Padres biológicos y adoptivos', pill='E · L13', body=[
            'En Mendlewicz y Rainer (1977), con entrevistadores ciegos, el 31 % de los padres biológicos de adoptados bipolares tenía trastorno afectivo, frente al 12 % de '
            'los adoptivos, el 2 % de los padres biológicos de controles y el 10 % de los padres de niños con polio; en los padres de bipolares no adoptados, el 26 % (pág. 421).']),
        dict(title='Lectura y límites', pill='I', body=[
            'El texto da para «tres estudios» de trastorno bipolar MZ 63 %%, DZ 13 %% y h² 0,78, cifras que no coinciden con las medias de la tabla (79, 17 y 0,74) (pág. 420). '
            'La heredabilidad cambia con la prevalencia supuesta: en la depresión, del 48 al 75 %% (McGuffin 1996; pág. 421). La cifra familiar actual, del 58 %% (P104), '
            'está en la p. %d.' % pg_old(105)])],
        494, X3, where='twins', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 13 · adherencia
NONAD = [('Angst 1970 · 6 m', 18), ('Van Putten 1975', 25), ('Bech 1976', 24), ('Jamison 1979', 47), ('Cochran 1982', 52), ('Connelly 1982', 25),
         ('Kucera-Bozarth 1982', 52), ('Vestergaard 1983 · 6 m', 23), ('Danion 1987', 53), ('Cochran y Gitlin 1988', 46), ('Maarbjerg 1988 · 6 m', 23),
         ('Lenzi 1989', 51), ('Aagaard 1990 · 2 a', 42), ('Mukherjee 1993', 30), ('Keck 1997', 41), ('Weiss 1998 · de por vida', 79),
         ('Bonin 1999', 37), ('Schumann 1999 · 6 a', 55), ('Colom 2000 · 2 a', 39), ('Pope y Scott 2003', 46), ('Kleindienst 2004', 14),
         ('Gonzalez-Pinto 2006', 22)]
REASONS = [  # pacientes (n = 47), clínicos (n = 50)
    ('Le molesta que la medicación controle su ánimo', 'Se encuentra bien; no ve la necesidad'),
    ('Se siente deprimido', 'Echa de menos las fases altas'),
    ('Le molesta la idea de una enfermedad crónica', 'Le molesta la idea de una enfermedad crónica'),
    ('Se siente menos atractivo para su pareja', 'Se siente menos creativo'),
    ('Se encuentra bien; no ve la necesidad', 'Se siente menos productivo'),
    ('Le resulta engorroso tomarla', 'Le molesta que la medicación controle su ánimo'),
    ('Echa de menos las fases altas', 'Le resulta engorroso tomarla'),
]


def adherence(n, part):
    it = new_page('Adherencia: cuánto se abandona el litio y por qué', 'PARTE %s  ·  FARMACOLOGÍA · ADHERENCIA' % part,
                  tag_ok('E · L13 (2007), tabla 21–2 (pág. 856; 1970–2006) y tabla 21–4 (pág. 860; Jamison 1979) | I · definiciones y periodos distintos | relación con pp. %d y %d'
                         % (pg_old(144), pg_old(140))), n)
    subtitle(it, 'Entre un cuarto y la mitad de los pacientes deja el litio; ellos lo atribuyen a que la medicación controle su ánimo, y los clínicos, a que se sienten bien.')
    t0, t1 = 128.0, 512.0
    panel(it, 50, t0, 520, t1, 'Falta de adherencia al litio (%) · tabla 21–2', accent=OCHRE)
    rows = [(nm, v, OCHRE if v < 50 else RED) for nm, v in NONAD]
    rows[1] = ('Van Putten 1975 · 20–30', 25, OCHRE, '20–30 %')
    _hb(it, 68, t0 + 48, rows, 100, 434, 160, pitch=13.9, h=7.5, lsize=9.0, vsize=8.6)
    it.append(line_top(68 + 160 + (434 - 160 - 58) * 0.42, t0 + 38, 68 + 160 + (434 - 160 - 58) * 0.42, t0 + 48 + 13.9 * len(rows) - 6, NAVY, 1.0))
    para(it, 68, t1 - 22, 'Línea azul: mediana del 42 % en 25 estudios de 1976 a 2003 (Perlick 2004; pág. 855). m, a: meses o años de seguimiento.', 434, size=8.8, lead=11.2)
    panel(it, 531, t0, 1141, t1, 'Motivos por orden de importancia (UCLA, Jamison 1979) · tabla 21–4', accent=PURPLE)
    it.append(text(549, t0 + 52, 'Pacientes (n = 47)', 'Roboto-Bold', 10.2, NAVY))
    it.append(text(851, t0 + 52, 'Clínicos (n = 50)', 'Roboto-Bold', 10.2, NAVY))
    y = t0 + 76
    for k, (a, b) in enumerate(REASONS):
        it.append(text(549, y, '%d' % (k + 1), 'Roboto-Bold', 11, PURPLE))
        para(it, 566, y, a, 270, size=9.8, color=INK, lead=12.2)
        it.append(text(851, y, '%d' % (k + 1), 'Roboto-Bold', 11, PURPLE))
        para(it, 868, y, b, 258, size=9.8, color=INK, lead=12.2)
        y += 34
    para(it, 549, y + 6, 'Siete primeros de diez motivos. En la tabla completa, los clínicos ponen en noveno lugar «se siente deprimido», que los pacientes situaron en el '
         'segundo. Pope y Scott (2003; 72 pacientes y 41 psiquiatras) concluyeron que los motivos «apenas habían cambiado» desde 1979 (pág. 860).', 574, size=9.4, lead=12.4)
    card_row(it, [
        dict(title='Por fármaco y por combinación', pill='E · L13', body=[
            'En 140 pacientes maníacos seguidos un año, se adhirió el 49 % y el 31 % abandonó del todo; la adherencia fue del 59 % con litio, del 48 % con divalproato y del '
            '11 % con carbamazepina en monoterapia (Keck 1997). En un ensayo de 18 meses, abandonó el 90 % con monoterapia y el 69 % con combinación (Tohen 2004) (pág. 855).']),
        dict(title='Antipsicóticos', pill='E · L13', body=[
            'Con antipsicóticos, el 52 % fue plenamente adherente, el 21 % parcialmente y el 27 % no adherente (Sajatovic 2006). La adherencia fue mayor en quienes tomaban '
            'más fármacos distintos (Sajatovic 2006, 184 pacientes), aunque la asignación no era aleatoria (pág. 855).']),
        dict(title='Medir la adherencia', pill='I', body=[
            'Historia clínica, autoinforme, citas perdidas, niveles, recuento de comprimidos: todas las medidas tienen problemas de fiabilidad, y el juicio del médico concuerda '
            'mal con las demás (pág. 855). Las cifras de la tabla usan definiciones y periodos distintos y no se promedian; la mediana procede de una revisión.'])],
        528, X3, where='adherence', bsize=10.0, lead=13.8)
    return it


NEW53 = [maniamood, maniabehav, maniastages, bpdepsx, kraepmixed, mixedrates, bpup, bp1bp2, epicross, twins, adherence]
for _f in NEW53:
    _f.nofix = True

PLACE = [('1', 24, maniamood), ('1', 'maniamood', maniabehav), ('1', 'maniabehav', maniastages), ('1', 'maniastages', bpdepsx),
         ('4', 32, kraepmixed), ('4', 31, mixedrates),
         ('5', 45, bpup), ('5', 'bpup', bp1bp2),
         ('2', 10, epicross),
         ('10', 105, twins),
         ('13', 144, adherence)]
