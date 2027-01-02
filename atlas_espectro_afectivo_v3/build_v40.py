"""Atlas clínico-geométrico del espectro afectivo — v4.0, esqueleto de la fase 1: el contenido de la v3.15.1 reordenado en dieciséis
capítulos (plan de consolidación, secciones 0 y 3). Sin fusiones; los pliegos de asenapina pasan al capítulo 14 de monografías.

v3.15: v3.14 + siete láminas de los artículos añadidos a la
carpeta «Bipolaridad y otras güías» el 28 y el 29-nov-2026: polaridad predominante, mixtos graves, funcionamiento y residuo,
patología dual, marcadores, guía BAP 2016 y consenso sobre el litio).

Uso:  python3 -I build_v40.py ATLAS_..._v3_11.pdf ATLAS_..._v4_1.pdf

Igual que build_v314, con pages44 (láminas nuevas, numeración de la v3.11) y refs44 (P287–P308).
"""
import re
import sys
import os

import pypdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v3 as b
import layout31 as L
from replay import parse_pdf, register_fonts, draw_page, W, H
from layout31 import new_page, text, rect_top, line_top, sw, note
import build_v310 as B
import reorder_v311 as R
import pages45 as P45
import pages47 as P41   # v3.16: pages45 + dos láminas del cap. 4 de Goodwin y Jamison
import pages46 as P46
import pages48 as P48   # láminas nativas de la v4.0 (solo existen en esta serie)
import pages49 as P49   # mapa de evidencia por fase (Fountoulakis 2015)
import pages50 as P50   # modelo de círculos y perfil de receptores (Fountoulakis 2012, 2015)
import pages51 as P51   # lote 6: cognición, ciclación rápida, temperamento y comorbilidad (Fountoulakis 2015)
import pages52 as P52   # lote 7: estadificación (Fountoulakis 2015, cap. 15)
import pages53 as P53   # lote 8: Goodwin y Jamison (L13) en caps. 1, 2, 4, 5, 10 y 13
import pages54 as P54   # lote 9: Goodwin y Jamison (L13) en caps. 2, 6, 8, 9, 10, 11 y 13
import pages55 as P55   # lote 10: Fountoulakis (L14) en caps. 1, 2, 5, 6, 11 y 14
import pages56 as P56   # lote 11: monografía del litio (cap. 14)
import pages57 as P57   # lote 12: monografía de la lamotrigina (cap. 14)
import pages58 as P58   # lote 13: monografía de la quetiapina (cap. 14)
import pages59 as P59   # lote 14: monografía de la oxcarbazepina (cap. 14)
import pages60 as P60   # lote 15: monografía de la ziprasidona (cap. 14)
import pages61 as P61   # lote 16: monografía de la clozapina (cap. 14)
import pages62 as P62   # lote 17: monografía del brexpiprazol (cap. 14)
import pages63 as P63   # lote 18: los ISRS por separado (cap. 14)
import pages64 as P64   # lote 19: monografía del bupropión (cap. 14)
import pages65 as P65   # lote 20: monografía de la clonidina (cap. 14)
import pages66 as P66   # lote 21: límite, identidad y TOC (caps. 1 y 5)
import pages67 as P67   # lote 22: artículos del 2-dic
import pages68 as P68   # lote 23: pendientes del lote 21 y catálogo
import pages69 as P69   # lote 24: guías, redes y task forces (iCloud)
import pages70 as P70   # lote 24b: libro WPA 2002
import pages71 as P71   # lote 25: cognición, ISBD, metabolismo, litio y ritmo, cariprazina
import pages72 as P72   # lote 26: tamoxifeno y endoxifeno
import pages73 as P73   # lote 27: pramipexol
import pages74 as P74   # lote 28: hormona tiroidea
import pages75 as P75   # lote 29: combinaciones frecuentes
import pages76 as P76   # lote 30: densificación de láminas replayadas
import pages77 as P77   # lote 54: monografía del valproato
import pages78 as P78   # lote 55: monografía de la carbamazepina
import pages79 as P79   # lote 56: monografía de la olanzapina y la OFC
import pages81 as P81   # lote 59: monografía de la lurasidona
import pages82 as P82   # lote 60: monografía del aripiprazol
import pages83 as P83   # lote 61: monografía de la risperidona
import pages84 as P84   # lote 62: monografía de la venlafaxina
import pages85 as P85   # lote 63: neuroprogresión e hipótesis dopaminérgica
import pages86 as P86   # lote 64: mapa de metro de las guías
import pages87 as P87   # lote 65: termómetro de discrepancia
import pages88 as P88   # lote 66: tiras de lectura del cap. 15
import pages89 as P89   # lote 67: tiras de lectura de los cursos 01–18 y 27
import pages90 as P90   # lote 68: debate del bipolar II y CRDC-BP
import pages91 as P91   # lote 69: RMS y regla de tres
import pages92 as P92   # lote 70: PGC 2018, cronoterapia ISBD, litio 2022
import pages93 as P93   # lote 71: mecanismos según Kato 2022
import pages94 as P94   # lote 72: addendum del inventario (P857–P869)
import pages97 as P97   # lote 74: TEC, esketamina, cariprazina y lumateperona (P870–P891)
import pages99 as P99   # mundo vivido del espectro (P909–P922, L18–L25)
import pages98 as P98   # lote 79: ritmos sociales, NICE, viraje 2026, dextrometorfano (P897–P908)
import pages103 as P103   # v4.24: compromisos pendientes del plan (receptorama y discurso, cariprazina, termómetros, árbol)
import pages104 as P104   # v4.25: discurso por ediciones en las diecisiete monografías restantes del cap. 14
import pages105 as P105   # v4.26: nosología del espectro con fuentes originales (P926–P932)
import pages106 as P106   # v4.28: historia, objeciones, II½ y estructura de la manía (P933–P940, L28)
import pages107 as P107   # v4.29: subumbral, vida diaria, contrapolaridad, temperamento y modelo biaxial (P941–P949)
import pages108 as P108   # v4.30: criterios DSM y CIE (P950–P955)
import pages109 as P109   # v4.31: criterios DSM y CIE, lote 2 (P956–P960)
import pages110 as P110   # v4.32: criterios DSM y CIE, lote 3 (P961–P964)
import pages111 as P111   # v4.33: TB I frente a TB II, lote 1 (P965–P968)
import pages112 as P112   # v4.34: TB I frente a TB II, lote 2 (P969–P971)
import pages113 as P113   # v4.35: depresión atípica, diagnóstico erróneo y estados mixtos (P972–P974)
import pages114 as P114   # v4.36: ciclotimia (P975–P977)
import pages115 as P115   # v4.37: unipolar y bipolar, cribado (P978–P980)
import pages116 as P116   # v4.38: estabilidad diagnóstica y fronteras (P981–P984)
import pages117 as P117   # v4.39: estructura factorial de la manía (P985–P989)
import pages118 as P118   # v4.40: Kraepelin y sus críticos; manía infantil y DMDD (P953)
import pages119 as P119   # v4.41: manía unipolar (P990–P993)
import pages120 as P120   # v4.42: manía delirante y catatonía (P994–P999)
import pages121 as P121   # v4.43: psicosis en la manía (P1000–P1006)
import pages122 as P122   # v4.44: fenomenología e historia de la manía (P1007–P1010)
import pages123 as P123   # v4.45: escalas de manía e hipomanía (P1011–P1018)
import pages124 as P124   # v4.46: curso y pronóstico de la manía (P1019–P1025)
import pages125 as P125   # v4.47: manía en niños y adolescentes (P1026–P1028)
import pages126 as P126   # v4.48: correlatos de la manía (P1029–P1036)
import pages127 as P127   # v4.49: manía inducida (P1037–P1039)
import pages128 as P128   # v4.50: depresión bipolar, diferencial clínico (P1040–P1045)
import pages129 as P129   # v4.51: depresión bipolar, diferencial práctico (P1046–P1052)
import pages130 as P130   # v4.52: depresión bipolar, subtipos y estabilidad (P1053–P1058)
import pages131 as P131   # v4.53: depresión atípica (P1059–P1062)
import pages132 as P132   # v4.54: depresión mixta I (P1063–P1067)
import pages133 as P133   # v4.55: depresión mixta II (P1068–P1070)
import pages134 as P134   # v4.56: continuidad unipolar-bipolar (P1071–P1076)
import pages135 as P135   # v4.57: melancolía (P1077)
import pages136 as P136   # v4.58: conversión y depresión juvenil (P1078–P1083)
import pages137 as P137   # v4.59: temperamento, rasgos e insight (P1084–P1089)
import pages138 as P138   # v4.60: estacionalidad y calidad de vida (P1090–P1092)
import pages139 as P139   # v4.61: biología comparada (P1093–P1097)
import pages140 as P140   # v4.62: polaridad predominante (P1098–P1102)
import pages141 as P141   # v4.63: secuencias del ciclo (P1103–P1107)
import pages142 as P142   # v4.64: historia natural (P1108–P1114)
import pages143 as P143   # v4.65: polaridad y forma de inicio (P1115–P1118)
import pages144 as P144   # v4.66: edad de inicio (P1119–P1124)
import pages145 as P145   # v4.67: pródromo (P1125–P1130)
import pages146 as P146   # v4.68: viraje, Bunney (P1131–P1133)
import pages147 as P147   # v4.69: viraje, neurobiología y predictores (P1134–P1137)
import pages148 as P148   # v4.70: ciclación rápida (P1138–P1145)
import pages149 as P149   # v4.71: recurrencia, recaída y cronicidad (P1146–P1150)
import pages150 as P150   # v4.72: estacionalidad (P1151–P1155)
import pages151 as P151   # v4.73: instrumentos y cohortes (P1156–P1163)
import pages152 as P152   # v4.74: estadiaje (P1164–P1169)
import pages153 as P153   # v4.75: trayectoria temprana (P1170–P1173)
import pages154 as P154   # v4.76: predicción del inicio (P1174–P1181)
import pages155 as P155   # v4.77: cognición, magnitud y perfil (P1182–P1187)
import pages156 as P156   # v4.78: cognición por fase, psicosis y continuo con la esquizofrenia (P1188–P1192)
import pages157 as P157   # v4.79: cognición subjetiva, reserva cognitiva y neurodegeneración (P1193–P1199)
import pages158 as P158   # v4.80: cognición afectiva y social (P1200–P1206)
import pages174 as P174   # v4.95: fármacos y cognición (P1207–P1211)
import pages175 as P175   # v4.96: tratar la cognición (P1212–P1217)
import pages176 as P176   # v4.97: función, discapacidad e introspección (P1218–P1226)
import pages177 as P177   # v4.98: genética clásica, adopción, heredabilidad y loci (P1227–P1237, L29)
import pages178 as P178   # v4.99: gemelos, espectro, ligamiento, solapamiento y variantes raras (P1238–P1245)
import pages179 as P179   # v5.00: GWAS, dimensiones, ancestría y función de los genes de riesgo (P1246–P1254)
import pages180 as P180   # v5.01: pleiotropía, replicación, vías, ANK3 y genes candidatos clásicos (P1255–P1268)
import pages181 as P181   # v5.02: subtipos clínicos y carga poligénica (P1269–P1277)
import pages182 as P182   # v5.03: psicosis, curso, TDAH y TOC en la genética del TB (P1278–P1285)
import pages183 as P183   # v5.04: farmacogenética de la respuesta al litio (P1286–P1298)
import pages184 as P184   # v5.05: neuroprogresión del TB (P1299–P1316)
import pages185 as P185   # v5.06: estadio, cognición a largo plazo y debate (P1317–P1336)
import pages186 as P186   # v5.07: redes por dosis de 2026 y depresión resistente (P1337–P1345)
import pages187 as P187   # v5.08: metabolismo en red e inyectables (P1346–P1352)
import pages188 as P188   # v5.09: litio en 2026 (P1353–P1358)
import pages189 as P189   # v5.10: guías de 2022 a 2025 (P1359–P1363)
import pages190 as P190   # v5.11: psicoeducación y adherencia; nutracéuticos (P1364–P1367)
import pages191 as P191   # v5.15: diagnóstico juvenil en la práctica y PDM-3 (P1377–P1381, L30)
import pages192 as P192   # v5.16: fuera de indicación en el TB y antiinflamatorios añadidos (P1382–P1400, N79)
import pages194 as P194   # v5.20: paneles al pie de veinte láminas (P1416–P1437, L31)
import pages195 as P195   # v5.21: familias y formación del concepto kraepeliniano (P1438–P1441)
import pages196 as P196   # v5.26: paneles al pie (P1447–P1489, L32–L35)
import pages193 as P193   # v5.18: historia de la melancolía, la manía y la locura maníaco-depresiva (P1401–P1413)
import pages159 as P159   # v4.81: rediseño de las láminas con OR o HR (figura según el dato)
import pages160 as P160   # v4.82: rediseño, OR/HR en ficha o tarjetas (I)
import pages161 as P161   # v4.83: rediseño, OR/HR en ficha o tarjetas (II)
import pages162 as P162   # v4.84: rediseño, OR/HR en ficha o tarjetas (III)
import pages163 as P163   # v4.85: rediseño (IV): clasificaciones, melancolía, estructura de la manía
import pages164 as P164   # v4.86: rediseño (V): historia del concepto, espectro bipolar, cribado, temperamentos
import pages165 as P165   # v4.87: rediseño (VI): tipos bipolares, polaridad, personalidad
import pages166 as P166   # v4.88: rediseño (VII): manía delirante y catatónica, modelos del espectro, estados mixtos
import pages167 as P167   # v4.89: rediseño (VIII): depresión mixta, escalas de cribado y de manía, pistas de bipolaridad
import pages168 as P168   # v4.90: rediseño (IX): diferencial de la depresión bipolar, estabilidad del diagnóstico, curso longitudinal
import pages169 as P169   # v4.91: rediseño (X): polimorfismo del curso, medición longitudinal y edad de inicio
import pages170 as P170   # v4.92: rediseño (XI): polaridad, estacionalidad, ciclación rápida y polaridad de la recaída
import pages171 as P171   # v4.93: rediseño (XII): viraje a la manía, síntomas residuales, cognición y fenotipos juveniles
import pages172 as P172   # v4.94: rediseño (XIII): manía juvenil y su medida, pródromos, depresión juvenil y estadios
P159.aplicar([P105, P106, P107, P108, P109, P110, P111, P112, P113, P114, P115, P116, P117, P118, P119, P120, P121, P122, P123, P124, P125, P126, P127, P128, P129, P130, P131, P132, P133, P134, P135, P136, P137, P138, P139, P140, P141, P142, P143, P144, P145, P146, P147, P148, P149, P150, P151, P152])
import pages102 as P102   # v4.5: correcciones de la revisión del cap. 1 sobre el texto compuesto
import pages101 as P101   # v4.3: cartas vitales de todos los cursos (sustitución in situ y variantes con fases mixtas)
import pages95 as P95
import indices as IDX   # v5.17: índices y rutas de lectura tras la bibliografía
import pages96 as P96   # lote 73: glosario y portada clara   # lote 73: síntesis ampliada lámina a lámina
import pages80 as P80   # lote 58: monográfico JAD 2005 de Akiskal
from refs41 import REFS41
from refs42 import REFS42
from refs43 import REFS43
from refs44 import REFS44
from refs45 import REFS45
from refs47 import REFS47
from refs49 import REFS49
from refs56 import REFS56
from refs57 import REFS57
from refs58 import REFS58
from refs59 import REFS59
from refs60 import REFS60
from refs61 import REFS61
from refs62 import REFS62
from refs63 import REFS63
from refs64 import REFS64
from refs65 import REFS65
from refs66 import REFS66
from refs67 import REFS67
from refs68 import REFS68
from refs69 import REFS69
from refs70 import REFS70
from refs72 import REFS72
from refs73 import REFS73
from refs74 import REFS74
from refs75 import REFS75
from refs76 import REFS76
from refs77 import REFS77
from refs78 import REFS78
from refs79 import REFS79
from refs80 import REFS80
from refs81 import REFS81
from refs82 import REFS82
from refs83 import REFS83
from refs84 import REFS84
from refs85 import REFS85
from refs86 import REFS86
from refs87 import REFS87
from refs88 import REFS88
from refs89 import REFS89
from refs90 import REFS90
from refs91 import REFS91
from refs92 import REFS92
from refs93 import REFS93
from refs94 import REFS94
from refs95 import REFS95   # v4.5: revisión del cap. 1 (P923)
from refs96 import REFS96   # v4.24: P925, N78, L26, L27
from refs97 import REFS97   # v4.26: P926–P932
from refs98 import REFS98   # v4.28: P933–P940, L28
from refs99 import REFS99   # v4.29: P941–P949
from refs100 import REFS100   # v4.30: P950–P955
from refs101 import REFS101   # v4.31: P956–P960
from refs102 import REFS102   # v4.32: P961–P964
from refs103 import REFS103   # v4.33: P965–P968
from refs104 import REFS104   # v4.34: P969–P971
from refs105 import REFS105   # v4.35: P972–P974
from refs106 import REFS106   # v4.36: P975–P977
from refs107 import REFS107   # v4.37: P978–P980
from refs108 import REFS108   # v4.38: P981–P984
from refs109 import REFS109   # v4.39: P985–P989
from refs110 import REFS110   # v4.41: P990–P993
from refs111 import REFS111   # v4.42: P994–P999
from refs112 import REFS112   # v4.43: P1000–P1006
from refs113 import REFS113   # v4.44: P1007–P1010
from refs114 import REFS114   # v4.45: P1011–P1018
from refs115 import REFS115   # v4.46: P1019–P1025
from refs116 import REFS116   # v4.47: P1026–P1028
from refs117 import REFS117   # v4.48: P1029–P1036
from refs118 import REFS118   # v4.49: P1037–P1039
from refs119 import REFS119   # v4.50: P1040–P1045
from refs120 import REFS120   # v4.51: P1046–P1052
from refs121 import REFS121   # v4.52: P1053–P1058
from refs122 import REFS122   # v4.53: P1059–P1062
from refs123 import REFS123   # v4.54: P1063–P1067
from refs124 import REFS124   # v4.55: P1068–P1070
from refs125 import REFS125   # v4.56: P1071–P1076
from refs126 import REFS126   # v4.57: P1077
from refs127 import REFS127   # v4.58: P1078–P1083
from refs128 import REFS128   # v4.59: P1084–P1089
from refs129 import REFS129   # v4.60: P1090–P1092
from refs130 import REFS130   # v4.61: P1093–P1097
from refs131 import REFS131   # v4.62: P1098–P1102
from refs132 import REFS132   # v4.63: P1103–P1107
from refs133 import REFS133   # v4.64: P1108–P1114
from refs134 import REFS134   # v4.65: P1115–P1118
from refs135 import REFS135   # v4.66: P1119–P1124
from refs136 import REFS136   # v4.67: P1125–P1130
from refs137 import REFS137   # v4.68: P1131–P1133
from refs138 import REFS138   # v4.69: P1134–P1137
from refs139 import REFS139   # v4.70: P1138–P1145
from refs140 import REFS140   # v4.71: P1146–P1150
from refs141 import REFS141   # v4.72: P1151–P1155
from refs142 import REFS142   # v4.73: P1156–P1163
from refs143 import REFS143   # v4.74: P1164–P1169
from refs144 import REFS144   # v4.75: P1170–P1173
from refs145 import REFS145   # v4.76: P1174–P1181
from refs146 import REFS146   # v4.77: P1182–P1187
from refs147 import REFS147   # v4.78: P1188–P1192
from refs148 import REFS148   # v4.79: P1193–P1199
from refs149 import REFS149   # v4.80: P1200–P1206
from refs150 import REFS150   # v4.95: P1207–P1211
from refs151 import REFS151   # v4.96: P1212–P1217
from refs152 import REFS152   # v4.97: P1218–P1226
from refs153 import REFS153   # v4.98: P1227–P1237, L29
from refs154 import REFS154   # v4.99: P1238–P1245
from refs155 import REFS155   # v5.00: P1246–P1254
from refs156 import REFS156   # v5.01: P1255–P1268
from refs157 import REFS157   # v5.02: P1269–P1277
from refs158 import REFS158   # v5.03: P1278–P1285
from refs159 import REFS159   # v5.04: P1286–P1298
from refs160 import REFS160   # v5.05: P1299–P1316
from refs161 import REFS161   # v5.06: P1317–P1336
from refs162 import REFS162   # v5.07: P1337–P1345
from refs163 import REFS163   # v5.08: P1346–P1352
from refs164 import REFS164   # v5.09: P1353–P1358
from refs165 import REFS165   # v5.10: P1359–P1363
from refs166 import REFS166   # v5.11: P1364–P1367
from refs167 import REFS167   # v5.12: P1368–P1371
from refs168 import REFS168   # v5.13: P1372–P1375
from refs169 import REFS169   # v5.14: P1376
from refs170 import REFS170   # v5.15: P1377–P1381, L30
from refs171 import REFS171   # v5.16: P1382–P1400, N79
from refs173 import REFS173   # v5.20: P1416–P1437 y L31
from refs174 import REFS174   # v5.21 y v5.24: P1438–P1446
from refs175 import REFS175   # v5.26: P1447–P1489 y L32–L35
from refs172 import REFS172   # v5.18 y v5.19: P1401–P1415
import annex313 as AX
AX.VERSION = 'v5.32'
AX.FECHA = '1 enero 2027'
EDICION = 'edición revisada, ampliada y reordenada %s · %s' % (AX.VERSION, AX.FECHA)

