"""Atlas v4.92 · rediseño de láminas del molde antiguo (XI): cognición y polaridad, índices de polaridad, estacionalidad,
ciclación rápida y polaridad de la recaída.

Usa el mecanismo de pages159 y los paneles de pages160 a pages169, y añade barras apiladas al 100 % por fila. Las cifras
y los textos son los de la tabla, las barras y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, head, rtext, legend, note, scale, grid, mark  # noqa: F401
from pages160 import P_multi, P_stack, P_lolli  # noqa: F401
from pages161 import P_matrix, P_pair  # noqa: F401
from pages163 import P_list
from pages164 import P_matrix3
from pages167 import P_lines
from pages41 import ctext
from layout31 import rect_top, line_top, text, sw, WHITE, LINE
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY  # noqa: F401

P100 = [0, 25, 50, 75, 100]


# ------------------------------------------------------------------ panel nuevo
def P_rows100(it, x0, x1, b, title, series, rows, lw=170, pitch=26.0, bh=17.0):
    """Una barra apilada al 100 % por fila. series: (nombre, color); rows: (etiqueta, [valores %])."""
    head(it, x0, b, title)
    legend(it, x0 + lw + 12, b + 18, [(s[0], s[1], 'sq', True) for s in series])
    a0, a1 = x0 + lw + 12, x1
    top = b + 34
    for k, (lab, vals) in enumerate(rows):
        y = top + k * pitch
        rtext(it, x0 + lw, y + bh / 2 + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        cx = a0
        for (nm, col), v in zip(series, vals):
            if not v:
                continue
            w = (a1 - a0) * v / 100.0
            it.append(rect_top(cx, y, cx + w, y + bh, 0, fill=col, stroke=WHITE, lw=1.0))
            s = ('%g' % v).replace('.', ',') + ' %'
            if w > sw(s, 'Roboto-Bold', 8.6) + 6:
                ctext(it, cx + w / 2, y + bh / 2 + 3.1, s, 'Roboto-Bold', 8.6, WHITE)
            cx += w
    return top + pitch * (len(rows) - 1) + bh + 14


def P_pairi(it, x0, x1, b, title, groups, rows, lo, hi, ticks, suffix='', lw=170, pitch=30.0, rpad=60, off=6.0):
    """Como P_pair (pages161), con los valores enteros tal como los da la fuente."""
    head(it, x0, b, title)
    lx, a0, a1 = x0 + lw, x0 + lw + 12, x1 - rpad
    X = scale(a0, a1, lo, hi)
    top = b + 30
    bot = top + pitch * (len(rows) - 1) + 16
    grid(it, X, ticks, top - 16, bot, suffix=suffix)
    for k, (lab, pair) in enumerate(rows):
        y = top + k * pitch
        rtext(it, lx, y + 3.3, lab, 'Roboto-Regular', 9.4, INK)
        for j, (a, bb) in enumerate(pair):
            yy = y + (-off if j == 0 else off)
            col = groups[j][1]
            it.append(line_top(X(min(a, bb)), yy, X(max(a, bb)), yy, stroke=LINE, lw=2.6))
            mark(it, X(bb), yy, col, 'o', False, r=4.2)
            mark(it, X(a), yy, col, 'o', True, r=4.4)
            it.append(text(a1 + 10, yy + 3.0, '%g · %g' % (a, bb), 'Roboto-Medium', 8.2, col))
    return bot + 14


# ================================================================== wang23
def _fig_wang23(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Controles (75)', GRAY, 'o', True), ('Inicio maníaco (73)', RED, 'o', True), ('Inicio depresivo (95)', BLUE,
                                                                                          'sq', True)]
    rows = [('WCST, % de aciertos', [74.5, 66.3, 55.5], '74,5 · 66,3 · 55,5'),
            ('WCST, % de nivel conceptual', [70.2, 63.3, 45.3], '70,2 · 63,3 · 45,3')]
    y = P_multi(it, x0, x1, t0 + 2, 'WCST: aciertos y nivel conceptual, medianas (P1118)', s3, rows, 0, 100, P100,
                suffix=' %', lw=180, rpad=120, pitch=22.0, legrow=True, legx=x0 + 192)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    cols = [('Controles', GRAY), ('Inicio maníaco', RED), ('Inicio depresivo', BLUE)]
    rows = [('CPT, 2 dígitos', ['3,68', '2,78', '2,23']), ('CPT, 4 dígitos', ['1,84', '0,86', '0,50']),
            ('Dígitos inversos', ['5', '4', '3']), ('WCST, categorías', ['6', '6', '4']),
            ('WCST, perseverativas', ['11', '20', '34'])]
    y = P_matrix3(it, x0, x1, y + 14, 'Rendimiento cognitivo, medianas (P1118, tablas 3–5)', cols, rows, lw=150,
                  pitch=24.0)
    return note(it, x0, y - 4, 'Los errores perseverativos, a diferencia de las respuestas perseverativas, no difirieron.', x1)


rehacer('wang23', _fig_wang23, 'Polaridad de inicio y cognición en la eutimia (P1118)')


# ================================================================== pal19
def _fig_pal19(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Maníaca', RED), ('Depresiva', BLUE), ('Indeterminada', GRAY)]
    rows = [('India, TB I (285)', [79.3, 13.7, 7.0]), ('Alemania, TB I y II (336)', [13.7, 50.3, 36.0]),
            ('Barcelona, con polaridad (224)', [39.7, 60.3, 0]), ('Barcelona, TB I y II (701)', [19.3, 18.8, 61.9])]
    y = P_rows100(it, x0, x1, t0 + 2, 'Reparto de polaridades en cuatro muestras, regla de Barcelona (P1100, P1101)',
                  s3, rows, lw=190, pitch=27.0)
    y = note(it, x0, y + 2, 'Rangappa 2016, Volkert 2014, Colom 2006 (solo pacientes con polaridad) y Fico 2023. '
             + ext[0]['note'] + ' En cinco centros con 928 TB I (2012), el 47,3 % quedó sin polaridad.', x1)
    rows = [('Barcelona (Colom 2006)', 'Dos tercios de los episodios vitales de un polo; si no, polaridad indeterminada.',
             NAVY),
            ('Harvard', 'Mayoría simple de episodios de un polo: clasifica a más pacientes, con menos estabilidad.', NAVY),
            ('Índice de polaridad', 'NNT para prevenir depresión dividido por NNT para prevenir manía.', TEAL)]
    return P_list(it, x0, x1, y + 14, 'Tres maneras de medir la polaridad (P1100)', rows, lw=150, gap=4.0)


rehacer('pal19', _fig_pal19, 'Polaridad predominante: reglas y repartos (P1100, P1101)')


# ================================================================== fico23
def _fig_fico23(it, x0, t0, x1, t1, cap, ext):
    lr = [('Indeterminada (434)', 11.3, GRAY, '49 · 11,3 %'), ('Depresiva (132)', 4.5, BLUE, '6 · 4,5 %'),
          ('Maníaca (135)', 0.7, RED, '1 · 0,7 %'), ('Total (701)', 7.9, NAVY, '56 · 7,9 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Con fenotipo mixto según la polaridad de Barcelona (P1101)', lr, 0, 15,
                [0, 5, 10, 15], suffix=' %', lw=170, pitch=20.0, rpad=80)
    y = note(it, x0, y + 8, 'Tendencia mixta: proporción de episodios mixtos sobre el total de episodios; fenotipo mixto: '
             'tendencia de 0,228 o más.', x1)
    lr = [('Área bajo la curva', 0.698, PURPLE, '0,698'), ('Sensibilidad', 0.66, PURPLE, '0,66'),
          ('Especificidad', 0.63, PURPLE, '0,63')]
    y = P_lolli(it, x0, x1, y + 16, 'Rendimiento del punto de corte de 0,228 (P1101)', lr, 0, 1, [0, 0.25, 0.5, 0.75, 1],
                lw=170, pitch=20.0, rpad=80)
    return note(it, x0, y + 8, ext[0]['note'] + ' AUC de 0,698 (IC 0,541–0,854).', x1)


rehacer('fico23', _fig_fico23, 'Tendencia mixta y polaridad (P1101)')


# ================================================================== kamali21
def _fig_kamali21(it, x0, t0, x1, t1, cap, ext):
    rows = [('Inicio más precoz', 'sí', 'no (p 0,061)'), ('Abuso en la infancia', 'sí (p 0,036)', 'no'),
            ('Ansiedad comórbida', 'sí, si son depresivos', 'sí'),
            ('Antidepresivos de por vida', 'sí, si son depresivos', 'sí'), ('Intentos de suicidio', 'no', 'no'),
            ('Litio frente a quetiapina', 'sin moderación', 'sin moderación')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Correlatos del estadio y de la polaridad (P1102)', ('Más episodios', NAVY),
                 ('Polaridad depresiva', BLUE), rows, lw=170, pitch=25.0)
    segs = [('Depresivo 58 %', 58, BLUE), ('Maníaco o hipomaníaco 15 %', 15, RED), ('Ambos en el 1.er año 26 %', 26, PURPLE)]
    y = P_stack(it, x0, x1, y + 12, 'Polo del primer episodio en 476 pacientes (P1102, tabla 1)', segs, h=24)
    return note(it, x0, y + 10, ext[0]['note'], x1)


rehacer('kamali21', _fig_kamali21, 'Estadio, polaridad y respuesta en Bipolar CHOICE (P1102)')


# ================================================================== geof14a
def _fig_geof14a(it, x0, t0, x1, t1, cap, ext):
    rows = [('Manía', 'Primavera-verano y otro pico menor en otoño. Con patrón: 23 de 26 estudios.', RED),
            ('Depresión', 'Comienzo del invierno y otro pico menor en verano. Con patrón: 13 de 15.', BLUE),
            ('Mixtos', 'Primavera temprana o pleno verano. Con patrón: 4 de 4.', PURPLE),
            ('Sin patrón', 'Jain 1992, Whitney 1999 y Daniels 2000 (3.663 pacientes): 3 de 32.', GRAY)]
    y = P_list(it, x0, x1, t0 + 2, 'Picos de ingreso por polaridad (P1151)', rows, lw=110, gap=4.0)
    lr = [('Insolación (6 de 9)', 66.7, OCHRE, '67 %'), ('Duración del día (5 de 9)', 55.6, OCHRE, '56 %'),
          ('Temperatura (2 de 9)', 22.2, OCHRE, '22 %'), ('Humedad o lluvia (0 de 7)', 0.0, GRAY, '0'),
          ('Presión atmosférica (0 de 3)', 0.0, GRAY, '0')]
    y = P_lolli(it, x0, x1, y + 12, 'Estudios con asociación positiva entre clima y manía (P1151)', lr, 0, 100, P100,
                suffix=' %', lw=190, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('geof14a', _fig_geof14a, 'Estacionalidad de los ingresos (P1151)')


# ================================================================== akht13
def _fig_akht13(it, x0, t0, x1, t1, cap, ext):
    s2 = [('TB I (202)', RED, 'o', True), ('TB II (112)', PURPLE, 'o', False)]
    rows = [('Semanas deprimidas', [31.5, 40.5], '31,5 y 40,5'),
            ('Mes más depresivo', [32.3, 42.1], 'ene.-feb. 32,3 · dic. 42,1'),
            ('Mes menos depresivo', [30.5, 38.7], 'jul. y oct. 30,5 · jul. 38,7'),
            ('Semanas (hipo)maníacas', [10.7, 1.6], '10,7 y 1,6')]
    y = P_multi(it, x0, x1, t0 + 2, 'Semanas con síntomas por tipo, % (P1152)', s2, rows, 0, 50, [0, 10, 20, 30, 40, 50],
                suffix=' %', lw=150, rpad=150, pitch=20.0, legrow=True, legx=x0 + 162)
    y = note(it, x0, y + 8, 'Indicador de solsticio de invierno: p 0,048 en el TB I y 0,87 en el TB II; de agosto a '
             'octubre: p 0,01 y 0,002.', x1)
    lr = [('Depresión, TB I: mayo (772)', 10.1, RED, '10,1 %'), ('Depresión, TB II: octubre (693)', 11.3, PURPLE, '11,3 %'),
          ('Elevación, TB I: marzo (502)', 10.0, RED, '10,0 %'), ('Elevación, TB II: agosto (83)', 15.7, PURPLE, '15,7 %'),
          ('Reparto uniforme', 8.3, GRAY, '8,3 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Mes con más recaídas, % de las de cada tipo (P1152)', lr, 0, 20, [0, 5, 10, 15, 20],
                suffix=' %', lw=190, pitch=16.0, rpad=80)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('akht13', _fig_akht13, 'Semanas con síntomas a lo largo del año (P1152)')


# ================================================================== torm22
def _fig_torm22(it, x0, t0, x1, t1, cap, ext):
    xl = ['Aumento lento', 'Primavera', 'Largo', 'Descenso lento', 'Otoño', 'Descenso rápido']
    y = P_lines(it, x0, x1, t0 + 2, 'Razón observado/esperado de ingresos por fotoperiodo (P1153)', [1, 2, 3, 4, 5, 6],
                [('Manía', RED, [0.93, 0.95, 1.10, 1.09, 1.00, 0.98]),
                 ('Depresión bipolar', BLUE, [0.97, 1.02, 0.97, 0.98, 1.03, 1.05])], 0.6, 6.4, [1, 2, 3, 4, 5, 6],
                0.9, 1.12, [0.9, 0.95, 1.0, 1.05, 1.1], h=110, lw=40, rpad=120, xticklabels=xl,
                ylabfmt=lambda t: ('%.2f' % t).replace('.', ','))
    cols = [(s, NAVY) for s in ['Aum. lento', 'Primavera', 'Largo', 'Desc. lento', 'Otoño', 'Desc. rápido']]
    rows = [('Manía', ['0,93*', '0,95*', '1,10*', '1,09*', '1,00', '0,98']),
            ('Dep. bipolar', ['0,97', '1,02', '0,97', '0,98', '1,03*', '1,05*'])]
    y = P_matrix3(it, x0, x1, y + 12, 'Valores por fotoperiodo (P1153)', cols, rows, lw=80, pitch=24.0)
    return note(it, x0, y - 4, '* Diferencia significativa. Aumento lento: fin del invierno; primavera: 12 h, '
                'alargándose; largo: unas 18 h; descenso lento: pleno verano; otoño: 12 h, acortándose. Fotoperiodos de '
                '71 días.', x1)


rehacer('torm22', _fig_torm22, 'Ingresos y fotoperiodo en Finlandia, 1987–2017 (P1153)')


# ================================================================== rc08
def _fig_rc08(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Ciclación rápida (86)', RED, 'o', True), ('Sin ella (872)', GRAY, 'o', False)]
    rows = [('MADRS', [18.08, 15.46], '18,1 y 15,5'), ('SAPS', [33.92, 40.32], '33,9 y 40,3'),
            ('AMDP-AT (ansiedad)', [22.69, 19.9], '22,7 y 19,9')]
    y = P_multi(it, x0, x1, t0 + 2, 'Escalas en el episodio índice, media (P1023)', s2, rows, 0, 50, [0, 10, 20, 30, 40, 50],
                lw=150, rpad=100, pitch=20.0, legrow=True, legx=x0 + 162)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Estabilizadores', [77.8, 57.9], 'p 0,0002'), ('Antidepresivos', [48.8, 28.4], 'p 0,0002'),
            ('Benzodiacepinas', [53.5, 34.6], 'p 0,0005')]
    y = P_multi(it, x0, x1, y + 16, 'Tratamiento en el año previo, % (P1023)', s2, rows, 0, 100, P100, suffix=' %', lw=150,
                rpad=100, pitch=20.0)
    return note(it, x0, y + 8, 'Estabilizadores 77,8 frente a 57,9 %; antidepresivos 48,8 frente a 28,4 %; '
                'benzodiacepinas 53,5 frente a 34,6 %. Temperamento ciclotímico: 12,5 frente a 10,2 (p < 0,0001). '
                'Enfermedad tiroidea: 15 frente a 72 pacientes (p 0,004).', x1)


rehacer('rc08', _fig_rc08, 'Ciclación rápida en la manía hospitalizada (P1023)')


# ================================================================== tund18
def _fig_tund18(it, x0, t0, x1, t1, cap, ext):
    segs = [('MDI 181 (27 %)', 27, RED), ('DMI 168 (25 %)', 25, BLUE), ('Irregular 125 (19 %)', 19, GRAY),
            ('Ciclo continuo 197 (29 %)', 29, PURPLE)]
    y = P_stack(it, x0, x1, t0 + 2, 'Patrones de curso en los 671 pacientes (P1142)', segs, h=24)
    y = note(it, x0, y + 10, 'MDI: manía, depresión, intervalo libre; DMI: depresión, manía, intervalo libre; irregular: '
             'sin orden fijo; ciclo continuo: sin intervalo libre de un mes.', x1)
    lr = [('Con ciclo continuo', 34.0, PURPLE, '34,0 %'), ('Sin ciclo continuo', 49.3, NAVY, '49,3 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Respondedores a largo plazo (P1142)', lr, 0, 100, P100, suffix=' %', lw=150,
                pitch=20.0, rpad=80)
    return note(it, x0, y + 8, 'Diferencia de tasas de éxito de −0,17 (IC del 95 %, −0,25 a −0,09), con I² del 3 %. Seis '
                'estudios observacionales: litio en monoterapia en cinco (531 pacientes) y polifarmacia en uno (140).', x1)


rehacer('tund18', _fig_tund18, 'Ciclo continuo y respuesta a largo plazo (P1142)')


# ================================================================== cala01
def _fig_cala01(it, x0, t0, x1, t1, cap, ext):
    rows = [('Litio', 'Dunner y Fieve 1974: fracaso en el 82 frente al 41 %.', NAVY),
            ('Litio', 'Kukopoulos 1980: respuesta pobre 72 %, buena 16 %.', NAVY),
            ('Carbamazepina', '23 estudios, 196 pacientes: aguda en la depresión 32 %, en la manía 52 %.', TEAL),
            ('Lamotrigina', 'Frye 2000, 23 pacientes: antidepresiva, 45 frente a 19 %.', TEAL),
            ('Divalproato', 'Abierto, 94 pacientes: manía 77 %, depresión 38 %.', PURPLE),
            ('Litio y divalproato', 'Abierto, 109 pacientes: respuesta bimodal en la mitad.', PURPLE)]
    y = P_list(it, x0, x1, t0 + 2, 'Respuesta por fármaco en la ciclación rápida (P1143)', rows, lw=130, gap=3.0)
    s3 = [('Marcada', TEAL), ('Moderada', OCHRE), ('Nula', GRAY)]
    rows = [('Manía', [77, 17, 6]), ('Depresión', [38, 34, 27])]
    y = P_rows100(it, x0, x1, y + 12, 'Profilaxis con divalproato en 94 cicladores (P1143, tabla 1)', s3, rows, lw=130,
                  pitch=26.0)
    return note(it, x0, y + 2, ext[0]['note'], x1)


rehacer('cala01', _fig_cala01, 'Tratamiento de la ciclación rápida (P1143)')


# ================================================================== vo03
def _fig_vo03(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Ciclación rápida (102)', RED, 'o', True), ('Sin ella (50)', GRAY, 'o', False)]
    rows = [('Ciclación continuada', [62, 0], '62 y 0'), ('Depresión resistente', [30, 92], '30 y 92'),
            ('Recaída en el mantenimiento', [6, 4], '6 y 4'), ('Manía resistente', [2, 4], '2 y 4'),
            ('Litio adecuado', [30, 24], '30 y 24'), ('Diagnóstico previo de depresión', [18, 34], '18 y 34')]
    y = P_multi(it, x0, x1, t0 + 2, 'Forma de la resistencia y antecedentes, % (P1144)', s2, rows, 0, 100, P100,
                suffix=' %', lw=190, rpad=80, pitch=18.0, legrow=True, legx=x0 + 202)
    rows = [('Antidepresivos', [93, 90], '93 y 90'), ('Anticonvulsivos', [73, 58], '73 y 58'),
            ('Atípicos', [37, 26], '37 y 26')]
    y = P_multi(it, x0, x1, y + 16, 'Tratamientos recibidos, % (P1144, tabla 3)', s2, rows, 0, 100, P100, suffix=' %',
                lw=190, rpad=80, pitch=18.0)
    return note(it, x0, y + 8, ext[0]['note'] + ' Litio adecuado: más de 6 meses con litemia superior a 0,6 mEq/L.', x1)


rehacer('vo03', _fig_vo03, 'Bipolares resistentes con y sin ciclación rápida (P1144)')


# ================================================================== brau90
def _fig_brau90(it, x0, t0, x1, t1, cap, ext):
    lr = [('Depresión unipolar (Angst y Strassen)', 0.2, BLUE, '0,2'),
          ('Psicosis afectiva bipolar (Angst y Strassen)', 0.4, PURPLE, '0,4'),
          ('Psicosis cicloide (Cutting y cols.)', 0.3, TEAL, '0,3'),
          ('Paranoide remitente con manía (Abrams y Taylor)', 0.54, RED, '0,54'),
          ('Esquizofrenia aguda con manía (Abrams y Taylor)', 0.94, RED, '0,94'),
          ('Esquizomanía con primer rango (Abrams y Taylor)', 0.94, RED, '0,94'),
          ('Esquizomanía sin primer rango (Abrams y Taylor)', 0.82, RED, '0,82')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Episodios por año según el diagnóstico (P1145)', lr, 0, 1, [0, 0.25, 0.5, 0.75, 1],
                lw=270, pitch=17.0, rpad=60)
    rows = [('Continuo 1', 'Angustia', 'Elación'), ('Continuo 2', 'Confusión excitada', 'Confusión inhibida'),
            ('Continuo 3', 'Hipermotilidad', 'Hipomotilidad')]
    y = P_matrix(it, x0, x1, y + 16, 'Psicosis cicloides: seis síndromes en tres continuos bipolares (P1145)',
                 ('Un polo', TEAL), ('El otro polo', TEAL), rows, lw=110, pitch=25.0)
    return note(it, x0, y + 4, 'La labilidad dentro del episodio es el criterio decisivo de las psicosis cicloides.', x1)


rehacer('brau90', _fig_brau90, 'Viraje y ciclación en las psicosis de Leonhard (P1145)')


# ================================================================== cala04a
def _fig_cala04a(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Recaída maníaca', RED, 'o', True), ('Recaída depresiva', BLUE, 'o', False)]
    rows = [('Prien 1973a, 104 · índice maníaco', [68, 26], '68 y 26'),
            ('Prien 1973b, 13 · índice depresivo', [38, 62], '38 y 62'),
            ('Bowden 2000, 94 · índice maníaco', [22, 16], '22 y 16'),
            ('Bowden 2003, 70 · maníaco o hipomaníaco', [40, 30], '40 y 30'),
            ('Calabrese 2003, 119 · índice depresivo', [16, 39], '16 y 39')]
    y = P_multi(it, x0, x1, t0 + 2, 'Recaídas con placebo según el episodio índice, % (P1147, tabla 1)', s2, rows, 0, 100,
                P100, suffix=' %', lw=230, rpad=70, pitch=18.0, legrow=True, legx=x0 + 242)
    lr = [('Lundquist, manía tras manía', 74, RED, '74 %'), ('Lundquist, depresión tras manía', 12, BLUE, '12 %'),
          ('Perris, inicio maníaco: más manías', 62, RED, '62 %'),
          ('Perris, inicio depresivo: más depresiones', 88, BLUE, '88 %'),
          ('Morgan, depresión tras hipomanía', 29, BLUE, '29 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Primera crisis y polaridad de las siguientes (P1147)', lr, 0, 100, P100, suffix=' %',
                lw=230, pitch=15.0, rpad=70)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('cala04a', _fig_cala04a, 'El episodio índice predice la polaridad de la recaída (P1147)')


# ================================================================== cala04b
def _fig_cala04b(it, x0, t0, x1, t1, cap, ext):
    groups = [('Recién maníacos', RED), ('Recién deprimidos', BLUE)]
    rows = [('Lamotrigina', [(34, 14), (16, 35)]), ('Litio', [(17, 22), (8, 38)]), ('Placebo', [(40, 30), (16, 39)])]
    y = P_pairi(it, x0, x1, t0 + 2, 'Recaída en los ensayos de 18 meses: elevación (lleno) y depresión (hueco), %', groups,
               rows, 0, 50, [0, 10, 20, 30, 40, 50], suffix=' %', lw=110, pitch=30.0, rpad=80)
    y = note(it, x0, y + 8, 'Arriba, recién maníacos; abajo, recién deprimidos (P1147). Intervenciones con placebo, '
             'elevación y depresión: 28 y 21 en los recién maníacos, 19 y 47 en los recién deprimidos; en todos los '
             'brazos de estos, 67 y 170.', x1)
    s2 = [('Manía', RED, 'o', True), ('Depresión', BLUE, 'o', False)]
    rows = [('Altshuler 2003', [18, 43], '18 y 43'), ('Strober 1990', [50, 29], '50 y 29'),
            ('Tohen 2003', [20, 20], '20 y 20')]
    y = P_multi(it, x0, x1, y + 16, 'Polaridad de la recaída en cohortes naturalistas, % (P1147)', s2, rows, 0, 60,
                [0, 15, 30, 45, 60], suffix=' %', lw=110, rpad=80, pitch=18.0, legrow=True, legx=x0 + 122)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('cala04b', _fig_cala04b, 'Recaída según el índice: ensayos modernos y cohortes (P1147)')


# ================================================================== cass01
def _fig_cass01(it, x0, t0, x1, t1, cap, ext):
    cols = [('Segundo mixto', PURPLE), ('Segundo puro', RED)]
    rows = [('DSM-III-R, primero mixto', ['3', '3']), ('DSM-III-R, primero puro', ['5', '57']),
            ('ROC, primero mixto', ['9', '4']), ('ROC, primero puro', ['9', '46'])]
    y = P_matrix3(it, x0, x1, t0 + 2, 'Primer y segundo episodio, pacientes (P1148, tabla 1)', cols, rows, lw=170,
                  pitch=23.0)
    y = note(it, x0, y - 4, 'Ambos mixtos, esperados frente a observados: 0,53 y 3 con el DSM-III-R; 2,49 y 9 con la '
             'definición ROC.', x1)
    lr = [('Manía pura que repite, DSM-III-R', 92, RED, '92 %'), ('Manía pura que repite, ROC', 84, RED, '84 %'),
          ('Mixto que repite, ROC', 69.2, PURPLE, '69 %'), ('Mixto que repite, DSM-III-R', 50, PURPLE, '50 %'),
          ('Con algún mixto, consistente, ROC', 41, GRAY, '41 %'),
          ('Con algún mixto, consistente, DSM', 27, GRAY, '27 %')]
    y = P_lolli(it, x0, x1, y + 14, 'Estabilidad del subtipo entre episodios (P1148)', lr, 0, 100, P100, suffix=' %',
                lw=210, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('cass01', _fig_cass01, 'Episodios maníacos y mixtos fieles a su tipo (P1148)')
