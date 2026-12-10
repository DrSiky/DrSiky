"""Atlas v4.0 · lote 23 · pendientes del lote de PDF del 1-dic-2026 y catálogo del 2-dic.

LO MIXTO (mixgen, cap. 4): definiciones de Kraepelin a 2008, frecuencia y curso por sexo (P501–P506, P510, P539, P540).
ESPECTRO (spectfam, cap. 2): historia familiar por diagnóstico y propuestas subumbrales (P515–P519, P508; P120 ya citado).
DEPRESIÓN (bipdep, cap. 5): gradiente de gravedad en NESARC, cribado de la hipomanía y escalas (P513, P514, P520–P522; P63).
EDAD (agesex, cap. 9): edad de inicio, edad avanzada y sexo (P533, P534, P529, P503; P482).
CARGA SOCIAL (socload, cap. 6): empleo, estudios e ingresos (P535, P536, P509; P455 ya citado).
BIOLOGÍA (biocourse, cap. 10): poligenicidad, inflamación y sistemas dinámicos (P546, P545, P543; P186 ya citado).

Fuentes en refs68 (P501–P546), verificadas en PubMed el 2-dic-2026. Clave F/E/I/H/G del atlas. No prescriptivo.
"""
from pages43 import tag_ok, X3, bars, logdots  # noqa: F401
from pages41 import panel, dot, subtitle, para, card_row, chip, DEP, MAN, GREEN  # noqa: F401
from pages33 import ctext
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE, PURPLE, LINE, WHITE  # noqa: F401
from pages66 import _pairs
from pages67 import _legend

PG = None
POS = {}


def pg_new(name):
    return POS[name]


def pg_old(p151):
    return PG(p151)


def _timeline(it, x0, x1, b, rows, size=9.2, lead=12.2, cw=54):
    """rows: (año, color, ref, texto). Devuelve la línea base siguiente."""
    for yr, col, ref, s in rows:
        chip(it, x0, b, yr, col, size=9.2)
        rw = sw(ref, 'Roboto-Medium', 8.8)
        it.append(text(x1 - rw, b, ref, 'Roboto-Medium', 8.8, TEAL))
        w = x1 - (x0 + cw) - rw - 14
        nl = len(wrap(s, 'Roboto-Regular', size, w))
        para(it, x0 + cw, b, s, w, size=size, lead=lead, color=INK)
        b += max(26, lead * nl + 12)
    return b


def _line(it, x0, t0, x1, t1, series, xs, ymax, yticks, xlab):
    """Curvas simples. series: (puntos [(x, y)], color, rótulo)."""
    def X(v):
        return x0 + (x1 - x0) * (v - xs[0]) / (xs[-1] - xs[0])

    def T(v):
        return t1 - (t1 - t0) * v / ymax
    for v in yticks:
        it.append(line_top(x0, T(v), x1, T(v), stroke=LINE, lw=0.5))
        s = '%d %%' % v
        it.append(text(x0 - 6 - sw(s, 'Roboto-Regular', 8.6), T(v) + 3, s, 'Roboto-Regular', 8.6, GRAY))
    for v in xs:
        ctext(it, X(v), t1 + 14, str(v), 'Roboto-Regular', 8.8, GRAY)
    ctext(it, (x0 + x1) / 2, t1 + 30, xlab, 'Roboto-Regular', 8.8, GRAY)
    it.append(line_top(x0, t1, x1, t1, stroke=INK, lw=0.8))
    for pts, col, lab in series:
        for (a, b), (c, d) in zip(pts, pts[1:]):
            it.append(line_top(X(a), T(b), X(c), T(d), stroke=col, lw=2.2))
        for a, b in pts:
            dot(it, X(a), T(b), 3.6, col)
        a, b = pts[-1]
        it.append(text(X(a) + 8, T(b) + 3, lab, 'Roboto-Medium', 9.0, col))


