"""Atlas v4.80 · pronóstico y cognición, lote 7: cognición afectiva y social (P1200–P1206).

Siete láminas en el cap. 6, tras la resistencia a la insulina (chan22): la revisión sistemática de la ISBD sobre la
cognición afectiva (P1200, 2019), el vínculo entre cognición y emoción (P1201, 2018), el procesamiento cognitivo-emocional
en la depresión unipolar y el TB (P1202, 2019), la cognición social como objetivo terapéutico (P1203, 2021), la cognición
social en el espectro esquizofrenia-TB (P1204, 2024), la gestión emocional en el TB con y sin psicosis (P1205, 2015) y el
reconocimiento facial de emociones en el B-SNIP (P1206, 2014).

Figuras según el dato: proporción de estudios con déficit por dominio y estado, modelo bidireccional cognición-emoción,
matriz de sesgos por estado, modelo de mediación con las cinco dimensiones, tamaños de efecto de metaanálisis por
población, perfil MCCB por grupo y bosque de coeficientes en probandos y familiares. Los IC 95 % de P1206 los calcula el
atlas (B ± 1,96 EE); la significación que se marca es la del artículo. El estado lo asigna el atlas (I).
"""
from pages48 import ESTADO, pg_new, _ficha  # noqa: F401
import pages48 as _P48
from pages41 import para, ctext
from pages33 import dot, arrow
from layout31 import text, rect_top, line_top, sw
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE, INFOFILL  # noqa: F401
import pages153 as _P153
from pages157 import _f, _rtext, _scale, _mark, _dash_v, _whisk  # noqa: F401

PG = None
POS = {}
TAG = 'RESIDUO · COGNICIÓN'


def _sync():
    _P48.PG, _P48.POS = PG, POS
    _P153.PG, _P153.POS = PG, POS


_rel = _P153._rel
_head = _P153._head
_box = _P153._box


def _lamf(*a, **k):
    return _P153._lamf(*a, **k)


def _pct(v):
    return ('%d %%' % round(v * 100))


