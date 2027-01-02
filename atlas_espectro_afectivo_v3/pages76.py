"""Atlas v4.0 · lote 30 · densificación (fase 4): añadidos a tres láminas replayadas con hueco grande.

Medición del 2-dic-2026 sobre el PDF de 708 pp. (criterio de inventario_v40.py: fin del cuerpo < 67 % de la página): 14 láminas
con hueco grande y 52 con hueco medio. Este lote rellena tres de las grandes, en prosa completa y con fuentes verificadas:

· «Espectro: epidemiología y carga depresiva» (cap. 2): cuánto mide el espectro según cómo se defina, con las cifras de Goodwin y
  Jamison (L13, pp. 174–175) frente a las de Merikangas (P155), y la discrepancia entre las dos lecturas de la NCS-R.
· «Funcionamiento, cognición y síntomas residuales en la eutimia» (cap. 6): lo que cuantifica la revisión de Gitlin y Miklowitz
  (P294, texto completo en PMC7213058), con la diferencia frente a la tabla 4-5 de Goodwin y Jamison (L13, pág. 142).
· «Cuando los ensayos discrepan: cómo razona una guía» (cap. 11): las tablas 1 y 2 de CANMAT/ISBD 2018 (P91, texto completo en
  PMC5947163), nivel de evidencia y línea de tratamiento.

No se añaden claves nuevas. No prescriptivo.
"""
from pages41 import panel, para, chip
from layout31 import text, rect_top, line_top, sw
from build_v3 import wrap
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, PURPLE, LINE
from pages54 import _tab
import layout31 as L


def _retag(items, prefix, old, new):
    tags = [x for x in items if x['k'] == 'text' and x['text'].startswith(prefix)]
    assert len(tags) == 1, (prefix, len(tags))
    assert old in tags[0]['text'], (old, tags[0]['text'])
    tags[0]['text'] = tags[0]['text'].replace(old, new, 1)
    assert sw(tags[0]['text'], tags[0]['font'], tags[0]['size']) < 1095, tags[0]['text']



# v4.46: seis láminas en el cap. 6 (113, 121, 122 ×2, 127, 128).
# v4.47: tres láminas en el cap. 7 (139 ×3).
# v4.48: siete láminas en los caps. 2, 3, 5, 6 y 10 (39, 48, 50, 85, 128, 184, 187).
# v4.49: dos láminas en el cap. 8 (147 ×2).
# v4.50: seis láminas en el cap. 5 (79 ×6).
# v4.51: seis láminas en el cap. 5 (79 ×6) y una en el cap. 10 (187).
# Páginas citadas con número literal (escritas sobre la paginación del lote 49): se desplazan con cada lámina insertada después.
# v4.69: cinco 125 (salv10a a mizu13, tras el proceso de viraje de Bunney, cap. 6); 
# v4.70: nueve 121 (miol23p a brau90, tras rc08, ciclación rápida, cap. 6);
# v4.71: seis 122 (kess18 a elma06, tras manpred, recurrencia y cronicidad, cap. 6);
# v4.72: seis 120 (geof14a a rose20, tras kimsea15, estacionalidad, cap. 6);
# v4.73: nueve 112 (leve01 a mcin22, tras alm16, instrumentos y cohortes, cap. 6);
# v4.74: seis 143 (berk14 a serr17, tras los consensos ISBD, estadiaje, cap. 7);
# v4.75: cuatro 143 (duff14 a whit21, tras serr17, trayectoria temprana, cap. 7);
# v4.76: ocho 143 (salp23 a allo09, tras whit21, predicción del inicio, cap. 7);
# v4.79: siete 131 (rosa13 a chan22, tras scha25, cognición subjetiva, reserva cognitiva y neurodegeneración, cap. 6);
# v4.78: cinco 131 (swit16 a scha25, tras kera21, cognición por fase, psicosis y continuo con la esquizofrenia, cap. 6);
# v4.97: nueve 131 (brie07 a grov23, tras zahn25, función e introspección, cap. 6);
# v4.96: seis 131 (misk17 a zahn25, tras mcin21, tratar la cognición, cap. 6);
# v4.95: cinco 131 (xu20 a mcin21, tras ruoc14, fármacos y cognición, cap. 6);
# v4.80: siete 131 (misk19 a ruoc14, tras chan22, cognición afectiva y social, cap. 6);
# v4.77: seis 131 (bort15 a kera21, tras cogbp, cognición: magnitud y perfil, cap. 6);
# v5.18: dos 8 (melan1780 y depman17, tras parkmel17), un 20 (maniman18, tras maniastages, cap. 1) y un 28 (kraepeds, tras kraepcrit, cap. 2);
SHIFT_AT = [8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 20, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 25, 25, 25, 25, 25, 25, 25, 25, 25, 28, 28, 28, 28, 28, 28, 28, 28, 29, 32, 33, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 39, 43, 46, 46, 48, 50, 50, 50, 51, 65, 65, 65, 65, 65, 65, 65, 65, 65, 65, 65, 65, 67, 69, 76, 76, 76, 76, 76, 76, 79, 79, 79, 79, 79, 79, 79, 79, 79, 79, 79, 79, 79, 79, 80, 80, 84, 85, 85, 90, 93, 100, 101, 102, 106, 106, 106, 106, 106, 109, 109, 112, 112, 112, 112, 112, 112, 112, 112, 112, 112, 112, 112, 112, 112, 112, 113, 113, 113, 113, 113, 113, 113, 117, 117, 117, 117, 118, 118, 118, 118, 118, 120, 120, 121, 121, 122, 122, 124, 121, 121, 121, 121, 121, 121, 121, 121, 121, 122, 122, 122, 122, 122, 122, 120, 120, 120, 120, 120, 120, 125, 125, 125, 125, 125, 125, 125, 125, 127, 127, 127, 128, 128, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 131, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 139, 142, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 145, 147, 147, 153, 155, 172, 178, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 187, 187, 187, 187, 187, 187, 187, 198, 198, 199, 201, 202, 212, 231, 237, 258, 261, 263, 266, 269, 272, 275, 278, 281, 284, 287, 290, 293, 296, 299, 302, 304, 304, 304, 309, 312, 315, 318, 321, 324, 327, 342, 349, 358, 358, 358, 358, 358, 369, 369, 223, 348, 246, 247, 263, 212, 197, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 184, 172, 172, 327, 350]  # v5.16: 327 (offlab26, tras aedhist, cap. 14) y 350 (antiinf26, tras eskbd, cap. 16); v5.15: dos 172 (dxyouth23 y pdm3bp, tras dmddhist, cap. 9); v5.11: 197 (psico22, tras psytrials1, cap. 11); v5.10: 212 (guias25, tras guidemetro, cap. 11); v5.09: 263 (lit26, tras liearly, cap. 14); v5.08: 246 (metab24, tras metab4) y 247 (lai26, tras adherence), cap. 13; v5.07: 223 (redes26, tras nma69, cap. 12) y 348 (trbd22, tras trbd69, cap. 16); v5.06: ocho 184 (prog17 a argu24, tras velo20, cap. 10); v5.05: nueve 184 (woll21 a velo20, tras herr24i, cap. 10); v5.04: nueve 184 (amar21 a herr24i, tras la respuesta al litio, cap. 10); v5.03: siete 184 (crad09 a hami20, tras wist14, cap. 10); v5.02: siete 184 (char17 a wist14, tras pana25, cap. 10); v5.01: ocho 184 (crad05 y bdnf21 tras mans06; gree13 a pana25, tras li22, cap. 10); v5.00: ocho 184 (mans06 tras ivle08; hara23 a li22, tras palm22, cap. 10); v4.99: cinco 184 (mcgu03 a palm22, tras askl06, cap. 10); v4.98: seis 184 (lich09 a askl06, tras gwasirr, cap. 10); v4.68: tres 125 (bunn72a a bunn70, tras el viraje entre estados, cap. 6); v4.67: seis 139 (egel00 a ebl26, tras la depresión juvenil, cap. 7); v4.66: seis 113 (bolt21 a engs03, tras la duración de la hipomanía, cap. 6); v4.65: cuatro 117 (kalm21 a wang23, tras la polaridad de inicio a lo largo de la vida, cap. 6); v4.64: seis 112 (angsel00 a alm16, tras los episodios a diez años, cap. 6); v4.63: cinco 106 (kuk80 a keller86, tras la lámina de transiciones, cap. 6); v4.62: cinco 118 (bartoli24 a kamali21, tras polcohorts, cap. 6); v4.61: cinco 187 (repple17 a macd19, tras almeida13, cap. 10); v4.60: dos 120 (kong22, kimsea15, tras seasonal) y un 127 (mich08, tras subsyn08), cap. 6; v4.59: seis 36 (mor20 a dell02, tras akis06, cap. 2); v4.58: dos 109 (xu22, pfen16, tras convmark, cap. 6) y cuatro 139 (oqu13, diler17, kling18, yang23, tras pedmrs, cap. 7); v4.57: un 8 (parkmel17, tras melanch, cap. 1); v4.56: cinco 36 (angst78, marn90i, marn90iii, bencont05 y benbridge07, tras vieta97, cap. 2); v4.55: tres 65 (tundo23, mazz18 y dils05, tras miller16, cap. 4); v4.54: cinco 65 (benazzi04, benazzi07, benakis08, kim16 y miller16, tras daia22, cap. 4); v4.53: cuatro 36 (perugi98, perugi11, benazzi99 y mallmann21, tras akben05, cap. 2); v4.52: tres 21 (perich16, henry07 y perlis09, tras bpdepsx, cap. 1), 65 (daia22, tras mixbenazzi, cap. 4), 124 (fletch13, tras el Curso 10) y 127 (subsyn08, tras resid24), cap. 6; v4.51: seis 79 (ramsley07 a miola23, tras leonp15, cap. 5) y 187 (almeida13, tras neuroman, cap. 10); v4.50: seis 79 (wino93, mitch04, bowden05, moto13, take13 y leonp15, tras pradier21, cap. 5); v4.49: dos 147 (stimman y cyp2d6, tras switch26, cap. 8); v4.48: 39 (creat23, tras creatfk, cap. 2), 48 (htamood, tras primacy) y 50 (hopfield, tras reward), cap. 3, 85 (demman, tras kls13, cap. 5), 128 (impman09, tras cogman, cap. 6), 184 (gwasirr, tras pgc18) y 187 (neuroman, tras ventricles), cap. 10; v4.47: tres 139 (leib03, lams13 y biedcd18, tras lability21, bpnosyouth y vmcyc, cap. 7); v4.45: 21 (mvas01, tras epiman, cap. 1), tres 76 (hcl32es, msrs71 y ymrs25, tras troger26, cap. 5) y dos 139 (ymrspar y pedmrs, tras ymrsyouth, cap. 7); v4.44: 21 (schn88, tras gpinto03), 25 (sassint, tras fenother), cap. 1, y 28 (klerman81, tras kraepcrit, cap. 2); v4.43: cuatro 21 (psicoman, psicodim, spot y prodman, cap. 1, tras catman77); v4.42: tres 21 (delmania, nmdadm y catman77, cap. 1, tras umclin); v4.41: tres 21 (umhist, umcomm y umclin, cap. 1, tras gpinto03); v4.40: 28 (kraepcrit, tras hist2, cap. 2) y 172 (dmddhist, tras kidmania, cap. 9); v4.39: cuatro 21 (martino20, sato02, epiman y gpinto03, cap. 1, tras maniastages); v4.38: 84 (dxstab19, tras latency), 85 (kls13, tras la lámina de causas médicas), 90 (adhdbd, tras ocdbp) y 93 (atpd02, tras la psicosis cicloide), cap. 5; v4.37: 76 (troger26, tras rmslara, cap. 5), 79 (pradier21, tras misdx24, cap. 5) y 139 (lability21, tras barlong, cap. 7); v4.36: dos 36 (cycmodels y cycperugi, tras tempsub, cap. 2) y 139 (vmcyc, tras bpnosyouth, cap. 7); v4.35: 36 (akben05, tras akis06, cap. 2), 67 (fagmix, tras mixtx, cap. 4) y 79 (misdx24, tras bpup, cap. 5); v4.34: 28 (angst98, tras subthr99) y dos 36 (akis95 y akis06, tras vieta97), cap. 2; v4.33: tres 36 (bp2reply, cleave y vieta97, cap. 2); v4.32: dos 8 (ogasdsm y melanch, cap. 1, tras adhypo), 46 (ndpface, cap. 3) y 139 (ymrsyouth, cap. 7); v4.31: 28 (subm3y, cap. 2), 43 (hiermodel, cap. 3), dos 65 (mixspec y mixbenazzi, cap. 4) y 139 (bpnosyouth, cap. 7); v4.30: cinco 8 (dsmhist, dsmicd11, energya, aredoc y adhypo, cap. 1, tras icddsm) y 139 (barlong, cap. 7); v4.29: 28 (subthr99), 36 (tempsub), 36 (dailyesm) y 36 (contrapol), cap. 2; 46 (biaxial, cap. 3); v4.28: 28 (hist2), 29 (concobj), 36 (epidep2h) y 36 (manstruct), cap. 2; v4.26: 28 (specfig), 33 (cidival) y un tercer 36 (unityhet), cap. 2; v4.25: 261, 266, 269, 284, 287, 290, 293, 296, 299, 302, 309, 312, 315, 318, 321, 324 y 327 (discurso por ediciones de diecisiete monografías, cap. 14); v4.24: 51 (modeltree, cap. 3), 69 (mixthermo, cap. 4), 153 (adthermo, cap. 8), 231 (polthermo, cap. 12), 272, 275, 278 y 281 (receptorama y discurso de olanzapina, lurasidona, aripiprazol y risperidona, cap. 14) y tres 304 (cariprazina, cap. 14); v4.4: cinco 358 (cartas 28–32, cap. 15, tras el Curso 26) y dos 369 (cartas 33 y 34, cap. 16, tras el Curso 27); v4.3: 100, 101 y 102 (cartas vitales con fases mixtas tras los cursos 04, 05 y 06, cap. 6); v4.2: ocho 25 (mundo vivido del espectro, cap. 1, tras los temperamentos); lote 79: 155 (switch26, cap. 8), dos 198 (srtpract y nicepsy, cap. 11); lote 72: 65, 121, 139, 142, 178, 263, 342, 349 (addendum); lote 50: apertura de antidepresivos (cap. 8); lote 58: segundo 80 (jaddx, tras isbddx); lote 63: dos 50 (neuroprog y dopamine, cap. 3); lote 64: 212 (guidemetro, cap. 11); lote 65: 201 (thermoguide, cap. 11); lote 68: dos 36 (bp2debate y crdcbp, cap. 2); lote 69: segundo 76 (rmslara, cap. 5); lote 70: 184 (pgc18), 199 (chronoisbd), 258 (lithrev22); lote 71: 237 (kato22)


def _sh(p):
    return p + sum(1 for a in SHIFT_AT if p >= a)


def _pg(key):
    import pages46 as P46
    return P46.PG(key)

def _free(items, t0, n):
    low = [x for x in items if x['k'] == 'text' and t0 - 4 < (842 - x['y']) < 790]
    assert not low, ('p. %d: la franja inferior no está libre' % n, [x['text'] for x in low][:3])


# ------------------------------------------------------------------ cap. 2 · espectro
T_SPEC = 'Espectro: epidemiología y carga depresiva'


