"""Atlas v4.91 · rediseño de láminas del molde antiguo (X): polimorfismo del curso, medición longitudinal (life chart,
LIFE, cohortes) y edad de inicio.

Usa el mecanismo de pages159 y los paneles de pages160 a pages168. Las cifras y los textos son los de la tabla, las
barras y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, note  # noqa: F401
from pages160 import P_multi, P_stack, P_lolli  # noqa: F401
from pages161 import P_gbars, P_matrix  # noqa: F401
from pages162 import P_timeline
from pages163 import P_list
from pages164 import P_matrix3
from pages167 import P_span, P_lines
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, GRAY  # noqa: F401

P100 = [0, 25, 50, 75, 100]


# ================================================================== marn08
def _fig_marn08(it, x0, t0, x1, t1, cap, ext):
    cols = [('Afectivo', TEAL), ('Esquizoafectivo', PURPLE), ('Esquizofreniforme', RED)]
    rows = [('Pacientes', ['106', '37', '13']), ('Primer tratamiento', ['32,9 años', '29,4 años', '26,7 años']),
            ('Familiar afectivo', ['42 %', '38 %', '15 %']), ('Familiar con esquizofrenia', ['11 %', '14 %', '23 %']),
            ('GAF medio', ['75,4', '73,3', '65,8']), ('Pensión por discapacidad', ['55 %', '60 %', '12 de 13']),
            ('Edad de la pensión', ['41,9 años', '39,1 años', '33,3 años'])]
    y = P_matrix3(it, x0, x1, t0 + 2, 'Gradiente según el tipo de curso dominante (P1111)', cols, rows, lw=150,
                  pitch=22.0)
    lr = [('Solo afectivo', 34.1, TEAL, '34,1 %'), ('Solo esquizoafectivo', 8.2, PURPLE, '8,2 %'),
          ('Afectivo y esquizoafectivo', 26.4, PURPLE, '26,4 %'), ('Los tres tipos', 16.5, RED, '16,5 %'),
          ('Sin episodios afectivos puros', 8.8, RED, '8,8 %'), ('Afectivo y esquizofreniforme', 6.0, RED, '6,0 %')]
    y = P_lolli(it, x0, x1, y + 8, 'Combinaciones de episodios en 182 pacientes (P1111)', lr, 0, 40, [0, 10, 20, 30, 40],
                suffix=' %', lw=170, pitch=15.0, rpad=80)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('marn08', _fig_marn08, 'Polimorfismo longitudinal del TB I (P1111)')


# ================================================================== leve01
def _fig_leve01(it, x0, t0, x1, t1, cap, ext):
    lr = [('LCM-depresión y Ham-D (Denicoff 1997)', 0.86, NAVY, '0,86'),
          ('LCM-manía e YMRS (Denicoff 1997)', 0.61, NAVY, '0,61'),
          ('LCM y escala GAS (Denicoff 1997)', 0.81, NAVY, '0,81'),
          ('LCM-depresión (7 días) e IDS-C (270 de la red)', 0.76, TEAL, '0,76'),
          ('LCM-manía (2 días) e YMRS (270 de la red)', 0.71, TEAL, '0,71'),
          ('Acuerdo entre evaluadores (grabaciones, 7 días)', 0.9, OCHRE, '> 0,9')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Validez del life chart prospectivo, r (P1160)', lr, 0, 1, [0, 0.25, 0.5, 0.75, 1],
                lw=260, pitch=17.0, rpad=60)
    lr = [('Gabapentina añadida (n = 28)', 72, PURPLE, '72 %'), ('Lamotrigina añadida (n = 17)', 65, PURPLE, '65 %'),
          ('Olanzapina (n = 14)', 57, PURPLE, '57 %'), ('Topiramato añadido (22 de 41)', 54, PURPLE, '54 %')]
    y = P_lolli(it, x0, x1, y + 18, 'Respuesta en observaciones abiertas de nivel IV (P1160)', lr, 0, 100, P100,
                suffix=' %', lw=260, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('leve01', _fig_leve01, 'Life chart de la red Stanley: validez y observaciones abiertas (P1160)')


# ================================================================== koen15a
def _fig_koen15a(it, x0, t0, x1, t1, cap, ext):
    rows = [('Gravedad media', 'Días ponderados por nivel / días observados. 14 estudios (66 %).', NAVY),
            ('Tiempo con deterioro', 'Días con deterioro / días observados. 12 estudios (57 %).', NAVY),
            ('Episodios DSM', 'Depresión 2 semanas; hipomanía 4 días; manía 1 semana. 9 estudios (43 %).', PURPLE),
            ('Episodios leapfrog', 'Umbrales de 1–2 días; cierre tras 2 semanas eutímicas. 8 estudios (38 %).', PURPLE),
            ('Virajes', 'Paso a un estado sostenido o cruce de la línea media. 6 estudios (29 %).', RED)]
    y = P_list(it, x0, x1, t0 + 2, 'Variables de curso en los 21 estudios: definición más usada (P1156)', rows, lw=140,
               gap=4.0)
    y = P_lines(it, x0, x1, y + 12, 'Siguen con el life chart diario, % (un estudio de 1 a 4 años, P1156)', [1, 2, 3, 4],
                [('Registro diario', TEAL, [91, 55, 34, 26])], 0.8, 4.2, [1, 2, 3, 4], 0, 100, P100, h=78, lw=40,
                rpad=130, xlab='Año de seguimiento')
    return note(it, x0, y + 8, ext[0]['note'] + ' Valores: 91, 55, 34 y 26 %.', x1)


rehacer('koen15a', _fig_koen15a, 'Life chart prospectivo: variables de curso y abandono (P1156)')


# ================================================================== koen15b
def _fig_koen15b(it, x0, t0, x1, t1, cap, ext):
    lr = [('Kupka 2005: cicladores rápidos, media', 9, NAVY, '+9'), ('van Zaane 2010: manías', 6.4, RED, '+6,4'),
          ('van Zaane 2010: depresiones', 2.5, BLUE, '+2,5'), ('van Zaane 2010: hipomanías', 1.5, OCHRE, '+1,5')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Episodios que añade la regla leapfrog al recuento DSM (P1156)', lr, 0, 10,
                [0, 2, 4, 6, 8, 10], lw=230, pitch=19.0, rpad=60)
    segs = [('Completo 14 %', 14, RED), ('Ultradiano o breve 18 %', 18, OCHRE), ('Sin viraje 68 %', 68, GRAY)]
    y = P_stack(it, x0, x1, y + 18, 'Virajes durante el tratamiento antidepresivo, % de pacientes (Post 2001)', segs,
                h=24)
    return note(it, x0, y + 10, 'Completo: viraje a hipomanía o manía completa; ultradiano o breve: solo virajes ultradianos '
                'o hipomanías breves. Con algún viraje, el 32 %; sin viraje, el resto. ' + ext[0]['note'], x1)


rehacer('koen15b', _fig_koen15b, 'Contar episodios y virajes: DSM frente a reglas breves (P1156)')


# ================================================================== port22
def _fig_port22(it, x0, t0, x1, t1, cap, ext):
    lr = [('1: sin síntomas (720 semanas)', 4.6, BLUE, '4,6'), ('2: síntomas residuales', 9.2, BLUE, '9,2'),
          ('3: remisión parcial', 12.9, BLUE, '12,9'), ('4: síntomas importantes sin criterios DSM', 17.7, BLUE, '17,7'),
          ('5: criterios DSM de episodio', 20.4, BLUE, '20,4'),
          ('6: con psicosis o deterioro extremo (2 semanas)', 26.5, NAVY, '26,5')]
    y = P_lolli(it, x0, x1, t0 + 2, 'MADRS media por nivel de la LIFE-depresión (P1157)', lr, 0, 30,
                [0, 10, 20, 30], lw=250, pitch=16.0, rpad=60)
    lr = [('Nivel 1 (994 semanas)', 1.2, RED, '1,2'), ('Nivel 2 (45)', 3.6, RED, '3,6'), ('Nivel 3 (96)', 4.4, RED, '4,4'),
          ('Nivel 4 (43)', 6.3, RED, '6,3'), ('Nivel 5 (6)', 11.0, RED, '11'), ('Nivel 6 (3)', 4.7, GRAY, '4,7')]
    y = P_lolli(it, x0, x1, y + 18, 'YMRS media por nivel de la LIFE-manía (P1157)', lr, 0, 30, [0, 10, 20, 30], lw=250,
                pitch=16.0, rpad=60)
    return note(it, x0, y + 8, 'Casi no hubo YMRS mayores de 8, así que no se calculó la curva ROC para la manía. Para la '
                'depresión leve (MADRS mayor de 12), área bajo la curva de 0,78.', x1)


rehacer('port22', _fig_port22, 'LIFE retrospectiva frente a MADRS e YMRS simultáneas (P1157)')


# ================================================================== macq03
def _fig_macq03(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Eutímico (44)', TEAL, 'o', True), ('Subsindrómico (36)', OCHRE, 'o', True), ('Sindrómico (58)', RED, 'sq', True)]
    rows = [('Cualquier ansiedad', [38.6, 80.6, 53.4], 'p < 0,01'), ('Trastorno de pánico', [22.7, 47.2, 17.2], 'p < 0,01'),
            ('Ansiedad generalizada', [15.9, 52.8, 29.3], 'p < 0,01'), ('Cualquier TCA', [4.5, 27.8, 15.5], 'p < 0,02'),
            ('Abuso de sustancias previo', [25.0, 33.3, 29.3], 'n. s.')]
    y = P_multi(it, x0, x1, t0 + 2, 'Comorbilidad por grupo, % (P1158)', s3, rows, 0, 100, P100, suffix=' %', lw=170,
                rpad=80, pitch=19.0, legrow=True, legx=x0 + 182)
    y = note(it, x0, y + 8, 'Eutímico, subsindrómico y sindrómico: ansiedad 38,6, 80,6 y 53,4; pánico 22,7, 47,2 y 17,2; '
             'ansiedad generalizada 15,9, 52,8 y 29,3; TCA 4,5, 27,8 y 15,5; sustancias 25,0, 33,3 y 29,3.', x1)
    lr = [('Eutímicos (44)', 75.7, TEAL, '75,7'), ('Subsindrómicos (36)', 69.0, OCHRE, '69,0'),
          ('Sindrómicos (58)', 63.6, RED, '63,6')]
    y = P_lolli(it, x0, x1, y + 16, 'GAF media del último año (P1158)', lr, 50, 80, [50, 60, 70, 80], lw=170, pitch=17.0,
                rpad=80)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('macq03', _fig_macq03, 'Eutímicos, subsindrómicos y sindrómicos en un año (P1158)')


# ================================================================== koen15n
def _fig_koen15n(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Depresivo', BLUE), ('Maníaco', RED)]
    rows = [('Poco afectado (47)', [2.7, 1.4], ['2,7', '1,4']), ('Depresivo (42)', [12.2, 1.3], ['12,2', '1,3']),
            ('Ciclante (36)', [7.7, 3.3], ['7,7', '3,3'])]
    y = P_gbars(it, x0, x1, t0 + 2, 'Meses con deterioro a dos años, por polo (P1163)', s2, rows, 0, 15,
                [0, 5, 10, 15], lw=130, pitch=30.0, rpad=60, bh=10.0)
    s2 = [('Visita más sintomática', NAVY, 'o', True), ('Cinco visitas semestrales', NAVY, 'o', False)]
    rows = [('Poco afectado', [0.186, 0.159], '0,186 y 0,159'), ('Depresivo', [0.171, 0.141], '0,171 y 0,141'),
            ('Ciclante', [0.250, 0.227], '0,250 y 0,227')]
    y = P_multi(it, x0, x1, y + 16, 'Densidad de la red de síntomas (P1163)', s2, rows, 0.1, 0.3, [0.1, 0.15, 0.2, 0.25, 0.3],
                lw=130, rpad=100, pitch=20.0, legrow=True, legx=x0 + 142)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('koen15n', _fig_koen15n, 'Tres tipos de curso y la densidad de sus redes (P1163)')


# ================================================================== duff24
def _fig_duff24(it, x0, t0, x1, t1, cap, ext):
    rows = [('Curso', 'Episódico, remisión completa', 'Fluctuación crónica'),
            ('Familia', 'Solo trastornos episódicos', 'Otro espectro de trastornos'),
            ('Hijos: desarrollo', 'Normal o brillante', 'Problemas académicos y sociales'),
            ('Hijos: ansiedad y sueño', 'Episódicos y remitentes', 'Crónicos o parciales'),
            ('Hijos: psicosis inicial', 'Menos que en el otro grupo', 'Menos del 30 % de episodios'),
            ('Estabilizador útil', 'Litio, como el progenitor', 'Otro, como el progenitor')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Respondedores y no respondedores al litio (P1162)', ('Respondedor al litio', TEAL),
                 ('No respondedor', RED), rows, lw=140, pitch=26.0)
    ev = [(1962, 'Seguimiento', ['Grof empieza', 'a seguir pacientes']), (1966, 'Litio', ['en uso']),
          (1968, 'Programa', ['clínico']), (1983, 'Perfil de curso', ['predice la respuesta', 'en más del 80 %'])]
    return P_timeline(it, x0, x1, y + 12, 'Una cohorte clínica de más de medio siglo (P1162)', ev, 0, 1, col=TEAL, w=128)


rehacer('duff24', _fig_duff24, 'Curso con remisión completa y respuesta al litio (P1162)')


# ================================================================== yocu23
def _fig_yocu23(it, x0, t0, x1, t1, cap, ext):
    lr = [('PHQ-9: bimestral, 41.419', 74, NAVY, '74 %'), ('ASRM: bimestral, 41.834', 74, NAVY, '74 %'),
          ('GAD-7: bimestral, 30.020', 65, NAVY, '65 %'), ('LIFE: bienal desde 2008, 4.140', 91, TEAL, '91 %'),
          ('HDRS: anual, 9.924', 64, PURPLE, '64 %'), ('YMRS: anual, 9.961', 94, PURPLE, '94 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Instrumentos de seguimiento: cumplimiento (P1159)', lr, 0, 100, P100, suffix=' %',
                lw=200, pitch=17.0, rpad=60)
    y = note(it, x0, y + 8, 'Neuropsicología: 1.324 evaluaciones basales, 428 a los 5 años y 120 a los 10.', x1)
    segs = [('Activos 64,5 %', 64.5, TEAL), ('Abandonan 18,2 %', 18.2, OCHRE), ('Sin respuesta 12,6 %', 12.6, GRAY),
            ('Fallecidos 4,6 %', 4.6, NAVY)]
    y = P_stack(it, x0, x1, y + 16, 'Situación de los 1.393 participantes (P1159)', segs, h=24)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('yocu23', _fig_yocu23, 'Cohorte Prechter: instrumentos y retención (P1159)')


# ================================================================== mcin22
def _fig_mcin22(it, x0, t0, x1, t1, cap, ext):
    rows = [('Enfermedad', 'Qué tiene: categórica', 'Entrevista clínica'),
            ('Neurocognición', 'Cómo funciona: dimensional', 'Evaluación de laboratorio'),
            ('Personalidad', 'Quién es: dimensional', 'Autoinforme'),
            ('Historia vital', 'Qué le pasó: categórica y dimensional', 'Autoinforme'),
            ('Conductas motivadas', 'Qué hace: categórica y dimensional', 'Clínica y autoinforme'),
            ('Sueño y ritmos', 'Su ritmo diario: categórica y dimensional', 'Clínica, laboratorio y autoinforme'),
            ('Evolución y respuesta', 'Trayectoria y respuesta: categórica y dimensional',
             'Clínica, laboratorio y autoinforme')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Siete subclases fenotípicas (P1161)', ('Qué describe y tipo de dato', NAVY),
                 ('Cómo se mide', TEAL), rows, lw=112, pitch=27.0)
    return note(it, x0, y + 6, 'Cada subclase admite datos categóricos, dimensionales o ambos; el esquema ordena los datos '
                'según el paradigma de Kuhn (ontología, epistemología, metodología y axiología).', x1)


rehacer('mcin22', _fig_mcin22, 'Siete subclases fenotípicas para estudios longitudinales (P1161)')


# ================================================================== hipodur
def _fig_hipodur(it, x0, t0, x1, t1, cap, ext):
    s3 = [('TB II, corta', PURPLE, 'o', True), ('TB II, larga', PURPLE, 'o', False), ('TDM', BLUE, 'sq', True)]
    rows = [('Más de cuatro episodios depresivos', [82.2, 83.3, 56.7], '82,2 · 83,3 · 56,7'),
            ('Rasgos atípicos', [70.9, 54.1, 35.9], '70,9 · 54,1 · 35,9'),
            ('Depresión mixta', [79.0, 67.3, 41.5], '79,0 · 67,3 · 41,5'),
            ('Historia familiar bipolar', [51.6, 48.6, 17.4], '51,6 · 48,6 · 17,4')]
    y = P_multi(it, x0, x1, t0 + 2, 'Validadores: hipomanía corta o larga frente a TDM, % (P1024, tablas 3 y 4)', s3, rows,
                0, 100, P100, suffix=' %', lw=200, rpad=110, pitch=19.0, legrow=True, legx=x0 + 212)
    y = note(it, x0, y + 8, 'Corta: 2–3 días; larga: 4 o más. Edad de inicio: 21,1, 21,5 y 32,5 años.', x1)
    lr = [('2–3 días, deprimidos', 30.0, PURPLE, '30,0 %'), ('2–3 días, en remisión', 27.1, TEAL, '27,1 %'),
          ('Menos de una semana, deprimidos', 37.8, PURPLE, '37,8 %'),
          ('Menos de una semana, en remisión', 43.6, TEAL, '43,6 %'),
          ('Menos de cuatro semanas, en remisión', 72.1, TEAL, '72,1 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Duración más común de la hipomanía en el TB II (P1024, tabla 1)', lr, 0, 100, P100,
                suffix=' %', lw=210, pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('hipodur', _fig_hipodur, 'Hipomanía de dos a tres días frente a cuatro o más (P1024)')


# ================================================================== bolt21
def _fig_bolt21(it, x0, t0, x1, t1, cap, ext):
    rows = [('Trimodal: precoz', 16.1, 18.5, 17.3, NAVY, '17,3 (1,2) · 45 %'),
            ('Trimodal: intermedio', 24.3, 27.7, 26.0, NAVY, '26,0 (1,7) · 35 %'),
            ('Trimodal: tardío', 35.7, 48.1, 41.9, NAVY, '41,9 (6,2) · 20 %'),
            ('Bimodal: precoz', 15.2, 29.8, 22.5, RED, '22,5 (7,3) · 63 %'),
            ('Bimodal: tardío', 23.9, 57.7, 40.8, RED, '40,8 (16,9) · 37 %'),
            ('Cohortes: primer grupo', 17.2, 20.2, 18.7, TEAL, '18,7 (1,5) · 48,5 %'),
            ('Cohortes: segundo grupo', 24.0, 27.0, 25.5, TEAL, '25,5 (1,5) · 12 %'),
            ('Cohortes: tercer grupo', 27.2, 31.6, 29.4, TEAL, '29,4 (2,2) · 39,5 %')]
    y = P_span(it, x0, x1, t0 + 2, 'Media y DE de cada subgrupo por modelo, años (P1119, tablas 1–3)', rows, 10, 60,
               [10, 20, 30, 40, 50, 60], lw=150, pitch=19.0, rpad=130)
    y = note(it, x0, y + 14, 'Barra: media ± 1 DE; a la derecha, media (DE) y reparto. Modelo trimodal en 14 estudios, '
             'bimodal en 5 y de cohortes en 2. ' + ext[0]['note'], x1)
    rows = [('Solo TB I', '14 estudios: 9 trimodales, 3 bimodales y 2 de cohortes; 97 % de la muestra.', NAVY),
            ('Con TB II', '5 estudios: 3 trimodales y 2 bimodales; 3 % de la muestra.', NAVY),
            ('Región', 'Europa, 11 estudios (8 trimodales y 2 bimodales); Norteamérica, 6 (3 y 3).', NAVY)]
    return P_list(it, x0, x1, y + 14, 'Estudios por diagnóstico y región (P1119)', rows, lw=110, gap=4.0)


rehacer('bolt21', _fig_bolt21, 'Edad de inicio trimodal en 21 estudios (P1119)')


# ================================================================== lebo05
def _fig_lebo05(it, x0, t0, x1, t1, cap, ext):
    rows = [('Distribución', 'Tres subgrupos por análisis de mezclas (Bellivier 2001–03).'),
            ('Agregación familiar', 'Riesgo de 1,1 a 3,9 veces en familiares (Strober 1992).'),
            ('Inicio juvenil (<15)', 'TB en el 18–29,4 % de los familiares, frente al 5–7,4 % (Strober y otros).'),
            ('Hermanos', 'Edad de inicio correlacionada, r 0,42 (Leboyer 1998).'),
            ('Inicio en la infancia', 'Referido por el 20–40 % de los adultos con TB.'),
            ('Comorbilidad juvenil', 'TDAH 60–90 %; disocial hasta el 69 % (TB pediátrico).'),
            ('Genes candidatos', 'APOE ε4 y 5-HTTLPR corto; TH en el tardío. Sin replicar.')]
    y = P_list(it, x0, x1, t0 + 2, 'La edad de inicio frente a los criterios de Kendell (P1120)', rows, lw=140, size=9.0,
               gap=3.0)
    lr = [('Subgrupo precoz (368 TB I)', 28, NAVY, '28 %'), ('Intermedio', 50, NAVY, '50 %'), ('Tardío', 22, NAVY, '22 %'),
          ('Familiares con TB, inicio <15', 29.4, RED, 'hasta 29,4 %'),
          ('Familiares con TB, tardío', 7.4, RED, 'hasta 7,4 %'), ('TDAH en TB pediátrico', 90, OCHRE, '60–90 %')]
    y = P_lolli(it, x0, x1, y + 10, 'Indicadores del inicio precoz (P1120)', lr, 0, 100, P100, suffix=' %', lw=190,
                pitch=14.0, rpad=80)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('lebo05', _fig_lebo05, 'Tres subgrupos por edad de inicio y su validez (P1120)')


# ================================================================== moor03
def _fig_moor03(it, x0, t0, x1, t1, cap, ext):
    rows = [('Pacientes', '129', '148'), ('Mediana del primer ingreso', '27 años', '29 años (p 0,029)'),
            ('Primer ingreso a los 50 o más', '7 (5,4 %)', '23 (15,5 %)'), ('Prueba', 'χ² 7,30', 'p 0,007'),
            ('Sin los mayores de 49', '27,7 años', '28,6 años (n. s.)'),
            ('Familiar 1.er grado TB I / ninguno', '25 años', '28 años (p 0,04)'),
            ('Toda la muestra', 'mediana 28,0', 'media 31,7')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Familiares frente a no familiares (P1123)', ('Familiares', TEAL),
                 ('No familiares', RED), rows, lw=190, pitch=24.0)
    lr = [('No familiares', 15.5, RED, '23 de 148'), ('Familiares', 5.4, TEAL, '7 de 129'),
          ('Toda la muestra', 10.8, NAVY, '30 de 277')]
    y = P_lolli(it, x0, x1, y + 10, 'Primer ingreso a los 50 años o más, % (P1123)', lr, 0, 20, [0, 5, 10, 15, 20],
                suffix=' %', lw=190, pitch=17.0, rpad=80)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('moor03', _fig_moor03, 'Primer ingreso desde los 50 años sin carga familiar (P1123)')


# ================================================================== tundo15
def _fig_tundo15(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Depresivo', BLUE, 'o', True), ('Maníaco', RED, 'o', True), ('Mixto', PURPLE, 'sq', True)]
    rows = [('TB I', [45.3, 91.3, 81.3], '45,3 · 91,3 · 81,3'), ('Trastorno de pánico', [47.7, 26.1, 32.8], '47,7 · 26,1 · 32,8'),
            ('Síntomas psicóticos', [16.1, 46.4, 43.8], '16,1 · 46,4 · 43,8'),
            ('Abuso de sustancias', [9.2, 13.0, 24.6], '9,2 · 13,0 · 24,6'),
            ('Intento de suicidio', [34.3, 18.8, 40.6], '34,3 · 18,8 · 40,6'),
            ('Psicosis en la familia', [1.2, 7.6, 1.7], '1,2 · 7,6 · 1,7'),
            ('Intento, solo TB II', [28.7, 33.3, 66.7], '28,7 · 33,3 · 66,7')]
    y = P_multi(it, x0, x1, t0 + 2, 'Rasgos según el primer episodio, % (P1116, tablas 2 y 3)', s3, rows, 0, 100, P100,
                suffix=' %', lw=150, rpad=120, pitch=17.0, legrow=True, legx=x0 + 162)
    segs = [('Depresivo 67,3 %', 67.3, BLUE), ('Maníaco 17,0 %', 17.0, RED), ('Mixto 15,7 %', 15.7, PURPLE)]
    y = P_stack(it, x0, x1, y + 16, 'Primer episodio en los 407 pacientes, 267 mujeres y 140 varones (P1116, tabla 1)',
                segs, h=22)
    lr = [('Depresivo, mujeres', 74.5, BLUE, '74,5 %'), ('Depresivo, varones', 53.6, BLUE, '53,6 %'),
          ('Maníaco, varones', 28.6, RED, '28,6 %')]
    return P_lolli(it, x0, x1, y + 12, 'Primer episodio según el sexo (P1116)', lr, 0, 100, P100, suffix=' %', lw=150,
                   pitch=15.0, rpad=120)


rehacer('tundo15', _fig_tundo15, 'Inicio depresivo, maníaco o mixto (P1116)')
