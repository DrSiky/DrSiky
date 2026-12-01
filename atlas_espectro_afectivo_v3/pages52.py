"""Atlas v4.0 · lote 7: estadificación del trastorno bipolar según Fountoulakis (L14, 2015, cap. 15), dos láminas para el cap. 7.

Fuente: L14, tabla 15.2 (págs. 447–448), que alinea cinco modelos (Berk 2007; Kapczinski 2009; Post 2010 y 2012; Cosci y Fava
2013; Frank 2014) con los hallazgos clínicos, neurobiológicos, terapéuticos y de discapacidad; §15.2–15.4 (págs. 438–451).
La tabla se transcribe; lo que el libro no dice no se añade (p. ej., el estadio 3a de Berk no aparece en la tabla).

  stagemodels   · cinco modelos alineados por fase
  stagefindings · qué se observa en cada fase y qué datos de tratamiento sostienen el enfoque
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, card_row, subtitle, para, PALE  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, PURPLE  # noqa: F401
import layout31 as L

PG = None
POS = {}


def pg_old(p151):
    return PG(p151)


def pg_new(name):
    return POS[name]


PHASES = ['En riesgo', 'Pródromo', 'Primer episodio', 'Fase temprana', 'Fase media', 'Fase tardía']
PHCOL = [(0.55, 0.62, 0.70), (0.45, 0.55, 0.68), BLUE, TEAL, OCHRE, RED]
MODELS = [('Berk', '2007'), ('Kapczinski', '2009'), ('Cosci y Fava', '2013'), ('Post', '2010, 2012'), ('Frank', '2014')]
GRID = [
    ['0 · en riesgo, asintomático', 'Fase latente', '–', 'I–II', '0'],
    ['1a y 1b · pródromo', '–', '1', 'III', '1a, 1b'],
    ['2 · primer episodio', 'I', '2', 'IV', '2'],
    ['3b · recurrencia', 'I', 'Sobre todo 2, en parte 3', 'V', '3a, 3b'],
    ['3b · recurrencia', 'II', '3 y 4', 'VI', '3a, 3b'],
    ['4 · resistencia al tratamiento', 'III y IV', '3 y 4', 'VII–VIII', '4'],
]


def _cell(it, x0, t, x1, b, s, size=10.0, col=INK, font='Roboto-Medium'):
    lines = wrap(s, font, size, x1 - x0 - 12)
    h = len(lines) * (size + 3)
    y = t + (b - t - h) / 2 + size
    for ln in lines:
        it.append(text((x0 + x1) / 2 - sw(ln, font, size) / 2, y, ln, font, size, col))
        y += size + 3


def stagemodels(n, part):
    it = new_page('Estadificación: cinco modelos alineados por fase', 'PARTE %s  ·  RIESGO · ESTADIOS' % part,
                  tag_ok('H · cinco modelos de estadificación (2007–2014) | E · L14 (2015), tabla 15.2 (págs. 447–448) y §15.3 (págs. 446–451) | relación con pp. %d y %d'
                         % (pg_old(84), pg_old(82))), n)
    subtitle(it, 'Los cinco modelos coinciden en los extremos (riesgo y fase tardía) y difieren en el pródromo y en cuántos escalones tiene la recurrencia.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 1141, t1, 'Equivalencias entre modelos (L14, tabla 15.2)', accent=PURPLE)
    x0, lw = 66, 150
    cw = (1125 - x0 - lw) / 5.0
    yh = t0 + 50
    for k, (nm, yr) in enumerate(MODELS):
        cx = x0 + lw + k * cw + cw / 2
        it.append(text(cx - sw(nm, 'Roboto-Bold', 11.0) / 2, yh, nm, 'Roboto-Bold', 11.0, NAVY))
        it.append(text(cx - sw(yr, 'Roboto-Regular', 9.4) / 2, yh + 13, yr, 'Roboto-Regular', 9.4, GRAY))
    rh = 56.0
    y = yh + 26
    for i, ph in enumerate(PHASES):
        it.append(rect_top(x0, y + 3, x0 + lw - 10, y + rh - 3, 6, fill=PHCOL[i]))
        _cell(it, x0, y + 3, x0 + lw - 10, y + rh - 3, ph, size=11.0, col=WHITE, font='Roboto-Bold')
        for k, v in enumerate(GRID[i]):
            a0 = x0 + lw + k * cw
            fill = PALE if v != '–' else (0.985, 0.98, 0.97)
            it.append(rect_top(a0 + 4, y + 3, a0 + cw - 4, y + rh - 3, 6, fill=fill))
            _cell(it, a0 + 4, y + 3, a0 + cw - 4, y + rh - 3, v, size=10.4, col=INK if v != '–' else LINE)
        y += rh
    if y > t1 - 6:
        L.WARN.append('stagemodels: rejilla hasta %.0f' % y)
    para(it, x0, y + 16, 'Cada celda reproduce el estadio que la tabla 15.2 asigna a cada fase. La tabla atribuye el estadio 3b de Berk tanto a la fase temprana como a la media '
         'y no recoge un 3a; Kapczinski no tiene pródromo, y Cosci y Fava no tienen fase de riesgo.', 1060, size=9.4, color=GRAY, lead=12.2)
    card_row(it, [
        dict(title='Berk 2007 y Frank 2014', pill='H · L14', body=[
            'El estadio 0 reúne factores de riesgo familiares, obstétricos y traumáticos y endofenotipos. Frank separa un 1b de «riesgo ultraalto», con síntomas '
            'subumbrales moderados, déficit cognitivo y caída funcional (págs. 446 y 450).']),
        dict(title='Kapczinski 2009', pill='H · L14', body=[
            'Pasa de la fase latente al estadio I (remisión completa entre episodios); el II añade síntomas interepisódicos y comorbilidad; el III, deterioro '
            'cognitivo y funcional; el IV, incapacidad para vivir solo (pág. 449).']),
        dict(title='Post 2010 y 2012; Cosci y Fava 2013', pill='H · L14', body=[
            'Post cuenta ocho estadios, desde la vulnerabilidad y el intervalo libre hasta el estadio final con deterioro social, cognitivo y médico. Cosci y Fava '
            'empiezan en el pródromo o la ciclotimia y acaban en la refractariedad (págs. 449–450).']),
    ], t1 + 14, X3, where='stagemodels', bsize=10.6, lead=15.0)
    return it


FIND = [  # (clínica, neurobiología, tratamiento, discapacidad)
    ('Asintomático', 'Genes', 'Desconocido', 'Ausente'),
    ('Síntomas inespecíficos, ansiedad', 'Hiperintensidades de sustancia blanca', 'Desconocido', 'Ausente'),
    ('Manía aguda o depresión mayor', 'Pérdida de sustancia blanca; inflamación activada; neuroprotección intacta', 'Buena respuesta; psicoeducación', 'Ausente'),
    ('Episodios de ambos polos con poco o ningún residuo', 'Sustancia blanca y quizá gris; neuroprotección casi intacta', 'Buena respuesta; psicoeducación', 'Leve'),
    ('Residuo notable, psicosis, declive cognitivo', 'Sustancia blanca y gris; inflamación activa; neuroprotección en declive; posible daño del ADN', 'Respuesta variable; no se sabe qué psicoterapia conviene', 'Moderada'),
    ('Polaridad depresiva, rasgos mixtos y psicóticos, déficit cognitivo grave', 'Sustancia blanca y gris; inflamación activa; neuroprotección fallida; daño del ADN', 'Refractariedad; rehabilitación funcional', 'Grave'),
]


def stagefindings(n, part):
    it = new_page('Estadificación: qué cambia en cada fase y qué la sostiene', 'PARTE %s  ·  RIESGO · ESTADIOS' % part,
                  tag_ok('E · L14 (2015), tabla 15.2 (págs. 447–448) y §15.2.3 (págs. 445–446) | H · la secuencia neurobiológica es hipótesis | relación con pp. %d y %d'
                         % (pg_new('stagemodels'), pg_new('cogphase'))), n)
    subtitle(it, 'Pronto, episodios nítidos con buena respuesta y sin discapacidad; tarde, depresión predominante, refractariedad y discapacidad grave.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 1141, t1, 'Hallazgos por fase (L14, tabla 15.2)', accent=RED)
    x0, lw = 66, 130
    cws = [300, 330, 210, 100]
    heads = ['Clínica', 'Neurobiología (H)', 'Tratamiento', 'Discapacidad']
    yh = t0 + 50
    xs = [x0 + lw]
    for w in cws:
        xs.append(xs[-1] + w)
    for k, h in enumerate(heads):
        it.append(text(xs[k] + 6, yh, h, 'Roboto-Bold', 10.4, NAVY))
    rh = 44.0
    y = yh + 10
    for i, row in enumerate(FIND):
        if i % 2 == 0:
            it.append(rect_top(x0, y, xs[-1], y + rh, 0, fill=(0.985, 0.98, 0.965)))
        it.append(rect_top(x0, y + 4, x0 + lw - 10, y + rh - 4, 6, fill=PHCOL[i]))
        _cell(it, x0, y + 4, x0 + lw - 10, y + rh - 4, PHASES[i], size=10.2, col=WHITE, font='Roboto-Bold')
        for k, v in enumerate(row):
            lines = wrap(v, 'Roboto-Regular', 9.8, cws[k] - 14)
            yy = y + (rh - len(lines) * 12.6) / 2 + 9.8
            for ln in lines:
                col = INK if k < 3 else (RED if v in ('Moderada', 'Grave') else INK)
                it.append(text(xs[k] + 6, yy, ln, 'Roboto-Regular' if k < 3 else 'Roboto-Bold', 9.8, col))
                yy += 12.6
        y += rh
    if y > t1 - 4:
        L.WARN.append('stagefindings: tabla hasta %.0f' % y)
    ce = card_row(it, [
        dict(title='Datos de tratamiento', pill='E · L14', body=[
            'En EMBLEM (3.115 pacientes), el primer episodio logró más recuperación sintomática y funcional completa (Tohen 2010). En los datos agrupados de '
            'olanzapina, la respuesta en la manía fue del 52–69 % con uno a cinco episodios previos y del 29–59 % con más de cinco (Berk 2011) (págs. 445–446).']),
        dict(title='Intervención según el estadio', pill='E · L14', body=[
            'La psicoeducación de cuidadores alargó el tiempo hasta la recurrencia solo en estadios tempranos (Reinares 2010); el umbral rondaría los 10–12 '
            'episodios. La rehabilitación funcional encajaría mejor en los avanzados (Torrent 2013) (pág. 445).']),
        dict(title='Marcadores clínicos', pill='E · L14', body=[
            'El número de episodios previos sirve como aproximación fiable del estadio (STEP-BD; Magalhães 2012). En adolescentes de alto riesgo, la ansiedad '
            'clínica elevó el riesgo de trastorno del ánimo del 40 al 85 % (HR 2,6; Duffy 2010) (pág. 440).']),
    ], t1 + 14, X3, where='stagefindings', bsize=10.4, lead=14.6)
    note(it, 50, ce + 12, 1141, 'Lectura y límites',
         ['Según el autor, los datos apoyan una fase de riesgo, un pródromo inespecífico, una fase temprana y una tardía, pero la base es escasa, heterogénea, '
          'de muestras pequeñas y casi toda transversal; hay poca investigación sobre el tratamiento en fases tardías (pág. 451).'], where='stagefindings')
    return it


for _f in (stagemodels, stagefindings):
    _f.nofix = True

NEW52 = [stagemodels, stagefindings]
PLACE = [('7', 84, stagemodels), ('7', 'stagemodels', stagefindings)]
