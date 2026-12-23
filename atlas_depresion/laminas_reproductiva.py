"""Capítulo 9, sexo y vida reproductiva: diferencia entre mujeres y hombres por edad, trastorno disfórico premenstrual, depresión
perinatal, antidepresivos en el embarazo, tratamiento del posparto y perimenopausia.

A texto completo: Salk 2017, Schmidt 2017, Jespersen 2024, Wisner 2013, Yonkers 2011, Suarez 2022, Grigoriadis 2014, Vigod 2025, Brown 2021,
Deligiannidis 2021, Bromberger 2011, Gordon 2018. El resto se cita por su resumen."""
import math

from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)
from laminas_mixta import _pal
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 9  ·  SEXO Y VIDA REPRODUCTIVA'
coma = lambda v, d=1: (('%%.%df' % d) % v).replace('.', ',').replace('-', '−')


def _bosque(h, x0, an, y0, paso, filas, lo, hi, marcas, ref, log=True, d=2, xt=XF - 18, base=None):
    """Gráfico de bosque. filas = (nombre, detalle, valor, inferior, superior, color)."""
    f = math.log if log else (lambda v: v)
    X = lambda v: x0 + an * (f(v) - f(lo)) / (f(hi) - f(lo))
    yb = base or y0 + paso * (len(filas) - 1) + 18
    for q in marcas:
        h.linea(X(q), y0 - 16, X(q), yb, GRIS if q == ref else mezcla(HUMO, .5), 1.1 if q == ref else .7)
        h.t(X(q), yb + 15, ('%g' % q).replace('.', ',').replace('-', '−'), REG, 9.8, GRIS, 'c')
    for i, (nom, det, v, a, b, col) in enumerate(filas):
        y = y0 + i * paso
        h.t(x0 - 14, y + (1 if det else 4), nom, MED, 11.2, TINTA, 'd')
        if det:
            h.t(x0 - 14, y + 14, det, REG, 9.8, GRIS, 'd')
        h.linea(X(max(a, lo)), y, X(min(b, hi)), y, col, 2.5)
        h.punto(X(v), y, 6.2, col)
        h.t(xt, y + 4, '%s (%s a %s)' % (coma(v, d), coma(a, d), coma(b, d)), MED, 10.8, col, 'd')


def diferencia(c, n):
    sa, ma, ko, cu, sk = (cita(x, n) for x in ('Salk 2017', 'Martin 2013', 'Kornstein 2000', 'Cuijpers 2014', 'Skovlund 2016'))
    h = Hoja(c, n, CAP, 'El doble en mujeres, y el triple al empezar la adolescencia',
             'La diferencia entre mujeres y hombres ya se ve a los doce años, alcanza el máximo entre los trece y los quince y se estabiliza cerca de los '
             'veinte. Varía con la edad, con el país y con lo que se pregunta.',
             'E · %s (dos metaanálisis de muestras nacionales representativas, 2017; E2), %s (NCS-R, 2013; E4), %s (ensayo, 635 pacientes, 2000; E3), %s (datos '
             'individuales de 14 ensayos, 2014; E2), %s (registro danés, 2016; E4)' % (sa, ma, ko, cu, sk))
    h.panel(M0, T0, XF, T1, 'Razón de posibilidades de depresión mayor, mujeres frente a hombres, por edad (%s)' % sa)
    x0, x1, ya, yb = 96, 738, 178, 440
    Y = lambda v: yb - (yb - ya) * (v - 1) / 2.6
    for q in (1, 1.5, 2, 2.5, 3, 3.5):
        h.linea(x0 - 16, Y(q), x1 + 10, Y(q), GRIS if q == 1 else mezcla(HUMO, .5), 1.1 if q == 1 else .7)
        h.t(x0 - 24, Y(q) + 4, coma(q), REG, 10, GRIS, 'd')
    dat = [('12', 2.37, 1.68, 3.37), ('13–15', 3.02, 2.76, 3.30), ('16–19', 2.69, 2.39, 3.03), ('20–29', 1.93, 1.76, 2.12), ('30–39', 1.83, 1.65, 2.03),
           ('40–49', 1.71, 1.56, 1.87), ('50–59', 1.80, 1.63, 2.00), ('60–69', 1.79, 1.56, 2.06), ('70 o más', 2.02, 1.75, 2.33)]
    paso = (x1 - x0 - 30) / 8
    X = lambda i: x0 + 15 + i * paso
    for i in range(8):
        h.linea(X(i), Y(dat[i][1]), X(i + 1), Y(dat[i + 1][1]), mezcla(VINO, .5), 2.2)
    for i, (e, v, a, b) in enumerate(dat):
        col = CIRUELA if i == 1 else VINO
        h.linea(X(i), Y(a), X(i), Y(b), col, 2.4)
        h.punto(X(i), Y(v), 7.5 if i == 1 else 6.2, col)
        h.t(X(i) + 11, Y(v) + (17 if i in (0, 7) else -7), coma(v, 2), NEG, 11.6, col)
        h.t(X(i), yb + 18, e, MED, 11, TINTA, 'c')
    h.t(x1 + 10, yb + 36, 'años de edad; barras, IC del 95 %; 1 = igualdad. A los doce años solo hay dos estimaciones', REG, 10, GRIS, 'd')
    h.linea(M0 + 18, 492, XF - 18, 492)
    h.t(M0 + 18, 512, 'La misma curva en los síntomas: diferencia tipificada (d) entre chicas o mujeres y chicos u hombres', NEG, 12.4, CIRUELA)
    sin = [('8–12', .09), ('13–15', .35), ('16–19', .41), ('20–29', .30), ('30–39', .23), ('40–49', .21), ('50–59', .19), ('60–69', .25), ('70–79', .23), ('80+', .21)]
    ps = (XF - M0 - 60) / 10
    for i, (e, v) in enumerate(sin):
        x = M0 + 30 + (i + .5) * ps
        h.caja(x - 21, 602 - v * 150, x + 21, 602, mezcla(OCRE, .9 if v > .3 else .5), r=3)
        h.t(x, 596 - v * 150, coma(v, 2), NEG, 11, OCRE, 'c')
        h.t(x, 617, e, REG, 10.4, TINTA, 'c')
    h.columna(XT, T0, M1, T1, [
        ('El conjunto', 'En más de 90 países, la razón de posibilidades fue de 1,95 para el diagnóstico (IC 95 %: 1,88 a 2,03). En síntomas, la diferencia es '
         'pequeña, con d de 0,27 (SA).'.replace('SA', sa)),
        ('No se explica por la desigualdad', 'La diferencia en diagnóstico fue mayor en los países con más equidad de género. El hallazgo contradice la explicación '
         'social más simple y no la sustituye por otra (SA).'.replace('SA', sa)),
        ('¿Y si se pregunta mal?', 'Al añadir ira, consumo y conductas de riesgo, la prevalencia se igualó: 30,6 %% en hombres y 33,3 %% en mujeres. Es otra '
         'definición de caso, no otra medida (%s).' % ma),
        ('El fármaco', 'En depresión crónica, las mujeres respondieron mejor a sertralina que a imipramina, y los hombres al revés (%s). Entre terapia cognitiva y fármaco, '
         'el sexo no orientó la elección (%s).' % (ko, cu)),
        ('La anticoncepción', 'En un registro de un millón de danesas, quienes usaban píldora combinada iniciaron más antidepresivos (RR 1,23). La diferencia culminó a los '
         'seis meses, con RR 1,4 (%s).' % sk)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La diferencia se abre en la pubertad temprana y luego se reduce. Entre los 13 y los 15 años, '
         'la mayoría de los casos son chicas.'),
        ('Qué se discute', 'E4', 'Si la anticoncepción hormonal deprime. La asociación fue mayor entre los 15 y los 19 años, con RR 1,8 para la píldora combinada. Un registro '
         'no prueba causa (%s).' % sk),
        ('Para la consulta', 'Orientación', 'En el varón irritable que bebe más o se arriesga, se explora depresión. En la adolescente, se pregunta por la relación '
         'temporal con la regla y la anticoncepción.')])
    c.showPage()


