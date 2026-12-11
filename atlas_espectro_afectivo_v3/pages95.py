"""Atlas v4.0 · lote 73 · síntesis ampliada de cada capítulo, lámina a lámina (base para un breviario).

Tras la síntesis de cada capítulo (Establecido / Propuesta / Abierto) se añaden una o varias páginas que resumen cada lámina
del capítulo en una entrada: página, título, idea principal (la entradilla de la propia lámina) y claves bibliográficas
(las de su línea de fuentes). No añade datos: reúne lo que cada lámina ya dice, para que el capítulo pueda leerse de corrido
y servir de base a un breviario.

El build reserva las páginas al ordenar los capítulos (make) y las rellena al final, cuando todas las láminas existen (fill).
"""
import math
import re

import layout31 as L
from layout31 import new_page, text, sw, wrap, line_top, NAVY, GRAY, INK, TEAL, LINE

PER_PAGE = 22            # láminas por página para reservar sitio; fill avisa si no caben
REG = []                 # (n, num, idx, total, items)
H = 842.0
from leads95 import LEADS
SUB = ('Cada lámina del capítulo en una entrada: su página, su título, su idea principal y sus claves. '
       'Se lee de corrido.')


def _title(num, idx, total):
    head = 'Apéndice' if num == 'Ap.' else 'Capítulo %s' % num
    t = '%s · Síntesis ampliada: lámina a lámina' % head
    return t + (' (%d/%d)' % (idx, total) if total > 1 else '')


def make(num, idx, total):
    def fn(n, part):
        it = new_page(_title(num, idx, total), 'PARTE %s  ·  SÍNTESIS AMPLIADA' % part,
                      'I · resumen de cada lámina con su página y sus claves | no añade datos; el nivel de evidencia está en la síntesis y en cada lámina', n)
        it.append(text(51.0, 119.0, SUB, 'Roboto-Regular', 12.5, GRAY))
        REG.append((n, num, idx, total, it))
        return it
    fn.__name__ = 'brev_%s_%d' % (num.replace('.', ''), idx)
    fn.nofix = True
    return fn


def pages_for(n_laminas):
    return max(1, math.ceil(n_laminas / PER_PAGE))


KEY = re.compile(r'\b(?:[PNLD]\d{1,4}(?:–[PNLD]?\d{1,4})?)\b')


def _get(items, font, size, top, tol=1.2):
    return [x for x in items if x['k'] == 'text' and x.get('font') == font and abs(x.get('size', 0) - size) < 0.3
            and abs((H - x['y']) - top) < tol]


def _entry(items):
    t = _get(items, 'Roboto-Bold', 30, 75)
    if not t:
        return None
    title = ' '.join(x['text'] for x in t).strip()
    if title.startswith(('Capítulo ', 'Apéndice ·', 'Guía de lectura')):
        return None
    lead = ' '.join(x['text'] for x in _get(items, 'Roboto-Regular', 12.5, 119, tol=4)).strip()
    if not (len(lead) >= 40 and lead[-1] in '.)»'):
        lead = ''
    if title in LEADS:                       # v4.5: idea principal redactada (claves dentro del texto)
        return title, LEADS[title], []
    tag = ' '.join(x['text'] for x in _get(items, 'Roboto-Medium', 9, 47.5)).strip()
    keys = []
    for k in KEY.findall(tag):
        if k not in keys:
            keys.append(k)
    return title, lead, keys[:8]


COLS = [(48.0, 584.0), (607.0, 1143.0)]
TOP, BOT = 146.0, 788.0


def _layout(entry_list, width):
    """Mide cada entrada: (alto, líneas de título, líneas de cuerpo)."""
    out = []
    for n, (title, lead, keys) in entry_list:
        tl = wrap(title, 'Roboto-Medium', 11.2, width - 40)
        body = lead
        if keys:
            body = (body + ' ' if body else '') + '[' + ', '.join(keys) + ']'
        bl = wrap(body, 'Roboto-Regular', 10.0, width - 40) if body else []
        h = 15.0 * len(tl) + 13.2 * len(bl) + 9.0
        out.append((n, h, tl, bl))
    return out


def fill(pages, chr_ranges):
    by_ch = {}
    for rec in REG:
        by_ch.setdefault(rec[1], []).append(rec)
    brev_n = {rec[0] for rec in REG}
    for num, recs in by_ch.items():
        a, z = chr_ranges[num]
        entries = []
        for n in range(a, z + 1):
            if n in brev_n:
                continue
            e = _entry(pages[n])
            if e:
                entries.append((n, e))
        width = COLS[0][1] - COLS[0][0]
        lay = _layout(entries, width)
        slots = [(rec[4], c) for rec in sorted(recs, key=lambda r: r[2]) for c in COLS]

        def _plan(cap):
            si, y, out = 0, TOP, []
            for n, h, tl, bl in lay:
                if y + h > min(BOT, TOP + cap) and y > TOP:
                    si += 1
                    y = TOP
                out.append(si)
                y += h
            return out
        plan = _plan(BOT - TOP)
        # v4.12: si sobra una página reservada entera, se reparte el texto entre todas
        if plan and plan[-1] <= len(slots) - 2:   # v4.35: también si la última página usaría una sola columna
            cap = sum(e[1] for e in lay) / len(slots) * 1.08
            while True:
                alt = _plan(cap)
                if alt[-1] < len(slots):
                    plan = alt
                    break
                cap += 10
        si, y = 0, TOP
        for (n, h, tl, bl), sj in zip(lay, plan):
            if sj != si:
                si = sj
                y = TOP
            if si >= len(slots):
                L.WARN.append('síntesis ampliada cap. %s: no caben todas las láminas (faltan desde la p. %d)' % (num, n))
                break
            it, (x0, x1) = slots[si]
            pn = '%d' % n
            it.append(text(x0, y + 12, pn, 'Roboto-Bold', 11.2, TEAL))
            yy = y + 12
            for k, ln in enumerate(tl):
                it.append(text(x0 + 40, yy, ln, 'Roboto-Medium', 11.2, INK))
                yy += 15.0
            for ln in bl:
                it.append(text(x0 + 40, yy - 1.5, ln, 'Roboto-Regular', 10.0, GRAY))
                yy += 13.2
            y += h
        # filete entre columnas en cada página usada
        for rec in recs:
            rec[4].append(line_top(595.5, TOP, 595.5, BOT, LINE, 0.8))
