"""Capítulo 8, los bordes: depresión subumbral, semanas con síntomas, qué hacer por debajo del umbral, desmoralización y
trastorno de adaptación, y duelo prolongado.

A texto completo: Judd 1998, Conradi 2011, Ayuso-Mateos 2010, Zhang 2023, Barbui 2011, Shear 2016. El resto se cita por su resumen."""
import math

from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)
from laminas_mixta import _pal
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 8  ·  LOS BORDES DE LA DEPRESIÓN'
coma = lambda v, d=1: (('%%.%df' % d) % v).replace('.', ',')


def subumbral(c, n):
    zh, le, ay, cu = (cita(x, n) for x in ('Zhang 2023', 'Lee 2019', 'Ayuso-Mateos 2010', 'Cuijpers 2013'))
    h = Hoja(c, n, CAP, 'Depresión subumbral: una de cada nueve personas',
             'Quedarse justo por debajo del umbral es frecuente en todas las edades. Estos cuadros comparten los factores de riesgo de la depresión '
             'mayor y multiplican la probabilidad de sufrirla.',
             'E · %s (113 estudios, 1.129.969 personas, 2023; E2), %s (16 estudios, 67.318 personas, 2019; E2), %s (encuesta en 68 países, 2010; E4), %s '
             '(22 estudios, 2013; E2)' % (zh, le, ay, cu))
    h.panel(M0, T0, XF, T1, 'Frecuencia de la depresión subumbral por edad (%s)' % zh)
    x0, an = 230, 400
    X = lambda v: x0 + an * v / 22
    for q in (0, 5, 10, 15, 20):
        h.linea(X(q), 172, X(q), 340, GRIS if q == 0 else mezcla(HUMO, .5), .8)
        h.t(X(q), 356, '%d %%' % q, REG, 9.8, GRIS, 'c')
    for i, (nom, v, a, b, col) in enumerate([('Todas las edades', 11.02, 9.78, 12.33, CIRUELA), ('Jóvenes', 14.17, 8.82, 20.55, VINO),
                                             ('Adultos', 8.92, 7.51, 10.45, VINO), ('Mayores', 12.95, 11.41, 14.58, VINO)]):
        y = 194 + i * 40
        h.t(x0 - 14, y + 4, nom, NEG if i == 0 else MED, 12, col if i == 0 else TINTA, 'd')
        h.linea(X(a), y, X(b), y, col, 2.6)
        h.punto(X(v), y, 7.5 if i == 0 else 6.5, col)
        h.t(XF - 18, y + 4, '%s %% (%s–%s)' % (coma(v, 2), coma(a, 2), coma(b, 2)), MED, 11, col, 'd')
    h.linea(M0 + 18, 374, XF - 18, 374)
    h.t(M0 + 18, 396, 'Riesgo de pasar a depresión mayor frente a quien no tiene síntomas (razón de incidencias)', NEG, 12.8, CIRUELA)
    lo, hi = math.log(.9), math.log(6)
    Y = lambda v: x0 + an * (math.log(v) - lo) / (hi - lo)
    for q in (1, 2, 3, 4, 5):
        h.linea(Y(q), 414, Y(q), 534, GRIS if q == 1 else mezcla(HUMO, .5), 1.1 if q == 1 else .7)
        h.t(Y(q), 550, '%d' % q, REG, 9.8, GRIS, 'c')
    for i, (nom, sub, v, a, b) in enumerate([('Metaanálisis de 2023', '19 estudios', 2.95, 2.33, 3.73),
                                             ('Solo «depresión menor»', 'mismo metaanálisis', 3.97, 3.17, 4.96),
                                             ('Metaanálisis de 2019', '16 cohortes', 1.95, 1.28, 2.97)]):
        y = 434 + i * 40
        col = OCRE if i == 2 else VINO
        h.t(x0 - 14, y + 1, nom, MED, 11.4, TINTA, 'd')
        h.t(x0 - 14, y + 15, sub, REG, 10, GRIS, 'd')
        h.linea(Y(a), y + 4, Y(b), y + 4, col, 2.6)
        h.punto(Y(v), y + 4, 6.5, col)
        h.t(XF - 18, y + 8, '%s (%s–%s)' % (coma(v, 2), coma(a, 2), coma(b, 2)), MED, 11, col, 'd')
    h.parrafo(M0 + 18, 576, XF - M0 - 36, 'Los dos metaanálisis difieren en estudios y en método, y sus intervalos se solapan. Coinciden en el sentido: '
              'el riesgo crece entre dos y tres veces. IC del 95 %.', REG, 11.2, 15.4, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Qué se llama subumbral', 'Tener síntomas depresivos relevantes sin reunir los del episodio mayor. Los nombres varían: menor, subsindrómica, '
         'subclínica. La frecuencia no cambia de forma significativa con el nombre (%s).' % zh),
        ('¿Un escalón o una rampa?', 'En 68 países, las formas subsindrómica, breve y completa se asociaron a los mismos factores, como ser mujer o estar '
         'en paro. Los autores ven un continuo, separado del ánimo normal (%s).' % ay),
        ('No es inocua', 'Reduce el estado de salud frente a quien no tiene depresión, también tras ajustar por ingresos y país (%s).' % ay),
        ('Mortalidad', 'La depresión mayor mata algo más que la subumbral, con RR 1,13, sin llegar a la significación. En el conjunto '
         'de la población pesan lo mismo: cada una explica un 7 %% de la mortalidad (%s).' % cu)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'El umbral de cinco síntomas corta un continuo. Quien queda justo debajo tiene más riesgo de enfermar y peor '
         'salud que quien no tiene síntomas.'),
        ('Qué no demuestra', 'Límite', 'Que la mayoría enferme. Una razón de incidencias compara dos grupos y no dice cuántas '
         'personas concretas pasarán a depresión mayor.'),
        ('Para la consulta', 'Orientación', 'No reunir criterios no equivale a estar bien. Se explica el riesgo, se fija una revisión y se pregunta por '
         'episodios anteriores: con ellos, es un residuo.')])
    c.showPage()