def premenstrual(c, n):
    s7, s8, re, je, ma, ya, w = (cita(x, n) for x in ('Schmidt 2017', 'Schmidt 1998', 'Reilly 2024', 'Jespersen 2024', 'Ma 2023', 'Yan 2021', 'OMS 2026'))
    h = Hoja(c, n, CAP, 'Trastorno disfórico premenstrual: el cambio hormonal, no su nivel',
             'Con una secreción ovárica normal, algunas mujeres enferman cada mes. Suprimir el ciclo las mejora y el primer mes de hormonas las empeora; después, con '
             'las mismas hormonas, el síntoma cede.',
             'E · %s (ensayo de provocación, 12 mujeres, 2017; E3), %s (ensayo, 1998; E3), %s (44 estudios, 50.659 participantes, 2024; E2), %s (Cochrane, 34 ensayos, '
             '2024; E2), %s (2023; E2), %s (2021; E2)  |  F · %s, p. 229' % (s7, s8, re, je, ma, ya, w))
    h.panel(M0, T0, XF, T1, 'Síntomas premenstruales tras suprimir el ovario y reponer hormonas, en 12 respondedoras a leuprorelina (%s)' % s7)
    x0, x1 = 120, 730
    ya_, yb = 196, 352
    Y = lambda v: yb - (yb - ya_) * (v + 2) / 9
    xs = [x0 + (x1 - x0) * (i + .5) / 5 for i in range(5)]
    an = (x1 - x0) / 10
    h.caja(xs[2] - an, ya_ - 14, xs[4] + an, yb + 4, mezcla(OCRE, .13), r=4)
    for q in (-2, 0, 2, 4, 6):
        h.linea(x0, Y(q), x1, Y(q), GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(x0 - 8, Y(q) + 4, ('+' if q > 0 else '') + coma(q, 0), REG, 10, GRIS, 'd')
    v = [(0, 0), (1.5, .907), (4.625, .907), (.583, .907), (-.223, .932)]
    for i in range(4):
        h.linea(xs[i], Y(v[i][0]), xs[i + 1], Y(v[i + 1][0]), mezcla(VINO, .5), 2.4)
    for i, (m, e) in enumerate(v):
        col = [SALVIA, GRIS, VINO, OCRE, OCRE][i]
        if e:
            h.linea(xs[i], Y(m - 1.96 * e), xs[i], Y(m + 1.96 * e), col, 2.4)
        h.punto(xs[i], Y(m), 7, col)
        h.t(xs[i] + 13, Y(m) + (18 if i == 0 else 16 if i == 1 else -8), 'referencia' if i == 0 else ('+' if m > 0 else '') + coma(m), NEG, 11.6, col)
    for x, s, z in zip(xs, ('Leuprorelina', 'Más placebo', 'Más hormonas', 'Más hormonas', 'Más hormonas'),
                       ('tercer mes', 'cuarto mes', 'primer mes', 'segundo mes', 'tercer mes')):
        h.t(x, 372, s, MED, 11.4, TINTA, 'c')
        h.t(x, 386, z, REG, 10.2, GRIS, 'c')
    h.parrafo(M0 + 18, 408, XF - M0 - 36, 'Cambio en la escala de tensión premenstrual del observador respecto al tercer mes de supresión. Solo el primer mes de estradiol '
              'y progesterona difiere de ella (p < 0,0001). Las barras se han calculado con 1,96 errores típicos.', REG, 10.8, 14.6, TINTA, 3)
    h.linea(M0 + 18, 452, XF - 18, 452)
    h.t(M0 + 18, 472, 'Cuántas mujeres lo tienen (%s)' % re, NEG, 12.4, CIRUELA)
    for i, (nom, q, col) in enumerate([('Diagnóstico provisional', 7.7, GRIS), ('Confirmado con diario', 3.2, VINO), ('Confirmado, comunidad', 1.6, CIRUELA)]):
        _pal(h, 196, 80, 8, 500 + i * 34, nom, q, col)
    h.t(M0 + 18, 612, 'El diario de dos ciclos reduce la cifra a la mitad o menos.', REG, 10.6, GRIS)
    h.t(384, 472, 'Reducción de síntomas frente a placebo (DME)', NEG, 12.4, CIRUELA)
    _bosque(h, 506, 118, 500, 27, [('ISRS, conjunto', '', -.57, -.72, -.42, SALVIA), ('ISRS continuo', '', -.69, -.88, -.51, SALVIA),
                                   ('ISRS en fase lútea', '', -.39, -.58, -.21, SALVIA), ('Drospirenona', '', -.41, -.59, -.24, AZUL)],
            -1, 0, (-1, -.5, 0), 0, log=False)
    h.columna(XT, T0, M1, T1, [
        ('Qué exige la CIE-11', 'Síntomas en la mayoría de los ciclos del último año, con al menos uno afectivo, que ceden en una semana tras la regla. La relación '
         'con el ciclo se confirma con un diario de dos ciclos (%s).' % w),
        ('La hormona es normal', 'Reponer estradiol o progesterona hizo recaer a 10 mujeres con el síndrome y a ninguna de 15 sin él. La respuesta es anómala; la '
         'hormona, no (%s).' % s8),
        ('Continuo o intermitente', 'Los ISRS son eficaces y su efecto fue mayor al tomarlos a diario. Causan náuseas, astenia y disfunción sexual '
         '(%s). La píldora con drospirenona ayuda, con pruebas de baja calidad (%s).' % (je, ma)),
        ('Suicidio', 'Se asocia a más ideas (OR 2,34) e intentos (OR 2,13). Todos los diagnósticos de esa revisión eran provisionales (%s).' % ya)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'El desencadenante es el cambio de concentración. Con hormonas estables, el síntoma cedió desde el segundo mes en quienes habían '
         'mejorado con la supresión.'),
        ('Qué no demuestra', 'Límite', 'Son doce mujeres elegidas por responder. Y el 68 %% de los ensayos con ISRS tuvo financiación industrial (%s).' % je),
        ('Para la consulta', 'Orientación', 'Primero el diario. Si los síntomas no desaparecen tras la regla, se piensa en una depresión que empeora con el ciclo, y '
         'se trata como depresión.')])
    c.showPage()


