"""Cartas vitales de la depresión unipolar, calibradas con las láminas y las fuentes del atlas «El espectro depresivo mayor»."""
CIR, VINO, OCRE, SALV, AZUL, VIOL = (0.35, 0.21, 0.38), (0.60, 0.23, 0.31), (0.69, 0.50, 0.18), (0.31, 0.50, 0.42), (0.25, 0.42, 0.58), (0.47, 0.30, 0.55)
SAL2, OCR2, GRI = (0.50, 0.66, 0.59), (0.83, 0.70, 0.45), (0.62, 0.62, 0.65)


def f(pol, sev, n):
    return [(pol, sev, '')] * n


def g(n):
    return [('asx', None, '')] * n


def ep(n, a=0.12, b=0.14, c=0.16, d=0.18, pico='may'):
    a, b, c, d = (max(1, round(n * q)) for q in (a, b, c, d))
    if pico == 'men':
        return f('dep', 'sub', a) + f('dep', 'men', max(1, n - a - d)) + f('dep', 'sub', d)
    return f('dep', 'sub', a) + f('dep', 'men', b) + f('dep', 'may', max(1, n - a - b - c - d)) + f('dep', 'men', c) + f('dep', 'sub', d)


def cv(pts, n):
    out = []
    for i in range(n):
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if a <= i <= b:
                out.append(va + (vb - va) * (i - a) / float(max(1, b - a))); break
    return out


def func(w, base=0.86, win=3):
    d = {'sub': 0.18, 'men': 0.42, 'may': 0.68}
    v = [base - (d[x[1]] if x[1] else 0) for x in w]
    return [sum(v[max(0, i - win):i + win + 1]) / len(v[max(0, i - win):i + win + 1]) for i in range(len(v))]


def fl(w, notes=()):
    return dict(kind='curve', label='FUNCIONAMIENTO', sub='arriba, mejor', color=SALV, values=func(w), notes=list(notes))


def cinta(label, segs, sub='', color=AZUL, notes=()):
    return dict(kind='ribbon', label=label, sub=sub, color=color, segs=segs, notes=list(notes))


D = []


def carta(**k):
    k['title'] = k['nombre']
    k.setdefault('thr', ('dep',))
    D.append(k)


# 1 ------------------------------------------------------------------ veinte años: hospital y población
w = ep(5) + g(29) + ep(5) + g(39) + ep(6) + g(46) + ep(6) + g(34) + ep(7) + g(37) + ep(6) + g(20)
assert len(w) == 240, len(w)
carta(clave='recurrencia', pag=92, nombre='Veinte años de recurrencia: el hospital y la población',
      sub='En la atención especializada recurre el 85 % a los quince años; en la población general, el 42 % a los veinte. Es la misma '
          'enfermedad observada en dos muestras distintas.',
      ptitle='Veinte años, una barra por mes', weeks=w, ghost=[None] * 5 + g(235),
      ghost_lab='curso sin nuevos episodios: el 58 % en la población a 20 años',
      phases=[(0, 5, 'Primer episodio'), (5, 240, 'Curso recurrente, propio de la muestra hospitalaria')],
      ticks=('marks', 24, 'año %d'), paso=2, replab='Meses dibujados',
      lanes=[dict(kind='curve', label='RECURRENCIA', sub='hospital, acumulada', color=VINO,
                  values=[0.85 * q / 85 for q in cv([(0, 0), (60, 60), (120, 67), (180, 85)], 181)],
                  notes=[(60, '60 % a 5 años'), (120, '67 % a 10'), (180, '85 % a 15 años (U375)')]),
             dict(kind='curve', label='RECURRENCIA', sub='población, acumulada', color=AZUL,
                  values=[q / 100. for q in cv([(0, 0), (60, 13.2), (120, 23.2), (240, 42)], 240)],
                  notes=[(60, '13,2 % a 5 años'), (120, '23,2 % a 10'), (239, '42 % a 20 años (U376)')])],
      gnote='Los intervalos entre episodios son ilustrativos',
      left=('Cuánto recurre', [
          ('Atención especializada (U375, 2010)', 'la revisión sistemática reúne un 60 % de recurrencias a los cinco años, un 67 % a los diez y un 85 % a los quince.'),
          ('Población general (U376, 2013)', 'en 687 personas recuperadas, las cifras son del 13,2, el 23,2 y el 42 % a cinco, diez y veinte años.'),
          ('Tras cinco años de bienestar (U370, 1999)', 'el 58 % volvió a enfermar antes de los quince años, y ningún rasgo inicial distinguía ya a quienes recayeron.')]),
      right_tab=('Qué la anuncia', [
          ('Episodios previos (U051, 2000)', 'cada recurrencia se asocia a un 16 % más de riesgo de la siguiente en una cohorte hospitalaria de 318 pacientes.'),
          ('Predictores en la población (U376)', 'recayó a los diez años el 3,4 % de quienes no tenían ninguno de los cinco predictores y el 56,5 % de quienes reunían tres.'),
          ('La comunidad discrepa (U049, 2008)', 'en 92 primeros episodios seguidos hasta 23 años, el curso no se aceleró de un episodio a los siguientes, y la mitad no tuvo otro.')]),
      cards=('Las dos curvas de recurrencia acumulada reproducen los porcentajes publicados; entre un punto y otro se unen con rectas.',
             'El número de episodios, su duración y los intervalos libres de la secuencia dibujada.',
             'A más episodios, más riesgo de otro en las cohortes hospitalarias; en la comunitaria, el curso fue estable (U051, U049). El antecedente '
             'familiar de bipolaridad predijo el paso a bipolar en un registro (U145); una revisión no confirmó ningún predictor (U379; pp. 94 y 95).'),
      fuentes='U375 (revisión sistemática, 2010; E2), U376 (NEMESIS, 2013; E4), U370 (380 pacientes, 1999; E4), U051 (318 pacientes, 2000; E4), U049 (Baltimore, 2008; E4), U145 (registro danés, 2018; E4), U379 (31 estudios, 2017; E2).')

# 2 ------------------------------------------------------------------ doce años semana a semana (U047)
T = [('may', 18), ('men', 30), ('sub', 14), ('asx', 52), ('men', 20), ('asx', 38), ('sub', 16), ('may', 22), ('men', 26), ('sub', 18),
     ('asx', 60), ('may', 16), ('men', 34), ('asx', 42), ('sub', 22), ('men', 24), ('may', 20), ('sub', 20), ('asx', 64), ('men', 34),
     ('may', 18), ('sub', 16)]
w = [x for s, n in T for x in (g(n) if s == 'asx' else f('dep', s, n))]
assert len(w) == 624, len(w)
cn = {s: sum(1 for x in w if x[1] == (None if s == 'asx' else s)) for s in ('asx', 'sub', 'men', 'may')}
assert [round(cn[s] / 6.24) for s in ('asx', 'sub', 'men', 'may')] == [41, 17, 27, 15], cn
carta(clave='doce', pag=45, nombre='Doce años, semana a semana: el síntoma entre episodios',
      sub='De cada cien semanas de seguimiento, 41 transcurrieron sin síntomas y solo 15 con depresión mayor. El resto quedó por debajo de ese umbral.',
      ptitle='Doce años, una barra por semana', weeks=w,
      lanes=[dict(kind='marks', label='SIN SÍNTOMAS', sub='semanas libres', color=SAL2, flags=[x[1] is None for x in w]), fl(w)],
      gnote='Cambios de nivel por año en la carta: 1,8 (publicado: 1,8)',
      left=('Reparto del tiempo (U047, 1998)', [
          ('Muestra', 'se siguió semana a semana a 431 pacientes de cinco centros universitarios, 8,7 años de media.'),
          ('Semanas', 'el 41 % transcurrió sin síntomas, el 17 % con síntomas subumbrales, el 27 % con depresión menor o distimia y el 15 % con depresión mayor.'),
          ('Movilidad', 'el nivel de síntomas cambió 1,8 veces al año; el 22,6 % de los pacientes no tuvo ni una semana libre.')]),
      right_tab=('Según los antecedentes', [
          ('Semanas con síntomas (U047)', 'fueron el 46 % tras un primer episodio, el 65 % en la depresión recurrente y el 72 % en la doble.'),
          ('Residuo y recaída (U211, 1995)', 'recayeron 13 de 17 pacientes con síntomas residuales y 10 de 40 sin ellos.'),
          ('Incapacidad (U371, 2000)', 'aumenta con cada escalón de síntomas y desaparece cuando no queda ninguno.'),
          ('Tratamiento (U047)', 'solo en el 61 % de las semanas de depresión mayor se tomaba un antidepresivo.')]),
      cards=('La proporción de semanas en cada nivel y el número de cambios al año reproducen los publicados en 1998.',
             'El orden de los tramos, su duración y la curva de funcionamiento.',
             'CANMAT fija como meta la remisión y pide identificar y tratar los síntomas residuales, porque anuncian la recurrencia (U086). Los más persistentes son la dificultad para concentrarse, la falta de energía y las alteraciones del sueño (U210; p. 45).'),
      fuentes='U047 (431 pacientes, hasta 12 años, 1998; E4), U211 (60 remitidos, 1995; E4), U371 (371 pacientes, 2000; E4), U210 (267 pacientes, 2011; E4), U086 (CANMAT, 2024; E1).')

