"""Descarga de PubMed los datos bibliográficos de fuentes_lista.txt y los guarda en fuentes.json.

Cada línea de la lista es «etiqueta|PMID». Se comprueba que el primer autor y el año de la etiqueta coinciden con el
registro; las discrepancias se imprimen para corregirlas a mano."""
import json
import re
import time
import unicodedata
import urllib.request

U = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id='


def plano(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.replace('Ø', 'O').replace('ø', 'o'))
                   if unicodedata.category(c) != 'Mn').lower()


def main():
    filas = [l.strip().split('|') for l in open('fuentes_lista.txt', encoding='utf-8') if l.strip()]
    out = {}
    for i in range(0, len(filas), 80):
        lote = filas[i:i + 80]
        with urllib.request.urlopen(U + ','.join(p for _, p in lote), timeout=50) as r:
            res = json.load(r)['result']
        for k, (et, pmid) in enumerate(lote):
            d = res[pmid]
            doi = next((a['value'] for a in d['articleids'] if a['idtype'] == 'doi'), '')
            aut = [a['name'] for a in d['authors']]
            anyo = re.search(r'\d{4}', d['pubdate']).group()
            out[et] = dict(clave='U%03d' % (i + k + 1), pmid=pmid, doi=doi, autores=aut, titulo=d['title'],
                           revista=d['source'], anyo=anyo, vol=d['volume'], num=d['issue'], pags=d['pages'])
            ap = plano(et.split(' ')[0] if not et.startswith('van ') and not et.startswith('von ') else ' '.join(et.split()[:2]))
            if ap not in plano(aut[0] if aut else '') or anyo not in et:
                print('REVISAR', et, '|', aut[:1], anyo, d['title'][:80])
        time.sleep(0.5)
    json.dump(out, open('fuentes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(out), 'registros; sin DOI:', [k for k, v in out.items() if not v['doi']])


if __name__ == '__main__':
    main()
