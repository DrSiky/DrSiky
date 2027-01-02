"""Capítulo 16, fármacos y psicoterapia, forma por forma: elección, costes, monografías, psicoterapias, potenciación y acción rápida.

Leídos a texto completo: CANMAT 2024, Cipriani 2018, Cuijpers 2021, Gillman 2007, Kamp 2024, Taylor 2014, Mertens 2026, Rucker 2026, Arnow 2015 y las fichas
técnicas de la FDA, la EMA y la AEMPS. El resto se cita por su resumen. En las psicoterapias, las razones son las inversas de las publicadas, que
comparaban el cuidado habitual con cada terapia. Las fichas de cada fármaco se leen por separado y sus discrepancias se señalan."""
import math
from consulta import consulta
from lienzo import (Hoja, cita, mezcla, ancho, M0, M1, CIRUELA, TINTA, GRIS, LINEA, VINO, OCRE, SALVIA, AZUL, HUMO, BLANCO, REG, MED, NEG)
from laminas_reproductiva import _bosque, coma
from laminas_curso import _ejes
from laminas_mixta import _pal
from laminas_sintesis import _r, p, sintesis

XF, XT = 772, 796
T0, T1, TC = 136, 628, 650
CAP = 'CAP. 16  ·  FÁRMACOS Y PSICOTERAPIA, FORMA POR FORMA'
CARRIL = (('Registro', AZUL), ('Ensayos', SALVIA), ('Guías', OCRE))


def _k(n, *et):
    return [cita(e, n) for e in et]


def _banda(h, y0, a0, a1, marcas, carriles, alto=44):
    """Tres carriles de fechas. Cada hito = (año, rótulo, lado); lado i (a la derecha del punto), d (a la izquierda) o c (encima)."""
    x0, x1 = M0 + 92, XF - 26
    X = lambda v: x0 + (x1 - x0) * (v - a0) / (a1 - a0)
    fin = y0 + alto * 3
    for m in marcas:
        h.linea(X(m), y0, X(m), fin, mezcla(HUMO, .45), .7)
        h.t(X(m), fin + 14, str(m), REG, 9.8, GRIS, 'c')
    for i, ((nom, col), hitos) in enumerate(zip(CARRIL, carriles)):
        y = y0 + alto * i + alto / 2
        h.caja(M0 + 14, y - alto / 2 + 3, XF - 14, y + alto / 2 - 3, mezcla(col, .07), r=4)
        h.t(M0 + 22, y + 4, nom, NEG, 11, col)
        for v, s, lado in hitos:
            h.punto(X(v), y + (6 if lado == 'c' else 0), 5, col)
            if lado == 'c':
                h.t(X(v), y - 5, s, REG, 10, TINTA, 'c')
            else:
                h.t(X(v) + (10 if lado == 'i' else -10), y + 4, s, REG, 10, TINTA, lado)


def _rama(h, x0, x1, y0, paso, filas, lo=1, hi=10000, tam=11):
    """Receptorama: cuanto más larga la línea, menor es la Ki y mayor la afinidad. filas = (sitio, Ki en nM, acción, color)."""
    X = lambda k: x0 + (x1 - x0) * math.log(hi / k) / math.log(hi / lo)
    yb = y0 + paso * (len(filas) - 1) + 16
    q = lo
    while q <= hi:
        h.linea(X(q), y0 - 14, X(q), yb, mezcla(HUMO, .5), .7)
        h.t(X(q), yb + 14, ('1.000' if q == 1000 else '%d' % q if q >= 1 else coma(q, 1)) if q < 10000 else '10.000', REG, 9.8, GRIS, 'c')
        q *= 10
    for i, (nom, k, acc, col) in enumerate(filas):
        y = y0 + i * paso
        h.t(x0 - 12, y + 4, nom, MED, tam, TINTA, 'd')
        h.linea(x0, y, X(k), y, mezcla(col, .5), 3)
        h.punto(X(k), y, 6.4, col)
        s = '%s nM' % ('más de 10.000' if k >= 10000 else ('%d.%03d' % divmod(k, 1000) if k >= 1000 else coma(k, 0 if k == int(k) else (2 if k < 1 else 1))))
        tx = GRIS if col == HUMO else col
        h.t(X(k) + 12, y + 4, s, NEG, 10.8, tx)
        if acc:
            h.t(X(k) + 18 + ancho(s, NEG, 10.8), y + 4, acc, REG, 10.2, GRIS)
    return yb


def eleccion(c, n):
    ca, ci = _k(n, 'Lam 2024', 'Cipriani 2018')
    h = Hoja(c, n, CAP, 'La gravedad decide con qué se empieza',
             'En la depresión leve, la psicoterapia va primero. En la moderada valen las dos opciones, y en la grave se combinan. La psicosis y el peligro inmediato tienen reglas propias.',
             f'E · {ca} (CANMAT, 2024; E1), {ci} (metaanálisis en red, 2018; E2). El orden de las líneas es el de la guía canadiense')
    h.panel(M0, T0, XF, T1, f'Con qué empezar, según la guía canadiense ({ca})')
    w = (XF - M0 - 36 - 40) / 5
    for i, (a, b, col) in enumerate([
            ('Leve', 'Psicoterapia o fármaco. Se prefiere la psicoterapia si está al alcance.', SALVIA), ('Moderada', 'Psicoterapia o fármaco. Puede valorarse la combinación.', AZUL),
            ('Grave', 'Fármaco y psicoterapia a la vez.', OCRE), ('Psicótica', 'Antidepresivo con antipsicótico.', mezcla(VINO, .85)),
            ('Riesgo vital', 'Terapia electroconvulsiva sin esperar.', CIRUELA)]):
        x = M0 + 18 + i * (w + 10)
        h.caja(x, 180, x + w, 296, mezcla(col, .12), r=6)
        h.caja(x, 180, x + w, 206, col, r=6)
        h.t(x + w / 2, 198, a, NEG, 12.4, BLANCO, 'c')
        h.parrafo(x + 10, 226, w - 18, b, REG, 11.4, 15.4, TINTA, 5)
    h.t(M0 + 18, 324, 'Líneas de tratamiento', NEG, 12.8, CIRUELA)
    xs = (M0 + 18, M0 + 104, M0 + 330)
    h.t(xs[1], 344, 'Psicoterapia', NEG, 11.2, VINO)
    h.t(xs[2], 344, 'Fármaco', NEG, 11.2, VINO)
    for y, l, a, b in [
            (352, 'Primera', 'Cognitivo-conductual, interpersonal y activación conductual.',
             'ISRS (los seis). Venlafaxina, desvenlafaxina, duloxetina, milnaciprán y levomilnaciprán. Bupropión, mirtazapina, mianserina, vortioxetina, vilazodona y agomelatina.'),
            (430, 'Segunda', 'CBASP, atención plena, resolución de problemas, psicodinámica breve y transdiagnóstica.',
             'Tricíclicos, moclobemida, trazodona, quetiapina, dextrometorfano con bupropión, nefazodona y selegilina transdérmica.'),
            (508, 'Tercera', 'Aceptación y compromiso, psicodinámica larga, metacognitiva y entrevista motivacional.', 'Fenelzina, tranilcipromina y reboxetina.')]:
        h.linea(M0 + 18, y, XF - 18, y)
        h.t(xs[0], y + 21, l, NEG, 12, CIRUELA)
        h.parrafo(xs[1], y + 21, 208, a, REG, 11.4, 15.6, TINTA, 4)
        h.parrafo(xs[2], y + 21, XF - 18 - xs[2], b, REG, 11.4, 15.6, TINTA, 4)
    h.linea(M0 + 18, 586, XF - 18, 586)
    h.t(M0 + 18, 607, 'CBASP: psicoterapia por análisis cognitivo-conductual, ideada para la depresión crónica (%s)' % p('cbasp'), REG, 10.6, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Lo que ordena las líneas', 'Pesan la eficacia, la tolerancia y la experiencia de uso. Un tricíclico está en segunda línea por sus riesgos y no por ser más débil.'),
        ('Ventajas pequeñas', f'La guía da a ocho fármacos de cinco a diez puntos más de respuesta. Las diferencias se ven en la {p("magnitud")}.'),
        ('Qué cambia la elección', 'El dolor orienta a la duloxetina. La queja cognitiva, a la vortioxetina o el bupropión. El temor a la disfunción sexual, al bupropión, la mirtazapina o la '
         f'agomelatina, entre otros ({ca}), y también a la trazodona ({p("trazodona")}).'),
        ('Qué no la cambia', f'Los especificadores melancólico y atípico no tienen un fármaco recomendado. En su última revisión, CANMAT no halló pruebas nuevas para cambiarlo ({ca}). Los ensayos están en la {p("subtipos")}.'),
        ('Cuándo se revisa', f'Una mejoría del 20 % o más a las cuatro semanas anuncia respuesta. Sin ella, se ajusta el plan ({ca}).')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Guía · E1', 'La elección inicial depende más de la gravedad, el riesgo y la preferencia que del nombre del fármaco.'),
        ('Qué no demuestra', 'Límite', 'Que el primer tratamiento sea el mejor para esa persona. Las guías ordenan medias de ensayos y excluyen a muchos pacientes reales.'),
        consulta(h)])
    ra, ml = _k(n, 'Malhi 2020', 'Malhi 2026')
    h.franja('No todas las guías coinciden', f'La de Australia y Nueva Zelanda empieza por el estilo de vida y la psicoterapia, y después elige entre escitalopram, venlafaxina, vortioxetina, agomelatina, mirtazapina, '
             f'bupropión y amitriptilina ({ra}). Tanta diferencia sugiere que ninguna estrategia es claramente superior ({ml}).', 'Guía · E1; experto · E6', f'{ra} (RANZCP, 2020; E1), {ml} (2026; E6)')
    c.showPage()


