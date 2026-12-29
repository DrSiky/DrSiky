"""Capítulo 10, edades de la vida: inicio en la niñez y la adolescencia, tratamiento en jóvenes, conducta suicida y edad, inicio tardío y
depresión vascular, frontera con la demencia y tratamiento en mayores.

A texto completo: Solmi 2022, Hetrick 2021, Stone 2009, Aizenstein 2016, Lenze 2023, Coupland 2011, Hegeman 2012 y Banerjee 2011. El resto se cita por su resumen."""
import math

from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)
from laminas_mixta import _pal
from laminas_reproductiva import _bosque, coma
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 10  ·  EDADES DE LA VIDA'


def _par(h, y, nom, a, b, x0, an, tope, ca=VINO, cb=GRIS, nx=232):
    """Fila de dos puntos unidos: a, grupo de interés; b, comparación."""
    X = lambda v: x0 + an * v / tope
    h.t(nx, y + 4, nom, MED, 11.4, TINTA, 'd')
    h.linea(X(min(a, b)), y, X(max(a, b)), y, mezcla(HUMO, .6), 3)
    for v, col, s in ((b, cb, -1 if b < a else 1), (a, ca, 1 if a > b else -1)):
        h.punto(X(v), y, 6.6, col)
        h.t(X(v) + 11 * s, y + 4, coma(v), NEG, 11.2, col, 'i' if s > 0 else 'd')


def inicio(c, n):
    so, sh, ri, wa, wn, ge, co = (cita(x, n) for x in ('Solmi 2022', 'Shorey 2022', 'Rice 2019', 'Weissman 1999a', 'Weissman 1999b', 'Geller 2001', 'Copeland 2009'))
    h = Hoja(c, n, CAP, 'Pocas depresiones empiezan en la niñez, y no todas siguen siendo depresión',
             'El 3 % de los trastornos depresivos comienza antes de los catorce años y la mitad, antes de los treinta. La depresión del adolescente anuncia la del adulto; '
             'la del niño tiene un pronóstico más diverso.',
             'E · %s (192 estudios, 2022; E2), %s (72 estudios, 2022; E2), %s (2019; E4), %s y %s (seguimiento a 10–15 años, 1999; E4), %s (seguimiento a la vida adulta, '
             '2001; E4), %s (Great Smoky Mountains, 2009; E4)' % (so, sh, ri, wa, wn, ge, co))
    h.panel(M0, T0, XF, T1, 'Proporción acumulada que ya ha enfermado a cada edad (%s)' % so)
    x0, x1, ya, yb = 104, 730, 184, 382
    X = lambda e: x0 + (x1 - x0) * (e - 5) / 45.
    Y = lambda v: yb - (yb - ya) * v / 80.
    for q in (0, 20, 40, 60, 80):
        h.linea(x0, Y(q), x1, Y(q), GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(x0 - 8, Y(q) + 4, '%d %%' % q, REG, 10, GRIS, 'd')
    for e in (10, 14, 18, 25, 30, 44):
        h.t(X(e), yb + 17, str(e), REG, 10.4, GRIS, 'c')
    h.t(x1, yb + 34, 'edad en años', REG, 10.4, GRIS, 'd')
    for pts, col in ([[(14, 38.1), (18, 51.8), (25, 73.3)], AZUL], [[(14, 3.1), (18, 13.2), (21, 25), (25, 36.9), (30, 50), (44, 75)], VINO]):
        for a, b in zip(pts, pts[1:]):
            h.linea(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), mezcla(col, .6), 2.6)
        for e, v in pts:
            h.punto(X(e), Y(v), 6.2, col)
            h.t(X(e) + (10 if col == VINO else -10), Y(v) + (-6 if v == 3.1 else 16 if col == VINO else -6), coma(v, 1 if v % 1 else 0), NEG, 11.2, col, 'i' if col == VINO else 'd')
    h.t(X(26), Y(74), 'Trastornos de ansiedad', NEG, 11.6, AZUL)
    h.t(X(37), Y(54), 'Trastornos depresivos', NEG, 11.6, VINO)
    h.linea(M0 + 18, 432, XF - 18, 432)
    h.t(M0 + 18, 452, 'Qué hay en la vida adulta: porcentaje de antiguos pacientes y de controles', NEG, 12.4, CIRUELA)
    h.t(M0 + 18, 474, 'Depresión en la adolescencia (%s)' % wa, NEG, 11.2, VINO)
    _par(h, 494, 'Episodio depresivo mayor', 63, 31, 250, 440, 70)
    h.t(M0 + 18, 520, 'Depresión antes de la pubertad (%s)' % ge, NEG, 11.2, VINO)
    for i, (s, a, b) in enumerate([('Trastorno depresivo mayor', 36.1, 14.3), ('Trastorno bipolar, cualquiera', 48.6, 7.1), ('Consumo de sustancias', 30.6, 10.7),
                                   ('Conducta suicida', 22.2, 3.6)]):
        _par(h, 540 + i * 19, s, a, b, 250, 440, 70)
    h.punto(560, 470, 5, VINO)
    h.t(570, 474, 'con depresión', REG, 10.4, GRIS)
    h.punto(658, 470, 5, GRIS)
    h.t(668, 474, 'controles', REG, 10.4, GRIS)
    h.t(XF - 18, 621, 'Las dos muestras son clínicas.', REG, 9.8, GRIS, 'd')
    h.columna(XT, T0, M1, T1, [
        ('Cuántos adolescentes', 'La prevalencia puntual del trastorno depresivo mayor es del 8 %% y la de síntomas elevados, del 34 %%. La segunda subió del 24 al 37 %% '
         'entre la década de 2001 y la de 2011 (%s).' % sh),
        ('Otra presentación', 'En el adolescente destacan los cambios de apetito y peso, la falta de energía y el insomnio. En el adulto son más frecuentes la '
         'anhedonia y los problemas de concentración (%s).' % ri),
        ('Un riesgo grave', 'De 73 adolescentes deprimidos, el 7,7 %% murió por suicidio en 10 a 15 años. El riesgo de un primer intento fue cinco veces el de los '
         'controles (%s).' % wa),
        ('La continuidad, revisada', 'En población general, la depresión adolescente dejó de predecir la adulta al descontar la ansiedad, el consumo y la conducta '
         'oposicionista (%s).' % co),
        ('La bipolaridad', 'El riesgo de los hijos de padres bipolares y unipolares se expone en el Atlas clínico-geométrico, pp. 429 a 431.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La ansiedad precede a la depresión en la cronología de la vida. La mediana de inicio de los trastornos depresivos son los 30 '
         'años, con la mitad central entre 21 y 44.'),
        ('Qué se discute', 'E4', 'Si la depresión infantil anuncia bipolaridad. En un seguimiento la predijo la manía de padres o abuelos (%s). Otro halló también más riesgo, sin continuidad '
         'clara de la depresión (%s).' % (ge, wn)),
        ('Para la consulta', 'Orientación', 'En un niño deprimido se preguntan los antecedentes familiares de manía. En un adolescente se exploran además ansiedad, '
         'consumo y escuela.')])
    c.showPage()