# 3 ------------------------------------------------------------------ residuo tras la mejoría
w = ep(24, d=0.08) + f('dep', 'sub', 33) + ep(22, d=0.08) + f('dep', 'sub', 30) + ep(24, a=0.06, d=0.06) + f('dep', 'sub', 40) + \
    ep(20, a=0.06, d=0.06) + f('dep', 'sub', 33)
w = w + f('dep', 'sub', 234 - len(w))
gh = [None] * 24 + g(184) + ep(26)
carta(clave='residuo', pag=93, nombre='Remisión con residuo o sin él',
      sub='La mediana hasta un nuevo episodio fue de 33 semanas en quienes conservaban síntomas y de 184 en quienes quedaron libres de ellos (U372).',
      ptitle='Cuatro años y medio, una barra por semana', weeks=w, ghost=gh, ghost_lab='recuperación completa: 184 semanas hasta el nuevo episodio',
      phases=[(0, 24, 'Episodio'), (24, 57, 'Residuo: 33 semanas'), (57, 79, 'Recaída'), (79, 234, 'Curso con síntomas residuales')],
      lanes=[fl(w)], gnote='La secuencia posterior a la primera recaída es ilustrativa',
      left=('El residuo como predictor', [
          ('Tiempo hasta recaer (U372, 1998)', 'entre 237 pacientes, la mediana fue de 184 semanas en los 155 asintomáticos y de 33 en los 82 con síntomas residuales.'),
          ('Peso relativo (U372)', 'quedar con síntomas predijo la recaída temprana (OR 3,65) mejor que haber pasado más de cuatro episodios (OR 1,64).'),
          ('Primer episodio (U048, 2000)', 'las 26 personas que conservaron síntomas, de un total de 96, tuvieron más recaídas y menos semanas libres durante doce años.')]),
      right_tab=('Cómo se reconoce', [
          ('Frecuencia (U211, 1995)', 'el 32 % de los pacientes en remisión conservaba ocho puntos o más en la escala de Hamilton.'),
          ('Síntomas más persistentes (U210, 2011)', 'son la dificultad para concentrarse, la falta de energía y las alteraciones del sueño.'),
          ('Embotamiento emocional (U459, 2017)', 'lo refirió el 46 % de 669 pacientes tratados; puede deberse al fármaco, a la enfermedad o a ambos.')]),
      cards=('Las dos medianas hasta el siguiente episodio, 33 y 184 semanas, que separan la carta de la línea discontinua.',
             'La intensidad del residuo, la duración de cada episodio y todo lo que sigue a la primera recaída.',
             'CANMAT aconseja mirar cada ítem de la escala y tratar lo que queda, como la anhedonia, el sueño o la cognición (U086). El embotamiento emocional puede deberse al fármaco, a la enfermedad o a ambos (U459; p. 93).'),
      fuentes='U372 (237 pacientes, 1998; E4), U048 (96 primeros episodios, 2000; E4), U211 (60 remitidos, 1995; E4), U210 (267 pacientes, 2011; E4), U459 (669 pacientes, 2017; E4), U086 (CANMAT, 2024; E1).')

# 4 ------------------------------------------------------------------ distimia y doble depresión
def ondas(n, s=3):
    out, k = [], 0
    while len(out) < n:
        L = 7 + (s * 5 + k * 11) % 13
        out += f('dep', 'men' if k % 2 else 'sub', L); k += 1
    return out[:n]


w = ondas(90) + f('dep', 'may', 20) + ondas(116, 5) + g(96) + ondas(60, 2) + f('dep', 'may', 24) + ondas(114, 4)
assert len(w) == 520, len(w)
carta(clave='distimia', pag=33, nombre='Diez años de distimia y doble depresión',
      sub='El 73,9 % se recupera, con una mediana de 52 meses, y el 71,4 % de los recuperados vuelve a una depresión crónica (U036).',
      ptitle='Diez años, una barra por semana', weeks=w,
      phases=[(0, 226, 'Distimia de inicio temprano: 52 meses hasta la recuperación'), (226, 322, 'Recuperación'), (322, 520, 'Nueva depresión crónica')],
      events=[(90, 'depresión doble'), (382, 'episodio mayor')], lanes=[fl(w)],
      gnote='La duración de la recuperación es ilustrativa',
      left=('Curso a diez años (U036, 2006)', [
          ('Recuperación', 'en 97 pacientes con distimia de inicio temprano fue del 73,9 %, con una mediana de 52 meses.'),
          ('Recaída', 'el 71,4 % de los recuperados volvió a una forma crónica, que no siempre fue de nuevo una distimia.'),
          ('Comparación', 'mejoraron más despacio y seguían más deprimidos a los diez años que quienes habían empezado con una depresión mayor no crónica.')]),
      right_tab=('Doble depresión y tratamiento', [
          ('Distimia previa (U161, 1983)', 'el 25 % de 316 pacientes con depresión mayor arrastraba antes una depresión menor crónica.'),
          ('Semanas con síntomas (U047, 1998)', 'fueron el 72 % en la depresión doble, la proporción más alta de la serie.'),
          ('Eficacia del antidepresivo (U168, 2011)', 'el riesgo relativo de respuesta frente a placebo fue de 1,75 en la distimia, donde se responde menos al placebo.'),
          ('Continuación (U178, 2019)', 'recayó el 13,9 % con antidepresivo y el 33,8 % con placebo, con una certeza limitada.')]),
      cards=('El momento de la recuperación y la vuelta a la cronicidad siguen las estimaciones de 2006; la carta representa a uno de los pacientes que recaen.',
             'Las oscilaciones entre semanas, el momento de los episodios mayores y la duración del periodo libre.',
             'Con episodios crónicos, maltrato infantil u otros factores de riesgo, CANMAT mantiene el antidepresivo dos años o más, y en la depresión persistente antepone la función a la remisión (U086). Los antidepresivos superan al placebo a corto plazo (U167), y el beneficio de mantenerlos es incierto (U178; pp. 32 a 35).'),
      fuentes='U036 (97 distimias y 45 depresiones no crónicas, 2006; E4), U161 (316 pacientes, 1983; E4), U047 (431 pacientes, 1998; E4), U168 (194 ensayos, 2011; E2), U178 (Cochrane, 2019; E2), U167 (45 ensayos, 2014; E2), U086 (CANMAT, 2024; E1).')

# 5 ------------------------------------------------------------------ melancolía
w = g(6) + f('dep', 'sub', 1) + f('dep', 'men', 2) + f('dep', 'may', 15) + f('dep', 'men', 3) + f('dep', 'sub', 3) + g(54) + \
    f('dep', 'sub', 1) + f('dep', 'men', 1) + f('dep', 'may', 9) + f('dep', 'men', 3) + f('dep', 'sub', 2) + g(4)