def matriz(c, n):
    ca, = _k(n, 'Lam 2024')
    h = Hoja(c, n, CAP, 'Cada forma, con lo que ha ganado y lo que ha fallado',
             'La depresión mayor se trata como una sola. Separada por formas, aparecen tratamientos con ensayos propios y también fracasos que la media esconde.',
             f'E · cada fila resume una lámina de la obra, con sus fuentes y su nivel de evidencia en la página indicada; {ca} (CANMAT, 2024; E1)')
    h.caja(M0, T0, M1, T1, BLANCO, LINEA, r=8)
    xs = (M0 + 18, M0 + 178, M0 + 590, M1 - 18)
    for x, s, al in ((xs[0], 'Forma', 'i'), (xs[1], 'Superó a su comparador en ensayos', 'i'), (xs[2], 'No lo ha demostrado, o tiene un límite', 'i'), (xs[3], 'Lámina', 'd')):
        h.t(x, 160, s, NEG, 12, CIRUELA, al)
    filas = [
        ('Melancólica', 'El tricíclico superó al ISRS, también en quienes no eran melancólicos.', 'Ningún fármaco es propio de la melancolía definida por el DSM.', p('respuesta')),
        ('Psicótica', 'Antidepresivo con antipsicótico, mejor que uno solo.', 'El antipsicótico solo no se distinguió del placebo.', p('agudo')),
        ('Persistente', 'Antidepresivo a corto plazo. Fármaco y CBASP desde el principio.', 'Ninguna clase es claramente más eficaz.', p('cronicofarmaco', 'cbasp')),
        ('Ansiosa', '(Sin ensayo propio.) Los fármacos habituales, con remisión más lenta.', 'No hay un antidepresivo propio.', p('ansiosa')),
        ('Atípica', 'Fenelzina, superior a la imipramina.', 'Al retirarla recayeron casi nueve de cada diez.', p('atipica')),
        ('Mixta', 'Dos antipsicóticos, a seis semanas.', 'Sin ensayos largos ni comparación con un antidepresivo.', p('mixtaensayos')),
        ('Subumbral', 'La psicoterapia previene episodios durante un año.', 'El antidepresivo no mostró beneficio en la depresión menor.', p('bajoumbral')),
        ('Duelo prolongado', 'Psicoterapia dirigida al duelo.', 'El citalopram no alivia el duelo, aunque ayuda a la depresión que lo acompaña.', p('prolongado')),
        ('Premenstrual', 'ISRS, con más efecto si se toman a diario.', 'La píldora con drospirenona ayuda, con pruebas de baja calidad.', p('premenstrual')),
        ('Posparto', 'Zuranolona, con efecto al tercer día.', 'La brexanolona se retiró en Estados Unidos en 2025.', p('posparto')),
        ('Perimenopausia', 'Estradiol, en dos ensayos pequeños.', 'Que sea un antidepresivo en la depresión mayor.', p('perimenopausia')),
        ('Niños y adolescentes', 'Fluoxetina.', 'La terapia cognitiva sola no se distinguió con claridad del placebo.', p('jovenes')),
        ('Mayores', 'Añadir aripiprazol mejoró el bienestar más que cambiar a bupropión.', 'Añadir bupropión produjo más caídas.', p('mayores')),
        ('Enfermedad coronaria', 'Sertralina y citalopram, sobre todo si es recurrente.', 'Tratar la depresión no ha alargado la vida del coronario.', p('cuerpotrata')),
        ('Estacional', 'Bupropión antes del invierno. Luz intensa cuando ya ha empezado.', 'Que falte luz en la causa.', p('estacional'))]
    paso = 29.4
    for i, (a, b, d, pag) in enumerate(filas):
        y = 172 + i * paso
        h.linea(M0 + 12, y, M1 - 12, y, mezcla(LINEA, .8), .8)
        h.t(xs[0], y + 19, a, NEG, 11.8, VINO)
        h.punto(xs[1] - 12, y + 15, 4.4, HUMO if b[0] == '(' else SALVIA)
        h.t(xs[1], y + 19, b, REG, 11.8, TINTA, maxw=390)
        h.punto(xs[2] - 12, y + 15, 4.4, None, OCRE, 1.6)
        h.t(xs[2], y + 19, d, REG, 11.8, TINTA, maxw=434)
        h.t(xs[3], y + 19, pag, MED, 11, CIRUELA, 'd')
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E2 y E3', 'La forma cambia el tratamiento en la psicótica, la crónica, la mixta, la puerperal, la estacional y el duelo prolongado.'),
        ('Qué no demuestra', 'Límite', f'Que cada forma tenga su fármaco. CANMAT no da una recomendación específica para la melancólica ni la atípica ({ca}), y muchas filas descansan en uno o dos ensayos.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('McHugh 2013',))
    h.franja('Lo que se prefiere', 'En 34 estudios de distintos trastornos psiquiátricos, tres de cada cuatro adultos prefirieron la psicoterapia al fármaco (75 %; IC 95 %: 69 a 80) ({0}). La preferencia se pregunta antes de elegir. No indica cuál será más eficaz.'.format(*fr),
             'Empírica · E2', '{0} (34 estudios, 2013; E2)'.format(*fr))
    c.showPage()


def subtipos(c, n):
    ar, uh, ca = _k(n, 'Arnow 2015', 'Uher 2011', 'Lam 2024')
    h = Hoja(c, n, CAP, 'El apellido no elige el antidepresivo',
             'Melancólica, ansiosa y atípica se solapan en un tercio de los pacientes. En dos ensayos, ninguna orientó con firmeza la elección entre los fármacos comparados.',
             f'E · {ar} (iSPOT-D, 1.008 pacientes, 2015; E3, análisis exploratorio, con datos de STAR*D), {uh} (GENDEP, 811 pacientes, 2011; E3, asignación aleatoria parcial), {ca} (CANMAT, 2024; E1)')
    h.panel(M0, T0, XF, T1, f'Cuántos pacientes cumplen cada subtipo, y cuántos varios a la vez ({ar})')
    xs, x0, an = (M0 + 58, M0 + 130, M0 + 202), 330, 330
    for x, s, col in zip(xs, ('Melancólica', 'Ansiosa', 'Atípica'), (CIRUELA, AZUL, SALVIA)):
        h.t(x, 184, s, NEG, 11, col, 'c')
    h.punto(x0 + 6, 180, 5, VINO)
    h.t(x0 + 16, 184, 'iSPOT-D (1.006 con subtipo registrado)', NEG, 11, VINO)
    h.punto(x0 + 246, 180, 5, HUMO)
    h.t(x0 + 256, 184, 'STAR*D, primer paso (2.874)', NEG, 11, GRIS)
    X = lambda v: x0 + an * v / 35
    for i, (m, z, a, v, q) in enumerate([(0, 0, 0, 253, 958), (0, 0, 1, 153, 192), (0, 1, 0, 130, 817), (1, 0, 0, 107, 169), (0, 1, 1, 131, 232), (1, 0, 1, 71, 26), (1, 1, 0, 54, 390),
                                         (1, 1, 1, 107, 90)]):
        y = 211 + i * 31
        on = [x for x, s in zip(xs, (m, z, a)) if s]
        if len(on) > 1:
            h.linea(on[0], y, on[-1], y, TINTA, 2)
        for x, s, col in zip(xs, (m, z, a), (CIRUELA, AZUL, SALVIA)):
            h.punto(x, y, 7, col if s else mezcla(HUMO, .35))
        if not on:
            h.t(x0 - 14, y + 4, 'ninguno', MED, 10.6, GRIS, 'd')
        for dy, k, tot, col in ((-11, v, 1006, VINO), (1, q, 2874, HUMO)):
            pc = 100 * k / tot
            h.caja(x0, y + dy, X(pc), y + dy + 10, col, r=1.5)
            h.t(X(pc) + 7, y + dy + 9, '%.0f %%' % pc, NEG if col == VINO else MED, 10.4, VINO if col == VINO else GRIS)
    h.linea(M0 + 18, 456, XF - 18, 456)
    h.t(M0 + 18, 477, f'Remisión a las ocho semanas en iSPOT-D ({ar})', NEG, 12.4, CIRUELA)
    for i, (v, s) in enumerate((('40 %', 'sin ningún subtipo'), ('37 %', 'con uno o más'), ('34 %', 'con más de uno'))):
        x = M0 + 18 + i * 108
        h.t(x, 512, v, NEG, 24, VINO)
        h.t(x, 530, s, REG, 10.8, TINTA)
    h.parrafo(M0 + 18, 556, 310, 'Las diferencias no fueron significativas, y el subtipo no modificó el efecto de escitalopram, sertralina o venlafaxina.', REG, 11.4, 15.6, TINTA, 3)
    xg = 400
    h.linea(xg - 18, 468, xg - 18, T1 - 14)
    h.t(xg, 477, f'Escitalopram o nortriptilina, en GENDEP ({uh})', NEG, 12.4, CIRUELA)
    for i, (a, b, col) in enumerate((('Melancólica', 'Algo peor con escitalopram. La interacción con el fármaco no fue significativa en la medida principal.', CIRUELA),
                                     ('Ansiosa', 'No predijo el resultado principal.', AZUL),
                                     ('Atípica', 'Sin relación con el resultado de ninguno de los dos.', SALVIA))):
        y = (499, 553, 584)[i]
        h.t(xg, y, a, NEG, 11.6, col)
        h.parrafo(xg + 82, y, XF - 18 - xg - 82, b, REG, 11.4, 15.6, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Los subtipos no son cajones', f'iSPOT-D reunió a 1.008 pacientes, y en dos faltaba el subtipo. De los 1.006 restantes, el 39 % tenía uno solo, el 36 % más de uno y el 25 % ninguno ({ar}). Comparar uno con todos los demás mezcla a quienes comparten rasgos.'),
        ('Qué se comparó', f'iSPOT-D asignó al azar tres fármacos parecidos, con dosis medias bajas: 12 mg de escitalopram, 61 de sertralina y 83 de venlafaxina. A esa dosis, la venlafaxina puede '
         f'actuar solo como serotoninérgico ({ar}).'),
        ('El tricíclico, aparte', f'GENDEP sí incluyó uno, pero solo 468 de los 811 pacientes se asignaron al azar ({uh}). La ventaja del tricíclico se discute en la {p("respuesta")}.'),
        ('Lo que dice la guía', f'CANMAT no recomienda un fármaco propio para la melancólica ni para la atípica ({ca}).')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Ensayo · E3', 'Entre antidepresivos de primera línea, saber si la depresión es melancólica, ansiosa o atípica no ayuda a escoger uno.'),
        ('Qué no demuestra', 'Límite', 'Que ningún subtipo importe. iSPOT-D no incluyó la forma psicótica, los IMAO ni la terapia electroconvulsiva, y duró ocho semanas.'),
        consulta(h)])
    c.showPage()


def costes(c, n):
    pe, pi, re, os, ca = _k(n, 'Petimar 2024', 'Pillinger 2025', 'Reichenpfader 2014', 'Ostinelli 2026', 'Lam 2024')
    h = Hoja(c, n, CAP, 'Con eficacias parecidas, deciden el peso, el sexo y el corazón',
             'Las diferencias entre antidepresivos son más nítidas en sus efectos adversos que en su eficacia. Casi todas se han medido en semanas, y muchos pacientes los toman durante años.',
             f'E · {pe} (emulación de ensayo, 183.118 pacientes, 2024; E4), {pi} (metaanálisis en red, 58.534, 2025; E2), {re} (2014; E2), {os} (datos individuales, 2026; E2), {ca} (2024; E1), {cita("Fagiolini 2023", n)} (2023; E6)')
    h.panel(M0, T0, XF, T1, f'Peso a los seis meses frente a sertralina, en kilos, e intervalo del 95 % ({pe})')
    _bosque(h, 170, 400, 198, 27, [
        ('Escitalopram', None, .41, .31, .52, VINO), ('Paroxetina', None, .37, .20, .54, VINO), ('Duloxetina', None, .34, .22, .44, VINO), ('Venlafaxina', None, .17, .03, .31, OCRE),
        ('Citalopram', None, .12, .02, .23, OCRE), ('Fluoxetina', None, -.07, -.19, .04, GRIS), ('Bupropión', None, -.22, -.33, -.12, SALVIA)], -.4, .6, (-.4, -.2, 0, .2, .4, .6), 0, False)
    h.linea(M0 + 18, 410, XF - 18, 410)
    w = (XF - M0 - 36 - 28) / 3
    for i, (a, col, b) in enumerate([
            ('Cuerpo, a ocho semanas', OCRE, f'Entre agomelatina y maprotilina hay unos 4 kg. Entre nortriptilina y doxepina, más de 11 mmHg de sistólica. Paroxetina, duloxetina, desvenlafaxina y venlafaxina '
             f'suben el colesterol, y la duloxetina también la glucosa ({pi}).'),
            ('Sexo', VINO, f'El bupropión causa menos disfunción, y el escitalopram y la paroxetina más, con certeza baja ({re}). CANMAT añade como más favorables mirtazapina, vortioxetina, agomelatina, vilazodona y '
             f'desvenlafaxina ({ca}). La trazodona también afecta poco ({cita("Fagiolini 2023", n)}; {p("trazodona")}).'),
            ('Corazón', AZUL, f'El QTc corregido por Fridericia subió 8,7 ms con escitalopram (1,6 a 15,8) y 5,3 con amitriptilina (0,8 a 9,8). Los episodios cardíacos graves precoces apenas variaron: 0,01 puntos ({os}).')]):
        x = M0 + 18 + i * (w + 14)
        h.caja(x, 424, x + w, 616, mezcla(col, .09), r=6)
        h.t(x + 12, 446, a, NEG, 12.4, col)
        h.parrafo(x + 12, 466, w - 22, b, REG, 11.4, 15.8, TINTA, 9)
    h.columna(XT, T0, M1, T1, [
        ('Cómo se midió el peso', f'Son historias clínicas electrónicas, analizadas como si fueran un ensayo. La adherencia a los seis meses fue baja, y eso acorta las diferencias ({pe}).'),
        ('Media y riesgo', f'Medio kilo de media puede esconder a pocas personas que ganan mucho. Con escitalopram, paroxetina y duloxetina, el riesgo de engordar un 5 % subió entre un 10 y un 15 %. Con bupropión bajó un 15 % ({pe}).'),
        ('La mirtazapina', f'No entró en esa comparación. Su aumento de peso está en la {p("mirtazapina")}.'),
        ('Lo que apenas cambia', f'El metaanálisis en red no halló efectos clínicamente importantes sobre el QTc, el sodio, el potasio ni las enzimas hepáticas a corto plazo ({pi}).'),
        ('Lo que falta', 'Los ensayos duran semanas. No informan bien del peso ni de la vida sexual tras años de tratamiento.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2 y E4', 'Los antidepresivos se distinguen por su efecto en el peso, la tensión y el pulso. El bupropión es el más favorable para el peso.'),
        ('Qué no demuestra', 'Límite', 'Que el promedio prediga lo que le pasará a una persona. La vida sexual se ha medido peor que el peso, y las pruebas son de certeza baja.'),
        consulta(h)])
    c.showPage()


GILL = [('Clomipramina', .14, 54, 15, 32, 25, 35), ('Imipramina', 7, 60, 40, 32, 46, 80), ('Amitriptilina', 20, 50, 1, 27, 18, 29), ('Doxepina', 68, 29.5, .24, 24, 83, 25),
        ('Dosulepina', 78, 70, 4, 400, 38, 260), ('Nortriptilina', 100, 10, 6.3, 55, 37, 44), ('Desipramina', 18, .83, 110, 100, 100, 280)]


