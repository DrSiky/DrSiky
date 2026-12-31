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
FECHA = '31 DIC 2026'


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
    'Andrews 1998': dict(clave='N28', txt='Andrews G, Slade T. Depression, dysthymia and substance use disorders: sources of dissonance between ICD-10 and DSM-IV. '
                     'Int J Methods Psychiatr Res. 1998;7(2):116-120. doi:10.1002/mpr.40. Artículo sin registro en PubMed.', url='https://doi.org/10.1002/mpr.40'),
    'EMA 2025': dict(clave='N03', txt='European Medicines Agency. Zurzuvae (zuranolona), EPAR, EMEA/H/C/006488. Autorización de 17 de septiembre de 2025.',
                     url='https://www.ema.europa.eu/en/medicines/human/EPAR/zurzuvae'),
    'FDA 2025': dict(clave='N04', txt='Food and Drug Administration. Retirada de la autorización de Zulresso (brexanolona) a petición del titular. Federal Register '
                     '2025;90(49), documento 2025-04101, 14 de marzo de 2025.',
                     url='https://www.govinfo.gov/content/pkg/FR-2025-03-14/html/2025-04101.htm'),
    'FDA Spravato': dict(clave='N05', txt='Food and Drug Administration. Spravato (esketamina intranasal), ficha técnica, NDA 211243. Revisión de 22 de septiembre de 2026.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d81a6a79-a74a-44b7-822c-0dfa3036eaed'),
    'EMA Spravato': dict(clave='N06', txt='European Medicines Agency. Spravato (esketamina), información del producto, EMEA/H/C/004535. Autorización de 18 de diciembre de 2019.',
        url='https://www.ema.europa.eu/en/medicines/human/EPAR/spravato'),
    'FDA Trintellix': dict(clave='N07', txt='Food and Drug Administration. Trintellix (vortioxetina), ficha técnica, NDA 204447. Revisión de 5 de marzo de 2025.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1a5b68e2-14d0-419d-9ec6-1ca97145e838'),
    'EMA Brintellix': dict(clave='N08', txt='European Medicines Agency. Brintellix (vortioxetina), información del producto, EMEA/H/C/002717. Autorización de 18 de diciembre de 2013.',
        url='https://www.ema.europa.eu/en/medicines/human/EPAR/brintellix'),
    'EMA Valdoxan': dict(clave='N09', txt='European Medicines Agency. Valdoxan (agomelatina), información del producto, EMEA/H/C/000915. Autorización de 19 de febrero de 2009.',
        url='https://www.ema.europa.eu/en/medicines/human/EPAR/valdoxan'),
    'FDA duloxetina': dict(clave='N10', txt='Food and Drug Administration. Duloxetina (cápsulas de liberación retardada), ficha técnica, ANDA 203088. Revisión de 20 de agosto de 2026.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=00628e5e-4c5b-2573-e063-6294a90a0e3b'),
    'EMA Cymbalta': dict(clave='N11', txt='European Medicines Agency. Cymbalta (duloxetina), información del producto y EPAR, EMEA/H/C/000572. Autorización de 17 de diciembre de 2004; variación denegada el 8 de diciembre de 2008.',
        url='https://www.ema.europa.eu/en/medicines/human/EPAR/cymbalta'),
    'FDA trazodona': dict(clave='N12', txt='Food and Drug Administration. Trazodona (comprimidos), ficha técnica, ANDA 205253. Revisión de 14 de julio de 2026.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=007f38e0-653b-43e4-a1c1-b59997b2762a'),
    'AEMPS Deprax': dict(clave='N13', txt='Agencia Española de Medicamentos y Productos Sanitarios. Deprax 100 mg (trazodona), ficha técnica, n.º de registro 78762. Autorización de mayo de 2014; revisión de noviembre de 2023.',
        url='https://cima.aemps.es/cima/dochtml/ft/78762/FT_78762.html'),
    'FDA Remeron': dict(clave='N14', txt='Food and Drug Administration. Remeron (mirtazapina), ficha técnica, NDA 020415. Revisión de 6 de agosto de 2025.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=98ad1917-a094-44f5-a28f-a64a8cfcd887'),
    'AEMPS Rexer': dict(clave='N15', txt='Agencia Española de Medicamentos y Productos Sanitarios. Rexer (mirtazapina), ficha técnica, n.º de registro 61017. Autorización de 27 de diciembre de 1996; revisión de marzo de 2021.',
        url='https://cima.aemps.es/cima/dochtml/ft/61017/FT_61017.html'),
    'FDA Parnate': dict(clave='N16', txt='Food and Drug Administration. Parnate (tranilcipromina), ficha técnica, NDA 012342. Revisión de 2 de julio de 2025.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b72d8187-dfcc-4ea0-b5e9-c0be95b69a27'),
    'AEMPS tranilcipromina': dict(clave='N17', txt='Agencia Española de Medicamentos y Productos Sanitarios. Tranilcipromina Aristo (tranilcipromina), ficha técnica, n.º de registro 88523. Autorización de 7 de marzo de 2023; revisión de abril de 2026.',
        url='https://cima.aemps.es/cima/dochtml/ft/88523/FT_88523.html'),
    'FDA Nardil': dict(clave='N18', txt='Food and Drug Administration. Nardil (fenelzina), ficha técnica, NDA 011909. Revisión de 5 de noviembre de 2026.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=513a41d0-37d4-4355-8a6d-a2c643bce6fa'),
    'AEMPS Manerix': dict(clave='N19', txt='Agencia Española de Medicamentos y Productos Sanitarios. Manerix (moclobemida), ficha técnica. Autorización de 6 de febrero de 1992; revisión de enero de 2023.',
        url='https://cima.aemps.es/cima/publico/lista.html'),
    'FDA Emsam': dict(clave='N20', txt='Food and Drug Administration. Emsam (selegilina transdérmica), ficha técnica, NDA 021336. Revisión de 15 de mayo de 2020.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b891bd9f-fdb8-4862-89c5-ecdd700398a3'),
    'AEMPS Anafranil': dict(clave='N21', txt='Agencia Española de Medicamentos y Productos Sanitarios. Anafranil 25 mg (clomipramina), ficha técnica, n.º de registro 44656. Autorización de junio de 1967; revisión de octubre de 2026.',
        url='https://cima.aemps.es/cima/dochtml/ft/44656/FT_44656.html'),
    'AEMPS Tryptizol': dict(clave='N22', txt='Agencia Española de Medicamentos y Productos Sanitarios. Tryptizol 25 mg (amitriptilina), ficha técnica, n.º de registro 37130. Revisión de enero de 2025.',
        url='https://cima.aemps.es/cima/dochtml/ft/37130/FT_37130.html'),
    'AEMPS Paxtibi': dict(clave='N23', txt='Agencia Española de Medicamentos y Productos Sanitarios. Paxtibi (nortriptilina), ficha técnica, n.º de registro 41448. Revisión de febrero de 2025.',
        url='https://cima.aemps.es/cima/dochtml/ft/41448/FT_41448.html'),
    'FDA Pamelor': dict(clave='N24', txt='Food and Drug Administration. Pamelor (nortriptilina), ficha técnica, NDA 018013. Revisión de 4 de diciembre de 2024.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e17dc299-f52d-414d-ab6e-e809bd6f8acb'),
    'FDA Anafranil': dict(clave='N25', txt='Food and Drug Administration. Anafranil (clomipramina), ficha técnica, NDA 019906. Revisión de 26 de noviembre de 2024.',
        url='https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4074b555-7635-41a9-809d-fae3b3610059'),
    'FDA aprobaciones': dict(clave='N26', txt='Food and Drug Administration. Drugs@FDA: fechas de aprobación original. Consulta de diciembre de 2026.',
        url='https://www.accessdata.fda.gov/scripts/cder/daf/'),
    'AEMPS registro': dict(clave='N27', txt='Agencia Española de Medicamentos y Productos Sanitarios. CIMA, Centro de Información de Medicamentos: fechas de registro. Consulta de diciembre de 2026.',
        url='https://cima.aemps.es/'),
    'Ikkos 2026': dict(clave='N29', txt='Ikkos G, Becker T, editores. Psychiatry after Kraepelin. Cap. 2 (Ferrier). Cham: Springer; 2026. '
                       'Acceso abierto, CC BY 4.0. doi:10.1007/978-3-032-09475-9.', url='https://doi.org/10.1007/978-3-032-09475-9'),
    'Putman 2020': dict(clave='N30', txt='Putman HP. Rational Psychopharmacology: A Book of Clinical Skills. Washington: American Psychiatric Association Publishing; '
                        '2020. ISBN 978-1-61537-313-0.', url='https://www.appi.org'),
    'PDM-3': dict(clave='N31', txt='Lingiardi V, McWilliams N, editores. Psychodynamic Diagnostic Manual: PDM-3. 3.ª ed. Nueva York: The Guilford Press; 2026. '
                  'ISBN 978-1-4625-5871-1.', url='https://www.guilford.com'),
    'NICE NG134': dict(clave='N32', txt='National Institute for Health and Care Excellence. Depression in children and young people: identification and management. '
                       'NICE guideline NG134; 2019. Recomendaciones 1.5.3, 1.6.7, 1.6.14 y 1.6.16.', url='https://www.nice.org.uk/guidance/ng134'),
    'PNS 2020': dict(clave='N33', txt='Secretaría del Plan Nacional sobre el Sida. Abordaje del fenómeno del chemsex. Madrid: Ministerio de Sanidad; 2020, p. 18.',
                     url='https://www.sanidad.gob.es/ciudadanos/enfLesiones/enfTransmisibles/sida/chemSex/docs/CHEMSEX._ABORDAJE.pdf'),
    'Curto 2020': dict(clave='N34', txt='Curto J, Dolengevich H, Soriano R, Belza MJ. Documento técnico: abordaje de la salud mental del usuario con prácticas de '
                       'chemsex. Madrid: MSD; 2020, p. 9. ISBN 978-84-09-25240-4.',
                       url='https://www.sanidad.gob.es/ciudadanos/enfLesiones/enfTransmisibles/sida/chemSex/docs/Abordaje_salud_mental_chemsex.pdf'),
    'NCT03866174': dict(clave='N35', txt='ClinicalTrials.gov. A Study of Psilocybin for Major Depressive Disorder. Registro NCT03866174 (Usona Institute): criterios de '
                        'exclusión. Consulta de 29 de diciembre de 2026.', url='https://clinicaltrials.gov/study/NCT03866174'),
    'AEMPS fenelzina': dict(clave='N36', txt='Agencia Española de Medicamentos y Productos Sanitarios. CIMA: búsqueda del principio activo fenelzina, sin medicamentos '
                            'registrados. Consulta de 29 de diciembre de 2026.', url='https://cima.aemps.es')}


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
        self.fuentes = fuentes
        self.finf = self.t(M0, 790, fuentes, MED, 9, GRIS, maxw=M1 - M0)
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


    def franja(self, titulo, texto, ev, fuente, t0=735):
        """Nota a todo el ancho, entre las conclusiones y las fuentes: ladillo y etiqueta a la izquierda, texto a la derecha."""
        self.t(self.finf, 790, '  |  ' + fuente, MED, 9, GRIS, maxw=M1 - self.finf)
        self.caja(M0, t0, M1, 774, BLANCO, LINEA, r=5)
        self.caja(M0, t0, M0 + 5, 774, VINO)
        self.t(M0 + 16, t0 + 17, titulo, NEG, 12, VINO, maxw=200)
        self.t(M0 + 16, t0 + 31, ev, MED, 9, SALVIA)
        w = M1 - M0 - 236
        self.parrafo(M0 + 224, t0 + 16.5, w, texto, REG, 11.2, 14.4, TINTA, 2)


def nuevo(ruta, titulo):
    registrar()
    c = canvas.Canvas(ruta, pagesize=(W, H))
    c.setTitle(titulo)
    c.setAuthor('Fernando José Segovia Vera')
    c.setSubject('Depresiones no maniacodepresivas')
    return c
