"""Volumen de revisión del espectro afectivo: breviarios, cartas vitales y los dos atlas, con marcadores y enlaces entre las partes.

Uso: python3 volumen.py dir/ salida.pdf   (dir/ contiene breviario_bipolar.pdf, breviario_depresivo.pdf, cartas.pdf, cartas.json,
atlas_bipolar.pdf y atlas_depresivo.pdf; los breviarios, con los enlaces «atlasb:N» y «atlasd:N»)
"""
import io
import json
import os
import re
import sys
from xml.sax.saxutils import escape as esc

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DictionaryObject, FloatObject, NameObject, NumberObject, Fit
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'atlas_espectro_afectivo_v3')]
from replay import register_fonts  # noqa: E402

FECHA = '31 de diciembre de 2026'
NAVY, TEAL, OCRE, BG, GRIS, TINTA, FIL, VINO, CIR = map(HexColor, ('#10263A', '#3F7D77', '#B58B43', '#F5F1E9', '#58707F', '#17343F', '#C9D1D1', '#9A3B4E', '#3B2340'))
W, H = 419.53, 595.28
# clave, archivo, número, título, color, prefijo de página, descripción
PARTES = [
    ('bb', 'breviario_bipolar.pdf', 'I', 'Breviario del espectro afectivo', TEAL, 'I-', 'Síntesis clínica del atlas bipolar, capítulo a capítulo: la pregunta clínica, las ideas clave, las figuras con su lectura y lo que se sabe.'),
    ('bd', 'breviario_depresivo.pdf', 'II', 'Breviario del espectro depresivo mayor', VINO, 'II-', 'Síntesis clínica del atlas depresivo, con el mismo orden y, en cada lámina, lo que sus fuentes indican para la consulta.'),
    ('c', 'cartas.pdf', 'III', 'Cartas vitales de curso', OCRE, 'III-', 'Cincuenta y cinco cursos dibujados en el tiempo, de la depresión unipolar a la bipolaridad resistente. Cada carta enlaza con la lámina de la que procede.'),
    ('b', 'atlas_bipolar.pdf', 'IV', 'Atlas clínico-geométrico del espectro afectivo', NAVY, 'IV-', 'Dieciséis capítulos y un apéndice, dosieres farmacológicos, bibliografía verificada, rutas de lectura e índices. En el volumen se cita como atlas bipolar.'),
    ('d', 'atlas_depresivo.pdf', 'V', 'El espectro depresivo mayor', CIR, 'V-', 'Dieciséis capítulos sobre la depresión unipolar y sus formas, índice de materias y bibliografía. En el volumen se cita como atlas depresivo.')]
# tema, capítulos del breviario bipolar, del depresivo, cartas, páginas del atlas bipolar, del depresivo
TEMAS = [
    ('Definición y límites del diagnóstico', [1], [1, 2, 3, 8], [], [(5, 68)], [(5, 19), (44, 49)]),
    ('Entre la depresión unipolar y la bipolaridad', [2, 5], [14], [22, 25], [(69, 128), (185, 238)], [(95, 95)]),
    ('Recurrencia y curso', [6], [14], [2, 4, 5, 6, 23, 25, 27], [(239, 414)], [(90, 98)]),
    ('Cronicidad: distimia y ciclotimia', [6], [6], [3, 7, 23, 24], [(242, 244)], [(32, 37)]),
    ('Melancolía', [1], [4], [8], [(15, 17), (61, 62)], [(20, 25)]),
    ('Síntomas psicóticos', [6], [5], [9, 31], [(251, 251)], [(26, 31)]),
    ('Depresión atípica', [2], [7], [10], [(113, 117)], [(39, 40)]),
    ('Estados mixtos', [4], [7], [11, 24, 26, 28, 30], [(150, 184)], [(41, 42)]),
    ('Ciclación rápida', [6, 16], [], [29, 53], [(249, 249), (820, 820)], []),
    ('Embarazo, posparto y perimenopausia', [9], [9], [13, 14, 15, 35], [(481, 481), (508, 508), (678, 678)], [(50, 56)]),
    ('Infancia y adolescencia', [9], [10], [36], [(497, 504)], [(57, 59)]),
    ('Edad avanzada', [9], [10], [16, 37], [(505, 507)], [(60, 62)]),
    ('Sustancias y enfermedad médica', [8], [11], [17, 33, 34], [(466, 495)], [(64, 71)]),
    ('Biología, herencia y biografía', [10], [13], [], [(514, 606)], [(81, 89)]),
    ('Tratamiento de la fase aguda', [11, 12], [15, 16], [39, 42, 44, 45, 49, 50, 51], [(607, 661)], [(99, 105), (109, 109), (111, 124)]),
    ('Mantenimiento y retirada', [12, 15], [15], [9, 21, 38, 41, 46, 52], [(643, 658)], [(106, 108)]),
    ('Seguridad y exposición', [13], [16], [40, 43], [(662, 683)], [(114, 117)]),
    ('Resistencia al tratamiento', [16], [16], [18, 19, 20, 53, 54, 55], [(811, 822)], [(105, 105), (123, 127)]),
    ('Riesgo de suicidio', [16], [14], [], [(823, 832)], [(96, 96)])]


