"""Ampliación X del Atlas v3.10 (pp. 125–130): caracterización clínica, guía RANZCP completa,
definiciones de lo mixto, espectro según Ghaemi y carga funcional.

Fuentes: P136 (guía RANZCP 2021, texto completo y figuras leídas como imagen), P193 (McIntyre 2022),
P194 (Vieta 2018), P195 (Stahl 2017), P196–P200 (fuentes primarias verificadas en PubMed el 27-nov-2026)
y L01 (Ghaemi 2008, libro). Convención F/E/I/H/G. No prescriptivo (p. 20)."""
from layout31 import (new_page, card, card_row, note, sw, text, rect_top, line_top, PURPLE, OCHRE, WHITE, NAVY, INK,
                      GRAY, LINE, TEAL, BLUE, RED, NOTEFILL)
from pages32 import panel, subtitle, X2, X3
from pages33 import arrow, dot, ctext, lines_block, curve
from pages34 import mark, legend_marks, lforest, PALE
from pages37 import vbars
from pages38 import num, hrows, key2, split_bar, LILA, AZUL2
from pages39 import pairs

GREEN = (0.20, 0.55, 0.30)


def chip(it, x, base, s, col, size=9.6, fg=WHITE, pad=8):
    w = sw(s, 'Roboto-Medium', size) + 2 * pad
    it.append(rect_top(x, base - size - 3, x + w, base + 4, 8, fill=col))
    it.append(text(x + pad, base, s, 'Roboto-Medium', size, fg))
    return x + w + 5


def chips(it, x, base, items, col, size=9.6, maxx=None, lead=19.0):
    x0 = x
    for s in items:
        w = sw(s, 'Roboto-Medium', size) + 21
        if maxx and x + w > maxx:
            x = x0
            base += lead
        x = chip(it, x, base, s, col, size)
    return base


# ------------------------------------------------------------------ 125 · mapa de 16 dominios
DOM = [('Psicopatología de la manía', 'pp. 4–7, 22, 126', 1), ('Psicopatología de la depresión', 'pp. 22, 30, 46, 126', 1),
       ('Suicidalidad', 'pp. 28, 98–99', 1), ('Subtipos clínicos', 'pp. 22–23, 52, 113–114', 1),
       ('Inicio y curso', 'pp. 10–18, 42, 113–117', 1), ('Neurocognición', 'p. 44', 1),
       ('Funcionamiento social', 'pp. 44, 115, 130', 1), ('Estadificación', 'pp. 54, 107, 120', 1),
       ('Temperamento y personalidad', 'pp. 27, 39', 1), ('Otros trastornos psiquiátricos', 'pp. 36–38, 123', 1),
       ('Comorbilidad física', 'pp. 36, 92', 1), ('Antecedentes familiares', 'pp. 100, 119', 1),
       ('Exposición ambiental temprana', 'p. 104 (trauma), p. 130', 2), ('Exposiciones recientes y desencadenantes', 'pp. 42, 122', 2),
       ('Factores protectores y resiliencia', 'p. 130', 3), ('Estigma internalizado', 'p. 47 (minorías), p. 130', 3)]


