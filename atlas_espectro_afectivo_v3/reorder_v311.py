"""Atlas clínico-geométrico del espectro afectivo — edición v3.11 (reordenación progresiva).

Uso:  python3 -I reorder_v311.py ATLAS_..._v3_10.pdf ATLAS_..._v3_11.pdf

No añade ni suprime contenido. Toma las páginas ya renderizadas de la v3.10 y reordena las de contenido
(3–131) en quince partes temáticas: del marco conceptual a la fenomenología, la mixticidad, la evaluación,
el curso, el riesgo, los moduladores, las poblaciones especiales, la biología, el tratamiento y la práctica.
La guía de lectura pasa a la p. 3. Se recalculan las remisiones internas («p. N», «pp. N–M»), los números de
página, los números de curso de las láminas y el índice; método, bibliografía y dosieres conservan su lugar."""
import re
import sys
import os

import pypdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v3 as b
import layout31 as L
import pages32 as P32
from replay import parse_pdf, register_fonts, draw_page, W, H
from layout31 import new_page, text, rect_top, line_top, sw, note, WHITE, LINE, NAVY, INK, PILLFILL, TEAL
import build_v310 as B

FOOT = 'FERNANDO JOSÉ SEGOVIA VERA  ·  MODELO DEL ATLAS  ·  27 NOV 2026'
VERSION = 'v3.11'

# ------------------------------------------------------------------ estructura (números de página de la v3.10)
GUIDE_OLD = 131
PARTS = [
    ('I', 'Marco conceptual y nosología', 'MARCO',
     [3, 22, 40, 49, 23, 52, 106, 129, 53, 54, 50, 55]),
    ('II', 'Fenomenología y perfiles', 'FENOMENOLOGÍA',
     [4, 5, 6, 7, 8, 9, 126, 46, 109, 39]),
    ('III', 'Mixticidad', 'MIXTICIDAD',
     [29, 128, 51, 103, 104, 116, 118, 105]),
    ('IV', 'Evaluación y diagnóstico diferencial', 'EVALUACIÓN',
     [125, 26, 27, 30, 124, 36, 38, 25, 48, 108]),
    ('V', 'Curso longitudinal', 'CURSO',
     [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 113, 114, 45, 117, 42, 43, 122, 44, 115, 130]),
    ('VI', 'Alto riesgo, pródromo y estadios', 'ESTADIOS',
     [107, 119, 120]),
    ('VII', 'Moduladores: fármacos, periparto, sustancias, contexto', 'MODULADORES',
     [31, 24, 34, 35, 32, 33, 37, 123, 47]),
    ('VIII', 'Poblaciones especiales', 'POBLACIONES',
     [89, 93, 90, 94, 91, 92]),
    ('IX', 'Biología: heredabilidad, genómica, neuroimagen', 'BIOLOGÍA',
     [100, 101, 121, 110, 102]),
    ('X', 'Tratamiento: principios, evidencia y guías', 'TRATAMIENTO',
     [20, 57, 56, 72, 127, 79]),
    ('XI', 'Farmacología por fase y polo', 'FASE Y POLO',
     [58, 75, 59, 60, 61, 76, 74, 62, 78]),
    ('XII', 'Farmacología clínica y seguridad', 'SEGURIDAD',
     [63, 64, 73, 65, 66, 67, 77, 68, 69, 70, 71]),
    ('XIII', 'Láminas de curso farmacológico', 'LÁMINAS FARMACOLÓGICAS',
     [80, 81, 82, 83, 84, 85, 86, 87, 88]),
    ('XIV', 'Resistencia y riesgo suicida', 'RESISTENCIA Y SUICIDIO',
     [95, 96, 97, 28, 98, 99]),
    ('XV', 'Práctica, auditoría y glosario', 'PRÁCTICA',
     [111, 21, 112, 41]),
]
ORDER = [GUIDE_OLD] + [p for part in PARTS for p in part[3]]
assert sorted(ORDER) == list(range(3, 132)), (len(ORDER), sorted(set(range(3, 132)) - set(ORDER)))
NEW = {o: 3 + k for k, o in enumerate(ORDER)}
for n in list(range(1, 3)) + list(range(132, 177)):
    NEW[n] = n
PART_OF = {}
for roman, _, _, pages in PARTS:
    for p in pages:
        PART_OF[NEW[p]] = roman
