"""Atlas v4.0 · lote 10: siete láminas nativas tomadas de Fountoulakis (L14, 2015) para los capítulos 1, 2, 5, 6, 11 y 14.

Fuente única: Fountoulakis KN, *Bipolar Disorder: An Evidence-Based Guide to Manic Depression*, Springer, Berlín-Heidelberg,
2015 (L14). Cada dato se cita con el año del estudio o de la guía y la página impresa del libro («pág. N»). El capítulo de guías
está actualizado hasta 2014 (borrador de NICE 2014); el de clasificación compara la CIE-10 con el DSM-5. Donde el texto y las
tablas del libro no coinciden, se señala. Las remisiones «p. N» salen ya en numeración final (funciones `nofix`).

  icddsm     · cap. 1  · CIE-10 frente a DSM-5 (tabla 11.3, págs. 343–347)
  creatfk    · cap. 2  · creatividad: los estudios de 2005 a 2014 (págs. 693–696)
  scales     · cap. 5  · escalas psicométricas por dominio (tabla 14.1, págs. 421–430)
  neurotests · cap. 6  · pruebas neuropsicológicas por dominio (tabla 14.2, págs. 432–433)
  guidehist  · cap. 11 · guías de 1994 a 2014: quién, cuándo y con qué ideas (tabla 18.1, págs. 643–651)
  guidecomp  · cap. 11 · NICE 2014, CANMAT/ISBD 2013 y WFSBP 2009–2013 por fase (págs. 646–653)
  lithhist   · cap. 14 · litio: del urato a la profilaxis, 1800–1976 (págs. 461–466)
  aedhist    · cap. 14 · antiepilépticos, antipsicóticos y antidepresivos: orígenes (págs. 466–470)
"""
from pages43 import tag_ok, X3  # noqa: F401
from pages41 import panel, card_row, subtitle, para, chip, DEP, MAN, GREEN  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import NAVY, INK, GRAY, LINE, TEAL, RED, OCHRE, WHITE, BLUE, PURPLE  # noqa: F401
from pages53 import _hb, _legend
from pages54 import _tab, HX
import layout31 as L

PG = None
POS = {}


def pg_old(p151):
    return PG(p151)


def pg_new(name):
    return POS[name]


