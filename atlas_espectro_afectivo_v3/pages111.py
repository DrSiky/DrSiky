"""Atlas v4.33 · capítulo 2: TB I frente a TB II, lote 1 (P965–P968; P846).

Tres láminas con la ficha común (pages48):
1. Las respuestas de 2019 a «El TB II es un mito»: Nierenberg y Vieta (P967, P968; P846).
2. Por qué el DSM separa mal el TB I del TB II: la revisión de Parker y Fletcher (P965).
3. Rasgos diferenciales entre TB I y TB II en Barcelona (P966, 1997).

Todas las cifras proceden del texto completo de cada original; las que una revisión toma de otros estudios se atribuyen como
«según P965». El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== respuestas a «el TB II es un mito»
def bp2reply(n, part):
    _sync()
    it = _lamina(
        n, part, 'El TB II no es un mito: las dos respuestas de 2019', 'NOSOLOGÍA · DEBATE',
        'E · P967 y P968 (comentarios, 2019); H · P846 (2019); H · P1372 (2010) | I · el estado lo asigna el atlas | relación con '
        'pp. %d y %d'
        % (pg_new('bp2debate'), pg_new('dsmicd11')),
        'En el mismo número de la revista en que Malhi llamó mito al TB II, Nierenberg y Vieta respondieron: el primero, que la '
        'pregunta sigue abierta; el segundo, que la categoría es frecuente, válida y fiable.',
        'Los argumentos (P967, P968)',
        [('Biología', 'Nierenberg: si no se conoce la fisiopatología del TB, que no haya diferencias biológicas entre TB I y TB II no '
                      'deslegitima el TB II. Vieta: esa misma falta de especificidad separa mal también el TB de la esquizofrenia.'),
         ('Curso', 'En el estudio colaborativo de Judd, el TB II pasa más de la mitad del tiempo deprimido, frente a cerca de un '
                   'tercio en el TB I. Nierenberg advierte que la entrevista LIFE reconstruye ese curso en retrospectiva.'),
         ('Con quién se compara', 'Vieta: la utilidad del TB II no está en separarlo del TB I, sino del TDM. La hipomanía anuncia la '
                                  'recaída depresiva y una mala respuesta a los antidepresivos.'),
         ('Fiabilidad', 'En los ensayos de campo del DSM-5, TB I y TB II tuvieron buena fiabilidad; el TDM y la ansiedad generalizada, '
                        'no (P968).'),
         ('Estado', 'Parcial. Dos comentarios de opinión experta (E6) que se apoyan en estudios de curso, fiabilidad y genética '
                    'citados, no en datos propios.', ESTADO['Parcial'])],
        'Las objeciones de Malhi (P846) y las réplicas (P967, P968)',
        [('Objeción', 524), ('Réplica', 740)],
        [['Sin diferencias biológicas', 'Tampoco se conoce la fisiopatología del TB (P967)'],
         ['Se solapa con el límite', 'La hipomanía es episódica; pueden coexistir (P967, P968)'],
         ['Sobrediagnóstico', 'Pesa más el infradiagnóstico; 38 % de jóvenes sin tratar (P967)'],
         ['Interés de la industria', 'Le convendría fusionar subtipos y ahorrar ensayos (P968)'],
         ['Igual respuesta a fármacos', 'Casi no hay ensayos propios del TB II (P967, P968)'],
         ['Mejor un espectro', '¿Y la ciclotimia? Propone la polaridad predominante (P968)']],
        [dict(title='Hijos de TB I y de TB II', pill='E · P967', body=[
            'Nierenberg cita un estudio coreano transversal de 2018: los hijos de padres con TB I tenían más TDM y puntuaciones más '
            'altas de TDAH y de trauma que los hijos de padres con TB II.']),
         dict(title='Genética y tratamiento', pill='E · P968', body=[
            'Vieta recuerda que, en el GWAS de 2019 (30 loci), el TB II se correlaciona más con el TDM que el TB I, y que algunos '
            'antipsicóticos con alto índice de polaridad maníaca pueden empeorar el curso del TB II.']),
         dict(title='Lectura', pill='I', body=[
            'Nierenberg cierra con una respuesta abierta: categoría o espectro, «sí, o quizá; no lo sabemos». Propone medir el curso '
            'con evaluación ecológica momentánea y teléfonos inteligentes antes de decidir.'])],
        'bp2reply')
    return it


# ================================================================== Parker y Fletcher: la frontera mal trazada
def cleave(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB I frente a TB II: una frontera trazada por el DSM (2014)', 'NOSOLOGÍA · TB I Y TB II',
        'E · P965 (revisión, 2014), con estudios que cita | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('bp2reply'), pg_new('crdcbp')),
        'Parker y Fletcher encuentran más semejanzas que diferencias entre TB I y TB II, y lo atribuyen en parte a un DSM que usa los '
        'mismos síntomas para manía e hipomanía. Proponen la psicosis como frontera.',
        'Qué separa y qué no (P965)',
        [('Origen', 'Dunner (1970) distinguía ingreso por manía (I) y por depresión con hipomanía (II y III); como el 80 % de los no TB I '
                    'nunca se había tratado la hipomanía, II y III se fundieron. El DSM-IV recogió el TB II en 1994.'),
         ('Criterios', 'Igual lista y umbral de síntomas para manía e hipomanía; la frontera la ponen la psicosis, el ingreso (una '
                       'consecuencia, no un síntoma) y un deterioro «marcado» sin operativizar. El DSM-5 lo mantiene.'),
         ('Duración', 'Exigir 7 días a la manía y 4 a la hipomanía excluyó al 46 % de los TB I y al 77 % de los TB II de una serie de '
                      'Sídney con los demás criterios cumplidos (según P965).'),
         ('Familia', 'Riesgo mórbido de TB II en familiares: 6,1 % en el TB II, 1,8 % en el TB I, 0,3 % en la depresión unipolar y '
                     '0,5 % en controles (Heun y Maier, 1993, según P965).'),
         ('Estado', 'Parcial. Revisión narrativa sin búsqueda sistemática, de un grupo que defiende su propio modelo (E6); las cifras '
                    'son de los estudios que cita.', ESTADO['Parcial'])],
        'Diferencias señaladas en la literatura (según P965)',
        [('Dominio', 524), ('TB I', 690), ('TB II', 900)],
        [['Tiempo sintomático (Judd)', '47,3 %', '53,9 %'],
         ['Tiempo deprimido (Judd)', '31,9 %', '50,3 %'],
         ['Intentos de suicidio (2009)', '17,3 %', '31,5 %'],
         ['Suicidio consumado (2011)', '2,8 %', '4,2 %'],
         ['Coste vital (Australia, 2013)', '160.671 $', '94.401 $'],
         ['Depresión psicótica, manto', '41 % / 57 %', '0 % / 8 %']],
        [dict(title='La tortuga y la liebre', pill='E · P965', body=[
            'El TB I tendría menos episodios, más largos, con intervalos libres más amplios; el TB II, episodios más frecuentes y '
            'breves y más síntomas residuales depresivos. Coryell (1989) no halló diferencias a cinco años.']),
         dict(title='Núcleo y manto', pill='H · P965', body=[
            'Si el TB I se define solo por la psicosis en la fase alta, la depresión psicótica aparece en el 41 % de los TB I y en '
            'ningún TB II (2006), y en el 57 y el 8 % en la réplica (2013). Los síntomas no psicóticos no separan.']),
         dict(title='Lectura', pill='I', body=[
            'Es la propuesta que AREDOC retomó después (p. %d) y que Ogasawara cita como alternativa (p. %d). Que los estudios no '
            'separen bien los subtipos puede reflejar los criterios, no la naturaleza.' % (pg_new('aredoc'), pg_new('ogasdsm'))])],
        'cleave')
    return it


# ================================================================== Vieta 1997
def vieta97(n, part):
    _sync()
    it = _lamina(
        n, part, 'TB I frente a TB II en Barcelona: más episodios, menos psicosis (1997)', 'NOSOLOGÍA · TB I Y TB II',
        'E · P966 (60 pacientes, 1997) | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('cleave'), pg_old(11)),
        'Con doble entrevista estructurada, el TB II tuvo el doble de episodios que el TB I pero menos ingresos y psicosis: más leve '
        'en intensidad, más grave en frecuencia.',
        'Diseño y resultados (P966)',
        [('Muestra', 'Ambulatorios del Hospital Clínic de Barcelona, de 18 a 65 años, con criterios RDC: 38 TB I y 22 TB II. Dos '
                     'entrevistadores independientes con la SADS; solo entraron los casos con acuerdo (kappa 0,85).'),
         ('Frecuencia', 'El TB II acumulaba 12,6 episodios frente a 6,3 en el TB I (p = 0,001): más hipomanías (7,0 frente a 3,2) y '
                        'más depresiones (5,6 frente a 2,6).'),
         ('Gravedad', 'Menos ingresos en el TB II (1,0 frente a 3,0; p = 0,001) y menos síntomas psicóticos (45 frente a 90 %; '
                      'p < 0,001), que en el TB II solo pueden darse en la depresión.'),
         ('Inicio', 'Más tardío en el TB II (31,2 frente a 21,9 años; p < 0,001), intermedio entre el TB I y la depresión unipolar.'),
         ('Estado', 'Parcial. Muestra pequeña de un hospital universitario, retrospectiva para el número de episodios y sin estudio '
                    'familiar propiamente dicho (E4).', ESTADO['Parcial'])],
        'Rasgos sin diferencias significativas (P966, tabla 2)',
        [('Rasgo', 524), ('TB I (38)', 820), ('TB II (22)', 980)],
        [['Mujeres', '55 %', '77 %'],
         ['Ciclación rápida', '13 %', '23 %'],
         ['Patrón estacional', '45 %', '55 %'],
         ['Intentos de suicidio', '32 %', '27 %'],
         ['Familiar de primer grado con TB II', '3 %', '18 %'],
         ['Familiar de primer grado con TB I', '13 %', '9 %']],
        [dict(title='Suicidio', pill='E · P966', body=[
            'Los intentos fueron igual de frecuentes (32 y 27 %), como el 30 % de ambos grupos en el seguimiento de Coryell a cinco '
            'años. Otros estudios, citados por los autores, hallaron más riesgo en el TB II.']),
         dict(title='Familia', pill='E · P966', body=[
            'El TB II fue más frecuente en los familiares de los TB II, sin significación por el tamaño de la muestra. Para los '
            'autores, ese dato y la estabilidad del diagnóstico apoyan un subtipo propio.']),
         dict(title='Lectura', pill='I', body=[
            'Anticipa la imagen que repiten las revisiones posteriores (p. %d): el TB II no es un TB I atenuado, sino un trastorno '
            'más recurrente y depresivo, con menos psicosis y menos ingresos.' % pg_new('cleave')])],
        'vieta97')
    _extra(it, 405, 'Episodios e ingresos por paciente (P966, media)',
           [('Episodios, TB I', 6.3, '6,3'), ('Episodios, TB II', 12.6, '12,6'),
            ('Ingresos, TB I', 3.0, '3,0'), ('Ingresos, TB II', 1.0, '1,0')],
           15.0, 330, NAVY,
           'Episodios según la SADS: los de distinta polaridad cuentan aparte aunque no haya 8 semanas de remisión entre ellos (I).',
           'vieta97')
    return it


for _f in (bp2reply, cleave, vieta97):
    _f.nofix = True

PLACE = [('2', 'bp2debate', bp2reply), ('2', 'unityhet', cleave), ('2', 'cleave', vieta97)]
