"""Atlas v4.25 · discurso por ediciones de los manuales en las diecisiete monografías del capítulo 14 que no lo tenían.

Una lámina por monografía, colocada tras la ficha: a la izquierda, la calificación de Schatzberg 2024 (tabla 49-1, adaptada de
Strakowski, 2020) y las discrepancias entre ediciones; a la derecha, el discurso fechado de los manuales (Stahl 2000, 2008, 2010 y
2013; Ghaemi 2008 y 2019; Schatzberg 2017 y 2024; Prescriber's Guide 2021). Las páginas de Ghaemi 2019 se citan por sección, porque
la extracción del libro no conserva la paginación; la Prescriber's Guide, por monografía; Schatzberg 2017, por capítulo.

Claves: E = ensayo o revisión citados por el manual; F = ficha o documento regulatorio; G = guía; H = opinión fechada de manual;
I = lectura del atlas. No prescriptivo.
"""
from pages43 import tag_ok
from pages41 import panel, subtitle, para, chip
import layout31 as L
from layout31 import new_page, text, rect_top, line_top, sw
from layout31 import PURPLE, OCHRE, NAVY, INK, GRAY, LINE, TEAL
from pages103 import discourse, blocks

PG = None
POS = {}


def pg_new(name):
    return POS[name]


ALLK = 'L26, L07, L01, L11, L08, L27, L03, L10, L12'
LEGEND = ('X aprobada por la FDA · A ensayos doble ciego replicados o metaanálisis · B al menos un ensayo doble ciego controlado con '
          'placebo · C ensayos no controlados u opinión de experto · D evidencia mínima o ensayos fallidos · Y aprobada en jóvenes.')


def grade_card(it, x0, t0, x1, t1, grades, cardnote):
    panel(it, x0, t0, x1, t1, 'Schatzberg 2024 · tabla 49-1 (L12)', accent=TEAL)
    cols = ('Manía', 'Depresión', 'Mantenimiento')
    w = (x1 - x0 - 36) / 3.0
    y = t0 + 50
    for k, c in enumerate(cols):
        xc = x0 + 18 + k * w
        it.append(text(xc, y, c, 'Roboto-Medium', 9.4, GRAY))
        if k:
            it.append(line_top(xc - 8, y - 10, xc - 8, y + 36, stroke=LINE, lw=0.8))
        if grades is None:
            it.append(text(xc, y + 28, '—', 'Roboto-Bold', 20, LINE))
            continue
        g = grades[k]
        letter, small = (g, '') if isinstance(g, str) else g
        it.append(text(xc, y + 28, letter, 'Roboto-Bold', 22, NAVY))
        if small:
            it.append(text(xc + sw(letter, 'Roboto-Bold', 22) + 8, y + 26, small, 'Roboto-Regular', 8.6, GRAY))
    y = para(it, x0 + 18, y + 54, LEGEND, x1 - x0 - 36, size=8.2, lead=10.4, color=GRAY)
    y = para(it, x0 + 18, y + 6, cardnote, x1 - x0 - 36, size=9.0, lead=11.6, color=INK)
    if y > t1 + 2:
        L.WARN.append('tabla 49-1: nota hasta %.0f (panel hasta %.0f)' % (y, t1))


def _edplate(n, part, key, drug, rt, keys, sub, grades, cardnote, disc, conf, extra=''):
    nl = sum(len(b) for _y, _h, b in disc)
    dsz = 12.0 if nl < 900 else (11.0 if nl < 1300 else (10.6 if nl < 1700 else 10.2))
    nc = sum(len(b) for _t, _p, b in conf)
    bsz = 11.4 if nc < 800 else 11.0
    tag = 'H · manuales fechados: %s | G · L12, tabla 49-1 | I · lectura del atlas | relación con pp. %d–%d%s' % (
        keys, pg_new(key + 'time'), pg_new(key + 'file'), extra)
    it = new_page('%s: discurso por ediciones de los manuales (2000–2024)' % drug, 'PARTE %s  ·  MONOGRAFÍA · %s' % (part, rt),
                  tag_ok(tag), n)
    assert sw(sub, 'Roboto-Regular', 12.5) < 1090, sub
    subtitle(it, sub)
    t0 = 128.0
    grade_card(it, 50, t0, 560, t0 + 162, grades, cardnote)
    blocks(it, 50, t0 + 174, 560, 790, 'Discrepancias entre ediciones', conf, size=bsz, lead=bsz * 1.36, where=key + 'ed')
    discourse(it, 571, t0, 1141, 790, 'Discurso de los manuales, por edición', disc, size=dsz, lead=dsz * 1.36, where=key + 'ed')
    return it


NOTAB = 'El fármaco no figura en la tabla 49-1.'


# ------------------------------------------------------------------ litio
LITH_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 266 y 282)',
     'Trata la manía y la hipomanía y fue el primer fármaco que demostró prevenir las recurrencias; puede tratar y prevenir la '
     'depresión bipolar. Rinde menos en la ciclación rápida y en los episodios mixtos. Es el referente del mantenimiento y el único '
     'autorizado para él; el valproato se le suma como excelente primera elección.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 73, 171 y 241)',
     'Con la definición estricta de eutimizante, «solo el litio» cumple el criterio. Es con mucho el mejor probado en la prevención de '
     'ambos polos; en la manía mixta rinde menos que los anticonvulsivos, y en la ciclación rápida carbamazepina y divalproato se le '
     'igualan en los ensayos directos. Recomienda explicar al paciente sus beneficios en mortalidad y cognición.'),
    (2008, 'Stahl, 3.ª ed. (L07, pág. 671)',
     'Probado en la manía, sobre todo eufórica; algunos expertos lo ven menos eficaz en la ciclación rápida y en lo mixto. Previene la '
     'manía y el suicidio, y su efecto en la fase depresiva está menos establecido. Su uso decae entre los prescriptores jóvenes por las '
     'opciones nuevas, los efectos adversos, la monitorización y la falta de promoción.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 371–372)',
     'El experto se aleja de la monoterapia a dosis altas para la manía eufórica: el litio pasa a formar parte de una cartera, a menudo '
     'en una toma diaria y a dosis menores. Su eficacia iguala o supera a la del valproato en los episodios maníacos, depresivos o '
     'mixtos, aunque se prescribe menos, y reduce el suicidio.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, caps. 36 y 47)',
     'Más de sesenta años después de Cade (1949) sigue siendo uno de los tratamientos más eficaces, y es el fármaco más estudiado en '
     'el mantenimiento.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, eutimizantes y consultas)',
     'Propone litio a dosis bajas para todo paciente bipolar o unipolar por sus beneficios en mortalidad y demencia. Excepciones: en el '
     'episodio mixto agudo, divalproato y carbamazepina están probados como más eficaces; en la ciclación rápida, litio, divalproato o '
     'lamotrigina solos son ineficaces, y el litio se asocia a divalproato o carbamazepina.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     '«Eutimizante original», todavía de primera línea, que «puede estar infrautilizado» por ser antiguo y poco promocionado. Rinde '
     'mejor en la manía eufórica; enumera como desventajas la manía disfórica, la mixta y la de ciclación rápida, y la fase depresiva.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 37, págs. 981 y 997; cap. 49)',
     'Las guías actuales lo sitúan primero en la manía aguda, salvo con rasgos mixtos, consumo de sustancias o falta de respuesta '
     'previa; tras setenta años «sigue siendo una sólida opción de primera línea» y el tratamiento más estudiado.'),
]


