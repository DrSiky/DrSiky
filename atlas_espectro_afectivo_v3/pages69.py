"""Atlas v4.0 · lote 24 · guías, metaanálisis y task forces de la carpeta iCloud …/PDFs/Bipolar/ (2-dic-2026).

GUÍAS (guide69, cap. 11): series WFSBP 2002–2018 y CINP 2017–2020; revisión psicosocial de 2025 (P547–P558, P572).
REDES (nma69, cap. 12): metaanálisis en red de la manía (2022) y de la depresión bipolar con antipsicóticos (2024) (P559, P560).
RESISTENCIA (trbd69, cap. 16): definición CINP de 2020 y fármacos añadidos (P551, P562–P564).
LITEMIA (lidose, cap. 14): dosis-respuesta de la litemia por polaridad (P561; P557).
ISBD (isbdtf, cap. 7): nomenclatura del curso, estados mixtos y precursores (P565–P567).
MARCADORES (convmark, cap. 6): conversión, cribado, suicidio y cognición (P568–P571).

Fuentes en refs69 (P547–P572), verificadas en PubMed el 2-dic-2026. Clave F/E/I/H/G del atlas. No prescriptivo.
"""
from pages43 import tag_ok, X3, bars, logdots  # noqa: F401
from pages41 import panel, dot, subtitle, para, card_row, chip, DEP, MAN, GREEN  # noqa: F401
from layout31 import new_page, text, line_top, sw
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE, PURPLE, LINE  # noqa: F401
from pages68 import _timeline

PG = None
POS = {}
L, R = (50, 590), (601, 1141)


def pg_new(name):
    return POS[name]


def pg_old(p151):
    return PG(p151)


def _boxed(it, x0, t0, x1, title, accent, draw, minb=0):
    """Dibuja el contenido en una lista aparte para cerrar el panel a su altura real."""
    tmp = []
    b = draw(tmp)
    t1 = max(b + 14, minb)
    panel(it, x0, t0, x1, t1, title, accent=accent)
    it.extend(tmp)
    return t1


def _chips(it, x0, x1, b, items, col, size=10.6):
    x = x0
    for r in items:
        w = sw(r, 'Roboto-Medium', size) + 14
        if x + w > x1:
            x, b = x0, b + 25
        chip(it, x, b, r, col, size=size)
        x += w + 7
    return b + 25


