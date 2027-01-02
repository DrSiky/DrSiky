"""Parte I, la categoría (capítulos 1 a 3): manuales, fiabilidad, umbral, duelo, dos depresiones y escalas.

Regier 2013, Fried 2017, Kessing 2004, Reed 2018, Carroll 1981 y Kiloh 1977 se citan por su resumen; el resto, por el
texto completo. Los valores calculados aquí se señalan en la propia lámina."""
import math

from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
coma = lambda v, d=2: (('%%.%df' % d) % v).replace('.', ',')


# ------------------------------------------------------------------ cap. 1
MANUALES = [
    ('Umbral', 'Cinco de nueve síntomas', 'Cinco de diez síntomas', 1),
    ('Síntoma obligado', 'Ánimo deprimido o pérdida de interés', 'Ánimo deprimido o pérdida de interés', 0),
    ('Duración', 'Dos semanas', 'Dos semanas', 0),
    ('Síntoma propio', 'Ninguno: la desesperanza solo ilustra el ánimo deprimido', 'Desesperanza sobre el futuro', 1),
    ('Combinaciones posibles', '227', '545', 1),
    ('Repercusión', 'Malestar o deterioro significativos', 'Deterioro, o función mantenida con esfuerzo añadido', 1),
    ('Duelo', 'No excluye desde 2013; una nota pide juicio clínico', 'Excluye el duelo normal, con criterios para reconocer '
     'el episodio superpuesto', 1),
    ('Síntomas maníacos', 'Especificador mixto: tres síntomas o más', 'Un episodio mixto impide el diagnóstico', 1),
    ('Psicosis', 'Se especifica aparte de la gravedad', 'Solo en episodios moderados o graves', 1),
    ('Melancolía', 'Especificador: un síntoma de dos y tres de seis', 'Calificador: «varios» de seis síntomas', 1),
    ('Cronicidad de dos años', 'Trastorno depresivo persistente, que reúne distimia y episodio crónico',
     'Trastorno distímico, y calificador «persistente» para el episodio', 1),
    ('Ansiedad y depresión subumbrales', 'Sin categoría propia', 'Trastorno mixto de depresión y ansiedad (6A73)', 1)]


def manuales(c, n):
    a, b, z = cita('APA 2022', n), cita('OMS 2026', n), cita('Zimmerman 2015', n)
    h = Hoja(c, n, 'CAP. 1  ·  UNA CATEGORÍA SIN TEORÍA', 'Dos manuales, casi la misma depresión',
             'El DSM-5-TR y la CIE-11 comparten umbral, duración y síntomas cardinales. Se separan en el duelo, en lo mixto y en la '
             'manera de nombrar lo crónico.',
             'F · %s (DSM-5-TR, 2022, págs. 183–184, 193–194 y 211–213) y %s (CIE-11, edición española de 2026, págs. 188–192 y 215–224)  |  E · %s (2015; E4)  |  '
             'Relación con la p. 10 del Atlas clínico-geométrico' % (a, b, z))
    h.panel(M0, T0, XF, T1, 'El episodio depresivo en los dos sistemas; en color, lo que difiere')
    xa, xb, w = 212, 494, 262
    h.t(xa, 190, 'DSM-5-TR', NEG, 12.5, VINO)
    h.t(xb, 190, 'CIE-11', NEG, 12.5, AZUL)
    t = 199
    from lienzo import partir
    for nom, d, i, dif in MANUALES:
        ld, li, ln = partir(d, REG, 11.3, w - 8), partir(i, REG, 11.3, w - 8), partir(nom, MED, 11.3, 136)
        k = max(len(ld), len(li), len(ln))
        alto = 14.5 * k + 14
        if dif:
            h.caja(xa - 8, t + 2, xb - 14, t + alto - 2, mezcla(VINO, 0.10), r=3)
            h.caja(xb - 8, t + 2, XF - 12, t + alto - 2, mezcla(AZUL, 0.12), r=3)
        h.parrafo(M0 + 18, t + 18, 138, nom, MED, 11.3, 14.5, TINTA)
        h.parrafo(xa, t + 18, w - 8, d, REG, 11.3, 14.5, TINTA)
        h.parrafo(xb, t + 18, w - 8, i, REG, 11.3, 14.5, TINTA)
        t += alto
        h.linea(M0 + 18, t, XF - 12, t)
    if t > T1 - 8:
        h.aviso('la tabla baja hasta %.0f' % t)
    h.columna(XT, T0, M1, T1, [
        ('Un síntoma más', 'La CIE-11 añade la desesperanza y ordena los diez síntomas en tres grupos: afectivo, cognitivo-conductual '
         'y neurovegetativo. Con la misma regla de cinco, el número de combinaciones posibles sube de las 227 del DSM (%s) a 545, '
         'cifra que se obtiene por cálculo combinatorio.' % z),
        ('El duelo, dos respuestas', 'La CIE-11 no diagnostica episodio si los síntomas son los de un duelo normal en los seis meses '
         'posteriores a la pérdida, o más si la cultura lo ampara. Sí lo hace ante síntomas constantes un mes después, culpa o '
         'minusvalía extremas ajenas a la pérdida, psicosis, ideación suicida o inhibición (%s, pág. 189).' % b),
        ('Lo adverso no excluye', 'Fuera del duelo, los dos manuales diagnostican aunque haya un desencadenante evidente. La CIE-11 lo '
         'dice de forma expresa a propósito del divorcio o la pérdida del empleo (%s, pág. 189).' % b),
        ('Ninguno pregunta por el origen', 'Ambos descartan la enfermedad médica y las sustancias. Superado ese filtro, no clasifican por la '
         'causa: la melancolía, la psicosis o la ansiedad se añaden después, como apellidos.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Formal', 'La definición es un acuerdo convergente, no un hallazgo. Las diferencias señalan los puntos en que '
         'los comités resolvieron de otra manera una misma duda.'),
        ('Qué no demuestra', 'Límite', 'Que los dos sistemas seleccionen a las mismas personas. La tabla compara reglas y no recuentos de '
         'pacientes.'),
        ('Para la consulta', 'Orientación', 'En un informe conviene nombrar el manual y su edición, sobre todo si hay un duelo reciente, '
         'síntomas maníacos simultáneos o más de dos años de evolución.')])
    an, li = cita('Andrews 1998', n), cita('Lopez Ibor 1994', n)
    h.franja('Antes, el DSM-IV y la CIE-10', 'Con una misma entrevista a 1.504 personas, los dos manuales coincidieron casi siempre en la depresión (kappa 0,89) y en la distimia (0,93), y poco entre el '
             'abuso de sustancias y el uso nocivo (0,44) (%s). López-Ibor ya había dado por equivalentes sus dos distimias (%s). La convergencia no es nueva.' % (an, li), 'Empírica · E4; experto · E6', '%s (1.504 personas, 1998; E4), %s (1994; E6)' % (an, li))
    c.showPage()