def doceanos(c, n):
    j8, j0, pa, co = (cita(x, n) for x in ('Judd 1998', 'Judd 2000', 'Paykel 1995', 'Conradi 2011'))
    h = Hoja(c, n, CAP, 'Doce años, semana a semana',
             'Seguidos semana a semana hasta doce años, los deprimidos pasaron más de la mitad del tiempo con síntomas. Casi tres cuartas partes de ese tiempo transcurrieron '
             'por debajo del umbral mayor.',
             'E · %s (431 pacientes, hasta 12 años, 1998; E4), %s (96 pacientes tras el primer episodio, 2000; E4), %s (60 remitidos, 1995; E4), %s (267 pacientes '
             'de atención primaria, 2011; E4)' % (j8, j0, pa, co))
    h.panel(M0, T0, XF, T1, 'De cada cien semanas de seguimiento (%s)' % j8)
    seq = [(15, VINO, 'depresión mayor'), (27, OCRE, 'menor o distimia'), (17, mezcla(OCRE, .45), 'subumbral'), (41, SALVIA, 'sin síntomas')]
    cols = [k for m, k, _ in seq for _ in range(m)]
    lado = 25.6
    for i, col in enumerate(cols):
        x, y = M0 + 20 + (i % 20) * lado, 172 + (i // 20) * lado
        h.caja(x, y, x + lado - 4, y + lado - 4, col, r=3)
    xl = M0 + 20 + 20 * lado + 20
    for i, (m, col, nom) in enumerate(seq):
        y = 184 + i * 32
        h.t(xl + 34, y + 6, '%d' % m, NEG, 19, col if i != 2 else OCRE, 'd')
        h.t(xl + 44, y + 4, nom, MED, 11.4, TINTA)
    h.linea(M0 + 18, 322, XF - 18, 322)
    h.t(M0 + 18, 343, 'Semanas con síntomas según los antecedentes', NEG, 12.8, CIRUELA)
    for i, (nom, v) in enumerate([('Primer episodio', 46), ('Depresión recurrente', 65), ('Depresión doble', 72)]):
        _pal(h, 190, 140, 100, 368 + i * 30, nom, v, VINO)
    h.parrafo(M0 + 18, 460, 340, 'Cifras del resumen. La tabla 4 da 46, 61 y 67 %.', REG, 10.6, 14.4, GRIS, 2)
    h.t(412, 343, 'Recaída según el residuo tras remitir (%s)' % pa, NEG, 12.8, CIRUELA)
    for i, (nom, v, col, s) in enumerate([('Con síntomas residuales', 76, VINO, '13 de 17'), ('Sin ellos', 25, SALVIA, '10 de 40')]):
        _pal(h, 572, 90, 100, 368 + i * 34, nom, v, col)
        h.t(XF - 18, 372 + i * 34, s, REG, 10.6, GRIS, 'd')
    h.parrafo(412, 440, 342, 'Residuo: 8 puntos o más en la escala de Hamilton de 17 ítems. Lo tenía el 32 % de los remitidos.', REG, 10.6, 14.4, GRIS, 3)
    h.linea(M0 + 18, 476, XF - 18, 476)
    h.t(M0 + 18, 497, 'Lo que persiste: tiempo con cada síntoma (%s)' % co, NEG, 12.8, CIRUELA)
    x0, an = 300, 400
    for i, (nom, a, b, col) in enumerate([('Durante el episodio', 85, 94, VINO), ('Durante la remisión', 39, 44, OCRE)]):
        y = 524 + i * 30
        h.t(x0 - 14, y + 4, nom, MED, 11.4, TINTA, 'd')
        h.caja(x0, y - 7, x0 + an, y + 7, mezcla(HUMO, .3), r=3)
        h.caja(x0 + an * a / 100, y - 7, x0 + an * b / 100, y + 7, col, r=2)
        h.t(x0 + an * a / 100 - 8, y + 4, '%d a %d %%' % (a, b), NEG, 11.6, col, 'd')
    h.t(M0 + 18, 598, 'Son los tres síntomas dominantes: dificultad para pensar o concentrarse, falta de energía y problemas de sueño.', REG, 11, TINTA)
    h.columna(XT, T0, M1, T1, [
        ('Un cuadro que se mueve', 'El nivel cambió 1,8 veces al año. Entre 385 pacientes con dos años o más de '
         'seguimiento, el 88 %% pasó por tres o cuatro niveles. Un 22,6 %% no tuvo ni una semana libre de síntomas (%s).' % j8),
        ('Qué seguimiento fue', 'Duró 8,7 años de media, y el 45 %% completó los doce. En las semanas de depresión mayor, solo en el 61 %% se tomaba un '
         'antidepresivo: el curso descrito no refleja un tratamiento continuo (%s).' % j8),
        ('Tras el primer episodio', 'Quienes conservaron síntomas leves recayeron antes, tuvieron más episodios y menos semanas libres durante doce '
         'años. Eran 26, frente a 70 sin síntomas (%s).' % j0),
        ('Qué los anuncia', 'Aparecen más cuanto más grave fue el episodio. En ese estudio no dependieron de la duración previa, de la distimia ni de una '
         'dosis menor de fármaco (%s).' % pa),
        ('Frente al bipolar', 'En remisión, los unipolares conservan más síntomas leves que los bipolares, sobre todo ansiedad y quejas somáticas (Atlas, '
         'p. 349).')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'En quien ya tuvo una depresión mayor, el síntoma leve es la enfermedad activa. Predice con fuerza '
         'la recaída temprana.'),
        ('Qué no demuestra', 'Límite', 'Que ocurra igual fuera de los centros especializados. La serie de doce años procede de cinco centros '
         'universitarios de Estados Unidos.'),
        ('Para la consulta', 'Orientación', 'La meta es que no queden síntomas. Sueño, energía y concentración se preguntan uno por uno antes de hablar '
         'de curación o de retirar el fármaco.')])
    c.showPage()


