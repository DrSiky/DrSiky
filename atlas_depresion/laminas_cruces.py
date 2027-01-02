"""Capítulo 12, lo que cruza todas las formas: dimensiones, anhedonia, psicomotricidad, cognición, sueño, estacionalidad y experiencia vivida.

A texto completo: Halahakoon 2020, Uher 2012, Baune 2018, Stanghellini 2023, Semkovska 2019, Badenoch 2026 y Rogers 2023 (definición, causas, exploración, prueba y tratamiento). De Fusar-Poli 2023, Nussbaumer-Streit 2021, Gartlehner 2019 y Cheng 2019 solo se usa
el resumen, igual que del resto. CIE-11: OMS 2026, pp. 42 y 207."""
from consulta import consulta
from lienzo import (Hoja, cita, mezcla, M0, M1, CIRUELA, TINTA, GRIS, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO, REG, MED, NEG)
from laminas_edades import _par
from laminas_reproductiva import _bosque, coma
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 12  ·  LO QUE CRUZA TODAS LAS FORMAS'


def transversal(c, n):
    w, s9, ro, k9, ax, hg, ke = (cita(x, n) for x in ('OMS 2026', 'Stewart 2009', 'Rosenthal 1984', 'Koukopoulos 1999', 'Alexopoulos 1997', 'Hegeman 2012', 'Kendler 2016'))
    h = Hoja(c, n, CAP, 'Siete dimensiones y cinco formas: ningún síntoma pertenece a una sola',
             'Cada forma de depresión combina de otra manera los mismos síntomas. El sueño y el apetito cambian incluso de dirección entre la melancólica y la atípica.',
             'F · %s, p. 207 (melancolía)  |  H · %s (depresión atípica, revisión, 2009; E6), %s (29 pacientes, 1984; E5), %s (depresión mixta, 1999; E6), %s (depresión vascular, 1997; '
             'E6), %s (2016; E6)  |  E · %s (metaanálisis en mayores, 2012; E2)' % (w, s9, ro, k9, ax, ke, hg))
    h.panel(M0, T0, XF, T1, 'Qué dimensión define o acompaña a cada forma')
    cols = [('Melancólica', w), ('Atípica', s9), ('Estacional', ro), ('Mixta', k9), ('De la vejez', hg)]
    x0, paso = 194, 113
    for j, (a, b) in enumerate(cols):
        x = x0 + j * paso + 54
        h.t(x, 192, a, NEG, 12.4, CIRUELA, 'c')
        h.t(x, 207, '(%s)' % b, REG, 10, GRIS, 'c')
    D, S = 'define', 'acompaña'
    F = [('Anhedonia', [(D, 'generalizada'), None, None, None, None]),
         ('Reactividad del ánimo', [(D, 'ausente'), (D, 'conservada'), None, None, None]),
         ('Psicomotricidad', [(D, 'inhibición|o agitación'), (D, 'pesadez de|los miembros'), None, (D, 'agitación'), (S, 'agitación')]),
         ('Sueño', [(D, 'despertar|precoz'), (D, 'hipersomnia'), (S, 'hipersomnia'), None, None]),
         ('Apetito', [(D, 'pérdida'), (D, 'aumento'), (S, 'aumento|y dulces'), None, None]),
         ('Pensamiento', [None, (D, 'sensibilidad|al rechazo'), None, (D, 'acelerado o|agolpado'), (S, 'menos culpa,|hipocondría')]),
         ('Ritmo', [(D, 'peor por|la mañana'), None, (D, 'otoño e|invierno'), None, None])]
    for i, (nom, cel) in enumerate(F):
        y = 218 + i * 50
        h.t(M0 + 18, y + 26, nom, NEG, 11.8, TINTA)
        for j, v in enumerate(cel):
            xa = x0 + j * paso
            if not v:
                h.caja(xa, y, xa + 105, y + 44, mezcla(HUMO, .12), r=5)
                h.t(xa + 54, y + 27, '·', NEG, 14, HUMO, 'c')
                continue
            h.caja(xa, y, xa + 105, y + 44, mezcla(VINO, .88) if v[0] == D else mezcla(OCRE, .22), r=5)
            ln = v[1].split('|')
            for k, z in enumerate(ln):
                h.t(xa + 54, y + 27 - 7 * (len(ln) - 1) + 14 * k, z, MED, 10.8, BLANCO if v[0] == D else TINTA, 'c')
    h.caja(M0 + 18, 582, M0 + 34, 594, mezcla(VINO, .88), r=2)
    h.t(M0 + 41, 592, 'forma parte de la definición', REG, 10.6, GRIS)
    h.caja(236, 582, 252, 594, mezcla(OCRE, .22), r=2)
    h.t(259, 592, 'se describe como frecuente', REG, 10.6, GRIS)
    h.t(420, 592, 'Casilla vacía: la fuente citada no la usa para distinguir la forma.', REG, 10.6, GRIS)
    h.t(M0 + 18, 612, 'La dimensión que falta en todas es la cognitiva: ninguna definición la exige, salvo la propuesta de depresión vascular.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Por qué por dimensiones', 'Dos pacientes con la misma forma difieren en lo que más les limita. La dimensión indica qué medir y qué puede tardar más en mejorar.'),
        ('Dos polos', 'La melancolía y la atipicidad se oponen en la reactividad, el sueño, el apetito y el ritmo del día. Son definiciones hechas en contraste '
         '(%s, %s).' % (w, s9)),
        ('Los libros antiguos', 'Entre 1900 y 1960, los tratados daban más peso a lo cognitivo, lo corporal y lo psicomotor que los criterios actuales, y menos al sueño y al '
         'apetito (%s).' % ke),
        ('En la vejez', 'Más agitación, hipocondría y síntomas digestivos, y menos culpa que en el joven (%s). La disfunción ejecutiva está en la %s.' % (hg, p('vascular'))),
        ('La estación', 'La CIE-11 permite añadir el patrón estacional a los trastornos depresivos, aunque su texto lo explica solo para el bipolar (%s, pp. 42 y 207).' % w)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Clasificación · F y H', 'Las formas se definen por combinaciones, y casi todas las dimensiones aparecen en más de una. Ninguna es patognomónica.'),
        ('Qué no demuestra', 'Límite', 'Que las formas sean enfermedades distintas. La tabla resume definiciones de épocas y autores diferentes, sin compararlas en una misma muestra.'),
        consulta(h)])
    c.showPage()


