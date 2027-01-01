"""Atlas v4.0 · lote 6: seis láminas tomadas del libro de Fountoulakis (L14, 2015) para los capítulos 2, 6 y 8.

Fuente única: L14 (K. N. Fountoulakis, Bipolar Disorder: An Evidence-Based Guide to Manic Depression, Springer 2015;
búsqueda bibliográfica cerrada en 2014). Las páginas son las impresas del libro («pág.»). Las tasas «agrupadas» del cap. 10
del libro son medias ponderadas por tamaño muestral que el propio autor declara no equivalentes a un metaanálisis (pág. 226);
las tablas de tamaños del efecto (tabla 4.2) resumen metaanálisis de los que el libro da intervalos, no estimaciones únicas.

  rapidcyc  · cap. 6  · ciclación rápida: prevalencia, curso, sexo y tiroides (§3.3, tabla 3.2)
  cogphase  · cap. 6  · cognición por dominio y fase (tabla 4.2)
  cogmeds   · cap. 6  · cognición, psicosis y tratamiento (§4.9)
  tempclin  · cap. 2  · temperamento y rasgo clínico (tabla 5.3)
  psycom    · cap. 8  · comorbilidad psiquiátrica agrupada (tablas 10.1–10.10)
  medcom    · cap. 8  · comorbilidad médica agrupada (tablas 10.11–10.28)
"""
from pages43 import tag_ok, bars, X3  # noqa: F401
from pages41 import panel, card_row, subtitle, para, chip, GREEN, SOFT, PALE, MANL, DEPL  # noqa: F401
from pages33 import dot
from layout31 import new_page, text, rect_top, line_top, sw, note
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, PURPLE, INFOFILL  # noqa: F401
import layout31 as L

PG = None
POS = {}


def pg_old(p151):
    return PG(p151)


def pg_new(name):
    return POS[name]


def _ctext(it, x, y, s, font='Roboto-Bold', size=10.0, col=INK):
    it.append(text(x - sw(s, font, size) / 2, y, s, font, size, col))


def _ficha(it, x, y, w, rows, t1, where, tsize=10.8, bsize=10.0, lead=13.4, gap=8):
    """Bloques título + párrafo; avisa si sobrepasan t1."""
    for lab, body, col in rows:
        it.append(text(x, y, lab, 'Roboto-Bold', tsize, col))
        y = para(it, x, y + 14, body, w, size=bsize, lead=lead) + gap
    if y > t1 - 4:
        L.WARN.append('%s: ficha hasta %.0f (límite %.0f)' % (where, y, t1))
    return y


# ================================================================== cap. 6 · ciclación rápida
RC_CUR = [('Koukopoulos 1980 · 434', 20.0), ('Nurnberger 1988 · 195', 15.0), ('Coryell 1992 · 919', 5.0),
          ('Schneck 2004 · STEP-BD · 456', 20.0), ('Azorin 2008 · 1.090', 9.0), ('Cruz 2008 · EMBLEM · 3.089', 17.3),
          ('García-Amador 2009 · 305', 18.0), ('Schneck 2008 · STEP-BD · 1.742', 32.0)]
RC_LIFE = [('Coryell 2003 · 345 · 13,7 años', 25.8), ('Dittmann 2002 · 152 · 2,5 años', 27.0),
           ('Hajek 2008 · 240 · atención primaria', 33.3), ('Yildiz y Sachs 2004 · 197 · terciaria', 43.0)]


