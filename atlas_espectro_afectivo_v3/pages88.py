"""Atlas v4.0 · lote 66 · capítulo 15: tiras de lectura en las ocho láminas de curso farmacológico (cursos 19–26).

Plan, sección 7: las láminas de curso están llenas de gráfico; se añade solo una franja inferior de 40–60 palabras con la lectura
clínica y la remisión a la monografía. La franja usa los datos ya impresos en cada lámina (dosieres D01–D10) y claves verificadas
del atlas (P91, P201, P300). La etiqueta «TIEMPO RELATIVO» sube a la altura de las marcas de dosis para dejar sitio. Es lectura (I),
no prescripción."""
from pages41 import GREEN  # noqa: F401
from layout31 import text, rect_top, sw, wrap
from layout31 import NAVY, INK, GRAY, OCHRE

PG = None


def _strip(items, n, body):
    lab = [x for x in items if x['k'] == 'text' and x['text'].startswith('TIEMPO RELATIVO')]
    assert len(lab) == 1, (n, len(lab))
    t = lab[0]
    arr = [x for x in items if x['k'] == 'text' and x['text'] == '→' and abs(x['y'] - t['y']) < 3]
    assert len(arr) == 1, (n, len(arr))
    t['x'] = 1108 - sw(t['text'], t['font'], t['size'])
    t['y'] = 842 - 703.0
    arr[0]['x'], arr[0]['y'] = 1112, 842 - 703.5
    t0, size, lead = 721.0, 9.2, 11.6
    head = 'Lectura clínica (I).'
    items.append(rect_top(50, t0 - 11, 53, t0 + 3 * lead + 2, 1, fill=OCHRE))
    x1, w = 62, 1123 - 62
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


def _mk(body_fn):
    def add(items, n):
        _strip(items, n, body_fn())
    return add


TEXTS = {
    'Curso 19 · Quetiapina: depresión aguda y continuación': lambda: (
        'Es una de las opciones con autorización en España para la depresión del TB I y del TB II (CIMA). La continuación protegió sobre todo '
        'frente a la recaída depresiva; la protección antimaníaca no alcanzó significación. La sedación inicial y el aumento de peso lento '
        'orientan la vigilancia. Monografía de la quetiapina: pp. %d–%d.' % (PG('quettime'), PG('quetfile'))),
    'Curso 20 · Litio en depresión bipolar aguda: efecto incierto': lambda: (
        'En EMBOLDEN I el litio no separó del placebo, con una litemia media de 0,61 mEq/L. CANMAT/ISBD lo mantiene en primera línea por el '
        'conjunto de fases (P91) y la BAP califica de decepcionante su eficacia aguda (P300); el termómetro de la p. %d ordena esa discrepancia. '
        'Monografía del litio: pp. %d–%d.' % (PG('thermoguide'), PG('lithtime'), PG('lithfile'))),
    'Curso 21 · Aripiprazol: manía aguda y mantenimiento antimaníaco': lambda: (
        'La prevención demostrada es antimaníaca (HR 0,35); la depresiva no fue significativa. Una depresión intercurrente durante el '
        'mantenimiento señala, por tanto, el límite conocido de su espectro preventivo y no un fallo inesperado. La acatisia se vigila al inicio. '
        'Monografía del aripiprazol: pp. %d–%d.' % (PG('aritime'), PG('arifile'))),
    'Curso 22 · Olanzapina-fluoxetina en depresión bipolar I': lambda: (
        'En ocho semanas casi duplicó la respuesta del placebo sin más manía emergente (Tohen 2003). No tiene ficha en España, la duración de la '
        'continuación sigue sin definir y el aumento de peso sostenido pesa en la elección. Monografía de la olanzapina y la combinación: '
        'pp. %d–%d.' % (PG('oftime'), PG('offile'))),
    'Curso 23 · Cariprazina: respuesta depresiva sin prevención demostrada': lambda: (
        'Respuesta depresiva aguda con 1,5 mg/d; en la continuación (MD-25) no hubo superioridad, de modo que una recaída no contradice el '
        'ensayo. La actualización de 2023 la sube a primera línea en la depresión TB I (P201). Fuera de ficha en España; la acatisia se vigila. '
        'Monografía de la cariprazina: p. %d.' % PG('cari')),
    'Curso 24 · Risperidona de acción prolongada: prevención por polo': lambda: (
        'El inyectable previno las recurrencias con elevación del ánimo y no las depresivas (Quiroz 2010). La viñeta ilustra la manía recurrente '
        'con mala adherencia oral, con cobertura oral durante la latencia de liberación de unas tres semanas. En España no tiene indicación '
        'bipolar. Monografía de la risperidona: pp. %d–%d.' % (PG('rsptime'), PG('rspfile'))),
    'Curso 25 · Carbamazepina: autoinducción y exposición': lambda: (
        'La autoinducción acorta la semivida en las primeras semanas: la exposición cae aunque la dosis no cambie, y cae más con otros '
        'inductores. Una reactivación en ese periodo obliga a revisar la cinética y las interacciones antes de concluir que el fármaco no es '
        'eficaz. Monografía de la carbamazepina: pp. %d–%d.' % (PG('cbztime'), PG('cbzfile'))),
    'Curso 26 · Litio e interacción: ascenso de la litemia': lambda: (
        'En la viñeta, la toxicidad llega por un cambio externo (una tiazida, un IECA o ARA-II, un AINE o la deshidratación) en un paciente '
        'estable. Ante vómitos, temblor grosero, ataxia o confusión, se suspende el litio y se mide la litemia con urgencia. '
        'Monografía del litio: pp. %d–%d.' % (PG('lithtime'), PG('lithfile'))),
}

HOOKS = {t: _mk(f) for t, f in TEXTS.items()}
