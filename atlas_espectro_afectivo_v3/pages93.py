"""Atlas v4.0 · lote 71 · capítulo 13: mecanismos de los fármacos antibipolares según Kato (P856, 2022).

Ficha común de pages48. Texto «Insights» de tres páginas: opinión de experto (E6) con un modelo neurobiológico propio (H). El estado lo
asigna el atlas (I). No prescriptivo."""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def kato22(n, part):
    _sync()
    return _lamina(
        n, part, 'Mecanismos de los antibipolares: el modelo de Kato (2022)', 'MECANISMO · MODELO',
        'E6 · P856 (comentario «Insights», 2022) | H · modelo neurobiológico del autor | H · P1368 (2017) y P1370 (2020), revisiones narrativas | I · estado asignado por el atlas | relación con pp. %d y %d'
        % (pg_old(136), pg_new('dopamine')),
        'Kato propone que cada familia de fármacos actúa sobre una capa distinta de un mismo circuito: calcio intracelular, excitabilidad neuronal y serotonina en los '
        'circuitos emocionales.',
        'Ficha del modelo (P856, 2022)',
        [('Tipo', 'Hipótesis integradora (H) del autor, ya formulada en 2019, resumida en un comentario de tres páginas (E6).'),
         ('Postulado', 'Factores genéticos de la vía del calcio (canales de calcio, regulación mitocondrial del calcio) alteran la señal intracelular, causan '
                       'hiperexcitabilidad neuronal y la hiperactividad de los circuitos emocionales.'),
         ('Circuito', 'Neuronas serotoninérgicas, núcleo paraventricular del tálamo, núcleo accumbens y amígdala. El paraventricular, rico en receptores 5-HT7 '
                      'y en canales de calcio de tipo T, regularía la intensidad de la emoción.'),
         ('Implicación terapéutica', 'Si el modelo es cierto, combinar tratamientos que actúan en capas distintas (polifarmacia racional) podría quedar validado.'),
         ('Estado', 'Propuesta: integra hallazgos genéticos, de neuronas derivadas de células pluripotentes y de modelos animales, sin prueba clínica directa.',
          ESTADO['Propuesta'])],
        'Qué hace cada tratamiento (P856, con P1368 y P1370)',
        [('Tratamiento', 524), ('Mecanismo propuesto y apoyo citado', 676), ('Estado', 1050)],
        [['Litio',
          'Inhibe la inositol monofosfatasa (IMPasa) y modera la elevación del calcio intracelular. El ebselen, otro inhibidor de la IMPasa, mostró efecto antimaníaco '
          'en un ensayo de fase 2a. En neuronas de pacientes, normalizó la hiperexcitabilidad solo en las de respondedores.',
          'Parcial'],
         ['Litio · otras vías (P1368)',
          'Revisión de 2017: inhibición directa de la GSK-3β, aumento del BDNF, efecto antioxidante y antiapoptótico. En neuroimagen, más volumen de '
          'sustancia gris e integridad de la blanca en tratados, aunque otros estudios no hallan efecto. Ninguna vía basta para explicar la clínica.',
          'Parcial'],
         ['Antiepilépticos',
          'Valproato, lamotrigina y carbamazepina comparten la inhibición de canales iónicos y reducirían la excitabilidad; el valproato tiene otros mecanismos '
          '(HDAC, estrés del retículo).',
          'Parcial'],
         ['Antipsicóticos',
          'El efecto antimaníaco se atribuye al antagonismo D2. Los que tienen efecto en la depresión bipolar (quetiapina, lurasidona, cariprazina, olanzapina, '
          'lumateperona) comparten antagonismo 5-HT2 y 5-HT7, y se usan a dosis menores.',
          'Propuesta'],
         ['Cariprazina · D3 (P1370)',
          'Agonista parcial D3, D2 y 5-HT1A: su afinidad por D3 supera la de la propia dopamina. El agonismo D3 presináptico liberaría dopamina en la '
          'corteza prefrontal (hipótesis del efecto antianhedónico). Metabolito con semivida de 1 a 3 semanas; 1,5 mg/d en la depresión, 3–6 en la manía.',
          'Propuesta'],
         ['TCC',
          'Normalizaría el sesgo del equilibrio entre emoción y cognición.',
          'Propuesta']],
        [dict(title='La paradoja de partida', pill='E6 · P856', body=[
            'Casi todos los antipsicóticos son antimaníacos, pero solo algunos son antidepresivos en el TB, pese a que manía y depresión tienen valencias opuestas. '
            'El modelo lo explica por la vía serotoninérgica, no por la dopaminérgica.']),
         dict(title='Relación con la hipótesis dopaminérgica', pill='I', body=[
            'Complementa la p. %d: el bloqueo D2 explicaría el efecto antimaníaco, y el antagonismo 5-HT7 en el tálamo, el antidepresivo. '
            'Es una conjetura que une ambas líneas, no un resultado.' % pg_new('dopamine')]),
         dict(title='Límites', pill='I', body=[
            'Es la síntesis de un autor, sin revisión sistemática. El propio texto reconoce que no hay consenso sobre un mecanismo común del litio y los '
            'antiepilépticos. El autor declara honorarios de varias farmacéuticas, ajenos al trabajo.'])],
        'kato22')


kato22.nofix = True

PLACE = [('13', 136, kato22)]
