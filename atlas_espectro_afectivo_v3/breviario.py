"""Breviario del espectro afectivo: síntesis clínica del Atlas clínico-geométrico, en A5 vertical y colores claros (tinta electrónica).

Uso: python3 -I breviario.py datos.json atlas.pdf salida.pdf
- datos.json: lo vuelca build_v40.py con BREVDUMP=… (portadas, síntesis y entradas lámina a lámina con sus páginas definitivas).
- atlas.pdf: el atlas compilado, del que se leen las fichas bibliográficas que no están en las tablas de referencias (P01–P18).
No añade datos: reordena para la consulta clínica lo que dicen las portadas, las síntesis y las entradillas del atlas.
"""
import json
import re
import subprocess
import sys
from xml.sax.saxutils import escape

from reportlab.lib.colors import Color
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, CondPageBreak, NextPageTemplate)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.platypus import Image

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import register_fonts  # noqa: E402

W, H = 419.53, 595.28           # A5 vertical
ML, MR, MT, MB = 34.0, 32.0, 40.0, 40.0

C = lambda t: Color(*t)
NAVY = C((0.062745, 0.14902, 0.211765))
INK = C((0.090196, 0.203922, 0.270588))
GRAY = C((0.345098, 0.439216, 0.501961))
LINE = C((0.788235, 0.819608, 0.819608))
TEAL = C((0.247059, 0.490196, 0.466667))
BLUE = C((0.2, 0.46, 0.65))
GREEN = C((0.20, 0.55, 0.30))
PURPLE = C((0.47, 0.37, 0.56))
OCHRE = C((0.709804, 0.545098, 0.262745))
BG = C((0.956863, 0.945098, 0.913725))
NOTEFILL = C((0.960784, 0.929412, 0.862745))
WHITE = C((1, 1, 1))
PLUM = PURPLE
FIGFILL = C((0.965, 0.955, 0.975))
ROWFILL = C((0.93, 0.91, 0.95))
LV = {1: ('E1', NAVY, 'guía'), 2: ('E2', TEAL, 'metaanálisis o revisión sistemática'), 3: ('E3', BLUE, 'ensayo'),
      4: ('E4', GREEN, 'cohorte, transversal o post hoc'), 5: ('E5', OCHRE, 'serie o estudio abierto'),
      6: ('E6', PURPLE, 'experto o consenso'), 7: ('E7', GRAY, 'preclínico')}
SEC = {'Establecido': (GREEN, 'Lo establecido'), 'Propuesta': (PURPLE, 'Lo propuesto'), 'Abierto': (OCHRE, 'Lo abierto')}
DATE = '27 diciembre 2026'
KEY = re.compile(r'\b([PNL])(\d{1,4})(?:–([PNL]?)(\d{1,4}))?\b')


def hexc(c):
    return '#%02x%02x%02x' % (int(c.red * 255), int(c.green * 255), int(c.blue * 255))


def st(name, font='Roboto-Regular', size=8.6, lead=11.6, color=INK, **kw):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=lead, textColor=color, alignment=TA_LEFT, **kw)


S = dict(
    h1=st('h1', 'Roboto-Bold', 15.5, 19, NAVY, spaceAfter=2),
    h1sub=st('h1sub', 'Roboto-Medium', 8.2, 11, TEAL, spaceAfter=8),
    h2=st('h2', 'Roboto-Bold', 10.2, 13, NAVY, spaceBefore=9, spaceAfter=3, keepWithNext=1),
    q=st('q', 'Roboto-Medium', 10.6, 14, NAVY),
    qn=st('qn', 'Roboto-Regular', 8.3, 11.2, GRAY),
    it=st('it', 'Roboto-Bold', 8.8, 11.6, NAVY),
    body=st('body', 'Roboto-Regular', 8.5, 11.4, INK),
    item=st('item', 'Roboto-Regular', 8.4, 11.2, INK, leftIndent=24, firstLineIndent=-24, spaceAfter=3.2),
    ent=st('ent', 'Roboto-Regular', 7.7, 10.0, INK, leftIndent=22, firstLineIndent=-22, spaceAfter=2.6),
    ref=st('ref', 'Roboto-Regular', 6.9, 8.8, INK, leftIndent=26, firstLineIndent=-26, spaceAfter=1.8),
    small=st('small', 'Roboto-Regular', 7.6, 10.2, GRAY),
    toc0=st('toc0', 'Roboto-Medium', 8.8, 13, INK),
)


def esc(s):
    return escape(s or '')