def bajoumbral(c, n):
    ba, bu, pk, fa, lw, fo = (cita(x, n) for x in ('Barbui 2011', 'Buntrock 2024', 'Paykel 1999', 'Fava 2004', 'Lewis 2019', 'Fournier 2010'))
    h = Hoja(c, n, CAP, 'Por debajo del umbral: psicoterapia antes que fármaco',
             'En la depresión menor el antidepresivo no se distingue del placebo. La psicoterapia reduce un tercio los episodios nuevos durante un año, y '
             'después el efecto se pierde.',
             'E · %s (6 ensayos, 468 pacientes, 2011; E2), %s (30 ensayos, 7.201 personas, 2024; E2), %s (158 pacientes, 1999; E3), %s (40 pacientes, 2004; '
             'E3), %s (PANDA, 653 pacientes, 2019; E3), %s (718 pacientes, 2010; E2)' % (ba, bu, pk, fa, lw, fo))
    h.panel(M0, T0, XF, T1, 'Episodios nuevos con psicoterapia preventiva frente a control (razón de incidencias; %s)' % bu)
    x0, an = 260, 360
    lo, hi = math.log(.3), math.log(2.2)
    X = lambda v: x0 + an * (math.log(v) - lo) / (hi - lo)
    for q in (.5, 1, 2):
        h.linea(X(q), 172, X(q), 352, GRIS if q == 1 else mezcla(HUMO, .5), 1.2 if q == 1 else .7)
        h.t(X(q), 368, coma(q) if q % 1 else '%d' % q, REG, 9.8, GRIS, 'c')
    F = [('Al terminar', '18 ensayos', .57, .35, .93), ('A los 6 meses', '18 ensayos', .58, .39, .88), ('A los 12 meses', '19 ensayos', .67, .51, .88),
         ('A los 24 meses', '6 ensayos', 1.16, .66, 2.03)]
    for i, (a, b, v, l, u) in enumerate(F):
        y = 192 + i * 44
        col = GRIS if i == 3 else SALVIA
        h.t(x0 - 24, y, a, NEG, 11.8, TINTA, 'd')
        h.t(x0 - 24, y + 15, b, REG, 10.2, GRIS, 'd')
        h.linea(X(l), y + 4, X(u), y + 4, col, 2.8)
        h.punto(X(v), y + 4, 7.5, col)
        h.t(XF - 18, y + 8, '%s (%s–%s)' % (coma(v, 2), coma(l, 2), coma(u, 2)), MED, 11.2, col, 'd')
    h.t(X(.98) - 6, 386, 'favorece a la psicoterapia', MED, 10.4, SALVIA, 'd')
    h.t(X(1) + 10, 386, 'favorece al control', MED, 10.4, GRIS)
    h.linea(M0 + 18, 402, XF - 18, 402)
    h.t(M0 + 18, 424, 'Recaída cuando ya hubo episodio y quedan síntomas', NEG, 12.8, CIRUELA)
    for j, (tit, k, F2) in enumerate([
            ('A las 68 semanas, con antidepresivo en ambos grupos', pk, [('Más terapia cognitiva', 29, SALVIA), ('Manejo clínico', 47, GRIS)]),
            ('A los 6 años, tras retirar el antidepresivo', fa, [('Terapia cognitiva', 40, SALVIA), ('Manejo clínico', 90, GRIS)])]):
        x = M0 + 18 + j * 366
        h.t(x, 446, '%s (%s)' % (tit, k), MED, 10.8, TINTA, maxw=352)
        for i, (nom, v, col) in enumerate(F2):
            _pal(h, x + 148, 140, 100, 472 + i * 30, nom, v, col)
    h.linea(M0 + 18, 526, XF - 18, 526)
    h.t(M0 + 18, 548, 'Antidepresivo o placebo en la depresión menor', NEG, 12.8, CIRUELA)
    h.t(M0 + 18, 586, '0,94', NEG, 30, GRIS)
    h.parrafo(M0 + 100, 568, XF - M0 - 118, 'Riesgo relativo de no responder, con IC del 95 %% de 0,81 a 1,08: no hay diferencia (%s). Fueron seis ensayos '
              'con paroxetina, fluoxetina, amitriptilina e isocarboxazida. No existe ninguno que compare una benzodiacepina con placebo.' % ba,
              REG, 11.2, 15.4, TINTA, 4)
    h.columna(XT, T0, M1, T1, [
        ('La gravedad cuenta', 'Con datos individuales, la ventaja del antidepresivo sobre el placebo fue pequeña por debajo de 23 puntos en la escala '
         'de Hamilton y clínicamente apreciable desde 25 (%s).' % fo),
        ('El matiz de PANDA', 'En atención primaria, con cuadros de cualquier gravedad, la sertralina no redujo los síntomas depresivos a las seis semanas. '
         'Mejoró la ansiedad, la calidad de vida y la percepción de mejoría (%s).' % lw),
        ('A quién previene', 'El efecto fue mayor en quienes no habían hecho antes psicoterapia, con una razón de 0,39. Entre los que sí, no se '
         'demostró (%s).' % bu),
        ('Residuo no es subumbral', 'Quien conserva síntomas tras un episodio sigue enfermo. En ese caso la terapia cognitiva se añade al tratamiento, y '
         'el fármaco no se retira por ser leve lo que queda (%s).' % pk)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2', 'La psicoterapia evita episodios durante un año en personas con síntomas subumbral. El antidepresivo no ha '
         'mostrado beneficio en la depresión menor.'),
        ('Qué no demuestra', 'Límite', 'Que el fármaco no sirva a nadie. Los seis ensayos suman 468 pacientes, y su intervalo no descarta un beneficio '
         'modesto.'),
        ('Para la consulta', 'Orientación', 'Sin antecedentes se propone seguimiento activo y psicoterapia. Con episodios graves previos o un residuo, el '
         'umbral para tratar con fármaco es más bajo.')])
    fr = tuple(cita(x, n) for x in ('Noetel 2024',))
    h.franja('El ejercicio', 'En 218 ensayos con 14.170 participantes, caminar o correr (−0,62 desviaciones), el yoga (−0,55) y el entrenamiento de fuerza (−0,49) redujeron la depresión frente a controles activos. La certeza es baja o muy baja ({0}).'.format(*fr),
             'Respaldada por ensayo · E2', '{0} (218 ensayos, 2024; E2)'.format(*fr))
    c.showPage()


