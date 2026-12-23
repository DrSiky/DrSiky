"""Índices del atlas (desde la v5.17): rutas de lectura, índice ordinal, índice analítico de materias, índice de fármacos e
intervenciones, índice de estudios, escalas y guías, e índice de autores.

Se generan desde el texto definitivo de las láminas (los `items` que build_v40 dibuja), después de la limpieza de texto
publicable y antes de dibujar. Nada se pagina a mano: el tesauro (indices_tesauro.py) fija los encabezamientos y sus
expresiones; las páginas, las claves y los enlaces se calculan aquí.

Van detrás de la bibliografía y delante de la contraportada, como es costumbre en las obras de consulta, para no alterar la
numeración de las 1.365 páginas anteriores ni ninguna de sus remisiones. La p. 2 (índice general), la guía de lectura (p. 3),
los marcadores del PDF y la contraportada remiten a ellos.

Cada número de página es un enlace interno ('PG<n>'); cada clave de fuente, un enlace a la página de la bibliografía donde
está su ficha.
"""
import copy
import re
import unicodedata

import build_v3 as b
from build_v3 import Y, H
from layout31 import new_page, text, line_top, rect_top, sw
import indices_tesauro as T

X0, X1 = 48.0, 1143.0
TOP0, BOT = 112.0, 788.0           # zona útil bajo el título y sobre el filete del pie
MAXLOC = 40                        # localizadores por encabezamiento antes de quedarse con los principales
KEYRX = re.compile(r'\b([PNL])(\d{1,4})\b')
RANGERX = re.compile(r'\b([PNL])(\d{1,4})\s*[–-]\s*([PNL]?)(\d{1,4})\b')


# ------------------------------------------------------------------------------------------------ lectura de las páginas
def page_info(items):
    d = dict(title='', lead='', head='', tag='', body=[])
    for x in items:
        if x['k'] != 'text':
            continue
        top = H - x['y']
        if abs(top - 75) < 1 and x['font'] == 'Roboto-Bold' and abs(x['size'] - 30) < 0.1:
            d['title'] = x['text']
        elif 114 < top < 142 and x['font'] == 'Roboto-Regular' and abs(x['size'] - 12.5) < 0.1:
            d['lead'] = (d['lead'] + ' ' + x['text']).strip()
        elif abs(top - 32) < 1 and x['x'] > 500:
            d['head'] = x['text']
        elif abs(top - 47.5) < 1.5 and abs(x['size'] - 9) < 0.1:
            d['tag'] = x['text']
        elif top < 40 or top > 805:
            continue
        else:
            d['body'].append(x['text'])
    d['body'] = ' '.join(d['body'])
    d['kind'] = ('cover' if 'PORTADA' in d['head'] else 'synth' if 'SÍNTESIS' in d['head'] else 'plate')
    d['types'] = [m.group(1) for m in (re.match(r'\s*([FEIHG])\s+·', s) for s in d['tag'].split('|')) if m]
    return d


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


# ------------------------------------------------------------------------------------------------ localizadores
def compile_rx(pat, opts=''):
    return re.compile(pat, 0 if 'CS' in opts else re.IGNORECASE)


def locate(rx, info, pages, only_principal=False):
    """Devuelve {página: principal?} para las láminas donde aparece la expresión."""
    out, cnt = {}, {}
    for n in pages:
        d = info[n]
        prin = bool(rx.search(d['title'] + ' · ' + d['lead'] + ' · ' + d['head']))
        c = len(rx.findall(d['body'])) + (1 if prin else 0)
        if prin or (c and not only_principal):
            out[n], cnt[n] = prin, c
    for need in (3, 5, 8):
        if len(out) <= MAXLOC:
            break
        out = {n: p for n, p in out.items() if p or cnt[n] >= need}
    if len(out) > MAXLOC:
        out = {n: p for n, p in out.items() if p}
    return out


