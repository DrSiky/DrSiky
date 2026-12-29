"""Capítulo 7, depresión ansiosa, atípica y mixta: pronóstico, inhibidores de la monoaminooxidasa, perfil inmunometabólico,
criterios de la depresión mixta y ensayos.

A texto completo: Koukopoulos 2007, Sani 2014 y 2018, Tsai 2017, Swann 2017, Durgam 2025, Penninx 2025, Park 2026. El resto se cita por su resumen."""
import math

from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 7  ·  ANSIOSA, ATÍPICA Y MIXTA'
coma = lambda v, d=1: (('%%.%df' % d) % v).replace('.', ',')


def _pal(h, x0, an, mx, y, nom, v, col, suf=' %', d=1):
    """Fila de piruleta: nombre a la izquierda, línea y punto."""
    X = x0 + an * v / mx
    h.t(x0 - 12, y + 4, nom, MED, 11.2, TINTA, 'd')
    h.linea(x0, y, X, y, mezcla(col, .5), 3)
    h.punto(X, y, 7, col)
    h.t(X + 13, y + 5, (coma(v, d) if v % 1 else '%d' % v) + suf, NEG, 11.8, col)


def ansiosa(c, n):
    fa, ga, gb, zi, pa, ha, w, la = (cita(x, n) for x in ('Fava 2008', 'Gaspersz 2017a', 'Gaspersz 2017b', 'Zimmerman 2019', 'Papakostas 2008',
                                                          'Hasin 2018', 'OMS 2026', 'Lam 2024'))
    h = Hoja(c, n, CAP, 'La ansiedad retrasa la remisión',
             'Más de la mitad de los deprimidos tiene ansiedad relevante. Tardan más en remitir, toleran peor el fármaco y no hay un antidepresivo propio '
             'para ellos.',
             'E · %s (STAR*D, 2.876 pacientes, 2008; E4), %s (NESDA, 1.080 pacientes, 2017; E4), %s (149 tratados, 2017; E4), %s (MIDAS, 260, 2019; E4), %s '
             '(análisis conjunto de 10 ensayos, 2008; E2), %s (NESARC-III, 2018; E4), %s (CANMAT; E1)  |  F · %s (CIE-11)' % (fa, ga, gb, zi, pa, ha, la, w))
    h.panel(M0, T0, XF, T1, 'Síntomas de ansiedad o trastorno de ansiedad: ¿qué predice el curso a dos años? (NESDA)')
    x0, an = 330, 330
    lo, hi = math.log(.5), math.log(2.5)
    X = lambda v: x0 + an * (math.log(v) - lo) / (hi - lo)
    for q in (.5, 1, 2):
        h.linea(X(q), 172, X(q), 334, GRIS if q == 1 else mezcla(HUMO, .5), 1.1 if q == 1 else .7)
        h.t(X(q), 350, coma(q) if q % 1 else '%d' % q, REG, 9.8, GRIS, 'c')
    F = [('Depresión crónica', 'odds ratio', 1.96, 'p < 0,001', 1.11, 'p = 0,49'), ('Rapidez de la remisión', 'hazard ratio', .75, 'p = 0,002', .94,
                                                                                     'p = 0,55')]
    for i, (a, b, v1, p1, v2, p2) in enumerate(F):
        y = 192 + i * 80
        h.t(M0 + 18, y + 12, a, NEG, 12.4, CIRUELA)
        h.t(M0 + 18, y + 28, b, REG, 10.6, GRIS)
        for j, (v, pv, col, nom) in enumerate(((v1, p1, VINO, 'malestar ansioso'), (v2, p2, GRIS, 'trastorno de ansiedad'))):
            yy = y + j * 30
            h.t(x0 - 12, yy + 4, nom, MED, 10.6, TINTA, 'd')
            h.linea(X(1), yy, X(v), yy, mezcla(col, .5), 3)
            h.punto(X(v), yy, 7, col)
            if v > 1:
                h.t(X(v) + 13, yy + 5, coma(v, 2) + '  ' + pv, NEG, 11, col)
            else:
                h.t(X(1) + 13, yy + 5, coma(v, 2) + '  ' + pv, NEG, 11, col)
    h.linea(M0 + 18, 364, XF - 18, 364)
    h.t(M0 + 18, 385, 'Cuántos deprimidos la tienen', NEG, 13, CIRUELA)
    for i, (nom, v, col) in enumerate([('Población, NESARC-III', 74.6, OCRE), ('Consulta, MIDAS', 75, OCRE), ('Cohorte, NESDA', 54.2, OCRE),
                                       ('Ensayo, STAR*D', 53.2, OCRE)]):
        _pal(h, 190, 150, 100, 410 + i * 27, nom, v, col)
    h.parrafo(M0 + 18, 524, 336, 'STAR*D usó el factor de ansiedad y somatización de Hamilton; los demás, el especificador del DSM-5 o ítems '
              'equivalentes. La cifra de MIDAS es aproximada.', REG, 10.4, 14, GRIS, 4)
    h.t(430, 385, 'Respuesta con cada antidepresivo', NEG, 13, CIRUELA)
    for i, (nom, v, col) in enumerate([('Serotoninérgico', 65.4, AZUL), ('Bupropión', 59.4, GRIS)]):
        _pal(h, 530, 150, 100, 410 + i * 27, nom, v, col)
    h.parrafo(430, 474, 324, 'Son 1.275 pacientes con depresión ansiosa. La diferencia es significativa (p = 0,03) y pequeña: hay que tratar a 17 '
              'para que uno más responda. Sin ansiedad alta no hubo diferencia (PA).'.replace('PA', pa), REG, 11.2, 15.4, TINTA, 5)
    h.columna(XT, T0, M1, T1, [
        ('Qué anotar', 'La CIE-11 tiene un calificador de síntomas de ansiedad prominentes y otro de ataques de pánico. Si se cumplen los requisitos de un '
         'trastorno de ansiedad, se diagnostica también (%s).' % w),
        ('Cinco ítems bastan', 'El malestar ansioso apenas coincidió con los trastornos de ansiedad diagnosticados, con un kappa de 0,09, y predijo mejor '
         'la cronicidad y la discapacidad (%s).' % ga),
        ('Con tratamiento', 'En STAR*D remitieron menos y más tarde, tanto con citalopram como al cambiar o potenciar, y sufrieron más efectos adversos '
         '(FA). En NESDA la odds de remisión cayó a 0,44 (GB).'.replace('FA', fa).replace('GB', gb)),
        ('Qué elegir', 'CANMAT reconoce la peor respuesta y no señala un fármaco específico (%s). El bupropión no queda proscrito: su desventaja frente a '
         'los serotoninérgicos es de seis puntos (%s).' % (la, pa))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La ansiedad dentro del episodio empeora el pronóstico aunque no llegue a ser un trastorno. Vale más preguntar '
         'por los síntomas que por el diagnóstico.'),
        ('Qué no demuestra', 'Límite', 'Que forme un subtipo aparte. Afecta a entre la mitad y las tres cuartas partes de los deprimidos y puede reflejar '
         'gravedad.'),
        ('Para la consulta', 'Orientación', 'Conviene avisar de que la mejoría puede tardar, empezar con dosis bajas y revisar pronto. Una ansiedad con '
         'agitación e irritabilidad obliga a pensar en un estado mixto.')])
    c.showPage()


