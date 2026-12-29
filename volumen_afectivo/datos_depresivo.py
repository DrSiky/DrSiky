"""Vuelca el contenido del atlas depresivo (títulos, entradillas, prosa, conclusiones, síntesis y paneles) a datos/depresivo.json."""
import json
import os
import sys
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQ, '..', 'atlas_depresion'))
import lienzo as L
import laminas_sintesis as LS
import construir as C

D = {}


def envolver(cls, nombre, f):
    viejo = getattr(cls, nombre)

    def nuevo(self, *a, **k):
        f(self, *a, **k)
        return viejo(self, *a, **k)
    setattr(cls, nombre, nuevo)


def ini(self, c, num, parte, titulo, entradilla, fuentes):
    D[num] = dict(p=num, parte=parte, titulo=titulo, entradilla=entradilla, fuentes=fuentes, prosa=[], concl=[], franja=None, paneles=[], sintesis=None)


envolver(L.Hoja, '__init__', ini)
envolver(L.Hoja, 'columna', lambda s, x0, t0, x1, t1, b, *a, **k: D[s.num]['prosa'].extend([list(q) for q in b]) or D[s.num].__setitem__('col', [x0, t0, x1, t1]))
envolver(L.Hoja, 'conclusiones', lambda s, t0, t1, it: D[s.num]['concl'].extend([list(q) for q in it]) or D[s.num].__setitem__('ct', t0))
envolver(L.Hoja, 'franja', lambda s, ti, te, ev, fu, *a, **k: D[s.num].__setitem__('franja', [ti, te, ev, fu]))
envolver(L.Hoja, 'panel', lambda s, x0, t0, x1, t1, ti=None: D[s.num]['paneles'].append([x0, t0, x1, t1, ti]))
si = LS.sintesis


def sint(c, n, parte, titulo, entradilla, tesis, grupos, fuentes, *a, **k):
    r = si(c, n, parte, titulo, entradilla, tesis, grupos, fuentes, *a, **k)
    D[n]['sintesis'] = dict(tesis=tesis, grupos=grupos)
    return r


for m in list(sys.modules.values()):
    if getattr(m, 'sintesis', None) is si:
        m.sintesis = sint
C.main(sys.argv[1])
json.dump([D[k] for k in sorted(D)], open(os.path.join(AQ, 'datos', 'depresivo.json'), 'w'), ensure_ascii=False, indent=1, default=str)
print(len(D), sum(1 for d in D.values() if d['sintesis']))