def perinatal(c, n):
    wo, wi, mu, pu, ca, w = (cita(x, n) for x in ('Woody 2017', 'Wisner 2013', 'Munk-Olsen 2006', 'Putnam 2017', 'Cameron 2016', 'OMS 2026'))
    h = Hoja(c, n, CAP, 'Depresión perinatal: seis de cada diez casos empiezan antes del parto',
             'El nombre «depresión posparto» señala el momento en que se detecta. Al preguntar cuándo empezó, muchas mujeres ya estaban deprimidas en el embarazo o '
             'antes, y una de cada cinco tenía un trastorno bipolar.',
             'E · %s (96 estudios, 2017; E2), %s (cribado de 10.000 madres, 2013; E4), %s (registro danés, 1973 a 2005; E4), %s (consorcio internacional, 663 mujeres, 2017; '
             'E4), %s (74 estudios de padres, 2016; E2)  |  F · %s, p. 527' % (wo, wi, mu, pu, ca, w))
    h.panel(M0, T0, XF, T1, '826 mujeres con cribado positivo en el posparto, entrevistadas en casa (%s)' % wi)
    x0, x1 = M0 + 18, XF - 18
    W = x1 - x0

    def barra(y, segs, alto=44):
        x = x0
        for v, col, a, b in segs:
            xx = x + W * v / 100.
            h.caja(x + 1, y, xx - 1, y + alto, col, r=3)
            if v > 12:
                h.t(x + 12, y + 20, a, NEG, 13.4, BLANCO)
                h.t(x + 12, y + 36, b, REG, 11, BLANCO)
            x = xx
    h.t(x0, 190, 'Cuándo empezó el episodio', NEG, 12.6, CIRUELA)
    barra(200, [(26.5, CIRUELA, '26,5 %', 'antes del embarazo'), (33.4, VINO, '33,4 %', 'en el embarazo'), (40.1, OCRE, '40,1 %', 'después del parto')])
    xp = x0 + W * .599
    h.linea(xp, 194, xp, 258, TINTA, 1.6)
    h.t(xp, 271, 'parto', NEG, 11.4, TINTA, 'c')
    h.t(x0, 300, 'Qué diagnóstico tenían', NEG, 12.6, CIRUELA)
    barra(310, [(68.5, VINO, '68,5 %', 'trastorno depresivo unipolar'), (22.6, AZUL, '22,6 %', 'trastorno bipolar'), (5.6, SALVIA, '', ''), (1.2, GRIS, '', ''),
                (2.1, HUMO, '', '')])
    h.t(x1, 371, 'Ansiedad, 5,6 %; otros, 1,2 %; ninguno, 2,1 %', REG, 10.8, GRIS, 'd')
    h.t(x0, 371, 'Dos de cada tres unipolares tenían además un trastorno de ansiedad.', REG, 10.8, TINTA)
    h.linea(x0, 390, x1, 390)
    h.t(x0, 413, 'El riesgo de un primer contacto psiquiátrico culmina entre los días 10 y 19 tras el parto (%s)' % mu, NEG, 12.4, CIRUELA)
    _bosque(h, 220, 380, 450, 36, [('Ingreso', 'cualquier trastorno', 7.31, 5.44, 9.81, VINO), ('Consulta externa', 'cualquier trastorno', 2.67, 1.99, 3.59, OCRE)],
            .9, 11, (1, 2, 4, 8), 1)
    h.parrafo(x0, 550, W, 'Riesgo relativo frente a las mujeres que habían dado a luz 11 o 12 meses antes, en 630.373 madres primerizas. En los tres primeros meses ingresó una '
              'de cada mil. En los padres, el riesgo no aumentó tras el nacimiento.', REG, 11.2, 15.4, TINTA, 3)
    h.parrafo(x0, 598, W, 'La cifra de ingresos reúne todos los diagnósticos, incluidas las psicosis, y no mide solo la depresión.', REG, 11.2, 15.4, TINTA, 2)
    h.columna(XT, T0, M1, T1, [
        ('Cuántas', 'La prevalencia conjunta es del 11,9 %% (IC 95 %%: 11,4 a 12,5). Las escalas dan más que la entrevista, y los países de renta baja o media, más que '
         'los de renta alta (%s).' % wo),
        ('Qué dicen los manuales', 'La CIE-11 fija el puerperio en unas seis semanas y pide codificar aparte la depresión. Admite que sea la recurrencia de un trastorno '
         'previo (%s).' % w),
        ('No es uniforme', 'Un análisis halló cinco grupos según gravedad, ansiedad y anhedonia. Las dos últimas destacaron cuando el inicio era posterior al parto '
         '(%s).' % pu),
        ('También el padre', 'El 8,4 %% de los padres tuvo depresión entre el embarazo y el primer año. Varía con el método y con la depresión de la madre (%s).' % ca),
        ('Si hay bipolaridad', 'La depresión posparto bipolar y su tratamiento se exponen en el Atlas clínico-geométrico, pp. 480 y 481.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Un cribado positivo tras el parto no equivale a depresión unipolar de inicio posparto. Hay que preguntar cuándo empezó y qué '
         'hubo antes.'),
        ('Qué no demuestra', 'Límite', 'Que el 22,6 %% de las madres sea bipolar. La cifra es de mujeres con cribado positivo en un solo hospital de '
         'maternidad (%s).' % wi),
        ('Para la consulta', 'Orientación', 'Antes de recetar un antidepresivo, se pregunta por manía e hipomanía propias y familiares. El 19,3 % de las positivas tenía '
         'ideas de hacerse daño: se pregunta siempre.')])
    c.showPage()