def atipica(c, n):
    li, qu, st, ja, mg, he, s9, cu = (cita(x, n) for x in ('Liebowitz 1988', 'Quitkin 1990', 'Stewart 1997', 'Jarrett 1999', 'McGrath 2000',
                                                          'Henkel 2006', 'Stewart 2009', 'Cuijpers 2017'))
    h = Hoja(c, n, CAP, 'Depresión atípica: la que respondía a la fenelzina',
             'Nació de una respuesta farmacológica. La ventaja del inhibidor de la monoaminooxidasa sobre el tricíclico se replicó, pero no se observa '
             'frente a los serotoninérgicos.',
             'E · %s (119 pacientes, 1988; E3), %s (90, 1990; E3), %s (60, 1997; E3), %s (108, 1999; E3), %s (154, 2000; E3), %s (metaanálisis, 2006; E2), %s '
             '(805, 2017; E2)  |  H · %s (revisión, 2009; E6)' % (li, qu, st, ja, mg, he, cu, s9))
    h.panel(M0, T0, XF, T1, 'Tres ensayos en depresión atípica')
    B = [('1988', 'Respuesta a las 6 semanas', '119 pacientes', li, [('Fenelzina', 71, VINO), ('Imipramina', 50, OCRE), ('Placebo', 28, GRIS)]),
         ('1997', 'Recurrencia en 6 meses', '60 con depresión crónica', st, [('Sigue con fenelzina', 23, VINO), ('Pasa de fenelzina a placebo', 87, GRIS),
                                                                     ('Sigue con imipramina', 41, OCRE), ('Pasa de imipramina a placebo', 47, GRIS)]),
         ('1999', 'Respuesta a las 10 semanas', '108 pacientes', ja, [('Fenelzina', 58, VINO), ('Terapia cognitiva', 58, SALVIA), ('Placebo', 28, GRIS)])]
    x0, an = 390, 290
    y = 186
    for q in (0, 25, 50, 75, 100):
        X = x0 + an * q / 100
        h.linea(X, 172, X, 470, GRIS if q == 0 else mezcla(HUMO, .5), .8)
        h.t(X, 484, '%d %%' % q, REG, 9.8, GRIS, 'c')
    for i, (a, tit, sub, k, F) in enumerate(B):
        ya = y
        h.t(M0 + 18, y + 8, a, NEG, 17, CIRUELA)
        h.t(M0 + 18, y + 26, tit, NEG, 10.8, TINTA)
        h.t(M0 + 18, y + 42, '%s (%s)' % (sub, k), REG, 10.4, GRIS)
        for nom, v, col in F:
            _pal(h, x0, an, 100, y + 3, nom, v, col)
            y += 26
        y = max(y, ya + 44)
        if i < 2:
            h.linea(M0 + 18, y - 4, XF - 18, y - 4)
            y += 16
    h.linea(M0 + 18, 498, XF - 18, 498)
    h.t(M0 + 18, 518, 'Metaanálisis de 2006: tamaño del efecto de los inhibidores de la monoaminooxidasa', NEG, 12, CIRUELA)
    for i, (a, v, s) in enumerate([('frente a placebo', '0,45', 'eficaces'), ('frente a tricíclicos', '0,27', 'IC 95 %: 0,16 a 0,42'),
                                   ('frente a serotoninérgicos', '0,02', 'IC 95 %: −0,10 a 0,14')]):
        x = M0 + 18 + i * 240
        h.t(x, 556, v, NEG, 28, (VINO, OCRE, GRIS)[i])
        h.t(x + 72, 544, a, MED, 11, TINTA)
        h.t(x + 72, 560, s, REG, 10.4, GRIS)
    h.t(M0 + 18, 590, 'Ocho publicaciones y once comparaciones (%s). Los autores consideran insuficientes los datos frente a serotoninérgicos.' % he,
        REG, 10.6, GRIS, maxw=XF - M0 - 36)
    h.columna(XT, T0, M1, T1, [
        ('Qué la define', 'El ánimo mejora ante lo agradable. Se suman al menos dos rasgos: comer o dormir en exceso, pesadez de plomo en los miembros y '
         'sensibilidad al rechazo de toda la vida. La CIE-11 no la recoge como calificador.'),
        ('La réplica', 'Una segunda muestra de 90 pacientes repitió el resultado de 1988. No repitió que la ventaja dependiera de los ataques de pánico '
         '(%s).' % qu),
        ('La alternativa', 'La fluoxetina igualó a la imipramina, ambas superaron al placebo, y se toleró mejor (%s). La terapia cognitiva igualó a la '
         'fenelzina (%s).' % (mg, ja)),
        ('¿Predice el tratamiento?', 'Sus defensores la consideran un síndrome válido, distinto de la melancolía (S9). Con datos individuales de 805 '
         'pacientes, no indicó si convenía terapia cognitiva o fármaco (CU). Tampoco orienta entre los antidepresivos actuales (PG).'.replace('S9', s9).replace('CU', cu).replace(
             'PG', p('subtipos')))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2 y E3', 'La fenelzina es eficaz en la depresión atípica y supera a la imipramina. Retirarla a los seis meses se '
         'siguió de recurrencia en casi nueve de cada diez.'),
        ('Qué no demuestra', 'Límite', 'Que el inhibidor supere a los fármacos actuales. Los ensayos clásicos proceden en su mayoría de un mismo '
         'grupo y compararon con imipramina.'),
        ('Para la consulta', 'Orientación', 'Un serotoninérgico o la terapia cognitiva sirven para empezar. El inhibidor de la monoaminooxidasa se guarda '
         'para cuando fallan. Antes se busca bipolaridad (Atlas, pp. 113–116).')])
    fr = tuple(cita(x, n) for x in ('West 1959',))
    h.franja('El origen del nombre', 'En 1959, West y Dally estudiaron a 101 pacientes tratados con iproniazida, el primer IMAO. Mejoraron 58, y entre ellos distinguieron un grupo de depresiones «atípicas», con ansiedad fóbica, que no habían respondido a otros tratamientos ({0}).'.format(*fr),
             'Serie · E5', '{0} (101 pacientes, 1959; E5)'.format(*fr))
    c.showPage()


