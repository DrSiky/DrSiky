"""Motor de dibujo de las cartas vitales de curso (A3 apaisado, figura dominante).

Cada carta recibe una especificación (dict): semanas, trayectoria alternativa, fases, intervenciones, carriles, dos series de
datos y tres comentarios (calibrado, esquemático, lectura clínica). Las coordenadas verticales se cuentan desde arriba.
"""
import re
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'atlas_espectro_afectivo_v3'))
from reportlab.pdfbase.pdfmetrics import stringWidth as SW
from reportlab.lib.colors import Color, HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

W, H = 1191.0, 842.0
R, M, B, LT = 'Roboto-Regular', 'Roboto-Medium', 'Roboto-Bold', 'Roboto-Light'
BG, NAVY, TEAL, INK, GRAY, LINE = (HexColor(x) for x in ('#FBFAF6', '#1F2A44', '#2A7F7A', '#22252B', '#4F5563', '#C9CCD3'))
CIRUELA = HexColor('#5A3560')
DEPC, DEPL, ELEC, ELEL = (0.20, 0.46, 0.65), (0.62, 0.76, 0.86), (0.72, 0.38, 0.28), (0.90, 0.70, 0.62)
MIXC, MIXL, EUTC, GHOST = (0.47, 0.37, 0.56), (0.78, 0.71, 0.84), (0.86, 0.88, 0.88), (0.30, 0.32, 0.34)
LEV = {'lo': 0.13, 'hi': 0.25, 'sub': 0.30, 'men': 0.63, 'may': 1.0}
AVISOS = []


def col(x):
    return x if not isinstance(x, (tuple, list)) else Color(*x)


class Pag:
    def __init__(self, c):
        self.c = c

    def rect(self, x0, t0, x1, t1, fill=None, stroke=None, lw=0.6, r=0, alpha=1):
        c = self.c
        c.saveState()
        if fill is not None:
            c.setFillColor(col(fill)); c.setFillAlpha(alpha)
        if stroke is not None:
            c.setStrokeColor(col(stroke)); c.setLineWidth(lw)
        a = (x0, H - t1, x1 - x0, t1 - t0)
        (c.roundRect(*a, r, stroke=int(stroke is not None), fill=int(fill is not None)) if r else
         c.rect(*a, stroke=int(stroke is not None), fill=int(fill is not None)))
        c.restoreState()

    def line(self, x0, t0, x1, t1, stroke=INK, lw=0.8, dash=None):
        c = self.c
        c.saveState(); c.setStrokeColor(col(stroke)); c.setLineWidth(lw)
        if dash:
            c.setDash(*([dash, 0]))
        c.line(x0, H - t0, x1, H - t1); c.restoreState()

    def poly(self, pts, stroke=None, lw=1.6, fill=None, alpha=1, dash=None):
        c = self.c
        c.saveState()
        p = c.beginPath(); p.moveTo(pts[0][0], H - pts[0][1])
        for x, t in pts[1:]:
            p.lineTo(x, H - t)
        if fill is not None:
            p.close(); c.setFillColor(col(fill)); c.setFillAlpha(alpha)
        if stroke is not None:
            c.setStrokeColor(col(stroke)); c.setLineWidth(lw)
        if dash:
            c.setDash(dash, 0)
        c.drawPath(p, stroke=int(stroke is not None), fill=int(fill is not None)); c.restoreState()

    def text(self, x, t, s, f=R, z=11, color=INK, al='l'):
        w = SW(s, f, z)
        x = x - w if al == 'r' else x - w / 2 if al == 'c' else x
        self.c.setFillColor(col(color)); self.c.setFont(f, z); self.c.drawString(x, H - t, s)
        return x, x + w

    def par(self, x0, t0, x1, s, z=11, lead=None, color=INK, f=R, draw=True):
        st = ParagraphStyle('p', fontName=f, fontSize=z, leading=lead or z * 1.27, textColor=col(color))
        p = Paragraph(s, st)
        _, h = p.wrap(x1 - x0, 2000)
        if draw:
            p.drawOn(self.c, x0, H - t0 - h)
        return t0 + h