def desmoralizacion(c, n):
    ma, cl, te, ro, bk, od, zi, w = (cita(x, n) for x in ('Mangelli 2005', 'Clarke 2002', 'Tecuta 2015', 'Robinson 2015', 'Barkow 2004',
                                                          "O'Donnell 2018", 'Zimmerman 2013', 'OMS 2026'))
    h = Hoja(c, n, CAP, 'Desmoralización, adaptación y mezcla con ansiedad',
             'Tres cuadros se confunden con la depresión sin serlo del todo. Los separan el placer conservado, el acontecimiento y el peso de la ansiedad.',
             'E · %s (807 pacientes médicos, 2005; E4), %s (85 pacientes con el cuadro mixto, 2004; E4), %s (3.400 pacientes, 2013; E4), %s (74 estudios, 2015; '
             'E2), %s (25 estudios, 2015; E2), %s (29 estudios, 2018; E2)  |  F · %s (CIE-11)  |  H · %s (2002; E6)' % (ma, bk, zi, te, ro, od, w, cl))
    h.panel(M0, T0, XF, T1, 'Desmoralización y depresión mayor en 807 pacientes con enfermedad médica (%s)' % ma)
    from reportlab.lib.colors import Color
    from lienzo import H
    # Áreas proporcionales: 245 y 135 personas, 76 compartidas
    r1 = 88.0
    r2 = r1 * math.sqrt(135 / 245)

    def comun(d):
        a = r1 ** 2 * math.acos((d * d + r1 ** 2 - r2 ** 2) / (2 * d * r1))
        b = r2 ** 2 * math.acos((d * d + r2 ** 2 - r1 ** 2) / (2 * d * r2))
        k = .5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2))
        return a + b - k
    meta = math.pi * r1 ** 2 * 76 / 245
    lo, hi = r1 - r2 + .01, r1 + r2 - .01
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if comun(m) > meta else (lo, m)
    x1, y1 = 250, 262
    x2 = x1 + lo
    for x, r, col in ((x1, r1, OCRE), (x2, r2, VINO)):
        h.c.setFillColor(Color(*col, alpha=.38))
        h.c.setStrokeColor(Color(*col))
        h.c.setLineWidth(1.4)
        h.c.circle(x, H - y1, r, fill=1, stroke=1)
    h.t(x1 - 34, y1 - 2, '169', NEG, 26, CIRUELA, 'c')
    h.t((x2 - r2 + x1 + r1) / 2, y1 - 2, '76', NEG, 20, CIRUELA, 'c')
    h.t(x2 + 30, y1 - 2, '59', NEG, 20, CIRUELA, 'c')
    h.t(x1 - r1 - 12, y1 - 6, 'Desmoralización', NEG, 12.4, OCRE, 'd')
    h.t(x1 - r1 - 12, y1 + 11, '245 (30,4 %)', MED, 11, TINTA, 'd')
    h.t(x2 + r2 + 12, y1 - 6, 'Depresión mayor', NEG, 12.4, VINO)
    h.t(x2 + r2 + 12, y1 + 11, '135 (16,7 %)', MED, 11, TINTA)
    h.parrafo(x2 + r2 + 12, 296, XF - 18 - (x2 + r2 + 12), 'Siete de cada diez desmoralizados no tenían depresión mayor. Las áreas son proporcionales a '
              'las personas.', REG, 11, 15, TINTA, 4)
    t = 372
    h.linea(M0 + 18, t - 8, XF - 18, t - 8)
    h.t(M0 + 18, t + 12, 'Cómo distinguirlos', NEG, 12.8, CIRUELA)
    cx = [(M0 + 18, 100), (164, 138), (314, 138), (464, 138), (614, 140)]
    cab = ['', 'Depresión mayor', 'Desmoralización', 'Adaptación', 'Mixto con ansiedad']
    for (x, w_), s, col in zip(cx, cab, (GRIS, VINO, OCRE, AZUL, SALVIA)):
        h.t(x, t + 34, s, NEG, 11.2, col)
    filas = [('Núcleo', 'ánimo triste o pérdida de placer', 'sentirse incapaz de afrontar', 'rumiar el acontecimiento', 'tristeza y ansiedad leves'),
             ('Placer', 'perdido', 'conservado en lo presente', 'variable', 'puede faltar'),
             ('Desencadenante', 'no se exige', 'enfermedad o pérdida de sentido', 'obligado; inicio en un mes', 'si lo hay, es adaptación'),
             ('Duración', 'dos semanas o más', 'sin umbral acordado', 'hasta 6 meses al cesar la causa', 'dos semanas o más'),
             ('Manual', 'CIE-11 6A70 y 6A71', 'síntoma en la CIE-11, MB22.2', 'CIE-11 6B43', 'CIE-11 6A73')]
    y = t + 44
    for i, f in enumerate(filas):
        if i % 2 == 0:
            h.caja(M0 + 10, y, XF - 10, y + 36, mezcla(HUMO, .10))
        for j, ((x, w_), s) in enumerate(zip(cx, f)):
            h.parrafo(x, y + 15, w_, s, NEG if j == 0 else REG, 10.4, 13.4, TINTA, 2)
        y += 36
    if y > T1 - 4:
        h.aviso('desmoralizacion: tabla hasta %.0f' % y)
    h.columna(XT, T0, M1, T1, [
        ('La idea de Frank', 'Jerome Frank describió la incapacidad persistente de afrontar, con impotencia y pérdida de sentido. La distingue de la '
         'depresión la incompetencia percibida; a la depresión, la anhedonia (%s).' % cl),
        ('Dónde aparece', 'No es exclusiva del cáncer. En enfermedad avanzada es relevante en el 13 a 18 %, y crece con los síntomas físicos mal controlados, '
         'el aislamiento y el paro (RO). Se asocia a ideas de suicidio (CL).'.replace('RO', ro).replace('CL', cl)),
        ('Adaptación', 'La calidad de las pruebas para tratarla es baja o muy baja, con psicoterapia o con fármacos (OD). Frente a la depresión no '
         'especificada, es igual de grave (ZI).'.replace('OD', od).replace('ZI', zi)),
        ('Mixto con ansiedad', 'Es un diagnóstico inestable: a los doce meses la mayoría había remitido y muchos tenían otro distinto (%s). La CIE-11 calcula que la '
         'mitad remite en un año (%s, p. 228).' % (bk, w))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Desmoralización y depresión mayor se solapan y no coinciden. Contar solo la depresión deja fuera a dos tercios '
         'de los desmoralizados.'),
        ('Qué se discute', 'E2 y E6', 'Si es un trastorno. La CIE-11 la recoge solo como síntoma (%s, p. 560), y los instrumentos que la miden usan '
         'definiciones distintas (%s).' % (w, te)),
        ('Para la consulta', 'Orientación', 'La pregunta útil es si disfrutaría de algo bueno hoy. Si la respuesta es sí y falta un porqué, se trabaja el '
         'sentido, el dolor y el apoyo antes que el fármaco.')])
    c.showPage()


