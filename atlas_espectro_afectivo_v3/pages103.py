"""Atlas v4.24 · compromisos pendientes del plan de consolidación.

1. Cuarta lámina de cuatro monografías de antipsicóticos (olanzapina, lurasidona, aripiprazol y risperidona): receptorama de
   fuente única (ficha de la FDA vigente: N56–N59) y discurso fechado por ediciones de los manuales (Stahl 2000–2021, Prescriber's
   Guide 2021, Ghaemi 2008 y 2019, Schatzberg 2017 y 2024). La risperidona se dibuja con bandas, porque su ficha solo da intervalos.
2. Cariprazina con el patrón de tres láminas (evidencia; autorizaciones, guías y discurso; ficha, receptorama y discrepancias),
   con la ficha de Vraylar de 18-dic-2025 (N78) y el tercer ensayo de manía (P925).
3. Termómetro de discrepancia en tres láminas con conflicto: tratamiento de lo mixto (cap. 4), viraje y eficacia de los
   antidepresivos (cap. 8) y prevención por polaridad (cap. 12). Usa pages87.thermo y solo claves ya verificadas en el atlas.
4. Árbol de derivación de los modelos del capítulo 3, con las relaciones que declaran las fuentes de cada lámina (trazo
   continuo) y las que traza el atlas (trazo discontinuo, I).

Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento regulatorio; G = guía; H = hipótesis mecanicista
u opinión fechada de manual; I = lectura del atlas. Las páginas citadas de Ghaemi 2019 proceden del índice del libro; las de la
Prescriber's Guide remiten al inicio de la monografía («pág. N ss.»); Schatzberg se cita por capítulo. No prescriptivo.
"""
import math

from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, subtitle, para, chip, dot, GREEN, DEP, MAN  # noqa: F401
from pages33 import arrow
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note, card_row  # noqa: F401
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED  # noqa: F401
from pages54 import _tab
from pages87 import thermo
import pages57 as P57

PG = None
POS = {}


def pg_new(name):
    return POS[name]


def pgo(p151):
    return PG(p151)


LIGHT = (0.72, 0.71, 0.68)
GCOL = {'core': NAVY, 'ad': OCHRE, 'fk': TEAL, 'x': PURPLE, 'o': LIGHT}


def _n(v):
    s = ('%g' % v).replace('.', ',')
    if v >= 1000 and v == int(v):
        s = '{:,}'.format(int(v)).replace(',', '.')
    return s


def pki(k):
    return 9.0 - math.log10(k)


# ------------------------------------------------------------------ receptorama genérico
def receptorama(it, x0, t0, x1, title, rows, legend, foot, pitch=17.6, lo=4.0, hi=11.0, accent=NAVY, t1=None):
    """rows: (receptor, Ki, grupo, acción). Ki puede ser número, (min, max) para un intervalo de la ficha o ('>', v) para
    una cota inferior (sin afinidad medible). Devuelve la y final del panel."""
    h = 52 + len(rows) * pitch + 46 + 14 * len(legend) // 2 + 30
    t1 = t1 or t0 + h
    panel(it, x0, t0, x1, t1, title, accent=accent)
    xl, xb0 = x0 + 18, x0 + 104
    xb1 = xb0 + (x1 - x0) * 0.46
    top = t0 + 52

    def X(v):
        return xb0 + (xb1 - xb0) * (max(lo, min(hi, v)) - lo) / (hi - lo)
    for k, (r, ki, g, act) in enumerate(rows):
        yb = top + k * pitch
        it.append(text(xl, yb + 4, r, 'Roboto-Medium', 9.2, INK))
        col = GCOL[g]
        if isinstance(ki, tuple) and ki[0] == '>':
            v = pki(ki[1])
            it.append(rect_top(xb0, yb - 5, X(v), yb + 5, 2, fill=(0.90, 0.89, 0.86), stroke=col, lw=0.6))
            s = ('IC50 > %s nM' % _n(ki[1])) if act == 'IC50' else ('sin afinidad a %s nM' % _n(ki[1]))
            act = ''
            xe = X(v)
        elif isinstance(ki, tuple):
            a, b = pki(ki[1]), pki(ki[0])
            it.append(rect_top(xb0, yb - 5, X(a), yb + 5, 2, fill=col))
            it.append(rect_top(X(a), yb - 5, X(b), yb + 5, 2, fill=col, alpha=0.38))
            s = 'Ki %s–%s nM' % (_n(ki[0]), _n(ki[1]))
            xe = X(b)
        else:
            v = pki(ki)
            it.append(rect_top(xb0, yb - 5, X(v), yb + 5, 2, fill=col))
            s = '%s · Ki %s nM' % (('%.2f' % v).replace('.', ','), _n(ki))
            xe = X(v)
        if act:
            s += ' · ' + act
        it.append(text(xe + 6, yb + 3.5, s, 'Roboto-Regular', 8.4, GRAY))
    base = top + len(rows) * pitch + 2
    for v in range(int(lo), int(hi) + 1):
        it.append(line_top(X(v), base - 6, X(v), base, stroke=INK, lw=0.7))
        it.append(text(X(v) - 3, base + 11, '%d' % v, 'Roboto-Regular', 8.4, GRAY))
    it.append(line_top(xb0, base - 3, xb1, base - 3, stroke=INK, lw=0.7))
    it.append(text(xb0, base + 25, 'pKi = 9 − log10 Ki (nM); barra más larga, mayor afinidad.', 'Roboto-Regular', 8.6, GRAY))
    ly = base + 44
    lx = xl
    for k, (g, s) in enumerate(legend):
        x = xl if k % 2 == 0 else x0 + (x1 - x0) / 2
        if k % 2 == 0 and k:
            ly += 14
        it.append(rect_top(x, ly - 7, x + 10, ly + 3, 2, fill=GCOL[g]))
        it.append(text(x + 15, ly + 2, s, 'Roboto-Regular', 8.6, INK))
    del lx
    if foot:
        para(it, xl, ly + 18, foot, x1 - x0 - 36, size=8.8, lead=11.4, color=GRAY)
    return t1


def discourse(it, x0, t0, x1, t1, title, entries, size=9.2, lead=12.0, accent=OCHRE, where=''):
    """Discurso fechado: (año, obra y clave, texto)."""
    panel(it, x0, t0, x1, t1, title, accent=accent)
    xy, xd, xt = x0 + 18, x0 + 62, x0 + 76
    w = x1 - xt - 18
    y = t0 + 54
    y_first = y
    for yr, head, body in entries:
        dot(it, xd, y - 4, 3.0, accent)
        it.append(text(xy, y, '%d' % yr, 'Roboto-Bold', 10.0, accent))
        it.append(text(xt, y, head, 'Roboto-Bold', 9.4, NAVY))
        y = para(it, xt, y + lead + 1, body, w, size=size, lead=lead, color=INK) + 9
    it.append(line_top(xd, y_first - 2, xd, y - 18, stroke=accent, lw=0.8))
    if y > t1 + 4:
        L.WARN.append('%s: discurso hasta %.0f (panel hasta %.0f)' % (where, y, t1))
    return y


def blocks(it, x0, t0, x1, t1, title, items, accent=PURPLE, size=9.3, lead=12.4, where=''):
    """Panel con bloques (título, clave, texto)."""
    panel(it, x0, t0, x1, t1, title, accent=accent)
    y = t0 + 52
    for ttl, pill, body in items:
        it.append(text(x0 + 18, y, ttl, 'Roboto-Bold', 10.0, NAVY))
        if pill:
            chip(it, x0 + 26 + sw(ttl, 'Roboto-Bold', 10.0), y, pill, GRAY if pill.startswith('I') else OCHRE, size=8.2, pad=5)
        y = para(it, x0 + 18, y + 14, body, x1 - x0 - 36, size=size, lead=lead, color=INK) + 12
    if y > t1 + 4:
        L.WARN.append('%s: bloques hasta %.0f (panel hasta %.0f)' % (where, y, t1))
    return y


LEG = [('core', 'Base antipsicótica (D2, 5-HT2A)'), ('ad', 'Diana antidepresiva de los manuales'),
       ('fk', 'Mejores predictores (P322, 2012)'), ('o', 'Otros')]


