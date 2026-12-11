"""Atlas v4.72 · curso de las fases y polaridad dominante, lote 11: estacionalidad (P1151–P1155).

Seis láminas con la ficha común (pages48), en el cap. 6 tras la estacionalidad del TB I y el TB II en Corea (kimsea15): la
revisión sistemática de 2014 en dos láminas, picos de ingreso y clima, y especificador estacional, síntomas y estudios
prospectivos (P1151), las semanas sintomáticas a lo largo del año en la cohorte CDS (P1152, 2013), los ingresos por
fotoperiodo en el registro finlandés de 31 años (P1153, 2022), la vespertinidad y la estacionalidad en el rasgo de
vulnerabilidad bipolar (P1154, 2014) y la hipótesis de la velocidad de cambio de la insolación (P1155, 2020).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from pages41 import para
import layout31 as L
from layout31 import text, PURPLE, TEAL, NAVY, RED, OCHRE  # noqa: F401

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


# ================================================================== Geoffroy et al. 2014, ingresos y clima
def geof14a(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estacionalidad de los ingresos: revisión sistemática (2014)', 'CURSO · ESTACIONALIDAD',
        'E · P1151 (revisión sistemática de 51 estudios publicados entre 1974 y 2013, Journal of Affective Disorders, 2014) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('seasonal'), pg_new('kong22')),
        'En los registros de ingresos de todos los continentes, la manía se concentra en primavera y verano y la depresión a '
        'comienzo del invierno; fuera de la luz, el clima apenas explica nada.',
        'Revisión sistemática (P1151)',
        [('Diseño', 'PubMed y Embase de 1974 a mayo de 2013, con diagnóstico DSM o CIE. Clasifica 51 estudios en tres niveles: '
                    '32 de ingresos, 6 del especificador estacional del DSM y 13 de estacionalidad de los síntomas.'),
         ('Manía', 'De los 32 estudios de ingresos, 26 analizan la manía: pico en primavera-verano y otro menor en otoño, '
                   'significativo en 23 y ausente en 3. El hallazgo se repite en Europa, América, Asia, Oceanía y Sudáfrica.'),
         ('Depresión', 'Sube a comienzo del invierno y, menos, en verano (13 estudios con patrón y 2 sin él). Los mixtos, '
                       'con solo 4 estudios, tienden a la primavera temprana o al pleno verano.'),
         ('Sexo', 'Symonds y Williams (1976) vieron el pico de manía solo en mujeres; el reanálisis de Walter (1977) no halló '
                  'diferencias, y tres estudios posteriores describen más estacionalidad en mujeres, sobre todo jóvenes.'),
         ('Estado', 'Parcial: el patrón de ingresos se replica, pero procede de diseños retrospectivos que sobrerrepresentan '
                    'los casos graves y el TB I (E2).', ESTADO['Parcial'])],
        'Picos de ingreso por polaridad (P1151)',
        [('Episodio', 524), ('Pico del año', 740), ('Con patrón', 1010)],
        [['Manía', 'primavera-verano; otro menor en otoño', '23 de 26'],
         ['Depresión', 'comienzo del invierno; otro menor en verano', '13 de 15'],
         ['Mixtos', 'primavera temprana o pleno verano', '4 de 4'],
         ['Sin patrón', 'Jain 1992, Whitney 1999 y Daniels 2000 (3.663 pacientes)', '3 de 32']],
        [dict(title='Clima y depresión', pill='E · P1151', body=[
            'Solo de 1 a 3 estudios por variable: la temperatura se asoció en 2 de 3, la insolación en uno a favor y otro en '
            'contra, y la humedad, la presión y la duración del día en ninguno.']),
         dict(title='Trópico', pill='E · P1151', body=[
            'Cuatro estudios tropicales hallan asociación pese al clima casi constante (Sayer 1991, Volpe 2006 y 2010, Lee '
            '2007); uno de la India, no (Jain 1992).']),
         dict(title='Lectura', pill='H · P1151', body=[
            'Los ingresos miden la necesidad de hospitalizar, no la variación individual: el patrón de grupo no dice qué '
            'paciente es estacional. Los criterios del especificador están en la p. %d.' % pg_new('seasonal')])],
        'geof14a')
    _extra(it, 401, 'Estudios con asociación positiva entre clima y manía, % (P1151)',
           [('Insolación (6 de 9)', 66.7, '67'), ('Duración del día (5 de 9)', 55.6, '56'),
            ('Temperatura (2 de 9)', 22.2, '22'), ('Humedad o lluvia (0 de 7)', 0.0, '0'),
            ('Presión atmosférica (0 de 3)', 0.0, '0')],
           100.0, 330, OCHRE,
           'La humedad o la lluvia se asociaron de forma inversa en 4 de 7 estudios; la insolación y la duración del día, en '
           'uno cada una. El resto, sin asociación significativa.',
           'geof14a', pitch=14.5)
    return it


# ================================================================== Geoffroy et al. 2014, especificador y síntomas
def geof14b(n, part):
    _sync()
    it = _lamina(
        n, part, 'Patrón estacional del DSM y síntomas: tres niveles (2014)', 'CURSO · ESTACIONALIDAD',
        'E · P1151 (revisión sistemática: estudios categoriales y dimensionales, Journal of Affective Disorders, 2014) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('seasonal'), pg_new('kimsea15')),
        'Uno de cada cuatro pacientes tiene depresiones estacionales y uno de cada siete, manías; pero los estudios '
        'prospectivos con registro de síntomas encuentran un efecto pequeño o nulo.',
        'Revisión sistemática (P1151)',
        [('Categorial', 'Con el DSM-III, el 15 % de los TB cumplía un patrón estacional maníaco en seis años (Hunt 1992). '
                        'Faedda (1993) describió dos tipos: depresión otoño-invernal con o sin (hipo)manía primaveral, y el '
                        'inverso.'),
         ('Depresión', 'Con el DSM-IV, el patrón estacional depresivo afectó al 23 % (Schaffer 2003, sin efecto de la '
                       'latitud), al 26 % (Goikolea 2007) y al 23 % (Geoffroy 2013), asociado al TB II, la ciclación rápida y '
                       'los TCA.'),
         ('Síntomas', 'Con el SPAQ, el 27 % de los TB cumple criterios de TAE (OR ajustada 3,73 frente a atención primaria); '
                      'fluctúan más el ánimo, la actividad social, el peso y el sueño, con hipersomnia invernal.'),
         ('Prospectivos', 'Christensen (2008), Bauer (2009, 360 pacientes con autorregistro diario) y Murray (2011, 429 TB I '
                          'y II en Canadá) no hallaron variación sistemática; STEP-BD, solo un efecto de mes en el TB II.'),
         ('Estado', 'Parcial: el patrón estacional es frecuente en la clínica, pero su efecto es pequeño en las series '
                    'prospectivas (E2).', ESTADO['Parcial'])],
        'Prevalencia del patrón estacional, % (P1151)',
        [('Estudio', 524), ('Definición', 740), ('%', 1010)],
        [['Hunt 1992', 'manía estacional, DSM-III, seis años', '15'],
         ['Faedda 1993', 'recurrencias estacionales en una clínica (TB y unipolar)', '10'],
         ['Schaffer 2003', 'depresión estacional, DSM-IV, entrevista telefónica', '23'],
         ['Goikolea 2007', 'depresión estacional, seguimiento de diez años', '26'],
         ['Geoffroy 2013', 'depresión estacional, DSM-IV', '23'],
         ['Shand 2011', 'criterios de TAE por el SPAQ', '27']],
        [dict(title='Síntesis', pill='E · P1151', body=[
            'Depresión estacional en torno al 25 %, manía estacional en torno al 15 % y SPAQ positivo en el 27 %; el patrón '
            'estacional se asocia a un perfil más grave y el TB II varía más que el TB I.']),
         dict(title='Genética', pill='E · P1151', body=[
            'En 4.638 pares de gemelos australianos, los genes explicaron al menos el 29 % de la varianza de la '
            'estacionalidad (Madden 1996); en otro estudio, el 45,5 % en varones y el 30,5 % en mujeres (Jang 1997).']),
         dict(title='Lectura', pill='H · P1151', body=[
            'El nivel categorial es retrospectivo pero fácil de aplicar en consulta; el dimensional es el más sensible y el '
            'más costoso. La cohorte CDS a diez años está en la p. %d.' % pg_new('akht13')])],
        'geof14b')
    _texto(it, 401, 'Recomendaciones de los autores',
           'Para investigar: diseño prospectivo, potencia suficiente, varios años seguidos de registro, emparejar por edad y '
           'sexo, varios centros y latitudes, varios modelos (sinusoidal, Cosinor, Walter-Elwood, índice de Gini) y atención '
           'a las mujeres y al TB II. Para la clínica: vigilar los meses de riesgo e incluir la estación en los planes de '
           'signos de alarma y en la psicoeducación. La luz y la privación de sueño podrían servir en la depresión '
           'estacional, no en la manía.',
           'geof14b')
    return it


# ================================================================== Akhter et al. 2013, cohorte CDS
def akht13(n, part):
    _sync()
    it = _lamina(
        n, part, 'Semanas con síntomas a lo largo del año: la cohorte CDS (2013)', 'CURSO · ESTACIONALIDAD',
        'E · P1152 (cohorte prospectiva NIMH-CDS, 314 pacientes con diez años o más de seguimiento, Bipolar Disorders, 2013) | '
        'I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('geof14b'), pg_new('kimsea15')),
        'Seguidos más de diez años, pasan algo más tiempo deprimidos en invierno y algo más (hipo)maníacos hacia el '
        'equinoccio de otoño: uno o dos puntos de diferencia.',
        'Cohorte prospectiva (P1152)',
        [('Muestra', '202 TB I y 112 TB II de cinco centros de EE. UU. situados entre 38,75 y 42,37° N; 65 % de mujeres y 79 % '
                     'ingresados al entrar; edad media de 34,9 años y de inicio de 26,5.'),
         ('Medida', 'Estado psicopatológico semanal con la LIFE-PSR en entrevistas anuales o semestrales; series temporales '
                    'ARIMA con indicadores de estación.'),
         ('Depresión', 'Semanas deprimidas: 31,5 % en el TB I y 40,5 % en el TB II, con mínimo en julio y máximo de diciembre '
                       'a febrero; el indicador de solsticio de invierno solo fue significativo en el TB I (p = 0,048).'),
         ('(Hipo)manía', 'Semanas elevadas: 10,7 % en el TB I y 1,6 % en el TB II, que llega al 2,4 % en septiembre; el '
                         'indicador de agosto a octubre fue significativo en el conjunto (p = 0,0003) y en ambos tipos.'),
         ('Estado', 'Parcial: efecto significativo pero pequeño, indicadores elegidos tras ver los datos y registro semanal '
                    'en parte retrospectivo (E4).', ESTADO['Parcial'])],
        'Semanas con síntomas por tipo, % (P1152)',
        [('Indicador', 524), ('TB I', 740), ('TB II', 1010)],
        [['Semanas deprimidas', '31,5', '40,5'],
         ['Mes más depresivo', '32,3 en enero y febrero', '42,1 dic'],
         ['Mes menos depresivo', '30,5 en julio y octubre', '38,7 jul'],
         ['Semanas (hipo)maníacas', '10,7', '1,6'],
         ['p, solsticio de invierno', '0,048', '0,87'],
         ['p, agosto a octubre', '0,01', '0,002']],
        [dict(title='Sin tratamiento', pill='E · P1152', body=[
            'En 139 pacientes con al menos dos años sin tratamiento, la estacionalidad de los síntomas elevados se mantuvo '
            '(p = 0,004) y la de la depresión no (p = 0,28).']),
         dict(title='Magnitud', pill='E · P1152', body=[
            'En el conjunto, las semanas deprimidas van del 33,4 % en julio al 35,8 % en enero: unos dos puntos de '
            'oscilación sobre un fondo de un tercio del tiempo deprimido.']),
         dict(title='Lectura', pill='H · P1152', body=[
            'Los autores concluyen que la variación estacional es significativa; la revisión de 2014 matiza que el diseño es '
            'prospectivo en las visitas y retrospectivo en el registro semanal (p. %d).' % pg_new('geof14b')])],
        'akht13')
    _extra(it, 401, 'Mes con más recaídas, % de las de cada tipo (P1152)',
           [('Depresión, TB I: mayo (772)', 10.1, '10,1'), ('Depresión, TB II: octubre (693)', 11.3, '11,3'),
            ('Elevación, TB I: marzo (502)', 10.0, '10,0'), ('Elevación, TB II: agosto (83)', 15.7, '15,7'),
            ('Reparto uniforme', 8.3, '8,3')],
           20.0, 330, TEAL,
           'Las recaídas depresivas del TB I tuvieron otro pico en agosto (9,7 %) y el mínimo en julio (5,7 %); las del TB II, '
           'el mínimo en marzo (5,6 %). Las elevaciones del TB I repiten en julio y octubre (9,4 %).',
           'akht13', pitch=14.5)
    return it


# ================================================================== Törmälehto et al. 2022, registro finlandés
def torm22(n, part):
    _sync()
    it = _lamina(
        n, part, 'Ingresos y fotoperiodo: 31 años del registro finlandés (2022)', 'CURSO · ESTACIONALIDAD',
        'E · P1153 (cohorte retrospectiva de registro, 978.079 ingresos de 1987 a 2017, Clinical Epidemiology, 2022) | I · el '
        'estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('geof14a'), pg_new('kong22')),
        'En un país con días de 6 a 18 horas, los ingresos por manía suben en verano y los de depresión bipolar o unipolar, en '
        'otoño y primavera, cuando la duración del día cambia más deprisa.',
        'Registro nacional (P1153)',
        [('Diseño', 'Todos los ingresos psiquiátricos de Finlandia de 1987 a 2017: 978.079 episodios de 312.945 pacientes '
                    '(51 % varones; 40 años de media), con jerarquía diagnóstica y reingresos de menos de 14 días fusionados.'),
         ('Medida', 'Razón observado/esperado (O/E) diaria, ajustada por fines de semana, vacaciones y cierre de camas; '
                    'fotoperiodos de 71 días según la duración del día y su ritmo de cambio.'),
         ('Manía', '28.358 ingresos: exceso de final de primavera a septiembre (O/E de 1,10 en el fotoperiodo largo) y nadir '
                   'a final del invierno (0,93), cuando el día se alarga despacio.'),
         ('Depresión', 'La bipolar (28.984) sube en otoño (1,03–1,05) y primavera y baja en invierno y verano, como la '
                       'unipolar (229.403; 0,95 en verano). Los mixtos (8.821) siguen ese patrón sin significación.'),
         ('Estado', 'Apoyada para el pico estival de la manía; parcial para la depresión bipolar y los mixtos, con efectos '
                    'pequeños (E4).', ESTADO['Apoyada'])],
        'Razón O/E por fotoperiodo (P1153)',
        [('Fotoperiodo', 524), ('Manía', 740), ('Dep. bipolar', 1010)],
        [['Aumento lento (fin del invierno)', '0,93*', '0,97'],
         ['Primavera (12 h, alargándose)', '0,95*', '1,02'],
         ['Largo (unas 18 h)', '1,10*', '0,97'],
         ['Descenso lento (pleno verano)', '1,09*', '0,98'],
         ['Otoño (12 h, acortándose)', '1,00', '1,03*'],
         ['Descenso rápido', '0,98', '1,05*']],
        [dict(title='Curvas', pill='E · P1153', body=[
            'Manía: + 0,7 DE en verano y − 0,7 DE a final del invierno. Depresión bipolar: + 0,4 DE en otoño y + 0,25 DE en '
            'primavera. Depresión unipolar: + 0,7 DE en otoño y − 1,2 DE en verano.']),
         dict(title='Límites', pill='E · P1153', body=[
            'Solo cuenta episodios graves que ingresan; la fecha de ingreso aproxima el inicio (unas dos semanas de latencia '
            'en la manía); usa estaciones astronómicas, no la radiación recibida, y no controla el tratamiento.']),
         dict(title='Lectura', pill='H · P1153', body=[
            'Agrupar los mixtos con la depresión concuerda con la polaridad predominante depresiva y el inicio depresivo o '
            'mixto. La revisión sistemática previa está en la p. %d.' % pg_new('geof14a')])],
        'torm22')
    _texto(it, 401, 'Lectura del registro',
           'El asterisco marca los fotoperiodos cuyo IC del 95 % no incluye el 1. La esquizofrenia (290.263 ingresos) '
           'comparte el patrón estival de la manía (O/E de 1,02 en el fotoperiodo largo) y la depresión bipolar, el patrón '
           'equinoccial de la unipolar. Los autores no reproducen el pico primaveral de manía de series más meridionales: los '
           'ingresos empiezan a subir en febrero, pero el exceso no llega hasta mayo.',
           'torm22')
    return it


# ================================================================== Bullock et al. 2014, rasgo de vulnerabilidad
def bull14(n, part):
    _sync()
    it = _lamina(
        n, part, 'Vespertinidad y estacionalidad en el rasgo de vulnerabilidad (2014)', 'CURSO · ESTACIONALIDAD',
        'E · P1154 (transversal en línea, 209 universitarios de Melbourne, Journal of Psychopathology and Behavioral '
        'Assessment, 2014) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('kimsea15'),
                                                                                          pg_new('akht13')),
        'Sin TB diagnosticado, quienes puntúan más alto en el rasgo bipolar del GBI son algo más estacionales y algo más '
        'vespertinos; los dos ritmos explican juntos un 10 % de la varianza.',
        'Estudio transversal (P1154)',
        [('Muestra', '213 estudiantes de 18 a 30 años (178 mujeres); se excluyeron 4 con TB diagnosticado y quedaron 209. Es '
                     'hemisferio sur: el patrón otoño-invierno corresponde a los meses de abril a agosto.'),
         ('Medidas', 'GBI de 73 ítems (46 depresivos y 27 maníacos) como rasgo de vulnerabilidad; puntuación global de '
                     'estacionalidad del SPAQ (0–24) y cronotipo del MEQ, puntuado para que más sea más vespertino.'),
         ('Rasgo total', 'Con el sexo controlado, estacionalidad y vespertinidad explican el 10 % del GBI (p < 0,001): β de '
                         '0,27 y 0,17, con varianza única del 7 y del 3 %.'),
         ('Por polos', 'La estacionalidad predice ambos rasgos, más el maníaco (β 0,30; 8,8 % de varianza única); la '
                       'vespertinidad, solo el depresivo (β 0,18), al revés de lo que esperaban los autores.'),
         ('Estado', 'Parcial: efectos pequeños, muestra no clínica y sobre todo femenina, autoinforme sin entrevista '
                    'estructurada (E4).', ESTADO['Parcial'])],
        'Regresiones jerárquicas, β estandarizado (P1154)',
        [('Rasgo del GBI', 524), ('Estacionalidad', 740), ('Vespert.', 1010)],
        [['GBI total', '0,27 (varianza única 7 %)', '0,17'],
         ['GBI depresión', '0,24 (varianza única 5 %)', '0,18'],
         ['GBI manía', '0,30 (varianza única 9 %)', '0,12 NS'],
         ['Media de la escala', '9,29 sobre 24 (DE 4,87)', '49,6']],
        [dict(title='Otoño-invierno', pill='E · P1154', body=[
            'Las mujeres refirieron este patrón 3,56 veces más que los varones; un GBI-manía más alto se asoció ligeramente '
            'con él (OR 0,95 por punto para el patrón primaveral) y el GBI-depresión, no.']),
         dict(title='Contexto', pill='E · P1154', body=[
            'La vespertinidad se había descrito en TB eutímicos con efectos medianos (Mansour 2005, Ahn 2008, Wood 2009); en '
            'población de riesgo el efecto es pequeño, quizá porque el curso amplifica las alteraciones circadianas.']),
         dict(title='Lectura', pill='H · P1154', body=[
            'Los autores sugieren técnicas cognitivo-conductuales para afrontar los cambios estacionales en personas de '
            'riesgo, una propuesta que no se ha puesto a prueba en el estudio.'])],
        'bull14')
    _extra(it, 401, 'Gravedad declarada de los cambios estacionales, % (P1154)',
           [('Leve', 43.2, '43,2'), ('Moderada', 28.4, '28,4'), ('Marcada', 23.0, '23,0'),
            ('Grave o incapacitante', 5.4, '5,4')],
           50.0, 330, PURPLE,
           'Solo entre el 29,5 % que considera problemáticos sus cambios. En la muestra con TB de Simonsen (2011), el 46 % los '
           'vivía como al menos moderados y el 9,6 %, como graves o incapacitantes.',
           'bull14', pitch=14.5)
    return it


# ================================================================== Rosenthal et al. 2020, velocidad de cambio de la luz
def rose20(n, part):
    _sync()
    it = _lamina(
        n, part, 'La velocidad de cambio de la luz solar como señal: hipótesis (2020)', 'CURSO · ESTACIONALIDAD',
        'H · P1155 (revisión narrativa con análisis ecológico de 51 localidades, Neuroscience and Biobehavioral Reviews, '
        '2020) | I · el estado lo asigna el atlas | relación con pp. %d y %d' % (pg_new('torm22'), pg_new('akht13')),
        'La propuesta: el núcleo supraquiasmático no solo registra cuánta luz hay, sino a qué ritmo cambia; el mayor aumento '
        'primaveral de la insolación se ha asociado a un inicio más precoz del TB.',
        'Revisión y propuesta (P1155)',
        [('Hipótesis', 'La derivada mensual de la irradiancia solar global sería la señal estacional; actuaría desde el núcleo '
                       'supraquiasmático a través de la melatonina pineal y del eje tiroideo (TRH, TSH y desyodasas).'),
         ('Bauer 2012', 'En 2.414 pacientes de 13 países, a mayor aumento mensual máximo de insolación en el lugar de inicio, '
                        'menor edad de inicio, unos 5 años entre extremos (p = 0,006); latitud e insolación total, sin efecto.'),
         ('Bauer 2014', 'En 4.037 TB I con inicio en 43 países, la relación se confirmó: a la mitad sin historia familiar y un '
                        'tercio menor si el primer episodio fue maníaco. El máximo aumento cayó siempre en primavera.'),
         ('Análisis', '51 localidades en 2017 con datos de la NASA: amplitud de la derivada de unos 175 W/m² en Oslo y '
                      'Helsinki, de 75–100 en el ecuador y de 150–180 en el sur; a igual latitud, el mes del máximo varía.'),
         ('Estado', 'Propuesta: análisis ecológico sin datos de pacientes, apoyado en estudios de inicio con registro '
                    'retrospectivo (E6).', ESTADO['Propuesta'])],
        'Estudios multicéntricos citados (P1155)',
        [('Estudio', 524), ('Muestra y hallazgo', 740), ('Lugares', 1010)],
        [['Bauer 2009', '212 con un año de autorregistro diario; sin estacionalidad ni efecto de la latitud', '5 zonas'],
         ['Bauer 2012', '2.414 pacientes; inicio más precoz si el aumento primaveral es mayor', '24 sedes'],
         ['Bauer 2014', '4.037 TB I; relación más débil sin historia familiar', '36 sedes'],
         ['Bauer 2019', '3.365 TB I; intento de suicidio y cociente de insolación invierno/verano', '51 países']],
        [dict(title='Suicidio', pill='E · P1155', body=[
            'En Bauer 2019, el cociente invierno/verano más alto (cerca del ecuador) se asoció a un 49 % menos de odds de '
            'intento que el más bajo; el abuso de sustancias, a un 66 % más, y ser varón, a un 47 % menos.']),
         dict(title='Propuestas', pill='H · P1155', body=[
            'Correlacionar los ingresos de cada hospital con la insolación local, enseñar al paciente la curva de su ciudad '
            'para el autocontrol y crear subtipos de TB I y TB II con patrón estacional.']),
         dict(title='Lectura', pill='I', body=[
            'El DSM-5 ya admite el especificador estacional en el TB I y el TB II (p. %d). Los autores atribuyen los estudios '
            'prospectivos negativos a un fenotipo no estacional y al microclima.' % pg_new('seasonal')])],
        'rose20')
    _extra(it, 401, 'Mes del máximo aumento de insolación, % de lugares (Bauer 2014)',
           [('Febrero–marzo', 40.0, '40'), ('Marzo–abril', 38.0, '38'), ('Abril–mayo', 11.0, '11')],
           50.0, 330, TEAL,
           'Lugares de inicio del TB, con los meses del hemisferio sur desplazados seis. Los mayores aumentos se dieron en '
           'latitudes altas, como Oslo, y en zonas cálidas y secas, como Los Ángeles. Citado en P1155.',
           'rose20', pitch=14.5)
    return it


for _f in (geof14a, geof14b, akht13, torm22, bull14, rose20):
    _f.nofix = True

PLACE = [('6', 'kimsea15', geof14a), ('6', 'geof14a', geof14b), ('6', 'geof14b', akht13), ('6', 'akht13', torm22),
         ('6', 'torm22', bull14), ('6', 'bull14', rose20)]