def prolongado(c, n):
    pr, ki, lu, dj, sh, jo, br, w, ap = (cita(x, n) for x in ('Prigerson 2021', 'Killikelly 2025', 'Lundorff 2017', 'Djelantik 2020', 'Shear 2016',
                                                          'Johannsen 2019', 'Bryant 2024', 'OMS 2026', 'APA 2022'))
    h = Hoja(c, n, CAP, 'Duelo prolongado: añoranza, no melancolía',
             'Entró en la CIE-11 y en el DSM-5-TR como trastorno propio. Mejora con una psicoterapia centrada en la pérdida, y el antidepresivo no añade '
             'nada al duelo.',
             'E · %s (395 pacientes, 2016; E3), %s (100, 2024; E3), %s (31 ensayos, 2019; E2), %s (14 estudios, 2017; E2), %s (25 estudios, 2020; E2), %s (672 '
             'personas, 2021; E4)  |  F · %s (CIE-11) y %s (págs. 322–323)  |  %s (revisión, 2025; E6)' % (sh, br, jo, lu, dj, pr, w, ap, ki))
    h.panel(M0, T0, XF, T1, 'Respuesta a las 20 semanas según el tratamiento (%s)' % sh)
    x0, an = 330, 330
    for q in (0, 25, 50, 75, 100):
        X = x0 + an * q / 100
        h.linea(X, 172, X, 306, GRIS if q == 0 else mezcla(HUMO, .5), .8)
        h.t(X, 321, '%d %%' % q, REG, 9.8, GRIS, 'c')
    for i, (nom, v, col) in enumerate([('Terapia del duelo y citalopram', 83.7, SALVIA), ('Terapia del duelo y placebo', 82.5, SALVIA),
                                       ('Citalopram', 69.3, GRIS), ('Placebo', 54.8, GRIS)]):
        _pal(h, x0, an, 100, 188 + i * 32, nom, v, col)
    h.parrafo(M0 + 18, 345, XF - M0 - 36, 'La terapia superó al placebo (RR 1,51; IC 95 %: 1,16 a 1,95). El citalopram no se distinguió del placebo ni '
              'mejoró el duelo al sumarse a la terapia, pero alivió más los síntomas depresivos. Todos recibieron seguimiento y psicoeducación; dos '
              'tercios tenían además depresión mayor.', REG, 11.2, 15.2, TINTA, 4)
    t = 404
    h.linea(M0 + 18, t - 6, XF - 18, t - 6)
    h.t(M0 + 18, t + 14, 'Duelo prolongado y depresión', NEG, 12.8, CIRUELA)
    cx = [(M0 + 18, 96), (150, 176), (342, 176)]
    for (x, w_), s, col in zip(cx, ('', 'Duelo prolongado', 'Episodio depresivo'), (GRIS, OCRE, VINO)):
        h.t(x, t + 36, s, NEG, 11.4, col)
    y = t + 44
    for i, f in enumerate([('Tema', 'la persona que murió', 'abarca muchas áreas de la vida'),
                           ('Afecto central', 'añoranza y dolor intenso', 'tristeza o pérdida de placer'),
                           ('Pensamiento', '«ha muerto una parte de mí»', '«no valgo nada»'),
                           ('Tiempo', 'al menos 6 meses en la CIE-11; en el DSM-5-TR, 12 (6 en menores)', 'dos semanas')]):
        if i % 2 == 0:
            h.caja(M0 + 10, y, 524, y + 38, mezcla(HUMO, .10))
        for j, ((x, w_), s) in enumerate(zip(cx, f)):
            h.parrafo(x, y + 16, w_, s, NEG if j == 0 else REG, 10.8, 13.8, TINTA, 2)
        y += 38
    h.t(546, t + 14, 'Cuántos lo sufren', NEG, 12.8, CIRUELA)
    h.t(546, t + 58, '9,8 %', NEG, 28, OCRE)
    h.parrafo(546, t + 76, 208, 'tras muertes no violentas, en población no psiquiátrica (LU). IC 95 %: 6,8 a 14,0.'.replace('LU', lu), REG, 10.8, 14.4,
              TINTA, 3)
    h.t(546, t + 146, '49 %', NEG, 28, VINO)
    h.parrafo(546, t + 164, 208, 'tras accidentes, desastres, suicidios u homicidios (DJ). IC 95 %: 33,6 a 65,4.'.replace('DJ', dj), REG, 10.8, 14.4,
              TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Qué exige la CIE-11', 'Añoranza o preocupación persistente por el difunto, con dolor emocional intenso, durante más tiempo del que la cultura '
         'de la persona espera (%s, p. 296).' % w),
        ('Se distingue de la depresión', 'En tres muestras, coincidió poco con la depresión mayor, con un coeficiente phi de 0,25, y menos aún con el estrés '
         'postraumático, con 0,12. El diagnóstico se mantuvo en el tiempo (%s).' % pr),
        ('Qué terapia', 'El conjunto de psicoterapias tuvo un efecto moderado, de 0,41, mayor a partir de los seis meses de la pérdida (JO). La cognitiva '
         'centrada en el duelo superó a la atención plena (BR).'.replace('JO', jo).replace('BR', br)),
        ('Por qué importa', 'Se asocia a más suicidalidad, hipertensión y uso de servicios (%s). La supresión de la salvedad del duelo en la depresión mayor '
         'es otro asunto: %s.' % (ki, p('duelo')))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2 y E3', 'La psicoterapia dirigida al duelo mejora el duelo prolongado. El citalopram no lo hace, aunque ayuda con la '
         'depresión que lo acompaña.'),
        ('Qué se discute', 'E6', 'Dónde acaba el duelo. El plazo difiere entre manuales y depende de la cultura, y las cifras de frecuencia varían mucho '
         'entre estudios.'),
        ('Para la consulta', 'Orientación', 'Antes de los seis meses se acompaña y se vigila el riesgo. Después, si la vida sigue detenida, se ofrece terapia '
         'del duelo, y la depresión se trata si coexiste.')])
    c.showPage()


