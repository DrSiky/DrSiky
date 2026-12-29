"""Capítulo 6, depresión persistente: formas de curso, diez años, distimia subafectiva, fármacos y psicoterapia.

A texto completo: Garyfallos 1999, El-Mallakh 2011, Meister 2016, Blanco 2010, Machmutow 2019, Kocsis 2009. El resto se cita por su resumen."""
import math

from lienzo import (H, Hoja, cita, mezcla, partir, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG)
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 6  ·  DEPRESIÓN PERSISTENTE'
coma = lambda v, d=1: (('%%.%df' % d) % v).replace('.', ',')


def _curva(h, pts, col, g=2.4):
    from reportlab.lib.colors import Color
    k = h.c.beginPath()
    k.moveTo(pts[0][0], H - pts[0][1])
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        m = (xa + xb) / 2
        k.curveTo(m, H - ya, m, H - yb, xb, H - yb)
    h.c.setStrokeColor(Color(*col))
    h.c.setLineWidth(g)
    h.c.setDash()
    h.c.drawPath(k, fill=0, stroke=1)


def cronicas(c, n):
    s, w, bl, mu, ke, rh = (cita(x, n) for x in ('Schramm 2020', 'OMS 2026', 'Blanco 2010', 'Murphy 2012', 'Keller 1983', 'Rhebergen 2009'))
    h = Hoja(c, n, CAP, 'Cuatro maneras de no salir de la depresión',
             'El DSM-5 reunió bajo un solo nombre cursos distintos que duran dos años o más. La CIE-11 conserva la distimia y anota la persistencia '
             'como calificador.',
             'E · %s (NESARC, 43.093 personas, 2010; E4), %s (8.841 hogares de Australia, 2012; E4), %s (316 pacientes, 1983; E4), %s (400 '
             'personas, 2009; E4)  |  F · %s (CIE-11)  |  %s (revisión, 2020; E6)' % (bl, mu, ke, rh, w, s))
    h.panel(M0, T0, XF, T1, 'Formas de curso (esquema): profundidad de los síntomas a lo largo de los años')
    x0, x1 = 268, XF - 20
    F = [('Distimia pura', 'síntomas leves sin interrupción', VINO, [0, .28, .30, .26, .32, .28, .30, .27, .3, .28, .3], 1),
         ('Depresión doble', 'episodios mayores sobre distimia', VINO, [0, .28, .30, .28, .95, .92, .30, .28, .9, .32, .28], 1),
         ('Depresión mayor crónica', 'el episodio completo dura dos años o más', VINO, [0, .05, .9, .95, .9, .96, .92, .95, .9, .93, .9], 1),
         ('Recurrente sin recuperación', 'entre episodios quedan síntomas', VINO, [0, .02, .92, .9, .42, .45, .95, .9, .45, .42, .92], 1),
         ('Recurrente con recuperación', 'no es persistente: sirve de contraste', SALVIA, [0, .02, .92, .9, .02, .02, .02, .95, .9, .02, .02], 0)]
    t0, fh = 172, 80
    for i, (a, b, col, v, per) in enumerate(F):
        y = t0 + fh * i
        if i == 4:
            h.linea(M0 + 18, y - 3, XF - 18, y - 3, GRIS, 1, (4, 3))
        h.t(M0 + 18, y + 26, a, NEG, 12.6, col)
        h.parrafo(M0 + 18, y + 43, 200, b, REG, 11, 14.4, TINTA, 2)
        base, alto = y + 8, 58
        h.linea(x0, base, x1, base, HUMO, 1)
        umb = base + alto * .62
        h.linea(x0, umb, x1, umb, OCRE, 1, (3, 3))
        pts = [(x0 + (x1 - x0) * k / (len(v) - 1), base + alto * z) for k, z in enumerate(v)]
        _curva(h, pts, col, 2.8)
    h.t(x0, t0 + 2, 'ánimo habitual', REG, 9.6, GRIS)
    h.t(x1, t0 + 8 + 58 * .62 - 4, 'umbral de depresión mayor', MED, 9.6, OCRE, 'd')
    h.t(M0 + 18, T1 - 34, 'Esquema de los cursos que describen las clasificaciones; no representa datos de pacientes.', REG, 10.4, GRIS)
    h.t(M0 + 18, T1 - 16, 'Las cuatro primeras forman el trastorno depresivo persistente del DSM-5 (%s).' % s, REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Qué hace la CIE-11', 'Mantiene el trastorno distímico y lo excluye si en los dos primeros años hubo dos semanas con criterios de episodio. Si '
         'el episodio completo dura dos años, se califica como persistente (%s).' % w),
        ('Cuántos son', 'En Estados Unidos, el 3,1 % tuvo depresión mayor crónica alguna vez y el 0,9 % distimia (BL). En Australia, la depresión de dos '
         'años o más alcanzó al 4,6 %, casi un tercio de todos los depresivos (MU).'.replace('BL', bl).replace('MU', mu)),
        ('Se parecen mucho', 'Distimia y depresión mayor crónica comparten factores de riesgo y comorbilidad. Más de un tercio tiene además un trastorno '
         'de la personalidad. La distimia recibe menos tratamiento (%s).' % bl),
        ('La depresión doble', 'De 316 pacientes con depresión mayor, el 25 % arrastraba antes una depresión menor crónica (KE). En la población, su curso '
         'a tres años fue tan malo como el de la distimia sola (RH).'.replace('KE', ke).replace('RH', rh))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La duración separa mejor que el nombre. Las formas crónicas se parecen entre sí más que a la depresión '
         'episódica.'),
        ('Qué se discute', 'E6', 'Si fundirlas en una sola categoría aclara o esconde. Schramm y Klein proponen describir el curso y la gravedad como '
         'dimensiones (%s).' % s),
        ('Para la consulta', 'Orientación', 'Ante un episodio mayor se pregunta cómo estaba la persona dos años antes. Una distimia previa '
         'pasa inadvertida si solo se explora el episodio.')])
    be, ya = cita('Benazzi 1999', n), cita('Yang 2001', n)
    h.franja('Separar los subtipos', 'En 257 pacientes ambulatorios, las formas crónicas del DSM-IV solo difirieron entre sí en la comorbilidad (%s). En otros 344, la distimia se distinguió por su menor gravedad, implícita '
             'en su definición, y por una peor función (%s). Ninguno respaldó la división.' % (be, ya), 'Empírica · E4', '%s (1999; E4), %s (2001; E4)' % (be, ya))
    c.showPage()