# ================================================================== GUÍAS · WFSBP y CINP
def guide69(n, part):
    it = new_page('Guías WFSBP y CINP, 2002–2020: método y evolución', 'PARTE %s  ·  GUÍAS · WFSBP Y CINP' % part,
                  tag_ok(f'F · P547–P551 (2017–2020), P552–P558 (2002–2018) | E · revisión P572 (2025) | relación con pp. '
                         f'{pg_new("guidehist")}, {pg_new("guidecomp")} y {pg_old(120)}'), n)
    subtitle(it, 'La WFSBP pasó de cuatro a seis niveles de evidencia entre 2004 y 2009; la CINP de 2017 solo admitió ensayos '
                 'aleatorizados y sus metaanálisis.')
    t0 = 128.0

    def left(tmp):
        return _timeline(tmp, 68, 572, t0 + 58, [
            ('2002', DEP, 'P552', 'Depresión bipolar (primera entrega). MEDLINE, EMBASE, actas de congresos y guías nacionales; cuatro niveles '
             'de evidencia (A–D), comentados por el grupo de expertos.'),
            ('2003', MAN, 'P553', 'Manía (segunda entrega), con el mismo método y la misma escala de cuatro niveles.'),
            ('2004', TEAL, 'P554', 'Mantenimiento (tercera entrega), también con cuatro niveles (A–D).'),
            ('2009', MAN, 'P555', 'Manía aguda con datos hasta finales de 2008. Se añade clinicaltrials.gov, la escala pasa a seis '
             'niveles (A–F) y estos se traducen en grados de recomendación.'),
            ('2010', DEP, 'P556', 'Depresión aguda, datos hasta septiembre de 2009: diez monoterapias o combinaciones con evidencia '
             'positiva al menos limitada, varias con un solo estudio; solo un fármaco alcanzó evidencia positiva plena.'),
            ('2013', TEAL, 'P557', 'Largo plazo, datos hasta octubre de 2012. No cabe una recomendación global: se separa la '
             'prevención de manía, de depresión o de cualquier episodio. El litio tiene la base más amplia; prevenir la depresión '
             'sigue siendo lo menos resuelto.'),
            ('2018', PURPLE, 'P558', 'Estados mixtos. Los síntomas maníacos responden a varios antipsicóticos atípicos, con la mejor '
             'evidencia para la olanzapina; para los depresivos, añadir ziprasidona puede ayudar, con una base más limitada. '
             'Prevención: olanzapina, quetiapina, valproato y litio.'),
        ], size=10.4, lead=14.0)
    tl = _boxed(it, L[0], t0, L[1], 'Serie WFSBP (Grunze y cols.), 2002–2018', OCHRE, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'CINP-BD-2017, cuatro partes (Fountoulakis y cols., 2017)', w, size=10.2, lead=13.2,
                 color=NAVY, font='Roboto-Medium')
        b = para(tmp, x, b + 6, 'Parte 1 (P547): el grupo decidió basarse solo en ensayos aleatorizados y sus metaanálisis, y '
                 'creó un método de graduación nuevo que asigna niveles de eficacia y de recomendación tras analizar 32 escenarios '
                 'posibles de datos para cada opción.', w, size=11.0, lead=15.0, color=INK)
        b = para(tmp, x, b + 8, 'Parte 2 (P548): 57 guías y 531 artículos hasta el 25 de marzo de 2016, con tablas de eficacia '
                 'por fase y un algoritmo preciso. Algunas recomendaciones se apoyan en resultados secundarios de análisis post '
                 'hoc.', w, size=11.0, lead=15.0, color=INK)
        b = para(tmp, x, b + 8, 'Parte 3 (P549): algoritmo de cinco pasos por fase, con prioridad de la monoterapia sobre la '
                 'combinación; considera la polaridad predominante, los rasgos mixtos y la ciclación rápida.', w, size=9.4,
                 lead=12.4, color=INK)
        b = para(tmp, x, b + 8, 'Parte 4 (P550): necesidades no cubiertas. El diagnóstico de la depresión bipolar es poco fiable; '
                 'la investigación fragmenta el trastorno en fases casi independientes; faltan datos de combinaciones y dosis altas, '
                 'habituales en la práctica. Pide publicar los datos crudos.', w, size=11.0, lead=15.0, color=INK)
        tmp.append(line_top(x, b + 10, x + w, b + 10, stroke=LINE, lw=0.6))
        b = para(tmp, x, b + 32, 'Resistencia (P551, 2020): MEDLINE hasta el 22 de abril de 2018. Según sus autores, es la primera '
                 'guía específica del trastorno bipolar resistente; da criterios operativos para cada fase y guías separadas para '
                 'la manía, la depresión y el mantenimiento resistentes (lámina en la p. %s).' % pg_new('trbd69'), w, size=9.4,
                 lead=12.4, color=INK)
        return b
    tr = _boxed(it, R[0], t0, R[1], 'CINP: 2017 y 2020', NAVY, right)
    card_row(it, [
        dict(title='Intervenciones psicosociales', pill='E · P572', body=[
            'Revisión de 2025 de NICE, SIGN, RANZCP, APA, CANMAT, ISBD, BAP, la guía de Bangladés de 2022 y la WFSBP en lo que '
            'recomiendan sobre psicoeducación y psicoterapias.']),
        dict(title='Cambio de método', pill='F · P555, P547', body=[
            'De cuatro a seis niveles (WFSBP, 2009) y de la opinión graduada a solo ensayos aleatorizados (CINP, 2017). Una misma '
            'recomendación puede cambiar de grado sin datos nuevos.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Cada guía se cita con su fecha de corte. La comparación por fase de 2014 está en la p. %s.' % pg_new('guidecomp')])],
        max(tl, tr) + 12, X3, where='guide69', bsize=12.0, lead=16.8)
    return it