def embarazo(c, n):
    co, yo, ba, su, gr, vi = (cita(x, n) for x in ('Cohen 2006', 'Yonkers 2011', 'Bayrampour 2020', 'Suarez 2022', 'Grigoriadis 2014', 'Vigod 2025'))
    h = Hoja(c, n, CAP, 'Dejar el antidepresivo en el embarazo: el riesgo depende de la historia',
             'Los dos estudios clásicos parecen contradecirse. Uno siguió a mujeres de centros especializados y el otro, a embarazadas de consultas de obstetricia. La '
             'gravedad previa puede explicar el desacuerdo.',
             'E · %s (201 mujeres, 2006; E4), %s (778 mujeres, 2011; E4), %s (metaanálisis, 2020; E2), %s (3.178.447 embarazos, 2022; E4), %s (metaanálisis, 2014; E2), %s '
             '(CANMAT perinatal; E1)' % (co, yo, ba, su, gr, vi))
    h.panel(M0, T0, XF, T1, 'Riesgo de recaída en el embarazo sin antidepresivo, frente a seguir con él')
    _bosque(h, 270, 320, 190, 32, [('Centros especializados', co + '; HR', 5.0, 2.8, 9.1, VINO), ('Consultas de obstetricia', yo + '; HR invertida', 1.14, .67, 1.96, GRIS),
                                   ('Metaanálisis, conjunto', ba + '; RR', 1.74, .97, 3.10, CIRUELA), ('Grave o recurrente', ba + '; RR', 2.30, 1.58, 3.35, CIRUELA),
                                   ('Leve o moderada', ba + '; RR', 1.59, .83, 3.04, CIRUELA)], .5, 10, (.5, 1, 2, 4, 8), 1)
    h.parrafo(M0 + 18, 372, XF - M0 - 36, 'En el primero recayó el 68 % de quienes lo dejaron y el 26 % de quienes siguieron. El segundo publica una HR de 0,88 (0,51 a 1,50) para '
              'quien toma el fármaco; aquí se da su inversa para que todas las filas se lean igual.', REG, 10.8, 14.6, TINTA, 3)
    h.linea(M0 + 18, 418, XF - 18, 418)
    h.t(M0 + 18, 438, 'Neurodesarrollo del hijo expuesto, comparado con hermanos no expuestos (%s; HR)' % su, NEG, 12.4, CIRUELA)
    _bosque(h, 270, 320, 460, 18.5, [('Cualquier trastorno', '', .97, .88, 1.06, SALVIA), ('Autismo', '', .86, .60, 1.23, GRIS), ('TDAH', '', .94, .81, 1.08, GRIS),
                                     ('Aprendizaje', '', .77, .42, 1.39, GRIS), ('Lenguaje', '', 1.01, .88, 1.16, GRIS), ('Coordinación', '', .79, .54, 1.17, GRIS),
                                     ('Discapacidad intelectual', '', 1.0, .45, 2.22, GRIS), ('Conducta', '', .95, .80, 1.12, GRIS)], .4, 2.5, (.5, 1, 2), 1)
    h.columna(XT, T0, M1, T1, [
        ('Quién recae', 'En la muestra de obstetricia, la recaída dependió de la historia y no del fármaco: con cuatro o más episodios, HR 1,97 (%s).' % yo),
        ('Hipertensión pulmonar', 'La exposición tardía a ISRS la aumenta (OR 2,50), y la temprana no. En términos absolutos son unos 3 casos más por cada mil nacidos '
         '(%s).' % gr),
        ('Adaptación neonatal', 'Hasta un 30 %% de los expuestos tiene síntomas transitorios, que suelen ceder en 2 o 3 días. El riesgo puede ser mayor con paroxetina, '
         'venlafaxina y fluoxetina (%s).' % vi),
        ('Qué fármaco', 'CANMAT sitúa en primera línea citalopram, escitalopram y sertralina. Paroxetina y tricíclicos quedan en la tercera (%s).' % vi),
        ('Valproato', 'Multiplica las malformaciones hasta por tres y los trastornos del desarrollo, por cuatro o cinco. No se recomienda en el embarazo (%s).' % vi)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'En la depresión grave o recurrente, dejar el tratamiento se asocia al doble de riesgo de recaer. En la leve no se demuestra '
         'ese aumento.'),
        ('Qué no demuestra', 'Límite', 'Nadie asignó al azar quién dejaba el fármaco. Y comparar hermanos corrige lo familiar compartido, pero no todo lo que cambia '
         'entre dos embarazos.'),
        ('Para la consulta', 'Orientación', 'Se decide antes de la concepción si se puede. Con episodios graves previos, se mantiene lo que funcionó; con episodio leve y '
         'remitido, cabe retirar despacio y con psicoterapia.')])
    c.showPage()


