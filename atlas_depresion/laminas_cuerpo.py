"""Capítulo 11, cuerpo y sustancias: depresión en la enfermedad médica y su tratamiento, inflamación de bajo grado, antiinflamatorios, depresión
inducida, alcohol, y metanfetamina y chemsex.

A texto completo: Raison 2013, Osimo 2019, Íncera-Fernández 2021, Pettinati 2010 (resultados), OMS 2026 (pp. 411, 412, 542 y 543). El resto se cita por su resumen."""
from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO, REG, MED, NEG)
from laminas_edades import _par
from laminas_mixta import _pal
from laminas_reproductiva import _bosque, coma
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 11  ·  CUERPO Y SUSTANCIAS'


def medica(c, n):
    th, ha, mi, an, ud, w = (cita(x, n) for x in ('Thombs 2006', 'Hackett 2014', 'Mitchell 2011', 'Anderson 2001', 'Udina 2012', 'OMS 2026'))
    h = Hoja(c, n, CAP, 'Depresión y enfermedad médica: la cifra depende de cómo se pregunte',
             'Entre uno de cada diez y uno de cada tres enfermos médicos tiene depresión. El cansancio, el insomnio y la falta de apetito puntúan en los cuestionarios '
             'aunque los cause la enfermedad.',
             'E · %s (infarto, 2006; E2), %s (ictus, 61 estudios, 25.488 personas, 2014; E2), %s (cáncer, 94 estudios con entrevista, 2011; E2), %s (diabetes, 42 estudios, 2001; '
             'E2), %s (interferón, 26 estudios, 2012; E2)  |  F · %s, pp. 542 y 543' % (th, ha, mi, an, ud, w))
    h.panel(M0, T0, XF, T1, 'Porcentaje de pacientes con depresión, según enfermedad y método')
    x0, an_ = 300, 320
    X = lambda v: x0 + an_ * v / 45.
    for q in (0, 10, 20, 30, 40):
        h.linea(X(q), 182, X(q), 520, GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(X(q), 536, '%d %%' % q, REG, 9.8, GRIS, 'c')
    h.punto(M0 + 26, 556, 5.5, VINO)
    h.t(M0 + 37, 560, 'entrevista diagnóstica', REG, 10.6, GRIS)
    h.punto(212, 556, 5.5, OCRE)
    h.t(223, 560, 'cuestionario, con su punto de corte', REG, 10.6, GRIS)
    h.punto(430, 556, 5.5, GRIS)
    h.t(441, 560, 'métodos mezclados. Barras, IC del 95 %', REG, 10.6, GRIS)
    y = 196
    for et, fl in [('Infarto (%s)' % th, [('entrevista', 19.8, 19.1, 20.6, VINO), ('BDI de 10 o más', 31.1, 29.2, 33.0, OCRE), ('HADS de 8 o más', 15.5, 13.2, 18.0, OCRE),
                                          ('HADS de 11 o más', 7.3, 5.5, 9.3, OCRE)]),
                   ('Diabetes (%s)' % an, [('entrevista', 11, 0, 0, VINO), ('cuestionario', 31, 0, 0, OCRE)]),
                   ('Cáncer (%s)' % mi, [('oncología, entrevista', 16.3, 13.4, 19.5, VINO), ('paliativos, entrevista', 16.5, 13.1, 20.3, VINO)]),
                   ('Ictus (%s)' % ha, [('conjunto', 31, 28, 35, GRIS), ('a los cinco años', 23, 14, 31, GRIS)]),
                   ('Interferón en hepatitis C (%s)' % ud, [('a las 24 semanas', 25, 16, 35, VINO), ('a las 48 semanas', 28, 17, 42, VINO)])]:
        h.t(M0 + 18, y + 4, et, NEG, 11.4, CIRUELA)
        if len(et) > 24:
            y += 17
        for s, v, a, b, col in fl:
            h.t(x0 - 12, y + 4, s, MED, 11, TINTA, 'd')
            if b:
                h.linea(X(a), y, X(b), y, col, 2.4)
            h.punto(X(v), y, 6.2, col)
            h.t(XF - 18, y + 4, '%s %%%s' % (coma(v, 1 if v % 1 else 0), ' (%s a %s)' % (coma(a, 1 if a % 1 else 0), coma(b, 1 if b % 1 else 0)) if b else ''), MED, 10.8, col, 'd')
            y += 23
        y += 9
    h.parrafo(M0 + 18, 586, XF - M0 - 36, 'El interferón es el experimento humano más claro: ningún paciente estaba deprimido al empezar y uno de cada cuatro lo estaba a los seis '
              'meses. El antecedente de depresión multiplicó el riesgo (OR 3,96).', REG, 11, 15, TINTA, 2)
    h.columna(XT, T0, M1, T1, [
        ('Primaria o secundaria', 'La CIE-11 separa el síndrome del estado de ánimo secundario, que es consecuencia fisiológica directa de una enfermedad. Se apoya en la '
         'relación temporal y en rasgos atípicos, como una edad de inicio inusual (%s).' % w),
        ('Y la reacción', 'Deprimirse al saber que se tiene un cáncer no es un síndrome secundario. Sin conexión fisiológica, se diagnostica la depresión o el trastorno '
         'de adaptación (%s).' % w),
        ('Qué buscar', 'Hipotiroidismo, Cushing, Addison, hiponatremia, déficit de vitamina B12 y lupus figuran entre las causas que enumera el manual (%s).' % w),
        ('Tras el ictus', 'A los cinco años la frecuencia es del 23 %%, frente al 31 %% del conjunto. La cifra global no ha cambiado entre dos revisiones separadas por casi un decenio (%s).' % ha),
        ('En la diabetes', 'La razón de posibilidades de depresión es el doble que sin ella, con cualquier método y en ambos sexos (%s).' % an)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'Con el mismo infarto, la cifra va del 7 al 31 % según el instrumento. Comparar enfermedades con métodos distintos no tiene '
         'sentido.'),
        ('Qué no demuestra', 'Límite', 'Que la enfermedad cause la depresión, salvo en casos como el del interferón, donde el orden temporal es conocido.'),
        ('Para la consulta', 'Orientación', 'En el enfermo médico pesan más la anhedonia, la culpa y la desesperanza que el cansancio o el peso. Se piden TSH, sodio y vitamina '
         'B12.')])
    c.showPage()