assert len(w) == 104, len(w)
core = cv([(0, .02), (7, .05), (10, .55), (17, .60), (22, .30), (28, .06), (33, .02), (83, .02), (87, .52), (92, .50), (97, .12), (103, .03)], 104)
carta(clave='melancolia', pag=21, nombre='Depresión melancólica: la forma que se repite',
      sub='De quienes seguían deprimidos a los dos años, el 70,6 % conservó el perfil melancólico, el 24,3 % pasó a uno moderado y el 5,1 % al atípico (U121).',
      ptitle='Dos años, una barra por semana', weeks=w,
      phases=[(6, 30, 'Primer episodio'), (30, 84, 'Remisión'), (84, 100, 'Recurrencia con la misma forma')],
      events=[(12, 'ISRS'), (18, 'tricíclico'), (87, 'tricíclico')],
      lanes=[dict(kind='curve', label='ESCALA CORE', sub='banda: menos de 8 puntos', color=VIOL, values=core, band=(0, 8 / 32., ''),
                  notes=[(11, 'inhibición visible')]),
             cinta('TRATAMIENTO', [(12, 18, 'ISRS', GRI), (18, 87, 'tricíclico, continuación'), (87, 104, 'tricíclico')])],
      ticks=('marks', 13, 'sem %d'), mult=True, gnote='Es una secuencia posible, no una pauta',
      left=('Forma y estabilidad', [
          ('Signos observables (U026, 1994)', 'la escala CORE puntúa la falta de interacción, la inhibición y la agitación, con un corte propuesto de 8 puntos.'),
          ('Estabilidad a dos años (U121, 2012)', 'se estudió a 488 personas que tenían depresión mayor en las dos visitas; quien remitió no está en el cálculo.'),
          ('En ambulatorios españoles (U138, 2012)', 'el 16,2 % era melancólico, con más episodios previos y más breves que el resto.')]),
      right_tab=('Respuesta al tratamiento', [
          ('Placebo (U128, 2020)', 'la melancolía respondió un 25 % menos al placebo, aunque los pacientes partían con más gravedad.'),
          ('Tricíclicos (U128 y U129)', 'superaron a los serotoninérgicos, y esa ventaja apareció también en la depresión no melancólica.'),
          ('Terapia electroconvulsiva (U135 y U136)', 'la puntuación CORE alta predijo la respuesta en adultos, pero no en los mayores.'),
          ('Guía CANMAT (U086, 2024)', 'no recomienda un antidepresivo distinto por el especificador melancólico.')]),
      cards=('La permanencia del perfil a los dos años y el corte de 8 puntos en la escala CORE.',
             'La secuencia de fármacos, la curva de la escala, la duración de los episodios y el intervalo entre ambos.',
             'CANMAT sitúa la terapia electroconvulsiva como primera opción si hay riesgo suicida grave o deterioro físico, y prefiere un ISRS al tricíclico si hay peligro de sobredosis (U086; p. 23). A los dos años, el 24,3 % de los melancólicos había pasado al perfil moderado (U121; p. 21).'),
      fuentes='U026 (413 pacientes, 1994; E4), U121 (NESDA, 2012; E4), U138 (1.455 pacientes, 2012; E4), U128 (25 ensayos, 2020; E2), U129 (2018; E2), U135 y U136 (E2 y E4), U086 (CANMAT, 2024; E1).')

# 6 ------------------------------------------------------------------ psicótica
w = f('dep', 'may', 10) + f('dep', 'men', 3) + f('dep', 'sub', 3) + g(44)
gh = [None] * 24 + g(14) + f('dep', 'sub', 2) + f('dep', 'men', 2) + f('dep', 'may', 12) + f('dep', 'men', 6)
assert len(w) == len(gh) == 60
carta(clave='psicotica', pag=29, nombre='Depresión psicótica: retirar o mantener el antipsicótico',
      sub='Tras ocho semanas de remisión, en las 36 siguientes recayó el 20,3 % de quienes siguieron con olanzapina y sertralina y el 54,8 % de quienes pasaron a placebo y sertralina (U033).',
      ptitle='Sesenta semanas, una barra por semana', weeks=w, ghost=gh, ghost_lab='retirada de la olanzapina: recaída posible',
      phases=[(0, 4, 'Previo'), (4, 16, 'Fase aguda · 12 sem'), (16, 24, 'Remisión · 8 sem'), (24, 60, 'Ensayo de retirada · 36 semanas')],
      events=[(4, 'inicio'), (24, 'asignación al azar')],
      lanes=[dict(kind='marks', label='DELIRIO', sub='', color=VIOL, flags=[i < 9 for i in range(60)], notes=[(12, 'la ventaja de la combinación aparece desde la 8.ª semana de tratamiento (U148)')]),
             cinta('OLANZAPINA', [(4, 60, 'olanzapina, 15 mg de mediana al empezar la retirada')], color=OCRE),
             cinta('SERTRALINA', [(4, 60, 'sertralina, 150 mg de mediana al empezar la retirada')])],
      ticks=('marks', 4, 'sem %d'), mult=True, gnote='El momento de la recaída es ilustrativo',
      left=('Fase aguda', [
          ('STOP-PD (U148, 2009)', 'a las doce semanas remitió el 41,9 % con olanzapina y sertralina y el 23,9 % con olanzapina y placebo.'),
          ('Cochrane (U032, 2021)', 'la combinación superó al antidepresivo solo (RR 1,42) y al antipsicótico solo (RR 1,83), con certeza baja o muy baja.'),
          ('Terapia electroconvulsiva (U146, 2001)', 'entre quienes completaron el curso remitió el 95 % de los pacientes psicóticos y el 83 % de los demás.')]),
      right_tab=('Mantenimiento', [
          ('STOP-PD II (U033, 2019)', 'con olanzapina recayeron 13 de 64 pacientes y con placebo, 34 de 62 (HR 0,25; IC 95 %: 0,13 a 0,48).'),
          ('Coste metabólico (U033)', 'el peso aumentó con olanzapina unos 60 gramos más al día que con placebo.'),
          ('Conjunto de ensayos (U151, 2022)', 'al reunir los tres disponibles, con 195 pacientes, la ventaja dejó de ser significativa.'),
          ('Señales de riesgo (U153)', 'anuncian la recaída los episodios previos, el residuo y la alteración psicomotora.')]),
      cards=('La duración de las fases, las tasas de recaída y las dosis medianas proceden de los dos ensayos STOP-PD.',
             'La forma del episodio, la semana de la recaída y la desaparición del delirio.',
             'Los episodios previos, los síntomas residuales y la alteración psicomotora anunciaron la recaída (U153). Con fármacos que aumentan el peso se vigilan peso, glucosa y lípidos (U086; p. 29). La depresión psicótica también aumenta la probabilidad de un diagnóstico bipolar posterior (HR 1,73; U145; p. 95).'),
      fuentes='U033 (STOP-PD II, 126 pacientes, 2019; E3), U148 (STOP-PD, 2009; E3), U032 (Cochrane, 2021; E2), U146 (2001; E5), U151 (2022; E2), U153 (2023; E4), U145 (registro danés, 2018; E4), U086 (CANMAT, 2024; E1).')

# 7 ------------------------------------------------------------------ atípica
w = f('dep', 'may', 8) + f('dep', 'men', 3) + f('dep', 'sub', 3) + g(44)
gh = [None] * 32 + g(5) + f('dep', 'sub', 2) + f('dep', 'men', 3) + f('dep', 'may', 16)
assert len(w) == len(gh) == 58
carta(clave='atipica', pag=39, nombre='Depresión atípica: respuesta a la fenelzina y retirada',
      sub='A las seis semanas respondió el 71 % con fenelzina, el 50 % con imipramina y el 28 % con placebo. Al retirarla a los seis meses recurrió el 87 %.',
      ptitle='Cincuenta y ocho semanas, una barra por semana', weeks=w, ghost=gh, ghost_lab='paso a placebo: recurrencia del 87 % en seis meses',
      phases=[(0, 4, 'Previo'), (4, 10, 'Aguda · 6 sem'), (10, 32, 'Continuación'), (32, 58, 'Seis meses: seguir o pasar a placebo')],
      events=[(4, 'fenelzina'), (32, 'asignación')],
      lanes=[cinta('TRATAMIENTO', [(4, 58, 'fenelzina, con dieta y vigilancia de interacciones')]),
             dict(kind='marks', label='REACTIVIDAD', sub='del ánimo', color=OCR2, flags=[i < 14 for i in range(58)], notes=[(15, 'el ánimo mejora ante lo agradable durante el episodio')])],
      ticks=('marks', 4, 'sem %d'), mult=True, gnote='La semana de la recurrencia es ilustrativa',
      left=('Fase aguda', [
          ('Ensayo de 1988 (U186)', 'en 119 pacientes, la fenelzina superó a la imipramina, y ambas al placebo; una segunda muestra repitió el resultado (U187).'),
          ('Psicoterapia (U189, 1999)', 'a las diez semanas respondió el 58 % con terapia cognitiva y el 58 % con fenelzina, frente al 28 % con placebo.'),
          ('Serotoninérgicos (U190 y U191)', 'la fluoxetina igualó a la imipramina, y el metaanálisis no encontró ventaja de los IMAO sobre los ISRS, con pocos datos.')]),
      right_tab=('Retirada a los seis meses (U188, 1997)', [
          ('Con fenelzina', 'recurrió el 23 % de quienes continuaron y el 87 % de quienes pasaron a placebo.'),
          ('Con imipramina', 'recurrió el 41 % de quienes continuaron y el 47 % de quienes pasaron a placebo.'),
          ('Muestra', 'fueron 60 pacientes con depresión crónica, procedentes en su mayoría de un mismo grupo investigador.'),
          ('Estabilidad del perfil (U121, 2012)', 'lo conservó a los dos años el 79,4 % de quienes seguían deprimidos.')]),
      cards=('Las tasas de respuesta a las seis semanas y las de recurrencia durante los seis meses posteriores a la asignación.',
             'La duración del episodio, la reactividad del ánimo y la fecha de la recurrencia en la línea discontinua.',
             'CANMAT no asigna un fármaco propio a la forma atípica y deja los IMAO en tercera línea (U086). La terapia cognitiva igualó a la fenelzina en el ensayo de 1999 (U189; p. 39).'),
      fuentes='U186 (1988; E3), U187 (1990; E3), U188 (60 pacientes, 1997; E3), U189 (108, 1999; E3), U190 (154, 2000; E3), U191 (metaanálisis, 2006; E2), U121 (2012; E4), U086 (CANMAT, 2024; E1).')

