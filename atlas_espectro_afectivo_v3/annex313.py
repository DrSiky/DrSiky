"""Anexo del Atlas v3.13: los trece dosieres del Atlas Glífico como fichas técnicas independientes.

Las láminas conservan su maquetación original (A4 apaisado, ampliadas a A3 por el factor √2, sin recorte).
El anexo lleva una portada general y una portada por ficha, ambas con la estética de la portada del atlas.
Fuente: anexo_dosieres_v1.pdf (207 láminas, en el orden del PDF que unió el autor el 28-11-2026);
anexo_dosieres_v1.json guarda, por lámina, el fármaco, el rótulo, el título, la fecha y la versión."""

VERSION = 'v3.13'
FECHA = '3 diciembre 2026'                          # build_v314 lo cambia a 'v3.14'
import json
import os

from layout31 import text as _text, sw
from build_v3 import H

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'anexo_dosieres_v1.pdf')
PLATES = json.load(open(os.path.join(HERE, 'anexo_dosieres_v1.json')))

KEY = {'D01': 'LITIO', 'D02': 'VALPROATO', 'D03': 'CARBAMAZEPINA', 'D04': 'LAMOTRIGINA', 'D05': 'QUETIAPINA',
       'D06': 'LURASIDONA', 'D07': 'OLANZAPINA', 'D08': 'RISPERIDONA · PALIPERIDONA', 'D09': 'ARIPIPRAZOL',
       'D10': 'CARIPRAZINA', 'D11': 'ASENAPINA', 'D12': 'ZIPRASIDONA', 'D13': 'HALOPERIDOL'}
CREAM = (0.960784, 0.929412, 0.862745)
WHITE = (1.0, 1.0, 1.0)
PALE = (0.788235, 0.843137, 0.847059)
SOFT = (0.611765, 0.690196, 0.709804)
FOLIO = (0.42, 0.47, 0.50)


def text(x, y, s, font, size, fill):
    """Como layout31.text, pero con y medida desde el borde inferior (coordenadas de la portada del atlas)."""
    return _text(x, H - y, s, font, size, fill)


S = min(1191 / 841.8898, 842 / 595.2756)          # √2: A4 apaisado → A3 apaisado


def by_dossier(dossiers):
    out = []
    for did, drug, nl, title in dossiers:
        pl = [p for p in PLATES if p['drug'] == KEY[did]]
        assert len(pl) == nl, (did, len(pl), nl)
        out.append((did, drug, title, pl))
    assert sum(len(x[3]) for x in out) == len(PLATES)
    return out


def layout(start, dossiers):
    """Secuencia del anexo a partir de la página `start`: portada general, y por ficha su portada y sus láminas."""
    seq = [('acover', None, None)]
    rng = {}
    for did, drug, title, pl in by_dossier(dossiers):
        c = start + len(seq)
        seq.append(('dcover', did, None))
        for p in pl:
            seq.append(('plate', did, p))
        rng[did] = (c, c + 1, start + len(seq) - 1)
    return seq, rng


def dates(pl):
    ds = sorted({p['date'] for p in pl}, key=lambda d: int(d.split()[0]))
    vs = sorted({p['ver'] for p in pl})
    d = ds[0].lower() if len(ds) == 1 else '%s–%s' % (ds[0].split()[0], ds[-1].lower())
    v = vs[0] if len(vs) == 1 else '%s–%s' % (vs[0], vs[-1][1:])
    return d, v


def _base(cover, keep_rule=True):
    """Fondo, barra ocre y elipses de la portada del atlas (p. 1)."""
    it = [x for x in cover if x['k'] == 'path' and (keep_rule or x['stroke'] is None)]
    return [dict(x) for x in it]


def _fit(s, font, size, width):
    if sw(s, font, size) <= width:
        return s
    while sw(s + '…', font, size) > width:
        s = s[:-1]
    return s.rstrip() + '…'


def _folio(it, n):
    s = '%d' % n
    it.append(text(1108 - sw(s, 'Roboto-Medium', 11), 40, s, 'Roboto-Medium', 11, SOFT))


def _wrap(s, font, size, width):
    out, cur = [], ''
    for w in s.split(' '):
        t = (cur + ' ' + w).strip()
        if sw(t, font, size) <= width:
            cur = t
        else:
            out.append(cur)
            cur = w
    out.append(cur)
    return out