def jovenes(c, n):
    ta, he, zh, ci, br = (cita(x, n) for x in ('March 2004', 'Hetrick 2021', 'Zhou 2020', 'Cipriani 2016', 'Bridge 2007'))
    h = Hoja(c, n, CAP, 'Tratar a niños y adolescentes: el fármaco ayuda, pero menos de lo que se cree',
             'La fluoxetina es el antidepresivo con mejor respaldo por debajo de los dieciocho años. Aun así, su ventaja media sobre el placebo es de unos tres puntos '
             'en una escala que va de 17 a 113.',
             'E · %s (TADS, 439 adolescentes, 2004; E3), %s (Cochrane, metaanálisis en red, 2021; E2), %s (71 ensayos, 9.510 participantes, 2020; E2), %s (34 ensayos, 2016; '
             'E2), %s (27 ensayos, 2007; E2)' % (ta, he, zh, ci, br))
    h.panel(M0, T0, XF, T1, 'Respuesta a las doce semanas en el ensayo TADS (%s)' % ta)
    x0, an = 300, 340
    X = lambda v: x0 + an * v / 100.
    for q in (0, 25, 50, 75, 100):
        h.linea(X(q), 182, X(q), 318, mezcla(HUMO, .5), .7)
        h.t(X(q), 332, '%d %%' % q, REG, 9.8, GRIS, 'c')
    for i, (s, v, a, b, col) in enumerate([('Fluoxetina y terapia cognitiva', 71, 62, 80, CIRUELA), ('Fluoxetina', 60.6, 51, 70, VINO),
                                           ('Terapia cognitivo-conductual', 43.2, 34, 52, AZUL), ('Placebo', 34.8, 26, 44, GRIS)]):
        y = 200 + i * 34
        h.t(x0 - 14, y + 4, s, MED, 11.6, TINTA, 'd')
        h.caja(X(0), y - 10, X(v), y + 10, mezcla(col, .75), r=3)
        h.linea(X(a), y, X(b), y, TINTA, 1.6)
        h.t(XF - 18, y + 4, '%s %% (%d a %d)' % (coma(v, 1 if v % 1 else 0), a, b), MED, 11, col, 'd')
    h.linea(M0 + 18, 346, XF - 18, 346)
    h.t(M0 + 18, 366, 'Diferencia media frente a placebo en la escala CDRS-R, de 17 a 113 puntos (%s)' % he, NEG, 12.4, CIRUELA)
    _bosque(h, 170, 400, 392, 25, [
        ('Sertralina', '', -3.51, -6.99, -.04, SALVIA), ('Fluoxetina', '', -2.84, -4.12, -1.56, SALVIA), ('Duloxetina', '', -2.70, -5.03, -.37, SALVIA),
        ('Escitalopram', '', -2.62, -5.29, .04, GRIS), ('Paroxetina', '', -1.43, -3.90, 1.04, GRIS), ('Vilazodona', '', -.84, -3.03, 1.35, GRIS),
        ('Desvenlafaxina', '', -.07, -3.51, 3.36, GRIS), ('Vortioxetina', '', .60, -2.52, 3.72, GRIS)], -8, 4, (-8, -4, 0, 4), 0, log=False)
    h.t(170, 616, 'a favor del fármaco, a la izquierda del cero', REG, 10.2, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Un efecto pequeño', 'Los autores de la revisión Cochrane consideran que la mayoría de los fármacos nuevos reducen los síntomas de un modo pequeño y poco '
         'importante frente a placebo (%s).' % he),
        ('Dos redes, dos matices', 'En 2016, solo la fluoxetina superó al placebo, con DME de −0,51 y un intervalo que casi toca el cero (%s). En 2021 lo hicieron también '
         'sertralina y duloxetina.' % ci),
        ('La combinación', 'Fluoxetina con terapia cognitiva superó a la terapia sola (DME −0,78), y no a la fluoxetina sola (−0,22; IC 95 %%: −0,86 a 0,42) (%s).' % zh),
        ('Antes de los doce años', 'En los menores de 12 años con depresión mayor, solo la fluoxetina mostró beneficio frente a placebo (%s).' % br),
        ('Cuántos deben tratarse', 'Uno de cada diez jóvenes con depresión mayor responde gracias al antidepresivo (NNT 10). La diferencia de respuesta es del 11,0 %% '
         '(%s).' % br)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2 y E3', 'La fluoxetina supera al placebo en jóvenes. En el TADS, la terapia cognitiva sola no se distinguió con claridad de él a las '
         'doce semanas.'),
        ('Qué no demuestra', 'Límite', 'Que un fármaco sea mejor que otro. La red combina ensayos muy distintos y excluye a menudo a los jóvenes con riesgo suicida.'),
        ('Para la consulta', 'Orientación', 'En la depresión leve se empieza por psicoterapia y seguimiento. En la moderada o grave, fluoxetina con psicoterapia y '
         'visitas frecuentes el primer mes.')])
    c.showPage()


