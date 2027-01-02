"""Capítulo 14, episodio, recurrencia y cronicidad: frecuencia, duración, recurrencia, síntomas residuales, progresión, conversión, suicidio y buen desenlace.

A texto completo: Eaton 2008, Hasin 2018, Wakefield 2013, Moffitt 2010, Spijker 2002, Hardeveld 2013 y Nordentoft 2011. El resto se cita por su resumen. En Judd 1998b, el resumen da «68 frente a 23 semanas» para la recaída en depresión mayor, cifra que contradice su propia
frase («más de tres veces antes») y el orden de los demás datos: en la lámina solo se usan la frase y las medianas de cualquier episodio, 33 y 184 semanas."""
from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO, REG, MED, NEG)
from laminas_reproductiva import _bosque, coma
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 14  ·  EPISODIO, RECURRENCIA Y CRONICIDAD'


def _ejes(h, x0, x1, ya, yb, mx, my, ys, xs, ny, nx):
    X = lambda v: x0 + (x1 - x0) * v / mx
    Y = lambda v: yb - (yb - ya) * v / my
    for q in ys:
        h.linea(x0, Y(q), x1, Y(q), GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(x0 - 9, Y(q) + 4, ny(q), REG, 10.2, GRIS, 'd')
    for q in xs:
        h.t(X(q), yb + 17, nx(q), REG, 10.4, GRIS, 'c')
    return X, Y


def _serie(h, X, Y, pts, col, gl=2.6, r=6, trazo=None):
    for a, b in zip(pts, pts[1:]):
        h.linea(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), col, gl, trazo)
    for a in pts:
        if a[0]:
            h.punto(X(a[0]), Y(a[1]), r, col)


