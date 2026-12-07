"""Atlas v4.0 · lote 62 · monografía de la venlafaxina, patrón de pages83.

VENLAFAXINA I (venltime): dos carriles, 1998–2026: la monoterapia del TB II y el viraje en uso añadido y en la práctica.
VENLAFAXINA II (venlguides): fichas (FDA, AEMPS) y guías (ISBD, CANMAT/ISBD); lectura de Goodwin y Jamison (L13) y de
Fountoulakis (L14), con página; tabla por fase.
VENLAFAXINA III (venlfile): ficha, viraje por brazo, la venlafaxina a uno y otro lado del Atlántico y tres discrepancias.

Fuentes en refs85 (P831–P842, N72, N73) y claves ya existentes (P211, P216, P411, P417, P428, P473, P706, P91). No prescriptivo.
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, dot, card_row, subtitle, para  # noqa: F401
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE  # noqa: F401
from pages54 import _tab
import pages57 as P57

PG = None
POS = {}


def pg_new(name):
    return POS[name]


# ------------------------------------------------------------------ escala 1998–2026
Y0, GRID = 1997.5, tuple(range(1998, 2027))


def _ranged(fn, *a, **k):
    old = P57.Y0, P57.GRID
    P57.Y0, P57.GRID = Y0, GRID
    try:
        return fn(*a, **k)
    finally:
        P57.Y0, P57.GRID = old


def X(y):
    return P57.TX0 + (y - Y0) * (P57.TX1 - P57.TX0) / (P57.Y1 - Y0)


def axis(it, top):
    def draw():
        tx = P57.tx
        it.append(line_top(P57.TX0, top, P57.TX1, top, stroke=INK, lw=0.9))
        for y in GRID:
            it.append(line_top(tx(y), top - 4, tx(y), top + 4, stroke=INK, lw=0.9))
            s = '%d' % y
            it.append(text(tx(y) - sw(s, 'Roboto-Medium', 9) / 2, top + 16, s, 'Roboto-Medium', 9, INK))
        it.append(text(66, top + 4, 'Escala lineal', 'Roboto-Regular', 8.8, GRAY))
        it.append(text(66, top + 16, '1998–2026', 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def lane(*a, **k):
    return _ranged(P57.lane, *a, **k)




# ------------------------------------------------------------------ carriles
BTII = [
    (1998.8, 'Amsterdam, 17 con TB II frente a 31 unipolares, 6 semanas: eficacia similar; ningún viraje maníaco.', 'P831'),
    (2000.7, 'Reanálisis post hoc de 15 mujeres con TB II y 17 unipolares: misma eficacia; ni hipomanía ni ciclación rápida.',
     'P832 · L14'),
    (2008.3, 'Frente a litio, abierto, 43 y 40, 12 semanas: completan 79,1 frente a 37,5 %; respuesta 58,1 frente a 20,0 %; '
             'remisión 44,2 frente a 7,5 %.', 'P833'),
    (2008.4, 'Mismo ensayo por ciclación: la ventaja no depende de ciclar rápido y no hay más conversiones del ánimo.',
     'P834'),
    (2009.6, '17 que no respondieron al litio pasan a venlafaxina: la HAM-D mejora (p < 0,0005); la YMRS no cambia '
             '(p = 0,179).', 'P835'),
    (2015.5, 'Continuación de 6 meses en respondedores: recaen 7,5 frente a 26,7 % (p = 0,079); igual hipomanía.', 'P836'),
    (2016.1, 'Doble ciego, 65 frente a 64, 12 semanas: respuesta 67,7 frente a 34,4 %; remisión 58,5 frente a 28,1 %; '
             'hipomanía sin diferencia.', 'P837'),
    (2016.3, 'Cicladores rápidos en la continuación: hipomanía en el 17,6 % con venlafaxina y el 42,9 % con litio (p = 0,31).',
     'P473'),
    (2016.8, 'Cada antidepresivo previo reduce la respuesta (OR 0,75) y la remisión (OR 0,68), no la recaída.', 'P838'),
    (2017.85, 'Calidad de vida sin diferencia frente al litio, pese a la mejor HAM-D.', 'P839'),
    (2017.9, 'La preocupación incontrolable residual predice la recaída más que la depresión residual.', 'P840'),
    (2023.3, 'Frente a bupropión, 40 con TB II, 4 semanas, 75 frente a 100 mg: HAM-D sin diferencia.', 'P428'),
]
VIRAJE = [
    (2002.4, 'Frente a paroxetina, añadidas, simple ciego, 60, 6 semanas: respuesta 48 y 43 %; abandono por viraje 13 frente '
             'a 3 %.', 'P411 · L14'),
    (2006.2, 'Post, 174 con eutimizante, 10 semanas: respuesta 49–53 % en los tres brazos; viraje 29 % con venlafaxina, 9 con '
             'sertralina y 10 con bupropión.', 'P211 · L14'),
    (2006.3, 'Misma red, fases aguda y de continuación: cociente viraje completo/hipomanía breve 3,60, frente a 1,67 y 0,85.',
     'P216'),
    (2013.8, 'Dos pacientes bipolares con (hipo)manía mientras se retiraba gradualmente la venlafaxina.', 'P842'),
    (2015.2, 'Depresión unipolar, sur de Londres: paso posterior a manía o TB, HR 1,35 [1,07–1,70] con venlafaxina y 1,34 '
             'con ISRS.', 'P706'),
    (2021.4, 'Consultas alemanas, 574 en monoterapia: fracaso a 24 meses del 85,2 %; HR frente a litio 1,14 (1,02–1,27).',
     'P841'),
]


def venltime(n, part):
    it = new_page('Venlafaxina: la evidencia, de 1998 a 2026', 'PARTE %s  ·  MONOGRAFÍA · VENLAFAXINA I' % part,
                  tag_ok(f'E · P831–P842, P211, P216, P411, P428, P473, P706 | I · dos carriles | relación con pp. {pg_new("venlguides")} y {pg_new("venlfile")}'), n)
    subtitle(it, 'En el TB II, sola, supera al litio sin más hipomanía, en estudios de un único grupo; añadida en poblaciones '
                 'mixtas, vira más que la sertralina, el bupropión o la paroxetina.')
    axis(it, 140)
    a = sorted(BTII, key=lambda e: e[0])
    acol = [222] * 2 + [440] * 3 + [660] * 4 + [880] * 3
    a = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(acol, a)]
    lane(it, 158, 452, 'Depresión del TB II en monoterapia', 'Series, ensayo abierto y doble ciego frente a litio, y sus '
         'análisis secundarios.', TEAL, a, width=210, size=10.0, lead=12.6)
    b = sorted(VIRAJE, key=lambda e: e[0])
    bcol = [222] * 2 + [440] * 2 + [660] * 2
    b = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(bcol, b)]
    lane(it, 458, 652, 'Viraje: uso añadido y práctica', 'Ensayos con eutimizante, casos de retirada y registros.',
         PURPLE, b, width=210, size=10.3, lead=12.9)
    tq = card_row(it, [
        dict(title='1998–2010: abierto', pill='E · I', body=[
            'Dos estudios pequeños en el TB II (P831, P832) y un ensayo abierto frente a litio (P833) con dos análisis '
            'secundarios (P834, P835): más respuesta y la YMRS estable. Todos del mismo grupo.']),
        dict(title='2015–2023: doble ciego', pill='E · I', body=[
            'El ensayo de 129 pacientes (P837) confirma la ventaja aguda; la continuación no separa en la recaída (P836) ni '
            'en la calidad de vida (P839). Frente al bupropión, igual a 4 semanas (P428).']),
        dict(title='2002–2021: viraje y práctica', pill='E · I', body=[
            'Añadida al eutimizante, más viraje que paroxetina, sertralina o bupropión (P411, P211, P216). En la práctica '
            'alemana, la mayoría de las monoterapias fracasa en dos años (P841).'])],
        664, X3, where='venltime', bsize=9.8, lead=13.0)
    if tq > 790:
        L.WARN.append('venltime: tarjetas hasta %.0f' % tq)
    return it


REG = [
    (1999.25, 'AEMPS, 1-abr-1999: Vandral retard, en la depresión mayor y la ansiedad; nunca en el TB.', 'N73'),
    (1999.6, 'FDA, etiquetado de 1999: manía o hipomanía en el 0,5 % de los tratados en los ensayos de depresión, 0 % con '
             'placebo; cautela si hubo manía.', 'N72'),
    (2013.6, 'ISBD: ISRS y bupropión viran menos que tricíclicos e IRSN; evitar la monoterapia antidepresiva en el TB I.',
     'P417'),
    (2018.3, 'CANMAT/ISBD 2018: segunda línea en monoterapia en la depresión del TB II (nivel 2), sobre todo si no es mixta.',
     'P91'),
    (2018.5, 'CANMAT/ISBD 2018: segunda línea en el mantenimiento del TB II (nivel 2); en el TB I no la recoge.', 'P91'),
    (2023.6, 'FDA, ficha de 2023: cribar antecedentes personales o familiares de TB, manía o hipomanía antes de empezar.',
     'N72'),
    (2024.4, 'CIMA, revisión de mayo de 2024: manía e hipomanía «poco frecuentes»; precaución con antecedentes de TB.', 'N73'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: ISRS y bupropión viran menos que los tricíclicos, salvo la venlafaxina.', 'L13 · p. 756'),
    (2007.2, 'El bupropión parece virar menos que un tricíclico o que la venlafaxina.', 'L13 · p. 768'),
    (2007.4, 'En Post 2006, remisión sin viraje: 38 % con bupropión, 27 % con sertralina y 18 % con venlafaxina (RR 2,13).',
     'L13 · p. 769'),
    (2007.6, 'Vieta 2002: respuesta similar, pero sin viraje la paroxetina superó a la venlafaxina.', 'L13 · p. 769'),
    (2015.0, 'Fountoulakis: los abandonos por viraje explican buena parte del fracaso de la venlafaxina en los ensayos.',
     'L14 · p. 404'),
    (2015.2, 'Al año, viraje del 21,8 % con venlafaxina frente al 14,9 % con bupropión (Leverich 2006).', 'L14 · p. 591'),
    (2015.4, 'Lectura posible: eficaz en la depresión bipolar, pero con más riesgo de viraje.', 'L14 · p. 591'),
    (2015.6, 'Añadida a litio o valproato: tercera línea para CANMAT/ISBD 2013 y segunda para la WFSBP.',
     'L14 · pp. 646 y 651'),
]


def venlguides(n, part):
    it = new_page('Venlafaxina: fichas, guías y manuales (1999–2026)', 'PARTE %s  ·  MONOGRAFÍA · VENLAFAXINA II' % part,
                  tag_ok(f'F · N72, N73 | G · P417, P91 | H · L13, L14, lectura de manual | I · cada carril por separado | relación con pp. {pg_new("venltime")} y {pg_new("venlfile")}'), n)
    subtitle(it, 'Ninguna agencia la autoriza en el TB y ambas fichas advierten del viraje. Las guías la admiten en el TB II, en '
                 'segunda línea; en el TB I, solo añadida y en líneas posteriores.')
    axis(it, 140)
    cols = [230] * 2 + [700] * 3 + [921] * 2
    reg = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(cols, sorted(REG, key=lambda e: e[0]))]
    lane(it, 158, 352, 'Fichas y guías', 'FDA, AEMPS, ISBD y CANMAT/ISBD.', TEAL, reg, width=210, size=10.0, lead=12.4)
    scol = [300] * 4 + [700] * 4
    dis = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(scol, sorted(DISC, key=lambda e: e[0]))]
    lane(it, 358, 566, 'Lectura de los manuales', 'Goodwin y Jamison 2007 (L13) y Fountoulakis 2015 (L14), con página.',
         OCHRE, dis, width=380, size=10.0, lead=12.2)
    t2 = 578.0
    panel(it, 50, t2, 1141, 790, 'Cada guía y cada ficha, por fase', accent=TEAL)
    rows = [
        ['CANMAT/ISBD 2018 (P91)', 'No la recoge.', 'Segunda línea en monoterapia (nivel 2), sobre todo en la depresión no '
         'mixta.', 'TB II: segunda línea en monoterapia (nivel 2).'],
        ['CANMAT/ISBD 2013 (L14, pág. 646)', 'Añadida a litio o valproato: tercera línea.', '—', '—'],
        ['WFSBP (L14, pág. 651)', 'Añadida a litio o valproato: segunda línea.', '—', '—'],
        ['ISBD 2013 (P417)', 'Evitar la monoterapia; los IRSN viran más que ISRS y bupropión.', '—', '—'],
        ['FDA y AEMPS (N72, N73)', 'Sin indicación; cribar (FDA) o usar con precaución (AEMPS) si hay antecedentes de TB.',
         'Sin indicación.', 'Sin indicación; la AEMPS autoriza la prevención de la depresión mayor recurrente.'],
    ]
    _tab(it, 68, t2 + 48, [190, 330, 285, 250], ['Fuente', 'Depresión del TB I', 'Depresión del TB II', 'Mantenimiento'],
         rows, size=9.2, lead=11.3, pad=3.4, where='venlguides-fase', ymax=760)
    para(it, 68, 772, '—: la fuente consultada no da una posición para esa fase. Las posiciones de CANMAT/ISBD 2013 y de la '
         'WFSBP se leen en Fountoulakis 2015 (L14), no en las guías originales.', 1000, size=8.8, lead=11, color=GRAY)
    return it


# ------------------------------------------------------------------ lámina III
def venlfile(n, part):
    it = new_page('Venlafaxina: la ficha, el viraje y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · VENLAFAXINA III' % part,
                  tag_ok('F · N72, N73 | E · P411, P211, P473, P833–P841 | I · cada ensayo define el viraje a su manera; las barras no se comparan entre ensayos'), n)
    subtitle(it, 'Con eutimizante, la venlafaxina vira en el 13 al 29 % de los pacientes en ensayos de 6 a 10 semanas; en el '
                 'TB II, sola, no produjo más hipomanía que el litio.')
    t0, t1 = 128.0, 424.0
    panel(it, 50, t0, 560, t1, 'Ficha · FDA (N72) y AEMPS (N73)', accent=NAVY)
    rows = [
        ('Indicación', 'FDA: depresión mayor, ansiedad generalizada, ansiedad social y pánico. AEMPS: además, prevención de '
                       'las recurrencias de la depresión mayor. Ninguna en el TB.'),
        ('Dosis', 'CIMA: 75 mg/día de liberación prolongada; en la depresión, hasta 375 mg, con aumentos cada 2 semanas o '
                  'más (N73).'),
        ('Cinética', 'Semivida de 5 ± 2 h de la venlafaxina y de 11 ± 2 h de la O-desmetilvenlafaxina, activa, formada por '
                     'el CYP2D6 (N72, 1999).'),
        ('Viraje', 'Manía o hipomanía en el 0,5 % frente al 0 % con placebo en los ensayos de depresión de Effexor; 0,3 '
                   'frente a 0,0 % con la forma retardada (N72). CIMA: «poco frecuente».'),
        ('Tensión', 'Hipertensión sostenida dependiente de la dosis: del 3 al 7 % con 100–300 mg y del 13 % por encima de '
                    '300 mg (N72, 1999).'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=10.0, lead=12.8, pad=5.0,
         where='venlfile-ficha', ymax=t1 - 8)
    # ---- viraje por brazo
    panel(it, 571, t0, 1141, t1, 'Viraje o hipomanía por brazo, tal como lo da cada fuente (%)', accent=PURPLE)
    xa0, xa1 = 800, 1060

    def H(v):
        return xa0 + (xa1 - xa0) * v / 45.0
    groups = [
        ('Vieta 2002 · abandono por viraje', 'P411 · 6 semanas', [(13, 'venlafaxina', PURPLE), (3, 'paroxetina', GRAY)]),
        ('Post 2006 · fase aguda', 'P211 · 10 semanas', [(29, 'venlafaxina', PURPLE), (9, 'sertralina', GRAY),
                                                         (10, 'bupropión', GRAY)]),
        ('Leverich 2006 · al año', 'L14, pág. 591', [(21.8, 'venlafaxina', PURPLE), (14.9, 'bupropión', GRAY)]),
        ('TB II, cicladores · continuación', 'P473 · 6 meses', [(17.6, 'venlafaxina', PURPLE), (42.9, 'litio', GRAY)]),
        ('Ficha FDA · depresión mayor', 'N72 · Effexor', [(0.5, 'venlafaxina', PURPLE), (0.0, 'placebo', GRAY)]),
    ]
    y = t0 + 44
    for lab, src, bars in groups:
        it.append(text(589, y + 9, lab, 'Roboto-Regular', 8.8, INK))
        it.append(text(589, y + 21, src, 'Roboto-Regular', 8.2, GRAY))
        for k, (v, nm, col) in enumerate(bars):
            yy = y + 11 * k
            it.append(rect_top(xa0, yy, max(H(v), xa0 + 1.2), yy + 8, 2, fill=col))
            s = ('%g' % v).replace('.', ',') + ' · ' + nm
            it.append(text(max(H(v), xa0 + 1.2) + 4, yy + 7.5, s, 'Roboto-Regular', 8.0, GRAY))
        y += max(30, 11 * len(bars) + 8)
    base = y + 2
    it.append(line_top(xa0, base, xa1, base, stroke=INK, lw=0.7))
    for v in range(0, 46, 15):
        it.append(line_top(H(v), base - 3, H(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(H(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    para(it, 589, base + 26, 'Morado: venlafaxina; gris: comparador. Los cuatro primeros grupos son bipolares; la ficha, no. En '
         'el ensayo doble ciego del TB II (P837) no hubo diferencia en los síntomas hipomaníacos y no se da una tasa.', 534,
         size=9.0, lead=11.6, color=INK)
    # ---- a uno y otro lado
    t2 = 436.0
    panel(it, 50, t2, 1141, 628, 'La venlafaxina a uno y otro lado del Atlántico', accent=OCHRE)
    rows2 = [
        ['Autorización', 'Effexor XR: depresión mayor, ansiedad generalizada, ansiedad social y pánico (N72).',
         'Vandral desde 1999: lo mismo, más la prevención de recurrencias depresivas (N73).',
         'Ninguna agencia la autoriza en el TB.'],
        ['Advertencia', 'Cribar antecedentes personales o familiares de TB, manía o hipomanía antes de empezar (N72, 2023).',
         'Usar con precaución si hay antecedentes personales o familiares de TB (N73).',
         'Misma advertencia; la FDA pide cribar, la AEMPS, precaución.'],
        ['Viraje en ficha', '0,3 frente a 0,0 % con la forma retardada en la depresión mayor (N72).',
         'Manía e hipomanía, «poco frecuentes» (N73).', 'Cifras de ensayos no bipolares.'],
        ['Guías', 'CANMAT/ISBD 2018: segunda línea en el TB II, agudo y mantenimiento (P91).',
         'WFSBP: segunda línea añadida en la depresión bipolar (L14, pág. 651).',
         'El uso en el TB descansa en las guías, no en la ficha.'],
    ]
    _tab(it, 68, t2 + 50, [110, 345, 330, 265], ['Aspecto', 'Norteamérica · N72, P91', 'España y Europa · N73, L14',
                                                 'Lectura (I)'],
         rows2, size=9.4, lead=11.8, pad=4.2, where='venlfile-atl', ymax=620)
    t3 = 640.0
    tq = card_row(it, [
        dict(title='Un solo grupo para el TB II', pill='E · G · I', body=[
            'Toda la evidencia en monoterapia del TB II procede del equipo de Amsterdam (P831–P840): dos estudios pequeños, '
            'un ensayo abierto y uno doble ciego de 129 pacientes con sus análisis secundarios. Sobre esa base, CANMAT/ISBD '
            'le da nivel 2 (P91).']),
        dict(title='Vira añadida, no sola en el TB II', pill='E · H · I', body=[
            'Con eutimizante, en muestras de TB I y II, viró más que la paroxetina, la sertralina o el bupropión (P411, P211; '
            'L14, pág. 591). Sola en el TB II no subió la hipomanía frente al litio (P837). Población y definición difieren.']),
        dict(title='Mejor HAM-D, misma calidad de vida', pill='E · G · I', body=[
            'Frente al litio dobló la respuesta (P837), pero la calidad de vida no difirió (P839). CANMAT atribuye la '
            'desventaja preventiva del litio a niveles medios de 0,7 mEq/L; para el TB II propone 0,8–1,2 (P91).'])],
        t3, X3, where='venlfile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('venlfile: tarjetas hasta %.0f' % tq)
    return it


for _f in (venltime, venlguides, venlfile):
    _f.nofix = True
PLACE = [
    ('14', 'rspfile', venltime),
    ('14', 'venltime', venlguides),
    ('14', 'venlguides', venlfile),
]