def _recdisc(n, part, name, drug, rt, nkey, tagx, sub, rows, rfoot, disc, disctitle, conf, conftitle):
    it = new_page('%s: receptorama de la ficha y discurso por ediciones (2000–2024)' % drug, 'PARTE %s  ·  %s' % (part, rt),
                  tag_ok('F · %s (fuente única de Ki) | H · manuales fechados: %s | E · P322 | I · Ki no es efecto clínico | relación con pp. %d–%d y %d'
                         % (nkey, tagx, pg_new(name + 'time'), pg_new(name + 'file'), pg_new('fkreceptors'))), n)
    subtitle(it, sub)
    t0 = 128.0
    yr = receptorama(it, 50, t0, 560, 'Receptorama · ficha de la FDA (%s)' % nkey, rows, LEG, rfoot)
    blocks(it, 50, yr + 12, 560, 790, conftitle, conf, where=name + 'rec')
    discourse(it, 571, t0, 1141, 790, disctitle, disc, where=name + 'rec')
    return it


# ------------------------------------------------------------------ olanzapina
OLZ_KI = [('5-HT2A', 4, 'core', ''), ('5-HT6', 5, 'o', ''), ('H1', 7, 'fk', ''), ('5-HT2C', 11, 'ad', ''),
          ('D1–D4', (11, 31), 'core', 'intervalo común'), ('α1', 19, 'fk', ''), ('M4', 32, 'o', ''), ('M5', 48, 'o', ''),
          ('5-HT3', 57, 'o', ''), ('M1', 73, 'o', ''), ('M2', 96, 'o', ''), ('M3', 132, 'o', ''),
          ('GABA-A, BZD, β', ('>', 10000), 'o', '')]
OLZ_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, pág. 271)',
     'Risperidona y olanzapina empiezan a ocupar un papel coadyuvante importante en el trastorno bipolar; el uso prolongado está en estudio.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 411 y 694)',
     'Mejora el ánimo en el bipolar y en la depresión resistente, sobre todo con fluoxetina, «quizá» por el antagonismo 5-HT2C. Eficaz en '
     'la manía, en la prevención de la manía y en la depresión bipolar; la prevención de la depresión con atípicos está poco estudiada.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 77 y 208–209)',
     'La evidencia no permite llamarla eutimizante. Sola apenas difiere del placebo en la depresión bipolar; lo indicado es la OFC.'),
    (2010, 'Stahl, Illustrated (L11, pág. 116)', 'Sus efectos afectivos y cognitivos se deberían en parte al antagonismo 5-HT2C.'),
    (2013, 'Stahl, 4.ª ed. (L08, pág. 162)',
     'Se combina con fluoxetina para potenciar la acción antidepresiva en la depresión resistente y en la bipolar.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47)', 'En los ensayos de manía, eficacia comparable a la del litio y otros antimaníacos.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, págs. 188–189 y 260–261)',
     'Eficaz en la manía, con indicación de mantenimiento de la FDA; «probadamente ineficaz» sola en la depresión aguda. La OFC es '
     'eficaz, con datos escasos de un estudio diseñado para la olanzapina sola.'),
    (2021, 'Stahl, 5.ª ed. (L09, págs. 226 y 326)',
     'El D2 explica la manía y el mantenimiento; el 5-HT2C y un α2 más débil «podrían explicar» el efecto en la depresión, mayor con fluoxetina.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, pág. 559 ss.)",
     'Eficacia documentada en la depresión bipolar, «sobre todo» combinada con fluoxetina; la atribuye a la acción 5-HT2C.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49 y tabla 49-1)',
     'Primer antipsicótico de segunda generación con indicación de prevención de recaídas, superior al placebo en ambos polos. En la '
     'tabla, depresión: «X» con fluoxetina (aprobada) y «B» sola (al menos un ensayo doble ciego positivo).'),
]
OLZ_CONF = [
    ('La olanzapina sola en la depresión', 'E · H',
     'Ghaemi la da por «probadamente ineficaz» (L03, 2019); Schatzberg le asigna una «B» (L12, 2024), y el ensayo de 2012 separó del '
     'placebo en la MADRS (P773). La FDA no la autoriza sola en la depresión bipolar (N56).'),
    ('Un α2 que la ficha no cuantifica', 'H · F',
     'Stahl atribuye parte del efecto antidepresivo a un antagonismo α2 «más débil» (L09, 2021); la ficha no da ningún Ki α2 (N56). '
     'El 5-HT2C, invocado desde 2008, sí figura (Ki 11 nM).'),
    ('Qué prevalece', 'I',
     'Prevalecen los ensayos (P255, P773) y la red de 2023 (P84): efecto pequeño de la olanzapina sola y mayor de la OFC. La explicación '
     'por receptores es hipótesis (H) en todas las ediciones.'),
]


def olzrec(n, part):
    return _recdisc(n, part, 'of', 'Olanzapina', 'MONOGRAFÍA · OLANZAPINA IV', 'N56, 6-oct-2026',
                    'L26, L07, L01, L11, L08, L27, L03, L09, L10, L12',
                    'La ficha da la afinidad y no el mecanismo, que declara incierto; los manuales explican desde 2008 el efecto '
                    'antidepresivo por el 5-HT2C, y la discusión de fondo es si la olanzapina sola es antidepresiva.',
                    OLZ_KI, 'La ficha agrupa D1–D4 en un intervalo (banda clara). Mecanismo «incierto»; quizá antagonismo D2 y 5-HT2 '
                    '(N56, sección 12.1).', OLZ_DISC, 'Discurso de los manuales, por edición', OLZ_CONF, 'Discrepancias')


# ------------------------------------------------------------------ lurasidona
LUR_KI = [('5-HT2A', 0.5, 'core', 'antagonista'), ('5-HT7', 0.5, 'ad', 'antagonista'), ('D2', 1, 'core', 'antagonista'),
          ('5-HT1A', 6.4, 'ad', 'agonista parcial'), ('α2C', 11, 'ad', 'antagonista'), ('α2A', 41, 'ad', 'antagonista'),
          ('H1', ('>', 1000), 'fk', 'IC50'), ('M1', ('>', 1000), 'o', 'IC50')]
LUR_DISC = [
    (2008, 'Stahl, 3.ª ed. (L07, pág. 368)', 'Figura entre los antipsicóticos en desarrollo.'),
    (2010, 'Stahl, Illustrated (L11, pág. 142)',
     'En las fases finales de estudio en la esquizofrenia y en la manía bipolar; el 5-HT7 y el 5-HT1A «podrían explicar» acciones antidepresivas.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 165 y 199)',
     'La acción antidepresiva 5-HT7 es «plausible pero no probada»; hay datos recientes de eficacia «robusta» en la depresión bipolar, que '
     'el 5-HT7, el 5-HT1A y el α2 «sugieren teóricamente».'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47)', 'Dos ensayos controlados con placebo, positivos en la depresión del TB I.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, págs. 161–162, 185–186 y 266)',
     'Es la que más evidencia reúne en la depresión bipolar, por delante de aripiprazol y ziprasidona; probada también en la depresión '
     'mixta, con datos de mantenimiento.'),
    (2021, 'Stahl, 5.ª ed. (L09, pág. 236)', 'Mucho más usada en la depresión bipolar; menciona la combinación en desarrollo NRX-101.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, pág. 457 ss.)",
     'Potencial antidepresivo por el 5-HT7 en modelos animales; una de las mejor estudiadas en la depresión con rasgos mixtos. No está '
     'aprobada en la manía, aunque «casi todos» los atípicos lo están; aprobada desde los 10 años.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49 y tabla 49-1)',
     'Depresión: «X, Y» (aprobada en adultos y jóvenes). Manía y mantenimiento: «C», ensayos no controlados u opinión clínica.'),
]
LUR_CONF = [
    ('El 5-HT7, de plausible a explicación', 'H · F',
     'En 2013 la acción 5-HT7 era «plausible pero no probada» (L08); en 2021 se apoya en modelos animales (L10). La ficha da Ki 0,5 nM y '
     'antagonismo (N59), pero ningún ensayo clínico aísla ese receptor (I).'),
    ('La manía por extensión de clase', 'H · I',
     'La Prescriber\'s Guide recuerda que no está aprobada en la manía y la acerca a los demás atípicos (L10); Schatzberg le da una «C» en '
     'la manía y el mantenimiento (L12, 2024). La extrapolación de clase no sustituye al ensayo.'),
    ('Qué prevalece', 'I',
     'En la depresión del TB I prevalecen los ensayos y la ficha (p. %d; N59); en la manía y en la prevención solo hay opinión y uso clínico.'
     % 0),
]


