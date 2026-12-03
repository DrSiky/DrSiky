"""Atlas v4.0 · lote 65 · capítulo 11: el termómetro de discrepancia, explicado una vez para todo el libro.

El plan (sección 6) define el recurso: las posiciones enfrentadas se colocan en la escala de evidencia E1–E7 y se señala cuál
prevalece y por qué. Reglas: en tratamiento manda el nivel más alto; a igual nivel, lo más reciente, y se dice; la opinión de
experto se muestra como tal; en nosología y modelos la regla se relaja; la financiación se declara. Los tres ejemplos usan
claves ya verificadas en el atlas: litio en depresión (P91, P300, P86), lamotrigina en depresión (P91, P348, P349, L13, L14) y
asenapina en 5-HT1A (N7, L03, P324–P327). Qué prevalece es siempre lectura del atlas (I). No prescriptivo."""
from pages43 import tag_ok
from pages41 import panel, subtitle, para, chip, GREEN
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import NAVY, INK, GRAY, LINE, TEAL, OCHRE, WHITE, BLUE, PURPLE
from pages46 import LEVELS

PG = None
POS = {}

SHORT = {1: 'guía', 2: 'metaanálisis', 3: 'ensayo', 4: 'cohorte', 5: 'serie', 6: 'experto', 7: 'preclínico'}


def thermo(it, x0, t, x1, rows, size=9.2, lead=12.2, gap=9):
    """Termómetro de discrepancia. rows: (nivel, año, fuente, afirmación, prevalece). Devuelve la y final.
    Izquierda: escala E1–E7 (arriba la evidencia más alta) con el «mercurio» hasta el nivel que prevalece; derecha: posiciones."""
    xt = x0 + 128
    w = x1 - xt
    # alturas de las filas
    hs = []
    for lev, yr, src, claim, win in rows:
        head = ('E%d · %s · %s' % (lev, yr, src)) if yr else ('E%d · %s' % (lev, src))
        hw = sw(head, 'Roboto-Bold', size) + 8 + (sw('prevalece', 'Roboto-Medium', 8.4) + 18 if win else 0)
        n = len(wrap(claim, 'Roboto-Regular', size, w))
        hs.append(lead * (n + 1) + gap)
    H = sum(hs) - gap
    top, bot = t, t + max(H, 6 * 20.0)
    def LY(lev):
        return top + (lev - 1) * (bot - top) / 6.0
    xs = x0 + 34
    it.append(rect_top(xs - 5, top - 9, xs + 5, bot + 9, 5, fill=WHITE, stroke=LINE, lw=1.0))
    wins = [r[0] for r in rows if r[4]]
    if wins:
        it.append(rect_top(xs - 3, LY(min(wins)) - 3, xs + 3, bot + 7, 3, fill=GREEN))
        it.append(rect_top(xs - 9, bot + 2, xs + 9, bot + 20, 9, fill=GREEN))
    for lev in range(1, 8):
        y = LY(lev)
        col = LEVELS[lev][1]
        it.append(line_top(xs + 7, y, xs + 13, y, col, 1.2))
        it.append(text(x0 - 4 + 2, y + 3.4, 'E%d' % lev, 'Roboto-Bold', 8.6, col))
        it.append(text(xs + 16, y + 3.2, SHORT[lev], 'Roboto-Regular', 8.0, GRAY))
    y = top + 2
    for (lev, yr, src, claim, win), h in zip(rows, hs):
        col = LEVELS[lev][1]
        ly = LY(lev)
        it.append(line_top(xs + 64, ly, xt - 8, y - 3, col, 0.8))
        it.append(rect_top(xt - 10, y - 6, xt - 4, y, 3, fill=col))
        head = ('E%d · %s · %s' % (lev, yr, src)) if yr else ('E%d · %s' % (lev, src))
        it.append(text(xt, y, head, 'Roboto-Bold', size, col))
        if win:
            chip(it, xt + sw(head, 'Roboto-Bold', size) + 8, y, 'prevalece', GREEN, size=8.4, pad=6)
        for j, ln in enumerate(wrap(claim, 'Roboto-Regular', size, w)):
            it.append(text(xt, y + (j + 1) * lead, ln, 'Roboto-Regular', size, INK))
        y += h
    return max(y - gap, bot + 22)


LITIO = [
    (1, 2018, 'CANMAT/ISBD (P91)', 'Primera línea en la depresión bipolar I, con evidencia de nivel 2; el único ensayo grande se juzga con litemias bajas.', False),
    (1, 2016, 'BAP (P300)', 'La preferencia histórica por el litio en la depresión bipolar no se apoya en pruebas de eficacia aguda, que califica de decepcionantes.', False),
    (2, 2020, 'metaanálisis en red (P86)', 'El litio no supera al placebo en la depresión bipolar aguda; divalproato, quetiapina, lamotrigina y otros, sí.', True),
    (3, None, 'ensayo grande con placebo, citado en P91', 'Negativo frente a placebo con litemia media de 0,61 mEq/L; con litemias ≥ 0,8 fue tan eficaz como litio más paroxetina.', False),
]
LAMO = [
    (1, 2018, 'CANMAT/ISBD (P91)', 'Primera línea en la depresión bipolar I (nivel 2), pese a ensayos negativos en el objetivo primario.', False),
    (2, 2009, 'datos individuales (P349)', '1.072 pacientes: RR de respuesta 1,27; 1,47 si la HAM-D supera 24 y 1,07 (no significativo) si no.', True),
    (3, 2008, 'cinco ensayos (P348)', 'Sin diferencia frente a placebo en la variable primaria en el análisis conjunto de los cinco.', False),
    (6, '2007 y 2015', 'L13 y L14', 'Goodwin y Jamison lo ven «quite suggestive»; Fountoulakis lo da por negativo.', False),
]
ASEN = [
    (6, 2019, 'Ghaemi (L03)', 'Agonista parcial 5-HT1A, como la lurasidona; de ahí deduce beneficio sobre los síntomas depresivos.', False),
    (7, 2025, 'ficha FDA (N7)', 'Antagonista in vitro en todos los receptores listados, también en 5-HT1A.', False),
    (7, '2009 y 2015', 'rata (P324, P325)', 'Electrofisiología: agonismo parcial 5-HT1A.', False),
    (7, 2017, 'rata (P326)', 'Antagonismo in vivo y ningún efecto en la natación forzada.', False),
    (7, 2023, 'cerebro humano (P327)', 'Agonismo despreciable en membranas de cerebro humano.', True),
]