def poblacion(c, n):
    k3, ha, mo = (cita(x, n) for x in ('Kessler 2003', 'Hasin 2018', 'Moffitt 2010'))
    h = Hoja(c, n, CAP, 'Una de cada cinco personas, y quizá más de las que lo recuerdan',
             'La cifra depende del manual y de cómo se pregunta. Quienes son seguidos desde el nacimiento acumulan el doble de diagnósticos que quienes responden a una encuesta.',
             'E · %s (NCS-R, 9.090 adultos, 2003; E4), %s (NESARC-III, 36.309, 2018; E4), %s (Dunedin, 1.037 nacidos en 1972 y 1973, 2010; E4)' % (k3, ha, mo))
    h.panel(M0, T0, XF, T1, 'Adultos con depresión mayor en Estados Unidos (%)')
    for i, (a, b, vida, anyo, col) in enumerate([('2001–2002, DSM-IV', k3, 16.2, 6.6, OCRE), ('2012–2013, DSM-5', ha, 20.6, 10.4, VINO)]):
        y = 194 + i * 84
        h.t(M0 + 18, y + 10, a, NEG, 13, col)
        h.t(M0 + 18, y + 27, b, REG, 10.4, GRIS)
        for j, (s, v) in enumerate([('alguna vez', vida), ('último año', anyo)]):
            yy = y - 6 + j * 32
            h.t(266, yy + 11, s, MED, 11.2, TINTA, 'd')
            h.caja(278, yy - 5, 278 + v * 18, yy + 19, mezcla(col, .9 if j == 0 else .5), r=3)
            h.t(278 + v * 18 + 10, yy + 12, coma(v) + ' %', NEG, 13.6, col)
    h.linea(M0 + 18, 366, XF - 18, 366)
    h.t(M0 + 18, 388, 'De cien personas deprimidas en el último año, cuántas recibieron tratamiento (%s)' % k3, NEG, 12.4, CIRUELA)
    for k in range(100):
        col = SALVIA if k < 22 else (mezcla(OCRE, .8) if k < 52 else mezcla(HUMO, .45))
        h.punto(M0 + 28 + (k % 25) * 15.4, 412 + (k // 25) * 15.4, 5.6, col)
    for i, (col, a, b) in enumerate([(SALVIA, '21,7 %', 'tratamiento adecuado'), (mezcla(OCRE, .8), '29,9 %', 'atención insuficiente'), (mezcla(HUMO, .45), '48,4 %', 'sin tratamiento')]):
        y = 414 + i * 22
        h.punto(466, y - 4, 5.6, col)
        h.t(480, y, a, NEG, 12.6, TINTA)
        h.t(536, y, b, MED, 11.2, TINTA)
    h.linea(M0 + 18, 484, XF - 18, 484)
    h.t(M0 + 18, 506, 'La gravedad de los casos del último año (%s; QIDS)' % k3, NEG, 12.4, CIRUELA)
    x, an = M0 + 18, XF - M0 - 36
    for s, v, col, tx in [('leve', 10.4, mezcla(OCRE, .35), TINTA), ('moderada', 38.6, mezcla(OCRE, .8), BLANCO), ('grave', 38.0, VINO, BLANCO), ('muy grave', 12.9, CIRUELA, BLANCO)]:
        w = an * v / 99.9
        h.caja(x, 520, x + w - 2, 562, col, r=3)
        h.t(x + w / 2, 538, s, MED, 11.2, tx, 'c')
        h.t(x + w / 2, 554, coma(v) + ' %', NEG, 12, tx, 'c')
        x += w
    h.parrafo(M0 + 18, 586, an, 'Tres de cada cuatro personas con depresión alguna vez en la vida (72,1 %%) tuvieron además otro trastorno, y la depresión rara vez fue el primero (%s).' % k3, MED, 11.2, 15.6, TINTA, 2)
    h.columna(XT, T0, M1, T1, [
        ('No comparables del todo', 'Entre las dos encuestas cambian el manual, la entrevista y la regla del duelo. La diferencia no demuestra que la depresión haya aumentado.'),
        ('El olvido', 'Entre los 18 y los 32 años, el 41,4 %% de la cohorte de Dunedin cumplió criterios. Las encuestas retrospectivas dan del 16,9 al 19 %% (%s). La gente olvida episodios.' % mo),
        ('Qué significa que sea común', 'Si casi cualquiera puede cumplir criterios alguna vez, el diagnóstico de vida informa poco. Informan más el número, la duración y la forma '
         'de los episodios.'),
        ('Quién la tiene', 'El riesgo del último año fue el doble en mujeres, triple entre los 18 y los 29 años y mayor con ingresos bajos (%s).' % ha),
        ('El precio', 'En la depresión grave, el funcionamiento quedó una desviación estándar por debajo de la media nacional (%s).' % ha)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La depresión mayor es muy frecuente y, en su mayoría, moderada o grave. En 2002, solo una de cada cinco personas enfermas estaba bien tratada.'),
        ('Qué no demuestra', 'Límite', 'La frecuencia de cada forma. Las encuestas usan entrevistadores no clínicos y no separan melancolía, reacción o depresión secundaria.'),
        ('Para la consulta', 'Orientación', 'Se reconstruyen los episodios previos con fechas, lugares y testigos. La respuesta «nunca había estado así» suele requerir una segunda '
         'pregunta.')])
    c.showPage()


def duracion(c, n):
    sp, th, ke, ea, k3 = (cita(x, n) for x in ('Spijker 2002', 'ten Have 2017', 'Keller 1992', 'Eaton 2008', 'Kessler 2003'))
    h = Hoja(c, n, CAP, 'La mitad se recupera pronto, y el resto cada vez más despacio',
             'El episodio dura entre tres y seis meses de mediana. Quien no ha mejorado al año entra en una fase en la que la recuperación es lenta e incierta.',
             'E · %s (NEMESIS, población general, 2002; E4), %s (NEMESIS-2, 286 casos, 2017; E4), %s (estudio colaborativo del NIMH, 431 pacientes, 1992; E4), %s (92 primeros episodios, 2008; '
             'E4), %s (2003; E4)' % (sp, th, ke, ea, k3))
    h.panel(M0, T0, XF, T1, 'Personas recuperadas según el tiempo desde el inicio del episodio o del seguimiento (%)')
    X, Y = _ejes(h, 92, 744, 186, 452, 60, 100, (0, 25, 50, 75, 100), (0, 6, 12, 24, 36, 48, 60), lambda q: str(q), lambda q: str(q))
    h.t(744, 486, 'meses', REG, 10.4, GRIS, 'd')
    _serie(h, X, Y, [(0, 0), (6, 50), (60, 88)], mezcla(CIRUELA, .8), 2.4, 7, (6, 4))
    _serie(h, X, Y, [(0, 0), (3, 50), (6, 63), (12, 76), (24, 80)], VINO, 3, 7)
    for m, v, s, dx, dy in [(3, 50, '50 %', -10, -8), (6, 63, '63 %', -8, -12), (12, 76, '76 %', -2, -14), (24, 80, '80 %', 0, -14)]:
        h.t(X(m) + dx, Y(v) + dy, s, NEG, 12, VINO, 'd' if dx < -5 else 'c')
    h.t(X(6) + 11, Y(50) + 14, '50 %', NEG, 12, CIRUELA)
    h.t(X(60), Y(88) - 14, '88 %', NEG, 12, CIRUELA, 'd')
    h.t(X(27), Y(80) + 1, 'población general, Países Bajos (%s)' % sp, MED, 11, VINO)
    h.t(X(27), Y(48), 'pacientes de cinco hospitales (%s)' % ke, MED, 11, CIRUELA)
    h.t(X(27), Y(48) + 15, 'solo hay dos puntos publicados en el resumen; la línea los une', REG, 10, GRIS)
    h.linea(X(37), Y(53), X(37), Y(70), mezcla(CIRUELA, .5), .9)
    h.linea(M0 + 18, 500, XF - 18, 500)
    h.t(M0 + 18, 521, 'Probabilidad de recuperarse en el mes siguiente si se sigue enfermo (%s)' % ke, NEG, 12.4, CIRUELA)
    for i, (s, v, tx, col) in enumerate([('Primeros tres meses', 15, '15 %', SALVIA), ('Del tercer al quinto año', 1.5, '1 a 2 %', VINO)]):
        y = 546 + i * 32
        h.t(210, y + 4, s, MED, 11.4, TINTA, 'd')
        h.caja(222, y - 11, 222 + v * 28, y + 11, mezcla(col, .87), r=3)
        h.t(222 + v * 28 + 10, y + 5, tx, NEG, 13, col)
    h.t(M0 + 18, 612, 'La caída puede deberse a que los más leves se recuperan primero, y no a que el tiempo empeore la enfermedad.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Tres o seis meses', 'La mediana fue de 3 meses en el primer estudio holandés y de 6 en el segundo (%s, %s). En Baltimore fue de 12 semanas, y de 20 en el primer episodio '
         '(%s).' % (sp, th, ea)),
        ('La cola larga', 'Casi un 20 %% seguía enfermo a los dos años y un 12 %%, a los tres o a los cinco (%s, %s, %s).' % (sp, th, ke)),
        ('Quién tarda más', 'Quien está más grave y quien ya tenía distimia o ansiedad. Tomar fármacos se asoció a episodios largos, probablemente porque los reciben los más enfermos '
         '(%s, %s).' % (sp, th)),
        ('El tamaño engaña', 'La depresión menor dura menos de mediana, tres meses, pero se cronifica en la misma proporción que la mayor: 10 %% (%s).' % th),
        ('Bajar un escalón', 'Con síntomas ya atenuados, la recuperación en la semana siguiente fue 18 veces más probable que con el cuadro completo (%s).' % ke)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La mayoría de los episodios remite en un año. Casi uno de cada cinco supera los dos años, y uno de cada ocho, los tres.'),
        ('Qué no demuestra', 'Límite', 'Que tratarse dé igual. En Países Bajos, tratados y no tratados tardaron parecido (%s), pero nadie los asignó al azar.' % sp),
        ('Para la consulta', 'Orientación', 'Al paciente se le puede decir que lo más probable es que mejore en meses. Eso no justifica esperar: la falta de respuesta se revisa en '
         'semanas, no al final del episodio.')])
    c.showPage()


