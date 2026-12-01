"""Atlas v3.16: dos láminas nuevas sobre la v3.15.1, del capítulo 4 («Course and Outcome») de Goodwin y Jamison (L13, 2007).

Fuente: Goodwin FK, Jamison KR, *Manic-Depressive Illness*, 2.ª ed., Oxford University Press, 2007 (L13). Las cifras son las que
recoge el libro de estudios originales (1979–2005); se citan con el año del estudio y la página impresa del libro («pág.»).
Las remisiones «p. N» usan la numeración de la v3.11 y se recalculan al construir. Clave F/E/I/H/G. No prescriptivo."""
import pages45 as P45
from pages43 import tag_ok, bars, X2, X3  # noqa: F401
from pages41 import panel, num, ctext, card_row, subtitle, chip, para, GREEN, DEP, MAN, DEPL, MANL, SOFT  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED
from pages38 import split_bar


# ================================================================== V · edad de inicio
def ageonset(n, part):
    it = new_page('Edad de inicio: de 28 a 22 años de media, con tres modas', 'PARTE %s  ·  CURSO · EDAD DE INICIO' % part,
                  tag_ok('E · L13 (2007; 37 estudios desde 1907) | E · opinión de expertos, 2007 | I · el descenso mezcla cohorte y definición | relación con pp. 55 y 56'), n)
    subtitle(it, 'Los estudios posteriores a 1990 sitúan el inicio seis años antes que los anteriores; la causa no está resuelta.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 700, t1, 'Edad media de inicio por estudio (años) · tabla 4–1, L13 pág. 122–123', accent=BLUE)
    bars(it, 68, t0 + 62, [
        ('Kupfer 2002 · 2.308 (registro Stanley)', 19.8, TEAL),
        ('Fogarty 1994 · 22 (hogares, manía)', 20.3, TEAL),
        ('Judd 2002, 2003 · 232 (NIMH, CDS)', 22.2, TEAL),
        ('Suppes 2001 · 261 (Stanley Network)', 22.9, TEAL),
        ('Bellivier 2001 · 211 (solo TB I)', 25.9, TEAL),
        ('Stephens y McHugh 1991 · 235 (1913–1940)', 26.7, OCHRE),
        ('Johnson 2000 · 190 (cuestionario)', 31.4, OCHRE),
    ], 35, 626, 330, pitch=36, h=18, suffix='')
    para(it, 68, t1 - 30, 'Barras turquesa: muestras reclutadas después de 1990; ocre: Stephens y McHugh (notas clínicas de 1913–1940) y Johnson (cuestionario retrospectivo, rango 14–78).', 620, size=9.6)
    panel(it, 712, t0, 1141, t1, 'Medias ponderadas del libro (pág. 123)', accent=PURPLE)
    it.append(text(736, t0 + 88, '22,2', 'Roboto-Bold', 38, TEAL))
    it.append(text(824, t0 + 80, 'años · 15 estudios desde 1990 (N = 4.494)', 'Roboto-Medium', 10.6, INK))
    it.append(text(736, t0 + 168, '28,1', 'Roboto-Bold', 38, OCHRE))
    it.append(text(824, t0 + 160, 'años · 22 estudios anteriores (N = 4.210)', 'Roboto-Medium', 10.6, INK))
    it.append(text(736, t0 + 248, '25,1', 'Roboto-Bold', 38, GRAY))
    it.append(text(824, t0 + 240, 'años · todos los estudios desde 1907 (N = 8.704)', 'Roboto-Medium', 10.6, INK))
    para(it, 736, t0 + 290, 'Los propios autores advierten que las medias se inflan con pocos inicios tardíos; las medianas, cuando se dan, rondan los 20 años (pág. 121).', 380, size=10.6, lead=14.6)
    card_row(it, [
        dict(title='Tres modas', pill='E · L13', body=[
            'Bellivier (2001; 211 TB I) ajustó un modelo mixto con tres grupos de inicio, medias de 16,9, 26,9 y 46,2 años. Se replicó en 368 pacientes '
            '(Bellivier 2003), y los hermanos tendían a caer en el mismo grupo (p = 0,0001). En siete estudios agrupados (2.968 pacientes), el pico '
            'está en 15–19 años, seguido de 20–24 y 10–14 (pág. 124).']),
        dict(title='Qué acompaña al inicio precoz', pill='E · L13', body=[
            'Ciclación rápida, ansiedad comorbida, conducta suicida, psicosis y resistencia al tratamiento (pág. 125). Carlson (2002; 123 pacientes) halló '
            'peor evolución con inicio antes de los 19 años. En cambio, la edad de inicio no distinguió manía mixta de pura ni TB I de TB II (Benazzi 1999).']),
        dict(title='Por qué hay que leerlo con cautela', pill='I', body=[
            'La edad de los primeros síntomas, la del primer episodio con criterios y la del primer contacto clínico son tres cosas distintas; el libro '
            'recomienda el primer episodio con criterios CIE-10 o DSM-IV (pág. 121). Además, el texto (pág. 121) y la tabla 4–1 (pág. 123) describen de forma '
            'no coincidente la cohorte de Kupfer 2002: aquí se sigue el texto (cohorte de 1900–1939, 3,5 años mayor al inicio).'])],
        488, X3, where='ageonset', bsize=11.4, lead=16.2)
    return it


# ================================================================== V · resultado a largo plazo
def longoutcome(n, part):
    it = new_page('Resultado a largo plazo: pocas remisiones completas', 'PARTE %s  ·  CURSO · RESULTADO' % part,
                  tag_ok('E · L13 (2007; cohortes de 1979 a 2005) | E · opinión de expertos, 2007 | I · cohortes no comparables entre sí | relación con pp. 61 y 62'), n)
    subtitle(it, 'En las cohortes prospectivas posteriores a 1990, la recuperación completa es la excepción y la sintomática precede a la funcional.')
    t0, t1 = 128.0, 450.0
    panel(it, 50, t0, 1141, t1, 'Cohortes prospectivas, agrupadas por centro de reclutamiento · tabla 4–5, L13 pág. 142', accent=BLUE)
    cols = [('Cohorte (primer autor, año)', 68), ('N', 330), ('Seguimiento', 392), ('Hallazgo que recoge el libro', 520)]
    rows = [
        ['Chicago (Harrow 1990; Goldberg 1995)', '139', 'hasta 4 años', 'Subgrupo bipolar: 41 % buen resultado global, 22 % mal resultado.'],
        ['McLean-Harvard I (Tohen 1990)', '75', 'hasta 4 años', 'Multiepisodio: 28 % mal resultado funcional; 28 % sin episodios.'],
        ['UCLA (Gitlin 1995)', '82', 'hasta 5 años', 'Solo el 17 % «constantemente eutímico».'],
        ['Cincinnati I (Keck 1998)', '134', 'hasta 1 año', 'Recuperación sindrómica 48 %, sintomática 28 %, funcional 24 %.'],
        ['McLean-Harvard II (Tohen 2000, 2003)', '173', 'hasta 4 años', 'Primer episodio: 98 % sindrómica, 72 % sintomática, 43 % funcional.'],
        ['Stanley Foundation Network (Post 2001)', '648', 'hasta 1 año', '33 % sustancialmente bien; 63 % con ciclación rápida; deprimidos el 33 % del tiempo, maníacos el 11 %.'],
        ['Zúrich (Angst y Preisig 1995)', '406', 'hasta 40 años', 'Solo el 16 % recuperado del todo; 16 % con evolución crónica.'],
    ]
    y = t0 + 52
    for ttl, x in cols:
        it.append(text(x, y, ttl, 'Roboto-Bold', 11, NAVY))
    it.append(line_top(68, y + 8, 1123, y + 8, stroke=LINE, lw=0.8))
    y += 27
    for r in rows:
        hmax = 1
        for k, cell in enumerate(r):
            xs = [c[1] for c in cols] + [None]
            w = (xs[k + 1] - xs[k] - 12) if xs[k + 1] else 1123 - xs[k]
            fnt = 'Roboto-Medium' if k == 0 else 'Roboto-Regular'
            lines = wrap(cell, fnt, 11.4, w)
            for j, ln in enumerate(lines):
                it.append(text(xs[k], y + j * 15.4, ln, fnt, 11.4, INK if k == 0 else GRAY))
            hmax = max(hmax, len(lines))
        y += hmax * 15.4 + 13
        it.append(line_top(68, y - 12, 1123, y - 12, stroke=LINE, lw=0.4))
    card_row(it, [
        dict(title='Cuánto tiempo enfermos', pill='E · L13', body=[
            'En la cohorte NIMH (CDS), 146 pacientes con TB I y hasta 20 años de seguimiento (media 12,8) estuvieron sintomáticos el 47 % del tiempo: '
            'el 32 % del total en depresión, el 9 % en manía o hipomanía y el 6 % en estados mixtos. La depresión subsindrómica fue casi tres veces más '
            'frecuente que la mayor (pág. 145, tras Judd 2002).']),
        dict(title='Mortalidad', pill='E · L13', body=[
            'La razón de mortalidad estandarizada media de los estudios recientes ronda 2,3, frente a cifras de hasta 6 en los antiguos, que no separaban '
            'bipolares de unipolares (pág. 146). En un estudio observacional, sin control estadístico de confusores, la razón de mortalidad por suicidio fue 6,4 en tratados '
            'y 29,2 en no tratados. Los autores atribuyen la normalización de la mortalidad con litio, en parte, a su efecto antisuicida.']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los propios autores señalan sesgo de selección, efecto del tratamiento sobre el «curso natural» y publicaciones repetidas de un mismo '
            'conjunto de datos. Las cohortes representan pacientes distintos: McLean-Harvard II se parece a los casos kraepelinianos, la CDS a '
            'una enfermedad «moderna» con depresión y comorbilidad (pág. 143).'])],
        466, X3, where='longoutcome', bsize=11.2, lead=16.0)
    return it