def rapidcyc(n, part):
    it = new_page('Ciclación rápida: prevalencia, curso, sexo y tiroides', 'PARTE %s  ·  CURSO · CICLACIÓN' % part,
                  tag_ok('E · L14 (2015), §3.3 y tabla 3.2 (págs. 87–94), estudios de 1980 a 2009 | I · media ponderada por tamaño, no metaanálisis | relación con pp. %d y %d'
                         % (pg_new('adcycling'), pg_new('fk_mixed'))), n)
    subtitle(it, 'Alrededor de una de cada cinco personas con TB cicla rápido en el momento del estudio y casi una de cada tres lo ha hecho alguna vez.')
    t0, t1 = 128.0, 676.0
    panel(it, 50, t0, 600, t1, 'Prevalencia de la ciclación rápida (%) (L14, tabla 3.2, pág. 93)', accent=PURPLE)
    it.append(text(68, t0 + 50, 'Actual o anual · estudio, año, N', 'Roboto-Bold', 10.2, NAVY))
    y = bars(it, 68, t0 + 72, [(a, v, PURPLE) for a, v in RC_CUR] + [('Total ponderado · 8.230', 18.1, NAVY, '18,1 %')],
             45, 520, 236, pitch=22, lsize=9.8, h=11)
    it.append(text(68, y + 8, 'De por vida · estudio, N, seguimiento o ámbito', 'Roboto-Bold', 10.2, NAVY))
    y = bars(it, 68, y + 30, [(a, v, OCHRE) for a, v in RC_LIFE] + [('Total ponderado · 934', 31.5, NAVY, '31,5 %')],
             45, 520, 236, pitch=22, lsize=9.8, h=11)
    para(it, 68, y + 6, 'Totales: 1.490 de 8.230 (18,10 %) y 294 de 934 (31,48 %). El estudio de Schneck 2008 figura como prevalencia actual. '
         'En otros trabajos, las cifras van del 4 % (Avasthi 1999) a más del 50 % según el lugar, la muestra y la definición (pág. 89).',
         514, size=9.4, color=GRAY, lead=12.2)
    panel(it, 614, t0, 1141, t1, 'Ficha clínica', accent=BLUE)
    _ficha(it, 632, t0 + 52, 490, [
        ('Definición', 'Al menos cuatro episodios depresivos, maníacos, hipomaníacos o mixtos en 12 meses (Dunner y Fieve, 1974). La ultrarrápida cicla en '
                       'días o semanas, y la ultradiana dentro de las 24 horas. Las dos clasificaciones incluyen la ultrarrápida en el episodio mixto (págs. 87–88).', NAVY),
        ('Curso', 'En una serie, un tercio quedó en remisión completa al menos un año, el 40 % siguió ciclando con episodios graves, el 14 % con episodios '
                  'atenuados, y el 13 % pasó a ciclos largos (Koukopoulos 2003). A menudo es una fase transitoria, no el estadio final (pág. 92).', NAVY),
        ('Sexo', 'Las mujeres son la mayoría: alrededor del 72 % en la estimación más realista (Bauer 1994). El riesgo fue del 29,6 % en mujeres '
                 'y del 16,5 % en varones (Tondo y Baldessarini 1998), lo que confirmó un metaanálisis (Kupka 2003) (pág. 92).', PURPLE),
        ('Tiroides', 'Varios estudios hallan hipotiroidismo en cerca de la mitad de quienes ciclan rápido; muchos otros, y el metaanálisis de Kupka (2003), '
                     'no lo confirman. Por eso no se recomienda potenciar con hormona tiroidea (págs. 93–94).', NAVY),
        ('Historia', 'Bleuler describió en 1911 un ciclo de 50 horas y Kraepelin relacionó en 1921 la longitud del ciclo con la progresión; el concepto '
                     'moderno nace con Dunner y Fieve (1974). Hoy se diagnostica en entre la décima parte y un tercio de los ingresados (págs. 87–88).', NAVY),
        ('Causas médicas descritas', 'Hemorragia subaracnoidea, traumatismo craneal cerrado, lesión del polo temporal y homocistinuria, entre otras, '
                                    'en casos publicados (pág. 93).', NAVY),
    ], t1, 'rapidcyc')
    note(it, 50, 688, 1141, 'Lectura y límites',
         ['La media ponderada mezcla prevalencias actuales y de por vida de ámbitos distintos (atención primaria, terciaria y ensayos), y el libro la presenta '
          'como aproximación. La ciclación rápida puede confundirse con un trastorno de la personalidad porque el intervalo libre casi desaparece (pág. 88).'],
         t1=786, where='rapidcyc')
    return it


# ================================================================== cap. 6 · cognición por dominio y fase (tabla 4.2)
PH = ['Todas las fases', 'Manía aguda', 'Depresión aguda', 'Eutimia', 'Familiares de riesgo']
COG = [
    ('CI premórbido', ['Normal', '', '', '', 'Normal'], False),
    ('CI actual', ['0,36–0,70', '0,28–0,47', '', '0,11–0,50', '0,20'], False),
    ('Velocidad psicomotora y mental', ['0,50–0,55', '', '', '0,52–0,80', '0,17–0,22'], False),
    ('Atención', ['0,64', '0,79–0,90', '0,80', '0,41–0,80', '0,18–0,36'], False),
    ('Memoria de trabajo', ['0,60', '', '', '0,54–1,02', ''], False),
    ('Memoria verbal', None, True),
    ('   inmediata', ['0,43', '', '', '0,73–0,82', '0,33–0,42'], False),
    ('   diferida', ['0,34', '1,05', '1,20', '0,71–0,85', '0,27–0,33'], False),
    ('   aprendizaje verbal', ['0,91', '1,43', '', '0,66–0,90', '0,28'], False),
    ('Memoria no verbal', None, True),
    ('   inmediata', ['0,26', '', '', '0,73', ''], False),
    ('   diferida', ['0,51', '', '', '0,62–0,80', '0,13'], False),
    ('Memoria episódica', ['', '', '', '0,62', ''], False),
    ('Función visoespacial', ['0,65', '', '', '0,22–0,57', ''], False),
    ('Lenguaje y fluidez verbal', ['0,63', '0,51–0,59', '0,93', '0,34–0,90', '0,27'], False),
    ('Función ejecutiva', ['0,34–0,79', '0,64–0,72', '0,54–0,75', '0,52–0,88', '0,24–0,51'], False),
    ('Cognición social', None, True),
    ('   teoría de la mente', ['0,75–0,86', '', '', '', ''], False),
    ('   reconocimiento de emociones', ['0,35', '', '', '', ''], False),
    ('   toma de decisiones emocional', ['Normal', '', '', '', ''], False),
]


def _dcol(s):
    """Color por el punto medio del intervalo de d (umbrales de Cohen: 0,2, 0,5, 0,8)."""
    if s in ('', 'Normal'):
        return None
    v = [float(p.replace(',', '.')) for p in s.split('–')]
    m = sum(v) / len(v)
    if m >= 0.8:
        return (0.62, 0.27, 0.22), WHITE
    if m >= 0.5:
        return (0.86, 0.55, 0.45), WHITE
    if m >= 0.2:
        return (0.96, 0.84, 0.78), INK
    return (0.97, 0.94, 0.90), INK


