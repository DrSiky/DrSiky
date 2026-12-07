"""Atlas v4.1 · lote 74 · cuatro láminas de tratamiento: TEC, esketamina, cariprazina y lumateperona (P870–P891, N74–N76).

Ficha común de pages48. Datos de los resúmenes verificados en PubMed el 3-dic-2026 y de Drugs@FDA (cartas de aprobación y fichas)
consultados el mismo día. El estado lo asigna el atlas (I). No prescriptivo.

  cap. 16 · tecbd   TEC en la depresión bipolar resistente y en la manía (P870–P877)
  cap. 16 · eskbd   Esketamina en la depresión bipolar resistente (P878–P883, N76)
  cap. 14 · caribd  Cariprazina en la depresión del bipolar I: cuatro ensayos (P884–P888, N74)
  cap. 14 · lumabd  Lumateperona en la depresión bipolar I y II (P266, P889–P891, N75)
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ------------------------------------------------------------------ cap. 16 · TEC
def tecbd(n, part):
    _sync()
    return _lamina(
        n, part, 'TEC en la depresión bipolar resistente y en la manía (2014–2021)', 'RESISTENCIA · TEC',
        'E3 · P870, P871, P872 (ECA noruego, 2014–2018) | E2 · P873 (2019), P876 (2021) | E6 · P874 (2019), P875 (2021) | E5 · P877 (2021) | '
        'I · estado asignado por el atlas | relación con p. %d' % pg_new('ketabd'),
        'En el único ECA, la TEC dio más respuesta que los fármacos y la misma remisión; la cognición general no empeoró, la memoria autobiográfica sí.',
        'Ficha del ensayo noruego (P870, 2015)',
        [('Diseño', 'ECA multicéntrico en siete unidades de agudos de Noruega (2008–2011): TEC frente a tratamiento farmacológico guiado por '
                    'algoritmo durante seis semanas.'),
         ('Muestra', '73 pacientes ingresados con depresión bipolar resistente (DSM-IV-TR).'),
         ('TEC', 'Tres sesiones semanales hasta seis semanas, electrodos unilaterales derechos y pulso breve.'),
         ('Medidas', 'MADRS, IDS-C30 y CGI-BP. Cognición con la batería MATRICS (MCCB) y memoria autobiográfica con la AMI-SF (P871, P872).'),
         ('Seguimiento', 'Tras las seis semanas, todos recibieron mantenimiento farmacológico guiado por algoritmo; la cognición se reevaluó a '
                         'los seis meses (P872).'),
         ('Crítica', 'Munkholm (Centro Nórdico Cochrane) objeta que las limitaciones del metaanálisis de Bahji no sostienen su llamada a usar '
                     'más la TEC (P874).'),
         ('Estado', 'Parcial: un solo ECA, con muestra pequeña; la remisión no difirió.', ESTADO['Parcial'])],
        'Eficacia y cognición (P870–P873, P876)',
        [('Medida', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Depresión, 6 semanas (P870)',
          'MADRS 6,6 puntos más baja con TEC (IC 95 % 2,5–10,6). Respuesta del 73,9 % frente al 35,0 %; remisión del 34,8 % frente al 30,0 %.',
          'Parcial · respuesta sí, remisión no'],
         ['Cognición (P871, P872)',
          'MCCB sin diferencias tras el tratamiento; a los 6 meses mejoró 4,1 puntos en ambos grupos (solo 26 completaron). Consistencia de la '
          'AMI-SF: 72,9 % frente a 80,8 % tras el tratamiento (p = 0,025); 64,3 % frente a 72,3 % a los 6 meses (p = 0,085).',
          'Parcial · memoria autobiográfica'],
         ['TB frente a TDM (P873)',
          '19 artículos. Respuesta del 77,1 % en la depresión bipolar y del 74,2 % en la unipolar (OR 0,73); remisión igual (52,3 % en ambas); '
          'menos sesiones hasta la respuesta en el TB (DME −0,23).',
          'Parcial · calidad baja (P874)'],
         ['Manía (P876)',
          '12 ECA, 863 pacientes, de bases chinas e inglesas: TEC más fármacos frente a fármacos solos, DME −3,50 en los síntomas maníacos; más '
          'deterioro de memoria y heterogeneidad alta.',
          'Parcial · heterogeneidad alta']],
        [dict(title='Respuesta no es remisión', pill='E3 · P870', body=[
            'Los autores concluyen que la remisión siguió siendo modesta con cualquiera de los dos tratamientos. La ventaja de la TEC está en la '
            'respuesta, no en llevar al paciente a la eutimia en seis semanas.']),
         dict(title='La TEC en la manía', pill='E6 · P875', body=[
            'La revisión de Elias, Thomas y Sackeim recuerda que las guías ya no sitúan la TEC en primera línea de la manía, y que el estigma y la '
            'logística la infrautilizan. Repasa la manía delirante, los estados mixtos y la TEC de mantenimiento.']),
         dict(title='Viraje durante la TEC', pill='E5 · P877', body=[
            'La revisión sistemática de la hipomanía o manía emergente con TEC halló solo 12 artículos con 17 pacientes, 9 de ellos sin antecedentes '
            'bipolares. Los datos no permiten conclusiones firmes sobre cómo manejarla.'])],
        'tecbd')


# ------------------------------------------------------------------ cap. 16 · esketamina
def eskbd(n, part):
    _sync()
    return _lamina(
        n, part, 'Esketamina en la depresión bipolar resistente (2023–2026)', 'RESISTENCIA · ESKETAMINA',
        'E4 · P878 (2023), P879 (2025), P881 (2025) | E5 · P880 (2024) | E6 · P882 (carta, 2026) | E2 · P883 (2025) | N76 (ficha FDA) | '
        'I · estado asignado por el atlas | relación con p. %d' % pg_new('ketabd'),
        'Sin ensayos aleatorizados: las cohortes describen respuestas parecidas a las de la unipolar, pocos virajes agudos y más en el mantenimiento.',
        'Ficha regulatoria y del estudio REAL-ESK (N76, P878)',
        [('Indicación', 'Spravato (FDA, NDA 211243) está indicado en el trastorno depresivo mayor: depresión resistente y síntomas depresivos con '
                        'ideación o conducta suicida aguda. No tiene indicación en el TB.'),
         ('REAL-ESK', 'Estudio naturalístico multicéntrico italiano: 35 pacientes con depresión bipolar resistente frente a 35 con depresión '
                      'unipolar resistente, evaluados al mes y a los tres meses (MADRS, HAM-D, HAM-A).'),
         ('Resultado', 'Mejoría significativa en ambos grupos, sin diferencias en respuesta ni remisión; efecto ansiolítico mayor en el TB y '
                       'ningún viraje asociado a la mejoría.'),
         ('Límite', 'Sin grupo de control, muestras pequeñas y esketamina añadida al tratamiento previo.'),
         ('Pautas', 'En Yale, ketamina IV de 0,5 mg/kg en 40 minutos o esketamina intranasal de 56 u 84 mg, dos veces por semana hasta cuatro '
                    'semanas; 518 meses-paciente de seguimiento (P880).'),
         ('Estado', 'Sin probar en ensayos: solo cohortes y series, con señales favorables.', ESTADO['Sin probar'])],
        'Eficacia y viraje en la práctica real',
        [('Estudio', 524), ('Resultado', 676), ('Estado', 1050)],
        [['REAL-ESK, anhedonia (P879)',
          '54 pacientes bipolares y 199 unipolares. Respuesta de la anhedonia a los 3 meses del 51,9 % y del 38 %; viraje maníaco del 5,6 % '
          'frente al 2,0 % (p = 1,000).',
          'Parcial · observacional'],
         ['Yale, 2014–2023 (P880)',
          'Ketamina IV o esketamina en 45 pacientes: respuesta del 39 % y remisión del 13,2 % tras la serie aguda. Sin virajes en la fase aguda; '
          'el 28,9 % tuvo síntomas hipomaníacos o maníacos durante el mantenimiento.',
          'Parcial · serie retrospectiva'],
         ['TriNetX, 1 año (P881)',
          '2126 pacientes emparejados, esketamina más eutimizante frente a eutimizante solo: menos eventos suicidas (HR 0,485 a 30 días) y '
          'viraje no aumentado (HR 0,673 al año).',
          'Parcial · discutido (P882)'],
         ['Ideación suicida (P883)',
          '13 ECA en depresión unipolar o bipolar, en monoterapia: la ketamina racémica redujo la ideación de forma rápida y transitoria; con '
          'esketamina, los datos fueron inconsistentes.',
          'Sin probar · con esketamina']],
        [dict(title='Aguda frente a mantenimiento', pill='I', body=[
            'Las series coinciden en que el viraje es raro durante las sesiones agudas. En Yale aparece con el mantenimiento: un evento cada 2,7 '
            'años-paciente. El riesgo, si existe, se concentra en el uso prolongado.']),
         dict(title='Datos que no se reproducen', pill='E6 · P882', body=[
            'La cohorte de TriNetX recibió en 2026 una carta titulada «datos no reproducibles». Hasta que se aclare, el HR antisuicida de P881 debe '
            'leerse con reserva.']),
         dict(title='Relación con la ketamina', pill='I', body=[
            'La p. %d recoge la revisión de la ketamina en la depresión bipolar (P868). La esketamina se usa fuera de indicación en el TB y casi '
            'siempre con un eutimizante de base.' % pg_new('ketabd')])],
        'eskbd')


# ------------------------------------------------------------------ cap. 14 · cariprazina en la depresión
def caribd(n, part):
    _sync()
    return _lamina(
        n, part, 'Cariprazina en la depresión del bipolar I (2016–2020)', 'MONOGRAFÍAS · CARIPRAZINA',
        'E · P884 (2016), P885 (2019), P886 (2020), P887 (2020) | E · P888 (post hoc, 2020) | F · N74 (FDA, 2019) | I · estado asignado por el '
        'atlas | relación con p. %d' % pg_new('cari'),
        'Tres de cuatro ensayos separaron del placebo con 1,5 mg/día, con diferencias de 2,5 a 4,0 puntos en la MADRS; la FDA aprobó la '
        'indicación en la depresión del bipolar I el 24 de mayo de 2019.',
        'Ficha de los ensayos y de la aprobación (N74)',
        [('Mecanismo', 'Agonista parcial D3/D2 y 5-HT1A, con unión preferente a D3.'),
         ('Ensayos', 'Uno de 8 semanas en fase 2 (P884) y dos de 6 semanas en fase 3 (P885, P886), con dosis fijas, en el bipolar I; un fase 2 '
                     'con bipolar I y II y dosis flexible (P887).'),
         ('Variable', 'Cambio en la MADRS a la semana 6, con modelo mixto de medidas repetidas y ajuste por multiplicidad.'),
         ('Población', 'Adultos de 18 a 65 años con episodio depresivo del bipolar I (DSM-IV-TR o DSM-5); según la ficha, edad media de 43 '
                       'años y 61 % de mujeres (N74).'),
         ('FDA', 'Suplemento S-006 de Vraylar: aprobado el 24-may-2019 para episodios depresivos del bipolar I, con los tres ensayos de 6 y '
                 '8 semanas (N74).'),
         ('Estado', 'Apoyada con 1,5 mg en el bipolar I; efecto pequeño; sin eficacia demostrada en el bipolar II (P887).', ESTADO['Apoyada'])],
        'Diferencia en la MADRS frente al placebo',
        [('Ensayo', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Fase 2, 8 semanas (P884)',
          '571 pacientes. 1,5 mg: −4,0 (IC 95 % −6,3 a −1,6), significativa tras ajuste; 3 mg: −2,5, no significativa tras ajuste; 0,75 mg, '
          'como placebo.',
          'Apoyada · 1,5 mg'],
         ['Fase 3 (P885, 2019)',
          '480 pacientes. 1,5 mg: −2,5 (−4,6 a −0,4); 3 mg: −3,0 (−5,1 a −0,9); ambas significativas. La CGI-S no separó tras ajuste.',
          'Apoyada · ambas dosis'],
         ['Fase 3 (P886, 2020)',
          '493 pacientes. 1,5 mg: −2,5 (p ajustada = 0,0417); 3 mg, no significativa. Aumento de peso de 0,5 kg o menos.',
          'Apoyada · 1,5 mg'],
         ['Fase 2, TB I y II (P887)',
          '233 pacientes, dosis baja (0,25–0,5 mg) o alta (1,5–3 mg): ninguna separó del placebo (−0,7 y 0,0).',
          'No apoyada · ensayo fallido'],
         ['CGI-S, gravedad global',
          'P884: −0,4 con 1,5 mg y −0,3 con 3 mg. P885: −0,2 y −0,3, no significativas tras ajuste. P886: −0,3 con 1,5 mg (p ajustada = 0,0417).',
          'Parcial · inconstante']],
        [dict(title='Con síntomas maníacos', pill='E · P888', body=[
            'En 1.383 pacientes de tres ensayos, el 58,4 % tenía síntomas maníacos (YMRS ≥ 4). Con ellos, ambas dosis separaron (−2,5 y −2,9); sin '
            'ellos, solo 1,5 mg (−3,3). Los autores sugieren dosis más altas con síntomas maníacos.']),
         dict(title='Efectos adversos', pill='E · P884–P886', body=[
            'Acatisia, inquietud, náuseas, insomnio y fatiga fueron los más frecuentes. Los cambios metabólicos fueron pequeños y parecidos al '
            'placebo.']),
         dict(title='Tamaño del efecto', pill='I', body=[
            'Diferencias de 2,5 a 4 puntos en la MADRS son modestas. El metaanálisis de la p. %d (P582) calculó una DME de −0,26 con 1,5 mg.'
            % pg_new('cari')])],
        'caribd')


# ------------------------------------------------------------------ cap. 14 · lumateperona
def lumabd(n, part):
    _sync()
    return _lamina(
        n, part, 'Lumateperona en la depresión bipolar I y II (2021–2025)', 'MONOGRAFÍAS · LUMATEPERONA',
        'E · P266 (2021), P889 (2023), P891 (2025) | E · P890 (post hoc, 2023) | F · N75 (FDA, 2021 y 2023) | I · estado asignado por el atlas | '
        'relación con p. %d' % pg_new('caribd'),
        'Con 42 mg/día separó del placebo sola (−4,6 en la MADRS) y con litio o valproato (−2,4), en el TB I y II; la FDA la aprobó en diciembre de 2021.',
        'Ficha de la aprobación (N75)',
        [('Indicación', 'Episodios depresivos del bipolar I o II en adultos, en monoterapia y como adición a litio o valproato. Aprobada el '
                        '17-dic-2021 (suplementos S-005 y S-006 de Caplyta).'),
         ('Monoterapia', 'Estudio 3 de la ficha (NCT03249376; P266): 6 semanas, 42 mg frente a placebo, 188 por grupo.'),
         ('Adición', 'Estudio 4 de la ficha (NCT02600507; P889): 6 semanas, 28 o 42 mg más litio o valproato, tras respuesta insuficiente a '
                     'estos.'),
         ('Población', 'Adultos de 18 a 75 años. En el estudio de monoterapia, mediana de 45 años y 58 % de mujeres (N75).'),
         ('Seguridad', 'Somnolencia, mareo y náuseas; poco extrapiramidalismo y pocos cambios metabólicos o de prolactina.'),
         ('Estado', 'Apoyada con 42 mg en el bipolar I y II; la dosis de 28 mg no separó.', ESTADO['Apoyada'])],
        'Diferencia en la MADRS frente al placebo con 42 mg',
        [('Ensayo', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Monoterapia (P266; N75)',
          '−4,6 (IC 95 % −6,3 a −2,8); tamaño del efecto −0,56. Separó tanto en el bipolar I como en el bipolar II.',
          'Apoyada'],
         ['Adición a litio o valproato (P889; N75)',
          '42 mg: −2,4 (−4,4 a −0,4; p = 0,02). 28 mg: −1,7 (p = 0,10), no significativa.',
          'Apoyada · 42 mg'],
         ['Rasgos mixtos, post hoc (P890)',
          'En el ensayo de monoterapia, −4,4 con rasgos mixtos (41,5 %, YMRS de 4 a 12) y −4,2 sin ellos.',
          'Parcial · post hoc'],
         ['Rasgos mixtos, ECA (P891)',
          '385 pacientes con depresión unipolar o bipolar con rasgos mixtos (DSM-5). En el subgrupo bipolar (n = 200), −5,7 (−8,29 a −3,05). '
          'Sin manía ni hipomanía emergentes.',
          'Apoyada · un ensayo']],
        [dict(title='Bipolar II incluido', pill='I', body=[
            'La ficha de la FDA nombra expresamente el bipolar I y el II. La cariprazina (p. %d) solo tiene ensayos positivos en el bipolar I; su '
            'único ensayo con bipolar II fracasó.' % pg_new('caribd')]),
         dict(title='Rasgos mixtos', pill='E · P891', body=[
            'El ensayo se diseñó para la depresión con rasgos mixtos según el DSM-5 y separó del placebo en los dos polos: −5,9 en la unipolar y '
            '−5,7 en la bipolar. También mejoró la YMRS.']),
         dict(title='Efecto de la adición', pill='I', body=[
            'Añadida a litio o valproato, la diferencia se reduce a la mitad (−2,4 frente a −4,6). En la ficha, el placebo mejoró 14,5 puntos con '
            'eutimizante y 12,1 sin él.'])],
        'lumabd')


for _f in (tecbd, eskbd, caribd, lumabd):
    _f.nofix = True

PLACE = [('16', 'ketabd', tecbd),
         ('16', 'tecbd', eskbd),
         ('14', 'cari', caribd),
         ('14', 'caribd', lumabd)]
