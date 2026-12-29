"""Capítulo 13, de los genes al acontecimiento: herencia, gen candidato, genoma, acontecimientos, maltrato, serotonina, biotipos e imagen.

A texto completo: Risch 2009, Karg 2011, Border 2019, Kendler 2018b, Drysdale 2017, Tozzi 2024, Moncrieff 2023, Jauhar 2023 y Nelson 2017. Del resto solo se usa el resumen. Las cifras de
Ruhé 2007 y de Culverhouse 2018 por análisis proceden de la tabla de Moncrieff 2023."""
import math
from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO, REG, MED, NEG)
from laminas_reproductiva import _bosque, coma
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 13  ·  DE LOS GENES AL ACONTECIMIENTO'


def herencia(c, n):
    s0, k6, k8, cai = (cita(x, n) for x in ('Sullivan 2000', 'Kendler 2006', 'Kendler 2018b', 'Cai 2020'))
    h = Hoja(c, n, CAP, 'Un tercio es herencia, y la crianza también transmite',
             'Los gemelos sitúan la heredabilidad cerca del 37 %, muy por debajo de la bipolar. Entre padres e hijos, genes y crianza pesan lo mismo.',
             'E · %s (cinco estudios familiares y cinco de gemelos, 2000; E2), %s (42.161 gemelos suecos, 2006; E4), %s (2,27 millones de hijos en cinco tipos de familia, 2018; E4), %s '
             '(definición de caso, 2020; E4)' % (s0, k6, k8, cai))
    h.panel(M0, T0, XF, T1, 'De dónde sale la variación del riesgo en los gemelos (%s)' % s0)
    x0, an = M0 + 18, XF - M0 - 36
    h.caja(x0, 186, x0 + an * .37, 246, VINO, r=4)
    h.caja(x0 + an * .37 + 3, 186, x0 + an, 246, mezcla(OCRE, .8), r=4)
    h.t(x0 + 16, 213, 'Genes: 37 %', NEG, 16, BLANCO)
    h.t(x0 + 16, 232, 'IC 95 %: 31 a 42', REG, 11, BLANCO)
    h.t(x0 + an * .37 + 18, 213, 'Ambiente propio de cada gemelo: 63 %', NEG, 16, BLANCO)
    h.t(x0 + an * .37 + 18, 232, 'IC 95 %: 58 a 67. Incluye el error de medida.', REG, 11, BLANCO)
    h.t(x0, 268, 'Ambiente compartido: 0 % (IC 95 %: 0 a 5). Crecer juntos no hizo más parecidos a los gemelos.', MED, 11.2, TINTA)
    h.linea(x0, 286, XF - 18, 286)
    h.t(x0, 308, 'La herencia pesa más en las mujeres (%s)' % k6, NEG, 12.4, CIRUELA)
    for i, (s, v, col) in enumerate([('Mujeres', 42, VINO), ('Hombres', 29, AZUL)]):
        y = 334 + i * 32
        h.t(150, y + 4, s, MED, 11.6, TINTA, 'd')
        h.caja(162, y - 11, 162 + v * 9, y + 11, mezcla(col, .85), r=3)
        h.t(162 + v * 9 + 10, y + 5, '%d %%' % v, NEG, 13, col)
    h.linea(x0, 392, XF - 18, 392)
    h.t(x0, 414, 'Padres e hijos: correlación según lo que comparten (%s)' % k8, NEG, 12.4, CIRUELA)
    for i, (a, b, v, ic, col) in enumerate([('Genes y crianza', 'familia intacta', .17, '0,16 a 0,17', CIRUELA), ('Solo genes', 'padre biológico con quien no se ha vivido', .08, '0,06 a 0,09', VINO),
                                            ('Solo crianza', 'padre adoptivo o padrastro', .08, '0,07 a 0,09', OCRE)]):
        y = 444 + i * 44
        h.t(292, y + 1, a, MED, 11.8, TINTA, 'd')
        h.t(292, y + 15, b, REG, 10.2, GRIS, 'd')
        h.caja(304, y - 11, 304 + v * 1500, y + 13, mezcla(col, .85), r=3)
        h.t(304 + v * 1500 + 10, y + 6, coma(v, 2), NEG, 13.4, col)
        h.t(304 + v * 1500 + 48, y + 6, '(%s)' % ic, REG, 10.6, GRIS)
    h.parrafo(x0, 582, an, 'Los dos efectos se sumaron: el hijo adoptado con un padre biológico y otro adoptivo deprimidos acumuló ambos riesgos. El registro solo cuenta la depresión '
              'tratada.', REG, 11, 15, GRIS, 2)
    h.columna(XT, T0, M1, T1, [
        ('El familiar enfermo', 'Tener un familiar de primer grado con depresión mayor multiplica por 2,84 la posibilidad de tenerla (IC 95 %%: 2,31 a 3,49) (%s).' % s0),
        ('La recurrencia es la pista', 'En los estudios familiares, el dato que mejor anunciaba más casos en la familia fue la depresión recurrente (%s).' % s0),
        ('Mitad y mitad', 'Los gemelos dicen que la familia compartida no cuenta, y las adopciones, que la crianza sí. Miden cosas distintas: parecido entre hermanos y parecido '
         'entre generaciones (%s).' % k8),
        ('No depende de la época', 'Las proporciones no cambiaron entre los nacidos en 1900 y en 1958 (%s).' % k6),
        ('Ni una cifra fija', 'La heredabilidad medida en el genoma cambia con la definición de caso (%s; Atlas clínico-geométrico, p. 536). La del bipolar está en su p. 516.' % cai)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'La depresión mayor es moderadamente hereditaria. La crianza por un padre deprimido añade riesgo sin compartir genes.'),
        ('Qué no demuestra', 'Límite', 'Que un 37 % de la depresión de una persona sea genética. La heredabilidad describe diferencias en una población.'),
        ('Para la consulta', 'Orientación', 'Se pregunta por depresión, manía y suicidio en la familia, y también por quién crio al paciente. Tratar a un padre deprimido protege quizá '
         'a su hijo.')])
    fr = tuple(cita(x, n) for x in ('Peyrot 2018', 'Choi 2020'))
    h.franja('Genes y vida se suman', 'El riesgo poligénico y el maltrato infantil aumentaron la depresión por separado, sin interacción, en 5.765 personas ({0}). En 7.968, quien hacía más actividad física enfermó menos en todos los niveles de riesgo genético ({1}).'.format(*fr),
             'Empírica · E2 y E4', '{0} (9 cohortes, 2018; E2), {1} (2020; E4)'.format(*fr))
    c.showPage()


