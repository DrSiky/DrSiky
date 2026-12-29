"""Cartas vitales del atlas bipolar: secuencias, cifras y comentarios de las láminas de curso, listos para el motor de dibujo."""
import os
import pickle
import re
import subprocess
import sys
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQ, '..', 'atlas_espectro_afectivo_v3'))
import pages100 as P100

MIXC, MIXL = (0.47, 0.37, 0.56), (0.78, 0.71, 0.84)
CAL = 'Las semanas de cada polo y de cada nivel de gravedad reproducen P01'
ESQ = ('El orden, la forma y la duración de cada episodio son ilustrativos; P01 no cruza polo y gravedad, y el reparto conjunto es del '
       'atlas. Un paciente concreto no tiene por qué parecerse a la carta.')
RITMO = {
    'II': [('Cambios por año (P01, 2003)', 'de estado 3,8 (5,9 en el tipo I); de polaridad, 1,5'),
           ('Duración mediana (P178, 2003)', 'depresión mayor, 13 semanas'),
           ('Intervalo libre mediano (P178)', '42 semanas (50 en el tipo I; p = 0,076)'),
           ('Primer episodio de la vida', 'depresivo en el 63,4 % (P178)'),
           ('Polaridad predominante', 'depresiva, asociada al tipo II y a los intentos de suicidio (P62)'),
           ('Semanas deprimidas por elevada', '37 a 1 (P01); con registro diario, 3,8 a 1 (P467, 2007)')],
    'I': [('Cambios por año (P01, 2003)', 'de estado 5,9 (3,8 en el tipo II); de polaridad, 3,5'),
          ('Duración mediana (P178, 2003)', 'depresión mayor, 12 semanas; manía, 6'),
          ('Intervalo libre mediano (P178)', '50 semanas (42 en el tipo II; p = 0,076)'),
          ('Primer episodio de la vida', 'depresivo en el 60,7 % (P178)'),
          ('Polaridad predominante', 'maníaca, asociada al tipo I (P62, 2014)'),
          ('Semanas deprimidas por elevada', '3 a 1 (P01); con registro diario, 2,9 a 1 (P467, 2007)')]}
MIXTO = {k: [('Semanas cicladas o mixtas (P01, 2003)', a), ('Episodio ciclado o mixto (P178, 2003)', b),
             ('Rasgos mixtos DSM-5 (P224, 2018)', c),
             ('Síntomas maníacos en la depresión', '76,1 % de los episodios (P179) y dos tercios en STEP-BD (P689)'),
             ('A lo largo del curso (P503, 2008)', 'en mujeres, del 6,7 al 18,2 % según el número de episodio'),
             ('Origen y salida (P184, 2026)', 'el 88,6 % entra desde la depresión y el 88,6 % vuelve a ella')]
         for k, a, b, c in (('II', '2,5 % (6 % en el tipo I)', 'duración mediana de 56 semanas', '35,8 % en el bipolar II ambulatorio (16,8 % en el trastorno depresivo mayor)'),
                            ('I', '6 % (2,5 % en el tipo II)', 'duración mediana de 45 semanas', '23,2 % en el bipolar I ambulatorio (16,8 % en el trastorno depresivo mayor)'))}
SUB = {('II', 0): 'Diez años, semana a semana: más de la mitad del tiempo deprimido y apenas una semana elevada por cada 37 deprimidas; la hipomanía casi no se ve.',
       ('II', 1): 'Las mismas proporciones con las semanas cicladas o mixtas (2,5 %) y los episodios con rasgos mixtos DSM-5 (algo más de uno de cada tres) en su sitio.',
       ('I', 0): 'Diez años, semana a semana: la mitad del tiempo sin síntomas y, del resto, casi dos tercios en el polo depresivo y por debajo del umbral mayor.',
       ('I', 1): 'Las mismas proporciones con las semanas cicladas o mixtas (6 %) y los episodios con rasgos mixtos DSM-5 (en torno a uno de cada cuatro) en su sitio.'}