def diezanos(c, n):
    k, r9, r12, na = (cita(x, n) for x in ('Klein 2006', 'Rhebergen 2009', 'Rhebergen 2012b', 'Nanni 2012'))
    h = Hoja(c, n, CAP, 'Diez años de distimia',
             'Tres de cada cuatro se recuperan, pero tardan más de cuatro años de mediana. De los recuperados, siete de cada diez vuelven a una '
             'depresión crónica.',
             'E · %s (97 pacientes con distimia de inicio temprano y 45 con depresión mayor no crónica, 2006; E4), %s (NEMESIS, 2009; E4), %s (NESDA, 804 '
             'pacientes, 2012; E4), %s (metaanálisis, 2012; E2)' % (k, r9, r12, na))
    h.panel(M0, T0, XF, T1, 'Qué cabe esperar de cien personas con distimia de inicio temprano')
    y0, y1 = 214, 494
    al = y1 - y0
    xa, xb, xc, wb = 150, 400, 640, 26
    pr, rc = .739, .714
    ye = y0 + al * pr
    yr = y0 + al * pr * rc
    h.caja(xa, y0, xa + wb, y1, CIRUELA)
    h.cinta(xa + wb, y0, ye, xb, y0, ye, SALVIA, .35)
    h.cinta(xa + wb, ye, y1, xb, ye + 26, y1 + 26, VINO, .35)
    h.caja(xb, y0, xb + wb, ye, SALVIA)
    h.caja(xb, ye + 26, xb + wb, y1 + 26, VINO)
    h.cinta(xb + wb, y0, yr, xc, y0, yr, OCRE, .4)
    h.cinta(xb + wb, yr, ye, xc, yr + 26, ye + 26, SALVIA, .4)
    h.caja(xc, y0, xc + wb, yr, OCRE)
    h.caja(xc, yr + 26, xc + wb, ye + 26, SALVIA)
    for x, s in ((xa, 'Al inicio'), (xb, 'Recuperación'), (xc, 'Después')):
        h.t(x + wb / 2, y0 - 24, s, NEG, 12, CIRUELA, 'c')
    h.t(xa - 12, (y0 + y1) / 2 - 4, '100', NEG, 26, CIRUELA, 'd')
    h.t(xa - 12, (y0 + y1) / 2 + 14, 'con distimia', MED, 11, TINTA, 'd')
    ym = (y0 + ye) / 2
    h.caja(xa + wb + 38, ym - 26, xb - 32, ym + 32, BLANCO, r=6)
    h.t((xa + wb + xb) / 2 + 3, ym - 3, '74 se recuperan', NEG, 15, SALVIA, 'c')
    h.t((xa + wb + xb) / 2 + 3, ym + 18, 'la mitad, antes de 52 meses', MED, 11, TINTA, 'c')
    h.t((xa + wb + xb) / 2 + 3, (ye + y1) / 2 + 18, '26 siguen igual', NEG, 14, VINO, 'c')
    ym = (y0 + yr) / 2
    h.caja(xb + wb + 20, ym - 26, xc - 18, ym + 32, BLANCO, r=6)
    h.t((xb + wb + xc) / 2 + 1, ym - 3, '53 recaen', NEG, 15, OCRE, 'c')
    h.t((xb + wb + xc) / 2 + 1, ym + 18, 'en depresión crónica', MED, 11, TINTA, 'c')
    h.t((xb + wb + xc) / 2 + 1, (yr + ye) / 2 + 17, '21 no recaen', NEG, 14, SALVIA, 'c')
    h.parrafo(M0 + 18, 546, XF - M0 - 36, 'Las cifras son estimaciones de supervivencia del estudio, 73,9 %% de recuperación y 71,4 %% de recaída entre los '
              'recuperados, aplicadas aquí a cien personas. No son recuentos. Las recaídas adoptaron formas distintas y no se limitaron a la distimia: hubo '
              'también depresión mayor crónica. La muestra procedía de consultas, y eso puede empeorar el pronóstico medio (%s).' % k,
              REG, 11.6, 16.4, TINTA, 5)
    h.columna(XT, T0, M1, T1, [
        ('Frente a la depresión episódica', 'Los distímicos mejoraron más despacio y estaban más deprimidos a los diez años que quienes empezaron con '
         'depresión mayor no crónica (%s). La paradoja es que su cuadro se llamaba leve.' % k),
        ('Lo que cambia y lo que no', 'Una misma persona pasó por distintas formas crónicas. La frontera entre lo crónico y lo episódico, en '
         'cambio, se mantuvo bastante estable (%s).' % k),
        ('Un contrapunto', 'En NESDA, más de la mitad de los casos de distimia o depresión doble siguió a dos años un curso favorable. Edad mayor, '
         'inicio temprano y poca extraversión anunciaron el peor (%s).' % r12),
        ('Qué lo empeora', 'El neuroticismo y el mal funcionamiento (R9). El maltrato en la infancia duplica la probabilidad de depresión recurrente o '
         'persistente: OR 2,27, con IC 95 % de 1,80 a 2,87 (NA).'.replace('R9', r9).replace('NA', na))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La distimia de inicio temprano es leve en cada momento y grave en el tiempo. Recuperarse no equivale a dejar '
         'atrás la cronicidad.'),
        ('Qué no demuestra', 'Límite', 'Que toda distimia evolucione así. Son 97 pacientes de consulta con inicio temprano, y los estudios más amplios '
         'dan un curso más variado.'),
        ('Para la consulta', 'Orientación', 'Una mejoría de semanas no basta para dar el alta. Conviene pactar revisiones durante años y acordar qué '
         'señales anuncian la recaída.')])
    fr = tuple(cita(x, n) for x in ('Klein 2016',))
    h.franja('Un salto y no una pendiente', 'En 127 pacientes seguidos diez años, a partir de cierto grado de cronicidad durante los primeros treinta meses, más tiempo deprimido anunciaba peor evolución. Por debajo de ese punto no guardaba relación con ella ({0}).'.format(*fr),
             'Empírica · E4', '{0} (127 pacientes, 2016; E4)'.format(*fr))
    c.showPage()


