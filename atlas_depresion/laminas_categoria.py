"""Parte I, la categoría (capítulos 1 a 3): combinaciones, criterios, depresión neurótica, perfiles y clases.

Las cifras proceden del texto completo (Zimmerman, Akiskal, Fried y Nesse, van Loo) o del resumen de PubMed (Fried 2017,
Kessing, Ghaemi, Parker, Kendler 1996, Sullivan). Los valores derivados por resta o división se señalan en
la propia lámina."""
from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG, PAG)
from laminas_sintesis import p as pag

XF, XT = 772, 796          # borde derecho de la figura y borde izquierdo de la prosa
T0, T1, TC = 136, 628, 650  # panel y franja de conclusiones


# ------------------------------------------------------------------ cap. 1
# criterios presentes: (combinaciones teóricas, no observadas, pacientes)
ZIM = {5: (105, 37, 307), 6: (77, 18, 341), 7: (35, 2, 394), 8: (9, 0, 367), 9: (1, 0, 157)}


def combinaciones(c, n):
    z, r = cita('Zimmerman 2015', n), cita('Fried y Nesse 2015a', n)
    h = Hoja(c, n, 'CAP. 1  ·  UNA CATEGORÍA SIN TEORÍA', 'Doscientas veintisiete maneras de tener una depresión mayor',
             'La regla «cinco de nueve, con ánimo deprimido o pérdida de interés» admite 227 combinaciones. En 1.566 pacientes '
             'ambulatorios aparecieron 170.',
             'E · %s (transversal, 2015; E4) y %s (análisis de STAR*D, 2015; E4)  |  Los porcentajes de pacientes se calculan '
             'sobre 1.566' % (z, r))
    h.panel(M0, T0, XF, T1, 'Cada casilla es una combinación de criterios del DSM-IV; llena, si algún paciente la presentó')
    x0, paso, lado = 180, 14.2, 11.4
    xb = 560
    h.t(M0 + 18, 190, 'Criterios', MED, 10.5, GRIS)
    h.t(M0 + 18, 203, 'cumplidos', MED, 10.5, GRIS)
    h.t(x0, 203, 'Combinaciones posibles', MED, 10.5, GRIS)
    h.t(xb, 203, 'Pacientes', MED, 10.5, GRIS)
    t = 216
    for k, (teo, falta, pac) in ZIM.items():
        filas = -(-teo // 24)
        alto = max(filas * paso, 34)
        h.t(M0 + 34, t + alto / 2 + 9, str(k), NEG, 26, CIRUELA)
        for i in range(teo):
            x, y = x0 + (i % 24) * paso, t + (i // 24) * paso + (alto / 2 - 6 if teo <= 24 else 0)
            if i < teo - falta:
                h.caja(x, y, x + lado, y + lado, VINO, r=2)
            else:
                h.caja(x + 0.5, y + 0.5, x + lado - 0.5, y + lado - 0.5, None, HUMO, 0.9, r=2)
        yb = t + alto / 2
        largo = pac * 0.32
        h.caja(xb, yb - 13, xb + largo, yb + 9, OCRE, r=2)
        pct = ('%.1f' % (100 * pac / 1566)).replace('.', ',')
        h.t(xb + largo + 7, yb + 2, '%d (%s %%)' % (pac, pct), MED, 10.5, TINTA)
        nota = '%d de %d observadas' % (teo - falta, teo) if teo > 1 else 'los nueve criterios a la vez'
        if teo <= 24:
            h.t(x0 + teo * paso + 8, t + alto / 2 + 3, nota, REG, 10.5, GRIS)
            t += alto + 13
        else:
            h.t(x0, t + filas * paso + 9, nota, REG, 10.5, GRIS)
            t += alto + 24
        if k < 9:
            h.linea(M0 + 18, t - 7, XF - 18, t - 7)
    h.caja(M0 + 18, T1 - 62, XF - 18, T1 - 16, mezcla(OCRE, 0.14), r=6)
    h.t(M0 + 32, T1 - 43, 'Dos personas pueden recibir el mismo diagnóstico y compartir un solo criterio.', NEG, 12, CIRUELA)
    h.t(M0 + 32, T1 - 26, 'Ejemplo: A cumple los criterios 1, 3, 4, 5 y 6; B cumple 1, 2, 7, 8 y 9. Solo coinciden en el ánimo '
        'deprimido.', REG, 11.2, TINTA)
    h.columna(XT, T0, M1, T1, [
        ('De dónde sale el umbral', 'El número procede de una tradición de consenso. Cassidy exigió en 1957 ánimo bajo y seis de '
         'diez síntomas; Feighner fijó en 1972 los criterios de investigación, que pasaron al DSM con cinco de nueve (%s).' % z),
        ('Lo que se observó', 'En los pacientes evaluados con entrevista estructurada, el 65,6 %% eran mujeres y la media fue de 6,8 '
         'criterios. Las 57 combinaciones ausentes se concentran en los cuadros con menos criterios: 37 de las 105 posibles con '
         'cinco y ninguna de las nueve posibles con ocho (%s).' % z),
        ('Muchas maneras, pocas frecuentes', 'La dispersión tiene un límite. Nueve combinaciones reunían a más del 40 %% de la '
         'muestra, y la más común de todas, con los nueve criterios presentes, al 10 %% (%s).' % z),
        ('El recuento depende del grano', 'Si se separan los síntomas que un criterio agrupa, como insomnio e hipersomnia, las '
         'combinaciones pasan a 14.528 según %s y a 16.400 según %s. El criterio esconde parte de la diversidad que '
         'pretende ordenar.' % (z, r))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La regla politética produce grupos muy desiguales por dentro. La heterogeneidad no es un '
         'defecto de aplicación, sino una consecuencia de la definición.'),
        ('Qué no demuestra', 'Límite', 'Que haya 170 enfermedades. Una misma causa puede dar cuadros variados, y dos cuadros iguales '
         'pueden tener causas distintas.'),
        ('Para la consulta', 'Orientación', 'El diagnóstico informa de que se supera un umbral. Falta describir qué síntomas '
         'dominan, desde cuándo y en qué persona.')])
    c.showPage()


CRIT = [  # criterio, frecuencia global, y según se cumplan 5, 6, 7 u 8 criterios (%)
    ('Ánimo deprimido', 93.7, 86.3, 90.0, 95.2, 98.9), ('Falta de energía', 87.9, 76.5, 85.0, 87.3, 95.4),
    ('Concentración o indecisión', 87.2, 66.4, 79.8, 93.9, 98.6), ('Sueño', 85.7, 71.0, 82.7, 86.0, 94.3),
    ('Pérdida de interés', 82.2, 66.8, 72.4, 86.0, 92.4), ('Inutilidad o culpa', 74.1, 45.9, 61.0, 77.4, 95.1),
    ('Apetito o peso', 69.8, 45.3, 60.7, 66.8, 89.1), ('Psicomotricidad', 52.0, 20.5, 35.5, 55.8, 69.2),
    ('Muerte o suicidio', 50.0, 21.2, 32.8, 51.5, 67.0)]


def criterios(c, n):
    z, p = cita('Zimmerman 2015', n), cita('Parker 1994', n)
    h = Hoja(c, n, 'CAP. 1  ·  UNA CATEGORÍA SIN TEORÍA', 'Los nueve criterios no aparecen por igual',
             'Unos están casi siempre, aunque el cuadro sea mínimo; otros solo se añaden cuando ya hay muchos. La gravedad '
             'cambia la composición, no solo la cantidad.',
             'E · %s (transversal, 1.566 pacientes ambulatorios, 2015; E4) y %s (medida de signos, 1994; E4)' % (z, p))
    h.panel(M0, T0, XF, T1, 'Porcentaje de pacientes con cada criterio según el número total de criterios cumplidos')
    x0, cw, t0, fh = 262, 88, 212, 42
    for j, s in enumerate(['5', '6', '7', '8']):
        h.t(x0 + cw * (j + 0.5), t0 - 12, s + ' criterios', MED, 11, GRIS, 'c')
    h.t(x0 + cw * 4 + 70, t0 - 12, 'Toda la muestra', MED, 11, GRIS, 'c')
    f = lambda v: ('%.1f' % v).replace('.', ',')
    for i, (nom, tot, *vs) in enumerate(CRIT):
        t = t0 + i * fh
        h.t(x0 - 14, t + 25, nom, MED, 12, TINTA, 'd')
        for j, v in enumerate(vs):
            a = max(0.09, (v - 15) / 85) ** 1.25
            h.caja(x0 + cw * j + 2, t + 2, x0 + cw * (j + 1) - 2, t + fh - 2, mezcla(VINO, a), r=3)
            h.t(x0 + cw * (j + 0.5), t + 25.5, f(v), MED, 12.5, BLANCO if a > 0.62 else TINTA, 'c')
        xb = x0 + cw * 4 + 18
        h.caja(xb, t + 11, xb + 80, t + fh - 11, mezcla(HUMO, 0.25), r=2)
        h.caja(xb, t + 11, xb + 80 * tot / 100, t + fh - 11, OCRE, r=2)
        h.t(xb + 86, t + 25, f(tot), MED, 11, TINTA)
    h.t(M0 + 18, T1 - 14, 'Los 157 pacientes con los nueve criterios quedan incluidos en la última columna.', REG, 10, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Un núcleo casi constante', 'El ánimo deprimido, la falta de energía, los problemas de concentración y las alteraciones del '
         'sueño superan el 85 %% de la muestra. Con solo cinco criterios ya están presentes entre el 66 %% y el 86 %% de las veces '
         '(%s).' % z),
        ('Una periferia que llega después', 'Los cambios psicomotores pasan del 20,5 %% con cinco criterios al 69,2 %% con ocho; las '
         'ideas de muerte, del 21,2 %% al 67,0 %%, y la culpa, del 45,9 %% al 95,1 %% (%s).' % z),
        ('Lo frecuente no es lo específico', 'La fatiga, el sueño y la concentración son también criterios del trastorno de '
         'ansiedad generalizada en el DSM-5. La psicomotricidad, poco frecuente en los cuadros de cinco criterios, es en cambio el signo '
         'con el que Parker define la melancolía (%s).' % p),
        ('Una suma con pesos ocultos', 'El manual concede un punto a cada criterio. Un cuadro de cinco puntos sin culpa, sin '
         'inhibición y sin ideas de muerte vale lo mismo que otro reunido alrededor de ellas.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Al crecer el número de criterios, el aumento no es uniforme: se incorporan sobre todo la '
         'culpa, la psicomotricidad y las ideas de muerte.'),
        ('Qué no demuestra', 'Límite', 'Que haya un salto entre formas. Parte del aumento es aritmético, porque quien cumple ocho de '
         'nueve criterios solo puede carecer de uno.'),
        ('Para la consulta', 'Orientación', 'La inhibición observable, la culpa y las ideas de muerte orientan más que el total. '
         'Hay que buscarlas aunque la suma ya esté completa.')])
    c.showPage()


