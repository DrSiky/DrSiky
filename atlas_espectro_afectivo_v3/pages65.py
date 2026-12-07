"""Atlas v4.0 · lote 20 · monografía de la clonidina (tres láminas, patrón de las monografías del cap. 14).

CLONIDINA I (clontime): carril de la evidencia, escala 1980–2026 de pages59; incluye la dexmedetomidina sublingual.
CLONIDINA II (clonguides): fichas fechadas (FDA, AEMPS) y discurso fechado de autores, manuales, guías y revisiones.
CLONIDINA III (clonfile): cuatro fichas frente a frente, dosis de los estudios frente a las fichas y tres lecturas.

Fuentes en refs65 (P429–P446, N44–N47) y en P91, P423, L13 y L14. Verificadas el 1-dic-2026 en PubMed, PMC (texto completo de
P440 y de P91), DailyMed, Drugs@FDA (vía Arca) y CIMA. Ninguna agencia autoriza la clonidina en el trastorno bipolar; la FDA
autoriza la dexmedetomidina sublingual solo para la agitación aguda. No prescriptivo.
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
    (1980.1, 'NIMH, doble ciego preliminar: efecto antidepresivo en 3 de 5 deprimidos; en un maníaco, la retirada pareció '
             'agravar los síntomas.', 'P441'),
    (1980.8, 'Abierto, 8 pacientes, 0,225–0,45 mg/día: mejoría global o parcial en 6; 3 abandonos (hipotensión, 1; '
             'depresión, 2).', 'P429 · P440'),
    (1984.0, 'Carta: manía tras retirar la clonidina a escondidas.', 'P446'),
    (1984.9, 'Tres pacientes psicóticos, dos maníacos y uno mixto, remiten; el efecto corre paralelo a los cambios '
             'cardiovasculares.', 'P430'),
    (1985.4, 'Cruzado frente a verapamilo, 23 varones: el verapamilo supera a la clonidina en la BPRS; ortostatismo con '
             'clonidina.', 'P431 · P440'),
    (1986.8, 'Abierto, 24 hospitalizados, 0,45–0,9 mg/día, 2 semanas: buena respuesta en 11 (45,8 %); peor con antecedentes '
             'familiares afectivos o buena respuesta previa a neurolépticos.', 'P432'),
    (1986.95, 'Cruzado frente a litio, 24 varones: el litio es superior a los 30 días; hipotensión en 8 y depresión en 7 con '
              'clonidina.', 'P433'),
    (1989.1, 'Un paciente con estado mixto mejora al añadir hasta 0,6 mg/día a neurolépticos y antidepresivos.', 'P437'),
    (1989.3, 'Doble ciego frente a placebo, 24 pacientes, 14 días: respuesta 64,7 frente a 53,4 % (p = 0,09).', 'P434 · P440'),
    (1989.45, 'Estado maniforme tras contusión orbitofrontal: la clonidina lo revierte; la carbamazepina no, y la levodopa lo '
              'empeora.', 'P436'),
    (1989.5, 'Doble ciego frente a placebo, 21 pacientes, 0,2–0,8 mg/día: sin diferencia en la BPRS; abandonos 75 frente a '
             '44 %.', 'P435 · P440'),
    (1991.8, 'Abierto, 20 pacientes, 0,45–0,75 mg/día: buena respuesta en 14 (70 %) el día 20.', 'P438'),
    (2022.0, 'Añadida al litio, doble ciego, 70 pacientes, 24 días: YMRS de 29,1 a 9,8 frente a 27,3 a 13,6 (p = 0,002); '
             'mejor sueño, igual cognición.', 'P439 · P440'),
    (2022.15, 'Dexmedetomidina sublingual en la agitación del TB I o II, 380 pacientes: PEC −10,4 y −9,0 frente a −4,9 a las '
              '2 horas.', 'P443'),
    (2023.3, 'Revisión sistemática, 9 estudios (222 pacientes): evidencia de bajo grado como añadido; en monoterapia, no '
             'concluyente.', 'P440'),
]
REG = [
    (2013.5, 'AEMPS, Catapresan (texto de 07/2013): solo hipertensión; no recomendado antes de los 18 años.', 'N47'),
    (2022.3, 'FDA: dexmedetomidina sublingual (Igalmi) para la agitación aguda en la esquizofrenia y el TB I o II '
             '(fecha PDUFA, 5-abr-2022).', 'N46'),
    (2022.6, 'FDA, clonidina de liberación inmediata (texto de 07/2022): solo hipertensión.', 'N44'),
    (2023.9, 'FDA, clonidina de liberación prolongada (versión de 12/2023): TDAH, sola o con estimulantes.', 'N45'),
]
DISC = [
    (1980.3, 'Jimerson y colaboradores: el balance de efectos pre- y postsinápticos limita la interpretación.', 'P441'),
    (1986.8, 'Hardy y colaboradores: tolerancia «excelente» y mucha menos sedación que con neurolépticos.', 'P432'),
    (1987.4, 'Maguire y Singh: apoya la hiperactividad noradrenérgica; posible alternativa a los antimaníacos.', 'P444'),
    (1988.4, 'Alary y Andersson: profilaxis en ciclación rápida, «concluyente» en 4 de 7; proponen acción α2 dependiente '
             'de la dosis.', 'P445'),
    (1989.4, 'Bakchine y colaboradores: manía secundaria por hiperactividad noradrenérgica tras lesión frontoorbitaria.', 'P436'),
    (2007.0, 'Goodwin y Jamison: eficaz en la manía «en estudios pequeños»; la respuesta de la GH está embotada en la manía, '
             'pero no es específica.', 'L13, pp. 479–484'),
    (2015.4, 'Fountoulakis: solo «estudios tempranos con muestras muy pequeñas», en la depresión bipolar.', 'L14, pág. 539'),
    (2018.2, 'CANMAT/ISBD no la evalúa en la manía: no figura en tercera línea ni entre los no recomendados.', 'P91'),
    (2022.0, 'Ahmadpanah y colaboradores: el efecto visto hace 40 años no volvió a investigarse.', 'P439'),
    (2023.3, 'Singal y colaboradores: quizá solo funciona a dosis altas; hacen falta ensayos.', 'P440'),
]


def clontime(n, part):
    it = new_page('Clonidina: la evidencia, de Jouvent a la dexmedetomidina', 'PARTE %s  ·  MONOGRAFÍA · CLONIDINA I' % part,
                  tag_ok(f'E · P429–P446, con año de publicación | I · un solo carril | relación con pp. {pg_new("clonguides")}, {pg_new("clonfile")} y {pg_new("buptime")}'), n)
    subtitle(it, 'Casi todo es de los años ochenta: series abiertas, dos ensayos negativos y dos cruzados perdidos. En 2022, '
                 'un ensayo añadido al litio y la dexmedetomidina.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Series, ensayos y revisiones por año; cifras tal como las da cada fuente.', RED, EVID,
         width=196, size=9.0, lead=11.0)
    return it


def clonguides(n, part):
    it = new_page('Clonidina: fichas y discurso (1980–2026)', 'PARTE %s  ·  MONOGRAFÍA · CLONIDINA II' % part,
                  tag_ok(f'F · N44–N47 | E · P429–P445, L13, L14 | G · P91 | I · cada carril por separado | relación con pp. {pg_new("clontime")} y {pg_new("bupguides")}'), n)
    subtitle(it, 'Antihipertensivo desde 1972 (España) y 1974 (EE. UU.), nunca autorizado en el TB; la dexmedetomidina, solo '
                 'en la agitación.')
    axis(it, 140)
    lane(it, 158, 420, 'Fichas', 'FDA y AEMPS, por fecha de versión.', TEAL, REG, width=196, size=9.0, lead=11.0)
    lane(it, 426, 790, 'Discurso', 'Autores, manuales, guías y revisiones, fechados.', OCHRE, DISC, width=196, size=9.0,
         lead=11.0)
    return it


DOSE = [  # (etiqueta, mínimo, máximo, tipo) · mg/día · 'o' abierto, 'n' ECA negativo, 'p' ECA positivo
    ('Jouvent 1980 · abierto (8)', 0.225, 0.45, 'o'),
    ('Hardy 1986 · abierto (24)', 0.45, 0.9, 'o'),
    ('Tudorache 1991 · abierto (20)', 0.45, 0.75, 'o'),
    ('Hardy-Bayle 1989 · frente a placebo (24)', 0.225, 0.45, 'n'),
    ('Janicak 1989 · frente a placebo (21)', 0.2, 0.8, 'n'),
    ('Ahmadpanah 2022 · añadida al litio (70)', 0.2, 0.6, 'p'),
]
COL = {'o': OCHRE, 'n': RED, 'p': TEAL}


def clonfile(n, part):
    it = new_page('Clonidina: cuatro fichas, las dosis y tres lecturas', 'PARTE %s  ·  MONOGRAFÍA · CLONIDINA III' % part,
                  tag_ok('F · N44–N47 | E · P429, P431–P435, P438–P441, P443, P446 | I · estudios abiertos y ensayos no se '
                         'comparan entre sí'), n)
    subtitle(it, 'Ninguna ficha menciona la manía. La española advierte de la depresión; la de liberación prolongada mide la '
                 'somnolencia; la de Igalmi, la hipotensión de la dexmedetomidina.')
    t0, t1 = 128.0, 352.0
    panel(it, 50, t0, 1141, t1, 'Las fichas frente a frente', accent=NAVY)
    rows = [
        ['Indicación', 'Hipertensión.', 'TDAH, sola o añadida a estimulantes (ensayos de 6 a 17 años).',
         'Agitación aguda en esquizofrenia, trastorno esquizoafectivo y TB I o II, en adultos; no para prevenirla ni para la enfermedad de base.',
         'Hipertensión; no recomendada antes de los 18 años; con metilfenidato en el TDAH, reacciones graves, incluida la muerte.'],
        ['Dosis', 'Habitual 0,2–0,6 mg/día; 2,4 mg es la «dosis máxima eficaz», rara vez usada.',
         'Desde 0,1 mg al acostarse hasta 0,4 mg/día en dos tomas; no sustituible mg a mg.',
         '120 µg sin supervisión; 120 o 180 µg supervisada, hasta dos dosis más.',
         'Desde 0,15 mg por la noche; hasta 1,2 mg/día en la hipertensión grave.'],
        ['Psiquiátricos', 'Agitación, ansiedad, delirium, alucinaciones, «depresión mental», pesadillas; sin frecuencia.',
         'Somnolencia 38 y 31 % (0,2 y 0,4 mg) frente a 4 %; pesadillas 4 y 9 % frente a 0 %.',
         'Somnolencia 21,4 y 20,6 % frente a 4,8 % en el ensayo del TB (P443).',
         'Depresión y trastornos del sueño, frecuentes; delirios, alucinaciones y pesadillas, poco frecuentes.'],
        ['Retirada y riesgos', 'Nerviosismo, agitación y subida rápida de la tensión; retirar en 2–4 días.',
         'Bajar no más de 0,1 mg cada 3–7 días.', 'Hipotensión ortostática 18 y 16 % frente a 9 %; FC ≤ 50 en 7 y 6 % frente a 1 %.',
         'Precaución en la depresión (4.4); inquietud y subida de la tensión tras la retirada brusca.'],
    ]
    _tab(it, 68, t0 + 50, [104, 234, 234, 234, 250],
         ['Aspecto', 'FDA · liberación inmediata (N44, 07/2022)', 'FDA · liberación prolongada (N45, 12/2023)',
          'FDA · Igalmi, dexmedetomidina (N46, 11/2026)', 'AEMPS · Catapresan (N47, 07/2013)'],
         rows, size=9.2, lead=11.4, pad=4.0, where='clonfile-fichas', ymax=t1 - 8)
    t2, t3 = 364.0, 790.0
    panel(it, 50, t2, 700, t3, 'Dosis diaria de clonidina en los estudios (mg) y en las fichas', accent=TEAL)
    xl, xb0, xb1 = 66, 330, 660
    hi = 1.2

    def X(v):
        return xb0 + (xb1 - xb0) * v / hi
    top = t2 + 84
    pitch = 30
    base = top + len(DOSE) * pitch - 8
    it.append(rect_top(X(0.2), top - 26, X(0.6), base, 0, fill=(0.93, 0.96, 0.95)))
    for v, lab, dy in ((0.4, 'LP (TDAH), máx.', 0), (1.2, 'AEMPS, máx.', 0)):
        it.append(line_top(X(v), top - 26, X(v), base, stroke=NAVY, lw=0.8))
        it.append(text(X(v) + 3 if v < 1 else X(v) - sw(lab, 'Roboto-Regular', 7.8) - 3, top - 30 + dy, lab,
                       'Roboto-Regular', 7.8, NAVY))
    lab = 'FDA LI, habitual'
    it.append(text(X(0.2) - sw(lab, 'Roboto-Regular', 7.8) - 3, top - 18, lab, 'Roboto-Regular', 7.8, TEAL))
    for k, (lb, a, b, kind) in enumerate(DOSE):
        yb = top + k * pitch
        it.append(text(xl, yb + 4, lb, 'Roboto-Medium', 8.9, INK))
        it.append(line_top(xb0, yb, xb1, yb, stroke=(0.9, 0.89, 0.86), lw=0.6))
        it.append(rect_top(X(a), yb - 5, X(b), yb + 5, 2, fill=COL[kind]))
        s = ('%g–%g' % (a, b)).replace('.', ',')
        it.append(text(min(X(b) + 5, xb1 - sw(s, 'Roboto-Regular', 8.4)), yb + 3.5, s, 'Roboto-Regular', 8.4, GRAY))
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 0.3, 0.6, 0.9, 1.2):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = ('%g' % v).replace('.', ',')
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    lx, ly = 66, base + 36
    for lb, kind in (('estudio abierto', 'o'), ('ensayo negativo', 'n'), ('ensayo positivo', 'p')):
        it.append(rect_top(lx, ly - 8, lx + 10, ly + 1, 1.5, fill=COL[kind]))
        it.append(text(lx + 15, ly, lb, 'Roboto-Regular', 8.6, INK))
        lx += 30 + sw(lb, 'Roboto-Regular', 8.6)
    yy = para(it, 66, ly + 20, 'Fuentes: P429, P432, P438, P434, P435, P439 y P440; N44, N45, N47. En el ensayo de 1989 con 24 '
              'pacientes se permitían hasta 0,9 mg en caso de falta de respuesta (un paciente). Los cruzados de Giannini usaron '
              '17 µg/kg/día. La «dosis máxima eficaz» de 2,4 mg de la FDA queda fuera de la escala.', 620, size=8.7, lead=11.2,
              color=GRAY)
    if yy > t3 - 6:
        L.WARN.append('clonfile: gráfico hasta %.0f' % yy)
    panel(it, 711, t2, 1141, t3, 'Tres lecturas', accent=OCHRE)
    y = t2 + 56
    for head, body in (
        ('Un ensayo positivo frente a dos negativos', 'En monoterapia no superó al placebo (P434, P435) y perdió frente a '
         'litio y verapamilo (P431, P433). El único ensayo positivo es añadido al litio (P439), con 14 de 84 aleatorizados '
         'retirados antes de evaluarse (P440).'),
        ('Del antihipertensivo al agonista α2A', 'La hipótesis noradrenérgica llegó a una ficha con la dexmedetomidina '
         'sublingual, para la agitación y no para la manía (N46). La manía tras la retirada (P441, P446) concuerda con el '
         'cuadro de retirada de las fichas (N44, N47).'),
        ('Discrepancias de fuente', 'El resumen publicado de Singal dice «litio y valproato», pero su texto y el ensayo citado son de '
         'verapamilo (P440, P431); su texto fecha en 1999 el estudio rumano de 1991 (P438). Goodwin y Jamison citan como '
         'prueba de eficacia solo casos y estudios abiertos, sin los dos ensayos negativos de 1989 (L13, pág. 484).'),
    ):
        y = para(it, 729, y, head, 396, size=10.2, lead=13.0, color=NAVY, font='Roboto-Bold')
        y = para(it, 729, y + 2, body, 396, size=9.0, lead=11.6, color=INK) + 12
    if y > t3 - 4:
        L.WARN.append('clonfile: lecturas hasta %.0f' % y)
    return it


NEW65 = [clontime, clonguides, clonfile]
PLACE = [
    ('14', 'bupfile', clontime),
    ('14', 'clontime', clonguides),
    ('14', 'clonguides', clonfile),
]