def cogphase(n, part):
    it = new_page('Cognición por dominio y fase: tamaños del efecto', 'PARTE %s  ·  CURSO · COGNICIÓN' % part,
                  tag_ok('E · L14 (2015), tabla 4.2 (pág. 115), que resume metaanálisis frente a controles | I · color por el punto medio del intervalo | relación con pp. %d y %d'
                         % (pg_new('functional'), pg_old(77))), n)
    subtitle(it, 'Los déficits no desaparecen en la eutimia: atención, memoria verbal y función ejecutiva siguen entre 0,4 y 0,9 desviaciones típicas por debajo.')
    t0, t1 = 128.0, 668.0
    panel(it, 50, t0, 800, t1, 'Tamaño del efecto (d) por dominio y fase (L14, tabla 4.2, pág. 115)', accent=RED)
    x0, lw, cw = 66, 214, 102
    yh = t0 + 62
    for k, h in enumerate(PH):
        cx = x0 + lw + k * cw + cw / 2
        for m, ln in enumerate(h.split(' ', 1) if k in (0, 2, 4) else [h]):
            _ctext(it, cx, yh - 14 + 12 * m, ln, 'Roboto-Bold', 9.6, NAVY)
    it.append(text(x0, yh - 2, 'Dominio', 'Roboto-Bold', 9.8, NAVY))
    rh = 20.4
    y = yh + 8
    xe = x0 + lw + 5 * cw
    it.append(line_top(x0, y, xe, y, LINE, 0.8))
    for lab, cells, head in COG:
        if head:
            it.append(text(x0 + 2, y + rh * 0.68, lab, 'Roboto-Bold', 10.0, INK))
            y += rh
            continue
        it.append(text(x0 + 2, y + rh * 0.68, lab, 'Roboto-Regular', 10.0, INK))
        for k, v in enumerate(cells):
            a0 = x0 + lw + k * cw
            c = _dcol(v)
            if c:
                it.append(rect_top(a0 + 5, y + 2.5, a0 + cw - 5, y + rh - 2.5, 4, fill=c[0]))
                _ctext(it, a0 + cw / 2, y + rh * 0.68, v, 'Roboto-Bold', 9.6, c[1])
            elif v == 'Normal':
                _ctext(it, a0 + cw / 2, y + rh * 0.68, 'normal', 'Roboto-Medium', 9.6, GREEN)
            else:
                _ctext(it, a0 + cw / 2, y + rh * 0.68, '–', 'Roboto-Regular', 9.6, LINE)
        y += rh
    it.append(line_top(x0, y, xe, y, LINE, 0.8))
    # leyenda
    ly = y + 22
    lx = x0
    for f, lab in (((0.97, 0.94, 0.90), '< 0,2'), ((0.96, 0.84, 0.78), '0,2–0,5'), ((0.86, 0.55, 0.45), '0,5–0,8'), ((0.62, 0.27, 0.22), '≥ 0,8')):
        it.append(rect_top(lx, ly - 10, lx + 22, ly + 2, 3, fill=f))
        it.append(text(lx + 28, ly, lab, 'Roboto-Regular', 9.4, INK))
        lx += 92
    para(it, lx + 6, ly, 'Punto medio del intervalo; umbrales de Cohen. Celda vacía: sin dato en la tabla.', 340, size=9.2, color=GRAY, lead=11.6)
    para(it, x0, ly + 22, 'Los intervalos reflejan la heterogeneidad de las muestras y de las pruebas neuropsicológicas (pie de la tabla 4.2). Mayor d, peor rendimiento que los controles.',
         716, size=9.2, color=GRAY, lead=11.6)
    panel(it, 814, t0, 1141, t1, 'Cómo leer la tabla', accent=OCHRE)
    _ficha(it, 832, t0 + 52, 292, [
        ('Fase aguda', 'Los efectos mayores aparecen en la manía (aprendizaje verbal 1,43; recuerdo diferido 1,05) y en la depresión (recuerdo '
                       'diferido 1,20; fluidez fonémica 0,93) (págs. 128–129).', NAVY),
        ('Eutimia', 'Persisten la atención (0,41–0,80), la memoria verbal diferida (0,71–0,85) y la función ejecutiva (0,52–0,88). La definición de eutimia '
                    'cambia entre estudios, y los síntomas residuales también empeoran la memoria verbal (pág. 128).', RED),
        ('Familiares sanos', 'Efectos pequeños (0,13–0,51), compatibles con un endofenotipo (tabla 4.2).', NAVY),
        ('Frente a la esquizofrenia', 'El TB rinde mejor, con diferencias de 0,26 a 0,63 en CI, velocidad, memoria de trabajo verbal, memoria visual inmediata, fluidez, control ejecutivo y formación de conceptos; '
                                      'son diferencias de cantidad, no de cualidad (Krabbendam 2005; pág. 126).', NAVY),
        ('Antecedente de psicosis', 'Diferencias pequeñas; en función ejecutiva, 0,55 tras excluir un estudio atípico (Bora 2010). Los pacientes psicóticos tenían '
                                    'inicio más precoz, más ingresos y más antipsicóticos (págs. 126–127).', NAVY),
    ], t1, 'cogphase', bsize=9.8, lead=13.0)
    note(it, 50, 680, 1141, 'Lectura y límites',
         ['Los enfermos más graves no pueden evaluarse, y casi todos los pacientes en remisión toman fármacos: la fase y la medicación se confunden. '
          'En el primer seguimiento, un tercio de quienes no tenían déficit al primer episodio lo tenía a los 5–7 años (Dhingra y Rabins 1991; pág. 128).'],
         t1=786, where='cogphase')
    return it