# ================================================================== cap. 1 · CIE-10 frente a DSM-5
def icddsm(n, part):
    it = new_page('CIE-10 frente a DSM-5: la clasificación en 2015', 'PARTE %s  ·  CRITERIOS · HISTORIA' % part,
                  tag_ok(f'F · CIE-10 y DSM-5 (2013), según L14 (2015), tablas 11.1–11.3 (págs. 344–347) | E · opinión de experto, 2014 | I · situación anterior a la CIE-11 | relación con pp. {pg_old(4)} y {pg_old(5)}'), n)
    subtitle(it, 'En 2013 el DSM-5 separó el capítulo bipolar del depresivo y sustituyó el episodio mixto por un especificador; la CIE-10 mantenía un solo capítulo.')
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 640, t1, 'Diferencias principales · tabla 11.3 (pág. 347)', accent=NAVY)
    rows = [
        ('Un solo capítulo de trastornos del humor (afectivos)', 'Dos capítulos: trastornos bipolares y trastornos depresivos'),
        ('Sin subtipos con criterios propios (véase la nota)', 'Bipolar I y bipolar II'),
        ('La hipomanía es una forma de episodio maníaco', 'La hipomanía es un episodio distinto de la manía'),
        ('Sin especificadores de remisión (véase la nota)', 'En remisión parcial o total'),
        ('Episodio mixto', 'Especificador «con características mixtas»'),
        ('Síndrome somático', 'Especificador «con características melancólicas»'),
        ('Sin estos especificadores', 'Ansiedad, ciclación rápida, rasgos atípicos, psicosis congruente o no con el ánimo, catatonía, inicio en el '
                                     'periparto y patrón estacional'),
    ]
    _tab(it, 68, t0 + 50, [262, 292], ['CIE-10', 'DSM-5'], rows, size=9.8, lead=12.8, pad=6.5, bold0=False, where='icddsm', ymax=t1 - 84)
    para(it, 68, t1 - 70, 'Notas: la tabla 11.1 del mismo libro (pág. 344) recoge el código F31.7, «trastorno bipolar actualmente en remisión», de modo '
         'que la CIE-10 sí codificaba la remisión, aunque sin distinguir parcial y total. La CIE-10 de la OMS menciona el bipolar II solo como término '
         'de inclusión de F31.8 («otros trastornos bipolares»), sin criterios propios, y reconoce la catatonía en la esquizofrenia (F20.2) y como '
         'trastorno orgánico (F06.1), pero no como calificador de los episodios afectivos.',
         556, size=9.0, lead=12.2)
    panel(it, 651, t0, 1141, t1, 'Dos definiciones de lo mixto (págs. 346–347)', accent=PURPLE)
    y = t0 + 58
    chip(it, 669, y, 'CIE-10 · F38.0', NAVY, size=9.4)
    y = para(it, 669, y + 22, 'Episodio afectivo de al menos dos semanas con mezcla o alternancia rápida (en general, en pocas horas) de síntomas '
             'hipomaníacos, maníacos y depresivos. Así, la CIE incluye entre los mixtos al menos parte de la ciclación ultrarrápida.', 454, size=10.0, lead=13.6) + 14
    chip(it, 669, y, 'DSM-5 · especificador', PURPLE, size=9.4)
    y = para(it, 669, y + 22, 'Suprime el episodio mixto, que antes exigía episodios maníaco y depresivo completos a la vez. Un episodio maníaco o '
             'depresivo tiene características mixtas si coexisten al menos tres síntomas del polo opuesto, tomados de una lista. El especificador '
             'figura también en el capítulo de la depresión unipolar.', 454, size=10.0, lead=13.6) + 14
    chip(it, 669, y, 'Dato que cita el autor', OCHRE, size=9.4)
    y = para(it, 669, y + 22, 'Aunque la coexistencia completa era rara, casi un tercio de los pacientes incluidos en los ensayos farmacológicos de manía '
             'aguda tenía el diagnóstico de episodio mixto; esos datos no se analizaron ni publicaron de forma adecuada (pág. 346).', 454, size=10.0, lead=13.6)
    card_row(it, [
        dict(title='El bipolar II, con criterios solo en el DSM', pill='F · E · L14', body=[
            'El bipolar II entró en el DSM-IV en 1994. La CIE-10 no le dio categoría ni criterios propios (solo lo nombra en F31.8) y acepta la '
            'hipomanía (F30.0) como manía de poca gravedad. Para el autor, la hipomanía es la única condición mental que puede acompañarse de '
            'mejor funcionamiento (págs. 344–345).']),
        dict(title='Una consecuencia que el autor discute', pill='E · L14', body=[
            'Leído al pie de la letra y con fichas técnicas estrictas, el especificador en la depresión unipolar llevaría a tratar una depresión '
            'mixta sin hipomanía previa solo con antidepresivos, sin antimaníaco. El autor lo plantea como un debate con consecuencias de salud '
            'pública y quizá legales (pág. 346).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'La lámina recoge la situación de 2015. Los criterios vigentes del DSM-5-TR y de la CIE-11 '
            f'están en las pp. {pg_old(4)} y {pg_old(5)}. El síndrome somático de la CIE-10 se parece a la melancolía del DSM, pero no es idéntico (pág. 346).'])],
        572, X3, where='icddsm', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 2 · creatividad, estudios de 2005 a 2014
CREAT = [
    ('Simeonova 2005', 'Niños con TB o de alto riesgo', 'Más creatividad que los controles y mayor rechazo de imágenes simples y simétricas, '
     'que el autor lee como acceso aumentado al afecto negativo.'),
    ('Tremblay 2010', 'ECA, entrevistas poblacionales', 'Las personas con TB se concentraban en las categorías laborales más creativas; una '
     'ocupación creativa no equivale a una persona creativa.'),
    ('MacCabe 2010', 'Cohorte sueca de toda la población, 10 años', 'Un rendimiento escolar excelente cuadruplicó el riesgo de TB frente al '
     'rendimiento medio, sobre todo en lengua y música; la esquizofrenia se asoció con menos excelencia.'),
    ('Kyaga 2011', 'Estudio poblacional prospectivo', 'Exceso de trastorno mental, y en especial de TB, en personas creativas; los familiares '
     'de primer grado sin trastorno afectivo de personas con TB o esquizofrenia tenían más empleos creativos.'),
    ('Rybakowski 2011; Soeiro-de-Souza 2011', 'Pacientes con TB', 'Puntuaciones de creatividad altas, también en manía o estado mixto frente a '
     'la depresión aguda; la creatividad se asoció con la función ejecutiva y no con el CI.'),
    ('Kyaga 2013', 'Reanálisis poblacional', 'El exceso quedó restringido a los escritores, no a las ocupaciones supuestamente creativas en general.'),
    ('McCraw 2013', 'Pacientes con TB I y II', 'El 82 % se sentía creativo en hipomanía, con tasas similares en ambos tipos; la manía fue '
     'inestable y a menudo destructiva.'),
]


def creatfk(n, part):
    it = new_page('Creatividad: los estudios de 2005 a 2014', 'PARTE %s  ·  ESPECTRO · TEMPERAMENTO Y CREATIVIDAD' % part,
                  tag_ok(f'E · L14 (2015), §20.1.3–20.1.4 (págs. 693–696): estudios de 1988 a 2014 | H · reserva génica y temperamento (Akiskal) | relación con pp. {pg_new("creatwriters")} y {pg_new("creatfamily")}'), n)
    subtitle(it, 'Tras 2007, los registros poblacionales suecos confirmaron el exceso de trastorno bipolar en los creativos, pero lo restringieron a los escritores.')
    t0, t1 = 128.0, 548.0
    panel(it, 50, t0, 760, t1, 'Estudios de diseño más riguroso, por año', accent=RED)
    _tab(it, 68, t0 + 50, [150, 168, 356], ['Estudio', 'Muestra', 'Hallazgo'], [list(r) for r in CREAT], size=9.4, lead=12.2, pad=5.5,
         where='creatfk', ymax=t1 - 14)
    panel(it, 771, t0, 1141, t1, 'Dos preguntas abiertas (págs. 695–696)', accent=PURPLE)
    y = t0 + 58
    chip(it, 789, y, 'Selección o causa', NAVY, size=9.4)
    y = para(it, 789, y + 22, '¿Son algunas personas eminentes porque tienen un trastorno del espectro bipolar, o eligen esas personas ciertos '
             'trabajos y estilos de vida? Para que la creatividad dé fruto hacen falta trabajo, concentración y disciplina, rasgos de tipo obsesivo.',
             334, size=9.8, lead=13.4) + 14
    chip(it, 789, y, 'Ventaja evolutiva (H)', PURPLE, size=9.4)
    y = para(it, 789, y + 22, 'Los trastornos del ánimo serían el extremo de una reserva génica que también determina el genio, con un papel central de '
             'los rasgos ciclotímicos moderados por rasgos obsesivos (Akiskal y Akiskal 2007; Akiskal 2005). Apoyan rasgos aislados, como la '
             'menor inhibición latente en estudiantes creativos de Harvard (Carson 2003).', 334, size=9.8, lead=13.4) + 14
    chip(it, 789, y, 'Lo que sostiene el autor', OCHRE, size=9.4)
    para(it, 789, y + 22, 'La hipomanía y la manía leve, no las formas graves, se relacionan con la creatividad; la mayoría de los creativos no '
         'están enfermos y la mayoría de los pacientes no son creativos.', 334, size=9.8, lead=13.4)
    card_row(it, [
        dict(title='Una cifra que no coincide', pill='E · L14', body=[
            f'L14 resume el estudio de Andreasen (1987) con un 80 % de trastornos del ánimo y un 30 % de bipolar I o II (pág. 693). La tabla 12–4 '
            f'de Goodwin y Jamison da un 43 % de cualquier trastorno bipolar (13 % I y 30 % II; p. {pg_new("creatwriters")}): el 30 % de L14 coincide solo con el bipolar II.']),
        dict(title='Familias', pill='E · L14', body=[
            'La co-segregación de creatividad y TB en familias se apoya en Andreasen (1987), Richards (1988), que halló más creatividad en los '
            'familiares sanos, y Kyaga (2011, 2013): pesó la distancia familiar, no la línea materna o paterna (pág. 695).']),
        dict(title='Lectura y límites', pill='I', body=[
            'Las escalas de creatividad tienen una validez discutida, y las biografías son muestras de conveniencia (pág. 694). La lámina '
            'reúne lo que el libro cita; los tamaños de efecto de los registros suecos no figuran en el texto.'])],
        564, X3, where='creatfk', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 5 · escalas psicométricas
SCALES = [
    ('Manía', BLUE, ['YMRS', 'Bech-Rafaelsen (MRS)', 'HCL-32']),
    ('Depresión', DEP, ['HAM-D', 'MADRS', 'BDI-I y BDI-II', 'Zung (ZDRS)', 'Depresión geriátrica (GDS)', 'CES-D']),
    ('Ansiedad', TEAL, ['HAM-A', 'Gravedad del pánico (PDSS)', 'Y-BOCS', 'STAI']),
    ('Psicosis', PURPLE, ['BPRS', 'PANSS', 'SAPS y SANS']),
    ('Temperamento y personalidad', OCHRE, ['TEMPS-A', 'TCI', 'NEO-PI-3', 'MMPI-2']),
    ('Discapacidad y estado general', GREEN, ['Escala visual analógica', 'CGI', 'Glo.Di.S', 'Discapacidad de Sheehan', 'GAF', 'GARF', 'SOFAS', 'SF-36']),
    ('Instrumentos múltiples', NAVY, ['MDQ', 'BPRS']),
    ('Efectos adversos', RED, ['SAFTEE', 'AIMS', 'UKU-SERS', 'Simpson-Angus']),
    ('Consumo de sustancias', GRAY, ['CAGE', 'AUDIT', 'ASI', 'DAST']),
    ('Otros', INK, ['Suicidalidad (RASS)', 'Conciencia de enfermedad (SUMD)', 'Actitud ante el fármaco (DAI-30)', 'Insight y tratamiento (ITAQ)',
                    'Sueño (SDQ)', 'Adicción a internet (IAS)', 'Función sexual (ASEX)', 'Apoyo social (SSQ)', 'Carga del cuidador (CBS)']),
]


def scales(n, part):
    it = new_page('Escalas psicométricas por dominio', 'PARTE %s  ·  DIAGNÓSTICO · MEDIR' % part,
                  tag_ok(f'E · L14 (2015), tabla 14.1 (págs. 423–424) y §14.2 (págs. 421–430) | E · opinión de experto, 2014 | I · lista básica del autor, no exhaustiva | relación con pp. {pg_old(43)} y {pg_old(44)}'), n)
    subtitle(it, 'La lista básica del autor reúne 46 instrumentos en diez dominios; las escalas cuantifican y registran, pero no confirman un diagnóstico dudoso.')
    t0, t1 = 128.0, 548.0
    panel(it, 50, t0, 760, t1, 'Instrumentos por dominio · tabla 14.1', accent=BLUE)
    cols = [(68, 296), (306, 524), (534, 746)]
    order = [[0, 1, 2], [3, 4, 5, 6], [7, 8, 9]]
    for (x0, x1), idx in zip(cols, order):
        y = t0 + 58
        for k in idx:
            dom, col, tools = SCALES[k]
            chip(it, x0, y, dom, col, size=9.2)
            y += 18
            for tl in tools:
                for j, ln in enumerate(wrap(tl, 'Roboto-Regular', 9.6, x1 - x0 - 10)):
                    it.append(text(x0 + 8, y + j * 12, ln, 'Roboto-Regular', 9.6, INK))
                    if j:
                        y += 12
                y += 13.2
            y += 10
        if y > t1 - 10:
            L.WARN.append('scales: columna hasta %.0f' % y)
    panel(it, 771, t0, 1141, t1, 'Cinco escalas comentadas (págs. 422–430)', accent=DEP)
    notes = [('HAM-D (1960)', 'Versiones de 17 y 21 ítems, por entrevista, menos de media hora. Sus ítems somáticos se contaminan con los efectos '
              'adversos y no recoge rasgos atípicos ni mixtos.'),
             ('MADRS (1979)', 'Diez ítems, unos 15 minutos; diseñada para ensayos farmacológicos, con alta sensibilidad al cambio, en pacientes '
              'jóvenes y sin enfermedad somática.'),
             ('YMRS (1978)', 'Once ítems por entrevistador entrenado, menos de 30 minutos, sensible al cambio. La MRS de Bech tiene también once '
              'ítems, pero menos literatura.'),
             ('HCL-32 (2005)', 'Lista autoaplicada de 32 síntomas, útil para cribar el bipolar II y el espectro; la manía, por la falta de '
              'conciencia, se mide por entrevista.'),
             ('TEMPS-A (2005)', 'Autocuestionario de 109 ítems en varones y 110 en mujeres con cinco subescalas: depresiva, hipertímica, '
              'irritable, ciclotímica y ansiosa.')]
    y = t0 + 54
    for ttl, s in notes:
        it.append(text(789, y, ttl, 'Roboto-Bold', 10.4, NAVY))
        y = para(it, 789, y + 15, s, 334, size=9.4, lead=12.6) + 10
    card_row(it, [
        dict(title='Un error frecuente', pill='E · L14', body=[
            'El autor advierte contra usar una escala para confirmar un diagnóstico dudoso: la psiquiatría no tiene un equivalente de la '
            'prueba de laboratorio, y es dudoso que una escala obtenga lo que no obtiene una entrevista experta (pág. 421).']),
        dict(title='Autoaplicadas o por entrevista', pill='E · L14', body=[
            'En la depresión no hay diferencias relevantes entre los instrumentos autoaplicados: sensibilidad global en torno al 84 % y '
            'especificidad del 72 % (Mulrow 1995; Fountoulakis 2007; pág. 422).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Es una lista de 2014 y no recoge la PHQ-9 ni la QIDS. Los datos de cribado del MDQ y del HCL-32 están en la p. {pg_old(43)}; '
            f'las escalas de gravedad y temperamento con sus fuentes, en la p. {pg_old(44)}. La BPRS figura en dos dominios en la tabla.'])],
        564, X3, where='scales', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 6 · pruebas neuropsicológicas
NEURO = [
    ('Cribado general', ['MMSE', 'CAMCOG']),
    ('CI premórbido', ['Lectura de palabras del NAART', 'WRAT', 'Vocabulario de la WAIS']),
    ('CI actual', ['WAIS']),
    ('Velocidad psicomotora y mental', ['Sustitución de dígitos y símbolos (DSST)', 'Trail Making A', 'Tiempos de reacción']),
    ('Atención', ['Rendimiento continuo (CPT)', 'Dígitos directos']),
    ('Memoria de trabajo', ['Dígitos inversos']),
    ('Memoria verbal', ['Aprendizaje verbal de California (CVLT)', 'Aprendizaje auditivo-verbal de Rey (RAVLT)', 'Memoria lógica de Wechsler (WMS-LM)',
                        'Recuerdo libre; recuerdo diferido y reconocimiento']),
    ('Memoria no verbal', ['Figura compleja de Rey, inmediata y diferida', 'Reproducción visual de Wechsler (WMS-VR)']),
    ('Función visoespacial', ['Cubos', 'Figura compleja de Rey, copia']),
    ('Lenguaje y fluidez', ['Asociación controlada de palabras (FAS)', 'Denominación de animales']),
    ('Función ejecutiva', ['Wisconsin (categorías y errores perseverativos)', 'Stroop', 'Trail Making B']),
    ('Cognición social y teoría de la mente', ['Reconocimiento facial de Benton', 'Test de las caras', 'Test de los ojos', 'Tarea de las insinuaciones',
                                              'Falsa creencia y engaño', 'Secuencias de imágenes', 'Intención de personajes', 'Meteduras de pata']),
]


def neurotests(n, part):
    it = new_page('Pruebas neuropsicológicas por dominio', 'PARTE %s  ·  CURSO · COGNICIÓN' % part,
                  tag_ok(f'E · L14 (2015), tabla 14.2 (pág. 433) y §14.3 (págs. 432–433) | E · opinión de experto, 2014 | I · lista del autor, no batería validada | relación con pp. {pg_new("cogphase")} y {pg_new("cogmeds")}'), n)
    subtitle(it, 'Doce dominios cognitivos con las pruebas que el autor considera más útiles; su aplicación exige formación específica.')
    t0, t1 = 128.0, 548.0
    panel(it, 50, t0, 760, t1, 'Pruebas por dominio · tabla 14.2', accent=TEAL)
    cols = [(68, 296), (306, 524), (534, 746)]
    order = [[0, 1, 2, 3, 4, 5], [6, 7, 8, 9], [10, 11]]
    for (x0, x1), idx in zip(cols, order):
        y = t0 + 58
        for k in idx:
            dom, tools = NEURO[k]
            for j, ln in enumerate(wrap(dom, 'Roboto-Bold', 9.8, x1 - x0)):
                it.append(text(x0, y + j * 12, ln, 'Roboto-Bold', 9.8, TEAL))
                if j:
                    y += 12
            y += 15
            for tl in tools:
                lines = wrap(tl, 'Roboto-Regular', 9.6, x1 - x0 - 10)
                for j, ln in enumerate(lines):
                    it.append(text(x0 + 8, y + j * 12, ln, 'Roboto-Regular', 9.6, INK))
                y += 12 * (len(lines) - 1) + 13.2
            y += 9
        if y > t1 - 10:
            L.WARN.append('neurotests: columna hasta %.0f' % y)
    panel(it, 771, t0, 1141, t1, 'Lo que dice el autor (págs. 432–433)', accent=OCHRE)
    notes = [('Formación', 'En la mayor parte del mundo, la formación del psiquiatra apenas se ocupa de evaluar el déficit neurocognitivo; por eso las '
              'pruebas son casi la única vía para estudiarlo.'),
             ('Un ejemplo de error', 'Un paciente mayor y ansioso puede obtener en el MMSE una puntuación de demencia si el evaluador es inexperto y '
              'aplica la prueba de forma mecánica.'),
             ('Las más usadas en la clínica', 'MMSE (Folstein 1975), escala de memoria de Wechsler revisada (1989), Trail Making (Reitan 1971) y test '
              'del reloj (1989); la WAIS-R mide el CI verbal y manipulativo.'),
             ('Fluidez verbal', 'Nombrar tantos objetos y animales como se pueda en un minuto.')]
    y = t0 + 54
    for ttl, s in notes:
        it.append(text(789, y, ttl, 'Roboto-Bold', 10.4, NAVY))
        y = para(it, 789, y + 15, s, 334, size=9.6, lead=12.8) + 12
    card_row(it, [
        dict(title='Del dominio a la prueba', pill='E · L14', body=[
            'La tabla asigna a cada dominio las pruebas más útiles. En la memoria verbal reparte el aprendizaje, el recuerdo breve y diferido '
            'y el reconocimiento entre la CVLT, el RAVLT, la memoria lógica y el recuerdo libre (pág. 433).']),
        dict(title='Cognición social', pill='E · L14', body=[
            'Es el dominio con más pruebas en la lista: ocho, del reconocimiento de caras de Benton a la detección de meteduras de pata. Ninguna '
            'trae en el texto datos de su rendimiento en el trastorno bipolar.']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Es un inventario de instrumentos, no una batería consensuada para el TB. Los déficits medidos por dominio y fase están en la '
            f'p. {pg_new("cogphase")}; su relación con el tratamiento, en la p. {pg_new("cogmeds")}.'])],
        564, X3, where='neurotests', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 11 · historia de las guías, 1994–2014
LANES = [
    ('APA (EE. UU.)', [(1994, 'e'), (2002, 'e'), (2008, 'b')], 2008, 'sin publicar desde 2008'),
    ('CANMAT y CANMAT/ISBD', [(1997, 'e'), (2005, 'e'), (2007, 'e'), (2009, 'e'), (2013, 'e')], None, ''),
    ('TMAP (Texas)', [(1995, 'i'), (1999, 'e'), (2002, 'e')], 2002, 'última versión en 2002'),
    ('WFSBP', [(2002, 'e'), (2003, 'e'), (2004, 'e'), (2009, 'e'), (2010, 'e'), (2013, 'e')], None, ''),
    ('BAP (Reino Unido)', [(2003, 'e'), (2009, 'e')], None, ''),
    ('NICE (Reino Unido)', [(2006, 'e'), (2014, 'b')], None, ''),
    ('ECNP (Europa)', [(2000, 'e')], 2000, 'última en 2000'),
    ('CINP', [(2015, 'b')], None, 'prevista para 2015'),
]


def guidehist(n, part):
    it = new_page('Guías de 1994 a 2014: quién, cuándo y con qué ideas', 'PARTE %s  ·  FICHAS Y GUÍAS · HISTORIA' % part,
                  tag_ok(f'E · L14 (2015), tabla 18.1 (pág. 645) y §18.2–18.4 (págs. 644–653) | E · opinión de experto, 2014 | I · ediciones citadas por el libro | relación con pp. {pg_new("guidecomp")}, {pg_old(119)} y {pg_old(120)}'), n)
    subtitle(it, 'Hasta 2014 hubo 52 publicaciones de algoritmos oficiales; el litio, primera opción para todo en 1994, compartía ya la primera línea con los antipsicóticos.')
    t0, t1 = 128.0, 520.0
    panel(it, 50, t0, 820, t1, 'Ediciones por organismo, 1994–2015', accent=BLUE)
    xa, xb = 238, 800
    y0 = t0 + 80
    def X(yr):
        return xa + (yr - 1994) * (xb - xa) / 21.0
    for yr in range(1994, 2016, 2):
        it.append(line_top(X(yr), y0 - 14, X(yr), y0 + 8 * 38 - 14, LINE, 0.5))
        s = '%d' % yr
        it.append(text(X(yr) - sw(s, 'Roboto-Regular', 8.4) / 2, y0 - 20, s, 'Roboto-Regular', 8.4, GRAY))
    for k, (name, eds, stop, lab) in enumerate(LANES):
        y = y0 + k * 38
        it.append(text(68, y + 4, name, 'Roboto-Medium', 9.8, INK))
        first = min(e[0] for e in eds)
        last = max(e[0] for e in eds)
        it.append(line_top(X(first), y, X(last), y, HX('#BBD3EA'), 3.0))
        for yr, kind in eds:
            cx = X(yr)
            if kind == 'e':
                it.append(rect_top(cx - 5, y - 5, cx + 5, y + 5, 5, fill=BLUE))
            elif kind == 'b':
                it.append(rect_top(cx - 5, y - 5, cx + 5, y + 5, 5, fill=WHITE, stroke=BLUE, lw=1.4))
            else:
                it.append(rect_top(cx - 4, y - 4, cx + 4, y + 4, 1, fill=GRAY))
        if lab:
            xl = X(last) + 10
            if xl + sw(lab, 'Roboto-Regular', 8.6) > xb + 14:
                xl = X(first) - 10 - sw(lab, 'Roboto-Regular', 8.6)
            it.append(text(xl, y + 3.5, lab, 'Roboto-Regular', 8.6, GRAY))
    yl = y0 + 8 * 38 + 2
    _legend(it, 68, yl, [('edición publicada', BLUE)], size=8.8)
    it.append(rect_top(214, yl - 9, 224, yl + 1, 5, fill=WHITE, stroke=BLUE, lw=1.4))
    it.append(text(229, yl, 'borrador o prevista', 'Roboto-Regular', 8.8, INK))
    it.append(rect_top(336, yl - 8, 344, yl, 1, fill=GRAY))
    it.append(text(349, yl, 'inicio del proyecto', 'Roboto-Regular', 8.8, INK))
    para(it, 470, yl, 'WFSBP: depresión 2002, manía 2003, mantenimiento 2004.', 330, size=8.8)
    panel(it, 831, t0, 1141, t1, 'Pacientes tratados según la APA 1994', accent=OCHRE)
    rows = [('Manía sin psicosis', 16, OCHRE), ('Manía con psicosis', 38, OCHRE), ('Depresión con psicosis', 31, DEP), ('Depresión sin psicosis', 17, DEP)]
    _hb(it, 849, t0 + 80, rows, 50, 276, 140, pitch=40, lsize=9.8, h=12)
    para(it, 849, t0 + 80 + 4 * 40 + 6, 'Proporción tratada conforme a la guía tras su publicación (Lim 2001, pág. 653). Según el autor, ninguna guía se '
         'ha adoptado de forma amplia, ni siquiera en EE. UU.', 274, size=9.2, lead=12.4)
    yb = card_row(it, [
        dict(title='APA 1994 y 2002', pill='E · L14', body=[
            'La primera guía operativa daba el litio como primera opción en todas las fases, superior a los neurolépticos incluso en la manía '
            'aguda, y reservaba la TEC para el final. La de 2002 eliminó el término «estabilizador» por falta de definición consensuada (págs. 645–646).']),
        dict(title='TMAP 1999–2002', pill='E · L14', body=[
            'Primera en reunir a pacientes, gestores y clínicos, y en proponer un antimaníaco continuo para todos. Fue la primera en poner un '
            'atípico, la olanzapina, al nivel del litio y el divalproato, y limitaba el mantenimiento a dos manías, una grave o antecedentes familiares (págs. 648–649).']),
        dict(title='BAP 2009', pill='E · L14', body=[
            'Fue la primera y, en 2014, la única en elegir el mantenimiento por la polaridad predominante: litio, aripiprazol, quetiapina, '
            'valproato u olanzapina si es maníaca; lamotrigina o quetiapina si es depresiva (pág. 650).'])],
        536, X3, where='guidehist', bsize=10.0, lead=13.6)
    para(it, 52, yb + 24, f'Lectura: el capítulo de L14 se cerró en 2014; el texto sitúa el borrador de la APA en 2008 y una tercera versión en 2010, ninguno publicado, '
         f'y la tabla da «interrumpida en 2008». Las guías vigentes están en las pp. {pg_old(119)}–{pg_old(123)}.', 1088, size=9.4, lead=12.8)
    return it


# ================================================================== cap. 11 · comparación de tres guías, 2013–2014
GC_MANIA = [
    ('Litio', 'aj', '1', '2'), ('Valproato', 'aj', '1', '1'), ('Carbamazepina', '—', '2', '2'), ('Olanzapina', '1', '1', '2'),
    ('Risperidona', '1', '1', '1'), ('Quetiapina', '1', '1', '2'), ('Aripiprazol', 'ex', '1', '1'), ('Ziprasidona', 'nc', '1', '1'),
    ('Asenapina', 'ex', '1', '2'), ('Haloperidol', '1', '2', '2'), ('Li o VPA + antipsicótico', '2', '1', '2'), ('TEC', '—', '2', '4'),
    ('Gabapentina, topiramato, lamotrigina', 'no', 'no', '—'),
]
GC_DEP = [
    ('Quetiapina', '1', '1', '1'), ('Lamotrigina', '1', '1', '2'), ('Litio', '1', '1', '—'), ('Valproato', '1', '2', '2'),
    ('Olanzapina', '1', '3', '2'), ('Olanzapina + fluoxetina', '1', '1', '2'), ('Lurasidona', '—', '2', '—'), ('Litio + lamotrigina', '3', '2', '2'),
    ('Li o VPA + venlafaxina', '—', '3', '2'), ('Modafinilo añadido', '—', '2', '2'), ('Aripiprazol o ziprasidona', '—', 'no', '—'),
    ('Gabapentina', 'no', 'no', '—'),
]
GC_MANT = [
    ('Litio', 'alt', '1', '1'), ('Lamotrigina', '—', '1', '1'), ('Valproato', 'alt', '1', '2'), ('Olanzapina', 'alt', '1', '1'),
    ('Quetiapina', 'alt', '1', '1'), ('Aripiprazol', '—', '1', '1'), ('Risperidona', '—', '1', '1'), ('Litio + valproato', 'alt', '2', '—'),
    ('Carbamazepina', '—', '2', '—'), ('Antidepresivo solo', '—', 'no', '—'), ('Gabapentina o topiramato', 'no', 'no', '—'),
]
GCOL = {'1': GREEN, '2': OCHRE, '3': HX('#B9B4A6'), '4': HX('#B9B4A6'), 'no': MAN, 'aj': BLUE, 'alt': BLUE, 'ex': PURPLE, 'nc': GRAY}


def _gcgrid(it, x0, x1, t, title, rows, accent):
    panel(it, x0, t, x1, t + 392, title, accent=accent)
    cx = [x1 - 152, x1 - 102, x1 - 52]
    y = t + 54
    for c, h in zip(cx, ['NICE', 'CANMAT', 'WFSBP']):
        it.append(text(c - sw(h, 'Roboto-Bold', 8.8) / 2, y, h, 'Roboto-Bold', 8.8, NAVY))
    it.append(line_top(x0 + 16, y + 6, x1 - 18, y + 6, NAVY, 0.8))
    y += 24
    for lab, *cells in rows:
        lines = wrap(lab, 'Roboto-Regular', 9.6, cx[0] - 26 - (x0 + 16))
        for j, ln in enumerate(lines):
            it.append(text(x0 + 16, y + j * 11.5, ln, 'Roboto-Regular', 9.6, INK))
        for c, v in zip(cx, cells):
            if v == '—':
                it.append(text(c - sw('—', 'Roboto-Regular', 9) / 2, y, '—', 'Roboto-Regular', 9, GRAY))
                continue
            w = max(22, sw(v, 'Roboto-Bold', 8.8) + 10)
            it.append(rect_top(c - w / 2, y - 10, c + w / 2, y + 3, 6, fill=GCOL[v]))
            it.append(text(c - sw(v, 'Roboto-Bold', 8.8) / 2, y - 0.6, v, 'Roboto-Bold', 8.8, WHITE))
        y += 11.5 * (len(lines) - 1) + 24
    if y > t + 392:
        L.WARN.append('guidecomp %s: hasta %.0f' % (title, y))


def guidecomp(n, part):
    it = new_page('NICE, CANMAT/ISBD y WFSBP en 2014: fase por fase', 'PARTE %s  ·  FICHAS Y GUÍAS · COMPARACIÓN' % part,
                  tag_ok(f'F · CANMAT/ISBD 2013, WFSBP 2009–2013 y borrador NICE 2014, según L14 (2015), págs. 646–653 | I · casillas asignadas por el atlas a partir del texto | relación con pp. {pg_new("guidehist")} y {pg_old(119)}'), n)
    subtitle(it, 'Las tres guías coincidían en pocos fármacos de primera línea; según el autor, los desacuerdos superaban a los acuerdos aunque todas se declaraban basadas en pruebas.')
    t0 = 128.0
    _gcgrid(it, 50, 409, t0, 'Manía aguda', GC_MANIA, MAN)
    _gcgrid(it, 416, 775, t0, 'Depresión bipolar aguda', GC_DEP, DEP)
    _gcgrid(it, 782, 1141, t0, 'Mantenimiento', GC_MANT, GREEN)
    y = t0 + 410
    x = 52
    for v, lab in (('1', 'primera línea'), ('2', 'segunda'), ('3', 'tercera o cuarta'), ('no', 'no recomendado'), ('aj', 'subir dosis si ya lo toma'),
                   ('alt', 'alternativa al agudo'), ('ex', 'excluido por coste'), ('nc', 'no comercializado en el RU')):
        w = max(22, sw(v, 'Roboto-Bold', 8.6) + 10)
        it.append(rect_top(x, y - 10, x + w, y + 3, 6, fill=GCOL[v]))
        it.append(text(x + w / 2 - sw(v, 'Roboto-Bold', 8.6) / 2, y - 0.6, v, 'Roboto-Bold', 8.6, WHITE))
        it.append(text(x + w + 5, y, lab, 'Roboto-Regular', 8.8, INK))
        x += w + 5 + sw(lab, 'Roboto-Regular', 8.8) + 16
    it.append(text(x, y, '— no figura en el texto. aj, alt, ex y nc solo se aplican a NICE.', 'Roboto-Regular', 8.8, GRAY))
    card_row(it, [
        dict(title='Dos cuentas que no casan', pill='E · L14', body=[
            'El resumen (pág. 651) dice que las tres guías ponen olanzapina, quetiapina, risperidona, litio y valproato en primera línea de la '
            'manía; la sección de la WFSBP (pág. 649) da olanzapina, quetiapina y litio como segunda elección y la TEC en la cuarta, no en la '
            'tercera. La rejilla sigue las secciones.']),
        dict(title='Por qué difieren', pill='E · L14', body=[
            'NICE pesa el coste y estrecha la lista: excluye aripiprazol y asenapina, trata la paliperidona como metabolito de la risperidona y '
            'no evaluó la cariprazina por falta de datos del fabricante. La WFSBP pesa los efectos adversos; CANMAT/ISBD ofrece más opciones (págs. 652–653).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Es una foto de 2013–2014. Coinciden en que el antidepresivo en monoterapia no tiene un papel principal, salvo la fluoxetina con '
            f'olanzapina, y en tratar la hipomanía como la manía (pág. 653). Las guías vigentes están en las pp. {pg_old(119)}–{pg_old(123)}.'])],
        556, X3, where='guidecomp', bsize=10.0, lead=13.6)
    return it


# ================================================================== cap. 14 · historia del litio
LITH = [
    (1800, 'Descubrimiento', 'José Bonifácio de Andrada e Silva halla la petalita en la isla sueca de Utö.', GRAY),
    (1817, 'Elemento', 'Arfwedson identifica el elemento; Berzelius lo llama «lithion», de lithos, piedra. Brande lo aísla en 1821.', GRAY),
    (1843, 'Gota', 'Ure muestra que un cálculo de ácido úrico pierde peso en carbonato de litio; Garrod difunde el tratamiento de la gota en 1859.', OCHRE),
    (1870, 'Neurología', 'Weir Mitchell lo propone como anticonvulsivo e hipnótico; en 1871 Hammond lo prescribe en Nueva York.', OCHRE),
    (1886, 'Depresión', 'Carl Lange lo usa en la depresión breve recurrente; Frederik Lange, en 35 melancólicos en 1894.', OCHRE),
    (1949, 'Manía', 'Cade comunica diez maníacos agudos tratados en Melbourne; dos años después, la primera muerte por intoxicación.', MAN),
    (1954, 'Ensayo', 'Schou aleatoriza la manía a litio o placebo con una moneda, en Risskov (Aarhus).', MAN),
    (1958, 'Medición', 'El fotómetro de llama de Coleman permite medir la litemia con precisión.', BLUE),
    (1961, 'Autorización', 'Francia; Reino Unido en 1966, Alemania en 1967, Italia y EE. UU. en 1970.', GREEN),
    (1964, 'Mantenimiento', 'Baastrup demuestra su eficacia en el mantenimiento.', MAN),
    (1968, 'Oposición', 'Blackwell y Shepherd: tóxico en la manía y de «metodología dudosa» en la prevención (1968–1972).', RED),
    (1974, 'Profilaxis', 'La autorización se amplía a la prevención de la enfermedad maníaco-depresiva.', GREEN),
    (1976, 'Litemia', 'Bech y colaboradores fijan con certeza las concentraciones recomendadas.', BLUE),
]


def lithhist(n, part):
    it = new_page('Litio: del urato a la profilaxis, 1800–1976', 'PARTE %s  ·  MONOGRAFÍAS · LITIO' % part,
                  tag_ok(f'E · L14 (2015), §16.1.1 (págs. 461–466), con Shorter 2009, Mitchell y Hadzi-Pavlovic 2000 y Bech 2006 | I · cronología local del fármaco | relación con pp. {pg_new("aedhist")} y {pg_new("lithcreat")}'), n)
    subtitle(it, 'El litio pasó por la gota y la neurología antes de llegar a la manía en 1949; la medida de la litemia y el ensayo de Schou lo hicieron utilizable.')
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 760, t1, 'Cronología del litio en medicina', accent=MAN)
    y = t0 + 56
    it.append(line_top(124, y - 8, 124, y + 28.0 * (len(LITH) - 1) + 6, LINE, 1.4))
    for yr, tag, s, col in LITH:
        it.append(text(68, y + 4, '%d' % yr, 'Roboto-Bold', 11, NAVY))
        it.append(rect_top(119, y - 4, 129, y + 6, 5, fill=col))
        it.append(text(140, y + 4, tag, 'Roboto-Bold', 9.4, col))
        lines = wrap(s, 'Roboto-Regular', 9.6, 520)
        for j, ln in enumerate(lines):
            it.append(text(228, y + 4 + j * 11.5, ln, 'Roboto-Regular', 9.6, INK))
        y += 28.0
    if y > t1 + 14:
        L.WARN.append('lithhist: cronología hasta %.0f' % y)
    panel(it, 771, t0, 1141, t1, 'El litio en la práctica, según el libro', accent=BLUE)
    notes = [('Litemia', 'Entre 0,4 y 1,2 mmol/L, en muestras tomadas 12 horas después de la dosis previa: el extremo bajo en mantenimiento y en mayores, '
              'el alto en niños (pág. 466).'),
             ('Agua y sodio', 'El litio inhibe la hormona antidiurética: la deshidratación eleva la litemia y la rehidratación rápida puede causar '
              'hiponatremia.'),
             ('Interacciones', 'Los diuréticos de asa y tiazídicos y los antiinflamatorios no esteroideos elevan la litemia; con antidepresivos sube el '
              'riesgo de síndrome serotoninérgico y con antipsicóticos el de síndrome neuroléptico maligno.'),
             ('Neurotoxicidad', 'El síndrome SILENT es una neurotoxicidad irreversible, con disfunción cerebelosa, tras una intoxicación o incluso con '
              'concentraciones terapéuticas en el uso prolongado.'),
             ('Embarazo', 'Es teratógeno en una minoría de recién nacidos, con la anomalía de Ebstein entre los defectos.')]
    y = t0 + 54
    for ttl, s in notes:
        it.append(text(789, y, ttl, 'Roboto-Bold', 10.4, NAVY))
        y = para(it, 789, y + 15, s, 334, size=9.4, lead=12.6) + 10
    card_row(it, [
        dict(title='Cade y Hammond', pill='E · L14', body=[
            'Cade buscaba una sustancia endógena en exceso en la manía y usó urato de litio como control en cobayas. El autor señala que los animales '
            'quizá estaban aletargados por intoxicación, y que las dosis de Hammond y de Cade eran tóxicas (págs. 463–465).']),
        dict(title='El nombre de la clase', pill='E · L14', body=[
            'Schou propuso «normalizador del ánimo» para el litio en 1963. «Estabilizador del ánimo» se había usado en los años cincuenta para una '
            'mezcla de anfetamina y barbitúrico en pacientes neuróticos, no en el trastorno bipolar (pág. 465).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'La cronología es la del libro, que se apoya en historias secundarias. Las bebidas con litio, como el refresco de 1929 que pasó a llamarse '
            f'7 Up, lo retiraron hacia 1948 por intoxicaciones. El efecto del litio sobre la creatividad está en la p. {pg_new("lithcreat")}.'])],
        572, X3, where='lithhist', bsize=10.0, lead=13.8)
    return it


# ================================================================== cap. 14 · orígenes de los demás fármacos
AED = [
    ('Valproato', 'Burton lo sintetiza en 1882 como análogo del ácido valérico; disolvente «inerte» de laboratorio.',
     'Eymard descubre por azar su efecto anticonvulsivo en 1962.', 'Antiepiléptico en Francia en 1967.',
     'Mayor riesgo de malformaciones de los antiepilépticos comunes; niveles de 50–150 mg/L en el TB.'),
    ('Carbamazepina', 'Schindler, en Geigy (Basilea), en 1953.', 'Primeros estudios en el TB en Japón, en 1971.',
     'Neuralgia del trigémino en 1962; antiepiléptico en Reino Unido (1965) y EE. UU. (1974).',
     'El más propenso a interacciones: inductor del CYP450 que reduce la eficacia de los anticonceptivos.'),
    ('Lamotrigina', 'Triazina distinta de los demás antiepilépticos.', '—', 'Comercializada por primera vez en 1994.',
     'Advertencia en recuadro de la FDA por meningitis aséptica desde diciembre de 2010; reacciones cutáneas graves.'),
    ('Clorpromazina', 'Descubierta en 1952 como anestésico; Laborit describe la indiferencia que induce.', 'Delay y Deniker, los primeros en usarla sola en la psicosis agitada.',
     '—', 'Base de los antipsicóticos de primera generación: síntomas extrapiramidales e hiperprolactinemia.'),
    ('Isoniazida e iproniazida', 'Antituberculosos de Roche; efecto psicotrópico observado en 1951.', 'Salzer y Lurie: mejora de dos tercios y término «antidepresivo» (1953).',
     'Iproniazida retirada en 1961 por hepatotoxicidad letal.', 'Delay y Buisson observaron el efecto un año antes, pero lo publicaron en 1958.'),
    ('Primer tricíclico', 'Kuhn, con Geigy, al intentar mejorar la clorpromazina (1957).', 'Kuhn acuña el término «timoléptico».', '—', 'El libro no da su nombre; es la imipramina.'),
    ('Fluoxetina', 'Desarrollada en Eli Lilly a principios de los setenta.', '—', 'Introducida en 1988 como primer ISRS.', '—'),
]


def aedhist(n, part):
    it = new_page('Los demás fármacos del trastorno bipolar: orígenes', 'PARTE %s  ·  MONOGRAFÍAS · ORÍGENES' % part,
                  tag_ok(f'E · L14 (2015), §16.1.2–16.1.4 (págs. 466–470) | I · solo se recogen las fechas que da el libro | relación con pp. {pg_new("lithhist")} y {pg_old(126)}'), n)
    subtitle(it, 'Ninguno de estos fármacos se diseñó para el trastorno bipolar: llegaron desde la epilepsia, la anestesia y la tuberculosis.')
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 1141, t1, 'Del laboratorio a la clínica · fechas según el libro', accent=PURPLE)
    rows = [list(r) for r in AED[:3]] + ['Antipsicóticos y antidepresivos'] + [list(r) for r in AED[3:]]
    rows = ['Antiepilépticos con eficacia probada en el TB'] + rows
    _tab(it, 68, t0 + 50, [150, 250, 230, 210, 214], ['Fármaco', 'Origen', 'Hito clínico', 'Autorización o comercialización', 'Nota'],
         rows, size=9.4, lead=12.0, pad=5.5, where='aedhist', ymax=t1 - 12)
    card_row(it, [
        dict(title='Solo tres antiepilépticos', pill='E · L14', body=[
            'Aunque la literatura usa «antiepiléptico» y «estabilizador» como sinónimos, solo el valproato, la carbamazepina y la lamotrigina '
            'tienen eficacia probada en el TB (pág. 466). La lamotrigina se metaboliza por glucuronidación y tiene menos interacciones.']),
        dict(title='Antidepresivos en el TB', pill='H · L14', body=[
            'Algunos datos sugieren que la actividad noradrenérgica sería necesaria para que un antidepresivo actúe en la depresión bipolar, y que '
            'esa misma actividad aumenta el riesgo de viraje (Fountoulakis 2012; pág. 470).']),
        dict(title='Lectura y límites', pill='I', body=[
            f'Las fechas son las del libro; donde no da una, la casilla queda vacía. La historia del litio está en la p. {pg_new("lithhist")}, '
            f'y la monografía de la asenapina, prototipo del patrón con evidencia y autorizaciones fechadas, en la p. {pg_old(126)}.'])],
        572, X3, where='aedhist', bsize=10.0, lead=13.8)
    return it


for _f in (icddsm, creatfk, scales, neurotests, guidehist, guidecomp, lithhist, aedhist):
    _f.nofix = True

PLACE = [
    ('1', 5, icddsm),
    ('2', 'creatfamily', creatfk),
    ('5', 44, scales),
    ('6', 'cogmeds', neurotests),
    ('11', 118, guidehist),
    ('11', 'guidehist', guidecomp),
    ('14', 127, lithhist),
    ('14', 'lithhist', aedhist),
]