def add_spec(items, n):
    t0, t1 = 562.0, 778.0
    _free(items, t0, n)
    _retag(items, 'E · P118, P144, P147, P155–P157', '| I · definiciones de subumbral', '| L13, pp. 174–175 | I · definiciones de subumbral')
    panel(items, 50, t0, 1141, t1, 'Cuánto mide el espectro según cómo se defina (1998–2007)', accent=PURPLE)
    rows = [
        ['Zúrich (Angst 1998)', 'Hipomanía o manía DSM-IV; cuatro entrevistas en 12 años', '5,5 %'],
        ['Zúrich, ampliado', 'Lo anterior más la hipomanía breve, recurrente o esporádica (2,8 %)', '8,3 %'],
        ['EE. UU., MDQ (Hirschfeld)', 'Cuestionario de cribado en más de 85 000 adultos; fiabilidad incierta', '3,7 %'],
        ['NCS-R (Kessler 2006)', 'I 1,4 + II 1,6 + subumbral 1,4: euforia o irritabilidad con dos síntomas ≥ 4 días e historia '
         'de depresión mayor', '4,4 %'],
        ['NCS-R (Merikangas 2007)', 'I 1,0 + II 1,1 + subumbral 2,4: hipomanía recurrente sin depresión mayor o con menos '
         'síntomas de los exigidos (P155)', '4,4 %'],
    ]
    _tab(items, 68, t0 + 48, [170, 470, 60], ['Estudio', 'Qué se cuenta', 'Vital'], rows, size=8.8, lead=10.8, pad=3.2,
         where='spec-def', ymax=t1 - 6)
    x, w = 806, 318
    y = para(items, x, t0 + 48, 'Goodwin y Jamison recogen prevalencias vitales de 3,0 a 8,3 % para distintos tramos del '
             'espectro y advierten que, cuanto más se extiende, menor es la fiabilidad diagnóstica (L13, pág. 175).', w,
             size=9.0, lead=11.6, color=INK)
    y = para(items, x, y + 8, 'Discrepancia de fuente: la misma muestra de la NCS-R da 1,4 % de bipolar I y 1,4 % de '
             'subumbral en la lectura de Kessler (citada por Goodwin y Jamison) y 1,0 % y 2,4 % en la de Merikangas, porque '
             'el subumbral se define de otra manera. En la primera, el subumbral era más frecuente en varones (1,7 frente a '
             '1,0 %).', w, size=9.0, lead=11.6, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_spec: hasta %.0f' % y)


# ------------------------------------------------------------------ cap. 6 · funcionamiento
T_FUNC = 'Funcionamiento, cognición y síntomas residuales en la eutimia'


def add_func(items, n):
    t0, t1 = 542.0, 778.0
    _free(items, t0, n)
    _retag(items, 'E · RN P294 (93 artículos, 2017)', '| relación con', '| L13, pág. 142 | relación con')
    panel(items, 50, t0, 1141, t1, 'La función va por detrás: lo que cuantifica la revisión de 2017 (P294, texto completo)',
          accent=TEAL)
    xl, xb0, xb1 = 68, 250, 560

    def X(v):
        return xb0 + (xb1 - xb0) * v / 100.0
    items.append(text(xl, t0 + 52, 'McLean-Harvard, primer episodio maníaco (Tohen 2000)', 'Roboto-Medium', 9.2, INK))
    y = t0 + 64
    for when, arms in (('A los 6 meses', [('sindrómica', 84, TEAL), ('funcional', 30, RED)]),
                       ('A los 2 años', [('sindrómica', 98, TEAL), ('funcional', 38, RED)])):
        items.append(text(xl, y + 12, when, 'Roboto-Medium', 8.8, NAVY))
        for arm, v, col in arms:
            items.append(text(xl + 92, y + 12, arm, 'Roboto-Regular', 8.4, GRAY))
            items.append(rect_top(xb0, y + 3, X(v), y + 14, 2, fill=col))
            items.append(text(X(v) + 5, y + 12, '%d %%' % v, 'Roboto-Regular', 8.4, INK))
            y += 16
        y += 10
    base = y - 6
    items.append(line_top(xb0, t0 + 62, xb0, base, stroke=INK, lw=0.7))
    items.append(line_top(xb0, base, xb1, base, stroke=INK, lw=0.7))
    for v in (0, 50, 100):
        items.append(line_top(X(v), base - 3, X(v), base + 3, stroke=INK, lw=0.7))
        s = '%d' % v
        items.append(text(X(v) - sw(s, 'Roboto-Regular', 8.2) / 2, base + 13, s, 'Roboto-Regular', 8.2, GRAY))
    y = para(items, xl, base + 30, 'Recuperación sindrómica frente a vuelta al funcionamiento premórbido, según la revisión. '
             'Goodwin y Jamison dan para la misma cohorte, con seguimiento de hasta 4 años, 98 % sindrómica, 72 % sintomática y '
             '43 % funcional (L13, pág. 142): el periodo y la definición no coinciden.', 500, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_func: gráfico hasta %.0f' % y)
    x, w = 600, 522
    y = t0 + 52
    for head, body in (
        ('Qué explica la discapacidad', 'En STEP-BD, la gravedad de la depresión explicó el 61 % de la varianza del '
         'funcionamiento global, aunque todos empezaron deprimidos. En un estudio de 4 años, la depresión y una sola medida '
         'cognitiva (el recuerdo diferido libre) explicaron el 36 %; el neuroticismo explicó el 24 % del funcionamiento '
         'social en otro.'),
        ('Cognición en la eutimia', 'Los metaanálisis sitúan el deterioro cognitivo de los pacientes eutímicos entre un 30 y '
         'un 57,7 %, en todos los dominios estudiados, con tamaños de efecto de 0,26 a 0,63.'),
        ('Coste y tratamiento', 'Se estima que el 79 % del coste social del trastorno es indirecto, sobre todo laboral. Las '
         'psicoterapias, casi todas psicoeducativas, redujeron las recaídas (OR 0,57; IC 95 % 0,39–0,82) en una revisión de '
         '2006. Cifras tal como las resume P294, con sus fuentes primarias.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_func: texto hasta %.0f' % y)


# ------------------------------------------------------------------ cap. 11 · cómo razona una guía
T_GUIDE = 'Cuando los ensayos discrepan: cómo razona una guía'


def add_guide(items, n):
    t0, t1 = 506.0, 778.0
    _free(items, t0, n)
    _retag(items, 'F · P91 (figs. 2, 4, 5, 7 y 8', '«Reconciling conflicting data»)', '«Reconciling conflicting data»; tablas 1 y 2)')
    panel(items, 50, t0, 1141, t1, 'Dos escalas que se cruzan: nivel de evidencia y línea de tratamiento (CANMAT/ISBD 2018)',
          accent=NAVY)
    lev = [
        ['1', 'Metaanálisis con intervalo de confianza estrecho, o ECA doble ciego replicado con placebo o comparador activo '
         '(n ≥ 30 por brazo activo).'],
        ['2', 'Metaanálisis con intervalo amplio, o un solo ECA doble ciego con placebo o comparador activo (n ≥ 30 por brazo).'],
        ['3', 'Al menos un ECA doble ciego con n de 10 a 29 por brazo, o datos administrativos del sistema sanitario.'],
        ['4', 'Ensayo no controlado, casos anecdóticos u opinión de expertos.'],
    ]
    _tab(items, 68, t0 + 48, [44, 470], ['Nivel', 'Tabla 1 · qué evidencia de eficacia'], lev, size=8.8, lead=10.8, pad=3.2,
         where='guide-lev', ymax=t1 - 6)
    lin = [
        ['Primera', 'Nivel 1 o 2 de eficacia, apoyo clínico de seguridad y tolerabilidad y sin riesgo de viraje.'],
        ['Segunda', 'Nivel 3 o superior, con apoyo clínico de seguridad y tolerabilidad y riesgo de viraje bajo.'],
        ['Tercera', 'Nivel 4 o superior, con apoyo clínico de seguridad y tolerabilidad.'],
        ['No recomendado', 'Nivel 1 de falta de eficacia, o nivel 2 de falta de eficacia más opinión de expertos.'],
    ]
    _tab(items, 612, t0 + 48, [96, 416], ['Línea', 'Tabla 2 · qué hace falta'], lin, size=8.8, lead=10.8, pad=3.2,
         where='guide-lin', ymax=t1 - 6)
    yy = t0 + 172
    items.append(line_top(68, yy, 1123, yy, stroke=LINE, lw=0.6))
    y = para(items, 68, yy + 18, 'En la edición de 2018 los tamaños muestrales mínimos por nivel son nuevos, y los datos '
             'administrativos cuentan como nivel 3, igual que un ensayo pequeño. Los conflictos mayores entre datos se '
             'explican en recuadros (las figuras que resume esta lámina). Además, la guía puntúa por separado la seguridad, '
             'la tolerabilidad y el riesgo de viraje de cada fármaco, en fase aguda y de mantenimiento, y con todo ello ordena '
             'jerárquicamente las opciones de primera y segunda línea en manía, depresión y mantenimiento del bipolar I (P91).',
             1050, size=9.0, lead=11.8, color=INK)
    y = para(items, 68, y + 6, 'Lectura del atlas: por eso la línea no es un recuento. Un fármaco con nivel 1 puede bajar de '
             'línea por seguridad (la olanzapina en la manía, segunda línea pese a su nivel 1 de eficacia, P91), y uno con nivel 3 puede ser segunda línea si se tolera '
             'bien.', 1050, size=9.0, lead=11.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_guide: hasta %.0f' % y)


ADD_OLD = {T_SPEC: add_spec}                          # lámina replayada de la v3.11
ADD_NEW = {T_FUNC: add_func, T_GUIDE: add_guide}     # láminas de función nueva (pages44, pages41)

# ------------------------------------------------------------------ cap. 8 · comorbilidad (lote 31)
T_COMOR = 'Comorbilidad bipolar: alcohol y ansiedad, con su fecha'


def add_comor(items, n):
    t0, t1 = 548.0, 780.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; ECA 1990', '| E · opinión de expertos, 2007', '| E · P657–P659 (2015–2016) | E · opinión de expertos, 2007')
    panel(items, 50, t0, 1141, t1, 'Las mismas preguntas, nueve años después: tres metaanálisis de 2015 y 2016', accent=OCHRE)
    xl, xb0, xb1 = 68, 300, 540

    def X(v):
        return xb0 + (xb1 - xb0) * v / 60.0
    y = t0 + 44
    for head, rows in (
        ('Encuestas nacionales de población, 9 encuestas, 218 397 personas (P658)',
         [('cualquier trastorno por sustancias', 33, RED), ('trastorno por alcohol', 24, RED), ('drogas ilegales', 17, RED)]),
        ('Pacientes en tratamiento, 78 estudios, 1990–2015 (P657)',
         [('alcohol', 42, RED), ('cannabis', 20, RED), ('otras drogas ilegales', 17, RED)]),
        ('Ansiedad a lo largo de la vida, 40 estudios, 14 914 personas (P659)',
         [('cualquier trastorno de ansiedad', 45, PURPLE)]),
    ):
        items.append(text(xl, y + 10, head, 'Roboto-Medium', 8.8, NAVY))
        y += 15
        for lab, v, col in rows:
            items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
            items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
            items.append(text(X(v) + 5, y + 10, '%d %%' % v, 'Roboto-Regular', 8.4, INK))
            y += 13
        y += 5
    y = para(items, xl, y + 9, 'Prevalencias (%) en personas con trastorno bipolar, sin distinguir subtipos. Estudios transversales.', 480, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_comor: gráfico hasta %.0f' % y)
    x, w = 600, 522
    y = t0 + 44
    for head, body in (
        ('Cuánto más que en la población general', 'En las encuestas de población, tener un trastorno bipolar multiplicaba '
         'por 4,1 la probabilidad de un trastorno por alcohol (OR 4,09; IC 95 % 3,37–4,96) y por 5,0 la de un trastorno por '
         'drogas ilegales (OR 4,96; 3,98–6,17). En cinco muestras con controles, la ansiedad era tres veces más frecuente (RR '
         '3,22; 2,41–4,29).'),
        ('Qué cambia respecto a 2007', 'El 46 % de alcohol del ECA (Regier 1990) se refería solo al TB I; las encuestas '
         'posteriores, que agrupan los subtipos, dan un 24 %, y las muestras clínicas, un 42 %. La cifra de ansiedad apenas se '
         'mueve: 42 % en McElroy 2001 y 45 % (IC 95 % 40–51) en el metaanálisis.'),
        ('Discrepancia por subtipo', 'Mantere 2006 halló más ansiedad en el TB II (56,5 %) que en el TB I (35,6 %), pero el '
         'metaanálisis de 13 estudios con ambos subtipos no encontró diferencia (RR 1,07; 0,96–1,20); tampoco la hubo para las '
         'sustancias en las muestras clínicas. La heterogeneidad entre estudios fue alta y quedó sin explicar.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_comor: texto hasta %.0f' % y)


ADD_NEW[T_COMOR] = add_comor

# ------------------------------------------------------------------ cap. 8 · periparto (lote 32)
T_PERI = 'Periparto: ventana, riesgo y vigilancia'


def add_peri(items, n):
    t0, t1 = 568.0, 782.0
    _free(items, t0, n)
    _retag(items, 'F · ventana según el sistema', '| I · qué registra', '| E · P660–P662 (2006–2013) | I · qué registra')
    panel(items, 50, t0, 1141, t1, 'Cuándo y para quién: tres estudios que fechan el riesgo (2006–2013)', accent=PURPLE)
    xl, xb0, xb1 = 68, 290, 530

    def X(v):
        return xb0 + (xb1 - xb0) * v / 80.0
    items.append(text(xl, t0 + 52, 'Riesgo de un episodio afectivo mayor por embarazo y posparto (P661)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 62
    for lab, v, col in (('Bipolar I (980 mujeres)', 50, PURPLE), ('Bipolar II (232 mujeres)', 40, PURPLE),
                        ('Depresión recurrente (573)', 40, GRAY)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, '≈ %d %%' % v, 'Roboto-Regular', 8.4, INK))
        y += 15
    y = para(items, xl, y + 8, 'Cohorte del Reino Unido, 1785 mujeres con 3017 nacidos vivos. Más de dos tercios tuvieron al menos un '
             'episodio perinatal en la vida. La mayoría empezó en el primer mes tras el parto, y la manía o la psicosis, antes '
             'que la depresión.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_peri: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 48
    for head, body in (
        ('Durante el embarazo', 'En 89 embarazadas con trastorno bipolar, eutímicas al concebir, el 71 % tuvo al menos una '
         'recaída en la gestación. Dejar el eutimizante duplicó el riesgo, acortó más de cuatro veces la latencia y multiplicó '
         'por cinco las semanas de enfermedad; la retirada brusca acortó la latencia once veces respecto a la gradual. El 74 % '
         'de las recaídas fue depresiva o mixta y el 47 %, en el primer trimestre (Viguera 2007, P660).'),
        ('Los días de más riesgo', 'En el registro danés de 1973–2005, las primíparas tuvieron el mayor riesgo de un primer '
         'ingreso psiquiátrico entre los días 10 y 19 tras el parto (RR 7,31; IC 95 % 5,44–9,81); en los padres no hubo '
         'exceso (Munk-Olsen 2006, P662).'),
        ('Lectura con las cifras de arriba', 'El 66 % frente al 23 % del metaanálisis (P41) se refiere al posparto según se '
         'tomara o no profilaxis en el embarazo; el 71 % de Viguera, a la gestación. Son ventanas distintas y no se suman.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 7
    if y > t1 - 4:
        L.WARN.append('add_peri: texto hasta %.0f' % y)


ADD_OLD[T_PERI] = add_peri

# ------------------------------------------------------------------ cap. 12 · redes (lote 32)
T_NMA = 'Metaanálisis en red: manía (2022) y depresión bipolar (2024)'


def add_nma(items, n):
    t0, t1 = 552.0, 780.0
    _free(items, t0, n)
    _retag(items, 'E · P559 (2022), P560 (2024)', 'P560 (2024) |', 'P560 (2024); P83 (2011), P86 (2020), P84 (2023) |')
    panel(items, 50, t0, 1141, t1, 'Cinco redes en orden de publicación: qué se mantiene y qué cambia (2011–2024)', accent=NAVY)
    rows = [
        ['2011 · Cipriani (P83)', 'Manía', '68 · 16 073', 'Diez fármacos superan al placebo; el haloperidol encabeza (DME −0,56). '
         'Gabapentina, lamotrigina y topiramato, no.'],
        ['2020 · Bahji (P86)', 'Depresión', '50 · 11 448', 'Divalproato, olanzapina con fluoxetina, olanzapina, quetiapina, '
         'cariprazina y lamotrigina, sí; litio, aripiprazol e ISRS, no.'],
        ['2022 · Kishi (P559)', 'Manía', '72 · 16 442', 'Trece fármacos superan al placebo en respuesta.'],
        ['2023 · Yildiz (P84)', 'Depresión', '101 · 20 081', 'Con confianza moderada, siete opciones: de olanzapina con fluoxetina '
         '(DME 0,41) a lamotrigina (0,16).'],
        ['2024 · Li (P560)', 'Depresión', '16 · 7 234', 'Solo los cinco antipsicóticos aprobados por la FDA.'],
    ]
    _tab(items, 68, t0 + 46, [140, 70, 80, 400], ['Red', 'Fase', 'ECA · pacientes', 'Resultado principal'], rows, size=8.6,
         lead=10.6, pad=3.0, where='nma', ymax=t1 - 6)
    x, w = 838, 286
    y = t0 + 46
    for head, body in (
        ('Lo que concluía la red de 2011', 'En la manía, los antipsicóticos superaron en conjunto a los eutimizantes, y la '
         'olanzapina, la quetiapina y la risperidona causaron menos abandonos que el litio.'),
        ('Discrepancias', 'El divalproato es eficaz en la red de 2020, pero no figura entre las opciones con confianza '
         'moderada en la de 2023. La lurasidona no alcanza el umbral en el conjunto de 2020, pero sí en el bipolar I. '
         'En 2023, los antidepresivos parecen eficaces como clase, con más viraje que los antipsicóticos.'),
    ):
        y = para(items, x, y, head, w, size=9.6, lead=12.2, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=8.8, lead=11.2, color=INK) + 7
    if y > t1 - 4:
        L.WARN.append('add_nma: texto hasta %.0f' % y)


ADD_NEW[T_NMA] = add_nma

# ------------------------------------------------------------------ cap. 10 · respuesta al litio (lote 33)
T_LIRESP = 'Respuesta al litio y biomarcadores digitales'


def add_liresp(items, n):
    t0, t1 = 572.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · ConLiGen (P107)', '| G · ideograma', '| E · P663–P665 (2002–2018) | G · ideograma')
    panel(items, 50, t0, 1141, t1, 'Antes y después del locus: familia, clínica y carga poligénica (2002–2018)', accent=PURPLE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 80.0
    items.append(text(xl, t0 + 50, 'Respuesta inequívoca al litio profiláctico (Grof 2002, P663)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, col in (('Familiares bipolares de respondedores (24)', 67, PURPLE), ('Serie consecutiva de una clínica (40)', 35, GRAY)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, '%d %%' % v, 'Roboto-Regular', 8.4, INK))
        y += 15
    y = para(items, xl, y + 8, 'Familiares identificados en las familias de 106 respondedores; p = 0,014. La agrupación familiar es el '
             'argumento clínico más antiguo para buscar una base genética de la respuesta.', 470, size=8.4, lead=10.8, color=GRAY)
    y = para(items, xl, y + 8, 'Lo que mejor predecía la respuesta en 2010 seguía siendo el perfil clínico: remisiones completas, '
             'curso episódico, historia familiar bipolar, poca comorbilidad y una presentación próxima a la descripción de '
             'Kraepelin (Grof 2010, P664).', 470, size=8.8, lead=11.4, color=INK)
    if y > t1 - 6:
        L.WARN.append('add_liresp: izquierda hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('Carga poligénica de esquizofrenia', 'En 2586 pacientes de ConLiGen evaluados entre 2008 y 2013, una carga poligénica '
         'baja para esquizofrenia se asoció con mejor respuesta a largo plazo: frente al decil más alto, la OR de respuesta fue '
         '3,46 (IC 95 % 1,42–8,41) en el primer decil y 2,03 (0,86–4,81) en el noveno. El análisis combinado señaló 15 loci, '
         'relacionados con el complejo HLA y con citocinas inflamatorias (Amare 2018, P665).'),
        ('Lectura', 'Las tres líneas apuntan en la misma dirección que la lámina: la respuesta al litio es en parte un rasgo '
         'heredable y se parece más al cuadro clásico. Ninguna ofrece todavía una prueba para decidir en un paciente concreto; '
         'la falta de respuesta llega a cerca del 30 % según el mismo trabajo.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_liresp: texto hasta %.0f' % y)


ADD_OLD[T_LIRESP] = add_liresp

# ------------------------------------------------------------------ cap. 16 · suicidio (lote 33)
T_SUIC = 'Suicidio bipolar: mortalidad estandarizada y riesgo vital'


def add_suic(items, n):
    t0, t1 = 566.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; estudios de 1937 a 2005)', '| E · opinión de expertos, 2007',
           '| E · P666–P668 (2011–2019) | E · opinión de expertos, 2007')
    panel(items, 50, t0, 1141, t1, 'Después de 2007: un metaanálisis de mortalidad, un registro nacional y la tentativa', accent=RED)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 20.0
    items.append(text(xl, t0 + 50, 'Riesgo absoluto de suicidio hasta 36 años tras el primer contacto, Dinamarca (%) (P667)',
                      'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, col in (('Varones con TB y autolesión', 17.08, RED), ('Varones con TB', 7.77, RED),
                        ('Mujeres con TB', 4.78, RED), ('Varones sin trastorno', 0.72, GRAY), ('Mujeres sin trastorno', 0.26, GRAY)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, max(X(v), xb0 + 1.5), y + 12, 2, fill=col))
        items.append(text(max(X(v), xb0 + 1.5) + 5, y + 10, ('%.2f' % v).replace('.', ',') + ' %', 'Roboto-Regular', 8.4, INK))
        y += 14
    y = para(items, xl, y + 8, '176 347 personas nacidas entre 1955 y 1991, seguidas desde su primer contacto con los servicios '
             'especializados (mediana de 18 años), con cinco controles por persona. El abuso de sustancias y la depresión '
             'comórbida también elevaban el riesgo.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_suic: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('Mortalidad estandarizada', 'En 31 estudios, la razón de mortalidad por suicidio fue 14,44 (IC 95 % 12,43–16,78), la '
         'de muerte violenta de otro tipo, 3,68, y la de cualquier causa, 2,05; la heterogeneidad fue muy alta (I² 96 %). '
         'Las causas naturales también estaban elevadas, sobre todo las respiratorias (2,92) y las circulatorias (1,73) '
         '(Hayes 2015, P666).'),
        ('Tentativa', 'En 79 estudios con 33 719 pacientes, un 33,9 % (IC 95 % 31,3–36,6) había hecho al menos una tentativa; la '
         'cifra era mayor en mujeres, en el bipolar I, en el no especificado y en la ciclación rápida (Dong 2019, P668).'),
        ('Discrepancia con las cifras clásicas', 'El riesgo vital del 19 % de las series antiguas (arriba) baja al 4,8–7,8 % '
         'en el registro danés, cuyos autores advierten que sus estimaciones son menores que las más citadas; la razón de '
         'mortalidad metaanalítica queda algo por debajo del intervalo de 15–22.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 7
    if y > t1 - 4:
        L.WARN.append('add_suic: texto hasta %.0f' % y)


ADD_NEW[T_SUIC] = add_suic

# ------------------------------------------------------------------ cap. 16 · genética del suicidio (lote 34)
T_SUIGEN = 'Genética del suicidio: gemelos y adopción'


def add_suigen(items, n):
    t0, t1 = 566.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; tablas 8–2 y 8–3', '| G · % calculados', '| E · P669–P670 (2011–2019) | G · % calculados')
    panel(items, 50, t0, 1141, t1, 'Del gemelo al genoma: un registro nacional y un GWAS (2011–2019)', accent=PURPLE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 4.0
    items.append(text(xl, t0 + 50, 'Suicidio en familiares de 83 951 suicidas, Suecia 1952–2003 (OR frente a controles; P669)',
                      'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, txt in (('Hermanos completos (50 % genético)', 3.1, '3,1 [2,8–3,5]'), ('Hijos (50 % genético)', 2.0, '2,0 [1,9–2,2]'),
                        ('Medio hermanos maternos (25 %)', 1.7, '1,7 [1,1–2,7]')):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=PURPLE))
        items.append(text(X(v) + 5, y + 10, txt, 'Roboto-Regular', 8.4, INK))
        y += 15
    items.append(line_top(X(1), t0 + 60, X(1), y, stroke=GRAY, lw=0.6))
    y = para(items, xl, y + 10, 'A igual parentesco genético, los hermanos (más ambiente compartido) tenían más riesgo que los hijos; '
             'a igual ambiente, los hermanos completos más que los medio hermanos. Los autores concluyen que la agregación es '
             'sobre todo genética, con una parte de ambiente familiar compartido. Población total de 11,4 millones; la línea '
             'marca OR = 1.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_suigen: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('El primer GWAS grande de la tentativa', 'El Psychiatric Genomics Consortium comparó, dentro de cada diagnóstico, a '
         'quienes habían hecho una tentativa con quienes no: en el trastorno bipolar, 3.264 frente a 5.500. Halló tres loci '
         'significativos, uno de ellos en el bipolar, que no se replicaron en UK Biobank ni en iPSYCH. La carga poligénica de '
         'depresión mayor se asoció con la tentativa en los tres trastornos, pero explicó muy poco: un 0,24 % de la varianza '
         'en el bipolar (Mullins 2019, P670).'),
        ('Lectura', 'Los dos trabajos coinciden con la lámina en que la conducta suicida tiene un componente heredable en parte '
         'distinto del propio trastorno. Ninguno ofrece un marcador individual, y ambos usan definiciones distintas (suicidio '
         'consumado en el registro, tentativa en el GWAS).'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_suigen: texto hasta %.0f' % y)


ADD_NEW[T_SUIGEN] = add_suigen

# ------------------------------------------------------------------ cap. 13 · carga metabólica (lote 34)
T_METAB = 'Carga metabólica y endocrina comparada'


def add_metab(items, n):
    t0, t1 = 574.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · red de Kadakia (P85)', '| I · ensayos cortos', '| E · P671–P672 (2013–2015) | I · ensayos cortos')
    panel(items, 50, t0, 1141, t1, 'Fuera de los ensayos: síndrome metabólico y diabetes en el trastorno bipolar (2013–2015)',
          accent=OCHRE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 70.0
    items.append(text(xl, t0 + 50, 'Síndrome metabólico, 37 publicaciones, 6983 pacientes (%) (P671)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, txt, col in (('Global', 37.3, '37,3', OCHRE), ('Con antipsicótico', 45.3, '45,3', OCHRE),
                             ('Sin antipsicótico', 32.4, '32,4', GRAY), ('Australia y Nueva Zelanda', 64.2, '64,2', OCHRE),
                             ('Norteamérica', 49.3, '49,3', OCHRE)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, txt + ' %', 'Roboto-Regular', 8.4, INK))
        y += 14
    y = para(items, xl, y + 8, 'Cualquier criterio estandarizado. Frente a la población general, OR 1,98 (IC 95 % 1,74–2,25); con '
             'antipsicótico frente a sin él, OR 1,72 (1,24–2,38). La región fue el moderador más fuerte.', 470, size=8.4,
             lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_metab: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('Diabetes tipo 2', 'En 19 estudios con 18 060 personas, la prevalencia fue del 9,4 % (IC 95 % 6,5–12,7), el doble que en '
         'controles de igual edad y sexo (RR 1,98; 1,6–2,4). No se encontraron moderadores; la prevalencia seguía a la de la '
         'población de fondo (Vancampfort 2015, P672).'),
        ('Lectura con los ensayos de arriba', 'Los ensayos de 6–8 semanas miden kilos ganados; estos estudios transversales '
         'miden el resultado acumulado de años de enfermedad, tratamiento y estilo de vida. Que el síndrome metabólico sea '
         'más frecuente con antipsicótico es coherente con el gradiente de la red, pero un diseño transversal no permite '
         'atribuirlo solo al fármaco.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_metab: texto hasta %.0f' % y)


ADD_OLD[T_METAB] = add_metab

# ------------------------------------------------------------------ cap. 4 · mixticidad (lote 35)
T_MIX = 'Estados mixtos: genealogía y definiciones'


def add_mix(items, n):
    t0, t1 = 572.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · P137–P140, P143–P146', '| G · cronología', '| E · P673–P674 (1992, 2021) | G · cronología')
    panel(items, 50, t0, 1141, t1, 'Dos momentos de la misma pregunta: la manía disfórica (1992) y el especificador del DSM-5 (2013–2020)',
          accent=PURPLE)
    xl, xb0, xb1 = 68, 300, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 45.0
    items.append(text(xl, t0 + 50, 'Rasgos mixtos DSM-5, 17 estudios y 20 muestras, 2013–2020 (%) (P674)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 62
    for lab, v, lo, hi, col in (('Episodio depresivo mayor', 11.6, 7.9, 16.7, PURPLE),
                                ('Episodio maníaco o hipomaníaco', 26.8, 17.0, 39.5, RED)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(line_top(X(lo), y + 7, X(hi), y + 7, stroke=INK, lw=0.7))
        items.append(text(X(hi) + 5, y + 10, ('%.1f %% [%.1f–%.1f]' % (v, lo, hi)).replace('.', ','), 'Roboto-Regular', 8.4, INK))
        y += 17
    y = para(items, xl, y + 8, 'En el trastorno depresivo mayor de los países de Asia oriental, la prevalencia fue de 0 a 2,2 %. La '
             'heterogeneidad no se explicó por subgrupos, y la mayoría de los estudios tenía un riesgo de sesgo moderado o alto '
             '(Na 2021).', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_mix: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('1992: la manía disfórica como estado propio', 'McElroy y colaboradores revisaron los estudios de manía disfórica o '
         'mixta. Algunos la hallaban más grave, más frecuente en mujeres, con más suicidalidad, inicio más precoz, más depresión '
         'personal y familiar, más abuso de alcohol o sedantes, peor evolución y peor respuesta al litio; otros no la '
         'distinguían de la manía típica. Atribuyeron la inconsistencia a las definiciones y propusieron criterios operativos '
         'preliminares (P673).'),
        ('Lectura con el gráfico de arriba', 'El 11,6 % metaanalítico casi triplica el 4,6 % de la muestra coreana (P160), y '
         'el 26,8 % de las manías queda por debajo del «al menos 30 %» de P145. Treinta años después de McElroy, la frecuencia '
         'de lo mixto sigue dependiendo sobre todo de la definición, la muestra y la región.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_mix: texto hasta %.0f' % y)


ADD_OLD[T_MIX] = add_mix

# ------------------------------------------------------------------ cap. 2 · WPA 2002 (lote 35)
T_WPA = 'WPA 2002: límites del espectro y pronóstico'


def add_wpa(items, n):
    t0, t1 = 566.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · L15 (2002), cap. 1', '| relación con', '| E · P675 (2003), P676 (2014) | relación con')
    panel(items, 50, t0, 1141, t1, 'Una afirmación de 2002 puesta a prueba: la ciclación rápida en dos revisiones posteriores',
          accent=TEAL)
    xl, xb0, xb1 = 68, 330, 520

    def X(v):
        return xb0 + (xb1 - xb0) * v / 80.0
    items.append(text(xl, t0 + 50, 'Metaanálisis de 20 estudios clínicos, 1974–2002 (%) (P675)', 'Roboto-Medium', 8.8, NAVY))
    y = t0 + 60
    for lab, v, col in (('Prevalencia en ingresos consecutivos (2054)', 16.3, TEAL),
                        ('Sin recurrencias con litio · cicladores rápidos', 34, TEAL),
                        ('Sin recurrencias con litio · no rápidos', 47, GRAY),
                        ('Respuesta parcial al litio · cicladores rápidos', 59, TEAL),
                        ('Respuesta parcial al litio · no rápidos', 65, GRAY),
                        ('Ciclación precedida de antidepresivos', 46, OCHRE)):
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', 8.4, GRAY))
        items.append(rect_top(xb0, y + 2, X(v), y + 12, 2, fill=col))
        items.append(text(X(v) + 5, y + 10, ('%g %%' % v).replace('.', ','), 'Roboto-Regular', 8.4, INK))
        y += 14
    y = para(items, xl, y + 8, 'Mujeres y bipolar II, con un efecto pequeño pero significativo. El hipotiroidismo solo se asoció '
             'con la ciclación rápida actual, no con la de toda la vida. Del papel causal de los antidepresivos faltan datos '
             'sistemáticos.', 470, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('add_wpa: gráfico hasta %.0f' % y)
    x, w = 580, 542
    y = t0 + 50
    for head, body in (
        ('2014: una revisión de 119 artículos', 'La prevalencia anual de ciclación rápida entre todos los pacientes bipolares '
         'oscila entre el 5 y el 33,3 %, y la de toda la vida entre el 25,8 y el 43 %. Se asocia con un curso más largo, un '
         'inicio más precoz, más consumo de alcohol y drogas y más suicidalidad. Parece un fenómeno transitorio, que empeora '
         'el trastorno, y no un subtipo estable (Carvalho y colaboradores, con Fountoulakis, P676).'),
        ('Lectura frente al texto de 2002', 'Las dos revisiones confirman lo que Akiskal daba por consistente, que es una fase '
         'transitoria y más frecuente en el bipolar II. La cifra de «hasta el 20 %» encaja con la prevalencia anual y con el '
         '16,3 % de Kupka, pero no con la de toda la vida, que llega al 43 %. Kupka corrige además la idea de que el litio no '
         'sirve en la ciclación rápida: más de la mitad respondía al menos en parte.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_wpa: texto hasta %.0f' % y)


ADD_NEW[T_WPA] = add_wpa

# ------------------------------------------------------------------ cap. 13 · carga motora (lote 35)
T_MOTOR = 'Seguridad: alertas por fármaco y carga motora'


def add_motor(items, n):
    t0, t1 = 572.0, 782.0
    _free(items, t0, n)
    _retag(items, 'E · tablas de acontecimientos adversos y fichas', '| I · porcentajes', '| E · P677 (2008) | I · porcentajes')
    panel(items, 50, t0, 1141, t1, 'El mismo fármaco mueve más en el bipolar: número necesario para dañar frente al placebo (P677)',
          accent=RED)
    rows = [
        ['Haloperidol', 'Acatisia', '4', '7'],
        ['Haloperidol', 'SEP global', '3', '5'],
        ['Haloperidol', 'Anticolinérgicos', '2', '4'],
        ['Ziprasidona', 'SEP global', '11', '19'],
        ['Ziprasidona', 'Anticolinérgicos', '5', '9'],
        ['Risperidona', 'SEP global · anticolinérgicos', '5 · 5', '—'],
        ['Aripiprazol', 'Acatisia', '9 (manía) · 5 (depresión)', '—'],
        ['Quetiapina', 'SEP global', '19 (depresión)', '—'],
    ]
    _tab(items, 68, t0 + 46, [110, 170, 150, 90], ['Fármaco', 'Efecto', 'NND · trastorno bipolar', 'NND · esquizofrenia'], rows,
         size=8.6, lead=10.4, pad=2.6, where='motor', ymax=t1 - 6)
    x, w = 620, 502
    y = t0 + 46
    for head, body in (
        ('De dónde salen', 'Revisión de ensayos doble ciego, controlados con placebo y en monoterapia con dosis comparables: 11 '
         'en manía, 4 en depresión bipolar y 8 en esquizofrenia (Gao y colaboradores, 2008). «—»: sin cifra significativa en '
         'el resumen para esquizofrenia. Cuanto menor es el NND, más frecuente es el daño.'),
        ('Lectura', 'Los autores concluyen que los pacientes bipolares, sobre todo en depresión, son más vulnerables a los '
         'trastornos del movimiento agudos por antipsicóticos que los pacientes con esquizofrenia. Es coherente con las cifras '
         'de acatisia de arriba: la dosis que se tolera en la esquizofrenia no sirve como referencia en el bipolar.'),
    ):
        y = para(items, x, y, head, w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=9.0, lead=11.6, color=INK) + 8
    if y > t1 - 4:
        L.WARN.append('add_motor: texto hasta %.0f' % y)


ADD_OLD[T_MOTOR] = add_motor


# ------------------------------------------------------------------ cap. 13 · hoja longitudinal (lote 35)
T_HOJA = 'Hoja longitudinal farmacológica del caso'


def add_hoja(items, n):
    t0, t1 = 548.0, 782.0
    _free(items, t0, n)
    _retag(items, 'I · plantilla sin puntuación validada', '| integra', '| E · P678–P679 (1997, 2000) | integra')
    panel(items, 50, t0, 1141, t1, 'Un registro que sí está validado: el método del gráfico vital prospectivo del NIMH (LCM-p)',
          accent=TEAL)
    rows = [
        ['1997 · P678', '30 pacientes, TB I y II, ensayo doble ciego de litio y carbamazepina (2 años)', 'HAM-D 0,86 · BDI 0,73 · '
         'YMRS 0,61 · GAS −0,81; kappa interobservador satisfactorio hasta 14 días antes de la entrevista'],
        ['2000 · P679', '270 pacientes de cinco centros de la Stanley Foundation Bipolar Network', 'IDS-C −0,785 · YMRS 0,656 · '
         'GAF −0,732 (todas p < 0,001)'],
    ]
    _tab(items, 68, t0 + 46, [90, 330, 330], ['Validación', 'Muestra', 'Correlación con escalas estándar (r)'], rows, size=8.8,
         lead=11.0, pad=3.2, where='lcm', ymax=t1 - 6)
    x, w = 868, 256
    y = t0 + 46
    y = para(items, x, y, 'Qué es', w, size=9.8, lead=12.4, color=NAVY, font='Roboto-Bold')
    y = para(items, x, y + 1, 'Una puntuación diaria de la gravedad del ánimo según el grado de deterioro funcional que causa, '
             'continua con el gráfico retrospectivo del curso previo.', w, size=9.0, lead=11.6, color=INK) + 8
    y2 = para(items, 68, t0 + 150, 'Lectura: la hoja de esta lámina es una plantilla editorial sin puntuación validada. Para '
              'cuantificar el curso día a día, el método del NIMH tiene datos de fiabilidad y validez publicados, y su lógica es la '
              'misma que la de las láminas longitudinales del atlas: fechar cada episodio y cada cambio para poder relacionarlos.',
              760, size=9.0, lead=11.6, color=GRAY)
    if max(y, y2) > t1 - 4:
        L.WARN.append('add_hoja: texto hasta %.0f' % max(y, y2))


ADD_OLD[T_HOJA] = add_hoja


# ================================================================== lote 36 · huecos medios del cap. 1
def _cols(items, t0, t1, x, w, blocks, tag):
    y = t0 + 50
    for head, body in blocks:
        y = para(items, x, y, head, w, size=9.6, lead=12.2, color=NAVY, font='Roboto-Bold')
        y = para(items, x, y + 1, body, w, size=8.9, lead=11.4, color=INK) + 7
    if y > t1 - 2:
        L.WARN.append('%s: texto hasta %.0f' % (tag, y))
    return y


def _bars(items, xl, y, xb0, xb1, vmax, rows, color, size=8.4):
    for lab, v, txt in rows:
        items.append(text(xl + 10, y + 10, lab, 'Roboto-Regular', size, GRAY))
        items.append(rect_top(xb0, y + 2, xb0 + (xb1 - xb0) * v / vmax, y + 12, 2, fill=color))
        items.append(text(xb0 + (xb1 - xb0) * v / vmax + 5, y + 10, txt, 'Roboto-Regular', size, INK))
        y += 15
    return y


# ------------------------------------------------------------------ p. 16 · catatonia
T_FENOM = 'Fenomenología más allá de los criterios'


def add_fenom(items, n):
    t0, t1 = 610.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P193 (revisión), P200', '| F · especificador', '| E · P680 (2018) | F · especificador')
    tpl = [x for x in items if x['k'] == 'text' and x['text'].startswith('mixtos, más gravedad')]
    prv = [x for x in items if x['k'] == 'text' and x['text'].startswith('Diferencial urgente con el delirium')]
    assert len(tpl) == 1 and len(prv) == 1, (len(tpl), len(prv))
    tpl, lead = tpl[0], prv[0]['y'] - tpl[0]['y']
    w = sw('Delirante: obnubilación profunda, inicio brusco, desorientación, inquietud, miedo, confabulación.',
           tpl['font'], tpl['size'])
    lines = wrap('Intersubjetividad. Doerr-Zegers lee la pérdida de la distancia social como un fallo de la «apresentación» '
                 'husserliana: el maníaco no capta el sentido compartido de la situación, como la paciente de Binswanger '
                 'que pide clases al organista en plena misa (P776).', tpl['font'], tpl['size'], w + 4)
    for k, ln in enumerate(lines):
        c = dict(tpl)
        c['text'] = ln
        c['y'] = tpl['y'] - lead * (k + 1.6)
        items.append(c)
    if 842 - c['y'] > 420:
        L.WARN.append('add_fenom: Dörr hasta %.0f' % (842 - c['y']))
    _retag(items, 'E · P193 (revisión), P200', '| F · especificador', '| I · P776 (2011) | F · especificador')
    panel(items, 50, t0, 1141, t1, 'Cuánta catatonia se ve según dónde y cómo se mire: metaanálisis de 74 estudios (P680)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Prevalencia media de catatonia por subgrupo (%), datos de 1935–2017', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 500, 25.0, (
        ('Todas las muestras (k = 80; 110 764)', 9.0, '9,0'),
        ('Pacientes en TEC o con CPK elevada', 23.9, '23,9'),
        ('Muestras de menos de 100 pacientes', 20.7, '20,7'),
        ('Muestras psiquiátricas mixtas', 5.7, '5,7'),
        ('Consultas externas de psiquiatría', 3.2, '3,2'),
        ('Muestras de más de 1000 pacientes', 2.3, '2,3'),
    ), RED)
    if y > t1 - 6:
        L.WARN.append('add_fenom: barras hasta %.0f' % y)
    _cols(items, t0, t1, 580, 542, (
        ('Lo que mide el metaanálisis', 'Solmi y colaboradores reunieron 74 estudios publicados hasta febrero de 2017. La '
         'prevalencia media fue del 9,0 % y bajó al 7,8 % en el subgrupo con poca heterogeneidad. La metarregresión asoció '
         'más catatonia a las muestras pequeñas y a una menor proporción de depresión mayor; el año de recogida de datos y la '
         'escala empleada no la modificaron (Solmi 2018, P680).'),
        ('Cómo leer el 31 % de la manía', 'La cifra de la barra superior izquierda procede de 61 ingresados, es decir, de una '
         'muestra pequeña y hospitalaria, justo las condiciones en las que el metaanálisis encuentra las prevalencias más '
         'altas. La heterogeneidad fue extrema (I² = 98 %), de modo que ninguna cifra única describe la catatonia afectiva.'),
    ), 'add_fenom')


ADD_OLD[T_FENOM] = add_fenom

# ------------------------------------------------------------------ p. 17 · síntomas de manía
T_MANSX = 'Manía: síntomas afectivos y cognitivos'


def add_mansx(items, n):
    t0, t1 = 614.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007), tablas 2–1 y 2–3', '| I · medias ponderadas', '| E · P681–P682 (1998) | I · medias ponderadas')
    panel(items, 50, t0, 1141, t1, 'La serie de Cassidy (Duke, 1998): manía pura frente a mixta y cinco factores independientes',
          accent=PURPLE)
    _cols(items, t0, t1, 68, 500, (
        ('316 ingresados con criterios DSM-III-R (P681)', 'Los signos más frecuentes fueron la activación motora, el '
         'pensamiento acelerado, la presión del habla y la reducción del sueño. El ánimo disfórico, la labilidad, la ansiedad, '
         'la culpa, la suicidalidad y la irritabilidad fueron más comunes en el episodio mixto; la grandiosidad, la euforia y '
         'la presión del habla, en la manía pura. La paranoia no difirió entre ambos grupos, y la suicidalidad apareció en el '
         '7 % del total, incluidos pacientes que no cumplían criterios de episodio mixto.'),
        ('Lectura', 'Los autores concluyen que la manía no es un estado puramente eufórico y que la definición DSM-III-R del '
         'episodio mixto es probablemente demasiado rígida (Cassidy 1998).'),
    ), 'add_mansx')
    x = 600
    items.append(text(x, t0 + 50, 'Análisis factorial de 237 pacientes (204 maníacos y 33 mixtos; P682)', 'Roboto-Bold', 9.6, NAVY))
    y = t0 + 66
    for k, (f, d) in enumerate((
        ('1 · Disforia', 'ánimo depresivo, labilidad, culpa, ansiedad y suicidalidad; carga negativa de la euforia'),
        ('2 · Aceleración psicomotora', ''), ('3 · Psicosis', ''), ('4 · Aumento de la función hedónica', ''),
        ('5 · Agresividad irritable', ''))):
        items.append(text(x + 6, y, f, 'Roboto-Medium', 8.9, PURPLE if k == 0 else INK))
        if d:
            y = para(items, x + 150, y, d, 372, size=8.6, lead=11.0, color=GRAY) - 11.0
        y += 12
    y = para(items, x, y + 4, 'La puntuación del factor de disforia tuvo una distribución bimodal, compatible con que el estado '
             'mixto sea un estado distinto; los otros cuatro fueron unimodales. No apareció un factor general de gravedad '
             '(Cassidy 1998, P682).', 522,
             size=8.9, lead=11.4, color=INK)
    if y > t1 - 2:
        L.WARN.append('add_mansx: factores hasta %.0f' % y)


ADD_NEW[T_MANSX] = add_mansx

# ------------------------------------------------------------------ p. 20 · depresión bipolar frente a unipolar
T_DEPSX = 'Depresión bipolar: síntomas somáticos y psicosis'


def add_depsx(items, n):
    t0, t1 = 626.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007), tabla 2–12', '| I · tres series pequeñas', '| E · P683–P684 (2008, 2011) | I · tres series pequeñas')
    panel(items, 50, t0, 1141, t1, 'Dos comparaciones con la depresión unipolar (2008 y 2011): qué rasgos inclinan hacia un curso bipolar',
          accent=TEAL)
    rows = [
        ['Psicosis en la depresión', 'Sí', 'Sí'],
        ['Variación diurna o empeoramiento matutino', 'Sí', 'Sí'],
        ['Hipersomnia', 'Sí', '—'],
        ['Despertar precoz', '—', 'Sí'],
        ['Enlentecimiento psicomotor, dificultad para pensar', '—', 'Sí'],
        ['Más episodios depresivos y más breves', 'Sí', '—'],
    ]
    _tab(items, 68, t0 + 48, [250, 110, 120], ['Rasgo asociado a la depresión bipolar', 'Forty 2008', 'Mitchell 2011'], rows,
         size=8.6, lead=10.6, pad=1.6, hsize=8.8, where='depsx', ymax=t1 - 4)
    items.append(text(68, t1 - 7, 'El guion indica que el estudio no informa de ese rasgo.',
                      'Roboto-Regular', 8.0, GRAY))
    _cols(items, t0, t1, 600, 522, (
        ('Las muestras', 'Forty y colaboradores compararon 443 pacientes bipolares con 593 unipolares (P683). Mitchell y '
         'colaboradores, 246 pacientes con trastorno bipolar I o II con 120 familiares con depresión mayor dentro de '
         'familias bipolares; el enfoque probabilístico dio un valor predictivo positivo del 74 al 82 % según el '
         'umbral (P684).'),
        ('Discrepancia', 'Ambos coinciden en la psicosis y la variación diurna, pero discrepan en el sueño: hipersomnia en la '
         'muestra galesa y despertar precoz en la australiana; la tabla 2–12 recoge ambos.'),
    ), 'add_depsx')


ADD_NEW[T_DEPSX] = add_depsx

# ------------------------------------------------------------------ p. 21 · tiempo vivido
T_TIEMPO = 'Vivencia y tiempo vivido en la depresión'


def add_tiempo(items, n):
    t0, t1 = 600.0, 781.0
    _free(items, t0, n)
    tpl = [x for x in items if x['k'] == 'text' and abs(x['x'] - 812) < 1 and abs(842 - x['y'] - 268.0) < 1]
    assert len(tpl) == 1, len(tpl)
    tpl = tpl[0]
    for k, ln in enumerate(wrap('Doerr-Zegers, desde Husserl: en el autorreproche, el futuro invade el pasado; en la idea '
                                'delirante, una posibilidad se vive como ya ocurrida (P776).', tpl['font'], tpl['size'], 300)):
        c = dict(tpl)
        c['text'] = ln
        c['y'] = 842 - (289.6 + 16.6 * k)
        items.append(c)
    if k > 2:
        L.WARN.append('add_tiempo: Dörr ocupa %d líneas' % (k + 1))
    _retag(items, 'I · fenomenología (P64, P66)', '| H · desincronización', '| E · P685 (2015) | H · desincronización')
    _retag(items, 'I · fenomenología', 'I · fenomenología (P64, P66)', 'I · fenomenología (P64, P66, P776)')
    panel(items, 50, t0, 1141, t1, 'El tiempo vivido frente al tiempo medido: metaanálisis de 16 estudios (Thönes y Oberfeld, 2015; P685)',
          accent=NAVY)
    xl = 68
    items.append(text(xl, t0 + 50, 'Tamaño del efecto (g de Hedges), 433 pacientes deprimidos frente a 485 controles',
                      'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 330, 500, 1.0, (
        ('Flujo subjetivo del tiempo, más lento', 0.66, '0,66 (p = 0,033)'),
        ('Discriminación de duraciones, peor', 0.38, '0,38 (p = 0,079; tendencia)'),
    ), NAVY)
    y = para(items, xl, y + 16, 'La estimación verbal, la producción y la reproducción de intervalos no difirieron de forma '
             'significativa, y la duración del intervalo no modificó el resultado. En la producción hubo una tendencia a '
             'alargar los intervalos cortos y acortar los largos.', 470, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_tiempo: gráfico hasta %.0f' % y)
    _cols(items, t0, t1, 580, 542, (
        ('Qué añade a las tarjetas de arriba', 'Los pacientes deprimidos sienten que el tiempo pasa más despacio, con un efecto '
         'mediano, pero juzgan las duraciones casi igual que los controles. La lentitud vivida que describen Fuchs (P64) y el '
         'estudio cualitativo (P65) pertenece, por tanto, a la experiencia del tiempo y no a un reloj interno averiado.'),
        ('Límites', 'Los 16 estudios tratan la depresión en general y no separan la bipolar. Los autores señalan que la '
         'medicación y el sistema dopaminérgico no se han estudiado lo bastante para analizarlos.'),
    ), 'add_tiempo')


ADD_OLD[T_TIEMPO] = add_tiempo


# ================================================================== lote 37 · huecos medios de los caps. 1, 2 y 4
# ------------------------------------------------------------------ p. 24 · temperamentos
T_TEMP = 'Temperamentos afectivos'


def add_temp(items, n):
    t0, t1 = 598.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P28 (TEMPS-A)', '| I · rasgos de base', '| E · P687 (2016) | I · rasgos de base')
    panel(items, 50, t0, 1141, t1, 'Un continuo, no un corte: metaanálisis de 26 estudios con el TEMPS (Solmi y colaboradores, 2016; P687)',
          accent=NAVY)
    rows = [
        ['Ciclotímico', 'Sanos < unipolar < bipolar; familiares de bipolares, intermedios'],
        ['Irritable', 'Sanos < unipolar < bipolar; familiares, intermedios'],
        ['Hipertímico', 'Unipolar < bipolar < sanos'],
        ['Depresivo', 'Más bajo en sanos; bipolar y unipolar no difieren'],
        ['Ansioso', 'Más bajo en sanos; bipolar y unipolar no difieren; bipolar > familiares > sanos'],
    ]
    _tab(items, 68, t0 + 48, [110, 380], ['Temperamento', 'Orden de las puntuaciones medias'], rows, size=8.8, lead=10.8,
         pad=3.0, hsize=9.0, where='temp', ymax=t1 - 4)
    _cols(items, t0, t1, 600, 522, (
        ('Las muestras', 'El metaanálisis reunió 2025 pacientes bipolares, 1283 con depresión mayor, 436 familiares de primer '
         'grado de bipolares y 1757 controles sanos, además de pequeños grupos con TDAH (56) y trastorno límite (43). En tres '
         'estudios, el TDAH y el trastorno bipolar no difirieron en ningún temperamento.'),
        ('Lectura para la lámina', 'Los temperamentos ciclotímico e irritable separan mejor el polo bipolar; el hipertímico no '
         'marca el trastorno, porque los controles puntúan más alto. Los autores señalan que se mezclaron distintas versiones '
         'del TEMPS y que hubo pocas comparaciones con el TDAH y el trastorno límite.'),
    ), 'add_temp')


ADD_OLD[T_TEMP] = add_temp

# ------------------------------------------------------------------ p. 32 · prevalencia
T_PREV7 = 'Bipolar I en la población: siete países, 1980–2005'


def add_prev7(items, n):
    t0, t1 = 628.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007), tablas 5–3', '| I · métodos no idénticos', '| E · P688, P196 | I · métodos no idénticos')
    panel(items, 50, t0, 1141, t1, 'Dos síntesis posteriores: un metaanálisis de 25 estudios (2015) y la encuesta de la OMS (2011)',
          accent=TEAL)
    xl = 68
    items.append(text(xl, t0 + 50, 'Prevalencia vital (%)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 500, 2.0, (
        ('Bipolar I, metaanálisis 2015 (P688)', 1.06, '1,06 [0,81–1,31]'),
        ('Bipolar I, OMS 2011 (P196)', 0.6, '0,6'),
        ('Bipolar II, metaanálisis 2015', 1.57, '1,57 [1,15–1,99]'),
        ('Bipolar II, OMS 2011', 0.4, '0,4'),
    ), TEAL)
    if y > t1 - 4:
        L.WARN.append('add_prev7: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Las fuentes', 'Clemente y colaboradores combinaron 25 estudios poblacionales con 276 221 participantes; la prevalencia '
         'a un año fue del 0,71 % para el tipo I y del 0,50 % para el tipo II, y la del tipo I fue mayor con criterios DSM-IV '
         'que con DSM-III o DSM-III-R (P688). La encuesta de la OMS entrevistó a 61 392 adultos de 11 países con la CIDI 3.0 '
         '(P196; véase la p. 133).'),
        ('Discrepancia', 'Las dos síntesis difieren sobre todo en el tipo II, que es cuatro veces más frecuente en el '
         'metaanálisis. Los autores del metaanálisis atribuyen el aumento con el DSM-IV a cambios de operacionalización, de '
         'instrumento o a un aumento real, sin poder separarlos.'),
    ), 'add_prev7')


ADD_NEW[T_PREV7] = add_prev7

# ------------------------------------------------------------------ p. 33 · Ghaemi, viraje con antidepresivos
T_GHAEMI = 'El espectro bipolar según Ghaemi: criterios, cribado y conceptos'


def add_ghaemi(items, n):
    t0, t1 = 628.0, 781.0
    _free(items, t0, n)
    _retag(items, 'H · P197, L01', '| E · P21 (validación de la BSDS)', '| E · P21 (validación de la BSDS), P686 (2013)')
    panel(items, 50, t0, 1141, t1, 'El criterio C2 a la luz de los datos: viraje con antidepresivos en la depresión unipolar (revisión de 2013, P686)',
          accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Viraje a manía, hipomanía o estado mixto con antidepresivo (% por año)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 500, 6.0, (
        ('Todos (51 estudios; 95 786 pacientes)', 3.42, '3,42'),
        ('Niños y adolescentes', 5.62, '5,62'),
        ('Adultos', 1.26, '1,26'),
    ), PURPLE)
    if y > t1 - 4:
        L.WARN.append('add_ghaemi: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Qué cuantifica la revisión', 'Baldessarini y colaboradores hallaron un viraje en el 8,18 % de los pacientes con '
         'depresión unipolar tratados con antidepresivos, en unos 2,4 años. En 10 ensayos controlados el riesgo fue 2,6 veces '
         'mayor con antidepresivo que sin él, y en 12 estudios el 3,29 % recibió después un diagnóstico de trastorno bipolar.'),
        ('Lo que queda abierto', 'Los autores no pueden separar un trastorno bipolar no reconocido de un efecto farmacológico '
         'elevador del ánimo, y las definiciones de viraje variaron mucho entre estudios. Por eso el criterio C2 orienta, '
         'pero no prueba por sí solo la bipolaridad.'),
    ), 'add_ghaemi')


ADD_OLD[T_GHAEMI] = add_ghaemi

# ------------------------------------------------------------------ p. 54 · definiciones de lo mixto
T_MIXDEF = 'Tres maneras de definir lo mixto y la cronología ACE'


def add_mixdef(items, n):
    t0, t1 = 511.0, 781.0
    low = [x for x in items if x['k'] == 'text' and t0 - 4 < (842 - x['y']) < 790 and x['x'] > 600]
    assert not low, ('p. %d: la columna derecha no está libre' % n, [x['text'] for x in low][:3])
    _retag(items, 'F · DSM-5-TR | H · P136', '| G · esquema', '| E · P35 (2015) | G · esquema')
    x0 = 612
    panel(items, x0, t0, 1141, t1, 'Síntomas maníacos en la depresión (BRIDGE-II-MIX, P35)', accent=PURPLE)
    xl = x0 + 18
    items.append(text(xl, t0 + 50, '2811 episodios depresivos mayores (%); * excluidos por el DSM-5 por solaparse', 'Roboto-Medium',
                      8.6, NAVY))
    y = _bars(items, xl - 10, t0 + 58, xl + 170, xl + 400, 35.0, (
        ('Ánimo irritable *', 32.6, '32,6'), ('Labilidad emocional', 29.8, '29,8'), ('Distraibilidad *', 24.4, '24,4'),
        ('Agitación psicomotora *', 16.1, '16,1'), ('Impulsividad', 14.5, '14,5'), ('Agresividad', 14.2, '14,2'),
        ('Pensamiento acelerado', 11.8, '11,8'), ('Presión del habla', 11.4, '11,4'), ('Euforia', 4.6, '4,6'),
        ('Grandiosidad', 3.7, '3,7'),
    ), PURPLE, size=8.2)
    y = para(items, xl, y + 10, 'Tres de los cuatro síntomas más frecuentes son los que el DSM-5 excluye por solaparse con la '
             'depresión, mientras que la euforia y la grandiosidad, que sí cuenta, son raras. Por eso el especificador DSM-5 capta '
             'el 7,5 % de los episodios y los criterios de investigación el 29,1 % (p. 29). La irritabilidad y la agitación figuran '
             'también en la lista de Stahl y colaboradores.', 493, size=8.8, lead=11.2, color=INK)
    if y > t1 - 4:
        L.WARN.append('add_mixdef: texto hasta %.0f' % y)


ADD_OLD[T_MIXDEF] = add_mixdef


# ================================================================== lote 38 · huecos medios del cap. 4 (mixtos)
# ------------------------------------------------------------------ p. 59 · correlatos, suicidio
T_MIXCOR = 'Estados mixtos: correlatos clínicos'


def add_mixcor(items, n):
    t0, t1 = 584.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P119, P120, P137', '| I · asociaciones de grupo', '| E · P690 (2006) | I · asociaciones de grupo')
    panel(items, 50, t0, 1141, t1, 'Depresión mixta en 100 tentativas no violentas, entrevistadas en las primeras 24 horas (Balázs 2006, P690)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Depresión mixta (episodio depresivo con tres o más síntomas hipomaníacos), %', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 330, 500, 100.0, (
        ('Total de tentativas (100)', 63.0, '63,0'),
        ('Tentativas con depresión (89)', 70.8, '70,8'),
        ('Con depresión bipolar', 90.0, '90'),
        ('Con depresión no bipolar', 62.0, '62'),
    ), RED)
    items.append(text(xl, y + 12, 'OR de la depresión mixta frente a la no mixta', 'Roboto-Medium', 8.8, NAVY))
    y = para(items, xl + 10, y + 26, 'Mujer 2,4 · bipolar II 9,3 · ansiedad generalizada 41,3 · irritabilidad 101,6 · agitación '
             'psicomotora 61,1. Intervalos amplios por el tamaño de la muestra.', 460, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_mixcor: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Qué se midió', 'Balázs y colaboradores entrevistaron con una MINI modificada a 100 personas consecutivas que habían '
         'hecho una tentativa no violenta, dentro de las 24 horas siguientes. Usaron la definición de depresión mixta de '
         'Akiskal y Benazzi. La irritabilidad, la distraibilidad y la agitación psicomotora aparecían en más del 90 % de los '
         'casos mixtos.'),
        ('Lectura', 'La proporción de depresión mixta entre quienes intentan suicidarse fue mucho mayor que la descrita en '
         'pacientes ambulatorios sin tentativa, y la irritabilidad y la agitación fueron los predictores más fuertes. El '
         'estudio no incluyó las tentativas de alta letalidad, y su diseño transversal no permite estimar el riesgo de un '
         'paciente concreto.'),
    ), 'add_mixcor')


ADD_OLD[T_MIXCOR] = add_mixcor

# ------------------------------------------------------------------ p. 61 · subumbral, STEP-BD
T_SUBUM = 'Síntomas maníacos subumbrales en la depresión bipolar'


def add_subum(items, n):
    t0, t1 = 610.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P179 (tablas 2–5)', '| H · subgrupos pequeños', '| E · P689 (2009) | H · subgrupos pequeños')
    panel(items, 50, t0, 1141, t1, 'La misma pregunta en 1380 pacientes del STEP-BD (Goldberg y colaboradores, 2009; P689)',
          accent=RED)
    _cols(items, t0, t1, 68, 500, (
        ('Frecuencia', 'De 4107 participantes del programa STEP-BD del NIMH, 1380 estaban en un episodio depresivo bipolar I o '
         'II al entrar. Dos tercios presentaban a la vez síntomas maníacos, sobre todo distraibilidad, fuga de ideas o '
         'pensamiento acelerado y agitación psicomotora.'),
        ('Concordancia con la serie de arriba', 'Ambas series hallan síntomas maníacos en la mayoría de las depresiones '
         'bipolares (76,1 % en 142 episodios; dos tercios en el STEP-BD) y coinciden en la agitación. Difieren en el síntoma '
         'más frecuente: la irritabilidad en la serie pequeña y la distraibilidad en el STEP-BD.'),
    ), 'add_subum')
    _cols(items, t0, t1, 600, 522, (
        ('Correlatos de la depresión con rasgos mixtos', 'Frente a la depresión bipolar pura, se asoció con un inicio más '
         'temprano, ciclación rápida en el último año, subtipo bipolar I, antecedente de tentativa de suicidio y más días '
         'con irritabilidad o ánimo elevado en el año previo.'),
        ('Conclusión de los autores', 'Los síntomas maníacos subsindrómicos se pasan por alto con facilidad cuando dominan los '
         'depresivos, y delimitan un estado más frecuente, grave y complejo que la depresión bipolar pura.'),
    ), 'add_subum')


ADD_OLD[T_SUBUM] = add_subum

# ------------------------------------------------------------------ p. 62 · umbral, serie de Múnich
T_UMBRAL = 'Depresión mixta: el umbral cambia el diagnóstico'


def add_umbral(items, n):
    t0, t1 = 596.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P213 (161 pacientes)', '| I · el recuento', '| E · P691 (958 ingresados) | I · el recuento')
    panel(items, 50, t0, 1141, t1, 'Una tercera muestra, hospitalaria: 958 ingresados por depresión en Múnich (Sato y colaboradores, 2003; P691)',
          accent=PURPLE)
    _cols(items, t0, t1, 68, 500, (
        ('La muestra', 'Ingresaron 958 pacientes con un episodio depresivo: 863 unipolares, 25 con trastorno bipolar II y 70 '
         'con bipolar I. Los síntomas maníacos se evaluaron al ingreso con métodos estandarizados.'),
        ('Síntomas más frecuentes en la depresión bipolar', 'Fuga de ideas, logorrea, agresividad, contacto social excesivo, '
         'aumento del impulso, irritabilidad, pensamiento acelerado y distraibilidad fueron más frecuentes en los deprimidos '
         'bipolares que en los unipolares.'),
    ), 'add_umbral')
    _cols(items, t0, t1, 600, 522, (
        ('El umbral de dos síntomas', 'Los autores definieron el estado mixto depresivo con dos o más síntomas maníacos, el '
         'mismo umbral bajo de la serie de Rávena y San Diego. Los unipolares que lo cumplían se parecían más a los bipolares '
         'que al resto de los unipolares en la edad de inicio, los antecedentes familiares de trastorno bipolar y, quizá, la '
         'suicidalidad, y los autores proponen clasificarlos en el espectro bipolar.'),
        ('Lectura', 'Con muestras y definiciones distintas, las tres series de la lámina llegan a la misma '
         'idea: el recuento de síntomas decide quién entra en el conjunto mixto.'),
    ), 'add_umbral')


ADD_NEW[T_UMBRAL] = add_umbral

# ------------------------------------------------------------------ p. 65 · tratamiento, lurasidona
T_MIXTX = 'Estados mixtos: tratamiento'


def add_mixtx(items, n):
    t0, t1 = 640.0, 781.0
    _free(items, t0, n)
    _retag(items, 'F · CANMAT/ISBD 2021 (P142)', '| H · evidencia escasa', '| E · P692 (2016) | H · evidencia escasa')
    panel(items, 50, t0, 1141, t1, 'Un ensayo dedicado a la depresión unipolar con rasgos mixtos: lurasidona frente a placebo (2016, P692)',
          accent=TEAL)
    xl = 68
    items.append(text(xl, t0 + 48, 'Cambio en la MADRS a las 6 semanas (media de mínimos cuadrados)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 56, 300, 500, 25.0, (
        ('Lurasidona 20–60 mg (n = 109)', 20.5, '−20,5'),
        ('Placebo (n = 100)', 13.0, '−13,0'),
    ), TEAL)
    y = para(items, xl, y + 10, 'Tamaño del efecto 0,80 en la MADRS y 0,60 en la CGI-S; también mejoró la YMRS. Náuseas, 6,4 % '
             'frente a 2,0 %; somnolencia, 5,5 % frente a 1,0 %.', 470, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_mixtx: barras hasta %.0f' % y)
    _cols(items, t0 - 2, t1, 600, 522, (
        ('Alcance', 'Suppes y colaboradores incluyeron pacientes con depresión mayor DSM-IV-TR y dos o tres síntomas maníacos '
         'definidos por el protocolo; no es una muestra bipolar. La mayoría de los autores trabajaban para el fabricante '
         '(Sunovion).'),
        ('Relación con la tabla', 'Es el tipo de ensayo dedicado que falta en la manía mixta (tarjeta inferior derecha); en la '
         'depresión bipolar con rasgos mixtos la lurasidona figura en segunda línea (P142).'),
    ), 'add_mixtx')


ADD_OLD[T_MIXTX] = add_mixtx


# ================================================================== lote 39 · huecos medios de los caps. 4 y 5
# ------------------------------------------------------------------ p. 68 · Ghaemi frente a una revisión sistemática
T_GHMIX = 'Estados mixtos según Ghaemi, 2015–2019'


def add_ghmix(items, n):
    t0, t1 = 612.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L05 (feb. 2015', '| I · definiciones amplias', '| E · P693 (2018) | I · definiciones amplias')
    panel(items, 50, t0, 1141, t1, 'La opinión de experto frente a una síntesis: 17 estudios y 19 198 pacientes (Vázquez y colaboradores, 2018; P693)',
          accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Tres o más síntomas de la polaridad opuesta (%; IC 95 %)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 500, 60.0, (
        ('Depresión bipolar', 35.2, '35,2 [33,8–36,5]'),
        ('Manía o hipomanía bipolar', 35.1, '35,1 [32,9–37,3]'),
        ('Depresión mayor unipolar', 23.8, '23,8 [23,0–24,5]'),
        ('Todos los episodios', 27.8, '27,8 [27,2–28,5]'),
    ), PURPLE)
    if y > t1 - 4:
        L.WARN.append('add_ghmix: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Qué contó la revisión', 'Vázquez, Tondo, Baldessarini y colaboradores reunieron estudios de 13 regiones del mundo '
         'publicados hasta julio de 2017, con dos criterios: el DSM-5 (tres o más síntomas opuestos no solapados) o tres o '
         'más síntomas opuestos de cualquier tipo. Las cifras de la izquierda son las del segundo criterio, el más amplio.'),
        ('Discrepancia con la lámina', 'Incluso con el criterio amplio, la síntesis da en torno a un tercio de episodios mixtos '
         'en el trastorno bipolar y una cuarta parte en la depresión unipolar, por debajo del 50–60 % que estima Ghaemi. '
         'Su cifra sigue siendo opinión de experto.'),
    ), 'add_ghmix')


ADD_NEW[T_GHMIX] = add_ghmix

# ------------------------------------------------------------------ p. 69 · TEC en mixtos graves
T_MIXGR = 'Estados mixtos graves: seis subtipos fenomenológicos (2014)'


def add_mixgr(items, n):
    t0, t1 = 598.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P293 (202 TB I', '| I · más que la suma', '| E · P694 (2015) | I · más que la suma')
    panel(items, 50, t0, 1141, t1, 'Qué pasó con la TEC: 197 pacientes con estado mixto grave y resistente, Pisa 2006–2011 (Medda y colaboradores, 2015; P694)',
          accent=TEAL)
    xl = 68
    items.append(text(xl, t0 + 50, 'Resultado al final del ciclo de TEC (%)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 260, 500, 50.0, (
        ('Remisión (60)', 30.5, '30,5'),
        ('Respuesta sin remisión (82)', 41.6, '41,6'),
        ('Sin respuesta (55)', 27.9, '27,9'),
    ), TEAL)
    y = para(items, xl, y + 12, 'Evaluación antes y después con HDRS-17, YMRS, BPRS y CGI; criterios DSM-IV-TR de episodio mixto. '
             'Se analizaron 197 de 203 pacientes consecutivos.', 470, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_mixgr: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Predictores de no remisión', 'En la regresión logística predijeron la falta de remisión un episodio actual más '
         'largo, la comorbilidad de por vida con trastorno obsesivo-compulsivo y una puntuación basal más alta en la YMRS, '
         'es decir, un mixto prolongado con síntomas excitatorios.'),
        ('Relación con los subtipos', 'Procede del mismo servicio y de un periodo parecido al del análisis factorial de 202 '
         'pacientes de arriba, por lo que es probable que las muestras se solapen. Es un estudio observacional sin grupo '
         'de control.'),
    ), 'add_mixgr')


ADD_NEW[T_MIXGR] = add_mixgr

# ------------------------------------------------------------------ p. 80 · PCR
T_PRED = 'Predictores de bipolaridad, marcadores y bienestar'


def add_pred(items, n):
    t0, t1 = 642.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P06 (texto completo), P189', '| H · estudios pequeños', '| E · P695 (2016) | H · estudios pequeños')
    panel(items, 50, t0, 1141, t1, 'Un marcador inflamatorio en las tres fases: proteína C reactiva en 27 estudios (Fernandes y colaboradores, 2016; P695)',
          accent=TEAL)
    xl = 68
    items.append(text(xl, t0 + 48, 'PCR frente a controles sanos (g de Hedges)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 56, 230, 430, 1.0, (
        ('Manía', 0.87, '0,87 [0,58–1,15]'),
        ('Depresión', 0.67, '0,67 [0,23–1,11]'),
        ('Eutimia', 0.65, '0,65 [0,40–0,90]'),
    ), TEAL)
    if y > t1 - 4:
        L.WARN.append('add_pred: barras hasta %.0f' % y)
    _cols(items, t0 - 2, t1, 600, 522, (
        ('Resultado', '2161 pacientes bipolares frente a 81 932 controles. La elevación no se relacionó con la gravedad, y la '
         'PCR bajó al resolverse el episodio maníaco (g −0,36) y algo menos tras el depresivo (g −0,18).'),
        ('Por qué no es un predictor', 'La PCR está alta en todas las fases, incluida la eutimia, y el metaanálisis no la '
         'compara con la depresión unipolar; no sirve, por tanto, para distinguir una depresión bipolar.'),
    ), 'add_pred')


ADD_OLD[T_PRED] = add_pred

# ------------------------------------------------------------------ p. 92 · esquizoafectivo frente a unipolar
T_SCHAF = 'Trastorno esquizoafectivo: estabilidad, fiabilidad y parentesco'


def add_schaf(items, n):
    t0, t1 = 580.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P116, P125–P131, P177', '| I · categoría de frontera', '| E · P696 (2016), P1497 (1978) | I · categoría de frontera')
    panel(items, 50, t0, 1141, t1, 'Entre la depresión unipolar y la esquizofrenia: 24 estudios y 3714 pacientes (Rink y colaboradores, 2016; P696)',
          accent=PURPLE)
    rows = [
        ['Edad de inicio (años)', '33,0', '25,2', '23,4'],
        ['Mujeres', '59 %', '57 %', '39 %'],
        ['Casados', '53 %', '39 %', '27 %'],
    ]
    _tab(items, 68, t0 + 50, [180, 100, 110, 110], ['Medias combinadas', 'Unipolar', 'Esquizoafectivo', 'Esquizofrenia'], rows,
         size=9.0, lead=11.0, pad=4.0, hsize=9.0, where='schaf', ymax=t1 - 4)
    para(items, 68, t0 + 140, 'La psicopatología de los unipolares fue menos grave en la BPRS, la GAS y la HAMD. Diagnósticos con '
         'RDC, DSM-III, DSM-III-R, DSM-IV o CIE-10; ningún estudio usó el DSM-5.', 490, size=8.6, lead=11.0, color=GRAY)
    _cols(items, t0, t1, 600, 522, (
        ('Hallazgo principal', 'En casi todas las características, las muestras esquizoafectivas quedaron entre la depresión '
         'unipolar y la esquizofrenia, más cerca de esta. El grupo de Baethge había encontrado antes el mismo patrón frente '
         'al trastorno bipolar, y los autores lo leen como apoyo a la validez del concepto.'),
        ('Heterogeneidad y fiabilidad', 'Contra lo esperado, la variabilidad no fue mayor en el trastorno esquizoafectivo '
         'que en la depresión unipolar (esta fue un 5 % mayor) ni mucho mayor que en la esquizofrenia. La baja fiabilidad '
         'del diagnóstico (κ 0,57 y 0,50, arriba) no se explica, por tanto, por una población más dispersa.'),
    ), 'add_schaf')
    items.append(line_top(68, 737, 1123, 737, LINE, 0.8))
    items.append(text(68, 751, 'Esquizofrenias sin síntomas de primer rango: 116 historias de primeros ingresos en Homburg, 1962–1971 (P1497, 1978)', 'Roboto-Bold', 9.6, NAVY))
    y = para(items, 68, 763, 'El 23,3 % cumplía criterios de investigación de trastorno esquizoafectivo, de enfermedad afectiva o de ambos, y solo el 31 %, los de esquizofrenia. '
             'Criterios esquizoafectivos, 19,8 % (23 casos); afectivos, 14,6 % (17: manía 5,2 % y depresión 9,4 %); ambos conjuntos, 13 casos. Estudio retrospectivo con criterios provisionales.',
             1055, size=8.9, lead=11.4, color=INK)
    if y > t1 + 6:
        L.WARN.append('add_schaf: P1497 hasta %.0f' % y)


ADD_OLD[T_SCHAF] = add_schaf


# ================================================================== lote 40 · huecos medios del cap. 6 (curso)
# ------------------------------------------------------------------ p. 108 · cognición en el primer episodio
T_META4 = 'Conversión, cribado, suicidio y cognición: cuatro metaanálisis'


def add_meta4(items, n):
    t0, t1 = 585.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P568 (2017), P569', '| relación con', '| E · P698 (2015) | relación con')
    panel(items, 50, t0, 1141, t1, 'Un quinto metaanálisis: la cognición ya está afectada en el primer episodio (Bora y Pantelis, 2015; P698)',
          accent=TEAL)
    rows = [
        ['Primer episodio bipolar frente a sanos', '533 frente a 1417', 'Déficit en todos los dominios: d 0,26–0,80'],
        ['Primer episodio de esquizofrenia frente a bipolar', '822 frente a 605', 'Peor en la mayoría de los dominios: d 0,05–0,63'],
    ]
    _tab(items, 68, t0 + 50, [200, 110, 190], ['Comparación', 'Pacientes', 'Resultado (d de Cohen)'], rows, size=8.8,
         lead=10.8, pad=4.0, hsize=9.0, where='meta4', ymax=t1 - 4)
    para(items, 68, t0 + 118, '22 estudios de adultos. En las tareas individuales, d 0,22–0,66 frente a sanos y 0,13–0,77 entre '
         'esquizofrenia y trastorno bipolar.', 490, size=8.6, lead=11.0, color=GRAY)
    _cols(items, t0, t1, 600, 522, (
        ('Qué añade a la revisión de 2009', 'La revisión de Bora de 2009 (arriba) estudió pacientes eutímicos con años de '
         'evolución. Aquí el déficit es ya comparable al del trastorno crónico en el primer episodio, y queda, como en la '
         'fase crónica, entre los sanos y la esquizofrenia.'),
        ('Interpretación de los autores', 'Los factores del neurodesarrollo pesarían no solo en la esquizofrenia, sino también '
         'en el trastorno bipolar. Es una inferencia a partir de datos transversales.'),
    ), 'add_meta4')


ADD_NEW[T_META4] = add_meta4

# ------------------------------------------------------------------ p. 109 · tiempo enfermo, cohorte canadiense
T_SEMANAL = 'Curso semanal a veinte años: bipolar I frente a bipolar II'


def add_semanal(items, n):
    t0, t1 = 597.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P01 (tablas 3–6), P13', '| I · cronicidad y gravedad', '| E · P699 (2004) | I · cronicidad y gravedad')
    panel(items, 50, t0, 1141, t1, 'Una cohorte independiente: 138 pacientes con gráfico vital durante tres años, Canadá (Joffe y colaboradores, 2004; P699)',
          accent=NAVY)
    _cols(items, t0, t1, 68, 500, (
        ('Diseño', 'Joffe y colaboradores reconstruyeron con gráfico vital detallado el curso de 138 pacientes con trastorno '
         'bipolar I o II seguidos de forma prospectiva una media de tres años. Clasificaron cada periodo como eutímico, '
         'subsindrómico, episodio menor o episodio mayor con criterios definidos de antemano.'),
        ('Resultado', 'En la muestra total y en cada subtipo, los pacientes pasaron en torno a la mitad del tiempo eutímicos. '
         'La mayor parte del tiempo enfermo transcurrió con síntomas menores o subsindrómicos, maníacos y depresivos.'),
    ), 'add_semanal')
    _cols(items, t0, t1, 600, 522, (
        ('Coincidencias y diferencias con el NIMH', 'Como en la serie de Judd, dominan los síntomas por debajo del umbral. '
         'En cambio, aquí el bipolar I pasó más tiempo con síntomas subsindrómicos, menores y maníacos, y los dos subtipos '
         'no difirieron en el tiempo con síntomas depresivos, mientras que en el NIMH el bipolar II estuvo deprimido el '
         '51,9 % de las semanas frente al 30,6 % del bipolar I.'),
        ('Por qué pueden diferir', 'La cohorte canadiense es más pequeña y su seguimiento mucho más corto (tres años frente '
         'a trece de media). La p. 110 reúne otros registros de tiempo en cada polo.'),
    ), 'add_semanal')


ADD_OLD[T_SEMANAL] = add_semanal

# ------------------------------------------------------------------ p. 111 · tentativas, I frente a II
T_DIEZ = 'Episodios a diez años: fenotipo, comorbilidad y tratamiento'


def add_diez(items, n):
    t0, t1 = 590.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P178 (tablas 2–5)', '| I · ¿espectro o trastornos', '| E · P700 (2010) | I · ¿espectro o trastornos')
    panel(items, 50, t0, 1141, t1, '¿Es el bipolar II la forma leve? Tentativas de suicidio en 24 informes (Novick y colaboradores, 2010; P700)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Tentativa de suicidio a lo largo de la vida, 15 estudios retrospectivos (%)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 260, 500, 50.0, (
        ('Bipolar I', 36.3, '36,3'),
        ('Bipolar II', 32.4, '32,4'),
    ), RED)
    y = para(items, xl, y + 10, 'OR 1,21 (IC 95 % 0,98–1,48; p = 0,07): sin diferencia significativa. En los 24 informes con datos '
             'del tipo II, el 19,8 % refirió una tentativa en el seguimiento prospectivo y el 20,5 % de las tentativas índice '
             'tenía un trastorno bipolar II.', 470, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_diez: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Concordancia con la serie de arriba', 'La serie a diez años concluye que el bipolar II no es la forma leve, sino '
         'más crónica y menos tratada. El metaanálisis apunta en la misma dirección para el suicidio: el tipo II no tiene '
         'menos tentativas, y los autores recuerdan que otras series describen en él métodos más violentos y letales. El '
         'registro sueco BipoläR (p. 110) halla incluso más tentativas en el tipo II.'),
        ('Lectura', '«Leve» describe la intensidad de la elevación del ánimo, no el riesgo suicida.'),
    ), 'add_diez')


ADD_OLD[T_DIEZ] = add_diez

# ------------------------------------------------------------------ p. 121 · recurrencia en el STEP-BD
T_RECUR = 'Riesgo de un nuevo episodio tras el episodio índice'


def add_recur(items, n):
    t0, t1 = 590.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P180 (metaanálisis', '| I · relación con', '| E · P697 (2006) | I · relación con')
    panel(items, 50, t0, 1141, t1, 'La misma pregunta con tratamiento según guías: recurrencias a dos años en el STEP-BD (Perlis y colaboradores, 2006; P697)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, '858 pacientes recuperados de 1469 sintomáticos: recurrencia en 24 meses (%)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 280, 500, 60.0, (
        ('Cualquier recurrencia (416)', 48.5, '48,5'),
        ('Depresiva (298)', 34.7, '34,7'),
        ('Maníaca, hipomaníaca o mixta (118)', 13.8, '13,8'),
    ), RED)
    y = para(items, xl, y + 10, 'El 25 % había recaído en depresión a las 21,4 semanas y en manía, hipomanía o estado mixto a las '
             '85,0 semanas.', 470, size=8.6, lead=11.0, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_recur: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Predictores', 'Los síntomas residuales depresivos o maníacos al recuperarse y la proporción de días deprimido o '
         'ansioso del año previo acortaron el tiempo hasta la recurrencia depresiva. Los síntomas maníacos residuales y los '
         'días con ánimo elevado del año previo acortaron el tiempo hasta la recurrencia maníaca, hipomaníaca o mixta.'),
        ('Concordancia con el metaanálisis', 'Coincide con la razón de riesgo de 2,17 por síntomas subsindrómicos de la '
         'figura de arriba y con que la polaridad del episodio siguiente tiende a repetir la del anterior.'),
    ), 'add_recur')


ADD_OLD[T_RECUR] = add_recur


# ================================================================== lote 41 · huecos medios de los caps. 6 y 7
# ------------------------------------------------------------------ p. 124 · privación de sueño
T_VIRAJE = 'Viraje entre estados: disparadores y modelos'


def add_viraje(items, n):
    t0, t1 = 643.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E/H · revisión narrativa', '| H · sistemas dinámicos', '| E · P701 (1999) | H · sistemas dinámicos')
    panel(items, 50, t0, 1141, t1, 'La privación de sueño medida en una serie: 206 depresiones bipolares, Milán (Colombo y colaboradores, 1999; P701)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 48, 'Viraje tras tres ciclos de privación de sueño terapéutica (%)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 56, 230, 470, 35.0, (
        ('A manía', 4.85, '4,85'),
        ('A hipomanía', 5.83, '5,83'),
        ('Techo citado en la tabla de arriba', 30.0, 'hasta 30'),
    ), RED)
    if y > t1 - 4:
        L.WARN.append('add_viraje: barras hasta %.0f' % y)
    _cols(items, t0 - 2, t1, 600, 522, (
        ('Discrepancia', 'En la serie de Milán, con privación de sueño sola o combinada con fármacos diversos, viró en total en '
         'torno a uno de cada diez pacientes, muy por debajo del «hasta 30 %» de la revisión. Los autores comparan su tasa '
         'con la de los antidepresivos.'),
        ('Por qué pueden diferir', 'La privación terapéutica se hace en un entorno controlado y con medicación concomitante; '
         'la cifra alta de la revisión no distingue el contexto.'),
    ), 'add_viraje')


ADD_OLD[T_VIRAJE] = add_viraje

# ------------------------------------------------------------------ p. 132 · mortalidad en Zúrich
T_LARGO = 'Resultado a largo plazo: pocas remisiones completas'


def add_largo(items, n):
    t0, t1 = 643.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; cohortes de 1979', '| I · cohortes no comparables', '| E · P702 (2002) | I · cohortes no comparables')
    panel(items, 50, t0, 1141, t1, 'La cohorte de Zúrich hasta el final: mortalidad de 406 ingresados a los 34–38 años (Angst y colaboradores, 2002; P702)',
          accent=NAVY)
    _cols(items, t0 - 2, t1, 68, 500, (
        ('Seguimiento', 'Los 406 pacientes hospitalizados por un trastorno afectivo (la misma cohorte de Zúrich de la tabla) se '
         'siguieron de forma prospectiva 22 años o más; al evaluar la mortalidad se conocía el estado del 99 %, y el 76 % '
         'había muerto. Las razones de mortalidad estaban elevadas sobre todo por suicidio y por enfermedad circulatoria.'),
    ), 'add_largo')
    _cols(items, t0 - 2, t1, 600, 522, (
        ('Dos hallazgos menos esperados', 'Los unipolares tuvieron tasas de suicidio significativamente mayores que los '
         'bipolares I o II. El tratamiento prolongado (antidepresivos solos o con neuroléptico, o litio combinado) se '
         'asoció con menos suicidios pese a que los tratados estaban más graves; los tratamientos no fueron controlados.'),
    ), 'add_largo')


ADD_NEW[T_LARGO] = add_largo

# ------------------------------------------------------------------ p. 133 · cotejo de las cifras de suicidio
T_CARGA = 'Carga social, funcionamiento y factores protectores'


def add_carga(items, n):
    t0, t1 = 604.0, 781.0
    _free(items, t0, n)
    old = 'no se han cotejado aquí con sus fuentes primarias.'
    hit = [x for x in items if x['k'] == 'text' and x['text'] == old]
    assert len(hit) == 1, len(hit)
    hit[0]['text'] = 'se cotejan abajo con dos fuentes primarias.'
    _retag(items, 'E · P196 (prevalencia mundial)', '| E/I · P193', '| E · P666, P667 | E/I · P193')
    panel(items, 50, t0, 1141, t1, 'Cotejo del riesgo de suicidio con dos fuentes primarias (véase la p. %d)' % _sh(322), accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Riesgo relativo de suicidio según cada fuente', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 520, 60.0, (
        ('Metaanálisis de 31 estudios (P666)', 14.44, '14,4 [12,4–16,8]'),
        ('Revisión P194', 20.0, 'hasta 20'),
        ('Revisión P193', 30.0, '10–30'),
        ('P136, sin cita', 60.0, '30–60'),
    ), RED)
    y = para(items, xl, y + 10, 'La barra de cada revisión marca el extremo superior del intervalo que da.', 470, size=8.4,
             lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_carga: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Resultado del cotejo', 'La razón de mortalidad por suicidio de Hayes y colaboradores (2015, P666) es 14,4; cae dentro '
         'del intervalo de P193, por debajo del «hasta 20» de P194 y muy lejos del 30–60 de P136, que no se sostiene.'),
        ('En riesgo absoluto', 'En el registro danés, hasta 36 años después del primer contacto se suicidó el 7,77 % de los '
         'varones y el 4,78 % de las mujeres con trastorno bipolar, frente al 0,72 % y el 0,26 % de la población sin '
         'trastorno (Nordentoft 2011, P667).'),
    ), 'add_carga')


ADD_OLD[T_CARGA] = add_carga

# ------------------------------------------------------------------ p. 137 · hijos de alto riesgo, metaanálisis
T_HIJOS = 'Descendencia de alto riesgo y estadios'


def add_hijos(items, n):
    t0, t1 = 610.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P121, P122, P154', '| H · el estadiaje', '| E · P703 (2014) | H · el estadiaje')
    panel(items, 50, t0, 1141, t1, 'Lo que suman 33 estudios de familias de alto riesgo (Rasic y colaboradores, 2014; P703)', accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Hijos de padres con un trastorno mental grave frente a controles (razón de riesgo)', 'Roboto-Medium',
                      8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 320, 500, 7.0, (
        ('Esquizofrenia en hijos de bipolares', 6.42, '6,42 [2,20–18,78]'),
        ('El mismo trastorno que el progenitor', 3.59, '3,59 [2,57–5,02]'),
        ('Cualquier trastorno grave', 2.52, '2,52 [2,08–3,06]'),
        ('Otro trastorno grave distinto', 1.92, '1,92 [1,48–2,49]'),
    ), PURPLE)
    if y > t1 - 4:
        L.WARN.append('add_hijos: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('La muestra', '3863 hijos de padres con esquizofrenia, trastorno bipolar o depresión mayor y 3158 hijos de controles, en '
         'estudios publicados hasta diciembre de 2012. Un 32 % (IC 95 % 24–42 %) de los hijos de alto riesgo había desarrollado '
         'un trastorno mental grave al pasar de los 20 años.'),
        ('Lectura para la lámina', 'El riesgo no se limita al trastorno del progenitor: los hijos de bipolares tienen también '
         'más esquizofrenia, con un intervalo muy amplio. Concuerda con los antecedentes inespecíficos de la cohorte canadiense '
         'de arriba.'),
    ), 'add_hijos')


ADD_OLD[T_HIJOS] = add_hijos


# ------------------------------------------------------------------ p. 138 · pródromo (lote 42)
T_PROD = 'Pródromo dimensional en descendencia de riesgo'


def add_prod(items, n):
    t0, t1 = 614.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P181 (cohorte BIOS', '| H · solo riesgo familiar', '| E · P704 (2016) | H · solo riesgo familiar')
    panel(items, 50, t0, 1141, t1, 'Cuánto dura el pródromo: metaanálisis de 21 estudios (Van Meter y colaboradores, 2016; P704)',
          accent=TEAL)
    xl = 68
    items.append(text(xl, t0 + 50, 'Duración media del periodo sintomático previo, en meses (media ± DT)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 30.0, (
        ('Antes del primer episodio (11 estudios)', 27.1, '27,1 ± 23,1'),
        ('Antes de una recurrencia (10 estudios)', 1.0, '1,0 ± 0,9'),
    ), TEAL)
    y = para(items, xl + 10, y + 6, 'Intervalos: 4,6–130 meses antes del primer episodio (n = 1078) y 0,5–1,3 meses antes de una '
             'recurrencia (n = 1000). Heterogeneidad significativa, con pocos moderadores.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_prod: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Concordancia con BIOS', 'El metaanálisis halla, como la cohorte de arriba, un pródromo largo antes del primer episodio '
         'y síntomas que anticipan la polaridad del episodio siguiente. BIOS sigue a hijos de riesgo de forma prospectiva; '
         'el metaanálisis reúne estudios prospectivos y retrospectivos de poblaciones diversas.'),
        ('Dos ventanas distintas', 'Antes de una recurrencia, los síntomas subumbrales duran en torno a un mes. Los autores '
         'concluyen que la detección precoz es viable en el primer episodio y que en las recurrencias depende de la '
         'psicoeducación, de vigilar sueño y actividad y de visitas frecuentes.'),
    ), 'add_prod')


ADD_OLD[T_PROD] = add_prod


# ------------------------------------------------------------------ p. 145 · antidepresivos y manía (lote 42)
T_ADACT = 'Antidepresivos, activación y reclasificación'


def add_adact(items, n):
    t0, t1 = 624.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P37, P38, P39', 'P39 |', 'P39, P706 (2015) |')
    panel(items, 50, t0, 1141, t1, 'En la depresión unipolar: registro clínico del sur de Londres, 2006–2014 (Patel y colaboradores; P706)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Incidencia de manía o trastorno bipolar, por 1000 personas-año (21.012 adultos)', 'Roboto-Medium',
                      8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 20.0, (
        ('Toda la cohorte', 10.9, '10,9'),
        ('Pico de edad, 26–35 años', 12.3, '12,3'),
        ('Con antidepresivo previo', 19.1, '13,1 a 19,1 según el fármaco'),
    ), RED)
    y = para(items, xl + 10, y + 6, 'Cox ajustado por edad y sexo: ISRS HR 1,34 [1,18–1,52]; venlafaxina HR 1,35 [1,07–1,70].',
             450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_adact: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Qué añade a los datos de arriba', 'P38 y P39 estudian a pacientes ya bipolares o ensayos clínicos; este registro sigue a '
         'pacientes diagnosticados de depresión unipolar hasta un diagnóstico posterior de manía o trastorno bipolar. La '
         'asociación con el antidepresivo es moderada (HR en torno a 1,3).'),
        ('Límites del diseño', 'Cohorte retrospectiva de historias electrónicas, ajustada solo por edad y sexo: no distingue el '
         'efecto del fármaco de una diátesis bipolar previa no reconocida ni de la gravedad que motivó el tratamiento.'),
    ), 'add_adact')


