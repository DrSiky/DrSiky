"""Atlas v4.0 · lote 63 · capítulo 3: neuroprogresión y envejecimiento acelerado (P843, P844) e hipótesis dopaminérgica (P845).

Dos láminas con la ficha común del capítulo (pages48): tipo, postulado, alcance, estado e implicación terapéutica a la izquierda;
lo que se ha puesto a prueba a la derecha. El estado lo asigna el atlas (I) a partir de lo que dicen las revisiones. No prescriptivo."""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ================================================================== neuroprogresión y envejecimiento acelerado
def neuroprog(n, part):
    _sync()
    return _lamina(
        n, part, 'Neuroprogresión y estadios: del curso clínico a los biomarcadores', 'MODELOS · CURSO',
        'H · P843 (revisión, 2018) y P844 (2014) | E · estudios transversales por duración de la enfermedad | I · el estado lo asigna el atlas | relación con pp. %d y %d'
        % (pg_old(14), pg_new('kindling')),
        'La estadificación ha pasado de ordenar episodios a integrar biología; sus biomarcadores por estadio son transversales y el tratamiento por estadio está por validar.',
        'Ficha del modelo (P843, 2018; P844, 2014)',
        [('Tipo', 'Modelo biológico de curso (H): la neuroprogresión, término acuñado por Berk, y su versión de envejecimiento acelerado (P844).'),
         ('Postulado', 'En una parte de los pacientes, la recurrencia se acompaña de cambios biológicos acumulativos (inflamación, estrés oxidativo, déficit neurotrófico, '
                       'disfunción mitocondrial y cambios epigenéticos) que se traducen en peor funcionamiento y peor respuesta (P843).'),
         ('Alcance', 'P844 propone que esos cambios, junto con la atrofia, la cognición, el amiloide, la inmunosenescencia y el acortamiento de los telómeros, '
                     'convergen en un envejecimiento acelerado.'),
         ('Estado', 'Propuesta. Los modelos de estadios no están validados y las sugerencias de tratamiento por estadio deben operativizarse (P843).', ESTADO['Propuesta']),
         ('Implicación terapéutica', 'Según sus autores, de la psicoeducación en los estadios iniciales a la clozapina o el abordaje paliativo en los tardíos (P843).')],
        'Linaje de los modelos de estadios (P843, 2018)',
        [('Modelo', 524), ('Lo que añade', 676), ('Estado', 1050)],
        [['Fava y Kellner 1993', 'Primer esquema: estadios del episodio maníaco, del pródromo a la cronicidad.', 'Propuesta'],
         ['McGorry 2006', 'Estadificación transdiagnóstica de la psicosis y el ánimo, con biomarcadores como objetivo.', 'Propuesta'],
         ['Berk', 'Modelo específico del trastorno bipolar; acuña «neuroprogresión» y enumera sus vías biológicas.', 'Propuesta'],
         ['Kapczinski (P82, 2009)', 'Estadios por funcionamiento intercrisis y carga alostática; biomarcadores TNF-α, BDNF y 3-nitrotirosina.', 'Propuesta'],
         ['Duffy', 'Dos trayectorias en hijos de padres bipolares: episódica clásica en hijos de respondedores al litio y de espectro en los demás.', 'Propuesta'],
         ['Envejecimiento acelerado (P844, 2014)', 'Integra los hallazgos biológicos en un único proceso de envejecimiento; marco teórico con fortalezas y límites declarados.', 'Propuesta']],
        [dict(title='Biomarcadores por estadio', pill='E · P843', body=[
            'La IL-6 está elevada en estadios iniciales y tardíos; el BDNF y la IL-10 bajan solo en los tardíos (10–20 años de enfermedad) y el TNF-α es mayor en ellos. '
            'Strakowski 2002 halló ventrículos mayores solo en pacientes con varios episodios.']),
         dict(title='Enlace con el kindling', pill='I', body=[
            'La neuroprogresión traslada a la biología la intuición de Post de que cada episodio facilita el siguiente (p. %d), y la estadificación de Kapczinski (p. %d) '
            'es su forma clínica.' % (pg_new('kindling'), pg_old(14))]),
         dict(title='Lectura y límites', pill='I', body=[
            'Casi todos los datos comparan grupos con distinta duración de la enfermedad en un solo momento; la duración arrastra edad, medicación y comorbilidad. '
            'Sin cohortes longitudinales con biomarcadores, «neuroprogresión» describe una asociación, no un mecanismo probado.'])],
        'neuroprog')


