"""Atlas v4.0 · fase 1: portada y síntesis de capítulo. Primer par: capítulo 4, mixticidad.

Las láminas no introducen datos nuevos: resumen lo que ya citan las láminas del capítulo (v3.15.1, pp. 29–41), con las
mismas claves. La escala de seis niveles es la del plan de consolidación (sección 6).
PG: función que el build asigna antes de dibujar; convierte una página de la v3.15.1 en su página en la v4.0. Estas láminas
no pasan por fix_page (sus remisiones ya salen en la numeración final).
"""
from pages41 import panel, subtitle, para, chip, GREEN
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw, wrap, note
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED

PG = None

LEVELS = {1: ('E1 · guía', NAVY), 2: ('E2 · metaanálisis o RS', TEAL), 3: ('E3 · ensayo', BLUE),
          4: ('E4 · cohorte, transversal o post hoc', GREEN), 5: ('E5 · serie o abierto', OCHRE), 6: ('E6 · experto o consenso', PURPLE),
          7: ('E7 · preclínico', GRAY)}


def pp(*olds):
    ns = sorted(PG(o) for o in olds)
    return ('p. %d' % ns[0]) if len(ns) == 1 else 'pp. ' + ', '.join(str(n) for n in ns)


def _bottom(where, y):
    if y > 788:
        L.WARN.append('%s: el contenido baja hasta %.0f' % (where, y))


# ================================================================== portada del capítulo 4
MAP4 = [
    ('Definir', BLUE, [(29, 'Cuatro definiciones, cuatro conjuntos de casos', 'F · E · H'),
                       (30, 'Tres maneras de definir lo mixto y la cronología ACE', 'F · H · G'),
                       (32, 'Genealogía y definiciones, de Kraepelin al índice cuantitativo', 'E · G'),
                       ('kraepmixed', 'Las seis formas mixtas de Kraepelin', 'H · G'),
                       (31, 'Estados mixtos en ACE: dominios fuera de sincronía', 'H · G')]),
    ('Medir', GREEN, [('mixedrates', 'Frecuencia y síntomas, 1969–2003', 'E · I'),
                      (33, 'Correlatos clínicos', 'E · I'),
                      ('mixgen', 'Lo mixto: definiciones y curso, de Kraepelin a 2008', 'E · H'),
                      (34, 'Síntomas maníacos subumbrales en la depresión bipolar', 'E · H'),
                      (35, 'El umbral cambia el diagnóstico', 'E · I'),
                      (36, 'Dinámica momentánea de las configuraciones mixtas', 'E · G'),
                      (37, 'Prevalencia por diagnóstico, 2017–2018', 'E · I'),
                      ('dmx25', 'Depresión mixta: Benazzi frente al DSM-5, 2025', 'E · I'),
                      ('mixspec', 'Especificador mixto en depresiones y manías', 'E · I'),
                      ('mixbenazzi', 'DSM-5 frente a Benazzi en Japón, 2015', 'E · I'),
                      ('daia22', 'DAIA en la depresión mixta, 2022', 'E · I'),
                      (('benazzi04', 'dils05'), 'Depresión mixta: definición, validadores y formas, 2004–2023', 'E · I')]),
    ('Tratar', OCHRE, [(38, 'Tratamiento según CANMAT/ISBD 2021', 'F · E · H'),
                       (39, 'Cronología de la evidencia, 2012–2025', 'E · H'),
                       ('fagmix', 'Diagnóstico, carga y tratamiento: revisión de 2015', 'E · I'),
                       ('fk_mixed', 'Episodios mixtos y ciclación rápida según Fountoulakis (2015)', 'E · I'),
                       (40, 'Estados mixtos según Ghaemi, 2015–2019 (opinión de experto)', 'E · I'),
                       ('mixthermo', 'Termómetro: antidepresivos en la depresión mixta', 'E · G · H')]),
    ('Formas graves', PURPLE, [(41, 'Seis subtipos fenomenológicos de los mixtos graves (2014)', 'E · I')]),
]

IDEAS4 = [
    ('1 · La definición decide el número',
     'En la misma muestra de 2.811 pacientes con un episodio depresivo mayor, el especificador DSM-5 identificó un 7,5 % de '
     'episodios mixtos y los criterios de investigación del estudio, un 29,1 % (P35, 2015). En otra muestra, exigir dos síntomas '
     'hipomaníacos en lugar de tres hizo pasar las depresiones unipolares «mixtas» del 7,8 % al 42,1 % (P213, 2001).', 29),
    ('2 · Lo más frecuente es lo que el DSM-5 no cuenta',
     'La irritabilidad (32,6 %), la labilidad emocional (29,8 %), la distraibilidad (24,4 %) y la agitación (16,1 %) fueron los '
     'síntomas contrapolares más frecuentes en BRIDGE-II-MIX, y son justamente los que el DSM-5 excluye del recuento en la '
     'depresión por solaparse con ella (P35).', 29),
    ('3 · El tratamiento descansa en subgrupos',
     'La guía CANMAT/ISBD de 2021 no sitúa ningún fármaco en primera línea para los episodios con rasgos mixtos DSM-5 (P142). '
     'Desde 2012, las revisiones coinciden en no usar antidepresivos en monoterapia, pero casi toda la evidencia procede de '
     'análisis post hoc. En el TB solo el ensayo de la lumateperona tenía los rasgos mixtos como objetivo primario preespecificado '
     '(P232, 2025); en la depresión unipolar mixta hay un ECA dedicado (P692, 2016).', 38),
]


def chap4cover(n, part):
    it = new_page('Capítulo 4 · Mixticidad', 'PARTE %s  ·  PORTADA DE CAPÍTULO' % part,
                  'I · portada: pregunta clínica, mapa del capítulo y tres ideas | cada idea remite a su lámina y a su fuente', n)
    subtitle(it, 'Treinta y una láminas sobre los síntomas del polo contrario dentro de un mismo episodio, ordenadas de la definición a las formas graves.')
    # pregunta
    x0, x1 = 48, 560
    panel(it, x0, 140, x1, 318, 'La pregunta clínica', NAVY)
    y = para(it, x0 + 18, 196, '¿Hay síntomas del polo contrario dentro del episodio, según qué definición, y qué cambia eso en el '
             'pronóstico y en el tratamiento?', x1 - x0 - 36, size=17, color=NAVY, lead=23, font='Roboto-Medium')
    para(it, x0 + 18, y + 10, 'Lo mixto no tiene una frontera única. Cada lámina declara con qué definición trabaja, porque una cifra '
         'de lo mixto sin su definición no es interpretable.', x1 - x0 - 36, size=11.5, lead=16)
    # tres ideas
    t = 334
    for title, body, src in IDEAS4:
        h = 27 + 23 + len(wrap(body, 'Roboto-Regular', 11.2, x1 - x0 - 36)) * 15.6 + 10
        it.append(rect_top(x0, t, x1, t + h, 10, fill=WHITE, stroke=LINE, lw=1.0))
        it.append(rect_top(x0, t, x0 + 5, t + h, 2, fill=TEAL))
        it.append(text(x0 + 18, t + 27, title, 'Roboto-Bold', 13.5, NAVY))
        lab = 'lámina, %s' % pp(src)
        it.append(text(x1 - 16 - sw(lab, 'Roboto-Medium', 9.4), t + 27, lab, 'Roboto-Medium', 9.4, TEAL))
        para(it, x0 + 18, t + 50, body, x1 - x0 - 36, size=11.2, lead=15.6)
        t += h + 12
    _bottom('portada cap. 4 (ideas)', t - 12)
    # mapa (v4.31: en dos columnas; con veintiuna láminas no cabía en una)
    _map2(it, 590, 1143, [MAP4[:2], MAP4[2:]], None, 'portada cap. 4 (mapa)', '4')
    return it


# ================================================================== síntesis del capítulo 4
EST4 = [
    (4, 'La regla decide: 7,5 % con el DSM-5 y 29,1 % con criterios de investigación en la misma muestra (P35, 2015).'),
    (2, 'DSM-5: 11,6 % de las depresiones y 26,8 % de las manías (P674, 2021); criterio amplio: 35,2 % de las depresiones '
        'bipolares (P693, 2018).'),
    (4, 'DSM-5 estricto: 21,9 % de 3.099 ambulatorios, 35,8 % en el bipolar II (P224, 2018).'),
    (4, 'Síntomas maníacos en dos tercios de 1.380 depresiones bipolares (P689, 2009).'),
    (4, 'Más episodios mixtos con cada episodio en las mujeres (P503, 2008).'),
    (4, 'Seis de cada diez mixtos graves no son maníacos ni depresivos (P293, 2014).'),
    (3, 'Lurasidona en la depresión unipolar mixta: MADRS −20,5 frente a −13,0 (P692, 2016).'),
    (1, 'CANMAT/ISBD 2021: ningún fármaco en primera línea para los rasgos mixtos (P142).'),
    (2, 'Sin antidepresivos en monoterapia ante rasgos mixtos (P227, P230, P231).'),
]
PROP4 = [
    (6, 'Depresión mixta de Koukopoulos: agitación psíquica o motora, pensamiento acelerado y tensión interna; validación '
        'limitada (P10, P33).'),
    (6, 'ACE: dominios de actividad, cognición y emoción fuera de sincronía; la RANZCP lo adopta sin validación de resultados '
        '(P76, P136).'),
    (6, 'Ghaemi estima mixtos la mitad de los episodios depresivos mayores con definiciones amplias y el 10 % con el DSM-5 '
        '(L05, 2015 y 2017; L03, 2019).'),
    (6, 'En la graduación de Fountoulakis (datos hasta 2014, episodio mixto DSM-IV), solo el aripiprazol y la carbamazepina '
        'son eficaces en ambos componentes (L14).'),
]
OPEN4 = [
    (4, '¿Qué umbral es válido? Con tres síntomas, especificidad del 92,1 % y sensibilidad del 46,3 % para el bipolar II; con '
        'dos, al revés (P213, 2001). Falta un patrón externo.'),
    (4, '¿Lo mixto nace de la depresión? El 88,6 % de las entradas vino de estados depresivos, en un estudio único (P184, 2026).'),
    (2, '¿Qué fármaco para los rasgos mixtos? Solo la lumateperona tuvo un ensayo con ellos como objetivo primario en el TB '
        '(P232, 2025); el resto son subgrupos post hoc.'),
    (5, '¿Empeoran los antidepresivos la agitación? Lo describen series romanas, sin ensayos (P139, P176).'),
    (4, '¿Predicen los correlatos el caso? El antecedente de manía, el trauma y la ansiedad se asocian en muestras '
        'transversales (P119, P160), sin valor individual.'),
]

FIT = {}   # lote 73: altura final de cada columna de síntesis (diagnóstico)
_SIZES = ((10.6, 14.4), (10.2, 13.8), (9.8, 13.2), (9.6, 12.9), (9.4, 12.6), (9.2, 12.3), (9.0, 12.1))


def _items(it, x0, x1, t, rows, where, size=None, lead=None):
    """Lote 73: si no se da tamaño, prueba de mayor a menor hasta que la columna cabe en 696."""
    if size is None:
        for size, lead in _SIZES:
            tmp = []
            y = _items_draw(tmp, x0, x1, t, rows, size, lead)
            if y <= 696:
                break
        it.extend(tmp)
    else:
        y = _items_draw(it, x0, x1, t, rows, size, lead)
    FIT[where] = (y, size)
    _bottom(where, y)
    return y


def _items_draw(it, x0, x1, t, rows, size, lead):
    y = t
    gap = 31 if size >= 10.2 else 29
    for lvl, body in rows:
        lab, col = LEVELS[lvl]
        chip(it, x0, y + 12, lab, col, size=9.2)
        y = para(it, x0, y + gap, body, x1 - x0, size=size, lead=lead) + 6
    return y


def chap4synth(n, part):
    it = new_page('Capítulo 4 · Síntesis: qué se sabe de lo mixto', 'PARTE %s  ·  SÍNTESIS DE CAPÍTULO' % part,
                  'I · síntesis del capítulo; no añade datos | cada afirmación con su nivel de evidencia (E1–E7, véase la p. METODO) y su clave', n)
    subtitle(it, 'Lo establecido es cuánto mixto hay según la regla y qué dicen las guías y el único ensayo dedicado; lo propuesto, qué es lo mixto.')
    cols = [(48, 404, 'Establecido', GREEN, EST4), (418, 774, 'Propuesta', PURPLE, PROP4), (788, 1143, 'Abierto', OCHRE, OPEN4)]
    bottoms = []
    for x0, x1, ttl, col, rows in cols:
        panel(it, x0, 140, x1, 690, ttl, col)
        bottoms.append(_items(it, x0 + 18, x1 - 16, 184, rows, 'síntesis cap. 4 · ' + ttl))
    if max(bottoms) > 696:
        L.WARN.append('síntesis cap. 4: columnas hasta %.0f' % max(bottoms))
    note(it, 48, 700, 1143, 'Qué prevalece',
         ['Antidepresivos: la guía (E1) y las revisiones sistemáticas (E2) prevalecen sobre las series y la opinión (E5, E6), y '
          'apuntan en la misma dirección. Prevalencia: con el DSM-5, el metaanálisis de 2021 da el 11,6 % de los '
          'episodios depresivos mayores y el 26,8 % de los maníacos (P674); con definición amplia, el 35,2 % de las '
          'depresiones bipolares (P693).'], t1=786, where='síntesis cap. 4')
    return it


chap4cover.nofix = True
chap4synth.nofix = True


# ================================================================== utilidades comunes (capítulos con muchas láminas)
def _num(old):
    if isinstance(old, str):
        return '%d' % PG(old)
    if isinstance(old, tuple):
        return '%d–%d' % (PG(old[0]), PG(old[1]))
    return '%d' % PG(old)


def _question(it, x0, x1, q, qnote):
    panel(it, x0, 140, x1, 318, 'La pregunta clínica', NAVY)
    y = para(it, x0 + 18, 196, q, x1 - x0 - 36, size=17, color=NAVY, lead=23, font='Roboto-Medium')
    para(it, x0 + 18, y + 10, qnote, x1 - x0 - 36, size=11.5, lead=16)


def _ideas(it, x0, x1, ideas, where):
    t = 334
    for title, body, src in ideas:
        h = 27 + 23 + len(wrap(body, 'Roboto-Regular', 11.2, x1 - x0 - 36)) * 15.6 + 10
        it.append(rect_top(x0, t, x1, t + h, 10, fill=WHITE, stroke=LINE, lw=1.0))
        it.append(rect_top(x0, t, x0 + 5, t + h, 2, fill=TEAL))
        it.append(text(x0 + 18, t + 27, title, 'Roboto-Bold', 13.5, NAVY))
        lab = 'lámina, %s' % pp(src)
        it.append(text(x1 - 16 - sw(lab, 'Roboto-Medium', 9.4), t + 27, lab, 'Roboto-Medium', 9.4, TEAL))
        para(it, x0 + 18, t + 50, body, x1 - x0 - 36, size=11.2, lead=15.6)
        t += h + 12
    _bottom(where, t - 12)


def _map2(it, X0, X1, cols, synth_old, where, num=None):
    """Mapa en dos columnas: cols = [[(grupo, color, filas), ...], [...]].
    Si el mapa no cabe con el espaciado normal, se compacta (lote 22)."""
    for _gap, _ggap, _tail in ((8, 16, 54), (4, 8, 54), (2, 4, 54), (0, 2, 54), (0, 2, 34), (0, 0, 24)):
        _tmp = []
        _y = _map2_draw(_tmp, X0, X1, cols, synth_old, num, _gap, _ggap, _tail)
        if _y <= 786:
            break
    it.extend(_tmp)
    _bottom(where, _y)


def _map2_draw(it, X0, X1, cols, synth_old, num, gap, ggap, tail=54):
    panel(it, X0, 140, X1, 786, 'Mapa del capítulo', BLUE)
    mid = (X0 + X1) / 2
    ends = []
    for ci, groups in enumerate(cols):
        cx0 = X0 + 18 if ci == 0 else mid + 8
        cx1 = mid - 8 if ci == 0 else X1 - 18
        y = 186
        for gname, col, rows in groups:
            chip(it, cx0, y, gname, col, size=10)
            y += 24
            for old, ttl, pills in rows:
                it.append(text(cx0 + 2, y, _num(old), 'Roboto-Bold', 12, col))
                tx = cx0 + 2 + max(28, sw(_num(old), 'Roboto-Bold', 12) + 8)
                lines = wrap(ttl, 'Roboto-Regular', 11, cx1 - tx)
                for k, ln in enumerate(lines):
                    it.append(text(tx, y + k * 14, ln, 'Roboto-Regular', 11, INK))
                last = sw(lines[-1], 'Roboto-Regular', 11)
                pw = sw(pills, 'Roboto-Medium', 8.8)
                if tx + last + 10 + pw <= cx1:
                    it.append(text(cx1 - pw, y + (len(lines) - 1) * 14, pills, 'Roboto-Medium', 8.8, GRAY))
                    y += 14 * len(lines) + gap
                else:
                    it.append(text(cx1 - pw, y + len(lines) * 14, pills, 'Roboto-Medium', 8.8, GRAY))
                    y += 14 * (len(lines) + 1) + gap
            it.append(line_top(cx0, y - 2, cx1, y - 2, LINE, 0.8))
            y += ggap
        ends.append((cx0, cx1, y))
    cx0, cx1, y = ends[1]
    chip(it, cx0, y, 'Síntesis', NAVY, size=10)
    try:
        _sp = PG('chap%ssynth' % num.replace('.', '')) if num else PG(synth_old) + 1
    except Exception:
        _sp = PG(synth_old) + 1
    it.append(text(cx0 + 2, y + 24, '%d' % _sp, 'Roboto-Bold', 12, NAVY))
    _sl = wrap('Qué está establecido, qué es propuesta y qué sigue abierto', 'Roboto-Regular', 11, cx1 - cx0 - 30)
    for k, ln in enumerate(_sl):
        it.append(text(cx0 + 30, y + 24 + k * 14, ln, 'Roboto-Regular', 11, INK))
    y = max(max(e[2] for e in ends) + tail, y + 24 + 14 * (len(_sl) - 1) + tail - 24)
    y = para(it, X0 + 18, y, 'Las letras de la derecha son las pastillas que declara cada lámina: F criterio formal, E hallazgo '
             'empírico, H hipótesis o propuesta, I interpretación, G geometría editorial. No confundir la pastilla E con los niveles de '
             'evidencia E1–E7, que llevan siempre número (glosario, p. 4).', X1 - X0 - 36, size=10, lead=14)
    return y


def _synth_geom(cols, lim=696):
    """Lote 73: anchos de columna según el texto de cada una (mínimo 300 pt) y un solo tamaño de letra para las tres."""
    W = 1143 - 48 - 28
    best = None
    for share in (None, 'prop'):
        if share is None:
            widths = [356, 356, 355]
        else:
            ln = [max(1, sum(len(b) + 60 for _, b in rows)) for _, _, rows in cols]
            widths = [max(300, W * l / sum(ln)) for l in ln]
            k = (W - sum(w for w in widths if w == 300)) / sum(w for w in widths if w != 300) if any(w != 300 for w in widths) else 1
            widths = [w if w == 300 else w * k for w in widths]
        xs, x = [], 48
        for w in widths:
            xs.append((x, x + w)); x += w + 14
        for size, lead in _SIZES:
            bot = max(_items_draw([], x0 + 18, x1 - 16, 184, rows, size, lead) for (x0, x1), (_, _, rows) in zip(xs, cols))
            ok = bot <= lim
            if ok:
                break
        # v4.5: si ningún tamaño cabe, gana el reparto que menos se desborda
        key = (ok, size, 0 if ok else -bot)
        if best is None or key > best[3]:
            best = (xs, size, lead, key)
        if ok and size >= 10.2:
            break
    return best[:3]


def _synth(it, cols, note_lines, where):
    bottoms = []
    need = note([], 48, 700, 1143, 'Qué prevalece', note_lines) - 700      # lote 73: la nota crece si hace falta
    sh = max(0, need - 86)
    xs, size, lead = _synth_geom(cols, 696 - sh)
    for (x0, x1), (ttl, col, rows) in zip(xs, cols):
        panel(it, x0, 140, x1, 690 - sh, ttl, col)
        bottoms.append(_items(it, x0 + 18, x1 - 16, 184, rows, where + ' · ' + ttl, size=size, lead=lead))
    if max(bottoms) > 696 - sh:
        L.WARN.append('%s: columnas hasta %.0f' % (where, max(bottoms)))
    note(it, 48, 700 - sh, 1143, 'Qué prevalece', note_lines, t1=786, where=where)


