"""Atlas v4.0 · lote 69 · capítulo 5: cribado breve con el Rapid Mood Screener (P850) y marcadores de conducta de la «regla de tres» (P851).

Una lámina con la ficha común (pages48). Ambas fuentes se usan por su resumen. El estado lo asigna el atlas (I). No prescriptivo."""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


def rmslara(n, part):
    _sync()
    return _lamina(
        n, part, 'Cribado breve y marcadores de conducta: RMS y «regla de tres»', 'CRIBADO · SOSPECHA',
        'E4 · P850 (validación, 139 adultos, 2021) | E4 · P851 (autoinforme, 71.247 personas, 2015) | I · estado asignado por el atlas | relación con pp. %d y %d'
        % (pg_old(43), pg_old(45)),
        'Dos atajos para sospechar la bipolaridad ante una depresión: seis preguntas validadas frente a entrevista y una lista de conductas que alertan, pero no diagnostican.',
        'Rapid Mood Screener (P850, 2021)',
        [('Qué es', 'Cribado de seis ítems para distinguir el TB I de la depresión mayor en pacientes con síntomas depresivos, pensado para atención primaria. '
                    'Recoge síntomas maníacos y rasgos del TB I, como la edad de inicio de la depresión.'),
         ('Desarrollo', 'Búsqueda bibliográfica, entrevistas cognitivas (n = 12) y estudio observacional con 67 adultos con TB I y 72 con depresión mayor, '
                        'confirmados por entrevista clínica; de diez ítems iniciales quedaron seis.'),
         ('Rendimiento', 'Con cuatro o más respuestas afirmativas, sensibilidad 0,88 y especificidad 0,80; valores predictivos positivo 0,80 y negativo 0,88. '
                         'Superó al MDQ en la misma muestra con un 60 % menos de ítems.'),
         ('Límites', 'Muestra pequeña, con un TB I cercano al 50 %, muy por encima de la prevalencia en atención primaria, de la que dependen los valores predictivos. '
                     'Solo busca el TB I, no el TB II. Varios autores eran empleados de AbbVie (I).'),
         ('Estado', 'Validación inicial en una sola muestra (P850).', ESTADO['Parcial'])],
        'Marcadores de conducta (P851, estudio BRAINSTEP)',
        [('Marcador', 524), ('Hallazgo', 676), ('Estado', 1050)],
        [['«Regla de tres» de Akiskal',
          'Contar tres o más repeticiones de una conducta (matrimonios, cambios de religión, idiomas, accidentes provocados) fue en general el mejor punto de corte.',
          'Parcial'],
         ['Diferencias más robustas',
          'OR > 4: ≥3 cambios de religión, ≥3 matrimonios, infidelidad habitual, ≥60 parejas sexuales, amor patológico, blasfemia intensa, ≥3 idiomas, '
          '≥2 tatuajes visibles, desregulación circadiana y deudas elevadas.',
          'Parcial'],
         ['Frecuencia',
          'Casi todas las conductas aparecen solo en una minoría de los pacientes con bipolaridad, por lo general entre el 5 y el 30 %.',
          'Apoyada'],
         ['Ambos sexos',
          'En el análisis multivariante: ritmo circadiano invertido y deudas elevadas.',
          'Parcial'],
         ['Solo varones',
          'Tres o más accidentes de coche provocados y talento para la poesía.',
          'Parcial'],
         ['Solo mujeres',
          'Lectura frecuente, ≥3 cambios de religión, ≥60 parejas sexuales, amor patológico dos o más veces, blasfemia intensa y vestir extravagante.',
          'Parcial']],
        [dict(title='Dónde encaja el RMS', pill='E4 · P850 | I', body=[
            'Se usa en el mismo punto que el MDQ (p. %d): ante una depresión, para decidir si hace falta una evaluación completa de bipolaridad. '
            'Un resultado positivo abre la entrevista; no la sustituye.' % pg_old(43)]),
         dict(title='Cómo leer los marcadores', pill='I', body=[
            'Son señales para explorar la bipolaridad en un paciente deprimido, no criterios. Dependen de la cultura, la edad y la orientación sexual: '
            'varias, como el número de parejas, son conductas normativas en algunos grupos.']),
         dict(title='Límites de P851', pill='E4 · P851', body=[
            'Solo autoinforme, sin diagnóstico por entrevista. De 29 marcadores que diferenciaron en el análisis univariante (36.742 personas), '
            '11 se confirmaron en el multivariante (34.505).'])],
        'rmslara')


rmslara.nofix = True

PLACE = [('5', 'phelpsbi', rmslara)]