def subafectiva(c, n):
    a0, a3, an, k5, ga = (cita(x, n) for x in ('Akiskal 1980', 'Akiskal 1983', 'Anderson 1996', 'Klein 1995', 'Garyfallos 1999'))
    h = Hoja(c, n, CAP, 'Distimia subafectiva: ¿carácter o enfermedad del ánimo?',
             'Akiskal separó una distimia emparentada con la depresión mayor de otra nacida del carácter. Trece años después, la prueba dio un apoyo '
             'parcial.',
             'H · %s (1980) y %s (1983), E6 y E4  |  E · %s (97 pacientes, 1996; E4), %s (estudio de familias, 1995; E4), %s (364 pacientes, 1999; E4)' %
             (a0, a3, an, k5, ga))
    h.panel(M0, T0, XF, T1, 'La propuesta de 1983')

    def nodo(x, y, w, tit, sub, col, alto=46):
        h.caja(x, y, x + w, y + alto, mezcla(col, .16), col, 1.1, r=7)
        h.t(x + w / 2, y + 19, tit, NEG, 11.6, col, 'c')
        h.t(x + w / 2, y + 35, sub, REG, 10.2, TINTA, 'c')

    nodo(M0 + 236, 172, 252, 'Depresión crónica de baja intensidad', 'dos años o más', CIRUELA)
    ys = 252
    N3 = [(M0 + 18, 206, 'Inicio tardío', 'residuo de una depresión mayor', GRIS), (M0 + 242, 232, 'Disforia secundaria',
                                                                            'neurosis o enfermedad médica', GRIS),
          (M0 + 492, 214, 'Inicio temprano', 'depresión del carácter', CIRUELA)]
    mx = M0 + 362
    h.linea(mx, 218, mx, 234, HUMO, 1.4)
    h.linea(M0 + 121, 234, M0 + 599, 234, HUMO, 1.4)
    for x, w, a, b, col in N3:
        h.linea(x + w / 2, 234, x + w / 2, ys, HUMO, 1.4)
        nodo(x, ys, w, a, b, col)
    h.linea(M0 + 599, 298, M0 + 599, 312, HUMO, 1.4)
    h.linea(M0 + 262, 312, M0 + 599, 312, HUMO, 1.4)
    for x, w, a, b, col in [(M0 + 146, 232, 'Distimia subafectiva', 'forma atenuada de enfermedad afectiva', VINO),
                            (M0 + 474, 232, 'Espectro del carácter', 'trastorno de la personalidad', OCRE)]:
        h.linea(x + w / 2, 312, x + w / 2, 326, HUMO, 1.4)
        nodo(x, 326, w, a, b, col)
    t = 400
    h.linea(M0 + 18, t - 12, XF - 18, t - 12)
    h.t(M0 + 18, t + 8, 'La prueba de 1996: 41 subafectivos y 56 del espectro del carácter', NEG, 13, CIRUELA)
    T = [('Más depresión mayor y síntomas depresivos en los subafectivos', 1), ('Más rasgos depresivos de personalidad y de pensamiento', 1),
         ('Más alcoholismo en las familias del espectro del carácter', 1), ('Más mujeres en el espectro del carácter', 0),
         ('Más personalidades inestables en el espectro del carácter', 0), ('Más enfermedad afectiva en las familias de los subafectivos', 0),
         ('Infancia más adversa en el espectro del carácter', 0)]
    for i, (s, ok) in enumerate(T):
        y = t + 26 + i * 27
        if i % 2 == 0:
            h.caja(M0 + 10, y - 10, XF - 10, y + 16, mezcla(HUMO, .10))
        h.t(M0 + 24, y + 7, s, REG, 11.8, TINTA)
        col = SALVIA if ok else VINO
        h.punto(XF - 158, y + 3, 5.5, col if ok else BLANCO, col, 1.6)
        h.t(XF - 146, y + 7, 'se confirmó' if ok else 'no hubo diferencia', NEG, 11, col)
    h.columna(XT, T0, M1, T1, [
        ('Qué observó en 1980', 'Los subafectivos tenían la latencia REM acortada, episodios mayores superpuestos y buena respuesta a los tricíclicos o al '
         'litio. Los otros, más alcohol y drogas y peor desenlace (%s).' % a0),
        ('Por qué importó', 'Hasta entonces la depresión larga se atribuía a la neurosis y se enviaba a psicoterapia. La propuesta la acercó a la '
         'enfermedad afectiva y al fármaco (%s).' % a3),
        ('Qué dicen las familias', 'Entre los parientes de distímicos hay más depresión mayor que en los controles, y más distimia que entre los '
         'parientes de deprimidos episódicos. Está unida a la depresión y tiene algo propio (%s).' % k5),
        ('La personalidad', 'Tenía algún trastorno de la personalidad el 70 %% de los distímicos y el 41 %% de los deprimidos mayores; el límite, el 28 y el 6 %%. '
         'Con inicio temprano fue el 83 %%, y con inicio tardío, el 54 %% (%s). No aclara cuál fue primero.' % ga)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La distimia pertenece a la familia de la depresión mayor. La división de Akiskal acierta en la clínica y '
         'falla en la familia y la infancia.'),
        ('Qué se discute', 'E4 y E6', 'Si existe un límite entre temperamento, personalidad y distimia. La clasificación de 1983 no se incorporó a los '
         'manuales.'),
        ('Para la consulta', 'Orientación', 'Que alguien diga «siempre he sido así» no prueba que sea carácter. Merece un ensayo terapéutico y '
         'preguntar por hipomanía y por la familia.')])
    a4 = cita('Akiskal 1994', n)
    h.franja('El balance de 1994', 'Akiskal defendió que la distimia es un trastorno subafectivo que precede a los episodios mayores, a menudo en más de una década. Se apoyaba en la carga familiar, en alteraciones del sueño y '
             'del eje tiroideo parecidas a las de la depresión mayor y en la respuesta a todas las clases de antidepresivos (%s).' % a4, 'Experto · E6', '%s (revisión, 1994; E6)' % a4)
    c.showPage()