def triciclicos(c, n):
    gi, ap, an, tr, fa, re, am, ca, k24, a00, un = _k(n, 'Gillman 2007', 'FDA aprobaciones', 'AEMPS Anafranil', 'AEMPS Tryptizol', 'FDA Anafranil', 'AEMPS registro', 'FDA Pamelor', 'Lam 2024', 'Kamp 2024',
                                              'Anderson 2000', 'Undurraga 2020')
    h = Hoja(c, n, CAP, 'Los tricíclicos no son un solo fármaco',
             'La clomipramina es sobre todo serotoninérgica y la desipramina, noradrenérgica. Lo que comparten, bloquear la histamina, la acetilcolina y el receptor α1, explica buena parte de su coste.',
             f'F · {ap}, {re}, {fa}, {am}, {an}, {tr} (fichas y registros)  |  H · {gi} (revisión farmacológica, 2007; E6)  |  E · {a00} (2000; E2), {un} (2020; E2), {k24} (2024; E2), {ca} (2024; E1)')
    h.panel(M0, T0, XF, T1, f'Afinidad en receptores humanos clonados: Ki en nM; cuanto más oscuro, más afín ({gi})')
    cols = ['Recaptación\nde serotonina', 'Recaptación de\nnoradrenalina', 'Histamina\nH1', 'Adrenérgico\nα1', 'Muscarínico', '5-HT2A']
    x0, w, y0, a = M0 + 116, 98, 206, 27
    for j, s in enumerate(cols):
        for q, l in enumerate(s.split('\n')):
            h.t(x0 + w * j + w / 2, 186 + 12.5 * q, l, MED, 10.2, GRIS, 'c')
    for i, f in enumerate(GILL):
        y = y0 + i * a
        h.t(x0 - 10, y + 18, f[0], NEG, 11.4, TINTA, 'd')
        for j, v in enumerate(f[1:]):
            k = min(1, max(.05, (3 - math.log10(v)) / 3.6))
            h.caja(x0 + w * j + 2, y + 2, x0 + w * (j + 1) - 2, y + a - 2, mezcla(CIRUELA if j < 2 else VINO, k if k > .6 else k * .8), r=3)
            h.t(x0 + w * j + w / 2, y + 18, coma(v, 0 if v == int(v) else (2 if v < 1 else 1)), NEG, 11.2, BLANCO if k > .6 else TINTA, 'c')
    h.t(M0 + 18, 412, 'Una Ki puede variar diez veces de un laboratorio a otro: vale el perfil y no el decimal. Los datos de la desipramina proceden de otra serie.', REG, 10.2, GRIS)
    h.linea(M0 + 18, 424, XF - 18, 424)
    _banda(h, 432, 1950, 2028, (1960, 1970, 1980, 1990, 2000, 2010, 2020), [
        [(1958, '1958, imipramina en España', 'c'), (1967, '1967, clomipramina en España', 'i'), (1989, '1989, clomipramina en EE. UU., solo para el TOC', 'i')],
        [(2000, f'2000, frente a ISRS ({a00})', 'd'), (2020, f'2020 ({un})', 'd'), (2024, f'2024 ({k24})', 'c')], [(2024, f'2024, segunda línea ({ca})', 'd')]], 55)
    h.columna(XT, T0, M1, T1, [
        ('Aminas terciarias y secundarias', f'La amitriptilina se convierte en nortriptilina, y la clomipramina en desmetilclomipramina, muy noradrenérgica. El paciente toma un fármaco y recibe dos ({gi}).'),
        ('El metabolismo manda', f'Con 50 mg de nortriptilina, un metabolizador lento de CYP2D6 puede alcanzar la concentración que un ultrarrápido logra con 150 ({gi}).'),
        ('Dos agencias, dos usos', f'La ficha española de la clomipramina incluye la depresión de cualquier causa ({an}). La estadounidense, solo el trastorno obsesivo-compulsivo ({fa}).'),
        ('Más que antidepresivos', f'La amitriptilina está autorizada en España para el dolor neuropático y para prevenir la migraña y la cefalea tensional ({tr}).'),
        ('Mezclas peligrosas', f'Con un IMAO, la clomipramina y la imipramina pueden causar toxicidad serotoninérgica ({gi}).')], 12.4, 17.4)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Mecanicista · E6', 'El nombre de la clase describe una estructura química. Dentro caben un inhibidor de la serotonina y otro de la noradrenalina.'),
        ('Qué no demuestra', 'Límite', 'Que una afinidad sea un efecto. Bloquear un receptor en el laboratorio no asegura que ocurra a la dosis clínica, ni que mejore el ánimo.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Hawton 2010',))
    h.franja('Toxicidad en la sobredosis', 'En Inglaterra, la letalidad de las intoxicaciones fue mucho mayor con los tricíclicos (índice de 13,8) que con la venlafaxina (2,5), la mirtazapina (1,9, con solo 18 muertes) o los ISRS (0,5). Entre los tricíclicos, los más tóxicos fueron la dosulepina y la doxepina ({0}).'.format(*fr),
             'Empírica · E4', '{0} (2000-2006, 2010; E4)'.format(*fr))
    c.showPage()


def tricensayos(c, n):
    k, a, ci, gi, bu, un = _k(n, 'Kamp 2024', 'Anderson 2000', 'Cipriani 2018', 'Gillman 2007', 'Lam 2024', 'Undurraga 2020')
    h = Hoja(c, n, CAP, 'Eficaces y peligrosos: lo que se sabe de cada mitad',
             'Superan al placebo y aventajan a los ISRS en el paciente ingresado. También producen más efectos adversos graves y, según cuál, una sobredosis mucho más mortal.',
             f'E · {k} (metaanálisis, 103 ensayos, 10.590 pacientes, 2024; E2), {a} (102 ensayos, 10.706, 2000; E2), {ci} (2018; E2), {un} (2020; E2), {bu} (2024; E1)  |  H · {gi} (2007; E6)')
    h.panel(M0, T0, XF, T1, f'ISRS frente a tricíclicos: tamaño del efecto e intervalo del 95 % ({a})')
    _bosque(h, 250, 330, 202, 36, [('Todos los ensayos', '102 ensayos', -.03, -.09, .03, GRIS), ('Pacientes ingresados', 'subgrupo', -.23, -.40, -.05, VINO),
                                   ('Frente a amitriptilina', 'subgrupo', -.14, -.25, -.03, VINO)], -.5, .2, (-.4, -.2, 0, .2), 0, False)
    h.t(250, 330, 'mejor el tricíclico', REG, 10.4, VINO)
    h.t(580, 330, 'mejor el ISRS', REG, 10.4, SALVIA, 'd')
    h.linea(M0 + 18, 346, XF - 18, 346)
    h.t(M0 + 18, 368, f'Muertes por sobredosis por millón de recetas ({gi})', NEG, 12.6, CIRUELA)
    x0, x1 = 190, 600
    for i, (nom, v, lo, hi, col) in enumerate([('Dosulepina', 53.3, 50.5, 56.1, VINO), ('Venlafaxina', 13.2, 9.2, 18.5, OCRE), ('Nortriptilina', 5.5, 2.2, 11.4, SALVIA)]):
        y = 393 + 28 * i
        X = lambda q: x0 + (x1 - x0) * q / 60
        h.t(x0 - 12, y + 4, nom, MED, 11.4, TINTA, 'd')
        h.caja(x0, y - 9, X(v), y + 9, mezcla(col, .55), r=3)
        h.linea(X(lo), y, X(hi), y, col, 2)
        h.t(XF - 18, y + 4, f'{coma(v, 1)} ({coma(lo, 1)} a {coma(hi, 1)})', MED, 10.8, col, 'd')
    h.linea(M0 + 18, 474, XF - 18, 474)
    h.t(M0 + 18, 496, f'La concentración en sangre separa el efecto del veneno, en ng/ml ({gi})', NEG, 12.6, CIRUELA)
    X = lambda q: M0 + 40 + (XF - M0 - 80) * q / 1200
    for q0, q1, s, col in [(50, 300, 'intervalo terapéutico', SALVIA), (450, 1000, 'toxicidad', OCRE), (1000, 1200, 'peligro de muerte', VINO)]:
        h.caja(X(q0), 516, X(q1), 552, mezcla(col, .6), r=3)
        h.t((X(q0) + X(q1)) / 2, 538, s, NEG, 11, TINTA, 'c')
    h.linea(X(0), 558, X(1200), 558, GRIS, 1)
    for q in (0, 50, 300, 450, 1000):
        h.linea(X(q), 554, X(q), 562, GRIS, 1)
        h.t(X(q), 577, '1.000' if q == 1000 else str(q), REG, 10.4, GRIS, 'c')
    h.t(M0 + 18, 607, 'Los límites son aproximados y cambian con el fármaco. La amina y su metabolito se suman.', REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Frente al placebo', f'En los ensayos analizados, la escala de Hamilton de 17 ítems bajó 3,77 puntos más (−5,91 a −1,63). Los efectos adversos graves casi se triplicaron: razón de 2,78 (2,18 a 3,55) ({k}).'),
        ('El ciego', f'De 103 ensayos, uno usó placebo activo. Quien nota la boca seca adivina qué toma. Todos tenían alto riesgo de sesgo ({k}).'),
        ('Otra lectura', f'En la red de Cipriani, la amitriptilina tuvo la mayor razón de respuesta: 2,13. La clomipramina, 1,49 y más abandonos que el placebo ({ci}).'),
        ('El ingresado', f'La ventaja sobre los ISRS en el hospital es de 0,23 desviaciones ({a}). En otro metaanálisis, el tricíclico superó al ISRS en melancólicos y en los demás ({un}).'),
        ('Lugar actual', f'Segunda línea. CANMAT los considera útiles en la depresión resistente, y la medida de la concentración, una ayuda ({bu}).')], 12.4, 17.4)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'Los tricíclicos superan al placebo a corto plazo y se toleran peor que los ISRS. En el ingresado podrían ser más eficaces.'),
        ('Qué no demuestra', 'Límite', 'Que su ventaja compense el riesgo. Ningún ensayo del metaanálisis pasó de doce semanas, y la certeza fue baja o muy baja.'),
        consulta(h)])
    c.showPage()


def imao(c, n):
    gp, su, ri, ul, fp, at, fn, am, fe, ap, qu, st, ca = _k(n, 'Giménez-Palomo 2024', 'Suchting 2021', 'Ricken 2017', 'Ulrich 2020', 'FDA Parnate', 'AEMPS tranilcipromina', 'FDA Nardil', 'AEMPS Manerix', 'FDA Emsam',
                                                      'FDA aprobaciones', 'Quitkin 1990', 'Stewart 1997', 'Lam 2024')
    h = Hoja(c, n, CAP, 'Los inhibidores de la monoaminooxidasa, eficaces y olvidados',
             'Superan al placebo y resisten la comparación con otros antidepresivos. Los apartó el miedo a la crisis hipertensiva, que exige dieta y vigilar cada interacción.',
             f'E · {gp} (83 ensayos, 2024; E2), {su} (red, 52 ensayos, 2021; E2), {ri} (2017; E2), {ul} (2020; E2), {qu}, {st} (E3), {ca} (2024; E1)  |  F · {ap}, {fp}, {at}, {fn}, {am}, {fe}')
    h.panel(M0, T0, XF, T1, 'Tranilcipromina: razón de posibilidades de respuesta e intervalo del 95 %')
    e = math.exp
    _bosque(h, 268, 320, 204, 38, [
        ('Frente al placebo', f'4 estudios ({ri})', e(.509), e(.026), e(.993), SALVIA), ('Frente a otros antidepresivos', f'10 estudios ({ri})', e(.208), e(-.128), e(.544), GRIS),
        ('Frente a tricíclicos', f'8 estudios ({ul})', e(.480), e(.105), e(.857), SALVIA)], .7, 3, (1, 2, 3), 1)
    h.linea(M0 + 18, 332, XF - 18, 332)
    xs = (M0 + 18, M0 + 142, M0 + 262, M0 + 404)
    for x, s in zip(xs, ('Fármaco', 'Dosis al día', 'Enzima', 'Lo que dice la ficha')):
        h.t(x, 351, s, NEG, 11.2, VINO)
    for i, (a, b, d, t) in enumerate([
            ('Tranilcipromina', '20 a 60 mg', 'A y B, irreversible', f'España: tras fracasar dos antidepresivos, uno tricíclico ({at})'),
            ('Fenelzina', '45 a 90 mg', 'A y B, irreversible', f'Depresión «atípica», «no endógena» o «neurótica» ({fn})'),
            ('Moclobemida', '300 a 600 mg', 'A, reversible', f'Depresión mayor, después de las comidas ({am})'),
            ('Selegilina en parche', '6 a 12 mg', 'A y B en el cerebro', f'Dieta solo desde 9 mg ({fe})')]):
        y = 358 + i * 23
        h.linea(M0 + 18, y, XF - 18, y, mezcla(LINEA, .8), .8)
        h.t(xs[0], y + 16, a, NEG, 11, TINTA)
        for x, s in zip(xs[1:], (b, d, t)):
            h.t(x, y + 16, s, REG, 10.8, TINTA, maxw=XF - 14 - x)
    h.linea(M0 + 18, 452, XF - 18, 452)
    _banda(h, 460, 1957, 2028, (1960, 1970, 1980, 1990, 2000, 2010, 2020), [
        [(1961, '1961, tranilcipromina y fenelzina en EE. UU.', 'i'), (1992, '1992, moclobemida; 2023, tranilcipromina (España)', 'i'), (2023, '', 'i')],
        [(1990, f'1990, atípica ({qu})', 'd'), (1997, f'1997 ({st})', 'c'), (2021, f'2021 ({su})', 'd'), (2024, '2024', 'c')],
        [(2024, f'2024: moclobemida, segunda línea; fenelzina y tranilcipromina, tercera ({ca})', 'd')]], 45)
    h.columna(XT, T0, M1, T1, [
        ('La mayor revisión', f'En 83 ensayos con doble ciego, isocarboxazida, fenelzina, tranilcipromina y moclobemida superaron al placebo, con tolerancia parecida a la de otros antidepresivos ({gp}).'),
        ('El mejor resultado', f'En una red de 52 ensayos, la fenelzina reunió la mejor prueba de eficacia de los catorce fármacos comparados ({su}).'),
        ('La inhibición', f'La ventaja de la tranilcipromina sobre los tricíclicos procede de dos estudios de depresión con inhibición psicomotora ({ul}).'),
        ('El riesgo', f'La tiramina de quesos curados y embutidos puede causar una crisis hipertensiva. Con ISRS, clomipramina, tramadol o dextrometorfano, toxicidad serotoninérgica ({fp}, {at}).'),
        ('El cambio', f'Se dejan dos semanas al cambiar de o a un IMAO irreversible, y cinco si se viene de fluoxetina ({ca}).')], 12.4, 17.4)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2 y E3', f'Son antidepresivos eficaces. En la depresión atípica, la fenelzina ganó a la imipramina ({p("atipica")}).'),
        ('Qué no demuestra', 'Límite', f'Que sean mejores en la depresión resistente. Hay muy pocos ensayos con esos pacientes, y también pocos en la atípica ({gp}).'),
        consulta(h)])
    c.showPage()


