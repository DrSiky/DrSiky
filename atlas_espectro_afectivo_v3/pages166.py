"""Atlas v4.88 · rediseño de láminas del molde antiguo (VII): manía confusional y catatónica, estructura de la manía,
modelos del espectro y estados mixtos.

Usa el mecanismo de pages159 y los paneles de pages160 a pages165. Las cifras y los textos son los de la tabla, las barras
y la ficha de cada lámina, que proceden del mismo texto completo.
"""
from pages159 import rehacer, note  # noqa: F401
from pages160 import P_multi, P_forest, P_stack, P_lolli  # noqa: F401
from pages161 import P_gbars, P_matrix, P_range  # noqa: F401
from pages162 import FR
from pages163 import P_list, P_split
from pages164 import P_matrix3
from layout31 import PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY  # noqa: F401


# ================================================================== delmania
def _fig_delmania(it, x0, t0, x1, t1, cap, ext):
    rows = [('Maníacos ingresados con estos rasgos (P996)', 15, 25, 20, RED, '15–25 %'),
            ('Manías agudas con delirium (P994)', 5, 20, 12.5, PURPLE, '5–20 %')]
    y = P_range(it, x0, x1, t0 + 2, 'Frecuencia que citan las revisiones', rows, 0, 30, [0, 10, 20, 30], suffix=' %', lw=250,
                pitch=24.0, rpad=80)
    y = note(it, x0, y + 12, 'La raya marca el punto medio del intervalo citado, no una mediana observada.', x1)
    lr = [('Mujeres', 55, GRAY, '55 %'), ('Trastorno bipolar de base', 72, RED, '72 %'),
          ('Depresión mayor de base', 8, BLUE, '8 %'), ('Manía, psicosis y delirium', 100, PURPLE, '100 %'),
          ('Respuesta total o parcial a lorazepam', 50, TEAL, '18 de 36 (50 %)'),
          ('Tratados con TEC', 58, NAVY, '21 de 36 (58 %)'), ('Remisión completa con TEC', 100, NAVY, '100 %')]
    y = P_lolli(it, x0, x1, y + 20, 'Revisión de 36 casos publicados (P996)', lr, 0, 100, [0, 25, 50, 75, 100], suffix=' %',
                lw=250, pitch=16.0, rpad=110)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('delmania', _fig_delmania, 'Manía confusional: frecuencia y tratamiento en las series publicadas (P994, P996)')


