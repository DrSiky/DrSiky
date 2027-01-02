"""Atlas · cartas vitales de todos los cursos longitudinales (motor común y sustitución de las láminas replayadas).

Cada lámina de curso se redibuja como carta vital: una barra por semana (o por día), arriba la elevación y abajo la depresión,
con tres niveles de gravedad (subsindrómico, menor o hipomaníaco, mayor o maníaco), umbrales discontinuos, fases, intervenciones
y hasta dos carriles inferiores (funcionamiento, psicosis, exposición, litemia, peso, acatisia…). Debajo, dos recuadros con las
cifras fechadas que el atlas reúne sobre ese curso y tres tarjetas: lo calibrado (E/F), lo esquemático (G) y la lectura clínica (I).

Las láminas de bipolar I, bipolar II y ciclotimia, con y sin fases mixtas, proceden de pages100. Las demás se definen aquí.
"""
from layout31 import new_page, card_row, sw, text, rect_top, line_top, PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL
from build_v3 import path, Y
from pages32 import panel, subtitle
from pages33 import ctext
from pages38 import num
import pages100 as P100
from pages100 import DEPC, DEPL, ELEC, ELEL, MIXC, MIXL, EUTC
from curkeys101 import KEY

PG = None
GHOST = (0.30, 0.32, 0.34)
VIOL = (0.47, 0.30, 0.55)
GREEN = (0.24, 0.52, 0.44)
BROWN = (0.66, 0.50, 0.24)


def p(cur):
    """Número final de una lámina citada por su número en la v4.2."""
    return PG(KEY[cur]) if PG else cur


def pp(a, b):
    return 'pp. %d–%d' % (p(a), p(b))


# ------------------------------------------------------------------ secuencias
def flat(pol, sev, n, tag=''):
    return [(pol, sev, tag)] * n


def gap(n):
    return [('asx', None, '')] * n


def ep(pol, n, peak='may', tag='', shape=(0.14, 0.14, 0.0, 0.15, 0.15)):
    """Episodio con subida y bajada: subsindrómico → menor → pico → menor → subsindrómico (proporciones de shape)."""
    r1, r2, _, f2, f1 = shape
    if peak == 'sub':
        return flat(pol, 'sub', n, tag)
    if peak == 'men':
        a = max(1, round(n * (r1 + r2) / 2)); c = max(1, round(n * (f1 + f2) / 2))
        return flat(pol, 'sub', a, tag) + flat(pol, 'men', max(1, n - a - c), tag) + flat(pol, 'sub', c, tag)
    a, b = max(1, round(n * r1)), max(1, round(n * r2))
    d, e = max(1, round(n * f2)), max(1, round(n * f1))
    core = max(1, n - a - b - d - e)
    return flat(pol, 'sub', a, tag) + flat(pol, 'men', b, tag) + flat(pol, 'may', core, tag) + flat(pol, 'men', d, tag) + flat(pol, 'sub', e, tag)


def wobble(n, pol, seed, levels=('men', 'sub'), run=(3, 9), tag=''):
    """Base fluctuante determinista: tramos de longitud variable que alternan niveles."""
    x, out, j = seed * 7919 + 13, [], 0
    while len(out) < n:
        x = (x * 1103515245 + 12345) % 2147483648
        L = run[0] + x % (run[1] - run[0] + 1)
        lev = levels[j % len(levels)]
        out += flat(pol, lev, L, tag) if lev else gap(L)
        j += 1
    return out[:n]


def signed(w, k):
    pol, sev, tag = w
    if pol == 'asx' or sev is None:
        return 0.0
    h = P100.LV[sev] * k
    return -h if pol in ('dep', 'depx') else h


# ------------------------------------------------------------------ dibujo
LANE_H, LANE_GAP, TICK_H = 26.0, 8.0, 22.0


def _bar(it, a, b, ctop, h, up, col):
    if up:
        it.append(rect_top(a, ctop - h, b, ctop, 0, fill=col))
    else:
        it.append(rect_top(a, ctop, b, ctop + h, 0, fill=col))


def chart(it, x0, x1, ctop, weeks, k, up_labels, thr):
    LV = {s: v * k for s, v in P100.LV.items()}
    n = len(weeks)
    step = (x1 - x0) / float(n)
    for s in ('sub', 'men', 'may'):
        it.append(line_top(x0, ctop - LV[s], x1, ctop - LV[s], stroke=LINE, lw=0.6))
        it.append(line_top(x0, ctop + LV[s], x1, ctop + LV[s], stroke=LINE, lw=0.6))
    dn_labels = (('sub', 'subsindrómica'), ('men', 'depresión menor'), ('may', 'depresión mayor'))
    fs = 8.6 if k > 0.85 else 8.0
    for lab_set, sign, col in ((up_labels, -1, ELEC), (dn_labels, 1, DEPC)):
        for s, lab in lab_set:
            lo = LV['men'] if s == 'may' else LV['sub'] if s == 'men' else 0
            it.append(text(x0 - 8 - sw(lab, 'Roboto-Regular', fs), ctop + sign * (lo + (LV[s] - lo) / 2) + 3, lab, 'Roboto-Regular', fs, col))
    it.append(text(x0 - 8 - sw('eutimia', 'Roboto-Medium', fs), ctop + 3, 'eutimia', 'Roboto-Medium', fs, GRAY))
    if 'hypo' in thr:
        it.append(line_top(x0, ctop - LV['sub'], x1, ctop - LV['sub'], stroke=ELEC, lw=0.9, dash=([4, 3], 0)))
    if 'mania' in thr:
        it.append(line_top(x0, ctop - LV['men'], x1, ctop - LV['men'], stroke=ELEC, lw=0.9, dash=([1.5, 2.5], 0)))
    if 'dep' in thr:
        it.append(line_top(x0, ctop + LV['men'], x1, ctop + LV['men'], stroke=DEPC, lw=0.9, dash=([4, 3], 0)))
    for i, (pol, s, tag) in enumerate(weeks):
        if pol == 'asx' or s is None:
            continue
        a, b = x0 + i * step, x0 + (i + 1) * step + 0.05
        h = LV[s]
        if pol in ('dep', 'depx'):
            _bar(it, a, b, ctop, h, False, DEPL if s == 'sub' else DEPC)
            if pol == 'depx':
                _bar(it, a, b, ctop, LV['sub'] * 0.8, True, MIXL)
        elif pol in ('ele', 'elex'):
            _bar(it, a, b, ctop, h, True, ELEL if s == 'sub' else ELEC)
            if pol == 'elex':
                _bar(it, a, b, ctop, LV['sub'] * 0.8, False, MIXL)
        else:   # mixto: ambos polos a la vez
            _bar(it, a, b, ctop, h, True, MIXC)
            _bar(it, a, b, ctop, LV['men'] if s == 'may' else h, False, MIXC)
    it.append(line_top(x0, ctop, x1, ctop, stroke=INK, lw=1.0))
    return step


def ghost(it, x0, step, ctop, alt, k, col=GHOST):
    ops, pen = [], False
    for i, w in enumerate(alt):
        if w is None:      # tramo sin trayectoria alternativa
            pen = False
            continue
        hgt = signed(w, k)
        xa, xb = x0 + i * step, x0 + (i + 1) * step
        t = ctop - hgt
        ops.append(('l' if pen else 'm', xa, Y(t)))
        ops.append(('l', xb, Y(t)))
        pen = True
    it.append(path(ops, stroke=col, lw=1.6, dash=([5, 2.5], 0)))


def lane(it, x0, x1, t, step, L):
    lab, sub = L['label'], L.get('sub', '')
    it.append(text(x0 - 8 - sw(lab, 'Roboto-Bold', 8.4), t + 11, lab, 'Roboto-Bold', 8.4, INK))
    if sub:
        it.append(text(x0 - 8 - sw(sub, 'Roboto-Regular', 7.8), t + 21, sub, 'Roboto-Regular', 7.8, GRAY))
    it.append(rect_top(x0, t, x1, t + LANE_H, 2, fill=(0.97, 0.97, 0.96), stroke=LINE, lw=0.5))
    col = L.get('color', TEAL)
    if L['kind'] == 'curve':
        vals = L['values']
        tops = [t + LANE_H - 3 - v * (LANE_H - 6) for v in vals]
        ops = [('m', x0 + (i + 0.5) * step, Y(tt)) for i, tt in enumerate(tops[:1])]
        ops += [('l', x0 + (i + 0.5) * step, Y(tt)) for i, tt in enumerate(tops) if i > 0]
        fill_ops = list(ops) + [('l', x0 + (len(vals) - 0.5) * step, Y(t + LANE_H - 2)), ('l', x0 + 0.5 * step, Y(t + LANE_H - 2)), ('h',)]
        it.append(path(fill_ops, fill=col, alpha=0.16))
        it.append(path(ops, stroke=col, lw=1.6))
        for (i, s) in L.get('notes', ()):
            xx = x0 + (i + 0.5) * step
            it.append(text(min(xx + 4, x1 - sw(s, 'Roboto-Medium', 7.8) - 3), t + 10, s, 'Roboto-Medium', 7.8, col))
        if 'band' in L:   # banda de referencia (p. ej., intervalo de litemia)
            lo, hi, bl = L['band']
            it.append(rect_top(x0, t + LANE_H - 3 - hi * (LANE_H - 6), x1, t + LANE_H - 3 - lo * (LANE_H - 6), 0, fill=col, alpha=0.08))
            bx = x0 + 4 if L.get('band_left') else x1 - 3 - sw(bl, 'Roboto-Regular', 7.6)
            it.append(text(bx, t + LANE_H - 4, bl, 'Roboto-Regular', 7.6, GRAY))
    elif L['kind'] == 'ribbon':
        for seg in L['segs']:
            a, b, s = seg[0], seg[1], seg[2]
            c = seg[3] if len(seg) > 3 else col
            xa, xb = x0 + a * step, x0 + b * step
            it.append(rect_top(xa, t + 5, xb, t + LANE_H - 5, 3, fill=c, alpha=0.85))
            if sw(s, 'Roboto-Medium', 8.0) < xb - xa - 8:
                it.append(text(xa + 5, t + 16.5, s, 'Roboto-Medium', 8.0, WHITE))
            else:
                it.append(text(xb + 4, t + 16.5, s, 'Roboto-Medium', 8.0, c))
    elif L['kind'] == 'marks':   # semanas marcadas en la secuencia (p. ej., psicosis)
        for i, flag in enumerate(L['flags']):
            if flag:
                it.append(rect_top(x0 + i * step, t + 7, x0 + (i + 1) * step + 0.05, t + LANE_H - 7, 0, fill=col))
        for (i, s) in L.get('notes', ()):
            xx = x0 + (i + 0.5) * step
            it.append(text(min(xx + 4, x1 - sw(s, 'Roboto-Medium', 7.8) - 3), t + 10.5, s, 'Roboto-Medium', 7.8, col))
        if not any(L['flags']) and L.get('empty'):
            it.append(text(x0 + 8, t + 16.5, L['empty'], 'Roboto-Regular', 8.0, GRAY))


def kv(it, x0, x1, t0, rows, labw, bottom, size=8.8, lead=11.2):
    from build_v3 import wrap
    y = t0
    vx = x0 + labw
    for lab, val in rows:
        assert sw(lab, 'Roboto-Medium', 9.2) < labw - 8, lab
        lines = wrap(val, 'Roboto-Regular', size, x1 - vx)
        it.append(text(x0, y, lab, 'Roboto-Medium', 9.2, INK))
        for j, ln in enumerate(lines):
            it.append(text(vx, y + j * lead, ln, 'Roboto-Regular', size, GRAY))
        y += 6.5 + lead * len(lines)
    assert y - 6.5 - lead <= bottom - 2, (rows[0][0], y, bottom)


CAPTURE = None   # lista: carta() guarda la especificación en lugar de dibujar (índice en miniatura)


def carta(n, S):
    if CAPTURE is not None:
        CAPTURE.append(S)
        return []
    weeks = S['weeks']
    nw = len(weeks)
    it = new_page(S['title'], S.get('right', 'CAP. 6 · CARTA VITAL'), S['tag'], n)
    assert sw(S['tag'], 'Roboto-Medium', 8.4) < 1080, S['tag']
    assert sw(S['sub'], 'Roboto-Regular', 12.5) < 1088, S['sub']
    subtitle(it, S['sub'])
    t0, t1 = 130.0, 438.0
    acc = S.get('accent', NAVY)
    panel(it, 48, t0, 1143, t1, S['ptitle'], accent=acc)
    lanes = S.get('lanes', [])
    top_free = t0 + 74 if S.get('phases') else t0 + 50
    avail = (t1 - 26) - top_free - TICK_H - len(lanes) * (LANE_H + LANE_GAP)
    k = min(1.0, avail / (2 * P100.LV['may']))
    k = S.get('k', k)
    hmax = P100.LV['may'] * k
    ctop = top_free + hmax
    x0, x1 = 168.0, 1124.0
    up = S.get('up', (('sub', 'subsindrómica'), ('men', 'hipomanía'), ('may', 'manía')))
    step = chart(it, x0, x1, ctop, weeks, k, up, S.get('thr', ('hypo', 'mania', 'dep')))
    # fases (llaves sobre la carta)
    for ph in S.get('phases', ()):
        a, b, lab = ph[0], ph[1], ph[2]
        row = ph[3] if len(ph) > 3 else 0
        tt = ctop - hmax - 10 - row * 17
        xa, xb = x0 + a * step + 1, x0 + b * step - 1
        it.append(line_top(xa, tt, xb, tt, stroke=NAVY, lw=0.8))
        it.append(line_top(xa, tt, xa, tt + 4, stroke=NAVY, lw=0.8))
        it.append(line_top(xb, tt, xb, tt + 4, stroke=NAVY, lw=0.8))
        fw = sw(lab, 'Roboto-Medium', 8.6)
        assert fw < xb - xa + 40, lab
        it.append(text(max(xa, min(xa, xb - fw)), tt - 4, lab, 'Roboto-Medium', 8.6, NAVY))
    # trayectoria alternativa
    if S.get('ghost'):
        assert len(S['ghost']) == nw
        ghost(it, x0, step, ctop, S['ghost'], k, S.get('ghost_col', GHOST))
    # anotaciones sobre barras
    for (i, s, where) in S.get('notes', ()):
        xx = x0 + (i + 0.5) * step
        tt = ctop - hmax + 9 if where == 'up' else ctop + hmax - 3
        it.append(text(min(xx + 3, x1 - sw(s, 'Roboto-Medium', 8.2) - 2), tt, s, 'Roboto-Medium', 8.2, INK))
    # tiempo
    tb = ctop + hmax + 4
    unit, size, fmt = S.get('ticks', ('interval', 52, 'año %d'))
    nint = int(round(nw / float(size)))
    for j in range(nint + 1):
        xx = x0 + min(nw, j * size) * step
        it.append(line_top(xx, tb, xx, tb + 5, stroke=GRAY, lw=0.8))
        if j < nint:
            lab = fmt % (j + 1)
            if unit == 'interval':
                ctext(it, xx + size * step / 2, tb + 15, lab, 'Roboto-Regular', 8.4, GRAY)
            elif (j + 1) % S.get('every', 1) == 0:
                if S.get('mult'):
                    lab = fmt % round((j + 1) * size)
                ctext(it, x0 + min(nw, (j + 1) * size) * step, tb + 15, lab, 'Roboto-Regular', 8.4, GRAY)
    # carriles
    lt = tb + TICK_H
    for L in lanes:
        lane(it, x0, x1, lt, step, L)
        lt += LANE_H + LANE_GAP
    bot = lt - LANE_GAP if lanes else tb
    # intervenciones (líneas verticales)
    for ev in S.get('events', ()):
        i, lab = ev[0], ev[1]
        xx = x0 + i * step
        it.append(line_top(xx, ctop - hmax - 2, xx, bot, stroke=INK, lw=0.9, dash=([2, 2], 0)))
        fw = sw(lab, 'Roboto-Bold', 8.2)
        xl = xx + 4 if xx + 4 + fw < x1 else xx - 4 - fw
        it.append(text(xl, ctop - hmax + 8 + ev[2] if len(ev) > 2 else ctop - hmax + 8, lab, 'Roboto-Bold', 8.2, INK))
    # leyenda
    ly = t1 - 13
    xx = 68.0
    items = []
    if 'hypo' in S.get('thr', ('hypo', 'mania', 'dep')):
        items.append(('dash', ELEC, [4, 3], 'umbral de hipomanía'))
    if 'mania' in S.get('thr', ('hypo', 'mania', 'dep')):
        items.append(('dash', ELEC, [1.5, 2.5], 'umbral de manía'))
    if 'dep' in S.get('thr', ('hypo', 'mania', 'dep')):
        items.append(('dash', DEPC, [4, 3], 'umbral de episodio depresivo mayor'))
    if S.get('ghost'):
        items.append(('dash', S.get('ghost_col', GHOST), [5, 2.5], S['ghost_lab']))
    items += S.get('legend', [])
    for kind, col, d, lab in items:
        if kind == 'dash':
            it.append(line_top(xx, ly - 3, xx + 22, ly - 3, stroke=col, lw=1.1 if col == GHOST else 0.9, dash=(d, 0)))
            xx += 26
        else:
            it.append(rect_top(xx, ly - 9, xx + 10, ly, 1.5, fill=col))
            xx += 14
        it.append(text(xx, ly, lab, 'Roboto-Regular', 8.4, GRAY))
        xx += sw(lab, 'Roboto-Regular', 8.4) + 12
    g = S.get('gnote', '')
    if g:
        assert xx + sw(g, 'Roboto-Regular', 8.4) < 1126, (S['title'], xx, g)
        it.append(text(1124 - sw(g, 'Roboto-Regular', 8.4), ly, g, 'Roboto-Regular', 8.4, GRAY))
    assert bot < ly - 12, (S['title'], bot)
    # fila media
    m0, m1 = 452.0, 652.0
    lt_, lrows = S['left']
    rt_, rrows = S['right_tab']
    panel(it, 48, m0, 560, m1, lt_, accent=S.get('lacc', NAVY))
    kv(it, 66, 542, m0 + 47, lrows, S.get('lw', 178), m1 - 10)
    panel(it, 574, m0, 1143, m1, rt_, accent=S.get('racc', TEAL))
    kv(it, 592, 1128, m0 + 47, rrows, S.get('rw', 190), m1 - 10)
    calib, esq, lect = S['cards']
    tc = card_row(it, [dict(title='Lo calibrado', pill='E', body=[calib]),
                  dict(title='Lo esquemático', pill='G', body=[esq]),
                  dict(title='Para la consulta', pill='E · F', body=[lect])],
             664.0, [(48, 405), (419, 776), (790, 1143)], tsize=12.5, bsize=9.8, lead=12.8)
    assert tc < 798, (S['title'], tc)
    return it


# ------------------------------------------------------------------ utilidades de las fichas
def cv(pts, n):
    """Curva por tramos lineales: pts = [(semana, valor 0–1), …] → n valores."""
    out = []
    for i in range(n):
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if a <= i <= b:
                out.append(va + (vb - va) * (i - a) / float(max(1, b - a)))
                break
        else:
            out.append(pts[-1][1] if i > pts[-1][0] else pts[0][1])
    return out


def flags(weeks, ch):
    return [1 if ch in w[2] else 0 for w in weeks]


def alt_from(weeks, a, b, repl):
    """Trayectoria alternativa: None fuera de [a, b); dentro, la secuencia repl (misma longitud)."""
    assert len(repl) == b - a, (len(repl), b - a)
    return [None] * a + list(repl) + [None] * (len(weeks) - b)