# 8 ------------------------------------------------------------------ mixta
w = f('dep', 'men', 3) + f('dep', 'may', 5) + f('depx', 'may', 11) + f('depx', 'men', 3) + f('dep', 'men', 2) + f('dep', 'sub', 3) + g(13)
gh = [None] * 16 + f('dep', 'may', 4) + f('dep', 'men', 6) + [None] * 14
assert len(w) == len(gh) == 40
carta(clave='mixta', pag=41, nombre='Depresión mixta en la unipolar: activación dentro del episodio',
      sub='En los mismos 300 pacientes, los criterios de Koukopoulos encontraron depresión mixta en el 55 % y los rasgos mixtos del DSM-5 en el 15 % (U198).',
      ptitle='Cuarenta semanas, una barra por semana (abajo, depresión; en malva, activación simultánea)', weeks=w, ghost=gh, ghost_lab='placebo durante el ensayo (ilustrativo)',
      phases=[(0, 8, 'Depresión'), (8, 22, 'Depresión con activación'), (22, 40, 'Remisión')], events=[(4, 'antidepresivo'), (13, 'retirada'), (16, 'lurasidona')],
      up=(('sub', 'activación subumbral'),), thr=('dep',),
      lanes=[dict(kind='curve', label='TENSIÓN INTERIOR', sub='relativa', color=VIOL, values=cv([(0, .12), (5, .18), (9, .8), (14, .88), (20, .45), (26, .12), (39, .06)], 40), notes=[(9, 'agitación, ira, pensamientos agolpados')]),
             cinta('TRATAMIENTO', [(4, 13, 'antidepresivo', GRI), (16, 40, 'lurasidona, 20 a 60 mg/día')])],
      ticks=('marks', 4, 'sem %d'), mult=True, gnote='La continuación tras la sexta semana no está calibrada',
      left=('Qué se considera mixto', [
          ('Koukopoulos (U043 y U195)', 'exige una depresión mayor con dos de tres rasgos: agitación motora, tensión interior intensa y pensamiento acelerado o agolpado.'),
          ('DSM-5', 'pide tres síntomas maníacos no solapados, y no cuenta la irritabilidad, la distraibilidad ni la agitación.'),
          ('Frecuencia en la unipolar (U195, 2007)', 'fue del 30 % entre 355 pacientes del centro de Roma, y del 11,6 % de los episodios con criterios DSM-5 (U199).')]),
      right_tab=('Tratamiento a seis semanas', [
          ('Lurasidona (U045, 2016)', 'en 209 pacientes la MADRS bajó 20,5 puntos, frente a 13,0 con placebo (d 0,80).'),
          ('Lumateperona (U202, 2025)', 'entre 185 pacientes unipolares respondió el 63 % y remitió el 40,2 %, frente al 39,1 y el 20,7 % con placebo.'),
          ('Antidepresivo (U197, 2014)', 'el 51 % de 219 depresiones mixtas se asoció a un antidepresivo; más de la mitad eran bipolares y la causalidad no está demostrada.')]),
      cards=('Las definiciones, las frecuencias y el descenso de la MADRS a las seis semanas con cada tratamiento.',
             'El inicio de la activación tras el antidepresivo, la curva de tensión y la evolución posterior a la sexta semana.',
             'Al empezar un antidepresivo en la depresión mixta, CANMAT pide vigilar la agitación, las ideas suicidas y el paso a la manía, y contar con un psiquiatra (U086; p. 42). Dos síntomas maníacos en el paciente agitado se asociaron a más ideas de suicidio (U201; p. 41).'),
      fuentes='U198 (300 pacientes, 2022; E4), U195 (1.026 depresiones, 2007; E4), U043 (1999; E6), U199 (metaanálisis, 2021; E2), U045 (2016; E3), U202 (2025; E3), U197 (219 pacientes, 2014; E4), U201 (2006; E4), U086 (CANMAT, 2024; E1).')

# 9 ------------------------------------------------------------------ estacional
inv = f('dep', 'sub', 2) + f('dep', 'men', 3) + f('dep', 'may', 10) + f('dep', 'men', 3) + f('dep', 'sub', 2)
w = g(12) + inv + g(32) + inv + g(72)
gh = [None] * 104 + g(12) + inv + g(20)
assert len(w) == len(gh) == 156, len(w)
carta(clave='estacional', pag=78, nombre='Depresión estacional: dos inviernos y prevención en el tercero',
      sub='El bupropión iniciado en otoño redujo la recurrencia invernal en tres ensayos: 19, 13 y 16 % frente al 30, 21 y 31 % con placebo (U424).',
      ptitle='Tres años desde septiembre, una barra por semana', weeks=w, ghost=gh, ghost_lab='tercer invierno con placebo: recurrencia del 21 al 31 %',
      phases=[(12, 32, 'Primer invierno'), (64, 84, 'Segundo invierno'), (104, 134, 'Prevención desde el otoño')],
      events=[(70, 'luz intensa'), (106, 'bupropión')],
      lanes=[cinta('ESTACIÓN', [(k * 52 + a, k * 52 + b, s, cc) for k in range(3) for a, b, s, cc in ((0, 13, 'otoño', OCR2), (13, 26, 'invierno', AZUL), (26, 39, 'primavera', SAL2), (39, 52, 'verano', (0.93, 0.82, 0.52)))]),
             cinta('TRATAMIENTO', [(70, 82, 'luz', OCR2), (106, 134, 'bupropión LP, hasta la primavera')])],
      gnote='El calendario corresponde al hemisferio norte',
      left=('El patrón', [
          ('Criterio', 'se piden dos inviernos consecutivos con episodio y con remisión completa en primavera.'),
          ('Primera descripción (U046, 1984)', 'eran 29 pacientes con sueño, hambre y deseo de dulces, y la mayoría tenía un trastorno bipolar.'),
          ('Frecuencia (U348, 2026)', 'en Islandia puntuó alto en el cuestionario el 17,9 %, y la entrevista confirmó el trastorno en el 2,2 %.')]),
      right_tab=('Prevención y tratamiento', [
          ('Bupropión preventivo (U347, 2019)', 'el riesgo relativo fue de 0,56; si recae el 30 % cada año, se trata a ocho personas para evitar un episodio.'),
          ('Luz intensa (U345, 2020)', 'aumentó la respuesta frente a la luz tenue (RR 1,42), en ensayos pequeños y con sesgo moderado o alto.'),
          ('Fluoxetina o luz (U346, 2021)', 'no se encontraron diferencias de respuesta entre ambas (RR 0,98).')]),
      cards=('La exigencia de dos inviernos, las tasas de recurrencia de los tres ensayos y los efectos de la luz.',
             'La fecha de comienzo y la duración de los episodios, y la semana en que se introduce cada tratamiento.',
             'El DSM-5-TR exige dos años seguidos con ese patrón y remisión en la misma época (N01). La mayoría de los 29 primeros pacientes descritos tenía un trastorno bipolar (U046; p. 78). Los ensayos con bupropión empezaron el tratamiento antes de los síntomas (U424).'),
      fuentes='U424 (tres ensayos, 1.042 personas, 2005; E3), U347 (Cochrane, 2019; E2), U345 (19 ensayos, 2020; E2), U346 (Cochrane, 2021; E2), U046 (29 pacientes, 1984; E5), U348 (Islandia, 2026; E4), N01 (DSM-5-TR).')