def mirtazapina(c, n):
    gi, wa, ka, fd, ae, ap, ca, ci = _k(n, 'Gillman 2007', 'Watanabe 2011', 'Kamp 2025', 'FDA Remeron', 'AEMPS Rexer', 'FDA aprobaciones', 'Lam 2024', 'Cipriani 2018')
    h = Hoja(c, n, CAP, 'Mirtazapina: empieza antes, y se paga en sueño y peso',
             'A las dos semanas aventaja a los ISRS y a la venlafaxina. Al final del ensayo la ventaja es pequeña, y quedan más somnolencia, más apetito y menos náuseas.',
             f'E · {wa} (Cochrane, 29 ensayos, 4.974 pacientes, 2011; E2), {ka} (17 ensayos, 2.131, 2025; E2), {ci} (2018; E2), {ca} (2024; E1)  |  F · {fd}, {ae}, {ap}  |  H · {gi} (2007; E6)')
    h.panel(M0, T0, XF, T1, 'A la izquierda, su afinidad. A la derecha, la respuesta frente a otros antidepresivos')
    h.t(M0 + 18, 190, f'Ki en nM ({gi})', MED, 10.8, GRIS)
    yb = _rama(h, 146, 318, 214, 27, [('H1', .14, '', VINO), ('5-HT2A', 16, '', CIRUELA), ('α1', 500, '', OCRE), ('Muscarínico', 670, '', OCRE), ('Rec. NA', 4600, '', HUMO), ('Rec. 5-HT', 10000, '', HUMO)], .1, 10000, 10.8)
    h.t(M0 + 18, yb + 34, 'Rec.: recaptación.', REG, 10, GRIS)
    h.linea(388, 178, 388, 402)
    h.t(404, 190, f'Razón de posibilidades ({wa})', MED, 10.8, GRIS)
    _bosque(h, 508, 118, 216, 31, [('ISRS, 2 semanas', None, 1.57, 1.30, 1.88, SALVIA), ('ISRS, final', None, 1.19, 1.01, 1.39, SALVIA), ('Venlafaxina, 2 sem.', None, 2.29, 1.45, 3.59, SALVIA),
                                   ('Venlafaxina, final', None, 1.53, 1.03, 2.25, SALVIA), ('Tricíclicos, final', None, .89, .72, 1.10, GRIS)], .6, 4, (1, 2, 4), 1)
    h.t(XF - 18, 391, 'mayor de 1: mejor la mirtazapina', REG, 10, GRIS, 'd')
    h.linea(M0 + 18, 410, XF - 18, 410)
    _banda(h, 420, 1992, 2028, (1995, 2000, 2005, 2010, 2015, 2020, 2025), [
        [(1996, '1996, Estados Unidos y España', 'i'), (2021, '2021, revisión de la ficha española', 'd'), (2025, '2025, la de EE. UU.', 'c')],
        [(2011, f'2011, Cochrane ({wa})', 'd'), (2018, f'2018 ({ci})', 'd'), (2025, f'2025 ({ka})', 'd')], [(2024, f'2024, primera línea ({ca})', 'd')]], 55)
    h.columna(XT, T0, M1, T1, [
        ('Cómo actúa', f'Bloquea el receptor α2, que frena la liberación de noradrenalina y serotonina, y los receptores 5-HT2 y 5-HT3 ({fd}). No inhibe la recaptación. Su afinidad más alta es por la histamina.'),
        ('Lo que causa', f'En ensayos de seis semanas hubo somnolencia en el 54 % (18 % con placebo), más apetito en el 17 % (2 %) y aumento de peso en el 12 % (2 %) ({fd}).'),
        ('Lo que evita', f'Menos náuseas y menos disfunción sexual que los ISRS ({wa}).'),
        ('Lo que no se sabe', f'Los ensayos con placebo no permiten valorar el suicidio ni los efectos adversos graves ({ka}).'),
        ('Dosis', f'De 15 a 45 mg por la noche. La semivida es de 20 a 40 horas. La ficha estadounidense empieza en 15 mg ({fd}), y la española en 15 o 30 ({ae}).')], 12.4, 17.4)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', f'Actúa pronto. En la red de Cipriani su razón frente al placebo fue de 1,89, la segunda más alta ({ci}).'),
        ('Qué se discute', 'E2', f'Si esa rapidez es ánimo o sueño. Dormir y comer mejor puntúan en las escalas. Los ensayos no separan ambas cosas.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Berling 2014',))
    h.franja('Más segura en la sobredosis', 'En 89 sobredosis de mirtazapina sola no hubo muertes, arritmias, convulsiones ni QT prolongado. Hubo taquicardia en un tercio y una somnolencia leve o moderada; nadie precisó cuidados intensivos ({0}). Con otros fármacos, la gravedad dependió de lo que se tomó a la vez.'.format(*fr),
             'Serie de casos · E5', '{0} (89, 2014; E5)'.format(*fr))
    c.showPage()


def trazodona(c, n):
    fd, ae, ap, pa, ma, ci, ca, hu, dm, cm, we, ho = _k(n, 'FDA trazodona', 'AEMPS Deprax', 'FDA aprobaciones', 'Papakostas 2007', 'Martiadis 2026', 'Cipriani 2018', 'Lam 2024', 'Husak 2022', 'de Meester 2001', 'Campleman 2020', 'Wen 2025', 'Horowitz 2023')
    h = Hoja(c, n, CAP, 'Trazodona: dosis baja para dormir, dosis alta para la depresión',
             'La afinidad sugiere por qué. El receptor 5-HT2A se alcanza con diez veces menos concentración que el transportador de serotonina, que necesita dosis altas.',
             f'F · {fd} (única fuente de Ki), {ae}, {ap}  |  E · {pa} (9 comparaciones, 988 pacientes, 2007; E2), {ma} (5 ensayos, 1.329, 2026; E2), {ci} (2018; E2), {ca} (2024; E1)')
    h.panel(M0, T0, XF, T1, f'Afinidad según la ficha estadounidense: Ki en nM ({fd})')
    _rama(h, 190, 600, 192, 26.5, [('5-HT2A', 35.6, 'antagonista', VINO), ('5-HT2B', 78.4, 'antagonista', VINO), ('5-HT1A', 118, 'agonista parcial', AZUL), ('α1A', 153, 'antagonista: hipotensión postural', OCRE),
                                 ('α2C', 155, 'antagonista', OCRE), ('5-HT2C', 224, 'antagonista', VINO), ('Transportador 5-HT', 367, 'inhibidor', CIRUELA)], 10, 10000)
    h.linea(M0 + 18, 402, XF - 18, 402)
    _banda(h, 414, 1978, 2028, (1980, 1990, 2000, 2010, 2020), [
        [(1981, '1981, Estados Unidos', 'i'), (2010, '2010, liberación prolongada en EE. UU.', 'd'), (2014, '2014, 100 mg en España', 'i')],
        [(2007, f'2007, similar a los ISRS ({pa})', 'd'), (2018, f'2018 ({ci})', 'c'), (2026, f'2026 ({ma})', 'd')], [(2024, f'2024, segunda línea ({ca})', 'd')]], 57)
    h.columna(XT, T0, M1, T1, [
        ('Frente a los ISRS', f'Trazodona y nefazodona lograron la misma respuesta: 61,1 % frente a 61,7 % ({pa}). Son dos fármacos analizados juntos.'),
        ('Frente al placebo', f'La forma de liberación modificada bajó 2,49 puntos más el Hamilton (1,48 a 3,51; dos ensayos). Los abandonos por efectos adversos se multiplicaron por 3,57 ({ma}).'),
        ('Dos fichas distintas', f'La española admite la depresión con ansiedad y con insomnio secundario ({ae}). La estadounidense, solo la depresión mayor ({fd}).'),
        ('Dosis antidepresiva', f'Se empieza con 100 a 150 mg y se llega a 400 en consulta y a 600 en el hospital ({fd}, {ae}). El uso como hipnótico, a dosis menores, no figura en ninguna de las dos fichas.'),
        ('El metabolito', f'CYP3A4 la convierte en mCPP. Un inhibidor potente de esa enzima aumenta su concentración ({fd}).'),
        ('En sobredosis, el corazón', f'Prolonga el QT ({cm}) y puede causar arritmias graves ({ae}), a veces mortales ({dm}). La mayoría de las intoxicaciones fueron leves; el riesgo aumentó con la dosis ({hu}).'),
        ('Náuseas y retirada', f'No causa más náuseas que el placebo ({we}). Una revisión con pocos datos sitúa su retirada entre las menos graves y frecuentes ({ho}). Se reduce poco a poco ({ae}).')], 12.3, 16.6)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', f'Es un antidepresivo cuando se usa a dosis plenas. Frente a otros, está entre los menos eficaces de la red de Cipriani ({ci}).'),
        ('Qué no demuestra', 'Límite', 'Que tomar 50 o 100 mg para dormir trate la depresión. A esa dosis no hay prueba de efecto antidepresivo en las fuentes revisadas.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Fagiolini 2023', 'Khazaie 2015', 'Wang 2025'))
    h.franja('Afecta poco a la función sexual', 'Lo recoge una revisión reciente ({0}). En un ensayo con 195 pacientes la alteró menos que la fluoxetina y la sertralina ({1}). En una red, los problemas de eyaculación fueron tan frecuentes como con placebo ({2}). Puede causar priapismo, muy raro: es una urgencia y obliga a suspenderla.'.format(*fr),
             'Ensayos · E2 y E3; experto · E6', f'{fr[0]} (E6), {fr[1]} (E3), {fr[2]} (E2), {hu} (E4), {cm} (E4), {dm} (E5), {we} (E2), {ho} (2023; E6)')
    c.showPage()


def vortioxetina(c, n):
    fd, em, ap, ko, io, ci, ca = _k(n, 'FDA Trintellix', 'EMA Brintellix', 'FDA aprobaciones', 'Koesters 2017', 'Iovieno 2021', 'Cipriani 2018', 'Lam 2024')
    h = Hoja(c, n, CAP, 'Vortioxetina: varios receptores y un antidepresivo más',
             'Se une al transportador y a cinco receptores de serotonina. Esa farmacología no se ha traducido en más eficacia, y la mejora cognitiva es pequeña.',
             f'F · {fd} (única fuente de Ki), {em}, {ap}  |  E · {ko} (Cochrane, 15 ensayos, 7.746 pacientes, 2017; E2), {io} (17 ensayos, 7.269, 2021; E2), {ci} (2018; E2), {ca} (2024; E1)')
    h.panel(M0, T0, XF, T1, 'A la izquierda, su afinidad. A la derecha, el efecto según la dosis')
    h.t(M0 + 18, 190, f'Ki en nM ({fd})', MED, 10.8, GRIS)
    _rama(h, 146, 330, 212, 25.5, [('Transportador', 1.6, '', CIRUELA), ('5-HT3', 3.7, '', VINO), ('5-HT1A', 15, '', AZUL), ('5-HT7', 19, '', VINO), ('5-HT1B', 33, '', AZUL), ('5-HT1D', 54, '', VINO)], 1, 1000, 10.8)
    h.t(M0 + 18, 390, 'Azul: agonista total o parcial. Granate: antagonista.', REG, 10, GRIS)
    h.linea(404, 178, 404, 396)
    h.t(420, 190, f'Diferencia tipificada frente a placebo ({io})', MED, 10.8, GRIS)
    X, Y = _ejes(h, 462, 750, 204, 356, 24, .7, (0, .2, .4, .6), (5, 10, 15, 20), lambda q: coma(q, 1), lambda q: '%d mg' % q)
    for d, v, lo, hi in ((5, .24, .08, .39), (10, .33, .19, .47), (15, .26, -.06, .58), (20, .44, .27, .62)):
        col = GRIS if lo < 0 else SALVIA
        h.linea(X(d), Y(max(lo, 0)), X(d), Y(hi), col, 2.6)
        h.punto(X(d), Y(v), 6.4, col)
        h.t(X(d) + 11, Y(v) + 4, coma(v, 2), NEG, 11.2, col)
    h.t(750, 392, 'el intervalo de 15 mg llega a −0,06', REG, 10, GRIS, 'd')
    h.linea(M0 + 18, 406, XF - 18, 406)
    _banda(h, 416, 2010, 2028, (2012, 2014, 2016, 2018, 2020, 2022, 2024, 2026), [
        [(2013.75, '2013, Estados Unidos (septiembre) y Europa (diciembre)', 'i')],
        [(2017, f'2017, Cochrane ({ko})', 'd'), (2018, f'2018, red ({ci})', 'i'), (2021, f'2021, por dosis ({io})', 'i')], [(2024, f'2024, primera línea ({ca})', 'd')]], 56)
    h.columna(XT, T0, M1, T1, [
        ('La ocupación', f'Con 5 mg ocupa la mitad del transportador, con 10 el 65 % y con 20 el 80 % ({fd}).'),
        ('Los ensayos', f'Nueve de los doce ensayos con placebo que revisó la EMA fueron positivos. Bajó la MADRS 2,3 puntos con 5 mg, 3,6 con 10 y 4,6 con 20 ({em}).'),
        ('Frente a otros', f'Cochrane no halló ensayos frente a ISRS. Los inhibidores de serotonina y noradrenalina salieron algo mejor en la escala ({ko}).'),
        ('La cognición', f'El efecto en una prueba de velocidad fue de 0,35, y de 0,24 al descontar la mejoría del ánimo ({em}). El tema sigue en la {p("cognicion")}.'),
        ('Coste', f'Náuseas en el 27 % de los menores de 65 años y en el 42 % de los mayores con 20 mg. Con esa dosis, la disfunción sexual subió 14,2 puntos sobre el placebo ({em}).')], 12.4, 17.4)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', f'Supera al placebo: razón de respuesta de 1,35 (1,22 a 1,49). Las dosis más altas tienden a dar más ({ko}, {io}).'),
        ('Qué no demuestra', 'Límite', f'Que sea superior. Cochrane consideró su lugar poco claro, con pruebas de calidad baja o muy baja ({ko}).'),
        consulta(h)])
    c.showPage()


