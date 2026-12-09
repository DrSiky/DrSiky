"""Atlas v4.0 · lote 24b · libro WPA de 2002 (Maj, Akiskal, López-Ibor y Sartorius, eds.), L15.

WPA1 (wpa1, cap. 2): qué se daba por consistente en 2002 sobre los límites y el pronóstico (Akiskal, cap. 1; Marneros y
    Brieger, cap. 2).
WPA2 (wpa2, cap. 11): tratamiento, sexo y edad, psicoterapias y carga económica en 2002 (Bowden, cap. 3; Bauer, cap. 4;
    Shulman y cols., cap. 5; Goldberg y Ernst, cap. 6).

Cada afirmación lleva el capítulo y la página impresa del libro. Clave F/E/I/H/G del atlas. No prescriptivo.
"""
from pages43 import tag_ok, X3, bars  # noqa: F401
from pages41 import panel, subtitle, para, card_row, chip, DEP, MAN, GREEN  # noqa: F401
from layout31 import new_page, text, line_top
from layout31 import OCHRE, NAVY, INK, GRAY, TEAL, RED, BLUE, PURPLE, LINE  # noqa: F401
from pages69 import _boxed, _chips

PG = None
POS = {}
L, R = (50, 590), (601, 1141)
S, LD = 10.6, 14.4      # cuerpo
SS, LS = 10.0, 13.6     # notas


def pg_new(name):
    return POS[name]


def pg_old(p151):
    return PG(p151)


def _bul(tmp, x, b, w, items, col):
    """Viñetas con su color; devuelve la línea base siguiente."""
    for s in items:
        tmp.append(text(x, b, '•', 'Roboto-Bold', S, col))
        b = para(tmp, x + 14, b, s, w - 14, size=S, lead=LD, color=INK) + 6
    return b


# ================================================================== WPA 2002 · límites y pronóstico
def wpa1(n, part):
    it = new_page('WPA 2002: límites del espectro y pronóstico', 'PARTE %s  ·  ESPECTRO · WPA 2002' % part,
                  tag_ok(f'E · L15 (2002), cap. 1, págs. 37–39 (opinión de experto) y cap. 2, págs. 135–136 | relación con pp. '
                         f'{pg_new("spectfam")}, {pg_new("ladder")} y {pg_new("mixgen")}'), n)
    subtitle(it, 'En 2002, Akiskal daba por consistente un espectro más amplio que el DSM-IV y la CIE-10; Marneros y Brieger '
                 'rebajaban el suicidio consumado al 7–10 %.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Evidencia que el autor considera consistente (págs. 37–38):', w, size=S, lead=LD,
                 color=NAVY, font='Roboto-Medium') + 6
        b = _bul(tmp, x, b, w, [
            'Bipolar II: depresiones mayores recurrentes con hipomanía espontánea, quizá el fenotipo más común; la duración '
            'modal de la hipomanía es de dos días.',
            'Depresión ciclotímica: depresiones mayores sobre una base ciclotímica o de labilidad, variante tempestuosa del '
            'bipolar II.',
            'Bipolar III: la hipomanía durante el tratamiento antidepresivo apoya, según el autor, la pertenencia al espectro.',
            'Ciclación rápida: fase transitoria del curso, sobre todo en el bipolar II, en hasta el 20 % de los pacientes.',
            'Estados mixtos: sobre todo manías disfóricas, en una media del 40 % de los pacientes.'], MAN)
        b = para(tmp, x, b + 4, 'Evidencia incompleta (págs. 38–39): depresiones mixtas, depresión hipertímica, hipomanía '
                 'breve recurrente y distimia «impulsada» por antidepresivos. Abierto: la frontera con el límite, donde propone '
                 'dar precedencia al diagnóstico bipolar si hay síntomas afectivos marcados.', w, size=S, lead=LD, color=INK)
        return b
    tl = _boxed(it, L[0], t0, L[1], 'Akiskal, cap. 1: clasificación y límites', PURPLE, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Evidencia consistente (pág. 135):', w, size=S, lead=LD, color=NAVY,
                 font='Roboto-Medium') + 6
        b = _bul(tmp, x, b, w, [
            'Enfermedad duradera, casi siempre de por vida y polifásica, con más de tres episodios.',
            'Los episodios duran de semanas a meses: los mixtos, más; los maníacos, menos.',
            'Entre el 15 y el 30 % queda con deterioro crónico.',
            'Mejor pronóstico a largo plazo que la esquizofrenia y el trastorno esquizoafectivo.',
            'Las sustancias, los acontecimientos vitales y el abandono de la profilaxis empeoran el curso.'], TEAL)
        b = para(tmp, x, b + 4, 'Evidencia incompleta (págs. 135–136): no está claro que los tratamientos modernos hayan '
                 'cambiado la duración de los episodios ni el número de recaídas respecto a la era prefarmacológica. La cifra '
                 'clásica de suicidio del 15–20 % se revisa al 7–10 %. Un curso solo con episodios mixtos durante más de dos '
                 'décadas es extremadamente raro.', w, size=S, lead=LD, color=INK)
        return b
    tr = _boxed(it, R[0], t0, R[1], 'Marneros y Brieger, cap. 2: pronóstico', TEAL, right)
    card_row(it, [
        dict(title='Qué ha cambiado desde 2002', pill='I · DSM-5', body=[
            'El DSM-5 (2013) adoptó el especificador de rasgos mixtos y aceptó la hipomanía inducida por antidepresivos '
            'que persiste más allá del efecto del fármaco; la duración mínima de cuatro días se mantuvo.']),
        dict(title='Suicidio: la cifra se fecha', pill='E · L15', body=[
            'La cifra clásica del 15–20 % ya se revisaba en 2002 al 7–10 % (pág. 136). Las cifras posteriores, fechadas, están '
            'en el capítulo 16.']),
        dict(title='Lectura en el atlas', pill='I', body=[
            'El capítulo de Akiskal es una revisión con opinión del autor; se cita como opinión de experto fechada, no como '
            'consenso.'])],
        max(tl, tr) + 12, X3, where='wpa1', bsize=12.0, lead=16.8)
    return it


