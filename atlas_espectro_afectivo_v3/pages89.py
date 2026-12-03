"""Atlas v4.0 · lote 67 · tiras de lectura en las láminas de curso 01–18 y 27 (capítulos 6, 8, 9, 12 y 16).

Extiende el mecanismo del lote 66 (pages88): franja inferior de 40–60 palabras con la lectura clínica (I), redactada con los datos ya
impresos en cada lámina, los criterios DSM-5-TR del atlas (N4, N6) y claves verificadas (P38, P41, P53, P55, P88, P92, P94, P98,
P99; resúmenes revisados en PubMed el 3-dic-2026). En la lámina 07 (doce meses) la fila de notas se retira y su contenido pasa a la franja; la lámina 11,
de cronología de atribución, recibe la lectura dentro de su recuadro derecho."""
from layout31 import text, sw, wrap
from layout31 import NAVY, INK
import pages88 as P88

PG = None


def _drop_row(items, n):
    """Lámina 07: retira la fila de notas (chips «≥4 episodios / 12 meses» y «No son cambios horarios»), cuyo contenido pasa a la
    franja de lectura; la etiqueta MESES y su flecha se conservan."""
    lab = [x for x in items if x['k'] == 'text' and x['text'].startswith('MESES')]
    assert len(lab) == 1, (n, len(lab))
    y0 = lab[0]['y']
    lo, hi = y0 - 14, y0 + 14
    keep, gone = [], 0
    for x in items:
        drop = False
        if x['k'] == 'text':
            drop = lo <= x['y'] <= hi and x['x'] < 700
        elif x.get('ops'):
            ys = [o[2] for o in x['ops'] if o[0] in ('m', 'l')] + [v for o in x['ops'] if o[0] == 'c' for v in (o[2], o[4], o[6])]
            xs = [o[1] for o in x['ops'] if o[0] in ('m', 'l')]
            drop = bool(ys) and lo - 6 <= min(ys) and max(ys) <= hi + 6 and max(xs) < 700
        if drop:
            gone += 1
        else:
            keep.append(x)
    assert gone >= 5, (n, gone)
    items[:] = keep


def _strip_rc(items, n, body):
    _drop_row(items, n)
    lab = [x for x in items if x['k'] == 'text' and x['text'].startswith('MESES')][0]
    lab['text'] = 'TIEMPO RELATIVO'   # marcador temporal para reutilizar la franja; se restaura abajo
    P88._strip(items, n, body)
    lab['text'] = 'MESES 01–12'
    lab['x'] = 1108 - sw(lab['text'], lab['font'], lab['size'])


def _box154(items, n, body):
    """Lámina 11: lectura dentro del recuadro «F / I · Separar síndrome y causa», bajo su texto."""
    x1, t0, w, size, lead = 625.0, 562.0, 500.0, 9.2, 11.6
    head = 'Lectura clínica (I).'
    items.append(text(x1, t0, head, 'Roboto-Bold', size, NAVY))
    hw = sw(head + ' ', 'Roboto-Bold', size)
    words = body.split()
    first = []
    while words and sw(' '.join(first + [words[0]]), 'Roboto-Regular', size) <= w - hw:
        first.append(words.pop(0))
    items.append(text(x1 + hw, t0, ' '.join(first), 'Roboto-Regular', size, INK))
    rest = wrap(' '.join(words), 'Roboto-Regular', size, w) if words else []
    assert len(rest) <= 3, (n, len(rest))
    for j, ln in enumerate(rest):
        items.append(text(x1, t0 + (j + 1) * lead, ln, 'Roboto-Regular', size, INK))


