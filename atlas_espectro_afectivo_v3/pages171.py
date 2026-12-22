"""Atlas v4.93 · rediseño de láminas del molde antiguo (XII): vivencia de los pródromos, viraje a la manía y sus
mecanismos, síntomas residuales, cognición, impulsividad y riesgo y fenotipos juveniles.

Usa el mecanismo de pages159 y los paneles de pages160 a pages170. Las cifras y los textos son los de la tabla, las
barras y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, note  # noqa: F401
from pages160 import P_multi, P_lolli, P_forest  # noqa: F401
from pages161 import P_matrix  # noqa: F401
from pages162 import FR
from pages163 import P_list
from pages164 import P_matrix3
from pages167 import P_span, P_lines
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, GRAY, INK, LINE, text, line_top  # noqa: F401
from pages41 import para

P100 = [0, 25, 50, 75, 100]


# ================================================================== fletch13
def _fig_fletch13(it, x0, t0, x1, t1, cap, ext):
    lr = [('Hipomanía: más energía', 9, RED, '9'), ('Hipomanía: habla rápida', 8, RED, '8'),
          ('Hipomanía: menos sueño', 8, RED, '8'), ('Depresión: pensamiento negativo', 10, BLUE, '10'),
          ('Depresión: no levantarse, dormir más', 7, BLUE, '7'), ('Depresión: ansiedad', 6, BLUE, '6')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Avisos de cada polo: pacientes que los citan, de 13 (P1058)', lr, 0, 13,
                [0, 3, 6, 9, 12], lw=220, pitch=16.0, rpad=60)
    lr = [('Hipomanía: buscar estimulación social', 9, RED, '9'), ('Hipomanía: conductas de riesgo', 8, RED, '8'),
          ('Depresión: ejercicio físico', 10, BLUE, '10'), ('Depresión: quedarse en la cama', 8, BLUE, '8')]
    y = P_lolli(it, x0, x1, y + 18, 'Respuestas más citadas a los pródromos, de 13 (P1058)', lr, 0, 13, [0, 3, 6, 9, 12],
                lw=220, pitch=16.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('fletch13', _fig_fletch13, 'Pródromos y respuestas en el TB II: 13 pacientes (P1058)')


# ================================================================== bunn72a
def _fig_bunn72a(it, x0, t0, x1, t1, cap, ext):
    rows = [('Periodo normal antes de manía', 1, 4, None, RED, '1–4 días'),
            ('Periodo normal antes de hipomanía', 12, 49, None, OCHRE, '12–49 días'),
            ('Instauración de la manía', 1, 10, None, RED, '1–10 días'),
            ('Transición larga a la depresión (1)', 20, 20, 20, BLUE, '20 días'),
            ('Transición larga a la depresión (2)', 32, 32, 32, BLUE, '32 días')]
    y = P_span(it, x0, x1, t0 + 2, 'Duración de las fases, días (P1131)', rows, 0, 50, [0, 10, 20, 30, 40, 50], lw=190,
               pitch=21.0, rpad=100)
    y = note(it, x0, y + 14, ext[0]['note'], x1)
    rows = [('Depresión previa', 'Semanas o meses: retraimiento, mutismo, somnolencia.', BLUE),
            ('Normal corto', '1–4 días: precede a la manía (6 episodios).', TEAL),
            ('Normal largo', '12–49 días: precede a la hipomanía (4 episodios).', TEAL),
            ('Manía, fases 1 a 3', '1–10 días: más habla y actividad; luego ira y psicosis.', RED),
            ('Salida a depresión', 'Breve en 5 de 7: transición inestable, sin periodo normal.', PURPLE),
            ('Salida larga', '20 y 32 días en 2: mezcla de hipomanía y depresión.', PURPLE)]
    return P_list(it, x0, x1, y + 14, 'Fases del viraje (P1131)', rows, lw=130, gap=3.0)


rehacer('bunn72a', _fig_bunn72a, 'El viraje a la manía en diez episodios (P1131)')


# ================================================================== bunn72b
def _fig_bunn72b(it, x0, t0, x1, t1, cap, ext):
    lr = [('Levodopa, depresión bipolar', 85.7, RED, '6 de 7'), ('Levodopa, depresión unipolar', 9.1, BLUE, '1 de 11'),
          ('Triptófano 6,5 g/día, con manías previas', 14.3, OCHRE, '1 de 7'),
          ('Tricíclicos publicados, viraje en < 1 semana', 42.9, PURPLE, '15 de 35'),
          ('Tricíclicos publicados, antecedente maníaco', 60.0, PURPLE, '60 %'),
          ('Tricíclicos, casos propios en 4 días', 66.7, PURPLE, '2 de 3')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Hipomanía o manía con fármacos, % (P1132)', lr, 0, 100, P100, suffix=' %', lw=250,
                pitch=17.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'] + ' Con levodopa y triptófano, hipomanía; con tricíclicos, manía.', x1)
    rows = [('Tricíclicos', 'Casos propios: 2 de 3 viraron en 4 días, 2 de ellos con litio.', PURPLE),
            ('IMAO y TEC', 'Casos graves descritos de viraje a la manía.', PURPLE),
            ('AMPT', 'La alfa-metil-p-tirosina dio una salida transitoria de la manía a la eutimia.', TEAL)]
    return P_list(it, x0, x1, y + 14, 'Otros fármacos y viraje (P1132)', rows, lw=110, gap=4.0)


rehacer('bunn72b', _fig_bunn72b, 'Fármacos y viraje a la manía (P1132)')


# ================================================================== bunn70
def _fig_bunn70(it, x0, t0, x1, t1, cap, ext):
    lr = [('Secuencia depresión, normal y manía', 100, NAVY, '4 de 4'), ('Con litio a dosis constante', 75, NAVY, '3 de 4'),
          ('Caída del sueño la noche previa', 100, BLUE, '4 de 4'), ('Noradrenalina alta el día −1', 100, RED, '3 de 3'),
          ('Tricíclicos publicados, < 1 semana', 42.9, PURPLE, '15 de 35')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Proporción de episodios con cada hallazgo, % (P1133)', lr, 0, 100, P100,
                suffix=' %', lw=220, pitch=18.0, rpad=70)
    y = note(it, x0, y + 8, ext[0]['note'] + ' El descenso del sueño fue significativo (p < 0,01 frente a las noches '
             '−2 a −10).', x1)
    rows = [('REM', 'Descenso antes y durante la manía; el no REM, estable (2 episodios con EEG).', BLUE),
            ('Noradrenalina', 'Aumento el día −1, no significativo (3 episodios con orina).', RED),
            ('Adrenalina y dopamina', 'Sin cambio claro (3 episodios con orina).', GRAY)]
    return P_list(it, x0, x1, y + 14, 'Hallazgos por medida (P1133)', rows, lw=150, gap=4.0)


rehacer('bunn70', _fig_bunn70, 'Virajes a la manía tras tricíclicos y un descongestivo (P1133)')


# ================================================================== salv10a
def _fig_salv10a(it, x0, t0, x1, t1, cap, ext):
    rows = [('Tricíclicos', 11.2, 11.2, 11.2, RED, '11,2 %'), ('ISRS', 3.7, 3.7, 3.7, BLUE, '3,7 %'),
            ('Placebo', 4.2, 4.2, 4.2, GRAY, '4,2 %'), ('Venlafaxina, dos ensayos', 13.3, 29, None, PURPLE, '13,3–29 %'),
            ('Bupropión, cinco ensayos', 0, 17.9, None, TEAL, '0–17,9 %'),
            ('No tricíclicos, metaanálisis', 4.7, 4.7, 4.7, BLUE, '4,7 %')]
    y = P_span(it, x0, x1, t0 + 2, 'Tasas de viraje por clase (P1134)', rows, 0, 35, [0, 5, 10, 15, 20, 25, 30, 35],
               suffix=' %', lw=170, pitch=19.0, rpad=90)
    y = note(it, x0, y + 14, 'Tricíclicos, ISRS y placebo: datos agrupados de ensayos. Bupropión, con eutimizante. En el '
             'metaanálisis, placebo 3,8 % y tricíclicos 10 %.', x1)
    lr = [('Tricíclicos, 80 estudios (Bunney)', 9.5, RED, '9,5 %'),
          ('Tricíclicos, naturalista (Bottlender)', 34, RED, '34 %'),
          ('Fluoxetina, naturalista (Boerlin)', 12, BLUE, '12 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Viraje en otras fuentes (P1134)', lr, 0, 35, [0, 5, 10, 15, 20, 25, 30, 35],
                suffix=' %', lw=170, pitch=17.0, rpad=90)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('salv10a', _fig_salv10a, 'Viraje con antidepresivos: tasas por clase (P1134)')


# ================================================================== salv10b
def _fig_salv10b(it, x0, t0, x1, t1, cap, ext):
    rows = [('Tricíclicos', '21–35 días: más de un sistema monoaminérgico.', PURPLE),
            ('Levodopa', '7,8 días: dopamina y noradrenalina.', RED),
            ('Anfetamina', '1–5 días: liberación de dopamina.', RED),
            ('Corticoides', 'Días: eje HPA, receptor de glucocorticoides.', OCHRE),
            ('Privación de sueño', '1 noche: locus coeruleus, CREB y BDNF.', BLUE),
            ('Lamotrigina o riluzol', 'Sin viraje significativo.', GRAY)]
    y = P_list(it, x0, x1, t0 + 2, 'Intervenciones y viraje: latencia y mecanismo propuesto (P1134)', rows, lw=140,
               gap=3.0)
    rows = [('Privación de sueño: viraje', 10, 30, None, BLUE, '10–30 %'),
            ('Corticoides: síntomas psiquiátricos', 5.7, 32, None, OCHRE, '5,7–32 %'),
            ('Corticoides en bipolares', 77.8, 77.8, 77.8, OCHRE, '7 de 9'),
            ('Levodopa en depresión bipolar', 85.7, 85.7, 85.7, RED, '6 de 7')]
    y = P_span(it, x0, x1, y + 12, 'Viraje o síntomas con cada intervención, % (P1134)', rows, 0, 100, P100, suffix=' %',
               lw=200, pitch=19.0, rpad=80)
    return note(it, x0, y + 14, ext[0]['note'], x1)


rehacer('salv10b', _fig_salv10b, 'Mecanismos del viraje: latencias y tasas (P1134)')


# ================================================================== blum12
def _fig_blum12(it, x0, t0, x1, t1, cap, ext):
    rows = [('Circuito', 'Amígdala, COF, ínsula', 'Patrones distintos por polo'),
            ('Catecolaminas', 'Supersensibilidad', 'Hipomanía tras depleción con AMPT'),
            ('Serotonina', '5HTTLPR', 'Viraje con antidepresivos, sin replicar'),
            ('Señalización', 'PKC, GSK-3, CREB, BDNF', 'Val66 asociado a ciclación'),
            ('Genes nuevos', 'CACNA1C, CLOCK', 'Apenas estudiados en el viraje'),
            ('Estrés', 'Eje HPA', 'Corticoides y manía; retirada y depresión')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Candidatos al mecanismo del viraje (P1136)', ('Candidato', NAVY),
                 ('Situación', TEAL), rows, lw=110, pitch=25.0)
    rows = [('Amígdala', 'Alterada en depresión y eutimia, no en manía.', BLUE),
            ('Orbitofrontal', 'Menos activa en manía o hipomanía.', RED),
            ('Ínsula', 'Más activa en eutimia y en manía o hipomanía.', PURPLE)]
    return P_list(it, x0, x1, y + 12, 'Caras emocionales en RM funcional, sin medicación (Hulvershorn 2012)', rows,
                  lw=110, gap=4.0)


rehacer('blum12', _fig_blum12, 'Neuroimagen y candidatos al mecanismo del viraje (P1136)')


# ================================================================== mizu13
def _fig_mizu13(it, x0, t0, x1, t1, cap, ext):
    rows = [('Depresión', 'Plasticidad: deterioro moderado.', PURPLE),
            ('Manía', 'Plasticidad: deterioro mayor, no lo opuesto.', PURPLE),
            ('Estado mixto', 'Plasticidad: punto intermedio o sistemas dispares.', PURPLE),
            ('Eutimizantes y TEC', 'Plasticidad: la recuperan y mejoran ambos polos.', TEAL),
            ('Viraje por AD', 'Carga: más carga con la plasticidad ya muy dañada.', RED),
            ('Manía tras retirada', 'Ambos ejes: cae la carga y empeora la plasticidad.', NAVY)]
    y = P_list(it, x0, x1, t0 + 2, 'Fenómenos clínicos en los dos ejes: plasticidad y carga (P1137)', rows, lw=140,
               gap=4.0)
    y = note(it, x0, y + 2, 'AD: antidepresivo. Según la hipótesis, un deterioro moderado de la plasticidad produce '
                'depresión y uno mayor, manía; la carga sobre la neurotransmisión decide además la polaridad (la '
                'anfetamina activa, la reserpina deprime). Si el deterioro ya ha pasado el fondo de la depresión, el '
                'antidepresivo provoca el viraje. Hipótesis con apoyo preclínico, sin prueba en pacientes.', x1)
    # v5.19: la plasticidad en la depresión mayor (Page et al. 2024)
    y += 16
    it.append(text(x0, y, 'La plasticidad en la depresión mayor, más allá del déficit de serotonina (P1415, 2024)', 'Roboto-Bold',
                   10.4, NAVY))
    c1, c2 = x0 + 72, x0 + 72 + (x1 - x0 - 72) * 0.5
    y += 15
    it.append(text(c1, y, 'Qué se altera', 'Roboto-Bold', 8.8, GRAY))
    it.append(text(c2, y, 'Qué cambia con los antidepresivos', 'Roboto-Bold', 8.8, GRAY))
    y += 5
    for lab, a, b in (
            ('Conducta', 'Sesgo negativo y menos flexibilidad cognitiva y emocional.',
             'Los ISRS reducen el sesgo; el cambio empieza en la primera semana.'),
            ('Redes', 'Menos volumen prefrontal e hipocámpico, y menos conexión entre ambos, accumbens y amígdala.',
             'Los ISRS aumentan la actividad del accumbens y su conexión con la corteza prefrontal.'),
            ('Sinapsis', 'Menos señal BDNF-TrkB; en roedores con estrés, menos espinas dendríticas.',
             'Sube el BDNF; en roedores se recuperan las sinapsis del hipocampo.')):
        it.append(line_top(x0, y, x1, y, stroke=LINE, lw=0.5))
        it.append(text(x0, y + 13, lab, 'Roboto-Medium', 9.0, TEAL))
        ya = para(it, c1, y + 13, a, c2 - c1 - 14, size=8.8, lead=11.6, color=INK)
        yb = para(it, c2, y + 13, b, x1 - c2, size=8.8, lead=11.6, color=INK)
        y = max(ya, yb) - 3
    return y


rehacer('mizu13', _fig_mizu13, 'La manía como extensión de la depresión: dos ejes (P1137)')


# ================================================================== resid24
def _fig_resid24(it, x0, t0, x1, t1, cap, ext):
    rows = [FR('MDQ, factor 2 (conducta arriesgada e irritable)', 17.1, 5.17, 75.4, col=RED, txt='17,1 (5,17–75,4)'),
            FR('QIDS-SR16', 5.28, 3.24, 10.4, col=RED, txt='5,28 (3,24–10,4)'),
            FR('MDQ, factor 1', 1.51, 0.99, 2.47, col=GRAY, txt='1,51 (0,99–2,47)'),
            FR('Tiempo del diagnóstico al tratamiento', 0.88, 0.72, 1.01, col=GRAY, txt='0,88 (0,72–1,01)')]
    y = P_forest(it, x0, x1, t0 + 2, 'Factores asociados al residuo: OR (IC 95 %), regresión logística (P1022)', rows,
                 0.5, 100, [0.5, 1, 2, 5, 10, 20, 50, 100], lw=250, pitch=21.0, rpad=110)
    s2 = [('Con residuo (124)', RED, 'o', True), ('Sin residuo', TEAL, 'o', False)]
    rows = [('Psicológica', [12.77, 15.34], '12,77 y 15,34'), ('Física', [12.41, 14.07], '12,41 y 14,07'),
            ('Social', [12.69, 14.77], '12,69 y 14,77')]
    y = P_multi(it, x0, x1, y + 20, 'Calidad de vida (WHOQOL-BREF), media (P1022)', s2, rows, 4, 20, [4, 8, 12, 16, 20],
                lw=250, rpad=110, pitch=19.0, legrow=True, legx=x0 + 262)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('resid24', _fig_resid24, 'Síntomas residuales en la remisión (P1022)')


# ================================================================== mich08
def _fig_mich08(it, x0, t0, x1, t1, cap, ext):
    lr = [('TB I', 62.3, RED, '62,3'), ('Otros trastornos afectivos', 75.2, BLUE, '75,2'),
          ('Trastornos de ansiedad', 74.0, OCHRE, '74,0'), ('Trastornos por sustancias', 80.2, GRAY, '80,2'),
          ('Sin trastorno', 85.8, TEAL, '85,8')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Salud mental del SF-36 en NEMESIS (P1092)', lr, 0, 100, P100, lw=180, pitch=17.0,
                rpad=70)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('BOLDER (542)', 'Quetiapina 300 y 600 mg, Q-LES-Q: +11 y +12; placebo +7.', NAVY),
            ('Yatham (920)', 'TB I deprimido, SF-36: bajo en todos los dominios.', NAVY),
            ('Namjoshi (336)', 'Olanzapina añadida, QOLI: sigue a la HAM-D.', NAVY),
            ('MacQueen (64)', 'Eutímicos, SF-20: pesan los episodios depresivos.', NAVY)]
    return P_list(it, x0, x1, y + 14, 'Estudios citados en la revisión (P1092)', rows, lw=120, gap=4.0)


rehacer('mich08', _fig_mich08, 'La carga de la depresión bipolar en la calidad de vida (P1092)')


# ================================================================== cogman
def _fig_cogman(it, x0, t0, x1, t1, cap, ext):
    s4 = [('Manía (54)', RED, 'o', True), ('Depresión (32)', BLUE, 'o', True), ('Eutimia (30)', TEAL, 'sq', True),
          ('Mixto (21)', PURPLE, 'o', False)]
    rows = [('Memoria verbal', [37, 41, 45, 40], '37 · 41 · 45 · 40'),
            ('Memoria de trabajo', [14, 20.5, 25, 14], '14 · 20,5 · 25 · 14'),
            ('Velocidad psicomotora', [54, 48, 58, 46], '54 · 48 · 58 · 46'),
            ('Fluidez verbal', [44.5, 34, 56, 41], '44,5 · 34 · 56 · 41'),
            ('Atención y velocidad', [42, 41, 48, 40], '42 · 41 · 48 · 40'),
            ('Función ejecutiva', [11.5, 14, 16, 11], '11,5 · 14 · 16 · 11')]
    y = P_multi(it, x0, x1, t0 + 2, 'Rendimiento por estado, mediana (P1025, tabla 4)', s4, rows, 0, 60,
                [0, 10, 20, 30, 40, 50, 60], lw=150, rpad=130, pitch=17.0, legrow=True, legx=x0 + 162)
    lr = [('Memoria verbal', 83.2, NAVY, '83 %'), ('Velocidad psicomotora', 77.1, NAVY, '77 %'),
          ('Atención y velocidad', 70.6, NAVY, '71 %'), ('Fluidez verbal', 69.4, NAVY, '69 %'),
          ('Memoria de trabajo', 66.7, NAVY, '67 %'), ('Función ejecutiva', 61.9, NAVY, '62 %')]
    y = P_lolli(it, x0, x1, y + 16, 'Rendimiento de los bipolares en % del de los controles (P1025, tabla 2)', lr, 0, 100,
                P100, suffix=' %', lw=150, pitch=15.0, rpad=130)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('cogman', _fig_cogman, 'Cognición durante la manía y en las demás fases (P1025)')


# ================================================================== impman09
def _fig_impman09(it, x0, t0, x1, t1, cap, ext):
    cols = [('TB I (70)', RED), ('Sanos (34)', TEAL), ('p', GRAY)]
    rows = [('SSRT, ms', ['186', '150', '0,04']), ('Elección impulsiva, %', ['45', '34', '0,04']),
            ('TR en la tarea de recompensa, ms', ['1.434', '808', '0,003']), ('CPT, A′', ['0,82', '0,88', '0,03']),
            ('CPT, B″', ['0,48', '0,65', '0,04']), ('BIS-11, subescala motora', ['26', '20', '≤ 0,0004'])]
    y = P_matrix3(it, x0, x1, t0 + 2, 'Medidas de impulsividad (P1030, tabla 2)', cols, rows, lw=200, pitch=23.0)
    s2 = [('TB I', RED, 'o', True), ('Sanos', TEAL, 'o', False)]
    rows = [('Atencional', [18, 13], '18 y 13'), ('Motora', [26, 20], '26 y 20'), ('No planificada', [25, 21], '25 y 21')]
    y = P_multi(it, x0, x1, y + 10, 'Escala de Barratt (BIS-11) por subescala (P1030)', s2, rows, 0, 30,
                [0, 10, 20, 30], lw=200, rpad=90, pitch=18.0, legrow=True, legx=x0 + 212)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('impman09', _fig_impman09, 'La impulsividad de la manía en tres tareas (P1030)')


# ================================================================== barlong
def _fig_barlong(it, x0, t0, x1, t1, cap, ext):
    rows = [('TB I o II', '8 (28,6 %)', '0'), ('A TB II / a TB I', '7 / 1', '—'),
            ('Desde hipomanía subumbral', '6 de 8', '—'), ('Depresión mayor vital (MINI)', '8 de 12', '14 de 14'),
            ('Eutimizante prescrito', '6 de 11', '2 de 11')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Transición y evolución a los 10–13 años (P954, tabla 2 y texto)', ('BAR (28)', RED),
                 ('Controles (32)', TEAL), rows, lw=180, pitch=25.0)
    y = P_lines(it, x0, x1, y + 12, 'Jóvenes BAR aún sin TB a lo largo del seguimiento, n en riesgo (P954, figura)',
                [0, 1.5, 3, 4.5, 7.5, 10.5], [('BAR', RED, [28, 26, 25, 24, 22, 22])], -0.4, 11, [0, 1.5, 3, 4.5, 7.5, 10.5],
                0, 30, [0, 10, 20, 30], h=70, lw=40, rpad=110, xlab='Años de seguimiento',
                xticklabels=['0', '1,5', '3', '4,5', '7,5', '10,5'])
    return note(it, x0, y + 6, 'n en riesgo: 28, 26, 25, 24, 22 y 22. ' + ext[0]['note'], x1)


rehacer('barlong', _fig_barlong, 'Criterios de riesgo bipolar a diez años (P954)')


# ================================================================== leib03
def _fig_leib03(it, x0, t0, x1, t1, cap, ext):
    cols = [('Episodios', NAVY), ('Duración', NAVY), ('Euforia', NAVY)]
    rows = [('Estrecho', ['Sí', 'Plena', 'Sí']), ('(Hipo)manía no especificada', ['Sí', '1–3 días', 'Sí']),
            ('(Hipo)manía irritable', ['Sí', 'Plena', 'No']), ('Amplio (desregulación grave)', ['No', 'Crónica', 'Excluida'])]
    y = P_matrix3(it, x0, x1, t0 + 2, 'Rasgos que definen cada fenotipo (P1026, figuras 2 a 4)', cols, rows, lw=190,
                  pitch=25.0)
    rows = [('Estrecho', 'Criterios DSM-IV completos: manía de 7 días o hipomanía de 4, episodios demarcados y ánimo '
             'elevado o grandiosidad.', TEAL),
            ('Intermedios', 'No especificada: episodios de 1 a 3 días. Irritable: duración plena con ánimo irritable, no '
             'elevado.', OCHRE),
            ('Amplio', 'De 7 a 17 años, inicio antes de los 12, ira o tristeza la mitad del día, tres signos de '
             'hiperactivación y estallidos tres veces por semana, 12 meses o más.', RED)]
    return P_list(it, x0, x1, y + 12, 'Definición de cada fenotipo (P1026)', rows, lw=100, gap=4.0)


rehacer('leib03', _fig_leib03, 'Cuatro fenotipos de la manía juvenil (P1026)')


# ================================================================== lams13
def _fig_lams13(it, x0, t0, x1, t1, cap, ext):
    s3 = [('No especificado (88)', PURPLE, 'o', True), ('TB I (71)', RED, 'o', True), ('Sin espectro (545)', GRAY, 'sq',
                                                                                         True)]
    rows = [('Manía en un progenitor', [32.9, 42.2, 15.4], '32,9 · 42,2 · 15,4'),
            ('Trastorno de conducta', [12.5, 14.1, 6.1], '12,5 · 14,1 · 6,1'),
            ('Psicosis', [10.2, 22.5, 4.6], '10,2 · 22,5 · 4,6'),
            ('Ideación suicida', [23.0, 36.6, 15.8], '23,0 · 36,6 · 15,8'),
            ('Hospitalización psiquiátrica', [5.7, 42.2, 5.3], '5,7 · 42,2 · 5,3'),
            ('TDAH', [70.4, 62.0, 66.6], '70,4 · 62,0 · 66,6')]
    y = P_multi(it, x0, x1, t0 + 2, 'Comorbilidad, gravedad y familia, % (P1027, tablas 3 y 4)', s3, rows, 0, 100, P100,
                suffix=' %', lw=170, rpad=120, pitch=18.0, legrow=True, legx=x0 + 182)
    s2 = [('No especificado', PURPLE, 'o', True), ('TB I', RED, 'o', True)]
    rows = [('Irritabilidad', [72.7, 91.6], '72,7 y 91,6'), ('Menos sueño', [40.9, 66.2], '40,9 y 66,2'),
            ('Euforia', [78.4, 83.1], '78,4 y 83,1')]
    y = P_multi(it, x0, x1, y + 24, 'Síntomas en el peor episodio, % (P1027, tabla 5)', s2, rows, 0, 100, P100,
                suffix=' %', lw=170, rpad=120, pitch=18.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('lams13', _fig_lams13, 'TB no especificado en la consulta infantil (P1027)')
