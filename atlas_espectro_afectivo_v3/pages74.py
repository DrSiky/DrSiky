"""Atlas v4.0 · lote 28 · monografía de la hormona tiroidea, levotiroxina y T3 (tres láminas, patrón del cap. 14).

TIROIDES I (thytime): carril de la evidencia, escala 1980–2026 de pages59 (series de ciclación rápida, ECA, PET, revisiones).
TIROIDES II (thyguides): fichas fechadas (AEMPS, FDA) y discurso fechado de manuales, guías y revisiones.
TIROIDES III (thyfile): las fichas frente a frente, lo que mide cada estudio y tres lecturas.

Fuentes en refs74 (P624–P638, N52–N55) y en P91, L13 y L14. Verificadas el 2-dic-2026 en PubMed, PMC (texto completo de P634 y de
P91), DailyMed y CIMA. Ninguna agencia autoriza la hormona tiroidea en los trastornos afectivos. No prescriptivo.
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
    (1982.2, 'Dosis hipermetabólicas de levotiroxina: remiten 5 de 7 mujeres con ciclación rápida intratable; fracasa en 2 '
             'varones y una adolescente.', 'P624'),
    (1990.4, 'Abierto, 11 cicladores rápidos refractarios: responde la depresión en 10 y la manía en 5 de 7; 3 de 4 recaen con '
             'placebo; casi todos necesitan T4 libre supranormal.', 'P625'),
    (1999.9, 'Con litio, 30 pacientes: una T4 libre más baja se asocia a más episodios y más depresión.', 'P626'),
    (2002.8, 'Abierto, en espejo, 21 resistentes a la profilaxis, 379 µg/día, 51 meses: recurrencias de 8,6 a 2,8 '
             '(p = 0,004).', 'P627'),
    (2005.4, 'PET abierta, 10 mujeres deprimidas, 320 µg/día, 7 semanas: remiten 7; baja la actividad del cíngulo subgenual, '
             'la amígdala y el tálamo.', 'P628'),
    (2009.6, 'T3 retrospectiva, 159 con TB II o no especificado, 90 µg de media: mejoran 84 %, remiten 33 %; ningún '
             'viraje.', 'P629'),
    (2014.1, 'Doble ciego, 62, 300 µg fijos, 6 semanas: HDRS −7,8 frente a −5,1 (p = 0,198); en mujeres, −42,4 frente a '
             '−16,6 % (p = 0,018).', 'P630'),
    (2016.1, 'PET doble ciego, 25 pacientes: con levotiroxina baja el metabolismo de tálamo, amígdala, hipocampo y '
             'estriado.', 'P632'),
    (2018.0, 'Revisión de la T3, 7 estudios y 353 pacientes: el único ensayo doble ciego no supera al placebo.', 'P633'),
    (2018.4, 'Doble ciego, 32 cicladores rápidos, levotiroxina, T3 o placebo, 4 meses o más: con levotiroxina, más tiempo '
             'eutímico y menos mixto; la T3 no supera al placebo.', 'P634'),
    (2019.8, 'Análisis post hoc del ECA de 2014: la ansiedad baja igual con levotiroxina y con placebo.', 'P635'),
    (2022.4, 'Revisión, 8 estudios: DME pre-post de la HDRS 2,62; sin ECA suficientes para metaanalizar.', 'P636'),
    (2022.6, 'Ciclación rápida, 16 ECA: la hormona tiroidea no figura entre las opciones respaldadas.', 'P638'),
]
REG = [
    (2001.5, 'AEMPS: Eutirox (26-jun-2001): hipotiroidismo, bocio y supresión en el carcinoma.', 'N54'),
    (2024.2, 'FDA, Synthroid (02/2024): recuadro, no para la obesidad ni para adelgazar.', 'N52'),
    (2024.55, 'AEMPS (texto de 07/2024): con riesgo psicótico, empezar bajo; la sobredosis puede causar psicosis aguda.', 'N54'),
    (2026.4, 'FDA, Cytomel (T3, 05/2026): mismas indicaciones y recuadro; en España, la T3 registrada no se comercializa.',
     'N53 · N55'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: efectos cardiovasculares y falta de apoyo industrial frenaron la investigación.',
     'L13, pág. 518'),
    (2007.3, 'T3 en la depresión aguda, de bajo riesgo y pronto; T4 en el mantenimiento.', 'L13, pp. 757, 786'),
    (2007.6, 'En ciclación rápida, solo estudios abiertos; faltan dobles ciegos.', 'L13, pág. 951'),
    (2014.6, 'Kelly: el temor a la osteoporosis sería un «mito».', 'P631'),
    (2015.4, 'Fountoulakis: solo la PET de 2005, en neurobiología.', 'L14, pág. 402'),
    (2018.2, 'CANMAT/ISBD: levotiroxina añadida, tercera línea, nivel 3, en la depresión del TB I; T3/T4, nivel 4, en el '
             'TB II.', 'P91'),
    (2022.9, 'Seshadri y colaboradores: lo abierto no se replicó en ECA; reservar para la resistencia alta y la ciclación rápida.',
     'P637'),
]


def thytime(n, part):
    it = new_page('Hormona tiroidea: la evidencia, de Stancer a Walshaw', 'PARTE %s  ·  MONOGRAFÍA · TIROIDES I' % part,
                  tag_ok(f'E · P624–P638, con año de publicación | I · un solo carril | relación con pp. {pg_new("thyguides")} y {pg_new("thyfile")}'), n)
    subtitle(it, 'Levotiroxina a dosis suprafisiológicas y T3: series abiertas muy favorables, un ECA fallido en la depresión y otro, '
                 'en la ciclación rápida, favorable a la levotiroxina y no a la T3.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Series, ensayos, PET y revisiones por año; cifras tal como las da cada fuente.', RED,
         EVID, width=196, size=9.0, lead=11.0)
    return it


def thyguides(n, part):
    it = new_page('Hormona tiroidea: fichas y discurso (2001–2026)', 'PARTE %s  ·  MONOGRAFÍA · TIROIDES II' % part,
                  tag_ok(f'F · N52–N55 | E · P631, P637, L13, L14 | G · P91 | I · cada carril por separado | relación con pp. {pg_new("thytime")} y {pg_new("thyfile")}'), n)
    subtitle(it, 'Autorizada para el tiroides, nunca en el TB; CANMAT la deja en tercera línea y Goodwin y Jamison recomiendan la '
                 'T3 pronto.')
    axis(it, 140)
    lane(it, 158, 420, 'Fichas', 'AEMPS y FDA, por fecha.', TEAL, REG, width=196, size=9.0, lead=11.0)
    lane(it, 426, 790, 'Discurso', 'Manuales, guías y revisiones, fechados.', OCHRE, DISC, width=196, size=9.0, lead=11.0)
    return it


RESP = [  # (estudio, [(brazo, %, color)])
    ('Stamm 2014 · todos (62)', [('levotiroxina', 38.3, RED), ('placebo', 25.5, GRAY)]),
    ('Stamm 2014 · mujeres (32)', [('levotiroxina', 42.4, RED), ('placebo', 16.6, GRAY)]),
    ('Kelly 2009 · T3 (159)', [('mejoría', 84, OCHRE), ('remisión', 33, TEAL)]),
]


def thyfile(n, part):
    it = new_page('Hormona tiroidea: las fichas, lo que mide cada estudio y tres lecturas', 'PARTE %s  ·  MONOGRAFÍA · TIROIDES III' % part,
                  tag_ok('F · N52–N54 | E · P624–P637 | I · cada estudio mide una cosa distinta; no se comparan entre sí'), n)
    subtitle(it, 'Ninguna ficha menciona el TB. Las dos avisan del exceso: la ansiedad, el hueso y el corazón; la española, además, de '
                 'la psicosis.')
    t0, t1 = 128.0, 352.0
    panel(it, 50, t0, 1141, t1, 'Las fichas frente a frente', accent=NAVY)
    rows = [
        ['Indicación', 'Hipotiroidismo; supresión de la TSH en el cáncer diferenciado de tiroides.',
         'Hipotiroidismo, bocio eutiroideo y supresión en el carcinoma.', 'Ninguna menciona los trastornos afectivos.'],
        ['Recuadro y peso', 'Recuadro: no para la obesidad ni para adelgazar; dosis mayores, toxicidad grave.',
         'No administrar para reducir peso (4.4).', 'Los estudios buscan a propósito niveles suprafisiológicos (P625, P630).'],
        ['Psiquiátricos', 'Por exceso: nerviosismo, ansiedad, irritabilidad, labilidad e insomnio.',
         'Con riesgo psicótico, empezar bajo; la sobredosis puede causar psicosis aguda (4.4, 4.9).',
         'En el ECA de 2014 la ansiedad bajó igual que con placebo (P635).'],
        ['Hueso', 'Menos densidad mineral por sobresustitución, sobre todo tras la menopausia (5.6).',
         'Evitar niveles suprafisiológicos en posmenopáusicas con riesgo de osteoporosis (4.4).',
         'Kelly lo llama mito (P631); responden mejor las mujeres (P630).'],
        ['Corazón', 'Fibrilación auricular en ancianos y cardiópatas; empezar por debajo.',
         'Evitar incluso el hipertiroidismo leve en coronariopatía, insuficiencia cardiaca o arritmias.',
         'Goodwin y Jamison: frenó la investigación (L13, pág. 518).'],
    ]
    _tab(it, 68, t0 + 50, [130, 330, 310, 285],
         ['Aspecto', 'FDA · Synthroid (N52, 02/2024)', 'AEMPS · Eutirox (N54, 07/2024)', 'Lectura'],
         rows, size=9.2, lead=11.4, pad=4.0, where='thyfile-fichas', ymax=t1 - 8)
    t2, t3 = 364.0, 790.0
    panel(it, 50, t2, 700, t3, 'Lo que mide cada estudio (%)', accent=TEAL)
    xl, xb0, xb1 = 66, 250, 640

    def X(v):
        return xb0 + (xb1 - xb0) * v / 100.0
    top = t2 + 70
    y = top
    for study, arms in RESP:
        it.append(text(xl, y + 4, study, 'Roboto-Medium', 9.4, INK))
        for arm, v, col in arms:
            it.append(text(xl + 12, y + 20, arm, 'Roboto-Regular', 8.6, GRAY))
            it.append(rect_top(xb0, y + 12, X(v), y + 24, 2, fill=col))
            s = ('%g %%' % v).replace('.', ',')
            it.append(text(X(v) + 5, y + 22, s, 'Roboto-Regular', 8.6, INK))
            y += 18
        y += 22
    base = y - 10
    it.append(line_top(xb0, top - 6, xb0, base, stroke=INK, lw=0.7))
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 25, 50, 75, 100):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    yy = para(it, 66, base + 36, 'Fuentes: P630 y P629. En Stamm, descenso medio de la HDRS en porcentaje a las 6 semanas; la '
              'diferencia no fue significativa en el total (p = 0,198) y sí en el análisis secundario de mujeres (p = 0,018). '
              'Kelly no tiene grupo control: mejoría y remisión son proporciones del mismo grupo. La FDA autoriza la T3 '
              '(N53); en España la registrada no se comercializa (N55).', 620, size=8.7, lead=11.2, color=GRAY)
    if yy > t3 - 6:
        L.WARN.append('thyfile: gráfico hasta %.0f' % yy)
    panel(it, 711, t2, 1141, t3, 'Tres lecturas', accent=OCHRE)
    y = t2 + 56
    for head, body in (
        ('Lo abierto frente a lo controlado', 'Las series de 1982 a 2009 son muy favorables (P624, P625, P627, P629). El ECA '
         'de depresión aguda no alcanzó su objetivo primario por la alta respuesta al placebo (P630). En ciclación rápida, '
         'la levotiroxina sí superó al placebo y la T3 no (P634).'),
        ('Mujeres, tiroides y hueso', 'La serie original es de mujeres (P624) y en 2014 respondieron mejor las mujeres '
         '(P630). La ficha española pide evitar niveles suprafisiológicos justo en las posmenopáusicas con riesgo de '
         'osteoporosis (N54); Kelly discute ese riesgo (P631).'),
        ('Discrepancias de fuente', 'Seshadri dice que el ensayo de Walshaw solo benefició a mujeres (P637); el artículo '
         'declara que no pudo analizar por sexo (P634). Goodwin y Jamison apoyan la T3 en la depresión aguda con ensayos de '
         'unipolares (L13, pág. 786); en el TB, el único ensayo aleatorizado con T3 fue negativo (P633, P634).'),
    ):
        y = para(it, 729, y, head, 396, size=10.2, lead=13.0, color=NAVY, font='Roboto-Bold')
        y = para(it, 729, y + 2, body, 396, size=9.0, lead=11.6, color=INK) + 12
    if y > t3 - 4:
        L.WARN.append('thyfile: lecturas hasta %.0f' % y)
    return it


NEW74 = [thytime, thyguides, thyfile]
PLACE = [
    ('14', 'pramfile', thytime),
    ('14', 'thytime', thyguides),
    ('14', 'thyguides', thyfile),
]