def lithed(n, part):
    return _edplate(
        n, part, 'lith', 'Litio', 'LITIO IV', 'L26, L07, L01, L08, L27, L03, L10, L12',
        'Ninguna edición discute la profilaxis ni el efecto antisuicida; cambia el peso que cada autor da a lo mixto, a la ciclación '
        'rápida y a la depresión.',
        ('X, Y', 'A', 'X, Y'),
        'Aprobado por la FDA en la manía y en el mantenimiento, también en jóvenes; en la depresión, ensayos replicados o metaanálisis '
        'sin indicación propia.',
        LITH_DISC, [
            ('Ciclación rápida y episodios mixtos', 'H · E',
             'Desde 2000 los manuales repiten que el litio rinde menos en la ciclación rápida y en lo mixto (L26, L07, L10). Ghaemi lo '
             'precisa con los ensayos directos: en la ciclación rápida ningún eutimizante solo basta, y en la manía mixta divalproato y '
             'carbamazepina superan al litio (L01, 2008; L03, 2019). Schatzberg 2024 excluye la manía con rasgos mixtos de la primera '
             'elección (L12).'),
            ('La depresión bipolar', 'H · E',
             'Stahl la daba por «menos establecida» (L07, 2008) y la Prescriber\'s Guide la cuenta entre las desventajas (L10, 2021); la '
             'tabla de 2024 le asigna una «A», es decir, ensayos doble ciego replicados o metaanálisis (L12).'),
            ('Qué prevalece', 'I',
             'Prevalece el acuerdo de todas las ediciones en la profilaxis y en el suicidio, con la evidencia de la p. %d. Las reservas '
             'sobre la depresión y la ciclación rápida varían según la edición y según los ensayos que cada autor pondera; el '
             'descenso de su uso que describe Stahl en 2008 obedece a razones ajenas a la eficacia.' % pg_new('lithtime')),
        ])


# ------------------------------------------------------------------ valproato
VAL_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 268, 280 y 282)',
     'El divalproato está autorizado en la fase aguda; la profilaxis a largo plazo «no está tan bien establecida», pero a menudo se usa '
     'en primera línea. En la manía aguda, la primera elección es el litio o el valproato; en el mantenimiento, excelente primera '
     'elección junto al litio.'),
    (2008, 'Stahl, 3.ª ed. (L07, pág. 680)',
     'Probado en la manía y quizá preventivo de la manía; no está establecido en el tratamiento ni en la prevención de la depresión, '
     'aunque puede ayudar a algunos pacientes.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 73, 175, 183 y 241)',
     'Puede cumplir la definición simple de eutimizante por análisis secundarios. Valproato y carbamazepina superan al litio y a la '
     'lamotrigina en los episodios mixtos y son eutimizantes aunque carezcan de indicación de mantenimiento; para lo mixto prefiere el '
     'divalproato.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 372 y 384)',
     'Se prescribe más que el litio. Las asociaciones basadas en la evidencia son un atípico con litio o con valproato; litio con '
     'valproato es una asociación basada en la práctica.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 37)',
     'El divalproato de liberación prolongada superó al placebo en la hipomanía (YMRS 10–20; McElroy, 2010), y un ensayo de ocho '
     'semanas en la depresión fue positivo.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, eutimizantes)',
     'En el único ensayo de mantenimiento controlado con placebo, también el litio se igualó al placebo por la alta respuesta a este y '
     'por el diseño, de modo que el ensayo no podía demostrar nada. En la manía mixta, divalproato y carbamazepina superan al litio.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'De primera línea, y «puede ser el mejor» en los estados mixtos y en la ciclación rápida. Previene mejor las recaídas maníacas que '
     'las depresivas, «estabiliza mejor desde arriba que desde abajo», y solo un tercio de los pacientes logra un alivio suficiente en '
     'monoterapia.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 38, pág. 1016; cap. 49)',
     'Cuatro ensayos pequeños de depresión, con 140 pacientes en total, tres positivos. La manía mixta mejoró más con divalproato que '
     'con litio en dos estudios aleatorizados (Freeman, 1992; Swann, 1997, este con placebo); en el mantenimiento, los pacientes con '
     'manía mixta respondieron igual a ambos. Entre los antiepilépticos, solo la lamotrigina tiene indicación de mantenimiento.'),
]


def valed(n, part):
    return _edplate(
        n, part, 'val', 'Valproato', 'VALPROATO IV', 'L26, L07, L01, L08, L27, L03, L10, L12',
        'Antimaníaco indiscutido desde 2000; el debate de las ediciones es si previene sin indicación y si es el de elección en lo mixto.',
        ('X', 'B', 'B'),
        'Aprobado en la manía; en la depresión y en el mantenimiento, al menos un ensayo doble ciego positivo, sin indicación de la FDA.',
        VAL_DISC, [
            ('Un mantenimiento sin indicación', 'H · E',
             'La profilaxis «no tan bien establecida» de 2000 (L26) llega a 2024 con una «B» y sin indicación de la FDA (L12). Ghaemi lo '
             'considera eutimizante pese a ello (L01, 2008) y atribuye el ensayo fallido a su diseño, en el que tampoco el litio separó '
             'del placebo (L03, 2019).'),
            ('Ciclación rápida', 'H · E',
             'La Prescriber\'s Guide lo da como quizá el mejor en la ciclación rápida (L10, 2021); Ghaemi sostiene que en ella ningún '
             'eutimizante solo es eficaz y que conviene asociarlo al litio (L03, 2019).'),
            ('Qué prevalece', 'I',
             'Prevalecen la eficacia antimaníaca y la ventaja en la manía mixta, sostenidas por ensayos aleatorizados (L12). El '
             'mantenimiento descansa en un ensayo negativo que cada autor lee de forma distinta; la evidencia se recoge en la p. %d.'
             % pg_new('valtime')),
        ])


# ------------------------------------------------------------------ carbamazepina
CBZ_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 269 y 282)',
     'Fue el primer anticonvulsivo que se mostró eficaz en la manía, pero sin autorización de la FDA; su menor documentación, la '
     'sedación y los efectos hematológicos impiden aceptarla en primera línea. En el mantenimiento, monoterapia de tercera línea.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 679 y 683)',
     'Eutimizante de segunda línea: probada en la manía y usada para prevenir sus recurrencias, poco estudiada en la depresión, con '
     'supresión medular e inducción del CYP3A4.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 73, 175 y 183)',
     'Como el valproato, supera al litio y a la lamotrigina en los episodios mixtos y es eutimizante aunque carezca de indicación de '
     'mantenimiento.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 375 y 383)',
     'Autorizada hace poco por la FDA en su forma de liberación controlada de una toma diaria. Hay una relativa falta de estudios '
     'controlados de sus asociaciones; puede unirse a la lamotrigina, y la inducción del CYP3A4 obliga a evitar sustratos como '
     'lurasidona, clozapina, quetiapina, aripiprazol o iloperidona.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 38)',
     'La tabla 38-3 reúne dieciocho estudios controlados o cuasicontrolados de mantenimiento con carbamazepina u oxcarbazepina.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, trastornos afectivos y consultas)',
     'Mejor que el litio en la manía mixta; en la ciclación rápida, el litio se asocia a la carbamazepina o al divalproato.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'El primer anticonvulsivo de uso amplio en el trastorno bipolar, hoy autorizado en la manía aguda y en la mixta. La forma de '
     'liberación prolongada tiene mejor evidencia y tolerabilidad, y puede ser eficaz en la depresión y en el mantenimiento.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 39, págs. 1041 y 1057)',
     'En el mantenimiento, el litio fue mejor en conjunto (Greil, 1997); el reanálisis asignó el litio al trastorno «clásico» y la '
     'carbamazepina al «no clásico»: TB II, delirios incongruentes y comorbilidad (Greil, 1998). La forma de liberación prolongada y el '
     'bajo riesgo metabólico pueden llevar a revisar su papel.'),
]