ADD_OLD[T_ADACT] = add_adact


# ------------------------------------------------------------------ p. 146 · antidepresivos y ciclación (lote 42)
T_ADCICL = 'Antidepresivos y ciclación rápida: de la sospecha a la medida'


def add_adcicl(items, n):
    t0, t1 = 597.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P207, P210, P202', '| I · muestras', '| E · P705 (2010) | I · muestras')
    panel(items, 50, t0, 1141, t1, 'Retirada aleatorizada de antidepresivos modernos: STEP-BD, 2000–2007 (Ghaemi y colaboradores, 2010; P705)',
          accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Episodios depresivos al año entre quienes continuaron el antidepresivo', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 1.5, (
        ('Con ciclación rápida', 1.29, '1,29'),
        ('Sin ciclación rápida', 0.42, '0,42 (p = 0,04)'),
    ), PURPLE)
    y = para(items, xl + 10, y + 6, '70 bipolares (70 % tipo I; 72,5 % sin ciclación rápida) que habían respondido a antidepresivo '
             'más estabilizador y llevaban 2 meses eutímicos, asignados de forma abierta a continuar o retirar el antidepresivo '
             'durante 1–3 años; el estabilizador se mantuvo en ambos grupos.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_adcicl: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Resultado global', 'Continuar el antidepresivo se asoció con una tendencia a menos síntomas depresivos (diferencia '
         'de −1,84 criterios DSM-IV) y con una recaída depresiva algo más tardía (HR 2,13 [1,00–4,56]), sin más síntomas '
         'maníacos. No mejoró los episodios nuevos ni el tiempo en remisión. El intervalo publicado de la diferencia '
         '(−0,08 a 3,77) no contiene la estimación puntual; se reproduce tal como figura en el resumen.'),
        ('Lectura para la lámina', 'Los autores lo presentan como el primer estudio aleatorizado de retirada con antidepresivos modernos. Con ese diseño, la ciclación rápida vuelve a señalar a los pacientes que '
         'empeoran con la continuación, en la línea de las series de arriba; la muestra es pequeña y el ensayo, abierto.'),
    ), 'add_adcicl')


