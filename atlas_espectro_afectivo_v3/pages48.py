"""Atlas v4.0 · capítulo 3 (modelos de la enfermedad): cuatro modelos nuevos con la ficha común del plan (sección 5) y la matriz de síntesis.

Fuente de los cuatro modelos: Goodwin FK, Jamison KR, *Manic-Depressive Illness*, 2.ª ed., Oxford University Press, 2007 (L13). Las
cifras son las que recoge el libro de los estudios originales (1968–2006) y se citan con la página impresa («pág.»). Los juicios
de los autores se presentan como opinión de expertos de 2007; el estado de cada modelo («Apoyada», «Parcial», «Sin probar») lo
asigna el atlas a partir de lo que dice el libro y se rotula I.

Estas láminas son propias de la v4.0: no pasan por el remapeo de la v3.11, así que las remisiones de página se escriben con las
funciones `pg_old` (página de la v3.15.1) y `pg_new` (lámina nueva por nombre) y se resuelven al construir (`PG`, `POS`).
Ficha común: tipo, postulado, alcance, estado e implicación terapéutica; a la derecha, lo que se ha puesto a prueba. No prescriptivo."""
from pages43 import tag_ok, bars, X2, X3  # noqa: F401
from pages41 import panel, num, ctext, card_row, subtitle, chip, para, GREEN, DEP, MAN, DEPL, MANL, SOFT  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED

PG = None      # página v3.15.1 → página final (la asigna el build)
POS = {}       # nombre de lámina nueva → página final (la asigna el build)


def pg_old(p151):
    return PG(p151)


def pg_new(name):
    return POS[name]


ESTADO = {'Apoyada': GREEN, 'Parcial': OCHRE, 'Sin probar': GRAY, 'No apoyada': RED, 'Sin diferencias': RED, 'Marco': BLUE, 'Propuesta': PURPLE}


def _ficha(it, x0, x1, y0, rows, fs=11.0, step=14.6, gap=11):
    """Ficha común: filas (etiqueta, texto); la etiqueta va en negrita sobre el texto. Devuelve la y final."""
    y = y0
    for lab, body, *col in rows:
        c = col[0] if col else NAVY
        it.append(text(x0, y, lab, 'Roboto-Bold', 11.4, c))
        y += step + 1
        y = para(it, x0, y, body, x1 - x0, size=fs, lead=step) + gap
    return y


def _tabla(it, x0, x1, y0, cols, rows, fs=10.6, step=14.2, last_color=True):
    """Tabla de pruebas: la última columna lleva el estado y se colorea según ESTADO."""
    y = y0
    for ttl, x in cols:
        it.append(text(x, y, ttl, 'Roboto-Bold', 11.2, NAVY))
    it.append(line_top(x0, y + 8, x1, y + 8, stroke=LINE, lw=0.8))
    y += 26
    xs = [c[1] for c in cols] + [x1]
    for r in rows:
        hmax = 1
        for k, cell in enumerate(r):
            w = xs[k + 1] - xs[k] - 10
            last = last_color and k == len(r) - 1
            fnt = 'Roboto-Bold' if last else ('Roboto-Medium' if k == 0 else 'Roboto-Regular')
            col = next((v for k2, v in ESTADO.items() if cell.startswith(k2)), INK) if last else (INK if k == 0 else GRAY)
            lines = wrap(cell, fnt, fs, w) if cell else ['']
            for j, ln in enumerate(lines):
                it.append(text(xs[k], y + j * step, ln, fnt, fs, col))
            hmax = max(hmax, len(lines))
        y += hmax * step + 11
        it.append(line_top(x0, y - 11, x1, y - 11, stroke=LINE, lw=0.4))
    return y


def _lamina(n, part, title, rt, tag, sub, ficha_title, ficha, tabla_title, cols, rows, cards, where, fs=11.0):
    it = new_page(title, 'PARTE %s  ·  %s' % (part, rt), tag_ok(tag), n)
    subtitle(it, sub)
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 492, t1, ficha_title, accent=BLUE)
    _ficha(it, 68, 476, t0 + 52, ficha, fs=fs)
    panel(it, 506, t0, 1141, t1, tabla_title, accent=PURPLE)
    _tabla(it, 524, 1123, t0 + 52, cols, rows, fs=fs - 0.4)
    card_row(it, cards, t1 + 16, X3, where=where, bsize=11.4, lead=15.8)
    return it