def cbzed(n, part):
    return _edplate(
        n, part, 'cbz', 'Carbamazepina', 'CARBAMAZEPINA IV', 'L26, L07, L01, L08, L27, L03, L10, L12',
        'De tercera línea en 2000 a autorizada en la manía aguda y mixta: cambió la ficha; el lugar en el mantenimiento sigue en discusión.',
        ('X', 'C', 'B'),
        'Aprobada en la manía (liberación prolongada); en la depresión, solo ensayos no controlados u opinión; en el mantenimiento, al '
        'menos un ensayo doble ciego positivo.',
        CBZ_DISC, [
            ('De la tercera línea a la autorización', 'F · H',
             'La carbamazepina pasa de no aceptada en primera línea (L26, 2000) a autorizada en la manía aguda y mixta (L08, 2013; L10, '
             '2021). Cambió la ficha, con la forma de liberación prolongada, y no el cuerpo de ensayos de mantenimiento, que sigue en '
             'una «B» (L12, 2024).'),
            ('El subgrupo de Greil', 'E · I',
             'La preferencia por la carbamazepina en el trastorno «no clásico» procede del análisis de subgrupos de un solo ensayo '
             '(Greil, 1998, en L12). Es una hipótesis por replicar, no una indicación.'),
            ('Qué prevalece', 'I',
             'Prevalece su eficacia en la manía y en la manía mixta; en el mantenimiento rindió menos que el litio en el ensayo directo. '
             'Las interacciones por el CYP3A4 condicionan la elección más que la eficacia; la evidencia se recoge en la p. %d.'
             % pg_new('cbztime')),
        ])


# ------------------------------------------------------------------ lamotrigina
LAMO_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 269–270 y 282)',
     'Autorizada como anticonvulsivo, no como eutimizante. Hay informes de que estabiliza los episodios maníacos y mixtos y puede '
     'ayudar en los depresivos, con ensayos en curso; tercera línea en el mantenimiento.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 682 y 685)',
     'Autorizada para prevenir la recurrencia de ambos polos. La FDA no la autoriza en la depresión bipolar, pero la mayoría de los '
     'expertos la cree eficaz y ha desplazado a los antidepresivos en primera línea, «por los resultados de la práctica clínica más que '
     'por la evidencia de los ensayos». No es eficaz en la manía.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 73, 154 y 241)',
     '«El eutimizante prototípico» resulta ineficaz en todas las fases agudas, con varios estudios doble ciego iguales al placebo; la '
     'prefiere para la profilaxis de la depresión.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 375–376 y 383)',
     'Mantiene el texto de 2008 sobre los expertos y la FDA. La asociación con quetiapina une los dos fármacos con, posiblemente, la '
     'mejor evidencia en monoterapia.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 40)',
     'En el análisis agrupado de Goodwin (2004), solo la lamotrigina retrasó la recaída depresiva frente al placebo; en un estudio '
     'abierto no difirió del litio (Licht, 2010).'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, eutimizantes y consultas)',
     'Repetidamente ineficaz en la manía aguda y en la depresión aguda, bipolar o unipolar. Previene más la depresión que la manía, y '
     'los diseños enriquecidos no demuestran que supere al litio.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'De primera línea y quizá la mejor para la depresión bipolar; trata «desde abajo» mejor que desde arriba y previene ambos polos, '
     'quizá mejor el depresivo.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 41, pág. 1103)',
     'Las guías varían; la ISBD la designa de forma constante como primera línea en la depresión bipolar aguda y en el mantenimiento, '
     'por una eficacia comparable a la de la OFC y la quetiapina y un perfil benigno.'),
]


def lamoed(n, part):
    return _edplate(
        n, part, 'lamo', 'Lamotrigina', 'LAMOTRIGINA IV', 'L26, L07, L01, L08, L27, L03, L10, L12',
        'Todos aceptan que previene la depresión; la eficacia en la depresión aguda es la discrepancia más larga y explícita de la serie.',
        ('D', 'A', 'X'),
        'Sin eficacia en la manía; en la depresión, ensayos replicados o metaanálisis sin indicación; aprobada en el mantenimiento.',
        LAMO_DISC, [
            ('La depresión aguda', 'H · E · G',
             'Para Stahl y la Prescriber\'s Guide es eficaz (L07, 2008; L10, 2021); para Ghaemi, ineficaz en todas las fases agudas '
             '(L01, 2008; L03, 2019). Schatzberg 2024 le asigna una «A» y recoge la primera línea de la ISBD (L12).'),
            ('Práctica frente a ensayo', 'H · I',
             'El propio Stahl reconoce que su lugar en la depresión se apoya en la práctica clínica más que en los ensayos (L07, 2008), '
             'y mantiene el texto en 2013 (L08). Es la única edición que declara de forma expresa esa base.'),
            ('Qué prevalece', 'I',
             'Prevalece la prevención de la depresión, con indicación de la FDA y acuerdo de todos los autores. En la depresión aguda, '
             'la «A» de 2024 descansa en agregados de efecto modesto; la evidencia se recoge en la p. %d.' % pg_new('lamotime')),
        ])


# ------------------------------------------------------------------ oxcarbazepina
OXC_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26)', 'El manual no la menciona.'),
    (2008, 'Stahl, 3.ª ed. (L07, pág. 683)',
     'No establecida en el trastorno bipolar; la semejanza de mecanismo con la carbamazepina «sugiere» efectos parecidos.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 189 y 241)',
     'Los anticonvulsivos nuevos, salvo la lamotrigina, son menos eficaces y «en general se han demostrado ineficaces en la manía '
     'aguda»; sin papel en monoterapia en el TB I, con posible beneficio en el TB II o como coadyuvantes. La sitúa en el escalón de los '
     'casos refractarios.'),
    (2013, 'Stahl, 4.ª ed. (L08, pág. 379)',
     'Menos sedante, con menos toxicidad medular y menos interacciones por el CYP3A4; «nunca se ha demostrado» que funcione como '
     'eutimizante, y se usa fuera de ficha, sobre todo en la manía.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 38)',
     'Una revisión Cochrane de 2008 juzgó insuficientes los datos para recomendarla en el mantenimiento; el único ensayo multicéntrico '
     'con placebo, pediátrico, fue negativo (Wagner, 2006).'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, eutimizantes y resumen)',
     '«Ineficaz, a diferencia de la carbamazepina». Ella, su metabolito licarbazepina y la eslicarbazepina se han demostrado ineficaces '
     'en la manía aguda y en la profilaxis; compartir efectos adversos no implica compartir eficacia.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'Alguna evidencia en la manía aguda; la guía de la APA la recoge como opción aguda y de mantenimiento. Menos investigada que la '
     'carbamazepina, la sitúa como potenciador de segunda línea.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 39, págs. 1028 y 1057; cap. 49)',
     'Nunca se pidió la autorización de la FDA. Algunos clínicos la consideran alternativa por su manejo más sencillo (APA, 2002), con '
     'un uso limitado por la falta de datos y quizá menos eficaz en la manía grave o psicótica; su uso en la manía aguda «no está '
     'respaldado por la evidencia».'),
]


