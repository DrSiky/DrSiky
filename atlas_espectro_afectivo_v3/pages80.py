"""Atlas v4.0 · lote 58 · monográfico J Affect Disord 2005;84(2–3), «Bipolar depression: focus on phenomenology», editado
por Akiskal (178 págs., 24 artículos), leído en la copia de la carpeta de fuentes.

jaddx (cap. 5, tras isbddx): bipolaridad oculta en la depresión; cuánto, qué signos y la depresión mixta (P777–P786).
jadtrd (cap. 16, tras trbd69): depresión resistente y diátesis bipolar; eutimizantes, lamotrigina y ACID (P787–P790).

Claves: E = estudio o revisión fechada; I = lectura del atlas. No prescriptivo.
"""
from pages41 import panel, para, subtitle
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE  # noqa: F401
from pages54 import _tab
from pages76 import _bkpanel

PG = None
POS = {}


def _scale(it, x0, x1, top, ticks=(0, 20, 40, 60, 80, 100)):
    it.append(line_top(x0, top, x1, top, stroke=INK, lw=0.7))
    for v in ticks:
        x = x0 + (x1 - x0) * v / 100.0
        it.append(line_top(x, top - 3, x, top + 3, stroke=INK, lw=0.7))
        s = '%d %%' % v
        it.append(text(x - sw(s, 'Roboto-Regular', 8.2) / 2, top + 13, s, 'Roboto-Regular', 8.2, GRAY))


