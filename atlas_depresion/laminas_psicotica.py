"""Capítulo 5, depresión psicótica: frecuencia, riesgos y curso, tratamiento agudo, recaída y mifepristona.

A texto completo: Kruizinga 2021, Flint 2019, Voineskos 2020, Farahani 2012, Block 2017 y Chan 2025. El resto se cita por su resumen; Leadholm 2014, Gournellis 2018, Glassman 1975 y Rothschild 2008, también."""
import math

from consulta import consulta
from lienzo import (Hoja, cita, mezcla, partir, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 5  ·  DEPRESIÓN PSICÓTICA'
coma = lambda v, d=1: (('%%.%df' % d) % v).replace('.', ',')


def _log(x0, an, a, b):
    la, lb = math.log(a), math.log(b)
    return lambda v: x0 + an * (math.log(v) - la) / (lb - la)


def frecuencia(c, n):
    o, j, m, w, ro = (cita(x, n) for x in ('Ohayon 2002', 'Jääskeläinen 2018', 'Maj 2007', 'OMS 2026', 'Rothschild 2008'))
    h = Hoja(c, n, CAP, 'Una de cada cinco o seis depresiones mayores',
             'En la población, los síntomas psicóticos acompañan al 18,5 % de los episodios. No siempre se trata de cuadros graves, ni las ideas se '
             'separan con nitidez en congruentes e incongruentes.',
             'E · %s (18.980 personas de cinco países, 2002; E4), %s (revisión de 99 artículos, 2018; E2), %s (452 pacientes seguidos diez años, '
             '2007; E4), %s (65 pacientes, 2008; E4), %s (revisión narrativa, 2025; E6)  |  F · %s (CIE-11)' % (o, j, m, ro, cita('Toh 2025', n), w))
    h.panel(M0, T0, XF, T1, 'De cada mil adultos de la población, según la encuesta de 2002')
    x0, y0, d, dy = M0 + 23, 200, 6.85, 9.4
    for i in range(1000):
        x, y = x0 + (i % 100) * d, y0 + (i // 100) * dy
        if i < 4:
            h.punto(x, y, 3.2, VINO)
        elif i < 24:
            h.punto(x, y, 3.2, mezcla(OCRE, .85))
        else:
            h.punto(x, y, 1.9, mezcla(HUMO, .75))
    h.punto(M0 + 24, 179, 5, VINO)
    h.t(M0 + 34, 183, '4 con depresión psicótica', NEG, 11.4, VINO)
    h.punto(M0 + 196, 179, 5, OCRE)
    h.t(M0 + 206, 183, '20 con depresión mayor sin psicosis', NEG, 11.4, OCRE)
    t = 320
    h.linea(M0 + 18, t - 14, XF - 18, t - 14)
    h.t(M0 + 18, t + 5, 'En la consulta especializada: 452 episodios depresivos mayores', NEG, 13, CIRUELA)
    seg = [(20, 'Delirio', '20 %, aprox.', VINO), (5.3, '', '', OCRE), (74.7, 'Sin ideas delirantes', '75 %, aprox.', mezcla(HUMO, .55))]
    x, an = M0 + 18, XF - M0 - 36
    for v, a, b, col in seg:
        x1 = x + an * v / 100
        h.caja(x, t + 18, x1, t + 50, col)
        if a:
            cl = BLANCO if col == VINO else TINTA
            h.t((x + x1) / 2, t + 32, a, NEG, 11, cl, 'c')
            h.t((x + x1) / 2, t + 45, b, MED, 10, cl, 'c')
        x = x1
    xm = M0 + 18 + an * .2265
    h.linea(xm, t + 50, xm, t + 60, OCRE, 1.4)
    h.t(xm + 6, t + 65, '5,3 %: convicción o proporción delirante, pero no las dos', MED, 11, OCRE)
    h.parrafo(M0 + 18, t + 86, XF - M0 - 36, 'De los pacientes con delirio, cerca de la cuarta parte tenía un episodio que no era grave y casi el '
              '10 % reunía ideas congruentes e incongruentes con el ánimo.', REG, 11.6, 16, TINTA, 2)
    to = cita('Toh 2025', n)
    t = 446
    h.linea(M0 + 18, t - 14, XF - 18, t - 14)
    h.t(M0 + 18, t + 5, 'Alucinaciones en la depresión mayor, por modalidad (%s)' % to, NEG, 13, CIRUELA)
    gx = lambda v: M0 + 178 + (XF - M0 - 290) * v / 50
    for v in range(0, 51, 10):
        h.linea(gx(v), t + 14, gx(v), t + 84, LINEA, .7)
        h.t(gx(v), t + 94, '%d %%' % v, REG, 8.6, GRIS, 'c')
    for k, (s, v, et) in enumerate((('Táctiles o somáticas', (39,), '39 %'), ('Visuales', (23,), '23 %'),
                                    ('Olfativas o gustativas', (12,), '12 %'), ('Auditivas', (5, 40), 'del 5 al 40 %'))):
        y = t + 22 + 18 * k
        h.t(M0 + 168, y + 4, s, MED, 11, TINTA, 'd')
        if len(v) == 2:
            h.linea(gx(v[0]), y, gx(v[1]), y, VINO, 2.4)
        for u in v:
            h.punto(gx(u), y, 4.4, VINO)
        h.t(gx(v[-1]) + 10, y + 4, et, NEG, 11, VINO)
    t = 578
    h.linea(M0 + 18, t - 16, XF - 18, t - 16)
    h.t(M0 + 18, t + 3, 'En urgencias y en planta: 130 diagnósticos de 65 pacientes con depresión psicótica (%s)' % ro, NEG, 13, CIRUELA)
    xm = M0 + 18 + an * .73
    h.caja(M0 + 18, t + 13, xm, t + 43, mezcla(VINO, .8))
    h.caja(xm, t + 13, XF - 18, t + 43, mezcla(HUMO, .55))
    h.t((M0 + 18 + xm) / 2, t + 32, 'La psicosis constaba en el diagnóstico: 73 %', NEG, 11.4, BLANCO, 'c')
    h.t((xm + XF - 18) / 2, t + 32, 'Pasó inadvertida: 27 %', NEG, 11.4, TINTA, 'c')
    h.columna(XT, T0, M1, T1, [
        ('Cuánto se ve en la población', 'Una encuesta telefónica en Reino Unido, Alemania, Italia, Portugal y España estimó un 0,4 %% con rasgos '
         'psicóticos y un 2,0 %% sin ellos (%s). La revisión sitúa la prevalencia a lo largo de la vida entre el 0,35 y el 1 %%, mayor en la vejez '
         '(%s).' % (o, j)),
        ('Dónde buscarla', 'Más del 10 %% de quienes tenían a la vez culpa o inutilidad e ideas suicidas deliraba. Entre quienes '
         'referían culpa o inutilidad, el 9,7 %% sufría alucinaciones (%s).' % o),
        ('Por qué se escapa', 'Se diagnosticó como depresión sin psicosis o como cuadro no especificado, más en urgencias que en planta, y sobre todo cuando la historia no '
         'recogía ánimo deprimido, alucinaciones o delirios (%s).' % ro),
        ('Psicosis no es gravedad', 'El DSM-IV solo admitía psicosis en el episodio grave. Los datos de Maj no apoyan ese vínculo (%s). La '
         'CIE-11 la admite en el moderado y en el grave, no en el leve (%s).' % (m, w)),
        ('Congruente o incongruente', 'Ninguna variable separó a los pacientes con ideas incongruentes de los demás. Tampoco se halló que '
         'anunciaran peor pronóstico (%s).' % m)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'La forma psicótica es frecuente dentro de la depresión y no equivale a su extremo de gravedad. El '
         'límite entre preocupación sostenida y delirio es borroso.'),
        ('Qué no demuestra', 'Límite', 'La frecuencia exacta. La encuesta fue telefónica; las cifras de consulta, de un solo grupo; y las de '
         'alucinaciones, de estudios muy distintos en tamaño y método (%s).' % to),
        consulta(h)])
    sr = cita('Stanghellini 2015', n)
    h.franja('¿Una sola «psicosis»?', 'Stanghellini y Raballo sostienen que el delirio depresivo y el esquizofrénico nacen de experiencias distintas, y que un mismo nombre '
             'oculta esa diferencia ({0}). El contraste, punto por punto, en la {1}.'.format(sr, p('vivida')), 'Conceptual · E6', '{0} (revisión conceptual, 2015; E6)'.format(sr))
    c.showPage()


def riesgos(c, n):
    gi, gs, le, ch, mu, os, ni, ma = (cita(x, n) for x in ('Gournellis 2018a', 'Gournellis 2018b', 'Leadholm 2014', 'Chan 2025',
                                                           'Musliner 2018', 'Østergaard 2014', 'Nietola 2018', 'Maj 2007'))
    h = Hoja(c, n, CAP, 'Más intentos de suicidio, más mortalidad, más bipolaridad',
             'Frente a la depresión sin psicosis, los intentos se duplican. La diferencia en muertes por suicidio es menor y depende de con quién se '
             'compare.',
             'E · %s (20 estudios, 2018; E2), %s (9 estudios, 2018; E2), %s (268 estudios, 2025; E2), %s (34.671 pacientes, 2014; E4), %s (91.587 '
             'pacientes, 2018; E4), %s (8.588, 2014; E4), %s (2018; E4)  |  Relación con la p. 258 del Atlas clínico-geométrico' %
             (gi, gs, ch, le, mu, os, ni))
    h.panel(M0, T0, XF, T1, 'Depresión psicótica frente a no psicótica: riesgo relativo')
    F = [('Intentos de suicidio', None), ('a lo largo de la vida', 2.11, 1.81, 2.47, 'OR', gi, VINO),
         ('en el episodio agudo', 1.93, 1.33, 2.80, 'OR', gi, VINO),
         ('Muerte por suicidio', None), ('metaanálisis, efectos aleatorios', 1.46, 1.01, 2.12, 'OR', gs, VINO),
         ('metaanálisis, efectos fijos', 1.21, 1.04, 1.40, 'OR', gs, VINO),
         ('sin el registro danés', 1.69, 1.16, 2.45, 'OR', gs, VINO),
         ('registro danés, solo episodios graves', .97, .83, 1.15, 'ORa', le, GRIS),
         ('Muerte por cualquier causa', None), ('metaanálisis', 1.61, 1.45, 1.78, 'RR', ch, OCRE),
         ('Paso a trastorno bipolar', None), ('registro danés', 1.73, 1.48, 2.02, 'HRa', mu, AZUL)]
    X = _log(300, 270, .7, 3)
    y, ys = 196, 176
    fin = 578
    h.linea(X(1), ys, X(1), fin, GRIS, 1.2, (4, 3))
    for f in F:
        if f[1] is None:
            y += 6
            h.t(M0 + 18, y + 4, f[0], NEG, 12.4, CIRUELA)
            y += 29
            continue
        nom, v, a, b, med, k, col = f
        h.t(M0 + 34, y + 4, nom, REG, 11.6, TINTA)
        h.linea(X(a), y, X(b), y, col, 2.4)
        h.caja(X(v) - 7, y - 7, X(v) + 7, y + 7, col)
        h.t(586, y + 4, '%s %s (%s–%s)' % (med, coma(v, 2), coma(a, 2), coma(b, 2)), MED, 11.4, TINTA)
        h.t(XF - 14, y + 4, k, REG, 10, GRIS, 'd')
        y += 31
    h.linea(X(.7), fin, X(3), fin, HUMO)
    for q in (.7, 1, 1.5, 2, 3):
        h.linea(X(q), fin, X(q), fin + 4, HUMO)
        h.t(X(q), fin + 16, coma(q, 0 if q in (1, 2, 3) else 1), REG, 9.8, GRIS, 'c')
    h.t(M0 + 18, T1 - 13, 'Escala logarítmica; intervalos de confianza del 95 %. OR, razón de posibilidades; RR, riesgo relativo; HR, razón de '
        'riesgos; «a», ajustada.', REG, 10, GRIS)
    if y > fin + 6:
        h.aviso('riesgos: las filas bajan hasta %.0f' % y)
    h.columna(XT, T0, M1, T1, [
        ('La paradoja del suicidio', 'En Dinamarca, 755 de 34.671 personas con depresión grave murieron por suicidio, y la psicosis no añadió '
         'riesgo. Sí lo hizo haberse autolesionado antes, unas cinco veces (%s).' % le),
        ('Un estudio pesa por ocho', 'Ese registro aporta el 86,6 %% del peso del metaanálisis de efectos fijos. Al retirarlo, la '
         'asociación sube a 1,69 (%s). Con efectos aleatorios, el intervalo roza la unidad.' % gs),
        ('El paso a la bipolaridad', 'Un 7,1 %% de 8.588 pacientes recibió después un diagnóstico bipolar. Lo anunciaron el inicio temprano y la '
         'recurrencia (%s). El antecedente bipolar en un progenitor pesa más que la psicosis (%s).' % (os, mu)),
        ('Un curso intermedio', 'En una cohorte de nacimiento finlandesa, la evolución se pareció a la del bipolar psicótico: peor que la '
         'depresión sin psicosis y mejor que la esquizofrenia (%s). Maj no halló peor desenlace a diez años (%s).' % (ni, ma))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La psicosis se asocia a más intentos, más mortalidad general y más cambio de diagnóstico hacia el trastorno '
         'bipolar.'),
        ('Qué se discute', 'E2 frente a E4', 'Si la psicosis eleva por sí misma el suicidio consumado. Entre episodios igual de graves, el mayor '
         'registro no encontró diferencia.'),
        consulta(h)])
    c.showPage()