# ================================================================== capítulo 6 · curso, polaridad y residuo
MAP6 = [
    [('Dibujar el curso', BLUE, [((56, 64), 'Cursos 01–09: del episodio único a la dimensión psicótica', 'G · F · E'),
                                 (65, 'Transiciones y revisión diagnóstica', 'I · G'),
                                 (('kuk80', 'keller86'), 'Secuencias MDI y DMI; episodio mixto', 'E · I')]),
     ('Medir el curso', GREEN, [(66, 'Conversión de depresión a bipolar, 2017–2025', 'E · I'),
                                ('convyouth', 'Conversión en registros y en jóvenes', 'E · I'),
                                (('convmark', 'pfen16'), 'Conversión: cribado, predictores y cognición', 'E · I'),
                                (67, 'Curso semanal a veinte años: bipolar I frente a II', 'E · I'),
                                ('poltime', 'Tiempo en cada polo, 2001–2025', 'E · I'),
                                (68, 'Episodios a diez años: fenotipo y tratamiento', 'E · I'),
                                (('angsel00', 'mcin22'), 'Historia natural y cohortes', 'E · H · I'),
                                (('ageonset', 'engs03'), 'Edad de inicio: modos, pronóstico; hipomanía', 'E · H · I'),
                                ('rapidcyc', 'Ciclación rápida: prevalencia, curso, sexo y tiroides', 'E · I'),
                                (('seasonal', 'rose20'), 'Estacionalidad: criterios, picos, fotoperiodo y luz', 'E · G · H'),
                                (('rcseason', 'brau90'), 'Ciclación rápida: tratamiento, curso y revisiones', 'E · H · I')]),
     ('Recaída y viraje', OCHRE, [((74, 'elma06'), 'Nuevo episodio, recurrencia y cronicidad', 'E · H · I'),
                                  (75, 'Pródromos, sueño y ritmos', 'E · H · I'),
                                  ((76, 'fletch13'), 'Curso 10; vivencia del curso en el TB II', 'G · E · H'),
                                  (77, 'Viraje entre estados: disparadores y modelos', 'E · H'),
                                  (('bunn72a', 'mizu13'), 'Viraje: Bunney, predictores y neurobiología', 'E · H · I')])],
    [('Polaridad predominante', PURPLE, [(69, 'Polaridad predominante y depresión bipolar o unipolar', 'E · H · I'),
                                         (70, 'Reglas y continuo de cinco fenotipos', 'H · E · I'),
                                         (71, 'El primer episodio anticipa la polaridad', 'E · H · I'),
                                         (72, 'Polaridad de inicio y en la edad avanzada', 'E · I'),
                                         (('kalm21', 'wang23'), 'Inicio: genética, mixto, edad, cognición', 'E · H · I'),
                                         (73, 'Cohortes, definiciones y contradicciones', 'E · I'),
                                         (('bartoli24', 'kamali21'), 'Metaanálisis, tendencia mixta y estadio', 'E · I')]),
     ('Residuo y función', TEAL, [(78, 'Residuo funcional y cognitivo entre episodios', 'E · I'),
                                  ((79, 'mich08'), 'Residuo, función y calidad de vida', 'E · H'),
                                  (('cogphase', 'impman09'), 'Cognición por fase; la manía y su impulsividad', 'E · I'),
                                  (('cogmeds', 'neurotests'), 'Cognición y tratamiento; pruebas por dominio', 'E'),
                                  ('cogbp', 'Bipolar I frente a II; cognición y función', 'E · I'),
                                  (('bort15', 'scha25'), 'Cognición: magnitud, fase, psicosis y esquizofrenia', 'E · H · I'),
                                  (('rosa13', 'ruoc14'), 'Queja, reserva, demencia; cognición social', 'E · H · I'),
                                  (('xu20', 'zahn25'), 'Fármacos, mecanismos y ensayos para tratar la cognición', 'E · I'),
                                  (('brie07', 'grov23'), 'Dimensiones del resultado, discapacidad, calidad de vida, introspección', 'E · I'),
                                  ((80, 'socload'), 'Discapacidad, resultado a largo plazo, carga social y empleo', 'E · H · I')])],
]

IDEAS6 = [
    ('1 · El curso real es subsindrómico y depresivo',
     'En el seguimiento semanal del Collaborative Depression Study del NIMH, con trece años de media, los síntomas menores y '
     'subsindrómicos fueron unas tres veces más frecuentes que los sindrómicos. Las semanas depresivas superaron a las maníacas o '
     'hipomaníacas en razón de 3 a 1 en el bipolar I y de 37 a 1 en el bipolar II (P01, 2003); la serie de 86 pacientes con '
     'bipolar II da 39 a 1 (P13, 2003).', 67),
    ('2 · Tras un episodio, el riesgo es alto y temprano',
     'En un metaanálisis de 12 estudios naturalistas (5.837 pacientes), el riesgo de un nuevo episodio se concentró en el primer '
     'año y siguió la polaridad del episodio índice. Con síntomas subsindrómicos, el riesgo fue 2,17 veces mayor; la mediana hasta '
     'el nuevo episodio fue de 0,75 años con síntomas residuales y de 2,30 sin ellos (P180, 2017).', 74),
    ('3 · La polaridad predominante depende de la regla',
     'En 773 pacientes indios con diez o más años de enfermedad (estudio BiD-CoIN), la polaridad indeterminada fue del 33,6 % con la regla de '
     'Barcelona (dos tercios de los episodios de un polo) y del 12,3 % con el índice de Harvard (más de la mitad) (P291, 2021).', 73),
]


def chap6cover(n, part):
    it = new_page('Capítulo 6 · Curso, polaridad y residuo', 'PARTE %s  ·  PORTADA DE CAPÍTULO' % part,
                  'I · portada: pregunta clínica, mapa del capítulo y tres ideas | cada idea remite a su lámina y a su fuente', n)
    subtitle(it, 'Ciento sesenta y seis láminas sobre cómo evoluciona el trastorno: la forma del curso, hacia qué polo tiende, cuándo recae y qué deja entre episodios.')
    _question(it, 48, 560, '¿Cómo evoluciona el trastorno a lo largo de los años, hacia qué polo tiende y qué queda entre un '
              'episodio y el siguiente?',
              'Las viñetas de curso (G) dibujan formas sin escala. Las láminas de datos ponen cifras a esas formas: conversión, '
              'semanas por polaridad, recaída, residuo y discapacidad.')
    _ideas(it, 48, 560, IDEAS6, 'portada cap. 6 (ideas)')
    _map2(it, 590, 1143, MAP6, 81, 'portada cap. 6 (mapa)', '6')
    return it


EST6 = [
    (4, 'El curso es sobre todo subumbral y depresivo, con seguimiento semanal o gráfico vital (P01, 2003; P699, 2004).'),
    (2, 'El riesgo se concentra en el primer año y sigue la polaridad del índice; con residuo, 2,17 veces mayor (P180, 2017).'),
    (4, 'STEP-BD: recayó el 48,5 % de 858 recuperados en dos años, sobre todo en depresión (P697, 2006).'),
    (2, 'El 80 % identifica algún pródromo; antes de la manía, el sueño (77 %; P52, 2003).'),
    (2, 'Eutimia: déficits en 11 medidas (d 0,26–0,63; P57, 2013); función, r 0,27 (P578, 2012).'),
    (4, 'La depresión incapacitó tanto o más que la manía equivalente (291 pacientes, 15 años; P58, 2005).'),
    (2, 'RME de suicidio 14,4 (31 estudios); el «30–60 veces» no se sostiene (P666, 2015).'),
    (4, 'A los 30 años, fuera del mercado laboral el 62 % tras ingreso por TB antes de los 25, frente al 19 % (P536, 2019).'),
    (3, 'Cicladores rápidos: mantener el antidepresivo dio 3,14 frente a 1,17 episodios al año (P858, 2015).'),
]
PROP6 = [
    (6, 'Continuo de cinco fenotipos según la proporción de episodios de cada polo; prevalencias estimadas (P203, 2024).'),
    (4, 'El primer episodio anticipa el polo predominante: 78 de 83, retrospectivo (P204, 2025).'),
    (6, 'La pérdida de sueño como vía final común hacia la manía (P53, 1987); es un modelo.'),
    (7, 'Modelo catecolaminérgico-colinérgico del viraje, de base animal (P185, 2015).'),
    (6, 'Tratar la depresión subumbral y añadir rehabilitación cognitiva (P294, 2017); no es guía.'),
]
OPEN6 = [
    (4, 'Pronóstico de la polaridad maníaca: más intentos de suicidio en la depresiva (P287, 2008), en la maníaca (P289, 2018) '
        'o menos en la maníaca (P288, 2019).'),
    (4, 'Qué regla usar: sin polaridad predominante, el 48 % en Finlandia (P288, 2019) y el 59,4 % de 101 mayores de 50 años '
        '(P238, 2025).'),
    (4, 'Viraje por privación de sueño: «hasta 30 %» en una revisión (P185, 2015) frente al 4,85 % a manía y el 5,83 % a '
        'hipomanía en Milán (P701, 1999).'),
    (2, 'Conversión a bipolar: del 2,82 % al 22,5 % según ámbito y seguimiento (P217–P220, 2017–2025); no se promedia.'),
    (4, 'Residuo relevante: el 79,8 % de 773 remitidos tenía algún síntoma, con un umbral de 1 punto (P295, 2021).'),
    (4, 'Tiempo sintomático por subtipo: más en el bipolar II en el NIMH (P01, 2003), más en el I en Canadá (P699, 2004).'),
    (2, 'Tratamiento de la ciclación rápida: sin estrategia óptima; la lamotrigina no supera al placebo (P857, 2022); el litio '
        'rinde igual en cicladores y no cicladores (P854, 2022).'),
]


def chap6synth(n, part):
    it = new_page('Capítulo 6 · Síntesis: qué se sabe del curso', 'PARTE %s  ·  SÍNTESIS DE CAPÍTULO' % part,
                  'I · síntesis del capítulo; no añade datos | cada afirmación con su nivel de evidencia (E1–E7, véase la p. METODO) y su clave', n)
    subtitle(it, 'Lo establecido: el curso es sobre todo subumbral y depresivo, recae pronto y deja residuo y carga laboral; lo abierto: la polaridad predominante y la ciclación rápida.')
    _synth(it, [('Establecido', GREEN, EST6), ('Propuesta', PURPLE, PROP6), ('Abierto', OCHRE, OPEN6)],
           ['Recaída y residuo: los metaanálisis (E2: P180, P57, P666) prevalecen sobre las series y concuerdan con las cohortes (E4: P58, '
            'P697). Polaridad predominante: las cohortes discrepantes son del mismo nivel (E4); ninguna prevalece. Ciclación rápida: el '
            'ensayo (E3: P858) prevalece al desaconsejar el antidepresivo de mantenimiento.'], 'síntesis cap. 6')
    return it


chap6cover.nofix = True
chap6synth.nofix = True


def _head(num):
    return 'Apéndice' if num == 'Ap.' else 'Capítulo %s' % num


def _cover(n, part, num, title, sub, q, qnote, ideas, mapcols, synth_old):
    it = new_page('%s · %s' % (_head(num), title), 'PARTE %s  ·  PORTADA DE CAPÍTULO' % part,
                  'I · portada: pregunta clínica, mapa del capítulo y tres ideas | cada idea remite a su lámina y a su fuente', n)
    subtitle(it, sub)
    _question(it, 48, 560, q, qnote)
    _ideas(it, 48, 560, ideas, 'portada cap. %s (ideas)' % num)
    _map2(it, 590, 1143, mapcols, synth_old, 'portada cap. %s (mapa)' % num, num)
    return it


def _synthpage(n, part, num, title, sub, est, prop, opn, note_lines, labels=('Establecido', 'Propuesta', 'Abierto')):
    it = new_page('%s · Síntesis: %s' % (_head(num), title), 'PARTE %s  ·  SÍNTESIS DE CAPÍTULO' % part,
                  'I · síntesis del capítulo; no añade datos | cada afirmación con su nivel de evidencia (E1–E7, véase la p. METODO) y su clave', n)
    subtitle(it, sub)
    _synth(it, [(labels[0], GREEN, est), (labels[1], PURPLE, prop), (labels[2], OCHRE, opn)], note_lines,
           'síntesis cap. %s' % num)
    return it


# ================================================================== capítulo 5 · evaluación y diagnóstico diferencial
MAP5 = [
    [('Caracterizar y cribar', BLUE, [(42, 'Caracterización clínica en dieciséis dominios', 'E · I · G'),
                                      (43, 'Cribado de bipolaridad: qué detecta cada instrumento', 'E · I'),
                                      (44, 'Escalas de gravedad y de temperamento', 'E · I'),
                                      ('scales', 'Escalas por dominio según Fountoulakis', 'E'),
                                      ('phelpsbi', 'Phelps: cuña e índice de bipolaridad', 'E · I'),
                                      ('rmslara', 'RMS y marcadores de conducta', 'E · I'),
                                      (('troger26', 'hcl32es'), 'MDQ y HCL-32: estabilidad; versión española', 'E · I'),
                                      (('msrs71', 'ymrs25'), 'Escalas de manía; umbral de la YMRS', 'E · I')]),
     ('Sospechar la bipolaridad', GREEN, [(45, 'Marcadores de bipolaridad en el episodio depresivo', 'E · I'),
                                          ('bipdep', 'Gradiente de gravedad y cribado de la depresión bipolar', 'E · I'),
                                          ('bpup', 'Depresión bipolar frente a unipolar', 'E · I'),
                                          (('misdx24', 'pradier21'), 'Tomados por unipolares: 2024 y 2021', 'E · I'),
                                          (('wino93', 'leonp15'), 'Firma clínica y rasgos que separan, 1993–2015', 'E · I'),
                                          (('ramsley07', 'miola23'), 'Guías prácticas y clases latentes, 2007–2023', 'E · I'),
                                          ('bp1bp2', 'Bipolar I frente a bipolar II', 'E · I'),
                                          ('isbddx', 'Guía diagnóstica de la ISBD, 2008', 'E · I'),
                                          ('jaddx', 'Bipolaridad oculta: el monográfico de 2005', 'E · I'),
                                          (46, 'Predictores, marcadores y bienestar', 'E · H'),
                                          (47, 'Infradiagnóstico: las cifras de 1994–2000', 'E · I'),
                                          (48, 'Latencias del diagnóstico: 2002 y 2022', 'E · G'),
                                          ('dxstab19', 'Estabilidad del diagnóstico: 37 estudios', 'E · I')])],
    [('Diagnóstico diferencial', OCHRE, [(49, 'Causas médicas y farmacológicas', 'E · I · H'),
                                         ('kls13', 'Kleine-Levin tras una depresión resistente', 'E · I'),
                                         ('demman', 'Manía en las demencias: revisión de 2023', 'E · I'),
                                         (50, 'Diferencial y comorbilidad: preguntas clave', 'E · I · F'),
                                         (51, 'Bipolar II frente a trastorno límite', 'E · I'),
                                         ('bpdcrit', 'Límite frente a bipolar: los criterios uno por uno', 'E · I'),
                                         ('bpdcourse', 'Bipolar y límite: solapamiento y orden de aparición', 'E · H'),
                                         ('ocdbp', 'TOC y trastorno bipolar', 'E · I'),
                                         ('adhdbd', 'TB y TDAH en la infancia', 'E · I'),
                                         ('bpdrx', 'Personalidad y límite: desarrollo, eje II y fármacos', 'E · I')]),
     ('Psicosis', PURPLE, [(52, 'Psicosis, catatonía y contexto perinatal', 'F · E · I · H'),
                           (53, 'Psicosis cicloide de Leonhard en el diferencial', 'E · I · G'),
                           ('atpd02', 'F23 frente a esquizoafectivo bipolar', 'E · I'),
                           (54, 'Trastorno esquizoafectivo: estabilidad y fiabilidad', 'E · I · H'),
                           (55, 'Psicosis en la depresión: polaridad y pronóstico', 'E · I')])],
]

IDEAS5 = [
    ('1 · Un cribado positivo no es un diagnóstico',
     'Con siete o más ítems, el MDQ tuvo una sensibilidad de 0,73 y una especificidad de 0,90 en 198 pacientes de clínicas de '
     'trastornos del ánimo (P19, 2000). El HCL-32 distinguió el trastorno bipolar de la depresión mayor con una sensibilidad del '
     '80 % y una especificidad del 51 % (P20, 2005). Los cribados orientan la entrevista; no la sustituyen.', 43),
    ('2 · La bipolaridad se esconde en la depresión',
     'En 5.635 adultos con un episodio depresivo mayor, el 16,0 % cumplía criterios DSM-IV-TR de trastorno bipolar y el 47,0 % los '
     'del especificador de bipolaridad, más amplio (P34, 2011). El retraso diagnóstico mediano fue de 6,7 años, casi el doble que '
     'el retraso en pedir ayuda, de 3,5 años (P222, 2022).', 45),
    ('3 · El esquizoafectivo es la frontera menos estable',
     'El 36 % de los diagnosticados de trastorno esquizoafectivo cambió de diagnóstico en el seguimiento (P125, 2016). Su '
     'fiabilidad fue de κ 0,57 entre evaluadores y de κ 0,50 en test-retest, unos 0,2 puntos por debajo de la esquizofrenia y '
     'de los trastornos del ánimo (P126, 2016; P127, 2015).', 54),
]

EST5 = [
    (2, 'Demora mediana: 3,5 años hasta pedir ayuda y 6,7 hasta el diagnóstico (P222, 2022).'),
    (4, 'BRIDGE: 16,0 % de bipolares DSM-IV-TR y 47,0 % con especificador en 5.635 depresiones (P34, 2011).'),
    (4, 'MDQ ≥ 7: sensibilidad 0,73 y especificidad 0,90 (P19, 2000).'),
    (4, 'El 19,6 % de 550 depresiones viró a bipolar en 17,5 años (P14, 2011).'),
    (4, 'Gravedad depresiva: bipolar I > bipolar II > unipolar (P520, 2012; P521, 2013).'),
    (2, 'Predicen el viraje la familia (OR 2,89) y la psicosis (OR 4,76) (P217, 2017); la psicosis señala el bipolar I, no el II (P234, 2007).'),
    (4, 'Límite en el 9,3 % de los deprimidos (P447, 2013); el abandono discrimina y la labilidad no (P450, 2020).'),
    (2, 'TOC en el 11–21 % de los bipolares (P460, 2014).'),
    (2, 'La PCR sube en todas las fases y no discrimina (P695, 2016).'),
    (2, 'Esquizoafectivo: el diagnóstico menos estable y fiable (P125–P127, 2015–2016).'),
]
PROP5 = [
    (6, 'Describir a cada paciente en dieciséis dominios, como lista de comprobación (P193, 2022).'),
    (6, 'La manía como síndrome de causas múltiples, que obliga a buscar causas secundarias (P42, 1978).'),
    (6, 'Guía de la ISBD: hipomanía de 2 días, polaridad predominante y supresión del esquizoafectivo (P264, 2008).'),
    (6, 'Índice de bipolaridad de Sachs según Phelps: con 50 puntos, sensibilidad 0,91 y especificidad 0,90 en una consulta (L17, 2016; P924, 2015).'),
    (6, 'El espectro bipolar como proceso de enfermedad y el límite como cuadro de rasgos (P07, 2013; L03, 2019).'),
    (4, 'Psicosis cicloide de Leonhard: el 10,3 % de 660 ingresados psicóticos, con escasa concordancia con los sistemas actuales (P71, 2003).'),
]
OPEN5 = [
    (4, '¿Sirve algún cribado para clasificar? El HCL-32 es poco específico (P20, 2005), y el Rapid Mood Screener se validó en una sola muestra y solo para el TB I (P850, 2021).'),
    (4, '¿Ha disminuido la demora? Las cifras de 2002 y 2022 miden intervalos distintos (P223, 2002; P222, 2022).'),
    (4, '¿Aportan los marcadores? La analítica habitual da un AUC de 0,724 sin validación externa (P189, 2026); las conductas de la «regla de tres» aparecen en el 5–30 % (P851, 2015).'),
    (6, '¿Cuánto del límite comórbido es efecto del estado? (P454, 2006; P527, 2003). Discriminan la familia y el curso, no la impulsividad (P247, 2019).'),
    (6, '¿El TOC del bipolar es comorbilidad o síntoma del ánimo? (P460, 2014, opinión de los autores).'),
    (6, '¿Debe sobrevivir la categoría esquizoafectiva? Malhi propone suprimirla (P131, 2008); el metaanálisis de 2016 la sitúa entre ambos polos (P696).'),
    (4, '¿Cuánto depende el diagnóstico de los criterios? De 116 esquizofrenias sin síntomas de primer rango, el 23,3 % cumplía criterios esquizoafectivos, afectivos o ambos (P1497, 1978).'),
    (4, '¿Es discreta la esquizofrenia? A favor, P1500 (1985); en contra, P1501 (2020).'),
]


def chap5cover(n, part):
    return _cover(n, part, '5', 'Evaluación y diagnóstico diferencial',
                  'Cuarenta y nueve láminas sobre cómo se sospecha, se mide y se delimita el trastorno bipolar frente a sus vecinos.',
                  '¿Qué datos de la historia y de la exploración hacen sospechar un trastorno bipolar, y qué otros cuadros hay que '
                  'descartar antes de afirmarlo?',
                  'Escalas y cribados miden intensidad o probabilidad; la polaridad y la cronología se establecen en la entrevista. '
                  'Por eso ninguna puntuación entra en la geometría del atlas.', IDEAS5, MAP5, 55)


