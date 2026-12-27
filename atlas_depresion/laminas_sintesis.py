"""Guía de lectura y síntesis de los capítulos 1 a 3."""
from lienzo import (Hoja, cita, mezcla, partir, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO,
                    REG, MED, NEG, PAG)

COL = {'Establecido': SALVIA, 'En discusión': OCRE, 'Abierto': VINO}


def guia(c, n):
    h = Hoja(c, n, 'GUÍA DE LECTURA', 'Cómo se lee esta obra',
             'Una depresión sin manía ni hipomanía puede ser muchas cosas. La obra separa esas formas, muestra dónde se cruzan y dice con '
             'qué grado de evidencia se sostiene cada una.',
             'Las fuentes completas, con su DOI, figuran al final  |  Los números entre corchetes de la bibliografía son las páginas en que '
             'se citan')
    w = (M1 - M0 - 48) / 3
    X = [M0 + i * (w + 24) for i in range(3)]
    for x, s in zip(X, ('Partes de una lámina', 'Tipo y nivel de la evidencia', 'Claves, marcas y siglas')):
        h.panel(x, 136, x + w, 776, s)
    a = X[0] + 18
    b = 186
    for lad, s in [
        ('Título y entradilla', 'Contienen la idea principal. Quien solo lea esas líneas debe llevarse el resultado y no el tema.'),
        ('Figura', 'Ocupa el panel de la izquierda. Su forma depende del dato: un gráfico de bosque para las razones, un flujo para los '
         'seguimientos, una matriz para los perfiles.'),
        ('Prosa', 'Explica de dónde sale el dato, qué lo limita y con qué otra lámina se relaciona. La historia se cuenta dentro de cada '
         'tema.'),
        ('Franja inferior', 'Separa lo que el estudio demuestra, lo que no demuestra o se discute, y una orientación para la consulta. Esta '
         'última es interpretación y no procede de la fuente.'),
        ('Línea de fuentes', 'Al pie, encima del autor: tipo de afirmación, claves, año y nivel de evidencia.'),
        ('Síntesis de capítulo', 'Resume lo establecido, lo discutido y lo abierto. Puede leerse sin haber visto las láminas.'),
        ('Remisiones al otro atlas', 'Lo que ya tiene lámina en el Atlas clínico-geométrico del espectro afectivo se cita por su página, '
         'según la edición del 22 de diciembre de 2026, y no se vuelve a dibujar.')]:
        h.t(a, b, lad, NEG, 12.6, VINO)
        b = h.parrafo(a, b + 18, w - 36, s, REG, 12, 16.6) + 14
    if b > 780:
        h.aviso('guía, columna 1: %.0f' % b)
    a = X[1] + 18
    b = 186
    h.t(a, b, 'Tipo de afirmación', NEG, 12.6, VINO)
    b += 26
    for k, s, col in [('F', 'criterio formal de un manual', CIRUELA), ('E', 'hallazgo empírico de una fuente', AZUL),
                      ('H', 'hipótesis o propuesta', OCRE)]:
        h.punto(a + 9, b - 4, 10, col)
        h.t(a + 9, b, k, NEG, 11, BLANCO, 'c')
        h.t(a + 30, b, s, REG, 12, TINTA)
        b += 26
    b += 10
    h.t(a, b, 'Nivel de evidencia', NEG, 12.6, VINO)
    b += 14
    niv = [('E1', 'guía de práctica clínica'), ('E2', 'metaanálisis o revisión sistemática'), ('E3', 'ensayo clínico'),
           ('E4', 'cohorte, transversal o análisis post hoc'), ('E5', 'serie de casos o estudio abierto'),
           ('E6', 'opinión de experto o consenso'), ('E7', 'preclínico')]
    for i, (k, s) in enumerate(niv):
        col = mezcla(SALVIA, 1 - i * .12)
        h.caja(a, b, a + 34, b + 22, col, r=4)
        h.t(a + 17, b + 15.5, k, NEG, 11, BLANCO if i < 5 else TINTA, 'c')
        h.t(a + 46, b + 15.5, s, REG, 12, TINTA)
        b += 27
    b += 22
    for lad, s in [
        ('Naturaleza de la prueba', '«Respaldada por ensayo» quiere decir que hubo asignación aleatoria. «Empírica», que hay observación sin '
         'ensayo. «Mecanicista», que se apoya en un mecanismo plausible.'),
        ('Dos usos de la letra E', 'Sin número es un tipo de afirmación. Con número es un nivel de evidencia.'),
        ('Nivel no es verdad', 'El nivel describe el diseño y no el tamaño del efecto ni la calidad de cada trabajo. Cuando importan, se '
         'comentan en el texto.')]:
        h.t(a, b, lad, NEG, 12.6, VINO)
        b = h.parrafo(a, b + 18, w - 36, s, REG, 12, 16.6) + 14
    if b > 780:
        h.aviso('guía, columna 2: %.0f' % b)
    a = X[2] + 18
    b = 186
    for k, s in [('U001', 'artículo comprobado en PubMed'), ('N01', 'manual, clasificación o agencia reguladora'),
                 ('[Ø]  [ø]', 'fuente no localizada'), ('[∆]  [δ]', 'referencia no verificada')]:
        h.t(a, b, k, NEG, 11.6, CIRUELA)
        h.t(a + 74, b, s, REG, 12, TINTA)
        b += 22
    b += 14
    h.t(a, b, 'Siglas', NEG, 12.6, VINO)
    b += 22
    for k, s in [('APA', 'American Psychiatric Association'), ('CANMAT', 'guía canadiense de tratamiento'),
                 ('CBASP', 'psicoterapia para la depresión crónica'),
                 ('CIE', 'clasificación de enfermedades de la OMS'), ('CORE', 'escala de signos psicomotores, 18 ítems'),
                 ('DME', 'diferencia de medias estandarizada'),
                 ('DSM', 'manual diagnóstico de la APA'), ('DST', 'prueba de supresión con dexametasona'),
                 ('ECA', 'encuesta de Estados Unidos, años ochenta'),
                 ('HR', 'razón de riesgos instantáneos (hazard ratio)'),
                 ('HRSD', 'escala de Hamilton para la depresión'), ('IC 95 %', 'intervalo de confianza del 95 %'),
                 ('ISRS', 'inhibidores de la recaptación de serotonina'),
                 ('kappa', 'acuerdo corregido por el azar: 0, azar; 1, total'),
                 ('NESARC', 'encuesta de Estados Unidos sobre alcohol'),
                 ('NESDA', 'cohorte holandesa de depresión y ansiedad'),
                 ('OMS', 'Organización Mundial de la Salud'),
                 ('OR', 'razón de posibilidades (odds ratio)'), ('PANDA', 'ensayo de sertralina en atención primaria'),
                 ('QIDS', 'inventario rápido de síntomas depresivos'),
                 ('RR', 'riesgo relativo'), ('SNP', 'polimorfismo de un solo nucleótido'),
                 ('STAR*D', 'ensayo de tratamiento por pasos, 2006'), ('STOP-PD', 'ensayos en depresión psicótica'),
                 ('SWAN', 'cohorte de Estados Unidos sobre la menopausia'),
                 ('TEC', 'terapia electroconvulsiva')]:
        h.t(a, b, k, NEG, 11.2, CIRUELA)
        h.t(a + 74, b, s, REG, 11.4, TINTA, maxw=w - 100)
        b += 13.6
    b += 14
    h.t(a, b, 'Cuatro palabras que no son sinónimas', NEG, 12.6, VINO)
    b += 18
    for k, s in [('Síntoma', 'lo que la persona refiere.'), ('Signo', 'lo que el clínico observa.'),
                 ('Síndrome', 'conjunto que tiende a presentarse unido.'), ('Categoría', 'regla de un manual para asignar un nombre.')]:
        h.t(a, b, k, NEG, 11.2, CIRUELA)
        h.t(a + 74, b, s, REG, 11.6, TINTA)
        b += 20
    if b > 780:
        h.aviso('guía, columna 3: %.0f' % b)
    c.showPage()


