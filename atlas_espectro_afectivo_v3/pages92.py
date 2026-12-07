"""Atlas v4.0 · lote 70 · tres láminas: genómica de la frontera TB–esquizofrenia (P852, cap. 10), revisión de cronoterapia de la
ISBD (P853, cap. 11) y dos revisiones del litio de 2022 (P854, P855, cap. 14).

Ficha común de pages48. El estado lo asigna el atlas (I). No prescriptivo."""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== PGC 2018
def pgc18(n, part):
    _sync()
    return _lamina(
        n, part, 'Bipolar y esquizofrenia: lo compartido y lo propio (PGC, 2018)', 'GENÉTICA · FRONTERA',
        'E4 · P852 (asociación genómica, 53.555 casos y 54.065 controles, 2018) | I · estado asignado por el atlas | relación con pp. %d y %d'
        % (pg_old(106), pg_new('bp2debate')),
        'El análisis conjunto halló 114 loci compartidos y, por primera vez, loci que separan ambos trastornos; la carga genética de la psicosis cruza la frontera.',
        'Ficha del estudio (P852, 2018)',
        [('Diseño', 'Grupo de trabajo del Psychiatric Genomics Consortium: 20.129 casos de TB y 33.426 de esquizofrenia frente a 54.065 controles, más una '
                    'comparación directa entre casos (15.270 con TB y 23.585 con esquizofrenia).'),
         ('Lo compartido', '114 loci de significación genómica para ambos trastornos en conjunto, 32 de ellos nuevos, que señalan vías sinápticas y neuronales.'),
         ('Lo propio', 'Cuatro regiones genómicas distinguen ambos trastornos; en la comparación entre casos, dos loci alcanzaron significación (DARS2 y CSE1L).'),
         ('Subfenotipos', '28 en total: 24 en el TB, recogidos en unos 13.000 casos (comorbilidad, ciclación rápida, psicosis, edad de inicio, ingresos), '
                          'y cuatro dimensiones sintomáticas en la esquizofrenia.'),
         ('Estado', 'Apoyada para el solapamiento; preliminar para la distinción, que descansa en pocos loci (I).', ESTADO['Parcial'])],
        'Puntuaciones poligénicas y subfenotipos (P852)',
        [('Puntuación', 524), ('Asociación', 676), ('Estado', 1050)],
        [['Esquizofrenia',
          'Más alta en el TB con síntomas psicóticos que sin ellos (t = 6,45); se mantuvo al restringir al TB I (3.763 con psicosis, 2.629 sin ella).',
          'Apoyada'],
         ['Esquizofrenia',
          'Inicio más precoz del TB; no superó la corrección por comparaciones múltiples.',
          'Sin probar'],
         ['Trastorno bipolar',
          'Síntomas psicóticos en el TB y síntomas maníacos en la esquizofrenia.',
          'Apoyada'],
         ['TB y esquizofrenia',
          'Psicosis en el TB (t = 7,17) y síntomas negativos en la esquizofrenia; tendencia, no significativa tras corrección, a más ingresos en el TB.',
          'Apoyada'],
         ['Heredabilidad por SNP',
          'Solo en dos subfenotipos del TB: psicosis (0,15) e intento de suicidio (0,25); solo la psicosis se correlacionó con la esquizofrenia (rg = 0,34).',
          'Apoyada']],
        [dict(title='Qué añade', pill='E4 · P852 | I', body=[
            'La psicosis del TB comparte carga poligénica con la esquizofrenia, también dentro del TB I. Es un argumento genético para leer la psicosis como '
            'una dimensión que atraviesa ambos diagnósticos (I).']),
         dict(title='Y el debate del bipolar II', pill='I', body=[
            'El estudio no compara el TB I con el TB II. Su apoyo a una dimensión psicótica es compatible con la lectura dimensional de la p. %d, '
            'pero no la decide.' % pg_new('bp2debate')]),
         dict(title='Límites', pill='E4 · P852 | I', body=[
            'Seis asociaciones superaron la corrección entre 112 pruebas. Los autores ven en las puntuaciones una herramienta futura para orientar el tratamiento, '
            'no una prueba clínica actual.'])],
        'pgc18')


