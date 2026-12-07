"""Atlas v4.0 · lote 60 · monografía del aripiprazol, patrón de pages81.

ARIPIPRAZOL I (aritime): dos carriles, 2003–2026: la manía aguda y la prevención con la depresión bipolar.
ARIPIPRAZOL II (ariguides): autorizaciones y guías; lectura de Goodwin y Jamison (L13) y Fountoulakis (L14), con página.
ARIPIPRAZOL III (arifile): ficha FDA/AEMPS, recaídas en los cuatro ensayos de retirada, Abilify a uno y otro lado del
Atlántico y tres discrepancias.

Fuentes en refs83 (P804–P818, N70) y claves ya existentes (P250, P646, P727, P85, N58, D09). Claves: E = ensayo, revisión u
opinión de experto fechada; F = ficha o documento regulatorio; G = guía; L = manual; I = lectura del atlas. No prescriptivo.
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


# ------------------------------------------------------------------ escala 2000–2026
Y0, GRID = 1999.5, tuple(range(2000, 2027))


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
        it.append(text(66, top + 16, '2000–2026', 'Roboto-Regular', 8.8, GRAY))
    _ranged(draw)


def lane(*a, **k):
    return _ranged(P57.lane, *a, **k)


# ------------------------------------------------------------------ carriles
MANIA = [
    (2003.7, 'Keck, 262 ingresados, 3 semanas: YMRS −8,2 frente a −3,4; respuesta del 40 frente al 19 %; completa el 42 frente '
             'al 21 %.', 'P804'),
    (2005.7, 'Frente a haloperidol, 347, 12 semanas: en respuesta y con el tratamiento, 49,7 frente a 28,4 %; extrapiramidalismo '
             '24,0 frente a 62,7 %.', 'P806'),
    (2006.0, 'Sachs, 272 ingresados, 3 semanas: respuesta del 53 frente al 32 %; el 85 % mantuvo 30 mg.', 'P805'),
    (2008.3, 'Añadido a litio o valproato en respuesta parcial, 384: YMRS −13,3 frente a −10,7; acatisia 18,6 frente a 5,4 %.',
     'P809'),
    (2009.0, 'Young, frente a placebo y haloperidol, 485: YMRS −12,0 y −12,8 frente a −9,7 a 3 semanas.', 'P810'),
    (2009.1, 'Keck, frente a placebo y litio, 480: −12,6 y −12,0 frente a −9,0; a 12 semanas, aripiprazol y litio se igualan.',
     'P811'),
    (2009.8, 'Pediatría, 10 a 17 años, 296, 4 semanas: respuesta del 44,8 % (10 mg) y 63,6 % (30 mg) frente al 26,1 %.', 'P812'),
    (2010.85, 'CN138-007, dosis fijas de 15 y 30 mg, 401: −10,0 y −10,8 frente a −10,1 con placebo. Negativo.', 'P813'),
    (2013.5, 'Cochrane, 10 ECA y 3340 participantes: −3,66 puntos de YMRS a 3 semanas, sin diferencia a 6; igual a litio y '
             'haloperidol.', 'P727'),
    (2016.1, 'Meduri, 16 ECA y 6 estudios observacionales: superior al placebo, comparable a otros fármacos y con menos '
             'hiperprolactinemia.', 'P817'),
]
PREV = [
    (2006.3, 'Retirada aleatorizada, 161 estabilizados con aripiprazol, 26 semanas: recaen 25 frente a 43 %; previene la manía, '
             'no la depresión (p = 0,68).', 'P807'),
    (2007.8, 'Extensión a 100 semanas: HR 0,53; completan 7 con aripiprazol y 5 con placebo; HR de recaída depresiva 0,81, sin '
             'significación.', 'P808'),
    (2008.1, 'Depresión TB I, dos ensayos de 8 semanas: no separan del placebo en el objetivo principal.', 'P250'),
    (2011.2, 'Añadido a litio o valproato, 52 semanas: recaen 17 frente a 29 % (HR 0,54).', 'P646'),
    (2011.4, 'Tsai: un único ensayo sostiene el mantenimiento; de 80 artículos que lo citan, solo 4 (5 %) mencionan sus '
             'limitaciones.', 'P814'),
    (2012.1, 'Añadido a lamotrigina, 351, 52 semanas: recaída maníaca o mixta del 11 frente al 23 %; HR 0,55 (p = 0,058).',
     'P815'),
    (2014.1, 'EMA: manía de 13 a 17 años, 10 mg durante 12 semanas; la eficacia a 30 semanas no quedó probada.', 'P816'),
    (2017.2, 'Inyectable mensual de 400 mg, 266, 52 semanas: recurrencia 26,5 frente a 51,1 % (HR 0,45), sobre todo maníaca.',
     'P818'),
    (2021.4, 'Red de depresión bipolar aguda: el aripiprazol no se distingue del placebo.', 'P85'),
]


def aritime(n, part):
    it = new_page('Aripiprazol: la evidencia, de 2003 a 2026', 'PARTE %s  ·  MONOGRAFÍA · ARIPIPRAZOL I' % part,
                  tag_ok(f'E · P804–P818, P250, P646, P727, P85 | I · dos carriles | relación con pp. {pg_new("ariguides")} y {pg_new("arifile")}'), n)
    subtitle(it, 'Casi todos los ensayos los financiaron Bristol-Myers Squibb u Otsuka. La manía aguda tiene siete ensayos '
                 'positivos y uno negativo; la prevención protege de la manía, no de la depresión.')
    axis(it, 140)
    a = sorted(MANIA, key=lambda e: e[0])
    acol = [222] * 3 + [440] * 3 + [660] * 2 + [880] * 2
    a = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(acol, a)]
    lane(it, 158, 420, 'Manía aguda', 'Ensayos en adultos y en pediatría, revisiones y metaanálisis, por año.', TEAL, a,
         width=210, size=10.2, lead=12.8)
    b = sorted(PREV, key=lambda e: e[0])
    bcol = [222] * 3 + [440] * 3 + [660] * 2 + [880]
    b = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(bcol, b)]
    lane(it, 426, 652, 'Prevención y depresión', 'Retirada aleatorizada, combinaciones, depósito y depresión bipolar.',
         PURPLE, b, width=210, size=9.8, lead=12.0)
    tq = card_row(it, [
        dict(title='2003–2010: la manía', pill='E · F', body=[
            'Dos ensayos de 3 semanas (P804, P805) bastaron para la indicación en 2004 (N70); después llegaron comparaciones '
            'con haloperidol y litio (P806, P810, P811), la combinación (P809) y la pediatría (P812).']),
        dict(title='2006–2012: la prevención', pill='E · I', body=[
            'El mantenimiento descansa en un ensayo de retirada y su extensión (P807, P808), criticado por Tsai (P814). La '
            'combinación con lamotrigina no alcanzó la significación (P815).']),
        dict(title='2008–2021: la depresión', pill='E · I', body=[
            'Los dos ensayos de depresión bipolar fueron negativos (P250) y la red de 2021 lo confirma (P85). Ningún ensayo de '
            'mantenimiento redujo las recaídas depresivas (P807, P808, P818).'])],
        664, X3, where='aritime', bsize=9.8, lead=13.0)
    if tq > 790:
        L.WARN.append('aritime: tarjetas hasta %.0f' % tq)
    return it


REG = [
    (2002.9, 'FDA, 2002: Abilify, aprobado en la esquizofrenia del adulto.', 'N70'),
    (2004.3, 'FDA, 23-abr-2004: carta de «aprobable» para la manía aguda, con dos ensayos de 3 semanas; la indicación llega '
             'ese mismo año.', 'N70 · P804 · P805'),
    (2005.1, 'FDA, 2005: mantenimiento del TB I, sobre un único ensayo de retirada de 26 semanas.', 'P814 · P807'),
    (2008.4, 'FDA, mayo de 2008: añadido a litio o valproato y de 10 a 17 años en la manía.', 'N70 · P809 · P812'),
    (2013.1, 'EMA: manía moderada a grave de 13 a 17 años, 10 mg y hasta 12 semanas.', 'P816'),
    (2014.5, 'NICE CG185: fuera de la lista inicial de la manía; en la prevención, opción si el litio no sirve, no se tolera o '
             'no conviene (1.7.8).', 'D09'),
    (2016.35, 'FDA, 3-may-2016: cambio de seguridad del etiquetado por impulsos patológicos (juego, compras, atracones, '
              'sexualidad).', 'N70'),
    (2017.55, 'FDA, 27-jul-2017: Abilify Maintena, 400 mg mensuales, en el mantenimiento del TB I.', 'N70 · P818'),
    (2023.3, 'CANMAT/ISBD 2023: primera línea en la manía y en el mantenimiento, oral o mensual, también añadido; no se '
             'recomienda en la depresión TB I.', 'D09'),
    (2023.5, 'VA/DoD 2023: opción débil en la manía (rec. 7); añadido para prevenir la manía (rec. 22).', 'D09'),
    (2025.6, 'IPS 2025: primera línea en la manía; no lo es en la depresión; previene sobre todo la manía.', 'D09'),
    (2026.3, 'AEMPS: manía moderada a grave del TB I y prevención de nuevos episodios maníacos en adultos que respondieron; '
             'Maintena, solo esquizofrenia.', 'D09'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: dos ensayos de 3 semanas (40 frente a 19 % de respuesta) bastaron para aprobarlo en la manía '
             'aguda.', 'L13 · p. 741'),
    (2007.2, 'En el ensayo de retirada, solo el 37 % de los que empezaron toleró el fármaco y respondió.', 'L13 · p. 709'),
    (2007.4, 'Seis meses es poco para hablar de profilaxis; tras 6 semanas de estabilidad, la retirada confunde menos y la '
             'diferencia creció con el tiempo.', 'L13 · p. 838'),
    (2007.6, 'Tabla 20-12: «sin datos» en la prevención de la depresión y en la profilaxis verdadera; «+» en la continuación.',
     'L13 · p. 838'),
    (2015.0, 'Fountoulakis: eficaz a 15–30 mg; el ensayo de dosis fijas fue negativo y el CN138-077 sigue sin publicar; no '
             'induce viraje.', 'L14 · pp. 494–495'),
    (2015.2, 'Los dos ensayos de depresión fueron negativos; lo atribuye a que el placebo alcanza al fármaco tras la semana 6.',
     'L14 · p. 538'),
    (2015.4, 'Los dos «ensayos» de mantenimiento son uno y su extensión; solo 7 y 5 pacientes completaron las 100 semanas.',
     'L14 · p. 562'),
    (2011.4, 'Tsai 2011: de 80 citas del ensayo de retirada, 24 (30 %) mencionan los efectos adversos y 4 (5 %) las '
             'limitaciones.', 'P814'),
]


def ariguides(n, part):
    it = new_page('Aripiprazol: autorizaciones, guías y manuales (2002–2026)', 'PARTE %s  ·  MONOGRAFÍA · ARIPIPRAZOL II' % part,
                  tag_ok(f'F · N58, N70 | G · D09 | E · P804–P818 | H · L13, L14, lectura de manual | I · cada carril por separado | relación con pp. {pg_new("aritime")} y {pg_new("arifile")}'), n)
    subtitle(it, 'EE. UU. lo autorizó en la manía (2004) y en el mantenimiento (2005); España lo limita a la manía y a la '
                 'prevención de la manía. Los manuales leen el mismo expediente con más reservas.')
    axis(it, 140)
    cols = [230] * 3 + [460] * 3 + [700] * 3 + [930] * 3
    reg = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(cols, sorted(REG, key=lambda e: e[0]))]
    lane(it, 158, 384, 'Autorizaciones y guías', 'FDA, EMA, AEMPS, NICE, CANMAT, VA/DoD e IPS.', TEAL, reg,
         width=210, size=9.8, lead=12.0)
    scol = [230] * 2 + [460] * 2 + [700] * 2 + [930] * 2
    dis = [(e[0], e[1], e[2], c - X(e[0])) for c, e in zip(scol, sorted(DISC, key=lambda e: e[0]))]
    lane(it, 390, 566, 'Lectura de los manuales', 'Goodwin y Jamison 2007 (L13), Fountoulakis 2015 (L14) y la revisión de '
         'Tsai 2011.', OCHRE, dis, width=210, size=9.8, lead=12.0)
    t2 = 578.0
    panel(it, 50, t2, 1141, 790, 'Cada guía, por fase (G; D09 salvo indicación)', accent=TEAL)
    rows = [
        ['CANMAT/ISBD 2023', 'Primera línea, solo o añadido.', 'No recomendado en monoterapia en la depresión TB I.',
         'Primera línea, oral o mensual, también añadido.'],
        ['VA/DoD 2023', 'Opción con recomendación débil (rec. 7).', '—', 'Añadido, para prevenir la manía (rec. 22).'],
        ['NICE CG185 (2014)', 'No figura en la lista inicial.', '—',
         'Opción si el litio es ineficaz, mal tolerado o inadecuado (1.7.8).'],
        ['IPS 2025', 'Primera línea.', 'No es primera línea.', 'Previene sobre todo la manía.'],
        ['AEMPS (ficha)', 'Manía moderada a grave del TB I; la EMA lo admite de 13 a 17 años hasta 12 semanas (P816).', '—',
         'Prevención de nuevos episodios maníacos en adultos que respondieron.'],
    ]
    _tab(it, 68, t2 + 48, [150, 330, 260, 315], ['Guía', 'Manía aguda', 'Depresión aguda TB I', 'Mantenimiento'], rows,
         size=9.2, lead=11.3, pad=3.4, where='ariguides-fase', ymax=760)
    para(it, 68, 772, '—: la fuente consultada no da una posición para esa fase.', 900, size=8.8, lead=11, color=GRAY)
    return it


# ------------------------------------------------------------------ lámina III
def arifile(n, part):
    it = new_page('Aripiprazol: la ficha, la prevención y tres discrepancias', 'PARTE %s  ·  MONOGRAFÍA · ARIPIPRAZOL III' % part,
                  tag_ok('F · N58, N70, D09 | E · P804–P818, P646, P727 | I · todos los ensayos de prevención retiran el fármaco a pacientes que ya habían respondido'), n)
    subtitle(it, 'Los cuatro ensayos de prevención usan retirada aleatorizada en pacientes estabilizados con el fármaco: '
                 'prueban que retirarlo hace recaer en la manía, no que prevenga el trastorno.')
    t0, t1 = 128.0, 424.0
    panel(it, 50, t0, 560, t1, 'Ficha · FDA (N58) y AEMPS (D09)', accent=NAVY)
    rows = [
        ('Indicación', 'FDA: manía o episodio mixto del TB I, solo o añadido, y mantenimiento (N58). AEMPS: manía moderada a '
                       'grave y prevención de nuevos episodios maníacos en adultos que respondieron (D09).'),
        ('Dosis', 'Inicio con 15 mg/d y máximo de 30 mg (D09).'),
        ('Semivida', '75 h; 146 h en metabolizadores lentos del CYP2D6 (D09).'),
        ('Impulsos', 'FDA, 2016: juego, compras, atracones y sexualidad patológicos (N70); la ficha española pide preguntar '
                     'por ellos (D09).'),
        ('Acatisia', '18,6 frente a 5,4 % añadido a litio o valproato (P809); anticolinérgicos frente a placebo, RR 3,28 '
                     '(P727).'),
        ('Peso', 'Sin diferencia a 3–6 semanas (P804, P809); aumento ≥ 7 % en el 13 frente al 0 % a 26 semanas (P807) y en el '
                 '11,9 frente al 3,5 % con lamotrigina (P815).'),
    ]
    _tab(it, 68, t0 + 52, [86, 388], ['Apartado', 'Contenido'], [list(r) for r in rows], size=9.6, lead=12.2, pad=4.2,
         where='arifile-ficha', ymax=t1 - 8)
    # ---- recaídas
    panel(it, 571, t0, 1141, t1, 'Recaída o recurrencia en la fase doble ciego (%)', accent=TEAL)
    xa0, xa1 = 800, 1080

    def H(v):
        return xa0 + (xa1 - xa0) * v / 60.0
    pairs = [
        ('Keck 2006 · oral, 26 sem.', 25.0, 43.0, 'P807'),
        ('Marcus 2011 · añadido, 52 sem.', 17.0, 29.0, 'P646'),
        ('Carlson 2012 · + lamotrigina, 52 sem.*', 11.0, 23.0, 'P815 · n. s.'),
        ('Calabrese 2017 · mensual, 52 sem.', 26.5, 51.1, 'P818'),
    ]
    y = t0 + 48
    for lab, va, vp, src in pairs:
        it.append(text(589, y + 9, lab, 'Roboto-Regular', 8.8, INK))
        it.append(text(589, y + 21, src, 'Roboto-Regular', 8.2, GRAY))
        for v, col, nm, dy in ((va, TEAL, 'aripiprazol', 0), (vp, GRAY, 'placebo', 13)):
            it.append(rect_top(xa0, y + dy, H(v), y + dy + 10, 2, fill=col))
            s = ('%.1f' % v).replace('.0', '').replace('.', ',') + ' % · ' + nm
            it.append(text(H(v) + 4, y + dy + 8.5, s, 'Roboto-Regular', 8.2, GRAY))
        y += 40
    base = y + 2
    it.append(line_top(xa0, base, xa1, base, stroke=INK, lw=0.7))
    for v in range(0, 61, 10):
        it.append(line_top(H(v), base - 3, H(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(H(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    para(it, 589, base + 28, 'Turquesa: aripiprazol; gris: placebo. Todos son ensayos de retirada aleatorizada en pacientes '
         'que habían respondido al aripiprazol en la fase abierta. *Carlson: recaída maníaca o mixta estimada a 52 semanas; '
         'HR 0,55 (p = 0,058). En ninguno se redujeron las recaídas depresivas.', 534, size=9.0, lead=11.6, color=INK)
    # ---- a uno y otro lado
    t2 = 436.0
    panel(it, 50, t2, 1141, 628, 'Abilify a uno y otro lado del Atlántico', accent=OCHRE)
    rows2 = [
        ['Autorización', 'Esquizofrenia (2002), manía (2004), mantenimiento (2005) y uso añadido (2008) (N70, P814).',
         'Manía moderada a grave del TB I y prevención de la manía en adultos que respondieron (D09).',
         'Europa ciñe la prevención a la polaridad maníaca, que es lo que mostraron los ensayos.'],
        ['Pediatría', 'De 10 a 17 años en la manía, desde 2008 (N70), con el ensayo de 4 semanas (P812).',
         'De 13 a 17 años, 10 mg y hasta 12 semanas; la eficacia a 30 semanas no quedó probada (P816).',
         'Mismo ensayo, distinta lectura de los abandonos.'],
        ['Depósito', 'Maintena en el mantenimiento del TB I desde el 27-jul-2017 (N70, P818).',
         'Maintena, solo en la esquizofrenia (D09).', 'El inyectable mensual en el TB es uso fuera de ficha en España.'],
        ['Impulsos', 'Cambio de seguridad del 3-may-2016 (N70).', 'La ficha pide preguntar por estas conductas (D09).',
         'Coinciden en el riesgo; conviene preguntarlo activamente.'],
    ]
    _tab(it, 68, t2 + 50, [110, 340, 330, 270], ['Aspecto', 'EE. UU. · N58, N70', 'España · D09 (AEMPS)', 'Lectura (I)'],
         rows2, size=9.5, lead=12.0, pad=4.4, where='arifile-atl', ymax=620)
    t3 = 640.0
    tq = card_row(it, [
        dict(title='Prevenir la manía no es prevenir el TB', pill='E · G · I', body=[
            'Ninguno de los cuatro ensayos redujo las recaídas depresivas (P807, P808, P818). CANMAT/ISBD 2023 lo pone en primera '
            'línea de mantenimiento; la AEMPS y la IPS lo limitan a prevenir la manía (D09).']),
        dict(title='Un ensayo, muchas citas', pill='E · H · I', body=[
            'La indicación de 2005 descansa en un ensayo y su extensión, con 7 y 5 pacientes a las 100 semanas (L14, pág. 562). '
            'Tsai (P814) halló que solo el 5 % de los artículos que lo citan mencionan sus limitaciones.']),
        dict(title='Depresión: ¿negativo o mal diseñado?', pill='E · H · I', body=[
            'Los dos ensayos de 8 semanas fueron negativos (P250). Fountoulakis lo atribuye a que el placebo alcanza al fármaco '
            'tras la semana 6 (L14, pág. 538); la red de 2021 tampoco le ve efecto (P85).'])],
        t3, X3, where='arifile', bsize=9.8, lead=13.2)
    if tq > 790:
        L.WARN.append('arifile: tarjetas hasta %.0f' % tq)
    return it


for _f in (aritime, ariguides, arifile):
    _f.nofix = True
PLACE = [
    ('14', 'lurafile', aritime),
    ('14', 'aritime', ariguides),
    ('14', 'ariguides', arifile),
]