def anhedonia(c, n):
    ha, u2, u0, u5, br, sc, du, pz = (cita(x, n) for x in ('Halahakoon 2020', 'Uher 2012', 'Uher 2020', 'Uher 2025', 'Browning 2025', 'Schmidt 2024', 'Ducasse 2018', 'Pizzagalli 2022'))
    h = Hoja(c, n, CAP, 'Anhedonia: predice peor respuesta y orienta hacia la dopamina',
             'Quien pierde el interés y la actividad remite menos con los antidepresivos habituales. El pramipexol añadido redujo los síntomas en la depresión resistente, con '
             'un coste en tolerancia.',
             'E · %s (48 estudios, 2020; E2), %s (4.448 pacientes, 2012; E4), %s (188, 2020; E4), %s (187, 2025; E4), %s (PAX-D, 150, 2025; E3), %s '
             '(2024; E3), %s (15 estudios, 2018; E2)  |  H · %s (2022; E6)' % (ha, u2, u0, u5, br, sc, du, pz))
    h.panel(M0, T0, XF, T1, 'Qué falla en las tareas de recompensa (%s; DME entre controles y deprimidos)' % ha)
    _bosque(h, 270, 300, 194, 25, [('Conjunto', '1.767 pacientes', .3451, .209, .480, CIRUELA), ('Sesgo hacia la recompensa', '', .644, .270, 1.017, VINO),
                                   ('Aprendizaje por refuerzo', '', .352, .115, .588, VINO), ('Valoración de opciones', '', .309, .147, .471, VINO),
                                   ('Vigor de la respuesta', '', .083, -.144, .309, GRIS)], -.3, 1.2, (0, .5, 1), 0, log=False)
    h.linea(M0 + 18, 334, XF - 18, 334)
    h.t(M0 + 18, 355, 'Más pérdida de interés y actividad, menos remisión (%s; OR)' % u2, NEG, 12.4, CIRUELA)
    _bosque(h, 270, 300, 384, 25, [('GENDEP', '', .59, .50, .68, VINO), ('STAR*D', '', .62, .56, .67, VINO)], .4, 1.2, (.5, 1), 1)
    h.linea(M0 + 18, 444, XF - 18, 444)
    h.t(M0 + 18, 465, 'Pramipexol añadido en depresión resistente: descenso del QIDS a las doce semanas (%s)' % br, NEG, 12.4, CIRUELA)
    for i, (s, v, col) in enumerate([('Pramipexol, 2,5 mg de objetivo', 6.4, SALVIA), ('Placebo', 2.4, GRIS)]):
        y = 494 + i * 34
        h.t(258, y + 4, s, MED, 11.4, TINTA, 'd')
        h.caja(270, y - 11, 270 + 46 * v, y + 12, mezcla(col, .85), r=3)
        h.t(270 + 46 * v + 9, y + 5, coma(v) + ' puntos', NEG, 12.6, col)
    h.t(M0 + 18, 570, 'Diferencia de 3,91 puntos (IC 95 %: 2,45 a 5,37). Abandonaron por efectos adversos el 20 % con pramipexol y el 5 % con placebo.', MED, 11, TINTA)
    h.t(M0 + 18, 590, 'El ensayo no seleccionó a los pacientes por su anhedonia: apoya la vía dopaminérgica, no su uso guiado por el síntoma.', REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('No es solo no disfrutar', 'El fallo está en preferir y aprender lo que recompensa. El vigor de la respuesta a un premio no difirió de forma significativa (%s).' % ha),
        ('Peor respuesta', 'Predijo menos remisión con escitalopram, nortriptilina y citalopram, al margen de la gravedad (%s).' % u2),
        ('¿Y aripiprazol?', 'Al añadirlo a escitalopram, la pérdida de interés dejó de ser una desventaja (%s). Pero la anhedonia social y la de la comida predijeron peor '
         'resultado (%s).' % (u0, u5)),
        ('Riesgo suicida', 'La anhedonia fue mayor en personas con ideas suicidas (DME 0,57), también al controlar la depresión (%s).' % du),
        ('Otras vías', 'Bloquear el receptor opioide kappa con aticaprant añadido redujo la MADRS algo más que el placebo, y más en los más anhedónicos (%s).' % sc)])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E4; ensayo · E3', 'La pérdida de interés y actividad predice menos remisión en dos muestras independientes. El pramipexol supera al placebo como '
         'añadido.'),
        ('Qué se discute', 'E4 y E6', 'Si un dopaminérgico trata la anhedonia mejor que otro antidepresivo. Los análisis de CAN-BIND no tuvieron un grupo aleatorizado sin '
         'aripiprazol.'),
        consulta(h)])
    pu, ish = cita('Pugh 2026', n), cita('Ishizaki 2011', n)
    h.franja('Se alivia poco', 'Frente a controles inactivos, psicoterapias y antidepresivos la redujeron en 0,26 desviaciones (IC 95 %: 0,10 a 0,43; 22 ensayos). Frente al placebo la diferencia no fue significativa: 0,19 '
             '(−0,11 a 0,49) ({}). En la apatía del mayor deprimido, los ISRS rinden menos y pueden agravarla, según una revisión ({}).'.format(pu, ish), 'Ensayo · E2; experto · E6', '%s (2026; E2), %s (2011; E6)' % (pu, ish))
    c.showPage()


