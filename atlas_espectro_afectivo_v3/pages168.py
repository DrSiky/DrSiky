"""Atlas v4.90 · rediseño de láminas del molde antiguo (IX): diferencial de la depresión bipolar, estabilidad del
diagnóstico, manía secundaria y curso longitudinal del TB.

Usa el mecanismo de pages159 y los paneles de pages160 a pages167. Las cifras y los textos son los de la tabla, las
barras y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, note  # noqa: F401
from pages160 import P_multi, P_stack, P_lolli  # noqa: F401
from pages161 import P_gbars, P_matrix  # noqa: F401
from pages162 import P_timeline
from pages163 import P_list
from pages167 import P_span
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, GRAY  # noqa: F401

P100 = [0, 25, 50, 75, 100]


# ================================================================== hirsch14
def _fig_hirsch14(it, x0, t0, x1, t1, cap, ext):
    lr = [('Trastorno bipolar I', 1.0, RED, '1,0 %'), ('Trastorno bipolar II', 1.1, PURPLE, '1,1 %'),
          ('Bipolar subumbral', 2.4, OCHRE, '2,4 %'), ('Depresión mayor (Kessler 2003)', 16.2, BLUE, '16,2 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Prevalencia en la vida en la NCS-R (P1047, tabla 1; Merikangas 2007)', lr, 0, 20,
                [0, 5, 10, 15, 20], suffix=' %', lw=200, pitch=19.0, rpad=60)
    s2 = [('Sensibilidad', RED, 'o', True), ('Especificidad', BLUE, 'o', False)]
    rows = [('MDQ', [73, 90], '73 y 90'), ('HCL-32', [80, 51], '80 y 51'), ('PHQ-9 (solo episodio)', [88, 88], '88 y 88')]
    y = P_multi(it, x0, x1, y + 18, 'Cribado de bipolaridad: sensibilidad y especificidad, % (P1047, tabla 3)', s2,
                rows, 0, 100, P100, suffix=' %', lw=188, rpad=90, pitch=21.0, legrow=True, legx=x0 + 200)
    return note(it, x0, y + 8, ext[0]['note'] + ' El PHQ-9 detecta el episodio, no la polaridad.', x1)


rehacer('hirsch14', _fig_hirsch14, 'Prevalencias y escalas de cribado (P1047)')


# ================================================================== rolin20
def _fig_rolin20(it, x0, t0, x1, t1, cap, ext):
    segs = [('Antidepresivos 47 %', 47, BLUE), ('Estabilizadores 31 %', 31, PURPLE), ('D2 22 %', 22, OCHRE)]
    y = P_stack(it, x0, x1, t0 + 2, 'Fármacos prescritos para el TB en EE. UU. (P1048; IQVIA, 2018)', segs, h=24)
    y = note(it, x0, y + 10, 'D2: antagonistas o agonistas parciales D2, con cuatro aprobados; estabilizadores: litio y '
             'anticonvulsivos. Los autores tienen los antidepresivos por ineficaces en el TB; los estados mixtos carecen '
             'de tratamiento aprobado y obligan a individualizar.', x1)
    lr = [('Bipolares tomados primero por TDM', 60, RED, '60 %'), ('Identificados en el primer año', 20, NAVY, '20 %'),
          ('Cribado positivo con diagnóstico de TB', 18, NAVY, '18 %'), ('Fallo de los psiquiatras', 53, RED, '53 %'),
          ('Fallo en atención primaria', 78, RED, '78 %'), ('Bipolares tratados solo en primaria', 40, OCHRE, '≈ 40 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Infradiagnóstico en las fuentes citadas por P1048', lr, 0, 100, P100, suffix=' %',
                lw=220, pitch=18.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('rolin20', _fig_rolin20, 'Prescripción e infradiagnóstico del TB (P1048)')


# ================================================================== ozcan21
def _fig_ozcan21(it, x0, t0, x1, t1, cap, ext):
    segs = [('Solo con cita 31', 62, NAVY), ('Cita y matiz de experto 11', 22, PURPLE), ('Solo experto 8', 16, OCHRE)]
    y = P_stack(it, x0, x1, t0 + 2, 'Base de los 50 rasgos de la tabla (P1049)', segs, h=24)
    y = note(it, x0, y + 10, ext[0]['note'], x1)
    rows = [('Nº 19', 'No parecer deprimido en la entrevista (exploración).', OCHRE),
            ('Nº 23', 'Síntomas físicos atípicos en jóvenes (somático).', OCHRE),
            ('Nº 34', 'Gravedad parecida de día y de noche (curso diario).', OCHRE),
            ('Nº 43', 'Menos sueños y pesadillas (sueño).', OCHRE)]
    y = P_list(it, x0, x1, y + 16, 'Rasgos propuestos solo por la experiencia de los autores (P1049)', rows, lw=90,
               gap=5.0)
    return note(it, x0, y, 'Son hipótesis para contrastar, no criterios diagnósticos: la lista no es una escala validada.',
                x1)


rehacer('ozcan21', _fig_ozcan21, 'Cincuenta indicios de bipolaridad: base de cada rasgo (P1049)')


# ================================================================== miola23
def _fig_miola23(it, x0, t0, x1, t1, cap, ext):
    s2 = [('TB II', PURPLE, 'o', True), ('TDM', BLUE, 'o', False)]
    rows = [('Viraje hipomaníaco con antidepresivo', [45.5, 1.26], 'RR 36,1'),
            ('Ciclación rápida o continua', [21.2, 1.07], 'RR 19,8'),
            ('Primer episodio hipomaníaco, mixto o de pánico', [17.5, 1.25], 'RR 14,0'),
            ('Intento de suicidio', [20.4, 5.84], 'RR 3,49')]
    y = P_multi(it, x0, x1, t0 + 2, 'Las mayores diferencias, % (P1051, tabla 2)', s2, rows, 0, 50,
                [0, 10, 20, 30, 40, 50], suffix=' %', lw=236, rpad=70, pitch=21.0, legrow=True, legx=x0 + 248,
                tcol=PURPLE)
    y = note(it, x0, y + 8, 'Viraje: 45,5 frente a 1,26 %; ciclación: 21,2 frente a 1,07 %; primer episodio: 17,5 frente '
             'a 1,25 %; intento de suicidio: 20,4 frente a 5,84 %.', x1)
    rows = [('Primer episodio depresivo', [65.4, 90.6], '65,4 y 90,6'),
            ('Tiempo deprimido', [50.9, 66.7], '50,9 y 66,7'),
            ('Abuso de sustancias', [45.5, 15.5], '45,5 y 15,5')]
    y = P_multi(it, x0, x1, y + 16, 'Curso y sustancias, % de cada grupo (P1051, tablas 2 y 4)', s2, rows, 0, 100, P100,
                suffix=' %', lw=236, rpad=90, pitch=21.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('miola23', _fig_miola23, 'TB II frente a TDM en 3.246 pacientes (P1051)')


# ================================================================== dxstab19
def _fig_dxstab19(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Prospectiva', NAVY, 'o', True), ('Retrospectiva', RED, 'o', False)]
    rows = [('Centrados en el TB (ponderada)', [65.7, 32.9], '65,7 y 32,9'),
            ('Centrados en el TB (media simple)', [66.8, 39.9], '66,8 y 39,9'),
            ('Episodios psicóticos', [80.4, 75.7], '80,4 y 75,7'),
            ('Trastornos en general', [70.9, 69.4], '70,9 y 69,4'),
            ('Los 37 estudios', [77.4, 67.6], '77,4 y 67,6')]
    y = P_multi(it, x0, x1, t0 + 2, 'Consistencia media ponderada por tamaño muestral, % (P981, tabla 2 y texto)', s2,
                rows, 0, 100, P100, suffix=' %', lw=200, rpad=90, pitch=20.0, legrow=True, legx=x0 + 212)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Estudios prospectivos', 3.9, 39.2, None, NAVY, '3,9–39,2 %'),
            ('Estudios retrospectivos', 5.65, 32.8, None, RED, '5,65–32,8 %')]
    y = P_span(it, x0, x1, y + 16, 'Depresión: paso a TB en los diez estudios (P981)', rows, 0, 50,
               [0, 10, 20, 30, 40, 50], suffix=' %', lw=188, pitch=22.0, rpad=110)
    return note(it, x0, y + 14, 'Lo predijeron el antecedente familiar, los episodios múltiples, la psicosis y el inicio '
                'precoz.', x1)


rehacer('dxstab19', _fig_dxstab19, 'Estabilidad del diagnóstico de TB en 37 estudios (P981)')


# ================================================================== kls13
def _fig_kls13(it, x0, t0, x1, t1, cap, ext):
    rows = [('Frecuencia', '1–2 casos por millón', '—'),
            ('Hipersomnia en el episodio', '15–21 h al día', 'Sí, «comas»'),
            ('Hiperfagia', '66 %', 'Sí'),
            ('Hipersexualidad', '53 %, sobre todo varones', 'No consta'),
            ('Ánimo deprimido', '53 %, sobre todo mujeres', 'Sí'),
            ('Entre episodios', 'Sin síntomas psiquiátricos', 'TB I activo')]
    y = P_matrix(it, x0, x1, t0 + 2, 'El síndrome de Kleine-Levin y el caso (P984)', ('Kleine-Levin', NAVY),
                 ('En el caso', RED), rows, lw=150, pitch=25.0)
    ev = [('8 años', 'Tentativas', ['suicidas']), ('15 años', 'Depresión', ['mayor']),
          ('18 años', '«Comas»', ['hipersomnia,', 'hiperfagia']), ('30 años', 'TB I', ['manía psicótica', 'posparto']),
          ('42 años', 'Kleine-Levin', ['confirmado']), ('44 años', 'Derivada', ['por depresión', '«resistente»'])]
    return P_timeline(it, x0, x1, y + 12, 'Cronología del caso (P984)', ev, 0, 1, col=RED, w=92)


rehacer('kls13', _fig_kls13, 'Kleine-Levin y TB I en una paciente (P984)')


# ================================================================== demman
def _fig_demman(it, x0, t0, x1, t1, cap, ext):
    lr = [('Frontotemporal', 5.67, PURPLE, '5,67 %'), ('Vascular', 3.36, RED, '3,36 %'),
          ('Alzheimer', 1.33, BLUE, '1,33 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Prevalencia de TB a dos años en cada demencia (P1032)', lr, 0, 6,
                [0, 1, 2, 3, 4, 5, 6], suffix=' %', lw=130, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Frontotemporal', 'TB juvenil o tardío años antes, o primera manía al inicio de la demencia, con rasgos '
             'atípicos: desorganización y conducta pueril o desinhibida.', PURPLE),
            ('FT genética', 'C9orf72 en 3 de 15 casos con manía previa y GRN en 2.', PURPLE),
            ('Vascular', 'Inicio tardío; en las formas subcorticales y en el CADASIL, con poco o ningún deterioro.', RED),
            ('Alzheimer', 'Síntomas maniformes en las fases avanzadas, más que episodios completos.', BLUE),
            ('Alzheimer tratado', 'Seis casos de manía con rivastigmina, galantamina o donepezilo, en días o semanas; tres '
             'con TB I previo.', BLUE)]
    return P_list(it, x0, x1, y + 16, 'Cómo aparece la manía en cada demencia (P1032)', rows, lw=118, gap=4.0)


rehacer('demman', _fig_demman, 'Manía en las demencias (P1032)')


# ================================================================== atpd02
def _fig_atpd02(it, x0, t0, x1, t1, cap, ext):
    s2 = [('F23', TEAL, 'o', True), ('Esquizoafectivo bipolar', PURPLE, 'o', False)]
    rows = [('Inicio abrupto', [42.9, 9.5], '42,9 y 9,5'), ('Ánimo cambiante', [69.0, 11.9], '69,0 y 11,9'),
            ('Empleo en el seguimiento', [44.7, 10.8], '44,7 y 10,8'),
            ('Mujeres (todos los casos)', [78.6, 49.0], '78,6 y 49,0'),
            ('Sin recaída en el seguimiento', [23.7, 35.1], '23,7 y 35,1')]
    y = P_multi(it, x0, x1, t0 + 2, 'Episodio índice y evolución, % (P983, tablas 2–6)', s2, rows, 0, 100, P100,
                suffix=' %', lw=180, rpad=90, pitch=20.0, legrow=True, legx=x0 + 192)
    y = note(it, x0, y + 8, 'Inicio abrupto: en menos de 48 horas; p ≤ 0,001 en las tres primeras comparaciones.', x1)
    rows = [('Días psicótico', '17,5', '73,4'), ('Edad de inicio', '35,8 años', '28,6 años'),
            ('Episodios previos', '1,6', '5,2'), ('GAS medio', '81,4', '74,3')]
    return P_matrix(it, x0, x1, y + 14, 'Medias en el episodio índice y el seguimiento (P983)', ('F23', TEAL),
                    ('Esquizoafectivo bipolar', PURPLE), rows, lw=150, pitch=25.0)


rehacer('atpd02', _fig_atpd02, 'F23 frente a esquizoafectivo bipolar (P983)')


# ================================================================== kuk80
def _fig_kuk80(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Pacientes', NAVY), ('Mujeres', RED), ('TB II', PURPLE)]
    rows = [('MDI', [119, 66, 18], ['119', '66', '18']), ('DMI', [106, 65, 83], ['106', '65', '83']),
            ('Irregular', [39, 24, 8], ['39', '24', '8']), ('Circular largo', [83, 40, 47], ['83', '40', '47']),
            ('Circular rápido', [87, 61, 71], ['87', '61', '71'])]
    y = P_gbars(it, x0, x1, t0 + 2, 'Tipos de curso en 434 pacientes (P1103, tabla 1)', s3, rows, 0, 120,
                [0, 30, 60, 90, 120], lw=110, pitch=30.0, rpad=40, bh=8.4)
    lr = [('MDI: estables desde el año 1', 61, NAVY, '61 %'), ('Circular largo: buena', 57, NAVY, '57 %'),
          ('DMI: profilaxis en el año 1', 33.3, NAVY, 'un tercio'), ('Rápido con antidepresivo', 16, RED, '16 %'),
          ('Rápido sin antidepresivo', 71.4, TEAL, '15 de 21')]
    y = P_lolli(it, x0, x1, y + 12, 'Respuesta al litio según el curso (P1103)', lr, 0, 100, P100, suffix=' %', lw=170,
                pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'] + ' MDI: manía, depresión, intervalo; DMI: depresión, manía, intervalo.',
                x1)


rehacer('kuk80', _fig_kuk80, 'Cinco cursos del ciclo y respuesta al litio (P1103)')


# ================================================================== ben06
def _fig_ben06(it, x0, t0, x1, t1, cap, ext):
    segs = [('Bifásico 165 (80,0 %)', 80, PURPLE), ('No bifásico 41', 20, GRAY)]
    y = P_stack(it, x0, x1, t0 + 2, '206 TB II ambulatorios en episodio depresivo (P1106)', segs, h=24)
    s2 = [('Bifásico', PURPLE, 'o', True), ('No bifásico', GRAY, 'o', False)]
    rows = [('Cinco o más episodios depresivos', [86.7, 70.7], '86,7 y 70,7'),
            ('Hipomanía con antidepresivo', [23.0, 2.4], '23,0 y 2,4'),
            ('Melancolía en el episodio índice', [10.9, 0.0], '10,9 y 0'),
            ('Mixto depresivo (n. s.)', [67.9, 80.5], '67,9 y 80,5')]
    y = P_multi(it, x0, x1, y + 16, 'Bifásico frente a no bifásico, % (P1106, tabla 1)', s2, rows, 0, 100, P100,
                suffix=' %', lw=200, rpad=90, pitch=21.0, legrow=True, legx=x0 + 212)
    return note(it, x0, y + 8, ext[0]['note'] + ' GAF del episodio índice (mediana): 50 frente a 60.', x1)


rehacer('ben06', _fig_ben06, 'Curso bifásico en el TB II (P1106)')


# ================================================================== keller86
def _fig_keller86(it, x0, t0, x1, t1, cap, ext):
    lr = [('Manía pura (63)', 5, RED, '5 semanas'), ('Depresión pura (25)', 9, BLUE, '9 semanas'),
          ('Mixto o ciclante (67)', 14, PURPLE, '14 semanas')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Mediana hasta la recuperación según el episodio índice (P1107)', lr, 0, 16,
                [0, 4, 8, 12, 16], lw=170, pitch=19.0, rpad=80)
    y = note(it, x0, y + 8, 'Recuperación: ocho semanas seguidas con no más de dos síntomas leves.', x1)
    lr = [('Manía pura', 7, RED, '7 %'), ('Depresión pura', 22, BLUE, '22 %'), ('Mixto o ciclante', 32, PURPLE, '32 %'),
          ('Manía que viró a depresión', 26, OCHRE, '26 %'), ('TDM sin manía', 21, GRAY, '21 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Probabilidad de seguir enfermo al año (P1107)', lr, 0, 40, [0, 10, 20, 30, 40],
                suffix=' %', lw=170, pitch=18.0, rpad=80)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('keller86', _fig_keller86, 'Episodio puro o mixto y tiempo hasta la recuperación (P1107)')


# ================================================================== angsel00
def _fig_angsel00(it, x0, t0, x1, t1, cap, ext):
    lr = [('Recuperado', 16.0, TEAL, '16,0 %'), ('Remitido, aún recurrente', 25.5, TEAL, '25,5 %'),
          ('Remisión incompleta', 7.8, OCHRE, '7,8 %'), ('Incompleta y recurrente', 27.0, OCHRE, '27,0 %'),
          ('Crónico', 15.9, RED, '15,9 %'), ('Suicidio', 7.8, NAVY, '7,8 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Desenlace vital en Zúrich (P1112, tabla 5; n = 219)', lr, 0, 30,
                [0, 10, 20, 30], suffix=' %', lw=170, pitch=16.0, rpad=80)
    y = note(it, x0, y + 8, 'Recuperado: GAS > 60 y cinco años sin episodios; remitido: GAS > 60 y episodio hace menos de '
             'cinco años; incompleta: GAS de 60 o menos; crónico: último episodio de dos años o más.', x1)
    lr = [('Placebo, unas 70 semanas', 80, GRAY, '80 %'), ('Manía tratada, 4 años', 72, RED, '72 %'),
          ('Manía pura (NIMH), 5 años', 81, RED, '81 %'), ('Mixta o ciclante (NIMH), 5 años', 91, PURPLE, '91 %'),
          ('Con litio, 5 años', 70, NAVY, 'más del 70 %'), ('Mantenimiento, 4,3 años', 73, NAVY, '73 %')]
    y = P_lolli(it, x0, x1, y + 14, 'Recurrencia en las series que revisa (P1112)', lr, 0, 100, P100, suffix=' %',
                lw=200, pitch=16.0, rpad=80)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('angsel00', _fig_angsel00, 'Desenlace vital y recurrencia del TB (P1112)')


# ================================================================== angst78b
def _fig_angst78b(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Varones (37)', BLUE, 'o', True), ('Mujeres (58)', RED, 'o', True)]
    rows = [('Depresión pura', [35.5, 60.0], '35,5 y 60,0'), ('Manía o hipomanía pura', [35.3, 13.6], '35,3 y 13,6'),
            ('Depresión y luego manía', [15.3, 16.6], '15,3 y 16,6'), ('Manía y luego depresión', [12.6, 9.2], '12,6 y 9,2')]
    y = P_multi(it, x0, x1, t0 + 2, 'Episodios según el síndrome y el sexo, % (P1108, tabla 2)', s2, rows, 0, 75,
                [0, 25, 50, 75], suffix=' %', lw=180, rpad=90, pitch=20.0, legrow=True, legx=x0 + 192)
    y = note(it, x0, y + 8, 'Subtipo más frecuente: nuclear (MD) en los varones y depresivo (Dm) en las mujeres.', x1)
    rows = [('Nuclear (MD)', [45.9, 32.8], '17 de 37 · 19 de 58'),
            ('Predominio maníaco (Md)', [27.0, 12.1], '10 de 37 · 7 de 58'),
            ('Predominio depresivo (Dm)', [27.0, 56.9], '10 de 37 · 33 de 58')]
    y = P_multi(it, x0, x1, y + 16, 'Subtipo según el sexo, % (P1108, tabla 4)', s2, rows, 0, 75, [0, 25, 50, 75],
                suffix=' %', lw=180, rpad=120, pitch=20.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('angst78b', _fig_angst78b, 'Polaridad y subtipo del TB según el sexo (P1108)')


# ================================================================== rzew82
def _fig_rzew82(it, x0, t0, x1, t1, cap, ext):
    s3 = [('TB I', RED, 'o', True), ('Esquizoafectiva', PURPLE, 'o', True), ('Paranoide', GRAY, 'sq', True)]
    rows = [('Intervalos con síntomas residuales', [42.5, 43.6, 70], '42,5 · 43,6 · 70'),
            ('Ciclos con remisión completa', [57, 56, 29], '57 · 56 · 29'),
            ('Ciclos con residuo grave', [2.3, 3.3, 30], '2,3 · 3,3 · 30')]
    y = P_multi(it, x0, x1, t0 + 2, 'Intervalos y ciclos según el diagnóstico, % (P1109, tablas 5–7)', s3, rows, 0, 100,
                P100, suffix=' %', lw=196, rpad=110, pitch=21.0, legrow=True, legx=x0 + 208)
    y = note(it, x0, y + 8, 'Residuo más frecuente: disforia en el TB I y alteración del contacto en las otras dos '
             'psicosis.', x1)
    s2 = [('TB I', RED, 'o', True), ('Esquizoafectiva', PURPLE, 'o', False)]
    rows = [('Intervalos 1 a 3', [9, 21], '9 y 21'), ('Intervalos 4 a 6', [37, None], '37'),
            ('Intervalos 7 a 9', [51, None], '51'), ('Diez o más', [77, 73], '77 y 73')]
    y = P_multi(it, x0, x1, y + 16, 'Intervalos con síntomas residuales según su orden, % (P1109)', s2, rows, 0, 100,
                P100, suffix=' %', lw=196, rpad=110, pitch=20.0, legrow=True, legx=x0 + 208)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('rzew82', _fig_rzew82, 'Residuo interepisódico en el TB I y las psicosis afines (P1109)')


# ================================================================== judd02
def _fig_judd02(it, x0, t0, x1, t1, cap, ext):
    lr = [('Asintomático', 52.7, GRAY, '52,7 %'), ('Depresión subsindrómica', 9.4, BLUE, '9,4 %'),
          ('Depresión menor o distimia', 13.5, BLUE, '13,5 %'), ('Depresión mayor', 8.9, BLUE, '8,9 %'),
          ('Hipomanía o manía subumbral', 7.0, RED, '7,0 %'), ('Manía', 2.3, RED, '2,3 %'),
          ('Ciclación o mezcla', 5.9, PURPLE, '5,9 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Semanas de seguimiento por nivel (P1110, tabla 3)', lr, 0, 60,
                [0, 15, 30, 45, 60], suffix=' %', lw=190, pitch=15.0, rpad=80)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    s2 = [('Sindrómicos', NAVY, 'o', True), ('Cualquier síntoma', NAVY, 'o', False)]
    rows = [('Episodio índice de menos de 6 meses', [5.5, 29.4], '5,5 y 29,4'),
            ('Episodio índice de 2 años o más', [21.9, 66.4], '21,9 y 66,4'),
            ('Índice solo maníaco', [5.2, 30.0], '5,2 y 30,0'), ('Índice ciclante o mixto', [13.8, 52.9], '13,8 y 52,9'),
            ('Con trastorno por drogas', [19.1, 63.9], '19,1 y 63,9'),
            ('Sin trastorno por drogas', [10.6, 43.2], '10,6 y 43,2')]
    return P_multi(it, x0, x1, y + 14, 'Predictores de cronicidad: semanas con síntomas, % (P1110, tabla 5)', s2, rows,
                   0, 75, [0, 25, 50, 75], suffix=' %', lw=210, rpad=90, pitch=16.0, legrow=True, legx=x0 + 222)


rehacer('judd02', _fig_judd02, 'Curso semanal del TB I en 12,8 años (P1110)')