def lurrec(n, part):
    conf = [c if c[0] != 'Qué prevalece' else (c[0], c[1], c[2].replace('p. 0', 'p. %d' % pg_new('luratime'))) for c in LUR_CONF]
    return _recdisc(n, part, 'lura', 'Lurasidona', 'MONOGRAFÍA · LURASIDONA IV', 'N59, rev. 1/2025',
                    'L07, L11, L08, L27, L03, L09, L10, L12',
                    'Nació como antipsicótico y se consolidó en la depresión bipolar; los manuales pasaron de llamar «plausible» '
                    'la vía 5-HT7 a usarla como explicación, sin un ensayo que la aísle.',
                    LUR_KI, 'Antagonista D2 y 5-HT2A, según la ficha (N59, sección 12.1); agonista parcial 5-HT1A. Sin afinidad '
                    'apreciable por H1 ni M1.', LUR_DISC, 'Discurso de los manuales, por edición', conf, 'Discrepancias')


# ------------------------------------------------------------------ aripiprazol
ARI_KI = [('D2', 0.34, 'core', 'agonista parcial'), ('D3', 0.8, 'o', ''), ('5-HT1A', 1.7, 'ad', 'agonista parcial'),
          ('5-HT2A', 3.4, 'core', 'antagonista'), ('5-HT2C', 15, 'ad', ''), ('5-HT7', 39, 'ad', ''), ('D4', 44, 'o', ''),
          ('α1', 57, 'fk', ''), ('H1', 61, 'fk', ''), ('SERT', 98, 'o', ''), ('Muscarínicos', ('>', 1000), 'o', 'IC50')]
ARI_DISC = [
    (2008, 'Stahl, 3.ª ed. (L07, pág. 421)', 'Eficaz en la manía; los primeros resultados en la depresión bipolar, «decepcionantes».'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 77 y 208)', 'La evidencia no permite llamarlo eutimizante.'),
    (2010, 'Stahl, Illustrated (L11, pág. 122)', 'Eficaz en los síntomas maníacos.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 159, 204 y 205)',
     'El 5-HT1A como mecanismo antidepresivo; se usa a menudo en la depresión bipolar aunque no está aprobado; el 5-HT1A y el 5-HT7 son '
     '«explicaciones teóricas».'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47)', 'Previene las recaídas maníacas, no las depresivas.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, págs. 120–121, 258 y 261–263)',
     'El ensayo de mantenimiento solo previno la manía, con diseño enriquecido; dos ensayos de depresión de 8 semanas separaron solo en '
     'las semanas 4–6, mejor con dosis bajas. Es un agonista dopaminérgico que puede causar manía.'),
    (2021, 'Stahl, 5.ª ed. (L09, págs. 326–327)', 'El 5-HT1A sería la base antidepresiva probable; no está aprobado en la depresión bipolar.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, pág. 53 ss.)",
     'El 5-HT2C, el 5-HT7 y el 5-HT1A podrían contribuir a la acción antidepresiva; se añade con frecuencia en la depresión bipolar.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49 y tabla 49-1)',
     'Sin diferencia en la recaída depresiva; la forma mensual supera al placebo. En la tabla, depresión bipolar «D»: evidencia mínima o '
     'ensayos fallidos (aprobado como adición en el TDM).'),
]
ARI_CONF = [
    ('Depresión: decepción, uso y «D»', 'E · H',
     'Stahl llamó «decepcionantes» los primeros resultados (L07, 2008) y en 2013 constató su uso frecuente sin aprobación (L08). '
     'Ghaemi describe dos ensayos que solo separaron a mitad de camino (L03, 2019); Schatzberg le da una «D» (L12, 2024).'),
    ('Antimaníaco o inductor de manía', 'H · F',
     'Ghaemi lo trata como agonista dopaminérgico capaz de inducir manía (L03), y a la vez es antimaníaco en los ensayos. La ficha lo '
     'describe como agonista parcial D2 y 5-HT1A y antagonista 5-HT2A (N58).'),
    ('Qué prevalece', 'I',
     'Prevalecen los ensayos: antimaníaco y preventivo de la manía, no de la depresión (red de 2021, P87). El 5-HT1A y el 5-HT7 siguen '
     'siendo hipótesis (H).'),
]


def arirec(n, part):
    return _recdisc(n, part, 'ari', 'Aripiprazol', 'MONOGRAFÍA · ARIPIPRAZOL IV', 'N58, rev. 1/2025',
                    'L07, L01, L11, L08, L27, L03, L09, L10, L12',
                    'El receptorama sugiere un antidepresivo (5-HT1A, 5-HT7, 5-HT2C) y los manuales lo repiten desde 2013; los ensayos '
                    'de depresión bipolar no lo confirmaron y la prevención es solo antimaníaca.',
                    ARI_KI, 'Agonista parcial D2 y 5-HT1A y antagonista 5-HT2A, según la ficha (N58, sección 12.1). Las demás '
                    'afinidades no tienen acción declarada.', ARI_DISC, 'Discurso de los manuales, por edición', ARI_CONF,
                    'Discrepancias')


# ------------------------------------------------------------------ risperidona (la ficha solo da intervalos)
RSP_KI = [('5-HT2 · D2 · α1 · α2 · H1', (0.12, 7.3), 'core', 'intervalo común'),
          ('5-HT1C · 5-HT1D · 5-HT1A', (47, 253), 'o', 'intervalo común'),
          ('D1 · sigma', (620, 800), 'fk', 'intervalo común'),
          ('Muscarínicos · β1 · β2', ('>', 10000), 'o', '')]
RSP_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, pág. 271)',
     'Con la olanzapina, empieza a ocupar un papel coadyuvante importante en el trastorno bipolar; el uso prolongado está en estudio.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 412–413)', 'Eficaz en la manía con dosis moderadas.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, pág. 207)', 'La describe como potente bloqueante α2.'),
    (2010, 'Stahl, Illustrated (L11, pág. 112)', 'La forma inyectable de acción prolongada, aprobada en el mantenimiento bipolar.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 172 y 385)', 'Más potente en α2C que en D2; el depósito, una opción en la ciclación rápida.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47)', 'Como adición, un ensayo positivo y otro negativo; el depósito previene las recaídas.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, págs. 102–103 y 197–198)',
     'Eficaz en la manía; menos estudiada y con menos beneficio en la depresión. El mecanismo α2 y noradrenérgico no se ha traducido en '
     'estudios clínicos.'),
    (2021, 'Stahl, 5.ª ed. (L09, págs. 222 y 234)',
     'El α2 «podría contribuir» al efecto antidepresivo, atenuado por el α1; indicada en la manía desde los 10 años y en el mantenimiento.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, pág. 687 ss.)", 'El antagonismo 5-HT7 podría contribuir a la acción antidepresiva.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49 y tabla 49-1)',
     'Mantenimiento «X» por la forma inyectable de liberación lenta; depresión «C», ensayos no controlados u opinión clínica.'),
]
RSP_CONF = [
    ('Un 5-HT7 que la ficha no recoge', 'H · F',
     'La Prescriber\'s Guide atribuye al antagonismo 5-HT7 una posible contribución antidepresiva (L10, 2021); la ficha de la FDA no da '
     'ningún dato 5-HT7 (N57).'),
    ('El α2, del mecanismo al ensayo', 'H',
     'Stahl la presenta como más potente en α2C que en D2 (L08, 2013) y en 2021 dice que el α2 «podría contribuir» (L09). Ghaemi señala '
     'que no se ha traducido en estudios clínicos (L03, 2019). La ficha solo da un intervalo común para 5-HT2, D2, α1, α2 y H1 (N57).'),
    ('Qué prevalece', 'I',
     'Antimaníaca y, en depósito, preventiva; en la depresión no hay ensayo que apoye la hipótesis α2 ni la 5-HT7.'),
]