def cuerpotrata(c, n):
    ra, gl, le, oc, he, be, ka = (cita(x, n) for x in ('Rayner 2010', 'Glassman 2002', 'Lespérance 2007', "O'Connor 2010", 'Hedayati 2017', 'Berkman 2003', 'Katon 2010'))
    h = Hoja(c, n, CAP, 'Tratar la depresión del enfermo médico: mejora el ánimo, no el pronóstico',
             'El antidepresivo supera al placebo en el conjunto de los ensayos. En la insuficiencia cardíaca y en la renal, dos ensayos grandes no encontraron ninguna '
             'ventaja.',
             'E · %s (Cochrane, 51 ensayos, 2010; E2), %s (SADHART, 2002; E3), %s (CREATE, 284 pacientes, 2007; E3), %s (SADHART-CHF, 469, 2010; E3), %s (CAST, 201, 2017; E3), %s '
             '(ENRICHD, 2.481, 2003; E3), %s (214, 2010; E3)' % (ra, gl, le, oc, he, be, ka))
    h.panel(M0, T0, XF, T1, 'Con fármaco y con placebo: porcentaje de pacientes que mejoran en la enfermedad coronaria')
    for i, (s, a, b) in enumerate([('Mejoría global (%s)' % gl, 67, 53), ('con episodios previos', 72, 51), ('grave y con dos o más previos', 78, 45),
                                   ('Respuesta (%s)' % le, 52.8, 40.1), ('Remisión (%s)' % le, 35.9, 22.5)]):
        _par(h, 194 + i * 26, s, a, b, 260, 430, 90, SALVIA, GRIS, 250)
    h.punto(530, 318, 5.5, SALVIA)
    h.t(541, 322, 'sertralina o citalopram', REG, 10.6, GRIS)
    h.punto(680, 318, 5.5, GRIS)
    h.t(691, 322, 'placebo', REG, 10.6, GRIS)
    h.linea(M0 + 18, 336, XF - 18, 336)
    h.t(M0 + 18, 357, 'Diferencia de puntuación frente a placebo a las doce semanas', NEG, 12.4, CIRUELA)
    _bosque(h, 280, 300, 386, 34, [('Enfermedad coronaria', 'citalopram, HRSD-24 (%s)' % le, -3.3, -5.85, -.80, SALVIA),
                                   ('Insuficiencia cardíaca', 'sertralina, HRSD (%s)' % oc, -.4, -1.7, .92, GRIS),
                                   ('Insuficiencia renal', 'sertralina, QIDS (%s)' % he, .1, -1.1, 1.3, GRIS)], -6.5, 2, (-6, -4, -2, 0, 2), 0, log=False)
    h.t(M0 + 18, 500, 'Escalas distintas: importa si el intervalo cruza el cero, no la distancia. En CREATE, intervalo del 96,7 %.', REG, 10.4, GRIS)
    h.linea(M0 + 18, 514, XF - 18, 514)
    h.t(M0 + 18, 535, 'Supervivencia sin nuevo infarto a los 29 meses, con psicoterapia o sin ella (%s)' % be, NEG, 12.4, CIRUELA)
    for i, (s, v, col) in enumerate([('Intervención psicosocial', 75.8, SALVIA), ('Atención habitual', 75.9, GRIS)]):
        y = 560 + i * 28
        h.t(238, y + 4, s, MED, 11.4, TINTA, 'd')
        h.caja(250, y - 9, 250 + 4.4 * 100, y + 10, mezcla(HUMO, .18), r=3)
        h.caja(250, y - 9, 250 + 4.4 * v, y + 10, mezcla(col, .8), r=3)
        h.t(250 + 4.4 * v - 10, y + 5, coma(v) + ' %', NEG, 12, BLANCO, 'd')
    h.columna(XT, T0, M1, T1, [
        ('En conjunto', 'La razón de posibilidades de respuesta es de 2,33 (IC 95 %%: 1,80 a 3,00). Los autores advierten que el sesgo de publicación probablemente la '
         'exagera (%s).' % ra),
        ('Seguridad en el corazón', 'Tras un infarto o una angina inestable, la sertralina no cambió la fracción de eyección, las extrasístoles ni el intervalo QT '
         '(%s).' % gl),
        ('A quién ayuda', 'La ventaja fue mayor en quienes ya habían tenido episodios. En el conjunto de SADHART, la escala de Hamilton no mejoró de forma significativa '
         '(%s).' % gl),
        ('Psicoterapia', 'En CREATE, la terapia interpersonal no mejoró el seguimiento clínico solo. En ENRICHD, la cognitiva redujo algo los síntomas (%s, %s).' % (le, be)),
        ('Una enfermera que coordina', 'Tratar a la vez la depresión, la diabetes y la cardiopatía mejoró al año la glucemia, la tensión, el colesterol y el ánimo '
         '(%s).' % ka)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'En la enfermedad coronaria, sertralina y citalopram son útiles, sobre todo en la depresión recurrente. Sertralina se toleró sin daño '
         'cardíaco.'),
        ('Qué no demuestra', 'Límite', 'Que tratar la depresión alargue la vida del coronario. ENRICHD buscó ese efecto en 2.481 pacientes y no lo halló.'),
        ('Para la consulta', 'Orientación', 'Una depresión que ya existía antes del infarto se trata sin esperar. En la insuficiencia cardíaca o renal, se revisa la '
         'respuesta a las 8 o 12 semanas y se retira lo inútil.')])
    c.showPage()


