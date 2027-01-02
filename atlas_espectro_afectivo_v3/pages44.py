"""Atlas v3.15: siete láminas nuevas sobre la v3.14.

Fuente: 22 artículos añadidos a la carpeta «Bipolaridad y otras güías» el 28 y el 29-nov-2026 (P287–P308). Popovic 2012
ya figuraba como P89. Clave F/E/I/H/G. Las remisiones «p. N» usan la numeración de la v3.11 y se recalculan al construir.
Metadatos verificados en PubMed el 29-nov-2026; las cifras proceden de los textos completos aportados por el autor. No
prescriptivo."""
import pages43 as P43
from pages43 import tag_ok, bars, trow, X2, X3  # noqa: F401
from pages41 import panel, dot, num, ctext, card_row, subtitle, chip, para, GREEN, DEP, MAN, DEPL, MANL, SOFT  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED
from pages38 import split_bar


def _table(it, x0, top, cols, rows, size=10.2, lead=14.0, head=10.4, pitch=None):
    """cols: [(título, x)]; rows: listas de textos. Devuelve la base inferior."""
    for ttl, x in cols:
        it.append(text(x, top, ttl, 'Roboto-Bold', head, NAVY))
    it.append(line_top(x0, top + 8, cols[-1][1] + 300, top + 8, stroke=LINE, lw=0.8))
    y = top + 28
    xs = [c[1] for c in cols] + [None]
    for r in rows:
        hmax = 1
        for k, cell in enumerate(r):
            w = (xs[k + 1] - xs[k] - 12) if xs[k + 1] else 1123 - xs[k]
            lines = wrap(cell, 'Roboto-Medium' if k == 0 else 'Roboto-Regular', size, w)
            for j, ln in enumerate(lines):
                it.append(text(xs[k], y + j * lead, ln, 'Roboto-Medium' if k == 0 else 'Roboto-Regular', size, INK if k == 0 else GRAY))
            hmax = max(hmax, len(lines))
        y += hmax * lead + 8
        it.append(line_top(x0, y - 12, 1123, y - 12, stroke=LINE, lw=0.4))
    return y