def psicomotor(c, n):
    ba, so, p7, ke, w = (cita(x, n) for x in ('Badenoch 2026', 'Sobin y Sackeim 1997', 'Parker 2017', 'Kendler 2016', 'OMS 2026'))
    h = Hoja(c, n, CAP, 'Inhibición y agitación: el signo que se ve desde la puerta',
             'La lentitud se observa y no depende del relato del paciente. En los ensayos de atención primaria acompaña a los casos más graves y se asocia a menos remisión.',
             'E · %s (nueve ensayos, 4.290 pacientes, 2026; E2)  |  H · %s (revisión, 1997; E6), %s (escala CORE, revisión, 2017; E6), %s (tratados de 1900 a 1960, 2016; E6)  |  F · %s, '
             'p. 207' % (ba, so, p7, ke, w))
    h.panel(M0, T0, XF, T1, 'La inhibición que refiere el paciente en nueve ensayos de atención primaria (%s)' % ba)
    for k in range(100):
        h.punto(M0 + 28 + (k % 20) * 13.4, 194 + (k // 20) * 13.4, 5, VINO if k < 64 else mezcla(HUMO, .45))
    h.t(362, 220, '64,2 %', NEG, 30, VINO)
    h.t(362, 240, 'se sentía enlentecido: 2.754 de 4.290', MED, 11.6, TINTA)
    h.t(362, 256, 'Cada punto es el 1 %.', REG, 10.4, GRIS)
    h.linea(M0 + 18, 276, XF - 18, 276)
    h.t(M0 + 18, 297, 'Resultado a los tres o cuatro meses, frente a los no inhibidos', NEG, 12.4, CIRUELA)
    _bosque(h, 270, 300, 328, 30, [('Remisión (OR)', 'ajustada por edad, sexo y tratamiento', .737, .577, .941, VINO)], .4, 1.5, (.5, 1), 1)
    h.t(M0 + 18, 384, 'Los síntomas al final fueron 0,18 desviaciones estándar más altos (IC 95 %: 0,06 a 0,31).', MED, 11, TINTA)
    h.t(M0 + 18, 401, 'La asociación desapareció al ajustar por la gravedad inicial completa.', MED, 11, VINO)
    h.linea(M0 + 18, 416, XF - 18, 416)
    h.t(M0 + 18, 437, 'Qué se observa: los tres componentes de la escala CORE (%s)' % p7, NEG, 12.4, CIRUELA)
    for i, (a, b, col) in enumerate([('No interacción', 'Escasa respuesta al entrevistador, cara inmóvil, falta de atención y respuestas breves.', AZUL),
                                     ('Inhibición', 'Movimientos lentos, retraso al empezar a hablar o a moverse, cuerpo encogido.', VINO),
                                     ('Agitación', 'Inquietud, expresión de temor, movimientos repetidos y quejas estereotipadas.', OCRE)]):
        x = M0 + 18 + i * 234
        h.caja(x, 452, x + 222, 562, mezcla(col, .10), r=6)
        h.caja(x, 452, x + 5, 562, col)
        h.t(x + 16, 474, a, NEG, 13, col)
        h.parrafo(x + 16, 493, 194, b, REG, 11.2, 15.4, TINTA, 5)
    h.parrafo(M0 + 18, 584, XF - M0 - 36, 'La CORE puntúa lo que ve el clínico. La cifra de arriba recoge lo que siente el paciente. Son medidas distintas, y la segunda es mucho más '
              'frecuente que la melancolía.', REG, 11, 15, GRIS, 2)
    h.columna(XT, T0, M1, T1, [
        ('Un signo que discrimina', 'La actividad motora, el habla y el tiempo de reacción distinguen a los deprimidos de los sanos y de otros enfermos psiquiátricos '
         '(%s).' % so),
        ('¿Predice el tricíclico?', 'La revisión de 1997 lo afirmaba (%s). La de la CORE, veinte años después, considera insuficientes los estudios para decirlo (%s).' % (so, p7)),
        ('Lo que se perdió', 'Los tratados clásicos describían el habla lenta y la falta de voluntad. Los criterios del DSM no recogen ninguna de las dos (%s).' % ke),
        ('Inhibir no es apagar', 'La inhibición y la agitación pueden alternarse o coincidir. La CIE-11 admite cualquiera de las dos para la melancolía (%s).' % w),
        ('Hasta la catatonia', 'La forma extrema cambia el tratamiento: lorazepam o terapia electroconvulsiva. Los signos y los pasos están en la %s.' % p('catatonia'))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'Sentirse enlentecido es muy común en la depresión de atención primaria y señala a quienes irán peor.'),
        ('Qué no demuestra', 'Límite', 'Que la inhibición empeore por sí misma el pronóstico. Al ajustar por gravedad, el efecto se pierde.'),
        consulta(h)])
    c.showPage()


def catatonia(c, n):
    ro, = (cita(x, n) for x in ('Rogers 2023',))
    h = Hoja(c, n, CAP, 'Catatonia: explorar los signos, probar con lorazepam y no esperar',
             'Aparece en la depresión, la manía, la esquizofrenia y muchas enfermedades médicas. Bastan tres signos, y varios solo se ven si se provocan.',
             'E · %s (guía de consenso de la Asociación Británica de Psicofarmacología, 2023; E1). La letra es el grado de la recomendación en la guía: de A, la más firme, a D; S, solo consenso' % ro)
    h.panel(M0, T0, XF, T1, 'Los doce signos del DSM-5-TR, según cómo se buscan. El diagnóstico exige tres (B)')
    w = (XF - M0 - 36 - 24) / 3
    for i, (a, b, sg, col) in enumerate([
            ('Se observan', 'antes, durante y después', ('Estupor', 'Agitación', 'Posturas', 'Manierismos', 'Estereotipias', 'Muecas'), AZUL),
            ('Se provocan', 'hablando, pidiendo y gesticulando', ('Mutismo', 'Negativismo', 'Ecolalia', 'Ecopraxia'), VINO),
            ('Se palpan', 'moviendo los miembros', ('Catalepsia', 'Flexibilidad cérea'), OCRE)]):
        x = M0 + 18 + i * (w + 12)
        h.caja(x, 176, x + w, 296, mezcla(col, .10), r=6)
        h.caja(x, 176, x + 5, 296, col)
        h.t(x + 16, 197, a, NEG, 13, col)
        h.t(x + 16, 212, b, REG, 10.4, GRIS)
        for j, s in enumerate(sg):
            xx, yy = x + 21 + (j // 3) * 108, 234 + (j % 3) * 20
            h.punto(xx, yy - 4, 4, col)
            h.t(xx + 10, yy, s, MED, 11, TINTA)
    # recorrido
    h.t(M0 + 18, 322, 'Del signo al tratamiento', NEG, 13.5, CIRUELA)
    pasos = [('1', 'Prueba de lorazepam', 'B', '1 o 2 mg intravenosos o intramusculares, o 2 mg orales. Se vuelve a puntuar a los 5, 15 o 30 minutos, según la vía. Es positiva si la '
              'escala baja a la mitad.', SALVIA),
             ('2', 'Lorazepam pautado', 'C', 'El ensayo es suficiente cuando cede el cuadro, aparecen efectos adversos o se llega al menos a 16 mg al día. No se retira de golpe.', AZUL),
             ('3', 'Terapia electroconvulsiva', 'B', 'Si la benzodiacepina no logra la remisión. Bilateral y al menos dos veces por semana. Puede ir primero si la enfermedad de base responde a ella, '
              'como la depresión.', VINO)]
    for i, (k, a, g, b, col) in enumerate(pasos):
        x = M0 + 18 + i * (w + 12)
        h.caja(x, 334, x + w, 470, BLANCO, mezcla(col, .6), 1.4, r=6)
        h.caja(x, 334, x + w, 362, col, r=6)
        h.t(x + 12, 353, a, NEG, 12.4, BLANCO)
        h.t(x + w - 12, 353, g, NEG, 12.4, BLANCO, 'd')
        h.parrafo(x + 12, 381, w - 22, b, REG, 11.3, 15.6, TINTA, 6)
    for k, (tit, g, tx, col) in enumerate([
            ('Con fiebre e inestabilidad autonómica', 'C y D', 'Catatonia maligna. Se retira todo antagonista de la dopamina y se empieza con 8 mg de lorazepam al día, hasta un máximo de 24. Si en 48 a 72 horas no '
             'responde o lo hace a medias, terapia electroconvulsiva una o dos veces al día.', CIRUELA),
            ('El antipsicótico', 'C y S', 'Se evita si no hay un trastorno psicótico de base. Si lo hay, se valora el riesgo de síndrome neuroléptico maligno, se elige uno de segunda generación, se sube '
             'despacio y se considera añadir una benzodiacepina.', OCRE)]):
        y = 482 + k * 68
        h.caja(M0 + 18, y, XF - 18, y + 60, mezcla(col, .09), r=6)
        h.caja(M0 + 18, y, M0 + 23, y + 60, col)
        h.parrafo(M0 + 34, y + 20, 150, tit, NEG, 12, 15, col, 2)
        h.t(M0 + 34, y + 51, g, MED, 10, SALVIA)
        h.parrafo(M0 + 196, y + 17, XF - 28 - M0 - 196, tx, REG, 11.2, 15, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Con qué frecuencia', 'Un metaanálisis de 2018 la halló en el 9 % de los pacientes de salud mental (IC 95 %: 6,9 a 11,7). En los estudios de más de mil personas bajó al 2,3 % ({0}).'.format(ro)),
        ('Buscar la causa', 'Hay una enfermedad médica asociada en cerca del 20 % de los casos, y en más de la mitad de los vistos en plantas médicas y quirúrgicas. La más común es la inflamación cerebral, '
         'sobre todo la encefalitis ({0}).'.format(ro)),
        ('Por qué importa en la depresión', 'El episodio agudo y los trastornos del ánimo son los que mejor responden al lorazepam. La esquizofrenia crónica responde peor ({0}).'.format(ro)),
        ('Hablarle como si entendiera', 'Muchos pacientes comprenden lo que se dice y pueden recordarlo después. No colaborar no equivale a no querer ({0}).'.format(ro))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Guía · E1', 'Las series coinciden: responden entre el 66 y el 100 % con benzodiacepinas en los estudios occidentales, y entre el 59 y el 100 % con terapia electroconvulsiva.'),
        ('Qué no demuestra', 'Límite', 'La eficacia frente a placebo. No hay ensayos de benzodiacepinas que la midan, y los de terapia electroconvulsiva se hicieron en psicosis primarias.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Solmi 2018',))
    h.franja('Más en la enfermedad médica', 'Ese metaanálisis reunió 74 estudios. En los pacientes con enfermedades médicas o neurológicas, sin trastorno mental de base, la frecuencia subió al 20,6 % ({0}). Los estudios fueron muy heterogéneos.'.format(*fr),
             'Empírica · E2', '{0} (74 estudios, 2018; E2)'.format(*fr))
    c.showPage()


def cognicion(c, n):
    s9, s6, ro, ah, mk, bu = (cita(x, n) for x in ('Semkovska 2019', 'Semkovska 2026', 'Rock 2014', 'Ahern 2025', 'MacKenzie 2019', 'Baune 2018'))
    h = Hoja(c, n, CAP, 'Cognición: lo que no vuelve del todo cuando el ánimo mejora',
             'Los déficits de atención y de memoria persisten en la remisión y son mayores cuantos más episodios ha habido. Un déficit pequeño existe ya en familiares que no han enfermado.',
             'E · %s (252 estudios, 2019; E2), %s (244 estudios, 2026; E2), %s (2014; E2), %s (69 estudios, 2025; E2), %s (54 muestras, 2019; E2), %s (metaanálisis en red, 12 ensayos, '
             '2018; E2)' % (s9, s6, ro, ah, mk, bu))
    h.panel(M0, T0, XF, T1, 'Rendimiento frente a personas sin depresión (desviaciones estándar)')
    x0, an = 300, 330
    X = lambda v: x0 + an * (1.3 + v) / 1.3
    for q in (0, -.5, -1):
        h.linea(X(q), 178, X(q), 440, GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(X(q), 456, coma(q) if q % 1 else str(int(q)).replace('-', '−'), REG, 10, GRIS, 'c')
    y = 196
    for et, fl in [('Antes', [('Familiares de primer grado (%s)' % mk, -.27, -.11, -.19, SALVIA)]),
                   ('Durante', [('Ejecución, memoria y atención (%s)' % ro, -.65, -.34, None, VINO)]),
                   ('Después', [('Ejecución y atención (%s)' % ro, -.61, -.52, None, OCRE), ('Memoria, recuerdo inmediato (%s)' % s9, -1.01, -.61, -.81, OCRE),
                                ('Memoria, recuerdo diferido (%s)' % s9, -1.19, -.57, -.88, OCRE), ('Reconocimiento, latencia (%s)' % s9, -1.18, -.50, -.84, OCRE)])]:
        h.t(M0 + 18, y + 4, et, NEG, 13.4, CIRUELA)
        y += 21
        for s, a, b, m, col in fl:
            h.t(x0 - 12, y + 4, s, MED, 11, TINTA, 'd')
            if m is None:
                h.caja(X(a), y - 7, X(b), y + 7, mezcla(col, .8), r=4)
                tx = '%s a %s' % (coma(a, 2), coma(b, 2))
            else:
                h.linea(X(a), y, X(b), y, col, 2.4)
                h.punto(X(m), y, 6.2, col)
                tx = '%s (%s a %s)' % (coma(m, 2), coma(a, 2), coma(b, 2))
            h.t(XF - 18, y + 4, tx.replace('-', '−'), MED, 11, col, 'd')
            y += 27
        y += 6
    h.t(M0 + 18, 478, 'Punto y línea: media e IC del 95 %. Barra: intervalo entre la prueba menos y la más afectada.', REG, 10.4, GRIS)
    h.linea(M0 + 18, 492, XF - 18, 492)
    h.t(M0 + 18, 513, 'Pruebas con déficit tras la remisión (%s)' % s9, NEG, 12.4, CIRUELA)
    h.t(430, 513, 'Vortioxetina y velocidad (%s)' % bu, NEG, 12.4, CIRUELA)
    for k in range(75):
        h.punto(M0 + 26 + (k % 25) * 13, 534 + (k // 25) * 15, 5, OCRE if k < 55 else mezcla(HUMO, .5))
    h.t(M0 + 18, 594, '55 de 75 variables. En las otras veinte no hubo diferencia.', REG, 11, GRIS)
    h.t(430, 550, '0,33', NEG, 28, SALVIA)
    h.t(500, 540, 'frente a placebo, en la prueba', MED, 11, TINTA)
    h.t(500, 555, 'de sustitución de dígitos', MED, 11, TINTA)
    h.t(430, 577, 'IC 95 %: 0,12 a 0,53. Los demás antidepresivos no', REG, 11, GRIS)
    h.t(430, 593, 'se separaron del placebo de forma significativa.', REG, 11, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Es sobre todo lentitud', 'En la remisión, la ejecución falla cuando hay tiempo límite. Al descontar la velocidad de proceso, las diferencias dejan de ser '
         'significativas (%s).' % s6),
        ('Más episodios, más déficit', 'El número de episodios previos explicó diferencias en la mayoría de las variables (%s).' % s9),
        ('Mejora poco', 'En seguimientos de doce semanas o más, el cambio cognitivo con cualquier tratamiento fue nulo o pequeño en más del 95 %% de las pruebas (%s).' % ah),
        ('¿Rasgo o cicatriz?', 'Ambos. Los familiares rinden algo menos (%s), y el déficit crece con las recurrencias (%s).' % (mk, s9)),
        ('En la bipolaridad', 'El perfil es parecido y no sirve para separarla: Atlas clínico-geométrico, p. 358.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'La remisión del ánimo no equivale a la recuperación cognitiva. La memoria verbal es lo más afectado.'),
        ('Qué se discute', 'E2', 'Si la ventaja de la vortioxetina en una prueba de velocidad se traduce en la vida diaria. El metaanálisis se apoya en una sola prueba.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Williams 2007', 'Nolen-Hoeksema 2008'))
    h.franja('Memoria personal y rumiación', 'Las personas deprimidas tienden a recordar su vida en términos generales, sin episodios concretos ({0}). Dar vueltas al malestar predice el comienzo de la depresión de forma más constante que su duración ({1}).'.format(*fr),
             'Revisiones · E6', '{0} (2007; E6), {1} (2008; E6)'.format(*fr))
    c.showPage()


def sueno(c, n):
    be = cita('Berger 2003', n)
    ba, he, cn, cg, m8, m6, sa = (cita(x, n) for x in ('Baglioni 2011', 'Hertenstein 2019', 'Chen 2025', 'Cheng 2019', 'Manber 2008', 'Manber 2016', 'Savitz 2021'))
    h = Hoja(c, n, CAP, 'Sueño: el insomnio llega antes, y tratarlo puede prevenir',
             'El insomnio duplica el riesgo de una depresión posterior. En jóvenes con insomnio y síntomas leves, la terapia cognitiva por aplicación evitó casi la mitad de los '
             'casos nuevos.',
             'E · %s (21 estudios, 2011; E2), %s (13 estudios, 2019; E2), %s (708 jóvenes, 2025; E3), %s (658, 2019; E3), %s (30, 2008; E3), %s (TRIAD, 150, 2016; E3), %s (seltorexant, '
             '2021; E3), %s (revisión, 2003; E6)' % (ba, he, cn, cg, m8, m6, sa, be))
    h.panel(M0, T0, XF, T1, 'Qué anuncia el insomnio en estudios de seguimiento (OR)')
    _bosque(h, 270, 300, 192, 23, [('Depresión (%s)' % ba, '', 2.60, 1.98, 3.42, VINO), ('Depresión (%s)' % he, '', 2.83, 1.55, 5.17, VINO),
                                   ('Ansiedad (%s)' % he, '', 3.23, 1.52, 6.85, OCRE), ('Abuso de alcohol (%s)' % he, '', 1.35, 1.08, 1.67, GRIS),
                                   ('Psicosis, un estudio (%s)' % he, '', 1.28, 1.03, 1.59, GRIS)], .8, 7.5, (1, 2, 4), 1)
    h.linea(M0 + 18, 322, XF - 18, 322)
    h.t(M0 + 18, 343, 'Tratar el insomnio en jóvenes: depresión mayor nueva en un año (%s)' % cn, NEG, 12.4, CIRUELA)
    for i, (s, v, m, col) in enumerate([('Terapia cognitiva del insomnio', 10, '37 de 354', SALVIA), ('Educación para la salud', 18, '62 de 354', GRIS)]):
        y = 368 + i * 34
        h.t(258, y + 4, s, MED, 11.4, TINTA, 'd')
        for k in range(50):
            h.punto(276 + k * 7.1, y, 3, col if k < v / 2 else mezcla(HUMO, .45))
        h.t(642, y + 5, '%d %%' % v, NEG, 13.4, col)
        h.t(XF - 18, y + 5, m, REG, 10.6, GRIS, 'd')
    h.t(M0 + 18, 438, 'HR 0,58 (IC 95 %: 0,38 a 0,87). Hay que tratar a once jóvenes para evitar un caso.', MED, 11, TINTA)
    h.linea(M0 + 18, 452, XF - 18, 452)
    h.t(M0 + 18, 473, 'Si ya hay depresión: remisión al sumarla al antidepresivo (%)', NEG, 12.4, CIRUELA)
    for i, (s, a, b) in enumerate([('Piloto de 2008, 30 pacientes (%s)' % m8, 61.5, 33.3), ('TRIAD, 150 pacientes (%s)' % m6, 44, 36)]):
        _par(h, 498 + i * 28, s, a, b, 270, 440, 80, SALVIA, GRIS, 258)
    h.punto(M0 + 26, 550, 5.5, SALVIA)
    h.t(M0 + 37, 554, 'con terapia cognitiva del insomnio', REG, 10.6, GRIS)
    h.punto(278, 550, 5.5, GRIS)
    h.t(289, 554, 'con terapia de control', REG, 10.6, GRIS)
    h.parrafo(M0 + 18, 580, XF - M0 - 36, 'La diferencia del ensayo mayor no fue significativa. Aun así, mejorar el sueño en la sexta semana anticipó la remisión de la depresión en '
              'el grupo tratado.', REG, 11, 15, TINTA, 2)
    h.columna(XT, T0, M1, T1, [
        ('Dos veces más riesgo', 'Sin los estudios extremos, la razón de posibilidades es de 2,10 (IC 95 %%: 1,86 a 2,38). No todos los trabajos tuvieron en cuenta otras '
         'variables (%s).' % ba),
        ('Una segunda prueba', 'En adultos con insomnio y pocos síntomas depresivos, la terapia digital redujo a la mitad la depresión moderada o grave al año (%s).' % cg),
        ('La huella en el REM', 'Más del 90 %% de los deprimidos se queja del sueño. El registro muestra menos sueño profundo y un REM que se adelanta y se alarga. Privar de sueño o adelantar el horario alivia los síntomas (%s).' % be),
        ('Una vía farmacológica', 'Seltorexant, 20 mg añadidos, bloquea el receptor de orexina 2. Con insomnio relevante redujo 4,9 puntos la MADRS frente a placebo (IC 90 %%: 0,8 '
         'a 9,0); sin él, 0,7 (%s).' % sa),
        ('Dormir de más', 'La hipersomnia orienta a la forma atípica (%s), a la estacional (%s) y a la bipolaridad.' % (p('atipica'), p('estacional')))])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2; ensayo · E3', 'El insomnio precede a la depresión, y tratarlo en jóvenes con síntomas leves reduce los casos nuevos.'),
        ('Qué se discute', 'E3', 'Si sumar terapia del insomnio aumenta la remisión de la depresión ya establecida. El ensayo piloto lo sugería y el mayor no lo confirmó.'),
        consulta(h)])
    c.showPage()


def estacional(c, n):
    ro, pj, nu, ga, md, ze, mg, lo, la = (cita(x, n) for x in ('Rosenthal 1984', 'Pjrek 2020', 'Nussbaumer-Streit 2021', 'Gartlehner 2019', 'Modell 2005', 'Zelinski 2026', 'Magnusson 2000', 'LoBello 2019',
                                                          'Lam 2016'))
    h = Hoja(c, n, CAP, 'Depresión estacional: rara con entrevista, frecuente en los cuestionarios',
             'La luz y el bupropión tienen ensayos a favor. La relación con la latitud y con la luz del día se discute desde que se describió el síndrome.',
             'E · %s (1984; E5), %s (19 ensayos, 2020; E2), %s (Cochrane, 2021; E2), %s (Cochrane, 2019; E2), %s (sus tres ensayos, 1.042, 2005; E3), %s (Islandia, 1.384, 2026; E4), '
             '%s (revisión, 2000; E2), %s (encuesta, 2019; E4), %s (122, 2016; E3)' % (ro, pj, nu, ga, md, ze, mg, lo, la))
    h.panel(M0, T0, XF, T1, 'Bupropión desde el otoño, estando bien: recurrencia en tres ensayos (%s)' % md)
    for i, (a, b) in enumerate([(19, 30), (13, 21), (16, 31)]):
        x = M0 + 40 + i * 150
        for k, (v, col) in enumerate(((a, SALVIA), (b, GRIS))):
            h.caja(x + k * 54, 326 - 3.7 * v, x + k * 54 + 48, 326, mezcla(col, .85), r=3)
            h.t(x + k * 54 + 24, 320 - 3.7 * v, '%d %%' % v, NEG, 13, col, 'c')
        h.t(x + 51, 343, 'Ensayo %d' % (i + 1), MED, 11, TINTA, 'c')
    h.linea(M0 + 30, 326, 480, 326, GRIS, 1)
    h.punto(516, 206, 5.5, SALVIA)
    h.t(527, 210, 'bupropión de liberación prolongada', MED, 11, TINTA)
    h.punto(516, 226, 5.5, GRIS)
    h.t(527, 230, 'placebo', MED, 11, TINTA)
    h.parrafo(510, 256, XF - 18 - 510, 'RR 0,56 (IC 95 %%: 0,44 a 0,72). Si recae el 30 %% cada año, hay que tratar a ocho personas para evitar un episodio. Aumentan las cefaleas, '
              'el insomnio y las náuseas (%s).' % ga, REG, 11.2, 15.4, TINTA, 6)
    h.linea(M0 + 18, 358, XF - 18, 358)
    h.t(M0 + 18, 379, 'Tratar el episodio: respuesta (RR)', NEG, 12.4, CIRUELA)
    _bosque(h, 300, 270, 406, 25, [('Luz intensa frente a luz tenue (%s)' % pj, '', 1.42, 1.08, 1.85, OCRE), ('Fluoxetina frente a placebo (%s)' % nu, '', 1.62, .92, 2.83, GRIS),
                                   ('Fluoxetina frente a luz (%s)' % nu, '', .98, .77, 1.24, AZUL)], .6, 3, (1, 2), 1)
    h.linea(M0 + 18, 490, XF - 18, 490)
    h.t(M0 + 18, 511, 'Islandia: del cuestionario a la entrevista (%s)' % ze, NEG, 12.4, CIRUELA)
    for i, (s, v, tx, col) in enumerate([('Puntuación estacional alta', 17.86, '17,9 %', OCRE), ('Trastorno confirmado por entrevista', 2.24, '2,2 %', VINO)]):
        y = 536 + i * 32
        h.t(288, y + 4, s, MED, 11.4, TINTA, 'd')
        h.caja(300, y - 10, 300 + 16 * v, y + 11, mezcla(col, .85), r=3)
        h.t(300 + 16 * v + 9, y + 5, tx, NEG, 12.6, col)
    h.t(M0 + 18, 604, 'Contestó el 15 %% de los invitados. En 20 estudios anteriores, la prevalencia iba de 0 a 9,7 %% (%s).' % mg, REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Cómo se describió', 'Depresiones anuales con sueño, hambre y deseo de dulces. La mayoría de aquellos 29 pacientes tenía un trastorno bipolar, sobre todo II (%s).' % ro),
        ('La luz', 'Reduce los síntomas frente a la luz tenue (DME −0,37; IC 95 %%: −0,63 a −0,12), en ensayos pequeños y con sesgo moderado o alto (%s).' % pj),
        ('Fuera del invierno', 'En la depresión no estacional, la luz con fluoxetina logró respuesta en el 75,9 %%, y el placebo en el 33,3 %%. La fluoxetina sola, en el 29,0 %% '
         '(%s).' % la),
        ('La duda', 'En una encuesta estadounidense, la depresión leve no varió con la estación, la latitud ni las horas de luz (%s).' % lo),
        ('Criterios y picos del año', 'Atlas clínico-geométrico, pp. 304 y 305.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2', 'El bupropión iniciado antes del invierno previene episodios, y la luz intensa mejora los que ya han empezado.'),
        ('Qué no demuestra', 'Límite', 'Que falte luz en la causa. Que un tratamiento funcione no revela el mecanismo, y la latitud explica mal las cifras.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Menegaz de Almeida 2025',))
    h.franja('Fuera del invierno, en conjunto', 'En once ensayos de depresión no estacional, con 858 pacientes, añadir luz intensa elevó la remisión del 23,5 al 40,7 % (OR 2,42; IC 95 %: 1,50 a 3,91) ({0}).'.format(*fr),
             'Respaldada por ensayo · E2', '{0} (E2)'.format(*fr))
    c.showPage()


def vivida(c, n):
    st, fp, sr = (cita(x, n) for x in ('Stanghellini 2023', 'Fusar-Poli 2023', 'Stanghellini 2015'))
    h = Hoja(c, n, CAP, 'La experiencia vivida: cuatro maneras de hundirse',
             'Cada forma de vida se rompe por donde se sostenía. Quienes han estado deprimidos describen un cuerpo pesado, un yo preso y un tiempo detenido.' '',
             'H · %s (ensayo fenomenológico, 2023; E6), %s (revisión escrita con personas con experiencia propia, 2023; E6), %s (revisión conceptual, 2015; E6)' % (st, fp, sr))
    h.panel(M0, T0, XF, T1, 'Los cuatro prototipos: del valor que sostiene a la vivencia que lo quiebra (%s)' % st)
    et = ['Lo que valora', 'Situación límite', 'Al deprimirse']
    for j, a in enumerate(et):
        h.t(222 + j * 178, 190, a, MED, 11, GRIS)
    for i, (lema, nom, v, col) in enumerate([
            ('«¡Debo!»', 'Homo melancholicus', ('Orden, escrúpulo y deber ante la norma ajena', 'Pérdida', 'Culpa, ruina y enfermedad'), CIRUELA),
            ('«¡Puedo!»', 'Homo œconomicus', ('Rendimiento, utilidad y optimización', 'Insolvencia', 'Agotamiento, quiebra e imposibilidad de poder'), AZUL),
            ('«¡Quiero!»', 'Homo dissipans', ('Exceso, gasto e intensidad', 'Abandono', 'Vacío, rabia impotente y rabia persecutoria'), VINO),
            ('«No puedo…»', 'Homo nevroticus', ('Límite y prohibición', 'Conflicto', 'Frustración y desmoralización'), OCRE)]):
        y = 197 + i * 46
        h.caja(M0 + 18, y, XF - 18, y + 41, mezcla(col, .10), r=6)
        h.caja(M0 + 18, y, M0 + 24, y + 41, col)
        h.t(M0 + 36, y + 18, lema, NEG, 13.4, col)
        h.t(M0 + 36, y + 33, nom, REG, 10.6, GRIS)
        for j, z in enumerate(v):
            h.parrafo(222 + j * 178, y + 17, 166, z, NEG if j == 1 else REG, 11, 14, col if j == 1 else TINTA, 3)
    h.linea(M0 + 18, 390, XF - 18, 390)
    h.t(M0 + 18, 408, 'Lo que cuentan quienes la han vivido (%s)' % fp, NEG, 12.4, CIRUELA)
    for i, (a, b) in enumerate([('Emoción y cuerpo', 'Desbordados por lo negativo y sin acceso a lo positivo, en un cuerpo pesado, dolorido y sin energía.'),
                                ('El yo', 'Sin propósito ni esperanza, encerrados con dolor, vacíos o muertos, sin mando sobre sus pensamientos.'),
                                ('El tiempo', 'Un pasado que aplasta, un presente estancado y un futuro imposible.'),
                                ('Los otros', 'Cuesta comunicarse. Hay soledad, extrañeza y estigma, distintos según la cultura y el género.')]):
        x = M0 + 18 + i * 176
        h.t(x, 426, a, NEG, 11.4, VINO)
        h.parrafo(x, 441, 164, b, REG, 10.8, 13.6, TINTA, 4)
    h.linea(M0 + 18, 499, XF - 18, 499)
    h.t(M0 + 18, 517, 'Según %s, el delirio depresivo confirma una identidad previa y el esquizofrénico revela una realidad nueva' % sr, NEG, 12.4, CIRUELA)
    dx = 103
    for i, a in enumerate(('Contenido', 'Campo previo', 'Sentimiento', 'Tiempo', 'Cuerpo', 'Yo y mundo')):
        h.t(M0 + 92 + i * dx, 534, a, MED, 10.6, GRIS)
    for y, al, nom, col, v in ((540, 34, 'Depresión', CIRUELA, ('Mundano: culpa, enfermedad, ruina', 'Contradicción sin salida y parálisis', 'Pérdida del sentir y autoacusación',
                                                       'Detenido: el futuro solo repite', 'Pesado, con sus límites conservados', 'Identidad rígida, apegada a la norma')),
                           (579, 44, 'Esquizofrenia', AZUL, ('Metafísico, escatológico o carismático', 'Humor delirante o trema', 'Extrañeza y perplejidad',
                                                         'Fragmentado e inminente', 'Desintegrado o mecanizado', 'Yo prerreflexivo alterado, lejos del sentido común'))):
        h.caja(M0 + 18, y, XF - 18, y + al, mezcla(col, .10), r=6)
        h.t(M0 + 24, y + 15, nom, NEG, 10, col)
        for i, z in enumerate(v):
            h.parrafo(M0 + 92 + i * dx, y + 14, dx - 5, z, REG, 10, 12.4, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('De dónde parte', 'El síntoma se entiende desde la vida en que aparece. Stanghellini propone identificar la estructura vulnerable y los valores de cada persona (%s).' % st),
        ('El melancólico', 'Se sobrecarga de tareas que no sabe aplazar, queda en deuda consigo mismo y enferma de culpa. Es la figura clásica de Tellenbach: Atlas '
         'clínico-geométrico, p. 62.'),
        ('El del rendimiento', 'Si ser es producir, fracasar es dejar de ser. No predomina la culpa, sino el agotamiento y la quiebra del proyecto (%s).' % st),
        ('El de la intensidad', 'Vive la distancia como abandono y se deprime en forma de vacío. Es la frontera con la personalidad límite (%s).' % p('subafectiva')),
        ('El neurótico', 'Su depresión es crónica y menos llamativa, y puede minar toda la existencia (%s). Se acerca a la %s.' % (st, p('neurotica')))])
    h.conclusiones(TC, 778, [
        ('Qué aporta', 'Fenomenológica · E6', 'Un vocabulario para lo que las escalas no preguntan: qué sentido se ha roto, cómo pesa el cuerpo y qué ha pasado con el tiempo.'),
        ('Qué no demuestra', 'Límite', 'Que los cuatro prototipos existan como grupos separados o respondan a tratamientos distintos. No se han medido en una muestra. Tampoco hay datos cuantitativos en el contraste entre delirios (%s).' % sr),
        consulta(h)])
    c.showPage()


def sintesis12(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 12  ·  SÍNTESIS', 'Lo que cruza todas las formas: medir la dimensión, no solo nombrar la forma',
             'El interés, el movimiento, la cognición, el sueño y la estación atraviesan las clasificaciones. Algunas anuncian una respuesta peor al tratamiento.' '',
             'La pérdida de interés y actividad predice menos remisión con tres antidepresivos (%s). Los déficits de memoria, atención y velocidad persisten tras la remisión (%s). El insomnio duplica el riesgo de una depresión posterior (%s, %s).' % (r('Uher 2012'), r('Semkovska 2019'), r('Baglioni 2011'), r('Hertenstein 2019'),),
             [('Establecido', [
                 ('La pérdida de interés y actividad predice menos remisión con tres antidepresivos.', 'E4 · ' + r('Uher 2012')),
                 ('Los déficits de memoria, atención y velocidad persisten tras la remisión y crecen con los episodios.', 'E2 · ' + r('Semkovska 2019')),
                 ('El insomnio duplica el riesgo de una depresión posterior.', 'E2 · ' + r('Baglioni 2011', 'Hertenstein 2019')),
                 ('El bupropión previene la recurrencia estacional si se empieza antes del invierno.', 'E2 · ' + r('Gartlehner 2019')),
                 ('La luz intensa supera a la luz tenue en la depresión estacional.', 'E2 · ' + r('Pjrek 2020')),
                 ('La catatonia se diagnostica con tres signos o más. Se trata con benzodiacepinas, terapia electroconvulsiva o ambas.', 'E1 · ' + r('Rogers 2023')),
                 ('La anhedonia se asocia a la ideación suicida más allá de la depresión.', 'E2 · ' + r('Ducasse 2018'))]),
              ('En discusión', [
                  ('Si la inhibición empeora el pronóstico o solo refleja la gravedad.', 'E2 · ' + r('Badenoch 2026')),
                  ('Si la psicomotricidad anticipa la respuesta al tricíclico. Una revisión lo afirma y otra no encuentra datos bastantes.', 'E6 · ' + r('Sobin y Sackeim 1997', 'Parker 2017')),
                  ('Si añadir terapia del insomnio aumenta la remisión. El ensayo mayor no lo confirmó.', 'E3 · ' + r('Manber 2008', 'Manber 2016')),
                  ('Si la depresión estacional depende de la luz y la latitud.', 'E2 y E4 · ' + r('Magnusson 2000', 'LoBello 2019')),
                  ('Si el aripiprazol corrige la desventaja de la anhedonia.', 'E4 · ' + r('Uher 2020', 'Uher 2025')),
                  ('Si el déficit ejecutivo es propio o fruto de la lentitud.', 'E2 · ' + r('Semkovska 2026'))]),
              ('Abierto', [
                  ('Falta un ensayo que elija el pramipexol por la anhedonia. En la depresión resistente en general fue eficaz.', 'E3 · ' + r('Browning 2025')),
                  ('La mejoría cognitiva con vortioxetina se mide en una prueba, no en la vida diaria.', 'E2 · ' + r('Baune 2018')),
                  ('La prevención de la depresión al tratar el insomnio debe probarse en mayores y en quienes ya han tenido episodios.', 'E3 · ' + r('Chen 2025', 'Cheng 2019')),
                  ('El bloqueo de la orexina 2 parece útil solo con insomnio. Falta confirmarlo.', 'E3 · ' + r('Savitz 2021')),
                  ('Los prototipos vivenciales no se han medido ni ensayado.', 'E6 · ' + r('Stanghellini 2023'))])],
             'Resumen de las %s' % p('transversal', 'anhedonia', 'psicomotor', 'catatonia', 'cognicion', 'sueno', 'estacional', 'vivida'))