# ================================================================== kindling y sensibilización
def kindling(n, part):
    return _lamina(
        n, part, 'Kindling y sensibilización: cuatro predicciones, pruebas parciales', 'MODELOS · CURSO',
        'H · Post 1986 y 1990, según L13 (2007) | E · estudios de 1968 a 2006 | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(14), pg_old(74)),
        'Post propuso que cada episodio facilita el siguiente; el libro de 2007 concluye que la hipótesis vale para algunos pacientes, no que esté demostrada.',
        'Ficha del modelo (L13, págs. 128–131)',
        [('Tipo', 'Hipótesis de mecanismo (H), formulada por Post y colaboradores (1986; Post 1990).'),
         ('Postulado', 'Cada episodio sensibiliza al siguiente: los episodios se hacen más frecuentes, más largos y los intervalos de bienestar, más cortos. '
                       'Kraepelin ya había descrito el acortamiento de los intervalos (pág. 128).'),
         ('Alcance', 'Post la propuso solo para un subgrupo: pacientes que no responden al litio, responden mejor a anticonvulsivantes y tienen rasgos «no clásicos» (pág. 130).'),
         ('Estado', 'Parcial. Los datos no confirman de forma decisiva la validez ni la generalización, pero sugieren relevancia para al menos algunos pacientes, '
                    'bipolares y unipolares recurrentes (pág. 131).', ESTADO['Parcial']),
         ('Implicación terapéutica', 'En los primeros trabajos de Post, explicar el curso refractario al litio y la respuesta a anticonvulsivantes (págs. 130–131). '
                                     'El libro no deriva otra recomendación.')],
        'Lo que se ha puesto a prueba (L13, págs. 129–131)',
        [('Predicción', 524), ('Lo que recoge el libro', 676), ('Estado', 1050)],
        [['Intervalos de bienestar cada vez más cortos',
          'Zurich (Angst y Selloro 2000; 220 bipolares): acortamiento en los primeros episodios, no en los siguientes. Con corrección por número de episodios, Cusin 2000 '
          '(426 ingresados) y Kessing 2004 hallan una caída en los tres primeros y una meseta cercana a un episodio al año. Winokur 1993 y Turvey 1999: sin acortamiento.',
          'Parcial'],
         ['Episodios más frecuentes con el tiempo',
          'Registro danés 1971–1993 (Kessing y Andersen 1999): el riesgo de recurrencia aumenta un 15 % por episodio en unipolares y un 9 % en bipolares. '
          'Zurich a 40 años: cociente de riesgos 1,52 con 4 episodios y 2,19 con 10, frente a 1,0 con uno (Kessing 2004).',
          'Apoyada'],
         ['Menor peso de los desencadenantes psicosociales',
          '2.395 pares de gemelas seguidas 9 años (Kendler y Karkowski-Shuman 1997): en la depresión recurrente, los acontecimientos estresantes se asocian cada vez menos '
          'con los episodios sucesivos, y el fenómeno ocurre dentro de cada persona.',
          'Apoyada (solo unipolar)'],
         ['Más resistencia al tratamiento con más episodios',
          'Koukopoulos 2000 la describe; Baldessarini 1999 no la confirma (360 pacientes con litio, 4,6 años: la respuesta no varió con 0–4, 4–9 o más de 10 episodios previos, '
          'y el litio se empezó de media 8 años tras el inicio). Gitlin 1995: más episodios previos, recaída antes (2,2 frente a 3,5 años; p = 0,007).',
          'Parcial']],
        [dict(title='La falacia de Slater', pill='E · L13', body=[
            'Slater (1938) advirtió que los pacientes con más episodios tienen ciclos más cortos y los de menos, más largos; al mezclarlos, el ciclo parece acortarse aunque no lo haga. '
            'Solo vale el análisis corregido por el número de episodios, y la mayoría de los estudios no lo hizo (pág. 129).']),
         dict(title='Dos resultados con corrección', pill='E · L13', body=[
            'Con la corrección, Bratfos y Haug 1968 y Angst 1973 no hallaron acortamiento progresivo; Roy-Byrne 1985 y Goldberg y Harrow 1994 lo identificaron en cerca de la mitad de los pacientes '
            'refractarios y no en los demás (pág. 129). Kessing 1998b halló, con ese patrón, mayor riesgo de demencia, sin otros indicios de peor desenlace (pág. 130).']),
         dict(title='Lectura y límites', pill='I', body=[
            'El estado «Parcial» sigue la conclusión del libro de 2007; no resume la literatura posterior. Las cifras proceden de poblaciones distintas (ingresados, registros, gemelas, '
            'cohortes con litio) y no se comparan entre sí. Opinión de expertos de 2007, no recomendación.'])],
        'kindling')


