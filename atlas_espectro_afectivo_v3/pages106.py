"""Atlas v4.28 · capítulo 2: concepto, historia y espectro con fuentes originales a texto completo (P933–P940, L28).

Cuatro láminas con la ficha común (pages48):
1. De la manía y la melancolía al espectro: la historia de la controversia (P933) y los dos sentidos del espectro (P934).
2. El espectro amplio y sus objeciones: las cifras de Akiskal (P935), la crítica de Ghaemi y Dalley (P936), las definiciones
   dispares (P937) y el diagnóstico pediátrico (L28).
3. Bipolar II½ y temperamento familiar: el subgrupo ciclotímico de EPIDEP (P938) y la transmisión del temperamento (P939).
4. La manía a lo largo de la vida: estructura factorial del MOODS-SR en 617 bipolares (P940).

Todas las cifras proceden del texto completo de cada original. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, OCHRE, TEAL

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== historia
def hist2(n, part):
    _sync()
    return _lamina(
        n, part, 'De la manía y la melancolía al espectro: historia de una controversia', 'NOSOLOGÍA · HISTORIA',
        'H · P933 (historia, 2012), P934 (editorial, 2007), P936 (2014) | I · el estado lo asigna el atlas | relación con pp. %d, %d y %d'
        % (pg_old(8), pg_old(12), pg_new('unityhet')),
        'Desde la Antigüedad, la medicina ha oscilado entre unir y separar la manía y la melancolía; el espectro actual reabre una '
        'discusión del siglo XIX.',
        'Lo que cuentan los originales',
        [('Antigüedad (P933)', 'Hipócrates tenía la manía y la melancolía por enfermedades distintas. Areteo de Capadocia (siglo II) '
                               'las describió en la misma persona a lo largo del tiempo, y Alejandro de Tralles (hacia 575) llamó a '
                               'la manía una forma más intensa de la melancolía.'),
         ('La disputa de 1854 (P933)', 'Baillarger presentó la locura de doble forma el 31 de enero y Falret la locura circular el 14 '
                                      'de febrero; Falret reclamó haberla enseñado una década antes. Ritti (1892) dio la precedencia '
                                      'a Baillarger y Pichot (2004), a Falret.'),
         ('Kraepelin (P933)', 'La 6.ª edición de su tratado (1899) reunió las formas periódicas y circulares en la locura '
                              'maníaco-depresiva, separada de la demencia precoz. En 1913 admitió que los estados mixtos y de '
                              'transición impiden una delimitación nítida.'),
         ('Dos sentidos del espectro (P934)', 'Uno de gravedad, de lo normal a lo psicótico, que en su versión más amplia incluye el '
                                             'temperamento ciclotímico y el trastorno límite; y otro proporcional, por la mezcla de '
                                             'depresión y manía: D, Dm, MD, Md y M, y sus formas menores d, md y m.'),
         ('Estado', 'Marco. Historia y propuesta conceptual (E6): ordenan el debate, pero no aportan datos de validez.', ESTADO['Marco'])],
        'Hitos del concepto',
        [('Fecha', 524), ('Hito', 620), ('Fuente', 1060)],
        [['Siglo II', 'Areteo: manía y melancolía en la misma persona a lo largo del tiempo.', 'P933'],
         ['1854', 'Baillarger (doble forma) y Falret (locura circular) ante la Academia de Medicina de París.', 'P933'],
         ['1877–1881', 'Hecker acuña «ciclotimia»; Mendel, «hipomanía».', 'P933'],
         ['1899', 'Kraepelin: locura maníaco-depresiva frente a demencia precoz.', 'P933'],
         ['1921', 'Kretschmer: temperamento ciclotímico, psicopatía cicloide y enfermedad maníaco-depresiva en un continuo.', 'P934'],
         ['1911–1957', 'Kleist y Leonhard separan las formas monopolares de las bipolares.', 'P933'],
         ['1966', 'Angst y Perris publican, por separado, la distinción entre unipolar y bipolar.', 'P933'],
         ['1976', 'Dunner y colaboradores describen el bipolar II.', 'P933'],
         ['1977–1981', 'Akiskal propone un espectro ciclotímico-bipolar; Klerman, un espectro de la manía.', 'P934'],
         ['1980', 'El DSM-III separa el trastorno bipolar de la depresión mayor por la polaridad.', 'P936'],
         ['1999', 'Akiskal y Pinto ordenan los tipos de ½ a IV; después se añaden V y VI.', 'P933']],
        [dict(title='Lo que se repite', pill='H · P933', body=[
            'Pratensis (1549) ya escribió que la mayoría de los médicos trataban la manía y la melancolía como un solo trastorno; Ritti '
            '(1892) contaba más de 50 subtipos de manía. Goldney concluye que la nosología vuelve en círculo al siglo XIX.']),
         dict(title='El argumento genético', pill='E · P933 · P934', body=[
            'En familias suecas, el 63 % de la covariación entre esquizofrenia y TB se debió a efectos genéticos aditivos comunes '
            '(Lichtenstein 2009, según P933). Angst sitúa el espectro del ánimo dentro del de las psicosis funcionales.']),
         dict(title='Lectura', pill='I', body=[
            'Las categorías son convenciones descriptivas, no entidades (Kendell, según P934). Angst advierte que el espectro se '
            'desacredita si se da por validada, sin datos genéticos ni de seguimiento, la inclusión de la personalidad ciclotímica o '
            'del trastorno límite.'])],
        'hist2')


# ================================================================== el espectro amplio y sus objeciones
def concobj(n, part):
    _sync()
    it = _lamina(
        n, part, 'El espectro amplio y sus objeciones: cifras, definiciones y valor predictivo', 'NOSOLOGÍA · ESPECTRO',
        'H · P935 (2007), P936 (2014), P937 (2002), L28 (2019) | I · el estado lo asigna el atlas | relación con pp. %d, %d y %d'
        % (pg_new('specfig'), pg_old(11), pg_old(12)),
        'El espectro amplio se apoya en encuestas con definiciones laxas y en principios clínicos de validación; sus críticos '
        'señalan el valor predictivo, las definiciones dispares y el riesgo de sobrediagnóstico.',
        'Argumentos a favor y en contra',
        [('A favor (P935, 2007)', 'Akiskal estima un espectro amplio de al menos el 5 % de la población y un 6 % más con temperamento '
                                  'ciclotímico: uno de cada diez tendría el trastorno o estaría en riesgo. En casi el 90 % de los '
                                  'bipolares II, la hipomanía dura 2 días o más.'),
         ('Retorno a Kraepelin (P936, 2014)', 'La locura maníaco-depresiva se definía por la recurrencia, con independencia de la '
                                             'polaridad; el DSM-III la partió por la polaridad. El espectro sería el TB más buena '
                                             'parte de la depresión mayor recurrente.'),
         ('Definiciones dispares (P937)', 'Para Piver y colaboradores, el bipolar III incluye la hipomanía con antidepresivos o la de '
                                          'menos de 4 días; Akiskal pone la breve en el bipolar II y reserva el III a la '
                                          'farmacológica (P935).'),
         ('Jóvenes (L28, 2019)', 'Los diagnósticos facturados de TB pediátrico se multiplicaron por 40, pero la prevalencia comunitaria '
                                 'ronda el 1–2 %; los autores describen a la vez sobrediagnóstico regional e infradiagnóstico.'),
         ('Estado', 'Parcial. Las cifras amplias proceden de revisiones de los autores del modelo (E6); ninguna definición del '
                    'espectro dispone de un patrón de referencia validado.', ESTADO['Parcial'])],
        'Prevalencia vital del espectro en muestras poblacionales (P935, tabla 2)',
        [('Estudio', 524), ('Ámbito', 800), ('%', 1050)],
        [['Regier y colaboradores, 1988', 'Estados Unidos', '1,3'],
         ['Kessler y colaboradores, 1994', 'Estados Unidos', '1,6'],
         ['Weissman y colaboradores, 1996', 'Varios países', '0,3–1,5'],
         ['Szádóczky y colaboradores, 1998', 'Hungría', '5,0'],
         ['Angst, 1998', 'Suiza (Zúrich)', '8,3'],
         ['Judd y Akiskal, 2003', 'Estados Unidos', '6,3'],
         ['Hirschfeld y colaboradores, 2003', 'Estados Unidos', '3,7']],
        [dict(title='Espectro no es labilidad', pill='E · P936', body=[
            'Ghaemi y Dalley separan el espectro del trastorno límite: autolesiones en el 60–70 % del límite frente al 0,9 % de los '
            'bipolares de la NCS; trauma sexual en el 50–70 % frente al 20–30 %; heredabilidad del TB por encima del 80 %.']),
         dict(title='Principios de validación', pill='H · P935', body=[
            'Fenomenología, comorbilidad, historia familiar, curso, edad de inicio, temperamento, viraje, ciclicidad, mixticidad y '
            'estacionalidad; los tres de más peso, según el autor, son la historia familiar, el temperamento y el viraje. Él mismo '
            'señala que la mayoría de las pruebas son suyas o de sus colaboradores.']),
         dict(title='Lectura', pill='I', body=[
            'Las cifras de la tabla van del 0,3 al 8,3 % porque cambian la definición y el método. Ghaemi llama «espectrofobia» a '
            'subir los umbrales; L28 recoge la crítica opuesta de promoción de enfermedades. Ambos errores se corrigen con tasas '
            'base y entrevista.'])],
        'concobj')
    _extra(it, 404, 'Valor predictivo positivo de un cribado según la tasa base (P936)',
           [('Tasa base 10 %, especificidad del 70–80 %', 50, '≈ 50 %'), ('Tasa base 10 %, especificidad > 95 %', 70, '≈ 70 %'),
            ('Tasa base 50 %', 90, '≈ 90 %')],
           100.0, 330, TEAL,
           'Simulaciones citadas por Ghaemi y Dalley. Con la misma prueba, un positivo informa mucho más en una consulta donde el '
           'espectro es frecuente que en población general (I).', 'concobj')
    return it


# ================================================================== bipolar II½ y temperamento familiar
def epidep2h(n, part):
    _sync()
    it = _lamina(
        n, part, 'Bipolar II½ y temperamento familiar: EPIDEP y familias bipolares (2005–2006)', 'ESPECTRO · TEMPERAMENTO',
        'E · P938 (EPIDEP, 490 pacientes, 2006), P939 (85 familias, 2005) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('specfig'), pg_old(12)),
        'El subgrupo más numeroso de EPIDEP es la depresión con temperamento ciclotímico; un estudio de familias apoya que algunos '
        'temperamentos se transmitan, aunque no todos en la dirección esperada.',
        'EPIDEP: el bipolar II½ (P938)',
        [('Diseño', '537 depresiones mayores en 15 centros franceses; 490 analizadas. Jerarquía: manía (I), ciclotimia con 10 o más '
                    'rasgos (II½), hipomanía espontánea (II), con antidepresivos (III), temperamento hipertímico (IV); el resto, '
                    'unipolar estricta.'),
         ('Gravedad', 'El II½ pidió ayuda antes (32 años, frente a 36–41) y tuvo más a menudo un retraso diagnóstico de más de 10 años '
                      '(46 frente a 21 % en la unipolar; p < 0,0001).'),
         ('Viraje', 'En la fase prospectiva viraron el 23 % del II½, el 15 % del II y el 39 % del III.'),
         ('Discrepancia', 'El resumen atribuye carga familiar bipolar a todos los subgrupos blandos salvo el IV; en la tabla 7 '
                          '(10, 13, 14, 0 y 3 %), el análisis global no fue significativo.'),
         ('Estado', 'Parcial. Muestra clínica, clínicos no ciegos y análisis exploratorio con muchas variables; financiación de '
                    'Sanofi-Synthélabo (E4).', ESTADO['Parcial'])],
        'Perfil de los subgrupos blandos (P938, tablas 1, 2 y 7)',
        [('Subgrupo', 524), ('n (%)', 680), ('Intentos de suicidio', 820), ('Familiar con TB', 990)],
        [['TB II½', '164 (33,5 %)', '47 %', '10 %'],
         ['TB II', '61 (12,4 %)', '33 %', '13 %'],
         ['TB III', '28 (5,7 %)', '46 %', '14 %'],
         ['TB IV', '22 (4,5 %)', '14 %', '0 %'],
         ['Unipolar estricta', '174 (35,5 %)', '26 %', '3 %']],
        [dict(title='Temperamento en familias', pill='E · P939', body=[
            '85 familias bipolares (383 familiares) y 63 controles, con TEMPS-A y TCI-125. Se cumplió el gradiente esperado, del TB a '
            'la depresión mayor, los familiares sanos y los controles, en las escalas distímica, ciclotímica, irritable y ansiosa.']),
         dict(title='Lo inesperado', pill='E · P939', body=[
            'En la escala hipertímica, los controles puntuaron más alto que los tres grupos familiares. Familiares sanos y controles '
            'solo se distinguieron en esa escala y en el factor ansioso o reactivo.']),
         dict(title='Lectura y límites', pill='I', body=[
            'Ambos estudios apoyan que el temperamento forme parte del fenotipo, con muestras clínicas o familiares, controles por '
            'anuncio y TB I y II agrupados. El temperamento hipertímico como forma del espectro (TB IV) no recibe apoyo familiar en '
            'ninguno de los dos.'])],
        'epidep2h')
    _extra(it, 342, 'Intentos de suicidio a lo largo de la vida (P938; p = 0,0002)',
           [('TB II½', 47, '47 %'), ('TB II', 33, '33 %'), ('TB III', 46, '46 %'), ('TB IV', 14, '14 %'), ('Unipolar estricta', 26, '26 %')],
           60.0, 330, PURPLE,
           'El TB I (41 pacientes, 8,4 %) no entra en la comparación de los subgrupos blandos. Los autores proponen sustituir la '
           'etiqueta de trastorno límite por la de bipolar II½: es su opinión, no un resultado del estudio (E6).', 'epidep2h')
    return it


# ================================================================== estructura de la manía a lo largo de la vida
def manstruct(n, part):
    _sync()
    it = _lamina(
        n, part, 'La manía a lo largo de la vida: cinco dimensiones en 617 bipolares (2009)', 'ESPECTRO · DIMENSIONES',
        'E · P940 (617 pacientes, Pisa y Pittsburgh, 2009) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(10), pg_new('unityhet')),
        'Un autoinforme de síntomas y rasgos maníacos a lo largo de la vida separa una activación psicomotora central, una euforia '
        'pura y dos componentes mixtos.',
        'Diseño (P940)',
        [('Muestra', '617 bipolares (447 TB I; 170 TB II o no especificado) de cuatro estudios de EE. UU. e Italia; el 62 % estaba '
                     'eutímico al evaluarse.'),
         ('Instrumento', '68 ítems maníacos y de ritmicidad del MOODS-SR, presentes o ausentes durante al menos 3–5 días en la vida, '
                         'incluidos rasgos y síntomas aislados.'),
         ('Análisis', 'Factorial clásico con correlaciones tetracóricas: nueve factores, el 56,4 % de la varianza. Bifactorial con '
                      'teoría de respuesta al ítem: cinco factores ajustaron mejor que un modelo unidimensional (p < 0,001).'),
         ('Estado', 'Parcial. Estructura obtenida en una sola muestra con un instrumento retrospectivo, sin ítems depresivos (E4).',
          ESTADO['Parcial'])],
        'Los cinco factores retenidos (P940, tabla 3)',
        [('Factor', 524), ('Ítems con más carga', 700), ('Componente', 1010)],
        [['Activación psicomotora', 'Muchos pensamientos a la vez (0,84), pensamiento acelerado (0,78), siempre activo (0,73)',
          'Pura'],
         ['Euforia', 'Juegos de palabras (0,76), sentido del humor (0,68), muchos chistes (0,57)', 'Pura'],
         ['Inestabilidad mixta', 'Cambio de pareja sexual (0,78), ignorar las normas sociales (0,66), más interés sexual (0,64)',
          'Mixta'],
         ['Irritabilidad mixta', 'Ánimo irritable o elevado con una enfermedad médica (0,68) o con medicación (0,64)', 'Mixta'],
         ['Espiritualidad, misticismo y psicoticismo', 'Espiritual o místico (0,75), visiones (0,71), acceso directo a la verdad '
                                                       '(0,70)', 'Puente']],
        [dict(title='Activación antes que euforia', pill='E · P940', body=[
            'La activación psicomotora se correlacionó con todos los demás factores, y en ella cargaron cinco de los nueve ítems que '
            'reflejan criterios DSM-IV de manía. Tener más energía con menos sueño formó parte de este factor.']),
         dict(title='Lo mixto como rasgo', pill='E · H · P940', body=[
            'La inestabilidad y la irritabilidad mixtas recuerdan el temperamento ciclotímico de Kretschmer. Los autores señalan que '
            'el DSM-IV y la CIE-10 dan poco peso al ánimo irritable en el diagnóstico de la manía.']),
         dict(title='Lectura y límites', pill='I', body=[
            'Que un factor no se retenga no lo saca del espectro: creatividad, autoestima y sociabilidad se correlacionaban tanto con '
            'el factor general que no se separaron. Faltan las manías graves de hospital, que el autoinforme no recoge.'])],
        'manstruct')
    _extra(it, 418, 'Ítems más y menos frecuentes en los 617 pacientes (P940, tabla 2)',
           [('Persistentemente bien o eufórico', 87.6, '87,6 %'), ('Discutidor u hostil', 85.7, '85,7 %'),
            ('Experiencias místicas o visiones', 20.6, '20,6 %'), ('Oír voces inspiradoras', 11.7, '11,7 %')],
           100.0, 330, OCHRE,
           'Los pacientes evaluados en episodio agudo puntuaron más alto en cuatro de los cinco factores; los autores lo atribuyen a '
           'una enfermedad más grave y no a un sesgo de estado (I).', 'manstruct')
    return it


for _f in (hist2, concobj, epidep2h, manstruct):
    _f.nofix = True

PLACE = [('2', 8, hist2), ('2', 'specfig', concobj), ('2', 'tempclin', epidep2h), ('2', 'unityhet', manstruct)]