def suicidioedad(c, n):
    st, ha, br, he, ta = (cita(x, n) for x in ('Stone 2009', 'Hammad 2006', 'Bridge 2007', 'Hetrick 2021', 'March 2004'))
    h = Hoja(c, n, CAP, 'El mismo fármaco y dos riesgos: la conducta suicida depende de la edad',
             'En los ensayos, el antidepresivo aumentó las ideas y conductas suicidas de los más jóvenes y las redujo en los mayores. El cruce se sitúa en torno a los '
             'veinticinco años.',
             'E · %s (FDA, 372 ensayos, 99.231 adultos, 2009; E2), %s (FDA, 24 ensayos, 4.582 menores, 2006; E2), %s (27 ensayos, 2007; E2), %s (Cochrane, 2021; E2), '
             '%s (TADS, 2004; E3)' % (st, ha, br, he, ta))
    h.panel(M0, T0, XF, T1, 'Ideación o conducta suicida con antidepresivo frente a placebo, por edad')
    x0, x1, ya, yb = 110, 740, 186, 424
    lo, hi = math.log(.05), math.log(5)
    Y = lambda v: yb - (yb - ya) * (math.log(v) - lo) / (hi - lo)
    h.caja(x0 - 10, Y(5), x1, Y(1), mezcla(VINO, .06))
    h.caja(x0 - 10, Y(1), x1, Y(.05), mezcla(SALVIA, .07))
    for q in (.1, .25, .5, 1, 2, 4):
        h.linea(x0 - 10, Y(q), x1, Y(q), GRIS if q == 1 else mezcla(HUMO, .5), 1.3 if q == 1 else .7)
        h.t(x0 - 16, Y(q) + 4, coma(q, 2 if q == .25 else 1 if q < 1 else 0), REG, 10, GRIS, 'd')
    dat = [('<18', 1.95, 1.28, 2.98, '+20', VINO), ('18–24', 1.62, .97, 2.71, '+5,3', VINO), ('25–34', .76, .53, 1.08, '−1,6', SALVIA), ('35–44', .78, .53, 1.14, '−1,3', SALVIA),
           ('45–54', .94, .60, 1.46, '−0,6', SALVIA), ('55–64', .62, .30, 1.27, '−1,9', SALVIA), ('65–74', .53, .22, 1.33, '−3,9', SALVIA), ('75 o más', .22, .06, .79, '−12,4', SALVIA)]
    ps = (x1 - x0) / 8.
    h.linea(x0 + ps, Y(5), x0 + ps, yb + 54, GRIS, 1, (3, 3))
    for i, (e, v, a, b, rd, col) in enumerate(dat):
        x = x0 + (i + .45) * ps
        h.linea(x, Y(a), x, Y(b), col, 2.6)
        h.punto(x, Y(v), 7.4, col)
        h.t(x + 11, Y(v) + (17 if v == .94 else 4), coma(v, 2), NEG, 11.8, col)
        h.t(x, yb + 18, e, NEG, 11.6, TINTA, 'c')
        h.t(x, yb + 46, rd, NEG, 13, col, 'c')
    h.t(x1 - 6, Y(2) - 7, 'más riesgo con el fármaco', MED, 10.6, VINO, 'd')
    h.t(x0 + ps + 10, Y(.05) - 7, 'menos riesgo con el fármaco', MED, 10.6, SALVIA)
    h.t(M0 + 18, yb + 64, 'Edad y, debajo, casos de más o de menos por cada mil tratados. Menores: riesgo relativo (%s). Adultos: OR (%s). Barras, IC del 95 %%.' % (ha, st),
        REG, 10.4, GRIS)
    h.linea(M0 + 18, 502, XF - 18, 502)
    h.t(M0 + 18, 522, 'Solo conducta: preparación, intento o suicidio (%s)' % st, NEG, 12.4, CIRUELA)
    _bosque(h, 190, 400, 545, 20, [('Menos de 25', '', 2.30, 1.04, 5.09, VINO), ('De 25 a 64', '', 1.03, .68, 1.58, GRIS), ('65 o más', '', .06, .01, .58, SALVIA)],
            .01, 6, (.1, 1, 5), 1)
    h.columna(XT, T0, M1, T1, [
        ('En los menores', 'Los ISRS en depresión mayor dieron un riesgo relativo de 1,66 (IC 95 %%: 1,02 a 2,68). No hubo ningún suicidio en los 24 ensayos (%s).' % ha),
        ('Otra lectura', 'Un metaanálisis posterior y más amplio halló una diferencia absoluta del 0,7 %%, es decir, un caso por cada 143 tratados, frente a uno que '
         'responde por cada 10 (%s).' % br),
        ('Por fármaco', 'La estimación más alta es la de venlafaxina, con OR 13,84 y un intervalo de 1,79 a 106,90. La de fluoxetina es 1,27 (0,87 a 1,86) (%s).' % he),
        ('En los adultos', 'La razón baja un 2,6 % por cada año de edad. Hubo ocho suicidios entre casi cien mil participantes, demasiado pocos para '
         'comparar.'),
        ('El riesgo de partida', 'En el TADS, el 29 %% de los adolescentes tenía ideas suicidas antes de empezar. No murió ninguno (%s).' % ta)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2', 'El efecto cambia de signo con la edad. El aumento en los jóvenes es real en los ensayos y se cuenta en unos pocos casos por cien o '
         'por mil.'),
        ('Qué no demuestra', 'Límite', 'Que los antidepresivos aumenten el suicidio consumado en jóvenes. Los ensayos registran ideas y conductas notificadas, en pocas semanas.'),
        ('Para la consulta', 'Orientación', 'Por debajo de 25 años se avisa del riesgo, se acuerda con la familia a quién llamar y se ve al paciente en la primera '
         'semana.')])
    c.showPage()