FUNC = 'FUNCIONAMIENTO'
CARD_G = 'El orden, la forma y la duración de los episodios son ilustrativos'


# ================================================================== CAP. 6 · cursos depresivos y de curso
def curso01(n, part=None):
    w = gap(14) + ep('dep', 30, 'may') + flat('dep', 'sub', 16) + gap(44)
    assert len(w) == 104
    alt = alt_from(w, 60, 104, flat('dep', 'sub', 44))
    S = dict(
        title='Curso 01 · Episodio depresivo único',
        tag='F · N1–N4 | E · P02 (1998), P217 (2017), P218 (2018), P233 (2005), P234 (2007), P470 (2009), P568 (2017), P569 (2015) | G · duración esquemática',
        sub='Un episodio mayor que remite dejando una cola subsindrómica: la carta no infiere recurrencia, pero los dos primeros años concentran la conversión.',
        ptitle='Carta vital: 104 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, ghost=alt, ghost_lab='residuo que persiste',
        phases=[(14, 44, 'Episodio depresivo mayor'), (44, 60, 'Residuo subsindrómico'), (60, 104, 'Remisión')],
        lanes=[dict(kind='curve', label=FUNC, sub='arriba, mejor', color=GREEN,
                    values=cv([(0, .85), (14, .82), (26, .35), (40, .4), (48, .62), (60, .7), (75, .82), (103, .84)], 104))],
        thr=('hypo', 'mania', 'dep'),
        ticks=('interval', 52, 'año %d'),
        gnote='G · ninguna barra por encima del eje: sin elevación conocida',
        left=('Tras un primer episodio: la pregunta bipolar', [
            ('Conversión anual (P568, 2017)', '3,9 % el primer año, 3,1 % en el segundo, 1,0 % de 2 a 5 años y 0,8 % de 5 a 10.'),
            ('Acumulada (P217, 2017)', '22,5 % en 12–18 años de seguimiento prospectivo (IC 95 % 15,8–31,1).'),
            ('Registro danés (P218, 2018)', '8,7 % en mujeres y 7,7 % en varones, entre 91.587 personas.'),
            ('Comunidad (P470, 2009)', '3,6 % pasó a hipomanía o manía; el 9 % si la depresión empezó antes de los 17 años.'),
            ('Predictores (P217, P218)', 'psicosis, OR 4,76; TB familiar, OR 2,89; TB parental, HR 2,60; ingreso, HR 1,76.'),
        ]),
        right_tab=('Residuo, psicosis y cribado', [
            ('Niveles semanales (P02, 1998)', 'sindrómico, menor y subsindrómico, como en el bipolar I y II (p. %d).' % p(15)),
            ('Remisión y residuo (N4)', 'la remisión describe el seguimiento; «residuo» es descripción clínica, sin código automático (p. %d).' % p(7)),
            ('Alucinaciones (P233, 2005)', 'al ingreso, 5,9 % en la depresión unipolar y 10,5 % en la bipolar.'),
            ('Depresión psicótica (P234, 2007)', 'se asocia al bipolar I frente al TDM recurrente: OR 4,61.'),
            ('Cribado (P569, 2015)', 'HCL-32, sensibilidad 81 % y especificidad 67 %; MDQ en atención primaria, 43 % y 95 %.'),
        ]),
        cards=('Solo se calibran las reglas: un episodio que supera el umbral mayor (N4) y ninguna semana por encima del eje. Las cifras '
               'de los recuadros llevan su clave y su año.',
               CARD_G + ', y también la curva de funcionamiento. La línea gris discontinua dibuja la otra salida posible: un '
               'residuo subsindrómico que no se extingue.',
               'Un primer episodio no excluye un curso bipolar: pasó a él el 3,9 %% el primer año (P568). CANMAT/ISBD '
               'pide preguntar siempre por la manía y la hipomanía, que sin una entrevista completa o sin información de '
               'terceros se escapan (P91). La reclasificación se dibuja en el curso 12 (p. %d).' % (p(181))),
    )
    return carta(n, S)


def curso02(n, part=None):
    w = (gap(10) + ep('dep', 22, 'may') + flat('dep', 'sub', 6) + gap(20) + ep('dep', 18, 'may') + gap(26)
         + ep('dep', 26, 'may') + flat('dep', 'sub', 14) + gap(14) + flat('dep', 'sub', 4) + gap(48))
    assert len(w) == 208, len(w)
    S = dict(
        title='Curso 02 · Depresión recurrente',
        tag='F · N4 (recurrencia) | E · P14 (2011), P18 (2005), P160 (2026), P224 (2018), P469 (2020), P568 (2017) | H · P63 (2008) | G · esquema',
        sub='Tres episodios separados por al menos dos meses sin criterios: cada recurrencia obliga a repetir la búsqueda de hipomanías anteriores.',
        ptitle='Carta vital: 208 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w,
        phases=[(10, 32, 'Episodio 1'), (38, 58, '≥ 8 semanas sin criterios'), (58, 76, 'Episodio 2'), (76, 102, 'Intervalo libre'),
                (102, 128, 'Episodio 3'), (128, 142, 'Residuo')],
        lanes=[dict(kind='curve', label=FUNC, sub='arriba, mejor', color=GREEN,
                    values=cv([(0, .85), (10, .84), (22, .4), (32, .55), (40, .78), (58, .8), (66, .42), (76, .66), (90, .82),
                               (102, .8), (114, .3), (128, .5), (142, .64), (170, .76), (207, .8)], 208))],
        ticks=('interval', 52, 'año %d'),
        gnote='G · cada intervalo dibujado dura más de dos meses (N4)',
        left=('Recurrencia y revisión diagnóstica', [
            ('Regla de recurrencia (N4)', 'al menos dos meses consecutivos sin criterios de episodio mayor entre episodios.'),
            ('Cada episodio cuenta (P18, 2005)', 'en ingresados seguidos décadas, cada nuevo episodio depresivo añade riesgo de manía.'),
            ('Hipomanía subumbral (P14, 2011)', 'predijo la progresión a bipolar, aunque muchas conversiones no la tenían.'),
            ('Predictores (P568, 2017)', 'de ocho, ninguno constante; tampoco el número de episodios.'),
            ('Registro finlandés (P469, 2020)', '7,4 % de las depresiones ingresadas pasó a TB en 15 años; la mayoría, el primer año.'),
        ]),
        right_tab=('Qué buscar en cada episodio', [
            ('Rasgos mixtos (P224, 2018)', '16,8 % de los TDM ambulatorios cumplían el especificador DSM-5.'),
            ('TDM recurrente (P160, 2026)', '4,6 % con rasgos mixtos en el peor episodio; antecedente familiar de manía, OR 3,36.'),
            ('Rasgos de polo bipolar (P63)', 'inicio temprano, episodios breves y numerosos, atípicos, psicosis, labilidad (2008).'),
            ('Cribado negativo (P569, 2015)', 'en atención primaria el MDQ detecta el 43 %: no descarta el trastorno.'),
            ('Si aparece una hipomanía', 'el curso se reclasifica: curso 12 (p. %d) y transiciones (p. %d).' % (p(181), p(130))),
        ]),
        cards=('Lo calibrado es la regla de recurrencia: cada intervalo dibujado supera los dos meses sin criterios (N4). Las cifras de '
               'los recuadros llevan su clave y su año.',
               CARD_G + '. La carta no sugiere que los intervalos se acorten ni que los episodios se alarguen con el tiempo.',
               'La recurrencia exige dos meses sin criterios (N4), y cada episodio nuevo añade riesgo de manía (P18). La '
               'hipomanía no suele referirse si no se pregunta; la entrevista completa y la información de terceros '
               'ayudan a establecerla (P91). Si aparece, el curso se reclasifica (curso 12).'),
    )
    return carta(n, S)


def curso03(n, part=None):
    w = wobble(260, 'dep', 3, levels=('men', 'sub', 'men', 'men', 'sub'), run=(2, 10))
    for a, b in ((70, 100), (176, 200)):
        seg = ep('dep', b - a, 'may')
        for j, x in enumerate(seg):
            w[a + j] = x if x[1] == 'may' else ('dep', 'men', '')
    S = dict(
        title='Curso 03 · Depresión persistente',
        tag='F · N2 (≥ 2 años), N4 | E · P13 (2003), P58 (2005), P59 (2007), P60 (2014) | I · base crónica y episodios superpuestos | G · esquema',
        sub='Cinco años de ánimo deprimido casi continuo, con dos episodios mayores superpuestos: la base crónica y la exacerbación tienen objetivos distintos.',
        ptitle='Carta vital: 260 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w,
        phases=[(0, 104, 'Dos años: umbral temporal (N2)'), (70, 100, 'Episodio mayor', 1), (176, 200, 'Episodio mayor', 1)],
        lanes=[dict(kind='curve', label=FUNC, sub='arriba, mejor', color=GREEN,
                    values=cv([(0, .55), (70, .5), (84, .25), (100, .48), (176, .5), (188, .22), (200, .46), (259, .52)], 260))],
        ticks=('interval', 52, 'año %d'),
        gnote='G · sin intervalos libres de más de dos meses',
        left=('Lo que define la persistencia', [
            ('Duración (N2)', 'ánimo deprimido la mayor parte de los días durante al menos dos años en adultos.'),
            ('Nombre y alcance (p. %d)' % p(7), 'el DSM-5-TR retira «distimia» del nombre: persistencia no equivale a depresión leve.'),
            ('Episodios superpuestos', 'se recogen con los especificadores del trastorno persistente (N4).'),
            ('Diferencial bipolar II (P13)', 'cronicidad con episodio índice de dos años o más: 65,1 % frente a 41,8 % (2003).'),
            ('Elevación', 'ninguna forma parte de este curso: una hipomanía cambia el diagnóstico.'),
        ]),
        right_tab=('El coste de la base crónica', [
            ('Discapacidad (P58, 2005)', 'aumenta con cada escalón de gravedad depresiva; lo subsindrómico ya deteriora.'),
            ('FAST (P59, 2007)', 'puntuación media de 18,55 en eutimia y de 43,21 en depresión (más = peor).'),
            ('Cognición (P60, 2014)', 'en la depresión, déficits de d −0,34 a −0,65; en remisión persisten ejecutivos y de atención.'),
            ('Objetivo en la base', 'funcionamiento y residuo; en la exacerbación, la remisión del episodio.'),
        ]),
        cards=('Lo calibrado es la regla temporal: dos años con ánimo deprimido y ningún intervalo libre largo (N2). Las cifras de los '
               'recuadros llevan su clave y su año; P58 y P59 proceden de muestras bipolares.',
               'La altura de la base, la duración de las exacerbaciones y la curva de funcionamiento son ilustrativas. La oscilación entre '
               'menor y subsindrómico no reproduce ninguna serie.',
               'El curso persistente es la línea de base; las exacerbaciones que cumplen criterios de episodio mayor se '
               'recogen con los especificadores (N4). La discapacidad aumenta con cada escalón de gravedad y empieza en '
               'lo subsindrómico (P58). Ninguna elevación forma parte de este curso.'),
    )
    return carta(n, S)


def curso07(n, part=None):
    w = (gap(2) + ep('dep', 7, 'may') + ep('ele', 3, 'men') + gap(6) + ep('dep', 6, 'may') + gap(5) + ep('ele', 3, 'men')
         + gap(4) + flat('ele', 'sub', 1) + flat('ele', 'men', 1) + flat('ele', 'may', 1) + flat('ele', 'men', 1)
         + ep('dep', 5, 'men') + gap(7))
    assert len(w) == 52, len(w)
    S = dict(
        title='Curso 07 · Ciclación rápida',
        tag='F · N4 (≥ 4 episodios en 12 meses) | E · L14 (2015), P11 (2008), P857 (2022), P858 (2015), P149 (2000) | G · viñeta, no patrón típico',
        sub='Seis episodios en un año, dos de ellos por viraje directo de polaridad: es un especificador del curso, a menudo transitorio, no un diagnóstico.',
        ptitle='Carta vital: 12 meses, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w,
        phases=[(2, 9, 'ep. 1'), (9, 12, 'ep. 2'), (18, 24, 'ep. 3'), (29, 32, 'ep. 4'), (36, 40, 'ep. 5'), (40, 45, 'ep. 6')],
        notes=[(9, 'viraje', 'up'), (40, 'viraje', 'up')],
        lanes=[dict(kind='ribbon', label='ANTIDEPRESIVO', sub='exposición', color=MIXC,
                    segs=[(4, 30, 'antidepresivo mantenido (P858: más episodios)')]),
               dict(kind='ribbon', label='REVISAR', sub='antes de aceptar', color=GRAY,
                    segs=[(30, 52, 'antidepresivos · tiroides · sustancias · adherencia')])],
        ticks=('marks', 52 / 12.0, 'mes %d'),
        gnote='G · 5 episodios umbral y 1 menor en 52 semanas',
        left=('Frecuencia y curso (L14, 2015)', [
            ('Prevalencia actual', '18,1 % (1.490 de 8.230; estudios de 1980 a 2009); de por vida, 31,5 % (294 de 934).'),
            ('Sexo', 'mujeres, en torno al 72 %; riesgo del 29,6 % frente al 16,5 % en varones (1998).'),
            ('Curso', 'un tercio, remisión de un año o más; el 40 % siguió ciclando con episodios graves (2003).'),
            ('Consultas (P11, 2008)', 'cicla rápido el 12–24 %; suele ser transitorio y se propone verlo como un continuo.'),
            ('Tiroides', 'hipotiroidismo en la mitad en algunos estudios, no en el metaanálisis de 2003.'),
        ]),
        right_tab=('Tratamiento con pruebas (2015–2022)', [
            ('Síntesis (P857, 2022)', '30 estudios y 16 fármacos; solo quetiapina y lamotrigina, con más de cinco estudios.'),
            ('Depresión (P857)', 'superan el intervalo del placebo (g 0,60) olanzapina ± fluoxetina, citalopram y venlafaxina.'),
            ('Manía (P857)', 'superan el placebo (g 0,33) quetiapina (1,01), aripiprazol (1,09) y olanzapina (1,19).'),
            ('Antidepresivo (P858, 2015)', 'mantenerlo: 3,14 frente a 1,17 episodios al año y 28,8 % menos tiempo en remisión.'),
            ('Litio o lamotrigina (P149)', 'serie abierta de 14: ≥ 4 episodios en 4 de 7 con litio y 1 de 7 con lamotrigina (2000).'),
        ]),
        cards=('La regla: cuatro o más episodios en 12 meses, separados por remisión o por viraje de polaridad; las oscilaciones de horas '
               'o días no cuentan (N4; p. %d). Las cifras llevan clave y año.' % p(6),
               CARD_G + '. La exposición antidepresiva traduce una asociación de grupo del STEP-BD (P858), no una causa individual.',
               'Es un especificador del curso (N4) y a menudo una fase transitoria (P11). CANMAT/ISBD considera '
               'imprescindible estudiar el tiroides y suspender los antidepresivos, estimulantes y otros psicótropos que '
               'contribuyan a ciclar (P91). Pruebas de tratamiento en las pp. %d–%d; resistencia, curso 27.' % (p(143), p(146))),
        accent=ELEC,
    )
    return carta(n, S)


def curso08(n, part=None):
    w = (gap(8) + ep('depx', 28, 'may') + flat('depx', 'sub', 6) + gap(18) + ep('mix', 10, 'may') + ep('dep', 14, 'may')
         + gap(20) + ep('elex', 8, 'may') + gap(12) + ep('depx', 22, 'may') + gap(10))
    assert len(w) == 156, len(w)
    S = dict(
        title='Curso 08 · Mixticidad predominante',
        tag='F · N4 (≥ 3 síntomas contrapolares) | E · L13 (2007), P179 (2012), P184 (2026), P224 (2018), P503 (2008), P142 (2021), P176 (2007) | G · esquema',
        sub='Depresiones con activación, un episodio mixto completo y una manía con síntomas depresivos: lo mixto nace casi siempre desde la depresión.',
        ptitle='Carta vital: 156 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=MIXC,
        phases=[(8, 42, 'Depresión con activación (28 semanas)'), (60, 70, 'Mixto'), (70, 84, 'Depresión'),
                (104, 112, 'Manía + depresión'), (124, 146, 'Depresión con activación')],
        lanes=[dict(kind='ribbon', label='ANTIDEPRESIVO', sub='exposición', color=MIXC,
                    segs=[(10, 26, 'antidepresivo: agitación e insomnio')]),
               dict(kind='marks', label='INTENTO', sub='riesgo suicida', color=ELEC,
                    flags=[1 if i in (30, 64) else 0 for i in range(156)],
                    notes=[(30, 'intento durante el episodio'), (64, 'intento')])],
        legend=[('box', MIXC, None, 'mixto: ambos polos'), ('box', MIXL, None, 'polo contrario subumbral')],
        ticks=('interval', 52, 'año %d'),
        gnote='G · 4 de 5 episodios con síntomas del polo contrario',
        left=('Cuánto hay de mixto, según la definición', [
            ('Manías mixtas (L13, 2007)', '28 % de media ponderada en 18 estudios de 1969 a 2003 (2.497); rango del 10 al 67 %.'),
            ('Rasgos DSM-5 (P224, 2018)', 'bipolar I 23,2 %, bipolar II 35,8 % y TDM 16,8 % de los ambulatorios.'),
            ('Depresión bipolar (P179, 2012)', '76,1 % de los episodios con algún síntoma maníaco; irritabilidad, 57 %.'),
            ('Con el curso (P503, 2008)', 'episodios mixtos del 6,7 al 18,2 % según el número de episodio, en mujeres.'),
            ('Duración (P179)', 'episodio mediano de 28 semanas con síntomas maníacos frente a 14,5 sin ellos.'),
        ]),
        right_tab=('Dinámica, riesgo y tratamiento', [
            ('Entrada y salida (P184, 2026)', '88,6 % de las entradas en lo mixto viene de la depresión y el 88,6 % vuelve a ella.'),
            ('Duración momentánea (P184)', 'ningún participante encadenó 14 días de estado mixto clínico.'),
            ('Intentos (P179)', 'durante el episodio, 38,9 % con síntomas maníacos frente a 11,8 % sin ellos.'),
            ('Fármacos (P176, 2007)', 'serie romana: 173 de 311 depresiones mixtas (56 %), asociadas a un fármaco, sobre todo antidepresivo.'),
            ('Guía (P142, 2021)', 'ningún fármaco alcanza la primera línea para los episodios con rasgos mixtos DSM-5.'),
        ]),
        cards=('El especificador exige al menos tres síntomas del polo contrario la mayoría de los días (N4). La duración relativa de las '
               'depresiones con activación sigue P179 (28 frente a 14,5 semanas) y su origen depresivo, P184.',
               CARD_G + '. Las marcas de intento y la exposición antidepresiva ilustran asociaciones de grupo (P179, P176), no riesgos '
               'individuales.',
               'La coocurrencia de ambos polos sin el umbral formal (N4) se describe, pero no se codifica. Las '
               'depresiones con síntomas maníacos duraron más y tuvieron más intentos (P179). Ningún fármaco llega a la '
               'primera línea para los rasgos mixtos (P142). Frecuencia y modelos: pp. %d–%d.' % (p(76), p(88))),
    )
    return carta(n, S)


