# Volumen de revisión: breviario de texto + breviario ilustrado + cartas vitales + atlas, con separadoras y marcadores por parte.
# Uso: python3 -I volumen_revision.py  (lee y escribe en /mnt/project-files/atlas/espectro_afectivo/v40/)
import io, sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import Fit
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import register_fonts
register_fonts()
D = '/mnt/project-files/atlas/espectro_afectivo/v40/'
NAVY=(0.0627,0.149,0.2118); GRAY=(0.345,0.439,0.502); TEAL=(0.247,0.490,0.467); BG=(0.957,0.945,0.914); OCHRE=(0.71,0.545,0.263)
PARTS = [
 ('BREVIARIO_ESPECTRO_AFECTIVO_v1_11_texto.pdf', 'I', 'Breviario del espectro afectivo', 'Edición de texto · v1.11', 'Síntesis clínica del atlas capítulo a capítulo, sin figuras: pregunta clínica, tres ideas clave, lo establecido, lo propuesto, lo abierto y la lectura lámina a lámina.'),
 ('BREVIARIO_ESPECTRO_AFECTIVO_v1_11.pdf', 'II', 'Breviario del espectro afectivo', 'Edición ilustrada · v1.11', 'El mismo breviario con las figuras clave del atlas recortadas en su sitio.'),
 ('CARTAS_VITALES_CURSO_v5_17.pdf', 'III', 'Cartas vitales de curso', 'Las 37 cartas reunidas · v5.17', 'Una barra por semana, elevación hacia arriba y depresión hacia abajo, con episodios, tratamiento y cifras de las fuentes; cada carta remite a su página del atlas.'),
 ('ATLAS_v5_17.pdf', 'IV', 'Atlas clínico-geométrico del espectro afectivo', 'Edición v5.17 · 1.399 páginas más contraportada', 'Dieciséis capítulos y un apéndice; método, catálogo de dosieres, anexo de fichas técnicas, bibliografía verificada, rutas de lectura e índices.'),
]
def wrap(t, font, size, w):
    out, cur = [], ''
    for word in t.split():
        nxt = (cur + ' ' + word).strip()
        if pdfmetrics.stringWidth(nxt, font, size) > w and cur:
            out.append(cur); cur = word
        else: cur = nxt
    return out + [cur]
def divider(W, H, num, title, sub, desc, pages, start):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, H)); s = W / 419.53 if W < 600 else W / 1191 * 1.9
    c.setFillColorRGB(*BG); c.rect(0, 0, W, H, 0, 1)
    m = W * 0.1
    c.setFillColorRGB(*TEAL); c.rect(m, H * 0.62, W * 0.012, H * 0.2, 0, 1)
    x = m + W * 0.035
    c.setFillColorRGB(*OCHRE); c.setFont('Roboto-Bold', 11 * s); c.drawString(x, H * 0.79, 'PARTE %s' % num)
    c.setFillColorRGB(*NAVY); fs = 22 * s; y = H * 0.74
    for ln in wrap(title, 'Roboto-Bold', fs, W - x - m):
        c.setFont('Roboto-Bold', fs); c.drawString(x, y, ln); y -= fs * 1.2
    c.setFillColorRGB(*TEAL); c.setFont('Roboto-Medium', 12 * s); c.drawString(x, y - 4 * s, sub); y -= 30 * s
    c.setFillColorRGB(*GRAY)
    for ln in wrap(desc, 'Roboto-Regular', 9.5 * s, W - x - m):
        c.setFont('Roboto-Regular', 9.5 * s); c.drawString(x, y, ln); y -= 13.5 * s
    c.setFont('Roboto-Regular', 8.5 * s)
    c.drawString(x, H * 0.12, '%d páginas · pp. %d–%d de este volumen' % (pages, start + 1, start + pages))
    c.drawString(x, H * 0.12 - 13 * s, 'F. J. Segovia Vera · Volumen de revisión · 19 diciembre 2026')
    c.showPage(); c.save(); b.seek(0); return PdfReader(b)
w = PdfWriter()
# portada general
b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(419.53, 595.28)); c.setFillColorRGB(*BG); c.rect(0,0,419.53,595.28,0,1)
c.setFillColorRGB(*NAVY); c.setFont('Roboto-Bold', 20); c.drawString(42, 470, 'Espectro afectivo'); c.drawString(42, 446, 'Volumen de revisión')
c.setFillColorRGB(*TEAL); c.setFont('Roboto-Medium', 11); c.drawString(42, 420, 'Breviarios, cartas vitales y atlas · edición v5.17')
y = 370; c.setFont('Roboto-Regular', 9.5)
rs = [PdfReader(D + f) for f, *_ in PARTS]
pos = 1
starts = []
for (f, num, t, sub, _), r in zip(PARTS, rs):
    starts.append(pos + 1); pos += 1 + len(r.pages)
for (f, num, t, sub, _), r, st in zip(PARTS, rs, starts):
    c.setFillColorRGB(*OCHRE); c.setFont('Roboto-Bold', 9.5); c.drawString(42, y, num)
    c.setFillColorRGB(*NAVY); c.setFont('Roboto-Medium', 9.5); c.drawString(66, y, t)
    c.setFillColorRGB(*GRAY); c.setFont('Roboto-Regular', 8.5); c.drawString(66, y - 12, '%s · p. %d' % (sub, st)); y -= 34
c.setFont('Roboto-Regular', 8); c.drawString(42, 72, 'Cada parte empieza con una página separadora. Los marcadores llevan'); c.drawString(42, 60, 'a cada parte y, dentro de ella, a sus capítulos y secciones.')
c.drawString(42, 48, 'F. J. Segovia Vera · 19 diciembre 2026')
c.showPage(); c.save(); b.seek(0)
w.append(PdfReader(b)); w.add_outline_item('Portada e índice del volumen', 0, fit=Fit.fit())
for (f, num, t, sub, desc), r, st in zip(PARTS, rs, starts):
    W, H = float(r.pages[0].mediabox.width), float(r.pages[0].mediabox.height)
    dpage = len(w.pages)
    w.append(divider(W, H, num, t, sub, desc, len(r.pages), dpage + 1))
    w.append(r, outline_item='Parte %s · %s (%s)' % (num, t, sub.split(' · ')[0] if num in 'III' else sub))
    # el marcador de la parte apunta a su separadora
    top = w._root_object['/Outlines']
    last = top['/Last'].get_object()
    last[__import__('pypdf').generic.NameObject('/Dest')] = __import__('pypdf').generic.ArrayObject([w.pages[dpage].indirect_reference, __import__('pypdf').generic.NameObject('/Fit')])
    if '/A' in last: del last['/A']
w.add_metadata({'/Title': 'Espectro afectivo · volumen de revisión v5.17 (breviarios, cartas vitales y atlas)', '/Author': 'Fernando José Segovia Vera'})
w.page_mode = '/UseOutlines'
out = D + 'VOLUMEN_REVISION_ESPECTRO_AFECTIVO_v5_17.pdf'
w.write(out); print(out, len(w.pages), starts)
