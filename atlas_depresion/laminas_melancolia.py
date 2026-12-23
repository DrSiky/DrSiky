"""Capítulo 4, melancolía: signo psicomotor, estabilidad, eje del cortisol, tratamiento y autonomía.

A texto completo: Fink 2007, Milaneschi 2016, Juruena 2018, van Diermen 2018, Tamada 2021, Lamers 2012, Gili 2012, Parker 2010 y Lam 2024. El resto se cita por su resumen."""
from lienzo import (Hoja, cita, mezcla, partir, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 4  ·  MELANCOLÍA'
coma = lambda v, d=1: (('%%.%df' % d) % v).replace('.', ',')

SINT = [('Delirio depresivo', 29.4, 13.6, 1, 0), ('Sentir que no se siente', 23.4, 12.0, 1, 0),
        ('Alteración psicomotora marcada', 19.8, 10.2, 1, 1), ('Indecisión', 16.8, 8.8, 1, 0),
        ('Pérdida de placer', 17.8, 9.9, 1, 1), ('Culpa excesiva', 20.2, 12.7, 1, 1), ('Perplejidad', 17.3, 10.4, 1, 0),
        ('Cualidad distinta de la tristeza', 17.2, 10.4, 1, 1), ('Autorreproches', 18.5, 11.8, 1, 0),
        ('Falta de reactividad', 17.2, 10.6, 1, 1), ('Anorexia o pérdida de peso', 16.2, 12.4, 1, 1),
        ('Peor por la mañana', 16.1, 13.7, 0, 1), ('Despertar precoz', 15.8, 14.0, 0, 1),
        ('Opresión en el pecho («tristeza vital»)', 15.1, 14.0, 0, 0), ('Agresividad hacia otros', 5.3, 15.4, 1, 0)]


def core(c, n):
    ta, t4, pa, p7, ma, rh, o = (cita(x, n) for x in ('Tamada 2021', 'Tamada 2024', 'Parker 1994', 'Parker 2017', 'Martino 2019',
                                                     'Rhebergen 2012', 'OMS 2026'))
    h = Hoja(c, n, CAP, 'La melancolía se ve, además de contarse',
             'La inhibición y la agitación observadas acompañan al delirio, a la indecisión y a la pérdida del sentir. La hora del despertar '
             'y la mejoría vespertina las acompañan poco.',
             'E · %s (106 pacientes, 2021; E4), %s (413 pacientes, 1994; E4), %s (2024; E4), %s (2012; E4)  |  %s (revisión, 2017; E6) y '
             '%s (revisión, 2019)  |  Relación con la p. 16 del Atlas clínico-geométrico' % (ta, pa, t4, rh, p7, ma))
    h.panel(M0, T0, XF, T1, 'Puntuación media en la escala CORE, con y sin cada síntoma')
    x0, an, t0, fh = 322, 400, 212, 24.2
    X = lambda v: x0 + an * v / 32
    fin = t0 + fh * len(SINT) - 6
    h.punto(M0 + 24, 184, 5.5, VINO)
    h.t(M0 + 34, 188, 'con el síntoma', MED, 10.8, VINO)
    h.punto(M0 + 128, 184, 5, BLANCO, GRIS, 1.5)
    h.t(M0 + 138, 188, 'sin él', MED, 10.8, GRIS)
    h.t(M0 + 190, 188, 'DSM', NEG, 9.5, AZUL)
    h.t(M0 + 216, 188, 'síntoma del especificador del DSM-5', MED, 10.8, GRIS)
    fondo = lambda i: BLANCO if i % 2 else mezcla(HUMO, .10)
    for i in range(0, len(SINT), 2):
        h.caja(M0 + 10, t0 + fh * i - 12, XF - 10, t0 + fh * i + 12, fondo(i))
    h.linea(X(8), t0 - 16, X(8), fin, OCRE, 1.4, (4, 3))
    for i, (nom, a, b, sig, dsm) in enumerate(SINT):
        y = t0 + fh * i
        if a > b and b < 11:
            h.caja(X(b) - 31, y - 7, X(b) - 9, y + 7, fondo(i))
        col = VINO if sig else GRIS
        h.t(x0 - 40, y + 4, nom, MED if sig else REG, 11.2, TINTA if sig else GRIS, 'd')
        if dsm:
            h.t(x0 - 32, y + 4, 'DSM', NEG, 8.6, AZUL)
        h.linea(X(a), y, X(b), y, mezcla(col, .45), 2.6)
        h.punto(X(b), y, 5, BLANCO, GRIS, 1.5)
        h.punto(X(a), y, 5.8, col)
        izq = a < b
        h.t(X(a) + (-10 if izq else 10), y + 4, coma(a), NEG, 10.4, col, 'd' if izq else 'i')
        h.t(X(b) + (10 if izq else -10), y + 4, coma(b), REG, 10, GRIS, 'i' if izq else 'd')
    h.linea(X(0), fin, X(32), fin, HUMO)
    for q in range(0, 33, 8):
        h.t(X(q), fin + 14, '%d' % q, NEG if q == 8 else REG, 9.8, OCRE if q == 8 else GRIS, 'c')
    h.parrafo(M0 + 18, fin + 33, XF - M0 - 36, 'La línea de 8 puntos es el corte propuesto para llamar melancólico al episodio. En gris, las tres '
              'diferencias sin significación estadística. La alteración psicomotora del DSM se solapa por definición con lo que mide la escala.',
              REG, 10.6, 14, GRIS, 3)
    h.columna(XT, T0, M1, T1, [
        ('Qué es la escala CORE', 'Dieciocho signos que puntúa el clínico durante la entrevista, sin preguntar al paciente. Se reparten en falta de '
         'interacción, inhibición y agitación (%s). El acuerdo entre cinco evaluadores fue de 0,80 en ancianos ingresados (%s).' % (ta, rh)),
        ('De dónde sale', 'Parker estudió a 413 pacientes con la hipótesis de que la alteración psicomotora es específica de la melancolía. La '
         'escala separó los dos grupos con un éxito comparable al del DSM-III-R y al del índice de Newcastle (%s).' % pa),
        ('Qué síntomas la predicen', 'Cinco explicaron la mitad de su variación: no poder sentir, delirio, perplejidad, indecisión y ausencia de '
         'agresividad. El primero pesó más que ninguno, y no figura en el DSM-5 (%s).' % ta),
        ('Otra vía, igual conclusión', 'Una revisión de los análisis factoriales señala la inhibición y la falta de reactividad como los rasgos que '
         'mejor discriminan. La anhedonia, la agitación, el insomnio tardío y el peso ayudan menos (%s).' % ma)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Hay un conjunto de signos observables que se mide con buen acuerdo y que se asocia a los síntomas que '
         'la psicopatología clásica consideraba nucleares.'),
        ('Qué se discute', 'E4', 'La agitación aparece también en la depresión con ansiedad, de modo que por sí sola no indica melancolía. La '
         'falta de interacción sí la separó (%s).' % t4),
        ('Para la consulta', 'Orientación', 'Conviene anotar lo observado: latencia de respuesta, mímica, postura, inquietud. Los autores de '
         'la escala aconsejan entrenarse y puntuar cerca del peor momento del episodio (%s).' % p7)])
    c.showPage()