ADD_NEW[T_ADCICL] = add_adcicl


# ------------------------------------------------------------------ p. 147 · duración del ensayo (lote 42)
T_DURENS = 'Duración del ensayo y depresión bipolar: 6 frente a 8 semanas'


def add_durens(items, n):
    t0, t1 = 628.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P250 (2008)', 'P251–P254 |', 'P251–P254, P707 (2015) |')
    panel(items, 50, t0, 1141, t1, 'Respuesta al placebo en 17 ensayos de monoterapia, 1980–2013 (Nierenberg y colaboradores, 2015; P707)',
          accent=NAVY)
    xl = 68
    items.append(text(xl, t0 + 50, 'Tasa de respuesta agrupada (12 artículos y un póster)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 60.0, (
        ('Fármaco activo', 55.1, '55,1 %'),
        ('Placebo', 39.2, '39,2 %'),
    ), NAVY)
    y = para(items, xl + 10, y + 6, 'Razón de riesgo de respuesta, fármaco frente a placebo: 1,29 (p < 0,001).', 450, size=8.4,
             lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_durens: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('La duración, entre los predictores', 'La probabilidad de recibir placebo y la duración del ensayo se correlacionaron '
         'con la respuesta al placebo; en la metarregresión, la duración y la gravedad basal se correlacionaron con la '
         'razón de riesgo fármaco-placebo.'),
        ('Relación con el argumento de Ghaemi', 'Un análisis agregado muestra que la duración se asocia con la respuesta al '
         'placebo y con la separación fármaco-placebo, que es el supuesto de la lámina. El resumen no da el sentido de '
         'la relación, y el atlas no lo deduce.'),
    ), 'add_durens')