def chap5synth(n, part):
    return _synthpage(n, part, '5', 'cómo se sospecha y se delimita',
                      'Lo establecido es la demora, cuánto rinden los cribados y qué historia predice la bipolaridad; lo abierto, los marcadores y las fronteras.',
                      EST5, PROP5, OPEN5,
                      ['Sospecha de bipolaridad: los metaanálisis (E2: P217, P222) y las grandes cohortes (E4: P14, P34) prevalecen sobre las '
                       'series y concuerdan en que la historia (antecedente familiar, psicosis, hipomanía subumbral) pesa más que cualquier '
                       'escala o marcador. Ningún cribado sustituye la entrevista longitudinal.'])


# ================================================================== capítulo 7 · riesgo y estadificación
MAP7 = [
    [('Riesgo familiar', BLUE, [(82, 'Descendencia de alto riesgo y estadios', 'E · H'),
                                (83, 'Pródromo dimensional en descendencia de riesgo', 'E · H · I'),
                                ('barrisk', 'Criterios BAR y treinta años de seguimiento', 'E · I'),
                                ('barlong', 'Criterios BAR a diez años', 'E · I'),
                                ('lability21', 'Labilidad afectiva como predictor, 2021', 'E · I'),
                                ('leib03', 'Fenotipos de la manía juvenil, 2003', 'H · I'),
                                (('bpnosyouth', 'lams13'), 'TB no especificado en jóvenes: COBY y LAMS', 'E · I'),
                                (('vmcyc', 'biedcd18'), 'Ciclotimia (LAMS) y trastorno de conducta', 'E · I'),
                                (('ymrsyouth', 'pedmrs'), 'YMRS y escalas pediátricas de manía', 'E · I'),
                                (('oqu13', 'yang23'), 'Depresión juvenil bipolar o unipolar; familia', 'E · I'),
                                (('egel00', 'ebl26'), 'Pródromo: síntomas previos, BPSS y transición', 'E · H · I')])],
    [('Estadiaje', PURPLE, [(84, 'Estadiaje tridimensional MNF del consenso ISBD', 'F · H · I'),
                            ('stagemodels', 'Cinco modelos de estadificación alineados', 'H · E'),
                            ('stagefindings', 'Qué cambia en cada fase y qué la sostiene', 'E · H'),
                            ('berk17', 'Estadiaje de Berk: del marco a la clínica, 2017', 'H · I'),
                            ('isbdtf', 'Consensos ISBD: curso, mixtos y precursores', 'E · I'),
                            (('berk14', 'marc22'), 'Estadios y eficacia según la trayectoria', 'H · E · I'),
                            (('vdma22', 'serr17'), 'Perfiles por estadio y morbilidad temprana', 'E · I'),
                            (('duff14', 'whit21'), 'Trayectoria temprana y demora diagnóstica', 'E · I'),
                            (('salp23', 'allo09'), 'Predicción del inicio: modelos y trayectorias', 'E · H · I')])],
]

IDEAS7 = [
    ('1 · Lo que precede a la manía es inespecífico',
     'En 391 hijos de progenitores bipolares y 248 de la comunidad, de 6 a 18 años y seguidos 6,8 años de media, el sueño, la '
     'ansiedad y la conducta disruptiva fueron más frecuentes en los de alto riesgo. Prospectivamente, solo la manía o hipomanía '
     'subumbral predijo el primer episodio (HR 7,57) (P172, 2015).', 82),
    ('2 · El pródromo es dimensional',
     'De 299 hijos de riesgo, 44 (14,7 %) desarrollaron el espectro bipolar en unos ocho años. La labilidad afectiva, la '
     'ansiedad-depresión y los síntomas maníacos subumbrales predijeron el inicio mejor que los diagnósticos; aun así, más de la '
     'mitad de los jóvenes con el perfil de mayor riesgo no convirtió (P181, 2016).', 83),
    ('3 · Los estadios son todavía una propuesta',
     'A tres años, el 23,3 % de los pacientes retrocedió de estadio, el 49,6 % se mantuvo y el 20,9 % progresó (P122, 2020). El '
     'consenso de la ISBD propone puntuar por separado ánimo, psicopatología no afectiva y funcionamiento, sin validación (P182, 2026).', 84),
]

EST7 = [
    (2, 'En 33 estudios de familias de alto riesgo, el 32 % de los hijos de padres con un trastorno grave lo había desarrollado '
        'pasados los 20 años; los hijos de bipolares, también más esquizofrenia (RR 6,42) (P703, 2014).'),
    (2, 'El periodo sintomático previo duró 27,1 meses de media antes del primer episodio y un mes antes de una recurrencia '
        '(21 estudios; P704, 2016).'),
    (4, 'En los hijos de alto riesgo, solo la manía o hipomanía subumbral predijo el primer episodio (HR 7,57) (P172, 2015).'),
    (4, 'En la cohorte canadiense de dos décadas, el curso progresó desde antecedentes infantiles inespecíficos a la depresión '
        'adolescente y de ahí al primer episodio maníaco o hipomaníaco; la depresión predominó al inicio (P173, 2019).'),
    (4, 'En la visita previa a la conversión, la escala de manía (OR 2,14) y la labilidad afectiva (OR 1,82) se asociaron al '
        'inicio del espectro; al comienzo del seguimiento, ni los síntomas maníacos ni el sueño lo predijeron (P181, 2016).'),
    (4, 'En un modelo empírico de cinco estadios, de 224 pacientes completaron tres años 129; al progresar aumentaron el '
        'deterioro funcional y el número de fármacos (P122, 2020).'),
    (4, 'En EMBLEM (3.115 pacientes), el primer episodio logró más recuperación completa, y la respuesta antimaníaca a la olanzapina fue del 52–69 % '
        'con uno a cinco episodios previos frente al 29–59\u00a0% con más de cinco (L14, 2015).'),
]
PROP7 = [
    (6, 'Nomenclatura común de los modelos de estadiaje, del riesgo a los estadios clínicos. El propio grupo advierte que en '
        'psiquiatría el estadiaje sigue siendo un constructo hipotético (P121, 2021).'),
    (6, 'Estadiaje tridimensional MNF: ánimo (M), psicopatología no afectiva (N) y funcionamiento (F), cinco estadios cada uno y '
        'con posibilidad de retroceso (P182, 2026).'),
    (4, 'En 123 personas en estadios 0 a 4, la densidad de conexiones cerebrales bajó del estadio 0 al 3 y subió en el 4 (P164). '
        'Es un hallazgo de grupo, sin prueba individual.'),
    (6, 'Tratamiento por estadio: prevención en el riesgo, intervención temprana en el pródromo y el primer episodio, combinación en la recurrencia y enfoque paliativo en el estadio tardío; depende de una neuroprogresión que no se ha demostrado (P865, 2017).'),
]
OPEN7 = [
    (6, 'Validez del estadiaje MNF. Es una notación, no una escala validada: carece de puntos de corte para F y no pondera la '
        'gravedad en N; el consenso fue por mayoría simple con 14 y 18 de 27 respuestas (P182, 2026).'),
    (4, 'Predicción individual. Con el perfil dimensional de mayor riesgo, el riesgo predicho fue del 49 % frente al 2 % del '
        'perfil bajo, con pocos casos de bipolar I o II (P181, 2016).'),
    (4, 'Estabilidad del estadio. Que casi un cuarto de los pacientes retroceda a tres años cuestiona una progresión lineal '
        '(P122, 2020).'),
    (6, 'Base del estadiaje. Cinco modelos (2007–2014) coinciden en el riesgo y en la fase tardía, pero se apoyan sobre todo en datos transversales y '
        'muestras pequeñas (L14, 2015).'),
    (4, 'Criterios BAR. Convirtió a manía el 22,7 % del grupo BAR frente al 0,7 % del resto, en una auditoría retrospectiva (P866, 2010); a 30 años, el TB inequívoco apareció en el 2,5 % y lo predijo la persistencia de ansiedad y depresión (P867, 2025). Falta validación prospectiva.'),
    (4, 'Pródromo. La primera manía juvenil llegó tras unos diez meses de síntomas, pocos específicos (P1126, 2014), y el pródromo de la depresión duró más que el de la (hipo)manía (P1128, 2013); en 1.083 personas en riesgo, la suicidalidad predijo la transición, con solo 31 casos en dos años (P1130, 2026).'),
]


def chap7cover(n, part):
    return _cover(n, part, '7', 'Riesgo y estadificación',
                  'Cuarenta y seis láminas sobre quién está en riesgo, qué anuncia el inicio, qué acordó la ISBD y si la enfermedad avanza por estadios.',
                  '¿Se puede reconocer el riesgo antes del primer episodio y describir la enfermedad por estadios que orienten el '
                  'tratamiento?',
                  'Las cohortes de hijos de pacientes miden el riesgo familiar; los modelos de estadiaje proponen una notación. Ninguno '
                  'predice todavía el caso individual.', IDEAS7, MAP7, 84)


def chap7synth(n, part):
    return _synthpage(n, part, '7', 'riesgo y estadios',
                      'Lo establecido procede de cohortes de descendencia de riesgo y de sus metaanálisis; los estadios son, por ahora, una propuesta de consenso.',
                      EST7, PROP7, OPEN7,
                      ['Los metaanálisis de familias de alto riesgo y del pródromo (E2: P703, 2014; P704, 2016) concuerdan con las cohortes '
                       'prospectivas (E4: P172, P173, P181), y ambos prevalecen sobre el consenso (E6: P121, P182) para describir lo que '
                       'precede al inicio. El estadiaje no tiene ensayos que lo validen como guía de tratamiento; el atlas lo usa como notación '
                       'descriptiva, no como pronóstico.'])


# ================================================================== capítulo 8 · moduladores
MAP8 = [
    [('Antidepresivos', OCHRE, [('fkadrule', 'La regla de Fountoulakis (2008)', 'E · I'),
                                (88, 'Viraje: lo que miden ensayos y observación', 'E · I'),
                                ('switch26', 'Viraje: revisión de 2026 y jóvenes en riesgo', 'E · H · I'),
                                ('stimman', 'Metilfenidato y manía: registro sueco', 'E · I'),
                                ('cyp2d6', 'CYP2D6 y viraje con antidepresivos', 'H · E · I'),
                                (85, 'Antidepresivos, activación y reclasificación', 'E · F · I')]),
     ('Atribuir en el tiempo', BLUE, [(90, 'Curso 11: exposición, síntomas y reevaluación', 'G · F · E'),
                                      (91, 'Curso 12: reclasificación tras hipomanía', 'G · E · I'),
                                      (92, 'Curso 13: activación asociada al tratamiento', 'G · F · E')]),
     ('Ciclación, eficacia y diseño', OCHRE, [(86, 'Antidepresivos y ciclación rápida', 'E · H · I'),
                                (89, 'Antidepresivos en el TB: cifras fechadas, 2001–2019', 'E · H'),
                                (87, 'Duración del ensayo: 6 frente a 8 semanas', 'E · I'),
                                ('adthermo', 'Termómetro: antidepresivo añadido en el TB', 'E · G · H')]),
     ('Sustancias', GREEN, [(95, 'Sustancias emergentes, chemsex y episodios afectivos', 'E · F · I'),
                            (96, 'Patología dual: psicosis, ánimo y consumo', 'F · E · I'),
                            (97, 'Rasgos límite y trayectorias de consumo', 'E · I'),
                            ('impulsud', 'Impulsividad, agresión y consumo', 'E · I'),
                            ('sudbp', 'Sustancias: cifras y sobrediagnóstico', 'E · I')])],
    [('Periparto', PURPLE, [(93, 'Periparto: ventana, riesgo y vigilancia', 'F · E · I'),
                            (94, 'Curso 14: periparto', 'G · E · F')]),
     ('Contexto', TEAL, [(98, 'Estrés de minorías: personas LGTB', 'E · H · I'),
                         ('socialpred', 'Apoyo social y emoción expresada', 'E · I')]),
     ('Comorbilidad', RED, [('comorbid', 'Alcohol y ansiedad, con su fecha', 'E · I'),
                            ('psycom', 'Comorbilidad psiquiátrica agrupada, 2014', 'E · I'),
                            ('medcom', 'Comorbilidad médica agrupada, 2014', 'E · I'),
                            ('persdis', 'Trastornos de la personalidad en el bipolar I', 'E · I')])],
]

IDEAS8 = [
    ('1 · El riesgo de manía se concentra en la monoterapia',
     'En 3.240 pacientes bipolares que iniciaron un antidepresivo, la monoterapia se asoció con más manía (HR 2,83); con un '
     'estabilizador concurrente no hubo aumento en los primeros tres meses (HR 0,79) y el riesgo fue menor entre los tres y los '
     'nueve (HR 0,63) (P38, 2014).', 85),
    ('2 · La tasa de viraje depende del diseño',
     'En los ensayos aleatorizados, el viraje con antidepresivo (3,8 %) no difirió del placebo (4,7 %) (P212, 2004). En la '
     'observación clínica las cifras son mucho mayores: del 20 al 25 % con ISRS y del 30 al 60 % con tricíclicos (L02, 2006).', 88),
    ('3 · El posparto es la ventana de mayor riesgo',
     'En 37 artículos con 5.700 partos, la recaída posparto global fue del 35 %. En mujeres con trastorno bipolar fue del 66 % '
     'sin medicación durante el embarazo y del 23 % con profilaxis (P41, 2016).', 93),
]

EST8 = [
    (2, 'En estudios de depresión unipolar y bipolar, con confusión por indicación, la manía fue del 12,5 % con antidepresivo frente '
        'al 7,5 % sin él; los tricíclicos, más que los ISRS (P39, 2010).'),
    (3, 'Añadir un antidepresivo al estabilizador durante 26 semanas no mejoró la recuperación duradera (23,5 % frente a 27,3 % '
        'con placebo; p = 0,40), con viraje similar (P256, 2007).'),
    (4, 'Con estabilizador, el antidepresivo no aumentó la manía; en monoterapia, sí (HR 2,83) (P38, 2014).'),
    (2, 'En los ensayos aleatorizados, el viraje con antidepresivo (3,8 %) no difirió del placebo (4,7 %) (P212, 2004).'),
    (2, 'En mujeres con trastorno bipolar, los episodios graves posparto alcanzaron el 17 %; recayó el 66 % sin medicación en el '
        'embarazo y el 23 % con profilaxis (P41, 2016).'),
    (2, 'En personas LGB, el intento de suicidio a lo largo de la vida fue 2,47 veces más frecuente que en heterosexuales '
        '(P68, 2008; 25 estudios poblacionales).'),
    (2, 'En metaanálisis de 2015 y 2016, el 42 % de los pacientes en tratamiento tenía un trastorno por alcohol y el 45 % uno de '
        'ansiedad a lo largo de la vida; en población general, el TB multiplicaba por 4,1 el trastorno por alcohol (P657–P659).'),
]
PROP8 = [
    (6, 'Disforia irritable crónica asociada a antidepresivos (ACID), con mejoría a los seis u ocho meses de retirarlos. Es un '
        'constructo de un grupo, sin validación independiente (L02, 2006).'),
    (6, 'Cinco modelos para la hipomanía asociada a antidepresivos en la depresión unipolar, del evento iatrogénico transitorio a '
        'la coincidencia sin relación con el fármaco (P245, 2020).'),
    (6, 'Seis semanas serían más válidas que ocho en la depresión bipolar, porque el episodio natural es breve: el aripiprazol fue '
        'positivo hasta la semana 6 y no en la 8 (L03, 2019; P250, 2008).'),
    (6, 'Reservar el antidepresivo para las depresiones graves, retirarlo tras la recuperación y mantenerlo solo en quienes '
        'recaen al suspenderlo (P244, 2003).'),
    (6, 'Estrés de minorías: el estigma, el prejuicio y la discriminación explicarían el exceso de trastornos mentales en '
        'personas LGB, no la orientación (P67, 2003).'),
]
OPEN8 = [
    (5, 'Ciclación rápida atribuible. Se atribuyó a antidepresivos en el 26–35 % de tres series de los noventa (P202, 2000) y en '
        'el 23 % de 85 pacientes no seleccionados (P210, 2000), con muestras terciarias y diseños no controlados.'),
    (2, 'Mantenimiento con antidepresivo. Frente al estabilizador solo, el riesgo de nueva depresión fue 0,84 y el de manía 1,37, '
        'ambos sin significación (P258, 2008; 7 ECA, 350 pacientes).'),
    (2, 'Cannabis y manía. En un metaanálisis de dos estudios, el OR para el inicio de síntomas maníacos fue de 2,97; los autores '
        'califican las conclusiones de preliminares (P50, 2015).'),
    (2, 'Antipsicótico en la psicosis inducida. Una revisión de alcance solo halló ensayos en cannabis y metanfetamina, y no '
        'permiten preferir uno (P306, 2025).'),
    (2, 'Eficacia de clase. En la red de 2023, los antidepresivos parecen eficaces como clase en la depresión bipolar, con más '
        'viraje que los antipsicóticos (P84, 2023).'),
    (6, 'Promedios de comorbilidad. Las tasas agrupadas de L14 (2015) no son un metaanálisis, y el pánico (15,4 %) supera a «cualquier '
        'ansiedad» (13,9 %). Su síndrome metabólico (29,5 %) queda bajo el 37,3 % del metaanálisis bipolar (P671, 2013).'),
    (3, 'Ciclación rápida en STEP-BD. En el único ensayo aleatorizado, continuar el antidepresivo triplicó las depresiones de los '
        'cicladores rápidos (1,29 frente a 0,42 al año; P705, 2010; P858, 2015).'),
    (2, 'Antidepresivo añadido en la fase aguda. En 19 ECA, respuesta RR 1,10 (0,98–1,23) y viraje RR 0,97 (P1338, 2022); un '
        'metaanálisis posterior halló RR 1,12 (1,01–1,25), con heterogeneidad (P1339, 2024).'),
]


def chap8cover(n, part):
    return _cover(n, part, '8', 'Moduladores: antidepresivos, sustancias, minorías',
                  'Veintiséis láminas sobre lo que modifica el curso desde fuera del episodio: fármacos, periparto, sustancias, contexto social y comorbilidad.',
                  '¿Qué factores externos al episodio cambian el curso, y cómo se atribuye un cambio de ánimo a una exposición?',
                  'La atribución se hace por cronología: exposición, síntomas, retirada y seguimiento. Una asociación temporal orienta, '
                  'pero por sí sola no demuestra causalidad (p. %d).' % PG(90), IDEAS8, MAP8, 98)


def chap8synth(n, part):
    return _synthpage(n, part, '8', 'qué modifica el curso',
                      'Lo establecido se refiere a los antidepresivos, el posparto, la comorbilidad y las minorías; lo abierto, a la ciclación, el mantenimiento y las sustancias.',
                      EST8, PROP8, OPEN8,
                      ['Antidepresivos: los ensayos y sus metaanálisis (E2–E3: P212, P256, P258) prevalecen sobre las series y la observación '
                       '(E5, L02); el registro de 2014 (E4: P38) concuerda en que el riesgo se concentra en la monoterapia. P39 mezcla unipolares y bipolares y no separa el fármaco de la indicación, por lo que su 12,5 % no se '
                       'compara con el 3,8 % frente a 4,7 % de los ECA (P212).'])


for _f in (chap5cover, chap5synth, chap7cover, chap7synth, chap8cover, chap8synth):
    _f.nofix = True


# ================================================================== capítulo 9 · poblaciones especiales
MAP9 = [
    [('Edad', BLUE, [(99, 'Infancia y adolescencia', 'E · I'),
                     (100, 'Curso 15: inicio en la adolescencia', 'G · E · I'),
                     ('kidmania', 'Manía infantil: síntomas y paso desde la depresión', 'E · I'),
                     ('dmddhist', 'Manía infantil: de la folie circulaire al DMDD', 'H · E'),
                     ('dxyouth23', 'Diagnóstico juvenil en la práctica, 2012–2023', 'E · H · I'),
                     ('pdm3bp', 'Experiencia subjetiva de la bipolaridad juvenil (PDM-3)', 'H · I'),
                     ('kidcomorb', 'Comorbilidad en siete muestras pediátricas', 'E · I'),
                     ('kidtx', 'Fármacos en la manía pediátrica, 2007', 'F · E'),
                     (101, 'Edad avanzada: manía en mayores de 60 años', 'E · I'),
                     ('agesex', 'Edad de inicio, edad avanzada y sexo', 'E · I'),
                     (102, 'Curso 16: manía de inicio tardío con litio', 'G · E · I')])],
    [('Embarazo y cuerpo', PURPLE, [(103, 'Embarazo y lactancia: litio y antipsicóticos', 'E'),
                                    (104, 'Comorbilidad médica y carga metabólica', 'E · G · I'),
                                    ('mort23', 'Mortalidad total y por causa, 2023', 'E · I'),
                                    ('isbd9', 'ISBD: grupo pediátrico y vínculo vascular', 'E · I')])],
]

