"""Capítulo 15, cómo leer la evidencia: magnitud, publicación, escalas, gravedad, distribución, dosis, STAR*D, mantenimiento, retirada y desprescripción.

Leídos a texto completo: Cipriani 2018, Stone 2022, Pigott 2023, Furukawa 2018b, Leichsenring 2022, Hengartner 2020, Turner 2022 (de él proceden los datos de los treinta ensayos nuevos y los tamaños del efecto de las dos épocas) y CANMAT 2024.
El resto se cita por su resumen. El recuento de los 74 ensayos antiguos sigue el resumen de Turner 2008."""
import math
from consulta import consulta
from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO, REG, MED, NEG)
from laminas_reproductiva import _bosque, coma
from laminas_curso import _ejes
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 15  ·  CÓMO LEER LA EVIDENCIA'


def magnitud(c, n):
    ci, mu, ca = (cita(x, n) for x in ('Cipriani 2018', 'Munkholm 2019', 'Lam 2024'))
    h = Hoja(c, n, CAP, 'Los veintiún antidepresivos superan al placebo, y ninguno por mucho',
             'Es la mayor comparación publicada. Demuestra que hay efecto, que es pequeño de media y que las diferencias entre fármacos son menores que sus márgenes de error.',
             'E · %s (metaanálisis en red, 522 ensayos, 116.477 pacientes, 2018; E2), %s (reanálisis del anterior, 2019; E2), %s (CANMAT, 2024; E1)' % (ci, mu, ca))
    h.panel(M0, T0, XF, T1, 'Respuesta a las ocho semanas frente a placebo: razón de posibilidades e intervalo creíble del 95 %% (%s)' % ci)
    dat = [('Amitriptilina', 2.13, 1.89, 2.41), ('Mirtazapina', 1.89, 1.64, 2.20), ('Duloxetina', 1.85, 1.66, 2.07), ('Venlafaxina', 1.78, 1.61, 1.96),
           ('Paroxetina', 1.75, 1.61, 1.90), ('Milnaciprán', 1.74, 1.37, 2.23), ('Fluvoxamina', 1.69, 1.41, 2.02), ('Escitalopram', 1.68, 1.50, 1.87),
           ('Nefazodona', 1.67, 1.32, 2.12), ('Sertralina', 1.67, 1.49, 1.87), ('Vortioxetina', 1.66, 1.45, 1.92), ('Agomelatina', 1.65, 1.44, 1.88),
           ('Vilazodona', 1.60, 1.28, 2.00), ('Levomilnaciprán', 1.59, 1.24, 2.05), ('Bupropión', 1.58, 1.35, 1.86), ('Fluoxetina', 1.52, 1.40, 1.66),
           ('Citalopram', 1.52, 1.33, 1.74), ('Trazodona', 1.51, 1.25, 1.83), ('Clomipramina', 1.49, 1.21, 1.85), ('Desvenlafaxina', 1.49, 1.24, 1.79),
           ('Reboxetina', 1.37, 1.16, 1.63)]
    mejor = {'Agomelatina', 'Amitriptilina', 'Escitalopram', 'Mirtazapina', 'Paroxetina', 'Venlafaxina', 'Vortioxetina'}
    peor = {'Fluoxetina', 'Fluvoxamina', 'Reboxetina', 'Trazodona'}
    _bosque(h, 170, 440, 196, 18.6, [(a, None, v, x, y, SALVIA if a in mejor else (VINO if a in peor else mezcla(CIRUELA, .7))) for a, v, x, y in dat],
            .9, 2.6, (1, 1.5, 2, 2.5), 1)
    for x, col, s in [(M0 + 24, SALVIA, 'más eficaces frente a otros fármacos'), (300, VINO, 'menos eficaces frente a otros fármacos'), (560, mezcla(CIRUELA, .7), 'sin diferencia clara')]:
        h.punto(x, 613, 5.6, col)
        h.t(x + 12, 617, s, MED, 10.8, TINTA)
    h.columna(XT, T0, M1, T1, [
        ('Lo que mide', 'Responder es reducir los síntomas a la mitad. La razón no dice cuántos se curan ni cuánto dura.'),
        ('El tamaño', 'En puntuación, la diferencia media fue de 0,30 desviaciones estándar. En la escala de Hamilton equivale a unos dos puntos (%s, %s).' % (ci, mu)),
        ('El abandono', 'Solo agomelatina (0,84) y fluoxetina (0,88) se abandonaron menos que el placebo. La clomipramina, más (1,30).'),
        ('El mismo dato, otra lectura', 'Un grupo danés rehízo el análisis y halló 1,97 puntos. Por el riesgo de sesgo consideró muy baja la certeza y dejó abierta la '
         'eficacia (%s).' % mu),
        ('Qué hacen las guías', 'CANMAT ofrece diecisiete fármacos de primera línea y calcula ventajas de cinco a diez puntos porcentuales para ocho de ellos (%s).' % ca)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'Los antidepresivos ayudan más que el placebo en la depresión mayor aguda del adulto. La diferencia media es pequeña.'),
        ('Qué no demuestra', 'Límite', 'Que valga para cualquier depresión. Se excluyeron la psicótica, la resistente y la acompañada de enfermedad médica grave, y no se analizó la '
         'melancolía por separado.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Leucht 2012',))
    h.franja('Frente a otros fármacos', 'Se reunieron 94 metaanálisis de 48 fármacos para enfermedades médicas y 33 de 16 fármacos para trastornos psiquiátricos. En general, los psiquiátricos no fueron menos eficaces ({0}). La comparación es solo cualitativa, porque enfermedades, desenlaces y duraciones difieren.'.format(*fr),
             'Respaldada por ensayo · E2', '{0} (127 metaanálisis, 2012; E2)'.format(*fr))
    c.showPage()