def sintesis8(c, n):
    r = _r(n)
    sintesis(c, n, CAP + '  ·  SÍNTESIS', 'Los bordes: leve no siempre es menor',
             'Un mismo síntoma leve significa cosas distintas según lo que lo precede: un episodio anterior, una pérdida, una enfermedad o nada.',
             'Por debajo del umbral decide la historia. El residuo de una depresión mayor es enfermedad activa; el síntoma nuevo pide seguimiento y '
             'psicoterapia; la pérdida y la falta de sentido piden otro trabajo, y no un antidepresivo por defecto.', [
        ('Establecido', [
            ('El 11 % de la población tiene depresión subumbral, y su riesgo de depresión mayor se multiplica por dos o tres.', 'Empírica · E2 · %s · %s' % (
                r('Zhang 2023', 'Lee 2019'), p('subumbral'))),
            ('Tras una depresión mayor, el 59 % de las semanas de seguimiento transcurre con síntomas, casi siempre por debajo del umbral mayor.',
             'Empírica · E4 · %s · %s' % (r('Judd 1998'), p('doceanos'))),
            ('Los síntomas residuales anuncian la recaída: 76 % frente a 25 %.', 'Empírica · E4 · %s · %s' % (
                r('Paykel 1995', 'Judd 2000'), p('doceanos'))),
            ('La psicoterapia reduce los episodios nuevos durante un año en personas con síntomas subumbral.', 'Respaldada por ensayo · E2 · %s · %s' % (
                r('Buntrock 2024'), p('bajoumbral'))),
            ('En la depresión menor, el antidepresivo no se distingue del placebo.', 'Respaldada por ensayo · E2 · %s · %s' % (
                r('Barbui 2011'), p('bajoumbral'))),
            ('El duelo prolongado mejora con la terapia dirigida al duelo, y no con citalopram.', 'Respaldada por ensayo · E3 · %s · %s' % (
                r('Shear 2016'), p('prolongado')))]),
        ('En discusión', [
            ('Si la depresión es un continuo o tiene un umbral natural. Las formas leves comparten los factores de riesgo de las graves.',
             'E4 · %s · %s' % (r('Ayuso-Mateos 2010'), p('subumbral', 'umbral'))),
            ('Si el antidepresivo ayuda en los cuadros leves. No mejora la depresión menor; la sertralina alivió la ansiedad en atención primaria.',
             'E2 y E3 · %s y %s · %s' % (r('Barbui 2011'), r('Lewis 2019'), p('bajoumbral'))),
            ('Si la desmoralización es un diagnóstico. La CIE-11 la trata como síntoma, y cada instrumento la define a su modo.',
             'E2 · %s · %s' % (r('Tecuta 2015', 'OMS 2026'), p('desmoralizacion'))),
            ('Si el cuadro mixto de ansiedad y depresión es una categoría. No fue estable a los doce meses.', 'E4 · %s · %s' % (
                r('Barkow 2004'), p('desmoralizacion'))),
            ('Cuánto añade la terapia cognitiva al residuo. La recaída bajó del 47 al 29 %, en un ensayo de 158 pacientes.', 'E3 · %s · %s' % (
                r('Paykel 1999'), p('bajoumbral')))]),
        ('Abierto', [
            ('Cómo prolongar la prevención más allá de un año. A los 24 meses no se observó efecto.', 'E2 · %s · %s' % (
                r('Buntrock 2024'), p('bajoumbral'))),
            ('Qué tratamiento sirve para el trastorno de adaptación. La calidad de las pruebas es baja o muy baja.', 'E2 · %s · %s' % (
                r("O'Donnell 2018"), p('desmoralizacion'))),
            ('Qué plazo separa el duelo del trastorno. La CIE-11 pide seis meses y el DSM-5-TR, doce en adultos.', 'F · %s · %s' % (
                r('APA 2022', 'OMS 2026', 'Prigerson 2021'), p('prolongado'))),
            ('Si las benzodiacepinas aportan algo en la depresión menor. No hay ensayos frente a placebo.', 'E2 · %s · %s' % (
                r('Barbui 2011'), p('bajoumbral'))),
            ('Si tratar la desmoralización cambia el pronóstico médico. Se asocia a peor evolución, y falta demostrar que corregirla ayude.',
             'E2 · %s · %s' % (r('Tecuta 2015'), p('desmoralizacion')))])],
             'Resumen de las %s' % p('subumbral', 'doceanos', 'bajoumbral', 'desmoralizacion', 'prolongado'))