# ------------------------------------------------------------------ cap. 5 · bipolaridad oculta
def jaddx(n, part):
    it = new_page('Bipolaridad oculta en la depresión: el monográfico de 2005', 'PARTE %s  ·  EVALUACIÓN · MONOGRÁFICO FECHADO' % part,
                  'E4 · P778–P786 (2005; transversales) | E5–E6 · P777 (revisión de historias y opinión) | I · centros de referencia, '
                  'sin enmascarar; definiciones del espectro distintas', n)
    subtitle(it, 'En 2005 Akiskal reunió en un número del J Affect Disord 24 trabajos sobre la fenomenología de la depresión '
                 'bipolar. Diez de ellos tratan de cómo reconocerla cuando se presenta como «unipolar».')
    t0, t1 = 132.0, 404.0
    panel(it, 48, t0, 590, t1, 'Cuántos «unipolares» resultan bipolares según el criterio', accent=PURPLE)
    xb0, xb1 = 300, 548

    def X(v):
        return xb0 + (xb1 - xb0) * v / 100.0
    rows = [
        ('Rybakowski · Polonia (P782)', '880 ambulatorios con TDM, 96 psiquiatras', [(0, 61.2, PURPLE)], '61,2 %'),
        ('Smith · Edimburgo (P781)', '87 jóvenes con depresión recurrente', [(0, 16.1, NAVY), (47.1, 77.0, PURPLE)],
         '16,1 % DSM-IV; 47–77 % espectro'),
        ('Dilsaver · Texas (P786)', '49 adolescentes remitidos por TDM', [(0, 55.1, PURPLE)], '27 de 49'),
        ('Sharma · Ontario (P787)', '61 resistentes, seguidos ≥ 1 año', [(0, 35.0, NAVY), (35.0, 59.0, PURPLE)],
         '35 % al inicio; 59 %'),
    ]
    y = t0 + 52
    for lab, sub, segs, val in rows:
        it.append(text(66, y + 9, lab, 'Roboto-Medium', 9.2, INK))
        it.append(text(66, y + 21, sub, 'Roboto-Regular', 8.4, GRAY))
        it.append(rect_top(xb0, y + 4, xb1, y + 16, 2, fill=(0.925, 0.910, 0.945)))
        for a, b, c in segs:
            it.append(rect_top(X(a), y + 4, X(b), y + 16, 2, fill=c))
        right = max(b for _, b, _ in segs)
        s_w = sw(val, 'Roboto-Regular', 8.2)
        xv = X(right) + 4 if X(right) + 4 + s_w < xb1 + 34 else X(right) - 4 - s_w
        it.append(text(xv, y + 28, val, 'Roboto-Regular', 8.2, INK))
        y += 38
    _scale(it, xb0, xb1, y + 2)
    y = para(it, 66, y + 26, 'Azul: diagnóstico DSM-IV o al inicio; morado: espectro o seguimiento. Smith usa el espectro de '
             'Ghaemi o 8 o más síntomas hipomaníacos de una lista de 15; en Sharma, el 80 % mostró algún indicio de bipolaridad.',
             506, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('jaddx: barras hasta %.0f' % y)
    panel(it, 604, t0, 1143, t1, 'Signos en la depresión que orientan al tipo II', accent=TEAL)
    trows = [
        ['Hantouche y Akiskal (P779)', 'EPIDEP: 196 TB II y 256 unipolares',
         'Más hipersomnia en el TB II (p = 0,008); más enlentecimiento (p = 0,03) e insomnio en el unipolar. En el TB II, '
         'clínico y paciente coinciden menos.'],
        ['Benazzi y Akiskal (P778)', '62 TB II y 59 TDM, sin trastorno límite',
         '«Altibajos» frecuentes o sin motivo en el 62,9 frente al 37,2 %; sensibilidad del 62,9 % y especificidad del 62,7 %.'],
        ['Oedegaard y Fasmer (P780)', '63 unipolares con migraña y 51 sin ella',
         'Con migraña, más temperamentos afectivos (46 frente a 16 %), irritabilidad y estacionalidad; se parecen a los 51 TB II.'],
        ['Akiskal (P777)', 'Más de 1000 historias de tres décadas',
         'Tríadas biográficas («regla de tres») y «signo rojo» de la indumentaria: muy específicas, con sensibilidad del 5–30 %.'],
        ['Rybakowski y colaboradores (P782)', '880 ambulatorios polacos',
         'Frente al TDM: más historia familiar, temperamento hipertímico o ciclotímico, inicio precoz, hipersomnia, '
         'hiperfagia, psicosis, posparto y resistencia.'],
        ['Smith y colaboradores (P781)', '73 con TDM recurrente',
         'Hipomanía farmacológica en 12 (16,4 %), todos incluibles en el espectro.'],
    ]
    y = _tab(it, 622, t0 + 50, [118, 132, 255], ['Estudio', 'Muestra', 'Hallazgo'], trows, size=8.9, lead=11.0, hsize=9.0,
             pad=4.0, where='jaddx-signos', ymax=t1 - 6)
    # ---- depresión mixta
    t2, t3 = 418.0, 652.0
    cols = [
        (48, 313, 'Sato · 958 ingresados', PURPLE, [
            'En Múnich (P783), el análisis factorial de 43 síntomas aisló, entre seis factores, uno hipomaníaco: fuga de ideas, '
            'pensamiento acelerado, impulso aumentado, exceso de contacto social, irritabilidad y agresividad.',
            'No se explicaba por los antidepresivos previos ni por el consumo de sustancias, y puntuó más en los bipolares, con '
            'menos ansiedad.']),
        (323, 588, 'Biondi · 523 unipolares', TEAL, [
            'Dos muestras romanas (P784) sin comorbilidad ni antidepresivos, 380 valoradas con la SVARAD y 143 con el MMPI-2, dieron '
            'tres dimensiones: depresiva, ansiosa y de activación.',
            'La activación (ira, irritabilidad, agresividad, hostilidad y activación psicomotora) fue relevante en el 20–27 %, y '
            'las escalas habituales no la exploran.']),
        (598, 863, 'Benazzi · 602 ambulatorios', RED, [
            'En la serie de Benazzi y Akiskal (P785), la irritabilidad acompañó al episodio depresivo en el 59,7 % de 348 TB II y en el 37,4 % de 254 TDM, y se asoció '
            'de forma independiente al estado mixto (tres o más síntomas hipomaníacos).',
            'En el TDM, OR 12,2, sensibilidad del 66,3 % y especificidad del 86,1 %. Se excluyó el trastorno límite; la '
            'irritabilidad se separó de la agitación.']),
        (873, 1143, 'Dilsaver · 49 adolescentes', OCHRE, [
            'De los 27 adolescentes hispanos (P786) con bipolaridad no reconocida (55,6 % tipo I), el 74,1 % tenía estados mixtos y el '
            '40,7 %, psicosis; la manía eufórica casi no apareció.',
            'Uno de cada tres llegó desde un programa para delincuentes primarios. Los autores piden entrevista estructurada si '
            'coinciden agresividad y depresión.']),
    ]
    it.append(text(48, t2 - 4, 'La depresión mixta: activación, irritabilidad y hostilidad', 'Roboto-Bold', 11.5, NAVY))
    for x0, x1, ttl, col, ps in cols:
        _bkpanel(it, x0, t2 + 6, x1, t3, ttl, col, ps, 'jaddx', size=10.0, lead=13.4)
    _bkpanel(it, 48, 664, 1143, 788, 'Lectura del atlas', NAVY, [
        'Todo procede de centros de referencia y, en buena parte, del entorno de Akiskal, con evaluación sin enmascarar y '
        'definiciones del espectro distintas; por eso la bipolaridad oculta va del 16 al 80 % según el criterio. Son estudios '
        'transversales (E4); el de Akiskal es una revisión de historias con opinión de experto (E5–E6).',
        'Akiskal incluyó entre sus indicios un repertorio sexual amplio, con relaciones homosexuales breves; él mismo escribe '
        'que la relación «sugiere, pero no prueba» y que pueden explicarla la clase social y la educación. El atlas no lo '
        'recoge como signo: no está validado y patologiza la orientación sexual (I).'],
        'jaddx', size=9.4, lead=12.4)
    return it


# ------------------------------------------------------------------ cap. 16 · resistencia y diátesis bipolar
def jadtrd(n, part):
    it = new_page('Resistencia y diátesis bipolar: cuatro estudios de 2005', 'PARTE %s  ·  RESISTENCIA · MONOGRÁFICO FECHADO' % part,
                  'E · P787, P788 (naturalísticos) | E · P789 (abierto), P790 (seis casos) | I · ninguno controlado; '
                  'no prescriptivo | monográfico de Akiskal, J Affect Disord 2005;84(2–3)', n)
    subtitle(it, 'Cuatro trabajos del mismo monográfico plantean que parte de la depresión resistente es bipolar no reconocida '
                 'y que los antidepresivos prolongados pueden cronificarla.')
    t0, t1 = 132.0, 404.0
    panel(it, 48, t0, 590, t1, 'Sharma y colaboradores: 61 depresiones «unipolares» resistentes (P787)', accent=PURPLE)
    xb0, xb1 = 300, 530

    def X(v):
        return xb0 + (xb1 - xb0) * v / 100.0
    y = t0 + 54
    for lab, v, col in (('Bipolar al inicio', 35, NAVY), ('Bipolar tras ≥ 1 año de seguimiento', 59, PURPLE),
                        ('TDM reclasificados como espectro', 52, PURPLE), ('Algún indicio de bipolaridad', 80, PURPLE)):
        it.append(text(66, y + 10, lab, 'Roboto-Regular', 9.2, INK))
        it.append(rect_top(xb0, y + 2, X(v), y + 13, 2, fill=col))
        it.append(text(X(v) + 5, y + 11, '%d %%' % v, 'Roboto-Regular', 8.8, INK))
        y += 22
    _scale(it, xb0, xb1, y + 2)
    y = para(it, 66, y + 28, 'Todos habían perdido la respuesta a dos antidepresivos adecuados en un episodio previo. Se '
             'reevaluaron con la SCID, la hipomanía registrada prospectivamente y la información de familiares. El cambio de '
             'fármaco más frecuente fue pasar a un eutimizante, y la CGI mejoró. El porcentaje de TDM reclasificados se calcula '
             'sobre los que tenían ese diagnóstico. Naturalístico y sin enmascarar.', 506, size=9.0, lead=11.8, color=INK)
    if y > t1 - 4:
        L.WARN.append('jadtrd: Sharma hasta %.0f' % y)
    panel(it, 604, t0, 1143, t1, 'EPIDEP: eutimizante añadido en el TDM «unipolar» (P788)', accent=TEAL)
    y = para(it, 622, t0 + 52, 'De 256 depresiones unipolares del estudio francés, sin hipomanía de 4 días ni inducida, 59 '
             '(23,3 %) habían recibido litio, valpromida o carbamazepina añadidos; el psiquiatra juzgó, de forma retrospectiva, '
             'buena la respuesta en 18 (30 %). La lista de hipomanía y los temperamentos no la predijeron.', 503, size=9.3,
             lead=12.2, color=INK)
    rows = [['Edad actual (años)', '47', '52', '0,008'],
            ['Estudios secundarios o superiores', '39 %', '22 %', '—'],
            ['Curso con intervalos libres', '67 %', '49 %', '0,05'],
            ['Episodios depresivos previos (media)', '4,7', '7,1', 'ns'],
            ['Ingresos previos (media)', '2', '4', '0,02'],
            ['Mejoría (CGI 1–2) en el episodio índice', '94,5 %', '61,0 %', '< 0,05']]
    y = _tab(it, 622, y + 8, [255, 82, 82, 84], ['Págs. 245–246, tablas 2 y 3', 'Buena (18)', 'Mala (41)', 'p'], rows,
             size=9.0, lead=11.0, hsize=9.0, pad=3.2, where='jadtrd-epidep', ymax=t1 - 6)
    t2, t3 = 418.0, 650.0
    _bkpanel(it, 48, t2, 590, t3, 'Lamotrigina en el temperamento ciclotímico-distímico (P789)', OCHRE, [
        'Veinticuatro mujeres con temperamento ciclotímico (TEMP-A) y depresión refractaria, de tres centros de atención '
        'primaria y uno psiquiátrico: el 75 % puntuaba alto también en temperamento depresivo y el 75 % cumplía criterios de '
        'TB II. En dos tercios, la lamotrigina se añadió a un antidepresivo.',
        'De las 23 que siguieron, 16 (70 %) respondieron de forma sostenida y 12 (52 % del total) remitieron, con una EEAG '
        'superior a 80 durante más de 12 meses; 4 (17 %) respondieron en monoterapia y 7 (30 %) no mejoraron. Abierto, sin '
        'control ni enmascaramiento.'],
        'jadtrd', size=10.2, lead=13.6)
    _bkpanel(it, 604, t2, 1143, t3, 'ACID: disforia irritable crónica con antidepresivos (P790)', RED, [
        'Seis pacientes con TB I que tomaron antidepresivos de forma continuada al menos 3 años desarrollaron una tríada de '
        'ánimo disfórico, irritabilidad e insomnio de mitad de la noche, a menudo con deterioro laboral y social.',
        'La respuesta inicial era buena; después los síntomas volvían, mejoraban solo un tiempo al subir la dosis o cambiar '
        'de fármaco y se cronificaban. El eutimizante concomitante no alteró el patrón; al retirar el antidepresivo, la '
        'mejoría fue lenta, a lo largo del año siguiente. Es una serie de casos.'],
        'jadtrd', size=10.2, lead=13.6)
    _bkpanel(it, 48, 662, 1143, 788, 'Lectura del atlas', NAVY, [
        'Ninguno de los cuatro estudios es controlado: dos son naturalísticos, uno es abierto y otro una serie de seis '
        'casos. Apoyan la hipótesis de que parte de la depresión resistente es bipolar no reconocida y de que conviene no '
        'demorar el eutimizante, pero no la prueban. ACID retoma la observación de Kukopulos que recoge la lámina de ciclación '
        'del cap. 8.',
        'Discrepancia interna en EPIDEP: el texto y la tabla 2 (pág. 246) dan a los buenos respondedores más agitación (1,3 '
        'frente a 0,7), menos enlentecimiento y más ideas de suicidio (78,6 frente a 44,4 %); el resumen atribuye ese perfil '
        '«activado» a los malos respondedores. El atlas sigue el cuerpo del artículo.'],
        'jadtrd', size=9.6, lead=12.6)
    return it


for _f in (jaddx, jadtrd):
    _f.nofix = True
PLACE = [
    ('5', 'isbddx', jaddx),
    ('16', 'trbd69', jadtrd),
]