def oxced(n, part):
    return _edplate(
        n, part, 'oxc', 'Oxcarbazepina', 'OXCARBAZEPINA IV', 'L07, L01, L08, L27, L03, L10, L12',
        'Ausente en 2000, inferida de la carbamazepina en 2008 y declarada sin respaldo en 2024: la historia de una analogía sin ensayo.',
        None,
        NOTAB + ' Schatzberg 2024 juzga que su uso en la manía aguda «no está respaldado por la evidencia» (L12, cap. 49).',
        OXC_DISC, [
            ('La analogía con la carbamazepina', 'H · E',
             'Stahl infiere la eficacia de la semejanza de mecanismo (L07, 2008) y describe su uso fuera de ficha (L08, 2013); Ghaemi '
             'responde que compartir efectos adversos no implica compartir eficacia y la da por ineficaz (L03, 2019).'),
            ('Guía frente a ensayo', 'G · E',
             'La opción de la guía de la APA que recoge la Prescriber\'s Guide (L10, 2021) se apoyó en la sencillez de uso (L12, 2024); '
             'el único ensayo multicéntrico con placebo fue negativo (L27, 2017).'),
            ('Qué prevalece', 'I',
             'Prevalece la ausencia de prueba: ningún ensayo positivo con placebo y un juicio expreso en contra en la manía aguda en '
             '2024. La evidencia se recoge en la p. %d.' % pg_new('oxctime')),
        ])


# ------------------------------------------------------------------ quetiapina
QUET_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, pág. 435)',
     'Los estudios «empiezan a mostrar» que puede mejorar el ánimo en las fases maníaca y depresiva.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 415 y 694)',
     'Eficacia establecida en la manía y eficaz en la depresión bipolar; prácticamente sin síntomas extrapiramidales ni elevación de la '
     'prolactina.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 175, 209 y 241)',
     'Su evidencia en la depresión es mejor que la de la lamotrigina o la olanzapina, aunque el beneficio podría deberse sobre todo al '
     'estado mixto depresivo, y se confunde la eficacia aguda con el beneficio a largo plazo. La prefiere, con aripiprazol o '
     'ziprasidona, en la depresión bipolar.'),
    (2010, 'Stahl, Illustrated (L11, págs. 118–119)',
     'La única monoterapia autorizada en la depresión bipolar; a menudo se infradosifica.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 187 y 381)',
     'Autorizada en la depresión bipolar y como potenciación de ISRS o IRSN; sigue siendo la única con esa indicación bipolar, mientras '
     'la lurasidona suma varios ensayos positivos.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 27)',
     'Eficaz y bien tolerada en la manía y en la depresión bipolar; ensayo positivo con 300 y 600 mg (Calabrese, 2005).'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, antipsicóticos, trastornos afectivos y consultas)',
     'Beneficio «probablemente sobreestimado»: los bloqueantes dopaminérgicos ayudan sobre todo cuando la depresión bipolar es mixta. '
     'Apenas hay casos de manía inducida por quetiapina, y la infradosificación es un error frecuente.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'Autorizada en la manía, sola o con litio o valproato, en el mantenimiento y en la depresión bipolar; su eficacia puede '
     'infravalorarse por la infradosificación.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 28, pág. 742; cap. 49)',
     'Los dos ensayos de depresión llevaron a la autorización de la FDA. En el mantenimiento solo está autorizada asociada a litio o '
     'divalproato, con alguna evidencia de prevención de ambos polos (Miura, 2014).'),
]


def queted(n, part):
    return _edplate(
        n, part, 'quet', 'Quetiapina', 'QUETIAPINA IV', 'L26, L07, L01, L11, L08, L27, L03, L10, L12',
        'De promesa en 2000 a única monoterapia autorizada en la depresión bipolar; Ghaemi discute si es antidepresiva o antimixta.',
        ('X, Y', 'X', ('X', 'con Li o DVP')),
        'Aprobada en la manía, también en jóvenes, y en la depresión; en el mantenimiento, solo como asociación a litio o divalproato.',
        QUET_DISC, [
            ('Antidepresiva o antimixta', 'H · E · I',
             'Para Stahl, Schatzberg y la Prescriber\'s Guide es antidepresiva (L07, L27, L10); para Ghaemi, el beneficio se concentra en '
             'la depresión mixta y está «probablemente sobreestimado» (L01, 2008; L03, 2019). Los ensayos de registro no seleccionaron '
             'por rasgos mixtos, de modo que no zanjan la cuestión.'),
            ('Mantenimiento en monoterapia', 'F · H',
             'La Prescriber\'s Guide la da por autorizada en el mantenimiento (L10, 2021); Schatzberg precisa que la indicación de la FDA '
             'es solo en asociación con litio o divalproato (L12, 2024).'),
            ('Qué prevalece', 'I',
             'Prevalecen los ensayos de depresión con indicación de la FDA; la lectura antimixta es hipótesis (H) por contrastar en '
             'muestras seleccionadas. La evidencia se recoge en la p. %d.' % pg_new('quettime')),
        ])


# ------------------------------------------------------------------ ziprasidona
ZIP_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, pág. 436)',
     'La inhibición de la recaptación de serotonina y noradrenalina «predeciría» acciones antidepresivas y ansiolíticas, en estudio.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 694 y 717–718)',
     'Eficacia establecida en la manía. Propone asociaciones con ella para la depresión bipolar más resistente: ziprasidona y litio a '
     'dosis plenas, con selegilina transdérmica o venlafaxina a dosis altas.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 77, 207 y 241)',
     'Un estudio doble ciego en la manía y «ni uno solo» de mantenimiento. Aun así la prefiere, con quetiapina o aripiprazol, en la '
     'depresión bipolar.'),
    (2010, 'Stahl, Illustrated (L11, pág. 120)',
     'Autorizada en la manía aguda y mixta y en el mantenimiento; a menudo se infradosifica.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 30)',
     'En un análisis post hoc de la manía disfórica mejoraron la manía y la depresión (Stahl, 2010); asociada a litio o valproato, '
     'prolongó el tiempo hasta la intervención en el mantenimiento (Bowden, 2010).'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, trastornos afectivos y consultas)',
     'Con la lurasidona, es uno de los dos fármacos probados en ensayos aleatorizados en la depresión mixta unipolar. Puede causar manía, '
     'pero menos que los agonistas monoaminérgicos.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)", 'Se usa a menudo en el mantenimiento a largo plazo del trastorno bipolar.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49)',
     'Mantenimiento solo en asociación; «evidencia limitada» de eficacia antidepresiva aguda y de utilidad para prevenir la recaída '
     'depresiva en monoterapia.'),
]