# ================================================================== WPA 2002 · tratamiento, sexo, edad y carga
def wpa2(n, part):
    it = new_page('WPA 2002: tratamiento, sexo y edad, psicoterapia y costes', 'PARTE %s  ·  GUÍAS · WPA 2002' % part,
                  tag_ok(f'E · L15 (2002): cap. 3, págs. 212–213; cap. 4, págs. 303–304; cap. 5, págs. 386–387; cap. 6, '
                         f'pág. 443 | relación con pp. {pg_new("guidehist")} y {pg_new("guide69")}'), n)
    subtitle(it, 'En 2002, la lamotrigina era el único fármaco con evidencia consistente en la depresión bipolar, y el 83 % del '
                 'coste del trastorno era indirecto.')
    t0 = 128.0

    def left(tmp):
        x, w = 68, 504
        b = para(tmp, x, t0 + 56, 'Evidencia consistente (pág. 212)', w, size=S, lead=LD, color=NAVY, font='Roboto-Medium')
        tmp.append(text(x, b + 14, 'Manía', 'Roboto-Medium', SS, MAN))
        b = _chips(tmp, x + 70, x + w, b + 14, ['divalproato', 'litio', 'olanzapina', 'ziprasidona',
                                               'risperidona + litio o valproato', 'olanzapina + litio o valproato',
                                               'valproato + antipsicóticos'], MAN, size=9.8)
        tmp.append(text(x, b + 2, 'Depresión', 'Roboto-Medium', SS, DEP))
        b = _chips(tmp, x + 70, x + w, b + 2, ['lamotrigina'], DEP, size=9.8)
        tmp.append(text(x, b + 2, 'Prevención', 'Roboto-Medium', SS, TEAL))
        b = _chips(tmp, x + 70, x + w, b + 2, ['de la manía: litio, divalproato', 'de la depresión: lamotrigina'], TEAL,
                   size=9.8)
        b = para(tmp, x, b + 4, 'Evidencia no concluyente: carbamazepina y antipsicóticos clásicos en la manía; ISRS, bupropión, '
                 'tricíclicos, IMAO y carbamazepina en la depresión; carbamazepina y combinaciones de litio en la prevención. '
                 'Abiertos (pág. 213): topiramato, omega-3, levetiracetam y oxcarbazepina.', w, size=S, lead=LD, color=INK)
        return b
    tl = _boxed(it, L[0], t0, L[1], 'Bowden, cap. 3: fármacos', MAN, left)

    def right(tmp):
        x, w = 619, 504
        b = para(tmp, x, t0 + 56, 'Sexo y edad (Shulman y cols., cap. 5, págs. 386–387)', w, size=S, lead=LD, color=NAVY,
                 font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'Prevalencia, edad de inicio y curso no difieren por sexo; la ciclación rápida es más frecuente en '
                 'las mujeres y el posparto es un periodo de alto riesgo. Edad media de inicio de unos 20 años; casi el 60 % '
                 'refiere signos antes de esa edad. En la edad avanzada, la evidencia procede sobre todo de series de casos.',
                 w, size=S, lead=LD, color=INK)
        tmp.append(line_top(x, b + 8, x + w, b + 8, stroke=LINE, lw=0.6))
        b = para(tmp, x, b + 30, 'Carga económica (Goldberg y Ernst, cap. 6, pág. 443)', w, size=S, lead=LD, color=NAVY,
                 font='Roboto-Medium') + 4
        b = para(tmp, x, b, 'Estimación de Wyatt y Henter citada en el capítulo: costes directos de unos 7.600 millones de '
                 'dólares al año, el 17 % del total. El resto es indirecto:', w, size=S, lead=LD, color=INK)
        b = bars(tmp, x, b + 20, [('Costes directos', 17, GRAY, '17 %'), ('Costes indirectos', 83, RED, '83 %')], 100, w, 150,
                 pitch=26, lsize=10.2, h=11)
        return para(tmp, x, b + 2, 'A los seis meses de una manía, solo el 43 % trabajaba y el 21 % funcionaba al nivel '
                    'esperado (Dion y cols., citado en la misma página).', w, size=SS, lead=LS, color=GRAY)
    tr = _boxed(it, R[0], t0, R[1], 'Sexo, edad y carga social', NAVY, right)
    card_row(it, [
        dict(title='Psicoterapias (Bauer, cap. 4)', pill='E · L15', body=[
            'Temas comunes en 2002 (págs. 303–304): colaboración con el paciente y la familia, trabajo en grupo, educación, '
            'síntomas de alarma y planes de acción individuales.']),
        dict(title='De 2002 a 2024', pill='E · P560', body=[
            'En 2002 solo la lamotrigina tenía evidencia consistente en la depresión; en la red de 2024, cariprazina, '
            'lurasidona, olanzapina y quetiapina superan al placebo en la remisión (p. %s).' % pg_new('nma69')]),
        dict(title='Lectura en el atlas', pill='I', body=[
            'El libro fija el estado de la evidencia en 2002 y sirve de punto de partida fechado para comparar con las guías '
            'posteriores de esta parte.'])],
        max(tl, tr) + 12, X3, where='wpa2', bsize=12.0, lead=16.8)
    return it


for _f in (wpa1, wpa2):
    _f.nofix = True

PLACE = [
    ('2', 'spectfam', wpa1),
    ('11', 'guide69', wpa2),
]
