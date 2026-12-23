"""Compila el cuaderno: python3 construir.py salida.pdf"""
import sys

import lienzo as L
from laminas_categoria import LAMINAS


def referencias(c, n):
    h = L.Hoja(c, n, 'BIBLIOGRAFÍA', 'Fuentes de estas láminas',
               'Cada clave remite a un artículo original comprobado en PubMed. Entre corchetes, las páginas en que se cita.',
               'E1 guía  ·  E2 metaanálisis o revisión sistemática  ·  E3 ensayo  ·  E4 cohorte, transversal o post hoc  ·  E5 serie '
               '·  E6 opinión de experto  ·  E7 preclínico')
    b = 152
    for et, pags in sorted(L.USADAS.items(), key=lambda kv: L.REFS[kv[0]]['clave']):
        if not pags:
            continue
        r = L.REFS[et]
        aut = ', '.join(r['autores'][:3]) + (', et al' if len(r['autores']) > 3 else '')
        s = '%s. %s %s. %s;%s%s:%s. doi:%s. PMID %s. [%s]' % (
            aut, r['titulo'], r['revista'], r['anyo'], r['vol'], '(%s)' % r['num'] if r['num'] else '', r['pags'], r['doi'],
            r['pmid'], ', '.join(map(str, pags)))
        h.t(L.M0, b, r['clave'], L.NEG, 11.5, L.VINO)
        b1 = h.parrafo(L.M0 + 52, b, L.M1 - L.M0 - 52, s, L.REG, 11.5, 16)
        c.linkURL('https://doi.org/' + r['doi'], (L.M0, L.H - b1 + 8, L.M1, L.H - b + 12), relative=0)
        b = b1 + 10
    c.showPage()


def main(ruta):
    c = L.nuevo(ruta, 'El espectro depresivo mayor')
    for i, f in enumerate(LAMINAS):
        f(c, i + 1)
    referencias(c, len(LAMINAS) + 1)
    c.save()
    if L.AVISOS:
        print('\n'.join(L.AVISOS))
        sys.exit(1)
    print('Compilado sin desbordamientos:', ruta)


if __name__ == '__main__':
    main(sys.argv[1])
