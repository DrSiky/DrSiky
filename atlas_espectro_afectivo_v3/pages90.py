"""Atlas v4.0 · lote 68 · capítulo 2: el debate del bipolar II (P846–P848) y los criterios CRDC-BP (P849).

Dos láminas con la ficha común (pages48). El estado de cada elemento lo asigna el atlas (I). P846 se cita por su título; su
argumento se toma de la carta de 2022 (P847), que lo presenta como la posición sostenida por el grupo. No prescriptivo."""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== debate del bipolar II
def bp2debate(n, part):
    _sync()
    return _lamina(
        n, part, 'Bipolar II: dos síndromes o un continuo (2019–2022)', 'NOSOLOGÍA · DEBATE',
        'E · P848 (clínica especializada, 1.377 pacientes, 2022) | H · P846 (2019) y P847 (2022) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(11), pg_old(12)),
        'Tondo y Baldessarini leen las diferencias entre el TB I y el TB II como prueba de dos síndromes; Malhi responde que son el resultado circular de separar por gravedad.',
        'Las dos posiciones',
        [('Dos síndromes (P848, 2022)', 'El TB II no es un TB I leve: depresiones más largas y predominantes, ansiedad alta y riesgo suicida elevado, con mejor nivel '
                                        'socioeconómico y funcional. Los autores piden tratamientos individualizados para cada subtipo.'),
         ('Un continuo (P846, 2019; P847, 2022)', 'Salvo la psicosis, ningún síntoma maníaco es exclusivo de un subtipo, y la hospitalización es solo un indicador '
                                                   'de gravedad. El TB II sería la parte leve de un único trastorno dimensional; P846 lo resume en su título: es un mito.'),
         ('Argumento de circularidad', 'Si los grupos se forman por la gravedad de la manía, que difieran en gravedad es esperable y no prueba que sean entidades '
                                       'distintas (P847).'),
         ('Propuesta dimensional', 'Bajar el umbral de duración a 2 días y anotar los días de síntomas maníacos, en lugar de cortar en 4 y en 7 (P847).'),
         ('Estado', 'Sin resolver. P847 afirma que más de cuatro décadas de investigación no han dado pruebas inequívocas para dividir el trastorno; P848 sostiene lo contrario.',
          ESTADO['Sin probar'])],
        'Lo que distinguió al TB II del TB I (P848, n = 1.377)',
        [('Dominio', 524), ('Hallazgo en el TB II frente al TB I', 676), ('Según P847', 1050)],
        [['Descriptores',
          'Más antecedentes familiares afectivos; inicio, diagnóstico y primer tratamiento más tardíos; más estudios, empleo, nivel socioeconómico, pareja e hijos; menos obesidad.',
          'Gravedad'],
         ['Curso',
          'Más depresión inicial y menos (hipo)manía o psicosis; episodios más largos y más tiempo deprimido; polaridad predominante depresiva y patrón DMI; menos ingresos.',
          'Polaridad'],
         ['Morbilidad',
          'Más diagnósticos médicos; menos drogas y tabaco; menos viraje con antidepresivos y menos estacionalidad; conducta suicida menos violenta.',
          'Gravedad'],
         ['Síntomas (HDRS-21)',
          'Más tristeza, culpa, ideación suicida, insomnio, ansiedad, agitación, síntomas digestivos, hipocondría y pérdida de peso; menos enlentecimiento, despersonalización o paranoia.',
          'Gravedad'],
         ['Tratamiento',
          'Menos litio y antipsicóticos; más antidepresivos y benzodiacepinas.',
          'Polaridad']],
        [dict(title='Lo que comparten', pill='E · P848 | H · P847', body=[
            'Ninguna posición resta carga al TB II: P848 subraya su morbilidad prolongada y su riesgo suicida, y P847 remite a guías que tratan todas las formas del trastorno.']),
         dict(title='La objeción de diseño', pill='H · P847 | I', body=[
            'Si psicosis y hospitalización ya asignan al TB I, las diferencias en psicosis, ingresos y gravedad están garantizadas por el diseño. Probar dos síndromes exigiría '
            'validadores ajenos a los criterios: genética, biología o respuesta al tratamiento (I).']),
         dict(title='No equivale a leve', pill='E · P848 | H · P847', body=[
            'El TB II no es un TB I leve: P848 subraya su morbilidad prolongada y su riesgo suicida, y P847 remite a '
            'guías que tratan todas las formas del trastorno, se use una categoría o una dimensión.'])],
        'bp2debate')


