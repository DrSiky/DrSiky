"""Atlas v5.05 · neuroprogresión del trastorno bipolar: hipótesis, biomarcadores por estadio y su crítica (P1299–P1316).

Nueve láminas en el cap. 10, tras la inmunogenética de la respuesta al litio: vías biológicas propuestas (P1299, 2021;
P1300, 2021), biomarcadores por estadio (P1301, 2023; P1302, 2009; P1303, 2014), primer episodio frente a episodios
múltiples (P1304, 2023), factores distales y proximales (P1305, 2016), aceleración de ciclos y falacia de Slater
(P1306, 2016; P1307–P1309, 1998–1999; P1310, 2012), cognición y estadio (P1311, 2015; P1312, 2014; P1314, 2026),
seguimientos cognitivos (P1313, 2020), resonancia longitudinal (P1315, 2022) y demencia (P1316, 2020).

Figuras según el dato: ciclo de vías, matriz de estudios por estadio, tabla de coincidencias entre cohortes, diagrama
de flujo de factores, cronología de estudios con esquema de la falacia, tabla de estadios con mosaico de diseños,
bosque de cambios con línea de vida, tamaños de efecto y bosque de OR. El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow  # noqa: F401
from layout31 import text, rect_top, line_top, sw  # noqa: F401
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _whisk  # noqa: F401
from pages177 import _mix, _legend, _logx, _n  # noqa: F401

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


def _cell(it, x0, t, x1, b, s, col, fill=True):
    it.append(rect_top(x0 + 2, t + 2, x1 - 2, b - 2, 3, fill=_mix(col, 0.13) if fill else WHITE, stroke=_mix(col, 0.6),
                       lw=0.6))
    ctext(it, (x0 + x1) / 2, (t + b) / 2 + 3, s, 'Roboto-Medium', 7.4, col if fill else GRAY)


# ================================================================== Wollenhaupt-Aguiar 2021 y Calkin 2021: vías
_WV = [('Inflamación', 'citocinas, DAMP, microglía', OCHRE), ('Estrés oxidativo', 'lípidos, proteínas, ADN', RED),
       ('Señal de calcio', 'homeostasis alterada', BLUE), ('Retículo endoplásmico', 'respuesta al estrés', TEAL),
       ('Mitocondria', 'energía y apoptosis', PURPLE), ('Plasticidad', 'BDNF y resiliencia celular', NAVY)]


def _fig_woll21(it, x0, t0, x1, t1):
    from math import cos, sin, pi
    _head(it, x0, t0 + 2, 'Seis vías entrelazadas alrededor de los episodios recurrentes (modelo de P1299)')
    cx, cy, R = x0 + 190, t0 + 140, 108
    for k, (lab, note, col) in enumerate(_WV):
        a = -pi / 2 + k * pi / 3
        nx, ny = cx + R * cos(a), cy + R * sin(a)
        it.append(line_top(cx, cy, nx, ny, stroke=_mix(col, 0.5), lw=1.0))
    _box(it, cx - 62, cy - 22, cx + 62, cy + 22, ['Episodios', 'afectivos recurrentes'], _mix(NAVY, 0.10), NAVY, 8.2)
    for k, (lab, note, col) in enumerate(_WV):
        a = -pi / 2 + k * pi / 3
        nx, ny = cx + R * cos(a), cy + R * sin(a)
        _box(it, nx - 64, ny - 17, nx + 64, ny + 17, [lab, note], _mix(col, 0.12), col, 7.6)
    # consecuencias
    rx0, rx1 = x0 + 400, x1
    it.append(text(rx0, t0 + 24, 'Consecuencias clínicas', 'Roboto-Bold', 8.6, NAVY))
    yy = t0 + 34
    for s in ('Deterioro cognitivo', 'Deterioro funcional', 'Menor resiliencia al estrés', 'Vulnerabilidad a nuevos episodios'):
        _box(it, rx0, yy, rx1, yy + 30, [s], _mix(GRAY, 0.10), GRAY, 8.0)
        yy += 40
    arrow(it, cx + 120, cy - 8, rx0 - 6, t0 + 90, color=GRAY, lw=1.2)
    arrow(it, rx0 - 6, yy - 26, cx + 70, cy + 18, color=RED, lw=1.2)
    it.append(text(rx0, yy + 2, 'El bucle se cierra: cada episodio agrava las vías.', 'Roboto-Regular', 7.4, RED))
    # Calkin
    y = t0 + 292
    _sub(it, x0, y, 'Hipótesis metabólica (P1300): de la resistencia a la insulina a la barrera hematoencefálica')
    y += 10
    steps = [('Resistencia a la insulina', '> 50 % de los pacientes', OCHRE), ('Inflamación', 'vías compartidas', RED),
             ('Fuga de la barrera', 'proporcional a la gravedad', PURPLE), ('Curso crónico', 'y resistente', NAVY)]
    w = (x1 - x0 - 3 * 18) / 4.0
    for k, (a, b, col) in enumerate(steps):
        bx = x0 + k * (w + 18)
        _box(it, bx, y, bx + w, y + 38, [a, b], _mix(col, 0.10), col, 7.8)
        if k < 3:
            arrow(it, bx + w + 2, y + 19, bx + w + 16, y + 19, color=GRAY, lw=1.2, head=5.0)
    y += 54
    it.append(text(x0, y, 'Dianas que proponen los autores: metformina u otros sensibilizadores a la insulina, y losartán '
                          'para la barrera; sin ensayos que las validen.', 'Roboto-Regular', 7.6, GRAY))
    return y + 6


def woll21(n, part):
    _sync()
    return _lamf(
        n, part, 'Seis vías entrelazadas: la hipótesis biológica de la neuroprogresión (2021)', TAGL,
        _rel('E6 · P1299 (opinión de expertos, 2021) y P1300 (artículo de hipótesis con datos propios, 2021)',
             'herr24i', 'grew23'),
        'Inflamación, estrés oxidativo, calcio, retículo, mitocondria y plasticidad formarían un círculo que cada '
        'episodio agrava; es un modelo explicativo, no una vía demostrada.',
        'Vías de la neuroprogresión (P1299, P1300)',
        [('Definición', 'La progresión clínica es el efecto de los episodios repetidos sobre el curso; la '
                        'neuroprogresión, su base biológica, solo en un subgrupo de pacientes.'),
         ('Vías', 'Inflamación, estrés oxidativo, señal de calcio, disfunción del retículo endoplásmico y de la '
                  'mitocondria, y pérdida de plasticidad y de resiliencia celular.'),
         ('Bucle', 'Tras varios episodios, las citocinas y los patrones moleculares de daño mantendrían activa la '
                   'microglía, con poda sináptica y muerte neuronal.'),
         ('Metabolismo', 'Más de la mitad de los pacientes de los autores tiene resistencia a la insulina; la fuga '
                         'de la barrera se asoció a ella y a la gravedad (P1300).'),
         ('Estado', 'Propuesta (E6): integra hallazgos transversales y preclínicos; ninguna vía se ha probado como '
                    'causa del curso progresivo.', ESTADO['Propuesta'])],
        'Ciclo de vías y cadena metabólica (P1299, P1300)', _fig_woll21,
        [dict(title='Circularidad', pill='E6 · P1299', body=[
            'Los episodios agravarían las vías y las vías aumentarían la vulnerabilidad a nuevos episodios: el modelo '
            'no separa causa de consecuencia.']),
         dict(title='Dianas', pill='H · P1300', body=[
            'Metformina y losartán son hipótesis de prevención del curso neuroprogresivo, no indicaciones '
            'establecidas.']),
         dict(title='Lectura', pill='I', body=[
            'La neuroprogresión como modelo de curso, en la p. %d; los biomarcadores por estadio, en la p. %d.'
            % (pg_new('neuroprog'), pg_new('grew23'))])],
        'woll21')


# ================================================================== Grewal 2023: biomarcadores por estadio
_GR = [('Kauer-Sant’Anna 2009', '30 / 30 · suero', ('menos BDNF e IL-6, más TNF-α', BLUE), ('más IL-6, IL-10 y TNF-α', RED),
        ('más IL-6 y TNF-α, menos BDNF', RED)),
       ('Andreazza 2009', '30 / 30 · suero', ('sin diferencias', None), ('más 3-nitrotirosina', RED),
        ('más GR, GST y 3-nitrotirosina', RED)),
       ('Panizzutti 2015', '17 / 14 · suero', ('sin diferencias', None), ('sin diferencias', None),
        ('más eotaxina (CCL11)', RED)),
       ('Tatay-Manteiga 2017', '25 / 23 · sangre', ('menos IL-10', BLUE), ('más IL-10', RED),
        ('más TNF-α y leucocitos', RED)),
       ('Fries 2014', '10 / 14 · eje HHA', ('sin diferencias', None), ('metilación de FKBP5', RED),
        ('más cortisol tras dexametasona', RED)),
       ('Barbé-Tuana 2016', '14 / 12 · ADN', ('no comunicado', None), ('telómeros más cortos', BLUE),
        ('telómeros más cortos', BLUE)),
       ('Strakowski 2002', '18 / 17 · RM', ('ventrículos mayores', PURPLE), ('putamen mayor', PURPLE),
        ('ventrículos mayores', PURPLE)),
       ('Cao 2016', '15 / 16 · RM', ('sin diferencias', None), ('sin diferencias', None), ('hipocampo menor', PURPLE)),
       ('Duarte 2018', '14 / 15 · RM', ('no comunicado', None), ('menos cuerpo calloso y SB', PURPLE),
        ('menos cuerpo calloso, SB y SG', PURPLE))]


def _fig_grew23(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Estudios de estadio: hallazgos significativos en cada comparación (P1301, tabla 1)')
    c0 = x0 + 140
    cw = (x1 - c0) / 3.0
    y = t0 + 14
    for k, h in enumerate(('Tardío frente a temprano', 'Temprano frente a controles', 'Tardío frente a controles')):
        ctext(it, c0 + cw * (k + 0.5), y + 10, h, 'Roboto-Bold', 8.0, NAVY)
    y += 18
    rh = 25
    for name, nn, *cells in _GR:
        it.append(text(x0, y + 11, name, 'Roboto-Bold', 7.8, INK))
        it.append(text(x0, y + 21, nn, 'Roboto-Regular', 7.0, GRAY))
        for k, (s, col) in enumerate(cells):
            _cell(it, c0 + cw * k, y, c0 + cw * (k + 1), y + rh, s, col or GRAY, fill=col is not None)
        y += rh
    y += 14
    _legend(it, x0, y, [('aumento', _mix(RED, 0.5), 'sq'), ('descenso', _mix(BLUE, 0.5), 'sq'),
                        ('cambio en neuroimagen', _mix(PURPLE, 0.5), 'sq'), ('sin cambio', _mix(GRAY, 0.3), 'sq')],
            size=7.6)
    it.append(text(x0, y + 15, 'Tamaños: temprano / tardío. GR y GST: glutatión reductasa y S-transferasa; SB y SG: '
                               'sustancia blanca y gris; HHA: hipotálamo-hipófisis-suprarrenal.', 'Roboto-Regular', 7.0,
                   GRAY))
    y += 30
    _box(it, x0, y, x1, y + 34, ['Edad y estadio van juntos', 'En el estudio pionero, el grupo tardío tenía 41,4 años de '
                                 'media y el temprano 22,4 (P1302): la comparación no separa enfermedad de edad.'],
         _mix(OCHRE, 0.08), OCHRE, 7.8)
    return y + 38


def grew23(n, part):
    _sync()
    return _lamf(
        n, part, 'Biomarcadores por estadio: 35 estudios, casi todos pequeños (2023)', TAGL,
        _rel('E2 · P1301 (revisión sistemática, 35 estudios, Newcastle-Ottawa) | E4 · P1302 (60 pacientes y 60 '
             'controles, 2009) | E6 · P1303 (revisión, 2014)', 'woll21', 'huan23f'),
        'Los ventrículos mayores y la pérdida de sustancia gris son lo más constante del estadio tardío; la '
        'inflamación periférica aparece ya en el temprano.',
        'Revisión sistemática de biomarcadores (P1301)',
        [('Diseño', 'Revisión registrada en PROSPERO: 871 registros cribados, 35 estudios incluidos y calidad '
                    'valorada con la escala de Newcastle-Ottawa.'),
         ('Estadios', 'Los modelos más usados fueron el de Kapczinski (2009) y el de Rosa (2014), que estadifican por '
                      'el funcionamiento entre episodios.'),
         ('Hallazgo', 'Lo más constante: ventrículos mayores y menos sustancia gris con la progresión; la inflamación '
                      'periférica aparece ya en los estadios tempranos.'),
         ('Límite', 'Grupos de 6 a 30 pacientes, diseños transversales y estadios definidos de formas distintas en '
                    'cada estudio.'),
         ('Estado', 'Parcial (E2): la dirección es coherente, pero ningún marcador separa estadios en un paciente '
                    'concreto.', ESTADO['Parcial'])],
        'Matriz de estudios por estadio (P1301, P1302)', _fig_grew23,
        [dict(title='BDNF', pill='E · P1302', body=[
            'Bajo solo en el estadio tardío y en correlación inversa con los años de enfermedad (60 pacientes con TB '
            'I, 2009).']),
         dict(title='Revisiones', pill='E6 · P1303', body=[
            'Las revisiones de 2014 ya ordenaban neurotrofinas, inflamación y estrés oxidativo como mecanismos de '
            'progresión.']),
         dict(title='Lectura', pill='I', body=[
            'El primer episodio frente a los múltiples, en la p. %d; la resonancia longitudinal, en la p. %d.'
            % (pg_new('huan23f'), pg_new('abe22'))])],
        'grew23')


# ================================================================== Huang 2023: primer episodio frente a múltiples
_HU = [('Función ejecutiva (WCST)', ('peor', RED), ('—', None), 'p < 0,05'),
       ('Grelina', ('más alta', RED), ('más alta', RED), 'p = 0,002'),
       ('Proteína C reactiva', ('más baja', BLUE), ('—', None), 'p = 0,040'),
       ('TNF-α', ('sin diferencia', None), ('más alto', RED), 'TB > controles')]


def _fig_huan23(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'TB I de 18 a 39 años: tamaños de grupo y diferencias significativas (P1304)')
    y = t0 + 16
    X = _scale(x0 + 150, x1 - 40, 0, 45)
    for lab, v, col in (('Primer episodio', 31, TEAL), ('Episodios múltiples', 38, PURPLE), ('Controles', 43, GRAY)):
        _rtext(it, x0 + 140, y + 11, lab, 'Roboto-Medium', 8.0, INK)
        it.append(rect_top(X(0), y + 2, X(v), y + 16, 2, fill=_mix(col, 0.5), stroke=col, lw=0.6))
        it.append(text(X(v) + 6, y + 13, str(v), 'Roboto-Bold', 8.4, col))
        y += 22
    y += 14
    c0 = x0 + 170
    cw = (x1 - 90 - c0) / 2.0
    ctext(it, c0 + cw * 0.5, y, 'Múltiples frente a primer episodio', 'Roboto-Bold', 8.0, NAVY)
    ctext(it, c0 + cw * 1.5, y, 'TB frente a controles', 'Roboto-Bold', 8.0, NAVY)
    it.append(text(x1 - 84, y, 'Contraste', 'Roboto-Bold', 8.0, NAVY))
    y += 8
    for lab, a, b, p in _HU:
        it.append(text(x0, y + 15, lab, 'Roboto-Medium', 8.0, INK))
        for k, (s, col) in enumerate((a, b)):
            _cell(it, c0 + cw * k, y, c0 + cw * (k + 1), y + 24, s, col or GRAY, fill=col is not None)
        it.append(text(x1 - 84, y + 15, p, 'Roboto-Regular', 7.4, GRAY))
        y += 26
    it.append(text(x0, y + 12, 'También se midieron IL-6, leptina, adiponectina e insulina. Ni la PCR, ni el TNF-α ni la '
                               'grelina se asociaron a la función ejecutiva.', 'Roboto-Regular', 7.4, GRAY))
    y += 28
    _sub(it, x0, y, 'Dos cohortes, el mismo dibujo en el estadio avanzado')
    y += 8
    w = (x1 - x0 - 12) / 2.0
    _box(it, x0, y, x0 + w, y + 56, ['Kauer-Sant’Anna 2009 (P1302)', 'Tardío frente a temprano: más TNF-α,',
                                     'menos IL-6 y menos BDNF'], _mix(NAVY, 0.07), NAVY, 7.8)
    _box(it, x0 + w + 12, y, x1, y + 56, ['Huang 2023 (P1304)', 'Múltiples frente a primero: PCR más baja,',
                                          'TNF-α alto en todo el TB'], _mix(PURPLE, 0.07), PURPLE, 7.8)
    return y + 60


def huan23f(n, part):
    _sync()
    return _lamf(
        n, part, 'Primer episodio frente a episodios múltiples: cognición y citocinas (2023)', TAGL,
        _rel('E4 · P1304 (Taipéi: 31 primeros episodios, 38 con episodios múltiples y 43 controles; transversal) | '
             'E4 · P1302 (2009)', 'grew23', 'pass16'),
        'Con episodios múltiples, la función ejecutiva es peor y la grelina más alta, pero la PCR es más baja que en '
        'el primer episodio; nada de ello explicó la cognición.',
        'Estadio, inflamación y apetito (P1304)',
        [('Muestra', 'Adultos jóvenes con TB I en el primer episodio o en una recurrencia, emparejados con controles '
                     'por edad y sexo.'),
         ('Medidas', 'PCR, IL-6, TNF-α, leptina, adiponectina, grelina e insulina, y el test de clasificación de '
                     'tarjetas de Wisconsin.'),
         ('Hallazgo', 'Los de episodios múltiples rindieron peor y tenían más grelina y menos PCR; todo el grupo TB '
                      'tenía más TNF-α y grelina que los controles.'),
         ('Sin enlace', 'Ninguno de los marcadores se asoció al rendimiento ejecutivo: el peor rendimiento no se '
                        'explica por la inflamación medida.'),
         ('Estado', 'Parcial (E4): transversal y pequeño; la PCR baja con la recurrencia contradice el modelo '
                    'inflamatorio simple.', ESTADO['Parcial'])],
        'Grupos, diferencias y coincidencias (P1304, P1302)', _fig_huan23,
        [dict(title='Grelina', pill='E · P1304', body=[
            'Las hormonas del apetito entran en el estudio del estadio por la carga metabólica del trastorno y de '
            'sus fármacos.']),
         dict(title='Paradoja', pill='I', body=[
            'IL-6 y PCR bajan en el estadio avanzado en las dos cohortes: el patrón no es una inflamación que solo '
            'crece.']),
         dict(title='Lectura', pill='I', body=[
            'La matriz de estudios por estadio, en la p. %d; los factores clínicos de mal curso, en la p. %d.'
            % (pg_new('grew23'), pg_new('pass16'))])],
        'huan23f')


# ================================================================== Passos 2016: factores distales y proximales
def _fig_pass16(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Factores asociados a un curso neuroprogresivo y sus desenlaces (P1305, figura 2)')
    cols = [('Distales', NAVY, ['Trauma infantil y abuso verbal', 'Riesgo genético y familiar', 'Estrés psicosocial temprano']),
            ('Proximales', OCHRE, ['Número de episodios, sobre todo maníacos', 'Consumo de alcohol, cannabis y tabaco',
                                   'TEPT, TDAH y ansiedad comórbidos', 'Comorbilidad médica (≥ 3 enfermedades)']),
            ('Desenlaces', RED, ['Intervalos más cortos', 'Refractariedad al tratamiento', 'Deterioro cognitivo y funcional',
                                 'Más hospitalizaciones', 'Intentos de suicidio'])]
    w = (x1 - x0 - 2 * 26) / 3.0
    y0 = t0 + 16
    for k, (h, col, items) in enumerate(cols):
        bx = x0 + k * (w + 26)
        it.append(rect_top(bx, y0, bx + w, y0 + 22, 4, fill=col, stroke=col, lw=0.6))
        ctext(it, bx + w / 2, y0 + 15, h, 'Roboto-Bold', 8.6, WHITE)
        yy = y0 + 30
        for s in items:
            _box(it, bx, yy, bx + w, yy + 28, [s], _mix(col, 0.09), _mix(col, 0.7), 7.6)
            yy += 34
        if k < 2:
            arrow(it, bx + w + 3, y0 + 100, bx + w + 23, y0 + 100, color=GRAY, lw=1.4, head=6.0)
    y = y0 + 30 + 5 * 34 + 10
    it.append(text(x0, y, 'Los factores distales actuarían a través de los proximales (sensibilización y sensibilización '
                          'cruzada); la ausencia de todos se asocia a un curso benigno.', 'Roboto-Regular', 7.4, GRAY))
    y += 18
    _sub(it, x0, y, 'Dos cifras que limitan la generalización')
    y += 8
    w2 = (x1 - x0 - 12) / 2.0
    _box(it, x0, y, x0 + w2, y + 50, ['30–62 %', 'de pacientes con deterioro cognitivo clínicamente',
                                      'significativo, según la serie'], _mix(OCHRE, 0.08), OCHRE, 7.8)
    _box(it, x0 + w2 + 12, y, x1, y + 50, ['≈ 1/3', 'de respondedores excelentes al litio, sin',
                                           'episodios en 10 años o más'], _mix(TEAL, 0.08), TEAL, 7.8)
    return y + 54


def pass16(n, part):
    _sync()
    return _lamf(
        n, part, 'Factores distales y proximales de un curso neuroprogresivo (2016)', TAGL,
        _rel('E2 · P1305 (revisión sistemática, 114 estudios hasta marzo de 2016, PubMed y EMBASE)', 'huan23f',
             'mart16'),
        'Trauma, episodios y comorbilidad se asocian a peor curso, pero la progresión no es la regla: las '
        'trayectorias del TB son muy variables.',
        'Áreas de controversia (P1305)',
        [('Revisión', '114 estudios seleccionados por dos revisores sobre 886 resúmenes; autores del grupo de '
                      'Porto Alegre con Vieta y Berk.'),
         ('Riesgo', 'El número de episodios, el trauma temprano y la comorbilidad psiquiátrica y médica se asocian a '
                    'desenlaces desfavorables.'),
         ('Marcador', 'El número de episodios maníacos es el marcador clínico más sólidamente ligado a la '
                      'neuroprogresión en el TB.'),
         ('Límite', 'Casi todo procede de estudios transversales, expuestos a sesgo; faltan cohortes que integren '
                    'imagen, cognición y biomarcadores.'),
         ('Estado', 'Marco (E2): ordena asociaciones conocidas en un modelo; no prueba que los factores causen la '
                    'progresión.', ESTADO['Marco'])],
        'Diagrama de factores y desenlaces (P1305)', _fig_pass16,
        [dict(title='Litio', pill='E · P1305', body=[
            'Los respondedores excelentes tienen cognición y BDNF normales tras años de enfermedad: la recurrencia no '
            'deja huella obligada.']),
         dict(title='Tratamiento', pill='E · P1305', body=[
            'En una muestra estadificada, monoterapia en el estadio I y tres fármacos o clozapina en los estadios III '
            'y IV.']),
         dict(title='Lectura', pill='I', body=[
            'La crítica a la aceleración de ciclos, en la p. %d; la manía y la corteza prefrontal en resonancia, en la '
            'p. %d.' % (pg_new('mart16'), pg_new('abe22'))])],
        'pass16')


# ================================================================== Martino 2016 y registro danés: aceleración de ciclos
_MS = [('1921', 'Kraepelin', 'Los intervalos se acortan con la evolución (observación clínica, citada en P1306).', OCHRE),
       ('1998', 'Kessing (P1307)', '8.737 pacientes con ≥ 2 ingresos: en el TB pesa más un intervalo corto que la '
                                   'secuencia de intervalos.', GRAY),
       ('1999', 'Kessing (P1309)', '20.350 primeros ingresos: el riesgo sube con los episodios aun ajustando la '
                                   'fragilidad individual.', OCHRE),
       ('1999', 'Turvey (en P1306)', 'Cohorte del NIMH: la duración del ciclo aumentó, no disminuyó, en 10 años.', BLUE),
       ('2012', 'Baldessarini (P1310)', '128 TB I desde el primer episodio, 5,7 años y 6,5 episodios: curso aleatorio '
                                        'o caótico.', BLUE)]


def _fig_mart16(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cronología de la prueba clínica de la aceleración de ciclos')
    y = t0 + 14
    lx = x0 + 34
    it.append(line_top(lx, y + 4, lx, y + 5 * 34 - 4, stroke=LINE, lw=1.4))
    for yr, who, s, col in _MS:
        dot(it, lx, y + 12, 5.0, col)
        _rtext(it, lx - 10, y + 15, yr, 'Roboto-Bold', 8.0, INK)
        it.append(text(lx + 14, y + 10, who, 'Roboto-Bold', 8.0, col))
        it.append(text(lx + 14, y + 22, s, 'Roboto-Regular', 7.4, INK))
        y += 34
    _legend(it, x0, y + 6, [('a favor', OCHRE, 'dot'), ('en contra', BLUE, 'dot'), ('matiza', GRAY, 'dot')], size=7.6)
    y += 26
    _sub(it, x0, y, 'Esquema de la falacia de Slater (1938): dos pacientes sin progresión')
    y += 16
    tx0, tx1 = x0 + 120, x1 - 10
    T = _scale(tx0, tx1, 0, 20)
    for lab, step, col in (('Recurrente: cada 2 años', 2, RED), ('Estable: cada 7 años', 7, TEAL)):
        it.append(text(x0, y + 4, lab, 'Roboto-Medium', 7.8, col))
        it.append(line_top(T(0), y, T(20), y, stroke=LINE, lw=1.0))
        v = 0
        while v <= 20:
            dot(it, T(v), y, 3.6, col)
            v += step
        y += 20
    for v in (0, 5, 10, 15, 20):
        ctext(it, T(v), y + 2, '%d a' % v, 'Roboto-Regular', 7.0, GRAY)
    y += 16
    it.append(text(x0, y, 'El intervalo medio del ciclo 1 promedia a los dos pacientes (4,5 años); el del ciclo 5 solo '
                          'incluye al recurrente (2 años).', 'Roboto-Regular', 7.4, INK))
    it.append(text(x0, y + 12, 'El ciclo «se acorta» en el agregado sin que ningún paciente progrese.', 'Roboto-Bold',
                   7.4, RED))
    return y + 18


def mart16(n, part):
    _sync()
    return _lamf(
        n, part, '¿Se aceleran los ciclos? Registro danés, falacia de Slater y curso aleatorio', TAGL,
        _rel('E6 · P1306 (revisión crítica, 2016) | E4 · P1307, P1308 (registro danés, 1998), P1309 (modelos de '
             'fragilidad, 1999) y P1310 (cohorte prospectiva, 2012)', 'pass16', 'card15'),
        'La aceleración de ciclos, pilar clínico de la neuroprogresión, resiste en el registro danés pero no en la '
        'cohorte de primeros episodios: es propia de un subgrupo.',
        'Recurrencia y progresión (P1306–P1310)',
        [('Argumento', 'Con cada episodio se acortarían los intervalos de bienestar: la observación de Kraepelin en '
                       'la que se apoya la neuroprogresión.'),
         ('Sesgo', 'Quien recae mucho desde el principio domina los ciclos tardíos de una cohorte y fabrica una '
                   'aceleración aparente (falacia de Slater, 1938).'),
         ('Dinamarca', 'Con modelos de fragilidad en 20.350 primeros ingresos, el riesgo de recurrencia siguió '
                       'subiendo con los episodios en el TB (P1309).'),
         ('Desde el inicio', '128 pacientes con TB I seguidos desde el primer episodio: solo el 28 % tuvo una '
                             'pendiente nula, el resto disperso al azar (P1310).'),
         ('Estado', 'No apoyada como regla (E4): la aceleración afectaría a un 25–40 % de los hospitalizados con '
                    'TB I, según la revisión crítica.', ESTADO['No apoyada'])],
        'Cronología y esquema de la falacia (P1306–P1310)', _fig_mart16,
        [dict(title='Sensibilización', pill='E · P1308', body=[
            'Un intervalo corto entre los primeros ingresos predijo demencia; el curso con intervalos decrecientes no '
            'predijo nada.']),
         dict(title='Espectro', pill='E6 · P1306', body=[
            'No hay datos de aceleración en el TB II ni en las formas leves: casi toda la prueba procede de pacientes '
            'hospitalizados.']),
         dict(title='Lectura', pill='I', body=[
            'La cognición según el estadio, en la p. %d; los factores de mal curso, en la p. %d.'
            % (pg_new('card15'), pg_new('pass16'))])],
        'mart16')


# ================================================================== Cardoso 2015, Rosa 2014 y Ji 2026: cognición
_RS = [('I', 'Eutimia sin síntomas entre episodios', ('igual', None), ('igual', None)),
       ('II', 'Síntomas o comorbilidad entre episodios', ('peor', RED), ('igual', None)),
       ('III', 'Deterioro cognitivo o funcional marcado', ('peor', RED), ('peor', RED)),
       ('IV', 'Sin autonomía por el deterioro', ('peor', RED), ('peor', RED))]


def _fig_card15(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Diseños de los 39 estudios revisados (P1311)')
    y = t0 + 14
    s, g = 13, 3
    for i in range(39):
        r, c = divmod(i, 20)
        bx, by = x0 + c * (s + g), y + r * (s + g)
        if i < 30:
            col, fill = GRAY, _mix(GRAY, 0.35)
        elif i < 32:
            col, fill = PURPLE, PURPLE
        else:
            col, fill = PURPLE, WHITE
        it.append(rect_top(bx, by, bx + s, by + s, 2, fill=fill, stroke=col, lw=0.8))
    lx = x0 + 20 * (s + g) + 14
    it.append(text(lx, y + 9, '30 transversales: asociación con episodios,', 'Roboto-Regular', 7.6, INK))
    it.append(text(lx, y + 20, 'hospitalizaciones y años de enfermedad', 'Roboto-Regular', 7.6, INK))
    it.append(text(lx, y + 32, '9 longitudinales: solo 2 (rellenos) con relación', 'Roboto-Bold', 7.6, PURPLE))
    y += 52
    _sub(it, x0, y, 'Estadios de Kapczinski en 54 pacientes eutímicos frente a 43 controles (P1312)')
    y += 10
    c1, c2 = x0 + 330, x0 + 465
    ctext(it, (c1 + c2) / 2, y + 8, 'Funcionamiento (FAST)', 'Roboto-Bold', 7.8, NAVY)
    ctext(it, (c2 + x1) / 2, y + 8, 'Cognición', 'Roboto-Bold', 7.8, NAVY)
    y += 14
    for st, d, a, b in _RS:
        it.append(text(x0, y + 15, 'Estadio %s' % st, 'Roboto-Bold', 8.0, INK))
        it.append(text(x0 + 62, y + 15, d, 'Roboto-Regular', 7.6, INK))
        for (xa, xb), (s2, col) in (((c1, c2), a), ((c2, x1), b)):
            _cell(it, xa, y, xb, y + 24, s2 + ' que controles', col or GRAY, fill=col is not None)
        y += 26
    it.append(text(x0, y + 10, 'La puntuación FAST creció de forma lineal del estadio I al IV; los estadios I y II '
                               'rindieron como los controles en las pruebas cognitivas.', 'Roboto-Regular', 7.4, GRAY))
    y += 22
    _box(it, x0, y, x1, y + 40, ['Definición circular', 'Si el estadio se define por el funcionamiento entre episodios, '
                                 'que los tardíos funcionen y rindan peor estaba en la definición (P1306).'],
         _mix(OCHRE, 0.08), OCHRE, 7.8)
    return y + 44


def card15(n, part):
    _sync()
    return _lamf(
        n, part, 'Cognición y curso: lo que muestran los cortes transversales', TAGL,
        _rel('E2 · P1311 (revisión sistemática, 39 estudios, 2015) y P1314 (revisión sistemática, 2026) | E4 · P1312 '
             '(97 participantes, 2014)', 'mart16', 'szmu20'),
        'Más episodios y años de enfermedad acompañan a peor cognición en los estudios transversales, pero solo 2 de 9 '
        'seguimientos hallaron un deterioro ligado al curso.',
        'Neuroprogresión y cognición (P1311, P1312, P1314)',
        [('Revisión', '39 estudios hasta enero de 2015: 30 transversales y 9 longitudinales, casi todos con pacientes '
                      'eutímicos y medicados.'),
         ('Asociación', 'Más episodios, ingresos y años de enfermedad se acompañan de peor velocidad de procesamiento, '
                        'memoria verbal y función ejecutiva.'),
         ('Seguimiento', 'Solo 2 de 9 estudios longitudinales vincularon curso y cognición; el envejecimiento no la '
                         'deteriora más que en los controles.'),
         ('2026', 'La revisión sistemática más reciente repite el patrón: asociación en los cortes transversales, '
                  'estabilidad en los seguimientos (P1314).'),
         ('Estado', 'Parcial (E2): asociación transversal sólida; progresión longitudinal no demostrada.',
          ESTADO['Parcial'])],
        'Mosaico de diseños y tabla de estadios (P1311, P1312)', _fig_card15,
        [dict(title='Reserva', pill='E · P1311', body=[
            'Los mayores con muchos episodios podrían tener más riesgo de demencia por una reserva cognitiva menor.']),
         dict(title='Familiares', pill='E · P1311', body=[
            'Los familiares de primer grado ya muestran déficits en memoria verbal, inhibición y atención, antes de '
            'cualquier episodio.']),
         dict(title='Lectura', pill='I', body=[
            'El metaanálisis de seguimientos, en la p. %d; la demencia en el TB, en la p. %d.'
            % (pg_new('szmu20'), pg_new('velo20'))])],
        'card15')


# ================================================================== Szmulewicz 2020: seguimientos cognitivos
def _fig_szmu20(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cambio cognitivo en el seguimiento (DME agrupada, IC 95 %, efectos aleatorios)')
    g0, g1 = x0 + 220, x1 - 120
    X = _scale(g0, g1, -1.0, 0.6)
    y = t0 + 20
    ytop = y
    rows = [('Inicio reciente', '8 estudios · 284 pacientes · 17 meses', 0.12, -0.06, 0.30, TEAL),
            ('TB en la vejez', '4 estudios · 153 pacientes · 33 meses', -0.35, -0.84, 0.15, PURPLE)]
    for lab, note, m, lo, hi, col in rows:
        y += 34
        _rtext(it, g0 - 12, y - 2, lab, 'Roboto-Bold', 8.4, INK)
        _rtext(it, g0 - 12, y + 10, note, 'Roboto-Regular', 7.2, GRAY)
        _whisk(it, X, y, lo, hi, col, lw=1.6)
        _mark(it, X(m), y, col, False, 5.4)
        it.append(text(X(hi) + 8, y + 3, '%s (%s a %s)' % (_f(m, 2), _f(lo, 2), _f(hi, 2)), 'Roboto-Bold', 8.0, col))
    y += 22
    it.append(line_top(X(0), ytop + 12, X(0), y, stroke=GRAY, lw=0.9))
    for v in (-1.0, -0.5, 0.0, 0.5):
        ctext(it, X(v), y + 12, _f(v, 1), 'Roboto-Regular', 7.4, GRAY)
    it.append(text(x0, y + 28, 'Ningún intervalo excluye el cero: no se detectó deterioro. Ningún moderador (duración, '
                               'estado afectivo, carga farmacológica) fue significativo.', 'Roboto-Regular', 7.4, GRAY))
    y += 52
    _sub(it, x0, y, 'La cognición a lo largo de la vida, según los datos disponibles')
    y += 14
    segs = [('Antes del inicio', 'déficits en familiares de primer grado', 'P1311', NAVY),
            ('Primer año', 'sin deterioro (DME 0,12)', 'P1313', TEAL),
            ('Edad media', 'déficits estables en seguimientos cortos', 'P1306', GRAY),
            ('Vejez', 'sin deterioro significativo (DME −0,35)', 'P1313', PURPLE)]
    w = (x1 - x0) / 4.0
    for k, (a, b, ref, col) in enumerate(segs):
        bx = x0 + k * w
        it.append(rect_top(bx + 2, y, bx + w - 2, y + 10, 2, fill=_mix(col, 0.6), stroke=col, lw=0.6))
        ctext(it, bx + w / 2, y + 26, a, 'Roboto-Bold', 8.0, col)
        ctext(it, bx + w / 2, y + 38, b, 'Roboto-Regular', 7.0, INK)
        ctext(it, bx + w / 2, y + 49, ref, 'Roboto-Regular', 7.0, GRAY)
    y += 62
    _box(it, x0, y, x1, y + 34, ['Lectura de los autores', 'Déficits previos al inicio y estables después apuntan a '
                                 'factores del neurodesarrollo, no a un daño que se acumula en la mayoría.'],
         _mix(TEAL, 0.08), TEAL, 7.8)
    return y + 38


def szmu20(n, part):
    _sync()
    return _lamf(
        n, part, 'Seguimientos cognitivos desde el inicio: sin deterioro medible (2020)', TAGL,
        _rel('E2 · P1313 (metaanálisis: 12 estudios longitudinales, 437 pacientes)', 'card15', 'abe22'),
        'Ni en el primer año tras el diagnóstico ni en la vejez se detectó un declive cognitivo; los déficits parecen '
        'previos y estables en la mayoría de los pacientes.',
        'Metaanálisis de seguimientos (P1313)',
        [('Diseño', 'Estudios con evaluación cognitiva repetida en el año del diagnóstico o en la vejez; diferencia '
                    'de medias estandarizada del cambio.'),
         ('Inicio', '8 estudios, 284 pacientes, 17 meses de media: sin deterioro (DME 0,12; IC −0,06 a 0,30).'),
         ('Vejez', '4 estudios, 153 pacientes, 33 meses: sin deterioro significativo (DME −0,35; IC −0,84 a 0,15).'),
         ('Moderadores', 'Ni la duración del seguimiento, ni el estado afectivo, ni la carga farmacológica '
                         'modificaron el resultado.'),
         ('Estado', 'No apoyada (E2) la tesis de un declive cognitivo progresivo en la mayoría de los pacientes.',
          ESTADO['No apoyada'])],
        'Bosque de cambios y línea de vida (P1313)', _fig_szmu20,
        [dict(title='Potencia', pill='I', body=[
            'Seguimientos cortos y muestras pequeñas no descartan un declive lento en un subgrupo de pacientes.']),
         dict(title='Vejez', pill='E · P1313', body=[
            'La estimación negativa en la vejez tiene un intervalo ancho: es el tramo con menos datos y más '
            'incertidumbre.']),
         dict(title='Lectura', pill='I', body=[
            'La cognición en los cortes transversales, en la p. %d; la resonancia longitudinal, en la p. %d.'
            % (pg_new('card15'), pg_new('abe22'))])],
        'szmu20')


# ================================================================== Abé 2022: ENIGMA longitudinal
def _fig_abe22(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Dos resonancias por persona en 14 centros (P1315)')
    y = t0 + 16
    X = _scale(x0 + 120, x1 - 60, 0, 1000)
    for lab, v, col in (('Pacientes con TB', 307, PURPLE), ('Controles', 925, GRAY)):
        _rtext(it, x0 + 110, y + 11, lab, 'Roboto-Medium', 8.0, INK)
        it.append(rect_top(X(0), y + 2, X(v), y + 16, 2, fill=_mix(col, 0.5), stroke=col, lw=0.6))
        it.append(text(X(v) + 6, y + 13, _n(v), 'Roboto-Bold', 8.4, col))
        y += 22
    y += 12
    _sub(it, x0, y, 'Tasa anual de cambio en el TB frente a controles')
    y += 8
    rows = [('Volumen ventricular', 'crece más deprisa', RED), ('Corteza fusiforme y parahipocampal',
                                                               'se adelgaza más despacio', BLUE),
            ('Grosor cortical global', 'sin adelgazamiento acelerado', None)]
    for lab, s, col in rows:
        it.append(text(x0, y + 15, lab, 'Roboto-Medium', 8.0, INK))
        _cell(it, x0 + 230, y, x1, y + 24, s, col or GRAY, fill=col is not None)
        y += 26
    y += 12
    _sub(it, x0, y, 'Tamaño de los efectos de grupo (d de Cohen) frente a las referencias convencionales')
    y += 22
    D = _scale(x0 + 20, x1 - 20, 0, 0.8)
    it.append(line_top(D(0), y, D(0.8), y, stroke=LINE, lw=1.4))
    for v, lab in ((0.2, 'pequeño'), (0.5, 'mediano'), (0.8, 'grande')):
        it.append(line_top(D(v), y - 6, D(v), y + 6, stroke=GRAY, lw=0.8))
        ctext(it, D(v), y + 18, '%s · %s' % (_f(v, 1), lab), 'Roboto-Regular', 7.2, GRAY)
    it.append(rect_top(D(0.18), y - 5, D(0.22), y + 5, 2, fill=PURPLE, stroke=PURPLE, lw=0.6))
    ctext(it, D(0.20), y - 10, '0,18–0,22', 'Roboto-Bold', 8.0, PURPLE)
    y += 34
    _sub(it, x0, y, 'Dentro de los pacientes')
    y += 8
    _box(it, x0, y, x1, y + 40, ['Más episodios maníacos o hipomaníacos entre las dos resonancias',
                                 'se asociaron a un adelgazamiento cortical más rápido, sobre todo en la corteza '
                                 'prefrontal.'], _mix(RED, 0.07), RED, 8.0)
    return y + 44


def abe22(n, part):
    _sync()
    return _lamf(
        n, part, 'Resonancia longitudinal: ventrículos, corteza y episodios maníacos (2022)', TAGL,
        _rel('E4 · P1315 (ENIGMA, grupo de trabajo del TB: 307 pacientes y 925 controles con dos resonancias)',
             'szmu20', 'velo20'),
        'En el mayor estudio longitudinal no hubo adelgazamiento cortical acelerado, pero los ventrículos crecieron más '
        'y la manía repetida se asoció a pérdida prefrontal.',
        'ENIGMA longitudinal (P1315)',
        [('Muestra', '307 pacientes con TB y 925 controles de 14 centros, de 40 ± 17 años, con dos resonancias y '
                     'medición con FreeSurfer.'),
         ('Grupo', 'Los ventrículos crecieron más deprisa en el TB; la corteza fusiforme y la parahipocampal se '
                   'adelgazaron más despacio (d de 0,18 a 0,22).'),
         ('Manía', 'Más episodios maníacos o hipomaníacos entre las dos resonancias, adelgazamiento cortical más '
                   'rápido, sobre todo prefrontal.'),
         ('Alcance', 'La progresión estructural, si existe, se liga a la manía y no a la enfermedad en general.'),
         ('Estado', 'Parcial (E4): el mayor estudio longitudinal disponible; efectos pequeños y solo dos puntos '
                    'temporales.', ESTADO['Parcial'])],
        'Muestra, cambios anuales y efectos (P1315)', _fig_abe22,
        [dict(title='Prevención', pill='E · P1315', body=[
            'Los autores concluyen que la prevención de la manía debe ser un objetivo central del tratamiento.']),
         dict(title='Coherencia', pill='E · P1305', body=[
            'Coincide con la revisión de 2016: los episodios maníacos son el marcador clínico más ligado a la '
            'neuroprogresión.']),
         dict(title='Lectura', pill='I', body=[
            'Los ventrículos en los estudios por estadio, en la p. %d; la demencia en el TB, en la p. %d.'
            % (pg_new('grew23'), pg_new('velo20'))])],
        'abe22')


# ================================================================== Velosa 2020: demencia y litio
def _fig_velo20(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Metaanálisis de demencia (OR, IC 95 %, escala log.) (P1316)')
    g0, g1 = x0 + 230, x1 - 110
    X = _logx(g0, g1, 0.25, 6.0)
    y = t0 + 20
    ytop = y
    rows = [('TB frente a controles', '10 estudios · 6.859 TB y 487.966 controles', 2.96, 2.09, 4.18, RED),
            ('Litio frente a no litio (TB)', '5 estudios · 6.483 y 43.496 pacientes', 0.51, 0.36, 0.72, TEAL)]
    for lab, note, m, lo, hi, col in rows:
        y += 36
        _rtext(it, g0 - 12, y - 2, lab, 'Roboto-Bold', 8.4, INK)
        _rtext(it, g0 - 12, y + 10, note, 'Roboto-Regular', 7.2, GRAY)
        _whisk(it, X, y, lo, hi, col, lw=1.8)
        dot(it, X(m), y, 6.0, col)
        it.append(text(X(hi) + 8, y + 3, '%s (%s–%s)' % (_f(m, 2), _f(lo, 2), _f(hi, 2)), 'Roboto-Bold', 8.2, col))
    y += 24
    it.append(line_top(X(1.0), ytop + 12, X(1.0), y, stroke=GRAY, lw=0.9))
    for v in (0.25, 0.5, 1.0, 2.0, 4.0):
        ctext(it, X(v), y + 12, _f(v, 2) if v < 0.5 else (_f(v, 1) if v < 1 else str(int(v))), 'Roboto-Regular', 7.4,
              GRAY)
    y += 40
    _sub(it, x0, y, 'Hallazgos secundarios de la revisión y del registro danés')
    y += 8
    items = [('Mayor que en la depresión', 'El riesgo de progresar a demencia es mayor en el TB que en la depresión '
                                           'mayor (P1316).', PURPLE),
             ('Número de episodios', 'El número de episodios afectivos predijo la demencia en el TB (P1316).', OCHRE),
             ('Intervalo corto', 'En Dinamarca, un intervalo corto entre los primeros ingresos predijo demencia '
                                 '(P1308).', NAVY)]
    for a, b, col in items:
        it.append(rect_top(x0, y + 2, x0 + 6, y + 30, 2, fill=col, stroke=col, lw=0.5))
        it.append(text(x0 + 14, y + 13, a, 'Roboto-Bold', 8.0, col))
        it.append(text(x0 + 14, y + 26, b, 'Roboto-Regular', 7.6, INK))
        y += 38
    return y + 2


def velo20(n, part):
    _sync()
    return _lamf(
        n, part, 'Demencia en el TB: casi el triple de riesgo, y la mitad con litio (2020)', TAGL,
        _rel('E2 · P1316 (revisión sistemática con dos metaanálisis de estudios observacionales) | E4 · P1308 '
             '(registro danés, 1998)', 'abe22', 'herr24i'),
        'El TB casi triplica el riesgo de demencia y el número de episodios lo predice; el litio se asocia a la mitad '
        'de riesgo, con datos solo observacionales.',
        'Demencia, episodios y litio (P1316)',
        [('Diseño', 'Revisión sistemática con dos metaanálisis: TB frente a controles (10 estudios) y litio frente a '
                    'no litio dentro del TB (5 estudios).'),
         ('Riesgo', 'El TB casi triplica la probabilidad de demencia (OR 2,96; IC 2,09–4,18), por encima de la '
                    'depresión mayor.'),
         ('Episodios', 'El número de episodios predijo la demencia; en Dinamarca, también un intervalo corto entre los '
                       'primeros ingresos (P1308).'),
         ('Litio', 'Los tratados con litio tuvieron la mitad de probabilidad de demencia (OR 0,51; IC 0,36–0,72), en '
                   'estudios observacionales.'),
         ('Estado', 'Apoyada (E2) la asociación con demencia; el efecto del litio, observacional, no prueba '
                    'neuroprotección.', ESTADO['Apoyada'])],
        'Bosque de OR y hallazgos secundarios (P1316, P1308)', _fig_velo20,
        [dict(title='Asociación', pill='I', body=[
            'Un riesgo mayor de demencia no distingue entre daño acumulado por los episodios, comorbilidad vascular '
            'o menor reserva previa.']),
         dict(title='Litio', pill='E · P1316', body=[
            'Es el desenlace más citado a favor de una prevención de la neuroprogresión; falta un ensayo que lo '
            'confirme.']),
         dict(title='Lectura', pill='I', body=[
            'La cognición según el estadio, en la p. %d; la hipótesis de las vías, en la p. %d.'
            % (pg_new('card15'), pg_new('woll21'))])],
        'velo20')


for _fn in (woll21, grew23, huan23f, pass16, mart16, card15, szmu20, abe22, velo20):
    _fn.nofix = True   # remisiones ya en la paginación final

PLACE = [('10', 'herr24i', woll21), ('10', 'woll21', grew23), ('10', 'grew23', huan23f), ('10', 'huan23f', pass16),
         ('10', 'pass16', mart16), ('10', 'mart16', card15), ('10', 'card15', szmu20), ('10', 'szmu20', abe22),
         ('10', 'abe22', velo20)]
