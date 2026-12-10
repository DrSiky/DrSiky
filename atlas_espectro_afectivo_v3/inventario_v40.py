"""Fase 0 del plan de consolidación: inventario de las láminas de contenido de la v3.15.1 (pp. 3–172).

Uso: python3 -I inventario_v40.py ATLAS_..._v3_15_1.pdf
Salida: INVENTARIO_v4_0.tsv (para el código de la fase 1) e INVENTARIO_v4_0.md (lectura).
Todo se mide sobre el PDF, salvo el capítulo de destino y las propuestas de densificación, que proceden del plan
(secciones 3 y 7, con la numeración de la v3.15 desplazada +2 a partir de la p. 126 por los pliegos de asenapina).
"""
import re, sys, collections
import pdfplumber

# Capítulo de destino (plan, sección 3), en páginas de la v3.15.1.
CAPS = [((3, 3), '0', 'Guía de lectura'), ((4, 7), '1', 'Gramática, historia y fenomenología'),
        ((8, 12), '2', 'El espectro bipolar'), ((13, 17), '3', 'Modelos de la enfermedad'),
        ((18, 28), '1', 'Gramática, historia y fenomenología'), ((29, 41), '4', 'Mixticidad'),
        ((42, 55), '5', 'Evaluación y diagnóstico diferencial'), ((56, 81), '6', 'Curso, polaridad y residuo'),
        ((82, 84), '7', 'Riesgo y estadificación'), ((85, 98), '8', 'Moduladores'),
        ((99, 104), '9', 'Poblaciones especiales'), ((105, 112), '10', 'Biología y marcadores'),
        ((113, 124), '11', 'Leer la evidencia y las guías'), ((125, 125), '12', 'Eficacia por fase'),
        ((126, 127), '14', 'Monografías farmacológicas'), ((128, 135), '12', 'Eficacia por fase'),
        ((136, 148), '13', 'Exposición y seguridad'), ((149, 157), '15', 'Cursos farmacológicos'),
        ((158, 166), '16', 'Resistencia y suicidio'), ((167, 172), 'Ap.', 'Lecturas, glosario y método')]

# Plan, sección 7 (numeración v3.15 → v3.15.1) y sección 3 (agrupaciones: «reordenar y completar», sin fusionar).
DENS = {}
for pp, txt in [((10, 11, 24, 26, 27, 28), 'gráfico con las cifras ya citadas; viñeta fenomenológica; banda temporal del concepto'),
                ((30, 33, 34, 41), 'completar el hueco inferior'),
                ((32,), 'cronología de las definiciones (Kraepelin, Koukopoulos, DSM-5, ICD-11)'),
                ((35,), 'termómetro de discrepancia'), ((40,), 'material para la síntesis del capítulo 4'),
                ((54,), 'estabilidad diagnóstica del esquizoafectivo a lo largo del seguimiento'),
                ((67, 68, 74, 79, 81), 'curvas redibujadas de cifras publicadas; recuadro «cómo se mide»'),
                ((82, 83), 'trayectoria ilustrativa de la descendencia de alto riesgo por estadios'),
                ((85, 86, 87), 'banda temporal de los antidepresivos; enlace con el modelo de Fountoulakis'),
                ((93,), 'completar el hueco inferior'), ((98,), 'datos de chemsex de la p. 95'),
                ((99, 101, 103, 104), 'tabla de ajuste de dosis y monitorización por edad, fechada'),
                ((105, 108, 111, 112), 'esquema de mecanismo, marcado como hipótesis'),
                ((116,), 'explicación del termómetro de discrepancia para todo el libro'),
                ((139, 141, 142), 'completar el hueco inferior'),  # el plan decía «receptorama en la 142», pero esa lámina es la de carga metabólica; el receptorama ya está en la p. 136 (v3.15.1)
                ((146,), 'caso rellenado como ejemplo'), ((163, 165), 'completar el hueco inferior')]:
    for p in pp:
        DENS[p + 2 if p > 125 else p] = txt