def transicion(c, n):
    l, v, g = cita('Lamers 2012', n), cita('Veltman 2020', n), cita('Gili 2012', n)
    h = Hoja(c, n, CAP, 'Dos años después, ¿la misma depresión?',
             'Tres de cada cuatro pacientes que seguían deprimidos conservaron su perfil. Lo melancólico pasó a moderado, y casi nunca a atípico.',
             'E · %s (NESDA, 488 personas con depresión mayor en las dos visitas, 2012; E4)  |  %s (NESDO, 111 mayores, 2020; E4) y %s (1.455 '
             'pacientes, España, 2012; E4)' % (l, v, g))
    h.panel(M0, T0, XF, T1, 'Paso de un perfil a otro en dos años (% de los pacientes)')
    N = ['Grave típica (melancólica)', 'Moderada', 'Grave atípica']
    C = [VINO, HUMO, AZUL]
    P0 = [.296, .394, .309]
    M = [[.706, .243, .051], [.027, .779, .194], [.089, .117, .794]]
    P2 = [sum(P0[i] * M[i][j] for i in range(3)) for j in range(3)]
    ta, alto, hueco = 206, 356, 20
    x0, x1, wb = 252, 568, 20
    A, B = [], []
    y = ta
    for q in P0:
        A.append(y)
        y += alto * q + hueco
    y = ta
    for q in P2:
        B.append(y)
        y += alto * q + hueco
    h.t(x0, ta - 14, 'Al inicio', NEG, 12, CIRUELA, 'd')
    h.t(x1, ta - 14, 'A los dos años', NEG, 12, CIRUELA)
    off = list(B)
    ent = [[0] * 3 for _ in range(3)]
    for j in range(3):
        y = B[j]
        for i in range(3):
            ent[i][j] = y
            y += alto * P0[i] * M[i][j]
    for i in range(3):
        y = A[i]
        for j in range(3):
            d = alto * P0[i] * M[i][j]
            h.cinta(x0, y, y + d, x1, ent[i][j], ent[i][j] + d, C[i] if C[i] != HUMO else GRIS, .42 if i == j else .24)
            y += d
    for i in range(3):
        col = C[i] if C[i] != HUMO else GRIS
        h.caja(x0 - wb, A[i], x0, A[i] + alto * P0[i], col)
        h.caja(x1, B[i], x1 + wb, B[i] + alto * P2[i], col)
        m = A[i] + alto * P0[i] / 2
        ls = partir(N[i], NEG, 12, 130)
        for k, s in enumerate(ls + [coma(100 * P0[i]) + ' %']):
            u = k == len(ls)
            h.t(x0 - wb - 10, m + 4 - 7.5 * len(ls) + 15 * k + 2 * u, s, MED if u else NEG, 12, TINTA if u else col, 'd')
        m = B[i] + alto * P2[i] / 2
        h.t(x1 + wb + 10, m - 4, coma(100 * P2[i]) + ' %', NEG, 14, col)
        h.t(x1 + wb + 10, m + 12, 'conserva el perfil', REG, 10.6, GRIS)
        h.t(x1 + wb + 10, m + 26, 'el %s %%' % coma(100 * M[i][i]), NEG, 11.4, TINTA)
    h.t(M0 + 18, T1 - 13, 'El grosor de cada banda es la probabilidad de paso que publica el estudio multiplicada por el tamaño inicial de cada grupo.',
        REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Cómo se formaron los grupos', 'Nadie aplicó criterios de melancolía. Un análisis de clases latentes separó tres perfiles: uno con menos '
         'apetito, pérdida de peso e insomnio; otro con más apetito y aumento de peso; y uno moderado (%s).' % l),
        ('El camino de lo melancólico', 'El 24,3 %% pasó al perfil moderado y solo el 5,1 %% al atípico. En sentido contrario, el moderado '
         'casi nunca se volvió melancólico: 2,7 %%. Lo grave cede en intensidad antes que cambiar de forma (%s).' % l),
        ('Con más edad y más tiempo', 'En 111 mayores, el perfil melancólico mostró una estabilidad de 0,86, aunque los síntomas distinguían peor en la '
         'segunda visita (%s). A quince años, otro estudio citado por Lamers halló un 29 %%.' % v),
        ('Quiénes son', 'En 1.455 pacientes ambulatorios españoles, el 16,2 % era melancólico y el 24,7 % atípico. Los primeros eran algo '
         'mayores, con más hombres, más episodios previos y episodios más cortos (%s).'.replace('%s', g))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'El perfil de síntomas persiste a medio plazo en quienes siguen enfermos. Lo típico y lo atípico apenas se '
         'convierten el uno en el otro.'),
        ('Qué no demuestra', 'Límite', 'Que cada persona repita su forma en episodios distintos. Se eligió a quienes tenían diagnóstico en las dos '
         'visitas, y no había pacientes ingresados.'),
        ('Para la consulta', 'Orientación', 'El especificador describe el episodio actual. En la historia interesa registrar la forma de cada episodio '
         'anterior, sin dar por hecho que será igual.')])
    c.showPage()