def publicacion(c, n):
    t8, t2, mu = (cita(x, n) for x in ('Turner 2008', 'Turner 2022', 'Munkholm 2019'))
    h = Hoja(c, n, CAP, 'Lo que no se publicó',
             'Los informes de la agencia estadounidense permiten ver los ensayos completos. La mitad no había salido bien, y casi ninguno de esos llegó a las revistas como tal.',
             'E · %s (74 ensayos de 12 fármacos aprobados entre 1987 y 2002, 12.564 pacientes, 2008; E2), %s (30 ensayos de 4 fármacos aprobados entre 2008 y 2013, 13.747 '
             'pacientes, 2022; E2), %s (2019; E2)' % (t8, t2, mu))
    h.panel(M0, T0, XF, T1, 'Cada cuadro es un ensayo registrado en la FDA, según su resultado y su publicación')
    GP, GN, SP, NP = SALVIA, AZUL, OCRE, mezcla(HUMO, .45)

    def bloque(y0, tit, sub, filas):
        h.t(M0 + 18, y0, tit, NEG, 13, CIRUELA)
        h.t(M0 + 18, y0 + 17, sub, REG, 10.8, GRIS)
        for i, (lab, partes) in enumerate(filas):
            y = y0 + 32 + i * 62
            h.t(150, y + 17, lab[0], MED, 11.6, TINTA, 'd')
            h.t(150, y + 32, lab[1], REG, 10.6, GRIS, 'd')
            k = 0
            for v, col in partes:
                for _ in range(v):
                    x, yy = 164 + (k % 19) * 30, y + (k // 19) * 26
                    h.caja(x, yy, x + 26, yy + 22, col, r=3)
                    k += 1
    bloque(192, 'Fármacos aprobados entre 1987 y 2002', '74 ensayos (%s)' % t8,
           [(('Positivos', '38 ensayos'), [(37, GP), (1, NP)]), (('No positivos', '36 ensayos'), [(3, GN), (11, SP), (22, NP)])])
    h.linea(M0 + 18, 354, XF - 18, 354)
    bloque(376, 'Fármacos aprobados entre 2008 y 2013', '30 ensayos (%s)' % t2,
           [(('Positivos', '15 ensayos'), [(15, GP)]), (('No positivos', '15 ensayos'), [(7, GN), (2, SP), (6, NP)])])
    for x, col, s in [(M0 + 18, GP, 'publicado como positivo'), (224, GN, 'publicado como negativo'), (416, SP, 'negativo contado como positivo'), (632, NP, 'no publicado')]:
        h.caja(x, 526, x + 16, 540, col, r=2)
        h.t(x + 23, 538, s, MED, 10.8, TINTA)
    h.linea(M0 + 18, 554, XF - 18, 554)
    h.t(M0 + 18, 577, 'Tamaño medio del efecto', NEG, 12.4, CIRUELA)
    for i, (s, f, r) in enumerate([('primera época', '0,31', '0,41'), ('segunda época', '0,24', '0,29')]):
        x = 222 + i * 280
        h.t(x, 577, s, NEG, 11.6, TINTA)
        h.t(x, 604, f, NEG, 21, AZUL)
        h.t(x + 46, 603, 'según la FDA', MED, 10.8, GRIS)
        h.t(x + 134, 604, r, NEG, 21, VINO)
        h.t(x + 180, 603, 'en revistas', MED, 10.8, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Lo que veía el médico', 'Quien leía las revistas creía que el 94 %% de los ensayos eran positivos. Según la agencia lo era el 51 %% (%s).' % t8),
        ('Cómo se infló', 'El efecto aparente creció un 32 % de media, entre el 11 y el 69 % según el fármaco. Los autores no pueden separar cuánto se debe a que no se envió el artículo y cuánto a que '
         'no se aceptó.'),
        ('Ha mejorado', 'La publicación transparente de los ensayos negativos pasó del 11 al 47 %% (%s). Sigue siendo menos de la mitad.' % t2),
        ('También cambian los datos', 'En 12 de 19 ensayos comparables, los datos usados en la gran red no coincidían con los del informe original (%s).' % mu),
        ('Qué queda en pie', 'El efecto sobrevive a la corrección. Baja, pero no desaparece.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La literatura publicada exageró la eficacia de los antidepresivos. Los ensayos negativos se ocultaron o se presentaron como positivos.'),
        ('Qué no demuestra', 'Límite', 'Que los fármacos no funcionen. Tampoco que el sesgo sea exclusivo de ellos.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Driessen 2015',))
    h.franja('También en la psicoterapia', 'De 55 ensayos financiados por los institutos de salud de Estados Unidos, 13 no se publicaron. Al sumar los datos recuperados, el efecto frente a los controles bajó de 0,52 a 0,39 desviaciones, una cuarta parte menos ({0}).'.format(*fr),
             'Empírica · E2', '{0} (55 ensayos, 2015; E2)'.format(*fr))
    c.showPage()


def hamilton(c, n):
    he, le, hi, mu, fr = (cita(x, n) for x in ('Hengartner 2022', 'Leucht 2013', 'Hieronymus 2016', 'Munkholm 2019', 'Fried 2017'))
    h = Hoja(c, n, CAP, 'Dos puntos en la escala de Hamilton',
             'La diferencia media con el placebo está por debajo de lo que un paciente nota. El mismo fármaco parece mejor o peor según qué parte de la escala se mire.',
             'E · %s (análisis de la diferencia mínima importante, 2022; E6), %s (43 ensayos, 7.131 pacientes, 2013; E4), %s (18 ensayos, 6.669 pacientes, 2016; E4), %s (2019; E2), %s '
             '(2017; E4)' % (he, le, hi, mu, fr))
    h.panel(M0, T0, XF, T1, 'Lo que separa al fármaco del placebo y lo que haría falta para notarlo (puntos de la HDRS-17)')
    X = lambda v: 80 + v * 78
    h.linea(X(0), 268, X(8.4), 268, GRIS, 1.2)
    for q in range(9):
        h.linea(X(q), 263, X(q), 273, GRIS, 1)
        h.t(X(q), 291, str(q), REG, 11, GRIS, 'c')
    h.caja(X(3), 226, X(8), 260, mezcla(SALVIA, .3), r=4)
    h.caja(X(3), 226, X(5), 260, mezcla(SALVIA, .85), r=4)
    h.t(X(4), 247, 'estimación más fiable', NEG, 11.2, BLANCO, 'c')
    h.t(X(6.5), 247, 'intervalo de las estimaciones', MED, 11.2, TINTA, 'c')
    h.t(X(3), 216, 'Diferencia mínima importante (%s)' % he, NEG, 12, SALVIA)
    h.punto(X(1.97), 268, 9, VINO)
    h.t(X(1.97), 232, '1,97', NEG, 21, VINO, 'c')
    h.t(X(1.97), 250, 'media (%s)' % mu, MED, 10.8, VINO, 'c')
    h.linea(M0 + 18, 310, XF - 18, 310)
    h.t(M0 + 18, 332, 'Comparaciones que no separaron el ISRS del placebo, de 32 (%s)' % hi, NEG, 12.4, CIRUELA)
    for i, (s, v, tx) in enumerate([('Suma de los 17 ítems', 18, '18 de 32'), ('Solo el ánimo deprimido', 3, '3 de 32')]):
        y = 350 + i * 38
        h.t(206, y + 17, s, MED, 11.6, TINTA, 'd')
        for k in range(32):
            h.caja(218 + k * 14.2, y, 218 + k * 14.2 + 11.6, y + 24, VINO if k < v else mezcla(SALVIA, .45), r=2)
        h.t(XF - 18, y + 17, tx, NEG, 13, VINO, 'd')
    h.linea(M0 + 18, 436, XF - 18, 436)
    h.t(M0 + 18, 458, 'Traducción clínica del cambio (%s)' % le, NEG, 12.4, CIRUELA)
    for i, (a, b, col) in enumerate([('50 a 60 % menos', '«mucho mejor»', mezcla(SALVIA, .6)), ('75 a 85 % menos', '«muchísimo mejor»', SALVIA), ('6 a 8 puntos', '«en el límite de la enfermedad»', mezcla(OCRE, .8)),
                                      ('menos de 5 puntos', '«normal, sin enfermedad»', SALVIA)]):
        x, y = M0 + 18 + (i % 2) * 356, 474 + (i // 2) * 52
        h.caja(x, y, x + 136, y + 38, col, r=5)
        h.t(x + 68, y + 24, a, NEG, 11.8, TINTA if i in (0, 2) else BLANCO, 'c')
        h.t(x + 148, y + 24, b, MED, 12, TINTA)
    h.parrafo(M0 + 18, 592, XF - M0 - 36, 'Las equivalencias salen de comparar la escala con la impresión del clínico. La remisión habitual, siete puntos o menos, cae en el límite entre las dos '
              'últimas y admite síntomas.', REG, 11, 15.4, GRIS, 2)
    h.columna(XT, T0, M1, T1, [
        ('Una media de extremos', 'Dos puntos de diferencia media no significan que cada paciente gane dos puntos. Unos ganan muchos y otros ninguno (%s).' % p('trimodal')),
        ('El argumento escéptico', 'Ningún promedio alcanza el umbral, ni en la escala de Hamilton ni en la MADRS o el inventario de Beck. La relevancia clínica queda en duda (%s).' % he),
        ('El argumento contrario', 'La suma mezcla ánimo con sueño, apetito o digestión, que los propios fármacos alteran. Con el ánimo solo, 29 de 32 comparaciones favorecieron al '
         'ISRS (%s).' % hi),
        ('Lo que ambos comparten', 'Las escalas miden cosas distintas y cambiar de escala cambia el resultado (%s; %s).' % (fr, p('escalas'))),
        ('Una cautela', 'El umbral se calcula sobre el cambio de una persona y se aplica a la diferencia entre dos grupos. No son la misma cantidad.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'El beneficio medio no alcanza el umbral propuesto, y el efecto sobre el ánimo es más constante que el efecto sobre la suma.'),
        ('Qué se discute', 'E6 frente a E4', 'Si un promedio bajo el umbral vuelve inútil un tratamiento. Los autores citados llegan a conclusiones opuestas con datos parecidos.'),
        consulta(h)])
    c.showPage()


def gravedadini(c, n):
    ki, fo, fu, hi, st = (cita(x, n) for x in ('Kirsch 2008', 'Fournier 2010', 'Furukawa 2018b', 'Hieronymus 2019', 'Stone 2022'))
    h = Hoja(c, n, CAP, '¿Solo sirven en la depresión grave?',
             'Dos análisis dijeron que sí e influyeron en las guías. Los siguientes, con datos de cada paciente, encuentran una pendiente muy suave o ninguna.',
             'E · %s (ensayos remitidos a la FDA de 4 fármacos, 2008; E2), %s (6 ensayos, 718 pacientes, 2010; E2), %s (6 ensayos japoneses, 2.464, 2018; E2), %s (28 ensayos de ISRS, 8.262, 2019; '
             'E4), %s (232 ensayos, 73.388, 2022; E2)' % (ki, fo, fu, hi, st))
    h.panel(M0, T0, XF, T1, 'Ventaja del fármaco sobre el placebo según la gravedad inicial (%s; puntos de la HDRS-17)' % st)
    x0, x1, ya, yb = 92, 742, 190, 384
    X = lambda v: x0 + (x1 - x0) * (v - 14) / 18
    Y = lambda v: yb - (yb - ya) * v / 5
    h.caja(x0, Y(5), x1, Y(3), mezcla(SALVIA, .16))
    h.t(x1 - 10, Y(4.45), 'diferencia mínima importante propuesta: 3 a 5 puntos', MED, 11, SALVIA, 'd')
    for q in range(6):
        h.linea(x0, Y(q), x1, Y(q), GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(x0 - 9, Y(q) + 4, str(q), REG, 10.2, GRIS, 'd')
    for q in (16, 20, 24, 28, 32):
        h.t(X(q), yb + 17, str(q), REG, 10.4, GRIS, 'c')
    h.t(x1, yb + 34, 'puntuación al empezar', REG, 10.4, GRIS, 'd')
    h.linea(X(16), Y(1.1), X(29.6), Y(2.5), VINO, 3.4)
    for a, v in [(16, 1.1), (29.6, 2.5)]:
        h.punto(X(a), Y(v), 8, VINO)
        h.t(X(a), Y(v) - 16, coma(v), NEG, 15, VINO, 'c')
    h.t(X(16), Y(1.1) + 24, 'percentil 5', REG, 10.4, GRIS, 'c')
    h.t(X(29.6), Y(2.5) + 24, 'percentil 95', REG, 10.4, GRIS, 'c')
    h.linea(M0 + 18, 432, XF - 18, 432)
    h.t(M0 + 18, 454, 'Cinco análisis de la misma pregunta', NEG, 12.4, CIRUELA)
    for i, (k, d, s, col) in enumerate([
            (ki, 'medias de ensayo', 'crece, porque los más graves responden menos al placebo', VINO), (fo, '718 pacientes', 'crece, y solo supera el umbral desde 25 puntos', VINO),
            (fu, '2.464 pacientes', 'no cambia: interacción de −0,04 (−0,16 a 0,08)', SALVIA), (hi, '8.262 pacientes', 'no cambia en el ánimo; crece en la suma total', OCRE),
            (st, '73.388 pacientes', 'crece poco: 0,09 puntos por cada punto de gravedad', OCRE)]):
        y = 480 + i * 29
        h.punto(M0 + 26, y - 4, 6, col)
        h.t(M0 + 42, y, k, NEG, 11.6, TINTA)
        h.t(142, y, d, REG, 11.2, GRIS)
        h.t(268, y, s, MED, 11.8, TINTA)
    h.columna(XT, T0, M1, T1, [
        ('De dónde viene la regla', 'En 2010 se estimó que por debajo de 23 puntos el efecto era menor de 0,20 desviaciones estándar, y que cruzaba el umbral a partir de 25 (%s).' % fo),
        ('Por qué puede engañar', 'Una persona con depresión leve no puntúa en síntomas como la agitación o el adelgazamiento, y por eso no puede mejorar en ellos. En el ánimo, los ISRS ayudaron igual a leves y '
         'graves (%s).' % hi),
        ('Cuánta diferencia hay', 'Entre los más leves y los más graves de los ensayos, la ventaja pasa de 1,1 a 2,5 puntos (%s).' % st),
        ('Quién falta', 'Las depresiones subumbrales no están en estos datos. Allí el beneficio es más dudoso (%s).' % p('bajoumbral'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La gravedad inicial influye poco. No existe un punto de la escala por debajo del cual el fármaco deje de actuar de golpe.'),
        ('Qué no demuestra', 'Límite', 'Que haya que medicar la depresión leve. Un efecto relativo igual se traduce en menos beneficio cuando mucha gente mejora sola.'),
        consulta(h)])
    c.showPage()


def trimodal(c, n):
    st = cita('Stone 2022', n)
    h = Hoja(c, n, CAP, 'Detrás del promedio hay tres grupos',
             'Con datos de 73.388 personas, la respuesta no se reparte alrededor de una media. Uno de cada siete obtiene una mejoría grande que no habría tenido con placebo.',
             'E · %s (datos individuales de 232 ensayos remitidos a la FDA entre 1979 y 2016; E2). Las curvas se han trazado con las medias, las desviaciones y las proporciones publicadas' % st)
    h.panel(M0, T0, XF, T1, 'Mejoría en la HDRS-17 al final del ensayo: modelo de tres distribuciones')
    x0, x1 = 78, 746
    X = lambda v: x0 + (x1 - x0) * (v + 10) / 42
    N = lambda v, m, s: math.exp(-.5 * ((v - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))
    comp = [(1.7, 3.0, OCRE), (8.9, 7.0, GRIS), (16.0, 4.2, SALVIA)]
    for i, (tit, w, col) in enumerate([('Antidepresivo', (.122, .633, .245), VINO), ('Placebo', (.215, .689, .096), AZUL)]):
        yb = 366 + i * 196
        Y = lambda v: yb - v * 2500
        h.t(M0 + 18, yb - 148, tit, NEG, 14, col)
        pas = .25
        vs = [-10 + k * pas for k in range(int(42 / pas) + 1)]
        for (m, s, cc), q in sorted(zip(comp, w), key=lambda z: z[0][2] != GRIS):
            for v in vs:
                f = q * N(v, m, s)
                if f > .0004:
                    h.linea(X(v), yb, X(v), Y(f), mezcla(cc, .32 if cc != GRIS else .2), 4.1)
        tot = [sum(q * N(v, m, s) for (m, s, _), q in zip(comp, w)) for v in vs]
        for a, b, fa, fb in zip(vs, vs[1:], tot, tot[1:]):
            h.linea(X(a), Y(fa), X(b), Y(fb), col, 2.8)
        h.linea(x0, yb, x1, yb, GRIS, 1)
        for v in (-10, 0, 10, 20, 30):
            h.t(X(v), yb + 16, str(v).replace('-', '−'), REG, 10.4, GRIS, 'c')
        for lab, q, cc, xx in [('mínima', w[0], OCRE, 246), ('inespecífica', w[1], GRIS, 392), ('grande', w[2], SALVIA, 560)]:
            h.t(xx, yb - 150, coma(q * 100) + ' %', NEG, 17, cc, 'c')
            h.t(xx, yb - 135, lab, MED, 10.8, cc, 'c')
    h.t(M0 + 18, 606, 'A la izquierda del cero, el paciente ha empeorado. Las medias de los tres grupos son 1,7, 8,9 y 16,0 puntos de mejoría.', REG, 11, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Las dos curvas se parecen', 'Con placebo mejora algo el 84,4 % y con fármaco, el 88,5 %. La mediana sube de 7,2 a 9,8 puntos.'),
        ('Dónde está la diferencia', 'La respuesta grande es 2,5 veces más frecuente con el fármaco, y la mínima se reduce casi a la mitad. El grupo central apenas cambia.'),
        ('Cuántos hay que tratar', 'Son 6,7 pacientes para que uno más logre una mejoría grande y 10,8 para evitar una respuesta mínima.'),
        ('Un cambio de estado', 'Los autores sugieren que la respuesta grande es distinta en calidad: el cuadro cesa, en vez de atenuarse. Es una interpretación.'),
        ('El placebo no ha crecido', 'Una vez ajustadas la edad y la gravedad, la respuesta al placebo no aumentó entre 1979 y 2016.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La ventaja media de los antidepresivos la produce una minoría, alrededor del 15 %, que obtiene un beneficio grande.'),
        ('Qué no demuestra', 'Límite', 'Quiénes son. La hipótesis de que sean los melancólicos es verosímil, pero este análisis no los distingue. Otro modelo estadístico podría describir los datos de otra forma.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Furukawa 2016',))
    h.franja('Otro recuento del placebo', 'En 252 ensayos, con 26.324 pacientes asignados a placebo, la tasa de respuesta se ha mantenido estable desde 1991, entre el 35 y el 40 % ({0}). Coincide en que el placebo no responde cada vez más.'.format(*fr),
             'Empírica · E2', '{0} (252 ensayos, 2016; E2)'.format(*fr))
    c.showPage()


def dosis(c, n):
    fu, ca, hy = cita('Furukawa 2019', n), cita('Lam 2024', n), cita('Hayasaka 2015', n)
    h = Hoja(c, n, CAP, 'Subir la dosis rinde pronto cada vez menos',
             'El mejor equilibrio entre eficacia y abandono está en la mitad baja del intervalo autorizado. Por encima crecen sobre todo los efectos adversos.',
             'E · %s (metaanálisis de dosis y respuesta, 77 estudios de dosis fija, 19.364 pacientes, 2019; E2), %s (CANMAT, 2024; E1)' % (fu, ca))
    h.panel(M0, T0, XF, T1, 'Dónde deja de crecer la eficacia (%s)' % fu)
    filas = [('ISRS', 'equivalentes de fluoxetina', 80, 0, 20, 40, (0, 20, 40, 60, 80), 'estable o en descenso'),
             ('Venlafaxina', '', 225, 0, 75, 150, (0, 75, 150, 225), 'crece más despacio'),
             ('Mirtazapina', '', 60, 0, 30, 30, (0, 15, 30, 45, 60), 'en descenso')]
    for i, (a, b, mx, _, l, u, qs, fin) in enumerate(filas):
        y = 206 + i * 82
        X = lambda v: 214 + 530 * v / mx
        h.t(200, y + 13, a, NEG, 13.4, TINTA, 'd')
        if b:
            h.t(200, y + 29, b, REG, 10.2, GRIS, 'd')
        h.caja(X(0), y - 6, X(l), y + 28, mezcla(SALVIA, .3))
        if u > l:
            h.caja(X(l), y - 6, X(u), y + 28, SALVIA)
            h.t((X(l) + X(u)) / 2, y + 15, ('zona óptima', 'empieza a frenarse')[i], NEG, 11.4, BLANCO, 'c')
        h.caja(X(u), y - 6, X(mx), y + 28, mezcla(VINO, .3))
        h.t((X(0) + X(l)) / 2, y + 15, 'crece', MED, 11.4, TINTA, 'c')
        h.t((X(u) + X(mx)) / 2, y + 15, fin, MED, 11.4, TINTA, 'c')
        for q in qs:
            h.t(X(q), y + 44, '%d%s' % (q, ' mg' if q == mx else ''), REG, 10.2, GRIS, 'c' if q != mx else 'd')
    h.linea(M0 + 18, 440, XF - 18, 440)
    h.t(M0 + 18, 458, 'Intervalo diario de la guía canadiense (%s) y dosis equivalente a 40 mg de fluoxetina (%s), en miligramos' % (ca, hy), NEG, 12.4, CIRUELA)
    eq = {'Escitalopram': '18', 'Fluoxetina': '40', 'Fluvoxamina': '143', 'Paroxetina': '34', 'Sertralina': '99', 'Venlafaxina XR': '149', 'Mirtazapina': '51', 'Bupropión': '349',
          'Agomelatina': '53', 'Amitriptilina': '122', 'Clomipramina': '116', 'Nortriptilina': '101', 'Trazodona': '401'}
    for k in range(3):
        h.t(M0 + 18 + k * 242 + 158, 475, 'intervalo', MED, 9.6, VINO, 'd')
        h.t(M0 + 18 + k * 242 + 206, 475, 'equivale', MED, 9.6, AZUL, 'd')
    dr = [('Citalopram', '20–40'), ('Escitalopram', '10–20'), ('Fluoxetina', '20–60'), ('Fluvoxamina', '100–300'), ('Paroxetina', '20–50'), ('Sertralina', '50–200'),
          ('Venlafaxina XR', '75–225'), ('Desvenlafaxina', '50–100'), ('Duloxetina', '60–120'), ('Mirtazapina', '30–60'), ('Bupropión', '150–450'), ('Vortioxetina', '10–20'),
          ('Agomelatina', '25–50'), ('Amitriptilina', '75–300'), ('Clomipramina', '150–300'), ('Nortriptilina', '75–150'), ('Trazodona', '150–400'), ('Fenelzina', '45–90')]
    for k, (a, b) in enumerate(dr):
        x, y = M0 + 18 + (k % 3) * 242, 493 + (k // 3) * 21.6
        h.t(x, y, a, MED, 11.6, TINTA)
        h.t(x + 158, y, b, NEG, 11.6, VINO, 'd')
        h.t(x + 206, y, eq.get(a, '–'), NEG, 11.6, AZUL if a in eq else HUMO, 'd')
        h.linea(x, y + 6, x + 206, y + 6, mezcla(HUMO, .4), .6)
    h.columna(XT, T0, M1, T1, [
        ('Los ISRS', 'La eficacia sube hasta 20 o 40 mg de fluoxetina, o su equivalente. Después se aplana, mientras los abandonos por efectos adversos siguen subiendo con fuerza.'),
        ('La venlafaxina', 'Crece hasta 75 o 150 mg y luego de forma más modesta. La mirtazapina llega a su máximo hacia 30 mg.'),
        ('No todos dibujan igual la meseta', 'CANMAT la sitúa en torno a 50 mg de equivalentes de fluoxetina y admite subir la dosis como primer paso si no hay respuesta (%s).' % ca),
        ('Lo que mide una media', 'Los ensayos asignan dosis fijas desde el principio. No responden a si conviene subirla en quien no mejora o elimina rápido el fármaco.'),
        ('Los tricíclicos, aparte', 'En ellos existe relación con la concentración en sangre, y medirla ayuda a ajustar (%s).' % ca)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'En la fase aguda, las dosis bajas del intervalo autorizado son las que mejor equilibran beneficio y tolerancia.'),
        ('Qué no demuestra', 'Límite', 'Que nadie necesite más. Quedan fuera los tricíclicos, los inhibidores de la monoaminooxidasa y las depresiones con enfermedad física grave.'),
        consulta(h)])
    h.franja('Cómo se calcula una equivalencia', 'Hayasaka y colaboradores compararon las dosis medias alcanzadas en 83 ensayos doble ciego de dosis flexible, con 14.131 pacientes (%s). La certeza es baja en el escitalopram y la nortriptilina. '
             'La equivalencia compara dosis, no eficacias, y no exime de ajustar al cambiar.' % hy, 'Respaldada por ensayo · E2', '%s (83 ensayos, 2015; E2)' % hy)
    c.showPage()


def estrella(c, n):
    ru, pi = cita('Rush 2006', n), cita('Pigott 2023', n)
    h = Hoja(c, n, CAP, 'STAR*D: un mismo estudio, dos resultados',
             'Durante años se citó que dos de cada tres pacientes remiten tras cuatro intentos. Con la escala y los criterios que el protocolo había previsto, es uno de cada tres.',
             'E · %s (4.041 pacientes incluidos, abierto y en parte aleatorizado, 2006; E4), %s (reanálisis de los datos individuales según el protocolo, 2023; E4)' % (ru, pi))
    h.panel(M0, T0, XF, T1, 'Remisión en cada escalón de tratamiento (%)')
    for x, col, tx in [(430, mezcla(CIRUELA, .75), 'informe original (%s)' % ru), (598, VINO, 'reanálisis (%s)' % pi)]:
        h.caja(x, 172, x + 13, 185, col, r=2)
        h.t(x + 19, 183, tx, MED, 10.8, TINTA)
    for i, (v, w, a, d) in enumerate([(36.8, 25.5, 'Primer paso', 'citalopram'), (30.6, 21.3, 'Segundo paso', 'cambiar o añadir'), (13.7, 13.2, 'Tercer paso', 'cambiar o añadir'),
                                      (13.0, 10.4, 'Cuarto paso', 'cambiar o añadir')]):
        x = 78 + i * 172
        for k, (q, col) in enumerate([(v, mezcla(CIRUELA, .75)), (w, VINO)]):
            t = 376 - q * 4.1
            h.caja(x + k * 66, t, x + k * 66 + 62, 376, col, r=3)
            h.t(x + k * 66 + 31, t - 8, coma(q), NEG, 15, col, 'c')
        h.t(x + 64, 395, a, NEG, 12.4, TINTA, 'c')
        h.t(x + 64, 411, d, REG, 10.4, GRIS, 'c')
    h.linea(M0 + 18, 426, XF - 18, 426)
    h.t(M0 + 18, 448, 'Remisión acumulada tras cuatro pasos', NEG, 12.4, CIRUELA)
    for i, (s, d, v, col, tx) in enumerate([('Informe original, 2006', 'cuestionario rellenado en consulta, sin cegar', 67, mezcla(CIRUELA, .75), '67 %'),
                                            ('Reanálisis, 2023', 'Hamilton por evaluador ciego, como fijaba el protocolo', 35, VINO, '35,0 %')]):
        y = 470 + i * 66
        h.t(M0 + 18, y + 4, s, NEG, 12.2, TINTA)
        h.t(M0 + 184, y + 4, d, REG, 11, GRIS)
        h.caja(M0 + 18, y + 14, XF - 18, y + 42, mezcla(HUMO, .22), r=4)
        h.caja(M0 + 18, y + 14, M0 + 18 + (XF - M0 - 36) * v / 100, y + 42, col, r=4)
        h.t(M0 + 30, y + 34, tx, NEG, 15, BLANCO)
    h.t(M0 + 18, 610, 'El 67 % supone además que quienes abandonaron habrían remitido en la misma proporción que quienes siguieron.', REG, 11, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Qué se hizo', 'Se trató a pacientes reales, con comorbilidad, y se les ofrecieron hasta cuatro pasos. No hubo grupo de placebo (%s).' % ru),
        ('Lo que cambió', 'El protocolo fijaba la escala de Hamilton. El resumen usó otra medida, sin cegar, y contó a 99 pacientes que ya estaban en remisión al empezar y a 125 que lo estaban al pasar de escalón '
         '(%s).' % pi),
        ('En qué coinciden', 'Tras dos intentos fallidos, la remisión cae con cualquiera de las lecturas. Encaja con la definición habitual de resistencia.'),
        ('Lo que ocurre después', 'Cuantos más pasos hicieron falta, más recaídas hubo en el año siguiente (%s).' % ru),
        ('Otra lectura', 'Si después de dos antidepresivos casi nadie remite, quizá la depresión no era de las que responden (%s).' % p('neurotica'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La probabilidad de remitir desciende con cada intento, sobre todo a partir del tercero.'),
        ('Qué se discute', 'E4 frente a E4', 'La cifra acumulada. El reanálisis respeta el protocolo, y por eso la más prudente es el 35 %. Ninguna separa el fármaco del paso del tiempo.'),
        consulta(h)])
    c.showPage()


def mantener(c, n):
    ge, ka, le, ca = (cita(x, n) for x in ('Geddes 2003', 'Kato 2021', 'Lewis 2021', 'Lam 2024'))
    h = Hoja(c, n, CAP, 'Seguir con el fármaco reduce a la mitad las recaídas',
             'El efecto es mayor que en la fase aguda, pero más difícil de interpretar, porque el grupo de placebo acaba de dejar un medicamento.',
             'E · %s (31 ensayos, 4.410 pacientes, 2003; E2), %s (40 ensayos, 8.890, 2021; E2), %s (ANTLER, 478 pacientes de atención primaria, 2021; E3), %s (CANMAT, 2024; E1)' % (ge, ka, le, ca))
    h.panel(M0, T0, XF, T1, 'Personas que recaen (%)')
    X = lambda v: 236 + v * 7.6
    for q in (0, 10, 20, 30, 40, 50, 60):
        h.linea(X(q), 196, X(q), 424, mezcla(HUMO, .5), .7)
        h.t(X(q), 440, str(q), REG, 10.4, GRIS, 'c')
    for i, (a, b, x, y1, r) in enumerate([
            ('31 ensayos', ge, 18, 41, 'posibilidades un 70 % menores'), ('40 ensayos', ka, 20.9, 39.7, 'razón de posibilidades 0,38'),
            ('Remisión de más de 6 meses', ka, 20.2, 37.2, 'razón de posibilidades 0,40'), ('Atención primaria, un año', le, 39, 56, 'razón de riesgos 2,06 al dejarlo')]):
        y = 218 + i * 56
        h.t(222, y + 1, a, MED, 11.6, TINTA, 'd')
        h.t(222, y + 17, b, REG, 10.4, GRIS, 'd')
        h.linea(X(x), y, X(y1), y, mezcla(HUMO, .8), 5)
        h.punto(X(x), y, 9, SALVIA)
        h.punto(X(y1), y, 9, VINO)
        h.t(X(x) - 15, y + 5, coma(x, 1 if x % 1 else 0), NEG, 13, SALVIA, 'd')
        h.t(X(y1) + 15, y + 5, coma(y1, 1 if y1 % 1 else 0), NEG, 13, VINO)
        h.t(X((x + y1) / 2), y + 23, r, REG, 10.4, GRIS, 'c')
    for x, col, s in [(560, SALVIA, 'siguen'), (630, VINO, 'pasan a placebo')]:
        h.punto(x, 176, 6, col)
        h.t(x + 12, 180, s, MED, 11, TINTA)
    h.linea(M0 + 18, 456, XF - 18, 456)
    h.t(M0 + 18, 478, 'Cuánto tiempo seguir tras la remisión (%s)' % ca, NEG, 12.4, CIRUELA)
    XX = lambda m: M0 + 24 + m * 23.5
    for (a, b, s, col, y) in [(0, 6, 'demasiado pronto', mezcla(VINO, .75), 494), (6, 12, 'mínimo para todos', SALVIA, 494), (12, 24, 'con factores de riesgo, dos años o más', mezcla(AZUL, .8), 494)]:
        h.caja(XX(a), y, XX(b) - 2, y + 36, col, r=4)
        h.t((XX(a) + XX(b)) / 2, y + 23, s, NEG, 11.6, BLANCO, 'c')
    h.linea(XX(24) + 4, 512, XX(28), 512, mezcla(AZUL, .8), 2.4, (5, 4))
    for m in (0, 6, 12, 18, 24):
        h.t(XX(m), 547, '%d meses' % m if m else 'remisión', REG, 10.4, GRIS, 'c' if m else 'i')
    h.parrafo(M0 + 18, 572, XF - M0 - 36, 'Los dos factores de riesgo mejor probados son los síntomas residuales y el maltrato infantil. También cuentan la gravedad, la cronicidad, el número de episodios, la '
              'comorbilidad, el poco apoyo y los acontecimientos adversos mantenidos (%s).' % ca, MED, 11.2, 15.6, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Un efecto estable', 'La ventaja apenas depende del riesgo previo ni del tiempo ya tratado, y parece durar hasta 36 meses. Casi todos los ensayos terminan al año (%s).' % ge),
        ('Un ensayo cercano', 'ANTLER reunió a personas con dos episodios, o con dos años de tratamiento, que se sentían capaces de dejarlo. De quienes siguieron recayó el 39 %% (%s).' % le),
        ('La otra mitad', 'En ese ensayo, el 44 % de quienes lo dejaron no recayó en un año. No todos lo necesitan siempre.'),
        ('El problema del diseño', 'Solo se aleatoriza a quien ya respondió, y retirar el fármaco puede producir síntomas que parecen recaída (%s).' % p('retirar'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'En quien ha respondido, continuar el antidepresivo reduce las recaídas del 40 al 20 % durante el primer año.'),
        ('Qué no demuestra', 'Límite', 'Que haya que tomarlo de por vida. Faltan ensayos largos, y parte de la diferencia podría deberse a la retirada.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Kishi 2023', 'Cuijpers 2013b'))
    h.franja('Qué fármaco y qué terapia', 'En 34 ensayos, catorce antidepresivos superaron al placebo a los seis meses. Escitalopram (un ensayo) y agomelatina (dos) no se separaron de él, con certeza baja o muy baja ({0}). La terapia cognitiva ya terminada protegió más que un fármaco retirado ({1}).'.format(*fr),
             'Respaldada por ensayo · E2', '{0} (34 ensayos, 9.384, 2023; E2), {1} (9 ensayos, 506, 2013; E2)'.format(*fr))
    c.showPage()


def retirar(c, n):
    he, ka, ca, hg, va = (cita(x, n) for x in ('Henssler 2024', 'Kalfas 2025', 'Lam 2024', 'Hengartner 2020', 'Valuck 2009'))
    h = Hoja(c, n, CAP, 'Dejar el antidepresivo: qué es retirada y qué es recaída',
             'Uno de cada tres nota algo al dejarlo, y también uno de cada seis que deja un placebo. Los síntomas graves son raros y dependen del fármaco.',
             'E · %s (79 estudios, 21.002 pacientes, 2024; E2), %s (50 ensayos, 17.828 pacientes, 2025; E2), %s (CANMAT, 2024; E1), %s (69 relatos, 2020; E5), %s (2009; E4)' % (he, ka, ca, hg, va))
    h.panel(M0, T0, XF, T1, 'Personas con síntomas tras la retirada, de cada cien (%s)' % he)
    for i, (tit, v, g, col) in enumerate([('Dejan un antidepresivo', 31, 3, VINO), ('Dejan un placebo', 17, 1, AZUL)]):
        x0 = 72 + i * 360
        h.t(x0 - 8, 196, tit, NEG, 13, col)
        for k in range(100):
            h.punto(x0 + (k % 20) * 15.6, 216 + (k // 20) * 15.6, 6, CIRUELA if k < g else (mezcla(col, .72) if k < v else mezcla(HUMO, .4)))
        h.t(x0 - 8, 312, '%d %%' % v, NEG, 20, col)
        h.t(x0 + 44, 311, 'algún síntoma', MED, 11.4, TINTA)
        h.t(x0 + 150, 312, ('2,8 %', '0,6 %')[i], NEG, 20, CIRUELA)
        h.t(x0 + 210, 311, 'graves', MED, 11.4, TINTA)
    h.linea(M0 + 18, 328, XF - 18, 328)
    h.t(M0 + 18, 349, 'Síntomas más frecuentes que con placebo: razón de posibilidades (%s)' % ka, NEG, 12.4, CIRUELA)
    _bosque(h, 168, 400, 376, 23, [('Vértigo', None, 6.40, 1.20, 34.19, OCRE), ('Mareo', None, 5.52, 3.81, 8.01, VINO), ('Náuseas', None, 3.16, 2.01, 4.96, VINO),
                                   ('Nerviosismo', None, 3.15, 1.29, 7.64, OCRE)], .8, 36, (1, 2, 5, 10, 30), 1)
    h.linea(M0 + 18, 486, XF - 18, 486)
    h.t(M0 + 18, 507, 'Riesgo de síntomas de retirada según el fármaco (%s)' % ca, NEG, 12.4, CIRUELA)
    w = (XF - M0 - 36 - 24) / 3
    for i, (s, tx, col) in enumerate([('Alto', 'Paroxetina y venlafaxina', VINO), ('Intermedio', 'Citalopram, escitalopram, sertralina, fluvoxamina, duloxetina, desvenlafaxina, tricíclicos e IMAO', OCRE),
                                      ('Bajo', 'Fluoxetina, vortioxetina, agomelatina, bupropión y mirtazapina', SALVIA)]):
        x = M0 + 18 + i * (w + 12)
        h.caja(x, 518, x + w, 614, mezcla(col, .13), r=5)
        h.caja(x, 518, x + 5, 614, col)
        h.t(x + 16, 538, s, NEG, 12.6, col)
        h.parrafo(x + 16, 556, w - 26, tx, MED, 11.2, 15.4, TINTA, 4)
    h.columna(XT, T0, M1, T1, [
        ('Cuánto es del fármaco', 'Restado lo que ocurre con placebo queda cerca de un 15 %%, uno de cada seis o siete. En los ensayos aleatorizados la diferencia fue menor, de 8 puntos (%s).' % he),
        ('Cómo distinguirlas', 'La retirada empieza en días, trae síntomas físicos nuevos, como mareo o sensación de descarga, y cede pronto al recuperar la dosis. La recaída llega más tarde y repite el '
         'episodio (%s).' % ca),
        ('El ánimo no cae', 'En cinco estudios de pacientes con depresión, la retirada no se asoció a más síntomas depresivos en los primeros días (%s).' % ka),
        ('Los cuadros prolongados', 'Su frecuencia se desconoce (%s). En 69 relatos de un foro de afectados que fundó una de las autoras, elegidos por pasar de seis semanas, duraban de 5 a 166 meses, con una mediana de 26. '
         'Hubo síntomas afectivos en 57 y somáticos en 51. Nadie los validó en consulta (%s).' % (ca, hg)),
        ('El intento de suicidio', 'Se asoció a dejar el fármaco (OR 1,61), y más aún a empezarlo (3,42) (%s; %s).' % (va, p('suicidioedad')))], 12.4, 17.2)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'El síndrome de retirada existe, sobre todo con mareo y náuseas, y suele ser leve durante la primera semana.'),
        ('Qué no demuestra', 'Límite', 'Qué pasa tras muchos años de tratamiento. Los ensayos siguen sobre todo a quien lo tomó unos meses, y los cuadros prolongados casi no se han estudiado.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Putman 2020', 'Sharma 2005'))
    h.franja('Recaer sin haberlo dejado', 'Antes de hablar de tolerancia se busca una causa: que no se tome, que la primera mejoría fuera del placebo, alcohol, cannabis o un diagnóstico erróneo ({0}, p. 284). En una consulta para pacientes que habían perdido la respuesta, el 35 % era bipolar al llegar y el 59 % tras el seguimiento ({1}).'.format(*fr),
             'Experto · E6; empírica · E4', '{0} (2020; E6), {1} (2005; E4)'.format(*fr))
    c.showPage()


def dejar(c, n):
    za, ca = cita('Zaccoletti 2026', n), cita('Lam 2024', n)
    h = Hoja(c, n, CAP, 'Bajar despacio y acompañado',
             'Reducir la dosis poco a poco, con apoyo psicológico, evita tantas recaídas como seguir tomándola. Bajar despacio sin apoyo no ha demostrado lo mismo.',
             'E · %s (metaanálisis en red, 76 ensayos, 17.379 personas en remisión, 60 ensayos de depresión y 16 de ansiedad, 2026; E2), %s (CANMAT, 2024; E1)' % (za, ca))
    h.panel(M0, T0, XF, T1, 'Riesgo de recaer frente a la retirada brusca: riesgo relativo e intervalo del 95 %% (%s)' % za)
    _bosque(h, 268, 330, 200, 34, [
        ('Seguir igual, con apoyo psicológico', 'certeza moderada', .40, .26, .61, SALVIA), ('Seguir igual', 'certeza moderada', .51, .46, .58, SALVIA),
        ('Bajar despacio, con apoyo', 'certeza moderada', .52, .38, .72, SALVIA), ('Bajar deprisa, con apoyo', 'certeza baja', .52, .27, 1.01, GRIS),
        ('Seguir con dosis reducida', 'certeza baja', .62, .42, .92, OCRE), ('Retirada brusca, con apoyo', 'certeza muy baja', .73, .30, 1.78, GRIS),
        ('Bajar despacio, sin apoyo', 'certeza baja', .81, .56, 1.18, GRIS)], .22, 2, (.25, .5, 1, 2), 1)
    h.t(268, 456, 'menos recaídas', REG, 10.4, SALVIA)
    h.t(598, 456, 'más recaídas', REG, 10.4, VINO, 'd')
    h.linea(M0 + 18, 470, XF - 18, 470)
    h.t(M0 + 18, 491, 'Una pauta prudente según la guía canadiense (%s)' % ca, NEG, 12.4, CIRUELA)
    w = (XF - M0 - 36 - 36) / 4
    for i, (a, b) in enumerate([('Antes', 'Remisión de seis meses o más, sin factores de riesgo de recaída. Se añade apoyo psicológico si se puede.'), ('Durante', 'Varias semanas o meses. Los intervalos se alargan en las dosis '
                                 'más bajas.'),
                                ('Si molesta', 'Volver a la dosis anterior y bajar más despacio, o pasar a fluoxetina y retirarla después.'), ('Excepciones', 'Con menos de cuatro semanas de uso bastan dos. '
                                 'La fluoxetina no exige pauta.')]):
        x = M0 + 18 + i * (w + 12)
        h.caja(x, 504, x + w, 614, mezcla(AZUL, .1), r=5)
        h.t(x + 11, 524, '%d. %s' % (i + 1, a), NEG, 12.2, AZUL)
        h.parrafo(x + 11, 541, w - 20, b, REG, 11, 14.6, TINTA, 5)
    h.columna(XT, T0, M1, T1, [
        ('Qué se comparó', 'Se llamó despacio a emplear más de cuatro semanas, y deprisa a cuatro o menos. Las pautas de muchos meses apenas se han ensayado (%s).' % za),
        ('El apoyo es la clave', 'El número necesario a tratar para evitar una recaída fue de 5,4 al bajar despacio con apoyo y de 5,3 al seguir con la dosis habitual (%s).' % za),
        ('Una dosis menor', 'Mantener la mitad de la dosis mínima, o menos, también protegió frente a la retirada brusca, con certeza baja.'),
        ('La reducción hiperbólica', 'Propone bajar un porcentaje fijo de ocupación del receptor. Se basa en pocos estudios de imagen. CANMAT considera insuficiente la prueba (%s).' % ca),
        ('El papel de la psicoterapia', 'Las formas mejor estudiadas son la cognitivo-conductual y la basada en atención plena (%s).' % ca)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'Parar de golpe es la peor opción. El descenso lento con apoyo psicológico iguala a la continuación en las estimaciones.'),
        ('Qué no demuestra', 'Límite', 'Que ambas sean equivalentes: pocos ensayos las comparan de frente. Los participantes estaban en remisión, y un 21 % de los estudios era de ansiedad.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Kendrick 2024', 'Shapiro 2025'))
    h.franja('El apoyo a distancia', 'En 330 adultos, dejó el antidepresivo el 45,5 % con apoyo por internet y teléfono y el 41,9 % sin él, sin diferencia significativa. Con apoyo hubo menos síntomas de retirada ({0}). Si se viene de la duloxetina, la fluoxetina no cubre la noradrenalina ({1}).'.format(*fr),
             'Ensayo · E3; experto · E6', '{0} (REDUCE, 2024; E3), {1} (2025; E6)'.format(*fr))
    c.showPage()


def conjunto(c, n):
    le, cu = cita('Leichsenring 2022', n), cita('Cuijpers 2020b', n)
    h = Hoja(c, n, CAP, 'Fármaco y psicoterapia, medidos a la vez',
             'Los dos superan a su control en medida parecida y no difieren al compararlos de frente. Combinarlos mejora al fármaco solo. Frente a la psicoterapia sola, depende de la medida.',
             'E · %s (revisión de 102 metaanálisis, 3.782 ensayos, 650.514 pacientes, 2022; E2), %s (metaanálisis en red, 101 ensayos, 11.910 pacientes, 2020; E2)' % (le, cu))
    h.panel(M0, T0, XF, T1, 'Tamaño del efecto en adultos: diferencia de medias tipificada e intervalo del 95 %% (%s)' % le)
    mar = (-.2, 0, .2, .4, .6)
    h.t(M0 + 18, 182, 'Depresión mayor', NEG, 12.4, CIRUELA)
    _bosque(h, 290, 300, 206, 33, [
        ('Fármaco frente a placebo', '522 ensayos; sesgo alto en el 9 %', .30, .26, .34, OCRE),
        ('Psicoterapia frente a cuidado habitual', '127 ensayos; bajo riesgo de sesgo en el 22 %', .31, .24, .38, SALVIA),
        ('Psicoterapia frente a fármaco', '50 ensayos; bajo riesgo en el 25 %', 0, -.13, .12, GRIS),
        ('Combinación frente a fármaco', '41 ensayos; bajo riesgo en el 35 %', .37, .23, .53, CIRUELA),
        ('Combinación frente a psicoterapia', '19 ensayos; bajo riesgo en el 33 %', .15, -.05, .35, GRIS)], -.2, .6, mar, 0, False)
    h.linea(M0 + 18, 388, XF - 18, 388)
    h.t(M0 + 18, 408, 'Todos los trastornos mentales estudiados', NEG, 12.4, CIRUELA)
    _bosque(h, 290, 300, 432, 25, [
        ('Fármaco frente a placebo', '', .36, .32, .41, OCRE), ('Psicoterapia frente a su control', '', .34, .26, .42, SALVIA),
        ('Psicoterapia frente a fármaco', '', .11, -.05, .26, GRIS), ('Combinación frente a fármaco', '', .38, .19, .57, CIRUELA),
        ('Combinación frente a psicoterapia', '', .26, .07, .44, CIRUELA)], -.2, .6, mar, 0, False)
    h.parrafo(M0 + 18, 588, XF - M0 - 36, 'A la derecha del cero gana el tratamiento nombrado en primer lugar. El control de los fármacos es el placebo, y el de la psicoterapia, el cuidado habitual, '
              'que varía de un ensayo a otro e influye en el tamaño del efecto.', REG, 11.2, 15.6, GRIS, 2)
    h.columna(XT, T0, M1, T1, [
        ('Qué reúne', 'El mayor metaanálisis reciente de cada trastorno, de 2014 a 2021, siempre que valorase el riesgo de sesgo. No admite listas de espera (%s).' % le),
        ('Por qué baja el efecto', 'Una revisión anterior daba 0,50. Contaba las listas de espera y promediaba sin ponderar (%s).' % le),
        ('En pacientes', 'Remite el 43 %% con psicoterapia y el 33 %% con el cuidado habitual. Con un ISRS responde el 51 %%, y con placebo, el 39 %% (%s).' % le),
        ('Una misma prueba', 'Las tres últimas filas de la depresión proceden de %s: no son una confirmación independiente. Allí, medida como respuesta, la combinación sí supera a la psicoterapia sola: 1,27 (1,14 a 1,39).' % cu),
        ('Cuánto importa', 'Entre 0,30 y 0,50 son de 2 a 4 puntos de Hamilton. El umbral de relevancia se discute (%s; %s).' % (le, p('hamilton')))], 12.6, 17.8)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'Ambos tratamientos tienen un efecto medio pequeño en la depresión mayor, y ninguno aventaja al otro en las comparaciones directas.'),
        ('Qué no demuestra', 'Límite', 'Que un paciente concreto mejore poco: una minoría puede beneficiarse mucho. La mayoría de los tratamientos fueron breves y los ensayos pueden no reflejar la práctica real.'),
        consulta(h)])
    h.franja('El sesgo, en la psicoterapia', 'En los metaanálisis de la depresión, solo entre el 1 y el 17 % de los ensayos de psicoterapia tenía bajo riesgo de sesgo. Al tenerlo en cuenta, el efecto disminuyó siempre ({0}).'.format(le),
             'Respaldada por ensayo · E2', '{0}, p. 137'.format(le))
    c.showPage()


def sintesis15(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 15  ·  SÍNTESIS', 'Cómo leer la evidencia: un efecto real, pequeño de media y desigual',
             'Los antidepresivos superan al placebo. La media es corta porque reúne a una minoría que mejora mucho con otra gente que mejora igual sin ellos.',
             'La pregunta útil no es si los antidepresivos funcionan, sino a quién. Los ensayos responden a la primera y apenas a la segunda, porque aleatorizan un diagnóstico que puede reunir varias enfermedades.',
             [('Establecido', [
                 ('Los 21 antidepresivos estudiados superan al placebo en respuesta, con razones de 1,37 a 2,13.', 'E2 · ' + r('Cipriani 2018')),
                 ('La diferencia media es de unos dos puntos en la escala de Hamilton.', 'E2 · ' + r('Munkholm 2019', 'Stone 2022')),
                 ('Las revistas inflaron el efecto un tercio al ocultar o maquillar ensayos negativos.', 'E2 · ' + r('Turner 2008')),
                 ('Un 15 % obtiene una mejoría grande que no tendría con placebo.', 'E2 · ' + r('Stone 2022')),
                 ('La parte baja del intervalo de dosis es la que mejor equilibra eficacia y tolerancia.', 'E2 · ' + r('Furukawa 2019')),
                 ('Fármaco y psicoterapia superan a su control en medida parecida (0,30 y 0,31) y no difieren entre sí.', 'E2 · ' + r('Leichsenring 2022')),
                 ('Seguir el tratamiento reduce las recaídas del 40 al 20 % en un año.', 'E2 · ' + r('Geddes 2003', 'Kato 2021'))]),
              ('En discusión', [
                  ('Si dos puntos son clínicamente relevantes.', 'E6 frente a E4 · ' + r('Hengartner 2022') + ' frente a ' + r('Hieronymus 2016')),
                  ('Si el beneficio depende de la gravedad. Los análisis mayores hallan una pendiente suave o ninguna.', 'E2 · ' + r('Fournier 2010') + ' frente a ' + r('Furukawa 2018b', 'Stone 2022')),
                  ('Si combinar mejora a la psicoterapia sola: en respuesta sí, en puntuación no se demuestra.', 'E2 · ' + r('Cuijpers 2020b') + ', recogido en ' + r('Leichsenring 2022')),
                  ('Cuántos remiten tras cuatro intentos: el 67 o el 35 %.', 'E4 · ' + r('Rush 2006') + ' frente a ' + r('Pigott 2023')),
                  ('Cuánto de la protección a largo plazo es ausencia de retirada.', 'Interpretación · ' + p('mantener', 'retirar')),
                  ('Si la retirada hiperbólica aporta algo frente a la lenta.', 'E1 · ' + r('Lam 2024'))]),
              ('Abierto', [
                  ('Quién forma parte del 15 % que responde de verdad.', 'E2 · ' + r('Stone 2022')),
                  ('La eficacia en cada forma por separado. Se sabe algo en la psicótica, la melancólica y la crónica.', p('agudo', 'respuesta', 'cronicofarmaco')),
                  ('El efecto más allá del año. Casi todos los ensayos terminan antes.', 'E2 · ' + r('Geddes 2003')),
                  ('La frecuencia de los síntomas de retirada prolongados. Los relatos reunidos describen el cuadro, no cuántos lo sufren.', 'E1 y E5 · ' + r('Lam 2024', 'Hengartner 2020')),
                  ('Cómo dejar el fármaco tras muchos años de uso.', 'E2 · ' + r('Zaccoletti 2026'))])],
             'Resumen de las %s' % p('magnitud', 'publicacion', 'hamilton', 'gravedadini', 'trimodal', 'dosis', 'estrella', 'mantener', 'retirar', 'dejar', 'conjunto'))