def curso09(n, part=None):
    w = (gap(10) + ep('dep', 18, 'may') + gap(26) + ep('ele', 12, 'may') + ep('dep', 16, 'may') + gap(74))
    for i in range(14, 24):
        w[i] = (w[i][0], w[i][1], 'p')
    for i in range(58, 66):
        w[i] = (w[i][0], w[i][1], 'p')
    assert len(w) == 156, len(w)
    q = [1 if 104 <= i < 108 else 0 for i in range(156)]
    S = dict(
        title='Curso 09 · Dimensión psicótica episódica',
        tag='F · N4 (psicosis ≥ 2 semanas sin episodio) | E · P217 (2017), P218 (2018), P233 (2005), P234 (2007), P235 (2026), P469 (2020), P533 (2006) | G · esquema',
        sub='La psicosis se fecha respecto del episodio: dentro de él no añade un polo; fuera de él, dos semanas o más cambian la pregunta diagnóstica.',
        ptitle='Carta vital: 156 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=VIOL,
        phases=[(10, 28, 'Depresión con psicosis'), (54, 66, 'Manía con psicosis'), (66, 82, 'Depresión posterior', 1),
                (98, 114, '¿Psicosis fuera de episodio?')],
        lanes=[dict(kind='marks', label='PSICOSIS', sub='en el episodio', color=VIOL, flags=flags(w, 'p')),
               dict(kind='marks', label='SIN EPISODIO', sub='pregunta', color=GHOST, flags=q,
                    notes=[(108, '≥ 2 semanas sin episodio afectivo mayor: esquizoafectivo (N4)')])],
        ticks=('interval', 52, 'año %d'),
        gnote='G · la franja gris es una pregunta de entrevista, no un hallazgo',
        left=('Psicosis y polaridad', [
            ('Alucinaciones (P233, 2005)', 'al ingreso: esquizofrenia 61,1 %, TB mixto 22,9 %, maníaco 11,2 %, depresivo 10,5 %, TDM 5,9 %.'),
            ('Depresión psicótica (P234)', 'TB I frente a TDM recurrente, OR 4,61; TB II, OR 1,05 (2007).'),
            ('Conversión (P217, P218)', 'los síntomas psicóticos la predicen: OR 4,76 (2017) y HR 1,73 (2018).'),
            ('Hacia dónde (P469, 2020)', 'depresión psicótica: SHR 2,0 hacia bipolar, 5,3 hacia esquizofrenia y 10,6 hacia esquizoafectivo.'),
        ]),
        right_tab=('Pronóstico, edad y reglas', [
            ('Pronóstico (P235, 2026)', '41 estudios: más gravedad, ingresos largos, recaídas, suicidio y peor función.'),
            ('Inicio > 50 años (P533, 2006)', 'menos manía psicótica (35,4 frente a 42,6 %) y más depresión grave con psicosis (32,0 frente a 17,0 %).'),
            ('Hipomanía (N4; p. %d)' % p(6), 'no incluye psicosis: una elevación con psicosis es manía.'),
            ('Congruencia', 'con el estado de ánimo se anota aparte; no decide la polaridad.'),
        ]),
        cards=('Lo calibrado son las reglas: la psicosis dentro del episodio no cambia el polo, la hipomanía no la admite y dos semanas sin '
               'episodio afectivo mayor plantean el esquizoafectivo (N4). Las cifras llevan clave y año.',
               CARD_G + ', y también la duración de la psicosis dentro de cada uno.',
               'Si la psicosis solo aparece durante los episodios afectivos, el curso sigue siendo afectivo (N4); la '
               'franja gris señala la pregunta que lo decide. En una depresión, la psicosis figura entre los rasgos que '
               'orientan a bipolar, sin ser patognomónica (P63; p. %d).' % (p(117))),
    )
    return carta(n, S)


def curso10(n, part=None):
    w = gap(16) + flat('ele', 'sub', 4) + ep('ele', 9, 'may') + flat('ele', 'sub', 3) + gap(20)
    assert len(w) == 52
    alt = alt_from(w, 16, 32, flat('ele', 'sub', 4) + gap(12))
    S = dict(
        title='Curso 10 · Pródromo y recaída maníaca',
        tag='E · P52 (2003), P54 (2008), P55 (1999), P701 (1999) | H · P53 (1987), P185 | G · secuencia esquemática',
        sub='El sueño se acorta antes de que la activación cruce el umbral: el pródromo reconocido a tiempo puede quedarse en la línea discontinua.',
        ptitle='Carta vital: 52 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, ghost=alt, ghost_lab='pródromo reconocido que no llega a episodio (P55)',
        phases=[(0, 16, 'Eutimia'), (16, 20, 'Pródromo'), (20, 29, 'Episodio maníaco'), (29, 52, 'Recuperación')],
        lanes=[dict(kind='curve', label='SUEÑO', sub='horas, relativo', color=NAVY,
                    values=cv([(0, .78), (14, .76), (17, .5), (20, .25), (26, .15), (30, .5), (36, .72), (51, .76)], 52),
                    notes=[(16, 'primer signo')]),
               dict(kind='ribbon', label='PLAN', sub='signos precoces', color=TEAL,
                    segs=[(16, 20, 'reconocer y pedir ayuda')])],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · pródromo maníaco medio > 20 días (P52)',
        left=('Pródromos (P52, 2003)', [
            ('Frecuencia', 'al menos el 80 % identifica uno o más síntomas prodrómicos (17 estudios, n = 1.191).'),
            ('Primer signo de manía', 'la alteración del sueño, con una prevalencia mediana del 77 %.'),
            ('Duración', 'pródromo maníaco medio de más de 20 días (1–120); depresivo, de menos de 19 (2–365).'),
            ('Depresión', 'sus síntomas precoces son inconsistentes entre estudios.'),
            ('Sueño y ritmos (P54, 2008)', 'correlato prominente de episodios y de recuperación incompleta (H bidireccional).'),
        ]),
        right_tab=('Intervenir antes del umbral', [
            ('Ensayo (P55, 1999)', 'n = 69: percentil 25 del tiempo a la primera recaída maníaca, 65 frente a 17 semanas.'),
            ('Recaídas maníacas (P55)', '30 % menos en 18 meses (IC 95 % 8–52 %); sin efecto en las depresivas.'),
            ('Función (P55)', 'mejor funcionamiento social y empleo.'),
            ('Modelo (P53, 1987)', 'la pérdida de sueño como vía final común hacia la manía (H).'),
            ('Privación terapéutica (P701)', 'viró a manía el 4,85 % de 206 depresiones bipolares (1999).'),
        ]),
        cards=('La secuencia sigue P52 y P53: el sueño cambia primero y el pródromo maníaco dura semanas. Los efectos del ensayo de Perry '
               '(P55) son de grupo; las cifras llevan clave y año.',
               'La duración de cada fase, la curva de sueño y la trayectoria alternativa son ilustrativas; la línea gris no representa '
               'la probabilidad de detener un pródromo.',
               'La alteración del sueño es el primer signo más frecuente de la manía (P52). Enseñar al paciente sus '
               'signos precoces y a pedir ayuda alargó el tiempo hasta la recaída maníaca y la redujo un 30 %%, sin '
               'efecto sobre las depresivas (P55). Pródromos: p. %d.' % (p(148))),
        accent=ELEC,
    )
    return carta(n, S)


# ================================================================== CAP. 8 · moduladores
def curso11(n, part=None):
    w = gap(10) + flat('ele', 'sub', 2) + ep('ele', 6, 'men') + flat('ele', 'sub', 4) + gap(30)
    assert len(w) == 52
    alt = alt_from(w, 18, 40, flat('ele', 'men', 10) + flat('ele', 'sub', 6) + gap(6))
    S = dict(
        title='Curso 11 · Exposición, síntomas y reevaluación', right='CAP. 8 · CARTA VITAL',
        tag='F · atribución por cronología (N4) | E · P39 (2010), P45 (2006), P46 (2001), P47 (2004), P50 (2015), P51 (2011) | G · esquema',
        sub='Una asociación temporal orienta la atribución, pero no la demuestra: lo decisivo es qué ocurre cuando cesa la exposición.',
        ptitle='Carta vital: 52 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, ghost=alt, ghost_lab='síndrome que persiste tras retirar la exposición',
        phases=[(0, 10, 'Historia basal'), (10, 18, 'Exposición'), (18, 26, 'Retirada'), (26, 52, 'Seguimiento')],
        events=[(10, 'inicio'), (18, 'retirada')],
        lanes=[dict(kind='ribbon', label='EXPOSICIÓN', sub='sustancia o fármaco', color=BROWN,
                    segs=[(10, 18, 'dosis, vía, frecuencia')]),
               dict(kind='ribbon', label='CRONOLOGÍA', sub='qué se fecha', color=GRAY,
                    segs=[(0, 10, 'episodios previos sin sustancia'), (18, 26, 'intoxicación o abstinencia'), (26, 52, 'persistencia o remisión')])],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · curvas sin dosis ni tiempos de eliminación',
        left=('Preguntas de atribución', [
            ('Exposición', 'qué se consumió o cambió, cuándo, por qué vía y a qué dosis.'),
            ('Antes', 'episodios previos libres de sustancia; sueño; causas médicas.'),
            ('Retirada', 'síntomas en abstinencias documentadas y su duración.'),
            ('Terceros', 'observación de familiares o allegados, con fechas.'),
            ('Diferencial', 'agitación, acatisia, TDAH, labilidad y delirium.'),
        ]),
        right_tab=('Cronologías descritas por sustancia', [
            ('Metanfetamina (P45, 2006)', '13 % con cribado positivo de psicosis y 23 % con algún síntoma en el último año.'),
            ('GHB, retirada (P46, P47)', 'inicio 1–6 h tras la última dosis; duración de 5 a 15 días (2001, 2004).'),
            ('Cannabis (P50, 2015)', 'inicio de síntomas maníacos, OR 2,97 (1,80–4,90); seguimiento medio de 3,9 años.'),
            ('Catinonas (P51, 2011)', 'efecto simpaticomimético; datos en parte de informes de usuarios.'),
            ('Antidepresivos (P39, 2010)', 'manía en el 12,5 % con antidepresivo frente al 7,5 % sin él.'),
        ]),
        cards=('Lo calibrado es la regla: un síndrome completo que persiste más allá del efecto de la exposición tiene relevancia '
               'diagnóstica; uno o dos signos de activación no bastan (N4). No hay un plazo universal de un mes.',
               'La forma de la curva, la duración de la exposición y la trayectoria alternativa son ilustrativas; no se asignan dosis ni '
               'tiempos de eliminación.',
               'El trastorno se atribuye por su cronología (N4): si remite al cesar la exposición, gana peso el '
               'inducido; si la precede o persiste, el primario. CANMAT/ISBD incluye sustancias, fármacos y causas '
               'médicas en el diferencial (P91). Sustancias emergentes: p. %d; viraje: p. %d.' % (p(188), p(179))),
        accent=BROWN,
    )
    return carta(n, S)


def curso12(n, part=None):
    w = (gap(16) + ep('dep', 22, 'may') + gap(40) + ep('dep', 20, 'may') + gap(34) + ep('ele', 3, 'men') + gap(29)
         + ep('depx', 18, 'may') + gap(26))
    assert len(w) == 208, len(w)
    S = dict(
        title='Curso 12 · Reclasificación tras hipomanía observada', right='CAP. 8 · CARTA VITAL',
        tag='E · P14 (2011), P18 (2005), P38 (2014), P469 (2020), P568 (2017), P569 (2015) | F · N4 | I · reevaluación diagnóstica | G · esquema',
        sub='Dos depresiones leídas como unipolares y una hipomanía observada: desde ese punto, el curso entero se relee y cambia el plan de tratamiento.',
        ptitle='Carta vital: 208 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w,
        phases=[(16, 38, 'Episodio 1'), (78, 98, 'Episodio 2'), (132, 135, 'Hipomanía'), (164, 182, 'Depresión bipolar')],
        events=[(135, 'reclasificación')],
        lanes=[dict(kind='ribbon', label='DIAGNÓSTICO', sub='vigente', color=GRAY,
                    segs=[(0, 135, 'depresión recurrente', DEPC), (135, 208, 'trastorno bipolar II', MIXC)]),
               dict(kind='ribbon', label='TRATAMIENTO', sub='ilustrativo', color=TEAL,
                    segs=[(18, 60, 'antidepresivo'), (80, 120, 'antidepresivo'), (136, 208, 'eutimizante; sin antidepresivo en monoterapia')])],
        ticks=('interval', 52, 'año %d'),
        gnote='G · la hipomanía dura 3 semanas: documentada con fechas e informantes',
        left=('Cuándo se reclasifica', [
            ('Regla (N4)', 'hipomanía con criterios completos, no atribuible a otra causa (pp. %d–%d).' % (p(130), p(180))),
            ('Hipomanía subumbral (P14)', 'precedió a la progresión a bipolar; muchas conversiones no la tenían (2011).'),
            ('Riesgo acumulado (P18, 2005)', 'cada nuevo episodio depresivo añade riesgo de manía a lo largo de la vida.'),
            ('Ritmo (P568, 2017)', 'conversión anual del 3,9 % el primer año y del 0,8 % a los 5–10 años.'),
            ('Ingresados (P469, 2020)', '7,4 % a bipolar en 15 años, sobre todo el primer año tras el alta.'),
        ]),
        right_tab=('Qué cambia después', [
            ('Antidepresivo solo (P38, 2014)', 'manía con monoterapia, HR 2,83; con eutimizante, 0,79 a 0–3 meses.'),
            ('Lectura retrospectiva', 'los episodios previos pasan a leerse como depresiones bipolares.'),
            ('Cribado (P569, 2015)', 'HCL-32 detecta mejor el bipolar II que el MDQ (p = 0,018).'),
            ('Rasgos mixtos', 'la depresión posterior se dibuja con activación subumbral (p. %d).' % p(79)),
        ]),
        cards=('Lo calibrado es la regla de reclasificación: una hipomanía observada con criterios completos y sin otra causa (N4). Las '
               'cifras de los recuadros llevan su clave y su año.',
               CARD_G + '; también los tratamientos dibujados, que no son una pauta.',
               'La hipomanía con criterios completos cambia el diagnóstico (N4): los episodios previos se leen en '
               'adelante como depresiones bipolares. El antidepresivo en monoterapia se asoció a más manía (P38; curso '
               '13). La información de terceros ayuda a establecer la hipomanía (P91).'),
        accent=MIXC,
    )
    return carta(n, S)


def curso13(n, part=None):
    w = gap(4) + ep('dep', 8, 'may') + flat('dep', 'men', 3) + flat('ele', 'sub', 5) + flat('ele', 'sub', 3) + gap(17)
    assert len(w) == 40, len(w)
    alt = alt_from(w, 15, 32, flat('ele', 'men', 9) + flat('ele', 'sub', 4) + gap(4))
    S = dict(
        title='Curso 13 · Activación asociada al tratamiento', right='CAP. 8 · CARTA VITAL',
        tag='F · regla de atribución N4 | E · P38 (2014), P39 (2010), P206 (2008), P212 (2004), P904 (2026), L02 (2006) | E · P37 (2019) | G · esquema',
        sub='Dos salidas tras exponerse a un antidepresivo: activación subumbral que cede al retirarlo, o un síndrome completo que persiste y cuenta para el diagnóstico.',
        ptitle='Carta vital: 40 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, ghost=alt, ghost_lab='síndrome hipomaníaco completo que persiste: relevancia diagnóstica',
        phases=[(4, 15, 'Episodio depresivo'), (10, 20, 'Exposición', 1), (20, 40, 'Retirada y seguimiento')],
        events=[(10, 'antidepresivo'), (20, 'retirada')],
        lanes=[dict(kind='ribbon', label='ANTIDEPRESIVO', sub='monoterapia', color=MIXC, segs=[(10, 20, 'antidepresivo')]),
               dict(kind='curve', label='ACTIVACIÓN', sub='subjetiva', color=ELEC,
                    values=cv([(0, .1), (10, .1), (14, .55), (18, .6), (22, .3), (28, .12), (39, .1)], 40))],
        ticks=('marks', 4, 'sem %d'), every=1, mult=True,
        gnote='G · la activación que cede no basta (N4)',
        left=('Cuánto viraje, según la fuente', [
            ('Ensayos (P212, 2004)', 'antidepresivo 3,8 % frente a placebo 4,7 %; tricíclicos 10 % y otros 3,2 %.'),
            ('Revisión (P206, 2008)', '25 % sin antimaníaco y 14 % con él.'),
            ('Venlafaxina (L02, 2006)', 'cifra preliminar del 15,1 %, frente a sertralina 6,7 % y bupropión 5,4 %.'),
            ('Por clase (P904, 2026)', 'tricíclicos 33,7 %, ISRS 12,0 %, IMAO 8,3 %, en ingresados.'),
            ('Bipolar I frente a II (P904)', 'YMRS > 13 en el 12 % del tipo I y el 2 % del tipo II.'),
        ]),
        right_tab=('Monoterapia, eutimizante y diátesis', [
            ('Registro sueco (P38, 2014)', 'manía con antidepresivo solo, HR 2,83 (1,12–7,19) a 0–3 meses.'),
            ('Con eutimizante (P38)', 'HR 0,79 a 0–3 meses y 0,63 a 3–9 meses.'),
            ('Metaanálisis (P39, 2010)', '73 informes, 114.521 adultos: 12,5 % frente a 7,5 % de manía.'),
            ('Diátesis (P37, 2019)', 'irritabilidad y labilidad inducidas se asocian a rasgos mixtos.'),
        ]),
        cards=('Lo calibrado es la regla: la activación que cede al retirar el antidepresivo no basta; el síndrome completo que persiste '
               'más allá de su efecto fisiológico cuenta para el diagnóstico (N4).',
               'La duración de la exposición, la curva de activación y la trayectoria alternativa son ilustrativas; las tasas de los '
               'recuadros no son comparables entre sí.',
               'La activación aislada no basta: el síndrome completo que persiste más allá del efecto del fármaco cuenta '
               'como bipolar (N4). En el registro sueco, el riesgo de manía aumentó con el antidepresivo en monoterapia '
               '(HR 2,83) y no con un eutimizante asociado (HR 0,79; P38). Viraje por fuente: pp. %d–%d.' % (p(177), p(179))),
        accent=MIXC,
    )
    return carta(n, S)