# 10 ----------------------------------------------------------------- embarazo
w = g(26) + g(6) + f('dep', 'sub', 3) + f('dep', 'men', 4) + f('dep', 'may', 12) + f('dep', 'men', 5) + f('dep', 'sub', 5) + g(43)
gh = [None] * 26 + g(78)
assert len(w) == len(gh) == 104, len(w)
carta(clave='embarazo', pag=53, nombre='Depresión recurrente y embarazo: retirar el antidepresivo',
      sub='En centros especializados recayó el 68 % de las mujeres que lo dejaron y el 26 % de las que siguieron (U243). En consultas de obstetricia no hubo diferencia (U244).',
      ptitle='Dos años, una barra por semana', weeks=w, ghost=gh, ghost_lab='continuación del antidepresivo: el 74 % no recae',
      phases=[(0, 26, 'Remisión previa'), (26, 66, 'Embarazo · 40 semanas'), (66, 104, 'Posparto')], events=[(26, 'retirada'), (41, 'se reanuda'), (66, 'parto')],
      lanes=[cinta('ANTIDEPRESIVO', [(0, 26, 'mantenimiento'), (41, 104, 'reanudado; sertralina o citalopram entre las primeras opciones')]),
             dict(kind='curve', label='PRIMER INGRESO', sub='riesgo relativo', color=VINO, values=cv([(0, .06), (65, .06), (67, .85), (69, .95), (74, .45), (84, .18), (103, .10)], 104), notes=[(69, 'pico entre los días 10 y 19 del posparto (U240)')])],
      ticks=('marks', 13, 'sem %d'), mult=True, gnote='La semana de la recaída es ilustrativa',
      left=('Retirada durante el embarazo', [
          ('Muestra especializada (U243, 2006)', 'en 201 mujeres, dejar el fármaco multiplicó por cinco el riesgo (HR 5,00; IC 95 %: 2,80 a 9,10).'),
          ('Muestra de obstetricia (U244, 2011)', 'en 778 mujeres la recaída dependió de la historia, con una HR de 1,97 a partir de cuatro episodios.'),
          ('Metaanálisis (U245, 2020)', 'el riesgo relativo fue de 2,30 en la depresión grave o recurrente y de 1,59, no significativo, en la leve o moderada.')]),
      right_tab=('Cuándo empieza y qué es', [
          ('Inicio del episodio (U239, 2013)', 'entre 826 mujeres detectadas en el posparto, el 26,5 % enfermó antes del embarazo, el 33,4 % durante él y el 40,1 % después del parto.'),
          ('Diagnóstico (U239)', 'el 22,6 % tenía un trastorno bipolar.'),
          ('Neurodesarrollo del hijo (U246, 2022)', 'la comparación con hermanos no expuestos no mostró aumento de riesgo (HR 0,97; IC 95 %: 0,88 a 1,06).')]),
      cards=('Las tasas de recaída, el momento de comienzo de los episodios perinatales y el pico de primeros ingresos.',
             'La semana de la recaída y de la reanudación, la duración del episodio y la forma de la curva de riesgo.',
             'CANMAT aconseja estabilizar el ánimo antes de la concepción, explicar el riesgo de recaída a quien piense dejar el antidepresivo y no bajarlo cerca del parto (U059; p. 53). Con un cribado positivo tras el parto, el 22,6 % tenía un trastorno bipolar y el 19,3 %, ideas de hacerse daño (U239; p. 52).'),
      fuentes='U243 (201 mujeres, 2006; E4), U244 (778, 2011; E4), U245 (metaanálisis, 2020; E2), U239 (826, 2013; E4), U240 (registro danés; E4), U246 (3.178.447 embarazos, 2022; E4), U059 (CANMAT perinatal; E1).')

# 11 ----------------------------------------------------------------- posparto y zuranolona, por días
w = f('dep', 'may', 17) + f('dep', 'men', 6) + f('dep', 'sub', 5) + g(42)
gh = [None] * 14 + f('dep', 'may', 14) + f('dep', 'men', 32) + [None] * 10
assert len(w) == len(gh) == 70
carta(clave='posparto', pag=54, nombre='Depresión posparto: respuesta a la zuranolona en días',
      sub='Con 30 mg diarios durante 14 días, remitió el 45 % el día 15 y el 53 % el día 45; con placebo, el 23 y el 30 % (U250).',
      ptitle='Setenta días, una barra por día', weeks=w, ghost=gh, ghost_lab='placebo: evolución más frecuente (ilustrativa)',
      phases=[(0, 14, 'Episodio posparto'), (14, 28, 'Tratamiento · 14 días'), (28, 59, 'Seguimiento hasta el día 45')], events=[(14, 'día 1'), (59, 'fin del ensayo')],
      lanes=[dict(kind='curve', label='REMISIÓN', sub='zuranolona 30 mg', color=AZUL, values=[0.0] * 14 + [q / 60. for q in cv([(0, 0), (3, 19), (15, 45), (45, 53)], 46)],
                  notes=[(16, '19 % el día 3'), (28, '45 % el día 15'), (59, '53 % el día 45')]),
             dict(kind='curve', label='REMISIÓN', sub='placebo', color=GRI, values=[0.0] * 14 + [q / 60. for q in cv([(0, 0), (3, 5), (15, 23), (45, 30)], 46)],
                  notes=[(16, '5 %'), (28, '23 %'), (59, '30 %')])],
      ticks=('marks', 7, 'día %d'), mult=True, gnote='A partir del día 45 no hay datos', replab='Días dibujados',
      left=('Ensayos con neuroesteroides', [
          ('Zuranolona, 30 mg (U250, 2021)', 'en 153 mujeres la escala de Hamilton bajó 4,2 puntos más que con placebo el día 15.'),
          ('Zuranolona, 50 mg (U061, 2023)', 'en 196 mujeres la diferencia fue de 4,0 puntos el día 15.'),
          ('Situación legal (N03 y N04)', 'la Unión Europea autorizó la zuranolona el 17 de septiembre de 2025, en dosis de 50 mg durante 14 días. La autorización estadounidense de la brexanolona se retiró el 14 de abril de 2025, a petición de su titular.')]),
      right_tab=('Frente al tratamiento habitual', [
          ('ISRS (U248, 2021)', 'respondió el 55 % frente al 43 % con placebo, y remitió el 42 frente al 27 %, con certeza baja o muy baja.'),
          ('Lo que falta', 'ningún ensayo de los citados compara un neuroesteroide con un ISRS ni sigue a las mujeres más allá del día 45.'),
          ('Efectos adversos (U061)', 'los más frecuentes fueron la somnolencia, el mareo y la sedación.'),
          ('Lactancia (U059)', 'los datos son insuficientes según la guía CANMAT.')]),
      cards=('Las curvas de remisión unen los tres puntos publicados, en los días 3, 15 y 45.',
             'La forma diaria del episodio con cada tratamiento y lo que ocurre después del día 45.',
             'CANMAT deja en primera línea del posparto la sertralina, el citalopram y el escitalopram, y admite los neuroesteroides fuera de la lactancia mientras falten datos sobre ella (U059; p. 54).'),
      fuentes='U250 (153 mujeres, 2021; E3), U061 (196 mujeres, 2023; E3), U248 (Cochrane, 2021; E2), U059 (CANMAT perinatal; E1), N03 (EMA), N04 (FDA).')