def agomelatina(c, n):
    em, ta, ci, ca, pi = _k(n, 'EMA Valdoxan', 'Taylor 2014', 'Cipriani 2018', 'Lam 2024', 'Pillinger 2025')
    h = Hoja(c, n, CAP, 'Agomelatina: buena tolerancia, con el hígado bajo control',
             'No toca la recaptación. Iguala a otros antidepresivos, apenas afecta al peso o al sexo y se retira sin pauta. A cambio exige seis meses de analíticas.',
             f'F · {em}  |  E · {ta} (20 ensayos, 7.460 pacientes, nueve ensayos sin publicar, 2014; E2), {ci} (2018; E2), {pi} (2025; E2), {ca} (2024; E1). Sin aprobación localizada en Estados Unidos')
    h.panel(M0, T0, XF, T1, f'Diferencia media tipificada e intervalo del 95 % ({ta})')
    _bosque(h, 268, 330, 202, 33, [('Frente a placebo, todos', None, .24, .12, .35, SALVIA), ('Ensayos publicados', None, .26, .16, .36, OCRE), ('Ensayos no publicados', None, .21, .01, .40, OCRE),
                                   ('Frente a otros antidepresivos', None, 0, -.09, .10, GRIS)], -.2, .6, (-.2, 0, .2, .4, .6), 0, False)
    h.linea(M0 + 18, 352, XF - 18, 352)
    h.t(M0 + 18, 373, f'Transaminasas: cuándo se miden, en semanas ({em})', NEG, 12.6, CIRUELA)
    x0, x1 = 110, 700
    X = lambda q: x0 + (x1 - x0) * q / 26
    h.linea(x0, 400, x1, 400, mezcla(VINO, .5), 3)
    for q, s in ((0, 'antes'), (3, '3'), (6, '6'), (12, '12'), (24, '24')):
        h.punto(X(q), 400, 7.5, VINO)
        h.t(X(q), 422, s, NEG, 11.4, VINO, 'c')
    h.t(M0 + 18, 445, 'Se repite el ciclo al subir a 50 mg. Triplicar el límite normal obliga a suspender: ocurrió en el 1,2 % con 25 mg, el 2,6 % con 50 y el 0,5 % con placebo.', REG, 10.3, TINTA)
    h.linea(M0 + 18, 456, XF - 18, 456)
    _banda(h, 464, 2007, 2028, (2010, 2015, 2020, 2025), [
        [(2009.1, '2009, Unión Europea', 'i')], [(2014, f'2014, con los no publicados ({ta})', 'd'), (2018, f'2018 ({ci})', 'i'), (2025, f'2025 ({pi})', 'i')],
        [(2024, f'2024, primera línea ({ca})', 'd')]], 44)
    h.columna(XT, T0, M1, T1, [
        ('Cómo actúa', f'Activa los receptores de melatonina MT1 y MT2 y bloquea el 5-HT2C. No tiene afinidad por los adrenérgicos, histaminérgicos ni colinérgicos ({em}).'),
        ('Los ensayos', f'Seis de diez con placebo fueron positivos. En dos falló aunque el comparador sí funcionó, y otros dos no fueron concluyentes ({em}).'),
        ('El mantenimiento', f'A los seis meses recayó el 22 %, frente al 47 % de quienes pasaron a placebo ({em}).'),
        ('La edad', f'No se usa desde los 75 años, porque no demostró efecto ({em}).'),
        ('Interacciones', f'La fluvoxamina multiplica por 60 su concentración y está contraindicada, igual que el ciprofloxacino. Fumar la reduce ({em}).'),
        ('El peso', f'Fue el fármaco más favorable de los treinta comparados, unos 4 kg por debajo de la maprotilina ({pi}).')], 12.2, 17)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', f'Supera al placebo y no se distingue de otros antidepresivos. Fue uno de los dos que se abandonan menos que el placebo ({ci}).'),
        ('Qué no demuestra', 'Límite', 'Que regular el ritmo sea la causa de la mejoría. El adelanto de fase se ha observado, y su relación con el ánimo es una hipótesis.'),
        consulta(h)])
    c.showPage()


def duloxetina(c, n):
    fd, em, ap, gi, ci, pi, pe, ca = _k(n, 'FDA duloxetina', 'EMA Cymbalta', 'FDA aprobaciones', 'Gillman 2007', 'Cipriani 2018', 'Pillinger 2025', 'Petimar 2024', 'Lam 2024')
    h = Hoja(c, n, CAP, 'Duloxetina: ánimo y dolor en una cápsula',
             'Inhibe la recaptación de serotonina y noradrenalina a dosis habituales. Las agencias coinciden en la depresión y discrepan sobre el dolor.',
             f'F · {fd}, {em}, {ap}  |  E · {ci} (2018; E2), {pi} (2025; E2), {pe} (2024; E4), {ca} (2024; E1)  |  H · {gi} (revisión farmacológica, 2007; E6)')
    h.panel(M0, T0, XF, T1, 'Las mismas indicaciones, vistas por dos agencias')
    xs = (M0 + 18, 420, 610)
    h.t(xs[1], 186, f'FDA ({fd})', NEG, 11.6, AZUL, 'c')
    h.t(xs[2], 186, f'EMA ({em})', NEG, 11.6, AZUL, 'c')
    for i, (s, a, b) in enumerate([('Depresión mayor', 1, 1), ('Ansiedad generalizada', 1, 1), ('Dolor de la neuropatía diabética', 1, 1), ('Fibromialgia', 1, 0), ('Dolor musculoesquelético crónico', 1, 0)]):
        y = 196 + i * 25
        h.linea(M0 + 18, y, XF - 18, y, mezcla(LINEA, .8), .8)
        h.t(xs[0], y + 17, s, MED, 11.6, TINTA)
        for x, v in ((xs[1], a), (xs[2], b)):
            h.punto(x, y + 13, 6, SALVIA if v else None, None if v else VINO, 1.8)
    h.t(M0 + 18, 338, 'Lleno: autorizada. Vacío: no autorizada.', REG, 10.2, GRIS)
    h.linea(M0 + 18, 350, XF - 18, 350)
    h.t(M0 + 18, 371, f'Intervalo de Ki publicadas en la recaptación, en nM ({gi})', NEG, 12.6, CIRUELA)
    lo, hi, x0, x1 = .5, 10000, 250, 730
    X = lambda q: x0 + (x1 - x0) * math.log(q / lo) / math.log(hi / lo)
    for q in (1, 10, 100, 1000, 10000):
        h.linea(X(q), 380, X(q), 458, mezcla(HUMO, .5), .7)
        h.t(X(q), 472, '10.000' if q == 10000 else ('1.000' if q == 1000 else str(q)), REG, 9.8, GRIS, 'c')
    for i, (s, a, b, col) in enumerate([('Duloxetina, serotonina', .8, 3.7, CIRUELA), ('Duloxetina, noradrenalina', 7.5, 20, OCRE), ('Venlafaxina, serotonina', 7.5, 145, CIRUELA), ('Venlafaxina, noradrenalina', 1420, 6300, OCRE)]):
        y = 390 + i * 19
        h.t(x0 - 14, y + 4, s, MED, 10.8, TINTA, 'd')
        h.caja(X(a), y - 6, X(b), y + 6, mezcla(col, .75), r=4)
    h.linea(M0 + 18, 480, XF - 18, 480)
    _banda(h, 484, 2002, 2028, (2005, 2010, 2015, 2020, 2025), [
        [(2004.6, '2004, Estados Unidos (agosto) y Europa (diciembre)', 'i')], [(2018, f'2018 ({ci})', 'd'), (2024, f'2024, peso ({pe})', 'd'), (2025, f'2025 ({pi})', 'i')],
        [(2024, f'2024, primera línea y preferida si hay dolor ({ca})', 'd')]], 40)
    h.columna(XT, T0, M1, T1, [
        ('Dosis', f'La dosis habitual es de 60 mg al día. La EMA no halló pruebas de que subirla ayude a quien no responde ({em}). La FDA admite hasta 120 mg ({fd}).'),
        ('Limpia de receptores', f'No tiene afinidad relevante por receptores de dopamina, histamina, acetilcolina ni adrenérgicos ({fd}).'),
        ('Eficacia', f'Su razón de respuesta frente al placebo fue de 1,85 (1,66 a 2,07), la tercera de 21 ({ci}).'),
        ('Metabolismo', f'Eleva la glucosa y el colesterol ({pi}). A los seis meses pesaban 0,34 kg más que con sertralina ({pe}).'),
        ('Cuándo no', f'En la enfermedad hepática y con un aclaramiento de creatinina menor de 30 ml/min ({em}). CYP1A2 y CYP2D6 la metabolizan, y su semivida es de 12 horas ({fd}).')], 12.4, 17.4)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'Es un antidepresivo eficaz de primera línea. En la recaptación de noradrenalina es mucho más potente que la venlafaxina en el laboratorio.'),
        ('Qué se discute', 'Regulatoria', 'Si alivia el dolor crónico sin depresión. Estados Unidos autorizó la fibromialgia y Europa no.'),
        consulta(h)])
    c.showPage()


def esketamina(c, n):
    em, fd, po, ca, re = _k(n, 'EMA Spravato', 'FDA Spravato', 'Popova 2019', 'Lam 2024', 'Reif 2023')
    h = Hoja(c, n, CAP, 'Esketamina: rápida, vigilada y de efecto moderado',
             'Añadida a un antidepresivo nuevo, da de uno a cuatro puntos más a las cuatro semanas. El ensayo sin antidepresivo dio una diferencia mayor. Y no ha demostrado que prevenga el suicidio.',
             f'F · {em} (EMA, 2019), {fd} (FDA, revisión de 2026)  |  E · {po} (TRANSFORM-2, 227 pacientes, 2019; E3), {re} (ESCAPE-TRD, 676, 2023; E3), {ca} (2024; E1)')
    h.panel(M0, T0, XF, T1, 'Diferencia en la MADRS a las cuatro semanas frente a la comparación, e intervalo del 95 %')
    _bosque(h, 270, 340, 202, 33, [
        ('Con antidepresivo, 56 mg', f'TRANSFORM-1 ({em})', -4.3, -7.8, -.8, SALVIA), ('Con antidepresivo, 84 mg', f'TRANSFORM-1 ({em})', -1.2, -4.7, 2.3, GRIS),
        ('Con antidepresivo, flexible', f'TRANSFORM-2 ({em})', -3.5, -6.7, -.3, SALVIA), ('Desde 65 años, flexible', f'TRANSFORM-3 ({em})', -2.9, -6.5, .6, GRIS),
        ('Sola, 56 mg', f'monoterapia ({fd})', -5.1, -7.9, -2.3, CIRUELA), ('Sola, 84 mg', f'monoterapia ({fd})', -6.8, -9.5, -4.1, CIRUELA)], -10, 3, (-10, -5, 0), 0, False, 1)
    h.t(270, 418, 'mejor la esketamina', REG, 10.2, SALVIA)
    h.linea(M0 + 18, 428, XF - 18, 428)
    h.t(M0 + 18, 449, f'La pauta europea y su vigilancia ({em})', NEG, 12.6, CIRUELA)
    w = (XF - M0 - 36 - 24) / 3
    for i, (a, b) in enumerate([('Semanas 1 a 4', 'Dos sesiones por semana'), ('Semanas 5 a 8', 'Una sesión por semana'), ('Desde la 9', 'Cada una o dos semanas')]):
        x = M0 + 18 + i * (w + 12)
        h.caja(x, 460, x + w, 500, mezcla(CIRUELA, .24 - .07 * i), r=5)
        h.t(x + w / 2, 476, a, NEG, 11.4, CIRUELA, 'c')
        h.t(x + w / 2, 492, b, REG, 11, TINTA, 'c')
    _banda(h, 508, 2017, 2028, (2018, 2020, 2022, 2024, 2026), [
        [(2019.2, '2019, Estados Unidos y Europa', 'i'), (2026.7, '2026, ficha de EE. UU.: también sola', 'd')], [(2019.4, f'2019 ({po})', 'i'), (2023.8, f'2023, frente a quetiapina ({re})', 'd')],
        [(2024.5, f'2024, añadida, segunda línea ({ca})', 'd')]], 33)
    h.columna(XT, T0, M1, T1, [
        ('Responder y remitir', f'En TRANSFORM-2 respondió el 61,4 % frente al 47,7 %, y remitió el 46,5 % frente al 28,4 % ({em}). El grupo de comparación también mejora mucho: recibe un antidepresivo nuevo y visitas largas.'),
        ('Mantener', f'De quienes estaban en remisión estable, recayó el 32 % al seguir y el 46 % al pasar a placebo, a las 24 semanas ({em}).'),
        ('El suicidio', f'Está autorizada en la urgencia depresiva. La ficha estadounidense aclara que no ha demostrado prevenir el suicidio ({fd}).'),
        ('Lo que se siente', f'Mareo en el 31 %, disociación en el 27 %, náuseas en el 27 % y somnolencia en el 18 %. La sistólica sube de 7 a 9 mmHg ({em}).'),
        ('Dos agencias', f'Europa la admite con un ISRS o un inhibidor dual ({em}). Estados Unidos, también sola, con dos horas de observación ({fd}).')], 12.2, 17)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E3', 'Alivia la depresión resistente en cuatro semanas, y continuar reduce las recaídas. El tamaño medio es moderado.'),
        ('Qué no demuestra', 'Límite', f'Que el paciente ignore lo que recibe: la disociación lo delata. Con 84 mg fijos y desde los 65 años, la diferencia no fue significativa ({em}).'),
        consulta(h)])
    gi, = _k(n, 'Gill 2025')
    h.franja('El óxido nitroso', f'De siete ensayos con 247 participantes, los tres de una sola inhalación al 50 % dieron 3,3 puntos menos de depresión a las 24 horas (IC 95 %: 1,6 a 5,1). A la semana la diferencia, de 1,5 puntos, ya no era '
             f'significativa (−1,0 a 4,1). Es también un antagonista NMDA, aún en investigación ({gi}).', 'Respaldada por ensayo · E2', f'{gi} (7 ensayos, 2025; E2)')
    c.showPage()