IDEAS9 = [
    ('1 · La manía pediátrica existe, con otro fenotipo',
     'En 19 estudios con 56.103 jóvenes, el espectro bipolar fue del 3,9 % y el bipolar I del 0,6 % (P710, 2019). En el ensayo TEAM, '
     'con 279 niños de 6 a 15 años, la manía fue mixta en el 97,5 % y con ciclación diaria en el 99,3 %; respondió el 68,5 % con '
     'risperidona y el 35,6 % con litio (P92, 2012).', 99),
    ('2 · En mayores, litio y divalproato a concentraciones dirigidas',
     'En el primer ensayo específico de la manía tardía (224 pacientes de 60 años o más, nueve semanas), respondió el 79 % con '
     'litio y el 73 % con divalproato, sin diferencia significativa (P94, 2017). La ISBD pide dianas de litemia ajustadas por edad (P711, 2026).', 101),
    ('3 · Embarazo: un riesgo moderado y medible',
     'Tras exposición al litio en el primer trimestre, las malformaciones mayores fueron del 7,4 % frente al 4,3 % (P95, 2018). '
     'En 1,34 millones de embarazos, los antipsicóticos atípicos no aumentaron las malformaciones tras ajustar por la enfermedad '
     '(RR 1,05) (P96, 2016).', 103),
]

EST9 = [
    (2, 'Espectro bipolar en el 3,9 % de los jóvenes de la comunidad y bipolar I en el 0,6 %, sin aumento en el tiempo (P710, 2019).'),
    (3, 'En la manía pediátrica, la risperidona superó al litio y al divalproato, con más peso, IMC y prolactina (P92, 2012).'),
    (3, 'En mayores de 60 años, litio (0,80–0,99 mEq/L) y divalproato fueron eficaces (P94, 2017); la ISBD pide dianas de litemia '
        'ajustadas por edad (P711, 2026).'),
    (4, 'Con litio en el primer trimestre, más malformaciones mayores (aOR 1,71) y más reingresos neonatales (aOR 1,62) '
        '(P95, 2018; 727 expuestos).'),
    (4, 'Tras ajustar por la enfermedad, los antipsicóticos atípicos no aumentaron las malformaciones (RR 1,05) (P96, 2016).'),
    (2, 'Síndrome metabólico en el 32,6 % del trastorno mental grave, sin diferencias entre esquizofrenia y TB (P97, 2015).'),
    (2, 'En el trastorno mental grave, más incidencia cardiovascular (HR 1,78) y más muerte cardiovascular (HR 1,85) (P713, 2017).'),
    (4, 'En la manía pediátrica (1997–2003), TDAH en el 21–93 % y negativista desafiante en el 38–100 % (L13, 2007).'),
    (2, 'Mortalidad total doble (RR 2,02), suicida 11,69 veces y natural 1,90 veces; cáncer sin diferencia (P860, 2023; 57 estudios).'),
]
PROP9 = [
    (4, 'Sopesar el riesgo de malformaciones del litio frente a su eficacia para prevenir la recaída, que es alta en el posparto '
        '(P95, 2018; P41, 2016). Es la conclusión de los autores, no una pauta.'),
    (5, 'Con lactancia y litio, una litemia alta al nacer predijo litemias mayores en el lactante; los autores aconsejan '
        'controlarlo pronto (P109, 2023; 25 díadas).'),
    (6, 'Explorar la experiencia subjetiva del joven, no solo los criterios (L30, 2026).'),
]
OPEN9 = [
    (4, 'Risperidona en el embarazo: RR ajustado de malformaciones de 1,26, pendiente de confirmar (P96, 2016).'),
    (4, 'Malformaciones cardiacas con litio: aOR 1,54 (0,64–3,70) en las seis cohortes de P95; en Medicaid, RR 1,65 '
        '(1,02–2,68), con gradiente por dosis (P712, 2017).'),
    (3, 'Generalización del TEAM: ciclación diaria casi universal y psicosis en tres de cada cuatro; no representa al joven '
        'con episodios definidos (P92, 2012).'),
    (3, 'Tolerancia en mayores: abandono alto en los dos brazos del GERI-BD a las nueve semanas (P94, 2017).'),
    (4, 'DMDD en la práctica: del 0,06 al 0,67 % en Medicaid de Kentucky, 2012–2017 (P1379, 2020); antipsicóticos en el '
        '58,9 % con DMDD y en el 51,0 % con TB (P1380, 2022).'),
]


def chap9cover(n, part):
    return _cover(n, part, '9', 'Poblaciones especiales',
                  'Quince láminas sobre la infancia, la edad avanzada, el embarazo y la comorbilidad médica.',
                  '¿Qué cambia en el fenotipo, en la evidencia y en la seguridad del tratamiento según la edad, el embarazo o la '
                  'comorbilidad médica?',
                  'Los ensayos de adultos excluyen o infrarrepresentan a estos grupos. Cada lámina dice de qué población procede su dato '
                  'y no lo traslada a otra.', IDEAS9, MAP9, 104)


def chap9synth(n, part):
    return _synthpage(n, part, '9', 'poblaciones especiales',
                      'Lo establecido procede de ensayos propios de cada grupo, de grandes cohortes y de metaanálisis; lo abierto, de sus límites.',
                      EST9, PROP9, OPEN9,
                      ['Los ensayos específicos de cada población (E3: P92, P94) prevalecen sobre la extrapolación desde adultos. En el embarazo, '
                       'las cohortes grandes con ajuste por la enfermedad (E4: P95, P96) prevalecen sobre los datos brutos; las decisiones '
                       'perinatales siguen siendo individuales (P40). Mortalidad: el metaanálisis de 2023 (E2: P860) es la cifra vigente.'])


# ================================================================== capítulo 10 · biología y marcadores
MAP10 = [
    [('Genética', BLUE, [(105, 'Heredabilidad y arquitectura genética', 'E · I'),
                         ('twins', 'Gemelos y adopción: la heredabilidad clásica', 'E · I'),
                         (106, 'Correlación genética entre trastornos', 'E · G · I'),
                         ('pgc18', 'TB y esquizofrenia: PGC 2018', 'E · I'),
                         ('gwasirr', 'Manía irritable frente a eufórica: GWAS', 'E · I'),
                         (('lich09', 'kend20'), 'Familias y adopciones suecas: genes y crianza', 'E · I'),
                         (('gord20', 'kong24'), 'Brecha de la heredabilidad y curva del GWAS', 'E · I'),
                         (('ivle08', 'mans06'), 'Genes candidatos de la psicosis y circadianos', 'E · I'),
                         (('crad05', 'bdnf21'), 'Psicosis antes del GWAS y candidatos clásicos', 'E · I'),
                         ('askl06', 'Herencia poligénica: el modelo biaxial', 'E · I'),
                         (('mcgu03', 'kels03'), 'Gemelos de Maudsley y genes del espectro', 'E · I'),
                         (('baro01', 'ocon21'), 'Ligamiento y solapamiento con otros trastornos', 'E · I'),
                         ('palm22', 'Variantes raras: AKAP11 y HECTD2', 'E'),
                         (('hara23', 'rich22'), 'CNV, puntuación poligénica y dimensiones', 'E · I'),
                         (('aman20', 'zhan23'), 'Depresión amplia y ancestría: DRD2', 'E · I'),
                         (('zhan21', 'li22'), 'Del locus a la función: CACNA1C y modelos', 'E · I'),
                         (('gree13', 'askl09'), 'Replicación y análisis de vías', 'E · I'),
                         (('holm22', 'shan22'), 'Isoforma de ANK3 e inteligencia', 'E · I'),
                         (('pisa21', 'pana25'), 'Riesgo asumido y TB frente a depresión', 'E · I'),
                         (('char17', 'mark18'), 'Subtipos, esquizoafectivo y psicosis', 'E · I'),
                         (('coom20', 'wist14'), 'Subfenotipos, dimensiones y depresión', 'E · I'),
                         (('crad09', 'hami20'), 'Psicosis, curso, TDAH y TOC', 'E · I'),
                         (107, 'Genómica multiancestral', 'E · G · I')])],
    [('Neurobiología y marcadores', PURPLE, [(108, 'Genética compartida y neuroimagen', 'E · H'),
                                             ('ventricles', 'Ventrículos y surcos: metaanálisis clásicos', 'E · H'),
                                             ('neuroman', 'Neuroanatomía funcional de la manía', 'E · H · I'),
                                             (('almeida13', 'macd19'), 'Biología: depresión bipolar frente a unipolar', 'E · I'),
                                             (111, 'Autorregistro diario y neuroimagen', 'E · H · I'),
                                             (109, 'Eje microbiota-intestino-cerebro', 'E · H · I'),
                                             (110, 'Marco transdiagnóstico y biomarcadores, 2019–2026', 'E · H · I'),
                                             ('biocourse', 'Biología del curso: genes, inflamación y dinámica', 'E · H')]),
     ('Litio y ritmos', GREEN, [(112, 'Respuesta al litio y biomarcadores digitales', 'E · G · H'),
                         (('amar21', 'amar23'), 'Cargas poligénicas y respuesta al litio', 'E · I'),
                         (('shar25', 'lirsq'), 'Vías y varianza explicada', 'E · I'),
                         (('nune21', 'herr24i'), 'Fenotipo clásico, subtipos e inmunidad', 'E · I')]),
     ('Neuroprogresión', OCHRE, [(('woll21', 'huan23f'), 'Vías, estadios y biomarcadores', 'E · I'),
                                 (('pass16', 'card15'), 'Factores de curso, ciclos y cognición', 'E · I'),
                                 (('szmu20', 'velo20'), 'Seguimientos, resonancia y demencia', 'E · I'),
                                 (('prog17', 'stag18'), 'Programa biológico, estadio y respuesta', 'E · I'),
                                 (('farr20', 'mart24n'), 'Niños, cognición a largo plazo y neurodesarrollo', 'E · I'),
                                 (('deb24', 'argu24'), 'El debate de 2023–2024', 'E · I')])],
]

IDEAS10 = [
    ('1 · Muy heredable, pero poligénico',
     'En familias suecas, la heredabilidad fue del 58 % (P104, 2015). El mayor estudio genómico, con 158.036 casos, identificó 298 '
     'loci, 267 de ellos nuevos (P183, 2025). Una heredabilidad alta no significa que exista un test diagnóstico ni que el 58 % del '
     'riesgo de una persona sea genético.', 105),
    ('2 · La frontera genética depende del método y de la muestra',
     'En familias, el trastorno bipolar se correlacionó más con la depresión (0,62) que con la esquizofrenia (0,44) (P104, 2015); '
     'con SNP comunes ocurre lo contrario (0,47 y 0,68) (P105, 2013). Con casos autorreferidos, el trastorno más cercano pasa a ser '
     'la depresión mayor (P183, 2025).', 106),
    ('3 · Ningún marcador es todavía una prueba clínica',
     'La puntuación poligénica explicó el 9,0 % de la varianza, con un área bajo la curva mediana de 0,70, y los autores afirman '
     'que aún no tiene utilidad clínica (P183, 2025). Los clasificadores de imagen y de ómica carecen de validación externa '
     '(P114, 2024; P249, 2026).', 107),
]

EST10 = [
    (4, 'Heredabilidad del 58 % en familias suecas, con un riesgo relativo de 5,8 a 7,9 en familiares de primer grado (P104, '
        '2015), y del 60,4 % en gemelos (P714, 2019).'),
    (4, 'Con 41.917 casos se hallaron 64 loci, concentrados en genes de señalización sináptica; la heredabilidad por SNP fue de '
        '0,35 en el bipolar I y de 0,25 en el II (P106, 2021).'),
    (4, 'El estudio multiancestral halló 298 loci; la puntuación poligénica explicó el 9,0 % de la varianza (AUC 0,70) y los '
        'autores la consideran aún sin utilidad clínica (P183, 2025).'),
    (2, 'La actividad media es menor y el sueño está alterado en manía, depresión y eutimia (P108, 2017; 13 estudios, 821 '
        'participantes).'),
    (4, 'En los estudios de gemelos con trastorno bipolar, la concordancia media fue del 79 % en monocigóticos y del 17 % en '
        'dicigóticos, con una heredabilidad de 0,74 (L13, 2007, tabla 13–3).'),
    (2, 'En el metaanálisis de Elkis (1995), los trastornos del ánimo tuvieron más dilatación ventricular (efecto 0,437) y más prominencia de surcos (0,421) que los controles, menos que en la esquizofrenia (L13, 2007).'),
    (4, 'TB y esquizofrenia comparten 114 loci y se separan en pocos (DARS2, CSE1L); la carga poligénica de la esquizofrenia fue mayor en el TB con psicosis que sin ella, también dentro del TB I (P852, 2018; 53.555 casos).'),
]
PROP10 = [
    (4, 'Un locus del cromosoma 21 asociado a la respuesta al litio en 2.563 pacientes; en la validación prospectiva con 73 pacientes, '
        'los portadores de los alelos de buena respuesta recayeron menos (P107, 2016).'),
    (4, 'La variabilidad diaria del ánimo, registrada con una aplicación, separó el trastorno bipolar del límite; los '
        'cuestionarios semanales no (P297, 2016).'),
    (5, 'La conectividad entre ínsula anterior y núcleo accumbens como endofenotipo, con una precisión del 68,75 % en 80 personas '
        '(P299, 2021).'),
    (4, 'Microbiota, metabolitos del suero y conectividad cerebral cambian juntos en la depresión bipolar sin medicación; es un '
        'estudio transversal sin grupo unipolar (P205, 2022).'),
    (4, 'La manía repetida se asoció a adelgazamiento cortical prefrontal en 307 pacientes con dos resonancias; el '
        'adelgazamiento global no se aceleró (P1315, 2022).'),
]
OPEN10 = [
    (4, 'Clasificadores de conversión. Uno de RM funcional predijo la conversión en 92 pacientes con depresión mayor, 23 de los '
        'cuales pasaron a bipolar, sin validación externa (P114, 2024).'),
    (4, 'Multiómica. Un panel de bacterias, virus y metabolitos discriminó con un área bajo la curva de 0,986 en 90 pacientes y '
        '30 controles, sin validación externa (P249, 2026).'),
    (2, 'Psiquiatría transdiagnóstica. En 111 estudios, la calidad fue en general baja y la definición del término, inconsistente '
        '(P286, 2019).'),
    (4, 'Test de respuesta al litio. El locus explica una parte pequeña de la respuesta; hoy no hay un test genético (P107, 2016).'),
    (2, 'Neuroprogresión cognitiva. A 8,9 años, la cognición cambió igual que en los controles (P1324, 2022); el debate de '
        '2023–2024 no resuelve si un subgrupo progresa (P1317–P1323).'),
    (2, 'Demencia y litio. El TB casi triplica el riesgo de demencia (OR 2,96) y el litio se asocia a la mitad (OR 0,51), '
        'con estudios solo observacionales (P1316, 2020).'),
]


def chap10cover(n, part):
    return _cover(n, part, '10', 'Biología y marcadores',
                  'Ochenta y siete láminas sobre genética clásica y molecular, neuroimagen, neuroprogresión, biología comparada con la depresión unipolar, microbiota y biomarcadores digitales del trastorno bipolar.',
                  '¿Qué sabemos de la biología del trastorno bipolar, y sirve ya algún marcador para diagnosticar o elegir tratamiento?',
                  'Los hallazgos de grupo no son pruebas individuales. Cada lámina declara el tamaño de su muestra y si su resultado se ha '
                  'validado fuera de ella.', IDEAS10, MAP10, 112)


def chap10synth(n, part):
    return _synthpage(n, part, '10', 'biología y marcadores',
                      'Lo establecido es genético y de grupo; lo abierto, la utilidad clínica de cualquier marcador.',
                      EST10, PROP10, OPEN10,
                      ['Los grandes estudios genéticos (E4: P104–P106, P183) prevalecen sobre los estudios pequeños de imagen y ómica, que no '
                       'tienen validación externa. Ninguno permite hoy diagnosticar ni elegir tratamiento en un paciente concreto, y la '
                       'heredabilidad no es un riesgo individual.'])


# ================================================================== capítulo 11 · leer la evidencia y las guías
MAP11 = [
    [('Leer la evidencia', BLUE, [(113, 'Moduladores y tratamiento: capa separada', 'I'),
                                  (114, 'Intervenciones psicosociales: línea y evidencia', 'F · E · I'),
                                  ('psytrials1', 'Ensayos de psicoeducación y TCC', 'E · I'),
                                  ('psico22', 'Psicoeducación y adherencia, 2019–2022', 'E · I'),
                                  ('psytrials2', 'Ensayos de IPSRT y terapia familiar', 'E · I'),
                                  ('srtpract', 'Ritmos sociales en la práctica, 1997–2024', 'E · I'),
                                  ('nicepsy', 'La polémica NICE y la red de 2017', 'E · H · I'),
                                  ('chrono', 'Cronoterapia: sueño, fase y luz', 'E · F'),
                                  ('chronoisbd', 'Cronoterapia: revisión de la ISBD, 2019', 'E · I'),
                                  (115, 'Cómo leer la evidencia farmacológica', 'I · E · G'),
                                  (116, 'Cuando los ensayos discrepan', 'F · I'),
                                  ('thermoguide', 'El termómetro de discrepancia', 'I · E'),
                                  (117, 'Qué es un estabilizador: Ghaemi, 2001–2022', 'E · I'),
                                  ('phelpsrx', 'Phelps: tratar el espectro medio', 'E · I')])],
    [('Fichas y guías', OCHRE, [(118, 'Mapa de autorizaciones', 'F · I'),
                                ('guidehist', 'Guías de 1994 a 2014', 'E · I'),
                                ('guidecomp', 'NICE, CANMAT y WFSBP en 2014', 'F · I'),
                                ('guide69', 'Guías WFSBP y CINP, 2002–2020', 'F · E'),
                                ('wpa2', 'WPA 2002: tratamiento, edad y costes', 'E · I'),
                                (119, 'Posición en las guías por fase', 'F · I · G'),
                                (120, 'Jerarquía CANMAT/ISBD 2018', 'F · I'),
                                (121, 'Primera línea según la población', 'F · I'),
                                (122, 'Guía de la BAP, 2016', 'F · E'),
                                (123, 'Guía RANZCP, 2020', 'F · H · I'),
                                ('guidemetro', 'Mapa de metro de las guías, 2002–2026', 'F · E · G'),
                                ('guias25', 'Corea, Veteranos de EE. UU. e India, 2022–2025', 'E · I')]),
     ('Integrar', NAVY, [(124, 'Antes de elegir: un mapa de preguntas', 'I')])],
]

IDEAS11 = [
    ('1 · Afinidad, ocupación, respuesta y prevención',
     'La ocupación D2 de la asenapina cae del 79 % a las 3–4 horas al 38 % a las 15 horas, y la de la quetiapina de liberación '
     'inmediata, del 50 % en el pico al 7 % en el valle (D11; D05). Ninguna de esas cifras define un umbral de eficacia, y un ensayo '
     'agudo no informa sobre la prevención.', 115),
    ('2 · Una línea de guía no es un recuento de ensayos',
     'CANMAT/ISBD 2018 mantiene el litio en primera línea en la depresión bipolar I aunque el único ensayo grande con placebo fue '
     'negativo, con una litemia media de 0,61 mEq/L, y la lamotrigina pese a ensayos negativos en el objetivo primario: cuatro '
     'según la guía y cinco en el análisis conjunto, que no da por positivo el de 1999 (P91, 2018; P348, 2008).', 116),
    ('3 · Las guías discrepan por fecha y por método',
     'En la depresión bipolar, NICE (2014) ofrece fluoxetina con olanzapina o quetiapina; la BAP (2016) considera quetiapina, '
     'lurasidona u olanzapina (P300); la RANZCP (2020) antepone los estabilizadores a los antipsicóticos (P136).', 122),
]

