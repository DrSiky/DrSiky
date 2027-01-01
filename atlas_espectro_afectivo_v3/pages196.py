"""Atlas v5.26 · paneles al pie de láminas existentes (P1447–P1489, L32–L35 y L30).

Cada panel completa la lámina que ya trata el asunto. La figura se elige según el dato: bosque para OR, HR, RR, SMD y
prevalencias con intervalo; barras para proporciones; matriz para fases, posiciones enfrentadas o medidas; escalera para un
orden sin magnitudes. Las páginas citadas en el texto se resuelven con las claves de POS48 entre llaves.
"""
import re
from math import sin, pi
from pages194 import (componer, _head, _tabla, _eje, _lin, _logx, _whisk, _barra, dot, text, ctext, rect_top, line_top, sw,
                      B, M, R, PURPLE, TEAL, NAVY, RED, OCHRE, BLUE, INK, GRAY, LINE, WHITE)


def bos(head, rows, a, z, ticks, ref=None, lab=170, plot=190, lead=14, log=True, tres=112):
    """Bosque: rows = (rótulo, valor, inferior, superior, texto, color); sin intervalo si inferior es None."""
    def f(it, x, y):
        _head(it, x, y, head)
        X = (_logx if log else _lin)(x + lab, x + lab + plot, a, z)
        yy = y + 14
        _eje(it, X, yy - 8, yy + lead * len(rows) - 7, ticks, ref)
        for s, v, lo, hi, t, c in rows:
            it.append(text(x, yy + 3, s, M, 8.6, INK))
            if lo is not None:
                _whisk(it, X, yy, lo, hi, c, lw=1.4)
            dot(it, X(v), yy, 3.9, c)
            it.append(text(x + lab + plot + 12, yy + 3, t, M, 8.5, c))
            yy += lead
    return f


def tab(cols, rows, lead=13.0, size=8.6, colors=None):
    def f(it, x, y):
        _tabla(it, x, y, cols, rows, lead=lead, size=size, colors=colors)
    return f


def barras(head, rows, tope=100.0, lab=180, plot=280, lead=15, h=9):
    """rows = (rótulo, valor, texto, color)"""
    def f(it, x, y):
        _head(it, x, y, head)
        yy = y + 13
        for s, v, t, c in rows:
            it.append(text(x, yy + 3, s, M, 8.6, INK))
            it.append(rect_top(x + lab, yy - h / 2, x + lab + plot * v / tope, yy + h / 2, 1, fill=c, stroke=None, lw=0))
            it.append(text(x + lab + plot * v / tope + 6, yy + 3, t, M, 8.6, c))
            yy += lead
        it.append(line_top(x + lab, y + 5, x + lab, yy - lead / 2 - 1, stroke=GRAY, lw=0.8))
    return f


def f_escalera(it, x, y):
    """Orden de la carga genética de esquizofrenia; la altura solo indica orden."""
    _head(it, x, y, 'Carga común de riesgo de esquizofrenia, de mayor a menor (L32, pág. 76); orden, sin escala')
    base = y + 58
    for k, (s, c) in enumerate((('Esquizofrenia', PURPLE), ('Esquizoafectivo bipolar', PURPLE), ('Bipolar I', TEAL),
                                ('Bipolar II', TEAL), ('Sin trastorno', GRAY))):
        g = x + 108 * k
        it.append(rect_top(g, base - (46 - 9 * k), g + 100, base, 2, fill=c, stroke=None, lw=0))
        ctext(it, g + 50, base + 10, s, M, 8.6, INK)


def f_gradiente(it, x, y):
    _head(it, x, y, 'Gradiente del neurodesarrollo (L32, págs. 77–79); orden, sin escala')
    paso, base = 108, y + 52
    for k, (s, c) in enumerate((('Discapacidad intelectual', NAVY), ('Autismo y TDAH', NAVY), ('Esquizofrenia', PURPLE),
                                ('Esquizoafectivo', PURPLE), ('Trastorno bipolar', TEAL))):
        g = x + paso * k
        it.append(rect_top(g, base - (40 - 7.5 * k), g + 100, base, 2, fill=c, stroke=None, lw=0))
        ctext(it, g + 50, base + 11, s, M, 8.4, INK)
    yy = base + 27
    it.append(text(x, yy, 'Hacia el trastorno bipolar aumentan', B, 8.4, GRAY))
    it.append(line_top(x + 2 * paso, yy - 3, x + 5 * paso - 14, yy - 3, stroke=TEAL, lw=1.6))
    it.append(line_top(x + 5 * paso - 20, yy - 6, x + 5 * paso - 14, yy - 3, stroke=TEAL, lw=1.6))
    it.append(line_top(x + 5 * paso - 20, yy, x + 5 * paso - 14, yy - 3, stroke=TEAL, lw=1.6))
    it.append(text(x + 2 * paso, yy + 11, 'síntomas maníacos y depresivos; psicosis congruente con el ánimo', R, 8.6, INK))


def f_momento(it, x, y):
    _head(it, x, y, 'Momento de inicio (L33, pág. 282)')
    g0, g1, cy, am = x, x + 176, y + 42, 22
    it.append(line_top(g0, cy, g1, cy, stroke=LINE, lw=0.8))
    pt = [(g0 + (g1 - g0) * k / 60.0, cy - am * sin(2 * pi * (k / 60.0) + pi / 2)) for k in range(61)]
    for (a, b), (c, d) in zip(pt, pt[1:]):
        it.append(line_top(a, b, c, d, stroke=NAVY, lw=1.6))
    dot(it, pt[13][0], pt[13][1], 4.2, BLUE)
    dot(it, pt[45][0], pt[45][1], 4.2, RED)
    it.append(text(pt[13][0] + 8, pt[13][1] - 6, 'en el descenso', M, 8.2, BLUE))
    it.append(text(pt[45][0] + 8, pt[45][1] + 10, 'en el ascenso', M, 8.2, RED))
    it.append(text(x, y + 77, 'Azul: puede empeorar antes de mejorar.', R, 8.0, GRAY))
    it.append(text(x, y + 86.8, 'Rojo: acompaña la mejoría o eleva en exceso.', R, 8.0, GRAY))
    bos('Antidepresivo 52 frente a 8 semanas: HR (P1485)',
        [('Cualquier episodio', 0.68, 0.43, 1.10, '0,68 (0,43–1,10)', GRAY),
         ('Manía o hipomanía', 2.28, 0.86, 6.08, '2,28 (0,86–6,08)', RED),
         ('Recurrencia depresiva', 0.43, 0.25, 0.75, '0,43 (0,25–0,75)', BLUE)],
        0.2, 7, (0.25, 0.5, 1, 2, 5), 1, lab=106, plot=150, lead=17)(it, x + 214, y)


