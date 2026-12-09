"""Atlas v4.0 · lote 18 · los ISRS por separado (tres láminas, patrón de las monografías del cap. 14).

ISRS I (ssritime): carril de la evidencia, escala 1980–2026 de pages59; cada evento empieza por el fármaco.
ISRS II (ssriguides): autorizaciones (FDA, AEMPS) y discurso fechado de manuales, consensos y guías.
ISRS III (ssrifile): las seis fichas frente a frente (tasa de manía de la FDA y frecuencia de la AEMPS), el viraje por brazo en
los ensayos aleatorizados y tres lecturas.

Fuentes en refs63 (P410–P418, N34–N41) y en P255, P256, P257, P360, P211, P212, P216, P38, P39, P91, P300, N13, L13 y L14.
Verificadas el 1-dic-2026 en PubMed, DailyMed y CIMA. Ninguna ficha de ISRS en monoterapia incluye el trastorno bipolar; la
FDA solo autoriza la fluoxetina en él combinada con olanzapina. Las tasas de viraje proceden de diseños, poblaciones y
definiciones distintas y no son comparables entre fármacos. No prescriptivo.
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
    (1989.0, 'Fluoxetina frente a imipramina y placebo, 3–6 semanas: viraje 0, 7 y 3 % (30, 30 y 29 pacientes).', 'L13, pág. 775'),
    (1994.3, 'Fluoxetina, fluvoxamina, paroxetina y sertralina, análisis post hoc de ensayos: en bipolares, viraje 3,7 % con '
             'ISRS, 4,2 % con placebo y 11,2 % con tricíclicos.', 'P416 · P417'),
    (1998.9, 'Fluoxetina en monoterapia, 89 pacientes con TB II: viraje del 3,8 % frente al 0,3 % de los unipolares no '
             'emparejados (p = 0,01).', 'P412'),
    (2001.4, 'Paroxetina o imipramina añadidas al litio, 117 pacientes, 10 semanas: sin diferencia global con el placebo; '
             'viraje 0, 7,7 y 2,3 %.', 'P410 · L13'),
    (2002.5, 'Paroxetina frente a venlafaxina añadidas, 60 pacientes, 6 semanas: respuesta 43 y 48 %; viraje 3 y 13 %.', 'P411'),
    (2003.8, 'Fluoxetina con olanzapina en el TB I, 8 semanas: MADRS −18,5 frente a −15,0 (olanzapina) y −11,9 (placebo); '
             'manía 6,4, 5,7 y 6,7 %.', 'P255'),
    (2006.1, 'Sertralina frente a bupropión y venlafaxina añadidos, 174 pacientes, 10 semanas: respuesta 49–53 %; viraje '
             '9, 10 y 29 %.', 'P211 · L14'),
    (2006.4, 'Escitalopram en el TB II, cruzado frente a placebo, 10 pacientes, 9 meses: menos días deprimidos.', 'P415'),
    (2006.8, 'Citalopram frente a lamotrigina añadidos, 20 pacientes, 12 semanas: MADRS −14,2 y −13,3; un viraje por brazo.',
     'P414'),
    (2007.3, 'Paroxetina o bupropión añadidos (STEP-BD), 366 pacientes: recuperación duradera 23,5 frente a 27,3 % con '
             'placebo; viraje 10,1 y 10,7 %.', 'P256'),
    (2010.1, 'Paroxetina 20 mg en monoterapia (EMBOLDEN II), 8 semanas: MADRS −13,76 frente a −12,60 (p = 0,313).', 'P360'),
    (2010.5, 'Fluoxetina frente a litio y placebo en el mantenimiento del TB II, 81 pacientes: recaída a los 250, 156 y 187 '
             'días; sin más hipomanía.', 'P413'),
    (2014.8, 'Registros suecos, 3.240 pacientes: manía con antidepresivo en monoterapia, HR 2,83; con eutimizante, 0,79.', 'P38'),
    (2016.9, 'Metaanálisis, seis ensayos añadidos, 1.383 pacientes: DME 0,165; viraje agudo RR 0,93; a 52 semanas, 1,77.', 'P418'),
]
REG = [
    (1987.4, 'AEMPS: Dumirox (fluvoxamina), autorizado en junio.', 'N41'),
    (1988.0, 'FDA: fluoxetina (1987). AEMPS: Prozac, 1988.', 'N34 · N41'),
    (1991.6, 'FDA: sertralina (1991) y paroxetina (1992). AEMPS: Seroxat, 1992; Besitran, 1993.', 'N35 · N36 · N41'),
    (1994.5, 'FDA: fluvoxamina.', 'N39'),
    (1998.3, 'FDA: citalopram.', 'N37'),
    (2002.6, 'FDA: escitalopram (2002). AEMPS: Cipralex, 2003.', 'N38 · N41'),
    (2004.0, 'FDA: olanzapina con fluoxetina, depresión del TB I (2003). En CIMA no consta ninguna combinación.', 'N40 · N41'),
    (2026.2, 'FDA, fichas vigentes: cribar el TB antes de empezar cualquier ISRS. Ninguna ficha española usa la palabra '
             '«bipolar».', 'N34–N39 · N41'),
]
DISC = [
    (2004.7, 'Gijsman y colaboradores: en 12 ensayos, viraje del 3,8 % con antidepresivos y del 4,7 % con placebo; 10 % con '
             'tricíclicos frente a 3,2 % con el resto.', 'P212'),
    (2007.0, 'Goodwin y Jamison: ISRS y bupropión han sustituido a los fármacos antiguos y viran menos que los tricíclicos, '
             'salvo la venlafaxina.', 'L13, pág. 756'),
    (2010.6, 'Tondo y colaboradores: 109 ensayos y 114.521 adultos; más manía con tricíclicos que con ISRS.', 'P39'),
    (2011.1, 'Sidor y MacQueen: 15 ensayos y 2.373 pacientes; los antidepresivos no superan al placebo ni elevan el viraje.',
     'P257'),
    (2013.8, 'ISBD: 12 recomendaciones; ISRS y bupropión, menos viraje que tricíclicos e IRSN; evitar la monoterapia en el '
             'TB I.', 'P417'),
    (2014.7, 'NICE: ofrecer fluoxetina con olanzapina, o quetiapina, en la depresión bipolar.', 'N13'),
    (2015.4, 'Fountoulakis: datos negativos para la paroxetina y no concluyentes para fluoxetina y escitalopram en '
             'monoterapia.', 'L14, pág. 540'),
    (2018.2, 'CANMAT/ISBD: ISRS añadidos y olanzapina-fluoxetina, segunda línea en la depresión del TB I.', 'P91'),
]


def ssritime(n, part):
    it = new_page('ISRS: la evidencia en el trastorno bipolar, fármaco por fármaco', 'PARTE %s  ·  MONOGRAFÍA · ISRS I' % part,
                  tag_ok(f'E · P410–P418 y claves previas, con año de publicación | I · un solo carril; cada evento nombra el fármaco | relación con pp. {pg_new("ssriguides")}, {pg_new("ssrifile")} y {pg_new("brextime")}'), n)
    subtitle(it, 'Paroxetina, fluoxetina y sertralina reúnen casi todos los ensayos; citalopram y escitalopram, pilotos de 10 a '
                 '20 pacientes; la fluvoxamina, ninguno específico.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos, análisis y metaanálisis por año. Viraje: porcentaje de cada brazo, tal como lo da '
         'la fuente.', RED, EVID, width=190, size=8.9, lead=10.8)
    return it


def ssriguides(n, part):
    it = new_page('ISRS: autorizaciones y discurso (1987–2026)', 'PARTE %s  ·  MONOGRAFÍA · ISRS II' % part,
                  tag_ok(f'F · N34–N41 | E · L13, L14, P212, P39, P257 | G · P417, N13, P91 | I · cada carril por separado | relación con pp. {pg_new("ssritime")} y {pg_new("guidehist")}'), n)
    subtitle(it, 'Ningún ISRS está autorizado en el trastorno bipolar en monoterapia. Manuales y consensos convergen en un '
                 'viraje bajo y en una eficacia dudosa.')
    axis(it, 140)
    lane(it, 158, 430, 'Autorizaciones', 'FDA y AEMPS; año de la primera aprobación.', TEAL, REG, width=196, size=8.9,
         lead=10.8)
    lane(it, 436, 790, 'Discurso', 'Manuales, revisiones y guías, fechados.', OCHRE, DISC, width=196, size=8.9, lead=10.8)
    return it


# viraje por brazo: (etiqueta, porcentaje, tipo) · tipo: 's' ISRS, 'c' comparador activo, 'p' placebo
SW = [
    ('Nemeroff 2001 · paroxetina', 0.0, 's'), ('· imipramina', 7.7, 'c'), ('· placebo', 2.3, 'p'),
    ('Vieta 2002 · paroxetina', 3.0, 's'), ('· venlafaxina', 13.0, 'c'),
    ('Tohen 2003 · olanzapina + fluoxetina', 6.4, 's'), ('· olanzapina', 5.7, 'c'), ('· placebo', 6.7, 'p'),
    ('Post 2006 · sertralina', 9.0, 's'), ('· bupropión', 10.0, 'c'), ('· venlafaxina', 29.0, 'c'),
    ('Sachs 2007 · paroxetina o bupropión', 10.1, 's'), ('· placebo', 10.7, 'p'),
]
COL = {'s': TEAL, 'c': RED, 'p': GRAY}


def ssrifile(n, part):
    it = new_page('ISRS: las seis fichas, el viraje por brazo y tres lecturas', 'PARTE %s  ·  MONOGRAFÍA · ISRS III' % part,
                  tag_ok('F · N34–N41 | E · P410, P411, P255, P211, P256 | I · tasas de diseños distintos: no se comparan entre fármacos'), n)
    subtitle(it, 'Las seis fichas de la FDA piden cribar el trastorno bipolar y dan cifras de manía de ensayos en la depresión '
                 'unipolar; las españolas solo piden precaución.')
    t0, t1 = 128.0, 352.0
    panel(it, 50, t0, 1141, t1, 'Las seis fichas frente a frente', accent=NAVY)
    rows = [
        ['Fluoxetina', 'Depresión mayor: 0,1 % con fluoxetina y con placebo; TOC 0,8 %; 0,7 % de 10.782 en todos los ensayos.',
         'Raras (hipomanía y manía).', 'Única con indicación en el TB, y solo con olanzapina (N40).'],
        ['Paroxetina', 'Depresión unipolar: alrededor del 1 %, frente a 1,1 % con control activo y 0,3 % con placebo.',
         'Raras («reacciones maníacas»).', 'Ensayos negativos en monoterapia y añadida (P360, P256).'],
        ['Sertralina', '0,4 % en los ensayos controlados, que excluían en general el TB.',
         'Frecuente en niños (manía); en adultos, «ánimo eufórico» poco frecuente.', 'Viraje 9 % añadida, igual que el bupropión (P211).'],
        ['Citalopram', '0,1 % en pacientes no diagnosticados; el TB estaba excluido.', 'Poco frecuente.',
         'Habla de «enfermedad maníaco-depresiva».'],
        ['Escitalopram', '1 de 715 (0,1 %) frente a 0 de 592 con placebo, más un caso aislado.', 'Frecuencia no conocida.',
         'Solo un cruzado de 10 pacientes en el TB II (P415).'],
        ['Fluvoxamina', 'Alrededor del 1 % en adultos; 2 de 57 (4 %) en un ensayo de TOC pediátrico, 0 con placebo.', 'Raras.',
         'La tasa pediátrica más alta de las seis fichas.'],
    ]
    _tab(it, 68, t0 + 50, [104, 420, 250, 282], ['ISRS', 'FDA · manía o hipomanía en ensayos (N34–N39)',
                                                  'AEMPS · frecuencia en 4.8 (N41)', 'Lectura (I)'],
         rows, size=8.9, lead=11.0, pad=3.4, where='ssrifile-fichas', ymax=t1 - 8)
    t2, t3 = 364.0, 790.0
    panel(it, 50, t2, 700, t3, 'Viraje a manía o hipomanía por brazo en ensayos aleatorizados (%)', accent=TEAL)
    xl, xb0, xb1 = 66, 300, 640
    hi = 30.0

    def X(v):
        return xb0 + (xb1 - xb0) * v / hi
    top = t2 + 60
    pitch = 21.0
    for k, (lab, v, kind) in enumerate(SW):
        yb = top + k * pitch
        it.append(text(xl, yb + 4, lab, 'Roboto-Medium' if not lab.startswith('·') else 'Roboto-Regular', 8.9, INK))
        it.append(line_top(xb0, yb, xb1, yb, stroke=(0.9, 0.89, 0.86), lw=0.6))
        if v > 0:
            it.append(rect_top(xb0, yb - 5, X(v), yb + 5, 1.5, fill=COL[kind]))
        s = ('%g' % v).replace('.', ',')
        it.append(text(max(X(v), xb0) + 5, yb + 3.5, s, 'Roboto-Regular', 8.6, GRAY))
    base = top + len(SW) * pitch - 6
    it.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 10, 20, 30):
        it.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        it.append(text(X(v) - sw(s, 'Roboto-Regular', 8.4) / 2, base + 14, s, 'Roboto-Regular', 8.4, GRAY))
    lx = 66
    ly = base + 36
    for lab, kind in (('ISRS (o combinación con ISRS)', 's'), ('comparador activo', 'c'), ('placebo', 'p')):
        it.append(rect_top(lx, ly - 8, lx + 10, ly + 1, 1.5, fill=COL[kind]))
        it.append(text(lx + 15, ly, lab, 'Roboto-Regular', 8.6, INK))
        lx += 30 + sw(lab, 'Roboto-Regular', 8.6)
    yy = para(it, 66, ly + 20, 'Fuentes: P410, P411, P255, P211 (cifras de L14, pág. 549), P256. Cada ensayo define el viraje a su '
              'manera y usa poblaciones distintas; solo se comparan los brazos dentro de cada ensayo.', 620, size=8.7, lead=11.2,
              color=GRAY)
    if yy > t3 - 6:
        L.WARN.append('ssrifile: gráfico hasta %.0f' % yy)
    panel(it, 711, t2, 1141, t3, 'Tres lecturas', accent=OCHRE)
    y = t2 + 56
    for head, body in (
        ('El viraje distingue clases, no ISRS', 'Dentro de cada ensayo, el ISRS no vira más que el placebo; sí lo hacen los '
         'tricíclicos y la venlafaxina (P212, P417). No hay ensayo que compare dos ISRS entre sí en el trastorno bipolar.'),
        ('Las cifras de las fichas son unipolares', 'Los porcentajes de la FDA proceden de ensayos en la depresión mayor y otros '
         'trastornos, con el trastorno bipolar excluido; no estiman el riesgo de un paciente bipolar (N34–N39).'),
        ('Discrepancias de fuente', 'El informe ISBD presenta las cifras de 9, 10 y 29 % como de un ensayo de 12 meses; L14 y el '
         'artículo las sitúan en la fase aguda de 10 semanas (P417; P211). La ISBD cuenta 197 pacientes con placebo en STEP-BD; '
         'el artículo, 187 (P256). Goodwin y Jamison llaman abierto al ensayo de Vieta, que fue simple ciego (L13, pág. 775; '
         'P411). En L14, la tabla 16.4 da a la fluoxetina en monoterapia la nota A y el texto la llama no concluyente (pp. 473 '
         'y 540).'),
    ):
        y = para(it, 729, y, head, 396, size=10.2, lead=13.0, color=NAVY, font='Roboto-Bold')
        y = para(it, 729, y + 2, body, 396, size=9.0, lead=11.6, color=INK) + 12
    if y > t3 - 4:
        L.WARN.append('ssrifile: lecturas hasta %.0f' % y)
    return it


NEW63 = [ssritime, ssriguides, ssrifile]
PLACE = [
    ('14', 'brexfile', ssritime),
    ('14', 'ssritime', ssriguides),
    ('14', 'ssriguides', ssrifile),
]
