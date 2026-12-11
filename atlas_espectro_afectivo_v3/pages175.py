"""Atlas v4.96 · pronóstico y cognición: tratar la cognición, método de los ensayos y remediación (P1212–P1217).

Seis láminas en el cap. 6, tras la ketamina intravenosa (mcin21): las recomendaciones metodológicas de la ISBD para los
ensayos de cognición (P1212, 2017), su revisión sistemática de los ensayos de 2015–2021 (P1213, 2022), el ensayo CRiB
de remediación cognitiva (P1214, 2021), el protocolo CRIIT frente a videojuegos (P1215, 2020), la actividad cerebral en
reposo como predictor de la mejora cognitiva en el primer episodio (P1216, 2025) y los síntomas distintivos como dianas
de neuromodulación (P1217, 2025).

Figuras según el dato: calendario de un ensayo con sus requisitos, burbujas por ensayo y clase de intervención con
cuadrículas de calidad, forest pareado a las semanas 13 y 25, mancuernas de cambio relativo frente al control, embudo
de seguimiento con rendimiento de dos clasificadores y matriz de dimensiones sintomáticas. El estado lo asigna el
atlas (I).
"""
from math import sqrt
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages41 import para
from pages33 import dot, ctext
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL, NOTEFILL  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401

PG = None
POS = {}
TAG = 'RESIDUO · COGNICIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _chev(it, x, y, col=GRAY):
    it.append(line_top(x - 3, y - 4, x + 1, y, stroke=col, lw=1.2))
    it.append(line_top(x - 3, y + 4, x + 1, y, stroke=col, lw=1.2))


def _legend(it, x, y, items, size=8.4):
    for lab, col, kind in items:
        if kind == 'dot':
            dot(it, x + 4, y - 3, 4.0, col)
        elif kind == 'open':
            _mark(it, x + 4, y - 3, col, False, 4.0)
        elif kind == 'sq':
            it.append(rect_top(x, y - 7, x + 8, y + 1, 1, fill=col, stroke=col, lw=0.5))
        it.append(text(x + 13, y, lab, 'Roboto-Regular', size, INK))
        x += sw(lab, 'Roboto-Regular', size) + 32
    return x