def f_fases(it, x, y):
    y2 = _tabla(it, x, y, [('Fase', 0), ('Papel de la psicoterapia (L35, pág. 36; E6)', 120)],
                [('Manía', 'solo apoyo; el tratamiento es farmacológico'),
                 ('Hipomanía', 'primero el fármaco; TCC cuando haya hecho efecto, hacia los dos meses'),
                 ('Depresión', 'TCC junto al tratamiento farmacológico')])
    bos('Recurrencia en ensayos: OR (P1486; E2)',
        [('Manualizadas frente a tratamiento habitual', 0.56, 0.43, 0.74, '0,56 (0,43–0,74)', TEAL),
         ('Familia o grupo frente a formato individual', 0.12, 0.02, 0.94, '0,12 (0,02–0,94)', TEAL)],
        0.018, 1.5, (0.02, 0.1, 0.5, 1), 1, lab=200, plot=200)(it, x, y2 + 6)


def f_lesion(it, x, y):
    _head(it, x, y, 'Lado de la lesión en 201 casos focales (P1457)')
    _barra(it, x, y + 7, 520, [(60.7, 'solo derecha, 60,7 %', PURPLE, WHITE), (27.9, 'bilateral u otros, 27,9 %', LINE, INK),
                               (11.4, '11,4 %', TEAL, WHITE)], h=15)
    it.append(text(x + 520 * 0.886, y + 32, 'solo izquierda', M, 8.2, TEAL))
    _head(it, x, y + 41, 'Causa (P1457)')
    _barra(it, x, y + 48, 520, [(51.3, 'vascular, 51,3 %', NAVY, WHITE), (20.4, 'tumoral, 20,4 %', OCHRE, WHITE),
                                (28.3, 'otras, 28,3 %', LINE, INK)], h=15)


def f_colom(it, x, y):
    barras('Media de recurrencias en cinco años (P1489)', [('Psicoeducación en grupo', 3.86, '3,86', TEAL),
           ('Grupo no estructurado', 8.37, '8,37', GRAY)], tope=8.37, lab=135, plot=300, lead=14)(it, x, y)
    barras('Media de días con episodio en cinco años (P1489)', [('Psicoeducación en grupo', 154, '154', TEAL),
           ('Grupo no estructurado', 586, '586', GRAY)], tope=586, lab=135, plot=300, lead=14)(it, x, y + 46)


def f_insomnio(it, x, y):
    barras('Recaída a los seis meses, % (P1467)', [('(Hipo)maníaca, TCC-I', 4.6, '4,6 %', TEAL),
           ('(Hipo)maníaca, psicoeducación', 31.6, '31,6 %', GRAY), ('Cualquiera, TCC-I', 13.6, '13,6 %', TEAL),
           ('Cualquiera, psicoeducación', 42.1, '42,1 %', GRAY)], tope=50, lab=140, plot=118, lead=15)(it, x, y)
    bos('Manía: descenso en la YMRS a la semana (P1468)', [('Gafas ámbar', 14.1, 9.7, 18.5, '14,1', TEAL),
        ('Gafas claras', 1.7, -4.0, 7.4, '1,7', GRAY)], -5, 20, (0, 10, 20), 0, lab=66, plot=120, log=False, lead=17)(it, x + 316, y)


def f_voces(it, x, y):
    barras('Voces en 21 personas con TB (P1504)', [('Hablan en segunda persona', 71.4, '71,4 %', PURPLE), ('Dan órdenes', 52.4, '52,4 %', PURPLE),
           ('Comentan actos o pensamientos', 47.6, '47,6 %', PURPLE)], tope=100, lab=138, plot=110, lead=19)(it, x, y)
    x += 318
    _head(it, x, y, 'Alucinaciones por modalidad, % (P1505)')
    X = _lin(x + 112, x + 330, 0, 80)
    _eje(it, X, y + 6, y + 82, (0, 20, 40, 60, 80))
    for k, (s, tb, dm, ez) in enumerate((('Auditivas', (11, 63), (5, 40), (64, 80)), ('Visuales', (26,), (23,), ()),
                                         ('Táctiles o somáticas', (29,), (39,), ()), ('Olfativas o gustativas', (17,), (12,), ()))):
        yy = y + 16 + 18.5 * k
        it.append(text(x, yy + 3, s, M, 8.6, INK))
        for vs, c, dy in ((tb, PURPLE, -3.6), (dm, BLUE, 3.6), (ez, GRAY, 0)):
            if len(vs) == 2:
                it.append(line_top(X(vs[0]), yy + dy, X(vs[1]), yy + dy, stroke=c, lw=3.2))
            elif vs:
                dot(it, X(vs[0]), yy + dy, 3.2, c)
    lx = x + 112
    for s, c in (('Bipolar', PURPLE), ('Depresión mayor', BLUE), ('Esquizofrenia (auditivas)', GRAY)):
        dot(it, lx + 3, y + 102, 3, c)
        it.append(text(lx + 9, y + 105, s, M, 8.0, INK))
        lx += 9 + sw(s, M, 8.0) + 10