FOOT = 'FERNANDO JOSÉ SEGOVIA VERA  ·  MODELO DEL ATLAS  ·  1 ENE 2027'
ROMANS = [p[0] for p in R.PARTS]

# ------------------------------------------------------------------ nueva secuencia
ins = {}
for after, fn in P41.INSERT:
    ins.setdefault(after, []).append(fn)
SEQ = []                                   # ('old', n) | ('new', fn, after)
for o in range(1, 132):
    SEQ.append(('old', o))
    for fn in ins.get(o, []):
        SEQ.append(('new', fn, o))
K = len(P41.INSERT)
# capítulos: (número, título, rótulo breve, páginas v3.15.1 en el orden nuevo)
CH = [
    ('1', 'Gramática, historia y fenomenología', [P46.chap1cover, 4, 5, 6, 7, 18, 19, 20, 21, 22, 23, 24, 26, 27, 25, 28, P46.chap1synth]),
    ('2', 'El espectro bipolar', [P46.chap2cover] + list(range(8, 13)) + [P46.chap2synth]),
    ('3', 'Modelos de la enfermedad', [P46.chap3cover] + list(range(13, 18)) + [P46.chap3synth]),
    ('4', 'Mixticidad', [P46.chap4cover, 29, 30, 32, 31] + list(range(33, 42)) + [P46.chap4synth]),
    ('5', 'Evaluación y diagnóstico diferencial', [P46.chap5cover] + list(range(42, 56)) + [P46.chap5synth]),
    ('6', 'Curso, polaridad y residuo', [P46.chap6cover] + list(range(56, 82)) + [P46.chap6synth]),
    ('7', 'Riesgo y estadificación', [P46.chap7cover] + list(range(82, 85)) + [P46.chap7synth]),
    ('8', 'Moduladores: antidepresivos, sustancias, minorías', [P46.chap8cover] + list(range(85, 99)) + [P46.chap8synth]),
    ('9', 'Poblaciones especiales', [P46.chap9cover] + list(range(99, 105)) + [P46.chap9synth]),
    ('10', 'Biología y marcadores', [P46.chap10cover] + [105, 106, 107, 108, 111, 109, 110, 112] + [P46.chap10synth]),
    ('11', 'Leer la evidencia y las guías', [P46.chap11cover] + list(range(113, 125)) + [P46.chap11synth]),
    ('12', 'Eficacia por fase', [P46.chap12cover, 125] + list(range(128, 136)) + [P46.chap12synth]),
    ('13', 'Exposición y seguridad', [P46.chap13cover] + list(range(136, 149)) + [P46.chap13synth]),
    ('14', 'Monografías farmacológicas', [P46.chap14cover, 126, 127, P46.chap14synth]),
    ('15', 'Cursos farmacológicos', [P46.chap15cover] + list(range(149, 158)) + [P46.chap15synth]),
    ('16', 'Resistencia y suicidio', [P46.chap16cover] + list(range(158, 167)) + [P46.chap16synth]),
    ('Ap.', 'Lecturas, glosario y método', [P46.chapApcover] + list(range(167, 173)) + [P46.chapApsynth]),
]
# --- v3.16: CH está escrito con la numeración de la v3.15.1; se convierte a la secuencia actual (con las láminas de pages47)
def _seq(ins_list):
    d = {}
    for after, fn in ins_list:
        d.setdefault(after, []).append(fn)
    out = []
    for o in range(1, 132):
        out.append(('old', o))
        for fn in d.get(o, []):
            out.append(('new', fn.__name__))
    return out