def esc(s):
    s = re.sub(r'(?<=\d) (?=%)|(?<=\bp\.) (?=\d)|(?<=\bpp\.) (?=\d)|(?<=\bp) (?=[=<])|(?<=[=<≥≤]) (?=\d)', '\u00a0', s)
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def partir(s, f, z, w):
    out, cur = [], ''
    for p in s.split():
        n = (cur + ' ' + p).strip()
        if SW(n, f, z) > w and cur:
            out.append(cur); cur = p
        else:
            cur = n
    return out + [cur]


def fila_libre(filas, a, b, sep=8):
    for i, f in enumerate(filas):
        if all(b + sep <= x0 or a >= x1 + sep for x0, x1 in f):
            f.append((a, b)); return i
    filas.append([(a, b)]); return len(filas) - 1


POLOS = [('asx', 'sin síntomas', EUTC), ('dep', 'depresión', DEPC), ('ele', 'elevación', ELEC), ('mix', 'mixto', MIXC)]


def reparto(weeks):
    n = {'asx': 0, 'dep': 0, 'ele': 0, 'mix': 0}
    for w in weeks:
        p = w[0] if w[1] else 'asx'
        n[{'depx': 'mix', 'elex': 'mix'}.get(p, p)] += 1
    return n


def dec(v):
    return ('%.1f' % v).replace('.', ',').replace(',0', '')


def barras(g, x0, step, eje, up, dn, weeks):
    for i, w in enumerate(weeks):
        pol, s = w[0], w[1]
        if pol == 'asx' or s is None:
            continue
        a, b = x0 + i * step, x0 + (i + 1) * step + 0.12
        l = LEV[s]
        if pol in ('dep', 'depx'):
            g.rect(a, eje, b, eje + l * dn, DEPL if s in ('sub', 'lo') else DEPC)
            if pol == 'depx':
                g.rect(a, eje - LEV['sub'] * 0.8 * up, b, eje, MIXL)
        elif pol in ('ele', 'elex'):
            g.rect(a, eje - l * up, b, eje, ELEL if s in ('sub', 'lo') else ELEC)
            if pol == 'elex':
                g.rect(a, eje, b, eje + LEV['sub'] * 0.8 * dn, MIXL)
        else:
            g.rect(a, eje - l * up, b, eje, MIXC)
            g.rect(a, eje, b, eje + (LEV['men'] if s == 'may' else l) * dn, MIXC)


def fantasma(g, x0, step, eje, up, dn, alt, color=GHOST, lw=1.9):
    pts = []

    def suelta():
        if len(pts) > 1:
            g.poly(pts, stroke=color, lw=lw, dash=[6, 3])
        pts.clear()
    for i, w in enumerate(alt):
        if w is None:
            suelta(); continue
        l = 0 if w[0] == 'asx' or w[1] is None else LEV[w[1]]
        t = eje + l * dn if w[0] in ('dep', 'depx') else eje - l * up
        pts.extend([(x0 + i * step, t), (x0 + (i + 1) * step, t)])
    suelta()