def candidato(c, n):
    ca, ri, ka, cu, bo, mo = (cita(x, n) for x in ('Caspi 2003', 'Risch 2009', 'Karg 2011', 'Culverhouse 2018', 'Border 2019', 'Moncrieff 2023'))
    h = Hoja(c, n, CAP, 'El gen candidato: quince años de una idea que no se sostuvo',
             'En 2003 se anunció que un gen del transportador de serotonina volvía vulnerable al estrés. Las muestras grandes confirmaron el estrés y no el gen.',
             'E · %s (Dunedin, 2003; E4), %s (14 estudios, 14.250 personas, 2009; E2), %s (54 estudios, 40.749, 2011; E2), %s (31 muestras, 38.802, 2018; E2), %s (18 genes, hasta 443.264, '
             '2019; E4), %s (revisión de revisiones, 2023; E2)' % (ca, ri, ka, cu, bo, mo))
    h.panel(M0, T0, XF, T1, 'Alelo corto de 5-HTTLPR y depresión (OR; 1 = ningún efecto)')
    _bosque(h, 300, 280, 196, 33, [
        ('Acontecimientos vitales', '%s, por acontecimiento' % ri, 1.41, 1.25, 1.57, SALVIA),
        ('El gen, por sí solo', ri, 1.05, .98, 1.13, VINO),
        ('El gen, por sí solo', cu, 1.00, .95, 1.05, VINO),
        ('El gen multiplicado por el estrés', ri, 1.01, .94, 1.10, CIRUELA),
        ('El gen multiplicado por el estrés', cu, 1.05, .91, 1.21, CIRUELA)], .8, 1.7, (.8, 1, 1.5), 1)
    h.linea(M0 + 18, 384, XF - 18, 384)
    h.t(M0 + 18, 405, 'Cómo cambió la respuesta al crecer la muestra', NEG, 12.4, CIRUELA)
    pasos = [('2003', '847', 'personas', 'El alelo corto agrava el efecto del estrés.', ca, OCRE), ('2009', '14.250', 'personas', 'No hay interacción.', ri, VINO),
             ('2011', '40.749', 'personas', 'Sí la hay, con otro método y otros estreses.', ka, OCRE), ('2018', '38.802', 'personas', 'No la hay, con un mismo análisis en 31 muestras.', cu, VINO),
             ('2019', '443.264', 'como máximo', 'Ningún gen candidato supera al azar.', bo, VINO)]
    w = (XF - M0 - 36) / 5
    h.linea(M0 + 18 + w / 2, 430, XF - 18 - w / 2, 430, mezcla(CIRUELA, .4), 2.4)
    for i, (a, num, u, s, k, col) in enumerate(pasos):
        x = M0 + 18 + i * w
        h.punto(x + w / 2, 430, 8, col)
        h.t(x + w / 2, 456, a, NEG, 14, col, 'c')
        h.t(x + w / 2, 475, num, NEG, 12.8, TINTA, 'c')
        h.t(x + w / 2, 489, u, REG, 10, GRIS, 'c')
        h.parrafo(x + 8, 510, w - 16, s, REG, 11.2, 15.2, TINTA, 4)
        h.t(x + 8, 572, k, REG, 10, GRIS)
    h.punto(M0 + 26, 603, 6, OCRE)
    h.t(M0 + 38, 607, 'a favor', REG, 10.6, GRIS)
    h.punto(M0 + 96, 603, 6, VINO)
    h.t(M0 + 108, 607, 'en contra', REG, 10.6, GRIS)
    h.t(M0 + 178, 607, 'Las muestras de los metaanálisis se solapan en parte.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('La idea', 'Era elegante: el gen no enferma, vuelve sensible. Explicaba por qué el mismo golpe deprime a unos y a otros no (%s).' % ca),
        ('Por qué fallaron tantos', 'Un efecto genético típico, con OR de 1,04, exige unas 34.100 personas. La mediana de los estudios de gen y ambiente fue de 345, y el 65 %% declaró hallazgos '
         'positivos (%s).' % bo),
        ('Lo que sí replicó', 'El trauma infantil multiplicó por 1,66 la posibilidad de depresión en la misma muestra que descartó los genes (%s).' % bo),
        ('Los defensores', 'El metaanálisis favorable combinó probabilidades y no magnitudes. La señal era clara en el maltrato y marginal en los acontecimientos (p de 0,033) (%s).' % ka),
        ('Un gen, quizá', 'De los 18, solo DRD2 mostró asociación, en una de las dos bases (%s). La revisión de 2023 tampoco respalda el transportador (%s).' % (bo, mo))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2 y E4', 'Los acontecimientos aumentan el riesgo. El alelo corto no lo hace, ni solo ni junto al estrés, de forma generalizable.'),
        ('Qué no demuestra', 'Límite', 'Que genes y ambiente no interactúen. Descarta esta variante y las demás candidatas clásicas, con los tamaños de efecto que se les atribuían.'),
        ('Para la consulta', 'Orientación', 'Una prueba de 5-HTTLPR no informa del riesgo de depresión. Una pregunta sobre maltrato en la infancia, sí.')])
    c.showPage()


