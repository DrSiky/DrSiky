"""Atlas v4.0 · lote 25 · lo que quedaba de la carpeta iCloud …/PDFs/Bipolar/ (2-dic-2026).

COGNICIÓN (cogbp, cap. 6): bipolar I frente a II y peso de la cognición en la función (P576–P579).
ISBD (isbd9, cap. 9): grupo pediátrico (2017) con la revisión de validez de 2008, y grupo vascular (2020) (P573–P575).
METABOLISMO (metab4, cap. 13): peso y metabolismo de asenapina, iloperidona, lurasidona y paliperidona (P587).
LITIO (lithcirc, cap. 14): cronotipo, ritmo circadiano y respuesta al litio (P584–P586).
CARIPRAZINA (cari, cap. 14): de los ensayos de manía al mantenimiento negativo de 2024 (P580–P583).

Fuentes en refs70 (P573–P587), verificadas en PubMed el 2-dic-2026. Clave F/E/I/H/G del atlas. No prescriptivo.
"""
from pages43 import tag_ok, X3, bars, logdots  # noqa: F401
from pages41 import panel, dot, ctext, num, subtitle, para, card_row, chip, DEP, MAN, GREEN  # noqa: F401
from layout31 import new_page, text, line_top, sw
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE, PURPLE, LINE  # noqa: F401
from pages69 import _boxed, _chips
from pages68 import _timeline

PG = None
POS = {}
L, R = (50, 590), (601, 1141)
S, LD = 12.6, 17.4      # cuerpo
SS, LS = 11.2, 15.2     # notas
CB, CL = 12.8, 17.8     # tarjetas


def pg_new(name):
    return POS[name]


def pg_old(p151):
    return PG(p151)


def _bul(tmp, x, b, w, items, col, size=S, lead=LD):
    for s in items:
        tmp.append(text(x, b, '•', 'Roboto-Bold', size, col))
        b = para(tmp, x + 14, b, s, w - 14, size=size, lead=lead, color=INK) + 5
    return b


def _ci(it, x0, x1, base0, rows, lo, hi, ticks, label_w, ref=0.0, pitch=30, lsize=10.2):
    """Estimaciones con intervalo (escala lineal). rows: (etiqueta, est, li, ls, color, texto)."""
    xa = x0 + label_w

    def X(v):
        return xa + (x1 - xa) * (v - lo) / (hi - lo)
    bot = base0 + pitch * (len(rows) - 1) + 12
    for t in ticks:
        it.append(line_top(X(t), base0 - 16, X(t), bot, stroke=LINE, lw=1.2 if t == ref else 0.6))
        ctext(it, X(t), bot + 14, num(t), 'Roboto-Regular', 9.2, GRAY)
    for k, (lab, e, a, b, col, s) in enumerate(rows):
        yb = base0 + pitch * k
        it.append(text(x0, yb + 3, lab, 'Roboto-Regular', lsize, INK))
        it.append(line_top(X(a), yb, X(b), yb, stroke=col, lw=2.0))
        dot(it, X(e), yb, 5.0, col)
        it.append(text(X(b) + 8, yb + 3.5, s, 'Roboto-Medium', 9.6, INK))
    return bot + 14


