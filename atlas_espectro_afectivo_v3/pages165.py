"""Atlas v4.87 · rediseño de láminas del molde antiguo (VI): tipos bipolares, polaridad y rasgos de personalidad.

Usa el mecanismo de pages159 y los paneles de pages160 a pages164. Las cifras y los textos son los de la tabla, las barras
y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, note  # noqa: F401
from pages160 import P_multi, P_forest, P_stack, P_lolli  # noqa: F401
from pages161 import P_gbars, P_matrix  # noqa: F401
from pages162 import FR
from pages163 import P_list
from pages164 import P_matrix3
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY  # noqa: F401


# ================================================================== unityhet
def _fig_unityhet(it, x0, t0, x1, t1, cap, ext):
    rows = [FR('Noruega, gemelos · TB I (P930)', 73, col=NAVY, txt='73 %', shape='o'),
            FR('Noruega · TB I + TB II (P930)', 77, col=NAVY, txt='77 %', shape='o'),
            FR('Noruega · TB I + TB II + ciclotimia (P930)', 71, col=PURPLE, txt='71 %; sin efecto del ambiente compartido',
               shape='o'),
            FR('Suecia, 92.408 gemelos · TB (P714, 2019)', 60.4, 50.3, 70.5, col=RED, txt='60,4 % (50,3–70,5)', shape='o'),
            FR('Suecia, familias · TB (P104, 2015)', 58, col=RED, txt='58 %', shape='o')]
    y = P_forest(it, x0, x1, t0 + 2, 'Heredabilidad del trastorno bipolar según la definición, en porcentaje', rows, 0, 100,
                 [0, 25, 50, 75, 100], lw=250, pitch=30.0, rpad=210, log=False, ref=None)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Unidad', 'Heredabilidad del mismo orden con definiciones estrechas y amplias; concordancia cruzada entre '
             'TB I, TB II y ciclotimia (P930).', TEAL),
            ('Diferencia', 'El TB II difiere del TB I en curso, síntomas y funcionamiento (P848, 2022).', RED)]
    return P_list(it, x0, x1, y + 14, 'Lo que apoya cada lectura', rows, lw=110, gap=6.0)


rehacer('unityhet', _fig_unityhet, 'Un espectro o varios síndromes: la herencia (P930, P714, P104)')


# ================================================================== cleave
def _fig_cleave(it, x0, t0, x1, t1, cap, ext):
    s2 = [('TB I', RED, 'o', True), ('TB II', PURPLE, 'o', True)]
    rows = [('Tiempo sintomático (Judd)', [47.3, 53.9], '47,3 y 53,9'),
            ('Tiempo deprimido (Judd)', [31.9, 50.3], '31,9 y 50,3'),
            ('Intentos de suicidio (2009)', [17.3, 31.5], '17,3 y 31,5'),
            ('Suicidio consumado (2011)', [2.8, 4.2], '2,8 y 4,2'),
            ('Depresión psicótica (2006)', [41, 0], '41 y 0'),
            ('Depresión psicótica (réplica, 2013)', [57, 8], '57 y 8'),
            ('Excluidos por la duración (Sídney)', [46, 77], '46 y 77')]
    y = P_multi(it, x0, x1, t0 + 2, 'Diferencias señaladas en la literatura, % (según P965)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=210, rpad=90, pitch=17.0, legrow=True, legx=x0 + 220)
    y = note(it, x0, y + 8, 'Coste vital en Australia (2013): 160.671 $ en el TB I y 94.401 $ en el TB II. Excluidos: casos con '
             'los demás criterios cumplidos a los que la duración exigida (7 y 4 días) dejaba fuera.', x1)
    lr = [('Probandos con TB II', 6.1, PURPLE, '6,1 %'), ('Probandos con TB I', 1.8, RED, '1,8 %'),
          ('Probandos con depresión unipolar', 0.3, BLUE, '0,3 %'), ('Controles', 0.5, GRAY, '0,5 %')]
    return P_lolli(it, x0, x1, y + 14, 'Riesgo mórbido de TB II en los familiares (Heun y Maier, 1993, según P965)', lr, 0, 8,
                   [0, 2, 4, 6, 8], suffix=' %', lw=210, pitch=15.0, rpad=60)


rehacer('cleave', _fig_cleave, 'TB I frente a TB II: una frontera trazada por el DSM (P965)')


# ================================================================== vieta97
def _fig_vieta97(it, x0, t0, x1, t1, cap, ext):
    s2 = [('TB I (38)', RED, 'o', True), ('TB II (22)', PURPLE, 'o', True)]
    rows = [('Episodios (p 0,001)', [6.3, 12.6], '6,3 y 12,6'), ('Hipomanías', [3.2, 7.0], '3,2 y 7,0'),
            ('Depresiones', [2.6, 5.6], '2,6 y 5,6'), ('Ingresos (p 0,001)', [3.0, 1.0], '3,0 y 1,0')]
    y = P_multi(it, x0, x1, t0 + 2, 'Episodios e ingresos por paciente, media (P966)', s2, rows, 0, 14,
                [0, 2, 4, 6, 8, 10, 12, 14], lw=170, rpad=90, pitch=17.0, legrow=True, legx=x0 + 180)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Síntomas psicóticos (p < 0,001)', [90, 45], '90 y 45'), ('Mujeres', [55, 77], '55 y 77 (n. s.)'),
            ('Patrón estacional', [45, 55], '45 y 55 (n. s.)'), ('Intentos de suicidio', [32, 27], '32 y 27 (n. s.)'),
            ('Ciclación rápida', [13, 23], '13 y 23 (n. s.)'), ('Familiar de primer grado con TB I', [13, 9], '13 y 9 (n. s.)'),
            ('Familiar de primer grado con TB II', [3, 18], '3 y 18 (n. s.)')]
    return P_multi(it, x0, x1, y + 14, 'Psicosis y rasgos sin diferencias significativas, % (P966, tabla 2)', s2, rows, 0, 100,
                   [0, 25, 50, 75, 100], suffix=' %', lw=210, rpad=60, pitch=16.0)


rehacer('vieta97', _fig_vieta97, 'TB I frente a TB II en Barcelona: más episodios, menos psicosis (P966)')


# ================================================================== angst78
def _fig_angst78(it, x0, t0, x1, t1, cap, ext):
    segs = [('Siguen monopolares (161) 79 %', 79.3, BLUE), ('A bipolar 10 %', 9.9, RED),
            ('Esquizoafectiva 6 %', 5.9, PURPLE), ('Recontadas 5 %', 4.9, GRAY)]
    y = P_stack(it, x0, x1, t0 + 2, 'Destino de las 203 depresiones monopolares hasta 1975 (P1071)', segs, h=26)
    y = note(it, x0, y + 6, ext[0]['note'] + ' Recontadas: hipomanía previa, al final del episodio y con fármacos.', x1)
    s2 = [('Episodio 2 o 3', OCHRE), ('Episodio 4 o más', RED)]
    rows = [('Depresión maníaco-depresiva (ICD 296.2)', [4, 13], ['4', '13']),
            ('Melancolía involutiva (ICD 296.0)', [2, 1], ['2', '1']),
            ('Total', [6, 14], ['6 (30 %)', '14 (70 %)'])]
    y = P_gbars(it, x0, x1, y + 12, 'Episodio del viraje a bipolar según el diagnóstico inicial (P1071, tabla 1)', s2, rows,
                0, 15, [0, 5, 10, 15], lw=250, rpad=70, pitch=26.0, bh=9.0)
    lr = [('Tras tres episodios depresivos', 70, OCHRE, '70 %'), ('Tras seis episodios', 83, RED, '83 %')]
    return P_lolli(it, x0, x1, y + 14, 'Bipolares ya reconocidos según el número de episodios (P1071)', lr, 0, 100,
                   [0, 25, 50, 75, 100], suffix=' %', lw=250, pitch=16.0, rpad=60)


rehacer('angst78', _fig_angst78, 'Monopolar, unipolar y bipolar: el cambio de diagnóstico (P1071)')


# ================================================================== marn90i
def _fig_marn90i(it, x0, t0, x1, t1, cap, ext):
    lr = [('Bipolar afectivo', 66.7, RED, '66,7 %'), ('Bipolar esquizoafectivo', 48.2, PURPLE, '48,2 %'),
          ('Unipolar afectivo', 63.2, BLUE, '63,2 %'), ('Unipolar esquizoafectivo', 62.2, TEAL, '62,2 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Adaptación excelente en la WHO/DAS al final (P1072 y P1073)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, pitch=17.0, rpad=60)
    y = note(it, x0, y + 8, 'Polo bipolar: p 0,008. ' + ext[0]['note'], x1)
    cols = [('BP-A', RED), ('BP-SA', PURPLE), ('UP-A', BLUE), ('UP-SA', TEAL)]
    rows = [('Edad de inicio (años)', ['31,1', '29,0', '38,1', '32,2']),
            ('Curso polifásico', ['66,7 %', '75,0 %', '46,1 %', '42,2 %']),
            ('Episodios al año', ['0,23', '0,26', '0,12', '0,14']),
            ('GAS al final', ['85,1', '75,2', '88,3', '77,4'])]
    y = P_matrix3(it, x0, x1, y + 12, 'Curso y resultado por subtipo (A afectivo, SA esquizoafectivo)', cols, rows, lw=150,
                  pitch=24.0)
    return note(it, x0, y - 4, 'Inicio en el polo unipolar: p 0,003; GAS en el polo unipolar: p 0,005. 106 afectivos y 101 '
                'esquizoafectivos.', x1)


rehacer('marn90i', _fig_marn90i, 'Colonia: subtipos afectivo y esquizoafectivo en cada polo (P1072, P1073)')


# ================================================================== marn90iii
def _fig_marn90iii(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Unipolar (121)', BLUE, 'o', True), ('Bipolar (86)', RED, 'o', True)]
    rows = [('Mujeres', [77.7, 58.1], '77,7 y 58,1'), ('Typus melancholicus', [45.8, 19.3], '45,8 y 19,3'),
            ('Pródromos de más de seis meses (p 0,003)', [32.2, 14.0], '32,2 y 14,0'),
            ('Curso polifásico', [44.6, 72.1], '44,6 y 72,1'), ('Pérdida de autonomía', [7.1, 21.1], '7,1 y 21,1'),
            ('Desarrollo social esperado', [82.6, 69.8], '82,6 y 69,8')]
    y = P_multi(it, x0, x1, t0 + 2, 'Perfil, curso y resultado, % (P1074)', s2, rows, 0, 100, [0, 25, 50, 75, 100],
                suffix=' %', lw=230, rpad=90, pitch=16.0, legrow=True, legx=x0 + 240)
    rows = [('Edad de inicio (años)', [35.9, 29.7], '35,9 y 29,7'),
            ('Ciclo medio (meses; p < 0,001)', [37.4, 20.6], '37,4 y 20,6'),
            ('Inactividad final (años; p 0,002)', [16.0, 11.9], '16,0 y 11,9'),
            ('Episodios (media)', [3.4, 5.4], '3,4 y 5,4')]
    y = P_multi(it, x0, x1, y + 18, 'Tiempos y episodios (P1074, tablas 1, 2 y 4)', s2, rows, 0, 40,
                [0, 10, 20, 30, 40], lw=230, rpad=90, pitch=16.0)
    return note(it, x0, y + 8, 'Episodios al año: 0,13 y 0,25 (p < 0,001). Curso polifásico por subtipo: 75,0 % en el bipolar '
                'esquizoafectivo, 66,7 % en el bipolar afectivo, 46,1 % en el unipolar afectivo y 42,2 % en el unipolar '
                'esquizoafectivo. ' + ext[0]['note'], x1)


rehacer('marn90iii', _fig_marn90iii, 'Colonia: unipolar y bipolar, dos grupos voluminosos (P1074)')


# ================================================================== bencont05
def _fig_bencont05(it, x0, t0, x1, t1, cap, ext):
    lr = [('Depresión mixta en el TB II', 60, PURPLE, '≈ 60 %'), ('Depresión mixta en el TDM', 30, BLUE, '≈ 30 %'),
          ('TDM sin rasgos bipolares', 30, GRAY, '≈ 30 %'), ('Hipomanía disfórica', 15, RED, '≈ 15 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Cifras aproximadas de la revisión, deprimidos ambulatorios (P1075)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=190, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Líneas 1 y 2', 'Mixtos e hipomanía disfórica; TDM en familias bipolares.', PURPLE),
            ('Líneas 3 y 4', 'Sin zona de rareza; TDM con rasgos bipolares.', PURPLE),
            ('Líneas 5 a 7', 'Virajes; síntomas y factores hipomaníacos en el TDM.', PURPLE),
            ('Líneas 8 y 9', 'Recurrencia; predominio depresivo en el TB.', PURPLE)]
    return P_list(it, x0, x1, y + 14, 'Las nueve líneas de continuidad (P1075)', rows, lw=120, gap=5.0)


rehacer('bencont05', _fig_bencont05, 'TDM y TB: nueve argumentos a favor del continuo (P1075)')


# ================================================================== akis95
def _fig_akis95(it, x0, t0, x1, t1, cap, ext):
    segs = [('Siguen unipolares 87,5 %', 87.5, BLUE), ('TB II 8,6 %', 8.6, PURPLE), ('TB I 3,9 %', 3.9, RED)]
    y = P_stack(it, x0, x1, t0 + 2, 'Cambio de polaridad en 559 depresiones mayores durante hasta 11 años (P969)', segs, h=24)
    s2 = [('Conversores al TB II (48)', PURPLE, 'o', True), ('Siguen unipolares', BLUE, 'o', False)]
    rows = [('Casado o en pareja al ingreso', [31.2, 50.9], '31,2 y 50,9'),
            ('Separado, viudo o divorciado', [33.3, 20.9], '33,3 y 20,9'), ('Nunca casado', [35.4, 28.1], '35,4 y 28,1'),
            ('Mal ajuste laboral o académico', [37.5, 23.9], '37,5 y 23,9')]
    y = P_multi(it, x0, x1, y + 14, 'Conversores al TB II frente a los que siguieron unipolares, % (P969)', s2, rows, 0, 60,
                [0, 20, 40, 60], suffix=' %', lw=200, rpad=90, pitch=17.0, legrow=True, legx=x0 + 210)
    y = note(it, x0, y + 8, 'Primer episodio depresivo a los 25,4 frente a 31,3 años; psicopatología miscelánea (SADS), 26,2 '
             'frente a 24,2.', x1)
    s2 = [('Sensibilidad', RED, 'o', True), ('Especificidad', BLUE, 'o', False)]
    rows = [('Tres factores juntos (23 ítems)', [90.7, 44.9], '90,7 y 44,9'),
            ('Labilidad: nueve ítems a la vez', [42, 86], '42 y 86')]
    y = P_multi(it, x0, x1, y + 14, 'Predicción del viraje al TB II (P969)', s2, rows, 0, 100, [0, 25, 50, 75, 100],
                suffix=' %', lw=200, rpad=90, pitch=17.0)
    return note(it, x0, y + 6, ext[0]['note'], x1)


rehacer('akis95', _fig_akis95, 'Del TDM al TB II: quién cambia de polaridad en 11 años (P969)')


# ================================================================== akis06
_S4 = [('TB I', RED, 'o', True), ('TB II', PURPLE, 'o', True), ('Unipolar', BLUE, 'o', True), ('Control', GRAY, 'o', False)]


def _fig_akis06(it, x0, t0, x1, t1, cap, ext):
    rows = [('Labilidad (de 15)', [5.8, 10.1, 7.0, 2.9], '5,8 · 10,1 · 7,0 · 2,9'),
            ('Energía-asertividad (de 11)', [3.6, 4.6, 3.4, 2.8], '3,6 · 4,6 · 3,4 · 2,8'),
            ('Sensibilidad-rumiación (de 12)', [5.5, 7.9, 7.0, 3.8], '5,5 · 7,9 · 7,0 · 3,8')]
    y = P_multi(it, x0, x1, t0 + 2, 'Ítems marcados de cada factor, media (P970, tabla 4)', _S4, rows, 0, 15,
                [0, 3, 6, 9, 12, 15], lw=190, rpad=130, pitch=20.0, legrow=True, legx=x0 + 200)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Cambios de humor sin saber por qué', [33.3, 66.7, 39.7, 6.5], '33,3 · 66,7 · 39,7 · 6,5'),
            ('Altibajos frecuentes del ánimo', [37.8, 73.4, 45.0, 10.7], '37,8 · 73,4 · 45,0 · 10,7'),
            ('Ánimo bastante uniforme', [67.8, 45.1, 61.2, 96.4], '67,8 · 45,1 · 61,2 · 96,4')]
    y = P_multi(it, x0, x1, y + 14, 'Tres ítems de labilidad, % que los marca (P970)', _S4, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=190, rpad=130, pitch=20.0)
    return note(it, x0, y + 8, '98 TB I, 64 TB II y 251 unipolares recuperados, y 617 personas de comparación sin '
                'diagnóstico.', x1)


rehacer('akis06', _fig_akis06, 'Temperamento en eutimia: TB I, TB II y unipolar (P970)')


# ================================================================== shap15
def _fig_shap15(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Control', GRAY, 'o', False), ('TDM', BLUE, 'o', True), ('TB', RED, 'o', True)]
    rows = [('SCS, autoconciencia pública', [19.46, 19.87, 22.30], '19,46 · 19,87 · 22,30'),
            ('RPAS, centrada en la emoción', [14.11, 14.44, 16.13], '14,11 · 14,44 · 16,13'),
            ('RPAS, amortiguación', [13.89, 15.13, 15.84], '13,89 · 15,13 · 15,84')]
    y = P_multi(it, x0, x1, t0 + 2, 'Medias por grupo (P1085, tabla 2)', s3, rows, 10, 25, [10, 15, 20, 25], lw=200,
                rpad=130, pitch=19.0, legrow=True, legx=x0 + 210)
    y = note(it, x0, y + 8, 'DEQ, autocrítica (puntuación tipificada): −0,35, −0,13 y 0,18.', x1)
    lr = [('SCS, autoconciencia pública', 0.69, RED, '0,69 (p 0,01)'), ('RPAS, emoción', 0.66, RED, '0,66 (p 0,03)'),
          ('WASSUP, metas familiares', 0.64, GRAY, '0,64'), ('RPAS, amortiguación', 0.63, GRAY, '0,63'),
          ('DEQ, autocrítica', 0.63, GRAY, '0,63'), ('RRS, reflexión', 0.60, GRAY, '0,60')]
    y = P_lolli(it, x0, x1, y + 14, 'Área bajo la curva, TDM frente a TB (P1085, tabla 4)', lr, 0.5, 0.8,
                [0.5, 0.6, 0.7, 0.8], lw=200, pitch=16.0, rpad=110, ref=0.5)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('shap15', _fig_shap15, 'Estilos cognitivos en jóvenes eutímicos: bipolar frente a unipolar (P1085)')


# ================================================================== henna13
def _fig_henna13(it, x0, t0, x1, t1, cap, ext):
    s4 = [('TB (54)', RED, 'o', True), ('Unipolar (25)', BLUE, 'o', True), ('Familiares (14)', OCHRE, 'o', False),
          ('Controles (136)', GRAY, 'o', False)]
    rows = [('Motora', [26.1, 22.8, 19.7, 19.4], '26,1 · 22,8 · 19,7 · 19,4'),
            ('Atencional', [21.1, 19.0, 19.8, 14.0], '21,1 · 19,0 · 19,8 · 14,0'),
            ('No planificación', [26.6, 25.7, 15.0, 19.7], '26,6 · 25,7 · 15,0 · 19,7')]
    y = P_multi(it, x0, x1, t0 + 2, 'Subescalas del BIS-11A por grupo (P1086, tabla 1)', s4, rows, 10, 30,
                [10, 15, 20, 25, 30], lw=150, rpad=150, pitch=22.0, legrow=True, legx=x0 + 160)
    lr = [('Bipolar (54)', 73.9, RED, '73,9'), ('Unipolar (25)', 67.4, BLUE, '67,4'),
          ('Familiares no afectados (14)', 54.6, OCHRE, '54,6'), ('Controles sanos (136)', 53.2, GRAY, '53,2')]
    y = P_lolli(it, x0, x1, y + 20, 'Puntuación total del BIS-11A (P1086)', lr, 30, 120, [30, 60, 90, 120], lw=190,
                pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('henna13', _fig_henna13, 'Impulsividad rasgo en eutimia: bipolar, unipolar y familiares (P1086)')


# ================================================================== bagby97
def _fig_bagby97(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Unipolar recuperado (62)', BLUE, 'o', True), ('Bipolar eutímico (34)', RED, 'o', True),
          ('Esquizofrenia residual (41)', PURPLE, 'o', False)]
    rows = [('Neuroticismo', [62.5, 59.3, 66.3], '62,5 · 59,3 · 66,3'),
            ('Extraversión', [44.4, 48.2, 44.0], '44,4 · 48,2 · 44,0'),
            ('Emociones positivas (E6)', [41.8, 49.4, 47.3], '41,8 · 49,4 · 47,3'),
            ('Apertura', [52.3, 57.0, 48.8], '52,3 · 57,0 · 48,8')]
    y = P_multi(it, x0, x1, t0 + 2, 'Puntuaciones T por diagnóstico (P1087, tabla 2); la línea marca la media normativa', s3,
                rows, 35, 70, [35, 40, 45, 50, 55, 60, 65, 70], lw=170, rpad=130, pitch=30.0, legrow=True,
                legx=x0 + 180, ref=50)
    y = note(it, x0, y + 8, ext[0]['note'] + ' Emociones positivas, unipolar frente a bipolar: F\u00a04,48; p\u00a0<\u00a00,01.', x1)
    rows = [('Neuroticismo', 'Cerca de una desviación típica sobre la norma en los tres grupos, sin diferencias.', NAVY),
            ('Emociones positivas', 'Más bajas en el unipolar; explican un 6 % más de varianza que la HRSD residual.', BLUE)]
    return P_list(it, x0, x1, y + 14, 'Lo que separa y lo que no', rows, lw=150, gap=6.0)


rehacer('bagby97', _fig_bagby97, 'Cinco factores de personalidad: unipolar, bipolar y esquizofrenia (P1087)')


# ================================================================== jab14
def _fig_jab14(it, x0, t0, x1, t1, cap, ext):
    s2 = [('IAT (D)', NAVY, 'sq', True), ('Discrepancia', RED, 'o', False)]
    rows = [('Controles (387)', [0.43, 0.29], 'explícita 2,87'), ('Unipolar remitido (966)', [0.27, 0.05], 'explícita 1,81'),
            ('Bipolar remitido (55)', [0.38, 0.00], 'explícita 1,73'),
            ('Unipolar sintomático (270)', [0.08, 0.61], 'explícita 0,14'),
            ('Bipolar sintomático (32)', [0.04, 0.95], 'explícita 0,51')]
    y = P_multi(it, x0, x1, t0 + 2, 'Autoimagen por grupo (P1088, tabla 1)', s2, rows, 0, 1, [0, 0.25, 0.5, 0.75, 1],
                lw=180, rpad=110, pitch=19.0, legrow=True, legx=x0 + 190)
    lr = [('Controles', 0.25, TEAL, '0,25'), ('Unipolar remitido', 0.28, TEAL, '0,28'),
          ('Bipolar remitido', 0.01, RED, '0,01'), ('Unipolar sintomático', 0.35, TEAL, '0,35'),
          ('Bipolar sintomático', 0.19, RED, '0,19')]
    y = P_lolli(it, x0, x1, y + 20, 'Correlación entre autoimagen implícita y explícita, r (P1088)', lr, 0, 0.5,
                [0, 0.1, 0.2, 0.3, 0.4, 0.5], lw=180, pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('jab14', _fig_jab14, 'Autoimagen implícita y explícita en la cohorte NESDA (P1088)')


# ================================================================== dell02
def _fig_dell02(it, x0, t0, x1, t1, cap, ext):
    s4 = [('Manía (55)', RED, 'o', True), ('Mixta (62)', PURPLE, 'o', True), ('Depresión TB (30)', BLUE, 'o', True),
          ('Depresión UP (30)', TEAL, 'o', False)]
    rows = [('Trastorno mental', [3.5, 2.9, 2.3, 2.1], '3,5 · 2,9 · 2,3 · 2,1'),
            ('Beneficio del tratamiento', [3.4, 2.7, 2.3, 2.2], '3,4 · 2,7 · 2,3 · 2,2'),
            ('Consecuencias sociales', [3.8, 2.7, 2.4, 1.9], '3,8 · 2,7 · 2,4 · 1,9'),
            ('Delirios (sin diferencia)', [4.1, 3.8, 3.1, 3.3], '4,1 · 3,8 · 3,1 · 3,3')]
    y = P_multi(it, x0, x1, t0 + 2, 'Falta de conciencia actual, SUMD de 1 a 5; más alto, peor insight (P1089)', s4, rows, 1,
                5, [1, 2, 3, 4, 5], lw=170, rpad=140, pitch=21.0, legrow=True, legx=x0 + 180)
    lr = [('Manía (55)', 28.3, RED, '28,3'), ('Manía mixta (62)', 29.9, PURPLE, '29,9'),
          ('Depresión bipolar (30)', 31.4, BLUE, '31,4'), ('Depresión unipolar (30)', 38.3, TEAL, '38,3')]
    y = P_lolli(it, x0, x1, y + 20, 'Funcionamiento global al alta, GAF (P1089)', lr, 0, 100, [0, 25, 50, 75, 100], lw=170,
                pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('dell02', _fig_dell02, 'Conciencia de enfermedad según la fase: manía, mixta y depresión (P1089)')


# ================================================================== perugi98
def _fig_perugi98(it, x0, t0, x1, t1, cap, ext):
    segs = [('TB II 32,6 %', 32.6, PURPLE), ('Blando ciclotímico 29,1 %', 29.1, OCHRE), ('Blando hipertímico 10,5 %', 10.5, RED),
            ('Unipolar estricto 27,9 %', 27.9, BLUE)]
    y = P_stack(it, x0, x1, t0 + 2, 'Diagnóstico en las 86 depresiones atípicas (P1059)', segs, h=26)
    s3 = [('Unipolar (24)', BLUE, 'o', True), ('Blando (34)', OCHRE, 'o', True), ('TB II (28)', PURPLE, 'o', True)]
    rows = [('Historia familiar de TB', [0, 20.6, 21.4], '0 · 20,6 · 21,4'),
            ('Fobia social', [54.2, 20.6, 21.4], '54,2 · 20,6 · 21,4'),
            ('Personalidad evitativa', [87.5, 44.1, 60.7], '87,5 · 44,1 · 60,7'),
            ('Personalidad histriónica', [0, 32.4, 21.4], '0 · 32,4 · 21,4')]
    y = P_multi(it, x0, x1, y + 14, 'Rasgos que separaron los tres grupos, % (P1059, tablas 1 y 2)', s3, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=180, rpad=120, pitch=22.0, legrow=True, legx=x0 + 190)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('perugi98', _fig_perugi98, 'Depresión atípica y TB II blando en Pisa (P1059)')