# 12 ----------------------------------------------------------------- perimenopausia
w = g(30) + ep(20) + g(56) + f('dep', 'sub', 7) + g(12) + ep(24) + g(18) + f('dep', 'sub', 5) + g(88)
assert len(w) == 260, len(w)
carta(clave='perimenopausia', pag=55, nombre='Perimenopausia: una recurrencia en la transición',
      sub='La perimenopausia aumenta un 40 % la probabilidad de depresión (OR 1,40; U251). La mayoría de las mujeres con un episodio mayor en esa etapa ya había tenido otro.',
      ptitle='Cinco años, una barra por semana', weeks=w,
      phases=[(0, 78, 'Premenopausia'), (78, 208, 'Transición'), (208, 260, 'Posmenopausia')], events=[(131, 'antidepresivo'), (143, 'estradiol')],
      lanes=[dict(kind='curve', label='ESTRADIOL', sub='variabilidad, esquema', color=OCRE,
                  values=[0.55 + 0.10 * __import__('math').sin(i * 1.45) if i < 78 else max(0.06, 0.5 - 0.0018 * (i - 78) + 0.34 * __import__('math').sin(i * 0.62) * (1 - abs(i - 143) / 90.)) if i < 208 else 0.10 for i in range(260)]),
             cinta('SOFOCOS', [(104, 226, 'sofocos e insomnio')], color=VINO),
             cinta('TRATAMIENTO', [(131, 183, 'antidepresivo'), (183, 260, 'mantenimiento', SAL2)])],
      gnote='La edad y la duración de la transición varían mucho',
      left=('Riesgo en la transición', [
          ('Metaanálisis (U251, 2024)', 'en 17 cohortes la OR fue de 1,40 (IC 95 %: 1,21 a 1,61) frente a la premenopausia.'),
          ('Depresión mayor en SWAN (U252)', 'la OR fue de 1,98 en la perimenopausia y de 3,86 en la posmenopausia, con intervalos muy anchos.'),
          ('Sin depresión previa (U253)', 'el riesgo de un primer trastorno depresivo aumentó 2,5 veces, asociado a la variabilidad del estradiol.'),
          ('Antecedente (U252)', 'haber tenido una depresión multiplicó el riesgo por 2,8.')]),
      right_tab=('El estradiol', [
          ('Primeros ensayos (U254 y U255)', 'mejoró el 80 % frente al 22 % en 34 mujeres, y remitió el 68 frente al 20 % en 50 mujeres.'),
          ('Conjunto actual (U257, 2026)', 'doce ensayos dan un efecto pequeño, con una DME de −0,23 y certeza limitada.'),
          ('Prevención (U256, 2018)', 'durante doce meses aparecieron síntomas en el 17,3 % con estradiol y progesterona y en el 32,3 % con placebo.')]),
      cards=('Las razones de posibilidades de cada etapa y los resultados de los ensayos con estradiol.',
             'La curva hormonal, el momento de la recurrencia y la duración de cada etapa.',
             'El panel de 2018 deja en primera línea los antidepresivos y la psicoterapia. El estradiol, sin autorización para la depresión, ayuda sobre todo a quien tiene además sofocos (U258; p. 55).'),
      fuentes='U251 (17 cohortes, 2024; E2), U252 (SWAN, 221 mujeres; E4), U253 (cohorte, 8 años; E4), U254 (2000; E3), U255 (2001; E3), U256 (172 mujeres, 2018; E3), U257 (12 ensayos, 2026; E2), U258 (consenso, 2018; E1).')

# 13 ----------------------------------------------------------------- mayor de 60
w = f('dep', 'sub', 4) + f('dep', 'men', 6) + f('dep', 'may', 24) + f('dep', 'men', 5) + f('dep', 'sub', 5) + g(112)
gh = [None] * 64 + g(28) + ep(22) + g(42)
assert len(w) == len(gh) == 156, len(w)
carta(clave='mayor', pag=62, nombre='Primera depresión después de los 60: potenciar, mantener y explorar',
      sub='Tras dos fracasos, añadir aripiprazol dio un 28,9 % de remisiones (U091). Durante dos años de mantenimiento recurrió algo más de un tercio con paroxetina y seis de cada diez con placebo (U285).',
      ptitle='Tres años, una barra por semana', weeks=w, ghost=gh, ghost_lab='mantenimiento con placebo: recurrencia del 58 al 68 % en dos años',
      phases=[(0, 34, 'Dos ensayos sin remisión'), (34, 64, 'Potenciación'), (64, 156, 'Mantenimiento')],
      events=[(34, 'aripiprazol'), (52, 'exploración cognitiva'), (104, 'nueva exploración')],
      lanes=[dict(kind='curve', label='FUNCIÓN EJECUTIVA', sub='relativa', color=VIOL, values=cv([(0, .6), (20, .38), (44, .5), (60, .6), (155, .56)], 156), notes=[(60, 'si no se recupera con el ánimo, se amplía el estudio')]),
             cinta('TRATAMIENTO', [(8, 21, 'ISRS', GRI), (21, 156, 'segundo antidepresivo, mantenido')]),
             cinta('POTENCIACIÓN', [(34, 78, 'aripiprazol en dosis bajas')], color=OCRE)],
      ticks=('marks', 13, 'sem %d'), mult=True, gnote='El tiempo con aripiprazol es ilustrativo',
      left=('Cuando fallan dos fármacos', [
          ('OPTIMUM, primer paso (U091, 2023)', 'remitió el 28,9 % al añadir aripiprazol, el 28,2 % al añadir bupropión y el 19,3 % al cambiar a bupropión.'),
          ('Caídas (U091)', 'fueron más frecuentes al añadir bupropión: 0,55 por paciente, frente a 0,33 con aripiprazol.'),
          ('OPTIMUM, segundo paso', 'remitió el 18,9 % al añadir litio y el 21,5 % al cambiar a nortriptilina.')]),
      right_tab=('Mantenimiento y diagnóstico', [
          ('Desde los 70 años (U285, 2006)', 'con placebo, el riesgo de recurrencia fue 2,4 veces mayor que con paroxetina; el número necesario a tratar fue de 4.'),
          ('Inicio tardío (U274, 2008)', 'las lesiones de la sustancia blanca son más frecuentes que en el inicio temprano (OR mayor de 4).'),
          ('Demencia (U279, 2017)', 'los síntomas depresivos de quienes la desarrollaron se separaron de los demás once años antes.'),
          ('ISRS (U287, 2011)', 'se asociaron a más caídas (HR 1,66) y a más hiponatremia (HR 1,52).')]),
      cards=('Las tasas de remisión de cada paso, la recurrencia a dos años con placebo y las asociaciones con el inicio tardío.',
             'La duración de los ensayos previos, la curva cognitiva y el momento de la recurrencia.',
             'Ante un inicio tardío, CANMAT admite la neuroimagen para descartar una lesión, y la aconseja si hay un deterioro cognitivo nuevo o persistente. También propone considerar los electrolitos desde los 60 años, por la hiponatremia, y relaciona los ISRS con caídas y fracturas (U086; pp. 60 a 62).'),
      fuentes='U091 (OPTIMUM, 742 pacientes, 2023; E3), U285 (116 pacientes, 2006; E3), U274 (30 estudios, 2008; E2), U279 (Whitehall II, 2017; E4), U287 (60.746 pacientes, 2011; E4), U086 (CANMAT, 2024; E1).')

# 14 ----------------------------------------------------------------- alcohol, por días
w = f('dep', 'may', 24) + f('dep', 'men', 8) + f('dep', 'sub', 8) + g(86)
gh = [None] * 28 + f('dep', 'may', 98)
assert len(w) == len(gh) == 126, len(w)
carta(clave='alcohol', pag=68, nombre='Alcohol y depresión: cuatro semanas para distinguir',
      sub='Con 20 puntos o más en la escala de Hamilton ingresó el 42 % de los varones con dependencia del alcohol; a las cuatro semanas quedaba el 6 % (U317).',
      ptitle='Dieciocho semanas, una barra por día', weeks=w, ghost=gh, ghost_lab='depresión que persiste: se trata como independiente',
      phases=[(0, 14, 'Consumo'), (14, 42, 'Abstinencia: 4 semanas'), (42, 126, 'Depresión inducida ya resuelta, o depresión independiente en tratamiento')],
      events=[(14, 'ingreso'), (42, 'reevaluación')],
      lanes=[dict(kind='curve', label='HAMILTON ≥ 20', sub='% de ingresados', color=VINO, values=[.84] * 14 + [q / 50. for q in cv([(0, 42), (7, 33), (14, 12), (28, 6)], 29)], notes=[(3, '42 %'), (24, 'mayor caída en la 2.ª semana'), (62, '6 % a las cuatro semanas')]),
             cinta('SI PERSISTE', [(42, 126, 'sertralina con naltrexona y psicoterapia semanal')])],
      ticks=('marks', 14, 'día %d'), mult=True, gnote='Con otras sustancias los plazos cambian', replab='Días dibujados',
      left=('Inducida o independiente', [
          ('Evolución sin consumo (U317, 1988)', 'se estudió a 191 varones ingresados sin otro trastorno previo; los valores intermedios de la curva son esquemáticos.'),
          ('CIE-11 (N02)', 'descarta la forma inducida si el ánimo se alteró antes del consumo, si hubo episodios sin él o si persiste un tiempo considerable, por ejemplo un mes.'),
          ('Proporciones (U299, 1997)', 'a lo largo de la vida, el 26,4 % de 2.945 personas con dependencia del alcohol tuvo una depresión inducida y el 15,2 % una independiente.')]),
      right_tab=('Tratar las dos', [
          ('Sertralina y naltrexona (U316, 2010)', 'mantuvo la abstinencia el 53,7 %, frente al 21,3 al 27,5 % con cada fármaco solo o con placebo.'),
          ('Días hasta recaer (U316)', 'la mediana fue de 98 con la combinación y de 23 a 29 en los otros grupos.'),
          ('Antidepresivo solo (U314, 2018)', 'el riesgo relativo de respuesta fue de 1,40 y perdió la significación sin los ensayos de mayor sesgo.'),
          ('Metanfetamina (U304, 2005)', 'la fase aguda de abstinencia duró de 7 a 10 días y la subaguda, dos semanas más.')]),
      cards=('El porcentaje inicial y el de la cuarta semana, el mayor descenso en la segunda y los resultados del ensayo de 14 semanas.',
             'Los valores diarios intermedios y la trayectoria individual.',
             'La CIE-11 toma como referencia un mes sin consumo, según la sustancia (N02). CANMAT cuenta el alcohol entre los factores de riesgo suicida modificables, y mantiene la indicación del antidepresivo aunque haya comorbilidad (U086; pp. 68 y 69).'),
      fuentes='U317 (191 pacientes, 1988; E4), U299 (2.945 personas, 1997; E4), U316 (170 pacientes, 2010; E3), U314 (Cochrane, 2018; E2), U304 (2005; E4), N02 (CIE-11), U086 (CANMAT, 2024; E1).')