def runs(loc):
    """Agrupa páginas consecutivas del mismo rango (principal o no) en tramos (a, z, principal)."""
    out = []
    for n in sorted(loc):
        if out and n == out[-1][1] + 1 and loc[n] == out[-1][2]:
            out[-1][1] = n
        else:
            out.append([n, n, loc[n]])
    return out


# ------------------------------------------------------------------------------------------------ motor de composición
class Flow:
    """Compone entradas en columnas y páginas; registra enlaces internos."""

    def __init__(self, start, title, right, tag, intro, ncols, internal, gap=26.0):
        self.n0 = start
        self.title, self.right, self.tag, self.intro = title, right, tag, intro
        self.ncols, self.gap = ncols, gap
        self.cw = (X1 - X0 - gap * (ncols - 1)) / ncols
        self.pages, self.internal = {}, internal
        self._newpage()

    def _newpage(self):
        n = self.n0 + len(self.pages)
        k = len(self.pages) + 1
        it = new_page(self.title if k == 1 else '%s · %d' % (self.title, k), self.right, self.tag, n)
        top = TOP0
        if k == 1 and self.intro:
            for ln in b.wrap(self.intro, 'Roboto-Regular', 12.5, X1 - X0 - 6):
                it.append(text(51.0, top + 7, ln, 'Roboto-Regular', 12.5, b.GRAY))
                top += 17.5
            top += 12
        self.pages[n] = it
        self.cur, self.col, self.y, self.ytop = n, 0, top, top

    def next_col(self):
        self.col += 1
        if self.col >= self.ncols:
            self._newpage()
        else:
            self.y = self.ytop

    @property
    def x(self):
        return X0 + self.col * (self.cw + self.gap)

    def ensure(self, h):
        if self.y + h > BOT:
            self.next_col()

    def link(self, x0, base, w, size, dest):
        self.internal.setdefault(self.cur, []).append(((x0 - 1, Y(base) - 0.28 * size, x0 + w + 1, Y(base) + 0.85 * size), dest))

    def put(self, x, base, s, font, size, color, dest=None):
        self.pages[self.cur].append(text(x, base, s, font, size, color))
        if dest:
            self.link(x, base, sw(s, font, size), size, dest)

    def layout_atoms(self, atoms, indent0, indent1, width, lead):
        """atoms: listas de tramos (texto, fuente, cuerpo, color, destino) que no se parten. Devuelve líneas de tramos posicionados."""
        lines, cur, xw = [], [], indent0
        for a in atoms:
            w = sum(sw(t, f, s) for t, f, s, _c, _d in a)
            sp = sw(' ', a[0][1], a[0][2]) if cur else 0
            if cur and xw + sp + w > width:
                lines.append(cur)
                cur, xw, sp = [], indent1, 0
            xx = xw + sp
            for t, f, s, c, d in a:
                cur.append((xx, t, f, s, c, d))
                xx += sw(t, f, s)
            xw = xx
        if cur:
            lines.append(cur)
        return lines

    def entry(self, atoms, indent0=0.0, indent1=12.0, lead=12.4, before=0.0, keep=1):
        lines = self.layout_atoms(atoms, indent0, indent1, self.cw, lead)
        h = before + lead * len(lines)
        if self.y + before + lead * min(len(lines), keep) > BOT or (len(lines) <= 6 and self.y + h > BOT):
            self.next_col()
            before = 0.0
        self.y += before
        for ln in lines:
            if self.y + lead > BOT:
                self.next_col()
            self.y += lead
            for xx, t, f, s, c, d in ln:
                self.put(self.x + xx, self.y - 2.5, t, f, s, c, d)

    def header(self, s, size=13.0, color=None, before=10.0, after=4.0, rule=True, keep_lines=3, sub=None):
        need = before + size + after + 12.4 * keep_lines
        if self.y + need > BOT:
            self.next_col()
            before = 0.0
        self.y += before + size
        self.put(self.x, self.y - 2, s, 'Roboto-Bold', size, color or b.TEAL)
        if sub:
            self.put(self.x + sw(s, 'Roboto-Bold', size) + 10, self.y - 2, sub, 'Roboto-Regular', 10, b.GRAY)
        if rule:
            self.pages[self.cur].append(line_top(self.x, self.y + 3, self.x + self.cw, self.y + 3, stroke=b.LINE, lw=0.7))
        self.y += after


