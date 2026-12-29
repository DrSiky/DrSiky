"""Portada, índice de láminas, índice de fármacos y materias y contraportada. Los índices se calculan a partir de las láminas ya compuestas."""
import math
import re
from reportlab.lib.colors import Color
import lienzo as L
from lienzo import Hoja, mezcla, ancho, M0, M1, W, H, CIRUELA, TINTA, GRIS, VINO, OCRE, SALVIA, AZUL, BLANCO, FONDO, REG, MED, NEG, LIG

TITULOS = []  # (página, encabezado, título), tomados de la primera pasada
TEXTO = {}    # página -> texto en minúsculas

PARTES = {1: 'I. La categoría', 4: 'II. Las formas', 9: 'III. Los contextos', 12: 'IV. Las dimensiones', 13: 'V. Causas y mecanismos', 14: 'VI. El curso', 15: 'VII. El tratamiento'}
CAPS = {1: 'Una categoría sin teoría', 2: 'De las dos depresiones a una', 3: 'Heterogeneidad', 4: 'Melancolía', 5: 'Depresión psicótica', 6: 'Depresión persistente', 7: 'Ansiosa, atípica y mixta',
        8: 'Los bordes de la depresión', 9: 'Sexo y vida reproductiva', 10: 'Edades de la vida', 11: 'Cuerpo y sustancias', 12: 'Lo que cruza todas las formas', 13: 'De los genes al acontecimiento',
        14: 'Episodio, recurrencia y cronicidad', 15: 'Cómo leer la evidencia', 16: 'Fármacos y psicoterapia, forma por forma'}

FARMACOS = {'Agomelatina': 'agomelatina', 'Amitriptilina': 'amitriptilina', 'Antidepresivos (conjunto)': 'antidepresivos', 'Aripiprazol': 'aripiprazol', 'Brexanolona': 'brexanolona', 'Bupropión': 'bupropión',
            'Citalopram': r'(?<!es)citalopram', 'Clomipramina': '(?<!desmetil)clomipramina', 'Dextrometorfano': 'dextrometorfano', 'Duloxetina': 'duloxetina', 'Escitalopram': 'escitalopram', 'Esketamina': 'esketamina',
            'Estradiol': 'estradiol', 'Fenelzina': 'fenelzina', 'Fluoxetina': 'fluoxetina', 'Hormona tiroidea': 'tiroidea', 'IMAO': r'\bimao\b|monoaminooxidasa', 'Imipramina': 'imipramina', 'Infliximab': 'infliximab',
            'ISRS': r'\bisrs\b', 'Ketamina': '(?<!es)ketamina', 'Lamotrigina': 'lamotrigina', 'Litio': r'\blitio\b', 'Lorazepam': 'lorazepam', 'Lumateperona': 'lumateperona', 'Lurasidona': 'lurasidona', 'Mifepristona': 'mifepristona', 'Mirtazapina': 'mirtazapina',
            'Moclobemida': 'moclobemida', 'Nortriptilina': 'nortriptilina', 'Olanzapina': 'olanzapina', 'Paroxetina': 'paroxetina', 'Pramipexol': 'pramipexol', 'Psilocibina': 'psilocibina', 'Quetiapina': 'quetiapina',
            'Sertralina': 'sertralina', 'Tranilcipromina': 'tranilcipromina', 'Trazodona': 'trazodona', 'Tricíclicos': 'tricíclico', 'Venlafaxina': '(?<!des)venlafaxina', 'Vortioxetina': 'vortioxetina',
            'Zuranolona': 'zuranolona'}