def genoma(c, n):
    wr, ho, al, pg, me, cai = (cita(x, n) for x in ('Wray 2018', 'Howard 2019', 'Als 2023', 'PGC 2025', 'Meng 2024', 'Cai 2020'))
    h = Hoja(c, n, CAP, 'Del gen al genoma: 635 regiones y un 5,8 % del riesgo',
             'Cada ampliación de la muestra añadió regiones asociadas. Todas tienen un efecto mínimo, y la suma aún predice poco en una persona.',
             'E · %s (135.458 casos, 2018; E4), %s (246.363, 2019; E4), %s (371.184, 2023; E4), %s (688.808, 29 países, 2025; E4), %s (varias ascendencias, 2024; E4), %s '
             '(2020; E4)' % (wr, ho, al, pg, me, cai))
    h.panel(M0, T0, XF, T1, 'Regiones del genoma asociadas a la depresión según el número de casos')
    x0, x1, ya, yb = 100, 730, 186, 470
    X = lambda v: x0 + (x1 - x0) * v / 750
    Y = lambda v: yb - (yb - ya) * v / 700
    for q in (0, 200, 400, 600):
        h.linea(x0, Y(q), x1, Y(q), GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(x0 - 10, Y(q) + 4, str(q), REG, 10.4, GRIS, 'd')
    for q in (0, 200, 400, 600):
        h.t(X(q), yb + 18, '%d.000' % q if q else '0', REG, 10.4, GRIS, 'c')
    h.t(x1, yb + 36, 'casos incluidos en el análisis', REG, 10.4, GRIS, 'd')
    dat = [('2018', wr, 135.458, 44, 1), ('2019', ho, 246.363, 102, 1), ('2023', al, 371.184, 243, 1), ('2025', pg, 688.808, 635, -1)]
    for a, b in zip(dat, dat[1:]):
        h.linea(X(a[2]), Y(a[3]), X(b[2]), Y(b[3]), mezcla(VINO, .5), 2.6)
    for a, k, u, v, sg in dat:
        h.punto(X(u), Y(v), 9, CIRUELA if v == 635 else VINO)
        if sg > 0:
            h.t(X(u) - 14, Y(v) - 18, '%d' % v, NEG, 17, VINO, 'd')
            h.t(X(u) - 14, Y(v) - 4, '%s (%s)' % (a, k), REG, 10.6, GRIS, 'd')
        else:
            h.t(X(u) - 40, Y(v) - 2, '635', NEG, 24, CIRUELA, 'd')
            h.t(X(u) - 40, Y(v) + 14, '%s (%s)' % (a, k), REG, 10.6, GRIS, 'd')
    h.linea(M0 + 18, 520, XF - 18, 520)
    h.t(M0 + 18, 541, 'Lo que explica hoy la puntuación poligénica en europeos (%s)' % pg, NEG, 12.4, CIRUELA)
    an = XF - M0 - 36
    h.caja(M0 + 18, 554, M0 + 18 + an, 582, mezcla(HUMO, .35), r=4)
    h.caja(M0 + 18, 554, M0 + 18 + an * .058, 582, CIRUELA, r=4)
    h.t(M0 + 18 + an * .058 + 12, 573, '5,8 % de la variación de la susceptibilidad, como máximo', NEG, 12.4, CIRUELA)
    h.t(M0 + 18, 606, 'Las muestras se contienen en parte unas a otras, y los criterios de caso van de la entrevista clínica al autoinforme.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Muchos y mínimos', 'Unas 11.700 variantes explicarían el 90 %% de la heredabilidad medida por el genoma (%s). Todos llevamos una parte (%s).' % (al, wr)),
        ('La réplica', 'De las 102 variantes de 2019, 87 se confirmaron en otra muestra de 1,3 millones (%s). Con los genes candidatos no ocurrió.' % ho),
        ('Qué tejidos', 'Las señales se concentran en neuronas excitadoras, inhibidoras y espinosas medianas, y en la amígdala. También en dianas de los antidepresivos (%s).' % pg),
        ('Compartidos', 'Más del 95 %% de las variantes de ansiedad, esquizofrenia, bipolaridad y TDAH influyen también en la depresión, a favor o en contra (%s).' % al),
        ('Fuera de Europa', 'Se transfirieron menos regiones de las esperadas. Al sumar otras ascendencias aparecieron 53 nuevas (%s).' % me)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'La depresión es muy poligénica. Las asociaciones del genoma completo se replican y señalan neuronas y dianas farmacológicas.'),
        ('Qué se discute', 'E4', 'Cuánto de la señal es propio de la depresión mayor. Al ampliar la muestra se relaja la definición de caso, y la señal pierde especificidad (%s).' % cai),
        ('Para la consulta', 'Orientación', 'Ninguna puntuación poligénica sirve hoy para diagnosticar ni para elegir fármaco. La historia familiar sigue siendo más barata y más '
         'informativa.')])
    fr = tuple(cita(x, n) for x in ('PGC 2013',))
    h.franja('El primer intento', 'En 2013, con 9.240 casos y 9.519 controles, ninguna variante alcanzó la significación del genoma completo ({0}). Los autores lo atribuyeron a una muestra insuficiente para efectos tan pequeños, y los análisis posteriores les dieron la razón.'.format(*fr),
             'Empírica · E4', '{0} (9.240 casos, 2013; E4)'.format(*fr))
    c.showPage()


