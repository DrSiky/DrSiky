"""Casilla «Para la consulta» de cada lámina: página -> (etiqueta de la evidencia, texto).

Todo el texto procede de la fuente que cita. La clave escrita en él se anota en la bibliografía al componer la página."""
import re

from lienzo import GRIS, M1, MED, NORMAS, REFS, cita

CONSULTA = {
    5: ('Guía · E1', 'Como el cuadro es heterogéneo, CANMAT pide valorar los síntomas emocionales, cognitivos y somáticos y los factores de vulnerabilidad y de protección (U086).'),
    6: ('Empírica · E4', 'La inhibición, la culpa y las ideas de muerte se suman sobre todo al crecer el número de criterios (U001). La inhibición observable define la melancolía para Parker (U026).'),
    7: ('Guía · E1', 'CANMAT admite el DSM-5 y la CIE-11. Los especificadores orientan poco el tratamiento, salvo la psicosis y el patrón estacional (U086).'),
    8: ('Guía · E1', 'Los cuestionarios no diagnostican: un cribado positivo pide una valoración completa, con información de terceros siempre que se pueda, según CANMAT (U086).'),
    9: ('Empírica · E4', 'El episodio que no recurrió más que en la población general fue breve y sin inhibición, minusvalía, psicosis ni ideas suicidas. Contar menos síntomas no bastó (U108).'),
    10: ('Manual', 'Ante una pérdida reciente, la CIE-11 atiende a la culpa o minusvalía extremas, la psicosis, la ideación suicida, la inhibición y los síntomas constantes al mes (N02, p. 189).'),
    12: ('Manual', 'Un desencadenante evidente no excluye el diagnóstico en ninguno de los dos manuales (N01, N02). Los signos melancólicos se anotan aparte, como especificador (N01).'),
    13: ('E4 y guía E1', 'Lo comprensible no descarta la bipolaridad: 18 de 100 pacientes la desarrollaron (U019). CANMAT pide descartar además causas psiquiátricas y médicas (U086).'),
    15: ('Guía · E1', 'CANMAT aconseja escalas validadas cada dos a cuatro semanas en la fase aguda y mirar los ítems, además de la suma (U086).'),
    16: ('Guía · E1', 'CANMAT advierte que los efectos adversos pueden confundirse con los síntomas y pide preguntar por ellos en las dos primeras semanas (U086).'),
    17: ('E2 y E4', 'Solo seis de los 34 análisis preguntaron por los síntomas en las dos direcciones (U008). Los signos melancólicos los puntúa el clínico al observar, sin preguntar (U116).'),
    18: ('Empírica · E4', 'Se pregunta si come y duerme de más o de menos: esa dirección separó las clases en dos muestras de población (U439, U440).'),
    20: ('E4 y experto E6', 'Se puntúa lo observado: interacción, inhibición y agitación (U116). Los autores aconsejan entrenarse y hacerlo cerca del peor momento del episodio (U120).'),
    21: ('Guía E1 y E4', 'Los especificadores de episodio describen el momento, y los de curso, la evolución (U086). A los dos años, el 24,3 % de los melancólicos pasó al perfil moderado (U121).'),
    22: ('Experto E6; guía E1', 'El alcoholismo, la insuficiencia renal, la diabetes mal controlada y el trastorno mental grave elevan el cortisol sin tumor (U495). Antes se descartan los corticoides (U496).'),
    23: ('Guía · E1', 'CANMAT sitúa la TEC como primera opción si hay riesgo suicida grave o deterioro físico, y prefiere un ISRS al tricíclico si hay peligro de sobredosis (U086).'),
    24: ('Manual', 'En la melancolía del DSM-5-TR, los cambios psicomotores casi siempre están presentes y los demás pueden verlos (N01). La gravedad se codifica aparte.'),
    26: ('Empírica · E4', 'Más del 10 % de quienes unían culpa o inutilidad e ideas suicidas deliraba (U139). El diagnóstico se perdió sobre todo si la historia no recogía delirios ni ánimo deprimido (U441).'),
    27: ('Empírica · E4', 'La autolesión previa multiplicó por cinco el riesgo de suicidio; la psicosis no lo aumentó (U143). La bipolaridad de un progenitor anunció el cambio de diagnóstico más que la psicosis (U145).'),
    28: ('Guía · E1', 'Con psicosis, riesgo suicida grave o deterioro físico, CANMAT admite la TEC como primera opción y pospone la psicoterapia hasta que ceda la psicosis (U086).'),
    29: ('E4 y guía E1', 'Los episodios previos, los síntomas residuales y la alteración psicomotora anunciaron la recaída (U153). Con fármacos que engordan se vigilan peso, glucosa y lípidos (U086).'),
    30: ('Ensayo · E3', 'Los dos ensayos de confirmación fueron negativos (U156, U157). Hasta 2017 ningún fármaco tenía autorización en Estados Unidos para la depresión psicótica (U157).'),
    32: ('E4 y guía E1', 'Uno de cada cuatro pacientes con un episodio mayor arrastraba antes una depresión menor crónica (U161). CANMAT calcula que del 20 al 30 % pasa de los dos años (U086).'),
    33: ('Guía · E1', 'Con episodios crónicos, maltrato infantil u otros factores de riesgo, CANMAT mantiene el antidepresivo dos años o más. En la persistente antepone la función a la remisión (U086).'),
    34: ('E4 y E2', 'Un trastorno de la personalidad no descarta la distimia: lo tenía el 70 % (U181). Los antidepresivos superan al placebo a corto plazo en la depresión persistente (U167).'),
    35: ('Metaanálisis · E2', 'A corto plazo, los antidepresivos superan al placebo (U167); el beneficio de mantenerlos es incierto (U178). Los ISRS se abandonan menos que los tricíclicos (U039).'),
    36: ('E2 y E4', 'Combinar fármaco y CBASP superó a cada uno por separado (U170). Con trauma temprano, la psicoterapia superó al fármaco (U175).'),
    38: ('Guía · E1', 'Con ansiedad, CANMAT advierte de una respuesta peor y mantiene cualquier antidepresivo de primera línea. Con síntomas mixtos, aconseja contar con un psiquiatra (U086).'),
    39: ('Guía E1 y E3', 'CANMAT no asigna fármaco propio a la forma atípica y deja los IMAO en tercera línea (U086). La terapia cognitiva igualó a la fenelzina (U189). Bipolaridad: Atlas, pp. 113–116.'),
    40: ('Guía E1 y E4', 'CANMAT recomienda vigilar peso, glucosa y lípidos con los fármacos que engordan (U086). Quienes tenían este perfil ganaron más peso con el antidepresivo (U193).'),
    41: ('Experto E6 y E4', 'Koukopoulos describe tensión interior, ira y pensamientos que se agolpan (U196). Dos síntomas maníacos en el agitado se asociaron a más ideas de suicidio (U201).'),
    42: ('Guía · E1', 'Al empezar un antidepresivo en la depresión mixta, CANMAT pide vigilar la agitación, las ideas suicidas y el paso a la manía, y contar con un psiquiatra (U086).'),
    44: ('E2 y E4', 'La subumbral aumenta el riesgo de depresión mayor (U207) y empeora la salud percibida (U208). Tras un episodio, el síntoma leve es residuo y anuncia recaída (U047).'),
    45: ('Guía · E1', 'CANMAT fija como meta la remisión y pide identificar y tratar los síntomas residuales, porque anuncian la recurrencia (U086).'),
    46: ('Guía E1 y E2', 'En el episodio leve y de poco riesgo, CANMAT prefiere la psicoterapia (U086). En la depresión menor el antidepresivo no superó al placebo (U214).'),
    47: ('Empírica · E4 y E2', 'A la desmoralización la distingue la incompetencia percibida; a la depresión, la anhedonia (U228). Crece con los síntomas físicos mal controlados y el aislamiento (U227).'),
    48: ('E2 y E3', 'La psicoterapia tuvo más efecto a partir de los seis meses de la pérdida (U224). El citalopram no mejoró el duelo, pero sí la depresión que lo acompaña (U223).'),
    50: ('Empírica · E4', 'Al contar la ira, el consumo y las conductas de riesgo, hubo tanta depresión en hombres como en mujeres (U230). La asociación con la píldora fue mayor de los 15 a los 19 años (U231).'),
    51: ('Manual', 'La CIE-11 pide confirmar la relación con un diario de dos ciclos y que los síntomas cedan en la semana posterior a la regla (N02).'),
    52: ('Empírica · E4', 'Con un cribado positivo tras el parto, el 22,6 % tenía un trastorno bipolar y el 19,3 %, ideas de hacerse daño (U239).'),
    53: ('Guía · E1', 'CANMAT aconseja estabilizar el ánimo antes de la concepción, explicar el riesgo de recaída a quien piense dejar el antidepresivo y no bajarlo cerca del parto (U059).'),
    54: ('Guía · E1', 'CANMAT deja en primera línea del posparto sertralina, citalopram y escitalopram, y admite los neuroesteroides fuera de la lactancia mientras falten datos sobre ella (U059).'),
    55: ('Guía · E1', 'El panel deja en primera línea los antidepresivos y la psicoterapia. El estradiol, sin autorización para la depresión, ayuda sobre todo a quien tiene además sofocos (U258).'),
    57: ('Empírica · E4', 'La manía de padres o abuelos predijo la bipolaridad en la depresión infantil (U264). En el adolescente, la continuidad dependió de ansiedad, consumo y conducta oposicionista (U265).'),
    58: ('Guía · E1', 'En la leve, NICE no empieza con fármacos. En la moderada o grave, la fluoxetina va siempre con psicoterapia y, por ejemplo, contacto semanal el primer mes (N32).'),
    59: ('Guía · E1', 'En adolescentes y jóvenes, CANMAT pide advertir del riesgo antes de empezar, acordar un plan de seguridad y vigilar sobre todo las cuatro primeras semanas (U086).'),
    60: ('Guía E1 y E3', 'Ante un inicio tardío, CANMAT admite la neuroimagen para descartar una lesión (U086). La disfunción ejecutiva anunció recaída y síntomas residuales (U276).'),
    61: ('E3 y guía E1', 'En la demencia, ni sertralina ni mirtazapina superaron al placebo (U281). CANMAT aconseja neuroimagen si hay deterioro cognitivo nuevo o persistente (U086).'),
    62: ('Guía · E1', 'CANMAT aconseja considerar los electrolitos desde los 60 años, por la hiponatremia, y relaciona los ISRS con caídas y fracturas en el mayor (U086).'),
    64: ('Guía · E1', 'CANMAT aconseja hemograma y TSH para descartar causas tratables. Las demás pruebas dependen de lo que sugieran la historia o la exploración (U086).'),
    65: ('Ensayo · E3', 'La sertralina ayudó más a quienes ya habían tenido episodios (U308). En la insuficiencia cardíaca (U310) y en la renal (U311) no superó al placebo.'),
    66: ('Guía · E1', 'CANMAT no recomienda medir la PCR ni otros marcadores para elegir el antidepresivo de rutina, porque su efecto es pequeño (U086).'),
    67: ('E3 y E2', 'Con PCR mayor de 5 mg/l el infliximab ayudó; con valores menores salió peor (U077). Los metaanálisis favorables (U293) reúnen ensayos pequeños y sesgados.'),
    68: ('Manual; guía E1', 'La CIE-11 toma como referencia un mes sin consumo, según la sustancia (N02). CANMAT cuenta el alcohol entre los factores de riesgo suicida modificables (U086).'),
    69: ('Guía · E1', 'CANMAT mantiene la indicación del antidepresivo aunque haya comorbilidad y respalda la terapia cognitivo-conductual en la depresión con consumo de sustancias (U086).'),
    70: ('Experto · E6', 'El Plan Nacional sobre el Sida pide evitar juicios morales y cribar VIH y otras infecciones cada 3 a 6 meses si hay más riesgo (N33). La ideación suicida exige psiquiatría inmediata (N34).'),
    72: ('Guía · E1', 'Para elegir tratamiento, CANMAT da más valor a la cognición, el sueño, el dolor, la fatiga o la anhedonia que a la mayoría de los especificadores (U086).'),
    73: ('Guía · E1', 'CANMAT no reconoce a ningún fármaco una ventaja demostrada sobre la anhedonia. El pramipexol, como añadido, queda en tercera línea y da sobre todo náuseas (U086).'),
    74: ('Experto · E6', 'La motricidad, el habla y el tiempo de reacción distinguen al deprimido del sano y de otros enfermos psiquiátricos (U331).'),
    75: ('Guía · E1', 'La guía británica pide tratar pronto, sin esperar siempre a todas las pruebas (D), y usar los antipsicóticos con cautela, por el síndrome neuroléptico maligno (S) (U444).'),
    76: ('Guía E1 y E2', 'La vortioxetina, el bupropión y los duales podrían mejorar la cognición más que los ISRS, según CANMAT (U086). El cambio fue nulo o pequeño en más del 95 % de las pruebas (U335).'),
    77: ('Guía · E1', 'La guía europea sitúa primero la terapia cognitivo-conductual, también digital, y después los fármacos (U498). CANMAT trata el insomnio como residuo y factor de riesgo (U086).'),
    78: ('Manual; E4', 'El DSM-5-TR exige dos años seguidos con ese patrón y remisión en la misma época (N01). La mayoría de los 29 primeros pacientes descritos era bipolar (U046).'),
    79: ('Experto · E6', 'La entrevista parte de los valores de la persona y de la estructura de su vulnerabilidad (U011).'),
    81: ('Guía E1 y E4', 'CANMAT cuenta la historia familiar y el maltrato entre los factores de riesgo (U086). Cuando la madre remitió con tratamiento, bajaron los diagnósticos de sus hijos (U497).'),
    82: ('Guía E1 y E4', 'CANMAT no recomienda las pruebas farmacogenéticas de rutina (U086; ensayos en la p. 129). El trauma infantil multiplicó por 1,66 el riesgo donde los genes candidatos no mostraron efecto (U067).'),
    83: ('E4 y E2', 'La puntuación poligénica explica como mucho un 5,8 % de la susceptibilidad (U066). Un familiar de primer grado con depresión multiplica por 2,84 la posibilidad de tenerla (U064).'),
    84: ('Empírica · E4', 'La falta de desencadenante puede indicar carga genética o muchos episodios previos, y no una enfermedad distinta (U361).'),
    85: ('Guía E1 y E2', 'Los pacientes no siempre lo cuentan: CANMAT pide explorar con tacto el maltrato y el trauma (U086). El abuso y la negligencia emocionales fueron los más ligados a la depresión (U364).'),
    86: ('Revisión; guía E1', 'Una revisión de 2023 no halló pruebas de una falta de serotonina (U074). CANMAT pide explicar cómo actúa el tratamiento y deshacer los mitos sobre él (U086).'),
    87: ('Guía · E1', 'CANMAT no ve apoyo para la neuroimagen de rutina ni recomienda el electroencefalograma para elegir el tratamiento (U086).'),
    88: ('Guía · E1', 'CANMAT reserva la neuroimagen para los signos neurológicos, el deterioro cognitivo, los cambios bruscos de conducta y la primera depresión tardía (U086).'),
    90: ('E4 y guía E1', 'Preguntado hacia atrás se olvidan episodios: del 16,9 al 19 %, frente al 41,4 % del seguimiento (U373). CANMAT aconseja completar la historia con terceros (U086).'),
    91: ('E4 y guía E1', 'La mediana del episodio fue de tres a seis meses (U050, U382). Si a las cuatro semanas no hay mejoría, CANMAT aconseja valorar subir la dosis o cambiar (U086).'),
    92: ('E2 y guía E1', 'En la comunidad y en primaria, del 35 al 60 % se recupera de forma estable (U384). CANMAT aconseja enseñar a reconocer los primeros síntomas de recaída (U086).'),
    93: ('Guía · E1', 'CANMAT aconseja mirar cada ítem de la escala y tratar lo que queda, como la anhedonia, el sueño o la cognición (U086).'),
    94: ('Guía E1 y E4', 'CANMAT cuenta los episodios previos entre los factores para mantener el antidepresivo dos años o más (U086). Que la depresión progrese sigue en discusión (U049, U377).'),
    95: ('E2 y guía E1', 'El riesgo de conversión desciende con el tiempo en la revisión (U379). Ante una mala respuesta, CANMAT pide reconsiderar un trastorno bipolar no detectado (U086).'),
    96: ('Guía · E1', 'CANMAT pide explorar el suicidio en la entrevista y actuar sobre lo modificable: desesperanza, ansiedad, psicosis, alcohol, sueño, dolor y acceso a medios letales (U086).'),
    97: ('E4 y guía E1', 'Cerca de la mitad de los primeros episodios de la comunidad no se repitió en veintitrés años (U049). CANMAT mantiene el antidepresivo de seis a doce meses tras la remisión (U086).'),
    99: ('Guía · E1', 'CANMAT deja elegir cualquiera de primera línea según eficacia, efectos adversos, presentación clínica, coste y preferencia (U086).'),
    100: ('Empírica · E2', 'En los antidepresivos más recientes, más de la mitad de los ensayos negativos sigue sin publicarse de forma transparente (U388).'),
    101: ('Guía · E1', 'Según CANMAT, muchos pacientes valoran más la función y la calidad de vida que la ausencia de síntomas. Pide comentar con ellos la puntuación (U086).'),
    102: ('Guía · E1', 'En el episodio leve y sin riesgo, CANMAT prefiere la psicoterapia por su balance de beneficios y riesgos, y cuenta con la preferencia y el acceso (U086).'),
    103: ('Guía · E1', 'Si no hay un 20 % de mejoría a las cuatro semanas, CANMAT aconseja valorar un aumento de dosis o un cambio (U086).'),
    104: ('Guía · E1', 'CANMAT pide revisar el diagnóstico, la comorbilidad y la toma, y pesar el aumento de dosis frente a sus efectos adversos (U086).'),
    105: ('Guía · E1', 'Causas de mala respuesta, según CANMAT: diagnóstico erróneo, como el bipolar no detectado, dosis, tiempo, toma irregular, trauma y comorbilidad (U086).'),
    106: ('Guía · E1', 'CANMAT recomienda de seis a doce meses tras la remisión, y dos años o más si hay factores de riesgo de recurrencia (U086).'),
    107: ('Guía · E1', 'Si los síntomas son intensos al bajar, CANMAT aconseja volver a la dosis previa y seguir más despacio, o pasar a fluoxetina (U086).'),
    108: ('Guía · E1', 'CANMAT aconseja bajar durante semanas o meses, espaciar más los últimos pasos, sumar psicoterapia si se puede y vigilar con una escala (U086).'),
    109: ('Guía · E1', 'CANMAT empieza por la psicoterapia en la depresión leve, admite el fármaco o la psicoterapia en la moderada y suma los dos en la grave (U086).'),
    111: ('Guía · E1', 'CANMAT pide contar con la gravedad, el riesgo, la respuesta en episodios anteriores, la preferencia y la disponibilidad (U086).'),
    112: ('Guía · E1', 'Si el primero falla, CANMAT empieza por revisar el diagnóstico. Para elegir, solo da peso a dos especificadores: la psicosis y el patrón estacional (U086).'),
    113: ('Guía · E1', 'CANMAT asigna tratamiento propio a la forma psicótica y a la catatónica, y deja las demás a los antidepresivos de primera línea (U086).'),
    114: ('Guía · E1', 'CANMAT pide valorar la función sexual antes de empezar, preguntar por los efectos adversos en dos semanas y vigilar el peso si el fármaco engorda (U086).'),
    115: ('Guía · E1', 'CANMAT reserva la concentración en sangre a los tricíclicos y a la mala respuesta, y el electrocardiograma, al cardiópata que toma fármacos que alargan el QT (U086).'),
    116: ('Guía · E1', 'Con riesgo de sobredosis, CANMAT prefiere los ISRS. Su plan de seguridad incluye retirar del entorno los medios y la medicación sobrante (U086).'),
    117: ('Guía E1; registro', 'CANMAT deja los IMAO en tercera línea y pide explicar qué fármacos y alimentos evitar (U086). En España, la fenelzina no figura en el registro (N36).'),
    118: ('Guía · E1', 'CANMAT destaca su seguridad a corto plazo y advierte del apetito, el peso y el riesgo metabólico a largo plazo (U086).'),
    119: ('Ficha técnica; E4', 'Las fichas avisan de la hipotensión ortostática y del priapismo (N12, N13). El riesgo de la sobredosis aumentó con la dosis (U488).'),
    120: ('Guía E1; ficha', 'CANMAT la cita entre los fármacos con posible ventaja cognitiva y menos disfunción sexual (U086). En el metabolizador lento de CYP2D6, el máximo es 10 mg (N07).'),
    121: ('Ficha; guía E1', 'El control de las enzimas hepáticas antes y durante el tratamiento es obligatorio (N09). CANMAT la cita entre los que menos alteran la función sexual (U086).'),
    122: ('Guía · E1', 'CANMAT atribuye a la duloxetina y otros duales más beneficio si hay dolor. Advierte de la tensión y de un riesgo moderado de síntomas de retirada (U086).'),
    123: ('Ficha técnica', 'La ficha europea la limita a quien no respondió a dos antidepresivos. La contraindican un aneurisma, una hemorragia cerebral o un infarto reciente (N06). En bipolares: Atlas, p. 818.'),
    124: ('Guía · E1', 'CANMAT elige la psicoterapia por eficacia, disponibilidad y preferencia. Sus resultados valen para terapeutas formados, no para mezclas de técnicas (U086).'),
    125: ('Guía · E1', 'CANMAT aconseja cambiar si no hubo respuesta o se tolera mal, y añadir si la respuesta fue parcial (U086).'),
    126: ('Guía · E1', 'CANMAT sitúa la lamotrigina en la tercera línea de los fármacos que se añaden (U086).'),
    127: ('Guía · E1', 'CANMAT deja en segunda línea la quetiapina, por sedación y riesgo metabólico; la esketamina, por la vigilancia, y el litio, por las analíticas y sus ensayos antiguos (U086).'),
    128: ('Registro de ensayo', 'El ensayo de 104 pacientes (U402) excluyó la psicosis, el trastorno bipolar I y II y el consumo problemático moderado o grave (N35).'),
    129: ('Guía · E1', 'CANMAT no recomienda la prueba de rutina. Reserva la concentración en sangre a los tricíclicos y a la mala respuesta (U086).'),
    130: ('Guía · E1', 'Ante la mala respuesta, CANMAT revisa antes el diagnóstico, la dosis, el tiempo y la toma. Considera la psilocibina en investigación (U086).'),
}

