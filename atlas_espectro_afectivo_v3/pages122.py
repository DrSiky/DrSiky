"""Atlas v4.44 · psicopatología de la manía, lote 5: fenomenología e historia (P1007–P1010).

Tres láminas con la ficha común (pages48):
1. La manía de Kurt Schneider en el estudio de Colonia (P1008 y P1009, 1988), cap. 1, tras las cinco dimensiones.
2. Los otros en la manía, la melancolía y la esquizofrenia (P1010, 2015), cap. 1, en el mundo vivido.
3. El espectro de las elaciones de Klerman (P1007, 1981), cap. 2, tras Kraepelin y sus críticos.

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Marneros et al. 1988 (dos artículos)
def schn88(n, part):
    _sync()
    it = _lamina(
        n, part, 'La manía de Kurt Schneider: Colonia, 1950–1979 (1988)', 'MANÍA · FENOMENOLOGÍA',
        'E · P1008 y P1009 (107 manías frente a 1.208 esquizofrenias, historias de 1950–1979, 1988) | I · el estado lo asigna el '
        'atlas | relación con pp. %d y %d' % (pg_new('sato02'), pg_new('psicoman')),
        'Con un concepto estrecho, la manía es un síndrome afectivo, psicomotor y del pensamiento formal; lo psicótico es raro.',
        'Diseño y síntomas (P1008)',
        [('Diseño', 'Estudio de Colonia: 4.157 ingresos de la clínica universitaria entre 1950 y 1979, diagnosticados con los '
                    'criterios de Schneider; 107 manías frente a 1.208 esquizofrenias, protocolo de 190 ítems y sistema AMDP.'),
         ('Afecto', 'Euforia en el 72 %, irritabilidad en el 56 %, autoconfianza exagerada en el 36 % e inquietud interior en el '
                    '29 %.'),
         ('Impulso', 'Aumento del impulso psicomotor en el 67 %, inquietud motora en el 56 % y logorrea en el 50 %; fuga de ideas '
                     'en el 57 % e incoherencia en el 12 %.'),
         ('Psicosis', 'Delirios en el 11 % (de grandeza 7 %, de referencia 3 %), todos congruentes con el ánimo; ninguna '
                      'alucinación, ningún trastorno del yo y ningún síntoma de primer rango.'),
         ('Estado', 'Parcial. Revisión retrospectiva de historias; una manía estrecha frente a una esquizofrenia amplia explica '
                    'en parte la rareza de los síntomas productivos.', ESTADO['Parcial'])],
        'Rasgos no psicopatológicos frente a la esquizofrenia (P1009)',
        [('Rasgo', 524), ('Manía (107)', 820), ('Esq. (1.208)', 1000)],
        [['Varones', '59 %', '33 %'],
         ['Primer ingreso después de los 40 años', '49 %', '33 %'],
         ['Solteros', '29 %', '45 %'],
         ['Casados', '58 %', '43 %'],
         ['Estudios universitarios', '28 %', '6 %'],
         ['Altos cargos administrativos', '19 %', '2 %']],
        [dict(title='Cuatro subgrupos', pill='E · P1008', body=[
            'Mixta (euforia con otros síntomas destacados) 76 %; irritable, sin euforia, 15 %; de fuga de ideas, sin euforia ni '
            'irritabilidad, 5 %; megalomaníaca, rara. Las formas confusional y frenética de Zeh les parecen inestables.']),
         dict(title='Ajuste previo', pill='E · P1009', body=[
            'Más estudios, mejores empleos y más matrimonios que en la esquizofrenia; los autores lo atribuyen a un mejor ajuste '
            'premórbido y no a la edad de inicio.']),
         dict(title='Lectura', pill='I', body=[
            'El 11 %% de delirios con criterios de Schneider contrasta con el 64,7 %% de rasgos psicóticos con criterios RDC '
            '(P1000, p. %d): la frecuencia de la psicosis maníaca depende del concepto.' % pg_new('psicoman')])],
        'schn88')
    _extra(it, 405, 'Síntomas más frecuentes en 107 manías de Schneider, en % (P1008)',
           [('Euforia', 72, '72'), ('Aumento del impulso psicomotor', 67, '67'), ('Fuga de ideas', 57, '57'),
            ('Irritabilidad', 56, '56'), ('Logorrea', 50, '50'), ('Delirios', 11, '11')],
           80, 330, RED,
           'Síntomas registrados con el sistema AMDP a partir de las historias clínicas.',
           'schn88', pitch=14.5)
    return it


# ================================================================== Sass y Pienkos 2015
def sassint(n, part):
    _sync()
    it = _lamina(
        n, part, 'Los otros en la manía, la melancolía y la esquizofrenia (2015)', 'MANÍA · FENOMENOLOGÍA',
        'H · E · P1010 (fenomenología comparativa: literatura clásica y relatos en primera persona, 2015) y P1499 (2015) | E · P1498 (1973) | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('fenother'), pg_new('fenbody')),
        'El maníaco busca fundirse con los otros sin miedo a perderse; el esquizofrénico teme esa fusión y el melancólico no la alcanza.',
        'Método y hallazgos (P1010)',
        [('Método', 'Fenomenología comparativa de tipos ideales (Weber): psiquiatría fenomenológica clásica y actual y relatos '
                    'en primera persona, en tres tiempos: diferencias, afinidades y distinciones más finas.'),
         ('Diferencias', 'Esquizofrenia: pérdida del contacto vital (Minkowski) y de la evidencia natural (Blankenburg). '
                         'Melancolía: sobreidentificación con los roles. Manía: sociabilidad exagerada y superficial (Binswanger).'),
         ('Afinidades', 'La fusión maníaca (telepatía y comunión con lo creado en el relato de Custance) recuerda al '
                        'transitivismo; la paranoia aparece en las tres, y la distancia extrema une esquizofrenia y melancolía.'),
         ('Distinciones', 'En la manía la evidencia natural se conserva o se exagera; la conducta antinómica puede ocultar una '
                          'convencionalidad profunda («typus maniacus» de Tatossian: se rebela contra las normas que el melancólico acata).'),
         ('Estado', 'Parcial. Ensayo teórico sin muestra ni medidas; los propios autores piden contrastar sus hipótesis con '
                    'estudios empíricos.', ESTADO['Parcial'])],
        'Experiencia de los otros, según tipos ideales (P1010)',
        [('Dimensión', 524), ('Manía', 700), ('Melancolía', 860), ('Esq.', 1010)],
        [['Relación buscada', 'Comunión', 'Anhelada', 'Retirada'],
         ['Fusión con el otro', 'Deseada', 'Inalcanzable', 'Temida'],
         ['Evidencia natural', 'Conservada', 'Se pierde', 'Perdida'],
         ['Normas sociales', 'Rebeldía', 'Sumisión', 'Extrañeza'],
         ['Paranoia', 'Ser envidiado', 'Culpa', 'Ontológica'],
         ['Tiempo social', 'Lento', 'Acelerado', 'Desorganizado']],
        [dict(title='Kraus', pill='H · P1010', body=[
            'Muchos bipolares que en la manía se muestran antinómicos son hipernómicos en la depresión: la misma relación con la '
            'norma, invertida.']),
         dict(title='Datos', pill='E · P1010', body=[
            'El habla maníaca es más predecible que la esquizofrénica y menos que la depresiva; en el reconocimiento de '
            'emociones faciales, los maníacos fallan más que los controles y menos que los esquizofrénicos.']),
         dict(title='Lectura', pill='I', body=[
            'Cuadro de tipos ideales, no de casos: orienta la entrevista ante una psicosis aguda, junto a la observación en '
            'planta (p. %d).' % pg_new('spot')])],
        'sassint')
    _extra(it, 405, 'Delirios en maníacos, según la serie citada en P1010 (Taylor y Abrams, 1973), en %',
           [('Delirios de grandeza', 60, '60'), ('Delirios paranoides', 42, '42')],
           70, 330, PURPLE,
           'Muchos pacientes tenían ambos; en la manía, la persecución suele derivar de sentirse especial o envidiado.',
           'sassint', pitch=14.5)
    return it


# ================================================================== Klerman 1981
def klerman81(n, part):
    _sync()
    it = _lamina(
        n, part, 'El espectro de las elaciones: Klerman (1981)', 'ESPECTRO · HISTORIA',
        'H · P1007 (editorial de opinión, 1981) y P42 (manía secundaria, 1978) | I · el estado lo asigna el atlas | relación con '
        'pp. %d y %d' % (pg_new('kraepcrit'), pg_new('hist2')),
        'De la alegría normal a la manía confusional: un continuo de elaciones y seis tipos de trastorno bipolar.',
        'Contexto y propuestas (P1007)',
        [('Contexto', 'Editorial del vigésimo aniversario de Comprehensive Psychiatry, escrito por el director de la ADAMHA; '
                      'sitúa el origen de la era psicofarmacológica en el litio de Cade (1949) y no en la clorpromazina.'),
         ('Motores', 'El litio y sus ensayos controlados, el renacer de la psicopatología, la distinción unipolar-bipolar de '
                     'Leonhard (1962) y la epidemiología: prevalencia vital del 1,2 % de manía, hipomanía y TB (1978).'),
         ('Umbral', 'Hipomanía y manía se separan por convención por la pérdida del juicio de realidad; entre el 15 y el 25 % de '
                    'los maníacos tiene alucinaciones o delirios con excitación, la manía confusional (delirious mania) del siglo XIX.'),
         ('Manía secundaria', 'Con Krauthammer (P42): síndrome de causas múltiples, como la hipertensión o el parkinsonismo; '
                              'esteroides, IMAO, L-dopa, trastornos metabólicos, infecciones, neoplasias y epilepsia.'),
         ('Estado', 'Parcial. Opinión de experto sin datos propios; varias propuestas anticipan el espectro bipolar posterior.',
          ESTADO['Parcial'])],
        'Espectro de las elaciones (P1007, tabla 1)',
        [('Estado y rasgos', 524), ('Intervención propuesta', 900)],
        [['Normal: felicidad, placer, alegría', 'Ninguna'],
         ['Neurótica: personalidad ciclotímica', 'Psicoterapia'],
         ['Hipomaníaca: no psicótica', 'Psicoterapia, litio'],
         ['Maníaca: juicio alterado, delirios', 'Litio'],
         ['Confusional: hostil, destructiva, paranoide', 'Antipsicóticos, litio']],
        [dict(title='Seis tipos', pill='H · P1007', body=[
            'I manía; II hipomanía; III viraje con tricíclicos (un 10 % de 3.923 pacientes, según Bunney); IV personalidad '
            'ciclotímica; V depresión con familia bipolar; VI manía sin depresión.']),
         dict(title='Episodio y trastorno', pill='H · P1007', body=[
            'La manía es un estado; el trastorno bipolar, una enfermedad longitudinal que puede mostrar también fobias o abuso '
            'de alcohol, como el infarto dentro de la cardiopatía arteriosclerótica.']),
         dict(title='Lectura', pill='I', body=[
            'La elación neurótica, egosintónica y que rara vez consulta, y el tipo III anticipan la hipomanía subumbral y el '
            'viraje farmacológico (p. %d); el tipo VI, la manía unipolar (p. %d).' % (pg_new('subthr99'), pg_new('umhist'))])],
        'klerman81')
    _extra(it, 405, 'Duración mínima del episodio maníaco, en semanas (P1007, tabla 2)',
           [('DSM-III (1980)', 1, '1'), ('Criterios RDC (1978)', 1, '1'), ('Criterios de Feighner (1972)', 2, '2')],
           3, 330, NAVY,
           'Los tres piden ánimo elevado o irritable y tres síntomas; el DSM-III, cuatro si solo hay irritabilidad, y los RDC '
           'añaden un criterio de gravedad.',
           'klerman81', pitch=14.5)
    return it


for _f in (schn88, sassint, klerman81):
    _f.nofix = True

PLACE = [('1', 'gpinto03', schn88), ('1', 'fenother', sassint), ('2', 'kraepcrit', klerman81)]