# ================================================================== LO MIXTO · definiciones y curso
def mixgen(n, part):
    it = new_page('Lo mixto: definiciones de Kraepelin a 2008 y su curso', 'PARTE %s  ·  MIXTOS · DEFINICIONES II' % part,
                  tag_ok(f'E · P501 (2001), P503 (2008), P504 (2005), P505 (2005), P506 (2002), P510 (2004), P539 (2002) | E · '
                         f'revisión P502 (2008); opinión P540 (2003) | relación con pp. {pg_old(32)}, {pg_new("mixedrates")} y {pg_old(34)}'), n)
    subtitle(it, 'La frecuencia de lo mixto depende de la regla: del 14 al 22 % de las manías y del 26 al 44 % de las depresiones, y '
                 'en las mujeres aumenta con cada episodio.')
    t0, t1 = 128.0, 604.0
    panel(it, 50, t0, 600, t1, 'Cronología de las definiciones', accent=PURPLE)
    b = _timeline(it, 68, 582, t0 + 58, [
        ('1899', GRAY, 'P505', 'Kraepelin incluye la «depresión con fuga de ideas» entre los estados mixtos. Benazzi (2005) halla '
         'pensamiento acelerado en el 56,4 % de 271 depresiones unipolares, con más validadores bipolares que el resto.'),
        ('2001', PURPLE, 'P501', '366 pacientes DSM-III-R: con una definición por curva ROC, el 21,6 % de los episodios maníacos es '
         'mixto, frente al 13,9 % con el DSM-III-R. Solo con la definición ROC aparecen diferencias de sexo y de curso.'),
        ('2002', DEP, 'P539', '362 deprimidos sin fármacos (144 unipolares, 218 bipolares II): el 43,9 % tiene tres o más síntomas '
         'hipomaníacos dentro del episodio; más en mujeres y menos con la edad.'),
        ('2004', NAVY, 'P510', 'Jorvi: episodios mixtos en el 16,7 % de los bipolares I y estados mixtos depresivos en el 25,7 % de '
         'los bipolares II.'),
        ('2005', MAN, 'P504', 'Hipomanía disfórica (hipomanía y depresión mayor completas a la vez) en el 14,0 % de 320 bipolares II; '
         'la activación psicomotora clasificó bien el 92 % de los casos.'),
        ('2008', OCHRE, 'P502', 'Revisión: las definiciones DSM-IV y CIE-10 son demasiado rígidas, la ansiedad se pasa por alto y las '
         'fronteras entre subtipos podrían ser graduadas y no nítidas.'),
    ], size=9.2, lead=12.2)
    para(it, 68, b + 4, 'I · Cada regla delimita un conjunto distinto de pacientes: el DSM-5 adoptó después el especificador de '
         'características mixtas (p. ' + str(pg_old(29)) + ').', 514, size=9.0, lead=11.8, color=GRAY)
    panel(it, 611, t0, 1141, t1, 'Episodios mixtos a lo largo del curso (P503, 2008)', accent=MAN)
    para(it, 629, t0 + 56, 'Registro danés, 1.620 pacientes CIE-10 en su primer contacto (1994–2003). Proporción de episodios '
         'mixtos según el número de episodio:', 494, size=9.6, lead=12.6, color=INK)
    _line(it, 680, t0 + 112, 1080, t0 + 292, [
        ([(1, 6.7), (10, 18.2)], MAN, 'mujeres'),
        ([(1, 4.0), (10, 4.0)], GRAY, 'varones'),
    ], [1, 2, 4, 6, 8, 10], 20, (0, 5, 10, 15, 20), 'número de episodio')
    para(it, 629, t0 + 342, 'Solo se dibujan los extremos publicados en el resumen (6,7 % y 18,2 % en las mujeres); en los varones, '
         'la proporción «se mantuvo baja» y la línea es esquemática [δ]. Un episodio mixto actual aumentó mucho el riesgo de '
         'que el siguiente también lo fuera. Diagnósticos clínicos, no de investigación.', 494, size=9.0, lead=11.8, color=GRAY)
    para(it, 629, t0 + 410, 'Personalidad (P506, 2002): 16 manías mixtas y 26 puras no difirieron en el NEO-FFI ni en trastornos '
         'de personalidad, controlando edad y gravedad. Sexo (P482, 2004): más episodios mixtos en las mujeres ingresadas.', 494,
         size=9.2, lead=12.2, color=INK)
    card_row(it, [
        dict(title='Agitación y antidepresivos', pill='E · opinión P540', body=[
            'Editorial de Goodwin y Ghaemi (2003): unos dos tercios de las depresiones agitadas tenían síntomas maníacos, y '
            'en la cohorte de McLean el antidepresivo se asoció a recaída casi dos veces más rápida que el litio. Pide ajustar '
            'por confusión.']),
        dict(title='Dónde aparece lo mixto', pill='E · P501, P503', body=[
            'Menos del 5 % de los primeros episodios fue mixto en 2001. En el registro danés, la proporción creció con los '
            'episodios en las mujeres: lo mixto sería sobre todo un fenómeno del curso avanzado.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Antes de comparar cifras de lo mixto conviene comprobar la regla, el tipo de episodio y el sexo de la muestra. El '
            'mismo paciente puede ser mixto con una definición y puro con otra.'])],
        616, X3, where='mixgen', bsize=10.6, lead=14.8)
    return it