def acontecimiento(c, n):
    k9, k7, k0, k1, bj = (cita(x, n) for x in ('Kendler 1999', 'Kendler 1997', 'Kendler 2000', 'Kendler 2001', 'Bjørndal 2023'))
    h = Hoja(c, n, CAP, 'El acontecimiento causa, y cada episodio lo necesita menos',
             'Comparar gemelos idénticos separa el golpe de la predisposición. Dos tercios del efecto parecen causales, y se debilitan con los episodios.',
             'E · %s (gemelas, 24.648 personas-mes, 1999; E4), %s (2.164 gemelas, 1997; E4), %s (2.395 gemelas, 97.515 personas-mes, 2000; E4), %s (misma muestra, 2001; E4), %s (2.299 gemelos '
             'noruegos, 2023; E4)' % (k9, k7, k0, k1, bj))
    h.panel(M0, T0, XF, T1, 'Riesgo de empezar un episodio en el mes de un acontecimiento estresante (OR; %s)' % k9)
    x0 = 306
    for i, (a, b, v, col) in enumerate([('Toda la muestra', 'mezcla golpe, genes y familia', 5.64, OCRE), ('Entre gemelas no idénticas', 'descuenta la familia y parte de los genes', 4.52, VINO),
                                        ('Entre gemelas idénticas', 'descuenta la familia y todos los genes', 3.58, CIRUELA)]):
        y = 200 + i * 46
        h.t(x0 - 12, y + 1, a, MED, 11.8, TINTA, 'd')
        h.t(x0 - 12, y + 15, b, REG, 10.2, GRIS, 'd')
        h.caja(x0, y - 13, x0 + v * 66, y + 15, mezcla(col, .87), r=3)
        h.t(x0 + v * 66 + 11, y + 7, coma(v, 2), NEG, 15, col)
    h.linea(x0 + 66, 180, x0 + 66, 314, BLANCO, 1.2)
    h.t(M0 + 18, 340, 'Lo que queda entre gemelas idénticas es lo atribuible al golpe. Alrededor de un tercio de la asociación no es causal.', MED, 11.2, TINTA)
    h.linea(M0 + 18, 356, XF - 18, 356)
    h.t(M0 + 18, 378, 'El encendido: dos caminos hacia la depresión sin motivo aparente (%s, %s)' % (k0, k1), NEG, 12.4, CIRUELA)
    for y, a, b, col in [(396, 'Riesgo genético bajo', 'El primer episodio suele necesitar un acontecimiento grave.', AZUL), (498, 'Riesgo genético alto', 'Ya el primer episodio puede llegar sin un golpe importante.', VINO)]:
        h.caja(M0 + 18, y, 262, y + 82, mezcla(col, .12), r=7)
        h.caja(M0 + 18, y, M0 + 23, y + 82, col)
        h.t(M0 + 34, y + 23, a, NEG, 13, col)
        h.parrafo(M0 + 34, y + 43, 172, b, REG, 11.2, 15.2, TINTA, 3)
        h.linea(262, y + 41, 292, y + 41, col, 2.4)
    h.caja(292, 396, 512, 478, mezcla(AZUL, .12), r=7)
    h.t(306, 419, 'Episodio tras episodio', NEG, 12.6, AZUL)
    h.parrafo(306, 439, 196, 'El vínculo con los acontecimientos baja hasta el noveno episodio, y después se estabiliza.', REG, 11.2, 15.2, TINTA, 3)
    h.linea(292, 539, 540, 539, VINO, 2.4)
    h.t(400, 529, 'atajo: «preencendido»', MED, 11.2, VINO, 'c')
    h.linea(512, 437, 540, 437, AZUL, 2.4)
    h.caja(540, 396, XF - 18, 580, mezcla(CIRUELA, .88), r=7)
    h.t(556, 424, 'Estado encendido', NEG, 14.4, BLANCO)
    h.parrafo(556, 448, XF - 18 - 572, 'Los episodios aparecen con poca provocación. A él se llega por muchos episodios previos o por una carga genética alta.', REG, 12, 17, BLANCO, 7)
    h.t(M0 + 18, 607, 'Datos de gemelas adultas seguidas nueve años. La disminución fue máxima con riesgo genético bajo, y débil o nula con riesgo alto.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Los genes buscan el golpe', 'La carga genética de depresión aumentó el riesgo de agresión, ruptura, despido, enfermedad grave y ruina (%s). Parte del azar no es azar.' % k7),
        ('La réplica', 'Un estudio noruego con gemelos de ambos sexos volvió a hallar un efecto al menos en parte causal, también en los sucesos violentos por separado (%s).' % bj),
        ('Contra lo endógeno', 'La ausencia de desencadenante puede indicar carga genética o muchos episodios. No define por sí sola una enfermedad distinta (%s).' % k1),
        ('¿Cicatriz o selección?', 'El descenso se vio también al seguir a la misma persona, lo que apoya que el episodio cambie algo (%s). No prueba qué.' % k0),
        ('El duelo como modelo', 'La depresión que sigue a una pérdida se parece a la que sigue a otros golpes. Se trata en la %s.' % p('duelo'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Un acontecimiento estresante provoca depresión también al descontar los genes. Su peso disminuye en los primeros nueve episodios.'),
        ('Qué no demuestra', 'Límite', 'Que prevenir episodios detenga el encendido. Tampoco que valga para los hombres: los estudios de encendido siguieron solo a mujeres.'),
        ('Para la consulta', 'Orientación', 'En el primer episodio se busca el acontecimiento. En el sexto, no encontrarlo no hace la depresión más «biológica», pero sí más '
         'propensa a volver.')])
    c.showPage()


