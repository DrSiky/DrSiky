"""Atlas v4.68 · curso de las fases y polaridad dominante, lote 7: el proceso de viraje de Bunney (P1131–P1133).

Tres láminas con la ficha común (pages48), en el cap. 6 tras «Viraje entre estados»: secuencia conductual de diez virajes a
la manía observados por enfermería en el NIMH (P1131, 1972), catecolaminas urinarias, sueño REM y fármacos en el viraje
(P1132, 1972) y cuatro virajes a la manía asociados a tricíclicos y a un descongestivo (P1133, 1970).

Todas las cifras proceden del texto completo. El estado de cada elemento lo asigna el atlas (I). No prescriptivo.
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
from pages105 import _extra
from layout31 import PURPLE, TEAL, NAVY, RED  # noqa: F401

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== Bunney et al. 1972, I
def bunn72a(n, part):
    _sync()
    it = _lamina(
        n, part, 'El proceso de viraje a la manía: diez episodios observados (1972)', 'CURSO · VIRAJE I',
        'E · P1131 (observación longitudinal por enfermería cada 8 horas, 8 pacientes, Archives of General Psychiatry, 1972) | '
        'H · interpretación de los autores | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(77), pg_old(75)),
        'Antes de cada uno de los diez virajes a la manía hubo un periodo normal o de transición: de 1 a 4 días antes de una '
        'manía plena y de 12 a 49 días antes de una hipomanía.',
        'Diseño y resultados (P1131)',
        [('Diseño', 'Pacientes maníaco-depresivos ingresados en el NIMH, puntuados por enfermería cada 8 horas en una escala de '
                    '15 puntos, con notas diarias y controles de sueño cada 30 minutos: diez virajes a la manía y siete fuera.'),
         ('Depresión previa', 'En 9 de los 10 episodios el paciente estaba retraído, casi mudo y somnoliento de día, enlentecido '
                              'más que agitado o psicótico; todos puntuaban al menos como depresión moderada.'),
         ('Periodo normal', 'Aparición brusca del habla y la actividad espontáneas, ánimo normal, interés por los demás y mejor '
                            'juicio. Si duraba de 1 a 4 días seguía una manía; si duraba de 12 a 49, solo una hipomanía.'),
         ('Manía', 'Se instauró en 1 a 10 días y en tres fases: más habla y actividad; habla incesante, ira y exigencias; '
                   'grandiosidad, psicosis y fuga de ideas. En las dos últimas reaparecían ideas depresivas.'),
         ('Estado', 'Parcial. Serie de ocho pacientes ingresados, descrita con detalle pero sin cegamiento ni grupo de '
                    'comparación (E5).', ESTADO['Parcial'])],
        'Fases del viraje (P1131)',
        [('Fase', 524), ('Duración', 740), ('Rasgos', 820)],
        [['Depresión previa', 'semanas o meses', 'retraimiento, mutismo, somnolencia'],
         ['Periodo normal corto', '1–4 días', 'precede a la manía (6 episodios)'],
         ['Periodo normal largo', '12–49 días', 'precede a la hipomanía (4 episodios)'],
         ['Manía, fases 1 a 3', '1–10 días', 'más habla y actividad; luego ira y psicosis'],
         ['Salida a la depresión', 'breve (5 de 7)', 'transición inestable, sin periodo normal'],
         ['Salida a la depresión', '20 y 32 días en 2', 'mezcla de hipomanía y depresión']],
        [dict(title='Sueño', pill='E · P1131', body=[
            'Las horas de sueño cayeron de forma significativa la noche previa a la manía (P < 0,01 frente a las noches −2 a '
            '−8) y ya bajaban en las noches −2 y −3, con conducta normal. Al salir de la manía, el sueño aumentó.']),
         dict(title='Entorno', pill='H · P1131', body=[
            'Los permisos y los planes de alta precedieron a menudo al periodo normal y a la manía; los autores lo atribuyen a '
            'la pérdida de control externo y de contacto. Antes de la depresión no hubo nada parecido.']),
         dict(title='Lectura', pill='I', body=[
            'Kraepelin ya había descrito ese intervalo normal sin medirlo. El sueño como pródromo está en la p. %d; los '
            'disparadores conocidos del viraje, en la p. %d.' % (pg_old(75), pg_old(77))])],
        'bunn72a')
    _extra(it, 401, 'Duración de las fases, días (P1131)',
           [('Periodo normal antes de manía, máx.', 4.0, '4'), ('Periodo normal antes de hipomanía, mín.', 12.0, '12'),
            ('Periodo normal antes de hipomanía, máx.', 49.0, '49'), ('Instauración de la manía, máx.', 10.0, '10'),
            ('Transición larga a la depresión, mín.', 20.0, '20'), ('Transición larga a la depresión, máx.', 32.0, '32')],
           50.0, 330, TEAL,
           'Límites de los intervalos descritos en el texto; la duración de cada episodio no se reproduce.',
           'bunn72a', pitch=14.5)
    return it


# ================================================================== Bunney et al. 1972, II
def bunn72b(n, part):
    _sync()
    it = _lamina(
        n, part, 'Catecolaminas, sueño REM y fármacos en el viraje a la manía (1972)', 'CURSO · VIRAJE II',
        'E · P1132 (orina de 24 horas, EEG nocturno y fármacos con sustitución por placebo, Archives of General Psychiatry, '
        '1972) | H · hipótesis catecolaminérgica | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_new('bunn72a'), pg_old(77)),
        'La noradrenalina urinaria subió el día previo a la manía, el sueño REM cayó antes y durante el episodio, y la levodopa '
        'provocó hipomanías breves casi solo en bipolares.',
        'Diseño y resultados (P1132)',
        [('Orina', 'Con dieta pobre en catecolaminas, la noradrenalina urinaria aumentó de forma significativa el día previo a '
                   'la manía y siguió alta durante ella; al pasar de la hipomanía a la depresión no cambió de forma significativa.'),
         ('Sueño REM', 'En los registros EEG nocturnos, el REM y el sueño total bajaron antes y durante la manía en tres '
                       'episodios, y el REM aumentó al ceder la manía; los pacientes estaban enlentecidos, no agitados.'),
         ('Tricíclicos', 'En 160 episodios publicados, el viraje llegó en menos de una semana en 15 de los 35 con datos, y en '
                         'cuatro a las pocas horas; el 60 % de los 67 con historia tenía antecedentes maníacos.'),
         ('Levodopa', 'Dosis altas provocaron hipomanía en 6 de 7 depresiones bipolares y en 1 de 11 unipolares (P < 0,001), '
                      'de 2 a 4 días y sin llegar a manía plena; solo uno de los seis mejoró de la depresión.'),
         ('Estado', 'Parcial. Pocos episodios por medida y catecolaminas urinarias de origen sobre todo periférico; base '
                    'histórica de la hipótesis aminérgica del viraje (E5).', ESTADO['Parcial'])],
        'Fármacos y viraje (P1132)',
        [('Fármaco', 524), ('Resultado', 740), ('Polo', 1010)],
        [['Tricíclicos, publicados', 'en menos de 1 semana: 15 de 35', 'manía'],
         ['Tricíclicos, casos propios', '2 de 3 en 4 días, 2 con litio', 'manía'],
         ['IMAO y TEC', 'casos graves descritos', 'manía'],
         ['Levodopa, bipolares', 'hipomanía en 6 de 7', 'hipomanía'],
         ['Levodopa, unipolares', 'hipomanía en 1 de 11', 'hipomanía'],
         ['Triptófano, 6,5 g/día', 'hipomanía en 1 de 7', 'hipomanía'],
         ['Alfa-metil-p-tirosina', 'salida transitoria de la manía', 'eutimia']],
        [dict(title='AMP cíclico', pill='E · P1132', body=[
            'El AMP cíclico urinario se elevó de forma marcada y transitoria el día del viraje a la manía y volvió después hacia '
            'lo normal; los autores lo proponen como posible mecanismo de disparo.']),
         dict(title='Hipótesis', pill='H · P1132', body=[
            'Un aumento funcional de noradrenalina o dopamina cerebrales acompañaría al viraje. Que la levodopa no dispare la '
            'manía plena sugeriría un sustrato en parte distinto para la hipomanía y la manía.']),
         dict(title='Lectura', pill='I', body=[
            'Es el origen de la idea del viraje por antidepresivos que el atlas revisa con datos actuales en las pp. %d y %d; '
            'la susceptibilidad ya aparecía ligada a la historia bipolar.' % (pg_new('fkadrule'), pg_new('switchrates'))])],
        'bunn72b')
    _extra(it, 401, 'Hipomanía o manía con fármacos, % (P1132)',
           [('Levodopa, depresión bipolar', 85.7, '6 de 7'), ('Levodopa, depresión unipolar', 9.1, '1 de 11'),
            ('Triptófano, con manías previas', 14.3, '1 de 7'), ('Tricíclicos, viraje en < 1 semana', 42.9, '15 de 35'),
            ('Tricíclicos, antecedente maníaco', 60.0, '60 %'), ('Casos propios en 4 días', 66.7, '2 de 3')],
           100.0, 330, NAVY,
           'Denominadores distintos en cada barra; las de tricíclicos proceden de casos publicados, no de un ensayo.',
           'bunn72b', pitch=14.5)
    return it


# ================================================================== Bunney et al. 1970
def bunn70(n, part):
    _sync()
    it = _lamina(
        n, part, 'Virajes a la manía tras tricíclicos y un descongestivo (1970)', 'CURSO · VIRAJE III',
        'E · P1133 (serie de 3 pacientes y 4 episodios, The Lancet, 1970) | H · esquema de los autores | I · el estado lo '
        'asigna el atlas | relación con pp. %d y %d' % (pg_new('bunn72b'), pg_new('stimman')),
        'En cuatro virajes ligados a imipramina, amitriptilina o un descongestivo con seudoefedrina se repitió la secuencia de '
        'depresión, periodo normal breve y manía, con menos sueño y menos REM.',
        'Diseño y resultados (P1133)',
        [('Pacientes', 'Tres pacientes ingresados en el NIMH, puntuados por enfermería cada 8 horas y con controles de sueño '
                       'cada 30 minutos; cuatro manías ligadas a fármacos, tres de ellas con litio a dosis constante.'),
         ('Fármacos', 'Imipramina en dosis crecientes, amitriptilina 100 mg/día y, en el segundo episodio de una paciente, un '
                      'preparado con clorfeniramina y 60 mg de seudoefedrina cuya dosis se triplicó la víspera.'),
         ('Secuencia', 'Depresión retraída, un periodo normal de pocos días (seis con la amitriptilina) y una manía brusca, que '
                       'en un caso empezó a las dos de la madrugada al despertar.'),
         ('Sueño', 'El sueño total bajó de forma significativa la noche previa en los cuatro episodios (p < 0,01 frente a las '
                   'noches −2 a −10); en los dos registros EEG cayó el REM y el sueño no REM se mantuvo.'),
         ('Estado', 'Parcial. Serie de cuatro episodios, sin grupo de comparación; la coincidencia temporal con el fármaco no '
                    'prueba la causa (E5).', ESTADO['Parcial'])],
        'Hallazgos por medida (P1133)',
        [('Medida', 524), ('Resultado', 740), ('Episodios', 1010)],
        [['Depresión, normal y manía', 'en todos', '4 de 4'],
         ['Sueño la noche previa', 'descenso, p < 0,01', '4 de 4'],
         ['REM antes y durante la manía', 'descenso; no REM estable', '2 con EEG'],
         ['Noradrenalina, día −1', 'aumento no significativo', '3 con orina'],
         ['Adrenalina y dopamina', 'sin cambio claro', '3 con orina'],
         ['Tricíclicos publicados', 'viraje en < 1 semana', '15 de 35']],
        [dict(title='Antecedentes', pill='E · P1133', body=[
            'La paciente que viró con el descongestivo había tenido tres manías previas ligadas a tricíclicos. Los autores '
            'añaden el estrés de los planes de alta como posible cofactor.']),
         dict(title='Esquema', pill='H · P1133', body=[
            'Para un subgrupo de bipolares proponen tres niveles: carga genética, depresión de fondo casi continua y una fase '
            'activada que se superpone; al salir de la manía reaparecería la depresión.']),
         dict(title='Lectura', pill='I', body=[
            'Ya separaba la latencia de días del viraje con tricíclicos del retraso de 2 a 3 semanas de su efecto '
            'antidepresivo. El viraje farmacológico actual está en la p. %d.' % pg_new('switchrates')])],
        'bunn70')
    _extra(it, 401, 'Proporción de episodios con cada hallazgo, % (P1133)',
           [('Secuencia completa', 100.0, '4 de 4'), ('Con litio a dosis constante', 75.0, '3 de 4'),
            ('Caída del sueño la noche previa', 100.0, '4 de 4'), ('Noradrenalina alta el día −1', 100.0, '3 de 3'),
            ('Tricíclicos publicados, < 1 semana', 42.9, '15 de 35')],
           100.0, 330, PURPLE,
           'Serie muy pequeña: las proporciones describen los episodios, no estiman una frecuencia.',
           'bunn70', pitch=14.5)
    return it


for _f in (bunn72a, bunn72b, bunn70):
    _f.nofix = True

PLACE = [('6', 77, bunn72a), ('6', 'bunn72a', bunn72b), ('6', 'bunn72b', bunn70)]