def carril(g, x0, x1, t, h, step, L, titulo):
    c = L.get('color', TEAL)
    ls = partir(L['label'], B, 9.6, x0 - 60)
    g.text(x0 - 10, t + 13, L['label'], B, 9.6 if len(ls) == 1 else 8.4, INK, 'r')
    if L.get('sub'):
        g.text(x0 - 10, t + 26, L['sub'], R, 9.4 if SW(L['sub'], R, 9.4) < x0 - 60 else 8.4, GRAY, 'r')
    g.rect(x0, t, x1, t + h, (1, 1, 1), LINE, 0.5, 2)
    notas = []

    def nota(i, s):
        w = SW(s, M, 9.6)
        x = min(x0 + (i + 0.5) * step + 4, x1 - w - 4)
        notas.append((x, s, w))
    if L['kind'] == 'curve':
        v = L['values']
        yy = [t + h - 3 - q * (h - 6) for q in v]
        if 'band' in L:
            lo, hi, bl = L['band']
            g.rect(x0, t + h - 3 - hi * (h - 6), x1, t + h - 3 - lo * (h - 6), c, alpha=0.12)
        pts = [(x0 + (i + 0.5) * step, y) for i, y in enumerate(yy)]
        g.poly([(pts[0][0], t + h - 1)] + pts + [(pts[-1][0], t + h - 1)], fill=c, alpha=0.18)
        g.poly(pts, stroke=c, lw=2)
        if L.get('values2'):
            pts = [(x0 + (i + 0.5) * step, t + h - 3 - q * (h - 6)) for i, q in enumerate(L['values2'])]
            g.poly(pts, stroke=GHOST, lw=1.6, dash=[5, 3])
        if 'band' in L and bl:
            w = SW(bl, R, 9.2)
            bx = x0 + 5 if L.get('band_left') else x1 - 5 - w
            g.rect(bx - 2, t + h - 13, bx + w + 2, t + h - 2, (1, 1, 1), alpha=0.75)
            g.text(bx, t + h - 4.5, bl, R, 9.2, GRAY)
        for i, s in L.get('notes', ()):
            nota(i, s)
    elif L['kind'] == 'ribbon':
        segs = L['segs']
        for j, sg in enumerate(segs):
            a, b, s = sg[:3]
            cc = sg[3] if len(sg) > 3 else c
            xa, xb = x0 + a * step, x0 + b * step
            g.rect(xa, t + 4, xb, t + h - 4, cc, r=3)
            lum = sum(k * q for k, q in zip((.3, .59, .11), (col(cc).red, col(cc).green, col(cc).blue)))
            tc = INK if lum > 0.66 else (1, 1, 1)
            for z in (10.6, 10, 9.4, 9):
                if SW(s, M, z) < xb - xa - 8:
                    g.text(xa + 5, t + h / 2 + z * 0.36, s, M, z, tc); break
            else:
                for z in (9.4, 8.8, 8.4):
                    ll = partir(s, M, z, xb - xa - 6)
                    if len(ll) <= 2 and max(SW(q, M, z) for q in ll) <= xb - xa - 5:
                        for k, q in enumerate(ll):
                            g.text(xa + 4, t + h / 2 - 2 + k * (z + 1), q, M, z, tc)
                        break
                else:
                    lim = min([x0 + q[0] * step for q in segs if q[0] >= b] + [x1])
                    if s and SW(s, M, 9.4) < lim - xb - 6:
                        g.text(xb + 4, t + h / 2 + 3.5, s, M, 9.4, INK)
                    elif s:
                        AVISOS.append((titulo, 'cinta', s))
        for i, s in L.get('notes', ()):
            nota(i, s)
    else:
        for i, q in enumerate(L['flags']):
            if q:
                g.rect(x0 + i * step, t + 5, x0 + (i + 1) * step + 0.1, t + h - 5, c)
        if not any(L['flags']) and L.get('empty'):
            g.text(x0 + 8, t + h / 2 + 4, L['empty'], R, 10, GRAY)
        for i, s in L.get('notes', ()):
            nota(i, s)
    fin = -1e9
    for x, s, w in sorted(notas):
        if x < fin + 6:
            AVISOS.append((titulo, 'nota de carril solapada', s))
        fin = x + w
        g.rect(x - 2, t + 2, x + w + 2, t + 14.5, (1, 1, 1), alpha=0.82)
        g.text(x, t + 12, s, M, 9.6, INK)