def posparto(c, n):
    me, ep, d1, d3, br, vi, em, fd = (cita(x, n) for x in ('Meltzer-Brody 2018', 'Epperson 2023', 'Deligiannidis 2021', 'Deligiannidis 2023', 'Brown 2021', 'Vigod 2025',
                                                           'EMA 2025', 'FDA 2025'))
    h = Hoja(c, n, CAP, 'Neuroesteroides en el posparto: efecto en días',
             'Brexanolona y zuranolona modulan el receptor GABA-A y mejoran la depresión posparto en pocos días. La primera perdió en 2025 su autorización en Estados Unidos, a petición del titular. '
             'Los ensayos las comparan con placebo y no con un ISRS.',
             'E · %s (dos ensayos, 246 mujeres, 2018; E3), %s (análisis conjunto, 2023; E4), %s (153 mujeres, 2021; E3), %s (196 mujeres, 2023; E3), %s (Cochrane, 11 ensayos, '
             '2021; E2), %s (CANMAT; E1)  |  F · %s, %s' % (me, ep, d1, d3, br, vi, em, fd))
    h.panel(M0, T0, XF, T1, 'Diferencia frente a placebo en la escala de Hamilton (puntos, IC del 95 %)')
    h.t(M0 + 18, 178, 'Fármaco y momento de la medida', MED, 10.4, GRIS)
    h.t(330, 178, 'fármaco', MED, 10.4, GRIS, 'd')
    h.t(392, 178, 'placebo', MED, 10.4, GRIS, 'd')
    filas = [('Brexanolona 60 µg/kg/h', '60 horas; Hamilton de 26 o más', -19.5, -14.0, -5.5, -8.8, -2.2, VINO), ('Brexanolona 90 µg/kg/h', '60 horas; Hamilton de 26 o más',
             -17.7, -14.0, -3.7, -6.9, -.5, VINO), ('Brexanolona 90 µg/kg/h', '60 horas; Hamilton de 20 a 25', -14.6, -12.1, -2.5, -4.5, -.5, VINO),
             ('Zuranolona 30 mg', 'día 15', -17.8, -13.6, -4.2, -6.9, -1.5, AZUL), ('Zuranolona 50 mg', 'día 15', -15.6, -11.6, -4.0, -6.3, -1.7, AZUL)]
    X = lambda v: 420 + 220 * (v + 10) / 11
    for q in (-10, -7.5, -5, -2.5, 0):
        h.linea(X(q), 186, X(q), 364, GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(X(q), 378, coma(q, 0 if q % 1 == 0 else 1), REG, 9.8, GRIS, 'c')
    for i, (nom, det, a, b, v, lo, hi, col) in enumerate(filas):
        y = 202 + i * 36
        h.t(M0 + 18, y + 1, nom, MED, 11.4, TINTA)
        h.t(M0 + 18, y + 14, det, REG, 10, GRIS)
        h.t(330, y + 5, coma(a), NEG, 11.6, col, 'd')
        h.t(392, y + 5, coma(b), REG, 11.6, GRIS, 'd')
        h.linea(X(lo), y, X(hi), y, col, 2.6)
        h.punto(X(v), y, 6.4, col)
        h.t(XF - 18, y + 4, '%s (%s a %s)' % (coma(v), coma(lo), coma(hi)), MED, 10.8, col, 'd')
    h.linea(M0 + 18, 394, XF - 18, 394)
    h.t(M0 + 18, 414, 'Remisión con zuranolona 30 mg, tomada 14 días (%s)' % d1, NEG, 12.4, CIRUELA)
    gx = lambda d: 84 + 300 * d / 45
    gy = lambda v: 588 - 146 * v / 60
    h.caja(gx(0), 430, gx(14), 588, mezcla(AZUL, .12))
    h.t(gx(7), 458, 'tratamiento', REG, 10, AZUL, 'c')
    for q in (0, 20, 40, 60):
        h.linea(gx(0), gy(q), gx(46), gy(q), GRIS if q == 0 else mezcla(HUMO, .5), .8)
        h.t(gx(0) - 6, gy(q) + 4, '%d %%' % q, REG, 9.8, GRIS, 'd')
    for serie, col, nom in (([(3, 19), (15, 45), (45, 53)], AZUL, 'Zuranolona'), ([(3, 5), (15, 23), (45, 30)], GRIS, 'Placebo')):
        for (a, b), (d, e) in zip(serie, serie[1:]):
            h.linea(gx(a), gy(b), gx(d), gy(e), col, 2.6)
        for a, b in serie:
            h.punto(gx(a), gy(b), 5.6, col)
            h.t(gx(a) + (4 if a > 3 else 0), gy(b) - 11, '%d' % b, NEG, 11.2, col, 'c')
        h.t(gx(30), gy(serie[1][1] + (serie[2][1] - serie[1][1]) / 2) + (20 if col == GRIS else 18), nom, NEG, 11.4, col, 'c')
    for d in (3, 15, 45):
        h.t(gx(d), 603, 'día %d' % d, REG, 10, GRIS, 'c')
    h.t(424, 414, 'Los ISRS frente a placebo (%s)' % br, NEG, 12.4, CIRUELA)
    _pal(h, 560, 100, 60, 444, 'Respuesta con ISRS', 55, SALVIA)
    _pal(h, 560, 100, 60, 470, 'con placebo', 43, GRIS)
    _pal(h, 560, 100, 60, 506, 'Remisión con ISRS', 42, SALVIA)
    _pal(h, 560, 100, 60, 532, 'con placebo', 27, GRIS)
    h.parrafo(424, 562, 328, 'RR de respuesta, 1,27 (0,97 a 1,66), y de remisión, 1,54 (0,99 a 2,41). Son pocos ensayos y la certeza es baja o muy baja.', REG, 10.8, 14.6,
              TINTA, 4)
    h.columna(XT, T0, M1, T1, [
        ('Rapidez', 'Con brexanolona, la mitad de las mujeres había respondido a las 24 horas, frente a 36 con placebo. A las 60 horas la respuesta fue del 81,4 y del '
         '67,3 %% (%s).' % ep),
        ('Situación legal', 'La FDA retiró la autorización de la brexanolona a petición de su titular, con efecto el 14 de abril de 2025 (%s). La Unión Europea '
         'autorizó la zuranolona el 17 de septiembre de 2025: 50 mg al día durante 14 días (%s).' % (fd, em)),
        ('Para quién', 'CANMAT las sitúa para los cuadros de inicio en el tercer trimestre o en las cuatro semanas posteriores al parto. Los datos sobre lactancia son '
         'insuficientes (%s).' % vi),
        ('Lo que molesta', 'La zuranolona causa somnolencia, mareo y sedación (%s). Con brexanolona hubo un caso grave de alteración de la conciencia con síncope (%s).' % (d3, me)),
        ('Mecanismo', 'La alopregnanolona cambia bruscamente en torno al parto. Ambos fármacos actúan sobre el receptor GABA-A en un sitio distinto del de las benzodiacepinas. Es una explicación '
         'mecanicista (%s).' % d1)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'Los neuroesteroides superan al placebo hacia el tercer día, y la ventaja de la zuranolona se mantiene cuatro semanas después de la '
         'última dosis.'),
        ('Qué no demuestra', 'Límite', 'Que sean mejores que un ISRS. El placebo ya redujo entre 12 y 14 puntos, y ningún ensayo de la figura siguió a las mujeres más '
         'de 45 días.'),
        ('Para la consulta', 'Orientación', 'La sertralina sigue siendo un comienzo razonable si se da el pecho. La rapidez pesa cuando la madre está grave y no puede '
         'esperar semanas; con riesgo inminente, se ingresa.')])
    c.showPage()