ADD_NEW[T_DURENS] = add_durens


# ------------------------------------------------------------------ p. 160 · rasgos límite (lote 43)
T_LIMITE = 'Rasgos límite elevados y trayectorias de consumo'


def add_limite(items, n):
    t0, t1 = 635.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P188 (520', '| I · asociación', '| E · P708 (2016) | I · asociación')
    panel(items, 50, t0, 1141, t1, 'Comorbilidad diagnosticada: metaanálisis de 42 estudios (Fornaro y colaboradores, 2016; P708)',
          accent=OCHRE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Prevalencia ajustada por trim and fill (IC 95 %)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 40.0, (
        ('Límite en bipolares (28 estudios; n = 5273)', 21.6, '21,6 % [17,0–27,1]'),
        ('Límite en bipolares II (6 estudios)', 37.7, '37,7 % [21,9–56,6]'),
        ('Bipolar en límites (14 estudios; n = 1814)', 18.5, '18,5 % [12,7–26,1]'),
    ), OCHRE)
    if y > t1 - 4:
        L.WARN.append('add_limite: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Concordancia con P188', 'El exceso de comorbilidad límite en el tipo II coincide con la muestra coreana de arriba. En '
         'la metarregresión, más varones y más edad predijeron menos trastorno límite entre los bipolares.'),
        ('Diagnóstico frente a cuestionario', 'Aquí se reúnen diagnósticos de trastorno límite; P188 usa un punto de corte '
         'de cuestionario, que da cifras más del doble de altas (45,5 %). Los autores subrayan las diferencias entre ambos '
         'trastornos más que sus semejanzas.'),
    ), 'add_limite')


ADD_OLD[T_LIMITE] = add_limite


# ------------------------------------------------------------------ p. 164 · estrés de minorías (lote 43)
T_MINOR = 'Estrés de minorías: personas LGTB y salud mental'


def add_minor(items, n):
    t0, t1 = 599.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P67–P69', 'P67–P69 |', 'P67–P69, P709 (2025) |')
    panel(items, 50, t0, 1141, t1, 'Discriminación percibida y síntomas maníacos: cohorte ABCD, 2017–2020 (Nagata y colaboradores, 2025; P709)',
          accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Síntomas maníacos al año siguiente según el motivo de discriminación (IRR, IC 95 %)',
                      'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 2.0, (
        ('País de origen', 1.46, '1,46 [1,15–1,86]'),
        ('Orientación sexual', 1.36, '1,36 [1,21–1,53]'),
        ('Raza y etnia', 1.28, '1,28 [1,13–1,46]'),
        ('Peso', 1.21, '1,21 [1,09–1,34]'),
    ), PURPLE)
    y = para(items, xl + 10, y + 6, '7466 adolescentes estadounidenses de 9 a 14 años; síntomas medidos con la escala 7 Up Mania.',
             450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_minor: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Qué añade al modelo de Meyer', 'Es un dato prospectivo sobre el polo maníaco, que faltaba en la lámina: la '
         'discriminación por orientación sexual precedió a más síntomas maníacos, ajustando por síntomas maníacos, '
         'ansiosos y depresivos previos, consumo, ingresos y otras covariables.'),
        ('Límites', 'Mide síntomas en una escala, no diagnósticos de trastorno bipolar, por lo que la nota de la derecha sigue '
         'vigente. La discriminación es percibida y autoinformada, y la orientación sexual de los participantes no se '
         'analiza por separado en el resumen.'),
    ), 'add_minor')


ADD_OLD[T_MINOR] = add_minor


# ------------------------------------------------------------------ p. 168 · infancia (lote 43)
T_INFAN = 'Infancia y adolescencia'


def add_infan(items, n):
    t0, t1 = 614.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P92, P93', 'P93 |', 'P93, P710 (2019) |')
    panel(items, 50, t0, 1141, t1, 'La prevalencia actualizada: 19 estudios en 2019 frente a 12 en 2011 (Van Meter y colaboradores; P710)',
          accent=TEAL)
    xl = 68
    items.append(text(xl, t0 + 50, 'Prevalencia ponderada en muestras comunitarias de jóvenes (IC 95 %)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 6.0, (
        ('Espectro bipolar · 2011 (P93; n = 16.222)', 1.8, '1,8 % [1,1–3,0]'),
        ('Espectro bipolar · 2019 (P710; n = 56.103)', 3.9, '3,9 % [2,6–5,8]'),
        ('Bipolar I · 2019 (P710)', 0.6, '0,6 % [0,3–1,2]'),
    ), TEAL)
    y = para(items, xl + 10, y + 6, 'En 2019, 7 estudios de EE. UU. y 12 de Sudamérica, Centroamérica o Europa; 1383 jóvenes con '
             'trastorno bipolar. Heterogeneidad significativa en ambas estimaciones.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_infan: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Una cifra mayor sin aumento en el tiempo', 'La estimación del espectro pasa del 1,8 % al 3,9 %, pero los '
         'estudios más recientes dieron tasas más bajas y no hubo aumento en el tiempo ni diferencia entre EE. UU. y otros '
         'países occidentales, como en 2011.'),
        ('Qué la mueve', 'Predijeron cifras más altas los criterios bipolares amplios, una edad mínima mayor y la prevalencia '
         'vital. La forma estricta, el bipolar I, queda en el 0,6 %. Faltan estudios de países no occidentales.'),
    ), 'add_infan')