def figura(g, S, t0, t1, x0=176.0, x1=1131.0):
    """Dibuja la carta entre t0 y t1."""
    weeks = S['weeks']
    n = len(weeks)
    step = (x1 - x0) / float(n)
    tit = S['title']
    g.rect(48, t0, 1143, t1, (1, 1, 1), LINE, 0.7, 5)
    g.text(62, t0 + 18, S['ptitle'], B, 11.6, S.get('acc', NAVY))
    lanes = S.get('lanes', [])
    fases, evs, filas_f, filas_e = [], [], [], []
    for ph in S.get('phases', ()):
        a, b, s = ph[:3]
        xa, xb = x0 + a * step + 1, x0 + b * step - 1
        z = 10.8 if SW(s, M, 10.8) <= xb - xa + 30 else 9.8
        w = SW(s, M, z)
        xl = min(xa, x1 - w)
        fases.append((fila_libre(filas_f, min(xl, xa), max(xb - 8, xl + w)), xa, xb, xl, s, z))
    for ev in S.get('events', ()):
        i, s = ev[0], ev[1]
        xx = x0 + i * step
        if not s:
            evs.append((0, xx, xx, s)); continue
        w = SW(s, B, 10)
        xl = xx + 4 if xx + 4 + w < x1 else xx - 4 - w
        evs.append((fila_libre(filas_e, xl, xl + w, 5), xx, xl, s))
    lh = S.get('lh') or (36.0 if len(lanes) < 3 else 30.0)
    top = t0 + 26 + 17 * len(filas_f) + 13 * len(filas_e) + 5
    leg = t1 - 32
    abajo = leg - 14 - len(lanes) * (lh + 6) - 21
    todo = list(weeks) + [w for w in (S.get('ghost') or []) if w]
    hay_up = any(w[1] and w[0] in ('ele', 'elex', 'mix', 'depx') for w in todo) or S.get('ambos')
    hay_dn = any(w[1] and w[0] in ('dep', 'depx', 'mix', 'elex') for w in todo) or S.get('ambos')
    solo = {w[0] for w in todo if w[1]}
    esp = abajo - top
    if hay_up and hay_dn:
        fu = 0.36 if solo <= {'dep', 'depx'} else 0.5
    else:
        fu = 0.93 if hay_up else 0.05 if hay_dn else 0.5
    up, dn = esp * fu, esp * (1 - fu)
    if hay_up and hay_dn:       # el polo elevado ocupa solo los niveles que se dibujan
        alto = max(LEV[s] for s, _ in S.get('up', (('may', ''),)))
        parte = esp * (0.5 if alto > 0.9 else 0.42 if alto > 0.5 else 0.24)
        up, dn = parte / alto, esp - parte
        eje = top + parte
    else:
        eje = top + up
    if fu == 0.05:
        up = 0
    if fu == 0.93:
        dn = 0
    thr = S.get('thr', ('hypo', 'mania', 'dep'))
    if up:
        for s, lab in S.get('up', (('sub', 'subsindrómica'), ('men', 'hipomanía'), ('may', 'manía'))):
            lo = {'sub': 0, 'men': LEV['sub'], 'may': LEV['men']}[s]
            g.line(x0, eje - LEV[s] * up, x1, eje - LEV[s] * up, LINE, 0.6)
            g.text(x0 - 10, eje - (lo + LEV[s]) / 2 * up + 4, lab, R, 10.4, ELEC, 'r')
    if dn:
        for s, lab in (('sub', 'subsindrómica'), ('men', 'depresión menor'), ('may', 'depresión mayor')):
            lo = {'sub': 0, 'men': LEV['sub'], 'may': LEV['men']}[s]
            g.line(x0, eje + LEV[s] * dn, x1, eje + LEV[s] * dn, LINE, 0.6)
            g.text(x0 - 10, eje + (lo + LEV[s]) / 2 * dn + 4, lab, R, 10.4, DEPC, 'r')
    g.text(x0 - 10, eje + 4 if up and dn else eje + (-2 if dn else 10), 'eutimia', M, 10.4, GRAY, 'r')
    barras(g, x0, step, eje, up, dn, weeks)
    um = []
    if up and 'hypo' in thr:
        g.line(x0, eje - LEV['sub'] * up, x1, eje - LEV['sub'] * up, ELEC, 1.1, [5, 4]); um.append((ELEC, [5, 4], 'umbral de hipomanía'))
    if up and 'mania' in thr:
        g.line(x0, eje - LEV['men'] * up, x1, eje - LEV['men'] * up, ELEC, 1.1, [1.5, 2.5]); um.append((ELEC, [1.5, 2.5], 'umbral de manía'))
    if dn and 'dep' in thr:
        g.line(x0, eje + LEV['men'] * dn, x1, eje + LEV['men'] * dn, DEPC, 1.1, [5, 4]); um.append((DEPC, [5, 4], 'umbral de depresión mayor'))
    g.line(x0, eje, x1, eje, INK, 1.2)
    if S.get('ghost'):
        assert len(S['ghost']) == n, tit
        fantasma(g, x0, step, eje, up, dn, S['ghost'], S.get('ghost_col', GHOST))
        um.append((S.get('ghost_col', GHOST), [6, 3], S['ghost_lab']))
    for f, xa, xb, xl, s, z in fases:
        t = t0 + 26 + 17 * (f + 1)
        g.line(xa, t, xb, t, NAVY, 0.9); g.line(xa, t, xa, t + 4, NAVY, 0.9); g.line(xb, t, xb, t + 4, NAVY, 0.9)
        g.text(xl, t - 4, s, M, z, NAVY)
    tb = eje + (dn or 14) + 3
    unit, size, fmt = S.get('ticks', ('interval', 52, 'año %d'))
    k = int(round(n / float(size)))
    ult = -99
    for j in range(k + 1):
        xx = x0 + min(n, j * size) * step
        g.line(xx, tb, xx, tb + 5, GRAY, 0.8)
        if unit == 'interval' and j < k:
            g.text(x0 + min(n, (j + 0.5) * size) * step, tb + 14, fmt % (j + 1), R, 10, GRAY, 'c')
        elif unit != 'interval' and j and j % S.get('every', 1) == 0:
            lab = fmt % (round(j * size) if S.get('mult') else j * S.get('paso', 1))
            if xx - ult > SW(lab, R, 10) + 6:
                g.text(min(xx, x1 - SW(lab, R, 10) / 2 + 6), tb + 14, lab, R, 10, GRAY, 'c'); ult = xx
    lt = tb + 20
    for L in lanes:
        carril(g, x0, x1, lt, lh, step, L, tit)
        lt += lh + 6
    fin = lt - 6 if lanes else tb
    for f, xx, xl, s in evs:
        t = t0 + 26 + 17 * len(filas_f) + 13 * (f + 1)
        g.line(xx, t - 9 if s else top - 2, xx, tb + 4, INK, 1, [2, 2])
        if fin > tb + 20:
            g.line(xx, tb + 19, xx, fin, INK, 1, [2, 2])
        if s:
            g.text(xl, t, s, B, 10, INK)
    puestas = []
    for i, s, donde in S.get('notes', ()):
        w = SW(s, M, 10)
        x = min(x0 + (i + 0.5) * step + 3, x1 - w - 3)
        if donde == 'up':
            t = (top + 12) if up else eje - 4
        else:
            t = eje + dn - 5 if dn else eje + 11
        while any(abs(t - q) < 12 and x < b and a < x + w for q, a, b in puestas):
            t += 12 if donde == 'up' else -12
        puestas.append((t, x, x + w))
        g.rect(x - 2, t - 10, x + w + 2, t + 3, (1, 1, 1), alpha=0.85)
        g.text(x, t, s, M, 10, INK)
    # leyenda y reparto del tiempo dibujado
    xx = 62.0
    t = leg
    for cc, d, s in um:
        g.line(xx, t - 3.5, xx + 24, t - 3.5, cc, 1.3, d)
        g.text(xx + 28, t, s, R, 9.8, GRAY); xx += 28 + SW(s, R, 9.8) + 14
    for kd, cc, d, s in S.get('legend', []):
        g.rect(xx, t - 9, xx + 11, t + 1, cc, r=1.5)
        g.text(xx + 15, t, s, R, 9.8, GRAY); xx += 15 + SW(s, R, 9.8) + 14
    gn = S.get('gnote', '')
    gn = gn[4:] if gn.startswith('G · ') else gn
    if gn:
        gn = gn[0].upper() + gn[1:]
        if xx + SW(gn, R, 9.8) < 1131:
            g.text(1131, t, gn, R, 9.8, GRAY, 'r')
        else:
            AVISOS.append((tit, 'nota al pie sin sitio', gn))
    r = reparto(S.get('base', weeks))
    t = t1 - 20
    lab = S.get('replab', 'Tiempo dibujado')
    g.text(x0 - 10, t + 10, lab, B, 9.8, INK, 'r')
    x = x0
    for k_, nom, cc in POLOS:
        if not r[k_]:
            continue
        w = (x1 - x0) * r[k_] / n
        g.rect(x, t, x + w, t + 13, cc)
        for s in ('%s, %s %%' % (nom, dec(100.0 * r[k_] / n)), '%s %%' % dec(100.0 * r[k_] / n)):
            if SW(s, M, 9.6) < w - 6:
                g.text(x + 5, t + 10, s, M, 9.6, INK if k_ == 'asx' else (1, 1, 1)); break
        x += w