def perimenopausia(c, n):
    ba, bo, fr, sc, so, go, li, mk = (cita(x, n) for x in ('Badawy 2024', 'Bromberger 2011', 'Freeman 2006', 'Schmidt 2000', 'Soares 2001', 'Gordon 2018', 'Li 2026',
                                                          'Maki 2018'))
    h = Hoja(c, n, CAP, 'Perimenopausia: una ventana de riesgo que el estradiol alivia poco',
             'El riesgo de depresión sube al acercarse la menopausia. Los primeros ensayos con estradiol dieron resultados llamativos en muestras pequeñas; el metaanálisis de '
             '2026 los deja en un efecto pequeño.',
             'E · %s (17 cohortes, 2024; E2), %s (SWAN, 221 mujeres, 10 años; E4), %s (cohorte, 8 años; E4), %s (34 mujeres, 2000; E3), %s (50 mujeres, 2001; E3), %s (172 mujeres, '
             '2018; E3), %s (12 ensayos, 2026; E2), %s (panel de expertos, 2018; E1)' % (ba, bo, fr, sc, so, go, li, mk))
    h.panel(M0, T0, XF, T1, 'Riesgo de depresión frente a la premenopausia (razón de posibilidades)')
    _bosque(h, 270, 320, 192, 33, [('Perimenopausia, conjunto', ba, 1.40, 1.21, 1.61, CIRUELA), ('Perimenopausia, depresión mayor', bo, 1.98, 1.00, 3.92, VINO),
                                   ('Transición, trastorno depresivo', fr + '; sin depresión previa', 2.50, 1.25, 5.02, VINO),
                                   ('Transición, síntomas', fr + '; sin depresión previa', 4.29, 2.39, 7.72, OCRE),
                                   ('Posmenopausia, depresión mayor', bo, 3.86, 1.36, 10.92, VINO)], .8, 12, (1, 2, 4, 8), 1)
    h.parrafo(M0 + 18, 378, XF - M0 - 36, 'El metaanálisis no halló un aumento significativo tras la menopausia. La cohorte SWAN sí, sobre todo en los primeros años, con intervalos muy '
              'anchos.', REG, 10.8, 14.6, TINTA, 2)
    h.linea(M0 + 18, 408, XF - 18, 408)
    h.t(M0 + 18, 428, 'Ensayos con estradiol', NEG, 12.4, CIRUELA)
    for i, (nom, det, a, b, inv) in enumerate([('Respuesta total o parcial, 3 semanas', sc + '; 34 mujeres', 80, 22, 0), ('Remisión a las 12 semanas', so + '; 50 mujeres', 68, 20, 0),
                                               ('Aparición de síntomas en 12 meses', go + '; 172 mujeres, con progesterona', 17.3, 32.3, 1)]):
        y = 462 + i * 46
        x0, an = 270, 420
        h.t(x0 - 14, y, nom, MED, 11.2, TINTA, 'd')
        h.t(x0 - 14, y + 14, det, REG, 9.8, GRIS, 'd')
        h.linea(x0, y + 3, x0 + an, y + 3, mezcla(HUMO, .5), .8)
        h.linea(x0 + an * a / 100, y + 3, x0 + an * b / 100, y + 3, mezcla(SALVIA, .5), 5)
        for v, col in ((a, SALVIA), (b, GRIS)):
            h.punto(x0 + an * v / 100, y + 3, 7.4, col)
            h.t(x0 + an * v / 100, y - 10, '%s %%' % (coma(v) if v % 1 else v), NEG, 11.4, col, 'c')
    for q in (0, 25, 50, 75, 100):
        h.t(270 + 420 * q / 100, 580, '%d %%' % q, REG, 9.8, GRIS, 'c')
    h.punto(270, 605, 5.5, SALVIA)
    h.t(282, 609, 'estradiol', MED, 11, SALVIA)
    h.punto(356, 605, 5.5, GRIS)
    h.t(368, 609, 'placebo', MED, 11, GRIS)
    h.t(XF - 18, 609, 'En las dos primeras filas conviene más; en la tercera, menos', REG, 10.4, GRIS, 'd')
    h.columna(XT, T0, M1, T1, [
        ('A menudo no es la primera', 'La mayoría de las mujeres con un episodio mayor en la perimenopausia ya había tenido otro (%s). En SWAN, el antecedente multiplicó el riesgo '
         'por 2,8, casi tanto como un acontecimiento muy penoso (%s).' % (mk, bo)),
        ('Nivel o variación', 'En SWAN, el riesgo no dependió de las concentraciones hormonales (%s). En otra cohorte se asoció a la variabilidad del estradiol (%s). Una respuesta '
         'anómala al cambio las haría compatibles: %s.' % (bo, fr, p('premenstrual'))),
        ('Cuánto alivia', 'En los ensayos con placebo, la terapia hormonal redujo los síntomas con una DME de −0,23, de certeza limitada (%s).' % li),
        ('Para prevenir', 'La ventaja se limitó a la transición temprana. No se vio en la tardía (%s).' % go)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La transición a la menopausia aumenta el riesgo de depresión, también en mujeres que nunca la habían tenido. El aumento medio es '
         'moderado.'),
        ('Qué se discute', 'E2 y E3', 'Si el estradiol es un antidepresivo. Los ensayos favorables suman 84 mujeres, y solo 26 de las 50 del segundo tenían depresión '
         'mayor (%s).' % so),
        ('Para la consulta', 'Orientación', 'Antidepresivo o psicoterapia como en cualquier otra edad. El estradiol se valora con ginecología cuando hay sofocos o insomnio, y '
         'como complemento.')])
    c.showPage()