def vascular(c, n):
    a7, ai, hr, hg, a0, a1 = (cita(x, n) for x in ('Alexopoulos 1997', 'Aizenstein 2016', 'Herrmann 2008', 'Hegeman 2012', 'Alexopoulos 2000', 'Alexopoulos 2011'))
    h = Hoja(c, n, CAP, 'Depresión de inicio tardío: la hipótesis vascular, treinta años después',
             'Una depresión que aparece por primera vez a los setenta años hace pensar en el cerebro. La enfermedad de pequeño vaso puede facilitarla, aunque nadie ha '
             'fijado todavía los criterios de esa forma.',
             'H · %s (propuesta, 1997; E6)  |  E · %s (consenso y actualización, 2016; E6), %s (30 estudios de resonancia, 2008; E2), %s (11 estudios, 2012; E2), %s (58 '
             'pacientes, 2000; E3), %s (ensayo, 221 pacientes, 2011; E3)' % (a7, ai, hr, hg, a0, a1))
    h.panel(M0, T0, XF, T1, 'La cadena que propone la hipótesis y lo que sostiene cada eslabón')
    w, g = 156, 21
    for i, (tit, s, ev, col) in enumerate([
            ('Vaso', 'Hipertensión, diabetes y edad dañan los vasos pequeños del cerebro', 'Empírica', AZUL),
            ('Sustancia blanca', 'Lesiones frecuentes en el inicio tardío: OR mayor de 4 frente al temprano (%s)' % hr, 'Empírica · E2', AZUL),
            ('Circuito', 'Las lesiones interrumpen los sistemas prefrontales o las vías que los modulan (%s)' % a7, 'Mecanicista', OCRE),
            ('Clínica', 'Lentitud, apatía y disfunción ejecutiva, con mayor discapacidad (%s)' % ai, 'Consenso · E6', VINO)]):
        x = M0 + 18 + i * (w + g)
        h.caja(x, 184, x + w, 320, mezcla(col, .10), col, 1.2, 7)
        h.t(x + 12, 206, tit, NEG, 13, col)
        h.parrafo(x + 12, 226, w - 22, s, REG, 11.2, 15.2, TINTA, 5)
        h.t(x + 12, 311, ev, MED, 10, col)
        if i < 3:
            h.linea(x + w + 3, 252, x + w + g - 4, 252, GRIS, 1.8)
            h.linea(x + w + g - 9, 247, x + w + g - 3, 252, GRIS, 1.8)
            h.linea(x + w + g - 9, 257, x + w + g - 3, 252, GRIS, 1.8)
    h.t(M0 + 18, 348, 'Rasgos que se le atribuyen, frente a los de la depresión no vascular del mayor (%s)' % ai, NEG, 12.4, CIRUELA)
    xa, xb, xc = M0 + 18, 214, 498
    h.t(xb, 370, 'Vascular', NEG, 11.6, VINO)
    h.t(xc, 370, 'No vascular', NEG, 11.6, GRIS)
    y = 378
    for a, b, d in [('Edad de comienzo', '65 años o más', 'entre 50 y 60 años'), ('Familia', 'sin antecedentes', 'antecedentes ocasionales'),
                    ('Síntomas', 'falta de energía y de iniciativa, poca conciencia', 'tristeza, criterios del DSM completos'),
                    ('Cognición', 'función ejecutiva y velocidad reducidas', 'fluidez verbal reducida'),
                    ('Suicidio', 'relación no aclarada', 'más conducta suicida'),
                    ('Factores vasculares', 'más frecuentes', 'iguales o menos frecuentes'),
                    ('Evolución', 'fluctuante, con más riesgo de demencia', 'riesgo menor o similar'),
                    ('Tratamiento', 'más resistencia y peor resultado', 'igual o mejor; el consenso lo deja en duda')]:
        h.linea(xa, y, XF - 18, y)
        h.t(xa, y + 19, a, MED, 11.4, CIRUELA)
        h.t(xb, y + 19, b, REG, 11.4, TINTA, maxw=xc - xb - 8)
        h.t(xc, y + 19, d, REG, 11.4, GRIS, maxw=XF - 18 - xc)
        y += 28.6
    h.t(xa, y + 11, 'La tabla resume descripciones de grupo. Ningún rasgo aislado permite el diagnóstico.', REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('De dónde viene', 'En 1997 se propuso que la enfermedad cerebrovascular puede predisponer, precipitar o perpetuar algunas depresiones del mayor. '
         'Era una hipótesis para generar estudios (%s).' % a7),
        ('Dónde está hoy', 'No figura en los manuales y carece de criterios aceptados. El consenso reserva el nombre para la patología vascular con afectación cerebral '
         'evidente (%s).' % ai),
        ('Cómo se presenta a esa edad', 'Los mayores muestran más agitación, hipocondría y síntomas somáticos, y menos culpa que los jóvenes (%s).' % hg),
        ('El signo que predice', 'La disfunción ejecutiva se asoció a recaída y a síntomas residuales. La mala memoria no lo hizo (%s).' % a0),
        ('Una terapia a medida', 'En mayores con depresión y disfunción ejecutiva, la terapia de resolución de problemas redujo más la discapacidad que la de apoyo '
         '(%s).' % a1)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'El inicio tardío y las lesiones de sustancia blanca van juntos. La intensidad de las lesiones es 0,7 a 0,8 desviaciones típicas '
         'mayor que en el inicio temprano.'),
        ('Qué no demuestra', 'Límite', 'La causa. La relación puede ir en los dos sentidos, porque la depresión se asocia también a más enfermedad vascular posterior '
         '(%s).' % ai),
        ('Para la consulta', 'Orientación', 'Ante una primera depresión tardía se mide la tensión, se explora la función ejecutiva y se pregunta a la familia por la '
         'iniciativa perdida.')])
    c.showPage()