def terapias(c, n):
    cu, ca, pr = _k(n, 'Cuijpers 2021', 'Lam 2024', 'Cuijpers 2020b')
    h = Hoja(c, n, CAP, 'Ocho psicoterapias y una respuesta parecida',
             'Casi todas superan al cuidado habitual en una medida similar. La diferencia más firme es frente al apoyo no directivo. Las demás no se distinguen entre sí.',
             f'E · {cu} (metaanálisis en red, 331 ensayos, 34.285 pacientes, 2021; E2), {pr} (red de psicoterapia, fármaco y combinación, 2020; E2), {ca} (CANMAT, 2024; E1)')
    h.panel(M0, T0, XF, T1, f'Respuesta frente al cuidado habitual: razón de posibilidades e intervalo del 95 % ({cu})')
    f = [('Revisión de vida', 13, .29, .17, .49), ('Activación conductual', 36, .36, .26, .48), ('Tercera ola', 29, .42, .31, .58), ('Cognitivo-conductual', 211, .43, .37, .50),
         ('Resolución de problemas', 33, .43, .33, .57), ('Interpersonal', 35, .43, .33, .56), ('Psicodinámica', 21, .48, .33, .69), ('Apoyo no directivo', 42, .73, .56, .96)]
    _bosque(h, 230, 380, 204, 35, [(a, '%d ensayos' % k, 1 / v, 1 / hi, 1 / lo, OCRE if 'Apoyo' in a else SALVIA) for a, k, v, lo, hi in f] +
            [('Lista de espera', 'control', .66, .54, .81, VINO)], .5, 6, (.5, 1, 2, 4), 1)
    h.t(230, 538, 'peor que el cuidado habitual', REG, 10.4, VINO)
    h.t(610, 538, 'mejor', REG, 10.4, SALVIA, 'd')
    h.linea(M0 + 18, 550, XF - 18, 550)
    h.parrafo(M0 + 18, 571, XF - M0 - 36, 'La razón es la inversa de la publicada, para que mayor de 1 signifique mejor. «Tercera ola» reúne la atención plena, la aceptación y compromiso y otras. Esperar resultó peor que '
              'recibir el cuidado habitual: comparar con una lista de espera agranda cualquier psicoterapia.', REG, 11.2, 15.6, GRIS, 3)
    h.columna(XT, T0, M1, T1, [
        ('Lo que se comparó', 'Personas con diagnóstico o con puntuación alta en una escala. La terapia cognitivo-conductual aporta dos de cada tres ensayos, y las demás, muchos menos.'),
        ('Frente a la pastilla de placebo', f'La cognitivo-conductual la supera con una razón de 1,89 (1,20 a 2,94). La psicodinámica no lo logra con claridad ({cu}).'),
        ('La calidad', f'Tres de cada diez ensayos tenían bajo riesgo de sesgo ({cu}). Ni el paciente ni el terapeuta pueden ignorar lo que hacen.'),
        ('La combinación', f'Fármaco y psicoterapia juntos responden mejor que cualquiera por separado ({pr}). En la depresión crónica, véase la {p("cbasp")}.'),
        ('Cuánta', f'De doce a dieciséis sesiones. Dos por semana al principio funcionan mejor que una ({ca}).')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'La psicoterapia estructurada mejora la depresión. Ninguna de las estudiadas se separa con claridad de las otras.'),
        ('Qué no demuestra', 'Límite', 'Que todas sirvan a todos. La revisión de vida tiene pocos ensayos, casi siempre en mayores, y la psicodinámica se abandona más que el cuidado habitual.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Fonagy 2015', 'Karyotaki 2021'))
    h.franja('La larga y la de internet', 'En 129 pacientes con depresión resistente, dos años después de una terapia psicoanalítica larga persistía la remisión parcial en el 30,0 %, y en el 4,4 % con el tratamiento habitual ({0}). Por internet, la terapia guiada superó a la no guiada en 0,8 puntos del PHQ-9 ({1}).'.format(*fr),
             'Ensayos · E2 y E3', '{0} (2015; E3), {1} (39 ensayos, 2021; E2)'.format(*fr))
    c.showPage()


def anadir(c, n):
    zh, ba, cr, gu, ca, bg = _k(n, 'Zhou 2015', 'Bai 2025', 'Carter 2020', 'Guo 2024', 'Lam 2024', 'Barroilhet 2020')
    h = Hoja(c, n, CAP, 'Cuando el primero falla, añadir vence a cambiar',
             'Cambiar de fármaco no ha superado a seguir con el mismo. Añadir otro sí mejora la respuesta, y el precio es la tolerancia.',
             f'E · {zh} (red, 48 ensayos, 6.654 pacientes, 2015; E2), {ba} (23 ensayos, 10.679, 2025; E2), {cr} (2020; E2), {gu} (red, 72 ensayos, 12.105, 2024; E2), {ca} (CANMAT, 2024; E1), {bg} (revisión, 2020; E6)')
    h.panel(M0, T0, XF, T1, f'Respuesta al añadir, frente a añadir placebo: razón de posibilidades e intervalo ({zh})')
    _bosque(h, 170, 420, 200, 30, [('Quetiapina', None, 1.92, 1.39, 3.13, SALVIA), ('Aripiprazol', None, 1.85, 1.27, 2.27, SALVIA), ('Hormona tiroidea', None, 1.84, 1.06, 3.56, SALVIA),
                                   ('Litio', None, 1.56, 1.05, 2.55, SALVIA)], .8, 4, (1, 2, 4), 1)
    h.t(M0 + 18, 344, f'Abandono por efectos adversos, razón frente a placebo ({zh})', NEG, 12.4, CIRUELA)
    for i, (nom, v) in enumerate([('Quetiapina', 3.85), ('Olanzapina', 3.36), ('Aripiprazol', 2.51), ('Litio', 2.30)]):
        _pal(h, 170, 420, 4.4, 366 + 22 * i, nom, v, VINO, '', 2)
    h.linea(M0 + 18, 450, XF - 18, 450)
    h.t(M0 + 18, 471, f'Qué añadir, según CANMAT ({ca})', NEG, 12.4, CIRUELA)
    for y, l, s in [(490, 'Primera', 'Aripiprazol (2 a 10 mg) y brexpiprazol (0,5 a 2 mg).'),
                    (513, 'Segunda', 'Quetiapina (150 a 300 mg), litio (0,5 a 0,8 mmol/l), T3 (25 a 50 µg), olanzapina, risperidona, cariprazina, bupropión, mirtazapina, mianserina, modafinilo, esketamina '
                     'intranasal y ketamina intravenosa.'),
                    (556, 'Tercera', f'Tricíclicos y otros antidepresivos, estimulantes, lamotrigina ({p("lamotrigina")}), pramipexol, ziprasidona y ketamina por otras vías. Los psicodélicos, solo en investigación. El cannabis no se '
                     'recomienda.')]:
        h.t(M0 + 18, y, l, NEG, 11.6, VINO)
        h.parrafo(M0 + 96, y, XF - 18 - M0 - 96, s, REG, 11.2, 15.4, TINTA, 3)
    h.linea(M0 + 18, 582, XF - 18, 582)
    h.t(M0 + 18, 599, 'Litemia', NEG, 11.6, SALVIA)
    h.parrafo(M0 + 96, 599, XF - 18 - M0 - 96, f'La guía da de 0,5 a 0,8 mmol/l. Una revisión propone 0,6, con un intervalo de 0,4 a 1,0: se empieza entre 0,4 y 0,6, y se sube si no hay respuesta. '
              f'Reconoce que los datos sobre litemias bajas no son definitivos ({bg}; E6).', REG, 11.2, 15.4, TINTA, 3)
    h.columna(XT, T0, M1, T1, [
        ('Antes de añadir', 'Se comprueban el diagnóstico, la dosis, el tiempo, la toma real, el alcohol y la enfermedad médica. Muchas resistencias son otra cosa.'),
        ('Cambiar', f'CANMAT concluye que cambiar no supera a continuar, y que añadir supera a cambiar ({ca}). Se cambia si el primero no aporta nada o no se tolera.'),
        ('Antipsicóticos', f'El efecto medio es pequeño: de 0,11 a 0,28 desviaciones. El aripiprazol ofrece el mejor equilibrio ({ba}).'),
        ('Los que más prometen', f'Una red reciente sitúa arriba la TEC, la ketamina, la esketamina y la psilocibina ({gu}). Otra dio el mayor efecto a los que actúan en el receptor NMDA ({cr}). Reúnen ensayos muy distintos. La psilocibina, en la {p("psilocibina")}; otros, en la {p("investigacion")}.'),
        ('Monografías', 'Atlas clínico-geométrico: litio, pp. 687–698; aripiprazol, 714–717; quetiapina, 730–733; brexpiprazol, 746–749; bupropión, 761–764; hormona tiroidea, 777–780.')], 12.4, 17.4)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'Un antipsicótico atípico, el litio o la hormona tiroidea mejoran la respuesta. Quetiapina, olanzapina, aripiprazol y litio se abandonan más que el placebo.'),
        ('Qué no demuestra', 'Límite', f'Que el orden de una red sea el orden real. Tampoco qué hacer después del segundo fracaso: en STAR*D la remisión cae a cada paso ({p("estrella")}).'),
        consulta(h)])
    ra, ml = _k(n, 'Malhi 2020', 'Malhi 2026')
    h.franja('El orden de los pasos', f'La guía de Australia y Nueva Zelanda propone subir la dosis, después añadir y por último cambiar, y repetir el ciclo con al menos tres antidepresivos antes de la TEC, que se adelanta si hay psicosis ({ra}). El '
             f'seminario de The Lancet reserva añadir para la respuesta parcial y reconoce que en la práctica se cambia más a menudo ({ml}).', 'Guía · E1; experto · E6', f'{ra} (RANZCP, 2020; E1), {ml} (2026; E6)')
    c.showPage()


def lamotrigina(c, n):
    ar, go, so, bb, sa, bo, nm = _k(n, 'Arnone 2025', 'Goh 2019', 'Solmi 2016', 'Barbee 2011', 'Santos 2008', 'Barbosa 2003', 'Normann 2002')
    h = Hoja(c, n, CAP, 'Lamotrigina: dos metaanálisis que se contradicen',
             'Uno halla que añadirla mejora la depresión unipolar resistente. El otro, seis años posterior y con ensayos sin publicar, no encuentra diferencia con el placebo, ni sola ni añadida.',
             f'E · {ar} (24 ensayos, 2025; E2), {go} (8, 2019; E2), {so} (18, 2016; E2), {bb} (96 pacientes, 2011; E3), {sa} (34, 2008; E3), {bo} (23, 2003; E3), {nm} (40, 2002; E3)')
    h.panel(M0, T0, XF, T1, 'Lamotrigina en el episodio agudo de la depresión unipolar: lo que dice cada metaanálisis')
    a, b, w = M0 + 104, 460, 296
    h.t(a, 184, f'Goh y colaboradores, 2019 ({go})', NEG, 12.6, SALVIA)
    h.t(b, 184, f'Arnone y colaboradores, 2025 ({ar})', NEG, 12.6, VINO)
    y = 205
    for l, s, t, k in [('Pregunta', 'Añadirla a un antidepresivo en la depresión resistente.', 'Darla sola, o añadirla a un ISRS.', 1),
                       ('Ensayos', '8 doble ciego, 677 pacientes. Seis son chinos.', 'Sola, 4 ensayos (395 y 394 pacientes), tres de ellos sin publicar. Añadida, 3 ensayos.', 2),
                       ('Resultado', 'Mejora significativa en la escala de Hamilton y en la respuesta.', 'Sin diferencia significativa con el placebo, ni sola ni añadida.', 2),
                       ('Por origen', 'Los seis chinos, a favor. Los otros dos, sin diferencia significativa.', 'No incluye los chinos: sus búsquedas no permitían localizarlos.', 2)]:
        h.t(M0 + 18, y, l, NEG, 11.4, CIRUELA)
        h.parrafo(a, y, w, s, REG, 11.2, 15, TINTA, k)
        h.parrafo(b, y, w, t, REG, 11.2, 15, TINTA, k)
        y += 15 * k + 8
    h.linea(M0 + 18, 334, XF - 18, 334)
    h.t(M0 + 18, 354, 'Sola: diferencia de medias estandarizada frente a placebo e intervalo del 95 %', NEG, 12.2, CIRUELA)
    _bosque(h, 250, 340, 380, 25, [(f'Arnone, 2025 ({ar})', '', .10, -.20, .41, VINO), (f'Solmi, 2016 ({so})', '', .06, -.28, .41, GRIS)], -.6, .6, (-.5, 0, .5), 0, False)
    h.t(M0 + 18, 456, 'Añadida: razón de respuesta frente a placebo e intervalo del 95 %', NEG, 12.2, CIRUELA)
    _bosque(h, 250, 340, 482, 25, [(f'Arnone, 2025 ({ar})', '', .95, .73, 1.23, VINO), (f'Solmi, 2016 ({so})', '', 1.13, .80, 1.60, GRIS)], .5, 2, (.5, 1, 2), 1)
    h.parrafo(M0 + 18, 560, XF - M0 - 36, f'A la derecha de la línea, a favor de la lamotrigina. Solmi publicó su diferencia con el signo contrario, y sus dos datos se toman de {ar}. El resumen de Goh no da '
              'la magnitud del efecto, y por eso no figura en el gráfico.', REG, 11, 15, GRIS, 2)
    h.parrafo(M0 + 18, 597, XF - M0 - 36, f'Al reunir la depresión unipolar y la bipolar, Solmi sí halló un efecto pequeño (0,15; 0,02 a 0,27), sin diferencia entre las dos. Solo 187 de sus 2.152 pacientes procedían de '
              f'ensayos en depresión unipolar ({so}).', REG, 11, 15, GRIS, 2)
    h.columna(XT, T0, M1, T1, [
        ('El ensayo mayor', f'En 96 pacientes resistentes, añadirla a la paroxetina durante diez semanas no superó al placebo en la MADRS. Los análisis secundarios la favorecieron en los más graves y en quienes terminaron ({bb}).'),
        ('Los pequeños', f'Tres ensayos de 23, 40 y 34 pacientes tampoco hallaron diferencia en la escala principal. En dos mejoraron medidas secundarias ({bo}, {nm}, {sa}).'),
        ('Una clasificación discrepante', f'Arnone cuenta como monoterapia un ensayo cuyos autores describen como potenciación ({sa}).'),
        ('A quién beneficiaría', f'En Goh el efecto fue mayor con más gravedad, con más duración y al añadirla a un ISRS que a un dual ({go}).'),
        ('Después del episodio', f'No hay ensayos de mantenimiento en la depresión unipolar ({ar}). Para la bipolar, Atlas clínico-geométrico, pp. 726–729.')], 12.2, 16.6)
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E2', 'Que el resultado depende de qué ensayos se reúnen: con los chinos es favorable, y sin ellos no difiere del placebo.'),
        ('Qué no demuestra', 'Límite', 'Cuál de los dos conjuntos se acerca más al efecto real. Ninguno de los dos reúne los ensayos chinos y los que quedaron sin publicar.'),
        consulta(h)])
    sc, ca = _k(n, 'Schindler 2007', 'Calabrese 2002')
    h.franja('Exantema y otros fármacos', f'En doce estudios de trastornos del ánimo hubo exantema benigno en el 8,3 % con lamotrigina y en el 6,4 % con placebo, y un caso leve de síndrome de Stevens-Johnson ({ca}). No se distinguió de la '
             f'desipramina ({ar}). Frente al litio, en un ensayo abierto de 34 pacientes, remitió el 23 y el 18 % ({sc}).', 'Respaldada por ensayo · E2 y E3', f'{ca} (2002; E2), {sc} (34, 2007; E3)')
    c.showPage()


