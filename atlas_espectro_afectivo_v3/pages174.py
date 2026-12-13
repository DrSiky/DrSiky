"""Atlas v4.95 · pronóstico y cognición, lote 8: fármacos y cognición (P1207–P1211).

Cinco láminas en el cap. 6, tras el reconocimiento facial en el B-SNIP (ruoc14): la revisión de Xu y cols. sobre el
efecto cognitivo de cada fármaco (P1207, 2020), la minirrevisión sobre valproato y cognición (P1208, 2020), el
seguimiento a dos años de cuatro antipsicóticos añadidos en el TB II (P1209, 2016), los mecanismos propuestos del
déficit (P1210, 2023) y la ketamina intravenosa en la depresión resistente (P1211, 2021).

Figuras según el dato: rangos de prevalencia y matriz de señales por fármaco, tamaño muestral y dirección de cada
estudio, curvas de seguimiento con su tabla, cuadrícula de mecanismos por dominio y tamaños de efecto frente a dos
referencias externas. El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages41 import para
from pages33 import dot, ctext
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401

PG = None
POS = {}
TAG = 'RESIDUO · COGNICIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


# ================================================================== Xu, Huggon y Saunders 2020
def _fig_xu(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Eutimia: proporción de pacientes en cada perfil cognitivo (intervalo de los estudios citados)')
    rows = [('Sin déficit', 29, 48, TEAL), ('Déficit selectivo', 12, 40, OCHRE), ('Déficit global', 12, 40, RED)]
    g0, g1 = x0 + 130, x1 - 80
    X = _scale(g0, g1, 0, 60)
    top = t0 + 24
    for k, (lab, lo, hi, col) in enumerate(rows):
        y = top + k * 17
        _rtext(it, g0 - 10, y + 3.2, lab, 'Roboto-Medium', 9.0, col)
        it.append(rect_top(X(lo), y - 5.5, X(hi), y + 5.5, 3, fill=col, stroke=col, lw=0.5))
        it.append(text(X(hi) + 8, y + 3.2, '%d–%d %%' % (lo, hi), 'Roboto-Medium', 8.8, INK))
    ya = top + 2 * 17 + 12
    it.append(line_top(g0, ya, g1, ya, stroke=LINE, lw=0.6))
    for v in (0, 10, 20, 30, 40, 50, 60):
        it.append(line_top(X(v), ya, X(v), ya + 3, stroke=GRAY, lw=0.6))
        ctext(it, X(v), ya + 13, '%d %%' % v, 'Roboto-Regular', 8.0, GRAY)
    b = ya + 36
    _head(it, x0, b, 'Señal cognitiva de cada fármaco en el TB, según la revisión')
    sig = [('Litio', OCHRE, 'mejora tras la primera manía; efecto negativo menor en aprendizaje verbal, memoria y creatividad'),
           ('Lamotrigina', TEAL, 'el mejor perfil entre los anticonvulsivos; la mejora sigue al control de síntomas'),
           ('Valproato', RED, 'peor que el litio y que otros anticonvulsivos (p. siguiente)'),
           ('Carbamazepina', RED, 'memoria, atención y fluidez; datos sobre todo de la epilepsia'),
           ('Quetiapina', OCHRE, 'peor que risperidona a corto plazo; el mejor antipsicótico a largo plazo'),
           ('Olanzapina', OCHRE, 'mejor que divalproato en la manía aguda; peor memoria verbal que quetiapina'),
           ('Risperidona', TEAL, 'mejor flexibilidad cognitiva que el haloperidol; neutra a dosis bajas'),
           ('Lurasidona', TEAL, 'un ensayo piloto abierto en eutimia, añadida al tratamiento habitual'),
           ('Aripiprazol', OCHRE, 'tres estudios: mejora en jóvenes, sin cambios en adultos a dos años'),
           ('Asenapina', GRAY, 'un estudio con 11 pacientes con TB II (sus tablas, en la p. %d)' % pg_new('fran16')),
           ('Ziprasidona, cariprazina', GRAY, 'sin estudios'),
           ('Antidepresivos', GRAY, 'dos estudios: venlafaxina sérica y memoria verbal; ketamina en 16 pacientes')]
    y = b + 18
    for lab, col, s in sig:
        it.append(text(x0, y + 3.2, lab, 'Roboto-Medium', 8.8, INK))
        dot(it, x0 + 128, y, 4.2, col)
        it.append(text(x0 + 140, y + 3.2, s, 'Roboto-Regular', 8.6, GRAY))
        y += 16.4
    lx = x0
    for lab, col in (('favorable', TEAL), ('mixta', OCHRE), ('desfavorable', RED), ('sin datos suficientes', GRAY)):
        dot(it, lx + 4, y + 6, 4.0, col)
        it.append(text(lx + 12, y + 9.2, lab, 'Roboto-Regular', 8.4, INK))
        lx += sw(lab, 'Roboto-Regular', 8.4) + 30
    return y + 12


def xu20(n, part):
    _sync()
    return _lamf(
        n, part, 'Fármacos y cognición en el TB: lo que se sabe de cada uno (2020)', TAG,
        _rel('E · P1207 (revisión narrativa en PubMed hasta el 7 de octubre de 2019)', 'doug18', 'rosa13'),
        'En los episodios, el fármaco que controla los síntomas mejora la cognición; en eutimia, su efecto propio apenas '
        'se distingue del curso del trastorno.',
        'Revisión narrativa (P1207)',
        [('Método', 'Búsqueda en PubMed hasta octubre de 2019 sobre litio, anticonvulsivos, antipsicóticos de segunda '
                    'generación y antidepresivos en el TB; sin criterios de calidad ni síntesis cuantitativa.'),
         ('Eutimia', 'Entre el 29 y el 48 % no tiene déficit; entre el 12 y el 40 % lo tiene en aprendizaje verbal, '
                     'memoria de trabajo y función ejecutiva, y otro 12–40 % en todos los dominios.'),
         ('Litio', 'Tras una primera manía mejoró la fluidez verbal frente a quetiapina y la memoria de trabajo frente a '
                   'valproato. Los respondedores excelentes conservan mejor la cognición.'),
         ('Sesgo', 'Los antipsicóticos se asocian a peor memoria verbal, pero quien los toma tiene más psicosis, ingresos y '
                   'manías: es un sesgo de indicación.'),
         ('Estado', 'Parcial (E6): estudios transversales en su mayoría, sin ajuste por gravedad, polifarmacia ni '
                    'síntomas subsindrómicos.', ESTADO['Parcial'])],
        'Perfiles en eutimia y señal por fármaco (P1207)', _fig_xu,
        [dict(title='Cribado', pill='E · P1207', body=[
            'Según la ISBD, evaluar la cognición 2–3 meses después de cada episodio y cada cinco años, con la SCIP '
            '(objetiva, menos de 15 minutos) o la COBRA (subjetiva).']),
         dict(title='Conclusión', pill='E · P1207', body=[
            'Como la cognición empeora con el número de episodios, la estabilización eficaz debería protegerla; el efecto '
            'de combinar fármacos casi no se ha estudiado.']),
         dict(title='Lectura', pill='I', body=[
            'Cuántos pacientes tienen déficit según la definición, en la p. %d; la escala COBRA, en la p. %d.'
            % (pg_new('doug18'), pg_new('rosa13'))])],
        'xu20')


# ================================================================== Pigoni et al. 2020, valproato
def _fig_pigo(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Diez estudios (2000–mayo de 2019): pacientes con TB y resultado sobre el valproato')
    st = [('Gualtieri y Johnson 2006', 159, 'transv.', RED, 'peor que litio y lamotrigina en el orden de rendimiento'),
          ('Senturk et al. 2007', 28, 'transv.', OCHRE, 'memoria verbal inmediata alterada; litio igual que valproato'),
          ('Holmes et al. 2008', 33, 'transv.', OCHRE, 'atención y proceso afectivo peores que sin medicación'),
          ('Haghighi et al. 2013', 40, 'cuasialeat.', OCHRE, 'TEC con y sin valproato: el MMSE no difiere'),
          ('Lin et al. 2013', 110, 'transv.', OCHRE, 'la ventaja frente al litio desaparece al ajustar'),
          ('Kozicky et al. 2014', 53, '1 año', TEAL, 'la memoria de trabajo mejora más que con litio'),
          ('Muralidharan et al. 2015', 72, 'transv.', RED, 'memoria de trabajo peor que con litio y que los controles'),
          ('Steen et al. 2016', 217, 'natural.', RED, 'más valproato sérico, peor recuerdo y memoria de trabajo'),
          ('Şentürk et al. 2017', 57, 'transv.', OCHRE, 'memoria peor que los controles con todo fármaco'),
          ('Tournikioti et al. 2017', 60, 'transv.', TEAL, 'mejor aprendizaje asociativo visual (PAL)')]
    lx, g0, g1 = x0 + 140, x0 + 196, x0 + 330
    X = _scale(g0, g1, 0, 220)
    top, pitch = t0 + 34, 24.0
    bot = top + pitch * (len(st) - 1) + 12
    it.append(text(x0 + 148, top - 16, 'diseño', 'Roboto-Regular', 7.8, GRAY))
    ctext(it, (g0 + g1) / 2, top - 16, 'pacientes con TB', 'Roboto-Regular', 7.8, GRAY)
    it.append(text(g1 + 42, top - 16, 'resultado', 'Roboto-Regular', 7.8, GRAY))
    for t in (0, 100, 200):
        it.append(line_top(X(t), top - 10, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, str(t), 'Roboto-Regular', 8.0, GRAY)
    for k, (lab, nn, dis, col, res) in enumerate(st):
        y = top + k * pitch
        _rtext(it, lx, y + 3.2, lab, 'Roboto-Medium', 8.8, INK)
        it.append(text(x0 + 148, y + 3.2, dis, 'Roboto-Regular', 7.8, GRAY))
        it.append(rect_top(X(0), y - 6, X(nn), y + 6, 1.5, fill=col, stroke=col, lw=0.5))
        it.append(text(X(nn) + 5, y + 3.2, str(nn), 'Roboto-Medium', 8.4, INK))
        para(it, g1 + 42, y + 3.2, res, x1 - g1 - 42, size=8.4, lead=10.0, color=INK)
    y = bot + 30
    lx2 = x0
    for lab, col in (('desfavorable frente al litio', RED), ('déficit sin diferencia entre fármacos', OCHRE),
                     ('favorable', TEAL)):
        dot(it, lx2 + 4, y - 3, 4.0, col)
        it.append(text(lx2 + 12, y, lab, 'Roboto-Regular', 8.4, INK))
        lx2 += sw(lab, 'Roboto-Regular', 8.4) + 30
    yb = para(it, x0, y + 18, 'Solo los tres estudios mayores separan el valproato del litio. Steen 2016 incluye también '
              'el espectro esquizofrénico; en Şentürk 2017 se dibuja la suma de sus grupos (57), aunque la tabla del '
              'artículo da 67.', x1 - x0, size=8.6, lead=11.4, color=INK)
    return yb


def pigo20(n, part):
    _sync()
    return _lamf(
        n, part, 'Valproato y cognición en el TB: diez estudios (2020)', TAG,
        _rel('E · P1208 (minirrevisión de 10 estudios en PubMed y Google Scholar, 2000–2019)', 'xu20', 'fran16'),
        'El valproato crónico se asocia a peor memoria de trabajo; la diferencia con el litio es sutil y solo aparece en '
        'las muestras grandes.',
        'Minirrevisión (P1208)',
        [('Método', 'PubMed y Google Scholar de enero de 2000 a mayo de 2019: 10 estudios, uno cuasialeatorizado y doble '
                    'ciego y nueve transversales o naturalistas.'),
         ('Hallazgo', 'Ocho estudios asocian el valproato a peor cognición y dos a un efecto favorable. La memoria de '
                      'trabajo es el dominio más afectado.'),
         ('Frente al litio', 'Tres estudios hallan peor rendimiento con valproato (Gualtieri 2006, Muralidharan 2015 y '
                             'Steen 2016); los demás no hallan diferencias entre tratamientos.'),
         ('Favorables', 'Kozicky 2014 lo interpreta como un déficit basal que se normaliza al año; Tournikioti 2017 lo '
                        'limita al aprendizaje asociativo visual.'),
         ('Estado', 'Parcial (E2): muestras pequeñas, dominios distintos en cada estudio y ningún ensayo aleatorizado '
                    'diseñado para la cognición.', ESTADO['Parcial'])],
        'Tamaño y dirección de cada estudio (P1208)', _fig_pigo,
        [dict(title='Mecanismo', pill='E · P1208', body=[
            'En animales, el valproato induce neurogénesis in vitro, pero reduce la proliferación celular y el BDNF del '
            'hipocampo, con déficit de memoria espacial.']),
         dict(title='Demencia', pill='E · P1208', body=[
            'Un estudio de 2016 citado por los autores halló más riesgo de demencia con valproato en el TB tras ajustar '
            'por factores de confusión.']),
         dict(title='Lectura', pill='I', body=[
            'La señal de cada fármaco está en la p. %d; los antipsicóticos añadidos al valproato, en la p. %d.'
            % (pg_new('xu20'), pg_new('fran16'))])],
        'pigo20')


# ================================================================== Franza 2016, antipsicóticos en el TB II
_MON = (0, 3, 6, 12, 24)
_FR = [('Aripiprazol', BLUE, (25.5, 25.4, 26.6, 26.1, 30.7), '0,011', 1, (11.5, 11.9, 11.4, 10.4, 9.1), '0,097', 0),
       ('Asenapina', PURPLE, (21.2, 20.54, 19.3, 18.2, 16.2), '0,090', 0, (10.1, 10.63, 11.0, 10.91, 11.36), '0,738', 0),
       ('Olanzapina', TEAL, (23.0, 24.9, 26.1, 28.2, 28.8), '0,002', 1, (12.4, 11.3, 9.81, 9.2, 8.7), '<0,001', 1),
       ('Quetiapina', RED, (22.2, 23.4, 22.4, 23.5, 21.0), '0,232', 0, (10.7, 10.0, 11.3, 10.7, 11.4), '0,312', 0)]


def _curves(it, x0, x1, top, bot, lo, hi, ticks, idx, title):
    it.append(text(x0, top - 16, title, 'Roboto-Medium', 9.2, INK))
    X = _scale(x0 + 26, x1 - 6, 0, 24)
    Yv = _scale(bot, top, lo, hi)
    for v in ticks:
        it.append(line_top(x0 + 26, Yv(v), x1 - 6, Yv(v), stroke=LINE, lw=0.5))
        _rtext(it, x0 + 20, Yv(v) + 3, ('%g' % v).replace('.', ','), 'Roboto-Regular', 8.0, GRAY)
    for m in _MON:
        ctext(it, X(m), bot + 12, str(m), 'Roboto-Regular', 8.0, GRAY)
    ctext(it, (x0 + x1) / 2 + 10, bot + 24, 'meses', 'Roboto-Regular', 8.0, GRAY)
    for row in _FR:
        lab, col = row[0], row[1]
        vals, sig = row[2 + 3 * idx], row[4 + 3 * idx]
        for k in range(4):
            it.append(line_top(X(_MON[k]), Yv(vals[k]), X(_MON[k + 1]), Yv(vals[k + 1]), stroke=col, lw=1.8))
        for k, v in enumerate(vals):
            _mark(it, X(_MON[k]), Yv(v), col, sig, 3.4)


def _ftable(it, x0, x1, y, idx):
    cols = (x0, x0 + 118, x0 + 164, x0 + 214)
    for c, s in zip(cols[1:], ('mes 0', 'mes 24', 'p')):
        it.append(text(c, y, s, 'Roboto-Medium', 8.2, GRAY))
    y += 13
    for row in _FR:
        vals, p = row[2 + 3 * idx], row[3 + 3 * idx]
        it.append(text(cols[0], y, row[0], 'Roboto-Medium', 8.6, row[1]))
        it.append(text(cols[1], y, _f(vals[0], 1), 'Roboto-Regular', 8.6, INK))
        it.append(text(cols[2], y, _f(vals[-1], 1), 'Roboto-Regular', 8.6, INK))
        it.append(text(cols[3], y, p, 'Roboto-Regular', 8.6, INK))
        y += 13
    return y


def _fig_fran(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Medias por grupo en cada visita (relleno: p < 0,05 en el ANOVA de medidas repetidas)')
    xm = (x0 + x1) / 2.0
    top, bot = t0 + 42, t0 + 152
    _curves(it, x0, xm - 18, top, bot, 14, 32, (15, 20, 25, 30), 0, 'DSST: más aciertos, mejor')
    _curves(it, xm + 18, x1, top, bot, 8, 13, (8, 9, 10, 11, 12, 13), 1, 'PDQ-5: menos quejas, mejor')
    y = _ftable(it, x0 + 26, xm - 18, bot + 44, 0)
    _ftable(it, xm + 44, x1, bot + 44, 1)
    _box(it, x0, y + 4, x1, y + 50, ['Lo que dicen las tablas frente al resumen',
                                     'El resumen atribuye a quetiapina y asenapina una mejora leve; en sus tablas el DSST',
                                     'baja con ambas. Solo mejoran el aripiprazol y la olanzapina (DSST y PDQ-5).'],
         fill=NOTEFILL, stroke=OCHRE, size=8.6, lw=1.0)
    yb = para(it, x0, y + 66, 'HAM-D de 0 a 24 meses: olanzapina 19,5 a 12,8 y quetiapina 21,4 a 10,6 (ambas p < 0,001); '
              'aripiprazol y asenapina sin cambios. YMRS: solo baja con quetiapina (12,3 a 8,7; p 0,007).',
              x1 - x0, size=8.6, lead=11.4, color=INK)
    return yb


def fran16(n, part):
    _sync()
    return _lamf(
        n, part, 'Cuatro antipsicóticos añadidos en el TB II: dos años de cognición (2016)', TAG,
        _rel('E · P1209 (estudio observacional de 45 pacientes ingresados, seguimiento de 24 meses, 2013–2016)', 'pigo20',
             'huan23'),
        'Ningún antipsicótico añadido al valproato empeoró la cognición; olanzapina y aripiprazol la mejoraron en una '
        'muestra pequeña y sin aleatorizar.',
        'Diseño y hallazgos (P1209)',
        [('Muestra', 'Pacientes con TB II ingresados en un centro italiano, todos con valproato y un ISRS; 53 incluidos y 45 '
                     'completaron. Pide menos de dos años de enfermedad, pero la tabla da de 5 a 7.'),
         ('Grupos', 'Quetiapina 13, aripiprazol 10, olanzapina 11 y asenapina 11. Se declaran 11 abandonos (6 con '
                    'olanzapina), cifra que no cuadra con 53 menos 45.'),
         ('Medida', 'DSST (atención, velocidad y función ejecutiva) y PDQ-5 (quejas subjetivas) a los 0, 3, 6, 12 y 24 '
                    'meses, con ANOVA de medidas repetidas.'),
         ('Resultado', 'El DSST mejoró con aripiprazol (25,5 a 30,7) y olanzapina (23 a 28,8); el PDQ-5 bajó solo con '
                       'olanzapina (12,4 a 8,7). Con asenapina el DSST bajó de 21,2 a 16,2 (p 0,09).'),
         ('Estado', 'Parcial (E5): observacional, sin aleatorizar ni cegar, con grupos de 10 a 13 pacientes y dos '
                    'pruebas breves.', ESTADO['Parcial'])],
        'DSST y PDQ-5 durante 24 meses (P1209)', _fig_fran,
        [dict(title='Mejora y síntomas', pill='I', body=[
            'La olanzapina mejora a la vez el DSST, las quejas y la HAM-D: con este diseño no se puede separar el efecto '
            'cognitivo del antidepresivo.']),
         dict(title='Cita indirecta', pill='I', body=[
            'La revisión de 2020 de la p. %d repite la mejora con quetiapina y asenapina que da el resumen, no la de las '
            'tablas.' % pg_new('xu20')]),
         dict(title='Lectura', pill='I', body=[
            'El valproato y la cognición se tratan en la p. %d; la ketamina y la cognición, en la p. %d.'
            % (pg_new('pigo20'), pg_new('mcin21'))])],
        'fran16')


# ================================================================== Huang et al. 2023, mecanismos
def _fig_huan(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Hallazgos asociados al déficit, por nivel biológico y dominio cognitivo')
    c0 = x0 + 118
    cw = (x1 - c0) / 3.0
    heads = [('Atención', BLUE), ('Memoria', PURPLE), ('Función ejecutiva', TEAL)]
    y = t0 + 22
    for k, (h, col) in enumerate(heads):
        it.append(rect_top(c0 + k * cw + 2, y, c0 + (k + 1) * cw - 2, y + 20, 3, fill=col, stroke=col, lw=0.5))
        ctext(it, c0 + k * cw + cw / 2, y + 13.6, h, 'Roboto-Bold', 9.2, WHITE)
    y += 26
    rows = [('Genética', 56, ['CHRNA7 (el haplotipo CTCT mejora la atención); ALDH2',
                              'CACNA1C, CHRNA7 y MAPK1; ANK3 rs10761482 y rs9804190',
                              'MsrA rs4840463 en el TB I (población china)']),
            ('Cerebro', 56, ['Hipocampo y lóbulo temporal hipometabólicos (16 frente a 11)',
                             'Hipocampo y temporal medial; ANK3 y estructura frontotemporal',
                             'Circuitos frontotemporales y subcorticales; hermanos sanos peores (30 frente a 30)']),
            ('Sustancia blanca', 34, ['Menor integridad de los fascículos: peor atención, memoria de trabajo, función '
                                      'ejecutiva y coordinación psicomotora']),
            ('Inflamación', 46, ['sTNF-R1, IL-1Ra y sCD40L altos: peor cognición global. IL-6, IL-10 y CCL24 altas, menor '
                                 'glutatión peroxidasa y telómeros cortos en pacientes y hermanos']),
            ('Neurotrofinas', 46, ['', 'BDNF bajo; el rs6265 se asocia al volumen del hipocampo',
                                   'BDNF bajo en eutimia y manía; peróxidos lipídicos en adolescentes']),
            ('Metabolismo', 46, ['Homocisteína alta en eutimia; resistencia a la insulina en más de la mitad de los '
                                 'pacientes, con curso crónico, mala respuesta a los eutimizantes y peor función'])]
    for lab, h, cells in rows:
        it.append(line_top(x0, y - 2, x1, y - 2, stroke=LINE, lw=0.6))
        it.append(text(x0, y + 12, lab, 'Roboto-Bold', 9.2, NAVY))
        if len(cells) == 1:
            it.append(rect_top(c0 + 2, y + 1, x1 - 2, y + h - 5, 3, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
            para(it, c0 + 10, y + 13, cells[0], x1 - c0 - 20, size=8.6, lead=10.8, color=INK)
        else:
            for k, s in enumerate(cells):
                if s:
                    para(it, c0 + k * cw + 6, y + 12, s, cw - 12, size=8.4, lead=10.4, color=INK)
                else:
                    ctext(it, c0 + k * cw + cw / 2, y + 12, '—', 'Roboto-Regular', 8.4, GRAY)
        y += h
    it.append(line_top(x0, y - 2, x1, y - 2, stroke=LINE, lw=0.6))
    yb = para(it, x0, y + 14, 'Fila sombreada: sin dominio concreto o con varios. Cada celda resume uno o dos estudios '
              'citados por la revisión; ninguno establece causalidad.', x1 - x0, size=8.6, lead=11.4, color=INK)
    return yb


def huan23(n, part):
    _sync()
    return _lamf(
        n, part, 'Mecanismos del déficit cognitivo en el TB: revisión (2023)', TAG,
        _rel('E · P1210 (revisión narrativa sin búsqueda sistemática, 39 referencias, 2023)', 'chan22', 'ng08'),
        'Genes, circuitos frontotemporales, inflamación, BDNF y metabolismo se asocian al déficit; ninguno explica por sí '
        'solo un dominio concreto.',
        'Revisión narrativa (P1210)',
        [('Método', 'Revisión narrativa de un grupo de Guangdong (China), sin estrategia de búsqueda declarada, ordenada por '
                    'dominios: atención, memoria y función ejecutiva.'),
         ('Rasgo', 'Los déficits de atención, memoria verbal y función ejecutiva aparecen también en familiares sanos y '
                   'se proponen como endofenotipos del TB.'),
         ('Inflamación', 'Los marcadores inflamatorios se asocian a peor cognición global; el litio podría proteger, en '
                         'parte, por su efecto antiinflamatorio.'),
         ('Cita', 'La asociación del BDNF rs6265 con el hipocampo se apoya en una referencia que trata del COMT y los '
                  'antipsicóticos, no del BDNF.'),
         ('Estado', 'Marco (E6): mapa de hipótesis sin tamaños de efecto ni valoración de la calidad de los estudios.',
          ESTADO['Marco'])],
        'Mecanismo y dominio afectado (P1210)', _fig_huan,
        [dict(title='Laguna', pill='E · P1210', body=[
            'Falta relacionar cada mecanismo con un dominio concreto: la mayor parte de los estudios mide la cognición '
            'global.']),
         dict(title='Propuesta', pill='E · P1210', body=[
            'Investigar la red de mecanismos entre dominios y su curso temprano, para prevenir el deterioro antes de que '
            'se instaure.']),
         dict(title='Lectura', pill='I', body=[
            'La resistencia a la insulina y la función ejecutiva están en la p. %d; el TB y la demencia, en la p. %d.'
            % (pg_new('chan22'), pg_new('ng08'))])],
        'huan23')


# ================================================================== McIntyre et al. 2021, ketamina intravenosa
def _fig_mcin(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Tamaño del efecto a la semana y dos referencias externas')
    lx, g0, g1 = x0 + 150, x0 + 160, x1 - 70
    X = _scale(g0, g1, 0, 1.0)
    rows = [('DSST (n 47)', 0.60, (0.2, 0.5), 0.25), ('TMT-B (n 47)', 0.84, (0.3, 0.4), 0.17),
            ('PDQ-5-D (n 31)', 0.63, None, None)]
    top, pitch = t0 + 34, 26.0
    bot = top + pitch * 2 + 14
    for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        it.append(line_top(X(t), top - 14, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, _f(t, 1), 'Roboto-Regular', 8.0, GRAY)
    for k, (lab, es, band, prac) in enumerate(rows):
        y = top + k * pitch
        _rtext(it, lx, y + 3.2, lab, 'Roboto-Medium', 9.0, INK)
        if band:
            it.append(rect_top(X(band[0]), y - 8, X(band[1]), y + 8, 2, fill=INFOFILL, stroke=BLUE, lw=0.6))
        if prac is not None:
            it.append(line_top(X(prac), y - 9, X(prac), y + 9, stroke=OCHRE, lw=2.0))
        it.append(line_top(X(0), y, X(es), y, stroke=PURPLE, lw=1.6))
        dot(it, X(es), y, 5.0, PURPLE)
        it.append(text(X(es) + 9, y + 3.2, _f(es), 'Roboto-Bold', 9.0, INK))
    y = bot + 30
    it.append(rect_top(x0, y - 8, x0 + 16, y + 2, 2, fill=INFOFILL, stroke=BLUE, lw=0.6))
    it.append(text(x0 + 22, y, 'vortioxetina en sus ensayos pivotales, a 8 semanas', 'Roboto-Regular', 8.4, INK))
    xx = x0 + 22 + sw('vortioxetina en sus ensayos pivotales, a 8 semanas', 'Roboto-Regular', 8.4) + 24
    it.append(line_top(xx, y - 9, xx, y + 3, stroke=OCHRE, lw=2.0))
    it.append(text(xx + 8, y, 'efecto de práctica en 100 controles sanos, 7 días', 'Roboto-Regular', 8.4, INK))
    b = y + 30
    _head(it, x0, b, 'Quejas subjetivas (PDQ-5-D): mejora media desde la visita basal (IC 95 %)')
    Z = _scale(g0, g1, -1.0, 4.5)
    pr = [('día 3, tras 1 infusión (n 20)', 0.65, -0.64, 1.94, 0), ('día 7, tras 2 (n 30)', 1.63, 0.45, 2.82, 1),
          ('día 10, tras 3 (n 19)', 2.89, 1.66, 4.13, 1)]
    top2 = b + 26
    bot2 = top2 + 2 * 20 + 12
    for t in (-1, 0, 1, 2, 3, 4):
        it.append(line_top(Z(t), top2 - 12, Z(t), bot2, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, Z(t), bot2 + 12, str(t).replace('-', '−'), 'Roboto-Regular', 8.0, GRAY)
    for k, (lab, m, lo, hi, sg) in enumerate(pr):
        yy = top2 + k * 20
        _rtext(it, lx, yy + 3.2, lab, 'Roboto-Regular', 8.8, INK)
        _whisk(it, Z, yy, lo, hi, TEAL)
        _mark(it, Z(m), yy, TEAL, sg, 4.4)
        it.append(text(Z(hi) + 7, yy + 3.2, _f(m), 'Roboto-Medium', 8.6, INK))
    yb = para(it, x0, bot2 + 32, 'Cambios brutos en el día 7: DSST +5,02 aciertos (2,52 a 7,52) y TMT-B −14,9 s (−20,20 '
              'a −9,67). Relleno: IC que excluye el 0.', x1 - x0, size=8.6, lead=11.4, color=INK)
    return yb


def mcin21(n, part):
    _sync()
    return _lamf(
        n, part, 'Ketamina intravenosa y cognición en la depresión resistente (2021)', TAG,
        _rel('E · P1211 (revisión retrospectiva de historias de 68 pacientes, 2018–2020)', 'fran16', 'misk12'),
        'A la semana mejoran la velocidad, la flexibilidad y las quejas; solo la mejora del TMT-B no depende de la '
        'mejoría depresiva.',
        'Diseño y hallazgos (P1211)',
        [('Muestra', 'Centro ambulatorio canadiense, de julio de 2018 a abril de 2020: 68 adultos con depresión '
                     'resistente (dos o más tratamientos fallidos), 12 con TB y 47 con depresión mayor.'),
         ('Pauta', 'Cuatro infusiones de 0,5 mg/kg en 7–14 días, que suben a 0,75 mg/kg si la QIDS-SR-16 no baja un '
                   '20 %; se mantuvo la medicación habitual.'),
         ('Mediación', 'La MADRS modera la mejora del DSST, pero el resumen la da por mediada y la discusión, no. El TMT-B '
                       'es independiente y el PDQ-5-D está mediado por la QIDS-SR-16.'),
         ('Conflictos', 'El centro pertenece a una empresa de la que el primer autor es consejero delegado; otros autores '
                        'son accionistas o empleados.'),
         ('Estado', 'Parcial (E5): abierto, sin grupo control ni corrección del efecto de práctica; solo 10 pacientes '
                    'con TB en las pruebas objetivas.', ESTADO['Parcial'])],
        'Tamaño del efecto y curso de las quejas (P1211)', _fig_mcin,
        [dict(title='Referencias', pill='E · P1211', body=[
            'Los efectos superan los de la vortioxetina, pero esta se midió en ensayos controlados y doble ciego; en un '
            'estudio abierto el efecto se sobrestima.']),
         dict(title='Práctica', pill='I', body=[
            'El efecto de práctica a 7 días (0,25 en el DSST) no se descontó del 0,60 observado; la propia discusión '
            'atribuye buena parte de la mejora a la práctica y al ánimo.']),
         dict(title='Lectura', pill='I', body=[
            'Los antipsicóticos añadidos en el TB II están en la p. %d; las quejas cognitivas en el TB y en la depresión '
            'unipolar, en la p. %d.' % (pg_new('fran16'), pg_new('misk12'))])],
        'mcin21')


for _f2 in (xu20, pigo20, fran16, huan23, mcin21):
    _f2.nofix = True

PLACE = [('6', 'ruoc14', xu20), ('6', 'xu20', pigo20), ('6', 'pigo20', fran16), ('6', 'fran16', huan23),
         ('6', 'huan23', mcin21)]