class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        super().__init__(fn, pagesize=(W, H), leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                         title='Breviario del espectro afectivo', author='Fernando José Segovia Vera',
                         subject='Síntesis clínica del Atlas clínico-geométrico del espectro afectivo · ' + DATE, **kw)
        fr = Frame(ML, MB, W - ML - MR, H - MT - MB, id='f', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate('cover', [fr], onPage=self.cover), PageTemplate('body', [fr], onPage=self.chrome)])
        self.chapter = ''

    def beforeDocument(self):
        self.chapter = ''

    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name == 'h1':
            txt = f.getPlainText()
            self.chapter = txt
            key = 'ch%d' % abs(hash(txt))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(txt, key, level=0)
            self.notify('TOCEntry', (0, txt, self.page, key))
        elif isinstance(f, Paragraph) and f.style.name == 'h1x':
            key = 'x%d' % abs(hash(f.getPlainText()))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(f.getPlainText(), key, level=0)

    def cover(self, c, doc):
        c.saveState()
        c.setFillColor(BG)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(NAVY)
        c.rect(0, H - 7, W, 7, stroke=0, fill=1)
        c.setFillColor(OCHRE)
        c.rect(ML - 12, H - 300, 4, 230, stroke=0, fill=1)
        for (cx, cy, rx, ry, col) in ((300, 250, 95, 62, BLUE), (350, 215, 62, 74, C((0.73, 0.38, 0.29))),
                                      (282, 175, 66, 42, TEAL), (342, 160, 45, 40, PURPLE)):
            c.setStrokeColor(col)
            c.setLineWidth(1.0)
            c.setFillColor(col)
            c.setFillAlpha(0.13)
            c.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, stroke=1, fill=1)
        c.setFillAlpha(1)
        c.setFillColor(TEAL)
        c.setFont('Roboto-Light', 21)
        c.drawString(ML, H - 98, 'BREVIARIO')
        c.setFillColor(NAVY)
        c.setFont('Roboto-Bold', 23)
        c.drawString(ML, H - 128, 'DEL ESPECTRO')
        c.drawString(ML, H - 155, 'AFECTIVO')
        c.setFont('Roboto-Regular', 10.5)
        c.setFillColor(INK)
        c.drawString(ML, H - 182, 'Síntesis clínica del Atlas clínico-geométrico')
        c.drawString(ML, H - 196, 'del espectro afectivo')
        c.setFillColor(GRAY)
        c.setFont('Roboto-Regular', 8.6)
        for k, ln in enumerate(('Pregunta clínica, ideas clave, lo establecido, lo propuesto',
                                'y lo abierto de cada capítulo, con su nivel de evidencia,',
                                'sus fuentes y la página del atlas donde se desarrolla.')):
            c.drawString(ML, H - 224 - 12 * k, ln)
        c.setStrokeColor(LINE)
        c.setLineWidth(0.7)
        c.line(ML, 92, W - MR, 92)
        c.setFillColor(NAVY)
        c.setFont('Roboto-Medium', 12.5)
        c.drawString(ML, 72, 'Fernando José Segovia Vera')
        c.setFillColor(GRAY)
        c.setFont('Roboto-Regular', 7.8)
        c.drawString(ML, 58, ('Breviario v1.14, edición de texto · %s · precede al atlas v5.25 en este volumen' % DATE) if FUSION else 'Breviario v1.14, edición %s · %s · remite a las páginas de la edición v5.25 del atlas' % ('de texto' if TEXTO else 'ilustrada', DATE))
        c.restoreState()

    def chrome(self, c, doc):
        c.saveState()
        c.setFillColor(BG)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(NAVY)
        c.rect(0, H - 5, W, 5, stroke=0, fill=1)
        c.setFont('Roboto-Medium', 6.6)
        c.setFillColor(GRAY)
        c.drawString(ML, H - 22, 'BREVIARIO DEL ESPECTRO AFECTIVO')
        ch = self.chapter
        if ch:
            c.drawRightString(W - MR, H - 22, ch.upper()[:64])
        c.setStrokeColor(LINE)
        c.setLineWidth(0.5)
        c.line(ML, 28, W - MR, 28)
        c.drawString(ML, 18, 'F. J. SEGOVIA VERA · BREVIARIO v1.14 · %s' % DATE.upper())
        c.setFont('Roboto-Bold', 7.5)
        c.setFillColor(NAVY)
        c.drawRightString(W - MR, 18, '%d' % doc.page)
        c.restoreState()


