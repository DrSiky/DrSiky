"""Atlas v5.18 · historia de la melancolía, la manía y la locura maníaco-depresiva (P1401–P1413).

Cuatro láminas:

1. melan1780 (cap. 1, tras parkmel17): de la melancolía como delirio parcial al trastorno del ánimo. Línea de tiempo de doce
   autores en tres fases (P1401) y, debajo, la doctrina de las dos depresiones de 1886 a 1996 (P1404).
2. depman17 (cap. 1, tras melan1780): síntomas de la depresión en los manuales de 1880–1900 y 1900–1960 (P1405, P1406).
3. maniman18 (cap. 1, tras maniastages): lo mismo para la manía (P1405, P1407).
4. kraepeds (cap. 2, tras kraepcrit): las categorías de Kraepelin edición a edición (P138, P1409–P1411).
"""
from pages48 import ESTADO, pg_new  # noqa: F401
import pages48 as _P48
from pages33 import dot, ctext, arrow
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE
from build_v3 import wrap
import pages153 as _P153
from pages177 import _mix

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _para(it, x, y, s, width, font='Roboto-Regular', size=7.8, col=GRAY, lead=None):
    lead = lead or size + 2.6
    for ln in wrap(s, font, size, width):
        it.append(text(x, y, ln, font, size, col))
        y += lead
    return y


# ================================================================== la melancolía, 1780–1883
AUT = [  # (año, autor, fase, altura de la etiqueta en su banda)
    (1780, 'Cullen', 0, 0, 's'), (1801, 'Pinel', 0, 0, 'e'), (1804, 'Rowley', 0, 1, 's'), (1817, 'Roubaud-Luce', 0, 0, 's'),
    (1838, 'Esquirol', 0, 0, 's'),
    (1852, 'Guislain', 1, 0, 'e'), (1858, 'Bucknill y Tuke', 1, 0, 's'),
    (1861, 'Griesinger', 2, 0, 'e'), (1866, '', 2, 1, 'e'), (1867, 'Sankey, 1866; Maudsley', 2, 1, 'e'),
    (1874, 'Krafft-Ebing', 2, 0, 'm'),
    (1883, 'Kraepelin', 2, 1, 'e+'),
]
FASE = [('1780–1838', 'trastorno del juicio', '«locura parcial», con o sin tristeza', RED),
        ('1852–1858', 'melancolía sin delirio', 'el ánimo puede enfermar solo', OCHRE),
        ('1861–1883', 'trastorno del ánimo', 'el delirio se entiende desde la tristeza', TEAL)]
DOS = [  # (año, etiqueta, segunda línea, 'dos' | 'una', ancla)
    (1886, 'Lange', 'depresión sin psicosis', 'dos', 's'), (1938, 'Lewis', 'un continuo', 'una', 'm'),
    (1957, 'Leonhard', 'melancolía o depresión puras', 'una', 'm'), (1959, 'Roth', 'endógena o neurótica', 'dos', 'e'),
    (1963, 'Kiloh y Garside', 'imipramina', 'dos', 's'), (1980, 'DSM-III', 'depresión mayor', 'una', 'm'),
    (1996, 'Parker', 'melancólica o no', 'dos', 'e'),
]