def maltrato(c, n):
    ne, hu, ba, bo, nm, nn = (cita(x, n) for x in ('Nelson 2017', 'Humphreys 2020', 'Baldwin 2024', 'Border 2019', 'Nemeroff 2003', 'Nanni 2012'))
    h = Hoja(c, n, CAP, 'El maltrato infantil: más riesgo, antes y durante más tiempo',
             'Casi la mitad de los adultos deprimidos refiere maltrato en la infancia. Su depresión empieza antes, se cronifica más y responde peor.',
             'E · %s (184 estudios, 2017; E2), %s (192 muestras, 68.830 personas, 2020; E2), %s (24 estudios, 15.485, 2024; E2), %s (2019; E4), %s (681 pacientes crónicos, 2003; análisis '
             'secundario de ensayo, E4), %s (2012; E2)' % (ne, hu, ba, bo, nm, nn))
    h.panel(M0, T0, XF, T1, 'Riesgo de depresión en el adulto según la forma de maltrato (OR; %s)' % ne)
    _bosque(h, 300, 280, 190, 20, [('Abuso emocional', '', 3.73, 2.88, 4.83, VINO), ('Negligencia emocional', '', 3.54, 2.48, 5.04, VINO), ('Abuso físico', '', 2.68, 2.29, 3.12, OCRE),
                                   ('Abuso sexual', '', 2.66, 2.38, 2.98, OCRE), ('Negligencia física', '', 2.45, 1.63, 3.68, OCRE)], .9, 5.5, (1, 2, 5), 1)
    h.linea(M0 + 18, 306, XF - 18, 306)
    h.t(M0 + 18, 327, 'Lo que consta y lo que se recuerda: cualquier psicopatología (OR; %s)' % ba, NEG, 12.4, CIRUELA)
    _bosque(h, 300, 280, 356, 31, [('Recordado por el adulto', 'sin ajustar', 2.21, 1.94, 2.42, CIRUELA), ('Registrado en su momento', 'sin ajustar', 1.56, 1.39, 1.76, AZUL),
                                   ('Recordado por el adulto', 'ajustado por lo registrado', 2.14, 1.90, 2.42, CIRUELA), ('Registrado en su momento', 'ajustado por lo recordado', 1.27, 1.13, 1.41, AZUL)],
            .9, 5.5, (1, 2, 5), 1)
    h.linea(M0 + 18, 486, XF - 18, 486)
    h.t(M0 + 18, 508, 'Qué cambia en la depresión del adulto maltratado (%s)' % ne, NEG, 12.4, CIRUELA)
    w = (XF - M0 - 36 - 24) / 3
    for i, (a, b, col) in enumerate([('Empieza antes', 'Unos cuatro años antes que en quien no fue maltratado.', OCRE), ('Dura más', 'El doble de probable que sea crónica. También responde peor al tratamiento (OR 1,90).', VINO),
                                     ('Es más grave', 'Sobre todo tras maltrato emocional: insultos, desprecio o abandono afectivo.', CIRUELA)]):
        x = M0 + 18 + i * (w + 12)
        h.caja(x, 522, x + w, 610, mezcla(col, .11), r=6)
        h.caja(x, 522, x + 5, 610, col)
        h.t(x + 16, 545, a, NEG, 13.2, col)
        h.parrafo(x + 16, 565, w - 28, b, REG, 11.2, 15.2, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Lo que menos se pregunta', 'De las cinco formas medidas, el abuso y la negligencia emocionales fueron las más ligadas a la depresión, por encima del abuso físico y del sexual '
         '(%s).' % hu),
        ('Una diferencia grande', 'La puntuación de maltrato separa a deprimidos y controles en 1,07 desviaciones estándar (%s). Ningún marcador biológico de este capítulo se acerca.' % hu),
        ('Memoria y expediente', 'Los dos métodos identifican en gran parte a personas distintas. El recuerdo se asocia más, quizá porque enferma el significado que se da a lo vivido (%s).' % ba),
        ('Sin gen mediador', 'El trauma multiplicó por 1,66 el riesgo de depresión sin que ningún gen candidato modificara su efecto (%s).' % bo),
        ('¿Cambia el tratamiento?', 'El maltrato anticipa peor respuesta al fármaco (%s). En depresión crónica con trauma temprano, la psicoterapia lo superó (%s; %s).' % (nn, nm, p('cbasp')))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'El maltrato infantil se asocia a más depresión, y a formas precoces, crónicas y resistentes. Lo emocional pesa tanto o más que lo físico.'),
        ('Qué no demuestra', 'Límite', 'Causalidad completa. La mayoría de los estudios pregunta al adulto, y la depresión puede cambiar el recuerdo. Con registro previo, el efecto es menor pero '
         'existe.'),
        ('Para la consulta', 'Orientación', 'Se pregunta por humillación y abandono, no solo por golpes o abusos. Ante una depresión precoz, crónica o resistente, la pregunta es '
         'obligada.')])
    fr = tuple(cita(x, n) for x in ('Baldwin 2023',))
    h.franja('Al controlar la confusión', 'En 34 estudios cuasiexperimentales con 54.646 personas, la asociación del maltrato con los trastornos mentales bajó de 0,56 a 0,31 desviaciones (IC 95 %: 0,24 a 0,37) ({0}). Es compatible con un efecto causal pequeño, común a varios diagnósticos.'.format(*fr),
             'Empírica · E2', '{0} (34 estudios, 2023; E2)'.format(*fr))
    c.showPage()


