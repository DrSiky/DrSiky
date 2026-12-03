"""Atlas v4.0 · lote 22 · curso, ciclación, impulsividad, sustancias, lamotrigina, litio y límite (PDF del 2-dic-2026).

CONVERSIÓN (convyouth, cap. 6): incidencia y conversión en registros, comunidad y juventud (P469–P472, P512, P538, P542).
POLO (poltime, cap. 6): tiempo en cada polo en el bipolar I y II con registros diarios y cortes de 2001 a 2025 (P467, P468, P509,
    P511, P507, P541; P01, P06 y P118 ya estaban en el atlas).
CICLACIÓN (rcseason, cap. 6): concepto, tratamiento y estacionalidad (P11, P473–P475, P523–P525, P537; P149 ya citado).
IMPULSIVIDAD (impulsud, cap. 8): impulsividad rasgo, endofenotipo y agresión (P476–P479, P531, P532).
SUSTANCIAS (sudbp, cap. 8): cifras basales de 2000–2001, sobrediagnóstico y ensayos abiertos (P480–P482, P529, P530).
EUTIMIZANTES (ltgstab, cap. 12): lamotrigina en metaanálisis y qué es un eutimizante (P483–P489, P522, P544).
LITIO (limort, cap. 16): mortalidad, suicidio, prevención y riñón (P490–P496).
PERSONALIDAD (bpdrx, cap. 5): desarrollo común con el límite, eje II y fármacos para el límite (P497–P500, P526–P528).

Fuentes en refs67 (P467–P500) y refs68 (P501–P546), verificadas en PubMed el 2-dic-2026. Clave F/E/I/H/G. No prescriptivo.
"""
import math

from pages43 import tag_ok, X3, bars, logdots  # noqa: F401
from pages41 import panel, dot, subtitle, para, card_row, chip, DEP, MAN, GREEN  # noqa: F401
from pages33 import ctext
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE, PURPLE, LINE, WHITE  # noqa: F401
from pages66 import _pairs, dec

PG = None
POS = {}


def pg_new(name):
    return POS[name]


def pg_old(p151):
    return PG(p151)


def _legend(it, x, base, items, size=8.8):
    for lab, col in items:
        it.append(rect_top(x, base - 8, x + 10, base + 1, 1.5, fill=col))
        it.append(text(x + 15, base, lab, 'Roboto-Regular', size, INK))
        x += 30 + sw(lab, 'Roboto-Regular', size)
    return x


def _stack(it, x0, base, label, parts, width, h=16):
    """Barra apilada al 100 %. parts: (valor, color, rótulo o None)."""
    it.append(text(x0, base - h / 2 + 4, label, 'Roboto-Medium', 9.8, INK))
    x = x0 + 90
    tot = sum(p[0] for p in parts)
    for v, col, lab in parts:
        L = (width - 90) * v / tot
        it.append(rect_top(x, base - h, x + L, base, 1.0, fill=col))
        if lab and L > sw(lab, 'Roboto-Medium', 8.6) + 4:
            ctext(it, x + L / 2, base - 4.5, lab, 'Roboto-Medium', 8.6, WHITE)
        x += L


def _lin(it, x0, x1, base0, rows, lo, hi, ticks, null, label_w, pitch=30.0, unit=''):
    """Intervalos de confianza en escala lineal. rows: (etiqueta, estimador, ic_lo, ic_hi, color, texto)."""
    xa = x0 + label_w

    def X(v):
        return xa + (x1 - xa) * (v - lo) / (hi - lo)
    bot = base0 + pitch * (len(rows) - 1) + 12
    for t in ticks:
        it.append(line_top(X(t), base0 - 16, X(t), bot, stroke=INK if t == null else LINE, lw=1.1 if t == null else 0.6))
        ctext(it, X(t), bot + 14, dec(t, '%g'), 'Roboto-Regular', 8.8, GRAY)
    for k, (lab, e, a, b, col, s) in enumerate(rows):
        yb = base0 + pitch * k
        for j, ln in enumerate(wrap(lab, 'Roboto-Regular', 9.6, label_w - 12)[:2]):
            it.append(text(x0, yb + 3 - 6 + 12 * j, ln, 'Roboto-Regular', 9.6, INK))
        it.append(line_top(X(a), yb, X(b), yb, stroke=col, lw=2.0))
        for v in (a, b):
            it.append(line_top(X(v), yb - 4, X(v), yb + 4, stroke=col, lw=2.0))
        dot(it, X(e), yb, 4.6, col)
        _w = sw(s, 'Roboto-Medium', 9.0)
        if X(b) + 8 + _w <= x1 + 16:
            it.append(text(X(b) + 8, yb + 3.5, s, 'Roboto-Medium', 9.0, INK))
        else:   # no cabe a la derecha: encima de la barra, alineado al borde
            it.append(text(x1 - _w, yb - 8, s, 'Roboto-Medium', 9.0, INK))
    if unit:
        ctext(it, (xa + x1) / 2, bot + 30, unit, 'Roboto-Regular', 8.8, GRAY)
    return bot + 30


