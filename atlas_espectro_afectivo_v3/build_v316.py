"""Atlas clínico-geométrico del espectro afectivo — edición v3.16 (v3.15.1 + dos láminas del cap. 4 de Goodwin y Jamison 2007, pages47/refs47).

v3.15.1: v3.15 + los dos pliegos de la monografía prototipo de asenapina, pages45/refs45.

v3.15: v3.14 + siete láminas de los artículos añadidos a la
carpeta «Bipolaridad y otras güías» el 28 y el 29-nov-2026: polaridad predominante, mixtos graves, funcionamiento y residuo,
patología dual, marcadores, guía BAP 2016 y consenso sobre el litio).

Uso:  python3 -I build_v316.py ATLAS_..._v3_11.pdf ATLAS_..._v3_16.pdf

Igual que build_v314, con pages44 (láminas nuevas, numeración de la v3.11) y refs44 (P287–P308).
"""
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
from replay import parse_pdf, register_fonts, draw_page, W, H
from layout31 import new_page, text, rect_top, line_top, sw, note
import build_v310 as B
import reorder_v311 as R
import pages45 as P45
import pages47 as P41
from refs41 import REFS41
from refs42 import REFS42
from refs43 import REFS43
from refs44 import REFS44
from refs45 import REFS45
from refs47 import REFS47
import annex313 as AX
AX.VERSION = 'v3.16'

FOOT = 'FERNANDO JOSÉ SEGOVIA VERA  ·  MODELO DEL ATLAS  ·  30 NOV 2026'
ROMANS = [p[0] for p in R.PARTS]

# ------------------------------------------------------------------ nueva secuencia
ins = {}
for after, fn in P41.INSERT:
    ins.setdefault(after, []).append(fn)
SEQ = []                                   # ('old', n) | ('new', fn, after)
for o in range(1, 132):
    SEQ.append(('old', o))
    for fn in ins.get(o, []):
        SEQ.append(('new', fn, o))
K = len(P41.INSERT)
LAST = 131 + K
F = {}
for i, s in enumerate(SEQ):
    if s[0] == 'old':
        F[s[1]] = i + 1
METHOD = 132 + K
BIB0 = METHOD + 1                          # cuatro pliegos antiguos (P01–P20)
NEWBIB0 = BIB0 + 4
REST = B.REFS[2:] + B.REFS32 + B.REFS33 + B.REFS34 + B.REFS37 + B.REFS38 + B.REFS39 + B.REFS40 + REFS41 + REFS42 + REFS43 + REFS44 + REFS45 + REFS47
NCH = len(REST) // 5 + 1 + (1 if len(REST) % 5 >= 4 else 0)   # el último pliego deja sitio a la nota de cierre (máx. 3 fichas)
DOSS0 = NEWBIB0 + NCH
TOTAL = DOSS0 + (len(B.DOSSIERS) + 4) // 5 - 1
AX0 = TOTAL + 1
AXSEQ, AXR = AX.layout(AX0, B.DOSSIERS)
GRAND = AX0 + len(AXSEQ) - 1
DRE = re.compile(r'\bD(0[1-9]|1[0-3])\b')
for o in range(132, 174):
    F[o] = o + K
for o in range(174, 177):
    F[o] = DOSS0 + (o - 174)

GRP = R.GRP


def remap_group(group):
    toks = re.split(r',\s|\sy\s', group)
    old = [n for t in toks for n in R.expand(t)]
    if any(n < 1 or n > 176 for n in old):
        return None
    new = [F[n] for n in old]
    return ('p.' if len(new) == 1 else 'pp.'), R.join(R.compress(new))


def remap_text(s):
    def f(m):
        r = remap_group(m.group(2))
        return m.group(0) if r is None else '%s %s' % r
    return R.REF.sub(f, s)


LOG = []
INTERNAL = {}

_bib_card = B.bib_card


def _bib_card_sin_doi(items, links, pageno, k, ref):
    """Ficha bibliográfica con PMID y sin DOI (P214): «PMID … | sin DOI en PubMed» en lugar de «DOI  | PMID …»."""
    n0 = len(items)
    _bib_card(items, links, pageno, k, ref)
    if not ref[4] and ref[5]:
        hit = [x for x in items[n0:] if x['k'] == 'text' and x['text'] == 'DOI   |  PMID %s' % ref[5]]
        assert len(hit) == 1
        hit[0]['text'] = 'PMID %s  |  sin DOI en PubMed' % ref[5]