# ================================================================== COGNICIÓN · bipolar I y II, y función
def cogbp(n, part):
    it = new_page('Cognición en el bipolar I y el II, y su peso en la función', 'PARTE %s  ·  CURSO · COGNICIÓN' % part,
                  tag_ok(f'E · P576, P577 (2008), P578 (2012), P579 (2015) | relación con pp. {pg_new("cogphase")}, '
                         f'{pg_new("neurotests")} y {pg_new("convmark")}'), n)
    subtitle(it, 'Dos muestras de 2008 discrepan sobre si el bipolar II rinde mejor que el I; la cognición se asocia con la '
                 'función cotidiana con una r media de 0,27 (2012).')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Múnich (Dittmann y cols., 2008): 65 pacientes con bipolar I, 38 con bipolar II y 62 controles, '
                 'todos en eutimia desde al menos un mes.', w, size=S, lead=LD, color=NAVY, font='Roboto-Medium') + 4
        b = _bul(tmp, x, b, w, [
            'Bipolar I por debajo de los controles en velocidad psicomotora, memoria de trabajo, aprendizaje verbal, memoria '
            'demorada y funciones ejecutivas.',
            'Bipolar II por debajo en velocidad psicomotora, memoria de trabajo, capacidad visoconstructiva y funciones '
            'ejecutivas, pero no en aprendizaje verbal ni memoria demorada.',
            'Los dos grupos de pacientes no difirieron entre sí en ningún dominio: los autores concluyen que el patrón es '
            'similar.'], MAN)
        b = para(tmp, x, b + 6, 'Oslo (Simonsen y cols., 2008): 42 con bipolar I, 31 con bipolar II y 124 controles.', w, size=S,
                 lead=LD, color=NAVY, font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'El bipolar I rindió peor que los controles y que el bipolar II en todas las medidas de memoria; el '
                 'bipolar II solo quedó por debajo en una parte de las medidas de atención y función ejecutiva. Proporción media con '
                 'deterioro clínicamente significativo (1,5 DE o más por debajo de los controles):', w, size=S, lead=LD, color=INK)
        return bars(tmp, x, b + 22, [('Bipolar I', 24, MAN, '24 %'), ('Bipolar II', 13, PURPLE, '13 %')], 30, w, 120, pitch=26,
                    lsize=10.2, h=11)
    tl = _boxed(it, L[0], t0, L[1], 'Bipolar I frente a bipolar II (P576, P577)', MAN, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Metaanálisis de Depp y cols. (2012)', w, size=S, lead=LD, color=NAVY,
                 font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'De 486 artículos, 22 estudios con 1344 participantes relacionaban pruebas neuropsicológicas objetivas '
                 'con la función cotidiana. La correlación media fue r = 0,27, significativa en los 11 dominios y casi igual entre '
                 'ellos. Fue menor con las escalas del clínico y el autoinforme que con las pruebas de ejecución y los hitos reales, '
                 'como el empleo. Ningún moderador (edad, estado clínico, diseño) resultó significativo, y la magnitud es muy '
                 'parecida a la de la esquizofrenia.', w, size=S, lead=LD, color=INK)
        tmp.append(line_top(x, b + 8, x + w, b + 8, stroke=LINE, lw=0.6))
        b = para(tmp, x, b + 30, 'Revisión sistemática de Baune y Malhi (2015)', w, size=S, lead=LD, color=NAVY,
                 font='Roboto-Medium') + 4
        return para(tmp, x, b, '18 estudios en adultos de 18 a 60 años. La cognición se asoció con la función de forma transversal '
                    'y prospectiva, tanto en pacientes sintomáticos como eutímicos. Las escalas globales, como la GAF, dieron '
                    'asociaciones inconstantes; las de función social y laboral, una relación constante. La función ejecutiva es la '
                    'más afectada, y los datos emergentes sugieren que la cognición predice la función futura mejor que la gravedad '
                    'de los síntomas afectivos.', w, size=S, lead=LD, color=INK)
    tr = _boxed(it, R[0], t0, R[1], 'Cognición y función cotidiana (P578, P579)', TEAL, right)
    card_row(it, [
        dict(title='Dos muestras, dos respuestas', pill='E · P576–P577', body=[
            'Con menos de 70 pacientes con bipolar II entre ambas, Múnich no halló diferencias y Oslo sí, sobre todo en memoria. '
            'La pregunta sigue abierta con estos datos de 2008.']),
        dict(title='Cómo se mide la función', pill='E · P578–P579', body=[
            'La asociación depende más de cómo se mide la función que del dominio cognitivo: las medidas de ejecución y las '
            'específicas de cada ámbito la captan mejor que las globales.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Completa la cognición por fase (p. %s) y las pruebas por dominio (p. %s) con la comparación entre subtipos.'
            % (pg_new('cogphase'), pg_new('neurotests'))])],
        max(tl, tr) + 12, X3, where='cogbp', bsize=CB, lead=CL)
    return it