# ================================================================== XIV · suicidio: razón de mortalidad y riesgo vital
def suicide_rates(n, part):
    it = new_page('Suicidio bipolar: mortalidad estandarizada y riesgo vital', 'PARTE %s  ·  SUICIDIO · CIFRAS CON FECHA' % part,
                  tag_ok('E · L13 (2007; estudios de 1937 a 2005) | E · opinión de expertos, 2007 | I · las cifras no son comparables entre sí | relación con pp. 125 y 126'), n)
    subtitle(it, 'Las razones de mortalidad por suicidio rondan 15–22 en los metaanálisis; el riesgo vital baja del 19 % al 4–8 % según la gravedad de la muestra.')
    t0, t1 = 128.0, 408.0
    panel(it, 50, t0, 585, t1, 'Razón de mortalidad estandarizada por suicidio (L13, págs. 249–251)', accent=RED)
    bars(it, 68, t0 + 62, [
        ('Harris y Barraclough 1997 · TB · 3.700', 15.0, RED),
        ('Harris y Barraclough 1997 · depresión mayor', 20.4, GRAY),
        ('Tondo 2003 · TB, varones · 28 estudios', 14.9, RED),
        ('Tondo 2003 · TB, mujeres', 21.1, RED),
        ('Osby 2005 · TB, varones · 15.386', 15.0, RED),
        ('Osby 2005 · TB, mujeres', 22.4, RED),
    ], 25, 520, 290, pitch=34, h=17, suffix='')
    para(it, 68, t1 - 14, 'Harris y Barraclough: 14 estudios de 1945 a 1992. Tondo: 28 estudios de 1945 a 2001. Osby: cohorte sueca.', 500, size=9.6)
    panel(it, 600, t0, 1141, t1, 'Riesgo de suicidio a lo largo de la vida (%)', accent=PURPLE)
    bars(it, 618, t0 + 62, [
        ('30 estudios, 1937–1988 (rango 9–60)', 19.0, PURPLE),
        ('Sharma y Markar 1994 · ~500, 1970–1987', 15.0, PURPLE),
        ('Bostwick y Pankratz 2000 · ingresados', 8.6, TEAL),
        ('Bostwick y Pankratz 2000 · no ingresados', 4.0, TEAL),
        ('Inskip 1998 · afectivos, Reino Unido', 6.0, OCHRE),
        ('Inskip 1998 · al inicio de la enfermedad', 24.5, OCHRE, '23–26 %'),
    ], 25, 520, 290, pitch=34, h=17)
    para(it, 618, t1 - 14, 'Bostwick y Pankratz: ingresados por riesgo suicida. Inskip: trastorno afectivo.', 500, size=9.6)
    card_row(it, [
        dict(title='Intentos previos por diagnóstico', pill='E · L13', body=[
            'Seis estudios de 1976 a 1999 (Rihmer y Kiss 2002, tabla 8–1): 12 % en depresión unipolar (143 de 1.234), 17 % en TB I (103 de 606) '
            'y 24 % en TB II (68 de 253). La diferencia entre TB II y TB I tuvo p < 0,02 (pág. 251).']),
        dict(title='Contacto asistencial previo', pill='E · L13', body=[
            'El 45 % de quienes se suicidaron había visto a su médico de atención primaria en el mes previo y el 20 % había contactado con salud mental '
            '(Luoma 2002, 40 estudios). Cerca de la mitad nunca tuvo diagnóstico psiquiátrico, aunque retrospectivamente más del 90 % lo habría tenido (págs. 247–248).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los autores atribuyen las cifras antiguas, más altas, a peor evolución antes del litio (pág. 249) y la ventaja aparente del TB frente a la depresión '
            'unipolar a la heterogeneidad de ésta y a los estados mixtos sin reconocer (pág. 250). Su consejo: suponer riesgo alto en ambos (opinión de 2007).'])],
        424, X3, where='suiciderates', bsize=11.0, lead=15.6)
    return it