KAPPA = [('Estrés postraumático', .67, 'F'), ('Atracones', .56, 'N'), ('Bipolar tipo I', .56, 'B'), ('Límite', .54, 'F'),
         ('Esquizofrenia', .46, 'B'), ('Personalidad obsesivo-compulsiva', .31, 'N'), ('Depresión mayor', .28, 'F'),
         ('Personalidad antisocial', .21, 'N'), ('Ansiedad generalizada', .20, 'N'), ('Mixto ansioso-depresivo', -.004, 'N')]


def fiabilidad(c, n):
    r, f, nm, b = (cita(x, n) for x in ('Regier 2013', 'Fried 2015', 'Nemeroff 2013', 'Boberg 2026'))
    rd, su = cita('Reed 2018', n), cita('Surís 2016', n)
    h = Hoja(c, n, 'CAP. 1  ·  UNA CATEGORÍA SIN TEORÍA', 'El diagnóstico más usado y su kappa de 0,28',
             'Dos clínicos que entrevistaron por separado a la misma persona coincidieron poco al diagnosticar depresión mayor. El '
             'resultado depende mucho de cómo se pregunte.',
             'E · %s (ensayos de campo del DSM-5, 2013; E4), con las cifras por diagnóstico que recogen %s, %s y %s  |  %s (CIE-11, '
             '2018; E4) y %s (viñetas, 2026; E4)' % (r, f, nm, b, rd, b))
    h.panel(M0, T0, XF, T1, 'Kappa intraclase en los ensayos de campo del DSM-5 (adultos)')
    x0, an, t0, fh = 262, 480, 210, 22.5
    X = lambda k: x0 + an * k
    fin = t0 + fh * len(KAPPA) + 4
    for a, z, s, al in ((0, .2, 'inaceptable', .30), (.2, .4, 'cuestionable', .18), (.4, .6, 'buena', .10), (.6, .8, 'muy buena', .04),
                        (.8, 1, '', 0)):
        h.caja(X(a), t0 - 8, X(z), fin, mezcla(HUMO, al), r=0)
        h.t(X((a + z) / 2), t0 - 14, s, MED, 10, GRIS, 'c')
        h.t(X(a), fin + 13, coma(a, 1), REG, 9.8, GRIS, 'c')
    h.t(X(1), fin + 13, '1', REG, 9.8, GRIS, 'c')
    for i, (nom, k, _) in enumerate(KAPPA):
        y = t0 + fh * i + 8
        dep = nom == 'Depresión mayor'
        col = VINO if dep else AZUL
        h.t(x0 - 14, y + 4, nom, NEG if dep else REG, 11.4, VINO if dep else TINTA, 'd')
        h.linea(X(0), y, X(k), y, mezcla(col, .55), 2.4 if dep else 1.2)
        h.punto(X(k), y, 7.5 if dep else 5, col)
        h.t(X(k) + 12, y + 4, '−0,004' if k < 0 else coma(k), NEG if dep else MED, 11.4 if dep else 10.6, col)
    t = fin + 42
    h.linea(M0 + 18, t - 18, XF - 18, t - 18)
    h.t(M0 + 18, t, 'Tres maneras de medir el acuerdo no dan cifras comparables', NEG, 12, CIRUELA)
    cw = (XF - M0 - 36 - 24) / 3
    tar = [('DSM-5, 2013', 'Dos entrevistas por separado', '0,28', 'kappa de la depresión mayor',
            'Cuenta también lo que cambió el paciente entre las dos.', VINO),
           ('CIE-11, 2018', 'Dos clínicos con la misma información', '0,45–0,88', 'intervalo de kappas',
            'De la distimia a la ansiedad social: 1.806 pacientes, 339 clínicos y 13 países.', AZUL),
           ('Viñetas, 2026', 'Casos escritos ante 1.038 médicos', '88 %', 'aciertos en el caso depresivo',
            'El conjunto de los casos: 66 % de aciertos y alfa de Krippendorff de 0,48.', SALVIA)]
    for i, (a, d, k, kd, s, col) in enumerate(tar):
        x = M0 + 18 + i * (cw + 12)
        h.caja(x, t + 10, x + cw, T1 - 12, mezcla(col, .10), r=6)
        h.t(x + 12, t + 29, a, NEG, 11.5, col)
        h.t(x + 12, t + 44, d, REG, 10.4, GRIS, maxw=cw - 20)
        e = h.t(x + 12, t + 72, k, NEG, 21, col)
        h.t(x + 12, t + 87, kd, MED, 10.2, TINTA)
        h.parrafo(x + 12, t + 105, cw - 22, s, REG, 10.6, 13.6, TINTA, maxlin=3)
    h.columna(XT, T0, M1, T1, [
        ('Cómo se obtuvo', 'Once centros de Estados Unidos y Canadá asignaron al azar a cada paciente a dos clínicos, ciegos al '
         'diagnóstico previo, en ocasiones distintas y con la entrevista habitual. De 23 diagnósticos, 14 quedaron en los '
         'intervalos buena o muy buena (%s).' % r),
        ('Por qué salió tan baja', 'Los autores eligieron muestras reales y prescindieron de la entrevista estructurada, que en los '
         'estudios anteriores elevaba el acuerdo. La cifra se acerca más a la práctica que las de otras épocas (%s).' % su),
        ('Los vecinos tampoco se salvan', 'La ansiedad generalizada obtuvo 0,20 y la categoría mixta de ansiedad y depresión, '
         '−0,004: un acuerdo no mejor que el azar, y no entró en el manual (%s).' % nm),
        ('Reconocer no es delimitar', 'Ante una viñeta típica, el 88 %% acierta la depresión. Pero el 17 %% llamó depresión al caso de '
         'ansiedad. El prototipo se reconoce bien; el borde, mal (%s).' % b)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Con entrevista habitual, el acuerdo sobre la depresión mayor es pobre, menor que el obtenido en '
         'el bipolar tipo I o la esquizofrenia.'),
        ('Qué no demuestra', 'Límite', 'Que la depresión no exista ni que la CIE-11 sea mejor instrumento: los diseños difieren. La fiabilidad '
         'limita la validez, pero no la mide.'),
        ('Para la consulta', 'Orientación', 'Una segunda entrevista, un informante y una entrevista semiestructurada aportan más seguridad que '
         'repetir un cuestionario, en especial si el informe tiene efectos legales.')])
    sa = cita('Saunders 2021', n)
    h.franja('El tiempo corrige una parte', 'En 493 pacientes ambulatorios, el juicio del clínico y la entrevista MINI coincidieron sobre la depresión mayor en el 63 % de los casos en la primera visita. Entre quienes '
             'discrepaban, el 87 % coincidió en el seguimiento. Con el trastorno bipolar solo ocurrió en el 28 % ({}): el error inicial se corrige menos.'.format(sa), 'Empírica · E4', '%s (493 pacientes, 2021; E4)' % sa)
    c.showPage()