_S151 = _seq(P45.INSERT)
_S16 = _seq(P41.INSERT)
_POS16 = {k: i + 1 for i, k in enumerate(_S16)}
M151 = {i + 1: _POS16[k] for i, k in enumerate(_S151)}          # página v3.15.1 → página v3.16
_NEWPG = {fn.__name__: _POS16[('new', fn.__name__)] for fn in P41.NEW47}
# cada lámina nueva va en el capítulo de la lámina que la precede en la secuencia v3.16 (encadenadas si hay varias seguidas)
_INS = {}
for _fn in P41.NEW47:
    _pos = _NEWPG[_fn.__name__]
    _INS.setdefault(_pos - 1, []).append(_pos)
CH16 = []
for _num, _ttl, _lst in CH:
    _l = []
    for p in _lst:
        if isinstance(p, int):
            _l.append(M151[p])
            _q = M151[p]
            while _q in _INS:
                for _x in _INS[_q]:
                    _l.append(_x)
                _q = _INS[_q][-1]
        else:
            _l.append(p)
    CH16.append((_num, _ttl, _l))
assert sum(len(c[2]) for c in CH16) == sum(len(c[2]) for c in CH) + len(P41.NEW47)
CH151, CH = CH, CH16
# --- láminas nativas de la v4.0 (pages48): se colocan tras su ancla dentro del capítulo
_byc = {c[0]: c for c in CH}
for _ch, _anchor, _fn in P48.PLACE + P49.PLACE + P50.PLACE + P51.PLACE + P52.PLACE + P53.PLACE + P54.PLACE + P55.PLACE + P56.PLACE + P57.PLACE + P58.PLACE + P59.PLACE + P60.PLACE + P61.PLACE + P62.PLACE + P63.PLACE + P64.PLACE + P65.PLACE + P66.PLACE + P67.PLACE + P68.PLACE + P69.PLACE + P70.PLACE + P71.PLACE + P72.PLACE + P73.PLACE + P74.PLACE + P75.PLACE + P76.PLACE + P77.PLACE + P78.PLACE + P79.PLACE + P80.PLACE + P81.PLACE + P82.PLACE + P83.PLACE + P84.PLACE + P85.PLACE + P86.PLACE + P87.PLACE + P90.PLACE + P91.PLACE + P92.PLACE + P93.PLACE + P94.PLACE + P97.PLACE + P98.PLACE + P99.PLACE + P101.PLACE + P103.PLACE + P104.PLACE + P105.PLACE + P106.PLACE + P107.PLACE + P108.PLACE + P109.PLACE + P110.PLACE + P111.PLACE + P112.PLACE + P113.PLACE + P114.PLACE + P115.PLACE + P116.PLACE + P117.PLACE + P118.PLACE + P119.PLACE + P120.PLACE + P121.PLACE + P122.PLACE + P123.PLACE + P124.PLACE + P125.PLACE + P126.PLACE + P127.PLACE + P128.PLACE + P129.PLACE + P130.PLACE + P131.PLACE + P132.PLACE + P133.PLACE + P134.PLACE + P135.PLACE + P136.PLACE + P137.PLACE + P138.PLACE + P139.PLACE + P140.PLACE + P141.PLACE + P142.PLACE + P143.PLACE + P144.PLACE + P145.PLACE + P146.PLACE + P147.PLACE + P148.PLACE + P149.PLACE + P150.PLACE + P151.PLACE + P152.PLACE + P153.PLACE + P154.PLACE + P155.PLACE + P156.PLACE + P157.PLACE + P158.PLACE + P174.PLACE + P175.PLACE + P176.PLACE + P177.PLACE + P178.PLACE + P179.PLACE + P180.PLACE + P181.PLACE + P182.PLACE + P183.PLACE + P184.PLACE + P185.PLACE + P186.PLACE + P187.PLACE + P188.PLACE + P189.PLACE + P190.PLACE + P191.PLACE + P192.PLACE + P193.PLACE:
    _lst = _byc[_ch][2]
    if isinstance(_anchor, int):
        _a = M151[_anchor]
        _i = _lst.index(_a)
    elif _anchor in _NEWPG:          # lámina de pages47 (entero en la numeración v3.16)
        _i = _lst.index(_NEWPG[_anchor])
    else:
        _hit = [k for k, f in enumerate(_lst) if getattr(f, '__name__', None) == _anchor]
        if not _hit:   # lámina nueva de una versión anterior (pages41–44): entero en la secuencia v3.16
            _hit = [k for k, q in enumerate(_lst) if isinstance(q, int) and SEQ[q - 1][0] == 'new'
                    and SEQ[q - 1][1].__name__ == _anchor]
        _i = _hit[0]
    _lst.insert(_i + 1, _fn)
# --- lote 50: reordenación dentro de capítulos (por identidad de lámina; las demás conservan su lugar)
def _ckey(p):
    if isinstance(p, int):
        e = SEQ[p - 1]
        return ('old', e[1]) if e[0] == 'old' else e[1].__name__
    return p.__name__


REORDER = {
    '8': ['fkadrule', 'switchrates', 'switch26', 'stimman', 'cyp2d6', ('old', 67), ('old', 68), ('old', 69), ('old', 70), 'adcycling', 'adghaemi', 'adthermo', 'trialdur'],
    '12': [('old', 96), ('old', 97), ('old', 98), 'fk_maint', ('old', 99), 'maintain', 'polthermo'],
    '16': [('old', 126), 'lisuic17', 'lithiumsuicide'],   # lote 73: la metarrevisión, tras ensayos y registros
}
for _ch, _want in REORDER.items():
    _lst = _byc[_ch][2]
    _keys = [_ckey(p) for p in _lst]
    assert all(k in _keys for k in _want), (_ch, [k for k in _want if k not in _keys])
    _slots = sorted(_keys.index(k) for k in _want)
    _items = {k: _lst[_keys.index(k)] for k in _want}
    for _s, _k in zip(_slots, _want):
        _lst[_s] = _items[_k]
# --- lote 73: síntesis ampliada (pages95) tras la síntesis de cada capítulo; desplaza los números literales (pages76)
def _solveL(P, S):
    for l in range(1, P + 1):
        if l + sum(1 for a in S if a <= l) == P:
            return l
    raise AssertionError(P)


_S0 = list(P76.SHIFT_AT)
_base = 3
_adds = []
for _c in CH:
    _l = _c[2]
    _isyn = next(i for i, f in enumerate(_l) if getattr(f, '__name__', '').startswith('chap') and f.__name__.endswith('synth'))
    _k = P95.pages_for(len(_l) - 2)
    if _c[0] in ('11',):   # lote 78: una página bastaba; v5.11: con veintisiete láminas hacen falta dos
        _k = 2
    if _c[0] in ('2', '4', '5'):   # v4.28 (cap. 2) y v4.35 (caps. 4 y 5): entradas largas que no caben en una página
        _k = max(_k, 2)
    if _c[0] == '1':   # v4.41: con cuarenta y dos láminas, las entradas del cap. 1 no caben en dos páginas
        _k = max(_k, 3)
    if _c[0] == '2':   # v4.53: con cuarenta y tres láminas, las entradas del cap. 2 no caben en dos páginas
        _k = max(_k, 3)
    _adds.append((_c[0], _isyn, _k, _base + _isyn + 2))   # página actual de la lámina que sigue a la síntesis
    _base += len(_l)
for _num, _isyn, _k, _next in _adds:
    _L = _solveL(_next, _S0)
    P76.SHIFT_AT.extend([_L] * _k)
    _lst = _byc[_num][2]
    for _j in range(_k):
        _lst.insert(_isyn + 1 + _j, P95.make(_num, _j + 1, _k))
# glosario antes de la portada del capítulo 1 (desplaza todo desde la p. 4)
P76.SHIFT_AT.append(_solveL(4, _S0))
_byc['1'][2].insert(0, P96.gloss)
P76.SHIFT_AT.sort()
import os as _os
if _os.environ.get('DUMPCH'):
    for _c in CH:
        if _c[0] in _os.environ['DUMPCH'].split(','):
            print('CH', _c[0], [(p if not isinstance(p, int) else (p, SEQ[p-1][0], SEQ[p-1][1] if SEQ[p-1][0]=='old' else SEQ[p-1][1].__name__)) if isinstance(p, int) else p.__name__ for p in _c[2]])
ORDER40 = [1, 2, 3] + [p for c in CH for p in c[2]]
assert sorted(p for p in ORDER40 if isinstance(p, int)) == list(range(1, len(SEQ) + 1)), 'el orden debe ser una permutación de la v3.15.1'
_old = SEQ
SEQ = []
for k, p in enumerate(ORDER40):
    if isinstance(p, int):
        SEQ.append(_old[p - 1])
    else:   # lámina nueva de la v4.0: toma la parte (para la cabecera provisional) de la lámina vecina
        nb = next(q for q in ORDER40[k + 1:] + ORDER40[:k][::-1] if isinstance(q, int) and q > 3)
        e = _old[nb - 1]
        SEQ.append(('new', p, e[1] if e[0] == 'old' else e[2]))
_POSF = {p: k + 1 for k, p in enumerate(ORDER40) if isinstance(p, int)}
PG151 = {p151: _POSF[m] for p151, m in M151.items()}
POS48 = {p.__name__: k + 1 for k, p in enumerate(ORDER40) if not isinstance(p, int)}
POS48.update({nm: _POSF[pg] for nm, pg in _NEWPG.items()})   # láminas de pages47 por nombre
for _p in ORDER40:   # láminas nuevas de versiones anteriores (pages41–44), también por nombre
    if isinstance(_p, int) and _old[_p - 1][0] == 'new':
        POS48.setdefault(_old[_p - 1][1].__name__, _POSF[_p])
P46.PG = lambda p: POS48[p] if isinstance(p, str) else PG151[p]

# lote 78: captura de portadas y síntesis para el breviario (PDF aparte)
BREV = {}
_o_ideas, _o_items, _o_note = P46._ideas, P46._items, P46.note


def _pp_src(src):
    return P46.pp(*src) if isinstance(src, (tuple, list)) else P46.pp(src)