# ================================================================== ISBD · pediátrico y vascular
def isbd9(n, part):
    it = new_page('ISBD: el trastorno bipolar pediátrico y el vínculo vascular', 'PARTE %s  ·  POBLACIONES · ISBD' % part,
                  tag_ok(f'E · revisión P574 (2008) | E · grupos de trabajo P573 (2017) y P575 (2020) | relación con pp. '
                         f'{pg_old(99)}, {pg_new("kidtx")} y {pg_old(104)}'), n)
    subtitle(it, 'En 2017, la ISBD dio por superada la disputa sobre la irritabilidad en la infancia; en 2020 pidió estudiar el '
                 'exceso de enfermedad vascular, descrito hace más de un siglo.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = _timeline(tmp, x, x + w, t0 + 58, [
            ('2008', PURPLE, 'P574', 'Revisión cualitativa de Youngstrom, Birmaher y Findling. La validez del diagnóstico en niños y '
             'adolescentes se apoya en los criterios clásicos: demografía, entorno familiar, genética, seguimiento de jóvenes en '
             'riesgo, respuesta al tratamiento y neurobiología. Propone un esquema diagnóstico con definiciones operativas del '
             '«bipolar no especificado». Desacuerdos: el peso del ánimo eufórico frente al irritable y dónde termina el espectro.'),
            ('2017', BLUE, 'P573', 'Grupo de trabajo pediátrico de la ISBD (Goldstein y cols.), revisión selectiva de expertos. La '
             'división previa sobre la irritabilidad y los instrumentos de cribado se ha atenuado en gran medida. Hay ensayos de '
             'referencia en los episodios maníacos y mixtos, y menos datos en la depresión y la continuación. El tratamiento '
             'psicosocial añadido sirve de psicoeducación y actúa sobre todo en los síntomas depresivos. Los hallazgos '
             'neurocognitivos, de neuroimagen y de biomarcadores periféricos convergen con los de adultos.')],
            size=S, lead=LD)
        return para(tmp, x, b + 2, 'Según el grupo de 2017, las diferencias entre países (Estados Unidos frente al resto) y entre '
                    'edades (infancia frente a adultez) se han exagerado, aunque piden más investigación sobre ambas.', w, size=S,
                    lead=LD, color=INK)
    tl = _boxed(it, L[0], t0, L[1], 'Infancia y adolescencia (P574, P573)', BLUE, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Grupo de trabajo vascular de la ISBD (Goldstein y cols., 2020), revisión selectiva de expertos. '
                 'La asociación entre trastorno bipolar y enfermedad vascular es grande, constante entre estudios e independiente de '
                 'los factores de confusión donde se ha evaluado.', w, size=S, lead=LD, color=INK)
        b = _chips(tmp, x, x + w, b + 16, ['inicio en la adolescencia o adultez temprana', 'décadas de latencia',
                                          'enfermedad vascular'], RED, size=10.2)
        b = para(tmp, x, b + 2, 'Por esa latencia, los estudios se centran en factores de riesgo y fenotipos intermedios, como las '
                 'medidas estructurales y funcionales de imagen vascular. Mediadores propuestos:', w, size=S, lead=LD, color=INK)
        b = _chips(tmp, x, x + w, b + 16, ['tabaco', 'dieta', 'ejercicio', 'fármacos', 'inflamación sistémica'], NAVY, size=10.2)
        return para(tmp, x, b + 2, 'Apenas hay ensayos que actúen deliberadamente sobre esos mediadores, y ninguno ha tomado como '
                    'diana una medida de imagen vascular.', w, size=S, lead=LD, color=INK)
    tr = _boxed(it, R[0], t0, R[1], 'Vínculo vascular (P575)', RED, right)
    card_row(it, [
        dict(title='Qué tipo de evidencia es', pill='E', body=[
            'Los tres documentos son revisiones de expertos, no sistemáticas: resumen el consenso de su fecha y no lo '
            'cuantifican.']),
        dict(title='Dónde encaja', pill='E · I', body=[
            'La manía infantil y sus fármacos están en las pp. %s y %s; la comorbilidad médica y la carga metabólica, en la '
            'p. %s.' % (pg_new('kidmania'), pg_new('kidtx'), pg_old(104))]),
        dict(title='Lectura en el atlas', pill='I', body=[
            'El riesgo vascular se trata como una carga de la propia enfermedad que empieza décadas antes del evento, no solo '
            'como un efecto de los fármacos.'])],
        max(tl, tr) + 12, X3, where='isbd9', bsize=CB, lead=CL)
    return it