EST11 = [
    (1, 'La psicoeducación es primera línea en el mantenimiento (nivel 2), y ninguna psicoterapia tiene evidencia específica en '
        'la manía aguda (P91, 2018).'),
    (1, 'En la depresión bipolar II, la quetiapina es la única primera línea; en la depresión de la infancia y la adolescencia, la '
        'lurasidona (P91, 2018).'),
    (1, 'Ante rasgos mixtos DSM-5 no hay ningún fármaco en primera línea (P142, 2021).'),
    (1, 'NICE (2014) y la BAP (2016) coinciden en el litio como primera línea a largo plazo (P300, 2016).'),
    (1, 'La RANZCP sitúa el litio en primera posición y deja la olanzapina fuera de las elecciones por su riesgo metabólico, pese '
        'a su eficacia (P136, 2020).'),
    (3, 'Psicoeducación de grupo, TCC individual y terapia familiar redujeron las recaídas; el ensayo mayor de TCC, con 253 '
        'pacientes, fue negativo (L13, 2007).'),
    (2, 'En una red de 41 ensayos, solo las intervenciones para cuidadores redujeron las recaídas (RR 0,61), y ninguna, los síntomas '
        'depresivos (P903, 2017). En otro metaanálisis, la terapia individual redujo ambos, con certeza moderada y baja (P1493, 2016).'),
    (2, 'Cronoterapia (ISBD): la luz brillante y la IPSRT reúnen más ensayos; la privación de sueño responde rápido; la terapia de oscuridad y la TCC del insomnio dependen de un ensayo cada una; todas se usan como complemento (P853, 2019).'),
]
PROP11 = [
    (6, 'Para Ghaemi, estabilizador es lo que previene episodios: litio, valproato, carbamazepina y lamotrigina, no los '
        'antipsicóticos por su indicación (L01, 2008); en 2019 retira la preferencia por la lamotrigina (L03).'),
    (6, 'Distinguir el efecto sintomático del modificador de la enfermedad; los ensayos de retirada aleatorizada darían falsos '
        'positivos de mantenimiento (P246, 2022).'),
    (6, 'Dos familias de estabilizadores, por segundos mensajeros (litio y anticonvulsivos) o por monoaminas (antipsicóticos '
        'atípicos), sin una terapia ideal única (P279, 2002).'),
    (6, 'Phelps propone en el espectro medio lamotrigina primero y litio a dosis bajas, con litemias de 0,7 mEq/L o menos '
        '(L17, 2016).'),
]
OPEN11 = [
    (1, 'Incoherencias de la propia guía. La psicoeducación es nivel 2 en la tabla y nivel 1 en el texto; la terapia de ritmos '
        'sociales en depresión, nivel 2 en la tabla y 3 en el texto (P91, 2018).'),
    (6, 'Por qué difieren las guías: consenso frente a metaanálisis, fecha del análisis, selección de estudios y política '
        'sanitaria (P248, 2024).'),
    (6, 'Mantenimiento enriquecido. El diseño de retirada estima el efecto de seguir con el fármaco en quien ya respondió, y no se '
        'extrapola a los no respondedores (D05, D08, D11, D12).'),
    (1, 'Algoritmos sin grados. Los algoritmos bipolares de la RANZCP no llevan grados de evidencia, y el de estados mixtos es '
        'extrapolación y experiencia clínica (P136, 2020).'),
    (1, 'Antidepresivos: la guía VA/DoD de 2023 no se pronuncia, ni solos ni añadidos, por pruebas insuficientes (P1362).'),    (2, 'Psicoterapia en grupo: la psicoeducación reduce las recaídas (OR 0,43) y la TCC no demostró efecto (P1365, 2022).'),
    (4, 'Privación de sueño y genotipo HTR2A: respuesta del 81 % en T/T y del 41 % en T/C; 80 pacientes (P1495, 2008).'),
    (1, 'Luz y rTMS: la guía VA/DoD de 2023 las sugiere como añadidos en la depresión bipolar, con recomendación débil (P1362).'),
]


def chap11cover(n, part):
    return _cover(n, part, '11', 'Leer la evidencia y las guías',
                  'Veintisiete láminas sobre la psicoterapia y la cronoterapia con sus ensayos, y sobre cómo se lee un ensayo, una ficha técnica y una guía antes de los fármacos.',
                  '¿Cómo se pasa de un ensayo a una recomendación, y por qué las guías no siempre coinciden?',
                  'Esta capa no prescribe. Ordena las preguntas que preceden a cualquier elección: fase, objetivo, polo a prevenir, '
                  'evidencia, autorización, exposición y seguridad.', IDEAS11, MAP11, 124)


def chap11synth(n, part):
    return _synthpage(n, part, '11', 'cómo leer evidencia y guías',
                      'Lo establecido son las recomendaciones con grado y los metaanálisis; lo propuesto, qué cuenta como estabilizador; lo abierto, por qué difieren las guías.',
                      EST11, PROP11, OPEN11,
                      ['Para la línea de un fármaco prevalece la guía más reciente con grados explícitos (E1: CANMAT/ISBD 2018 y sus '
                       'actualizaciones de 2021 y 2023), leída por fase y población. Las discrepancias con NICE 2014, la BAP 2016 y la RANZCP '
                       '2020 se explican por fecha y método; el atlas las muestra sin promediarlas.'])


for _f in (chap9cover, chap9synth, chap10cover, chap10synth, chap11cover, chap11synth):
    _f.nofix = True


# ───────────────────────── Capítulo 12 · Eficacia por fase ─────────────────────────

MAP12 = [
    [('Fase aguda', BLUE, [(125, 'Manía aguda: magnitud comparada', 'E · I'),
                           (128, 'Fase aguda: número necesario a tratar', 'E · G · I'),
                           ('maniatrials', 'Manía aguda: ensayos frente a placebo y respuesta', 'E · G'),
                           ('fk_mania', 'Manía aguda: grados según Fountoulakis (2015)', 'E · I'),
                           (129, 'Depresión bipolar: qué separa del placebo', 'E · F · I'),
                           ('depresstrials', 'Depresión bipolar: ensayos frente a placebo y litio', 'E · G'),
                           ('fk_dep', 'Depresión bipolar: grados según Fountoulakis (2015)', 'E · I'),
                           ('nma69', 'Redes: manía 2022 y depresión 2024', 'E · I'),
                           ('redes26', 'Redes por dosis de 2026: depresión, mixtos y manía', 'E · I')]),
     ('Cursos ilustrativos', OCHRE, [(134, 'Curso 17 · Mantenimiento con litio: antes y después', 'G · E · I'),
                                     (135, 'Curso 18 · Lamotrigina: titulación y prevención depresiva', 'G · E · I'),
                                     ('ltgstab', 'Lamotrigina y anticonvulsivos: qué es un eutimizante', 'E · I')])],
    [('Mantenimiento', TEAL, [(130, 'Mantenimiento: prevención por polaridad', 'E · I'),
                              (131, 'Índice de polaridad de los tratamientos de mantenimiento', 'E · I'),
                              (132, 'Brújula preventiva: manía frente a depresión', 'E · G · I'),
                              (133, 'Mantenimiento: tiempo hasta la recaída y NNT', 'E · G · I'),
                              ('maintain', 'Profilaxis: ensayos frente a placebo y fuerza de la evidencia', 'E · G'),
                              ('polthermo', 'Termómetro: prevención por polo', 'E · G · H'),
                              ('fk_maint', 'Mantenimiento: polaridad y viraje según Fountoulakis (2015)', 'E · I')]),
     ('Mecanismo antidepresivo', PURPLE, [('fkcircles', 'Depresión bipolar: el modelo de círculos de Fountoulakis', 'H · E'),
                                          ('fkreceptors', 'Perfil de receptores con y sin eficacia', 'E · I')])],
]

IDEAS12 = [
    ('1 · La manía tiene más opciones eficaces que la depresión',
     'En la red de Cipriani (68 ensayos, 16.073 participantes, 3 semanas), diez de los trece fármacos estudiados superaron al placebo, '
     'desde −0,56 del haloperidol hasta −0,20 del valproato y la ziprasidona; lamotrigina, gabapentina y topiramato no lo superaron '
     '(P83, 2011). La red de 2022 suma cariprazina, paliperidona y tamoxifeno (P559), y un ensayo de 2024, la iloperidona (P1442).', 125),
    ('2 · En la depresión, pocas moléculas separan del placebo',
     'Con confianza moderada, olanzapina-fluoxetina, quetiapina, olanzapina, lurasidona, lumateperona, cariprazina y lamotrigina '
     'superaron al placebo, con DME de 0,41 a 0,16 (P84, 2023). Los ensayos de aripiprazol y de ziprasidona fueron negativos '
     '(D09; D12). En el bipolar II, los antipsicóticos que han superado al placebo son la quetiapina y la lumateperona (P1444, 2008; P266, 2021).', 129),
    ('3 · Prevenir no equivale a prevenir los dos polos',
     'El litio supera a los anticonvulsivos en la prevención de la manía (RR 0,66), sin diferencias en la depresiva (P88, 2014). '
     'La lamotrigina previene la depresión (57 % frente a 45 % sin intervención al año), no la manía (D04).', 130),
]

EST12 = [
    (2, 'En la manía aguda, los antipsicóticos agrupados superaron a los estabilizadores, y el haloperidol, la risperidona y la '
        'olanzapina encabezaron la magnitud del efecto (P83, 2011).'),
    (2, 'En la depresión bipolar, el NNT frente a placebo fue de 5 con lurasidona, 6 con quetiapina, 10 con olanzapina y 12 con '
        'cariprazina; aripiprazol y ziprasidona no alcanzaron significación. La red la financió el fabricante de la lurasidona '
        '(P85, 2021).'),
    (2, 'En el mantenimiento (41 ECA, 9.821 participantes, 70,5 semanas de media), la superioridad frente a placebo se estima por '
        'separado para cualquier episodio, para la depresión y para la manía (P87, 2021).'),
    (3, 'En EMBOLDEN I, el litio no superó al placebo en la depresión bipolar: MADRS −13,60 frente a −11,81, p = 0,123 (D01).'),
    (3, 'Ninguno de los cinco ensayos de lamotrigina en depresión bipolar superó al placebo en su objetivo primario, aunque los '
        'datos individuales dan un RR de respuesta de 1,22–1,27 (D04).'),
    (2, 'En la manía, 13 fármacos superaron al placebo en 72 ensayos con 16.442 pacientes; aripiprazol, olanzapina, quetiapina '
        'y risperidona tuvieron menos abandonos (P559, 2022).'),
    (2, 'En la depresión bipolar, con confianza moderada, siete opciones superaron al placebo, de olanzapina-fluoxetina '
        '(DME 0,41) a lamotrigina (0,16) (P84, 2023).'),
    (2, 'El litio previene la manía frente a placebo (RR 0,52) y frente a los anticonvulsivos (RR 0,66), sin diferencias en la '
        'depresión frente a estos (P88, 2014).'),
]
PROP12 = [
    (2, 'Índice de polaridad: cociente entre el NNT para prevenir la depresión y el NNT para prevenir la manía. Va de 12,09 con '
        'risperidona a 0,40 con lamotrigina; el litio queda en 1,39 y la quetiapina en 1,14 (P89, 2012).'),
    (2, 'Valproato y oxcarbazepina quedan fuera del índice porque sus ensayos de mantenimiento fracasaron y no permiten un cálculo '
        'fiable (P89, 2012).'),
    (6, 'En la graduación de Fountoulakis (datos hasta 2014), trece fármacos tienen grado A en la manía aguda y cuatro en la '
        'depresión. La lamotrigina consta como preventiva de las dos polaridades, pero sus ensayos de mantenimiento y su índice '
        '(0,40) la sitúan sobre todo en la depresiva (L14; D04; P89).'),
    (7, 'Modelo de dianas (hipótesis que cruza afinidades de receptores con el resultado de los ensayos): recaptación de noradrenalina y agonismo 5-HT1A en el '
        'centro, y bloqueos 5-HT2A, muscarínico, D2/D3, α1 y D1 alrededor; la recaptación de serotonina no distingue a los eficaces (P322, 2012; P328, 2015).'),
]
OPEN12 = [
    (2, 'Nutracéuticos: en 28 ECA, ninguno superó al placebo en la depresión bipolar; certeza baja o muy baja (P1367, 2026).'),
    (4, 'Validez del índice. En 653 pacientes italianos, el índice medio de lo prescrito no difirió según la polaridad '
        'predominante, salvo con el criterio menos estricto; los autores piden estudios prospectivos (P90, 2021).'),
    (3, 'NNT de mantenimiento. En los diseños de retirada enriquecidos la recaída con placebo es alta (80,1 % en Tohen 2006), lo '
        'que abarata el NNT; no equivale al de iniciar el fármaco en un paciente no seleccionado (D07).'),
    (3, 'Cariprazina en mantenimiento. En MD-25, 17,9 % frente a 19,7 %, HR 0,89 (0,52–1,51), sin diferencia significativa (D10).'),
    (3, 'Escalas. YMRS y MRS no son intercambiables, y el cambio bruto de dos ensayos pivotales no se compara entre sí (D01–D13).'),
    (6, 'Riesgo de viraje. La graduación de 2014 lo marca para desipramina, imipramina y venlafaxina en la depresión aguda y para imipramina y '
        'perfenazina en el mantenimiento, y no para bupropión, escitalopram ni paroxetina (L14).'),
    (2, 'Redes por dosis de 2026. En la depresión bipolar, lamotrigina, quetiapina XR y lumateperona superaron al placebo en la '
        'puntuación y ninguno en la respuesta (P1342); con rasgos mixtos, lurasidona y lumateperona (P1344). A menor calidad, '
        'mayor efecto.'),
]


def chap12cover(n, part):
    return _cover(n, part, '12', 'Eficacia por fase',
                  'Veintiuna láminas sobre cuánto separan los fármacos del placebo en la manía, en la depresión y en la prevención, con los grados de evidencia de 2014 y un modelo de dianas.',
                  '¿Qué fármaco funciona en qué fase, cuánto, y qué polo previene?',
                  'La eficacia se lee por fase y por polo. Un antimaníaco no es por ello antidepresivo, y un fármaco que previene '
                  'recaídas no protege por igual de la manía y de la depresión.', IDEAS12, MAP12, 135)


def chap12synth(n, part):
    return _synthpage(n, part, '12', 'eficacia por fase',
                      'Lo establecido son los metaanálisis en red por fase; lo propuesto, el índice de polaridad; lo abierto, cómo leer el mantenimiento.',
                      EST12, PROP12, OPEN12,
                      ['En la fase aguda prevalecen las redes (E2) sobre el ensayo pivotal aislado: en la manía, '
                       'la red de 2022 (P559) actualiza la de 2011 (P83); en la depresión, la de 2023 (P84). En el mantenimiento prevalecen P87 y P88 sobre los ensayos de retirada '
                       'enriquecidos. El índice de polaridad (P89) es una propuesta: '
                       'la prescripción naturalista no lo siguió (P90) y falta validarlo con resultados clínicos.'])


# ───────────────────────── Capítulo 13 · Exposición y seguridad ─────────────────────────

MAP13 = [
    [('Mecanismo y exposición', PURPLE, [(136, 'Perfil receptorial y mecanismos', 'E · I'),
                                         ('kato22', 'Mecanismos: el modelo de Kato, 2022', 'E · H'),
                                         (137, 'Ocupación D2 y exposición en el tiempo', 'E · I · G'),
                                         (138, 'Titulación hasta la dosis de referencia', 'F · G'),
                                         (139, 'Interacciones que cambian la exposición', 'E · I · G')]),
     ('Vigilar', OCHRE, [(140, 'Monitorización: qué se controla y cuándo', 'F · I'),
                         (141, 'Seguridad: alertas por fármaco y carga motora', 'E · I'),
                         ('adherence', 'Adherencia al litio: cifras y motivos', 'E · I'),
                         ('lai26', 'Antipsicóticos inyectables de liberación prolongada', 'E · H · I'),
                         ('lithcreat', 'Litio, productividad y creatividad', 'E · I')])],
    [('Seguridad y elección', GREEN, [(142, 'Seguridad, tolerabilidad y viraje por fármaco', 'F · I'),
                                      (143, 'Antipsicóticos en depresión bipolar: NNT y juicio de experto', 'E · H'),
                                      (144, 'Carga metabólica y endocrina comparada', 'E · F · I'),
                                      ('metab4', 'Peso de cuatro antipsicóticos nuevos, 2012', 'E · I'),
                                      ('metab24', 'Metabolismo en red: 41 ensayos del TB, 2024', 'E · I'),
                                      (145, 'Seguridad reproductiva, anticoncepción y periparto', 'F · E · I')]),
     ('Integrar', NAVY, [(146, 'Fichas sintéticas por fármaco · 1', 'F · E'),
                         (147, 'Fichas sintéticas por fármaco · 2', 'F · E'),
                         (148, 'Hoja longitudinal farmacológica del caso', 'I')])],
]

IDEAS13 = [
    ('1 · Afinidad, ocupación y semivida no son lo mismo',
     'Los umbrales de ocupación D2 de Kapur (más del 65 % para la respuesta, del 72 % para la hiperprolactinemia y del 78 % para los '
     'síntomas extrapiramidales) proceden de primeros episodios psicóticos con haloperidol y no son objetivos en la manía (D13).', 137),
    ('2 · La exposición cambia con la comedicación',
     'La carbamazepina reduce un 73 % el AUC del aripiprazol (D03) y el valproato casi duplica la semivida de la lamotrigina (D02). '
     'Al retirar el inductor o el inhibidor, el efecto se invierte y la pauta debe revisarse.', 139),
    ('3 · El peso decide la adherencia',
     'En 6–8 semanas, el aumento de peso frente a placebo fue de 2,88 kg con olanzapina, 1,17 con quetiapina y 0,65 con '
     'cariprazina; con lurasidona (0,34) y aripiprazol (0,20) el intervalo incluye el cero (P85, 2021).', 144),
]

EST13 = [
    (1, 'NICE CG185 (2014) pide litemia semanal hasta estabilizar y trimestral el primer año, y en los antipsicóticos, peso semanal '
        'seis semanas y control metabólico en la semana 12 y después al menos anual (D01; D05–D11).'),
    (1, 'El riesgo de viraje se concentra en los antidepresivos y estimulantes, con impacto importante para tricíclicos y '
        'anfetaminas; la mayor carga de seguridad en el mantenimiento, en clozapina, olanzapina y haloperidol (P91, 2018).'),
    (3, 'La acatisia afectó al 27,5 % y al 21,4 % de los pacientes con aripiprazol en los dos ensayos de Thase en depresión '
        'bipolar (D09).'),
    (3, 'Con etinilestradiol y levonorgestrel, el AUC de la lamotrigina bajó a 0,48; en la semana sin comprimidos, los valles se '
        'duplicaron aproximadamente (D04).'),
    (4, 'La ficha del valproato, con datos de madres con epilepsia en monoterapia, da un ≈11 % de malformaciones mayores frente al '
        '2–3 % de la población general, y retrasos del desarrollo temprano hasta en el 30–40 % (D02).'),
    (6, 'En una revisión de 25 estudios de 1976 a 2003, la mediana de falta de adherencia al litio fue del 42 % (Perlick 2004, '
        'según L13).'),
    (2, 'En la depresión bipolar, el aumento de peso frente a placebo en 6–8 semanas fue de 2,88 kg con olanzapina, 1,17 con '
        'quetiapina y 0,65 con cariprazina; con lurasidona y aripiprazol, el intervalo incluye el cero (P85, 2021).'),
    (2, 'Los bipolares, sobre todo en depresión, son más vulnerables que los pacientes con esquizofrenia a los trastornos del '
        'movimiento agudos: con haloperidol, NND de acatisia de 4 frente a 7 (P677, 2008).'),
]
PROP13 = [
    (6, 'El efecto «antidepresivo» de los antipsicóticos sería sobre todo antimixto, porque la mayoría de las depresiones bipolares '
        'serían mixtas. Ningún ensayo lo ha contrastado (L03, 2019).'),
    (6, 'La olanzapina sola aportaría unos 2 puntos de MADRS, por sueño y apetito, y la sedación de la quetiapina pudo romper el '
        'ciego y sobrestimar su efecto (L03, 2019). En el ensayo, la diferencia de la olanzapina fue de 3,1 puntos (P255, 2003).'),
    (6, 'En la depresión bipolar aguda, por el riesgo metabólico de quetiapina y olanzapina-fluoxetina, Ghaemi recomienda '
        'lurasidona, aripiprazol o ziprasidona (L03, 2019, cap. 19); los ensayos de aripiprazol y ziprasidona no separaron del placebo (D09; D12).'),
    (6, 'Modelo de Kato: el litio actuaría sobre el calcio intracelular, los antiepilépticos sobre la excitabilidad y los antipsicóticos antidepresivos sobre 5-HT2 y 5-HT7 en circuitos emocionales. Es una hipótesis integradora sin prueba clínica directa (P856, 2022).'),
]
OPEN13 = [
    (3, 'Pramipexol. En PAX-BD (39 pacientes resistentes), d −0,72 sin significación a las 12 semanas (p = 0,087), ventaja a las 36 '
        'y más hipomanía a las 12 (P243, 2025).'),
    (3, 'NNT en depresión. Proceden de ensayos de 6–8 semanas con poblaciones y objetivos distintos; no ordenan la eficacia en el '
        'mantenimiento (P265, 2019; P266, 2021).'),
    (3, 'Samidorfano. Con olanzapina redujo la ganancia de peso (+4,21 % frente a +6,59 %) en esquizofrenia, sin datos bipolares '
        'directos (D07).'),
    (1, 'Exposición paterna al valproato. El PRAC concluyó en junio de 2026 que los estudios son inconsistentes y la causalidad '
        'incierta, y mantuvo las medidas de 2024 (D02).'),
    (4, 'Inyectables frente a orales: RR 0,46–0,63 en estudios observacionales, con GRADE bajo (P1352, 2026).'),
]