PGS = [('Índice de masa corporal', 1.35, 1.29, 1.42, VINO), ('Diabetes tipo 2', 1.22, 1.16, 1.28, VINO), ('Proteína C reactiva', 1.12, 1.07, 1.17, VINO),
       ('Resistencia a la insulina', 1.11, 1.06, 1.16, VINO), ('Depresión mayor', 1.10, 1.06, 1.15, AZUL), ('TDAH', 1.08, 1.04, 1.13, AZUL),
       ('Trastorno bipolar', 1.07, 1.02, 1.12, AZUL), ('Neuroticismo', 1.07, 1.02, 1.12, AZUL), ('Ser madrugador', .94, .90, .98, OCRE),
       ('Colesterol HDL', .91, .87, .95, VINO)]


def inmunometabolica(c, n):
    sh, mi, l3, l2, pe = (cita(x, n) for x in ('Shin 2026', 'Milaneschi 2017', 'Lamers 2013', 'Lamers 2012', 'Penninx 2025'))
    h = Hoja(c, n, CAP, 'El reverso metabólico de la depresión atípica',
             'Comer y dormir de más señala un perfil genético y sanguíneo distinto: sobrepeso, resistencia a la insulina e inflamación de bajo grado.',
             'E · %s (14.897 personas con depresión, 2026; E4), %s (26.628 personas, 2017; E4), %s (NESDA, 776, 2013; E4), %s (NESDA, 488, 2012; E4)  |  '
             'H · %s (revisión, 2025; E6)' % (sh, mi, l3, l2, pe))
    h.panel(M0, T0, XF, T1, 'Carga genética de quienes ganan peso y duermen de más (odds ratio por puntuación poligénica)')
    x0, an = 230, 410
    lo, hi = math.log(.84), math.log(1.46)
    X = lambda v: x0 + an * (math.log(v) - lo) / (hi - lo)
    t0, fh = 188, 24.5
    fin = t0 + fh * 10 - 10
    for q in (.9, 1, 1.2, 1.4):
        h.linea(X(q), t0 - 14, X(q), fin, GRIS if q == 1 else mezcla(HUMO, .5), 1.1 if q == 1 else .7)
        h.t(X(q), fin + 14, coma(q) if q != 1 else '1', REG, 9.8, GRIS, 'c')
    for i, (nom, v, a, b, col) in enumerate(PGS):
        y = t0 + i * fh
        h.t(x0 - 14, y + 4, nom, MED, 11.4, TINTA, 'd')
        h.linea(X(a), y, X(b), y, col, 2.4)
        h.punto(X(v), y, 6, col)
        h.t(XF - 18, y + 4, '%s (%s–%s)' % (coma(v, 2), coma(a, 2), coma(b, 2)), MED, 10.8, col, 'd')
    h.parrafo(M0 + 18, fin + 34, XF - M0 - 36, 'Vino, rasgos metabólicos e inflamatorios; azul, trastornos mentales; ocre, cronotipo. Se compara a 3.098 '
              'personas con ese perfil con el resto de los deprimidos. IC del 95 %% (%s).' % sh, REG, 10.6, 14.2, GRIS, 3)
    t = fin + 76
    h.linea(M0 + 18, t - 12, XF - 18, t - 12)
    h.t(M0 + 18, t + 8, 'Dos perfiles crónicos (%s)' % l3, NEG, 12.6, CIRUELA)
    cols = [(330, 'Melancólica'), (560, 'Atípica')]
    for x, s in cols:
        h.t(x, t + 8, s, NEG, 11.6, CIRUELA)
    T = [('Cortisol matutino', 'elevado', 'como los controles'), ('Marcadores inflamatorios', 'más bajos que en la atípica', 'elevados'),
         ('Peso, cintura y triglicéridos', 'más bajos que en la atípica', 'elevados'), ('Colesterol HDL', 'más alto que en la atípica', 'reducido')]
    for i, (a, b, d) in enumerate(T):
        y = t + 28 + i * 23
        if i % 2 == 0:
            h.caja(M0 + 10, y - 11, XF - 10, y + 12, mezcla(HUMO, .10))
        h.t(M0 + 18, y + 4, a, MED, 11, TINTA)
        h.t(330, y + 4, b, NEG if b == 'elevado' else REG, 11, VINO if b == 'elevado' else TINTA)
        h.t(560, y + 4, d, NEG if d in ('elevados', 'reducido') else REG, 11, VINO if d in ('elevados', 'reducido') else TINTA)
    if t + 28 + 3 * 23 + 12 > T1:
        h.aviso('inmunometabolica: tabla baja')
    h.columna(XT, T0, M1, T1, [
        ('Genes compartidos', 'En quienes ganan apetito o peso, la depresión comparte genes con el índice de masa corporal: correlación de 0,53. En quienes '
         'los pierden, la correlación fue de −0,28 y no llegó a la significación (%s).' % mi),
        ('Un perfil que dura', 'En NESDA, el tipo atípico grave fue el más estable: el 79 %% seguía en él dos años después. Había en él más mujeres y más '
         'obesidad (%s).' % l2),
        ('La propuesta', 'Penninx y colaboradores hablan de depresión inmunometabólica: síntomas de energía, inflamación leve y alteración metabólica. '
         'Calculan que afecta a entre el 20 y el 30 %% de los deprimidos (%s).' % pe),
        ('Con los fármacos', 'Los afectados refieren menos beneficio de los serotoninérgicos, con OR 0,88, y de los duales, con OR 0,85. Ganan más peso '
         'con el tratamiento, con OR 2,89 (%s).' % sh)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'El aumento de apetito y de sueño no es un detalle: separa a un grupo con otra carga genética y otro riesgo '
         'físico.'),
        ('Qué no demuestra', 'Límite', 'Que la inflamación cause la depresión, ni que un antiinflamatorio la cure. La respuesta al fármaco es la que '
         'recuerda el paciente.'),
        ('Para la consulta', 'Orientación', 'Si hay hiperfagia e hipersomnia, se miden peso, cintura, glucosa y lípidos desde el principio, y se evita el '
         'antidepresivo que más engorda.')])
    c.showPage()