def ziped(n, part):
    return _edplate(
        n, part, 'zip', 'Ziprasidona', 'ZIPRASIDONA IV', 'L26, L07, L01, L11, L27, L03, L10, L12',
        'La promesa antidepresiva de 2000 no se confirmó en la depresión bipolar; el mantenimiento llegó por la vía de la asociación.',
        ('X', 'D', ('X', 'con Li o DVP')),
        'Aprobada en la manía; en la depresión, evidencia mínima o ensayos fallidos; en el mantenimiento, solo como asociación.',
        ZIP_DISC, [
            ('¿Eutimizante?', 'H · E · F',
             'En 2008 Ghaemi no hallaba ningún estudio de mantenimiento (L01); el ensayo de asociación posterior (Bowden, 2010, en L27) '
             'dio la indicación en combinación que recogen Stahl 2010 y Schatzberg 2024 (L11, L12).'),
            ('La promesa antidepresiva', 'H · E',
             'Stahl predijo un efecto antidepresivo por la inhibición de la recaptación (L26, 2000); en 2024 recibe una «D» en la '
             'depresión bipolar (L12). Ghaemi le reconoce un efecto en la depresión mixta unipolar (L03, 2019): el perfil cambia según la '
             'población estudiada.'),
            ('Qué prevalece', 'I',
             'Prevalecen la eficacia antimaníaca y el mantenimiento en asociación; en la depresión bipolar no hay base. La evidencia se '
             'recoge en la p. %d.' % pg_new('ziptime')),
        ])


# ------------------------------------------------------------------ clozapina
CLOZ_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, pág. 445)',
     'La sitúa en el algoritmo de la esquizofrenia: con la polifarmacia, segunda o tercera línea para los síntomas positivos.'),
    (2008, 'Stahl, 3.ª ed. (L07, pág. 429)',
     'El único atípico que ha demostrado reducir el suicidio, en la esquizofrenia; el litio es el único eutimizante que lo ha '
     'demostrado en el trastorno bipolar.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 207, 241 y 274)',
     'Un estudio doble ciego en la manía. En el algoritmo de los casos refractarios: «añadir clozapina» y después considerar la TEC. '
     'Comparte con la olanzapina el riesgo metabólico.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 25)',
     'Series de casos y estudios abiertos en el trastorno bipolar resistente y en la ciclación rápida: menos hospitalizaciones, menos '
     'polifarmacia y menos ciclación.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, resumen y tratamientos futuros)',
     'Bloqueo dopaminérgico y serotoninérgico leve, mucho menor que el de otros antipsicóticos; indicada por la FDA en la esquizofrenia. '
     'El tratamiento más eficaz de la esquizofrenia es la clozapina, y el del trastorno bipolar, todavía el litio.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'Muchos pacientes bipolares responden cuando fallan otros fármacos y pueden reducir a la mitad sus síntomas; puede prevenir la '
     'recurrencia maníaca.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49)',
     'Eficacia notable en grandes series de casos de manía refractaria, pero «no se ha estudiado en ensayos controlados con placebo en '
     'la manía».'),
]


def clozed(n, part):
    return _edplate(
        n, part, 'cloz', 'Clozapina', 'CLOZAPINA IV', 'L26, L07, L01, L27, L03, L10, L12',
        'Todas las ediciones la reservan para la resistencia, siempre con series de casos y estudios abiertos, nunca con un ensayo con placebo.',
        ('C', 'D', 'C'),
        'En la manía y en el mantenimiento, ensayos no controlados u opinión de experto; en la depresión, evidencia mínima.',
        CLOZ_DISC, [
            ('Resistencia sin ensayo', 'H · E',
             'De 2008 a 2024 la clozapina aparece en el último escalón de la resistencia (L01, L10, L12), con series de casos y estudios '
             'abiertos como base (L27, 2017) y sin ningún ensayo controlado con placebo en la manía (L12, 2024).'),
            ('La depresión', 'H',
             'La Prescriber\'s Guide describe una reducción de la mitad de los síntomas sin distinguir polos (L10, 2021); la tabla de 2024 '
             'le asigna una «D» en la depresión (L12).'),
            ('Qué prevalece', 'I',
             'Prevalece un uso de experto en la manía refractaria, apoyado en pruebas observacionales y sin ensayo controlado. La '
             'evidencia se recoge en la p. %d.' % pg_new('cloztime')),
        ])


# ------------------------------------------------------------------ brexpiprazol
BREX_DISC = [
    (2013, 'Stahl, 4.ª ed. (L08, págs. 159 y 169)',
     'En fase avanzada de desarrollo, el segundo «pip»; antidepresivo potencial por su agonismo parcial 5-HT1A.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 29)',
     'Indicado por la FDA en la esquizofrenia y como coadyuvante en el trastorno depresivo mayor; sin indicación bipolar.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, antipsicóticos y resumen)',
     'Semejante al aripiprazol; el fabricante solo pidió en EE. UU. la indicación coadyuvante en la depresión mayor. Su eficacia '
     'bipolar es «desconocida»: no se ha estudiado en la manía ni en la depresión bipolar.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'No autorizado en la manía, aunque casi todos los atípicos aprobados en la esquizofrenia han resultado eficaces en ella; '
     'autorizado como coadyuvante antidepresivo.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, tabla 49-1)',
     'Calificado con «C» en la manía y «D» en la depresión y en el mantenimiento.'),
]


def brexed(n, part):
    return _edplate(
        n, part, 'brex', 'Brexpiprazol', 'BREXPIPRAZOL IV', 'L08, L27, L03, L10, L12',
        'Ausente de los manuales hasta 2013; su lugar en el trastorno bipolar se infiere de la clase y del aripiprazol, sin ensayos propios.',
        ('C', 'D', 'D'),
        'En la manía, solo opinión o ensayos no controlados; en la depresión y en el mantenimiento, evidencia mínima.',
        BREX_DISC, [
            ('Extrapolación desde la clase', 'H',
             'La Prescriber\'s Guide razona por la clase: casi todos los atípicos aprobados en la esquizofrenia son eficaces en la manía '
             '(L10, 2021). Ghaemi lo rechaza: sin estudios, la eficacia es desconocida (L03, 2019). La «C» de 2024 (L12) equivale a '
             'opinión de experto.'),
            ('El agonismo parcial como promesa', 'H · F',
             'El agonismo parcial 5-HT1A que Stahl anunciaba como antidepresivo (L08, 2013) se tradujo en una indicación coadyuvante en '
             'la depresión mayor (L27, L03), no en la bipolar.'),
            ('Qué prevalece', 'I',
             'Prevalece la ausencia de ensayos bipolares; todo lo demás es inferencia. La evidencia se recoge en la p. %d.'
             % pg_new('brextime')),
        ])