def chap13cover(n, part):
    return _cover(n, part, '13', 'Exposición y seguridad',
                  'Diecinueve láminas sobre receptores, exposición, interacciones, monitorización, seguridad y adherencia, con las fichas sintéticas y la hoja de caso.',
                  '¿Qué determina la exposición al fármaco y qué riesgos condicionan su elección?',
                  'Afinidad, ocupación y concentración son capas distintas. La seguridad se lee como alerta dominante por fármaco y '
                  'como carga acumulada en el mantenimiento, no como un porcentaje de ensayo trasladado a cada persona.',
                  IDEAS13, MAP13, 148)


def chap13synth(n, part):
    return _synthpage(n, part, '13', 'exposición y seguridad',
                      'Lo establecido son la monitorización, las interacciones y las alertas; lo propuesto, la lectura de experto de los ensayos; lo abierto, los fármacos y las poblaciones sin datos suficientes.',
                      EST13, PROP13, OPEN13,
                      ['En la seguridad prevalecen la ficha técnica vigente y las decisiones de las agencias (PRAC, 2026, en el valproato) '
                       'sobre las cifras de ensayo, que describen frecuencias en poblaciones seleccionadas. En el peso, la red P85 (E2) '
                       'ordena el gradiente a corto plazo, y el peso a largo plazo no se infiere de ella. Los juicios de Ghaemi (L03) '
                       'acompañan a los NNT como opinión de experto fechada.'])


# ───────────────────────── Capítulo 14 · Monografías farmacológicas ─────────────────────────

MAP14 = [
    [('Asenapina', BLUE, [(126, 'Evidencia, autorizaciones y discurso', 'E · F · G · I'),
                          (127, 'Origen, receptorama y depresión', 'E · F · H · I')]),
     ('Litio', RED, [('lithhist', 'Litio: del urato a la profilaxis, 1800–1976', 'E · I'),
                     (('lidose', 'lithrev22'), 'Litemia por polo, 2022', 'E · I'),
                     (('lithtime', 'lithprax'), 'De Cade a los ensayos pragmáticos', 'E · F · G · H · I'),
                     (('lithcirc', 'lit26'), 'Cronotipo, riñón y cognición', 'E · H · I')]),
     ('Antiepilépticos', OCHRE, [(('valtime', 'valed'), 'Valproato: de Pope a EURAP; PRAC', 'E · F · G · H · I'),
                                 (('cbztime', 'cbzed'), 'Carbamazepina: de Okuma a Equetro', 'E · F · G · H · I'),
                                 (('lamotime', 'lamoed'), 'Lamotrigina: de 1999 a CEQUEL', 'E · F · G · H · I'),
                                 (('oxctime', 'oxced'), 'Oxcarbazepina: de Múnich a hoy', 'E · F · G · H · I')]),
     ('Otros mecanismos', PURPLE, [(('clontime', 'cloned'), 'Clonidina y dexmedetomidina', 'E · F · G · H · I'),
                                   (('tamtime', 'tamed'), 'Tamoxifeno: del NIMH al endoxifeno', 'E · F · G · H · I'),
                                   (('pramtime', 'prammed'), 'Pramipexol: de las series a PAX-BD', 'E · F · G · H · I'),
                                   (('thytime', 'thyed'), 'Tiroides: de Stancer a Walshaw', 'E · F · G · H · I')]),
     ('Orígenes', OCHRE, [('aedhist', 'Tres familias de psicofármacos', 'E · I')]),
     ('Combinaciones', PURPLE, [(('combtime', 'combed'), 'Fármacos añadidos; práctica real', 'E · F · G · H · I')])],
    [('Antipsicóticos', NAVY, [(('oftime', 'olzrec'), 'Olanzapina: seis ensayos y OFC', 'E · F · G · I'),
                               (('luratime', 'lurrec'), 'Lurasidona: añadida y dosis', 'E · F · G · I'),
                               (('aritime', 'arirec'), 'Aripiprazol: manía, no depresión', 'E · F · G · I'),
                               (('rsptime', 'rsprec'), 'Risperidona: manía y depósito', 'E · F · G · I'),
                               (('quettime', 'queted'), 'Quetiapina: manía, ensayo 144', 'E · F · G · H · I'),
                               (('ziptime', 'ziped'), 'Ziprasidona: manía y réplica juvenil', 'E · F · G · H · I'),
                               (('cloztime', 'clozed'), 'Clozapina: resistencia y registros', 'E · F · G · H · I'),
                               (('brextime', 'brexed'), 'Brexpiprazol: depresión mayor', 'E · F · H · I'),
                               (('cari', 'carifile'), 'Cariprazina: manía, depresión, ficha y discurso', 'E · F · G · H · I'),
                               ('lumabd', 'Lumateperona: depresión bipolar I y II', 'E · I')]),
     ('Antidepresivos', TEAL, [(('ssritime', 'ssried'), 'ISRS: seis fármacos y viraje', 'E · F · G · H · I'),
                               (('buptime', 'buped'), 'Bupropión: series y viraje', 'E · F · G · H · I'),
                               (('venltime', 'venled'), 'Venlafaxina: TB II y viraje', 'E · F · G · H · I'),
                               ('dxmbd', 'Dextrometorfano: memantina y Auvelity', 'E · F · H · I'),
                               ('offlab26', 'Sin indicación en el TB: agomelatina y otros', 'E · F · I')])],
]

IDEAS14 = [
    ('1 · Lo probado: antimaníaco y preventivo',
     'Tras 549 pacientes en fase abierta y 253 aleatorizados, la asenapina redujo la recurrencia de cualquier episodio, HR 0,22 '
     '(0,11–0,43) (P321, 2018). En la red de antimaníacos, su DME fue −0,30, por debajo de haloperidol y risperidona (P83, 2011).', 126),
    ('2 · Solo la quetiapina tiene ensayos positivos en las tres fases',
     'Manía, depresión bipolar y mantenimiento; el mantenimiento en monoterapia descansa en un solo ensayo enriquecido '
     '(P353–P363). La lamotrigina previene la depresión, pero en la depresión aguda la monoterapia no separó del placebo '
     '(P341–P352).', 'quettime'),
    ('3 · Usar no es haber probado',
     'La oxcarbazepina lleva cuarenta años sin un ensayo con placebo positivo en el TB (P365–P377); la clozapina no tiene ninguno publicado '
     '(P390–P400). Tamoxifeno, pramipexol y hormona tiroidea se apoyan en ensayos pequeños o series, sin autorización en el TB.', 'oxctime'),
]

EST14 = [
    (3, 'Asenapina: antimaníaca en dos ensayos (P312, P313) y preventiva en una retirada aleatorizada, HR 0,22 (P321, 2018).'),
    (2, 'Litio: en 5 ECA de mantenimiento, RR de recaída 0,65 y de manía 0,62 (P334, 2004). En la depresión aguda, solo combinado '
        '(P854, 2022); prevenirla exigió litemias más altas (P561).'),
    (3, 'Quetiapina: positiva en manía, depresión y mantenimiento; el mantenimiento en monoterapia, con un solo ensayo enriquecido '
        '(P353–P363).'),
    (3, 'Lamotrigina: previene la depresión en el TB I; en la depresión aguda, la monoterapia no separó del placebo (P341–P352; D04).'),
    (3, 'Ziprasidona y cariprazina: antimaníacas (P378–P389; P580, P581). En la depresión bipolar, la ziprasidona fue negativa y la '
        'cariprazina separó con 1,5 mg en tres de cuatro ensayos del TB I (P884–P887; N74); la lumateperona, con 42 mg en el TB I y II, sola '
        'o añadida (P266, P889; N75).'),
    (3, 'Combinaciones: añadir un antipsicótico al litio o al valproato acelera la respuesta en la manía; un antidepresivo no aporta '
        '(P639–P649; P256).'),
    (4, 'Empezar el litio pronto se asoció a menos no respuesta (HR 0,87 tras el primer contacto; P863, 2014).'),
]
PROP14 = [
    (6, 'Asenapina antidepresiva: los manuales la emparentan con la mirtazapina y lo deducen de su receptorama (L07, 2008; L11, '
        '2010; L03, 2019). Dos análisis post hoc de mixtos son exploratorios (P316, P318).'),
    (6, 'Goodwin y Jamison llaman al litio «powerful antisuicide agent» (L13, 2007); los consensos italianos lo repiten (P302, '
        '2023; P303, 2025).'),
    (5, 'Clozapina: sin ensayos publicados con placebo; estudios abiertos en la manía resistente y cohortes que la sitúan junto al litio '
        '(P390–P400; P99).'),
    (5, 'Hormona tiroidea: series abiertas de levotiroxina a dosis suprafisiológicas muy favorables, frente a un ECA fallido en '
        'la depresión; en la ciclación rápida, un ensayo de 32 pacientes favoreció a la levotiroxina y no a la T3 (P634, 2018).'),
    (6, 'Antidepresivos en el TB: de «agentes habituales de primera línea» asociados a eutimizantes (L27, 2017) a «como mucho '
        'una opción coadyuvante» (L12, 2024), el mayor cambio entre dos ediciones de un mismo manual.'),
    (6, 'Lamotrigina en la depresión aguda: eficaz para Stahl, por la práctica más que por los ensayos (L07, 2008), ineficaz para '
        'Ghaemi (L03, 2019) y con una «A» en la tabla de Schatzberg (L12, 2024).'),
]
OPEN14 = [
    (3, 'Asenapina en la depresión bipolar: NCT01807741 se interrumpió en 2017; un subgrupo de 9 pacientes dio MADRS −19,8 '
        'frente a −3,8 con placebo (P1376, 2020).'),
    (2, 'Litio y suicidio. En 48 ECA del ánimo, unipolares y bipolares, OR 0,13 (0,03–0,66), con pocos eventos (P100, 2013); el '
        'mayor ECA diseñado para ello se detuvo por futilidad (P101, 2022).'),
    (3, 'Oxcarbazepina: cuarenta años de uso; el único ensayo con placebo, en la manía juvenil, fue negativo (P365–P377).'),
    (3, 'Brexpiprazol y cariprazina: dos ensayos negativos en la manía con brexpiprazol (P1443, 2021); el '
        'mantenimiento con cariprazina no separó del placebo (P583, 2024).'),
    (3, 'Tamoxifeno y pramipexol: ensayos pequeños positivos, sin replicación amplia ni autorización en el TB (P588–P606; '
        'P607–P623).'),
    (2, 'Prevención depresiva del litio. La revisión de 2022 la considera no aclarada en monoterapia (P854, E2), y la opinión de expertos la da por supuesta (P855, 2022, E6). Prevalece la revisión.'),
    (4, 'Riñón. Con litio a largo plazo, el 15,3 % desarrolló enfermedad renal crónica de grado 3 o más; sin enfermedad renal, el filtrado se recuperó al suspenderlo, y con ella no (P864, 2025). En mayores, HR 2,07 con litemias altas (P1353, 2026).'),
]


def chap14cover(n, part):
    return _cover(n, part, '14', 'Monografías farmacológicas',
                  'Ciento dos láminas: asenapina (dos), litio (once), cariprazina (cinco), lumateperona, dextrometorfano, veinte monografías de '
                  'cuatro láminas, una de orígenes y una de fármacos sin indicación en el TB.',
                  '¿Qué se ha probado de un fármaco, qué se ha autorizado y qué se dice de él, cada cosa con su fecha?',
                  'La monografía separa tres carriles que suelen mezclarse: los ensayos, las fichas y guías, y el discurso de los '
                  'manuales. El receptorama procede de una sola fuente, la ficha de la FDA.', IDEAS14, MAP14, 127)


def chap14synth(n, part):
    return _synthpage(n, part, '14', 'monografías farmacológicas',
                      'Lo establecido son los ensayos de manía, mantenimiento y combinación; lo propuesto, lo que solo tiene series o discurso; lo abierto, los fármacos con pocos ensayos.',
                      EST14, PROP14, OPEN14,
                      ['Prevalecen los ensayos (E2–E3) sobre las series y el discurso de los manuales. De las monografías, solo la quetiapina '
                       'tiene ensayos positivos en las tres fases. El efecto antidepresivo de la asenapina es opinión (L03, L07, L11); la señal '
                       'antisuicida del litio se trata en las pp. %d–%d (P100, P102, P862). En la prevención depresiva del litio prevalece '
                       'la revisión de 2022 (P854, E2: no aclarada) sobre la opinión de expertos (P855, E6).' % (PG('lisuic17') - 1, PG('lithiummyths'))])


for _f in (chap12cover, chap12synth, chap13cover, chap13synth, chap14cover, chap14synth):
    _f.nofix = True


# ───────────────────────── Capítulo 15 · Cursos farmacológicos ─────────────────────────

MAP15 = [
    [('Índice', NAVY, [(149, 'Láminas de curso farmacológico: índice en miniatura', 'G · E')]),
     ('Fase aguda y continuación', BLUE, [(150, 'Curso 19 · Quetiapina: depresión aguda y continuación', 'G · E · F'),
                                          (151, 'Curso 20 · Litio en depresión bipolar aguda: efecto incierto', 'G · E'),
                                          (153, 'Curso 22 · Olanzapina-fluoxetina en depresión bipolar I', 'G · E · F'),
                                          (154, 'Curso 23 · Cariprazina: respuesta depresiva sin prevención demostrada', 'G · E · F'),
                                          ('nc31', 'Curso 31 · Lurasidona: depresión aguda, prevención no demostrada', 'G · E'),
                                          ('nc32', 'Curso 32 · Lumateperona: depresión bipolar I y II', 'G · E · F')])],
    [('Manía aguda y prevención por polo', TEAL, [(152, 'Curso 21 · Aripiprazol: manía aguda y mantenimiento antimaníaco', 'G · E · F'),
                                    ('nc28', 'Curso 28 · Cariprazina: manía aguda sin prevención demostrada', 'G · E'),
                                    ('nc29', 'Curso 29 · Quetiapina: manía aguda y mantenimiento tras responder', 'G · E · F'),
                                    ('nc30', 'Curso 30 · Valproato y litio en la manía aguda', 'G · E'),
                                    (155, 'Curso 24 · Risperidona de acción prolongada: prevención por polo', 'G · E · F')]),
     ('Exposición', PURPLE, [(156, 'Curso 25 · Carbamazepina: autoinducción y exposición', 'G · E'),
                             (157, 'Curso 26 · Litio e interacción: ascenso de la litemia', 'G · E')])],
]

IDEAS15 = [
    ('1 · Cada curso ilustra un ensayo, no lo sustituye',
     'Cada carta separa lo calibrado, con su clave y su año, de lo esquemático: el orden y la forma de los episodios. El dato que '
     'ancla cada curso procede del dosier, como la respuesta del 57,6 % frente al 36,1 % con quetiapina en BOLDER I (D05).', 150),
    ('2 · La respuesta aguda no garantiza la prevención',
     'La cariprazina separó del placebo en la depresión (MD-56: −4,0 en la MADRS con 1,5 mg/d), pero en MD-25 no previno la '
     'recaída: HR 0,89 (0,52–1,51) con 3 mg/d (D10).', 154),
    ('3 · La exposición cambia sin cambiar la dosis',
     'La semivida de la carbamazepina pasa de unas 36 horas tras dosis única a 16–24 en administración repetida y a 9–10 con otros '
     'inductores (D03). Tiazidas, IECA/ARA-II, AINE y deshidratación pueden elevar la litemia (D01).', 156),
]

EST15 = [
    (3, 'Quetiapina: en la continuación tras responder, HR de recaída depresiva 0,43 y maníaca 0,75, con intervalo que incluye 1 '
        'en la maníaca (D05).'),
    (3, 'Litio en la depresión aguda: MADRS −13,60 frente a −11,81 (p = 0,123) y RR de respuesta 1,18 (0,99–1,41) en EMBOLDEN I '
        '(D01).'),
    (3, 'Aripiprazol: YMRS −12,0 frente a −9,7 en la manía; en el mantenimiento, HR maníaco 0,35 (0,16–0,75) y depresivo 0,81 '
        '(0,36–1,81) (D09).'),
    (3, 'Olanzapina-fluoxetina: respuesta del 56,1 % frente al 30,4 %, con manía emergente del 6,4 % frente al 6,7 % (p = 0,86) '
        '(P255, 2003; D07).'),
    (3, 'Risperidona de acción prolongada: menos recurrencias con elevación del ánimo (p < 0,001) y sin diferencia en las '
        'depresivas (p = 0,805) en el ensayo de Quiroz de 2010 (D08).'),
    (3, 'Manía aguda: respuesta del 58,9 % frente al 44,1 % con cariprazina (P581, 2015), del 53,3 % frente al 27,4 % con quetiapina '
        '(P354, 2005) y del 48 % con valproato y 49 % con litio frente al 25 % con placebo (P332, 1994).'),
    (3, 'Quetiapina tras responder, añadida a litio o valproato: cualquier episodio, HR 0,28 y 0,32 (P358, 2008; P359, 2009).'),
    (3, 'Depresión aguda: lurasidona, MADRS −15,4 frente a −10,7 (TE 0,51; P251, 2014); lumateperona 42 mg, −4,6 frente a placebo '
     'en el TB I y el TB II (P266, 2021).'),
]
PROP15 = [
    (1, 'Con litio, los vómitos, el temblor grosero, la ataxia o la confusión piden valoración urgente, con suspensión y litemia '
        '(D01; NICE CG185, 2014).'),
    (1, 'Cariprazina y olanzapina-fluoxetina se usan fuera de ficha en España en la depresión bipolar; la FDA las autoriza '
        '(D10; D07).'),
]
OPEN15 = [
    (3, 'Duración de la continuación. Con olanzapina-fluoxetina, la duración óptima tras la respuesta sigue sin definir (D07).'),
    (3, 'Litio en la depresión aguda. El intervalo del RR de respuesta (0,99–1,41) no permite afirmar ni descartar un efecto '
        '(D01).'),
    (3, 'Prevención depresiva. Aripiprazol y risperidona de acción prolongada protegen de la manía sin efecto depresivo '
        'demostrado (D09; D08).'),
    (3, 'Prevención tras la respuesta aguda. Cariprazina y lurasidona no separaron del placebo en sus ensayos de mantenimiento '
        '(P583, 2024; P796, 2017).'),
]


def chap15cover(n, part):
    return _cover(n, part, '15', 'Cursos farmacológicos',
                  'Trece cartas vitales y su índice: el efecto por fase y por polo de cada fármaco, dibujado semana a semana.',
                  '¿Cómo se ve en el curso de una persona lo que un ensayo mide en un grupo?',
                  'Las cartas no añaden evidencia. Traducen el resultado de los ensayos a una trayectoria semana a semana, con el '
                  'tratamiento, la carga adversa o la exposición en los carriles inferiores, para leer la fase, el polo y el tiempo a la vez.',
                  IDEAS15, MAP15, 157)


def chap15synth(n, part):
    return _synthpage(n, part, '15', 'cursos farmacológicos',
                      'Lo establecido es el ensayo que ancla cada curso; lo propuesto, las pautas y el uso fuera de ficha; lo abierto, la continuación y la prevención depresiva.',
                      EST15, PROP15, OPEN15,
                      ['Cada curso remite a un ensayo de su dosier y no permite comparar fármacos entre sí: para eso prevalecen los '
                       'metaanálisis de las pp. %d–%d. Para la exposición y la monitorización prevalecen la ficha y NICE CG185, '
                       'recogidas en las pp. %d–%d.' % (PG('chap12cover'), PG('chap13cover') - 1, PG('chap13cover'), PG('chap14cover') - 1)])


# ───────────────────────── Capítulo 16 · Resistencia y suicidio ─────────────────────────

MAP16 = [
    [('Resistencia', OCHRE, [(158, 'Resistencia al tratamiento: definiciones y niveles', 'F · H · E · G'),
                             (159, 'Estrategias en resistencia: combinación y clozapina', 'E · H'),
                             ('trbd69', 'Definición CINP 2020 y fármacos añadidos', 'F · E'),
                             ('trbd22', 'Ensayos con dos fracasos previos, 2022', 'E · I'),
                             ('jadtrd', 'Resistencia y diátesis bipolar, 2005', 'E · I'),
                             ('ketabd', 'Ketamina en la depresión bipolar, 2023–2024', 'E · I'),
                             ('tecbd', 'TEC en la depresión resistente y en la manía', 'E · I'),
                             ('eskbd', 'Esketamina: solo datos de práctica real', 'E · I'),
                             ('antiinf26', 'Antiinflamatorios añadidos, 2008–2023', 'E · H · I'),
                             (160, 'Curso 27 · Ciclación rápida y resistencia: de la combinación a la clozapina', 'G · E · H'),
                             ('nc33', 'Curso 33 · TEC en la depresión bipolar resistente', 'G · E'),
                             ('nc34', 'Curso 34 · Ketamina intravenosa añadida', 'G · E')]),
     ('Riesgo suicida', NAVY, [(161, 'Riesgo suicida: evaluación independiente en toda fase', 'E · I'),
                               (162, 'Suicidio en el trastorno bipolar: fase, momento y letalidad', 'E · G · I')])],
    [('Litio y suicidio', TEAL, [(163, 'Litio y suicidio: qué dicen ensayos y registros', 'E · I'),
                                 (164, 'Litio y suicidio: cifras fechadas, 1990–2025', 'E'),
                                 ('lisuic17', 'Metarrevisión de 1980 a 2017', 'E · I'),
                                 ('limort', 'Litio: mortalidad, suicidio, prevención y riñón', 'E · I'),
                                 (165, 'Litio: siete afirmaciones contra los mitos y un Delphi, 2023–2025', 'E · I')]),
     ('Plan de seguridad', GREEN, [(166, 'Cronograma de riesgo y plan de seguridad', 'E · G · I')])],
]