def rsprec(n, part):
    return _recdisc(n, part, 'rsp', 'Risperidona', 'MONOGRAFÍA · RISPERIDONA IV', 'N57, 23-nov-2026',
                    'L26, L07, L01, L11, L08, L27, L03, L09, L10, L12',
                    'La ficha no da un Ki por receptor, sino tres intervalos; los manuales construyen sobre el α2 y el 5-HT7 una '
                    'hipótesis antidepresiva que ningún ensayo ha confirmado.',
                    RSP_KI, 'Las bandas reproducen los intervalos de la ficha: 0,12–7,3 nM para cinco receptores a la vez, 47–253 y '
                    '620–800 nM; sin afinidad a 10 µM por muscarínicos y β. No se puede ordenar el α2 frente al D2 con esta fuente.',
                    RSP_DISC, 'Discurso de los manuales, por edición', RSP_CONF, 'Discrepancias')


# ================================================================== cariprazina: patrón de tres láminas
Y0, GRID = 2009.5, tuple(range(2010, 2027))


def _ranged(fn, *a, **k):
    old = P57.Y0, P57.GRID
    P57.Y0, P57.GRID = Y0, GRID
    try:
        return fn(*a, **k)
    finally:
        P57.Y0, P57.GRID = old


def XC(y):
    return P57.TX0 + (y - Y0) * (P57.TX1 - P57.TX0) / (P57.Y1 - Y0)