# ------------------------------------------------------------------ ISRS
AD_NOTE = NOTAB + ' Para Schatzberg 2024 los antidepresivos son, «como mucho, una opción coadyuvante» (L12, cap. 49).'
SSRI_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 153 y 283)',
     'Asociados al litio o a otros eutimizantes pueden reducir los episodios depresivos, pero pueden virar a la manía, a la manía mixta '
     'o a una ciclación rápida caótica, sobre todo sin eutimizante. La «depresión resistente» con agitación puede ser un trastorno '
     'bipolar no reconocido.'),
    (2008, 'Stahl, 3.ª ed. (L07, pág. 700)',
     'La mayoría de los expertos evita la monoterapia antidepresiva y empieza por lamotrigina, litio o atípicos; añadir un '
     'antidepresivo es objeto de debate.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 222–224)',
     'Como clase, viran poco en el TB II, no así en el TB I: la fluoxetina tiene un riesgo parecido al de los tricíclicos en el TB I, y '
     'la paroxetina y la sertralina, menor. Añadidos a eutimizantes, paroxetina, imipramina y bupropión no superaron al placebo.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 162 y 382)',
     'La fluoxetina se asocia a la olanzapina en la depresión resistente y en la bipolar, con un antagonismo 5-HT2C propio que se suma. '
     'Muchas guías permiten añadir antidepresivos a los eutimizantes, «quizá prefiriendo sobre todo el bupropión y menos los '
     'tricíclicos»; sigue siendo controvertido y depende de dónde se ejerza.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47)',
     'Recomendaciones conservadoras, «evitar los antidepresivos si es posible»; los nuevos viran menos que los tricíclicos y la '
     'tranilcipromina tiene la evidencia más sólida. «El bupropión y los ISRS son agentes habituales de primera línea» asociados a '
     'eutimizantes.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, consultas)',
     'En el ensayo aleatorizado, la paroxetina o el bupropión añadidos a eutimizantes se igualaron al placebo en eficacia y en '
     'inducción de manía.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografías de antidepresivos)",
     'La activación o la agitación pueden ser la inducción de un estado bipolar, sobre todo mixto disfórico del TB II con ideación '
     'suicida.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49)',
     'Evidencia «escasa»: papel limitado en el TB I, quizá mayor en el TB II, y «como mucho una opción coadyuvante», incluida la OFC.'),
]


def ssried(n, part):
    return _edplate(
        n, part, 'ssri', 'ISRS', 'ISRS IV', 'L26, L07, L01, L08, L27, L03, L10, L12',
        'El mayor giro de la serie: de agentes habituales de primera línea en 2017 a, como mucho, coadyuvantes en 2024.',
        None, AD_NOTE, SSRI_DISC, [
            ('De primera línea a coadyuvante', 'H',
             'En 2017 el bupropión y los ISRS son «agentes habituales de primera línea» asociados a eutimizantes (L27); en 2024, «como '
             'mucho una opción coadyuvante» con evidencia escasa (L12). Es el cambio más grande entre dos ediciones del mismo manual.'),
            ('El viraje, fármaco a fármaco', 'H · E',
             'Ghaemi separa el riesgo por fármaco y por tipo de trastorno: la fluoxetina se acerca a los tricíclicos en el TB I, la '
             'paroxetina y la sertralina viran menos y la clase vira poco en el TB II (L01, 2008). Los demás manuales hablan de la clase.'),
            ('Qué prevalece', 'I',
             'Prevalecen los ensayos de asociación negativos (L01, L03) y el juicio de 2024; la excepción es la fluoxetina dentro de la '
             'OFC. La evidencia se recoge en la p. %d.' % pg_new('ssritime')),
        ])


# ------------------------------------------------------------------ bupropión
BUP_DISC = [
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 222–224)',
     'Vira menos que los tricíclicos o la venlafaxina, probablemente en función de la dosis; añadido a eutimizantes no superó al '
     'placebo.'),
    (2013, 'Stahl, 4.ª ed. (L08, pág. 382)',
     'Las guías que permiten añadir un antidepresivo a los eutimizantes prefieren sobre todo el bupropión.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47)', 'Con los ISRS, agente habitual de primera línea asociado a eutimizantes.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, resumen y consultas)',
     '«Como todos los antidepresivos», es ineficaz en la depresión bipolar. Puede causar manía a dosis suficientemente altas, y en '
     'personas sensibles incluso a dosis bajas; su agonismo dopaminérgico es menor que el de la sertralina.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'La inducción de un estado bipolar es posible, «aunque puede ser un problema menos frecuente con el bupropión que con otros '
     'antidepresivos».'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 19, pág. 553; cap. 49)',
     'En un estudio, la venlafaxina viró más que la sertralina y el bupropión añadidos; los antidepresivos quedan como coadyuvantes.'),
]


def buped(n, part):
    return _edplate(
        n, part, 'bup', 'Bupropión', 'BUPROPIÓN IV', 'L01, L08, L27, L03, L10, L12',
        'Todos coinciden en que vira poco; discrepan en si sirve: preferido por las guías que cita Stahl, ineficaz para Ghaemi.',
        None, AD_NOTE, BUP_DISC, [
            ('Preferido o ineficaz', 'H · E',
             'Las guías que recoge Stahl lo prefieren (L08, 2013) y Schatzberg lo cuenta entre los de primera línea (L27, 2017); Ghaemi '
             'lo da por ineficaz, como todos los antidepresivos, con el ensayo de asociación negativo como base (L01, 2008; L03, 2019).'),
            ('Viraje bajo no es viraje nulo', 'H',
             'Todos coinciden en que vira menos que otros antidepresivos (L01, L10, L12), pero Ghaemi subraya que puede causar manía a '
             'dosis altas y, en personas sensibles, a dosis bajas (L03, 2019).'),
            ('Qué prevalece', 'I',
             'Prevalece un viraje menor que el de otros antidepresivos sin eficacia demostrada en asociación. La evidencia se recoge en '
             'la p. %d.' % pg_new('buptime')),
        ])


# ------------------------------------------------------------------ venlafaxina
VENL_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, pág. 291)',
     'Aparece en las asociaciones «heroicas» de la depresión resistente unipolar, con estimulantes o con pramipexol.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 717–718)',
     'A dosis altas, con ziprasidona y litio a dosis plenas, en una asociación para la depresión bipolar más resistente.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 223–224)', 'Vira a la manía 2,5 veces más que el bupropión o la sertralina.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, aspectos legales)',
     'Entre los antidepresivos modernos, el de mayor riesgo de manía, con casos judiciales por ello.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'La activación puede ser la inducción de un estado mixto disfórico del TB II; puede requerir añadir litio, un eutimizante o un '
     'atípico, o retirarla.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 19, pág. 553)',
     'En la depresión del TB I con eutimizantes, viró algo más que la paroxetina (Vieta, 2002), y más que la sertralina y el bupropión '
     'en otro estudio.'),
]


def venled(n, part):
    return _edplate(
        n, part, 'venl', 'Venlafaxina', 'VENLAFAXINA IV', 'L26, L07, L01, L03, L10, L12',
        'De componente de asociaciones para la resistencia a antidepresivo moderno con mayor riesgo de viraje.',
        None, AD_NOTE, VENL_DISC, [
            ('Asociación heroica o mayor riesgo', 'H · E',
             'Stahl la incluye a dosis altas en asociaciones para la depresión bipolar más resistente (L07, 2008); Ghaemi y Schatzberg '
             'la sitúan como el antidepresivo moderno que más vira (L01, L03, L12).'),
            ('Lo que dice de la clase', 'H',
             'La serie pasa de hablar de «los antidepresivos» a distinguir fármacos: la venlafaxina vira más que la paroxetina, la '
             'sertralina y el bupropión en estudios comparativos (L01, L12). El riesgo no es uniforme dentro de la clase.'),
            ('Qué prevalece', 'I',
             'Prevalece un riesgo de viraje mayor que el de otros antidepresivos, documentado en estudios comparativos; la asociación de '
             '2008 es opinión de experto sin ensayo. La evidencia se recoge en la p. %d.' % pg_new('venltime')),
        ])


