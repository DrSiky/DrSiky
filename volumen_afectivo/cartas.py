"""Volumen «Cartas vitales de curso»: python3 cartas.py trabajo/ salida.pdf"""
import json
import os
import sys
from reportlab.pdfgen import canvas
import motor as M
import bipolares
import depresivas
import preliminares as P
from replay import register_fonts

AQ = os.path.dirname(os.path.abspath(__file__))

T1, T2, T3 = 'Depresión unipolar: curso', 'Depresión unipolar: formas y etapas', 'Depresión unipolar: tratamiento'
T4, T5, T6, T7 = 'Ciclotimia y trastorno bipolar: curso', 'Inducción, periparto y edades', 'Trastorno bipolar: litio y anticonvulsivos', 'Trastorno bipolar: antipsicóticos'
T8 = 'Trastorno bipolar: resistencia'
ORDEN = [(T1, ['B01', 'B02', 'B03', 'recurrencia', 'doce', 'residuo', 'distimia']),
         (T2, ['melancolia', 'psicotica', 'atipica', 'mixta', 'estacional', 'embarazo', 'posparto', 'perimenopausia', 'mayor', 'alcohol']),
         (T3, ['resistencia', 'esketamina', 'tec', 'mantenimiento']),
         (T4, ['B12', 'B04a', 'B04b', 'B05a', 'B05b', 'B06a', 'B06b', 'B07', 'B08', 'B09', 'B10']),
         (T5, ['B11', 'B13', 'B14', 'B15', 'B16']),
         (T6, ['B17', 'B20', 'B26', 'B18', 'B30', 'B25']),
         (T7, ['B29', 'B19', 'B21', 'B28', 'B23', 'B22', 'B31', 'B32', 'B24']),
         (T8, ['B27', 'B33', 'B34'])]


def reunir(dir_):
    bi = bipolares.cargar(os.path.join(AQ, 'datos', 'cursos_bipolares.pkl'), dir_ + 'atlas.txt')
    de = {d['clave']: d for d in depresivas.D}
    lista = []
    for parte, ks in ORDEN:
        for k in ks:
            if k[0] == 'B' and k[1].isdigit():
                d = bi.pop(k[1:]); d['atlas'] = 'B'
                d['ref'] = 'Atlas bipolar, p. %d · curso %s' % (d['pag'], k[1:])
            else:
                d = de.pop(k); d['atlas'] = 'D'; d['ref'] = 'Atlas depresivo, p. %d' % d['pag']
            d['parte'] = parte
            d['acc'] = M.CIRUELA if parte.startswith('Depresión') else M.TEAL
            if not any(w[1] and w[0] not in ('dep',) for w in d['weeks'] + [x for x in d.get('ghost') or [] if x]) and not d.get('ambos'):
                d['ptitle'] = d['ptitle'].replace(' (arriba, elevación; abajo, depresión)', '').replace(' (abajo, depresión)', '')
            if k == 'B26':
                d['lh'] = 62
            d['num'] = len(lista) + 1
            lista.append(d)
    assert not bi and not de, (bi.keys(), de.keys())
    return lista


def componer(dir_, salida):
    register_fonts()
    L = reunir(dir_)
    c = canvas.Canvas(salida, pagesize=(M.W, M.H))
    c.setTitle('Cartas vitales de curso: depresión unipolar, ciclotimia y trastorno bipolar')
    c.setAuthor('Fernando José Segovia Vera')
    PRE = 6
    pag = {d['num']: PRE + d['num'] for d in L}
    pag['comp'], pag['fuentes'] = PRE, PRE + len(L) + 1
    g = M.Pag(c)

    def marca(k, t, nivel=0):
        c.bookmarkPage(k); c.addOutlineEntry(t, k, nivel, nivel == 0)
    marca('portada', 'Portada'); P.portada(g, L); c.showPage()
    marca('guia', 'Cómo se lee una carta y siglas'); P.guia(g, 2); c.showPage()
    marca('indice', 'Índice de cartas'); P.indice(g, 3, L, pag); c.showPage()
    marca('mini', 'Índice en miniatura'); P.miniaturas(g, 4, L[:28], 0); c.showPage(); P.miniaturas(g, 5, L[28:], 1); c.showPage()
    marca('comp', 'Un mismo tiempo, varios cursos'); P.comparativa(g, 6, L); c.showPage()
    enlaces, ult = [], None
    for d in L:
        if d['parte'] != ult:
            ult = d['parte']; c.bookmarkPage('parte%d' % d['num']); c.addOutlineEntry(ult, 'parte%d' % d['num'], 0, 1)
        marca('carta%d' % d['num'], '%d · %s' % (d['num'], d['nombre']), 1)
        M.carta(c, d, d['num'], pag[d['num']], len(L)); c.showPage()
        enlaces.append(dict(pagina=pag[d['num']], rect=d['_enlace'], atlas=d['atlas'], destino=d['pag'], num=d['num'], nombre=d['nombre'], parte=d['parte']))
    marca('fuentes', 'Fuentes citadas')
    li = P.listas(L, os.path.join(AQ, 'datos', 'bipolar.json'), dir_ + 'atlas.pdf', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'atlas_depresion'))
    nb = P.bibliografia(c, pag['fuentes'], li)
    P.contraportada(g, L); c.showPage()
    c.save()
    json.dump(enlaces, open(salida[:-4] + '.json', 'w'), ensure_ascii=False)
    for a in M.AVISOS + bipolares.AVISOS:
        print(a)
    print(len(L), 'cartas;', pag['fuentes'] + nb, 'páginas; fuentes', [len(x[2]) for x in li])


if __name__ == '__main__':
    componer(sys.argv[1], sys.argv[2])
