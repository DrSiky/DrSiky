"""Fichas bibliográficas de las claves citadas: atlas bipolar (P, N, L, D) y atlas depresivo (U, N)."""
import json
import os
import re
import sys
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQ, '..', 'atlas_espectro_afectivo_v3')]
import breviario as BR

METODO = {'N1': ('American Psychiatric Association. DSM-5-TR: actualización y cambios en el trastorno bipolar I y II (fichas oficiales).', 'psychiatry.org'),
          'N2': ('American Psychiatric Association. Persistent Depressive Disorder (ficha oficial del DSM-5-TR).', 'psychiatry.org'),
          'N3': ('Organización Mundial de la Salud. Clinical Descriptions and Diagnostic Requirements for ICD-11 Mental, Behavioural and Neurodevelopmental Disorders (CDDR). Ginebra: OMS; 2024.', 'ISBN 978-92-4-007726-3'),
          'N4': ('National Academies of Sciences, Engineering, and Medicine. Selected Health Conditions and Likelihood of Improvement with Treatment. 2019 (reproduce los criterios del DSM-5).', 'NBK559511'),
          'N5': ('NICE. Bipolar disorder: assessment and management. Clinical guideline CG185.', 'nice.org.uk/guidance/cg185'),
          'N6': ('Veterans Affairs Canada. Entitlement Eligibility Guidelines: Bipolar and Related Disorders. Revisión de 2025 (criterios derivados del DSM-5-TR).', 'veterans.gc.ca')}
DOSIER = {'D01': ('Litio', 849, 864), 'D02': ('Valproato', 865, 880), 'D03': ('Carbamazepina', 881, 896), 'D04': ('Lamotrigina', 897, 912),
          'D05': ('Quetiapina', 913, 928), 'D06': ('Lurasidona', 929, 944), 'D07': ('Olanzapina y olanzapina-fluoxetina', 945, 962),
          'D08': ('Risperidona y paliperidona', 963, 993), 'D09': ('Aripiprazol', 994, 1009), 'D10': ('Cariprazina', 1010, 1025),
          'D11': ('Asenapina', 1026, 1041), 'D12': ('Ziprasidona', 1042, 1057), 'D13': ('Haloperidol', 1058, 1068)}


def bipolar(datos, atlas_pdf):
    """clave -> (texto, identificador)"""
    d = json.load(open(datos))
    out = {}
    for r in d['refs']:
        k, t, au, ci, doi, pm = r[:6]
        out[BR.norm(k)] = ('%s. %s %s' % (au.rstrip('.'), t, ci), 'PMID %s' % pm if pm else '')
    for k, (t, ci, pm) in BR.parse_atlas_bib(atlas_pdf, d['bib'][0] + 1, d['bib'][1]).items():
        if pm and ' et al. ' in ci:
            au, r = ci.split(' et al. ', 1)
            s = '%s et al. %s %s' % (au, t, r)
        elif 'Libro, sin registro' in ci:
            s = '%s %s' % (t, ci.replace(' Libro, sin registro en PubMed.', ''))
        else:
            s = '%s %s' % (t, ci)
        out.setdefault(k, (s.strip(), 'PMID %s' % pm if pm else ''))
    out.update(METODO)
    for k, (n, a, z) in DOSIER.items():
        out[k] = ('%s. Dosier monográfico del autor, con sus fuentes primarias, en el anexo del atlas bipolar, pp. %d–%d.' % (n, a, z), '')
    return out


def depresivo(dir_):
    sys.path.insert(0, dir_)
    import lienzo
    out = {}
    for v in lienzo.REFS.values():
        au = v['autores']
        a = ', '.join(au[:3]) + (' et al' if len(au) > 3 else '')
        vol = '%s;%s%s%s' % (v['anyo'], v['vol'], '(%s)' % v['num'] if v['num'] else '', ':' + v['pags'] if v['pags'] else '')
        out[v['clave']] = ('%s. %s %s. %s.' % (a, v['titulo'], v['revista'], vol.rstrip(';')), 'PMID %s' % v['pmid'] if v.get('pmid') else '')
    for v in lienzo.NORMAS.values():
        out[v['clave']] = (v['txt'], v.get('url', '').replace('https://', '').replace('www.', ''))
    return out


def claves(s, fam):
    """Claves de una familia de letras, con los intervalos «P341–P352» desplegados."""
    out = set()
    for m in re.finditer(r'\b([%s])(\d{1,4})\b(?:–([%s]?)(\d{1,4})\b)?' % (fam, fam), s):
        p, a, b = m.group(1), m.group(2), m.group(4)
        n = len(a)
        out.add(p + a)
        if b and (m.group(3) or p) == p and 0 < int(b) - int(a) < 60 and len(b) == n:
            out |= {p + str(k).zfill(n) for k in range(int(a), int(b) + 1)}
    return out


def orden(k):
    return 'PULND'.index(k[0]), int(k[1:])