def recurrir(c, n):
    h0, h3, mu, so, st = (cita(x, n) for x in ('Hardeveld 2010', 'Hardeveld 2013', 'Mueller 1999', 'Solomon 2000', 'Steinert 2014'))
    h = Hoja(c, n, CAP, 'Recurre casi siempre en el hospital y la mitad de las veces fuera',
             'El 85 % que citan los manuales procede de hospitales universitarios. En la población general, a los veinte años ha recaído el 42 %.',
             'E · %s (revisión sistemática, 2010; E2), %s (NEMESIS, 687 personas, 2013; E4), %s (380 pacientes, 1999; E4), %s (318 pacientes, 2000; E4), %s (12 cohortes, 4.009 personas, 2014; '
             'E2)' % (h0, h3, mu, so, st))
    h.panel(M0, T0, XF, T1, 'Personas con una nueva depresión tras recuperarse (% acumulado)')
    X, Y = _ejes(h, 92, 734, 186, 506, 20, 100, (0, 25, 50, 75, 100), (0, 5, 10, 15, 20), lambda q: str(q), lambda q: '%d años' % q if q else '0')
    _serie(h, X, Y, [(0, 0), (5, 60), (10, 67), (15, 85)], CIRUELA, 3.2, 8)
    _serie(h, X, Y, [(0, 0), (5, 13.2), (10, 23.2), (20, 42)], SALVIA, 3.2, 8)
    for a, v in [(5, 60), (10, 67), (15, 85)]:
        h.t(X(a), Y(v) - 17, '%d %%' % v, NEG, 14, CIRUELA, 'c')
    for a, v in [(5, 13.2), (10, 23.2), (20, 42)]:
        h.t(X(a), Y(v) - 17, coma(v) + ' %', NEG, 14, SALVIA, 'c')
    h.t(X(15) + 16, Y(85) + 5, 'atención especializada', MED, 11.4, CIRUELA)
    h.t(X(15) + 16, Y(85) + 20, h0, REG, 10.2, GRIS)
    h.t(X(12.4), Y(17), 'población general (%s)' % h3, MED, 11.4, SALVIA)
    h.linea(M0 + 18, 540, XF - 18, 540)
    h.t(M0 + 18, 561, 'Quien llevaba cinco años bien (%s)' % mu, NEG, 12.4, CIRUELA)
    an = XF - M0 - 36
    h.caja(M0 + 18, 573, M0 + 18 + an, 599, mezcla(SALVIA, .35), r=4)
    h.caja(M0 + 18, 573, M0 + 18 + an * .58, 599, VINO, r=4)
    h.t(M0 + 32, 591, '58 % volvió a enfermar antes de quince años', NEG, 12.2, BLANCO)
    h.t(M0 + 18 + an * .58 + 14, 591, '42 % siguió bien', NEG, 12.2, SALVIA)
    h.t(M0 + 18, 617, 'Estimaciones de Kaplan-Meier. Pacientes del estudio colaborativo del NIMH, con poco tratamiento de mantenimiento.', REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('El sesgo de Berkson', 'Al hospital llegan los que recaen. Su curva describe a los pacientes del hospital, no a la enfermedad.'),
        ('Lo que mejor predice', 'El número de episodios anteriores y los síntomas que quedan. El sexo, el estado civil y la clase social no lo hacen de forma consistente '
         '(%s).' % h0),
        ('También cuenta la vida', 'En la población, la edad joven, un último episodio grave, la infancia difícil y los problemas persistentes adelantaron la recurrencia. '
         'A diez años recayó el 3,4 %% sin ninguno de los cinco predictores y el 56,5 %% con tres (%s).' % h3),
        ('El tiempo protege', 'Cuanto más dura la recuperación, menor es el riesgo de recaer (%s). Pero no llega a cero.' % so),
        ('El conjunto', 'En la comunidad y en atención primaria, del 35 al 60 %% se recupera de forma estable y del 10 al 17 %% sigue un curso crónico (%s).' % st)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'La recurrencia depende de dónde se reúna a los pacientes. En la comunidad es la mitad o menos que en la atención especializada.'),
        ('Qué no demuestra', 'Límite', 'Quién recaerá. Tras cinco años de bienestar, ninguna característica inicial distinguía ya a los que recayeron.'),
        ('Para la consulta', 'Orientación', 'Ante un primer episodio no se anuncia una enfermedad de por vida. Se enseñan las señales de recaída y se pacta qué hacer si '
         'aparecen.')])
    fr = tuple(cita(x, n) for x in ('Ikkos 2026',))
    h.franja('Depresión periódica y litio', 'En el siglo XIX, Carl Lange describió una depresión periódica, distinta de la enfermedad maníaco-depresiva y de la melancolía, y la trató con litio. Kraepelin creyó más probable que fuera una enfermedad maníaco-depresiva cuya manía había pasado inadvertida ({0}, pp. 22-23).'.format(*fr),
             'Historia · E6', '{0} (2026; E6)'.format(*fr))
    c.showPage()


