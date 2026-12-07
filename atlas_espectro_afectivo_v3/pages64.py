"""Atlas v4.0 · lote 19 · monografía del bupropión (tres láminas, patrón de las monografías del cap. 14).

BUPROPIÓN I (buptime): carril de la evidencia, escala 1980–2026 de pages59.
BUPROPIÓN II (bupguides): autorizaciones (FDA, AEMPS) y discurso fechado de manuales, consensos y metaanálisis.
BUPROPIÓN III (bupfile): las dos fichas frente a frente, el viraje por brazo o por serie y tres lecturas.

Fuentes en refs64 (P419–P428, N42–N43) y en P211, P216, P256, P417, P91, L13 y L14. Verificadas el 1-dic-2026 en PubMed,
DailyMed y CIMA. Ninguna agencia lo autoriza en el trastorno bipolar; la ficha española es la única que menciona un viraje menor
con eutimizantes. La ficha de la FDA no da afinidades, por lo que no hay receptorama. No prescriptivo.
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
    (1983.4, 'Tres pacientes bipolares mantenidos solo con bupropión un año sin recaídas; al retirarlo, recurrencia en '
             'menos de 8 semanas en los tres.', 'P419'),
    (1990.9, 'Seis pacientes con TB II de ciclación rápida, añadido al litio o a la levotiroxina: mejoría en los seis y sin '
             'hipomanía en unos 2 años.', 'P420'),
    (1992.9, 'Serie de 11 pacientes, añadido: 7 mejoran a las 6 semanas, pero 6 viran a manía o hipomanía y lo '
             'suspenden.', 'P421'),
    (1994.7, 'Frente a desipramina, añadidos, doble ciego, 19 pacientes: misma eficacia; manía o hipomanía en 1 de 9 y '
             '5 de 10 hasta un año.', 'P422'),
    (1999.9, 'Frente a idazoxán en el TB I, 6 semanas: 14 completan; la HAM-D baja un 50 % en ambos brazos.', 'P423'),
    (2002.3, 'Frente a topiramato, añadidos, simple ciego, 36 pacientes, 8 semanas: respuesta 59 % con bupropión y 56 % con '
             'topiramato; ningún viraje.',
     'P424'),
    (2002.8, 'Serie abierta de 13 pacientes hospitalizados y refractarios: 8 reducen la MADRS > 50 %; ningún viraje.', 'P425'),
    (2006.1, 'Frente a sertralina y venlafaxina, añadidos, 10 semanas: viraje 10, 9 y 29 %; en ciclación rápida, 0, 8 '
             'y 29 %.', 'P211 · L14'),
    (2006.5, 'Misma red, fases aguda y de continuación: cociente viraje completo/hipomanía breve 0,85 con bupropión.', 'P216'),
    (2007.3, 'STEP-BD: paroxetina o bupropión añadidos no superan al placebo (23,5 frente a 27,3 %); viraje 10,1 y 10,7 %.',
     'P256'),
    (2014.0, 'TB I con dependencia de cocaína, abierto, 12 pacientes: mejora la HAM-D sin subir la YMRS.', 'P426'),
    (2016.2, 'Metaanálisis de 10 ensayos: mejora la gravedad, como otros antidepresivos; viraje igual que con ellos '
             '(p = 0,952).', 'P427'),
    (2023.2, 'TB II, 40 pacientes, 4 semanas: bupropión 100 mg y venlafaxina 75 mg, sin diferencia en la HAM-D.', 'P428'),
]
REG = [
    (1985.5, 'FDA: aprobación inicial del bupropión.', 'N42'),
    (2000.5, 'AEMPS: Zyntabac, solo para dejar de fumar.', 'N43'),
    (2007.2, 'AEMPS: Elontril, episodios de depresión mayor.', 'N43'),
    (2025.8, 'FDA, Wellbutrin XL (11/2025): depresión mayor y prevención del trastorno afectivo estacional; «no aprobado '
             'para la depresión bipolar».', 'N42'),
    (2026.5, 'AEMPS (07/2026): datos limitados con eutimizantes «sugieren una menor frecuencia de viraje a manía».', 'N43'),
]
DISC = [
    (1990.0, 'Haykal y Akiskal: posible «mérito especial» en el TB con ciclación rápida y predominio depresivo, con litio '
             'y vigilancia.', 'P420'),
    (1993.0, 'Fogelson y colaboradores: el bupropión puede tener los mismos riesgos de viraje que los demás antidepresivos.', 'P421'),
    (2007.0, 'Goodwin y Jamison: muchos expertos lo creen tan eficaz como ISRS y tricíclicos, con mejor perfil; dos '
             'ensayos sugieren menos viraje que tricíclicos o venlafaxina.', 'L13, pág. 768'),
    (2013.8, 'ISBD: ISRS y bupropión, menos viraje que tricíclicos e IRSN; cita el 1 de 9 frente a 5 de 10 de 1994.',
     'P417'),
    (2015.4, 'Fountoulakis: añadir paroxetina o bupropión al eutimizante no mejora el resultado.', 'L14, pág. 550'),
    (2016.7, 'Li y colaboradores: el viraje no es tan bajo como se pensaba, pese a lo que sugieren las guías.', 'P427'),
    (2018.2, 'CANMAT/ISBD: ISRS o bupropión añadidos, segunda línea en la depresión del TB I.', 'P91'),
]


def buptime(n, part):
    it = new_page('Bupropión: la evidencia, de las series de casos al metaanálisis', 'PARTE %s  ·  MONOGRAFÍA · BUPROPIÓN I' % part,
                  tag_ok(f'E · P419–P428 y claves previas, con año de publicación | I · un solo carril | relación con pp. {pg_new("bupguides")}, {pg_new("bupfile")} y {pg_new("ssritime")}'), n)
    subtitle(it, 'Casi toda la evidencia en el trastorno bipolar es añadida y pequeña: series, pilotos y dos ensayos '
                 'mayores, uno frente a sertralina y venlafaxina y otro, junto con la paroxetina, frente al placebo.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Series, ensayos y metaanálisis por año; viraje tal como lo da cada fuente.', RED, EVID,
         width=196, size=9.0, lead=11.0)
    return it


def bupguides(n, part):
    it = new_page('Bupropión: autorizaciones y discurso (1983–2026)', 'PARTE %s  ·  MONOGRAFÍA · BUPROPIÓN II' % part,
                  tag_ok(f'F · N42–N43 | E · P420, P421, P427, L13, L14 | G · P417, P91 | I · cada carril por separado | relación con pp. {pg_new("buptime")} y {pg_new("ssriguides")}'), n)
    subtitle(it, 'Autorizado en la depresión mayor, nunca en la bipolar. El discurso pasa de la promesa de las series a la '
                 'cautela de los metaanálisis.')
    axis(it, 140)
    lane(it, 158, 420, 'Autorizaciones', 'FDA y AEMPS.', TEAL, REG, width=196, size=9.0, lead=11.0)
    lane(it, 426, 790, 'Discurso', 'Autores, manuales y guías, fechados.', OCHRE, DISC, width=196, size=9.0, lead=11.0)
    return it


SW = [  # (etiqueta, porcentaje, tipo) · 'b' bupropión, 'c' comparador activo, 'o' serie abierta
    ('Fogelson 1992 · serie abierta (11)', 54.5, 'o'),
    ('Sachs 1994 · bupropión (9)', 11.1, 'b'), ('· desipramina (10)', 50.0, 'c'),
    ('McIntyre 2002 · bupropión', 0.0, 'b'), ('· topiramato', 0.0, 'c'),
    ('Erfurth 2002 · serie abierta (13)', 0.0, 'o'),
    ('Post 2006 · bupropión', 10.0, 'b'), ('· sertralina', 9.0, 'c'), ('· venlafaxina', 29.0, 'c'),
    ('Sachs 2007 · bupropión o paroxetina', 10.1, 'b'), ('· placebo', 10.7, 'p'),
]
COL = {'b': TEAL, 'c': RED, 'o': OCHRE, 'p': GRAY}


def bupfile(n, part):
    it = new_page('Bupropión: las dos fichas, el viraje y tres lecturas', 'PARTE %s  ·  MONOGRAFÍA · BUPROPIÓN III' % part,
                  tag_ok('F · N42–N43 | E · P421, P422, P424, P425, P211, P256 | I · series y ensayos no se comparan entre sí'), n)
    subtitle(it, 'La FDA advierte que no está aprobado en la depresión bipolar; la AEMPS añade que, con eutimizantes, podría '
                 'virar menos. Los datos de viraje van del 0 al 54,5 %.')
    t0, t1 = 128.0, 372.0
    panel(it, 50, t0, 1141, t1, 'Las dos fichas frente a frente', accent=NAVY)
    rows = [
        ['Indicaciones', 'Depresión mayor; prevención del trastorno afectivo estacional (Wellbutrin XL).',
         'Depresión mayor (Elontril); dejar de fumar (Zyntabac).', 'Ninguna incluye el trastorno bipolar.'],
        ['Manía y TB', 'Cribar el TB antes de empezar; «no aprobado para la depresión bipolar».',
         'Datos limitados con eutimizantes «sugieren una menor frecuencia de viraje»; la manía no figura en la tabla de 4.8.',
         'Solo la ficha española sugiere una ventaja.'],
        ['Dosis', 'De 150 a 300 mg; el apartado 5.3 dice no superar 300 mg, los destacados hablan de limitarla a 450 mg.',
         'De 150 a 300 mg una vez al día.', 'La ficha de la FDA se contradice.'],
        ['Convulsiones', 'Alrededor del 0,1 %; 0,4 % (13 de 3.200) con 300–450 mg de liberación inmediata.',
         'Alrededor del 0,1 % (1 de 1000); contraindicado con antecedentes.', 'Dependientes de la dosis en ambas.'],
        ['Psicosis', 'Delirios, alucinaciones y paranoia; algunos pacientes tenían diagnóstico de TB.',
         'Síntomas psicóticos y maníacos, sobre todo con antecedentes psiquiátricos.', 'Coinciden.'],
        ['Mecanismo y cinética', 'Inhibidor débil de la recaptación de noradrenalina y dopamina; semivida de 21 h.',
         'Inhibidor selectivo de la recaptación de catecolaminas; semivida de unas 20 h.', 'Ninguna da afinidades (Ki).'],
    ]
    _tab(it, 68, t0 + 50, [126, 380, 330, 220], ['Aspecto', 'FDA · Wellbutrin XL (N42, 11/2025)',
                                                  'AEMPS · Elontril y Zyntabac (N43, 07/2026)', 'Lectura (I)'],
         rows, size=8.9, lead=11.0, pad=3.4, where='bupfile-fichas', ymax=t1 - 8)
    t2, t3 = 384.0, 790.0
    panel(it, 50, t2, 700, t3, 'Viraje a manía o hipomanía (%) en series y ensayos', accent=TEAL)
    xl, xb0, xb1 = 66, 300, 620
    hi = 60.0

    def X(v):
        return xb0 + (xb1 - xb0) * v / hi
    top = t2 + 60
    pitch = 21.5
    for k, (lab, v, kind) in enumerate(SW):
        yb = top + k * pitch
        it.append(text(xl, yb + 4, lab, 'Roboto-Regular' if lab.startswith('·') else 'Roboto-Medium', 8.9, INK))
        it.append(line_top(xb0, yb, xb1, yb, stroke=(0.9, 0.89, 0.86), lw=0.6))
        if v > 0:
            it.append(rect_top(xb0, yb - 5, X(v), yb + 5, 1.5, fill=COL[kind]))
        s = ('%g' % v).replace('.', ',')
        it.append(text(X(v) + 5, yb + 3.5, s, 'Roboto-Regular', 8.6, GRAY))
    base = top + len(SW) * pitch - 6
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 20, 40, 60):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    lx, ly = 66, base + 36
    for lab, kind in (('bupropión', 'b'), ('comparador activo', 'c'), ('serie abierta', 'o'), ('placebo', 'p')):
        it.append(rect_top(lx, ly - 8, lx + 10, ly + 1, 1.5, fill=COL[kind]))
        it.append(text(lx + 15, ly, lab, 'Roboto-Regular', 8.6, INK))
        lx += 30 + sw(lab, 'Roboto-Regular', 8.6)
    yy = para(it, 66, ly + 20, 'Fuentes: P421, P422, P424, P425, P211 (cifras de L14, pág. 549), P256. En STEP-BD el viraje se da '
              'para bupropión y paroxetina juntos. Las series abiertas no tienen grupo control.', 620, size=8.7, lead=11.2,
              color=GRAY)
    if yy > t3 - 6:
        L.WARN.append('bupfile: gráfico hasta %.0f' % yy)
    panel(it, 711, t2, 1141, t3, 'Tres lecturas', accent=OCHRE)
    y = t2 + 56
    for head, body in (
        ('La fama de virar poco descansa en poco', 'Se apoya en el 1 de 9 frente a 5 de 10 de un piloto de 19 pacientes '
         '(P422) y en el 10 frente a 29 % de la venlafaxina (P211). Frente a la sertralina o al placebo, el bupropión no '
         'vira menos (P211, P256), y el metaanálisis no halla diferencia con otros antidepresivos (P427).'),
        ('Las series apuntan en las dos direcciones', 'Con litio, seis pacientes con ciclación rápida no viraron en dos años '
         '(P420); en otra serie viraron 6 de 11, cinco de ellos con eutimizante (P421). Ninguna tiene grupo control.'),
        ('Discrepancias de fuente', 'Goodwin y Jamison describen el ensayo de 1994 con 15 pacientes (p. 768); el artículo '
         'aleatorizó 19 (9 y 10), las cifras que ellos mismos dan en la tabla 19-8A (p. 775). La ficha de la FDA fija el '
         'máximo en 300 mg en el apartado 5.3 y en 450 mg en los destacados (N42).'),
    ):
        y = para(it, 729, y, head, 396, size=10.2, lead=13.0, color=NAVY, font='Roboto-Bold')
        y = para(it, 729, y + 2, body, 396, size=9.0, lead=11.6, color=INK) + 12
    if y > t3 - 4:
        L.WARN.append('bupfile: lecturas hasta %.0f' % y)
    return it


NEW64 = [buptime, bupguides, bupfile]
PLACE = [
    ('14', 'ssrifile', buptime),
    ('14', 'buptime', bupguides),
    ('14', 'bupguides', bupfile),
]