# ================================================================== METABOLISMO · cuatro antipsicóticos de segunda generación
def metab4(n, part):
    it = new_page('Peso y metabolismo de cuatro antipsicóticos nuevos (2012)', 'PARTE %s  ·  SEGURIDAD · PESO' % part,
                  tag_ok(f'E · P587 (2012), metaanálisis exploratorio | relación con pp. {pg_old(144)} y {pg_old(142)}'), n)
    subtitle(it, 'A corto plazo, la asenapina, la iloperidona y la paliperidona aumentaron el riesgo de ganar un 7 % de peso; la '
                 'lurasidona no lo hizo de forma significativa.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Revisión sistemática de De Hert y cols. (búsqueda 1966–marzo de 2012): 56 ensayos con 21 691 '
                 'pacientes, 49 en esquizofrenia (19 299) y 7 en trastorno bipolar (2392); el 64,3 % duraba 12 semanas o menos. '
                 'Riesgo relativo de ganar al menos un 7 % del peso frente al placebo, a corto plazo:', w, size=S, lead=LD,
                 color=INK)
        y = _ci(tmp, x, 548, b + 30, [
            ('Asenapina · 5 ensayos', 4.09, 2.25, 7.43, RED, '4,09 · NNH 17'),
            ('Iloperidona · 4 ensayos', 3.13, 2.08, 4.70, OCHRE, '3,13 · NNH 11'),
            ('Paliperidona · 12 ensayos', 2.17, 1.64, 2.86, PURPLE, '2,17 · NNH 20'),
            ('Lurasidona · 6 ensayos', 1.42, 0.87, 2.29, TEAL, '1,42 (n. s.)')],
            0, 8, (0, 1, 2, 4, 6, 8), 170, ref=1, pitch=30)
        return para(tmp, x, y + 20, 'Punto: riesgo relativo; línea: IC 95 %. La línea gruesa marca 1 (sin diferencia).', w, size=SS,
                    lead=LS, color=GRAY)
    tl = _boxed(it, L[0], t0, L[1], 'Ganancia de peso del 7 % o más (P587)', RED, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Kilos ganados frente al placebo a corto plazo (todos significativos):', w, size=S, lead=LD,
                 color=INK)
        b = bars(tmp, x, b + 22, [('Iloperidona · 1 ensayo', 2.50, OCHRE, '+2,50 kg'),
                                  ('Paliperidona · 15 ensayos', 1.24, PURPLE, '+1,24 kg'),
                                  ('Asenapina · 3 ensayos', 1.16, RED, '+1,16 kg'),
                                  ('Lurasidona · 5 ensayos', 0.49, TEAL, '+0,49 kg')], 2.8, w, 170, pitch=26, lsize=10.2, h=11,
                 suffix='')
        b = para(tmp, x, b + 4, 'A más de 12 semanas solo había datos suficientes para dos: asenapina +1,30 kg (3 ensayos) y '
                 'paliperidona +0,50 kg (6 ensayos).', w, size=S, lead=LD, color=INK)
        tmp.append(line_top(x, b + 8, x + w, b + 8, stroke=LINE, lw=0.6))
        return para(tmp, x, b + 30, 'Lípidos y glucosa: en general, sin diferencias clínicamente relevantes. Las excepciones salen '
                    'de un solo ensayo de iloperidona (colesterol total +11,6 mg/dL; glucosa +6,9 mg/dL) y de la paliperidona a '
                    'largo plazo (glucosa +3,39 mg/dL). Los autores concluyen que la lurasidona parece tener el menor potencial '
                    'de ganancia de peso, pero que los datos son aún demasiado escasos.', w, size=S, lead=LD, color=INK)
    tr = _boxed(it, R[0], t0, R[1], 'Kilos, lípidos y glucosa (P587)', NAVY, right)
    t2 = card_row(it, [
        dict(title='Sobre todo esquizofrenia', pill='E · P587', body=[
            'Solo 7 de los 56 ensayos eran de trastorno bipolar; las cifras se trasladan a esta población con esa reserva.']),
        dict(title='Un ensayo no es un perfil', pill='E', body=[
            'Los kilos y los lípidos de la iloperidona salen de un único ensayo de 300 pacientes; no son comparables en '
            'solidez con los 15 ensayos de la paliperidona.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Completa la carga metabólica comparada (p. %s) con cuatro fármacos que allí no tienen datos propios, con las '
            'cifras fechadas en 2012.' % pg_old(144)])],
        max(tl, tr) + 12, X3, where='metab4', bsize=CB, lead=CL)
    card_row(it, [
        dict(title='Glucosa', pill='E · P587', body=[
            'A corto plazo, la asenapina la bajó 3,95 mg/dL (2 ensayos) y la iloperidona la subió 6,9 mg/dL (1 ensayo); a '
            'largo plazo, la paliperidona la subió 3,39 mg/dL (6 ensayos).']),
        dict(title='Lípidos', pill='E · P587', body=[
            'La asenapina subió el colesterol total 6,53 mg/dL a largo plazo (1 ensayo); los cambios de triglicéridos con '
            'paliperidona fueron estadísticos, no clínicos.']),
        dict(title='Duración de los ensayos', pill='E · P587', body=[
            'El 64,3 % de los ensayos duraba 12 semanas o menos; el peso a largo plazo solo pudo combinarse para asenapina '
            'y paliperidona.'])],
        t2 + 12, X3, where='metab4b', bsize=CB, lead=CL)
    return it