NOSUP = [('Depresión mayor no melancólica, ambulatoria', 12, SALVIA), ('Depresión melancólica (19 estudios)', 36, OCRE),
         ('Depresión no psicótica (14 estudios)', 41, GRIS), ('Depresión psicótica (14 estudios)', 64, VINO)]
MARC = [('Cortisol total tras despertar', 1, 0), ('Pendiente diurna del cortisol', 1, 0),
        ('Proteína C reactiva, IL-6 y TNF-α', 0, 1), ('Índice de masa corporal y cintura', 0, 1),
        ('Triglicéridos', 0, 1), ('Colesterol HDL', 0, -1)]


def cortisol(c, n):
    ne, la, st, ju, mi, ya, ca, ri, go = (cita(x, n) for x in ('Nelson 1997', 'Lamers 2013', 'Stetler 2011', 'Juruena 2018',
                                                               'Milaneschi 2016', 'Yang 2018', 'Carroll 1981', 'Ribeiro 1993', 'Gold 2002'))
    h = Hoja(c, n, CAP, 'El cortisol marca la psicosis más que la melancolía',
             'La prueba de dexametasona se propuso como marca de la melancolía. Reunidos los estudios, la depresión psicótica es la que más '
             'escapa a la supresión.',
             'E · %s (metaanálisis, 1997; E2), %s (metaanálisis, 361 estudios, 2011; E2), %s (NESDA, 776 personas, 2013; E4), %s (2016; E4)  |  '
             '%s y %s (revisiones, 2018; E2)  |  H · %s (2002)' % (ne, st, la, mi, ju, ya, go))
    h.panel(M0, T0, XF, T1, 'Quién no suprime el cortisol tras la dexametasona (%)')
    x0, an, t0 = 330, 390, 196
    X = lambda v: x0 + an * v / 80
    for i, (nom, v, col) in enumerate(NOSUP):
        y = t0 + i * 27
        h.t(x0 - 14, y + 4, nom, MED, 11.2, TINTA, 'd')
        h.linea(X(0), y, X(v), y, mezcla(col, .5), 3)
        h.punto(X(v), y, 7.5, col)
        h.t(X(v) + 14, y + 5, '%d %%' % v, NEG, 13.5, col)
    yb = t0 + 27 * 3 + 18
    h.linea(X(0), yb, X(80), yb, HUMO)
    for q in range(0, 81, 20):
        h.t(X(q), yb + 14, '%d' % q, REG, 9.8, GRIS, 'c')
    h.parrafo(M0 + 18, yb + 34, XF - M0 - 36, 'Las cifras proceden de conjuntos de estudios distintos y no de una comparación única. Al separar '
              'ingresados y ambulatorios, la melancolía dejó de asociarse a la no supresión.', REG, 10.6, 14, GRIS, 2)
    t = yb + 78
    h.linea(M0 + 18, t - 16, XF - 18, t - 16)
    h.t(M0 + 18, t + 4, 'Dos formas crónicas, dos biologías: diferencias con los controles', NEG, 13.5, CIRUELA)
    xa, xb = 470, 640
    h.t(xa, t + 28, 'Melancólica (111)', NEG, 11.6, VINO, 'c')
    h.t(xb, t + 28, 'Atípica (122)', NEG, 11.6, AZUL, 'c')

    def flecha(x, y, s, col):
        if not s:
            h.linea(x - 7, y, x + 7, y, HUMO, 2.4)
            return
        k = c.beginPath()
        import lienzo as L
        k.moveTo(x - 7, L.H - (y + 5 * s))
        k.lineTo(x + 7, L.H - (y + 5 * s))
        k.lineTo(x, L.H - (y - 7 * s))
        k.close()
        from reportlab.lib.colors import Color
        c.setFillColor(Color(*col))
        c.drawPath(k, fill=1, stroke=0)

    for i, (nom, a, b) in enumerate(MARC):
        y = t + 48 + i * 24
        if i % 2 == 0:
            h.caja(M0 + 10, y - 12, XF - 10, y + 12, mezcla(HUMO, .10))
        h.t(M0 + 24, y + 4, nom, MED, 11.4, TINTA)
        flecha(xa, y, a, VINO)
        flecha(xb, y, b, AZUL)
    y = t + 48 + 6 * 24
    if y + 34 > T1:
        h.aviso('cortisol: la matriz baja hasta %.0f' % (y + 34))
    h.t(M0 + 24, y + 5, 'Riesgo poligénico asociado (%s)' % mi, MED, 11.4, TINTA)
    h.t(xa, y + 5, 'esquizofrenia, OR 1,54', MED, 11, VINO, 'c')
    h.t(xb, y + 5, 'masa corporal, OR 1,29', MED, 11, AZUL, 'c')
    h.t(M0 + 24, y + 23, 'Triángulo hacia arriba, mayor; hacia abajo, menor; trazo, sin diferencia destacada en el resumen del estudio.', REG, 10,
        GRIS)
    h.columna(XT, T0, M1, T1, [
        ('De la promesa al recuento', 'Carroll obtuvo en 1981 una sensibilidad del 67 % y una especificidad del 96 % (CA). Los estudios '
         'posteriores rebajaron el rendimiento, y el ingreso explicaba parte de la señal (NE).'.replace('CA', ca).replace('NE', ne)),
        ('Cuarenta años de cortisol', 'La elevación media en la depresión fue moderada, d = 0,60, y se redujo a 0,33 en los estudios con método '
         'suficiente. Es mayor en ancianos ingresados con rasgos melancólicos o psicóticos (%s).' % st),
        ('Lo atípico no es lo contrario', 'Gold propuso un eje hiperactivo en la melancolía y otro hipoactivo en la forma atípica (%s). A esta la '
         'distinguieron en NESDA la inflamación y el metabolismo (%s). Las definiciones varían tanto entre los 48 estudios revisados '
         'que la hipótesis sigue abierta (%s).' % (go, la, ju)),
        ('Un dato discordante', 'Una revisión de ocho estudios halló más interleucina 6 y 1β en la melancolía, y proteína C reactiva alta en la no '
         'melancólica en dos de cuatro (%s). La inflamación no separa aún las formas.' % ya)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'La hipercortisolemia se concentra en las formas graves, melancólicas y psicóticas. Lo '
         'atípico crónico se acompaña de alteración inmunometabólica.'),
        ('Qué no demuestra', 'Límite', 'Que la prueba sirva para diagnosticar a un paciente. El resultado basal tampoco predijo la respuesta al '
         'antidepresivo; la no supresión persistente sí auguró recaída (%s).' % ri),
        ('Para la consulta', 'Orientación', 'La prueba no forma parte del diagnóstico habitual. Un cortisol alterado obliga a pensar también en '
         'corticoides, alcohol, enfermedad de Cushing o psicosis no declarada.')])
    c.showPage()