MATERIAS = {'Adolescencia': 'adolescen', 'Alcohol': 'alcohol', 'Anhedonia': 'anhedonia', 'Ansiedad': 'ansiedad', 'Bipolaridad, paso a': 'bipolar', 'Catatonia': 'cataton', 'CBASP': 'cbasp', 'Chemsex': 'chemsex',
            'Cognición': 'cognici|cognitivo residual|memoria', 'CORE, escala': r'\bcore\b', 'Cortisol': 'cortisol', 'Demencia': 'demencia', 'Desmoralización': 'desmoraliza', 'Distimia': 'distimi',
            'Duelo': 'duelo', 'Embarazo': 'embaraz', 'Enfermedad coronaria': 'coronari|infarto', 'Fiabilidad diagnóstica': r'\bkappa\b', 'Hamilton, escala de': 'hamilton', 'Heredabilidad': 'heredabilidad|gemelos',
            'Inflamación': 'inflama', 'Insomnio': 'insomnio', 'Maltrato': 'maltrato', 'Melancolía': 'melanc', 'Menopausia': 'menopaus', 'Mixtos, rasgos': 'mixt', 'Placebo': 'placebo', 'Posparto': 'posparto|puerper',
            'Psicosis': 'psicótic|psicosis', 'Psicoterapia': 'psicoterapia', 'Recurrencia': 'recurrencia', 'Remisión': 'remisión', 'Retirada del fármaco': 'retirada', 'Serotonina, hipótesis de la': 'serotonina',
            'STAR*D': r'star\*d', 'Suicidio': 'suicid', 'Terapia electroconvulsiva': r'electroconvulsiva|\btec\b', 'Vascular, depresión': 'vascular'}


def _circulo(c, x, t, r, col, a):
    c.saveState()
    c.setFillColor(Color(*col, alpha=a))
    c.setStrokeColor(Color(*col, alpha=min(1, a * 3)))
    c.setLineWidth(1.4)
    c.circle(x, H - t, r, fill=1, stroke=1)
    c.restoreState()


def _hoja_libre(c, n, fondo):
    h = Hoja.__new__(Hoja)
    h.c, h.num = c, n
    h.caja(0, 0, W, H, fondo)
    c.bookmarkPage('P%d' % n)
    return h


FORMAS = [('Melancólica', CIRUELA), ('Psicótica', VINO), ('Mixta', OCRE), ('Ansiosa', AZUL), ('Atípica', SALVIA), ('Persistente', GRIS)]


def _figura(h, x, t, R, col=None, rotulos=True):
    for i, (nom, k) in enumerate(FORMAS):
        a = math.pi * (2 * i / 6 - .5)
        px, py = x + R * .62 * math.cos(a), t + R * .62 * math.sin(a)
        _circulo(h.c, px, py, R * .72, col or k, .13)
        if rotulos:
            h.t(x + R * 1.0 * math.cos(a), t + R * 1.0 * math.sin(a) + 4, nom, NEG, 13, k, 'c')


def portada(c, n):
    h = _hoja_libre(c, n, FONDO)
    c.addOutlineEntry('Portada', 'P%d' % n, 0)
    h.caja(0, 0, W, 10, CIRUELA)
    _figura(h, 850, 424, 200)
    h.t(850, 429, 'depresión mayor', MED, 13, TINTA, 'c')
    h.t(M0 + 24, 292, 'El espectro', NEG, 58, CIRUELA)
    h.t(M0 + 24, 356, 'depresivo mayor', NEG, 58, CIRUELA)
    h.linea(M0 + 26, 388, M0 + 146, 388, VINO, 3)
    h.parrafo(M0 + 26, 424, 440, 'Formas, contextos, curso y tratamiento de las depresiones no maniacodepresivas', REG, 18, 26, GRIS)
    h.t(M0 + 26, 560, 'Fernando José Segovia Vera', MED, 15, TINTA)
    h.t(M0 + 26, 584, 'Diciembre de 2026', REG, 13, GRIS)
    h.t(M0 + 26, 770, 'Obra hermana del Atlas clínico-geométrico del espectro afectivo', REG, 11.5, GRIS)
    c.showPage()


def _filas():
    out, cap = [], None
    for pag, enc, tit in TITULOS:
        m = re.match(r'CAP\. (\d+)', enc)
        if not m:
            continue
        k = int(m.group(1))
        if k != cap:
            if k in PARTES:
                out.append(('parte', 'Parte ' + PARTES[k], pag))
            out.append(('cap', '%d. %s' % (k, CAPS[k]), pag))
            cap = k
        out.append(('lam', ('Síntesis' if 'SÍNTESIS' in enc else tit), pag))
    return out