# ================================================================== cap. 6 · cognición y tratamiento
def cogmeds(n, part):
    it = new_page('Cognición y tratamiento: litio, antipsicóticos y otros fármacos', 'PARTE %s  ·  CURSO · COGNICIÓN' % part,
                  tag_ok('E · L14 (2015), §4.9.1 (págs. 123–125), con metaanálisis de 2008 y 2009 | E · opinión de experto, 2014 | relación con pp. %d y %d'
                         % (pg_new('cogphase'), pg_new('safetygrid'))), n)
    subtitle(it, 'El litio enlentece algo la velocidad psicomotora, pero el efecto global es pequeño; ningún fármaco mejora de forma sustancial la cognición.')
    t0, t1 = 128.0, 450.0
    panel(it, 50, t0, 600, t1, 'Efecto del litio sobre la cognición (d) (L14, pág. 124)', accent=TEAL)
    y = bars(it, 68, t0 + 66, [('Global (Arts 2008)', 0.30, TEAL, '0,30'), ('Velocidad psicomotora (Wingo 2009)', 0.62, TEAL, '0,62'),
                               ('Creatividad (Wingo 2009)', 0.33, TEAL, '0,33'), ('Aprendizaje y memoria verbal inmediatos', 0.24, TEAL, '0,24')],
             0.8, 520, 250, pitch=30, lsize=10.0, h=13)
    para(it, 68, y + 2, 'Sin efecto aparente sobre la memoria verbal diferida, la memoria visual, la atención y la función ejecutiva (Wingo 2009). '
         'El déficit se revierte al retirar el litio, reaparece al reintroducirlo y no parece acumularse (pág. 124).', 514, size=9.8, color=GRAY, lead=13.0)
    panel(it, 614, t0, 1141, t1, 'Otros fármacos', accent=BLUE)
    _ficha(it, 632, t0 + 52, 490, [
        ('Antipsicóticos', 'Peor rendimiento en todas las pruebas ejecutivas, en la fluidez semántica y en la memoria de reconocimiento; el déficit ejecutivo '
                           'se correlacionó con los años de exposición. No se sabe si es efecto del fármaco o de la psicosis que motivó su uso (pág. 125).', NAVY),
        ('Topiramato', 'Afecta a la atención, la memoria verbal, la velocidad y la evocación de palabras incluso a 25–50 mg/d; revierte al retirarlo. Se '
                       'usa en el TB para perder peso o tratar el consumo de sustancias (págs. 124–125).', RED),
        ('Benzodiacepinas y combinaciones', 'Interfieren con la memoria; el efecto de las combinaciones de litio, antipsicóticos, antiepilépticos, '
                                            'antidepresivos y benzodiacepinas no se ha estudiado (pág. 125).', NAVY),
    ], t1, 'cogmeds')
    ce = card_row(it, [
        dict(title='Sin fármaco también hay déficit', pill='E · L14', body=[
            'En el primer episodio, antes de cualquier exposición, los déficits son parecidos a los de los pacientes tratados de forma crónica (Nehra 2006), '
            'y los eutímicos con y sin medicación difieren poco (pág. 125).']),
        dict(title='Creatividad y litio', pill='E · L14', body=[
            'Muchos pacientes con litio refieren menos creatividad. Quizá sea propio del litio y no del divalproato (Stoll 1996), o sea la pérdida de la '
            'hipomanía; las quejas no predicen el abandono (pág. 124).']),
        dict(title='Lo que mejora', pill='E · L14', body=[
            'Ninguna farmacoterapia conocida mejora de forma sustancial la cognición en el TB; hay datos preliminares con estimulantes como el '
            'modafinilo (pág. 125). La adherencia y la cognición se asocian, sin dirección causal clara.']),
    ], t1 + 14, X3, where='cogmeds', bsize=11.0, lead=15.6)
    note(it, 50, ce + 14, 1141, 'Lectura y límites',
         ['Los pacientes agudos a veces se evalúan sin fármacos; los remitidos, casi nunca. La medicación sesga hacia un déficit mayor en la remisión y es '
          'difícil separarla del efecto de la enfermedad, lo que exige conocer qué dominios afecta cada fármaco (págs. 123–124).'], where='cogmeds')
    return it


# ================================================================== cap. 2 · temperamento y rasgo clínico (tabla 5.3)
TEMPS = ['Hipertímico', 'Depresivo', 'Ciclotímico', 'Irritable', 'Ansioso', 'Distímico']
TC = [
    ('TB clásico', None),
    ('Eufórico-grandioso', 'H'), ('Paranoide-ansioso', 'H'), ('Acelerado e insomne', 'H'),
    ('Manía con o sin psicosis', 'H'), ('Más manías e ingresos; rasgos antisociales', 'H'), ('Constelación depresiva', 'D'),
    ('Episodios mixtos', None),
    ('Síntomas irritables y agitados', 'HD'), ('Mixtos con psicosis', 'H'), ('Mixtos sin psicosis', 'C'), ('Mixtos en mujeres', 'HD'),
    ('Comorbilidad', None),
    ('Pánico, agorafobia y ansiedad social', 'CA'),
    ('Suicidio', None),
    ('Desesperanza', 'CAY'), ('Suicidalidad', 'I'), ('Suicidalidad de por vida', 'C'), ('Suicidalidad no violenta de por vida', 'DCIA'),
    ('Tipos del espectro', None),
    ('TB II', 'C'), ('TB II½', 'CI'), ('TB III', 'D'), ('Depresión atípica', 'CH'), ('Inicio tardío (TB VI)', 'HCI'),
]
TK = {'H': 0, 'D': 1, 'C': 2, 'I': 3, 'A': 4, 'Y': 5}
TCOL = [RED, BLUE, PURPLE, OCHRE, TEAL, (0.45, 0.50, 0.58)]


