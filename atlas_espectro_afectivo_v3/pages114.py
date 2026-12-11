"""Atlas v4.36 · nosología: ciclotimia (P975–P977).

Tres láminas con la ficha común (pages48):
1. Ciclotimia: cinco modelos entre temperamento y trastorno (P975, 2012), cap. 2.
2. Ciclotimia: la primacía del temperamento, diagnóstico y manejo (P976, 2017), cap. 2.
3. Ciclotimia en niños: criterios operativos y curso a dos años en LAMS (P977, 2017), cap. 7.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Parker et al. 2012: cinco modelos
def cycmodels(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclotimia: cinco modelos entre temperamento y trastorno (2012)', 'NOSOLOGÍA · CICLOTIMIA',
        'E · P975 (revisión, 2012) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('tempsub'), pg_new('cycperugi')),
        'Ciclotimia nombra a la vez un temperamento y un trastorno del ánimo. La revisión ordena cinco maneras de relacionarlos con '
        'el TB y propone separar los dos usos.',
        'Contenido de la revisión (P975)',
        [('Historia', 'Kahlbaum (1863) la describió como fases leves de depresión e hipertimia; Kraepelin, como sustrato constitucional '
                      'de la locura maníaco-depresiva; Schneider, como psicopatía lábil; la CIE-9 y el DSM-II la situaron entre las '
                      'personalidades, y el DSM-III, entre los trastornos del ánimo.'),
         ('Modelos', 'Dos de independencia (temperamento ajeno al TB; trastorno ciclotímico distinto del TB I y del TB II) y tres de '
                     'interdependencia: continuo, estadificación (forma frustrada que precede al TB) y espectro (el temperamento '
                     'predispone y da forma al fenotipo).'),
         ('Umbral', 'Con los criterios de duración del DSM, en torno al 50 % de los TB I y al 60 % de los TB II no recibirían su '
                    'diagnóstico, según una estimación previa de los autores.'),
         ('Propuesta', 'Definir un temperamento ciclotímico no patológico ni tratable y situar el trastorno ciclotímico dentro del TB II, '
                       'con oscilaciones más breves y reactivas y una ruptura con el estilo previo.'),
         ('Estado', 'Parcial. Revisión narrativa (E6) que reúne estudios heterogéneos; muchos no distinguen si miden el temperamento o '
                    'el trastorno.', ESTADO['Parcial'])],
        'Ciclotimia que precede al TB (estudios citados en P975)',
        [('Estudio', 524), ('Hallazgo', 820), ('Fuente', 1020)],
        [['Ciclotimia a TB II y TB I en 2–3 años', '28,3 % y 6,5 %', 'Akiskal 1977'],
         ['Ciclotimia no clínica a TB II y TB I', '42,1 % y 10,5 %', 'Alloy 2011'],
         ['TB II con y sin temperamento ciclotímico', '35,6 % y 14,5 %', 'Perugi 2003'],
         ['TB II con ciclotimia previa (adolescentes)', '27,3 %', 'Lewinsohn 1995'],
         ['TB II clínicos con temperamento ciclotímico', '88 %', 'Hantouche 1998']],
        [dict(title='Respuesta a fármacos', pill='E · P975', body=[
            'Los estudios citados describen buena respuesta al litio (60 % de mejoría frente a 20 % en controles psiquiátricos) y '
            'empeoramiento con antidepresivos en monoterapia, como en el TB.']),
         dict(title='Especificidad', pill='E · P975', body=[
            'El temperamento ciclotímico no es el único sobrerrepresentado: en el TEMPS-A, el TB II puntuó más en cuatro escalas, pero '
            'la diferencia desaparecía al controlar el estado de ánimo actual.']),
         dict(title='Lectura', pill='I', body=[
            'La sobrerrepresentación puede ser circular si temperamento y trastorno se definen con los mismos rasgos. La perspectiva '
            'opuesta, del temperamento como núcleo, está en la p. %d.' % pg_new('cycperugi')])],
        'cycmodels')
    _extra(it, 405, 'Temperamento ciclotímico previo según la polaridad del primer episodio (1.089 TB I, citado en P975)',
           [('Primer episodio maníaco', 24.3, '24,3 %'), ('Primer episodio depresivo', 54.0, '54,0 %'),
            ('Primer episodio mixto', 67.4, '67,4 %')],
           80.0, 330, NAVY,
           'Azorin et al. 2011, cohorte francesa; dato tomado de la revisión (P975).',
           'cycmodels')
    return it


# ================================================================== Perugi et al. 2017: primacía del temperamento
def cycperugi(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclotimia: la primacía del temperamento (2017)', 'NOSOLOGÍA · CICLOTIMIA',
        'E · P976 (revisión, 2017) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('cycmodels'), pg_new('akben05')),
        'Para la escuela de Pisa, la ciclotimia es una exageración del temperamento ciclotímico de raíz neuroevolutiva: la '
        'desregulación emocional y la reactividad, más que los episodios, son su núcleo.',
        'Contenido de la revisión (P976)',
        [('Concepto', 'Inestabilidad y reactividad del ánimo desde la infancia, sensibilidad interpersonal, ansiedad de separación y '
                      'búsqueda de sensaciones; el DSM-5 y la CIE-10 solo recogen los síntomas episódicos.'),
         ('Frontera', 'Se solapa con los trastornos de personalidad del grupo B y con el TDAH, el autismo y otros trastornos del '
                      'neurodesarrollo; según los autores, la distinción con el límite depende más del clínico que de diferencias reales.'),
         ('Curso', 'Inicio precoz, depresiones con rasgos atípicos, hipomanías irritables más que eufóricas, ciclación rápida, '
                   'comorbilidad ansiosa, impulsiva y adictiva, y suicidalidad reactiva.'),
         ('Manejo', 'Psicoeducación específica desde el principio (seis sesiones de grupo en París), jerarquía de prioridades y la regla '
                    '«empezar bajo y quedarse bajo», por la sensibilidad a los fármacos.'),
         ('Estado', 'Parcial. Revisión de expertos (E6); las pautas de tratamiento proceden de series naturalísticas y de la '
                    'experiencia de los autores, sin ensayos controlados.', ESTADO['Parcial'])],
        'Dos temperamentos, dos cursos según Koukopoulos (P976, tabla 1)',
        [('Rasgo', 524), ('Hipertímico estable', 800), ('Ciclotímico inestable', 980)],
        [['Secuencia de los ciclos', 'MDI', 'DMI'],
         ['Evolución', 'episódica', 'inestable'],
         ['Intervalos', 'libres', 'ciclación rápida'],
         ['Tratamiento', 'litio profiláctico', 'antidepresivos empeoran']],
        [dict(title='Pautas de los autores', pill='E6 · P976', body=[
            'Con mixticidad y reactividad, valproato 300–600 mg/d; con polo ansioso-depresivo, lamotrigina; con ciclos marcados, '
            'litio, o litio 200–400 mg/d más lamotrigina 25–100 mg/d. Quetiapina, no más de 100 mg/d.']),
         dict(title='Antidepresivos y D2', pill='E6 · P976', body=[
            'Reservan los antidepresivos para la tercera línea y describen virajes, ciclación y desgaste del efecto. Con los '
            'antagonistas D2 observan depresión y apatía a dosis bajas.']),
         dict(title='Lectura', pill='I', body=[
            'Sobre el litio, la revisión cita mejor respuesta en la ciclotimia que en otros cuadros, pero peor que en los '
            'hipertímicos. La depresión atípica y el TB II se tratan en la p. %d.' % pg_new('akben05')])],
        'cycperugi')
    _extra(it, 405, 'Dos cifras que cita la revisión (P976)',
           [('Depresión ciclotímica', 50.0, '≥ 50 %'),
            ('Ciclotímicos que eran TB II', 88.0, '88 %')],
           100.0, 330, PURPLE,
           'MDI: manía, depresión, intervalo; DMI: depresión, manía, intervalo. Estudio francés citado en la revisión: al menos la mitad '
           'de los deprimidos ambulatorios, y el 88 % de los deprimidos con rasgos ciclotímicos tenían un TB II.',
           'cycperugi')
    return it


# ================================================================== Van Meter et al. 2017: ciclotimia en niños
def vmcyc(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ciclotimia en niños: criterios operativos y curso a dos años (2017)', 'RIESGO · JÓVENES',
        'E · P977 (cohorte LAMS, 707 niños, 2017) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('bpnosyouth'), pg_new('cycmodels')),
        'Con criterios de investigación explícitos, 37 niños cumplieron los de ciclotimia en dos años. Se parecían a los demás TB y '
        'estaban más afectados que los niños con TDAH o trastornos de conducta.',
        'Diseño y resultados (P977)',
        [('Muestra', 'Niños de 6 a 12 años de nueve consultas, la mayoría (621) con puntuación alta en la escala de manía del P-GBI, '
                     'más 86 con puntuación baja; KSADS cada seis meses, con una retención del 94 % a los dos años.'),
         ('Criterios', 'Un síntoma nuclear de manía y ánimo deprimido, otro síntoma de cada polo, 12 meses seguidos y deterioro; '
                       'quedaban fuera los episodios hipomaníacos, maníacos o depresivos mayores.'),
         ('Etiqueta clínica', 'A los dos años, el diagnóstico consensuado de los que los cumplían era sobre todo TB no especificado (12) '
                              'o TDAH (4); solo uno tenía el de trastorno ciclotímico.'),
         ('Curso', 'De los 37, 19 dejaron de cumplir los criterios por mejoría y 5 viraron a manía; ninguno tuvo un episodio '
                   'depresivo mayor en el seguimiento.'),
         ('Estado', 'Parcial. Cohorte prospectiva (E4) reclutada por síntomas maníacos, con 29 casos analizados a los dos años y un '
                    'seguimiento corto para ver la evolución a TB I o TB II.', ESTADO['Parcial'])],
        'Medidas a los dos años (P977, tabla 1)',
        [('Medida', 524), ('Ciclotimia', 760), ('TB I/II', 860), ('Depresión', 960), ('TDAH/TC', 1050)],
        [['YMRS (% del máximo)', '36,0', '36,5', '24,8', '23,1'],
         ['CDRS-R (% del máximo)', '25,0', '20,4', '34,9', '12,1'],
         ['C-GAS', '57,4', '58,4', '53,6', '62,7'],
         ['Ideación suicida', '11 %', '17 %', '22 %', '4 %'],
         ['Padre o madre con TB', '17 %', '37 %', '11 %', '14 %'],
         ['Antipsicótico prescrito', '38 %', '59 %', '14 %', '16 %']],
        [dict(title='Frente a los TB', pill='E · P977', body=[
            'No hubo diferencias consistentes con los TB I/II ni con el TB no especificado (todas las p salvo una por encima de 0,02). '
            'Frente a TDAH/TC, más depresión y más manía; el peor funcionamiento quedó en p = 0,012.']),
         dict(title='Los que viraron', pill='E · P977', body=[
            'Los cinco que hicieron una manía tenían a los dos años más depresión (CDRS-R), más ideación y conductas suicidas y '
            'menos bienestar emocional que los que siguieron ciclotímicos.']),
         dict(title='Lectura', pill='I', body=[
            'La ciclotimia apenas se diagnostica en niños y queda absorbida por el TB no especificado (p. %d). Los criterios '
            'explícitos la hacen visible.' % pg_new('bpnosyouth')])],
        'vmcyc')
    _extra(it, 430, 'Trayectoria de los 37 niños con ciclotimia según criterios de investigación (P977)',
           [('Cumplieron los criterios', 37, '37'), ('Mejoraron y dejaron de cumplirlos', 19, '19'),
            ('Viraron a manía', 5, '5')],
           40.0, 330, TEAL,
           'TC: trastornos de conducta. Escalas expresadas como porcentaje de la puntuación máxima posible, como en el original.',
           'vmcyc')
    return it


for _f in (cycmodels, cycperugi, vmcyc):
    _f.nofix = True

PLACE = [('2', 'tempsub', cycmodels), ('2', 'cycmodels', cycperugi), ('7', 'bpnosyouth', vmcyc)]
