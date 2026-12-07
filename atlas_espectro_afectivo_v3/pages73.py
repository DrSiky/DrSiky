"""Atlas v4.0 · lote 27 · monografía del pramipexol (tres láminas, patrón de las monografías del cap. 14).

PRAMIPEXOL I (pramtime): carril de la evidencia, escala 1980–2026 de pages59 (series, ensayos, cognición, PAX-BD, registro sueco).
PRAMIPEXOL II (pramguides): fichas fechadas (EMA, FDA) y discurso fechado de manuales, guías y revisiones.
PRAMIPEXOL III (pramfile): las dos fichas frente a frente, respuesta por brazo en tres ensayos y tres lecturas.

Fuentes en refs73 (P607–P623, N50–N51) y en P91, P602, L13 y L14. Verificadas el 2-dic-2026 en PubMed, PMC (CANMAT 2018), DailyMed y
CIMA. Ninguna agencia autoriza el pramipexol en la depresión. No prescriptivo.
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
    (1999.4, 'Carta: pramipexol en la depresión bipolar refractaria.', 'P607'),
    (2000.7, 'Retrospectivo, 0,70 mg/día de media: eficaz en 6 de 12 bipolares y 8 de 20 unipolares; una hipomanía transitoria.',
     'P608'),
    (2002.8, 'Abierto, 16 semanas, 37 resistentes (21 bipolares), 0,375–1,0 mg añadidos al antidepresivo: responden 21 de 31; '
             '10 abandonos por efectos adversos.', 'P609'),
    (2004.2, 'Doble ciego, 22 resistentes, añadido a eutimizantes, 6 semanas, 1,7 mg de media: respuesta 67 frente a 20 %; una '
             'hipomanía.', 'P610'),
    (2004.5, 'Doble ciego, 21 con TB II y litio o valproato, 6 semanas: respuesta 60 frente a 9 % (p = 0,02); hipomanía en 1 '
             'frente a 2.', 'P611'),
    (2010.7, 'Retrospectivo, 16 pacientes: la mitad lo deja a los 2 meses; la mejoría se mantiene hasta 36 semanas.', 'P612'),
    (2011.0, 'PET en 15 con TB II: baja el metabolismo orbitofrontal y prefrontal ventrolateral.', 'P613'),
    (2012.0, 'Cognición, 50 estables, 8 semanas: sin beneficio global; mejor en los estrictamente eutímicos (p = 0,03).',
     'P614'),
    (2017.4, 'Metaanálisis de agentes dopaminérgicos, 9 ECA (1.716): respuesta RR 1,25; viraje RR 0,96.', 'P616'),
    (2019.5, 'Metaanálisis, 5 ECA y 8 no aleatorizados (504, unipolares y bipolares): respuesta frente a placebo RR 1,77.',
     'P617'),
    (2021.5, 'Cognición, 60 con déficit, hasta 4,5 mg: la MCCB mejora más con placebo (4,12 frente a 1,15).', 'P618'),
    (2023.3, 'Metaanálisis observacional, 8 estudios (281): respuesta 62,5 %, igual en unipolares y bipolares.', 'P619'),
    (2025.1, 'PAX-BD, 39 de 290 previstos, hasta 2,5 mg de sal: QIDS-SR −4,4 frente a −2,1 a las 12 semanas (p = 0,087); '
             'respuesta final 46 frente a 6 %.', 'P620 · P621'),
    (2025.5, 'Coste-efectividad de PAX-BD: dominante para el NHS a 48 semanas (93 %).', 'P622'),
    (2026.6, 'Registro sueco, 3.105 tratados: exposición acumulada alta y trastorno por sustancias, HRa 2,54 en el TB.', 'P623'),
]
REG = [
    (1998.15, 'EMA: autoriza Mirapexin (23-feb-1998) en el Parkinson; después, en las piernas inquietas.', 'N51'),
    (2008.15, 'EMA: renovación de la autorización (23-feb-2008).', 'N51'),
    (2021.5, 'FDA: añade los síntomas de abstinencia (07/2021): apatía, ansiedad, depresión.', 'N50'),
    (2025.8, 'FDA, genérico (texto de 10/2025): Parkinson y piernas inquietas; síntomas de manía entre los efectos '
             'poscomercialización.', 'N50'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: más ECA que ningún antidepresivo salvo la paroxetina.', 'L13, pág. 784'),
    (2007.3, 'Algoritmo del TB I: alternativa, como IMAO o estimulante.', 'L13, pág. 752'),
    (2007.6, 'Tabla: 2 estudios, 43 pacientes, «añadido al litio».', 'L13, pág. 760'),
    (2013.8, 'Dell\'Osso y Ketter: a largo plazo, más dudas de tolerancia.', 'P615'),
    (2015.4, 'Fountoulakis: solo cita el ensayo del TB II y el de cognición.', 'L14, pp. 544, 587'),
    (2018.2, 'CANMAT/ISBD: tercera línea añadido, nivel 3, en la depresión del TB I y del TB II.', 'P91'),
    (2021.7, 'Bartoli y colaboradores: supera al placebo en la depresión bipolar con certeza baja.', 'P602'),
    (2025.3, 'PAX-BD: «no puede recomendarse ningún cambio en la práctica».', 'P621'),
]


def pramtime(n, part):
    it = new_page('Pramipexol: la evidencia, de las series a PAX-BD', 'PARTE %s  ·  MONOGRAFÍA · PRAMIPEXOL I' % part,
                  tag_ok(f'E · P607–P623, con año de publicación | I · un solo carril | relación con pp. {pg_new("pramguides")} y {pg_new("pramfile")}'), n)
    subtitle(it, 'Agonista D2/D3 del Parkinson: dos ensayos pequeños positivos en 2004, dos negativos en cognición y un ensayo '
                 'pragmático cerrado antes de tiempo.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Series, ensayos, revisiones y registros por año; cifras tal como las da cada fuente.', RED,
         EVID, width=196, size=9.0, lead=11.0)
    return it


def pramguides(n, part):
    it = new_page('Pramipexol: fichas y discurso (1998–2026)', 'PARTE %s  ·  MONOGRAFÍA · PRAMIPEXOL II' % part,
                  tag_ok(f'F · N50–N51 | E · P602, P615, P621, L13, L14 | G · P91 | I · cada carril por separado | relación con pp. {pg_new("pramtime")} y {pg_new("pramfile")}'), n)
    subtitle(it, 'Autorizado en el Parkinson y las piernas inquietas, nunca en la depresión; CANMAT lo deja en tercera línea.')
    axis(it, 140)
    lane(it, 158, 420, 'Fichas', 'EMA y FDA, por fecha.', TEAL, REG, width=196, size=9.0, lead=11.0)
    lane(it, 426, 790, 'Discurso', 'Manuales, guías y revisiones, fechados.', OCHRE, DISC, width=196, size=9.0, lead=11.0)
    return it


RESP = [  # (estudio, [(brazo, %, color)])
    ('Goldberg 2004 (22) · 6 semanas', [('pramipexol', 67, RED), ('placebo', 20, GRAY)]),
    ('Zarate 2004 (21) · 6 semanas', [('pramipexol', 60, RED), ('placebo', 9, GRAY)]),
    ('PAX-BD 2025 (39) · salida del ensayo', [('pramipexol', 46, RED), ('placebo', 6, GRAY)]),
]


def pramfile(n, part):
    it = new_page('Pramipexol: dos fichas, la respuesta y tres lecturas', 'PARTE %s  ·  MONOGRAFÍA · PRAMIPEXOL III' % part,
                  tag_ok('F · N50–N51 | E · P610–P623 | I · la respuesta de cada ensayo no se compara con la de los demás'), n)
    subtitle(it, 'Ninguna ficha menciona la depresión, pero las dos avisan de la manía, los impulsos y la abstinencia. La europea '
                 'pide evitar los antipsicóticos.')
    t0, t1 = 128.0, 352.0
    panel(it, 50, t0, 1141, t1, 'Las fichas frente a frente', accent=NAVY)
    rows = [
        ['Indicación', 'Parkinson; piernas inquietas primarias moderadas a graves.',
         'Parkinson idiopático; piernas inquietas idiopáticas moderadas a graves.', 'Ninguna menciona la depresión.'],
        ['Dosis', 'En sal: Parkinson desde 0,375 hasta 4,5 mg/día, en tres tomas.',
         'En base y en sal: hasta 3,3 mg de base (4,5 de sal); piernas inquietas, hasta 0,54 mg de base.',
         'PAX-BD da 2,5 mg de sal (unos 1,8 de base); los ensayos de 2004 no lo aclaran.'],
        ['Manía y psicosis', 'Síntomas de manía entre los efectos poscomercialización; no tratar a pacientes con psicosis '
         'mayor.', 'Vigilar la manía y el delirio (4.4); evitar los antipsicóticos concomitantes.',
         'En PAX-BD hubo más hipomanía, al parecer menor con antipsicótico (P621).'],
        ['Impulsos', 'Juego, sexualidad, gasto y atracones (5.3).', 'Ludopatía, hipersexualidad, compra compulsiva y '
         'atracones (4.4).', 'Registro sueco: más trastorno por sustancias con exposición alta en el TB (P623).'],
        ['Retirada', 'Apatía, ansiedad, depresión y fatiga (5.11, 07/2021).', 'Síndrome de abstinencia a agonistas; bajar '
         'por escalones.', 'La retirada puede deprimir en un fármaco que se usa como antidepresivo.'],
    ]
    _tab(it, 68, t0 + 50, [130, 330, 310, 285],
         ['Aspecto', 'FDA · genérico (N50, 10/2025)', 'EMA · Mirapexin (N51, consulta de 12/2026)', 'Lectura'],
         rows, size=9.2, lead=11.4, pad=4.0, where='pramfile-fichas', ymax=t1 - 8)
    t2, t3 = 364.0, 790.0
    panel(it, 50, t2, 700, t3, 'Respuesta por brazo en tres ensayos (%)', accent=TEAL)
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
    yy = para(it, 66, base + 36, 'Fuentes: P610, P611 y P620. Goldberg y Zarate miden la respuesta con la HAM-D y la MADRS a las 6 '
              'semanas; PAX-BD, con la QIDS-SR al salir del ensayo (48 semanas o la última visita tras la semana 16), con '
              'remisión 31 frente a 0 %. A las 12 semanas, su objetivo primario, la diferencia no fue significativa.', 620,
              size=8.7, lead=11.2, color=GRAY)
    if yy > t3 - 6:
        L.WARN.append('pramfile: gráfico hasta %.0f' % yy)
    panel(it, 711, t2, 1141, t3, 'Tres lecturas', accent=OCHRE)
    y = t2 + 56
    for head, body in (
        ('Tres ensayos pequeños', 'Los positivos de 2004 tienen 22 y 21 pacientes (P610, P611). PAX-BD aleatorizó 39 de 290 '
         'y no alcanzó su objetivo primario (d = −0,72; p = 0,087); sus ventajas a 36 y 48 semanas son secundarias (P620). En '
         'cognición, dos ensayos negativos (P614, P618).'),
        ('Un antidepresivo que avisa de la manía', 'Las fichas piden vigilar la manía y evitar los antipsicóticos (N50, N51); '
         'en PAX-BD la hipomanía parecía menor precisamente con antipsicótico (P621). El metaanálisis de agentes '
         'dopaminérgicos no vio más viraje, pero mezcla modafinilo y estimulantes (P616).'),
        ('Discrepancias de fuente', 'Goodwin y Jamison resumen el ensayo de Goldberg como añadido al litio (L13, pág. 760); se '
         'añadió a varios eutimizantes (P610; L13, pág. 486). En Van Meter, la MCCB mejoró más con placebo que con pramipexol '
         '(4,12 frente a 1,15; d = 0,56; p = 0,049), sin asociación en los modelos mixtos (P618).'),
    ):
        y = para(it, 729, y, head, 396, size=10.2, lead=13.0, color=NAVY, font='Roboto-Bold')
        y = para(it, 729, y + 2, body, 396, size=9.0, lead=11.6, color=INK) + 12
    if y > t3 - 4:
        L.WARN.append('pramfile: lecturas hasta %.0f' % y)
    return it


NEW73 = [pramtime, pramguides, pramfile]
PLACE = [
    ('14', 'tamfile', pramtime),
    ('14', 'pramtime', pramguides),
    ('14', 'pramguides', pramfile),
]