def _h_ideas(it, x0, x1, ideas, where):
    num = re.search(r'cap\. (\S+) ', where).group(1)
    BREV.setdefault(num, {})['ideas'] = [(t, bd, _pp_src(src)) for t, bd, src in ideas]
    return _o_ideas(it, x0, x1, ideas, where)


def _h_items(it, x0, x1, t, rows, where, size=None, lead=None):
    m = re.match(r'síntesis cap\. (\S+) · (.+)$', where)
    if m:
        BREV.setdefault(m.group(1), {}).setdefault('synth', []).append((m.group(2), [list(r) for r in rows]))
    return _o_items(it, x0, x1, t, rows, where, size=size, lead=lead)


def _h_note(items, x0, t0, x1, title, body, kind='note', t1=None, where=''):
    m = re.match(r'síntesis cap\. (\S+)$', where or '')
    if m:
        BREV.setdefault(m.group(1), {})['note'] = (title, list(body))
    return _o_note(items, x0, t0, x1, title, body, kind=kind, t1=t1, where=where)


P46._ideas, P46._items, P46.note = _h_ideas, _h_items, _h_note
P48.PG = P46.PG
P48.POS = POS48
P49.PG = P46.PG
P49.POS = POS48
P50.PG = P46.PG
P50.POS = POS48
P51.PG = P46.PG
P51.POS = POS48
P52.PG = P46.PG
P52.POS = POS48
P53.PG = P46.PG
P53.POS = POS48
P54.PG = P46.PG
P54.POS = POS48
P55.PG = P46.PG
P55.POS = POS48
P56.PG = P46.PG
P56.POS = POS48
P57.PG = P46.PG
P57.POS = POS48
P58.PG = P46.PG
P58.POS = POS48
P59.PG = P46.PG
P59.POS = POS48
P60.PG = P46.PG
P60.POS = POS48
P61.PG = P46.PG
P61.POS = POS48
P62.PG = P46.PG
P62.POS = POS48
P63.PG = P46.PG
P63.POS = POS48
P64.PG = P46.PG
P64.POS = POS48
P65.PG = P46.PG
P65.POS = POS48
P66.PG = P46.PG
P66.POS = POS48
P67.PG = P46.PG
P67.POS = POS48
P68.PG = P46.PG
P68.POS = POS48
P69.PG = P46.PG
P69.POS = POS48
P70.PG = P46.PG
P70.POS = POS48
P71.PG = P46.PG
P71.POS = POS48
P72.PG = P46.PG
P72.POS = POS48
P73.PG = P46.PG
P73.POS = POS48
P74.PG = P46.PG
P74.POS = POS48
P75.PG = P46.PG
P75.POS = POS48
P77.PG = P46.PG
P77.POS = POS48
P78.PG = P46.PG
P78.POS = POS48
P79.PG = P46.PG
P79.POS = POS48
P81.PG = P46.PG
P81.POS = POS48
P82.PG = P46.PG
P82.POS = POS48
P83.PG = P46.PG
P83.POS = POS48
P84.PG = P46.PG
P84.POS = POS48
P85.PG = P46.PG
P85.POS = POS48
P86.PG = P46.PG
P86.POS = POS48
P87.PG = P46.PG
P87.POS = POS48
P88.PG = P46.PG
P76.ADD_OLD.update(P88.HOOKS)   # lote 66: láminas de curso replayadas
P89.PG = P46.PG
P90.PG = P46.PG
P90.POS = POS48
P91.PG = P46.PG
P91.POS = POS48
P92.PG = P46.PG
P92.POS = POS48
P93.PG = P46.PG
P93.POS = POS48
P94.PG = P46.PG
P94.POS = POS48
P97.PG = P46.PG
P97.POS = POS48
P98.PG = P46.PG
P98.POS = POS48
P99.PG = P46.PG
P99.POS = POS48
P76.ADD_OLD.update(P89.HOOKS)   # lote 67
P101.PG = P46.PG
P101.P100.PG = P46.PG
P76.ADD_OLD.update(P101.SWAP)   # v4.3: cartas vitales en lugar de las láminas de curso replayadas (sustituye los ganchos de P88/P89)
P80.PG = P46.PG
P80.POS = POS48
P103.PG = P46.PG
P103.POS = POS48
P104.PG = P46.PG
P104.POS = POS48
P105.PG = P46.PG
P105.POS = POS48
P106.PG = P46.PG
P106.POS = POS48
P107.PG = P46.PG
P107.POS = POS48
P108.PG = P46.PG
P108.POS = POS48
P109.PG = P46.PG
P109.POS = POS48
P110.PG = P46.PG
P110.POS = POS48
P111.PG = P46.PG
P111.POS = POS48
P112.PG = P46.PG
P112.POS = POS48
P113.PG = P46.PG
P113.POS = POS48
P114.PG = P46.PG
P114.POS = POS48
P115.PG = P46.PG
P115.POS = POS48
P116.PG = P46.PG
P116.POS = POS48
P117.PG = P46.PG
P117.POS = POS48
P118.PG = P46.PG
P118.POS = POS48
P119.PG = P46.PG
P119.POS = POS48
P120.PG = P46.PG
P120.POS = POS48
P121.PG = P46.PG
P121.POS = POS48
P122.PG = P46.PG
P122.POS = POS48
P123.PG = P46.PG
P123.POS = POS48
P124.PG = P46.PG
P124.POS = POS48
P125.PG = P46.PG
P125.POS = POS48
P126.PG = P46.PG
P126.POS = POS48
P127.PG = P46.PG
P127.POS = POS48
P128.PG = P46.PG
P128.POS = POS48
P129.PG = P46.PG
P129.POS = POS48
P130.PG = P46.PG
P130.POS = POS48
P131.PG = P46.PG
P131.POS = POS48
P132.PG = P46.PG
P132.POS = POS48
P133.PG = P46.PG
P133.POS = POS48
P134.PG = P46.PG
P134.POS = POS48
P135.PG = P46.PG
P135.POS = POS48
P136.PG = P46.PG
P136.POS = POS48
P137.PG = P46.PG
P137.POS = POS48
P138.PG = P46.PG
P138.POS = POS48
P139.PG = P46.PG
P139.POS = POS48
P140.PG = P46.PG
P140.POS = POS48
P141.PG = P46.PG
P141.POS = POS48
P142.PG = P46.PG
P142.POS = POS48
P143.PG = P46.PG
P143.POS = POS48
P144.PG = P46.PG
P144.POS = POS48
P145.PG = P46.PG
P145.POS = POS48
P146.PG = P46.PG
P146.POS = POS48
P147.PG = P46.PG
P147.POS = POS48
P148.PG = P46.PG
P148.POS = POS48
P149.PG = P46.PG
P149.POS = POS48
P150.PG = P46.PG
P150.POS = POS48
P151.PG = P46.PG
P151.POS = POS48
P152.PG = P46.PG
P152.POS = POS48
P153.PG = P46.PG
P153.POS = POS48
P154.PG = P46.PG
P154.POS = POS48
P155.PG = P46.PG
P155.POS = POS48
P156.PG = P46.PG
P156.POS = POS48
P157.PG = P46.PG
P157.POS = POS48
P158.PG = P46.PG
P158.POS = POS48
P174.PG = P46.PG
P174.POS = POS48
P175.PG = P46.PG
P175.POS = POS48
P176.PG = P46.PG
P176.POS = POS48
P177.PG = P46.PG
P177.POS = POS48
P178.PG = P46.PG
P178.POS = POS48
P179.PG = P46.PG
P179.POS = POS48
P180.PG = P46.PG
P180.POS = POS48
P181.PG = P46.PG
P181.POS = POS48
P182.PG = P46.PG
P182.POS = POS48
P183.PG = P46.PG
P183.POS = POS48
P184.PG = P46.PG
P184.POS = POS48
P185.PG = P46.PG
P185.POS = POS48
P186.PG = P46.PG
P186.POS = POS48
P187.PG = P46.PG
P187.POS = POS48
P188.PG = P46.PG
P188.POS = POS48
P189.PG = P46.PG
P189.POS = POS48
P190.PG = P46.PG
P190.POS = POS48
P191.PG = P46.PG
P191.POS = POS48
P192.PG = P46.PG
P192.POS = POS48
P193.PG = P46.PG
P193.POS = POS48
INV151 = {v: k for k, v in PG151.items()}
K = len(SEQ) - 131
CHR, CHAP_OF = {}, {}
_n = 4
for c in CH:
    CHR[c[0]] = (_n, _n + len(c[2]) - 1)
    for k in range(len(c[2])):
        CHAP_OF[_n + k] = c[0]
    _n += len(c[2])
CHR['1'] = (CHR['1'][0] + 1, CHR['1'][1])   # lote 73: la p. 4 es el glosario, previo al capítulo 1
# partes v3.15 → capítulos, para las menciones en el texto («parte VII» → «cap. 8»)
PART2CH = {'I': ['1', '2', '3'], 'II': ['1'], 'III': ['4'], 'IV': ['5'], 'V': ['6'], 'VI': ['7'], 'VII': ['8'], 'VIII': ['9'],
           'IX': ['10'], 'X': ['11'], 'XI': ['12'], 'XII': ['13'], 'XIII': ['15'], 'XIV': ['16'], 'XV': ['Ap.']}
PARTE_RE = re.compile(r'\b(partes?) ([IVX]+)(?:–([IVX]+))?\b')


def caps(roman_a, roman_z=None):
    rs = ROMANS[ROMANS.index(roman_a): ROMANS.index(roman_z or roman_a) + 1]
    cs = [c for r in rs for c in PART2CH[r]]
    nums = sorted({int(c) for c in cs if c.isdigit()})
    segs = R.compress(nums)
    txt = R.join(segs)
    one = len(nums) == 1
    return ('cap. ' if one else 'caps. ') + txt


def fix_partes(items, n):
    for x in items:
        if x['k'] != 'text' or abs(x['y'] - 810.0) < 0.6:
            continue
        s0 = x['text']
        s1 = PARTE_RE.sub(lambda m: caps(m.group(2), m.group(3)), s0)
        for x0, x1 in (('de las caps.', 'de los caps.'), ('de la caps.', 'de los caps.'), ('de la cap.', 'del cap.'),
                       ('a la cap.', 'al cap.'), ('las caps.', 'los caps.'), ('la caps.', 'los caps.'), ('la cap.', 'el cap.')):
            s1 = re.sub(r'\b' + re.escape(x0), x1, s1)
        if s1 != s0:
            LOG.append((n, s0, s1))
            x['text'] = s1


def fix_head(items, n):
    hs = [x for x in items if x['k'] == 'text' and abs(x['y'] - 810.0) < 0.6 and x['font'] == 'Roboto-Medium' and x['text'].startswith('PARTE ')]
    if n == 4 and not hs:   # glosario
        return
    assert len(hs) == 1, n
    c = CHAP_OF[n]
    hs[0]['text'] = re.sub(r'^PARTE [IVX]+', 'CAP. %s' % c if c[0].isdigit() else 'APÉNDICE', hs[0]['text'])
    hs[0]['x'] = 1143 - sw(hs[0]['text'], hs[0]['font'], hs[0]['size'])
LAST = 131 + K
F = {}
for i, s in enumerate(SEQ):
    if s[0] == 'old':
        F[s[1]] = i + 1
