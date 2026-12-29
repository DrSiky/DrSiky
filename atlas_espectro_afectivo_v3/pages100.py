"""Atlas · cursos longitudinales rediseñados (prototipo): bipolar I, bipolar II y ciclotimia, cada uno sin y con fases mixtas.

Cada carta vital dibuja semanas (520 en los tipos I y II, 156 en la ciclotimia). En los tipos I y II el número de semanas de cada polo
y de cada nivel de gravedad reproduce P01 (tablas 3 y 4); el reparto conjunto polo × gravedad, el orden de los episodios y su forma son
esquemáticos (G). En la ciclotimia solo se calibran las reglas formales (N6): síntomas por debajo del umbral, al menos la mitad del
tiempo, ningún intervalo libre de más de dos meses y dos años de duración. Las cifras de los recuadros proceden de láminas del atlas
(pp. 25, 39, 41, 71, 76–82, 134–136, 138 y 167), con su clave y su fecha.
"""
from layout31 import new_page, card_row, sw, text, rect_top, line_top, PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL
from build_v3 import BLUE, RED, path, Y
from pages32 import panel, subtitle
from pages33 import ctext
from pages38 import num

PG = None
from curkeys101 import KEY
TITLES = {}   # (tipo, mixto) → título definitivo en el atlas


def _p(cur):
    """Número de página final de una lámina citada por su número en la v4.2."""
    return PG(KEY[cur]) if PG else cur

DEPC = (0.20, 0.46, 0.65)       # depresión
DEPL = (0.62, 0.76, 0.86)
ELEC = (0.72, 0.38, 0.28)       # elevación
ELEL = (0.90, 0.70, 0.62)
MIXC = (0.47, 0.37, 0.56)       # mixto o ciclado
MIXL = (0.78, 0.71, 0.84)
EUTC = (0.86, 0.88, 0.88)

# ------------------------------------------------------------------ datos fechados del atlas
# P01 (Judd y cols., 2003, NIMH, seguimiento semanal; tablas 3 y 4), % de semanas
P01 = {
    'I': dict(n=135, pol=dict(asx=53.4, dep=30.6, ele=9.8, mix=6.0), sev=dict(sub=14.1, men=20.1, may=12.3),
              changes=5.9, polch=3.5, ratio='3 a 1'),
    'II': dict(n=71, pol=dict(asx=44.2, dep=51.9, ele=1.4, mix=2.5), sev=dict(sub=16.2, men=27.0, may=12.6),
               changes=3.8, polch=1.5, ratio='37 a 1'),
}
# P178 (2003, diez años tras el episodio índice): medianas en semanas
P178 = {'I': dict(dep=12, man=6, mix=45, free=50, first_dep=60.7), 'II': dict(dep=13, man=None, mix=56, free=42, first_dep=63.4)}
P224 = {'I': 23.2, 'II': 35.8}   # rasgos mixtos DSM-5, corte transversal, 3.099 ambulatorios (Tondo 2018)

WEEKS = 520


# ------------------------------------------------------------------ reparto de semanas
def _round_keep(vals, total):
    fl = {k: int(v) for k, v in vals.items()}
    rest = total - sum(fl.values())
    for k in sorted(vals, key=lambda k: vals[k] - int(vals[k]), reverse=True)[:rest]:
        fl[k] += 1
    return fl


def allocate(kind, mixed):
    """Semanas por (polo, gravedad). Variante sin mixtos: P01 sin las semanas cicladas o mixtas, reescalado al 100 %."""
    d = P01[kind]
    pol = dict(d['pol'])
    sev = dict(d['sev'])
    if not mixed:
        m = pol.pop('mix')
        k = 100.0 / (100.0 - m)
        pol = {a: v * k for a, v in pol.items()}
        # la gravedad de las semanas mixtas (asignada a «mayor») se descuenta antes de reescalar
        sev['may'] = sev['may'] - m
        sev = {a: v * k for a, v in sev.items()}
    pw = _round_keep({a: v * WEEKS / 100.0 for a, v in pol.items()}, WEEKS)
    sym = WEEKS - pw['asx']
    sw_ = _round_keep({a: v * WEEKS / 100.0 for a, v in sev.items()}, sym)
    J = {}
    left = dict(sw_)
    if mixed:
        J[('mix', 'may')] = pw['mix']
        left['may'] -= pw['mix']
    # elevación: mayor primero (manía o hipomanía franca), luego menor y subsindrómica en proporción
    rem = {'dep': pw['dep'], 'ele': pw['ele']}
    tot = float(rem['dep'] + rem['ele'])
    for s in ('may', 'men', 'sub'):
        e = round(left[s] * rem['ele'] / tot) if s != 'sub' else None
        if kind == 'II' and s == 'may':
            e = 0
        if s == 'sub':
            e = pw['ele'] - J.get(('ele', 'may'), 0) - J.get(('ele', 'men'), 0)
        e = max(0, min(e, left[s]))
        J[('ele', s)] = e
        J[('dep', s)] = left[s] - e
    return pw, sw_, J


