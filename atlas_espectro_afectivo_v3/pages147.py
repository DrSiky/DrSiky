"""Atlas v4.69 · curso de las fases y polaridad dominante, lote 8: neurobiología y predictores del viraje (P1134–P1137).

Cinco láminas con la ficha común (pages48), en el cap. 6 tras el proceso de viraje de Bunney: tasas de viraje con
antidepresivos y predictores clínicos según la revisión del NIMH (P1134, 2010), predictores por episodio en STEP-BD (P1135,
2015), mecanismos propuestos en la misma revisión (P1134), el comentario sobre neuroimagen funcional del viraje (P1136, 2012) y
la hipótesis de la manía como extensión de la depresión desde la plasticidad neuronal (P1137, 2013).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages41 import para
import layout31 as L
from layout31 import text, PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def _texto(it, top, head, body, where):
    """Texto de contexto bajo la tabla del panel derecho, cuando la fuente no da cifras para barras."""
    it.append(text(524, top, head, 'Roboto-Bold', 10.6, L.NAVY))
    y = para(it, 524, top + 24, body, 590, size=9.8, lead=13.0)
    if y > 550:
        L.WARN.append('%s: texto bajo la tabla hasta %.0f' % (where, y))


# ================================================================== Salvadore et al. 2010, antidepresivos y predictores
def salv10a(n, part):
    _sync()
    it = _lamina(
        n, part, 'Viraje con antidepresivos: tasas por clase y predictores (2010)', 'CURSO · VIRAJE IV',
        'E/H · P1134 (revisión narrativa del NIMH, MEDLINE 1966–2008, Journal of Clinical Psychiatry, 2010) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('bunn72b'), pg_new('switchrates')),
        'Las tasas de viraje con antidepresivos van del 10 al 70 % según el diseño; con tricíclicos son más altas que con ISRS, '
        'que apenas se separan del placebo.',
        'Revisión (P1134)',
        [('Definición', 'Transición súbita de un episodio a otro de polaridad opuesta. No hay criterio uniforme ni plazo acordado '
                        'desde el inicio del fármaco, lo que diluye las comparaciones entre estudios.'),
         ('Sin fármacos', 'En ingresados entre 1920 y 1959, el viraje espontáneo de la depresión a la hipomanía fue del 29 %; sin '
                          'esa referencia es difícil saber cuánto añade un antidepresivo.'),
         ('Curso con virajes', 'Con seguimiento de al menos tres años, quienes viraban tenían más ingresos y tardaban más en '
                               'recuperarse: el 50 % lo hacía a las 44 semanas con varios virajes, a las 12 con uno y a las 7 sin '
                               'viraje.'),
         ('Predictores', 'Los síntomas mixtos en la depresión predicen el viraje a la manía, y la manía mixta, el viraje a la '
                         'depresión. En un metaanálisis de nueve estudios viró más el TB I (14,2 %) que el TB II (7,1 %).'),
         ('Estado', 'Marco. Revisión narrativa de ensayos, cohortes y casos con criterios de viraje distintos; las tasas no son '
                    'comparables entre sí (E6).', ESTADO['Marco'])],
        'Tasas de viraje por clase (P1134)',
        [('Fármaco', 524), ('Viraje', 740), ('Fuente', 820)],
        [['Tricíclicos', '11,2 %', 'datos agrupados de ensayos'],
         ['ISRS', '3,7 %', 'datos agrupados de ensayos'],
         ['Placebo', '4,2 %', 'datos agrupados de ensayos'],
         ['Venlafaxina', '13,3–29 %', 'dos ensayos, TB I y II'],
         ['Bupropión', '0–17,9 %', 'cinco ensayos, con eutimizante'],
         ['No tricíclicos', '4,7 %', 'metaanálisis: placebo 3,8 %, tricíclicos 10 %']],
        [dict(title='Criterio', pill='E · P1134', body=[
            'En el ensayo de Post, el viraje fue del 15 al 31 % con venlafaxina, del 4 al 14 % con bupropión y del 7 al 16 % '
            'con sertralina, según el criterio empleado (CGI-BP o YMRS mayor de 13).']),
         dict(title='Doble acción', pill='H · P1134', body=[
            'Los autores sugieren que los fármacos que alteran más de un sistema monoaminérgico, como los tricíclicos y quizá '
            'la venlafaxina, viran más que los ISRS y otros antidepresivos de segunda generación.']),
         dict(title='Lectura', pill='I', body=[
            'La serie original de Bunney está en las pp. %d–%d; el marco sobre antidepresivos, en la p. %d, y las tasas '
            'actuales por fármaco, en la p. %d.' % (pg_new('bunn72a'), pg_new('bunn70'), pg_new('fkadrule'),
                                                   pg_new('switchrates'))])],
        'salv10a')
    _extra(it, 401, 'Viraje con antidepresivos según la fuente, % (P1134)',
           [('Tricíclicos, 80 estudios (Bunney)', 9.5, '9,5'), ('Tricíclicos, datos agrupados', 11.2, '11,2'),
            ('ISRS, datos agrupados', 3.7, '3,7'), ('Placebo, datos agrupados', 4.2, '4,2'),
            ('Tricíclicos, naturalista (Bottlender)', 34.0, '34'), ('Fluoxetina, naturalista (Boerlin)', 12.0, '12')],
           40.0, 330, NAVY,
           'Los estudios naturalistas dan tasas más altas que los ensayos, que incluyen formas más leves y eutimizante '
           'concomitante.',
           'salv10a', pitch=14.5)
    return it


# ================================================================== Niitsu, Fabbri y Serretti 2015, STEP-BD
def niit15(n, part):
    _sync()
    it = _lamina(
        n, part, 'Predictores del viraje de la depresión a la manía en STEP-BD (2015)', 'CURSO · VIRAJE V',
        'E · P1135 (cohorte naturalista STEP-BD, 1.720 pacientes y 8.915 episodios depresivos, análisis por episodio, Journal '
        'of Psychiatric Research, 2015) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('salv10a'), pg_new('switchrates')),
        'De 8.915 depresiones, el 5,7 % viró en 12 semanas; con elevación del ánimo, varios síntomas maníacos y crisis de '
        'pánico a la vez, el 24,6 %.',
        'Diseño y resultados (P1135)',
        [('Diseño', 'STEP-BD (EE. UU., 1999–2005), ambulatorio y naturalista. Viraje: depresión seguida de un episodio '
                    'maníaco, hipomaníaco o mixto en 12 semanas. Modelos mixtos con todos los episodios de cada paciente.'),
         ('Muestra', '1.720 pacientes con al menos 6 meses de seguimiento y alguna depresión; 352 viraron alguna vez. De 8.915 '
                     'episodios depresivos, 512 viraron (5,7 %).'),
         ('Quién vira', 'Quienes viraban tenían el doble de depresiones (8,6 frente a 4,3) y eran más a menudo mujeres. El '
                        'diagnóstico (TB I 22,2 % frente a TB II 17,4 %), la polaridad de inicio y la historia familiar no '
                        'diferían.'),
         ('Historia', 'Antes del ajuste final, más episodios previos, ciclación rápida el último año, intentos de suicidio y '
                      'anfetamina (OR 1,92) elevaban el riesgo; la psicoterapia previa lo reducía (OR 0,68).'),
         ('Estado', 'Parcial. Cohorte grande, pero el viraje se deduce del estado clínico registrado, sin instrumento '
                    'independiente, y faltan dosis y combinaciones (E4).', ESTADO['Parcial'])],
        'Viraje por episodio según cada predictor (P1135)',
        [('Predictor en la depresión', 524), ('Con él', 820), ('Sin él', 1000)],
        [['Elevación del ánimo probable, 4–7 días', '12,4 %', '5,2 %'],
         ['Elevación del ánimo definida, 4–7 días', '16,7 %', '5,2 %'],
         ['Dos o más síntomas maníacos moderados', '9,8 %', '4,7 %'],
         ['Crisis de pánico', '8,1 %', '5,2 %'],
         ['Al menos uno de los tres', '8,5 %', '4,3 %'],
         ['Los tres a la vez (OR 7,28)', '24,6 %', '4,3 %']],
        [dict(title='Modelo final', pill='E · P1135', body=[
            'Ajustando por historia y estado basal (1.052 pacientes, 5.116 episodios) quedaron tres predictores independientes: '
            'elevación del ánimo en los 4–7 días previos, dos o más síntomas maníacos al menos moderados y crisis de pánico.']),
         dict(title='Venlafaxina', pill='E · P1135', body=[
            'Se asoció al viraje solo tras el ajuste (p 0,038) y no en episodios de bajo ni de alto riesgo: efecto marginal. '
            'Los tricíclicos y los IMAO apenas se prescribían y no pudieron evaluarse.']),
         dict(title='Lectura', pill='I', body=[
            'Los síntomas mixtos ya figuraban como predictor en la revisión de la p. %d; las tasas por fármaco están en la '
            'p. %d.' % (pg_new('salv10a'), pg_new('switchrates'))])],
        'niit15')
    _extra(it, 401, 'Viraje según los predictores presentes, % (P1135)',
           [('Todos los episodios', 5.7, '5,7'), ('Ninguno de los tres', 4.3, '4,3'), ('Al menos uno', 8.5, '8,5'),
            ('Los tres', 24.6, '24,6'), ('Con venlafaxina en curso', 6.5, '6,5')],
           30.0, 330, PURPLE,
           'Valor predictivo positivo de los tres predictores, 0,25; negativo, 0,96: sirven sobre todo para descartar el '
           'viraje.',
           'niit15', pitch=14.5)
    return it


# ================================================================== Salvadore et al. 2010, mecanismos
def salv10b(n, part):
    _sync()
    it = _lamina(
        n, part, 'Mecanismos del viraje: catecolaminas, eje HPA, sueño y BDNF (2010)', 'CURSO · VIRAJE VI',
        'E/H · P1134 (revisión narrativa del NIMH con datos clínicos, de casos y preclínicos, 2010) | I · el estado lo asigna '
        'el atlas | relación con pp. %d y %d' % (pg_new('bunn72b'), pg_old(77)),
        'Los corticoides, los agonistas dopaminérgicos y la privación de sueño provocan virajes rápidos, a veces incluso en '
        'sanos; por eso los autores los proponen como modelos de estudio.',
        'Revisión (P1134)',
        [('Catecolaminas', 'La noradrenalina, el AMP cíclico y la dopamina urinarios suben antes del viraje. La depleción con '
                           'alfa-metil-p-tirosina en eutímicos con litio no deprime, pero provoca hipomanía de rebote.'),
         ('Dopamina', 'La levodopa provocó hipomanía en 6 de 7 depresiones bipolares a los 7,8 días de media, y cedía en 24–48 '
                      'horas al retirarla; la anfetamina, a 5–10 mg/día, en 1 a 5 días.'),
         ('Eje HPA', 'Con corticoides, los síntomas psiquiátricos van del 5,7 al 32 % según el estudio, con relación '
                     'dosis-respuesta. 7 de 9 bipolares viraron pronto; la prednisona en días alternos indujo ciclos en tres.'),
         ('Sueño', 'La privación de sueño da respuesta antidepresiva aguda hasta en el 80 % de las depresiones bipolares y viraje '
                   'en el 10 al 30 %. Activaría el locus coeruleus cuando debería callar y dispararía CREB, BDNF y TrkB.'),
         ('Estado', 'Marco. Integra datos clínicos, de casos y preclínicos; los mecanismos son hipótesis de los autores '
                    '(E6, H).', ESTADO['Marco'])],
        'Intervenciones y viraje (P1134)',
        [('Intervención', 524), ('Latencia', 740), ('Mecanismo propuesto', 820)],
        [['Tricíclicos', '21–35 días', 'más de un sistema monoaminérgico'],
         ['Levodopa', '7,8 días', 'dopamina y noradrenalina'],
         ['Anfetamina', '1–5 días', 'liberación de dopamina'],
         ['Corticoides', 'días', 'eje HPA, receptor de glucocorticoides'],
         ['Privación de sueño', '1 noche', 'locus coeruleus, CREB y BDNF'],
         ['Lamotrigina o riluzol', '—', 'sin viraje significativo']],
        [dict(title='Ritmos', pill='E · P1134', body=[
            'En el NIMH los virajes a la manía ocurrían más por la mañana. En un registro EEG, cuatro virajes durante el sueño '
            'siguieron siempre a una fase REM. Los ratones con CLOCK alterado muestran conducta de tipo maníaco.']),
         dict(title='BDNF', pill='H · P1134', body=[
            'Para los autores es el candidato más sólido: el alelo Val66 se transmite en exceso en el TB y se asocia a inicio '
            'precoz. Proponen estudiar el viraje con la privación de sueño, que actúa rápido.']),
         dict(title='Lectura', pill='I', body=[
            'Los disparadores clínicos del viraje están en la p. %d; la manía tras metilfenidato en registros suecos, en la '
            'p. %d.' % (pg_old(77), pg_new('stimman'))])],
        'salv10b')
    _extra(it, 401, 'Viraje o síntomas con cada intervención, % (P1134)',
           [('Privación de sueño, viraje mín.', 10.0, '10'), ('Privación de sueño, viraje máx.', 30.0, '30'),
            ('Corticoides, síntomas psiquiátricos máx.', 32.0, '32'), ('Corticoides en bipolares', 77.8, '7 de 9'),
            ('Levodopa en depresión bipolar', 85.7, '6 de 7')],
           100.0, 330, TEAL,
           'Poblaciones y diseños distintos; las dos últimas barras son series pequeñas.',
           'salv10b', pitch=14.5)
    return it


# ================================================================== Blumberg 2012, comentario
def blum12(n, part):
    _sync()
    it = _lamina(
        n, part, 'Neuroimagen del viraje: amígdala, orbitofrontal e ínsula (2012)', 'CURSO · VIRAJE VII',
        'H · P1136 (comentario editorial a un estudio de RM funcional en pacientes sin medicación, Biological Psychiatry, '
        '2012) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('bunn72b'), pg_new('salv10b')),
        'En pacientes sin medicación, la eutimia ya muestra respuestas anómalas a estímulos negativos y cada polo tiene su '
        'patrón regional; falta saber qué causa el viraje y qué es consecuencia.',
        'Comentario (P1136)',
        [('Estudio comentado', 'RM funcional con caras emocionales en personas con TB sin medicación, en manía o hipomanía, '
                               'depresión y eutimia (Hulvershorn et al., 2012). Las anomalías en eutimia podrían ser rasgos y '
                               'marcadores de vulnerabilidad.'),
         ('Regiones', 'Amígdala alterada en depresión y eutimia, no en manía; corteza orbitofrontal menos activa en manía o '
                      'hipomanía; ínsula más activa en eutimia y en manía o hipomanía.'),
         ('Pistas clínicas', 'En los años setenta, el sueño total y el REM caían antes de la manía plena, junto con cambios de '
                             'temperatura, hormonas y catecolaminas. El hipotálamo es difícil de estudiar con RM funcional.'),
         ('Cognición social', 'Al pasar de la eutimia a la manía aumenta la percepción del entorno y de lo que sienten los '
                              'demás; la ínsula, que vigila estados internos y empatía, podría explicarlo.'),
         ('Estado', 'Marco. Comentario de experto sobre un estudio de neuroimagen y la literatura previa, sin datos propios '
                    '(E6).', ESTADO['Marco'])],
        'Candidatos al mecanismo del viraje (P1136)',
        [('Nivel', 524), ('Candidato', 680), ('Situación', 860)],
        [['Circuito', 'amígdala, COF, ínsula', 'patrones distintos por polo'],
         ['Catecolaminas', 'supersensibilidad', 'hipomanía tras depleción con AMPT'],
         ['Serotonina', '5HTTLPR', 'viraje con antidepresivos, sin replicar'],
         ['Señalización', 'PKC, GSK-3, CREB, BDNF', 'Val66 asociado a ciclación'],
         ['Genes nuevos', 'CACNA1C, CLOCK', 'apenas estudiados en el viraje'],
         ['Estrés', 'eje HPA', 'corticoides y manía; retirada y depresión']],
        [dict(title='Monoaminas', pill='H · P1136', body=[
            'Subgrupos con fondos genéticos distintos en la transmisión monoaminérgica podrían tener circuitos y '
            'vulnerabilidades al viraje diferentes; el 5HTTLPR modula la respuesta corticolímbica en el TB.']),
         dict(title='Estrés', pill='H · P1136', body=[
            'El estrés remodela dendritas y reduce sustancia gris en regiones prefrontales y límbicas. La esclerosis múltiple '
            'vuelve a proponerse como modelo, ahora que los factores inmunitarios ganan peso.']),
         dict(title='Lectura', pill='I', body=[
            'Retoma los datos de Bunney (pp. %d–%d) y los mecanismos revisados en la p. %d.'
            % (pg_new('bunn72a'), pg_new('bunn72b'), pg_new('salv10b'))])],
        'blum12')
    _texto(it, 401, 'Lo que falta (P1136)',
           'De los mecanismos candidatos no se sabe cuáles generan el viraje y cuáles son su consecuencia; la RM funcional '
           'durante episodios plenos refleja sobre todo lo segundo. Los estudios de los años setenta fueron fecundos porque '
           'observaban a pacientes ingresados y sin medicación antes y al comienzo del viraje, algo hoy mucho más difícil. La '
           'autora pide modelos integrados que unan moléculas, circuitos, emoción y ritmos circadianos, con evaluaciones en el '
           'momento mismo del viraje.',
           'blum12')
    return it


# ================================================================== Mizuno et al. 2013, hipótesis
def mizu13(n, part):
    _sync()
    it = _lamina(
        n, part, 'La manía como extensión de la depresión: plasticidad y carga (2013)', 'CURSO · VIRAJE VIII',
        'H · P1137 (artículo de hipótesis con un experimento propio en ratas, Medical Hypotheses, 2013), P1415 (revisión narrativa, 2024) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('salv10b'), pg_old(77)),
        'Un grupo japonés propone que la manía no es el polo opuesto de la depresión, sino un deterioro mayor de la plasticidad '
        'neuronal, y que los antidepresivos viran al añadir carga.',
        'Hipótesis (P1137)',
        [('Pregunta', '¿Qué proceso produce síntomas en apariencia opuestos? El zinc bajo y el aislamiento social dañan la '
                      'plasticidad neuronal y se asocian a depresión; juntos se asocian a agresividad.'),
         ('Hipótesis', 'Un deterioro moderado de la plasticidad produciría depresión y uno mayor, no más depresión sino manía: '
                       'la manía sería una extensión de la depresión, no su contrario.'),
         ('Segundo eje', 'La plasticidad no basta: la carga sobre la neurotransmisión también decide la polaridad (la '
                         'anfetamina activa, la reserpina deprime). Proponen leer el trastorno afectivo en dos ejes.'),
         ('Antidepresivos', 'Aumentan la carga. Si el deterioro aún no ha pasado el fondo de la depresión, mejoran; si ya lo ha '
                            'pasado, como suponen en la bipolaridad, provocan el viraje.'),
         ('Estado', 'Propuesta. Hipótesis apoyada en un experimento propio con ratas y en hallazgos preclínicos ajenos; sin '
                    'datos en pacientes (H, E7).', ESTADO['Propuesta'])],
        'Fenómenos clínicos en los dos ejes (P1137)',
        [('Fenómeno', 524), ('Eje', 700), ('Explicación propuesta', 800)],
        [['Depresión', 'plasticidad', 'deterioro moderado'],
         ['Manía', 'plasticidad', 'deterioro mayor, no lo opuesto'],
         ['Estado mixto', 'plasticidad', 'punto intermedio o sistemas dispares'],
         ['Eutimizantes y TEC', 'plasticidad', 'la recuperan y mejoran ambos polos'],
         ['Viraje por antidepresivo', 'carga', 'más carga con plasticidad ya muy dañada'],
         ['Manía tras la retirada', 'ambos', 'cae la carga y empeora la plasticidad']],
        [dict(title='Plasticidad', pill='H · P1137', body=[
            'El BDNF en sangre baja tanto en la depresión como en la manía frente a controles; para los autores, por eso la '
            'manía no es lo opuesto de la depresión desde la plasticidad.']),
         dict(title='Disforias', pill='H · P1137', body=[
            'Extienden el mismo mecanismo a la disforia irritable crónica asociada a antidepresivos (ACID), la disforia '
            'tardía y la disforia agitada, y a la rara manía tras retirar un antidepresivo.']),
         dict(title='Lectura', pill='I', body=[
            'Es una hipótesis con apoyo preclínico indirecto y sin prueba en pacientes. Los modelos clásicos del paso entre '
            'estados están en la p. %d. El marco de 2024 trata solo la depresión mayor: que el BDNF baje en ambos polos '
            'impide usarlo para distinguirlos.' % pg_old(77)])],
        'mizu13')
    _texto(it, 401, 'El experimento en ratas (P1137)',
           'Ratas Wistar macho, aisladas o en grupo desde las 3 semanas y con dieta pobre en zinc o normal desde las 4, durante '
           '2 semanas (14 a 21 por grupo). En el laberinto en cruz elevado fueron significativos la dieta y su interacción con '
           'el aislamiento; solo la comparación entre aisladas y aisladas sin zinc alcanzó P < 0,05. Por separado, cada factor '
           'tendía a aumentar la ansiedad; juntos, a reducirla. Los autores leen esa menor ansiedad, con la agresividad '
           'descrita en ratones, como un estado de tipo maníaco.',
           'mizu13')
    return it


for _f in (salv10a, niit15, salv10b, blum12, mizu13):
    _f.nofix = True

PLACE = [('6', 'bunn70', salv10a), ('6', 'salv10a', niit15), ('6', 'niit15', salv10b), ('6', 'salv10b', blum12),
         ('6', 'blum12', mizu13)]