def sintesis(c, n, parte, titulo, entradilla, tesis, grupos, fuentes):
    """grupos = [(nombre de COL, [(enunciado, evidencia)])]; tesis = frase de cierre."""
    h = Hoja(c, n, parte, titulo, entradilla, fuentes)
    w = (M1 - M0 - 40) / 3
    tb = 700
    for i, (nom, items) in enumerate(grupos):
        x = M0 + i * (w + 20)
        col = COL[nom]
        h.caja(x, 136, x + w, tb, BLANCO, LINEA, r=8)
        h.caja(x, 136, x + w, 168, col, r=8)
        h.caja(x, 158, x + w, 168, col)
        h.t(x + 16, 157, nom, NEG, 14, BLANCO)
        for tam, inter in ((13.6, 18.6), (13, 17.8), (12.5, 17), (12, 16.4)):
            ls = [(partir(s, REG, tam, w - 32), ev) for s, ev in items]
            alto = sum(inter * len(l) + 13 for l, _ in ls)
            hueco = (tb - 176 - 10 - alto) / len(ls)
            if hueco >= 12:
                break
        if hueco < 5:
            h.aviso('síntesis, %s: faltan %.0f pt' % (nom, (5 - hueco) * len(ls)))
        hueco = min(hueco, 26)
        b = 188
        for k, (l, ev) in enumerate(ls):
            for s in l:
                h.t(x + 16, b, s, REG, tam, TINTA)
                b += inter
            h.t(x + 16, b - 1, ev, MED, 10, col, maxw=w - 32)
            b += 13 + hueco
            if k < len(ls) - 1:
                h.linea(x + 16, b - 11 - hueco / 2, x + w - 16, b - 11 - hueco / 2)
    h.caja(M0, 714, M1, 774, mezcla(CIRUELA, .08), r=8)
    h.parrafo(M0 + 18, 738, M1 - M0 - 36, tesis, MED, 13.2, 19, CIRUELA, 2)
    c.showPage()