def serotonina(c, n):
    mo, ja, ru, er, bo = (cita(x, n) for x in ('Moncrieff 2023', 'Jauhar 2023', 'Ruhé 2007', 'Erritzoe 2023', 'Border 2019'))
    h = Hoja(c, n, CAP, 'Serotonina: ni la causa ni una invención',
             'No hay pruebas de que la depresión se deba a tener poca serotonina. Sí las hay de que su descenso brusco reduce el ánimo en personas vulnerables.',
             'E · %s (revisión de 17 estudios, casi todos metaanálisis, 2023; E2), %s (45 estudios de depleción de triptófano, 2007; E2), %s (PET, 17 pacientes y 20 controles, 2023; E4), %s '
             '(2019; E4)  |  H · %s (respuesta crítica, 2023; E6)' % (mo, ru, er, bo, ja))
    h.panel(M0, T0, XF, T1, 'Bajar el triptófano unas horas: cambio del ánimo (g de Hedges; %s, según %s)' % (ru, mo))
    _bosque(h, 300, 280, 196, 33, [('Sanos sin antecedentes', '259 personas', -.19, -.43, .05, GRIS), ('Sanos con familiar deprimido', '75 personas', -.56, -1.00, -.13, OCRE),
                                   ('Remitidos, con antidepresivo', '83 personas', -.49, -.89, -.10, VINO), ('Remitidos, sin fármaco', '97 personas', -1.90, -3.02, -.78, CIRUELA)],
            -3.1, .4, (-3, -2, -1, 0), 0, log=False)
    h.t(M0 + 18, 346, 'Al quitar un estudio extremo, la cifra de los remitidos sin fármaco baja a −1,06 (IC 95 %%: −1,83 a −0,29) (%s).' % ja, MED, 11, TINTA)
    h.linea(M0 + 18, 360, XF - 18, 360)
    xa, xb, xc = M0 + 18, 206, 474
    h.t(xa, 382, 'Línea de prueba', NEG, 11.6, CIRUELA)
    h.t(xb, 382, 'Lo que afirma la revisión (%s)' % mo, NEG, 11.6, VINO)
    h.t(xc, 382, 'Lo que responden sus críticos', NEG, 11.6, AZUL)
    for i, (a, b, d) in enumerate([
            ('Metabolito 5-HIAA', 'Sin asociación en líquido cefalorraquídeo (1.002 personas).', 'El triptófano del plasma sí está bajo: g de −0,84 sin medicación (%s).' % ja),
            ('Receptor 5-HT1A', 'Menor unión en algunas áreas, con datos débiles e inconsistentes.', 'Casi todos son postsinápticos: su descenso encaja con menos serotonina (%s).' % ja),
            ('Transportador', 'Menor unión en varias áreas. Quizá sea efecto de fármacos previos.', 'Las tres revisiones coinciden en el descenso en varias regiones (%s).' % ja),
            ('Triptófano', 'Sin efecto en la mayoría de los voluntarios sanos.', 'Omite el efecto grande en remitidos sin fármaco (%s).' % ja),
            ('Liberación (PET)', 'No incluida: es posterior.', 'Menor respuesta a la anfetamina: 6,5 %% frente a 15 %%, p = 0,041 (%s).' % er)]):
        y = 394 + i * 45
        if i % 2 == 0:
            h.caja(xa - 6, y, XF - 12, y + 43, mezcla(HUMO, .14), r=4)
        h.t(xa, y + 26, a, NEG, 11.4, TINTA)
        h.parrafo(xb, y + 19, 254, b, REG, 11, 14.6, TINTA, 2)
        h.parrafo(xc, y + 19, XF - 18 - xc, d, REG, 11, 14.6, TINTA, 2)
    h.columna(XT, T0, M1, T1, [
        ('Qué se refuta', 'La frase «la depresión es falta de serotonina». Ni la sangre, ni el líquido cefalorraquídeo, ni el gen del transportador la respaldan (%s, %s).' % (mo, bo)),
        ('Qué se conserva', 'La serotonina participa en la vulnerabilidad: su descenso baja el ánimo de quien ya enfermó, y no el del sano (%s).' % ru),
        ('El fármaco es otra cosa', 'Que un antidepresivo funcione no prueba que corrija un déficit. Y que no haya déficit no prueba que no funcione. La eficacia se mide en ensayos '
         '(capítulo 15).'),
        ('La prueba directa', 'El único estudio de liberación en deprimidos incluyó 17 pacientes, casi todos hombres, y controles más jóvenes (%s). Necesita réplica.' % er),
        ('Una disputa de método', 'Los críticos señalan datos omitidos y simplificación (%s). Los datos primarios son los mismos.' % ja)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La depleción de triptófano reduce el ánimo en personas con antecedentes, no en sanos. La hipótesis simple del déficit no tiene apoyo consistente.'),
        ('Qué se discute', 'E4 y E6', 'Si hay una alteración serotoninérgica propia de la depresión. La imagen molecular apunta a ella en muestras pequeñas y con resultados dispares.'),
        ('Para la consulta', 'Orientación', 'Se evita decir «le falta serotonina». Es más exacto decir que el fármaco actúa sobre un sistema que regula el ánimo, sin que conste un '
         'déficit.')])
    c.showPage()


def biotipos(c, n):
    dr, di, to, vl = (cita(x, n) for x in ('Drysdale 2017', 'Dinga 2019', 'Tozzi 2024', 'van Loo 2012'))
    h = Hoja(c, n, CAP, 'Biotipos: una promesa que todavía no se ha repetido',
             'En 2017, cuatro grupos definidos por la conectividad parecían predecir la respuesta a la estimulación. Otro equipo siguió los mismos pasos y no los halló.',
             'E · %s (1.188 personas; 124 tratadas en este análisis, 2017; E4), %s (réplica, 187 pacientes, 2019; E4), %s (801 personas, 250 de ellas aleatorizadas, 2024; E4), %s (34 análisis '
             'de síntomas, 2012; E2)' % (dr, di, to, vl))
    h.panel(M0, T0, XF, T1, 'La afirmación: mejoría con estimulación prefrontal dorsomedial según el biotipo (%s)' % dr)
    for i, (a, v, f, col) in enumerate([('Biotipo 1', 82.5, '33 de 40', CIRUELA), ('Biotipo 2', 25.0, '4 de 16', GRIS), ('Biotipo 3', 61.0, '25 de 41', VINO), ('Biotipo 4', 29.6, '8 de 27', GRIS)]):
        y = 196 + i * 33
        h.t(128, y + 5, a, MED, 12, TINTA, 'd')
        h.caja(140, y - 12, 140 + 480, y + 13, mezcla(HUMO, .22), r=3)
        h.caja(140, y - 12, 140 + 4.8 * v, y + 13, mezcla(col, .85), r=3)
        h.t(632, y + 5, coma(v) + ' %', NEG, 13, col)
        h.t(XF - 18, y + 5, f, REG, 10.8, GRIS, 'd')
    h.t(M0 + 18, 330, 'Mejoría: descenso de la escala de Hamilton mayor del 25 %, un listón más bajo que la respuesta habitual del 50 %.', REG, 10.8, GRIS)
    h.linea(M0 + 18, 346, XF - 18, 346)
    h.t(M0 + 18, 368, 'La réplica: tres preguntas al mismo procedimiento (%s)' % di, NEG, 12.4, CIRUELA)
    w = (XF - M0 - 36 - 24) / 3
    for i, (a, b, r) in enumerate([('¿Salen los mismos grupos?', 'La mejor solución tuvo tres, no cuatro.', 'A medias'),
                                   ('¿Se relacionan cerebro y síntomas?', 'Las correlaciones no fueron significativas ni estables fuera de la muestra.', 'No'),
                                   ('¿Existen los grupos?', 'Datos sin grupos reales dan una partición igual de buena.', 'No')]):
        x = M0 + 18 + i * (w + 12)
        col = OCRE if i == 0 else VINO
        h.caja(x, 382, x + w, 484, mezcla(col, .11), r=6)
        h.t(x + 14, 403, a, NEG, 11.6, TINTA)
        h.parrafo(x + 14, 422, w - 28, b, REG, 11, 14.8, TINTA, 3)
        h.t(x + 14, 474, r, NEG, 14, col)
    h.linea(M0 + 18, 500, XF - 18, 500)
    h.t(M0 + 18, 522, 'El segundo intento: partir de circuitos conocidos (%s)' % to, NEG, 12.4, CIRUELA)
    h.parrafo(M0 + 18, 544, XF - M0 - 36, 'Con imagen en reposo y durante tareas, y una puntuación por circuito en cada persona, resultaron seis grupos. Difirieron en síntomas y en rendimiento, y '
              'cruzaron las fronteras entre depresión y ansiedad. El grupo con hiperconectividad de los circuitos en reposo respondió mejor a la terapia conductual, y el de menor '
              'conectividad atencional, peor.', REG, 11.6, 16.4, TINTA, 4)
    h.t(M0 + 18, 616, 'La estabilidad se comprobó dentro de la misma muestra. Falta la réplica por otro equipo.', MED, 11, VINO)
    h.columna(XT, T0, M1, T1, [
        ('Por qué puede fallar', 'Se eligieron, entre miles de conexiones, las que más se relacionaban con los síntomas. Elegir y probar con los mismos datos fabrica correlaciones altas (%s).' % di),
        ('No es un ataque', 'La réplica fue más pequeña y con otros pacientes. No demuestra que los biotipos no existan. Muestra que el método los encuentra aunque no los haya.'),
        ('Síntomas o cerebro', 'Agrupar por síntomas dio sobre todo grados de gravedad (%s; %s). Agrupar por circuitos busca lo que los síntomas no separan.' % (vl, p('clases'))),
        ('Lo que mejora en 2024', 'Una teoría previa, puntuaciones por persona y un tratamiento asignado al azar en una parte (%s).' % to),
        ('Lo que falta', 'Un ensayo que asigne el tratamiento según el biotipo y lo compare con la elección habitual. Estos trabajos no lo hacen.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Se pueden formar grupos por conectividad que difieren en síntomas y en respuesta dentro de una muestra.'),
        ('Qué no demuestra', 'Límite', 'Que sean entidades naturales ni que sirvan para otro hospital. El primer modelo no superó un intento independiente de réplica.'),
        ('Para la consulta', 'Orientación', 'No hay indicación clínica de resonancia para elegir antidepresivo, psicoterapia o estimulación en la depresión.')])
    fr = tuple(cita(x, n) for x in ('Padmanabhan 2019', 'Siddiqi 2021'))
    h.franja('Lo que enseñan las lesiones', 'En 461 pacientes con lesiones cerebrales, la depresión se asoció a un circuito centrado en la corteza prefrontal dorsolateral izquierda, y no a una sola región ({0}). Los puntos de estimulación magnética y profunda que modifican el ánimo conectan con un circuito parecido ({1}).'.format(*fr),
             'Empírica · E4', '{0} (461, 2019; E4), {1} (14 muestras, 713, 2021; E4)'.format(*fr))
    c.showPage()


