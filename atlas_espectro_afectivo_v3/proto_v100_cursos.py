import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from replay import register_fonts, draw_page, W, H
import layout31 as L
import pages100 as P
register_fonts()
c = canvas.Canvas(sys.argv[1], pagesize=(W, H))
for i, f in enumerate(P.SHEETS):
    it = f(i + 1, None)
    for x in it:
        if x['k']=='text' and x['text'].startswith('FERNANDO JOSÉ'):
            x['text']='FERNANDO JOSÉ SEGOVIA VERA  ·  MODELO DEL ATLAS  ·  5 DIC 2026'
    draw_page(c, it); c.showPage()
c.save()
print('WARN', L.WARN)
for k in ['I','II']:
    for m in [False, True]:
        w,pw,sv,J = P.sequence(k,m); print(k,m,pw,sv,J, 'cambios/año', P.stats(w))
