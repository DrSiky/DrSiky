"""Breviarios de los dos atlas, en A5 y edición única: cada figura va con su lectura escrita.

Uso: python3 breviarios.py bipolar   atlas.pdf salida.pdf
     python3 breviarios.py depresivo atlas.pdf salida.pdf
Los números de página del atlas se escriben como enlaces «atlasb:N» y «atlasd:N»; volumen.py los convierte en saltos dentro del
volumen y este programa los retira de la edición suelta.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from xml.sax.saxutils import escape as esc

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, ArrayObject
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether,
                                PageBreak, CondPageBreak, NextPageTemplate, Image)
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus.flowables import _listWrapOn
from reportlab.platypus.tableofcontents import TableOfContents

AQ = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQ, os.path.join(AQ, '..', 'atlas_espectro_afectivo_v3')]
from replay import register_fonts  # noqa: E402
import fuentes_afectivo as F  # noqa: E402

W, H = 419.53, 595.28
ML, MR, MT, MB = 34.0, 32.0, 40.0, 40.0
AN = W - ML - MR
FECHA = '29 de diciembre de 2026'
TEMAS = dict(
    bipolar=dict(osc='#10263A', tinta='#17343F', gris='#58707F', fil='#C9D1D1', ac='#3F7D77', ac2='#B58B43', bg='#F5F1E9', figf='#F6F4F9', figl='#785F8F',
                 rowf='#EDE8F2', nota='#F5EDDC', lat='BREVIARIO DEL ESPECTRO AFECTIVO', l1='BREVIARIO', l2=('DEL ESPECTRO', 'AFECTIVO'), pre='b',
                 sub=('Síntesis clínica del Atlas clínico-geométrico', 'del espectro afectivo')),
    depresivo=dict(osc='#3B2340', tinta='#2A2430', gris='#5E5966', fil='#D8D0CC', ac='#9A3B4E', ac2='#B07F2E', bg='#F5F1EA', figf='#FBF6F4', figl='#3F6C93',
                   rowf='#F1E6E4', nota='#F5EDDC', lat='BREVIARIO DEL ESPECTRO DEPRESIVO MAYOR', l1='BREVIARIO', l2=('DEL ESPECTRO', 'DEPRESIVO MAYOR'), pre='d',
                   sub=('Síntesis clínica del atlas', '«El espectro depresivo mayor»')))
LV = {'1': ('#10263A', 'guía de práctica clínica o ficha reguladora'), '2': ('#3F7D77', 'metaanálisis o revisión sistemática'), '3': ('#3375A6', 'ensayo clínico'),
      '4': ('#338C4D', 'cohorte, estudio transversal o análisis post hoc'), '5': ('#B58B43', 'serie de casos o estudio abierto'), '6': ('#785F8F', 'opinión de experto o consenso'),
      '7': ('#58707F', 'estudio preclínico')}
SEC = {'Establecido': ('#338C4D', 'Lo establecido'), 'Propuesta': ('#785F8F', 'Lo propuesto'), 'En discusión': ('#B07F2E', 'En discusión'), 'Abierto': ('#9A3B4E', 'Lo abierto')}


class Doc(BaseDocTemplate):
    def __init__(self, fn, T, titulo, **kw):
        super().__init__(fn, pagesize=(W, H), leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB, title=titulo,
                         author='Fernando José Segovia Vera', subject=' '.join(T['sub']) + ' · ' + FECHA, **kw)
        self.T = T
        fr = Frame(ML, MB, AN, H - MT - MB, id='f', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate('cover', [fr], onPage=lambda c, d: self.portada(c)), PageTemplate('body', [fr], onPage=self.pagina, onPageEnd=self.titulillo),
                               PageTemplate('back', [fr], onPage=lambda c, d: self.portada(c, True))])
        self.capitulo = ''

    def beforeDocument(self):
        self.capitulo = ''

    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ('h1', 'h1x'):
            t = f.getPlainText()
            k = '%ssec%s' % (self.T['pre'], re.sub(r'\W+', '', t)[:40])
            self.capitulo = t
            self.canv.bookmarkPage(k)
            self.canv.addOutlineEntry(t, k, level=0)
            if f.style.name == 'h1':
                self.notify('TOCEntry', (0, t, self.page, k))

    def portada(self, c, osc=False):
        T = self.T
        c.saveState()
        c.setFillColor(HexColor(T['osc'] if osc else T['bg']))
        c.rect(0, 0, W, H, stroke=0, fill=1)
        cl = Color(1, 1, 1) if osc else HexColor(T['osc'])
        g = HexColor('#D9DCE0' if osc else T['gris'])
        if not osc:
            c.setFillColor(HexColor(T['osc'])); c.rect(0, H - 7, W, 7, stroke=0, fill=1)
        c.setFillColor(HexColor(T['ac2'])); c.rect(ML - 12, H - 246, 4, 176, stroke=0, fill=1)
        self.emblema(c, osc)
        c.setFillColor(HexColor('#9CC3BE') if osc and T['pre'] == 'b' else HexColor('#D79AA6') if osc else HexColor(T['ac']))
        c.setFont('Roboto-Light', 21); c.drawString(ML, H - 98, T['l1'])
        c.setFillColor(cl); c.setFont('Roboto-Bold', 23)
        for k, s in enumerate(T['l2']):
            c.drawString(ML, H - 128 - 27 * k, s)
        c.setFont('Roboto-Regular', 10.5)
        for k, s in enumerate(T['sub']):
            c.drawString(ML, H - 184 - 14 * k, s)
        c.setFillColor(g); c.setFont('Roboto-Regular', 8.6)
        for k, s in enumerate(('Cada capítulo en unas páginas: la pregunta clínica, las ideas clave, las figuras', 'con su lectura y lo que se sabe, con su nivel de evidencia y sus fuentes.')):
            c.drawString(ML, H - 224 - 12 * k, s)
        c.setStrokeColor(HexColor(T['fil'])); c.setLineWidth(0.7); c.line(ML, 92, W - MR, 92)
        c.setFillColor(cl); c.setFont('Roboto-Medium', 12.5); c.drawString(ML, 72, 'Fernando José Segovia Vera')
        c.setFillColor(g); c.setFont('Roboto-Regular', 7.8); c.drawString(ML, 58, FECHA)
        c.restoreState()

    def emblema(self, c, osc):
        a = 0.34 if osc else 0.13
        if self.T['pre'] == 'b':
            for cx, cy, rx, ry, col in ((250, 245, 95, 62, '#3375A6'), (300, 210, 62, 74, '#BA614A'), (232, 170, 66, 42, '#3F7D77'), (292, 155, 45, 40, '#785F8F')):
                c.setStrokeColor(HexColor(col)); c.setLineWidth(1); c.setFillColor(HexColor(col)); c.setFillAlpha(a)
                c.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, stroke=1, fill=1)
            c.setFillAlpha(1)
            return
        # cinco cursos unipolares, por debajo de la línea de eutimia
        cursos = ('0002355543200000000000000000000000000000', '0002355432100000000024555321000001355320', '1111111111111111355531111111111111111111',
                  '0024555555555555555555555555555554432100', '0135432111100135532111113554321111112345')
        for i, s in enumerate(cursos):
            y = 312 - i * 42
            for k, v in enumerate(s):
                v = int(v)
                if v:
                    c.setFillColor(HexColor(('#C9A8B0', '#C9A8B0', '#BE8593', '#B0606F', '#9A3B4E', '#7E2F48')[v]))
                    c.rect(ML + k * AN / 40, y - v * 5.6, AN / 40 - 0.8, v * 5.6, stroke=0, fill=1)
            c.setStrokeColor(Color(1, 1, 1) if osc else HexColor(self.T['osc'])); c.setLineWidth(0.7); c.line(ML, y, W - MR, y)

    def pagina(self, c, doc):
        T = self.T
        c.saveState()
        c.setFillColor(HexColor(T['bg'])); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(HexColor(T['osc'])); c.rect(0, H - 5, W, 5, stroke=0, fill=1)
        c.setFont('Roboto-Medium', 6.6); c.setFillColor(HexColor(T['gris']))
        c.drawString(ML, H - 22, T['lat'])
        c.setStrokeColor(HexColor(T['fil'])); c.setLineWidth(0.5); c.line(ML, 28, W - MR, 28)
        c.drawString(ML, 18, 'Fernando José Segovia Vera')
        c.setFont('Roboto-Bold', 7.5); c.setFillColor(HexColor(T['osc'])); c.drawRightString(W - MR, 18, '%d' % doc.page)
        c.restoreState()

    def titulillo(self, c, doc):
        T = self.T
        from reportlab.pdfbase.pdfmetrics import stringWidth as SW
        c.setFont('Roboto-Medium', 6.6); c.setFillColor(HexColor(T['gris']))
        s = self.capitulo.upper()
        if SW(s, 'Roboto-Medium', 6.6) > AN - SW(T['lat'], 'Roboto-Medium', 6.6) - 14:
            s = s.split(' · ')[0]
        c.drawRightString(W - MR, H - 22, s)


class Libro:
    """Vocabulario común de los dos breviarios."""

    def __init__(self, T, fichas, atlas, tmp):
        self.T, self.fichas, self.atlas, self.tmp = T, fichas, atlas, tmp
        self.usadas, self.st, self.nfig, self.faltan = set(), [], 0, set()
        self.fam = 'PNLD' if T['pre'] == 'b' else 'UN'
        o, t, g = HexColor(T['osc']), HexColor(T['tinta']), HexColor(T['gris'])

        def s(n, f='Roboto-Regular', z=8.6, ld=11.6, c=t, **k):
            return ParagraphStyle(n, fontName=f, fontSize=z, leading=ld, textColor=c, alignment=TA_LEFT, **k)
        self.s = s
        self.S = dict(h1=s('h1', 'Roboto-Bold', 15.5, 19, o, spaceAfter=2), h1x=s('h1x', 'Roboto-Bold', 15.5, 19, o, spaceAfter=7),
                      h1sub=s('h1sub', 'Roboto-Medium', 8.2, 11, HexColor(T['ac']), spaceAfter=8), h2=s('h2', 'Roboto-Bold', 10.2, 13, o, spaceBefore=9, spaceAfter=3, keepWithNext=1),
                      q=s('q', 'Roboto-Medium', 10.6, 14, o), qn=s('qn', z=8.5, ld=11.6, c=g), it=s('it', 'Roboto-Bold', 8.8, 11.6, o), body=s('body', z=8.5, ld=11.4),
                      item=s('item', z=8.4, ld=11.2, leftIndent=14.5, firstLineIndent=-14.5, spaceAfter=3.2), **{'ent%d' % n: s('ent%d' % n, z=7.9, ld=10.3, leftIndent=4 + 4.55 * n, firstLineIndent=-4 - 4.55 * n, spaceAfter=3.4) for n in (1, 2, 3)},
                      ref=s('ref', z=6.9, ld=8.8, leftIndent=28, firstLineIndent=-28, spaceAfter=1.8), small=s('small', z=7.6, ld=10.2, c=g), toc=s('toc', 'Roboto-Medium', 8.8, 14),
                      th=s('th', 'Roboto-Bold', 7, 8.6, o), td=s('td', z=7, ld=8.6), lab=s('lab', 'Roboto-Bold', 6.8, 9, HexColor(T['ac']), spaceAfter=3),
                      labf=s('labf', 'Roboto-Bold', 6.8, 9, HexColor(T['figl']), spaceAfter=2), labn=s('labn', 'Roboto-Bold', 6.8, 9, HexColor(T['ac2']), spaceAfter=3),
                      ft=s('ft', 'Roboto-Bold', 9.2, 11.6, o, spaceAfter=3))

    def pag(self, n, txt=None, lib=None):
        return '<a href="atlas%s:%d">%s</a>' % (lib or self.T['pre'], n, txt or n)

    def claves(self, x):
        """Enlaza cada clave de un texto ya escapado con su ficha."""
        self.usadas |= F.claves(re.sub(r'<[^>]+>', '', x), self.fam)

        def una(m):
            k = m.group(0)
            if k not in self.fichas:
                self.faltan.add(k)
                return k
            return '<a href="#%s%s">%s</a>' % (self.T['pre'], k, k)
        return ''.join(p if p.startswith('<') else re.sub(r'\b[%s]\d{1,4}\b' % self.fam, una, p) for p in re.split(r'(<[^>]+>)', x))

    def P(self, x, st):
        return Paragraph(self.claves(x), self.S[st])

    def mas(self, *f):
        self.st += f

    def caja(self, flows, fondo='#FFFFFF', ac=None):
        n = len(flows)
        t = Table([[f] for f in flows], colWidths=[AN])
        fil = HexColor(self.T['fil'])
        cero = [(x, (0, i), (0, i), 0) for i, f in enumerate(flows) if isinstance(f, Table) for x in ('TOPPADDING', 'BOTTOMPADDING')]
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), HexColor(fondo)), ('BOX', (0, 0), (-1, -1), 0.6, fil), ('LINEBEFORE', (0, 0), (0, -1), 3, HexColor(ac or self.T['ac'])),
                               ('LEFTPADDING', (0, 0), (-1, -1), 10), ('RIGHTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 1.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5), *cero,
                               ('TOPPADDING', (0, 0), (-1, 0), 7), ('BOTTOMPADDING', (0, n - 1), (-1, n - 1), 8)]))
        return t

    def tabla(self, filas, anchos=None):
        av = AN - 20
        n = len(filas[0])
        ws = [av * w / sum(anchos) for w in anchos] if anchos else [av / n] * n
        d = [[Paragraph(esc(c), self.S['th']) for c in filas[0]]] + [[self.P(esc(c), 'td') for c in r] for r in filas[1:]]
        out = []
        for i, f in enumerate(d):
            t = Table([f], colWidths=ws)
            t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, 0), 0.8 if i == 0 else 0.3, HexColor(self.T['figl'] if i == 0 else self.T['fil'])), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                                   ('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3), ('TOPPADDING', (0, 0), (-1, -1), 2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]
                                  + ([('BACKGROUND', (0, 0), (-1, 0), HexColor(self.T['rowf']))] if i == 0 else [])))
            t.hAlign = 'LEFT'
            out.append(t)
        return out

    def figura(self, p, caja, titulo, lectura):
        """Imagen, pie y lectura escrita. La imagen y el pie no se separan del comienzo de la lectura."""
        x0, y0, x1, y1 = caja
        r = 216
        self.nfig += 1
        base = os.path.join(self.tmp, 'f%d' % self.nfig)
        subprocess.run(['pdftoppm', '-r', str(r), '-png', '-singlefile', '-f', str(p), '-l', str(p), '-x', str(int(x0 * r / 72)), '-y', str(int(y0 * r / 72)),
                        '-W', str(int((x1 - x0) * r / 72)), '-H', str(int((y1 - y0) * r / 72)), self.atlas, base], check=True)
        subprocess.run(['convert', base + '.png', '-dither', 'None', '-colors', '200', 'PNG8:' + base + '.png'], check=True)
        fw = AN
        fh = fw * (y1 - y0) / (x1 - x0)
        if fh > 330:
            fw, fh = fw * 330 / fh, 330
        t = titulo.rstrip('.')
        pie = 'Figura %d · %s%s Lámina completa en la %s del atlas.' % (self.nfig, esc(t), '' if t.endswith('?') else '.', self.pag(p, 'p. %d' % p))
        self.mas(Lamina([Spacer(1, 8), KeepTogether([Image(base + '.png', width=fw, height=fh), Spacer(1, 3), Paragraph(pie, self.S['small'])]), Spacer(1, 4),
                 self.caja([Paragraph('LECTURA DE LA FIGURA %d' % self.nfig, self.S['labf'])] + lectura, self.T['figf'], self.T['figl']), Spacer(1, 6)], fh))

    def niveles(self, txt):
        self.mas(Paragraph('Niveles de evidencia', self.S['h2']))
        t = Table([[Paragraph(chip(k), self.S['body']), Paragraph(v[1][0].upper() + v[1][1:], self.S['body'])] for k, v in LV.items()], colWidths=[30, AN - 30])
        t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -2), 0.4, HexColor(self.T['fil'])), ('TOPPADDING', (0, 0), (-1, -1), 1.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
        self.mas(t, Spacer(1, 5), Paragraph(txt, self.S['small']))

    def siglas(self, tit, filas):
        self.mas(Paragraph(tit, self.S['h2']))
        for k, v in filas:
            self.mas(Paragraph('<font name="Roboto-Medium">%s</font> · %s' % (k, v), self.S['body']))

    def indice(self):
        toc = TableOfContents(); toc.levelStyles = [self.S['toc']]; toc.dotsMinLevel = 0
        self.mas(PageBreak(), Paragraph('Índice', self.S['h1x']), toc)

    def fuentes(self, intro):
        self.mas(PageBreak(), Paragraph('Fuentes citadas', self.S['h1']), Paragraph(intro, self.S['small']), Spacer(1, 6))
        for k in sorted((k for k in self.usadas if k in self.fichas), key=F.orden):
            t, i = self.fichas[k]
            t = t.replace(' Libro, sin registro en PubMed.', '').strip()
            self.mas(Paragraph('<a name="%s%s"/><font name="Roboto-Bold" color="%s">%s</font>&nbsp;&nbsp;%s%s' % (self.T['pre'], k, self.T['osc'], k, esc(t) + ('' if t.endswith(('.', '?')) else '.'),
                                                                                                          ' ' + esc(i) + '.' if i else ''), self.S['ref']))

    def cerrar(self, salida, titulo):
        self.mas(NextPageTemplate('back'), PageBreak(), Spacer(1, 1))
        self.st = repartir(self.st)
        Doc(salida, self.T, titulo).multiBuild(self.st)
        sin = sorted(self.faltan)
        print(salida, 'páginas', len(PdfReader(salida).pages), 'figuras', self.nfig, 'fuentes', len(self.usadas), 'sin ficha', sin)


class Lamina:
    """Figura con su pie y su lectura, que puede retrasarse hasta la página siguiente mientras sigue el texto."""

    def __init__(self, flows, alto):
        self.flows, self.alto = flows, alto


def repartir(st):
    """Coloca cada figura donde quepa; si no cabe, adelanta texto en lugar de dejar media página en blanco."""
    FH = H - MT - MB
    lienzo = Canvas(os.devnull)
    out, cola, y, prev = [], [], 0.0, 0.0

    def poner(f):
        nonlocal y, prev
        out.append(f)
        if isinstance(f, PageBreak):
            y, prev = 0.0, 0.0
            return
        if isinstance(f, CondPageBreak):
            if FH - y < f.height:
                y, prev = 0.0, 0.0
            return
        if not hasattr(f, 'wrap') or isinstance(f, (NextPageTemplate, TableOfContents)):
            return
        h = (_listWrapOn(f._content, AN, lienzo) if isinstance(f, KeepTogether) else f.wrapOn(lienzo, AN, 5000))[1]
        y += 0 if y == 0 else max(prev, f.getSpaceBefore())
        prev = f.getSpaceAfter()
        if y + h <= FH:
            y += h
        elif isinstance(f, KeepTogether):
            y = h
        else:
            partes = f.splitOn(lienzo, AN, FH - y)
            resto = partes[1:] if len(partes) > 1 else [f]
            y = sum(p.wrapOn(lienzo, AN, 5000)[1] for p in resto) % FH

    def cabe(l):
        return FH - y >= l.alto + 95 or y == 0

    def vaciar(todo=False):
        while cola and (todo or cabe(cola[0])):
            for f in cola.pop(0).flows:
                poner(f)

    for f in st:
        if isinstance(f, Lamina):
            cola.append(f)
            if not getattr(out[-1], 'keepWithNext', 0):
                vaciar()
            continue
        if isinstance(f, PageBreak):
            vaciar(True)
        poner(f)
        if cola and not isinstance(f, (Spacer, CondPageBreak)) and not getattr(getattr(f, 'style', None), 'keepWithNext', 0):
            vaciar()
    return out


def chip(n):
    return '<font name="Roboto-Bold" color="%s">E%s</font>' % (LV[n][0], n)


FIG_BIP = {687: dict(mas='El neuropatólogo Carl Lange describió además una depresión periódica distinta de la enfermedad maniacodepresiva y la trató con sales de litio, incluidas en la '
                     'Materia Medica danesa desde 1863. Kraepelin rechazó la entidad sin someterla a comprobación clínica. La hipótesis del ácido úrico era errónea; la depresión recurrente '
                     'sin manía que delimitó sigue en discusión (L32, págs. 22–23).'),
           832: dict(caja=(40, 122, 1146, 604), mas='En seis estudios, con 3.536 pacientes, los planes de seguridad redujeron la conducta suicida (NNT 16) sin modificar la ideación (P1475, E2). Tras un intento, el programa '
                     'ASSIP, de tres sesiones y cartas durante dos años, redujo la repetición a 24 meses: 8,3 % frente al 26,7 % con el tratamiento habitual, con 60 pacientes por grupo (P1477, E3).')}


def bipolar(atlas, salida, tmp):
    T = TEMAS['bipolar']
    d = json.load(open(os.path.join(AQ, 'datos', 'bipolar.json')))
    L = Libro(T, F.bipolar(os.path.join(AQ, 'datos', 'bipolar.json'), atlas), atlas, tmp)
    S = L.S
    txt = json.loads(re.sub(r'\b(D\d\d) · P(\d)\b(?!\d)', r'\1, fuente \2', open(os.path.join(AQ, '..', 'atlas_espectro_afectivo_v3', 'breviario_figtexto.json')).read()))
    figs = []
    for ln in open(os.path.join(AQ, '..', 'atlas_espectro_afectivo_v3', 'breviario_figuras.txt')):
        if ln.strip():
            p, *c = map(int, ln.split()[:5])
            n = sum(f[0] == p for f in figs) + 1
            figs.append((p, FIG_BIP.get(p, {}).get('caja', c), str(p) if n == 1 else '%d.%d' % (p, n)))
    L.mas(NextPageTemplate('body'), PageBreak(), Paragraph('Cómo se usa este breviario', S['h1x']))
    for t in ('Este breviario reúne, para la consulta clínica, lo esencial de cada capítulo del «Atlas clínico-geométrico del espectro afectivo»: la pregunta que lo abre, tres ideas clave, lo que '
              'está establecido, lo que es propuesta, lo que sigue abierto y una entrada por lámina.',
              'Las láminas más representativas se reproducen con su lectura: debajo de cada figura, un recuadro expone sus datos en prosa o en tabla, con sus fuentes. El pie indica la página del atlas donde '
              'está la lámina completa.',
              'Cada afirmación conserva su fuente y su fecha, y las de la síntesis llevan delante su nivel de evidencia. Las páginas citadas son las del atlas. Las claves P, N, L y D se resuelven al final, en '
              '«Fuentes citadas»; la ficha completa, con DOI y enlace a PubMed, está en la bibliografía del atlas (pp. %d–%d).' % tuple(d['bib']),
              'Las frases marcadas con (I) son interpretación del autor y no de la fuente; (G) señala una representación geométrica. Las formas geométricas son conceptuales: no expresan frecuencias, pronósticos '
              'ni dosis, y no están calibradas para el caso individual. El breviario no sustituye a las fichas técnicas ni al juicio clínico.'):
        L.mas(Paragraph(t, S['body']), Spacer(1, 5))
    L.niveles('Una cifra tomada de un manual lleva el nivel del estudio que cita; el juicio del propio manual, E6. En «Lámina a lámina», los niveles de cada lámina van entre llaves.')
    L.siglas('Claves y siglas', (('P, N, L, D', 'artículo; fuente normativa (manual diagnóstico, guía, documento regulador); libro; dosier farmacológico del anexo del atlas («D13, fuente 1» es la primera referencia del dosier 13)'),
                                 ('TB · ECA · RS', 'trastorno bipolar · ensayo controlado aleatorizado · revisión sistemática'),
                                 ('DE · DME · IC', 'desviación estándar · diferencia de medias estandarizada · intervalo de confianza'),
                                 ('OR · RR · HR · NNT', 'razón de probabilidades · riesgo relativo · cociente de riesgos instantáneos · número necesario a tratar'),
                                 ('MADRS · YMRS', 'escalas de depresión de Montgomery-Åsberg y de manía de Young')))
    L.indice()

    def poner(ch, lista):
        for p, c, k in lista:
            e = next(x for x in ch['entries'] if x['p'] == p)
            ft = txt[k]
            b = []
            if ft.get('titulo') and ft['titulo'].rstrip('.') != e['title'].rstrip('.'):
                b.append(Paragraph(esc(ft['titulo']), S['ft']))
            b += [L.P(x, 'body') for x in ft['texto']]
            if ft.get('tabla'):
                b += L.tabla(ft['tabla'], ft.get('anchos'))
            if FIG_BIP.get(p):
                b.append(L.P(FIG_BIP[p]['mas'], 'body'))
            if ft.get('nota'):
                b.append(L.P(ft['nota'], 'small'))
            L.figura(p, c, e['title'], b)

    for ch in d['chapters']:
        if ch['num'] == 'Ap.':
            continue
        L.mas(PageBreak(), Paragraph('Capítulo %s · %s' % (ch['num'], esc(ch['title'])), S['h1']), Paragraph(L.pag(ch['a'], 'Atlas, pp. %d–%d' % (ch['a'], ch['z'])), S['h1sub']),
              L.caja([Paragraph('LA PREGUNTA CLÍNICA', S['lab']), L.P(esc(ch['q']), 'q'), L.P(esc(ch['qnote']), 'qn')]))
        fg = [f for f in figs if ch['a'] <= f[0] <= ch['z']]
        poner(ch, fg[:1])
        ideas(L, [(re.sub(r'^\d\s*·\s*', '', a), b, int(re.search(r'\d+', p).group())) for a, b, p in ch['ideas']])
        poner(ch, fg[1:2])
        for lab, rows in ch['synth']:
            seccion(L, lab)
            for lv, b in rows:
                L.mas(L.P('%s&nbsp;&nbsp;%s' % (chip(str(lv)), esc(b)), 'item'))
        poner(ch, fg[2:])
        if ch.get('note'):
            L.mas(Spacer(1, 6), L.caja([Paragraph(esc(ch['note'][0]).upper(), S['labn'])] + [L.P(esc(x), 'body') for x in ch['note'][1]], T['nota'], T['ac2']))
        L.mas(CondPageBreak(80), Paragraph('Lámina a lámina', S['h2']))
        for e in ch['entries']:
            entrada(L, e['p'], e['title'], e['lead'], ', '.join(e['keys']), e['levels'])
    L.fuentes('La ficha completa de cada artículo, con DOI y enlace a PubMed, está en la bibliografía del atlas (pp. %d–%d). D remite a los dosieres del anexo (pp. %d–%d).' % (*d['bib'], *d['annex']))
    L.cerrar(salida, 'Breviario del espectro afectivo')


def ideas(L, filas):
    L.mas(CondPageBreak(110), Paragraph('Tres ideas clave' if len(filas) == 3 else 'Ideas clave', L.S['h2']))
    for t, b, p in filas:
        L.mas(KeepTogether([L.P('%s <font name="Roboto-Medium" color="%s" size="7.4">· %s</font>' % (esc(t), L.T['ac'], L.pag(p, 'p. %d' % p)), 'it'), L.P(esc(b), 'body'), Spacer(1, 5)]))


def seccion(L, lab):
    c, t = SEC[lab]
    L.mas(CondPageBreak(60), Paragraph('<font color="%s">%s</font>' % (c, t), L.S['h2']))


def entrada(L, p, titulo, lead, claves, niveles, extra=''):
    g = L.T['gris']
    t = titulo.rstrip('.')
    L.mas(L.P('<font name="Roboto-Bold" color="%s">%s</font>&nbsp;&nbsp;<font name="Roboto-Medium">%s</font> %s%s%s%s'
              % (L.T['ac'], L.pag(p), esc(t) + ('' if t.endswith('?') else '.'), esc(lead or ''), extra, ' <font color="%s">[%s]</font>' % (g, claves) if claves else '',
                 ' <font name="Roboto-Medium" color="%s">{%s}</font>' % (g, ' '.join('E' + x for x in niveles)) if niveles else ''), 'ent%d' % len(str(p))))


# capítulo: (título, pregunta, figuras, ideas)
CAP_DEP = {
    1: ('Una categoría sin teoría', '¿Qué dice y qué deja sin decir el diagnóstico de depresión mayor?', (5, 9), (6, 8, 10)),
    2: ('De las dos depresiones a una', '¿Qué distinción clínica se perdió al reunir la depresión endógena y la neurótica?', (12, 13), (12, 13)),
    3: ('Heterogeneidad', '¿Se parecen entre sí dos pacientes con la misma puntuación?', (15, 18), (15, 16, 17)),
    4: ('Melancolía', '¿Es la melancolía una enfermedad propia o el grado extremo de la depresión?', (20, 22, 23), (20, 21, 24)),
    5: ('Depresión psicótica', '¿Hay delirio, y en qué cambia el tratamiento?', (27, 28, 29), (26, 28, 29)),
    6: ('Depresión persistente', '¿Cómo estaba la persona antes de este episodio, y durante cuántos años?', (33, 35, 36), (32, 34, 36)),
    7: ('Ansiosa, atípica y mixta', '¿Qué rasgo acompaña a la depresión y obliga a modificar el plan?', (38, 41, 42), (38, 39, 41)),
    8: ('Los bordes de la depresión', 'Si no se alcanza el umbral, ¿es residuo de una depresión, comienzo de otra, duelo o desmoralización?', (44, 45, 46), (45, 47, 48)),
    9: ('Sexo y vida reproductiva', '¿Guarda relación la depresión con una transición hormonal, y qué historia afectiva hay detrás?', (50, 52, 53), (51, 54, 55)),
    10: ('Edades de la vida', '¿Qué cambia en la depresión cuando empieza en la niñez, en la adolescencia o en la vejez?', (57, 59, 62), (58, 60, 61)),
    11: ('Cuerpo y sustancias', '¿Qué empezó antes: la depresión, la enfermedad médica, el fármaco o el consumo?', (66, 69, 70), (64, 65, 68)),
    12: ('Lo que cruza todas las formas', '¿Qué dimensión pesa más en este paciente, cualquiera que sea la forma de su depresión?', (72, 76, 77), (73, 74, 75)),
    13: ('De los genes al acontecimiento', '¿Qué explica que una persona enferme, y qué de ello puede medirse hoy en la consulta?', (83, 84, 85), (81, 82, 86)),
    14: ('Episodio, recurrencia y cronicidad', '¿Volverá la depresión, y de qué depende?', (91, 93, 94, 95), (92, 94, 96)),
    15: ('Cómo leer la evidencia', '¿Cuánto mejora el antidepresivo, a quién y durante cuánto tiempo?', (99, 103, 106, 107), (100, 102, 108)),
    16: ('Fármacos y psicoterapia, forma por forma', '¿Con qué se empieza, y qué se hace si el primer tratamiento falla?', (113, 123, 125), (110, 112, 124))}

# criterio del autor que acompaña a una idea clave
CRITERIO = {124: ' CANMAT sitúa en primera línea el aripiprazol y el brexpiprazol, y en segunda la quetiapina, el litio y la olanzapina, entre otros. El autor empieza por aripiprazol o brexpiprazol, sigue con '
                 'quetiapina y deja la olanzapina en último lugar, con fluoxetina u otro ISRS (E6). La litemia de 0,5 a 0,8 mmol/l es la que propone la guía: en la depresión unipolar no hay un intervalo establecido.'}


def cruces(L, x):
    """Enlaza las páginas citadas: las del atlas bipolar («Atlas…, p. N») y las del propio atlas depresivo («p. N»)."""
    def lista(s, lib):
        return re.sub(r'\d{1,4}', lambda m: L.pag(int(m.group()), lib=lib), s)
    x = re.sub(r'\bAtlas, (?=pp?\.)', 'Atlas clínico-geométrico, ', x)
    n = r'\bpp?\.\s*\d+(?:(?:–|, | [ya] )\d+)*'
    partes = re.split('(' + n + ')', x)
    for i in range(1, len(partes), 2):
        antes, tras = partes[i - 1], partes[i + 1]
        if re.search(r'N02, $', antes):          # páginas de la propia fuente, no del atlas
            continue
        otro = (re.search(r'Atlas clínico-geométrico(?:,| recoge)[^.;]*$', antes) or tras.startswith(' del Atlas clínico-geométrico')
                or re.search(r'Atlas clínico-geométrico\.[^.;]* sus $', antes))
        partes[i] = lista(partes[i], 'b' if otro else 'd')
    return ''.join(partes)


def depresivo(atlas, salida, tmp):
    T = TEMAS['depresivo']
    D = {d['p']: d for d in json.load(open(os.path.join(AQ, 'datos', 'depresivo.json')))}
    L = Libro(T, F.depresivo(os.path.join(AQ, '..', 'atlas_depresion')), atlas, tmp)
    S = L.S
    X = lambda s, st: L.P(cruces(L, esc(s)), st)
    fu = [p for p, d in D.items() if d['parte'] == 'BIBLIOGRAFÍA']
    L.mas(NextPageTemplate('body'), PageBreak(), Paragraph('Cómo se usa este breviario', S['h1x']))
    for t in ('Este breviario reúne, para la consulta clínica, lo esencial de cada capítulo de «El espectro depresivo mayor»: la pregunta que lo abre, la tesis que lo resume, las ideas clave, lo que está '
              'establecido, lo que se discute, lo que sigue abierto y una entrada por lámina con su orientación para la consulta.',
              'Las láminas más representativas se reproducen con su lectura: debajo de cada figura, un recuadro expone lo que muestran los datos y lo que no permiten concluir. El pie indica la página del atlas donde '
              'está la lámina completa.',
              'Cada afirmación conserva su nivel de evidencia y su fuente. Las páginas citadas son las de ese atlas; cuando pertenecen al «Atlas clínico-geométrico del espectro afectivo», se dice. Las claves U y N '
              'se resuelven al final, en «Fuentes citadas»; la ficha completa está en la bibliografía del atlas (pp. %d–%d).' % (fu[0], fu[-1]),
              'Las cifras describen grupos de pacientes y no predicen la evolución de una persona. El breviario no sustituye a las fichas técnicas ni al juicio clínico.'):
        L.mas(Paragraph(t, S['body']), Spacer(1, 5))
    L.niveles('El nivel señala el tipo de estudio, no su calidad ni el tamaño del efecto. En «Lámina a lámina», los niveles de cada lámina van entre llaves.')
    L.siglas('Claves y siglas', (('U, N', 'artículo; fuente normativa (manual diagnóstico, guía o ficha técnica)'), ('CANMAT', 'red canadiense que publica una de las guías citadas'),
                                 ('CIE-11 · DSM', 'clasificaciones de la Organización Mundial de la Salud y de la Asociación Americana de Psiquiatría'),
                                 ('IMAO · ISRS', 'inhibidores de la monoaminooxidasa y de la recaptación de serotonina'), ('PCR · TSH', 'proteína C reactiva · tirotropina'),
                                 ('TEC', 'terapia electroconvulsiva')))
    L.indice()

    def poner(p):
        d = D[p]
        b = [X(d['entradilla'], 'ft')]
        b += [L.P('<font name="Roboto-Medium">%s.</font> %s' % (esc(t).rstrip('.'), cruces(L, esc(x))), 'body') for t, x in d['prosa']]
        for t, ev, x in d['concl'][:2]:
            b.append(L.P('<font name="Roboto-Bold" color="%s">%s.</font> %s%s' % (T['figl'], esc(t), cruces(L, esc(x)), ' <font color="%s">(%s)</font>' % (T['gris'], esc(ev)) if 'E' in re.findall(r'E(?=\d)', ev) else ''), 'body'))
        x0, y0, x1, y1 = d['paneles'][0][:4]
        L.figura(p, (x0 - 4, y0 - 3, x1 + 4, y1 + 3), d['titulo'], b)

    cap = {}
    for p, d in D.items():
        m = re.match(r'CAP\. (\d+)', d['parte'])
        if m:
            cap.setdefault(int(m.group(1)), []).append(p)
    for n, (tit, q, figs, ids) in CAP_DEP.items():
        ps = cap[n]
        sx = D[ps[-1]]
        L.mas(PageBreak(), Paragraph('Capítulo %d · %s' % (n, esc(tit)), S['h1']), Paragraph(L.pag(ps[0], 'Atlas, pp. %d–%d' % (ps[0], ps[-1])), S['h1sub']),
              L.caja([Paragraph('LA PREGUNTA CLÍNICA', S['lab']), L.P(esc(q), 'q'), X(sx['sintesis']['tesis'], 'qn')]))
        poner(figs[0])
        ideas(L, [(D[p]['titulo'], D[p]['concl'][0][2] + CRITERIO.get(p, ''), p) for p in ids])
        poner(figs[1])
        for lab, rows in sx['sintesis']['grupos']:
            seccion(L, lab)
            for b, ev in rows:
                lv = re.findall(r'E([1-7])', ev)
                re_ = [z.strip() for z in ev.split(' · ')]
                re_ = [z for z in re_ if not re.fullmatch(r'E\d(?: y E\d)*', z)]
                cola = ' · '.join(re_)
                L.mas(L.P('%s&nbsp;&nbsp;%s <font color="%s">(%s)</font>' % (chip(lv[0]) if lv else '<font name="Roboto-Bold" color="%s">&nbsp;•&nbsp;</font>' % T['gris'], cruces(L, esc(b)), T['gris'], cruces(L, esc(cola))), 'item'))
        for p in figs[2:]:
            poner(p)
        L.mas(CondPageBreak(80), Paragraph('Lámina a lámina', S['h2']))
        for p in ps[:-1]:
            d = D[p]
            c = d['concl'][2]
            ks = sorted(F.claves(d['fuentes'], 'UN'), key=F.orden)
            entrada(L, p, d['titulo'], d['entradilla'], ', '.join(ks), sorted(set(re.findall(r'\bE([1-7])\b', d['fuentes']))),
                    ' <font name="Roboto-Medium" color="%s">Para la consulta:</font> %s' % (T['ac'], cruces(L, esc(c[2]))))
    L.fuentes('La ficha completa de cada fuente está en la bibliografía del atlas (pp. %d–%d).' % (fu[0], fu[-1]))
    L.cerrar(salida, 'Breviario del espectro depresivo mayor')


def sin_enlaces_externos(con, sin):
    """La edición suelta no lleva los saltos al atlas, que solo funcionan dentro del volumen."""
    w = PdfWriter(clone_from=con)
    for p in w.pages:
        a = p.get('/Annots')
        if a:
            p[NameObject('/Annots')] = ArrayObject([x for x in a.get_object() if not str(x.get_object().get('/A', {}).get('/URI', '')).startswith('atlas')])
    w.write(sin)


if __name__ == '__main__':
    cual, atlas, salida = sys.argv[1:4]
    register_fonts()
    with tempfile.TemporaryDirectory() as tmp:
        dict(bipolar=bipolar, depresivo=depresivo)[cual](atlas, salida, tmp)
    sin_enlaces_externos(salida, salida.replace('.pdf', '_suelto.pdf'))