def residuo(c, n):
    j8, ja, jb, h0, ru = (cita(x, n) for x in ('Judd 1998b', 'Judd 2000', 'Judd 2000b', 'Hardeveld 2010', 'Rush 2006'))
    h = Hoja(c, n, CAP, 'Lo que queda después: el síntoma residual anuncia la recaída',
             'Mejorar no es recuperarse. Quien conserva unos pocos síntomas recae varias veces antes que quien queda libre de ellos, y sigue limitado.',
             'E · %s (237 pacientes, 1998; E4), %s (96 primeros episodios, hasta 12 años, 2000; E4), %s (371 pacientes, unos 10 años, 2000; E4), %s (revisión, 2010; E2), %s (STAR*D, 2006; '
             'E4)' % (j8, ja, jb, h0, ru))
    h.panel(M0, T0, XF, T1, 'Semanas hasta cualquier nuevo episodio depresivo, mediana (%s)' % j8)
    for i, (a, b, v, col) in enumerate([('Recuperación completa', '155 personas sin síntomas', 184, SALVIA), ('Con síntomas residuales', '82 personas', 33, VINO)]):
        y = 206 + i * 52
        h.t(238, y + 1, a, MED, 12, TINTA, 'd')
        h.t(238, y + 16, b, REG, 10.2, GRIS, 'd')
        h.caja(250, y - 16, 250 + v * 2.1, y + 20, mezcla(col, .87), r=4)
        h.t(250 + v * 2.1 + 12, y + 8, str(v), NEG, 19, col)
    h.linea(M0 + 18, 300, XF - 18, 300)
    h.t(M0 + 18, 322, 'Qué predice mejor la recaída temprana (OR; %s)' % j8, NEG, 12.4, CIRUELA)
    for i, (a, v, col) in enumerate([('Quedar con síntomas', 3.65, VINO), ('Más de cuatro episodios previos', 1.64, OCRE)]):
        y = 350 + i * 34
        h.t(238, y + 4, a, MED, 11.6, TINTA, 'd')
        h.linea(250, y, 250 + v * 100, y, mezcla(col, .5), 4)
        h.punto(250 + v * 100, y, 9, col)
        h.t(250 + v * 100 + 18, y + 5, coma(v, 2), NEG, 14, col)
    h.linea(350, 336, 350, 398, GRIS, 1)
    h.t(350, 412, '1', REG, 10, GRIS, 'c')
    h.linea(M0 + 18, 424, XF - 18, 424)
    h.t(M0 + 18, 446, 'Cada escalón de síntomas añade incapacidad (%s)' % jb, NEG, 12.4, CIRUELA)
    w = (XF - M0 - 36) / 4
    for i, (a, b, col) in enumerate([('Sin síntomas', 'La incapacidad desaparece.', SALVIA), ('Subumbrales', 'Ya hay limitación en el trabajo y en las relaciones.', mezcla(OCRE, .75)),
                                     ('Depresión menor o distimia', 'La limitación aumenta.', mezcla(VINO, .85)), ('Depresión mayor', 'La limitación es máxima.', CIRUELA)]):
        x = M0 + 18 + i * w
        alto = 20 + i * 24
        h.caja(x, 560 - alto, x + w - 5, 560, col, r=3)
        h.t(x + w / 2, 555, a, NEG, 10.8, BLANCO, 'c')
        h.parrafo(x + 4, 577, w - 14, b, REG, 10.8, 14.2, TINTA, 3)
    h.t(M0 + 18, 474, 'La altura es esquemática: el', REG, 10.4, GRIS)
    h.t(M0 + 18, 488, 'estudio ordena los niveles.', REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('También en el primer episodio', 'De 96 personas con su primera depresión, las 26 que quedaron con síntomas tuvieron más recaídas, más próximas entre sí, y menos semanas libres de '
         'síntomas (%s).' % ja),
        ('Más que la historia', 'Quedar mal predijo la recaída mejor que haber tenido más de cuatro episodios (%s). La revisión sitúa los dos factores en cabeza (%s).' % (j8, h0)),
        ('No fue por el fármaco', 'La recaída rápida no se explicó por más comorbilidad ni por menos antidepresivo (%s).' % j8),
        ('Respuesta no es remisión', 'Bajar la escala a la mitad deja a muchos pacientes en la zona de riesgo. Por eso los ensayos por pasos buscan la remisión (%s).' % ru),
        ('¿Enfermedad o cicatriz?', 'Los autores leen el residuo como enfermedad activa. También puede ser distimia previa, efecto adverso o vida difícil.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Los síntomas residuales se asocian a recaída más rápida, curso más crónico y más incapacidad. Sin síntomas, el funcionamiento se recupera.'),
        ('Qué no demuestra', 'Límite', 'Que eliminar el residuo con más fármaco evite la recaída. Son estudios de observación de una misma cohorte.'),
        ('Para la consulta', 'Orientación', 'Se pregunta por lo que falta para estar como antes: sueño, interés, concentración, sexualidad. Y se decide si lo que queda es '
         'enfermedad, efecto del fármaco o biografía.')])
    fr = tuple(cita(x, n) for x in ('Goodwin 2017',))
    h.franja('El embotamiento emocional', 'Lo refirió el 46 % de 669 pacientes en tratamiento, con menos frecuencia si tomaban bupropión. Aumentaba con los síntomas depresivos ({0}). Puede ser efecto del fármaco, residuo de la enfermedad o las dos cosas.'.format(*fr),
             'Empírica · E4', '{0} (encuesta, 669, 2017; E4)'.format(*fr))
    c.showPage()