# 15 ----------------------------------------------------------------- resistencia por pasos
w = f('dep', 'may', 22) + f('dep', 'men', 6) + f('dep', 'may', 4) + f('dep', 'men', 6) + f('dep', 'sub', 6) + g(34)
assert len(w) == 78, len(w)
carta(clave='resistencia', pag=105, nombre='Resistencia al tratamiento: lo que rinde cada paso',
      sub='Según el reanálisis de STAR*D, remitió el 25,5 % en el primer paso, el 21,3 % en el segundo, el 13,2 % en el tercero y el 10,4 % en el cuarto (U085).',
      ptitle='Año y medio, una barra por semana', weeks=w,
      phases=[(0, 12, 'Primer antidepresivo'), (12, 24, 'Segundo'), (24, 44, 'Tercer paso: potenciación'), (44, 78, 'Remisión y continuación')],
      events=[(12, 'cambio'), (24, 'revisión del diagnóstico')],
      lanes=[dict(kind='marks', label='REMISIÓN', sub='por paso (U085)', color=GRI, flags=[0] * 78, notes=[(0, '25,5 % en el 1.er paso'), (12, '21,3 % en el 2.º'), (24, '13,2 % en el 3.º'), (44, '10,4 % en el 4.º · acumulada, 35 %')]),
             cinta('ANTIDEPRESIVO', [(0, 12, 'ISRS', GRI), (12, 78, 'segundo antidepresivo, en dosis eficaz')]),
             cinta('POTENCIACIÓN', [(24, 78, 'aripiprazol o brexpiprazol')], color=OCRE)],
      ticks=('marks', 6, 'sem %d'), mult=True, gnote='El paciente dibujado remite en el tercer paso',
      left=('STAR*D (4.041 pacientes)', [
          ('Informe original (U084, 2006)', 'comunicó remisiones del 36,8, 30,6, 13,7 y 13,0 % en los cuatro pasos y una acumulada del 67 %.'),
          ('Reanálisis (U085, 2023)', 'con la escala y los criterios del protocolo, la acumulada fue del 35,0 %.'),
          ('Coincidencia', 'las dos lecturas muestran que la probabilidad de remitir cae a partir del tercer paso.'),
          ('Recaída (U084)', 'fue más frecuente cuantos más pasos hicieron falta.')]),
      right_tab=('Qué añadir', [
          ('Cambiar o añadir (U086, 2024)', 'la guía CANMAT concluye que cambiar no supera a continuar y que añadir supera a cambiar.'),
          ('Primera línea de la guía', 'incluye aripiprazol, de 2 a 10 mg, y brexpiprazol, de 0,5 a 2 mg.'),
          ('Metaanálisis en red (U404, 2015)', 'frente a añadir placebo, la OR de respuesta fue de 1,92 con quetiapina, 1,85 con aripiprazol, 1,84 con hormona tiroidea y 1,56 con litio.'),
          ('Tolerancia (U404)', 'la quetiapina, la olanzapina, el aripiprazol y el litio se abandonaron más que el placebo.')]),
      cards=('Los porcentajes de remisión de cada paso, las estimaciones de la potenciación y las dosis de la guía.',
             'La duración de los pasos, la respuesta de este paciente y el tiempo que se mantiene la potenciación.',
             'CANMAT enumera como causas de mala respuesta un diagnóstico erróneo, como el bipolar no detectado, la dosis, el tiempo, la toma irregular, el trauma y la comorbilidad. Sitúa en primera línea el aripiprazol y el brexpiprazol, y en segunda, entre otros, la quetiapina, la olanzapina y el litio (U086; pp. 105 y 125).'),
      fuentes='U084 (STAR*D, 2006; E4), U085 (reanálisis, 2023; E4), U086 (CANMAT, 2024; E1), U404 (48 ensayos, 2015; E2).')

# 16 ----------------------------------------------------------------- esketamina
w = f('dep', 'may', 6) + f('dep', 'men', 3) + f('dep', 'sub', 3) + g(36)
gh = [None] * 20 + g(10) + f('dep', 'sub', 2) + f('dep', 'men', 3) + f('dep', 'may', 13)
assert len(w) == len(gh) == 48, len(w)
carta(clave='esketamina', pag=123, nombre='Esketamina en la depresión resistente',
      sub='A las cuatro semanas remitió el 46,5 % con esketamina y un antidepresivo nuevo, y el 28,4 % con el antidepresivo y placebo (N06). Continuarla redujo las recaídas.',
      ptitle='Cuarenta y ocho semanas, una barra por semana', weeks=w, ghost=gh, ghost_lab='paso a placebo tras la remisión: recae el 46 % a 24 semanas',
      phases=[(0, 4, 'Previo'), (4, 8, 'Inducción'), (8, 20, 'Hasta la remisión estable'), (20, 44, 'Ensayo de retirada · 24 semanas')], events=[(4, 'inicio'), (20, 'asignación')],
      lanes=[dict(kind='marks', label='SESIONES', sub='pauta europea', color=AZUL, flags=[4 <= i < 12 or (12 <= i and i % 2 == 0) for i in range(48)]),
             cinta('FRECUENCIA', [(4, 8, '2 por semana', AZUL), (8, 12, '1 por semana', (0.38, 0.54, 0.69)), (12, 48, 'cada una o dos semanas', (0.52, 0.65, 0.77))]),
             cinta('ANTIDEPRESIVO', [(4, 48, 'ISRS o inhibidor dual, simultáneo')], color=SALV)],
      ticks=('marks', 4, 'sem %d'), mult=True, gnote='La semana de la recaída es ilustrativa',
      left=('Fase aguda y mantenimiento', [
          ('TRANSFORM-2 (U088 y N06, 2019)', 'en 227 pacientes respondió el 61,4 %, frente al 47,7 %, con 3,5 puntos de diferencia en la MADRS.'),
          ('Dosis fijas y edad (N06)', 'la diferencia no fue significativa con 84 mg ni a partir de los 65 años.'),
          ('Continuación (N06)', 'a las 24 semanas recayó el 32 % de quienes siguieron en tratamiento y el 46 % de quienes pasaron a placebo.')]),
      right_tab=('Comparaciones y vigilancia', [
          ('Frente a quetiapina (U089, 2023)', 'remitió el 27,1 %, frente al 17,6 %, a las ocho semanas; sin recaer hasta la 32 siguieron el 21,7 y el 14,1 %.'),
          ('Efectos inmediatos (N06)', 'hubo mareo en el 31 %, disociación en el 27 % y un aumento de la tensión sistólica de 7 a 9 mmHg.'),
          ('Suicidio (N05)', 'la ficha estadounidense aclara que no ha demostrado prevenirlo.'),
          ('Lugar en la guía (U086, 2024)', 'CANMAT la sitúa en segunda línea, añadida al antidepresivo.')]),
      cards=('La pauta de administración, las tasas de respuesta y de remisión y las recaídas durante la retirada.',
             'La rapidez de la mejoría de este paciente y la fecha de la recaída.',
             'La ficha europea la limita a quien no respondió a dos antidepresivos en el episodio, y la contraindica con un aneurisma, una hemorragia cerebral o un infarto reciente (N06; p. 123). CANMAT la deja en segunda línea por la vigilancia que exige (U086; p. 127).'),
      fuentes='N06 (EMA, 2019), N05 (FDA, revisión de 2026), U088 (TRANSFORM-2, 2019; E3), U089 (ESCAPE-TRD, 676 pacientes, 2023; E3), U086 (CANMAT, 2024; E1).')