# ================================================================== Miskowiak et al. 2019, ISBD cognición afectiva
def _fig_m19(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Estudios incluidos por dominio (106 estudios; nueve cubren más de uno)')
    dom = [('Caras', 41, PURPLE), ('Palabras e imágenes', 23, BLUE), ('Reg. explícita', 3, OCHRE),
           ('Reg. implícita', 17, TEAL), ('Recompensa y decisión', 31, RED)]
    tot = float(sum(d[1] for d in dom))
    bx, by, bw = x0, t0 + 16, x1 - x0
    cx = bx
    for k, (lab, v, col) in enumerate(dom):
        w = bw * v / tot
        it.append(rect_top(cx, by, cx + w, by + 22, 0, fill=col, stroke=WHITE, lw=1.0))
        if w > 30:
            ctext(it, cx + w / 2, by + 15, str(v), 'Roboto-Bold', 9.4, WHITE)
        cx += w
    lx = x0
    for k, (lab, v, col) in enumerate(dom):
        s = '%s %d' % (lab, v)
        dot(it, lx + 4, by + 38, 4.0, col)
        it.append(text(lx + 12, by + 41, s, 'Roboto-Regular', 8.6, INK))
        lx += sw(s, 'Roboto-Regular', 8.6) + 26
    b = t0 + 86
    _head(it, x0, b, 'Proporción de estudios que hallan alteración, por dominio y estado afectivo')
    rows = [('Reconocimiento facial', 'remitidos', 17, 22, PURPLE), ('', 'sintomáticos', 10, 14, PURPLE),
            ('', 'manía', 5, 5, PURPLE), ('Regulación implícita', 'interferencia emocional', 10, 17, TEAL),
            ('Recompensa', 'remitidos: menor sensibilidad', 6, 15, RED)]
    lxl, lx2, g0, g1 = x0 + 122, x0 + 286, x0 + 296, x1 - 70
    X = _scale(g0, g1, 0, 1)
    top, pitch = b + 30, 30.0
    bot = top + pitch * (len(rows) - 1) + 12
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        it.append(line_top(X(t), top - 14, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, _pct(t), 'Roboto-Regular', 8.4, GRAY)
    for k, (dl, sl, a, n, col) in enumerate(rows):
        y = top + k * pitch
        if dl:
            it.append(text(x0, y + 3.2, dl, 'Roboto-Medium', 9.2, col))
        _rtext(it, lx2, y + 3.2, sl, 'Roboto-Regular', 9.0, INK)
        it.append(rect_top(X(0), y - 8, X(1), y + 8, 2, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
        it.append(rect_top(X(0), y - 8, X(a / float(n)), y + 8, 2, fill=col, stroke=col, lw=0.5))
        it.append(text(X(1) + 8, y + 3.2, '%d/%d' % (a, n), 'Roboto-Medium', 9.0, INK))
    del lxl
    yb = para(it, x0, bot + 34, 'Recompensa: los déficits aparecen sobre todo en los episodios (dos estudios de pacientes '
              'sintomáticos y doce de muestras mixtas). Regulación explícita: tres estudios, sin patrón. Sin metaanálisis ni '
              'tamaños de efecto; la mayoría de los estudios no corrigió por comparaciones múltiples.', x1 - x0, size=9.0,
              lead=12.0, color=INK)
    return yb


def misk19(n, part):
    _sync()
    return _lamf(
        n, part, 'Cognición afectiva en el TB: revisión de la ISBD (2019)', TAG,
        _rel('E · P1200 (revisión sistemática de 106 estudios con grupo control, hasta noviembre de 2018)', 'neurotests',
             'cogbp'),
        'El reconocimiento facial de emociones y la regulación emocional implícita fallan también en remisión; la '
        'recompensa se altera sobre todo en los episodios.',
        'Revisión sistemática (P1200)',
        [('Método', 'Grupo de trabajo de la ISBD; PRISMA en tres bases hasta noviembre de 2018: 1.063 registros, 263 textos '
                    'completos y 106 estudios conductuales que comparan pacientes con TB y controles.'),
         ('Caras', '41 estudios (1.969 pacientes y 2.039 controles): déficit de reconocimiento en el 77 % de los estudios de '
                   'remitidos y en el 71 % de los de sintomáticos, y amplio en los cinco de manía.'),
         ('Regulación', 'Implícita (17 estudios): interferencia por cualquier estímulo emocional, rasgo, y por lo negativo en '
                        'la depresión, estado. El seguimiento ocular detecta alteraciones sutiles.'),
         ('Recompensa', '31 estudios con apuestas simuladas (IGT, CGT): alteración casi constante en los episodios; en '
                        'remisión, menor sensibilidad a la recompensa en 6 de 15 estudios.'),
         ('Estado', 'Parcial: hallazgos heterogéneos, sin metaanálisis, sin evaluación de calidad y con muestras '
                    'medicadas (E2).', ESTADO['Parcial'])],
        'Dominios estudiados y consistencia del déficit (P1200)', _fig_m19,
        [dict(title='Pruebas más sensibles', pill='E · P1200', body=[
            'Caras estáticas con intensidad graduada, vídeos con transformación progresiva y el test del hexágono '
            'emocional: los formatos difíciles evitan el efecto techo.']),
         dict(title='Recomendación', pill='E · P1200', body=[
            'Incluir el reconocimiento facial en los ensayos sobre cognición, añadir una prueba de teoría de la mente '
            '(ojos o insinuaciones) y acordar una batería de consenso.']),
         dict(title='Lectura', pill='I', body=[
            'Las pruebas de cognición social están en la p. %d; la magnitud del déficit no emocional, en la p. %d.'
            % (pg_new('neurotests'), pg_new('cogbp'))])],
        'misk19')


# ================================================================== Lima, Peckham y Johnson 2018, cognición y emoción
def _fig_lima(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Modelo propuesto: cognición y emoción se alteran mutuamente en el TB')
    xm = (x0 + x1) / 2.0
    w = 230
    L0, L1, R0, R1 = x0 + 4, x0 + 4 + w, x1 - 4 - w, x1 - 4
    _box(it, x0 + 150, t0 + 14, x1 - 150, t0 + 48, ['Factores comunes', 'adversidad temprana, carga familiar'],
         stroke=GRAY, size=9.0, lw=1.2)
    _box(it, L0, t0 + 74, L1, t0 + 142, ['Cognición', 'función ejecutiva: inhibición,', 'memoria de trabajo, flexibilidad'],
         stroke=PURPLE, size=9.4, lw=1.8)
    _box(it, R0, t0 + 74, R1, t0 + 142, ['Emocionalidad', 'reactividad negativa, regulación,',
                                         'impulsividad ligada a la emoción'], stroke=RED, size=9.4, lw=1.8)
    arrow(it, L1 + 6, t0 + 96, R0 - 6, t0 + 96, color=PURPLE, lw=1.6, head=7.0)
    arrow(it, R0 - 6, t0 + 122, L1 + 6, t0 + 122, color=RED, lw=1.6, head=7.0)
    ctext(it, xm, t0 + 90, 'sostiene la regulación', 'Roboto-Regular', 8.6, PURPLE)
    ctext(it, xm, t0 + 136, 'la emoción intensa la degrada', 'Roboto-Regular', 8.6, RED)
    for sx in (L0 + w / 2.0, R0 + w / 2.0):
        arrow(it, xm + (sx - xm) * 0.55, t0 + 50, sx, t0 + 71, color=GRAY, lw=1.1, head=5.5)
    _box(it, x0 + 120, t0 + 166, x1 - 120, t0 + 198, ['Peor función, recaída depresiva, suicidalidad'], fill=INFOFILL,
         stroke=NAVY, size=9.4, lw=1.4)
    for sx in (L0 + w / 2.0, R0 + w / 2.0):
        arrow(it, sx, t0 + 144, xm + (sx - xm) * 0.45, t0 + 163, color=GRAY, lw=1.1, head=5.5)
    b = t0 + 222
    _head(it, x0, b, 'Pruebas en el TB: tareas «calientes» frente a «frías»')
    ev = [('Go/No-Go afectivo', 'peor en remitidos que en ensayos neutros', PURPLE),
          ('Antisacadas con caras', 'el TB cae por debajo del TDAH solo con caras', PURPLE),
          ('N-back con distractores', 'hiperactivación de amígdala y estriado', PURPLE),
          ('Predicción de la regulación', 'flexibilidad con caras sí; compuesto frío no', NAVY),
          ('Familiares sanos', 'sin déficit claro (muestras de 20 y 7)', GRAY)]
    for k, (a, c, col) in enumerate(ev):
        y = b + 20 + k * 17
        dot(it, x0 + 4, y - 3, 3.4, col)
        it.append(text(x0 + 14, y, a, 'Roboto-Medium', 9.0, INK))
        it.append(text(x0 + 186, y, c, 'Roboto-Regular', 9.0, GRAY))
    yb = para(it, x0, b + 20 + 5 * 17 + 8, 'Las pruebas proceden de estudios pequeños y casi todos transversales; la '
              'dirección causal no está demostrada.', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def lima18(n, part):
    _sync()
    return _lamf(
        n, part, 'Déficit cognitivo y emoción en el TB: un modelo integrador (2018)', TAG,
        _rel('E · P1201 (revisión narrativa de la cognición y la emocionalidad en el TB, 2018)', 'misk19', 'cogbp'),
        'Cognición y emoción se estudian por separado, pero el TB rinde peor en tareas con estímulos emocionales que en '
        'las neutras.',
        'Contenido de la revisión (P1201)',
        [('Tesis', 'Cognición y emocionalidad predicen por separado el desenlace del TB, se observan antes del inicio y '
                   'casi nunca se han estudiado juntas; los autores proponen que están ligadas en ambos sentidos.'),
         ('Fuera del TB', 'Reevaluar con éxito exige función ejecutiva, sobre todo inhibición; la rumiación se asocia a peor '
                          'control con estímulos negativos; la emoción intensa consume recursos atencionales.'),
         ('En el TB', 'Más fallos en el Go/No-Go afectivo y en antisacadas con caras que en sus versiones neutras; con '
                      'distractores emocionales, hiperactivación prefrontal, del estriado y de la amígdala.'),
         ('Desenlace', 'Supresión y rumiación predicen depresión y peor función; amortiguar el afecto positivo, peor '
                       'calidad de vida; la impulsividad ligada a la emoción, suicidalidad y agresión.'),
         ('Estado', 'Marco: revisión narrativa sin búsqueda sistemática; las cifras de déficit que cita proceden de otros '
                    'metaanálisis (E6).', ESTADO['Marco'])],
        'Modelo bidireccional y pruebas en el TB (P1201)', _fig_lima,
        [dict(title='Implicación', pill='E · P1201', body=[
            'Si la cognición impulsa la desregulación emocional, tratar el déficit cognitivo, con remediación o fármacos, '
            'podría mejorar también la emoción; es una hipótesis sin ensayos.']),
         dict(title='Medir en caliente', pill='E · P1201', body=[
            'Los bipolares rindieron peor en el Go/No-Go afectivo y en las antisacadas con caras que en las versiones '
            'neutras (P1201). Una batería neutra puede infravalorar ese déficit.']),
         dict(title='Lectura', pill='I', body=[
            'La revisión de la cognición afectiva está en la p. %d; el déficit en el TB I y el II, en la p. %d.'
            % (pg_new('misk19'), pg_new('cogbp'))])],
        'lima18')


# ================================================================== Panchal, Kaltenboeck y Harmer 2019, TDM frente a TB
def _fig_panc(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Sesgos y déficits por dominio y estado afectivo, según los estudios revisados')
    cols = ['TDM, depresión', 'TB, depresión', 'TB, manía', 'TB, eutimia']
    NEG, POS, MIX, NUL, DEF = (NAVY, 'neg'), (RED, 'pos'), (OCHRE, 'mix'), (TEAL, 'nul'), (PURPLE, 'def')
    rows = [('Caras', [(NEG, ['sesgo negativo:', 'más atención', 'a la tristeza']),
                       (NEG, ['menos sensibilidad', 'a la alegría,', 'sesgo a tristeza']),
                       (MIX, ['peor con caras', 'negativas; sesgo', 'positivo dudoso']),
                       (MIX, ['asco, miedo', 'o ninguna', 'diferencia'])]),
            ('Go/No-Go afectivo', [(NEG, ['más rápido con', 'palabras tristes']), (NEG, ['sesgo negativo']),
                                   (POS, ['más rápido con', 'palabras positivas']), (NUL, ['sin sesgo', 'congruente'])]),
            ('Memoria', [(NEG, ['recuerda más', 'lo negativo']), (DEF, ['aprende y recuerda', 'peor que el TDM']),
                         (None, ['sin datos', 'en la revisión']), (DEF, ['déficit verbal', 'persistente'])]),
            ('Recompensa y', [(NEG, ['poca respuesta a', 'la recompensa;', 'hipersensible al castigo']),
                              (DEF, ['no corrige tras', 'la retroalimentación', 'negativa']),
                              (DEF, ['elecciones de riesgo;', 'aprende peor', 'la probabilidad']),
                              (DEF, ['menor sesgo', 'hacia la recompensa', '(anhedonia residual)'])])]
    lw_, cx0 = 104, x0 + 108
    cw = (x1 - cx0) / 4.0
    ht, rh = t0 + 18, 62.0
    for j, c in enumerate(cols):
        it.append(rect_top(cx0 + j * cw + 2, ht, cx0 + (j + 1) * cw - 2, ht + 22, 3, fill=NAVY, stroke=NAVY, lw=0.5))
        ctext(it, cx0 + j * cw + cw / 2, ht + 15, c, 'Roboto-Bold', 9.0, WHITE)
    for i, (lab, cells) in enumerate(rows):
        y0 = ht + 28 + i * (rh + 6)
        it.append(text(x0, y0 + rh / 2 + 3, lab, 'Roboto-Medium', 9.2, INK))
        if i == 3:
            it.append(text(x0, y0 + rh / 2 + 15, 'retroalimentación', 'Roboto-Medium', 9.2, INK))
        for j, (k, lines) in enumerate(cells):
            col = k[0] if k else LINE
            it.append(rect_top(cx0 + j * cw + 2, y0, cx0 + (j + 1) * cw - 2, y0 + rh, 4, fill=WHITE, stroke=col, lw=1.6))
            lead = 11.4
            bb = y0 + rh / 2 - lead * (len(lines) - 1) / 2 + 3.2
            for m, s in enumerate(lines):
                ctext(it, cx0 + j * cw + cw / 2, bb + m * lead, s, 'Roboto-Regular', 8.6, INK if k else GRAY)
    del lw_
    ly = ht + 28 + 4 * (rh + 6) + 8
    lx = x0
    for (col, _), s in ((NEG, 'sesgo negativo'), (POS, 'sesgo positivo'), (MIX, 'inconsistente'), (NUL, 'sin sesgo'),
                        (DEF, 'déficit')):
        it.append(rect_top(lx, ly - 8, lx + 14, ly + 2, 2, fill=WHITE, stroke=col, lw=1.6))
        it.append(text(lx + 19, ly, s, 'Roboto-Regular', 8.8, INK))
        lx += sw(s, 'Roboto-Regular', 8.8) + 38
    yb = para(it, x0, ly + 20, 'Casi todos los estudios en eutimia incluyen pacientes medicados; el litio y los '
              'antipsicóticos modifican el reconocimiento de la ira.', x1 - x0, size=9.0, lead=12.0, color=INK)
    return yb


def panc19(n, part):
    _sync()
    return _lamf(
        n, part, 'Procesamiento cognitivo-emocional: depresión unipolar y TB (2019)', TAG,
        _rel('E · P1202 (revisión narrativa de estudios conductuales y de neuroimagen, 2019)', 'lima18', 'misk19'),
        'Los sesgos siguen el estado de ánimo: negativos en la depresión y positivos en la manía; en eutimia los datos son '
        'contradictorios.',
        'Contenido de la revisión (P1202)',
        [('Concepto', 'Cognición «caliente», con estímulos o retroalimentación emocional, frente a «fría»; ambas forman un '
                      'sistema cíclico, y la inestabilidad afectiva sería un marcador transdiagnóstico.'),
         ('Atención', 'En la depresión unipolar, sesgo hacia las caras tristes y dificultad para desengancharse. En el TB, '
                      'sesgo negativo en la depresión, positivo en la manía y ausente en la eutimia.'),
         ('Memoria', 'La depresión bipolar aprende y recuerda peor que la unipolar; el déficit persiste en eutimia y aparece '
                     'en familiares, rasgos compatibles con un marcador de rasgo.'),
         ('Recompensa', 'Respuesta anómala a la retroalimentación negativa en depresión y manía; en la manía, elecciones '
                        'arriesgadas; en eutimia, menos sesgo hacia el estímulo más recompensado.'),
         ('Estado', 'Marco: revisión narrativa sin búsqueda sistemática ni cuantificación; los estudios en eutimia mezclan '
                    'fármacos (E6).', ESTADO['Marco'])],
        'Matriz de dominios por estado (P1202)', _fig_panc,
        [dict(title='Estado frente a rasgo', pill='E · P1202', body=[
            'Lo que cambia con el episodio, como la dirección del sesgo, es de estado; lo que persiste en eutimia, como el '
            'déficit de memoria y de aprendizaje por recompensa, apunta a rasgo.']),
         dict(title='Diagnóstico diferencial', pill='I', body=[
            'En la depresión, el TB y la unipolar comparten el sesgo negativo; el peor aprendizaje verbal del TB es una '
            'diferencia de grupo, no un criterio individual.']),
         dict(title='Lectura', pill='I', body=[
            'El modelo cognición-emoción está en la p. %d; la revisión de la ISBD sobre cognición afectiva, en la p. %d.'
            % (pg_new('lima18'), pg_new('misk19'))])],
        'panc19')


# ================================================================== Miskowiak y Varo 2021, cognición social como objetivo
def _fig_mv21(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Cinco dimensiones de la cognición social (consenso del NIMH, 2005)')
    dims = [('Teoría', 'de la mente'), ('Procesamiento', 'emocional'), ('Percepción', 'social'), ('Conocimiento', 'social'),
            ('Sesgo', 'atribucional')]
    gw = (x1 - x0 - 4 * 8) / 5.0
    for k, (a, b) in enumerate(dims):
        bx = x0 + k * (gw + 8)
        hi = k in (0, 1)
        _box(it, bx, t0 + 14, bx + gw, t0 + 54, [a, b], fill=INFOFILL if hi else WHITE, stroke=PURPLE if hi else GRAY,
             size=9.0, lw=1.6 if hi else 1.0)
    it.append(text(x0, t0 + 70, 'En remisión, el déficit persiste sobre todo en las dos primeras (recuadro sombreado).',
                   'Roboto-Regular', 8.8, GRAY))
    b = t0 + 96
    _head(it, x0, b, 'Mediación propuesta: demostrada en la esquizofrenia, probable en el TB')
    bw = 160
    A0, B0, C0 = x0, (x0 + x1) / 2.0 - bw / 2.0, x1 - bw
    _box(it, A0, b + 16, A0 + bw, b + 56, ['Neurocognición', 'predice poco la social'], stroke=NAVY, size=9.0, lw=1.4)
    _box(it, B0, b + 16, B0 + bw, b + 56, ['Cognición social', 'parcialmente independiente'], stroke=PURPLE, size=9.0,
         lw=1.8)
    _box(it, C0, b + 16, C0 + bw, b + 56, ['Función psicosocial', 'y calidad de vida'], stroke=TEAL, size=9.0, lw=1.4)
    arrow(it, A0 + bw + 4, b + 36, B0 - 4, b + 36, color=GRAY, lw=1.4, head=6.5)
    arrow(it, B0 + bw + 4, b + 36, C0 - 4, b + 36, color=GRAY, lw=1.4, head=6.5)
    b2 = b + 84
    _head(it, x0, b2, 'Heterogeneidad: remitidos con déficit social clínicamente significativo (Varo 2020)')
    for k in range(3):
        sx = x0 + k * 46
        it.append(rect_top(sx, b2 + 14, sx + 38, b2 + 52, 4, fill=PURPLE if k == 0 else WHITE, stroke=PURPLE, lw=1.6))
    it.append(text(x0 + 150, b2 + 30, 'Uno de cada tres', 'Roboto-Bold', 10.0, PURPLE))
    it.append(text(x0 + 150, b2 + 45, 'menos que el déficit cognitivo no emocional', 'Roboto-Regular', 9.0, INK))
    b3 = b2 + 76
    _head(it, x0, b3, 'Propuestas de los autores')
    props = ['Batería de consenso propia del TB: la de la esquizofrenia no sirve para un déficit más leve y distinto.',
             'Cribador breve para seleccionar pacientes con margen de mejora en los ensayos.',
             'Estudios longitudinales: ¿déficit primario desde el inicio o secundario a la carga alostática?']
    y = b3 + 18
    for s in props:
        dot(it, x0 + 4, y - 3, 3.2, NAVY)
        y = para(it, x0 + 14, y, s, x1 - x0 - 14, size=9.0, lead=12.0, color=INK) + 4
    return y


def misk21(n, part):
    _sync()
    return _lamf(
        n, part, 'Cognición social en el TB: ¿nuevo objetivo terapéutico? (2021)', TAG,
        _rel('E · P1203 (artículo breve de opinión, 2021)', 'misk19', 'neurotests'),
        'La cognición social predice la función y persiste en remisión, pero solo un tercio de los pacientes la tiene '
        'alterada y no hay batería de consenso.',
        'Argumento (P1203)',
        [('Definición', 'Procesos para reconocer, entender y usar los estímulos sociales; cinco dimensiones del consenso '
                        'del NIMH, desde la teoría de la mente hasta el sesgo atribucional.'),
         ('Relevancia', 'En la esquizofrenia media entre la neurocognición y la función; en el TB se asocia a los síntomas, '
                        'la función y la calidad de vida, lo que la hace un objetivo terapéutico próximo.'),
         ('Persistencia', 'El déficit es máximo en los episodios y persiste moderado en remisión, sobre todo en la teoría '
                          'de la mente y en el reconocimiento facial de emociones.'),
         ('Discrepancias', 'Pruebas sin consenso y heterogeneidad real: en el único análisis de conglomerados, solo un '
                           'tercio de los remitidos tenía un déficit clínicamente significativo.'),
         ('Estado', 'Propuesta: opinión de expertos que resume estudios propios y ajenos; la mediación en el TB no está '
                    'demostrada (E6).', ESTADO['Propuesta'])],
        'Dimensiones, mediación y heterogeneidad (P1203)', _fig_mv21,
        [dict(title='Selección', pill='E · P1203', body=[
            'Como solo una minoría tiene déficit, un ensayo de entrenamiento social con pacientes no seleccionados diluye '
            'el efecto: de ahí la propuesta de un cribador breve.']),
         dict(title='En remisión', pill='E · P1203', body=[
            'En remisión, el déficit persiste sobre todo en la teoría de la mente y en el reconocimiento de '
            'emociones, y afecta a un tercio de los pacientes (P1203).']),
         dict(title='Lectura', pill='I', body=[
            'La revisión de la cognición afectiva está en la p. %d; las pruebas de cognición social, en la p. %d.'
            % (pg_new('misk19'), pg_new('neurotests'))])],
        'misk21')


# ================================================================== Lewandowski et al. 2024, espectro esquizofrenia-TB
def _fig_lewa(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Tamaño de efecto frente a controles en metaanálisis, por dominio y población')
    TBA, TBT, EQZ = (RED, 'TB adulto'), (OCHRE, 'TB pediátrico o temprano'), (NAVY, 'Esquizofrenia establecida')
    groups = [('Emoción básica', [(TBA, 'Gillissie 2022 (11)', 0.70, None), (TBA, 'Tang 2022, prosodia (11)', 0.58, None),
                                  (TBT, 'Halac 2021 (8)', 0.74, None), (EQZ, 'Weinreb 2022 (26)', 0.77, None)]),
              ('Mentalización', [(TBA, 'Gillissie 2022 (12)', 0.66, None), (TBA, 'de Siqueira R. 2020 (20)', 0.59, None),
                                 (TBT, 'Halac 2021 (3)', 0.98, None), (EQZ, 'Weinreb 2022 (109)', 1.09, None)]),
              ('Percepción social', [(TBA, 'Gillissie 2022, con atrib. (6)', 0.38, None),
                                     (EQZ, 'Weinreb 2022 (8)', 0.88, None)]),
              ('Estilo atribucional', [(EQZ, 'Weinreb 2022 (12)', 0.21, 0.72)]),
              ('Gestión emocional', [(TBA, 'Bo 2017, MSCEIT (7)', 0.29, None),
                                     (EQZ, 'Weinreb 2022, superior (40)', 0.87, None)])]
    lx, g0, g1 = x0 + 196, x0 + 206, x1 - 46
    X = _scale(g0, g1, 0, 1.2)
    top, pitch = t0 + 30, 14.6
    nrow = sum(len(g[1]) for g in groups)
    bot = top + pitch * (nrow - 1) + len(groups) * 6 + 10
    for t in (0.2, 0.5, 0.8):
        it.append(line_top(X(t), top - 12, X(t), bot, stroke=LINE, lw=0.6))
        ctext(it, X(t), top - 16, {0.2: 'pequeño', 0.5: 'mediano', 0.8: 'grande'}[t], 'Roboto-Regular', 8.0, GRAY)
    for t in (0, 0.4, 0.8, 1.2):
        ctext(it, X(t), bot + 12, _f(t, 1), 'Roboto-Regular', 8.4, GRAY)
    it.append(line_top(X(0), top - 12, X(0), bot, stroke=INK, lw=1.0))
    y = top
    for gname, rows in groups:
        it.append(text(x0, y + 3.2, gname, 'Roboto-Medium', 9.0, INK))
        for (col, _), lab, v, hi in rows:
            _rtext(it, lx, y + 3.2, lab, 'Roboto-Regular', 8.6, GRAY)
            if hi is None:
                it.append(line_top(X(0), y, X(v), y, stroke=col, lw=1.2))
                dot(it, X(v), y, 4.4, col)
                it.append(text(X(v) + 7, y + 3.1, _f(v), 'Roboto-Medium', 8.4, INK))
            else:
                it.append(rect_top(X(v), y - 4, X(hi), y + 4, 2, fill=col, stroke=col, lw=0.5))
                it.append(text(X(hi) + 7, y + 3.1, '%s–%s' % (_f(v), _f(hi)), 'Roboto-Medium', 8.4, INK))
            y += pitch
        y += 6
    ly = bot + 30
    lxx = x0
    for col, s in ((RED, 'TB adulto'), (OCHRE, 'TB pediátrico o temprano'), (NAVY, 'Esquizofrenia establecida')):
        dot(it, lxx + 4, ly - 3, 4.2, col)
        it.append(text(lxx + 12, ly, s, 'Roboto-Regular', 8.8, INK))
        lxx += sw(s, 'Roboto-Regular', 8.8) + 30
    yb = para(it, x0, ly + 18, 'd o g de la tabla 1 de la revisión (sin intervalos); entre paréntesis, número de estudios. '
              'Diferencia directa esquizofrenia frente a TB (Bora y Pantelis 2016): emoción d 0,39; mentalización d 0,57.',
              x1 - x0, size=8.8, lead=11.6, color=INK)
    return yb


def lewa24(n, part):
    _sync()
    return _lamf(
        n, part, 'Cognición social en el espectro esquizofrenia-TB (2024)', TAG,
        _rel('E · P1204 (revisión de metaanálisis y estudios del espectro esquizofrenia-TB, 2024)', 'misk21', 'bora18'),
        'El TB tiene un déficit moderado en emoción y mentalización, menor que la esquizofrenia; la gestión emocional '
        'apenas se altera.',
        'Contenido de la revisión (P1204)',
        [('Dominios', 'Procesamiento emocional (percepción e inteligencia emocional), mentalización (teoría de la mente y '
                      'empatía), percepción o conocimiento social y estilo atribucional.'),
         ('TB adulto', 'Déficit en el reconocimiento facial y prosódico y en la mentalización en todas las fases, mayor en '
                       'la manía; más etiquetado erróneo de caras neutras, como en la esquizofrenia.'),
         ('Familiares', 'La teoría de la mente está alterada en los familiares de primer grado; el reconocimiento facial '
                        'apenas difiere, lo que lo sugiere secundario a la enfermedad.'),
         ('Función', 'El reconocimiento emocional se asocia a la función social, laboral y a la autonomía; el sesgo '
                     'atribucional negativo también. Faltan ensayos de intervención en el TB.'),
         ('Estado', 'Marco: revisión narrativa que reúne metaanálisis; en el TB, la percepción social y la atribución '
                    'apenas se han estudiado (E6).', ESTADO['Marco'])],
        'Tamaños de efecto por dominio y población (P1204)', _fig_lewa,
        [dict(title='Psicosis', pill='E · P1204', body=[
            'Un estudio solo halló déficit facial en el TB con antecedentes de psicosis; la gestión emocional, en cambio, '
            'se conserva en el TB con o sin psicosis.']),
         dict(title='Intervención', pill='E · P1204', body=[
            'El entrenamiento en cognición e interacción social (SCIT) es factible y quizá eficaz en el TB; la oxitocina es '
            'una candidata farmacológica sin ensayos concluyentes.']),
         dict(title='Lectura', pill='I', body=[
            'La cognición social como objetivo terapéutico está en la p. %d; la cognición según la psicosis previa, en la '
            'p. %d.' % (pg_new('misk21'), pg_new('bora18'))])],
        'lewa24')


# ================================================================== Nitzburg et al. 2015, MSCEIT con y sin psicosis
def _fig_nitz(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'MCCB: puntuación T por dominio y grupo (normas del test, sin ajustar)')
    G = [('Controles (309)', NAVY), ('TB sin psicosis (37)', TEAL), ('TB con psicosis (85)', OCHRE),
         ('Espectro esquizofrénico (537)', RED)]
    rows = [('Velocidad de procesamiento', (48.63, 40.19, 38.12, 29.80)), ('Atención y vigilancia', (46.97, 39.76, 36.89, 32.13)),
            ('Memoria de trabajo', (44.82, 37.57, 37.47, 31.76)), ('Aprendizaje verbal', (42.59, 39.38, 37.76, 34.50)),
            ('Aprendizaje visual', (41.57, 34.84, 35.80, 30.31)), ('Razonamiento', (45.68, 42.22, 41.01, 37.49)),
            ('Cognición social (MSCEIT)', (49.06, 47.46, 44.08, 35.67)), ('Compuesto global', (42.68, 34.00, 31.67, 22.55))]
    lx, g0, g1 = x0 + 160, x0 + 172, x1 - 14
    X = _scale(g0, g1, 20, 52)
    top, pitch = t0 + 32, 31.0
    bot = top + pitch * (len(rows) - 1) + 14
    for t in range(20, 53, 5):
        it.append(line_top(X(t), top - 14, X(t), bot, stroke=INK if t == 50 else LINE, lw=1.0 if t == 50 else 0.5))
        ctext(it, X(t), bot + 12, str(t), 'Roboto-Regular', 8.4, GRAY)
    it.append(text(X(50) - 52, top - 18, 'media normativa 50', 'Roboto-Regular', 8.0, GRAY))
    for k, (lab, vals) in enumerate(rows):
        y = top + k * pitch
        hi = 'MSCEIT' in lab
        if hi:
            it.append(rect_top(x0, y - 12, x1, y + 12, 3, fill=INFOFILL, stroke=INFOFILL, lw=0.5))
        _rtext(it, lx, y + 3.2, lab, 'Roboto-Bold' if hi else 'Roboto-Regular', 9.0, INK)
        it.append(line_top(X(min(vals)), y, X(max(vals)), y, stroke=LINE, lw=2.0))
        for (g, col), v in zip(G, vals):
            dot(it, X(v), y, 4.6, col)
    ly = bot + 32
    lxx = x0
    for g, col in G:
        dot(it, lxx + 4, ly - 3, 4.4, col)
        it.append(text(lxx + 12, ly, g, 'Roboto-Regular', 8.6, INK))
        lxx += sw(g, 'Roboto-Regular', 8.6) + 22
    yb = para(it, x0, ly + 18, 'Con el ajuste por raza, neurocognición y fármacos, en el MSCEIT solo el espectro '
              'esquizofrénico difiere de los controles y de ambos grupos de TB (F 16,83; p < 0,001).', x1 - x0, size=9.0,
              lead=12.0, color=INK)
    return yb


def nitz15(n, part):
    _sync()
    return _lamf(
        n, part, 'Gestión emocional en el TB con y sin psicosis (2015)', TAG,
        _rel('E · P1205 (estudio transversal con la MCCB en 968 participantes, 2015)', 'lewa24', 'bora18'),
        'La gestión de las emociones del MSCEIT está conservada en el TB, con o sin psicosis, y alterada en el espectro '
        'esquizofrénico.',
        'Diseño y hallazgos (P1205)',
        [('Muestra', 'Nueva York: 537 pacientes del espectro esquizofrénico, 85 con TB con psicosis (todos TB I), 37 sin '
                     'psicosis (17 TB I y 20 TB II) y 309 controles, evaluados con la MCCB completa.'),
         ('Medida', 'Cognición social: rama de gestión emocional del MSCEIT, sin efecto techo en controles; puntuaciones z '
                    'corregidas por edad y sexo con los datos de los propios controles.'),
         ('Resultados', 'Con ajuste por raza, neurocognición y fármacos, el TB con y sin psicosis no difirió de los '
                        'controles; el espectro esquizofrénico rindió peor que todos los demás grupos.'),
         ('Covariables', 'La neurocognición y el uso de antidepresivos fueron covariables significativas. La varianza del '
                         'MSCEIT fue mayor en el TB, con una distribución unimodal.'),
         ('Estado', 'Sin diferencias en gestión emocional (E4): una sola rama del MSCEIT, grupo sin psicosis pequeño y '
                    'diseño transversal.', ESTADO['Sin diferencias'])],
        'Perfil cognitivo MCCB por grupo diagnóstico (P1205)', _fig_nitz,
        [dict(title='Disociación', pill='E · P1205', body=[
            'El TB rinde por debajo de los controles en la cognición no social y conserva la gestión emocional: el déficit '
            'social del TB no es un reflejo automático del no social.']),
         dict(title='Límite', pill='I', body=[
            'La gestión emocional es solo una faceta de la cognición social; el reconocimiento facial y la teoría de la '
            'mente sí se alteran en el TB.']),
         dict(title='Lectura', pill='I', body=[
            'Los tamaños de efecto por dominio están en la p. %d; la cognición según la psicosis previa, en la p. %d.'
            % (pg_new('lewa24'), pg_new('bora18'))])],
        'nitz15')


# ================================================================== Ruocco et al. 2014, B-SNIP
def _fig_ruoc(it, x0, t0, x1, t1):
    _head(it, x0, t0 + 2, 'Reconocimiento facial (ER-40): diferencia frente a controles en z, B ± IC 95 %')
    pro = [('Esquizofrenia (297)', -0.62, 0.09, NAVY, 1), ('Esquizoafectivo depresivo (61)', -0.72, 0.16, PURPLE, 1),
           ('Esquizoafectivo bipolar (69)', -0.39, 0.12, BLUE, 1), ('TB con psicosis (248)', -0.35, 0.12, RED, 1)]
    rel = [('de esquizofrenia (332)', -0.32, 0.11, NAVY, 1), ('de esquizoaf. depresivo (69)', -0.04, 0.15, PURPLE, 0),
           ('de esquizoaf. bipolar (154)', -0.32, 0.11, BLUE, 1), ('de TB con psicosis (286)', -0.13, 0.09, RED, 0)]
    lx, g0, g1 = x0 + 196, x0 + 206, x1 - 64
    X = _scale(g0, g1, -1.1, 0.3)
    top, pitch = t0 + 40, 19.0
    bot = top + pitch * 8 + 16
    for t in (-1.0, -0.75, -0.5, -0.25, 0, 0.25):
        it.append(line_top(X(t), top - 16, X(t), bot, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.5))
        ctext(it, X(t), bot + 12, _f(t), 'Roboto-Regular', 8.4, GRAY)
    y = top
    for ttl, rows in (('Probandos', pro), ('Familiares de primer grado', rel)):
        it.append(text(x0, y - 4, ttl, 'Roboto-Medium', 9.2, INK))
        y += 12
        for lab, b, se, col, sig in rows:
            _rtext(it, lx, y + 3.2, lab, 'Roboto-Regular', 8.8, INK)
            _whisk(it, X, y, b - 1.96 * se, b + 1.96 * se, col)
            _mark(it, X(b), y, col, sig, 4.6)
            it.append(text(X(b + 1.96 * se) + 7, y + 3.2, _f(b), 'Roboto-Medium', 8.6, INK))
            y += pitch
        y += 8
    b2 = bot + 34
    _head(it, x0, b2, 'Por emoción, en el TB con psicosis y sus familiares')
    lines = [('Ira', 'peor que los controles (B −0,24), como la esquizofrenia y el esquizoafectivo depresivo'),
             ('Neutra', 've emociones inexistentes, sobre todo tristeza; también los familiares (B −0,21)'),
             ('Alegría, miedo, tristeza', 'sin déficit: los fallos se concentran en la esquizofrenia'),
             ('Familialidad (h²)', '0,08 en familias de TB (p 0,20); solo significativa en esquizofrenia, 0,11')]
    yy = b2 + 18
    for a, c in lines:
        it.append(text(x0, yy, a, 'Roboto-Medium', 8.8, INK))
        it.append(text(x0 + 140, yy, c, 'Roboto-Regular', 8.8, GRAY))
        yy += 14
    yb = para(it, x0, yy + 6, 'Relleno: p < 0,05 en el artículo. IC calculado por el atlas a partir de B y su EE.',
              x1 - x0, size=8.6, lead=11.4, color=INK)
    return yb


def ruoc14(n, part):
    _sync()
    return _lamf(
        n, part, 'Reconocimiento facial en el TB psicótico: el estudio B-SNIP (2014)', TAG,
        _rel('E · P1206 (estudio familiar de 675 probandos psicóticos, 841 familiares y 380 controles, 2014)', 'nitz15',
             'lewa24'),
        'El déficit aumenta del TB con psicosis al esquizoafectivo y a la esquizofrenia; en el TB se limita a la ira y a '
        'las caras neutras.',
        'Diseño y hallazgos (P1206)',
        [('Muestra', 'Consorcio B-SNIP (EE. UU.): 297 probandos con esquizofrenia, 130 con trastorno esquizoafectivo, 248 '
                     'con TB con psicosis, 841 familiares de primer grado y 380 controles.'),
         ('Medida', 'ER-40 de la batería de Pensilvania: 40 caras con alegría, tristeza, ira, miedo o sin emoción; z frente '
                    'a controles y modelos jerárquicos con la familia como efecto aleatorio.'),
         ('Probandos', 'Todos reconocieron menos emociones que los controles; el TB con psicosis rindió mejor que la '
                       'esquizofrenia y que el esquizoafectivo depresivo.'),
         ('Familiares', 'Los de TB con psicosis no difirieron de los controles en conjunto, pero atribuyeron emociones a '
                        'las caras neutras; los de esquizofrenia sí tuvieron déficit global.'),
         ('Estado', 'Parcial (E4): déficit leve y selectivo en el TB psicótico, sin agregación familiar; transversal y '
                    'limitado a una prueba.', ESTADO['Parcial'])],
        'Probandos y familiares frente a controles (P1206)', _fig_ruoc,
        [dict(title='Gradiente', pill='E · P1206', body=[
            'El déficit sigue un gradiente psicótico del TB a la esquizofrenia; la ira y las caras neutras son el núcleo '
            'común, y la tristeza y el miedo, propios de la esquizofrenia.']),
         dict(title='Marcador', pill='I', body=[
            'Sin agregación familiar en el TB, el reconocimiento facial no sirve como endofenotipo del TB psicótico; el '
            'sesgo ante caras neutras merece más estudio.']),
         dict(title='Lectura', pill='I', body=[
            'La gestión emocional en el TB con y sin psicosis está en la p. %d; los tamaños de efecto por dominio, en la '
            'p. %d.' % (pg_new('nitz15'), pg_new('lewa24'))])],
        'ruoc14')


for _f2 in (misk19, lima18, panc19, misk21, lewa24, nitz15, ruoc14):
    _f2.nofix = True

PLACE = [('6', 'chan22', misk19), ('6', 'misk19', lima18), ('6', 'lima18', panc19), ('6', 'panc19', misk21),
         ('6', 'misk21', lewa24), ('6', 'lewa24', nitz15), ('6', 'nitz15', ruoc14)]
