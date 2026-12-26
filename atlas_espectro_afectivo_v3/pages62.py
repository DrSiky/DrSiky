"""Atlas v4.0 · lote 17 · monografía del brexpiprazol (tres láminas, patrón de las monografías anteriores del cap. 14).

BREXPIPRAZOL I (brextime): carril de la evidencia, escala 1993–2026 de pages57.
BREXPIPRAZOL II (brexguides): autorizaciones; discurso fechado de revisiones (no hay manual: Goodwin y Jamison, 2007, y
Fountoulakis, 2015, son anteriores a cualquier dato en el trastorno bipolar).
BREXPIPRAZOL III (brexfile): ficha de fuente única (FDA, N30), receptorama de la misma ficha (Ki), las dos fichas frente a frente
(FDA y AEMPS) y tres lecturas.

Fuentes en refs62 (P401–P409, N29–N33) y P276. Verificadas el 1-dic-2026 en PubMed, DailyMed, CIMA, Drugs@FDA y
ClinicalTrials.gov. Ninguna agencia ha autorizado el brexpiprazol en el trastorno bipolar; los dos ensayos de fase 3 en la manía
fueron negativos y sus resultados solo constan en el registro. No prescriptivo.
"""
import math
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED
from pages54 import _tab
from pages57 import axis, lane

PG = None
POS = {}


def pg_new(name):
    return POS[name]