def _fig_melan(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Doce autores en tres fases (P1401)')
    a0, a1 = x0 + 172, x1 - 8

    def X(yr):
        return a0 + (yr - 1778) / 108.0 * (a1 - a0)
    top, h = t0 + 12, 50.0
    for yr in range(1780, 1881, 20):
        it.append(line_top(X(yr), top, X(yr), top + 3 * h, stroke=LINE, lw=0.5))
        ctext(it, X(yr), top + 3 * h + 11, str(yr), 'Roboto-Regular', 8.0, GRAY)
    for k, (per, nom, sub, c) in enumerate(FASE):
        yy = top + k * h
        it.append(rect_top(x0, yy + 2, x1, yy + h - 2, 4, fill=_mix(c, 0.08), stroke=None, lw=0))
        yy += 2.5
        it.append(text(x0 + 6, yy + 14, per, 'Roboto-Bold', 8.6, c))
        it.append(text(x0 + 6, yy + 25.5, nom, 'Roboto-Medium', 8.8, INK))
        it.append(text(x0 + 6, yy + 36.5, sub, 'Roboto-Regular', 7.6, GRAY))
    for yr, a, f, up, an in AUT:
        yy = top + f * h + h / 2 + 1
        c = FASE[f][3]
        dot(it, X(yr), yy, 4.0, c)
        if not a:
            continue
        lb = '%s, %d' % (a, yr)
        w = sw(lb, 'Roboto-Regular', 7.8)
        ty = yy - 8 if up == 0 else yy + 13.5
        tx = {'s': X(yr) - 4, 'e': X(yr) + 5 - w, 'm': X(yr) - w / 2, 'e+': min(X(yr) + 12, x1 - 3) - w}[an]
        it.append(text(tx, ty, lb, 'Roboto-Regular', 7.8, INK))
    # inversión causal
    y = top + 3 * h + 28
    _head(it, x0, y, 'Se invierte el orden causal')
    y += 8
    bw, gap = 118.0, 40.0
    for k, (per, a, b, c) in enumerate((('Hasta 1838', 'Juicio alterado', 'Tristeza', RED), ('Desde 1861', 'Tristeza', 'Delirio', TEAL))):
        bx = x0 + k * ((x1 - x0) / 2 + 8)
        it.append(text(bx, y + 14, per, 'Roboto-Medium', 8.0, c))
        cx = bx + 50
        w = 88.0
        _box(it, cx, y, cx + w, y + 22, [a], _mix(c, 0.10), c, 8.6)
        arrow(it, cx + w + 4, y + 11, cx + w + gap - 4, y + 11, color=c, lw=1.4, head=6.0)
        _box(it, cx + w + gap, y, cx + 2 * w + gap, y + 22, [b], WHITE, c, 8.6)
    # dos depresiones
    y += 44
    _head(it, x0, y, '¿Una depresión o dos? (P1404)')
    b0, b1 = x0 + 74, x1 - 8

    def Y(yr):
        return b0 + (yr - 1882) / 118.0 * (b1 - b0)
    r1, r2 = y + 30, y + 78
    for ry, nom, c in ((r1, ('Dos',), PURPLE), (r2, ('Una, u otra', 'partición'), BLUE)):
        for j, s in enumerate(nom):
            it.append(text(x0, ry + 3 + (j - (len(nom) - 1) / 2) * 11, s, 'Roboto-Bold', 8.8, c))
        it.append(line_top(b0, ry, b1, ry, stroke=_mix(c, 0.45), lw=2.0))
    for yr, a, s, q, an in DOS:
        ry, c = (r1, PURPLE) if q == 'dos' else (r2, BLUE)
        dot(it, Y(yr), ry, 4.4, c)
        l1 = '%s, %d' % (a, yr)
        w1, w2 = sw(l1, 'Roboto-Medium', 7.8), sw(s, 'Roboto-Regular', 7.4)
        for ln, w, fn, sz, ty in ((l1, w1, 'Roboto-Medium', 7.8, ry - 8), (s, w2, 'Roboto-Regular', 7.4, ry + 14)):
            tx = {'s': Y(yr) - 3, 'm': Y(yr) - w / 2, 'e': Y(yr) + 3 - w}[an]
            it.append(text(min(tx, x1 - w), ty, ln, fn, sz, INK))
    it.append(line_top(Y(1980), r1 + 3, Y(1980), r2 - 18, stroke=BLUE, lw=1.0, dash=[2, 2]))
    return r2 + 18


def melan1780(n, part):
    _sync()
    return _lamf(
        n, part, 'De la melancolía como delirio parcial al trastorno del ánimo (1780–1883)',
        'HISTORIA · MELANCOLÍA',
        'E · P1401 (revisión de textos, 2020), P1402 (2024), P1403 (2011), P1413 (2020) | H · P1404 (ensayo histórico, 2007; E6) | '
        'relación con pp. %d y %d' % (pg_new('melanch'), pg_new('kraepcrit')),
        'Durante medio siglo la melancolía fue una locura parcial del juicio; entre 1852 y 1883 pasó a entenderse como un '
        'trastorno primario del ánimo.',
        'Tres fases y una pregunta pendiente',
        [('El juicio', 'Cullen (1780), Pinel (1801) y Esquirol (1838) definen un delirio limitado a un tema, acompañado o no de '
                       'tristeza. Pinel y Roubaud-Luce admiten incluso la alegría (P1401).'),
         ('Sin delirio', 'Guislain (1852) describe un estado de tristeza y abatimiento «sin aberración notable de la imaginación, '
                         'el juicio o la inteligencia»; Bucknill y Tuke lo siguen en 1858 (P1401, P1402).'),
         ('El ánimo', 'De Griesinger (1861) a Kraepelin (1883), el ánimo enfermo es lo primario y el delirio nace de él de forma '
                      'comprensible. De esa idea derivan los síntomas psicóticos congruentes con el ánimo (P1401).'),
         ('El método', 'Los nosólogos no solo agruparon síntomas: partían de la psicología de las facultades y usaban la '
                       'comprensibilidad para decidir qué era causa y qué era consecuencia (P1401).'),
         ('La manía', 'Sigue un camino paralelo en 28 textos: trastorno del juicio hasta 1820, ánimo elevado después y, desde '
                      '1860, también aceleración mental (P1413).'),
         ('Cautela', 'La melancolía biomédica del siglo XIX, con su reflejo mental y su irritación cerebral, no equivale a la '
                     'depresión actual (P1403, 2011).', ESTADO['Marco'])],
        'Línea de tiempo: del juicio al ánimo, y de dos depresiones a una', _fig_melan,
        [dict(title='Guislain, 1852', pill='E · P1402', body=[
            'Defendía ya en 1835 la melancolía sin delirio. En 1852 la explica como un dolor moral, la frenalgia, con formas simple, '
            'hipocondríaca, nostálgica, amorosa, misantrópica, ansiosa, religiosa y delirante. La simple cumple los nueve criterios '
            'del DSM-5, empeora por la mañana y suele curar en 3–9 meses, con un 70 % de recuperación completa. Griesinger lo cita '
            '39 veces en 1861.']),
         dict(title='Las dos depresiones', pill='H · E6 · P1404', body=[
            'Kraepelin mantuvo aparte la depresión psicógena. Con imipramina mejoraron 14 de 15 endógenas y 16 de 32 neuróticas '
            '(1963). La no supresión con dexametasona tuvo una especificidad del 73 % con la melancolía del DSM-III y del 96 % con la '
            'CIE-9 (1990). Para Shorter, la depresión mayor de 1980 las funde y es una anomalía histórica.']),
         dict(title='Lectura', pill='I', body=[
            'La melancolía como trastorno propio (p. %d) recupera una distinción anterior al DSM. La historia no la valida: muestra '
            'que el lugar del delirio y el número de depresiones se decidieron con teorías de la mente, además de con pacientes. Los '
            'síntomas en los manuales, p. %d; los límites de Kraepelin, p. %d.' % (pg_new('melanch'), pg_new('depman17'), pg_new('kraepcrit'))])],
        'melan1780', fs=10.4)


# ================================================================== síntomas en los manuales
# (síntoma, n en 1880–1900, n en 1900–1960, cobertura en el DSM: 2 criterio, 1 parcial o especificador, 0 ausente, marca)
DEP = [
    ('Ánimo deprimido', 28, 19, 1, ''), ('Contenido cognitivo', 25, 19, 1, ''), ('Función cognitiva', 17, 18, 2, '0,01'),
    ('Cambio psicomotor', 28, 18, 2, ''), ('Otros síntomas físicos', 26, 17, 0, ''), ('Cambio en el habla', 10, 17, 0, '0,0001 *'),
    ('Volición', 12, 15, 0, '0,02'), ('Sueño', 24, 15, 2, ''), ('Ansiedad', 20, 15, 0, ''), ('Suicidio', 27, 14, 2, ''),
    ('Pérdida de interés', 21, 13, 2, ''), ('Despersonalización', 13, 13, 0, ''), ('Apetito', 26, 10, 2, '0,003 *'),
    ('Peso', 15, 9, 2, ''), ('Energía', 18, 8, 2, ''), ('Anhedonia', 15, 7, 2, ''), ('Variación diurna', 8, 7, 1, ''),
    ('Indecisión', 3, 7, 2, '0,07'),
]
MAN = [
    ('Ánimo elevado', 25, 18, 2, ''), ('Hiperactividad', 24, 18, 2, ''), ('Habla aumentada', 23, 18, 2, ''),
    ('Grandiosidad', 22, 18, 2, ''), ('Mal juicio', 17, 18, 1, '0,01'), ('Irritabilidad', 16, 18, 2, '0,006'),
    ('Delirios', 23, 17, 1, ''), ('Distraibilidad', 13, 17, 2, '0,003'), ('Habla desorganizada', 24, 16, 1, ''),
    ('Alucinaciones', 23, 15, 1, ''), ('Menos sueño', 22, 15, 2, ''), ('Bienestar', 20, 14, 1, ''),
    ('Normas morales', 19, 14, 0, ''), ('Deseo sexual', 22, 12, 0, ''), ('Apetito', 20, 12, 0, ''), ('Humor', 11, 12, 0, ''),
    ('Escritura excesiva', 7, 12, 0, '0,02'), ('Peso', 12, 10, 0, ''), ('Impulsividad', 14, 9, 1, ''),
    ('Aspecto físico', 16, 9, 0, ''),
]


def _dumb(it, x0, t0, x1, rows, na, nb, step, note):
    a0, a1 = x0 + 112, x1 - 128

    def X(p):
        return a0 + p * (a1 - a0)
    y0 = t0 + 30
    ybot = y0 + step * (len(rows) - 1) + 9
    # leyenda
    dot(it, a0 + 4, t0 + 1, 4.0, OCHRE)
    s1 = '1880–1900 (%d textos)' % na
    it.append(text(a0 + 12, t0 + 4, s1, 'Roboto-Regular', 8.2, INK))
    dot(it, a0 + 136, t0 + 1, 4.0, NAVY)
    it.append(text(a0 + 144, t0 + 4, '1900–1960 (%d textos)' % nb, 'Roboto-Regular', 8.2, INK))
    ctext(it, x1 - 92, t0 + 4, 'p', 'Roboto-Bold', 8.2, GRAY)
    ctext(it, x1 - 32, t0 + 4, 'en el DSM', 'Roboto-Bold', 8.2, GRAY)
    for v in (0, 25, 50, 75, 100):
        it.append(line_top(X(v / 100.0), y0 - 9, X(v / 100.0), ybot, stroke=LINE, lw=0.5))
        ctext(it, X(v / 100.0), ybot + 10, '%d %%' % v, 'Roboto-Regular', 7.8, GRAY)
    for k, (lab, a, b, cov, p) in enumerate(rows):
        yy = y0 + k * step
        if k % 2:
            it.append(rect_top(x0, yy - step / 2, x1, yy + step / 2, 0, fill=_mix(LINE, 0.28), stroke=None, lw=0))
            for v in (0, 25, 50, 75, 100):
                it.append(line_top(X(v / 100.0), yy - step / 2, X(v / 100.0), yy + step / 2, stroke=LINE, lw=0.5))
        it.append(text(x0 + 3, yy + 3, lab, 'Roboto-Medium' if p else 'Roboto-Regular', 8.6, INK))
        pa, pb = a / float(na), b / float(nb)
        it.append(line_top(X(pa), yy, X(pb), yy, stroke=RED if p else _mix(GRAY, 0.5), lw=2.0 if p else 1.4))
        dot(it, X(pa), yy, 3.9, OCHRE)
        dot(it, X(pb), yy, 3.9 if abs(pa - pb) > 0.012 else 2.2, NAVY)
        if p:
            ctext(it, x1 - 92, yy + 3, p, 'Roboto-Medium', 7.8, RED)
        cx = x1 - 32
        if cov == 2:
            dot(it, cx, yy, 3.6, TEAL)
        elif cov == 1:
            dot(it, cx, yy, 3.2, WHITE, stroke=TEAL, lw=1.4)
        else:
            it.append(line_top(cx - 4, yy, cx + 4, yy, stroke=GRAY, lw=1.2))
    y = ybot + 24
    x = x0 + 3
    dot(it, x + 3, y - 3, 3.6, TEAL)
    it.append(text(x + 11, y, 'criterio', 'Roboto-Regular', 7.8, INK))
    dot(it, x + 58, y - 3, 3.2, WHITE, stroke=TEAL, lw=1.4)
    it.append(text(x + 66, y, 'parcial o especificador', 'Roboto-Regular', 7.8, INK))
    it.append(line_top(x + 158, y - 3, x + 166, y - 3, stroke=GRAY, lw=1.2))
    it.append(text(x + 171, y, 'ausente', 'Roboto-Regular', 7.8, INK))
    return _para(it, x0 + 214, y, note, x1 - x0 - 214, size=7.6, lead=10.0) - 6


def _fig_dep(it, x0, t0, x1, t1):
    return _dumb(it, x0, t0, x1, DEP, 28, 19, 16.2,
                 'Se muestra p si es menor de 0,1; el asterisco indica que resiste la corrección múltiple (P1406). Columna DSM: '
                 'P1405.')


def depman17(n, part):
    _sync()
    return _lamf(
        n, part, 'Los síntomas de la depresión en los manuales de 1880 a 1960 frente al DSM',
        'HISTORIA · CRITERIOS',
        'E · P1406 (28 textos, 1880–1900; 2017), P1405 (19 textos, 1900–1960; 2016), P1408 (Kraepelin h. 1905; 2021) | I · '
        'lectura del atlas | relación con pp. %d y %d' % (pg_new('melan1780'), pg_new('dsmhist')),
        'El cuadro clínico de la melancolía apenas cambió en ochenta años, y es más amplio que los nueve criterios actuales.',
        'Un síndrome estable, unos criterios parciales',
        [('Estabilidad', 'Los autores citan una media de 12,4 síntomas en las dos épocas y las frecuencias se correlacionan '
                         '(ρ 0,55). Solo cambian con seguridad el apetito, que baja, y el habla, que sube (P1406).'),
         ('Cubiertos', 'El DSM recoge interés, anhedonia, función cognitiva, decisión, energía, sueño, apetito, peso, '
                       'psicomotricidad y suicidio (P1405).'),
         ('A medias', 'Del ánimo y del contenido del pensamiento, los criterios toman solo una parte de lo que describían los '
                      'manuales; la variación diurna queda en el especificador melancólico (P1405).'),
         ('Ausentes', 'Volición, habla, ansiedad, otros síntomas físicos y despersonalización no figuran entre los '
                      'criterios (P1405).'),
         ('Lo que no aparece', 'Ningún autor de 1900–1960 describe hipersomnia ni aumento del apetito o del peso (P1405).'),
         ('Uso', 'Los criterios sirven como índice para reconocer la depresión; no la constituyen ni agotan su '
                 'fenomenología (P1405, 2016).', ESTADO['Marco'])],
        'Porcentaje de textos que describen cada síntoma', _fig_dep,
        [dict(title='Kraepelin hacia 1905', pill='E · P1408', body=[
            'Sus signos característicos de la depresión cubren seis de los nueve criterios del DSM-III: faltan el suicidio, el '
            'apetito o el peso y el sueño, que conocía, pero que no tuvo por característicos. Añade las obsesiones, la menor '
            'expresividad y la menor reactividad del ánimo. El DSM-III no partió de él, sino de los RDC (1975) y de los criterios '
            'de Feighner (1972).']),
         dict(title='Curso descrito', pill='E · P1406', body=[
            'Los textos de 1880–1900 que estiman la duración dan medias de 3,6 a 6,9 meses. Las monografías recogen 16,6 síntomas de '
            'media, más que los manuales, por lo que la ausencia de un síntoma en un manual puede deberse a la brevedad del capítulo '
            'y no a que el autor no lo conociera (I).']),
         dict(title='Lectura', pill='I', body=[
            'Explorar solo los criterios deja fuera la ansiedad, la inhibición de la voluntad, el habla y la despersonalización, que '
            'los clínicos describieron durante ochenta años. Son datos de manuales, no de pacientes: miden lo que los autores creían '
            'digno de mención. La melancolía como trastorno, p. %d; la manía, p. %d.' % (pg_new('melanch'), pg_new('maniman18'))])],
        'depman17', fs=10.4)


def _fig_man(it, x0, t0, x1, t1):
    return _dumb(it, x0, t0, x1, MAN, 25, 18, 14.6,
                 'Se muestra p si es menor de 0,1; ninguna resiste la corrección múltiple (P1407). La columna DSM es lectura '
                 'del atlas a partir del DSM-5 (I).')


def maniman18(n, part):
    _sync()
    return _lamf(
        n, part, 'Los síntomas de la manía en los manuales de 1880 a 1960 frente al DSM',
        'HISTORIA · CRITERIOS',
        'E · P1407 (25 textos de 1880–1900 y 18 de 1900–1960; 2018), P1408 (Kraepelin h. 1905; 2021), P1413 (2020) | I · columna '
        'DSM y lectura del atlas | relación con pp. %d y %d' % (pg_new('maniastages'), pg_new('martino20')),
        'La manía de los manuales de 1880 a 1900 ya es la actual: ánimo elevado, hiperactividad y aceleración del '
        'pensamiento.',
        'Un síndrome formado antes de 1900',
        [('Estabilidad', 'Media de 15,9 síntomas en 1880–1900 y de 17,0 en 1900–1960 (p 0,12), con frecuencias muy '
                         'correlacionadas (r 0,64) (P1407).'),
         ('Tres pilares', 'En 15 definiciones de la manía dominan el ánimo elevado, la hiperactividad y los procesos mentales '
                          'acelerados, lo que apoya el criterio A del DSM-5 (P1407).'),
         ('Kraepelin', 'En 1883 ya recoge 21 de los 22 síntomas, y los 22 en la sexta edición; Mendel (1881) y Tuke (1892), 18 '
                       'cada uno (P1407).'),
         ('Fuera del DSM', 'El cambio de las normas morales, el aspecto físico, el humor y el deseo sexual no son criterios '
                           '(P1407). La hiperestesia sensorial aparece en diez autores del siglo XIX.'),
         ('Psicosis', 'Delirios y alucinaciones figuran, cada uno, en 23 de los 25 textos (P1407): la psicosis se describía como parte '
                      'del cuadro común, no como una variante.'),
         ('Curso', 'Duración media de 4,3 meses (DE 1,5) y recuperación del 70–80 %, según los textos de 1880–1900 que la '
                   'estiman (P1407).', ESTADO['Marco'])],
        'Porcentaje de textos que describen cada síntoma', _fig_man,
        [dict(title='Kraepelin hacia 1905', pill='E · P1408', body=[
            'Sus signos característicos de la manía cubren siete de los ocho criterios del DSM-III; falta la menor necesidad de sueño. '
            'Añade la mayor actividad mental y los accesos breves de tristeza, que hoy se leerían como un rasgo mixto (I).']),
         dict(title='De dónde salen los criterios', pill='E · P1408', body=[
            'Una transmisión directa desde Kraepelin es improbable: los del DSM-III derivan de los RDC (1975) y estos, de los criterios de '
            'Feighner (1972), cuyo único precursor conocido para la manía es un trabajo de Hudgens (1967). La coincidencia '
            'sugiere que ambas tradiciones describían el mismo cuadro (I).']),
         dict(title='Lectura', pill='I', body=[
            'La irritabilidad, la distraibilidad y el mal juicio se citan más en el siglo XX, pero la diferencia no resiste la '
            'corrección. El deseo sexual y la conducta contraria a las normas propias, frecuentes en los textos, merecen '
            'preguntarse aunque no puntúen. Fases de la manía, p. %d; la depresión, p. %d.' % (pg_new('maniastages'), pg_new('depman17'))])],
        'maniman18', fs=10.4)


# ================================================================== Kraepelin, edición a edición
EDS = [('I', '1883', 384, '384'), ('II', '1887', 540, '540'), ('III', '1889', 584, '584'), ('IV', '1893', 702, '702'),
       ('V', '1896', 825, '825'), ('VI', '1899', 947, '947'), ('VII', '1904', 1523, '1.523'), ('VIII', '1913', 3000, '>3.000')]


def _fig_ked(it, x0, t0, x1, t1):
    a0 = x0 + 92
    cw = (x1 - a0) / 8.0

    def L(k):
        return a0 + k * cw + 3

    def R(k):
        return a0 + (k + 1) * cw - 3

    def C(k):
        return a0 + (k + 0.5) * cw
    for k, (r, yr, p, ps) in enumerate(EDS):
        if k % 2 == 0:
            it.append(rect_top(a0 + k * cw, t0 - 6, a0 + (k + 1) * cw, t0 + 320, 0, fill=_mix(LINE, 0.28), stroke=None, lw=0))
        ctext(it, C(k), t0 + 5, r, 'Roboto-Bold', 9.6, NAVY)
        ctext(it, C(k), t0 + 16, yr, 'Roboto-Regular', 8.0, GRAY)
    it.append(text(x0, t0 + 5, 'Edición', 'Roboto-Bold', 8.8, NAVY))
    y0, h = t0 + 26, 27.0
    lanes = ['Modelo de Kirn', 'Manía', 'Melancolía', 'Formas periódicas', 'Wahnsinn', 'Demencia precoz', 'Estados mixtos', 'Temperamentos']
    ys = {}
    step = 36.5
    for i, s in enumerate(lanes):
        ys[s] = y0 + i * step
        it.append(text(x0, ys[s] + h / 2 + 3, s, 'Roboto-Medium', 8.6, INK))

    def bar(lane, a, b, lines, c, solid=False, size=7.9):
        yy = ys[lane]
        it.append(rect_top(L(a), yy, R(b), yy + h, 5, fill=c if solid else _mix(c, 0.12), stroke=c, lw=1.0))
        base = yy + h / 2 - (len(lines) - 1) * 4.8 + 2.9
        for j, s in enumerate(lines):
            ctext(it, (L(a) + R(b)) / 2, base + j * 9.6, s, 'Roboto-Medium' if j == 0 else 'Roboto-Regular', size,
                  WHITE if solid else INK)
    bar('Modelo de Kirn', 0, 0, ['lo sigue'], NAVY, size=8.6)
    bar('Modelo de Kirn', 1, 3, ['lo cuestiona cada vez más'], NAVY, size=8.6)
    bar('Modelo de Kirn', 4, 4, ['lo critica'], NAVY, size=8.6)
    bar('Modelo de Kirn', 5, 5, ['rechaza sus', 'premisas'], NAVY, solid=True)
    it.append(text(R(5) + 10, ys['Modelo de Kirn'] + h / 2 + 3, 'Kendler, 2027 (P1441)', 'Roboto-Regular', 8.2, GRAY))
    bar('Manía', 0, 3, ['categoría propia'], RED)
    bar('Melancolía', 0, 3, ['categoría propia'], BLUE)
    bar('Melancolía', 4, 6, ['involutiva, aparte', '(psicosis de la involución)'], BLUE)
    bar('Formas periódicas', 0, 0, ['psicosis', 'periódicas'], PURPLE)
    bar('Formas periódicas', 1, 3, ['locura periódica y circular'], PURPLE)
    bar('Formas periódicas', 4, 4, ['trastornos', 'periódicos'], PURPLE)
    bar('Formas periódicas', 5, 7, ['LOCURA MANÍACO-DEPRESIVA'], PURPLE, solid=True, size=8.8)
    bar('Wahnsinn', 1, 3, ['depresivo, expansivo y alucinatorio'], OCHRE)
    bar('Demencia precoz', 3, 3, ['procesos', 'degenerativos'], GRAY, size=7.4)
    bar('Demencia precoz', 4, 4, ['trastornos', 'metabólicos'], GRAY, size=7.4)
    bar('Demencia precoz', 5, 7, ['categoría propia; en 1913, psicosis endógena'], GRAY)
    bar('Estados mixtos', 3, 3, ['estupor', 'maníaco'], TEAL)
    bar('Estados mixtos', 4, 5, ['primera descripción', 'sistemática'], TEAL)
    bar('Estados mixtos', 6, 6, ['capítulo:', 'seis formas'], TEAL)
    bar('Estados mixtos', 7, 7, ['manía depr.', 'o ansiosa'], TEAL)
    bar('Temperamentos', 7, 7, ['estados', 'fundament.'], TEAL)
    # flujos
    yp = ys['Formas periódicas']
    # manía a formas periódicas (V)
    it.append(line_top(R(3) + 1, ys['Manía'] + h / 2, R(3) + 3 + cw * 0.28, ys['Manía'] + h / 2, stroke=RED, lw=1.3))
    xm = R(3) + 3 + cw * 0.28
    it.append(line_top(xm, ys['Manía'] + h / 2, xm, ys['Melancolía'] - 3, stroke=RED, lw=1.3, dash=[3, 2]))
    it.append(text(xm + 6, ys['Manía'] + h / 2 + 3, 'desde la V, solo dentro de las formas periódicas', 'Roboto-Regular', 7.6, RED))
    # melancolía involutiva a LMD (VIII)
    ym = ys['Melancolía'] + h / 2
    it.append(line_top(R(6) + 1, ym, C(7), ym, stroke=BLUE, lw=1.4))
    arrow(it, C(7), ym, C(7), yp - 2, color=BLUE, lw=1.4, head=6.0)
    ctext(it, C(7), ym - 5, 'Dreyfus, 1907', 'Roboto-Medium', 7.4, BLUE)
    # Wahnsinn a formas periódicas y a demencia precoz
    yw = ys['Wahnsinn'] + h / 2
    it.append(line_top(R(3) + 1, yw, C(4), yw, stroke=OCHRE, lw=1.4))
    arrow(it, C(4), yw, C(4), yp + h + 2, color=OCHRE, lw=1.4, head=6.0)
    arrow(it, C(4), yw, C(4), ys['Demencia precoz'] - 2, color=OCHRE, lw=1.0, head=5.0)
    it.append(text(C(4) + 8, yw - 3, 'la mayor parte, a las formas periódicas;', 'Roboto-Regular', 7.6, OCHRE))
    it.append(text(C(4) + 8, yw + 7, 'la crónica alucinatoria, a la demencia precoz', 'Roboto-Regular', 7.6, OCHRE))
    # páginas
    yb = y0 + 8 * step + 30
    it.append(text(x0, yb - 4, 'Páginas', 'Roboto-Medium', 8.6, INK))
    for k, (r, yr, p, ps) in enumerate(EDS):
        hh = 26.0 * p / 3000.0
        it.append(rect_top(C(k) - 13, yb - hh, C(k) + 13, yb, 0, fill=_mix(NAVY, 0.45), stroke=None, lw=0))
        ctext(it, C(k), yb + 10, ps, 'Roboto-Regular', 7.8, GRAY)
    return yb + 12


def kraepeds(n, part):
    _sync()
    return _lamf(
        n, part, 'La locura maníaco-depresiva, edición a edición (1883–1927)',
        'HISTORIA · NOSOLOGÍA',
        'E · P138 (nueve ediciones del tratado; 2005), P1409 (Dreyfus; 2020), P1410 y P1411 (lecciones de 1921; 2021), P1412 '
        '(LeGrand du Saulle; 2024) | relación con pp. %d y %d' % (pg_new('kraepcrit'), pg_new('hist2')),
        'La categoría de 1899 no nació de una vez: absorbió durante treinta años formas que las primeras ediciones '
        'separaban.',
        'Cómo creció la categoría',
        [('Hasta 1893', 'Manía, melancolía, formas periódicas y Wahnsinn son categorías distintas; entre la primera y la segunda '
                        'edición pasan de siete a doce (P138).'),
         ('1896', 'De 1.011 diagnósticos en Heidelberg, 17,3 % son locura periódica, 21,3 % parálisis general, 16,2 % '
                  'demencias y 10,8 % psicosis involutivas; 15,5 % quedan sin diagnosticar (P138).'),
         ('1899', 'La sexta edición da nombre a la locura maníaco-depresiva; la melancolía de la involución sigue aparte (P138).'),
         ('Dreyfus, 1907', 'Revisa 81 casos y sigue ocho años de media: 64 % duraron menos de tres años y solo 6 de 79 '
                           'acabaron en debilidad mental. Kraepelin la incluye en la octava edición (P1409).'),
         ('1913', 'Añade los estados fundamentales, el temperamento entre episodios, y reconoce que las formas mixtas y '
                  'transicionales impiden trazar límites netos (P138).'),
         ('1921', 'En sus últimas lecciones admite síntomas de primer rango y un síndrome catatónico completo dentro de la '
                  'maníaco-depresiva, con herencia «muy importante» (P1410).', ESTADO['Marco'])],
        'Las categorías en las ocho primeras ediciones del tratado', _fig_ked,
        [dict(title='Las fichas, releídas', pill='E · P138', body=[
            'Las fichas clínicas de Kraepelin (Zählkarten) se han vuelto a diagnosticar con CATEGO y CIE-9. El acuerdo fue del 98 % en '
            'la locura maníaco-depresiva; de los casos de demencia precoz, el 69 % sería esquizofrenia y el 31 %, '
            'maníaco-depresivo. La categoría afectiva era homogénea; la que mezclaba cuadros era la demencia precoz (I).']),
         dict(title='El otro lado de la frontera', pill='E · P1411, P1412', body=[
            'En 1921 la demencia precoz tiene seis subtipos; dos llevan clínica afectiva, el depresivo-estuporoso y el '
            'agitado-circular, y Kraepelin admite remisiones e incluso alguna recuperación. El delirio de persecución de LeGrand du '
            'Saulle (1871), descrito como especie independiente, es un antecedente de la forma paranoide.']),
         dict(title='Lectura', pill='I', body=[
            'La unidad kraepeliniana es una hipótesis que su autor revisó en cada edición, no un punto de partida fijo; por eso caben en '
            'ella tanto el espectro amplio como la duda sobre sus límites. La novena edición (1927) es póstuma y parcial. Las '
            'críticas, p. %d; el espectro de Klerman, p. %d.' % (pg_new('kraepcrit'), pg_new('klerman81'))])],
        'kraepeds', fs=10.4)


PLACE = [('1', 'parkmel17', melan1780), ('1', 'melan1780', depman17), ('1', 'maniastages', maniman18),
         ('2', 'kraepcrit', kraepeds)]
for _c, _a, _fn in PLACE:
    _fn.nofix = True