# ================================================================== VII · comorbilidad: alcohol y ansiedad
def comorbid(n, part):
    it = new_page('Comorbilidad bipolar: alcohol y ansiedad, con su fecha', 'PARTE %s  ·  COMORBILIDAD · ALCOHOL Y ANSIEDAD' % part,
                  tag_ok('E · L13 (2007; ECA 1990, estudios de 1969 a 2006) | E · opinión de expertos, 2007 | I · cifras que dependen del instrumento | relación con p. 73'), n)
    subtitle(it, 'Casi la mitad de los TB I del ECA había tenido abuso o dependencia de alcohol; en muestras clínicas, hasta tres de cada cuatro.')
    t0, t1 = 128.0, 410.0
    panel(it, 50, t0, 585, t1, 'Abuso o dependencia de alcohol a lo largo de la vida (%) (L13, pág. 226)', accent=RED)
    bars(it, 68, t0 + 62, [
        ('Depresión unipolar · ECA (Regier 1990)', 17.0, GRAY),
        ('TB I · ECA (Regier 1990)', 46.0, RED),
        ('TB en consulta · tres estudios, 1969–1985', 67.5, RED, '60–75 %'),
    ], 75, 520, 290, pitch=48, h=20)
    para(it, 68, t1 - 62, 'Con criterios diagnósticos formales, entre el 12 y el 57 % de las personas con dependencia alcohólica tenía un trastorno del ánimo; con escalas, '
         'hasta el 98 % (Bernadt y Murray 1986). El rango depende del instrumento.', 500, size=10.2, lead=14)
    panel(it, 600, t0, 1141, t1, 'Ansiedad comórbida en el trastorno bipolar (L13, págs. 234–235)', accent=BLUE)
    bars(it, 618, t0 + 62, [
        ('Pánico · ECA, TB I y II', 21.0, BLUE),
        ('Pánico · población general', 0.8, GRAY),
        ('TOC · ECA, TB I y II', 21.0, BLUE),
        ('TOC · población general', 2.6, GRAY),
        ('Cualquier ansiedad · McElroy 2001, 288', 42.0, BLUE),
    ], 45, 520, 270, pitch=34, h=17)
    para(it, 618, t1 - 14, 'Robins y Regier 1991 (ECA). McElroy: la misma cifra del 42 % para el abuso de sustancias.', 500, size=9.6)
    card_row(it, [
        dict(title='Según el subtipo', pill='E · L13', body=[
            'En Finlandia (Mantere 2006), la ansiedad comórbida fue del 56,5 % en TB II, 52,5 % en depresión mayor y 35,6 % en TB I. El abuso de sustancias es más '
            'frecuente en TB I que en TB II; la ansiedad, quizá al revés (pág. 234, tras Judd 2003).']),
        dict(title='Qué empeora', pill='E · L13', body=[
            'En STEP-BD, la ansiedad comórbida se asoció a inicio más precoz, menor probabilidad de recuperación, peor rol y menor calidad de vida (Otto 2006). '
            'Con ansiedad alta hubo más intentos, más alcohol y peor respuesta al litio (Young 1993).']),
        dict(title='Lectura y límites', pill='I', body=[
            'El libro recuerda que sigue sin acuerdo si el alcohol precede o sigue al inicio de la enfermedad (pág. 226). Las cifras de 1969 a 1990 usan criterios '
            'distintos a los actuales; sirven para el orden de magnitud, no para estimar prevalencias de hoy.'])],
        426, X3, where='comorbid', bsize=11.0, lead=15.6)
    return it