# ================================================================== hipótesis dopaminérgica
def dopamine(n, part):
    _sync()
    return _lamina(
        n, part, 'Hipótesis dopaminérgica: de la anfetamina a la neuroimagen', 'MODELOS · MECANISMO',
        'H · P845 (revisión sistemática, 2017) | E · farmacología, neuroimagen y estudios post mortem | I · el estado lo asigna el atlas | relación con p. %d'
        % pg_new('reward'),
        'La hiperdopaminergia de la manía tiene apoyo convergente; en la depresión los datos son inconsistentes, y el modelo homeostático es, según sus autores, especulativo.',
        'Ficha del modelo (P845, 2017)',
        [('Tipo', 'Hipótesis de mecanismo (H) formulada en los años setenta; P845 revisa la farmacología, la neuroimagen y los estudios post mortem.'),
         ('Postulado', 'Un estado hiperdopaminérgico, con más disponibilidad de receptores D2/3 y una red de recompensa hiperactiva, subyace a la manía.'),
         ('Modelo propuesto', 'El aumento estriatal de D2/3 llevaría a la manía; el aumento compensador del transportador (DAT), a la menor función dopaminérgica y a la depresión. '
                              'Un fallo de esa homeostasis podría pesar sobre todo en la ciclación rápida. Los autores lo dan por especulativo.'),
         ('Estado', 'Parcial: consistente en la manía, inconsistente en la depresión (P845).', ESTADO['Parcial']),
         ('Implicación terapéutica', 'Si se confirmara, reducir la síntesis o la liberación de dopamina en la manía y bloquear el DAT en la depresión (P845).')],
        'Lo que se ha puesto a prueba (P845, 2017)',
        [('Línea de prueba', 524), ('Lo que recoge la revisión', 676), ('Estado', 1050)],
        [['Farmacología de la manía',
          'Anfetamina, levodopa y bromocriptina inducen manía; la α-metil-p-tirosina y la depleción de tirosina la atenúan. El valproato redujo la capacidad de síntesis de dopamina en 13 maníacos.',
          'Apoyada'],
         ['Neuroimagen de la manía',
          'Más disponibilidad de D2/3 en la manía psicótica (el radioligando se une también a 5-HT2A); sin cambios en la no psicótica.',
          'Parcial'],
         ['Depresión bipolar',
          'DAT aumentado, con resultados inconsistentes. La reserpina y la tetrabenazina inducen depresión, pero mejoran tanto el pramipexol (tres ensayos) como los antidopaminérgicos.',
          'Parcial'],
         ['Eutimia y post mortem',
          'Liberación tras anfetamina normal en eutimia; D1 reducido en corteza frontal; D2 aumentado en la corteza prefrontal dorsolateral en dos estudios post mortem.',
          'Parcial']],
        [dict(title='Antimaníacos frente a placebo', pill='E · P845', body=[
            'En el metaanálisis en red de 68 ensayos y 16.073 pacientes que cita la revisión, las diferencias medias estandarizadas fueron −0,56 con haloperidol, −0,50 con risperidona, '
            '−0,43 con olanzapina, −0,37 con litio, −0,36 con carbamazepina y −0,20 con valproato.']),
         dict(title='La paradoja de la depresión', pill='E · P845', body=[
            'Que un agonista dopaminérgico y varios antagonistas mejoren la depresión bipolar no encaja en un modelo dopaminérgico simple; los autores apuntan a acciones '
            'sobre otros receptores.']),
         dict(title='Lectura y límites', pill='I', body=[
            'La prueba es sobre todo farmacológica, y esos fármacos tocan otras monoaminas. No hay estudios de imagen longitudinales, los estados mixtos quedan sin explicar '
            'y no está claro si los hallazgos son propios de la psicosis más que de la manía.'])],
        'dopamine')


for _f in (neuroprog, dopamine):
    _f.nofix = True

PLACE = [('3', 'reward', neuroprog), ('3', 'neuroprog', dopamine)]