def agudo(c, n):
    k, o, f, me, w, pe, la, gl = (cita(x, n) for x in ('Kruizinga 2021', 'Oliva 2024', 'Farahani 2012', 'Meyers 2009', 'Wijkstra 2010',
                                                   'Petrides 2001', 'Lam 2024', 'Glassman 1975'))
    h = Hoja(c, n, CAP, 'Dos fármacos mejor que uno',
             'El antidepresivo con antipsicótico supera a cada uno por separado. Ninguna monoterapia ha demostrado con seguridad superar al placebo '
             'en los metaanálisis directos.',
             'E · %s (Cochrane, 12 ensayos, 2021; E2), %s (metaanálisis en red, 16 ensayos, 2024; E2), %s (2012; E2), %s (STOP-PD, 2009; E3), %s (2010; '
             'E3), %s (1975; E5), %s (2001; E5)  |  %s (CANMAT; E1)' % (k, o, f, me, w, gl, pe, la))
    h.panel(M0, T0, XF, T1, 'Respuesta en la fase aguda: riesgo relativo (Cochrane, 929 pacientes en total)')
    F = [('Combinación frente a antipsicótico', 1.83, 1.40, 2.38, 4, 447, VINO), ('Combinación frente a antidepresivo', 1.42, 1.11, 1.80, 5, 245, VINO),
         ('Combinación frente a placebo', 1.86, 1.23, 2.82, 2, 148, VINO),
         ('Antidepresivo frente a antipsicótico', 2.09, .64, 6.82, 1, 36, GRIS), ('Antidepresivo frente a placebo', 8.40, .50, 142.27, 1, 27, GRIS),
         ('Antipsicótico frente a placebo', 1.13, .74, 1.73, 2, 201, GRIS)]
    X = _log(300, 256, .5, 10)
    t0, fh, fin = 210, 31, 210 + 31 * 6 - 8
    h.t(X(1) + 6, 184, 'favorece al primero', MED, 10.4, GRIS)
    h.t(XF - 66, 184, 'ensayos', REG, 9.8, GRIS, 'd')
    h.t(XF - 14, 184, 'personas', REG, 9.8, GRIS, 'd')
    h.linea(X(1), 176, X(1), fin, GRIS, 1.2, (4, 3))
    for i, (nom, v, a, b, ne, np, col) in enumerate(F):
        y = t0 + fh * i
        h.t(X(.5) - 14, y + 4, nom, MED, 11.4, TINTA, 'd')
        h.linea(X(a), y, X(min(b, 10)), y, col, 2.4)
        if b > 10:
            h.linea(X(10) - 7, y - 5, X(10), y, col, 2)
            h.linea(X(10) - 7, y + 5, X(10), y, col, 2)
        r_ = 4 + 5 * math.sqrt(np / 447)
        h.caja(X(v) - r_, y - r_, X(v) + r_, y + r_, col)
        h.t(566, y + 4, '%s (%s–%s)' % (coma(v, 2), coma(a, 2), coma(b, 2)), MED, 11, TINTA)
        h.t(XF - 72, y + 4, '%d' % ne, REG, 11, GRIS, 'd')
        h.t(XF - 20, y + 4, '%d' % np, REG, 11, GRIS, 'd')
    h.linea(X(.5), fin, X(10), fin, HUMO)
    for q, s in ((.5, '0,5'), (1, '1'), (2, '2'), (5, '5'), (10, '10')):
        h.linea(X(q), fin, X(q), fin + 4, HUMO)
        h.t(X(q), fin + 16, s, REG, 9.8, GRIS, 'c')
    t = fin + 48
    h.linea(M0 + 18, t - 18, XF - 18, t - 18)
    h.t(M0 + 18, t + 2, 'STOP-PD (2009): remisión a las doce semanas, cada punto es un paciente', NEG, 13, CIRUELA)
    for j, (nom, si, tot, tx, col) in enumerate([('Olanzapina y sertralina', 54, 129, '41,9 %', VINO), ('Olanzapina y placebo', 31, 130, '23,9 %', OCRE)]):
        x = M0 + 24 + j * 356
        h.t(x - 5, t + 26, nom, MED, 11.6, TINTA)
        h.t(x + 330, t + 26, tx, NEG, 15, col, 'd')
        for i in range(tot):
            xx, yy = x + (i % 26) * 12.8, t + 42 + (i // 26) * 12.8
            if i < si:
                h.punto(xx, yy, 5, col)
            else:
                h.punto(xx, yy, 4.6, BLANCO, HUMO, 1.1)
    h.parrafo(M0 + 18, t + 124, XF - M0 - 36, 'La ventaja se vio desde la octava semana. El 45,2 %% abandonó el estudio antes de terminar, y ganaron peso el '
              '65,0 %% de los jóvenes y el 45,1 %% de los mayores (%s).' % me, REG, 11.4, 15.6, TINTA, 2)
    if t + 142 > T1 - 4:
        h.aviso('agudo: el texto baja hasta %.0f' % (t + 142))
    h.columna(XT, T0, M1, T1, [
        ('Qué dice Cochrane', 'La combinación fue más eficaz que cualquiera de los dos fármacos, con certeza baja o muy baja. No hubo diferencias en '
         'los abandonos (%s).' % k),
        ('Qué combinación', 'En la red de 2024, fluoxetina con olanzapina superó al placebo (1,91; 1,27–2,85). La imipramina sola y venlafaxina '
         'con quetiapina también lo hicieron, con menos pacientes (%s).' % o),
        ('El caso del tricíclico', 'En 1975 respondieron a la imipramina 3 de 13 pacientes con delirios y 14 de 21 sin ellos (%s). En 2010, con 122 pacientes, venlafaxina con quetiapina superó a la venlafaxina, pero no a la imipramina con niveles de '
         '200 a 300 µg/l (%s). Añadir un antipsicótico clásico a un antidepresivo no llegó a probar ventaja (%s).' % (gl, w, f)),
        ('Terapia electroconvulsiva', 'Entre quienes completaron el curso, remitió el 95 %% de los psicóticos y el 83 %% de los demás (%s). '
         'CANMAT la sitúa en primera línea si el cuadro es grave, y recomienda la combinación con un antipsicótico atípico (%s).' % (pe, la))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2 y E3', 'Combinar un antidepresivo con un antipsicótico mejora la respuesta. El antipsicótico solo no se '
         'distinguió del placebo.'),
        ('Qué no demuestra', 'Límite', 'Que el tricíclico solo sea inferior a la combinación. Los ensayos son pocos, y los más graves o suicidas '
         'suelen quedar fuera.'),
        consulta(h)])
    c.showPage()