# ================================================================== V · polaridad predominante: cohortes y contradicciones
def polcohorts(n, part):
    it = new_page('Polaridad predominante: cohortes, definiciones y contradicciones', 'PARTE %s  ·  CURSO · POLARIDAD V' % part,
                  tag_ok('E · P287 (2008), P288 (2019), P289 (2018), P290 (2019), P291 (2021) | E · RS P292 (2019) | I · la cifra depende de la regla | relación con p. 56'), n)
    subtitle(it, 'La proporción de cada polaridad cambia con la regla de clasificación y la población; el pronóstico de la maníaca se contradice entre cohortes.')
    t0, t1 = 128.0, 404.0
    panel(it, 50, t0, 1141, t1, 'Reparto según la regla · 773 pacientes con 10 o más años de enfermedad, India, 2021 (P291)', accent=BLUE)
    it.append(text(68, t0 + 62, 'Regla de Barcelona (2/3 de los episodios de un polo)', 'Roboto-Medium', 11, INK))
    split_bar(it, 68, 1123, t0 + 80, [(45.8, MAN, 'maníaca'), (20.6, DEP, 'depresiva'), (33.6, SOFT, 'indeterminada')], h=26)
    it.append(text(68, t0 + 176, 'Índice de Harvard (más de la mitad de los episodios)', 'Roboto-Medium', 11, INK))
    split_bar(it, 68, 1123, t0 + 194, [(56.1, MAN, 'maníaca'), (31.6, DEP, 'depresiva'), (12.3, SOFT, 'indeterminada')], h=26)
    para(it, 68, t1 - 18, 'Con la misma muestra, la indeterminada pasa del 33,6 % al 12,3 % al cambiar la regla. En Finlandia (P288, 191 TB I y II, 2019) '
         'el reparto basal fue 16 % maníaca, 36 % depresiva y 48 % sin polaridad.', 1050, size=10.2, lead=14)
    t2 = 418.0
    panel(it, 50, t2, 1141, 618, '¿Peor pronóstico la maníaca o la depresiva? Tres cohortes', accent=RED)
    cols = [('Estudio', 68), ('Diseño', 268), ('Intentos de suicidio', 520), ('Otros hallazgos', 760)]
    rows = [['Rosa 2008 · P287', '149 eutímicos, Porto Alegre; transversal', 'Más en la depresiva (2,13 frente a 1,18)',
             'Depresiva: más años sin diagnóstico (F 14,43), inicio más precoz'],
            ['Belizario 2018 · P289', '87 ambulatorios, São Paulo; 7 años', 'Más en la maníaca',
             'Maníaca: más ingresos y episodios psicóticos; el 67 % conserva su polaridad'],
            ['Pallaskorpi 2019 · P288', '191 TB I y II, Jorvi; 5 años prospectivos', 'Menos en la maníaca',
             'Maníaca: más tiempo eutímica, menos ansiedad, más psicosis']]
    _table(it, 68, t2 + 58, cols, rows, size=10.2, lead=14)
    card_row(it, [
        dict(title='Revisión sistemática', pill='E · P292', body=[
            '16 estudios hasta 2016: la maníaca se asocia a inicio maníaco y consumo previo; la depresiva, a más recaídas, más riesgo suicida, '
            'ansiedad, rasgos mixtos y diagnóstico tardío. Pocos estudios prospectivos.']),
        dict(title='Predecir sin contar episodios', pill='E · P290', body=[
            'Un bosque aleatorio con 148 pacientes clasificó maníaca frente a depresiva con un AUC de 0,75. Variables: edad del primer '
            'episodio depresivo, ingresos, TB II, inicio maníaco, psicosis, tabaco.']),
        dict(title='Lectura para el atlas', pill='I', body=[
            'La polaridad es útil para el grupo, no para el individuo: la clasificación cambia con el tiempo de observación (P288) y con la '
            'regla (P291). La discrepancia sobre el suicidio sigue abierta.'])],
        632, X3, where='polcohorts', bsize=10.8, lead=15.0)
    return it