def loc_atoms(loc, size=9.5, prefix=None):
    """Átomos de localizadores enlazados: negrita = principal."""
    rr = runs(loc)
    atoms = []
    if prefix:
        atoms.append([(prefix, 'Roboto-Regular', size, b.GRAY, None)])
    for k, (a, z, prin) in enumerate(rr):
        s = ('%d' % a) if a == z else ('%d–%d' % (a, z))
        f = 'Roboto-Bold' if prin else 'Roboto-Regular'
        sep = ',' if k < len(rr) - 1 else ''
        atoms.append([(s, f, size, b.NAVY if prin else b.INK, 'PG%d' % a)] + ([(sep, 'Roboto-Regular', size, b.GRAY, None)] if sep else []))
    return atoms


def words(s, font, size, color, dest=None):
    return [[(w, font, size, color, dest)] for w in s.split(' ') if w]


def letter_of(s):
    c = norm(s)[:1].upper()
    return c if c.isalpha() else '#'


# ------------------------------------------------------------------------------------------------ índices
def build_indices(pages, ctx):
    """pages: {n: items} hasta ctx['GRAND']; devuelve (nuevas páginas, enlaces internos, marcadores, rango)."""
    LAST, GRAND = ctx['LAST'], ctx['GRAND']
    info = {n: page_info(pages[n]) for n in range(1, LAST + 1)}
    content = [n for n in range(5, LAST + 1) if info[n]['kind'] == 'plate']
    titles = {}
    for n in range(1, LAST + 1):
        titles.setdefault(info[n]['title'], []).append(n)
    internal, out, marks = {}, {}, []
    start = GRAND + 1
    cur = start + 1                   # la portada de los índices va en `start`

    def flow(title, right, tag, intro, ncols):
        return Flow(cur, title, right, tag, intro, ncols, internal)

    LEG = ('Negrita: la materia da título, entradilla o cabecera a la lámina; redonda: se trata en el cuerpo  |  '
           'cada número enlaza con su página')
    sections = []

    # 1. Rutas de lectura -------------------------------------------------------------------------------------------
    f = flow('Rutas de lectura', 'ÍNDICES · RUTAS DE LECTURA',
             'I · itinerarios temáticos por el atlas; cada paso remite a una lámina y resume su idea principal | cada página enlaza con su lámina',
             'Veinte recorridos ordenados por el atlas para leer un tema de principio a fin, al margen del orden de los capítulos. '
             'Cada paso da la página, el título de la lámina y su idea principal; la guía de lectura de un caso (p. 3) y la síntesis '
             'de cada capítulo completan estos itinerarios.', 2)
    for k, (rt, intro, steps) in enumerate(T.RUTAS):
        res = []
        for s in steps:
            hit = titles.get(s)
            assert hit and len(hit) == 1, ('ruta sin lámina única', rt, s, hit)
            res.append(hit[0])
        if k and f.col == 0 and f.y > f.ytop:
            f.next_col()
        elif k:
            f.next_col()
        f.y += 6
        f.put(f.x, f.y + 8, 'RUTA %d' % (k + 1), 'Roboto-Bold', 10, b.TEAL)
        f.y += 30
        f.put(f.x, f.y, rt, 'Roboto-Bold', 19, b.NAVY)
        f.y += 6
        for ln in b.wrap(intro, 'Roboto-Regular', 11, f.cw - 4):
            f.y += 15
            f.put(f.x, f.y, ln, 'Roboto-Regular', 11, b.GRAY)
        f.y += 8
        f.pages[f.cur].append(line_top(f.x, f.y, f.x + f.cw, f.y, stroke=b.LINE, lw=0.9))
        f.y += 4
        avail = BOT - f.y
        for maxl in (3, 2, 1):
            if maxl == 1:   # v5.18: antes de dejar toda la ruta en una línea, recortar solo las entradas de cola más corta
                full = [b.wrap(info[n]['lead'], 'Roboto-Regular', 9.5, f.cw - 92) for n in res]
                for ll, n in sorted(zip(leads, res), key=lambda q: sw(q[0][-1], 'Roboto-Regular', 9.5) if len(q[0]) == 2 else 1e9):
                    if need <= avail or len(ll) < 2:
                        break
                    ll[:] = [_cut(full[res.index(n)][0], f.cw - 92)]
                    need -= 12
                if need <= avail:
                    break
            need = 0
            leads = []
            for n in res:
                ll = b.wrap(info[n]['lead'], 'Roboto-Regular', 9.5, f.cw - 92)
                if len(ll) > maxl:
                    ll = ll[:maxl]
                    ll[-1] = _cut(ll[-1], f.cw - 92)
                leads.append(ll)
                tl = b.wrap(info[n]['title'], 'Roboto-Medium', 11, f.cw - 92)
                need += 6 + 14 * len(tl) + 12 * len(ll)
            if need <= avail:
                break
        assert need <= avail, ('ruta demasiado larga', rt, need, avail)
        for j, n in enumerate(res):
            f.y += 6
            tl = b.wrap(info[n]['title'], 'Roboto-Medium', 11, f.cw - 92)
            base = f.y + 11
            f.pages[f.cur].append(rect_top(f.x, base - 11.5, f.x + 22, base + 3.5, 4, fill=b.NAVY))
            num = '%d' % (j + 1)
            f.put(f.x + 11 - sw(num, 'Roboto-Bold', 9.5) / 2, base - 0.5, num, 'Roboto-Bold', 9.5, b.WHITE)
            ps = 'p. %d' % n
            f.put(f.x + 30, base, ps, 'Roboto-Bold', 11, b.TEAL, 'PG%d' % n)
            for i, ln in enumerate(tl):
                f.put(f.x + 92, base + 14 * i, ln, 'Roboto-Medium', 11, b.NAVY, 'PG%d' % n)
            y = base + 14 * (len(tl) - 1)
            for ln in leads[j]:
                y += 12
                f.put(f.x + 92, y, ln, 'Roboto-Regular', 9.5, b.GRAY)
            f.y = y + 3.5
    sections.append(('Rutas de lectura', f))
    cur += len(f.pages)

    # 2. Índice ordinal ---------------------------------------------------------------------------------------------
    f = flow('Índice ordinal de láminas', 'ÍNDICES · ORDINAL',
             'I · todas las páginas en su orden, por capítulos | a la derecha, los tipos de afirmación de cada lámina (F, E, I, H, G) | cada línea enlaza con su página',
             'Todas las páginas del atlas en su orden, agrupadas por capítulo. Las portadas y las síntesis van en gris; a la derecha '
             'de cada lámina figuran los tipos de afirmación que declara (F criterio formal, E hallazgo empírico, I interpretación, '
             'H hipótesis, G geometría editorial). El anexo y la bibliografía se recogen al final por bloques.', 2)
    chap_of = {}
    for num, ttl in ctx['CH']:
        a, z = ctx['CHR'][num]
        for n in range(a, z + 1):
            chap_of[n] = (num, ttl)
    front = [(1, 'Portada'), (2, 'Cómo leer este atlas: método e índice general'), (3, 'Guía de lectura de un caso'),
             (4, info[4]['title'] or 'Glosario y cómo se lee una lámina')]
    f.header('Preliminares', size=12, color=b.NAVY, before=0, sub='pp. 1–4')
    for n, t in front:
        _ord_line(f, n, t, [], True)
    last_chap = None
    for n in range(5, LAST + 1):
        ch = chap_of.get(n)
        if ch and ch != last_chap:
            a, z = ctx['CHR'][ch[0]]
            hd = ('Capítulo %s · %s' % ch) if ch[0][0].isdigit() else 'Apéndice · %s' % ch[1]
            f.header(hd, size=12, color=b.NAVY, sub='pp. %d–%d' % (a, z))
            last_chap = ch
        d = info[n]
        _ord_line(f, n, d['title'] or '(sin título)', d['types'] if d['kind'] == 'plate' else [], d['kind'] != 'plate')
    f.header('Método, anexo y bibliografía', size=12, color=b.NAVY, sub='pp. %d–%d' % (ctx['METHOD'], GRAND))
    _ord_line(f, ctx['METHOD'], 'Método y fuentes normativas', [], True)
    _ord_line(f, ctx['DOSS0'], 'Catálogo de dosieres monográficos (pp. %d–%d)' % (ctx['DOSS0'], ctx['CATEND']), [], True)
    _ord_line(f, ctx['AX0'], 'Anexo · Fichas técnicas de trece monoterapias (pp. %d–%d)' % (ctx['AX0'], ctx['AXEND']), [], True)
    for did, drug in ctx['DOSS']:
        _ord_line(f, ctx['AXR'][did][0], '%s · %s' % (did, drug), [], False, indent=20)
    _ord_line(f, ctx['BIBCOV'], 'Bibliografía verificada (pp. %d–%d)' % (ctx['BIBCOV'], GRAND), [], True)
    sections.append(('Índice ordinal de láminas', f))
    cur += len(f.pages)

    # 3. Índice analítico de materias -------------------------------------------------------------------------------
    f = flow('Índice analítico de materias', 'ÍNDICES · MATERIAS',
             'I · materias del texto de las láminas, sin portadas ni síntesis | ' + LEG,
             'Materias tratadas en el texto de cada lámina (título, entradilla, cabecera y cuerpo); no se indexan las portadas ni '
             'las síntesis, que repiten las láminas. En negrita, las páginas donde la materia da título o entradilla; en '
             'redonda, las que la tratan en el cuerpo. En las materias muy extendidas solo se dan las páginas principales.', 3)
    ents = []
    for head, pat, opts, subs in T.MATERIAS:
        rx = compile_rx(pat, opts)
        loc = locate(rx, info, content, only_principal='T' in opts)
        sub_out = []
        for sh, sp in subs:
            srx = re.compile(sp, re.IGNORECASE)
            sl = {}
            for n in content:
                d = info[n]
                ptxt = d['title'] + ' · ' + d['lead'] + ' · ' + d['head']
                full = ptxt + ' · ' + d['body']
                hp, sp_ = bool(rx.search(ptxt)), bool(srx.search(ptxt))
                if (hp and srx.search(full)) or (sp_ and rx.search(full)):
                    sl[n] = hp and sp_
            if len(sl) > MAXLOC:
                sl = {n: p for n, p in sl.items() if p}
            if sl:
                sub_out.append((sh, sl))
        if loc or sub_out:
            ents.append((head, loc, sub_out))
    _alpha(f, ents)
    sections.append(('Índice analítico de materias', f))
    cur += len(f.pages)

    # 4. Fármacos e intervenciones ----------------------------------------------------------------------------------
    f = flow('Índice de fármacos e intervenciones', 'ÍNDICES · FÁRMACOS',
             'I · denominación común internacional en español | ' + LEG,
             'Fármacos por su denominación común internacional en español, y al final las intervenciones no farmacológicas. En '
             'negrita, las láminas que llevan el fármaco en el título o la entradilla (las monografías del cap. 14, las cartas de curso '
             'y las láminas monográficas); en redonda, las que lo tratan en el cuerpo.', 3)
    ents = []
    for nm, pat, opts in T.FARMACOS:
        loc = locate(compile_rx(pat, opts), info, content)
        if loc:
            ents.append((nm, loc, []))
    _alpha(f, ents)
    ents = []
    for nm, pat, opts in T.INTERVENCIONES:
        loc = locate(compile_rx(pat, opts), info, content)
        if loc:
            ents.append((nm, loc, []))
    f.header('Intervenciones no farmacológicas', size=13, color=b.NAVY, before=16)
    for nm, loc, _s in ents:
        f.entry([[(w, 'Roboto-Medium', 10, b.INK, None)] for w in nm.split(' ')] + loc_atoms(loc), before=2)
    sections.append(('Índice de fármacos e intervenciones', f))
    cur += len(f.pages)

    # 5. Estudios, escalas y guías ----------------------------------------------------------------------------------
    f = flow('Índice de estudios, escalas y guías', 'ÍNDICES · ESTUDIOS',
             'I · ensayos, cohortes, consorcios, escalas, clasificaciones y guías por su nombre propio | ' + LEG,
             'Ensayos, cohortes, registros y consorcios; escalas e instrumentos; marcos y criterios con nombre propio; y guías y '
             'organismos. Cada entrada lleva una glosa breve. Las fichas bibliográficas completas están en la bibliografía.', 3)
    ents = []
    for nm, pat, glosa in T.ESTUDIOS:
        loc = locate(re.compile(pat), info, content)
        if loc:
            ents.append((nm, loc, [], glosa))
    ents.sort(key=lambda e: norm(e[0]))
    let = None
    for nm, loc, _s, glosa in ents:
        L_ = letter_of(nm)
        if L_ != let:
            f.header(L_, size=14)
            let = L_
        atoms = [[(w, 'Roboto-Medium', 10, b.INK, None)] for w in nm.split(' ')]
        if glosa:
            atoms += words('(' + glosa + ')', 'Roboto-Regular', 9, b.GRAY)
        f.entry(atoms + loc_atoms(loc), before=2)
    sections.append(('Índice de estudios, escalas y guías', f))
    cur += len(f.pages)

    # 6. Autores ----------------------------------------------------------------------------------------------------
    refs = {r[0]: r for r in ctx['refs']}
    keyset = set(refs)
    cites = {}
    for n in content + [n for n in range(5, LAST + 1) if info[n]['kind'] != 'plate' and False]:
        d = info[n]
        txt = ' '.join((d['title'], d['lead'], d['head'], d['tag'], d['body']))
        for m in RANGERX.finditer(txt):
            p, a, z = m.group(1), int(m.group(2)), int(m.group(4))
            if (not m.group(3) or m.group(3) == p) and 0 < z - a <= 60:
                for i in range(a, z + 1):
                    k = '%s%d' % (p, i)
                    if k in keyset:
                        cites.setdefault(k, set()).add(n)
        for m in KEYRX.finditer(txt):
            k = m.group(0)
            if k in keyset:
                cites.setdefault(k, set()).add(n)
    bibpage = {}
    for n in range(ctx['BIBCOV'], GRAND + 1):
        for x in pages[n]:
            if x['k'] == 'text' and x['text'] in keyset and x['font'] == 'Roboto-Bold':
                bibpage.setdefault(x['text'], n)
    authors = {}
    for k, r in refs.items():
        if k[0] == 'N':
            continue
        nm = _author(r[2])
        if not nm:
            continue
        yr = re.search(r'\b(1[89]\d\d|20[0-2]\d)\b', r[3] or '')
        authors.setdefault(nm, []).append((k, yr.group(1) if yr else 's. f.'))
    f = flow('Índice de autores', 'ÍNDICES · AUTORES',
             'I · primer autor de cada fuente con sus claves y las páginas que la citan; antes, los autores nombrados en el texto | cada clave enlaza con su ficha',
             'Primero, los autores clásicos y los nombrados en el texto de las láminas. Después, el primer autor de cada publicación y '
             'libro de la bibliografía (P###, L##), con el año y la clave de cada fuente, que enlaza con su ficha, y las páginas del '
             'atlas que la citan. Las fuentes normativas (N##) se recogen en el índice de estudios, escalas y guías.', 3)
    f.header('Autores nombrados en el texto', size=13, color=b.NAVY, before=0)
    for nm, pat in sorted(T.AUTORES_TEXTO, key=lambda a: norm(a[0])):
        loc = locate(re.compile(pat), info, content)
        if loc:
            f.entry([[(w, 'Roboto-Medium', 10, b.INK, None)] for w in nm.split(' ')] + loc_atoms(loc), before=2)
    f.header('Primer autor de cada fuente', size=13, color=b.NAVY, before=16)
    let = None
    for nm in sorted(authors, key=lambda s: (norm(s), s)):
        L_ = letter_of(nm)
        if L_ != let:
            f.header(L_, size=14)
            let = L_
        atoms = [[(w, 'Roboto-Medium', 10, b.INK, None)] for w in nm.split(' ')]
        allp = {}
        items_ = sorted(authors[nm], key=lambda kv: (kv[1], kv[0]))
        for i, (k, yr) in enumerate(items_):
            sep = ',' if i < len(items_) - 1 else ''
            atoms.append([(k, 'Roboto-Bold', 9, b.TEAL, 'PG%d' % bibpage[k] if k in bibpage else None),
                          (' (%s)%s' % (yr, sep), 'Roboto-Regular', 9, b.GRAY, None)])
            for n in cites.get(k, ()):
                allp[n] = False
        if allp:
            atoms += loc_atoms(allp, size=9, prefix='· pp.' if len(allp) > 1 else '· p.')
        f.entry(atoms, before=1.5, lead=11.8)
    sections.append(('Índice de autores', f))
    cur += len(f.pages)

    # portada de los índices ----------------------------------------------------------------------------------------
    rng = {}
    for ttl, fl in sections:
        ks = sorted(fl.pages)
        rng[ttl] = (ks[0], ks[-1])
        out.update(fl.pages)
        marks.append((ks[0], ttl, 1))
    end = max(out)
    out[start] = _cover(ctx, start, end, sections, rng, internal)
    marks.insert(0, (start, 'Índices y rutas de lectura', 0))
    stats = dict(rutas=len(T.RUTAS), materias=len(T.MATERIAS), farmacos=len(T.FARMACOS), estudios=len(T.ESTUDIOS),
                 autores=len(authors), claves_citadas=len(cites), sin_ficha=sorted(set(cites) - set(bibpage)))
    return out, internal, marks, (start, end), rng, stats