def par(c, x, y, w, s, z=9, ld=None, col=TINTA, f='Roboto-Regular'):
    p = Paragraph(s, ParagraphStyle('p', fontName=f, fontSize=z, leading=ld or z * 1.38, textColor=col))
    h = p.wrap(w, 2000)[1]
    p.drawOn(c, x, y - h)
    return y - h


def hoja(ancho, alto, f):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(ancho, alto)); f(c); c.showPage(); c.save(); b.seek(0)
    return PdfReader(b)


def portada(c, osc=False):
    c.setFillColor(NAVY if osc else BG); c.rect(0, 0, W, H, 0, 1)
    cl, g = (Color(1, 1, 1), HexColor('#D9DCE0')) if osc else (NAVY, GRIS)
    if not osc:
        c.setFillColor(NAVY); c.rect(0, H - 7, W, 7, 0, 1)
    c.setFillColor(OCRE); c.rect(22, H - 236, 4, 166, 0, 1)
    c.setFillColor(HexColor('#9CC3BE') if osc else TEAL); c.setFont('Roboto-Light', 21); c.drawString(34, H - 98, 'VOLUMEN DE REVISIÓN')
    c.setFillColor(cl); c.setFont('Roboto-Bold', 25); c.drawString(34, H - 130, 'ESPECTRO AFECTIVO')
    c.setFont('Roboto-Medium', 13); c.drawString(34, H - 156, 'Depresión unipolar y trastorno bipolar')
    c.setFillColor(g); c.setFont('Roboto-Regular', 9.6)
    for k, s in enumerate(('Dos breviarios, cincuenta y cinco cartas vitales', 'y los dos atlas de los que proceden.')):
        c.drawString(34, H - 186 - 14 * k, s)
    # un curso unipolar, uno ciclotímico, uno de tipo II y uno de tipo I sobre la misma línea de tiempo
    cur = ('0-2-5-5-4-2-1000000000-2-4-5-5-3-1000000000000-1-3-5-5-4-2-1000', '12210-1-2-2-10122100-1-2-1012210-1-2-2-1001221-1-2-10122100',
           '0-2-4-5-5-4-2-1-1-1-1012320-1-3-5-5-4-3-1-1-1-1-1000-2-4-5-3-1000', '0024554200-1-3-5-5-4-2-1-10000024555310-1-2-4-5-3-1000000')
    for i, s in enumerate(cur):
        v = [int(x) for x in re.findall(r'-?\d', s)][:48]
        y = 312 - 56 * i
        st = (W - 66) / len(v)
        for k, n in enumerate(v):
            if n:
                c.setFillColor(HexColor('#BA614A' if n > 0 else '#3375A6')); c.setFillAlpha(0.35 + 0.13 * abs(n)); c.rect(34 + k * st, y, st - 0.8, n * 4.6, 0, 1)
        c.setFillAlpha(1); c.setStrokeColor(cl); c.setLineWidth(0.7); c.line(34, y, W - 32, y)
    c.setStrokeColor(FIL); c.line(34, 92, W - 32, 92)
    c.setFillColor(cl); c.setFont('Roboto-Medium', 12.5); c.drawString(34, 72, 'Fernando José Segovia Vera')
    c.setFillColor(g); c.setFont('Roboto-Regular', 7.8); c.drawString(34, 58, FECHA)


def marco(c, t, w=W, h=H):
    c.setFillColor(BG); c.rect(0, 0, w, h, 0, 1); c.setFillColor(NAVY); c.rect(0, h - 5, w, 5, 0, 1)
    c.setFont('Roboto-Bold', 15.5); c.drawString(34, h - 54, t)


def separadora(c, w, h, q, n, ini):
    k, _, num, tit, col, pre, desc = q
    e = 1 if w < 600 else 1.75
    c.setFillColor(BG); c.rect(0, 0, w, h, 0, 1)
    c.setFillColor(col); c.rect(0, h - 7 * e, w, 7 * e, 0, 1); c.rect(w * 0.1, h * 0.56, 4 * e, h * 0.22, 0, 1)
    x = w * 0.1 + 16 * e
    c.setFillColor(col); c.setFont('Roboto-Light', 17 * e); c.drawString(x, h * 0.75, 'PARTE ' + num)
    y = par(c, x, h * 0.735, w * 0.86 - x, esc(tit), 21 * e, 26 * e, NAVY, 'Roboto-Bold')
    par(c, x, y - 12 * e, min(w * 0.9 - x, 520), esc(desc), 9.6 * e, 14 * e, GRIS)
    c.setFillColor(GRIS); c.setFont('Roboto-Regular', 8.4 * e)
    c.drawString(x, h * 0.1, '%s páginas, de la %s a la %s del volumen' % (miles(n), miles(ini), miles(ini + n - 1)))