LEC = {('II', 0): 'El tipo II no es la forma leve: es más crónico, más deprimido y recibe menos tratamiento (P178). La hipomanía es difícil de establecer en retrospectiva sin una entrevista completa o información de terceros, porque no suele referirse si no se pregunta (P91).',
       ('II', 1): 'El bipolar II es el diagnóstico con más rasgos mixtos DSM-5 en el corte de P224. CANMAT/ISBD pide explorar los síntomas mixtos ante una depresión, porque el DSM-5 admite que coincida con hipomanía subumbral (P91).',
       ('I', 0): 'Basta una manía para el diagnóstico (N4), pero el tiempo enfermo es sobre todo depresivo y subumbral (P01). CANMAT/ISBD pide tratar también los síntomas depresivos subsindrómicos, fuente principal del deterioro funcional (P91; p. 346).',
       ('I', 1): 'Las semanas mixtas son pocas (P01), nacen de la depresión (P184) y aumentan con el curso en las mujeres (P503). Ante una depresión con activación, el recuento DSM-5 deja fuera irritabilidad, distraibilidad y agitación (N4; p. 7).'}


def bp(kind, mixed):
    sec, pw, sv, J = P100.sequence(kind, mixed)
    sp = P100.ep_spans(sec)
    base = [(a, b, '') for a, b, _ in sec]
    w, notas = list(base), []
    if mixed:
        cand = [e for e, (a, b, p) in sorted(sp.items()) if p in ('dep', 'ele') and any(x[1] in ('men', 'may') for x in sec[a:b + 1])]
        for e in cand[-max(1, round(len(cand) * P100.P224[kind] / 100.0)):]:
            a, b, p = sp[e]
            for i in range(a, b + 1):
                if w[i][1]:
                    w[i] = (p + 'x', w[i][1], '')
            notas.append(((a + b) // 2 - 4, 'rasgos mixtos', 'dn'))
    if kind == 'II':
        w = [('mix', 'men', '') if a == 'mix' and s == 'may' else (a, s, t) for a, s, t in w]
    if len(notas) > 1:
        notas = [(notas[-1][0] - 8, 'episodios con rasgos mixtos', 'up')]
    pct = lambda n: ('%.1f' % (n / 5.2)).replace('.', ',')
    com = [('Sin síntomas', '%d semanas de 520, el %s %%' % (pw['asx'], pct(pw['asx']))), ('Depresión', '%d semanas, el %s %%' % (pw['dep'], pct(pw['dep']))),
           ('Elevación', '%d semanas, el %s %%' % (pw['ele'], pct(pw['ele'])))]
    if mixed:
        com.append(('Ciclado o mixto', '%d semanas, el %s %%' % (pw['mix'], pct(pw['mix']))))
    com.append(('Gravedad de las semanas sintomáticas', 'subsindrómica, %s %%; menor o hipomaníaca, %s %%; mayor o maníaca, %s %%' % tuple(pct(sv[k]) for k in ('sub', 'men', 'may'))))
    com.append(('Origen de los datos', 'proporciones de P01, tablas 3 y 4%s' % ('' if mixed else ', reescaladas al 100 % sin las semanas mixtas')))
    ch = ('%.1f' % P100.stats(sec)).replace('.', ',').replace(',0', '')
    m = {'I': '6', 'II': '2,5'}[kind]
    return dict(weeks=w, base=base, notes=notas, sub=SUB[kind, int(mixed)], ptitle='Diez años, una barra por semana (arriba, elevación; abajo, depresión)',
                thr=('hypo', 'mania', 'dep') if kind == 'I' else ('hypo', 'dep'),
                up=(('sub', 'subsindrómica'), ('men', 'hipomanía'), ('may', 'manía')) if kind == 'I' else (('sub', 'subsindrómica'), ('men', 'hipomanía')),
                legend=[('box', MIXC, None, 'ciclado o mixto'), ('box', MIXL, None, 'polo contrario subumbral')] if mixed else [],
                gnote='Cambios de estado por año en la carta: %s (P01: %s)' % (ch, {'I': '5,9', 'II': '3,8'}[kind]),
                left=('Composición del tiempo', com),
                right_tab=('Lo mixto, en cifras fechadas', MIXTO[kind]) if mixed else ('Ritmo y polaridad del curso', RITMO[kind]),
                cards=(CAL + (' tal como se publicaron. Los episodios con rasgos mixtos figuran en la proporción de P224, en el tramo tardío por P503.' if mixed else
                              ', sin las semanas cicladas o mixtas (%s %%), retiradas y reescaladas al 100 %%.' % m), ESQ, LEC[kind, int(mixed)]),
                tag='P01 (tablas 3 y 4, 2003), P178 (2003), P61 (2006), P62 (2014), P467 (2007)' + (', P224 (2018), P503 (2008), P179 (2012), P184 (2026), P689' if mixed else '') + '; criterios: N4 y N6.')


def cic(mixed):
    w = [(a, b, '') for a, b, _ in P100.cyclo_weeks(mixed)]
    n = sum(1 for x in w if x[1])
    reg = [('Duración', 'dos años o más en adultos y uno o más en menores (N6)'), ('Tiempo sintomático', 'al menos la mitad del periodo (N6)'),
           ('Intervalos libres', 'nunca más de dos meses seguidos (N6)'), ('Umbrales', 'nunca hipomanía, manía ni depresión mayor (N6)'),
           ('Especificador mixto', 'se aplica solo a episodios (N4), y aquí no los hay') if mixed else ('Malestar o deterioro', 'clínicamente significativo; la carta no lo dibuja (N6)'),
           ('CIE-11 (CDDR 2024)', 'admite hipomanías por encima del umbral, con reglas propias (N3)')]
    dat = [('Temperamento (P04)', 'ciclotímico y factor «depresión» de la manía (p. 25)'), ('Dominios fuera de sincronía (P76)', 'el modelo ACE prevé la combinación de dominios (2013)'),
           ('Síntomas simultáneos subumbrales (P184)', 'entrada en lo mixto: OR 3,03 frente a no tener síntomas'),
           ('Duración breve (P184)', 'lo mixto clínico rara vez dura días, y ningún caso llegó a 14'), ('Lo que falta', 'cifras de mixticidad propias de la ciclotimia'),
           ('Diferencial', 'los cambios de horas orientan al trastorno límite (p. 72)')] if mixed else \
          [('Prevalencia (P78, 2003)', '2,0 % en la cohorte comunitaria de Zúrich (espectro menor)'), ('Temperamento (P687, 2016)', 'el ciclotímico aumenta de los sanos a los unipolares y de estos a los bipolares (26 estudios)'),
           ('Marcador del tipo II (L16, 2002)', 'según Akiskal, predijo el paso a bipolar II (opinión)'), ('Depresiones superpuestas (P06, 2000)', 'variante más grave del tipo II, como hipótesis'),
           ('Riesgo (P866, 2010)', 'con criterios de riesgo y rasgos ciclotímicos, manía en el 22,7 % frente al 0,7 %'), ('Análogo subumbral (P516, 2008)', 'se ha propuesto agruparla con el bipolar no especificado')]
    return dict(weeks=w, ambos=True, sub='Tres años de oscilaciones que nunca cruzan un umbral: lo que se calibra son las reglas del diagnóstico y no una frecuencia poblacional.' if not mixed else
                'Las mismas reglas con semanas en que coinciden síntomas de ambos polos por debajo del umbral: rasgo descriptivo, sin especificador formal.',
                ptitle='Tres años, una barra por semana (arriba, elevación; abajo, depresión)',
                up=(('sub', 'subsindrómica'), ('men', 'si llega: hipomanía')), thr=('hypo', 'dep'),
                events=[(104, '2 años: duración mínima en adultos')], legend=[('box', MIXC, None, 'síntomas de ambos polos')] if mixed else [],
                gnote='Con síntomas, %d de 156 semanas (%d %%); intervalo libre más largo, 7 semanas' % (n, round(n / 1.56)),
                left=('Reglas formales que dibuja la carta', reg), right_tab=('Lo mixto por debajo del umbral' if mixed else 'Lo que se sabe, con fecha', dat),
                cards=('Lo calibrado son las reglas: duración, proporción sintomática, intervalo libre máximo y techo subumbral. Nada de la carta es una frecuencia medida.',
                       'La altura, el ritmo y la alternancia de las oscilaciones son ilustrativos. Cruzar cualquiera de los dos umbrales cambia el diagnóstico.' + (' Las semanas moradas son descriptivas.' if mixed else ''),
                       'La ciclotimia se diagnostica por el tiempo y no por la intensidad: dos años, con la proporción sintomática y los intervalos que fijan los criterios (N6). El temperamento ciclotímico es un rasgo de base y no un diagnóstico (p. 25).' if not mixed else
                       'Disforia, irritabilidad e inquietud en la misma semana son una descripción, sin especificador propio. Si una de esas fases cumple criterios de episodio, el diagnóstico pasa a bipolar y entonces sí puede aplicarse el especificador mixto (N4).'),
                tag='N6 (DSM-5-TR), N3 (CDDR 2024), P78 (2003), P687 (2016), P866 (2010), P06 (2000), L16 (2002), P516 (2008)' + (', P76 (2013), P184 (2026), N4, P04' if mixed else '') + '.')


NOM = {'04a': 'Ciclotimia sin fases mixtas', '04b': 'Ciclotimia con fases mixtas', '05a': 'Bipolar II sin fases mixtas', '05b': 'Bipolar II con fases mixtas',
       '06a': 'Bipolar I sin fases mixtas', '06b': 'Bipolar I con fases mixtas'}


def leer_textos():
    T, k = {}, None
    for l in open(os.path.join(AQ, 'textos_bipolares.txt'), encoding='utf-8').read().splitlines():
        if l.startswith('## '):
            k = l[3:]; T[k] = []
        elif l:
            T[k].append(l[4:] if l.startswith('sub ') else l)
    return T


CIFRA = re.compile(r'\d+(?:[.,]\d+)*')


def redactar(k, d, filas):
    izq, der = d['left'][1], d['right_tab'][1]
    assert len(filas) == 1 + len(izq) + len(der), (k, len(filas), len(izq), len(der))
    viejas = [('', d['sub'])] + list(izq) + list(der)
    nuevas = []
    for (lab, a), n in zip(viejas, filas):
        n = a if n == '=' else n
        dif = set(CIFRA.findall(n)) ^ set(CIFRA.findall(a))
        dif -= set(CIFRA.findall(lab))
        if dif:
            AVISOS.append((k, lab, sorted(dif)))
        nuevas.append((lab, n))
    d['sub'] = nuevas[0][1]
    d['left'] = (d['left'][0], nuevas[1:1 + len(izq)])
    d['right_tab'] = (d['right_tab'][0], nuevas[1 + len(izq):])


AVISOS = []


def cargar(specs, atlas_txt):
    S = pickle.load(open(specs, 'rb'))
    pags = open(atlas_txt).read().split('\f')
    out, TX = {}, leer_textos()
    for k, d in S.items():
        d = dict(d); d['nombre'] = d['title'].split(' · ', 1)[1]
        d['ptitle'] = re.sub(r'^Carta vital: ', '', d['ptitle']); d['ptitle'] = d['ptitle'][0].upper() + d['ptitle'][1:]
        d['tag'] = re.sub(r'\s*\|?\s*G · secuencia[^|]*$', '', d['tag'])
        out[k] = d
    for k, (kd, mx) in {'05a': ('II', False), '05b': ('II', True), '06a': ('I', False), '06b': ('I', True)}.items():
        out[k] = bp(kd, mx)
    out['04a'], out['04b'] = cic(False), cic(True)
    for k, d in out.items():
        d['nombre'] = d.get('nombre') or NOM[k]
        d['title'] = 'Curso %s · %s' % (k, d['nombre'])
        h = [i + 1 for i, p in enumerate(pags) if d['title'] in p[:700] and 'CARTA VITAL' in p[:700]]
        assert len(h) == 1, (d['title'], h)
        d['pag'] = h[0]
        d['left'] = (d['left'][0], [(re.sub(r'\(H · ', '(', a).replace('Precio metabólico', 'Efecto metabólico').replace('OFC, ', 'Olanzapina-fluoxetina, '), t) for a, t in d['left'][1]])
        d['right_tab'] = (d['right_tab'][0], [(re.sub(r'\(H · ', '(', a).replace('OFC, ', 'Olanzapina-fluoxetina, '), t) for a, t in d['right_tab'][1]])
        redactar(k, d, TX.pop(k))
        fu = re.sub(r'\s*(\||;)?\s*\bI · [^|]*', '', d['tag'])
        fu = re.sub(r'\b([EFHG]) · ', '', fu).replace(' | ', '; ')
        fu = re.sub(r';\s*(esquema\b[^;]*|duración esquemática|clozapina|viñeta[^;]*|ejemplo sobre[^;]*|solo el tramo[^;]*|relación con[^;]*)', '', fu)
        fu = re.sub(r'\|\s*esquema[^;|]*', '', fu)
        fu = re.sub(r'\s*\[[^\]]*\]', '', fu).rstrip('. ;')
        d['fuentes'] = fu if fu.endswith('.') else fu + '.'
    return out