# ================================================================== cronoterapia ISBD 2019
def chronoisbd(n, part):
    _sync()
    return _lamina(
        n, part, 'Cronoterapia: revisión y recomendaciones de la ISBD (2019)', 'EVIDENCIA · CRONOTERAPIA',
        'E2 · P853 (revisión sistemática del grupo de trabajo de la ISBD, 2019) | I · estado asignado por el atlas | relación con p. %d'
        % pg_new('chrono'),
        'El grupo de cronoterapia y cronobiología de la ISBD revisó seis tratamientos: la evidencia varía en tamaño, calidad y protocolos, y todos se usan como complemento.',
        'Ficha de la revisión (P853, 2019)',
        [('Alcance', 'Luz brillante, terapia de oscuridad, privación de sueño, agonistas melatoninérgicos, terapia interpersonal y de ritmos sociales (IPSRT) '
                     'y TCC del insomnio adaptada al TB (TCCI-TB).'),
         ('Método', 'Revisión sistemática según PRISMA y recomendaciones prácticas derivadas de la síntesis de la evidencia.'),
         ('Conclusión', 'La literatura sobre su uso complementario es variable: bases de distinto tamaño y calidad, con protocolos no estandarizados.'),
         ('Seguridad', 'En conjunto, las cronoterapias fueron seguras y bien toleradas.'),
         ('Estado', 'Complemento con evidencia desigual según la técnica.', ESTADO['Parcial'])],
        'Evidencia por técnica (P853)',
        [('Técnica', 524), ('Lo que recoge la revisión', 676), ('Estado', 1050)],
        [['Luz brillante',
          'Eficacia antidepresiva aguda en varios estudios abiertos, tres ensayos aleatorizados y uno seudoaleatorizado.',
          'Apoyada'],
         ['Privación de sueño',
          'Respuesta antidepresiva rápida del 43,9 % en ocho series de casos, del 59,3 % en 11 estudios no controlados y del 59,4 % en un ensayo aleatorizado.',
          'Parcial'],
         ['Terapia de oscuridad',
          'Efecto antimaníaco rápido, como complemento, en un ensayo aleatorizado y un estudio controlado.',
          'Parcial'],
         ['Melatoninérgicos',
          'Datos muy limitados de efecto antidepresivo, pruebas contradictorias de efecto antimaníaco y de mantenimiento; mejor sueño en dos series.',
          'Sin probar'],
         ['IPSRT',
          'En monoterapia para la depresión TB II, respuesta del 41 % y del 67 % en dos estudios abiertos y del 67,4 % en un ensayo; reduce recaídas en dos ensayos.',
          'Apoyada'],
         ['TCCI-TB',
          'En eutímicos con insomnio, un ensayo retrasó la recaída maníaca y mejoró el sueño.',
          'Parcial']],
        [dict(title='Relación con la lámina previa', pill='I', body=[
            'La p. %d describe cómo se combinan privación de sueño, avance de fase y luz; esta revisión evalúa cada técnica por separado y con protocolos '
            'heterogéneos.' % pg_new('chrono')]),
         dict(title='Seguridad y viraje', pill='E2 · P853 | I', body=[
            'La revisión las considera seguras y bien toleradas en conjunto. El riesgo de viraje, central en el TB, debe leerse en cada ensayo y no en este '
            'resumen (I).']),
         dict(title='Dónde hay más ensayos', pill='I', body=[
            'La IPSRT y la luz brillante reúnen más ensayos; la terapia de oscuridad y la TCCI-TB dependen de un ensayo cada una, y los melatoninérgicos '
            'siguen sin demostrar eficacia anímica.'])],
        'chronoisbd')


# ================================================================== litio 2022
def lithrev22(n, part):
    _sync()
    return _lamina(
        n, part, 'Litio: revisión de los ensayos y opinión de expertos (2022)', 'LITIO · EVIDENCIA',
        'E · P854 (revisión sistemática de ensayos y metaanálisis, 2022) | H · P855 (revisión exploratoria y opinión de expertos, 2022) | I · estado del atlas '
        '| relación con pp. %d–%d' % (pg_new('lithtime'), pg_new('lithfile')),
        'Fountoulakis, Tohen y Zarate separan la evidencia del litio por fase y faceta clínica; Sampogna y colaboradores explican su declive y cómo devolverlo a la práctica.',
        'Revisión sistemática (P854, 2022)',
        [('Método', 'PRISMA en MEDLINE hasta el 1 de agosto de 2020: ensayos aleatorizados, análisis post hoc, metaanálisis y revisiones en adultos, '
                    'en monoterapia o combinación.'),
         ('Volumen', '64 trabajos en manía aguda, 78 en depresión bipolar aguda, 73 en mantenimiento y 93 sobre otros problemas clínicos.'),
         ('Conclusión', 'El litio es útil frente a un amplio espectro de problemas del TB, con una eficacia comparable a la de fármacos más recientes.'),
         ('Estado', 'Apoyada en la manía y en la prevención maníaca; incierta en la prevención depresiva y en la depresión aguda en monoterapia.', ESTADO['Parcial'])],
        'Eficacia por fase y faceta (P854)',
        [('Fase o faceta', 524), ('Conclusión de la revisión', 676), ('Estado', 1050)],
        [['Manía aguda', 'Eficaz, también con síntomas psicóticos concomitantes.', 'Apoyada'],
         ['Depresión aguda', 'Eficaz solo en combinación con fármacos concretos.', 'Parcial'],
         ['Mantenimiento', 'En monoterapia, eficaz sobre todo para prevenir la manía; la prevención depresiva no está clara. Las combinaciones aumentan su valor.', 'Parcial'],
         ['Ciclación rápida', 'Igual de eficaz en cicladores rápidos y no rápidos.', 'Apoyada'],
         ['Otras facetas', 'Eficaz con síntomas obsesivo-compulsivos, abuso de alcohol y sustancias, déficit neurocognitivo, ideación suicida y fatiga.', 'Parcial']],
        [dict(title='Opinión de expertos', pill='H · P855', body=[
            'Considera el litio el patrón de referencia en el mantenimiento del TB y de la depresión unipolar recurrente, y eficaz también en la impulsividad, '
            'la agresividad y la prevención de la conducta suicida.']),
         dict(title='Un «fármaco olvidado»', pill='H · P855', body=[
            'Su uso ha caído en los últimos 20–30 años, entre otras razones por falta de formación en el manejo de sus efectos adversos. Proponen, por ejemplo, '
            'formulaciones de liberación prolongada para mejorar la tolerancia.']),
         dict(title='Dónde discrepan', pill='I', body=[
            'La revisión deja abierta la prevención depresiva que la opinión de expertos da por supuesta al hablar de profilaxis de todos los episodios. '
            'El termómetro de la p. %d ordena esa diferencia.' % pg_new('thermoguide')])],
        'lithrev22')


for _f in (pgc18, chronoisbd, lithrev22):
    _f.nofix = True

PLACE = [('10', 106, pgc18), ('11', 'chrono', chronoisbd), ('14', 'lidose', lithrev22)]