PART_RANGE = {}
for roman, _, _, pages in PARTS:
    nn = [NEW[p] for p in pages]
    assert nn == list(range(min(nn), max(nn) + 1))
    PART_RANGE[roman] = (min(nn), max(nn))

# cursos: nueva numeración en el orden de aparición
CURSO_PAGE = {1: 10, 2: 11, 3: 12, 4: 13, 5: 14, 6: 15, 7: 16, 8: 17, 9: 18, 10: 24, 11: 33, 12: 34, 13: 35, 14: 43,
              15: 62, 16: 78, 17: 81, 18: 82, 19: 83, 20: 84, 21: 85, 22: 86, 23: 87, 24: 88, 25: 93, 26: 94, 27: 97}
_seq = sorted(CURSO_PAGE, key=lambda c: NEW[CURSO_PAGE[c]])
CURSO = {old: k + 1 for k, old in enumerate(_seq)}

# rótulos de cabecera que hacían referencia a la acumulación (CORPUS, TEXTOS)
KICK = {103: 'GENEALOGÍA', 104: 'CORRELATOS', 105: 'TRATAMIENTO DE LO MIXTO', 106: 'ESPECTRO Y CARGA',
        107: 'DESCENDENCIA DE RIESGO', 108: 'ESQUIZOAFECTIVO', 109: 'FRONTERA LÍMITE', 110: 'NEUROBIOLOGÍA',
        111: 'ADHERENCIA E INSTRUMENTOS', 112: 'AUDITORÍA DEL CORPUS', 113: 'CURSO SEMANAL', 114: 'DIEZ AÑOS',
        115: 'FUNCIÓN', 116: 'SUBUMBRAL', 117: 'RECAÍDA', 118: 'DINÁMICA MIXTA', 119: 'PRÓDROMO',
        120: 'ESTADIOS MNF', 121: 'GENÓMICA', 122: 'VIRAJE', 123: 'CONSUMO', 124: 'PREDICTORES'}


# ------------------------------------------------------------------ remisiones
def expand(tok):
    if '–' in tok or '-' in tok:
        a, z = re.split('[–-]', tok)
        return list(range(int(a), int(z) + 1))
    return [int(tok)]


def compress(nums):
    nums = sorted(set(nums))
    segs, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        segs.append('%d' % nums[i] if i == j else '%d–%d' % (nums[i], nums[j]))
        i = j + 1
    return segs


def join(segs):
    if len(segs) == 1:
        return segs[0]
    return ', '.join(segs[:-1]) + ' y ' + segs[-1]


def remap_group(group):
    toks = re.split(r',\s|\sy\s', group)
    old = [n for t in toks for n in expand(t)]
    if any(n < 1 or n > 176 for n in old):
        return None
    new = [NEW[n] for n in old]
    segs = compress(new)
    single = len(new) == 1
    return ('p.' if single else 'pp.'), join(segs)


GRP = r'\d{1,3}(?:–\d{1,3})?(?:(?:,\s|\sy\s)\d{1,3}(?:–\d{1,3})?)*'
REF = re.compile(r'\b(pp?)\.\s(' + GRP + r')(?![\d.,]\d)')


def remap_text(s):
    def f(m):
        r = remap_group(m.group(2))
        if r is None:
            return m.group(0)
        return '%s %s' % r
    return REF.sub(f, s)


LOG = []


def fix_page(items, oldn):
    ts = [x for x in items if x['k'] == 'text']
    for k, x in enumerate(ts):
        s0 = x['text']
        s = s0
        # remisiones partidas entre dos líneas: «… (p.» + «24). …»
        if re.search(r'\bpp?\.$', s) and k + 1 < len(ts):
            nx = ts[k + 1]
            m = re.match(GRP, nx['text'])
            if m:
                r = remap_group(m.group(0))
                if r:
                    s = re.sub(r'\bpp?\.$', r[0], remap_text(s))
                    LOG.append((oldn, nx['text'], r[1] + nx['text'][m.end():]))
                    nx['text'] = r[1] + nx['text'][m.end():]
                    nx['_split'] = True
                    x['text'] = s
                    continue
        if x.get('_split'):
            s = s[:0] + s  # ya tratado al inicio; se remapea el resto de la línea
            m = re.match(GRP, s)
            s = s[:m.end()] + remap_text(s[m.end():]) if m else remap_text(s)
        else:
            s = remap_text(s)
        if s != s0:
            LOG.append((oldn, s0, s))
            x.setdefault('_orig', s0)
            x['text'] = s