RED = [('Moclobemida', 6.98), ('Acetil-L-carnitina', 5.67), ('Amisulprida', 5.63), ('Imipramina', 4.53), ('Sertralina', 4.47), ('Paroxetina', 3.79),
       ('Fluoxetina', 2.94), ('Ritanserina', 2.35)]


def cronicofarmaco(c, n):
    kr, le, vw, me, ma, my, em = (cita(x, n) for x in ('Kriston 2014', 'Levkovitz 2011', 'von Wolff 2013', 'Meister 2016', 'Machmutow 2019',
                                                       'May 2020', 'El-Mallakh 2011'))
    h = Hoja(c, n, CAP, 'El antidepresivo funciona en la distimia',
             'Lejos de ser una tristeza de carácter inmune al fármaco, la distimia muestra una ventaja sobre el placebo mayor que la depresión mayor.',
             'E · %s (metaanálisis en red, 45 ensayos, 2014; E2), %s (194 ensayos, 2011; E2), %s (20 ensayos, 2013; E2), %s (seguridad, 2016; E2), %s '
             '(Cochrane, 2019; E2), %s (2020; E2)  |  H · %s (2011; E6)' % (kr, le, vw, me, ma, my, em))
    h.panel(M0, T0, XF, T1, 'Respuesta frente a placebo en la depresión persistente (OR del metaanálisis en red)')
    la, lb = math.log(1), math.log(8)
    x0, an = 220, 500
    X = lambda v: x0 + an * (math.log(v) - la) / (lb - la)
    t0, fh = 186, 25
    fin = t0 + fh * 8 - 8
    for q in (1, 2, 4, 8):
        h.linea(X(q), t0 - 12, X(q), fin, GRIS if q == 1 else mezcla(HUMO, .5), 1.1 if q == 1 else .7)
        h.t(X(q), fin + 14, '%d' % q, REG, 9.8, GRIS, 'c')
    for i, (nom, v) in enumerate(RED):
        y = t0 + fh * i
        col = VINO if nom in ('Imipramina', 'Moclobemida') else AZUL if nom in ('Sertralina', 'Paroxetina', 'Fluoxetina') else OCRE
        h.t(x0 - 14, y + 4, nom, MED, 11.6, TINTA, 'd')
        h.linea(X(1), y, X(v), y, mezcla(col, .45), 3)
        h.punto(X(v), y, 7, col)
        h.t(X(v) - 13 if v > 6 else X(v) + 13, y - 6 if v > 6 else y + 5, coma(v, 2), NEG, 11.6, col, 'd' if v > 6 else 'i')
    h.parrafo(M0 + 18, fin + 34, XF - M0 - 36, 'Azul, serotoninérgicos; vino, tricíclico e inhibidor de la monoaminooxidasa; ocre, otros. Todos superaron al '
              'placebo; el resumen no publica los intervalos. El orden no es una clasificación: solo moclobemida y amisulprida superaron a la fluoxetina en '
              'comparación por pares.', REG, 10.6, 14.2, GRIS, 3)
    t = fin + 92
    h.linea(M0 + 18, t - 16, XF - 18, t - 16)
    for j, (tit, F, nota) in enumerate([
            ('Respuesta con placebo', [('Distimia', 29.9, VINO), ('Depresión mayor', 37.9, GRIS)],
             'Con distimia, el riesgo relativo de responder al fármaco fue de 1,75 (1,49–2,04).'),
            ('Recaída durante la continuación', [('Antidepresivo', 13.9, SALVIA), ('Placebo', 33.8, VINO)],
             'RR 0,41 (0,21–0,79). La diferencia se pierde al contar solo los ensayos con bajo riesgo de sesgo.')]):
        x = M0 + 18 + j * 364
        h.t(x, t + 5, tit, NEG, 12.4, CIRUELA)
        Y = lambda v: x + 104 + 190 * v / 40
        for i, (nom, v, col) in enumerate(F):
            y = t + 30 + i * 27
            h.t(x + 94, y + 4, nom, MED, 11, TINTA, 'd')
            h.linea(Y(0), y, Y(v), y, mezcla(col, .5), 3)
            h.punto(Y(v), y, 7, col)
            h.t(Y(v) + 13, y + 5, coma(v) + ' %', NEG, 12, col)
        h.linea(Y(0), t + 18, Y(0), t + 70, HUMO)
        h.parrafo(x, t + 92, 334, nota, REG, 10.8, 14.4, TINTA, 3)
    if t + 122 > T1:
        h.aviso('cronicofarmaco baja hasta %.0f' % (t + 122))
    h.columna(XT, T0, M1, T1, [
        ('Por qué la ventaja es mayor', 'En la distimia se responde menos al placebo, y eso agranda la distancia con el fármaco (%s). Lo '
         'crónico cambia poco por sí solo.' % le),
        ('Qué clase elegir', 'Serotoninérgicos y tricíclicos respondieron igual, con menos abandonos en los primeros (%s). Los tricíclicos y los duales dan '
         'más efectos adversos; la amisulprida, aumento de peso y alteraciones endocrinas (%s).' % (vw, me)),
        ('La depresión doble', 'Cuantos más pacientes con depresión doble tenía una muestra, menor fue la mejoría con el fármaco (%s). Es una '
         'comparación entre estudios, no entre personas.' % my),
        ('Una hipótesis incómoda', 'El-Mallakh propone que el uso prolongado del antidepresivo puede cronificar la depresión en algunos pacientes, y la llama '
         'disforia tardía. Pide ensayos de retirada para probarla (%s).' % em)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2', 'Los antidepresivos superan al placebo en la depresión persistente a corto plazo, sin una clase claramente mejor '
         'en eficacia.'),
        ('Qué no demuestra', 'Límite', 'Que protejan durante años. La revisión Cochrane reunió diez estudios de continuación y consideró incierta la '
         'conclusión (%s).' % ma),
        ('Para la consulta', 'Orientación', 'Una distimia sin tratar no se da por carácter hasta haber probado un fármaco a dosis y tiempo suficientes. Si '
         'no aporta nada, también hay que saber retirarlo.')])
    c.showPage()


