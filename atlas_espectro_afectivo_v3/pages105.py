"""Atlas v4.26 · capítulo 2: nosología del espectro bipolar con fuentes originales a texto completo (P926–P932).

Tres láminas con la ficha común (pages48):
1. Del concepto a la cifra: las revisiones de Akiskal (1996, 2000) y el estudio francés EPIDEP (2006), con su reparto de
   prototipos, frente a las cifras poblacionales con entrevista estructurada (NCS-R y encuesta mundial de la OMS).
2. Cribar y entrevistar: la validación de la CIDI 3.0 frente a la SCID en la NCS-R (2006) y el metaanálisis de cribado (2015).
3. Un espectro o varios síndromes: los límites categoriales (1992), el espectro blando (2002), la heredabilidad en gemelos (2008)
   y las diferencias entre los tipos I y II (2022).

Todas las cifras proceden del texto completo de cada artículo (P926–P932) o de claves ya verificadas del atlas. El estado de
cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages41 import para
import layout31 as L
from layout31 import text, hbars, NAVY, GRAY, TEAL, PURPLE, OCHRE

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def _extra(it, top, head, rows, vmax, width, color, note, where, pitch=17.5):
    """Barras y texto bajo la tabla del panel derecho (524–1123); avisa si el texto rebasa el panel."""
    it.append(text(524, top, head, 'Roboto-Bold', 10.6, NAVY))
    hbars(it, 524, top + 26, pitch, rows, vmax, width / vmax, 210, color=color, lsize=9.8, vsize=9.6)
    y = para(it, 524, top + 26 + pitch * len(rows) + 10, note, 590, size=9.8, lead=13.0, color=GRAY)
    if y > 550:
        L.WARN.append('%s: texto bajo la tabla hasta %.0f' % (where, y))


# ================================================================== del concepto a la cifra
def specfig(n, part):
    _sync()
    it = _lamina(
        n, part, 'Espectro bipolar: del concepto a la cifra (1996–2011)', 'NOSOLOGÍA · ESPECTRO',
        'H · P926 (1996), P927 (2000) | E · P928 (EPIDEP, 493 pacientes, 2006), P929 (2006), P155 (2007), P196 (2011) | I · el estado '
        'lo asigna el atlas | relación con pp. %d, %d y %d' % (pg_old(9), pg_old(10), pg_new('crdcbp')),
        'Akiskal amplió el espectro con revisiones de experto y lo midió en consultas francesas; las encuestas con entrevista '
        'estructurada dan una cifra varias veces menor.',
        'La propuesta y sus cifras',
        [('Tesis (P926, 1996)', 'Entre la psicosis maníaco-depresiva y la depresión unipolar estricta hay un espectro amplio. El DSM-IV '
                                'recoge el TB II con hipomanía espontánea, pero no la hipomanía que irrumpe en la depresión ni los '
                                'temperamentos ciclotímico e hipertímico.'),
         ('Cifras de la revisión de 2000 (P927)', 'Prevalencia de al menos el 5 %, frente al 1 % clásico; mixtos en el 40 % de los '
                                                  'bipolares a lo largo de la vida; hipomanías de 1 a 3 días; el espectro amplio '
                                                  'abarcaría del 30 al 55 % de las depresiones mayores.'),
         ('Umbral de duración', 'La duración modal de la hipomanía sería de 2 días (P932, 2002); el DSM-IV exige 4. EPIDEP aceptó 2 '
                                'días, porque medir la duración en retrospectiva es difícil (P928).'),
         ('Estado', 'Parcial. Las cifras amplias proceden de revisiones de experto (E6) y de una muestra clínica sin evaluación '
                    'ciega (E4); en población general, con entrevista estructurada, el espectro mide del 2,4 al 4,4 %.',
          ESTADO['Parcial']),
         ('Antecedente', 'Los autores enlazan sus datos con Falret y Baillarger (1854): la locura circular, frecuente en la comunidad, '
                         'y episodios de solo 2 días (P928).')],
        'EPIDEP (P928, 2006): 493 depresiones mayores, 15 centros franceses',
        [('Prototipo', 524), ('Definición operativa en el estudio', 676), ('%', 1050)],
        [['TB I', 'Antecedente de manía; proporción estable desde la primera visita.', '8,4 %'],
         ['TB II', 'Hipomanía espontánea, sin temperamento ciclotímico.', '12,4 %'],
         ['TB II½', 'Depresión con temperamento ciclotímico (10 o más rasgos).', '33,5 %'],
         ['TB III', 'Hipomanía solo con antidepresivos, sin temperamento ciclotímico.', '5,7 %'],
         ['TB IV', 'Depresión sobre temperamento hipertímico, sin hipomanía franca.', '4,5 %'],
         ['Unipolar estricta', 'Diagnóstico de exclusión: el resto de las depresiones mayores.', '35,5 %']],
        [dict(title='Lo que cambia con el sondeo', pill='E · P928', body=[
            'En la primera visita, el juicio clínico asignó el TB II al 20 %; un mes después, con búsqueda sistemática de hipomanía de '
            '2 días o más y sin excluir la asociada a antidepresivos, al 39 %. El TB II tuvo más antecedentes familiares bipolares '
            'que la unipolar (14,0 frente a 3,2 %).']),
         dict(title='Clínica frente a población', pill='E · P155 · P196 · P929', body=[
            'En la NCS-R, con entrevista estructurada, el espectro vital fue del 4,4 % (TB I 1,0 %, TB II 1,1 %, subumbral 2,4 %; '
            'P155, 2007; P929, 2006). En 61.392 adultos de 11 países, del 2,4 % (0,6, 0,4 y 1,4 %; P196, 2011). EPIDEP da el 64,5 % '
            'de las depresiones mayores en consulta.']),
         dict(title='Lectura y límites', pill='I', body=[
            'Las tres cifras no se contradicen: miden poblaciones y definiciones distintas. EPIDEP asignó los subtipos a posteriori, '
            'sus clínicos no podían ser ciegos y lo financió Sanofi con una beca sin restricciones. Para la frecuencia en población '
            'prevalecen las encuestas (E4).'])],
        'specfig')
    _extra(it, 366, 'Reparto de las 493 depresiones mayores (P928)',
           [('TB I', 8.4, '8,4 %'), ('TB II', 12.4, '12,4 %'), ('TB II½ (ciclotímica)', 33.5, '33,5 %'),
            ('TB III (con antidepresivos)', 5.7, '5,7 %'), ('TB IV (hipertímica)', 4.5, '4,5 %'), ('Unipolar estricta', 35.5, '35,5 %')],
           40.0, 330, PURPLE,
           'Según los autores, la inclusión de hipomanías breves, casi siempre con ciclotimia, explica la mayor parte de la ampliación. '
           'Frente a la unipolar, la depresión del TB II tuvo más activación psicomotora (87 frente a 77 %), culpa (61 frente a 49 %) e '
           'ideas de suicidio (66 frente a 56 %).', 'specfig')
    return it


# ================================================================== validez de la entrevista y del cribado
def cidival(n, part):
    _sync()
    it = _lamina(
        n, part, 'Cribar y entrevistar: cuánto acierta cada instrumento (2006–2015)', 'ESPECTRO · MÉTODO',
        'E · P929 (NCS-R, reentrevista ciega con la SCID, 2006) | E · P569 (metaanálisis, 2015) | I · el estado lo asigna el atlas | '
        'relación con pp. %d y %d' % (pg_new('epicross'), pg_old(43)),
        'Las encuestas de las páginas anteriores dependen de entrevistas estructuradas; su acierto es alto en el bipolar I y en el '
        'espectro en conjunto, y menor en el bipolar II y en lo subumbral.',
        'Validación de la CIDI 3.0 (P929, 2006)',
        [('Diseño', 'Muestra representativa de hogares de EE. UU. (NCS-R, n = 9.282). Los diagnósticos de la CIDI se compararon con '
                    'una reentrevista clínica ciega con la SCID para pacientes no psiquiátricos.'),
         ('Prevalencia', 'La CIDI no sobrestimó frente a la SCID: espectro vital del 4,4 %. Los autores la consideran probablemente '
                         'conservadora, porque la SCID es poco sensible a lo subumbral.'),
         ('Cribados breves', 'Las escalas breves derivadas de la CIDI detectaron del 67 al 96 % de los casos verdaderos, con un valor '
                             'predictivo positivo del 31 al 52 %.'),
         ('Estado', 'Apoyada en el TB I y en el espectro agregado; parcial en el TB II y en lo subumbral, donde menos de seis de cada '
                    'diez positivos se confirman.', ESTADO['Apoyada'])],
        'Concordancia con la entrevista clínica y acierto del cribado',
        [('Diagnóstico o instrumento', 524), ('Resultado', 720), ('Estado', 1050)],
        [['TB I (CIDI)', 'AUC 0,99 · κ 0,88 · VPP 0,79 · VPN 1,0 (P929)', 'Apoyada'],
         ['TB II o subumbral, juntos', 'AUC 0,96 · κ 0,88 · VPP 0,85 · VPN 0,99 (P929)', 'Apoyada'],
         ['Espectro: TB I, II o subumbral', 'AUC 0,99 · κ 0,94 · VPP 0,88 · VPN 1,0 (P929)', 'Apoyada'],
         ['TB II por separado', 'AUC 0,83 · κ 0,50 · VPP 0,41 · VPN 0,99 (P929)', 'Parcial'],
         ['Subumbral por separado', 'AUC 0,73 · κ 0,51 · VPP 0,58 · VPN 0,99 (P929)', 'Parcial'],
         ['HCL-32 (cribado)', 'Sensibilidad 81 % y especificidad 67 % (P569, 2015)', 'Parcial'],
         ['MDQ en atención primaria', 'Sensibilidad 43 % y especificidad 95 % (P569, 2015)', 'Parcial']],
        [dict(title='Por qué el TB II acierta menos', pill='E · P929 | I', body=[
            'Juntos, el TB II y lo subumbral concuerdan bien con la SCID (κ 0,88); por separado, no (κ 0,50 y 0,51). La entrevista '
            'detecta la hipomanía, pero distingue peor si alcanzó el umbral de duración y de síntomas, que se reconstruye en '
            'retrospectiva (I).']),
         dict(title='Cribar no es diagnosticar', pill='E · P569 · P929', body=[
            'Un cribado positivo obliga a entrevistar: con valores predictivos del 31 al 52 %, la mitad o más de los positivos no '
            'tienen el trastorno. En atención primaria, el MDQ detecta el 43 % de los casos: un resultado negativo no lo descarta.']),
         dict(title='Lectura y límites', pill='I', body=[
            'La referencia, la SCID, también es imperfecta y tiende a perder lo subumbral. Las cifras de la p. %d, con '
            'entrevistadores legos, deben leerse con estos aciertos: fiables para el TB I, conservadoras para el resto del '
            'espectro.' % pg_new('epicross')])],
        'cidival')
    _extra(it, 386, 'Acuerdo con la SCID, kappa (P929): 1 es el acuerdo perfecto',
           [('TB I', 0.88, '0,88'), ('TB II o subumbral, juntos', 0.88, '0,88'), ('Espectro completo', 0.94, '0,94'),
            ('TB II por separado', 0.50, '0,50'), ('Subumbral por separado', 0.51, '0,51')],
           1.0, 330, TEAL,
           'El AUC mide la discriminación global; el kappa, el acuerdo corregido por el azar, y el VPP, la proporción de positivos '
           'confirmados. Con un VPN de 0,99 a 1,0, un resultado negativo de la CIDI casi descarta el trastorno en población general, '
           'donde es poco frecuente (I).', 'cidival')
    return it


# ================================================================== un espectro o varios síndromes
def unityhet(n, part):
    _sync()
    it = _lamina(
        n, part, 'Un espectro o varios síndromes: fronteras, herencia y diferencias (1992–2022)', 'NOSOLOGÍA · DEBATE',
        'H · P931 (1992), P932 (2002) | E · P930 (gemelos, 2008), P848 (1.377 pacientes, 2022), P714 (2019) | I · el estado lo asigna '
        'el atlas | relación con pp. %d, %d y %d' % (pg_new('bp2debate'), pg_old(27), pg_old(105)),
        'Cuatro respuestas a la misma pregunta con métodos distintos: el análisis de las fronteras, la clínica del temperamento, '
        'los gemelos y la comparación de tipos.',
        'Cuatro respuestas, cuatro métodos',
        [('Límites del diagnóstico categorial (P931, 1992)', 'Los criterios del TB son en general razonables; los problemas mayores '
                                                            'son las manías futuras en la depresión unipolar, el esquizoafectivo '
                                                            'bipolar y el trastorno límite con oscilaciones del ánimo.'),
         ('Espectro blando (P932, 2002)', 'La inestabilidad ciclotímica sería el hilo común alrededor del TB II; muchos diagnósticos de '
                                          'trastorno límite serían TB II ciclotímicos. «Espectro» no equivale a un continuo de '
                                          'casos subumbrales.'),
         ('Una sola vulnerabilidad (P930, 2008)', 'En gemelos noruegos, la heredabilidad fue similar con definiciones estrechas y '
                                                  'amplias, sin efecto del ambiente compartido.'),
         ('Dos síndromes (P848, 2022)', 'El TB II difiere del TB I en curso, síntomas y funcionamiento (p. %d).' % pg_new('bp2debate')),
         ('Estado', 'Sin resolver: la herencia apoya la unidad y la clínica muestra diferencias de curso; ningún estudio aporta un '
                    'validador que separe los tipos.', ESTADO['Sin probar'])],
        'Heredabilidad del espectro según la definición',
        [('Estudio y definición', 524), ('Resultado', 760), ('Nivel', 1050)],
        [['Noruega, gemelos · TB I (P930)', 'Heredabilidad 0,73', 'E4'],
         ['Noruega · TB I + TB II (P930)', 'Heredabilidad 0,77', 'E4'],
         ['Noruega · TB I + TB II + ciclotimia (P930)', 'Heredabilidad 0,71; ambiente compartido no detectable', 'E4'],
         ['Suecia, 92.408 gemelos · TB (P714, 2019)', 'Heredabilidad 60,4 % [50,3–70,5]', 'E4'],
         ['Suecia, familias · TB (P104, 2015)', 'Heredabilidad 58 %', 'E4']],
        [dict(title='Lo que muestran los gemelos', pill='E · P930', body=[
            'Las concordancias fueron mayores en los monocigóticos para cada diagnóstico y hubo concordancia cruzada entre TB I, TB II '
            'y ciclotimia. Los autores concluyen que las tres formas expresan una vulnerabilidad genética común.']),
         dict(title='Límites del estudio de 2008', pill='E · P930 | I', body=[
            'Los probandos procedían de registros hospitalarios y ambulatorios, no de la población; el mismo entrevistador evaluó casi '
            'siempre a los dos gemelos, y la potencia de algunos subanálisis fue escasa. Las cifras suecas usan otra muestra y otra '
            'definición.']),
         dict(title='Lectura clínica', pill='I', body=[
            'Una herencia común no impide que el curso difiera entre tipos, y unas diferencias de curso no prueban causas distintas. '
            'Para el clínico, el tipo orienta el seguimiento; para el investigador, la frontera sigue abierta (P931).'])],
        'unityhet')
    _extra(it, 340, 'Heredabilidad estimada, en porcentaje',
           [('Noruega · TB I', 73, '73 %'), ('Noruega · TB I + II', 77, '77 %'), ('Noruega · TB I + II + ciclotimia', 71, '71 %'),
            ('Suecia · gemelos', 60.4, '60,4 %'), ('Suecia · familias', 58, '58 %')],
           100.0, 330, OCHRE,
           'Las cinco cifras son del mismo orden, pero no se comparan entre sí: las noruegas usan criterios DSM-III-R y probandos de '
           'registros clínicos; las suecas, registros nacionales (P714, P104). Una heredabilidad alta describe la variación en una '
           'población, no el riesgo de una persona.', 'unityhet')
    return it


for _f in (specfig, cidival, unityhet):
    _f.nofix = True

PLACE = [('2', 9, specfig), ('2', 'epicross', cidival), ('2', 'crdcbp', unityhet)]