UMB = [('Complicada o no complicada', 'no complicada', 3.4, 'complicada', 14.6),
       ('Número de síntomas', 'cinco o seis', 9.6, 'siete o más', 20.7),
       ('Melancolía', 'no melancólica', 10.6, 'melancólica', 19.2)]


def umbral(c, n):
    w, k, z = cita('Wakefield 2013', n), cita('Kendler 2010', n), cita('Zimmerman 2015', n)
    h = Hoja(c, n, 'CAP. 1  ·  UNA CATEGORÍA SIN TEORÍA', 'Dónde poner el umbral: tres propuestas a prueba',
             'Si se quiere estrechar el diagnóstico, no da igual qué se excluya. Solo un grupo recayó casi tan poco como quienes nunca '
             'habían tenido depresión.',
             'E · %s (Epidemiologic Catchment Area, dos oleadas, 2013; E4)  |  Origen de los criterios: %s (2010; E6) y %s (2015; E4)'
             % (w, k, z))
    h.panel(M0, T0, XF, T1, 'Porcentaje con depresión mayor un año después, según el episodio previo')
    x0, an, t0, fh = 236, 480, 236, 88
    X = lambda v: x0 + an * v / 24
    base = t0 + fh * 3 - 8
    h.caja(X(0), t0 - 26, X(1.7), base, mezcla(SALVIA, .22))
    h.linea(X(1.7), t0 - 26, X(1.7), base, SALVIA, 1.6, (4, 3))
    h.t(X(1.7) + 6, t0 - 30, '1,7 %: personas sin depresión previa', MED, 10.8, SALVIA)
    for q in range(0, 25, 4):
        h.linea(X(q), base, X(q), base + 4, HUMO)
        h.t(X(q), base + 17, '%d %%' % q, REG, 9.8, GRIS, 'c')
    h.linea(X(0), base, X(24), base, HUMO)
    for i, (nom, a, va, b, vb) in enumerate(UMB):
        y = t0 + fh * i + 24
        h.t(M0 + 18, y + 4, nom, NEG, 11.6, CIRUELA, maxw=X(0) - M0 - 24)
        h.linea(X(va), y, X(vb), y, mezcla(HUMO, .6), 5)
        h.punto(X(va), y, 10, SALVIA if i == 0 else OCRE)
        h.punto(X(vb), y, 10, VINO)
        h.t(X(va), y - 16, coma(va, 1) + ' %', NEG, 13, SALVIA if i == 0 else OCRE, 'c')
        h.t(X(vb), y - 16, coma(vb, 1) + ' %', NEG, 13, VINO, 'c')
        h.t(X(va), y + 25, a, REG, 10.6, TINTA, 'c' if i else 'i')
        h.t(X(vb), y + 25, b, REG, 10.6, TINTA, 'c')
    t = base + 46
    h.linea(M0 + 18, t - 14, XF - 18, t - 14)
    h.t(M0 + 18, t + 5, 'Qué es un episodio «no complicado»', NEG, 12, CIRUELA)
    req = ['Dura dos meses o menos', 'Sin ideas suicidas', 'Sin psicosis', 'Sin inhibición psicomotora', 'Sin minusvalía']
    x = M0 + 18
    from lienzo import ancho
    for s in req:
        lw = ancho(s, MED, 10.8) + 20
        h.caja(x, t + 17, x + lw, t + 41, mezcla(SALVIA, .20), r=12)
        h.t(x + 10, t + 33, s, MED, 10.8, TINTA)
        x += lw + 8
    h.parrafo(M0 + 18, t + 62, XF - M0 - 36, 'Se exigen las cinco condiciones a la vez. La repetición de episodios no complicados no elevó '
              'la recurrencia de forma significativa: 3,7 % con varios episodios y 3,0 % con uno solo.', REG, 11.4, 15.6, TINTA, 2)
    h.columna(XT, T0, M1, T1, [
        ('De dónde viene el corte', 'El grupo de Washington University redactó sus criterios entre 1967 y 1972 a partir de trabajos '
         'previos. De ahí pasaron a los Research Diagnostic Criteria y al DSM-III (%s). Su valor fue hacer comparable la '
         'investigación, no separar por ensayo lo sano de lo enfermo.' % k),
        ('Cómo se probó', 'Se tomó el diagnóstico de la primera entrevista y se miró quién cumplía criterios un año después. '
         'Una exclusión se consideró sólida si el grupo excluido recaía menos que el resto y no más que la población sin antecedentes '
         '(%s).' % w),
        ('El resultado', 'Las tres propuestas separan grupos de riesgo distinto. Pero quien tuvo un episodio leve o no melancólico '
         'conserva un riesgo de cinco a seis veces el basal. Solo la forma no complicada cumplió las dos condiciones '
         '(%s; las razones se calculan aquí).' % w),
        ('Por qué importa la duración', 'El bajo riesgo resultó de la interacción entre la brevedad y la ausencia de signos de alarma. Interesa '
         'que coincidan, y no solo que falte uno u otro rasgo (%s).' % w)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Lo breve y sin signos de alarma se comporta de otro modo que lo leve. Contar menos síntomas '
         'no equivale a estar fuera de la enfermedad.'),
        ('Qué se discute', 'E4 y E6', 'Los autores proponen sacar el episodio no complicado del diagnóstico. La recurrencia es un solo '
         'validador, y el diagnóstico inicial dependía del recuerdo.'),
        ('Para la consulta', 'Orientación', 'En un cuadro reciente, la duración, la inhibición, la minusvalía, la psicosis y las ideas '
         'suicidas deciden más que el recuento de síntomas.')])
    c.showPage()