def thermoguide(n, part):
    it = new_page('El termómetro de discrepancia: cómo se lee una contradicción', 'PARTE %s  ·  TRATAMIENTO · EVIDENCIA' % part,
                  tag_ok('I · regla editorial del atlas (plan, sección 6) | E · P86, P348, P349, P324–P327, L03, L13, L14 | F · P91, P300, N7 | '
                         'relación con pp. %d, %d y %d' % (PG(116), PG('lamoguides'), PG('asenareceptors'))), n)
    subtitle(it, 'Cuando las fuentes chocan, el atlas las coloca en la escala E1–E7 y dice cuál prevalece y por qué; el mercurio sube hasta la posición que prevalece.')
    t0, t1 = 128.0, 446.0
    panel(it, 50, t0, 560, t1, 'Cómo se lee', accent=NAVY)
    y = para(it, 68, t0 + 52, 'Cada posición lleva su nivel (E1 guía, E2 metaanálisis o revisión sistemática, E3 ensayo, E4 cohorte o post hoc, E5 serie '
             'o estudio abierto, E6 experto o consenso, E7 preclínico), su año y su clave. La pastilla verde y el mercurio marcan la que prevalece.', 476,
             size=9.6, lead=12.8, color=INK)
    for k, (h, b) in enumerate([
        ('Manda el nivel más alto.', 'En tratamiento, un metaanálisis prevalece sobre una explicación de mecanismo, aunque esta sea anterior y más citada.'),
        ('A igual nivel, lo más reciente.', 'Y el atlas lo dice expresamente; si dos guías discrepan, se baja al nivel siguiente para ver con cuál van los datos.'),
        ('La pregunta decide.', 'Una línea de guía integra eficacia, seguridad y prevención; para la eficacia aguda pesa el dato de eficacia.'),
        ('La opinión no se esconde.', 'Se rotula como propuesta o preliminar; sobre un dato de laboratorio, la opinión es fuente secundaria del propio dato.'),
        ('Modelos y financiación.', 'En nosología y modelos la regla se relaja si se dice qué predicción falló; los consensos financiados lo declaran.')]):
        it.append(text(68, y + 10, '%d' % (k + 1), 'Roboto-Bold', 10.0, OCHRE))
        it.append(text(84, y + 10, h, 'Roboto-Bold', 10.0, NAVY))
        y = para(it, 84, y + 23, b, 460, size=9.2, lead=12.0, color=GRAY)
    panel(it, 574, t0, 1141, t1, 'Ejemplo 1 · ¿Es eficaz el litio en la depresión bipolar aguda?', accent=BLUE)
    yb = thermo(it, 592, t0 + 60, 1123, LITIO)
    para(it, 592, max(yb + 6, t1 - 46), 'Las dos guías (E1) discrepan; se baja a E2: el metaanálisis de 2020 va con la BAP en la eficacia aguda. La primera línea de '
         'CANMAT se explica por el conjunto de fases y por las litemias del ensayo (P91).', 532, size=9.0, lead=12.0, color=GRAY)
    s0, s1 = 460.0, 796.0
    panel(it, 50, s0, 590, s1, 'Ejemplo 2 · ¿Es eficaz la lamotrigina en la depresión bipolar I?', accent=TEAL)
    yb = thermo(it, 68, s0 + 60, 572, LAMO)
    para(it, 68, max(yb + 6, s1 - 46), 'El metaanálisis de datos individuales (E2) prevalece sobre los ensayos (E3) y es coherente con la primera línea de la guía; el efecto '
         'se concentra en la depresión grave.', 504, size=9.0, lead=12.0, color=GRAY)
    panel(it, 604, s0, 1141, s1, 'Ejemplo 3 · ¿Es la asenapina agonista 5-HT1A?', accent=PURPLE)
    yb = thermo(it, 622, s0 + 60, 1123, ASEN)
    para(it, 622, max(yb + 6, s1 - 46), 'Es una pregunta de laboratorio: la opinión de 2019 no supera al dato preclínico en que se apoya. A igual nivel prevalece el '
         'dato más reciente y en tejido humano; nada de esto predice un efecto clínico.', 502, size=9.0, lead=12.0, color=GRAY)
    return it


thermoguide.nofix = True
PLACE = [('11', 116, thermoguide)]