# ================================================================== XI · profilaxis: ensayos frente a placebo y fuerza de la evidencia
def maintain(n, part):
    it = new_page('Profilaxis: ensayos frente a placebo y fuerza de la evidencia', 'PARTE %s  ·  MANTENIMIENTO · ENSAYOS' % part,
                  tag_ok('E · L13 (2007; tablas 20–10 y 20–12, adaptadas de Ghaemi y Hsu 2005) | E · opinión de expertos, 2007 | I · los signos + miden la fuerza de los datos | relación con pp. 96 y 99'), n)
    subtitle(it, 'Hasta 2006 había 26 ensayos aleatorizados frente a placebo (3.720 pacientes); 17 eran de litio. Los autores distinguen profilaxis verdadera y continuación.')
    t0, t1 = 128.0, 436.0
    panel(it, 50, t0, 640, t1, 'Ensayos de mantenimiento frente a placebo (tabla 20–10, pág. 832)', accent=BLUE)
    cols = [('Fármaco', 68), ('Ensayos', 218), ('N', 288), ('Hallazgo que recoge el libro', 338)]
    rows = [['Litio', '17', '1.551', 'Diferencias similares con y sin retirada brusca previa.'],
            ['Carbamazepina', '2', '32', 'Diferencia modesta con placebo.'],
            ['Lamotrigina', '2', '645', 'Gana a placebo sobre todo por prevenir depresión; el litio, por prevenir manía.'],
            ['Lamotrigina, ciclación rápida', '1', '182', 'Superior a placebo en el subgrupo TB II (análisis secundario).'],
            ['Divalproato', '1', '372', 'El criterio principal no separó; sí algunos secundarios.'],
            ['Fluoxetina', '1', '10', 'Posible beneficio en TB II (análisis post hoc).'],
            ['Olanzapina', '1', '361', 'Retrasa recaídas; el 75 % de las del placebo, en los dos primeros meses.'],
            ['Aripiprazol', '1', '567', 'Menos recaídas maníacas; ensayo de seis meses.'],
            ['Total', '26', '3.720', '']]
    y = t0 + 52
    for ttl, x in cols:
        it.append(text(x, y, ttl, 'Roboto-Bold', 10.4, NAVY))
    it.append(line_top(68, y + 8, 622, y + 8, stroke=LINE, lw=0.8))
    y += 26
    for r in rows:
        hmax = 1
        xs = [c[1] for c in cols] + [None]
        for k, cell in enumerate(r):
            w = (xs[k + 1] - xs[k] - 10) if xs[k + 1] else 622 - xs[k]
            fnt = 'Roboto-Medium' if (k == 0 or r[0] == 'Total') else 'Roboto-Regular'
            lines = wrap(cell, fnt, 10.0, w) if cell else ['']
            for j, ln in enumerate(lines):
                it.append(text(xs[k], y + j * 13.2, ln, fnt, 10.0, INK if k == 0 else GRAY))
            hmax = max(hmax, len(lines))
        y += hmax * 13.2 + 6
        it.append(line_top(68, y - 11, 622, y - 11, stroke=LINE, lw=0.4))
    panel(it, 652, t0, 1141, t1, 'Fuerza de la evidencia, monoterapia (tabla 20–12, pág. 838)', accent=PURPLE)
    cols2 = [('Fármaco', 670), ('Depr.', 790), ('Manía', 846), ('Profilaxis', 906), ('Continuación', 1010)]
    rows2 = [['Litio', '++', '+++', '++++', '++++'], ['Valproato', '+', '+++', '+?', '+?'], ['Carbamazepina', '+/−', '+++', '+', '?'],
             ['Lamotrigina', '++', '—', '+++', '+++'], ['Olanzapina', '+', '+++', '+?', '+'], ['Aripiprazol', 'sin datos', '+++', 'sin datos', '+'],
             ['Quetiapina', '++', '+++', 'sin datos', 'sin datos']]
    y2 = t0 + 52
    for ttl, x in cols2:
        it.append(text(x, y2, ttl, 'Roboto-Bold', 10.4, NAVY))
    it.append(line_top(670, y2 + 8, 1123, y2 + 8, stroke=LINE, lw=0.8))
    y2 += 28
    for r in rows2:
        for k, cell in enumerate(r):
            it.append(text(cols2[k][1], y2, cell, 'Roboto-Medium' if k == 0 else 'Roboto-Regular', 10.4, INK if k == 0 else GRAY))
        y2 += 24
        it.append(line_top(670, y2 - 15, 1123, y2 - 15, stroke=LINE, lw=0.4))
    para(it, 670, y2 + 6, 'Los signos + indican la fuerza de los datos, no el tamaño del efecto (nota de la tabla). «Profilaxis» es la verdadera, con datos de más de seis meses tras la fase aguda; '
         '«Continuación» es la prevención de recaídas (la indicación «de mantenimiento» de la FDA). El libro rotula las dos primeras columnas «Depression» y «Mania».', 450, size=9.6, lead=13.2)
    card_row(it, [
        dict(title='Litio frente a lamotrigina', pill='E · L13', body=[
            'En los dos ensayos con litio, lamotrigina y placebo, ambos fármacos retrasaron la necesidad de intervenir; cerca de la mitad de los pacientes con fármaco activo '
            'necesitó tratamiento añadido, frente a más del 80 % con placebo (pág. 833).']),
        dict(title='Por qué los autores dudan', pill='E · L13', body=[
            'En olanzapina, casi toda la diferencia con placebo surge en los dos primeros meses, plazo que consideran corto para hablar de prevención de episodios nuevos; '
            'el ensayo de aripiprazol duró seis meses, también corto para la profilaxis verdadera (pág. 838).']),
        dict(title='Lectura y límites', pill='I', body=[
            'La tabla es de 2007 y no recoge ensayos posteriores. Las cifras de eficacia por polo y los NNT de los dosieres están en pp. 96 y 99; aquí solo se ve cuántos '
            'ensayos y cuántos pacientes sostienen cada afirmación. Opinión de expertos, no recomendación de tratamiento.'])],
        452, X3, where='maintain', bsize=10.8, lead=15.2)
    return it