def respuesta(c, n):
    u, v, mc, cu, p3, d8, d9, ve, la = (cita(x, n) for x in ('Undurraga 2020', 'Valerio 2018', 'McGrath 2008', 'Cuijpers 2017', 'Parker 2013',
                                                            'van Diermen 2018', 'van Diermen 2019', 'Veltman 2019', 'Lam 2024'))
    to, p7 = cita('Tondo 2020', n), cita('Parker 2017', n)
    h = Hoja(c, n, CAP, '¿Responde la melancolía a un tratamiento propio?',
             'La ventaja de los tricíclicos aparece en melancólicos y en no melancólicos. Lo que mejor distingue a la melancolía es que responde '
             'menos al placebo.',
             'E · %s (25 ensayos, 2020; E2), %s (2018; E2), %s (datos individuales de cuatro ensayos, 2017; E2), %s (STAR*D, 2008; E4), %s (2013; '
             'E3), %s, %s y %s (TEC, 2018 y 2019; E2 y E4)  |  %s (CANMAT; E1)' % (u, v, cu, mc, p3, d8, d9, ve, la))
    h.panel(M0, T0, XF, T1, 'Respuesta en los ensayos que comparan las dos formas (% de pacientes)')
    x0, an, t0 = 270, 440, 214
    X = lambda q: x0 + an * (q - 20) / 40
    F = [('Cualquier antidepresivo', 39.4, 'melancólica', VINO, 42.2, 'no melancólica', SALVIA),
         ('Clase de fármaco, todos los pacientes', 30.0, 'serotoninérgicos', AZUL, 50.6, 'tricíclicos', OCRE)]
    for i, (nom, a, na, ca, b, nb, cb) in enumerate(F):
        y = t0 + i * 62
        for k, s in enumerate(partir(nom, NEG, 11.6, 170)):
            h.t(M0 + 18, y + (0 if len(nom) > 26 else 4) + 14 * k, s, NEG, 11.6, CIRUELA)
        h.linea(X(20), y, X(60), y, LINEA)
        h.linea(X(a), y, X(b), y, mezcla(HUMO, .6), 5)
        for q, nq, col, izq in ((a, na, ca, 1), (b, nb, cb, 0)):
            h.punto(X(q), y, 8.5, col)
            h.t(X(q) + (-14 if izq else 14), y - 5, coma(q) + ' %', NEG, 13, col, 'd' if izq else 'i')
            h.t(X(q) + (-14 if izq else 14), y + 18, nq, MED, 10.6, col, 'd' if izq else 'i')
    yb = t0 + 98
    h.linea(X(20), yb, X(60), yb, HUMO)
    for q in range(20, 61, 10):
        h.t(X(q), yb + 14, '%d %%' % q, REG, 9.8, GRIS, 'c')
    t = yb + 44
    h.linea(M0 + 18, t - 18, XF - 18, t - 18)
    h.t(M0 + 18, t + 2, 'Cinco predicciones clásicas y lo que hallaron los estudios', NEG, 13, CIRUELA)
    T = [('Responde menos al placebo', 'Un 25 % menos, aunque los melancólicos partían con más gravedad.', 'Se sostiene', SALVIA, u),
         ('Remite peor con un inhibidor de la recaptación', 'Hasta 8,4 puntos menos con citalopram. Al ajustar por gravedad y comorbilidad, la '
          'diferencia desapareció.', 'Confundida', OCRE, mc),
         ('No responde a la psicoterapia', 'En 805 pacientes no moderó la elección entre terapia cognitiva y fármaco. Un ensayo piloto con 29 '
          'favoreció al fármaco.', 'Sin apoyo firme', OCRE, cu + ' y ' + p3),
         ('El tricíclico es superior', 'Mayor remisión que con los serotoninérgicos, pero la ventaja en respuesta es común a las dos formas.', 'No '
          'específica', OCRE, v + ' y ' + u),
         ('Predice el éxito de la TEC', 'Con 8 puntos o más en CORE, 4,9 veces más respuesta en 65 adultos; sin relación en 110 mayores.',
          'Contradictoria', VINO, d9 + ' y ' + ve)]
    y = t + 14
    for a, b, r, col, k in T:
        lb = partir(b, REG, 11, 326)
        la_ = partir(a, MED, 11.4, 176)
        alto = 14 * max(len(lb), len(la_)) + 20
        h.parrafo(M0 + 18, y + 15, 176, a, MED, 11.4, 14, TINTA)
        h.parrafo(M0 + 206, y + 15, 326, b, REG, 11, 14, TINTA)
        h.caja(XF - 172, y + 4, XF - 14, y + 22, mezcla(col, .22), r=9)
        h.t(XF - 93, y + 17, r, NEG, 10.4, col, 'c')
        h.t(XF - 93, y + 34, k, MED, 9.6, GRIS, 'c')
        y += alto
        h.linea(M0 + 18, y, XF - 14, y)
    if y > T1 - 4:
        h.aviso('respuesta: la tabla baja hasta %.0f' % y)
    h.columna(XT, T0, M1, T1, [
        ('La idea clásica', 'Se ha descrito la melancolía como una enfermedad que ignora el placebo y la palabra y que cede ante el '
         'tricíclico y la terapia electroconvulsiva (TEC). El Atlas clínico-geométrico recoge esa defensa en las pp. 15 y 16.'),
        ('Dos metaanálisis, dos acentos', 'Undurraga reunió 2.597 melancólicos y 5.016 que no lo eran, y no halló diferencias en la respuesta '
         '(%s). Valerio midió la remisión y la encontró menor en la melancolía (%s). Mejorar a la mitad y curarse no son lo mismo.' % (u, v)),
        ('El peso de la gravedad', 'Los melancólicos llegan más graves a los ensayos, y eso puede explicar parte de su menor remisión y '
         'de su menor respuesta al placebo. Un estudio que igualó la gravedad halló muy pocas diferencias clínicas (%s).' % to),
        ('Qué dicen las guías', 'CANMAT no recomienda un antidepresivo distinto por el especificador melancólico, y en la '
         'actualización de 2023 no halló pruebas nuevas para cambiarlo (%s).' % la)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2', 'La melancolía definida por criterios DSM no indica un fármaco propio. El tricíclico superó a los '
         'serotoninérgicos en ambas formas.'),
        ('Qué no demuestra', 'Límite', 'Que la melancolía definida por signos responda igual. Con la escala CORE no hay estudios suficientes '
         'que comparen clases de antidepresivos (%s).' % p7),
        ('Para la consulta', 'Orientación', 'Ante inhibición marcada o rechazo del alimento cuentan la urgencia, la psicosis y el riesgo. Un '
         'tricíclico exige valorar antes el corazón y el peligro de sobredosis.')])
    c.showPage()