METHOD = 132 + K
# lote 76: el catálogo de dosieres y el anexo van tras el método y antes de la bibliografía, que cierra el libro
DOSS0 = METHOD + 1
CATEND = DOSS0 + (len(B.DOSSIERS) + 4) // 5 - 1
TOTAL = CATEND
AX0 = CATEND + 1
AXSEQ, AXR = AX.layout(AX0, B.DOSSIERS)
AXEND = AX0 + len(AXSEQ) - 1
BIBCOV = AXEND + 1                         # lote 77: portada clara de la bibliografía
BIB0 = BIBCOV + 1                          # cuatro pliegos antiguos (P01–P20)
NEWBIB0 = BIB0 + 4
REST = B.REFS[2:] + B.REFS32 + B.REFS33 + B.REFS34 + B.REFS37 + B.REFS38 + B.REFS39 + B.REFS40 + REFS41 + REFS42 + REFS43 + REFS44 + REFS45 + REFS47 + REFS49 + REFS56 + REFS57 + REFS58 + REFS59 + REFS60 + REFS61 + REFS62 + REFS63 + REFS64 + REFS65 + REFS66 + REFS67 + REFS68 + REFS69 + REFS70 + REFS72 + REFS73 + REFS74 + REFS75 + REFS76 + REFS77 + REFS78 + REFS79 + REFS80 + REFS81 + REFS82 + REFS83 + REFS84 + REFS85 + REFS86 + REFS87 + REFS88 + REFS89 + REFS90 + REFS91 + REFS92 + REFS93 + REFS94 + REFS95 + REFS96 + REFS97 + REFS98 + REFS99 + REFS100 + REFS101 + REFS102 + REFS103 + REFS104 + REFS105 + REFS106 + REFS107 + REFS108 + REFS109 + REFS110 + REFS111 + REFS112 + REFS113 + REFS114 + REFS115 + REFS116 + REFS117 + REFS118 + REFS119 + REFS120 + REFS121 + REFS122 + REFS123 + REFS124 + REFS125 + REFS126 + REFS127 + REFS128 + REFS129 + REFS130 + REFS131 + REFS132 + REFS133 + REFS134 + REFS135 + REFS136 + REFS137 + REFS138 + REFS139 + REFS140 + REFS141 + REFS142 + REFS143 + REFS144 + REFS145 + REFS146 + REFS147 + REFS148 + REFS149 + REFS150 + REFS151 + REFS152 + REFS153 + REFS154 + REFS155 + REFS156 + REFS157 + REFS158 + REFS159 + REFS160 + REFS161 + REFS162 + REFS163 + REFS164 + REFS165 + REFS166 + REFS167 + REFS168 + REFS169 + REFS170 + REFS171 + REFS172 + REFS173 + REFS174 + REFS175
NCH = len(REST) // 5 + 1 + (1 if len(REST) % 5 >= 4 else 0)   # el último pliego deja sitio a la nota de cierre (máx. 3 fichas)
GRAND = NEWBIB0 + NCH - 1
DRE = re.compile(r'\bD(0[1-9]|1[0-3])\b')
F[132] = METHOD
for o in range(133, 174):
    F[o] = BIB0 + (o - 133)
for o in range(174, 177):
    F[o] = DOSS0 + (o - 174)

GRP = R.GRP


def remap_group(group):
    toks = re.split(r',\s|\sy\s', group)
    old = [n for t in toks for n in R.expand(t)]
    if any(n < 1 or n > 176 for n in old):
        return None
    new = [F[n] for n in old]
    return ('p.' if len(new) == 1 else 'pp.'), R.join(R.compress(new))


def remap_text(s):
    def f(m):
        r = remap_group(m.group(2))
        return m.group(0) if r is None else '%s %s' % r
    return R.REF.sub(f, s)


LOG = []
INTERNAL = {}

_bib_card = B.bib_card


def _bib_card_sin_doi(items, links, pageno, k, ref):
    """Ficha bibliográfica con PMID y sin DOI (P214): «PMID … | sin DOI en PubMed» en lugar de «DOI  | PMID …»."""
    n0 = len(items)
    _bib_card(items, links, pageno, k, ref)
    if not ref[4] and ref[5]:
        hit = [x for x in items[n0:] if x['k'] == 'text' and x['text'] == 'DOI   |  PMID %s' % ref[5]]
        assert len(hit) == 1
        hit[0]['text'] = 'PMID %s  |  sin DOI en PubMed' % ref[5]


B.bib_card = _bib_card_sin_doi


def fix_page(items, tag):
    ts = [x for x in items if x['k'] == 'text']
    for k, x in enumerate(ts):
        s0 = x['text']
        if x.get('_split'):
            m = re.match(GRP, s0)
            s = s0[:m.end()] + remap_text(s0[m.end():]) if m else remap_text(s0)
        elif re.search(r'\bpp?\.$', s0) and k + 1 < len(ts) and re.match(GRP, ts[k + 1]['text']):
            nx = ts[k + 1]
            m = re.match(GRP, nx['text'])
            r = remap_group(m.group(0))
            s = remap_text(s0)
            if r:
                s = re.sub(r'\bpp?\.$', r[0], s)
                nt = r[1] + nx['text'][m.end():]
                if nt != nx['text']:
                    nx.setdefault('_orig', nx['text'])
                    LOG.append((tag, nx['text'], nt))
                    nx['text'] = nt
                nx['_split'] = True
        else:
            s = remap_text(s0)
        if s != s0:
            LOG.append((tag, s0, s))
            x.setdefault('_orig', s0)
            x['text'] = s


# Remisiones partidas entre dos líneas cuyo segundo número no pudo remapearse (auditoría del 29-11-2026).
# p. 77: el texto original (pages39) decía «pp. 24 y 31» en la numeración v3.8 = exposición (hoy p. 90) y
# antidepresivos (hoy p. 85); la cabecera de la lámina ya remite a «pp. 75–76, 85, 90 y 112».
def fix_stale(items, n):
    """Corrección heredada de la v3.15 (antigua p. 77): la remisión partida debe apuntar al viraje (p. 85 de la v3.15.1) y a la
    lámina 11 (p. 90). En la v4.0 se recalcula con la numeración final."""
    if INV151.get(n) != 77:
        return
    a = [x for x in items if x['k'] == 'text' and x['text'].startswith('Aporta mecanismos posibles para el curso inducido (p')]
    z = [x for x in items if x['k'] == 'text' and re.match(r'^\d+\) y los pródromos de sueño \(pp\. [\d–]+\)\. En un estudio$', x['text'])]
    assert len(a) == 1 and len(z) == 1, n
    for x, new in ((a[0], 'Aporta mecanismos posibles para el curso inducido (pp. %d y' % PG151[85]),
                   (z[0], re.sub(r'^\d+', str(PG151[90]), z[0]['text']))):
        LOG.append((n, x['text'], new))
        x['text'] = new


def fix_cddr(items, n):
    """Corrección de una errata heredada desde la v3.12: la cita «CDDR: sección 6A21, pp. 170–176» remite a páginas del
    documento de la OMS, no del atlas, pero fix_page la renumeraba en cada versión (185–188 y 192–194 en la v3.12; 211–214
    y 243–245 en la v3.15.1). Se restituye el texto de la v3.11, que es el de origen."""
    for x in items:
        if x['k'] == 'text' and 'CDDR: sección 6A21, pp. ' in x['text']:
            new = re.sub(r'6A21, pp\. [\d–]+(?: y [\d–]+)? \(N3\)', '6A21, pp. 170–176 (N3)', x['text'])
            if new != x['text']:
                LOG.append((n, x['text'], new))
                x['text'] = new