# ================================================================== LITIO · cronotipo y ritmo circadiano
def lithcirc(n, part):
    it = new_page('Litio, cronotipo y ritmo circadiano', 'PARTE %s  ·  LITIO · RITMO' % part,
                  tag_ok(f'E · P584 (2017), P585 (2019), P586 (2021) | H · P1371 (revisión narrativa, 2019) | relación con pp. {pg_new("rhythms")}, '
                         f'{pg_new("lidose")} y {pg_new("lithfile")}'), n)
    subtitle(it, 'El cronotipo vespertino es frecuente en el trastorno bipolar; en 2019, los que respondían al litio eran más '
                 'matutinos, pero el efecto del litio sobre el ritmo sigue sin demostrarse (2021).')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Revisión sistemática de Melo y colaboradores (2017): 42 estudios con 3.432 pacientes.', w, size=S,
                 lead=LD, color=NAVY, font='Roboto-Medium') + 4
        b = _bul(tmp, x, b, w, [
            'El ritmo biológico está alterado incluso en pacientes sin tratamiento previo y con independencia del estado de '
            'ánimo.',
            'Los perfiles diarios de melatonina y cortisol indican una fase retrasada.',
            'La depresión se asocia con más alteraciones circadianas que la eutimia; en la manía hay pocos estudios, que muestran '
            'ritmos irregulares.',
            'El cronotipo vespertino es más frecuente en adultos con trastorno bipolar; su relación con los síntomas depresivos es '
            'contradictoria, y el único estudio en la manía no halló asociación.',
            'Los efectos de la psicoeducación y del litio sobre el ritmo apenas se han estudiado y no mostraron mejoría de sus '
            'parámetros; la genética es incipiente.'], PURPLE)
        tmp.append(line_top(x, b + 8, x + w, b + 8, stroke=LINE, lw=0.6))
        b = para(tmp, x, b + 30, 'Revisión narrativa de Gold y Kinrys (2019, P1371): fármacos con diana circadiana', w, size=S,
                 lead=LD, color=NAVY, font='Roboto-Medium') + 4
        return _bul(tmp, x, b, w, [
            'Litio: una revisión de 95 estudios le atribuye un retraso de la fase de sueño y vigilia y más regularidad de las '
            'actividades diarias; casi ningún estudio lo ha probado contra la disfunción circadiana como objetivo.',
            'Agomelatina (agonista MT1 y MT2) añadida a litio o valproato: dos estudios abiertos con respuesta alta y virajes, y '
            'un ensayo aleatorizado (172 frente a 172) sin diferencias con placebo a las 8 semanas.',
            'Ramelteón: menos recaídas en un ensayo de 83 pacientes eutímicos con insomnio; sin diferencias en otro de 318.'],
            PURPLE)
    tl = _boxed(it, L[0], t0, L[1], 'Cronotipo y ritmo en el trastorno bipolar (P584, P1371)', PURPLE, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'McCarthy y colaboradores (2019), dentro de un ensayo prospectivo multicéntrico de litio en monoterapia', w,
                 size=S, lead=LD, color=NAVY, font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'En 193 pacientes, los que respondían al litio eran más matutinos que los que no; el cronotipo '
                 'vespertino se asoció con más síntomas basales (depresión, manía, insomnio). En fibroblastos de 59 donantes, las '
                 'células de los respondedores tenían con más frecuencia un periodo circadiano corto y el litio lo acortaba.', w,
                 size=S, lead=LD, color=INK)
        tmp.append(line_top(x, b + 8, x + w, b + 8, stroke=LINE, lw=0.6))
        b = para(tmp, x, b + 30, 'Metaanálisis de Xu y colaboradores (2021), búsqueda hasta septiembre de 2020', w, size=S, lead=LD,
                 color=NAVY, font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'Cuatro estudios observacionales (n = 668) y uno experimental (n = 29). Diferencia de medias '
                 'estandarizada con el litio:', w, size=S, lead=LD, color=INK)
        y = _ci(tmp, x, 1080, b + 30, [
            ('Hacia la matutinidad', 0.42, -0.05, 0.90, PURPLE, '0,42'),
            ('Amplitud frente a antiepilépticos', 0.68, 0.01, 1.36, TEAL, '0,68 · 1 cohorte')],
            -0.5, 1.5, (-0.5, 0, 0.5, 1.0, 1.5), 210, ref=0, pitch=30)
        return para(tmp, x, y + 20, 'El intervalo de la matutinidad cruza el cero. Los autores concluyen que la evidencia es '
                    'insuficiente y proponen el cronotipo como posible biomarcador, estudiado con actigrafía.', w, size=SS, lead=LS,
                    color=GRAY)
    tr = _boxed(it, R[0], t0, R[1], 'Respuesta al litio y ritmo (P585, P586)', TEAL, right)
    card_row(it, [
        dict(title='Lo que coincide', pill='E', body=[
            'Las tres fuentes señalan el cronotipo: la vespertinidad es frecuente en el trastorno y la matutinidad acompaña a '
            'la respuesta al litio en un ensayo.']),
        dict(title='Lo que no está probado', pill='E · P584, P586', body=[
            'Que el litio corrija el ritmo en pacientes: en 2017 no mejoró sus parámetros, y en 2021 el efecto sobre la '
            'matutinidad no fue significativo.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'Hipótesis de mecanismo y de predicción de respuesta, no criterio de elección. Ritmos sociales en la p. %s; '
            'cronoterapia en la p. %s.' % (pg_new('rhythms'), pg_new('chrono'))])],
        max(tl, tr) + 12, X3, where='lithcirc', bsize=CB, lead=CL)
    return it


