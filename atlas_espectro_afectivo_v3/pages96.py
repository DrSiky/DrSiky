"""Atlas v4.1 · lote 73 · página de glosario y guía de lectura de una lámina, y portada clara (prueba para lectores de tinta electrónica).

- gloss(n, part): siglas y escalas del atlas (pastillas de tipo F/E/I/H/G, niveles E1–E7, claves P/N/L/D, marcas [Ø]/[∆], columna
  «Estado») y cómo se lee y se referencia una lámina. Va antes de la portada del capítulo 1; no añade datos.
- light_cover(items): la portada original con el mismo texto, en colores claros y con trazos de contorno, para tinta electrónica.
"""
import copy

from pages41 import panel, subtitle, para, chip, GREEN
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, BG

E_NOTE = ('La pastilla E sin número es un tipo de afirmación (hallazgo empírico); E1–E7, siempre con número, es el nivel de '
          'evidencia. Véase el glosario de la p. 4.')


def _rows(it, x0, x1, t, rows, kw=74, size=10.4, lead=14.2, kcol=NAVY, kfont='Roboto-Bold', gap=6):
    for k, body in rows:
        it.append(text(x0, t + 13, k, kfont, size, kcol))
        t = para(it, x0 + kw, t + 13, body, x1 - x0 - kw, size=size, lead=lead) - 13 + gap
    return t


