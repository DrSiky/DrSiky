"""Atlas v4.31 · capítulos 2, 3, 4 y 7: criterios DSM/CIE, lote 2 (P956–P960; P174).

Cinco láminas con la ficha común (pages48):
1. Especificador mixto del DSM-5 en depresiones y manías (P956; IMPACT, P174), en el capítulo 4.
2. Rasgos mixtos del DSM-5 frente a depresión mixta de Benazzi (P957), en el capítulo 4.
3. Manía subumbral en la población general: curso a tres años (P959), en el capítulo 2.
4. Modelo jerárquico de los trastornos emocionales de Watson (P960; HiTOP, P79), en el capítulo 3.
5. TB no especificado en jóvenes: progresión a TB I o II (P958; P518), en el capítulo 7.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, BLUE
from pages41 import GREEN

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== especificador mixto en el IMDCP
def mixspec(n, part):
    _sync()
    it = _lamina(
        n, part, 'Especificador mixto del DSM-5 en depresiones y manías (2014–2015)', 'MIXTOS · ESPECIFICADOR',
        'E · P956 (IMDCP, 2015); P174 (IMPACT, 700 pacientes, 2014) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(35), pg_new('dmx25')),
        'Con el especificador del DSM-5, una de cada cuatro depresiones unipolares y una de cada tres bipolares tiene rasgos '
        'mixtos; si se exige una intensidad moderada, la cifra baja a entre el 6 y el 17 %.',
        'Diseño y resultados',
        [('Diseño (P956)', 'Programa IMDCP (Toronto y Cleveland), 2008–2013: análisis post hoc de pacientes en un episodio actual, '
                           'diagnosticados con la MINI. El especificador se infirió de ítems de la YMRS, la MADRS y la HAMD-17.'),
         ('Definición', 'Tres síntomas del polo contrario o más, puntuados al menos con 1. Se excluyeron irritabilidad, falta de '
                        'insight, sueño y concentración, como hace el DSM-5 por solaparse. Moderado: al menos 2 en tres ítems.'),
         ('Depresiones', 'Rasgos mixtos en el 26,0 % de los TDM, el 34,0 % de los TB I y el 33,8 % de los TB II. La diferencia entre '
                         'bipolares y unipolares no sobrevivió a la corrección por comparaciones múltiples.'),
         ('Manías', 'El 20,4 % de los episodios maníacos de TB I tenía síntomas depresivos (el 12,9 % cumplía además el episodio '
                    'mixto del DSM-IV); solo el 5,1 % de las hipomanías de TB II.'),
         ('Estado', 'Parcial. Post hoc y transversal, en un centro universitario y con financiación de la industria; el '
                    'especificador se dedujo de escalas, no de una entrevista (E4).', ESTADO['Parcial'])],
        'Episodios con rasgos mixtos según la intensidad exigida (P956)',
        [('Episodio', 524), ('Leve', 800), ('Moderado', 900), ('Grave', 1020)],
        [['Depresión en el TDM', '26,0 %', '5,6 %', '0,2 %'],
         ['Depresión en el TB I', '34,0 %', '11,4 %', '0,8 %'],
         ['Depresión en el TB II', '33,8 %', '16,9 %', '3,9 %'],
         ['Manía en el TB I', '20,4 %', '—', '—'],
         ['Hipomanía en el TB II', '5,1 %', '—', '—']],
        [dict(title='Correlatos', pill='E · P956', body=[
            'Con rasgos mixtos, la depresión fue más grave (HAMD-17 de 24,9 frente a 21,2 en el TDM) y hubo más paro o '
            'discapacidad; en los bipolares, más trastornos por uso de sustancias (40,4 frente a 26,6 %). Sin diferencias en ingresos '
            'ni en intentos de suicidio tras ajustar.']),
         dict(title='La manía con síntomas depresivos', pill='E · P174', body=[
            'En IMPACT, el 39 % de 700 pacientes con TB I recordó tres síntomas depresivos o más en una manía pasada: menos euforia, '
            'más ansiedad con irritabilidad o agitación y periodos libres de síntomas más cortos.']),
         dict(title='Lectura', pill='I', body=[
            'El especificador es frecuente en cualquier depresión y no basta para diagnosticar bipolaridad. Excluir los síntomas '
            'solapados deja fuera la irritabilidad y la agitación, los síntomas contrapolares más frecuentes en BRIDGE-II-MIX (P35).'])],
        'mixspec')
    _extra(it, 405, 'Manía con y sin síntomas depresivos en IMPACT (P174, % de pacientes)',
           [('Euforia, con síntomas depresivos', 44.0, '44,0 %'), ('Euforia, sin ellos', 84.7, '84,7 %'),
            ('Ansiedad e irritabilidad, con ellos', 72.4, '72,4 %'), ('Ansiedad e irritabilidad, sin ellos', 27.1, '27,1 %')],
           100.0, 330, PURPLE,
           'Autoinforme en línea de un episodio maníaco pasado, en siete países; síntomas depresivos: tres o más de los cuatro '
           'preguntados. Encuesta retrospectiva financiada por la industria (I).', 'mixspec')
    return it


# ================================================================== DSM-5 frente a Benazzi
def mixbenazzi(n, part):
    _sync()
    it = _lamina(
        n, part, 'Rasgos mixtos del DSM-5 frente a depresión mixta de Benazzi (2015)', 'MIXTOS · UMBRALES',
        'E · P957 (217 depresiones mayores, 2015) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('mixspec'), pg_new('dmx25')),
        'En depresiones mayores atendidas en Japón, el especificador del DSM-5 reconoció al 5 % de los bipolares; la definición de '
        'Benazzi, que cuenta irritabilidad, agitación y distraibilidad, a más de la mitad.',
        'Diseño y resultados',
        [('Muestra (P957)', '217 pacientes con episodio depresivo mayor, seguidos al menos 4 semanas en dos centros no terciarios '
                            '(2010–2013): 57 TB II, 35 TB no especificado y 125 TDM. Se excluyó el TB I.'),
         ('Definiciones', 'Benazzi: tres síntomas (hipo)maníacos del DSM-IV o más durante el episodio, al menos una semana. DSM-5: '
                          'tres síntomas no solapados, con la duración acortada también a una semana.'),
         ('Frecuencia', 'Depresión mixta de Benazzi en el 62,0 % de los bipolares y el 12,8 % de los TDM; rasgos mixtos del DSM-5 en '
                        'el 7,6 % y el 0 %.'),
         ('Discriminación', 'Con todos los síntomas, área bajo la curva de 0,798; sin irritabilidad, agitación ni distraibilidad, '
                            'de 0,722. Benazzi: sensibilidad del 55,1 % y especificidad del 87,2 %; DSM-5: 5,1 y 100 %.'),
         ('Estado', 'Parcial. Diagnóstico clínico de los dos autores, sin escalas ni evaluación ciega, y sin TB I (E4).',
          ESTADO['Parcial'])],
        'Síntomas (hipo)maníacos durante la depresión (P957)',
        [('Síntoma', 524), ('TDM (125)', 820), ('TB (92)', 980)],
        [['Irritabilidad', '15,2 %', '64,1 %'],
         ['Fuga de ideas', '20,0 %', '58,7 %'],
         ['Agitación psicomotora', '48,8 %', '59,8 % (n. s.)'],
         ['Distraibilidad', '14,4 %', '40,2 %'],
         ['Locuacidad', '15,2 %', '31,5 %'],
         ['Actividades arriesgadas', '1,6 %', '17,4 %']],
        [dict(title='Lo que el DSM-5 excluye', pill='E · P957', body=[
            'La irritabilidad fue el síntoma que más separó a los bipolares y la agitación, el más frecuente en los unipolares. El '
            'ánimo elevado y la autoestima aumentada, que sí cuentan en el DSM-5, casi no aparecieron en ningún grupo.']),
         dict(title='Hipomanía simultánea', pill='E · P957', body=[
            'En 14 bipolares (15,2 %), la depresión coincidió con un episodio hipomaníaco completo; se excluyeron del análisis de '
            'discriminación. Los autores concluyen que la depresión mixta sugiere bipolaridad, pero no la diagnostica.']),
         dict(title='Lectura', pill='I', body=[
            'Coincide con BRIDGE-II-MIX (P35) y con la comparación de 2025 (p. %d): el especificador del DSM-5 es muy específico y '
            'poco sensible. Para sospechar bipolaridad en una depresión, la definición amplia rinde más.' % pg_new('dmx25')])],
        'mixbenazzi')
    _extra(it, 405, 'Sensibilidad y especificidad para el diagnóstico de bipolaridad (P957, %)',
           [('Benazzi, sensibilidad', 55.1, '55,1 %'), ('Benazzi, especificidad', 87.2, '87,2 %'),
            ('DSM-5, sensibilidad', 5.1, '5,1 %'), ('DSM-5, especificidad', 100.0, '100 %')],
           100.0, 330, NAVY,
           'Sin los 14 episodios con hipomanía simultánea. El especificador no dio ningún falso positivo, a costa de dejar fuera a '
           '19 de cada 20 bipolares (I).', 'mixbenazzi')
    return it


# ================================================================== manía subumbral en NEMESIS-2
def subm3y(n, part):
    _sync()
    it = _lamina(
        n, part, 'Manía subumbral en la población: curso a tres años (NEMESIS-2, 2023)', 'ESPECTRO · SUBUMBRAL',
        'E4 · P959 (4.618 adultos, 2023) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('subthr99'), pg_old(10)),
        'Una de cada veinte personas tuvo manía subumbral en tres años; de ellas, el 6 % llegó a un trastorno bipolar en los tres '
        'siguientes, frente al 0,2 % de quien no tuvo síntomas.',
        'Diseño y resultados',
        [('Cohorte (P959)', 'NEMESIS-2, Países Bajos: población general de 18 a 64 años entrevistada con la CIDI 3.0 en tres oleadas '
                            '(2007–2009, 2010–2012 y 2013–2015); 4.618 completaron las tres.'),
         ('Definición', 'Manía subumbral: ánimo elevado o irritable durante 4 días o más sin criterios de TB I ni II. Leve, con dos '
                        'síntomas adicionales o menos; moderada, con tres o más.'),
         ('Frecuencia', 'En los 3 años previos a la segunda oleada: leve 2,3 % y moderada 2,6 % (conjunto, 4,9 %); TB con hipomanía '
                        'o manía, 0,7 %.'),
         ('Curso', 'A los 3 años, el 6,1 % pasó a un TB manifiesto (4,0 % la leve, 7,9 % la moderada), el 25,0 % seguía en manía '
                   'subumbral y el resto quedó sin síntomas.'),
         ('Estado', 'Parcial. Cohorte poblacional con entrevista estructurada; pocas transiciones en números absolutos y solo tres '
                    'años de seguimiento (E4).', ESTADO['Parcial'])],
        'Comorbilidad y curso por grupo (P959)',
        [('Medida', 524), ('Leve', 800), ('Moderada', 900), ('Sin síntomas', 1010)],
        [['Depresión o distimia', '36,6 %', '31,9 %', '6,0 %'],
         ['Trastorno de ansiedad', '23,0 %', '22,3 %', '3,6 %'],
         ['Uso de sustancias', '12,3 %', '26,6 %', '4,6 %'],
         ['Ideas de suicidio', '5,2 %', '10,2 %', '1,8 %'],
         ['Paso a TB manifiesto', '4,0 %', '7,9 %', '0,2 %'],
         ['Sigue subumbral', '18,5 %', '30,7 %', '—']],
        [dict(title='Qué predice no recuperarse', pill='E · P959', body=[
            'Un 31,1 % persistió o progresó. En el modelo multivariante quedaron la depresión o distimia (OR 2,96), vivir sin pareja '
            '(2,48) y el neuroticismo (1,13); el resumen del artículo da las cifras univariantes (3,75, 2,61 y 1,21).']),
         dict(title='Sin antecedente bipolar', pill='E · P959', body=[
            'Entre quienes nunca habían tenido un TB, la manía subumbral moderada persistió en el 29,1 % y progresó en el 3,5 %: el '
            'riesgo no se explica solo por bipolares ya conocidos.']),
         dict(title='Lectura', pill='I', body=[
            'Lo subumbral es siete veces más frecuente que el TB manifiesto y casi siempre remite, pero se acompaña de depresión, '
            'ansiedad y sustancias y multiplica el riesgo de TB. Es una diana de vigilancia, no un diagnóstico.'])],
        'subm3y')
    _extra(it, 405, 'Odds ratio de pasar a TB manifiesto frente a quien no tuvo síntomas (P959)',
           [('Manía subumbral leve', 29, 'OR 29'), ('Manía subumbral moderada', 72, 'OR 72'),
            ('Conjunto', 50, 'OR 50')],
           80.0, 330, TEAL,
           'Intervalos de confianza amplios por el número pequeño de transiciones: 8,0–108, 18–290 y 16–154 (I).', 'subm3y')
    return it


# ================================================================== Watson 2005
def hiermodel(n, part):
    _sync()
    it = _lamina(
        n, part, 'Watson (2005): un modelo jerárquico de los trastornos emocionales', 'MODELOS · DIMENSIONES',
        'H · E · P960 (revisión con reanálisis de la NCS, 2005); P79 (HiTOP, 2017) | I · el estado lo asigna el atlas | relación '
        'con pp. %d y %d' % (pg_old(13), pg_new('biaxial')),
        'Watson agrupó ánimo y ansiedad según su estructura empírica; el trastorno bipolar no encajó en ningún factor y quedó '
        'como subclase propia por tradición más que por datos.',
        'La propuesta',
        [('Tesis (P960)', 'El DSM-IV agrupa por «rasgos fenomenológicos compartidos»; la comorbilidad y la heterogeneidad piden una '
                          'estructura empírica: una clase de trastornos emocionales con tres subclases.'),
         ('Base empírica', 'En la NCS (DSM-III-R), Krueger halló tres factores: externalizante, ansioso-miseria y miedo; los dos '
                           'últimos forman un factor internalizante. Las escalas de malestar ansioso y depresivo se correlacionan '
                           'entre 0,68 y 0,74.'),
         ('El bipolar', 'No se había modelado por su baja prevalencia y por la exclusión jerárquica del DSM-IV, que impide '
                        'diagnosticar depresión mayor tras una manía. Watson reanaliza la NCS sin esas exclusiones.'),
         ('Fuera del modelo', 'El TOC y el trastorno de estrés agudo, a la espera de datos estructurales.'),
         ('Estado', 'Propuesta. Revisión de experto con un reanálisis propio (E6 sobre datos E4); antecedente directo de HiTOP (P79).',
          ESTADO['Propuesta'])],
        'Tres subclases de trastornos emocionales (P960)',
        [('Subclase', 524), ('Trastornos', 690)],
        [['Bipolares', 'TB I, TB II, ciclotimia'],
         ['Malestar (distrés)', 'Depresión mayor, distimia, ansiedad generalizada, TEPT'],
         ['Miedo', 'Pánico, agorafobia, fobia social, fobia específica'],
         ['Sin ubicar', 'TOC, trastorno de estrés agudo']],
        [dict(title='Dónde carga el bipolar', pill='E · P960', body=[
            'En 5.877 participantes de la NCS, con diagnósticos de por vida y correlaciones tetracóricas, el TB cargó débil y casi '
            'por igual en ansioso-miseria (0,33), externalizante (0,29) y miedo (0,29).']),
         dict(title='Por qué una subclase propia', pill='H · P960', body=[
            'Sin un dato estructural claro, Watson mantiene a los bipolares como tercera subclase emocional para preservar el '
            'vínculo tradicional entre la depresión unipolar y la bipolar.']),
         dict(title='Lectura', pill='I', body=[
            'El modelo dimensional ordenó bien la ansiedad y la depresión, no la manía. El lugar del TB en las taxonomías empíricas '
            'depende de cómo se cuenten sus depresiones, que la exclusión jerárquica borraba.'])],
        'hiermodel')
    _extra(it, 405, 'Cargas del trastorno bipolar en los tres factores de la NCS (P960)',
           [('Ansioso-miseria', 33, '0,33'), ('Externalizante', 29, '0,29'), ('Miedo', 29, '0,29')],
           60.0, 330, BLUE,
           'Cargas bajas y casi iguales: el TB no pertenece con claridad a ninguno de los tres factores (I).', 'hiermodel')
    return it


# ================================================================== TB no especificado en jóvenes (COBY)
def bpnosyouth(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB no especificado en jóvenes: cinco años de seguimiento (COBY, 2011)', 'RIESGO · INICIO',
        'E4 · P958 (140 jóvenes, 2011); P518 (2007) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('barlong'), pg_old(82)),
        'Casi la mitad de los niños y adolescentes con TB no especificado pasó a TB I o II en unos cinco años; el antecedente '
        'familiar de manía o hipomanía triplicó el riesgo.',
        'Criterio y cohorte',
        [('Criterio COBY', 'Periodos de ánimo elevado, expansivo o irritable con dos síntomas maníacos o más (tres si solo irritable), '
                           'cambio de funcionamiento, al menos 4 horas al día y 4 días en la vida, no necesariamente seguidos.'),
         ('Cohorte (P958)', '140 jóvenes de 7 a 17 años de tres centros de EE. UU., seguidos de media 259 semanas, con entrevistas '
                            'cada 8 meses. El 83 % cumplía los síntomas pero no la duración.'),
         ('Conversión', '63 (45 %) pasaron a TB I o II: 32 (23 %) a TB I, 9 de ellos tras un TB II, y 31 (22 %) solo a TB II. '
                        'Mediana hasta la conversión, 58 semanas.'),
         ('Predictores', 'Antecedente familiar de manía o hipomanía (HR 3,08), hospitalización previa (2,48) y, en el seguimiento, un '
                         'pico hipomaníaco mayor (1,45). La psicosis basal se asoció a menos conversión (0,29).'),
         ('Estado', 'Parcial. Muestra clínica con un 51 % de antecedente familiar de TB, recuerdo retrospectivo y entrevistadores no '
                    'ciegos al diagnóstico previo (E4).', ESTADO['Parcial'])],
        'Episodios y conversión durante el seguimiento (P958)',
        [('Medida', 524), ('Resultado', 880)],
        [['Algún episodio DSM-IV', '76 %'],
         ['Episodio depresivo mayor', '57 %'],
         ['Manía o episodio mixto', '26 %'],
         ['Hipomanía', '39 %'],
         ['Mediana hasta TB I / TB II', '39,5 / 117,5 semanas'],
         ['Acuerdo diagnóstico (kappa)', '0,74']],
        [dict(title='Lo que no predijo', pill='E · P958', body=[
            'Ni la duración del episodio más largo ni los días acumulados de síntomas (submuestra de 68), ni ningún grupo de '
            'fármacos: antimaníacos, antidepresivos o estimulantes.']),
         dict(title='Tras la conversión', pill='E · P958', body=[
            'Los que convirtieron pasaron una mediana del 4,5 % de las semanas en hipomanía o manía, el 3,9 % en depresión mayor y '
            'el 32,1 % sin síntomas.']),
         dict(title='Lectura', pill='I', body=[
            'El TB no especificado de la infancia no es una categoría residual inocua: en la mitad de los casos es el comienzo de '
            'un TB. A diferencia de la cohorte BAR a diez años, aquí el antecedente familiar fue el predictor más fuerte.'])],
        'bpnosyouth')
    _extra(it, 405, 'Destino de los 140 jóvenes con TB no especificado (P958, %)',
           [('Conversión a TB I', 23, '23 %'), ('Solo a TB II', 22, '22 %'), ('Sin conversión', 55, '55 %')],
           60.0, 330, GREEN,
           'Antecedente familiar de manía o hipomanía: 63,5 % en los que convirtieron frente a 40,3 % en el resto (p = 0,006).',
           'bpnosyouth')
    return it


for _f in (mixspec, mixbenazzi, subm3y, hiermodel, bpnosyouth):
    _f.nofix = True

PLACE = [('2', 'subthr99', subm3y), ('3', 13, hiermodel), ('4', 'dmx25', mixspec), ('4', 'mixspec', mixbenazzi),
         ('7', 'barlong', bpnosyouth)]