def _cut(s, width, font='Roboto-Regular', size=9.5):
    while s and sw(s + '…', font, size) > width:
        s = s[:s.rfind(' ')] if ' ' in s else s[:-1]
    return s.rstrip(',;:') + '…'


def _ord_line(f, n, title, types, struct, indent=0):
    fnt, col = ('Roboto-Regular', b.GRAY) if struct else ('Roboto-Medium', b.INK)
    tw = f.cw - 50 - indent - (30 if types else 0)
    tl = b.wrap(title, fnt, 9.5, tw)
    lead = 12.2
    if f.y + lead * len(tl) > BOT:
        f.next_col()
    f.y += lead
    f.put(f.x + indent, f.y - 2.5, '%d' % n, 'Roboto-Bold', 9.5, b.TEAL, 'PG%d' % n)
    for i, ln in enumerate(tl):
        if i:
            f.y += lead
        f.put(f.x + 44 + indent, f.y - 2.5, ln, fnt, 9.5, col, 'PG%d' % n)
    if types:
        s = ' '.join(types)
        f.put(f.x + f.cw - sw(s, 'Roboto-Medium', 8.5), f.y - 2.5 - lead * (len(tl) - 1), s, 'Roboto-Medium', 8.5, b.GRAY)


def _alpha(f, ents):
    ents.sort(key=lambda e: norm(e[0]))
    let = None
    for head, loc, subs in ents:
        L_ = letter_of(head)
        if L_ != let:
            f.header(L_, size=14)
            let = L_
        atoms = [[(w, 'Roboto-Medium', 10, b.INK, None)] for w in head.split(' ')]
        f.entry(atoms + loc_atoms(loc), before=2, keep=1 + min(len(subs), 2))
        for sh, sl in sorted(subs, key=lambda s: norm(s[0])):
            f.entry(words(sh, 'Roboto-Regular', 9.5, b.INK) + loc_atoms(sl), indent0=12.0, indent1=24.0, lead=12.0)