def cbasp(c, n):
    ke, ko, s7, s9, fu, ne, go, ya = (cita(x, n) for x in ('Keller 2000', 'Kocsis 2009', 'Schramm 2017', 'Schramm 2019', 'Furukawa 2018',
                                                           'Nemeroff 2003', 'Goerigk 2024', 'Yasinski 2026'))
    h = Hoja(c, n, CAP, 'La psicoterapia de la cronicidad: entusiasmo y réplica',
             'El sistema de análisis cognitivo-conductual, CBASP, brilló con el fármaco en el año 2000. En los ensayos siguientes su ventaja fue menor, '
             'pasajera o nula.',
             'E · %s (681 pacientes, 2000; E3), %s (REVAMP, 2009; E3), %s y %s (268 pacientes, 2017 y 2019; E3), %s (metaanálisis en red con datos '
             'individuales, 2018; E2), %s (2003; E4), %s (2024; E4), %s (2026; E4)' % (ke, ko, s7, s9, fu, ne, go, ya))
    h.panel(M0, T0, XF, T1, 'Tres ensayos en depresión crónica')
    x0, an = 318, 370
    X = lambda v: x0 + an * v / 80
    B = [('2000', 'Respuesta a las 12 semanas', '681 pacientes', [('CBASP y nefazodona', 73, VINO), ('CBASP', 48, OCRE), ('Nefazodona', 48, AZUL)],
          'La combinación gana'),
         ('2009', 'Remisión a las 12 semanas', '491 no remitidos', [('Fármaco y CBASP, apoyo o nada', 15, GRIS)], 'Sin diferencias'),
         ('2017', 'Respuesta a las 20 semanas', '268 sin medicación', [('CBASP', 38.7, OCRE), ('Psicoterapia de apoyo', 24.3, GRIS)], 'CBASP gana'),
         ('2019', 'Remisión a los dos años', 'los mismos 268', [('CBASP', 40.2, OCRE), ('Psicoterapia de apoyo', 33, GRIS)], 'Ventaja perdida')]
    y = 184
    for q in range(0, 81, 20):
        h.linea(X(q), 170, X(q), 508, GRIS if q == 0 else mezcla(HUMO, .5), .8)
        h.t(X(q), 522, '%d %%' % q, REG, 9.8, GRIS, 'c')
    for i, (an_, a, b, F, res) in enumerate(B):
        ya0 = y
        h.t(M0 + 18, y + 8, an_, NEG, 17, CIRUELA)
        h.t(M0 + 18, y + 25, res, NEG, 10.6, {0: VINO, 2: OCRE}.get(i, GRIS))
        for nom, v, col in F:
            yy = y + 4
            h.t(x0 - 12, yy + 4, nom, MED, 10.8, TINTA, 'd')
            h.linea(X(0), yy, X(v), yy, mezcla(col, .5), 3)
            h.punto(X(v), yy, 7, col)
            h.t(X(v) + 13, yy + 5, (coma(v) if v % 1 else '%d' % v) + ' %', NEG, 12, col)
            y += 23
        y = max(y, ya0 + 32)
        h.t(M0 + 18, y + 9, a + '  ·  ' + b, REG, 10.4, GRIS)
        y += 18
        if i < 3:
            h.linea(M0 + 18, y, XF - 18, y)
            y += 16
    if y > 510:
        h.aviso('cbasp: filas hasta %.0f' % y)
    h.parrafo(M0 + 18, 548, XF - M0 - 36, 'Los porcentajes no se comparan entre ensayos: cambian el desenlace, la duración y el tipo de paciente. En 2009 se '
              'añadió psicoterapia a quien no había remitido con doce semanas de fármaco, y el 15 % es la remisión global de los tres grupos. En los dos años '
              'siguientes, el 62,8 % volvió a tener un episodio, sin diferencias entre ellos (YA).'.replace('YA', ya), REG, 11.4, 15.8, TINTA, 5)
    h.columna(XT, T0, M1, T1, [
        ('Qué es CBASP', 'McCullough la diseñó para la depresión crónica. Trabaja sobre las consecuencias de la conducta en los demás, y usa la relación con el '
         'terapeuta como material. Es la única psicoterapia hecha a medida de esta forma (%s).' % fu),
        ('La combinación', 'Con datos individuales de tres ensayos y 1.036 pacientes, combinar superó a cada tratamiento por separado. Fármaco y CBASP '
         'quedaron a la par (%s).' % fu),
        ('El trauma como clave', 'En quienes sufrieron trauma temprano, la psicoterapia superó al fármaco (%s). Un análisis de 2024 sitúa la ventaja de CBASP '
         'en quienes padecieron sobre todo negligencia emocional (%s).' % (ne, go)),
        ('Qué significa', 'Ambos son análisis posteriores al ensayo. Orientan la elección y no la dictan: el trauma se pregunta por su valor clínico, no '
         'para repartir tratamientos.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2 y E3', 'Combinar fármaco y psicoterapia desde el principio es mejor que uno solo. CBASP aventaja a la terapia de apoyo '
         'en el primer año.'),
        ('Qué no demuestra', 'Límite', 'Que añadirla después de fracasar el fármaco sirva. REVAMP no lo confirmó, quizá porque la '
         'dosis de psicoterapia fue breve.'),
        ('Para la consulta', 'Orientación', 'En la depresión crónica se ofrecen ambos tratamientos desde el inicio, sobre todo si hubo maltrato. La '
         'psicoterapia necesita continuidad después de la mejoría.')])
    c.showPage()


