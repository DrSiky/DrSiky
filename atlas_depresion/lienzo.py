"""Lienzo del cuaderno de la depresión: página A3 apaisada, tipografía, texto ajustado y piezas gráficas.

Las coordenadas verticales se miden desde el borde superior. Todo texto que no cabe en su caja se anota en AVISOS y la
compilación falla, de modo que ninguna lámina sale con desbordamientos."""
import json
import os

from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W, H = 1191, 842
M0, M1 = 48, 1143
FUENTES_TTF = '/usr/share/fonts/truetype/roboto/unhinted/RobotoTTF/'
OBRA = 'EL ESPECTRO DEPRESIVO MAYOR'
AUTOR = 'FERNANDO JOSÉ SEGOVIA VERA'
FECHA = '23 DIC 2026'


def _c(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


FONDO, BLANCO = _c('F5F1EA'), (1, 1, 1)
CIRUELA, TINTA, GRIS, LINEA = _c('3B2340'), _c('2A2430'), _c('5E5966'), _c('D3CBD2')
VINO, OCRE, SALVIA, AZUL, HUMO = _c('9A3B4E'), _c('B07F2E'), _c('4F7F6C'), _c('3F6C93'), _c('A9A2AB')
REG, MED, NEG, LIG = 'Roboto-Regular', 'Roboto-Medium', 'Roboto-Bold', 'Roboto-Light'
AVISOS = []
REFS = json.load(open(os.path.join(os.path.dirname(__file__), 'fuentes.json'), encoding='utf-8'))
USADAS = {}
PAG = {}  # nombre de la lámina -> página
NORMAS = {  # manuales y clasificaciones, sin registro en PubMed
    'APA 2022': dict(clave='N01', txt='American Psychiatric Association. Diagnostic and Statistical Manual of Mental Disorders, 5.ª ed., '
                     'texto revisado (DSM-5-TR). Washington: APA; 2022.', url='https://doi.org/10.1176/appi.books.9780890425787'),
    'OMS 2026': dict(clave='N02', txt='Organización Mundial de la Salud. CIE-11: Descripciones clínicas y requisitos diagnósticos para los '
                     'trastornos mentales, del comportamiento y del neurodesarrollo. Edición española de J. L. Ayuso Mateos. Editorial '
                     'Médica Panamericana; 2026 (original en inglés, 2024). ISBN 978-84-1106-594-8.',
                     url='https://iris.who.int/handle/10665/375767'),
    'EMA 2025': dict(clave='N03', txt='European Medicines Agency. Zurzuvae (zuranolona), EPAR, EMEA/H/C/006488. Autorización de 17 de septiembre de 2025.',
                     url='https://www.ema.europa.eu/en/medicines/human/EPAR/zurzuvae'),
    'FDA 2025': dict(clave='N04', txt='Food and Drug Administration. Retirada de la autorización de Zulresso (brexanolona) a petición del titular. Federal Register '
                     '2025;90(49), documento 2025-04101, 14 de marzo de 2025.',
                     url='https://www.govinfo.gov/content/pkg/FR-2025-03-14/html/2025-04101.htm')}


def registrar():
    for f in (REG, MED, NEG, LIG):
        pdfmetrics.registerFont(TTFont(f, FUENTES_TTF + f + '.ttf'))


def cita(et, pag):
    """Devuelve la clave de la fuente y anota la página en que se usa."""
    USADAS.setdefault(et, [])
    if pag not in USADAS[et]:
        USADAS[et].append(pag)
    return NORMAS[et]['clave'] if et in NORMAS else REFS[et]['clave']


def ancho(s, f, t):
    return pdfmetrics.stringWidth(s, f, t)


def partir(s, f, t, w):
    out, cur = [], ''
    s = s.replace(' %', '\u00a0%').replace('p. ', 'p.\u00a0')
    for p in s.split(' '):
        n = (cur + ' ' + p).strip()
        if cur and ancho(n, f, t) > w:
            out.append(cur)
            cur = p
        else:
            cur = n
    return out + [cur]


def mezcla(c, a, base=BLANCO):
    return tuple(a * x + (1 - a) * y for x, y in zip(c, base))


class Hoja:
    def __init__(self, c, num, parte, titulo, entradilla, fuentes):
        self.c, self.num = c, num
        self.caja(0, 0, W, H, FONDO)
        self.caja(0, 0, W, 10, CIRUELA)
        self.t(M0, 32, OBRA, NEG, 10, GRIS)
        self.t(M1, 32, parte, MED, 10, GRIS, 'd')
        self.t(M0, 70, titulo, NEG, 29, CIRUELA, maxw=M1 - M0)
        self.parrafo(M0, 96, M1 - M0, entradilla, REG, 13, 18, GRIS, maxlin=2)
        self.linea(M0, 122, M1, 122)
        self.linea(M0, 798, M1, 798)
        self.t(M0, 814, '%s  ·  %s' % (AUTOR, FECHA), MED, 9, GRIS)
        self.t(M1, 814, '%02d' % num, NEG, 10, CIRUELA, 'd')
        self.t(M0, 790, fuentes, MED, 9, GRIS, maxw=M1 - M0)
        c.bookmarkPage('P%d' % num)
        c.addOutlineEntry(titulo, 'P%d' % num, 0)

    # ---- primitivas
    def aviso(self, s):
        AVISOS.append('p. %d: %s' % (self.num, s))

    def caja(self, x0, t0, x1, t1, relleno=None, borde=None, gl=1.0, r=0, alfa=1):
        c = self.c
        c.saveState()
        if relleno:
            c.setFillColor(Color(*relleno, alpha=alfa))
        if borde:
            c.setStrokeColor(Color(*borde))
            c.setLineWidth(gl)
        c.roundRect(x0, H - t1, x1 - x0, t1 - t0, r, fill=int(bool(relleno)), stroke=int(bool(borde)))
        c.restoreState()

    def linea(self, x0, t0, x1, t1, col=LINEA, gl=1.0, trazo=None):
        c = self.c
        c.saveState()
        c.setStrokeColor(Color(*col))
        c.setLineWidth(gl)
        if trazo:
            c.setDash(*trazo)
        c.line(x0, H - t0, x1, H - t1)
        c.restoreState()

    def punto(self, x, t, r, relleno=None, borde=None, gl=1.0):
        c = self.c
        c.saveState()
        if relleno:
            c.setFillColor(Color(*relleno))
        if borde:
            c.setStrokeColor(Color(*borde))
            c.setLineWidth(gl)
        c.circle(x, H - t, r, fill=int(bool(relleno)), stroke=int(bool(borde)))
        c.restoreState()

    def cinta(self, x0, a0, a1, x1, b0, b1, col, alfa=0.35):
        """Banda de flujo entre dos barras verticales."""
        c = self.c
        c.saveState()
        c.setFillColor(Color(*col, alpha=alfa))
        p = c.beginPath()
        xm = (x0 + x1) / 2
        p.moveTo(x0, H - a0)
        p.curveTo(xm, H - a0, xm, H - b0, x1, H - b0)
        p.lineTo(x1, H - b1)
        p.curveTo(xm, H - b1, xm, H - a1, x0, H - a1)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
        c.restoreState()

    def t(self, x, base, s, f=REG, tam=11, col=TINTA, al='i', maxw=None):
        w = ancho(s, f, tam)
        if maxw and w > maxw + 0.5:
            self.aviso('texto de %.0f pt en %.0f: %s' % (w, maxw, s[:50]))
        x -= {'i': 0, 'c': w / 2, 'd': w}[al]
        if x < 20 or x + w > W - 20:
            self.aviso('fuera de página: ' + s[:50])
        self.c.setFillColor(Color(*col))
        self.c.setFont(f, tam)
        self.c.drawString(x, H - base, s)
        return x + w

    def parrafo(self, x, base, w, s, f=REG, tam=12, inter=17.2, col=TINTA, maxlin=None):
        ls = partir(s, f, tam, w)
        if maxlin and len(ls) > maxlin:
            self.aviso('%d líneas de %d: %s' % (len(ls), maxlin, s[:50]))
        for l in ls:
            self.t(x, base, l, f, tam, col)
            base += inter
        return base

    # ---- piezas
    def panel(self, x0, t0, x1, t1, titulo=None):
        self.caja(x0, t0, x1, t1, BLANCO, LINEA, r=8)
        if titulo:
            self.t(x0 + 18, t0 + 26, titulo, NEG, 13.5, CIRUELA, maxw=x1 - x0 - 36)

    def columna(self, x0, t0, x1, t1, bloques, tam=12.8, inter=18.4):
        """Prosa con ladillos: bloques = [(ladillo, texto)]. Reparte el espacio sobrante entre bloques."""
        w = x1 - x0
        alto = sum(20 + inter * len(partir(s, REG, tam, w)) for _, s in bloques)
        hueco = (t1 - t0 - alto) / max(1, len(bloques) - 1)
        if hueco < 6:
            self.aviso('la columna necesita %.0f pt más' % (6 - hueco))
        hueco = min(hueco, 30)
        b = t0 + 12
        for lad, s in bloques:
            self.t(x0, b, lad, NEG, 13, VINO, maxw=w)
            b = self.parrafo(x0, b + 20, w, s, REG, tam, inter)
            b += hueco

    def conclusiones(self, t0, t1, items):
        """Franja inferior: items = [(titulo, evidencia, texto)]."""
        n = len(items)
        paso = (M1 - M0 + 20) / n
        for i, (tit, ev, s) in enumerate(items):
            x0 = M0 + i * paso
            x1 = x0 + paso - 20
            self.linea(x0, t0, x1, t0, CIRUELA, 2.2)
            self.t(x0, t0 + 21, tit, NEG, 12.5, CIRUELA, maxw=x1 - x0 - ancho(ev, MED, 9.5) - 10)
            self.t(x1, t0 + 21, ev, MED, 9.5, SALVIA, 'd')
            b = self.parrafo(x0, t0 + 40, x1 - x0, s, REG, 12.2, 17, GRIS)
            if b - 17 > t1:
                self.aviso('conclusión «%s» baja %.0f pt de más' % (tit, b - 17 - t1))


def nuevo(ruta, titulo):
    registrar()
    c = canvas.Canvas(ruta, pagesize=(W, H))
    c.setTitle(titulo)
    c.setAuthor('Fernando José Segovia Vera')
    c.setSubject('Depresiones no maniacodepresivas')
    return c