def duelo(c, n):
    p, wa, wb, w7 = (cita(x, n) for x in ('Paksarian 2013', 'Wakefield 2012a', 'Wakefield 2012b', 'Wakefield 2007'))
    zi, k8, k18, o = (cita(x, n) for x in ('Zisook 2012', 'Kendler 2008', 'Kendler 2018', 'OMS 2026'))
    h = Hoja(c, n, 'CAP. 1  ·  UNA CATEGORÍA SIN TEORÍA', 'El duelo que dejó de excluir',
             'El DSM-5 retiró la salvedad en 2013. El duelo breve y sin signos de alarma predice poca recurrencia, pero el cuadro es '
             'parecido tras otras pérdidas.',
             'E · %s (revisión de cohortes de población, 2013; E4), %s (2012), %s (2007) y %s (2008), E4  |  %s y %s (revisiones, '
             '2012; E6)  |  Historia: %s (2018)' % (p, wa, w7, k8, zi, wb, k18))
    h.panel(M0, T0, XF, T1, 'Qué ocurre después de un episodio depresivo ligado al duelo')
    h.t(M0 + 18, 188, 'Con depresión un año después (Epidemiologic Catchment Area)', NEG, 12, CIRUELA)
    x0, an = 290, 400
    X = lambda v: x0 + an * v / 20
    F = [('Sin antecedentes', '18.239', 1.7, 1.4, 1.9, SALVIA), ('Duelo excluido por el DSM-IV', '25', 3.7, 0, 11.0, VINO),
         ('Episodio breve, otra causa', '446', 14.4, 11.0, 17.9, CIRUELA), ('Episodio no breve', '581', 16.2, 12.7, 19.7, CIRUELA)]
    for i, (nom, nn, v, a, b, col) in enumerate(F):
        y = 214 + i * 34
        h.t(x0 - 62, y + 4, nom, MED, 11.4, TINTA, 'd')
        h.t(x0 - 14, y + 4, nn, REG, 10.4, GRIS, 'd')
        h.linea(X(a), y, X(b), y, col, 2.2)
        h.punto(X(v), y, 6.5, col)
        h.t(X(b) + 8, y + 4, coma(v, 1) + ' %', NEG, 11.6, col)
    yb = 214 + 3 * 34 + 18
    h.linea(X(0), yb, X(20), yb, HUMO)
    for q in range(0, 21, 5):
        h.linea(X(q), yb, X(q), yb + 4, HUMO)
        h.t(X(q), yb + 16, '%d %%' % q, REG, 9.8, GRIS, 'c')
    h.t(x0 - 14, 200, 'personas', REG, 9.8, GRIS, 'd')
    t = yb + 48
    h.linea(M0 + 18, t - 18, XF - 18, t - 18)
    h.t(M0 + 18, t, 'Riesgo de un episodio nuevo a tres años (NESARC; razón de posibilidades, escala logarítmica)', NEG, 12, CIRUELA)
    x1, an2 = 330, 300
    L0, L1 = math.log(.125), math.log(8)
    Y = lambda v: x1 + an2 * (math.log(v) - L0) / (L1 - L0)
    G = [('Duelo excluido frente a sin antecedentes', .48, .23, 1.03, VINO, 'Mojtabai, 2011'),
         ('Duelo excluido frente a depresión mayor', .33, .16, .65, VINO, 'Gilman, 2012'),
         ('Episodio breve frente a duelo excluido', 3.03, 1.36, 6.74, CIRUELA, 'Mojtabai, 2011'),
         ('Episodio breve frente a sin antecedentes', 1.47, 1.14, 1.89, CIRUELA, 'Mojtabai, 2011')]
    y1 = t + 30 + 4 * 37 - 12
    h.linea(Y(1), t + 12, Y(1), y1, GRIS, 1.2, (4, 3))
    for i, (nom, v, a, b, col, aut) in enumerate(G):
        y = t + 30 + i * 37
        h.t(x1 - 14, y + 1, nom, MED, 11.2, TINTA, 'd')
        h.t(x1 - 14, y + 13, aut, REG, 9.2, GRIS, 'd')
        h.linea(Y(a), y, Y(b), y, col, 2.2)
        h.caja(Y(v) - 6, y - 6, Y(v) + 6, y + 6, col)
        h.t(x1 + an2 + 14, y + 4, '%s (%s–%s)' % (coma(v), coma(a), coma(b)), MED, 11, TINTA)
    h.linea(Y(.125), y1, Y(8), y1, HUMO)
    for q, s in ((.125, '0,125'), (.25, '0,25'), (.5, '0,5'), (1, '1'), (2, '2'), (4, '4'), (8, '8')):
        h.linea(Y(q), y1, Y(q), y1 + 4, HUMO)
        h.t(Y(q), y1 + 16, s, REG, 9.8, GRIS, 'c')
    h.t(M0 + 18, T1 - 12, 'Las barras son intervalos de confianza del 95 %. Los dos análisis de NESARC comparten muestra y no cuentan como '
        'réplicas.', REG, 10, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Qué excluía el DSM-IV', 'Un episodio tras la muerte de un ser querido no se diagnosticaba si duraba menos de dos meses y no '
         'había deterioro marcado, minusvalía, ideas suicidas, psicosis ni inhibición (%s).' % p),
        ('A favor de conservarlo', 'El riesgo posterior se parece al de quien no tuvo depresión (%s, %s). La revisión crítica añade que las '
         'pruebas a favor de retirarlo mezclaban duelos excluidos y no excluidos (%s).' % (wa, p, wb)),
        ('A favor de retirarlo', 'La depresión tras duelo se parece a la que sigue a otros acontecimientos en duración, gravedad, '
         'recurrencia y riesgo en el gemelo (%s). La revisión de Zisook apoya también la supresión (%s).' % (k8, zi)),
        ('Una tercera lectura', 'Las otras pérdidas producen también cuadros no complicados, iguales a los del duelo en ocho de nueve '
         'indicadores (%s). Entonces lo coherente sería ampliar la salvedad y no suprimirla. En los tratados de 1880 a 1960 el '
         'contexto contaba, pero nunca solo el duelo (%s).' % (w7, k18))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'El duelo breve y no complicado augura poca recurrencia. La muerte de alguien no lo distingue de '
         'otras pérdidas; lo distingue la forma del cuadro.'),
        ('Qué no demuestra', 'Límite', 'Que el duelo proteja. El grupo decisivo sumó 25 personas en un estudio, y su intervalo llega al '
         '11 %.'),
        ('Para la consulta', 'Orientación', 'Ante una pérdida reciente se buscan minusvalía, psicosis, inhibición e ideas suicidas. Si faltan, '
         'cabe acompañar y revisar en semanas antes de diagnosticar.')])
    fr = tuple(cita(x, n) for x in ('PDM-3',))
    h.franja('Cómo se distingue el duelo', 'Según el PDM-3, en el duelo normal el dolor llega en oleadas, y entre ellas la persona funciona con normalidad. La causa se siente en una pérdida del mundo externo, y no en un fallo propio ({0}, p. 788).'.format(*fr),
             'Manual · E6', '{0} (p. 788; E6)'.format(*fr))
    c.showPage()