# ------------------------------------------------------------------ cap. 2
AK = [  # grupo, casos, color, detalle
    ('Trastorno bipolar', 18, VINO, 'tipo II, 14; tipo I, 4'),
    ('Trastorno unipolar', 22, CIRUELA, 'episodio único o recurrente, 18; crónico, 4'),
    ('Trastornos no afectivos', 38, OCRE, 'ansiedad, fobia u obsesión, 14; Briquet, 8; alcoholismo, 7; otros, 9'),
    ('Enfermedad médica', 10, SALVIA, 'epilepsia, 3; artritis reumatoide, 2; otras, 5'),
    ('Sin diagnóstico, probable depresión', 12, HUMO, 'intermitente, 10; aguda y pasajera, 2')]


def neurotica(c, n):
    a, k, g = cita('Akiskal 1978', n), cita('Kessing 2004', n), cita('Ghaemi 2008', n)
    h = Hoja(c, n, 'CAP. 2  ·  DE LAS DOS DEPRESIONES A UNA', 'Qué fue de cien depresiones neuróticas',
             'Tres o cuatro años después, los cien pacientes con depresión «neurótica», «reactiva» o «situacional» se habían '
             'repartido entre cinco destinos.',
             'E · %s (cohorte prospectiva, 1978; E4) y %s (registro nacional, 2004; E4)  |  H · %s (opinión de experto, 2008; E6)  |  '
             'Relación con las pp. 15–17 del Atlas clínico-geométrico del espectro afectivo' % (a, k, g))
    h.panel(M0, T0, XF, T1, 'Del diagnóstico inicial al diagnóstico de seguimiento (número de pacientes)')
    xa, xb, t0, esc, hu = 178, 392, 178, 2.72, 12
    ya = t0 + (4 * hu) / 2
    h.caja(xa - 16, ya, xa, ya + 100 * esc, CIRUELA, r=2)
    for i, s in enumerate(['Depresión', 'neurótica,', 'reactiva o', 'situacional']):
        h.t(xa - 26, ya + 100 * esc / 2 - 26 + i * 16, s, NEG, 12, CIRUELA, 'd')
    h.t(xa - 26, ya + 100 * esc / 2 + 52, '100', NEG, 24, VINO, 'd')
    yb = t0
    for nom, v, col, det in AK:
        h.cinta(xa, ya, ya + v * esc, xb, yb, yb + v * esc, col)
        h.caja(xb, yb, xb + 16, yb + v * esc, col, r=2)
        m = yb + v * esc / 2
        h.t(xb + 26, m + 2, str(v), NEG, 19, col if col != HUMO else GRIS)
        h.t(xb + 58, m - 3, nom, NEG, 11.8, TINTA)
        h.t(xb + 58, m + 11, det, REG, 9.8, GRIS, maxw=XF - xb - 66)
        ya += v * esc
        yb += v * esc + hu
    # desenlace social
    t = 524
    h.linea(M0 + 18, t - 20, XF - 18, t - 20)
    h.t(M0 + 18, t, 'Mal desenlace social', NEG, 12, CIRUELA)
    h.t(M0 + 18, t + 15, 'Sin los diez pacientes con enfermedad médica', REG, 10, GRIS)
    filas = [('Trastorno afectivo primario', 5, 40, '13 %'), ('Resto de los diagnósticos', 21, 50, '42 %'),
             ('Con componente caracterológico', 19, 24, '79 %'), ('Sin componente caracterológico', 7, 66, '11 %')]
    for i, (nom, x, de, pc) in enumerate(filas):
        xx = M0 + 18 if i < 2 else 402
        y = t + 42 + (i % 2) * 24
        h.t(xx, y, nom, REG, 11, TINTA)
        x1, lb = (xx + 142, 90) if i < 2 else (xx + 172, 100)
        h.caja(x1, y - 10, x1 + lb, y + 2, mezcla(HUMO, 0.25), r=2)
        h.caja(x1, y - 10, x1 + lb * x / de, y + 2, VINO if i != 3 and i != 0 else SALVIA, r=2)
        h.t(x1 + lb + 6, y, '%d de %d (%s)' % (x, de, pc), MED, 10, TINTA)
    h.columna(XT, T0, M1, T1, [
        ('El punto de partida', 'La etiqueta designaba depresiones leves, no psicóticas y comprensibles por sus circunstancias. '
         'Akiskal y colaboradores siguieron a cien personas así diagnosticadas para saber si nombraba una enfermedad (%s).' % a),
        ('Casi uno de cada cinco era bipolar', 'Dieciocho pacientes tuvieron manía o hipomanía. Lo leve y lo reactivo no protegen de la '
         'bipolaridad: era entonces, y sigue siendo, una fuente de error diagnóstico (%s).' % a),
        ('El carácter pesa más que el síntoma', 'El componente caracterológico, presente en veinticuatro pacientes, se asoció a mal '
         'desenlace social en diecinueve. Los tres suicidios ocurrieron fuera del grupo afectivo primario (%s).' % a),
        ('Un manual con fecha', 'Entre los «otros» figuran tres casos de «alteración de la orientación sexual», categoría vigente en 1978 '
         'y hoy retirada. Su presencia recuerda que un destino diagnóstico depende también de los prejuicios del '
         'manual.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La depresión neurótica no se comportó como una entidad única. El trabajo propuso separar el '
         'diagnóstico afectivo del carácter en dos ejes.'),
        ('Qué se discute', 'E4 y E6', 'Ghaemi propone recuperar el término para cuadros leves o moderados y ansiosos (%s). El registro '
         'danés no lo apoya: el diagnóstico fue poco estable, aunque con más reingresos que el endógeno (%s).' % (g, k)),
        ('Para la consulta', 'Orientación', 'Una depresión comprensible exige la misma búsqueda de hipomanía, consumo, enfermedad '
         'médica y estilo de carácter que cualquier otra.')])
    c.showPage()


