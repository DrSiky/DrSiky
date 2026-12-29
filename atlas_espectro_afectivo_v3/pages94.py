"""Atlas v4.0 · lote 72 · ocho láminas con las trece fuentes del addendum del inventario bipolar (P857–P869).

Ficha común de pages48. Todos los datos proceden de los resúmenes verificados en PubMed el 3-dic-2026; P861 (NEJM, sin resumen) se cita
solo como lectura de conjunto. El estado lo asigna el atlas (I). No prescriptivo.

  cap. 4  · dmx25    Depresión mixta: Benazzi frente al DSM-5 (P859)
  cap. 6  · rctreat  Ciclación rápida: tratamientos con pruebas (P857, P858)
  cap. 7  · barrisk  Criterios BAR y 30 años de seguimiento (P866, P867)
  cap. 7  · berk17   Estadiaje de Berk 2017 (P865)
  cap. 9  · mort23   Mortalidad total y por causa (P860, P861)
  cap. 14 · liearly  Litio: inicio precoz y riñón (P863, P864)
  cap. 16 · ketabd   Ketamina en la depresión bipolar (P868, P869)
  cap. 16 · lisuic17 Litio y suicidio: metarrevisión 1980–2017 (P862)
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ------------------------------------------------------------------ cap. 4 · depresión mixta
def dmx25(n, part):
    _sync()
    return _lamina(
        n, part, 'Depresión mixta: la definición de Benazzi frente a la del DSM-5 (2025)', 'MIXTOS · DEFINICIÓN',
        'E4 · P859 (estudio retrospectivo, 2025) | I · estado asignado por el atlas | relación con pp. %d y %d' % (pg_old(34), pg_old(35)),
        'En 160 episodios depresivos mayores, la definición inclusiva de Benazzi halló un estado mixto en casi la mitad; la del DSM-5, en menos del 2 %.',
        'Ficha del estudio (P859, 2025)',
        [('Diseño', 'Estudio retrospectivo de 160 pacientes con episodio depresivo mayor.'),
         ('Benazzi', 'Episodio depresivo mayor con tres o más síntomas maníacos o hipomaníacos, incluidos los que se solapan con la depresión '
                     '(distraibilidad, irritabilidad, agitación).'),
         ('DSM-5', 'Episodio depresivo mayor con tres o más síntomas maníacos o hipomaníacos no solapados: el especificador «con características mixtas».'),
         ('Variables', 'Bipolaridad, angustia ansiosa, trastorno del espectro autista, TDAH y edad avanzada.'),
         ('Estado', 'Parcial: asociación en una muestra pequeña y retrospectiva; los autores piden validación.', ESTADO['Parcial'])],
        'Frecuencia y factores asociados (P859)',
        [('Definición', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Benazzi (≥ 3 síntomas)',
          '48,8 % de los episodios. Asociada de forma independiente al TB (OR 3,70; IC 95 % 1,79–7,67) y a la angustia ansiosa (OR 6,14; 2,96–12,76), '
          'a rasgos de mal pronóstico y a efectos adversos psiquiátricos de los antidepresivos.',
          'Parcial · sensible, poco específica'],
         ['DSM-5 (≥ 3 no solapados)',
          '1,9 % de los episodios: demasiado pocos para el análisis estadístico.',
          'Sin probar · n insuficiente'],
         ['Post hoc (≥ 2 no solapados)',
          '19,4 % de los episodios. También asociada al TB y a la angustia ansiosa, con una OR mayor para el TB que para la ansiedad.',
          'Parcial · análisis post hoc']],
        [dict(title='Sensibilidad frente a especificidad', pill='E4 · P859', body=[
            'Los autores concluyen que una definición exclusiva, como la del DSM-5, podría ligarse más específicamente a la bipolaridad, pero su '
            'sensibilidad es demasiado baja para la práctica clínica.']),
         dict(title='La ansiedad pesa más', pill='I', body=[
            'Con la definición de Benazzi, la angustia ansiosa se asoció más que el TB (OR 6,14 frente a 3,70). La definición inclusiva recoge también la '
            'activación ansiosa, no solo la diátesis bipolar.']),
         dict(title='Relación con el capítulo', pill='I', body=[
            'La p. %d muestra cómo el umbral cambia el diagnóstico; este estudio lo cuantifica en el polo depresivo. Takeshima había revisado en 2017 el '
            'tratamiento de la manía mixta (P228).' % pg_old(35)])],
        'dmx25')


# ------------------------------------------------------------------ cap. 6 · ciclación rápida: tratamiento
def rctreat(n, part):
    _sync()
    return _lamina(
        n, part, 'Ciclación rápida: qué tratamientos tienen pruebas (2015–2022)', 'TRATAMIENTO · CICLACIÓN RÁPIDA',
        'E2 · P857 (metaanálisis, 2022) | E3 · P858 (ECA STEP-BD, análisis secundario a priori, 2015) | I · estado asignado por el atlas | '
        'relación con pp. %d y %d' % (pg_new('rapidcyc'), pg_old(160)),
        'La única síntesis reciente de ensayos halla pocas pruebas sólidas para casi todos los fármacos; el único ensayo aleatorizado con antidepresivos '
        'modernos indica que mantenerlos empeora el curso.',
        'Ficha del metaanálisis (P857, 2022)',
        [('Diseño', 'Revisión sistemática de ECA en pacientes con ciclación rápida. Metaanálisis de efectos aleatorios del cambio intrasujeto (g de Hedges) en cada brazo.'),
         ('Muestra', '34 artículos que describen 30 estudios: 16 tratamientos farmacológicos y un solo estudio de psicoterapia. Solo quetiapina y lamotrigina '
                     'se evaluaron en más de cinco estudios.'),
         ('Comparación', 'Cada brazo se compara con el placebo por solapamiento de los intervalos de confianza del 95 %, no por contraste directo.'),
         ('Calidad', 'Heterogeneidad variable; el 20 % de los estudios, con alto riesgo de sesgo. La mayoría de los efectos procede de un único ensayo por fármaco.'),
         ('Estado', 'Parcial: varias señales, sin estrategia óptima establecida, según los propios autores.', ESTADO['Parcial'])],
        'Mejoría frente al placebo (P857) y antidepresivos de mantenimiento (P858)',
        [('Situación', 524), ('Dato', 676), ('Estado', 1050)],
        [['Depresión',
          'Placebo, g = 0,60. Superan su intervalo: olanzapina con o sin fluoxetina (g = 1,01), citalopram (1,10) y venlafaxina (2,48).',
          'Parcial · un ensayo por fármaco'],
         ['Manía',
          'Placebo, g = 0,33. Superan su intervalo: quetiapina (1,01), aripiprazol (1,09) y olanzapina (1,19).',
          'Parcial · un ensayo por fármaco'],
         ['Lamotrigina',
          'Es uno de los dos tratamientos con más de cinco estudios, pero no figura entre los que superan al placebo en ningún polo.',
          'Sin probar · sin señal en P857'],
         ['Mantener el antidepresivo',
          'STEP-BD: 68 pacientes con eutimizante, tras respuesta aguda, aleatorizados a continuar o suspender. Con continuación, los cicladores rápidos tuvieron '
          '3,14 frente a 1,17 episodios al año, 1,29 frente a 0,44 depresivos (p = 0,03) y un 28,8 % menos de tiempo en remisión (IC 95 % 9,9–46,5).',
          'No apoyada · empeoró el curso']],
        [dict(title='Agudo frente a mantenimiento', pill='I', body=[
            'Las señales de citalopram y venlafaxina en P857 son de mejoría aguda dentro del brazo, con un ensayo cada una. El STEP-BD mide el mantenimiento '
            'y apunta en sentido contrario. No se contradicen necesariamente: miden fases distintas.']),
         dict(title='Qué pesa el STEP-BD', pill='E3 · P858', body=[
            'Es el primer ensayo aleatorizado con antidepresivos modernos en la ciclación rápida. Los pacientes estaban preseleccionados por buena respuesta '
            'y tomaban eutimizante; aun así, continuar se asoció a más morbilidad depresiva. En el grupo que suspendió no hubo diferencias.']),
         dict(title='Relación con el curso 27', pill='E3 · P858', body=[
            'La p. %d dibuja la secuencia de la combinación a la clozapina en la ciclación rápida resistente. Estos datos no establecen un orden de fármacos; '
            'en P858, continuar el antidepresivo empeoró el curso.' % pg_old(160)])],
        'rctreat')


# ------------------------------------------------------------------ cap. 7 · riesgo: BAR y Nottingham
def barrisk(n, part):
    _sync()
    return _lamina(
        n, part, 'Riesgo de bipolaridad: criterios BAR y treinta años de seguimiento', 'RIESGO · INICIO',
        'E4 · P866 (auditoría de historias, 2010) | E4 · P867 (cohorte de 30 años, 2025) | I · estado asignado por el atlas | relación con pp. %d y %d'
        % (pg_old(82), pg_old(83)),
        'Los criterios BAR separaron un grupo que convirtió a manía en el 22,7 %; a 30 años, la bipolaridad apareció en quienes seguían mal tras tratar '
        'su ansiedad o depresión.',
        'Ficha de los dos estudios',
        [('P866 · criterios BAR', 'Edad del pico de inicio, más una combinación de manía subumbral, síntomas depresivos, rasgos ciclotímicos y riesgo genético.'),
         ('P866 · diseño', 'Auditoría de historias en ORYGEN Youth Health (Melbourne): jóvenes de 15 a 24 años, no psicóticos, en tratamiento el 31 de enero de 2008. '
                           'Seguimiento medio de 265,5 días.'),
         ('P866 · conversión', 'Añadir o cambiar el tratamiento por hipomanía o manía, a juicio del psiquiatra tratante.'),
         ('P867 · diseño', 'Nottingham Study of Neurotic Disorder: 200 pacientes con ansiedad y depresión de un ensayo aleatorizado, seguidos 30 años '
                           '(personalidad, acontecimientos vitales, uso de servicios y curso temprano).'),
         ('Estado', 'Parcial: dos muestras pequeñas, con pocas conversiones.', ESTADO['Parcial'])],
        'Conversión y predictores (P866, P867)',
        [('Medida', 524), ('Resultado', 676), ('Estado', 1050)],
        [['BAR (P866)',
          '22 de 173 (12,7 %) cumplían criterios. Convirtieron el 22,7 % (5) del grupo BAR frente al 0,7 % (1) del resto (p < 0,001).',
          'Parcial · retrospectivo'],
         ['TB inequívoco (P867)',
          '5 de 200 (2,5 %) en 30 años, uno en las primeras 10 semanas; otros 3 (1,5 %) con patología bipolar II.',
          'Parcial · pocos casos'],
         ['Predictor (P867)',
          'Quienes desarrollaron algún grado de bipolaridad tuvieron más síntomas ansiosos y depresivos y más psicopatología general, sobre todo en el segundo año.',
          'Parcial'],
         ['Uso clínico de BAR',
          'Los autores piden evaluar los criterios en ensayos prospectivos.',
          'Sin probar · falta validación prospectiva']],
        [dict(title='La persistencia como señal', pill='E4 · P867', body=[
            'Los autores concluyen que quien sigue mal tras el tratamiento inicial de la ansiedad o la depresión tiene más riesgo de desarrollar un TB.']),
         dict(title='Riesgo absoluto bajo', pill='I', body=[
            'En P867 la conversión es rara: 2,5 % en 30 años. Un predictor relativo no basta para cribar; sirve para vigilar.']),
         dict(title='Relación con el capítulo', pill='I', body=[
            'Las pp. %d y %d tratan la descendencia de alto riesgo y su pródromo. Los criterios BAR amplían el riesgo más allá de la familia: incluyen manía '
            'subumbral y ciclotimia en jóvenes que piden ayuda.' % (pg_old(82), pg_old(83))])],
        'barrisk')


# ------------------------------------------------------------------ cap. 7 · estadiaje de Berk
def berk17(n, part):
    _sync()
    return _lamina(
        n, part, 'Estadiaje: del marco teórico a la utilidad clínica (Berk, 2017)', 'ESTADIAJE · MODELO',
        'E6 · P865 (revisión de expertos, 2017) | E2 · P893 (RS, 2024) · P894 (RS, 2015) | H · neuroprogresión | I · estado del atlas | relación con pp. %d y %d'
        % (pg_old(84), pg_new('neuroprog')),
        'El estadiaje supone que la enfermedad recorre un camino predecible, del riesgo al estadio tardío, y que el tratamiento debe cambiar con el estadio.',
        'Ficha de la revisión (P865, 2017)',
        [('Premisa', 'La psicopatología avanza por una ruta predecible: latencia o riesgo, pródromo, primer episodio umbral y una o más recurrencias, que pueden '
                     'revertir o progresar a formas tardías.'),
         ('Validez', 'Depende de ligar el estadio al desenlace clínico, a la respuesta al tratamiento y a medidas neurobiológicas: cambios bioquímicos, de '
                     'neuroimagen y cognitivos progresivos.'),
         ('Mecanismo', 'Un proceso patológico activo que, sin tratamiento, llevaría a neuroprogresión, a un curso más maligno y a deterioro funcional (H).'),
         ('Objetivos', 'Revisar la evidencia del estadiaje descriptivo y sus primeras validaciones, orientar la investigación y extraer implicaciones '
                       'clínicas en un marco transdiagnóstico.'),
         ('Validación 2012–2023', 'La RS de P893 (2024) halló 71 publicaciones, 20 sobre el TB; concluye que el interés crece despacio y que la evidencia '
                                  'de validez del estadiaje sigue siendo escasa.'),
         ('Estado', 'Propuesta: marco con validación preliminar.', ESTADO['Propuesta'])],
        'Tratamiento por estadio, según P865',
        [('Estadio', 524), ('Enfoque propuesto', 676), ('Estado', 1050)],
        [['Riesgo', 'Prevención en personas en riesgo.', 'Propuesta'],
         ['Pródromo y primer episodio', 'Intervención temprana en pródromos y diagnósticos recientes.', 'Propuesta'],
         ['Recurrencia rápida', 'Tratamiento combinado complejo.', 'Propuesta'],
         ['Estadio tardío y crónico', 'Enfoques de tipo paliativo.', 'Propuesta'],
         ['Medir el riesgo (estadio 0–1)', 'P894 (2015): 6 estudios y 5 instrumentos; ninguno replicado en estudios de calidad. Los más válidos, CBCL-PBD y GBI-R.', 'Parcial'],
         ['Validez global del modelo', 'P893 (2024): 20 publicaciones sobre el TB en 2012–2023; validez aún escasa.', 'Parcial']],
        [dict(title='Elementos biológicos invocados', pill='H · P865', body=[
            'Diátesis genética, trauma físico y psíquico, cambios epigenéticos, neurogénesis y apoptosis alteradas, disfunción mitocondrial, inflamación y '
            'estrés oxidativo. Muchos fármacos, como el litio, actúan sobre estas dianas.']),
         dict(title='Una esperanza, no un resultado', pill='E6 · P865', body=[
            'Los autores esperan que iniciar pronto terapias modificadoras de la enfermedad evite o atenúe los cambios cognitivos y estructurales de los '
            'estadios tardíos.']),
         dict(title='Relación con el atlas', pill='I', body=[
            'La p. %d expone el estadiaje MNF de la ISBD; la p. %d, la neuroprogresión. El inicio precoz del litio (p. %d) es el dato clínico más cercano '
            'a la idea de una ventana temprana.' % (pg_old(84), pg_new('neuroprog'), pg_new('liearly'))])],
        'berk17')


# ------------------------------------------------------------------ cap. 9 · mortalidad
def mort23(n, part):
    _sync()
    return _lamina(
        n, part, 'Mortalidad por todas las causas y por causa específica (2023)', 'COMORBILIDAD · MORTALIDAD',
        'E2 · P860 (2023) · P895 (2022) · P896 (2026) | E6 · P861 (revisión clínica, 2020) | I · estado del atlas | relación con pp. %d y %d'
        % (pg_old(104), pg_new('limort')),
        'En 57 estudios con 678.353 personas con TB, la mortalidad total duplica la de la población general; el suicidio la multiplica por casi doce, '
        'y las causas naturales también cuentan.',
        'Ficha del metaanálisis (P860, 2023)',
        [('Diseño', 'Revisión sistemática y metaanálisis de estudios que comparan la mortalidad de las personas con TB con la de la población general.'),
         ('Muestra', '57 estudios; 678.353 personas con TB.'),
         ('Desenlaces', 'Principal: mortalidad por todas las causas. Secundarios: suicidio, causas naturales, no naturales y causas específicas.'),
         ('Robustez', 'Los análisis por subgrupos y la metarregresión no cambiaron los resultados.'),
         ('Esperanza de vida', 'P895 (2022): 66,9 años de media (IC 95 % 64,5–69,3; 11 estudios, n = 96.601); 70,5 en mujeres y 64,6 en hombres. '
                               'Unos 12,9 años de vida potencial perdidos: 5,9 por causas naturales y 5,7 por no naturales.'),
         ('Estado', 'Apoyada: exceso de mortalidad total y por causas naturales.', ESTADO['Apoyada'])],
        'Riesgo relativo y otras medidas frente a la población general',
        [('Causa', 524), ('Riesgo relativo (IC 95 %; número de estudios)', 676), ('Estado', 1050)],
        [['Todas las causas', 'RR 2,02 (1,89–2,16; k = 39).', 'Apoyada'],
         ['Suicidio', 'RR 11,69 (9,22–14,81; k = 25).', 'Apoyada'],
         ['No naturales', 'RR 7,29 (6,41–8,28; k = 17).', 'Apoyada'],
         ['Naturales', 'RR 1,90 (1,75–2,06; k = 17). Respiratorias 3,18; cardiovasculares 1,76; cerebrovasculares 1,57.', 'Apoyada'],
         ['Infecciosas', 'RR 4,38 (1,5–12,69), con solo tres estudios.', 'Parcial · k = 3'],
         ['Cáncer', 'RR 0,99 (0,88–1,11; k = 16): sin diferencia.', 'Sin diferencias'],
         ['Enfermedad renal crónica', 'P896 (2026): prevalencia del 15 %% (6–26 %%) en los estudios solo de TB; OR 2,33 en el trastorno mental grave. Véase el litio, p. %d.' % pg_new('liearly'), 'Parcial'],
         ['Años de vida perdidos', 'P895 (2022): 12,9 años, repartidos casi a partes iguales entre causas naturales y no naturales.', 'Apoyada']],
        [dict(title='Más allá del suicidio', pill='E2 · P860', body=[
            'El exceso de muertes no se debe solo al suicidio y a las causas no naturales: también intervienen las enfermedades somáticas. Los autores piden '
            'promover la salud física además de prevenir el suicidio. Completa la p. %d.' % pg_old(104)]),
         dict(title='Cifras con fecha', pill='I', body=[
            'El riesgo relativo de suicidio de 2023 (11,7) queda por debajo de la razón estandarizada de 2015 (14,4; P666) y de las de 15–22 de los '
            'metaanálisis más antiguos. Las medidas no son idénticas.']),
         dict(title='Lectura de conjunto', pill='E6 · P861', body=[
            'Carvalho, Firth y Vieta (NEJM, 2020) es una revisión clínica de todo el trastorno; según su indexación en PubMed, trata factores de riesgo, '
            'suicidio, antipsicóticos, psicoterapia y TEC. Lectura recomendada; no aporta datos propios.'])],
        'mort23')


# ------------------------------------------------------------------ cap. 14 · litio: inicio y riñón
def liearly(n, part):
    _sync()
    return _lamina(
        n, part, 'Litio: empezar pronto y vigilar el riñón (2014–2025)', 'LITIO · INICIO Y RIÑÓN',
        'E · P863 (registros daneses, 2014) | E · P864 (cohorte histórica, 2025) | I · estado asignado por el atlas | relación con pp. %d y %d'
        % (pg_new('lithprax'), pg_new('limort')),
        'Empezar el litio tras el primer contacto o el primer episodio maníaco se asoció a mejor respuesta; con el uso prolongado, el 15 % desarrolló '
        'enfermedad renal crónica de grado 3 o más.',
        'Ficha de los dos estudios',
        [('P863 · diseño', 'Registros nacionales daneses, 1995–2012: todas las personas con TB en hospitales psiquiátricos a las que se prescribió litio (n = 4.714).'),
         ('P863 · respuesta', 'Tras seis meses de estabilización, seguir con litio en monoterapia sin ingreso hospitalario.'),
         ('P864 · diseño', 'Cohorte histórica de base poblacional (Marshfield, Wisconsin, 1990–2019): 1.603 adultos con trastornos del ánimo en litio a largo plazo; '
                           'edad media 42,1 años, 60 % mujeres.'),
         ('P864 · riñón', 'Filtrado glomerular estimado y diagnóstico de enfermedad renal crónica, tomados de la historia electrónica.'),
         ('Estado', 'Parcial: dos estudios observacionales, sin aleatorización.', ESTADO['Parcial'])],
        'Resultados (P863, P864)',
        [('Medida', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Inicio tras el primer contacto',
          'Menos no respuesta que con un inicio más tardío (HR 0,87; IC 95 % 0,76–0,91, ajustado).',
          'Parcial · observacional'],
         ['Inicio tras un episodio maníaco o mixto único',
          'Menos no respuesta que con el TB ya establecido (HR 0,75; 0,67–0,84, ajustado).',
          'Parcial · observacional'],
         ['Enfermedad renal crónica ≥ 3',
          '15,3 % (246 de 1.603). Tiempo medio en litio: 6,6 años con enfermedad renal frente a 4,5 sin ella. Factores de riesgo: hipertensión, edad y TB.',
          'Parcial'],
         ['Suspender el litio',
          'El filtrado bajó de forma lineal con los años de litio. Sin enfermedad renal, volvió a la trayectoria previa al tratamiento; con ella, no mejoró al suspenderlo.',
          'Parcial']],
        [dict(title='Una ventana de oportunidad', pill='I', body=[
            'P863 es coherente con los modelos de estadiaje (p. %d): el litio rendiría más al principio. El diseño no excluye que quienes empiezan antes '
            'tengan formas más respondedoras.' % pg_new('berk17')]),
         dict(title='Comorbilidad más que litio solo', pill='E · P864', body=[
            'Los autores concluyen que la progresión renal podría depender de comorbilidades previas más que del litio solo, y recomiendan vigilar la función '
            'renal y los factores de riesgo individuales.']),
         dict(title='Relación con la p. %d' % pg_new('limort'), pill='I', body=[
            'Esa lámina resume los datos renales de P490–P496. Esta añade el efecto de la suspensión: retirar el litio cuando ya hay enfermedad renal no '
            'mejoró la función.'])],
        'liearly')


# ------------------------------------------------------------------ cap. 16 · ketamina
def ketabd(n, part):
    _sync()
    return _lamina(
        n, part, 'Ketamina en la depresión bipolar: revisiones de 2023 y 2024', 'RESISTENCIA · KETAMINA',
        'E · P868 (revisión sistemática, 2023) | E · P869 (revisión sistemática de la vía oral, 2023) | E · P1341 (metarrevisión, 2024) | H · P1369 (revisión narrativa, 2021) | I · estado asignado por el atlas | '
        'relación con pp. %d y %d' % (pg_old(158), pg_old(159)),
        'En ocho estudios con 235 pacientes, la ketamina intravenosa añadida al eutimizante logró respuesta en el 48 %, frente al 5 % con placebo; '
        'la vía oral tiene menos ensayos y no separa el TB.',
        'Ficha de la revisión (P868, 2023)',
        [('Búsqueda', 'PubMed y Embase hasta el 13 de marzo de 2023: ECA, ensayos abiertos y revisiones retrospectivas de historias en adultos con depresión bipolar.'),
         ('Muestra', '8 estudios; n = 235; edad media 45,6 años.'),
         ('Dosis', 'Ketamina intravenosa 0,5–0,75 mg/kg, siempre añadida a un eutimizante; esketamina 28–84 mg; dosis flexibles en la práctica real.'),
         ('Respuesta', 'Reducción de al menos el 50 % de la gravedad depresiva inicial.'),
         ('Estado', 'Parcial: evidencia preliminar; faltan ensayos aleatorizados de infusiones repetidas y de mantenimiento.', ESTADO['Parcial'])],
        'Eficacia y seguridad (P868, P869, P1341, P1369)',
        [('Medida', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Respuesta',
          '48 % con ketamina frente a 5 % con placebo. Media de los ensayos, 63 %; práctica real, 30 %.',
          'Parcial'],
         ['Ideación suicida',
          'Se redujo en algunos estudios, no siempre con significación estadística.',
          'Sin probar'],
         ['Viraje y disociación',
          '6 participantes (2 % del total; 5 con ketamina) presentaron síntomas hipomaníacos o maníacos tras la infusión. Disociación significativa a los '
          '40 minutos en algunos ensayos.',
          'Parcial · vigilar'],
         ['Vía oral (P869)',
          '22 estudios (4 ECA) con 2.336 pacientes con depresión unipolar o bipolar; 0,5–1,25 mg/kg, de diaria a mensual. Mejoría en todos y buena '
          'tolerancia, pero los ECA tenían alto riesgo de sesgo.',
          'Sin probar · en el TB'],
         ['Metarrevisión (P1341)',
          '26 revisiones sistemáticas y 44 ECA con 3.316 participantes, hasta 2023: eficacia y tolerancia buenas, con certeza baja; los datos no '
          'separan ketamina de esketamina ni la depresión unipolar de la bipolar.',
          'Parcial · certeza baja'],
         ['Curso de una dosis (P1369)',
          'Según un metaanálisis de 9 ECA citado en la revisión de 2021, el efecto de una infusión empieza a los 40 minutos, culmina hacia las 24 h y deja de '
          'separarse del placebo a los 10–12 días. Los demás moduladores glutamatérgicos ensayados han tenido efectos modestos.',
          'Parcial · efecto breve']],
        [dict(title='Ensayo frente a práctica', pill='I', body=[
            'La respuesta cae del 63 % en los ensayos al 30 % en la práctica real. La diferencia sugiere que los ensayos seleccionan pacientes con mejor '
            'pronóstico.']),
         dict(title='El viraje, con eutimizante de base', pill='I', body=[
            'El 2 % de viraje se observó en pacientes que ya tomaban eutimizante. La revisión no permite saber qué ocurre sin él.']),
         dict(title='Ketamina frente a TEC', pill='I', body=[
            'El metaanálisis de 2024 que comparaba ketamina y TEC fue objeto en 2025 de una expresión de preocupación en la misma revista; el atlas no lo usa. La TEC, '
            'en la p. %d.' % pg_new('tecbd')])],
        'ketabd')


# ------------------------------------------------------------------ cap. 16 · litio y suicidio: metarrevisión
def lisuic17(n, part):
    _sync()
    return _lamina(
        n, part, 'Litio y suicidio: metarrevisión de 1980 a 2017', 'LITIO · SUICIDIO',
        'E · P862 (metarrevisión de revisiones sistemáticas, 2017) | I · estado asignado por el atlas | relación con pp. %d, %d y %d'
        % (pg_old(163), pg_old(164), pg_new('limort')),
        'Una revisión de las revisiones sistemáticas de 37 años concluye que la evidencia favorece «abrumadoramente» al litio como antisuicida y que la '
        'práctica lo infrautiliza.',
        'Ficha de la metarrevisión (P862, 2017)',
        [('Búsqueda', 'PubMed, PsycINFO y Cochrane, de enero de 1980 a junio de 2017: revisiones sistemáticas y metaanálisis de ECA sobre litio, suicidio y autolesión.'),
         ('Selección', 'Con varias publicaciones sobre el mismo tema, solo la más reciente o la más completa.'),
         ('Hallazgo', 'Muchas revisiones, pero solo 16 sistemáticas. De ellas, tres sobre tasas de suicidio y una sobre autolesión se limitaban a ECA.'),
         ('Heterogeneidad', 'Participantes, diagnósticos, comparadores, duración y fase de la enfermedad.'),
         ('Estado', 'Apoyada: efecto antisuicida constante durante 40 años, con reservas metodológicas.', ESTADO['Apoyada'])],
        'Qué sostiene cada nivel de prueba (P862)',
        [('Nivel', 524), ('Lo que dice la metarrevisión', 676), ('Estado', 1050)],
        [['ECA y sus revisiones',
          'La prueba más robusta, pese a la dificultad de hacer ensayos de calidad en este campo.',
          'Apoyada'],
         ['Estudios observacionales',
          'Apuntan en la misma dirección y se discuten como complemento de los ensayos.',
          'Parcial · posible confusión'],
         ['Balance beneficio-riesgo',
          'Favorable al litio incluso frente a los inconvenientes de su uso clínico habitual.',
          'Apoyada · juicio de los autores'],
         ['Guías y práctica',
          'El litio sigue infrarrepresentado en la práctica; los autores piden incorporarlo con más decisión a las guías.',
          'Propuesta']],
        [dict(title='La capa superior', pill='I', body=[
            'Las pp. %d y %d recogen ensayos, registros y cifras fechadas. Esta metarrevisión no añade estudios: ordena las revisiones que los resumen.'
            % (pg_old(163), pg_old(164))]),
         dict(title='Límite del diseño', pill='I', body=[
            'Una metarrevisión hereda los sesgos de las revisiones que incluye, y quedarse con la más reciente o la más completa puede dejar fuera análisis '
            'discordantes.']),
         dict(title='Fecha de corte', pill='I', body=[
            'La búsqueda termina en junio de 2017. Los datos posteriores, hasta 2025, están en la p. %d.' % pg_old(164)])],
        'lisuic17')


for _f in (dmx25, rctreat, barrisk, berk17, mort23, liearly, ketabd, lisuic17):
    _f.nofix = True

PLACE = [('4', 37, dmx25),
         ('6', 'rcseason', rctreat),
         ('7', 83, barrisk),
         ('7', 'stagefindings', berk17),
         ('9', 104, mort23),
         ('14', 'lithcirc', liearly),
         ('16', 'jadtrd', ketabd),
         ('16', 164, lisuic17)]