def build(src, out):
    register_fonts()
    L.FOOT = FOOT
    pdfmetrics.registerFont(TTFont('DejaVuSans', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
    old = {i + 1: it for i, it in enumerate(parse_pdf(src))}
    assert len(old) == 176
    links_old = {}
    rd = pypdf.PdfReader(src)
    for i, pg in enumerate(rd.pages):
        for a in pg.get('/Annots') or []:
            a = a.get_object()
            links_old.setdefault(i + 1, []).append(([float(v) for v in a['/Rect']], str(a['/A']['/URI'])))

    # parte de cada página v3.11 (por su cabecera)
    part_of_old = {}
    for o in range(4, 132):
        k = [x['text'] for x in old[o] if x['k'] == 'text' and abs(x['y'] - 810.0) < 0.6 and x['font'] == 'Roboto-Medium']
        m = re.match(r'PARTE ([IVX]+)  ·', k[0])
        part_of_old[o] = m.group(1)

    pages, links = {}, {}
    ADDED = []
    ADD_ALL = {**P66.ADD_OLD, **P76.ADD_OLD}   # P76.ADD_OLD se completa al importar pages76
    assert len(ADD_ALL) == len(P66.ADD_OLD) + len(P76.ADD_OLD)
    for i, s in enumerate(SEQ):
        n = i + 1
        if s[0] == 'old':
            o = s[1]
            if o == 3:
                continue
            items = old[o]
            if 4 <= o <= 131:
                fix_page(items, n)
                R.fix_pills(items)
                fix_stale(items, n)
                fix_cddr(items, n)
            for _t, _add in ADD_ALL.items():   # lote 21: añadidos a láminas replayadas, por título
                if any(x['k'] == 'text' and x['text'] == _t and 842 - x['y'] < 90 for x in items):   # solo el título (lote 36)
                    _add(items, n)
                    ADDED.append((_t, n))
            pages[n] = items
        else:
            fn, after = s[1], s[2]
            items = fn(n, part_of_old[after])
            if not getattr(fn, 'nofix', False):
                fix_page(items, n)
            for _t, _add in P76.ADD_NEW.items():   # lote 30: láminas de función nueva
                if any(x['k'] == 'text' and x['text'] == _t and 842 - x['y'] < 90 for x in items):   # solo el título (lote 36)
                    _add(items, n)
                    ADDED.append((_t, n))
            pages[n] = items
    assert len(ADDED) == len(ADD_ALL) + len(P76.ADD_NEW), ADDED
    for o in range(132, 177):
        if o <= 136:
            pages[F[o]] = old[o]
            links[F[o]] = links_old.get(o, [])
            if o == 132:
                fix_page(old[o], F[o])
    # cabeceras de capítulo y menciones de partes
    for n in range(4, LAST + 1):
        fix_head(pages[n], n)
        fix_partes(pages[n], n)
    # v4.24: láminas posteriores a las correcciones; v4.25: también la quinta página de la síntesis ampliada del cap. 14; v4.46: tercera del cap. 6; v4.63: cuarta del cap. 6; v4.79: séptima del cap. 6
    P102.NEWPG = sorted([POS48[f.__name__] for _c, _a, f in P103.PLACE + P104.PLACE + P105.PLACE + P106.PLACE + P107.PLACE + P108.PLACE + P109.PLACE + P110.PLACE + P111.PLACE + P112.PLACE + P113.PLACE + P114.PLACE + P115.PLACE + P116.PLACE + P117.PLACE + P118.PLACE + P119.PLACE + P120.PLACE + P121.PLACE + P122.PLACE + P123.PLACE + P124.PLACE + P125.PLACE + P126.PLACE + P127.PLACE + P128.PLACE + P129.PLACE + P130.PLACE + P131.PLACE + P132.PLACE + P133.PLACE + P134.PLACE + P135.PLACE + P136.PLACE + P137.PLACE + P138.PLACE + P139.PLACE + P140.PLACE + P141.PLACE + P142.PLACE + P143.PLACE + P144.PLACE + P145.PLACE + P146.PLACE + P147.PLACE + P148.PLACE + P149.PLACE + P150.PLACE + P151.PLACE + P152.PLACE + P153.PLACE + P154.PLACE + P155.PLACE + P156.PLACE + P157.PLACE + P158.PLACE + P174.PLACE + P175.PLACE + P176.PLACE + P177.PLACE + P178.PLACE + P179.PLACE + P180.PLACE + P181.PLACE + P182.PLACE + P183.PLACE + P184.PLACE + P185.PLACE + P186.PLACE + P187.PLACE + P188.PLACE + P189.PLACE + P190.PLACE + P191.PLACE + P192.PLACE + P193.PLACE]
                        + [POS48[k] for k in ('brev_1_3', 'brev_2_2', 'brev_2_3', 'brev_4_2', 'brev_5_2', 'brev_6_3', 'brev_6_4', 'brev_6_5', 'brev_6_6', 'brev_6_7', 'brev_6_8', 'brev_10_2', 'brev_10_3', 'brev_10_4', 'brev_7_2', 'brev_7_3', 'brev_5_3', 'brev_5_4', 'brev_14_5', 'brev_11_2') if k in POS48])
    P102.apply(pages, LOG)   # v4.5: revisión del cap. 1
    _hh = [x for items in pages.values() for x in items if x['k'] == 'text' and 'H · selección: no reconstruye toda la historia del concepto' in x['text']]
    assert len(_hh) == 1   # v5.18: la línea histórica remite a las láminas de historia nuevas
    _hh[0]['text'] = _hh[0]['text'].replace('H · selección: no reconstruye toda la historia del concepto',
                                            'H · selección de hitos; antes de Kraepelin, p. %d; sus ediciones, p. %d' % (POS48['melan1780'], POS48['kraepeds']))
    P95.fill(pages, CHR)   # lote 73: síntesis ampliada, cuando ya existen todas las láminas
    print('paneles', P194.apply(pages, POS48), P195.apply(pages, POS48), P196.apply(pages, POS48))   # v5.20 y v5.21
    # lote 73: nota al pie donde la leyenda de pastillas (E = hallazgo empírico) convive con los niveles E1–E7
    for n, items in pages.items():
        if any(x['k'] == 'text' and 'E hallazgo empírico' in x['text'] and (H - x['y']) < 120 for x in items):
            items.append(L.text(51.0, 797.0, '* ' + P96.E_NOTE, 'Roboto-Regular', 8.0, L.GRAY))
    if _os.environ.get("FITDUMP"):
        for _k, _v in sorted(P46.FIT.items()):
            print("FIT %-60s %.0f %.1f" % (_k, _v[0], _v[1]))
    # pies y números de página
    for n, items in pages.items():
        for x in items:
            if x['k'] != 'text':
                continue
            if x['text'].startswith('FERNANDO JOSÉ SEGOVIA VERA'):
                x['text'] = FOOT
            if abs(x['y'] - 28.0) < 0.6 and x['font'] == 'Roboto-Bold' and x['text'].isdigit():
                x['text'] = '%02d' % n
                x['x'] = 1143 - sw(x['text'], 'Roboto-Bold', 10)

    # rangos de las partes
    PR = {}
    for i, s in enumerate(SEQ):
        n = i + 1
        o = s[1] if s[0] == 'old' else s[2]
        if 4 <= o <= 131:
            p = part_of_old[o]
            a, z = PR.get(p, (n, n))
            PR[p] = (min(a, n), max(z, n))
    assert sorted(PR, key=ROMANS.index) == ROMANS
    # composición de la numeración v3.10 → v3.12 para la guía
    R.NEW = {o10: F[n11] for o10, n11 in R.NEW.items()}
    # en la guía, cada parte remite ahora al rango de su capítulo
    R.PART_RANGE = {r: (CHR[PART2CH[r][0]][0], CHR[PART2CH[r][-1]][1]) for r in ROMANS}
    CR = lambda c: 'pp. %d–%d' % CHR[c]

    # portada
    b.replace_text(pages[1], 'Modelo del atlas · edición revisada, ampliada y reordenada v3.11 · 27 noviembre 2026',
                   'Modelo del atlas · ' + EDICION)

    # pie de remisión por partes (antigua p. 20)
    hit = [x for n in pages for x in pages[n] if x['k'] == 'text' and x['text'].startswith('Véase también: moduladores (')]
    assert len(hit) == 1
    hit[0]['text'] = ('Véase también: moduladores (cap. 8, %s) · poblaciones (cap. 9, %s) · farmacología '
                      '(caps. 12–14, pp. %d–%d) · cursos (cap. 15, %s) · resistencia y suicidio (cap. 16, %s).'
                      % (CR('8'), CR('9'), CHR['12'][0], CHR['14'][1], CR('15'), CR('16')))
    assert sw(hit[0]['text'], 'Roboto-Medium', 10) < 1090

    # RANZCP frente a CANMAT: la lista de primera línea es la de 2018 (2023 añade cariprazina, p. de jerarquía)
    pg = pages[F[91]]
    t1 = [x for x in pg if x['k'] == 'text' and x['text'] == 'En CANMAT, litio, lamotrigina, quetiapina y lurasidona comparten la']
    t2 = [x for x in pg if x['k'] == 'text' and x['text'].startswith('primera línea de la depresión bipolar I (p. ') and x['text'].endswith('la RANZCP los ordena')]
    assert len(t1) == 1 and len(t2) == 1
    t1[0]['text'] = 'CANMAT 2018: litio, lamotrigina, quetiapina y lurasidona comparten'
    t2[0]['text'] = t2[0]['text'].replace('primera línea de la depresión bipolar I', 'la primera línea en depresión bipolar I')

    # guía (p. 3)
    pages[3] = R.guide(3)
    for x in pages[3]:
        if x['k'] == 'text':
            x['text'] = (x['text'].replace('en el orden de las quince partes del atlas', 'en el orden de los dieciséis capítulos del atlas')
                         .replace('orden de lectura del atlas por partes', 'orden de lectura del atlas por capítulos'))

    # índice (p. 2)
    it2 = pages[2]
    drop = [k for k, x in enumerate(it2)
            if (x['k'] == 'text' and 340 < H - x['y'] < 760 and x['size'] in (11.5, 15.0, 16.0))
            or (x['k'] == 'path' and x['lw'] == 0.7)]
    assert len(drop) == 17 * 3 + 15, len(drop)
    for k in sorted(drop, reverse=True):
        del it2[k]
    DESC = {
        '1': 'criterios, historia, categorías y dimensiones, matriz de perfiles, fenomenología, temperamento',
        '2': 'cuatro propuestas, prototipos, carga, Ghaemi, tipos 0–VI',
        '3': 'HiTOP, RDoC y estadificación, ACE, mapa de modelos, eje maníaco-depresivo',
        '4': 'definiciones, genealogía, ACE, correlatos, umbral, dinámica, tratamiento',
        '5': 'dieciséis dominios, cribado, marcadores, infradiagnóstico, diferencial, psicosis',
        '6': 'láminas 01–10, curso semanal, polaridad, recaída, pródromo, residuo',
        '7': 'descendencia de alto riesgo, pródromo dimensional, estadiaje MNF',
        '8': 'antidepresivos, ciclación y viraje, periparto, sustancias, minorías',
        '9': 'infancia, edad avanzada, embarazo y lactancia, comorbilidad médica',
        '10': 'heredabilidad, genómica, neuroimagen, microbiota, biomarcadores',
        '11': 'psicoterapias, cómo leer la evidencia, guías y jerarquías',
        '12': 'manía, NNT, depresión, mantenimiento, índice de polaridad',
        '13': 'mecanismos, PK/PD, interacciones, monitorización, viraje, fichas',
        '14': 'litio, asenapina, antipsicóticos, eutimizantes, antidepresivos, coadyuvantes y combinaciones',
        '15': 'índice de miniaturas, láminas 19–26 y 28–32',
        '16': 'resistencia, clozapina, TEC y ketamina (láminas 33–34), riesgo suicida, litio',
        'Ap.': 'adherencia, auditoría, glosario, lecturas',
    }
    rows = [('03', 'Guía de lectura: veinte preguntas y sus páginas', None)]
    for num, title, _ in CH:
        a, z = CHR[num]
        rows.append(('%02d–%02d' % (a, z) if a != z else '%02d' % a, ('%s · %s' % (num, title)) if num[0].isdigit() else 'Apéndice · ' + title, DESC[num]))
    rows.append(('%d–%d' % (METHOD, CATEND), 'Método, fuentes normativas y catálogo de dosieres', None))
    rows.append(('%d–%d' % (AX0, AXEND), 'Anexo · Fichas técnicas', 'trece monoterapias bipolares del Atlas Glífico'))
    rows.append(('%d–%d' % (BIBCOV, GRAND), 'Bibliografía verificada', 'P###, N## y L##, con DOI y enlace a PubMed'))
    rows.append(('IDXRANGE', 'Índices y rutas de lectura', 'rutas, ordinal, materias, fármacos, estudios y autores'))   # v5.17
    hd = [x for x in it2 if x['k'] == 'text' and x['text'] == 'ESTRUCTURA PROGRESIVA EN QUINCE PARTES']
    assert len(hd) == 1
    hd[0]['text'] = 'DIECISÉIS CAPÍTULOS, UN APÉNDICE Y UN ANEXO'
    for k, (num, ttl, desc) in enumerate(rows):
        bs = 352.0 + min(20.6, 412.0 / (len(rows) - 1)) * k
        it2.append(text(54.0, bs, num, 'Roboto-Bold', 14, b.TEAL))
        it2.append(text(160.0, bs, ttl, 'Roboto-Medium', 13.5, b.NAVY))
        if desc:
            x0 = 160.0 + sw(ttl, 'Roboto-Medium', 13.5) + 12
            it2.append(text(x0, bs, desc, 'Roboto-Regular', 11, b.GRAY))
            assert x0 + sw(desc, 'Roboto-Regular', 11.5) < 1138, (ttl, desc)
        it2.append(line_top(51.0, bs + 6.5, 1140.0, bs + 6.5, stroke=b.LINE, lw=0.7))

    # método
    m = pages[METHOD]
    i = b.find_text(m, 'CORTE: 27 NOVIEMBRE 2026')
    m[i]['text'] = 'CORTE: 7 DICIEMBRE 2026'
    m[i]['x'] = 1143 - sw(m[i]['text'], 'Roboto-Medium', 10)
    i = b.find_text(m, 'Se verificaron metadatos', startswith=True)
    m[i]['text'] = m[i]['text'].replace('200 artículos', '919 artículos')
    i = b.find_text(m, 'Cifras P##', startswith=True)
    m[i]['text'] = ('Cifras P##: resúmenes de PubMed; las páginas basadas en textos completos (21, 27, 28 y 29 nov 2026) se enumeran en la p. %d. '
                    'Cifras D##: fichas D01–D13 (anexo, pp. %d–%d).' % (GRAND, AX0, AXEND))
    assert sw(m[i]['text'], 'Roboto-Regular', 12) < 1060
    P76.add_metodo_niveles(m, METHOD)   # lote 49: escala N1–N7
    for _items in pages.values():   # lote 50: la cabecera de las síntesis remite a la página real del método
        for _x in _items:
            if _x['k'] == 'text' and 'véase la p. METODO' in _x['text']:
                _x['text'] = _x['text'].replace('véase la p. METODO', 'véanse las pp. 4 y %d' % METHOD)

    for o in range(133, 137):
        for x in pages[F[o]]:
            if x['k'] == 'text' and x['text'].startswith('Verificación en PubMed'):
                x['text'] = 'BIBFOOT'

    # bibliografía nueva y dosieres
    tag_src = next(x['text'] for x in old[133] if x['k'] == 'text' and x['text'].startswith('F criterio formal'))
    bib_foot = ('Verificación en PubMed: P01–P327, del 28-10 al 29-11-2026; P328–P1505, al incorporarse; cotejo de todos los PMID, '
                '15-12-2026. N##, fichas y normas; L01–L35, textos sin PubMed. Con PMID, enlace a PubMed.')
    assert sw(bib_foot, 'Roboto-Medium', 10) < 1090, sw(bib_foot, 'Roboto-Medium', 10)
    for o in range(133, 137):
        for x in pages[F[o]]:
            if x['k'] == 'text' and x['text'] == 'BIBFOOT':
                x['text'] = bib_foot
    textos = sorted(set([R.NEW[o] for o in range(113, 131)] + [n for n, s in enumerate(SEQ, 1) if s[0] == 'new'
                                                                     and s[1].__name__ not in ('mixtx', 'psychdep', 'reading1', 'reading2')]))
    chunks = [REST[k:k + 5] for k in range(0, len(REST), 5)]
    if len(chunks[-1]) >= 4:
        chunks.append([])
    for c, chunk in enumerate(chunks):
        n = NEWBIB0 + c
        itb = new_page('Bibliografía verificada · %d' % (5 + c), 'P = PUBLICACIÓN / N = FUENTE NORMATIVA', tag_src, n)
        lk = {}
        for k, r in enumerate(chunk):
            B.bib_card(itb, lk, n, k, r)
        if c == len(chunks) - 1:
            assert len(chunk) < 5
            top = 121.0 + 124.0 * len(chunk) + 8
            note(itb, 51, top, 1141, 'Alcance de la verificación (28-oct-2026 a 1-ene-2027)',
                 ['Se leyeron en PubMed los metadatos y resúmenes de P19–P1505 (P260 y P1499 no están indexados [δ]); el 15-dic-2026 se cotejaron de nuevo todos los PMID (P1401–P1505, al incorporarse), que existen y coinciden en título, primer autor y año. Las cifras que citan P## proceden de esos resúmenes, salvo en las páginas '
                  'basadas en textos completos aportados por el autor (pp. %s); las de P1438–P1446 (pp. 73, 526, 639, 643 y 746), P1485, P1486, P1488 y P1490 proceden de los resúmenes, y las del resto de P1447–P1505, del texto completo, salvo P1487, leído en el capítulo de sus autores (L34), y P1503, leído en manuscrito sin la tabla de frecuencias. L01–L35 son libros, capítulos, boletines o artículos de revistas filosóficas sin registro en PubMed; los juicios de Ghaemi, Stahl, Schatzberg, Goodwin y Jamison y Fountoulakis (L01, L03–L05, L07–L14) se citan como opinión de experto fechada. Las N## son fichas técnicas y documentos regulatorios (FDA, EMA, CIMA). P25 (Hamilton, 1960) no tiene resumen y P33 es un editorial; P53, '
                  'P64, P66, P75–P77, P81 y P82 son trabajos teóricos o propuestas; P85 está financiado por un fabricante; P111 es transversal; P132, P140, P150, P154 y P158 carecen de resumen; P201 es una actualización de autores con conflictos declarados; P214 carece de DOI; P302 y P303 son documentos de consenso financiados por un fabricante. Las cifras D## proceden de los dosieres (anexo, pp. %d–%d); los NNT de las pp. %s son cálculos brutos del atlas. Las afirmaciones DSM-5-TR de la %s siguen sujetas al cotejo con N4.'
                  % (', '.join(R.compress(textos)), AX0, AXEND, ', '.join(R.compress([R.NEW[74], R.NEW[75]])), R.P(22))],
                 kind='info', where='bibcierre')
        itb.append(text(51, 777, bib_foot, 'Roboto-Medium', 10, b.GRAY))
        pages[n] = itb
        links[n] = lk.get(n, [])
    assert NEWBIB0 + len(chunks) - 1 == GRAND
    # lote 77: portada clara de la bibliografía
    nP = 20 + sum(1 for r in REST if r[0].startswith('P'))
    nN = sum(1 for r in REST if r[0].startswith('N'))
    nL = sum(1 for r in REST if r[0].startswith('L'))
    bc = AX._base(old[1])
    bc.append(AX.text(82.0, 740.0, 'ANEXO BIBLIOGRÁFICO', 'Roboto-Light', 35.0, AX.CREAM))
    bc.append(AX.text(82.0, 674.0, 'BIBLIOGRAFÍA VERIFICADA', 'Roboto-Bold', 45.0, AX.WHITE))
    bc.append(AX.text(82.0, 632.0, 'Título, autores y cita de cada fuente; DOI y PMID cuando existen, con enlace a PubMed', 'Roboto-Regular', 19.0, AX.PALE))
    brow = [('P###', 'Publicaciones verificadas en PubMed', '%d fichas' % nP),
            ('N##', 'Fuentes normativas: manuales, guías y documentos reguladores', '%d fichas' % nN),
            ('L##', 'Libros, citados como opinión de experto fechada', '%d fichas' % nL),
            ('pp.', '%d pliegos, en el orden de entrada de cada fuente en el atlas' % (4 + len(chunks)), '%d–%d' % (BIB0, GRAND))]
    for k, (a_, t_, c_) in enumerate(brow):
        y = 560.0 - 26 * k
        bc.append(AX.text(82.0, y, a_, 'Roboto-Bold', 14, AX.CREAM))
        bc.append(AX.text(150.0, y, c_, 'Roboto-Regular', 13, AX.PALE))
        bc.append(AX.text(250.0, y, t_, 'Roboto-Medium', 14, AX.WHITE))
    bc.append(AX.text(82.0, 189.0, 'Fernando José Segovia Vera', 'Roboto-Medium', 22.0, AX.WHITE))
    bc.append(AX.text(82.0, 157.0, 'Bibliografía del Atlas clínico-geométrico del espectro afectivo · %s · %s' % (AX.VERSION, AX.FECHA), 'Roboto-Regular', 13.0, AX.PALE))
    bnote = ('Las claves de las láminas (P###, N##, L##) remiten a estas fichas; las D## remiten al anexo de fichas técnicas (pp. %d–%d). '
             'La nota de cierre de la p. %d detalla el alcance de la verificación y las fuentes con límites conocidos.' % (AX0, AXEND, GRAND))
    for k, ln in enumerate(AX._wrap(bnote, 'Roboto-Regular', 12.0, 1026)):
        bc.append(AX.text(82.0, 125.0 - 16 * k, ln, 'Roboto-Regular', 12.0, AX.PALE))
    AX._folio(bc, BIBCOV)
    pages[BIBCOV] = P96.light_cover(bc, '', '')
    pharm = ', '.join(R.compress([R.NEW[o] for o in range(56, 72)] + [F[o] for o in (93, 94, 95, 96, 97, 98, 99, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112)]))
    dch = [B.DOSSIERS[k:k + 5] for k in range(0, len(B.DOSSIERS), 5)]
    for c, chunk in enumerate(dch):
        n = DOSS0 + c
        itd = new_page('Dosieres monográficos · %d' % (c + 1), 'D = DOSIER DEL ATLAS GLÍFICO', tag_src, n)
        for k, (did, drug, nl, title) in enumerate(chunk):
            t0 = 121.0 + 124.0 * k
            itd.append(rect_top(51, t0, 1141, t0 + 111, 8, fill=b.WHITE, stroke=b.LINE, lw=1.0))
            itd.append(text(67, t0 + 26, did, 'Roboto-Bold', 14, b.NAVY))
            itd.append(text(139, t0 + 25, drug, 'Roboto-Medium', 13, b.INK))
            itd.append(text(139, t0 + 48, title + '.', 'Roboto-Regular', 10.5, b.GRAY))
            cv, a1, z1 = AXR[did]
            itd.append(text(139, t0 + 96, 'Atlas Glífico · monoterapias bipolares · v1.0 · noviembre 2026 · %d láminas · fuente aportada por el autor'
                            '  ·  ficha técnica en el anexo, pp. %d–%d' % (nl, cv, z1), 'Roboto-Regular', 10, b.TEAL))
            INTERNAL.setdefault(n, []).append(((51.0, H - (t0 + 111), 1141.0, H - t0), did))
        if c == len(dch) - 1:
            t0 = 121.0 + 124.0 * len(chunk) + 8
            note(itd, 51, t0, 1141, 'Cómo se citan los dosieres',
                 ['Las páginas de farmacología (pp. %s) citan cada dato como D## seguido, entre corchetes, del código de fuente primaria del dosier (R ficha '
                  'técnica CIMA/FDA, G guía, T/L ensayo, E síntesis, P farmacología, S seguridad). Las fuentes primarias de los dosieres no se '
                  'han verificado de nuevo en esta edición, salvo las síntesis transversales P83–P91. Varias curvas de los dosieres son '
                  'redibujos aproximados de figuras publicadas, como indican sus propias láminas. Las fichas completas forman el anexo (pp. %d–%d); '
                  'cada cita D## del atlas enlaza con la portada de su ficha.' % (pharm, AX0, AXEND)], kind='info', where='dosscierre')
        itd.append(text(51, 777, 'Dosieres monográficos aportados por el autor del atlas (10–18 nov 2026). No son publicaciones indexadas; '
                        'su contenido se cita con su código interno.', 'Roboto-Medium', 10, b.GRAY))
        pages[n] = itd

    assert set(pages) == set(range(1, GRAND + 1)) - set(range(AX0, AXEND + 1)), (len(pages), GRAND)

    # citas D## del cuerpo: enlace interno a la portada de su ficha y lista de páginas que citan cada ficha
    CITED = {}
    for n in sorted(pages):
        for x in pages[n]:
            if x['k'] != 'text':
                continue
            for m in DRE.finditer(x['text']):
                did = m.group(0)
                x0 = x['x'] + sw(x['text'][:m.start()], x['font'], x['size'])
                x1 = x['x'] + sw(x['text'][:m.end()], x['font'], x['size'])
                INTERNAL.setdefault(n, []).append(((x0 - 1, x['y'] - 0.28 * x['size'], x1 + 1, x['y'] + 0.85 * x['size']), did))
                if n < DOSS0:
                    CITED.setdefault(did, set()).add(n)

    # anexo
    front_note = ('Las láminas se reproducen tal como las maquetó el autor (A4 apaisado, ampliadas a A3 sin recorte ni retoque); las portadas son del atlas. '
                  'Son dosieres aportados por el autor, no publicaciones indexadas: el atlas los cita como D## y su catálogo está en las pp. %d–%d.' % (DOSS0, CATEND))
    cover = old[1]
    dmeta = {d[0]: d for d in B.DOSSIERS}
    plates = {}
    for i, (kind, did, p) in enumerate(AXSEQ):
        n = AX0 + i
        lk = INTERNAL.setdefault(n, [])
        if kind == 'acover':
            pages[n] = P96.light_cover(AX.annex_cover(cover, n, [(d[0], d[1], d[2]) for d in B.DOSSIERS], AXR, front_note, lk, []), '', '')
        elif kind == 'dcover':
            _, drug, nl, title = dmeta[did]
            pl = [q for q in AX.PLATES if q['drug'] == AX.KEY[did]]
            cited = R.compress(sorted(CITED.get(did, ())))
            pages[n] = P96.light_cover(AX.dossier_cover(cover, n, did, drug, title, pl, AXR, cited, METHOD, lk), '', '')
        else:
            pages[n] = AX.plate_overlay(n)
            plates[n] = p['i']
    assert sorted(pages) == list(range(1, GRAND + 1))

    # marcadores (esquema del PDF) y destinos
    marks = {1: [('Portada', 0)], 2: [('Método e índice', 0)], 3: [('Guía de lectura', 0)], 4: [('Glosario y cómo se lee una lámina', 0)]}
    for num, title, _ in CH:
        marks.setdefault(CHR[num][0], []).append((('%s · %s' % (num, title)) if num[0].isdigit() else 'Apéndice · ' + title, 0))
    marks.setdefault(METHOD, []).append(('Método y fuentes normativas', 0))
    marks.setdefault(DOSS0, []).append(('Catálogo de dosieres', 0))
    marks.setdefault(AX0, []).append(('Anexo · Fichas técnicas', 0))
    for d in B.DOSSIERS:
        marks.setdefault(AXR[d[0]][0], []).append(('%s · %s' % (d[0], d[1]), 1))
    marks.setdefault(BIBCOV, []).append(('Bibliografía verificada', 0))

    tmp = out + '.front.pdf'
    c = canvas.Canvas(tmp, pagesize=(W, H))
    c.setTitle('Atlas clínico-geométrico del espectro afectivo | Fernando José Segovia Vera')
    c.setAuthor('Fernando José Segovia Vera')
    c.setSubject(EDICION[0].upper() + EDICION[1:])
    covers = {AXR[d][0]: d for d in AXR}
    # lote 77: texto publicable, sin referencias al proceso de trabajo
    PUB = [('Auditoría de los originales disponibles', 'Convenciones gráficas del atlas'),
           ('Cotejo del corpus aportado con PubMed', 'Cifras que circulan y lo que dicen las fuentes'),
           ('CORRECCIONES EXPLÍCITAS', 'CONVENCIONES GRÁFICAS'),
           ('AUDITORÍA DEL CORPUS', 'CIFRAS COTEJADAS'),
           ('incorporado en la v3.10', 'incorporado')]
    used = set()
    for n0, items in pages.items():
        drop = []
        for x in items:
            if x['k'] != 'text':
                continue
            for a, b_ in PUB:
                if a in x['text']:
                    right = x['x'] + sw(x['text'], x['font'], x['size'])
                    x['text'] = x['text'].replace(a, b_)
                    if right > 1135:
                        x['x'] = right - sw(x['text'], x['font'], x['size'])
                    used.add(a)
            if x['text'].startswith('Alcance de la auditoría: un SVG'):
                x['text'] = ('Cada fila nombra una simplificación gráfica frecuente en los esquemas del espectro y, a la derecha, '
                             'la convención que sigue el atlas en su lugar.')
                drop = [y for y in items if y['k'] == 'text' and y['text'] == 'edición.']
                used.add('SVG')
        for y in drop:
            items.remove(y)
    assert used == {a for a, _ in PUB} | {'SVG'}, set(a for a, _ in PUB) - used
    # v5.17: índices y rutas de lectura, calculados sobre el texto definitivo (después de la limpieza publicable)
    ipages, iint, imarks, (IDX0, IDXEND), IRNG, ISTAT = IDX.build_indices(pages, dict(
        LAST=LAST, GRAND=GRAND, CH=[(a_, t_) for a_, t_, _ in CH], CHR=CHR, METHOD=METHOD, DOSS0=DOSS0, CATEND=CATEND,
        AX0=AX0, AXEND=AXEND, BIBCOV=BIBCOV, AXR=AXR, DOSS=[(d[0], d[1]) for d in B.DOSSIERS],
        refs=[list(r) for r in B.REFS[:2] + REST], old1=old[1]))
    pages.update(ipages)
    for _n, _l in iint.items():
        INTERNAL.setdefault(_n, []).extend(_l)
    _hit = [x for x in pages[2] if x['k'] == 'text' and x['text'] == 'IDXRANGE']
    assert len(_hit) == 1
    _hit[0]['text'] = '%d–%d' % (IDX0, IDXEND)
    _bs = H - _hit[0]['y']
    for _x in pages[2]:
        if _x['k'] == 'text' and abs((H - _x['y']) - _bs) < 0.3:
            INTERNAL.setdefault(2, []).append(((51.0, _x['y'] - 5, 1140.0, _x['y'] + 13), 'PG%d' % IDX0))
    _ra, _rz = IRNG['Rutas de lectura']
    _ia = IRNG['Índice ordinal de láminas'][0]
    # remisión en la línea de la entradilla de la guía de lectura, alineada a la derecha (el pie de la página queda libre)
    _lead = [x for x in pages[3] if x['k'] == 'text' and x['text'].startswith('Veinte preguntas')][0]
    _g1 = 'Rutas de lectura: pp. %d–%d' % (_ra, _rz)
    _g2 = 'Índices: pp. %d–%d' % (_ia, IDXEND)
    _sep = '   ·   '
    _w1, _ws, _w2 = (sw(t, 'Roboto-Medium', 11) for t in (_g1, _sep, _g2))
    _x0 = 1140.0 - (_w1 + _ws + _w2)
    assert _lead['x'] + sw(_lead['text'], _lead['font'], _lead['size']) + 30 < _x0
    _yb = _lead['y']
    for _t, _xx in ((_g1, _x0), (_sep, _x0 + _w1), (_g2, _x0 + _w1 + _ws)):
        pages[3].append(dict(k='text', x=_xx, y=_yb, font='Roboto-Medium', size=11, fill=b.TEAL, alpha=1.0, text=_t))
    INTERNAL.setdefault(3, []).append(((_x0, _yb - 4, _x0 + _w1, _yb + 11), 'PG%d' % _ra))
    INTERNAL.setdefault(3, []).append(((_x0 + _w1 + _ws, _yb - 4, 1140.0, _yb + 11), 'PG%d' % _ia))
    print('índices', IDX0, '–', IDXEND, IRNG, ISTAT)
    for _n, _t, _l in imarks:
        marks.setdefault(_n, []).append((_t, _l))
    if os.environ.get('INDEXDUMP'):   # volcado de trabajo para los índices
        import pickle
        pickle.dump(dict(pages={n: [dict(x) for x in pages[n] if x['k'] == 'text'] for n in range(1, LAST + 1)}, CH=[(a, t) for a, t, _ in CH], CHR=CHR, refs=[list(r) for r in B.REFS[:2] + REST], LAST=LAST, METHOD=METHOD, AX=(AX0, AXEND), BIB=(BIBCOV, GRAND), entries={n: P95._entry(pages[n]) for n in range(1, LAST + 1)}), open(os.environ['INDEXDUMP'], 'wb'))
    # lote 78: datos del breviario (después de la limpieza de texto)
    if os.environ.get('BREVDUMP'):
        import json
        BREV['4']['ideas'] = [(t, bd, _pp_src(src)) for t, bd, src in P46.IDEAS4]
        def _txt(items, font, size, xmax=1200):
            return ' '.join(x['text'] for x in items if x['k'] == 'text' and x.get('font') == font
                            and abs(x.get('size', 0) - size) < 0.3 and x['x'] < xmax).strip()
        chaps = []
        for num, title, _ in CH:
            a_, z_ = CHR[num]
            cov = pages[a_]
            d = BREV.get(num, {})
            ents = []
            brevp = {r[0] for r in P95.REG}
            for n0 in range(a_ + 1, z_ + 1):
                if n0 in brevp:
                    continue
                e = P95._entry(pages[n0])
                if not e:
                    continue
                tag = ' '.join(x['text'] for x in P95._get(pages[n0], 'Roboto-Medium', 9, 47.5))
                lv = sorted(set(re.findall(r'\bE([1-7])\b', tag)))
                ents.append(dict(p=n0, title=e[0], lead=e[1], keys=e[2], levels=lv))
            chaps.append(dict(num=num, title=title, a=a_, z=z_,
                              q=_txt(cov, 'Roboto-Medium', 17, 560), qnote=_txt(cov, 'Roboto-Regular', 11.5, 560),
                              ideas=d.get('ideas', []), synth=d.get('synth', []), note=d.get('note'), entries=ents))
        refs = [list(r) for r in B.REFS[:2] + REST]
        with open(os.environ['BREVDUMP'], 'w') as f:
            json.dump(dict(chapters=chaps, refs=refs, method=METHOD, annex=(AX0, AXEND), bib=(BIBCOV, GRAND), last=LAST),
                      f, ensure_ascii=False, indent=1)
    # lote 77: la portada clara es la p. 1; la original oscura, reescrita, cierra el libro como contraportada
    back = P96.back_cover(old[1], LAST, AX0, AXEND, BIBCOV, GRAND, (IDX0, IDXEND))
    pages[1] = P96.light_cover(pages[1], '', '')
    for n in range(1, IDXEND + 1):
        draw_page(c, pages[n])
        c.bookmarkPage('PG%d' % n)
        if n in covers:
            c.bookmarkPage(covers[n])
        if n == AX0:
            c.bookmarkPage('ANEXO')
        if n in plates:
            c.bookmarkPage('P%d' % n)
        for k, (ttl, lvl) in enumerate(marks.get(n, [])):
            key = 'M%d_%d' % (n, k)
            c.bookmarkPage(key)
            c.addOutlineEntry(ttl, key, level=lvl)
        for rect, uri in links.get(n, []):
            if 'drugsandalcohol.ie' in uri:
                uri = 'https://www.who.int/publications/i/item/9789240077263'
            c.linkURL(uri, tuple(rect), relative=0, thickness=0)
        for rect, dest in INTERNAL.get(n, []):
            c.linkRect('', dest, tuple(rect), relative=0, thickness=0)
        c.showPage()
    draw_page(c, back)
    c.bookmarkPage('BACK')
    c.addOutlineEntry('Contraportada', 'BACK', level=0)
    c.showPage()
    c.save()

    # láminas: el dosier original queda debajo del folio del atlas
    src = pypdf.PdfReader(AX.SRC)
    wr = pypdf.PdfWriter(clone_from=tmp)
    for n, i in plates.items():
        pg = wr.pages[n - 1]
        sp = src.pages[i]
        w0, h0 = float(sp.mediabox.width), float(sp.mediabox.height)
        dx, dy = (W - w0 * AX.S) / 2, (H - h0 * AX.S) / 2
        pg.merge_transformed_page(sp, pypdf.Transformation().scale(AX.S, AX.S).translate(dx, dy), over=False)
    # los enlaces internos de cada dosier (índice «Entradas al dosier») apuntan a sus páginas de origen: se reorientan a las del anexo
    src_ix = {pg.indirect_reference.idnum: k for k, pg in enumerate(src.pages)}
    inv = {i: n for n, i in plates.items()}
    fixed = 0
    for n, i in plates.items():
        sa = [x.get_object() for x in (src.pages[i].get('/Annots') or [])]
        na = [x.get_object() for x in (wr.pages[n - 1].get('/Annots') or [])]
        assert len(sa) == len(na), (n, len(sa), len(na))
        for x, y in zip(sa, na):
            act = x.get('/A')
            d = x.get('/Dest') or (act.get('/D') if act is not None and act.get('/S') == '/GoTo' else None)
            if d is None or not isinstance(d, pypdf.generic.ArrayObject):
                continue
            tgt = inv[src_ix[d[0].idnum]]
            nd = pypdf.generic.ArrayObject([wr.pages[tgt - 1].indirect_reference] + list(d[1:]))
            if '/A' in y:
                y['/A'][pypdf.generic.NameObject('/D')] = nd
            if '/Dest' in y:
                y[pypdf.generic.NameObject('/Dest')] = nd
            fixed += 1
    print('enlaces internos de los dosieres reorientados', fixed)
    # etiquetas de página: la portada clara no cuenta; el resto conserva la numeración impresa
    wr.set_page_label(0, len(wr.pages) - 2, style='/D', start=1)
    wr.set_page_label(len(wr.pages) - 1, len(wr.pages) - 1, prefix='Contraportada')
    wr.page_mode = '/UseOutlines'
    wr.compress_identical_objects()
    with open(out, 'wb') as f:
        wr.write(f)
    os.remove(tmp)
    for w in L.WARN:
        print('AVISO:', w)
    print('páginas', GRAND, 'contenido 3–%d' % LAST, 'método', METHOD, 'catálogo', DOSS0, '–', CATEND, 'anexo', AX0, '–', AXEND, 'bibliografía', BIBCOV, '–', GRAND, '+ contraportada')
    print('fichas', {d: AXR[d] for d in AXR})
    print('citas D##', sum(len(v) for v in INTERNAL.values()))
    print('capítulos', CHR)
    import json
    json.dump(PG151, open(out + '.pg151.json', 'w'))
    print('nuevas', [(n, s[1].__name__) for n, s in enumerate(SEQ, 1) if s[0] == 'new'])
    with open(out + '.log.tsv', 'w') as f:
        for n, a, z in LOG:
            f.write('%d\t%s\t%s\n' % (n, a, z))


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