def tempclin(n, part):
    it = new_page('Temperamento y rasgo clínico: qué temperamento acompaña a cada forma', 'PARTE %s  ·  ESPECTRO · TEMPERAMENTO' % part,
                  tag_ok('E · L14 (2015), tabla 5.3 (pág. 172), resumen de estudios empíricos (tabla 5.2) | E · opinión de experto, 2014 | relación con pp. %d y %d'
                         % (pg_new('ladder'), pg_old(5))), n)
    subtitle(it, 'El hipertímico acompaña a la manía clásica, el ciclotímico al TB II, a la ansiedad y a la suicidalidad, y el depresivo al TB III.')
    t0, t1 = 128.0, 700.0
    panel(it, 50, t0, 720, t1, 'Rasgo clínico y temperamento asociado (L14, tabla 5.3, pág. 172)', accent=PURPLE)
    x0, lw, cw = 66, 300, 56
    yh = t0 + 58
    for k, h in enumerate(TEMPS):
        _ctext(it, x0 + lw + k * cw + cw / 2, yh, h, 'Roboto-Bold', 9.0, TCOL[k])
    rh = 18.6
    y = yh + 8
    xe = x0 + lw + 6 * cw
    it.append(line_top(x0, y, xe, y, LINE, 0.8))
    for i, (lab, code) in enumerate(TC):
        if code is None:
            it.append(rect_top(x0, y + 1, xe, y + rh - 1, 3, fill=PALE))
            it.append(text(x0 + 4, y + rh * 0.68, lab, 'Roboto-Bold', 10.0, NAVY))
            y += rh
            continue
        it.append(text(x0 + 12, y + rh * 0.68, lab, 'Roboto-Regular', 10.0, INK))
        for k in range(6):
            cx = x0 + lw + k * cw + cw / 2
            it.append(line_top(cx, y + 3, cx, y + rh - 3, (0.92, 0.91, 0.88), 0.6))
        for ch in code:
            k = TK[ch]
            dot(it, x0 + lw + k * cw + cw / 2, y + rh / 2, 5.6, TCOL[k])
        y += rh
    it.append(line_top(x0, y, xe, y, LINE, 0.8))
    para(it, x0, y + 18, 'Cada punto marca el temperamento que el autor asocia a ese rasgo; no hay magnitudes. La tabla distingue el temperamento depresivo del '
         'distímico (este solo aparece en la desesperanza).', 640, size=9.2, color=GRAY, lead=11.6)
    panel(it, 734, t0, 1141, t1, 'Familiares y carácter', accent=BLUE)
    _ficha(it, 752, t0 + 52, 372, [
        ('Ciclotímico en familiares', 'Es más frecuente en los familiares de primer grado de personas con TB I, sobre todo en mujeres, y aumenta en los familiares sanos '
                                      'desde la depresión unipolar hasta el TB (Chiaroni 2005; pág. 172).', PURPLE),
        ('Hipertímico: datos opuestos', 'Dos estudios hallaron más hipertimia en controles que en familiares de pacientes bipolares (Evans 2005; Mendlowicz 2005); otro, más en '
                                        'pacientes con TB I y sus familiares que en controles (Kesebir 2005) (pág. 172).', RED),
        ('Ansioso', 'Pacientes y familiares puntúan más alto que los controles (Mendlowicz 2005). Según el autor, la composición diagnóstica de la muestra decide '
                    'qué temperamento pesa más (pág. 173).', NAVY),
        ('Temperamento y carácter', 'Cualquier perfil de temperamento de Cloninger puede darse en personas sanas: el carácter decide si alguien regula sus impulsos '
                                    'emocionales (Cloninger y Zohar 2011; pág. 173).', NAVY),
        ('Personalidad o trastorno', 'Con inicio muy precoz y síntomas residuales complejos, distinguir la personalidad del TB es a menudo muy difícil (pág. 173).', NAVY),
    ], t1, 'tempclin', bsize=9.8, lead=13.0)
    note(it, 50, 712, 1141, 'Lectura y límites',
         ['Es un resumen narrativo del autor, sin tamaños del efecto ni número de estudios por celda; sirve para orientar la exploración del temperamento, '
          'no para inferir el tipo bipolar a partir de él.'], t1=786, where='tempclin')
    return it