GRUPO = {24: 'fenomenología, con pp. 26–27', 26: 'fenomenología, con pp. 24 y 27', 27: 'fenomenología, con pp. 24 y 26',
         11: 'propuesta de experto junto a la p. 8', 8: 'recibe la p. 11 como propuesta de experto',
         30: 'definiciones, con p. 32', 32: 'genealogía, con p. 30', 33: 'correlatos, con p. 34', 34: 'subumbral, con p. 33',
         40: 'pasa a la síntesis del cap. 4', 108: 'neuroimagen, con p. 111', 111: 'neuroimagen, con p. 108',
         168: 'auditoría al anexo', 169: 'auditoría al anexo'}
for p in range(69, 74): GRUPO[p] = 'polaridad predominante: agrupar pp. 69–73 y enlazar con pp. 130–132'
for p in range(85, 90): GRUPO[p] = 'reordenar alrededor del modelo de Fountoulakis; enlazar p. 143'

def funcion(head, title):
    h = head.upper()
    for key, f in [('GUÍA DE LECTURA', 'guía de lectura'), ('LÁMINA LONGITUDINAL', 'curso ilustrativo'), ('CRONOLOGÍA DE ATRIBUCIÓN', 'curso ilustrativo'),
                   ('MONOGRAFÍA', 'monografía'), ('SÍNTESIS', 'síntesis'), ('ÍNDICE', 'índice'),
                   ('REFERENCIA', 'referencia'), ('AUDITORÍA', 'método'), ('CORRECCIONES', 'método'),
                   ('MÉTODO', 'método'), ('GUÍA', 'guías'), ('OPINIÓN DE EXPERTO', 'opinión de experto'),
                   ('GHAEMI', 'opinión de experto'), ('CRITERIOS', 'criterios formales'), ('RESUMEN OPERATIVO', 'criterios formales'),
                   ('HISTORIA', 'historia'), ('GENEALOGÍA', 'historia'), ('MODELO', 'modelos'), ('TRANSDIAGNÓSTICO', 'modelos'),
                   ('FENOMENOLOG', 'fenomenología'), ('PERFILES', 'fenomenología'), ('DIFERENCIAL', 'diagnóstico diferencial'),
                   ('EVALUACIÓN', 'evaluación'), ('FICHAS', 'fichas'), ('REGISTRO', 'herramienta clínica')]:
        if key in h: return f
    return 'desarrollo'

def main(pdfpath):
    rows = []
    with pdfplumber.open(pdfpath) as pdf:
        for i in range(2, 172):
            pg = pdf.pages[i]; H = pg.height
            ws = pg.extract_words(extra_attrs=['size'])
            lines = collections.defaultdict(list)
            for w in ws: lines[round(w['top'])].append(w)
            ks = sorted(lines)
            line = lambda k: ' '.join(w['text'] for w in sorted(lines[k], key=lambda w: w['x0']))
            head = line(ks[0]).replace('ATLAS CLÍNICO-GEOMÉTRICO ', ''); tag = line(ks[1])
            top = [w for w in ws if w['top'] < 140]; mx = max(w['size'] for w in top)
            title = ' '.join(w['text'] for w in sorted([w for w in top if abs(w['size'] - mx) < .5], key=lambda w: (round(w['top']), w['x0'])))
            body = [w for w in ws if 60 < w['top'] < 790]
            ft = max(w['bottom'] for w in body) / H
            gr = [o['bottom'] for o in pg.lines + pg.curves + pg.rects if o['bottom'] < 790 and o['bottom'] - o['top'] < 700]
            fg = max(gr) / H if gr else 0
            fin = max(ft, fg)
            generic = tag.startswith('F criterio formal')
            pills = '' if generic else ''.join(sorted(set(re.findall(r'(?:^|\|\s)([FEIHG])(?:/[FEIHG])?\s·', tag)), key='FEIHG'.index))
            txt = pg.extract_text() or ''
            refs = set(re.findall(r'\b([PDLN])(\d{1,4})\b', txt))
            n = lambda c: len({r for r in refs if r[0] == c})
            p = i + 1
            cap = next((c, t) for (a, b), c, t in CAPS if a <= p <= b)
            hueco = 'grande' if fin < .67 else 'medio' if fin < .75 else ''
            rows.append(dict(pag=p, cap=cap[0], cap_titulo=cap[1], parte=head.split(' · ')[0], cabecera=head, titulo=title,
                             funcion=funcion(head, title), pastillas=pills or '(en bloques)', palabras=len(body),
                             fin_pct=round(fin * 100), hueco=hueco, P=n('P'), D=n('D'), L=n('L'), N=n('N'),
                             agrupar=GRUPO.get(p, ''), densificar=DENS.get(p, '')))
    cols = list(rows[0])
    with open('INVENTARIO_v4_0.tsv', 'w') as f:
        f.write('\t'.join(cols) + '\n')
        for r in rows: f.write('\t'.join(str(r[c]) for c in cols) + '\n')
    md(rows)