def imagen(c, n):
    w2, w4, hu = (cita(x, n) for x in ('Winter 2022', 'Winter 2024', 'Humphreys 2020'))
    h = Hoja(c, n, CAP, 'El cerebro deprimido se parece mucho al que no lo está',
             'En la mayor comparación con varias técnicas en los mismos pacientes, las dos poblaciones se superponen casi por completo.',
             'E · %s (861 pacientes y 948 controles, 2022; E4), %s (856 y 945, con réplica parcial en 1.198, 2024; E4), %s (2020; E2)' % (w2, w4, hu))
    h.panel(M0, T0, XF, T1, 'La mayor diferencia hallada: un 87 %% de superposición (%s)' % w2)
    cx, y0, sx, sy = (M0 + XF) / 2, 380, 96, 440
    dd = .327
    f = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    paso = 2.0
    x = M0 + 24
    while x < XF - 24:
        z = (x - cx) / sx
        a, b = f(z + dd / 2), f(z - dd / 2)
        h.caja(x, y0 - sy * min(a, b), x + paso + 1.2, y0, mezcla(CIRUELA, .55))
        if a > b:
            h.caja(x, y0 - sy * a, x + paso + 1.2, y0 - sy * b, mezcla(SALVIA, .85))
        else:
            h.caja(x, y0 - sy * b, x + paso + 1.2, y0 - sy * a, mezcla(VINO, .85))
        x += paso
    h.linea(M0 + 24, y0, XF - 24, y0, GRIS, 1)
    h.t(cx - 106, 226, 'Sin depresión', NEG, 13, SALVIA, 'd')
    h.t(cx + 106, 226, 'Con depresión', NEG, 13, VINO)
    h.t(cx, 332, '87 %', NEG, 30, BLANCO, 'c')
    h.t(cx, 352, 'en común', MED, 12, BLANCO, 'c')
    h.t(M0 + 24, 398, 'Curvas normales trazadas con la superposición publicada. En las demás medidas llegó hasta el 95 %.', REG, 10.6, GRIS)
    h.linea(M0 + 18, 412, XF - 18, 412)
    h.t(M0 + 18, 434, 'Cuánto acierta una máquina que intenta diagnosticar por la imagen', NEG, 12.4, CIRUELA)
    x0, an = 268, 430
    X = lambda v: x0 + an * (v - 40) / 60
    for q in (50, 60, 80, 100):
        h.linea(X(q), 448, X(q), 556, VINO if q == 50 else mezcla(HUMO, .5), 1.6 if q == 50 else .7)
        h.t(X(q), 572, '%d %%' % q, REG, 10.2, GRIS, 'c')
    h.t(X(50), 588, 'azar', MED, 10.6, VINO, 'c')
    h.t(X(100), 588, 'acierto perfecto', MED, 10.6, GRIS, 'd')
    for y, a, b, lo, hi, col in [(474, 'Una medida cada vez', w2, 54, 56, OCRE), (524, 'Cuatro millones de modelos', w4, 48.1, 62.0, CIRUELA)]:
        h.t(x0 - 14, y + 1, a, MED, 11.8, TINTA, 'd')
        h.t(x0 - 14, y + 15, b, REG, 10.2, GRIS, 'd')
        h.caja(X(lo), y - 11, X(hi), y + 11, col, r=5)
        h.t(X(hi) + 12, y + 5, 'de %s a %s %%' % (coma(lo) if lo % 1 else '%d' % lo, coma(hi) if hi % 1 or lo % 1 else '%d' % hi), NEG, 12.6, col)
    h.t(M0 + 18, 613, 'Resonancia estructural y funcional, tractografía y puntuación poligénica. El 50 % equivale a lanzar una moneda.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Diferencias mínimas', 'Ninguna medida explicó más del 1,7 %% de la variación entre enfermos y sanos. Fue igual en los agudos y en los crónicos (%s).' % w2),
        ('Combinar no bastó', 'Unir técnicas, separar por edad, sexo, tratamiento o remisión no mejoró el acierto. Tampoco suponer medidas sin error (%s).' % w4),
        ('El ambiente separa más', 'En la misma muestra, las variables ambientales diferenciaban mucho más que el cerebro o los genes (%s). El maltrato infantil, 1,07 desviaciones (%s).' % (w2, hu)),
        ('¿No hay nada?', 'Sí hay diferencias medias, pequeñas. Un promedio puede informar sobre mecanismos y no servir para un diagnóstico.'),
        ('¿Y frente al bipolar?', 'La comparación directa de las dos depresiones con resonancia está en la p. 565 del Atlas clínico-geométrico.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4', 'Con las técnicas disponibles y muestras amplias, la imagen no distingue a una persona deprimida de otra que no lo está.'),
        ('Qué no demuestra', 'Límite', 'Que la depresión no tenga base cerebral. La categoría puede ser demasiado heterogénea, o la medida demasiado gruesa.'),
        ('Para la consulta', 'Orientación', 'La resonancia se pide para descartar otra enfermedad, sobre todo con inicio tardío o signos neurológicos. No confirma una '
         'depresión.')])
    fr = tuple(cita(x, n) for x in ('Schmaal 2017', 'Marek 2022'))
    h.franja('Hacen falta miles de personas', 'En 2.148 pacientes y 7.957 controles, los adultos deprimidos tenían la corteza algo más fina en varias regiones, con diferencias de 0,10 a 0,14 desviaciones ({0}). Las asociaciones entre cerebro y conducta solo se replican con miles de participantes ({1}).'.format(*fr),
             'Empírica · E4', '{0} (ENIGMA, 2017; E4), {1} (2022; E4)'.format(*fr))
    c.showPage()


