"""Compila la obra: python3 construir.py salida.pdf"""
import os
import re
import sys

import lienzo as L
import laminas_marco as M
from laminas_marco import contraportada, indice1, indice2, materias, portada
from laminas_categoria import clases, combinaciones, criterios, ejes, neurotica, perfiles
from laminas_criterio import duelo, escalas, fiabilidad, manuales, separar, umbral
from laminas_sintesis import guia, sintesis1, sintesis2, sintesis3
from laminas_melancolia import core, cortisol, expediente, respuesta, sintesis4, transicion
from laminas_psicotica import agudo, frecuencia, mifepristona, recaida, riesgos, sintesis5
from laminas_persistente import cbasp, cronicas, cronicofarmaco, diezanos, sintesis6, subafectiva
from laminas_mixta import ansiosa, atipica, inmunometabolica, mixtacriterio, mixtaensayos, sintesis7
from laminas_bordes import bajoumbral, desmoralizacion, doceanos, prolongado, sintesis8, subumbral
from laminas_reproductiva import diferencia, embarazo, perimenopausia, perinatal, posparto, premenstrual, sintesis9
from laminas_edades import demencia, inicio, jovenes, mayores, sintesis10, suicidioedad, vascular
from laminas_cuerpo import alcohol, antiinflamatorio, chemsex, cuerpotrata, inducida, inflamacion, medica, sintesis11
from laminas_evidencia import conjunto, dejar, dosis, estrella, gravedadini, hamilton, magnitud, mantener, publicacion, retirar, sintesis15, trimodal
from laminas_tratamiento import (agomelatina, anadir, cabeza, costes, duloxetina, eleccion, esketamina, farmacogenetica, imao, investigacion, lamotrigina, matriz, mirtazapina, psilocibina, sintesis16,
                                 subtipos, terapias, trazodona, triciclicos, tricensayos, vortioxetina)
from laminas_curso import buenfinal, conversion, duracion, poblacion, progresion, recurrir, residuo, sintesis14, suicidio
from laminas_genes import herencia, candidato, genoma, acontecimiento, maltrato, serotonina, biotipos, imagen, sintesis13
from laminas_cruces import anhedonia, catatonia, cognicion, estacional, psicomotor, sintesis12, sueno, transversal, vivida

LAMINAS = [portada, guia, indice1, indice2,
           combinaciones, criterios, manuales, fiabilidad, umbral, duelo, sintesis1,
           separar, neurotica, sintesis2,
           perfiles, escalas, clases, ejes, sintesis3,
           core, transicion, cortisol, respuesta, expediente, sintesis4,
           frecuencia, riesgos, agudo, recaida, mifepristona, sintesis5,
           cronicas, diezanos, subafectiva, cronicofarmaco, cbasp, sintesis6,
           ansiosa, atipica, inmunometabolica, mixtacriterio, mixtaensayos, sintesis7,
           subumbral, doceanos, bajoumbral, desmoralizacion, prolongado, sintesis8,
           diferencia, premenstrual, perinatal, embarazo, posparto, perimenopausia, sintesis9,
           inicio, jovenes, suicidioedad, vascular, demencia, mayores, sintesis10,
           medica, cuerpotrata, inflamacion, antiinflamatorio, inducida, alcohol, chemsex, sintesis11,
           transversal, anhedonia, psicomotor, catatonia, cognicion, sueno, estacional, vivida, sintesis12,
           herencia, candidato, genoma, acontecimiento, maltrato, serotonina, biotipos, imagen, sintesis13,
           poblacion, duracion, recurrir, residuo, progresion, conversion, suicidio, buenfinal, sintesis14,
           magnitud, publicacion, hamilton, gravedadini, trimodal, dosis, estrella, mantener, retirar, dejar, conjunto, sintesis15,
           eleccion, matriz, subtipos, costes, triciclicos, tricensayos, imao, mirtazapina, trazodona, vortioxetina, agomelatina, duloxetina, esketamina, terapias, anadir,
           lamotrigina, cabeza, psilocibina, farmacogenetica, investigacion, sintesis16,
           materias]