def _tabla(it, x0, x1, y0, cols, rows, fs=10.0, step=13.2, last_bold=False):
    """Tabla de texto: cols = [(titulo, x)], rows = lista de filas; devuelve la y final."""
    y = y0
    for ttl, x in cols:
        it.append(text(x, y, ttl, 'Roboto-Bold', 10.4, NAVY))
    it.append(line_top(x0, y + 8, x1, y + 8, stroke=LINE, lw=0.8))
    y += 26
    for ri, r in enumerate(rows):
        hmax = 1
        xs = [c[1] for c in cols] + [None]
        bold = last_bold and ri == len(rows) - 1
        for k, cell in enumerate(r):
            w = (xs[k + 1] - xs[k] - 10) if xs[k + 1] else x1 - xs[k]
            fnt = 'Roboto-Medium' if (k == 0 or bold) else 'Roboto-Regular'
            lines = wrap(cell, fnt, fs, w) if cell else ['']
            for j, ln in enumerate(lines):
                it.append(text(xs[k], y + j * step, ln, fnt, fs, INK if k == 0 else GRAY))
            hmax = max(hmax, len(lines))
        y += hmax * step + 6
        it.append(line_top(x0, y - 11, x1, y - 11, stroke=LINE, lw=0.4))
    return y


# ================================================================== XI · mania aguda: ensayos frente a placebo
def maniatrials(n, part):
    it = new_page('Mania aguda: ensayos frente a placebo y respuesta', 'PARTE %s  ·  MANÍA · ENSAYOS CON PLACEBO' % part,
                  tag_ok('E · L13 (2007; tabla 18–1 y fig. 18–4, de Bowden 2005) | G · respuestas leídas del gráfico | I · las filas no suman el total impreso | relación con p. 94'), n)
    subtitle(it, 'En 2007, el libro recoge nueve fármacos con ensayos aleatorizados frente a placebo en mania aguda; el placebo respondió en torno al 25 %.')
    t0, t1 = 128.0, 436.0
    panel(it, 50, t0, 570, t1, 'Ensayos con placebo, monoterapia (tabla 18–1, pág. 730)', accent=BLUE)
    rows = [['Litio', '5', '358'], ['Carbamazepina', '4', '600'], ['Valproato', '2', '215'], ['Olanzapina', '2', '254'],
            ['Risperidona', '2', '549'], ['Ziprasidona', '2', '412'], ['Quetiapina', '2', '386'], ['Aripiprazol', '2', '534'],
            ['Fenitoína', '1', '27'], ['Total impreso en el libro', '20', '2.137']]
    _tabla(it, 68, 552, t0 + 52, [('Fármaco', 68), ('Estudios', 260), ('Pacientes*', 380)], rows, fs=10.4, step=13.4, last_bold=True)
    para(it, 68, t1 - 22, '* Grupos de fármaco y placebo sumados. Las filas suman 22 estudios y 3.335 pacientes (suma del atlas), no los 20 y 2.137 impresos.', 480, size=9.4, lead=12.4)
    panel(it, 586, t0, 1141, t1, 'Respuesta ≥ 50 % a 3 semanas (fig. 18–4, pág. 730)', accent=RED)
    bars(it, 604, t0 + 62, [
        ('Litio 1.950 mg/d · n = 134', 50.0, RED, '≈ 50 %'),
        ('Divalproato 1.694 mg/d · n = 255', 45.0, RED, '≈ 45 %'),
        ('Carbamazepina 707 mg/d · n = 223', 50.0, RED, '≈ 50 %'),
        ('Risperidona 4,9 mg/d · n = 273', 60.0, PURPLE, '≈ 60 %'),
        ('Olanzapina 16 mg/d · n = 304', 55.0, PURPLE, '≈ 55 %'),
        ('Quetiapina 575 mg/d · n = 208', 45.0, PURPLE, '≈ 45 %'),
        ('Ziprasidona 121 mg/d · n = 268', 45.0, PURPLE, '≈ 45 %'),
        ('Aripiprazol 28 mg/d · n = 260', 43.0, PURPLE, '≈ 43 %'),
        ('Placebo · n = 1.265', 25.0, GRAY, '≈ 25 %'),
    ], 65, 520, 250, pitch=24.5, h=14)
    para(it, 604, t1 - 26, 'Rojo: estabilizadores; violeta: antipsicóticos. Valores leídos del gráfico (±2 puntos); en el texto solo constan el 49 % del litio y el 25 % del placebo.', 520, size=9.2, lead=12.2)
    card_row(it, [
        dict(title='El ensayo mayor con litio', pill='E · L13', body=[
            'Fue diseñado para estudiar el divalproato, con litio y placebo como controles (Bowden 1994; Swann 1997, 2002). Con litio respondió el 49 % de los pacientes '
            'en tres semanas, frente al 25 % con placebo; cerca de la mitad tenía mala respuesta previa al litio (pág. 730).']),
        dict(title='Velocidad de acción', pill='E · L13', body=[
            'Los autores dicen que, a las tres semanas, el litio es tan eficaz como otros antimaníacos y que algunos estudios mostraron inicio en 10 días, '
            'aunque la variabilidad de dosis y niveles impide fijar el momento exacto de inicio (pág. 730).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los ensayos son anteriores a 2007 y miden la respuesta en tres semanas, no la remisión sostenida. Las escalas y poblaciones varían entre ensayos, así que las barras '
            'no se comparan fármaco a fármaco; para eso están la red de Cipriani (p. 93) y los NNT (p. 94). Opinión de expertos de 2007.'])],
        452, X3, where='maniatrials', bsize=10.6, lead=14.8)
    return it