def recaida(c, n):
    f, a, f2, f3, v = (cita(x, n) for x in ('Flint 2019', 'Al-Wandi 2022', 'Flint 2022', 'Flint 2023', 'Voineskos 2020'))
    h = Hoja(c, n, CAP, 'Retirar el antipsicótico: quién recae',
             'Tras dos meses de remisión, más de la mitad recayó al dejar la olanzapina, frente a uno de cada cinco al mantenerla. El precio se '
             'mide en peso y, quizá, en corteza.',
             'E · %s (STOP-PD II, 126 pacientes, 36 semanas, 2019; E3), %s (tres ensayos, 195 pacientes, 2022; E2), %s y %s (análisis posteriores, '
             '2022 y 2023; E4), %s (resonancia, 2020; E3)' % (f, a, f2, f3, v))
    h.panel(M0, T0, XF, T1, 'STOP-PD II: qué ocurrió en 36 semanas con cada paciente')
    for j, (tit, sub, tot, rec, tx, col) in enumerate([
            ('Sigue con olanzapina', 'y sertralina', 64, 13, '20,3 %', SALVIA),
            ('Pasa a placebo', 'y sertralina', 62, 34, '54,8 %', VINO)]):
        x = M0 + 18 + j * 366
        h.t(x, 190, tit, NEG, 14, col)
        h.t(x, 206, sub + '  ·  %d pacientes' % tot, REG, 11, GRIS)
        h.t(x + 334, 200, tx, NEG, 25, col, 'd')
        for i in range(tot):
            xx, yy = x + 8 + (i % 13) * 26.4, 242 + (i // 13) * 38
            r = i < rec
            cc = VINO if r else mezcla(HUMO, .75)
            h.punto(xx, yy - 7, 5.4, cc)
            h.caja(xx - 7.5, yy, xx + 7.5, yy + 17, cc, r=5)
        h.t(x, 446, '%d recaen' % rec, NEG, 11.6, VINO)
        h.t(x + 78, 446, '%d no recaen durante el estudio' % (tot - rec), REG, 11.6, GRIS)
    h.linea(M0 + 18, 462, XF - 18, 462)
    h.t(M0 + 18, 486, 'Razón de riesgos de recaída', NEG, 12.4, CIRUELA)
    X = _log(M0 + 230, 300, .1, 2)
    y = 510
    h.linea(X(1), 494, X(1), 528, GRIS, 1.2, (4, 3))
    h.linea(X(.13), y, X(.48), y, SALVIA, 3)
    h.caja(X(.25) - 8, y - 8, X(.25) + 8, y + 8, SALVIA)
    h.t(M0 + 18, y + 4, 'Mantener frente a retirar', MED, 11.6, TINTA)
    h.t(X(2) + 14, y + 4, '0,25 (0,13–0,48)', NEG, 12, SALVIA)
    h.linea(X(.1), 528, X(2), 528, HUMO)
    for q, s in ((.1, '0,1'), (.25, '0,25'), (.5, '0,5'), (1, '1'), (2, '2')):
        h.linea(X(q), 528, X(q), 532, HUMO)
        h.t(X(q), 544, s, REG, 9.8, GRIS, 'c')
    h.parrafo(M0 + 18, 572, XF - M0 - 36, 'Dosis medianas al empezar: 150 mg de sertralina y 15 mg de olanzapina. Con olanzapina, el peso aumentó 0,13 '
              'libras más al día, unos 60 gramos. La glucosa, la hemoglobina glucosilada y el colesterol LDL no difirieron (%s). La figura '
              'muestra el resultado final, no el momento de cada recaída.' % f, REG, 11.4, 15.6, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Quiénes entraron', 'Respondieron a sertralina con olanzapina, llevaban ocho semanas en remisión o casi, y entonces se sorteó mantener o '
         'retirar el antipsicótico (%s). El resultado no vale para quien no responde.' % f),
        ('Un metaanálisis menos seguro', 'Al reunir los tres ensayos disponibles, con 195 pacientes y 56 recaídas, la ventaja de mantener la combinación '
         'dejó de ser significativa (%s). El mayor de ellos sí la demuestra.' % a),
        ('Qué anuncia la recaída', 'El número de episodios previos, los síntomas residuales y la alteración psicomotora (%s). Una '
         'puntuación CORE más alta predijo también menos remisión con estos fármacos (%s).' % (f3, f2)),
        ('El coste en la corteza', 'En los que siguieron bien, la olanzapina adelgazó la corteza de ambos hemisferios frente al placebo. En un '
         'análisis posterior, también la adelgazó recaer sin ella (%s). Los autores defienden el fármaco durante la enfermedad activa.' % v)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'Retirar la olanzapina a los dos meses de la remisión aumenta mucho la recaída en los ocho o nueve meses '
         'siguientes.'),
        ('Qué no demuestra', 'Límite', 'Cuánto tiempo hay que mantenerla. El ensayo terminó a las 36 semanas, y no probó una retirada más tardía ni '
         'otro antipsicótico.'),
        consulta(h)])
    c.showPage()