def p125():
    n = 125
    it = new_page('Caracterización clínica en dieciséis dominios', 'CARACTERIZACIÓN · MAPA',
                  'E/I · P193 (tabla 1, revisión narrativa de 19 autores, 380 referencias) | G · remisiones del atlas | relación con p. 55', n)
    subtitle(it, 'McIntyre y colaboradores proponen describir a cada paciente adulto en dieciséis dominios para personalizar el manejo.')
    t0, t1 = 128.0, 548.0
    panel(it, 50, t0, 1141, t1, 'Los dieciséis dominios de la tabla 1 y dónde los trata el atlas', accent=PURPLE)
    cw, ch = 266.0, 78.0
    cols = {1: (PALE, TEAL), 2: ((0.98, 0.94, 0.86), OCHRE), 3: ((0.98, 0.90, 0.89), RED)}
    for k, (lab, pg, st) in enumerate(DOM):
        xa = 66 + (k % 4) * (cw + 3)
        ta = t0 + 50 + (k // 4) * (ch + 6)
        fill, acc = cols[st]
        it.append(rect_top(xa, ta, xa + cw - 6, ta + ch, 8, fill=fill))
        it.append(rect_top(xa, ta, xa + 6, ta + ch, 3, fill=acc))
        it.append(text(xa + 18, ta + 24, '%d' % (k + 1), 'Roboto-Bold', 15, acc))
        lines_block(it, xa + 48, ta + 24, [lab] if sw(lab, 'Roboto-Bold', 11) < cw - 64 else
                    [lab[:lab.rfind(' ', 0, 26)], lab[lab.rfind(' ', 0, 26) + 1:]], size=11, lead=14, color=NAVY, font='Roboto-Bold')
        it.append(text(xa + 48, ta + ch - 14, pg, 'Roboto-Regular', 9.6, GRAY))
    lx = 66.0
    for st, lab in ((1, 'cubierto en el atlas'), (2, 'cubierto en parte'), (3, 'nuevo en esta ampliación')):
        it.append(rect_top(lx, t1 - 22, lx + 12, t1 - 12, 2, fill=cols[st][1]))
        it.append(text(lx + 18, t1 - 13, lab, 'Roboto-Regular', 9.8, INK))
        lx += 40 + sw(lab, 'Roboto-Regular', 9.8)
    card_row(it, [
        dict(title='Qué propone', pill='E · I · P193', body=[
            'Identificar subgrupos clínicamente relevantes en la consulta mientras llegan los modelos basados en datos múltiples. '
            'Los autores destacan como más robustos los rasgos mixtos, sobre todo en la depresión, la comorbilidad física y '
            'psiquiátrica y la adversidad temprana, que se asocian a curso, respuesta y riesgo suicida.']),
        dict(title='I · Uso en el atlas', pill='I', body=[
            'La tabla funciona como lista de comprobación y como índice transversal: cada dominio remite a las páginas donde el atlas '
            'lo desarrolla. Es una revisión narrativa sin grados de evidencia y sin declaración de conflictos impresa.']),
    ], t1 + 14, X2, where='p125', bsize=11.0, lead=15.6)
    return it


# ------------------------------------------------------------------ 126 · fenomenología extendida
def p126():
    n = 126
    it = new_page('Fenomenología más allá de los criterios', 'CARACTERIZACIÓN · FENOMENOLOGÍA',
                  'E · P193 (revisión), P200 (catatonía) | F · especificador «con ansiedad» DSM-5-TR | relación con pp. 22, 25 y 46', n)
    subtitle(it, 'La manía y la depresión bipolar incluyen rasgos que ni el DSM-5-TR ni la CIE-11 codifican y que cambian el pronóstico y el manejo.')
    t0, t1 = 128.0, 430.0
    panel(it, 50, t0, 590, t1, 'Frecuencia de rasgos en la manía (según P193 y P200)', accent=RED)
    rows = [('Síntomas psicóticos', 70, RED, '40–70 %'), ('Rasgos mixtos', 80, PURPLE, '20–80 %'),
            ('Catatonía (19 de 61 ingresados)', 31, RED, '31 %'), ('Ansiedad durante el episodio', 25, OCHRE, '≥ 25 %'),
            ('Manía unipolar (sin depresión)', 5, GRAY, '≈ 5 %')]
    for k, (lab, v, col, s) in enumerate(rows):
        yb = t0 + 66 + 40 * k
        it.append(text(68, yb + 3, lab, 'Roboto-Regular', 10.6, INK))
        xb = 290
        if '–' in s:
            lo = float(s.split('–')[0])
            it.append(rect_top(xb, yb - 7, xb + lo * 3.4, yb + 5, 2, fill=col))
            it.append(rect_top(xb + lo * 3.4, yb - 7, xb + v * 3.4, yb + 5, 2, fill=col, alpha=0.35))
        else:
            it.append(rect_top(xb, yb - 7, xb + v * 3.4, yb + 5, 2, fill=col))
        it.append(text(xb + v * 3.4 + 6, yb + 3, s, 'Roboto-Medium', 9.8, INK))
    lines_block(it, 68, t1 - 40, ['Barras con tramo claro: intervalo según estudios y definiciones. La catatonía procede de un estudio de',
                                   '61 ingresados con criterios DSM-III-R (P200); la manía unipolar, del porcentaje de bipolares I.'],
                size=9.2, lead=12.6)
    gx0 = 612.0
    t = card(it, gx0, t0, 1141, title='Manía: rasgos no codificados', pill='E · P193', body=[
        'Desinhibición social, conducta entrometida, percepciones intensificadas y pérdida de juicio. La aceleración de movimientos, '
        'habla y pensamiento es más típica que la euforia, y añadir el aumento de energía mejora la especificidad. El «pensamiento '
        'combinatorio», con fusión incongruente de ideas e imágenes, distingue el trastorno formal maníaco del esquizofrénico.'],
             where='p126', bsize=10.8, lead=15.2) + 10
    card(it, gx0, t, 1141, t1=t1, title='Manía confusional y catatónica', pill='E · P193 · P200', body=[
        'Confusional: obnubilación profunda, inicio brusco, desorientación, inquietud, miedo, confabulación. Diferencial urgente con el '
        'delirium y los cuadros tóxicos. La catatonía se asoció a más episodios mixtos, más gravedad e ingresos más largos (p. 25).'],
         where='p126', bsize=10.8, lead=15.2)
    top = t1 + 14
    c1 = top + 152
    panel(it, 50, top, 590, c1, 'Especificador «con ansiedad»: dos o más de', accent=OCHRE)
    lines_block(it, 68, top + 56, ['1. Sentirse tenso o con los nervios de punta', '2. Inquietud inusual',
                                    '3. Dificultad para concentrarse por la preocupación', '4. Temor a que ocurra algo terrible',
                                    '5. Sensación de poder perder el control'], size=10.4, lead=15, color=INK)
    lines_block(it, 340, top + 56, ['La CIE-11 usa «con síntomas ansiosos', 'prominentes» y un calificador aparte', 'de crisis de angustia.',
                                     '', 'En la manía, la ansiedad alarga', 'la recuperación y se asocia a la', 'suicidalidad (P193); no hay', 'ensayos de su tratamiento.'],
                size=10, lead=14, color=INK)
    card(it, 612, top, 1141, t1=c1, title='Depresión: descriptores psicomotores', pill='E · P193', body=[
        'Inhibición con anergia («dificultad física para levantarse») y componente psíquico de embotamiento. Agitación: deambulación, '
        'frotarse las manos, signo omega, estereotipias como pellizcarse la piel e importunar con preguntas («¿qué va a ser de mí?»). '
        'Más rasgos atípicos, melancólicos, psicóticos y mixtos que en la depresión unipolar.'], where='p126', bsize=10.8, lead=15.2)
    return it


# ------------------------------------------------------------------ 127 · RANZCP por fase
PH = [('Manía', RED,
       ['Higiene del sueño, estructura, limitar actividad', 'Retirar fármacos que elevan el ánimo, alcohol y sustancias',
        'Riesgo, psicosis, entorno y vigilancia'],
       [('Antipsicóticos de 2.ª gen.', ['aripiprazol', 'asenapina', 'risperidona', 'quetiapina', 'cariprazina']),
        ('Estabilizadores', ['litio', 'valproato']), ('Combinación', ['antipsicótico + estabilizador'])],
       [('Monoterapia', ['carbamazepina', 'ziprasidona', 'haloperidol', 'olanzapina']),
        ('Combinación', ['olanzapina + litio', 'olanzapina + valproato', 'litio + valproato']), ('', ['TEC'])]),
      ('Depresión bipolar', BLUE,
       ['Sueño, ejercicio, dieta; retirar fármacos que alteran el ánimo', 'Psicoeducación y TCC, terapia familiar o IPSRT',
        'Apoyo social, riesgo y seguimiento'],
       [('Estabilizadores (preferentes)', ['litio', 'lamotrigina', 'valproato']),
        ('Antipsicóticos de 2.ª gen.', ['quetiapina', 'lurasidona', 'cariprazina'])],
       [('Díadas', ['estab. + antipsic.', 'estab. + antidep.', 'antipsic. + antidep.']), ('Tríadas', ['+ antidepresivo']), ('', ['TEC'])]),
      ('Estado mixto', PURPLE,
       ['No usar antidepresivos ni estimulantes', 'Sueño, dieta, ejercicio; alcohol, sustancias, cafeína',
        'Psicoeducación, terapia psicológica, riesgo'],
       [('Base', ['litio', 'valproato', 'quetiapina']), ('Manía mixta', ['+ aripiprazol', '+ asenapina']),
        ('Mixto bipolar', ['+ cariprazina', '+ ziprasidona']), ('Depresión mixta', ['+ lurasidona'])],
       [('Manía mixta', ['estab. + olanzapina']), ('Mixto bipolar', ['carbamazepina']), ('Depresión mixta', ['olanzapina']), ('', ['TEC'])]),
      ('Mantenimiento', GREEN,
       ['Estilo de vida; tabaco, alcohol y sustancias', 'Psicoeducación grupal, TCC, IPSRT o terapia familiar',
        'Apoyo social: vivienda, familia, empleo'],
       [('Ambos polos', ['litio', 'valproato', 'quetiapina', 'asenapina']), ('Predominio maníaco', ['aripiprazol']),
        ('Predominio depresivo', ['lamotrigina']), ('Combinaciones', ['litio + quetiapina', 'valproato + quetiapina', 'litio + aripiprazol'])],
       [('Predominio maníaco', ['paliperidona', 'risperidona']), ('Ambos polos', ['carbamazepina', 'olanzapina']),
        ('Combinaciones', ['sobre litio, valproato o lamotrigina'])])]


def p127():
    n = 127
    it = new_page('Guía RANZCP 2020: acciones, elecciones y alternativas por fase', 'GUÍAS · RANZCP',
                  'F · P136 (texto completo; figuras 27, 28, 30 y 32 leídas como imagen) | H · consenso, sin grados en los algoritmos | relación con p. 72', n)
    subtitle(it, 'La guía australiana ordena cada fase en acciones imprescindibles, elecciones farmacológicas y alternativas; el litio ocupa la primera posición.')
    t0 = 128.0
    rh = 112.0
    xs = [(50, 196), (204, 460), (468, 832), (840, 1141)]
    for (xa, xb), lab, col in zip(xs, ('Fase', 'Acciones', 'Elecciones', 'Alternativas'), (NAVY, PURPLE, BLUE, GREEN)):
        it.append(rect_top(xa, t0, xb, t0 + 26, 5, fill=col))
        ctext(it, (xa + xb) / 2, t0 + 18, lab, 'Roboto-Bold', 11.5, WHITE)
    for k, (ph, col, acts, cho, alt) in enumerate(PH):
        ta = t0 + 34 + (rh + 6) * k
        for xa, xb in xs:
            it.append(rect_top(xa, ta, xb, ta + rh, 6, fill=PALE))
        it.append(rect_top(50, ta, 56, ta + rh, 3, fill=col))
        lines_block(it, 66, ta + 26, ph.split(' ') if ' ' in ph else [ph], size=12.5, lead=16, color=col, font='Roboto-Bold')
        lines_block(it, 212, ta + 22, acts, size=9.6, lead=13.6, color=INK)
        for xa, xb, groups, ccol in ((xs[2][0], xs[2][1], cho, BLUE), (xs[3][0], xs[3][1], alt, GREEN)):
            base = ta + 22
            for g, its in groups:
                x = xa + 8
                if g:
                    it.append(text(x, base, g + ':', 'Roboto-Bold', 9.2, NAVY))
                    x += sw(g + ':', 'Roboto-Bold', 9.2) + 6
                base = chips(it, x, base, its, ccol, size=9, maxx=xb - 6, lead=17) + 23
    t1 = t0 + 34 + (rh + 6) * 4
    it.append(text(50, t1 + 4, 'Orden de las elecciones según la guía: en depresión bipolar, estabilizadores antes que antipsicóticos y, dentro de cada grupo, de '
                   'izquierda a derecha.', 'Roboto-Regular', 9.2, GRAY))
    card_row(it, [
        dict(title='Lo distintivo', pill='F · P136', body=[
            'No distingue bipolar I y II: llama manía a todo síndrome maníaco, de gravedad variable. La olanzapina queda fuera de las '
            'elecciones por su riesgo metabólico, pese a su eficacia. Psicoeducación y psicoterapia son acciones obligatorias, no '
            'opcionales. La TEC se reserva a las fases agudas.']),
        dict(title='Frente a CANMAT', pill='I · P142 · p. 72', body=[
            'En CANMAT, litio, lamotrigina, quetiapina y lurasidona comparten la primera línea de la depresión bipolar I (p. 72); la '
            'RANZCP los ordena y antepone los estabilizadores. CANMAT deja la olanzapina en segunda línea en la manía. En lo mixto, '
            'CANMAT/ISBD 2021 no reconoce ninguna primera línea; la RANZCP propone litio, valproato o quetiapina por consenso.']),
        dict(title='Cautelas', pill='I', body=[
            'Los algoritmos bipolares no llevan grados de evidencia; el de estados mixtos es extrapolación y experiencia clínica. Varios '
            'autores declaran vínculos con la industria. Contexto de disponibilidad australiana; evidencia hasta mediados de 2020.']),
    ], t1 + 18, X3, where='p127', bsize=10.6, lead=14.8)
    return it


# ------------------------------------------------------------------ 128 · tres definiciones de lo mixto y cronología ACE
def p128():
    n = 128
    it = new_page('Tres maneras de definir lo mixto y la cronología ACE', 'MIXTICIDAD · DEFINICIONES',
                  'F · DSM-5-TR | H · P136 (RANZCP), P195 (consenso de 2017, con vínculos industriales) | G · esquema de sensibilidad | relación con pp. 29, 50–51 y 103', n)
    subtitle(it, 'Cuanto más laxa la definición, más casos capta y menos se parecen entre sí: el umbral decide qué se llama mixto.')
    t0, t1 = 128.0, 372.0
    panel(it, 50, t0, 1141, t1, 'De la definición más estricta a la más laxa (G: posición ordinal, no medida)', accent=PURPLE)
    defs = [('DSM-5-TR', 'Tres o más síntomas del polo opuesto', 'Excluye irritabilidad, distraibilidad,', 'insomnio y agitación (solapados)', NAVY),
            ('Stahl et al. 2017', 'Lista de 14 síntomas solapados', 'Irritabilidad, ansiedad, agitación, tensión,', 'rumiación, ira, labilidad… sin umbral', OCHRE),
            ('RANZCP 2020', 'Un solo síntoma del polo opuesto', 'puede bastar si hay deterioro', 'funcional; sin umbral fijo', PURPLE)]
    for k, (h, l1, l2, l3, col) in enumerate(defs):
        xa = 80 + k * 352
        it.append(rect_top(xa, t0 + 48, xa + 326, t0 + 168, 8, fill=WHITE, stroke=col, lw=1.6))
        it.append(rect_top(xa, t0 + 48, xa + 326, t0 + 74, 8, fill=col))
        ctext(it, xa + 163, t0 + 66, h, 'Roboto-Bold', 11.5, WHITE)
        ctext(it, xa + 163, t0 + 100, l1, 'Roboto-Bold', 10.6, INK)
        ctext(it, xa + 163, t0 + 124, l2, 'Roboto-Regular', 10, INK)
        ctext(it, xa + 163, t0 + 140, l3, 'Roboto-Regular', 10, INK)
    arrow(it, 100, t0 + 196, 1110, t0 + 196, color=INK, lw=1.6)
    it.append(text(100, t0 + 216, 'más especificidad, menos casos', 'Roboto-Medium', 10, NAVY))
    s = 'más sensibilidad, casos más heterogéneos'
    it.append(text(1110 - sw(s, 'Roboto-Medium', 10), t0 + 216, s, 'Roboto-Medium', 10, PURPLE))
    it.append(text(68, t1 - 12, 'Stahl et al. argumentan que tratar una depresión mixta como unipolar es más dañino que el error inverso.',
                   'Roboto-Regular', 9.2, GRAY))
    top = t1 + 14
    c1 = top + 214
    panel(it, 50, top, 590, c1, 'Cronología ACE de un episodio (redibujo de la figura 4B, P136)', accent=TEAL)
    xs = [68 + 9.5 * i for i in range(51)]
    for sh, col, rec in ((0, GREEN, 9), (4, RED, 5), (5, BLUE, 0)):
        tops = []
        for i in range(51):
            on = 1 if i >= 6 + sh else 0
            off = 1 if i >= 34 - rec else 0
            v = 0.0
            if i >= 6 + sh:
                v = min(1, (i - 6 - sh) / 8.0)
            if i >= 30 - rec:
                v = max(0, v - (i - 30 + rec) / 10.0)
            tops.append(top + 70 + v * 80)
        curve(it, xs, tops, col, lw=2.2)
    it.append(line_top(68, top + 70, 548, top + 70, stroke=LINE, lw=0.8))
    lx = 68.0
    for lab, col in (('actividad', GREEN), ('emoción', RED), ('cognición', BLUE)):
        it.append(rect_top(lx, top + 44, lx + 14, top + 48, 1, fill=col))
        it.append(text(lx + 19, top + 50, lab, 'Roboto-Medium', 9.6, col))
        lx += 34 + sw(lab, 'Roboto-Medium', 9.6)
    lines_block(it, 68, c1 - 26, ['La actividad cambia primero; al remitir, la cognición se recupera antes, luego la emoción y la actividad la última.',
                                   'G · curvas esquemáticas; la guía reconoce que el modelo ACE no se ha validado en investigación de resultados.'],
                size=9, lead=12.4)
    card_row(it, [
        dict(title='Cuatro tipos de estado mixto (RANZCP)', pill='H · P136', body=[
            'De transición, durante el paso de un polo a otro; inducido por tratamiento, que se maneja retirándolo; ciclado, fenocopia por '
            'ciclación ultrarrápida y no «verdadero» mixto; idiopático. El idiopático se trata como mixto bipolar, manía mixta o '
            'depresión mixta (p. 127). Frente al trastorno límite: cambios de horas o días, no de minutos.']),
    ], top, [(612, 1141)], where='p128', bsize=10.8, lead=15.2)
    return it


# ------------------------------------------------------------------ 129 · espectro según Ghaemi
MS = [('Estricta', 'Eficacia en manía, depresión y profilaxis de ambos polos', 'solo litio'),
      ('Liberal', 'Eficacia aguda sin inducir el polo opuesto', 'antipsicóticos atípicos; lamotrigina'),
      ('Conservadora', 'Dos de las tres fases, una de ellas la profilaxis', 'litio, valproato, carbamazepina, lamotrigina'),
      ('Simple (preferida)', 'Eficacia profiláctica, con independencia de la aguda', 'litio y lamotrigina; valproato y carbamazepina, quizá')]


def p129():
    n = 129
    it = new_page('El espectro bipolar según Ghaemi: criterios, cribado y conceptos', 'ESPECTRO · GHAEMI',
                  'H · P197, L01 (propuesta no validada; libro de 2008 sin citas en el texto) | E · P21 (validación de la BSDS) | relación con pp. 23, 26, 30 y 52', n)
    subtitle(it, 'Una propuesta operativa para la depresión con rasgos bipolares sin hipomanía espontánea, que su propio autor declara no validada.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 600, t1, '«Trastorno del espectro bipolar» (Ghaemi, Ko y Goodwin, 2001)', accent=PURPLE)
    it.append(rect_top(68, t0 + 50, 582, t0 + 90, 6, fill=PALE))
    lines_block(it, 80, t0 + 66, ['A · Al menos un episodio depresivo mayor', 'B · Ningún episodio hipomaníaco o maníaco espontáneo'],
                size=10.4, lead=15, color=INK, font='Roboto-Medium')
    it.append(rect_top(68, t0 + 100, 320, t0 + 186, 6, fill=WHITE, stroke=PURPLE, lw=1.4))
    lines_block(it, 80, t0 + 118, ['C · Criterios «fuertes»', '1. Bipolar en un familiar', '    de primer grado',
                                    '2. Manía o hipomanía inducida', '    por antidepresivos'], size=10, lead=13.6, color=INK)
    it.append(rect_top(332, t0 + 100, 582, t0 + 186, 6, fill=PURPLE))
    lines_block(it, 344, t0 + 120, ['Reglas de decisión', 'Un C + dos de D', 'Ambos C + uno de D', 'Ningún C: seis de los nueve D'],
                size=10.2, lead=15, color=WHITE, font='Roboto-Medium')
    lines_block(it, 80, t0 + 212, ['D · 1 temperamento hipertímico · 2 más de tres episodios depresivos · 3 episodios breves (< 3 meses)',
                                    '4 rasgos atípicos · 5 depresión psicótica · 6 inicio antes de los 25 años · 7 depresión posparto',
                                    '8 «agotamiento» del antidepresivo · 9 sin respuesta a tres o más antidepresivos'],
                size=9.8, lead=14, color=INK)
    it.append(text(68, t0 + 270, 'Escala BSDS: probabilidad de bipolaridad (P21, L01)', 'Roboto-Bold', 10.6, NAVY))
    x = 68.0
    for lo, hi, col, lab, fg in ((0, 6, (0.86, 0.90, 0.92), 'muy improbable', INK), (7, 12, AZUL2, 'baja', INK),
                                 (13, 19, (0.66, 0.56, 0.78), 'moderada', WHITE), (20, 25, PURPLE, 'alta', WHITE)):
        w = (hi - lo + 1) / 26.0 * 514
        it.append(rect_top(x, t0 + 280, x + w - 2, t0 + 304, 3, fill=col))
        ctext(it, x + w / 2, t0 + 296, '%d–%d' % (lo, hi), 'Roboto-Bold', 10, fg)
        ctext(it, x + w / 2, t0 + 318, lab, 'Roboto-Regular', 9.6, INK)
        x += w
    xc = 68 + 13 / 26.0 * 514
    it.append(line_top(xc - 1, t0 + 274, xc - 1, t0 + 308, stroke=RED, lw=2.0))
    it.append(text(68, t1 - 12, 'Línea roja: corte de 13 o más. Diecinueve frases a 1 punto y una casilla global de 0, 2, 4 o 6 puntos.',
                   'Roboto-Regular', 9, GRAY))
    gx0 = 622.0
    panel(it, gx0, t0, 1141, t1, 'Cuatro definiciones de estabilizador del ánimo (L01)', accent=TEAL)
    for k, (h, d, drugs) in enumerate(MS):
        ta = t0 + 50 + 66 * k
        it.append(rect_top(gx0 + 16, ta, 1125, ta + 58, 6, fill=PALE))
        it.append(text(gx0 + 28, ta + 20, h, 'Roboto-Bold', 11, TEAL))
        it.append(text(gx0 + 28, ta + 36, d, 'Roboto-Regular', 9.8, INK))
        it.append(text(gx0 + 28, ta + 51, drugs, 'Roboto-Medium', 9.6, NAVY))
    it.append(text(gx0 + 18, t1 - 26, 'Todas suponen monoterapia. Situación de 2008: hoy quetiapina y aripiprazol', 'Roboto-Regular', 9, GRAY))
    it.append(text(gx0 + 18, t1 - 12, 'tienen datos de mantenimiento (pp. 60 y 74).', 'Roboto-Regular', 9, GRAY))
    card_row(it, [
        dict(title='Validadores del diagnóstico', pill='F · L01', body=[
            'Síntomas, curso (edad de inicio e historia natural), respuesta al tratamiento y antecedentes familiares. Ghaemi los convierte '
            'en «rasgos de bipolaridad» y aplica el mismo esquema al trastorno esquizoafectivo. Un solo episodio maníaco o hipomaníaco '
            'espontáneo basta para el diagnóstico bipolar.']),
        dict(title='Antidepresivos: matriz de Ketter', pill='H · L01', body=[
            'Regla práctica atribuida a T. Ketter por comunicación personal: evitar en el bipolar I con ciclación rápida, usar con cautela '
            'en el bipolar I sin ella y en el II con ella, y usar en el II sin ciclación rápida. No es una recomendación basada en '
            'ensayos.']),
        dict(title='Cautelas', pill='I', body=[
            'El libro no cita fuentes en el texto y su farmacología está superada; su orden gabapentina, topiramato, lamotrigina para el '
            'espectro no se reproduce. La BSDS tiene derechos de autor: en español debe usarse una traducción validada.']),
    ], t1 + 14, X3, where='p129', bsize=10.8, lead=15.2)
    return it


# ------------------------------------------------------------------ 130 · carga, funcionamiento y protección
def p130():
    n = 130
    it = new_page('Carga social, funcionamiento y factores protectores', 'CARACTERIZACIÓN · CARGA',
                  'E · P196 (prevalencia mundial), P198 (registro danés), P199 (FAST) | E/I · P193, P194 (revisiones) | relación con pp. 44, 106 y 115', n)
    subtitle(it, 'El trastorno pesa sobre el trabajo, la pareja y la autonomía incluso en eutimia, y no mejora a largo plazo sin intervenciones específicas.')
    t0, t1 = 128.0, 432.0
    panel(it, 50, t0, 420, t1, 'Prevalencia vital: mundial frente a EE. UU. (%)', accent=TEAL)
    pairs(it, 68, t0 + 80, 54.0, [('Bipolar I', 0.6, 1.0), ('Bipolar II', 0.4, 1.1), ('Subumbral', 1.4, 2.4), ('Espectro', 2.4, None)],
          68.0, 100, TEAL, AZUL2, lsize=11)
    key2(it, 68, t1 - 40, 'mundial, 11 países (P196)', TEAL, 'NCS-R, EE. UU. (P155)', AZUL2)
    it.append(text(68, t1 - 12, '61.392 adultos; menos de la mitad recibió atención de salud mental.', 'Roboto-Regular', 9.2, GRAY))
    gx0 = 442.0
    panel(it, gx0, t0, 790, t1, 'Registro danés: OR frente a controles (P198)', accent=NAVY)
    rows = [('Nivel educativo máximo · 0,75', 0.75, 0.73, 0.77, NAVY), ('Casado · 0,54', 0.54, 0.52, 0.55, NAVY),
            ('Convive con alguien · 0,44', 0.44, 0.43, 0.46, NAVY), ('Cuartil sup. de ingresos · 0,33', 0.33, 0.32, 0.35, NAVY),
            ('Empleado · 0,16', 0.16, 0.159, 0.168, RED)]
    lforest(it, gx0 + 205, 772, t0 + 70, 42.0, rows, 0.0, 1.0, [0, 0.5, 1], zero=1.0, fmt='%.2f', label_w=195, lsize=9.6,
            show_val=False)
    it.append(text(gx0 + 18, t1 - 26, '19.955 pacientes; seguimiento 1995–2017. Empleo: 58 % frente a 88 %', 'Roboto-Regular', 9, GRAY))
    it.append(text(gx0 + 18, t1 - 12, '(cifras de P193). Sin mejora durante 23 años de seguimiento.', 'Roboto-Regular', 9, GRAY))
    panel(it, 812, t0, 1141, t1, 'Deterioro en eutimia, FAST (P199)', accent=OCHRE)
    hrows(it, 830, t0 + 62, 32.0, [('Laboral', 65.6, OCHRE), ('Global', 58.6, OCHRE), ('Cognitivo', 49.2, AZUL2), ('Autonomía', 42.6, AZUL2),
                                    ('Relaciones', 42.1, AZUL2), ('Ocio', 29.2, AZUL2), ('Económico', 28.8, AZUL2)], 2.6, 90)
    it.append(text(830, t1 - 12, 'Metaanálisis de 13 estudios.', 'Roboto-Regular', 9.2, GRAY))
    card_row(it, [
        dict(title='Adversidad y desencadenantes', pill='E · P193', body=[
            'El abuso y la negligencia en la infancia se asocian a inicio precoz, ciclación rápida, resistencia e intentos de suicidio, '
            'más aún con antecedente familiar. Los sucesos que alteran el sueño y el logro de metas pueden desencadenar manía.']),
        dict(title='Factores protectores', pill='E · P193', body=[
            'Baja emoción expresada en la familia; en un estudio, poca crítica percibida y conocimiento del cuidador se asociaron a 9,5 '
            'veces más probabilidad de un año sin ingresos. Formatos grupales o familiares redujeron más la recurrencia que los '
            'individuales. Temperamento hipertímico y sentido vital protegen frente al suicidio.']),
        dict(title='Estigma, cognición y cifras discordantes', pill='E · I · P193 · P194', body=[
            'El estigma internalizado es comparable al de la esquizofrenia. Deterioro cognitivo sustancial en el 50–70 % en remisión '
            '(P194). El riesgo relativo de suicidio se da como hasta 20 veces (P194), 10–30 (P193) o 30–60 (P136, sin cita): las cifras '
            'no concuerdan y no se han cotejado aquí con sus fuentes primarias.']),
    ], t1 + 14, X3, where='p130', bsize=10.6, lead=14.8)
    return it


NEW_PAGES40 = [p125, p126, p127, p128, p129, p130]