# ================================================================== CRDC-BP
def crdcbp(n, part):
    _sync()
    return _lamina(
        n, part, 'CRDC-BP (2022): criterios de investigación frente al DSM', 'NOSOLOGÍA · CRITERIOS',
        'H · P849 (revisión narrativa y consenso, 2022) | H · propuesta para investigación | I · estado asignado por el atlas | relación con pp. %d y %d'
        % (pg_old(11), pg_old(12)),
        'Ghaemi, Angst, Vieta y otros proponen criterios basados solo en datos de investigación, a partir del grupo diagnóstico de la ISBD, como alternativa al DSM.',
        'Ficha de la propuesta (P849, 2022)',
        [('Tipo', 'Criterios diagnósticos de investigación (H), en la tradición de los RDC de los años setenta (P849), construidos sobre el informe diagnóstico de la ISBD (P264).'),
         ('Fundamento', 'Desde el DSM-IV, según los autores, las definiciones responden a fines pragmáticos; los CRDC se apoyan solo en validadores de síntomas, curso, '
                        'historia familiar, respuesta al tratamiento y biología.'),
         ('Cambios mayores', 'Criterios de depresión mixta, definiciones de los temperamentos afectivos y un criterio de duración del episodio más largo, porque un '
                             'episodio largo daría más validez al diagnóstico.'),
         ('Cambio menor', '«Enfermedad» en lugar de «trastorno», para indicar que la bipolaridad es una enfermedad mayoritariamente genética.'),
         ('Estado', 'Propuesta para investigación; los autores dan por preliminares los puntos de corte de duración.', ESTADO['Propuesta'])],
        'Qué cambia respecto del DSM-5 (P849)',
        [('Elemento', 524), ('Propuesta CRDC-BP', 676), ('Estado', 1050)],
        [['Duración de la hipomanía',
          'Dos días en lugar de cuatro: consideran arbitrario el umbral de cuatro días y citan datos de Benazzi a favor de dos.',
          'Propuesta'],
         ['Hipomanía frente a manía',
          'La hipomanía conserva el control cognitivo sobre la emoción («poder comportarse de otro modo»); la manía lo pierde. Sustituye a la gravedad y al deterioro como frontera.',
          'Propuesta'],
         ['Manía mixta',
          'Definición más amplia, con síntomas disfóricos e irritables, apoyada en análisis factoriales como el de 2.179 pacientes de ensayos (Swann 2013).',
          'Parcial'],
         ['Depresión mixta',
          'Tres tipos: I de Koukopoulos (tensión interna, agitación, reactividad e ira), II de Angst (tres o más síntomas maníacos sin duración mínima) y III, la del DSM-5.',
          'Propuesta'],
         ['Especificador mixto DSM-5',
          'Lo reinterpretan como hipomanía mixta, porque exige euforia, que no coexiste con el ánimo deprimido.',
          'Propuesta'],
         ['Temperamentos',
          'Hipertímico, ciclotímico y distímico, cada uno con sus validadores; el ciclotímico respondería a dosis bajas de anticonvulsivantes.',
          'Propuesta']],
        [dict(title='Tres formas de enfermedad bipolar', pill='H · P849', body=[
            'Tipo I: al menos una manía pura o mixta. Tipo II: al menos una hipomanía, con episodios depresivos obligados. Manía unipolar: manía sin ningún episodio '
            'depresivo en la vida, como categoría propia.']),
         dict(title='Relación con el espectro', pill='H · P849 | I', body=[
            'La depresión del espectro bipolar de Ghaemi (p. %d) entra con validadores propios: alta recurrencia, ciclación previa, historia familiar bipolar y viraje '
            'frecuente con antidepresivos.' % pg_old(11)]),
         dict(title='Lectura y límites', pill='I', body=[
            'Es una revisión narrativa de consenso, y sus autores admiten interpretaciones distintas. Hasta que se validen, los CRDC sirven para investigar y para afinar '
            'la entrevista, no para codificar.'])],
        'crdcbp')


for _f in (bp2debate, crdcbp):
    _f.nofix = True

PLACE = [('2', 'tempclin', bp2debate), ('2', 'bp2debate', crdcbp)]