# ================================================================== XI · depresión bipolar: ensayos frente a placebo
def depresstrials(n, part):
    it = new_page('Depresión bipolar: ensayos frente a placebo y litio', 'PARTE %s  ·  DEPRESIÓN · ENSAYOS CON PLACEBO' % part,
                  tag_ok('E · L13 (2007; tablas 19–1 y 19–3, adaptadas de Ghaemi y Hsu 2005) | G · % calculados de las fracciones | I · estudios de 1969 a 1975 con muestras pequeñas | relación con p. 95'), n)
    subtitle(it, 'Hasta 2005, treinta y un ensayos con placebo (3.005 pacientes) sostenían la eficacia aguda de nueve fármacos; el litio tuvo diez, con 179 pacientes.')
    t0, t1 = 128.0, 436.0
    panel(it, 50, t0, 690, t1, 'Ensayos con placebo, monoterapia (tabla 19–1, pág. 759)', accent=BLUE)
    rows = [['Litio', '10', '179', 'Efecto moderado.'],
            ['Carbamazepina', '3', '30', 'Efecto pequeño.'],
            ['Lamotrigina', '3', '432', 'Efecto moderado a grande.'],
            ['Olanzapina', '1', '833', 'Efecto pequeño; mejora sobre todo insomnio, ansiedad y anorexia.'],
            ['Valproato', '3', '89', 'Efecto moderado; tendencia (p = 0,1) en un estudio.'],
            ['Imipramina', '5', '638', 'Efecto similar al del litio.'],
            ['Desipramina', '1', '12', 'Efecto similar al del litio.'],
            ['Fluoxetina', '3', '255', 'Problemas metodológicos; quizá equivalente a los tricíclicos.'],
            ['Moclobemida', '2', '537', 'Bajo viraje a manía (TB II).'],
            ['Total', '31', '3.005', '']]
    _tabla(it, 68, 672, t0 + 52, [('Fármaco', 68), ('Ensayos', 200), ('N*', 270), ('Hallazgo que recoge el libro', 330)], rows, fs=9.8, step=12.6, last_bold=True)
    panel(it, 706, t0, 1141, t1, 'Litio en depresión hospitalaria (%) (tabla 19–3, pág. 760)', accent=RED)
    bars(it, 724, t0 + 62, [
        ('TB · 4 estudios con datos, 1969–1975', 79.0, RED, '79 % (64/81)'),
        ('Unipolar · mismos estudios', 36.0, GRAY, '36 % (20/55)'),
        ('Goodwin 1972 · TB', 80.0, RED, '80 % (32/40)'),
        ('Goodwin 1972 · unipolar', 33.0, GRAY, '33 % (4/12)'),
        ('Baron 1975 · TB', 78.0, RED, '78 % (7/9)'),
        ('Baron 1975 · unipolar', 21.0, GRAY, '21 % (3/14)'),
    ], 100, 390, 200, pitch=32, h=16)
    para(it, 724, t1 - 26, 'Los totales son los del pie de tabla; el resto, cálculo del atlas. Noyes 1974: 6/6 en TB y 7/16 en unipolar.', 400, size=9.2, lead=12.2)
    card_row(it, [
        dict(title='Plazo de respuesta', pill='E · L13', body=[
            'Los estudios de litio en depresión sugerían mayor utilidad en la depresión bipolar que en la unipolar (menos recurrente) y una respuesta más lenta que '
            'con tricíclicos, de unas 3 a 8 semanas (pág. 759).']),
        dict(title='El único ensayo comparativo', pill='E · L13', body=[
            'Nemeroff 2001 es el único ensayo doble ciego de litio en monoterapia frente a antidepresivos de segunda generación: con litemias ≥ 0,8 mEq/l, el litio solo '
            'igualó a litio más paroxetina o imipramina (análisis secundario). Muchos pacientes ya habían fracasado con litio, así que los autores creen que infravalora su eficacia (pág. 761).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los seis estudios de litio de 1969 a 1975 tenían entre 10 y 52 pacientes; el libro cita críticas por diseños de retirada y pocos sujetos (pág. 761). '
            'La tabla llega a 2005 (Ghaemi y Hsu). * Fármaco y placebo sumados. Opinión de expertos, no recomendación.'])],
        452, X3, where='depresstrials', bsize=10.6, lead=14.8)
    return it


