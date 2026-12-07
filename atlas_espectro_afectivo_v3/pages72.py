"""Atlas v4.0 · lote 26 · monografía del tamoxifeno y del endoxifeno (tres láminas, patrón de las monografías del cap. 14).

TAMOXIFENO I (tamtime): carril de la evidencia, escala 1980–2026 de pages59; incluye el endoxifeno.
TAMOXIFENO II (tamguides): fichas fechadas (AEMPS, FDA, aprobación india del endoxifeno) y discurso fechado.
TAMOXIFENO III (tamfile): las dos fichas frente a frente, respuesta por brazo en tres ensayos y tres lecturas.

Fuentes en refs72 (P588–P606, N48–N49) y en P91, L13 y L14. Verificadas el 2-dic-2026 en PubMed, PMC (tabla 13 de P91), DailyMed y
CIMA. Ninguna agencia europea ni estadounidense autoriza el tamoxifeno en el trastorno bipolar. No prescriptivo.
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
    (2000.0, 'NIMH, estudio preliminar con un inhibidor de la PKC; según Zarate, los síntomas maníacos bajan en 3–7 días.',
     'P588 · P589'),
    (2007.7, 'Doble ciego, 16 pacientes, 20–140 mg/día, 3 semanas: YMRS −18,3 frente a +4,7 (d = 1,08); respuesta 63 '
             'frente a 13 % (p = 0,12).', 'P589 · L14, pág. 501'),
    (2008.2, 'Doble ciego, 66 pacientes, 3 semanas, lorazepam hasta 5 mg: la YMRS baja 5,84 puntos por semana y sube 1,50 '
             'con placebo (p < 0,001).', 'P590'),
    (2011.0, 'Añadido al litio, 80 mg, 40 hospitalizados, 6 semanas: mejor YMRS (p = 0,02) y PANSS; más cansancio.',
     'P593'),
    (2014.3, 'Mujeres con manía, 51, 28 días: la medroxiprogesterona añadida supera al placebo y al tamoxifeno.', 'P594'),
    (2016.0, 'Metaanálisis, 5 ECA: añadido, DME 0,669; respuesta, OR 15,36 (2,99–78,73).', 'P595'),
    (2016.2, 'Niños y adolescentes, 44, litio con 20–40 mg: mejoran la YMRS y la CDI.', 'P596'),
    (2016.4, 'Espectroscopia, 48 pacientes: YMRS de 38,6 a 20,0 frente a 37,0 a 43,1; creatina total +5,5 frente a −5,3 % '
             '(p = 0,027).', 'P597'),
    (2016.6, 'Endoxifeno, 84 pacientes, 4 u 8 mg frente a divalproato (2:1), 21 días: respuesta 44,4 y 64,3 %.', 'P598'),
    (2019.1, 'Metaanálisis, 5 ECA de 3–6 semanas: DME −2,14 (−3,39 a −0,89); RR de respuesta 4,35; sin ensayos en '
             'depresión ni en prevención.', 'P599'),
    (2020.6, 'Caso: manía aguda atribuida al tamoxifeno.', 'P606'),
    (2021.0, 'Caso: hipomanía tras suspender el tamoxifeno.', 'P605'),
    (2021.3, 'Endoxifeno 8 mg (116) frente a divalproato 1.000 mg, fase III: YMRS de 33,1 a 17,8 el día 21.', 'P600'),
    (2021.5, 'Revisión: antimaníaco en 7 de 8 estudios; más depresión en 4 de 9 cohortes oncológicas.', 'P601'),
]
REG = [
    (2001.2, 'AEMPS: autoriza Tamoxifeno Cinfa 20 mg (03/2001), solo en el cáncer de mama.', 'N49'),
    (2022.9, 'Antes de 2023, India autoriza el endoxifeno en la manía aguda.', 'P603'),
    (2026.3, 'AEMPS (texto de 04/2026): evitar inhibidores potentes del CYP2D6.', 'N49'),
    (2026.85, 'FDA, genérico (11/2026): mama, CDIS y reducción del riesgo; recuadro por útero, ictus y embolia.', 'N48'),
]
DISC = [
    (2007.0, 'Goodwin y Jamison: piloto «significativamente positivo»; hay estudios mayores en marcha.', 'L13, pp. 531, 554–555'),
    (2009.0, 'Kruszewski y Paczynski: el lorazepam concomitante en los ensayos del tamoxifeno.', 'P591'),
    (2009.3, 'WFSBP: «tercera elección» en la manía.', 'L14, pág. 648'),
    (2009.7, 'Shen y colaboradores: carta sobre la tercera línea de CANMAT.', 'P592'),
    (2013.0, 'CANMAT 2013: tercera línea, solo o añadido.', 'L14, pág. 646'),
    (2015.4, 'Fountoulakis: «probablemente» eficaz; apoya combinarlo con litio o valproato.', 'L14, pp. 502, 521'),
    (2018.2, 'CANMAT/ISBD: tercera línea, nivel 2; rebajado por el cáncer uterino y la poca '
             'experiencia.', 'P91, tabla 13'),
    (2021.7, 'Bartoli y colaboradores: certeza muy baja en la manía.', 'P602'),
    (2023.0, 'Gupta y Singh: ¿decisión prematura o pragmática?', 'P603'),
    (2024.3, 'Joseph y colaboradores: comparador quizá subterapéutico; suben los lípidos.', 'P604'),
]


def tamtime(n, part):
    it = new_page('Tamoxifeno: la evidencia, del NIMH al endoxifeno', 'PARTE %s  ·  MONOGRAFÍA · TAMOXIFENO I' % part,
                  tag_ok(f'E · P588–P606, con año de publicación | I · un solo carril | relación con pp. {pg_new("tamguides")} y {pg_new("tamfile")}'), n)
    subtitle(it, 'Inhibidor de la PKC: cinco ensayos pequeños frente a placebo entre 2007 y 2016; después, su metabolito, el '
                 'endoxifeno, frente a divalproato.')
    axis(it, 140)
    lane(it, 158, 790, 'Evidencia', 'Ensayos, revisiones y casos por año; cifras tal como las da cada fuente.', RED, EVID,
         width=196, size=9.0, lead=11.0)
    return it


def tamguides(n, part):
    it = new_page('Tamoxifeno: fichas y discurso (2000–2026)', 'PARTE %s  ·  MONOGRAFÍA · TAMOXIFENO II' % part,
                  tag_ok(f'F · N48–N49 | E · P591–P604, L13, L14 | G · P91 | I · cada carril por separado | relación con pp. {pg_new("tamtime")} y {pg_new("tamfile")}'), n)
    subtitle(it, 'Antiestrógeno oncológico, nunca autorizado en el TB en Europa ni en EE. UU.; las guías lo dejan en tercera '
                 'línea.')
    axis(it, 140)
    lane(it, 158, 420, 'Fichas', 'AEMPS, FDA y aprobación india, por fecha.', TEAL, REG, width=196, size=9.0, lead=11.0)
    lane(it, 426, 790, 'Discurso', 'Autores, manuales, guías y revisiones, fechados.', OCHRE, DISC, width=196, size=9.0,
         lead=11.0)
    return it


RESP = [  # (estudio, [(brazo, %, color)])
    ('Zarate 2007 (16)', [('tamoxifeno', 63, RED), ('placebo', 13, GRAY)]),
    ('Yildiz 2008 (66)', [('tamoxifeno', 48, RED), ('placebo', 5, GRAY)]),
    ('Ahmad 2016 (84)', [('endoxifeno 4 mg', 44.4, OCHRE), ('endoxifeno 8 mg', 64.3, TEAL)]),
]


def tamfile(n, part):
    it = new_page('Tamoxifeno: dos fichas, la respuesta y tres lecturas', 'PARTE %s  ·  MONOGRAFÍA · TAMOXIFENO III' % part,
                  tag_ok(f'F · N48–N49 | E · P589–P604 | I · la respuesta de cada ensayo no se compara con la de los demás | relación con pp. {pg_new("ssrifile")} y {pg_new("bupfile")}'), n)
    subtitle(it, 'Ninguna ficha menciona la manía. La española pide evitar los inhibidores del CYP2D6, porque reducen el '
                 'endoxifeno; la estadounidense no los nombra.')
    t0, t1 = 128.0, 352.0
    panel(it, 50, t0, 1141, t1, 'Las fichas frente a frente', accent=NAVY)
    rows = [
        ['Indicación', 'Cáncer de mama, carcinoma ductal in situ y reducción del riesgo en mujeres de alto riesgo.',
         'Solo cáncer de mama.', 'Ninguna menciona el TB ni la manía.'],
        ['Dosis', '20–40 mg/día.', '20–40 mg/día, durante al menos 5 años.',
         'Los ensayos de la manía usaron 20–140 mg (P589) y 40–160 mg (L14, pág. 501).'],
        ['Psiquiátricos', 'Depresión, «infrecuente».', 'El apartado 4.8 no tiene categoría psiquiátrica.',
         'El riesgo depresivo de las cohortes oncológicas (P601) no llega a las fichas.'],
        ['Útero y trombosis', 'Recuadro: neoplasias uterinas, ictus y embolia pulmonar.',
         'Cáncer de endometrio, poco frecuente; sarcoma uterino, raro.',
         'Es el motivo por el que CANMAT 2018 lo rebaja (P91).'],
        ['CYP2D6', 'No lo menciona.', 'Evitar inhibidores potentes (paroxetina, fluoxetina, bupropión), que reducen el '
         'endoxifeno.', f'Enlaza con las monografías de los ISRS y del bupropión (pp. {pg_new("ssrifile")} y {pg_new("bupfile")}).'],
    ]
    _tab(it, 68, t0 + 50, [130, 330, 310, 285],
         ['Aspecto', 'FDA · genérico (N48, 11/2026)', 'AEMPS · Tamoxifeno Cinfa 20 mg (N49, 04/2026)', 'Lectura'],
         rows, size=9.2, lead=11.4, pad=4.0, where='tamfile-fichas', ymax=t1 - 8)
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
    yy = para(it, 66, base + 36, 'Fuentes: P589 y P598; Yildiz 2008 según L14, pág. 501, porque el resumen del artículo da la '
              'pendiente semanal de la YMRS y no la tasa de respuesta (P590). En Zarate la diferencia de respuesta no fue '
              'significativa (p = 0,12). El resumen publicado de Ahmad 2016 no da la respuesta del divalproato, por lo que el brazo '
              'activo no aparece.', 620, size=8.7, lead=11.2, color=GRAY)
    if yy > t3 - 6:
        L.WARN.append('tamfile: gráfico hasta %.0f' % yy)
    panel(it, 711, t2, 1141, t3, 'Tres lecturas', accent=OCHRE)
    y = t2 + 56
    for head, body in (
        ('Mucho efecto, poca certeza', 'Cinco ensayos pequeños, de 3 a 6 semanas, dan un efecto grande (DME −2,14; P599), '
         'pero la certeza es muy baja (P602). Se permitía lorazepam (P590, P591) y no hay ensayos en depresión ni en '
         'prevención (P599).'),
        ('Del antiestrógeno al endoxifeno', 'El endoxifeno, metabolito activo que forma el CYP2D6, llegó a autorizarse en '
         'India (P603). La revisión de 2024 juzga quizá subterapéutico el divalproato de 1.000 mg con que se comparó y señala '
         'la subida de los lípidos (P604).'),
        ('Discrepancias de fuente', 'Fountoulakis presenta −5,84 y +1,5 como cambio total a la tercera semana; el artículo los '
         'da por semana (L14, pág. 501; P590). La ficha de la FDA da para el sarcoma uterino 0,17 con tamoxifeno frente a 0,4 '
         'con placebo, quizá errata de 0,04 [∆] (N48).'),
    ):
        y = para(it, 729, y, head, 396, size=10.2, lead=13.0, color=NAVY, font='Roboto-Bold')
        y = para(it, 729, y + 2, body, 396, size=9.0, lead=11.6, color=INK) + 12
    if y > t3 - 4:
        L.WARN.append('tamfile: lecturas hasta %.0f' % y)
    return it


NEW72 = [tamtime, tamguides, tamfile]
PLACE = [
    ('14', 'clonfile', tamtime),
    ('14', 'tamtime', tamguides),
    ('14', 'tamguides', tamfile),
]