EVID = [
    (2014.5, 'Preclínico (Otsuka y Lundbeck): Ki < 1 nM en 5-HT1A, 5-HT2A, D2, α1B y α2C; agonista parcial D2 con menos '
             'actividad intrínseca que el aripiprazol.', 'P401'),
    (2015.1, 'Esquizofrenia aguda, BEACON, 6 semanas: solo 4 mg separa del placebo (PANSS −6,47); 1 y 2 mg, no.', 'P402'),
    (2015.4, 'Esquizofrenia aguda, VECTOR, 6 semanas: 2 y 4 mg separan (PANSS −8,72 y −7,64); acatisia 4,4 y 7,2 frente a '
             '2,2 %.', 'P403'),
    (2015.7, 'Depresión mayor, añadido al antidepresivo, 2 mg, 6 semanas: MADRS −8,36 frente a −5,15; acatisia 7,4 frente '
             'a 1,0 %.', 'P404'),
    (2015.9, 'Depresión mayor, añadido, 1 y 3 mg: solo 3 mg separa (−8,29 frente a −6,33); acatisia 13,5 % con 3 mg.', 'P405'),
    (2017.2, 'Ratón con el transportador de dopamina silenciado, modelo de manía: reduce la hiperexploración y la '
             'elección arriesgada.', 'P406'),
    (2018.3, 'Metaanálisis de agonistas dopaminérgicos: añadido en la depresión mayor, remisión OR 1,52 (p = 0,05); sin '
             'datos en el trastorno bipolar.', 'P407'),
    (2019.0, 'Manía, dos ensayos de fase 3, 3 semanas: YMRS −12,3 frente a −10,7 (p = 0,10) y −10,6 frente a −10,8 '
             '(p = 0,88). Acatisia 8,0 y 5,1 % frente a 2,4 y 1,2 %.', 'P1443 · N32 · N33'),
    (2019.3, 'Depresión bipolar, piloto abierto de 8 semanas, 21 pacientes, hasta 4 mg: baja la MADRS; la YMRS no '
             'cambia.', 'P408'),
    (2023.9, 'Agitación en la demencia de Alzheimer, 345 pacientes, 12 semanas: CMAI −5,32 frente al placebo; d = 0,35.',
     'P409'),
]
REG = [
    (2015.5, 'FDA: aprobación inicial de Rexulti (NDA 205422).', 'N30'),
    (2018.6, 'EMA y AEMPS: Rxulti autorizado el 26 de julio, solo en la esquizofrenia.', 'N29'),
    (2023.2, 'FDA, S-009: agitación asociada a la demencia de Alzheimer.', 'N31'),
    (2023.6, 'AEMPS: renovación el 26 de mayo; esquizofrenia en adultos y desde los 13 años.', 'N29'),
    (2026.3, 'FDA, 4/2026: depresión mayor añadida en adultos, esquizofrenia desde los 13 años y agitación en el Alzheimer. '
             'La base de seguridad incluye ensayos en la manía bipolar, sin describirlos.', 'N30'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison no lo mencionan: el libro es anterior al fármaco.', 'L13'),
    (2014.6, 'Los descubridores lo presentan como «modulador de la actividad serotonina-dopamina» con potencial antipsicótico '
             'sin efectos de agonismo ni antagonismo D2.', 'P401'),
    (2015.0, 'Fountoulakis tampoco lo menciona: no había datos en el trastorno bipolar.', 'L14'),
    (2018.4, 'Romeo y colaboradores: dosis bajas de agonistas parciales como alternativa añadida en la depresión mayor resistente.',
     'P407'),
    (2019.5, 'Corponi y colaboradores: el aumento de peso en la fase aguda sigue siendo una preocupación posible.', 'P276'),
]


def brextime(n, part):
    it = new_page('Brexpiprazol: la evidencia, de la depresión mayor a la manía negativa', 'PARTE %s  ·  MONOGRAFÍA · BREXPIPRAZOL I' % part,
                  tag_ok(f'E · P401–P409, P1443, N32–N33, con año de publicación o de cierre | I · un solo carril | relación con pp. {pg_new("brexguides")}, {pg_new("brexfile")} y {pg_new("cloztime")}'), n)
    subtitle(it, 'Eficaz en la esquizofrenia y añadido en la depresión mayor; en el trastorno bipolar, dos ensayos negativos en '
                 'la manía y un piloto abierto en la depresión.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos, revisiones y estudios preclínicos, por año. Cifras tal como las da cada fuente.',
         RED, EVID, width=196, size=9.1, lead=11.0)
    return it


def brexguides(n, part):
    it = new_page('Brexpiprazol: autorizaciones y discurso (2015–2026)', 'PARTE %s  ·  MONOGRAFÍA · BREXPIPRAZOL II' % part,
                  tag_ok(f'F · N29–N31 | E · P401, P407, P276 (fechados); L13 y L14 sin mención | I · cada carril por separado | relación con pp. {pg_new("brextime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'La FDA lo autoriza en tres indicaciones y la EMA en una; ninguna es afectiva bipolar. El discurso procede de '
                 'revisiones, porque los dos manuales de referencia son anteriores.')
    axis(it, 140)
    lane(it, 158, 470, 'Autorizaciones', 'FDA, EMA y AEMPS.', TEAL, REG, width=196, size=9.0, lead=10.9)
    lane(it, 476, 790, 'Discurso de revisiones', 'Opinión de experto fechada (H).', OCHRE, DISC, width=196)
    return it


KI = [  # receptor, Ki en nM (ficha FDA, 12.2)
    ('5-HT1A', 0.12), ('α1B', 0.17), ('D2', 0.30), ('5-HT2A', 0.47), ('α2C', 0.59), ('D3', 1.1), ('5-HT2B', 1.9),
    ('α1D', 2.6), ('5-HT7', 3.7), ('α1A', 3.8), ('H1', 19),
]


def brexfile(n, part):
    it = new_page('Brexpiprazol: la ficha, el receptorama y tres lecturas', 'PARTE %s  ·  MONOGRAFÍA · BREXPIPRAZOL III' % part,
                  tag_ok('F · N30 (fuente única de la ficha y del receptorama), N29 | E · P401–P409, P1443, N32–N33 | I · una afinidad no es un efecto'), n)
    subtitle(it, 'La afinidad más alta es la 5-HT1A, por delante de la D2; ninguna de las dos fichas trata el trastorno '
                 'bipolar ni advierte del viraje.')
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N30; 4/2026)', accent=NAVY)
    rows = [
        ('Indicación', 'Depresión mayor, añadido al antidepresivo, en adultos; esquizofrenia desde los 13 años; agitación en la '
                       'demencia de Alzheimer.'),
        ('Dosis', 'Depresión: de 0,5–1 mg a 2 mg, máximo 3 mg. Esquizofrenia: 1 mg los días 1–4, 2 mg los días 5–7, hasta 4 mg.'),
        ('Recuadro', 'Mortalidad en ancianos con psicosis por demencia; ideación suicida con antidepresivos en jóvenes.'),
        ('Depresión', 'MADRS: −3,2 frente al placebo con 2 mg; −2,0 con 3 mg; −1,3 con 1 mg, sin significación.'),
        ('Acatisia', 'Depresión: 4, 7 y 14 % con 1, 2 y 3 mg, frente a 2 % con placebo.'),
        ('Peso', 'Aumento ≥ 7 %: 10–11 % en la esquizofrenia frente a 4 %; 2–5 % en la depresión frente a 2 %.'),
        ('Cinética', 'Semivida de 91 h (metabolito DM-3411, 86 h); CYP3A4 y CYP2D6.'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.4,
         where='brexfile-ficha', ymax=t1 - 8)
    panel(it, 571, t0, 1141, t1, 'Receptorama · Ki de la ficha FDA (nM, escala logarítmica)', accent=PURPLE)
    xl, xb0, xb1 = 589, 680, 1060
    lo, hi = 0.1, 100.0

    def X(v):
        return xb0 + (xb1 - xb0) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    top = t0 + 56
    it.append(text(xb0, top - 12, '← más afinidad', 'Roboto-Regular', 8.4, GRAY))
    dot(it, 960, top - 15, 3.4, PURPLE)
    it.append(text(967, top - 12, 'brexpiprazol', 'Roboto-Regular', 8.4, INK))
    pitch = 16.0
    for k, (lab, v) in enumerate(KI):
        yb = top + 5 + k * pitch
        it.append(text(xl, yb + 4, lab, 'Roboto-Medium', 9.0, INK))
        it.append(line_top(xb0, yb, xb1, yb, stroke=(0.9, 0.89, 0.86), lw=0.6))
        it.append(line_top(xb0, yb, X(v), yb, stroke=GRAY, lw=0.9))
        dot(it, X(v), yb, 3.4, PURPLE)
        s = ('%g' % v).replace('.', ',')
        it.append(text(1128 - sw(s, 'Roboto-Regular', 8.4), yb + 3.5, s, 'Roboto-Regular', 8.4, GRAY))
    base = top + 5 + len(KI) * pitch - 4
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v, s in ((0.1, '0,1'), (1, '1'), (10, '10'), (100, '100')):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    para(it, 589, base + 26, 'Agonista parcial en 5-HT1A, D2 y D3; antagonista en el resto. M1: solo un 67 % de inhibición a '
         '10 µM. La ficha española da intervalos (0,1–0,5 nM) en lugar de valores (N29).', 530, size=8.9, lead=11.4, color=INK)
    t2 = 416.0
    panel(it, 50, t2, 1141, 616, 'Las dos fichas frente a frente', accent=TEAL)
    rows2 = [
        ['Indicaciones', 'Depresión mayor añadida, esquizofrenia desde 13 años, agitación en el Alzheimer.',
         'Solo esquizofrenia, en adultos y desde los 13 años.', 'Ninguna incluye el trastorno bipolar.'],
        ['Manía o viraje', 'Sin advertencia; «manía» solo en la base de seguridad y en la guía del paciente.',
         'Ninguna mención del trastorno bipolar ni de la manía.', 'Los ensayos negativos no constan en ninguna.'],
        ['Esquizofrenia', '1 mg días 1–4, 2 mg días 5–7, hasta 4 mg; objetivo 2–4 mg.', 'La misma pauta y el mismo máximo.',
         'Coinciden.'],
        ['Acatisia y peso', 'Acatisia hasta el 14 % con 3 mg en la depresión; peso ≥ 7 % en el 10–11 % (esquizofrenia).',
         'Acatisia 5,6 frente a 4,5 %; el peso aumenta con la duración del tratamiento.', 'Poblaciones y dosis distintas.'],
        ['Semivida', '91 h; metabolito, 86 h.', '91,4 h; metabolito, 85,7 h.', 'Mismo dato, redondeado.'],
    ]
    _tab(it, 68, t2 + 50, [118, 330, 330, 272], ['Aspecto', 'FDA · N30, 4/2026', 'AEMPS · N29, 2023', 'Lectura (I)'], rows2,
         size=8.9, lead=11.0, pad=3.4, where='brexfile-fichas', ymax=608)
    t3 = 628.0
    tq = card_row(it, [
        dict(title='Manía: dos ensayos negativos', pill='E · F', body=[
            'Los dos ensayos de fase 3 (333 y 322 participantes) no separaron del placebo en la YMRS a las 3 semanas y triplicaron '
            'o cuadruplicaron la acatisia (N32, N33). Se publicaron juntos en 2021: el efecto fue mayor en '
            'quienes tenían menos conciencia de enfermedad (P1443).']),
        dict(title='Depresión: solo un piloto', pill='E · H', body=[
            'En la depresión bipolar solo hay 21 pacientes en abierto (P408). La extrapolación desde la depresión mayor, donde '
            'añadido es eficaz (P404, P405), no está probada en el trastorno bipolar y el viraje no se ha medido.']),
        dict(title='Lecturas de fuente', pill='I', body=[
            'Corponi y colaboradores agrupan bajo «EMA y/o FDA» la indicación en la depresión mayor, que solo concede la FDA (P276; '
            'N29). La etiqueta «modulador serotonina-dopamina» procede del laboratorio (P401), no de una clasificación '
            'independiente.'])],
        t3, X3, where='brexfile', bsize=9.6, lead=12.9)
    if tq > 790:
        L.WARN.append('brexfile: tarjetas hasta %.0f' % tq)
    return it


NEW62 = [brextime, brexguides, brexfile]
PLACE = [
    ('14', 'clozfile', brextime),
    ('14', 'brextime', brexguides),
    ('14', 'brexguides', brexfile),
]
