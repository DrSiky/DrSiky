"""Atlas v4.75 · pronóstico y cognición, lote 2: trayectoria temprana y retraso diagnóstico (P1170–P1173).

Cuatro láminas en el cap. 7, tras los predictores tempranos de la morbilidad (serr17): la trayectoria del desarrollo en hijos
de padres bipolares (P1170, 2014), el metaanálisis de la duración del TB sin diagnosticar ni tratar (P1171, 2025), el TB sin
reconocer en la consulta psiquiátrica (P1172, 2008) y el glutamato prefrontal como predictor de la hipomanía en un diseño
RDoC (P1173, 2021).

A diferencia de las láminas con tabla, el panel derecho lleva una figura elegida según el dato: escalera de estadios con
línea de edades, gráfico de bosque de diferencias de medias y de OR, diagrama de flujo del cribado y barras divergentes de
correlación. Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
import math
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages43 import tag_ok, X3
from pages41 import panel, card_row, subtitle, para, ctext
from pages33 import arrow, dot
from pages34 import lforest
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import layout31 as L

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def _rel(src, a, b):
    return '%s | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (src, pg_new(a), pg_new(b))


def _lamf(n, part, title, rt, tag, sub, ficha_title, ficha, fig_title, fig, cards, where, fs=11.0):
    """Ficha a la izquierda y figura a toda la altura del panel derecho (524–1123)."""
    it = new_page(title, 'PARTE %s  ·  %s' % (part, rt), tag_ok(tag), n)
    subtitle(it, sub)
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 492, t1, ficha_title, accent=BLUE)
    _ficha(it, 68, 476, t0 + 52, ficha, fs=fs)
    panel(it, 506, t0, 1141, t1, fig_title, accent=PURPLE)
    yb = fig(it, 524, t0 + 52, 1123, t1 - 12)
    if yb and yb > t1 - 6:
        L.WARN.append('%s: la figura baja hasta %.0f' % (where, yb))
    card_row(it, cards, t1 + 16, X3, where=where, bsize=11.4, lead=15.8)
    return it


def _head(it, x, base, s):
    it.append(text(x, base, s, 'Roboto-Bold', 10.4, NAVY))


def _box(it, x0, t0, x1, t1, lines, fill=WHITE, stroke=NAVY, size=9.4, col=INK, lw=1.2):
    it.append(rect_top(x0, t0, x1, t1, 6, fill=fill, stroke=stroke, lw=lw))
    lead = size + 3.4
    b = (t0 + t1) / 2 - lead * (len(lines) - 1) / 2 + size * 0.36
    for k, s in enumerate(lines):
        ctext(it, (x0 + x1) / 2, b + k * lead, s, 'Roboto-Bold' if k == 0 else 'Roboto-Regular', size, col)


# ================================================================== Duffy et al. 2014, trayectoria del desarrollo
def _fig_duff(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Modelo progresivo: cada hijo avanza sin saltar estadios (mejor AIC)')
    st = [('Estadio 0', 'bien'), ('Estadio 1', 'ansiedad, sueño'), ('Estadio 2', 'adaptativo,', 'subafectivo'),
          ('Estadio 3', 'depresión', 'mayor'), ('Estadio 4', 'TB II o TB I')]
    cols = [GRAY, TEAL, OCHRE, BLUE, RED]
    w, gap, h, step = 106.0, 17.25, 56.0, 21.0
    top_last = t0 + 18
    prev = None
    for i, s in enumerate(st):
        bx0 = x0 + i * (w + gap)
        bt = top_last + (4 - i) * step
        _box(it, bx0, bt, bx0 + w, bt + h, list(s), fill=WHITE, stroke=cols[i], size=9.2, lw=1.8)
        if prev:
            arrow(it, prev[0] + 2, prev[1], bx0 - 3, bt + h / 2, color=GRAY, lw=1.2, head=6.0)
        prev = (bx0 + w, bt + h / 2)
    b = top_last + 4 * step + h + 18
    para(it, x0, b, 'En el esquema de los autores, los hijos de no respondedores al litio añaden en el estadio 1 los trastornos '
         'del neurodesarrollo (TDAH, del aprendizaje y rasgos del grupo A) y en el 4, la psicosis. Las transiciones no '
         'difirieron entre subgrupos (χ² 7,98; p 0,45).', x1 - x0, size=9.4, lead=12.6)
    b += 52
    _head(it, x0, b, 'Edad de cada hito (años)')
    a0, a1, lo, hi = x0 + 250, x1 - 52, 8.0, 22.0

    def X(v):
        return a0 + (v - lo) / (hi - lo) * (a1 - a0)
    rows = [('Ansiedad, alto riesgo (media)', 9.78, TEAL, '9,8'),
            ('Ansiedad, controles (media)', 13.85, GRAY, '13,9'),
            ('Primera (hipo)manía, nunca antes de', 15.5, OCHRE, '15,5'),
            ('Episodio índice, con TB (media)', 16.03, BLUE, '16,0'),
            ('Primer episodio activado (media)', 20.85, RED, '20,9')]
    b += 22
    ytop = b - 12
    for k, (lab, v, c, vs) in enumerate(rows):
        yb = b + k * 19
        it.append(text(x0, yb + 3.5, lab, 'Roboto-Regular', 9.6, INK))
        it.append(line_top(a0, yb, X(v), yb, stroke=LINE, lw=1.0, dash=[2, 2]))
        dot(it, X(v), yb, 5.0, c)
        it.append(text(X(v) + 9, yb + 3.5, vs, 'Roboto-Medium', 9.4, c))
    ybot = b + 4 * 19 + 10
    for t in (8, 10, 12, 14, 16, 18, 20, 22):
        it.append(line_top(X(t), ytop, X(t), ybot, stroke=LINE, lw=0.5))
        ctext(it, X(t), ybot + 12, str(t), 'Roboto-Regular', 8.8, GRAY)
    return ybot + 14


def duff14(n, part):
    _sync()
    return _lamf(
        n, part, 'Hijos de padres bipolares: la trayectoria del desarrollo (2014)', 'RIESGO · TRAYECTORIA',
        _rel('E · P1170 (cohorte prospectiva de hijos de padres con TB I, Ottawa y Halifax, hasta 16 años, 2014)',
             'berk14', 'duff24'),
        'En 229 hijos de padres con TB I, la enfermedad avanza por estadios: ansiedad y sueño en la infancia, depresión en la '
        'adolescencia y activación al final.',
        'Cohorte y hallazgos (P1170)',
        [('Cohorte', 'Hijos de padres con TB I confirmado: 229 de alto riesgo (96 de padres respondedores al litio y 133 de no '
                     'respondedores) y 86 controles; evaluación anual y diagnóstico DSM-IV por consenso ciego.'),
         ('Riesgo vital', 'Espectro bipolar 22,2 % frente a 0 (HR 20,89); depresión mayor 31,7 % frente a 3,3 % (HR 17,16); '
                          'ansiedad 23,3 % frente a 11,9 % (HR 2,20); sueño 20,8 % frente a 0; sustancias 30,4 % frente a 15,7 %.'),
         ('Inicio', 'De los 31 hijos con espectro bipolar, 26 (83,9 %) empezaron con una depresión. La ansiedad infantil '
                    'predijo un episodio afectivo mayor (HR 1,84); el sueño y el neurodesarrollo, no.'),
         ('Modelo', 'El modelo progresivo ajustó mejor que el que permite saltos y que el libre (AIC 2.094 frente a 2.247 y '
                    '2.299), sin diferencias entre hijos de respondedores y de no respondedores.'),
         ('Estado', 'Parcial: cohorte de alto riesgo con edades de entrada variables, parte retrospectiva y nivel '
                    'socioeconómico medio-alto (E4).', ESTADO['Parcial'])],
        'Estadios clínicos y edad de cada hito (P1170)', _fig_duff,
        [dict(title='Litio y psicosis', pill='E · P1170', body=[
            'Los cinco casos esquizoafectivos y todos los trastornos psicóticos aparecieron en hijos de no respondedores al '
            'litio. En los de respondedores, el curso episódico con remisión completa fue más probable (OR 8,37).']),
         dict(title='Infratratamiento', pill='E · P1170', body=[
            'Menos del 20 % de los episodios agudos se trató, y menos del 20 % de los intervalos transcurrió con un '
            'estabilizador. La edad de inicio y la polaridad del progenitor no predijeron las del hijo.']),
         dict(title='Lectura', pill='I', body=[
            'La secuencia de ansiedad, depresión y activación da contenido a los estadios 1 y 2 de la p. %d; la revisión de '
            '2024 de este programa está en la p. %d.' % (pg_new('berk14'), pg_new('duff24'))])],
        'duff14')


# ================================================================== Keramatian et al. 2025, metaanálisis de la DUBD
def _fig_kera(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Diferencia de medias estandarizada de la duración (IC 95 %)')
    rows = [('Inicio antes de los 18 años', 0.90, 0.46, 1.34, NAVY),
            ('Primer episodio depresivo', 0.37, 0.27, 0.48, NAVY),
            ('Intentos de suicidio', 0.26, 0.15, 0.38, NAVY),
            ('Trastornos de ansiedad', 0.21, 0.08, 0.35, NAVY),
            ('Trastorno por alcohol', 0.21, 0.02, 0.40, NAVY),
            ('Antecedente familiar de TB', 0.17, 0.07, 0.28, NAVY),
            ('Síntomas psicóticos', -0.29, -0.44, -0.14, RED),
            ('TB I', -0.35, -0.43, -0.27, RED)]
    fx0, fx1 = x0 + 186, x1 - 112
    base = t0 + 30
    pos = lforest(it, fx0, fx1, base, 21.0, rows, -0.6, 1.4, [-0.5, 0, 0.5, 1.0], zero=0.0, lsize=9.8)
    yb = base + 21.0 * 7 + 36
    arrow(it, pos(0) - 6, yb, pos(-0.5), yb, color=RED, lw=1.2, head=5.5)
    it.append(text(pos(-0.5), yb + 14, 'más corta', 'Roboto-Medium', 9.0, RED))
    arrow(it, pos(0) + 6, yb, pos(0.6), yb, color=NAVY, lw=1.2, head=5.5)
    it.append(text(pos(0.6) - sw('más larga', 'Roboto-Medium', 9.0), yb + 14, 'más larga', 'Roboto-Medium', 9.0, NAVY))
    b = yb + 36
    _head(it, x0, b, 'Demora de 2 años o más frente a menos: OR (IC 95 %)')
    rows2 = [('TB II', 2.00, 1.13, 3.54, OCHRE), ('Trastorno por sustancias', 1.58, 1.15, 2.16, OCHRE),
             ('Intentos de suicidio', 1.32, 0.81, 2.16, GRAY)]
    base2 = b + 28
    lforest(it, fx0, fx1, base2, 22.0, rows2, 0.5, 4.0, [0.5, 1, 2, 4], zero=1.0, log=True, lsize=9.8)
    return base2 + 22.0 * 2 + 26


def kera25(n, part):
    _sync()
    return _lamf(
        n, part, 'Duración del TB sin diagnosticar ni tratar: metaanálisis (2025)', 'RIESGO · TRAYECTORIA',
        _rel('E · P1171 (revisión sistemática y metaanálisis de 30 estudios, Vancouver, British Journal of Psychiatry, 2025)',
             'mant08', 'duff14'),
        'Entre el inicio y el diagnóstico o el tratamiento pasan de media 9,1 años; el inicio precoz y el primer episodio '
        'depresivo son lo que más los alarga.',
        'Revisión y cifras agrupadas (P1171)',
        [('Diseño', 'Revisión sistemática registrada en PROSPERO: 30 estudios en la revisión y 23 en los metaanálisis, de 37 a '
                    '3.896 pacientes; 17 europeos y solo 5 prospectivos.'),
         ('Duración', 'Media agrupada de 9,10 años (DE 4,21; 22 estudios, 5.942 pacientes). Edad de inicio, 27,1 años; primera '
                      'ayuda o tratamiento, a los 30,3. El 57,7 % empezó con una depresión.'),
         ('Calidad', 'Cinco estudios buenos, 16 aceptables y nueve malos. El inicio se definió como primer episodio, primeros '
                     'síntomas o primer contacto, y solo uno midió la manía no tratada.'),
         ('Desenlaces', 'Tras el diagnóstico, los resultados se contradicen: más recurrencias con más demora en dos de tres '
                        'estudios, y ninguna asociación con el funcionamiento en cinco.'),
         ('Estado', 'Parcial: metaanálisis de estudios observacionales heterogéneos, que no permite inferir causalidad (E2).',
          ESTADO['Parcial'])],
        'Factores asociados a una demora más larga o más corta (P1171)', _fig_kera,
        [dict(title='Demora larga', pill='E · P1171', body=[
            'Con 2 años o más de demora, el TB II (OR 2,00) y el trastorno por sustancias (OR 1,58) fueron más frecuentes. El OR '
            'del TB II pierde la significación al retirar un estudio; los ingresos no difirieron.']),
         dict(title='Por definición', pill='E · P1171', body=[
            'Los autores advierten que la demora mayor con un primer episodio depresivo es casi obligada, porque el diagnóstico '
            'exige manía o hipomanía. El alcohol pierde la significación al corregir el sesgo de publicación.']),
         dict(title='Lectura', pill='I', body=[
            'Los factores coinciden con los del TB sin reconocer en Finlandia (p. %d) y con el inicio depresivo de los hijos '
            'de padres bipolares (p. %d).' % (pg_new('mant08'), pg_new('duff14'))])],
        'kera25')


# ================================================================== Mantere et al. 2008, TB no reconocido (Jorvi)
def _fig_mant(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Del cribado a la entrevista estructurada (estudio Jorvi)')
    mid = t0 + 70
    _box(it, x0, mid - 30, x0 + 104, mid + 30, ['1.630', 'pacientes', 'cribados (MDQ)'], stroke=GRAY)
    _box(it, x0 + 124, mid - 30, x0 + 228, mid + 30, ['490', 'entrevistados', 'con la SCID-I/P'], stroke=GRAY)
    _box(it, x0 + 248, mid - 30, x0 + 332, mid + 30, ['183', 'con TB'], stroke=NAVY)
    arrow(it, x0 + 106, mid, x0 + 121, mid, color=GRAY, lw=1.2, head=5.5)
    arrow(it, x0 + 230, mid, x0 + 245, mid, color=GRAY, lw=1.2, head=5.5)
    for k, (lab, nn, un, pc, col) in enumerate([('TB I', 90, 23, 26, RED), ('TB II', 93, 47, 51, OCHRE)]):
        cy = mid - 34 + k * 68
        _box(it, x0 + 362, cy - 22, x0 + 446, cy + 22, [lab, '%d pacientes' % nn], stroke=col)
        arrow(it, x0 + 334, mid, x0 + 359, cy, color=GRAY, lw=1.2, head=5.5)
        arrow(it, x0 + 448, cy, x0 + 463, cy, color=GRAY, lw=1.2, head=5.5)
        bx0, bx1 = x0 + 466, x1
        it.append(text(bx0, cy - 8, 'sin diagnóstico previo: %d (%d %%)' % (un, pc), 'Roboto-Medium', 9.4, col))
        it.append(rect_top(bx0, cy, bx1, cy + 12, 3, fill=WHITE, stroke=LINE, lw=0.8))
        it.append(rect_top(bx0, cy, bx0 + (bx1 - bx0) * pc / 100.0, cy + 12, 3, fill=col, stroke=col, lw=0.8))
    b = mid + 92
    _head(it, x0, b, 'Predictores multivariantes de no tener el diagnóstico: OR (IC 95 %)')
    rows = [('TB I · ciclación rápida', 11.6, 2.8, 47.9, RED),
            ('TB I · sin ingresos previos', 10.6, 2.8, 39.9, RED),
            ('TB I · sin síntomas psicóticos', 4.4, 1.0, 18.5, RED),
            ('TB II · sin síntomas psicóticos', 3.3, 1.3, 8.5, OCHRE),
            ('TB II · mujer', 3.0, 1.1, 7.9, OCHRE),
            ('TB II · menos tiempo tratado', 1.1, 1.0, 1.2, OCHRE)]
    base = b + 32
    lforest(it, x0 + 192, x1 - 96, base, 25.0, rows, 0.5, 60.0, [0.5, 1, 2, 5, 10, 20, 50], zero=1.0, log=True,
            fmt='%.1f', lsize=9.8)
    return base + 25.0 * 5 + 26


def mant08(n, part):
    _sync()
    return _lamf(
        n, part, 'TB I y TB II sin reconocer en la consulta psiquiátrica (2008)', 'RIESGO · TRAYECTORIA',
        _rel('E · P1172 (estudio Jorvi, cribado y entrevista estructurada en pacientes psiquiátricos de Finlandia, 2008)',
             'kera25', 'duff14'),
        'En 183 pacientes con TB confirmado por entrevista, el diagnóstico faltaba en la cuarta parte de los TB I y en la mitad '
        'de los TB II.',
        'Diseño y comparaciones (P1172)',
        [('Diseño', 'Pacientes psiquiátricos ingresados y ambulatorios de Jorvi cribados con el MDQ; los positivos, '
                    'entrevistados con la SCID-I/P. No reconocido es quien no tenía el diagnóstico pese a fases previas y '
                    'tratamiento psiquiátrico.'),
         ('TB I', 'Sin diagnóstico, 23 de 90. Frente a los reconocidos: ciclación rápida 65,2 % frente a 19,4 %; sin ingresos '
                  'previos 60,9 % frente a 13,4 %; del primer episodio al contacto, 8,5 frente a 1,9 años.'),
         ('TB II', 'Sin diagnóstico, 47 de 93. Llevaban 0,4 años en tratamiento frente a 3,4, y tenían menos síntomas '
                   'psicóticos (23,4 % frente a 47,8 %).'),
         ('Demora', 'Entre los diagnosticados, la mediana desde el primer episodio fue de 7,8 años. De los no reconocidos, solo '
                    'un tercio había ingresado alguna vez, y cuatro de cada cinco eran ambulatorios.'),
         ('Estado', 'Parcial: estudio transversal de un solo servicio, con un cribado que puede dejar fuera casos (E4).',
          ESTADO['Parcial'])],
        'Cribado, diagnóstico y predictores de no reconocerlo (P1172)', _fig_mant,
        [dict(title='El patrón', pill='E · P1172', body=[
            'El TB I se reconoce cuando la fase es grave y lleva al ingreso. En el TB II pesa más el tiempo en tratamiento que '
            'la gravedad: menos tiempo de seguimiento se asocia a no tener el diagnóstico (OR 1,1).']),
         dict(title='Comorbilidad', pill='E · P1172', body=[
            'Los TB I no reconocidos tenían más ansiedad (69,6 % frente a 37,3 %) y menos consumo de sustancias (39,1 % frente '
            'a 64,2 %), empezaron antes (16,2 frente a 22,6 años) y eran con más frecuencia mujeres.']),
         dict(title='Lectura', pill='I', body=[
            'El reto está en la consulta ambulatoria. La demora media de 9,1 años del metaanálisis de 2025 y sus factores se '
            'tratan en la p. %d.' % pg_new('kera25')])],
        'mant08')


# ================================================================== Whitton et al. 2021, glutamato prefrontal (RDoC)
def _fig_whit(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Reclutamiento por aprendizaje de recompensa y tres marcadores basales')
    para(it, x0, t0 + 22, 'Cinco quintiles de la tarea PRT (unos 16 pacientes por quintil, frente a 572 controles normativos): '
         '58 unipolares, 22 bipolares y 32 controles; síntomas a 0, 3 y 6 meses.', x1 - x0, size=9.4, lead=12.6)
    tb = t0 + 60
    mk = [('ΔRewP · EEG', 'cíngulo anterior'), ('RPE · RMf', 'núcleo accumbens'), ('Gln/Glu · ERM', 'prefrontal medial')]
    oc = [('Anhedonia', 'MASQ-AD'), ('(Hipo)manía', 'BISS-manía'), ('Impulsividad', 'BIS')]
    for k in range(3):
        t = tb + k * 40
        hot = (k == 2)
        _box(it, x0, t, x0 + 170, t + 32, list(mk[k]), stroke=RED if hot else GRAY, col=INK if hot else GRAY, size=9.0,
             lw=1.8 if hot else 1.0)
        hot2 = (k == 1)
        _box(it, x1 - 170, t, x1, t + 32, list(oc[k]), stroke=RED if hot2 else GRAY, col=INK if hot2 else GRAY, size=9.0,
             lw=1.8 if hot2 else 1.0)
    arrow(it, x0 + 172, tb + 2 * 40 + 16, x1 - 173, tb + 40 + 16, color=RED, lw=1.8, head=7.0)
    ctext(it, (x0 + x1) / 2, tb + 40 + 2, 'solo en bipolares, a 3 meses', 'Roboto-Medium', 9.2, RED)
    ctext(it, (x0 + x1) / 2, tb + 2 * 40 + 36, 'resto de combinaciones: sin asociación', 'Roboto-Regular', 9.0, GRAY)
    b = tb + 3 * 40 + 28
    _head(it, x0, b, 'Correlación parcial del Gln/Glu con la BISS-manía, por grupo')
    z, sc = x0 + 360, 190.0
    rows = [('Basal · bipolares (n 13)', 0.56, RED), ('Basal · unipolares (n 45)', -0.24, GRAY),
            ('3 meses · bipolares (n 12)', 0.85, RED), ('3 meses · unipolares (n 38)', -0.35, GRAY)]
    base = b + 28
    for k, (lab, r, c) in enumerate(rows):
        yb = base + k * 22
        it.append(text(x0, yb + 3.5, lab, 'Roboto-Regular', 9.6, INK))
        xa, xb = (z, z + r * sc) if r > 0 else (z + r * sc, z)
        it.append(rect_top(xa, yb - 7, xb, yb + 7, 2, fill=c, stroke=c, lw=0.6))
        vs = ('%.2f' % r).replace('.', ',').replace('-', '−')
        if r > 0:
            it.append(text(xb + 6, yb + 3.5, vs, 'Roboto-Medium', 9.4, c))
        else:
            it.append(text(xa - 6 - sw(vs, 'Roboto-Medium', 9.4), yb + 3.5, vs, 'Roboto-Medium', 9.4, c))
    ybot = base + 3 * 22 + 12
    for t in (-0.5, 0, 0.5, 1.0):
        it.append(line_top(z + t * sc, base - 14, z + t * sc, ybot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        s = ('%g' % t).replace('.', ',').replace('-', '−')
        ctext(it, z + t * sc, ybot + 12, s, 'Roboto-Regular', 8.8, GRAY)
    return ybot + 14


def whit21(n, part):
    _sync()
    return _lamf(
        n, part, 'Glutamato prefrontal y curso de la hipomanía: diseño RDoC (2021)', 'RIESGO · TRAYECTORIA',
        _rel('E · P1173 (estudio piloto multimodal con EEG, RMf y espectroscopia, McLean Hospital, Boston, 2021)',
             'duff14', 'mant08'),
        'Al reclutar por aprendizaje de recompensa y no por diagnóstico, el cociente Gln/Glu prefrontal predijo la hipomanía a '
        '3 meses, pero solo en los bipolares.',
        'Diseño y resultados (P1173)',
        [('Diseño', 'Reclutamiento por quintiles de una tarea de recompensa probabilística (PRT): 80 pacientes afectivos (58 '
                    'unipolares y 22 bipolares) y 32 controles, seguidos a 3 y 6 meses.'),
         ('Marcadores', 'La positividad de recompensa del EEG (cíngulo anterior), el error de predicción en el accumbens (RMf) y '
                        'el cociente glutamina/glutamato del prefrontal medial (espectroscopia de protón).'),
         ('Resultado', 'El cociente se asoció a mejor aprendizaje (r 0,27) y, por la interacción grupo por cociente (β 0,70), '
                       'predijo la hipomanía a 3 meses, ajustada por la basal; a 6 meses, no.'),
         ('Nulos', 'Ningún marcador predijo la anhedonia ni la impulsividad, y los dos errores de predicción no se relacionaron '
                   'con ningún síntoma.'),
         ('Estado', 'Parcial: estudio piloto, con 12 a 22 bipolares según el análisis; los autores piden replicación (E4).',
          ESTADO['Parcial'])],
        'Diseño y correlación del Gln/Glu con la hipomanía (P1173)', _fig_whit,
        [dict(title='Más que el diagnóstico', pill='E · P1173', body=[
            'Los quintiles de aprendizaje explicaron más varianza del cociente que el diagnóstico (5 % frente a 2 %). Aun así, '
            'el diagnóstico siguió siendo necesario en el modelo final.']),
         dict(title='Medicación', pill='E · P1173', body=[
            'El 31,8 % de los bipolares tomaba un eutimizante o un anticonvulsivo, frente al 1,7 % de los unipolares; los '
            'modelos se ajustaron por la carga de medicación, la edad y el sexo.']),
         dict(title='Lectura', pill='I', body=[
            'Es un candidato a marcador del riesgo de hipomanía, no una prueba clínica. Los predictores clínicos del inicio, en '
            'hijos de padres bipolares, están en la p. %d.' % pg_new('duff14')])],
        'whit21')


for _f in (duff14, kera25, mant08, whit21):
    _f.nofix = True

PLACE = [('7', 'serr17', duff14), ('7', 'duff14', kera25), ('7', 'kera25', mant08), ('7', 'mant08', whit21)]
