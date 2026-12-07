"""Atlas v4.0 · lote 54 · monografía del valproato (tres láminas, patrón de la ziprasidona, pages60).

VALPROATO I (valtime): dos carriles, 1990–2026: ensayos y revisiones; cohortes (efectividad, suicidio y exposición fetal).
VALPROATO II (valguides): autorizaciones y guías; discurso fechado de manuales.
VALPROATO III (valfile): ficha de fuente única (FDA, N60), niveles de la misma ficha, las dos fichas frente a frente (FDA y
AEMPS, esta según el dosier D02) y tres discrepancias. El valproato no tiene receptorama: su mecanismo «no se ha establecido»
(N60, 12.1); la lámina dibuja en su lugar las referencias de concentración de la ficha.

Fuentes en refs77 (P734–P744, N60–N64) y claves ya existentes (P92, P94, P102, P332, P333, P335, P639, P725, P91, P323, D02,
L13, L14). Claves: E = ensayo, revisión u opinión de experto fechada; F = ficha o documento regulatorio; G = guía; I = lectura
del atlas. No prescriptivo.
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE
from pages54 import _tab
import pages57 as P57

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ escala 1990–2026 (la de pages57 empieza en 1993)
Y0, GRID = 1989.5, tuple(range(1990, 2027))


def _ranged(fn, *a, **k):
    old = P57.Y0, P57.GRID
    P57.Y0, P57.GRID = Y0, GRID
    try:
        return fn(*a, **k)
    finally:
        P57.Y0, P57.GRID = old


def axis(it, top):
    def draw():
        tx = P57.tx
        it.append(line_top(P57.TX0, top, P57.TX1, top, stroke=INK, lw=0.9))
        for y in GRID:
            lab = y % 2 == 0
            it.append(line_top(tx(y), top - (4 if lab else 2), tx(y), top + (4 if lab else 2), stroke=INK, lw=0.9))
            if lab:
                s = '%d' % y
                it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
        it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
        it.append(text(66, top + 16, '1990–2026', 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def lane(*a, **k):
    return _ranged(P57.lane, *a, **k)


# ------------------------------------------------------------------ carriles
EVID = [
    (1991.1, 'Manía resistente o intolerante al litio, 36 pacientes: YMRS −54 % (mediana) frente a −5 %; efecto de 1 a 4 días '
             'después de alcanzar niveles de 50–100 mg/L.', 'P734'),
    (1994.2, 'Manía, 179 aleatorizados 2:1:2 frente a litio y placebo, 3 semanas: mejoría ≥ 50 % en el 48, 49 y 25 %.', 'P332'),
    (2000.2, 'Añadido a neurolépticos en la manía, 136: respuesta del 70 frente al 46 % y menos dosis de neuroléptico.', 'P639'),
    (2000.4, 'Mantenimiento 52 semanas, 372 aleatorizados 2:1:1: sin diferencia en el tiempo hasta cualquier episodio, que era '
             'el objetivo principal; ventajas solo en desenlaces secundarios.', 'P333'),
    (2002.5, 'Frente a olanzapina, 248, 3 semanas: YMRS −10,4 frente a −13,4; remisión 34,1 frente a 47,2 %; peso +0,9 frente '
             'a +2,5 kg.', 'P736'),
    (2006.8, 'Forma ER, 377 hospitalizados: respuesta del 48 frente al 34 %, con separación desde el día 5.', 'P735'),
    (2008.9, 'Manía leve o moderada, 521: no separó del placebo a las 3 semanas (la olanzapina sí); un tercio a más de la mitad, '
             'con niveles bajos.', 'P744'),
    (2009.4, 'Manía de 10 a 17 años, 150, forma ER: YMRS −8,8 frente a −7,9, negativo.', 'P737'),
    (2010.1, 'BALANCE, 330, abierto, hasta 24 meses: nueva intervención en el 69 % con valproato, 59 % con litio y 54 % con la '
             'combinación; litio frente a valproato, HR 0,71 (0,51–1,00).', 'P335'),
    (2010.3, 'Ensayo ER de 1998–1999, publicado en 2010: 225, negativo; abandonaron el 83 y el 82 %.', 'P743'),
    (2010.6, 'Depresión bipolar, cuatro ensayos, 142 pacientes: respuesta RR 2,10 (39,3 frente a 17,5 %).', 'P738'),
    (2012.4, 'TEAM, manía de niños, 279 sin tratamiento previo: respuesta del 24,0 % con divalproato y del 68,5 % con '
             'risperidona.', 'P92'),
    (2013.8, 'Cochrane, 6 ECA y 876 pacientes: frente a placebo, abandono por episodio RR 0,68 (NNTB 8); frente a litio, RR 1,02.',
     'P739'),
    (2017.9, 'GERI-BD, manía a partir de los 60 años, 224: el litio redujo más la YMRS en 9 semanas; respuesta 79 frente a 73 %.',
     'P94'),
]
COH = [
    (2013.2, 'NEAD, 311 niños: CI a los 6 años de 97 tras valproato frente a 105–108 tras carbamazepina, lamotrigina o '
             'fenitoína; efecto dependiente de la dosis.', 'P740', -172),
    (2013.6, 'Dinamarca, 655.615 nacimientos: autismo en el 4,42 % de los expuestos al valproato frente al 1,53 % global; HR '
             'ajustado 2,9.', 'P741', -172),
    (2016.1, 'Reino Unido, 5.089 en monoterapia: el 75 % había fracasado a los 0,98 años con valproato y a los 2,05 con litio.',
     'P725', 0),
    (2017.5, 'Suecia, 51.535 con TB: eventos suicidas HR 0,86 con litio y 1,02 con valproato.', 'P102', 0),
    (2018.4, 'EURAP, 7.355 embarazos: malformaciones mayores del 10,3 % con valproato frente al 2,9 % con lamotrigina; '
             'dependientes de la dosis.', 'P742', 0),
]
REG = [
    (2003.0, 'FDA, revisión de Zyprexa: Depakote está aprobado en la manía solo a corto plazo; el litio, también en el '
             'mantenimiento.', 'N64'),
    (2009.4, 'FDA, Depakote ER S-001: reescribe la advertencia; el uso de más de 3 semanas no se ha demostrado.', 'N64'),
    (2013.1, 'CANMAT/ISBD 2013, según Fountoulakis: primera línea en la manía y el mantenimiento; segunda en la depresión TB-I.',
     'P323 · L14'),
    (2013.4, 'FDA, 5/2013: recuadro de riesgo fetal (malformaciones y CI); contraindicado en la profilaxis de la migraña en el '
             'embarazo.', 'N60'),
    (2014.8, 'EMA (PRAC 10-oct, CMDh 21-nov): no prescribir en el TB a niñas ni a mujeres que puedan gestar, salvo fracaso o '
             'intolerancia de alternativas.', 'N61'),
    (2018.2, 'CANMAT/ISBD 2018: divalproato de primera línea en la manía y el mantenimiento; segunda en la depresión TB-I.', 'P91'),
    (2018.5, 'EMA, artículo 31: contraindicado en el embarazo en el TB y en mujeres con capacidad de gestación sin programa de '
             'prevención del embarazo.', 'N62'),
    (2024.0, 'PRAC, 12-ene-2024: precauciones en varones por un riesgo potencial de neurodesarrollo en sus hijos.', 'N63'),
    (2026.2, 'FDA, 3/2026: revisa 5.2–5.3; la eficacia más allá de 3 semanas sigue sin demostrarse.', 'N60'),
    (2026.5, 'PRAC, junio de 2026, según D02: estudios inconsistentes y causalidad incierta; mantiene las medidas de 2024.', 'D02'),
    (2026.7, 'AEMPS, Depakine Crono, 9/2026, según D02: manía si el litio está contraindicado o no se tolera; continuación '
             'individual.', 'D02'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: en Pope completaron las 3 semanas el 24 % con divalproato y el 21 % con placebo.',
     'L13 · pág. 734'),
    (2007.2, 'Goodwin y Jamison: en Bowden 1994, respuesta del 27 % en los que habían respondido al litio, frente al 60 % con '
             'litio.', 'L13 · pág. 734'),
    (2007.4, 'Goodwin y Jamison: preferible en la manía irritable o mixta y en la ciclación rápida.', 'L13 · pág. 734'),
    (2007.6, 'Goodwin y Jamison: efecto antidepresivo «modesto», con Bowden.', 'L13 · pág. 763'),
    (2007.8, 'Goodwin y Jamison: su papel preventivo es menos claro que el del litio; los análisis secundarios solo generan '
             'hipótesis.', 'L13 · págs. 829–830'),
    (2007.95, 'Goodwin y Jamison: ovario poliquístico en el 10,5 frente al 1,4 % en STEP-BD; más efectos por encima de 125 µg/mL.',
     'L13 · pág. 809'),
    (2015.0, 'Fountoulakis: tres ensayos positivos y dos fallidos en la manía; efecto sobre la psicosis desconocido.',
     'L14 · pág. 482'),
    (2015.3, 'Fountoulakis: en Pope abandonaron por ineficacia el 24 frente al 63 %; Bowden 1994 solo da gráficas.',
     'L14 · pág. 481'),
    (2015.6, 'Fountoulakis: la forma ER no mejoró el ánimo elevado, la presión del habla ni la grandiosidad.', 'L14 · pág. 482'),
]


def valtime(n, part):
    it = new_page('Valproato: la evidencia, de Pope (1991) a EURAP (2018)', 'PARTE %s  ·  MONOGRAFÍA · VALPROATO I' % part,
                  tag_ok(f'E · P734–P744, P92, P94, P102, P332, P333, P335, P639, P725, con año de publicación | I · dos carriles | relación con pp. {pg_new("valguides")}, {pg_new("valfile")} y {pg_new("lithtime")}'), n)
    subtitle(it, 'Antimaníaco en tres ensayos con placebo y fallido en dos; en la prevención, el análisis principal fue negativo y '
                 'BALANCE lo dejó por detrás del litio. Las cohortes de exposición fetal cambian su lugar.')
    axis(it, 140)
    lane(it, 158, 552, 'Ensayos y revisiones', 'Por año de publicación. Cifras tal como las da cada artículo.', RED,
         EVID, width=200, size=9.1, lead=11.0)
    lane(it, 558, 790, 'Cohortes', 'Efectividad, suicidio y exposición fetal (E4).', PURPLE, COH, width=160, size=8.9, lead=10.8)
    return it


def valguides(n, part):
    it = new_page('Valproato: autorizaciones, guías y discurso (2003–2026)', 'PARTE %s  ·  MONOGRAFÍA · VALPROATO II' % part,
                  tag_ok(f'F · N60–N64, D02 | G · P91, P323 | H · L13 (2007), L14 (2015), fechados | I · cada carril por separado | relación con pp. {pg_new("valtime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'La FDA lo aprobó en la epilepsia en 1983 y después en la manía, solo a corto plazo; las guías lo mantienen en '
                 'primera línea. Lo que ha cambiado su lugar es la seguridad reproductiva.')
    axis(it, 140)
    # Cuatro columnas fijas (borde izquierdo de la caja) para que ninguna guía cruce otra caja.
    cols = {'N64a': 451, 'N64b': 623, 'L14': 623, 'N60a': 795, 'N61': 795, 'P91': 795, 'N62': 795,
            'N63': 968, 'N60b': 968, 'D02a': 968, 'D02b': 968}
    order = ['N64a', 'N64b', 'L14', 'N60a', 'N61', 'P91', 'N62', 'N63', 'N60b', 'D02a', 'D02b']
    reg = [(e[0], e[1], e[2], cols[k] - (P57.TX0 + (e[0] - Y0) * (P57.TX1 - P57.TX0) / (P57.Y1 - Y0))) for k, e in zip(order, sorted(REG, key=lambda e: e[0]))]
    lane(it, 158, 440, 'Autorizaciones y guías', 'FDA, EMA, AEMPS y CANMAT.', TEAL, reg, width=168, size=9.0, lead=10.9)
    lane(it, 446, 790, 'Discurso de manuales', 'Opinión de experto fechada (H).', OCHRE, DISC, width=186)
    return it


# ------------------------------------------------------------------ lámina III
def valfile(n, part):
    it = new_page('Valproato: la ficha, los niveles y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · VALPROATO III' % part,
                  tag_ok('F · N60 (fuente única de la ficha y de los niveles), D02 (ficha española) | E · P332–P335, P734–P744, P91, L13, L14 | I · un nivel total no es la fracción activa'), n)
    subtitle(it, 'Las dos fichas difieren en la indicación, la continuación y el embarazo; coinciden en el recuadro de '
                 'hepatotoxicidad, riesgo fetal y pancreatitis.')
    # ---- ficha FDA
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 560, t1, 'Ficha de fuente única · FDA (N60; 3/2026)', accent=NAVY)
    rows = [
        ('Indicación', 'Episodios maníacos del TB, por ensayos de 3 semanas. Más allá de 3 semanas, eficacia y seguridad no '
                       'demostradas: reevaluar.'),
        ('Dosis', '750 mg/día repartidos, subiendo lo antes posible; en los ensayos, valle de 50–125 µg/mL en unos 14 días. '
                  'Máximo, 60 mg/kg/día.'),
        ('Recuadro', 'Hepatotoxicidad (sobre todo los 6 primeros meses; contraindicado con POLG), riesgo fetal y pancreatitis.'),
        ('Manía', 'Náuseas 22 frente a 15 %; somnolencia 19 frente a 12; vómitos 12 frente a 3, la única diferencia significativa. '
                  'Abandono por intolerancia, 8 %.'),
        ('Sangre y NH3', 'Plaquetas bajas con ≥ 110 µg/mL (mujeres) o ≥ 135 (varones); hiperamonemia aun con función hepática '
                         'normal, también con topiramato.'),
        ('Interacciones', 'Los carbapenémicos lo hunden; la semivida de la lamotrigina pasa de 26 a 70 h; los inductores '
                          'duplican su aclaramiento.'),
        ('Embarazo', 'Espina bífida en el 1–2 % frente al 0,06–0,07 %; malformación mayor en el 9–11 % con unos 1.000 mg/día.'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.0, lead=11.1, pad=3.4,
         where='valfile-ficha', ymax=t1 - 8)
    # ---- niveles de la ficha
    panel(it, 571, t0, 1141, t1, 'Niveles de valproato total · referencias de la ficha FDA (µg/mL)', accent=PURPLE)
    xb0, xb1, lo, hi = 600, 1110, 0.0, 150.0

    def X(v):
        return xb0 + (xb1 - xb0) * (v - lo) / (hi - lo)
    bands = [(50, 125, 'Manía: valle en los ensayos (2.1)', RED), (50, 100, 'Epilepsia: rango habitual (12.2)', TEAL)]
    y = t0 + 62
    for a, b, lab, col in bands:
        it.append(rect_top(X(a), y, X(b), y + 14, 3, fill=col))
        it.append(text(X(a), y - 4, lab, 'Roboto-Medium', 8.8, INK))
        y += 34
    base = y + 4
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in range(0, 151, 25):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    for v, lab in ((110, '♀ 110'), (135, '♂ 135')):
        it.append(line_top(X(v), t0 + 46, X(v), base, stroke=OCHRE, lw=1.1))
        it.append(text(X(v) - sw(lab, 'Roboto-Medium', 8.4) / 2, t0 + 42, lab, 'Roboto-Medium', 8.4, OCHRE))
    para(it, 589, base + 30, 'Líneas ocres: concentración total desde la que sube la probabilidad de trombocitopenia (2.4, 5.8). '
         'La unión a proteínas es saturable: la fracción libre pasa del 10 % a 40 µg/mL al 18,5 % a 130 µg/mL, y es mayor en '
         'ancianos, hiperlipidemia y enfermedad hepática o renal. Por eso el nivel total no refleja con fiabilidad la forma '
         'activa (12.2). La ficha española pide vigilancia estrecha por encima de 45 mg/kg/día (D02).', 534, size=9.0,
         lead=11.8, color=INK)
    # ---- fichas frente a frente
    t2 = 416.0
    panel(it, 50, t2, 1141, 616, 'Las dos fichas frente a frente', accent=TEAL)
    rows2 = [
        ['Indicación en el TB', 'Episodios maníacos (Depakote); maníacos o mixtos (Depakote ER).',
         'Episodios maníacos cuando el litio está contraindicado o no se tolera.', 'En España, segunda opción tras el litio.'],
        ['Continuación', 'Sin datos controlados más allá de 3 semanas; reevaluar el uso prolongado.',
         'Puede considerarse de forma individual en quien respondió.', 'Mismos ensayos, redacción opuesta.'],
        ['Embarazo', 'No usar salvo fracaso o rechazo de alternativas; contraindicado solo en la migraña.',
         'Contraindicado en el TB; en mujeres que pueden gestar, programa de prevención del embarazo.',
         'Europa contraindica; EE. UU. desaconseja.'],
        ['Varones', 'Solo infertilidad masculina (8.3).', 'Precauciones desde 2024: anticoncepción y no donar semen hasta 3 '
         'meses después.', 'Señal «inconsistente» (N63).'],
    ]
    _tab(it, 68, t2 + 50, [126, 312, 344, 268], ['Aspecto', 'FDA · N60, 3/2026', 'AEMPS · D02, 9/2026', 'Lectura (I)'], rows2,
         size=9.1, lead=11.3, pad=3.9, where='valfile-fichas', ymax=608)
    # ---- discrepancias
    t3 = 628.0
    tq = card_row(it, [
        dict(title='Antimaníaco con ensayos fallidos', pill='E · G', body=[
            'Tres ensayos con placebo positivos (P734, P332, P735) frente a dos fallidos (P743, P744), uno negativo en jóvenes '
            '(P737) y una respuesta del 24 % en la manía infantil (P92). En la red de 2011 es de los menos eficaces. CANMAT lo '
            'mantiene en primera línea (P91).']),
        dict(title='Prevención sin objetivo principal', pill='E · F · G', body=[
            'El ensayo de 52 semanas fue negativo en su objetivo principal (P333); Cochrane halla RR 0,68 en un desenlace de '
            'abandono (P739) y BALANCE lo deja por detrás del litio (P335). La FDA no reconoce el uso de más de 3 semanas '
            '(N60); CANMAT lo pone en primera línea.']),
        dict(title='Cifras que no casan', pill='I', body=[
            'Del ensayo de Pope, Goodwin y Jamison dan un 24 % de pacientes que completaron (pág. 734) y Fountoulakis, un 24 % '
            'de abandonos por ineficacia (pág. 481); el resumen publicado no da ninguna de las dos. En Bowden 1994, el 27 % de Goodwin y Jamison '
            'matiza la eficacia «independiente» del litio del resumen publicado (P332).'])],
        t3, X3, where='valfile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('valfile: tarjetas hasta %.0f' % tq)
    return it


for _f in (valtime, valguides, valfile):
    _f.nofix = True
PLACE = [
    ('14', 'lithcirc', valtime),
    ('14', 'valtime', valguides),
    ('14', 'valguides', valfile),
]
