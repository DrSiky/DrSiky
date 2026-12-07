"""Atlas v4.0 · lote 29 · monografía de las combinaciones frecuentes (tres láminas, patrón del cap. 14).

COMBINACIONES I (combtime): carril de la evidencia, escala 1980–2026 de pages59 (ensayos añadidos y metaanálisis, 2000–2019).
COMBINACIONES II (combguides): fichas de la FDA que autorizan un fármaco añadido, práctica real y discurso fechado.
COMBINACIONES III (combfile): las combinaciones frente a frente, lo que mide cada ensayo de mantenimiento y tres lecturas.

Fuentes en refs75 (P639–P656, N56–N59) y en P91, P255, P256, P335, P352, P358, P359, P382, N7, N21, N26, N40, L13 y L14.
Verificadas el 2-dic-2026 en PubMed, PMC (texto completo de P91) y DailyMed. Solo se usan fichas de la FDA porque son las que
nombran la combinación en la indicación. No prescriptivo.
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED
from pages54 import _tab
from pages59 import axis, lane

PG = None
POS = {}


def pg_new(name):
    return POS[name]


EVID = [
    (2000.3, 'Valproato añadido a neurolépticos, 136 maníacos, 21 días: responden 70 frente a 46 %; hace falta menos '
             'neuroléptico.', 'P639'),
    (2002.0, 'Olanzapina añadida a litio o valproato en respuesta parcial, 344, 6 semanas: responden 67,7 frente a '
             '44,7 %.', 'P640'),
    (2002.5, 'Risperidona o haloperidol añadidos, 156, 3 semanas: ambos superan al eutimizante solo; antiparkinsonianos '
             'en 8, 17 y 38 %.', 'P641'),
    (2003.1, 'Risperidona añadida, 151: YMRS −14,5 frente a −10,3; con carbamazepina, 40 % menos de fármaco en plasma.',
     'P642'),
    (2003.8, 'Depresión del TB I: olanzapina con fluoxetina supera a la olanzapina sola y al placebo.', 'P255'),
    (2004.3, 'Olanzapina añadida, 18 meses: sin diferencia en la recaída sindrómica (p = 0,742); sí en la sintomática '
             '(163 frente a 42 días).', 'P643'),
    (2007.0, 'Metaanálisis, 8 ECA y 1.124 pacientes: añadir un antipsicótico, RR de respuesta 1,53; más peso.', 'P645'),
    (2007.3, 'STEP-BD: antidepresivo añadido, recuperación duradera 23,5 frente a 27,3 % (p = 0,40); viraje igual.', 'P256'),
    (2008.5, 'Ensayo 126, quetiapina añadida, muestra enriquecida: episodios 18,5 frente a 49,0 % (HR 0,28).', 'P358'),
    (2009.3, 'Ensayo 127, el mismo diseño: 20,3 frente a 52,1 % (HR 0,32); más sedación, peso e hipotiroidismo.', 'P359'),
    (2010.1, 'BALANCE, abierto, 330: recaen 54 % con la combinación, 59 % con litio y 69 % con valproato.', 'P335'),
    (2010.2, 'Ziprasidona añadida, 6 meses: precisan intervención 19,7 frente a 32,4 %.', 'P382'),
    (2011.2, 'Aripiprazol añadido, 52 semanas: recaen 17 frente a 29 % (HR 0,54).', 'P646'),
    (2014.1, 'Lurasidona añadida en la depresión del TB I, 348: MADRS −17,1 frente a −13,5.', 'P648'),
    (2014.8, 'Metaanálisis, 19 ECA: DME −0,26 frente al eutimizante solo; sin datos como inicio en pacientes sin '
             'tratamiento previo.', 'P649'),
    (2016.0, 'CEQUEL, lamotrigina añadida a quetiapina: QIDS −1,73 a 12 semanas (p = 0,066) y −2,69 a 52 (p = 0,017).',
     'P352'),
]
REG = [
    (2003.9, 'Olanzapina con fluoxetina en una sola cápsula; aprobación inicial de 2003.', 'N40'),
    (2004.0, '12-ene-2004: quetiapina en la manía, sola o añadida a litio o valproato.', 'N21'),
    (2008.4, '13-may-2008: quetiapina en el mantenimiento, solo añadida a litio o valproato.', 'N21'),
    (2009.9, '20-nov-2009: ziprasidona en el mantenimiento, solo añadida a litio o valproato.', 'N26'),
    (2025.1, 'Fichas de 1/2025: aripiprazol y asenapina añadidos en la manía; lurasidona añadida en la depresión.',
     'N58 · N7 · N59'),
    (2026.85, '10 y 11/2026: olanzapina y risperidona añadidas en la manía; para la olanzapina, el uso añadido prolongado '
              'no se ha evaluado en ensayos controlados.', 'N56 · N57'),
]
REAL = [
    (2014.3, 'Ingreso por TB I, 230: 3,31 psicofármacos de media; cuatro o más en 36 %, más en mujeres y en depresión.',
     'P651'),
    (2017.6, '2.712 ingresados: cuatro o más en 21 %, más en la depresión del TB I; el litio no se asocia a ello.', 'P652'),
    (2018.2, 'Finlandia, 18.018 pacientes: el litio, el que menos reingresos (HR 0,67); la quetiapina, efecto modesto.',
     'P653'),
    (2019.4, 'Suecia, 5.713 altas por manía: fracaso en 85 %; litio, valproato y quetiapina, HR 0,40 frente a litio solo.',
     'P654'),
    (2019.7, 'Bipolar CHOICE, 482: tres o más fármacos en 43 %; más incumplimiento (OR 2,51); remite el 16 %.', 'P655'),
]
DISC = [
    (2006.1, 'Lin, Mok y Yatham: en la manía, cerca de un 20 % más responde con la combinación.', 'P644'),
    (2007.0, 'Goodwin y Jamison: las combinaciones predominan y son casi la norma, pero los grandes ECA son de '
             'monoterapia.', 'L13, pp. 723, 844'),
    (2007.6, 'Con Freeman y Stoll: litio y valproato, quizá el mejor perfil de las combinaciones.', 'L13, pág. 839'),
    (2012.8, 'Geoffroy y colaboradores: las guías piden empezar en monoterapia; casi todos acaban combinados.', 'P647'),
    (2014.5, 'Buoli y colaboradores, mantenimiento: más eficacia, menos tolerancia; la mejor apoyada, la quetiapina.', 'P650'),
    (2015.4, 'Fountoulakis: en el mantenimiento, sin datos convincentes a favor de combinar; no retirar a quien se '
             'estabilizó combinado.', 'L14, pág. 573'),
    (2018.2, 'CANMAT/ISBD: en la manía, antipsicótico con litio o divalproato en primera línea; litio con divalproato, en '
             'segunda (nivel 3).', 'P91'),
    (2026.8, 'ASCP, 60 expertos, Delphi: reservar la combinación para lo complejo o resistente; no dos antipsicóticos salvo '
             'clozapina.', 'P656'),
]


def combtime(n, part):
    it = new_page('Combinaciones frecuentes: la evidencia (2000–2016)', 'PARTE %s  ·  MONOGRAFÍA · COMBINACIONES I' % part,
                  tag_ok(f'E · P639–P649, P255, P256, P335, P352, P358, P359, P382 | I · un solo carril | relación con pp. {pg_new("combguides")} y {pg_new("combfile")}'), n)
    subtitle(it, 'Añadir un antipsicótico al litio o al valproato acelera la respuesta en la manía y retrasa la recaída en '
                 'muestras enriquecidas; añadir un antidepresivo no aporta.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos añadidos y metaanálisis por año; cifras tal como las da cada fuente.', RED,
         EVID, width=196, size=9.0, lead=11.0)
    return it


def combguides(n, part):
    it = new_page('Combinaciones frecuentes: fichas, práctica real y discurso', 'PARTE %s  ·  MONOGRAFÍA · COMBINACIONES II' % part,
                  tag_ok(f'F · N7, N21, N26, N40, N56–N59 | E · P650–P655, L13, L14 | G · P91, P656 | I · cada carril por separado | relación con pp. {pg_new("combtime")} y {pg_new("combfile")}'), n)
    subtitle(it, 'La FDA nombra la combinación en la ficha del antipsicótico; en la práctica, una de cada cinco personas '
                 'ingresadas toma cuatro psicofármacos o más.')
    axis(it, 140)
    lane(it, 158, 352, 'Fichas', 'FDA, indicaciones como fármaco añadido, por fecha.', TEAL, REG, width=196, size=9.0,
         lead=11.0)
    lane(it, 358, 520, 'Práctica real', 'Registros y cohortes.', NAVY, REAL, width=196, size=9.0, lead=11.0)
    lane(it, 526, 790, 'Discurso', 'Manuales, revisiones, guías y consensos, fechados.', OCHRE, DISC, width=196, size=9.0,
         lead=11.0)
    return it


RESP = [  # (estudio, [(brazo, %, color)])
    ('BALANCE 2010 · abierto (330)', [('litio + valproato', 54, RED), ('litio', 59, OCHRE), ('valproato', 69, GRAY)]),
    ('Ensayo 126 · 2008', [('quetiapina añadida', 18.5, RED), ('placebo añadido', 49.0, GRAY)]),
    ('Ensayo 127 · 2009', [('quetiapina añadida', 20.3, RED), ('placebo añadido', 52.1, GRAY)]),
    ('Bowden 2010 · ziprasidona', [('ziprasidona añadida', 19.7, RED), ('placebo añadido', 32.4, GRAY)]),
    ('Marcus 2011 · aripiprazol', [('aripiprazol añadido', 17, RED), ('placebo añadido', 29, GRAY)]),
]


def combfile(n, part):
    it = new_page('Combinaciones: frente a frente, lo que mide cada ensayo y tres lecturas',
                  'PARTE %s  ·  MONOGRAFÍA · COMBINACIONES III' % part,
                  tag_ok('F · N21, N26, N40, N56–N59 | E · P255–P256, P335, P352, P358–P359, P382, P639–P649, P655 | G · P91, P656 | I · cada ensayo mide una cosa distinta'), n)
    subtitle(it, 'Las combinaciones mejor estudiadas son las de un antipsicótico con litio o valproato; la más usada, litio con '
                 'valproato, solo tiene un ensayo abierto.')
    t0, t1 = 128.0, 376.0
    panel(it, 50, t0, 1141, t1, 'Las combinaciones frente a frente', accent=NAVY)
    rows = [
        ['Litio + valproato', 'BALANCE: recaen 54, 59 y 69 % (combinación, litio, valproato); frente al litio, sin diferencia '
         'fiable (P335).', 'Sin ficha conjunta. CANMAT: segunda línea en la manía, nivel 3, por ensayos no controlados.',
         'Goodwin y Jamison: quizá el mejor perfil (L13, pág. 839).'],
        ['Antipsicótico añadido, manía', 'Cuatro ECA de 2000–2003 (P639–P642); metaanálisis: RR 1,53 y DME −0,26 (P645, P649).',
         'FDA: quetiapina, aripiprazol, risperidona, olanzapina y asenapina. CANMAT: primera línea; la olanzapina, segunda.',
         'Ogawa: sin datos como inicio en quien no tomaba nada (P649).'],
        ['Antipsicótico añadido, mantenimiento', 'Quetiapina, HR 0,28 y 0,32 (P358, P359); ziprasidona (P382); aripiprazol '
         '(P646); olanzapina, solo recaída sintomática (P643).', 'FDA: quetiapina (2008) y ziprasidona (2009). CANMAT: '
         'quetiapina, primera línea; reevaluar a los 6 meses.', 'Muestras enriquecidas: ya respondían a la combinación.'],
        ['Antidepresivo añadido', 'STEP-BD: 23,5 frente a 27,3 % de recuperación duradera; viraje igual (P256).',
         'Sin ficha. CANMAT: ISRS o bupropión añadidos, segunda línea en la depresión del TB I.',
         'Fountoulakis: paroxetina o bupropión añadidos no mejoran (L14, pág. 550).'],
        ['Olanzapina + fluoxetina', 'Supera a la olanzapina sola y al placebo en la depresión del TB I (P255).',
         'FDA: cápsula única desde 2003 (N40). CANMAT: segunda línea, nivel 2.',
         'Fountoulakis: la única con apoyo sólido en la depresión aguda (L14, pág. 550).'],
        ['Lurasidona o lamotrigina añadidas', 'Lurasidona: MADRS −17,1 frente a −13,5 (P648). Lamotrigina con quetiapina, a '
         '52 semanas (P352).', 'FDA: lurasidona añadida (N59). CANMAT: ambas, primera línea como añadido en el TB I.',
         'En CEQUEL, el ácido fólico anuló el efecto de la lamotrigina (P352).'],
    ]
    _tab(it, 68, t0 + 50, [175, 330, 320, 230],
         ['Combinación', 'Ensayos', 'Ficha FDA y CANMAT 2018 (P91)', 'Lectura'],
         rows, size=9.0, lead=11.2, pad=3.6, where='combfile-tabla', ymax=t1 - 8)
    t2, t3 = 388.0, 790.0
    panel(it, 50, t2, 700, t3, 'Mantenimiento: con episodio o intervención (%)', accent=TEAL)
    xl, xb0, xb1 = 66, 250, 640

    def X(v):
        return xb0 + (xb1 - xb0) * v / 100.0
    top = t2 + 60
    y = top
    for study, arms in RESP:
        it.append(text(xl, y + 4, study, 'Roboto-Medium', 9.2, INK))
        for arm, v, col in arms:
            it.append(text(xl + 12, y + 18, arm, 'Roboto-Regular', 8.4, GRAY))
            it.append(rect_top(xb0, y + 10, X(v), y + 20, 2, fill=col))
            s = ('%g %%' % v).replace('.', ',')
            it.append(text(X(v) + 5, y + 19, s, 'Roboto-Regular', 8.4, INK))
            y += 14
        y += 16
    base = y - 8
    it.append(line_top(xb0, top - 4, xb0, base, stroke=INK, lw=0.7))
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 25, 50, 75, 100):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    yy = para(it, 66, base + 30, 'Fuentes: P335, P358, P359, P382 y P646. BALANCE mide el inicio de una nueva intervención por '
              'cualquier episodio en hasta 24 meses; los ensayos 126 y 127, cualquier episodio tras la aleatorización (hasta 104 semanas en el 126); Bowden, la '
              'intervención en 6 meses; Marcus, la recaída a 52 semanas (Kaplan-Meier). Los cuatro últimos aleatorizan a quienes '
              'ya se habían estabilizado con la combinación.', 620, size=8.5, lead=10.8, color=GRAY)
    if yy > t3 - 6:
        L.WARN.append('combfile: gráfico hasta %.0f' % yy)
    panel(it, 711, t2, 1141, t3, 'Tres lecturas', accent=OCHRE)
    y = t2 + 52
    for head, body in (
        ('Añadir no es empezar', 'Casi todos los ensayos añaden un fármaco a quien no respondió del todo al primero (P640, '
         'P646) o retiran uno a quien ya estaba estable con dos (P358, P359). No dicen si conviene empezar combinando '
         '(P649). El consenso de la ASCP de 2026 pide, ante una mejoría mínima, cambiar antes que añadir, y reservar la '
         'combinación para los casos complejos o resistentes (P656).'),
        ('Lo que el clínico hace y lo que se ensaya', 'Goodwin y Jamison señalan la paradoja: combinar es casi la norma y los '
         'grandes ECA son de monoterapia (L13, pág. 844). La combinación más usada, litio con valproato, solo tiene un ensayo '
         'abierto (P335), y la carga de fármacos se asocia al incumplimiento (P655).'),
        ('Discrepancias de fuente', 'La ficha de la olanzapina dice que su uso añadido prolongado no se ha evaluado en ensayos '
         'controlados (N56), pero hay un ECA de 18 meses que solo fue positivo en la recaída sintomática (P643). CANMAT pone '
         'litio con divalproato en segunda línea (P91); Goodwin y Jamison, en lo más alto (L13, pág. 839).'),
    ):
        y = para(it, 729, y, head, 396, size=10.0, lead=12.6, color=NAVY, font='Roboto-Bold')
        y = para(it, 729, y + 2, body, 396, size=8.8, lead=11.2, color=INK) + 10
    if y > t3 - 4:
        L.WARN.append('combfile: lecturas hasta %.0f' % y)
    return it


NEW75 = [combtime, combguides, combfile]
PLACE = [
    ('14', 'thyfile', combtime),
    ('14', 'combtime', combguides),
    ('14', 'combguides', combfile),
]