NM = '−'
PANELES = [
    ('catman77', 'P1498 (1973)', TEAL, 440, 'El precedente: la manía tomada por esquizofrenia (P1498, 1973)',
     'Taylor y Abrams describieron a 52 pacientes con manía, 48 de ellos ingresados con el diagnóstico de esquizofrenia. La irritabilidad fue mucho '
     'más frecuente que la euforia. Remitieron siete de los ocho pacientes con catatonía o síntomas de primer rango. Es un solo centro '
     'y una muestra marcada por el error diagnóstico previo (E5).',
     barras('Síntomas en 52 pacientes con manía (P1498)', [
         ('Irritabilidad', 80.8, '80,8 %', RED), ('Alucinaciones auditivas', 48.1, '48,1 %', PURPLE),
         ('Delirios de persecución', 42.3, '42,3 %', PURPLE), ('Euforia', 30.8, '30,8 %', RED),
         ('Catatonía', 13.5, '13,5 %', NAVY), ('Primer rango', 11.5, '11,5 %', PURPLE)], lab=140, plot=330, lead=11.2, h=7.4)),
    ('p48', 'P1500 (1985), P1501 (2020)', PURPLE, 400, '¿Hay una frontera entre la esquizofrenia y las demás psicosis? (P1500 y P1501)',
     'Dos estudios amplios llegan a conclusiones opuestas. Cloninger y colaboradores hallaron una distribución bimodal de los síntomas, con un punto '
     'de rareza que separa la esquizofrenia de los demás trastornos. Dwyer y colaboradores obtuvieron cinco subgrupos que no '
     'coinciden con los diagnósticos: el depresivo reunía un 40,5 % de esquizofrenia y un 46,6 % de TB. La discrepancia sigue abierta (E4).',
     tab([('', 0), ('Discontinuidad: P1500 (1985)', 62), ('Continuidad: P1501 (2020)', 338)],
         [('Muestra', '500 pacientes ambulatorios, de 6 a 12 años', '1.223 pacientes de 18 centros'),
          ('Medida', 'cuatro síntomas psicóticos, menos uno por euforia', '188 variables, agrupadas sin el diagnóstico'),
          ('Hallazgo', 'más de un punto: sensibilidad 69 %, especificidad 98 %', 'cinco subgrupos, con validación en 458'),
          ('Bipolares', '2 de 19 clasificados como esquizofrenia', '46,6 % del subgrupo depresivo'),
          ('Herencia', 'parecido familiar en la presencia de esquizofrenia', 'riesgo poligénico diagnóstico: sin diferencias'),
          ('Límite', 'diagnóstico y escala comparten síntomas', 'validación de la misma cohorte')], size=8.3, lead=13)),
    ('atpd02', 'P1502, P1503 (1993)', PURPLE, 440, 'Influir y ser influido: la otra cara del primer rango (P1502 y P1503, 1993)',
     'La vivencia de influir en los demás con el propio pensamiento es la inversa de la pasividad, y la clínica suele olvidarla (P1502; E6). En 25 '
     'pacientes, ambas aparecieron en la manía y en la esquizofrenia. Los autores concluyen que sus características no '
     'permiten el diagnóstico diferencial. La muestra es muy pequeña y no hay comparación estadística (P1503; E5).',
     tab([('Grupo (P1503)', 0), ('Pasividad', 170), ('Actividad', 310)],
         [('Manía o episodio mixto (10)', 'presente', 'presente'),
          ('Esquizofrenia paranoide (15)', 'presente', 'presente, nunca sin pasividad'),
          ('Sentido de la influencia', 'de los otros al paciente', 'del paciente a los otros')], lead=18)),
    ('psychdep', 'P1504 (2023), P1505 (2025)', PURPLE, 330, 'Cómo son las voces y las demás alucinaciones (P1504 y P1505)',
     'En 21 personas con TB que oían voces, estas aparecían también fuera de los episodios, y solo un tercio reconocía que el humor de la voz se '
     'parecía al propio; no hay grupo de comparación y son casos graves (E5). Las frecuencias por modalidad proceden de una '
     'revisión narrativa de estudios muy distintos en tamaño y método (E6).', f_voces),
    # ---------------------------------------------------------------- nosología, historia y clínica
    ('energya', 'P1447 (2019), P1448 (2021), P1449 (2017)', TEAL, 470, 'Tres cohortes: cuánto se estrecha el diagnóstico (P1447–P1449)',
     'Exigir ánimo y energía a la vez excluye entre un tercio y dos tercios de los cuadros, según la muestra (E4). En la red BCN, '
     'el ánimo elevado multiplicó por 8,65 la probabilidad de más energía. Los excluidos del STEP-BD no evolucionaron de otro modo, '
     'de modo que el criterio reduce la frecuencia sin delimitar una enfermedad distinta (I).',
     barras('Descenso al exigir ánimo y energía a la vez', [
         ('BCN: visitas con (hipo)manía', 34, '34 % (907 pacientes)', TEAL),
         ('STEP-BD: episodio al entrar', 48, '48 % (4.360 pacientes)', TEAL),
         ('CADIC: seguimiento', 50, '50 % (373 recién diagnosticados)', PURPLE),
         ('CADIC: visita inicial', 62, '62 %', PURPLE)], lab=160, plot=290)),
    ('maniabehav', 'P1450 (2014)', TEAL, 470, 'Actividad motora de 24 horas: más irregular en los dos polos (P1450)',
     'La actigrafía de pacientes ingresados matiza la imagen de la manía como simple exceso de movimiento. La actividad media fue baja en la '
     'depresión; en la manía no superó a la de los controles. En ambos polos, el movimiento cambió más de un minuto al siguiente en relación con su '
     'dispersión. Por la mañana, la manía tuvo un patrón más complejo que la depresión. Son 58 personas, la mayoría de los pacientes con '
     'medicación: el dato describe grupos y no diagnostica (E4).',
     tab([('Registro de 24 horas, media (DE)', 0), ('Manía (18)', 190), ('Depresión (12)', 300), ('Controles (28)', 420)],
         [('Actividad por minuto', '157 (84)', '128 (76)*', '203 (71)'),
          ('Variabilidad minuto a minuto, %', '113,7 (41,8)', '150,5 (62,4)*', '99,1 (21,5)'),
          ('Variabilidad/dispersión', '0,774 (0,094)*', '0,828 (0,098)*', '0,675 (0,077)'),
          ('* Diferencia significativa frente a los controles.', '', '', '')], lead=15)),
    ('psicoman', 'P1456 (2022)', TEAL, 470, 'Con qué frecuencia hay psicosis: metaanálisis (P1456, 2022)',
     'A lo largo de la vida, la psicosis aparece en casi dos de cada tres personas con bipolar I y en una de cada cinco con bipolar II. En un '
     'momento dado es mucho más frecuente en la manía que en la depresión. En muestras de ingresados con bipolar I sube al 71 % (E2).',
     bos('Prevalencia de síntomas psicóticos, % (IC 95 %)', [
         ('Bipolar I, a lo largo de la vida', 63, 57.5, 68, '63 (57,5–68)', PURPLE),
         ('Bipolar II, a lo largo de la vida', 22, 14, 33, '22 (14–33)', PURPLE),
         ('En la manía', 57, 47, 66, '57 (47–66)', RED),
         ('En la depresión bipolar', 13, 7, 23.5, '13 (7–23,5)', BLUE)], 0, 80, (0, 20, 40, 60, 80), lab=160, plot=250, log=False)),
    ('sassint', 'H · L30 (2026)', PURPLE, 400, 'Vivencia y contratransferencia en el PDM-3 (L30, págs. 788–792)',
     'El manual psicodinámico describe cómo se vive cada estado y qué despierta en quien lo trata. Advierte de un error frecuente: tomar por '
     'organización narcisista o histriónica una conducta que es hipomaníaca (pág. 791). Es consenso de expertos (E6).',
     tab([('Estado', 0), ('Vivencia', 92), ('Relación y contratransferencia', 330)],
         [('Manía', 'energía como poder o presión; dormir es perder el tiempo', 'desconcierto y hostilidad del terapeuta'),
          ('Ciclotimia', 'el sentido de sí oscila con el ánimo', 'entender su origen reduce la confusión'),
          ('Anaclítica', 'desamparo y miedo al abandono', 'cuesta expresar el enfado'),
          ('Introyectiva', 'autocrítica, culpa e inutilidad', 'rupturas y autocrítica del terapeuta')], size=8.3)),
    ('kraepcrit', 'L32 (2026)', PURPLE, 440, 'La dicotomía ante la genómica (Owen, 2026; L32, págs. 76–79)',
     'Esquizofrenia y trastorno bipolar comparten buena parte del riesgo común (rg 0,7). Dentro del bipolar, la carga de esquizofrenia es mayor '
     'con psicosis, y más aún si es incongruente con el ánimo. Owen concluye que ese riesgo se ajusta mejor a los síntomas que a '
     'los diagnósticos (E6, sobre estudios E4).', f_escalera),
    ('perugi11', 'P1482 (2011)', TEAL, 470, 'El trastorno límite a diez años (P1482, 2011)',
     'El curso ayuda a separar ambos diagnósticos. De 175 pacientes con trastorno límite, la gran mayoría dejó de cumplir criterios en '
     'diez años y pocos recayeron, al revés que en un trastorno recurrente del ánimo (I). El funcionamiento social, en cambio, siguió '
     'deteriorado y mejoró poco (E4).',
     barras('Trastorno límite, seguimiento de diez años (P1482)', [('Remisión de 12 meses o más', 85, '85 %', TEAL),
                                                                   ('Recaída tras remitir', 12, '12 %', RED)], lab=150, plot=300, lead=20, h=12)),
    ('creatfamily', 'P1455 (2011), P1453 (2010), P1454 (2013)', TEAL, 440, 'Registros suecos: profesión creativa y rendimiento (P1453–P1455)',
     'En la población sueca, las profesiones creativas son más frecuentes en las personas con trastorno bipolar y en sus padres y hermanos sanos, '
     'no en la depresión unipolar. Las notas escolares dibujan dos extremos: riesgo mayor con las excelentes (HR 3,79; 2,11–6,82; solo '
     'varones) y con las peores (HR 1,86; 1,06–3,28). En un millón de reclutas, el riesgo bajó al subir la inteligencia; en el bipolar sin '
     'comorbilidad reapareció en el extremo alto (p = 0,03). E4.',
     bos('Profesión creativa: OR frente a controles (P1455)', [
         ('Trastorno bipolar', 1.35, 1.22, 1.48, '1,35 (1,22–1,48)', PURPLE),
         ('Sus padres', 1.44, 1.29, 1.60, '1,44 (1,29–1,60)', PURPLE),
         ('Sus hermanos', 1.33, 1.20, 1.48, '1,33 (1,20–1,48)', PURPLE),
         ('Esquizofrenia', 0.98, 0.88, 1.08, '0,98 (0,88–1,08)', GRAY),
         ('Depresión unipolar', 0.94, 0.90, 0.99, '0,94 (0,90–0,99)', BLUE)], 0.8, 1.7, (0.8, 1, 1.25, 1.6), 1, lab=130, plot=280, lead=14)),
    ('hopfield', 'P1451 (2012), P1452 (2015)', TEAL, 400, 'Recompensa y metas: tres alteraciones distintas (P1451 y P1452)',
     'Las personas con trastorno bipolar persiguen metas ambiciosas y responden más al incentivo; alcanzar una meta importante precede a más '
     'síntomas maníacos en los meses siguientes (P1451). La señal estriatal separa los cuadros por su dirección. Son revisiones narrativas: apoyan el mecanismo sin '
     'probar que cause la manía (E6).',
     tab([('Cuadro', 0), ('Señal estriatal de recompensa (P1452)', 190)],
         [('Manía e hipomanía', 'elevada'), ('Depresión mayor', 'atenuada'), ('Síntomas negativos', 'atenuada'),
          ('Síntomas psicóticos positivos', 'asignada a estímulos irrelevantes')])),
    ('wino93', 'P1460 (2016)', TEAL, 440, 'Adversidad en la infancia: metaanálisis (P1460, 2016)',
     'Con 19 estudios, la adversidad infantil fue más frecuente en el trastorno bipolar que en controles sanos (OR 2,63; 2,00–3,47). El abuso '
     'emocional tuvo la asociación mayor; la pérdida de un progenitor no se asoció. Es un factor inespecífico y casi siempre recordado en '
     'retrospectiva (E2 sobre estudios E4).',
     bos('OR frente a controles sanos (IC 95 %)', [
         ('Abuso emocional', 4.04, 3.12, 5.22, '4,04 (3,12–5,22)', RED), ('Abuso físico', 2.86, 2.22, 3.69, '2,86 (2,22–3,69)', RED),
         ('Negligencia emocional', 2.62, 2.03, 3.38, '2,62 (2,03–3,38)', OCHRE), ('Abuso sexual', 2.58, 2.08, 3.20, '2,58 (2,08–3,20)', RED),
         ('Pérdida de un progenitor', 1.16, 0.75, 1.78, '1,16 (0,75–1,78)', GRAY)], 0.7, 6, (0.75, 1, 2, 4), 1, lab=140, plot=270, lead=11)),
    ('demman', 'P1457 (2020)', TEAL, 440, 'Manía por lesión cerebral: predomina el lado derecho (P1457, 2020)',
     'De 211 casos publicados, 201 tenían una lesión focal, y seis de cada diez estaba solo en el hemisferio derecho. En las 56 lesiones '
     'trazadas, el predominio se mantuvo en regiones temporales y subcorticales. Son casos publicados, con sesgo de selección: orientan '
     'la búsqueda en una primera manía tardía, pero no dan prevalencias (E5).', f_lesion),
    # ---------------------------------------------------------------- curso
    ('keller86', 'P1458 (2010)', TEAL, 440, 'El tipo de episodio fija el tiempo de recuperación (P1458, 2010)',
     'En 219 pacientes con bipolar I seguidos hasta 25 años, la mitad de los episodios se resolvió en 13 semanas y más de tres cuartas '
     'partes en un año. La hipomanía remite antes; el ciclado sin intervalo, mucho después. Un inicio grave retrasa la recuperación '
     '(HR 0,75) (E4).',
     bos('Recuperación frente a la depresión mayor: HR (IC 95 %)', [
         ('Hipomanía', 4.50, 3.47, 5.85, '4,50 (3,47–5,85)', TEAL), ('Depresión menor', 2.03, 1.62, 2.53, '2,03 (1,62–2,53)', BLUE),
         ('Manía', 1.71, 1.37, 2.14, '1,71 (1,37–2,14)', RED), ('Ciclado sin intervalo', 0.44, 0.35, 0.55, '0,44 (0,35–0,55)', PURPLE)],
         0.3, 7, (0.5, 1, 2, 4), 1, lab=125, plot=280)),
    ('conversion', 'P1459 (2012)', TEAL, 440, 'Dentro del espectro: progresión de jóvenes en 4,5 años (P1459, 2012)',
     'En 201 jóvenes con ciclotimia, bipolar no especificado o bipolar II, la progresión fue frecuente. La sensibilidad del sistema de '
     'aproximación conductual predijo el paso a bipolar II; el inicio temprano y la impulsividad, el paso a bipolar I. Muestra '
     'universitaria estadounidense (E4).',
     barras('Cambio de diagnóstico durante el seguimiento', [
         ('Ciclotimia o NOS a bipolar II', 42.1, '42,1 % de 57', PURPLE), ('Ciclotimia o NOS a bipolar I', 10.5, '10,5 % de 57', RED),
         ('Bipolar II a bipolar I', 17.4, '17,4 % de 144', RED)], tope=50, lab=160, plot=280, lead=18, h=11)),
    ('manpred', 'P1469 (2016)', TEAL, 440, 'Tras la manía: cuánto mantener el antipsicótico (P1469, 2016)',
     'En 159 pacientes en remisión, mantener 24 semanas la risperidona o la olanzapina junto al litio o el valproato retrasó la recaída; '
     'prolongarla a 52 no añadió protección al conjunto y costó 3,2 kg. Con olanzapina, la tendencia favoreció seguir (HR 0,48; '
     '0,17–1,32); con risperidona, retirar (1,85; 1,00–3,41) (E3).',
     bos('Cualquier episodio del ánimo: HR (IC 95 %)', [
         ('24 semanas frente a ninguna', 0.53, 0.33, 0.86, '0,53 (0,33–0,86)', TEAL),
         ('52 semanas frente a ninguna', 0.63, 0.39, 1.02, '0,63 (0,39–1,02)', GRAY),
         ('52 semanas frente a 24', 1.18, 0.71, 1.99, '1,18 (0,71–1,99)', GRAY)], 0.25, 3, (0.25, 0.5, 1, 2), 1, lab=160, plot=250, lead=17)),
    ('kess18', 'P1484 (2004)', TEAL, 1045, 'Después del primer episodio: la recaída crece con cada ingreso (P1484, 2004)',
     'El registro danés siguió desde el primer alta a 9.417 pacientes con depresión y a 1.106 con trastorno bipolar entre 1994 y 1999. La tasa de reingreso '
     'aumentó con el número de episodios previos en ambos trastornos. Al descontar la propensión de cada persona a recaer, el efecto persistió en las mujeres y dejó de ser significativo en los hombres. '
     'La tasa no mejoró a lo largo del periodo, pese a los fármacos disponibles. Cuenta solo ingresos: describe los casos más graves (E4).', None),
    ('sanc17', 'P1473 (2016)', TEAL, 440, 'Remediación funcional: qué queda al año (P1473, 2016)',
     'El ensayo multicéntrico español comparó 21 sesiones de remediación funcional con psicoeducación y con tratamiento habitual en 239 pacientes '
     'eutímicos. Al año, la mejoría del funcionamiento se mantenía (interacción p = 0,049). El cambio dentro del grupo fue moderado (d = 0,49) y '
     'la diferencia con el tratamiento habitual, pequeña (d = 0,18) (E3).',
     barras('Remediación funcional: FAST total, media (más es peor)', [
         ('Al inicio', 30.94, '30,9 (DE 10,2)', GRAY), ('A los 12 meses', 24.71, '24,7 (DE 13,6)', TEAL)], tope=40, lab=110, plot=330, lead=24, h=15)),
    ('rec402', 'L35 (2024)', PURPLE, 400, 'Recuperarse no es solo dejar de tener síntomas (L35, págs. 10–11)',
     'Rakitzi y Georgila distinguen dos sentidos de la recuperación y piden atender a ambos. Medirla antes del tratamiento y a los 3, 6, 12 y 24 '
     'meses permite saber si una pauta que controla los síntomas devuelve también la vida cotidiana. Su programa, de 140 sesiones, solo '
     'tiene un piloto con cinco personas (pág. 63): interesa el marco, no la eficacia (E6).',
     tab([('', 0), ('Como resultado', 82), ('Como proceso', 318)],
         [('Quién valora', 'clínicos y pruebas psicométricas', 'la persona y su familia'),
          ('Con qué', 'escala de Altman, WHODAS 2.0', 'RAS-DS, autoinforme'),
          ('Qué recoge', 'síntomas, discapacidad y funcionamiento', 'lo que importa, futuro, manejo, pertenencia'),
          ('Cuándo', 'antes, después y en el seguimiento', 'de forma continua'),
          ('Obligación', 'ofrecer y evaluar tratamientos eficaces', 'participar y consultar las dificultades')], lead=15)),
    ('conu06', 'P1466 (2013)', TEAL, 440, 'Atención especializada desde los primeros ingresos (P1466, 2013)',
     'En Dinamarca, 158 pacientes dados de alta de su primer, segundo o tercer ingreso por manía o trastorno bipolar se asignaron a una clínica '
     'especializada, con fármacos y psicoeducación en grupo, o a la atención habitual. La clínica redujo los reingresos. El ensayo prueba el '
     'conjunto, no cada componente, e invita a empezar pronto (E3).',
     bos('Reingreso, clínica especializada frente a habitual: HR (IC 95 %)', [
         ('Reingreso psiquiátrico', 0.60, 0.37, 0.97, '0,60 (0,37–0,97)', TEAL)], 0.3, 1.5, (0.4, 0.6, 1, 1.5), 1, lab=130, plot=270, lead=22)),
    # ---------------------------------------------------------------- comorbilidad y poblaciones
    ('sudbp', 'P1479 (2024)', TEAL, 1045, 'Alcohol: el consumo precede al empeoramiento (P1479, 2024)',
     'En 584 personas con trastorno bipolar y una mediana de 9 años de seguimiento, un consumo de alcohol más problemático anticipó más depresión, más síntomas (hipo)maníacos y peor '
     'rendimiento laboral en los seis meses siguientes; el empeoramiento del ánimo no anticipó más consumo. El efecto fue pequeño y mayor en el bipolar II (E4).', None),
    ('dxyouth23', 'P1480 (2010)', TEAL, 440, 'La irritabilidad crónica no es un bipolar en ciernes (P1480, 2010)',
     'Durante una mediana de 28,7 meses, solo uno de los 84 jóvenes con desregulación grave del ánimo tuvo un episodio (hipo)maníaco, frente a '
     'más de la mitad de los 93 con bipolaridad definida por episodios. El resultado apoya reservar el diagnóstico para la irritabilidad '
     'que aparece en episodios (E4).',
     barras('Episodio (hipo)maníaco o mixto en el seguimiento', [('Desregulación grave del ánimo', 1.2, '1,2 % (1 de 84)', GRAY),
            ('Bipolar de fenotipo estricto', 62.4, '62,4 % (58 de 93)', RED)], lab=155, plot=300, lead=22, h=13)),
    ('agesex', 'P1481 (2026)', TEAL, 1045, 'Perimenopausia: un periodo de más riesgo (P1481, 2026)',
     'De 14 estudios de 2018 a 2026, los de base poblacional sitúan en la perimenopausia una incidencia mayor de primera manía (en el Biobanco del Reino Unido, el doble que antes; '
     'IRR 2,12; 1,30–3,52). En quien ya tiene el trastorno aumentan la depresión y la ansiedad; la (hipo)manía da resultados mixtos. Faltan ensayos (E2 sobre E4).', None),
    ('repro678', 'E · P1462 (2017), P1461 (2018) | H · L33 (2020)', TEAL, 440, 'Litio en el embarazo: el riesgo y la litemia (L33, P1461, P1462 y P712)',
     'El primer registro, retrospectivo, multiplicó por 400 el riesgo de anomalía de Ebstein; los estudios controlados lo situaron entre 1,2 y 7,7 '
     '(L33, págs. 21 y 23), en línea con la cohorte de la p. {p508}. La litemia cae durante la gestación y rebota tras el parto. Los autores '
     'proponen medirla con regularidad hasta la semana 34, cada semana hasta el parto y dos veces por semana en las dos siguientes (E4). Quien ha '
     'tenido manía por falta de sueño presenta más psicosis posparto (OR 2,09; 1,47–2,97; E4): proteger el sueño materno forma parte del plan '
     '(L33, págs. 221–222; E6).',
     bos('Cambio medio de la litemia, % (IC 95 %); 113 embarazos (P1462)', [
         ('Primer trimestre', -24, -35, -15, '−24 (−35 a −15)', BLUE), ('Segundo trimestre', -36, -47, -27, '−36 (−47 a −27)', BLUE),
         ('Tercer trimestre', -21, -30, -13, '−21 (−30 a −13)', BLUE), ('Posparto', 9, 2, 15, '+9 (+2 a +15)', RED)],
         -50, 20, (-40, -20, 0, 20), 0, lab=110, plot=290, log=False, lead=18)),
    # ---------------------------------------------------------------- neurobiología
    ('crad09', 'L32 (2026)', PURPLE, 440, 'De 2009 a 2026: el gradiente del neurodesarrollo (Owen; L32, págs. 77–79)',
     'Las variantes raras pesan más en la discapacidad intelectual y menos en el trastorno bipolar. En las psicosis, el déficit cognitivo previo sigue '
     'el mismo orden. Owen propone un continuo con varias dimensiones: esquizofrenia y bipolar difieren en cuánto interviene el '
     'neurodesarrollo, no como enfermedades separadas (E6, sobre estudios E4).', f_gradiente),
    ('nune21', 'P1465 (2019)', TEAL, 440, 'Qué rasgos clínicos acompañan a la respuesta: metaanálisis (P1465, 2019)',
     'En 71 estudios y más de 12.000 pacientes, el rasgo más ligado a la respuesta al litio fue la secuencia de manía, depresión e intervalo '
     'libre. La ciclación rápida y la psicosis la hicieron menos probable. También respondieron mejor quienes empezaron más tarde y lo '
     'tomaron con menos años de enfermedad. Son asociaciones de estudios sobre todo observacionales: orientan, no excluyen a nadie (E2).',
     bos('Respuesta al litio: OR (IC 95 %)', [
         ('Secuencia manía, depresión, intervalo', 4.27, 2.61, 6.97, '4,27 (2,61–6,97)', TEAL),
         ('Familiares con trastorno bipolar', 1.61, 1.03, 2.52, '1,61 (1,03–2,52)', TEAL),
         ('Síntomas psicóticos', 0.52, 0.34, 0.79, '0,52 (0,34–0,79)', RED),
         ('Ciclación rápida', 0.30, 0.17, 0.53, '0,30 (0,17–0,53)', RED)], 0.15, 8, (0.25, 0.5, 1, 2, 5), 1, lab=180, plot=230, lead=18)),
    # ---------------------------------------------------------------- tratamiento
    ('nitz15', 'L34 (2018), P1487 (2017)', TEAL, 440, 'Protocolo Unificado: trabajar también la euforia (L34, págs. 86–110)',
     'Parte del neuroticismo como rasgo común a ansiedad y ánimo, y aplica a la euforia las mismas técnicas que al miedo o la tristeza. '
     'En un piloto con 29 pacientes, 18 sesiones añadidas al tratamiento habitual redujeron la ansiedad y la depresión más que '
     'este solo (d > 0,80) (E3, muestra pequeña).',
     tab([('Paso', 0), ('Aplicación al trastorno bipolar', 122)],
         [('Conductas de la euforia', '«¿me parecería correcto si estuviera en calma, o deprimido?»'),
          ('Antes de actuar', '«¿es la acción más útil ahora?»; aplazarla'),
          ('Sensaciones físicas', 'reconocer la activación sin seguirla (módulo 6)'),
          ('Relato del episodio', 'qué factores confluyeron, sin juicio moral')], lead=14)),
    ('psychosocial', 'P1486 (2021), L35 (2024)', TEAL, 440, 'Cuándo iniciar la psicoterapia y qué previene (L35 y P1486)',
     'La fase decide qué psicoterapia cabe. En 39 ensayos con 3.863 pacientes, las terapias manualizadas añadidas a la medicación redujeron las '
     'recurrencias casi a la mitad. La psicoeducación con práctica guiada previno más en familia o en grupo que en formato individual, con un '
     'intervalo muy amplio. La terapia cognitivo-conductual, la familiar y la interpersonal actuaron más sobre los síntomas que sobre las '
     'recurrencias. Antes de empezar otra, conviene preguntar qué no funcionó en las previas (L35, pág. 17).', f_fases),
    ('psico22', 'P1489 (2009)', TEAL, 440, 'El efecto dura cinco años (P1489, 2009)',
     'Veintiuna sesiones semanales de psicoeducación en grupo, frente a reuniones sin contenido estructurado, redujeron las recurrencias y '
     'el tiempo enfermo cinco años después. Se incluyeron 120 pacientes eutímicos y 99 completaron el seguimiento. '
     'El ensayo procede de un solo centro (Barcelona) (E3).', f_colom),
    ('chronoisbd', 'P1467 (2015), P1468 (2016)', TEAL, 440, 'Dos ensayos: insomnio y oscuridad virtual (P1467 y P1468)',
     'La TCC del insomnio adaptada al bipolar I, frente a psicoeducación, redujo los días en episodio (3,3 frente a 25,5) y la recaída (hipo)maníaca en '
     '58 pacientes. Llevar gafas que bloquean la luz azul de 18:00 a 8:00 durante una semana aceleró la mejoría de la manía en 23 '
     'ingresados con medicación (d = 1,86). Ambos son pequeños y piden réplica (E3).', f_insomnio),
    ('moodstab', 'L33 (2020)', PURPLE, 1045, 'Otra definición: un solo fármaco para los dos polos (Putman, 2020; L33, págs. 143–144)',
     'Putman advierte de que no hay consenso y de que el término se ha extendido a los antipsicóticos por su efecto antimaníaco, en parte por interés comercial. Llama estabilizador a un único fármaco '
     'que previene o reduce las elevaciones, las depresiones y los estados mixtos espontáneos, y excluye los antidepresivos. Coincide con Ghaemi en exigir los dos polos, pero admite la reducción del episodio y no solo su prevención (E6, I).', None),
    ('adghaemi', 'P1485 (2023) | H · L33 (2020)', TEAL, 400, 'Cuándo se inicia y cuánto se mantiene (L33 y P1485, 2023)',
     'Según la fase en que se empiece, un antidepresivo puede parecer nocivo o eficaz sin serlo (E6). En 177 pacientes con bipolar I en remisión, '
     'mantener escitalopram o bupropión 52 semanas, y no 8, no redujo el total de episodios. Previno depresiones con más elevaciones del '
     'ánimo, y el ensayo se detuvo antes de tiempo (E3).', f_momento),
    ('adherence', 'P1472 (2018), P1474 (2022)', TEAL, 440, 'Temperamento y refuerzo de la adherencia (P1472 y P1474)',
     'En nueve estudios y 1.138 personas, los temperamentos ciclotímico, irritable y depresivo se asociaron a peor adherencia, con mucha '
     'heterogeneidad (I² del 88 al 95 %; E2). Un programa que trata el obstáculo de cada paciente se probó en 184 personas con mala adherencia: '
     'a los seis meses mejoraron la toma (p = 0,001) y el funcionamiento más que con educación, sin diferencias en los síntomas (E3).',
     bos('Peor adherencia según el temperamento: SMD (IC 95 %) (P1474)', [
         ('Ciclotímico', -0.872, -1.51, -0.24, '−0,87 (−1,51 a −0,24)', PURPLE), ('Irritable', -0.773, -1.17, -0.37, '−0,77 (−1,17 a −0,37)', RED),
         ('Depresivo', -0.758, -1.38, -0.14, '−0,76 (−1,38 a −0,14)', BLUE)], -1.6, 0.2, (-1.5, -1, -0.5, 0), 0, lab=90, plot=300, log=False, lead=22)),
    ('metab24', 'P1478 (2013)', TEAL, 440, 'El peso ganado puede tratarse: ensayo de 18 meses (P1478, 2013)',
     'Un programa de control del peso y ejercicio en centros de rehabilitación, con 291 personas con trastorno mental grave (22 % bipolar), logró '
     'una diferencia de 3,2 kg que seguía creciendo al año y medio. El índice de masa corporal inicial era de 36,3. La intervención conductual '
     'es viable aunque se mantenga la medicación (E3).',
     barras('Pérdida del 5 % del peso o más a los 18 meses', [('Programa conductual', 37.8, '37,8 %', TEAL),
            ('Control', 22.7, '22,7 %', GRAY)], tope=50, lab=120, plot=320, lead=26, h=16)),
    # ---------------------------------------------------------------- resistencia y suicidio
    ('res811', 'L33 (2020), L35 (2024)', PURPLE, 440, 'Un fármaco que deja de funcionar: qué comprobar (L33, pág. 284; L35, pág. 15)',
     'Rakitzi y Georgila exigen tres condiciones para hablar de resistencia: diagnóstico correcto, tratamiento adecuado y respuesta '
     'insuficiente. La llaman primaria si falta la respuesta desde el principio y secundaria si se pierde después de una buena respuesta. '
     'Putman pide, ante esa pérdida, formular al menos una hipótesis antes de cambiar el fármaco: la tolerancia farmacológica no está '
     'demostrada en pacientes y la causa no buscada hará fracasar también el tratamiento siguiente (E6).',
     tab([('Ámbito', 0), ('Pregunta (L33, pág. 284)', 120)],
         [('Toma', '¿sigue tomando el fármaco?'), ('Respuesta inicial', '¿se ha perdido una respuesta placebo?'),
          ('Enfermedad', '¿empeora o cambia el cuadro de base?'), ('Diagnóstico', '¿era incorrecto?'),
          ('Sustancias', '¿ha variado el consumo de alcohol o cannabis?'), ('Absorción', '¿se ha añadido fibra que la reduzca?'),
          ('Presentación', '¿ha cambiado el tipo o la marca?')], lead=14)),
    ('trbd22', 'P1488 (2026)', TEAL, 440, 'Pramipexol para la depresión anhedónica (P1488, 2026)',
     'En 85 pacientes con depresión y anhedonia, unipolar o bipolar, añadir pramipexol durante nueve semanas redujo la anhedonia más que el placebo '
     '(g = 0,62). El ensayo no se limitó a la depresión bipolar resistente, y de él solo se recoge el resumen: apoya elegir por el síntoma '
     'dominante, no una indicación general (E3).',
     bos('Diferencia frente a placebo en la SHAPS (IC 95 %)', [
         ('Anhedonia, 9 semanas', -4.04, -6.89, -1.18, '−4,04 (−6,89 a −1,18)', TEAL)], -8, 2, (-8, -4, 0), 0, lab=120, plot=270, log=False, lead=22)),
    ('tecbd', 'P1470 (2017)', TEAL, 440, 'La práctica de un centro: 500 pacientes con TEC (P1470, 2017)',
     'En Pisa, siete de cada diez pacientes con trastorno bipolar grave o resistente respondieron, en todas las fases y sobre todo en la catatonía. '
     'La mayor duración del episodio predijo la falta de respuesta. '
     'Es una serie sin grupo de control (E5).',
     barras('Respuesta (CGI de mejoría de 2 o menos)', [
         ('Catatonía', 80.8, '80,8 %', PURPLE), ('Manía', 75, '75 %', RED), ('Estado mixto', 72.9, '72,9 %', OCHRE),
         ('Depresión', 68.1, '68,1 %', BLUE)], lab=100, plot=350)),
    ('eskbd', 'P1471 (2012)', TEAL, 440, 'El antecedente: ketamina intravenosa en depresión bipolar (P1471, 2012)',
     'En 15 pacientes con depresión bipolar resistente tratados con litio o valproato, una infusión de 0,5 mg/kg mejoró el ánimo y la ideación '
     'suicida en 40 minutos, y el efecto duró hasta el tercer día. Respondió en algún momento el 79 %, y nadie con placebo. Ensayo cruzado '
     'de dosis única: prueba rapidez, no mantenimiento (E3).',
     bos('Ketamina frente a placebo: d (IC 95 %)', [
         ('Depresión, 40 minutos', 0.89, 0.61, 1.16, '0,89 (0,61–1,16)', TEAL), ('Depresión, día 1', 0.70, 0.42, 0.98, '0,70 (0,42–0,98)', TEAL),
         ('Depresión, día 2', 0.65, 0.37, 0.93, '0,65 (0,37–0,93)', TEAL), ('Ideación, 40 minutos', 0.98, 0.64, 1.33, '0,98 (0,64–1,33)', PURPLE)],
         0, 1.5, (0, 0.5, 1, 1.5), 0, lab=125, plot=270, log=False)),
    ('sui823', 'P1476 (2019), P1483 (2014)', TEAL, 440, 'Preguntar por la ideación no basta para estimar el riesgo (P1476 y P1483)',
     'La ideación se asocia al suicidio (OR 3,41), pero más de la mitad de quienes murieron no la habían comunicado, y la gran mayoría de '
     'quienes la comunican no muere por suicidio. Tras una autolesión atendida en el hospital, la mortalidad por suicidio es del 1,6 % al año y del '
     '3,9 % a los cinco. Negar la ideación no cierra la evaluación (E2).',
     bos('Ideación como predictor de suicidio, % (IC 95 %) (P1476)', [
         ('Sensibilidad', 41, 35, 48, '41 (35–48)', RED), ('Especificidad', 86, 76, 92, '86 (76–92)', TEAL),
         ('Valor predictivo positivo a 9,1 años', 1.7, 0.9, 3.2, '1,7 (0,9–3,2)', GRAY)], 0, 100, (0, 25, 50, 75, 100), lab=175, plot=250, log=False, lead=17)),
    ('lisuic17', 'P1463 (2020), P1464 (2011)', TEAL, 440, 'Litio en el agua de consumo: solo datos ecológicos (P1463 y P1464)',
     'En 15 estudios ecológicos, las zonas con más litio natural en el agua tuvieron menos mortalidad por suicidio, con mucha heterogeneidad '
     '(I² del 83 %). En el este de Inglaterra no hubo asociación. Las dosis son muy inferiores a las terapéuticas y el diseño no mide a '
     'los individuos: es una hipótesis, no un argumento clínico (E4).',
     bos('Litio en el agua y tasa de suicidio: β (IC 95 %) (P1463)', [
         ('Total', -0.27, -0.47, -0.08, '−0,27 (−0,47 a −0,08)', TEAL), ('Hombres', -0.26, -0.56, 0.03, '−0,26 (−0,56 a 0,03)', GRAY),
         ('Mujeres', -0.13, -0.24, -0.02, '−0,13 (−0,24 a −0,02)', TEAL)], -0.6, 0.1, (-0.6, -0.4, -0.2, 0), 0, lab=80, plot=310, log=False, lead=18)),
    ('sui832', 'P1475 (2021), P1477 (2016)', TEAL, 440, 'Intervenciones breves con ensayo (P1475 y P1477)',
     'En seis estudios y 3.536 pacientes, los planes de seguridad redujeron la conducta suicida (NNT 16) sin cambiar la ideación (E2). El programa '
     'ASSIP, tres sesiones centradas en el relato del intento y cartas durante dos años, redujo su repetición (E3).',
     barras('Repetición del intento a 24 meses (P1477; 60 por grupo)', [
         ('ASSIP y tratamiento habitual', 8.3, '8,3 %', TEAL), ('Tratamiento habitual', 26.7, '26,7 %', GRAY)], tope=35, lab=145, plot=230, lead=17, h=11)),
    ('lithhist', 'L32 (2026)', TEAL, 440, 'Carl Lange y el litio: una depresión recurrente propia (L32, págs. 22–23)',
     'El neuropatólogo danés Carl Lange (1834–1900) describió una depresión periódica distinta de la maniacodepresiva y la trató con sales de '
     'litio, incluidas en la Materia Medica danesa desde 1863. Su hermano Fritz (1842–1907), psiquiatra de asilo, defendió una causa tóxica. '
     'Kraepelin rechazó la entidad sin ponerla a prueba clínica. La hipótesis úrica era errónea; la recurrencia sin manía que delimitó '
     'sigue en discusión (I).',
     tab([('', 0), ('Lange', 70), ('Kraepelin', 300)],
         [('Cuadro', 'falta de ánimo y de alegría, sin delirios', 'una fase maníaca inadvertida'),
          ('Causa', 'herencia y sedimento de ácido úrico', 'la gota era rara en sus pacientes'),
          ('Litio', 'tratamiento alcalino, con dieta', 'lo usó en la epilepsia')])),
]


def apply(pages, pos):
    """Compone los paneles; las láminas sin clave propia se localizan por su página y se comprueba su título."""
    pos = dict(pos)
    for k, n, tit in (('rec402', 402, 'Discapacidad psicosocial según'), ('p508', 508, 'Embarazo y lactancia'),
                      ('repro678', 678, 'Seguridad reproductiva'), ('res811', 811, 'Resistencia al tratamiento: definiciones'),
                      ('sui823', 823, 'Riesgo suicida: evaluación'), ('sui832', 832, 'Cronograma de riesgo'), ('p48', 231, 'Psicosis cicloide (Leonhard)')):
        assert any(x['k'] == 'text' and x['text'].startswith(tit) for x in pages[n]), (k, n, tit)
        pos[k] = n
    pan = [tuple(re.sub(r'\{(\w+)\}', lambda m: str(pos[m.group(1)]), v) if isinstance(v, str) else v for v in p) for p in PANELES]
    return componer(pages, pos, pan, tope=728, piso=600)