# ------------------------------------------------------------------ secuencia de episodios
# Cada plantilla: (polo, peso, perfil) · perfil 'ep' = episodio con núcleo mayor; 'res' = residuo subumbral; 'cyc' = ciclado/mixto
PLAN = {
    ('I', False): [('dep', 1.2, 'ep'), ('gap', 1.4), ('ele', 1.0, 'ep'), ('dep', 0.8, 'em', 3), ('gap', 1.0), ('dep', 0.4, 'res'),
                   ('gap', 0.9), ('ele', 0.8, 'em'), ('gap', 0.6), ('dep', 1.0, 'em', 3), ('gap', 1.2), ('ele', 0.6, 'ep'),
                   ('dep', 0.9, 'ep'), ('gap', 0.8), ('dep', 0.4, 'res'), ('gap', 0.8), ('ele', 0.6, 'em'), ('dep', 0.7, 'em', 3),
                   ('gap', 0.7)],
    ('I', True): [('dep', 1.2, 'ep'), ('gap', 1.4), ('ele', 1.0, 'ep'), ('dep', 0.8, 'em', 2), ('gap', 1.0), ('dep', 0.4, 'res'),
                  ('gap', 0.9), ('ele', 0.8, 'em'), ('gap', 0.6), ('dep', 1.0, 'em', 2), ('mix', 1.0, 'cyc'), ('dep', 0.5, 'em', 2),
                  ('gap', 1.2), ('ele', 0.6, 'ep'), ('dep', 0.9, 'ep'), ('gap', 0.8), ('dep', 0.4, 'res'), ('gap', 0.8),
                  ('ele', 0.6, 'em'), ('dep', 0.7, 'em', 2), ('gap', 0.7)],
    ('II', False): [('dep', 1.0, 'ep'), ('gap', 1.0), ('dep', 0.5, 'res'), ('gap', 0.6), ('ele', 0.5, 'em'), ('dep', 1.3, 'ep'),
                    ('gap', 0.9), ('dep', 0.6, 'res'), ('gap', 0.7), ('dep', 1.2, 'ep'), ('gap', 0.8), ('dep', 0.5, 'res'),
                    ('gap', 0.6), ('ele', 0.5, 'em'), ('dep', 1.4, 'ep'), ('gap', 0.8), ('dep', 0.6, 'res'), ('gap', 0.6)],
    ('II', True): [('dep', 1.0, 'ep'), ('gap', 1.0), ('dep', 0.5, 'res'), ('gap', 0.6), ('ele', 0.5, 'em'), ('dep', 1.3, 'ep'),
                   ('gap', 0.9), ('dep', 0.6, 'res'), ('gap', 0.7), ('dep', 1.2, 'ep'), ('mix', 1.0, 'cyc'), ('dep', 0.4, 'em'),
                   ('gap', 0.8), ('dep', 0.5, 'res'), ('gap', 0.6), ('ele', 0.5, 'em'), ('dep', 1.4, 'ep'), ('gap', 0.8),
                   ('dep', 0.6, 'res'), ('gap', 0.6)],
}


def _split(total, weights):
    s = float(sum(weights))
    return list(_round_keep({i: total * w / s for i, w in enumerate(weights)}, total).values())