def progresion(c, n):
    so, k8, ka, ea, k0 = (cita(x, n) for x in ('Solomon 2000', 'Kessing 1998', 'Kessing 2017a', 'Eaton 2008', 'Kendler 2000'))
    h = Hoja(c, n, CAP, 'Cada recurrencia llama a la siguiente: un 16 % más de riesgo',
             'El riesgo crece con cada episodio en las cohortes hospitalarias. Falta aclarar si el episodio daña o si los más vulnerables acumulan episodios.',
             'E · %s (318 pacientes, 10 años, 2000; E4), %s (20.350 primeros ingresos en Dinamarca, 1998; E4), %s (revisión sistemática, 2017; E2), %s (92 primeros episodios, 23 años, 2008; '
             'E4), %s (2.395 gemelas, 2000; E4)' % (so, k8, ka, ea, k0))
    h.panel(M0, T0, XF, T1, 'Riesgo de recurrir respecto a quien ha recurrido una vez (cálculo a partir de %s)' % so)
    X = lambda i: 120 + i * 118
    Y = lambda v: 420 - v * 93
    h.linea(80, 420, XF - 18, 420, GRIS, 1.1)
    for i in range(6):
        v = 1.16 ** i
        h.caja(X(i) - 36, Y(v), X(i) + 36, 420, mezcla(VINO, .35 + .12 * i), r=4)
        h.t(X(i), Y(v) - 10, coma(v, 2), NEG, 15, VINO, 'c')
        h.t(X(i), 438, '%d.ª' % (i + 1), NEG, 12, TINTA, 'c')
    h.t(M0 + 18, 458, 'recurrencias acumuladas', REG, 10.4, GRIS)
    h.t(M0 + 18, 196, 'La fuente da un 16 % más por cada', REG, 11, GRIS)
    h.t(M0 + 18, 211, 'recurrencia. Las barras componen', REG, 11, GRIS)
    h.t(M0 + 18, 226, 'ese aumento: no son datos medidos.', REG, 11, GRIS)
    h.linea(M0 + 18, 472, XF - 18, 472)
    h.t(M0 + 18, 494, 'Qué empeora al aumentar los episodios, según la revisión de 2017 (%s)' % ka, NEG, 12.4, CIRUELA)
    w = (XF - M0 - 36 - 32) / 5
    for i, (a, b) in enumerate([('Recurrencia', 'más probable'), ('Duración', 'más larga'), ('Gravedad', 'mayor'), ('Umbral', 'más bajo para enfermar'), ('Demencia', 'más riesgo')]):
        x = M0 + 18 + i * (w + 8)
        h.caja(x, 508, x + w, 560, mezcla(CIRUELA, .11), r=6)
        h.t(x + w / 2, 530, a, NEG, 12.4, CIRUELA, 'c')
        h.t(x + w / 2, 547, b, REG, 10.8, TINTA, 'c')
    h.parrafo(M0 + 18, 584, XF - M0 - 36, 'Los propios autores advierten de que las cinco áreas están poco estudiadas y con problemas de método, y de que el curso es heterogéneo.',
              MED, 11.2, 15.6, VINO, 2)
    h.columna(XT, T0, M1, T1, [
        ('Los registros lo apoyan', 'Entre 20.350 personas ingresadas por primera vez, la recurrencia aumentó con cada episodio, en el unipolar y en el bipolar. Con los años, las dos tasas '
         'se igualaron (%s).' % k8),
        ('La comunidad no', 'En los 92 primeros episodios de Baltimore, el curso fue estable del primero a los siguientes (%s).' % ea),
        ('La trampa estadística', 'Quien nace más vulnerable tiene más episodios. Comparar a quien lleva seis con quien lleva uno compara personas distintas, no etapas (%s).' % ea),
        ('El umbral', 'El golpe que desencadena el episodio pierde peso hasta el noveno (%s; %s). Es el argumento más fuerte a favor del cambio dentro de la persona.' % (k0, p('acontecimiento'))),
        ('No hay ritmo propio', 'En una misma persona, el tiempo entre recurrencias fue muy variable (%s).' % so)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'A más episodios, más riesgo de otro. Es el mejor dato disponible para decidir cuánto mantener el tratamiento.'),
        ('Qué se discute', 'E2 frente a E4', 'Si la depresión es progresiva. Las cohortes hospitalarias con seguimiento largo dicen que sí, y la comunitaria, que no.'),
        ('Para la consulta', 'Orientación', 'Se cuentan los episodios antes de decidir la duración del tratamiento. No se dice que «cada depresión daña el cerebro»: no está '
         'demostrado.')])
    c.showPage()


