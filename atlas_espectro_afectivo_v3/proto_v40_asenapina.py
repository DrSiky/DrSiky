"""Prototipo v4.0: renderiza solo los dos pliegos de asenapina (pages45) y sus fichas bibliográficas nuevas (refs45).

Uso:  python3 -I proto_v40_asenapina.py salida.pdf
Paginación provisional (la definitiva la asigna el build de la v4.0). Requiere fonts-roboto-unhinted.
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
import layout31 as L
from replay import register_fonts, draw_page, W, H
import build_v310 as B
import pages45 as P
from refs45 import REFS45

L.FOOT = 'FERNANDO JOSÉ SEGOVIA VERA  ·  MODELO DEL ATLAS  ·  PROTOTIPO v4.0  ·  29 NOV 2026'


def main(out):
    register_fonts()
    pages = [P.asenatime(1, 'XV'), P.asenareceptors(2, 'XV')]
    links = {}
    bib = []
    for k in range(0, len(REFS45), 5):
        n = len(pages) + 1
        it = L.new_page('Bibliografía del prototipo · %d' % (k // 5 + 1), 'P = PUBLICACIÓN / N = FUENTE NORMATIVA / L = LIBRO',
                        'Metadatos verificados en PubMed, FDA, EMA, CIMA y ClinicalTrials.gov el 29-nov-2026', n)
        for j, r in enumerate(REFS45[k:k + 5]):
            B.bib_card(it, links, n, j, r)
        pages.append(it)
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle('Atlas · prototipo v4.0 · asenapina')
    c.setAuthor('Fernando José Segovia Vera')
    for n, it in enumerate(pages, 1):
        draw_page(c, it)
        for rect, uri in links.get(n, []):
            c.linkURL(uri, tuple(rect), relative=0, thickness=0)
        c.showPage()
    c.save()
    for w in L.WARN:
        print('AVISO:', w)
    print('páginas', len(pages))


if __name__ == '__main__':
    main(sys.argv[1])