ADD_OLD[T_INFAN] = add_infan


# ------------------------------------------------------------------ p. 173 · mayores (lote 43)
T_MAYOR = 'Edad avanzada: manía en mayores de 60 años'


def add_mayor(items, n):
    t0, t1 = 597.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P94 |', 'E · P94 |', 'E · P94, P711 (2026) |')
    panel(items, 50, t0, 1141, t1, 'Litemia en mayores: revisión del grupo de trabajo de la ISBD (Nunes y colaboradores, 2026; P711)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Concentraciones séricas de litio en mayores de 60 años (mmol/L)', 'Roboto-Medium', 8.8, NAVY))
    y = _tab(items, xl, t0 + 60, (260, 210), ('Situación', 'Litemia'), (
        ('Media o mediana en los estudios', '0,47–0,67'),
        ('Diana en GERI-BD (manía aguda; P94)', '0,80–0,99 mEq/L'),
        ('Más efectos adversos o toxicidad incipiente', '0,82–1,00'),
        ('Toxicidad franca', '1,20–1,25'),
    ), size=8.6, lead=11.0, pad=4, hsize=8.8, where='add_mayor', ymax=t1 - 4)
    _cols(items, t0, t1, 600, 522, (
        ('Discrepancia fechada', 'La diana de GERI-BD (2017) se solapa con el intervalo que la revisión de 2026 asocia con '
         'más efectos adversos o toxicidad incipiente. Los contextos difieren: un ensayo de 9 semanas en manía aguda frente a '
         '14 estudios observacionales (8808 mayores) de uso de litio, sobre todo de mantenimiento.'),
        ('Lo que concluye la ISBD', 'Los datos apoyan dianas de litemia ajustadas por edad y que los laboratorios informen '
         'intervalos propios para mayores. La función renal reducida y los diuréticos, IECA y AINE exigen vigilancia más '
         'estrecha, en la línea del recuadro de exposición de arriba.'),
    ), 'add_mayor')


ADD_OLD[T_MAYOR] = add_mayor


# ------------------------------------------------------------------ p. 176 · embarazo (lote 44)
T_EMBAR = 'Embarazo y lactancia: litio y antipsicóticos'


def add_embar(items, n):
    t0, t1 = 623.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P95, P96, P109', 'P109 |', 'P109, P712 (2017) |')
    panel(items, 50, t0, 1141, t1, 'Malformaciones cardiacas y dosis: 1,3 millones de embarazos de Medicaid, 2000–2010 (Patorno y colaboradores; P712)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Malformaciones cardiacas tras litio en el primer trimestre (RR ajustado, IC 95 %)', 'Roboto-Medium',
                      8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 4.0, (
        ('Litio, cualquier dosis (n = 663)', 1.65, '1,65 [1,02–2,68]'),
        ('Hasta 600 mg/d', 1.11, '1,11 [0,46–2,64]'),
        ('601–900 mg/d', 1.60, '1,60 [0,67–3,80]'),
        ('Más de 900 mg/d', 3.22, '3,22 [1,47–7,02]'),
    ), RED)
    y = para(items, xl + 10, y + 6, 'Prevalencia 2,41 % con litio, 1,15 % sin exposición y 1,39 % con lamotrigina.', 450, size=8.4,
             lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_embar: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Discrepancia con P95', 'En las seis cohortes de P95 la diferencia cardiaca no fue significativa (aOR 1,54 [0,64–3,70]); '
         'en esta cohorte, más grande y de 2017, sí lo fue, con un gradiente por dosis. Las malformaciones del tracto de '
         'salida del ventrículo derecho, que incluyen la anomalía de Ebstein, fueron del 0,60 % frente al 0,18 % (RR 2,66 '
         '[1,00–7,06]).'),
        ('Magnitud', 'Los autores concluyen que el riesgo existe, pero es menor que el que se había postulado. Los resultados '
         'fueron similares tomando como referencia a las expuestas a lamotrigina.'),
    ), 'add_embar')


ADD_OLD[T_EMBAR] = add_embar


# ------------------------------------------------------------------ p. 177 · comorbilidad médica (lote 44)
T_COMED = 'Comorbilidad médica y carga metabólica'


def add_comed(items, n):
    t0, t1 = 583.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P97, P31', 'P31 |', 'P31, P713 (2017) |')
    panel(items, 50, t0, 1141, t1, 'Del síndrome metabólico a la enfermedad cardiovascular: 92 estudios (Correll y colaboradores, 2017; P713)',
          accent=OCHRE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Trastorno mental grave frente a controles · estudios longitudinales (HR ajustado, IC 95 %)',
                      'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 2.5, (
        ('Enfermedad cardiovascular (31 estudios)', 1.78, '1,78 [1,60–1,98]'),
        ('Cardiopatía coronaria', 1.54, '1,54 [1,30–1,82]'),
        ('Enfermedad cerebrovascular', 1.64, '1,64 [1,26–2,14]'),
        ('Insuficiencia cardiaca', 2.10, '2,10 [1,64–2,70]'),
        ('Muerte cardiovascular', 1.85, '1,85 [1,53–2,24]'),
    ), OCHRE)
    y = para(items, xl + 10, y + 6, '3.211.768 pacientes (esquizofrenia, trastorno bipolar y depresión mayor) y 113.383.368 controles; '
             'prevalencia de enfermedad cardiovascular del 9,9 % a una edad media de 50 años.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_comed: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Qué corresponde al trastorno bipolar', 'Las cifras de la izquierda agrupan los tres diagnósticos. Por separado, el '
         'resumen solo precisa que el trastorno bipolar, como los otros dos, aumentó el riesgo de muerte cardiovascular; '
         'los aumentos de cardiopatía, ictus e insuficiencia cardiaca los especifica solo para la esquizofrenia o la depresión mayor.'),
        ('Moduladores', 'La incidencia cardiovascular creció con el uso de antipsicóticos, el IMC más alto y una prevalencia '
         'basal mayor. Une la carga metabólica de arriba con la mortalidad de la p. %d.' % _sh(320)),
    ), 'add_comed')


ADD_OLD[T_COMED] = add_comed


# ------------------------------------------------------------------ p. 181 · heredabilidad (lote 44)
T_HERED = 'Heredabilidad y arquitectura genética'


def add_hered(items, n):
    t0, t1 = 593.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P104 (familias)', 'P106 (GWAS) |', 'P106 (GWAS), P714 (gemelos, 2019) |')
    panel(items, 50, t0, 1141, t1, 'Segunda estimación sueca, con gemelos: 60,4 % (Johansson y colaboradores, 2019; P714)', accent=NAVY)
    xl = 68
    items.append(text(xl, t0 + 50, 'Heredabilidad del trastorno bipolar en registros suecos', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 80.0, (
        ('Familias, 8,1 millones de hijos (P104)', 58.0, '58 %'),
        ('Gemelos, 92.408 (P714)', 60.4, '60,4 % [50,3–70,5]'),
        ('SNP comunes (P105)', 23.0, '17–29 %'),
    ), NAVY)
    y = para(items, xl + 10, y + 6, '804 gemelos con trastorno bipolar del registro de gemelos y del registro nacional de pacientes; '
             'el 62,2 % eran mujeres.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_hered: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Concordancia entre diseños', 'Con gemelos y con familias, dos diseños distintos sobre la población sueca, la '
         'heredabilidad coincide en torno al 60 %. El modelo de gemelos tuvo en cuenta la edad, el sexo, el truncamiento y '
         'la censura del seguimiento.'),
        ('Sin efecto del sexo', 'Aunque había más mujeres afectadas, la heredabilidad no difirió por sexo ni aparecieron '
         'efectos genéticos específicos de sexo. Los estudios clásicos de gemelos, con cifras más altas, están en la p. %d.' % _sh(182)),
    ), 'add_hered')


ADD_OLD[T_HERED] = add_hered


# ------------------------------------------------------------------ p. 182 · gemelos (lote 44)
T_GEMEL = 'Gemelos y adopción: de dónde sale la heredabilidad'


def add_gemel(items, n):
    t0, t1 = 629.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007)', '| I · la heredabilidad', '| E · P715 (2004) | I · la heredabilidad')
    panel(items, 50, t0, 1141, t1, 'Un estudio poblacional con entrevista estructurada: gemelos finlandeses (Kieseppä y colaboradores, 2004; P715)',
          accent=TEAL)
    xl = 68
    y = _tab(items, xl, t0 + 52, (200, 130, 120), ('Bipolar I', 'P715 (2004)', 'L13, tabla 13–3'), (
        ('Concordancia MZ', '0,43 [0,10–0,82]', '59 %'),
        ('Concordancia DZ', '0,06 [0,00–0,27]', '10 %'),
        ('Correlación en la propensión MZ / DZ', '0,85 / 0,41', '—'),
        ('Heredabilidad', '0,93 [0,69–1,00]', '0,80'),
    ), size=8.6, lead=11.0, pad=4, hsize=8.8, where='add_gemel', ymax=t1 - 4)
    _cols(items, t0, t1, 600, 522, (
        ('El diseño', '19.124 gemelos del mismo sexo nacidos en 1940–1957, cribados con el registro hospitalario y encuestas; '
         '38 pares identificados, con una participación del 68 % y diagnóstico por SCID para el DSM-IV. La concordancia es por probando; las medias de L13 combinan estudios.'),
        ('Lectura frente a la tabla', 'La concordancia es menor que la media de L13, pero la heredabilidad modelizada es mayor. '
         'Los intervalos son muy amplios por el escaso número de pares, y la cifra depende del método, como advierte la nota '
         'de la derecha.'),
    ), 'add_gemel')


ADD_NEW[T_GEMEL] = add_gemel


# ------------------------------------------------------------------ p. 185 · neuroimagen (lote 45)
T_NEUROI = 'Genética compartida y neuroimagen'


def add_neuroi(items, n):
    t0, t1 = 580.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P112–P115', '| H · ningún', '| E · P716 (2016) | H · ningún')
    panel(items, 50, t0, 1141, t1, 'Volúmenes subcorticales en el consorcio ENIGMA: 1710 bipolares y 2594 controles (Hibar y colaboradores, 2016; P716)',
          accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Diferencias frente a controles (|d| de Cohen)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 0.4, (
        ('Ventrículos laterales, mayores', 0.260, '0,26'),
        ('Hipocampo, menor', 0.232, '0,23'),
        ('Tálamo, menor', 0.148, '0,15'),
    ), PURPLE)
    y = para(items, xl + 10, y + 6, 'El resumen publica d = −0,260 para unos ventrículos descritos como agrandados; se representa el '
             'valor absoluto. Sin efecto de la edad de inicio.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_neuroi: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Tipo I y tipo II', 'Frente a controles, el tipo I tuvo ventrículos mayores e hipocampo y amígdala menores; el tipo II, '
         'en la mayor comparación hasta esa fecha, no difirió. Entre sí, los dos tipos no se diferenciaron.'),
        ('Litio', 'En un análisis exploratorio, quienes tomaban litio tenían tálamos mayores que quienes no lo tomaban.'),
        ('Lectura para la lámina', 'Son efectos pequeños, de grupo, con solapamiento amplio entre pacientes y controles: '
         'como el clasificador de arriba, no sirven para diagnosticar a una persona.'),
    ), 'add_neuroi')


ADD_OLD[T_NEUROI] = add_neuroi


# ------------------------------------------------------------------ p. 187 · marcadores (lote 45)
T_MARCAD = 'Marcadores en investigación: autorregistro diario y neuroimagen'


def add_marcad(items, n):
    t0, t1 = 598.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P297 (48 TB', '| H · endofenotipo', '| E · P717 (2025) | H · endofenotipo')
    panel(items, 50, t0, 1141, t1, 'Inestabilidad diaria frente a depresión unipolar: datos de móvil, Copenhague (Faurholt-Jepsen y colaboradores, 2025; P717)',
          accent=TEAL)
    xl = 68
    y = _tab(items, xl, t0 + 52, (230, 230), ('Comparación', 'Resultado'), (
        ('Muestra', '47 TB y 59 trastorno unipolar; 6 meses'),
        ('Registros diarios de ánimo y actividad', 'más de 13.000'),
        ('Nivel de actividad, TB frente a unipolar', 'menor: B −0,61 [−0,98 a −0,24]'),
        ('Inestabilidad del ánimo', 'sin diferencia significativa'),
        ('Inestabilidad de la actividad', 'sin diferencia significativa'),
    ), size=8.6, lead=11.0, pad=4, hsize=8.8, where='add_marcad', ymax=t1 - 4)
    _cols(items, t0, t1, 600, 522, (
        ('Contraste con Mood Zoom', 'En Oxford (P297) la variabilidad diaria separó el TB del trastorno límite; en esta muestra '
         'danesa, la inestabilidad no separó el TB de la depresión unipolar y sí lo hizo el nivel de actividad. Los grupos de '
         'comparación y las medidas son distintos, por lo que los resultados no se contradicen directamente.'),
        ('Límites', 'Análisis exploratorio y a posteriori de dos estudios combinados, con muestra modesta; la inestabilidad se '
         'calculó como raíz de la diferencia cuadrática sucesiva y se corrigió por comparaciones múltiples.'),
    ), 'add_marcad')


ADD_NEW[T_MARCAD] = add_marcad


# ------------------------------------------------------------------ p. 189 · citocinas (lote 45)
T_TRANSD = 'Marco transdiagnóstico y biomarcadores candidatos, 2019–2026'


def add_transd(items, n):
    t0, t1 = 637.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P283 (2025)', '| H · P249 (2026)', '| E · P718 (2016) | H · P249 (2026)')
    panel(items, 50, t0, 1141, t1, 'Citocinas en sangre: 68 estudios en fase aguda y 46 en fase crónica (Goldsmith y colaboradores, 2016; P718)',
          accent=OCHRE)
    xl = 68
    y = _tab(items, xl, t0 + 50, (170, 290), ('Fase', 'Elevadas frente a controles'), (
        ('Aguda (esquizofrenia, manía, TDM)', 'IL-6, TNF-α, sIL-2R e IL-1RA en los tres'),
        ('Tras tratar la manía', 'baja la IL-1RA'),
        ('Crónica · TB eutímico', 'IL-6, IL-1β y sIL-2R (no en el TB deprimido)'),
    ), size=8.4, lead=10.6, pad=3, hsize=8.6, where='add_transd', ymax=t1 - 4)
    _cols(items, t0 - 4, t1, 600, 522, (
        ('Un patrón compartido', 'El perfil se parece entre diagnósticos en las fases aguda y crónica, lo que los autores leen '
         'como posibles vías inmunitarias comunes: un ejemplo biológico del marco de esta lámina, de 2016.'),
        ('Límite', 'La manía aguda tenía solo 10 estudios y su respuesta al tratamiento está menos estudiada.'),
    ), 'add_transd')


ADD_NEW[T_TRANSD] = add_transd


# ------------------------------------------------------------------ p. 199 · método (lote 45)
T_METODO = 'Cómo leer la evidencia farmacológica'


def add_metodo(items, n):
    t0, t1 = 634.0, 781.0
    _free(items, t0, n)
    _retag(items, 'I · advertencias comunes', '| E · ejemplos', '| E · P719 (2011) | E · ejemplos')
    panel(items, 50, t0, 1141, t1, 'Qué modifica la respuesta al placebo en los ensayos de manía: 38 ECA (Yildiz y colaboradores, 2011; P719)',
          accent=NAVY)
    xl = 68
    items.append(text(xl, t0 + 50, 'Mejoría media en la escala de manía en los brazos de placebo (IC 95 %)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 10.0, (
        ('Ensayos de fármacos eficaces', 6.77, '6,77 [5,77–7,76]'),
        ('Ensayos de fármacos ineficaces', 7.61, '7,61 [5,47–8,75]'),
    ), NAVY)
    y = para(items, xl + 10, y + 6, '3812 pacientes con placebo y 6988 con fármaco.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_metodo: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Factores del diseño y de la muestra', 'Menos centros, pacientes más jóvenes y más varones se asociaron con menor '
         'respuesta al placebo y mayor diferencia frente al fármaco. Más psicosis inicial y más pacientes que completaban el '
         'brazo activo aumentaron la mejoría con fármaco; más estados mixtos la redujeron.'),
        ('Para leer un ensayo', 'El tamaño del efecto depende también de quién y dónde se reclutó, no solo del fármaco.'),
    ), 'add_metodo')


ADD_OLD[T_METODO] = add_metodo


# ------------------------------------------------------------------ p. 205 · calidad de guías (lote 46)
T_WFSBP = 'Guías WFSBP y CINP, 2002–2020: método y evolución'


def add_wfsbp(items, n):
    t0, t1 = 636.0, 781.0
    _free(items, t0, n)
    _retag(items, 'F · P547–P551', '| E · revisión P572 (2025)', '| E · revisión P572 (2025), P720 (2015)')
    panel(items, 50, t0, 1141, t1, 'Rigor de elaboración con AGREE II: 14 guías de 2003–2014 (Castellani y colaboradores, 2015; P720)',
          accent=NAVY)
    xl = 68
    items.append(text(xl, t0 + 50, 'Valoración global de las 14 guías', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 8.0, (
        ('Recomendadas', 6, '6'),
        ('Recomendadas con modificaciones', 2, '2'),
        ('No recomendadas', 6, '6'),
    ), NAVY)
    if y > t1 - 4:
        L.WARN.append('add_wfsbp: barras hasta %.0f' % y)
    _cols(items, t0 - 4, t1, 600, 522, (
        ('Rigor medio del 46,8 %', 'Ninguna guía alcanzó la puntuación máxima en rigor de elaboración. Las guías con menor '
         'independencia editorial puntuaron también menos en rigor. El resumen no da la puntuación de cada guía.'),
        ('Lectura para la lámina', 'El cambio de método de la WFSBP y la CINP se entiende en este contexto: el grado de una '
         'recomendación depende también de cómo se elaboró la guía.'),
    ), 'add_wfsbp')


ADD_NEW[T_WFSBP] = add_wfsbp


# ------------------------------------------------------------------ p. 206 · costes (lote 46)
T_WPA = 'WPA 2002: tratamiento, sexo y edad, psicoterapia y costes'


def add_wpa(items, n):
    t0, t1 = 580.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L15 (2002)', '| relación con pp. %d y %d' % (_sh(203), _sh(205)), '| E · P721 (2018) | relación con pp. %d y %d' % (_sh(203), _sh(205)))
    panel(items, 50, t0, 1141, t1, 'El coste revisado: trastorno bipolar I en EE. UU., 2015 (Cloutier y colaboradores, 2018; P721)',
          accent=OCHRE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Mayores componentes del coste en exceso (119.800 millones de dólares)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 40.0, (
        ('Cuidado por familiares y otros', 36, '36 %'),
        ('Asistencia sanitaria directa', 21, '21 %'),
        ('Desempleo', 20, '20 %'),
    ), OCHRE)
    y = para(items, xl + 10, y + 6, 'Coste total 202.100 millones (81.559 dólares por persona); en exceso, 48.333 dólares por persona. '
             'Análisis de sensibilidad: 101.200 a 124.300 millones. Prevalencia supuesta del 1 %.', 450, size=8.4, lead=10.8,
             color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_wpa: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('De 2002 a 2018', 'La estimación citada por la WPA atribuía a los costes directos el 17 % del total. En 2015 la '
         'asistencia sanitaria directa supone el 21 % del coste en exceso, y el cuidado y el desempleo pesan más. Las dos '
         'cifras no son equivalentes: aquí se mide el exceso frente a personas sin trastorno bipolar.'),
        ('Límites', 'Los costes sanitarios se calcularon con el diagnóstico registrado, de modo que excluyen a quienes no '
         'están diagnosticados; los no sanitarios y los indirectos combinan estimaciones de la bibliografía. Solo tipo I.'),
    ), 'add_wpa')


ADD_NEW[T_WPA] = add_wpa


# ------------------------------------------------------------------ p. 217 · placebo en manía (lote 46)
T_MANPLA = 'Manía aguda: ensayos frente a placebo y respuesta'


def add_manpla(items, n):
    t0, t1 = 591.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; tabla 18–1', '| G · respuestas', '| E · P722 (2007) | G · respuestas')
    panel(items, 50, t0, 1141, t1, 'La respuesta al placebo, medida en 21 ensayos de 1991–2005 (Sysko y Walsh, 2007; P722)', accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Tasa de respuesta al placebo', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 40.0, (
        ('Manía aguda, 21 ensayos (P722)', 31.2, '31,2 %'),
        ('Depresión mayor, revisión previa de los autores', 29.7, '29,7 %'),
        ('Placebo en la figura 18–4 (L13)', 25.0, '≈ 25 %'),
    ), RED)
    y = para(items, xl + 10, y + 6, 'Respuesta: reducción de al menos el 50 % en YMRS o MRS, o CGI-I de 1 o 2 (20 de los 21 '
             'estudios).', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_manpla: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Discrepancia moderada', 'La tasa agregada de placebo (31,2 %) es algo mayor que el 25 % de la figura de Bowden que '
         'reproduce L13. Ambas se refieren a ensayos de los mismos años, pero con conjuntos y criterios de respuesta distintos.'),
        ('¿Sube con los años?', 'Con la YMRS (14 estudios), la respuesta al placebo aumentó con el año de publicación (r = 0,545; '
         'p = 0,04); al añadir los estudios con CGI y MRS, la asociación dejó de ser significativa (r = 0,374; p = 0,10).'),
    ), 'add_manpla')


ADD_NEW[T_MANPLA] = add_manpla


# ------------------------------------------------------------------ p. 220 · depresión bipolar (lote 46)
T_DEPPLA = 'Depresión bipolar: ensayos frente a placebo y litio'


def add_deppla(items, n):
    t0, t1 = 606.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; tablas 19–1', '| G · % calculados', '| E · P723 (2014) | G · % calculados')
    panel(items, 50, t0, 1141, t1, 'Nueve años después: metaanálisis de tratamientos múltiples, 29 ECA (Taylor y colaboradores, 2014; P723)',
          accent=PURPLE)
    xl = 68
    y = _tab(items, xl, t0 + 52, (110, 175, 175), ('Fármaco', 'Tabla 19–1 (L13, 2005)', 'P723 (2014)'), (
        ('Lamotrigina', 'efecto moderado a grande', 'eficacia menos sólida; viraje alto'),
        ('Litio', 'efecto moderado', 'digno de consideración'),
        ('Tricíclicos', 'similares al litio', 'dignos de consideración'),
        ('Olanzapina', 'efecto pequeño', 'entre los mejores; recomendada'),
        ('ISRS', 'quizá como tricíclicos', 'recomendados'),
    ), size=8.4, lead=10.8, pad=4, hsize=8.6, where='add_deppla', ymax=t1 - 4)
    _cols(items, t0, t1, 600, 522, (
        ('La muestra', '29 ensayos doble ciego de 4 a 16 semanas con 8331 adultos. Olanzapina con fluoxetina y olanzapina '
         'encabezaron el tamaño del efecto; ziprasidona y quetiapina tuvieron el menor viraje a manía.'),
        ('Discrepancia fechada', 'La lamotrigina, la única con evidencia consistente en 2002 (p. %d) y con' % _sh(206) + ' efecto «moderado a '
         'grande» en 2005, queda en 2014 entre los fármacos que no recomiendan, por eficacia menos sólida y riesgo de viraje. '
         'Son conclusiones de los autores, no de una guía.'),
    ), 'add_deppla')