def conversion(c, n):
    kb, an_, mu = (cita(x, n) for x in ('Kessing 2017b', 'Angst 2005', 'Musliner 2018'))
    h = Hoja(c, n, CAP, 'Cuando la unipolar deja de serlo: sobre todo en los dos primeros años',
             'Cerca de una de cada doce depresiones hospitalarias acaba en trastorno bipolar. El riesgo baja con el tiempo sin llegar a desaparecer.',
             'E · %s (31 estudios, 11 con análisis de supervivencia, 2017; E2), %s (406 ingresados, 1959 a 1985, 2005; E4), %s (91.587 personas, registro danés, 2018; E4)' % (kb, an_, mu))
    h.panel(M0, T0, XF, T1, 'Personas que pasan a bipolar cada año (%%; %s)' % kb)
    X, Y = _ejes(h, 92, 734, 190, 390, 10, 4, (0, 1, 2, 3, 4), (0, 1, 2, 5, 10), lambda q: '%d' % q, lambda q: '%d' % q)
    for a, b, v in [(0, 1, 3.9), (1, 2, 3.1), (2, 5, 1.0), (5, 10, .8)]:
        h.caja(X(a) + 1, Y(v), X(b) - 1, Y(0), mezcla(VINO, .85 if v > 2 else .5), r=2)
        h.t((X(a) + X(b)) / 2, Y(v) - 9, coma(v), NEG, 14, VINO, 'c')
    h.linea(X(0), Y(1.5), X(10), Y(1.5), OCRE, 2.2, (6, 4))
    h.t(X(10), Y(1.5) - 10, 'cohorte de Zúrich: 1,5 al año, constante (%s)' % an_, MED, 11.2, OCRE, 'd')
    h.t(734, 424, 'años desde el diagnóstico de depresión', REG, 10.4, GRIS, 'd')
    h.linea(M0 + 18, 438, XF - 18, 438)
    h.t(M0 + 18, 460, 'Quién cambia más (HR ajustada; %s)' % mu, NEG, 12.4, CIRUELA)
    _bosque(h, 330, 250, 490, 28, [('Padre o madre con trastorno bipolar', '', 2.60, 2.20, 3.07, CIRUELA), ('Ingreso en el primer episodio', '', 1.76, 1.63, 1.91, VINO),
                                   ('Depresión psicótica', '', 1.73, 1.48, 2.02, VINO), ('Psicosis no afectiva previa o simultánea', '', 1.73, 1.51, 1.99, VINO)], .9, 3.3, (1, 2, 3), 1)
    h.columna(XT, T0, M1, T1, [
        ('Parte es un error corregido', 'La conversión del primer año reúne manías nuevas e hipomanías que ya existían y no se preguntaron. La curva mezcla las dos.'),
        ('El total', 'En Dinamarca, la incidencia acumulada fue del 8,7 %% en mujeres y del 7,7 %% en hombres (%s).' % mu),
        ('Los más graves', 'En Zúrich, con ingresados seguidos veinte años, más de la mitad de los trastornos graves acabó siendo bipolar. El riesgo no se agotaba (%s).' % an_),
        ('¿Hay predictores?', 'El registro danés destaca cuatro. La revisión no encontró ninguno que se confirmara de forma consistente (%s).' % kb),
        ('Más en el otro atlas', 'La labilidad como señal del cambio a bipolar II está en la p. 105 del Atlas clínico-geométrico. Los marcadores de conversión, en sus pp. 260 y 261.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'La conversión existe, es minoritaria y se concentra al principio. Los antecedentes familiares de bipolaridad son el predictor más fuerte en la muestra mayor.'),
        ('Qué se discute', 'E2 frente a E4', 'Si el riesgo decrece o es constante. La revisión halla un descenso, y la cohorte de Zúrich, con enfermos más graves, no.'),
        ('Para la consulta', 'Orientación', 'La pregunta por la hipomanía se repite en cada episodio, también a un familiar. «Unipolar» es un diagnóstico provisional durante los '
         'primeros años.')])
    mk = cita('Martin-Key 2021', n)
    h.franja('Lo que ya estaba y no se vio', 'De 441 británicos con un diagnóstico de depresión mayor de los últimos cinco años, el 31 % cumplía criterios de trastorno bipolar en la entrevista CIDI ({}). La muestra se reclutó en línea y la CIDI no equivale a '
             'un diagnóstico clínico: la cifra invita a volver a preguntar, no mide la prevalencia.'.format(mk), 'Empírica · E4', '%s (Delta, 924 personas, 2021; E4)' % mk)
    c.showPage()


def suicidio(c, n):
    bo, no, ha, st = (cita(x, n) for x in ('Bostwick 2000', 'Nordentoft 2011', 'Hawton 2013', 'Ducasse 2018'))
    h = Hoja(c, n, CAP, 'El suicidio: ni un 15 % ni una cifra igual para todos',
             'El riesgo a lo largo de la vida va del 2 % en pacientes ambulatorios y mixtos al 9 % en los ingresados por conducta suicida.',
             'E · %s (metaanálisis, 2000; E2), %s (176.347 personas, hasta 36 años de seguimiento, 2011; E4), %s (19 estudios, 2013; E2), %s (15 estudios, 2018; E2)' % (bo, no, ha, st))
    h.panel(M0, T0, XF, T1, 'Personas con un trastorno afectivo que mueren por suicidio (%%; %s)' % bo)
    for i, (a, v, col, tx) in enumerate([('Ingresados por riesgo suicida', 8.6, CIRUELA, '8,6'), ('Ingresados por otro motivo o sin especificar', 4.0, VINO, '4,0'),
                                         ('Ambulatorios e ingresados', 2.2, OCRE, '2,2'), ('Población sin trastorno afectivo', .5, GRIS, 'menos de 0,5')]):
        y = 196 + i * 32
        h.t(300, y + 4, a, MED, 11.6, TINTA, 'd')
        h.caja(312, y - 12, 312 + v * 26, y + 12, mezcla(col, .87), r=3)
        h.t(312 + v * 26 + 10, y + 5, tx, NEG, 14, col)
    X15 = 312 + 15 * 26
    h.linea(X15, 180, X15, 306, mezcla(GRIS, .8), 1.4, (4, 3))
    h.t(X15 - 8, 268, 'el 15 % que se citó', REG, 10.4, GRIS, 'd')
    h.t(X15 - 8, 282, 'durante treinta años', REG, 10.4, GRIS, 'd')
    h.linea(M0 + 18, 322, XF - 18, 322)
    h.t(M0 + 18, 344, 'Qué se asocia al suicidio entre personas deprimidas (OR; %s)' % ha, NEG, 12.4, CIRUELA)
    _bosque(h, 300, 280, 372, 30, [('Intento previo', '', 4.84, 3.26, 7.20, CIRUELA), ('Mayor gravedad', '', 2.20, 1.05, 4.60, VINO), ('Desesperanza', '', 2.20, 1.49, 3.23, VINO),
                                   ('Consumo de alcohol o drogas', '', 2.17, 1.77, 2.66, VINO), ('Ser hombre', '', 1.76, 1.08, 2.86, OCRE), ('Ansiedad', '', 1.59, 1.03, 2.45, OCRE),
                                   ('Familiar con enfermedad psiquiátrica', '', 1.41, 1.00, 1.97, OCRE)], .9, 8, (1, 2, 5), 1)
    h.t(M0 + 18, 616, 'Los factores dependen unos de otros, y la revisión no pudo separar sus efectos.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('De dónde salió el 15 %', 'De contar qué parte de los muertos había muerto por suicidio, en vez de qué parte de los enfermos. En los jóvenes, que mueren poco de otra cosa, la cifra se infla '
         '(BO).'.replace('BO', bo)),
        ('El registro danés', 'Tras el primer contacto con psiquiatría, el riesgo absoluto en hombres con depresión unipolar fue del 6,67 %%, frente al 0,72 %% de la población. En mujeres, del 3,77 %% frente al 0,26 %% (%s).' % no),
        ('La autolesión', 'Haberse autolesionado duplicó el riesgo en el registro (%s). El intento previo es el factor más fuerte en la revisión (%s).' % (no, ha)),
        ('Anhedonia', 'Se asoció a las ideas suicidas también al controlar la depresión (%s; %s).' % (st, p('anhedonia'))),
        ('Otras láminas', 'La edad y el antidepresivo se tratan en la %s. El litio y el suicidio, en las pp. 827 a 830 del Atlas clínico-geométrico.' % p('suicidioedad'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'El riesgo es mucho mayor que en la población y crece con la intensidad de la atención que se necesitó.'),
        ('Qué no demuestra', 'Límite', 'Quién se suicidará. Ningún factor, ni la suma de todos, predice el caso individual de forma fiable (%s).' % bo),
        ('Para la consulta', 'Orientación', 'Se pregunta siempre y de forma directa. Se actúa sobre lo modificable: gravedad, desesperanza, alcohol, ansiedad y acceso a los medios.')])
    fr = tuple(cita(x, n) for x in ('Carter 2017', 'McHugh 2019'))
    h.franja('Las escalas no predicen', 'De cada cien personas que una escala clasifica como de alto riesgo, entre cinco y seis mueren después por suicidio (5,5 %; IC 95 %: 3,9 a 7,9) ({0}). Solo el 41 % de quienes murieron por suicidio había expresado antes ideas suicidas ({1}). No expresarlas no descarta el riesgo.'.format(*fr),
             'Empírica · E2', '{0} (2017; E2), {1} (2019; E2)'.format(*fr))
    c.showPage()