B.bib_card = _bib_card_sin_doi


def fix_page(items, tag):
    ts = [x for x in items if x['k'] == 'text']
    for k, x in enumerate(ts):
        s0 = x['text']
        if x.get('_split'):
            m = re.match(GRP, s0)
            s = s0[:m.end()] + remap_text(s0[m.end():]) if m else remap_text(s0)
        elif re.search(r'\bpp?\.$', s0) and k + 1 < len(ts) and re.match(GRP, ts[k + 1]['text']):
            nx = ts[k + 1]
            m = re.match(GRP, nx['text'])
            r = remap_group(m.group(0))
            s = remap_text(s0)
            if r:
                s = re.sub(r'\bpp?\.$', r[0], s)
                nt = r[1] + nx['text'][m.end():]
                if nt != nx['text']:
                    nx.setdefault('_orig', nx['text'])
                    LOG.append((tag, nx['text'], nt))
                    nx['text'] = nt
                nx['_split'] = True
        else:
            s = remap_text(s0)
        if s != s0:
            LOG.append((tag, s0, s))
            x.setdefault('_orig', s0)
            x['text'] = s


# Remisiones partidas entre dos líneas cuyo segundo número no pudo remapearse (auditoría del 29-11-2026).
# La lámina «curso inducido» (antigua p. 77 de la v3.15.1) decía «pp. 24 y 31» en la numeración v3.8: exposición (p. 90 de la
# v3.15.1) y antidepresivos (p. 85 de la v3.15.1). Se recalcula con la numeración final, sea cual sea el número de láminas nuevas.
def _old_of_151(p151):
    d = {}
    for after, fn in P45.INSERT:
        d.setdefault(after, []).append(fn)
    k = 0
    for o in range(1, 132):
        k += 1
        if k == p151:
            return o
        k += len(d.get(o, []))
    raise KeyError(p151)


def fix_stale(items, n):
    a = [x for x in items if x['k'] == 'text' and x['text'].startswith('Aporta mecanismos posibles para el curso inducido (p')]
    z = [x for x in items if x['k'] == 'text' and re.match(r'^\d+\) y los pródromos de sueño \(pp\. [\d–]+\)\. En un estudio$', x['text'])]
    if not a and not z:
        return
    assert len(a) == 1 and len(z) == 1, n
    for x, new in ((a[0], 'Aporta mecanismos posibles para el curso inducido (pp. %d y' % F[_old_of_151(85)]),
                   (z[0], re.sub(r'^\d+', str(F[_old_of_151(90)]), z[0]['text']))):
        LOG.append((n, x['text'], new))
        x['text'] = new