# ================================================================== primacía de la manía
def primacy(n, part):
    it = new_page('Primacía de la manía: una hipótesis de Koukopoulos sin prueba directa', 'PARTE %s  ·  MODELOS · POLARIDAD' % part,
                  tag_ok('H · Koukopoulos (2006), según L13 (2007) | E · estudios de 2001 a 2006 | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_old(30), pg_old(70))), n)
    subtitle(it, 'La manía sería primaria y la depresión, su consecuencia; el libro la presenta como contrastable y heurísticamente útil, no como probada.')
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 560, t1, 'Ficha del modelo (L13, pág. 15)', accent=BLUE)
    _ficha(it, 68, 544, t0 + 52, [
        ('Tipo', 'Hipótesis de experto (E): Koukopoulos (2006), expuesta en L13 como propuesta novedosa sobre la relación entre manía y depresión.'),
        ('Postulado', 'La manía es primaria y la depresión es la consecuencia de una manía precedente. Si manía es cualquier forma de excitación o agitación, la forma grave es el TB I '
                      'y la leve, la hipomanía o la personalidad hipertímica que precede a la depresión.'),
        ('Corolario', 'La depresión unipolar recurrente no existiría como grupo aparte, porque toda depresión estaría precedida por una presentación maníaca; incluso en la depresión '
                      'no recurrente, otras formas de excitación, como las ansiedades inducidas por estrés, serían precursoras.'),
        ('Requisito', 'Un concepto de manía mucho más amplio que el del DSM-IV, cercano al de hace un siglo y al de la Antigüedad.'),
        ('Estado', 'Sin probar. Los autores admiten numerosas objeciones, pero la consideran contrastable y útil para examinar el espectro de los trastornos del ánimo.', ESTADO['Sin probar']),
        ('Implicación terapéutica', 'L13 no deriva una recomendación de tratamiento de la hipótesis.')], fs=11.0)
    panel(it, 574, t0, 1141, t1, 'Síntomas maníacos en la depresión: datos que el libro cita junto a la hipótesis', accent=RED)
    bars(it, 592, t0 + 62, [
        ('Benazzi 2001 · TB II con ≥ 3 síntomas', 49.0, RED),
        ('Benazzi 2001 · unipolares', 3.0, GRAY),
        ('Bauer 2005 · 441 bipolares, síntomas relevantes', 70.0, RED),
        ('Serretti y Olgiati 2005 · agitación (372 TDM)', 18.0, OCHRE),
        ('Serretti y Olgiati 2005 · irritabilidad', 7.0, OCHRE),
        ('Serretti y Olgiati 2005 · distraibilidad', 3.0, OCHRE),
        ('Serretti y Olgiati 2005 · menos sueño', 2.0, OCHRE),
        ('Serretti y Olgiati 2005 · conducta temeraria', 2.0, OCHRE),
    ], 80, 520, 300, pitch=36, h=18)
    para(it, 592, t1 - 36, 'Sato 2003 halló más síntomas maníacos, sobre todo irritabilidad, pensamientos acelerados y distraibilidad, en bipolares deprimidos que en unipolares (pág. 15).', 520, size=10.4, lead=14)
    card_row(it, [
        dict(title='Qué dice la agitación', pill='E · L13', body=[
            'En esos estudios, el síntoma «maníaco» más frecuente en la depresión fue la agitación psicomotriz. Los autores la comparan con la manía, pero distinguen la hiperactividad '
            'maníaca, variable y dirigida a metas, de la agitación depresiva, repetitiva, estereotipada y sin propósito (pág. 15).']),
        dict(title='Un riesgo de definición', pill='E · L13', body=[
            'Llamar «estados mixtos» a la depresión agitada amplía la bipolaridad a pacientes sin manía ni hipomanía. Que los familiares de unipolares agitados tengan más riesgo bipolar '
            '(Maj 2006) apunta a una diátesis, pero no basta para llamarlos bipolares (Goodwin y Ghaemi 2000; pág. 15).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los datos de la gráfica miden cuánta activación hay en las depresiones; no ponen a prueba la hipótesis. El atlas cita de Koukopoulos sobre depresión mixta '
            'P139 (1999), P176 (2007) y P33 (2013), que no se resumen aquí. Opinión de expertos de 2007.'])],
        t1 + 16, X3, where='primacy', bsize=11.4, lead=15.8)
    return it


# ================================================================== ritmos sociales y circadianos
def rhythms(n, part):
    return _lamina(
        n, part, 'Ritmos sociales y circadianos: de la hipótesis a un ensayo aleatorizado', 'MODELOS · RITMOS',
        'H · Ehlers 1988, Wehr 1987 y Frank 1994, según L13 (2007) | E · estudios de 1999 a 2005 | I · el estado lo asigna el atlas | relación con p. %d' % pg_old(75),
        'La desorganización de los ritmos sociales y circadianos sería el puente entre vulnerabilidad e episodio; la terapia derivada regulariza los ritmos, pero no redujo los episodios.',
        'Ficha del modelo (L13, págs. 671, 693 y 901)',
        [('Tipo', 'Hipótesis de mecanismo (H) con terapia derivada: la terapia interpersonal y de ritmos sociales (IPSRT; Frank 1994).'),
         ('Postulado', 'El vínculo entre la vulnerabilidad biológica y los acontecimientos interpersonales estaría en la interacción entre zeitgebers, que estabilizan el reloj biológico, '
                       'y zeitstörers, que lo alteran. El mecanismo intermedio sería la desorganización de los ritmos circadianos y de las rutinas (pág. 901).'),
         ('Alcance', 'La retirada social de la depresión haría perder zeitgebers y alimentaría la propia depresión (Ehlers 1988; pág. 671).'),
         ('Estado', 'Parcial. La intervención regulariza los ritmos y se asocia a más eutimia, pero en el primer estudio no cambió el número de episodios y en el ensayo de 2005 no hubo '
                    'diferencia en el tiempo hasta la recaída entre estrategias (págs. 901–902).', ESTADO['Parcial']),
         ('Implicación terapéutica', 'IPSRT: anotar con la Social Rhythm Metric 17 actividades diarias, localizar los ritmos inestables y estabilizar las rutinas, con cuatro fases '
                                     '(págs. 693 y 901).')],
        'Lo que se ha puesto a prueba (L13, págs. 671–672 y 901–902)',
        [('Predicción', 524), ('Lo que recoge el libro', 676), ('Estado', 1050)],
        [['Ritmos de actividad menos estables en eutimia',
          'Con actigrafía, los bipolares, incluso recuperados, tienen patrones menos estables y más variables que los controles (Jones 2005); algo similar en personas con riesgo '
          'definido por la Hypomanic Personality Scale (Meyer y Maier 2006).',
          'Apoyada'],
         ['Supersensibilidad a la luz (Lewy 1981, 1985)',
          'No se confirmó en grupo con luz de 500 lux entre las 2 y las 4 h en bipolares eutímicos, unipolares y controles (Nurnberger 2000); sí hubo anomalías de la '
          'secreción de melatonina en el subgrupo TB I.',
          'No apoyada'],
         ['IPSRT regulariza los ritmos',
          'Frank 1999 y 2000 (90 pacientes en fase preventiva): ritmos sociales y circadianos más regulares que con manejo clínico. Frank 2005 (175 pacientes agudos): '
          'más regularidad al final de la fase aguda con IPSRT.',
          'Apoyada'],
         ['IPSRT previene episodios',
          '1999–2000: sin diferencia en el número de episodios, pero más tiempo en eutimia y menos síntomas depresivos. 2005, cuatro estrategias y 2 años: sin diferencia '
          'en el tiempo hasta la recaída; quienes recibieron IPSRT en la fase aguda estuvieron más tiempo sin episodio nuevo.',
          'Parcial'],
         ['Estabilidad del tratamiento',
          'Cambiar de tratamiento entre la fase aguda y la preventiva se asoció a más riesgo de recaída, con independencia de cuál fuera (Frank 1999; resultado preliminar).',
          'Parcial']],
        [dict(title='Quién se benefició', pill='E · L13', body=[
            'En el ensayo de 2005, los pacientes sin enfermedad médica ni ansiedad comórbida obtuvieron más beneficio del tratamiento (pág. 902). Todos los pacientes del estudio de '
            '1999–2000 recibían además medicación (pág. 901).']),
         dict(title='La paradoja de la luz', pill='E · L13', body=[
            'Si los bipolares fueran más sensibles a la luz, costaría explicar un arrastre deficiente por zeitgebers. El libro responde que la luz no es el único zeitgeber, '
            'ya que cuentan la actividad y la temperatura, y que la sensibilidad podría ser compensadora (pág. 672).']),
         dict(title='Lectura y límites', pill='I', body=[
            'Los resultados de 1999–2000 son preliminares y el ensayo de 2005, de 175 pacientes con dos años de seguimiento, compara dos intervenciones psicosociales, no una frente a nada. '
            'Opinión de expertos de 2007; no recoge ensayos posteriores.'])],
        'rhythms')


# ================================================================== sistema de activación conductual
def reward(n, part):
    return _lamina(
        n, part, 'Activación conductual y recompensa: un modelo de rasgo con apoyo preliminar', 'MODELOS · TEMPERAMENTO',
        'H · Depue e Iacono 1988 y Johnson, según L13 (2007) | E · estudios de 1993 a 2001 | I · el estado lo asigna el atlas | relación con p. %d' % pg_old(28),
        'Un sistema biológico de aproximación a la recompensa predeciría la manía; un estudio de 39 pacientes lo apoya solo en parte y el libro lo califica de especulativo.',
        'Ficha del modelo (L13, págs. 331–333)',
        [('Tipo', 'Hipótesis de temperamento (H): Depue e Iacono (1988), a partir del sistema de activación conductual de Gray (1982).'),
         ('Postulado', 'Un sistema biológico de aproximación activa la conducta ante señales de recompensa: locomoción, motivación por incentivos, interés y alerta, y búsqueda de placer o '
                       'excitación. Su mala regulación y su nivel tónico se han especulado como predictores de los trastornos del ánimo (pág. 332).'),
         ('Alcance', 'Depue (1994) halló indicios preliminares de que la función dopaminérgica se asocia a la emocionalidad positiva. Johnson formuló un modelo específico de polaridad: '
                     'los rasgos del sistema predirían la manía, y el neuroticismo, la depresión (pág. 332).'),
         ('Estado', 'Parcial y preliminar. Un estudio de 39 pacientes apoya la parte maníaca solo para la tendencia al logro, no para la extraversión (págs. 332–333).', ESTADO['Parcial']),
         ('Implicación terapéutica', 'L13 no deriva tratamiento del modelo.')],
        'Lo que se ha puesto a prueba (L13, págs. 331–333)',
        [('Predicción', 524), ('Lo que recoge el libro', 676), ('Estado', 1050)],
        [['Los rasgos de aproximación predicen manía',
          'Lozano y Johnson 2001: 39 pacientes bipolares seguidos 6 meses, controlando los síntomas iniciales. La tendencia al logro predijo más síntomas maníacos; la extraversión, no.',
          'Parcial'],
         ['El neuroticismo predice depresión',
          'Misma cohorte: el neuroticismo predijo más síntomas depresivos. Carpenter 1999: más neuroticismo se asoció a peor gravedad, peor funcionamiento global y menos autoconfianza.',
          'Apoyada'],
         ['La búsqueda de novedad predice evolución',
          'Strakowski 1993 (27 pacientes con primer episodio de manía): el TPQ no predijo la recuperación clínica, pero la búsqueda de novedad más alta se asoció a no recuperar el nivel '
          'previo de ajuste. Los autores no descartan que reflejara síntomas subsindrómicos.',
          'Parcial'],
         ['Los rasgos previos al inicio distinguen',
          'Clayton 1994 (registros militares, Freiburg Personality Inventory): sin diferencias de personalidad previa entre quienes después tuvieron TB y los controles.',
          'Sin diferencias']],
        [dict(title='Qué se mide', pill='E · L13', body=[
            'Los estudios citados usan cuestionarios de rasgos (NEO, TPQ), no medidas del propio sistema de activación; la relación con la dopamina es preliminar. '
            'La asociación entre afectividad positiva, temperamento bipolar y resiliencia la trata Jamison (2004) (págs. 332–333).']),
         dict(title='Diferencias descriptivas', pill='E · L13', body=[
            'En remisión, los bipolares pueden diferir de los unipolares en extraversión, pero hay pocos indicios de que sean «más sanos» y los hallazgos sobre su normalidad son mixtos. '
            'Los autores ven improductiva, por ahora, la búsqueda de diferencias descriptivas (pág. 331).']),
         dict(title='Lectura y límites', pill='I', body=[
            'El modelo es de 1988 y los estudios, de 1993 a 2001, con muestras pequeñas y heterogéneas. Es el modelo menos contrastado del capítulo; se conserva por su enlace con la '
            'dopamina y la recompensa. Opinión de expertos de 2007.'])],
        'reward')


# ================================================================== síntesis del capítulo: matriz de modelos
def modelmatrix(n, part):
    it = new_page('Matriz de modelos: tipo, pruebas y estado', 'PARTE %s  ·  MODELOS · SÍNTESIS' % part,
                  tag_ok('I · el estado lo asigna el atlas según lo que cada fuente dice | E · P79–P82, P239–P242, P843–P845, L13 | un modelo puede ser útil aunque falle una predicción'), n)
    subtitle(it, 'Once modelos en una tabla: de qué tipo son, qué se ha puesto a prueba y qué tratamiento derivan sus propias fuentes.')
    t0, t1 = 128.0, 676.0
    panel(it, 50, t0, 1141, t1, 'Modelos del capítulo 3, por orden de presentación', accent=NAVY)
    cols = [('Modelo', 68), ('Tipo', 262), ('Lo que se ha puesto a prueba', 372), ('Implicación terapéutica en la fuente', 790), ('Estado', 1010)]
    rows = [
        ['HiTOP y factor p', 'E · marco estructural', 'Cohorte de Dunedin, 20 años: más deterioro con puntuaciones altas (P80, 2014).', 'Ninguna; explica la comorbilidad.', 'Parcial'],
        ['RDoC', 'H · marco de investigación', 'No es un sistema diagnóstico ni pretende predecir (P81, 2013).', 'Ninguna.', 'Marco'],
        ['Estadificación', 'H · modelo propuesto', 'Ordena del estadio latente al IV; sin puntos de corte (P82, 2009).', 'Intervenir pronto, según sus autores.', 'Propuesta'],
        ['Modelo ACE', 'H · propuesta', 'Coherente con presentaciones complejas; sin prueba comparativa (P75, 2018; P76, 2019).', 'Añadir especificidad al tratamiento.', 'Propuesta'],
        ['Una, dos o un sistema', 'H · E · artículo, ensayo y revisión', 'Sin datos propios en los dos primeros (P240, 1999; P241, 2007); revisión narrativa (P239, 2025).', 'Estabilizar el ánimo, no los polos (P241).', 'Sin probar'],
        ['Kindling y sensibilización', 'H · mecanismo (Post)', 'Cuatro predicciones con estudios de 1968 a 2006 (L13).', 'Curso refractario al litio y respuesta a anticonvulsivantes.', 'Parcial'],
        ['Primacía de la manía', 'E · hipótesis (Koukopoulos)', 'Sin prueba directa; contrastable según L13.', 'Ninguna en la fuente.', 'Sin probar'],
        ['Ritmos sociales y circadianos', 'H · mecanismo con terapia', 'Un ensayo de 175 pacientes a 2 años y un estudio de 90 (L13).', 'IPSRT para regularizar rutinas.', 'Parcial'],
        ['Activación conductual', 'H · temperamento', 'Un estudio de 39 pacientes a 6 meses (L13).', 'Ninguna en la fuente.', 'Parcial'],
        ['Neuroprogresión y estadios', 'H · modelo biológico', 'Biomarcadores por estadio en estudios transversales (P843, 2018; P844, 2014).', 'Tratamiento por estadio, según sus autores.', 'Propuesta'],
        ['Hipótesis dopaminérgica', 'H · mecanismo', 'Farmacología e imagen coherentes en la manía, inconsistentes en la depresión (P845, 2017).', 'Bloqueo del DAT o menor síntesis, si se confirma.', 'Parcial'],
    ]
    _tabla(it, 68, 1123, t0 + 52, cols, rows, fs=11.0, step=14.4)
    para(it, 68, t1 - 22, 'El estado lo asigna el atlas: «Parcial» indica apoyo en algunas predicciones y no en otras; «Marco» y «Propuesta», que el modelo no formula todavía una predicción contrastada; '
         '«Sin probar», ausencia de pruebas directas. Un modelo puede seguir siendo útil para pensar aunque falle en una predicción.', 1030, size=10.8, lead=14.5)
    return it


for _f in (kindling, primacy, rhythms, reward, modelmatrix):
    _f.nofix = True

NEW48 = [kindling, primacy, rhythms, reward, modelmatrix]
# (capítulo, lámina tras la cual entra [página v3.15.1 o nombre], función)
PLACE = [('3', 17, kindling), ('3', 'kindling', primacy), ('3', 'primacy', rhythms), ('3', 'rhythms', reward), ('3', 'reward', modelmatrix)]