def buenfinal(c, n):
    ea, ro, st, wa = (cita(x, n) for x in ('Eaton 2008', 'Rottenberg 2018', 'Steinert 2014', 'Wakefield 2013'))
    h = Hoja(c, n, CAP, 'Veintitrés años después: la mitad no volvió a deprimirse',
             'La idea de una enfermedad crónica y recurrente describe a una parte de los pacientes. Otra parte se cura, y se ha estudiado muy poco.',
             'E · %s (92 primeros episodios entre 3.481 residentes de Baltimore, 1981 a 2004, 2008; E4), %s (12 cohortes, 4.009 personas, 2014; E2), %s (2013; E4)  |  H · %s (revisión, 2018; '
             'E6)' % (ea, st, wa, ro))
    h.panel(M0, T0, XF, T1, 'Qué fue de cien personas tras su primer episodio de depresión (%s)' % ea)
    for k in range(100):
        col = SALVIA if k < 50 else (OCRE if k < 85 else VINO)
        h.punto(M0 + 34 + (k % 10) * 25, 200 + (k // 10) * 25, 9.4, col)
    for y, v, a, b, col in [(206, '50', 'se recuperaron y no tuvieron otro episodio', 'en los 23 años de seguimiento', SALVIA), (306, '35', 'tuvieron más episodios', 'con periodos de recuperación entre ellos', OCRE),
                            (394, '15', 'no pasaron ni un año entero sin episodio', 'curso sin remisión', VINO)]:
        h.t(384, y + 22, v, NEG, 38, col, 'd')
        h.t(400, y + 8, a, NEG, 13.4, TINTA)
        h.t(400, y + 26, b, REG, 11.2, GRIS)
    h.linea(M0 + 18, 456, XF - 18, 456)
    h.t(M0 + 18, 478, 'Doce cohortes de la comunidad y de atención primaria, de 3 a 49 años de seguimiento (%s)' % st, NEG, 12.4, CIRUELA)
    X = lambda v: 260 + v * 4.7
    for q in (0, 25, 50, 75, 100):
        h.linea(X(q), 490, X(q), 592, mezcla(HUMO, .5), .7)
        h.t(X(q), 608, '%d %%' % q, REG, 10, GRIS, 'c')
    for i, (a, lo, hi, col) in enumerate([('Se recupera alguna vez', 70, 85, AZUL), ('Recuperación estable', 35, 60, SALVIA), ('Curso crónico', 10, 17, VINO)]):
        y = 508 + i * 32
        h.t(246, y + 4, a, MED, 11.8, TINTA, 'd')
        h.caja(X(lo), y - 10, X(hi), y + 10, col, r=5)
        h.t(X(hi) + 10, y + 5, '%d a %d %%' % (lo, hi), NEG, 12.4, col)
    h.columna(XT, T0, M1, T1, [
        ('Una muestra sin filtro', 'Son vecinos de Baltimore que enfermaron durante el estudio. No llegaron por ingreso ni por consulta, y eso evita el sesgo de los hospitales (%s).' % ea),
        ('Una muestra pequeña', 'Fueron 92 casos. Los porcentajes tienen un margen amplio, y pocos rasgos anunciaron el desenlace.'),
        ('El silencio sobre los curados', 'Una relectura de la epidemiología concluye que el carácter crónico está sobrestimado, y que apenas se ha investigado a quien queda bien (%s).' % ro),
        ('Quién podría ser', 'Los episodios breves y sin complicaciones recurrieron poco: 3,4 %% al año, frente al 14,6 %% del resto (%s; %s).' % (wa, p('umbral'))),
        ('Lo que mide la palabra', 'No recaer no equivale a vivir bien. Se propone medir también el buen funcionamiento, más allá de los síntomas (%s).' % ro)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'Cerca de la mitad de los primeros episodios de la comunidad no se repite. Uno de cada seis o siete se cronifica.'),
        ('Qué no demuestra', 'Límite', 'Quién forma parte de cada grupo al empezar. Tampoco si el tratamiento cambió las proporciones.'),
        ('Para la consulta', 'Orientación', 'Es legítimo decir a quien sufre su primera depresión que tiene tantas posibilidades de no volver a pasarla como de repetirla.')])
    fr = tuple(cita(x, n) for x in ('Reutfors 2018',))
    h.franja('Los que no responden', 'En los registros suecos, el 13 % de 118.774 pacientes tratados cumplió criterios de resistencia. Su mortalidad por causas externas, que incluyen el suicidio y los accidentes, fue casi el doble que la de los demás (HR 1,97; IC 95 %: 1,69 a 2,29) ({0}).'.format(*fr),
             'Empírica · E4', '{0} (118.774, 2018; E4)'.format(*fr))
    c.showPage()


def sintesis14(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 14  ·  SÍNTESIS', 'Episodio, recurrencia y cronicidad: tres destinos para una misma palabra',
             'La mitad de los primeros episodios no se repite, un tercio recurre y uno de cada seis o siete se cronifica. El hospital ve sobre todo a los dos últimos.',
             'El pronóstico de la depresión depende de dónde se mire. En la comunidad es mejor de lo que dicen los manuales. En el hospital, el número de episodios y lo que queda tras cada '
             'uno pesan más que el diagnóstico.',
             [('Establecido', [
                 ('Entre el 16 y el 21 % de los adultos estadounidenses ha tenido una depresión mayor.', 'E4 · ' + r('Kessler 2003', 'Hasin 2018')),
                 ('El episodio dura de tres a seis meses de mediana. Casi uno de cada cinco sigue enfermo a los dos años.', 'E4 · ' + r('Spijker 2002', 'ten Have 2017', 'Keller 1992')),
                 ('A quince años, recae el 85 % en atención especializada. En la población, el 42 % a los veinte.', 'E2 y E4 · ' + r('Hardeveld 2010', 'Hardeveld 2013')),
                 ('Los síntomas residuales adelantan la recaída más que la historia de episodios.', 'E4 · ' + r('Judd 1998b')),
                 ('La conversión a bipolar se concentra en los dos primeros años.', 'E2 · ' + r('Kessing 2017b')),
                 ('El suicidio alcanza del 2 al 9 % según la gravedad de la muestra. El intento previo es el factor más fuerte.', 'E2 · ' + r('Bostwick 2000', 'Hawton 2013'))]),
              ('En discusión', [
                  ('Si la depresión es progresiva. Los registros hospitalarios lo apoyan y la cohorte comunitaria no.', 'E2 frente a E4 · ' + r('Kessing 2017a') + ' frente a ' + r('Eaton 2008')),
                  ('Si el riesgo de conversión desciende o se mantiene toda la vida.', 'E2 frente a E4 · ' + r('Kessing 2017b') + ' frente a ' + r('Angst 2005')),
                  ('Si hay predictores fiables de bipolaridad. El registro mayor señala cuatro y la revisión, ninguno constante.', 'E4 frente a E2 · ' + r('Musliner 2018') + ' frente a ' + r('Kessing 2017b')),
                  ('Si las encuestas exageran o se quedan cortas. El seguimiento desde el nacimiento da el doble.', 'E4 · ' + r('Moffitt 2010')),
                  ('Si el residuo es enfermedad activa, rasgo previo o efecto del tratamiento.', 'E4 · ' + r('Judd 1998b', 'Judd 2000'))]),
              ('Abierto', [
                  ('Cómo reconocer al empezar a quien no volverá a enfermar.', 'E4 y E6 · ' + r('Eaton 2008', 'Rottenberg 2018')),
                  ('Si tratar el residuo cambia el curso. Falta la prueba aleatorizada en estas fuentes.', 'Laguna de estas fuentes · ' + p('residuo')),
                  ('El curso de cada forma por separado. Las cohortes reúnen melancólicas, atípicas, ansiosas y reactivas.', 'Laguna de estas fuentes · ' + p('duracion', 'recurrir')),
                  ('Cuánto protege el tratamiento prolongado. Se aborda con los ensayos de mantenimiento.', 'Capítulo 15'),
                  ('Cómo predecir el suicidio en una persona concreta. Ningún factor lo consigue.', 'E2 · ' + r('Bostwick 2000'))])],
             'Resumen de las %s' % p('poblacion', 'duracion', 'recurrir', 'residuo', 'progresion', 'conversion', 'suicidio', 'buenfinal'))