def gloss(n, part):
    it = new_page('Guía de lectura · Siglas, escalas y cómo se lee una lámina', 'GLOSARIO Y LECTURA',
                  'I · glosario del atlas y guía de lectura de una lámina | no añade datos', n)
    subtitle(it, 'Lo que conviene saber antes de abrir cualquier capítulo: qué dice cada parte de una lámina, qué significan sus '
                 'letras y claves, y cómo remite a sus fuentes.')
    # ---------------------------------------------------------------- columna 1: anatomía de una lámina
    x0, x1 = 48, 404
    panel(it, x0, 140, x1, 786, 'Cómo se lee una lámina', NAVY)
    rows = [
        ('1', 'Cabecera. A la izquierda, la línea de pastillas: el tipo de cada afirmación (F, E, I, H, G) o su nivel de evidencia '
              '(E1–E7), las claves de sus fuentes y, al final, «relación con pp. …», las láminas vecinas del mismo tema. A la '
              'derecha, el capítulo y el tema.'),
        ('2', 'Título y entradilla. La entradilla, bajo el título, da la idea principal en una o dos frases. Es lo que recoge la '
              'síntesis ampliada de cada capítulo.'),
        ('3', 'Ficha. Diseño, muestra, medidas y límites del estudio o de la propuesta, con su clave y su año.'),
        ('4', 'Tabla. Los resultados, con una columna «Estado» que asigna el atlas (véase la columna central).'),
        ('5', 'Tarjetas. Cada una lleva su pastilla y su clave: un dato, un límite o la relación con otras láminas. Las marcadas '
              'I son lectura del atlas, no de la fuente.'),
        ('6', 'Pie. Autor, modelo del atlas y fecha de corte; a la derecha, el número de página.'),
        ('7', 'Portadas y síntesis. Cada capítulo abre con una pregunta clínica, un mapa y tres ideas, y cierra con una síntesis '
              '(Establecido, Propuesta, Abierto, con su nivel E) y una síntesis ampliada lámina a lámina.'),
    ]
    t = _rows(it, x0 + 18, x1 - 16, 184, rows, kw=22, kcol=TEAL, gap=12)
    it.append(line_top(x0 + 18, t + 4, x1 - 16, t + 4, LINE, 0.8))
    it.append(text(x0 + 18, t + 28, 'Cómo se referencia', 'Roboto-Bold', 12.5, NAVY))
    rows = [
        ('(P860, 2023)', 'Clave de la fuente y año de publicación.'),
        ('E2 · P860', 'Nivel de evidencia y clave (en la línea de pastillas y en las síntesis).'),
        ('L13 (2007), tabla 2–1 (pág. 41)', 'Manual, con tabla y página del propio manual: «pág.».'),
        ('p. 162, pp. 35 y 36', 'Páginas de este atlas: «p.» y «pp.».'),
        ('P624–P638', 'Intervalo de claves consecutivas.'),
    ]
    tt = t + 36
    for k, body in rows:
        it.append(text(x0 + 18, tt + 13, k, 'Roboto-Medium', 10.2, INK))
        tt = para(it, x0 + 18, tt + 27, body, x1 - x0 - 34, size=10.0, lead=13.6) - 7
    # ---------------------------------------------------------------- columna 2: tipos, niveles, estado
    x0, x1 = 418, 774
    panel(it, x0, 140, x1, 786, 'Tipo, nivel y estado', TEAL)
    it.append(text(x0 + 18, 196, 'Pastillas de tipo (sin número)', 'Roboto-Bold', 12, NAVY))
    rows = [('F', 'criterio formal (DSM, CIE), con el alcance de cotejo declarado'),
            ('E', 'hallazgo empírico atribuido a su fuente'),
            ('I', 'interpretación clínica o síntesis editorial del atlas'),
            ('H', 'hipótesis o propuesta'),
            ('G', 'geometría editorial: formas sin escala ni datos')]
    t = _rows(it, x0 + 18, x1 - 16, 202, rows, kw=22, size=10.4)
    it.append(text(x0 + 18, t + 18, 'Niveles de evidencia (con número)', 'Roboto-Bold', 12, NAVY))
    levels = [('E1 · guía', NAVY), ('E2 · metaanálisis o RS', TEAL), ('E3 · ensayo', BLUE),
              ('E4 · cohorte, transversal o post hoc', GREEN), ('E5 · serie o abierto', OCHRE),
              ('E6 · experto o consenso', PURPLE), ('E7 · preclínico', GRAY)]
    t += 30
    for lab, col in levels:
        chip(it, x0 + 18, t + 13, lab, col, size=9.4)
        t += 21
    t = para(it, x0 + 18, t + 12, 'E7: datos en animales, in vitro o en tejido humano fuera del paciente. Una cifra tomada de un manual '
             'lleva el nivel del estudio que cita; el juicio del propio manual, E6.', x1 - x0 - 34, size=10.0, lead=13.6) + 6
    chip(it, x0 + 18, t + 13, 'Dos usos de la E', OCHRE, size=9.4)
    t = para(it, x0 + 18, t + 33, 'Sin número, E es un tipo de afirmación (hallazgo empírico). Con número, E1–E7 es un nivel de '
             'evidencia. Unas láminas usan el tipo; otras, y las síntesis, el nivel.', x1 - x0 - 34, size=10.0, lead=13.6) + 6
    it.append(text(x0 + 18, t + 18, 'Columna «Estado»', 'Roboto-Bold', 12, NAVY))
    st = [('Apoyada', 'lo sostienen datos concordantes'), ('Parcial', 'datos limitados, indirectos o de un solo estudio'),
          ('Sin probar', 'no se ha contrastado'), ('No apoyada', 'los datos van en contra'),
          ('Sin diferencias', 'no se halló diferencia'), ('Marco / Propuesta', 'esquema o idea sin contraste propio')]
    _rows(it, x0 + 18, x1 - 16, t + 24, st, kw=112, size=10.0, lead=13.6, kcol=INK, kfont='Roboto-Medium')
    # ---------------------------------------------------------------- columna 3: claves, marcas, siglas
    x0, x1 = 788, 1143
    panel(it, x0, 140, x1, 786, 'Claves, marcas y siglas', BLUE)
    rows = [('P###', 'artículo verificado en PubMed (bibliografía, al final del libro)'),
            ('N##', 'fuente normativa: DSM, CIE, guías oficiales (p. del método)'),
            ('L##', 'libro, capítulo o artículo sin registro en PubMed'),
            ('D##', 'ficha técnica o dosier del anexo (D01–D13)'),
            ('[Ø] [ø]', 'fuente no localizada'),
            ('[∆] [δ]', 'referencia no verificada'),
            ('(I)', 'frase que interpreta el atlas, no la fuente')]
    t = _rows(it, x0 + 18, x1 - 16, 184, rows, kw=64, size=10.2, lead=13.8)
    it.append(line_top(x0 + 18, t + 4, x1 - 16, t + 4, LINE, 0.8))
    it.append(text(x0 + 18, t + 28, 'Siglas frecuentes', 'Roboto-Bold', 12.5, NAVY))
    sig = [('TB', 'trastorno bipolar (TB I, TB II)'), ('ECA', 'ensayo controlado aleatorizado'),
           ('RS', 'revisión sistemática'), ('OR · RR · HR', 'odds ratio, riesgo relativo, hazard ratio'),
           ('IC 95 %', 'intervalo de confianza del 95 %'), ('NNT', 'número necesario a tratar'),
           ('TEC', 'terapia electroconvulsiva'), ('ISRS', 'inhibidor selectivo de la recaptación de serotonina'),
           ('MADRS · YMRS', 'escalas de depresión y de manía'), ('MDQ · HCL-32', 'cuestionarios de cribado de hipomanía'),
           ('CANMAT/ISBD', 'guía de 2018 (P91), actualizada en 2023 (P201)'), ('NICE · BAP', 'guías británicas'),
           ('RANZCP', 'guía australiana y neozelandesa'), ('FDA · CIMA', 'agencias de EE. UU. y España')]
    _rows(it, x0 + 18, x1 - 16, t + 34, sig, kw=96, size=9.8, lead=13.0, kcol=INK, kfont='Roboto-Medium')
    return it