def md(rows):
    o = ['# Inventario de láminas · v3.15.1 → v4.0', '',
         'Fase 0 del plan de consolidación. Corte: 29-nov-2026. Generado por `inventario_v40.py` sobre el PDF de la v3.15.1 (pp. 3–172); la tabla completa, legible por el código de la fase 1, está en `INVENTARIO_v4_0.tsv`.', '',
         '## Cómo se lee', '',
         '- **Cap.**: capítulo de destino según la sección 3 del plan. Los pliegos de asenapina (pp. 126–127) van al capítulo 14 de monografías.',
         '- **Función**: papel de la lámina en el argumento, asignado por su cabecera; es una primera clasificación que se revisa al reordenar en la fase 1.',
         '- **Pastillas**: tipos de afirmación declarados en la línea de pastillas de la lámina (F criterio formal, E hallazgo empírico, I interpretación, H hipótesis, G geometría editorial). «(en bloques)» indica que la lámina las declara bloque a bloque y no en la cabecera.',
         '- **Fin**: altura, en % de la página, del elemento más bajo del cuerpo (texto o gráfico, sin el pie). Hueco grande: < 67 %; medio: 67–74 %.',
         '- **P/D/L**: claves distintas citadas en la lámina (artículos, fichas del anexo, libros).',
         '- **Agrupar**: reordenación prevista en la sección 3, que ahora se lee como «reordenar y completar», sin fusionar láminas.',
         '- **Densificar**: qué añadir según la sección 7 del plan.', '']
    c = collections.Counter(r['hueco'] for r in rows); fn = collections.Counter(r['funcion'] for r in rows)
    o += ['## Resumen', '',
          f'- Láminas inventariadas: {len(rows)}, incluidas la guía de lectura (p. 3) y los dos pliegos de asenapina.',
          f'- Hueco grande: {c["grande"]} láminas; hueco medio: {c["medio"]}. La medición toma el elemento más bajo de cualquier columna, texto o gráfico; la estimación inicial del plan (41 y 36) usaba una medida más gruesa, y esta es la que se usará en la fase 4.',
          '- Funciones: ' + '; '.join(f'{k} {v}' for k, v in fn.most_common()) + '.', '']
    o += ['## Láminas por capítulo de destino', '']
    order = ['0'] + [str(i) for i in range(1, 17)] + ['Ap.']
    for cap in order:
        rs = [r for r in rows if r['cap'] == cap]
        if not rs:
            o += [f'### Cap. {cap} · ' + {'3': 'Modelos de la enfermedad', '14': 'Monografías farmacológicas'}.get(cap, ''), '', 'Sin láminas todavía.', '']; continue
        o += [f'### Cap. {cap} · {rs[0]["cap_titulo"]} ({len(rs)} láminas)', '',
              '| Pág. | Título | Función | Pastillas | Palabras | Fin | P/D/L | Agrupar / densificar |', '|---|---|---|---|---|---|---|---|']
        for r in rs:
            fin = f'{r["fin_pct"]} %' + (f' ({r["hueco"]})' if r['hueco'] else '')
            ad = ' · '.join(x for x in (r['agrupar'], r['densificar']) if x)
            o.append(f'| {r["pag"]} | {r["titulo"]} | {r["funcion"]} | {r["pastillas"]} | {r["palabras"]} | {fin} | {r["P"]}/{r["D"]}/{r["L"]} | {ad} |')
        o.append('')
    open('INVENTARIO_v4_0.md', 'w').write('\n'.join(o) + '\n')

if __name__ == '__main__':
    main(sys.argv[1])