# ================================================================== XIV · genética del suicidio: gemelos y adopción
def suicide_gen(n, part):
    it = new_page('Genética del suicidio: gemelos y adopción', 'PARTE %s  ·  SUICIDIO · GEMELOS Y ADOPCIÓN' % part,
                  tag_ok('E · L13 (2007; tablas 8–2 y 8–3, de Baldessarini y Hennen 2004) | G · % calculados de las fracciones | I · no es específico del trastorno bipolar | relación con la parte IX'), n)
    subtitle(it, 'Los gemelos monocigóticos concuerdan en suicidio o intento en torno al 23 %, pero el cociente de 175 con los dicigóticos se considera poco fiable.')
    t0, t1 = 128.0, 408.0
    panel(it, 50, t0, 585, t1, 'Gemelos: suicidio o intento del cogemelo (%) (tabla 8–2, pág. 257)', accent=PURPLE)
    bars(it, 68, t0 + 62, [
        ('Siete estudios · monocigóticos · 401/1.704', 23.5, PURPLE, '23,5 %'),
        ('Siete estudios · dicigóticos · 2/1.486', 0.135, GRAY, '0,135 %'),
        ('Roy 1991 · monocigóticos · 7/62', 11.3, PURPLE, '11,3 %'),
        ('Roy 1991 · dicigóticos · 2/114', 1.8, GRAY, '1,8 %'),
        ('Statham 1998 · monocigóticos · 365/1.538', 23.7, PURPLE, '23,7 %'),
        ('Statham 1998 · dicigóticos · 0/1.199', 0.0, GRAY, '0 %'),
    ], 30, 520, 270, pitch=34, h=17)
    para(it, 68, t1 - 14, 'Roy 1991: solo suicidios consumados; Statham 1998: solo intentos; el total mezcla ambos.', 500, size=9.4, lead=12.4)
    panel(it, 600, t0, 1141, t1, 'Adopción: suicidio en familiares (%) (tabla 8–3, pág. 258)', accent=TEAL)
    bars(it, 618, t0 + 62, [
        ('Kety 1968 · biológicos · 5/156', 3.20, TEAL, '3,2 %'),
        ('Kety 1968 · adoptivos · 1/83', 1.20, GRAY, '1,2 %'),
        ('Wender 1986 · biológicos · 15/387', 3.88, TEAL, '3,9 %'),
        ('Wender 1986 · adoptivos · 1/180', 0.56, GRAY, '0,6 %'),
        ('Conjunto de ambos · biológicos · 20/543', 3.68, TEAL, '3,7 %'),
        ('Conjunto de ambos · adoptivos · 2/263', 0.76, GRAY, '0,8 %'),
    ], 5, 520, 250, pitch=34, h=17)
    para(it, 618, t1 - 26, 'Cociente de riesgo del conjunto: 4,84 (IC 95 %: 1,14–20,6). Una sola base danesa de adopciones, 1924–1947.', 500, size=9.4, lead=12.4)
    card_row(it, [
        dict(title='Por qué el 175 no se sostiene', pill='E · L13', body=[
            'La tasa de dicigóticos (0,1 %) sale de solo 2 suicidios entre más de mil pares: la captación de casos fue probablemente incompleta. '
            'Con el 9 % que suelen dar los estudios de hermanos, el cociente baja a 2,6 (pág. 256; 2,62 en la tabla 8–2, pág. 257).']),
        dict(title='Más allá del trastorno', pill='E · L13', body=[
            'Qin 2002 (4.262 suicidios de 9 a 45 años, 1981–1997): antecedente familiar de suicidio, cociente 2,58, y de enfermedad psiquiátrica, 1,31, de forma independiente. '
            'Kety (1987) propuso la impulsividad como factor propio; Swann 2005 la halló en 48 pacientes bipolares con suicidalidad grave (págs. 257–258).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los probandos de Kety 1968 tenían trastornos tipo esquizofrenia; los de Schulsinger 1979, suicidio; los de Wender 1986, trastornos del ánimo. '
            'Los datos genéticos no son específicos del trastorno bipolar y no sirven para estimar riesgo individual. Opinión de expertos de 2007.'])],
        424, X3, where='suicidegen', bsize=10.6, lead=14.8)
    return it


NEW47 = [ageonset, longoutcome, suicide_rates, comorbid, maintain, maniatrials, depresstrials, suicide_gen]
INSERT = sorted(P45.INSERT + [(55, ageonset), (62, longoutcome), (73, comorbid), (99, maintain), (125, suicide_rates),
                              (94, maniatrials), (95, depresstrials), (125, suicide_gen)], key=lambda t: t[0])