def curso14(n, part=None):
    w = gap(40) + flat('ele', 'sub', 1) + ep('ele', 5, 'may') + flat('ele', 'sub', 2) + gap(2) + ep('dep', 16, 'may') + gap(14)
    for i in range(41, 46):
        w[i] = (w[i][0], w[i][1], 'p')
    assert len(w) == 80, len(w)
    S = dict(
        title='Curso 14 · Periparto', right='CAP. 8 · CARTA VITAL',
        tag='F · ventana según el sistema (N1, N3) | E · P40 (2014), P41 (2016), P1490 (2016) | H · P53 (1987) | G · ejemplo sobre un curso bipolar previo',
        sub='Una manía con psicosis en las dos primeras semanas tras el parto y una depresión posterior: la urgencia se planifica antes del parto.',
        ptitle='Carta vital: 80 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=VIOL,
        phases=[(0, 40, 'Embarazo'), (40, 80, 'Posparto'), (40, 48, 'Manía con psicosis', 1), (50, 66, 'Depresión posterior', 1)],
        events=[(40, 'parto')],
        lanes=[dict(kind='marks', label='PSICOSIS', sub='en el episodio', color=VIOL, flags=flags(w, 'p'),
                    notes=[(46, 'urgencia')]),
               dict(kind='curve', label='SUEÑO', sub='horas, relativo', color=NAVY,
                    values=cv([(0, .75), (34, .7), (40, .35), (44, .2), (48, .45), (60, .55), (79, .7)], 80))],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · sin profilaxis dibujada durante el embarazo',
        left=('Riesgo de recaída posparto (P41, 2016)', [
            ('Metaanálisis', '37 artículos, 5.700 partos en 4.023 pacientes de alto riesgo.'),
            ('Recaída global', '35 % (IC 95 % 29–41).'),
            ('Bipolar, episodio grave', '17 % (13–21); con psicosis posparto previa, 29 % (20–41).'),
            ('Sin profilaxis', '66 % (57–75) de recaída en las que no tomaban medicación en el embarazo.'),
            ('Con profilaxis', '23 % (14–37).'),
        ]),
        right_tab=('Ventana, vigilancia y atribución', [
            ('DSM-5-TR (N1)', 'especificador «con inicio en el periparto» para episodios del ánimo.'),
            ('CIE-11 (N3)', 'categoría para los trastornos asociados al embarazo, parto y puerperio.'),
            ('Lancet (P40, 2014)', 'el suicidio es una de las principales causas de muerte materna.'),
            ('Sueño (H · P53)', 'la pérdida de sueño como vía final común hacia la manía.'),
            ('Qué se registra', 'historia afectiva, sueño y psicosis respecto del episodio (p. %d).' % p(186)),
        ]),
        cards=('Las cifras de recaída y profilaxis proceden del metaanálisis de Wesseloo (P41) y llevan su año. La ventana formal depende '
               'del sistema y se toma del texto oficial (N1, N3).',
               'El momento de la manía, su duración, la depresión posterior y la curva de sueño son ilustrativos: un ejemplo, no un '
               'promedio.',
               'La psicosis o la manía tras el parto es una urgencia psiquiátrica (P1490). Con trastorno bipolar recayó el 66 % sin '
               'profilaxis en el embarazo y el 23 % con ella (P41). CANMAT/ISBD aconseja tratar el plan de embarazo al menos tres '
               'meses antes de la concepción (P91).'),
    )
    return carta(n, S)


# ================================================================== CAP. 9 · poblaciones
def curso15(n, part=None):
    days = []
    for d in range(112):
        if d < 56:
            lev = 'may' if (d % 3) else 'men'
            days.append(('mix', lev, 'p' if d < 42 and d % 2 == 0 else ''))
        elif d < 84:
            days.append(('mix', 'men' if d % 4 == 0 else 'sub', ''))
        else:
            days.append(('mix', 'sub', '') if d % 6 == 0 else ('asx', None, ''))
    alt = alt_from(days, 56, 112, [('mix', 'may' if d % 3 else 'men', '') for d in range(56, 84)] +
                   [('mix', 'men', '') for d in range(84, 112)])
    S = dict(
        title='Curso 15 · Inicio en la adolescencia: manía mixta y ciclación', right='CAP. 9 · CARTA VITAL',
        tag='E · P92 (2012), P93 (2011), P471 (2021), P534 (2006), P775 (2015), L13 (2007) | I · fenotipo pediátrico | G · esquema diario',
        sub='TEAM: 97,5 % con manía mixta, 99,3 % con ciclación diaria y 77,1 % con psicosis; la risperidona casi duplicó la respuesta del litio.',
        ptitle='Carta vital: 16 semanas, una barra por día (ambos polos a la vez: mixto)',
        weeks=days, accent=MIXC, ghost=alt, ghost_lab='sin respuesta a las 8 semanas (litio: 35,6 % de respuesta)',
        phases=[(0, 56, 'Manía mixta con ciclación diaria'), (56, 112, 'Tras el antimaníaco')],
        events=[(14, 'risperidona')],
        lanes=[dict(kind='marks', label='PSICOSIS', sub='días con síntomas', color=VIOL, flags=flags(days, 'p')),
               dict(kind='curve', label='PESO', sub='aumento relativo', color=BROWN,
                    values=cv([(0, .1), (14, .1), (56, .55), (111, .85)], 112), notes=[(60, 'IMC y prolactina')])],
        ticks=('marks', 7, 'sem %d'), every=2, mult=False,
        gnote='G · respuesta a 8 semanas: 68,5 % frente a 35,6 % y 24 %',
        left=('TEAM (P92, 2012)', [
            ('Muestra', '279 niños y adolescentes de 6 a 15 años, TB I, sin antimaníacos previos.'),
            ('Fenotipo', 'manía mixta 97,5 %, ciclación diaria 99,3 %, psicosis 77,1 %; duración media de 4,9 años.'),
            ('Respuesta a 8 semanas', 'risperidona 68,5 %, litio 35,6 %, divalproato 24 % (p < 0,001).'),
            ('Niveles medios', 'litio 1,09 mEq/L; valproato 113,6 µg/mL; risperidona 2,57 mg.'),
            ('Precio metabólico', 'más peso, IMC y prolactina con risperidona; tirotropina con litio.'),
        ]),
        right_tab=('Prevalencia, curso y fenotipo', [
            ('Comunidad (P93, 2011)', '1,8 % (IC 95 % 1,1–3,0) en 12 estudios con 16.222 jóvenes.'),
            ('Del adolescente al adulto (P471)', 'más del 40 % repitió de adulto un episodio adolescente (2021).'),
            ('Inicio < 18 años (P534, 2006)', 'más episodios mixtos que el inicio entre los 20 y los 30.'),
            ('Depresión infantil (L13, 2007)', 'el 49 % pasó a bipolar a los 21 años (33 % bipolar I; Geller 2001).'),
            ('OFC, 10–17 años (P775, 2015)', '4,4 kg ganados en 8 semanas.'),
        ]),
        cards=('Las proporciones del fenotipo y de la respuesta proceden de TEAM (P92), con su fecha. La escala es diaria porque la '
               'ciclación de la muestra lo era.',
               'La secuencia de los días, la altura de cada barra, la trayectoria sin respuesta y la curva de peso son ilustrativas. La '
               'muestra TEAM es extrema y no se traslada a la adolescencia con episodios definidos.',
               'La viñeta reproduce el perfil del estudio TEAM: manía mixta con psicosis y ciclación diaria en casi '
               'todos (P92). La risperidona casi duplicó la respuesta del litio, con más aumento de peso y de prolactina '
               '(P92; pp. %d y %d).' % (p(288), p(292))),
    )
    return carta(n, S)


def curso16(n, part=None):
    w = gap(4) + ep('dep', 14, 'may') + gap(24) + flat('ele', 'sub', 2) + flat('ele', 'may', 4) + flat('ele', 'men', 3) + \
        flat('ele', 'sub', 2) + gap(25)
    assert len(w) == 78, len(w)
    S = dict(
        title='Curso 16 · Manía de inicio tardío tratada con litio', right='CAP. 9 · CARTA VITAL',
        tag='E · P94 (2017), P533 (2006), P711 (2026) | F · D01 (R1–R2), N12 | E · Blazer (2002) | G · solo el tramo de 9 semanas tiene base',
        sub='GERI-BD (60 años o más): respuesta a 9 semanas del 79 % con litio y del 73 % con divalproato, con litemias de 0,80–0,99 y más temblor.',
        ptitle='Carta vital: 78 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL,
        phases=[(4, 18, 'Antecedente depresivo'), (42, 53, 'Manía tardía · 9 semanas'), (53, 78, 'Continuación')],
        events=[(44, 'litio')],
        lanes=[dict(kind='curve', label='LITEMIA', sub='mEq/L, relativa', color=TEAL,
                    values=cv([(0, 0), (43, 0), (44, .2), (47, .62), (77, .66)], 78), band=(.58, .72, '0,80–0,99 mEq/L')),
               dict(kind='curve', label='TEMBLOR', sub='intensidad', color=BROWN,
                    values=cv([(0, .05), (44, .05), (48, .45), (60, .35), (77, .3)], 78))],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · antes y después del ensayo: ilustrativo',
        left=('GERI-BD (P94, 2017)', [
            ('Diseño', '224 pacientes de 60 años o más, 9 semanas, doble ciego.'),
            ('Respuesta', 'litio 79 %, divalproato 73 %; diferencias de proporciones no significativas.'),
            ('Cambio en la YMRS', 'el modelo longitudinal favoreció al litio: 3,90 puntos (IC 97,5 % 1,71–6,09).'),
            ('Concentraciones', 'litio 0,80–0,99 mEq/L; valproato 80–99 µg/mL.'),
            ('Tolerancia', 'abandono alto en ambos brazos; más temblor con litio; sedación similar.'),
        ]),
        right_tab=('Edad avanzada: qué cambia', [
            ('Inicio > 50 años (P533, 2006)', 'menos manía psicótica y más depresión grave con psicosis (32,0 % frente a 17,0 %).'),
            ('Presentación (Blazer, 2002)', 'la manía tardía tiende a ser irritable o colérica.'),
            ('Riñón (N12)', 'evitar el litio con aclaramiento < 30 mL/min; entre 30 y 89, dosis menores.'),
            ('Interacciones (D01)', 'tiazidas, IECA, ARA-II y AINE elevan la litemia (p. %d).' % p(287)),
            ('Litemia en mayores (P711)', 'revisión del grupo de trabajo de la ISBD (2026; p. %d).' % p(208)),
        ]),
        cards=('Solo las 9 semanas del ensayo tienen base empírica (P94): respuesta, litemia objetivo y temblor. El antecedente y la '
               'continuación son ilustrativos.',
               'La forma de la manía, las curvas de litemia y de temblor y su escala son esquemáticas; la banda marca el intervalo del '
               'protocolo, no una recomendación.',
               'Litio y divalproato tuvieron respuestas parecidas a las 9 semanas, con más temblor con litio (P94). En '
               'los mayores, CANMAT/ISBD pide atención estricta a la farmacocinética, las interacciones y los efectos '
               'adversos, e investigar una manía orgánica si la primera llega después de los 50 años (P91; p. %d).' % (p(107))),
    )
    return carta(n, S)


# ================================================================== utilidades adicionales
def g(seq):
    """Trayectoria alternativa sin trazo en los tramos sin síntomas."""
    return [None if (w[0] == 'asx' or w[1] is None) else w for w in seq]


def func_from(weeks, base=0.86, win=3):
    """Funcionamiento ilustrativo derivado de la gravedad de cada semana, suavizado."""
    drop = {None: 0.0, 'sub': 0.25, 'men': 0.45, 'may': 0.66}
    raw = [base - (0 if w[0] == 'asx' else drop[w[1]]) for w in weeks]
    out = []
    for i in range(len(raw)):
        a, b = max(0, i - win), min(len(raw), i + win + 1)
        out.append(sum(raw[a:b]) / float(b - a))
    return out


def func_lane(weeks, notes=()):
    return dict(kind='curve', label=FUNC, sub='arriba, mejor', color=GREEN, values=func_from(weeks), notes=list(notes))


CAP12, CAP15, CAP16 = 'CAP. 12 · CARTA VITAL', 'CAP. 15 · CARTA VITAL', 'CAP. 16 · CARTA VITAL'


# ================================================================== CAP. 12 · mantenimiento
def curso17(n, part=None):
    pre = gap(6) + ep('dep', 20) + gap(12) + ep('ele', 8) + gap(16) + ep('dep', 18) + gap(10) + ep('ele', 7) + gap(7)
    post = gap(14) + flat('dep', 'sub', 6) + gap(22) + flat('dep', 'sub', 4) + flat('dep', 'men', 4) + flat('dep', 'sub', 4) + \
        gap(20) + flat('dep', 'sub', 6) + gap(24)
    w = pre + post
    assert len(w) == 208, len(w)
    alt = alt_from(w, 104, 208, g(gap(8) + ep('dep', 18) + gap(12) + ep('ele', 8) + gap(18) + ep('dep', 18) + gap(12) +
                                  ep('ele', 7) + gap(3)))
    S = dict(
        title='Curso 17 · Mantenimiento con litio: antes y después', right=CAP12,
        tag='E · P88 (2014), P561 (2022), P89 (2012), P335 (2010), P100 (2013) | F · N12 (2022) | G · secuencia ilustrativa',
        sub='Con litio desaparecen las manías y queda una depresión subumbral: RR de recurrencia maníaca 0,52 y depresiva 0,78 (P88, 2014).',
        ptitle='Carta vital: 4 años, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='sin litio: el patrón previo continúa (ilustrativo)',
        phases=[(0, 104, 'Antes del litio: episodios de ambos polos'), (104, 208, 'Con litio: sin manías; depresión subumbral residual')],
        events=[(104, 'inicio del litio')],
        lanes=[dict(kind='curve', label='LITEMIA', sub='mmol/L, relativa', color=TEAL,
                    values=cv([(0, 0), (103, 0), (104, .25), (108, .6), (207, .62)], 208), band=(.54, .7, '0,6–0,8 mmol/L')),
               func_lane(w)],
        gnote='G · banda: intervalo de mantenimiento, no meta individual',
        left=('Lo que previene el litio', [
            ('Metaanálisis (P88, 2014)', '7 ECA con 1.580 pacientes: RR de cualquier recurrencia 0,66; maníaca 0,52; depresiva 0,78.'),
            ('Litemia por polo (P561)', 'seis ensayos y 975 pacientes: para el mismo efecto, la depresión exigió 1,13 mmol/L y la manía, 0,60 (2022).'),
            ('Índice de polaridad (P89)', 'litio 1,39: perfil algo más antimaníaco que antidepresivo (2012; p. %d).' % p(272)),
            ('BALANCE (P335, 2010)', 'abierto, 330 pacientes: recaída del 54 % con litio y valproato, 59 % con litio y 69 % con valproato.'),
            ('Suicidio (P100, 2013)', '48 ECA: OR 0,13 (0,03–0,66) frente a placebo; autolesiones sin diferencia clara.'),
        ]),
        right_tab=('Litemia y vigilancia (N12, N13)', [
            ('Mantenimiento', 'ISBD/IGSLI 0,6–0,8 a unas 12 h (p. %d); NICE 0,6–0,8 al empezar y 0,8–1 tras recaída (N13, 2014).' % p(297)),
            ('Cuándo medir (N12)', 'a los 3 días, 12 h después de la última dosis, y tras cada cambio de dosis o de fármaco que interactúe.'),
            ('Riñón y tiroides (N12)', 'evitar con aclaramiento < 30 mL/min; tiroides antes, a los 3 meses y cada 6–12 meses; calcio.'),
            ('Interacciones (D01)', 'tiazidas, IECA, ARA-II, AINE y deshidratación elevan la litemia (p. %d).' % p(393)),
            ('Cinética (N12)', 'no se metaboliza ni se une a proteínas; semivida de 18 a 36 h.'),
        ]),
        cards=('El RR por polo (P88, 2014), la litemia necesaria para cada polo (P561, 2022), el índice de polaridad (P89, 2012) y '
               'BALANCE (P335, 2010) son datos publicados, con su fecha.',
               'Los episodios previos, su orden, la depresión subumbral residual, la trayectoria sin litio y las curvas de litemia y de '
               'funcionamiento son ilustrativos.',
               'El litio protege más del polo maníaco (RR 0,52) que del depresivo (0,78; P88), y prevenir la depresión '
               'exigió litemias más altas (P561). CANMAT/ISBD advierte que los síntomas depresivos subsindrómicos '
               'persisten pese al tratamiento, deterioran la función y deben tratarse (P91; pp. %d–%d).' % (p(308), p(310))),
    )
    return carta(n, S)


def curso18(n, part=None):
    w = gap(2) + ep('dep', 20) + gap(10) + ep('dep', 18) + gap(2) + flat('dep', 'sub', 6) + gap(14) + flat('dep', 'sub', 4) + \
        gap(8) + ep('ele', 5, 'men') + gap(15)
    assert len(w) == 104, len(w)
    alt = alt_from(w, 58, 104, g(gap(8) + ep('dep', 18) + gap(20)))
    S = dict(
        title='Curso 18 · Lamotrigina: titulación y prevención depresiva', right=CAP12,
        tag='E · D04 [L2, E3], P89 (2012), P857 (2022) | F · N15 (FDA, 10/2025), ficha española | G · secuencia ilustrativa',
        sub='La titulación retrasa seis semanas la dosis eficaz; después se espacian las depresiones, pero la hipomanía no queda prevenida.',
        ptitle='Carta vital: 2 años, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='sin lamotrigina: nueva depresión mayor (ilustrativo)',
        phases=[(0, 52, 'Predominio depresivo'), (52, 58, 'Titulación'), (58, 104, 'Mantenimiento con lamotrigina')],
        events=[(52, 'inicio'), (58, '200 mg/d')],
        lanes=[dict(kind='ribbon', label='DOSIS', sub='mg/d', color=TEAL,
                    segs=[(52, 54, '', (0.55, 0.75, 0.72)), (54, 56, '', (0.40, 0.66, 0.63)), (56, 58, '', (0.26, 0.56, 0.53)),
                          (58, 104, 'lamotrigina 200 mg/d')]),
               func_lane(w)],
        gnote='G · titulación: 25, 50, 100 y 200 mg/d en 6 semanas',
        left=('Titulación y eficacia', [
            ('Titulación (N15)', '25 mg/d dos semanas, 50 mg/d dos semanas, 100 mg/d la quinta y 200 mg/d desde la sexta.'),
            ('Prevención depresiva (D04)', 'depresión al año del 43 % frente al 55 % [D04 · L2].'),
            ('Frente a litio (D04 · E3)', 'RR de recurrencia maníaca 2,13 [1,32–3,44]: protege menos de la manía.'),
            ('Índice de polaridad (P89)', '0,40, el perfil más antidepresivo de la serie (2012; p. %d).' % p(272)),
            ('Depresión aguda', 'la monoterapia no separó del placebo; la señal aparece en los graves y añadida (P341–P352).'),
        ]),
        right_tab=('Ficha, piel y límites', [
            ('Exantema grave (N15)', 'del 0,08 al 0,3 % en adultos (recuadro revisado en 10/2025); incluye el alelo HLA-B*1502.'),
            ('Registro alemán (L13, 2007)', 'exantema grave en torno a 1 de cada 5.000; sin rango terapéutico.'),
            ('Ficha española', 'solo prevención de episodios depresivos en el TB I con predominio depresivo; no en menores de 18 años.'),
            ('Ciclación rápida (P857, 2022)', 'uno de los dos tratamientos con más de cinco estudios; no superó al placebo en ningún polo.'),
            ('CANMAT/ISBD (P91, 2018)', 'primera línea en la depresión bipolar I y en el mantenimiento.'),
        ]),
        cards=('La pauta de titulación y el riesgo de exantema (N15, 2025), la prevención depresiva y la desventaja antimaníaca frente '
               'al litio (D04) y el índice de polaridad (P89, 2012) proceden de fuentes fechadas.',
               'El orden de los episodios, la hipomanía del mantenimiento, la trayectoria sin lamotrigina y la curva de '
               'funcionamiento son ilustrativos.',
               'La titulación lenta, exigida por el riesgo de exantema grave (N15), deja unas seis semanas hasta la '
               'dosis de 200 mg. En el mantenimiento espacia las depresiones (D04 · L2), pero protege menos que el litio '
               'frente a la manía (RR 2,13; D04 · E3; pp. %d–%d).' % (p(335), p(337))),
    )
    return carta(n, S)