def cabeza(c, n):
    re, cl, le, ca = _k(n, 'Reif 2023', 'Cleare 2025', 'Lenze 2023', 'Lam 2024')
    h = Hoja(c, n, CAP, 'Tres ensayos que sí compararon de frente',
             'Casi todo se ha comparado con placebo. ESCAPE-TRD, LQD y OPTIMUM enfrentaron tratamientos activos y midieron lo que pasa después de la semana ocho.',
             f'E · {re} (ESCAPE-TRD, 676 pacientes, 2023; E3), {cl} (LQD, 212, 2025; E3), {le} (OPTIMUM, 619 de 60 años o más en el primer paso, 2023; E3), {ca} (CANMAT, 2024; E1)')
    h.panel(M0, T0, XF, T1, 'Comparaciones directas en la depresión resistente: remisión (%) y carga de síntomas')
    y = 190
    h.t(M0 + 18, y + 2, f'ESCAPE-TRD: esketamina o quetiapina ({re})', NEG, 12.6, CIRUELA)
    _pal(h, 290, 330, 40, y + 28, 'Esketamina, semana 8', 27.1, SALVIA)
    _pal(h, 290, 330, 40, y + 54, 'Quetiapina, semana 8', 17.6, OCRE)
    _pal(h, 290, 330, 40, y + 86, 'Esketamina, sin recaer hasta la 32', 21.7, SALVIA)
    _pal(h, 290, 330, 40, y + 112, 'Quetiapina, sin recaer hasta la 32', 14.1, OCRE)
    h.linea(M0 + 18, 324, XF - 18, 324)
    h.t(M0 + 18, 348, f'OPTIMUM: depresión resistente desde los 60 años ({le})', NEG, 12.6, CIRUELA)
    _pal(h, 290, 330, 40, 376, 'Añadir aripiprazol', 28.9, SALVIA)
    _pal(h, 290, 330, 40, 402, 'Añadir bupropión', 28.2, OCRE)
    _pal(h, 290, 330, 40, 428, 'Cambiar a bupropión', 19.3, VINO)
    h.linea(M0 + 18, 450, XF - 18, 450)
    h.t(M0 + 18, 474, f'LQD: quetiapina o litio durante doce meses ({cl})', NEG, 12.6, CIRUELA)
    X = lambda q: 230 + 440 * (q + 140) / 160
    for q in (-120, -80, -40, 0):
        h.linea(X(q), 494, X(q), 536, GRIS if q == 0 else mezcla(HUMO, .5), 1.1 if q == 0 else .7)
        h.t(X(q), 551, coma(q, 0), REG, 10, GRIS, 'c')
    h.linea(X(-129.95), 516, X(-6.76), 516, SALVIA, 3)
    h.punto(X(-68.36), 516, 7.5, SALVIA)
    h.t(X(-68.36), 503, '−68,4 (−130,0 a −6,8)', NEG, 11.4, SALVIA, 'c')
    h.t(M0 + 18, 520, 'Carga de síntomas', MED, 11.2, TINTA)
    h.parrafo(M0 + 18, 578, XF - M0 - 36, 'La carga es el área bajo la curva de los síntomas durante el año: cuanto más a la izquierda, mejor la quetiapina. El tiempo hasta dejar el tratamiento, '
              'el otro objetivo principal, no se distinguió. Hubo 32 efectos adversos graves en 18 pacientes.', REG, 11.4, 15.8, GRIS, 4)
    h.columna(XT, T0, M1, T1, [
        ('Todos abiertos', 'Paciente y médico sabían qué se tomaba. En ESCAPE-TRD, quien puntuaba no lo sabía. La novedad y las sesiones largas favorecen a la esketamina.'),
        ('Qué ganó la esketamina', f'Casi diez puntos más de remisión a las ocho semanas (P = 0,003), y siete y medio en quienes remitieron sin recaer después ({re}).'),
        ('Qué ganó la quetiapina', f'Menos síntomas a lo largo de un año que con el litio. Los dos se dejaron por igual ({cl}).'),
        ('En el mayor', f'Añadir aripiprazol mejoró el bienestar 2,79 puntos más que cambiar a bupropión (0,56 a 5,02). Las caídas fueron más frecuentes al añadir bupropión ({le}, {p("mayores")}).'),
        ('El litio, en otro sitio', 'El Atlas clínico-geométrico recoge su efecto en la prevención de la depresión bipolar y del suicidio (pp. 688 y 827–830).')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E3', 'La esketamina logra más remisiones que la quetiapina, y la quetiapina alivia algo más que el litio a un año.'),
        ('Qué no demuestra', 'Límite', 'Que la cadena se cumpla. Son tres poblaciones distintas, y nadie ha comparado la esketamina con el litio en estos ensayos. Incluso el mejor deja sin remitir a siete de cada diez.'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Ekstrand 2022',))
    h.franja('Ketamina o electroconvulsiva', 'En 186 pacientes ingresados remitió el 63 % con terapia electroconvulsiva y el 46 % con ketamina intravenosa. En los doce meses siguientes recayó el 63 y el 70 % de quienes habían remitido, sin diferencia significativa ({0}).'.format(*fr),
             'Respaldada por ensayo · E3', '{0} (186, 2022; E3)'.format(*fr))
    c.showPage()


def psilocibina(c, n):
    da, ch, go, ra, me, ru, wi, g5, ca = _k(n, 'Davis 2021', 'Carhart-Harris 2021', 'Goodwin 2022', 'Raison 2023', 'Mertens 2026', 'Rucker 2026', 'Williams 2026', 'Goodwin 2025', 'Lam 2024')
    h = Hoja(c, n, CAP, 'Psilocibina: el efecto encoge cuando la comparación se parece',
             'Frente a una vitamina que no engaña a nadie, la diferencia es muy grande. Frente a otro antidepresivo o en un ensayo alemán de depresión resistente, se reduce o se pierde.',
             f'E · {ra} (104 pacientes, 2023; E3), {ru} (60, 2026; E3), {go} (233, 2022; E3), {me} (EPISODE, 144, 2026; E3), {ch} (59, 2021; E3), {da} (27, 2021; E3), {wi} (2026; E2), {g5} (2025; E4), {ca} (2024; E1)')
    h.panel(M0, T0, XF, T1, 'Diferencia de puntuación entre 25 mg de psilocibina y su comparación, e intervalo del 95 %')
    _bosque(h, 280, 330, 206, 46, [
        ('Depresión mayor, día 43', f'MADRS; niacina ({ra})', -12.3, -17.5, -7.2, SALVIA), ('Resistente, semana 3', f'MADRS; Reino Unido ({ru})', -10.41, -14.86, -5.95, SALVIA),
        ('Resistente, semana 3', f'MADRS; 1 mg de psilocibina ({go})', -6.6, -10.2, -2.9, SALVIA), ('Resistente, semana 6', f'Hamilton, exploratorio; nicotinamida ({me})', -4.60, -7.01, -2.18, OCRE),
        ('Depresión mayor, semana 6', f'QIDS; escitalopram ({ch})', -2.0, -5.0, .9, GRIS)], -18, 3, (-15, -10, -5, 0), 0, False, 1)
    h.t(280, 442, 'mejor la psilocibina. Las escalas son distintas y no se suman', REG, 10.4, GRIS)
    h.linea(M0 + 18, 456, XF - 18, 456)
    h.t(M0 + 18, 478, f'EPISODE: pacientes que respondieron, su objetivo principal ({me})', NEG, 12.6, CIRUELA)
    _pal(h, 280, 330, 40, 504, 'Psilocibina, 25 mg', 17, OCRE)
    _pal(h, 280, 330, 40, 529, 'Psilocibina, 5 mg', 12.5, HUMO)
    _pal(h, 280, 330, 40, 554, 'Nicotinamida', 10.6, HUMO)
    h.t(M0 + 18, 588, 'Razón de posibilidades de 25 mg frente a nicotinamida: 1,73 (0,53 a 6,23). La diferencia no fue significativa.', REG, 11.4, TINTA)
    h.t(M0 + 18, 607, 'Tras el objetivo principal negativo, los demás resultados se leen como hipótesis.', REG, 11.4, TINTA)
    h.columna(XT, T0, M1, T1, [
        ('El ciego imposible', f'Quien toma 25 mg lo sabe en una hora, y quien recibe una vitamina también. La esperanza de uno y la decepción del otro se suman a la diferencia. El primer ensayo, con lista de espera, ni siquiera lo intentó ({da}).'),
        ('Igualar la desventaja', f'Un metaanálisis la comparó con antidepresivos en ensayos abiertos, donde todos saben lo que toman. No hubo diferencia: 0,3 puntos (−1,39 a 1,98) ({wi}).'),
        ('Cuánto dura', f'En el seguimiento del mayor ensayo, la mediana hasta un nuevo episodio fue de 92 días con 25 mg, 83 con 10 y 62 con 1 ({g5}).'),
        ('Seguridad', f'Hubo un caso de trastorno perceptivo persistente. El día de la dosis tuvo ideas suicidas el 4 %, frente al 1 o 2 % ({me}).'),
        ('Dónde está', f'CANMAT la considera en investigación ({ca}). Se administra con preparación, acompañamiento e integración, que forman parte del tratamiento.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Respaldada por ensayo · E3', 'Una dosis con apoyo psicológico reduce los síntomas durante semanas frente a comparaciones que el paciente reconoce.'),
        ('Qué no demuestra', 'Límite', f'Que supere a un antidepresivo corriente, ni cuánto se debe a la sustancia. El ensayo frente a escitalopram no halló diferencias en su objetivo principal ({ch}).'),
        consulta(h)])
    fr = tuple(cita(x, n) for x in ('Lii 2023', 'Jelovac 2025a'))
    h.franja('Lo mismo pasa con la ketamina', 'Administrada durante una anestesia, que oculta sus efectos, no superó al placebo en 40 pacientes: −5,8 puntos en la MADRS (IC 95 %: −13,3 a 1,6) ({0}). En 62 ingresados, una serie de infusiones no superó al midazolam: −3,2 puntos (−8,5 a 2,2) ({1}).'.format(*fr),
             'Respaldada por ensayo · E3', '{0} (40, 2023; E3), {1} (KARMA-Dep 2, 2025; E3)'.format(*fr))
    c.showPage()


def farmacogenetica(c, n):
    wa, lu, ca = _k(n, 'Wang 2023', 'Lucido 2025', 'Lam 2024')
    h = Hoja(c, n, CAP, 'Elegir el antidepresivo por los genes: ventaja breve, perdida a los seis meses',
             'Once ensayos compararon el tratamiento guiado por una prueba farmacogenética con el habitual. La remisión fue más frecuente a las 8 y 12 semanas, y no a las 24. Casi todos tenían dinero de la industria.',
             f'E · {wa} (11 ensayos, 5.347 pacientes, 2023; E2), {lu} (2025; E6), {ca} (CANMAT, 2024; E1)')
    h.panel(M0, T0, XF, T1, f'Tratamiento guiado frente al habitual (OR e intervalo del 95 %; {wa})')
    x0, an = 290, 300
    X = lambda v: x0 + an * (math.log(v) - math.log(.7)) / (math.log(9) - math.log(.7))
    for q in (1, 2, 4, 8):
        h.linea(X(q), 192, X(q), 578, GRIS if q == 1 else mezcla(HUMO, .5), 1.1 if q == 1 else .7)
        h.t(X(q), 593, str(q), REG, 9.8, GRIS, 'c')
    h.t(M0 + 18, 188, 'Respuesta', NEG, 12.4, AZUL)
    _bosque(h, x0, an, 206, 27, [
        ('Semana 4', '2 ensayos, 2.261 personas', 1.12, .89, 1.41, GRIS), ('Semana 8', '8 ensayos, 4.328', 1.32, 1.15, 1.53, AZUL),
        ('Semana 12', '4 ensayos, 2.814', 1.36, 1.15, 1.62, AZUL), ('Semana 24', '2 ensayos, 2.252', 1.16, .96, 1.41, GRIS)], .7, 9, (), 1, base=300)
    h.t(M0 + 18, 322, 'Remisión', NEG, 12.4, SALVIA)
    _bosque(h, x0, an, 340, 27, [
        ('Semana 4', '2 ensayos, 2.261 personas', 1.26, .93, 1.72, GRIS), ('Semana 8', '8 ensayos, 3.971', 1.58, 1.31, 1.92, SALVIA),
        ('Semana 12', '5 ensayos, 2.664', 2.23, 1.23, 4.04, SALVIA), ('Semana 24', '2 ensayos, 2.252', 1.06, .83, 1.34, GRIS)], .7, 9, (), 1, base=434)
    h.t(M0 + 18, 456, 'Remisión hasta la semana 12', NEG, 12.4, CIRUELA)
    _bosque(h, x0, an, 478, 27, [
        ('Lo pagó todo la industria', '3 ensayos, 290 personas', 4.89, 2.81, 8.52, VINO), ('Lo pagó en parte', '6 ensayos, 3.929', 1.57, 1.30, 1.90, OCRE),
        ('Un solo centro', '3 ensayos, 268', 3.96, 2.32, 6.78, VINO), ('Varios centros', '7 ensayos, 4.022', 1.62, 1.34, 1.95, OCRE)], .7, 9, (), 1, base=572)
    h.t(X(1) + 2, 613, 'más de 1: mejor con la prueba. En gris, diferencias no significativas', REG, 10.4, GRIS)
    h.columna(XT, T0, M1, T1, [
        ('Qué se comparó', 'La prueba lee variantes de CYP2D6, CYP2C19 y otros genes, y ordena los fármacos. Cada ensayo usó la suya, y el número de genes cambia mucho de una a otra.'),
        ('Llegar antes, no más lejos', f'Los autores lo interpretan como un atajo: se descarta antes el fármaco inadecuado, pero a los seis meses la remisión ya no difiere ({wa}).'),
        ('Quién paga', f'De los once ensayos, solo uno no recibió dinero de la industria. La ventaja fue mayor en los que pagó por completo, pequeños ({wa}).'),
        ('Otros sesgos', f'En el ensayo mayor los pacientes sabían su grupo. Los autores admiten análisis por protocolo, que puede exagerar el efecto ({wa}).'),
        ('En la resistente', f'Una revisión calcula unas 19 personas analizadas por cada remisión añadida ({lu}).')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Empírica · E2', 'Con la prueba remiten más pacientes a las 8 y 12 semanas. A las 4 y a las 24, la diferencia no es significativa.'),
        ('Qué no demuestra', 'Límite', 'Que convenga pedirla a todos, ni que sea rentable. La coste-efectividad sigue sin aclararse, y cada prueba comercial usa su propio método.'),
        consulta(h)])
    h.franja('Las guías no coinciden', f'CANMAT no recomienda la prueba de rutina ({ca}). Según el metaanálisis, la FDA advirtió de la validez y los posibles daños de estos paneles, mientras que guías neerlandesas y francesas los consideran útiles en potencia ({wa}).',
             'Guía E1; E2', f'genes candidatos: {p("candidato")}')
    c.showPage()


def investigacion(c, n):
    lu, go = _k(n, 'Lucido 2025', 'Goodwin 2022')
    h = Hoja(c, n, CAP, 'Fármacos en investigación: muchos candidatos y pocos resultados firmes',
             'Los registros de ensayos de Estados Unidos y Europa reunían 50 ensayos en depresión resistente a finales de 2024. El glutamato aporta más compuestos que ninguna otra vía, y varios ya han fracasado.',
             f'E · {lu} (búsqueda en registros, cerrada el 15 de diciembre de 2024; E6), {go} (2022; E3)')
    h.panel(M0, T0, XF, T1, f'Resultado frente a la comparación, en depresión resistente o con respuesta insuficiente ({lu})')
    G, S, O, V = 'GLUTAMATO', SALVIA, OCRE, VINO
    filas = [
        (G, 'Dextrometorfano y bupropión', '312', O, 'No superior a bupropión a las 6 semanas; sí en la primera'),
        (G, 'Esmetadona', '62', O, 'Mejor en fase 2; análisis intermedio desfavorable en fase 3 *'),
        (G, 'MIJ821', '70', O, 'Mejor a las 24 y 48 horas; no a las 6 semanas'),
        (G, 'Óxido nitroso', '24', S, 'Mejor a las 2 semanas de una sola sesión; ensayo cruzado'),
        (G, 'Rapastinel', '', V, 'Fracasó en tres ensayos de fase 3, tras una fase 2 favorable'),
        (G, 'AV-101', '185', V, 'Sin eficacia como fármaco añadido'),
        (G, 'Arketamina', '102', V, 'Sin diferencia con el placebo en fase 2 *'),
        (G, 'Decoglurant', '', V, 'Sin eficacia demostrada'),
        ('MONOAMINAS', 'Psilocibina, 25 mg', '233', S, f'Mejor que 1 mg en la semana 3 ({go})'),
        ('MONOAMINAS', 'Lumateperona, añadida', '', S, 'Mejor que el placebo en fase 3'),
        ('MONOAMINAS', 'Liafensina', '', O, 'Nula al principio; fase 2 favorable con un marcador genético *'),
        ('INMUNIDAD', 'Infliximab', '', O, 'Sin diferencia global; señal a posteriori con PCR elevada'),
        ('INMUNIDAD', 'Sirukumab, minociclina, celecoxib', '', V, 'Sin eficacia constante'),
        ('OPIOIDES', 'Buprenorfina y samidorfán', '', V, 'La FDA rechazó la combinación en 2019'),
        ('OPIOIDES', 'Aticaprant', '', V, 'No significativo; ensayo detenido por lentitud al reclutar'),
        ('OREXINA', 'Seltorexant, añadido', '', S, 'Mejor en ensayos limitados, sobre todo con mal sueño; en fase 3')]
    y0, paso = 212, 24.2
    xn, xp, xd, xr = M0 + 122, 388, 408, 424
    for x, s, al in ((xn, 'Fármaco', 'i'), (xp, 'Personas', 'd'), (xr, 'Resultado', 'i')):
        h.t(x, 189, s, NEG, 11, GRIS, al)
    cols = {G: CIRUELA, 'MONOAMINAS': AZUL, 'INMUNIDAD': OCRE, 'OPIOIDES': VINO, 'OREXINA': SALVIA}
    grupos = list(dict.fromkeys(f[0] for f in filas))
    for g in grupos:
        idx = [i for i, f in enumerate(filas) if f[0] == g]
        a, b = y0 + idx[0] * paso - 15, y0 + idx[-1] * paso + 7
        h.caja(M0 + 14, a, XF - 14, b, mezcla(cols[g], .07), r=4)
        h.caja(M0 + 14, a, M0 + 18, b, cols[g])
        h.t(M0 + 26, (a + b) / 2 + 4, g, NEG, 10.4, cols[g])
    for i, (g, f, k, col, s) in enumerate(filas):
        y = y0 + i * paso
        h.t(xn, y, f, MED, 11, TINTA, maxw=xp - xn - 24)
        if k:
            h.t(xp, y, k, REG, 10.8, GRIS, 'd')
        h.punto(xd, y - 4, 5.6, col)
        h.t(xr, y, s, REG, 10.8, TINTA, maxw=XF - 20 - xr)
    yy = 613
    for x, col, s in ((M0 + 22, S, 'superó'), (M0 + 84, O, 'solo en parte'), (M0 + 172, V, 'no superó')):
        h.punto(x, yy - 4, 5, col)
        h.t(x + 10, yy, s, REG, 10.4, GRIS)
    h.t(XF - 20, yy, '* Conocido por una nota de prensa de la empresa', REG, 10.4, GRIS, 'd')
    h.columna(XT, T0, M1, T1, [
        ('Por qué fallan', f'Cada ensayo define la resistencia a su manera: unos cuentan la psicoterapia o la intolerancia como fracaso, y otros ponen un máximo ({lu}).'),
        ('Resistentes que no lo son', 'Parte de los pacientes son falsos resistentes. El resto reúne mecanismos distintos, y un fármaco útil para unos pocos se pierde en la media.'),
        ('Fuera de la resistente', f'Dextrometorfano con bupropión superó al placebo en 327 pacientes sin resistencia. La FDA lo aprobó en 2022 para la depresión mayor ({lu}).'),
        ('Por síntoma', f'Otros 20 ensayos buscaban tratar la anhedonia, y 25, la ideación o la conducta suicidas ({lu}).'),
        ('Otras láminas', f'Esketamina, {p("esketamina")}; psilocibina, {p("psilocibina")}; antiinflamatorios, {p("antiinflamatorio")}; anhedonia, {p("anhedonia")}; seltorexant, {p("sueno")}.')])
    h.conclusiones(TC, 778, [
        ('Qué demuestra', 'Consenso · E6', 'Una fase 2 favorable no garantiza la fase 3. Rapastinel aumentaba la plasticidad sináptica y no mejoró la depresión.'),
        ('Qué no demuestra', 'Límite', 'El resultado actual de cada fármaco. Los datos llegan a enero de 2025, no se combinan en un metaanálisis y un autor declara vínculos con empresas.'),
        consulta(h)])
    c.showPage()


def sintesis16(c, n):
    r = _r(n)
    sintesis(c, n, 'CAP. 16  ·  SÍNTESIS', 'Fármacos y psicoterapia: igualdad en la media, diferencias en el detalle',
             'Los antidepresivos y las psicoterapias se parecen en eficacia. Se distinguen en lo que cuestan y en unas pocas formas de depresión que piden otra cosa.',
             'CANMAT pide contar con la gravedad, el riesgo, la respuesta en episodios anteriores, la preferencia y la disponibilidad, y preguntar por los efectos adversos en dos semanas. Si el primer tratamiento falla, empieza por revisar el diagnóstico (%s).' % (r('Lam 2024'),),
             [('Establecido', [
                 ('En la depresión leve se empieza por psicoterapia. En la grave se combina con fármaco.', f'E1 · {r("Lam 2024")} · {p("eleccion")}'),
                 ('Ser melancólica, ansiosa o atípica no orienta entre los antidepresivos de primera línea.', f'E3 · {r("Arnow 2015")} · {p("subtipos")}'),
                 ('Los tricíclicos son eficaces, se toleran peor y son más peligrosos en sobredosis.', f'E2 · {r("Anderson 2000", "Kamp 2024")} · {p("tricensayos")}'),
                 ('Los IMAO superan al placebo, y su límite es la seguridad.', f'E2 · {r("Giménez-Palomo 2024")} · {p("imao")}'),
                 ('Casi todas las psicoterapias estructuradas ayudan en grado parecido.', f'E2 · {r("Cuijpers 2021")} · {p("terapias")}'),
                 ('Ante una respuesta parcial, añadir supera a cambiar.', f'E1 · {r("Lam 2024")} · {p("anadir")}'),
                 ('La esketamina consigue más remisiones que la quetiapina en la depresión resistente.', f'E3 · {r("Reif 2023")} · {p("cabeza")}'),
                 ('Mirtazapina, trazodona, vortioxetina, agomelatina y duloxetina superan al placebo con razones de 1,51 a 1,89.', f'E2 · {r("Cipriani 2018")} · {p("mirtazapina", "trazodona", "vortioxetina", "agomelatina", "duloxetina")}')]),
              ('En discusión', [
                  ('Si el tricíclico es mejor en el paciente ingresado o en el melancólico.', f'E2 y E3 · {r("Anderson 2000", "Undurraga 2020", "Uher 2011")} · {p("respuesta", "subtipos", "tricensayos")}'),
                  ('Si la rapidez de la mirtazapina es efecto antidepresivo o mejor sueño.', f'E2 · {r("Watanabe 2011")} · {p("mirtazapina")}'),
                  ('Cuánto aporta la vortioxetina a la cognición, una vez descontado el ánimo.', f'Ficha · {r("EMA Brintellix")} · {p("vortioxetina")}'),
                  ('Si la duloxetina trata el dolor crónico sin depresión. Las agencias discrepan.', f'Ficha · {r("FDA duloxetina", "EMA Cymbalta")} · {p("duloxetina")}'),
                  ('Si la psilocibina supera a un antidepresivo corriente cuando nadie va a ciegas.', f'E2 · {r("Williams 2026")} · {p("psilocibina")}'),
                  ('Si añadir lamotrigina sirve en la depresión resistente. Dos metaanálisis se contradicen.', f'E2 · {r("Goh 2019", "Arnone 2025")} · {p("lamotrigina")}'),
                  ('Si conviene elegir el antidepresivo por los genes. La ventaja no se mantiene a los seis meses.', f'E2 · {r("Wang 2023")} · {p("farmacogenetica")}'),
                  ('Cuánto del efecto de la esketamina se debe a que el paciente reconoce lo que recibe.', f'Interpretación · {p("esketamina")}')]),
              ('Abierto', [
                  ('Qué tratamiento conviene a cada forma. La mayoría de los ensayos no las separa.', p('matriz')),
                  ('El peso y la vida sexual tras años de tratamiento.', f'E2 y E4 · {r("Pillinger 2025", "Petimar 2024")} · {p("costes")}'),
                  ('El lugar de los IMAO en la depresión resistente, con muy pocos ensayos.', f'E2 · {r("Giménez-Palomo 2024")}'),
                  ('Cuánto tiempo mantener la esketamina o el fármaco añadido.', p('esketamina', 'anadir')),
                  ('Cómo cegar un ensayo con una sustancia que se nota en una hora.', p('esketamina', 'psilocibina')),
                  ('Qué hacer tras el segundo fracaso. Las redes ordenan opciones que casi nadie ha comparado de frente.', f'E2 · {r("Zhou 2015", "Guo 2024")} · {p("estrella", "anadir", "cabeza")}'),
                  ('Si la trazodona a dosis de hipnótico tiene algún efecto sobre la depresión.', p('trazodona'))])],
             'Resumen de las %s' % p('eleccion', 'matriz', 'subtipos', 'costes', 'triciclicos', 'tricensayos', 'imao', 'mirtazapina', 'trazodona', 'vortioxetina', 'agomelatina', 'duloxetina', 'esketamina', 'terapias', 'anadir',
                                     'lamotrigina', 'cabeza', 'psilocibina', 'farmacogenetica', 'investigacion'))