# ================================================================== CARIPRAZINA · de la manía al mantenimiento
def cari(n, part):
    it = new_page('Cariprazina: de la manía aguda al mantenimiento, 2015–2024', 'PARTE %s  ·  MONOGRAFÍAS · CARIPRAZINA' % part,
                  tag_ok(f'E · P580, P581 (2015), P582 (2020), P583 (2024) | relación con pp. {pg_new("nma69")}, '
                         f'{pg_new("fk_mania")} y {pg_new("fk_maint")}'), n)
    subtitle(it, 'Dos ensayos de tres semanas mostraron eficacia en la manía (2015); el ensayo de mantenimiento de 2024 no separó '
                 'del placebo, con una recaída del placebo inusualmente baja.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Agonista parcial D3/D2 con unión preferente a D3. Dos ensayos aleatorizados de tres semanas, '
                 'con dosis flexible de 3 a 12 mg/d, en episodios maníacos o mixtos del bipolar I. Respuesta en la YMRS (mejoría '
                 'del 50 % o más):', w, size=S, lead=LD, color=INK)
        b = bars(tmp, x, b + 22, [('Fase II · cariprazina', 48, MAN, '48 %'), ('Fase II · placebo', 25, GRAY, '25 %'),
                                  ('Fase III · cariprazina', 58.9, MAN, '58,9 %'), ('Fase III · placebo', 44.1, GRAY, '44,1 %')],
                 70, w, 170, pitch=25, lsize=10.2, h=11)
        return _bul(tmp, x, b + 4, w, [
            'Fase II (Durgam y colaboradores): 118 por brazo, dosis media de 8,8 mg/d; diferencia en la YMRS de −6,1 puntos. Acatisia '
            'del 22 % frente al 6 % y síntomas extrapiramidales del 16 % frente al 1 %; la glucosa en ayunas subió más que con '
            'placebo.',
            'Fase III (Sachs y colaboradores): 158 frente a 154; la separación se vio ya el día 4. Remisión del 51,9 % frente al 34,9 %; '
            'efectos más frecuentes: acatisia, extrapiramidalismo, temblor, dispepsia y vómitos; cambios metabólicos pequeños.'],
            MAN)
    tl = _boxed(it, L[0], t0, L[1], 'Manía aguda, 2015 (P580, P581)', MAN, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Metaanálisis de Pinto y colaboradores (2020), 7 ensayos aleatorizados', w, size=S, lead=LD, color=NAVY,
                 font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'Manía: DME −0,52 (−0,82 a −0,21) en la YMRS; remisión OR 2,05 (1,61–2,61) y respuesta OR 2,31 '
                 '(1,35–3,95). Depresión: DME −0,26 con 1,5 mg y −0,21 con 3 mg en la MADRS, efectos pequeños. Más efectos '
                 'adversos que con placebo, pero no más abandonos por ellos. Los autores pedían ensayos de profilaxis.', w, size=S,
                 lead=LD, color=INK)
        tmp.append(line_top(x, b + 8, x + w, b + 8, stroke=LINE, lw=0.6))
        b = para(tmp, x, b + 30, 'Mantenimiento: retirada aleatorizada de fase 3b (McIntyre y colaboradores, 2024)', w, size=S, lead=LD,
                 color=NAVY, font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'De 896 pacientes tratados 16 semanas con 3 mg/d en abierto, 440 estables pasaron a doble ciego '
                 'hasta 39 semanas. Recaída de cualquier episodio:', w, size=S, lead=LD, color=INK)
        b = bars(tmp, x, b + 22, [('3 mg/d · n = 148', 17.9, MAN, '17,9 % · HR 0,89 (0,5–1,5)'),
                                  ('1,5 mg/d · n = 147', 16.8, MAN, '16,8 % · HR 0,83 (0,5–1,4)'),
                                  ('Placebo · n = 145', 19.7, GRAY, '19,7 %')], 40, w, 150, pitch=25, lsize=10.2, h=11)
        return para(tmp, x, b + 2, 'Abandonos por efectos adversos: 7,5 % en la fase abierta y 1,6 % en la doble ciego.', w,
                    size=SS, lead=LS, color=GRAY)
    tr = _boxed(it, R[0], t0, R[1], 'Síntesis y prevención (P582, P583)', NAVY, right)
    t2 = card_row(it, [
        dict(title='Un mantenimiento negativo', pill='E · P583', body=[
            'Ninguna dosis superó al placebo en el tiempo hasta la recaída. Los autores atribuyen parte del resultado a una '
            'recaída del placebo inusualmente baja.']),
        dict(title='La acatisia, señal constante', pill='E · P580–P583', body=[
            'Aparece entre los efectos más frecuentes en los dos ensayos de manía y en la fase abierta de 2024.']),
        dict(title='Depresión bipolar', pill='E · P560', body=[
            'En la red de 2024, la cariprazina supera al placebo en la remisión de la depresión bipolar (p. %s).'
            % pg_new('nma69')])],
        max(tl, tr) + 12, X3, where='cari', bsize=CB, lead=CL)
    card_row(it, [
        dict(title='Abandonos en la fase II', pill='E · P580', body=[
            'Completaron el estudio el 63,6 % con cariprazina y el 61,9 % con placebo; los efectos adversos motivaron el '
            'abandono del 14 % y del 10 %.']),
        dict(title='Efectos en el mantenimiento', pill='E · P583', body=[
            'Fase abierta: acatisia, cefalea, insomnio y náuseas (5 % o más). Doble ciego: aumento de peso e insomnio.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'La eficacia antimaníaca descansa en ensayos de tres semanas; la prevención de recaídas no se demostró en el '
            'ensayo de mantenimiento de 2024.'])],
        t2 + 12, X3, where='carib', bsize=CB, lead=CL)
    return it


for _f in (cogbp, isbd9, metab4, lithcirc, cari):
    _f.nofix = True

PLACE = [
    ('6', 'neurotests', cogbp),
    ('9', 104, isbd9),
    ('13', 144, metab4),
    ('14', 'lithfile', lithcirc),
    ('14', 'brexfile', cari),
]