# ================================================================== CONVERSIÓN · registros, comunidad y juventud
def convyouth(n, part):
    it = new_page('Conversión e incidencia: registros, comunidad y juventud', 'PARTE %s  ·  CURSO · CONVERSIÓN II' % part,
                  tag_ok(f'E · P469 (2020), P470 (2009), P471 (2021), P472 (2024), P512 (2004) | E · opinión P542 (2014), revisión '
                         f'P538 (2008) | relación con pp. {pg_old(66)}, {pg_old(65)} y {pg_old(99)}'), n)
    subtitle(it, 'Una de cada nueve depresiones hospitalizadas cambia de diagnóstico en quince años; en la comunidad, la manía '
                 'acumula el 2,9 % a los 33 años y casi siempre llega después de la depresión.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 590, t1, 'Registro finlandés, 1996–2011 (P469): 43.495 ingresados por depresión', accent=BLUE)
    para(it, 68, t0 + 56, 'Incidencia acumulada a quince años de un nuevo diagnóstico; la mayor parte de las conversiones se '
         'produjo en el primer año tras el alta.', 504, size=9.6, lead=12.6, color=INK)
    y = bars(it, 68, t0 + 104, [('Cualquier conversión', 11.1, NAVY, '11,1 %'), ('Trastorno bipolar', 7.4, MAN, '7,4 %'),
                                ('Esquizofrenia', 2.5, GRAY, '2,5 %'), ('Esquizoafectivo', 1.3, GRAY, '1,3 %')],
             12.0, 504, 170, pitch=26, lsize=9.8, h=11)
    it.append(line_top(68, y + 2, 572, y + 2, stroke=LINE, lw=0.6))
    it.append(text(68, y + 24, 'La depresión psicótica multiplica el riesgo (subdistribution hazard ratio)', 'Roboto-Medium', 10.0, NAVY))
    for k, (lab, v, col) in enumerate((('hacia bipolar', '2,0', MAN), ('hacia esquizofrenia', '5,3', GRAY),
                                       ('hacia esquizoafectivo', '10,6', PURPLE))):
        x = 68 + 170 * k
        it.append(text(x, y + 58, v, 'Roboto-Bold', 18.0, col))
        it.append(text(x, y + 74, lab, 'Roboto-Regular', 9.2, INK))
    para(it, 68, y + 100, 'Predijeron la conversión a bipolar el sexo femenino, la gravedad del episodio y un trastorno de '
         'personalidad; la juventud y el sexo masculino predijeron la conversión a psicosis. Son diagnósticos de alta '
         'hospitalaria: la cifra no vale para la depresión ambulatoria.', 504, size=9.2, lead=12.2, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Comunidad y juventud: Múnich (P470) y COBY (P471)', accent=MAN)
    para(it, 619, t0 + 56, 'EDSP, Múnich: 3.021 personas de 14 a 24 años seguidas hasta los 21–34. Incidencia acumulada a los '
         '33 años:', 504, size=9.6, lead=12.6, color=INK)
    y = bars(it, 619, t0 + 104, [('Depresión mayor', 29.4, DEP, '29,4 %'), ('Depresión menor', 19.0, DEP, '19,0 %'),
                                 ('Hipomanía', 4.0, MAN, '4,0 %'), ('Manía', 2.9, MAN, '2,9 %')],
             30.0, 504, 150, pitch=26, lsize=9.8, h=11)
    para(it, 619, y + 6, 'El 3,6 % de las depresiones unipolares pasó a hipomanía o manía, y el 9 % si la depresión empezó antes '
         'de los 17 años. A la inversa, el 49,6 % de las manías sin depresión previa sumó después una depresión mayor.', 504,
         size=9.2, lead=12.2, color=INK)
    yy = y + 64
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    para(it, 619, yy + 20, 'COBY (2021): 446 jóvenes con trastorno del espectro, 297 con bipolar I o II, seguidos 7,9 años en la '
         'edad adulta. El 64 % había empezado en la infancia. Más del 40 % de quienes tuvieron un episodio en la adolescencia lo '
         'repitió de adulto, frente al 7 % de quienes solo lo tuvieron en la infancia. Predijeron el episodio adulto la historia '
         'familiar de manía y de intentos de suicidio; el 53 % de quienes no lo tuvieron siguió con episodios subumbral.', 504,
         size=9.2, lead=12.2, color=INK)
    card_row(it, [
        dict(title='Lo previo orienta el fármaco', pill='E · P472', body=[
            'Dinamarca, 9.594 pacientes (2012–2016): antidepresivo, quetiapina y lamotrigina se asociaron a depresión previa y '
            'sexo femenino; el valproato, a consumo o TDAH previos; el litio, a menos diagnósticos antes del bipolar.']),
        dict(title='Una posición discrepante', pill='E · P512', body=[
            'En dos muestras de ensayos (2004), menos del 5 % de los bipolares II pasó a bipolar I en tres a cinco años. Los autores '
            'cuestionan por ello el antimaníaco en la mayoría de los bipolares II; es una opinión minoritaria.']),
        dict(title='Prevenir antes del primer episodio', pill='E · P538, P542', body=[
            'La revisión de 2008 resume los estudios en hijos de bipolares y en primeros episodios; el editorial de 2014 pide '
            'estrategias de predicción y estadiaje. Ninguno aporta aún una intervención preventiva validada.'])],
        612, X3, where='convyouth', bsize=10.6, lead=14.8)
    return it


# ================================================================== POLO · tiempo en cada polo
def poltime(n, part):
    it = new_page('Bipolar I frente a II: tiempo en cada polo, 2001–2025', 'PARTE %s  ·  CURSO · POLO' % part,
                  tag_ok(f'E · P467 (2007), P468 (2001), P509 (2020), P511 (2008), P118 (2025) | E · P06 (2000), P507 (2008), '
                         f'P541 (2013) | relación con pp. {pg_old(67)}, {pg_new("bp1bp2")} y {pg_old(69)}'), n)
    subtitle(it, 'Con registro diario, los dos tipos pasan unas tres veces más días deprimidos que elevados; el bipolar II acumula '
                 'más fases depresivas, no fases más largas.')
    t0, t1 = 128.0, 604.0
    panel(it, 50, t0, 590, t1, 'Registro diario durante un año (P467, 2007)', accent=BLUE)
    para(it, 68, t0 + 56, 'Red de la Stanley Foundation: 405 bipolares I y 102 bipolares II puntuaron su ánimo cada día. '
         'Porcentaje de días en cada estado:', 504, size=9.6, lead=12.6, color=INK)
    EU, CY = (0.60, 0.72, 0.62), PURPLE
    _stack(it, 68, t0 + 116, 'Bipolar I', [(47.7, EU, '47,7'), (36.0, DEP, '36,0'), (11.5, MAN, '11,5'), (1.0, RED, None),
                                           (3.7, CY, None)], 504)
    _stack(it, 68, t0 + 150, 'Bipolar II', [(50.2, EU, '50,2'), (37.0, DEP, '37,0'), (9.8, MAN, '9,8'), (0.2, RED, None),
                                            (2.8, CY, None)], 504)
    _legend(it, 158, t0 + 174, [('eutimia', EU), ('depresión', DEP), ('hipomanía', MAN), ('manía', RED), ('ciclación', CY)])
    para(it, 68, t0 + 200, 'Manía: 1,0 % y 0,2 % de los días; ciclación: 3,7 % y 2,8 %. Razón de días deprimidos a días elevados: '
         '2,9 en el bipolar I y 3,8 en el II. Con valoración semanal del clínico (P01, p. ' + str(pg_old(67)) + ') la razón del '
         'tipo II era de 37 a 1: la cifra depende de quién puntúa y de si cuentan los síntomas hipomaníacos leves.', 504,
         size=9.2, lead=12.2, color=INK)
    yy = t0 + 270
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    it.append(text(68, yy + 22, 'Jorvi Bipolar Study: 160 pacientes seguidos 18 meses (P511, 2008)', 'Roboto-Medium', 10.0, NAVY))
    y = _pairs(it, 68, yy + 52, [
        ('Tiempo con cualquier episodio', 47.5, 37.7, '47,5 %', '37,7 %'),
        ('Tiempo en estados depresivos', 58.0, 41.7, '58,0 %', '41,7 %'),
        ('Pacientes con alguna fase depresiva', 61.7, 48.6, '61,7 %', '48,6 %'),
    ], 504, 210, pitch=34)
    _legend(it, 68, y, [('bipolar II', MAN), ('bipolar I', GRAY)])
    para(it, 68, y + 20, 'Fases depresivas por paciente: 1,69 frente a 1,11. El tipo de fase índice predijo con fuerza la '
         'evolución y puede confundir la comparación entre tipos.', 504, size=9.0, lead=11.8, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Tres cortes fechados y un sustrato', accent=PURPLE)
    rows = [
        ('2000', NAVY, 'P06', 'Revisión de Akiskal: hipomanías de uno a tres días, estados mixtos en el 40 % a lo largo de la vida y '
         'un espectro que abarca del 30 al 55 % de las depresiones mayores.'),
        ('2001', DEP, 'P468', 'Benazzi, 217 bipolares II ambulatorios: el 77,8 % había tenido más de tres episodios depresivos; inicio '
         'precoz y tendencia a la cronicidad.'),
        ('2008', OCHRE, 'P507', 'Grupo de la ISBD: categoría válida y fiable, infradiagnosticada; critica los 4 días de duración y '
         'la exclusión de las hipomanías inducidas por antidepresivos.'),
        ('2020', MAN, 'P509', 'BipoläR, 4.806 bipolares I y 3.960 II: el tipo II tiene más depresiones, más intentos y más '
         'comorbilidad; el tipo I, más ingresos, más euforia y más carga metabólica.'),
        ('2025', PURPLE, 'P118', 'Revisión de Berk: síntomas depresivos frente a hipomaníacos en razón de 39 a 1 (fuente primaria: P892, 2003) '
         'y suicidio consumado al menos igual que en el bipolar I.'),
    ]
    b = t0 + 58
    for yr, col, ref, s in rows:
        chip(it, 619, b, yr, col, size=9.4)
        it.append(text(1123 - sw(ref, 'Roboto-Medium', 9.0), b, ref, 'Roboto-Medium', 9.0, TEAL))
        nl = len(wrap(s, 'Roboto-Regular', 9.2, 390))
        para(it, 672, b, s, 390, size=9.2, lead=12.2, color=INK)
        b += max(28, 12.2 * nl + 14)
    it.append(line_top(619, b - 4, 1123, b - 4, stroke=LINE, lw=0.6))
    para(it, 619, b + 16, 'Sustrato (P541, 2013): en la anticipación de una recompensa, el estriado ventral se activó más en 15 '
         'bipolares II eutímicos que en 17 bipolares I y 20 controles, y el putamen izquierdo fue mayor en el tipo II. Los autores '
         'lo proponen como posible biomarcador; es un estudio pequeño sin replicar.', 504, size=9.2, lead=12.2, color=GRAY)
    card_row(it, [
        dict(title='El tipo II no es el leve', pill='E · P509, P511', body=[
            'En los dos estudios, el bipolar II pasa más tiempo enfermo y deprimido y tiene más intentos; el bipolar I ingresa más. '
            'Gravedad del episodio y carga del curso son dimensiones distintas.']),
        dict(title='Medir el tiempo', pill='I', body=[
            'La autoevaluación diaria registra hipomanías breves que la entrevista semanal pierde, y la razón entre polos baja de '
            '37 a 1 hasta casi 4 a 1. Conviene fechar y nombrar el método al citar estas razones.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'La depresión domina el tiempo en ambos tipos. Ante un bipolar II, la pregunta útil no es si la hipomanía fue grave, '
            'sino cuántas fases depresivas lleva y cuánto duran los intervalos.'])],
        616, X3, where='poltime', bsize=10.6, lead=14.8)
    return it


# ================================================================== CICLACIÓN · concepto, tratamiento y estación
def rcseason(n, part):
    it = new_page('Ciclación rápida y estación: concepto, tratamiento y fenotipos', 'PARTE %s  ·  CURSO · CICLACIÓN II' % part,
                  tag_ok(f'E · P11 (2008), P473 (2016), P474 (2002), P475 (2026), P525 (2025), P537 (2020) | E · P149 (2000), opinión '
                         f'P524 (2009) | H · P523 (2004) | relación con pp. {pg_new("rapidcyc")} y {pg_new("seasonal")}'), n)
    subtitle(it, 'La ciclación rápida es frecuente y transitoria; casi la mitad de los pacientes describe un patrón estacional que se '
                 'asocia a otro fenotipo y a otra respuesta.')
    t0, t1 = 128.0, 606.0
    panel(it, 50, t0, 590, t1, 'Concepto y tratamiento', accent=PURPLE)
    para(it, 68, t0 + 56, 'De Falret a la definición de Dunner y Fieve (1974) y al especificador DSM-IV (1994): cuatro o más '
         'episodios en un año (P523, 2004). En consultas especializadas cicla rápido entre el 12 y el 24 % de los pacientes; '
         'el fenómeno suele ser transitorio y los autores defienden verlo como un continuo, sin abandonar la definición DSM-IV '
         '(P11, 2008).', 504, size=9.4, lead=12.6, color=INK)
    yy = t0 + 150
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    it.append(text(68, yy + 22, 'Venlafaxina frente a litio en la depresión bipolar II (P473, 2016)', 'Roboto-Medium', 10.0, NAVY))
    para(it, 68, yy + 40, '129 pacientes aleatorizados 12 semanas; 59 respondedores siguieron 6 meses. Ciclar rápido no modificó '
         'la respuesta ni la recaída, pero se asoció a más hipomanía en la continuación (p = 0,005):', 504, size=9.2, lead=12.2,
         color=INK)
    y = bars(it, 68, yy + 96, [('Venlafaxina · cicladores', 17.6, MAN, '17,6 %'), ('Litio · cicladores', 42.9, GRAY, '42,9 %')],
             50.0, 504, 170, pitch=24, lsize=9.6, h=10)
    para(it, 68, y + 2, 'La diferencia entre fármacos no fue significativa (p = 0,31): los grupos eran muy pequeños.', 504,
         size=9.0, lead=11.8, color=GRAY)
    yy = y + 30
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    it.append(text(68, yy + 22, 'El debate del litio en la ciclación', 'Roboto-Medium', 10.0, NAVY))
    para(it, 68, yy + 40, 'Estudio abierto de un año con 14 pacientes (P149, 2000): con litio, 4 de 7 tuvieron cuatro o más '
         'episodios; con lamotrigina, 1 de 7. En contra, Muzina (P524, 2009) defiende el litio como primera línea también aquí, '
         'por su efecto antisuicida; es un artículo de opinión con conflictos declarados. Quetiapina añadida, serie abierta de 14 '
         'cicladores (P474, 2002): mejoró la impresión global (−1,8) y la manía, no la depresión; sedación en el 43 %.', 504,
         size=9.2, lead=12.2, color=INK)
    panel(it, 601, t0, 1141, t1, 'Estacionalidad en 1.702 pacientes de la Clínica Mayo (P475, 2026)', accent=OCHRE)
    para(it, 619, t0 + 56, 'El 44,6 % refirió algún patrón estacional. Asociaciones con cada patrón (odds ratio):', 504,
         size=9.6, lead=12.6, color=INK)
    logdots(it, 619, 1100, t0 + 102, [
        ('Estacionalidad · bipolar I frente a II', 1.29, MAN, 'OR 1,29'),
        ('Estacionalidad · inicio precoz', 1.29, MAN, 'OR 1,29'),
        ('(Hipo)manía en primavera-verano · ciclación rápida', 0.36, TEAL, 'OR 0,36'),
        ('Patrón equinoccial · psicosis', 1.76, MAN, 'OR 1,76'),
    ], 0.25, 4.0, (0.25, 0.5, 1, 2, 4), 270, pitch=30, lsize=9.4)
    para(it, 619, t0 + 254, 'La depresión de otoño e invierno se asoció a peor respuesta al litio (β −0,82) y al conjunto de '
         'los eutimizantes (β −0,69). Los patrones son autorreferidos y retrospectivos; la tabla no permite separar la estación '
         'de la luz, el sueño o la actividad.', 504, size=9.2, lead=12.2, color=GRAY)
    yy = t0 + 330
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    it.append(text(619, yy + 22, 'Adversidad infantil y desencadenantes', 'Roboto-Medium', 10.0, NAVY))
    para(it, 619, yy + 40, 'Metaanálisis de 36 estudios transversales y 8.431 participantes (P525, 2025): la adversidad infantil '
         'se asoció a ciclación rápida, OR 1,39 (IC 95 % 1,14–1,70), y a labilidad afectiva (r = 0,09). No hay estudios '
         'prospectivos y la calidad fue baja.', 504, size=9.2, lead=12.2, color=INK)
    para(it, 619, yy + 98, 'Cohorte sueca de 204 pacientes (P537, 2020): el 44 % refería desencadenantes de la manía o la '
         'hipomanía (sueño, trabajo o familia, medicación, drogas). A los siete años no tenían más episodios que el resto.', 504,
         size=9.2, lead=12.2, color=INK)
    card_row(it, [
        dict(title='Antes de etiquetar', pill='E · P11', body=[
            'La ciclación rápida es un estado del curso más que un subtipo estable. Conviene revisar antidepresivos, tiroides, '
            'consumo y sueño, y fechar el periodo en que se cuentan los episodios.']),
        dict(title='Estación como especificador', pill='E · P475', body=[
            'Hoy el especificador estacional del DSM se basa en la depresión. Los datos de 2026 sugieren registrar también la '
            'estación de la manía y el patrón equinoccial, que se asocian a otros fenotipos.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Ningún ensayo controlado decide entre litio y lamotrigina en la ciclación. Los datos son abiertos, pequeños o de '
            'opinión, y deben presentarse con su fecha y su diseño.'])],
        618, X3, where='rcseason', bsize=10.6, lead=14.8)
    return it


# ================================================================== IMPULSIVIDAD · rasgo, endofenotipo y agresión
def impulsud(n, part):
    it = new_page('Impulsividad rasgo: del bipolar a la agresión y el consumo', 'PARTE %s  ·  MODULADORES · IMPULSIVIDAD' % part,
                  tag_ok(f'E · P476 (2009), P477 (2010), P479 (2006), P531 (2004), P532 (2012) | H · P478 (2010) | relación con '
                         f'pp. {pg_old(96)}, {pg_old(97)} y {pg_old(105)}'), n)
    subtitle(it, 'La impulsividad rasgo está elevada entre episodios, aparece en hermanos sanos y se suma a la del consumo; marca '
                 'un curso más grave.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 590, t1, 'Escala de Barratt (BIS-11) fuera del episodio', accent=MAN)
    rows = [
        ('2004', 'P531', 'Interepisodio, con y sin consumo: la impulsividad rasgo se suma en el bipolar y en el abuso de sustancias. '
         'La impulsividad conductual de laboratorio solo está elevada entre episodios si hay consumo, y entonces se parece a la de '
         'un maníaco sin consumo.'),
        ('2009', 'P476', '114 bipolares frente a 71 controles: puntuación más alta en todas las subescalas, asociada a inicio precoz, '
         'más episodios e intentos de suicidio.'),
        ('2010', 'P477', '61 bipolares, 34 antisociales, 24 con ambos y 78 controles: tamaño del efecto de 1,45 en el bipolar frente a '
         '0,5–0,8 en el antisocial. Con ambos, más intentos y más episodios.'),
        ('2012', 'P532', '54 bipolares I eutímicos, 57 hermanos sanos y 49 controles: los hermanos puntúan alto en la escala total, '
         'la motora y la de no planificación. La puntuación total se asoció a peor funcionamiento (β = −0,32).'),
    ]
    b = t0 + 58
    for yr, ref, s in rows:
        chip(it, 68, b, yr, MAN, size=9.4)
        it.append(text(572 - sw(ref, 'Roboto-Medium', 9.0), b, ref, 'Roboto-Medium', 9.0, TEAL))
        nl = len(wrap(s, 'Roboto-Regular', 9.4, 400))
        para(it, 122, b, s, 400, size=9.4, lead=12.6, color=INK)
        b += 12.6 * nl + 18
    para(it, 68, b + 6, 'I · Que los hermanos sanos puntúen alto apoya la impulsividad como endofenotipo: un rasgo familiar, '
         'presente fuera del episodio, que no depende del estado.', 504, size=9.2, lead=12.2, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Agresión y sustancias en 146 bipolares (P479, 2006)', accent=PURPLE)
    para(it, 619, t0 + 56, 'El trastorno por uso de sustancias se asoció a:', 504, size=9.6, lead=12.6, color=INK)
    for k, s in enumerate(('sexo masculino', 'agresividad a lo largo de la vida', 'trastorno de personalidad del grupo B',
                           'intentos de suicidio', 'inicio precoz del trastorno del ánimo')):
        dot(it, 626, t0 + 82 + 20 * k, 3.0, PURPLE)
        it.append(text(636, t0 + 86 + 20 * k, s, 'Roboto-Regular', 9.6, INK))
    para(it, 619, t0 + 196, 'En la mayoría, el primer episodio afectivo fue depresivo y precedió al consumo, lo que va contra la '
         'idea de que el consumo inicie el trastorno.', 504, size=9.2, lead=12.2, color=INK)
    yy = t0 + 244
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    it.append(text(619, yy + 22, 'H · Mecanismos compartidos (P478, 2010)', 'Roboto-Medium', 10.0, NAVY))
    para(it, 619, yy + 40, 'La revisión de Swann sitúa al bipolar como el trastorno del eje I con más comorbilidad por consumo y '
         'propone tres mecanismos comunes: impulsividad, sensibilidad a la recompensa y sensibilización conductual. El consumo '
         'empeoraría el curso por esta misma vía, además de por sus efectos directos.', 504, size=9.2, lead=12.2, color=INK)
    para(it, 619, yy + 118, 'I · La impulsividad rasgo une el bipolar, la agresión, el intento de suicidio y el consumo. En la '
         'consulta conviene medirla fuera del episodio y no atribuirla solo al consumo activo.', 504, size=9.2, lead=12.2,
         color=GRAY)
    card_row(it, [
        dict(title='Lo que mide la BIS-11', pill='E', body=[
            'Tres dimensiones: atencional (cambios rápidos de foco), motora (actuar sin pensar) y de no planificación (no pesar las '
            'consecuencias). Es un autoinforme y refleja el rasgo, no la conducta del día.']),
        dict(title='Antisocial y bipolar', pill='E · P477', body=[
            'La impulsividad del bipolar superó a la del antisocial. Con ambos diagnósticos, la gravedad se sumó: más intentos y '
            'más episodios que con cualquiera de los dos por separado.']),
        dict(title='Relación con el chemsex', pill='I', body=[
            'En el consumo sexualizado se suman la impulsividad rasgo y la búsqueda de recompensa. Las cifras de esta lámina son de '
            '2004–2012 y no se trasladan sin más a las sustancias actuales (p. ' + str(pg_old(95)) + ').'])],
        612, X3, where='impulsud', bsize=10.6, lead=14.8)
    return it


# ================================================================== SUSTANCIAS · cifras basales, sobrediagnóstico y ensayos
def sudbp(n, part):
    it = new_page('Sustancias en el bipolar: cifras basales y riesgo de sobrediagnóstico', 'PARTE %s  ·  MODULADORES · SUSTANCIAS' % part,
                  tag_ok(f'E · P529 (2001), P530 (2000), P480 (2007), P481 (2002), P482 (2004) | I · cifras históricas de EE. UU. y '
                         f'Dinamarca | relación con pp. {pg_old(95)}, {pg_old(96)} y {pg_new("impulsud")}'), n)
    subtitle(it, 'Hacia 2000, seis de cada diez bipolares ingresados habían abusado de sustancias; y menos de la mitad de los '
                 'consumidores con diagnóstico bipolar lo confirmaba en una entrevista estructurada.')
    t0, t1 = 128.0, 590.0
    panel(it, 50, t0, 590, t1, 'Abuso o dependencia a lo largo de la vida, 2000–2001', accent=MAN)
    y = bars(it, 68, t0 + 72, [
        ('Ingresados por manía o mixto · alcohol (P529)', 48.5, MAN, '48,5 %'),
        ('Ingresados por manía o mixto · drogas (P529)', 43.9, MAN, '43,9 %'),
        ('Ingresados · cualquier sustancia (P529)', 60.0, MAN, '≈ 60 %'),
        ('Registro voluntario · bipolar I, n = 71 (P530)', 57.8, OCHRE, '57,8 %'),
        ('Registro voluntario · bipolar II, n = 18 (P530)', 39.0, OCHRE, '≈ 39 %'),
    ], 70.0, 504, 270, pitch=30, lsize=9.4, h=11)
    para(it, 68, y + 6, 'P529: 392 ingresados en Carolina del Norte; más abuso en varones, sin diferencias entre manía pura y '
         'mixta, menos consumo activo en cohortes mayores y más ingresos con consumo. P530: el alcohol fue la sustancia más '
         'frecuente; el grupo bipolar II es muy pequeño.', 504, size=9.2, lead=12.2, color=INK)
    para(it, 68, y + 70, 'Son cifras basales históricas y estadounidenses. No describen el consumo actual ni las sustancias '
         'emergentes, que se tratan en la p. ' + str(pg_old(95)) + '.', 504, size=9.2, lead=12.2, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Diagnóstico y tratamiento con consumo', accent=PURPLE)
    it.append(text(619, t0 + 58, '¿Se sobrediagnostica? (P480, 2007)', 'Roboto-Medium', 10.0, NAVY))
    it.append(text(619, t0 + 96, '9 de 21', 'Roboto-Bold', 22.0, PURPLE))
    para(it, 730, t0 + 82, 'consumidores en tratamiento con diagnóstico previo de bipolar cumplían criterios en la SCID (42,9 %): 7 '
         'bipolar II y 2 bipolar I.', 390, size=9.4, lead=12.6, color=INK)
    para(it, 619, t0 + 124, 'Muestra mínima; sugiere que la intoxicación y la abstinencia se confunden con episodios. Conviene '
         'fechar los síntomas respecto al consumo antes de diagnosticar.', 504, size=9.2, lead=12.2, color=GRAY)
    yy = t0 + 172
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    it.append(text(619, yy + 22, 'Quetiapina con dependencia de cocaína (P481, 2002)', 'Roboto-Medium', 10.0, NAVY))
    para(it, 619, yy + 40, 'Estudio abierto de 12 semanas con 17 pacientes: mejoraron los síntomas afectivos y el deseo de consumo; '
         'los controles de orina no cambiaron. Sin grupo control.', 504, size=9.2, lead=12.2, color=INK)
    yy += 100
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    it.append(text(619, yy + 22, 'Sexo y consumo en el registro danés (P482, 2004)', 'Roboto-Medium', 10.0, NAVY))
    para(it, 619, yy + 40, '682 ambulatorios y 1.037 ingresados en su primer contacto (1994–2002): pocas diferencias por sexo en '
         'polaridad o psicosis; más consumo en los varones ambulatorios y más episodios mixtos en las mujeres ingresadas.', 504,
         size=9.2, lead=12.2, color=INK)
    card_row(it, [
        dict(title='Consumo y curso', pill='E · P529', body=[
            'Con abuso a lo largo de la vida hubo más hospitalizaciones. El abuso disminuye con la edad, pero sigue presente en '
            'proporciones clínicamente relevantes en los mayores.']),
        dict(title='Cuándo confirmar el diagnóstico', pill='E · P480', body=[
            'Con consumo activo, una entrevista estructurada y los periodos de abstinencia ayudan a separar el episodio afectivo '
            'del efecto de la sustancia.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'La comorbilidad es alta y los ensayos son abiertos y pequeños. Faltan cifras recientes para las sustancias '
            'emergentes y para el chemsex, que el atlas trata aparte.'])],
        602, X3, where='sudbp', bsize=10.6, lead=14.8)
    return it


# ================================================================== EUTIMIZANTES · lamotrigina y definición
def ltgstab(n, part):
    it = new_page('Lamotrigina y anticonvulsivos: qué es un eutimizante', 'PARTE %s  ·  FÁRMACOS · EUTIMIZANTES' % part,
                  tag_ok(f'E · P483 (2024), P484 (2005), P485 (1999), P489 (2004), P544 (2024) | E · opinión P486 (2001), P487 (2010), '
                         f'P488 (2005), P522 (2004) | relación con pp. {pg_old(135)} y {pg_old(130)}'), n)
    subtitle(it, 'En 2024, la lamotrigina añadida mejora poco la depresión bipolar y previene algo frente al placebo, sin superar al '
                 'litio; «eutimizante» sigue sin una definición aceptada.')
    t0, t1 = 128.0, 590.0
    panel(it, 50, t0, 600, t1, 'Metaanálisis de Haenen, 2024 (P483): 20 ensayos y 20 cohortes', accent=TEAL)
    para(it, 68, t0 + 56, '1.166 pacientes en ensayos aleatorizados y 11.141 en cohortes. Diferencia de medias estandarizada '
         '(DME) en la depresión aguda:', 514, size=9.6, lead=12.6, color=INK)
    y = _lin(it, 68, 560, t0 + 112, [
        ('Añadida frente a placebo', -0.30, -0.51, -0.10, TEAL, 'DME −0,30 (−0,51 a −0,10)'),
        ('Frente a fármaco activo', -0.28, -1.06, 0.50, GRAY, 'DME −0,28 (−1,06 a 0,50)'),
    ], -1.2, 1.0, (-1.0, -0.5, 0, 0.5, 1.0), 0, 150, pitch=34, unit='favorece a la lamotrigina ←   DME   → favorece al comparador')
    para(it, 68, y + 10, 'Mantenimiento: riesgo relativo de recaída o recurrencia (escala lineal):', 514, size=9.6, lead=12.6,
         color=INK)
    y = _lin(it, 68, 560, y + 50, [
        ('Frente a placebo', 0.84, 0.71, 0.99, TEAL, 'RR 0,84 (0,71–0,99)'),
        ('Frente a litio', 1.06, 0.89, 1.25, GRAY, 'RR 1,06 (0,89–1,25)'),
    ], 0.6, 1.4, (0.6, 0.8, 1.0, 1.2, 1.4), 1.0, 150, pitch=34)
    para(it, 68, y - 4, 'El efecto agudo es pequeño y solo frente a placebo; en la prevención, la ventaja frente a placebo roza el '
         'límite y no hay diferencia con el litio.', 514, size=9.2, lead=12.2, color=GRAY)
    panel(it, 611, t0, 1141, t1, 'Qué se llama eutimizante: tres definiciones', accent=PURPLE)
    defs = [
        ('Amplia', OCHRE, 'Eficaz en una de las tres fases (manía aguda, depresión aguda, prevención) sin provocar viraje ni '
         'empeorar el episodio. Fusiona las propuestas de Bowden y Sachs.'),
        ('Estricta', MAN, 'Bimodal (Calabrese): antimaníaco y antidepresivo a la vez.'),
        ('Ghaemi, 2001', PURPLE, 'Eficaz en dos de las tres fases. Con este criterio, el litio es eutimizante claro; carbamazepina y '
         'valproato, probables. La FDA no aprueba «eutimizantes», sino tratamientos de fase.'),
    ]
    b = t0 + 60
    for lab, col, s in defs:
        chip(it, 629, b, lab, col, size=9.4)
        nl = len(wrap(s, 'Roboto-Regular', 9.4, 380))
        para(it, 742, b, s, 380, size=9.4, lead=12.6, color=INK)
        b += max(30, 12.6 * nl + 16)
    para(it, 629, b + 4, 'P486 (2001) es opinión de experto. Vieta (P488, 2005) propone una definición operativa (útil en una fase '
         'sin empeorar otra) y presenta la quetiapina como bimodal; Safer (P487, 2010) concluye que «oscilación del ánimo» y '
         '«eutimizante» son términos inespecíficos.', 494, size=9.2, lead=12.2, color=GRAY)
    yy = b + 78
    it.append(line_top(629, yy, 1123, yy, stroke=LINE, lw=0.6))
    para(it, 629, yy + 20, 'Anticonvulsivos en 2005 (P484): carbamazepina y valproato tratan la manía aguda; la lamotrigina se '
         'prefiere en la depresión y en la ciclación rápida del bipolar II y previene más la depresión que la manía; la gabapentina '
         'no es eficaz. Mitchell (P485, 1999) ya distinguía entre los eutimizantes probados y los «putativos».', 494, size=9.2,
         lead=12.2, color=INK)
    card_row(it, [
        dict(title='Combinar con quetiapina', pill='E · P489', body=[
            'Estudio abierto de 4 semanas con 18 pacientes agudos (2004): quetiapina añadida a un eutimizante. Sin grupo control; '
            'sirve como dato histórico del paso a la combinación.']),
        dict(title='Cariprazina en el espectro psicótico', pill='E · P544', body=[
            'Metaanálisis en red de 12 ensayos con 6.477 pacientes (2024): frente a placebo, MADRS −1,78 (IC 95 % −2,54 a −1,02) '
            'e YMRS −5,72 (−6,95 a −4,49). Mezcla esquizofrenia y bipolar.']),
        dict(title='La lamotrigina en 2004 y en 2024', pill='E · P522, P483', body=[
            'En 2004 se presentaba como la respuesta a una necesidad no cubierta en la depresión bipolar. Veinte años después, el '
            'metaanálisis le atribuye un efecto pequeño.'])],
        602, X3, where='ltgstab', bsize=10.6, lead=14.8)
    return it


# ================================================================== LITIO · mortalidad, suicidio y riñón
def limort(n, part):
    it = new_page('Litio: mortalidad, suicidio, prevención y riñón', 'PARTE %s  ·  RIESGO · LITIO' % part,
                  tag_ok(f'E · P490 (2023), P491 (2025), P492 (2018), P493 (2000), P496 (2026) | E · revisiones P494 (2003), P495 '
                         f'(2002) | relación con pp. {pg_old(163)}, {pg_old(164)} y {pg_old(165)}'), n)
    subtitle(it, 'En la cohorte taiwanesa de 2000–2016, el litio se asoció a menos de la mitad de mortalidad total, por suicidio y '
                 'natural; los datos son observacionales.')
    t0, t1 = 128.0, 490.0
    panel(it, 50, t0, 590, t1, 'Taiwán, 2000–2016: 25.787 pacientes y 4.000 muertes (P490, 2023)', accent=TEAL)
    para(it, 68, t0 + 56, 'Mortalidad estandarizada frente a la población: total 5,26; suicidio 26,02; natural 4,68. Hazard ratio '
         'ajustado con tratamiento frente a sin él:', 504, size=9.6, lead=12.6, color=INK)
    y = logdots(it, 68, 560, t0 + 108, [
        ('Cualquier eutimizante · total', 0.58, GRAY, '0,58'),
        ('Cualquier eutimizante · suicidio', 0.60, GRAY, '0,60'),
        ('Cualquier eutimizante · natural', 0.55, GRAY, '0,55'),
        ('Litio · total', 0.38, TEAL, '0,38'),
        ('Litio · suicidio', 0.39, TEAL, '0,39'),
        ('Litio · natural', 0.37, TEAL, '0,37'),
    ], 0.25, 1.5, (0.25, 0.5, 1.0, 1.5), 210, pitch=26, lsize=9.6)
    para(it, 68, y + 24, '760 suicidios y 2.947 muertes naturales. Cohorte de registro: el ajuste no elimina la indicación ni la '
         'adherencia como factores de confusión.', 504, size=9.2, lead=12.2, color=GRAY)
    panel(it, 601, t0, 1141, t1, 'Prevención: antes y durante el litio (P491, 2025)', accent=MAN)
    para(it, 619, t0 + 56, '296 ambulatorios de Roma (171 bipolares), 12 meses sin litio frente a 12 meses con él; litemia media '
         '0,71 mEq/L con 605 mg/día. Reducción relativa:', 504, size=9.6, lead=12.6, color=INK)
    y = bars(it, 619, t0 + 104, [('Recurrencias', 3.12, MAN, '÷ 3,12'), ('Ideación suicida', 4.78, MAN, '÷ 4,78'),
                                 ('Intentos de suicidio', 6.54, MAN, '÷ 6,54')], 8.0, 504, 170, pitch=26, lsize=9.8, h=11,
             suffix='')
    para(it, 619, y + 4, 'En los bipolares, los intentos pasaron del 21,6 % al 2,9 %. Diseño espejo sin grupo control: la '
         'regresión a la media y el seguimiento más estrecho pueden explicar parte del efecto.', 504, size=9.2, lead=12.2,
         color=GRAY)
    yy = y + 58
    it.append(line_top(619, yy, 1123, yy, stroke=LINE, lw=0.6))
    para(it, 619, yy + 20, 'Observacionales (P492, 2018): el litio en monoterapia superó a otros eutimizantes en 8 de 9 estudios '
         '(menos de 14.000 pacientes); con combinaciones, los resultados fueron mixtos (4 estudios, más de 4.000). Manía previa '
         '(P493, 2000): con cuatro o más depresiones o doce o más manías previas, el litio no superó al placebo; el valproato no se '
         'vio afectado.', 504, size=9.2, lead=12.2, color=INK)
    card_row(it, [
        dict(title='Riñón: agonistas GLP-1', pill='E · P496', body=[
            'TriNetX, 452 pares con diabetes tipo 2 y litio, 24 meses (2026): eventos renales 23,5 % frente a 44,7 %; RR 0,53 '
            '(0,30–0,91), HR 0,45 (0,23–0,85). Observacional; hipótesis para ensayos.']),
        dict(title='Dos revisiones fechadas', pill='E · P494, P495', body=[
            'Maj (2003): el litio es antimaníaco y antisuicida, conserva el efecto profiláctico y lo limitan los abandonos y la '
            'recaída al retirarlo. Rihmer (2002): el riesgo suicida es máximo en el bipolar II.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Los datos de mortalidad y suicidio apuntan en la misma dirección que los ensayos, pero son observacionales. La '
            'función renal y la adherencia condicionan el beneficio real.'])],
        502, X3, where='limort', bsize=10.6, lead=14.8)
    return it


# ================================================================== PERSONALIDAD · desarrollo, eje II y fármacos
def bpdrx(n, part):
    it = new_page('Personalidad y límite: desarrollo, eje II y fármacos', 'PARTE %s  ·  DIFERENCIAL · LÍMITE IV' % part,
                  tag_ok(f'E · P497 (2022), P498 (2022), P499 (2025), P500 (2004), P526 (2004), P527 (2003) | H · P528 (2006) | '
                         f'relación con pp. {pg_new("bpdcourse")}, {pg_old(51)} y {pg_old(12)}'), n)
    subtitle(it, 'Bipolar y límite comparten factores de riesgo desde la infancia; la comorbilidad con el eje II va del 29 al 62 % '
                 'según el método, y ningún fármaco ha demostrado eficacia sobre el núcleo del límite.')
    t0, t1 = 128.0, 600.0
    panel(it, 50, t0, 590, t1, 'Desarrollo común en jóvenes (P497, 2022)', accent=PURPLE)
    para(it, 68, t0 + 56, 'Metarrevisión de 22 revisiones sistemáticas que reúnen 249 estudios prospectivos. Factores de riesgo '
         'compartidos por el bipolar y el límite:', 504, size=9.6, lead=12.6, color=INK)
    risk = ['historia familiar', 'inestabilidad afectiva', 'TDAH', 'ansiedad', 'depresión', 'alteración del sueño', 'consumo',
            'síntomas psicóticos', 'suicidalidad', 'adversidad infantil', 'temperamento']
    x, b = 68, t0 + 106
    for r in risk:
        w = sw(r, 'Roboto-Regular', 9.4) + 14
        if x + w > 572:
            x, b = 68, b + 26
        chip(it, x, b, r, PURPLE, size=9.4)
        x += w + 8
    para(it, 68, b + 30, 'La revisión no separa qué factores son específicos de cada trastorno; los compartidos explican parte '
         'de la comorbilidad y de los errores diagnósticos en la adolescencia.', 504, size=9.2, lead=12.2, color=GRAY)
    yy = b + 76
    it.append(line_top(68, yy, 572, yy, stroke=LINE, lw=0.6))
    it.append(text(68, yy + 22, 'Eje II en el bipolar: el método decide la cifra', 'Roboto-Medium', 10.0, NAVY))
    y = bars(it, 68, yy + 52, [('74 bipolares I en remisión, SCID-II (P526, 2004)', 62.0, MAN, '62 %'),
                               ('52 bipolares en remisión, PDE (P527, 2003)', 28.8, GRAY, '28,8 %')],
             70.0, 504, 270, pitch=26, lsize=9.4, h=11)
    para(it, 68, y + 4, 'P526: grupo C 48,6 %, A 25,7 %, B 20,3 %; los comórbidos tenían más episodios e intentos. P527: más B y C '
         'que A, y más síntomas residuales aun en remisión. Parker (P500, 2004): los rasgos del bipolar dependen del grupo de '
         'comparación elegido (39 bipolares frente a 159 unipolares).', 504, size=9.0, lead=11.8, color=INK)
    panel(it, 601, t0, 1141, t1, 'Brexpiprazol en el límite: dos ensayos', accent=MAN)
    para(it, 619, t0 + 56, 'Grant 2022 (P498): 80 pacientes, 12 semanas, 1→2 mg. La interacción en la ZAN-BPD fue significativa '
         '(p = 0,0031), pero solo por la semana 12; los resultados secundarios no lo fueron y hubo muchos abandonos.', 504,
         size=9.4, lead=12.6, color=INK)
    para(it, 619, t0 + 124, 'Rothman 2025 (P499): fase 2, 324 aleatorizados y 110 analizados por grupo. El objetivo principal no se '
         'alcanzó:', 504, size=9.4, lead=12.6, color=INK)
    y = _lin(it, 619, 1100, t0 + 182, [
        ('Diferencia en la ZAN-BPD', -1.02, -2.75, 0.70, MAN, '−1,02 (−2,75 a 0,70); p = 0,24'),
    ], -3.0, 1.0, (-3, -2, -1, 0, 1), 0, 150, pitch=30)
    y = bars(it, 619, y + 20, [('Acatisia · brexpiprazol', 14.0, MAN, '14,0 %'), ('Acatisia · placebo', 1.2, GRAY, '1,2 %')],
             20.0, 504, 170, pitch=24, lsize=9.6, h=10)
    para(it, 619, y + 4, 'Extensión abierta con 199 pacientes. El balance de 2022–2025 no apoya un antipsicótico como tratamiento '
         'del núcleo del límite.', 504, size=9.2, lead=12.2, color=GRAY)
    card_row(it, [
        dict(title='Personalidad como endofenotipo', pill='H · P528', body=[
            'Revisión de 2006 con los criterios de Gottesman y Gould: ciertos rasgos son independientes del estado, heredables y '
            'frecuentes en familiares sanos, pero no consta que cosegreguen con la enfermedad.']),
        dict(title='Evaluar en remisión', pill='E · P527', body=[
            'Medido en remisión y con entrevista estructurada, menos de uno de cada tres bipolares cumple un trastorno de '
            'personalidad completo. En el episodio, el estado infla la cifra.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Ante una comorbilidad con el límite, la psicoterapia validada sigue siendo la base (p. ' + str(pg_new('bpdcourse')) +
            '). Los fármacos se orientan a los episodios bipolares, no al rasgo.'])],
        612, X3, where='bpdrx', bsize=10.6, lead=14.8)
    return it


NEW67 = [convyouth, poltime, rcseason, impulsud, sudbp, ltgstab, limort, bpdrx]
for _f in NEW67:   # las remisiones ya salen en numeración v4.0 (pg_new, pg_old): sin la reasignación de fix_page
    _f.nofix = True
PLACE = [
    ('6', 66, convyouth),
    ('6', 67, poltime),
    ('6', 'seasonal', rcseason),
    ('8', 97, impulsud),
    ('8', 'impulsud', sudbp),
    ('12', 135, ltgstab),
    ('16', 164, limort),
    ('5', 'ocdbp', bpdrx),
]