# ------------------------------------------------------------------ clonidina
CLON_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 307, 309, 361, 462, 466 y 522)',
     'Agonista α2 tratado en la ansiedad, la fobia social, el TDAH y la abstinencia de opiáceos; sin uso en el trastorno bipolar.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, pág. 28)',
     'Figura entre los antiadrenérgicos que pueden desencadenar una depresión.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, sustancias y psiquiatría infantil)',
     'Aparece en la abstinencia de opiáceos y en el TDAH y los tics infantiles, con control de la presión arterial y del ECG y sin '
     'retirada brusca.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, clases farmacológicas)',
     'La describe como «bloqueante de los receptores alfa postsinápticos», usado para la ansiedad y las pesadillas.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía)",
     'Agonista α2 de acción central. Usos: hipertensión, TDAH, síndrome de Tourette, abstinencia de opiáceos y alcohol, trastornos de '
     'ansiedad, sialorrea por clozapina, sofocos y dolor oncológico; ninguno afectivo.'),
    (2024, 'Schatzberg, 6.ª ed. (L12)',
     'Abstinencia de opiáceos y urgencias; no figura en el capítulo 49 ni en su tabla.'),
]


def cloned(n, part):
    return _edplate(
        n, part, 'clon', 'Clonidina', 'CLONIDINA IV', 'L26, L01, L27, L03, L10, L12',
        'Ningún manual general la recoge en el trastorno bipolar; su historia afectiva vive en estudios y en un tratado, no en los manuales.',
        None, NOTAB + ' Tampoco aparece en el texto del capítulo 49 (L12).',
        CLON_DISC, [
            ('El silencio de los manuales', 'H · I',
             'Ninguna edición de la serie la trata en el trastorno bipolar. El atlas apoya su uso afectivo en el tratado L13 (págs. '
             '479–484) y en los estudios recogidos en las pp. %d–%d.' % (pg_new('clontime'), pg_new('clonguides'))),
            ('Un mecanismo mal descrito', 'F · H',
             'Ghaemi 2019 la presenta como bloqueante de receptores alfa postsinápticos (L03); la Prescriber\'s Guide la define como '
             'agonista α2 de acción central (L10, 2021), que es como la trata el atlas (p. %d).' % pg_new('clonfile')),
            ('Qué prevalece', 'I',
             'Prevalece la farmacología de la ficha: agonista α2. Su uso afectivo es experimental y queda fuera de los manuales '
             'generales.'),
        ])


# ------------------------------------------------------------------ tamoxifeno
TAM_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 554–555)', 'Solo en oncología, a propósito de la respuesta psicológica al cáncer.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47, pág. 1181)',
     'Dos ensayos piloto en monoterapia (Yildiz, 2008; Zarate, 2007) y uno en asociación (Amrollahi, 2011): el inhibidor de la proteína '
     'cinasa C superó al placebo en los síntomas maníacos.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, diseños de mantenimiento)',
     'Solo como ejemplo oncológico de diseño enriquecido: tumores con receptores de estrógenos preseleccionados.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografías de fluoxetina y atomoxetina)",
     '«No usar si se toma tamoxifeno» en la monografía de la fluoxetina, y una advertencia de confusión de nombres en la de la '
     'atomoxetina.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, págs. 442–443, 448 y 527)',
     'Solo la interacción por el CYP2D6: la paroxetina bloquea la conversión a endoxifeno y se asocia a mayor mortalidad por cáncer de '
     'mama. No figura en el capítulo 49.'),
]


def tamed(n, part):
    return _edplate(
        n, part, 'tam', 'Tamoxifeno', 'TAMOXIFENO IV', 'L26, L27, L03, L10, L12',
        'Antimaníaco experimental en 2017 y solo sustrato del CYP2D6 en 2024: los manuales cuentan su historia afectiva a medias.',
        None, NOTAB + ' En la edición de 2024 solo aparece como sustrato del CYP2D6 (L12).',
        TAM_DISC, [
            ('De la manía a la interacción', 'H · E',
             'Schatzberg 2017 recoge tres ensayos pequeños positivos en la manía (L27); la edición de 2024 solo lo trata en las '
             'interacciones por el CYP2D6 (L12), sin explicar por qué sale del capítulo bipolar.'),
            ('El endoxifeno a ambos lados', 'I',
             'El mismo metabolito, el endoxifeno, es el que se ensaya como antimaníaco (p. %d) y el que la paroxetina impide formar '
             '(L12, 2024). El manual no une las dos líneas; la relación es lectura del atlas.' % pg_new('tamtime')),
            ('Qué prevalece', 'I',
             'Prevalecen los ensayos pequeños positivos, que las guías sitúan en tercera elección (p. %d); los manuales de 2019 a 2024 no '
             'los discuten.' % pg_new('tamguides')),
        ])


# ------------------------------------------------------------------ pramipexol
PRAM_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 288 y 291)',
     'Los agonistas dopaminérgicos aparecen en las asociaciones adrenérgicas y «heroicas» de la depresión resistente.'),
    (2008, 'Stahl, 3.ª ed. (L07, pág. 718)',
     'Agonistas como el pramipexol o el ropinirol pueden ser útiles en la fase depresiva del trastorno bipolar, sobre todo asociados a '
     'eutimizantes que protejan de la manía.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 223 y 232–233)',
     '«Probado eficaz en la depresión bipolar con bajo riesgo de manía»: agonista D3 selectivo de localización límbica, con un estudio '
     'doble ciego; con la selegilina, entre los fármacos levemente dopaminérgicos «de tipo antidepresivo».'),
    (2013, 'Stahl, 4.ª ed. (L08, pág. 385)',
     'Asociación experimental, fuera de ficha, de lamotrigina con pramipexol o ropinirol.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47, pág. 1183)',
     'Dos ensayos preliminares controlados con placebo, positivos como coadyuvante en la depresión del TB I y II (Goldberg, 2004; '
     'Zarate, 2004), sin diferencias en el viraje.'),
    (2019, 'Ghaemi 2019, Prescriber\'s Guide 2021 y Schatzberg 2024 (L03, L10, L12)', 'Ninguno de los tres lo menciona.'),
]


def prammed(n, part):
    return _edplate(
        n, part, 'pram', 'Pramipexol', 'PRAMIPEXOL IV', 'L26, L07, L01, L08, L27, L03, L10, L12',
        'Presente de 2000 a 2017 y ausente de los tres manuales más recientes, que son anteriores al ensayo PAX-BD (2025).',
        None, NOTAB + ' Tampoco aparece en el texto del capítulo 49 (L12).',
        PRAM_DISC, [
            ('«Probado» o «preliminar»', 'H · E',
             'Ghaemi lo da por probado con un estudio doble ciego (L01, 2008); Schatzberg califica de preliminares los dos ensayos '
             '(L27, 2017).'),
            ('Desaparición sin refutación', 'I',
             'Los manuales de 2019, 2021 y 2024 dejan de mencionarlo sin descartarlo. El ensayo PAX-BD, de 2025, es posterior a todos '
             'ellos (p. %d).' % pg_new('pramtime')),
            ('Qué prevalece', 'I',
             'Prevalecen los ensayos controlados, de 2004 a 2025, y la tercera línea de la CANMAT (p. %d); el silencio de los manuales '
             'recientes no es un juicio contrario.' % pg_new('pramguides')),
        ])