def _r(n):
    return lambda *et: ', '.join(cita(e, n) for e in et)


def p(*nombres):
    q = sorted(PAG[x] for x in nombres)
    return ('p. %d' if len(q) == 1 else 'pp. ' + ', '.join(['%d'] * (len(q) - 1)) + ' y %d') % tuple(q)


def sintesis1(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 1  ·  SÍNTESIS', 'Una categoría sin teoría: lo que se sostiene',
             'La depresión mayor es un acuerdo de comité que permite investigar y codificar. Funciona como umbral de atención y describe mal a '
             'cada persona.',
             'La depresión mayor dice que hay un cuadro que merece atención. No dice cuál, ni por qué, ni qué tratamiento le conviene. El '
             'diagnóstico es el principio de la descripción clínica y no su resumen.', [
        ('Establecido', [
            ('La regla de cinco síntomas entre nueve admite 227 combinaciones, y 170 se observaron en 1.566 pacientes. Dos personas con el '
             'mismo diagnóstico pueden coincidir en un solo criterio.', 'Empírica · E4 · %s · %s' % (r('Zimmerman 2015'), p('combinaciones'))),
            ('Los criterios no pesan igual. Ánimo, energía, concentración y sueño están casi siempre; culpa, psicomotricidad e ideas de '
             'muerte se añaden en los cuadros con más síntomas.', 'Empírica · E4 · %s · %s' % (r('Zimmerman 2015'), p('criterios'))),
            ('El DSM-5-TR y la CIE-11 coinciden en el umbral de cinco y en las dos semanas. Difieren en la desesperanza, el duelo, lo mixto '
             'y la cronicidad.', 'Formal · %s · %s' % (r('APA 2022', 'OMS 2026'), p('manuales'))),
            ('Con entrevista habitual, el acuerdo entre clínicos sobre la depresión mayor fue bajo: kappa de 0,28.',
             'Empírica · E4 · %s · %s' % (r('Regier 2013', 'Fried 2015'), p('fiabilidad'))),
            ('Los episodios de dos meses o menos, sin ideas suicidas, psicosis, inhibición ni minusvalía, recurren poco: 3,4 % al año, frente '
             'a 14,6 % en los demás.', 'Empírica · E4 · %s · %s' % (r('Wakefield 2013'), p('umbral')))]),
        ('En discusión', [
            ('Si el duelo debía dejar de excluir. A favor de conservar la salvedad, el bajo riesgo posterior; en contra, la semejanza con la '
             'depresión que sigue a otros acontecimientos.', 'E4 y E6 · %s frente a %s · %s' % (
                 r('Wakefield 2012b', 'Paksarian 2013'), r('Zisook 2012', 'Kendler 2008'), p('duelo'))),
            ('Si hay que elevar el umbral. Quien tuvo un episodio con cinco o seis síntomas conserva un riesgo de 9,6 % al año, muy por encima '
             'del 1,7 % de quien nunca lo tuvo. Contar menos síntomas no equivale a estar sano.',
             'E4 · %s · %s' % (r('Wakefield 2013'), p('umbral'))),
            ('Qué significa una kappa baja. Puede ser defecto del concepto, de la entrevista sin estructura o del cambio del paciente entre '
             'dos citas.', 'E6 · %s · %s' % (r('Surís 2016'), p('fiabilidad'))),
            ('Si la CIE-11 es más fiable. Sus kappas, de 0,45 a 0,88, se obtuvieron con dos clínicos ante la misma información, un diseño más '
             'favorable.', 'E4 · %s · %s' % (r('Reed 2018'), p('fiabilidad')))]),
        ('Abierto', [
            ('Si el episodio no complicado evoluciona igual con tratamiento que con espera. Los trabajos reunidos aquí son de observación y '
             'no lo contestan.', 'Laguna de estas fuentes · %s' % p('umbral', 'duelo')),
            ('Cuántas personas cambian de diagnóstico al pasar de un manual a otro. La comparación de reglas no lo contesta.',
             'Laguna de estas fuentes · %s' % p('manuales')),
            ('Qué validador debe mandar cuando discrepan. La recurrencia favorece excluir el cuadro no complicado; la semejanza de síntomas y '
             'de riesgo familiar, no distinguir el duelo.', 'E4 · %s · %s' % (r('Wakefield 2013', 'Kendler 2008'), p('umbral', 'duelo'))),
            ('Cómo recuperar lo que los criterios dejaron fuera. Los tratados de 1880 a 1960 describían ansiedad, cambios del habla y de '
             'la voluntad, otros síntomas físicos y despersonalización.',
             'E6 · %s · Atlas clínico-geométrico, p. 18' % r('Kendler 2016'))])],
             'Resumen de las %s  |  No añade datos salvo los de %s' % (
                 p('combinaciones', 'criterios', 'manuales', 'fiabilidad', 'umbral', 'duelo'), r('Kendler 2016')))