def chip(lvl):
    lab, col, _ = LV[lvl]
    return '<font name="Roboto-Bold" color="%s">%s</font>' % (hexc(col), lab)


def box(flows, fill=WHITE, accent=TEAL, pad=8):
    t = Table([[flows]], colWidths=[W - ML - MR])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), fill), ('BOX', (0, 0), (-1, -1), 0.6, LINE),
                           ('LINEBEFORE', (0, 0), (0, -1), 3, accent), ('LEFTPADDING', (0, 0), (-1, -1), pad + 2),
                           ('RIGHTPADDING', (0, 0), (-1, -1), pad), ('TOPPADDING', (0, 0), (-1, -1), pad - 1),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), pad)]))
    return t


def keys_in(s):
    out = []
    for m in KEY.finditer(s):
        p, a, p2, b = m.group(1), int(m.group(2)), m.group(3) or m.group(1), m.group(4)
        if b and p2 == p and int(b) > a and int(b) - a < 60:
            out += [fmt(p, k) for k in range(a, int(b) + 1)]
        else:
            out.append(fmt(p, a))
    return out


def fmt(p, n):
    return ('%s%d' % (p, n)) if p == 'N' else ('%s%02d' % (p, n))


def norm(k):
    m = re.match(r'([PNL])(\d+)$', k)
    return fmt(m.group(1), int(m.group(2))) if m else k


def parse_atlas_bib(pdf, a, z):
    txt = subprocess.run(['pdftotext', '-f', str(a), '-l', str(z), pdf, '-'], capture_output=True, text=True).stdout
    out, cur, buf = {}, None, []
    for ln in txt.splitlines():
        ln = ln.strip()
        if re.fullmatch(r'[PNL]\d{1,4}', ln):
            cur, buf = ln, []
            continue
        if cur is None or not ln:
            continue
        if ln.startswith(('DOI ', 'accessdata', 'sin registro')) or ' | PMID ' in ln or ln.endswith('sin registro en PubMed'):
            pm = re.search(r'PMID (\d+)', ln)
            title = ' '.join(buf[:-1]) if len(buf) > 1 else (buf[0] if buf else '')
            cita = buf[-1] if len(buf) > 1 else ''
            out[norm(cur)] = (title, cita, pm.group(1) if pm else '')
            cur = None
            continue
        if ln.startswith(('ATLAS CLÍNICO', 'P = PUBLICACIÓN', 'F criterio', 'Bibliografía verificada', 'Verificación en PubMed',
                          'FERNANDO JOSÉ', 'Alcance de la verificación', '* La pastilla')):
            continue
        buf.append(ln)
    return out


def short_authors(a):
    a = a.replace(' et al.', '').strip().rstrip('.')
    parts = [p.strip() for p in a.split(',') if p.strip()]
    if not parts:
        return ''
    return parts[0] + (' et al.' if len(parts) > 1 else '')


FIGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'breviario_figuras.txt')
FIGTEXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'breviario_figtexto.json')
TEXTO = '--texto' in sys.argv
if TEXTO:
    sys.argv.remove('--texto')
FUSION = '--fusion' in sys.argv
if FUSION:
    sys.argv.remove('--fusion')
    TEXTO = True


