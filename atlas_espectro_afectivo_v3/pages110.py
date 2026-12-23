"""Atlas v4.32 · capítulos 1, 3 y 7: criterios DSM/CIE, lote 3 (P961–P964).

Cuatro láminas con la ficha común (pages48):
1. Lo que cambió el DSM-5 en los trastornos del ánimo y lo que dejó abierto (P964), en el capítulo 1.
2. La melancolía como trastorno propio: la propuesta de 2010 para el DSM-5 (P963), en el capítulo 1.
3. Un subfenotipo del neurodesarrollo en el TB: la cohorte FACE-BD (P962), en el capítulo 3.
4. Síntomas maníacos subumbrales en adolescentes ingresados por depresión (P961), en el capítulo 7.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, GRAY, text  # noqa: F401
from pages41 import para
import layout31 as L

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def _note(it, top, head, body, where):
    """Texto bajo la tabla del panel derecho (524–1123), para láminas sin cifras que graficar."""
    it.append(text(524, top, head, 'Roboto-Bold', 10.6, NAVY))
    y = top + 22
    for b in body:
        y = para(it, 524, y, b, 590, size=9.8, lead=13.0, color=GRAY) + 6
    if y > 556:
        L.WARN.append('%s: nota bajo la tabla hasta %.0f' % (where, y))


# ================================================================== el DSM-5 revisado
def ogasdsm(n, part):
    _sync()
    it = _lamina(
        n, part, 'El DSM-5 en los trastornos del ánimo: logros y huecos (2018)', 'CRITERIOS · DSM-5',
        'E · P964 (revisión narrativa, 2018) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('dsmicd11'), pg_new('energya')),
        'Una revisión japonesa repasa cada cambio del DSM-5 en bipolaridad y depresión: aprueba la mayoría, pero señala que la '
        'frontera entre TB I y TB II y la del TB con la depresión mayor siguen mal trazadas.',
        'Qué cambió (P964)',
        [('Capítulos', 'Los «trastornos del estado de ánimo» se parten en dos. El bipolar se coloca tras la esquizofrenia, por su '
                       'parentesco familiar y genético: un criterio etiológico añadido a la sintomatología.'),
         ('Criterio A', 'La (hipo)manía exige además actividad o energía aumentadas, casi todo el día y casi cada día; los autores lo '
                        'leen como un freno al sobrediagnóstico. La corrección de 2017 suprimió «dirigida a un fin».'),
         ('Mixtos', 'Desaparece el episodio mixto, demasiado estrecho, y nace el especificador «con rasgos mixtos», aplicable a manías, '
                    'hipomanías y depresiones de TB I, TB II y TDM.'),
         ('Antidepresivos', 'Una (hipo)manía completa que persiste más allá del efecto del tratamiento cuenta ya como episodio '
                            'bipolar; uno o dos síntomas de activación, en cambio, no bastan.'),
         ('Estado', 'Parcial. Revisión narrativa de autores de un solo grupo, sin búsqueda sistemática; las valoraciones son opinión '
                    'experta apoyada en la literatura citada (E6).', ESTADO['Parcial'])],
        'Cambios del DSM-5 y valoración de los autores (P964)',
        [('Cambio', 524), ('Valoración', 760)],
        [['Otro TB especificado (hipomanía de 2–3 días)', 'Útil, pero se solapa con la categoría de la sección III'],
         ['Sin exclusión por duelo', 'Válida; obliga a valorar el contexto psicosocial'],
         ['Especificador con ansiedad', 'Alerta de un TB oculto tras la ansiedad'],
         ['Especificador periparto', 'Coherente: la depresión empieza a menudo en el embarazo'],
         ['TDDEA en la infancia', 'Sin estudios de validez publicados al crearse'],
         ['TB I frente a TB II', 'Se decide por ingreso, deterioro y duración, no por síntomas']],
        [dict(title='Frontera con el TDM', pill='E · P964', body=[
            'Quien solo tuvo hipomanías breves o con síntomas insuficientes cumple a la vez «otro TB especificado» y, por lógica, el '
            'TDM, que solo exige no haber tenido una hipomanía completa. El manual no resuelve el caso.']),
         dict(title='El especificador mixto', pill='E · P964', body=[
            'Excluye irritabilidad, distraibilidad y agitación por solaparse con ambos polos. Los autores, con Koukopoulos y con '
            'Takeshima y Oka (p. %d), sostienen que la agitación es el núcleo del estado mixto.' % pg_new('mixbenazzi')]),
         dict(title='Lectura', pill='I', body=[
            'Para el TB I frente al TB II citan la propuesta de usar la psicosis como criterio (Parker y Fletcher, 2014). Sin ejes, '
            'advierten, crece el riesgo de tomar por límite un TB agitado con intentos de suicidio.'])],
        'ogasdsm')
    _note(it, 395, '«Otro trastorno bipolar especificado»: los cuatro supuestos (P964)',
          ['Hipomanías de 2 a 3 días con episodios depresivos mayores; hipomanías con síntomas insuficientes y depresiones mayores; '
           'hipomanía sin depresión mayor previa; ciclotimia de menos de 24 meses.',
           'Los autores recuerdan que el umbral de 4 días se había criticado por largo y que los estudios de cohortes proponían 2. '
           'El DSM-5 no acortó la hipomanía: abrió una categoría nueva para los casos breves (I).'], 'ogasdsm')
    return it


# ================================================================== melancolía como trastorno propio
def melanch(n, part):
    _sync()
    it = _lamina(
        n, part, 'La melancolía como trastorno propio: la propuesta de 2010 para el DSM-5', 'CRITERIOS · MELANCOLÍA',
        'E · P963 (editorial de 17 autores, 2010) | I · el estado lo asigna el atlas | relación con pp. %d, %d y %d'
        % (pg_new('ogasdsm'), pg_new('dsmicd11'), pg_new('melan1780')),
        'Diecisiete autores, entre ellos Akiskal, Koukopoulos, Spitzer y Klein, pidieron separar la melancolía como trastorno del '
        'ánimo propio; el DSM-5 no lo adoptó.',
        'El argumento (P963)',
        [('Problema', 'El especificador del DSM-IV no distingue bien la melancolía de la depresión mayor, y se ignora al elegir el '
                      'tratamiento: ni STAR*D ni el algoritmo de Texas la tuvieron en cuenta.'),
         ('Sinónimos', 'Depresión «endógena», «endogenomorfa», «autónoma», «tipo A», «psicótica» o «típica»: el mismo síndrome con '
                       'nombres distintos a lo largo del siglo XX.'),
         ('Curso', 'Diagnóstico de por vida, con episodios recurrentes y alto riesgo de recaída y de suicidio. Aparece tanto en la '
                   'depresión mayor como en el TB, sobre todo en los casos graves.'),
         ('Validez', 'Sus rasgos se agrupan con más coherencia que los de la depresión mayor o el TB, predicen mejor el pronóstico y la '
                     'respuesta, y delimitan un grupo más homogéneo para investigar.'),
         ('Estado', 'Sin probar como categoría. Editorial de opinión experta sin datos propios (E6); los marcadores que cita no se '
                    'han validado como prueba diagnóstica.', ESTADO['Sin probar'])],
        'Rasgos clínicos, marcadores y respuesta (P963)',
        [('Dominio', 524), ('Lo que describen los autores', 700)],
        [['Afecto', 'Desproporcionado al estrés, no reactivo, con anhedonia pervasiva'],
         ['Psicomotricidad', 'Enlentecimiento o agitación espontánea, con estereotipias'],
         ['Cognición', 'Peor concentración y memoria de trabajo'],
         ['Vegetativo', 'Insomnio interrumpido, anorexia, adelgazamiento, peor por la mañana'],
         ['Psicosis', 'Frecuente: nihilismo, culpa, pecado, ruina, enfermedad'],
         ['Marcadores', 'No supresión con dexametasona, escala CORE, latencia REM corta']],
        [dict(title='Tratamiento', pill='E · P963', body=[
            'Responde mejor a los tricíclicos de acción amplia que a los ISRS, y bien a la TEC. Rara vez responde al placebo, a las '
            'psicoterapias o a las intervenciones sociales, a diferencia de las depresiones no melancólicas.']),
         dict(title='El destino de la propuesta', pill='I', body=[
            'El DSM-5 conservó la melancolía como especificador de los episodios depresivos, en el TDM y en el TB; la CIE-11 la recoge '
            'como calificador del episodio depresivo, no como trastorno.']),
         dict(title='Lectura', pill='I', body=[
            'Para el espectro afectivo, la propuesta corta en otra dirección: agrupa por la forma del episodio y no por la polaridad. '
            'La agitación melancólica se solapa con la depresión mixta de Koukopoulos, uno de los firmantes. Su historia, p. %d.'
            % pg_new('melan1780')])],
        'melanch')
    _note(it, 380, 'Los tres marcadores biológicos que proponen (P963)',
          ['Hipercortisolemia: la no supresión en la prueba de dexametasona es frecuente en la melancolía y rara en las depresiones '
           'no melancólicas.',
           'Alteración psicomotora medible con la escala CORE, cuya puntuación guarda una relación lineal con la tasa de no '
           'supresión.',
           'Sueño: latencia REM acortada, más tiempo en REM y menos sueño profundo. Ninguno de los tres se ha incorporado a los '
           'criterios del DSM ni de la CIE (I).'], 'melanch')
    return it


# ================================================================== subfenotipo del neurodesarrollo (FACE-BD)
def ndpface(n, part):
    _sync()
    it = _lamina(
        n, part, 'Un subfenotipo del neurodesarrollo en el TB: la cohorte FACE-BD (2025)', 'MODELOS · ESTRATIFICACIÓN',
        'E · P962 (4.468 pacientes y tres cohortes de replicación, 2025) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('hiermodel'), pg_new('biaxial')),
        'Nueve rasgos clínicos sencillos definen una carga del neurodesarrollo ligada a peor curso, signos neurológicos menores, '
        'genética del TDAH y peor respuesta al litio.',
        'Diseño y resultados (P962)',
        [('Muestra', '4.468 pacientes de los centros expertos franceses FACE-BD, divididos en entrenamiento (2.467) y prueba (1.329); '
                     'validación en Marsella (101) y respuesta al litio en Halifax y Cagliari.'),
         ('Método', 'De 14 rasgos candidatos, el análisis factorial retuvo 9 en tres grupos; el confirmatorio ajustó muy bien (RMSEA '
                    '0,01; CFI 1,00). La carga es la proporción de rasgos presentes.'),
         ('Curso', 'Mayor carga con más intentos de suicidio, más episodios depresivos y mixtos, ciclación rápida, más gravedad (CGI) '
                   'y peor funcionamiento (FAST); ajustado por edad y sexo, con remuestreo.'),
         ('Biología', 'Se asoció a la puntuación poligénica del TDAH (p ajustada 0,02), no a la del TB, la esquizofrenia o el autismo; '
                      'y a los signos neurológicos menores (r = 0,30).'),
         ('Estado', 'Parcial. Cohorte transversal de centros expertos y rasgos retrospectivos; la peor respuesta al litio se replicó '
                    'en Halifax pero no en Cagliari (E4).', ESTADO['Parcial'])],
        'Los nueve rasgos del subfenotipo, en tres grupos (P962)',
        [('Grupo', 524), ('Rasgos', 700)],
        [['Edad de los padres', 'Edad paterna avanzada; edad materna avanzada'],
         ['Inicio temprano', 'TB antes de los 18 años; ansiedad, TCA o TUS antes de los 16'],
         ['Infancia', 'Maltrato infantil; TDAH (WURS); trastornos del aprendizaje'],
         ['No retenidos', 'Psicosis, antecedente familiar, lateralidad, cesárea, ingreso neonatal']],
        [dict(title='TB II frente a TB I', pill='E · P962', body=[
            'La carga fue mayor en el TB II que en el TB I, en la muestra de entrenamiento y en la de prueba (p < 0,01). El hallazgo '
            'contradice la idea del TB II como forma atenuada del I.']),
         dict(title='Litio', pill='E · P962', body=[
            'Con la escala de Alda, mayor carga, peor respuesta: r = −0,25 en Marsella (OR ajustada de respuesta 0,26) y −0,30 en '
            'Halifax; en Cagliari, ninguna asociación. Los de mayor carga recibían más hipnóticos y menos litio.']),
         dict(title='Lectura', pill='I', body=[
            'Como el modelo jerárquico y el biaxial, propone cortar el TB por otra dimensión que la polaridad. Aquí es empírica y '
            'contrastable, pero los rasgos se recogieron en retrospectiva en adultos.'])],
        'ndpface')
    _extra(it, 405, 'Carga media del neurodesarrollo según el tipo de TB (P962; p < 0,01)',
           [('Entrenamiento, TB I', 0.40, '0,40'), ('Entrenamiento, TB II', 0.47, '0,47'),
            ('Prueba, TB I', 0.38, '0,38'), ('Prueba, TB II', 0.46, '0,46')],
           0.6, 330, TEAL,
           'La carga va de 0 a 1 (proporción de los nueve rasgos presentes). Diferencia significativa en las dos submuestras '
           'independientes (I).', 'ndpface')
    return it


# ================================================================== YMRS en adolescentes deprimidos
def ymrsyouth(n, part):
    _sync()
    it = _lamina(
        n, part, 'Síntomas maníacos subumbrales en adolescentes deprimidos (2021)', 'INFANCIA · DIAGNÓSTICO',
        'E · P961 (598 adolescentes, 2021) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('bpnosyouth'), pg_new('mixspec')),
        'En una unidad de agudos, la YMRS al ingreso separó mejor la depresión bipolar de la unipolar que la HAMD; las diferencias '
        'fueron más claras en el TB II que en el TB I.',
        'Diseño y resultados (P961)',
        [('Muestra', 'Revisión de historias de 1.395 adolescentes de 12 a 17 años ingresados por depresión en Nueva York (2012–2018); '
                     '598 tenían HAMD y YMRS al ingreso: 39 TB I, 84 TB II, 422 TDM y 53 TDM con rasgos mixtos o psicóticos.'),
         ('Depresión', 'La HAMD fue más alta en el TB I (29,3) y en el TDM con rasgos (31,3) que en el TDM (24,3), con un área bajo '
                       'la curva pobre, de 0,61; los síntomas depresivos no se alinearon por polaridad.'),
         ('Manía', 'YMRS de 14,4 en el TB I, 13,8 en el TB II y 14,3 en el TDM con rasgos, frente a 8,2 en el TDM. Área bajo la curva de '
                   '0,72; con un umbral de 13, sensibilidad de 0,57 y especificidad de 0,78.'),
         ('Reingreso', 'El 44 % de los TB I reingresó, frente al 12–21 % del resto; a los 30 días, el 15 % frente al 3 % del TDM.'),
         ('Estado', 'Parcial. Retrospectivo, de un solo centro, con diagnóstico clínico sin entrevista estructurada y grupos '
                    'bipolares pequeños (E4).', ESTADO['Parcial'])],
        'Ítems de la YMRS al ingreso, media (P961)',
        [('Ítem', 524), ('TB I', 760), ('TB II', 860), ('TDM', 960), ('TDM+', 1050)],
        [['Actividad motora', '1,30', '1,33', '0,78', '0,75'],
         ['Hipersexualidad', '0,44', '0,31', '0,12', '0,06'],
         ['Ánimo elevado', '0,87', '1,68', '0,81', '0,53'],
         ['Menos necesidad de sueño', '1,15', '1,26', '0,76', '1,02'],
         ['Habla', '1,28', '1,90', '0,75', '1,09']],
        [dict(title='Los ítems que separan', pill='E · P961', body=[
            'Nueve de los 11 ítems puntuaron más en el TB II que en el TDM; cuatro en el TB I. La actividad motora y la '
            'hipersexualidad fueron más altas en los dos grupos bipolares que en los dos unipolares.']),
         dict(title='Sin espectro ordenado', pill='E · P961', body=[
            'Los cuatro grupos no formaron una gradación del TDM al TB I. Los síntomas maníacos fueron de baja intensidad, con medias '
            'por ítem por debajo de 2 y totales por debajo de 15.']),
         dict(title='Lectura', pill='I', body=[
            'En el adolescente deprimido, los síntomas maníacos subsindrómicos son hoy la pista más útil para sospechar un TB, como '
            'en los adultos con rasgos mixtos. Una YMRS de 13 no diagnostica: deja fuera a cuatro de cada diez bipolares.'])],
        'ymrsyouth')
    _extra(it, 405, 'Puntuación total de la YMRS al ingreso (P961, media)',
           [('TB I (39)', 14.4, '14,4'), ('TB II (84)', 13.8, '13,8'), ('TDM con rasgos (53)', 14.3, '14,3'),
            ('TDM (422)', 8.2, '8,2')],
           20.0, 330, PURPLE,
           'Los tres primeros grupos superan al TDM (p < 0,05). TDM con rasgos: mixtos o psicóticos, sin antecedente de manía o '
           'hipomanía (I).', 'ymrsyouth')
    return it


for _f in (ogasdsm, melanch, ndpface, ymrsyouth):
    _f.nofix = True

PLACE = [('1', 'adhypo', ogasdsm), ('1', 'ogasdsm', melanch), ('3', 'biaxial', ndpface), ('7', 'bpnosyouth', ymrsyouth)]