def inflamacion(c, n):
    o, m, u = (cita(x, n) for x in ('Osimo 2019', 'Milaneschi 2021', 'Udina 2012'))
    h = Hoja(c, n, CAP, 'Inflamación de bajo grado: uno de cada cuatro, y unos síntomas más que otros',
             'La proteína C reactiva está elevada en una minoría de los deprimidos y también en muchos sanos. Se asocia al apetito y al cansancio con más fuerza que a la '
             'tristeza.',
             'E · %s (37 estudios, 13.541 pacientes y 155.728 controles, 2019; E2), %s (UK Biobank, 147.478 personas, y NESDA, 2.905, 2021; E4), %s (26 estudios, 2012; E2)' % (o, m, u))
    h.panel(M0, T0, XF, T1, 'Cuántos deprimidos tienen la proteína C reactiva elevada (%s)' % o)
    for i, (s, z, v, a, b, orr) in enumerate([('Más de 3 mg/l', 'inflamación de bajo grado', 27, 21, 34, '1,46 (1,22 a 1,75)'),
                                              ('Más de 1 mg/l', 'elevación leve', 58, 47, 69, '1,47 (1,18 a 1,82)')]):
        y0 = 184 + i * 66
        h.t(M0 + 18, y0 + 18, s, NEG, 15, CIRUELA)
        h.t(M0 + 18, y0 + 35, z, REG, 11, GRIS)
        for k in range(100):
            x, y = 230 + (k // 4) * 13.6, y0 + 4 + (k % 4) * 12.6
            h.punto(x, y, 4.7, VINO if k < v else mezcla(HUMO, .45))
        h.t(588, y0 + 16, '%d %%' % v, NEG, 20, VINO)
        h.t(588, y0 + 33, '%d a %d' % (a, b), REG, 10.6, GRIS)
        h.t(XF - 18, y0 + 14, 'OR frente a controles', REG, 10.2, GRIS, 'd')
        h.t(XF - 18, y0 + 31, orr, MED, 11, TINTA, 'd')
    h.linea(M0 + 18, 318, XF - 18, 318)
    h.t(M0 + 18, 339, 'Con qué síntomas se asocia, en población (%s; OR por unidad de PCR)' % m, NEG, 12.4, CIRUELA)
    _bosque(h, 280, 300, 366, 21, [('Cambio del apetito', '', 1.25, 1.23, 1.28, VINO), ('Cansancio', '', 1.12, 1.11, 1.14, VINO), ('Ánimo deprimido', '', 1.06, 1.05, 1.08, OCRE),
                                   ('Irritabilidad', '', 1.06, 1.05, 1.08, GRIS), ('Problemas de sueño', '', 1.05, 1.04, 1.06, OCRE),
                                   ('Preocupación sin control', '', 1.03, 1.02, 1.04, GRIS)], .95, 1.6, (), 1, base=600)
    h.t(M0 + 18, 502, 'En NESDA, que distingue el sentido del cambio', NEG, 11.4, AZUL)
    _bosque(h, 280, 300, 524, 21, [('PCR y dormir de más', '', 1.27, 1.13, 1.43, AZUL), ('PCR y comer de más', '', 1.21, 1.08, 1.35, AZUL),
                                   ('IL-6 y anhedonia', '', 1.30, 1.12, 1.52, AZUL), ('IL-6 y comer de menos', '', 1.45, 1.18, 1.79, AZUL)], .95, 1.6, (1, 1.2, 1.4, 1.6), 1)
    h.columna(XT, T0, M1, T1, [
        ('Qué no la explica', 'La proporción no se asoció a la edad, al índice de masa corporal, al origen étnico, al tratamiento antidepresivo ni al lugar donde se reclutó '
         'a los pacientes (%s).' % o),
        ('Un exceso modesto', 'Frente a controles emparejados, la razón de posibilidades es de 1,46. La mayoría de los deprimidos no tiene inflamación por este criterio '
         '(%s).' % o),
        ('¿Causa?', 'La predisposición genética a una mayor actividad de la interleucina 6 se asoció al cansancio y a los problemas de sueño. Los autores hablan de una causa '
         'posible (%s).' % m),
        ('La prueba del interferón', 'Quienes partían con la interleucina 6 más alta tuvieron más depresión durante el tratamiento de la hepatitis C (%s).' % u),
        ('Con la forma metabólica', 'El perfil con apetito y sueño aumentados y su carga genética se exponen en la %s.' % p('inmunometabolica'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'Hay un subgrupo con inflamación leve, cercano a la cuarta parte. La asociación con el apetito y el cansancio es mayor que con el '
         'ánimo.'),
        ('Qué no demuestra', 'Límite', 'Que exista una depresión inflamatoria con límites propios. Un valor de 3 mg/l es un corte convencional y se altera con cualquier '
         'infección.'),
        ('Para la consulta', 'Orientación', 'Una PCR alta obliga a buscar otra causa: infección, obesidad, tabaco o enfermedad inflamatoria. No sirve para diagnosticar la '
         'depresión.')])
    c.showPage()


def antiinflamatorio(c, n):
    ra, ko, ka, hr, uh = (cita(x, n) for x in ('Raison 2013', 'Köhler-Forsberg 2019', 'Kappelmann 2018', 'Hellmann-Regen 2022', 'Uher 2014'))
    h = Hoja(c, n, CAP, 'Tratar la inflamación: el infliximab ayudó a unos y perjudicó a otros',
             'El ensayo que debía probar la hipótesis fue negativo en su conjunto. Al separar a los pacientes por la proteína C reactiva, el fármaco y el placebo '
             'intercambiaron sus papeles.',
             'E · %s (60 pacientes, 2013; E3), %s (36 ensayos, 2019; E2), %s (ensayos en enfermedad inflamatoria crónica, 2018; E2), %s (173 pacientes, 2022; E3), %s (GENDEP, 241 '
             'pacientes, 2014; E3, análisis secundario)' % (ra, ko, ka, hr, uh))
    h.panel(M0, T0, XF, T1, 'Respuesta a infliximab y a placebo según la PCR inicial, en depresión resistente (%s)' % ra)
    x0, yb = 116, 392
    Y = lambda v: yb - 2.7 * v
    for q in (0, 20, 40, 60):
        h.linea(x0 - 10, Y(q), 520, Y(q), GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(x0 - 16, Y(q) + 4, '%d %%' % q, REG, 10, GRIS, 'd')
    for g, (s, z, fl) in enumerate([('Todos', '60 pacientes', [(50, '', VINO), (50, '', GRIS)]), ('PCR de 5 o menos', '38 pacientes', [(41, '7 de 17', VINO), (57, '12 de 21', GRIS)]),
                                    ('PCR mayor de 5', '22 pacientes', [(62, '8 de 13', VINO), (33, '3 de 9', GRIS)])]):
        x = x0 + 12 + g * 138
        for k, (v, d, col) in enumerate(fl):
            xx = x + k * 54
            h.caja(xx, Y(v), xx + 48, yb, mezcla(col, .82), r=3)
            h.t(xx + 24, Y(v) - 7, '%d %%' % v, NEG, 13, col, 'c')
            if d:
                h.t(xx + 24, yb - 8, d, MED, 9.8, BLANCO, 'c')
        h.t(x + 51, yb + 18, s, NEG, 11.6, TINTA, 'c')
        h.t(x + 51, yb + 32, z, REG, 10.2, GRIS, 'c')
    h.punto(552, 196, 6, VINO)
    h.t(564, 200, 'Infliximab, tres infusiones', MED, 11, TINTA)
    h.punto(552, 216, 6, GRIS)
    h.t(564, 220, 'Placebo', MED, 11, TINTA)
    h.parrafo(546, 248, XF - 18 - 546, 'La interacción con la PCR fue significativa (p = 0,01). Las diferencias dentro de cada grupo no lo fueron: p = 0,33 y p = 0,19. A las doce '
              'semanas, el efecto fue de 0,41 a favor de infliximab con PCR alta y de 0,82 a favor de placebo con PCR baja.', REG, 11.2, 15.4, TINTA, 12)
    h.linea(M0 + 18, 436, XF - 18, 436)
    h.t(M0 + 18, 457, 'Metaanálisis: reducción de síntomas frente a placebo (DME)', NEG, 12.4, CIRUELA)
    _bosque(h, 300, 270, 484, 26, [('Añadido al antidepresivo (%s)' % ko, '', -.64, -.88, -.40, SALVIA), ('Antiinflamatorio solo (%s)' % ko, '', -.41, -.60, -.22, SALVIA),
                                   ('Anticitocinas (%s)' % ka, '', -.40, -.59, -.22, AZUL), ('Solo anti-TNF (%s)' % ka, '', -.33, -.60, -.06, AZUL)],
            -1, .2, (-1, -.5, 0), 0, log=False)
    h.t(M0 + 18, 612, 'Todos los ensayos de %s tenían un riesgo de sesgo alto. Los de %s medían el ánimo como resultado secundario.' % (ko, ka), REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Qué mejoró', 'Con PCR mayor de 5, infliximab redujo más la anhedonia, la inhibición, el ánimo deprimido, la ansiedad psíquica y la ideación suicida (%s).' % ra),
        ('Una muestra pequeña', 'También incluía algún caso de depresión bipolar. Los autores admiten que pudo dar un falso positivo '
         '(%s).' % ra),
        ('Minociclina', 'En 173 pacientes con depresión resistente, añadir 200 mg al día durante seis semanas no superó al placebo: 1,46 puntos (−1,04 a 3,96) '
         '(%s).' % hr),
        ('¿Elegir el antidepresivo?', 'Con PCR menor de 1 fue mejor escitalopram, y con PCR más alta, nortriptilina. Fueron unos tres puntos de la MADRS en cada sentido '
         '(%s).' % uh),
        ('En la depresión bipolar', 'Los antiinflamatorios añadidos se revisan en el Atlas clínico-geométrico, p. 819.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'Bloquear el factor de necrosis tumoral no sirve para toda depresión resistente. Si ayuda, será a un subgrupo.'),
        ('Qué se discute', 'E2 y E3', 'Los metaanálisis dan efectos altos con ensayos pequeños y sesgados. El ensayo de minociclina, mayor, fue negativo.'),
        ('Para la consulta', 'Orientación', 'No se prescribe un antiinflamatorio para la depresión fuera de un ensayo. En quien ya lo necesita por otra enfermedad, el ánimo '
         'puede mejorar.')])
    c.showPage()


def inducida(c, n):
    w, br, mc, mk, s7, s0, ga = (cita(x, n) for x in ('OMS 2026', 'Brown 1988', 'McGregor 2005', 'McKetin 2011', 'Schuckit 1997', 'Schuckit 2007', 'Gawin 1986'))
    h = Hoja(c, n, CAP, 'Depresión inducida o independiente: el diagnóstico necesita semanas',
             'Muchos síntomas depresivos se van con la abstinencia. El manual pide comparar fechas y propone un mes como orientación, sin convertirlo en regla.',
             'F · %s, pp. 411 y 412  |  E · %s (191 pacientes, 1988; E4), %s (21 ingresados y 9 controles, 2005; E4), %s (400 personas, 2011; E4), %s (2.945 personas, 1997; E4), %s '
             '(2007; E4), %s (30 pacientes, 1986; E5)' % (w, br, mc, mk, s7, s0, ga))
    h.panel(M0, T0, XF, T1, 'Qué pasa con la depresión en las primeras semanas sin consumo')
    x0, x1 = 210, 730
    X = lambda d: x0 + (x1 - x0) * d / 35.
    h.caja(X(28), 176, X(35), 414, mezcla(SALVIA, .13), r=3)
    for d in (0, 7, 14, 21, 28):
        h.linea(X(d), 176, X(d), 414, mezcla(HUMO, .5), .7)
        h.t(X(d), 430, 'día %d' % d, REG, 10, GRIS, 'c')
    h.t(X(31.5), 430, 'un mes o más', MED, 10, SALVIA, 'c')
    h.t(M0 + 18, 200, 'Alcohol', NEG, 12.6, VINO)
    h.t(M0 + 18, 216, 'Hamilton de 20 o más (%s)' % br, REG, 10.6, GRIS)
    Y = lambda v: 284 - v * 2
    h.linea(X(1), Y(42), X(28), Y(6), mezcla(VINO, .5), 2.4, (5, 4))
    for d, v in ((1, 42), (28, 6)):
        h.punto(X(d), Y(v), 7.5, VINO)
        h.t(X(d) + 13, Y(v) + (-6 if d > 9 else -4), '%d %%' % v, NEG, 14, VINO)
    h.t(X(10), Y(42) + 6, 'la mayor caída, en la segunda semana', REG, 10.6, TINTA)
    h.linea(x0, 290, x1, 290)
    h.t(M0 + 18, 318, 'Metanfetamina', NEG, 12.6, AZUL)
    h.t(M0 + 18, 334, 'gravedad de la abstinencia', REG, 10.6, GRIS)
    h.t(M0 + 18, 348, '(%s), trazo esquemático' % mc, REG, 10.6, GRIS)
    h.linea(X(1), 310, X(8), 394, AZUL, 3)
    h.linea(X(8), 394, X(21), 399, AZUL, 3)
    h.linea(x0, 404, X(21), 404, GRIS, 1.2, (3, 3))
    h.t(X(4.5), 318, 'Fase aguda, de 7 a 10 días: sueño y apetito aumentados y depresión', MED, 10.8, TINTA)
    h.t(X(9.5), 382, 'Fase subaguda, dos semanas más: síntomas leves', MED, 10.8, TINTA)
    h.t(X(21.4), 408, 'controles', REG, 10, GRIS)
    h.linea(M0 + 18, 446, XF - 18, 446)
    h.t(M0 + 18, 467, 'Cuántos tienen una u otra', NEG, 12.4, CIRUELA)
    for i, (s, z, a, b) in enumerate([('Dependencia del alcohol', 'a lo largo de la vida (%s)' % s7, 15.2, 26.4), ('Tratamiento por metanfetamina', 'en el último año (%s)' % mk, 40, 44)]):
        y = 482 + i * 56
        h.t(M0 + 18, y + 17, s, MED, 11.6, TINTA)
        h.t(M0 + 18, y + 32, z, REG, 10.4, GRIS)
        x = 270
        for v, col, tx in ((a, CIRUELA, 'independiente'), (b, OCRE, 'inducida'), (100 - a - b, mezcla(HUMO, .5), 'sin depresión')):
            xx = x + 4.8 * v
            h.caja(x + 1, y, xx - 1, y + 42, col, r=3)
            if v > 14.9:
                h.t(x + 8, y + 18, '%s %%' % coma(v, 1 if round(v, 1) % 1 else 0), NEG, 12.4, TINTA if tx[0] == 's' else BLANCO)
                h.t(x + 8, y + 33, tx, REG, 10, TINTA if tx[0] == 's' else BLANCO)
            x = xx
    h.t(M0 + 18, 610, 'En el alcohol, una persona pudo tener episodios de los dos tipos; el reparto se dibuja como si fueran excluyentes.', REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Qué exige la CIE-11', 'Síntomas durante la intoxicación o la abstinencia, o poco después, más intensos o duraderos de lo esperable en ellas, y con una sustancia capaz de '
         'producirlos (%s).' % w),
        ('Qué la descarta', 'Que el ánimo se alterara antes del consumo, que haya habido episodios sin él o que persista un tiempo considerable tras dejarlo, por ejemplo un mes, según '
         'la sustancia (%s).' % w),
        ('Por el síntoma no se sabe', 'En su peor momento, los episodios inducidos e independientes se parecían mucho. Los separaba la familia: más alcoholismo en unos y más '
         'depresión en otros (%s).' % s0),
        ('La independiente', 'Predominó en mujeres, con menos drogas distintas, más intentos de suicidio y familiares con trastornos afectivos (%s).' % s7),
        ('Cocaína', 'En 1986 se describieron tres fases tras el consumo. Más de la mitad de los 30 pacientes tenía otro trastorno psiquiátrico (%s).' % ga)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'En varones alcohólicos sin otro trastorno previo, la depresión clínica bajó del 42 al 6 % en cuatro semanas de ingreso.'),
        ('Qué no demuestra', 'Límite', 'Que la inducida sea leve. En usuarios de metanfetamina, ambas cursaban con gran discapacidad e ideas suicidas (%s).' % mk),
        ('Para la consulta', 'Orientación', 'Esperar para nombrar no es esperar para cuidar. El riesgo suicida se atiende el primer día, y la cronología se dibuja con el '
         'paciente.')])
    c.showPage()