TEXTS = {
    'Curso 01 · Episodio depresivo único': lambda: (
        'Un solo episodio no define todavía un curso: el diagnóstico se revisa con cada episodio nuevo. La lectura busca dos cosas: si queda '
        'síntoma residual (panel inferior), porque la remisión completa es el objetivo, y si hubo elevaciones del ánimo previas no '
        'reconocidas, que se exploran con informantes. La reclasificación tras una hipomanía se ilustra en el curso 12.'),
    'Curso 02 · Depresión recurrente': lambda: (
        'Para hablar de recurrencia deben mediar al menos dos meses consecutivos sin criterios de episodio (N4). Cada nueva recurrencia obliga '
        'a repetir la búsqueda de hipomanías anteriores, que el paciente rara vez refiere de forma espontánea y que conviene contrastar con '
        'un informante; si aparece una hipomanía observada, el curso se reclasifica (curso 12).'),
    'Curso 03 · Depresión persistente': lambda: (
        'El curso persistente es la línea de base; las exacerbaciones que cumplen criterios de episodio mayor se recogen con los '
        'especificadores del trastorno depresivo persistente (N4). Separar lo crónico de lo episódico cambia el objetivo: en la exacerbación, '
        'la remisión del episodio; en la base, el funcionamiento y el síntoma residual. Ninguna elevación del ánimo forma parte de este curso.'),
    'Curso 04 · Ciclotimia DSM': lambda: (
        'Ninguna oscilación cruza los umbrales dibujados, y esa es la condición: si en algún momento se cumplen criterios de hipomanía, manía '
        'o depresión mayor, el diagnóstico deja de ser ciclotimia (N6). Lo que se documenta es la duración (dos años o más en adultos), la '
        'proporción de tiempo sintomático y la ausencia de intervalos libres de más de dos meses.'),
    'Curso 05 · Bipolar II': lambda: (
        'La hipomanía cruza su umbral sin psicosis ni deterioro marcado; si aparece cualquiera de los dos, el episodio es maníaco y el '
        'diagnóstico pasa a bipolar I. El peso del curso está en las depresiones, que ocupan la mayor parte del tiempo sintomático en el '
        'seguimiento longitudinal (P01); por eso la hipomanía, breve y egosintónica, se pregunta también a un informante.'),
    'Curso 06 · Bipolar I': lambda: (
        'Basta una manía para el diagnóstico. La psicosis, cuando aparece dentro del episodio maníaco, no cambia el diagnóstico; la caída del '
        'funcionamiento, la hospitalización o los síntomas psicóticos separan la manía de la hipomanía. Aunque no se exigen, los síntomas '
        'depresivos suelen ocupar en el seguimiento más semanas que los maníacos (P01).'),
    'Curso 07 · Ciclación rápida': lambda: (
        'Es un especificador del curso, no un diagnóstico: cuatro o más episodios en doce meses, separados por remisión o por cambio de '
        'polaridad. Las oscilaciones de horas o días no cuentan como episodios. Antes de aceptarlo se revisan antidepresivos, función tiroidea '
        'y sustancias. Evidencia y tratamiento de la ciclación rápida: p. %d.' % PG('rapidcyc')),
    'Curso 08 · Mixticidad predominante': lambda: (
        'La coocurrencia de síntomas de ambos polos es un rasgo fenomenológico; el especificador «con características mixtas» exige al menos '
        'tres síntomas del polo contrario durante la mayoría de los días del episodio (N4). Sin ese umbral, la mixticidad se describe pero no '
        'se codifica. Frecuencia y modelos de la mixticidad: p. %d.' % PG('mixedrates')),
    'Curso 09 · Dimensión psicótica episódica': lambda: (
        'La psicosis se fecha respecto del episodio. Si solo aparece durante episodios afectivos, el curso sigue siendo afectivo; si persiste '
        'dos semanas o más sin episodio afectivo mayor, se plantea el trastorno esquizoafectivo (N4). La franja con interrogante señala ese '
        'punto de la entrevista. La congruencia con el estado de ánimo se anota aparte.'),
    'Curso 10 · Pródromo y recaída maníaca': lambda: (
        'El sueño es el primer signo dibujado y la manía llega después (P53). Enseñar al paciente a reconocer sus signos precoces y a pedir '
        'ayuda alargó el tiempo hasta la primera recaída maníaca y redujo un 30 % las recaídas maníacas en 18 meses, sin efecto sobre las '
        'depresivas (Perry 1999, P55). La trayectoria discontinua ilustra ese pródromo detenido.'),
    'Curso 11 · Exposición, síntomas y reevaluación': lambda: (
        'La cronología se reconstruye con fechas, no con impresiones: inicio y fin de cada exposición, dosis, vía y episodios previos libres '
        'de sustancia. Si el síndrome remite al cesar la exposición, gana peso el trastorno inducido; si la precede o persiste, el primario.'),
    'Curso 12 · Reclasificación tras hipomanía observada': lambda: (
        'La hipomanía observada reordena el curso entero: los episodios previos se leen en adelante como depresiones bipolares si se cumplen '
        'criterios y no hay otra causa. Cambia el plan terapéutico: en el registro sueco, el antidepresivo en monoterapia se asoció a más '
        'manía (P38; curso 13). La hipomanía se documenta con fechas e informantes.'),
    'Curso 13 · Activación asociada al tratamiento': lambda: (
        'La distinción es de umbral y de tiempo: la activación que cede al retirar el antidepresivo no basta; el síndrome completo que persiste '
        'más allá de su efecto fisiológico cuenta para el diagnóstico (N4). En el registro sueco, el riesgo de manía aumentó con el '
        'antidepresivo en monoterapia (HR 2,83) y no con un eutimizante asociado (HR 0,79; P38).'),
    'Curso 14 · Periparto': lambda: (
        'En el metaanálisis de Wesseloo (P41), el 35 % de las mujeres de alto riesgo recayeron en el posparto; con trastorno bipolar, el 66 % '
        'de las que no tomaron profilaxis durante el embarazo y el 23 % de las que la mantuvieron. La psicosis posparto es una urgencia; el '
        'plan se pacta antes del parto (P40).'),
    'Curso 15 · Inicio en la adolescencia: manía mixta y ciclación': lambda: (
        'La viñeta reproduce el perfil del estudio TEAM (P92), en niños y adolescentes con TB I: manía mixta con psicosis y ciclación diaria '
        'en casi todos. La risperidona casi duplicó la respuesta del litio, a costa del aumento de peso que dibuja el panel inferior; el peso '
        'y el perfil metabólico se vigilan desde el inicio.'),
    'Curso 16 · Manía de inicio tardío tratada con litio': lambda: (
        'En GERI-BD (P94), litio y divalproato tuvieron respuestas parecidas a las 9 semanas, con litemias objetivo de 0,80–0,99 mEq/L y más '
        'temblor con litio; solo ese tramo tiene base empírica. En la edad avanzada, la función renal, las interacciones y la neurotoxicidad '
        'condicionan la litemia. Monografía del litio: pp. %d–%d.' % (PG('lithtime'), PG('lithfile'))),
    'Curso 17 · Mantenimiento con litio: antes y después': lambda: (
        'Tras el inicio del litio desaparecen las manías y persiste una depresión subumbral, coherente con una protección mayor frente al '
        'polo maníaco (RR 0,52) que frente al depresivo (RR 0,78) en el metaanálisis de Severus (P88). Esa depresión residual se trata sin '
        'darla por fracaso del litio. Monografía del litio: pp. %d–%d.' % (PG('lithtime'), PG('lithfile'))),
    'Curso 18 · Lamotrigina: titulación y prevención depresiva': lambda: (
        'La titulación lenta, exigida por el riesgo de exantema grave, deja unas seis semanas sin dosis eficaz: no es una opción de acción '
        'rápida. En el mantenimiento espacia las depresiones, pero protege menos que el litio frente a la manía (RR 2,13 frente a litio). '
        'Monografía de la lamotrigina: pp. %d–%d.' % (PG('lamotime'), PG('lamofile'))),
    'Curso 27 · Ciclación rápida y resistencia: de la combinación a la clozapina': lambda: (
        'La resistencia se define antes de cambiar de estrategia: sin remisión sostenida de 8 semanas tras dos ensayos adecuados (P98). La '
        'carga farmacológica crece con cada combinación; la clozapina queda como opción con evidencia limitada a series y estudios abiertos '
        '(P99) y con controles hematológicos obligatorios. Monografía de la clozapina: pp. %d–%d.' % (PG('cloztime'), PG('clozfile'))),
}


def _mk(title, f):
    def add(items, n):
        if title.startswith('Curso 07'):
            _strip_rc(items, n, f())
        elif title.startswith('Curso 11'):
            _box154(items, n, f())
        else:
            P88._strip(items, n, f())
    return add


HOOKS = {t: _mk(t, f) for t, f in TEXTS.items()}