def fix_pills(items):
    """Ensancha las píldoras cuyo texto de remisión ha cambiado de longitud (mismo centro)."""
    for x in items:
        if x['k'] != 'text' or '_orig' not in x:
            continue
        w0 = sw(x['_orig'], x['font'], x['size'])
        w1 = sw(x['text'], x['font'], x['size'])
        for pth in items:
            if pth['k'] != 'path' or pth['fill'] is None or pth['stroke'] is not None:
                continue
            if max(abs(a - c) for a, c in zip(pth['fill'], PILLFILL)) > 0.01:
                continue
            xs = [o[k] for o in pth['ops'] for k in range(1, len(o), 2)]
            ys = [o[k] for o in pth['ops'] for k in range(2, len(o), 2)]
            if not xs:
                continue
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            if not (x0 <= x['x'] + 1 <= x1 and y0 <= x['y'] + 2 <= y1 and y1 - y0 < 30):
                continue
            cx = (x0 + x1) / 2
            centred = abs(x['x'] - (cx - w0 / 2)) < 2
            nw = (x1 - x0) + (w1 - w0)
            pth['ops'] = b.rrect_ops(cx - nw / 2, y0, cx + nw / 2, y1, min(10, (y1 - y0) / 2))
            x['x'] = cx - w1 / 2 if centred else cx - nw / 2 + (x['x'] - x0)
            LOG.append((-1, 'píldora', '%s (%.0f→%.0f)' % (x['text'], x1 - x0, nw)))
            break


def curso_fix(items, oldn):
    for x in items:
        if x['k'] != 'text':
            continue
        s = x['text']
        s = re.sub(r'^Curso (\d\d)( · |$)', lambda m: 'Curso %02d%s' % (CURSO[int(m.group(1))], m.group(2)), s)
        s = re.sub(r'\b([Ll]ámina) (\d\d)\b', lambda m: '%s %02d' % (m.group(1), CURSO[int(m.group(2))]), s)
        s = s.replace('las láminas 15–24 (depresión', 'las láminas %02d–%02d (depresión' % (CURSO[15], CURSO[24]))
        s = s.replace('Las láminas 10–18 dibujan', 'Las láminas 01–09 dibujan')
        s = s.replace('como las láminas 01–13 (P06)', 'como las láminas del atlas (P06)')
        if s != x['text']:
            LOG.append((oldn, x['text'], s))
            x['text'] = s


# ------------------------------------------------------------------ guía (p. 3)
def P(*olds):
    """Remisión en numeración nueva a partir de páginas de la v3.10."""
    new = [NEW[o] for o in olds]
    return ('p. ' if len(new) == 1 else 'pp. ') + ', '.join(compress(new))


def R(roman):
    a, z = PART_RANGE[roman]
    return 'pp. %d–%d' % (a, z)