def alcohol(c, n):
    bo, ag, nu, pe, go = (cita(x, n) for x in ('Boden 2011', 'Agabio 2018', 'Nunes 2004', 'Pettinati 2010', 'Gobbi 2019'))
    h = Hoja(c, n, CAP, 'Alcohol y depresión: el antidepresivo solo rara vez basta',
             'Cada trastorno duplica el riesgo del otro. Tratar únicamente la depresión mejora algo el ánimo y poco la bebida; tratar ambas a la vez dio el mejor '
             'resultado en un ensayo.',
             'E · %s (metaanálisis, 2011; E2), %s (Cochrane, 33 estudios, 2.242 participantes, 2018; E2), %s (14 ensayos, 848 pacientes, 2004; E2), %s (170 pacientes, 2010; E3), %s '
             '(cannabis, 11 estudios, 23.317 personas, 2019; E2)' % (bo, ag, nu, pe, go))
    h.panel(M0, T0, XF, T1, 'Sertralina, naltrexona o ambas, con psicoterapia semanal durante 14 semanas (%s)' % pe)
    h.t(300, 190, 'Abstinencia total', MED, 11.4, GRIS)
    h.t(576, 190, 'Días hasta recaer (mediana)', MED, 11.4, GRIS)
    for i, (s, z, v, d, col) in enumerate([('Sertralina y naltrexona', '42 pacientes', 53.7, 98, SALVIA), ('Sertralina', '40 pacientes', 27.5, 23, VINO),
                                           ('Naltrexona', '49 pacientes', 21.3, 29, OCRE), ('Placebo', '39 pacientes', 23.1, 26, GRIS)]):
        y = 220 + i * 46
        h.t(278, y + 1, s, NEG if i == 0 else MED, 12, TINTA, 'd')
        h.t(278, y + 15, z, REG, 10.2, GRIS, 'd')
        h.caja(300, y - 13, 300 + 3.6 * v, y + 15, mezcla(col, .85), r=3)
        h.t(300 + 3.6 * v + 9, y + 6, coma(v) + ' %', NEG, 13.4, col)
        h.caja(576, y - 13, 576 + 1.4 * d, y + 15, mezcla(col, .85), r=3)
        h.t(576 + 1.4 * d + 8, y + 6, str(d), NEG, 13.4, col)
    h.linea(M0 + 18, 402, XF - 18, 402)
    h.t(M0 + 18, 423, 'Antidepresivo frente a placebo en depresión con dependencia del alcohol: respuesta (%s; RR)' % ag, NEG, 12.4, CIRUELA)
    _bosque(h, 290, 280, 452, 26, [('Todos los ensayos', '', 1.40, 1.08, 1.82, SALVIA), ('Sin los de mayor sesgo', '', 1.27, .96, 1.68, GRIS)], .8, 2, (1, 1.5, 2), 1)
    h.linea(M0 + 18, 514, XF - 18, 514)
    h.t(M0 + 18, 535, 'Cannabis antes de los 18 años y salud mental entre los 18 y los 32 (%s; OR)' % go, NEG, 12.4, CIRUELA)
    _bosque(h, 290, 280, 560, 18, [('Depresión', '', 1.37, 1.16, 1.62, VINO), ('Ideación suicida', '', 1.50, 1.11, 2.03, VINO), ('Intento de suicidio', '', 3.46, 1.53, 7.84, VINO)],
            .8, 8, (1, 2, 4, 8), 1, base=606)
    h.columna(XT, T0, M1, T1, [
        ('La dirección', 'La asociación es de dos en ambos sentidos. Los autores consideran más probable que el alcohol aumente el riesgo de depresión que lo contrario '
         '(%s).' % bo),
        ('Un efecto modesto', 'La diferencia de respuesta desaparece al quitar los ensayos con más riesgo de sesgo. La revisión habla de pruebas de baja calidad '
         '(%s).' % ag),
        ('Con otras drogas', 'En dependencia de cualquier sustancia, el efecto sobre la depresión fue de 0,38. Donde el ánimo mejoró más, bajó también el consumo, aunque pocos '
         'dejaron del todo la sustancia (%s).' % nu),
        ('Las dos a la vez', 'Con sertralina y naltrexona, el 83,3 %% no estaba deprimido al final. La diferencia rozó la significación, fijada en 0,01 (p = 0,014) (%s).' % pe),
        ('El cannabis', 'El riesgo individual es de moderado a bajo. Importa porque son muchos los adolescentes expuestos (%s).' % go)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2 y E3', 'La mejoría de la depresión no arrastra la abstinencia. Cada trastorno necesita su tratamiento, y pueden darse juntos.'),
        ('Qué no demuestra', 'Límite', 'Que la combinación sea superior de forma general. Es un solo ensayo, con unos 40 pacientes por grupo.'),
        ('Para la consulta', 'Orientación', 'Si la depresión es anterior al alcohol o grave, el antidepresivo empieza ya, junto con el tratamiento de la dependencia. Si no, se '
         'reevalúa a las cuatro semanas.')])
    c.showPage()