# ------------------------------------------------------------------ cap. 2
def separar(c, n):
    s, k63, k77, ca = (cita(x, n) for x in ('Shorter 2007', 'Kiloh 1963', 'Kiloh 1977', 'Carroll 1981'))
    ke, kd = cita('Kessing 2004', n), cita('Kendell 1976', n)
    h = Hoja(c, n, 'CAP. 2  ·  DE LAS DOS DEPRESIONES A UNA', 'Endógena y neurótica: qué las separaba',
             'La respuesta a la imipramina y el cortisol distinguían la forma endógena. Su reverso, la depresión neurótica o reactiva, '
             'nunca tuvo un perfil igual de firme.',
             'E · %s y %s (revisión histórica, 2007; E6), %s (análisis multivariante, 1977; E4), %s (prueba diagnóstica, 1981; E4) y %s '
             '(registro, 2004; E4)  |  Relación con la p. 17 del Atlas clínico-geométrico' % (k63, s, k77, ca, ke))
    h.panel(M0, T0, XF, T1, 'Tres pruebas sobre la separación')
    # imipramina
    t = 190
    h.t(M0 + 18, t, 'Imipramina durante cuatro semanas (datos de 1963 recogidos en 2007): cada punto es un paciente', NEG, 12, CIRUELA)
    for j, (nom, tot, si, nota) in enumerate([('Endógena', 15, 14, '14 de 15 respondieron'), ('Neurótica', 32, 16, '16 de 32 mejoraron')]):
        y = t + 26 + j * 34
        h.t(M0 + 100, y + 4, nom, MED, 11.6, TINTA, 'd')
        for i in range(tot):
            x = M0 + 118 + i * 14.2
            if i < si:
                h.punto(x, y, 5.6, VINO if j == 0 else OCRE)
            else:
                h.punto(x, y, 5.2, BLANCO, HUMO, 1.3)
        h.t(M0 + 118 + tot * 14.2 + 4, y + 4, nota, NEG, 11.2, VINO if j == 0 else OCRE)
    h.linea(M0 + 18, t + 84, XF - 18, t + 84)
    # DST
    t = 298
    h.t(M0 + 18, t, 'Supresión con dexametasona, 1 mg (1981): de cada cien personas, cuántas dan un resultado anormal', NEG, 12, CIRUELA)
    for j, (nom, v, col) in enumerate([('Con melancolía', 67, VINO), ('Sin melancolía', 4, HUMO)]):
        x = M0 + 118 + j * 306
        h.t(x, t + 22, nom, MED, 11.4, TINTA)
        for i in range(100):
            xx, yy = x + (i % 20) * 10.4, t + 32 + (i // 20) * 10.4
            if i < v:
                h.caja(xx, yy, xx + 8.4, yy + 8.4, col if col != HUMO else GRIS, r=1.5)
            else:
                h.caja(xx + .4, yy + .4, xx + 8, yy + 8, None, HUMO, .7, r=1.5)
        h.t(x + 216, t + 64, str(v), NEG, 24, col if col != HUMO else GRIS)
    h.t(M0 + 118, t + 100, 'Sensibilidad del 67 % y especificidad del 96 % en 438 personas. El 4 se obtiene por resta.', REG, 10.6, GRIS)
    h.linea(M0 + 18, t + 114, XF - 18, t + 114)
    # Kessing
    t = 436
    h.t(M0 + 18, t, 'Tres diagnósticos de la CIE-8 en el registro danés (altas de 1970 a 1994, seguidas hasta 1999)', NEG, 12, CIRUELA)
    cx = [196, 346, 550, 690]
    cab = ['', 'Estabilidad', 'Recaída con reingreso', 'Suicidio']
    for x, q in zip(cx[1:], cab[1:]):
        h.t(x, t + 24, q, MED, 11, GRIS, 'c')
    filas = [('Endógena', 'no se indica', 'referencia', 'sin diferencias'), ('Neurótica', 'baja', 'bastante mayor', 'sin diferencias'),
             ('Reactiva', 'baja', 'menor', 'sin diferencias')]
    for i, f in enumerate(filas):
        y = t + 34 + i * 38
        h.caja(M0 + 18, y, XF - 18, y + 33, mezcla(CIRUELA, .05), r=4)
        h.t(M0 + 32, y + 21, f[0], NEG, 11.8, CIRUELA)
        for j, v in enumerate(f[1:]):
            col = {'baja': VINO, 'bastante mayor': VINO, 'menor': SALVIA}.get(v, GRIS)
            h.t(cx[j + 1], y + 21, v, NEG if col != GRIS else REG, 11.6, col, 'c')
    h.t(M0 + 18, T1 - 16, 'El resumen del estudio no da las cifras; se representa solo el sentido de las diferencias.', REG, 10, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Dos maneras de contar', 'Para Lewis (1938) había una sola depresión con grados; para Roth, Kiloh y Garside, dos enfermedades. '
         'En 1977 se reanalizaron los propios casos de Lewis: 51 variables dieron dos grupos, uno endógeno y otro neurótico, y una '
         'distribución bimodal (%s, %s).' % (s, k77)),
        ('Lo que fue ganando peso', 'La forma endógena acumuló signos, respuesta a tricíclicos y un marcador hormonal. La prueba de '
         'dexametasona no dependía de la gravedad de los síntomas (%s).' % ca),
        ('Lo que se fue diluyendo', 'Kendell describió en 1976 una confusión de clasificaciones rivales (%s). La neurótica y la reactiva '
         'se definían por el carácter o por el desencadenante, dos datos que cambian de un clínico a otro.' % kd),
        ('La fusión', 'El DSM-III reunió en 1980 casi todo bajo la depresión mayor y dejó la distimia como concesión. La melancolía quedó '
         'reducida a un especificador (%s).' % s)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La forma endógena o melancólica se separa mejor que su contraria. La oposición es asimétrica: hay un '
         'polo definido y un resto.'),
        ('Qué no demuestra', 'Límite', 'Que el desencadenante sirva para clasificar. La muestra de la imipramina era pequeña, y la prueba '
         'hormonal se validó frente al propio diagnóstico clínico.'),
        ('Para la consulta', 'Orientación', 'La pregunta útil no es si la depresión tiene motivo, sino si tiene signos melancólicos. Una '
         'depresión con motivo puede ser melancólica.')])
    c.showPage()