gloss.nofix = True


def light_cover(items, sub_old, sub_new):
    """Portada clara: el mismo texto que la original (con la versión al día), fondo de papel y trazos de contorno."""
    it = copy.deepcopy(items)
    out = []
    for x in it:
        if x['k'] == 'path':
            if x['ops'][0] == ('m', 0.0, 0.0):              # fondo
                x['fill'] = WHITE
            elif x['alpha'] < 0.5:                           # elipses: color pastel con contorno
                x['stroke'] = x['fill']
                x['alpha'] = 0.16
                x['lw'] = 1.6
            elif x['fill'] is None:                          # filete
                x['stroke'] = LINE
            out.append(x)
        else:
            if x['text'] == sub_old:
                x['text'] = sub_new
            if x['font'] == 'Roboto-Light':
                x['fill'] = TEAL
            elif x['font'] in ('Roboto-Bold', 'Roboto-Medium'):
                x['fill'] = NAVY
            else:
                x['fill'] = INK if x['size'] >= 17 else GRAY
            out.append(x)
    # franja superior y fondo de papel, como en las láminas
    out.insert(1, rect_top(0, 0, 1191, 10, 0, fill=NAVY))
    out.insert(1, rect_top(0, 10, 1191, 842, 0, fill=BG))
    return out


def back_cover(cover, last, ax0, axend, bib0, grand, idx=None):
    """Lote 77: la portada original oscura, reescrita como contraportada (sin folio)."""
    import annex313 as AX
    it = AX._base(cover)
    it.append(AX.text(82.0, 742.0, 'ATLAS CLÍNICO-GEOMÉTRICO DEL ESPECTRO AFECTIVO', 'Roboto-Light', 26.0, AX.CREAM))
    it.append(AX.text(82.0, 706.0, 'Nosología · fenomenología · curso · incertidumbre', 'Roboto-Regular', 17.0, AX.PALE))
    paras = [
        'Un libro de láminas sobre el trastorno bipolar y su espectro: criterios formales y fenomenología, modelos de la enfermedad, '
        'mixticidad, evaluación y diagnóstico diferencial, curso y polaridad, riesgo y estadiaje, poblaciones especiales, biología, '
        'lectura de la evidencia y de las guías, eficacia y seguridad de los fármacos, resistencia y suicidio.',
        'Dieciséis capítulos y un apéndice (pp. 3–%d). Cada capítulo abre con una pregunta clínica y un mapa, y cierra con una síntesis '
        'de lo establecido, lo propuesto y lo abierto. Cada lámina declara el tipo de sus afirmaciones, su nivel de evidencia (E1–E7) '
        'y sus fuentes, y separa lo que dice la fuente de lo que interpreta el atlas.' % last,
        'Anexo con las fichas técnicas de trece monoterapias bipolares del Atlas Glífico (pp. %d–%d) y bibliografía verificada en '
        'PubMed y en las agencias reguladoras (pp. %d–%d)%s.' % (ax0, axend, bib0, grand,
                                                                 '' if not idx else '; rutas de lectura e índices ordinal, de materias, de fármacos, de estudios y de autores (pp. %d–%d)' % idx),
        'Las formas geométricas son conceptuales: no son frecuencias poblacionales, pronósticos ni dosis, y no están calibradas para '
        'el caso individual.',
    ]
    y = 650.0
    for ptxt in paras:
        for ln in AX._wrap(ptxt, 'Roboto-Regular', 15.0, 1000):
            it.append(AX.text(82.0, y, ln, 'Roboto-Regular', 15.0, AX.WHITE))
            y -= 21.0
        y -= 14.0
    it.append(AX.text(82.0, 189.0, 'Fernando José Segovia Vera', 'Roboto-Medium', 22.0, AX.WHITE))
    it.append(AX.text(82.0, 157.0, 'Modelo del atlas · edición revisada, ampliada y reordenada %s · %s' % (AX.VERSION, AX.FECHA),
                      'Roboto-Regular', 13.0, AX.PALE))
    it.append(AX.text(82.0, 125.0, 'Edición revisada · evidencia atribuida · geometría conceptual sin calibración individual.', 'Roboto-Regular', 12.0, AX.SOFT))
    return it