def chemsex(c, n):
    inn, do, mk, co, xi, no, se, gv = (cita(x, n) for x in ('Íncera-Fernández 2021', 'Dolengevich-Segal 2019', 'McKetin 2011', 'Coffin 2020', 'Xiao 2020', 'Nouri 2022', 'Semlyen 2016',
                                                         'Gavín 2021'))
    h = Hoja(c, n, CAP, 'Chemsex y depresión: importan la vía, la sustancia y el contexto',
             'La mitad de los estudios encuentra más depresión en quien practica chemsex. Los síntomas son mucho más frecuentes en quienes se inyectan.' '',
             'E · %s (12 estudios, 2021; E2), %s (Madrid, 216 hombres con VIH, 2019; E4), %s (400 personas, 2011; E4), %s (120 participantes, 2020; E3), %s (2020; E2), %s (2022; E2), %s '
             '(94.818 adultos, 2016; E2), %s (53 pacientes, 2021; E5)' % (inn, do, mk, co, xi, no, se, gv))
    h.panel(M0, T0, XF, T1, 'Síntomas en hombres con VIH que practican chemsex en Madrid, con inyección o sin ella (%s)' % do)
    for i, (s, a, b) in enumerate([('Síntomas depresivos', 61.8, 28), ('Síntomas de ansiedad', 47.1, 23.1), ('Síntomas de adicción', 38.2, 15.4)]):
        _par(h, 202 + i * 32, s, a, b, 230, 480, 70, VINO, OCRE, 214)
    h.punto(M0 + 26, 296, 5.5, VINO)
    h.t(M0 + 37, 300, 'inyectan durante el sexo (slamsex), 34 hombres', REG, 10.8, GRIS)
    h.punto(370, 296, 5.5, OCRE)
    h.t(381, 300, 'no se inyectan, 182 hombres. Porcentajes según %s' % inn, REG, 10.8, GRIS)
    h.linea(M0 + 18, 318, XF - 18, 318)
    h.t(M0 + 18, 339, 'Mirtazapina en la dependencia de metanfetamina: orinas positivas (%s; RR)' % co, NEG, 12.4, CIRUELA)
    _bosque(h, 230, 340, 366, 24, [('A las 12 semanas', '', .67, .51, .87, SALVIA), ('A las 24 semanas', '', .75, .56, 1.0, SALVIA), ('A las 36, ya sin fármaco', '', .73, .57, .96, SALVIA)],
            .45, 1.3, (.5, 1), 1)
    h.t(M0 + 18, 466, 'A las 24 semanas, 6,2 puntos menos en la escala de depresión CES-D (IC 95 %: 1,3 a 11,1).', MED, 11, TINTA)
    h.linea(M0 + 18, 480, XF - 18, 480)
    h.t(M0 + 18, 501, 'El suelo sobre el que ocurre: malestar psíquico en personas gais y lesbianas (%s; OR)' % se, NEG, 12.4, CIRUELA)
    _bosque(h, 230, 340, 528, 24, [('Menos de 35 años', '', 1.78, 1.40, 2.26, AZUL), ('De 35 a 54 años', '', 1.42, 1.10, 1.84, AZUL), ('55 años o más', '', 2.06, 1.29, 3.31, AZUL)],
            .9, 3.6, (1, 2, 3), 1)
    h.columna(XT, T0, M1, T1, [
        ('Qué dice la revisión', 'Nueve de doce estudios hallaron peor salud mental, y seis, más depresión. Tres no encontraron relación. Casi todos son transversales (%s).' % inn),
        ('La metanfetamina', 'De quienes piden tratamiento, el 40 %% tuvo una depresión mayor en el último año y otro 44 %%, un cuadro atribuido al consumo (%s). En una unidad de '
         'Barcelona fue la droga más consumida por quienes consultaban por chemsex: 81,1 %% (%s).' % (mk, gv)),
        ('Un tratamiento con datos', 'La mirtazapina, 30 mg con consejo, redujo el consumo, los síntomas depresivos y el insomnio, pese a que solo se tomó una de cada tres dosis '
         '(%s).' % co),
        ('El VIH y el estigma', 'Entre los hombres que tienen sexo con hombres, la depresión es más frecuente con VIH que sin él (OR 1,46) (%s). El exceso de malestar existe ya sin '
         'drogas (%s).' % (xi, se)),
        ('Psicosis y abstinencia', 'En el Atlas clínico-geométrico, p. 482.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Quien se inyecta declara el doble de síntomas depresivos. La asociación no aclara si la depresión precede o sigue al consumo.'),
        ('Qué no demuestra', 'Límite', 'Que el chemsex cause depresión, ni que quien lo practica esté enfermo. El 35 %% de prevalencia en estos hombres procede de escalas y muestras '
         'muy dispares (%s).' % no),
        ('Para la consulta', 'Orientación', 'Se pregunta sin juicio por la sustancia, la vía, la última sesión y los días de bajón. Se explora el suicidio en los días '
         'posteriores y se ofrece revisión del VIH.')])
    fr = tuple(cita(x, n) for x in ('King 2008', 'Heck 2017'))
    h.franja('Personas LGB', 'En 25 estudios, el riesgo de haber intentado el suicidio alguna vez fue 2,47 veces mayor en personas lesbianas, gais y bisexuales (IC 95 %: 1,87 a 3,28), y el de depresión, al menos 1,5 veces mayor ({0}). De 232 ensayos de psicoterapia, uno informó de la orientación sexual ({1}).'.format(*fr),
             'Empírica · E2', '{0}, {1} (E2)'.format(*fr))
    c.showPage()