def demencia(c, n):
    di, si, el, ba, du = (cita(x, n) for x in ('Diniz 2013', 'Singh-Manoux 2017', 'Elser 2023', 'Banerjee 2011', 'Dudas 2018'))
    h = Hoja(c, n, CAP, 'Depresión y demencia: factor de riesgo, primer síntoma o ambas cosas',
             'Quien ha tenido depresión sufre más demencia después. El desacuerdo está en el tiempo: una cohorte británica la entiende como pródromo y un registro danés '
             'encuentra el riesgo ya décadas antes.',
             'E · %s (23 cohortes, 2013; E2), %s (Whitehall II, 10.189 personas, 2017; E4), %s (registro danés, 1,4 millones, 2023; E4), %s (HTA-SADD, 326 pacientes, 2011; '
             'E3), %s (Cochrane, 10 estudios, 2018; E2)' % (di, si, el, ba, du))
    h.panel(M0, T0, XF, T1, 'Riesgo de demencia con depresión, según cuándo se mide')
    x0, an = 330, 280
    h.t(M0 + 18, 188, 'Depresión en la vejez (%s; RR)' % di, NEG, 11.8, CIRUELA)
    grupos = [
        (206, [('Cualquier demencia', '', 1.85, 1.67, 2.04, CIRUELA), ('Enfermedad de Alzheimer', '', 1.65, 1.42, 1.92, CIRUELA),
               ('Demencia vascular', '', 2.52, 1.77, 3.59, CIRUELA)]),
        (298, [('Síntomas 11 años antes, de media', '', 1.72, 1.21, 2.44, AZUL), ('Síntomas 27 años antes, de media', '', 1.21, .95, 1.54, GRIS),
               ('Recurrentes al final del periodo', '', 1.67, 1.11, 2.49, AZUL), ('Recurrentes solo al principio', '', 1.02, .72, 1.44, GRIS)]),
        (412, [('Todas las edades', '', 2.41, 2.35, 2.47, VINO), ('Diagnóstico a los 18–44 años', '', 3.08, 2.64, 3.58, VINO),
               ('Diagnóstico a los 45–59 años', '', 2.95, 2.75, 3.17, VINO), ('Diagnóstico a los 60 o más', '', 2.31, 2.25, 2.38, VINO),
               ('Pasados 20 a 39 años', '', 1.79, 1.58, 2.04, VINO)])]
    h.t(M0 + 18, 280, 'Whitehall II (%s; HR)' % si, NEG, 11.8, AZUL)
    h.t(M0 + 18, 394, 'Registro danés (%s; HR)' % el, NEG, 11.8, VINO)
    X = lambda v: x0 + an * (math.log(v) - math.log(.6)) / (math.log(4) - math.log(.6))
    for q in (1, 2, 3):
        h.linea(X(q), 196, X(q), 510, GRIS if q == 1 else mezcla(HUMO, .5), 1.1 if q == 1 else .7)
    for y, fl in grupos:
        _bosque(h, x0, an, y, 22, fl, .6, 4, (), 1)
    for q in (1, 2, 3):
        h.t(X(q), 526, str(q), REG, 9.8, GRIS, 'c')
    h.linea(M0 + 18, 538, XF - 18, 538)
    h.t(M0 + 18, 558, 'Antidepresivo cuando ya hay demencia (%s): remisión del 40,0 %% y del 21,7 %% con placebo' % du, NEG, 12.4, CIRUELA)
    _bosque(h, 330, 260, 580, 22, [('Síntomas (DME)', '', -.10, -.26, .06, GRIS)], -.6, .6, (-.5, 0, .5), 0, log=False, base=590)
    h.columna(XT, T0, M1, T1, [
        ('El argumento del pródromo', 'En Whitehall II, los síntomas de quienes iban a tener demencia se separaron de los demás once años antes del diagnóstico y la distancia '
         'creció nueve veces hasta él (%s).' % si),
        ('El argumento contrario', 'En Dinamarca, la depresión diagnosticada antes de los 45 años se asoció a un riesgo tres veces mayor, y el exceso persistía pasados 20 a 39 años. Fue '
         'mayor en hombres (HR 2,98) que en mujeres (2,21) (%s).' % el),
        ('Por qué difieren', 'Una mide síntomas con un cuestionario en funcionarios. La otra, diagnósticos hospitalarios, es decir, casos más graves.'),
        ('En la demencia', 'Ni sertralina ni mirtazapina superaron al placebo a las 13 semanas, y dieron más efectos adversos: 43 y 41 % frente a 26 % '
         '(BA).'.replace('BA', ba)),
        ('Demencia y manía', 'El llamado tipo VI y la manía en la demencia figuran en el Atlas clínico-geométrico, pp. 222 y 373.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La asociación es constante y mayor con la demencia vascular. Una parte de las depresiones tardías puede ser el comienzo de una '
         'demencia.'),
        ('Qué no demuestra', 'Límite', 'Que tratar la depresión evite la demencia. Ninguno de estos trabajos asignó un tratamiento para comprobarlo.'),
        ('Para la consulta', 'Orientación', 'Una primera depresión después de los 60 años justifica una exploración cognitiva al remitir y otra al año. En la demencia, el fármaco '
         'no es el primer paso.')])
    c.showPage()