_POR_CLAVE = {v['clave']: et for d in (REFS, NORMAS) for et, v in d.items()}


PIE = {  # forma abreviada para la línea de fuentes, si la lámina no citaba ya la fuente
    'U086': 'CANMAT, 2024; E1', 'U495': '2017; E6', 'U496': 'Endocrine Society, 2008; E1', 'U497': 'STAR*D-Child, 2006; E4',
    'U498': 'guía europea, 2023; E1', 'N01': 'DSM-5-TR', 'N02': 'CIE-11', 'N32': 'NICE, 2019; E1', 'N33': '2020', 'N34': '2020; E6',
    'N35': 'registro', 'N36': 'CIMA'}


PIE_LLENO = {7, 46, 62, 70, 72, 73, 77, 78, 81, 85, 87, 128}  # sin sitio en la línea de fuentes: basta la clave del texto


def consulta(h):
    """Devuelve la casilla de la página, anota sus fuentes en la bibliografía y completa la línea del pie."""
    ev, texto = CONSULTA[h.num]
    claves = list(dict.fromkeys(re.findall(r'\b[UN]\d{2,3}\b', texto)))
    for k in claves:
        cita(_POR_CLAVE[k], h.num)
    faltan = [k for k in claves if k not in h.fuentes]
    if faltan and h.num not in PIE_LLENO:
        h.finf = h.t(h.finf, 790, '  |  ' + ', '.join('%s (%s)' % (k, PIE[k]) if k in PIE else k for k in faltan), MED, 9, GRIS, maxw=M1 - h.finf)
    return 'Para la consulta', ev, texto
