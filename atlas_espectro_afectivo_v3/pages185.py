"""Atlas v5.06 · neuroprogresión del trastorno bipolar: estadio y tratamiento, niños, cognición a largo plazo,
neurodesarrollo y el debate de 2023–2024 (P1317–P1336).

Ocho láminas en el cap. 10, tras la demencia en el TB: el programa biológico de la estadificación (P1333, 2012; P1334,
2013; P1335, 2017; P1336, 2017), la respuesta al tratamiento según el número de episodios (P1328, 1999; P1329, 2011;
P1330, 2010; P1331, 2006), los requisitos de un modelo de estadios (P1326, 2018; P1327, 2024), la neuroprogresión en
niños y adolescentes (P1332, 2020), la cognición a largo plazo y la rehabilitación cognitiva (P1324, 2022; P1325, 2023),
el neurodesarrollo como alternativa (P1323, 2024) y el debate de 2023–2024 (P1317–P1322).

Figuras según el dato: cronología de revisiones con mediadores y consecuencias, escala de umbrales por número de
episodios con intervalos de respuesta, lista de requisitos con su comprobación, tabla de ensayos en jóvenes de riesgo,
seguimientos comparados con bosque de g, esquema de seis pacientes con tabla de predicciones, cronología de dos
posturas y mapa de argumentos y réplicas. El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow  # noqa: F401
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
from build_v3 import wrap
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _n  # noqa: F401

PG = None
POS = {}
TAGL = 'NEUROPROGRESIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


def _rel(src, a, b):
    return '%s | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (src, pg_new(a), pg_new(b))


_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _sub(it, x, y, s):
    it.append(text(x, y, s, 'Roboto-Bold', 9.0, NAVY))


def _para(it, x, y, s, width, font='Roboto-Regular', size=7.6, col=INK, lead=None):
    lead = lead or size + 3.2
    for ln in wrap(s, font, size, width):
        it.append(text(x, y, ln, font, size, col))
        y += lead
    return y


def _cell(it, x0, t, x1, b, s, col, fill=True, size=7.4):
    it.append(rect_top(x0 + 2, t + 2, x1 - 2, b - 2, 3, fill=_mix(col, 0.13) if fill else WHITE, stroke=_mix(col, 0.6),
                       lw=0.6))
    ctext(it, (x0 + x1) / 2, (t + b) / 2 + 3, s, 'Roboto-Medium', size, col if fill else GRAY)


# ================================================================== Fries 2012, Gama 2013, Kapczinski 2017, Sigitova 2017
def _fig_prog17(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cuatro revisiones que fijaron el programa biológico del estadio')
    rows = [('2012', 'Fries y cols. (P1333)', 'La resiliencia celular, sobre todo la mitocondrial y la del retículo '
                                              'endoplásmico, sería menos eficaz en los estadios tardíos.', OCHRE),
            ('2013', 'Gama y cols. (P1334)', 'Revisión sistemática que ordena los biomarcadores séricos como '
                                             'mediadores y la imagen, la cognición y la respuesta como consecuencias.',
             TEAL),
            ('2017', 'Kapczinski N. y cols. (P1335)', 'De 315 resúmenes, 87 estudios: la progresión afecta a un '
                                                      'subgrupo; proponen firmas multimodales con aprendizaje automático.',
             PURPLE),
            ('2017', 'Sigitova y cols. (P1336)', 'Diez familias de hipótesis biológicas y sus biomarcadores, del '
                                                 'neurodesarrollo a la cronobiología.', BLUE)]
    y = t0 + 18
    lx = x0 + 34
    it.append(line_top(lx, y + 6, lx, y + 4 * 38 - 10, stroke=LINE, lw=1.6))
    for yr, who, s, col in rows:
        dot(it, lx, y + 10, 5.0, col)
        _rtext(it, lx - 10, y + 13, yr, 'Roboto-Bold', 8.2, INK)
        it.append(text(lx + 14, y + 10, who, 'Roboto-Bold', 8.2, col))
        _para(it, lx + 14, y + 22, s, x1 - lx - 20, size=7.5)
        y += 38
    y += 10
    _sub(it, x0, y, 'Esquema de la revisión de 2013 (P1334): mediadores y consecuencias')
    y += 10
    med = ['Neurotrofinas', 'Marcadores inflamatorios', 'Estrés oxidativo']
    con = ['Imagen cerebral', 'Cognición', 'Funcionamiento', 'Respuesta al tratamiento']
    mw = 150
    for k, s in enumerate(med):
        _box(it, x0, y + k * 30, x0 + mw, y + k * 30 + 24, [s], _mix(OCHRE, 0.10), OCHRE, 7.8)
    cx0 = x1 - mw
    for k, s in enumerate(con):
        _box(it, cx0, y + k * 24 - 4, x1, y + k * 24 + 16, [s], _mix(NAVY, 0.08), NAVY, 7.6)
    _box(it, x0 + mw + 50, y + 22, cx0 - 50, y + 62, ['Episodios repetidos', 'reorganización neural'],
         _mix(GRAY, 0.10), GRAY, 7.8)
    arrow(it, x0 + mw + 4, y + 42, x0 + mw + 46, y + 42, color=GRAY, lw=1.2, head=5.0)
    arrow(it, cx0 - 46, y + 42, cx0 - 4, y + 42, color=GRAY, lw=1.2, head=5.0)
    y += 106
    _sub(it, x0, y, 'Las diez familias de hipótesis que revisa P1336')
    y += 8
    fams = ['Genética', 'Neurotransmisores', 'Neurotrofinas', 'Neuroinflamación', 'Autoinmunidad', 'Citocinas',
            'Eje del estrés', 'Cronobiología', 'Estrés oxidativo', 'Mitocondria']
    w = (x1 - x0) / 5.0
    for k, s in enumerate(fams):
        cx = x0 + (k % 5) * w
        cy = y + (k // 5) * 24
        _cell(it, cx, cy, cx + w, cy + 24, s, BLUE)
    return y + 52


def prog17(n, part):
    _sync()
    return _lamf(
        n, part, 'El programa biológico de la estadificación (2012–2017)', TAGL,
        _rel('E6 · P1333 (revisión, 2012) | E2 · P1334 (revisión sistemática, 2013) | E6 · P1335 (revisión, 87 '
             'estudios, 2017) y P1336 (revisión, 2017)', 'velo20', 'stagtx'),
        'Entre 2012 y 2017 se fijó el programa: buscar en sangre y en imagen marcas propias de cada estadio; las '
        'revisiones lo formulan, pero no lo validan en pacientes concretos.',
        'Revisiones del programa (P1333–P1336)',
        [('Resiliencia', 'Los mecanismos de respuesta celular al estrés serían menos eficaces en fases tardías '
                         '(P1333, 2012).'),
         ('Esquema', 'Los biomarcadores séricos serían mediadores; la imagen, la cognición, el funcionamiento y la '
                     'respuesta, consecuencias (P1334, 2013).'),
         ('Subgrupo', 'Solo una parte de los pacientes parece seguir un curso progresivo; 87 estudios revisados hasta '
                      'junio de 2016 (P1335).'),
         ('Amplitud', 'La revisión de 2017 recoge diez familias de hipótesis y discute el viraje entre polos '
                      '(P1336).'),
         ('Estado', 'Propuesta (E6): programa de investigación coherente, sin un marcador de estadio validado.',
          ESTADO['Propuesta'])],
        'Cronología, esquema e hipótesis (P1333–P1336)', _fig_prog17,
        [dict(title='Tratamiento', pill='E6 · P1335', body=[
            'Para los estadios tardíos se proponen estrategias farmacológicas específicas y rehabilitación '
            'funcional, sin ensayos por estadio.']),
         dict(title='Método', pill='I', body=[
            'Casi todos los datos de origen son transversales: describen diferencias entre grupos, no trayectorias '
            'individuales.']),
         dict(title='Lectura', pill='I', body=[
            'Los biomarcadores por estadio, en la p. %d; el estadio y la respuesta al tratamiento, en la p. %d.'
            % (pg_new('grew23'), pg_new('stagtx'))])],
        'prog17')


# ================================================================== Swann 1999, Berk 2011, Colom 2010, Scott 2006
def _fig_stagtx(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Número de episodios previos a partir del cual la respuesta empeora')
    g0, g1 = x0 + 170, x1 - 10
    X = _scale(g0, g1, 0, 20)
    y = t0 + 22
    rows = [('Swann 1999 (P1328)', 'litio en la manía aguda · 154 ingresados', 10, None, RED,
             'más de 10: litio como placebo; valproato sin cambio'),
            ('Colom 2010 (P1330)', 'psicoeducación grupal · 120 eutímicos, 5 años', 7, 14, OCHRE,
             'más de 7: sin efecto en la recaída; más de 14: ni en el tiempo enfermo'),
            ('Scott 2006 (P1331)', 'terapia cognitivo-conductual · 253, 18 meses', 12, None, PURPLE,
             'menos de 12: mejor que el tratamiento habitual; más: peor'),
            ('Berk 2011 (P1329)', 'olanzapina, datos agrupados de ensayos', 5, 10, BLUE,
             'de 1 a 5: hasta el doble de probabilidad de respuesta')]
    for lab, note, a, b, col, s in rows:
        it.append(text(x0, y + 8, lab, 'Roboto-Bold', 8.0, col))
        it.append(text(x0, y + 19, note, 'Roboto-Regular', 6.8, GRAY))
        it.append(rect_top(X(0), y + 2, X(a), y + 14, 2, fill=_mix(TEAL, 0.25), stroke=_mix(TEAL, 0.6), lw=0.5))
        it.append(rect_top(X(a), y + 2, X(20), y + 14, 2, fill=_mix(col, 0.25), stroke=_mix(col, 0.6), lw=0.5))
        it.append(line_top(X(a), y - 1, X(a), y + 17, stroke=col, lw=1.8))
        if b:
            it.append(line_top(X(b), y - 1, X(b), y + 17, stroke=col, lw=1.2))
        it.append(text(g0, y + 27, s, 'Roboto-Regular', 7.2, INK))
        y += 42
    for v in (0, 5, 10, 15, 20):
        ctext(it, X(v), y + 2, str(v), 'Roboto-Regular', 7.2, GRAY)
    ctext(it, (g0 + g1) / 2, y + 13, 'episodios previos', 'Roboto-Regular', 7.2, GRAY)
    it.append(text(x0, y + 8, 'Verde: mejor respuesta;', 'Roboto-Regular', 7.0, TEAL))
    it.append(text(x0, y + 18, 'color del estudio: peor.', 'Roboto-Regular', 7.0, GRAY))
    y += 30
    _sub(it, x0, y, 'Olanzapina (P1329): tasas de respuesta según los episodios previos')
    y += 10
    R = _scale(x0 + 170, x1 - 60, 0, 70)
    data = [('Manía', [(52, 69, TEAL, '1 a 5'), (29, 59, RED, 'más de 5')]),
            ('Mantenimiento', [(10, 50, TEAL, '1 a 5'), (11, 40, RED, 'más de 5')])]
    for lab, rr in data:
        it.append(text(x0, y + 14, lab, 'Roboto-Bold', 8.0, INK))
        for lo, hi, col, g in rr:
            it.append(rect_top(R(lo), y + 4, R(hi), y + 14, 2, fill=_mix(col, 0.45), stroke=col, lw=0.6))
            it.append(text(R(hi) + 6, y + 13, '%s · %d–%d %%' % (g, lo, hi), 'Roboto-Regular', 7.0, col))
            y += 14
        y += 6
    for v in (0, 20, 40, 60):
        ctext(it, R(v), y + 6, '%d %%' % v, 'Roboto-Regular', 7.0, GRAY)
    return y + 10


def stagtx(n, part):
    _sync()
    return _lamf(
        n, part, '¿Responden peor quienes llevan más episodios? Cuatro análisis (1999–2011)', TAGL,
        _rel('E3 · P1328 (ensayo, 1999) y P1331 (ensayo pragmático, 2006) | E4 · P1329 (análisis agrupado, 2011) y '
             'P1330 (post hoc, 2010)', 'prog17', 'stag18'),
        'Con fármacos y con psicoterapias, quienes llevan menos episodios responden mejor; los cuatro análisis son '
        'secundarios y no separan el estadio de la gravedad de partida.',
        'Respuesta y número de episodios (P1328–P1331)',
        [('Litio', 'Hacia los diez episodios previos, la respuesta antimaníaca al litio se iguala al placebo; la del '
                   'valproato no cambia (P1328).'),
         ('Psicoterapia', 'La psicoeducación pierde efecto sobre la recaída a partir de siete episodios (P1330); la '
                          'terapia cognitiva, a partir de doce (P1331).'),
         ('Olanzapina', 'Con 1 a 5 episodios, hasta el doble de probabilidad de respuesta en la manía y menos '
                        'recaídas maníacas (p = 0,005) (P1329).'),
         ('Límite', 'Todo procede de subanálisis; quien acumula episodios puede ser, desde el principio, un paciente '
                    'distinto.'),
         ('Estado', 'Parcial (E3–E4): patrón constante, pero post hoc y sin prueba de que el estadio cause la '
                    'peor respuesta.', ESTADO['Parcial'])],
        'Umbrales de episodios y tasas de respuesta (P1328–P1331)', _fig_stagtx,
        [dict(title='Ensayo negativo', pill='E3 · P1331', body=[
            'En el conjunto de 253 pacientes, la terapia no redujo las recaídas (HR 1,05; IC 0,74–1,50); el efecto '
            'aparece solo al dividir por episodios.']),
         dict(title='Confusión', pill='I', body=[
            'Es la misma objeción que la falacia de Slater: los pacientes con muchas recaídas dominan los grupos de '
            'estadio tardío.']),
         dict(title='Lectura', pill='I', body=[
            'La falacia de Slater, en la p. %d; los ensayos según la trayectoria, en la p. %d.'
            % (pg_new('mart16'), pg_new('marc22'))])],
        'stagtx')


# ================================================================== Muneer 2018 y Dell'Osso 2024: requisitos
def _fig_stag18(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Tres requisitos de un modelo de estadios útil (P1326) y su comprobación')
    reqs = [('Curso predecible en el tiempo', 'En 128 pacientes seguidos desde el primer episodio, el curso fue '
                                              'aleatorio o caótico en la mayoría (P1310).', 'no cumplido', RED,
             'mart16'),
            ('Estadios iniciales: tratamiento más simple y mejor desenlace', 'Mejor respuesta con pocos episodios, '
                                                                             'solo en subanálisis (P1328–P1331).',
             'parcial', OCHRE, 'stagtx'),
            ('Eficacia que decae episodio a episodio hasta la resistencia', 'No hay estudios prospectivos que midan '
                                                                           'la caída de la respuesta a un mismo '
                                                                           'tratamiento (P1332).', 'sin probar',
             GRAY, 'card15')]
    y = t0 + 16
    for k, (a, b, st, col, key) in enumerate(reqs):
        it.append(rect_top(x0, y, x1, y + 50, 5, fill=WHITE, stroke=_mix(col, 0.6), lw=1.0))
        it.append(rect_top(x0, y, x0 + 6, y + 50, 2, fill=col, stroke=col, lw=0.5))
        it.append(text(x0 + 16, y + 15, '%d · %s' % (k + 1, a), 'Roboto-Bold', 8.4, INK))
        _para(it, x0 + 16, y + 29, b, x1 - x0 - 150, size=7.4, col=GRAY)
        _cell(it, x1 - 120, y + 8, x1 - 10, y + 28, st, col)
        ctext(it, x1 - 65, y + 42, 'p. %d' % pg_new(key), 'Roboto-Regular', 7.0, GRAY)
        y += 58
    y += 8
    _sub(it, x0, y, 'Tratamiento por fases según la revisión de 2018 (P1326, figura 4)')
    y += 10
    early = ['Respuesta a un solo fármaco', 'Intervalos sin síntomas', 'Neuroprotección']
    late = ['Polifarmacia', 'Síntomas persistentes y comorbilidad médica', 'Paliación y rehabilitación']
    w = (x1 - x0 - 40) / 2.0
    _box(it, x0, y, x0 + w, y + 18, ['Fases iniciales'], _mix(TEAL, 0.15), TEAL, 8.0)
    _box(it, x1 - w, y, x1, y + 18, ['Fases tardías'], _mix(RED, 0.15), RED, 8.0)
    arrow(it, x0 + w + 6, y + 9, x1 - w - 6, y + 9, color=GRAY, lw=1.4, head=6.0)
    yy = y + 24
    for a, b in zip(early, late):
        _cell(it, x0, yy, x0 + w, yy + 20, a, TEAL)
        _cell(it, x1 - w, yy, x1, yy + 20, b, RED)
        yy += 22
    y = yy + 12
    _sub(it, x0, y, 'La misma lógica aplicada a la depresión mayor (P1326, modelo de Ferensztajn)')
    y += 8
    st = [('1', 'riesgo o síntomas', 'inespecíficos'), ('2', 'episodio con', 'remisión completa'),
          ('3', 'síntomas residuales', 'o distimia'), ('4', 'recurrencias o', 'depresión doble'),
          ('5', 'depresión crónica', '(2 años o más)')]
    w5 = (x1 - x0 - 4 * 8) / 5.0
    for k, (a, b, c) in enumerate(st):
        bx = x0 + k * (w5 + 8)
        _box(it, bx, y, bx + w5, y + 40, ['Estadio ' + a, b, c], _mix(PURPLE, 0.05 + 0.04 * k), PURPLE, 7.2)
    return y + 44


def stag18(n, part):
    _sync()
    return _lamf(
        n, part, 'Requisitos de un modelo de estadios y lo que se ha comprobado (2018–2024)', TAGL,
        _rel('E6 · P1326 (revisión narrativa, búsqueda en PubMed de abril de 2018) y P1327 (revisión de expertos, '
             '2024)', 'stagtx', 'farr20'),
        'Un modelo de estadios exige un curso predecible y una respuesta que empeore por fases; de los tres '
        'requisitos, ninguno está demostrado de forma prospectiva.',
        'Revisiones de la estadificación (P1326, P1327)',
        [('Revisión', 'Más de 300 artículos de los diez años previos a 2018; la mayoría, sobre el TB (P1326).'),
         ('Base', 'Los autores apoyan los estadios en la carga alostática y la neuroprogresión, y piden usarlos ya en '
                  'la práctica.'),
         ('Críticas', 'Kapczinski solo escalona la fase establecida; Berk agrupa en un estadio 1 muy heterogéneo y no '
                      'usa los antecedentes familiares.'),
         ('2024', "La aplicación clínica sigue siendo escasa; se propone integrar imagen y marcas epigenéticas en un "
                  "modelo multidimensional (P1327)."),
         ('Estado', 'Propuesta (E6): los modelos se usan en investigación; sus requisitos clínicos no se han '
                    'cumplido.', ESTADO['Propuesta'])],
        'Requisitos, tratamiento por fases y depresión (P1326)', _fig_stag18,
        [dict(title='Falsos positivos', pill='E6 · P1326', body=[
            'Sin antecedentes familiares, los estadios tempranos son tan inespecíficos que darían muchos falsos '
            'positivos.']),
         dict(title='Uso', pill='E6 · P1326', body=[
            'Los modelos se usan en la investigación. Todavía no se han cumplido los requisitos para aplicarlos en la '
            'clínica.']),
         dict(title='Lectura', pill='I', body=[
            'Los cinco modelos alineados por fase, en la p. %d; la respuesta según los episodios, en la p. %d.'
            % (pg_new('stagemodels'), pg_new('stagtx'))])],
        'stag18')


# ================================================================== Farrow 2020: niños y adolescentes
def _fig_farr20(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Imagen en hijos de padres bipolares: ¿riesgo genético o progresión?')
    y = t0 + 14
    w = (x1 - x0 - 16) / 2.0
    _box(it, x0, y, x0 + w, y + 58, ['Sustancia gris', 'corteza prefrontal ventrolateral derecha', 'anómala y '
                                     'replicada, pero transversal:', 'marca, inicio o compensación'],
         _mix(OCHRE, 0.08), OCHRE, 7.4)
    _box(it, x1 - w, y, x1, y + 58, ['Sustancia blanca', 'cíngulo, cuerpo calloso y prefrontal;', 'la integridad '
                                     'reducida se mantiene', 'estable en el seguimiento'], _mix(TEAL, 0.08), TEAL, 7.4)
    y += 66
    _box(it, x0, y, x1, y + 22, ['Lectura de la autora: las anomalías premórbidas reflejarían el riesgo genético, no '
                                 'un proceso neuroprogresivo.'], _mix(GRAY, 0.08), GRAY, 7.6)
    y += 36
    _sub(it, x0, y, 'Tratamiento de jóvenes de riesgo sintomáticos: lo que recoge la revisión (P1332)')
    y += 8
    rows = [('Valproato', 'resultados contradictorios entre ensayos', GRAY),
            ('Litio (depresión prepuberal)', 'sin eficacia frente a placebo', GRAY),
            ('Paroxetina, sola o con valproato', 'manía, hipomanía o suicidalidad en más de la mitad', RED),
            ('Quetiapina, 12 semanas', 'mejoría del ánimo, con aumento del IMC', OCHRE),
            ('Aripiprazol, 12 semanas', 'menos síntomas maníacos que con placebo', TEAL),
            ('Terapia focalizada en la familia', 'recuperación más rápida y más semanas en remisión', TEAL),
            ('Terapia interpersonal y de ritmos sociales', 'menos síntomas maníacos subumbrales', TEAL),
            ('Ácidos grasos omega 3', 'mejoría modesta de la manía en jóvenes con TB', OCHRE)]
    for lab, s, col in rows:
        it.append(text(x0, y + 13, lab, 'Roboto-Medium', 7.8, INK))
        _cell(it, x0 + 230, y, x1, y + 19, s, col, fill=col != GRAY, size=7.2)
        y += 20
    y += 6
    it.append(text(x0, y + 4, 'No hay fármacos aprobados por la FDA para jóvenes en riesgo sin diagnóstico de TB.',
                   'Roboto-Regular', 7.4, GRAY))
    return y + 8


def farr20(n, part):
    _sync()
    return _lamf(
        n, part, 'Niños y adolescentes: progresión clínica sin progresión cerebral probada', TAGL,
        _rel('E6 · P1332 (revisión de experta, Universidad de Cincinnati, 2020)', 'stag18', 'sama22'),
        'En la infancia se ve un avance clínico del riesgo al primer episodio, pero no cambios cerebrales '
        'progresivos tras el inicio; la neuroprotección precoz sigue sin pruebas.',
        'Neuroprogresión pediátrica (P1332)',
        [('Riesgo', 'Heredabilidad estimada del 59 % al 85 %; hasta el 75 % de los hijos de bipolares tiene algún '
                    'trastorno en la infancia.'),
         ('Imagen', 'La sustancia blanca alterada en los hijos de riesgo se mantiene estable en el tiempo: parece '
                    'riesgo genético, no progresión.'),
         ('Confusión', 'La maduración cerebral, que dura hasta la adolescencia, y los psicofármacos dificultan '
                       'separar desarrollo anómalo de progresión.'),
         ('Ética', 'Etiquetar a un niño de riesgo puede estigmatizar y llevar a tratamientos innecesarios con '
                   'efectos adversos.'),
         ('Estado', 'Parcial (E6): la progresión clínica es visible; la neurobiológica tras el inicio no está '
                    'demostrada.', ESTADO['Parcial'])],
        'Imagen y tratamiento en jóvenes de riesgo (P1332)', _fig_farr20,
        [dict(title='Precursores', pill='E6 · P1332', body=[
            'Hacia la edad adulta joven, otros trastornos preceden al TB en el 20 % y el 55 % desarrolla otras '
            'enfermedades psiquiátricas.']),
         dict(title='Neuroprotección', pill='E6 · P1332', body=[
            'En jóvenes de riesgo, 12 semanas de valproato no cambiaron la estructura, la neuroquímica ni la '
            'función cerebral.']),
         dict(title='Lectura', pill='I', body=[
            'La trayectoria del desarrollo en hijos de bipolares, en la p. %d; la cognición a largo plazo, en la '
            'p. %d.' % (pg_new('duff14'), pg_new('sama22'))])],
        'farr20')


# ================================================================== Samamé 2022 y 2023: cognición a largo plazo
def _fig_sama22(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Duración de los seguimientos cognitivos metaanalizados')
    M = _scale(x0 + 180, x1 - 70, 0, 110)
    y = t0 + 16
    rows = [('Inicio reciente (P1313)', 17, '17 meses', TEAL), ('Vejez (P1313)', 33, '33 meses', PURPLE),
            ('Largo plazo (P1324)', 107, '8,9 años', NAVY)]
    for lab, v, s, col in rows:
        _rtext(it, x0 + 170, y + 12, lab, 'Roboto-Medium', 8.0, INK)
        it.append(rect_top(M(0), y + 2, M(v), y + 16, 2, fill=_mix(col, 0.5), stroke=col, lw=0.6))
        it.append(text(M(v) + 6, y + 13, s, 'Roboto-Bold', 8.2, col))
        y += 22
    it.append(line_top(M(60), t0 + 14, M(60), y, stroke=GRAY, lw=0.8))
    it.append(text(M(60) + 4, y + 8, 'mínimo exigido en P1324: 5 años', 'Roboto-Regular', 7.0, GRAY))
    y += 22
    _sub(it, x0, y, 'P1324: 540 pacientes y 644 controles, 24 variables neuropsicológicas')
    y += 12
    X = _scale(x0 + 20, x1 - 20, 0, 23)
    it.append(line_top(x0 + 10, y + 10, x1 - 10, y + 10, stroke=LINE, lw=1.0))
    for k in range(24):
        dot(it, X(k), y + 10, 4.2, WHITE, stroke=NAVY, lw=1.4)
    y += 26
    ctext(it, (x0 + x1) / 2, y, '24 de 24 variables sin diferencia en el cambio entre pacientes y controles',
          'Roboto-Bold', 8.0, NAVY)
    y += 22
    _sub(it, x0, y, 'Rehabilitación cognitiva (P1325): g de Hedges del cambio, IC 95 %')
    g0, g1 = x0 + 190, x1 - 120
    G = _scale(g0, g1, -0.2, 0.8)
    y += 6
    ytop = y
    for lab, m, lo, hi in (('Memoria de trabajo', 0.32, 0.11, 0.52), ('Planificación', 0.30, 0.03, 0.56),
                           ('Aprendizaje verbal', 0.40, 0.15, 0.66)):
        y += 22
        _rtext(it, g0 - 12, y + 3, lab, 'Roboto-Medium', 8.0, INK)
        _whisk(it, G, y, lo, hi, TEAL, lw=1.6)
        dot(it, G(m), y, 5.0, TEAL)
        it.append(text(G(hi) + 8, y + 3, '%s (%s–%s)' % (_f(m, 2), _f(lo, 2), _f(hi, 2)), 'Roboto-Bold', 7.8, TEAL))
    y += 22
    _rtext(it, g0 - 12, y + 3, 'Funcionamiento', 'Roboto-Medium', 8.0, INK)
    it.append(text(G(0) + 8, y + 3, 'sin efecto significativo, ni al final ni en el seguimiento', 'Roboto-Bold', 7.8,
                   RED))
    y += 14
    it.append(line_top(G(0), ytop + 8, G(0), y, stroke=GRAY, lw=0.9))
    for v in (-0.2, 0, 0.2, 0.4, 0.6, 0.8):
        ctext(it, G(v), y + 12, _f(v, 1), 'Roboto-Regular', 7.2, GRAY)
    return y + 16


def sama22(n, part):
    _sync()
    return _lamf(
        n, part, 'Cognición a casi nueve años: igual evolución que los controles (2022)', TAGL,
        _rel('E2 · P1324 (metaanálisis: 10 estudios, seguimiento mínimo de 5 años) y P1325 (metaanálisis de 7 ensayos, '
             '586 pacientes, 2023)', 'farr20', 'mart24n'),
        'Con seguimientos de casi nueve años, la cognición de los pacientes cambió igual que la de los controles; la '
        'rehabilitación cognitiva mejora algo las pruebas, no el funcionamiento.',
        'Seguimientos largos y rehabilitación (P1324, P1325)',
        [('Búsqueda', '15 estudios compararon pacientes y controles con al menos 5 años entre evaluaciones; 10 '
                      'entraron en el metaanálisis (hasta julio de 2021).'),
         ('Resultado', 'En 540 pacientes y 644 controles, 8,9 años de media, ninguna de 24 variables mostró un '
                       'declive mayor en el TB.'),
         ('Coherencia', 'Coincide con los metaanálisis de seguimientos cortos, desde el inicio y en la vejez (P1313).'),
         ('Rehabilitación', 'Siete ensayos (586 pacientes): efectos pequeños en tres funciones cognitivas, ninguno en '
                            'el funcionamiento (P1325).'),
         ('Estado', 'Apoyada (E2) la estabilidad cognitiva a largo plazo en la mayoría de los pacientes.',
          ESTADO['Apoyada'])],
        'Seguimientos, variables y rehabilitación (P1324, P1325)', _fig_sama22,
        [dict(title='Subgrupos', pill='E2 · P1324', body=[
            'Los autores piden estudiar por separado la trayectoria cognitiva de distintos subgrupos de pacientes.']),
         dict(title='Guías', pill='E2 · P1325', body=[
            'Concluyen que los datos no apoyan incluir la rehabilitación cognitiva como recomendación en las guías '
            'clínicas.']),
         dict(title='Lectura', pill='I', body=[
            'Los seguimientos desde el inicio y en la vejez, en la p. %d; el neurodesarrollo como alternativa, en la '
            'p. %d.' % (pg_new('szmu20'), pg_new('mart24n'))])],
        'sama22')


# ================================================================== Martino 2024: neurodesarrollo
def _fig_mart24n(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Seis pacientes con déficit estable: el promedio parece empeorar (P1323, figura 1)')
    pats = [(1, 0, 'ausente'), (1, 0, 'ausente'), (3, 1, 'moderado'), (3, 1, 'moderado'), (5, 2, 'grave'),
            (5, 2, 'grave')]
    shade = [_mix(GRAY, 0.10), _mix(OCHRE, 0.45), _mix(RED, 0.65)]
    y = t0 + 14
    ex0 = x0 + 70
    for k, (ne, lev, lab) in enumerate(pats):
        it.append(text(x0, y + 11, 'Paciente %d' % (k + 1), 'Roboto-Medium', 7.6, INK))
        it.append(rect_top(ex0, y + 3, ex0 + 220, y + 13, 2, fill=shade[lev], stroke=_mix(GRAY, 0.5), lw=0.5))
        for e in range(ne):
            it.append(rect_top(ex0 + 8 + e * 42, y, ex0 + 20 + e * 42, y + 16, 1, fill=NAVY, stroke=NAVY, lw=0.4))
        it.append(text(ex0 + 228, y + 11, 'déficit %s' % lab, 'Roboto-Regular', 7.2, GRAY))
        y += 18
    bx = x0 + 380
    yy = t0 + 18
    for s, col in (('Tras el 1.er episodio: media de los 6', GRAY), ('Tras el 3.er episodio: media de 3 a 6', OCHRE),
                   ('Tras el 5.º episodio: media de 5 y 6', RED)):
        _cell(it, bx, yy, x1, yy + 22, s, col)
        yy += 28
    it.append(text(bx, yy + 6, 'El déficit «crece» sin que nadie empeore.', 'Roboto-Bold', 7.6, RED))
    y += 12
    _sub(it, x0, y, 'Qué predice cada hipótesis y qué se ha observado (P1323)')
    y += 8
    c1, c2 = x0 + 175, x0 + 375
    it.append(text(c1, y + 10, 'Neuroprogresión predice', 'Roboto-Bold', 7.8, PURPLE))
    it.append(text(c2, y + 10, 'Observado', 'Roboto-Bold', 7.8, TEAL))
    y += 14
    rows = [('Familiares sanos', 'sin déficit', 'déficits de memoria, atención y ejecutivas'),
            ('Primer episodio', 'sin déficit', 'perfil igual al de la mitad del curso'),
            ('Pacientes mayores', 'más déficit', 'resultados similares a los de los jóvenes'),
            ('Seguimientos de hasta 10 años', 'declive', 'estabilidad'),
            ('Signos neurológicos menores', '—', 'más frecuentes, con CI premórbido bajo')]
    for lab, a, b in rows:
        it.append(text(x0, y + 13, lab, 'Roboto-Medium', 7.8, INK))
        _cell(it, c1, y, c2 - 6, y + 19, a, PURPLE, size=7.2)
        _cell(it, c2, y, x1, y + 19, b, TEAL, size=7.2)
        y += 21
    y += 10
    _sub(it, x0, y, 'Heterogeneidad en pacientes eutímicos, según análisis de conglomerados')
    y += 8
    w = (x1 - x0 - 16) / 3.0
    for k, (a, b, col) in enumerate((('Un tercio', 'cognición intacta', TEAL), ('Un tercio', 'déficits selectivos',
                                                                               OCHRE),
                                     ('Un tercio', 'déficit global', RED))):
        _box(it, x0 + k * (w + 8), y, x0 + k * (w + 8) + w, y + 30, [a, b], _mix(col, 0.10), col, 7.8)
    return y + 34


def mart24n(n, part):
    _sync()
    return _lamf(
        n, part, 'Neurodesarrollo frente a neuroprogresión: qué explica mejor los datos (2024)', TAGL,
        _rel('E6 · P1323 (revisión crítica, Buenos Aires, 2024)', 'sama22', 'deb24'),
        'El déficit cognitivo global de un tercio de los pacientes precede al primer episodio y se mantiene estable; '
        'encaja mejor con un neurodesarrollo anómalo que con un daño acumulado.',
        'La alternativa del neurodesarrollo (P1323)',
        [('Premisas', 'La neuroprogresión exige dos cosas: ausencia de déficit al principio y empeoramiento con los '
                      'episodios. Ninguna se ha confirmado.'),
         ('Inicio', 'Los déficits ya están en los familiares sanos, en los sujetos de riesgo y en el primer '
                    'episodio.'),
         ('Curso', 'Seguimientos de hasta 10 años y un metaanálisis de 8,9 años muestran estabilidad (P1324).'),
         ('Perfil', 'El tercio con déficit global tendría CI premórbido normal-bajo, más TDAH o rasgos esquizoides, '
                    'más episodios y peor funcionamiento.'),
         ('Estado', 'Propuesta (E6): explica la heterogeneidad y la estabilidad; faltan seguimientos desde el riesgo '
                    'por subgrupos.', ESTADO['Propuesta'])],
        'Esquema, predicciones y subgrupos (P1323)', _fig_mart24n,
        [dict(title='Dos causas', pill='H · P1323', body=[
            'La relación entre déficit y episodios podría deberse a una causa común o a peor adherencia y menos '
            'reconocimiento de los pródromos.']),
         dict(title='Rendimiento', pill='E · P1323', body=[
            'En dos grandes cohortes, tanto un rendimiento escolar alto como uno bajo aumentaron el riesgo de TB.']),
         dict(title='Lectura', pill='I', body=[
            'La falacia de Slater aplicada a los ciclos, en la p. %d; el debate de 2023–2024, en la p. %d.'
            % (pg_new('mart16'), pg_new('deb24'))])],
        'mart24n')


# ================================================================== el debate de 2023–2024
def _fig_deb24(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Siete textos en dos revistas, de enero de 2023 a diciembre de 2024')
    cx = (x0 + x1) / 2.0
    ctext(it, cx - 150, t0 + 20, 'Crítica de la neuroprogresión', 'Roboto-Bold', 8.6, RED)
    ctext(it, cx + 150, t0 + 20, 'Defensa de la neuroprogresión', 'Roboto-Bold', 8.6, BLUE)
    items = [('ene 2023', 'L', 'Samamé (P1318)', '«Una suposición que se', 'mantiene pase lo que pase» · carta'),
             ('ago 2023', 'L', 'Strejilevich y cols. (P1317)', '«¿Hora de pedir', 'disculpas?» · editorial'),
             ('nov 2023', 'L', 'Samamé (P1319)', '¿Qué hace la psiquiatría con las', 'hipótesis refutadas?'),
             ('abr 2024', 'R', 'Yatham y cols. (P1320)', '«La evidencia importa» · editorial', 'de ocho autores'),
             ('may 2024', 'R', 'Vieta (P1321)', '«Por qué lo correcto', 'es erróneo»'),
             ('sep 2024', 'L', 'Samamé (P1322)', 'Réplica a Vieta: falacias', 'e hipótesis ad hoc'),
             ('dic 2024', 'L', 'Martino (P1323)', 'El neurodesarrollo como', 'alternativa')]
    y = t0 + 30
    step = 44
    it.append(line_top(cx, y, cx, y + len(items) * step - 8, stroke=LINE, lw=1.8))
    bw = 230
    for d, side, who, a, b in items:
        col = RED if side == 'L' else BLUE
        dot(it, cx, y + 18, 4.6, col)
        if side == 'L':
            it.append(text(cx + 10, y + 21, d, 'Roboto-Bold', 7.4, GRAY))
        else:
            _rtext(it, cx - 10, y + 21, d, 'Roboto-Bold', 7.4, GRAY)
        bx0 = cx - 14 - bw if side == 'L' else cx + 14
        _box(it, bx0, y + 2, bx0 + bw, y + 38, [who, a, b], _mix(col, 0.07), col, 7.4)
        y += step
    y += 4
    it.append(text(x0, y, 'Bipolar Disorders acoge las cartas y editoriales de 2023 y el de Yatham; Psychological '
                          'Medicine, el resto.', 'Roboto-Regular', 7.2, GRAY))
    return y + 4


def deb24(n, part):
    _sync()
    return _lamf(
        n, part, 'El debate de 2023–2024: ¿hipótesis refutada o modelo útil?', TAGL,
        _rel('E6 · P1317–P1322 (editoriales, cartas y comentarios, 2023–2024) | E6 · P1323 (2024)', 'mart24n', 'argu24'),
        'En 2023–2024, autores de Buenos Aires, Montevideo y Santiago de Chile dieron por refutada la '
        'neuroprogresión; sus defensores respondieron con la evidencia de la intervención precoz.',
        'Dos posturas (P1317–P1323)',
        [('Crítica', 'Los seguimientos no muestran declive; la neuroprogresión sería una hipótesis falsada que se '
                     'mantiene por inercia (P1317–P1319).'),
         ('Defensa', 'Ocho autores de Vancouver, Toronto, Copenhague, Porto Alegre, Barcelona, Washington y Geelong '
                     'firman el editorial de 2024 (P1320).'),
         ('Vieta', 'La evidencia es contradictoria para ambos modelos, pero muchos pacientes pueden empeorar con el número y '
                   'la gravedad de los episodios (P1321).'),
         ('Práctica', 'Para la defensa, reconocer ese declive justifica la intervención temprana; la crítica no niega '
                      'el diagnóstico y el tratamiento precoces.'),
         ('Estado', 'Parcial (E6): la asociación episodios-deterioro está documentada; que la cause el curso, no.',
          ESTADO['Parcial'])],
        'Cronología de las dos posturas (P1317–P1323)', _fig_deb24,
        [dict(title='Clasificación', pill='E6 · P1321', body=[
            'Según Vieta, las clasificaciones actuales no ayudan a decidir si el TB es del neurodesarrollo o '
            'neuroprogresivo.']),
         dict(title='Títulos', pill='I', body=[
            'Los editoriales de 2023 y 2024 carecen de resumen; aquí solo se citan su título, su fecha y sus '
            'firmantes.']),
         dict(title='Lectura', pill='I', body=[
            'El neurodesarrollo como alternativa, en la p. %d; los argumentos cruzados, en la p. %d.'
            % (pg_new('mart24n'), pg_new('argu24'))])],
        'deb24')


# ================================================================== Vieta 2024 frente a Samamé 2024
def _fig_argu24(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cinco argumentos de Vieta y la réplica de Samamé (P1321, P1322)')
    cx = x0 + (x1 - x0) * 0.46
    ctext(it, (x0 + cx) / 2, t0 + 20, 'Argumento (P1321)', 'Roboto-Bold', 8.4, BLUE)
    ctext(it, (cx + x1) / 2 + 8, t0 + 20, 'Réplica (P1322)', 'Roboto-Bold', 8.4, RED)
    pairs = [('Modelo, no hipótesis', 'las hipótesis son verdaderas o falsas; los modelos, mejores o peores',
              'Dar por buena una hipótesis es afirmar el consecuente; un modelo exige haber resistido la refutación.'),
             ('Los episodios maníacos dañan', 'la manía se asocia a peor cognición',
              'Correlación no es causa: el déficit basal predice recaídas más tempranas tras ajustar factores.'),
             ('Buen rendimiento antes del inicio', 'déficit después del diagnóstico',
              'El CI y las notas no excluyen déficits concretos; ni en la vejez ni a largo plazo hay declive.'),
             ('Pérdidas en el seguimiento', 'los más graves abandonan o mueren',
              'Es una hipótesis ad hoc que impide refutar el modelo y tampoco se puede refutar.'),
             ('Rehabilitación funcional', 'los metaanálisis mezclan estudios distintos',
              'Los efectos fueron consistentes y nulos también en los pacientes con déficit (P1325).')]
    y = t0 + 30
    for a, b, r in pairs:
        _box(it, x0, y, cx - 22, y + 42, [a, b], _mix(BLUE, 0.07), BLUE, 7.2)
        arrow(it, cx - 18, y + 21, cx - 2, y + 21, color=GRAY, lw=1.2, head=5.0)
        it.append(rect_top(cx + 2, y, x1, y + 42, 6, fill=_mix(RED, 0.06), stroke=RED, lw=1.0))
        _para(it, cx + 10, y + 15, r, x1 - cx - 20, size=7.3, col=INK)
        y += 50
    y += 6
    _box(it, x0, y, x1, y + 40, ['Riesgo que señala la réplica: la profecía autocumplida',
                                 'Tratar la resistencia como «fase tardía» lleva a más fármacos, que en algunos casos '
                                 'aceleran los ciclos o dañan la cognición.'], _mix(OCHRE, 0.08), OCHRE, 7.6)
    return y + 44


def argu24(n, part):
    _sync()
    return _lamf(
        n, part, 'Argumentos cruzados: Vieta frente a Samamé (2024)', TAGL,
        _rel('E6 · P1321 (comentario, 2024) y P1322 (carta de réplica, 2024) | E2 · P1325 (2023)', 'deb24', 'woll21'),
        'La defensa del modelo apela a la asociación entre manía y cognición; la réplica le opone la falacia de '
        'afirmar el consecuente, las hipótesis ad hoc y la profecía autocumplida.',
        'El intercambio de 2024 (P1321, P1322)',
        [('Fuente', 'El resumen de Vieta y la réplica completa de Samamé; los argumentos de Vieta se recogen tal como '
                    'los cita la réplica.'),
         ('Punto común', 'Ambos admiten una gran heterogeneidad cognitiva en el espectro bipolar.'),
         ('Desacuerdo', 'Para Samamé, sin un proceso único propio del TB, el curso no se puede predecir y el TB no '
                        'sería estadificable.'),
         ('Precocidad', 'La réplica no discute la necesidad del diagnóstico y el tratamiento tempranos.'),
         ('Estado', 'Parcial (E6): debate de expertos; los datos longitudinales favorecen la estabilidad en la '
                    'mayoría.', ESTADO['Parcial'])],
        'Argumentos y réplicas (P1321, P1322)', _fig_argu24,
        [dict(title='Falso dilema', pill='E6 · P1322', body=[
            'Samamé rechaza que su postura sea elegir entre neuroprogresión y neurodesarrollo.']),
         dict(title='Ensayo de Barcelona', pill='E6 · P1322', body=[
            'Según la réplica, ni en el ensayo del grupo de Vieta la rehabilitación funcional superó a la '
            'psicoeducación.']),
         dict(title='Lectura', pill='I', body=[
            'La cognición a casi nueve años, en la p. %d; las seis vías del modelo, en la p. %d.'
            % (pg_new('sama22'), pg_new('woll21'))])],
        'argu24')


for _fn in (prog17, stagtx, stag18, farr20, sama22, mart24n, deb24, argu24):
    _fn.nofix = True   # remisiones ya en la paginación final

PLACE = [('10', 'velo20', prog17), ('10', 'prog17', stagtx), ('10', 'stagtx', stag18), ('10', 'stag18', farr20),
         ('10', 'farr20', sama22), ('10', 'sama22', mart24n), ('10', 'mart24n', deb24), ('10', 'deb24', argu24)]
