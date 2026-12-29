"""Cartas vitales de curso: volumen aparte con todas las cartas del atlas, en el orden del libro.

Uso: python3 -I compendio_cursos.py atlas.pdf salida.pdf
Portada clara con índice + glosario (p. 4) + las 30 cartas + índice en miniatura de las cartas 17–26.
Las páginas se copian del atlas sin cambios: conservan su folio, que es el de la lámina en el atlas.
"""
import io
import subprocess
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from replay import register_fonts, W, H
import pages101 as P101

CHAP = {'6': 'Curso, polaridad y residuo', '8': 'Moduladores: antidepresivos, sustancias, minorías',
        '9': 'Poblaciones especiales', '12': 'Eficacia por fase', '15': 'Cursos farmacológicos',
        '16': 'Resistencia y suicidio'}
INDEX_TITLE = 'miniaturas de las cartas vitales 17–26'


def locate(atlas):
    txt = subprocess.run(['pdftotext', '-layout', atlas, '-'], capture_output=True, text=True, check=True).stdout
    pages = txt.split('\f')
    out = []
    for t in P101.COMPENDIO:
        hits = [i + 1 for i, p in enumerate(pages) if t in p[:600] and 'CARTA VITAL' in p[:600]]
        assert hits, t
        cap = pages[hits[0] - 1][:600].split('CAP. ')[1].split(' ')[0]
        out.append((t, hits[0], cap))
    idx = [i + 1 for i, p in enumerate(pages) if INDEX_TITLE in p[:800]]
    assert idx
    return out, idx[0]


def wrap(c, s, font, size, width):
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if c.stringWidth(t, font, size) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def cover(entries, idx):
    NAVY, TEAL, INK, GRAY, BG, LINE = (HexColor(h) for h in ('#1F2A44', '#2A7F7A', '#22252B', '#5A6070', '#FBFAF6', '#C9CCD3'))
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(W, H))
    c.setFillColor(BG); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(NAVY); c.rect(0, H - 10, W, 10, stroke=0, fill=1)
    c.setFillColor(TEAL); c.setFont('Roboto-Light', 30)
    c.drawString(60, 770, 'Cartas vitales de curso')
    c.setFillColor(NAVY); c.setFont('Roboto-Medium', 15)
    c.drawString(60, 742, 'Atlas clínico-geométrico del espectro afectivo · v5.17 · las %d cartas reunidas' % len(entries))
    paras = [
        'Cada carta dibuja el curso de un caso tipo semana a semana: una barra por semana, hacia arriba la elevación y hacia abajo '
        'la depresión, con los umbrales de episodio marcados; debajo, carriles alineados con los episodios, el tratamiento, la '
        'exposición o el funcionamiento, según la lámina, y recuadros con las cifras de las fuentes.',
        'Cada lámina separa tres cosas: lo calibrado (E), que reproduce proporciones, duraciones o tasas publicadas con su clave y '
        'su año; lo esquemático (G), es decir, el orden y la forma de los episodios, que son ilustrativos; y lo que las fuentes indican para la consulta. '
        'Un paciente concreto no tiene por qué parecerse a la carta.',
        'Las claves P, N, L y D remiten a la bibliografía y al anexo del atlas; los niveles E1–E7 y los tipos de afirmación se '
        'explican en el glosario, que sigue a esta página. Cada carta conserva su folio, que es su página en el atlas.',
    ]
    y = 708
    for p in paras:
        for ln in wrap(c, p, 'Roboto-Regular', 12.5, W - 120):
            c.setFillColor(INK); c.setFont('Roboto-Regular', 12.5); c.drawString(60, y, ln); y -= 17
        y -= 8
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(60, y + 4, W - 60, y + 4)
    y -= 18
    col_x, col_w = [60, 60 + (W - 120) / 2 + 10], (W - 120) / 2 - 10
    rows = []
    last = None
    for t, pg, cap in entries:
        if cap != last:
            rows.append(('cap', 'Cap. %s · %s' % (cap, CHAP.get(cap, '')), None))
            last = cap
        rows.append(('item', t, pg))
    rows.insert([i for i, r in enumerate(rows) if r[1].startswith('Curso 19')][0], ('item', 'Índice en miniatura de las cartas 17–26', idx))
    half = (len(rows) + 1) // 2
    # el corte no deja un encabezado de capítulo solo al pie de la primera columna
    if rows[half - 1][0] == 'cap':
        half -= 1
    y0 = y
    for ci, chunk in enumerate((rows[:half], rows[half:])):
        x, y = col_x[ci], y0
        for kind, s, pg in chunk:
            if kind == 'cap':
                y -= 4
                c.setFillColor(TEAL); c.setFont('Roboto-Medium', 11.5); c.drawString(x, y, s)
                y -= 16
            else:
                c.setFillColor(INK); c.setFont('Roboto-Regular', 11)
                c.drawString(x + 8, y, s)
                c.setFillColor(GRAY)
                c.drawRightString(x + col_w, y, 'p. %d' % pg)
                y -= 15
    c.setFillColor(GRAY); c.setFont('Roboto-Regular', 10)
    c.drawString(60, 34, 'Fernando José Segovia Vera · Cartas vitales de curso · Atlas clínico-geométrico del espectro afectivo v5.17 · 19 diciembre 2026')
    c.showPage(); c.save()
    return PdfReader(io.BytesIO(buf.getvalue()))


def main(atlas, out):
    register_fonts()
    entries, idx = locate(atlas)
    ra = PdfReader(atlas)
    w = PdfWriter()
    w.add_page(cover(entries, idx).pages[0])
    w.add_page(ra.pages[3])                        # glosario y guía de lectura
    marks = []
    for t, pg, cap in entries:
        if t.startswith('Curso 19'):
            w.add_page(ra.pages[idx - 1]); marks.append(('Índice en miniatura de las cartas 17–26', len(w.pages) - 1))
        w.add_page(ra.pages[pg - 1]); marks.append(('%s (p. %d)' % (t, pg), len(w.pages) - 1))
    w.add_outline_item('Portada e índice', 0)
    w.add_outline_item('Glosario y guía de lectura', 1)
    for t, i in marks:
        w.add_outline_item(t, i)
    w.add_metadata({'/Title': 'Cartas vitales de curso · Atlas clínico-geométrico del espectro afectivo v5.17',
                    '/Author': 'Fernando José Segovia Vera'})
    w.compress_identical_objects()
    with open(out, 'wb') as f:
        w.write(f)
    print('páginas', len(w.pages), [(t[:9], pg) for t, pg, _ in entries], 'índice', idx)


if __name__ == '__main__':
    main(*sys.argv[1:3])
