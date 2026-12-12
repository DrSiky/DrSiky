"""Atlas v4.48 · psicopatología de la manía, lote 9: correlatos de la manía (P1029–P1036).

Siete láminas con la ficha común (pages48):
1. Pensamiento divergente y TB, metaanálisis (P1031, 2023), cap. 2, tras la creatividad de 2005 a 2014.
2. ¿Es la manía la hipertensión del ánimo? (P1033, 2017), cap. 3, tras la primacía de la manía.
3. Ruido neural y recompensa: dos modelos (P1036, 1987; P1035, 2022), cap. 3, tras activación conductual y recompensa.
4. Manía en las demencias (P1032, 2023), cap. 5, tras el Kleine-Levin.
5. La impulsividad de la manía en tres tareas (P1030, 2009), cap. 6, tras la cognición en la manía.
6. Manía irritable frente a eufórica: GWAS (P1029, 2013), cap. 10, tras el PGC de 2018.
7. Neuroanatomía funcional de la manía (P1034, 2022), cap. 10, tras ventrículos y surcos.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages110 import _note
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Forthmann et al. 2023
def creat23(n, part):
    _sync()
    it = _lamina(
        n, part, 'Pensamiento divergente y TB: metaanálisis (2023)', 'CREATIVIDAD · COGNICIÓN',
        'E · P1031 (metaanálisis de 13 estudios, 42 tamaños del efecto y 1.857 participantes, 2023); E · P1374 (transversal, 2022); '
        'H · P1373 (2016) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('creatfk'), pg_new('lithcreat')),
        'El potencial creativo apenas se asoció al TB (d = 0,11); la asociación se invirtió en la depresión y fue mayor, pero '
        'incierta, en la manía.',
        'Diseño y resultados (P1031)',
        [('Diseño', '4.670 registros cribados; 13 estudios con pruebas de pensamiento divergente (Torrance en 5, usos alternativos '
                    'de Guilford en 7), correlacionales (k = 19, casi todos subclínicos) o de diferencias de medias (k = 23).'),
         ('Global', 'd = 0,11 (IC 95 %: 0,00 a 0,21; p = 0,045), con 30 de 42 efectos positivos y heterogeneidad notable '
                    '(I² = 67 %); el embudo, el trim-and-fill y la prueba de Egger no mostraron sesgo de publicación.'),
         ('Por diseño', 'Correlacionales, d = 0,18 (0,08 a 0,27); diferencias de medias, d = 0,05 (−0,13 a 0,22; p = 0,60). Con '
                        'la escala de personalidad hipomaníaca, d = 0,21 (p = 0,029).'),
         ('Por estado', 'Depresión, d = −0,51 (p < 0,001); eutimia, 0,14; subclínico, 0,17; manía, 0,25 (p = 0,097). Los cuatro '
                        'efectos de la depresión y los cuatro de la manía proceden de un solo estudio.'),
         ('Rasgos (P1374)', 'En 316 adultos (2022), la personalidad hipomaníaca, el temperamento ciclotímico y la esquizotipia '
                            'positiva separaron de los no creativos a creativos sanos y bipolares; solo los primeros tuvieron mejor '
                            'cognición.'),
         ('Estado', 'Parcial. Asociación pequeña y heterogénea; el diseño, la muestra y la prueba se confunden entre sí, y los '
                    'efectos por estado descansan en un único estudio (E2).', ESTADO['Parcial'])],
        'Tamaño del efecto por subgrupo (P1031)',
        [('Subgrupo', 524), ('d', 800), ('p', 920), ('k', 1040)],
        [['Global', '0,11', '0,045', '42'],
         ['Estudios correlacionales', '0,18', '< 0,001', '19'],
         ['Diferencias de medias', '0,05', '0,602', '23'],
         ['Depresión', '−0,51', '< 0,001', '4'],
         ['Subclínico', '0,17', '0,001', '—'],
         ['Manía', '0,25', '0,097', '4']],
        [dict(title='Depresión', pill='E · P1031', body=[
            'El único estudio con pacientes deprimidos dio un efecto negativo y grande (d = −0,51); su contraste con los demás '
            'estados siguió siendo significativo tras la corrección de Holm.']),
         dict(title='Robustez', pill='E · P1031', body=[
            'Sin los tres estudios más influyentes, el efecto global subió a d = 0,16. La única muestra turca dio un efecto '
            'negativo (d = −0,97).']),
         dict(title='U invertida', pill='H · P1373 · E · P1374', body=[
            'Greenwood propone que la creatividad crece con la carga de rasgos del espectro hasta un umbral y cae con la '
            'enfermedad. En 2022, apertura, personalidad hipomaníaca, pensamiento divergente y razonamiento explicaron el 34 %% '
            'del logro creativo, con o sin TB. Los registros de las pp. %d y %d miden profesión y logros, no potencial.'
            % (pg_new('creatwriters'), pg_new('creatfk'))])],
        'creat23')
    _extra(it, 405, 'Tamaño del efecto (d) por puntuación, dominio y escala (P1031)',
           [('Fluidez', 0.09, '0,09'), ('Originalidad', 0.05, '0,05'), ('Puntuación total', 0.18, '0,18'),
            ('Dominio verbal', 0.14, '0,14'), ('Dominio mixto', 0.22, '0,22'), ('Escala hipomaníaca (HPS)', 0.21, '0,21')],
           0.3, 330, RED,
           'Flexibilidad (−0,05) y dominio figural (−0,12) quedaron por debajo de cero; el tipo de puntuación no moderó el efecto.',
           'creat23', pitch=14.5)
    return it


# ================================================================== Rihmer, Gonda y Döme 2017
def htamood(n, part):
    _sync()
    it = _lamina(
        n, part, '¿Es la manía la hipertensión del ánimo? (2017)', 'HIPÓTESIS · COMORBILIDAD',
        'H · P1033 (revisión narrativa y propuesta de hipótesis, 2017) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('primacy'), pg_new('dopamine')),
        'Según esta hipótesis, la (hipo)manía y la hipertensión esencial compartirían genética, hiperactividad catecolaminérgica, '
        'temperamento, desencadenantes y tratamientos.',
        'Argumentos (P1033)',
        [('Planteamiento', 'Revisión narrativa, dedicada a Koukopoulos, que contrasta la (hipo)manía con la hipertensión esencial '
                           'según los validadores externos de Robins y Guze, Akiskal y Kendell; no aporta datos propios.'),
         ('Biología', 'Base genética común en el WTCCC, hiperactividad central de noradrenalina y dopamina, y lesiones de sustancia '
                      'blanca cuya carga se relaciona más con los episodios maníacos.'),
         ('Temperamento', 'El ciclotímico se asocia a hipertensión y predice complicaciones cardiovasculares; el hipomaníaco elevó '
                          'la mortalidad cardiovascular (RR 1,90; IC 95 %: 1,05 a 3,44) en más de 9.000 varones.'),
         ('Fármacos', 'IRSN y tricíclicos provocan más viraje y más hipertensión que los ISRS; clonidina, propranolol, antagonistas '
                      'del calcio y reserpina bajan la presión y tienen datos antimaníacos.'),
         ('Estado', 'Propuesta. Hipótesis por analogía, construida con estudios heterogéneos y sin contraste empírico propio; las '
                    'diferencias de edad de inicio y de curso la limitan (E6).', ESTADO['Propuesta'])],
        'Semejanzas y diferencias (P1033)',
        [('Dimensión', 524), ('Manía', 800), ('Hipertensión', 920), ('¿Igual?', 1040)],
        [['Catecolaminas centrales', 'Aumentadas', 'Aumentadas', 'Sí'],
         ['Privación de sueño y estrés', 'Desencadenan', 'Desencadenan', 'Sí'],
         ['Edad de inicio', 'Temprana', 'Tardía', 'No'],
         ['Curso', 'Episódico', 'Crónico', 'No'],
         ['Pico estacional', 'Verano', 'Invierno', 'No'],
         ['Colinomiméticos', 'Antimaníacos', 'Hipertensores', 'No']],
        [dict(title='Comorbilidad', pill='E · P1033', body=[
            'La hipertensión es más frecuente en el TB que en la depresión unipolar, y la hipertensión previa aumenta el riesgo de '
            'TB incidente, no el de depresión recurrente.']),
         dict(title='Excepciones', pill='H · P1033', body=[
            'La levodopa induce manía pero baja la presión, y la mirtazapina también la baja: figuran entre las diferencias que '
            'reconocen los autores.']),
         dict(title='Lectura', pill='I', body=[
            'El vínculo sería con la (hipo)manía en sí, no con todo el TB; encaja con la primacía de la manía de Koukopoulos '
            '(p. %d), pero nadie lo ha contrastado.' % pg_new('primacy')])],
        'htamood')
    _note(it, 380, 'Desencadenantes y comorbilidades compartidos (P1033)', [
        'Estimulantes, atomoxetina y yohimbina pueden provocar a la vez hipomanía y subidas de presión; con el bupropión ambas son '
        'raras. El candesartán tuvo efecto en un modelo animal de manía; con el captopril, en cambio, se han descrito manías.',
        'Entre las comorbilidades comunes, los autores enumeran el ictus, el pánico, el tabaco, la diabetes de tipo 2, el alcohol, '
        'la apnea del sueño y el síndrome metabólico.'],
        'htamood')
    return it


# ================================================================== Hoffman 1987; Phillips y Narendran 2022
def hopfield(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ruido neural y recompensa: dos modelos de la manía', 'MODELOS · RECOMPENSA',
        'H · P1036 (simulación de redes, 1987), P1035 (comentario, 2022) | I · el estado lo asigna el atlas | relación con pp. %d '
        'y %d' % (pg_new('reward'), pg_new('dopamine')),
        'Una red simulada con ruido salta de un recuerdo a otro como el habla maníaca; hoy se propone que la dopamina del circuito '
        'de recompensa empuja a decidir por impulso.',
        'Dos modelos (P1036, P1035)',
        [('Hoffman, 1987', 'Redes de Hopfield de memoria asociativa, en las que cada recuerdo es un mínimo de energía. Sobrecargar '
                           'la memoria crea asociaciones laxas y «estados parásitos»; añadir ruido, saltos entre recuerdos.'),
         ('Simulaciones', 'Con 3 a 13 recuerdos y 220 ejecuciones, los aciertos cayeron por encima de 8. La manía se modeló con 5 a '
                          '7 recuerdos y temperatura alta: la red no se estabilizaba en 15 ciclos.'),
         ('Phillips, 2022', 'La manía se caracteriza por sensibilidad a la recompensa, sobrevaloración de metas y decisiones '
                            'impulsivas; la red prefrontal-estriado ventral responde más a la expectativa de recompensa en el TB.'),
         ('Dopamina', 'La anfetamina induce manía; en 7 eutímicos sin medicación elevó más los síntomas que en sanos (Anand, 2000), '
                      'y los síntomas maníacos se asocian a más síntesis de dopamina (Jauhar, 2017).'),
         ('Estado', 'Sin probar. El modelo de 1987 es una simulación sin datos clínicos y el de 2022 una hipótesis: no hay estudios '
                    'PET de D2/3 en la prefrontal ni el estriado ventral en el TB (E6–E7).', ESTADO['Sin probar'])],
        'Los dos modelos, lado a lado (P1036, P1035)',
        [('Aspecto', 524), ('Red con ruido (1987)', 650), ('Recompensa y dopamina (2022)', 890)],
        [['Nivel', 'Simulación de redes neuronales', 'Circuito y neurotransmisor'],
         ['Mecanismo', 'Ruido que impide fijar un recuerdo', 'Más dopamina liberada y más receptores D2/3'],
         ['Expresión', 'Saltos de un plan de discurso a otro', 'Búsqueda de recompensa y decisión impulsiva'],
         ['Frontera', 'La sobrecarga da el patrón esquizofreniforme', 'Más D2/3 estriatales en el TB psicótico'],
         ['Datos clínicos', 'Ninguno', 'Indirectos, de PET y fMRI']],
        [dict(title='Estados parásitos', pill='H · P1036', body=[
            'Bajo sobrecarga, del 25 al 30 % de los fallos fueron asociaciones laxas y el resto estados parásitos, que Hoffman '
            'compara con delirios, alucinaciones y bloqueo del pensamiento. El ruido no los producía.']),
         dict(title='Prueba propuesta', pill='H · P1035', body=[
            'Combinar PET de liberación de dopamina y de D2/3 con fMRI de la red de recompensa; el modelo computacional de Mason '
            '(2017) añade que las expectativas maníacas frustradas llevan a la depresión.']),
         dict(title='Lectura', pill='I', body=[
            'Ambos separan la manía de la esquizofrenia por el tipo de fallo y no por su gravedad. La activación conductual está en '
            'la p. %d; la impulsividad medida en tareas, en la p. %d.' % (pg_new('reward'), pg_new('impman09'))])],
        'hopfield')
    _note(it, 380, 'La dicotomía de Kraepelin en una red (P1036)', [
        'Hoffman concluye que los dos modos de fallo, la sobrecarga de memoria y el ruido, reproducen la separación kraepeliniana '
        'entre demencia precoz y locura maníaco-depresiva: uno deforma el contenido y el otro desestabiliza el curso del pensamiento.',
        'El ruido de la red equivale a la temperatura de la función de activación: a mayor temperatura, la red abandona antes cada '
        'recuerdo y deambula entre ellos.'],
        'hopfield')
    return it


# ================================================================== Elefante et al. 2023
def demman(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía en las demencias: revisión sistemática (2023)', 'DIFERENCIAL · DEMENCIA',
        'E · P1032 (revisión sistemática de 60 estudios en Alzheimer, demencia vascular y frontotemporal, 2023) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_old(49), pg_new('kls13')),
        'La manía tardía puede anunciar una demencia frontotemporal o surgir de lesiones vasculares; en el Alzheimer aparece sobre '
        'todo como desinhibición en fases avanzadas.',
        'Diseño y resultados (P1032)',
        [('Método', 'PRISMA en PubMed, Scopus y Web of Science hasta febrero de 2022: 60 estudios, 15 de Alzheimer (5 de manía por '
                    'anticolinesterásicos), 12 de demencia vascular, 28 de frontotemporal y 5 de litio.'),
         ('Alzheimer', 'La euforia y la desinhibición del NPI definen el síndrome maniforme. Con MMSE de 12,7 a 13,3, euforia del 5 '
                       'al 26 % y desinhibición del 20 al 34 %; con 18 a 23, del 4,5 al 7 % y del 10 al 13 %.'),
         ('Vascular', '12 casos, casi todos con la primera manía a los 50 años o más; 2 de 4 infartos corticales eran izquierdos; '
                      'rasgos mixtos en 4 y psicosis en 3; ninguno con antecedentes familiares de TB.'),
         ('Frontotemporal', 'Hasta el 50 % de la variante conductual recibe antes un diagnóstico psiquiátrico, sobre todo TB, con '
                            '5 o 6 años de retraso; en torno al 10 % cumple criterios de TB.'),
         ('Estado', 'Parcial. Revisión sistemática sin metaanálisis, basada sobre todo en casos y series; la prevalencia comparada '
                    'procede de un único sistema sanitario (E2).', ESTADO['Parcial'])],
        'Cómo aparece la manía en cada demencia (P1032)',
        [('Demencia', 524), ('Forma de presentación', 690)],
        [['Frontotemporal', 'TB juvenil o tardío años antes, o primera manía al inicio de la demencia, con rasgos atípicos: '
                            'desorganización y conducta pueril o desinhibida.'],
         ['Frontotemporal genética', 'C9orf72 en 3 de 15 casos con manía previa y GRN en 2.'],
         ['Vascular', 'Inicio tardío; en las formas subcorticales y en el CADASIL, con poco o ningún deterioro.'],
         ['Alzheimer', 'Síntomas maniformes en las fases avanzadas, más que episodios completos.'],
         ['Alzheimer tratado', 'Seis casos de manía con rivastigmina, galantamina o donepezilo, en días o semanas; tres con TB I '
                               'previo.']],
        [dict(title='Frontotemporal', pill='E · P1032', body=[
            'Entre los casos, 7 tenían TB juvenil, 5 un TB tardío de 10 a 20 años antes de la demencia y 10 la primera manía al '
            'inicio de esta; la levodopa desencadenó manía en la variante conductual con C9orf72.']),
         dict(title='Tratamiento', pill='E · P1032', body=[
            'Los estabilizadores y la TEC parecen más eficaces y los antipsicóticos conllevan riesgo; el litio en dosis bajas '
            'podría ser neuroprotector en el Alzheimer. Los anticolinesterásicos no se recomiendan en la frontotemporal.']),
         dict(title='Lectura', pill='I', body=[
            'Una primera manía a partir de los 50 años obliga a buscar una demencia o una lesión vascular, y los autores recomiendan '
            'neuroimagen. Las causas médicas generales, en la p. %d.' % pg_old(49)])],
        'demman')
    _extra(it, 405, 'Prevalencia de TB a dos años en cada demencia, % (P1032)',
           [('Frontotemporal', 5.67, '5,67'), ('Vascular', 3.36, '3,36'), ('Alzheimer', 1.33, '1,33')],
           6.0, 330, PURPLE,
           'Datos de un gran sistema sanitario citados por los autores; en ingresados con Alzheimer, la manía ronda el 3 %.',
           'demman', pitch=14.5)
    return it


# ================================================================== Strakowski et al. 2009
def impman09(n, part):
    _sync()
    it = _lamina(
        n, part, 'La impulsividad de la manía en tres tareas (2009)', 'COGNICIÓN · IMPULSIVIDAD',
        'E · P1030 (70 TB I maníacos o mixtos frente a 34 sanos, Cincinnati, 2009) | I · el estado lo asigna el atlas | relación con '
        'pp. %d y %d' % (pg_new('cogman'), pg_new('impulsud')),
        'En la manía fallaron la inhibición motora, la atención sostenida y la espera de la recompensa; ninguna medida se '
        'correlacionó con la gravedad maníaca ni depresiva.',
        'Diseño y resultados (P1030)',
        [('Muestra', '70 TB I en manía o estado mixto (YMRS ≥ 20; 20 mixtos y 76 % con psicosis), de 18 a 50 años, frente a 34 '
                     'sanos; YMRS media de 27 y MADRS de 12. Tratamiento naturalista: atípicos en el 70 %.'),
         ('Tareas', 'Stop-signal (frenar una respuesta en curso), recompensa demorada (esperar o no una recompensa mayor) y CPT '
                    'degradado (atención sostenida), más la escala de Barratt (BIS-11).'),
         ('Resultados', 'Inhibición más lenta (SSRT de 186 frente a 150 ms), más elecciones impulsivas en la tarea de recompensa '
                        '(45 frente a 34 %) y peor discriminación en el CPT (A′ de 0,82 frente a 0,88).'),
         ('Independencia', 'Ninguna medida se correlacionó con la YMRS ni con la MADRS; la tarea de recompensa no se correlacionó '
                           'con las otras, y la BIS-11 con ninguna tarea.'),
         ('Estado', 'Parcial. Transversal, con medicación naturalista; menos pacientes que sanos completaron la stop-signal (70 '
                    'frente a 88 %) y no hubo grupo eutímico (E4).', ESTADO['Parcial'])],
        'Medidas de impulsividad (P1030, tabla 2)',
        [('Medida', 524), ('TB I', 800), ('Sanos', 920), ('p', 1040)],
        [['SSRT, ms', '186', '150', '0,04'],
         ['Elección impulsiva, %', '45', '34', '0,04'],
         ['TR en la tarea de recompensa, ms', '1.434', '808', '0,003'],
         ['CPT, A′', '0,82', '0,88', '0,03'],
         ['CPT, B″', '0,48', '0,65', '0,04'],
         ['BIS-11, subescala motora', '26', '20', '≤ 0,0004']],
        [dict(title='Litio', pill='E · P1030', body=[
            'Los que tomaban litio tenían la inhibición más lenta: SSRT de 257 ms, frente a 172 sin litio y 150 en sanos '
            '(p = 0,0003), también tras ajustar por el número de fármacos.']),
         dict(title='Manía y estado mixto', pill='E · P1030', body=[
            'Los maníacos eligieron la respuesta impulsiva más que los mixtos (49 frente a 36 %); el abuso de alcohol o cannabis y '
            'el TDAH no modificaron ninguna tarea.']),
         dict(title='Lectura', pill='I', body=[
            'Elegir la recompensa inmediata no se explicó por lentitud ni inatención; los autores lo atribuyen a cómo se valora la '
            'recompensa frente a la demora (p. %d).' % pg_new('hopfield')])],
        'impman09')
    _extra(it, 405, 'Escala de Barratt (BIS-11): puntuación por subescala (P1030)',
           [('Atencional, TB I', 18.0, '18'), ('Atencional, sanos', 13.0, '13'), ('Motora, TB I', 26.0, '26'),
            ('Motora, sanos', 20.0, '20'), ('No planificada, TB I', 25.0, '25'), ('No planificada, sanos', 21.0, '21')],
           30.0, 330, TEAL,
           'Las tres subescalas, mayores en la manía (p ≤ 0,0004); ninguna se correlacionó con las tareas de laboratorio.',
           'impman09', pitch=14.5)
    return it


# ================================================================== Greenwood, BiGS y Kelsoe 2013
def gwasirr(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía irritable frente a eufórica: un GWAS (2013)', 'GENÉTICA · FENOTIPO',
        'E · P1029 (117 maníacos irritables frente a 843 eufóricos y 1.033 controles, con réplica independiente, 2013) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('pgc18'), pg_new('sato02')),
        'La manía irritable fue heredable y estable entre episodios; su señal más fuerte, en 13q31, no apareció en la eufórica y la '
        'réplica independiente falló.',
        'Diseño y resultados (P1029)',
        [('Muestra', 'TB I de ascendencia europea de la NIMH Genetics Initiative (BiGS, plataforma GAIN), según su peor manía: 117 '
                     'irritables, 843 eufóricos y 1.033 controles. Réplica en TGEN: 121 y 1.026.'),
         ('Subtipo', 'En 569 familias, la heredabilidad de la manía irritable fue del 32,6 ± 4,8 %; la tenía el 14,3 % de 1.233 '
                     'afectados, y la polaridad coincidió entre episodios en más del 80 %.'),
         ('Hallazgo', 'Irritable frente a eufórica: rs17079247, en 13q31 entre SLITRK1 y SLITRK6, con p = 2,1 × 10⁻⁷ (OR 2,39) y '
                      '33 SNP con p < 10⁻⁴; la eufórica no difería de los controles.'),
         ('Réplica', 'TGEN no replicó (OR 1,3, en la misma dirección); en conjunto, p = 7,7 × 10⁻⁶ (OR 1,75). La señal procedía '
                     'sobre todo de los 73 irritables de familias.'),
         ('Estado', 'Parcial. Ninguna señal alcanzó la significación genómica (5 × 10⁻⁸) y la réplica falló; el subtipo deja grupos '
                    'pequeños, de 117 y 121 irritables (E4).', ESTADO['Parcial'])],
        'Señales de asociación en GAIN (P1029)',
        [('Locus o gen', 524), ('Contraste', 800), ('p', 920), ('OR', 1040)],
        [['13q31 (rs17079247)', 'Irr./euf.', '2,1 × 10⁻⁷', '2,39'],
         ['13q31 (rs17079247)', 'Irr./control', '4 × 10⁻⁷', '2,31'],
         ['13q31 (rs17079247)', 'Irr./resto', '7,3 × 10⁻⁸', '—'],
         ['GRIA3 (Xq25)', 'Irr./euf.', '1 × 10⁻⁵', '1,99'],
         ['GABRG1 (4p12)', 'Irr./control', '1,3 × 10⁻⁵', '3,45'],
         ['13q31, GAIN y TGEN', 'Irr./euf.', '7,7 × 10⁻⁶', '1,75']],
        [dict(title='Por qué buscarlo', pill='E · P1029', body=[
            'Los autores recuerdan que la manía eufórica responde mejor al litio y la irritable, peor al litio y mejor a los '
            'anticonvulsivos (Swann, 2002): ya sugería biologías distintas.']),
         dict(title='Genes del TB', pill='E · P1029', body=[
            'Las señales clásicas del TB (CACNA1C, ODZ4, NCAN) no se asociaron al subtipo; ANK3 y SYNE1 solo alcanzaron '
            'significación nominal. CNTN6 (3p26) dio p = 5,5 × 10⁻⁶ frente a controles.']),
         dict(title='Lectura', pill='I', body=[
            'La manía irritable podría ser un subtipo con base genética propia, como sugieren su heredabilidad y su estabilidad; '
            'con un único GWAS sin réplica, sigue siendo una hipótesis.'])],
        'gwasirr')
    _extra(it, 405, 'Comorbilidad en casos aislados frente a familiares, % (P1029, tabla 2)',
           [('Ciclación rápida, aislados', 63.9, '63,9'), ('Ciclación rápida, familias', 50.9, '50,9'),
            ('Psicosis, aislados', 72.1, '72,1'), ('Psicosis, familias', 61.8, '61,8'),
            ('TOC, aislados', 12.6, '12,6'), ('TOC, familias', 6.6, '6,6')],
           100.0, 330, NAVY,
           'Abuso de sustancias, 18,4 frente a 11,3 %; irritables y eufóricos no difirieron en ninguna comorbilidad.',
           'gwasirr', pitch=14.5)
    return it


# ================================================================== Cotovio y Oliveira-Maia 2022
def neuroman(n, part):
    _sync()
    it = _lamina(
        n, part, 'Neuroanatomía funcional de la manía (2022)', 'NEUROIMAGEN · LESIÓN',
        'E · P1034 (revisión no sistemática de neuroimagen funcional, lesiones y neuromodulación en la manía, 2022) | I · el estado '
        'lo asigna el atlas | relación con pp. %d y %d' % (pg_new('ventricles'), pg_new('hopfield')),
        'La manía combinaría una corteza prefrontal ventral derecha hipoactiva con hiperactividad límbica izquierda; las lesiones y '
        'la neuromodulación apuntan a la misma red.',
        'Modelo y pruebas (P1034)',
        [('Método', 'Revisión no sistemática (PubMed y Google Scholar, de diciembre de 2020 a abril de 2021) de 20 estudios '
                    'funcionales (fMRI, PET y SPECT) en episodios maníacos primarios, más lesiones y neuromodulación.'),
         ('Metaanálisis', 'Chen (2011, 8 estudios): giro frontal inferior (BA47) hipoactivo, con predominio derecho. Hajek (2013, '
                          '10 estudios de inhibición): menos activación frontal inferior derecha, también en la eutimia.'),
         ('Funcional', 'Amígdala izquierda hiperactiva ante estímulos emocionales y cíngulo anterior izquierdo hiperactivo, ambos '
                       'en proporción a la gravedad; pálido y caudado izquierdos hiperactivos.'),
         ('Lesiones', 'La manía secundaria se asocia sobre todo a lesiones derechas (tálamo, caudado, orbitofrontal, basotemporal); '
                      'sus redes convergen en la orbitofrontal (BA47) y el polo frontal (BA11) derechos.'),
         ('Estado', 'Parcial. Revisión narrativa de estudios pequeños, con señal BOLD indirecta y PET de baja resolución; el modelo '
                    'integra pruebas convergentes, sin contrastarlo directamente (E6).', ESTADO['Parcial'])],
        'Regiones del modelo (P1034)',
        [('Región', 524), ('Lado', 800), ('Actividad', 920), ('Base', 1040)],
        [['Prefrontal ventral (BA47)', 'Derecho', 'Menor', 'Dos MA'],
         ['Amígdala', 'Izquierdo', 'Mayor', 'fMRI'],
         ['Cíngulo anterior', 'Izquierdo', 'Mayor', 'PET'],
         ['Pálido y caudado', 'Izquierdo', 'Mayor', 'Varios'],
         ['Tálamo', 'Izquierdo', 'Mayor', 'MA (Chen)'],
         ['Orbitofrontal y polo frontal', 'Derecho', 'Red lesional', 'Lesiones']],
        [dict(title='Neuromodulación', pill='E · P1034', body=[
            'La EMTr de alta frecuencia sobre la prefrontal dorsolateral derecha mejoró la manía; sobre la izquierda, como la tDCS '
            'anódica, puede inducirla, y también la estimulación cerebral profunda.']),
         dict(title='Lateralidad', pill='H · P1034', body=[
            'El modelo encaja con la teoría de la lateralidad del ánimo, que sitúa las emociones positivas a la izquierda y las '
            'negativas a la derecha; la depresión lesional se asocia a lesiones izquierdas.']),
         dict(title='Lectura', pill='I', body=[
            'Es un modelo de desconexión: la prefrontal ventral derecha deja de frenar la amígdala izquierda. Los modelos de '
            'recompensa y dopamina se discuten en la p. %d.' % pg_new('hopfield')])],
        'neuroman')
    _note(it, 380, 'Una red común para la manía lesional y la inducida (P1034)', [
        'Los puntos de estimulación cerebral profunda que provocaron manía, en la cápsula y el estriado ventrales y en el núcleo '
        'subtalámico, eran los más conectados con el mapa de redes de las lesiones maníacas.',
        'En la revisión agrupada de los autores, frente a controles con lesiones derechas sin manía, las lesiones maníacas eran '
        'mayores en la corteza prefrontal ventral, de forma bilateral.'],
        'neuroman')
    return it


for _f in (creat23, htamood, hopfield, demman, impman09, gwasirr, neuroman):
    _f.nofix = True

PLACE = [('2', 'creatfk', creat23), ('3', 'primacy', htamood), ('3', 'reward', hopfield), ('5', 'kls13', demman),
         ('6', 'cogman', impman09), ('10', 'pgc18', gwasirr), ('10', 'ventricles', neuroman)]