def expediente(c, n):
    r = _r(n)
    h = Hoja(c, n, CAP, '¿Enfermedad propia o grado extremo?',
             'Siete pruebas a favor y en contra de separar la melancolía. La más firme es el signo; la más débil, la definición que usan los '
             'manuales.',
             'E · %s (3.211 pacientes, 2020; E4), %s (metaanálisis, 2020; E2) y %s (metaanálisis, 2016; E2)  |  H · %s (2010) y %s (2007), E6  |  '
             'Los demás datos, en las %s' % (r('Tondo 2020'), r('Valerio 2020'), r('Zaninotto 2016'), r('Parker 2010'), r('Fink 2007'),
                                            p('core', 'transicion', 'cortisol', 'respuesta')))
    h.panel(M0, T0, M1, T1, None)
    xs = [M0 + 18, M0 + 190, M0 + 560, M0 + 938]
    h.t(xs[1], 162, 'A favor de separarla', NEG, 13, SALVIA)
    h.t(xs[2], 162, 'En contra', NEG, 13, VINO)
    h.t(xs[3], 162, 'Balance', NEG, 13, CIRUELA)
    F = [('Signo', 'La alteración psicomotora se mide con fiabilidad y se asocia al delirio, la indecisión y la pérdida del sentir (%s).' %
          r('Tamada 2021', 'Parker 1994'), 'La agitación aparece también en la depresión ansiosa, y más que en la melancólica. El signo exige '
          'entrenamiento (%s).' % r('Tamada 2024', 'Parker 2017'), 'Favorable, con el signo como criterio', 3),
         ('Estabilidad', 'El 70,6 %% conserva el perfil a dos años, y solo el 5,1 %% pasa al atípico (%s).' % r('Lamers 2012'),
          'La cuarta parte se vuelve moderada, y a plazo largo la estabilidad cae (%s).' % r('Lamers 2012'), 'Favorable a medio plazo', 2),
         ('Biología', 'Más cortisol, y riesgo genético compartido con la esquizofrenia en el perfil típico (%s).' % r('Lamers 2013',
                                                                                                             'Milaneschi 2016'),
          'La no supresión depende más de la psicosis y del ingreso que de la melancolía (%s).' % r('Nelson 1997'), 'Dividido', 1),
         ('Respuesta al tratamiento', 'Menor respuesta al placebo y menor remisión con serotoninérgicos (%s).' % r('Valerio 2018'),
          'La diferencia se desvanece al ajustar por gravedad, y el tricíclico aventaja en ambas (%s).' % r('McGrath 2008', 'Undurraga 2020'),
          'Desfavorable con criterios DSM', 0),
         ('Personalidad', 'Menos neuroticismo, menos sensibilidad interpersonal y menos trastornos de la personalidad (%s).' % r('Valerio 2020'),
          'Hay pocos estudios y son muy heterogéneos. La extraversión no difirió (%s).' % r('Valerio 2020'), 'Favorable, con reservas', 2),
         ('Cognición', 'Peor razonamiento, atención y aprendizaje visual, con diferencias de 0,31 a 0,46 (%s).' % r('Zaninotto 2016'),
          'Los melancólicos eran mayores y estaban más graves, y sin medicación no hubo diferencia (%s).' % r('Zaninotto 2016'), 'Dividido', 1),
         ('Gravedad', 'Un episodio puede ser grave sin inhibición ni pérdida de reactividad.',
          'Igualada la gravedad en 1.833 pacientes, casi ningún rasgo distinguió a los melancólicos, salvo más ideas suicidas (%s).' %
          r('Tondo 2020'), 'Desfavorable con criterios DSM', 0)]
    PAL = {3: SALVIA, 2: mezcla(SALVIA, .75), 1: OCRE, 0: VINO}
    y = 174
    for i, (a, b, d, e, k) in enumerate(F):
        nl = max(len(partir(b, REG, 12.2, 346)), len(partir(d, REG, 12.2, 354)), 2)
        alto = 16.6 * nl + 27
        if i % 2 == 0:
            h.caja(M0 + 8, y, M1 - 8, y + alto, mezcla(HUMO, .10), r=4)
        h.parrafo(xs[0], y + 24, 160, a, NEG, 12.8, 16, CIRUELA)
        h.parrafo(xs[1], y + 24, 346, b, REG, 12.2, 16.6, TINTA)
        h.parrafo(xs[2], y + 24, 354, d, REG, 12.2, 16.6, TINTA)
        h.punto(xs[3] + 7, y + 20, 7, PAL[k])
        h.parrafo(xs[3] + 24, y + 24, M1 - xs[3] - 36, e, MED, 11.8, 15.5, TINTA)
        y += alto
    if y > T1 - 4:
        h.aviso('expediente: la tabla baja hasta %.0f' % y)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'E2 y E4', 'La melancolía del DSM se confunde en gran parte con la gravedad. Eso cuestiona la lista de síntomas, no '
         'necesariamente la idea.'),
        ('Qué se discute', 'E6', 'Parker y Fink piden un diagnóstico propio, definido por signos; Fink añade el cortisol y el sueño (%s). Tondo ve un estado dependiente de la '
         'gravedad y conserva el especificador (%s).' % (r('Parker 2010', 'Fink 2007'), r('Tondo 2020'))),
        ('Para la consulta', 'Orientación', 'Escribir «con características melancólicas» exige haber observado la inhibición o la agitación y haber '
         'preguntado por la reactividad. La gravedad se anota aparte.')])
    c.showPage()