ADD_NEW[T_DEPPLA] = add_deppla


# ------------------------------------------------------------------ p. 228 · mantenimiento y NNT (lote 47)
T_MANTNNT = 'Mantenimiento: tiempo hasta la recaída y NNT'


def add_mantnnt(items, n):
    t0, t1 = 628.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · medianas y proporciones', '| G/I · NNT bruto', '| E · P724 (2017) | G/I · NNT bruto')
    panel(items, 50, t0, 1141, t1, 'Antipsicóticos de segunda generación en mantenimiento: 15 ECA, 6142 pacientes (Lindström y colaboradores, 2017; P724)',
          accent=TEAL)
    xl = 68
    items.append(text(xl, t0 + 50, 'Recaída con el antipsicótico añadido a litio o valproato (RR, IC 95 %)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 1.0, (
        ('Quetiapina', 0.38, '0,38 [0,32–0,46]'),
        ('Ziprasidona', 0.62, '0,62 [0,40–0,96]'),
        ('Aripiprazol', 0.65, '0,65 [0,50–0,85]'),
    ), TEAL)
    if y > t1 - 4:
        L.WARN.append('add_mantnnt: barras hasta %.0f' % y)
    _cols(items, t0 - 4, t1, 600, 522, (
        ('El diseño enriquecido, cuantificado', 'Todos los ECA salvo dos estabilizaron antes a los pacientes con el fármaco '
         'estudiado. Ninguno pasó de 2 años y casi todos incluyeron solo bipolares I. Los autores señalan sesgos de '
         'selección, de abandono y de publicación.'),
        ('Por polo', 'Añadida, solo la quetiapina redujo los episodios maníacos y los depresivos. En monoterapia, olanzapina, '
         'quetiapina y risperidona superaron al placebo en recaídas globales.'),
    ), 'add_mantnnt')


ADD_OLD[T_MANTNNT] = add_mantnnt


# ------------------------------------------------------------------ p. 229 · profilaxis (lote 47)
T_PROFIL = 'Profilaxis: ensayos frente a placebo y fuerza de la evidencia'


def add_profil(items, n):
    t0, t1 = 593.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · L13 (2007; tablas 20–10', 'E · opinión de expertos, 2007', 'E · experto, 2007; P725 (2016)')
    panel(items, 50, t0, 1141, t1, 'En la práctica clínica: monoterapia de mantenimiento en historias del Reino Unido (Hayes y colaboradores, 2016; P725)',
          accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Años hasta que fracasó el 75 % de las monoterapias (IC 95 %)', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 2.6, (
        ('Litio (n = 1505)', 2.05, '2,05 [1,63–2,51]'),
        ('Olanzapina (n = 1366)', 1.13, '1,13 [1,00–1,31]'),
        ('Valproato (n = 1173)', 0.98, '0,98 [0,84–1,18]'),
        ('Quetiapina (n = 1075)', 0.76, '0,76 [0,64–0,84]'),
    ), PURPLE)
    y = para(items, xl + 10, y + 6, 'Fracaso: suspender el fármaco o añadir otro estabilizador, antipsicótico, antidepresivo o '
             'benzodiacepina. 5089 pacientes.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_profil: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Concordancia con la tabla de 2007', 'El litio, con más ensayos y la máxima fuerza de evidencia en la tabla 20–12, fue '
         'también la monoterapia más duradera en la práctica. La ventaja se mantuvo con emparejamiento por propensión, con '
         'una definición más restrictiva de fracaso y excluyendo los tres primeros meses.'),
        ('Qué mide', 'Un estudio de cohorte no aleatorizado mide la persistencia de la monoterapia, no la prevención de '
         'episodios, y puede conservar confusión por indicación pese al emparejamiento.'),
    ), 'add_profil')


ADD_NEW[T_PROFIL] = add_profil


# ------------------------------------------------------------------ p. 243 · antipsicóticos en depresión (lote 47)
T_APDEP = 'Antipsicóticos en depresión bipolar: NNT y juicio de experto'


def add_apdep(items, n):
    t0, t1 = 612.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P255 (2003)', 'P243 (2025) |', 'P243 (2025), P726 (2018) |')
    panel(items, 50, t0, 1141, t1, 'Red bayesiana de 14 ECA de monoterapia, 6221 pacientes (Ostacher y colaboradores, 2018; P726)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Diferencia en MADRS a favor de la lurasidona (intervalo de credibilidad 95 %)', 'Roboto-Medium',
                      8.8, NAVY))
    y = _tab(items, xl, t0 + 64, (200, 260), ('Comparador', 'Diferencia'), (
        ('Placebo', '−4,70 [−7,20 a −2,21]'),
        ('Aripiprazol', '−3,62 [−7,04 a −0,20]'),
        ('Ziprasidona', '−3,38 [−6,68 a −0,11]'),
        ('Olanzapina', '−0,15 [−3,12 a 2,74], no significativa'),
        ('Quetiapina', '0,10 [−2,68 a 2,84], no significativa'),
    ), size=8.6, lead=11.0, pad=4, hsize=8.8, where='add_apdep', ymax=t1 - 4)
    _cols(items, t0, t1, 600, 522, (
        ('Tolerabilidad', 'Menos aumento de peso con lurasidona que con olanzapina (−2,54 kg) y quetiapina (−0,83 kg), y menos '
         'somnolencia que con quetiapina y ziprasidona; sin diferencias en abandonos ni en síntomas extrapiramidales.'),
        ('Concordancia y cautela', 'Coincide con la preferencia de Ghaemi por la lurasidona por su perfil metabólico. Dos de '
         'los seis autores pertenecían a Sunovion, fabricante de la lurasidona, y otros tres a consultoras (afiliaciones en '
         'PubMed).'),
    ), 'add_apdep')


ADD_NEW[T_APDEP] = add_apdep


# ------------------------------------------------------------------ p. 250 · fichas 2 (lote 47)
T_FICH2 = 'Fichas sintéticas por fármaco · 2'


def add_fich2(items, n):
    t0, t1 = 635.0, 781.0
    _free(items, t0, n)
    _retag(items, 'F · indicación CIMA', '| E · dato nuclear', '| E · P727 (2013) | E · dato nuclear')
    panel(items, 50, t0, 1141, t1, 'Aripiprazol en la manía aguda: revisión Cochrane, 10 ECA y 3340 participantes (Brown y colaboradores, 2013; P727)',
          accent=NAVY)
    xl = 68
    y = _tab(items, xl, t0 + 50, (210, 250), ('Comparación', 'Resultado'), (
        ('Frente a placebo, YMRS a 3 semanas*', 'DM −3,66 [−5,82 a −2,05]; no a 6 semanas'),
        ('Frente a litio o haloperidol, 3 semanas', 'DM 0,07 [−1,24 a 1,37]'),
        ('Anticolinérgicos, frente a placebo', 'RR 3,28 [1,82–5,91]'),
        ('Acatisia referida, frente a litio', 'RR 2,97 [1,37–6,43] a 12 semanas'),
    ), size=8.4, lead=10.6, pad=3, hsize=8.6, where='add_fich2', ymax=t1 - 4)
    _cols(items, t0 - 4, t1, 600, 522, (
        ('Complemento de la ficha D09', 'La diferencia con placebo es modesta y no se mantuvo a 6 semanas. A 12 semanas, el '
         'haloperidol produjo más trastornos del movimiento que el aripiprazol, y el litio menos acatisia referida.'),
        ('Calidad', 'Riesgo de sesgo incierto y abandonos superiores al 20 % por brazo en ocho de los diez ensayos. *Incluye adultos, niños y adolescentes.'),
    ), 'add_fich2')


ADD_OLD[T_FICH2] = add_fich2


# ------------------------------------------------------------------ p. 257 · litemia (lote 48)
T_LITEM = 'Litemia y prevención: depresión frente a manía (2022)'


def add_litem(items, n):
    t0, t1 = 594.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P561 (2022)', 'F · P557 (2013) |', 'F · P557 (2013) | H · P728 (2019) |')
    panel(items, 50, t0, 1141, t1, 'La recomendación de consenso: grupo de trabajo ISBD/IGSLI sobre el litio (Nolen y colaboradores, 2019; P728)',
          accent=TEAL)
    xl = 68
    y = _tab(items, xl, t0 + 52, (230, 230), ('Situación (adultos)', 'Litemia de mantenimiento (mmol/L)'), (
        ('Estándar', '0,60–0,80'),
        ('Buena respuesta y mala tolerancia', 'bajar a 0,40–0,60'),
        ('Respuesta insuficiente y buena tolerancia', 'subir a 0,80–1,00'),
        ('Mayores, 65–79 años (sin consenso)*', 'habitualmente 0,40–0,60; máximo 0,70–0,80'),
        ('Mayores de 80 años (sin consenso)*', 'máximo 0,70'),
    ), size=8.4, lead=10.8, pad=4, hsize=8.6, where='add_litem', ymax=t1 - 4)
    _cols(items, t0, t1, 600, 522, (
        ('Base del consenso', 'Con criterios estrictos no se pudo seleccionar ningún estudio; al relajarlos entraron siete, y '
         'cuatro sugerían mejor eficacia por encima de un umbral de 0,45–0,60 y hasta 0,80–1,00 mmol/L. El acuerdo se fijó '
         'con al menos el 80 % del grupo en una encuesta Delphi. *Recomendación de la mayoría, sin consenso.'),
        ('Concordancia con Hsu (2022)', 'El tramo alto que el consenso reserva para la respuesta insuficiente coincide con la '
         'litemia que el metaanálisis de arriba asocia con la prevención de la depresión (1,13 mmol/L para el mismo efecto).'),
    ), 'add_litem')


ADD_NEW[T_LITEM] = add_litem


# ------------------------------------------------------------------ p. 326 · litio y suicidio (lote 48)
T_LITMORT = 'Litio: mortalidad, suicidio, prevención y riñón'


def add_litmort(items, n):
    t0, t1 = 612.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P490 (2023)', '| E · revisiones', '| E · P729 (2005) | E · revisiones')
    panel(items, 50, t0, 1141, t1, 'Dinamarca, 1995–1999: todos los pacientes tratados con litio (Kessing y colaboradores, 2005; P729)',
          accent=RED)
    xl = 68
    items.append(text(xl, t0 + 50, 'Suicidio con tratamiento continuado frente a una sola compra (razón de tasas, IC 95 %)',
                      'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 1.2, (
        ('Dinamarca · dos o más compras (P729)', 0.44, '0,44 [0,28–0,70]'),
        ('Taiwán · litio, suicidio (P490)', 0.39, '0,39'),
    ), RED)
    y = para(items, xl + 10, y + 6, '13.186 pacientes con al menos una compra de litio y 1,2 millones de personas de la población '
             'general; suicidios según el certificado de defunción.', 450, size=8.4, lead=10.8, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_litmort: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Concordancia entre registros', 'Dos registros nacionales distantes en el tiempo dan una reducción de magnitud '
         'parecida. La tasa de suicidio bajó a medida que aumentaba el número de recetas, sin interacción con el sexo ni con '
         'la edad. Quienes compraban litio tenían más suicidio que la población general.'),
        ('Mismo límite', 'Compararse con quienes compraron una sola vez no elimina la confusión por adherencia y gravedad. El '
         'mayor ensayo aleatorizado diseñado para ello (P101, 2022) se detuvo por futilidad; está en la p. %d.' % (_pg('lisuic17') - 1)),
    ), 'add_litmort')


ADD_NEW[T_LITMORT] = add_litmort


# ------------------------------------------------------------------ p. 327 · Delphi del litio (lote 48)
T_LITDEL = 'Litio: siete afirmaciones contra los mitos y un Delphi, 2023–2025'


def add_litdel(items, n):
    t0, t1 = 598.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E (experto) · P302', '| ambos con beca', '| E · P730 (2020) | ambos con beca')
    panel(items, 50, t0, 1141, t1, 'Lo que se prescribe: visitas psiquiátricas por trastorno bipolar en EE. UU., 1997–2016 (Rhee y colaboradores, 2020; P730)',
          accent=PURPLE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Porcentaje de visitas con cada grupo de fármacos', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 70.0, (
        ('Estabilizadores · 1997–2000', 62.3, '62,3 %'),
        ('Estabilizadores · 2013–2016', 26.4, '26,4 %'),
        ('Antipsicóticos · 1997–2000', 12.4, '12,4 %'),
        ('Antipsicóticos · 2013–2016', 51.4, '51,4 %'),
        ('Antidepresivo sin estabilizador · 2013–2016', 40.9, '40,9 % (17,9 % en 1997–2000)'),
    ), PURPLE)
    if y > t1 - 4:
        L.WARN.append('add_litdel: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('El contexto del consenso', 'Los documentos italianos defienden el litio en un momento en que, al menos en EE. UU., los '
         'antipsicóticos de segunda generación han desplazado en gran parte a los estabilizadores (OR ajustada 0,18 para '
         'estos). El estudio agrupa los estabilizadores y no separa el litio en el resumen publicado.'),
        ('Antidepresivos', 'Su prescripción persistió (57,5 %% de las visitas en 2013–2016) pese a la falta de pruebas de '
         'eficacia en el trastorno bipolar, según los autores (pp. %d y %d).' % (_pg(85), _pg('depresstrials'))),
    ), 'add_litdel')


ADD_NEW[T_LITDEL] = add_litdel


# ------------------------------------------------------------------ p. 331 · adherencia (lote 48)
T_ADHER = 'Adherencia, ciclación rápida histórica e instrumentos'


def add_adher(items, n):
    t0, t1 = 579.0, 781.0
    _free(items, t0, n)
    _retag(items, 'E · P141, P149, P151, P153', 'P153 |', 'P153, P731 (2020) |')
    panel(items, 50, t0, 1141, t1, 'Cuánta no adherencia: metaanálisis de 35 estudios observacionales (Semahegn y colaboradores, 2020; P731)',
          accent=OCHRE)
    xl = 68
    items.append(text(xl, t0 + 50, 'Prevalencia agrupada de no adherencia a psicofármacos', 'Roboto-Medium', 8.8, NAVY))
    y = _bars(items, xl, t0 + 58, 300, 470, 70.0, (
        ('Esquizofrenia (9 estudios)', 56, '56 %'),
        ('Depresión mayor (16 estudios)', 50, '50 %'),
        ('Trastorno bipolar (10 estudios)', 44, '44 %'),
        ('Global', 49, '49 %'),
    ), OCHRE)
    y = para(items, xl + 10, y + 6, 'Adultos; estudios publicados hasta el 31 de diciembre de 2017.', 450, size=8.4, lead=10.8,
             color=GRAY)
    if y > t1 - 4:
        L.WARN.append('add_adher: barras hasta %.0f' % y)
    _cols(items, t0, t1, 600, 522, (
        ('Concordancia con P141', 'La cifra agregada para el trastorno bipolar (44 %) coincide con la «cerca de la mitad» de '
         'la base de datos estadounidense que cita la revisión de arriba.'),
        ('Factores asociados', 'Conducta individual, falta de apoyo social, factores clínicos, del tratamiento y de la '
         'enfermedad, y del sistema sanitario. Los autores piden intervenciones a varios niveles. El resumen publicado no da intervalos '
         'para las prevalencias por diagnóstico.'),
    ), 'add_adher')


ADD_OLD[T_ADHER] = add_adher


# ------------------------------------------------------------------ método · escala de niveles de evidencia (lote 49)
T_METODO_N = 'Método de verificación y fuentes normativas'


def add_metodo_niveles(items, n):
    from pages46 import LEVELS
    from pages41 import chip
    x = 50
    items.append(text(x, 645, 'Niveles de evidencia de las síntesis de capítulo:', 'Roboto-Medium', 8.6, NAVY))
    x += sw('Niveles de evidencia de las síntesis de capítulo:', 'Roboto-Medium', 8.6) + 8
    for k in range(1, 8):
        lab, col = LEVELS[k]
        x = chip(items, x, 645, lab, col, size=8.0, pad=5)
    if x > 1145:
        L.WARN.append('add_metodo_niveles: chips hasta %.0f' % x)
    items.append(text(50, 661, 'Niveles de evidencia E1–E7. E7: datos en animales, '
                      'in vitro o en tejido humano fuera del paciente. Cifra tomada de un manual (L##): nivel del estudio primario que cita; '
                      'juicio del propio manual: E6.', 'Roboto-Regular', 7.6, GRAY))
    if sw(items[-1]['text'], 'Roboto-Regular', 7.6) > 1090:
        L.WARN.append('add_metodo_niveles: nota demasiado larga')



# ------------------------------------------------------------------ cap. 8 · lámina de apertura del bloque de antidepresivos (lote 50)
def fkadrule(n, part):
    """Fountoulakis 2008 (P206, págs. 763 y 771–772, leído en el original): la regla del antidepresivo acompañado y su contraste."""
    import pages46 as P46
    from layout31 import new_page
    from pages41 import subtitle
    PG = P46.PG
    it = new_page('Antidepresivos en el bipolar: la regla de Fountoulakis (2008)', 'PARTE %s  ·  MODULADORES · ANTIDEPRESIVOS · MARCO' % part,
                  'E (experto) · P206 (2008), págs. 763 y 771–772 | E · P38, P39, P202, P210, P212, P214, P256 | I · cada afirmación remite '
                  'a la lámina que la contrasta', n)
    subtitle(it, 'En 2008 Fountoulakis resumió el uso del antidepresivo en una regla: nunca solo, siempre con un antimaníaco. '
                 'Las láminas del bloque la contrastan.')
    t0, t1 = 140, 556
    panel(it, 48, t0, 452, t1, 'La posición de 2008 (P206)', accent=OCHRE)
    y = t0 + 52
    for k, s in enumerate((
            'Los antidepresivos no deben usarse nunca en monoterapia, sino siempre junto a un estabilizador o un antipsicótico '
            'atípico, por el riesgo de inducir el polo opuesto, episodios mixtos y ciclación rápida (pág. 771).',
            'Con antidepresivo y estabilizador, en torno al 14 % vira a manía o hipomanía; sin antimaníaco, en torno al 25 %. La '
            'venlafaxina vira más que los ISRS. STEP-BD discute que exista ese efecto adverso (pág. 771).',
            'La fluoxetina tiene eficacia probada en la depresión bipolar, sobre todo combinada con olanzapina, combinación que no '
            'se asoció a viraje. Otros estudios no apoyan la utilidad de los antidepresivos en general (pág. 771).',
            'Parte de los estados mixtos, la ciclación rápida y la mala recuperación interepisódica de hoy podría ser iatrogénica, '
            'por una prescripción equivocada de antidepresivos y de antipsicóticos típicos (pág. 763).')):
        chip(it, 66, y + 10, str(k + 1), OCHRE, size=9.0)
        y = para(it, 92, y + 10, s, 344, size=9.6, lead=12.8, color=INK) + 12
    if y > t1 - 6:
        L.WARN.append('fkadrule: posición hasta %.0f' % y)

    panel(it, 466, t0, 1143, t1, 'Qué mostraron los datos sobre cada afirmación, y dónde', accent=NAVY)
    rows = [
        ('1 · Nunca en monoterapia', 'Registro sueco de 3.240 pacientes bipolares: más manía con antidepresivo solo (HR 2,83); '
         'con estabilizador, ningún aumento en los tres primeros meses (HR 0,79) (P38, 2014).', 'p. %d' % PG(85)),
        ('2 · Viraje del 14 % frente al 25 %', 'El 14 % procede del análisis intermedio de 2001 con los tres fármacos agrupados '
         '(P214); el 25 %, de una serie retrospectiva (Bottlender y colaboradores, 2001, según P206). En ensayos aleatorizados: '
         '3,8 % con antidepresivo frente a 4,7 % con placebo (P212, 2004).', 'p. %d' % PG('switchrates')),
        ('', 'Atribuir un viraje a un fármaco exige una cronología: exposición, síntomas, retirada y seguimiento. Tres cursos '
         'ilustrativos.', 'pp. %d–%d' % (PG(90), PG(92))),
        ('3 · Ciclación rápida iatrogénica', 'Atribuida al antidepresivo en el 26–35 % de tres series de los noventa (P202, 2000) '
         'y en el 23 % de 85 pacientes no seleccionados (P210, 2000); muestras terciarias y diseños no controlados.',
         'p. %d' % PG('adcycling')),
        ('4 · Eficacia', 'En STEP-BD, añadir un antidepresivo no mejoró la recuperación duradera: 23,5 % frente a 27,3 % con '
         'placebo (P256, 2007). La lectura de Ghaemi, más restrictiva, está en la misma lámina.', 'p. %d' % PG('adghaemi')),
        ('', 'Por qué los ensayos de depresión bipolar pueden no separar del placebo: 6 frente a 8 semanas.',
         'p. %d' % PG('trialdur')),
    ]
    y = _tab(it, 484, t0 + 50, (176, 380, 76), ('Afirmación de 2008', 'Qué mostraron los datos (fechados)', 'Lámina'), rows,
             size=9.0, lead=11.6, hsize=9.2, pad=6.0, where='fkadrule', ymax=t1 - 6)

    t2, t3 = 570, 788
    _cols3 = (
        ('Siete años después (L14, 2015)', TEAL,
         'En su tratado, la tabla 16.4 da a la fluoxetina en monoterapia la nota A, mientras el texto la llama no concluyente '
         '(págs. 473 y 540). Los grados de 2014 por fármaco están en la p. %d.' % PG('fk_dep')),
        ('El otro modelo de Fountoulakis (2012)', PURPLE,
         'No trata del viraje sino del efecto antidepresivo de los antipsicóticos: un esquema de receptores en círculos '
         'concéntricos (p. %d).' % PG('fkcircles')),
        ('Conflictos declarados (P206)', RED,
         'Miembro de consejos consultivos de Wyeth (desvenlafaxina) y de Solvay (agomelatina); honorarios de AstraZeneca, '
         'Eli Lilly y Janssen-Cilag; investigación financiada por AstraZeneca y Pfizer.'),
    )
    xs = [48, 418, 788, 1143]
    for k, (ttl, col, body) in enumerate(_cols3):
        x0, x1 = xs[k], xs[k + 1] - 14 if k < 2 else xs[k + 1]
        panel(it, x0, t2, x1, t3, ttl, accent=col)
        yy = para(it, x0 + 18, t2 + 52, body, x1 - x0 - 36, size=9.6, lead=12.8, color=INK)
        if yy > t3 - 6:
            L.WARN.append('fkadrule: tarjeta %d hasta %.0f' % (k, yy))
    return it


fkadrule.nofix = True
PLACE = [('8', 'chap8cover', fkadrule)]


# ------------------------------------------------------------------ cap. 6 ↔ cap. 12 · polaridad predominante y brújula preventiva (lote 50)
T_BRUJ = 'Brújula preventiva: manía frente a depresión'
T_POLV = 'Polaridad predominante: cohortes, definiciones y contradicciones'


def add_bruj(items, n):
    old = '| I · relación con pp. %d y %d–%d' % (_sh(113), _sh(225), _sh(226))
    _retag(items, 'E · HR/RR por polo', old,
           '| I · relación con pp. %d–%d (polaridad predominante) y %d–%d; L14 (2015), p. %d' % (_sh(113), _sh(117), _sh(225), _sh(226), _pg('fk_maint')))