def sintesis13(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 13  ·  SÍNTESIS', 'De los genes al acontecimiento: mucha biografía y ningún marcador',
             'La herencia es moderada y está repartida en miles de variantes. Los acontecimientos y el maltrato separan a enfermos y sanos mejor que el cerebro o el genoma.',
             'Nadie hereda una depresión: se hereda una sensibilidad repartida en miles de variantes. Lo que mejor distingue hoy a quien enferma es lo que ha vivido, y ni la sangre, ni el gen, ni '
             'la imagen lo diagnostican.',
             [('Establecido', [
                 ('La heredabilidad en gemelos ronda el 37 %. En la transmisión de padres a hijos, genes y crianza pesan de forma parecida.', 'E2 y E4 · ' + r('Sullivan 2000', 'Kendler 2018b')),
                 ('Hay 635 regiones asociadas. Su suma explica como máximo el 5,8 % de la susceptibilidad en europeos.', 'E4 · ' + r('PGC 2025')),
                 ('Los genes candidatos clásicos no se asocian a la depresión, ni solos ni con el estrés.', 'E2 y E4 · ' + r('Culverhouse 2018', 'Border 2019')),
                 ('Los acontecimientos estresantes provocan depresión también al descontar los genes.', 'E4 · ' + r('Kendler 1999', 'Bjørndal 2023')),
                 ('El maltrato infantil se asocia a una depresión más precoz, más grave y dos veces más crónica o resistente.', 'E2 · ' + r('Nelson 2017')),
                 ('La imagen cerebral no diagnostica: el acierto va del 48 al 62 %.', 'E4 · ' + r('Winter 2024'))]),
              ('En discusión', [
                  ('El lugar de la serotonina. El déficit simple carece de apoyo, pero la depleción baja el ánimo en personas vulnerables.', 'E2 y E6 · ' + r('Moncrieff 2023', 'Jauhar 2023', 'Ruhé 2007')),
                  ('Si la liberación de serotonina está reducida. Un solo estudio, con 17 pacientes.', 'E4 · ' + r('Erritzoe 2023')),
                  ('Si los biotipos por conectividad son reales. El primero no se replicó y el segundo está por replicar.', 'E4 · ' + r('Drysdale 2017', 'Dinga 2019', 'Tozzi 2024')),
                  ('Si enferma más el maltrato o su recuerdo. Los dos métodos señalan a personas distintas.', 'E2 · ' + r('Baldwin 2024')),
                  ('Muestra enorme o caso bien definido.', 'E4 · ' + r('PGC 2025', 'Cai 2020') + ' · ' + p('genoma'))]),
              ('Abierto', [
                  ('Si prevenir episodios detiene el encendido. Los datos son de observación y solo de mujeres.', 'E4 · ' + r('Kendler 2000', 'Kendler 2001')),
                  ('Qué ocurre fuera de Europa, donde se transfieren menos regiones de las esperadas.', 'E4 · ' + r('Meng 2024')),
                  ('Por qué la herencia pesa más en las mujeres: 42 % frente a 29 %.', 'E4 · ' + r('Kendler 2006')),
                  ('Si asignar el tratamiento por biotipo mejora el resultado. Los trabajos reunidos no lo han ensayado.', 'Laguna de estas fuentes · ' + p('biotipos')),
                  ('Si las formas de los capítulos 4 a 10 tienen genética o biología propias. Casi todos estos estudios las mezclan bajo la depresión mayor.', 'Interpretación · ' + p('genoma', 'imagen'))])],
             'Resumen de las %s' % p('herencia', 'candidato', 'genoma', 'acontecimiento', 'maltrato', 'serotonina', 'biotipos', 'imagen'))
