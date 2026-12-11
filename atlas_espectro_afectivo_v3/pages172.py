"""Atlas v4.94 · rediseño de láminas del molde antiguo (XIII): manía juvenil y su medida, pródromos del primer
episodio, depresión de inicio juvenil y estadios clínicos con sus consecuencias terapéuticas.

Usa el mecanismo de pages159 y los paneles de pages160 a pages170. Las cifras y los textos son los de la tabla, las
barras y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, note  # noqa: F401
from pages160 import P_multi, P_lolli, P_forest, P_stack  # noqa: F401
from pages162 import FR
from pages163 import P_list
from pages164 import P_vtime
from pages167 import P_span
from pages170 import P_rows100
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, GRAY  # noqa: F401

P100 = [0, 25, 50, 75, 100]


# ================================================================== biedcd18
def _fig_biedcd18(it, x0, t0, x1, t1, cap, ext):
    s2 = [('TB I remitido (85)', TEAL, 'o', True), ('TB I persistente (91)', RED, 'o', True)]
    rows = [('Al inicio', [45, 58], '45 y 58 %'), ('En el año previo al seguimiento', [9, 29], '9 y 29 %')]
    y = P_multi(it, x0, x1, t0 + 2, 'Trastorno de conducta o antisocial según la evolución del TB I, % (P1028)', s2, rows,
                0, 100, P100, suffix=' %', lw=200, rpad=90, pitch=24.0, legrow=True, legx=x0 + 212)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    lr = [('Muestra basal (240)', 53, NAVY, '53 %'), ('Seguidos y analizables (176)', 19, NAVY, '19 %')]
    y = P_lolli(it, x0, x1, y + 14, 'Trastorno de conducta o antisocial en toda la muestra, % (P1028)', lr, 0, 100, P100,
                suffix=' %', lw=200, pitch=20.0, rpad=90)
    return note(it, x0, y + 8, 'De los 176 analizables, el TB I persistía en el 52 % (40 % completo y 12 % subumbral) '
                'tras 6,6 años de media.', x1)


rehacer('biedcd18', _fig_biedcd18, 'TB I infantil y trastorno de conducta: remiten juntos (P1028)')


# ================================================================== ymrsyouth
def _fig_ymrsyouth(it, x0, t0, x1, t1, cap, ext):
    lr = [('TB I (39)', 14.4, RED, '14,4'), ('TB II (84)', 13.8, OCHRE, '13,8'),
          ('TDM con rasgos (53)', 14.3, PURPLE, '14,3'), ('TDM (422)', 8.2, BLUE, '8,2')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Puntuación total de la YMRS al ingreso, media (P961)', lr, 0, 20, [0, 5, 10, 15, 20],
                lw=170, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    s4 = [('TB I', RED, 'o', True), ('TB II', OCHRE, 'o', True), ('TDM', BLUE, 'sq', True),
          ('TDM con rasgos', PURPLE, 'o', False)]
    rows = [('Actividad motora', [1.30, 1.33, 0.78, 0.75], '1,30 · 1,33 · 0,78 · 0,75'),
            ('Hipersexualidad', [0.44, 0.31, 0.12, 0.06], '0,44 · 0,31 · 0,12 · 0,06'),
            ('Ánimo elevado', [0.87, 1.68, 0.81, 0.53], '0,87 · 1,68 · 0,81 · 0,53'),
            ('Menos necesidad de sueño', [1.15, 1.26, 0.76, 1.02], '1,15 · 1,26 · 0,76 · 1,02'),
            ('Habla', [1.28, 1.90, 0.75, 1.09], '1,28 · 1,90 · 0,75 · 1,09')]
    y = P_multi(it, x0, x1, y + 14, 'Ítems de la YMRS al ingreso, media (P961)', s4, rows, 0, 2, [0, 0.5, 1, 1.5, 2],
                lw=170, rpad=150, pitch=18.0, legrow=True, legx=x0 + 182)
    return note(it, x0, y + 8, 'Con un umbral de 13 en la YMRS, sensibilidad de 0,57 y especificidad de 0,78 (área '
                'bajo la curva de 0,72).', x1)


rehacer('ymrsyouth', _fig_ymrsyouth, 'Síntomas maníacos subumbrales en adolescentes deprimidos (P961)')


# ================================================================== ymrspar
def _fig_ymrspar(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Padres', OCHRE, 'o', True), ('Clínico', NAVY, 'o', False)]
    rows = [('TB I (39)', [25.40, 26.82], '25,40 y 26,82'), ('Otros TB (19)', [20.21, 14.58], '20,21 y 14,58'),
            ('Conducta disruptiva (18)', [13.44, 0.16], '13,44 y 0,16'), ('Depresión (31)', [11.11, 0.89], '11,11 y 0,89'),
            ('Sin estos diagnósticos (10)', [10.75, 0.00], '10,75 y 0,00')]
    y = P_multi(it, x0, x1, t0 + 2, 'YMRS total por grupo diagnóstico, media (P1016, tabla 2)', s2, rows, 0, 30,
                [0, 10, 20, 30], lw=170, rpad=110, pitch=18.0, legrow=True, legx=x0 + 182)
    lr = [('Irritabilidad', 1.67, OCHRE, '1,67'), ('Agresividad', 1.48, OCHRE, '1,48'),
          ('Introspección', 0.83, OCHRE, '0,83'), ('Aspecto', 0.71, OCHRE, '0,71'), ('Contenido', 0.56, OCHRE, '0,56'),
          ('Habla', 0.45, OCHRE, '0,45')]
    y = P_lolli(it, x0, x1, y + 16, 'Puntos de más de los padres sobre el clínico, por ítem (P1016, tabla 1)', lr, 0, 2,
                [0, 0.5, 1, 1.5, 2], lw=170, pitch=16.0, rpad=110)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('ymrspar', _fig_ymrspar, 'YMRS en niños y adolescentes: padres frente a clínicos (P1016)')


# ================================================================== pedmrs
def _fig_pedmrs(it, x0, t0, x1, t1, cap, ext):
    rows = [FR('0 (muy bajo)', 0.01, col=TEAL, txt='0,01 · S 100 % · E 0 %'),
            FR('1 a 4,9 (bajo)', 0.16, col=TEAL, txt='0,16 · S 100 % · E 21 %'),
            FR('5 a 9,9 (bajo a neutro)', 0.56, col=TEAL, txt='0,56 · S 94 % · E 54 %'),
            FR('10 a 14,9 (neutro)', 1.55, col=GRAY, txt='1,55 · S 78 % · E 78 %'),
            FR('15 a 17,9 (alto)', 2.67, col=RED, txt='2,67 · S 56 % · E 90 %'),
            FR('18 a 30 (muy alto)', 7.25, col=RED, txt='7,25 · S 39 % · E 95 %')]
    y = P_forest(it, x0, x1, t0 + 2, 'P-GBI-10: razón de verosimilitud por tramo de puntuación (P1018, tabla 4)', rows,
                 0.01, 10, [0.01, 0.1, 1, 10], lw=150, pitch=18.0, rpad=150)
    y = note(it, x0, y + 12, 'S y E: sensibilidad y especificidad en el límite inferior de cada tramo.', x1)
    lr = [('Actividad aumentada', 0.94, NAVY, '0,92–0,94'), ('Energía inusual', 0.89, NAVY, '0,87–0,89'),
          ('Ánimo elevado', 0.85, NAVY, '0,84–0,85'), ('Alucinaciones', 0.68, NAVY, '0,55–0,68'),
          ('Irritabilidad', 0.64, NAVY, '0,55–0,64')]
    rows2 = [(lab, float(t.split('–')[0].replace(',', '.')), v, None, c, t) for lab, v, c, t in lr]
    y = P_span(it, x0, x1, y + 14, 'K-SADS-MRS: correlación de cada ítem con el total, r (P1017)', rows2, 0, 1,
               [0, 0.25, 0.5, 0.75, 1], lw=150, pitch=19.0, rpad=150)
    return note(it, x0, y + 14, 'Intervalo entre los dos evaluadores. Los delirios no se correlacionaron con el total '
                '(−0,06 a 0,03).', x1)


rehacer('pedmrs', _fig_pedmrs, 'Dos escalas pediátricas: K-SADS-MRS y P-GBI-10 (P1017, P1018)')


# ================================================================== kling18
def _fig_kling18(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Moderado (34)', BLUE, 'o', True), ('Grave (13)', RED, 'o', True)]
    rows = [('Activación psicomotora', [2.97, 9.54], '2,97 y 9,54'), ('Autoestima inflada', [0.91, 3.23], '0,91 y 3,23'),
            ('Ánimo depresivo', [16.29, 16.92], '16,29 y 16,92'), ('Episodios depresivos', [1.71, 2.92], '1,71 y 2,92')]
    y = P_multi(it, x0, x1, t0 + 2, 'Moderado frente a grave, puntuaciones medias (P1082)', s2, rows, 0, 20,
                [0, 5, 10, 15, 20], lw=170, rpad=100, pitch=20.0, legrow=True, legx=x0 + 182)
    s3 = [('Mínimo (31)', TEAL, 'o', False), ('Moderado (34)', BLUE, 'o', True), ('Grave (13)', RED, 'o', True)]
    rows = [('Neuroticismo', [71.7, 82.0, 107.2], '71,7 · 82,0 · 107,2'), ('GAF', [91.5, 82.5, 77.7], '91,5 · 82,5 · 77,7')]
    y = P_multi(it, x0, x1, y + 24, 'Neuroticismo y funcionamiento por conglomerado (P1082)', s3, rows, 60, 120,
                [60, 80, 100, 120], lw=170, rpad=100, pitch=22.0, legrow=True, legx=x0 + 182)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('kling18', _fig_kling18, 'Depresión remitida con síntomas maníacos de por vida (P1082)')


# ================================================================== yang23
def _fig_yang23(it, x0, t0, x1, t1, cap, ext):
    lr = [('Estados Unidos', 73, NAVY, '73'), ('Australia', 32, NAVY, '32'), ('Inglaterra', 24, NAVY, '24'),
          ('China', 22, NAVY, '22')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Publicaciones por país, 2004–2023 (P1083)', lr, 0, 80, [0, 20, 40, 60, 80], lw=150,
                pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Clínica', 'Comorbilidad, autolesiones y síntomas maníacos subumbrales; poca especificidad.', PURPLE),
            ('Genética', 'Heredabilidad del TB del 60–80 % y del TDM del 30–50 %; el PRS bipolar predice la '
             'transición.', TEAL),
            ('Neuroimagen', 'Menor actividad del cingulado anterior en tareas emocionales en el TB.', BLUE),
            ('Sangre', 'PCR e IL-6 más altas en el TB de primer episodio (35 frente a 29).', RED)]
    return P_list(it, x0, x1, y + 14, 'Lo que propone cada frente (P1083)', rows, lw=120, gap=5.0)


rehacer('yang23', _fig_yang23, 'Bipolar o unipolar en la adolescencia: veinte años de estudios (P1083)')


# ================================================================== egel00
def _fig_egel00(it, x0, t0, x1, t1, cap, ext):
    lr = [('Ánimo deprimido', 53, BLUE, '53 % · 77 % episódico'), ('Más energía', 47, RED, '47 % · 78 % episódico'),
          ('Menos energía', 38, BLUE, '38 %'), ('Ira descontrolada', 38, PURPLE, '38 % · igual por sexo'),
          ('Irritabilidad', 33, PURPLE, '33 % · 79 % episódico'), ('Exceso de conducta', 28, RED, '28 % · más en varones'),
          ('Llanto', 26, BLUE, '26 % · más en mujeres'), ('Grandiosidad', 17, RED, '17 % · solo en varones')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Síntomas previos al TB I, % de 58 pacientes (P1125, tabla 1)', lr, 0, 100, P100,
                suffix=' %', lw=150, pitch=18.0, rpad=40)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Varones', 'Más grandiosidad y exceso de conducta.', RED),
            ('Mujeres', 'Más llanto, rasgos obsesivos y terquedad.', BLUE),
            ('Ambos', 'Los síntomas más comunes no difirieron por sexo.', NAVY)]
    return P_list(it, x0, x1, y + 14, 'Diferencias por sexo (P1125)', rows, lw=100, gap=5.0)


rehacer('egel00', _fig_egel00, 'Lo que precedió al TB I en las historias de primer ingreso (P1125)')


# ================================================================== corr14r
def _fig_corr14r(it, x0, t0, x1, t1, cap, ext):
    lr = [('Peor rendimiento escolar o laboral', 65.4, GRAY, '65,4'), ('Irritabilidad', 61.5, RED, '61,5'),
          ('Pensamiento acelerado', 59.6, RED, '59,6'), ('Labilidad del ánimo', 57.7, GRAY, '57,7'),
          ('Ánimo deprimido', 53.8, BLUE, '53,8'), ('Inatención', 51.9, PURPLE, '51,9'),
          ('Más energía o actividad', 50.0, RED, '50,0')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Síntomas prodrómicos más frecuentes, % de 52 (P1126)', lr, 0, 100, P100,
                suffix=' %', lw=190, pitch=15.0, rpad=40)
    y = note(it, x0, y + 8, 'Rojo: maníaco subumbral; azul: depresivo; morado: maníaco o depresivo; gris: inespecífico.',
             x1)
    segs = [('Gradual y lento, 59,6 %', 59.6, NAVY), ('Gradual con deterioro rápido, 28,8 %', 28.8, BLUE),
            ('Rápido, 11,5 %', 11.5, RED)]
    y = P_stack(it, x0, x1, y + 14, 'Forma de inicio del pródromo, % de 52 (P1126)', segs, h=22)
    lr = [('Al menos 1 síntoma específico', 84.6, RED, '84,6 % · 9,5 meses'),
          ('Al menos 2 específicos', 48.1, RED, '48,1 % · 3,5 meses'),
          ('Al menos 3 específicos', 26.9, RED, '26,9 % · 3,0 meses')]
    y = P_lolli(it, x0, x1, y + 14, 'Síntomas maníacos específicos y duración media (P1126)', lr, 0, 100, P100,
                suffix=' %', lw=190, pitch=15.0, rpad=40)
    return y


rehacer('corr14r', _fig_corr14r, 'Tipo y duración del pródromo de la primera manía juvenil (P1126)')


# ================================================================== corr14p
def _fig_corr14p(it, x0, t0, x1, t1, cap, ext):
    lr = [('Alfa, índice maníaco', 0.87, TEAL, '0,87'), ('Alfa, índice depresivo', 0.89, TEAL, '0,89'),
          ('Alfa, índice general', 0.74, TEAL, '0,74'), ('CCI, total', 0.939, NAVY, '0,939'),
          ('ρ maníaco con YMRS', 0.52, RED, '0,52'), ('ρ depresivo con MADRS', 0.69, BLUE, '0,69')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Fiabilidad y validez, coeficientes (P1127)', lr, 0, 1, [0, 0.25, 0.5, 0.75, 1],
                lw=170, pitch=16.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Depresión del espectro (77)', 'Referencia.', BLUE),
            ('Trastorno afectivo NOS (27)', 'Índice maníaco mayor.', PURPLE),
            ('TB no especificado (14)', 'Índice maníaco mayor.', RED),
            ('TB I, TB II o ciclotimia (11)', 'Total e índice maníaco mayores.', RED),
            ('Trastornos no afectivos (34)', 'Total menor.', GRAY),
            ('Controles sanos (42)', 'Todos los índices menores.', TEAL)]
    return P_list(it, x0, x1, y + 14, 'Grupos estudiados y qué separó la escala (P1127)', rows, lw=190, gap=4.0)


rehacer('corr14p', _fig_corr14p, 'BPSS-P: la primera entrevista prospectiva del pródromo bipolar (P1127)')


# ================================================================== zesch13
def _fig_zesch13(it, x0, t0, x1, t1, cap, ext):
    s2 = [('(Hipo)manía (9)', RED, 'o', True), ('Depresión (33)', BLUE, 'o', True)]
    rows = [('Pródromo, al menos 1 síntoma', [3.1, 10.3], '3,1 y 10,3'),
            ('Pródromo, 3 o más síntomas', [1.7, 7.3], '1,7 y 7,3'),
            ('Comienzo de los síntomas maníacos', [1.3, 4.1], '1,3 y 4,1'),
            ('Comienzo de todos los síntomas', [1.5, 4.3], '1,5 y 4,3')]
    y = P_multi(it, x0, x1, t0 + 2, 'Duración y comienzo por polo del primer episodio, meses (P1128)', s2, rows, 0, 12,
                [0, 3, 6, 9, 12], lw=200, rpad=90, pitch=19.0, legrow=True, legx=x0 + 212)
    y = note(it, x0, y + 8, 'Entre paréntesis, pacientes cuyo primer episodio fue de cada polo. Gravedad y frecuencia de '
             'los síntomas, iguales. Pródromo: p 0,001 con un síntoma y p < 0,001 con tres.', x1)
    lr = [('Manía: mucha energía', 85.7, RED, '85,7'), ('Manía: agitación', 78.6, RED, '78,6'),
          ('Manía: verborrea', 76.2, RED, '76,2'), ('Depresión: ánimo deprimido', 83.0, BLUE, '83,0'),
          ('Depresión: menos vitalidad', 81.0, BLUE, '81,0'), ('Depresión: agotamiento', 78.6, BLUE, '78,6')]
    return P_lolli(it, x0, x1, y + 14, 'Síntomas prodrómicos más frecuentes antes de cada polo, % (P1128)', lr, 0, 100,
                   P100, suffix=' %', lw=200, pitch=15.0, rpad=90)


rehacer('zesch13', _fig_zesch13, 'Pródromo antes de la (hipo)manía y antes de la depresión (P1128)')


# ================================================================== akis95j
def _fig_akis95j(it, x0, t0, x1, t1, cap, ext):
    lr = [('Conversión de 79 niños deprimidos (Geller 1994)', 32, RED, '32'),
          ('Inicio insidioso, 68 jóvenes (Akiskal 1985)', 32, OCHRE, '32'),
          ('Enfermaron en 3 años, mismos 68', 17, OCHRE, '17'),
          ('Inicio prepuberal, mismos 68', 15, OCHRE, '15'),
          ('Hijos con espectro afectivo (LaRoche 1987)', 24, PURPLE, '24'),
          ('Distimia hacia bipolaridad (varias series)', 33, BLUE, 'cerca de 33')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Desenlaces bipolares citados, % (P1129)', lr, 0, 100, P100, suffix=' %', lw=250,
                pitch=16.0, rpad=70)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    ser = [('TB I', RED), ('TB II', OCHRE), ('Depresión doble', BLUE), ('Sin cambio', GRAY)]
    rows = [('Distimia, 12 jóvenes', [0, 16.7, 50, 33.3]), ('Ciclotimia, 10 jóvenes', [40, 40, 0, 20])]
    y = P_rows100(it, x0, x1, y + 14, 'Evolución de la distimia y la ciclotimia juveniles (Akiskal 1985, P1129)', ser,
                  rows, lw=150, pitch=24.0)
    return note(it, x0, y + 2, 'Distimia: 6 con depresión doble, 2 con TB II y 4 sin cambio. Ciclotimia: 4 con TB I, 4 '
                'con TB II y 2 sin cambio. Según Akiskal (1983), todos los de primera depresión antes de los 18 años '
                'viraron.', x1)


rehacer('akis95j', _fig_akis95j, '¿Son prebipolares las depresiones de inicio juvenil? (P1129)')


# ================================================================== berk14
def _fig_berk14(it, x0, t0, x1, t1, cap, ext):
    rows = [('0', 'Riesgo, sin síntomas.', 'Alfabetización y autoayuda.', TEAL),
            ('1a', 'Síntomas leves o inespecíficos.', 'Psicoeducación familiar y TCC.', TEAL),
            ('1b', 'Pródromo, ultraalto riesgo.', 'Lo anterior y tratar el episodio.', TEAL),
            ('2', 'Primer episodio umbral.', 'Gestión de casos y psicoterapia.', OCHRE),
            ('3a', 'Recurrencia subumbral.', 'Mantener hasta la remisión.', RED),
            ('3b', 'Primera recaída umbral.', 'Prevención de recaídas.', RED),
            ('3c', 'Recaídas múltiples.', 'Combinar estabilizadores.', RED),
            ('4', 'Persistente, sin remisión.', 'Clozapina y terapias terciarias.', PURPLE)]
    y = P_vtime(it, x0, x1, t0 + 2, 'Estadios e intervención añadida (P1164, adaptado de McGorry)', rows, dw=30,
                size=9.4, gap=10.0)
    return note(it, x0, y + 2, 'En cada estadio, la definición en negrita y, a continuación, la intervención que se '
                'añade a las del estadio anterior. Marco de expertos, sin validación prospectiva.', x1)


rehacer('berk14', _fig_berk14, 'Estadios de McGorry adaptados al TB: intervención por fase (P1164)')


# ================================================================== conu06
def _fig_conu06(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Al alta', NAVY, 'o', True), ('Al final', NAVY, 'o', False)]
    rows = [('Zarate 2000: antipsicótico (6 m)', [76.7, 24], '76,7 y 24'),
            ('Zarate 2000: litio', [77.5, 57.4], '77,5 y 57,4'),
            ('Tohen 2003: antipsicótico (24 m)', [75.3, 17], '75,3 y 17'),
            ('Tohen 2003: litio', [68.7, 38.5], '68,7 y 38,5'),
            ('Craig 2004: antipsicótico (24 m)', [80, 19.4], '80 y 19,4'),
            ('Craig 2004: estabilizador', [52.3, 38.8], '52,3 y 38,8'),
            ('EPPIC: antipsicótico (18 m)', [100, 31], '100 y 31'),
            ('EPPIC: estabilizador', [84, 55], '84 y 55')]
    y = P_multi(it, x0, x1, t0 + 2, 'Prescripción tras el primer episodio maníaco, % (P1165)', s2, rows, 0, 100, P100,
                suffix=' %', lw=200, rpad=90, pitch=16.0, legrow=True, legx=x0 + 212)
    y = note(it, x0, y + 8, 'Muestras y psicosis: Zarate 129 (80 %), Tohen 166 (89 %), Craig 155 (100 %), EPPIC 62 '
             '(100 %). Los porcentajes de antipsicótico y de estabilizador no son excluyentes.', x1)
    lr = [('Tohen 2003, 24 meses', 35.6, GRAY, '35,6'), ('Craig 2004, 24 meses', 44.6, GRAY, '44,6'),
          ('EPPIC, 18 meses', 40.0, GRAY, '40')]
    y = P_lolli(it, x0, x1, y + 14, 'Sin ninguna medicación al final del seguimiento, % (P1165)', lr, 0, 100, P100,
                suffix=' %', lw=200, pitch=16.0, rpad=90)
    return note(it, x0, y + 8, 'Al alta, sin medicación: 5,8 % en Craig y ninguno en el EPPIC.', x1)


rehacer('conu06', _fig_conu06, 'Primer episodio maníaco: qué se prescribe en la práctica (P1165)')


# ================================================================== marc22
def _fig_marc22(it, x0, t0, x1, t1, cap, ext):
    rows = [('Swann 1999', 'Litio, valproato o placebo (154): con 10 episodios o más, litio ≈ placebo.', RED),
            ('Ketter 2006', 'Olanzapina frente a litio (431): ventaja solo con 2 episodios o menos.', RED),
            ('Tohen 2012', 'Olanzapina frente a litio: ambos rinden menos con más episodios.', RED),
            ('Reinares 2010', 'Psicoeducación a cuidadores (113): beneficio solo en el estadio I.', TEAL),
            ('Colom 2010', 'Psicoeducación grupal (120): menos recaídas solo con menos de 7.', TEAL),
            ('Scott 2006', 'TCC (253): eficaz solo con menos de 12 episodios.', TEAL),
            ('Peters 2014', 'Psicoterapia intensiva (205): recupera antes con 1–9 que con más de 20.', TEAL),
            ('Morriss 2016', 'Psicoeducación frente a pares: mejor con 1–7 episodios.', TEAL)]
    y = P_list(it, x0, x1, t0 + 2, 'Ensayos incluidos y efecto de la trayectoria (P1166)', rows, lw=110, gap=5.0)
    return note(it, x0, y + 4, 'Rojo: ensayos farmacológicos; verde: psicoterapéuticos. Entre paréntesis, pacientes '
                'aleatorizados. Solo Morriss (2016) planificó de antemano el análisis de moderación; los demás son post '
                'hoc. Búsqueda: 6.156 registros, 5.376 cribados, 56 a texto completo y 8 ensayos incluidos.', x1)


rehacer('marc22', _fig_marc22, 'Eficacia según la trayectoria: ocho ensayos (P1166)')


# ================================================================== serr17
def _fig_serr17(it, x0, t0, x1, t1, cap, ext):
    lr = [('Primera depresión agitada o psicótica', 7.14, BLUE, '7,14 · 29,6 %'),
          ('Primera depresión simple', 5.10, BLUE, '5,10 · 20,3 %'), ('Primera hipomanía', 2.28, OCHRE, '2,28 · 23,6 %'),
          ('Primera manía o episodio mixto', 1.05, RED, '1,05 · 11,6 %'), ('TB I', 1.96, RED, '1,96 · 14,3 %'),
          ('TB II', 5.74, OCHRE, '5,74 · 26,1 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Cociente D/M y % del tiempo deprimido, por primer episodio y tipo (P1169)', lr, 0, 12,
                [1, 3, 6, 9, 12], lw=220, pitch=17.0, rpad=110, ref=1)
    y = note(it, x0, y + 8, 'La línea parte de 1, cociente en el que el tiempo deprimido iguala al tiempo en manía.', x1)
    lr = [('Ansioso', 10.8, PURPLE, '10,8'), ('Ciclotímico o hipertímico', 3.26, PURPLE, '3,26'),
          ('Irritable', 1.51, PURPLE, '1,51'), ('Distímico', 1.05, PURPLE, '1,05')]
    y = P_lolli(it, x0, x1, y + 14, 'Cociente D/M según el temperamento (P1169)', lr, 0, 12, [1, 3, 6, 9, 12], lw=220,
                pitch=17.0, rpad=110, ref=1)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('serr17', _fig_serr17, 'Predictores tempranos de la morbilidad a largo plazo (P1169)')