def sintesis6(c, n):
    r = _r(n)
    sintesis(c, n, CAP + '  ·  SÍNTESIS', 'Depresión persistente: leve por día, grave por años',
             'La duración ordena estas formas mejor que sus nombres. Responden al tratamiento más de lo que su fama sugiere y recaen más de lo que se '
             'espera.',
             'La cronicidad es un dato de primer orden, y no un adjetivo. Obliga a preguntar por los años anteriores al episodio, a tratar con fármaco y '
             'psicoterapia desde el inicio y a seguir a la persona cuando ya está bien.', [
        ('Establecido', [
            ('Una depresión de dos años o más afecta a entre el 3 y el 5 % de la población a lo largo de la vida.', 'Empírica · E4 · %s · %s' % (
                r('Blanco 2010', 'Murphy 2012'), p('cronicas'))),
            ('La distimia de inicio temprano se recupera en el 73,9 %, con una mediana de 52 meses, y recae en el 71,4 % de los recuperados.',
             'Empírica · E4 · %s · %s' % (r('Klein 2006'), p('diezanos'))),
            ('La distimia y la depresión mayor se agrupan en las mismas familias.', 'Empírica · E4 · %s · %s' % (r('Klein 1995'), p('subafectiva'))),
            ('Los antidepresivos superan al placebo en la distimia, con un riesgo relativo de 1,75.', 'Respaldada por ensayo · E2 · %s · %s' % (
                r('Levkovitz 2011'), p('cronicofarmaco'))),
            ('Fármaco y CBASP combinados superan a cada uno por separado cuando se inician juntos.', 'Respaldada por ensayo · E2 · %s · %s' % (
                r('Furukawa 2018', 'Keller 2000'), p('cbasp'))),
            ('El maltrato en la infancia duplica la probabilidad de una depresión recurrente o persistente.', 'Empírica · E2 · %s · %s' % (
                r('Nanni 2012'), p('diezanos')))]),
        ('En discusión', [
            ('Si el DSM-5 acertó al fundir distimia y depresión mayor crónica. Comparten riesgos y curso, pero la CIE-11 las mantiene separadas.',
             'E4 y E6 · %s · %s' % (r('Schramm 2020', 'Rhebergen 2009'), p('cronicas'))),
            ('Si vale la división entre distimia subafectiva y espectro del carácter. Se confirmó en la clínica y no en la familia.',
             'E4 · %s · %s' % (r('Akiskal 1983', 'Anderson 1996'), p('subafectiva'))),
            ('Si CBASP aporta algo específico. Aventajó a la terapia de apoyo a corto plazo y perdió la ventaja a los dos años.',
             'E3 · %s · %s' % (r('Schramm 2017', 'Schramm 2019'), p('cbasp'))),
            ('Si la mitad de los casos evoluciona bien. NESDA lo sugiere a dos años; el seguimiento de diez años, no.',
             'E4 · %s frente a %s · %s' % (r('Rhebergen 2012b'), r('Klein 2006'), p('diezanos'))),
            ('Si la depresión doble responde peor al fármaco. Lo sugiere una comparación entre estudios.', 'E2 · %s · %s' % (
                r('May 2020'), p('cronicofarmaco')))]),
        ('Abierto', [
            ('Cuánto debe durar el antidepresivo. La ventaja sobre el placebo desaparece en los ensayos con bajo riesgo de sesgo.',
             'E2 · %s · %s' % (r('Machmutow 2019'), p('cronicofarmaco'))),
            ('Si el uso prolongado puede cronificar a algunos pacientes. Es una hipótesis sin ensayo que la pruebe.',
             'Hipótesis · E6 · %s · %s' % (r('El-Mallakh 2011'), p('cronicofarmaco'))),
            ('Si el maltrato infantil debe guiar la elección del tratamiento. Los datos son análisis posteriores.',
             'E4 · %s · %s' % (r('Nemeroff 2003', 'Goerigk 2024'), p('cbasp'))),
            ('Qué hacer cuando fracasa el primer tratamiento. Añadir psicoterapia breve no aumentó la remisión.', 'Respaldada por ensayo · E3 · %s · %s' % (
                r('Kocsis 2009'), p('cbasp'))),
            ('Qué fue primero cuando coinciden distimia de inicio temprano y trastorno de la personalidad.', 'E4 · %s · %s' % (
                r('Garyfallos 1999'), p('subafectiva')))])],
             'Resumen de las %s' % p('cronicas', 'diezanos', 'subafectiva', 'cronicofarmaco', 'cbasp'))