# ================================================================== REDES · manía 2022 y depresión 2024
def nma69(n, part):
    it = new_page('Metaanálisis en red: manía (2022) y depresión bipolar (2024)', 'PARTE %s  ·  EFICACIA · REDES' % part,
                  tag_ok(f'E · P559 (2022), P560 (2024) | F · P558 (2018) | relación con pp. {pg_old(128)}, {pg_new("maniatrials")} y '
                         f'{pg_old(129)}'), n)
    subtitle(it, 'Trece fármacos superaron al placebo en la manía y los cinco antipsicóticos aprobados por la FDA en la depresión '
                 'bipolar; difieren en tolerancia, no en la dirección del efecto.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, '72 ensayos doble ciego, 23 fármacos y 16.442 pacientes; duración media 3,96 semanas (Kishi y '
                 'cols., 2022). Superaron al placebo en la tasa de respuesta:', w, size=11.2, lead=15.4, color=INK)
        b = _chips(tmp, x, x + w, b + 14, ['aripiprazol', 'asenapina', 'carbamazepina', 'cariprazina', 'haloperidol', 'litio',
                                          'olanzapina', 'paliperidona', 'quetiapina', 'risperidona', 'tamoxifeno', 'valproato',
                                          'ziprasidona'], MAN)
        b = para(tmp, x, b + 6, 'Aceptabilidad: menos abandonos que con placebo con aripiprazol, olanzapina, quetiapina y '
                 'risperidona; el topiramato tuvo más abandonos.', w, size=11.0, lead=15.0, color=INK)
        b = para(tmp, x, b + 10, 'El tamoxifeno, que figura en la lista, no tiene indicación autorizada en el trastorno '
                 'bipolar.', w, size=10.4, lead=14.0, color=GRAY)
        return b
    tl = _boxed(it, L[0], t0, L[1], 'Manía aguda: 72 ensayos (P559)', MAN, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Red bayesiana de 16 ensayos con 7.234 pacientes (Li y cols., 2024). Respuesta: mejora de al '
                 'menos el 50 % en la MADRS; remisión: MADRS de 12 o menos (o de 10 o menos).', w, size=11.2, lead=15.4, color=INK)
        rows = [('Cariprazina', 'respuesta y remisión', ''),
                ('Lumateperona', 'respuesta', 'somnolencia; menos aumento de peso del 7 % que el placebo'),
                ('Lurasidona', 'respuesta y remisión', ''),
                ('Olanzapina', 'respuesta y remisión', 'menos abandonos por cualquier causa; somnolencia; colesterol y '
                 'triglicéridos'),
                ('Quetiapina', 'respuesta y remisión', 'más abandonos por efectos adversos; somnolencia')]
        b += 14
        for name, eff, tol in rows:
            tmp.append(text(x, b, name, 'Roboto-Medium', 9.6, DEP))
            tmp.append(text(x + 104, b, eff, 'Roboto-Regular', 9.4, INK))
            if tol:
                b = para(tmp, x + 240, b, tol, w - 240, size=10.2, lead=13.4, color=GRAY) - 13.4
            b += 24
        b = para(tmp, x, b + 4, 'Todas superaron al placebo en la respuesta; la lumateperona no lo hizo en la remisión.', w,
                 size=11.0, lead=15.0, color=INK)
        return b
    tr = _boxed(it, R[0], t0, R[1], 'Depresión bipolar: cinco antipsicóticos (P560)', DEP, right)
    card_row(it, [
        dict(title='Qué mide una red', pill='I', body=[
            'Ordena fármacos que casi nunca se compararon directamente, a través del placebo común. El orden depende de la '
            'duración, la población y la definición de respuesta de cada ensayo.']),
        dict(title='Mixtos aparte', pill='F · P558', body=[
            'La WFSBP de 2018 revisó por separado los episodios mixtos: la mejor evidencia antimaníaca fue para la olanzapina, '
            'y la de los síntomas depresivos fue mucho más limitada.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Las dos redes son de fase aguda (en la manía, 3,96 semanas de media). No informan sobre la prevención, que se '
            'trata en las láminas de mantenimiento.'])],
        max(tl, tr) + 12, X3, where='nma69', bsize=12.0, lead=16.8)
    return it


# ================================================================== RESISTENCIA · CINP 2020 y añadidos
def trbd69(n, part):
    it = new_page('Resistencia: definición CINP de 2020 y fármacos añadidos', 'PARTE %s  ·  RESISTENCIA · AÑADIDOS' % part,
                  tag_ok(f'F · P551 (2020) | E · P562 (2021), P563 (2021), P564 (2023) | relación con pp. {pg_old(158)}, '
                         f'{pg_old(159)} y {pg_new("guide69")}'), n)
    subtitle(it, 'La CINP fijó en 2020 criterios operativos de resistencia por fase; los fármacos añadidos con datos en la '
                 'depresión resistente tienen evidencia de calidad baja.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Revisión PRISMA con MEDLINE hasta el 22 de abril de 2018 sobre cuatro preguntas: la '
                 'definición de resistencia, sus correlatos clínicos, sus correlatos neurobiológicos y los tratamientos con '
                 'evidencia. Resultado: criterios de resistencia para todas las fases y guías separadas para la manía aguda, la '
                 'depresión aguda y el mantenimiento resistentes.', w, size=11.2, lead=15.4, color=INK)
        b = para(tmp, x, b + 10, 'Los autores la presentan como la primera guía específica de la resistencia bipolar y reconocen '
                 'que definirla es difícil por la complejidad del cuadro, del curso y de las opciones de tratamiento.', w,
                 size=11.0, lead=15.0, color=GRAY)
        tmp.append(line_top(x, b + 10, x + w, b + 10, stroke=LINE, lw=0.6))
        tmp.append(text(x, b + 34, 'Psicoestimulantes añadidos en la depresión resistente (P562, 2021)', 'Roboto-Medium', 10.0, NAVY))
        b = para(tmp, x, b + 54, 'Seis ensayos de modafinilo, armodafinilo y lisdexanfetamina, 813 frente a 815 pacientes. RR '
                 'frente a placebo:', w, size=11.0, lead=15.0, color=INK)
        y = logdots(tmp, x, 560, b + 22, [('Remisión · NNT 16', 1.37, GREEN, '1,37 (1,06–1,77)'),
                                          ('Abandonos', 1.04, GRAY, '1,04'),
                                          ('Efectos adversos · NND 62', 1.30, RED, '1,30')],
                    0.7, 2.0, (0.7, 1.0, 1.5, 2.0), 190, pitch=30, lsize=10.2)
        return para(tmp, x, y + 26, 'Sin efecto sobre el viraje ni sobre la suicidalidad.', w, size=10.4, lead=14.0, color=GRAY)
    tl = _boxed(it, L[0], t0, L[1], 'Definición y guía de la CINP (P551, 2020)', OCHRE, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Fármacos reutilizados (P563, 2021)', w, size=10.0, lead=13, color=NAVY, font='Roboto-Medium')
        b = para(tmp, x, b + 4, 'Metarrevisión de nueve metaanálisis de ensayos con placebo sobre doce fármacos añadidos. En la '
                 'manía superaron al placebo el alopurinol y el tamoxifeno, con calidad baja y muy baja. En la depresión, el '
                 'modafinilo o armodafinilo y el pramipexol, con calidad baja. La evidencia del celecoxib y de la '
                 'N-acetilcisteína fue limitada.', w, size=11.0, lead=15.0, color=INK)
        tmp.append(line_top(x, b + 10, x + w, b + 10, stroke=LINE, lw=0.6))
        b = para(tmp, x, b + 34, 'Pramipexol en la práctica real (P564, 2023)', w, size=10.0, lead=13, color=NAVY,
                 font='Roboto-Medium')
        b = para(tmp, x, b + 4, 'Ocho estudios observacionales con 281 pacientes con depresión resistente, el 39,5 % bipolares; '
                 'seguimiento medio de 27,3 semanas. Respuesta agrupada:', w, size=11.0, lead=15.0, color=INK)
        b = bars(tmp, x, b + 24, [('Pramipexol añadido', 62.5, DEP, '62,5 %')], 100, w, 150, pitch=26, lsize=9.6, h=11)
        return para(tmp, x, b + 2, 'Sin grupo control y con unipolares y bipolares mezclados: la cifra describe la serie, no '
                    'demuestra eficacia.', w, size=10.4, lead=14.0, color=GRAY)
    tr = _boxed(it, R[0], t0, R[1], 'Otros añadidos: metarrevisión y serie real', DEP, right)
    card_row(it, [
        dict(title='Una definición por fase', pill='F · P551', body=[
            'Los criterios se definen por fase: la manía aguda, la depresión aguda y el mantenimiento tienen criterios y '
            'guías separados, no una definición única.']),
        dict(title='Calidad de la evidencia', pill='E · P562, P563', body=[
            'Los añadidos con señal en la depresión resistente (modafinilo, armodafinilo, pramipexol) se apoyan en pocos '
            'ensayos y en evidencia de calidad baja.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'La combinación y la clozapina, ya tratadas en la p. %s, siguen siendo la referencia; estos datos se añaden como '
            'evidencia secundaria.' % pg_old(159)])],
        max(tl, tr) + 12, X3, where='trbd69', bsize=12.0, lead=16.8)
    return it


# ================================================================== LITEMIA · dosis-respuesta por polaridad
def lidose(n, part):
    it = new_page('Litemia y prevención: depresión frente a manía (2022)', 'PARTE %s  ·  LITIO · LITEMIA' % part,
                  tag_ok(f'E · P561 (2022) | F · P557 (2013) | relación con pp. {pg_new("lithhist")}, {pg_new("lithfile")} y '
                         f'{pg_new("limort")}'), n)
    subtitle(it, 'En seis ensayos, prevenir la depresión exigió litemias más altas que prevenir la manía: 1,13 frente a 0,60 '
                 'mmol/L para el mismo efecto.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Metaanálisis dosis-respuesta de seis ensayos aleatorizados con 975 pacientes (Hsu y colaboradores, '
                 '2022), con búsqueda hasta enero de 2021. Odds ratio de recurrencia según la litemia:', w, size=11.2, lead=15.4,
                 color=INK)
        y = logdots(tmp, x, 560, b + 26, [('Cualquier episodio · 0,60 mmol/L', 0.50, GRAY, '0,50'),
                                          ('Cualquier episodio · 1,20 mmol/L', 0.15, GRAY, '0,15'),
                                          ('Depresión · 0,60 mmol/L', 0.83, DEP, '0,83'),
                                          ('Depresión · 1,20 mmol/L', 0.39, DEP, '0,39'),
                                          ('Manía · 0,60 mmol/L', 0.44, MAN, '0,44'),
                                          ('Manía · 1,20 mmol/L', 0.30, MAN, '0,30')],
                    0.1, 1.5, (0.1, 0.25, 0.5, 1.0, 1.5), 220, pitch=30, lsize=10.2)
        return para(tmp, x, y + 26, 'Modelo de efectos aleatorios con splines cúbicos restringidos (registro PROSPERO '
                    'CRD42021235812).', w, size=10.4, lead=14.0, color=GRAY)
    tl = _boxed(it, L[0], t0, L[1], 'Seis ensayos, 975 pacientes (P561)', TEAL, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Litemia necesaria para reducir el riesgo de recurrencia al 56 %:', w, size=11.2, lead=15.4,
                 color=INK)
        b = bars(tmp, x, b + 24, [('Prevenir la manía', 0.60, MAN, '0,60 mmol/L'),
                                  ('Prevenir la depresión', 1.13, DEP, '1,13 mmol/L')], 1.3, w, 160, pitch=28, lsize=9.8,
                 h=12, suffix='')
        b = para(tmp, x, b + 8, 'La curva de la manía baja pronto y luego apenas cambia; la de la depresión cae poco hasta 0,60 '
                 'mmol/L y deprisa hasta 1,20. Es una relación entre ensayos, no un estudio de titulación dentro del mismo '
                 'paciente.', w, size=11.0, lead=15.0, color=INK)
        tmp.append(line_top(x, b + 10, x + w, b + 10, stroke=LINE, lw=0.6))
        return para(tmp, x, b + 32, 'La WFSBP de 2013 (P557) ya señalaba que el litio tiene la base de evidencia más amplia en '
                    'el largo plazo y que la prevención de la depresión es la parte menos resuelta; este metaanálisis sugiere que '
                    'parte de esa diferencia puede depender de la litemia alcanzada.', w, size=11.0, lead=15.0, color=INK)
    tr = _boxed(it, R[0], t0, R[1], 'Umbral distinto para cada polo', NAVY, right)
    card_row(it, [
        dict(title='Seis ensayos, pocos niveles', pill='E · P561', body=[
            'Las cifras salen de un modelo de splines sobre seis ensayos; son estimaciones de la curva, no resultados '
            'observados en cada nivel de litemia.']),
        dict(title='Seguridad', pill='I', body=[
            'Una litemia más alta aumenta la carga renal, tiroidea y de efectos adversos; la ficha técnica y la función renal '
            'marcan el límite (pp. %s y %s).' % (pg_new('lithfile'), pg_new('limort'))]),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Dato para orientar la litemia según el polo que predomina en cada paciente; no fija una cifra única para todos.'])],
        max(tl, tr) + 12, X3, where='lidose', bsize=12.0, lead=16.8)
    return it


# ================================================================== ISBD · nomenclatura, mixtos y precursores
def isbdtf(n, part):
    it = new_page('Consensos de la ISBD: curso, estados mixtos y precursores', 'PARTE %s  ·  RIESGO · ISBD' % part,
                  tag_ok(f'E · consenso P566 (2009) | E · P565 (2013), P567 (2019) | relación con pp. {pg_old(84)}, '
                         f'{pg_new("mixgen")} y {pg_old(82)}'), n)
    subtitle(it, 'Tres grupos de trabajo de la ISBD: nueve términos para describir el curso, criterios de lo mixto y siete '
                 'precursores cuyo valor predictivo sigue sin conocerse.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Panel internacional (Tohen y cols., 2009) que propone definiciones operativas de nueve '
                 'términos:', w, size=11.2, lead=15.4, color=INK)
        b = _chips(tmp, x, x + w, b + 14, ['respuesta', 'remisión', 'recuperación', 'recaída', 'recurrencia',
                                          'estado subsindrómico', 'polaridad predominante', 'viraje', 'desenlace funcional'],
                   PURPLE)
        return para(tmp, x, b + 6, 'Los autores advierten que la validez de los términos es limitada: son sobre todo opinión de '
                    'consenso y deben validarse en bases de datos existentes y en estudios futuros.', w, size=11.0, lead=15.0,
                    color=INK)
    tl = _boxed(it, L[0], t0, L[1], 'Nomenclatura del curso (P566, 2009)', PURPLE, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Revisión de la ISBD (Swann y cols., 2013) del concepto y de los análisis multivariantes de '
                 'síntomas en manías, depresiones y ambas.', w, size=11.2, lead=15.4, color=INK)
        b = para(tmp, x, b + 8, 'La estructura de lo mixto es paralela tanto si se parte de la manía como de la depresión. Lo '
                 'mixto se asocia a un curso muy recurrente, inicio precoz y más ansiedad, estrés y consumo de sustancias. Con esa '
                 'base propone criterios para investigación y clínica.', w, size=11.0, lead=15.0, color=INK)
        return para(tmp, x, b + 8, 'Las diferencias de curso aparecen ya con niveles modestos de síntomas del polo opuesto; el '
                    'concepto se mantiene estable con distintas definiciones y métodos.', w, size=11.0, lead=15.0, color=INK)
    tr = _boxed(it, R[0], t0, R[1], 'Estados mixtos (P565, 2013)', MAN, right)

    t2 = max(tl, tr) + 12

    def bottom(tmp):
        x, w = 68, 1055
        b = para(tmp, x, t2 + 56, 'El grupo (Faedda y cols., 2019) evaluó por separado el riesgo familiar, la personalidad '
                 'premórbida y los estudios retrospectivos y prospectivos. Precursores clínicos identificados:', w, size=9.6,
                 lead=12.6, color=INK)
        b = _chips(tmp, x, x + w, b + 14, ['rasgos ciclotímicos', 'historia familiar de trastorno bipolar',
                                          'síntomas maníacos atenuados (retrospectivos)', 'hipomanía subumbral (prospectiva)',
                                          'depresión recurrente', 'ansiedad de pánico', 'rasgos psicóticos'], BLUE)
        return para(tmp, x, b + 6, 'El pródromo hipomaníaco suele durar lo bastante para permitir una identificación temprana, '
                    'pero el valor predictivo de cada factor sigue siendo en gran parte desconocido; los autores piden estudios '
                    'prospectivos controlados.', w, size=11.0, lead=15.0, color=INK)
    t3 = _boxed(it, 50, t2, 1141, 'Precursores y pródromos (P567, 2019)', BLUE, bottom)
    card_row(it, [
        dict(title='Un vocabulario común', pill='E · P566', body=[
            'Respuesta, remisión, recuperación, recaída y recurrencia se usan en los ensayos con definiciones distintas; la '
            'propuesta de 2009 busca hacer comparables los desenlaces.']),
        dict(title='Lo mixto como dimensión', pill='E · P565', body=[
            'Si las diferencias de curso aparecen con pocos síntomas del polo opuesto, un umbral alto deja fuera casos con el '
            'mismo pronóstico (definiciones en la p. %s).' % pg_new('mixgen')]),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Los tres documentos son consensos: ordenan la evidencia y proponen términos, pero ninguno valida por sí mismo un '
            'predictor ni un criterio. El estadiaje de la ISBD está en la p. %s.' % pg_old(84)])],
        t3 + 12, X3, where='isbdtf', bsize=12.0, lead=16.8)
    return it


# ================================================================== MARCADORES · conversión, cribado, suicidio y cognición
def convmark(n, part):
    it = new_page('Conversión, cribado, suicidio y cognición: cuatro metaanálisis', 'PARTE %s  ·  CURSO · MARCADORES' % part,
                  tag_ok(f'E · P568 (2017), P569 (2015), P570 (2024), P571 (2009) | relación con pp. {pg_old(66)}, '
                         f'{pg_new("convyouth")} y {pg_old(44)}'), n)
    subtitle(it, 'La conversión a bipolar se concentra en los primeros años; ningún predictor es constante, y el bipolar II no '
                 'tiene menos suicidio consumado que el I.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Conversión de unipolar a bipolar (Kessing y colaboradores, 2017): 31 estudios hasta octubre de 2016, '
                 '11 con análisis de supervivencia. Tasa anual:', w, size=11.2, lead=15.4, color=INK)
        b = bars(tmp, x, b + 24, [('Primer año', 3.9, BLUE, '3,9 %'), ('Años 1–2', 3.1, BLUE, '3,1 %'),
                                  ('Años 2–5', 1.0, BLUE, '1,0 %'), ('Años 5–10', 0.8, BLUE, '0,8 %')], 4.5, w, 120,
                 pitch=24, lsize=9.6, h=11)
        b = para(tmp, x, b + 4, 'De ocho predictores evaluados (sexo, edad de inicio, número de episodios, resistencia a '
                 'antidepresivos, historia familiar, depresión psicótica, crónica y gravedad), ninguno se confirmó de forma '
                 'constante (P568).', w, size=11.0, lead=15.0, color=INK)
        tmp.append(line_top(x, b + 10, x + w, b + 10, stroke=LINE, lw=0.6))
        return para(tmp, x, b + 32, 'Suicidio consumado, bipolar II frente a I (Dev y colaboradores, 2024): ocho estudios hasta junio '
                    'de 2023; OR agrupada 1,00 (0,75–1,34). Pocos estudios y heterogéneos (P570).', w, size=11.0, lead=15.0,
                    color=INK)
    tl = _boxed(it, L[0], t0, L[1], 'Conversión y suicidio (P568, P570)', BLUE, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Cribado (Carvalho y colaboradores, 2015): 53 estudios, 21.542 personas. Sensibilidad y especificidad '
                 'en servicios de salud mental, con el punto de corte recomendado:', w, size=11.2, lead=15.4, color=INK)
        b += 16
        for name, s, e in [('HCL-32', '81 %', '67 %'), ('MDQ', '66 %', '79 %'), ('BSDS', '69 %', '86 %')]:
            tmp.append(text(x, b, name, 'Roboto-Medium', 9.8, NAVY))
            tmp.append(text(x + 90, b, 'sensibilidad ' + s, 'Roboto-Regular', 9.6, INK))
            tmp.append(text(x + 250, b, 'especificidad ' + e, 'Roboto-Regular', 9.6, INK))
            b += 20
        b = para(tmp, x, b + 4, 'El HCL-32 detectó mejor el bipolar II que el MDQ (p = 0,018). En atención primaria o población '
                 'general, el MDQ con corte 7 tuvo sensibilidad del 43 % y especificidad del 95 % (P569).', w, size=9.4,
                 lead=12.4, color=INK)
        tmp.append(line_top(x, b + 10, x + w, b + 10, stroke=LINE, lw=0.6))
        return para(tmp, x, b + 32, 'Cognición en eutimia (Bora y colaboradores, 2009): 45 estudios de pacientes (1.423) y 17 de '
                    'familiares de primer grado (443). Inhibición de respuesta, cambio de set, función ejecutiva, memoria verbal y '
                    'atención sostenida alteradas en ambos grupos; velocidad de procesamiento, memoria visual y fluidez verbal, '
                    'solo en pacientes. La medicación contribuyó al enlentecimiento; el inicio precoz se asoció a peor memoria '
                    'verbal (P571).', w, size=11.0, lead=15.0, color=INK)
    tr = _boxed(it, R[0], t0, R[1], 'Cribado y cognición (P569, P571)', NAVY, right)
    card_row(it, [
        dict(title='El tiempo importa', pill='E · P568', body=[
            'La conversión anual cae del 3,9 % al 0,8 % en diez años; un diagnóstico unipolar estable varios años es menos '
            'probable que cambie.']),
        dict(title='Cribar no es diagnosticar', pill='E · P569', body=[
            'En atención primaria, el MDQ deja escapar más de la mitad de los casos; un cribado negativo no descarta el '
            'trastorno.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'La inhibición de respuesta, presente en pacientes y familiares, es el candidato a endofenotipo cognitivo más '
            'sólido de esta revisión.'])],
        max(tl, tr) + 12, X3, where='convmark', bsize=12.0, lead=16.8)
    return it


for _f in (guide69, nma69, trbd69, lidose, isbdtf, convmark):
    _f.nofix = True

PLACE = [
    ('11', 'guidecomp', guide69),
    ('12', 'fk_dep', nma69),
    ('16', 159, trbd69),
    ('14', 'lithhist', lidose),
    ('7', 'stagefindings', isbdtf),
    ('6', 'convyouth', convmark),
]