# ================================================================== CAP. 15 · cursos farmacológicos
def curso19(n, part=None):
    w = flat('dep', 'sub', 2) + flat('dep', 'men', 2) + flat('dep', 'may', 4) + flat('dep', 'may', 2) + flat('dep', 'men', 3) + \
        flat('dep', 'sub', 3) + gap(14) + flat('dep', 'sub', 4) + gap(30)
    assert len(w) == 64, len(w)
    alt = alt_from(w, 8, 28, flat('dep', 'may', 4) + flat('dep', 'men', 7) + flat('dep', 'sub', 9))
    S = dict(
        title='Curso 19 · Quetiapina: depresión aguda y continuación', right=CAP15,
        tag='E · D05 [T2, T6, T7], P85 (2021), P89 (2012) | F · N19 (FDA, 4/2025), CIMA: depresión TB I y TB II | G · secuencia ilustrativa',
        sub='Respuesta en BOLDER I del 57,6 % frente al 36,1 %; en la continuación, HR depresivo 0,43 y maníaco 0,75 (intervalo que incluye 1).',
        ptitle='Carta vital: 64 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo en la fase aguda: respuesta del 36,1 % (ilustrativo)',
        phases=[(0, 8, 'Basal'), (8, 16, 'Fase aguda · 8 semanas'), (16, 64, 'Continuación tras la respuesta')],
        events=[(8, 'quetiapina 300 mg')],
        lanes=[dict(kind='curve', label='SEDACIÓN', sub='intensidad', color=VIOL,
                    values=cv([(0, .05), (8, .05), (9, .8), (12, .55), (20, .3), (63, .25)], 64)),
               dict(kind='curve', label='PESO', sub='aumento relativo', color=BROWN,
                    values=cv([(0, .05), (8, .05), (16, .3), (40, .55), (63, .65)], 64), notes=[(18, '+1,17 kg en 6–8 semanas (P85)')])],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · forma de las curvas: ilustrativa',
        left=('Eficacia en la depresión bipolar', [
            ('BOLDER I (D05 · T2)', 'respuesta del 57,6 % con 300 mg frente al 36,1 % con placebo en 8 semanas; TB I y TB II (P356).'),
            ('Red de ensayos (P85, 2021)', 'diferencia MADRS −4,8 [−5,9 a −3,7] frente a placebo (p. %d).' % p(265)),
            ('Continuación (D05 · T7)', 'HR de recaída depresiva 0,43 y maníaca 0,75, con intervalo que incluye 1.'),
            ('Ensayo 144 (D05 · T6)', 'retirada aleatorizada tras estabilizarse con quetiapina: HR 0,29 maníaco y 0,30 depresivo.'),
            ('Índice de polaridad (P89)', '1,14: protección parecida de ambos polos (2012; p. %d).' % p(272)),
        ]),
        right_tab=('Ficha y seguridad (N19)', [
            ('Autorización', 'CIMA: depresión del TB I y del TB II; FDA: depresión bipolar en monoterapia.'),
            ('Dosis', '300 mg al acostarse, que la FDA fija también como máximo; 600 mg no añadió beneficio.'),
            ('Metabolismo', 'mantenimiento: glucemia ≥ 126 mg/dL en el 10,7 % frente al 4,6 %; depresión: peso ≥ 7 % en el 8 % frente al 2 %.'),
            ('Interacción', 'CYP3A4: un sexto de la dosis con inhibidores potentes y hasta 5 veces con inductores; semivida de unas 6 h.'),
            ('Menores de 18 (P363)', 'la forma prolongada fracasó en la depresión bipolar adolescente.'),
        ]),
        cards=('Las respuestas de BOLDER I y las HR de continuación (D05), la diferencia en la MADRS y el peso a 6–8 semanas (P85, 2021) '
               'y las cifras metabólicas de la ficha (N19, 4/2025) son datos publicados.',
               'La forma del episodio, la trayectoria con placebo y las curvas de sedación y de peso son ilustrativas.',
               'Es una de las opciones autorizadas en España para la depresión del TB I y del TB II (CIMA). La '
               'continuación protegió frente a la recaída depresiva; la antimaníaca no alcanzó significación (D05 · T7). '
               'La glucemia y el peso subieron más que con placebo (pp. %d–%d).' % (p(338), p(340))),
    )
    return carta(n, S)


def curso20(n, part=None):
    w = flat('dep', 'sub', 2) + flat('dep', 'men', 2) + flat('dep', 'may', 4) + flat('dep', 'may', 4) + flat('dep', 'men', 4) + \
        flat('dep', 'men', 6) + flat('dep', 'sub', 8) + gap(14)
    assert len(w) == 44, len(w)
    alt = alt_from(w, 4, 12, flat('dep', 'may', 5) + flat('dep', 'men', 3))
    S = dict(
        title='Curso 20 · Litio en depresión bipolar aguda: efecto incierto', right=CAP15,
        tag='E · D01 [T3, E7], P854 (2022), P88 (2014), P100 (2013) | G · P91 (2018), P300 (2016) | I · trazo gris: placebo en el mismo ensayo',
        sub='EMBOLDEN I: MADRS −13,60 con litio frente a −11,81 con placebo (p = 0,123); RR de respuesta 1,18 (0,99–1,41).',
        ptitle='Carta vital: 44 semanas, una barra por semana (abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo en el mismo ensayo (MADRS −11,81)',
        phases=[(0, 4, 'Basal'), (4, 12, 'Fase aguda con litio · 8 sem'), (12, 44, 'Revisión de la estrategia')],
        events=[(4, 'inicio del litio'), (12, 'revisión')],
        lanes=[dict(kind='curve', label='LITEMIA', sub='mEq/L, relativa', color=TEAL,
                    values=cv([(0, 0), (4, 0), (5, .3), (7, .55), (43, .58)], 44), band=(.5, .62, 'media alcanzada 0,61 mEq/L')),
               func_lane(w)],
        ticks=('marks', 4, 'sem %d'), every=1, mult=True,
        gnote='G · la diferencia con el placebo no fue significativa',
        left=('EMBOLDEN I (D01 · T3)', [
            ('Cambio en la MADRS', '−13,60 con litio frente a −11,81 con placebo a las 8 semanas (p = 0,123).'),
            ('Respuesta', 'RR 1,18 (0,99–1,41): el intervalo incluye 1.'),
            ('Litemia media', '0,61 mEq/L en el brazo de litio.'),
            ('Revisión de 2022 (P854)', 'en la depresión aguda, el litio solo mostró efecto combinado.'),
            ('Termómetro (p. %d)' % p(243), 'ordena la distancia entre ensayos, guías y opinión de expertos.'),
        ]),
        right_tab=('Guías y fases', [
            ('CANMAT/ISBD (P91, 2018)', 'primera línea en la depresión bipolar I por el conjunto de las fases.'),
            ('BAP (P300, 2016)', 'califica de decepcionante su eficacia en la depresión aguda.'),
            ('Prevención (P88, 2014)', 'RR de recurrencia depresiva 0,78, menor efecto que en la maníaca (0,52).'),
            ('Suicidio (P100, 2013)', '48 ECA: OR 0,13 (0,03–0,66) frente a placebo.'),
            ('Litemia en mantenimiento', 'ISBD/IGSLI 0,6–0,8 a unas 12 h (p. %d); NICE, 0,8–1 tras una recaída (N13).' % p(297)),
        ]),
        cards=('Las cifras de EMBOLDEN I y la litemia media (D01), la revisión de 2022 (P854) y las posiciones de CANMAT/ISBD (P91, '
               '2018) y de la BAP (P300, 2016) proceden de fuentes fechadas.',
               'La forma del episodio, la trayectoria con placebo y las curvas de litemia y de funcionamiento son ilustrativas; la banda '
               'marca la media alcanzada, no un objetivo.',
               'En EMBOLDEN I el litio no separó del placebo (D01 · T3). CANMAT/ISBD lo mantiene en primera línea por el '
               'conjunto de las fases (P91) y la BAP califica de decepcionante su eficacia aguda (P300); el termómetro '
               'de la p. %d ordena esa discrepancia. Previene recaídas (P88) y redujo el suicidio (P100; pp. %d–%d).' % (p(243), p(308), p(310))),
    )
    return carta(n, S)


def curso21(n, part=None):
    w = flat('ele', 'sub', 1) + flat('ele', 'men', 1) + flat('ele', 'may', 3) + flat('ele', 'men', 2) + flat('ele', 'sub', 2) + \
        gap(30) + ep('dep', 14) + gap(51)
    assert len(w) == 104, len(w)
    alt = alt_from(w, 40, 104, g(gap(18) + ep('ele', 8) + gap(38)))
    S = dict(
        title='Curso 21 · Aripiprazol: manía aguda y mantenimiento antimaníaco', right=CAP15,
        tag='E · D09 [T1, T4], P807 (2006), P646 (2011), P818 (2017), P809 (2008), P89 (2012) | F · D09 (CIMA), N58, N70 | G · secuencia ilustrativa',
        sub='Manía: YMRS −12,0 frente a −9,7 (Young 2009). Mantenimiento: HR maníaco 0,35 (0,16–0,75); depresivo 0,81 (0,36–1,81).',
        ptitle='Carta vital: 2 años, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='retirada a placebo: recaída maníaca (ilustrativo)',
        phases=[(0, 9, 'Manía'), (9, 104, 'Mantenimiento con aripiprazol: depresión intercurrente no prevenida')],
        events=[(1, '')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL, segs=[(1, 104, 'aripiprazol 15 mg/d')]),
               dict(kind='curve', label='ACATISIA', sub='intensidad', color=OCHRE,
                    values=cv([(0, 0), (1, 0), (3, .7), (8, .35), (20, .12), (103, .1)], 104))],
        gnote='G · la acatisia se concentra al inicio',
        left=('Ensayos de retirada (D09, P807–P818)', [
            ('Manía (Young 2009)', 'YMRS −12,0 frente a −9,7 con placebo.'),
            ('Keck 2006 (P807)', 'oral, 26 semanas: recaída del 25 % frente al 43 %.'),
            ('Keck 2007 (D09 · T4)', 'HR maníaco 0,35 (0,16–0,75); depresivo 0,81 (0,36–1,81).'),
            ('Marcus 2011 (P646)', 'añadido, 52 semanas: 17 % frente a 29 %.'),
            ('Calabrese 2017 (P818)', 'mensual, 52 semanas: 26,5 % frente a 51,1 %. Ninguno redujo las recaídas depresivas.'),
        ]),
        right_tab=('Ficha y tolerancia', [
            ('Dosis (D09)', 'inicio con 15 mg/d y máximo de 30 mg; semivida de 75 h (146 h en metabolizadores lentos del CYP2D6).'),
            ('Acatisia (P809)', '18,6 % frente a 5,4 % añadido a litio o valproato.'),
            ('Impulsos (N70)', 'juego, compras, atracones y sexualidad patológicos: cambio de seguridad del 3-may-2016.'),
            ('España (D09)', 'manía moderada a grave y prevención de nuevos episodios maníacos en quien respondió.'),
            ('Índice de polaridad (P89)', '4,38: perfil claramente antimaníaco (2012; p. %d).' % p(272)),
        ]),
        cards=('Las cifras de manía y de mantenimiento (D09, P807, P646, P818), la acatisia (P809), la semivida (D09) y el índice de '
               'polaridad (P89, 2012) son datos publicados, con su fecha.',
               'La forma de la manía, la depresión intercurrente, la recaída tras retirar el fármaco y la curva de acatisia son '
               'ilustrativas.',
               'La prevención demostrada es antimaníaca (HR 0,35; D09 · T4); la depresiva no fue significativa en ningún '
               'ensayo (P807, P646, P818). La ficha pide preguntar por las conductas impulsivas (D09), y la acatisia fue '
               'más frecuente que con placebo (P809; pp. %d–%d).' % (p(326), p(328))),
    )
    return carta(n, S)


def curso22(n, part=None):
    w = flat('dep', 'sub', 1) + flat('dep', 'men', 1) + flat('dep', 'may', 2) + flat('dep', 'may', 2) + flat('dep', 'men', 3) + \
        flat('dep', 'sub', 3) + gap(3) + flat('ele', 'sub', 2) + gap(43)
    assert len(w) == 60, len(w)
    alt = alt_from(w, 4, 20, flat('dep', 'may', 5) + flat('dep', 'men', 6) + flat('dep', 'sub', 5))
    S = dict(
        title='Curso 22 · Olanzapina-fluoxetina en depresión bipolar I', right=CAP15,
        tag='E · D07 [T2, T5], P255 (2003), P85 (2021), P857 (2022), P775 (2015) | F · N56, N68 (Symbyax), D07 | G · secuencia ilustrativa',
        sub='Tohen 2003: respuesta del 56,1 % frente al 30,4 %; manía emergente 6,4 % frente a 6,7 % (p = 0,86); el peso crece con la exposición.',
        ptitle='Carta vital: 60 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo en la fase aguda: respuesta del 30,4 % (ilustrativo)',
        phases=[(0, 4, 'Basal'), (4, 12, 'Fase aguda · 8 semanas'), (12, 60, 'Continuación: duración por decidir')],
        events=[(4, 'OFC 6/25 mg')],
        lanes=[dict(kind='curve', label='PESO', sub='aumento relativo', color=BROWN,
                    values=cv([(0, .03), (4, .03), (12, .35), (30, .62), (59, .85)], 60),
                    notes=[(12, '+2,88 kg en 6–8 semanas (P85)')]),
               func_lane(w)],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · activación transitoria subumbral',
        left=('Tohen 2003 (P255; D07 · T2)', [
            ('Diseño', 'OFC (86 pacientes) frente a olanzapina sola (370) y placebo, 8 semanas; sin brazo de fluoxetina sola.'),
            ('Respuesta', '56,1 % con OFC frente a 30,4 % con placebo; olanzapina sola, 39 %.'),
            ('Manía emergente', '6,4 % frente a 6,7 % (p = 0,86).'),
            ('Ciclación rápida (P857, 2022)', 'olanzapina con o sin fluoxetina, g = 1,01 en la depresión frente a 0,60 con placebo.'),
            ('10 a 17 años (P775, 2015)', '4,4 kg ganados en 8 semanas.'),
        ]),
        right_tab=('Peso y autorización', [
            ('Peso en la ficha (N56)', '2,6 kg a 6 semanas; 5,6 kg a 48 semanas o más, con ganancia ≥ 7 % en el 64 %.'),
            ('Triglicéridos (N56)', '+50 mg/dL o más en el 39,6 % hasta 12 semanas y en el 61,4 % a 48 semanas o más.'),
            ('EE. UU. (N68)', 'Symbyax, aprobado el 24-dic-2003: depresión del TB I en adultos y de 10 a 17 años.'),
            ('España (D07)', 'sin presentación conjunta; se prescriben por separado y la depresión bipolar es uso fuera de ficha.'),
            ('Guías (D07)', 'VA/DoD 2023: evidencia insuficiente; NICE 2014 y CANMAT 2018: opción o segunda línea.'),
        ]),
        cards=('La respuesta, la manía emergente y el diseño (P255, 2003), la ganancia de peso por tramos de exposición (N56; P85, '
               '2021) y las autorizaciones (N68, D07) son datos publicados, con su fecha.',
               'La forma del episodio, la activación subumbral, la trayectoria con placebo y la curva de peso son ilustrativas; el peso '
               'real varía mucho entre pacientes.',
               'En ocho semanas casi duplicó la respuesta del placebo sin más manía emergente (P255). En España no '
               'existe como producto y la duración óptima de la continuación sigue sin definir (D07). El peso y los '
               'lípidos crecen con la exposición (N56; pp. %d–%d).' % (p(320), p(322))),
    )
    return carta(n, S)


def curso23(n, part=None):
    w = flat('dep', 'sub', 1) + flat('dep', 'men', 1) + flat('dep', 'may', 2) + flat('dep', 'may', 2) + flat('dep', 'men', 2) + \
        flat('dep', 'sub', 2) + gap(20) + ep('dep', 12) + gap(18)
    assert len(w) == 60, len(w)
    alt = alt_from(w, 10, 60, g(gap(17) + ep('dep', 13) + gap(20)))
    S = dict(
        title='Curso 23 · Cariprazina: respuesta depresiva sin prevención demostrada', right=CAP15,
        tag='E · P884 (2016), P885 (2019), P886 (2020), P887 (2020), P583 (2024), P582 (2020), D10 [T3–T5] | F · N74 (FDA, 2019) | G · secuencia',
        sub='Diferencia en la MADRS de −4,0 con 1,5 mg/d (P884); en el mantenimiento, recaída del 17,9 % frente al 19,7 % (HR 0,89, sin superioridad).',
        ptitle='Carta vital: 60 semanas, una barra por semana (abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo en la continuación: recaída parecida (ilustrativo)',
        phases=[(0, 4, 'Basal'), (4, 10, 'Aguda · 6 sem'), (10, 60, 'Continuación: recurrencia depresiva')],
        events=[(4, '')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL, segs=[(4, 60, 'cariprazina 1,5 mg/d')]),
               dict(kind='curve', label='ACATISIA', sub='intensidad', color=OCHRE,
                    values=cv([(0, 0), (4, 0), (6, .6), (10, .35), (20, .15), (59, .12)], 60))],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · la recurrencia ilustra un mantenimiento sin superioridad',
        left=('Depresión del TB I (P884–P887)', [
            ('Fase 2, 8 sem (P884, 2016)', '571 pacientes: 1,5 mg −4,0 (IC 95 % −6,3 a −1,6); 3 mg −2,5, no significativa tras ajuste.'),
            ('Fase 3 (P885, 2019)', '480 pacientes, 6 semanas: 1,5 mg −2,5 (−4,6 a −0,4); 3 mg −3,0 (−5,1 a −0,9).'),
            ('Fase 3 (P886, 2020)', '493 pacientes, 6 semanas: 1,5 mg −2,5 (p ajustada = 0,0417); 3 mg, no significativa.'),
            ('Fase 2 (P887, 2020)', 'TB I y TB II, 233 pacientes: ninguna dosis separó del placebo; ensayo fallido según la ficha.'),
            ('Pinto 2020 (P582)', 'depresión: DME −0,26 con 1,5 mg y −0,21 con 3 mg en la MADRS, efectos pequeños.'),
        ]),
        right_tab=('Mantenimiento, ficha y tolerancia', [
            ('Mantenimiento (P583, 2024)', '3 mg 17,9 % (HR 0,89 [0,5–1,5]); 1,5 mg 16,8 % (HR 0,83); placebo 19,7 %, recaída baja.'),
            ('FDA (N74)', 'depresión del TB I desde el 24-may-2019; en España, fuera de ficha.'),
            ('CANMAT/ISBD 2023 (P201)', 'la sube a primera línea en la depresión del TB I.'),
            ('Acatisia (P580)', '22 % frente a 6 % en la fase II de manía; aparece en todos los ensayos.'),
            ('Peso (P85, 2021)', '+0,65 kg frente a placebo en 6–8 semanas.'),
        ]),
        cards=('Las diferencias en la MADRS (P884–P886), el ensayo negativo (P887), el mantenimiento sin superioridad (P583, 2024), la '
               'autorización de la FDA (N74, 2019) y el peso (P85, 2021) son datos publicados, con su fecha.',
               'La forma del episodio, la recurrencia, la trayectoria con placebo y la curva de acatisia son ilustrativas.',
               'Respuesta depresiva aguda con 1,5 mg/d (P884–P886); en el mantenimiento no hubo superioridad sobre el '
               'placebo (P583). La actualización de 2023 la sube a primera línea en la depresión del TB I (P201). Fuera '
               'de ficha en España; la acatisia aparece en todos los ensayos (P580; pp. %d–%d).' % (p(353), p(354))),
    )
    return carta(n, S)