IDEAS16 = [
    ('1 · Antes de la resistencia, la pseudorresistencia',
     'El consenso define la depresión bipolar resistente como la falta de remisión sostenida 8 semanas tras dos ensayos adecuados, '
     'con dos monoterapias recomendadas o una monoterapia y una combinación. Antes se revisan diagnóstico, dosis, duración y '
     'adherencia (P98, 2019).', 158),
    ('2 · El riesgo se concentra en fases y momentos',
     'En Finlandia, el 79 % de los suicidios con bipolar I ocurrió en un episodio depresivo (P208, 1994). En Dinamarca, el riesgo '
     'fue máximo justo tras el ingreso y justo tras el alta (P209, 2004).', 162),
    ('3 · Litio: menos suicidios, pero no es una intervención de crisis',
     'En una revisión de 48 ECA en trastornos del ánimo, unipolares y bipolares, OR de suicidio frente a placebo 0,13 (0,03–0,66), '
     'con pocos eventos (P100, 2013); en el registro sueco, un 14 % menos de eventos en los periodos '
     'con litio (P102, 2017). Añadido a la atención habitual tras un evento reciente, no redujo los eventos repetidos (P101, 2022).', 163),
]

EST16 = [
    (2, 'En la depresión, el suicidio se asoció al intento previo (OR 4,84), la gravedad, la desesperanza, el abuso de sustancias, '
        'el sexo masculino, la ansiedad y el antecedente familiar (P29, 2013).'),
    (2, 'Las escalas de riesgo tienen un valor predictivo positivo agrupado del 5,5 % para el suicidio y del 26,3 % para la '
        'autolesión (P32, 2017).'),
    (2, 'Suicidio en el TB: 11,69 veces la tasa general en 25 estudios (P860, 2023); 14,4 en 2015 (P666), con otra medida.'),
    (4, 'En el registro danés, el riesgo absoluto de suicidio con TB fue del 4,8 % en mujeres y del 7,8 % en varones (P667, 2011).'),
    (2, 'Litio: en los ECA redujo la muerte por cualquier causa, OR 0,38 (P100, 2013); la metarrevisión de 1980–2017 lo halla '
        '«abrumadoramente» antisuicida (P862, 2017).'),
    (3, 'En BALANCE, el litio frente al valproato dio un HR de intervención por episodio de 0,71 (0,51–1,00) (D02).'),
    (4, 'Plan de seguridad con seguimiento telefónico tras urgencias: menos conducta suicida a 6 meses (3,03 % frente a 5,29 %) en '
        'una cohorte comparada (P103, 2018).'),
    (3, 'TEC en la depresión resistente: respuesta del 73,9 % frente al 35,0 % con fármacos, igual remisión y sin peor cognición '
        'general (P870–P872).'),
]
PROP16 = [
    (6, 'El litio debería ser la primera elección en el TB. En el Delphi, el acuerdo fue del 81–92 % en la prevención y del 84 % '
        'en el efecto antisuicida, sin acuerdo en la depresión ni en la manía agudas (P302, 2023; P303, 2025). Ambos con beca de '
        'Angelini Pharma.'),
    (6, 'Ghaemi calcula que el litio sería unas 90 veces más potente que los antidepresivos frente al suicidio (L05, 2015).'),
    (6, 'Optimizar el litio: mantenerlo en el nivel terapéutico más bajo de cada paciente, con vigilancia de niveles y efectos '
        'adversos (P272, 2025).'),
]
OPEN16 = [
    (3, 'Li+plus. En 519 veteranos tras un evento reciente, 65 frente a 62 eventos repetidos, HR 1,10 (0,77–1,55), con litemias '
        'bajas (0,54 y 0,46 mEq/L) y comorbilidad alta (P101, 2022).'),
    (2, 'Clozapina. En 15 estudios con 1.044 pacientes mejoraron manía, depresión, ciclación y psicosis, pero la mezcla de diseños '
        'impide estimar el efecto y los autores califican la evidencia de limitada (P99, 2015).'),
    (4, 'Mecanismo. La agresividad explicó estadísticamente un 21 % de la asociación entre litio y conductas suicidas en un estudio '
        'transversal, sin inferencia causal (P111, 2026).'),
    (5, 'Cifras antiguas. El 18,9 % de suicidio y los 3,2 frente a 0,37 eventos por 100 pacientes-año proceden de series no '
        'aleatorizadas y no estiman el mismo parámetro que los ECA (P260, 2000) [δ].'),
    (2, 'Ketamina en la depresión bipolar. Intravenosa y añadida al eutimizante, respuesta del 48 % frente al 5 % con placebo en 8 estudios con 235 pacientes, y viraje en el 2 % (P868, 2023); en la práctica real, el 30 %. Faltan ensayos de mantenimiento; la vía oral no separa el TB (P869, 2023). Una metarrevisión de 44 ECA da certeza baja y no separa el TB (P1341, 2024).'),
    (3, 'Resistencia con criterio estricto. Con dos fracasos previos solo hay doce ECA pequeños: pramipexol, 67 % frente a 20 %, y '
        'modafinilo, 43,9 % frente a 22,7 %; la TEC aumentó la respuesta, no la remisión (P1340, 2022).'),
    (4, 'Esketamina en la depresión bipolar: ningún ECA; cohortes con respuesta parecida a la unipolar y viraje sobre todo en el '
        'mantenimiento (P878–P881). La mayor cohorte está discutida (P882, 2026).'),
]


def chap16cover(n, part):
    return _cover(n, part, '16', 'Resistencia y suicidio',
                  'Veintidós láminas sobre la resistencia al tratamiento, los coadyuvantes, el riesgo suicida como capa transversal y el litio frente al suicidio.',
                  '¿Cuándo se puede llamar resistente a un cuadro, y cómo se vigila el riesgo suicida en cada fase?',
                  'La resistencia se declara después de descartar la pseudorresistencia (P98). CANMAT/ISBD pide valorar el riesgo '
                  'suicida en todas las visitas (P91). Ninguna escala predice el caso individual.',
                  IDEAS16, MAP16, 166)


def chap16synth(n, part):
    return _synthpage(n, part, '16', 'resistencia y suicidio',
                      'Lo establecido son los factores asociados y la señal del litio; lo propuesto, el litio como primera elección; lo abierto, la crisis y la clozapina.',
                      EST16, PROP16, OPEN16,
                      ['Resistencia: prevalece el consenso de 2019 (P98, E6). Litio y suicidio: prevalecen los metaanálisis de ECA, la '
                       'metarrevisión y el registro (P100, P862, E2; P102, E4) sobre las series (P260 [δ]); Li+plus (P101, E3) lo descarta '
                       'como intervención de crisis, no como prevención. Magnitud: P860 (E2, 2023) sobre P666. Ninguna escala predice el caso (P32).'])


# ───────────────────────── Apéndice · Lecturas, glosario y método ─────────────────────────

MAPAP = [
    [('Contexto', OCHRE, [(167, 'Adherencia, ciclación rápida histórica e instrumentos', 'E · F')]),
     ('Cotejo', PURPLE, [(168, 'Auditoría de los originales disponibles', 'F · E · I · H · G'),
                            (169, 'Cotejo del corpus aportado con PubMed', 'E · I')])],
    [('Referencia', BLUE, [(170, 'Glosario bilingüe y equivalencias de términos', 'F · I'),
                           (171, 'Lecturas recomendadas · artículos, 2002–2025', 'E'),
                           (172, 'Lecturas recomendadas · libros y material docente', 'E')])],
]

IDEASAP = [
    ('1 · La adherencia condiciona cualquier resultado',
     'En una gran base de datos estadounidense, cerca de la mitad de los pacientes no fue adherente al litio ni a los fármacos de '
     'mantenimiento en 12 meses; la falta de adherencia se asocia a recaída, hospitalización e intento de suicidio (P141, 2018).', 167),
    ('2 · Solo entra la cifra que respalda la fuente',
     'Las cifras que circulan en fuentes secundarias se cotejaron con el resumen publicado (P112–P177). La «mitad de los suicidios bipolares en '
     'estados mixtos» no figura en la revisión citada, que habla de los suicidios debidos a trastornos del ánimo (P175, 2014).', 169),
    ('3 · Convenciones frente a simplificaciones frecuentes',
     'Para el bipolar I basta un episodio maníaco, sin depresión obligatoria (N1). El eje único depresión-manía se sustituye por dos '
     'dimensiones que pueden coexistir, síntomas depresivos y activación, y se retiran las escalas implícitas sin calibrar.', 168),
]

ESTAP = [
    (4, 'En 86 pacientes de cuatro centros de veteranos, el algoritmo revisado de la Escala de estado interno tuvo un acuerdo '
        'moderado con el clínico para identificar episodios mixtos por autoinforme (P153, 2000).'),
    (5, 'En un estudio abierto con 14 cicladores rápidos, tres de los siete tratados con lamotrigina no tuvieron ningún episodio '
        'en un año; los autores lo consideran preliminar (P149, 2000).'),
    (2, 'El cambio diagnóstico del 36 % en 31 estudios de rediagnóstico del esquizoafectivo consta en el resumen; el tamaño '
        'muestral, no (P125, 2016).'),
    (4, 'La heredabilidad del esquizoafectivo del 82–85 % procede de la serie de gemelos de Maudsley (P129, 1999), no del estudio '
        'al que se atribuía (P128).'),
]
PROPAP = [
    (6, 'Hacia el año 2000, el litio se consideraba insuficiente para la mayoría de los cicladores rápidos, con valproato y '
        'carbamazepina como alternativas y la lamotrigina entre las opciones emergentes (P151, 2000).'),
    (1, 'La guía RANZCP ordena cada fase en acciones, desde el estilo de vida y la psicoeducación (P135; P136, 2020).'),
    (6, 'Los libros de Ghaemi se citan como opinión de experto fechada; las presentaciones del NEI, sin revisión por pares, como '
        'material docente cuyas cifras remiten a la fuente primaria (L01–L05).'),
]
OPENAP = [
    (6, 'La OR de 4,2 de suicidio con agitación y depresión no figura en la fuente citada, que no da razones de odds ni datos de '
        'suicidio (P176, 2007).'),
    (6, 'El trabajo sobre redes funcionales citado como metaanálisis es una revisión de 51 estudios sin síntesis cuantitativa '
        '(P168, 2025).'),
    (2, 'El número de ensayos doble ciego en el esquizoafectivo no es 6: la revisión cuenta 33 estudios, 14 de ellos aleatorizados '
        '(P130, 2010).'),
]


def chapApcover(n, part):
    return _cover(n, part, 'Ap.', 'Lecturas, glosario y método',
                  'Seis láminas de contexto, cotejo y referencia: adherencia, convenciones gráficas, cifras cotejadas, glosario y lecturas.',
                  '¿De dónde sale cada cifra del atlas y con qué criterio entra?',
                  'El apéndice documenta el método: qué se cotejó, qué cifras no se sostienen y cómo se citan los libros y el material docente. '
                  'Las lecturas no aportan cifras salvo donde una lámina las cita.', IDEASAP, MAPAP, 172)


def chapApsynth(n, part):
    return _synthpage(n, part, 'Ap.', 'lecturas, glosario y método',
                      'Aquí las columnas no gradúan hallazgos clínicos: recogen lo cotejado, el contexto y los criterios, y lo que no se sostiene. Los niveles E indican el diseño de la fuente cotejada.',
                      ESTAP, PROPAP, OPENAP,
                      ['Prevalece la cifra que respalda el resumen publicado o la fuente primaria; la que no tiene respaldo no entra en '
                       'el atlas (P112–P177). Las lecturas recomendadas '
                       'no aportan cifras salvo donde una lámina las cita.'],
                      labels=('Cotejado', 'Contexto y criterios', 'Cifras que no se sostienen'))


for _f in (chap15cover, chap15synth, chap16cover, chap16synth, chapApcover, chapApsynth):
    _f.nofix = True


# ───────────────────────── Capítulo 1 · Gramática, historia y fenomenología ─────────────────────────

MAP1 = [
    [('Criterios formales', NAVY, [(4, 'Gramática diagnóstica y límites', 'F'),
                                   (5, 'Precisiones temporales y terminológicas', 'F · E · I'),
                                   ('icddsm', 'CIE-10 frente a DSM-5 en 2015', 'F · E'),
                                   ('dsmhist', 'Del DSM-I al DSM-5, 1952–2013', 'H · E'),
                                   ('dsmicd11', 'DSM-5 y el borrador de la CIE-11', 'E · I'),
                                   ('energya', 'Energía o actividad en el criterio A', 'E · I'),
                                   ('aredoc', 'AREDOC: criterios con datos de pacientes', 'E · I'),
                                   ('adhypo', 'Hipomanía con antidepresivos', 'E · I'),
                                   ('ogasdsm', 'El DSM-5 revisado: logros y huecos', 'E · I'),
                                   (('melanch', 'depman17'), 'Melancolía: propuesta e historia', 'E · I · H')]),
     ('Historia, nosología y fenomenología', PURPLE, [(6, 'Línea histórica del concepto', 'E · H'),
                                       (7, 'Categorías y dimensiones: validez, utilidad y continuidad', 'E · I · G'),
                                       (24, 'Fenomenología más allá de los criterios', 'E · F')]),
     ('Matriz y geometría', BLUE, [((18, 20), 'Matriz fenomenológica: bandas A, B y C', 'I'),
                                   (21, 'Conectores entre perfiles y capas', 'I'),
                                   (22, 'Cartografía de dimensiones, no de gravedad', 'G · I · E'),
                                   (23, 'La identidad se conserva al cambiar de plano', 'G · I')]),
     ('Manía unipolar y psicótica', RED, [('umhist', 'Historia, familia y mortalidad (2015)', 'E · I'),
                              ('umcomm', 'Nueve encuestas poblacionales (2019)', 'E · I'),
                              ('umclin', 'India e Italia (2021–2025)', 'E · I'),
                              ('psicoman', 'Manía psicótica y pronóstico', 'E · I'),
                              ('psicodim', 'Psicosis maníaca frente a esquizofrenia', 'E · I'),
                              ('spot', 'SPOT: observar en planta (2024)', 'E · I'),
                              ('prodman', 'Pródromo y riesgo de manía', 'E · I')])],
    [('Clínica clásica (Goodwin y Jamison)', RED, [('maniamood', 'Manía: síntomas afectivos y cognitivos', 'E · I'),
                                                   ('maniabehav', 'Manía: actividad, conducta y psicosis', 'E · I'),
                                                   (('maniastages', 'maniman18'), 'Manía: fases y manuales clásicos', 'E · I'),
                                                   (('bpdepsx', 'perlis09'), 'Depresión bipolar: síntomas, subtipos y estabilidad', 'E · I')]),
     ('Estructura factorial de la manía', RED, [('martino20', 'Doce estudios factoriales (2020)', 'E · I'),
                                                ('sato02', 'Cuatro subtipos de manía (2002)', 'E · I'),
                                                (('epiman', 'mvas01'), 'EPIMAN: clínico y paciente', 'E · I'),
                                                (('gpinto03', 'schn88'), 'Dimensiones; manía de Schneider', 'E · I')]),
     ('Manía confusional y catatonía', RED, [('delmania', 'Concepto, historia y tratamiento', 'E · I'),
                                           ('nmdadm', 'Encefalitis anti-NMDAR (2020)', 'E · I'),
                                           ('catman77', 'Catatonía en 123 maníacos (1977)', 'E · I')]),
     ('Vivencia, fronteras y temperamento', GREEN, [(26, 'Vivencia y tiempo vivido en la depresión', 'I · E · H'),
                               (27, 'Fenomenología diferencial y frontera con el trastorno límite', 'F · E · I'),
                               (25, 'Bipolos de síntomas: depresión y manía en espejo', 'I · G'),
                               (28, 'Temperamentos afectivos', 'E · H · I')]),
     ('Mundo vivido del espectro', BLUE, [(('fenminkow', 'fenclock'), 'Tiempo vivido en la manía: Minkowski, Binswanger, entrevistas', 'H · E · I'),
                                          ('fenbody', 'Cuerpo, temple y mundo en la manía', 'E · H · I'),
                                          (('fenother', 'sassint'), 'El otro, el yo; intersubjetividad', 'E · H · I'),
                                          ('fentypus', 'Typus melancholicus', 'E · H · I'),
                                          ('fenmixed', 'Estados mixtos y transiciones', 'E · H · I'),
                                          ('fenmatrix', 'Matriz de estatuto', 'I')])],
]

IDEAS1 = [
    ('1 · El bipolar I no exige depresión',
     'Basta un episodio maníaco; el episodio depresivo mayor es frecuente, pero no es requisito. La psicosis durante una elevación '
     'sindrómica sitúa el episodio en la manía, no en la hipomanía (N1; N4).', 4),
    ('2 · Validez y utilidad no son lo mismo',
     'La mayoría de los trastornos no muestra fronteras naturales, pero muchas categorías son útiles porque informan sobre curso, '
     'respuesta y etiología (P72, 2003). Controlados los sesgos, solo un 14 % de los hallazgos taxométricos sería taxónico, y '
     'ninguno convincente en los trastornos del ánimo (P73, 2012).', 7),
    ('3 · La fenomenología desborda los criterios',
     'En la manía, los rasgos mixtos van del 20 al 80 % según la definición, y la catatonía afectó a 19 de 61 ingresados (P193, '
     '2022; P200, 1998), frente al 9 % en 74 estudios, más alta cuanto menor la muestra (P680, 2018). De 100 personas con depresión mayor, 96 refirieron alguna experiencia temporal anómala (P65, 2017).', 24),
]

EST1 = [
    (1, 'El bipolar II exige al menos un episodio hipomaníaco y uno depresivo mayor, y ningún episodio maníaco. La ciclotimia '
        'del DSM-5-TR exige dos años de síntomas subumbrales; la CIE-11 admite periodos hipomaníacos umbral (N1; N3).'),
    (1, 'La ciclación rápida es un modificador de curso: cuatro o más episodios en 12 meses, sin contar los cambios horarios. '
        'En la depresión con características mixtas, la irritabilidad, la distraibilidad y la agitación no cuentan (N1; N3; N4).'),
    (2, 'Casi ningún trastorno tiene fronteras naturales, pero muchas categorías son útiles por lo que informan del curso y la '
        'respuesta (P72, 2003). Corregidos los sesgos, el 14 % de los hallazgos taxométricos es taxónico, y ninguno en los '
        'trastornos del ánimo (P73, 2012).'),
    (2, 'La catatonía aparece en el 9,0 % de las muestras clínicas (74 estudios), más en las pequeñas (P680, 2018).'),
    (5, 'En las series de 1965 a 2005, la irritabilidad (71 %) superó a la euforia (63 %), y el 61 % de los maníacos tenía o había '
        'tenido psicosis (L13, 2007).'),
    (4, 'La psicosis en la depresión se asoció al bipolar I (OR 4,61; 4.724 sujetos), no al II (OR 1,05) (P234, 2007); la psicosis '
        'y la variación diurna orientan hacia la bipolaridad (P683, 2008; P684, 2011).'),
    (2, 'Ciclotímico e irritable puntúan menos en sanos que en unipolares, y menos en estos que en bipolares; el hipertímico es '
        'mayor en los sanos (P687, 2016; 26 estudios).'),
    (2, 'En la depresión, el tiempo se vive más lento (g = 0,66) sin peor juicio de duraciones (P685, 2015); en la manía, '
        'acelerado (P917, 2004; P918, 2008).'),
]
PROP1 = [
    (6, 'Habría dos depresiones, la melancólica y la que no lo es, y la depresión mayor de 1980 las confundiría (P1404, 2007).'),
    (6, 'La melancolía sería un desacoplamiento temporal entre organismo y entorno (P64, 2001).'),
    (6, 'La depresión perdería la capacidad interpersonal de la que depende la empatía mutua; análisis filosófico (P66, 2014).'),
    (6, 'Cada síntoma depresivo tendría un opuesto maníaco, y casi cualquier combinación sería posible (P206, 2008).'),
    (6, 'Cada temperamento uniría atributos con sentido evolutivo y vulnerabilidad afectiva (P28, 2005).'),
    (5, 'Una anticipación sin retención explicaría el insight asimétrico de la manía: se reconocen los episodios pasados y se '
        'niega el actual (P909, 2019; 12 entrevistas).'),
    (6, 'En la manía, el cuerpo vivido se expande y pierde resistencia, y el tiempo interno se adelanta al del mundo (L22, 2019).'),
]
OPEN1 = [
    (5, 'Dimensiones. En 141 pacientes, activación e inhibición forman un eje y la emoción otro, sin probar su independencia '
        '(P05, 2013).'),
    (6, 'Mixticidad amplia. La depresión mixta de Koukopoulos tiene validación limitada y no equivale al especificador DSM '
        '(P09, 2005; P10, 2015).'),
    (4, 'Comorbilidad límite. Se estabilizaron 3 de 12 pacientes con bipolar I y trastorno límite, frente a 43 de 58 sin él; la '
        'muestra comórbida es mínima (P117, 2005).'),
    (4, 'Typus melancholicus. Se asoció al temperamento hipertímico en 116 pacientes italianos (P919, 2007), no en 140 '
        'japoneses con depresión unipolar (P920, 1997).'),
    (6, 'Estados mixtos vividos. Exceso de impulso ante un mundo que resiste (L22, 2019) o cambio global de la intensidad del '
        'ánimo (L25, 2014); no hay estudios cualitativos de fases mixtas.'),
    (4, 'Tiempo y espacio. La fragmentación fue más propia de la esquizofrenia que de los trastornos afectivos; la velocidad del tiempo, '
        'común (P1494, 2026; 26 por grupo).'),
]