def guide(n):
    it = new_page('Guía de lectura de un caso', 'GUÍA DE LECTURA',
                  'I · orden de lectura del atlas por partes; no es un algoritmo diagnóstico ni sustituye la entrevista', n)
    P32.subtitle(it, 'Veinte preguntas, en el orden de las quince partes del atlas (índice en la p. 2), con las páginas donde se desarrollan.')
    qs = [
        ('¿Con qué criterios formales y qué modelo nosológico se lee el caso?', [P(3), P(22), P(49, 23, 52), P(53, 54, 50, 55)]),
        ('¿Qué perfil fenomenológico presenta y cómo vive el tiempo, el cuerpo y a los otros?', [P(4, 5, 6), P(7, 8, 9), P(126, 46)]),
        ('¿Hay síntomas contrapolares concurrentes, y según qué definición?', [P(29, 128), P(51), P(103, 104)]),
        ('¿En qué dominios se ha caracterizado al paciente y qué instrumentos ayudan?', [P(125), P(26, 27), P(30, 124)]),
        ('¿Qué diferenciales y comorbilidades quedan abiertas? ¿Hay psicosis?', [P(36, 38), P(25, 48, 108), P(109, 39)]),
        ('¿Hubo alguna vez hipomanía o manía observadas, y con qué calidad de observación?', [P(3), P(5), P(19), P(34)]),
        ('¿Qué polaridad y qué frecuencia de episodios hay? ¿Cuatro o más en 12 meses?', [P(10, 11, 12, 13, 14, 15, 16, 17, 18), P(16), P(45)]),
        ('¿Qué curso semanal y qué riesgo de recaída cabe esperar?', [P(113, 114), P(117)]),
        ('¿Qué precedió a cada episodio? ¿Cambió primero el sueño? ¿Qué residuo queda?', [P(42, 43), P(122), P(44, 115)]),
        ('¿Hay descendencia de riesgo, pródromo o estadio definido?', [R('VI')]),
        ('¿Hubo exposición a antidepresivos, otros fármacos o sustancias? ¿Con qué cronología?', [P(31, 24, 34, 35), P(37, 123)]),
        ('¿Existe relación con el embarazo o el posparto? ¿Qué estresores de contexto pesan?', [P(32, 33), P(47)]),
        ('¿Qué edad o estado especial modifica la lectura?', [R('VIII')]),
        ('¿Qué base familiar y biológica conviene conocer?', [R('IX')]),
        ('¿Qué principios, autorizaciones y guías orientan el tratamiento?', [P(20), P(57, 56), P(72, 127, 79)]),
        ('¿Qué fármaco, para qué fase y polo?', [R('XI')]),
        ('¿Con qué mecanismo, interacciones y vigilancia?', [R('XII')]),
        ('¿Qué ilustran las láminas de curso farmacológico?', [R('XIII')]),
        ('¿Hay resistencia? ¿Cómo se evalúa el riesgo suicida en todas las fases?', [P(95, 96, 97), P(28), P(98, 99)]),
        ('¿Qué incertidumbre persiste, qué se reevaluará y qué dice la auditoría de fuentes?', [P(9), P(19), P(111), P(21, 112)]),
    ]
    top = 130.0
    h, gap = 25.6, 1.4
    for k, (q, dest) in enumerate(qs):
        it.append(rect_top(50, top, 1141, top + h, 8, fill=WHITE, stroke=LINE, lw=1.0))
        it.append(rect_top(62, top + h / 2 - 13, 88, top + h / 2 + 13, 13, fill=NAVY))
        num = str(k + 1)
        it.append(text(75 - sw(num, 'Roboto-Bold', 12) / 2, top + h / 2 + 4.5, num, 'Roboto-Bold', 12, WHITE))
        it.append(text(104, top + h / 2 + 5, q, 'Roboto-Medium', 13.5, INK))
        x = 1128.0
        for d in reversed(dest):
            wd = sw(d, 'Roboto-Medium', 10.5) + 20
            x -= wd
            it.append(rect_top(x, top + h / 2 - 11, x + wd, top + h / 2 + 11, 10, fill=PILLFILL))
            it.append(text(x + 10, top + h / 2 + 4, d, 'Roboto-Medium', 10.5, TEAL))
            x -= 8
        assert x > 104 + sw(q, 'Roboto-Medium', 13.5) + 12, ('guía solapa', k, q)
        top += h + gap
    note(it, 50, top + 4, 1141, 'I · Qué es y qué no es esta guía',
         ['Ordena la lectura del atlas. No es un algoritmo diagnóstico: las atribuciones se establecen con entrevista, duración, '
          'deterioro, exclusiones y contexto (%s).' % P(3)], where='guía')
    return it