def curso24(n, part=None):
    w = gap(4) + ep('ele', 8) + gap(22) + ep('ele', 9) + gap(14) + flat('ele', 'sub', 2) + gap(30) + ep('dep', 16) + gap(51)
    assert len(w) == 156, len(w)
    alt = alt_from(w, 59, 156, g(gap(18) + ep('ele', 9) + gap(30) + ep('ele', 8) + gap(32)))
    S = dict(
        title='Curso 24 · Risperidona de acción prolongada: prevención por polo', right=CAP15,
        tag='E · P830 (2010), P772 (2012), P89 (2012) | F · D08 [T2, T3], N71 | I · inyectable sin indicación bipolar en España | G · secuencia ilustrativa',
        sub='Quiroz 2010: menos recurrencias con elevación del ánimo (p < 0,001) y ninguna diferencia en las depresivas (p = 0,805).',
        ptitle='Carta vital: 3 años, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='oral con mala adherencia: nuevas manías (ilustrativo)',
        phases=[(0, 57, 'Manías recurrentes con mala adherencia oral'), (57, 156, 'Inyectable cada 2 semanas: depresión no prevenida')],
        events=[(57, 'primera inyección')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL,
                    segs=[(0, 57, 'risperidona oral, adherencia irregular', (0.62, 0.66, 0.68)), (57, 60, '', OCHRE),
                          (60, 156, 'risperidona inyectable cada 2 semanas')]),
               dict(kind='curve', label='PROLACTINA', sub='relativa', color=VIOL,
                    values=cv([(0, .2), (56, .25), (57, .3), (62, .7), (155, .72)], 156))],
        gnote='G · ocre: cobertura oral durante la latencia de unas 3 semanas',
        left=('Quiroz 2010 (P830; D08 · T2)', [
            ('Diseño', 'inyectable en monoterapia, 303 aleatorizados, hasta 24 meses, en pacientes estabilizados.'),
            ('Elevación del ánimo', 'recurrencia menor que con placebo (p < 0,001).'),
            ('Depresión', 'sin diferencia (p = 0,805); tampoco en Vieta (P772, p = 0,655).'),
            ('Peso (P830)', 'ganancia ≥ 7 % en el 12 % frente al 3 %.'),
            ('Índice de polaridad (P89)', '12,09: el perfil más antimaníaco de la serie (2012; p. %d).' % p(272)),
        ]),
        right_tab=('Ficha y cinética (N71, D08)', [
            ('Latencia (D08)', 'unas 3 semanas de liberación: requiere cobertura oral al inicio.'),
            ('EE. UU. (N71)', 'Consta en el mantenimiento desde el 15-may-2009; Uzedy, desde 2025.'),
            ('España (D08)', 'sin indicación bipolar del inyectable: Consta y Okedi, solo en la esquizofrenia.'),
            ('Prolactina (N71)', 'elevada en el 82–87 % frente al 3–7 % en los ensayos pediátricos (ficha de 2007).'),
            ('Cinética oral (D08)', 'semivida de 3 h y de unas 24 h la fracción activa; mitad de dosis en insuficiencia renal o hepática.'),
        ]),
        cards=('La prevención por polo (P830, 2010; P772), el peso (P830), la prolactina (N71), las autorizaciones (N71, D08) y el índice '
               'de polaridad (P89, 2012) son datos publicados.',
               'La secuencia de las manías, la depresión, la trayectoria oral sin adherencia y la curva de prolactina son ilustrativas.',
               'El inyectable previno las recurrencias con elevación del ánimo y no las depresivas (P830, P772). '
               'CANMAT/ISBD aconseja ofrecer inyectables de acción prolongada cuando la psicoeducación no corrige la '
               'falta de adherencia (P91). En España no tiene indicación bipolar (D08; pp. %d–%d).' % (p(329), p(331))),
    )
    return carta(n, S)


def curso25(n, part=None):
    w = flat('ele', 'may', 2) + flat('ele', 'men', 1) + flat('ele', 'sub', 1) + gap(1) + flat('ele', 'sub', 4) + gap(17)
    assert len(w) == 26, len(w)
    S = dict(
        title='Curso 25 · Carbamazepina: autoinducción y exposición', right=CAP15,
        tag='F · N65 (FDA, 10/2022), N66 (AEMPS, 9/2026) | E · D03 [R1, T3] | I · el carril inferior representa la exposición relativa | G · esquema | relación con pp. %d–%d' % (p(317), p(319)),
        sub='Semivida de unas 36 h tras dosis única, 16–24 h en dosis repetidas y 9–10 h con otros inductores; respuesta ERC 52 % frente a 26 %.',
        ptitle='Carta vital: 26 semanas, una barra por semana (arriba, elevación)',
        weeks=w, accent=TEAL,
        phases=[(0, 4, 'Respuesta'), (4, 9, 'Autoinducción'), (9, 26, 'Exposición reajustada')],
        events=[(0, ''), (8, 'ajuste de dosis', 14)],
        notes=[(4, 'reactivación subumbral', 'up')],
        lanes=[dict(kind='curve', label='EXPOSICIÓN', sub='nivel relativo', color=TEAL,
                    values=cv([(0, .25), (1, .95), (2, .85), (4, .55), (8, .5), (9, .72), (11, .85), (25, .85)], 26),
                    notes=[(4, 'semivida: de ≈36 h a 16–24 h')]),
               func_lane(w)],
        ticks=('marks', 1, 'sem %d'), every=2, mult=True,
        thr=('hypo', 'mania'),
        gnote='G · la caída de la exposición precede a la reactivación',
        left=('Autoinducción (N65, N66)', [
            ('Dosis única', 'semivida de 35–40 h según la FDA y de 36 h según la AEMPS.'),
            ('Dosis repetidas', '12–17 h según la FDA y 16–24 h según la AEMPS; con otros inductores, 9–10 h.'),
            ('Estado estacionario (N66)', 'en 1–2 semanas; el epóxido, activo, ronda el 30 % del fármaco.'),
            ('Interacciones (N65)', 'valproato y quetiapina inhiben la epóxido hidrolasa; el aripiprazol requiere doblar la dosis.'),
            ('Anticoncepción (N66)', 'reduce los anticonceptivos hormonales; anticoncepción eficaz hasta 2 semanas después.'),
        ]),
        right_tab=('Eficacia y seguridad', [
            ('Ensayos de manía (N65)', 'YMRS −7,8 frente a −4,8 (p = 0,033) y −14,8 frente a −7,0 (p < 0,0001).'),
            ('Respuesta (D03 · T3)', 'cápsulas de liberación prolongada: 52 % frente a 26 %.'),
            ('Piel (N65)', 'SSJ/NET 1–6 por 10.000 en caucásicos, unas 10 veces más en Asia; genotipar HLA-B*1502.'),
            ('Sangre (N65)', 'anemia aplásica y agranulocitosis, 5–8 veces más que en la población general.'),
            ('Profilaxis', 'autorizada en España (N66), no por la FDA (N65).'),
        ]),
        cards=('Las semividas y el estado estacionario (N65, 2022; N66, 2026), las interacciones, la respuesta (D03) y los riesgos '
               'cutáneo y hematológico son datos de ficha o de ensayo, con su fecha.',
               'La forma de la manía, la reactivación, el momento del ajuste y las curvas de exposición y de funcionamiento son '
               'esquemáticos.',
               'La autoinducción acorta la semivida en las primeras semanas (N65, N66): la exposición cae aunque la '
               'dosis no cambie, y cae más con otros inductores. Ante una respuesta insuficiente, CANMAT/ISBD pide '
               'revisar la adherencia y la optimización del tratamiento antes de hablar de resistencia (P91; pp. %d–%d).' % (p(317), p(319))),
    )
    return carta(n, S)


def curso26(n, part=None):
    w = gap(26)
    tox = [1 if 14 <= i <= 15 else 0 for i in range(26)]
    S = dict(
        title='Curso 26 · Litio e interacción: ascenso de la litemia', right=CAP15,
        tag='F · N12 (FDA, 10/2022), N11 (AEMPS, 2024), N13 (NICE, 2014) | E · D01 [R1–R2, G4, S1] | G · esquema: escala relativa',
        sub='Tiazidas, IECA o ARA-II, AINE y deshidratación elevan la litemia; tóxica desde 1,5 mEq/L y, por encima de 3, convulsiones y coma.',
        ptitle='Carta vital: 26 semanas en eutimia; la toxicidad aparece en los carriles inferiores',
        weeks=w, accent=TEAL,
        phases=[(0, 12, 'Mantenimiento estable'), (12, 18, 'Interacción y toxicidad'), (18, 26, 'Reajuste')],
        events=[(12, 'AINE o tiazida'), (15, 'suspensión y litemia urgente', 14)],
        lanes=[dict(kind='curve', label='LITEMIA', sub='mEq/L, relativa', color=TEAL,
                    values=cv([(0, .35), (12, .35), (13, .55), (15, .82), (16, .45), (17, .12), (18, .2), (20, .35), (25, .35)], 26),
                    band=(.30, .40, '0,6–0,8 mEq/L'), band_left=True, notes=[(17, 'pico ≥ 1,5: tóxica')]),
               dict(kind='ribbon', label='FÁRMACOS', sub='', color=TEAL,
                    segs=[(0, 12, 'litio estable'), (12, 15, 'AINE', OCHRE), (15, 18, 'sin litio', (0.62, 0.66, 0.68)),
                          (18, 26, 'litio reajustado')]),
               dict(kind='marks', label='TOXICIDAD', sub='signos', color=(0.72, 0.20, 0.18), flags=tox,
                    notes=[(16, 'vómitos, temblor grosero, ataxia, confusión')])],
        ticks=('marks', 2, 'sem %d'), every=1, mult=True,
        gnote='G · escala de litemia relativa',
        left=('Interacciones y toxicidad (D01, N12)', [
            ('Fármacos (D01 · R1–R2)', 'tiazidas, IECA, ARA-II y AINE elevan la litemia; también la deshidratación.'),
            ('Toxicidad (N11, N12)', 'tóxica desde 1,5 mEq/L, con valores cercanos a los terapéuticos; por encima de 3, convulsiones y coma.'),
            ('Signos de alarma', 'vómitos, diarrea, temblor grosero, ataxia o confusión: suspender y medir con urgencia.'),
            ('Cinética (N12)', 'no se metaboliza; el túbulo proximal reabsorbe el 80 % de lo filtrado; semivida de 18 a 36 h.'),
            ('Riñón (N12)', 'evitar con aclaramiento < 30 mL/min; entre 30 y 89, dosis menores y titulación lenta.'),
        ]),
        right_tab=('Litemia objetivo según la fuente', [
            ('FDA (N12, 2022)', '0,8–1,2 en la manía o el episodio mixto; 0,8–1 en el mantenimiento.'),
            ('AEMPS (N11, 2024)', 'Plenur 0,5–1,2; mínima eficaz 0,5–0,8.'),
            ('NICE (N13, 2014)', '0,6–0,8 al empezar; 0,8–1 tras una recaída.'),
            ('ISBD/IGSLI', '0,6–0,8 en el mantenimiento, a unas 12 h (p. %d).' % p(297)),
            ('Muestra (N12)', 'a los 3 días, 12 h después de la última dosis, y tras cada cambio de dosis o de fármaco que interactúe.'),
        ]),
        cards=('Los umbrales de toxicidad, la cinética y los intervalos de litemia proceden de las fichas (N11, 2024; N12, 2022) y de NICE '
               '(N13, 2014); las interacciones, del dosier (D01).',
               'El momento de la interacción, la forma de la curva de litemia, la escala relativa y la duración de la toxicidad son '
               'esquemáticos.',
               'Una tiazida, un IECA o ARA-II, un AINE o la deshidratación elevan la litemia en un paciente estable (D01 '
               '· R1–R2). Ante signos de toxicidad se suspende el litio y se mide la litemia con urgencia (D01, N12); se '
               'repite a los 3 días de cada cambio (N12; pp. %d–%d).' % (p(308), p(310))),
    )
    return carta(n, S)


# ================================================================== CAP. 16 · resistencia
def curso27(n, part=None):
    y1 = ep('dep', 8) + gap(3) + ep('ele', 4, 'men') + gap(4) + ep('dep', 9) + gap(2) + ep('ele', 5, 'men') + gap(3) + ep('dep', 8) + gap(6)
    y2a = ep('dep', 7) + gap(2) + ep('ele', 4, 'men') + gap(3) + ep('dep', 8)
    post = flat('dep', 'sub', 4) + gap(10) + flat('ele', 'sub', 2) + gap(12)
    w = y1 + y2a + post
    assert len(w) == 104, len(w)
    ran = [1 if (76 <= i < 94) or i in (98, 102) else 0 for i in range(104)]
    S = dict(
        title='Curso 27 · Ciclación rápida y resistencia: de la combinación a la clozapina', right=CAP16,
        tag='E · P98 (2019), P99 (2015), P857 (2022), P858 (2015) | F · N27 (AEMPS, 2/2026), N28 (FDA, 6/2025) | H · clozapina | G · secuencia',
        sub='Resistencia: sin remisión sostenida de 8 semanas tras dos ensayos adecuados (P98); clozapina: 15 estudios con 1.044 pacientes (P99).',
        ptitle='Carta vital: 2 años, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL,
        phases=[(0, 20, 'Monoterapia'), (20, 48, 'Combinación'), (48, 76, 'Resistencia: segundo ensayo'), (76, 104, 'Clozapina')],
        events=[(48, 'ensayo 2'), (76, 'clozapina')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL,
                    segs=[(0, 20, 'monoterapia', (0.55, 0.72, 0.70)), (20, 48, 'combinación (ensayo 1)', (0.36, 0.60, 0.57)),
                          (48, 76, 'ensayo 2', (0.22, 0.48, 0.46)), (76, 104, 'clozapina')]),
               dict(kind='marks', label='NEUTRÓFILOS', sub='controles (AEMPS)', color=VIOL, flags=ran,
                    notes=[(52, 'AEMPS: semanal 18 semanas; después, mensual')])],
        gnote='G · ciclación rápida: cuatro o más episodios en 12 meses (p. %d)' % p(127),
        left=('Resistencia y ciclación (P98, P857, P858)', [
            ('Definición (P98, 2019)', 'sin remisión sostenida de 8 semanas consecutivas tras dos ensayos a dosis adecuadas (Delphi).'),
            ('Metaanálisis (P857, 2022)', '30 estudios y 16 fármacos: en la manía superan al placebo quetiapina, aripiprazol y olanzapina.'),
            ('Depresión (P857)', 'superan al placebo olanzapina con o sin fluoxetina, citalopram y venlafaxina, con un ensayo cada una.'),
            ('Lamotrigina (P857)', 'con más de cinco estudios, no superó al placebo en ningún polo.'),
            ('Antidepresivo (P858, 2015)', 'mantenerlo dio 3,14 frente a 1,17 episodios al año y un 28,8 % menos de tiempo en remisión.'),
        ]),
        right_tab=('Clozapina (P99, N27, N28)', [
            ('Revisión (P99, 2015)', '15 estudios, 1.044 pacientes; leucopenia 2 %, agranulocitosis 0,3 %, convulsiones 0,5 %.'),
            ('Ensayos', 'ninguno doble ciego con placebo en el TB: series abiertas y un aleatorizado abierto.'),
            ('Fichas (N27, N28)', 'ninguna incluye el trastorno bipolar.'),
            ('Neutrófilos, FDA (N28)', 'RAN basal ≥ 1.500/µL; semanal 6 meses, quincenal hasta el mes 12 y mensual después.'),
            ('Neutrófilos, AEMPS (N27)', 'semanal 18 semanas, mensual hasta la 52 y después cada 12 semanas.'),
        ]),
        cards=('La definición de resistencia (P98, 2019), las señales por fármaco (P857, 2022), el efecto del antidepresivo de '
               'mantenimiento (P858, 2015), la revisión de la clozapina (P99, 2015) y los calendarios de las fichas son datos publicados.',
               'La secuencia de los episodios, la duración de cada ensayo y la respuesta a la clozapina son ilustrativas; la clozapina '
               'en el TB se apoya solo en series y estudios abiertos.',
               'La resistencia es la falta de una remisión sostenida de 8 semanas tras dos ensayos adecuados (P98). '
               'Mantener el antidepresivo dio más episodios (P858), y CANMAT/ISBD pide suspenderlo en la ciclación '
               'rápida (P91). La clozapina tiene evidencia limitada (P99) y controles hematológicos obligatorios (N27, '
               'N28; pp. %d–%d).' % (p(347), p(349))),
    )
    return carta(n, S)


# ================================================================== cartas nuevas (v4.4): efectos por fase que no tenían carta
def curso28(n, part=None):
    w = flat('ele', 'men', 1) + flat('ele', 'may', 4) + flat('ele', 'men', 2) + flat('ele', 'sub', 2) + gap(33) + ep('dep', 10) + gap(9)
    assert len(w) == 61, len(w)
    alt = alt_from(w, 3, 14, flat('ele', 'may', 4) + flat('ele', 'men', 4) + flat('ele', 'sub', 3))
    S = dict(
        title='Curso 28 · Cariprazina: manía aguda sin prevención demostrada', right=CAP15,
        tag='E · P580 (2015), P581 (2015), P582 (2020), P583 (2024) | H · L14 (2015; p. %d) | G · secuencia ilustrativa' % p(264),
        sub='Manía: respuesta del 58,9 % frente al 44,1 %, con separación desde el día 4 (P581); mantenimiento: recaída del 17,9 % frente al 19,7 %.',
        ptitle='Carta vital: 61 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo en la fase aguda (ilustrativo)',
        phases=[(0, 3, 'Manía'), (3, 6, '3 sem'), (6, 22, 'Abierta · 16 semanas'),
                (22, 61, 'Doble ciego hasta 39 semanas: recaída sin diferencia con el placebo')],
        events=[(3, '')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL,
                    segs=[(3, 22, 'cariprazina 3–12 mg/d; después, 3 mg/d'), (22, 61, '3 o 1,5 mg/d frente a placebo', (0.36, 0.60, 0.57))]),
               dict(kind='curve', label='ACATISIA', sub='intensidad', color=OCHRE,
                    values=cv([(0, 0), (3, 0), (5, .7), (10, .4), (22, .18), (60, .12)], 61))],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · la recurrencia ilustra un mantenimiento sin superioridad',
        left=('Manía aguda (P580–P582)', [
            ('Fase II (P580, 2015)', '118 por brazo, 3 semanas, dosis media de 8,8 mg/d: YMRS −6,1 frente a placebo; respuesta 48 % frente a 25 %.'),
            ('Fase III (P581, 2015)', '158 frente a 154: separación desde el día 4; respuesta 58,9 % frente a 44,1 %; remisión 51,9 % frente a 34,9 %.'),
            ('Pinto 2020 (P582)', '7 ECA. Manía: DME −0,52 (−0,82 a −0,21); remisión OR 2,05 (1,61–2,61); respuesta OR 2,31 (1,35–3,95).'),
            ('Fountoulakis (L14, 2015)', 'grado A en la manía aguda, con efecto desde el día 4 (p. %d).' % p(264)),
            ('Abandonos (P580)', 'completaron el 63,6 % frente al 61,9 %; por efectos adversos, 14 % frente a 10 %.'),
        ]),
        right_tab=('Mantenimiento y tolerancia (P583, P580)', [
            ('Diseño (P583, 2024)', '896 tratados 16 semanas con 3 mg/d en abierto; 440 estables pasan a doble ciego hasta 39 semanas.'),
            ('Recaída', '3 mg 17,9 % (HR 0,89 [0,5–1,5]); 1,5 mg 16,8 % (HR 0,83 [0,5–1,4]); placebo 19,7 %.'),
            ('Lectura de los autores', 'parte del resultado se debe a una recaída del placebo inusualmente baja.'),
            ('Acatisia (P580)', '22 % frente a 6 %; extrapiramidales 16 % frente a 1 %; la glucosa en ayunas subió más.'),
            ('Abandonos (P583)', 'por efectos adversos, 7,5 % en la fase abierta y 1,6 % en la doble ciego.'),
        ]),
        cards=('La respuesta, la remisión y la separación desde el día 4 (P580, P581; 2015), el metaanálisis (P582, 2020), las recaídas '
               'del mantenimiento (P583, 2024) y la acatisia son datos publicados, con su fecha.',
               'La forma de la manía, la trayectoria con placebo, la recurrencia depresiva y la curva de acatisia son ilustrativas; la '
               'carta encadena en una persona ensayos que se hicieron en muestras distintas.',
               'El efecto antimaníaco es rápido y descansa en ensayos de tres semanas (P580, P581); la prevención no se '
               'demostró (P583), en parte, según los autores, por una recaída del placebo inusualmente baja. La acatisia '
               'es la señal constante (P580; pp. %d–%d).' % (p(353), p(354))),
    )
    return carta(n, S)