def sintesis2(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 2  ·  SÍNTESIS', 'De las dos depresiones a una: qué se ganó y qué se perdió',
             'La fusión de 1980 resolvió una confusión real. A cambio, juntó una forma bien descrita, la melancólica, con un resto que nunca '
             'lo estuvo.',
             'No hubo dos depresiones simétricas. Hubo una forma reconocible, la endógena o melancólica, y un conjunto heterogéneo definido por '
             'no serlo. La depresión mayor los reunió y dejó de preguntar a cuál se parecía cada paciente.', [
        ('Establecido', [
            ('El DSM-III agrupó en 1980 casi todas las depresiones bajo una sola categoría y mantuvo la distimia aparte. La CIE-9 había '
             'conservado la distinción cinco años antes.', 'Histórica · E6 · %s · %s' % (r('Shorter 2007'), p('separar'))),
            ('Lo «neurótico» no era una enfermedad única. De cien pacientes, 40 acabaron con un trastorno afectivo primario, 38 con otro '
             'trastorno psiquiátrico, 10 con una enfermedad médica y 12 sin diagnóstico.',
             'Empírica · E4 · %s · %s' % (r('Akiskal 1978'), p('neurotica'))),
            ('Dieciocho de esos cien eran bipolares, catorce de ellos de tipo II. Lo leve y lo comprensible no descartan la bipolaridad.',
             'Empírica · E4 · %s · %s' % (r('Akiskal 1978'), p('neurotica'))),
            ('La supresión con dexametasona separó la melancolía con una sensibilidad del 67 % y una especificidad del 96 % en su estudio de '
             'validación, sin relación con la gravedad.', 'Empírica · E4 · %s · %s' % (r('Carroll 1981'), p('separar'))),
            ('En el registro danés, los diagnósticos de depresión neurótica y reactiva fueron poco estables.',
             'Empírica · E4 · %s · %s' % (r('Kessing 2004'), p('separar')))]),
        ('En discusión', [
            ('Una o dos enfermedades. Lewis defendió en 1938 un continuo. Kiloh y Garside reanalizaron sus casos en 1977 y hallaron dos grupos '
             'y una distribución bimodal.', 'E4 · %s · %s; Atlas clínico-geométrico, p. 17' % (r('Kiloh 1977', 'Shorter 2007'), p('separar'))),
            ('Si conviene recuperar la depresión neurótica. Ghaemi propone criterios para cuadros crónicos, ansiosos y con ánimo reactivo que no '
             'llegan a episodio mayor. Kessing no halla en el curso apoyo para volver a ese sistema.',
             'E6 frente a E4 · %s frente a %s · %s' % (r('Ghaemi 2008'), r('Kessing 2004'), p('neurotica'))),
            ('Si la melancolía debe volver a ser un diagnóstico y no un especificador. La propuesta se expone en el Atlas clínico-geométrico y '
             'se desarrolla en el capítulo 4.', 'E6 · %s · Atlas clínico-geométrico, p. 15' % r('Parker 2010', 'Fink 2007')),
            ('La respuesta a la imipramina: 14 de 15 pacientes endógenos frente a 16 de 32 neuróticos. La muestra es pequeña y no se '
             'conoce por esta fuente si hubo comparación con placebo.', 'E5 · %s · %s' % (r('Shorter 2007'), p('separar')))]),
        ('Abierto', [
            ('Cuánto del mal pronóstico atribuido a lo neurótico corresponde al carácter. Diecinueve de los 24 pacientes con componente '
             'caracterológico tuvieron mal desenlace social, frente a 7 de 66 sin él.',
             'Empírica · E4 · %s · %s' % (r('Akiskal 1978'), p('neurotica'))),
            ('Por qué la depresión neurótica reingresa más que la endógena si se la consideraba más leve. El registro cuenta reingresos, que '
             'dependen también del apoyo y del uso de servicios.', 'E4 · %s · %s' % (r('Kessing 2004'), p('separar'))),
            ('Qué lugar ocupa hoy el desencadenante. Los manuales no lo usan para clasificar, y su ausencia tampoco demuestra '
             'endogeneidad.', 'Interpretación · %s' % p('manuales', 'separar')),
            ('Si un marcador biológico puede devolver nombre propio a una forma. La prueba de dexametasona se validó frente al juicio '
             'clínico, y ninguna la ha sustituido en los manuales.', 'Interpretación · %s · capítulos 4 y 13' % r('Carroll 1981'))])],
             'Resumen de las %s  |  Relación con las pp. 15–17 del Atlas clínico-geométrico del espectro afectivo' % p('separar', 'neurotica'))