PARTICLES = {'de', 'del', 'da', 'di', 'van', 'von', 'der', 'den', 'la', 'le', 'du', 'dos', 'das', 'ten', 'ter', 'St', 'Del',
             'De', 'Van', 'Von', 'Da', 'Di', 'La', 'Le', 'Du', 'Dos', 'Mac', 'Ten'}


def _author(s):
    s = (s or '').strip()
    s = re.sub(r'\s*\((?:eds?|coords?|dir)\.\)', '', s)
    first = s.split(',')[0].strip().rstrip('.')
    first = re.sub(r'\s+et al$', '', first)
    toks = first.split()
    if len(toks) < 2 or not toks[-1][:1].isupper():
        return None
    sur = [toks[-1]]
    i = len(toks) - 2
    while i > 0 and toks[i] in PARTICLES:
        sur.insert(0, toks[i])
        i -= 1
    given = toks[:i + 1]
    ini = ''.join(''.join(p[:1] for p in g.split('-') if p) for g in given if g[:1].isalpha())
    if not ini or not all(c.isupper() for c in ini):
        return None
    return '%s %s' % (' '.join(sur), ini)


def _cover(ctx, start, end, sections, rng, internal):
    import annex313 as AX
    import pages96 as P96
    bc = AX._base(ctx['old1'])
    bc.append(AX.text(82.0, 740.0, 'ÍNDICES', 'Roboto-Light', 35.0, AX.CREAM))
    bc.append(AX.text(82.0, 674.0, 'ÍNDICES Y RUTAS DE LECTURA', 'Roboto-Bold', 45.0, AX.WHITE))
    bc.append(AX.text(82.0, 634.0, 'Seis entradas al atlas además del orden de los capítulos;', 'Roboto-Regular', 19.0, AX.PALE))
    bc.append(AX.text(82.0, 610.0, 'cada número de página es un enlace', 'Roboto-Regular', 19.0, AX.PALE))
    desc = {'Rutas de lectura': 'veinte itinerarios temáticos, paso a paso',
            'Índice ordinal de láminas': 'todas las páginas en su orden, con el tipo de afirmación',
            'Índice analítico de materias': 'materias y subentradas; en negrita, las páginas principales',
            'Índice de fármacos e intervenciones': 'por denominación común, y las intervenciones no farmacológicas',
            'Índice de estudios, escalas y guías': 'ensayos, cohortes, escalas, criterios, guías y organismos',
            'Índice de autores': 'autores nombrados en el texto y primer autor de cada fuente'}
    for k, (ttl, _f) in enumerate(sections):
        y = 556.0 - 50 * k
        a, z = rng[ttl]
        pp = ('p. %d' % a) if a == z else ('pp. %d–%d' % (a, z))
        bc.append(AX.text(82.0, y, pp, 'Roboto-Bold', 14, AX.CREAM))
        bc.append(AX.text(196.0, y, ttl, 'Roboto-Medium', 16, AX.WHITE))
        bc.append(AX.text(196.0, y - 19, desc[ttl], 'Roboto-Regular', 12.5, AX.PALE))
        internal.setdefault(start, []).append(((80.0, y - 24, 560.0, y + 17), 'PG%d' % a))
    bc.append(AX.text(82.0, 189.0, 'Fernando José Segovia Vera', 'Roboto-Medium', 22.0, AX.WHITE))
    bc.append(AX.text(82.0, 157.0, 'Índices del Atlas clínico-geométrico del espectro afectivo · %s · %s' % (AX.VERSION, AX.FECHA),
                      'Roboto-Regular', 13.0, AX.PALE))
    note = ('Los encabezamientos siguen un vocabulario controlado; las páginas remiten al texto de cada lámina. Los índices van '
            'al final del libro, tras la bibliografía; la p. 2 y la guía de lectura (p. 3) remiten aquí.')
    for k, ln in enumerate(AX._wrap(note, 'Roboto-Regular', 12.0, 470)):
        bc.append(AX.text(82.0, 125.0 - 16 * k, ln, 'Roboto-Regular', 12.0, AX.PALE))
    AX._folio(bc, start)
    return P96.light_cover(bc, '', '')