# 17 ----------------------------------------------------------------- TEC
w = f('dep', 'may', 10) + f('dep', 'men', 1) + f('dep', 'sub', 1) + g(52)
gh = [None] * 12 + g(20) + f('dep', 'sub', 2) + f('dep', 'men', 3) + f('dep', 'may', 14) + f('dep', 'men', 5) + f('dep', 'sub', 4) + g(4)
assert len(w) == len(gh) == 64, len(w)
carta(clave='tec', pag=127, nombre='Terapia electroconvulsiva en la depresión grave',
      sub='En 186 pacientes ingresados remitió el 63 % con terapia electroconvulsiva y el 46 % con ketamina intravenosa. En el año siguiente recayó el 63 y el 70 % de los remitidos (U471).',
      ptitle='Sesenta y cuatro semanas, una barra por semana', weeks=w, ghost=gh, ghost_lab='recaída en el primer año: 63 % de los remitidos',
      phases=[(0, 8, 'Depresión grave'), (8, 12, 'TEC'), (12, 64, 'Doce meses de continuación')], events=[(8, 'ingreso')],
      lanes=[dict(kind='marks', label='SESIONES', sub='', color=OCRE, flags=[8 <= i < 12 or i in (13, 15, 17, 20, 24, 28, 32, 36) for i in range(64)], notes=[(38, 'curso agudo y sesiones de continuación')]),
             cinta('FÁRMACO', [(0, 8, 'previo', GRI), (10, 64, 'antidepresivo; con antipsicótico si hubo psicosis')])],
      ticks=('marks', 4, 'sem %d'), mult=True, gnote='El número de sesiones es ilustrativo',
      left=('Eficacia aguda', [
          ('Frente a ketamina (U471, 2022)', 'la terapia electroconvulsiva obtuvo 17 puntos más de remisión en pacientes ingresados.'),
          ('Con psicosis (U146, 2001)', 'entre quienes completaron el curso remitió el 95 % de los pacientes psicóticos y el 83 % de los demás.'),
          ('Con catatonia (U444, 2023)', 'se indica si el lorazepam no logra la remisión, bilateral y al menos dos veces por semana; puede ir primero cuando la causa es una depresión.')]),
      right_tab=('Después de remitir', [
          ('Recaída (U471)', 'fue del 63 % a los doce meses, sin diferencia significativa con la ketamina.'),
          ('Sesiones de continuación (U477, 2016)', 'en 120 pacientes de 60 años o más, añadirlas al fármaco dejó la escala de Hamilton 4,2 puntos más baja a los seis meses.'),
          ('Conjunto de ensayos (U478, 2025)', 'en cuatro ensayos con 254 pacientes redujeron las recaídas (RR 0,57; IC 95 %: 0,37 a 0,88).')]),
      cards=('Las tasas de remisión y de recaída del ensayo de 2022 y el efecto de las sesiones de continuación.',
             'El número y el espaciado de las sesiones, la velocidad de la mejoría y la fecha de la recaída.',
             'Con psicosis, riesgo suicida grave o deterioro físico, CANMAT admite la terapia electroconvulsiva como primera opción (U086; p. 28). En el ensayo de 2022 recayó el 63 % a los doce meses (U471), y las sesiones de continuación redujeron las recaídas (U478).'),
      fuentes='U471 (186 pacientes, 2022; E3), U146 (2001; E5), U444 (guía de la BAP, 2023; E1), U477 (PRIDE, 2016; E3), U478 (cuatro ensayos, 2025; E2), U086 (CANMAT, 2024; E1).')

# 18 ----------------------------------------------------------------- mantenimiento y retirada
w = f('dep', 'sub', 2) + f('dep', 'men', 3) + f('dep', 'may', 9) + f('dep', 'men', 4) + f('dep', 'sub', 4) + g(186)
gh = [None] * 126 + g(18) + f('dep', 'sub', 3) + f('dep', 'men', 4) + f('dep', 'may', 12) + f('dep', 'men', 5) + f('dep', 'sub', 4) + g(36)
assert len(w) == len(gh) == 208, len(w)
carta(clave='mantenimiento', pag=106, nombre='Mantener el antidepresivo y retirarlo despacio',
      sub='Continuar reduce las recaídas del 40 al 20 % aproximadamente durante el primer año (U391 y U392). Bajar despacio y con apoyo psicológico protege tanto como seguir (U394).',
      ptitle='Cuatro años, una barra por semana', weeks=w, ghost=gh, ghost_lab='retirada brusca: recaída posible',
      phases=[(0, 22, 'Episodio'), (22, 126, 'Mantenimiento: dos años por riesgo de recurrencia'), (126, 152, 'Reducción'), (152, 208, 'Sin fármaco')],
      events=[(8, 'antidepresivo'), (48, '6 meses'), (74, '12 meses'), (126, 'decisión compartida')],
      lanes=[dict(kind='curve', label='DOSIS', sub='relativa', color=AZUL, values=cv([(0, 0), (7, 0), (10, .5), (14, .85), (126, .85), (130, .6), (136, .4), (142, .22), (148, .1), (152, 0), (207, 0)], 208), notes=[(152, 'intervalos más largos en las dosis bajas')]),
             cinta('APOYO', [(112, 178, 'cognitivo-conductual o atención plena')], sub='psicológico', color=SALV)],
      gnote='Las pautas de muchos meses apenas se han ensayado',
      left=('Mantener', [
          ('Metaanálisis (U391 y U392)', 'recayó el 18 % de quienes siguieron y el 41 % de quienes pasaron a placebo; en la actualización de 2021, el 20,9 y el 39,7 %.'),
          ('Atención primaria (U094, 2021)', 'en 478 pacientes, a un año recayó el 39 % al seguir y el 56 % al dejarlo.'),
          ('Duración (U086, 2024)', 'CANMAT recomienda de 6 a 12 meses tras la remisión, y dos años o más con factores de riesgo.'),
          ('Por fármaco (U452, 2023)', 'a los seis meses, escitalopram y agomelatina no se separaron del placebo, con uno y dos ensayos y certeza baja o muy baja.')]),
      right_tab=('Retirar', [
          ('Forma de hacerlo (U394, 2026)', 'frente a la retirada brusca, el riesgo relativo de recaer fue de 0,51 al seguir igual, de 0,52 al bajar despacio con apoyo y de 0,81, no significativo, sin apoyo.'),
          ('Síntomas de retirada (U095, 2024)', 'los tuvo el 31 % al dejar un antidepresivo y el 17 % al dejar un placebo; fueron graves en el 2,8 y el 0,6 %.'),
          ('Distinguirlos de la recaída (U086)', 'empiezan en días, con mareo o sensación de descarga, y ceden al recuperar la dosis; la recaída llega más tarde.')]),
      cards=('Las tasas de recaída al seguir o dejar el fármaco, los plazos de la guía y los riesgos de cada forma de retirada.',
             'La duración de la reducción, la curva de dosis y la fecha de la recaída.',
             'Continuar el antidepresivo redujo las recaídas del 40 al 20 % durante el primer año (U391). Faltan ensayos largos, y parte de la diferencia '
             'podría deberse a la propia retirada (pp. 106 a 108).'),
      fuentes='U391 (31 ensayos, 2003; E2), U392 (40 ensayos, 2021; E2), U094 (ANTLER, 2021; E3), U086 (CANMAT, 2024; E1), U452 (34 ensayos, 2023; E2), U394 (76 ensayos, 2026; E2), U095 (79 estudios, 2024; E2).')

if __name__ == '__main__':
    print(len(D), [d['clave'] for d in D])