def sequence(kind, mixed):
    """Lista de semanas: (polo, gravedad, índice de episodio o None)."""
    pw, sv, J = allocate(kind, mixed)
    plan = PLAN[(kind, mixed)]
    eps = [(i, p) for i, p in enumerate(plan) if p[0] != 'gap']
    gaps = [(i, p) for i, p in enumerate(plan) if p[0] == 'gap']
    content = {i: [] for i, _ in eps}
    # gravedad por polo: los residuos solo reciben semanas subsindrómicas
    for pol in ('dep', 'ele', 'mix'):
        mine = [(i, p) for i, p in eps if p[0] == pol]
        if not mine:
            continue
        for s in ('may', 'men', 'sub'):
            n = J.get((pol, s), 0)
            if not n:
                continue
            elig = [(i, p) for i, p in mine if (p[2] != 'res' or s == 'sub') and (s != 'may' or p[2] in ('ep', 'cyc'))]
            ws = [p[1] * (2.5 if (p[2] == 'res' and s == 'sub') else 1.0) for i, p in elig]
            for (i, p), k in zip(elig, _split(n, ws)):
                content[i] += [s] * k
    order = {'sub': 0, 'men': 1, 'may': 2}
    weeks = []
    gap_w = _split(pw['asx'], [p[1] for _, p in gaps])
    gi = 0
    epno = 0
    for i, p in enumerate(plan):
        if p[0] == 'gap':
            weeks += [('asx', None, None)] * gap_w[gi]
            gi += 1
            continue
        c = sorted(content[i], key=lambda s: order[s])
        # perfil simétrico: subida, núcleo, bajada
        up, down = [], []
        for k, s in enumerate(c):
            (up if k % 2 == 0 else down).append(s)
        prof = sorted(up, key=lambda s: order[s]) + sorted(down, key=lambda s: -order[s])
        if p[2] == 'cyc':
            prof = sorted(c, key=lambda s: order[s])
        elif p[2] == 'em' and len(p) > 3:
            # episodio fluctuante: la gravedad sube y baja dentro del episodio (cambios de estado de P01)
            subs = [x for x in c if x == 'sub']
            rest = [x for x in c if x != 'sub']
            k = p[3]
            prof, j = [], 0
            chunks = [rest[i::k] for i in range(k)]
            for i, ch in enumerate(chunks):
                if i and subs:
                    prof.append(subs.pop())
                prof += ch
            prof = subs[:len(subs) // 2] + prof + subs[len(subs) // 2:]
        weeks += [(p[0], s, epno) for s in prof]
        epno += 1
    assert len(weeks) == WEEKS, (kind, mixed, len(weeks))
    return weeks, pw, sv, J


def stats(weeks):
    ch = sum(1 for a, b in zip(weeks, weeks[1:]) if (a[0], a[1]) != (b[0], b[1]))
    return ch / 10.0


# ------------------------------------------------------------------ dibujo de la carta vital
LV = {'sub': 26.0, 'men': 54.0, 'may': 86.0}


def _bar(it, x0, x1, ctop, h, up, col):
    if up:
        it.append(rect_top(x0, ctop - h, x1, ctop, 0, fill=col))
    else:
        it.append(rect_top(x0, ctop, x1, ctop + h, 0, fill=col))


def lifechart(it, x0, x1, ctop, weeks, kind, mixed_caps=(), years=10, lab_elev=None):
    n = len(weeks)
    step = (x1 - x0) / float(n)
    # bandas de nivel y umbrales
    for s, lab in (('sub', 'subsindrómico'), ('men', 'menor'), ('may', 'mayor')):
        h = LV[s]
        it.append(line_top(x0, ctop - h, x1, ctop - h, stroke=LINE, lw=0.6))
        it.append(line_top(x0, ctop + h, x1, ctop + h, stroke=LINE, lw=0.6))
    up_labels = lab_elev or (('sub', 'subsindrómica'), ('men', 'hipomanía'), ('may', 'manía'))
    dn_labels = (('sub', 'subsindrómica'), ('men', 'depresión menor'), ('may', 'depresión mayor'))
    for s, lab in up_labels:
        lo = LV['men'] if s == 'may' else LV['sub'] if s == 'men' else 0
        it.append(text(x0 - 8 - sw(lab, 'Roboto-Regular', 8.6), ctop - lo - (LV[s] - lo) / 2 + 3, lab, 'Roboto-Regular', 8.6, ELEC))
    for s, lab in dn_labels:
        lo = LV['men'] if s == 'may' else LV['sub'] if s == 'men' else 0
        it.append(text(x0 - 8 - sw(lab, 'Roboto-Regular', 8.6), ctop + lo + (LV[s] - lo) / 2 + 3, lab, 'Roboto-Regular', 8.6, DEPC))
    it.append(text(x0 - 8 - sw('eutimia', 'Roboto-Medium', 8.6), ctop + 3, 'eutimia', 'Roboto-Medium', 8.6, GRAY))
    # umbral sindrómico: hipomanía (entre subsindrómica y menor) y episodio depresivo mayor (entre menor y mayor)
    thr_up = LV['sub'] if kind != 'I' else LV['men']
    it.append(line_top(x0, ctop - LV['sub'], x1, ctop - LV['sub'], stroke=ELEC, lw=0.9, dash=([4, 3], 0)))
    if kind == 'I':
        it.append(line_top(x0, ctop - LV['men'], x1, ctop - LV['men'], stroke=ELEC, lw=0.9, dash=([1.5, 2.5], 0)))
    it.append(line_top(x0, ctop + LV['men'], x1, ctop + LV['men'], stroke=DEPC, lw=0.9, dash=([4, 3], 0)))
    _ = thr_up
    for k, (pol, s, ep) in enumerate(weeks):
        a, b = x0 + k * step, x0 + (k + 1) * step + 0.05
        if pol == 'asx':
            continue
        h = LV[s]
        if pol == 'dep':
            _bar(it, a, b, ctop, h, False, DEPC if s == 'may' else DEPC if s == 'men' else DEPL)
            if ep in mixed_caps and s in ('men', 'may'):
                _bar(it, a, b, ctop, LV['sub'] * 0.8, True, MIXL)
        elif pol == 'ele':
            _bar(it, a, b, ctop, h, True, ELEC if s != 'sub' else ELEL)
            if ep in mixed_caps and s in ('men', 'may'):
                _bar(it, a, b, ctop, LV['sub'] * 0.8, False, MIXL)
        else:  # ciclado o mixto: ambos polos en la misma semana
            hh = h if (k % 3) else LV['men']
            _bar(it, a, b, ctop, hh, True, MIXC)
            _bar(it, a, b, ctop, LV['men'] if (k % 3) else h, False, MIXC)
    it.append(line_top(x0, ctop, x1, ctop, stroke=INK, lw=1.0))
    # años
    for y in range(years + 1):
        x = x0 + (x1 - x0) * y / years
        it.append(line_top(x, ctop + LV['may'] + 4, x, ctop + LV['may'] + 9, stroke=GRAY, lw=0.8))
        if y < years:
            ctext(it, x + (x1 - x0) / years / 2, ctop + LV['may'] + 19, 'año %d' % (y + 1) if years > 3 else 'año %d' % (y + 1),
                  'Roboto-Regular', 8.6, GRAY)
    return step


def ep_spans(weeks):
    spans = {}
    for k, (pol, s, ep) in enumerate(weeks):
        if ep is None:
            continue
        a, b, p = spans.get(ep, (k, k, pol))
        spans[ep] = (min(a, k), max(b, k), p)
    return spans


# ------------------------------------------------------------------ pliego tipo I / II
def _composition(it, x0, t0, x1, pw, sv, J, kind, mixed):
    tot = float(WEEKS)
    parts = [('asx', EUTC, 'sin síntomas'), ('dep', DEPC, 'depresión'), ('ele', ELEC, 'elevación')]
    if mixed:
        parts.append(('mix', MIXC, 'ciclado o mixto'))
    y = t0
    it.append(text(x0, y, 'Polo · semanas dibujadas (de 520) y %% %s (P01, tabla 4)' % ('publicado' if mixed else 'reescalado sin las mixtas'), 'Roboto-Medium', 9.4, INK))
    y += 8
    x = x0
    for k, col, lab in parts:
        w = (x1 - x0) * pw[k] / tot
        it.append(rect_top(x, y, x + max(w - 1.5, 0.8), y + 16, 2, fill=col))
        x += w
    y += 30
    x = x0
    cols = [x0, x0 + 128, x0 + 236, x0 + 344]
    pub = P01[kind]['pol']
    for j, (k, col, lab) in enumerate(parts):
        cx = cols[j] if j < len(cols) else cols[-1]
        it.append(rect_top(cx, y - 8, cx + 8, y, 1.5, fill=col))
        it.append(text(cx + 12, y, lab, 'Roboto-Regular', 8.8, INK))
        val = '%d sem · %s %%' % (pw[k], num(pub[k]))
        if not mixed:
            val = '%d sem · %s %%' % (pw[k], num(round(pw[k] * 100.0 / WEEKS, 1)))
        it.append(text(cx + 12, y + 12, val, 'Roboto-Medium', 8.8, GRAY))
    y += 34
    it.append(text(x0, y, 'Gravedad de las semanas sintomáticas (P01, tabla 3%s)' % ('' if mixed else '; reescalada'), 'Roboto-Medium', 9.4, INK))
    y += 8
    sym = float(sum(sv.values()))
    x = x0
    sc = [('sub', (0.80, 0.80, 0.80), 'subsindrómica'), ('men', (0.58, 0.60, 0.62), 'menor o hipomaníaca'),
          ('may', (0.30, 0.34, 0.38), 'mayor o maníaca')]
    for k, col, lab in sc:
        w = (x1 - x0) * sv[k] / tot
        it.append(rect_top(x, y, x + max(w - 1.5, 0.8), y + 12, 2, fill=col))
        x += w
    y += 26
    psev = P01[kind]['sev']
    for j, (k, col, lab) in enumerate(sc):
        cx = cols[j]
        it.append(rect_top(cx, y - 8, cx + 8, y, 1.5, fill=col))
        it.append(text(cx + 12, y, lab, 'Roboto-Regular', 8.8, INK))
        v = psev[k] if mixed else round(sv[k] * 100.0 / WEEKS, 1)
        it.append(text(cx + 12, y + 12, '%d sem · %s %%' % (sv[k], num(v)), 'Roboto-Medium', 8.8, GRAY))
    return y + 12


def bp_sheet(n, part, kind, mixed):
    weeks, pw, sv, J = sequence(kind, mixed)
    spans = ep_spans(weeks)
    caps = ()
    if mixed:
        # rasgos mixtos DSM-5 en la proporción de P224, en los episodios más tardíos (P503)
        cand = [e for e, (a, b, p) in sorted(spans.items()) if p in ('dep', 'ele') and any(w[1] in ('men', 'may') for w in weeks[a:b + 1])]
        k = max(1, round(len(cand) * P224[kind] / 100.0))
        caps = tuple(cand[-k:])
    name = 'bipolar I' if kind == 'I' else 'bipolar II'
    title = TITLES.get((kind, mixed), 'Curso del %s %s fases mixtas' % (name, 'con' if mixed else 'sin'))
    tag = ('E · P01 (tablas 3 y 4, 2003), P178 (2003), P61 (2006), P62 (2014)%s | F · N4, N6 | G · secuencia esquemática calibrada'
           % (', P224 (2018), P503 (2008), P179 (2012), P184 (2026)' if mixed else ''))
    it = new_page(title, 'CAP. 6 · CARTA VITAL', tag, n)
    if kind == 'I':
        sub = ('Diez años, semana a semana: la mitad del tiempo sin síntomas y, del resto, casi dos tercios en el polo depresivo y '
               'por debajo del umbral mayor.')
        if mixed:
            sub = ('Las mismas proporciones con las semanas cicladas o mixtas (6,0 %) y los episodios con rasgos mixtos DSM-5 '
                   '(en torno a uno de cada cuatro) en su sitio.')
    else:
        sub = ('Diez años, semana a semana: más de la mitad del tiempo deprimido y apenas una semana elevada por cada 37 '
               'deprimidas; la hipomanía casi no se ve.')
        if mixed:
            sub = ('Las mismas proporciones con las semanas cicladas o mixtas (2,5 %) y los episodios con rasgos mixtos DSM-5 '
                   '(algo más de uno de cada tres) en su sitio.')
    subtitle(it, sub)
    t0, t1 = 130.0, 438.0
    panel(it, 48, t0, 1143, t1, 'Carta vital: 520 semanas, una barra por semana (arriba, elevación; abajo, depresión)', accent=MIXC if mixed else NAVY)
    ctop = t0 + 152
    x0, x1 = 168.0, 1124.0
    step = lifechart(it, x0, x1, ctop, weeks, kind, caps,
                     lab_elev=(('sub', 'subsindrómica'), ('men', 'hipomanía'), ('may', 'manía')) if kind == 'I'
                     else (('sub', 'subsindrómica'), ('men', 'hipomanía'), ('may', '(manía: no)')))
    # marcas de episodios con rasgos mixtos
    for e in caps:
        a, b, p = spans[e]
        xm = x0 + (a + b + 1) / 2.0 * step
        it.append(text(xm - sw('cm', 'Roboto-Bold', 8.4) / 2, ctop - LV['may'] - 8, 'cm', 'Roboto-Bold', 8.4, MIXC))
    # leyenda de umbrales
    ly = t1 - 14
    it.append(line_top(68, ly - 3, 92, ly - 3, stroke=ELEC, lw=0.9, dash=([4, 3], 0)))
    lg = 'umbral de hipomanía' + (' ·' if kind == 'I' else '')
    it.append(text(97, ly, lg, 'Roboto-Regular', 8.6, GRAY))
    xx = 97 + sw(lg, 'Roboto-Regular', 8.6) + 8
    if kind == 'I':
        it.append(line_top(xx, ly - 3, xx + 24, ly - 3, stroke=ELEC, lw=0.9, dash=([1.5, 2.5], 0)))
        it.append(text(xx + 29, ly, 'umbral de manía', 'Roboto-Regular', 8.6, GRAY))
        xx += 29 + sw('umbral de manía', 'Roboto-Regular', 8.6) + 14
    it.append(line_top(xx, ly - 3, xx + 24, ly - 3, stroke=DEPC, lw=0.9, dash=([4, 3], 0)))
    it.append(text(xx + 29, ly, 'umbral de episodio depresivo mayor', 'Roboto-Regular', 8.6, GRAY))
    xx += 29 + sw('umbral de episodio depresivo mayor', 'Roboto-Regular', 8.6) + 14
    if mixed:
        it.append(rect_top(xx, ly - 9, xx + 10, ly, 1.5, fill=MIXC))
        it.append(text(xx + 14, ly, 'ciclado o mixto (ambos polos)', 'Roboto-Regular', 8.6, GRAY))
        xx += 14 + sw('ciclado o mixto (ambos polos)', 'Roboto-Regular', 8.6) + 12
        it.append(rect_top(xx, ly - 9, xx + 10, ly, 1.5, fill=MIXL))
        it.append(text(xx + 14, ly, 'polo contrario subumbral · cm: rasgos mixtos DSM-5', 'Roboto-Regular', 8.6, GRAY))
    drawn = stats(weeks)
    note_g = 'G · cambios de estado por año en la carta: %s (P01: %s).' % (num(round(drawn, 1)), num(P01[kind]['changes']))
    it.append(text(1124 - sw(note_g, 'Roboto-Regular', 8.6), ly, note_g, 'Roboto-Regular', 8.6, GRAY))

    # ---- fila media
    m0, m1 = 452.0, 628.0
    panel(it, 48, m0, 560, m1, 'Composición del tiempo', accent=NAVY)
    _composition(it, 66, m0 + 50, 542, pw, sv, J, kind, mixed)
    d178 = P178[kind]
    panel(it, 574, m0, 1143, m1, 'Lo mixto, en cifras fechadas' if mixed else 'Ritmo y polaridad del curso', accent=MIXC if mixed else TEAL)
    other = 'II' if kind == 'I' else 'I'
    if not mixed:
        rows = [
            ('Cambios por año (P01, 2003)', 'de estado %s (%s en el tipo %s); de polaridad %s'
             % (num(P01[kind]['changes']), num(P01[other]['changes']), other, num(P01[kind]['polch']))),
            ('Duración mediana (P178, 2003)', ('depresión mayor, %d semanas; manía, %d' % (d178['dep'], d178['man'])) if kind == 'I'
             else 'depresión mayor, %d semanas' % d178['dep']),
            ('Intervalo libre mediano (P178)', '%d semanas (%d en el tipo %s; p = 0,076)' % (d178['free'], P178[other]['free'], other)),
            ('Primer episodio de la vida', 'depresivo en el %s %% (P178)' % num(d178['first_dep'])),
            ('Polaridad predominante', 'maníaca, asociada al tipo I (P62, 2014)' if kind == 'I'
             else 'depresiva, asociada al tipo II y a los intentos (P62)'),
            ('Semanas deprimidas por elevada', '%s (P01); con registro diario, %s a 1 (P467, 2007)'
             % (P01[kind]['ratio'], '2,9' if kind == 'I' else '3,8')),
        ]
    else:
        rows = [
            ('Semanas cicladas o mixtas (P01)', '%s %% (%s %% en el tipo %s), publicado en 2003'
             % (num(P01[kind]['pol']['mix']), num(P01[other]['pol']['mix']), other)),
            ('Episodio ciclado o mixto (P178)', 'duración mediana de %d semanas (2003)' % d178['mix']),
            ('Rasgos mixtos DSM-5 (P224, 2018)', '%s %% en el bipolar %s ambulatorio (TDM, 16,8 %%)' % (num(P224[kind]), kind)),
            ('Síntomas maníacos en la depresión', '76,1 % de los episodios (P179); 2/3 en STEP-BD (P689)'),
            ('A lo largo del curso (P503, 2008)', 'mujeres: del 6,7 al 18,2 % según el n.º de episodio'),
            ('Origen y salida (P184, 2026)', '88,6 % entra desde la depresión y 88,6 % vuelve a ella'),
        ]
    yb = m0 + 52
    for lab, val in rows:
        it.append(text(592, yb, lab, 'Roboto-Medium', 9.4, INK))
        assert sw(val, 'Roboto-Regular', 9.2) < 1128 - 790, val
        it.append(text(790, yb, val, 'Roboto-Regular', 9.2, GRAY))
        yb += 21
    # ---- fila inferior: tres tarjetas
    if not mixed:
        calib = ('Las semanas de cada polo y de cada nivel de gravedad reproducen P01, sin las semanas cicladas o mixtas (%s %%), '
                 'retiradas y reescaladas al 100 %%. Las cifras de los recuadros se citan con su fecha.' % num(P01[kind]['pol']['mix']))
    else:
        calib = ('Las semanas de cada polo y de cada gravedad reproducen P01 tal como se publicaron. «cm» marca los episodios con rasgos '
                 'mixtos en la proporción de P224, situados en el tramo tardío por P503.')
    esq = ('El orden, la forma y la duración de cada episodio son ilustrativos; P01 no cruza polo y gravedad, y el reparto conjunto es '
           'del atlas. Un paciente concreto no tiene por qué parecerse a la carta.')
    if kind == 'I' and not mixed:
        lect = ('Basta una manía para el diagnóstico (N4), pero el tiempo enfermo es sobre todo depresivo y subumbral '
                '(P01). CANMAT/ISBD pide tratar también los síntomas depresivos subsindrómicos, fuente principal del '
                'deterioro funcional (P91; p. %d).' % (_p(151)))
    elif kind == 'I':
        lect = ('Las semanas mixtas son pocas (P01), nacen de la depresión (P184) y aumentan con el curso en las mujeres '
                '(P503). Ante una depresión con activación, el recuento DSM-5 deja fuera irritabilidad, distraibilidad y '
                'agitación (N4; p. %d).' % (_p(7)))
    elif not mixed:
        lect = ('El tipo II no es la forma leve: es más crónico, más deprimido y recibe menos tratamiento (P178). La '
                'hipomanía es difícil de establecer en retrospectiva sin una entrevista completa o información de '
                'terceros, porque no suele referirse si no se pregunta (P91).')
    else:
        lect = ('El bipolar II es el diagnóstico con más rasgos mixtos DSM-5 en el corte de P224. CANMAT/ISBD pide '
                'explorar los síntomas mixtos ante una depresión, porque el DSM-5 admite que coincida con hipomanía '
                'subumbral (P91).')
    card_row(it, [dict(title='Lo calibrado', pill='E', body=[calib]),
                  dict(title='Lo esquemático', pill='G', body=[esq]),
                  dict(title='Para la consulta', pill='E · F', body=[lect])],
             642.0, [(48, 405), (419, 776), (790, 1143)], tsize=12.5, bsize=10.2, lead=13.6)
    return it


# ------------------------------------------------------------------ ciclotimia
def cyclo_weeks(mixed):
    """156 semanas: oscilaciones subumbrales; intervalos libres de 2 a 7 semanas; ≥50 % sintomático."""
    pat = [('asx', 3), ('ele', 4), ('dep', 6), ('asx', 5), ('ele', 3), ('dep', 5), ('asx', 7), ('dep', 4), ('ele', 5), ('asx', 4),
           ('dep', 7), ('asx', 3), ('ele', 4), ('dep', 3), ('asx', 6), ('ele', 6), ('asx', 2), ('dep', 6), ('asx', 5), ('ele', 3),
           ('dep', 4), ('asx', 7), ('ele', 4), ('dep', 6), ('asx', 4), ('ele', 3), ('dep', 5), ('asx', 6), ('dep', 4), ('ele', 4),
           ('asx', 3), ('dep', 5), ('ele', 3), ('asx', 5)]
    if mixed:
        pat = [('asx', 3), ('ele', 4), ('dep', 6), ('asx', 5), ('mix', 3), ('dep', 5), ('asx', 7), ('dep', 4), ('ele', 5), ('asx', 4),
               ('dep', 4), ('mix', 3), ('asx', 3), ('ele', 4), ('dep', 3), ('asx', 6), ('ele', 4), ('mix', 2), ('asx', 2), ('dep', 6),
               ('asx', 5), ('ele', 3), ('dep', 4), ('asx', 7), ('ele', 2), ('mix', 2), ('dep', 6), ('asx', 4), ('ele', 3), ('dep', 3),
               ('mix', 2), ('asx', 6), ('dep', 4), ('ele', 4), ('asx', 3), ('dep', 3), ('mix', 2), ('ele', 3), ('asx', 5)]
    tot = sum(k for _, k in pat)
    p_, k_ = pat[-1]
    pat[-1] = (p_, k_ + 156 - tot)
    w = []
    for p, k in pat:
        for j in range(k):
            if p == 'asx':
                w.append(('asx', None, None))
            else:
                # subumbral: dos alturas dentro de la banda, nunca la cruza
                w.append((p, 'hi' if 0 < j < k - 1 else 'lo', None))
    assert len(w) == 156, len(w)
    return w


def cyclo_sheet(n, part, mixed):
    weeks = cyclo_weeks(mixed)
    title = TITLES.get(('C', mixed), 'Curso de la ciclotimia %s fases mixtas' % ('con' if mixed else 'sin'))
    tag = ('F · N6 (DSM-5-TR), N3 (CDDR 2024, p. %d) | E · P78 (2003), P687 (2016), P866 (2010) | H · P06 (2000), L16 (2002)%s | '
           'G · reglas dibujadas, no frecuencias' % (_p(240), ' | H · P76 (2013) | E · P184 (2026)' if mixed else ''))
    it = new_page(title, 'CAP. 6 · CARTA VITAL', tag, n)
    subtitle(it, ('Tres años de oscilaciones que nunca cruzan un umbral: lo que se calibra son las reglas del diagnóstico, no una '
                  'frecuencia poblacional.') if not mixed else
             ('Las mismas reglas con semanas en que coinciden síntomas de ambos polos por debajo del umbral: rasgo descriptivo, sin '
              'especificador formal.'))
    t0, t1 = 130.0, 438.0
    panel(it, 48, t0, 1143, t1, 'Carta vital: 156 semanas, una barra por semana (arriba, elevación; abajo, depresión)',
          accent=MIXC if mixed else NAVY)
    ctop = t0 + 150
    x0, x1 = 168.0, 1124.0
    step = (x1 - x0) / 156.0
    HLO, HHI, THR = 12.0, 26.0, 44.0
    for s in (THR, ):
        pass
    # zona prohibida
    it.append(rect_top(x0, ctop - THR - 34, x1, ctop - THR, 0, fill=(0.97, 0.93, 0.91)))
    it.append(rect_top(x0, ctop + THR, x1, ctop + THR + 34, 0, fill=(0.92, 0.95, 0.97)))
    it.append(line_top(x0, ctop - THR, x1, ctop - THR, stroke=ELEC, lw=0.9, dash=([4, 3], 0)))
    it.append(line_top(x0, ctop + THR, x1, ctop + THR, stroke=DEPC, lw=0.9, dash=([4, 3], 0)))
    it.append(text(x0 - 8 - sw('umbral de hipomanía', 'Roboto-Regular', 8.6), ctop - THR + 3, 'umbral de hipomanía', 'Roboto-Regular', 8.6, ELEC))
    it.append(text(x0 - 8 - sw('umbral de episodio', 'Roboto-Regular', 8.6), ctop + THR - 4, 'umbral de episodio', 'Roboto-Regular', 8.6, DEPC))
    it.append(text(x0 - 8 - sw('depresivo mayor', 'Roboto-Regular', 8.6), ctop + THR + 7, 'depresivo mayor', 'Roboto-Regular', 8.6, DEPC))
    it.append(text(x0 - 8 - sw('síntomas hipomaníacos', 'Roboto-Regular', 8.6), ctop - 14, 'síntomas hipomaníacos', 'Roboto-Regular', 8.6, ELEC))
    it.append(text(x0 - 8 - sw('síntomas depresivos', 'Roboto-Regular', 8.6), ctop + 22, 'síntomas depresivos', 'Roboto-Regular', 8.6, DEPC))
    it.append(text(x0 - 8 - sw('eutimia', 'Roboto-Medium', 8.6), ctop + 3, 'eutimia', 'Roboto-Medium', 8.6, GRAY))
    it.append(text(x1 - 8 - sw('si se cruza el umbral: hipomanía o manía; deja de ser ciclotimia (N6)', 'Roboto-Regular', 8.6), ctop - THR - 22,
                   'si se cruza el umbral: hipomanía o manía; deja de ser ciclotimia (N6)', 'Roboto-Regular', 8.6, ELEC))
    it.append(text(x1 - 8 - sw('si se cruza el umbral: depresión mayor; deja de ser ciclotimia (N6)', 'Roboto-Regular', 8.6), ctop + THR + 24,
                   'si se cruza el umbral: depresión mayor; deja de ser ciclotimia (N6)', 'Roboto-Regular', 8.6, DEPC))
    sym = 0
    longest, cur, lstart, cstart = 0, 0, 0, 0
    for k, (p, s, _) in enumerate(weeks):
        a, b = x0 + k * step, x0 + (k + 1) * step - 0.6
        if p == 'asx':
            if cur == 0:
                cstart = k
            cur += 1
            if cur > longest:
                longest, lstart = cur, cstart
            continue
        cur = 0
        sym += 1
        h = HHI if s == 'hi' else HLO
        if p == 'dep':
            _bar(it, a, b, ctop, h, False, DEPL if s == 'lo' else DEPC)
        elif p == 'ele':
            _bar(it, a, b, ctop, h, True, ELEL if s == 'lo' else ELEC)
        else:
            _bar(it, a, b, ctop, h * 0.9, True, MIXC)
            _bar(it, a, b, ctop, h, False, MIXC)
    it.append(line_top(x0, ctop, x1, ctop, stroke=INK, lw=1.0))
    # llave del intervalo libre más largo
    la, lb = x0 + lstart * step, x0 + (lstart + longest) * step
    yb = ctop + THR + 50
    it.append(line_top(la, yb, lb, yb, stroke=TEAL, lw=1.4))
    it.append(line_top(la, yb - 4, la, yb + 4, stroke=TEAL, lw=1.4))
    it.append(line_top(lb, yb - 4, lb, yb + 4, stroke=TEAL, lw=1.4))
    lab = 'intervalo libre más largo: %d semanas (regla: ≤ 2 meses)' % longest
    it.append(text(min(la, x1 - sw(lab, 'Roboto-Medium', 8.8)), yb + 14, lab, 'Roboto-Medium', 8.8, TEAL))
    # años y marca de los dos años
    for y in range(4):
        x = x0 + (x1 - x0) * y / 3.0
        it.append(line_top(x, ctop - THR - 40, x, ctop - THR - 34, stroke=GRAY, lw=0.8))
        if y < 3:
            ctext(it, x + (x1 - x0) / 6.0, ctop - THR - 42, 'año %d' % (y + 1), 'Roboto-Regular', 8.6, GRAY)
    x2 = x0 + (x1 - x0) * 104 / 156.0
    it.append(line_top(x2, ctop - THR - 34, x2, ctop + THR + 34, stroke=NAVY, lw=1.2, dash=([2, 2], 0)))
    it.append(text(x2 + 5, ctop + THR + 46, '2 años: duración mínima en adultos (1 en niños y adolescentes)', 'Roboto-Medium', 8.8, NAVY))
    ly = t1 - 14
    pct = round(sym * 100.0 / 156)
    info = 'Semanas con síntomas en la carta: %d de 156 (%d %%; regla: al menos la mitad del tiempo).' % (sym, pct)
    it.append(text(68, ly, info, 'Roboto-Medium', 8.8, INK))
    if mixed:
        g = 'Morado: síntomas de ambos polos en la misma semana, por debajo del umbral.'
        it.append(rect_top(1124 - sw(g, 'Roboto-Regular', 8.6) - 16, ly - 9, 1124 - sw(g, 'Roboto-Regular', 8.6) - 6, ly, 1.5, fill=MIXC))
        it.append(text(1124 - sw(g, 'Roboto-Regular', 8.6), ly, g, 'Roboto-Regular', 8.6, GRAY))
    # fila media
    m0, m1 = 452.0, 628.0
    panel(it, 48, m0, 560, m1, 'Reglas formales que dibuja la carta', accent=NAVY)
    rows = [('Duración', '≥ 2 años en adultos; ≥ 1 en menores (N6)'),
            ('Tiempo sintomático', 'al menos la mitad del periodo (N6)'),
            ('Intervalos libres', 'nunca más de dos meses seguidos (N6)'),
            ('Umbrales', 'nunca hipomanía, manía ni depresión mayor (N6)'),
            ('Malestar o deterioro', 'clínicamente significativo; no se dibuja (N6)'),
            ('CIE-11 (CDDR 2024)', 'admite hipomanías umbral; reglas propias (N3)')]
    if mixed:
        rows[4] = ('Especificador mixto', 'solo para episodios (N4); aquí no los hay')
    yb = m0 + 52
    for lab_, val in rows:
        it.append(text(66, yb, lab_, 'Roboto-Medium', 9.4, INK))
        assert sw(val, 'Roboto-Regular', 9.2) < 545 - 196, val
        it.append(text(196, yb, val, 'Roboto-Regular', 9.2, GRAY))
        yb += 21
    panel(it, 574, m0, 1143, m1, 'Lo mixto por debajo del umbral' if mixed else 'Lo que se sabe, con fecha', accent=MIXC if mixed else TEAL)
    if not mixed:
        rows = [('Prevalencia (P78, 2003)', '2,0 % en la cohorte comunitaria de Zúrich (espectro menor)'),
                ('Temperamento (P687, 2016)', 'ciclotímico: sanos < unipolar < bipolar (26 estudios)'),
                ('Marcador del tipo II (L16, 2002)', 'Akiskal: predijo el paso a bipolar II (opinión)'),
                ('Depresiones superpuestas (P06)', 'variante más grave del tipo II (H, 2000)'),
                ('Riesgo (P866, 2010)', 'BAR, con rasgos ciclotímicos: manía 22,7 % frente a 0,7 %'),
                ('Análogo subumbral (P516, 2008)', 'bipolar no especificado como análogo (propuesta)')]
    else:
        rows = [('Temperamento (P04)', 'ciclotímico y factor «depresión» de la manía (p. %d)' % _p(25)),
                ('Dominios fuera de sincronía (P76)', 'ACE: combinación esperable de dominios (H, 2013)'),
                ('Cosíntomas subumbrales (P184)', 'entrada en lo mixto: OR 3,03 frente a «sin síntomas»'),
                ('Duración breve (P184)', 'lo mixto clínico rara vez dura días; ninguno llegó a 14'),
                ('Lo que no hay', 'cifras de mixticidad propias de la ciclotimia'),
                ('Lo que no es', 'cambios de horas: diferencial con el límite (p. %d)' % _p(72))]
    yb = m0 + 52
    for lab_, val in rows:
        it.append(text(592, yb, lab_, 'Roboto-Medium', 9.4, INK))
        assert sw(val, 'Roboto-Regular', 9.2) < 1125 - 790, val
        it.append(text(790, yb, val, 'Roboto-Regular', 9.2, GRAY))
        yb += 21
    calib = ('Nada de la carta es una frecuencia medida: lo calibrado son las reglas (duración, proporción sintomática, intervalo libre '
             'máximo y techo subumbral), que se comprueban en la propia figura.')
    esq = ('Altura, ritmo y alternancia de las oscilaciones son ilustrativos. La banda coloreada marca el territorio que, al cruzarse, '
           'cambia el diagnóstico.' + (' Las semanas moradas son descriptivas (H).' if mixed else ''))
    lect = ('La ciclotimia se diagnostica por el tiempo, no por la intensidad: dos años, con la proporción '
            'sintomática y los intervalos que fijan los criterios (N6). El temperamento ciclotímico es otra cosa: '
            'rasgo de base, no diagnóstico (p. %d).' % (_p(25))) if not mixed else \
           ('Disforia, irritabilidad e inquietud en la misma semana son una descripción, sin especificador propio. Si '
            'una de esas fases cumple criterios de episodio, el diagnóstico pasa a bipolar y entonces sí puede '
            'aplicarse el especificador mixto (N4).')
    card_row(it, [dict(title='Lo calibrado', pill='F', body=[calib]),
                  dict(title='Lo esquemático', pill='G', body=[esq]),
                  dict(title='Para la consulta', pill='E · F', body=[lect])],
             642.0, [(48, 405), (419, 776), (790, 1143)], tsize=12.5, bsize=10.2, lead=13.6)
    return it


def bp1(n, part):
    return bp_sheet(n, part, 'I', False)


def bp1m(n, part):
    return bp_sheet(n, part, 'I', True)


def bp2(n, part):
    return bp_sheet(n, part, 'II', False)


def bp2m(n, part):
    return bp_sheet(n, part, 'II', True)


def cyc(n, part):
    return cyclo_sheet(n, part, False)


def cycm(n, part):
    return cyclo_sheet(n, part, True)


SHEETS = [bp1, bp1m, bp2, bp2m, cyc, cycm]