def curso29(n, part=None):
    w = flat('ele', 'men', 1) + flat('ele', 'may', 4) + flat('ele', 'men', 2) + flat('ele', 'sub', 2) + gap(40) + \
        flat('dep', 'sub', 3) + gap(52)
    assert len(w) == 104, len(w)
    alt = alt_from(w, 30, 104, g(gap(14) + ep('ele', 8) + gap(20) + ep('dep', 12) + gap(20)))
    S = dict(
        title='Curso 29 · Quetiapina: manía aguda y mantenimiento tras responder', right=CAP15,
        tag='E · P354 (2005), P355 (2005), P353 (2004), P358 (2008), P359 (2009), P362 (2011) | F · N17–N20 | G · secuencia ilustrativa',
        sub='Manía: respuesta del 53,3 % frente al 27,4 % el día 21 (P354). Tras responder, añadida: cualquier episodio, HR 0,28 y 0,32 (P358, P359).',
        ptitle='Carta vital: 2 años, una barra por semana (arriba, elevación; abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='paso a placebo tras responder: recurrencias (ilustrativo)',
        phases=[(0, 9, 'Manía'), (9, 104, 'Mantenimiento en quien respondió a la quetiapina (ensayos 126, 127 y 144)')],
        events=[(1, ''), (30, 'retirada (rama gris)')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL,
                    segs=[(1, 104, 'quetiapina 400–800 mg/d, sola o añadida a litio o valproato')]),
               func_lane(w)],
        gnote='G · síntoma depresivo subumbral aislado',
        left=('Manía aguda (P353–P355)', [
            ('Monoterapia (P354, 2005)', '302 pacientes: YMRS −14,6 frente a −6,7 el día 21; respuesta 53,3 % frente a 27,4 %; el litio, similar.'),
            ('Frente a haloperidol (P355)', 'YMRS −12,29 frente a −8,32; extrapiramidales 12,7 %, con haloperidol 59,6 % y con placebo 15,8 %.'),
            ('Añadida (P353, 2004)', '191 pacientes, 3 semanas: YMRS −13,76 frente a −9,93; respuesta 54,3 % frente a 32,6 %.'),
            ('Fountoulakis (L14, 2015)', 'grado A en la manía aguda, con efecto desde el día 4 (p. %d).' % p(264)),
            ('Dosis (N19, N20)', 'manía y mantenimiento, 400–800 mg/d; manía de 10 a 17 años, 400–600 mg/d.'),
        ]),
        right_tab=('Mantenimiento (P358, P359, P362)', [
            ('Ensayo 126 (P358, 2008)', 'añadida a litio o valproato: episodios 18,5 % frente a 49,0 %; HR 0,28 (manía 0,30; depresión 0,26).'),
            ('Ensayo 127 (P359, 2009)', '628 aleatorizados de 1953: 20,3 % frente a 52,1 %; HR 0,32 (manía 0,30; depresión 0,33).'),
            ('Ensayo 144 (P362, 2011)', '1.226 aleatorizados de 2.438: cualquier episodio, HR 0,29 con quetiapina y 0,46 con litio.'),
            ('Diseño enriquecido', 'solo se aleatorizó a quien ya había respondido a la quetiapina; no es una comparación neutral con el litio.'),
            ('Fichas (N17–N20)', 'FDA: mantenimiento solo añadida y sin el ensayo 144; AEMPS: prevención en quien respondió, con ese ensayo.'),
        ]),
        cards=('Las cifras de manía (P353–P355; 2004–2005), los tres ensayos de mantenimiento (P358, 2008; P359, 2009; P362, 2011) y '
               'las indicaciones de las fichas son datos publicados, con su fecha.',
               'La forma de la manía, el síntoma subumbral, la rama retirada a placebo y la curva de funcionamiento son ilustrativas.',
               'Tiene ensayos positivos en la manía (P353–P355), la depresión (P356) y el mantenimiento (P358, P359, '
               'P362). La prevención se demostró en quien ya había respondido en la fase aguda; ese diseño enriquecido '
               'no se extiende a quien empieza la quetiapina en eutimia (pp. %d–%d).' % (p(338), p(340))),
    )
    return carta(n, S)


def curso30(n, part=None):
    w = flat('ele', 'men', 1) + flat('ele', 'may', 9) + flat('ele', 'men', 7) + flat('ele', 'sub', 7) + gap(32)
    assert len(w) == 56, len(w)
    alt = alt_from(w, 6, 56, flat('ele', 'may', 15) + flat('ele', 'men', 14) + flat('ele', 'sub', 10) + [None] * 11)
    lev = cv([(0, 0), (3, 0), (6, .36), (9, .4), (55, .38)], 56)
    S = dict(
        title='Curso 30 · Valproato y litio en la manía aguda: respuesta a tres semanas', right=CAP15,
        tag='E · P734 (1991), P332 (1994), P735 (2006), P744 (2008), P736 (2002), P722 (2007) | E · P639, P94, P92, P333, P335 | G · secuencia',
        sub='Bowden 1994: mejoría ≥ 50 % a las 3 semanas en el 48 % con valproato, el 49 % con litio y el 25 % con placebo (P332).',
        ptitle='Carta vital: 8 semanas, una barra por día (arriba, elevación)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo: respuesta del 25 % (ilustrativo)',
        phases=[(0, 3, 'Ingreso'), (3, 24, 'Ensayo de 3 semanas'), (24, 56, 'Continuación')],
        events=[(3, '')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL, segs=[(3, 56, 'divalproato (o litio), con niveles')]),
               dict(kind='curve', label='VALPROEMIA', sub='relativa', color=VIOL, values=lev, band=(0.25, 0.55, '50–100 mg/L (P734)'),
                    notes=[(12, 'efecto 1–4 días tras alcanzar el intervalo (P734)')])],
        ticks=('marks', 7, 'día %d'), every=1, mult=True,
        thr=('hypo', 'mania'), up=(('sub', 'subsindrómica'), ('men', 'hipomanía'), ('may', 'manía')),
        gnote='G · la escala es diaria',
        left=('Ensayos con placebo (P734, P332, P735, P744)', [
            ('Pope 1991 (P734)', '36 pacientes resistentes o intolerantes al litio: YMRS −54 % (mediana) frente a −5 %.'),
            ('Bowden 1994 (P332)', '179 aleatorizados 2:1:2, 3 semanas: mejoría ≥ 50 % en el 48 % (valproato), el 49 % (litio) y el 25 %.'),
            ('Forma ER (P735, 2006)', '377 hospitalizados: respuesta del 48 % frente al 34 %, con separación desde el día 5.'),
            ('Manía leve (P744, 2008)', '521, leve o moderada: no separó del placebo a 3 semanas (la olanzapina sí); muchos, con niveles bajos.'),
            ('Placebo (P722, 2007)', '21 ensayos de manía (1991–2005): respuesta del 31,2 %, creciente con el año de publicación.'),
        ]),
        right_tab=('Comparaciones y después (P736, P639, P94, P92, P333, P335)', [
            ('Olanzapina (P736, 2002)', 'YMRS −10,4 frente a −13,4; remisión 34,1 % frente a 47,2 %; peso +0,9 frente a +2,5 kg.'),
            ('Añadido (P639, 2000)', '136 con neurolépticos: respuesta del 70 % frente al 46 %, con menos dosis de neuroléptico.'),
            ('≥ 60 años (P94, 2017)', 'GERI-BD, 224: el litio redujo más la YMRS en 9 semanas; respuesta 79 % frente a 73 %.'),
            ('Niños (P92, 2012)', 'TEAM, 279 sin tratamiento previo: respuesta 24,0 % con divalproato y 68,5 % con risperidona.'),
            ('Prevención (P333, P335)', '52 semanas sin diferencia en el objetivo principal (2000); BALANCE, litio frente a valproato: HR 0,71.'),
        ]),
        cards=('Las respuestas a tres semanas (P332, 1994; P735, 2006), el ensayo negativo en la manía leve (P744, 2008), el intervalo '
               'de niveles (P734, 1991) y la respuesta al placebo en 21 ensayos (P722, 2007) son datos publicados, con su fecha.',
               'La forma de la manía día a día, la trayectoria con placebo y la curva de valproemia son ilustrativas.',
               'Valproato y litio responden en tres semanas en la misma proporción (48 y 49 %%), y el placebo, en uno de '
               'cada cuatro (P332). El valproato falló en la manía leve (P744) y rindió menos que la risperidona en los '
               'niños (P92). CANMAT/ISBD pide cautela en mujeres en edad fértil por su teratogenia (P91; pp. %d–%d).' % (p(314), p(316))),
    )
    return carta(n, S)


def curso31(n, part=None):
    w = flat('dep', 'sub', 1) + flat('dep', 'men', 1) + flat('dep', 'may', 3) + flat('dep', 'may', 2) + flat('dep', 'men', 2) + \
        flat('dep', 'sub', 2) + gap(26) + ep('dep', 11) + gap(12)
    assert len(w) == 60, len(w)
    alt = alt_from(w, 3, 14, flat('dep', 'may', 5) + flat('dep', 'men', 4) + flat('dep', 'sub', 2))
    S = dict(
        title='Curso 31 · Lurasidona: depresión bipolar aguda, prevención no demostrada', right=CAP15,
        tag='E · P251 (2014), P648 (2014), P791 (2016), P796 (2017), P792 (2015), P801 (2023), P803 (2024), P802 (2023) | G · secuencia',
        sub='PREVAIL 2: MADRS −15,4 frente a −10,7 en 6 semanas (TE 0,51; P251); mantenimiento añadido: HR 0,71, sin significación (P796).',
        ptitle='Carta vital: 60 semanas, una barra por semana (abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo en la fase aguda (ilustrativo)',
        phases=[(0, 3, 'Basal'), (3, 9, 'Aguda · 6 sem'), (9, 37, 'Mantenimiento añadido · 28 semanas'), (37, 60, 'Recurrencia')],
        events=[(3, '')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL,
                    segs=[(3, 9, 'lurasidona 20–60 mg/d'), (9, 60, 'lurasidona con litio o valproato', (0.36, 0.60, 0.57))]),
               func_lane(w)],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · la recurrencia ilustra una prevención no demostrada',
        left=('Depresión aguda (P251, P648, P791, P803)', [
            ('PREVAIL 2 (P251, 2014)', 'monoterapia, 505: MADRS −15,4 con 20–60 y con 80–120 mg frente a −10,7 (TE 0,51 en ambos).'),
            ('Añadida (P648, 2014)', '348 con litio o valproato: MADRS −17,1 frente a −13,5 (TE 0,34).'),
            ('Segundo añadido (P791)', '356: −11,8 frente a −10,4 en la semana 6 (p = 0,176); separa solo en las semanas 2–5.'),
            ('Dosis (P803, 2024)', '5 ECA y 2032 pacientes: el óptimo está en 40–60 mg (DME −0,60 a 50 mg).'),
            ('Ciclación rápida (P801)', 'tamaños del efecto de 0,04 y 0,02, frente a 0,47 y 0,41 sin ciclación rápida (2023).'),
        ]),
        right_tab=('Mantenimiento, subgrupos y metabolismo', [
            ('Mantenimiento (P796, 2017)', 'añadida a litio o valproato, 496, 28 semanas: HR 0,71, sin significación.'),
            ('Tras depresión índice', 'HR 0,57 (p = 0,039) en ese subgrupo del mismo ensayo (P796).'),
            ('Mixtos, post hoc (P792)', 'el 56 % de PREVAIL 2 tenía YMRS ≥ 4: −15,7 frente a −10,9 (TE 0,48; 2015).'),
            ('Metabolismo (P802, 2023)', 'síndrome metabólico nuevo: 13,9 % frente a 15,3 % en monoterapia a 6 semanas.'),
            ('Financiación (P85, P726)', 'casi todo el expediente, incluidas dos redes, lo diseñó y financió el fabricante.'),
        ]),
        cards=('Las diferencias en la MADRS (P251, P648; 2014), el ensayo añadido negativo (P791, 2016), el mantenimiento (P796, 2017), '
               'la curva dosis-respuesta (P803, 2024) y la ciclación rápida (P801, 2023) son datos publicados, con su fecha.',
               'La forma de los episodios, la trayectoria con placebo, la recurrencia y la curva de funcionamiento son ilustrativas.',
               'Respuesta depresiva aguda con 20–60 mg (P251) y poco efecto metabólico (P802). El mantenimiento no '
               'alcanzó su objetivo principal, aunque la señal fue mayor tras una depresión índice (P796). En la '
               'ciclación rápida la ventaja desaparece (P801; pp. %d–%d).' % (p(323), p(325))),
    )
    return carta(n, S)


def curso32(n, part=None):
    w = flat('dep', 'sub', 1) + flat('dep', 'men', 1) + flat('dep', 'may', 2) + flat('dep', 'may', 2) + flat('dep', 'men', 2) + \
        flat('dep', 'sub', 2) + gap(16)
    assert len(w) == 26, len(w)
    alt = alt_from(w, 2, 14, flat('dep', 'may', 5) + flat('dep', 'men', 4) + flat('dep', 'sub', 3))
    mx = [1 if i < 6 else 0 for i in range(26)]
    S = dict(
        title='Curso 32 · Lumateperona: depresión bipolar I y II en seis semanas', right=CAP15,
        tag='E · P266 (2021), P889 (2023), P891 (2025) | E · P890 (post hoc, 2023) | F · N75 (FDA, 2021) | G · secuencia ilustrativa',
        sub='Con 42 mg/d, MADRS −4,6 frente a placebo en monoterapia (P266) y −2,4 añadida a litio o valproato (P889), en el TB I y en el TB II.',
        ptitle='Carta vital: 26 semanas, una barra por semana (abajo, depresión)',
        weeks=w, accent=TEAL, ghost=alt, ghost_lab='placebo: mejora 12,1 puntos sin eutimizante (N75)',
        phases=[(0, 2, 'Basal'), (2, 8, 'Aguda · 6 semanas'), (8, 26, 'Continuación: sin ensayos de prevención en el atlas')],
        events=[(2, '42 mg/d')],
        lanes=[dict(kind='marks', label='RASGOS MIXTOS', sub='YMRS 4–12', color=MIXC, flags=mx,
                    notes=[(7, 'con o sin ellos, −4,4 y −4,2 (P890)')]),
               func_lane(w)],
        ticks=('marks', 2, 'sem %d'), every=2, mult=True,
        gnote='G · la continuación no está calibrada',
        left=('Ensayos (P266, P889, P890, P891)', [
            ('Monoterapia (P266, 2021)', '42 mg, 6 semanas, 188 por grupo: −4,6 (IC 95 % −6,3 a −2,8); TE −0,56; separó en TB I y TB II.'),
            ('Añadida (P889, 2023)', '42 mg: −2,4 (−4,4 a −0,4; p = 0,02); 28 mg: −1,7 (p = 0,10), no significativa.'),
            ('Mixtos, post hoc (P890)', 'en la monoterapia, −4,4 con rasgos mixtos (41,5 %) y −4,2 sin ellos.'),
            ('Mixtos, ECA (P891, 2025)', '385 con depresión mixta; subgrupo bipolar (200): −5,7 (−8,29 a −3,05), sin manía emergente.'),
            ('Placebo (N75)', 'mejoró 14,5 puntos con eutimizante y 12,1 sin él: la adición reduce la diferencia a la mitad.'),
        ]),
        right_tab=('Ficha y lugar (N75)', [
            ('FDA (N75)', 'aprobada el 17-dic-2021: depresión del TB I o del TB II en adultos, sola o con litio o valproato.'),
            ('Población', 'de 18 a 75 años; en la monoterapia, mediana de 45 años y 58 % de mujeres.'),
            ('Seguridad', 'somnolencia, mareo y náuseas; poco extrapiramidalismo y pocos cambios metabólicos o de prolactina.'),
            ('Frente a cariprazina', 'la cariprazina solo tiene ensayos positivos en el TB I; su ensayo con TB II fracasó (p. %d).' % p(354)),
            ('Prevención', 'no constan ensayos de mantenimiento en las fuentes del atlas.'),
        ]),
        cards=('Las diferencias en la MADRS (P266, 2021; P889, 2023), el análisis de los rasgos mixtos (P890, 2023), el ensayo de '
               'depresión mixta (P891, 2025) y la ficha (N75, 2021) son datos publicados, con su fecha.',
               'La forma del episodio, la trayectoria con placebo, la duración de los rasgos mixtos y la continuación son ilustrativas.',
               'La ficha de la FDA nombra la depresión del TB I y la del TB II (N75). Con 42 mg el efecto se mantiene '
               'con o sin rasgos mixtos (P890); la dosis de 28 mg no separó (P889) y no hay datos de prevención (p. %d).' % (p(355))),
    )
    return carta(n, S)