def sintesis4(c, n):
    r = _r(n)
    sintesis(c, n, CAP + '  ·  SÍNTESIS', 'Melancolía: un signo firme y una definición blanda',
             'La melancolía es la forma depresiva con descripción más antigua y mejor signo. Sus criterios actuales, hechos de síntomas, la confunden '
             'con la depresión grave.',
             'Si se la reconoce por lo que el paciente cuenta, la melancolía es casi un sinónimo de gravedad. Si se la reconoce por lo que el clínico '
             've, conserva un perfil propio que los ensayos de tratamiento apenas han estudiado.', [
        ('Establecido', [
            ('La alteración psicomotora puede puntuarse con buen acuerdo. Se asocia al delirio, la indecisión, la perplejidad y la '
             'incapacidad de sentir.', 'Empírica · E4 · %s · %s' % (r('Tamada 2021', 'Rhebergen 2012'), p('core'))),
            ('En los análisis factoriales, la inhibición y la falta de reactividad discriminan más que la anhedonia, el despertar precoz o la '
             'pérdida de peso.', 'Empírica · E2 · %s · %s' % (r('Martino 2019'), p('core'))),
            ('En quienes siguen deprimidos, el perfil melancólico se conserva en el 70,6 % a los dos años y casi nunca pasa a atípico.',
             'Empírica · E4 · %s · %s' % (r('Lamers 2012'), p('transicion'))),
            ('La respuesta a los antidepresivos es parecida con melancolía y sin ella: 39,4 y 42,2 %. Los tricíclicos superan a los '
             'serotoninérgicos en las dos.', 'Respaldada por ensayo · E2 · %s · %s' % (r('Undurraga 2020'), p('respuesta'))),
            ('La respuesta al placebo es menor en la melancolía, aunque estos pacientes llegaban más graves a los ensayos.',
             'Respaldada por ensayo · E2 · %s · %s' % (r('Undurraga 2020', 'Valerio 2018'), p('respuesta')))]),
        ('En discusión', [
            ('Si debe ser un diagnóstico propio. Lo defienden Parker, Fink, Shorter y Taylor; lo cuestiona el estudio que igualó la gravedad en 1.833 '
             'pacientes.', 'E6 frente a E4 · %s frente a %s · %s' % (r('Parker 2010'), r('Tondo 2020'), p('expediente'))),
            ('Si el cortisol es su marca. La no supresión fue del 36 % en la melancolía y del 64 % en la depresión psicótica.',
             'E2 · %s · %s' % (r('Nelson 1997'), p('cortisol'))),
            ('Si predice el éxito de la TEC. La puntuación CORE lo hizo en adultos y no en mayores. El metaanálisis no pudo concluir.',
             'E2 y E4 · %s · %s' % (r('van Diermen 2018', 'van Diermen 2019', 'Veltman 2019'), p('respuesta'))),
            ('Si la agitación pertenece a la melancolía, a la ansiedad o a un estado mixto. Koukopoulos sostuvo lo último.',
             'E6 · %s · %s; Atlas clínico-geométrico, pp. 113–116' % (r('Koukopoulos 1999', 'Tamada 2024'), p('core')))]),
        ('Abierto', [
            ('Cómo responde la melancolía definida por signos. La revisión de la escala CORE echa en falta estudios con antidepresivos de clases '
             'distintas.', 'Laguna · E6 · %s · %s' % (r('Parker 2017'), p('respuesta'))),
            ('Si la forma se repite de un episodio a otro. Los estudios de estabilidad siguieron a personas aún enfermas.',
             'Laguna de estas fuentes · %s' % p('transicion')),
            ('Qué significa la relación genética del perfil típico con la esquizofrenia. Es una asociación de grupo, sin uso individual.',
             'Empírica · E4 · %s · %s' % (r('Milaneschi 2016'), p('cortisol'))),
            ('Qué parte corresponde al espectro bipolar. En la forma inhibida se busca siempre hipomanía previa, porque la inhibición abunda en la '
             'depresión bipolar I.', 'Interpretación · Atlas clínico-geométrico, pp. 16 y 202')])],
             'Resumen de las %s  |  La historia del concepto y la propuesta de 2010, en las pp. 15–17 del Atlas clínico-geométrico' % p(
                 'core', 'transicion', 'cortisol', 'respuesta', 'expediente'))
