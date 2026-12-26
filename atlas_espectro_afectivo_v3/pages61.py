"""Atlas v4.0 · lote 16 · monografía de la clozapina (tres láminas, patrón de la asenapina, del litio, de la lamotrigina, de la
quetiapina, de la oxcarbazepina y de la ziprasidona).

CLOZAPINA I (cloztime): carril de la evidencia, 1980–2026 (escala de pages59, porque el primer dato es de 1988).
CLOZAPINA II (clozguides): autorizaciones y guías; discurso fechado de manuales.
CLOZAPINA III (clozfile): ficha de fuente única (FDA, N28), receptorama de la misma ficha (Ki), las dos fichas frente a frente
(FDA y AEMPS) y tres discrepancias.

Fuentes en refs61 (P390–P400, N27–N28) y claves ya existentes (P91, P99, P323, L13, L14). Datos verificados en PubMed, en
DailyMed y en CIMA el 1-dic-2026. Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento regulatorio;
G = guía; I = lectura del atlas. No prescriptivo. Ninguna agencia ha autorizado la clozapina en el trastorno bipolar.
"""
import math
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED
from pages54 import _tab
from pages59 import axis, lane

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ carriles
EVID = [
    (1988.7, 'Esquizofrenia resistente a tres neurolépticos, 268 en doble ciego, 6 semanas: respondedores, 30 % con clozapina '
             'frente a 4 % con clorpromazina.', 'P390'),
    (1996.4, 'Manía resistente, 25 (10 bipolares y 15 esquizoafectivos), 13 semanas, abierto: mejoría marcada en la YMRS del '
             '72 % y en la BPRS del 32 %; peor en esquizoafectivos y cicladores rápidos.', 'P391'),
    (1997.2, 'Manía con litio, 30 aleatorizados en abierto a clozapina (166 mg/d) o clorpromazina (310 mg/d), 3 semanas: '
             'YMRS menor en la semana 2, sin diferencia al final.', 'P392'),
    (1999.6, 'Resistentes con antecedente de manía, 38 aleatorizados en abierto, 1 año: clozapina añadida mejor que el '
             'tratamiento habitual en todas las escalas salvo la HAM-D; menos medicación total.', 'P393'),
    (2000.4, 'Manía psicótica refractaria, 22, 12 semanas, abierto: YMRS −56,6 % y BPRS −56,7 %; el 77,3 % mejora al menos un '
             '20 % en las tres escalas.', 'P394'),
    (2003.0, 'InterSePT, esquizofrenia o esquizoafectivo con riesgo suicida, 980, 2 años: conducta suicida con clozapina frente '
             'a olanzapina, HR 0,76 (0,58–0,97); intentos, 34 frente a 55.', 'P395'),
    (2006.2, 'Seúl, 51 historias, clozapina añadida más de 6 meses: bajan los días de ingreso en el 90,2 %; no cambian los '
             'ingresos por episodios mixtos.', 'P396'),
    (2012.8, 'Dinamarca, espejo de 2 años, 326 de 21.473 bipolares (1,5 %): días de cama de 177,8 a 34,6; visitas por '
             'autolesión del 8,3 al 3,1 %.', 'P397'),
    (2015.2, 'Revisión de 15 estudios, 1.044 bipolares resistentes: leucopenia 2 %, agranulocitosis 0,3 %, convulsiones '
             '0,5 %; diseños heterogéneos.', 'P99'),
    (2020.4, 'Metaanálisis de 3 estudios en la manía, 100 frente a 102: igual que otros antipsicóticos (DM 0,03); sedación '
             '49,6 %, estreñimiento 31,8 %, taquicardia 23,2 %.', 'P398'),
    (2021.6, 'Riesgo suicida: clozapina OR 0,229 en 7 de 7 ensayos; el resto de antipsicóticos modernos, OR 0,941 (n. s.).',
     'P399'),
    (2023.7, 'Finlandia, 60.045 bipolares: ingreso psiquiátrico con clozapina HR 0,75 (0,64–0,87), como el litio, 0,74; la '
             'olanzapina de depósito, 0,54.', 'P400'),
]
REG = [
    (1989.5, 'FDA: aprobación inicial de Clozaril en la esquizofrenia resistente.', 'N28'),
    (1993.5, 'España: Leponex autorizado el 8 de julio.', 'N27'),
    (2009.3, 'WFSBP, manía, según Fountoulakis: cuarta elección.', 'L14 · pág. 648'),
    (2013.1, 'CANMAT/ISBD 2013, según Fountoulakis: manía, tercera línea en monoterapia; mantenimiento, tercera línea '
             'añadida.', 'P323 · L14 · pág. 646'),
    (2014.5, 'AEMPS: renovación de la autorización el 16 de julio.', 'N27'),
    (2018.2, 'CANMAT/ISBD 2018: manía, tercera línea en monoterapia o añadida (nivel 4); mantenimiento añadido, tercera línea '
             '(nivel 4); en mayores, valorar en episodios resistentes.', 'P91'),
    (2025.4, 'FDA, 6/2025: se reescriben el recuadro, la posología y la neutropenia; el recuadro ya no menciona el REMS. '
             'Indicaciones: esquizofrenia resistente y conducta suicida recurrente.', 'N28'),
    (2026.1, 'AEMPS, texto de febrero: esquizofrenia resistente y psicosis en la enfermedad de Parkinson; ninguna indicación '
             'afectiva.', 'N27'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: en la manía solo hay estudios abiertos, por el perfil de efectos adversos; el primero, Müller '
             'y Heipertz (1977): la mitad de 52 respondió pronto.', 'L13 · pág. 737'),
    (2007.2, 'Goodwin y Jamison: en el ensayo de Suppes, clozapina más tratamiento habitual previno la manía; la mejoría no '
             'alcanzó a la depresión.', 'L13 · págs. 833, 841'),
    (2007.4, 'Goodwin y Jamison: inicio con 12,5 mg/d, subidas de 25 mg, eficacia entre 300 y 800 mg/d; el peso no se '
             'estabiliza hasta el mes 46.', 'L13 · pág. 813'),
    (2007.6, 'Goodwin y Jamison: única antipsicótica en la categoría B de la FDA para el embarazo.', 'L13 · pág. 816'),
    (2007.8, 'Goodwin y Jamison: en jóvenes, solo revisiones de historias y casos.', 'L13 · pág. 927'),
    (2015.0, 'Fountoulakis: manía en monoterapia, grado C; sin datos en depresión, mantenimiento ni episodios mixtos.',
     'L14 · págs. 471–478'),
    (2015.4, 'Fountoulakis: el ensayo de Suppes, 19 frente a 19, es el primero de clozapina añadida.', 'L14 · pág. 574'),
]