def build(src, out):
    register_fonts()
    L.FOOT = FOOT
    pdfmetrics.registerFont(TTFont('DejaVuSans', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
    old = {i + 1: it for i, it in enumerate(parse_pdf(src))}
    assert len(old) == 176
    links_old = {}
    rd = pypdf.PdfReader(src)
    for i, pg in enumerate(rd.pages):
        for a in pg.get('/Annots') or []:
            a = a.get_object()
            links_old.setdefault(i + 1, []).append(([float(v) for v in a['/Rect']], str(a['/A']['/URI'])))

    # parte de cada página v3.11 (por su cabecera)
    part_of_old = {}
    for o in range(4, 132):
        k = [x['text'] for x in old[o] if x['k'] == 'text' and abs(x['y'] - 810.0) < 0.6 and x['font'] == 'Roboto-Medium']
        m = re.match(r'PARTE ([IVX]+)  ·', k[0])
        part_of_old[o] = m.group(1)

    pages, links = {}, {}
    for i, s in enumerate(SEQ):
        n = i + 1
        if s[0] == 'old':
            o = s[1]
            if o == 3:
                continue
            items = old[o]
            if 4 <= o <= 131:
                fix_page(items, n)
                R.fix_pills(items)
                fix_stale(items, n)
            pages[n] = items
        else:
            fn, after = s[1], s[2]
            items = fn(n, part_of_old[after])
            fix_page(items, n)
            pages[n] = items
    for o in range(132, 177):
        if o <= 136:
            pages[F[o]] = old[o]
            links[F[o]] = links_old.get(o, [])
            if o == 132:
                fix_page(old[o], F[o])
    # pies y números de página
    for n, items in pages.items():
        for x in items:
            if x['k'] != 'text':
                continue
            if x['text'].startswith('FERNANDO JOSÉ SEGOVIA VERA'):
                x['text'] = FOOT
            if abs(x['y'] - 28.0) < 0.6 and x['font'] == 'Roboto-Bold' and x['text'].isdigit():
                x['text'] = '%02d' % n
                x['x'] = 1143 - sw(x['text'], 'Roboto-Bold', 10)

    # rangos de las partes
    PR = {}
    for i, s in enumerate(SEQ):
        n = i + 1
        o = s[1] if s[0] == 'old' else s[2]
        if 4 <= o <= 131:
            p = part_of_old[o]
            a, z = PR.get(p, (n, n))
            PR[p] = (min(a, n), max(z, n))
    assert sorted(PR, key=ROMANS.index) == ROMANS
    # composición de la numeración v3.10 → v3.12 para la guía
    R.NEW = {o10: F[n11] for o10, n11 in R.NEW.items()}
    R.PART_RANGE = PR

    # portada
    b.replace_text(pages[1], 'Modelo del atlas · edición revisada, ampliada y reordenada v3.11 · 27 noviembre 2026',
                   'Modelo del atlas · edición revisada, ampliada y reordenada v3.16 · 30 noviembre 2026')

    # pie de remisión por partes (antigua p. 20)
    hit = [x for n in pages for x in pages[n] if x['k'] == 'text' and x['text'].startswith('Véase también: moduladores (parte VII')]
    assert len(hit) == 1
    hit[0]['text'] = ('Véase también: moduladores (parte VII, %s) · poblaciones especiales (parte VIII, %s) · farmacología por fase, seguridad y '
                      'láminas (partes XI–XIII, pp. %d–%d) · resistencia y suicidio (parte XIV, %s).'
                      % (R.R('VII'), R.R('VIII'), PR['XI'][0], PR['XIII'][1], R.R('XIV')))
    assert sw(hit[0]['text'], 'Roboto-Medium', 10) < 1090

    # RANZCP frente a CANMAT: la lista de primera línea es la de 2018 (2023 añade cariprazina, p. de jerarquía)
    pg = pages[F[91]]
    t1 = [x for x in pg if x['k'] == 'text' and x['text'] == 'En CANMAT, litio, lamotrigina, quetiapina y lurasidona comparten la']
    t2 = [x for x in pg if x['k'] == 'text' and x['text'].startswith('primera línea de la depresión bipolar I (p. ') and x['text'].endswith('la RANZCP los ordena')]
    assert len(t1) == 1 and len(t2) == 1
    t1[0]['text'] = 'CANMAT 2018: litio, lamotrigina, quetiapina y lurasidona comparten'
    t2[0]['text'] = t2[0]['text'].replace('primera línea de la depresión bipolar I', 'la primera línea en depresión bipolar I')

    # guía (p. 3)
    pages[3] = R.guide(3)

    # índice (p. 2)
    it2 = pages[2]
    drop = [k for k, x in enumerate(it2)
            if (x['k'] == 'text' and 340 < H - x['y'] < 760 and x['size'] in (11.5, 15.0, 16.0))
            or (x['k'] == 'path' and x['lw'] == 0.7)]
    assert len(drop) == 17 * 3 + 15, len(drop)
    for k in sorted(drop, reverse=True):
        del it2[k]
    DESC = {
        'I': 'criterios, historia, categorías y dimensiones, espectro, tipos 0–VI, HiTOP, RDoC, ACE, modelos',
        'II': 'matriz de 24 perfiles, proyecciones, fenomenología, bipolos, vivencia, temperamento',
        'III': 'definiciones, modelo ACE, genealogía, correlatos, umbral, subumbral, dinámica, tratamiento',
        'IV': 'dieciséis dominios, cribado, marcadores, infradiagnóstico, causas médicas, diferencial',
        'V': 'láminas 01–10, curso semanal, polaridad y primer episodio, recaída, pródromo, residuo',
        'VI': 'descendencia de alto riesgo, pródromo dimensional, estadiaje MNF',
        'VII': 'antidepresivos, ciclación y viraje, láminas 11–14, periparto, sustancias, minorías',
        'VIII': 'infancia, edad avanzada, embarazo y lactancia, comorbilidad médica; láminas 15–16',
        'IX': 'heredabilidad, genómica multiancestral, neuroimagen, microbiota, biomarcadores',
        'X': 'capa no prescriptiva, psicoterapias, evidencia, guías, jerarquías, poblaciones',
        'XI': 'manía, depresión, mantenimiento, índice de polaridad, NNT; láminas 17–18',
        'XII': 'mecanismos, PK/PD, titulación, interacciones, monitorización, viraje, fichas',
        'XIII': 'índice de miniaturas y láminas 19–26',
        'XIV': 'resistencia, clozapina (lámina 27), riesgo suicida, fase y letalidad, litio',
        'XV': 'adherencia e instrumentos, auditoría de originales y del corpus, glosario, lecturas',
    }
    rows = [('03', 'Guía de lectura: veinte preguntas y sus páginas', None)]
    for roman, title, _, _ in R.PARTS:
        a, z = PR[roman]
        rows.append(('%02d–%02d' % (a, z), '%s · %s' % (roman, title), DESC[roman]))
    rows.append(('%d–%d' % (METHOD, TOTAL), 'Método, fuentes normativas, bibliografía verificada y catálogo de dosieres', None))
    rows.append(('%d–%d' % (AX0, GRAND), 'Anexo · Fichas técnicas', 'trece monoterapias bipolares del Atlas Glífico, con su maquetación y una portada por ficha'))
    hd = [x for x in it2 if x['k'] == 'text' and x['text'] == 'ESTRUCTURA PROGRESIVA EN QUINCE PARTES']
    assert len(hd) == 1
    hd[0]['text'] = 'ESTRUCTURA PROGRESIVA EN QUINCE PARTES Y UN ANEXO'
    for k, (num, ttl, desc) in enumerate(rows):
        bs = 356.0 + 23.3 * k
        it2.append(text(54.0, bs, num, 'Roboto-Bold', 16, b.TEAL))
        it2.append(text(160.0, bs, ttl, 'Roboto-Medium', 15, b.NAVY))
        if desc:
            x0 = 160.0 + sw(ttl, 'Roboto-Medium', 15) + 12
            it2.append(text(x0, bs, desc, 'Roboto-Regular', 11.5, b.GRAY))
            assert x0 + sw(desc, 'Roboto-Regular', 11.5) < 1138, (ttl, desc)
        it2.append(line_top(51.0, bs + 8.0, 1140.0, bs + 8.0, stroke=b.LINE, lw=0.7))

    # método
    m = pages[METHOD]
    i = b.find_text(m, 'CORTE: 27 NOVIEMBRE 2026')
    m[i]['text'] = 'CORTE: 30 NOVIEMBRE 2026'
    m[i]['x'] = 1143 - sw(m[i]['text'], 'Roboto-Medium', 10)
    i = b.find_text(m, 'Se verificaron metadatos', startswith=True)
    m[i]['text'] = m[i]['text'].replace('200 artículos', '307 artículos')
    i = b.find_text(m, 'Cifras P##', startswith=True)
    m[i]['text'] = ('Cifras P##: resúmenes de PubMed; las páginas basadas en textos completos (21, 27, 28, 29 y 30 nov 2026) se enumeran en la p. %d. '
                    'Cifras D##: fichas D01–D13 (anexo, pp. %d–%d).' % (DOSS0 - 1, AX0, GRAND))
    assert sw(m[i]['text'], 'Roboto-Regular', 12) < 1060

    for o in range(133, 137):
        for x in pages[F[o]]:
            if x['k'] == 'text' and x['text'].startswith('Verificación en PubMed'):
                x['text'] = 'BIBFOOT'

    # bibliografía nueva y dosieres
    tag_src = next(x['text'] for x in old[133] if x['k'] == 'text' and x['text'].startswith('F criterio formal'))
    bib_foot = ('Verificación en PubMed: P01–P18, 28-10-2026; P19–P111, del 3 al 19-11; P112–P177, 20-11; P178–P192, 21-11; P193–P200, 27-11; '
                'P201–P286, 28-11; P287–P327 y N7–N10, 29-11-2026; L01–L13, libros. Con PMID, enlace a PubMed.')
    assert sw(bib_foot, 'Roboto-Medium', 10) < 1090, sw(bib_foot, 'Roboto-Medium', 10)
    for o in range(133, 137):
        for x in pages[F[o]]:
            if x['k'] == 'text' and x['text'] == 'BIBFOOT':
                x['text'] = bib_foot
    textos = sorted(set([R.NEW[o] for o in range(113, 131)] + [n for n, s in enumerate(SEQ, 1) if s[0] == 'new'
                                                                     and s[1].__name__ not in ('mixtx', 'psychdep', 'reading1', 'reading2')]))
    chunks = [REST[k:k + 5] for k in range(0, len(REST), 5)]
    if len(chunks[-1]) >= 4:
        chunks.append([])
    for c, chunk in enumerate(chunks):
        n = NEWBIB0 + c
        itb = new_page('Bibliografía verificada · %d' % (5 + c), 'P = PUBLICACIÓN / N = FUENTE NORMATIVA', tag_src, n)
        lk = {}
        for k, r in enumerate(chunk):
            B.bib_card(itb, lk, n, k, r)
        if c == len(chunks) - 1:
            assert len(chunk) < 5
            top = 121.0 + 124.0 * len(chunk) + 8
            note(itb, 51, top, 1141, 'Alcance de la verificación ampliada (3, 13, 15, 18–21 y 27–29-nov-2026)',
                 ['Se leyeron en PubMed los metadatos y resúmenes de P19–P327 (P260 no está indexado [δ]). Las cifras que citan P## proceden de esos resúmenes, salvo en las páginas '
                  'basadas en textos completos aportados por el autor (pp. %s). L01–L13 son libros o boletines sin registro en PubMed; los juicios de Ghaemi, Stahl y Schatzberg (L01, L03–L05, L07–L13) se citan como opinión de experto fechada. N7–N10 son fichas técnicas y documentos regulatorios (FDA, EMA, CIMA). P25 (Hamilton, 1960) no tiene resumen y P33 es un editorial; P53, '
                  'P64, P66, P75–P77, P81 y P82 son trabajos teóricos o propuestas; P85 está financiado por un fabricante; P111 es transversal; P132, P140, P150, P154 y P158 carecen de resumen; P201 es una actualización de autores con conflictos declarados; P214 carece de DOI; P302 y P303 son documentos de consenso financiados por un fabricante. Las cifras D## proceden de los dosieres (anexo, pp. %d–%d); los NNT de las pp. %s son cálculos brutos del atlas. Las afirmaciones DSM-5-TR de la %s siguen sujetas al cotejo con N4.'
                  % (', '.join(R.compress(textos)), AX0, GRAND, ', '.join(R.compress([R.NEW[74], R.NEW[75]])), R.P(22))],
                 kind='info', where='bibcierre')
        itb.append(text(51, 777, bib_foot, 'Roboto-Medium', 10, b.GRAY))
        pages[n] = itb
        links[n] = lk.get(n, [])
    assert NEWBIB0 + len(chunks) - 1 == DOSS0 - 1
    pharm = ', '.join(R.compress([R.NEW[o] for o in range(56, 72)] + [F[o] for o in (93, 94, 95, 96, 97, 98, 99, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112)]))
    dch = [B.DOSSIERS[k:k + 5] for k in range(0, len(B.DOSSIERS), 5)]
    for c, chunk in enumerate(dch):
        n = DOSS0 + c
        itd = new_page('Dosieres monográficos · %d' % (c + 1), 'D = DOSIER DEL ATLAS GLÍFICO', tag_src, n)
        for k, (did, drug, nl, title) in enumerate(chunk):
            t0 = 121.0 + 124.0 * k
            itd.append(rect_top(51, t0, 1141, t0 + 111, 8, fill=b.WHITE, stroke=b.LINE, lw=1.0))
            itd.append(text(67, t0 + 26, did, 'Roboto-Bold', 14, b.NAVY))
            itd.append(text(139, t0 + 25, drug, 'Roboto-Medium', 13, b.INK))
            itd.append(text(139, t0 + 48, title + '.', 'Roboto-Regular', 10.5, b.GRAY))
            cv, a1, z1 = AXR[did]
            itd.append(text(139, t0 + 96, 'Atlas Glífico · monoterapias bipolares · v1.0 · noviembre 2026 · %d láminas · fuente aportada por el autor'
                            '  ·  ficha técnica en el anexo, pp. %d–%d' % (nl, cv, z1), 'Roboto-Regular', 10, b.TEAL))
            INTERNAL.setdefault(n, []).append(((51.0, H - (t0 + 111), 1141.0, H - t0), did))
        if c == len(dch) - 1:
            t0 = 121.0 + 124.0 * len(chunk) + 8
            note(itd, 51, t0, 1141, 'Cómo se citan los dosieres',
                 ['Las páginas de farmacología (pp. %s) citan cada dato como D## seguido, entre corchetes, del código de fuente primaria del dosier (R ficha '
                  'técnica CIMA/FDA, G guía, T/L ensayo, E síntesis, P farmacología, S seguridad). Las fuentes primarias de los dosieres no se '
                  'han verificado de nuevo en esta edición, salvo las síntesis transversales P83–P91. Varias curvas de los dosieres son '
                  'redibujos aproximados de figuras publicadas, como indican sus propias láminas. Las fichas completas forman el anexo (pp. %d–%d); '
                  'cada cita D## del atlas enlaza con la portada de su ficha.' % (pharm, AX0, GRAND)], kind='info', where='dosscierre')
        itd.append(text(51, 777, 'Dosieres monográficos aportados por el autor del atlas (10–18 nov 2026). No son publicaciones indexadas; '
                        'su contenido se cita con su código interno.', 'Roboto-Medium', 10, b.GRAY))
        pages[n] = itd

    assert sorted(pages) == list(range(1, TOTAL + 1)), (len(pages), TOTAL)

    # citas D## del cuerpo: enlace interno a la portada de su ficha y lista de páginas que citan cada ficha
    CITED = {}
    for n in range(1, TOTAL + 1):
        for x in pages[n]:
            if x['k'] != 'text':
                continue
            for m in DRE.finditer(x['text']):
                did = m.group(0)
                x0 = x['x'] + sw(x['text'][:m.start()], x['font'], x['size'])
                x1 = x['x'] + sw(x['text'][:m.end()], x['font'], x['size'])
                INTERNAL.setdefault(n, []).append(((x0 - 1, x['y'] - 0.28 * x['size'], x1 + 1, x['y'] + 0.85 * x['size']), did))
                if n < DOSS0:
                    CITED.setdefault(did, set()).add(n)

    # anexo
    front_note = ('Las láminas se reproducen tal como las maquetó el autor (A4 apaisado, ampliadas a A3 sin recorte ni retoque); las portadas son del atlas. '
                  'Son dosieres aportados por el autor, no publicaciones indexadas: el atlas los cita como D## y su catálogo está en las pp. %d–%d.' % (DOSS0, TOTAL))
    cover = old[1]
    dmeta = {d[0]: d for d in B.DOSSIERS}
    plates = {}
    for i, (kind, did, p) in enumerate(AXSEQ):
        n = AX0 + i
        lk = INTERNAL.setdefault(n, [])
        if kind == 'acover':
            pages[n] = AX.annex_cover(cover, n, [(d[0], d[1], d[2]) for d in B.DOSSIERS], AXR, front_note, lk, [])
        elif kind == 'dcover':
            _, drug, nl, title = dmeta[did]
            pl = [q for q in AX.PLATES if q['drug'] == AX.KEY[did]]
            cited = R.compress(sorted(CITED.get(did, ())))
            pages[n] = AX.dossier_cover(cover, n, did, drug, title, pl, AXR, cited, METHOD, lk)
        else:
            pages[n] = AX.plate_overlay(n)
            plates[n] = p['i']
    assert sorted(pages) == list(range(1, GRAND + 1))

    # marcadores (esquema del PDF) y destinos
    marks = {1: [('Portada', 0)], 2: [('Método e índice', 0)], 3: [('Guía de lectura', 0)]}
    for roman, title, _, _ in R.PARTS:
        marks.setdefault(PR[roman][0], []).append(('%s · %s' % (roman, title), 0))
    marks.setdefault(METHOD, []).append(('Método, fuentes y bibliografía', 0))
    marks.setdefault(DOSS0, []).append(('Catálogo de dosieres', 0))
    marks.setdefault(AX0, []).append(('Anexo · Fichas técnicas', 0))
    for d in B.DOSSIERS:
        marks.setdefault(AXR[d[0]][0], []).append(('%s · %s' % (d[0], d[1]), 1))

    tmp = out + '.front.pdf'
    c = canvas.Canvas(tmp, pagesize=(W, H))
    c.setTitle('Atlas clínico-geométrico del espectro afectivo | Fernando José Segovia Vera')
    c.setAuthor('Fernando José Segovia Vera')
    c.setSubject('Edición revisada, ampliada y reordenada v3.16 · 30 noviembre 2026')
    covers = {AXR[d][0]: d for d in AXR}
    for n in range(1, GRAND + 1):
        draw_page(c, pages[n])
        if n in covers:
            c.bookmarkPage(covers[n])
        if n == AX0:
            c.bookmarkPage('ANEXO')
        if n in plates:
            c.bookmarkPage('P%d' % n)
        for k, (ttl, lvl) in enumerate(marks.get(n, [])):
            key = 'M%d_%d' % (n, k)
            c.bookmarkPage(key)
            c.addOutlineEntry(ttl, key, level=lvl)
        for rect, uri in links.get(n, []):
            c.linkURL(uri, tuple(rect), relative=0, thickness=0)
        for rect, dest in INTERNAL.get(n, []):
            c.linkRect('', dest, tuple(rect), relative=0, thickness=0)
        c.showPage()
    c.save()

    # láminas: el dosier original queda debajo del folio del atlas
    src = pypdf.PdfReader(AX.SRC)
    wr = pypdf.PdfWriter(clone_from=tmp)
    for n, i in plates.items():
        pg = wr.pages[n - 1]
        sp = src.pages[i]
        w0, h0 = float(sp.mediabox.width), float(sp.mediabox.height)
        dx, dy = (W - w0 * AX.S) / 2, (H - h0 * AX.S) / 2
        pg.merge_transformed_page(sp, pypdf.Transformation().scale(AX.S, AX.S).translate(dx, dy), over=False)
    # los enlaces internos de cada dosier (índice «Entradas al dosier») apuntan a sus páginas de origen: se reorientan a las del anexo
    src_ix = {pg.indirect_reference.idnum: k for k, pg in enumerate(src.pages)}
    inv = {i: n for n, i in plates.items()}
    fixed = 0
    for n, i in plates.items():
        sa = [x.get_object() for x in (src.pages[i].get('/Annots') or [])]
        na = [x.get_object() for x in (wr.pages[n - 1].get('/Annots') or [])]
        assert len(sa) == len(na), (n, len(sa), len(na))
        for x, y in zip(sa, na):
            act = x.get('/A')
            d = x.get('/Dest') or (act.get('/D') if act is not None and act.get('/S') == '/GoTo' else None)
            if d is None or not isinstance(d, pypdf.generic.ArrayObject):
                continue
            tgt = inv[src_ix[d[0].idnum]]
            nd = pypdf.generic.ArrayObject([wr.pages[tgt - 1].indirect_reference] + list(d[1:]))
            if '/A' in y:
                y['/A'][pypdf.generic.NameObject('/D')] = nd
            if '/Dest' in y:
                y[pypdf.generic.NameObject('/Dest')] = nd
            fixed += 1
    print('enlaces internos de los dosieres reorientados', fixed)
    wr.page_mode = '/UseOutlines'
    wr.compress_identical_objects()
    with open(out, 'wb') as f:
        wr.write(f)
    os.remove(tmp)
    for w in L.WARN:
        print('AVISO:', w)
    print('páginas', GRAND, 'contenido 3–%d' % LAST, 'método', METHOD, 'catálogo', DOSS0, '–', TOTAL, 'anexo', AX0, '–', GRAND)
    print('fichas', {d: AXR[d] for d in AXR})
    print('citas D##', sum(len(v) for v in INTERNAL.values()))
    print('partes', PR)
    print('nuevas', [(n, s[1].__name__) for n, s in enumerate(SEQ, 1) if s[0] == 'new'])
    with open(out + '.log.tsv', 'w') as f:
        for n, a, z in LOG:
            f.write('%d\t%s\t%s\n' % (n, a, z))


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