# ------------------------------------------------------------------ cap. 3
def perfiles(c, n):
    f, z = cita('Fried y Nesse 2015a', n), cita('Zimmerman 2015', n)
    f2 = cita('Fried 2017', n)
    h = Hoja(c, n, 'CAP. 3  ·  HETEROGENEIDAD', 'Mil treinta perfiles en un solo ensayo',
             'STAR*D trató como una sola enfermedad lo que, contado síntoma a síntoma, eran 1.030 cuadros distintos en 3.703 '
             'personas.',
             'E · %s (análisis de STAR*D, 2015; E4), %s (transversal, 2015; E4) y %s (análisis de contenido, 2017; E4)  |  Los tramos '
             'intermedios se obtienen por resta' % (f, z, f2))
    h.panel(M0, T0, XF, T1, 'Los perfiles y las personas que los presentan')
    xa, xb, t0, alto = 262, 520, 214, 262
    P = [501, 499, 30]
    Q = [501, 2314, 888]
    col = [VINO, HUMO, SALVIA]
    h.t(xa - 13, t0 - 26, '1.030 perfiles', NEG, 13, CIRUELA, 'c')
    h.t(xb + 13, t0 - 26, '3.703 personas', NEG, 13, CIRUELA, 'c')
    izq = [('501', '48,6 %', 'perfiles de una', 'sola persona'), ('499', '48,4 %', 'perfiles', 'intermedios'),
           ('30', '2,9 %', 'perfiles más', 'frecuentes')]
    der = [('501', '13,5 %', 'no comparten su perfil con nadie'), ('2.314', '62,5 %', 'personas con perfiles intermedios'),
           ('888', '24,0 %', 'reunidas en los treinta más frecuentes')]
    ya = yb = t0
    for i in range(3):
        a1, b1 = ya + alto * P[i] / 1030, yb + alto * Q[i] / 3703
        h.cinta(xa, ya, a1, xb, yb, b1, col[i], 0.38)
        h.caja(xa - 26, ya, xa, a1 - 1, col[i], r=1)
        h.caja(xb, yb, xb + 26, b1 - 1, col[i], r=1)
        m = (ya + a1) / 2
        nn, pc, l1, l2 = izq[i]
        h.t(xa - 36, m + 1, '%s (%s)' % (nn, pc), NEG, 13, TINTA, 'd')
        h.t(xa - 36, m + 16, l1 + ' ' + l2, REG, 10.6, GRIS, 'd')
        m = (yb + b1) / 2
        h.t(xb + 36, m + 1, '%s (%s)' % der[i][:2], NEG, 13, TINTA)
        h.t(xb + 36, m + 16, der[i][2], REG, 10.6, GRIS, maxw=XF - xb - 44)
        ya, yb = a1, b1
    t = 524
    h.linea(M0 + 18, t - 16, XF - 18, t - 16)
    h.t(M0 + 18, t + 6, 'A igual gravedad ocurre lo mismo: 569 personas con seis síntomas exactos', NEG, 12, CIRUELA)
    xs, an = M0 + 18, XF - M0 - 36
    p1 = 97 / 188
    p2 = 162 / 188
    h.caja(xs, t + 20, xs + an * p1, t + 42, VINO, r=2)
    h.caja(xs + an * p1, t + 20, xs + an * p2, t + 42, HUMO, r=2)
    h.caja(xs + an * p2, t + 20, xs + an, t + 42, SALVIA, r=2)
    h.t(xs + 8, t + 35, '97 perfiles de una sola persona', MED, 10.8, BLANCO)
    h.t(xs + an * p1 + 8, t + 35, '65 de dos a cinco', MED, 10.8, TINTA)
    h.t(xs + an * p2 + 8, t + 35, '26 de más', MED, 10.8, BLANCO)
    h.t(xs, t + 62, 'En total, 188 perfiles, unas tres personas por perfil. La diversidad no se explica porque unos pacientes estén '
        'más graves que otros.', REG, 10.8, TINTA, maxw=an)
    h.t(xs, t + 80, 'Los tramos de 65 y 26 perfiles se derivan de los 162 presentados por cinco personas o menos.', REG, 9.8, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Qué se contó', 'El cuestionario QIDS-16 se redujo a doce síntomas, presentes o ausentes, separando insomnio de '
         'hipersomnia y agitación de inhibición. Es una simplificación que tiende a reducir el número de perfiles (%s).' % f),
        ('Un grupo sin centro', 'El perfil más común reunía al 1,8 %% de la muestra. Era además el de quienes puntuaban bajo en todo; el '
         'segundo tenía todos los síntomas salvo la hipersomnia y las ideas suicidas (%s).' % f),
        ('Por qué aquí hay más que en la consulta', 'En la p. %d se contaron 170 combinaciones. La diferencia está en el grano: allí se '
         'combinan criterios, con un mínimo de cinco; aquí, síntomas, sin umbral (%s, %s).' % (PAG['combinaciones'], z, f)),
        ('Tampoco hay una sola escala', 'Los instrumentos que miden la depresión discrepan en lo que preguntan. Siete escalas de uso '
         'común reúnen 52 síntomas y se solapan poco (%s; p. %d).' % (f2, PAG['escalas']))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Los participantes de un gran ensayo no formaban un grupo homogéneo. La puntuación total borra '
         'diferencias que podrían importar para la respuesta.'),
        ('Qué no demuestra', 'Límite', 'Que cada perfil responda a un tratamiento propio. Es una hipótesis que necesita ensayos por '
         'síntomas o por formas clínicas.'),
        ('Para la consulta', 'Orientación', 'Conviene registrar los síntomas uno a uno, y no solo la suma, y repetir siempre la '
         'misma escala en el mismo paciente.')])
    c.showPage()


