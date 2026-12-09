# Reincrusta en los HTML del atlas nosológico (público y privado) los cuatro PDF de la ficha mapa_integr y actualiza la ficha.
# Uso: python3 reincrustar_html.py entrada.html salida.html  (ajustar R() y la lista new a cada versión)
import json,base64,sys,re
src,dst=sys.argv[1:3]
D='/mnt/project-files/atlas/espectro_afectivo/v40/'
s=open(src,encoding='utf-8').read()
dec=json.JSONDecoder()
k=s.find('{"id":"mapa_integr"')
assert k>0 and s.count('{"id":"mapa_integr"')==1
node,end=dec.raw_decode(s,k)
def R(t):
    for a,b in [('v4.4','v4.23'),('865','864'),('05-12-2026','07-12-2026'),('5 de diciembre','7 de diciembre'),('v1.4','v1.5'),
                ('126 pp.','110 pp.'),('128 pp.','113 pp.'),('126 páginas','110 páginas'),('128 páginas','113 páginas')]:
        t=t.replace(a,b)
    return t
node['n']=R(node['n']); node['desc']=R(node['desc'])
node['feats']=[R(f) for f in node['feats']]; node['refs']=[R(r) for r in node['refs']]
node['sec'][0]['x']=R(node['sec'][0]['x'])
note=R(node['note']); i=note.index('Respecto a la v4.1'); j=note.index('Lo que el documento afirma')
node['note']=note[:i]+('Respecto a la v4.4, revisa el texto capítulo a capítulo (exactitud de cifras y años, remisiones a páginas, '
  'coherencia de claves y prosa), redacta la idea principal de cada lámina en las síntesis ampliadas y revisa la bibliografía, '
  'en la que unifica las fichas duplicadas. ')+note[j:]
_t=json.dumps({k:v for k,v in node.items() if k!='note'},ensure_ascii=False); assert 'v4.4' not in _t, _t[_t.find('v4.4')-200:_t.find('v4.4')+30]
s=s[:k]+json.dumps(node,ensure_ascii=False,separators=(',',':'))+s[end:]
j0=s.find('"mapa_integr":[[')+len('"mapa_integr":'); docs,j1=dec.raw_decode(s,j0)
b=lambda f: base64.b64encode(open(D+f,'rb').read()).decode()
new=[['Breviario ilustrado · Breviario del espectro afectivo v1.5 (110 pp.)',b('BREVIARIO_ESPECTRO_AFECTIVO_v1_5.pdf')],
     ['Breviario de texto · Breviario del espectro afectivo v1.5 (113 pp.)',b('BREVIARIO_ESPECTRO_AFECTIVO_v1_5_texto.pdf')],
     ['Atlas integral · Atlas clínico-geométrico del espectro afectivo v4.23 (864 pp.)',b('ATLAS_v4_23.pdf')],
     ['Cartas vitales de curso · las 37 cartas reunidas, v4.23 (40 pp.)',b('CARTAS_VITALES_CURSO_v4_23.pdf')]]
assert len(docs)==4
s=s[:j0]+json.dumps(new,separators=(',',':'))+s[j1:]
open(dst,'w',encoding='utf-8').write(s)
print(dst,len(s))