def add_polv(items, n):
    _retag(items, 'E · P287 (2008)', '| relación con p. %d' % _sh(113),
           '| relación con p. %d y, para la prevención por polo, pp. %d–%d' % (_sh(113), _sh(225), _pg('fk_maint')))


ADD_OLD[T_BRUJ] = add_bruj
ADD_NEW[T_POLV] = add_polv


# ================================================================== lote 51 · Maj y Sartorius (L16, 2002) y Phelps (L17, 2016)
def _bkpanel(it, x0, t, x1, b, ttl, col, paras, where, size=9.6, lead=12.8):
    panel(it, x0, t, x1, b, ttl, accent=col)
    y = t + 52
    for k, s in enumerate(paras):
        y = para(it, x0 + 18, y, s, x1 - x0 - 36, size=size, lead=lead, color=INK if k == 0 else GRAY) + 8
    if y > b - 4:
        L.WARN.append('%s: «%s» hasta %.0f (límite %.0f)' % (where, ttl[:30], y, b))
    return y


def wpadep(n, part):
    """L16 (Maj y Sartorius, 2002), comentarios al cap. 1, págs. 54–75, leídos en el original (pág. impresa = pág. del PDF − 15)."""
    from layout31 import new_page
    from pages41 import subtitle
    it = new_page('WPA 2002: depresión, dimensiones y bipolaridad blanda', 'PARTE %s  ·  ESPECTRO · OPINIÓN FECHADA' % part,
                  'H · L16 (2002), comentarios 1.2, 1.6, 1.7 y 1.9, págs. 54–75 | I · opiniones de 2002 contrastadas con '
                  'datos posteriores del atlas', n)
    subtitle(it, 'Cuatro comentarios al capítulo de diagnóstico del volumen de depresión de la WPA (2002): cómo medir, qué hay '
                 'debajo de una depresión y dónde empieza la bipolaridad.')
    t0, t1, t2, t3 = 132, 404, 418, 690
    _bkpanel(it, 48, t0, 590, t1, 'Angst · un espacio de dimensiones (1.2, págs. 54–56)', TEAL, [
        'Propone describir la depresión por gravedad (de leve a psicótica), duración (de días a años) y frecuencia (de un '
        'episodio a la ciclación rápida), sin suponer que cada subgrupo sea una enfermedad distinta. Distimia y depresión breve '
        'recurrente serían categorías artificiales: no hay prueba de que existan como entidades separadas.',
        'Su horizonte es un espacio multidimensional (depresión, manía, ansiedad y demás síndromes) en el que cada persona es un '
        'punto y su evolución vital, una trayectoria. Lo declara lejano y lo llama cambio de paradigma. Es la idea que el método '
        'geométrico del atlas lleva a la lámina.'], 'wpadep')
    _bkpanel(it, 604, t0, 1143, t1, 'Akiskal · la frontera bipolar de la depresión (1.7, págs. 68–70)', PURPLE, [
        'Hasta un 50 % de las depresiones unipolares tendría que reclasificarse como «pseudounipolar». El temperamento '
        'ciclotímico sería el mejor marcador longitudinal del bipolar II: en el estudio prospectivo del NIMH predijo el paso de '
        'unipolar a bipolar II, y en el francés EPIDEP fue el mejor correlato diagnóstico.',
        'La depresión atípica y el bipolar II con rasgos límite se solaparían hasta en un 70 %. Depresión atípica, pánico, fobia '
        'social, bipolar II, ciclotimia y trastorno límite compartirían diátesis. Propone examinar toda depresión ansiosa en '
        'busca de bipolaridad blanda.'], 'wpadep')
    _bkpanel(it, 48, t2, 590, t3, 'Coryell · la depresión secundaria (1.6, págs. 65–68)', OCHRE, [
        'Las crisis de pánico, las obsesiones y los delirios confinados a los episodios depresivos no anuncian un trastorno '
        'añadido. La depresión secundaria, en cambio, da con más frecuencia conducta suicida, síntomas residuales y recaídas.',
        'Advierte que el trastorno límite se trata a menudo como bipolar de ciclación rápida por su labilidad. Señales de un '
        'trastorno subyacente: no hay un inicio claro (pregunta: ¿cuándo pasó dos meses sin síntomas?), el paciente vive los '
        'síntomas como su forma de ser y estos aparecen y desaparecen sin concordancia con los demás.'], 'wpadep')
    _bkpanel(it, 604, t2, 1143, t3, 'Zisook · la edad y el duelo (1.9, págs. 73–75)', NAVY, [
        'En la adolescencia, la depresión se presenta más con irritabilidad, cambios de conducta, retraimiento, consumo y quejas '
        'somáticas que con tristeza. La que empieza en la adolescencia anuncia un curso crónico o recurrente y sería más proclive '
        'al viraje bipolar que la de inicio tardío.',
        'Pide eliminar la exclusión por duelo, que el DSM-5 retiró en 2013. Lectura del atlas: son opiniones de 2002. La cifra '
        'del 50 % de Akiskal contrasta con las tasas de conversión medidas después, del 2,82 al 22,5 % según el ámbito (P217–P220).'],
        'wpadep')
    return it


def phelpsbi(n, part):
    """L17 (Phelps, 2016), caps. 1 y 2, leídos en el original (libro electrónico: se cita por capítulo)."""
    from layout31 import new_page
    from pages41 import subtitle
    it = new_page('Phelps (2016): la cuña de la hipomanía y el índice de bipolaridad',
                  'PARTE %s  ·  EVALUACIÓN · ESPECTRO MEDIO' % part,
                  'E (experto) · L17 (2016), caps. 1 y 2 | E · P147 (2004) | I · el índice se cita según L17; su validación, '
                  'también', n)
    subtitle(it, 'Para Phelps la pregunta no es si el paciente es bipolar, sino cuánto: entre la depresión mayor y el bipolar I '
                 'hay un continuo, y la decisión depende de marcadores que no son la manía.')
    t0, t1 = 132, 470
    panel(it, 48, t0, 520, t1, 'La «cuña» de la hipomanía (cap. 1)', accent=TEAL)
    y = para(it, 66, t0 + 52, 'El proyecto Spectrum halló que los síntomas hipomaníacos y maníacos forman un continuo suave, de '
             'ausentes a plenos (Cassano y colaboradores, P147). Phelps lo divide en cinco puntos: A es depresión mayor; E, bipolar I. '
             'Ejemplo del libro con el sueño:', 436, size=9.6, lead=12.8, color=INK) + 8
    rows = [('A', 'Sin alteración del sueño'), ('B', '6 horas o menos, a veces entrecortado'), ('C', '4 horas o menos, con frecuencia'),
            ('D', '2 horas o menos, despertar precoz'), ('E', 'Noches enteras sin dormir')]
    y = _tab(it, 66, y, (60, 376), ('Punto', 'Insomnio (tabla 1.1)'), rows, size=9.2, lead=11.6, hsize=9.2, pad=5.0,
             where='phelpsbi', ymax=t1 - 60)
    y = para(it, 66, y + 10, 'En el punto B, el diagnóstico depende sobre todo de quién vea al paciente: el clínico «de espectro» '
             'invoca bipolaridad; el que sigue el DSM diagnostica depresión mayor.', 436, size=9.2, lead=12.2, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('phelpsbi: cuña hasta %.0f' % y)
    panel(it, 534, t0, 1143, t1, 'Índice de bipolaridad de Sachs (2004), según Phelps (cap. 2)', accent=PURPLE)
    rows = [('Episodio (criterios DSM)', 'Euforia o grandiosidad prominentes', 'Recurrente unipolar o psicosis alguna vez'),
            ('Historia familiar', 'Familiar de primer grado con TB claro', 'Familiar de primer grado con posible depresión recurrente o ansiedad'),
            ('Edad de inicio (primera depresión)', '15–19 años', 'Después de los 45 años (5 puntos)'),
            ('Curso y rasgos asociados', 'Manías recurrentes con recuperación plena de al menos dos meses', '—'),
            ('Respuesta al tratamiento', '—', '—')]
    y = _tab(it, 552, t0 + 50, (170, 205, 198), ('Dimensión (20 puntos cada una)', '20 puntos', 'Puntuación mínima (2)'),
             rows, size=8.8, lead=11.2, hsize=9.0, pad=5.0, where='phelpsbi', ymax=t1 - 60)
    y = para(it, 552, y + 10, 'Cuatro de las cinco dimensiones, el 80 % del peso, son marcadores no maníacos. Con un punto de corte de '
             '50, la sensibilidad fue de 0,91 y la especificidad de 0,90 frente a la MINI 6.0 (Aiken y colaboradores, 2015, según L17). '
             'Las celdas con guion no se transcriben aquí.', 573, size=9.2, lead=12.2, color=GRAY)
    if y > t1 - 6:
        L.WARN.append('phelpsbi: índice hasta %.0f' % y)
    t2, t3 = 484, 690
    _bkpanel(it, 48, t2, 590, t3, 'Lo que Phelps propone hacer', OCHRE, [
        'Informar el índice completo en la historia clínica, en lugar de «sin síntomas maníacos», para que el siguiente clínico '
        'sepa qué se buscó. Ante la ansiedad, y antes de un tercer antidepresivo, hacer la evaluación completa.',
        'Usarlo para explicar al paciente dónde está en el continuo, sin etiquetar de bipolar al que solo tiene rasgos del punto B.'],
        'phelpsbi')
    _bkpanel(it, 604, t2, 1143, t3, 'Lectura del atlas', NAVY, [
        'Es opinión de experto (E6), como la de Ghaemi. La validación de 2015 se cita a través del libro y no se ha cotejado con el '
        'artículo original. Los puntos A a E son un esquema didáctico, no una escala validada.',
        'Concuerda con el continuo de Angst (L16) y con los marcadores de bipolaridad del episodio depresivo de este capítulo.'],
        'phelpsbi')
    return it


def phelpsrx(n, part):
    """L17 (Phelps, 2016), caps. 7, 8, 10 y 12, leídos en el original."""
    from layout31 import new_page
    from pages41 import subtitle
    it = new_page('Tratar el espectro medio según Phelps (2016)', 'PARTE %s  ·  TRATAMIENTO · OPINIÓN DE EXPERTO' % part,
                  'E (experto) · L17 (2016), caps. 7, 8, 10 y 12 | E · P417 (2013) | I · extrapolación desde el bipolar I y II y '
                  'desde la depresión unipolar', n)
    subtitle(it, 'Phelps ordena las opciones para quien no tiene manías: primero lo que no expone al viraje ni al aumento de peso.')
    t0, t1, t2, t3 = 132, 372, 386, 566
    _bkpanel(it, 48, t0, 590, t1, 'Lamotrigina, primera opción (cap. 7)', TEAL, [
        'Tiene efecto antidepresivo, que es lo prioritario en este tramo; no protege de la manía, que estos pacientes por '
        'definición no necesitan. A su favor: neutra en peso, pocos efectos adversos y riesgo de exantema concentrado en las '
        'seis a ocho primeras semanas.',
        'Reconoce el debate: varios análisis no hallaron eficacia en la depresión bipolar y otro metaanálisis concluyó lo '
        'contrario. Declara honorarios de los fabricantes de lamotrigina y quetiapina durante unos cinco años, hasta 2009.'], 'phelpsrx', size=12, lead=16.5)
    _bkpanel(it, 604, t0, 1143, t1, 'Litio a dosis bajas (cap. 8)', PURPLE, [
        'Sin manías no hace falta el efecto antimaníaco: litemias de 0,7 mEq/L o menos, con 150–300 mg frente a los 900–1.200 '
        'mg de la dosis plena. Lo llama «otro fármaco», con pocos efectos adversos; uno de cada diez no lo tolera ni así.',
        'Apoyo citado: en la depresión unipolar resistente, el litio añadido mejoró al 45 % frente al 18 % con placebo (metaanálisis '
        'de Bschor, 2003, según L17). Es una extrapolación desde otra población.'], 'phelpsrx', size=12, lead=16.5)
    _bkpanel(it, 48, t2, 590, t3, 'Tiroides (cap. 10)', OCHRE, [
        'En el bipolar, la experiencia acumulada favorece la T4; en el unipolar, la T3. En una mujer con TSH de 3,0 o más, '
        'propone probar la T4 antes del litio, porque es probable que acabe necesitándola. Diana: una TSH «mediana», en torno a '
        '1,5 en adultos jóvenes y a 2,0 en mayores.'], 'phelpsrx', size=12, lead=16.5)
    _bkpanel(it, 604, t2, 1143, t3, 'Antidepresivos: cuatro controversias (cap. 12)', RED, [
        'Si funcionan, cuánto viran, si desestabilizan (ciclación, mixtos, suicidalidad) y si retirarlos tras la mejoría. La ISBD '
        'desaconseja casi siempre su uso en el bipolar I y exime al II (P417, 2013). Para Phelps, al menos cinco de nueve '
        'alternativas son mejor punto de partida en el espectro medio.'], 'phelpsrx', size=12, lead=16.5)
    _bkpanel(it, 48, 580, 1143, 690, 'Contraste con el atlas', NAVY, [
        'Casi no hay ensayos en el espectro medio. '
        'En depresión bipolar, ninguno de los cinco ensayos de lamotrigina superó al placebo en el objetivo primario (D04), y en '
        '2019 Ghaemi retiró su preferencia por ella (L03).'], 'phelpsrx', size=12, lead=16.5)
    return it


for _f in (wpadep, phelpsbi, phelpsrx):
    _f.nofix = True
PLACE += [('2', 'wpa1', wpadep), ('5', 'scales', phelpsbi), ('11', 'moodstab', phelpsrx)]


def lithprax(n, part):
    """Lote 52: P732 (IGSLi, 2019) y P733 (Kessing, 2024), leídos en el texto completo de PMC."""
    from layout31 import new_page
    from pages41 import subtitle
    it = new_page('El litio en la práctica: IGSLi (2019) y Kessing (2024)', 'PARTE %s  ·  MONOGRAFÍA · LITIO' % part,
                  'H · P732 (2019), consenso de expertos | H · P733 (2024), revisión narrativa | '
                  'I · contraste con las láminas del litio', n)
    subtitle(it, 'Dos textos de autores partidarios del litio: cómo dosificarlo, vigilarlo y retirarlo, y por qué se receta poco.')
    t0, t1, t2, t3 = 132, 352, 366, 566
    _bkpanel(it, 48, t0, 590, t1, 'Cómo se dosifica (IGSLi, 2019)', TEAL, [
        'Se dosifica por litemia, no por miligramos: valle a las 10–14 h de la última toma (óptimo, 12 h) y 5–7 días '
        'después de cada cambio. En mantenimiento, entre 0,50–0,60 y 0,80–1,00 mEq/L; la tabla para pacientes da '
        '0,50–0,80, y 0,4–0,6 por encima de los 60 años. Índice terapéutico de unos 3; los picos del día son 2–3 veces el valle.',
        'Dosis única tras la cena en jóvenes sanos; no doblar la olvidada. Con fiebre de más de 38 °C, deshidratación '
        'o diarrea, reducir a la mitad o parar unos días; suspender 48–72 h antes de una anestesia general.'],
        'lithprax', size=11.6, lead=15.6)
    _bkpanel(it, 604, t0, 1143, t1, 'Qué se vigila (IGSLi, 2019)', PURPLE, [
        'Antes de empezar y una o dos veces al año: creatinina y urea, sodio, potasio y calcio, hormonas tiroideas y '
        'paratiroideas, y ECG. Litemia a la semana, mensual el primer trimestre y después cada 3–6 meses.',
        'Riñón: al menos una creatinina elevada en el 30 % de quienes llevaban 15 años o más con litio y tenían 55 o más '
        '(Tondo, 2017, citado en P732), un efecto que se solapa con el declive por la edad. Contraindicado tras un infarto '
        'agudo, en el fracaso renal agudo y en el síndrome de Brugada.'],
        'lithprax', size=11.6, lead=15.6)
    _bkpanel(it, 48, t2, 590, t3, 'Retirarlo despacio (IGSLi, 2019)', RED, [
        'La retirada rápida (menos de 15 días) o brusca adelanta y agrava las recaídas; el riesgo es máximo en los 6–12 '
        'meses siguientes. Pauta: bajar un 20–25 % cada dos semanas o más.',
        'Datos citados en P732: en 360 pacientes, los actos suicidas fueron 6,4 veces menos frecuentes con litio y se '
        'multiplicaron por 20 en los meses tras dejarlo (Tondo, 1998). En el único ensayo con la conducta suicida como '
        'objetivo hubo 0 frente a 3 suicidios con placebo (p = 0,049) y 7 frente a 10 tentativas (Lauterbach, 2008).'],
        'lithprax', size=11.6, lead=15.6)
    _bkpanel(it, 604, t2, 1143, t3, 'Por qué se receta poco (Kessing, 2024)', OCHRE, [
        'El uso ha caído a un 35 % o menos de los pacientes; en el TB I de EE. UU., de más del 30 % a menos del 15 % '
        'entre 1997 y 2016. Con atención especializada sube: 59,9 % frente a 32,4 % en un ensayo pragmático de Copenhague '
        '(2013), 70,6 % en una encuesta neerlandesa hecha sobre todo en centros especializados y del 35 % al 70 % en los '
        'equipos FACT-Bipolar (datos preliminares).',
        'Creatinina cada 3–6 meses y litemia de 0,6–0,8 mmol/L; parte del daño renal y del hipotiroidismo atribuidos '
        'al litio sería sesgo de vigilancia. Lo propone como única primera línea en mantenimiento.'],
        'lithprax', size=11.6, lead=15.6)
    _bkpanel(it, 48, 580, 1143, 690, 'Lectura del atlas', NAVY, [
        'Son opinión de expertos (E6) y no añaden ensayos. Discrepan en la diana: 0,5–1,0 mEq/L para el IGSLi y 0,6–0,8 '
        'para Kessing. Kessing señala que los ensayos de mantenimiento de la quetiapina están enriquecidos, como recoge '
        'la síntesis (p. %d). El efecto antisuicida tiene su nivel propio en P100 y P101 (pp. %d y %d).' % (_pg('chap14synth'), _pg('lisuic17') - 1, _pg('limort'))],
        'lithprax', size=11.6, lead=15.6)
    return it


lithprax.nofix = True
PLACE += [('14', 'lithfile', lithprax)]


# ================================================================== lote 53 · Ghaemi: guía diagnóstica ISBD (P264, 2008) y DIGFAST (P202, 2000)
def isbddx(n, part):
    """P264 (ISBD, 2008), tabla 1 y parte II, y P202 (2000), «Mania: DIGFAST», leídos en el original."""
    from layout31 import new_page
    from pages41 import subtitle
    it = new_page('La guía diagnóstica de la ISBD (2008)', 'PARTE %s  ·  EVALUACIÓN · CONSENSO FECHADO' % part,
                  'E6 · P264 (2008), grupo de trabajo de la ISBD, tabla 1 y parte II | E6 · P202 (2000) | I · contraste con el DSM-5 '
                  '(2013)', n)
    subtitle(it, 'Ocho subgrupos de expertos puntuaron cuánto informa cada validador clásico sobre cada subtipo y propusieron '
                 'definiciones para el DSM-V y la CIE-11.')
    t0, t1 = 132, 404
    panel(it, 48, t0, 1143, t1, 'Cuánto informa cada validador (P264, tabla 1)', accent=TEAL)
    rows = [('Fenomenología', '++++', '++', '+', '++++', '++', '+++', '++++'),
            ('Curso', '+/−', '+++', '++++', '++', '++', '++', '+++'),
            ('Genética', '+', '+++', '+/−', '++', '+', '++', '+++'),
            ('Respuesta al tratamiento', '++', '++', '++', '+', '++', '+', '+/−'),
            ('Neurobiología', '++', '+/−', '+/−', '+', '+/−', '+/−', '++'),
            ('Consenso', 'Incluir lo irritable y disfórico', 'Rasgos más frecuentes que en la unipolar',
             'Importa para el pronóstico', 'Morbilidad depresiva grave', 'Merece investigarse', 'El fenotipo eufórico se parece al adulto',
             'No es una entidad aparte'),
            ('Disenso', 'Ninguno', 'Valor para el tratamiento', 'Papel de los antidepresivos', 'Valor para el tratamiento',
             'Validez del modelo ampliado', 'Validez del fenotipo irritable', 'Continuo psicótico o comorbilidad')]
    y = _tab(it, 66, t0 + 48, (150, 129, 129, 129, 129, 129, 129, 129),
             ('Validador', 'Manía', 'Depresión bipolar', 'Ciclación rápida', 'Tipo II', 'Espectro bipolar', 'Pediátrico',
              'Esquizoafectivo'), rows, size=10.2, lead=12.8, hsize=10.2, pad=5.0, where='isbddx', ymax=t1 - 30)
    y = para(it, 66, y + 6, '++++, muy informativo; +++, moderadamente; ++, ligeramente; +, apenas; +/−, dudoso o sin datos. El '
             'subgrupo de estados mixtos no publicó informe.', 1050, size=8.8, lead=11.4, color=GRAY)
    if y > t1 - 4:
        L.WARN.append('isbddx: tabla hasta %.0f' % y)
    t2, t3 = 418, 690
    _bkpanel(it, 48, t2, 410, t3, 'Qué propusieron cambiar', OCHRE, [
        'Hipomanía de al menos 2 días, con ánimo elevado, irritable o deprimido y síntomas depresivos leves admitidos '
        '(«hipomanía mixta»); manía con su vertiente irritable o disfórica. Especificador de polaridad predominante, '
        'hipomaníaca o depresiva, en el tipo II.',
        'Ciclación rápida: 4 episodios en 12 meses, en torno al 20 % de los bipolares. Esquizoafectivo: suprimir la categoría y '
        'sustituirla por especificadores. Bipolar no especificado: incluir el espectro, con la lista de signos presentes.'],
        'isbddx', size=10.6, lead=14.2)
    _bkpanel(it, 424, t2, 786, t3, 'Rasgos que orientan a bipolar', PURPLE, [
        'En la depresión, sin ser patognomónicos: hipersomnia o hiperfagia, enlentecimiento marcado, psicosis, labilidad, '
        'inicio antes de los 20 años, más de 5 episodios, episodios de menos de 3 meses, ciclación rápida e historia familiar.',
        'El espectro bipolar suma a esos rasgos la hipomanía inducida por antidepresivos y el inicio posparto. Es el enfoque '
        'probabilístico del subgrupo de Mitchell (P63).'],
        'isbddx', size=10.6, lead=14.2)
    _bkpanel(it, 800, t2, 1143, t3, 'DIGFAST y lectura del atlas', NAVY, [
        'Ghaemi (2000) propuso la regla mnemotécnica DIGFAST para preguntar por la manía: distraibilidad, insomnio sin cansancio, '
        'grandiosidad, fuga de ideas, actividad, habla acelerada e imprudencia. En su serie ambulatoria de 1998, citada en '
        'P202, los pacientes pasaban deprimidos el 50 % de su vida y con síntomas maníacos el 11 %.',
        'El DSM-5 mantuvo la hipomanía de 4 días y el trastorno esquizoafectivo, y llevó la hipomanía de 2–3 días a «otro '
        'especificado»; adoptó el especificador mixto, no el de polaridad. Es un consenso (E6).'],
        'isbddx', size=10.6, lead=14.2)
    return it


isbddx.nofix = True
PLACE += [('5', 'bp1bp2', isbddx)]