def clases(c, n):
    v = cita('van Loo 2012', n)
    h = Hoja(c, n, 'CAP. 3  ·  HETEROGENEIDAD', 'La estadística busca subtipos y encuentra gravedad',
             'Una revisión de 34 análisis de variables latentes no halló subtipos sintomáticos estables: los pacientes se '
             'ordenaron de más a menos graves.',
             'E · %s (revisión sistemática, 2012; E2)  |  Búsqueda de mayo de 2012 en MEDLINE, PsycINFO y Embase' % v)
    h.panel(M0, T0, XF, T1, 'De la búsqueda a los dos resultados')
    # flujo
    y = 186
    pasos = [('1.176', 'títulos'), ('93', 'textos completos'), ('20', 'artículos'), ('34', 'análisis'), ('7.684', 'pacientes')]
    pw = (XF - M0 - 36 - 4 * 16) / 5
    for i, (a, b) in enumerate(pasos):
        x = M0 + 18 + i * (pw + 16)
        h.caja(x, y, x + pw, y + 48, mezcla(CIRUELA, 0.08), r=5)
        h.t(x + pw / 2, y + 23, a, NEG, 17, CIRUELA, 'c')
        h.t(x + pw / 2, y + 39, b, REG, 10.4, GRIS, 'c')
        if i < 4:
            h.linea(x + pw + 2, y + 24, x + pw + 14, y + 24, HUMO, 1.6)
    # 71 diferencias
    t = 268
    h.t(M0 + 18, t, 'Clases latentes: 71 diferencias significativas entre clases', NEG, 12, CIRUELA)
    h.t(M0 + 18, t + 16, 'Diez análisis, 3.270 pacientes, de dos a cinco clases', REG, 10.6, GRIS)
    for i in range(71):
        x, yy = M0 + 26 + (i % 24) * 18.2, t + 36 + (i // 24) * 18.2
        if i < 62:
            h.punto(x, yy, 7, VINO)
        else:
            h.punto(x, yy, 6.5, BLANCO, SALVIA, 1.8)
    xl = M0 + 26 + 24 * 18.2 + 14
    h.punto(xl, t + 32, 7, VINO)
    h.t(xl + 14, t + 36, '62 siguen la gravedad:', NEG, 11, TINTA)
    h.t(xl + 14, t + 50, 'la clase más grave puntúa más', REG, 10.6, GRIS, maxw=XF - xl - 26)
    h.punto(xl, t + 72, 6.5, BLANCO, SALVIA, 1.8)
    h.t(xl + 14, t + 76, '9 no la siguen: fatiga, peso', NEG, 11, TINTA, maxw=XF - xl - 26)
    h.t(xl + 14, t + 90, 'y sueño, en las dos muestras', REG, 10.6, GRIS)
    h.t(xl + 14, t + 104, 'mayores (569 y 818 pacientes)', REG, 10.6, GRIS)
    h.linea(M0 + 18, t + 122, XF - 18, t + 122)
    # factores
    t = 416
    h.t(M0 + 18, t, 'Factores: con qué frecuencia dos síntomas comparten factor', NEG, 12, CIRUELA)
    h.t(M0 + 18, t + 16, 'Análisis factoriales exploratorios y de componentes principales', REG, 10.6, GRIS)
    x0, an = 318, 330
    filas = [('Tristeza y pérdida de interés', 11 / 13, '11 de 13 análisis', VINO),
             ('Con inhibición o fatiga añadidas', 8 / 11, '8 de esos 11', OCRE),
             ('Media de todos los pares de síntomas', 97 / 461, '97 de 461 pares', HUMO)]
    for i, (nom, p, det, col) in enumerate(filas):
        yy = t + 36 + i * 32
        h.t(x0 - 12, yy + 14, nom, MED, 11.4, TINTA, 'd')
        h.caja(x0, yy, x0 + an, yy + 20, mezcla(HUMO, 0.18), r=2)
        h.caja(x0, yy, x0 + an * p, yy + 20, col, r=2)
        h.t(x0 + an + 8, yy + 14, det, MED, 10.6, TINTA)
    yy = t + 36 + 96
    for q in range(0, 101, 25):
        h.linea(x0 + an * q / 100, yy - 4, x0 + an * q / 100, yy + 1, HUMO)
        h.t(x0 + an * q / 100, yy + 13, '%d %%' % q, REG, 9.6, GRIS, 'c')
    h.caja(M0 + 18, T1 - 46, XF - 18, T1 - 14, mezcla(OCRE, 0.14), r=6)
    h.t(M0 + 32, T1 - 25, 'De los 27 factores con dos o más síntomas, 22 tenían una composición que ningún otro análisis repitió.', MED,
        11.4, CIRUELA, maxw=XF - M0 - 60)
    h.columna(XT, T0, M1, T1, [
        ('La pregunta', 'Si existen formas naturales de depresión, un método que agrupe pacientes por sus síntomas, sin teoría previa, '
         'debería reencontrarlas. La revisión reunió los estudios publicados hasta mayo de 2012 (%s).' % v),
        ('Lo que encontró', 'Las clases se separaron por cantidad y no por cualidad. Los factores coincidieron en un núcleo de tristeza '
         'y pérdida de interés, a menudo con inhibición o fatiga, y divergieron en casi todo lo demás (%s).' % v),
        ('Un instrumento pobre', 'Solo seis de los 34 análisis midieron los doce síntomas en sus dos direcciones. En la mayoría '
         'faltaban el aumento de peso y la hipersomnia, justo los que definirían una forma atípica (%s).' % v),
        ('La excepción que interesa', 'Las nueve diferencias ajenas a la gravedad afectan al peso, el sueño y la fatiga. Son pocas, '
         'pero apuntan a la distinción entre melancólica y atípica, que dos estudios de población sí encontraron (%s).' % pag('ejes'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'Con los síntomas de los manuales, los métodos estadísticos no han dado subtipos estables ni '
         'repetidos hasta 2012.'),
        ('Qué no demuestra', 'Límite', 'Que las formas no existan. Los signos observables, el curso y la biología no entraban en los '
         'análisis, y lo que no se mide no puede aparecer.'),
        ('Para la consulta', 'Orientación', 'La melancolía, la psicosis o la atipicidad se buscan explorando. No surgen de un '
         'cuestionario de síntomas comunes.')])
    fr = tuple(cita(x, n) for x in ('Kendell 2003',))
    h.franja('Sin fronteras naturales', 'Kendell y Jablensky encontraron pocas pruebas de que los trastornos mentales estén separados entre sí, o de la normalidad, por una zona con pocos casos intermedios. Una categoría puede ser útil sin ser válida en ese sentido ({0}).'.format(*fr),
             'Experto · E6', '{0} (2003; E6)'.format(*fr))
    c.showPage()


def ejes(c, n):
    k, s, v = cita('Kendler 1996', n), cita('Sullivan 1998', n), cita('van Loo 2012', n)
    h = Hoja(c, n, 'CAP. 3  ·  HETEROGENEIDAD', 'Dos ejes en la población: cuánta depresión y en qué dirección',
             'Al separar comer y dormir de más de comer y dormir de menos, dos estudios hallaron una depresión atípica junto a la típica, y no solo una más leve.',
             'E · %s (1.029 parejas de gemelas, 1996; E4), %s (2.836 personas de la encuesta nacional de comorbilidad de Estados Unidos, 1998; E4)  |  %s (revisión sistemática, 2012; E2)' % (k, s, v))
    h.panel(M0, T0, XF, T1, 'Las clases de cada estudio, ordenadas por gravedad y por dirección')
    x0, x1, xm, y0, y1, ym = 176, XF - 18, 463, 200, 432, 316
    for (a, b), (d, e), col in (((x0, xm), (y0, ym), VINO), ((xm, x1), (y0, ym), SALVIA), ((x0, xm), (ym, y1), VINO), ((xm, x1), (ym, y1), SALVIA)):
        h.caja(a + 3, d + 3, b - 3, e - 3, mezcla(col, .16 if d == y0 else .07), r=6)
    h.t((x0 + xm) / 2, 191, 'Típica: come y duerme menos', NEG, 12, VINO, 'c')
    h.t((xm + x1) / 2, 191, 'Atípica: come y duerme más', NEG, 12, SALVIA, 'c')
    h.t(x0 - 14, 255, 'Grave', NEG, 13, CIRUELA, 'd')
    h.t(x0 - 14, 371, 'Leve', NEG, 13, CIRUELA, 'd')
    for x, y, ken, sul in ((x0, y0, 'Típica grave', 'Típica grave'), (xm, y0, None, 'Atípica grave'), (x0, ym, 'Típica leve', 'Típica leve'), (xm, ym, 'Atípica', 'Atípica leve')):
        for j, (et, nom, col) in enumerate((('Gemelas, 1996', ken, AZUL), ('Encuesta, 1998', sul, OCRE))):
            yy = y + 38 + j * 44
            if nom:
                h.punto(x + 28, yy, 9, col)
                h.t(x + 46, yy - 2, nom, NEG, 12.6, TINTA)
                h.t(x + 46, yy + 13, et, REG, 10.6, GRIS)
            else:
                h.punto(x + 28, yy, 8.5, BLANCO, HUMO, 1.4)
                h.t(x + 46, yy - 2, 'Sin clase propia', MED, 12, GRIS)
                h.t(x + 46, yy + 13, et, REG, 10.6, GRIS)
    h.t(M0 + 18, 452, 'El estudio de 1996 obtuvo siete clases, tres de ellas con importancia clínica. El de 1998 obtuvo seis, y estas cuatro cruzan los dos ejes.', REG, 10.8, GRIS,
        maxw=XF - M0 - 36)
    h.linea(M0 + 18, 466, XF - 18, 466)
    h.t(M0 + 18, 487, 'Qué acompaña a cada eje en la encuesta nacional (%s)' % s, NEG, 12.6, CIRUELA)
    for x, tit, col, tx in ((M0 + 18, 'La gravedad', VINO, 'Episodios más numerosos y más largos, peores consecuencias, más comorbilidad, y rasgos de personalidad y actitudes más desviados. Más '
                             'trastornos por alcohol o drogas en los padres.'),
                            (M0 + 18 + 350, 'La atipicidad', SALVIA, 'Menos consecuencias que la típica, más trastorno de conducta y fobia social, más dependencia interpersonal y menos autoestima. También más '
                             'trastornos por alcohol o drogas en los padres.')):
        h.caja(x, 499, x + 338, T1 - 14, mezcla(col, .09), r=6)
        h.caja(x, 499, x + 5, T1 - 14, col)
        h.t(x + 18, 521, tit, NEG, 13, col)
        h.parrafo(x + 18, 541, 306, tx, REG, 11.6, 16, TINTA, 5)
    h.columna(XT, T0, M1, T1, [
        ('Preguntar en las dos direcciones', 'Los dos trabajos analizaron catorce síntomas del DSM-III-R desagregados. El primero usó los del último año en gemelas; el '
         'segundo, los del peor episodio de la vida en ambos sexos (%s, %s).' % (k, s)),
        ('Atípica no quiere decir grave', 'En las gemelas, la clase atípica igualó en gravedad a la típica leve. Se distinguía por comer y dormir más, por episodios cortos y '
         'frecuentes y por la tendencia a la obesidad (%s).' % k),
        ('El síndrome se repite', 'Quien recaía tendía a presentar el mismo síndrome. Las parejas con depresión lo compartían más de lo esperable por azar, y las '
         'monocigóticas más que las dicigóticas (%s).' % k),
        ('Por qué no contradice la revisión', 'En la revisión de 2012, casi todas las diferencias seguían la gravedad, pero la mayoría de los análisis no medía el aumento de peso ni la '
         'hipersomnia (%s, %s).' % (v, pag('clases')))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'En población general, la dirección del sueño y del apetito separa a los pacientes además de la gravedad, con apoyo del curso y de los gemelos.'),
        ('Qué no demuestra', 'Límite', 'Que esta clase atípica sea la del DSM. Los autores de 1998 dicen que la correspondencia no se conoce, y ambos estudios son del mismo grupo.'),
        ('Para la consulta', 'Orientación', 'Se pregunta si come y duerme de más o de menos, y no solo si han cambiado el apetito y el sueño.')])
    c.showPage()