# ================================================================== cap. 8 · comorbilidad psiquiátrica (tablas 10.1–10.10)
PSY = [  # (trastorno, transversal, de por vida, N transversal, N de por vida, pág.)
    ('Cualquier trastorno de ansiedad', 13.9, 41.8, '29.913', '6.865', 231),
    ('Trastorno de ansiedad generalizada', 11.2, 17.6, '2.893', '4.574', 231),
    ('Trastorno de pánico', 15.4, 16.9, '3.966', '8.068', 237),
    ('Fobia simple (específica)', 9.0, 10.4, '398', '2.541', 241),
    ('Fobia social', 13.9, 18.8, '2.710', '6.665', 241),
    ('Trastorno de estrés postraumático', 7.8, 11.7, '2.631', '3.504', 246),
    ('Trastorno obsesivo-compulsivo', 8.2, 8.8, '3.649', '5.447', 250),
]
PSY1 = [('TDAH', 6.0, '32.578', 255), ('Cualquier trastorno de la conducta alimentaria', 9.6, '2.793', 257), ('Anorexia', 2.4, '2.337', 257),
        ('Bulimia', 4.4, '2.644', 257), ('Trastorno por atracón', 9.6, '1.859', 257)]


def psycom(n, part):
    it = new_page('Comorbilidad psiquiátrica: tasas agrupadas, actuales y de por vida', 'PARTE %s  ·  COMORBILIDAD · PSIQUIÁTRICA' % part,
                  tag_ok('E · L14 (2015), tablas 10.1–10.10 (págs. 227–257), estudios hasta 2013 | I · media ponderada por tamaño, no metaanálisis | relación con pp. %d y %d'
                         % (pg_new('comorbid'), pg_new('dualdx'))), n)
    subtitle(it, 'Dos de cada tres personas con TB tienen otro trastorno mental. La ansiedad pasa del 14 % actual al 42 % de por vida; el pánico y el TOC apenas cambian.')
    t0, t1 = 128.0, 640.0
    panel(it, 50, t0, 780, t1, 'Tasa agrupada en el TB (%): actual frente a de por vida (L14, cap. 10)', accent=BLUE)
    x0, lw = 66, 236
    xa, xb = x0 + lw, 630
    vmax = 45.0

    def X(v):
        return xa + (xb - xa) * v / vmax
    yt = t0 + 52
    for v in (0, 10, 20, 30, 40):
        it.append(line_top(X(v), yt + 6, X(v), yt + 8 + 31 * len(PSY), (0.90, 0.89, 0.86), 0.6))
        _ctext(it, X(v), yt, '%d %%' % v, 'Roboto-Regular', 9.0, GRAY)
    y = yt + 26
    for lab, a, b, na, nb, pg in PSY:
        it.append(text(x0, y + 4, lab, 'Roboto-Regular', 10.0, INK))
        it.append(line_top(X(a), y, X(b), y, (0.70, 0.76, 0.84), 3.0))
        dot(it, X(a), y, 5.6, WHITE, stroke=BLUE, lw=1.8)
        dot(it, X(b), y, 5.6, BLUE)
        lo, hi = (a, b) if a <= b else (b, a)
        it.append(text(X(hi) + 10, y + 4, ('%s / %s' % (('%.1f' % a).replace('.', ','), ('%.1f' % b).replace('.', ','))), 'Roboto-Medium', 9.4, INK))
        it.append(text(xb + 100, y + 4, 'pág. %d' % pg, 'Roboto-Regular', 8.8, GRAY))
        y += 31
    lx = x0
    dot(it, lx + 6, y - 4, 5.0, WHITE, stroke=BLUE, lw=1.8)
    it.append(text(lx + 16, y, 'actual (transversal)', 'Roboto-Regular', 9.4, INK))
    dot(it, lx + 156, y - 4, 5.0, BLUE)
    it.append(text(lx + 166, y, 'de por vida', 'Roboto-Regular', 9.4, INK))
    it.append(text(lx + 260, y, 'Actual / de por vida. N agrupado por fila: de 398 a 29.913 personas.', 'Roboto-Regular', 9.2, GRAY))
    y += 26
    it.append(text(x0, y, 'Sin separación entre actual y de por vida', 'Roboto-Bold', 10.0, NAVY))
    y += 22
    for lab, v, nn, pg in PSY1:
        it.append(text(x0, y + 4, lab, 'Roboto-Regular', 10.0, INK))
        it.append(rect_top(xa, y - 5, X(v), y + 6, 2, fill=TEAL))
        it.append(text(X(v) + 8, y + 4, ('%.1f %%' % v).replace('.', ',') + ' · N %s' % nn, 'Roboto-Medium', 9.4, INK))
        it.append(text(xb + 100, y + 4, 'pág. %d' % pg, 'Roboto-Regular', 8.8, GRAY))
        y += 24
    para(it, x0, y + 8, 'Cualquier trastorno mental comórbido: 64,5 % en el TB y 66,05 % en la depresión mayor, con solo tres estudios (383 y 548 personas; tabla 10.1, pág. 228).',
         700, size=9.4, color=GRAY, lead=12.2)
    panel(it, 794, t0, 1141, t1, 'Lectura del autor', accent=OCHRE)
    _ficha(it, 812, t0 + 52, 312, [
        ('Episódico o crónico', 'Una gran distancia entre la tasa actual y la de por vida sugiere un curso episódico (cualquier ansiedad, TEPT); una '
                                'distancia mínima, un curso crónico (pánico, TOC, fobia simple) (págs. 231–250).', NAVY),
        ('Frente a la población', 'Cualquier ansiedad, unas tres veces más; pánico, más de diez veces; TOC, más de tres veces; los trastornos de la conducta '
                                  'alimentaria, significativamente más (págs. 231–257).', BLUE),
        ('Frente a la depresión mayor', 'Pánico, TAG, fobia social y TOC, en tasas parecidas. El TEPT de por vida es la mitad que en la depresión unipolar '
                                        '(22 %) y la fobia simple, un 30 % menor (págs. 241–246).', NAVY),
        ('Incoherencia aparente', 'El pánico (15,4 %) y la fobia social (13,9 %) igualan o superan a «cualquier ansiedad» (13,9 %): cada fila agrupa estudios distintos.', RED),
    ], t1, 'psycom', bsize=9.8, lead=13.0)
    note(it, 50, 652, 1141, 'Lectura y límites',
         ['El autor advierte que no es un metaanálisis: las muestras se solapan, excluyó algunos estudios atípicos y agrupó como «población general» a '
          'controles que no la representan (pág. 226). Son tasas de orientación, fechadas en 2014.'], t1=786, where='psycom')
    return it