def mayores(c, n):
    l3, l5, re, ko, te, cp = (cita(x, n) for x in ('Lenze 2023', 'Lenze 2015', 'Reynolds 2006', 'Kok 2012', 'Tedeschini 2011', 'Coupland 2011'))
    h = Hoja(c, n, CAP, 'Tratar al mayor: responde, recae sin tratamiento y puede caerse con él',
             'El antidepresivo es eficaz en la vejez y su mantenimiento previene recaídas. Cuando dos fármacos fracasan, añadir uno nuevo consigue la remisión en menos de '
             'uno de cada tres.',
             'E · %s (OPTIMUM, 742 pacientes, 2023; E3), %s (181 pacientes, 2015; E3), %s (116 pacientes, 2006; E3), %s (51 ensayos, 2012; E2), %s (74 ensayos, 2011; E2), %s '
             '(60.746 pacientes, 2011; E4)' % (l3, l5, re, ko, te, cp))
    h.panel(M0, T0, XF, T1, 'OPTIMUM: 60 años o más y al menos dos fracasos previos (%s)' % l3)
    h.t(M0 + 18, 188, 'Paso 1, unas diez semanas, 619 pacientes', NEG, 12, CIRUELA)
    h.t(396, 188, 'Remisión', MED, 11, GRIS)
    h.t(XF - 18, 188, 'Caídas por paciente', MED, 11, GRIS, 'd')

    def fila(y, s, z, v, cai, col):
        h.t(276, y + 2, s, MED, 11.8, TINTA, 'd')
        h.t(276, y + 15, z, REG, 10, GRIS, 'd')
        h.caja(290, y - 11, 290 + 330, y + 13, mezcla(HUMO, .18), r=3)
        h.caja(290, y - 11, 290 + 3.3 * v, y + 13, col, r=3)
        h.t(290 + 3.3 * v + 8, y + 6, coma(v) + ' %', NEG, 13, col)
        if cai:
            h.t(XF - 40, y + 7, coma(cai, 2), NEG, 15, VINO if cai > .5 else TINTA, 'd')
    for i, f in enumerate([('Añadir aripiprazol', '211 pacientes', 28.9, .33, CIRUELA), ('Añadir bupropión', '206 pacientes', 28.2, .55, VINO),
                           ('Cambiar a bupropión', '202 pacientes', 19.3, .38, OCRE)]):
        fila(212 + i * 36, *f)
    h.t(M0 + 18, 330, 'Paso 2, 248 pacientes', NEG, 12, CIRUELA)
    for i, f in enumerate([('Añadir litio', '127 pacientes', 18.9, 0, AZUL), ('Cambiar a nortriptilina', '121 pacientes', 21.5, 0, SALVIA)]):
        fila(354 + i * 36, *f)
    h.linea(M0 + 18, 420, XF - 18, 420)
    h.t(M0 + 18, 440, 'Recurrencia en dos años, a partir de los 70 (%s)' % re, NEG, 12.4, CIRUELA)
    for i, (s, v, col) in enumerate([('Paroxetina y psicoterapia', 35, SALVIA), ('Paroxetina y visitas', 37, SALVIA), ('Placebo y psicoterapia', 68, GRIS),
                                     ('Placebo y visitas', 58, GRIS)]):
        _pal(h, 226, 120, 80, 468 + i * 26, s, v, col)
    h.t(M0 + 18, 580, 'RR con placebo, 2,4 (1,4 a 4,2);', REG, 10.8, GRIS)
    h.t(M0 + 18, 595, 'NNT 4 (2,3 a 10,9).', REG, 10.8, GRIS)
    h.t(414, 440, 'Riesgo frente a no tomar antidepresivo (%s; HR)' % cp, NEG, 12.4, CIRUELA)
    for i, (s, a, b, d) in enumerate([('', 'ISRS', '', ''), ('Caídas', '1,66', '1,58 a 1,73', '3,46 y 5,67 %'), ('Hiponatremia', '1,52', '1,33 a 1,75', '0,29 y 0,44 %'),
                                      ('', 'Otros antidepresivos', '', ''), ('Mortalidad', '1,66', '1,56 a 1,77', '7,04 y 11,43 %'),
                                      ('Autolesión', '5,16', '3,90 a 6,83', '0,25 y 1,30 %')]):
        y = 464 + i * 24
        if not s:
            h.t(414, y, a, NEG, 11.2, VINO)
            if not i:
                h.t(XF - 18, y, 'al año, sin y con fármaco', REG, 10.2, GRIS, 'd')
            continue
        h.t(424, y, s, MED, 11.4, TINTA)
        h.t(536, y, a, NEG, 12.2, CIRUELA, 'd')
        h.t(544, y, '(%s)' % b, REG, 10.8, GRIS)
        h.t(XF - 18, y, d, MED, 11, TINTA, 'd')
    h.t(414, 612, '«Otros» son sobre todo mirtazapina y venlafaxina.', REG, 10.2, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Eficacia', 'Hacen falta unos 7 tratamientos para una respuesta y 14 para una remisión. No hubo diferencias entre clases '
         '(%s).' % ko),
        ('Pasados los 65', 'Los ensayos con 55 años o más muestran eficacia. Al exigir 65 o más, la ventaja sobre el placebo dejó de ser significativa '
         '(%s).' % te),
        ('Aripiprazol', 'Tras fracasar venlafaxina, remitió el 44 %% frente al 29 %% con placebo. Causó acatisia en el 26 %% y parkinsonismo en el 17 %% (%s).' % l5),
        ('Bienestar', 'Era el objetivo principal de OPTIMUM. Añadir aripiprazol superó en 2,79 puntos (0,56 a 5,02) al cambio a bupropión; añadir bupropión, no '
         '(%s).' % l3),
        ('Cómo leer los riesgos', 'La cohorte británica es observacional. Quien recibe mirtazapina o venlafaxina puede estar ya más grave (%s).' % cp)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'Añadir bupropión produjo más caídas que añadir aripiprazol: la razón a favor de este fue 0,59 (0,38 a 0,92), con remisiones '
         'similares.'),
        ('Qué no demuestra', 'Límite', 'Que un segundo paso sea mejor que otro. Entre litio y nortriptilina, la diferencia de bienestar fue de 0,99 puntos (−1,92 a 3,91).'),
        ('Para la consulta', 'Orientación', 'Se pregunta por caídas en cada visita y se mide el sodio al empezar un ISRS. Si remite, se '
         'mantiene el fármaco.')])
    fr = tuple(cita(x, n) for x in ('Kellner 2016b', 'Jelovac 2025b'))
    h.franja('Tras la electroconvulsiva', 'En 120 pacientes de 60 años o más en remisión, añadir sesiones de continuación al fármaco dejó la escala de Hamilton 4,2 puntos más baja a los seis meses (IC 95 %: 1,6 a 6,9) ({0}). En cuatro ensayos con 254 pacientes redujo las recaídas (RR 0,57; 0,37 a 0,88) ({1}).'.format(*fr),
             'Respaldada por ensayo · E2 y E3', '{0} (PRIDE, 2016; E3), {1} (2025; E2)'.format(*fr))
    c.showPage()