# ================================================================== Miskowiak et al. 2017, recomendaciones ISBD
def _fig_misk17(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Calendario recomendado de un ensayo de cognición (semanas desde la aleatorización)')
    g0, g1 = x0 + 104, x1 - 8
    X = _scale(g0, g1, -6, 48)
    lanes = [('Biológica', 6, 12, PURPLE), ('Psicológica', 10, 21, TEAL)]
    top = t0 + 30
    for k, (lab, a, b, col) in enumerate(lanes):
        y = top + k * 30
        _rtext(it, g0 - 10, y + 3.2, lab, 'Roboto-Medium', 9.0, INK)
        it.append(rect_top(X(-6), y - 7, X(0), y + 7, 2, fill=NOTEFILL, stroke=GRAY, lw=0.5))
        it.append(rect_top(X(0), y - 7, X(a), y + 7, 2, fill=col, stroke=col, lw=0.5))
        it.append(rect_top(X(a), y - 7, X(b), y + 7, 2, fill=WHITE, stroke=col, lw=1.0))
        ctext(it, (X(0) + X(b)) / 2, y - 10, 'intervención %d–%d sem' % (a, b), 'Roboto-Medium', 8.2, col)
        f0, f1 = a + 13, b + 26
        it.append(rect_top(X(f0), y - 4, X(f1), y + 4, 2, fill=INFOFILL, stroke=BLUE, lw=0.6))
        ctext(it, (X(f0) + X(f1)) / 2, y - 7, 'seguimiento a 3–6 meses del final', 'Roboto-Regular', 7.8, BLUE)
    ctext(it, (X(-6) + X(0)) / 2, top - 10, 'cribado', 'Roboto-Regular', 7.8, GRAY)
    ya = top + 30 + 16
    it.append(line_top(g0, ya, g1, ya, stroke=LINE, lw=0.6))
    for v in (0, 6, 12, 21, 30, 40, 48):
        it.append(line_top(X(v), ya, X(v), ya + 3, stroke=GRAY, lw=0.6))
        ctext(it, X(v), ya + 13, str(v), 'Roboto-Regular', 8.0, GRAY)
    it.append(text(x0, ya + 30, 'Relleno: duración mínima; contorno: margen hasta la máxima recomendada. Las bandas '
                   'azules dan el intervalo posible del seguimiento.', 'Roboto-Regular', 8.2, GRAY))
    cols = [('Quién entra', NAVY, [
        'Remitidos o en remisión parcial.',
        'Déficit objetivo: ≥0,5 DE bajo la norma en un cribado breve (SCIP, COBRA) o ≥1 DE en dos o más pruebas.',
        'Fuera: trastorno por consumo actual, TCE moderado o grave, enfermedad neurológica o médica inestable, TEC en '
        'los 6 meses previos.',
        'Medicación estable; benzodiacepinas hasta 22,5 mg de oxazepam, ninguna 6 h antes de las pruebas.']),
        ('Qué se mide', PURPLE, [
            'Primaria: un compuesto cognitivo amplio (atención sostenida, memoria verbal, función ejecutiva), próximo a '
            'la ISBD-BANC.',
            'Secundaria clave: la función (FAST, UPSA-B o VRFCAT).',
            'Relevancia: frente al cambio del grupo control, que también aprende las pruebas; un efecto pequeño puede '
            'ser clínicamente útil.']),
        ('Cómo se analiza', TEAL, [
            'Ajustar por los síntomas y usar análisis de rutas para separar la mejora cognitiva de la afectiva '
            '(seudoespecificidad).',
            'Intención de tratar, con imputación múltiple o modelos mixtos.',
            'Opcional: biomarcadores (actividad prefrontal, red neuronal por defecto, volumen del hipocampo).'])]
    bt = ya + 46
    w = (x1 - x0 - 2 * 10) / 3.0
    yend = bt
    body = []
    for k, (h, col, items) in enumerate(cols):
        bx = x0 + k * (w + 10)
        it2 = []
        it2.append(text(bx + 10, bt + 17, h, 'Roboto-Bold', 9.6, col))
        y = bt + 34
        for s in items:
            dot(it2, bx + 13, y - 3, 2.2, col)
            y = para(it2, bx + 20, y, s, w - 28, size=8.5, lead=11.0, color=INK) + 5
        yend = max(yend, y)
        body.append((bx, col, it2))
    for bx, col, it2 in body:
        it.append(rect_top(bx, bt, bx + w, yend + 4, 6, fill=WHITE, stroke=col, lw=1.0))
        it.extend(it2)
    return yend + 4


def misk17(n, part):
    _sync()
    return _lamf(
        n, part, 'Cómo diseñar un ensayo para tratar la cognición en el TB (2017)', TAG,
        _rel('E · P1212 (consenso del grupo de trabajo de la ISBD: 18 expertos de 9 países, 2016–2017)', 'doug18',
             'misk22'),
        'Hay que seleccionar a quien tiene déficit objetivo, medir un compuesto amplio y la función, y separar la mejora '
        'cognitiva de la afectiva.',
        'Recomendaciones de consenso (P1212)',
        [('Método', 'Grupo de trabajo de la ISBD constituido en septiembre de 2016: revisión de la literatura y opinión '
                    'experta, discutidas en una reunión presencial y por correo hasta el consenso.'),
         ('Problema', 'En remisión, el 32–48 % no tiene déficit, el 29–40 % lo tiene selectivo y el 12–40 % global: un '
                      'ensayo sin cribado diluye el efecto en pacientes sin margen de mejora.'),
         ('Fármacos', 'En monoterapia solo los eutimizantes; antipsicóticos y antidepresivos, en eutímicos o cabeza a '
                      'cabeza; antiinflamatorios y neuroprotectores, añadidos frente a placebo.'),
         ('Estadio', 'Proponen ajustar la diana al estadio de la enfermedad y combinar intervenciones (enfoque '
                     'multimodal).'),
         ('Estado', 'Propuesta (E6): consenso de expertos que fija un estándar metodológico, no una prueba de eficacia.',
          ESTADO['Propuesta'])],
        'Calendario y requisitos del ensayo (P1212)', _fig_misk17,
        [dict(title='Cribado', pill='E · P1212', body=[
            'El enriquecimiento con déficit objetivo es la recomendación central: sin él, el efecto techo oculta la '
            'mejora.']),
         dict(title='Función', pill='E · P1212', body=[
            'Una mejora en las pruebas sin traslado a la vida diaria tiene poco valor; por eso la función es la '
            'variable secundaria clave.']),
         dict(title='Lectura', pill='I', body=[
            'Cuántos tienen déficit según la definición, en la p. %d; los ensayos publicados después, en la p. %d.'
            % (pg_new('doug18'), pg_new('misk22'))])],
        'misk17')


# ================================================================== Miskowiak et al. 2022, revisión sistemática
_M22 = [
    ('Remediación cognitiva (6 ECA, N 311)', [
        ('RC informática', 'TB · 72', 72, TEAL), ('RC informática', 'TDM · 22', 22, GRAY),
        ('RC metacognitiva', 'TB · 60', 60, OCHRE), ('RC indiv./grupal', 'TDM · 57', 57, OCHRE),
        ('RC grupal', 'TB · 39', 39, GRAY), ('ABCR grupal', 'TB · 61', 61, OCHRE)]),
    ('Neuromodulación (3 ECA, N 127)', [
        ('tDCS', 'TB · 42', 42, GRAY), ('tDCS, mayores', 'TDM · 33', 33, RED), ('rTMS', 'TB · 52', 52, GRAY)]),
    ('Fármacos (7 ECA, N 421)', [
        ('Azul de metileno', 'TB · 37', 37, RED), ('DHA', 'TB · 31', 31, RED), ('Modafinilo', 'TDM · 60', 60, TEAL),
        ('Lurasidona', 'TB I · 30', 30, TEAL), ('Pramipexol', 'TB · 60', 60, RED), ('Vortioxetina', 'TDM · 48', 48, RED),
        ('Vortioxetina', 'TDM · 151', 151, RED)])]


def _fig_misk22(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Dieciséis ECA en remitidos (2015–febrero de 2021): cada círculo es un ensayo, área según N')
    g0 = x0 + 6
    slot = (x1 - g0) / 7.0
    y = t0 + 26
    for lane, trials in _M22:
        it.append(text(x0, y, lane, 'Roboto-Bold', 9.0, NAVY))
        it.append(line_top(x0, y + 4, x1, y + 4, stroke=LINE, lw=0.5))
        cy = y + 22
        for k, (lab, sub, nn, col) in enumerate(trials):
            cx = g0 + slot * (k + 0.5)
            r = 1.05 * sqrt(nn)
            dot(it, cx, cy, r, col)
            ctext(it, cx, cy + 22, lab, 'Roboto-Medium', 7.8, INK)
            ctext(it, cx, cy + 32, sub, 'Roboto-Regular', 7.8, GRAY)
        y = cy + 52
    y -= 6
    lx = _legend(it, x0, y, [('primaria cognitiva positiva', TEAL, 'dot'),
                             ('primaria negativa, alguna secundaria mejora', OCHRE, 'dot')])
    y += 14
    _legend(it, x0, y, [('negativa', RED, 'dot'), ('sin primaria cognitiva definida', GRAY, 'dot')])
    it.append(text(x0 + 330, y, 'TB · 72 = diagnóstico · N total', 'Roboto-Regular', 8.2, GRAY))
    y += 24
    _head(it, x0, y, 'Calidad del conjunto (cada cuadro, un ensayo)')
    y += 10
    rows = [('Riesgo de sesgo (RoB 2)', [(3, TEAL, 'bajo'), (12, OCHRE, 'algunas dudas'), (1, RED, 'alto')]),
            ('Cribado previo del déficit', [(5, TEAL, 'sí'), (11, LINE, 'no')])]
    for lab, parts in rows:
        it.append(text(x0, y + 10, lab, 'Roboto-Medium', 8.8, INK))
        xx = x0 + 150
        for cnt, col, tag in parts:
            for _ in range(cnt):
                it.append(rect_top(xx, y, xx + 12, y + 12, 1.5, fill=col, stroke=col, lw=0.5))
                xx += 15
            xx += 2
        tx = xx + 8
        it.append(text(tx, y + 10, ' · '.join('%s %d' % (tag, cnt) for cnt, col, tag in parts), 'Roboto-Regular', 8.4,
                       GRAY))
        y += 20
    return y


def misk22(n, part):
    _sync()
    return _lamf(
        n, part, 'Ensayos para mejorar la cognición en remitidos: balance 2015–2021', TAG,
        _rel('E · P1213 (revisión sistemática PRISMA 2020 con RoB 2, búsqueda hasta febrero de 2021)', 'misk17',
             'straw21'),
        'La remediación cognitiva da los resultados más constantes; la neuromodulación no muestra eficacia clara, y '
        'modafinilo y lurasidona, solo señales iniciales.',
        'Revisión sistemática (P1213)',
        [('Método', 'PubMed, PsycInfo, EMBASE y Cochrane desde 2015, cuando se cerraron dos revisiones previas: 2.901 '
                    'registros cribados, 63 leídos completos y 16 ECA (N 859) en TDM o TB remitidos.'),
         ('Remediación', 'Un ensayo en el TB mejora la variable principal; otro, sin principal definida, mejora 5 de 11 '
                         'medidas; los otros cuatro fallan en ella, pero mejoran dominios secundarios.'),
         ('Fármacos', 'Modafinilo en dosis única (TDM) y lurasidona abierta 6 semanas (TB I) son positivos; azul de '
                      'metileno, DHA, pramipexol y vortioxetina, negativos.'),
         ('Cifras', 'El resumen cuenta dos ensayos de remediación positivos y el texto, uno; los ensayos de fármacos '
                    'suman 417 participantes, no los 421 declarados.'),
         ('Estado', 'Parcial (E2): ensayos pequeños y heterogéneos, sin metaanálisis; solo 5 de 16 cribaron el déficit '
                    'objetivo.', ESTADO['Parcial'])],
        'Ensayos por clase de intervención y calidad (P1213)', _fig_misk22,
        [dict(title='Sesgos', pill='E · P1213', body=[
            'Muestras pequeñas, falta de cribado del déficit, ausencia de una variable principal y ocultación de la '
            'secuencia sin describir.']),
         dict(title='Recomendación', pill='E · P1213', body=[
            'Más muestra, cribar el dominio diana, una sola variable principal, traslado a la vida diaria, enfoques '
            'multimodales y neuroimagen.']),
         dict(title='Lectura', pill='I', body=[
            'El método que se recomendaba, en la p. %d; uno de los ensayos de remediación, en la p. %d.'
            % (pg_new('misk17'), pg_new('straw21'))])],
        'misk22')


# ================================================================== Strawbridge et al. 2021, ensayo CRiB
def _fig_straw(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Efecto estandarizado frente al tratamiento habitual (IC 95 %), por intención de tratar (N 60)')
    lx, g0, g1 = x0 + 150, x0 + 162, x1 - 92
    X = _scale(g0, g1, 0, 1.6)
    rows = [('CI (WASI)', (0.52, 0.10, 0.94), (0.71, 0.29, 1.13)),
            ('Memoria de trabajo', (0.45, 0.06, 0.84), (0.70, 0.31, 1.10)),
            ('Función ejecutiva (Hotel)', (0.68, 0.08, 1.28), (0.93, 0.33, 1.54)),
            ('Compuesto cognitivo', None, (0.68, 0.28, 1.06)),
            ('Recuerdo verbal (VPA2)', None, (0.45, 0.13, 0.78)),
            ('Fluidez verbal (FAS)', None, (0.52, 0.17, 0.86)),
            ('Velocidad (DSST)', None, (0.35, 0.03, 0.67)),
            ('Velocidad (búsqueda de símbolos)', None, (0.66, 0.25, 1.06)),
            ('Función (FAST)', (0.45, 0.15, 0.76), (0.49, 0.18, 0.80)),
            ('Capacidad funcional (UPSA)', (0.56, 0.11, 1.01), None),
            ('Logro de metas (GAS)', 'gas', 'gas')]
    top, pitch = t0 + 30, 21.0
    bot = top + pitch * (len(rows) - 1) + 12
    for t in (0, 0.4, 0.8, 1.2, 1.6):
        it.append(line_top(X(t), top - 12, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, _f(t, 1), 'Roboto-Regular', 8.0, GRAY)
    for k, (lab, a, b) in enumerate(rows):
        y = top + k * pitch
        _rtext(it, lx, y + 3.2, lab, 'Roboto-Medium', 8.8, INK)
        if a == 'gas':
            it.append(text(X(1.6) + 6, y - 1, '3,46 [2,33–4,58]', 'Roboto-Bold', 8.2, BLUE))
            it.append(text(X(1.6) + 6, y + 9, '2,02 [0,89–3,14]', 'Roboto-Bold', 8.2, PURPLE))
            it.append(text(X(0) + 6, y + 3.2, 'fuera de escala', 'Roboto-Regular', 8.2, GRAY))
            continue
        for v, dy, col in ((a, -3.5, BLUE), (b, 3.5, PURPLE)):
            if v is None:
                continue
            m, lo, hi = v
            _whisk(it, X, y + dy, lo, hi, col)
            _mark(it, X(m), y + dy, col, True, 3.8)
        txt = '  /  '.join(_f(v[0]) if v else 'n. s.' for v in (a, b))
        it.append(text(X(1.6) + 6, y + 3.2, txt, 'Roboto-Medium', 8.4, INK))
    y = bot + 30
    _legend(it, x0, y, [('semana 13 (fin de la terapia)', BLUE, 'dot'), ('semana 25', PURPLE, 'dot')])
    it.append(text(x0 + 380, y, 'n. s.: sin diferencia en esa semana', 'Roboto-Regular', 8.2, GRAY))
    y += 26
    _head(it, x0, y, 'Viabilidad')
    y += 22
    chips = [('226 identificados', NAVY), ('60 aleatorizados (36 %)', NAVY), ('29 CRT / 31 TAU', PURPLE),
             ('22 de 29 con más de 20 h', TEAL), ('abandonos 2 / 5', TEAL)]
    xx = x0
    for k, (s, col) in enumerate(chips):
        w = sw(s, 'Roboto-Medium', 8.6) + 16
        it.append(rect_top(xx, y - 11, xx + w, y + 6, 8, fill=WHITE, stroke=col, lw=1.0))
        it.append(text(xx + 8, y + 0.5, s, 'Roboto-Medium', 8.6, col))
        xx += w
        if k < len(chips) - 1:
            _chev(it, xx + 9, y - 2.5)
            xx += 18
    return y + 12


def straw21(n, part):
    _sync()
    return _lamf(
        n, part, 'Remediación cognitiva en el TB: el ensayo CRiB (2021)', TAG,
        _rel('E · P1214 (ECA de prueba de concepto, evaluadores ciegos, ISRCTN32290525, Londres 2016–2018)', 'misk22',
             'bern20'),
        'Doce semanas de terapia individual son viables y aceptadas; el efecto sobre el CI, la memoria de trabajo, la '
        'función ejecutiva y la función crece a las 25 semanas.',
        'Diseño y hallazgos (P1214)',
        [('Muestra', '60 adultos de 18–65 años con TB I o II sin episodio actual (HAMD y YMRS < 8 en dos ocasiones): 70 % '
                     'TB I, 68 % mujeres; el 67 % rendía ≥0,5 DE bajo la norma en dos o más pruebas.'),
         ('Terapia', 'CIRCuiTS, programa en parte informático guiado por un terapeuta, procedente de la psicosis: media de '
                     '25 h (0–48) en 12 semanas, añadido al tratamiento habitual.'),
         ('Primarias', 'Viabilidad y aceptabilidad: reclutamiento de 2,3 pacientes al mes y satisfacción alta (el 95 % de '
                       '21 notó mejoría). Sin acontecimientos adversos graves.'),
         ('Coste', 'Coste medio de la terapia, 629,70 £; con los mismos AVAC (0,40 frente a 0,41), el tratamiento '
                   'habitual la domina, con gran incertidumbre.'),
         ('Estado', 'Parcial (E3): prueba de concepto pequeña, sin corrección por comparaciones múltiples; pide un ensayo '
                    'definitivo.', ESTADO['Parcial'])],
        'Efectos a las semanas 13 y 25 y viabilidad (P1214)', _fig_straw,
        [dict(title='Variable principal', pill='I', body=[
            'La revisión de la p. %d trata el DSST como variable principal y lo da por negativo; el ensayo declara '
            'primarias la viabilidad y la aceptabilidad.' % pg_new('misk22')]),
         dict(title='Ánimo', pill='E · P1214', body=[
            'En la semana 25 la HAMD fue algo mayor con la terapia (6 frente a 4; efecto 0,59): la mejora cognitiva no '
            'se explica por el ánimo.']),
         dict(title='Lectura', pill='I', body=[
            'Otro protocolo de remediación, con control activo, en la p. %d.' % pg_new('bern20')])],
        'straw21')


# ================================================================== Bernabei et al. 2020, protocolo CRIIT
_B20 = [('Función ejecutiva', [('Copia de la figura de Rey', 25.15, 31.37, 26.67, 25.96, 0.665, 1),
                               ('WCST', 109.92, 91.21, 103.88, 104.46, 0.221, -1),
                               ('Fluidez fonológica', 28.82, 30.13, 25.77, 25.81, 0.036, 1),
                               ('TMT-B', 139.44, 111.25, 144.29, 142.81, 0.121, -1)]),
        ('Memoria', [('Recuerdo diferido verbal (RAVLT)', 6.99, 8.27, 6.96, 6.87, 0.149, 1),
                     ('Recuerdo diferido de la figura', 8.17, 12.47, 7.72, 7.88, 0.223, 1)]),
        ('Atención', [('Búsqueda visual', 44.42, 46.31, 43.40, 42.26, 0.110, 1),
                      ('TMT-A', 56.02, 47.48, 54.92, 55.81, 0.141, -1),
                      ('Símbolos y dígitos', 34.59, 36.96, 36.48, 36.77, 0.033, 1)]),
        ('Función e impulsividad', [('Perfil de habilidades (LSP)', 125.25, 136.62, 124.85, 126.03, 0.350, 1),
                                    ('Impulsividad (Barratt)', 69.62, 52.44, 67.22, 66.48, 0.667, -1)])]


def _eta_col(e):
    return GRAY if e < 0.06 else (OCHRE if e <= 0.14 else PURPLE)


def _fig_bern(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cambio de T0 a T1 en cada grupo (%, signo positivo = mejora) e interacción grupo × tiempo')
    lx, g0, g1 = x0 + 190, x0 + 200, x1 - 70
    X = _scale(g0, g1, -10, 55)
    top = t0 + 30
    y = top
    ys = []
    for dom, rows in _B20:
        it.append(text(x0, y + 3, dom, 'Roboto-Bold', 8.8, NAVY))
        y += 15
        for lab, a0, a1, c0, c1, eta, sg in rows:
            pa = sg * (a1 - a0) / a0 * 100
            pc = sg * (c1 - c0) / c0 * 100
            ys.append((y, lab, pa, pc, eta))
            y += 17.5
        y += 3
    bot = y - 6
    for t in (-10, 0, 10, 20, 30, 40, 50):
        it.append(line_top(X(t), top - 8, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, {-10: '−10', 0: '0'}.get(t, '+%d' % t), 'Roboto-Regular', 8.0, GRAY)
    ctext(it, g1 + 36, top - 10, 'η² parcial', 'Roboto-Regular', 7.8, GRAY)
    for yy, lab, pa, pc, eta in ys:
        _rtext(it, lx, yy + 3.2, lab, 'Roboto-Regular', 8.6, INK)
        it.append(line_top(X(pc), yy, X(pa), yy, stroke=LINE, lw=2.4))
        _mark(it, X(pc), yy, GRAY, False, 4.0)
        dot(it, X(pa), yy, 4.4, PURPLE)
        col = _eta_col(eta)
        it.append(rect_top(g1 + 14, yy - 7, g1 + 58, yy + 7, 6, fill=WHITE, stroke=col, lw=1.0))
        ctext(it, g1 + 36, yy + 3.2, _f(eta, 3), 'Roboto-Medium', 8.2, col)
    y = bot + 30
    _legend(it, x0, y, [('CRIIT (n 27)', PURPLE, 'dot'), ('videojuegos (n 27)', GRAY, 'open')])
    y += 15
    it.append(text(x0, y, 'η² parcial:', 'Roboto-Regular', 8.2, INK))
    _legend(it, x0 + 52, y, [('< 0,06 pequeño (n. s.)', GRAY, 'sq'), ('0,07–0,14 medio', OCHRE, 'sq'),
                             ('> 0,14 grande', PURPLE, 'sq')], size=8.2)
    y += 15
    y = para(it, x0, y, 'Porcentajes calculados por el atlas con las medias de la tabla 3; en WCST, TMT y Barratt se '
             'invierte el signo porque bajar es mejorar.', x1 - x0, size=8.2, lead=10.6, color=GRAY)
    return y


def bern20(n, part):
    _sync()
    return _lamf(
        n, part, 'Remediación con metacognición frente a videojuegos en eutimia (2020)', TAG,
        _rel('E · P1215 (ECA de un centro, Roma; ciego solo para el paciente)', 'straw21', 'yuan25'),
        'Veinte sesiones mejoran memoria, función ejecutiva, función social e impulsividad frente a un control activo; '
        'no hubo seguimiento tras el final.',
        'Diseño y hallazgos (P1215)',
        [('Muestra', '54 pacientes con TB eutímico al menos 3 meses, de 18 a 50 años, sin otro trastorno del eje I y con '
                     'al menos una prueba en rango patológico; 21 TB I y 6 TB II por grupo.'),
         ('CRIIT', '20 sesiones individuales de 60 minutos, 3 por semana, durante 7 semanas: ejercicios de COGPACK, '
                   'monitorización de estrategias y psicoeducación con enfoque metacognitivo.'),
         ('Control', 'El mismo número de sesiones con videojuegos de razonamiento, planificación o atención; 5 abandonos '
                     'en cada grupo, analizados por intención de tratar.'),
         ('Conflictos', 'La primera autora imparte formación en COGPACK, sin relación directa ni pago declarado de la '
                        'empresa.'),
         ('Estado', 'Parcial (E3): evaluador no ciego, sin seguimiento, función medida con una escala de la '
                    'esquizofrenia (LSP) y efecto de práctica solo atenuado en dos pruebas.', ESTADO['Parcial'])],
        'Cambio relativo por prueba y tamaño de la interacción (P1215)', _fig_bern,
        [dict(title='Sin cambio', pill='E · P1215', body=[
            'La fluidez fonológica y los símbolos y dígitos no mejoraron; ambas estaban en rango normal al inicio.']),
         dict(title='Barratt', pill='I', body=[
            'La impulsividad es autoinformada: el paciente sabía qué tratamiento recibía, y la caída de 17 puntos puede '
            'reflejar un cambio de autopercepción.']),
         dict(title='Lectura', pill='I', body=[
            'Otro ensayo de remediación, a 25 semanas, en la p. %d; un posible predictor de la mejora, en la p. %d.'
            % (pg_new('straw21'), pg_new('yuan25'))])],
        'bern20')


# ================================================================== Yuan, Xu et al. 2025, fALFF y mejora cognitiva
def _fig_yuan(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Seguimiento: pacientes evaluados y proporción con mejora cognitiva fiable')
    g0 = x0 + 150
    X = _scale(g0, x1 - 120, 0, 100)
    st = [('Primer episodio sin tratar', 96, None), ('Resonancia válida', 92, None),
          ('Evaluados a 12 semanas', 57, 24), ('Evaluados a 24 semanas', 47, 25)]
    y = t0 + 26
    for lab, nn, imp in st:
        _rtext(it, g0 - 10, y + 3.2, lab, 'Roboto-Medium', 8.8, INK)
        it.append(rect_top(X(0), y - 7, X(nn), y + 7, 2, fill=NOTEFILL, stroke=GRAY, lw=0.6))
        if imp:
            it.append(rect_top(X(0), y - 7, X(imp), y + 7, 2, fill=TEAL, stroke=TEAL, lw=0.6))
            s = '%d · mejoran %d (%d %%)' % (nn, imp, round(imp * 100.0 / nn))
        else:
            s = str(nn)
        it.append(text(X(nn) + 8, y + 3.2, s, 'Roboto-Medium', 8.6, INK))
        y += 22
    it.append(text(x0, y + 2, 'Mejora fiable: el T del RBANS sube 10 puntos o más (índice de cambio fiable 9,91). '
                   '55 controles sanos de comparación.', 'Roboto-Regular', 8.2, GRAY))
    b = y + 30
    _head(it, x0, b, 'Rendimiento de los clasificadores con la fALFF basal (sin muestra de validación independiente)')
    lx, h0, h1 = x0 + 150, x0 + 162, x1 - 40
    Z = _scale(h0, h1, 50, 100)
    tasks = [('TB frente a controles', [(72.78, 65.28, 77.17), (74.15, 82.61, 60.00)], 'cingular media'),
             ('Mejora a 12 semanas', [(82.58, 80.71, 90.00), (84.21, 75.00, 90.91)], 'frontal medio'),
             ('Mejora a 24 semanas', [(85.33, 68.67, 100.0), (82.98, 84.00, 81.82)], 'frontal medio')]
    mets = [('exactitud', NAVY), ('sensibilidad', TEAL), ('especificidad', OCHRE)]
    top = b + 30
    pitch = 40
    bot = top + pitch * 2 + 22
    for t in (50, 60, 70, 80, 90, 100):
        it.append(line_top(Z(t), top - 12, Z(t), bot, stroke=LINE, lw=0.5))
        ctext(it, Z(t), bot + 12, '%d %%' % t, 'Roboto-Regular', 8.0, GRAY)
    for k, (lab, (knn, svm), reg) in enumerate(tasks):
        y = top + k * pitch
        _rtext(it, lx, y + 3, lab, 'Roboto-Medium', 8.8, INK)
        _rtext(it, lx, y + 14, 'región: ' + reg, 'Roboto-Regular', 7.8, GRAY)
        for v, (m, col) in zip(knn, mets):
            it.append(rect_top(Z(v) - 3.6, y - 3.6, Z(v) + 3.6, y + 3.6, 0.8, fill=col, stroke=col, lw=0.5))
        for v, (m, col) in zip(svm, mets):
            dot(it, Z(v), y + 13, 4.0, col)
        it.append(text(h1 + 12, y + 3, 'KNN', 'Roboto-Regular', 7.6, GRAY))
        it.append(text(h1 + 12, y + 16, 'SVM', 'Roboto-Regular', 7.6, GRAY))
    y = bot + 30
    x = _legend(it, x0, y, [(m, col, 'dot') for m, col in mets])
    it.append(rect_top(x, y - 7, x + 7, y, 0.8, fill=GRAY, stroke=GRAY, lw=0.5))
    it.append(text(x + 12, y, 'KNN', 'Roboto-Regular', 8.4, INK))
    dot(it, x + 50, y - 3.5, 3.8, GRAY)
    it.append(text(x + 58, y, 'SVM', 'Roboto-Regular', 8.4, INK))
    return y + 8


def yuan25(n, part):
    _sync()
    return _lamf(
        n, part, 'Actividad cerebral en reposo y mejora cognitiva tras el primer episodio (2025)', TAG,
        _rel('E · P1216 (cohorte de 24 semanas con rs-fMRI basal, Changsha, China)', 'bern20', 'zahn25'),
        'Menor actividad basal en el giro frontal medio derecho distingue a quien mejora; la región se eligió y se puso a '
        'prueba en los mismos pacientes.',
        'Diseño y hallazgos (P1216)',
        [('Muestra', '96 pacientes de 16–45 años con TB en el primer episodio, sin tratamiento previo y con menos de 5 '
                     'años de curso (68,5 % en depresión, 23,9 % mixtos), y 55 controles emparejados.'),
         ('Basal', 'Los pacientes rinden peor en todos los subtests del RBANS y en el Stroop, y tienen menor fALFF en la '
                   'corteza cingular media derecha, que se relaciona con la HAMD (r −0,23).'),
         ('Predicción', 'Quien mejora tenía menor fALFF basal en el frontal medio derecho que quien no mejora; esa fALFF '
                        'se relaciona con el cambio visuoespacial a 12 semanas (r −0,28; p 0,041).'),
         ('Texto', 'El tratamiento recibido en el seguimiento no se describe en el artículo; el texto invierte las '
                   'cifras de muestra incluida (92) y original (96).'),
         ('Estado', 'Sin probar (E4): sin muestra de validación independiente, con pérdida de la mitad de la cohorte a '
                    '24 semanas y fases mezcladas.', ESTADO['Sin probar'])],
        'Seguimiento y rendimiento de la predicción (P1216)', _fig_yuan,
        [dict(title='Circularidad', pill='I', body=[
            'La región que mejor separa los grupos se buscó en esos mismos grupos: la exactitud del 82–85 % está '
            'sobrestimada mientras no se replique fuera.']),
         dict(title='Valor', pill='E · P1216', body=[
            'Es el primer intento de predecir con neuroimagen la evolución del déficit cognitivo, en pacientes sin '
            'medicación previa.']),
         dict(title='Lectura', pill='I', body=[
            'Remediación cognitiva con control activo, en la p. %d; dianas de neuromodulación según los síntomas, en la '
            'p. %d.' % (pg_new('bern20'), pg_new('zahn25'))])],
        'yuan25')


# ================================================================== Zahn 2025, psicopatología y dianas
_Z25 = [('Autoestima', 'bi', 'sí', 'sí', 'sí'), ('Interés', 'bi', 'sí', 'sí', 'sí'),
        ('Ánimo', 'multi', 'sí', 'hipomanía', 'sí'), ('Energía', 'bi', 'sí', 'hipomanía', 'sí'),
        ('Actividad', 'bi', 'sí', 'hipomanía', 'no'), ('Esperanza', 'bi', 'sí', 'sí', 'no'),
        ('Culpa', 'bi', 'sí', 'sí', 'no'), ('Placer', 'bi', 'sí', 'no', 'no'), ('Sueño', 'multi', 'sí', 'TB', 'no'),
        ('Curso del pensamiento', 'bi', 'sí', 'TB', 'no'), ('Embotamiento', 'uni', 'sí', 'no', 'no'),
        ('Ansiedad', 'uni', 'sí', 'no', 'no'), ('Apetito', 'bi', 'si baja', 'no', 'no'),
        ('Agresividad', 'bi', 'sí', 'no', 'no'), ('Sociabilidad', 'bi', 'sí', 'no', 'no')]
_ZCOL = {'sí': TEAL, 'no': WHITE, 'hipomanía': OCHRE, 'TB': OCHRE, 'si baja': OCHRE}


def _fig_zahn(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Dimensiones sintomáticas transculturales de los trastornos del ánimo')
    lx = x0 + 130
    cols = [('polos', 52), ('presente en los episodios', 104), ('distingue manía y depresión', 104),
            ('distingue del resto de trastornos', 104)]
    cx, xs = lx + 8, []
    for h, w in cols:
        xs.append((cx, w))
        cx += w + 6
    top = t0 + 34
    for (cx, w), (h, _) in zip(xs, cols):
        ctext(it, cx + w / 2, top - 10, h, 'Roboto-Medium', 7.8, GRAY)
    pitch = 15.5
    for k, (lab, pol, nec, ep, dis) in enumerate(_Z25):
        y = top + k * pitch
        key = k < 2
        _rtext(it, lx, y + 7.8, lab, 'Roboto-Bold' if key else 'Roboto-Regular', 8.6, NAVY if key else INK)
        cx, w = xs[0]
        ctext(it, cx + w / 2, y + 7.8, pol, 'Roboto-Regular', 8.2, INK)
        for (cx, w), v in zip(xs[1:], (nec, ep, dis)):
            col = _ZCOL[v]
            it.append(rect_top(cx, y + 1, cx + w, y + 12.5, 2, fill=col, stroke=LINE if v == 'no' else col, lw=0.6))
            lab2 = {'sí': 'sí', 'no': 'no', 'hipomanía': 'solo la hipomanía', 'TB': 'solo en el TB',
                    'si baja': 'solo si baja'}[v]
            ctext(it, cx + w / 2, y + 9.6, lab2, 'Roboto-Medium', 7.6, WHITE if v != 'no' else GRAY)
    y = top + len(_Z25) * pitch + 4
    it.append(rect_top(x0, top - 1, x1, top + 2 * pitch - 1, 3, fill=None, stroke=NAVY, lw=1.0))
    y += 12
    _head(it, x0, y, 'Dianas propuestas para las dos dimensiones distintivas y prueba disponible')
    y += 10
    tg = [('Autoestima y culpa', 'conectividad del lóbulo temporal anterior superior derecho con la corteza subgenual',
           'dos ECA de prueba de concepto con neurorretroalimentación por RMf, en depresión mayor'),
          ('Interés afiliativo', 'red septo-hipotalámica', 'sin ensayos'),
          ('Interés hedónico', 'estriado ventral (anhedonia anticipatoria)', 'un protocolo publicado, sin resultados')]
    for lab, tgt, ev in tg:
        it.append(text(x0, y + 10, lab, 'Roboto-Bold', 8.6, PURPLE))
        yy = para(it, x0 + 118, y + 10, tgt, 230, size=8.4, lead=10.4, color=INK)
        yy2 = para(it, x0 + 362, y + 10, ev, x1 - x0 - 362, size=8.4, lead=10.4, color=GRAY)
        y = max(yy, yy2) + 1
    return y


def zahn25(n, part):
    _sync()
    return _lamf(
        n, part, 'Síntomas distintivos del ánimo como dianas de neuromodulación (2025)', TAG,
        _rel('E · P1217 (revisión narrativa de un autor, sin búsqueda sistemática)', 'yuan25', 'misk17'),
        'Solo la autoestima y el interés son a la vez necesarios en los episodios y distintivos de cada polo y del '
        'trastorno: son las dianas más específicas.',
        'Revisión narrativa (P1217)',
        [('Método', 'Psicopatología fenomenológica de Jaspers combinada con análisis de redes de síntomas; el autor '
                    'reconoce que no fue posible una revisión sistemática.'),
         ('Estados', 'Propone cuatro estados de ánimo, deprimido, ansioso, irritable y eufórico, que evolucionan y se '
                     'mezclan, a partir de los estados mixtos de Kraepelin.'),
         ('Mecanismo', 'Sesgos de interiorización y exteriorización de la culpa y el elogio, junto con tendencias de '
                       'acción de aproximación o retirada, sostendrían cada estado.'),
         ('Ansiedad', 'Podría ser un síntoma primario en un subgrupo de depresión crónica; en un ensayo, los rasgos de '
                      'ansiedad predijeron a qué rama respondía cada paciente.'),
         ('Estado', 'Marco (E6): modelo teórico de un autor; los ensayos de validación de dianas son pequeños y casi '
                    'todos en depresión unipolar.', ESTADO['Marco'])],
        'Dimensiones sintomáticas y dianas (P1217)', _fig_zahn,
        [dict(title='TB', pill='E · P1217', body=[
            'La subida de la autoestima respecto al propio nivel previo no ocurre en ningún otro síndrome: es distintiva '
            'de la hipomanía incluso en formas leves.']),
         dict(title='Ensayos', pill='E · P1217', body=[
            'Una sesión que reforzó la conectividad temporal-subgenual elevó la autoestima en la depresión remitida; en '
            'la resistente, tres sesiones no superaron al control.']),
         dict(title='Lectura', pill='I', body=[
            'Un predictor de imagen de la mejora cognitiva, en la p. %d; cómo diseñar un ensayo de cognición, en la p. '
            '%d.' % (pg_new('yuan25'), pg_new('misk17'))])],
        'zahn25')


for _f2 in (misk17, misk22, straw21, bern20, yuan25, zahn25):
    _f2.nofix = True

PLACE = [('6', 'mcin21', misk17), ('6', 'misk17', misk22), ('6', 'misk22', straw21), ('6', 'straw21', bern20),
         ('6', 'bern20', yuan25), ('6', 'yuan25', zahn25)]