# ================================================================== nmdadm
def _fig_nmdadm(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Con manía confusional (20)', RED, 'o', True), ('Sin ella (59)', GRAY, 'o', False)]
    rows = [('Catatonía', [95, 69.5], '95 y 69,5'), ('Desinhibición', [80, 27.1], '80 y 27,1'),
            ('Impulsividad', [80, 33.9], '80 y 33,9'), ('Alteraciones de memoria', [80, 37.3], '80 y 37,3'),
            ('Ideas delirantes de grandeza', [65, 13.6], '65 y 13,6'), ('Crisis epiléptica única', [35, 11.9], '35 y 11,9')]
    y = P_multi(it, x0, x1, t0 + 2, 'Encefalitis anti-NMDAR: rasgos clínicos, % (P997)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=190, rpad=90, pitch=18.0, legrow=True, legx=x0 + 200)
    s2b = [('Con manía confusional', RED), ('Sin ella', GRAY)]
    rows = [('Días hasta el ingreso (p 0,046)', [33.5, 23.7], ['33,5', '23,7']),
            ('Días de estancia', [35.4, 56.0], ['35,4', '56,0'])]
    y = P_gbars(it, x0, x1, y + 20, 'Tiempos en días, media (P997)', s2b, rows, 0, 60, [0, 20, 40, 60], lw=190, rpad=50,
                pitch=26.0, bh=9.0)
    return note(it, x0, y + 4, ext[0]['note'], x1)


rehacer('nmdadm', _fig_nmdadm, 'Manía confusional en la encefalitis anti-NMDAR: 20 de 79 pacientes (P997)')


# ================================================================== catman77
def _fig_catman77(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Con catatonía (34)', PURPLE, 'o', True), ('Sin ella (85)', GRAY, 'o', False)]
    rows = [('Síntomas de primer rango', [21, 7], '21 y 7'), ('Ideas delirantes de grandeza', [50, 53], '50 y 53'),
            ('Ideas persecutorias', [59, 68], '59 y 68'), ('Alucinaciones auditivas', [50, 46], '50 y 46'),
            ('Confusión', [26, 27], '26 y 27'), ('Violencia', [41, 48], '41 y 48')]
    y = P_multi(it, x0, x1, t0 + 2, 'Síntomas con y sin catatonía en 123 maníacos, % (P999, tabla 2)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=190, rpad=90, pitch=18.0, legrow=True, legx=x0 + 200)
    lr = [('Maníacos ingresados, 1977 (P999)', 28, PURPLE, '28 %'), ('Maníacos ingresados, 1998 (P200)', 31.1, PURPLE,
                                                                     '31,1 %'),
          ('Muestras clínicas mixtas (P680)', 9.0, GRAY, '9,0 %')]
    y = P_lolli(it, x0, x1, y + 20, 'Catatonía según la muestra (P999, P200, P680)', lr, 0, 40, [0, 10, 20, 30, 40],
                suffix=' %', lw=210, pitch=17.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('catman77', _fig_catman77, 'Catatonía en la fase maníaca: 34 de 123 pacientes (P999)')


# ================================================================== psicodim
def _fig_psicodim(it, x0, t0, x1, t1, cap, ext):
    s2 = [('Esquizofrenia (16)', PURPLE, 'o', True), ('Manía (16)', RED, 'o', True)]
    rows = [('Pobreza de contenido del habla', [1.44, 0.13], '1,44 y 0,13'), ('Perseveración', [1.00, 0.06], '1,00 y 0,06'),
            ('Pensamiento restringido', [1.56, 0.44], '1,56 y 0,44'), ('Logorrea', [1.44, 2.19], '1,44 y 2,19'),
            ('Descarrilamiento', [1.81, 2.19], '1,81 y 2,19'), ('Circunstancialidad', [1.94, 2.56], '1,94 y 2,56')]
    y = P_multi(it, x0, x1, t0 + 2, 'Trastorno formal del pensamiento, medias en la TALD (P1002)', s2, rows, 0, 3,
                [0, 1, 2, 3], lw=200, rpad=100, pitch=18.0, legrow=True, legx=x0 + 210)
    y = note(it, x0, y + 8, 'Tras Bonferroni (p < 0,003), solo la pobreza de contenido y la perseveración separaron a los grupos.',
             x1)
    lr = [('Ansiedad', 13.4, GRAY, '13,4 %'), ('Síntomas negativos', 12.3, PURPLE, '12,3 %'),
          ('Depresión', 10.5, BLUE, '10,5 %'), ('Excitación', 10.3, RED, '10,3 %'),
          ('Síntomas positivos', 8.7, NAVY, '8,7 %')]
    y = P_lolli(it, x0, x1, y + 20, 'Cinco factores de la PANSS en 535 manías: % de la varianza (P1001)', lr, 0, 15,
                [0, 5, 10, 15], suffix=' %', lw=200, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('psicodim', _fig_psicodim, 'Psicosis maníaca y esquizofrenia: habla y dimensiones (P1001, P1002)')


# ================================================================== spot
def _fig_spot(it, x0, t0, x1, t1, cap, ext):
    rows = [FR('Excesiva familiaridad con el personal', 6.70, col=RED), FR('Desinhibición sexual', 5.18, col=RED),
            FR('Intrusividad', 4.73, col=RED), FR('Respuestas breves', 0.26, col=PURPLE),
            FR('Suspicacia', 0.22, col=PURPLE), FR('Retraimiento social', 0.19, col=PURPLE)]
    y = P_forest(it, x0, x1, t0 + 2, 'Rasgos observados en planta: odds ratio de manía (P1003)', rows, 0.1, 10,
                 [0.1, 0.25, 0.5, 1, 2, 4, 10], lw=230, pitch=17.0, rpad=60, d=('más en la esquizofrenia', 'más en la manía'))
    lr = [('Sensibilidad', 67.5, RED, '67,5 %'), ('Especificidad', 82.1, BLUE, '82,1 %'),
          ('Valor predictivo positivo', 81.9, PURPLE, '81,9 %'), ('Valor predictivo negativo', 67.9, TEAL, '67,9 %'),
          ('Exactitud', 74.1, NAVY, '74,1 %')]
    y = P_lolli(it, x0, x1, y + 18, 'Diferencia de +1 o más como punto de corte de esquizofrenia (P1003)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=230, pitch=14.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('spot', _fig_spot, 'SPOT: diez rasgos de manía y diez de esquizofrenia observados en planta (P1003)')


# ================================================================== mallmann21
def _fig_mallmann21(it, x0, t0, x1, t1, cap, ext):
    lr = [('TB I o II, DSM-IV (2011)', 24.3, NAVY, '24,3 %'), ('Con hipomanía farmacológica (2011)', 31.8, NAVY, '31,8 %'),
          ('TB II de cuatro días (1998)', 32.6, PURPLE, '32,6 %'), ('Espectro amplio (1998)', 72.1, OCHRE, '72,1 %'),
          ('Espectro amplio (2011)', 77.6, OCHRE, '77,6 %')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Bipolaridad en la depresión atípica según la definición (P1059, P1060)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=220, pitch=18.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Primero', 'Tratar y prevenir la manía; el litio, de elección.', GRAY),
            ('Depresión', 'ISRS añadido al antimaníaco, con visitas frecuentes.', GRAY),
            ('Alternativas', 'Bupropión, lamotrigina o lurasidona.', GRAY),
            ('Psicoterapia', 'TCC para la depresión y para el TLP asociado.', GRAY)]
    return P_list(it, x0, x1, y + 20, 'Pauta que propone el capítulo, opinión de experto (P1062)', rows, lw=120, gap=5.0)


rehacer('mallmann21', _fig_mallmann21, 'Depresión atípica y bipolaridad según la definición (P1059, P1060, P1062)')


# ================================================================== manstruct
def _fig_manstruct(it, x0, t0, x1, t1, cap, ext):
    rows = [('Activación psicomotora', 'Pura · muchos pensamientos a la vez (0,84), pensamiento acelerado (0,78), siempre '
             'activo (0,73).', RED),
            ('Euforia', 'Pura · juegos de palabras (0,76), sentido del humor (0,68), muchos chistes (0,57).', RED),
            ('Inestabilidad mixta', 'Mixta · cambio de pareja sexual (0,78), ignorar las normas sociales (0,66), más '
             'interés sexual (0,64).', PURPLE),
            ('Irritabilidad mixta', 'Mixta · ánimo irritable o elevado con una enfermedad médica (0,68) o con medicación '
             '(0,64).', PURPLE),
            ('Espiritualidad y psicoticismo', 'Puente · espiritual o místico (0,75), visiones (0,71), acceso directo a la '
             'verdad (0,70).', TEAL)]
    y = P_list(it, x0, x1, t0 + 2, 'Los cinco factores retenidos y sus ítems con más carga (P940, tabla 3)', rows, lw=170,
               gap=4.0, size=8.9)
    lr = [('Persistentemente bien o eufórico', 87.6, RED, '87,6 %'), ('Discutidor u hostil', 85.7, PURPLE, '85,7 %'),
          ('Experiencias místicas o visiones', 20.6, TEAL, '20,6 %'), ('Oír voces inspiradoras', 11.7, TEAL, '11,7 %')]
    y = P_lolli(it, x0, x1, y + 6, 'Ítems más y menos frecuentes en los 617 pacientes (P940, tabla 2)', lr, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=210, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('manstruct', _fig_manstruct, 'La manía a lo largo de la vida: cinco dimensiones en 617 bipolares (P940)')


# ================================================================== dailyesm
def _fig_dailyesm(it, x0, t0, x1, t1, cap, ext):
    lr = [('Ansiedad', 0.36, PURPLE, '0,36'), ('Entusiasmo enérgico', 0.33, RED, '0,33'), ('Disforia', 0.29, BLUE, '0,29'),
          ('Irritabilidad', 0.27, PURPLE, '0,27'), ('Alegría', 0.16, OCHRE, '0,16')]
    y = P_lolli(it, x0, x1, t0 + 2, 'Correlación de la HPS con la variabilidad diaria de cada afecto, r (P944)', lr, 0, 0.5,
                [0, 0.1, 0.2, 0.3, 0.4, 0.5], lw=170, pitch=17.0, rpad=60)
    y = note(it, x0, y + 8, ext[0]['note'], x1)
    rows = [('Nivel', 'Media de la semana. Negativo activado, sí (0,376); positivo, no.', PURPLE),
            ('Reactividad', 'Cambio ante sucesos negativos: mayor en el negativo y en el descontrol.', PURPLE),
            ('Variabilidad', 'Dispersión de las respuestas: negativo; positivo activado.', PURPLE),
            ('Inestabilidad', 'Cambio entre avisos seguidos: negativo y positivo.', PURPLE),
            ('Cambio brusco', 'Subida de más de 1 DT: más probable en ambos.', PURPLE),
            ('Inercia', 'Persistencia entre avisos: sin asociación.', GRAY)]
    return P_list(it, x0, x1, y + 20, 'Dinámica afectiva y personalidad hipomaníaca (P945, tablas 2–4)', rows, lw=120,
                  gap=4.0)


rehacer('dailyesm', _fig_dailyesm, 'El espectro en la vida diaria: muestreo de experiencias (P944, P945)')


# ================================================================== contrapol
def _fig_contrapol(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Leve (98)', GRAY, 'o', False), ('Moderado (158)', BLUE, 'o', True), ('Mixto (44)', PURPLE, 'o', True)]
    rows = [('Diagnóstico bipolar', [35.7, 53.8, 56.8], '35,7 · 53,8 · 56,8'),
            ('Especificador mixto DSM-5 (p 0,08)', [15.3, 11.4, 25.0], '15,3 · 11,4 · 25,0'),
            ('Depresión mixta de Koukopoulos', [42.9, 53.8, 77.3], '42 de 98 · 53,8 · 77,3'),
            ('Personalidad del grupo B', [13.3, 17.7, 54.5], '13,3 · 17,7 · 54,5'),
            ('Ideación suicida actual', [31.6, 59.5, 75.0], '31,6 · 59,5 · 75,0'),
            ('Ideación psicótica actual', [12.2, 24.7, 45.5], '12,2 · 24,7 · 45,5')]
    y = P_multi(it, x0, x1, t0 + 2, 'Tres grupos de 300 depresiones ingresadas, % (P946, tabla 3)', s3, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=200, rpad=130, pitch=17.0, legrow=True, legx=x0 + 210)
    y = note(it, x0, y + 8, 'Intentos de suicidio (media): 0,13, 0,42 y 0,77. Edad de inicio: 35,5, 28,5 y 22,0 años.', x1)
    lr = [('Leve', 1.78, GRAY, '1,78'), ('Moderado', 2.62, BLUE, '2,62'), ('Mixto', 6.90, PURPLE, '6,90')]
    y = P_lolli(it, x0, x1, y + 20, 'Factor de activación psicomotora maníaca del MOODS-SR, media (P946)', lr, 0, 8,
                [0, 2, 4, 6, 8], lw=200, pitch=15.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('contrapol', _fig_contrapol, 'Contrapolaridad en la depresión mayor: tres grupos transdiagnósticos (P946)')


# ================================================================== creat23
def _fig_creat23(it, x0, t0, x1, t1, cap, ext):
    rows = [FR('Global (k 42)', 0.11, 0.00, 0.21, col=NAVY, txt='0,11 (0,00 a 0,21); p 0,045'),
            FR('Estudios correlacionales (k 19)', 0.18, 0.08, 0.27, col=PURPLE, txt='0,18 (0,08 a 0,27)'),
            FR('Diferencias de medias (k 23)', 0.05, -0.13, 0.22, col=GRAY, txt='0,05 (−0,13 a 0,22)'),
            FR('Depresión (k 4, un estudio)', -0.51, col=BLUE, txt='−0,51; p < 0,001'),
            FR('Eutimia', 0.14, col=GRAY, txt='0,14'), FR('Subclínico', 0.17, col=PURPLE, txt='0,17; p 0,001'),
            FR('Manía (k 4, un estudio)', 0.25, col=RED, txt='0,25; p 0,097')]
    y = P_forest(it, x0, x1, t0 + 2, 'Pensamiento divergente y TB: d de Cohen por subgrupo (P1031)', rows, -0.6, 0.4,
                 [-0.6, -0.4, -0.2, 0, 0.2, 0.4], lw=200, pitch=18.0, rpad=150, log=False, ref=0)
    lr = [('Fluidez', 0.09, GRAY, '0,09'), ('Originalidad', 0.05, GRAY, '0,05'), ('Puntuación total', 0.18, PURPLE, '0,18'),
          ('Dominio verbal', 0.14, GRAY, '0,14'), ('Dominio mixto', 0.22, PURPLE, '0,22'),
          ('Escala hipomaníaca (HPS)', 0.21, PURPLE, '0,21')]
    y = P_lolli(it, x0, x1, y + 20, 'd por puntuación, dominio y escala (P1031)', lr, 0, 0.3, [0, 0.1, 0.2, 0.3], lw=200,
                pitch=14.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('creat23', _fig_creat23, 'Pensamiento divergente y TB: metaanálisis de 13 estudios (P1031)')


# ================================================================== hiermodel
def _fig_hiermodel(it, x0, t0, x1, t1, cap, ext):
    y = P_split(it, x0, x1, t0 + 2, 'Tres subclases de trastornos emocionales (P960)',
                ('Trastornos emocionales', ['clase única', 'por estructura empírica']),
                [('Bipolares', ['TB I, TB II, ciclotimia']),
                 ('Malestar (distrés)', ['Depresión mayor, distimia, ansiedad generalizada, TEPT']),
                 ('Miedo', ['Pánico, agorafobia, fobia social, fobia específica'])], cols=[RED, BLUE, TEAL])
    y = note(it, x0, y, 'Sin ubicar, a la espera de datos estructurales: TOC y trastorno de estrés agudo.', x1)
    lr = [('Ansioso-miseria', 0.33, BLUE, '0,33'), ('Externalizante', 0.29, OCHRE, '0,29'), ('Miedo', 0.29, TEAL, '0,29')]
    y = P_lolli(it, x0, x1, y + 20, 'Cargas del trastorno bipolar en los tres factores de la NCS (P960)', lr, 0, 1,
                [0, 0.25, 0.5, 0.75, 1], lw=170, pitch=18.0, rpad=60)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('hiermodel', _fig_hiermodel, 'Watson (2005): un modelo jerárquico de los trastornos emocionales (P960)')


# ================================================================== biaxial
def _fig_biaxial(it, x0, t0, x1, t1, cap, ext):
    cols = [('Rango deficiente', BLUE), ('Rango normal', GRAY), ('Rango excesivo', RED)]
    rows = [('Tonicidad hipertónica', ['Bipolar latente IV', '—', 'Bipolar I clásico']),
            ('Tonicidad normal', ['Depresión sin hipomanía', 'Sin enfermedad', 'Manía unipolar']),
            ('Tonicidad hipotónica', ['Bipolar latente V', 'Bipolar III', 'Bipolar II'])]
    y = P_matrix3(it, x0, x1, t0 + 2, 'Fenotipos que predice el cruce de los dos ejes (P949, tabla 2)', cols, rows, lw=150,
                  pitch=30.0)
    rows = [('Hipertónica', 'Litio, valproato, carbamazepina.', PURPLE),
            ('Hipotónica', 'Lamotrigina.', TEAL)]
    y = P_list(it, x0, x1, y + 4, 'Respuesta que predice el modelo según la tonicidad (P949)', rows, lw=150, gap=6.0)
    return note(it, x0, y + 2, 'Rango: eje neuroquímico, del déficit al exceso de transducción. Tonicidad: eje neuroeléctrico, '
                'de excitabilidad por canales iónicos y la ATPasa de Na+/K+. Hipótesis sin contraste.', x1)


rehacer('biaxial', _fig_biaxial, 'Modelo biaxial: rango y tonicidad del ánimo (P949)')


# ================================================================== hopfield
def _fig_hopfield(it, x0, t0, x1, t1, cap, ext):
    rows = [('Nivel', 'Simulación de redes neuronales', 'Circuito y neurotransmisor'),
            ('Mecanismo', 'Ruido que impide fijar un recuerdo', 'Más dopamina y más receptores D2/3'),
            ('Expresión', 'Saltos de un plan de discurso a otro', 'Recompensa y decisión impulsiva'),
            ('Frontera', 'La sobrecarga da el patrón esquizofreniforme', 'Más D2/3 estriatales en el TB psicótico'),
            ('Datos clínicos', 'Ninguno', 'Indirectos, de PET y fMRI')]
    y = P_matrix(it, x0, x1, t0 + 2, 'Los dos modelos, lado a lado (P1036, P1035)', ('Red con ruido (1987)', PURPLE),
                 ('Recompensa y dopamina (2022)', RED), rows, lw=110, pitch=30.0)
    return note(it, x0, y + 2, 'Simulaciones de 1987: con 3 a 13 recuerdos y 220 ejecuciones, los aciertos cayeron por encima '
                'de 8 recuerdos; la manía se modeló con 5 a 7 recuerdos y temperatura alta, y la red no se estabilizaba en 15 '
                'ciclos.', x1)


rehacer('hopfield', _fig_hopfield, 'Ruido neural y recompensa: dos modelos de la manía (P1035, P1036)')


# ================================================================== mixspec
def _fig_mixspec(it, x0, t0, x1, t1, cap, ext):
    s3 = [('Leve', PURPLE), ('Moderado', BLUE), ('Grave', NAVY)]
    rows = [('Depresión en el TDM', [26.0, 5.6, 0.2], ['26,0 %', '5,6 %', '0,2 %']),
            ('Depresión en el TB I', [34.0, 11.4, 0.8], ['34,0 %', '11,4 %', '0,8 %']),
            ('Depresión en el TB II', [33.8, 16.9, 3.9], ['33,8 %', '16,9 %', '3,9 %']),
            ('Manía en el TB I', [20.4, None, None], ['20,4 %', '', '']),
            ('Hipomanía en el TB II', [5.1, None, None], ['5,1 %', '', ''])]
    y = P_gbars(it, x0, x1, t0 + 2, 'Episodios con rasgos mixtos según la intensidad exigida (P956)', s3, rows, 0, 40,
                [0, 10, 20, 30, 40], lw=170, rpad=50, pitch=34.0, bh=9.4, fmt=lambda v: '%d %%' % v)
    s2 = [('Con síntomas depresivos', PURPLE, 'o', True), ('Sin ellos', RED, 'o', False)]
    rows = [('Euforia', [44.0, 84.7], '44,0 y 84,7'), ('Ansiedad e irritabilidad', [72.4, 27.1], '72,4 y 27,1')]
    y = P_multi(it, x0, x1, y + 14, 'Manía con y sin síntomas depresivos en IMPACT, % de pacientes (P174)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, rpad=90, pitch=18.0, legrow=True, legx=x0 + 180)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('mixspec', _fig_mixspec, 'Especificador mixto del DSM-5 en depresiones y manías (P956, P174)')


# ================================================================== mixbenazzi
def _fig_mixbenazzi(it, x0, t0, x1, t1, cap, ext):
    s2 = [('TDM (125)', BLUE, 'o', True), ('TB (92)', PURPLE, 'o', True)]
    rows = [('Irritabilidad', [15.2, 64.1], '15,2 y 64,1'), ('Fuga de ideas', [20.0, 58.7], '20,0 y 58,7'),
            ('Agitación psicomotora', [48.8, 59.8], '48,8 y 59,8 (n. s.)'), ('Distraibilidad', [14.4, 40.2], '14,4 y 40,2'),
            ('Locuacidad', [15.2, 31.5], '15,2 y 31,5'), ('Actividades arriesgadas', [1.6, 17.4], '1,6 y 17,4')]
    y = P_multi(it, x0, x1, t0 + 2, 'Síntomas (hipo)maníacos durante la depresión, % (P957)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, rpad=110, pitch=17.0, legrow=True, legx=x0 + 180)
    y = note(it, x0, y + 8, 'Depresión mixta de Benazzi en el 62,0 % de los bipolares y el 12,8 % de los TDM; rasgos mixtos del '
             'DSM-5 en el 7,6 y el 0 %. Área bajo la curva: 0,798 con todos los síntomas y 0,722 sin los solapados.', x1)
    s2 = [('Sensibilidad', RED, 'o', True), ('Especificidad', BLUE, 'o', False)]
    rows = [('Depresión mixta de Benazzi', [55.1, 87.2], '55,1 y 87,2'), ('Rasgos mixtos del DSM-5', [5.1, 100], '5,1 y 100')]
    y = P_multi(it, x0, x1, y + 20, 'Diagnóstico de bipolaridad: sensibilidad y especificidad (P957)', s2, rows, 0, 100,
                [0, 25, 50, 75, 100], suffix=' %', lw=170, rpad=110, pitch=17.0)
    return note(it, x0, y + 8, ext[0]['note'], x1)


rehacer('mixbenazzi', _fig_mixbenazzi, 'Rasgos mixtos del DSM-5 frente a depresión mixta de Benazzi (P957)')