def sintesis3(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 3  ·  SÍNTESIS', 'Heterogeneidad: muchas depresiones bajo una puntuación',
             'Los pacientes se parecen poco entre sí, las escalas preguntan cosas distintas y la definición del caso cambia hasta el resultado '
             'genético.',
             'Una puntuación total sirve para seguir a un paciente. No sirve para suponer que dos pacientes con la misma cifra tienen la misma '
             'enfermedad, ni que dos estudios con escalas o definiciones distintas hablan de lo mismo.', [
        ('Establecido', [
            ('En STAR*D, 3.703 personas presentaban 1.030 perfiles de síntomas. El 48,6 % de los perfiles pertenecía a una sola persona, y el más '
             'común reunía al 1,8 %.', 'Empírica · E4 · %s · %s' % (r('Fried y Nesse 2015a'), p('perfiles'))),
            ('Siete escalas de uso común suman 52 síntomas con un solapamiento medio de 0,36. El 40 % aparece en una sola.',
             'Empírica · E4 · %s · %s' % (r('Fried 2017'), p('escalas'))),
            ('En 34 análisis de variables latentes, 62 de las 71 diferencias entre clases seguían la gravedad. No surgieron subtipos de '
             'síntomas estables.', 'Empírica · E2 · %s · %s' % (r('van Loo 2012'), p('clases'))),
            ('La definición del caso altera la genética. La heredabilidad por SNP va del 11 %, con un autoinforme, al 32 %, '
             'con criterios completos y recurrencia.', 'Empírica · E4 · %s · Atlas clínico-geométrico, p. 536' % r('Cai 2020')),
            ('De los diez loci de la definición mínima que se replicaron en la estricta, los diez aparecían también en neuroticismo, '
             'tabaquismo, esquizofrenia y búsqueda de ayuda sin depresión.', 'Empírica · E4 · %s' % r('Cai 2020'))]),
        ('En discusión', [
            ('Si basta la gravedad. La estadística ordena a los pacientes de menos a más, pero solo seis de los 34 análisis midieron '
             'los síntomas en sus dos direcciones, incluidos el aumento de peso y la hipersomnia.', 'E2 · %s · %s' % (r('van Loo 2012'), p('clases'))),
            ('Si la atipicidad es un eje propio. Dos estudios de población la separaron de la gravedad, uno de ellos con apoyo de los gemelos.',
             'E4 · %s · %s' % (r('Kendler 1996', 'Sullivan 1998'), p('ejes'))),
            ('Si hay que abandonar la puntuación total. Los síntomas difieren en heredabilidad, factores de riesgo y efecto sobre la función, y '
             'la suma los iguala.', 'E6 · %s · %s' % (r('Fried y Nesse 2015b', 'Fried 2015'), p('escalas'))),
            ('Cuánto de lo que miden los ensayos es efecto adverso. Seis de los nueve criterios del DSM-5 pueden deberse también al '
             'antidepresivo.', 'E6 · %s · %s' % (r('Fried y Nesse 2015b'), p('escalas'))),
            ('Muestras enormes o fenotipo fino. A igual tamaño, 50.000 personas, la definición estricta predijo mejor la depresión mayor; las '
             'definiciones mínimas ganan solo por número.', 'E4 · %s' % r('Cai 2020'))]),
        ('Abierto', [
            ('Si tratar por síntomas o por formas mejora los resultados. La heterogeneidad lo sugiere, pero no lo prueba.',
             'Hipótesis · %s · capítulos 15 y 16' % p('perfiles')),
            ('Qué separa de verdad unas formas de otras. Las nueve diferencias ajenas a la gravedad se concentran en el peso, el sueño y la '
             'fatiga, los síntomas que distinguen lo atípico de lo melancólico.',
             'E2 · %s · %s; capítulos 4 y 7' % (r('van Loo 2012'), p('clases'))),
            ('Si la quimera es un artefacto del recuento o un hecho clínico. La diversidad de perfiles depende del grano con que se cuenten: 170 '
             'combinaciones de criterios o 1.030 de síntomas.',
             'E4 · %s · %s' % (r('Zimmerman 2015', 'Fried y Nesse 2015a'), p('combinaciones', 'perfiles'))),
            ('Qué escala elegir. El análisis de contenido no compara sensibilidad al cambio ni valor pronóstico, y esa comparación queda para el '
             'capítulo 15.', 'Laguna de estas fuentes · %s' % p('escalas'))])],
             'Resumen de las %s  |  Datos genéticos de %s, con lámina en la p. 536 del Atlas clínico-geométrico' % (
                 p('perfiles', 'escalas', 'clases', 'ejes'), r('Cai 2020')))