def curso33(n, part=None):
    w = flat('dep', 'men', 1) + flat('dep', 'may', 19) + flat('dep', 'may', 2) + flat('dep', 'men', 2) + flat('dep', 'sub', 8) + \
        gap(8) + flat('dep', 'sub', 4) + gap(16)
    assert len(w) == 60, len(w)
    alt = alt_from(w, 18, 40, flat('dep', 'may', 6) + flat('dep', 'men', 8) + flat('dep', 'sub', 8))
    S = dict(
        title='Curso 33 · TEC en la depresión bipolar resistente', right=CAP16,
        tag='E · P870 (2015), P871, P872 (ECA noruego) | E · P873 (2019), P876 (2021), P877 (2021) | H · P874 (2019) | F · P98 | G · secuencia',
        sub='ECA noruego (P870): respuesta del 73,9 % con TEC frente al 35,0 % con fármacos; remisión del 34,8 % frente al 30,0 %.',
        ptitle='Carta vital: 60 semanas, una barra por semana (abajo, depresión)',
        weeks=w, accent=OCHRE, ghost=alt, ghost_lab='fármacos guiados por algoritmo (ilustrativo)',
        phases=[(0, 16, 'Dos ensayos adecuados sin remisión'), (18, 24, 'TEC · 6 sem'),
                (24, 60, 'Mantenimiento farmacológico: respuesta sin remisión plena')],
        events=[(18, 'TEC')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=OCHRE,
                    segs=[(0, 8, 'ensayo 1', (0.80, 0.68, 0.45)), (8, 16, 'ensayo 2', (0.72, 0.58, 0.32)),
                          (18, 24, 'TEC 3/sem'), (24, 60, 'fármacos guiados por algoritmo', (0.36, 0.60, 0.57))]),
               dict(kind='curve', label='MEMORIA AUTOB.', sub='consistencia', color=VIOL,
                    values=cv([(0, .42), (18, .42), (24, .24), (44, .28), (59, .3)], 60),
                    notes=[(25, 'AMI-SF 72,9 % frente a 80,8 % (p = 0,025; P872)')])],
        ticks=('marks', 4, 'sem %d'), every=2, mult=True,
        gnote='G · resistencia según P98 (p. %d)' % p(397),
        left=('Ensayo noruego (P870–P872)', [
            ('Diseño (P870, 2015)', '73 ingresados con depresión bipolar resistente en 7 unidades: TEC frente a fármacos por algoritmo, 6 semanas.'),
            ('TEC', 'tres sesiones semanales hasta seis semanas, electrodos unilaterales derechos y pulso breve.'),
            ('Depresión (P870)', 'MADRS 6,6 puntos más baja con TEC (IC 95 % 2,5–10,6); respuesta 73,9 % frente a 35,0 %.'),
            ('Cognición (P871)', 'MCCB sin diferencias tras el tratamiento; a los 6 meses mejoró 4,1 puntos en ambos grupos.'),
            ('Memoria (P872)', 'AMI-SF 72,9 % frente a 80,8 % (p = 0,025); a los 6 meses, 64,3 % frente a 72,3 % (p = 0,085).'),
        ]),
        right_tab=('Revisiones y límites (P873, P876, P877, P874)', [
            ('TB frente a TDM (P873)', '19 artículos: respuesta 77,1 % frente a 74,2 %; remisión 52,3 % en ambas; menos sesiones en el TB.'),
            ('Manía (P876, 2021)', '12 ECA, 863 pacientes: TEC más fármacos, DME −3,50; más deterioro de memoria; heterogeneidad alta.'),
            ('Viraje (P877, 2021)', 'hipomanía o manía emergente con TEC: 12 artículos con 17 pacientes; sin conclusiones firmes.'),
            ('Crítica (P874, 2019)', 'las limitaciones del metaanálisis de P873 no sostienen la llamada a usar más la TEC.'),
            ('Resistencia (P98, 2019)', 'sin remisión sostenida de 8 semanas tras dos ensayos adecuados; antes, revisar la pseudorresistencia.'),
        ]),
        cards=('La respuesta, la remisión y la memoria autobiográfica del ensayo noruego (P870–P872, 2015–2018), las revisiones de '
               'depresión y de manía (P873, 2019; P876, 2021) y la definición de resistencia (P98, 2019) son datos publicados.',
               'La duración de cada ensayo farmacológico, la forma del episodio, la rama farmacológica y la curva de memoria son '
               'ilustrativas.',
               'La TEC duplicó la respuesta, pero no la remisión, en seis semanas (P870). La memoria autobiográfica '
               'quedó por debajo de la del grupo con fármacos al terminar (P872) y la cognición general no difirió '
               '(P871; p. %d).' % (p(402))),
    )
    return carta(n, S)


def curso34(n, part=None):
    w = flat('dep', 'may', 14) + flat('dep', 'men', 1) + flat('dep', 'sub', 6) + flat('dep', 'men', 6) + flat('dep', 'may', 15)
    assert len(w) == 42, len(w)
    alt = alt_from(w, 14, 27, flat('dep', 'may', 13))
    inf = [1 if i == 14 else 0 for i in range(42)]
    S = dict(
        title='Curso 34 · Ketamina intravenosa añadida en la depresión bipolar', right=CAP16,
        tag='E · P868 (revisión sistemática, 2023), P869 (vía oral, 2023) | I · estado asignado por el atlas | G · secuencia esquemática',
        sub='Ocho estudios con 235 pacientes: respuesta del 48 % con ketamina intravenosa añadida al eutimizante frente al 5 % con placebo.',
        ptitle='Carta vital: 6 semanas, una barra por día (abajo, depresión)',
        weeks=w, accent=OCHRE, ghost=alt, ghost_lab='placebo: respuesta del 5 % (ilustrativo)',
        phases=[(0, 14, 'Depresión con eutimizante de base'), (14, 21, 'Respuesta'), (21, 42, 'Duración del efecto: sin datos')],
        events=[(14, 'infusión')],
        lanes=[dict(kind='ribbon', label='TRATAMIENTO', sub='', color=TEAL, segs=[(0, 42, 'eutimizante de base, sin cambios')]),
               dict(kind='marks', label='INFUSIÓN', sub='0,5–0,75 mg/kg', color=OCHRE, flags=inf,
                    notes=[(15, 'disociación significativa a los 40 minutos en algunos ensayos (P868)')])],
        ticks=('marks', 7, 'día %d'), every=1, mult=True, thr=('hypo', 'dep'),
        gnote='G · el regreso de los síntomas es esquemático',
        left=('Revisión de 2023 (P868)', [
            ('Muestra', '8 estudios y 235 pacientes (edad media 45,6 años): ECA, abiertos y revisiones de historias.'),
            ('Dosis', 'intravenosa de 0,5–0,75 mg/kg, siempre añadida a un eutimizante; esketamina de 28–84 mg.'),
            ('Respuesta', '48 % frente a 5 % con placebo; media de los ensayos, 63 %; práctica real, 30 %.'),
            ('Ideación suicida', 'se redujo en algunos estudios, no siempre con significación estadística.'),
            ('Viraje', '6 participantes (2 %; 5 con ketamina), todos con eutimizante de base.'),
        ]),
        right_tab=('Límites y otras vías (P868, P869)', [
            ('Lo que falta (P868)', 'ensayos aleatorizados de infusiones repetidas y de mantenimiento.'),
            ('Ensayo y práctica', 'la respuesta cae del 63 % al 30 %: los ensayos seleccionan pacientes de mejor pronóstico (I).'),
            ('Sin eutimizante', 'la revisión no permite saber qué ocurre con el viraje (I).'),
            ('Vía oral (P869, 2023)', '22 estudios (4 ECA), 2.336 pacientes unipolares y bipolares mezclados; ECA con alto riesgo de sesgo.'),
            ('Esketamina', 'solo datos de práctica real (p. %d).' % p(403)),
        ]),
        cards=('La respuesta con ketamina y con placebo, la diferencia entre ensayos y práctica real, el viraje, la disociación y la '
               'dosis son datos de la revisión de 2023 (P868); la vía oral, de P869 (2023).',
               'La respuesta en el día siguiente a la infusión, su duración y el regreso de los síntomas son esquemáticos: la revisión '
               'no da la duración del efecto.',
               'Evidencia preliminar y siempre con eutimizante de base (P868). La respuesta de la práctica real es la '
               'mitad que la de los ensayos; faltan infusiones repetidas y mantenimiento. Hubo viraje en el 2 %% de los '
               'participantes (P868; p. %d).' % (p(401))),
    )
    return carta(n, S)


# ================================================================== índice en miniatura del cap. 15 (cursos 17–26)
MINI = [(17, 'Litio · mantenimiento', 277, 'RR maníaco 0,52; depresivo 0,78'),
        (18, 'Lamotrigina · titulación', 278, 'depresión al año 43 % frente a 55 %'),
        (19, 'Quetiapina · depresión', 386, 'BOLDER I 57,6 % frente a 36,1 %'),
        (20, 'Litio · depresión aguda', 387, 'MADRS −13,60 frente a −11,81 (p = 0,123)'),
        (21, 'Aripiprazol · manía', 388, 'HR maníaco 0,35; depresivo 0,81'),
        (22, 'Olanzapina-fluoxetina', 389, 'respuesta 56,1 % frente a 30,4 %'),
        (23, 'Cariprazina · depresión', 390, 'MADRS −4,0 con 1,5 mg; HR 0,89 al mantener'),
        (24, 'Risperidona inyectable', 391, 'elevación p < 0,001; depresión p = 0,805'),
        (25, 'Carbamazepina · autoinducción', 392, 'semivida de ≈36 h a 16–24 h'),
        (26, 'Litio · interacción', 393, 'tóxica desde 1,5 mEq/L'),
        (28, 'Cariprazina · manía', 'nc28', 'respuesta 58,9 % frente a 44,1 %'),
        (29, 'Quetiapina · manía', 'nc29', 'respuesta 53,3 % frente a 27,4 %'),
        (30, 'Valproato y litio · manía', 'nc30', '48 % valproato, 49 % litio, 25 % placebo'),
        (31, 'Lurasidona · depresión', 'nc31', 'MADRS −15,4 frente a −10,7'),
        (32, 'Lumateperona · depresión', 'nc32', 'MADRS −4,6 con 42 mg')]


def _spec(fn):
    global CAPTURE
    CAPTURE = []
    try:
        fn(0, None)
        return CAPTURE[0]
    finally:
        CAPTURE = None


def curindex(n, part=None):
    from layout31 import note
    it = new_page('Láminas de curso farmacológico: índice en miniatura', 'CAP. 15 · LÁMINAS · ÍNDICE',
                  'G · miniaturas de las cartas vitales 17–26 y 28–32 (barras semanales: elevación arriba, depresión abajo) | E · dato clave de cada lámina', n)
    subtitle(it, 'Quince cursos ilustrativos que traducen a la geometría del atlas el efecto por fase y por polo, la exposición y la seguridad.')
    cw, ch = 212.0, 184.0
    for i, (k, lab, cur, key) in enumerate(MINI):
        S = _spec(globals()['curso%02d' % k])
        col, row = i % 5, i // 5
        x0 = 50 + col * (cw + 6.5)
        t0 = 128 + row * (ch + 8)
        it.append(rect_top(x0, t0, x0 + cw, t0 + ch, 8, fill=WHITE, stroke=LINE, lw=1.0))
        it.append(rect_top(x0, t0, x0 + cw, t0 + 5, 3, fill=NAVY))
        it.append(text(x0 + 12, t0 + 26, 'Curso %d' % k, 'Roboto-Bold', 12, NAVY))
        import pages46 as P46
        pg = 'p. %d' % (P46.PG(cur) if isinstance(cur, str) else p(cur))   # cadena: lámina por nombre
        it.append(text(x0 + cw - 12 - sw(pg, 'Roboto-Medium', 9.5), t0 + 26, pg, 'Roboto-Medium', 9.5, TEAL))
        it.append(text(x0 + 12, t0 + 42, lab, 'Roboto-Medium', 10, INK))
        gx0, gx1, gt, gb = x0 + 12, x0 + cw - 12, t0 + 48, t0 + 140
        it.append(rect_top(gx0, gt, gx1, gb, 3, fill=(0.98, 0.97, 0.95), stroke=LINE, lw=0.6))
        weeks = S['weeks']
        nw = len(weeks)
        mid = (gt + gb) / 2.0
        kk = (gb - gt - 16) / 2.0 / P100.LV['may']
        LV = {q: v * kk for q, v in P100.LV.items()}
        step = (gx1 - gx0 - 8) / float(nw)
        xa0 = gx0 + 4
        it.append(line_top(xa0, mid - LV['sub'], gx1 - 4, mid - LV['sub'], stroke=ELEC, lw=0.6, dash=([3, 2], 0)))
        it.append(line_top(xa0, mid + LV['men'], gx1 - 4, mid + LV['men'], stroke=DEPC, lw=0.6, dash=([3, 2], 0)))
        for j, (pol, sv, tag) in enumerate(weeks):
            if pol == 'asx' or sv is None:
                continue
            a, b = xa0 + j * step, xa0 + (j + 1) * step + 0.05
            h = LV[sv]
            if pol in ('dep', 'depx'):
                _bar(it, a, b, mid, h, False, DEPL if sv == 'sub' else DEPC)
            elif pol in ('ele', 'elex'):
                _bar(it, a, b, mid, h, True, ELEL if sv == 'sub' else ELEC)
            else:
                _bar(it, a, b, mid, h, True, MIXC)
                _bar(it, a, b, mid, min(h, LV['men']), False, MIXC)
        if S.get('ghost'):
            ghost(it, xa0, step, mid, S['ghost'], kk, S.get('ghost_col', GHOST))
        it.append(line_top(xa0, mid, gx1 - 4, mid, stroke=INK, lw=0.8))
        for ev in S.get('events', ()):
            xm = xa0 + ev[0] * step
            it.append(line_top(xm, gt + 3, xm, gb - 3, stroke=INK, lw=0.8, dash=([2, 2], 0)))
        if k == 26:   # sin síntomas afectivos: la toxicidad se lee en la litemia
            vals = S['lanes'][0]['values']
            ops = [('m' if j == 0 else 'l', xa0 + (j + 0.5) * step, Y(gb - 10 - v * (gb - gt - 30))) for j, v in enumerate(vals)]
            it.append(path(ops, stroke=TEAL, lw=1.6))
            it.append(text(xa0 + 6, gt + 14, 'eutimia; litemia relativa en turquesa', 'Roboto-Regular', 8.2, GRAY))
        from build_v3 import wrap
        for m, ln in enumerate(wrap(key, 'Roboto-Regular', 9.5, cw - 24)[:2]):
            it.append(text(x0 + 12, t0 + 156 + 13 * m, ln, 'Roboto-Regular', 9.5, GRAY))
    note(it, 50, 128 + 3 * (ch + 8) + 2, 1141, 'I · Cómo leer las miniaturas', [
        'Cada miniatura reproduce la carta vital de su lámina: barras semanales hacia arriba (elevación) y hacia abajo (depresión), '
        'umbrales discontinuos, trayectoria alternativa en gris e intervención (línea vertical). Son viñetas, no pacientes ni '
        'promedios: ilustran una cifra fechada y sus límites.'], kind='info', where='curindex')
    return it


# ================================================================== integración en el atlas
P100.TITLES.update({
    ('C', False): 'Curso 04a · Ciclotimia sin fases mixtas', ('C', True): 'Curso 04b · Ciclotimia con fases mixtas',
    ('II', False): 'Curso 05a · Bipolar II sin fases mixtas', ('II', True): 'Curso 05b · Bipolar II con fases mixtas',
    ('I', False): 'Curso 06a · Bipolar I sin fases mixtas', ('I', True): 'Curso 06b · Bipolar I con fases mixtas'})


def _parted(items, part):
    """Cabecera derecha con la parte de la lámina sustituida: el montaje la convierte después en «CAP. N»."""
    hs = [x for x in items if x['k'] == 'text' and abs(x['y'] - 810.0) < 0.6 and x['font'] == 'Roboto-Medium'
          and x['text'].startswith('CAP. ')]
    assert len(hs) == 1, [x['text'] for x in hs]
    rest = hs[0]['text'].split(' · ', 1)[1]
    hs[0]['text'] = 'PARTE %s  ·  %s' % (part, rest)
    hs[0]['x'] = 1143 - sw(hs[0]['text'], 'Roboto-Medium', 10)
    return items


def _swap(fn):
    def hook(items, n):
        old = [x['text'] for x in items if x['k'] == 'text' and abs(x['y'] - 810.0) < 0.6 and x['font'] == 'Roboto-Medium'
               and x['text'].startswith('PARTE ')]
        assert len(old) == 1, (n, old)
        part = old[0].split()[1]
        items[:] = _parted(fn(n, None), part)
    return hook


def cyc_mx(n, part):
    return _parted(P100.cycm(n, part), part)


def bp2_mx(n, part):
    return _parted(P100.bp2m(n, part), part)


def bp1_mx(n, part):
    return _parted(P100.bp1m(n, part), part)


OLD = {'Curso 01 · Episodio depresivo único': curso01, 'Curso 02 · Depresión recurrente': curso02,
       'Curso 03 · Depresión persistente': curso03, 'Curso 04 · Ciclotimia DSM': P100.cyc, 'Curso 05 · Bipolar II': P100.bp2,
       'Curso 06 · Bipolar I': P100.bp1, 'Curso 07 · Ciclación rápida': curso07, 'Curso 08 · Mixticidad predominante': curso08,
       'Curso 09 · Dimensión psicótica episódica': curso09, 'Curso 10 · Pródromo y recaída maníaca': curso10,
       'Curso 11 · Exposición, síntomas y reevaluación': curso11, 'Curso 12 · Reclasificación tras hipomanía observada': curso12,
       'Curso 13 · Activación asociada al tratamiento': curso13, 'Curso 14 · Periparto': curso14,
       'Curso 15 · Inicio en la adolescencia: manía mixta y ciclación': curso15,
       'Curso 16 · Manía de inicio tardío tratada con litio': curso16,
       'Curso 17 · Mantenimiento con litio: antes y después': curso17,
       'Curso 18 · Lamotrigina: titulación y prevención depresiva': curso18,
       'Curso 19 · Quetiapina: depresión aguda y continuación': curso19,
       'Curso 20 · Litio en depresión bipolar aguda: efecto incierto': curso20,
       'Curso 21 · Aripiprazol: manía aguda y mantenimiento antimaníaco': curso21,
       'Curso 22 · Olanzapina-fluoxetina en depresión bipolar I': curso22,
       'Curso 23 · Cariprazina: respuesta depresiva sin prevención demostrada': curso23,
       'Curso 24 · Risperidona de acción prolongada: prevención por polo': curso24,
       'Curso 25 · Carbamazepina: autoinducción y exposición': curso25,
       'Curso 26 · Litio e interacción: ascenso de la litemia': curso26,
       'Curso 27 · Ciclación rápida y resistencia: de la combinación a la clozapina': curso27,
       'Láminas de curso farmacológico: índice en miniatura': curindex}
SWAP = {t: _swap(f) for t, f in OLD.items()}

for _f in (cyc_mx, bp2_mx, bp1_mx):
    _f.nofix = True
# variante con fases mixtas tras cada lámina sin ellas (anclas: Curso 04, 05 y 06 en la numeración v3.15.1)
PLACE = [('6', 59, cyc_mx), ('6', 60, bp2_mx), ('6', 61, bp1_mx)]


def _native(fn, name):
    def w(n, part):
        return _parted(fn(n, part), part)
    w.__name__ = name
    w.nofix = True
    return w


nc28, nc29, nc30, nc31, nc32 = (_native(f, 'nc%d' % k) for f, k in ((curso28, 28), (curso29, 29), (curso30, 30), (curso31, 31), (curso32, 32)))
nc33, nc34 = _native(curso33, 'nc33'), _native(curso34, 'nc34')
# cartas nuevas: tras el Curso 26 (cap. 15) y tras el Curso 27 (cap. 16), en orden
PLACE += [('15', 157, nc28), ('15', 'nc28', nc29), ('15', 'nc29', nc30), ('15', 'nc30', nc31), ('15', 'nc31', nc32),
          ('16', 160, nc33), ('16', 'nc33', nc34)]

# orden del compendio aparte: títulos de las láminas finales
COMPENDIO = ['Curso 01 · Episodio depresivo único', 'Curso 02 · Depresión recurrente', 'Curso 03 · Depresión persistente',
             'Curso 04a · Ciclotimia sin fases mixtas', 'Curso 04b · Ciclotimia con fases mixtas',
             'Curso 05a · Bipolar II sin fases mixtas', 'Curso 05b · Bipolar II con fases mixtas',
             'Curso 06a · Bipolar I sin fases mixtas', 'Curso 06b · Bipolar I con fases mixtas'] + \
            [t for t in OLD if t[:9] in ['Curso %02d ' % k for k in range(7, 27)]] + \
            ['Curso 28 · Cariprazina: manía aguda sin prevención demostrada',
             'Curso 29 · Quetiapina: manía aguda y mantenimiento tras responder',
             'Curso 30 · Valproato y litio en la manía aguda: respuesta a tres semanas',
             'Curso 31 · Lurasidona: depresión bipolar aguda, prevención no demostrada',
             'Curso 32 · Lumateperona: depresión bipolar I y II en seis semanas',
             'Curso 27 · Ciclación rápida y resistencia: de la combinación a la clozapina',
             'Curso 33 · TEC en la depresión bipolar resistente',
             'Curso 34 · Ketamina intravenosa añadida en la depresión bipolar']
