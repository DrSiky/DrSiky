"""Une el breviario (edición de texto, --fusion) y el atlas en un solo volumen.

Uso: python3 -I fusion.py breviario.pdf atlas.pdf brev.json salida.pdf
Enlaza en el breviario cada «p. N» y cada número de lámina con la página N del atlas, y cada clave P/N/L con su ficha
en la bibliografía del atlas (D## con su ficha técnica en el anexo). Marcadores y numeración: B1… para el breviario y
la numeración propia del atlas a continuación.
"""
import html, json, re, subprocess, sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DictionaryObject, FloatObject, NameObject, NumberObject


def words(pdf, a=None, b=None):
    cmd = ['pdftotext', '-bbox'] + (['-f', str(a), '-l', str(b)] if a else []) + [pdf, '-']
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    page = (a or 1) - 1
    for line in out.splitlines():
        if line.lstrip().startswith('<page'):
            page += 1
        m = re.search(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', line)
        if m:
            yield page, float(m[1]), float(m[2]), float(m[3]), float(m[4]), html.unescape(m[5])


def keymap(atlas, d):
    km = {}
    for pg, x0, y0, x1, y1, w in words(atlas, d['bib'][0], d['bib'][1]):
        if re.fullmatch(r'[PNL]\d{1,4}', w) and y0 > 60 and w not in km:
            km[w] = pg
    txt = subprocess.run(['pdftotext', '-layout', '-f', str(d['annex'][0]), '-l', str(d['annex'][0]), atlas, '-'],
                         capture_output=True, text=True).stdout
    for k, a in re.findall(r'(D\d{2})\s.*?pp\.\s*(\d+)', txt):
        km[k] = int(a)
    return km


KEY = re.compile(r'^[\[\(«]*([PNLD]\d{1,4})(?:[–-][PNLD]?\d{1,4})?[\],.;:\)»]*$')
NUM = re.compile(r'^[\[\(]*(\d{1,4})(?:[–-]\d{1,4})?[\],.;:\)»]*$')


def main(brev, atlas, data, out):
    d = json.load(open(data))
    km = keymap(atlas, d)
    rb, ra = PdfReader(brev), PdfReader(atlas)
    B, A = len(rb.pages), len(ra.pages)
    w = PdfWriter()
    w.append(rb, outline_item='Breviario del espectro afectivo')
    w.append(ra, outline_item='Atlas clínico-geométrico del espectro afectivo')
    links = {'clave': 0, 'página': 0}
    prev = None
    for pg, x0, y0, x1, y1, t in words(brev):
        if pg < 3:  # portada, «cómo se usa» antes del índice: solo enlaces del cuerpo
            prev = t
            continue
        H = float(rb.pages[pg - 1].mediabox.height)
        target = None
        m = KEY.match(t)
        if m and m[1] in km:
            target, kind = km[m[1]], 'clave'
        else:
            n = NUM.match(t)
            if n and prev in ('p.', 'pp.', 'P.', 'PP.') and 1 <= int(n[1]) <= A:
                target, kind = int(n[1]), 'página'
            elif n and x0 < 40 and 4 <= int(n[1]) <= d['last']:  # número de lámina en «Lámina a lámina»
                target, kind = int(n[1]), 'página'
        if target:
            ann = DictionaryObject({
                NameObject('/Type'): NameObject('/Annot'), NameObject('/Subtype'): NameObject('/Link'),
                NameObject('/Rect'): ArrayObject([FloatObject(v) for v in (x0, H - y1, x1, H - y0)]),
                NameObject('/Border'): ArrayObject([NumberObject(0)] * 3),
                NameObject('/Dest'): ArrayObject([w.pages[B + target - 1].indirect_reference, NameObject('/Fit')])})
            page = w.pages[pg - 1]
            if '/Annots' not in page:
                page[NameObject('/Annots')] = ArrayObject()
            page['/Annots'].append(w._add_object(ann))
            links[kind] += 1
        prev = t
    w.set_page_label(0, B - 1, style='/D', prefix='B', start=1)
    w.set_page_label(B, B + A - 2, style='/D', start=1)
    w.set_page_label(B + A - 1, B + A - 1, prefix='Contraportada')
    w.add_metadata({'/Title': 'Breviario y Atlas clínico-geométrico del espectro afectivo', '/Author': 'Fernando José Segovia Vera'})
    w.compress_identical_objects()
    with open(out, 'wb') as f:
        w.write(f)
    print('páginas', B, '+', A, '=', B + A, 'enlaces', links)


if __name__ == '__main__':
    main(*sys.argv[1:5])