# ================================================================== cap. 8 · comorbilidad médica (tablas 10.11–10.28)
MED = [  # (afección, %, relación con la población general: 'up' | 'eq' | 'down' | '', texto, pág.)
    ('Cualquier comorbilidad médica', 48.7, 'up', 'doble; similar a la esquizofrenia', 262),
    ('Síndrome metabólico', 29.5, 'up', 'doble', 275),
    ('Dislipidemia', 17.2, 'up', 'diez veces', 267),
    ('Cualquier trastorno endocrino', 17.6, '', 'sin comparación en el texto', 290),
    ('Musculoesquelético', 16.7, 'eq', 'artritis ~14 %, similar', 306),
    ('Obesidad', 15.0, 'up', 'cuatro a cinco veces', 264),
    ('Hipertensión', 14.7, 'eq', 'similar', 272),
    ('Tiroides', 10.2, 'up', 'muy superior', 290),
    ('Hepatitis C', 10.1, 'up', 'casi diez veces', 286),
    ('Diabetes', 9.8, 'eq', 'similar', 267),
    ('Cualquier enfermedad cardiovascular', 7.6, 'up', 'doble', 277),
    ('Arritmia', 7.5, 'up', 'varias veces', 277),
    ('Hepatopatía', 7.5, 'up', 'mucho más alta', 296),
    ('Asma', 7.4, 'up', 'triple', 301),
    ('Migraña', 6.3, 'up', 'cinco veces', 284),
    ('EPOC', 5.4, 'eq', 'probablemente similar', 301),
    ('Úlcera péptica', 3.6, 'up', 'siete veces', 296),
    ('Cardiopatía isquémica', 3.3, 'up', 'varias veces', 277),
    ('Cáncer (cualquiera)', 1.8, 'up', '1,5 veces', 290),
    ('Insuficiencia cardíaca', 1.5, 'down', 'menor (1,5 frente a 2,5 %)', 277),
    ('Epilepsia', 0.9, 'up', 'doble', 286),
    ('VIH', 0.7, 'up', 'varias veces', 286),
]
MCOL = {'up': RED, 'eq': GRAY, 'down': BLUE, '': (0.70, 0.68, 0.64)}


# P1496: HR o OR por sistema, IC 95 % y estimación del grupo de comparación
MMORB = [('Mortalidad (HR)', 1.46, 1.27, 1.69, 1.60, '1,46 (1,27–1,69)'),
         ('Ingreso ≥ 14 días (OR)', 1.48, 1.38, 1.59, 1.83, '1,48 (1,38–1,59)'),
         ('Alta desfavorable (OR)', 1.70, 1.46, 1.97, 1.40, '1,70 (1,46–1,97)')]