def sintesis9(c, n):
    r = _r(n)
    sintesis(c, n, CAP + '  ·  SÍNTESIS', 'Sexo y vida reproductiva: importa el cambio, y también la historia',
             'Pubertad, ciclo, embarazo, parto y menopausia concentran riesgo. En cada etapa enferma una minoría, y casi siempre la historia previa ayuda a saber quién.',
             'Las transiciones hormonales revelan en algunas mujeres una vulnerabilidad al cambio, y no una depresión de otra clase. Por eso se pregunta por la relación con cada '
             'etapa y por la bipolaridad, y se trata según la gravedad y los episodios anteriores.', [
        ('Establecido', [
            ('La depresión mayor es casi dos veces más frecuente en mujeres. La diferencia es máxima entre los 13 y los 15 años, con una OR de 3,02.',
             'Empírica · E2 · %s · %s' % (r('Salk 2017'), p('diferencia'))),
            ('En el trastorno disfórico premenstrual las hormonas son normales y la respuesta a su cambio no lo es.', 'Respaldada por ensayo · E3 · %s · %s' % (
                r('Schmidt 1998', 'Schmidt 2017'), p('premenstrual'))),
            ('Los ISRS alivian los síntomas premenstruales, más en pauta continua que en fase lútea.', 'Respaldada por ensayo · E2 · %s · %s' % (
                r('Jespersen 2024'), p('premenstrual'))),
            ('La depresión perinatal afecta al 11,9 % de las mujeres. Seis de cada diez cuadros detectados tras el parto habían empezado antes.', 'Empírica · E2 y E4 · %s · %s' % (
                r('Woody 2017', 'Wisner 2013'), p('perinatal'))),
            ('En la depresión grave o recurrente, dejar el antidepresivo en el embarazo se asocia al doble de recaídas.', 'Empírica · E2 · %s · %s' % (
                r('Bayrampour 2020'), p('embarazo'))),
            ('Brexanolona y zuranolona superan al placebo en días en la depresión posparto.', 'Respaldada por ensayo · E3 · %s · %s' % (
                r('Meltzer-Brody 2018', 'Deligiannidis 2023'), p('posparto')))]),
        ('En discusión', [
            ('Si la diferencia entre sexos depende de lo que se pregunta. Con ira, consumo y conductas de riesgo, las cifras se igualan.', 'E4 · %s · %s' % (
                r('Martin 2013'), p('diferencia'))),
            ('Si la anticoncepción hormonal deprime. En Dinamarca se asoció a más antidepresivos, sobre todo en adolescentes, sin prueba de causa.', 'E4 · %s · %s' % (
                r('Skovlund 2016'), p('diferencia'))),
            ('Si dejar el antidepresivo en el embarazo empeora a todas. No se demostró en los cuadros leves ni en consultas de obstetricia.', 'E2 y E4 · %s · %s' % (
                r('Bayrampour 2020', 'Yonkers 2011'), p('embarazo'))),
            ('Cuánto riesgo queda tras la menopausia. La cohorte SWAN lo halla y el metaanálisis no.', 'E4 frente a E2 · %s frente a %s · %s' % (
                r('Bromberger 2011'), r('Badawy 2024'), p('perimenopausia'))),
            ('Si el estradiol trata la depresión. Los ensayos pequeños dicen que sí; el conjunto, que poco.', 'E3 y E2 · %s y %s · %s' % (
                r('Soares 2001'), r('Li 2026'), p('perimenopausia')))]),
        ('Abierto', [
            ('Si los neuroesteroides superan a un ISRS. Los ensayos revisados los comparan con placebo.', 'E3 · %s · %s' % (
                r('Deligiannidis 2021', 'Deligiannidis 2023'), p('posparto'))),
            ('Qué ocurre después de los 45 días de zuranolona y cuándo repetirla.', 'E3 · %s · %s' % (r('Deligiannidis 2023'), p('posparto'))),
            ('Cuánto mejora un ISRS la depresión posparto. La certeza es baja o muy baja.', 'E2 · %s · %s' % (r('Brown 2021'), p('posparto'))),
            ('Cuántas mujeres tienen un trastorno disfórico confirmado. La cifra baja del 7,7 al 3,2 % al exigir el diario.', 'E2 · %s · %s' % (
                r('Reilly 2024'), p('premenstrual'))),
            ('Si el sexo debe guiar la elección del antidepresivo. Hay una señal en la depresión crónica, de un ensayo del año 2000.', 'E3 · %s · %s' % (
                r('Kornstein 2000'), p('diferencia')))])],
             'Resumen de las %s' % p('diferencia', 'premenstrual', 'perinatal', 'embarazo', 'posparto', 'perimenopausia'))