def sintesis11(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 11  ·  SÍNTESIS', 'Cuerpo y sustancias: buscar la causa sin perder a la persona',
             'La enfermedad médica, la inflamación y las drogas producen síntomas depresivos. Distinguir lo secundario de lo primario exige una cronología y cambia el '
             'tratamiento.',
             'La pregunta «¿es del cuerpo o de la mente?» se responde mal en una visita. Se responde mejor con fechas: qué empezó antes, qué cambió con la enfermedad, el fármaco o la '
             'droga, y qué queda cuando cesan.',
             [('Establecido', [
                 ('La frecuencia de depresión en el enfermo médico depende del método: en el infarto, del 7 al 31 %.', 'E2 · ' + r('Thombs 2006')),
                 ('El interferón provoca depresión mayor en uno de cada cuatro tratados.', 'E2 · ' + r('Udina 2012')),
                 ('Los antidepresivos superan al placebo en el conjunto de las enfermedades médicas. Sertralina es segura tras el infarto.', 'E2 y E3 · ' + r('Rayner 2010', 'Glassman 2002')),
                 ('Una cuarta parte de los deprimidos tiene la proteína C reactiva por encima de 3 mg/l.', 'E2 · ' + r('Osimo 2019')),
                 ('Gran parte de los síntomas depresivos del alcohólico cede en cuatro semanas de abstinencia.', 'E4 · ' + r('Brown 1988')),
                 ('Alcoholismo y depresión duplican cada uno el riesgo del otro.', 'E2 · ' + r('Boden 2011'))]),
              ('En discusión', [
                  ('Si sirve el antidepresivo en la insuficiencia cardíaca o renal. Los dos ensayos citados son negativos.', 'E3 · ' + r("O'Connor 2010", 'Hedayati 2017')),
                  ('Si la inflamación define un subgrupo tratable. Infliximab solo pareció ayudar con proteína C reactiva alta.', 'E3 · ' + r('Raison 2013')),
                  ('Si los antiinflamatorios son antidepresivos. El metaanálisis es favorable, con sesgo alto; la minociclina falló.', 'E2 y E3 · ' + r('Köhler-Forsberg 2019', 'Hellmann-Regen 2022')),
                  ('Cuánto hay que esperar para llamar independiente a una depresión con consumo. El mes es una orientación.', 'F · ' + r('OMS 2026')),
                  ('Si el antidepresivo ayuda a quien bebe. El efecto se pierde al quitar los ensayos peores.', 'E2 · ' + r('Agabio 2018')),
                  ('Si la interleucina 6 causa cansancio e insomnio, como sugiere la genética.', 'E4 · ' + r('Milaneschi 2021'))]),
              ('Abierto', [
                  ('Tratar la depresión no ha mostrado mejorar la supervivencia tras el infarto.', 'E3 · ' + r('Berkman 2003')),
                  ('Elegir entre escitalopram y nortriptilina por la proteína C reactiva espera un ensayo que lo confirme.', 'E3 · ' + r('Uher 2014')),
                  ('En el chemsex faltan estudios que sigan a las personas en el tiempo. Casi todos son transversales.', 'E2 · ' + r('Íncera-Fernández 2021')),
                  ('La mirtazapina es prometedora en la dependencia de metanfetamina, con un ensayo de 120 participantes.', 'E3 · ' + r('Coffin 2020')),
                  ('La combinación de sertralina y naltrexona necesita réplica.', 'E3 · ' + r('Pettinati 2010')),
                  ('Los síntomas no separan la depresión inducida por alcohol de la independiente en su peor momento.', 'E4 · ' + r('Schuckit 2007'))])],
             'Resumen de las %s' % p('medica', 'cuerpotrata', 'inflamacion', 'antiinflamatorio', 'inducida', 'alcohol', 'chemsex'))