def chap1cover(n, part):
    return _cover(n, part, '1', 'Gramática, historia y fenomenología',
                  'Cincuenta y nueve láminas: criterios e historia, melancolía, concepto, matriz fenomenológica, clínica, estructura y formas de la manía, psicosis, depresión bipolar y mundo vivido.',
                  '¿Con qué reglas se nombra un cuadro afectivo, y qué queda fuera de ellas?',
                  'Los criterios formales son la gramática común y se leen sistema por sistema. La fenomenología describe lo que '
                  'esos criterios no codifican, y la geometría del atlas ordena la lectura sin medir distancias.',
                  IDEAS1, MAP1, 28)


def chap1synth(n, part):
    return _synthpage(n, part, '1', 'gramática, historia y fenomenología',
                      'Lo establecido son los criterios formales y su alcance; lo propuesto, las lecturas fenomenológicas; lo abierto, las fronteras entre sistemas.',
                      EST1, PROP1, OPEN1,
                      ['Para el diagnóstico prevalecen los criterios formales vigentes (N1, N3), leídos sistema por sistema: el DSM-5-TR '
                       'y la CIE-11 no son intercambiables en la ciclotimia ni en la mixticidad. La fenomenología y las propuestas de '
                       'autor describen lo que los criterios no codifican, sin cambiar ningún umbral.'])


# ───────────────────────── Capítulo 2 · El espectro bipolar ─────────────────────────

MAP2 = [
    [('Propuestas y cifras', PURPLE, [(8, 'El espectro: cuatro propuestas y sus límites', 'H · E · I'),
                                      ('hist2', 'Historia: de la manía y la melancolía al espectro', 'H · I'),
                                      (('kraepcrit', 'klerman81'), 'Kraepelin: críticos y ediciones; Klerman', 'H · E'),
                                      ('subthr99', 'Lo subumbral: Pisa, Zúrich y Seattle', 'H · E · I'),
                                      ('angst98', 'Hipomanía breve en Zúrich: validadores', 'E · I'),
                                      ('subm3y', 'Manía subumbral en la población: NEMESIS-2', 'E · I'),
                                      (9, 'El espectro bipolar: prototipos y prevalencias', 'H · E · G'),
                                      ('specfig', 'Del concepto a la cifra: EPIDEP y encuestas', 'H · E · I'),
                                      ('concobj', 'El espectro amplio y sus objeciones', 'H · E · I'),
                                      (10, 'Espectro: epidemiología y carga depresiva', 'E · I'),
                                      ('spectfam', 'Espectro subumbral e historia familiar', 'E · I'),
                                      ('wpa1', 'WPA 2002: límites y pronóstico', 'E · I'),
                                      ('wpadep', 'WPA 2002: depresión y bipolaridad blanda', 'E · I'),
                                      ('epicross', 'Bipolar I en siete países, 1980–2005', 'E · I'),
                                      ('cidival', 'Cribar y entrevistar: acierto de cada instrumento', 'E · I')]),
     ('Creatividad', RED, [('creatwriters', 'Escritores y artistas: tasas por grupo', 'E · I'),
                           ('creatfamily', 'Familiares y adoptados de los creativos', 'E · H'),
                           (('creatfk', 'creat23'), 'Creatividad: estudios 2005–2014 y metaanálisis 2023', 'E · H')])],
    [('Operativizar el espectro', OCHRE, [(11, 'El espectro según Ghaemi: criterios, cribado y conceptos', 'H · E · F'),
                                          (12, 'Tipos bipolares de 0 a VI; temperamento y personalidad', 'H · I'),
                                          ('tempclin', 'Temperamento y rasgo clínico, según Fountoulakis', 'E · I'),
                                          ('epidep2h', 'Bipolar II½ y temperamento familiar', 'E · I'),
                                          ('tempsub', 'Temperamentos: dos disposiciones, sin gradiente', 'E · I'),
                                          ('cycmodels', 'Ciclotimia: cinco modelos', 'E · I'),
                                          ('cycperugi', 'Ciclotimia: primacía del temperamento', 'E · I')]),
     ('Debate nosológico', BLUE, [('bp2debate', 'Bipolar II: dos síndromes o un continuo', 'E · I'),
                                  ('bp2reply', 'El TB II no es un mito: respuestas de 2019', 'E · I'),
                                  ('crdcbp', 'CRDC-BP: criterios de investigación', 'E · H · I'),
                                  ('unityhet', 'Un espectro o varios síndromes', 'E · H · I'),
                                  ('cleave', 'TB I frente a TB II: la frontera del DSM', 'E · H · I'),
                                  ('vieta97', 'TB I frente a TB II en Barcelona, 1997', 'E · I'),
                                  (('angst78', 'benbridge07'), 'Unipolar y bipolar: ¿continuo o dos grupos? 1978–2007', 'E · H · I'),
                                  ('akis95', 'Del TDM al TB II: predictores en 11 años', 'E · I'),
                                  (('akis06', 'dell02'), 'Temperamento, rasgos e insight: TB y TDM', 'E · I'),
                                  (('akben05', 'mallmann21'), 'Depresión atípica: TB II, límite y curso', 'E · I'),
                                  ('manstruct', 'La manía a lo largo de la vida: cinco dimensiones', 'E · I'),
                                  ('dailyesm', 'El espectro en la vida diaria', 'E · I'),
                                  ('contrapol', 'Contrapolaridad en la depresión mayor', 'E · I')])],
]

IDEAS2 = [
    ('1 · La anchura depende de cómo se defina la hipomanía',
     'En la cohorte de Zúrich, seguida 20 años, el espectro bipolar suave completo llegó al 23,7 % y el bipolar II de definición '
     'amplia al 10,9 %. Los autores proponen no exigir duración mínima si hay tres de siete síntomas (P78, 2003).', 9),
    ('2 · Lo subumbral es lo más frecuente si se define con amplitud',
     'En la NCS-R, la prevalencia vital fue del 1,0 % para el bipolar I y del 1,1 % para el II; la subumbral, del 2,4 % '
     '(1,4 % a 12 meses; P155, 2007). En 86 pacientes con bipolar II seguidos 13,4 años, los síntomas depresivos ocuparon el 50,3 % de '
     'las semanas y los hipomaníacos el 1,3 %, unos 39 a 1 (P13, 2003; P118, 2025); en otra muestra, comparada con el bipolar I, '
     '37 a 1 (P01, 2003).', 10),
    ('3 · Una propuesta operativa que su autor declara no validada',
     'El trastorno del espectro bipolar exige un episodio depresivo mayor sin hipomanía espontánea, y combina dos criterios '
     'fuertes (familiar bipolar de primer grado, viraje con antidepresivos) con nueve rasgos menores (P197, 2001).', 11),
]

EST2 = [
    (4, 'En la NCS-R, la prevalencia vital fue del 1,0 % (bipolar I), del 1,1 % (II) y del 2,4 % (subumbral) (P155, 2007); en 25 '
        'estudios, del 1,06 % y el 1,57 % (P688, 2015, E2).'),
    (4, 'En Zúrich, a 20 años, el espectro bipolar suave llegó al 23,7 % y el bipolar II amplio al 10,9 % (P78, 2003).'),
    (4, 'En Múnich, el 41,4 % de 488 jóvenes con depresión mayor tenía síntomas maníacos subumbrales y más conversión '
        '(P144, 2009).'),
    (4, 'En el bipolar II, los síntomas depresivos ocupan el 50,3 % de las semanas y los hipomaníacos el 1,3 % (P13, 2003); '
        'los episodios depresivos duran más que los maníacos (P157, 2017).'),
    (4, 'Un familiar de primer grado bipolar: 27–34 % en las formas bipolares, 11 % en la depresión mayor (P518, 2007).'),
    (2, 'El viraje con antidepresivos en la depresión unipolar fue del 3,42 % al año en 51 estudios (P686, 2013).'),
    (2, 'La ciclación rápida afectó al 16,3 % de 2.054 ingresos, y más de la mitad respondió al menos en parte al litio '
        '(P675, 2003).'),
    (4, 'Bipolar I: del 0,3 % (Taiwán) al 1,7 % (EE. UU.), con 5,5 a 25,7 veces más intentos de suicidio (Weissman 1996, según L13).'),
    (4, 'En los registros suecos, el exceso de trastorno bipolar en los creativos se restringió a los escritores (Kyaga 2013, '
        'según L14, 2015).'),
]
PROP2 = [
    (6, 'Un retorno parcial al concepto amplio de Kraepelin (P138, 2005), con subtipos I a IV (P77, 1999).'),
    (6, 'Una hipomanía sin duración mínima si hay tres de siete síntomas, con la hiperactividad en el criterio principal '
        '(P78, 2003).'),
    (6, 'Una escalera bipolar de 0 (esquizofrenia) a VI (bipolaridad en el marco de la demencia), con tipos intermedios por temperamento y sustancia (P206, 2008).'),
    (6, 'Es estabilizador lo que previene episodios (definición simple); la conservadora exige eficacia en dos de las tres fases, '
        'una de ellas la profilaxis (L01, 2008; P486).'),
    (6, 'El hipertímico acompañaría a la manía clásica, el ciclotímico al TB II y el depresivo al TB III; resumen sin magnitudes '
        '(L14, 2015).'),
    (6, 'CRDC-BP: criterios de investigación con hipomanía de dos días y tres tipos de depresión mixta (P849, 2022).'),
]
OPEN2 = [
    (4, 'Confirmación. Los autores de Zúrich piden replicar sus cifras en una cohorte nacional mayor (P78, 2003).'),
    (6, 'Validación. El trastorno del espectro bipolar se presenta como definición heurística, sin consenso sobre sus límites (P197, 2001; L01, 2008).'),
    (6, 'Depresión mixta. El constructo de Koukopoulos tiene validación limitada (P09, 2005; P10, 2015).'),
    (4, 'Redes. ¿Organiza la neurocognición la red bipolar? En 143 pacientes (56 con bipolar I), la neurocognición parece guiar la red '
        'bipolar (P163, 2023); el diseño no permite hablar de causa.'),
    (4, 'Bipolar II: ¿dos síndromes o un continuo? En 1.377 pacientes, el TB II tuvo depresiones más largas y mejor '
        'funcionamiento (P848, 2022, E4); Malhi responde que separar por gravedad y hallar diferencias de gravedad es circular '
        '(P847, 2022, E6).'),
    (4, 'Unidad. Heredabilidad similar con TB I solo o con TB II y ciclotimia (P930, 2008).'),
]

def chap2cover(n, part):
    return _cover(n, part, '2', 'El espectro bipolar',
                  'Cincuenta y cinco láminas: historia y propuestas del espectro, lo subumbral, objeciones y prevalencias, entrevistas, carga depresiva, temperamento, TB I frente a TB II, vida diaria y contrapolaridad.',
                  '¿Dónde empieza la bipolaridad entre la normalidad y el bipolar I?',
                  'El territorio intermedio existe, pero su anchura cambia con la definición de hipomanía. Las cifras epidemiológicas '
                  'y las propuestas de tipos se leen por separado.', IDEAS2, MAP2, 12)


def chap2synth(n, part):
    return _synthpage(n, part, '2', 'el espectro bipolar',
                      'Lo establecido son las cohortes con entrevista estructurada; lo propuesto, los tipos y las reglas de autor; lo abierto, su validación.',
                      EST2, PROP2, OPEN2,
                      ['Prevalecen las cohortes con entrevista estructurada (P155, P78, P144) y el metaanálisis poblacional (P688), cada '
                       'uno con su definición de hipomanía, sobre las propuestas de tipos, que son opinión de autor (P77, P206) o no '
                       'están validadas (P197). En el TB II, la cohorte de 2022 (P848) prevalece como dato, pero no decide si son uno o dos síndromes.'])


# ───────────────────────── Capítulo 3 · Modelos de la enfermedad ─────────────────────────

MAP3 = [
    [('Dimensiones, mecanismos y curso', TEAL, [(13, 'Modelos jerárquicos: HiTOP y el factor p', 'E · H · G'),
                                                ('hiermodel', 'Watson 2005: trastornos emocionales', 'H · E · I'),
                                                (14, 'RDoC y estadificación clínica', 'E · H · G'),
                                                (15, 'El modelo ACE: actividad, cognición y emoción', 'H · E · I')]),
     ('Situar los modelos', NAVY, [(16, 'Mapa de los modelos y lugar del atlas', 'I · G'),
                                   (17, 'Modelos del eje maníaco-depresivo: una, dos o un sistema', 'H · I · G'),
                                   ('biaxial', 'Modelo biaxial: rango y tonicidad', 'H · I'),
                                   ('ndpface', 'Subfenotipo del neurodesarrollo (FACE-BD)', 'E · I')])],
    [('Hipótesis con pruebas parciales', OCHRE, [('kindling', 'Kindling y sensibilización: cuatro predicciones', 'E · H · I'),
                                                ('primacy', 'Primacía de la manía (Koukopoulos)', 'H · E · I'),
                                                ('htamood', '¿Es la manía la hipertensión del ánimo?', 'H · I'),
                                                ('rhythms', 'Ritmos sociales y circadianos', 'E · H · I'),
                                                ('reward', 'Activación conductual y recompensa', 'E · H · I'),
                                                ('hopfield', 'Ruido neural y recompensa: dos modelos', 'H · E · I'),
                                                ('neuroprog', 'Neuroprogresión y estadios', 'H · E · I'),
                                                ('dopamine', 'Hipótesis dopaminérgica', 'H · E · I'),
                                                ('modelmatrix', 'Matriz de modelos: tipo, pruebas y estado', 'I · E'),
                                                ('modeltree', 'Árbol de derivación de los modelos', 'I · E')])],
]

IDEAS3 = [
    ('1 · Un factor general explica la comorbilidad',
     'En la cohorte de Dunedin, seguida 20 años, los trastornos se explicaban con tres factores de orden superior, pero mejor con '
     'una sola dimensión general, el factor p, que se asoció a más deterioro (P80, 2014).', 13),
    ('2 · Mirar fuera del síndrome actual',
     'RDoC es un marco de investigación por dimensiones neurobiológicas y conductuales, no un sistema diagnóstico (P81, 2013). La '
     'estadificación ordena el trastorno de un estadio latente al IV, con el acento entre episodios (P82, 2009).', 14),
    ('3 · Una enfermedad, dos o un sistema',
     'Dos procesos con mecanismos propios (P240, 1999); una enfermedad unida por la recurrencia (P241, 2007); o dos o más '
     'dimensiones latentes continuas, cuya predicción se degrada en pocos días (P239, 2025).', 17),
]

EST3 = [
    (4, 'En Dunedin, el factor p se asoció con más deterioro a lo largo de 20 años (P80, 2014).'),
    (4, 'Recurrencia: cociente de riesgos 1,52 con 4 episodios y 2,19 con 10 en Zúrich (Kessing 2004); +15 % por episodio en '
        'unipolares y +9 % en bipolares en Dinamarca (Kessing y Andersen 1999; ambos según L13).'),
    (4, 'En 2.395 pares de gemelas, el estrés pesó cada vez menos en la depresión recurrente (Kendler 1997, según L13).'),
    (4, 'En 360 pacientes, la respuesta al litio no varió con los episodios previos (Baldessarini 1999, según L13).'),
    (6, 'Sin corregir por el número de episodios, el ciclo parece acortarse aunque no lo haga (falacia de Slater, 1938, según L13).'),
    (4, 'En eutimia, ritmos de actividad menos estables (Jones 2005); sin supersensibilidad a la luz (Nurnberger 2000; según L13).'),
    (3, 'En 175 pacientes a dos años, la IPSRT no alargó el tiempo hasta la recaída frente a otras estrategias (Frank 2005, según L13).'),
    (2, 'En la manía superan al placebo diez de trece fármacos en la red de 2011, de −0,56 (haloperidol) a −0,20 (valproato y ziprasidona) '
        '(P83), y trece en la de 2022, que añade cariprazina, paliperidona y tamoxifeno (P559).'),
    (6, 'RDoC (NIMH, 2009) es un marco de investigación, no diagnóstico (P81, 2013).'),
]
PROP3 = [
    (6, 'Las taxonomías tienen cinco problemas (fronteras, coocurrencia, heterogeneidad, inestabilidad); HiTOP los aborda con una '
        'jerarquía dimensional (P79, 2017).'),
    (6, 'La estadificación va del estadio latente al IV, con biomarcadores en los avanzados (P82, 2009).'),
    (6, 'ACE: actividad, cognición y emoción cambian por separado hacia la excitación o la inhibición (P75, 2018; P76, 2019).'),
    (6, 'El DSM-III siguió a Leonhard, no a Kraepelin, al separar bipolar y unipolar (P07; P263, 2013).'),
    (6, 'Kindling: cada episodio sensibiliza al siguiente; dos predicciones apoyadas y dos parciales (Post 1986 y 1990, según L13).'),
    (6, 'Primacía de la manía: la depresión sería su consecuencia; contrastable, sin prueba directa (Koukopoulos 2006, según L13).'),]
OPEN3 = [
    (6, '¿Una enfermedad, dos o un sistema? Un artículo teórico (P240, 1999), un ensayo (P241, 2007) y una revisión de modelos '
        'matemáticos (P239, 2025), sin datos que decidan.'),
    (6, '¿Categoría o continuo? Es una de seis dimensiones conceptuales para clasificar (P242, 2007).'),
    (2, '¿Dopamina en la depresión bipolar? Apoyo convergente en la manía; datos inconsistentes en la depresión (P845, 2017).'),
    (6, '¿Biomarcadores por estadio o por duración? Proceden de comparaciones transversales; faltan cohortes longitudinales (P843, 2018).'),
    (6, '¿Predice la manía el temperamento de recompensa? 39 pacientes: sí la tendencia al logro, no la extraversión (Lozano y Johnson 2001, según L13).'),
]

def chap3cover(n, part):
    return _cover(n, part, '3', 'Modelos de la enfermedad',
                  'Dieciocho láminas: HiTOP, el modelo de Watson, RDoC, la estadificación, ACE, el eje maníaco-depresivo, el modelo biaxial, el neurodesarrollo, ocho hipótesis y un árbol de derivación.',
                  '¿Qué ilumina cada modelo de la enfermedad, y dónde se sitúa el atlas?',
                  'Ningún modelo responde a todas las preguntas. El atlas se coloca entre los dimensionales y los longitudinales, '
                  'sin renunciar a la utilidad de las categorías.', IDEAS3, MAP3, 'modelmatrix')


def chap3synth(n, part):
    return _synthpage(n, part, '3', 'modelos de la enfermedad',
                      'Lo establecido son los datos longitudinales de Dunedin, de los registros y del ensayo de ritmos; lo propuesto, los marcos de cada modelo; lo abierto, qué une manía y depresión.',
                      EST3, PROP3, OPEN3,
                      ['Ningún modelo prevalece: los criterios formales (N1, N3) siguen siendo el lenguaje común. Entre las propuestas, '
                       'solo el factor p (P80), parcialmente el kindling (registros y cohortes de L13) y el ensayo de IPSRT, que regulariza los ritmos sin reducir las recaídas, descansan en datos '
                       'longitudinales; HiTOP, RDoC, la estadificación y ACE son marcos, y el mapa de modelos es una lectura editorial.'])


for _f in (chap1cover, chap1synth, chap2cover, chap2synth, chap3cover, chap3synth):
    _f.nofix = True