def figures(atlas_pdf, workdir):
    out = []
    for i, ln in enumerate(l for l in open(FIGS) if l.strip()):
        p, x0, y0, x1, y1 = map(int, ln.split()[:5])
        key = '%d' % p if not any(o[0] == p for o in out) else '%d.%d' % (p, sum(o[0] == p for o in out) + 1)
        if TEXTO:
            out.append((p, None, (x1 - x0) / (y1 - y0), key))
            continue
        r = 200
        base = os.path.join(workdir, 'fig_%s' % key.replace('.', '_'))
        subprocess.run(['pdftoppm', '-r', str(r), '-png', '-singlefile', '-f', str(p), '-l', str(p), '-x', str(x0 * r // 72),
                        '-y', str(y0 * r // 72), '-W', str((x1 - x0) * r // 72), '-H', str((y1 - y0) * r // 72), atlas_pdf, base],
                       check=True)
        out.append((p, base + '.png', (x1 - x0) / (y1 - y0), key))
    return out


def build(data, atlas_pdf, out):
    register_fonts()
    figs = figures(atlas_pdf, os.path.dirname(os.path.abspath(out)))
    nfig = [0]
    d = json.load(open(data))
    refs = {}
    for r in d['refs']:
        k, title, auth, cita, doi, pmid = r[:6]
        refs[norm(k)] = (short_authors(auth), title, cita, pmid)
    for k, (title, line, pmid) in parse_atlas_bib(atlas_pdf, d['bib'][0] + 1, d['bib'][1]).items():
        if 'et al. ' in line:
            au, ci = line.split('et al. ', 1)
            au = au.split(',')[0].strip() + ' et al.'
        else:
            au, ci = '', line
        refs.setdefault(k, (au, title, ci, pmid))
    used = set()
    st_ = []

    def P(s, style):
        used.update(keys_in(s))
        return Paragraph(s, S[style])

    # --------------------------------------------------------------- cómo se usa
    st_.append(NextPageTemplate('body'))
    st_.append(PageBreak())
    st_.append(Paragraph('Cómo se usa este breviario', S['h1']) if False else Paragraph('Cómo se usa este breviario', st('h1x', 'Roboto-Bold', 15.5, 19, NAVY, spaceAfter=6)))
    intro = [
        'Este breviario reúne, para la consulta clínica, lo esencial de cada capítulo del <i>Atlas clínico-geométrico del espectro '
        'afectivo</i> (edición v5.25, %s): la pregunta clínica que lo abre, tres ideas clave, lo que está establecido, lo que es '
        'propuesta y lo que sigue abierto, y una entrada por lámina.' % DATE,
        ('Cada capítulo incluye además, en recuadros malva, lo que muestran sus láminas más representativas: los datos de la figura '
         'transcritos en prosa o en tabla, con sus fuentes, y la página del atlas donde está la lámina completa.') if TEXTO else
        ('Cada capítulo incluye además sus láminas más representativas, recortadas del atlas, con la página donde está la lámina '
         'completa.'),
        ('Cada afirmación conserva su fuente y su fecha, y las de la síntesis llevan delante su nivel de evidencia. «p. 248» remite a '
        'la página del atlas donde se desarrolla el dato, con sus tablas, sus límites y la discusión de las fuentes. Las claves '
        '(P###, N##, L##) se resuelven al final, en «Fuentes citadas»; la ficha completa, con DOI y enlace a PubMed, está en la '
        'bibliografía del atlas (pp. %d–%d).' % (d['bib'][0], d['bib'][1])) if not FUSION else
        'Cada afirmación conserva su fuente y su fecha, y las de la síntesis llevan delante su nivel de evidencia. El atlas sigue a '
        'este breviario en el mismo volumen: «p. 248» remite a su página 248, donde se desarrolla el dato con sus tablas, sus límites '
        'y la discusión de las fuentes. Las claves P###, N## y L## se resuelven en la bibliografía del atlas (pp. %d–%d), con DOI y '
        'enlace a PubMed; D## remite al anexo de fichas técnicas (pp. %d–%d), y N1–N6, a la página de método (p. %d). En la versión '
        'digital, cada clave y cada número de página es un enlace.' % (d['bib'][0], d['bib'][1], d['annex'][0], d['annex'][1], d['method']),
        'Las frases marcadas (I) comparan fuentes, remiten a otra lámina o advierten de un límite del método. Las formas geométricas del atlas son conceptuales: '
        'no son frecuencias poblacionales, pronósticos ni dosis, y no están calibradas para el caso individual. Este breviario no '
        'sustituye a las fichas técnicas ni al juicio clínico.',
    ]
    for t in intro:
        st_.append(Paragraph(t, S['body']))
        st_.append(Spacer(1, 5))
    st_.append(Paragraph('Niveles de evidencia', S['h2']))
    rows = [[Paragraph(chip(k), S['body']), Paragraph(LV[k][2], S['body'])] for k in range(1, 8)]
    t = Table(rows, colWidths=[30, W - ML - MR - 30])
    t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -2), 0.4, LINE), ('TOPPADDING', (0, 0), (-1, -1), 1.5),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    st_.append(t)
    st_.append(Spacer(1, 5))
    st_.append(Paragraph('E7 reúne los datos en animales, in vitro o en tejido humano fuera del paciente. Una cifra tomada de un manual '
                         'lleva el nivel del estudio que cita; el juicio del propio manual, E6. En «Lámina a lámina», los niveles que '
                         'declara cada lámina van entre llaves.', S['small']))
    st_.append(Paragraph('Claves y siglas', S['h2']))
    for k, v in (('P###', 'artículo verificado en PubMed'), ('N##', 'fuente normativa: DSM, CIE, guías y documentos reguladores'),
                 ('L##', 'libro, citado como opinión de experto fechada'), ('D##', 'ficha técnica del anexo del atlas'),
                 ('TB · ECA · RS', 'trastorno bipolar · ensayo controlado aleatorizado · revisión sistemática'),
                 ('OR · RR · HR · NNT', 'odds ratio · riesgo relativo · hazard ratio · número necesario a tratar')):
        st_.append(Paragraph('<font name="Roboto-Medium">%s</font> · %s' % (k, v), S['body']))
    # --------------------------------------------------------------- índice
    st_.append(PageBreak())
    st_.append(Paragraph('Índice', st('h1x', 'Roboto-Bold', 15.5, 19, NAVY, spaceAfter=8)))
    toc = TableOfContents()
    toc.levelStyles = [S['toc0']]
    toc.dotsMinLevel = 0
    st_.append(toc)
    # --------------------------------------------------------------- figuras
    figtext = json.load(open(FIGTEXT)) if TEXTO else {}

    def ftable(rows, widths=None):
        avail = W - ML - MR - 22
        n = len(rows[0])
        ws = [avail * w / sum(widths) for w in widths] if widths else [avail / n] * n
        hs = st('fth', 'Roboto-Bold', 7, 8.6, NAVY)
        cs = st('ftc', 'Roboto-Regular', 7, 8.6, INK)
        data = [[Paragraph(esc(c), hs) for c in rows[0]]]
        for r in rows[1:]:
            used.update(keys_in(' '.join(r)))
            data.append([Paragraph(esc(c), cs) for c in r])
        t = Table(data, colWidths=ws, repeatRows=1)
        t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, 0), 0.8, PLUM), ('LINEBELOW', (0, 1), (-1, -1), 0.3, LINE),
                               ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 3),
                               ('RIGHTPADDING', (0, 0), (-1, -1), 3), ('TOPPADDING', (0, 0), (-1, -1), 2),
                               ('BOTTOMPADDING', (0, 0), (-1, -1), 2), ('BACKGROUND', (0, 0), (-1, 0), ROWFILL)]))
        return t

    def put_fig(ch, lst):
        for fp, img, ar, key in lst:
            e = next((x for x in ch['entries'] if x['p'] == fp), None)
            ttl = esc(e['title']).rstrip('.') if e else 'Lámina'
            nfig[0] += 1
            st_.append(Spacer(1, 8))
            if TEXTO:
                ft = figtext[key]
                body = [Paragraph('LO QUE MUESTRA LA LÁMINA · P. %d DEL ATLAS' % fp, st('labf', 'Roboto-Bold', 6.8, 9, PLUM, spaceAfter=2)),
                        Paragraph(esc(ft.get('titulo', ttl)), st('ftt', 'Roboto-Bold', 9.6, 12, NAVY, spaceAfter=4))]
                for par in ft['texto']:
                    body.append(P(par, 'body'))
                    body.append(Spacer(1, 3))
                if ft.get('tabla'):
                    body.append(ftable(ft['tabla'], ft.get('anchos')))
                    body.append(Spacer(1, 2))
                if ft.get('nota'):
                    body.append(P(ft['nota'], 'small'))
                st_.append(box(body, fill=FIGFILL, accent=PLUM))
                continue
            fw = W - ML - MR
            fh = fw / ar
            if fh > 300:
                fh, fw = 300, 300 * ar
            cap = 'Figura %d · %s. Lámina completa en la p. %d del atlas.' % (nfig[0], ttl, fp)
            st_.append(KeepTogether([Image(img, width=fw, height=fh), Spacer(1, 3), Paragraph(cap, S['small'])]))

    # --------------------------------------------------------------- capítulos
    for ch in d['chapters']:
        if ch['num'] == 'Ap.':
            continue
        st_.append(PageBreak())
        st_.append(Paragraph('%s · %s' % ('Capítulo ' + ch['num'], esc(ch['title'])), S['h1']))
        st_.append(Paragraph('Atlas, pp. %d–%d' % (ch['a'], ch['z']), S['h1sub']))
        st_.append(box([Paragraph('LA PREGUNTA CLÍNICA', st('lab', 'Roboto-Bold', 6.8, 9, TEAL, spaceAfter=3)),
                        P(esc(ch['q']), 'q'), Spacer(1, 4), P(esc(ch['qnote']), 'qn')]))
        chfigs = [f for f in figs if ch['a'] <= f[0] <= ch['z']]
        put_fig(ch, chfigs[:1])
        st_.append(CondPageBreak(110)); st_.append(Paragraph('Tres ideas clave', S['h2']))
        for title, body, pg in ch['ideas']:
            title = re.sub(r'^\d\s*·\s*', '', title)
            st_.append(KeepTogether([P('%s <font name="Roboto-Medium" color="%s" size="7.4">· %s</font>' % (esc(title), hexc(TEAL), pg), 'it'),
                                     P(esc(body), 'body'), Spacer(1, 5)]))
        put_fig(ch, chfigs[1:2])
        for lab, rows in ch['synth']:
            col, head = SEC.get(lab, (TEAL, lab))
            st_.append(CondPageBreak(60))
            st_.append(Paragraph('<font color="%s">■</font> %s' % (hexc(col), head), S['h2']))
            for lvl, body in rows:
                st_.append(P('%s&nbsp;&nbsp;%s' % (chip(int(lvl)), esc(body)), 'item'))
        put_fig(ch, chfigs[2:])
        if ch.get('note'):
            ttl, lines = ch['note']
            st_.append(Spacer(1, 6))
            st_.append(box([Paragraph(esc(ttl).upper(), st('lab2', 'Roboto-Bold', 6.8, 9, OCHRE, spaceAfter=3))] +
                           [P(esc(x), 'body') for x in lines], fill=NOTEFILL, accent=OCHRE))
        st_.append(CondPageBreak(80))
        st_.append(Paragraph('Lámina a lámina', S['h2']))
        for e in ch['entries']:
            lv = (' <font name="Roboto-Medium" color="%s">{%s}</font>' % (hexc(GRAY), ' '.join('E' + x for x in e['levels']))) if e['levels'] else ''
            ks = (' <font color="%s"%s>[%s]</font>' % (hexc(GRAY), ' size="6.6"' if FUSION else '', ', '.join(e['keys']))) if e['keys'] else ''
            lead = (' ' + esc(e['lead'])) if e['lead'] else ''
            st_.append(P('<font name="Roboto-Bold" color="%s">%d</font>&nbsp;&nbsp;<font name="Roboto-Medium">%s.</font>%s%s%s'
                         % (hexc(TEAL), e['p'], esc(e['title']).rstrip('.'), lead, ks, lv), 'ent'))
    # --------------------------------------------------------------- fuentes
    if FUSION:
        doc = Doc(out)
        doc.multiBuild(st_)
        return [], len(used)
    st_.append(PageBreak())
    st_.append(Paragraph('Fuentes citadas', S['h1']))
    st_.append(Paragraph('Las claves que aparecen en este breviario. La ficha completa, con DOI y enlace a PubMed, está en la bibliografía '
                         'del atlas (pp. %d–%d). D## remite al anexo de fichas técnicas del atlas (pp. %d–%d).'
                         % (d['bib'][0], d['bib'][1], d['annex'][0], d['annex'][1]), S['small']))
    st_.append(Spacer(1, 6))
    order = lambda k: ('PNL'.index(k[0]), int(k[1:]))
    missing = []
    for k in sorted((k for k in used if k[0] in 'PNL'), key=order):
        if k not in refs:
            missing.append(k)
            continue
        au, title, cita, pmid = refs[k]
        au = (esc(au).rstrip('.') + '. ') if au else ''
        st_.append(Paragraph('<font name="Roboto-Bold" color="%s">%s</font>&nbsp;&nbsp;%s%s %s%s'
                             % (hexc(NAVY), k, au, esc(title).rstrip() + ('' if title.rstrip().endswith(('.', '?')) else '.'),
                                esc(cita).strip(), (' PMID %s.' % pmid) if pmid else ''), S['ref']))
    nm = sorted((k for k in missing if k[0] == 'N'), key=order)
    if nm:
        st_.append(Paragraph('<font name="Roboto-Bold" color="%s">%s</font>&nbsp;&nbsp;Fuentes normativas de la APA (DSM-5-TR), la OMS (CIE-11), '
                             'NICE y Veteranos de Canadá, con sus enlaces y su alcance de cotejo, en la página de método del atlas (p. %d).'
                             % (hexc(NAVY), '%s–%s' % (nm[0], nm[-1]) if len(nm) > 1 else nm[0], d['method']), S['ref']))
        missing = [k for k in missing if k not in nm]
    doc = Doc(out)
    doc.multiBuild(st_)
    return missing, len(used)


if __name__ == '__main__':
    miss, n = build(*sys.argv[1:4])
    print('claves citadas', n, 'sin ficha', miss)
