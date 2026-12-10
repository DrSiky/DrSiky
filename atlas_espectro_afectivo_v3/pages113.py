"""Atlas v4.35 · nosología: depresión atípica y TB II, diagnóstico erróneo y estados mixtos (P972–P974).

Tres láminas con la ficha común (pages48):
1. Depresión atípica y TB II: validadores bipolares en 602 pacientes (P972, 2005), cap. 2.
2. Estados mixtos: diagnóstico, carga y tratamiento según una revisión narrativa (P974, 2015), cap. 4.
3. TB I y TB II que pasaban por depresión unipolar en ocho centros chinos (P973, 2024), cap. 5.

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


# ================================================================== Akiskal y Benazzi 2005: depresión atípica
def akben05(n, part):
    _sync()
    it = _lamina(
        n, part, 'Depresión atípica: ¿una variante del TB II? (2005)', 'NOSOLOGÍA · TB I Y TB II',
        'E · P972 (transversal, 602 pacientes ambulatorios, 2005) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('akis06'), pg_new('misdx24')),
        'En deprimidos sin tratamiento, las características atípicas se asociaron con todos los validadores bipolares, y el '
        'antecedente familiar bipolar crecía con el número de síntomas atípicos.',
        'Diseño y resultados (P972)',
        [('Muestra', '348 pacientes con TB II y 254 con depresión mayor unipolar, consecutivos, en consulta privada, entrevistados '
                     'sin psicofármacos desde al menos dos semanas con una SCID-CV modificada, el Family History Screen y la HIGH-C.'),
         ('Definiciones', 'Especificador atípico del DSM-IV; hipomanía con un umbral de dos días; estado mixto depresivo = tres o más '
                          'síntomas hipomaníacos durante el episodio depresivo mayor.'),
         ('Frecuencia', 'La depresión atípica afectó al 43,0 % de la muestra (259 de 602): al 52,8 % de los TB II y al 29,5 % de los '
                        'unipolares.'),
         ('Validadores', 'Se asoció con inicio precoz, recurrencia alta, estado mixto depresivo y antecedente familiar bipolar; en el '
                         'modelo multivariante, estado mixto OR 1,9 (1,2–3,0) y antecedente familiar OR 1,7 (1,0–2,7).'),
         ('Estado', 'Parcial. Transversal (E4) con un solo entrevistador en consulta privada; se excluyeron el trastorno límite y el '
                    'consumo de sustancias, lo que limita la generalización.', ESTADO['Parcial'])],
        'Depresión atípica frente a no atípica (P972, tabla 2)',
        [('Variable', 524), ('Atípica (259)', 860), ('No atípica (343)', 1000)],
        [['Diagnóstico de TB II', '71,0 %', '47,8 %'],
         ['Mujeres', '73,3 %', '58,8 %'],
         ['Estado mixto depresivo', '65,2 %', '38,7 %'],
         ['Rasgos psicóticos', '3,8 %', '11,9 %'],
         ['Antecedente familiar bipolar', '45,5 %', '24,1 %'],
         ['Edad de inicio', '22,9 años', '29,5 años']],
        [dict(title='También dentro del TDM', pill='E · P972', body=[
            'Entre los unipolares, los atípicos tenían más antecedente familiar bipolar (24,0 frente a 12,8 %; p = 0,028) y un inicio '
            'más temprano (25,8 frente a 34,4 años).']),
         dict(title='Qué síntomas pesan', pill='E · P972', body=[
            'La parálisis plúmbea (OR 1,6; 1,1–2,5) y la hipersomnia (OR 1,6; 1,0–2,4) se asociaron con el antecedente familiar '
            'bipolar. Cada síntoma atípico añadía OR 1,3, y 1,1 tras controlar el diagnóstico de TB II.']),
         dict(title='Lectura', pill='I', body=[
            'Los autores la consideran una variante del TB II o un puente con el unipolar. En la muestra china, los síntomas '
            'vegetativos típicos fueron más propios del TDM (p. %d).' % pg_new('misdx24')])],
        'akben05')
    _extra(it, 395, 'Antecedente familiar bipolar según el número de síntomas atípicos (P972)',
           [('0 síntomas', 27.5, '27,5 %'), ('1', 21.9, '21,9 %'), ('2', 26.7, '26,7 %'), ('3', 41.0, '41,0 %'),
            ('4', 51.3, '51,3 %'), ('5', 41.5, '41,5 %'), ('6', 48.2, '48,2 %')],
           60.0, 330, NAVY,
           'Tendencia lineal χ² 21,9; p < 0,0001 (tabla 3 del original).',
           'akben05', pitch=14.5)
    return it


# ================================================================== Fagiolini et al. 2015: estados mixtos
def fagmix(n, part):
    _sync()
    it = _lamina(
        n, part, 'Estados mixtos: diagnóstico, carga y tratamiento (2015)', 'NOSOLOGÍA · MIXTICIDAD',
        'E · P974 (revisión narrativa, 2015), P35 | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('mixtx'), pg_new('mixthermo')),
        'Una revisión clínica reúne lo que se sabía de los estados mixtos al cambiar el DSM: son frecuentes, más graves y más '
        'resistentes, y casi ningún ensayo los analiza por separado.',
        'Contenido de la revisión (P974)',
        [('Diseño', 'Revisión narrativa con búsqueda en PubMed no sistemática y selección a criterio de los autores; la redacción médica '
                    'la financió un laboratorio.'),
         ('Frecuencia', 'Alrededor del 40 % de los pacientes con TB I tiene episodios mixtos. En una revisión coreana de historias, pasar '
                        'del DSM-IV-TR al DSM-5 elevó la prevalencia de «con características mixtas» del 6,0 al 19,6 %.'),
         ('Clínica', 'La manía mixta tiene más labilidad e irritabilidad y menos grandiosidad, euforia y verborrea; ansiedad, culpa y '
                     'suicidalidad son sus rasgos depresivos. Hay más episodios, peor evolución y más comorbilidad.'),
         ('Tratamiento', 'Aripiprazol, asenapina, olanzapina, paliperidona, quetiapina, risperidona y ziprasidona superaron al placebo '
                         'en la YMRS, pero casi todos los ensayos incluían los mixtos dentro de muestras más amplias.'),
         ('Estado', 'Parcial. Revisión narrativa (E6) que resume ensayos (E3) sin análisis propio; el algoritmo de energía y activación '
                    'es opinión de experto.', ESTADO['Parcial'])],
        'TEC en estados mixtos frente a depresión bipolar (estudios citados en P974)',
        [('Medida', 524), ('Mixto', 820), ('Depresión', 920), ('Serie', 1020)],
        [['Respuesta global (CGI ≤ 2)', '76,0 %', '67,4 %', 'Medda 2010'],
         ['Remisión global (CGI ≤ 1)', '34,8 %', '41,3 %', 'Medda 2010'],
         ['Respuesta HAM-D (≥ 50 %)', '66,0 %', '69,6 %', 'Medda 2010'],
         ['Remisión HAM-D (≤ 8)', '30,0 %', '26,1 %', 'Medda 2010'],
         ['Sesiones necesarias', '9,3', '7,1', 'Devanand 2000'],
         ['Días de hospitalización', '30,0', '9,0', 'Devanand 2000']],
        [dict(title='Una cifra que circula', pill='I · P35', body=[
            'La revisión atribuye al DSM-5 un 15,4 % de depresiones mixtas en el BRIDGE-II-MIX. El original da un 7,5 % (212 de 2.811) '
            'frente al 29,1 % de los criterios de investigación.']),
         dict(title='Energía antes que ánimo', pill='E6 · P974', body=[
            'Los autores guían el tratamiento por la energía y la activación: si están aumentadas, antipsicótico o valproato y nunca '
            'antidepresivo; este solo con antimaníaco y cuando toda activación ha cedido.']),
         dict(title='Lectura', pill='I', body=[
            'Las series de TEC son pequeñas y abiertas. La graduación de la evidencia farmacológica en lo mixto está en las pp. %d y %d.'
            % (pg_new('mixtx'), pg_new('mixthermo'))])],
        'fagmix')
    _extra(it, 405, 'Prevalencia de lo mixto según la definición (P974, P35)',
           [('Corea, DSM-IV-TR', 6.0, '6,0 %'), ('Corea, DSM-5', 19.6, '19,6 %'),
            ('BRIDGE-II-MIX, DSM-5', 7.5, '7,5 %'), ('BRIDGE-II-MIX, investigación', 29.1, '29,1 %')],
           40.0, 330, PURPLE,
           'Corea: revisión retrospectiva de historias citada en P974 (TB I, TB II y no especificado). BRIDGE-II-MIX: 2.811 '
           'episodios depresivos mayores, según el original (P35).',
           'fagmix')
    return it


# ================================================================== Wu et al. 2024: diagnóstico erróneo en China
def misdx24(n, part):
    _sync()
    it = _lamina(
        n, part, 'Bipolares que pasaban por unipolares en China (2024)', 'DIAGNÓSTICO DIFERENCIAL',
        'E · P973 (transversal, 1.463 pacientes, 8 centros, 2024) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('bpup'), pg_new('akben05')),
        'Tras el cribado clínico, la MINI halló un 14,5 % de TB entre los deprimidos tratados como TDM; el TB II se apartaba '
        'del TDM más que el TB I.',
        'Diseño y resultados (P973)',
        [('Muestra', '1.463 pacientes de 18 a 75 años en episodio depresivo, cribados entre 2012 y 2015 en ocho centros para un ensayo '
                     'de antidepresivos; se excluyeron los ya diagnosticados de TB y los que un psiquiatra investigador identificó.'),
         ('Hallazgo', 'Con la MINI (DSM-IV-TR), 58 tenían un TB I (4,0 %) y 154 un TB II (10,5 %); 1.251 (85,5 %) quedaron como TDM. '
                      'No se usaron la HCL-32 ni el MDQ.'),
         ('Perfil', 'Los TB eran más jóvenes y tenían más recurrencia, distimia, intentos de suicidio, psicosis y comorbilidad ansiosa; '
                    'los TB II, más agitación y menos insomnio, pérdida de peso y síntomas somáticos.'),
         ('Comparación', 'En el modelo multinomial no hubo predictores que separaran el TB I del TB II entre sí.'),
         ('Estado', 'Parcial. Transversal post hoc (E4); no recogió síntomas atípicos, edad de inicio, antecedente familiar ni rasgos '
                    'mixtos, y el grupo TB I es pequeño.', ESTADO['Parcial'])],
        'Regresión multinomial frente al TDM (P973, tabla 3)',
        [('Factor', 524), ('TB I: OR', 860), ('TB II: OR', 1000)],
        [['Recurrencia', '1,90', '2,07'],
         ['Intento de suicidio en la vida', '2,38', '1,58 (n. s.)'],
         ['Pérdida de peso', '0,36', '0,54'],
         ['Síntomas psicóticos', '2,54 (n. s.)', '2,86'],
         ['Agorafobia sin pánico', '1,88 (n. s.)', '3,28'],
         ['Insomnio tardío', '1,01 (n. s.)', '0,60'],
         ['Pánico actual', '4,59', '1,78 (n. s.)'],
         ['Sexo femenino', '0,54', '0,78 (n. s.)']],
        [dict(title='El TB II, más distinto', pill='E · P973', body=[
            'Frente al TDM, el TB II acumuló más diferencias que el TB I: más ansiedad social, ansiedad generalizada, TOC y trastornos '
            'de la conducta alimentaria, y menos síntomas vegetativos y somáticos.']),
         dict(title='Cifras inestables', pill='E · P973', body=[
            'El trastorno antisocial de la personalidad dio OR 11,53 en el TB I y 7,24 en el TB II, con intervalos de 1,31 a 101,29 '
            'y de 1,01 a 51,79: pocos casos y estimaciones muy imprecisas.']),
         dict(title='Lectura', pill='I', body=[
            'El 14,5 %% es un mínimo, porque el cribado clínico ya había retirado a los bipolares evidentes. Los síntomas atípicos '
            'faltan aquí; su relación con el TB II está en la p. %d.' % pg_new('akben05')])],
        'misdx24')
    _extra(it, 430, 'Diagnóstico tras la MINI entre los «unipolares» (P973)',
           [('TDM', 85.5, '85,5 %'), ('TB II', 10.5, '10,5 %'), ('TB I', 4.0, '4,0 %')],
           100.0, 330, TEAL,
           'n. s.: no significativo (p ≥ 0,05). OR > 1: más frecuente en el grupo bipolar que en el TDM.',
           'misdx24')
    return it


for _f in (akben05, fagmix, misdx24):
    _f.nofix = True

PLACE = [('2', 'akis06', akben05), ('4', 'mixtx', fagmix), ('5', 'bpup', misdx24)]