def referencias(c, n):
    """Bibliografía a dos columnas; añade páginas hasta agotar las fuentes citadas."""
    filas = []
    for et, pags in L.USADAS.items():
        d = ', '.join(map(str, sorted(pags)))
        if et in L.NORMAS:
            r = L.NORMAS[et]
            filas.append((r['clave'], '%s [%s]' % (r['txt'], d), r['url']))
            continue
        r = L.REFS[et]
        aut = ', '.join(re.sub(r'^[A-ZÑ]{4,}\b', lambda m: m.group().title(), a) for a in r['autores'][:3]) + (', et al' if len(r['autores']) > 3 else '')
        filas.append((r['clave'], ('%s. %s %s. %s;%s%s:%s.%s PMID %s. [%s]' % (
            aut, r['titulo'], r['revista'], r['anyo'], r['vol'], '(%s)' % r['num'] if r['num'] else '', r['pags'], ' doi:%s.' % r['doi'] if r['doi'] else '',
            r['pmid'], d)).replace(':. doi', '. doi').replace(';. doi', '. doi'),
            'https://doi.org/' + r['doi'] if r['doi'] else 'https://pubmed.ncbi.nlm.nih.gov/%s/' % r['pmid']))
    filas.sort()
    w = (L.M1 - L.M0 - 30) / 2
    h, col, b = None, 0, 0
    for k, s, url in filas:
        lineas = L.partir(s, L.REG, 11, w - 46)
        if h is None or b + 15 * len(lineas) > 782:
            if h is not None and col == 0:
                col, b = 1, 150
            else:
                if h is not None:
                    c.showPage()
                    n += 1
                h = L.Hoja(c, n, 'BIBLIOGRAFÍA', 'Fuentes', 'Los artículos se han comprobado en PubMed. Entre corchetes, las páginas en que se '
                           'cita cada fuente.', '')
                col, b = 0, 150
        x = L.M0 + col * (w + 30)
        h.t(x, b, k, L.NEG, 11, L.VINO)
        b1 = h.parrafo(x + 46, b, w - 46, s, L.REG, 11, 15)
        c.linkURL(url, (x, L.H - b1 + 8, x + w, L.H - b + 12), relative=0)
        b = b1 + 9
    c.showPage()
    return n + 1


def componer(ruta):
    L.USADAS.clear()
    L.AVISOS.clear()
    c = L.nuevo(ruta, 'El espectro depresivo mayor')
    for i, f in enumerate(LAMINAS):
        f(c, i + 1)
    contraportada(c, referencias(c, len(LAMINAS) + 1))
    c.save()


def main(ruta):
    """Dos pasadas: la primera reúne títulos y textos para los índices."""
    L.PAG.update({f.__name__: i + 1 for i, f in enumerate(LAMINAS)})
    titulos, textos, hoja, t = [], {}, L.Hoja.__init__, L.Hoja.t

    def inicio(self, c, num, parte, titulo, entradilla, fuentes):
        titulos.append((num, parte, titulo))
        hoja(self, c, num, parte, titulo, entradilla, fuentes)

    def escribir(self, x, base, s, *a, **k):
        if self.num <= L.PAG['sintesis16'] and self.num > L.PAG['indice2'] and base != 32:
            textos[self.num] = textos.get(self.num, '') + ' ' + s.lower()
        return t(self, x, base, s, *a, **k)

    L.Hoja.__init__, L.Hoja.t = inicio, escribir
    try:
        componer(os.devnull)
    finally:
        L.Hoja.__init__, L.Hoja.t = hoja, t
    M.TITULOS[:] = [q for q in titulos if q[0] in textos]
    M.TEXTO.update(textos)
    componer(ruta)
    if L.AVISOS:
        print('\n'.join(L.AVISOS))
        sys.exit(1)
    print('Compilado sin desbordamientos:', ruta)


if __name__ == '__main__':
    main(sys.argv[1])