def mixtacriterio(c, n):
    k9, k7, k4, s4, sa, mi, na, pk, ha, mj, w = (cita(x, n) for x in (
        'Koukopoulos 1999', 'Koukopoulos 2007', 'Koukopoulos 2014', 'Sani 2014', 'Sani 2018', 'Mineo 2022', 'Na 2021', 'Park 2026', 'Hasin 2018',
        'Maj 2006', 'OMS 2026'))
    h = Hoja(c, n, CAP, 'Depresión mixta: dos definiciones, dos poblaciones',
             'El DSM-5 busca euforia y grandeza dentro de la depresión. Koukopoulos buscaba tensión, agitación y pensamientos agolpados, que son mucho más '
             'frecuentes.',
             'E · %s (300 pacientes, 2022; E4), %s (219, 2014; E4), %s (1.026 depresiones, 2007; E4), %s (metaanálisis, 2021; E2), %s (3.000 mujeres, 2026; '
             'E4), %s (2018; E4), %s (2006; E4), %s (escala, 2018; E4)  |  H · %s y %s (1999 y 2014; E6)' % (mi, s4, k7, na, pk, ha, mj, sa, k9, k4))
    h.panel(M0, T0, XF, T1, 'Los mismos 300 pacientes con dos criterios')
    # Matriz de 300 puntos: 165 según Koukopoulos, 44 según el DSM-5
    for j, (tit, k, col, sub) in enumerate((('Rasgos mixtos del DSM-5', 44, OCRE, '15 %'), ('Depresión mixta de Koukopoulos', 165, VINO, '55 %'))):
        x = M0 + 18 + j * 366
        h.t(x, 184, tit, NEG, 12.6, col)
        for i in range(300):
            h.punto(x + 5 + (i % 25) * 9.8, 202 + (i // 25) * 9.8, 3.6, col if i < k else mezcla(HUMO, .35))
        h.t(x + 262, 240, '%d' % k, NEG, 30, col)
        h.t(x + 262, 258, 'de 300', MED, 11, TINTA)
        h.t(x + 262, 276, sub, NEG, 14, col)
    h.t(M0 + 18, 336, 'Eran 155 pacientes con depresión mayor y 145 con trastorno bipolar en episodio depresivo (%s).' % mi, REG, 10.8, GRIS)
    h.linea(M0 + 18, 350, XF - 18, 350)
    h.t(M0 + 18, 371, 'Qué cuenta cada uno', NEG, 13, CIRUELA)
    h.parrafo(M0 + 18, 392, 330, 'DSM-5: al menos tres síntomas maníacos que no se solapen con la depresión, como ánimo elevado, grandiosidad, '
              'verborrea, fuga de ideas, más energía o menos necesidad de dormir. No admite irritabilidad, distraibilidad ni agitación.',
              REG, 11.2, 15.6, TINTA, 6)
    h.parrafo(M0 + 18, 494, 330, 'Koukopoulos, 1999: depresión mayor con al menos dos de tres: agitación motora, agitación psíquica o tensión interior '
              'intensa, y pensamiento acelerado o agolpado (%s).' % k9, REG, 11.2, 15.6, TINTA, 5)
    h.parrafo(M0 + 18, 570, 330, 'La CIE-11 no incluye un calificador mixto para la depresión.', REG, 11.2, 15.6, GRIS, 2)
    h.t(404, 371, 'Síntomas en 219 depresiones mixtas', NEG, 13, CIRUELA)
    for i, (nom, v) in enumerate([('Agitación psíquica o tensión', 97), ('Sin inhibición', 82), ('Sufrimiento dramático o llanto', 53),
                                  ('Locuacidad', 49), ('Pensamiento acelerado', 48)]):
        _pal(h, 586, 118, 100, 396 + i * 28, nom, v, VINO)
    h.parrafo(404, 550, 350, 'Pacientes de Roma con tres o más de ocho síntomas (%s): 124 bipolares, 72 con depresión mayor y 23 en su primer '
              'episodio. En la mitad, el cuadro se asoció a un antidepresivo, sin que el diseño permita atribuirle la causa.' % s4,
              REG, 10.6, 14.4, GRIS, 5)
    h.columna(XT, T0, M1, T1, [
        ('La discrepancia', 'Koukopoulos llamó a los criterios del DSM-5 una despedida de la depresión mixta. Exigen los síntomas menos frecuentes de ese '
         'estado (%s).' % k4),
        ('Cuánto hay según el DSM-5', 'El 11,6 % de los episodios depresivos en el metaanálisis (NA). En población, el 15,5 % de las depresiones mayores '
         '(HA). En 3.000 mujeres coreanas, el 4,6 % (PK).'.replace('NA', na).replace('HA', ha).replace('PK', pk)),
        ('Cuánto según Koukopoulos', 'Un tercio de 1.026 depresiones en su centro de Roma, y el 30 %% de las 355 unipolares (%s). Su grupo elaboró después '
         'una escala, con dos dimensiones: ira y excitación psicomotora (%s).' % (k7, sa)),
        ('¿Sigue siendo unipolar?', 'Entre los agitados, tener dos síntomas maníacos se asoció a familiares con trastorno bipolar I y a más ideas de suicidio '
         '(%s). Umbrales y bipolaridad: Atlas, pp. 160 y 164–166.' % mj)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La definición decide la frecuencia. Con los mismos enfermos, Koukopoulos encuentra casi cuatro veces más '
         'depresiones mixtas que el DSM-5.'),
        ('Qué se discute', 'E4 y E6', 'Si la agitación con angustia es un estado mixto o una depresión ansiosa grave. Ambos criterios orientan de forma '
         'parecida hacia la bipolaridad (%s).' % mi),
        ('Para la consulta', 'Orientación', 'Hay que preguntar por la tensión interior, la ira y los pensamientos que se agolpan. El paciente rara vez '
         'los refiere por su cuenta, y obligan a valorar el riesgo de suicidio.')])
    c.showPage()


def mixtaensayos(c, n):
    su, du, ts, sw, xi, k7, s4, la = (cita(x, n) for x in ('Suppes 2016', 'Durgam 2025', 'Tsai 2017', 'Swann 2017', 'Xiao 2025', 'Koukopoulos 2007',
                                                          'Sani 2014', 'Lam 2024'))
    h = Hoja(c, n, CAP, 'Tratar la depresión mixta: dos ensayos y una advertencia',
             'Lurasidona y lumateperona superan al placebo en la depresión mayor con rasgos mixtos. El antidepresivo solo no se ha puesto a prueba en ella.',
             'E · %s (209 pacientes, 2016; E3), %s (385 pacientes, 185 unipolares, 2025; E3), %s y %s (análisis posteriores, 2017; E4), %s (revisión '
             'sistemática, 2025; E2), %s (2007; E4), %s (2014; E4), %s (CANMAT; E1)' % (su, du, ts, sw, xi, k7, s4, la))
    h.panel(M0, T0, XF, T1, 'Descenso de la MADRS a las 6 semanas en la depresión mayor con rasgos mixtos')
    x0, an = 300, 400
    X = lambda v: x0 + an * v / 25
    for q in (0, 5, 10, 15, 20, 25):
        h.linea(X(q), 172, X(q), 404, GRIS if q == 0 else mezcla(HUMO, .5), .8)
        h.t(X(q), 418, '−%d' % q if q else '0', REG, 9.8, GRIS, 'c')
    F = [('Lurasidona, ensayo completo', '209 pacientes', 13.0, 20.5, '0,80', VINO), ('Con ansiedad moderada o grave', 'análisis posterior', 13.0, 22.0,
                                                                                    '0,95', OCRE),
         ('Con ansiedad leve', 'análisis posterior', 12.8, 18.4, '0,59', OCRE), ('Con irritabilidad', 'análisis posterior', 9.5, 22.6, '1,4', OCRE),
         ('Sin irritabilidad', 'análisis posterior', 13.8, 19.9, '0,7', OCRE)]
    for i, (a, b, v0, v1, d, col) in enumerate(F):
        y = 194 + i * 45
        h.t(M0 + 18, y + 1, a, NEG, 11.8, col)
        h.t(M0 + 18, y + 16, b, REG, 10.2, GRIS)
        h.linea(X(v0), y + 4, X(v1), y + 4, mezcla(col, .45), 5)
        h.punto(X(v0), y + 4, 7, BLANCO, GRIS, 2)
        h.punto(X(v1), y + 4, 7.5, col)
        h.t(X(v0) - 13, y + 8, coma(v0), MED, 10.8, GRIS, 'd')
        h.t(X(v1) + 13, y + 8, coma(v1), NEG, 11.4, col)
        h.t(XF - 18, y + 8, 'd ' + d, NEG, 11.4, col, 'd')
    h.punto(M0 + 24, 436, 5, BLANCO, GRIS, 1.8)
    h.t(M0 + 36, 440, 'placebo', MED, 10.6, GRIS)
    h.punto(M0 + 100, 436, 5.4, VINO)
    h.t(M0 + 112, 440, 'lurasidona, de 20 a 60 mg/día.  d: tamaño del efecto (%s, %s, %s)' % (su, ts, sw), MED, 10.6, TINTA)
    h.linea(M0 + 18, 456, XF - 18, 456)
    h.t(M0 + 18, 477, 'Lumateperona, 42 mg/día, en los 185 pacientes unipolares (%s)' % du, NEG, 12.8, CIRUELA)
    for i, (nom, a, b) in enumerate([('Respuesta', 63.0, 39.1), ('Remisión', 40.2, 20.7)]):
        x = M0 + 18 + i * 262
        h.t(x, 500, nom, NEG, 11.6, TINTA)
        _pal(h, x + 82, 100, 80, 520, 'lumateperona', a, VINO)
        _pal(h, x + 82, 100, 80, 546, 'placebo', b, GRIS)
    h.parrafo(M0 + 552, 500, XF - M0 - 570, 'Diferencia en la MADRS: −5,9 puntos (IC 95 %: −8,61 a −3,29).', REG, 11.2, 15.4, TINTA, 5)
    h.t(M0 + 18, 584, 'Somnolencia en el conjunto de la muestra: 12,5 % frente a 1,6 %. Ningún caso de manía o hipomanía.', REG, 10.8, TINTA)
    h.t(M0 + 18, 602, 'El ensayo incluyó además 200 pacientes con trastorno bipolar, con una diferencia de −5,7 puntos.', REG, 10.8, TINTA)
    h.columna(XT, T0, M1, T1, [
        ('Cuánta evidencia hay', 'Una revisión sistemática de 2025 reunió siete ensayos, todos de 6 a 8 semanas, y la mayoría en bipolares. Solo '
         'la lumateperona se ha probado a la vez en depresión unipolar y bipolar (%s).' % xi),
        ('Qué dicen las guías', 'CANMAT sitúa la lurasidona en segunda línea para la depresión mayor con rasgos mixtos (%s).' % la),
        ('La advertencia de Roma', 'Koukopoulos sostuvo que el antidepresivo agrava estos cuadros, y prefería neurolépticos, anticonvulsivos o terapia '
         'electroconvulsiva (K7). En su serie de 2014, con más de la mitad de bipolares, el 51 % de los casos se asoció a un antidepresivo (S4).'.replace('K7', k7).replace('S4', s4)),
        ('Cómo pesarla', 'Son series sin asignación al azar y sin comparador. La asociación es plausible, y la causalidad no está probada: el estado '
         'mixto pudo ser también el motivo de tratar.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'Dos antipsicóticos alivian la depresión mayor con rasgos mixtos a las seis semanas, sin provocar manía.'),
        ('Qué no demuestra', 'Límite', 'Que mantengan la mejoría o que superen a un antidepresivo. Faltan ensayos largos, comparaciones directas y estudios '
         'con los criterios de Koukopoulos.'),
        ('Para la consulta', 'Orientación', 'Si un antidepresivo trae insomnio, ira o tensión insoportable, se reconsidera el diagnóstico antes de subir la '
         'dosis. El riesgo de suicidio se valora ese mismo día.')])
    c.showPage()


def sintesis7(c, n):
    r = _r(n)
    sintesis(c, n, CAP + '  ·  SÍNTESIS', 'Ansiosa, atípica y mixta: tres apellidos que cambian el plan',
             'Ninguno de los tres ha demostrado ser una enfermedad aparte. Los tres dicen algo útil sobre el pronóstico, el cuerpo o el riesgo.',
             'La ansiedad avisa de una remisión lenta; la atipicidad, de un riesgo metabólico; la mixticidad, de un posible daño con el antidepresivo. Se '
             'preguntan siempre, porque el recuento de criterios del episodio no los revela.', [
        ('Establecido', [
            ('El malestar ansioso acompaña a entre la mitad y las tres cuartas partes de las depresiones mayores.', 'Empírica · E4 · %s · %s' % (
                r('Fava 2008', 'Hasin 2018'), p('ansiosa'))),
            ('La depresión ansiosa remite menos y más tarde, y soporta más efectos adversos.', 'Empírica · E4 · %s · %s' % (
                r('Fava 2008', 'Gaspersz 2017b'), p('ansiosa'))),
            ('En la depresión atípica, los inhibidores de la monoaminooxidasa superan a los tricíclicos.', 'Respaldada por ensayo · E2 · %s · %s' % (
                r('Henkel 2006'), p('atipica'))),
            ('El aumento de apetito y peso se asocia a la predisposición genética a la obesidad.', 'Empírica · E4 · %s · %s' % (
                r('Milaneschi 2017', 'Shin 2026'), p('inmunometabolica'))),
            ('Lurasidona y lumateperona superan al placebo en la depresión mayor con rasgos mixtos.', 'Respaldada por ensayo · E3 · %s · %s' % (
                r('Suppes 2016', 'Durgam 2025'), p('mixtaensayos'))),
            ('El perfil atípico grave es estable: el 79 % de quienes lo tenían seguía en él dos años después.', 'Empírica · E4 · %s · %s' % (
                r('Lamers 2012'), p('inmunometabolica')))]),
        ('En discusión', [
            ('Qué es una depresión mixta. El DSM-5 la halló en 44 de 300 pacientes y los criterios de Koukopoulos en 165.', 'E4 · %s · %s' % (
                r('Mineo 2022'), p('mixtacriterio'))),
            ('Si la agitación pertenece a lo mixto, a lo ansioso o a la gravedad de la depresión.', 'E4 y E6 · %s · %s' % (
                r('Maj 2006', 'Koukopoulos 2014'), p('mixtacriterio'))),
            ('Si la depresión atípica es un síndrome válido o una suma de rasgos. No predijo si convenía terapia cognitiva o fármaco.',
             'E2 y E6 · %s frente a %s · %s' % (r('Cuijpers 2017'), r('Stewart 2009'), p('atipica'))),
            ('Si el serotoninérgico es preferible al bupropión con ansiedad alta. La ventaja existe y es pequeña.', 'E2 · %s · %s' % (
                r('Papakostas 2008'), p('ansiosa'))),
            ('Si una depresión unipolar con síntomas maníacos es unipolar. Los agitados con dos de ellos tienen más familiares bipolares.',
             'E4 · %s · %s' % (r('Maj 2006'), p('mixtacriterio')))]),
        ('Abierto', [
            ('Si el antidepresivo provoca o agrava la depresión mixta. Solo hay series clínicas.', 'E4 · %s · %s' % (
                r('Koukopoulos 2007', 'Sani 2014'), p('mixtaensayos'))),
            ('Si tratar la inflamación o el metabolismo mejora la depresión inmunometabólica.', 'Hipótesis · E6 · %s · %s' % (
                r('Penninx 2025'), p('inmunometabolica'))),
            ('Cuánto tiempo mantener el antipsicótico en la depresión mixta. Los ensayos duran entre 6 y 8 semanas.', 'E2 · %s · %s' % (
                r('Xiao 2025'), p('mixtaensayos'))),
            ('Si la fenelzina superaría a los antidepresivos actuales en la depresión atípica. La comparación directa es insuficiente.',
             'E2 · %s · %s' % (r('Henkel 2006'), p('atipica'))),
            ('Qué fármaco conviene a la depresión ansiosa. Las guías reconocen su peor respuesta y no señalan ninguno.', 'E1 · %s · %s' % (
                r('Lam 2024'), p('ansiosa')))])],
             'Resumen de las %s' % p('ansiosa', 'atipica', 'inmunometabolica', 'mixtacriterio', 'mixtaensayos'))