def mifepristona(c, n):
    fl, bl, b7, b8, k, ne = (cita(x, n) for x in ('Flores 2006', 'Blasey 2011', 'Block 2017', 'Block 2018', 'Kruizinga 2021', 'Nelson 1997'))
    h = Hoja(c, n, CAP, 'Bloquear el cortisol: una hipótesis que no superó su ensayo',
             'La hipercortisolemia de la depresión psicótica llevó a probar un antagonista de su receptor. El primer ensayo pequeño ilusionó; los '
             'grandes no alcanzaron su objetivo.',
             'E · %s (30 pacientes, 2006; E3), %s (433 pacientes, 2011; E3), %s (292 pacientes, 2017; E3) y %s (cinco ensayos reunidos, 2018; E4)  |  '
             '%s (Cochrane, 2021; E2)' % (fl, bl, b7, b8, k))
    h.panel(M0, T0, XF, T1, 'Tres ensayos y un análisis conjunto')
    x0, an = 300, 370
    X = lambda v: x0 + an * v / 80
    F = [('2006', '30 pacientes, 600 mg, 8 días', 'mejoría de la psicosis ≥ 50 %, día 8', 7 / 15 * 100, 2 / 15 * 100, 'Ilusiona', SALVIA),
         ('2011', '433 pacientes, tres dosis, 7 días', 'mejoría ≥ 50 % los días 7 y 56', None, None, 'Falla', VINO),
         ('2017', '292 pacientes, 1.200 mg, 7 días', 'mejoría ≥ 50 % los días 7 y 56', 35.5, 31.0, 'Se detiene', VINO)]
    h.punto(M0 + 24, 180, 5.4, CIRUELA)
    h.t(M0 + 34, 184, 'mifepristona', MED, 11, CIRUELA)
    h.punto(M0 + 124, 180, 5, BLANCO, GRIS, 1.5)
    h.t(M0 + 134, 184, 'placebo', MED, 11, GRIS)
    fin = 382
    for q in range(0, 81, 20):
        h.linea(X(q), 194, X(q), fin, mezcla(HUMO, .5), .7)
        h.t(X(q), fin + 14, '%d %%' % q, REG, 9.8, GRIS, 'c')
    h.linea(M0 + 30, 206, M0 + 30, fin - 14, HUMO, 2)
    for i, (an_, a, b, m, pl, res, col) in enumerate(F):
        y = 218 + i * 62
        h.punto(M0 + 30, y, 6, col)
        h.t(M0 + 46, y + 5, an_, NEG, 14, CIRUELA)
        h.t(M0 + 86, y - 1, a, MED, 11, TINTA)
        h.t(M0 + 86, y + 14, b, REG, 10, GRIS)
        if m is None:
            h.caja(X(4) - 6, y - 9, X(4) + 326, y + 12, BLANCO)
            h.t(X(4), y + 5, 'sin diferencia significativa; el resumen no publica los porcentajes', REG, 10.8, GRIS)
        else:
            h.linea(X(pl), y, X(m), y, mezcla(CIRUELA, .35), 4)
            h.punto(X(pl), y, 6.5, BLANCO, GRIS, 1.8)
            h.punto(X(m), y, 7, CIRUELA)
            h.t(X(m) + 12, y + 5, coma(m, 1) + ' %', NEG, 12, CIRUELA)
            h.t(X(pl) - 12, y + 5, coma(pl, 1) + ' %', MED, 11.4, GRIS, 'd')
        h.t(XF - 14, y + 5, res, NEG, 11, col, 'd')
    t = 420
    h.linea(M0 + 18, t - 10, XF - 18, t - 10)
    h.t(M0 + 18, t + 10, 'El argumento de los defensores: el nivel en sangre (ensayo de 2017, respuesta el día 56)', NEG, 12.4, CIRUELA)
    for i, (nom, v, col) in enumerate([('Nivel alto de mifepristona', 69, CIRUELA), ('Nivel bajo de mifepristona', 57, mezcla(CIRUELA, .6)),
                                       ('Placebo', 56, GRIS)]):
        y = t + 34 + i * 25
        h.t(x0 - 14, y + 4, nom, MED, 11.4, TINTA, 'd')
        h.linea(X(0), y, X(v), y, mezcla(col, .5), 3)
        h.punto(X(v), y, 7, col)
        h.t(X(v) + 13, y + 5, '%d %%' % v, NEG, 12, col)
    h.linea(X(0), t + 24, X(0), t + 94, HUMO)
    h.parrafo(M0 + 18, t + 122, XF - M0 - 36, 'Los pacientes se sortearon entre fármaco y placebo, no entre nivel alto y bajo. Quien alcanza un nivel alto '
              'puede diferir en el peso, el metabolismo o el cumplimiento. En cinco ensayos reunidos, el número necesario a tratar fue de 7 con nivel alto '
              'y de 48 con nivel bajo (%s). Es un análisis vinculado al fabricante y sirve para proponer un ensayo, no para sustituirlo.' % b8,
              REG, 11.6, 16.4, TINTA, 5)
    h.columna(XT, T0, M1, T1, [
        ('La razón biológica', 'El 64 %% de los psicóticos no suprime el cortisol, frente al 41 %% de los demás (%s). Si el exceso de '
         'cortisol sostiene el delirio, bloquear su receptor durante una semana debería aliviarlo.' % ne),
        ('El primer resultado', 'Mejoró la psicosis en 7 de 15 pacientes con fármaco y en 2 de 15 con placebo. Las escalas globales no difirieron. '
         'El cortisol y la corticotropina subieron, como se espera del bloqueo (%s).' % fl),
        ('Los ensayos de confirmación', 'El de 2011 no alcanzó su variable principal con ninguna de las tres dosis (%s). El de 2017 se detuvo tras un '
         'análisis intermedio, con 292 de los 450 pacientes previstos (%s).' % (bl, b7)),
        ('Lo que queda', 'La revisión Cochrane no encontró ningún ensayo de mifepristona que cumpliera sus criterios (%s). En 2017 no había '
         'ningún fármaco aprobado en Estados Unidos para la depresión psicótica (%s).' % (k, b7))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'Siete días de mifepristona no superan al placebo en la variable principal. El hallazgo biológico no '
         'se tradujo en un tratamiento.'),
        ('Qué no demuestra', 'Límite', 'Que el cortisol sea ajeno a la psicosis depresiva. Puede ser consecuencia del cuadro, o la dosis pudo ser '
         'insuficiente en muchos pacientes.'),
        consulta(h)])
    c.showPage()