def cloztime(n, part):
    it = new_page('Clozapina: la evidencia, de la esquizofrenia resistente a los registros', 'PARTE %s  ·  MONOGRAFÍA · CLOZAPINA I' % part,
                  tag_ok(f'E · P390–P400, P99, con año de publicación | I · un solo carril | relación con pp. {pg_new("clozguides")}, {pg_new("clozfile")} y {pg_new("ziptime")}'), n)
    subtitle(it, 'Ningún ensayo publicado con placebo en el trastorno bipolar: estudios abiertos en la manía resistente, un ensayo abierto '
                 'de un año y cohortes que la sitúan, en ingresos, junto al litio.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos, revisiones y registros, por año de publicación. Cifras tal como las da cada '
         'artículo.', RED, EVID, width=196, size=9.1, lead=11.0)
    return it


def clozguides(n, part):
    it = new_page('Clozapina: autorizaciones, guías y discurso (1989–2026)', 'PARTE %s  ·  MONOGRAFÍA · CLOZAPINA II' % part,
                  tag_ok(f'F · N27, N28 | G · P91, P323, WFSBP | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("cloztime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'Autorizada solo en la esquizofrenia. En el trastorno bipolar, las guías la dejan para la resistencia, en '
                 'tercera línea o más abajo, con evidencia de nivel 4.')
    axis(it, 140)
    lane(it, 158, 420, 'Autorizaciones y guías', 'FDA, AEMPS, WFSBP y CANMAT.', TEAL, REG, width=196, size=9.0, lead=10.9)
    lane(it, 426, 790, 'Discurso de manuales', 'Opinión de experto fechada (H).', OCHRE, DISC, width=186)
    return it


# ------------------------------------------------------------------ lámina III
KI = [  # receptor, Ki en nM (ficha FDA, 12.1)
    ('H1', 1.1), ('α1A', 1.6), ('5-HT6', 4), ('5-HT2A', 5.4), ('M1', 6.2), ('5-HT7', 6.3), ('5-HT2C', 9.4), ('D4', 24),
    ('α2A', 90), ('5-HT1A', 120), ('D2', 160), ('D1', 270), ('D3', 555),
]


def clozfile(n, part):
    it = new_page('Clozapina: la ficha, el receptorama y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · CLOZAPINA III' % part,
                  tag_ok('F · N28 (fuente única de la ficha y del receptorama), N27 | E · P390–P400, P99, L13, L14 | I · una afinidad no es un efecto'), n)
    subtitle(it, 'Las dos fichas coinciden en el techo de dosis y en la neutropenia, pero vigilan con calendarios distintos y '
                 'solo la estadounidense reconoce el efecto sobre la conducta suicida.')
    # ---- ficha FDA
    t0, t1 = 128.0, 410.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N28; 6/2025)', accent=NAVY)
    rows = [
        ('Indicación', 'Esquizofrenia resistente; reducción del riesgo de conducta suicida recurrente en la esquizofrenia o el '
                       'trastorno esquizoafectivo. Ninguna en el trastorno bipolar.'),
        ('Dosis', '12,5 mg una o dos veces al día; de 150 a 225 mg cada 12 h al final de la semana 2; máximo, 900 mg/d.'),
        ('Neutrófilos', 'RAN basal ≥ 1.500/µL (≥ 1000 en la neutropenia étnica benigna). Semanal 6 meses, quincenal hasta el '
                        'mes 12 y mensual después; interrumpir entre 500 y 999, suspender por debajo de 500.'),
        ('Convulsiones', 'Alrededor del 5 % acumulado al año (61 de 1.743, bruto 3,5 %), dependientes de la dosis.'),
        ('Metabolismo', 'Aumento de peso ≥ 7 %: 35 % frente a 46 % con olanzapina y 8 % con clorpromazina. Glucemia normal a '
                        'alta: 27 frente a 10 %.'),
        ('Efectos', 'En 842 pacientes: sedación 39 %, sialorrea 31 %, taquicardia 25 %, estreñimiento 14 %, convulsiones 3 %.'),
        ('Cinética', 'Semivida de 12 h (4–66) en equilibrio. La fluvoxamina triplica los valles; con inhibidores potentes del '
                     'CYP1A2, un tercio de la dosis; el tabaco lo induce.'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=8.9, lead=10.9, pad=3.2,
         where='clozfile-ficha', ymax=t1 - 8)
    # ---- receptorama, escala logarítmica de Ki
    panel(it, 571, t0, 1141, t1, 'Receptorama · Ki de la ficha FDA (nM, escala logarítmica)', accent=PURPLE)
    xl, xb0, xb1 = 589, 680, 1060
    lo, hi = 1.0, 1000.0

    def X(v):
        return xb0 + (xb1 - xb0) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    top = t0 + 56
    it.append(text(xb0, top - 12, '← más afinidad', 'Roboto-Regular', 8.4, GRAY))
    dot(it, 960, top - 15, 3.4, PURPLE)
    it.append(text(967, top - 12, 'clozapina', 'Roboto-Regular', 8.4, INK))
    pitch = 13.6
    for k, (lab, v) in enumerate(KI):
        yb = top + 4 + k * pitch
        it.append(text(xl, yb + 3.5, lab, 'Roboto-Medium', 8.8, INK))
        it.append(line_top(xb0, yb, xb1, yb, stroke=(0.9, 0.89, 0.86), lw=0.6))
        it.append(line_top(xb0, yb, X(v), yb, stroke=GRAY, lw=0.9))
        dot(it, X(v), yb, 3.2, PURPLE)
        s = ('%g' % v).replace('.', ',')
        it.append(text(1128 - sw(s, 'Roboto-Regular', 8.2), yb + 3.2, s, 'Roboto-Regular', 8.2, GRAY))
    base = top + 4 + len(KI) * pitch - 4
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v, s in ((1, '1'), (10, '10'), (100, '100'), (1000, '1000')):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    para(it, 589, base + 24, 'La D2 (160 nM) queda unas 30 veces por debajo de la 5-HT2A y 145 por debajo de la H1. La ficha '
         'española la resume como bloqueo débil de D1, D2, D3 y D5 y potente de D4 (N27).', 530, size=8.8, lead=11.2, color=INK)
    # ---- fichas frente a frente
    t2 = 420.0
    panel(it, 50, t2, 1141, 620, 'Las dos fichas frente a frente', accent=TEAL)
    rows2 = [
        ['Indicaciones', 'Esquizofrenia resistente y conducta suicida recurrente (InterSePT).',
         'Esquizofrenia resistente (dos antipsicóticos, uno atípico, o intolerancia neurológica grave) y psicosis en el '
         'Parkinson.', 'Ninguna incluye el trastorno bipolar.'],
        ['Vigilancia', 'Semanal 6 meses, quincenal hasta el mes 12, mensual después.',
         'Semanal 18 semanas, mensual hasta la 52, cada 12 semanas; anual tras 24 meses sin neutropenia.',
         'Mismo riesgo, calendarios distintos.'],
        ['Agranulocitosis', 'Recuadro reescrito en 6/2025; ya no menciona el REMS.',
         '0,78 % acumulada (registro británico 1989–2001), el 70 % en 18 semanas; 32,0, 2,3 y 1,8 por 100.000 personas-semana.',
         'La caída tras la semana 18 justifica espaciar.'],
        ['Dosis', '12,5 mg una o dos veces al día; 300–450 mg/d en la semana 2; máximo 900.',
         '12,5 mg el día 1; 300 mg/d en 2–3 semanas; habitual 200–450; máximo 900; al menos 6 meses.',
         'Coinciden en el techo.'],
        ['Cinética', 'Unión a proteínas 97 %; semivida 12 h (4–66).', 'Unión 95 %; semivida 12 h (6–26); Vd 1,6 L/kg.',
         'Bases de datos distintas.'],
    ]
    _tab(it, 68, t2 + 50, [118, 300, 380, 252], ['Aspecto', 'FDA · N28, 6/2025', 'AEMPS · N27, 2/2026', 'Lectura (I)'], rows2,
         size=8.9, lead=11.0, pad=3.4, where='clozfile-fichas', ymax=612)
    # ---- discrepancias
    t3 = 632.0
    tq = card_row(it, [
        dict(title='Eficacia solo abierta', pill='E · G', body=[
            'No hay ensayo doble ciego con placebo publicado en el trastorno bipolar: el del NIMH en la manía resistente, previsto para 42 pacientes, consta terminado en 2005 sin resultados (NCT00029458). En la manía, series abiertas (P391, P394) y un '
            'aleatorizado abierto de 3 semanas (P392); el metaanálisis reúne 202 pacientes (P398). El mantenimiento descansa en '
            '38 pacientes (P393) y en registros (P397, P400).']),
        dict(title='Suicidio fuera del TB', pill='E · F', body=[
            'InterSePT aleatorizó 980 pacientes según el artículo (P395); la ficha cuenta 956 tratados, con eventos del 24 '
            'frente al 32 % en la semana 104 (N28). Solo el 27 % era resistente y los criterios no incluían el TB, donde solo '
            'hay el espejo danés (P397).']),
        dict(title='Errores de fuente', pill='I', body=[
            'Goodwin y Jamison dan a la clorpromazina «3,10 mg/d» (310 en P392) y grupos iguales «a las 4 semanas» de un '
            'ensayo de 3 (pág. 736). En la pág. 727, inicio de 25–50 mg cada 6 h hasta 1.000 mg/d; en la 813, 12,5 mg/d; '
            'ambas fichas, máximo 900.'])],
        t3, X3, where='clozfile', bsize=9.6, lead=12.9)
    if tq > 790:
        L.WARN.append('clozfile: tarjetas hasta %.0f' % tq)
    return it


NEW61 = [cloztime, clozguides, clozfile]
PLACE = [
    ('14', 'zipfile', cloztime),
    ('14', 'cloztime', clozguides),
    ('14', 'clozguides', clozfile),
]