def annex_cover(cover, n, rows, rng, front_note, links, dests):
    """rows: (did, drug, nplates). Devuelve los ítems de la portada general del anexo."""
    it = _base(cover)
    it.append(text(82.0, 740.0, 'ANEXO', 'Roboto-Light', 35.0, CREAM))
    it.append(text(82.0, 674.0, 'FICHAS TÉCNICAS', 'Roboto-Bold', 45.0, WHITE))
    it.append(text(82.0, 618.0, 'TRECE MONOTERAPIAS BIPOLARES', 'Roboto-Bold', 43.0, WHITE))
    it.append(text(82.0, 567.0, 'Dosieres monográficos del Atlas Glífico · cada ficha conserva su propia maquetación', 'Roboto-Regular', 19.0, PALE))
    y0, step = 520.0, 20.0
    for k, (did, drug, nl) in enumerate(rows):
        c, a, z = rng[did]
        y = y0 - step * k
        it.append(text(82.0, y, did, 'Roboto-Bold', 12.5, CREAM))
        it.append(text(126.0, y, drug, 'Roboto-Medium', 12.5, WHITE))
        r = 'pp. %d–%d' % (c, z)
        it.append(text(470.0 - sw(r, 'Roboto-Regular', 12), y, r, 'Roboto-Regular', 12, PALE))
        it.append(text(484.0, y, '%d láminas' % nl, 'Roboto-Regular', 11, SOFT))
        links.append(((80.0, y - 5, 560.0, y + 14), did))
    it.append(text(82.0, 189.0, 'Fernando José Segovia Vera', 'Roboto-Medium', 22.0, WHITE))
    it.append(text(82.0, 157.0, 'Anexo del Atlas clínico-geométrico del espectro afectivo · %s · %s' % (VERSION, FECHA), 'Roboto-Regular', 13.0, PALE))
    for k, ln in enumerate(_wrap(front_note, 'Roboto-Regular', 12.0, 1026)):
        it.append(text(82.0, 125.0 - 16 * k, ln, 'Roboto-Regular', 12.0, PALE))
    _folio(it, n)
    dests.append('ANEXO')
    return it


def dossier_cover(cover, n, did, drug, title, pl, rng, cited, method_page, links):
    c, a, z = rng[did]
    d, v = dates(pl)
    it = _base(cover)
    it.append(text(82.0, 740.0, 'ANEXO · FICHA TÉCNICA %s' % did, 'Roboto-Light', 35.0, CREAM))
    big = drug.upper()
    size = 45.0
    while sw(big, 'Roboto-Bold', size) > 1020:
        size -= 1
    it.append(text(82.0, 674.0, big, 'Roboto-Bold', size, WHITE))
    generic = title.lower() in (drug.lower(), (drug + ' en monoterapia').lower())
    sub = 'Monoterapia en el trastorno bipolar del adulto' if generic else title
    it.append(text(82.0, 632.0, _fit(sub, 'Roboto-Regular', 19.0, 1020), 'Roboto-Regular', 19.0, PALE))
    it.append(text(82.0, 598.0, 'Atlas Glífico · monoterapias bipolares · %s · láminas fechadas el %s · %d láminas' % (v, d, len(pl)),
                   'Roboto-Regular', 13.0, SOFT))
    # contenido: una columna hasta 17 láminas, dos si hay más
    ncol = 1 if len(pl) <= 17 else 2
    per = -(-len(pl) // ncol)
    step = min(17.0, 300.0 / per)
    colw = 560.0 if ncol == 1 else 300.0
    for k, p in enumerate(pl):
        col, row = divmod(k, per)
        x = 82.0 + col * (colw + 16)
        y = 556.0 - step * row
        lab = p['lab'].replace('ANEXO ', 'An. ')
        pg = '%d' % (a + k)
        fs = 11.0 if ncol == 1 else 9.8
        it.append(text(x, y, lab, 'Roboto-Bold', fs, CREAM))
        tx = x + (40 if ncol == 1 else 34)
        it.append(text(tx, y, _fit(p['title'], 'Roboto-Regular', fs, colw - (tx - x) - 34), 'Roboto-Regular', fs, WHITE))
        it.append(text(x + colw - sw(pg, 'Roboto-Regular', fs), y, pg, 'Roboto-Regular', fs, PALE))
        links.append(((x - 2, y - 4, x + colw + 2, y + fs), 'P%d' % (a + k)))
    it.append(text(82.0, 189.0, 'Fernando José Segovia Vera', 'Roboto-Medium', 22.0, WHITE))
    it.append(text(82.0, 157.0, 'Dosier aportado por el autor · láminas %s · pp. %d–%d del anexo del atlas %s' % (d, a, z, VERSION), 'Roboto-Regular', 13.0, PALE))
    cit = ('Citado como %s en las pp. %s del atlas.' % (did, ', '.join(cited))) if cited else 'Sin citas directas en el cuerpo del atlas.'
    note = ('%s Sus fuentes primarias no se han verificado de nuevo en esta edición (véase la p. %d); algunas curvas son redibujos '
            'aproximados de figuras publicadas, como indican las propias láminas.' % (cit, method_page))
    for k, ln in enumerate(_wrap(note, 'Roboto-Regular', 12.0, 1026)[:3]):
        it.append(text(82.0, 125.0 - 16 * k, ln, 'Roboto-Regular', 12.0, PALE))
    _folio(it, n)
    return it


def plate_overlay(n):
    s = 'ATLAS CLÍNICO-GEOMÉTRICO · ANEXO · %d' % n
    return [text(877 - sw(s, 'Roboto-Medium', 8.5) / 2, 18.0, s, 'Roboto-Medium', 8.5, FOLIO)]