# ------------------------------------------------------------------ hormona tiroidea
THY_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 272–273)',
     'Potenciación en la depresión unipolar; «se administra con frecuencia a pacientes bipolares resistentes a los eutimizantes, en '
     'particular con ciclación rápida».'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 699 y 711)',
     'Algunos investigadores señalan que la hormona tiroidea, sobre todo la T3, puede estabilizar el ánimo, aunque está «poco '
     'investigada y es algo controvertida, en especial a largo plazo»; algunos expertos potencian con T3, sobre todo en mujeres, '
     'incluso sin disfunción manifiesta.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, págs. 86 y 126)',
     'Solo en la depresión unipolar resistente: la potenciación con litio y con hormona tiroidea del STAR*D.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 382 y 385)', 'Mantiene el texto de 2008.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, trastornos afectivos)',
     'En la depresión mayor, potenciar con litio o con hormona tiroidea equivale a cambiar de antidepresivo (STAR*D); en el trastorno '
     'bipolar solo trata el hipotiroidismo por litio.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografías de antidepresivos)",
     'Solo como potenciación de antidepresivos, junto al litio y la buspirona.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, págs. 182–183)',
     'Hallazgos del eje tiroideo en el trastorno bipolar: T3 y TSH bajas y T4 libre alta en el TB II sin medicación, vulnerabilidad a '
     'la variación dentro del intervalo normal y la hipofunción como posible predictor de una respuesta más lenta.'),
]


def thyed(n, part):
    return _edplate(
        n, part, 'thy', 'Hormona tiroidea', 'TIROIDES IV', 'L26, L07, L01, L08, L03, L10, L12',
        'Práctica frecuente en la ciclación rápida en 2000, controvertida en 2008 y, después, solo potenciación unipolar o fisiopatología.',
        None, NOTAB + ' Schatzberg 2024 trata el eje tiroideo como fisiopatología del trastorno (L12, págs. 182–183).',
        THY_DISC, [
            ('De práctica común a controvertida', 'H',
             'En 2000 es práctica frecuente en la resistencia y en la ciclación rápida (L26); en 2008 y 2013, «poco investigada y algo '
             'controvertida» (L07, L08). Los manuales posteriores solo la recogen en la depresión unipolar (L01, L03, L10).'),
            ('Fisiopatología sin tratamiento', 'H · I',
             'Schatzberg 2024 describe con detalle el eje tiroideo en el trastorno bipolar (L12) sin derivar de ello una pauta de '
             'tratamiento; los ensayos se recogen en la p. %d.' % pg_new('thytime')),
            ('Qué prevalece', 'I',
             'Prevalecen las series abiertas y un ensayo favorable a la levotiroxina en la ciclación rápida, frente a un ensayo fallido '
             'en la depresión (p. %d); los manuales oscilan entre la práctica y la cautela.' % pg_new('thytime')),
        ])


# ------------------------------------------------------------------ combinaciones
COMB_DISC = [
    (2000, 'Stahl, 2.ª ed. (L26, págs. 280 y 282)',
     'La combinación es la regla y no la excepción, tras intentar la monoterapia; en la manía aguda es frecuente un eutimizante con un '
     'atípico.'),
    (2008, 'Stahl, 3.ª ed. (L07, págs. 716–717)',
     'Bautiza asociaciones: el «estabilizador hábil» con aripiprazol y las de ziprasidona, hasta con cuatro fármacos, entre ellas la de '
     'ziprasidona y litio con selegilina transdérmica o venlafaxina.'),
    (2008, 'Ghaemi, Mood Disorders, 2.ª ed. (L01, pág. 241)',
     'Añadir un atípico o combinar dos eutimizantes, con preferencia por litio con lamotrigina o litio con divalproato.'),
    (2013, 'Stahl, 4.ª ed. (L08, págs. 383–384)',
     'Distingue las asociaciones basadas en la evidencia (atípico con litio, atípico con valproato) de las basadas en la práctica: '
     'litio y valproato, lamotrigina y valproato con precaución, lamotrigina y litio, o los tres; y la de lamotrigina con quetiapina.'),
    (2017, 'Schatzberg, 5.ª ed. (L27, cap. 47)',
     'Menos del 25 % remite con cualquier monoterapia en la manía aguda; de ahí que la combinación sea habitual.'),
    (2019, 'Ghaemi, Clinical Psychopharmacology (L03, consultas)',
     'En la ciclación rápida, el litio se combina con divalproato o carbamazepina.'),
    (2021, "Prescriber's Guide, 7.ª ed. (L10, monografía del valproato)",
     'Solo un tercio responde bien a la monoterapia; combinar el valproato con anticonvulsivos distintos de la lamotrigina no está bien '
     'demostrado y quizá no sea racional.'),
    (2024, 'Schatzberg, 6.ª ed. (L12, cap. 49)',
     'Dos o tres fármacos con una psicoterapia basada en la evidencia son «quizá la mejor práctica actual»; rara vez hacen falta más de '
     'tres psicotrópicos diarios.'),
]


def combed(n, part):
    return _edplate(
        n, part, 'comb', 'Combinaciones', 'COMBINACIONES IV', 'L26, L07, L01, L08, L27, L03, L10, L12',
        'La combinación es la norma desde 2000; las ediciones discuten cuáles tienen ensayo y cuántos fármacos son razonables.',
        None, 'La tabla 49-1 califica fármacos, no combinaciones; sus notas marcan las autorizaciones en asociación a litio o '
        'divalproato (quetiapina y ziprasidona en el mantenimiento).',
        COMB_DISC, [
            ('Evidencia frente a práctica', 'E · H',
             'Stahl separa las asociaciones con ensayo, un atípico con litio o con valproato, de las de práctica (L08, 2013); Ghaemi '
             'prefiere precisamente dos de práctica, litio con lamotrigina o con divalproato (L01, 2008).'),
            ('Cuántos fármacos', 'H',
             'Las asociaciones de Stahl llegan a cuatro fármacos (L07, 2008); Schatzberg 2024 fija un techo de tres psicotrópicos diarios '
             '(L12).'),
            ('Qué prevalece', 'I',
             'Prevalece la combinación como norma, con un techo explícito en 2024; las asociaciones con indicación de la FDA son las de '
             'un atípico con litio o valproato. La evidencia se recoge en la p. %d.' % pg_new('combtime')),
        ])


ALL = (lithed, valed, cbzed, lamoed, oxced, queted, ziped, clozed, brexed, ssried, buped, venled, cloned, tamed, prammed, thyed, combed)
for _f in ALL:
    _f.nofix = True

PLACE = [('14', a, f) for a, f in zip(
    ('lithfile', 'valfile', 'cbzfile', 'lamofile', 'oxcfile', 'quetfile', 'zipfile', 'clozfile', 'brexfile', 'ssrifile', 'bupfile',
     'venlfile', 'clonfile', 'tamfile', 'pramfile', 'thyfile', 'combfile'), ALL)]