def miles(n):
    return '{:,}'.format(n).replace(',', '.') if n > 9999 else str(n)


def main(dir_, salida):
    register_fonts()
    R = {q[0]: PdfReader(os.path.join(dir_, q[1])) for q in PARTES}
    cartas = json.load(open(os.path.join(dir_, 'cartas.json')))
    PRE = 4
    ini, p = {}, PRE
    for q in PARTES:
        ini[q[0]] = p + 1                       # índice (desde 0) de la primera página de la parte; la anterior es la separadora
        p += 1 + len(R[q[0]].pages)
    total = p + 1

    def cap(k):
        out = {}
        for o in R[k].outline:
            if not isinstance(o, list):
                m = re.match(r'Capítulo (\d+) ·', o.title)
                if m:
                    out[int(m.group(1))] = R[k].get_destination_page_number(o)
        return out
    caps = {'bb': cap('bb'), 'bd': cap('bd')}
    ir = lambda k, n: 'ir:%d' % (ini[k] + n)    # n, índice de página dentro de la parte
    a = lambda u, t, col='#3F7D77': '<a href="%s" color="%s">%s</a>' % (u, col, t)

    def contenido(c):
        marco(c, 'Contenido')
        y = H - 78
        for q in PARTES:
            k, _, num, tit, col, pre, desc = q
            c.setFillColor(col); c.rect(34, y - 58, 3, 58, 0, 1)
            y0 = y
            y = par(c, 46, y, 270, a(ir(k, -1), 'Parte %s · %s' % (num, esc(tit)), col.hexval().replace('0x', '#')), 10.6, 13.6, NAVY, 'Roboto-Bold')
            y = par(c, 46, y - 2, 300, esc(desc), 8.3, 11.2, GRIS)
            par(c, 352, y0, 60, 'p. %d' % ini[k], 9.6, 13, NAVY, 'Roboto-Medium')
            y = min(y, y0 - 58) - 16
        c.setStrokeColor(FIL); c.line(34, y, W - 32, y)
        y -= 12
        for s in ('<b>Folios.</b> Cada obra conserva la numeración impresa de sus páginas. Los lectores de PDF muestran además un folio con el número de la parte: IV-248 es la página 248 del atlas bipolar.',
                  '<b>Enlaces.</b> En los breviarios, los números de página del atlas llevan a la lámina, y las claves de las fuentes, a su ficha. En cada carta, la referencia al atlas lleva a la lámina de origen.',
                  '<b>Correspondencias.</b> Las dos páginas siguientes reúnen, por temas clínicos, dónde se trata cada asunto en las cinco partes.'):
            y = par(c, 34, y, W - 66, s.replace('<b>', '<font name="Roboto-Bold">').replace('</b>', '</font>'), 8.6, 11.8) - 5

    def corresp(filas, tit):
        def f(c):
            marco(c, tit)
            y = H - 66
            if filas[0] is TEMAS[0]:
                y = par(c, 34, y, W - 66, 'Los capítulos son los de cada breviario; las páginas, las de cada atlas. Cada número es un enlace.', 8.6, 11.8, GRIS) - 6
            th = ParagraphStyle('th', fontName='Roboto-Bold', fontSize=7.4, leading=9.2, textColor=NAVY)
            td = ParagraphStyle('td', fontName='Roboto-Regular', fontSize=8, leading=10.6, textColor=TINTA)
            tt = ParagraphStyle('tt', parent=td, fontName='Roboto-Medium')
            rg = lambda k, l: ', '.join(a(ir(k, x - 1), '%d–%d' % (x, z) if z > x else str(x)) for x, z in l) or '–'
            d = [[Paragraph(x, th) for x in ('Tema', 'Breviario bipolar', 'Breviario depresivo', 'Cartas', 'Atlas bipolar', 'Atlas depresivo')]]
            for t, b1, b2, ca, p1, p2 in filas:
                d.append([Paragraph(t, tt), Paragraph(', '.join(a('ir:%d' % (ini['bb'] + caps['bb'][n]), 'cap. %d' % n) for n in b1) or '–', td),
                          Paragraph(', '.join(a('ir:%d' % (ini['bd'] + caps['bd'][n]), 'cap. %d' % n) for n in b2) or '–', td),
                          Paragraph(', '.join(a(ir('c', cartas[n - 1]['pagina'] - 1), str(n)) for n in ca) or '–', td), Paragraph(rg('b', p1), td), Paragraph(rg('d', p2), td)])
            tb = Table(d, colWidths=[100, 50, 54, 52, 52, 45.5])
            tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LINEBELOW', (0, 0), (-1, 0), 0.9, TEAL), ('LINEBELOW', (0, 1), (-1, -1), 0.4, FIL), ('LEFTPADDING', (0, 0), (-1, -1), 2),
                                    ('RIGHTPADDING', (0, 0), (-1, -1), 4), ('TOPPADDING', (0, 0), (-1, -1), 4.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
            h = tb.wrap(W - 66, 2000)[1]
            assert y - h > 36, (tit, y - h)
            tb.drawOn(c, 34, y - h)
        return f

    w = PdfWriter()
    for t, f in (('Portada', portada), ('Contenido', contenido), ('Correspondencias por tema', corresp(TEMAS[:10], 'Correspondencias por tema')), (None, corresp(TEMAS[10:], 'Correspondencias por tema'))):
        w.append(hoja(W, H, f), import_outline=False)
        if t:
            w.add_outline_item(t, len(w.pages) - 1, fit=Fit.fit())
    for q in PARTES:
        k, r = q[0], R[q[0]]
        ww, hh = float(r.pages[0].mediabox.width), float(r.pages[0].mediabox.height)
        w.append(hoja(ww, hh, lambda c: separadora(c, ww, hh, q, len(r.pages), ini[k] + 1)), import_outline=False)
        w.append(r, outline_item='Parte %s · %s' % (q[2], q[3]))
        ult = w._root_object['/Outlines']['/Last'].get_object()
        if '/A' in ult:
            del ult['/A']
        ult[NameObject('/Dest')] = ArrayObject([w.pages[ini[k] - 1].indirect_reference, NameObject('/Fit')])
        ult[NameObject('/Count')] = NumberObject(-abs(int(ult.get('/Count', 0))))
        assert len(w.pages) == ini[k] + len(r.pages), (k, len(w.pages), ini)
    w.append(hoja(W, H, lambda c: portada(c, True)), import_outline=False)
    assert len(w.pages) == total

    def destino(an, i):
        an[NameObject('/Dest')] = ArrayObject([w.pages[i].indirect_reference, NameObject('/Fit')])
        if '/A' in an:
            del an['/A']
    n = {}
    for pg in w.pages:
        for x in pg.get('/Annots') or []:
            an = x.get_object()
            u = str(an.get('/A', {}).get('/URI', '')) if '/A' in an else ''
            m = re.fullmatch(r'(atlasb|atlasd|ir):(\d+)', u)
            if m:
                k, v = m.group(1), int(m.group(2))
                if k != 'ir':
                    k = k[-1]
                    assert 1 <= v <= len(R[k].pages), u
                    v = ini[k] + v - 1
                destino(an, v)
                n[m.group(1)] = n.get(m.group(1), 0) + 1
    for e in cartas:
        pg = w.pages[ini['c'] + e['pagina'] - 1]
        alto = float(pg.mediabox.height)
        x0, t0, x1, t1 = e['rect']
        y0, y1 = sorted((alto - t0, alto - t1)) if e.get('arriba', RECT_DESDE_ARRIBA) else (t0, t1)
        an = DictionaryObject({NameObject('/Type'): NameObject('/Annot'), NameObject('/Subtype'): NameObject('/Link'), NameObject('/Border'): ArrayObject([NumberObject(0)] * 3),
                               NameObject('/Rect'): ArrayObject([FloatObject(round(v, 2)) for v in (x0, y0, x1, y1)])})
        destino(an, ini[e['atlas'].lower()] + e['destino'] - 1)
        if '/Annots' not in pg:
            pg[NameObject('/Annots')] = ArrayObject()
        pg['/Annots'].get_object().append(w._add_object(an))
    for q in PARTES:
        k = q[0]
        w.set_page_label(ini[k] - 1, ini[k] - 1, prefix='Parte ' + q[2])
        w.set_page_label(ini[k], ini[k] + len(R[k].pages) - 1, style='/D', prefix=q[5], start=1)
    w.set_page_label(0, PRE - 1, style='/r')
    w.set_page_label(total - 1, total - 1, prefix='Contraportada')
    w.add_metadata({'/Title': 'Volumen de revisión: espectro afectivo (depresión unipolar y trastorno bipolar)', '/Author': 'Fernando José Segovia Vera'})
    w.page_mode = '/UseOutlines'
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    w.write(salida)
    print(salida, total, 'páginas', ini, n)


RECT_DESDE_ARRIBA = False
if __name__ == '__main__':
    main(*sys.argv[1:3])