def sintesis10(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 10  ·  SÍNTESIS', 'Edades de la vida: la edad cambia el síntoma, el riesgo y el sentido',
             'Los criterios son los mismos a los diez años que a los ochenta. No lo son la presentación, la respuesta al tratamiento ni lo que la depresión puede '
             'anunciar.',
             'La depresión del adolescente obliga a pensar en lo que vendrá, y la que empieza en la vejez, en el estado del cerebro. En ambos extremos el fármaco ayuda menos '
             'de lo que se espera y exige vigilancia: de la conducta suicida en el joven, y de las caídas y el sodio en el mayor.',
             [('Establecido', [
                 ('La mitad de los trastornos depresivos empieza antes de los 30 años, y solo el 3 % antes de los 14. La ansiedad suele precederlos.', 'E2 · ' + r('Solmi 2022')),
                 ('La fluoxetina supera al placebo en jóvenes, con un efecto medio pequeño.', 'E2 · ' + r('Hetrick 2021', 'Cipriani 2016')),
                 ('El antidepresivo aumenta la ideación y la conducta suicidas en menores de 25 años y las reduce a partir de los 65.', 'E2 · ' + r('Stone 2009', 'Hammad 2006')),
                 ('El inicio tardío se asocia a más lesiones de sustancia blanca que el temprano.', 'E2 · ' + r('Herrmann 2008')),
                 ('La depresión en la vejez se asocia a casi el doble de riesgo de demencia.', 'E2 · ' + r('Diniz 2013')),
                 ('Mantener el antidepresivo pasados los 70 años reduce las recurrencias.', 'E3 · ' + r('Reynolds 2006'))]),
              ('En discusión', [
                  ('Si la depresión infantil continúa como depresión, como bipolaridad o como otros trastornos.', 'E4 · ' + r('Geller 2001', 'Weissman 1999b', 'Copeland 2009')),
                  ('Si la depresión es causa o pródromo de la demencia. Los dos grandes seguimientos llegan a respuestas distintas.', 'E4 · ' + r('Singh-Manoux 2017', 'Elser 2023')),
                  ('Si el antidepresivo sirve en la demencia. Los síntomas apenas cambian, aunque la remisión puede ser más frecuente.', 'E2 · ' + r('Dudas 2018', 'Banerjee 2011')),
                  ('Si el efecto se conserva pasados los 65 años.', 'E2 · ' + r('Tedeschini 2011', 'Kok 2012')),
                  ('Si la depresión vascular es una entidad. Carece de criterios aceptados.', 'E6 · ' + r('Aizenstein 2016')),
                  ('Si la combinación de fluoxetina y terapia cognitiva aventaja a la fluoxetina sola en jóvenes.', 'E2 y E3 · ' + r('Zhou 2020', 'March 2004'))]),
              ('Abierto', [
                  ('Tratar la depresión para prevenir la demencia no se ha ensayado en estas fuentes.', 'E4 · ' + r('Elser 2023')),
                  ('Los ensayos pediátricos no permiten medir el suicidio consumado.', 'E2 · ' + r('Hammad 2006')),
                  ('Falta una guía de elección tras dos fracasos en el mayor. El segundo paso logró la remisión en uno de cada cinco.', 'E3 · ' + r('Lenze 2023')),
                  ('Se desconoce por qué han aumentado los síntomas depresivos en adolescentes desde 2011.', 'E2 · ' + r('Shorey 2022')),
                  ('La disfunción ejecutiva predice recaída, pero no guía aún la elección del fármaco.', 'E3 · ' + r('Alexopoulos 2000', 'Alexopoulos 2011')),
                 ('Los jóvenes con ideas suicidas, autolesiones u otros trastornos quedaron casi fuera de los ensayos.', 'E2 · ' + r('Hetrick 2021'))])],
             'Resumen de las %s' % p('inicio', 'jovenes', 'suicidioedad', 'vascular', 'demencia', 'mayores'))