def _indice(c, n, trozo):
    h = Hoja(c, n, 'ÍNDICE', 'Índice de láminas' + (' (continuación)' if trozo else ''), 'Cada título resume el hallazgo principal de su lámina. Las síntesis cierran los capítulos.', '')
    w = (M1 - M0 - 40) / 2
    alto = {'parte': 27, 'cap': 21, 'lam': 14.6}
    cols, b = [[]], 0
    fs = _filas()
    for i, f in enumerate(fs):
        a = alto[f[0]]
        pide = a + (sum(alto[g[0]] for g in fs[i + 1:i + 3]) if f[0] != 'lam' else 0)
        if b + pide > 640:
            cols.append([])
            b = 0
        cols[-1].append(f)
        b += a
    if len(cols) > 4:
        h.aviso('el índice ocupa %d columnas' % len(cols))
    for j, col in enumerate(cols[trozo * 2:trozo * 2 + 2]):
        x, b = M0 + j * (w + 40), 136
        for k, s, pag in col:
            b += alto[k]
            if k == 'parte':
                h.t(x, b, s.upper(), NEG, 11, VINO)
            elif k == 'cap':
                h.t(x, b, s, NEG, 13, CIRUELA)
            else:
                h.t(x + 14, b, s, REG, 11, TINTA, maxw=w - 44)
                h.t(x + w, b, str(pag), MED, 11, CIRUELA, 'd')
                c.linkRect('', 'P%d' % pag, (x, H - b - 3, x + w, H - b + 10), relative=0)
    c.showPage()


def indice1(c, n):
    _indice(c, n, 0)


def indice2(c, n):
    _indice(c, n, 1)


def materias(c, n):
    h = Hoja(c, n, 'ÍNDICE', 'Índice de fármacos y materias', 'Hasta ocho láminas por entrada, las que más la tratan. En negrita, la principal.', '')
    ent = []
    for grupo, d in (('Fármacos', FARMACOS), ('Materias', MATERIAS)):
        ent.append((grupo, None))
        for nom, pat in d.items():
            tit = {pg: len(re.findall(pat, t.lower())) for pg, _, t in TITULOS}
            v = sorted(((len(re.findall(pat, TEXTO.get(pg, ''))) + 12 * tit.get(pg, 0), -pg) for pg in TEXTO), reverse=True)
            v = [(q, -pg) for q, pg in v if q >= 1][:8]
            if TITULOS and not v:
                h.aviso('sin páginas en el índice: ' + nom)
            if v:
                ent.append((nom, (v[0][1], sorted(pg for _, pg in v))))
    w, paso = (M1 - M0 - 60) / 3, 23.4
    por = math.ceil(len(ent) / 3)
    for i, (nom, v) in enumerate(ent):
        x, b = M0 + (i // por) * (w + 30), 148 + (i % por) * paso
        if v is None:
            h.t(x, b, nom, NEG, 13.5, VINO)
            continue
        h.t(x, b, nom, MED, 11, TINTA)
        z = x + w
        for pg in reversed(v[1]):
            s, f = str(pg), NEG if pg == v[0] else REG
            h.t(z, b, s, f, 11, VINO if f == NEG else GRIS, 'd')
            a = ancho(s, f, 11)
            c.linkRect('', 'P%d' % pg, (z - a - 1, H - b - 3, z + 1, H - b + 10), relative=0)
            z -= a + 7
        if z < x + ancho(nom, MED, 11) + 4:
            h.aviso('índice de materias: %s no cabe' % nom)
    c.showPage()


def contraportada(c, n):
    h = _hoja_libre(c, n, CIRUELA)
    c.addOutlineEntry('Contraportada', 'P%d' % n, 0)
    claro = mezcla(FONDO, .78, CIRUELA)
    _figura(h, 900, 420, 190, FONDO, False)
    h.t(M0 + 24, 250, 'El espectro depresivo mayor', NEG, 34, FONDO)
    h.linea(M0 + 26, 276, M0 + 146, 276, OCRE, 3)
    b = 318
    for s in ('La depresión mayor exige cinco síntomas de nueve y no pregunta de dónde vienen. Bajo ese nombre conviven formas de origen, curso y respuesta distintos que se solapan sin fundirse.',
              'Esta obra las separa, muestra dónde se cruzan y dice con qué grado de evidencia se sostiene cada una. Dieciséis capítulos, de la categoría al tratamiento, con las fuentes originales a la vista.'):
        b = h.parrafo(M0 + 26, b, 530, s, REG, 15, 23, claro) + 14
    h.t(M0 + 26, 760, 'Fernando José Segovia Vera  ·  Diciembre de 2026', MED, 12, claro)
    c.showPage()