def medcom(n, part):
    it = new_page('Comorbilidad médica: tasas agrupadas y comparación con la población', 'PARTE %s  ·  COMORBILIDAD · MÉDICA' % part,
                  tag_ok('E · L14 (2015), tablas 10.11–10.28 (págs. 261–306), estudios hasta 2013 | E · P1496 (2026) | I · media ponderada por tamaño, no metaanálisis | relación con pp. %d y %d'
                         % (pg_new('psycom'), pg_old(92))), n)
    subtitle(it, 'La mitad de las personas con TB tiene otra enfermedad médica; el síndrome metabólico afecta a casi un tercio.')
    t0, t1 = 128.0, 676.0
    panel(it, 50, t0, 760, t1, 'Tasa agrupada en el TB (%) y relación con la población general (L14, cap. 10)', accent=RED)
    x0, lw = 66, 220
    xa, xb = x0 + lw, 480
    y = t0 + 72
    for lab, v, rel, txt, pg in MED:
        it.append(text(x0, y + 4, lab, 'Roboto-Regular', 9.8, INK))
        it.append(rect_top(xa, y - 5, xa + (xb - xa) * v / 50.0, y + 6, 2, fill=MCOL[rel]))
        vx = xa + (xb - xa) * v / 50.0 + 6
        it.append(text(vx, y + 4, ('%.1f' % v).replace('.', ','), 'Roboto-Medium', 9.4, INK))
        it.append(text(xb + 48, y + 4, txt, 'Roboto-Regular', 9.4, MCOL[rel] if rel in ('up', 'down') else GRAY))
        it.append(text(712, y + 4, '%d' % pg, 'Roboto-Regular', 8.8, GRAY))
        y += 21.0
    it.append(text(xb + 48, t0 + 54, 'frente a la población general', 'Roboto-Bold', 9.4, NAVY))
    it.append(text(706, t0 + 54, 'pág.', 'Roboto-Bold', 9.4, NAVY))
    lx = x0
    for col, lab in ((RED, 'más alta'), (GRAY, 'similar'), (BLUE, 'más baja'), ((0.70, 0.68, 0.64), 'sin comparación')):
        it.append(rect_top(lx, y - 4, lx + 18, y + 6, 2, fill=col))
        it.append(text(lx + 24, y + 4, lab, 'Roboto-Regular', 9.4, INK))
        lx += 112
    panel(it, 774, t0, 1141, t1, 'Lectura', accent=OCHRE)
    y = _ficha(it, 792, t0 + 52, 332, [
        ('Paradoja metabólica', 'El síndrome metabólico (29,5 %), la dislipidemia (17,2 %) y la obesidad (15,0 %) superan a la población; la diabetes (9,8 %) y la '
                                'hipertensión (14,7 %) quedan en cifras parecidas. Son conjuntos de estudios distintos (págs. 264–275).', RED),
        ('Infecciones', 'La hepatitis C y el VIH se atribuyen a las conductas de riesgo, sexuales y de consumo, frecuentes en el TB (pág. 286).', NAVY),
        ('Cáncer', 'Riesgo de cáncer aproximadamente doble según la literatura, quizá por tabaco, baja natalidad y prolactina alta; la tasa agrupada '
                   'de cualquier cáncer es del 1,8 %, 1,5 veces la de la población (pág. 290).', NAVY),
        ('Comorbilidad múltiple', 'Es la regla: una media de 2,7 o más afecciones médicas por paciente, y hasta el 70 % podría desconocerlas (Feldman 2012). '
                                  'El riesgo relativo de cada afección va de 1,5 a 4 (pág. 261).', NAVY),
    ], t1, 'medcom', bsize=9.8, lead=13.0)
    y += 2
    it.append(line_top(792, y, 1123, y, LINE, 0.8))
    it.append(text(792, y + 18, 'Multimorbilidad física en ingresados (P1496, 2026)', 'Roboto-Bold', 10.8, NAVY))
    y = para(it, 792, y + 33, 'Brisbane, 2010–2024: 4.790 personas con trastorno mental grave (3.673 del espectro de la esquizofrenia y 1.117 con TB) y 3.896 con '
             'otros diagnósticos. Tenía dos o más enfermedades físicas crónicas el 19,3 % frente al 10,3 % (OR ajustada 1,93; 1,69–2,21). No hay '
             'resultados separados para el TB.', 332, size=9.8, lead=13.0) + 8
    it.append(text(792, y, 'Riesgo por cada sistema orgánico afectado', 'Roboto-Bold', 9.4, NAVY))
    fx = lambda v: 905 + (v - 1.0) * 118
    yr = y + 20
    for lab, v, lo, hi, cp, lect in MMORB:
        it.append(line_top(905, yr, 1023, yr, LINE, 0.6))
        it.append(line_top(fx(lo), yr, fx(hi), yr, RED, 1.6))
        dot(it, fx(v), yr, 4, RED)
        dot(it, fx(cp), yr, 3.6, WHITE, GRAY, 1.2)
        it.append(text(792, yr + 3.5, lab, 'Roboto-Regular', 9.4, INK))
        it.append(text(1033, yr + 3.5, lect, 'Roboto-Medium', 9.0, INK))
        yr += 17
    it.append(line_top(905, y + 10, 905, yr - 8, GRAY, 0.8))
    for v, s in ((1.0, '1'), (1.5, '1,5'), (2.0, '2')):
        it.append(text(fx(v) - sw(s, 'Roboto-Regular', 8.2) / 2, yr + 2, s, 'Roboto-Regular', 8.2, GRAY))
    dot(it, 796, yr + 13, 4, RED)
    it.append(text(804, yr + 16.5, 'trastorno mental grave (IC 95 %)', 'Roboto-Regular', 9.0, GRAY))
    dot(it, 966, yr + 13, 3.6, WHITE, GRAY, 1.2)
    it.append(text(974, yr + 16.5, 'otros diagnósticos', 'Roboto-Regular', 9.0, GRAY))
    y = para(it, 792, yr + 33, 'La mortalidad bruta no difirió de forma significativa (2,55 % y 2,18 %). Un solo centro, sin datos de fármacos ni de índice de masa corporal.', 332,
             size=9.2, lead=12.0)
    if y > t1 - 2:
        L.WARN.append('medcom: multimorbilidad hasta %.0f' % y)
    note(it, 50, 688, 1141, 'Lectura y límites',
         ['La «población general» del autor reúne controles de registros médicos y grupos no psiquiátricos, que no la representan en términos epidemiológicos '
          '(pág. 226). Las comparaciones son las del texto del libro, sin intervalos; fechadas en 2014.'], t1=786, where='medcom')
    return it


for _f in (rapidcyc, cogphase, cogmeds, tempclin, psycom, medcom):
    _f.nofix = True

NEW51 = [rapidcyc, cogphase, cogmeds, tempclin, psycom, medcom]
PLACE = [('6', 'polcohorts', rapidcyc), ('6', 'functional', cogphase), ('6', 'cogphase', cogmeds),
         ('2', 'ladder', tempclin), ('8', 'comorbid', psycom), ('8', 'psycom', medcom)]