def tabla(g, x0, x1, t0, titulo, filas, z, acc, draw=True):
    if draw:
        g.rect(x0, t0, x1, t0 + 2.2, acc)
        g.text(x0, t0 + 18, titulo, B, 12.4 if SW(titulo, B, 12.4) < x1 - x0 else 11, acc)
    t = t0 + 26
    for lab, val in filas:
        v = val.strip()
        s = '<font name="%s">%s.</font> %s%s' % (B, esc(lab), esc(v[0].upper() + v[1:]) if not v.startswith('p ') else esc(v), '' if v[-1] in '.!?' else '.')
        t = g.par(x0, t, x1, s, z, z * 1.25, INK, draw=draw) + z * 0.36
    return t


def carta(c, S, num, folio, total):
    g = Pag(c)
    acc = S['acc']
    c.setFillColor(BG); c.rect(0, 0, W, H, stroke=0, fill=1)
    g.rect(0, 0, W, 7, acc)
    g.text(48, 29, 'CARTA %d' % num, B, 12, acc)
    g.text(48 + SW('CARTA %d' % num, B, 12) + 10, 29, S['parte'], R, 11.5, GRAY)
    a, b = g.text(1143, 29, S['ref'], M, 11.5, acc, 'r')
    S['_enlace'] = (a, H - 33, b, H - 17)
    g.text(48, 58, S['nombre'], M, 25 if SW(S['nombre'], M, 25) < 1090 else 21.5, INK)
    fin = g.par(48, 65, 1143, esc(S['sub']), 13, 16, GRAY)
    ini = fin + 9
    # texto: tres columnas; se elige el mayor cuerpo que quepa
    X = [(48, 404), (418, 774), (792, 1139)]
    comm = [('Lo calibrado', S['cards'][0]), ('Lo esquemático', S['cards'][1])]
    base = 800.0
    fte = 'Fuentes: ' + S['fuentes']
    zf = 9.4
    hf = g.par(48, 0, 1090, esc(fte), zf, 11.6, GRAY, draw=False)
    base = 830 - hf

    def alto(z):
        h1 = tabla(g, *X[0], 0, S['left'][0], S['left'][1], z, acc, False)
        h2 = tabla(g, *X[1], 0, S['right_tab'][0], S['right_tab'][1], z, acc, False)
        h3 = g.par(*(X[2][0] + 10, 0, X[2][1] - 6), esc(S['cards'][2]), z + 0.4, None, draw=False) + 38
        for a_, b_ in comm:
            h3 += g.par(X[2][0], 0, X[2][1], '<font name="%s">%s.</font> %s' % (B, a_, esc(b_)), z, z * 1.25, draw=False) + z * 0.4
        return max(h1, h2, h3)
    for z in (12, 11.7, 11.4, 11.1, 10.8, 10.5, 10.2, 10, 9.8):
        h = alto(z)
        if h <= 268:
            break
    else:
        AVISOS.append((S['title'], 'texto largo', h))
    S['_z'] = z
    tt = base - 8 - h
    figura(g, S, ini, tt - 12)
    tabla(g, *X[0], tt, S['left'][0], S['left'][1], z, acc)
    tabla(g, *X[1], tt, S['right_tab'][0], S['right_tab'][1], z, acc)
    xl, xr = X[2]
    hl = g.par(xl + 10, 0, xr - 6, esc(S['cards'][2]), z + 0.4, None, draw=False)
    g.rect(xl, tt, xr + 4, tt + hl + 30, acc, r=4, alpha=0.10)
    g.text(xl + 10, tt + 17, 'Para la consulta', B, 12.4, acc)
    g.par(xl + 10, tt + 22, xr - 6, esc(S['cards'][2]), z + 0.4, None)
    t = tt + hl + 38
    for a_, b_ in comm:
        t = g.par(xl, t, xr, '<font name="%s">%s.</font> %s' % (B, a_, esc(b_)), z, z * 1.25) + z * 0.4
    g.line(48, base - 4, 1143, base - 4, LINE, 0.6)
    g.par(48, base, 1090, esc(fte), zf, 11.6, GRAY)
    g.text(1143, 829, str(folio), M, 11, acc, 'r')