# ================================================================== III · estados mixtos graves: seis subtipos
def mixsubtypes(n, part):
    it = new_page('Estados mixtos graves: seis subtipos fenomenológicos (2014)', 'PARTE %s  ·  MIXTICIDAD · FENOMENOLOGÍA' % part,
                  tag_ok('E · P293 (202 TB I ingresados, candidatos a TEC, Pisa, 2014) | I · más que la suma de dos polos | relación con pp. 26–33'), n)
    subtitle(it, 'En los mixtos más graves, seis de cada diez pacientes no son predominantemente maníacos ni depresivos: dominan psicosis, ansiedad, síntomas negativos o desorientación.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 700, t1, 'Factor dominante de la BPRS · 202 pacientes (P293)', accent=PURPLE)
    bars(it, 68, t0 + 70, [('Depresión', 23.8, DEP), ('Síntomas psicóticos positivos', 20.3, RED), ('Síntomas negativos', 18.3, GRAY),
                           ('Ansiedad', 16.3, OCHRE), ('Manía', 14.4, MAN), ('Desorientación y conducta motora inusual', 6.9, PURPLE)],
         30, 620, 270, pitch=40, h=18)
    panel(it, 712, t0, 1141, t1, 'Ni maníacos ni depresivos', accent=TEAL)
    it.append(text(736, t0 + 120, '61,9 %', 'Roboto-Bold', 44, TEAL))
    para(it, 736, t0 + 156, '125 de 202 pacientes tenían un factor dominante distinto de la manía (14,4 %) o la depresión (23,8 %).', 380, size=11, lead=15.4)
    para(it, 736, t0 + 236, 'Los autores lo interpretan como inestabilidad intraepisódica prolongada con un «estado de impulso» que modula el ánimo y la '
         'resonancia emocional.', 380, size=11, lead=15.4)
    para(it, 736, t1 - 22, 'Análisis factorial (componentes principales, rotación varimax).', 380, size=9.6)
    card_row(it, [
        dict(title='Seis factores', pill='E · P293', body=[
            'Psicótico positivo, manía, desorientación y conducta motora inusual, depresión, síntomas negativos y ansiedad. Los grupos no se '
            'solapan de forma significativa.']),
        dict(title='Qué los distingue', pill='E · P293', body=[
            'Edad, número de episodios previos, conducta suicida y puntuaciones HAM-D y YMRS. El grupo ansioso tuvo inicio más tardío y más '
            'episodios e ingresos.']),
        dict(title='Sesgo de muestra', pill='I', body=[
            'Pacientes ingresados y derivados a TEC, con criterios DSM-IV: probable exceso de mixtos depresivos. No se extrapola a los '
            'rasgos mixtos ambulatorios del DSM-5.'])],
        486, X3, where='mixsub', bsize=11.4, lead=16.0)
    return it


# ================================================================== V · funcionamiento, cognición y residuo
def functional(n, part):
    it = new_page('Funcionamiento, cognición y síntomas residuales en la eutimia', 'PARTE %s  ·  CURSO · FUNCIONAMIENTO' % part,
                  tag_ok('E · RN P294 (93 artículos, 2017), P295 (773 remitidos, India, 2021), P296 (40 eutímicos, Japón, 2019) | relación con p. 61'), n)
    subtitle(it, 'La recuperación funcional va por detrás de la sintomática; en remisión clínica, cuatro de cada cinco pacientes conservan síntomas residuales.')
    t0, t1 = 128.0, 400.0
    panel(it, 50, t0, 1141, t1, 'Síntomas residuales en remisión clínica (HAM-D ≤ 7 y YMRS ≤ 7) · 773 pacientes, India, 2021 (P295)', accent=BLUE)
    split_bar(it, 68, 1123, t0 + 70, [(53.4, PURPLE, 'depresivos y maníacos'), (16.8, DEP, 'solo depresivos'),
                                     (9.6, MAN, 'solo maníacos'), (20.2, SOFT, 'ninguno')], h=30)
    para(it, 68, t0 + 176, 'Residual = puntuación entre 1 y 7 en la escala correspondiente. El 79,8 % tenía algún síntoma residual. Se relacionaron con la '
         'polaridad del último episodio y con la polaridad predominante: más episodios depresivos previos, más residuo depresivo; más episodios '
         'maníacos, más residuo maníaco.', 1050, size=11, lead=15.6)
    para(it, 68, t1 - 18, 'Diseño transversal multicéntrico; el umbral de 1 punto es muy sensible y no equivale a síntoma clínicamente relevante.', 1050, size=9.6)
    card_row(it, [
        dict(title='Lo que más pesa', pill='E · P294', body=[
            'En la revisión de Gitlin y Miklowitz (2017), la depresión, también la subsindrómica, y el déficit neurocognitivo persistente son '
            'los correlatos más fuertes del mal funcionamiento; personalidad y estrés pesan menos.']),
        dict(title='Lo que proponen', pill='H · P294', body=[
            'Tratar con más decisión la depresión subumbral, fármacos dirigidos a la cognición (estimulantes) y psicoterapias añadidas, entre '
            'ellas la rehabilitación cognitiva. Propuestas, no recomendaciones de guía.']),
        dict(title='Queja cognitiva y calidad de vida', pill='E · P296', body=[
            'En 40 eutímicos japoneses, la queja subjetiva (COBRA) se correlacionó con peor calidad de vida (SF-36v2), más discapacidad (SDS) '
            'y peor TMT. Muestra pequeña.'])],
        414, X3, where='functional', bsize=11.4, lead=16.0)
    return it


# ================================================================== VII · patología dual
def dualdx(n, part):
    it = new_page('Patología dual: psicosis, ánimo y consumo de sustancias', 'PARTE %s  ·  MODULADORES · PATOLOGÍA DUAL' % part,
                  tag_ok('F · P304 (Canadá, 2017, sobre NICE 2011 y 2014) | E · RN P305 (2024), RS P306 (2025), P307 (2026), P308 (2017) | I · evidencia escasa y desigual | relación con p. 73'), n)
    subtitle(it, 'La guía canadiense pide tratamiento integrado; para elegir antipsicótico solo hay ensayos en psicosis por cannabis y metanfetamina.')
    t0, t1 = 128.0, 430.0
    panel(it, 50, t0, 700, t1, 'Antipsicóticos en psicosis inducidas · revisión de alcance, 1985–2025 (P306)', accent=RED)
    bars(it, 68, t0 + 72, [('Cannabis', 7, GREEN, '7 estudios'), ('Metanfetamina', 6, RED, '6 estudios'),
                           ('Cocaína', 0.12, GRAY, 'sin estudios controlados'), ('Alucinógenos', 0.12, GRAY, 'sin estudios controlados')],
         8, 620, 170, pitch=40, h=18)
    para(it, 68, t0 + 248, '17 estudios: 3 ECA, 10 observacionales y 4 series de casos. ECA: risperidona ≈ haloperidol en la psicosis por cannabis; '
         'quetiapina ≈ haloperidol en la psicosis por metanfetamina. Lurasidona y cariprazina solo constan en series de casos.', 600, size=10.4, lead=14.6)
    panel(it, 712, t0, 1141, t1, 'Guía canadiense, 2017 (P304)', accent=BLUE)
    y = t0 + 60
    for s in ['Incluir a las personas con consumo en los programas de primer episodio psicótico.',
              'Integrar el tratamiento de la psicosis y del consumo, con vigilancia continua de ambos.',
              'Los mejores resultados: antipsicótico más intervención psicosocial para la adicción.',
              'No hay pruebas para preferir un antipsicótico ni una intervención psicosocial concreta.',
              'Al dejar de fumar, vigilar el metabolismo de clozapina y olanzapina.']:
        dot(it, 732, y - 4, 3.2, BLUE)
        y = para(it, 744, y, s, 380, size=10.4, lead=14.4, color=INK) + 8
    tq = card_row(it, [
        dict(title='Quetiapina en patología dual', pill='E · P307', body=[
            '28 pacientes con esquizofrenia y consumo, 165 mg/d de media: bajaron PANSS, craving y agresividad a los 3 meses. Abierto, sin grupo '
            'control ni financiación externa: evidencia preliminar.']),
        dict(title='Comorbilidad en el TB', pill='E · P305', body=[
            'La revisión de Bahji (2024) recoge que el trastorno por consumo de cannabis es notablemente más frecuente en el TB y que la '
            'comorbilidad dificulta el acceso al tratamiento.']),
        dict(title='Para el atlas', pill='I', body=[
            'Los datos proceden sobre todo de psicosis; en el TB con consumo faltan ensayos de elección de fármaco. Cocaína, alucinógenos y '
            'drogas de chemsex carecen de estudios controlados.'])],
        446, X3, where='dualdx', bsize=11.2, lead=15.8)
    card_row(it, [
        dict(title='Seguridad de los antipsicóticos de primera y segunda generación', pill='E · P308', body=[
            'Revisión clínica de Solmi y cols. (2017) sobre 18 fármacos: los de segunda generación producen menos síntomas extrapiramidales, '
            'menos deterioro cognitivo y menos síntomas negativos secundarios, pero más aumento de peso y alteraciones metabólicas. Vincula '
            'cada efecto adverso con el perfil farmacodinámico y con el marco de la «toxicidad conductual».']),
        dict(title='Por qué aquí', pill='I', body=[
            'En la patología dual se suman los riesgos metabólicos del fármaco y los del consumo (tabaco, alcohol, '
            'estimulantes). La lámina separa los antipsicóticos por sus efectos adversos porque su eficacia '
            'diferencial no está demostrada.'])],
        tq + 14, [(50, 781), (792, 1141)], where='dualdx2', bsize=11.2, lead=15.8)
    return it


# ================================================================== IX · marcadores en investigación
def markers(n, part):
    it = new_page('Marcadores en investigación: autorregistro diario y neuroimagen', 'PARTE %s  ·  NEUROBIOLOGÍA · MARCADORES' % part,
                  tag_ok('E · P297 (48 TB, 31 TLP, 51 controles, 2016), P298 (2018), P299 (40 + 20 TB, 20 controles, 2021) | H · endofenotipo | relación con p. 85'), n)
    subtitle(it, 'La variabilidad diaria del ánimo separa el TB del límite mejor que los cuestionarios semanales; la conectividad de la red de recompensa clasifica al 69 %.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 410, t1, 'Mood Zoom · Oxford, 2016 (P297)', accent=PURPLE)
    para(it, 68, t0 + 60, 'App diaria de seis ítems (ansiedad, euforia, tristeza, ira, irritabilidad, energía; escala 1–7). Seguimiento mediano de 313 días.',
         324, size=10.6, lead=15)
    for k, (lab, nn, col) in enumerate([('TB', 48, MAN), ('TLP', 31, OCHRE), ('Controles', 51, GRAY)]):
        y = t0 + 160 + 36 * k
        it.append(text(68, y, lab, 'Roboto-Medium', 11, INK))
        it.append(rect_top(160, y - 12, 160 + nn * 4, y + 2, 2, fill=col))
        it.append(text(166 + nn * 4, y, str(nn), 'Roboto-Medium', 10, INK))
    para(it, 68, t0 + 290, 'Correlación |R| > 0,5 con QIDS, GAD-7 y EQ-5D. La variabilidad de Mood Zoom distinguió TB de TLP; los cuestionarios '
         'semanales no.', 324, size=10.6, lead=15)
    panel(it, 421, t0, 781, t1, 'Red de recompensa · Hangzhou, 2021 (P299)', accent=RED)
    para(it, 439, t0 + 60, 'RMf en reposo: 40 TB deprimidos, 20 eutímicos y 20 controles. Semillas en núcleo accumbens y corteza prefrontal ventromedial.',
         324, size=10.6, lead=15)
    for k, (lab, v) in enumerate([('Precisión', 68.75), ('AUC (%)', 78.17)]):
        y = t0 + 170 + 40 * k
        it.append(text(439, y, lab, 'Roboto-Medium', 11, INK))
        it.append(rect_top(530, y - 12, 530 + v * 2.4, y + 4, 2, fill=RED))
        it.append(text(536 + v * 2.4, y, num(v), 'Roboto-Medium', 10, INK))
    para(it, 439, t0 + 270, 'Conectividad ínsula anterior derecha–accumbens elevada en ambos grupos de pacientes, máxima en eutímicos, y '
         'mayor con más tiempo de enfermedad. Propuesta como endofenotipo.', 324, size=10.6, lead=15)
    panel(it, 792, t0, 1141, t1, 'Estructura modular · Cincinnati, 2018 (P298)', accent=TEAL)
    para(it, 810, t0 + 60, 'Análisis factorial exploratorio de 29 regiones activadas en una tarea de atención con distractores emocionales.',
         318, size=10.6, lead=15)
    para(it, 810, t0 + 150, 'Misma arquitectura en TB y controles: módulos prefrontal, temporal medial, límbico, parietal, cingulado anterior y '
         'posterior.', 318, size=10.6, lead=15)
    para(it, 810, t0 + 250, 'En el TB, menor activación ante estímulos emocionales en los módulos frontal, temporal medial y límbico. Muestra '
         'pequeña de un solo centro.', 318, size=10.6, lead=15)
    card_row(it, [
        dict(title='Autorregistro, no diagnóstico', pill='I · P297', body=[
            'Todas las medidas son autoinformadas y sin validación clínica continua. Enlaza con la lámina de bipolaridad y trastorno límite: '
            'la forma de la variabilidad aporta más que su intensidad media.']),
        dict(title='Endofenotipo en hipótesis', pill='H · P299', body=[
            'Una precisión del 69 % en una muestra pequeña no es una prueba diagnóstica. Falta validación externa e independiente.']),
        dict(title='Ningún marcador clínico', pill='I', body=[
            'Como en el resto de la parte IX, ninguno de estos hallazgos sirve hoy para diagnosticar o elegir tratamiento en un paciente '
            'concreto.'])],
        486, X3, where='markers', bsize=11.2, lead=15.8)
    return it


# ================================================================== X · guía BAP 2016
def bap2016(n, part):
    it = new_page('Guía de la British Association for Psychopharmacology, 2016', 'PARTE %s  ·  FARMACOLOGÍA · GUÍAS · BAP' % part,
                  tag_ok('F · P300 (BAP, 3.ª ed. revisada, 2016, GRADE) frente a NICE CG185 (2014) | E · seminario P301 (2016) | relación con p. 90'), n)
    subtitle(it, 'La BAP coincide con NICE en el litio como primera línea a largo plazo y se aparta en la depresión bipolar: quetiapina, lurasidona u olanzapina.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 1141, t1, 'BAP 2016 frente a NICE 2014 · tablas 6 y 7 de P300', accent=TEAL)
    cols = [('Situación', 68), ('NICE CG185 (2014)', 268), ('BAP (2016)', 700)]
    rows = [['Depresión bipolar', 'Ofrecer fluoxetina con olanzapina, o quetiapina en monoterapia; si no responde, lamotrigina.',
             'Considerar quetiapina, lurasidona u olanzapina en monoterapia. Lurasidona y olanzapina sin indicación europea en 2016.'],
            ['Largo plazo, primera línea', 'Ofrecer litio.', 'Considerar litio en pacientes con buena adherencia.'],
            ['Si el litio no basta', 'Añadir valproato.',
             'Combinar: predominio depresivo, añadir lamotrigina, quetiapina o lurasidona; predominio maníaco, valproato o antagonista dopaminérgico.'],
            ['Si el litio no se tolera', 'Valproato, olanzapina o quetiapina si fue eficaz en la fase aguda.',
             'Valproato o antagonistas/agonistas parciales dopaminérgicos; lamotrigina en el TB II con predominio depresivo.'],
            ['Psicoterapia', 'Intervención psicológica específica para el TB.',
             'La psicoeducación es la intervención de primera línea; no se justifica la TCC genérica para prevenir recaídas.']]
    _table(it, 68, t0 + 60, cols, rows, size=10.6, lead=14.8)
    card_row(it, [
        dict(title='El litio en la depresión aguda', pill='F · P300', body=[
            'La BAP señala que la preferencia histórica por el litio en la depresión bipolar no se apoya en pruebas de eficacia aguda, que '
            'califica de decepcionantes.']),
        dict(title='Seminario de The Lancet', pill='E · P301', body=[
            'Grande, Berk, Birmaher y Vieta (2016): más del 1 % de la población mundial, alta discapacidad en jóvenes, comorbilidad frecuente y '
            'mortalidad elevada. Buena lectura de conjunto.']),
        dict(title='Fecha de las cifras', pill='I', body=[
            'La BAP es de 2016 y NICE de 2014; CANMAT/ISBD 2018 y su actualización de 2023 están en la lámina de jerarquías. Las '
            'indicaciones autorizadas han cambiado desde entonces.'])],
        574, X3, where='bap', bsize=11.2, lead=15.8)
    return it


# ================================================================== XIV · litio: mitos y consenso
def lithiummyths(n, part):
    it = new_page('Litio: siete afirmaciones contra los mitos y un Delphi, 2023–2025', 'PARTE %s  ·  SUICIDIO · LITIO II' % part,
                  tag_ok('E (experto) · P302 (revisión narrativa, 2023), P303 (Delphi, 100 psiquiatras, 2025) | ambos con beca de Angelini Pharma | relación con p. 126'), n)
    subtitle(it, 'Dos documentos de consenso italianos defienden el litio como primera elección; el panel no se puso de acuerdo en la depresión aguda ni en la manía aguda.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 590, t1, 'Siete afirmaciones de Fiorillo y cols., 2023 (P302)', accent=TEAL)
    y = t0 + 60
    for k, s in enumerate(['El litio debería ser la primera elección en el TB.', 'Es eficaz en distintos grupos de pacientes.',
                           'Las interacciones se manejan con facilidad.', 'El buen manejo incluye análisis periódicos.',
                           'La liberación prolongada tiene ventajas sobre la inmediata.', 'Tiene propiedades antisuicidas.',
                           'Puede manejarse con cuidado en el embarazo.']):
        chip(it, 68, y, str(k + 1), TEAL, size=9.6)
        y = para(it, 100, y, s, 470, size=11, lead=15, color=INK) + 13
    panel(it, 601, t0, 1141, t1, 'Delphi de Sampogna y cols., 2025 (P303)', accent=PURPLE)
    para(it, 619, t0 + 58, '24 ítems; 100 de 120 expertos invitados, primera ronda; 75 en la segunda.', 500, size=10.4, lead=14.4)
    bars(it, 619, t0 + 104, [('Primera elección en prevención', 92, GREEN, '81–92 %'), ('Análisis antes de empezar', 88, GREEN, '88 %'),
                             ('Efecto antisuicida', 84, GREEN, '84 %'), ('Niveles cada mes (en contra)', 80, RED, '80 % en contra')],
         100, 500, 230, pitch=38, h=16)
    para(it, 619, t0 + 270, 'Sin acuerdo en la primera ronda: litio de primera elección en la depresión, en la manía aguda y la periodicidad de los '
         'análisis. En contra de suspenderlo de inmediato en el embarazo: 68 %.', 500, size=10.4, lead=14.4)
    card_row(it, [
        dict(title='Opinión de experto', pill='E', body=[
            'Ninguno de los dos aporta datos nuevos de eficacia: son revisión narrativa y consenso. Se citan como opinión de experto fechada, '
            'junto a los ensayos de la parte XIV.']),
        dict(title='Financiación', pill='I', body=[
            'Ambos se publicaron con una beca sin restricciones de Angelini Pharma; los autores declaran no tener conflictos de intereses.']),
        dict(title='Coherencia con las guías', pill='I · P300', body=[
            'El desacuerdo sobre la depresión aguda coincide con la BAP 2016, que califica de decepcionante la eficacia aguda del litio en la '
            'depresión bipolar.'])],
        486, X3, where='limyths', bsize=11.2, lead=15.8)
    return it


# ------------------------------------------------------------------ inserción (numeración de la v3.11)
_AFTER_FN = {P43.polaritylife: [polcohorts], P43.ghaemimixed: [mixsubtypes], P43.lithiumsuicide: [lithiummyths]}
_AFTER_OLD = {61: [functional], 73: [dualdx], 85: [markers], 90: [bap2016]}
INSERT = []
for a, f in P43.INSERT:
    INSERT.append((a, f))
    for g in _AFTER_FN.get(f, []):
        INSERT.append((a, g))
for a, fs in _AFTER_OLD.items():
    INSERT.extend((a, f) for f in fs)
INSERT.sort(key=lambda t: t[0])
NEW44 = [polcohorts, mixsubtypes, functional, dualdx, markers, bap2016, lithiummyths]
assert len(INSERT) == len(P43.INSERT) + len(NEW44)