def caxis(it, top):
    def draw():
        tx = P57.tx
        it.append(line_top(P57.TX0, top, P57.TX1, top, stroke=INK, lw=0.9))
        for y in GRID:
            it.append(line_top(tx(y), top - 4, tx(y), top + 4, stroke=INK, lw=0.9))
            s = '%d' % y
            it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
        it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
        it.append(text(66, top + 16, '2010–2026', 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def clane(*a, **k):
    return _ranged(P57.lane, *a, **k)


CMANIA = [
    (2015.0, 'Fase II, 3 semanas, 3–12 mg/d, 118 por brazo: YMRS −6,1 frente al placebo; acatisia del 22 frente al 6 %.', 'P580'),
    (2015.2, 'Fase III, 3 semanas, 497 aleatorizados, 3–6 o 6–12 mg/d: YMRS −6,1 y −5,9 frente al placebo; acatisia en ambos grupos.',
     'P925'),
    (2015.4, 'Fase III, 3 semanas, 158 frente a 154: separa desde el día 4; remisión del 51,9 frente al 34,9 %.', 'P581'),
    (2020.0, 'Metaanálisis de 7 ensayos: manía DME −0,52; remisión OR 2,05 y respuesta OR 2,31.', 'P582'),
    (2024.6, 'Red de 12 ensayos (6.477 pacientes, esquizofrenia y TB mezclados): YMRS −5,72 y MADRS −1,78 frente al placebo.', 'P544'),
]
CDEP = [
    (2016.0, 'Fase II, 8 semanas, 571: MADRS −4,0 con 1,5 mg; 3 mg, no significativa tras el ajuste.', 'P884'),
    (2019.0, 'Fase III, 480: −2,5 con 1,5 mg y −3,0 con 3 mg, ambas significativas.', 'P885'),
    (2020.0, 'Fase III, 493: −2,5 con 1,5 mg; 3 mg, no significativa.', 'P886'),
    (2020.2, 'Fase II, TB I y II, 233, dosis flexibles: ninguna separó del placebo.', 'P887'),
    (2020.4, 'Post hoc de 1.383: con síntomas maníacos separan ambas dosis; sin ellos, solo 1,5 mg.', 'P888'),
    (2020.6, 'Metaanálisis: depresión DME −0,26 con 1,5 mg y −0,21 con 3 mg, efectos pequeños.', 'P582'),
    (2024.0, 'Red de los antipsicóticos aprobados por la FDA en la depresión bipolar: supera al placebo en la remisión.', 'P560'),
    (2024.3, 'Retirada aleatorizada, 440 estables: recaída del 17,9 % (3 mg), 16,8 % (1,5 mg) y 19,7 % (placebo); sin diferencia.',
     'P583'),
]


def caritime(n, part):
    it = new_page('Cariprazina: la evidencia, de 2015 a 2024', 'PARTE %s  ·  MONOGRAFÍA · CARIPRAZINA I' % part,
                  tag_ok('E · P580, P581, P925 (2015), P582 (2020), P884–P888 (2016–2020), P544, P560, P583 (2024) | I · dos carriles | '
                         'relación con pp. %d, %d y %d' % (pg_new('cari'), pg_new('caribd'), pg_new('carifile'))), n)
    subtitle(it, 'Tres ensayos de manía en 2015 y tres de depresión del TB I entre 2016 y 2020, con efectos pequeños en la depresión; '
                 'el ensayo de mantenimiento de 2024 no separó del placebo.')
    caxis(it, 140)
    m = sorted(CMANIA, key=lambda e: e[0])
    mcol = [430, 640, 850, 850, 640]
    m = [(e[0], e[1], e[2], c - XC(e[0])) for c, e in zip(mcol, m)]
    clane(it, 158, 420, 'Manía', 'Ensayos con placebo, metaanálisis y redes, por año de publicación.', RED, m, width=200, size=9.0, lead=10.9)
    d = sorted(CDEP, key=lambda e: e[0])
    dcol = [430, 640, 640, 850, 850, 850, 222, 222]
    d = [(e[0], e[1], e[2], c - XC(e[0])) for c, e in zip(dcol, d)]
    clane(it, 426, 700, 'Depresión y prevención', 'Ensayos en la depresión del TB I, post hoc, redes y retirada aleatorizada.',
          PURPLE, d, width=200, size=9.0, lead=10.9)
    note(it, 50, 712, 1141, 'Lectura del atlas',
         ['Casi todo el expediente lo financió el fabricante. La eficacia antimaníaca descansa en tres ensayos de 3 semanas y es de tamaño '
          'medio (P582); en la depresión, la dosis que separa es la de 1,5 mg y el efecto es pequeño (P884–P886). La prevención no se '
          'demostró (P583). Las cifras de la ficha y la comparación con el discurso están en las pp. %d y %d.'
          % (pg_new('cariguides'), pg_new('carifile'))], kind='info', where='caritime')
    return it


CREG = [
    (2015.7, 'FDA: Vraylar, aprobado en la esquizofrenia y en los episodios maníacos o mixtos del TB I en adultos.', 'N78'),
    (2018.2, 'CANMAT/ISBD: primera línea en la manía; segunda línea en la depresión del TB I.', 'P91'),
    (2019.4, 'FDA, 24-may-2019: depresión del TB I en adultos, con tres ensayos de 6 y 8 semanas.', 'N74'),
    (2023.0, 'Actualización de autores de CANMAT/ISBD: primera línea en la depresión del TB I; vínculos declarados con el fabricante.',
     'P201'),
    (2025.9, 'Ficha FDA de 18-dic-2025: manía de 10 a 17 años por extrapolación y adición en el TDM; ninguna indicación de mantenimiento '
             'en el TB.', 'N78'),
    (2026.4, 'España: Reagila, autorizada solo en la esquizofrenia; en el TB, uso fuera de ficha.', 'D10'),
]
CDISC = [
    (2010.0, 'Stahl, Illustrated: en estudio; «más agonista que el aripiprazol».', 'L11 · pág. 143'),
    (2013.0, 'Stahl, 4.ª ed.: «más antagonista en D2 que el aripiprazol»; eficacia preliminar en la manía; potencial 5-HT1A.',
     'L08 · págs. 159, 171 y 210'),
    (2017.0, 'Schatzberg, 5.ª ed.: tres ensayos de manía; el agonismo parcial 5-HT1A «podría contribuir» al efecto antidepresivo '
             '(dato preclínico).', 'L27 · caps. 34 y 47'),
    (2019.0, 'Ghaemi: probada en la manía, no en la depresión; los beneficios del D3, «poco claros y especulativos».',
     'L03 · págs. 121 y 162'),
    (2021.0, 'Stahl, 5.ª ed.: «muy eficaz» en la depresión bipolar con dosis bajas; el agonismo parcial D3, su rasgo más distintivo.',
     'L09 · pág. 240'),
    (2021.5, 'Prescriber\'s Guide, 7.ª ed.: «quizá una de las mejores opciones» en todo el espectro bipolar; agonismo parcial D3 '
             'funcional in vivo.', 'L10 · pág. 137 ss.'),
    (2024.0, 'Schatzberg, 6.ª ed.: «agonista parcial» en el apartado de manía y «antagonista parcial» en el de depresión; mantenimiento '
             '«D» en su tabla.', 'L12 · cap. 49'),
]


def cariguides(n, part):
    it = new_page('Cariprazina: autorizaciones, guías y discurso (2010–2026)', 'PARTE %s  ·  MONOGRAFÍA · CARIPRAZINA II' % part,
                  tag_ok('F · N74, N78, D10 | G · P91, P201 | H · L11 (2010), L08 (2013), L27 (2017), L03 (2019), L09 y L10 (2021), L12 (2024), '
                         'fechados | I · cada carril por separado | relación con pp. %d y %d' % (pg_new('caritime'), pg_new('guidemetro'))), n)
    subtitle(it, 'En EE. UU. cubre la manía y la depresión del TB I, no el mantenimiento; en España solo la esquizofrenia. Los manuales '
                 'cambian de opinión sobre su acción en D2 y convierten el D3 en argumento.')
    caxis(it, 140)
    cols = [222, 430, 640, 850, 850, 640]
    reg = [(e[0], e[1], e[2], c - XC(e[0])) for c, e in zip(cols, sorted(CREG, key=lambda e: e[0]))]
    clane(it, 158, 400, 'Autorizaciones y guías', 'FDA, AEMPS y CANMAT/ISBD.', TEAL, reg, width=200, size=9.0, lead=10.9)
    dcols = [222, 222, 430, 430, 640, 850, 850]
    disc = [(e[0], e[1], e[2], c - XC(e[0])) for c, e in zip(dcols, sorted(CDISC, key=lambda e: e[0]))]
    clane(it, 406, 700, 'Discurso de manuales', 'Opinión de experto fechada (H): Stahl, Ghaemi y Schatzberg.', OCHRE, disc,
          width=200, size=9.0, lead=10.9)
    note(it, 50, 712, 1141, 'Qué prevalece',
         ['Lectura (I): la ficha y los ensayos fijan lo probado, manía y depresión del TB I. La primera línea en la depresión procede de '
          'una actualización de autores con vínculos declarados (P201), no de una edición oficial de la guía. La opinión de 2021 sobre '
          '«todo el espectro» es anterior al ensayo de mantenimiento negativo (P583).'], kind='info', where='cariguides')
    return it


CARI_KI = [('D3', 0.085, 'x', 'agonista parcial'), ('D2L', 0.49, 'core', 'agonista parcial'), ('5-HT2B', 0.58, 'o', 'antagonista'),
           ('D2S', 0.69, 'core', 'agonista parcial'), ('5-HT1A', 2.6, 'ad', 'agonista parcial'),
           ('5-HT2A', 18.8, 'core', 'antagonista'), ('H1', 23.2, 'fk', ''), ('5-HT2C', 134, 'o', ''), ('α1A', 155, 'fk', ''),
           ('Muscarínicos', ('>', 1000), 'o', 'IC50')]


def carifile(n, part):
    it = new_page('Cariprazina: la ficha, el receptorama y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · CARIPRAZINA III' % part,
                  tag_ok('F · N78 (fuente única de la ficha y de los Ki) | E · P580, P581, P925, P583 | H · L03, L08–L12, L27 | I · Ki no es efecto clínico'), n)
    subtitle(it, 'La ficha la describe como agonista parcial D3, D2 y 5-HT1A con mecanismo desconocido; los manuales discrepan sobre su '
                 'acción en D2 y sobre el valor del D3.')
    t0, t1 = 128.0, 520.0
    panel(it, 50, t0, 600, t1, 'Ficha de fuente única · FDA, Vraylar (N78; 18-dic-2025)', accent=NAVY)
    rows = [
        ('Indicación', 'Esquizofrenia desde los 13 años; episodios maníacos o mixtos del TB I en adultos y de 10 a 17 años; depresión del TB '
                       'I en adultos; adición en el TDM. Ninguna indicación de mantenimiento en el TB.'),
        ('Manía', 'Tres ensayos de 3 semanas: YMRS −6,1 con 3–6 mg y −5,9 con 6–12 mg (n = 492; P925), −6,1 (n = 235; P580) y −4,3 '
                  '(n = 310; P581) frente al placebo. Dosis máxima de 6 mg: más no añadió beneficio.'),
        ('Depresión', 'Tres ensayos (estudios 7–9): con 1,5 mg, la MADRS separó del placebo a la semana 6 en los tres.'),
        ('Pediatría', 'Manía de 10 a 17 años por extrapolación de la eficacia en adultos, con datos de cinética y seguridad (sección 8.4); '
                      'inicio con 0,5 mg, objetivo de 3–4,5 mg, máximo de 4,5 mg.'),
        ('Acatisia', 'Manía: 5 % con placebo, 20 % con 3–6 mg y 21 % con 9–12 mg; extrapiramidalismo, 12, 26 y 29 %. Depresión: acatisia '
                     'del 2, 6 y 10 % con placebo, 1,5 y 3 mg.'),
        ('Mecanismo', 'Desconocido. Los metabolitos DCAR y DDCAR son equipotentes con el fármaco original.'),
    ]
    _tab(it, 68, t0 + 52, [84, 430], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.1, lead=11.3, pad=3.6,
         where='carifile-ficha', ymax=t1 - 8)
    receptorama(it, 611, t0, 1141, 'Receptorama · ficha de la FDA (N78)', CARI_KI,
                [('core', 'Base antipsicótica (D2, 5-HT2A)'), ('ad', 'Diana antidepresiva de los manuales'),
                 ('x', 'Rasgo distintivo según Stahl'), ('fk', 'Mejores predictores (P322, 2012)'), ('o', 'Otros')],
                'Agonista parcial en D3, D2 y 5-HT1A; antagonista en 5-HT2B y 5-HT2A (N78, sección 12.1).', t1=t1)
    tq = card_row(it, [
        dict(title='¿Agonista o antagonista en D2?', pill='H · F', body=[
            'Stahl la presentó como «más agonista que el aripiprazol» (L11, pág. 143, 2010) y tres años después como «más antagonista en '
            'D2» que él (L08, pág. 210, 2013). Schatzberg la llama agonista parcial en la manía y antagonista parcial en la depresión '
            '(L12, cap. 49, 2024). La ficha dice agonista parcial y mecanismo desconocido (N78).']),
        dict(title='D3: rasgo distintivo o especulación', pill='H · I', body=[
            'Para Stahl, el agonismo parcial D3 es lo que más la distingue (L09, pág. 240; L10, 2021); para Ghaemi, sus beneficios son '
            '«poco claros y especulativos» (L03, pág. 121, 2019). La afinidad por D3 es un dato de ficha (Ki 0,085 nM); su efecto '
            'clínico es hipótesis (H).']),
        dict(title='Prevención: de la mejor opción a la «D»', pill='E · I', body=[
            'En 2021 la Prescriber\'s Guide la situaba entre las mejores opciones de todo el espectro (L10). En 2024 la retirada '
            'aleatorizada no separó del placebo (P583) y Schatzberg le asigna una «D» en el mantenimiento (L12, tabla 49-1). La FDA no '
            'la autoriza en esa fase (N78).'])],
        532, X3, where='carifile', bsize=9.8, lead=13.2)
    note(it, 50, tq + 12, 1141, 'Qué prevalece',
         ['Lectura (I): en la manía y en la depresión del TB I prevalecen los ensayos y la ficha; en la prevención, el ensayo negativo de '
          '2024 prevalece sobre la opinión de 2021. El agonismo D3 sigue siendo una hipótesis mecanicista sin ensayo que la contraste.'],
         kind='info', where='carifile')
    return it


# ================================================================== termómetros
MIX1 = [
    (2, 2012, 'Fountoulakis y colaboradores (P227)', 'Valproato y carbamazepina, eficaces en el episodio mixto agudo; la eficacia del litio, dudosa.', True),
    (6, 2000, 'Goodwin y Ghaemi (P260 [δ])', 'Citan un ensayo aleatorizado en la manía mixta: respuesta del 70 % con valproato frente al 40 % con litio.', False),
    (6, 2015, 'Fountoulakis (L14, pág. 477)', 'En su tabla del episodio mixto DSM-IV, el litio consta como «no» en el componente maníaco.', False),
    (6, 2017, 'Ghaemi (L05, feb. 2017)', 'Aun así, el litio sería el fármaco de elección «en igualdad de condiciones».', False),
]
MIX2 = [
    (1, 2021, 'CANMAT/ISBD, rasgos mixtos (P142)', 'Ninguna opción de primera línea para la manía ni para la depresión con rasgos mixtos; en el '
     'episodio mixto DSM-IV, aripiprazol y asenapina.', True),
    (2, 2017, 'Rosenblat y McIntyre (P225)', 'La lurasidona, único antipsicótico en monoterapia con eficacia demostrada en el TDM con rasgos '
     'mixtos; lo demás procede de subgrupos post hoc.', False),
    (2, 2018, 'Verdolini y colaboradores (P230)', 'Seis guías con AGREE II: coinciden en retirar el antidepresivo en monoterapia; la olanzapina '
     'tiene la mejor evidencia.', False),
    (2, 2025, 'Xiao y colaboradores (P232)', 'Siete ensayos en depresión con rasgos mixtos; solo el de lumateperona los tuvo como objetivo '
     'primario preespecificado.', False),
    (6, 2015, 'Fountoulakis (L14, pág. 477)', 'Solo aripiprazol y carbamazepina constan como eficaces en los dos componentes del episodio mixto.', False),
]


def mixthermo(n, part):
    it = new_page('Termómetro de discrepancia: el tratamiento de lo mixto', 'PARTE %s  ·  MIXTICIDAD · TRATAMIENTO' % part,
                  tag_ok('I · regla del atlas (p. %d) | E · P227 (2012), P225 (2017), P230 (2018), P232 (2025) | G · P142 (2021) | H · L14 (2015), '
                         'L05 (2017), P260 [δ] | relación con pp. %d–%d' % (pg_new('thermoguide'), pg_new('mixtx'), pg_new('ghaemimixed'))), n)
    subtitle(it, 'En lo mixto chocan la opinión de experto y las revisiones; el termómetro coloca cada posición en la escala E1–E7 y dice '
                 'cuál prevalece y por qué.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 590, t1, '¿Litio o valproato en la manía mixta?', accent=MAN)
    yb = thermo(it, 68, t0 + 60, 572, MIX1)
    para(it, 68, max(yb + 8, t1 - 62), 'La revisión de 2012 (E2) prevalece sobre las tres opiniones (E6). La de Ghaemi no se apoya en un '
         'dato nuevo: mantiene el litio por razones de conjunto, no por su eficacia en el episodio mixto.', 504, size=9.0, lead=12.0, color=GRAY)
    panel(it, 604, t0, 1141, t1, '¿Qué tiene mejor evidencia en lo mixto?', accent=DEP)
    yb = thermo(it, 622, t0 + 60, 1123, MIX2)
    para(it, 622, max(yb + 8, t1 - 62), 'Manda la guía (E1): no hay primera línea. Las revisiones posteriores no la contradicen; la de 2025 '
         'añade el único ensayo con los rasgos mixtos como objetivo primario.', 482, size=9.0, lead=12.0, color=GRAY)
    tq = card_row(it, [
        dict(title='Post hoc frente a preespecificado', pill='E · I', body=[
            'Casi toda la evidencia en lo mixto procede de subgrupos post hoc de ensayos de manía o de depresión (P225, P232). Un subgrupo '
            'genera la hipótesis; solo un ensayo con los rasgos mixtos como objetivo primario la contrasta.']),
        dict(title='Episodio mixto o rasgos mixtos', pill='F · I', body=[
            'Las tablas de 2014–2015 usan el episodio mixto del DSM-IV, con manía y depresión completas (L14); las guías y revisiones '
            'posteriores, el especificador del DSM-5. Las dos preguntas no tratan exactamente del mismo paciente.']),
        dict(title='Lo que coincide', pill='E', body=[
            'Desde 2012 las revisiones coinciden en no usar el antidepresivo en monoterapia ante rasgos mixtos y en preferir '
            'antipsicóticos o valproato (P227, P230). En eso no hay discrepancia que medir.'])],
        572, X3, where='mixthermo', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('mixthermo: tarjetas hasta %.0f' % tq)
    return it


AD1 = [
    (2, 2004, 'Gijsman y colaboradores (P212)', 'Ensayos aleatorizados: viraje del 3,8 % con antidepresivo frente al 4,7 % con placebo.', False),
    (2, 2011, 'Sidor y MacQueen (P257)', 'Quince estudios y 2.373 pacientes: viraje no aumentado.', True),
    (2, 2026, 'revisión sistemática sin metaanálisis (P904)', 'Veintinueve estudios: más viraje en el TB que en el TDM, con tricíclicos, '
     'venlafaxina y antidepresivo en monoterapia; sin estimación conjunta.', False),
    (4, 2014, 'registro sueco (P38)', 'Antidepresivo en monoterapia: HR de manía 2,83; con eutimizante, 0,79.', False),
    (6, 2008, 'Fountoulakis (P206)', 'Viraje del 14 % con antimaníaco y del 25 % sin él; nunca en monoterapia.', False),
    (6, 2019, 'Ghaemi (L03, cap. 19)', 'Viraje y aceleración de ciclos en torno a un cuarto de los pacientes.', False),
]
AD2 = [
    (2, 2004, 'Gijsman y colaboradores (P212)', 'Metaanálisis favorable a los antidepresivos a corto plazo.', False),
    (2, 2011, 'Sidor y MacQueen (P257)', 'No superiores al placebo ni al tratamiento estándar en la depresión bipolar aguda.', True),
    (3, 2007, 'STEP-BD (P256)', 'Recuperación duradera del 23,5 % con antidepresivo añadido frente al 27,3 % con placebo (p = 0,40).', False),
    (6, 2008, 'Fountoulakis (P206)', 'La fluoxetina tiene eficacia probada, sobre todo combinada con olanzapina.', False),
    (6, 2019, 'Ghaemi (L03, cap. 19)', '«Ineffective at best and harmful at worst»: sin eficacia aguda ni preventiva.', False),
]


def adthermo(n, part):
    it = new_page('Termómetro de discrepancia: antidepresivos en el trastorno bipolar', 'PARTE %s  ·  MODULADORES · ANTIDEPRESIVOS' % part,
                  tag_ok('I · regla del atlas (p. %d) | E · P212 (2004), P256 (2007), P257 (2011), P38 (2014), P904 (2026) | H · P206 (2008), '
                         'L03 (2019) | relación con pp. %d–%d y %d' % (pg_new('thermoguide'), pg_new('fkadrule'), pg_new('switch26'), pg_new('adghaemi'))), n)
    subtitle(it, 'Dos preguntas en las que la regla de 2008 y la opinión de 2019 chocan con las síntesis: si el antidepresivo añadido vira y '
                 'si mejora la depresión bipolar.')
    t0, t1 = 128.0, 590.0
    panel(it, 50, t0, 590, t1, '¿Aumenta el viraje el antidepresivo añadido?', accent=MAN)
    yb = thermo(it, 68, t0 + 60, 572, AD1)
    para(it, 68, max(yb + 8, t1 - 74), 'A igual nivel (E2), el metaanálisis de 2011 prevalece sobre el de 2004 y coincide con él; la revisión '
         'de 2026 no estima un riesgo conjunto. El registro (E4) añade lo que los ensayos no miden: el riesgo de la monoterapia.', 504,
         size=9.0, lead=12.0, color=GRAY)
    panel(it, 604, t0, 1141, t1, '¿Mejora la depresión bipolar?', accent=DEP)
    yb = thermo(it, 622, t0 + 60, 1123, AD2)
    para(it, 622, max(yb + 8, t1 - 74), 'El metaanálisis de 2011 (E2), que incluye STEP-BD, prevalece sobre el de 2004. Las dos opiniones '
         '(E6) quedan a un lado y a otro del dato: la de 2008 por la OFC, la de 2019 por la falta de eficacia.', 482, size=9.0, lead=12.0,
         color=GRAY)
    note(it, 50, 604, 1141, 'Qué prevalece y qué no se deduce',
         ['Lectura (I): en ensayos breves y con antimaníaco, el viraje no aumenta y el beneficio tampoco (P257). La monoterapia es otra '
          'pregunta: el registro sueco señala un riesgo que los ensayos no recogen (P38). Las cifras del 14 y el 25 %% de 2008 proceden de un '
          'análisis intermedio y de una serie retrospectiva (p. %d). Las guías mantienen indicaciones restringidas; la lámina no deduce '
          'ninguna pauta.' % pg_new('fkadrule')], kind='info', where='adthermo')
    return it


POL1 = [
    (2, 2021, 'red de Kishi (P87)', 'En monoterapia, superior al placebo en cualquier episodio, en la recurrencia depresiva y en la maníaca.', True),
    (2, 2012, 'índice de polaridad (P89)', 'Índice de 2,98: previene más la manía que la depresión.', False),
    (6, 2007, 'Goodwin y Jamison (L13, págs. 709–710)', 'En la retirada aleatorizada, el 75 % de las recaídas con placebo llega en 1–2 meses: '
     'eficacia de continuación, no de profilaxis.', False),
    (6, 2015, 'Fountoulakis (L14, pág. 562)', 'El efecto preventivo no se limitaría a quienes respondieron en la fase aguda.', False),
    (6, 2024, 'Schatzberg, 6.ª ed. (L12, cap. 49)', 'Superior al placebo en la prevención de ambos polos.', False),
]
POL2 = [
    (2, 2021, 'red de Kishi (P87)', 'En monoterapia, superior al placebo en cualquier episodio y en la manía, no en la depresión; igual la '
     'forma mensual.', True),
    (2, 2012, 'índice de polaridad (P89)', 'Índice de 4,38: perfil antimaníaco.', False),
    (2, 2017, 'revisión de mantenimiento (P724)', 'Los ensayos de mantenimiento con antipsicóticos de segunda generación usan casi siempre '
     'diseños enriquecidos.', False),
    (6, 2019, 'Ghaemi (L03, pág. 258)', 'El ensayo de mantenimiento solo previno los episodios maníacos; el diseño enriquecido limita la '
     'generalización.', False),
    (6, 2024, 'Schatzberg, 6.ª ed. (L12, cap. 49)', 'Sin diferencia en la recaída depresiva; la forma mensual supera al placebo.', False),
]


def polthermo(n, part):
    it = new_page('Termómetro de discrepancia: qué polo previene cada fármaco', 'PARTE %s  ·  EFICACIA · MANTENIMIENTO' % part,
                  tag_ok('I · regla del atlas (p. %d) | E · P87 (2021), P89 (2012), P90 (2021), P724 (2017) | H · L13 (2007), L14 (2015), L03 (2019), '
                         'L12 (2024) | relación con pp. %d, %d y %d' % (pg_new('thermoguide'), pgo(130), pgo(131), pg_new('maintain'))), n)
    subtitle(it, 'La olanzapina y el aripiprazol tienen indicación de mantenimiento; las fuentes discrepan sobre qué polo previenen y sobre '
                 'si un diseño enriquecido demuestra prevención.')
    t0, t1 = 128.0, 572.0
    panel(it, 50, t0, 590, t1, '¿Previene la olanzapina los dos polos?', accent=TEAL)
    yb = thermo(it, 68, t0 + 60, 572, POL1)
    para(it, 68, max(yb + 8, t1 - 62), 'La red de 2021 (E2) prevalece y va con la lectura de 2015 y de 2024. La crítica de 2007 no desaparece: '
         'los ensayos de la red comparten el diseño de retirada que la motivó.', 504, size=9.0, lead=12.0, color=GRAY)
    panel(it, 604, t0, 1141, t1, '¿Qué polo previene el aripiprazol?', accent=PURPLE)
    yb = thermo(it, 622, t0 + 60, 1123, POL2)
    para(it, 622, max(yb + 8, t1 - 62), 'Aquí las fuentes coinciden: la red (E2), el índice de polaridad y las dos opiniones apuntan a una '
         'prevención antimaníaca. La discrepancia es solo de diseño.', 482, size=9.0, lead=12.0, color=GRAY)
    tq = card_row(it, [
        dict(title='El índice de polaridad, a prueba', pill='E', body=[
            'El índice ordena los fármacos por el cociente entre el NNT para prevenir la depresión y el NNT para prevenir la manía (P89). '
            'En una muestra naturalista italiana, la polaridad predominante del paciente no se asoció con el índice del fármaco que '
            'recibía (P90, 2021).']),
        dict(title='Diseño enriquecido', pill='E · I', body=[
            'Casi todos los ensayos de mantenimiento con antipsicóticos aleatorizan a quienes respondieron en la fase aguda (P724). '
            'Miden si se recae al retirar el fármaco que indujo la respuesta, y eso no equivale a una profilaxis desde la eutimia.']),
        dict(title='Qué prevalece', pill='I', body=[
            'En la prevención mandan las redes y los metaanálisis (P87, P88) sobre los ensayos aislados y las opiniones. Prevenir '
            'cualquier episodio no implica proteger cada polo: se lee polo a polo (p. %d).' % pgo(130)])],
        584, X3, where='polthermo', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('polthermo: tarjetas hasta %.0f' % tq)
    return it


# ================================================================== árbol de derivación de los modelos (cap. 3)
# columnas por periodo; filas dentro de cada banda
COLS = ['1899–1921', '1957–1985', '1986–1992', '1993–2005', '2006–2010', '2011–2017', '2018–2025']
CX0, CW, BW, BH = 186.0, 136.0, 124.0, 42.0
BANDS = [('A', 'Eje maníaco-depresivo', 3, NAVY), ('B', 'Curso y progresión', 3, OCHRE),
         ('C', 'Mecanismo y temperamento', 3, TEAL), ('D', 'Marcos dimensionales', 2, PURPLE)]
NODES = {   # id: (banda, columna, fila, título, texto, clave)
    'kra': ('A', 0, 1, 'Kraepelin', 'Enfermedad maníaco-depresiva unitaria, con estados mixtos', 'P07 · P10'),
    'wey': ('A', 0, 2, 'Weygandt, 1899', 'Estados mixtos; ACE lo retoma en 2018', 'P74'),
    'leo': ('A', 1, 0, 'Leonhard y DSM-III', 'Bipolar frente a unipolar (1957; 1980)', 'P07 · P10 · P17'),
    'aki': ('A', 2, 1, 'Akiskal, 1987', 'Espectro bipolar blando', 'P923'),
    'k92': ('A', 2, 2, 'Koukopoulos, 1992', 'Síndrome depresivo mixto', 'P10'),
    'jof': ('A', 3, 0, 'Joffe y cols., 1999', 'Dos enfermedades con mecanismos propios', 'P240'),
    'spe': ('A', 3, 1, 'Espectro, 1999–2003', 'Revisiones del espectro bipolar', 'P77 · P78'),
    'gha': ('A', 4, 1, 'Ghaemi y Baldessarini', 'Espectro kraepeliniano (2007): defiende a Kraepelin', 'P241'),
    'k06': ('A', 4, 2, 'Koukopoulos, 2006', 'Primacía de la manía', 'L13, pág. 15'),
    'coc': ('A', 6, 1, 'Cochran y Vineyard', 'Sistema dinámico de dimensiones latentes (2025)', 'P239'),
    'pos': ('B', 2, 0, 'Post, 1986–1990', 'Kindling: parte del acortamiento descrito por Kraepelin', 'L13, pág. 128'),
    'fav': ('B', 3, 2, 'Fava y Kellner, 1993', 'Primeros estadios del episodio maníaco', 'P843'),
    'mcg': ('B', 4, 0, 'McGorry, 2006', 'Estadificación transdiagnóstica', 'P843'),
    'ber': ('B', 4, 1, 'Berk, 2007', 'Acuña «neuroprogresión»', 'P843'),
    'kap': ('B', 4, 2, 'Kapczinski, 2009', 'Estadios por funcionamiento y carga alostática', 'P82'),
    'age': ('B', 5, 0, 'Envejecimiento acelerado', 'Integra los hallazgos biológicos (2014)', 'P844'),
    'duf': ('B', 5, 1, 'Duffy, 2014', 'Dos trayectorias en hijos de bipolares', 'P843'),
    'dop': ('C', 1, 0, 'Dopamina, años setenta', 'Hiperdopaminergia de la manía', 'P845'),
    'gra': ('C', 1, 1, 'Gray, 1982', 'Sistema de activación conductual', 'L13, pág. 331'),
    'dep': ('C', 2, 1, 'Depue e Iacono, 1988', 'Aproximación a la recompensa y manía', 'L13, pág. 331'),
    'zei': ('C', 2, 2, 'Wehr 1987; Ehlers 1988', 'Zeitgebers sociales y ritmos', 'L13, pág. 671'),
    'joh': ('C', 3, 1, 'Lozano y Johnson, 2001', 'Rasgos de aproximación: 39 pacientes', 'L13, pág. 332'),
    'fra': ('C', 3, 2, 'Frank, 1994', 'IPSRT: terapia de ritmos sociales', 'L13, pág. 901'),
    'hom': ('C', 5, 0, 'Modelo homeostático', 'D2/3 y transportador (2017)', 'P845'),
    'rdo': ('D', 4, 0, 'RDoC, NIMH, 2009', 'Dimensiones que cruzan categorías', 'P81'),
    'pfa': ('D', 5, 0, 'Factor p, 2014', 'Una dimensión general', 'P80'),
    'hit': ('D', 5, 1, 'HiTOP, 2017', 'Jerarquía de dimensiones', 'P79'),
    'ace': ('D', 6, 0, 'Modelo ACE, 2018', 'Actividad, cognición y emoción; retoma a Weygandt', 'P75 · P76'),
}
EDGES = [   # (origen, destino, tipo): d = derivación declarada; r = ruptura declarada; i = enlace trazado por el atlas
    ('kra', 'leo', 'r'), ('leo', 'jof', 'i'), ('kra', 'aki', 'i'), ('aki', 'spe', 'd'), ('spe', 'gha', 'i'),
    ('kra', 'k92', 'i'), ('k92', 'k06', 'i'),
    ('pos', 'ber', 'i'), ('fav', 'mcg', 'd'), ('mcg', 'ber', 'd'), ('ber', 'kap', 'd'), ('kap', 'age', 'd'), ('kap', 'duf', 'd'),
    ('dop', 'hom', 'd'), ('gra', 'dep', 'd'), ('dep', 'joh', 'd'), ('zei', 'fra', 'd'),
    ('pfa', 'hit', 'd'),
]
ECOL = {'d': NAVY, 'r': RED, 'i': GRAY}


def modeltree(n, part):
    it = new_page('Árbol de derivación de los modelos', 'PARTE %s  ·  MODELOS · SÍNTESIS' % part,
                  tag_ok('E · H · fuentes de cada modelo (P07–P845, L13) | I · trazo discontinuo: enlace que traza el atlas | G · columnas por '
                         'periodo, sin escala | relación con pp. %d y %d–%d' % (pg_new('modelmatrix'), pgo(13), pg_new('dopamine'))), n)
    subtitle(it, 'Qué modelo deriva de cuál: cuatro linajes que arrancan de Kraepelin, de la farmacología, de la neuropsicología y de la '
                 'crítica de las categorías, cada relación con su fuente.')
    top = 132.0
    # cabeceras de columna
    for k, c in enumerate(COLS):
        x = CX0 + k * CW
        it.append(text(x + BW / 2 - sw(c, 'Roboto-Bold', 9.4) / 2, top + 6, c, 'Roboto-Bold', 9.4, NAVY))
    it.append(line_top(CX0, top + 14, CX0 + 7 * CW - 12, top + 14, stroke=LINE, lw=0.8))
    rowh = BH + 4
    y = top + 24
    BY = {}
    for b, lab, nr, col in BANDS:
        h = nr * rowh + 6
        it.append(rect_top(50, y, 1141, y + h, 6, fill=(0.985, 0.98, 0.97), stroke=LINE, lw=0.7))
        it.append(rect_top(50, y, 55, y + h, 2, fill=col))
        para(it, 64, y + 20, lab, 108, size=10.4, lead=12.6, color=NAVY, font='Roboto-Bold')
        BY[b] = (y + 4, col)
        y += h + 6
    yend = y

    def box(nid):
        b, c, r, *_ = NODES[nid]
        x = CX0 + c * CW
        t = BY[b][0] + r * rowh
        return x, t
    for nid, (b, c, r, ttl, body, key) in NODES.items():
        x, t = box(nid)
        col = BY[b][1]
        it.append(rect_top(x, t, x + BW, t + BH, 5, fill=WHITE, stroke=col, lw=1.0))
        it.append(text(x + 6, t + 11.5, ttl, 'Roboto-Bold', 8.6, NAVY))
        ls = wrap(body, 'Roboto-Regular', 7.9, BW - 12)[:2]
        for j, ln in enumerate(ls):
            it.append(text(x + 6, t + 21.5 + j * 9.0, ln, 'Roboto-Regular', 7.9, INK))
        it.append(text(x + 6, t + BH - 3.5, key, 'Roboto-Medium', 7.4, GRAY))
        if len(wrap(body, 'Roboto-Regular', 7.9, BW - 12)) > 2:
            L.WARN.append('modeltree: texto largo en %s' % nid)
    for a, bb, kind in EDGES:
        xa, ta = box(a)
        xb, tb = box(bb)
        col = ECOL[kind]
        if NODES[a][1] == NODES[bb][1]:      # misma columna: vertical
            x0 = xa + BW / 2
            p0, p1 = (ta + BH, tb) if tb > ta else (ta, tb + BH)
            seg = (x0, p0, x0, p1)
        else:
            seg = (xa + BW, ta + BH / 2, xb, tb + BH / 2)
        if kind == 'i':
            it.append(line_top(seg[0], seg[1], seg[2], seg[3], stroke=col, lw=1.0, dash=[3, 2.5]))
            dx, dy = seg[2] - seg[0], seg[3] - seg[1]
            d = math.hypot(dx, dy) or 1
            arrow(it, seg[2] - dx / d * 8, seg[3] - dy / d * 8, seg[2], seg[3], color=col, lw=1.0, head=5.5)
        else:
            arrow(it, *seg, color=col, lw=1.3 if kind == 'd' else 1.5, head=6.0)
    # leyenda y lectura
    ly = yend + 6
    lx = 64
    for kind, s in [('d', 'deriva de (lo declara la fuente)'), ('r', 'ruptura con (lo declara la fuente)'), ('i', 'enlace que traza el atlas (I)')]:
        if kind == 'i':
            it.append(line_top(lx, ly, lx + 26, ly, stroke=ECOL[kind], lw=1.0, dash=[3, 2.5]))
        else:
            arrow(it, lx, ly, lx + 26, ly, color=ECOL[kind], lw=1.3, head=5.5)
        it.append(text(lx + 32, ly + 3, s, 'Roboto-Regular', 8.8, INK))
        lx += 52 + sw(s, 'Roboto-Regular', 8.8)
    para(it, 64, ly + 20, 'Las derivaciones declaradas son las que cada fuente formula: Post parte del acortamiento de los intervalos que '
         'describió Kraepelin (L13, pág. 128); Depue e Iacono, del sistema de Gray (L13, págs. 331–333); la IPSRT, de los zeitgebers '
         'sociales (L13, págs. 671 y 901); el linaje de los estadios lo reconstruye P843; HiTOP corona su jerarquía con el factor p (P79, '
         'P80), y ACE retoma a Weygandt (P75; P74). RDoC y HiTOP nacen de la crítica a las categorías del DSM (P79, P81), una relación '
         'que la lámina indica en el texto y no con flecha. Los enlaces discontinuos son lectura del atlas: el kindling como antecedente '
         'de la neuroprogresión (p. %d) o la primacía de la manía como desarrollo de la depresión mixta de 1992. La posición en la '
         'columna fecha la formulación, no la prueba.' % pg_new('neuroprog'), 1060, size=9.2, lead=12.4, color=GRAY)
    return it


for _f in (olzrec, lurrec, arirec, rsprec, caritime, cariguides, carifile, mixthermo, adthermo, polthermo, modeltree):
    _f.nofix = True

PLACE = [
    ('3', 'modelmatrix', modeltree),
    ('4', 'ghaemimixed', mixthermo),
    ('8', 'adghaemi', adthermo),
    ('12', 'maintain', polthermo),
    ('14', 'offile', olzrec),
    ('14', 'lurafile', lurrec),
    ('14', 'arifile', arirec),
    ('14', 'rspfile', rsprec),
    ('14', 'caribd', caritime),
    ('14', 'caritime', cariguides),
    ('14', 'cariguides', carifile),
]