# ------------------------------------------------------------------ construcción
def build(src, out):
    register_fonts()
    L.FOOT = FOOT
    pdfmetrics.registerFont(TTFont('DejaVuSans', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
    old = {i + 1: it for i, it in enumerate(parse_pdf(src))}
    assert len(old) == 176
    links = {}
    rd = pypdf.PdfReader(src)
    for i, pg in enumerate(rd.pages):
        for a in pg.get('/Annots') or []:
            a = a.get_object()
            links.setdefault(i + 1, []).append(([float(v) for v in a['/Rect']], str(a['/A']['/URI'])))
    assert all(n >= 132 for n in links)

    pages = {}
    for o, items in old.items():
        if o == GUIDE_OLD:
            continue
        n = NEW[o]
        texts = [x for x in items if x['k'] == 'text']
        # pie y número de página
        for x in texts:
            if abs(x['y'] - 28.0) < 0.6 and x['font'] == 'Roboto-Bold' and x['text'].isdigit():
                x['text'] = '%02d' % n
                x['x'] = 1143 - sw(x['text'], 'Roboto-Bold', 10)
        if 3 <= o <= 131:
            # rótulo de cabecera: parte + tema
            kk = [x for x in texts if abs(x['y'] - 810.0) < 0.6 and x['font'] == 'Roboto-Medium' and x['size'] == 10.0]
            assert len(kk) == 1, (o, kk)
            kick = KICK.get(o, kk[0]['text'])
            kk[0]['text'] = 'PARTE %s  ·  %s' % (PART_OF[n], kick)
            kk[0]['x'] = 1143 - sw(kk[0]['text'], 'Roboto-Medium', 10)
            assert kk[0]['x'] > 260, (o, kk[0]['text'])
            curso_fix(items, o)
            # pies «Ampliación:» → «Véase también:»
            for x in texts:
                if x['text'].startswith('Ampliación:'):
                    x['text'] = 'Véase también:' + x['text'][len('Ampliación:'):]
            fix_page(items, o)
            fix_pills(items)
        pages[n] = items

    # rótulos que aludían a la ampliación como bloque
    for o, a, z in [(55, 'I · Cómo usar esta ampliación', 'I · Cómo usar este mapa'),
                    (125, 'nuevo en esta ampliación', 'incorporado en la v3.10')]:
        hit = [x for x in pages[NEW[o]] if x['k'] == 'text' and x['text'] == a]
        assert len(hit) == 1, (o, a)
        hit[0]['text'] = z

    # líneas que desbordaban su tarjeta tras recalcular las remisiones
    for o, a, z in [(55, 'Las pp. 7, 9, 12–14 y 28 no cambian', 'Estas páginas no cambian'),
                    (76, 'comedicación (pp. 106–107 y 109).', 'comedicación (parte XII).')]:
        hit = [x for x in pages[NEW[o]] if x['k'] == 'text' and a in x['text']]
        assert len(hit) == 1, (o, a)
        hit[0]['text'] = hit[0]['text'].replace(a, z)

    # portada
    b.replace_text(pages[1], 'Modelo del atlas · edición revisada y ampliada v3.10 · 27 noviembre 2026',
                   'Modelo del atlas · edición revisada, ampliada y reordenada v3.11 · 27 noviembre 2026')

    # p. 20 (moduladores, antigua) — remisión global por partes
    pg = pages[NEW[20]]
    k = [i for i, x in enumerate(pg) if x['k'] == 'text' and x['text'].startswith('Véase también:')]
    assert len(k) == 1
    pg[k[0]]['text'] = ('Véase también: moduladores (parte VII, %s) · poblaciones especiales (parte VIII, %s) · farmacología por fase, seguridad y '
                        'láminas (partes XI–XIII, pp. %d–%d) · resistencia y suicidio (parte XIV, %s).'
                        % (R('VII'), R('VIII'), PART_RANGE['XI'][0], PART_RANGE['XIII'][1], R('XIV')))
    assert sw(pg[k[0]]['text'], 'Roboto-Medium', 10) < 1090, sw(pg[k[0]]['text'], 'Roboto-Medium', 10)

    # p. 79 antigua (mapa de preguntas farmacológicas): cabecera sin «Ampliaciones»
    pg = pages[NEW[79]]
    for x in pg:
        if x['k'] == 'text' and 'integra las Ampliaciones IV–VI' in x['text']:
            x['text'] = x['text'].replace('integra las Ampliaciones IV–VI', 'integra la nosología (parte I) y la farmacología (partes X–XII)')
            assert sw(x['text'], 'Roboto-Medium', 9) < 1095

    # guía en la p. 3
    pages[3] = guide(3)

    # índice (p. 2)
    it2 = pages[2]
    drop = [k for k, x in enumerate(it2)
            if (x['k'] == 'text' and 340 < H - x['y'] < 760 and x['size'] in (15.0, 16.0))
            or (x['k'] == 'path' and x['lw'] == 0.7)]
    assert len(drop) == 16 * 3, len(drop)
    for k in sorted(drop, reverse=True):
        del it2[k]
    for x in it2:
        if x['k'] == 'text' and x['text'] == 'RECORRIDO EDITORIAL':
            x['text'] = 'ESTRUCTURA PROGRESIVA EN QUINCE PARTES'
    DESC = {
        'I': 'criterios, precisiones, historia, categorías y dimensiones, espectro, HiTOP, RDoC, ACE',
        'II': 'matriz de 24 perfiles, proyecciones, perfiles tipo, fenomenología, vivencia, temperamento',
        'III': 'definiciones, modelo ACE, genealogía, correlatos, subumbral, dinámica, tratamiento',
        'IV': 'dieciséis dominios, cribado, escalas, marcadores, causas médicas, diferencial, psicosis',
        'V': 'láminas 01–10, transiciones, curso semanal y a diez años, recaída, pródromo, residuo, carga',
        'VI': 'descendencia de alto riesgo, pródromo dimensional, estadiaje MNF',
        'VII': 'antidepresivos y viraje, láminas 11–14, periparto, sustancias y chemsex, minorías',
        'VIII': 'infancia, edad avanzada, embarazo y lactancia, comorbilidad médica; láminas 15–16',
        'IX': 'heredabilidad, genómica multiancestral, neuroimagen, biomarcadores',
        'X': 'moduladores no prescriptivos, lectura de la evidencia, autorizaciones, guías, RANZCP',
        'XI': 'manía, depresión, mantenimiento, índice de polaridad, NNT; láminas 17–18',
        'XII': 'mecanismos, PK/PD, titulación, interacciones, monitorización, reproducción, fichas',
        'XIII': 'índice de miniaturas y láminas 19–26',
        'XIV': 'resistencia, clozapina (lámina 27), riesgo suicida, litio, plan de seguridad',
        'XV': 'adherencia e instrumentos, auditoría de originales y del corpus, glosario',
    }
    rows = [('03', 'Guía de lectura: veinte preguntas y sus páginas', None)]
    for roman, title, _, _ in PARTS:
        a, z = PART_RANGE[roman]
        rows.append(('%02d–%02d' % (a, z) if z > a else '%02d' % a, '%s · %s' % (roman, title), DESC[roman]))
    rows.append(('132–176', 'Método, fuentes normativas, bibliografía verificada y dosieres', None))
    assert len(rows) == 17
    for n, (num, ttl, desc) in enumerate(rows):
        bs = 356.0 + 24.6 * n
        it2.append(text(54.0, bs, num, 'Roboto-Bold', 16, b.TEAL))
        it2.append(text(160.0, bs, ttl, 'Roboto-Medium', 15, b.NAVY))
        if desc:
            x0 = 160.0 + sw(ttl, 'Roboto-Medium', 15) + 12
            it2.append(text(x0, bs, desc, 'Roboto-Regular', 11.5, b.GRAY))
            assert x0 + sw(desc, 'Roboto-Regular', 11.5) < 1138, (roman, desc)
        it2.append(line_top(51.0, bs + 8.0, 1140.0, bs + 8.0, stroke=b.LINE, lw=0.7))

    # método (p. 132): procedencia de las cifras, ya sin rangos de páginas acumulativos
    TXT = [NEW[o] for o in range(113, 131)] + [NEW[103], NEW[104], NEW[105]]
    m = pages[132]
    i = b.find_text(m, 'Cifras P## de las pp. 26–112', startswith=True)
    m[i]['text'] = ('Cifras P##: resúmenes de PubMed; las páginas basadas en textos completos (21 y 27 nov 2026) se enumeran en la p. %d. '
                    'Cifras D##: dosieres D01–D13 (pp. %d–%d).' % (B.DOSS0 - 1, B.DOSS0, B.TOTAL))
    assert sw(m[i]['text'], 'Roboto-Regular', 12) < 1060, sw(m[i]['text'], 'Roboto-Regular', 12)

    # bibliografía (último pliego) y dosieres: nota de cierre con remisiones nuevas
    textos = ', '.join(compress([NEW[o] for o in range(113, 131)]))
    pharm = ', '.join(compress([NEW[o] for o in range(56, 72)]))
    nnt = ', '.join(compress([NEW[74], NEW[75]]))
    LASTBIB = B.DOSS0 - 1
    rest = B.REFS[2:] + B.REFS32 + B.REFS33 + B.REFS34 + B.REFS37 + B.REFS38 + B.REFS39 + B.REFS40
    chunks = [rest[k:k + 5] for k in range(0, len(rest), 5)]
    assert B.NEWBIB0 + len(chunks) - 1 == LASTBIB
    tag_src = next(x['text'] for x in old[133] if x['k'] == 'text' and x['text'].startswith('F criterio formal'))
    lk = {}
    itb = new_page('Bibliografía verificada · %d' % (5 + len(chunks) - 1), 'P = PUBLICACIÓN / N = FUENTE NORMATIVA', tag_src, LASTBIB)
    for k, r in enumerate(chunks[-1]):
        B.bib_card(itb, lk, LASTBIB, k, r)
    assert len(chunks[-1]) < 5
    top = 121.0 + 124.0 * len(chunks[-1]) + 8
    note(itb, 51, top, 1141, 'Alcance de la verificación ampliada (3, 13, 15, 18–21 y 27-nov-2026)',
         ['Se leyeron en PubMed los metadatos y resúmenes de P19–P200. Las cifras que citan P## proceden de esos resúmenes, salvo en las páginas '
          'basadas en los textos completos aportados por el autor (pp. %s; L01 es un libro sin registro en PubMed). P25 (Hamilton, 1960) no tiene resumen disponible y P33 es un editorial; P53, '
          'P64, P66, P75–P77, P81 y P82 son trabajos teóricos o propuestas; P85 está financiado por un fabricante; P111 es transversal; P132, P140, P150, P154 y P158 carecen de resumen. Las cifras marcadas D## proceden de los dosieres (pp. %d–%d); los NNT de las pp. %s son cálculos brutos del atlas. Las afirmaciones DSM-5-TR de la %s siguen sujetas al cotejo con N4.'
          % (textos, B.DOSS0, B.TOTAL, nnt, P(22))], kind='info', where='bibcierre')
    itb.append(text(51, 777, B.BIB_FOOT, 'Roboto-Medium', 10, b.GRAY))
    pages[LASTBIB] = itb
    assert len(lk.get(LASTBIB, [])) == len(links.get(LASTBIB, [])), (lk, links.get(LASTBIB))
    links[LASTBIB] = lk.get(LASTBIB, [])

    dch = [B.DOSSIERS[k:k + 5] for k in range(0, len(B.DOSSIERS), 5)]
    itd = new_page('Dosieres monográficos · %d' % len(dch), 'D = DOSIER DEL ATLAS GLÍFICO', tag_src, B.TOTAL)
    for k, (did, drug, nl, title) in enumerate(dch[-1]):
        t0 = 121.0 + 124.0 * k
        itd.append(rect_top(51, t0, 1141, t0 + 111, 8, fill=b.WHITE, stroke=b.LINE, lw=1.0))
        itd.append(text(67, t0 + 26, did, 'Roboto-Bold', 14, b.NAVY))
        itd.append(text(139, t0 + 25, drug, 'Roboto-Medium', 13, b.INK))
        itd.append(text(139, t0 + 48, title + '.', 'Roboto-Regular', 10.5, b.GRAY))
        itd.append(text(139, t0 + 96, 'Atlas Glífico · monoterapias bipolares · v1.0 · noviembre 2026 · %d láminas · fuente aportada por el autor'
                        % nl, 'Roboto-Regular', 10, b.TEAL))
    t0 = 121.0 + 124.0 * len(dch[-1]) + 8
    note(itd, 51, t0, 1141, 'Cómo se citan los dosieres',
         ['Las páginas de farmacología (pp. %s) citan cada dato como D## seguido, entre corchetes, del código de fuente primaria del dosier (R ficha '
          'técnica CIMA/FDA, G guía, T/L ensayo, E síntesis, P farmacología, S seguridad). Las fuentes primarias de los dosieres no se '
          'han verificado de nuevo en esta edición, salvo las síntesis transversales P83–P91. Varias curvas de los dosieres son '
          'redibujos aproximados de figuras publicadas, como indican sus propias láminas.' % pharm], kind='info', where='dosscierre')
    itd.append(text(51, 777, 'Dosieres monográficos aportados por el autor del atlas (10–18 nov 2026). No son publicaciones indexadas; '
                    'su contenido se cita con su código interno.', 'Roboto-Medium', 10, b.GRAY))
    pages[B.TOTAL] = itd

    assert sorted(pages) == list(range(1, 177))
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle('Atlas clínico-geométrico del espectro afectivo | Fernando José Segovia Vera')
    c.setAuthor('Fernando José Segovia Vera')
    c.setSubject('Edición revisada, ampliada y reordenada v3.11 · 27 noviembre 2026')
    for n in range(1, 177):
        draw_page(c, pages[n])
        for rect, uri in links.get(n, []):
            c.linkURL(uri, tuple(rect), relative=0, thickness=0)
        c.showPage()
    c.save()
    for w in L.WARN:
        print('AVISO:', w)
    with open(out + '.log.tsv', 'w') as f:
        for o, a, z in LOG:
            f.write('%d\t%d\t%s\t%s\n' % (o, NEW.get(o, -1), a, z))


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