# ------------------------------------------------------------------ cap. 3
EFE = [('Ánimo deprimido', 1, 0), ('Anhedonia', 1, 0), ('Minusvalía', 1, 0), ('Apetito, peso', 1, 1), ('Sueño', 1, 1),
       ('Psico- motricidad', 1, 1), ('Fatiga', 1, 1), ('Concen- tración', 1, 1), ('Ideas suicidas', 1, 1), ('Ansiedad', 0, 1),
       ('Disfunción sexual', 0, 1)]


def escalas(c, n):
    f, b = cita('Fried 2017', n), cita('Fried y Nesse 2015b', n)
    h = Hoja(c, n, 'CAP. 3  ·  HETEROGENEIDAD', 'Siete escalas, cincuenta y dos síntomas',
             'Las escalas de depresión más usadas no preguntan por lo mismo, y parte de lo que preguntan puede deberse al propio '
             'tratamiento.',
             'E · %s (análisis de contenido de siete escalas, 2017; E4) y %s (revisión narrativa, 2015; E6)  |  La fracción intermedia se '
             'obtiene por resta' % (f, b))
    h.panel(M0, T0, XF, T1, 'En cuántas escalas aparece cada uno de los 52 síntomas')
    xs = M0 + 18
    for i in range(52):
        x, y = xs + (i % 26) * 26.4, 178 + (i // 26) * 27
        col = VINO if i < 21 else (mezcla(OCRE, .55) if i < 46 else SALVIA)
        h.caja(x, y, x + 22, y + 22, col, r=3)
    y = 250
    for x, col, a, d in ((xs, VINO, '40 %', 'en una sola escala'), (xs + 226, mezcla(OCRE, .55), '48 %', 'en dos a seis escalas'),
                         (xs + 470, SALVIA, '12 %', 'en las siete')):
        h.caja(x, y - 9, x + 11, y + 2, col, r=2)
        e = h.t(x + 18, y + 1, a, NEG, 12.5, TINTA)
        h.t(e + 6, y + 1, d, REG, 11.4, GRIS)
    # Jaccard
    t = 286
    h.linea(M0 + 18, t - 18, XF - 18, t - 18)
    h.t(M0 + 18, t, 'Solapamiento de contenido (índice de Jaccard: 0, ninguno; 1, total)', NEG, 12, CIRUELA)
    x0, an = 250, 470
    X = lambda v: x0 + an * v
    for i, (nom, a, z, col) in enumerate([('Entre pares de escalas', .26, .61, CIRUELA), ('De cada escala con las demás', .27, .40, OCRE)]):
        yy = t + 22 + i * 26
        h.t(x0 - 14, yy + 4, nom, MED, 11.4, TINTA, 'd')
        h.caja(X(0), yy - 5, X(1), yy + 5, mezcla(HUMO, .18), r=5)
        h.caja(X(a), yy - 5, X(z), yy + 5, col, r=5)
        h.t(X(a) - 6, yy + 4, coma(a), MED, 10.8, TINTA, 'd')
        h.t(X(z) + 6, yy + 4, coma(z), MED, 10.8, TINTA)
    yy = t + 64
    h.linea(X(0), yy, X(1), yy, HUMO)
    for q in (0, .25, .5, .75, 1):
        h.linea(X(q), yy, X(q), yy + 4, HUMO)
        h.t(X(q), yy + 16, coma(q) if q % 1 else '%d' % q, REG, 9.8, GRIS, 'c')
    h.linea(X(.36), t + 10, X(.36), yy, VINO, 1.8, (4, 3))
    h.t(X(.36), yy + 16, 'media 0,36', NEG, 10.8, VINO, 'c')
    # efectos adversos
    t = 396
    h.linea(M0 + 18, t - 18, XF - 18, t - 18)
    h.t(M0 + 18, t, 'Lo que puntúa como enfermedad y también puede ser efecto adverso del antidepresivo', NEG, 12, CIRUELA)
    cw = (XF - 18 - 214) / 11
    for j, (nom, a, z) in enumerate(EFE):
        x = 214 + cw * (j + .5)
        amb = a and z
        if amb:
            h.caja(x - cw / 2 + 1, t + 12, x + cw / 2 - 1, T1 - 42, mezcla(VINO, .12), r=4)
        ps = nom.split(' ') if len(nom) > 9 else [nom]
        for i, pz in enumerate(ps):
            from lienzo import ancho
            tam = 9.6
            while ancho(pz, MED, tam) > cw - 1:
                tam -= .2
            h.t(x, t + 32 + i * 11.5, pz, MED, tam, TINTA, 'c')
        for i, v in enumerate((a, z)):
            yy = t + 94 + i * 44
            if v:
                h.punto(x, yy, 9, VINO if amb else (CIRUELA if i == 0 else OCRE))
            else:
                h.punto(x, yy, 8.4, BLANCO, HUMO, 1.2)
    h.t(204, t + 98, 'Criterio del DSM-5', MED, 11.4, TINTA, 'd')
    h.t(204, t + 142, 'Efecto adverso', MED, 11.4, TINTA, 'd')
    h.t(M0 + 18, T1 - 20, 'Seis de los nueve criterios figuran en las dos filas (columnas sombreadas).', MED, 11.4, CIRUELA)
    h.columna(XT, T0, M1, T1, [
        ('Instrumentos no intercambiables', 'Dos escalas de contenido distinto pueden dar resultados distintos en las mismas personas. Los síntomas aparecen, '
         'de media, en tres de las siete, y hasta el 33 %% del contenido de alguna no está en ninguna otra (%s).' % f),
        ('Preguntas dobles', 'Entre el 22 %% y el 90 %% de los ítems, según la escala, son compuestos: puntúan igual el insomnio que '
         'el exceso de sueño, o la agitación que la inhibición (%s).' % f),
        ('El fármaco dentro de la escala', 'La de Hamilton abunda en ítems somáticos. Una mejoría del ánimo puede quedar oculta por el sueño, '
         'el apetito o la fatiga que añade el tratamiento (%s).' % b),
        ('No todos los síntomas incapacitan igual', 'En 3.703 pacientes, la tristeza explicó el 20,9 %% de la varianza explicada del '
         'deterioro funcional y la hipersomnia el 0,9 %%. Una suma les da el mismo valor (%s).' % b)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'El resultado de un estudio depende en parte de la escala elegida. Dos ensayos con escalas distintas '
         'pueden no haber medido lo mismo.'),
        ('Qué no demuestra', 'Límite', 'Que las escalas sean inútiles. El análisis compara el contenido de los ítems, no su sensibilidad al '
         'cambio ni su valor pronóstico.'),
        ('Para la consulta', 'Orientación', 'Antes de atribuir a la enfermedad el insomnio, la fatiga o el cambio de peso, conviene fechar si '
         'aparecieron antes o después del fármaco.')])
    fr = tuple(cita(x, n) for x in ('Levis 2020',))
    h.franja('El corte no es el diagnóstico', 'En 44 estudios con 9.242 personas, el 24,6 % puntuó 10 o más en el PHQ-9 y el 12,1 % tenía depresión mayor en la entrevista SCID ({0}). Ese corte sirve para cribar y sobrestima la prevalencia.'.format(*fr),
             'Empírica · E2', '{0} (datos individuales, 44 estudios, 2020; E2)'.format(*fr))
    c.showPage()