# ================================================================== ESPECTRO · historia familiar y propuestas
def spectfam(n, part):
    it = new_page('Espectro y bipolaridad subumbral: historia familiar y propuestas', 'PARTE %s  ·  ESPECTRO · SUBUMBRAL' % part,
                  tag_ok(f'E · P518 (2007), P120 (2003), P517 (2011) | H · P515 (2005), P516 (2008), P519 (2005) | E · opinión P508 '
                         f'(2010) | relación con pp. {pg_old(8)}, {pg_old(10)} y {pg_old(11)}'), n)
    subtitle(it, 'Las formas no especificadas comparten con el bipolar I y II el inicio precoz y la historia familiar; los '
                 'intentos de suicidio, en cambio, separan la gravedad y no el espectro.')
    t0, t1 = 128.0, 604.0
    panel(it, 50, t0, 590, t1, 'Historia familiar e intentos por diagnóstico (P518, 2007)', accent=MAN)
    para(it, 68, t0 + 56, 'Revisión de 305 historias clínicas: bipolar I, II y no especificado frente a depresión mayor.', 504,
         size=9.6, lead=12.6, color=INK)
    y = bars(it, 68, t0 + 100, [('Bipolar I, II o no especificado', 34.0, MAN, '27–34 %'),
                                ('Depresión mayor', 11.0, DEP, '11 %')], 45.0, 504, 210, pitch=26, lsize=9.8, h=11)
    it.append(text(68, t0 + 86, 'Familiar de primer grado con bipolaridad', 'Roboto-Medium', 9.4, NAVY))
    y = bars(it, 68, y + 30, [('Bipolar I', 42.0, MAN, '42 %'), ('Bipolar no especificado', 17.0, OCHRE, '17 %'),
                              ('Depresión recurrente', 16.0, DEP, '16 %')], 45.0, 504, 210, pitch=26, lsize=9.8, h=11)
    it.append(text(68, y - 92, 'Intentos de suicidio', 'Roboto-Medium', 9.4, NAVY))
    para(it, 68, y + 6, 'Tabla 3: 27 % no especificado, 34 % bipolar II, 32 % bipolar I (el resumen dice 27–32 %); se dibuja el '
         'máximo. Estudio retrospectivo de una consulta terciaria.', 504, size=9.0, lead=11.8, color=GRAY)
    yy = y + 44
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    para(it, 68, yy + 20, 'Unipolares con historia familiar bipolar (P120, 2003): el 20 % de 135 unipolares la tenía. Ese subgrupo '
         'solo difería de 280 bipolares II en el número de recurrencias, y sí del resto de unipolares (edad, edad de inicio, '
         'estado mixto depresivo).', 504, size=9.2, lead=12.2, color=INK)
    para(it, 68, yy + 82, 'Prevalencia (P508, 2010): en torno al 1 % para cada tipo, I y II, con criterios DSM-IV, y del 5 al 10 % '
         'para el espectro amplio; parte de esa expansión podría hacerse a costa de la depresión unipolar.', 504, size=9.2,
         lead=12.2, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Propuestas y objeciones, 2005–2011', accent=PURPLE)
    b = _timeline(it, 619, 1123, t0 + 58, [
        ('2005', PURPLE, 'P515', 'Angst y Cassano: modelo dimensional del espectro. Con criterios sensibles a la hipomanía, el bipolar '
         'II sería al menos tan prevalente como la depresión mayor; el alcoholismo pesa más en el bipolar II.'),
        ('2005', GRAY, 'P519', 'Schweitzer: lo que define el trastorno sería la manía y no la oscilación; las depresiones serían '
         'comórbidas. Posición teórica (p. ' + str(pg_old(17)) + ').'),
        ('2008', OCHRE, 'P516', 'Phelps y Angst: tres grupos candidatos (hipomanía con antidepresivos, síntomas maníacos bajo el umbral '
         'y depresión con marcadores no maníacos) y un bipolar no especificado como análogo subumbral de la ciclotimia.'),
        ('2011', MAN, 'P517', 'Nusslock y Frank: la depresión con rasgos hipomaníacos fuera del episodio tiene peor curso y se parece al '
         'bipolar en varios validadores.'),
    ], size=9.2, lead=12.2)
    it.append(line_top(619, b - 2, 1123, b - 2, stroke=LINE, lw=0.6))
    it.append(text(619, b + 20, 'Cinco dificultades (P517)', 'Roboto-Medium', 10.0, NAVY))
    for k, s in enumerate(('fiabilidad de la hipomanía subumbral', 'cómo operativizarla', 'diferencia con el límite',
                           'riesgo de sobrediagnóstico', 'tratamiento óptimo desconocido')):
        dot(it, 626, b + 38 + 18 * k, 3.0, PURPLE)
        it.append(text(636, b + 42 + 18 * k, s, 'Roboto-Regular', 9.4, INK))
    card_row(it, [
        dict(title='Qué comparte el espectro', pill='E · P518, P120', body=[
            'Inicio precoz de la depresión e historia familiar bipolar aparecen también en las formas «blandas». Son los '
            'validadores que más se repiten en 2003–2007.']),
        dict(title='Qué no lo distingue', pill='E · P518', body=[
            'Solo el bipolar I superó en intentos de suicidio, con significación, al no especificado y a la depresión recurrente. Los intentos indican gravedad más que pertenencia al '
            'espectro.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Las propuestas subumbrales piden registrar los marcadores no maníacos. Aumentan la sensibilidad, pero el riesgo de '
            'sobrediagnóstico es uno de los cinco problemas señalados (P517).'])],
        616, X3, where='spectfam', bsize=10.6, lead=14.8)
    return it


# ================================================================== DEPRESIÓN · gradiente NESARC y cribado de la hipomanía
def bipdep(n, part):
    it = new_page('Depresión bipolar o unipolar: gradiente de gravedad y cribado', 'PARTE %s  ·  SOSPECHA · DEPRESIÓN' % part,
                  tag_ok(f'E · P520 (2012), P521 (2013), P513 (2004), P514 (1998) | E · P63 (2008), revisión P522 (2004) | relación '
                         f'con pp. {pg_old(45)}, {pg_new("bpup")} y {pg_old(43)}'), n)
    subtitle(it, 'En la población general, la depresión es más grave en el bipolar I que en el II y en este que en la unipolar; el '
                 'primer episodio llega unos diez años antes en los bipolares.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 590, t1, 'NESARC 2001–2002: más de 43.000 adultos de EE. UU. (P520, 2012)', accent=DEP)
    para(it, 68, t0 + 56, '5.695 con depresión mayor, 935 bipolares I y 494 bipolares II con algún episodio depresivo. Edad del '
         'primer episodio afectivo:', 504, size=9.6, lead=12.6, color=INK)
    y = bars(it, 68, t0 + 100, [('Bipolar I', 21.2, MAN, '21,2 años'), ('Bipolar II', 20.5, OCHRE, '20,5 años'),
                                ('Depresión mayor', 30.4, DEP, '30,4 años')], 35.0, 504, 150, pitch=26, lsize=9.8, h=11,
             suffix='')
    para(it, 68, y + 4, 'La mayoría de los síntomas depresivos, la historia familiar, la ansiedad, el consumo y los trastornos de '
         'personalidad siguieron el orden bipolar I > bipolar II > depresión mayor.', 504, size=9.2, lead=12.2, color=INK)
    yy = y + 52
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    it.append(text(68, yy + 22, 'Gravedad latente de la depresión, en desviaciones estándar (P521, 2013)', 'Roboto-Medium', 10.0, NAVY))
    y = bars(it, 68, yy + 52, [('Bipolar I frente a depresión mayor', 1.17, MAN, '1,17 DE'),
                               ('Bipolar II frente a depresión mayor', 0.63, OCHRE, '0,63 DE'),
                               ('Bipolar I frente a bipolar II', 0.56, GRAY, '0,56 DE')], 1.5, 504, 230, pitch=26, lsize=9.6,
             h=11, suffix='')
    para(it, 68, y + 4, 'Carta con modelos de respuesta al ítem sobre la misma encuesta: con la gravedad igualada, quedan menos '
         'síntomas que distingan los grupos que en el análisis de 2012.', 504, size=9.2, lead=12.2, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Buscar la hipomanía que no se recuerda', accent=MAN)
    para(it, 619, t0 + 56, 'Benazzi (P513, 2004): 102 deprimidos remitidos, entrevistados con la SCID y con una entrevista basada '
         'en la lista de Angst. Acuerdo en el diagnóstico de bipolar II:', 504, size=9.4, lead=12.6, color=INK)
    y = bars(it, 619, t0 + 112, [('SCID completa', 53.9, GRAY, '53,9 % · κ 0,18'),
                                 ('Sin la pregunta de deterioro funcional', 78.4, MAN, '78,4 % · κ 0,55')], 100.0, 504, 230,
             pitch=26, lsize=9.6, h=11, suffix='')
    para(it, 619, y + 4, 'Sensibilidad para el bipolar II: hiperactividad 94,2 %, ánimo elevado 84,0 %. Solo el cambio de ánimo y '
         'la hiperactividad fueron predictores independientes; con la SCID, 29 bipolares II, y con la entrevista de Angst, 69.', 504,
         size=9.2, lead=12.2, color=INK)
    yy = y + 64
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    para(it, 619, yy + 20, 'Escala HIGH-SAD en la ciclación rápida (P514, 1998): 14 pacientes y 84 visitas; correlación con la YMRS '
         'de 0,769 en todas las visitas y de 0,629 en las 22 con hipomanía o manía. Mide la hipomanía, pero no la distingue de la '
         'manía.', 504, size=9.2, lead=12.2, color=INK)
    para(it, 619, yy + 82, 'Enfoque probabilístico (P63, 2008): ningún rasgo es patognomónico; la tabla de la ISBD está en la p. ' +
         str(pg_old(45)) + '. En 2004, la revisión de Frye (P522) subrayaba el infradiagnóstico del bipolar II ante un episodio '
         'depresivo.', 504, size=9.2, lead=12.2, color=GRAY)
    card_row(it, [
        dict(title='Un gradiente, no dos cajas', pill='E · P520, P521', body=[
            'Los datos de población apoyan una dimensión de gravedad de la depresión con el bipolar I en el extremo. La '
            'diferencia con la unipolar es de grado más que de síntomas exclusivos.']),
        dict(title='Lo que pregunta la SCID', pill='E · P513', body=[
            'La pregunta sobre el impacto funcional desplaza diagnósticos entre bipolar I y II. Preguntar por la hiperactividad '
            'además del ánimo detecta más hipomanías.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'La edad de inicio en torno a los 20 años y la historia familiar son los datos de más peso al sospechar bipolaridad '
            'en una depresión, siempre como probabilidad.'])],
        612, X3, where='bipdep', bsize=10.6, lead=14.8)
    return it


# ================================================================== EDAD · inicio, edad avanzada y sexo
def agesex(n, part):
    it = new_page('Edad de inicio, edad avanzada y sexo: cómo cambia la presentación', 'PARTE %s  ·  POBLACIONES · EDAD' % part,
                  tag_ok(f'E · P533 (2006), P534 (2006), P529 (2001), P482 (2004), P503 (2008) | E · Blazer, cap. 68 (2002) | '
                         f'relación con pp. {pg_old(99)}, {pg_old(101)} y {pg_new("mixgen")}'), n)
    subtitle(it, 'Quien ingresa por primera vez después de los 50 años tiene menos manía psicótica y más depresión grave con psicosis; '
                 'el inicio antes de los 18 años trae más episodios mixtos.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 590, t1, 'Registro danés, 1994–2002: inicio hasta 50 años o después (P533)', accent=BLUE)
    para(it, 68, t0 + 56, '852 pacientes mayores de 50 años (49,6 %) y 867 de 50 o menos. Ingresados:', 504, size=9.6, lead=12.6,
         color=INK)
    y = _pairs(it, 68, t0 + 96, [
        ('Cualquier síntoma psicótico', 35.4, 42.6, '35,4 % · más de 50', '42,6 % · 50 o menos'),
        ('Depresión grave con psicosis', 32.0, 17.0, '32,0 %', '17,0 %'),
    ], 504, 200, vmax=50, pitch=40)
    _legend(it, 68, y, [('más de 50 años', MAN), ('50 años o menos', GRAY)])
    para(it, 68, y + 22, 'La diferencia en psicosis se debe a la manía psicótica, menos frecuente en los mayores. En los '
         'ambulatorios, la edad del primer contacto fue bimodal, con el valle a los 65 años; por encima de esa edad predominó la '
         'depresión grave con psicosis.', 504, size=9.2, lead=12.2, color=INK)
    yy = y + 88
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    para(it, 68, yy + 20, 'Manía tardía: en el anciano tiende a la forma irritable o colérica y suele cumplir aún los criterios CIE-10 '
         'y DSM-IV (Blazer, «Nosology and Classification of Mood Disorders», cap. 68 de Copeland, Abou-Saleh y Blazer, Principles '
         'and Practice of Geriatric Psychiatry, Wiley, 2002). Consumo: el abuso '
         'activo disminuye en las cohortes de más edad, pero persiste en proporciones relevantes (P529, 2001).', 504, size=9.2,
         lead=12.2, color=INK)
    panel(it, 601, t0, 1141, t1, 'Inicio precoz y sexo', accent=MAN)
    para(it, 619, t0 + 56, 'Primera hospitalización (P534, 2006): 103 pacientes con inicio antes de los 18 años frente a 58 con '
         'inicio entre los 20 y los 30.', 504, size=9.6, lead=12.6, color=INK)
    for k, (lab, col, s) in enumerate((
            ('Inicio precoz', MAN, 'más episodios mixtos.'),
            ('Inicio típico', DEP, 'más psicosis, consumo actual, pérdida de peso intensa y trastorno formal del pensamiento.'),
            ('Sin diferencias', GRAY, 'en la gravedad de los síntomas maníacos (p = 0,06).'))):
        b = t0 + 106 + 34 * k
        chip(it, 619, b, lab, col, size=9.4)
        para(it, 740, b, s, 384, size=9.4, lead=12.4, color=INK)
    yy = t0 + 214
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    it.append(text(619, yy + 22, 'Sexo', 'Roboto-Medium', 10.0, NAVY))
    para(it, 619, yy + 40, 'Primer contacto en Dinamarca (P482, 2004): 682 ambulatorios y 1.037 ingresados, con pocas diferencias '
         'por sexo en polaridad, gravedad o psicosis; más consumo en los varones ambulatorios y más episodios mixtos en las '
         'mujeres ingresadas.', 504, size=9.2, lead=12.2, color=INK)
    para(it, 619, yy + 102, 'A lo largo del curso (P503, 2008): la proporción de episodios mixtos sube del 6,7 % al 18,2 % entre '
         'el primer y el décimo episodio en las mujeres y se mantiene baja en los varones (p. ' + str(pg_new('mixgen')) + ').', 504,
         size=9.2, lead=12.2, color=INK)
    para(it, 619, yy + 164, 'Abuso de sustancias en 392 ingresados (P529, 2001): más en los varones, sin diferencias entre manía '
         'pura y mixta.', 504, size=9.2, lead=12.2, color=GRAY)
    card_row(it, [
        dict(title='Primer episodio tardío', pill='E · P533', body=[
            'Una depresión grave con psicosis después de los 65 años puede ser el debut de un bipolar. Antes de etiquetarlo '
            'conviene descartar causas médicas y farmacológicas (p. ' + str(pg_old(49)) + ').']),
        dict(title='Inicio en la adolescencia', pill='E · P534', body=[
            'Más episodios mixtos en el inicio precoz. Encaja con el fenotipo pediátrico mixto y con ciclación frecuente del '
            'ensayo TEAM (p. ' + str(pg_old(99)) + ').']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Edad y sexo modulan la forma del episodio más que la polaridad. Los datos son de registros y hospitales de '
            '1994–2006, con diagnóstico clínico.'])],
        612, X3, where='agesex', bsize=10.6, lead=14.8)
    return it


# ================================================================== CARGA SOCIAL · empleo, estudios e ingresos
def socload(n, part):
    it = new_page('Carga social: empleo, estudios e ingresos a lo largo de la vida', 'PARTE %s  ·  RESIDUO · CARGA SOCIAL' % part,
                  tag_ok(f'E · P536 (2019), P535 (2010), P455 (2012), P509 (2020) | relación con pp. {pg_old(80)} y {pg_old(81)}'), n)
    subtitle(it, 'Con diagnóstico hospitalario antes de los 25 años, a los 30 está fuera del mercado laboral el 62 % de los bipolares, '
                 'frente al 19 % de la población; la desventaja dura toda la vida laboral.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 640, t1, 'Dinamarca: todos los nacidos entre 1955 y 1990, 2.390.127 personas (P536, 2019)', accent=MAN)
    para(it, 68, t0 + 56, 'Diagnóstico hospitalario entre los 15 y los 25 años: depresión 1 %, bipolar 0,12 %. Situación a los 30 '
         'años:', 554, size=9.6, lead=12.6, color=INK)
    it.append(text(68, t0 + 98, 'Fuera del mercado laboral', 'Roboto-Medium', 9.6, NAVY))
    y = bars(it, 68, t0 + 122, [('Bipolar', 62, MAN, '62 %'), ('Depresión', 53, DEP, '53 %'), ('Población general', 19, GRAY, '19 %')],
             70, 554, 160, pitch=24, lsize=9.8, h=11)
    it.append(text(68, y + 14, 'Sin estudios superiores', 'Roboto-Medium', 9.6, NAVY))
    y = bars(it, 68, y + 38, [('Bipolar', 52, MAN, '52 %'), ('Depresión', 42, DEP, '42 %'), ('Población general', 27, GRAY, '27 %')],
             70, 554, 160, pitch=24, lsize=9.8, h=11)
    it.append(text(68, y + 14, 'Ingresos acumulados respecto a quien no tiene un trastorno del ánimo', 'Roboto-Medium', 9.6, NAVY))
    y = bars(it, 68, y + 38, [('Bipolar', 36, MAN, '≈ 36 %'), ('Depresión', 51, DEP, '≈ 51 %')], 70, 554, 160, pitch=24,
             lsize=9.8, h=11)
    para(it, 68, y + 6, 'Seguimiento anual de los 25 a los 61 años. Las asociaciones fueron menores en quienes no volvieron a '
         'ingresar después de los 25. Solo incluye diagnósticos hospitalarios.', 554, size=9.0, lead=11.8, color=GRAY)
    panel(it, 651, t0, 1141, t1, 'En la consulta: MIDAS, Rhode Island', accent=PURPLE)
    para(it, 669, t0 + 56, '206 bipolares I y II ambulatorios (P535, 2010), tiempo sin trabajar por motivos psiquiátricos en los '
         'cinco años previos:', 454, size=9.6, lead=12.6, color=INK)
    it.append(text(669, t0 + 118, '< 20 %', 'Roboto-Bold', 20.0, PURPLE))
    para(it, 770, t0 + 104, 'no había perdido ningún tiempo de trabajo.', 354, size=9.4, lead=12.4, color=INK)
    it.append(text(669, t0 + 162, '> 1/3', 'Roboto-Bold', 20.0, PURPLE))
    para(it, 770, t0 + 148, 'había perdido dos años o más.', 354, size=9.4, lead=12.4, color=INK)
    para(it, 669, t0 + 194, 'El desempleo prolongado se asoció a trastorno de pánico actual, abuso de alcohol a lo largo de la '
         'vida, más edad y más episodios depresivos.', 454, size=9.2, lead=12.2, color=INK)
    yy = t0 + 250
    it.append(line_top(669, yy, 1123, yy, stroke=LINE, lw=0.6))
    para(it, 669, yy + 20, 'La depresión con límite y la depresión bipolar sin límite se asociaron por igual a desempleo '
         'persistente (P455, 2012; p. ' + str(pg_new('bpdcourse')) + ').', 454, size=9.2, lead=12.2, color=INK)
    para(it, 669, yy + 70, 'BipoläR (P509, 2020): los bipolares II tenían más estudios superiores y más autonomía económica que los '
         'bipolares I, pese a más depresiones e intentos.', 454, size=9.2, lead=12.2, color=INK)
    card_row(it, [
        dict(title='Lo que se puede tratar', pill='E · P535', body=[
            'El pánico actual y el alcohol se asociaron al desempleo prolongado. Son comorbilidades tratables que la consulta '
            'puede priorizar junto al episodio.']),
        dict(title='El reingreso marca la diferencia', pill='E · P536', body=[
            'La desventaja fue menor en quienes no reingresaron después de los 25 años. Prevenir recaídas en el adulto joven '
            'tiene consecuencias laborales que duran décadas.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Las cifras danesas proceden de un registro completo de población y son las más sólidas del conjunto; las de MIDAS, de '
            'una consulta de EE. UU.'])],
        612, X3, where='socload', bsize=10.6, lead=14.8)
    return it


# ================================================================== BIOLOGÍA · poligenicidad, inflamación y sistemas dinámicos
def biocourse(n, part):
    it = new_page('Biología del curso: poligenicidad, inflamación y sistemas dinámicos', 'PARTE %s  ·  BIOLOGÍA · PERSPECTIVAS' % part,
                  tag_ok(f'E · P546 (2026), P545 (2023), P541 (2013) | H · P543 (2024), P186 (2024) | relación con pp. {pg_old(107)}, '
                         f'{pg_old(110)} y {pg_new("poltime")}'), n)
    subtitle(it, 'Tres líneas recientes sin aplicación clínica todavía: genética que enlaza cerebro y metabolismo, un marcador '
                 'inflamatorio de respuesta y el trastorno como atractor de un sistema dinámico.')
    t0, t1 = 128.0, 590.0
    cols = [(50, 410, 'Poligenicidad y cerebro · 2026', BLUE), (421, 781, 'Inflamación y respuesta · 2023', OCHRE),
            (792, 1141, 'Sistemas dinámicos · 2024', PURPLE)]
    for x0, x1, tt, col in cols:
        panel(it, x0, t0, x1, t1, tt, accent=col)
    para(it, 68, t0 + 56, 'Feng y cols. (P546): cohorte china de 3.920 bipolares, estadísticos del PGC (16.915) y neuroimagen de '
         'CHIMGEN (7.058), en población de Asia oriental.', 324, size=9.4, lead=12.6, color=INK)
    for k, (v, s) in enumerate((('11', 'variantes pleiotrópicas entre bipolar y fenotipos de imagen, con enriquecimiento en '
                                       'metabolismo lipídico y síntesis de neurotransmisores'),
                                ('27 / 35', 'relaciones causales imagen→bipolar y bipolar→imagen por aleatorización mendeliana'),
                                ('135', 'asociaciones del riesgo poligénico con fenotipos metabólicos'))):
        b = t0 + 140 + 62 * k
        it.append(text(68, b, v, 'Roboto-Bold', 15.0, BLUE))
        para(it, 150, b - 2, s, 242, size=9.0, lead=11.8, color=INK)
    para(it, 68, t0 + 336, 'Los giros parietal y temporal cambiarían antes del inicio; el precúneo derecho, después. El riesgo '
         'poligénico se asoció a depresión, ansiedad y riesgo suicida. Falta replicación en otras ancestrías.', 324, size=9.0,
         lead=11.8, color=GRAY)
    para(it, 439, t0 + 56, 'Halaris y cols. (P545): depresión bipolar resistente tratada con escitalopram más celecoxib o placebo. '
         'Análisis de dos polimorfismos del gen de la PCR (rs3093059 y rs3093077).', 324, size=9.4, lead=12.6, color=INK)
    para(it, 439, t0 + 130, 'Los no portadores tenían PCR basal más baja (p = 0,03) y, con celecoxib, las tasas más altas de '
         'respuesta y remisión y el menor estrés percibido, sin significación estadística (p = 0,21 y 0,13).', 324, size=9.4,
         lead=12.6, color=INK)
    para(it, 439, t0 + 214, 'Con todos los pacientes, el estado de portador se asoció de forma nominal a la remisión (p = 0,04).', 324,
         size=9.4, lead=12.6, color=INK)
    para(it, 439, t0 + 270, 'Muestra pequeña, análisis secundario y sin corrección múltiple estricta: es una hipótesis de '
         'medicina personalizada que los propios autores piden replicar.', 324, size=9.0, lead=11.8, color=GRAY)
    para(it, 810, t0 + 56, 'Scheffer y cols. (P543, teoría; P186, aplicaciones): el estado sano tiene una cuenca de atracción que '
         'representa su resiliencia; los trastornos serían atractores alternativos en los que el sistema puede quedar atrapado.',
         314, size=9.4, lead=12.6, color=INK)
    para(it, 810, t0 + 156, 'La resiliencia pasa a ser una propiedad dinámica medible en series temporales, con los indicadores '
         'genéricos que ya se usan para anticipar transiciones críticas en el clima o los ecosistemas.', 314, size=9.4, lead=12.6,
         color=INK)
    para(it, 810, t0 + 246, 'Una intervención breve podría tener efectos duraderos si desplaza el sistema a otra cuenca.', 314,
         size=9.4, lead=12.6, color=INK)
    para(it, 810, t0 + 300, 'H · Marco teórico que encaja con la geometría del atlas y con el autorregistro diario (p. ' +
         str(pg_old(111)) + '); no hay todavía validación clínica en el trastorno bipolar.', 314, size=9.0, lead=11.8, color=GRAY)
    card_row(it, [
        dict(title='Recompensa en el bipolar II', pill='E · P541', body=[
            'El estriado ventral se activó más en el bipolar II durante la anticipación de recompensa (2013). Es otro candidato a '
            'marcador que distingue tipos, pendiente de replicación.']),
        dict(title='Del gen al metabolismo', pill='E · P546', body=[
            'La señal poligénica que enlaza bipolar, cerebro y metabolismo coincide con la carga metabólica clínica del bipolar I '
            '(p. ' + str(pg_old(104)) + ').']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Ninguna de las tres líneas cambia hoy el diagnóstico ni el tratamiento. Se incluyen fechadas para seguir su '
            'evolución en revisiones futuras.'])],
        602, X3, where='biocourse', bsize=10.6, lead=14.8)
    return it


NEW68 = [mixgen, spectfam, bipdep, agesex, socload, biocourse]
for _f in NEW68:
    _f.nofix = True
PLACE = [
    ('4', 33, mixgen),
    ('2', 10, spectfam),
    ('5', 45, bipdep),
    ('9', 101, agesex),
    ('6', 81, socload),
    ('10', 110, biocourse),
]