def sintesis5(c, n):
    r = _r(n)
    sintesis(c, n, CAP + '  ·  SÍNTESIS', 'Depresión psicótica: la forma con más consecuencias prácticas',
             'Ninguna otra característica del episodio depresivo cambia tanto el tratamiento. Aun así, los ensayos son pocos y el delirio pasa con '
             'frecuencia por preocupación.',
             'CANMAT trata la forma psicótica con antidepresivo y antipsicótico o con terapia electroconvulsiva (%s). Retirar pronto la olanzapina eleva la recaída (%s). La gravedad no anuncia el delirio: en la cuarta parte de los casos el episodio no era grave (%s).' % (r('Lam 2024'), r('Flint 2019'), r('Maj 2007'),), [
        ('Establecido', [
            ('Tienen síntomas psicóticos el 18,5 % de los episodios depresivos mayores en la población y cerca del 20 % en la consulta especializada.',
             'Empírica · E4 · %s · %s' % (r('Ohayon 2002', 'Maj 2007'), p('frecuencia'))),
            ('Los intentos de suicidio son el doble de frecuentes que en la depresión no psicótica.',
             'Empírica · E2 · %s · %s' % (r('Gournellis 2018a'), p('riesgos'))),
            ('Antidepresivo y antipsicótico juntos superan a cada uno por separado en la fase aguda, con certeza baja.',
             'Respaldada por ensayo · E2 · %s · %s' % (r('Kruizinga 2021'), p('agudo'))),
            ('Retirar la olanzapina tras dos meses de remisión eleva la recaída del 20,3 al 54,8 % en 36 semanas.',
             'Respaldada por ensayo · E3 · %s · %s' % (r('Flint 2019'), p('recaida'))),
            ('La mifepristona no superó al placebo en los ensayos de confirmación.', 'Respaldada por ensayo · E3 · %s · %s' % (
                r('Blasey 2011', 'Block 2017'), p('mifepristona'))),
            ('La psicosis no constaba en el 27 % de los diagnósticos hechos en urgencias y planta.', 'Empírica · E4 · %s · %s' % (r('Rothschild 2008'), p('frecuencia'))),
            ('El delirio no exige gravedad: en la cuarta parte de los casos el episodio no era grave.', 'Empírica · E4 · %s · %s' % (
                r('Maj 2007'), p('frecuencia')))]),
        ('En discusión', [
            ('Si la psicosis eleva el suicidio consumado una vez igualada la gravedad. El mayor registro no halló diferencia.',
             'E2 frente a E4 · %s frente a %s · %s' % (r('Gournellis 2018b'), r('Leadholm 2014'), p('riesgos'))),
            ('Si basta un tricíclico. Con delirios respondieron 3 de 13 en 1975, pero en 122 pacientes la imipramina no se distinguió de venlafaxina con quetiapina.',
             'E3 y E5 · %s · %s' % (r('Wijkstra 2010', 'Glassman 1975'), p('agudo'))),
            ('Si mantener la combinación protege en general. Lo prueba el ensayo mayor y no el conjunto de tres.',
             'E3 frente a E2 · %s frente a %s · %s' % (r('Flint 2019'), r('Al-Wandi 2022'), p('recaida'))),
            ('Si es una enfermedad propia o una forma de tránsito hacia la bipolar. En la cohorte finlandesa su curso se pareció al del bipolar psicótico.',
             'E4 · %s · %s' % (r('Nietola 2018'), p('riesgos'))),
            ('Si las ideas incongruentes anuncian peor curso. El DSM-IV lo suponía, y el seguimiento de diez años no lo confirmó.',
             'E4 · %s · %s' % (r('Maj 2007'), p('frecuencia'))),
            ('Si el delirio depresivo y el esquizofrénico comparten naturaleza. La fenomenología los separa, sin datos cuantitativos.',
             'Conceptual · E6 · %s · %s' % (r('Stanghellini 2015'), p('vivida')))]),
        ('Abierto', [
            ('Cuánto tiempo mantener el antipsicótico. No hay ensayos con retiradas más tardías de dos meses.',
             'Laguna de estas fuentes · %s' % p('recaida')),
            ('Qué relación guarda el cortisol con el delirio, si no es la diana que se supuso.', 'Mecanicista · %s · %s' % (
                r('Nelson 1997'), p('cortisol', 'mifepristona'))),
            ('Si la olanzapina adelgaza la corteza de modo permanente, y con qué consecuencias.', 'Ensayo · E3 · %s · %s' % (
                r('Voineskos 2020'), p('recaida'))),
            ('Cómo tratar a quien no responde a la primera combinación. Las guías recurren a la terapia electroconvulsiva; faltan ensayos '
             'comparativos.', 'E1 y E6 · %s · %s' % (r('Lam 2024'), p('agudo'))),
            ('Si la inhibición resiste a estos fármacos y cede mejor con terapia electroconvulsiva. Una puntuación CORE alta predijo menos remisión con '
             'sertralina y olanzapina, y más respuesta a la terapia electroconvulsiva en otro estudio.', 'Comparación indirecta · E4 · %s · %s' % (
                 r('Flint 2022', 'van Diermen 2019'), p('respuesta', 'recaida')))])],
             'Resumen de las %s  |  Alucinaciones y conversión a bipolar, en las pp. 234 y 258 del Atlas clínico-geométrico' % p(
                 'frecuencia', 'riesgos', 'agudo', 'recaida', 'mifepristona', 'vivida'))
