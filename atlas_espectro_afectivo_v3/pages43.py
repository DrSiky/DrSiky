"""Atlas v3.14: diecisiete láminas nuevas sobre la v3.13.

N1–N7: carpeta «Bipolaridad y otras güías» (P217–P242). G1–G6: libros y artículos de S. Nassir Ghaemi (L01, L03–L05,
P244, P246, P258–P264) contrastados con los ensayos primarios (P250–P257, P265, P266). B1 y T1 recogen las ampliaciones
A3, A4, A8 y A9; A1, A2, A5, A6 y A7 van como tarjetas dentro de G6, G2, G5 y N7. Dos láminas finales de lecturas y
material docente (P261, P267–P282, L06 y presentaciones NEI 2022–2024).

Clave F/E/I/H/G. Los juicios propios de Ghaemi llevan la clave E (opinión de experto) y su fecha. Las remisiones «p. N»
usan la numeración de la v3.11 y se recalculan al construir. Metadatos verificados en PubMed el 28-nov-2026. No prescriptivo."""
import math

import pages42 as P42
from pages41 import *  # noqa: F401,F403
from pages41 import panel, dot, num, ctext, card_row, subtitle, chip, para, GREEN, DEP, MAN, DEPL, MANL, SOFT  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap, path, Y
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED

X3 = [(50, 410), (421, 781), (792, 1141)]
X2 = [(50, 590), (601, 1141)]


# ------------------------------------------------------------------ utilidades
def bars(it, x0, base0, rows, vmax, width, label_w, pitch=24.0, lsize=10.5, h=12.0, suffix=' %'):
    """rows: (etiqueta, valor, color[, texto]). Barras horizontales desde x0 + label_w."""
    xb = x0 + label_w
    for k, r in enumerate(rows):
        lab, v, col = r[0], r[1], r[2]
        yb = base0 + pitch * k
        it.append(text(x0, yb + 3, lab, 'Roboto-Regular', lsize, INK))
        L = (width - label_w - 70) * v / vmax
        it.append(rect_top(xb, yb - h / 2 - 1, xb + L, yb + h / 2 - 1, 2, fill=col))
        it.append(text(xb + L + 6, yb + 3, r[3] if len(r) > 3 else num(v) + suffix, 'Roboto-Medium', 9.8, INK))
    return base0 + pitch * len(rows)


def logdots(it, x0, x1, base0, rows, lo, hi, ticks, label_w, pitch=24.0, lsize=10.3):
    """Bosque sin intervalos (escala logarítmica). rows: (etiqueta, valor, color, texto)."""
    xa = x0 + label_w

    def X(v):
        return xa + (x1 - xa) * (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))
    bot = base0 + pitch * (len(rows) - 1) + 10
    for t in ticks:
        it.append(line_top(X(t), base0 - 16, X(t), bot, stroke=LINE, lw=0.6 if t != 1 else 1.2))
        ctext(it, X(t), bot + 14, num(t), 'Roboto-Regular', 9.2, GRAY)
    for k, (lab, v, col, s) in enumerate(rows):
        yb = base0 + pitch * k
        it.append(text(x0, yb + 3, lab, 'Roboto-Regular', lsize, INK))
        dot(it, X(v), yb, 5.2, col)
        it.append(text(X(v) + 9, yb + 3.5, s, 'Roboto-Medium', 9.6, INK))
    return bot + 14


def trow(it, x0, x1, top, year, col, body, ref=None, size=10.3, lead=14.0):
    """Fila de cronología: ficha con el año, texto ajustado y referencia a la derecha."""
    chip(it, x0, top + 12, year, col, size=9.6)
    xr = x1
    if ref:
        rw = sw(ref, 'Roboto-Medium', 9.4)
        it.append(text(x1 - rw, top + 12, ref, 'Roboto-Medium', 9.4, TEAL))
        xr = x1 - rw - 12
    lines = wrap(body, 'Roboto-Regular', size, xr - (x0 + 74))
    for k, ln in enumerate(lines):
        it.append(text(x0 + 74, top + 12 + k * lead, ln, 'Roboto-Regular', size, INK))
    return top + 12 + len(lines) * lead + 6


def tag_ok(s):
    assert sw(s, 'Roboto-Medium', 9) < 1095, s
    return s


# ================================================================== N7 · I · modelos del eje maníaco-depresivo
def models(n, part):
    it = new_page('Modelos del eje maníaco-depresivo: una, dos o un sistema', 'PARTE %s  ·  NOSOLOGÍA · MODELOS' % part,
                  tag_ok('H · P240 (1999), P241 (2007), P262–P264 | I · P239 (2025), P242 (2007) | G · tres geometrías del mismo eje | relación con pp. 4–15'), n)
    subtitle(it, 'Tres posiciones teóricas, fechadas, sobre lo que une la manía y la depresión; la última trata el espacio del atlas como modelo, no como metáfora.')
    t0, t1 = 128.0, 540.0
    cols = [(50, 410, 'Dos enfermedades · H · 1999', RED), (421, 781, 'Un espectro kraepeliniano · H · 2007', PURPLE),
            (792, 1141, 'Un sistema dinámico · I · 2025', TEAL)]
    for x0, x1, ttl, acc in cols:
        panel(it, x0, t0, x1, t1, ttl, accent=acc)
    # geometría 1: dos círculos separados
    cy = t0 + 112
    dot(it, 160, cy, 46, DEPL, stroke=DEP, lw=1.4)
    dot(it, 300, cy, 46, MANL, stroke=MAN, lw=1.4)
    ctext(it, 160, cy + 4, 'depresión', 'Roboto-Medium', 10.5, INK)
    ctext(it, 300, cy + 4, 'manía', 'Roboto-Medium', 10.5, INK)
    para(it, 68, t0 + 236, 'Joffe, Young y MacQueen proponen que manía y depresión serían dos procesos con mecanismos propios; la depresión '
         'bipolar no se distinguiría de la unipolar. PubMed fecha el artículo en 1999 (vol. 1).', 324, size=10.4, lead=14.4)
    para(it, 68, t1 - 22, 'P240 · artículo teórico, sin datos propios.', 324, size=9.6)
    # geometría 2: continuo
    ya = t0 + 112
    it.append(rect_top(452, ya - 9, 750, ya + 9, 9, fill=SOFT))
    for k in range(30):
        x = 452 + k * 10
        f = k / 29.0
        col = (DEP[0] * (1 - f) + MAN[0] * f, DEP[1] * (1 - f) + MAN[1] * f, DEP[2] * (1 - f) + MAN[2] * f)
        it.append(rect_top(x, ya - 9, x + 10, ya + 9, 0, fill=col))
    ctext(it, 470, ya + 32, 'TDM recurrente', 'Roboto-Regular', 9.4, GRAY)
    ctext(it, 601, ya + 32, 'espectro bipolar', 'Roboto-Regular', 9.4, GRAY)
    ctext(it, 730, ya + 32, 'TB I', 'Roboto-Regular', 9.4, GRAY)
    para(it, 439, t0 + 236, 'Ghaemi y Baldessarini (2007) defienden el concepto kraepeliniano: la recurrencia une los episodios y el objetivo '
         'del tratamiento es estabilizar el ánimo, no tratar polos aislados.', 324, size=10.4, lead=14.4)
    para(it, 439, t1 - 22, 'P241 · ensayo de opinión.', 324, size=9.6)
    # geometría 3: plano con regiones difusas
    cx0, cy0 = 966, t0 + 104
    it.append(line_top(cx0 - 120, cy0, cx0 + 120, cy0, stroke=LINE, lw=1.0))
    it.append(line_top(cx0, cy0 - 56, cx0, cy0 + 56, stroke=LINE, lw=1.0))
    for (dx, dy, r, c) in [(-62, 18, 34, DEPL), (64, -18, 30, MANL), (8, -4, 18, SOFT)]:
        dot(it, cx0 + dx, cy0 + dy, r, c)
    ctext(it, cx0 - 62, cy0 + 22, 'depresión', 'Roboto-Medium', 9.6, INK)
    ctext(it, cx0 + 64, cy0 - 14, 'manía', 'Roboto-Medium', 9.6, INK)
    ctext(it, cx0, cy0 + 74, 'dimensiones latentes continuas', 'Roboto-Regular', 9.2, GRAY)
    para(it, 810, t0 + 236, 'Cochran y Vineyard revisan los modelos matemáticos del ánimo: dos o más dimensiones latentes continuas lo '
         'representan mejor; manía y depresión son regiones de límites difusos, y la predicción se degrada en pocos días.', 318, size=10.4, lead=14.4)
    para(it, 810, t1 - 22, 'P239 · revisión narrativa.', 318, size=9.6)
    card_row(it, [
        dict(title='Qué cuenta como categoría', pill='I · P242', body=[
            'Zachar y Kendler (2007) proponen seis dimensiones conceptuales para clasificar los trastornos; una de ellas es categoría frente a '
            'continuo. El atlas se sitúa en el polo continuo sin negar los cortes clínicos.']),
        dict(title='DSM-III «neoleonhardiano»', pill='H · P262, P263', body=[
            'Ghaemi (2013) sostiene que el DSM-III no fue neokraepeliniano: al separar bipolar y unipolar por la polaridad siguió a Leonhard, '
            'no a Kraepelin, que los unía por la recurrencia. Pide tomar en serio la enfermedad, no el síndrome.']),
        dict(title='Del modelo a la práctica', pill='E · P264', body=[
            'Las guías diagnósticas de la ISBD (2008, Ghaemi y cols.) describen el espectro bipolar con criterios operativos. Ninguna de las '
            'tres geometrías se ha contrastado como predictor del tratamiento.'])],
        556, X3, where='models', bsize=11.6, lead=16.4)
    return it


# ================================================================== N3 · III · prevalencia de rasgos mixtos
def mixprev(n, part):
    it = new_page('Rasgos mixtos: prevalencia por diagnóstico, 2017–2018', 'PARTE %s  ·  MIXTICIDAD · PREVALENCIA' % part,
                  tag_ok('E · P224 (3.099 pacientes, 2018), P225 (2017) | I · la cifra depende de la definición | relación con pp. 31–33'), n)
    subtitle(it, 'Con criterios DSM-5, uno de cada cinco ambulatorios con trastorno del ánimo tiene rasgos mixtos; la proporción es máxima en el bipolar II.')
    t0, t1 = 128.0, 540.0
    panel(it, 50, t0, 650, t1, 'Rasgos mixtos DSM-5 por diagnóstico · Tondo y cols., 2018 (P224)', accent=PURPLE)
    bars(it, 68, t0 + 74, [('Global (3.099 ambulatorios)', 21.9, GRAY), ('Trastorno bipolar II', 35.8, MAN),
                           ('Trastorno bipolar I', 23.2, MAN), ('Trastorno depresivo mayor', 16.8, DEP)], 40, 560, 200, pitch=44, h=18)
    para(it, 68, t0 + 288, 'Proporción parecida en los episodios depresivos (30,6 %) y en los (hipo)maníacos (29,3 %). En el TDM con rasgos mixtos '
         'hubo más antecedente familiar de TB (18,1 % frente a 10,8 %). Cifras por diagnóstico tomadas del texto completo.', 560, size=10.6, lead=14.6)
    para(it, 68, t1 - 22, 'Estudio transversal y retrospectivo en centros italianos; DSM-5 aplicado sobre historias clínicas.', 560, size=9.6)
    panel(it, 661, t0, 1141, t1, 'A lo largo del curso · Rosenblat y McIntyre, 2017', accent=BLUE)
    ctext(it, 901, t0 + 150, '≈ 40 %', 'Roboto-Bold', 40, PURPLE)
    para(it, 679, t0 + 196, 'de las personas con trastorno bipolar presentarían rasgos mixtos DSM-5 en algún momento del curso (P225, '
         'estimación de una revisión narrativa).', 444, size=10.8, lead=15)
    para(it, 679, t0 + 280, 'La cifra de curso vital y la de corte transversal miden cosas distintas: la primera acumula episodios; la segunda '
         'cuenta el episodio actual. El atlas las muestra juntas, no sumadas.', 444, size=10.4, lead=14.4, color=GRAY)
    card_row(it, [
        dict(title='Umbral y solapamiento', pill='I', body=[
            'Con DSM-5 estricto se excluyen irritabilidad, distraibilidad y agitación; aceptarlas multiplica la prevalencia (lámina del umbral, parte III). Las cifras '
            'de esta lámina usan la regla estricta.']),
        dict(title='Señal familiar', pill='E · P224', body=[
            'El exceso de TB familiar en el TDM con rasgos mixtos (18,1 frente a 10,8 %) apoya leerlo como zona de transición hacia el espectro '
            'bipolar, sin probar la conversión individual.']),
        dict(title='Contraste con Ghaemi', pill='E · L05', body=[
            'Con definiciones amplias (especificador de bipolaridad o Koukopoulos), Ghaemi estima mixtos la mitad de los episodios depresivos '
            'mayores (lámina siguiente).'])],
        556, X3, where='mixprev', bsize=11.6, lead=16.4)
    return it


# ================================================================== N4 · III · tratamiento de lo mixto 2012–2025
def mixtx(n, part):
    it = new_page('Tratamiento de lo mixto: cronología de la evidencia, 2012–2025', 'PARTE %s  ·  MIXTICIDAD · EVIDENCIA' % part,
                  tag_ok('E · P225–P232 | H · subgrupos post hoc | I · qué dato es preespecificado | relación con p. 33'), n)
    subtitle(it, 'Trece años de revisiones: casi toda la evidencia procede de subgrupos post hoc; solo un ensayo reciente tuvo los rasgos mixtos como objetivo primario.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 1141, t1, 'Una fila por revisión, con su año', accent=PURPLE)
    top = t0 + 46
    rows = [('2012', GRAY, 'Un solo ensayo doble ciego con placebo en una cohorte mixta. Valproato y carbamazepina eficaces en el episodio mixto agudo; la '
                         'eficacia del litio, dudosa.', 'P227 · Fountoulakis'),
            ('2017', BLUE, 'Cuatro revisiones en el mismo número de CNS Spectrums. La lurasidona es el único antipsicótico en monoterapia con eficacia '
                         'demostrada en TDM con rasgos mixtos; casi todo lo demás procede de subgrupos post hoc de ensayos de manía.', 'P225, P226, P228, P229'),
            ('2018', TEAL, 'Seis guías evaluadas con AGREE II (42–92 %). Coinciden en retirar el antidepresivo en monoterapia; la olanzapina tiene la '
                         'mejor evidencia.', 'P230 · Verdolini'),
            ('2020', OCHRE, 'Datos positivos preliminares para varios antipsicóticos y el divalproato; casi todos post hoc.', 'P231 · Chakrabarty'),
            ('2025', PURPLE, 'Siete ensayos de 6–8 semanas en episodio depresivo con rasgos mixtos. Solo la lumateperona tiene los rasgos mixtos como '
                           'objetivo primario preespecificado, en TB I, TB II y TDM; sin viraje significativo frente a placebo.', 'P232 · Xiao')]
    for yr, col, body, ref in rows:
        top = trow(it, 68, 1123, top, yr, col, body, ref, size=11.6, lead=16) + 30
        it.append(line_top(68, top - 12, 1123, top - 12, stroke=LINE, lw=0.6))
    card_row(it, [
        dict(title='Post hoc frente a preespecificado', pill='H · I', body=[
            'Un subgrupo post hoc de un ensayo de manía genera hipótesis; un ensayo con los rasgos mixtos como objetivo primario las contrasta. '
            'En 2025 solo hay uno del segundo tipo.']),
        dict(title='Lo que se mantiene', pill='E', body=[
            'Desde 2012 las revisiones coinciden en no usar antidepresivos en monoterapia ante rasgos mixtos y en preferir antipsicóticos o '
            'valproato (P227, P230, P231).']),
        dict(title='Fuera del alcance', pill='I', body=[
            'La lámina no ordena fármacos: compara el tipo de evidencia por año. La decisión clínica sigue las guías (pp. 89–90).'])],
        574, X3, where='mixtx', bsize=11.6, lead=16.4)
    return it


# ================================================================== G3 · III · estados mixtos según Ghaemi
def ghaemimixed(n, part):
    it = new_page('Estados mixtos según Ghaemi, 2015–2019', 'PARTE %s  ·  MIXTICIDAD · OPINIÓN DE EXPERTO' % part,
                  tag_ok('E · L05 (feb. 2015, feb. 2017), L03 (2019, cap. 19), L01 (2007), P254, P260 | I · definiciones amplias | relación con pp. 32–33'), n)
    subtitle(it, 'Para Ghaemi la mitad de los episodios depresivos mayores son mixtos, en el TDM y en el TB; la cifra cae al 10 % con el DSM-5.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 590, t1, 'Depresión mixta · % de los episodios depresivos mayores', accent=PURPLE)
    it.append(text(68, t0 + 58, 'SEGÚN LA DEFINICIÓN (L05, feb. 2017)', 'Roboto-Bold', 9.6, GRAY))
    bars(it, 68, t0 + 84, [('TDM con rasgos mixtos DSM-5', 10, GRAY),
                           ('Especificador de bipolaridad o Koukopoulos', 50, PURPLE)], 70, 500, 236, pitch=26, h=14)
    it.append(text(68, t0 + 156, 'SEGÚN EL DIAGNÓSTICO (L05, feb. 2017)', 'Roboto-Bold', 9.6, GRAY))
    bars(it, 68, t0 + 182, [('Trastorno depresivo mayor', 50, DEP), ('Trastorno bipolar I', 50, MAN),
                            ('Trastorno bipolar II', 60, MAN)], 70, 500, 236, pitch=26, h=14)
    para(it, 68, t0 + 278, 'En 2015 cita a Angst y cols. (> 5.000 pacientes): el 47 % de los episodios depresivos mayores con ≥ 3 síntomas '
         'maníacos, también en el TDM (L05, feb. 2015). Ya en 2007 estimaba «about one-half» (L01, pág. 209). Cifras de experto, '
         'redondeadas; el estudio empírico de N3 da 21,9 % con DSM-5.', 504, size=10.2, lead=14)
    panel(it, 601, t0, 1141, t1, 'Síntomas maníacos en la depresión mixta (L05, feb. 2017)', accent=MAN)
    bars(it, 619, t0 + 74, [('Agitación psicomotora', 92, MAN, '> 90 %'), ('Irritabilidad o ira', 80, MAN), ('Pensamiento acelerado', 50, MAN),
                            ('Distraibilidad', 50, MAN), ('Grandiosidad', 20, OCHRE), ('Euforia', 10, OCHRE)], 100, 504, 170, pitch=30, h=14)
    para(it, 619, t0 + 268, 'Los síntomas «no solapados» que exige el DSM-5 (grandiosidad, euforia) son justo los menos frecuentes; por eso la '
         'definición estricta deja fuera la mayoría de los cuadros mixtos.', 504, size=10.2, lead=14)
    card_row(it, [
        dict(title='Antidepresivos', pill='E · L03, 2019', body=[
            'Con el especificador de bipolaridad, el viraje con antidepresivos sería unas 4 veces más probable; la depresión mixta inducida por '
            'antidepresivos duplicaría con creces los intentos de suicidio.']),
        dict(title='Lo que tiene ensayo', pill='E · P254, P260', body=[
            'Depresión mixta: ziprasidona (ECA de 6 semanas, n = 73, P254) y lurasidona. Manía mixta: valproato 70 % frente a litio 40 % en un '
            'ECA citado por Goodwin y Ghaemi (2000, P260 [δ]).']),
        dict(title='Lo que no', pill='E · L03, L05', body=[
            'Lamotrigina ineficaz en los episodios agudos. Aun así, el litio sería el fármaco de elección «en igualdad de condiciones» '
            '(L05, feb. 2017). Ningún corte de duración (≥ 4 días) tiene validación propia.'])],
        484, X3, where='ghmixed', bsize=11.6, lead=16.4)
    return it


# ================================================================== N2 · IV · latencias del diagnóstico
def latency(n, part):
    it = new_page('Latencias del diagnóstico bipolar: 2002 y 2022', 'PARTE %s  ·  EVALUACIÓN · LATENCIAS' % part,
                  tag_ok('E · P222 (59 estudios, 2000–2022), P223 (2002) | G · franjas de edad | relación con p. 38 y con la lámina de infradiagnóstico'), n)
    subtitle(it, 'El trastorno empieza entre los 15 y los 25 años y el tratamiento recomendado llega entre los 25 y los 35: seis a siete años de demora.')
    t0, t1 = 128.0, 450.0
    panel(it, 50, t0, 1141, t1, 'Metaanálisis de Scott y cols., 2022 · 59 estudios, más de 40.000 personas (P222)', accent=BLUE)
    xa, xb = 120.0, 1100.0

    def X(age):
        return xa + (xb - xa) * (age - 10) / 30.0
    yt = t0 + 90
    for a in range(10, 41, 5):
        it.append(line_top(X(a), yt - 22, X(a), yt + 40, stroke=LINE, lw=0.6))
        ctext(it, X(a), yt + 56, '%d años' % a, 'Roboto-Regular', 9.2, GRAY)
    it.append(rect_top(X(15), yt - 16, X(25), yt + 2, 4, fill=MANL))
    ctext(it, (X(15) + X(25)) / 2, yt - 3, 'edad pico de inicio · 15–25', 'Roboto-Medium', 10, INK)
    it.append(rect_top(X(25), yt + 10, X(35), yt + 28, 4, fill=DEPL))
    ctext(it, (X(25) + X(35)) / 2, yt + 23, 'tratamiento recomendado · 25–35', 'Roboto-Medium', 10, INK)
    bars(it, 68, t0 + 196, [('Retraso en pedir ayuda', 3.5, OCHRE, '3,5 años'), ('Retraso diagnóstico', 6.7, RED, '6,7 años'),
                            ('Enfermedad bipolar no tratada', 5.9, PURPLE, '5,9 años')], 8, 1060, 230, pitch=34, h=16, suffix='')
    para(it, 68, t1 - 22, 'Medianas. El inicio psicótico o maníaco y los servicios de intervención temprana acortan la latencia.', 1050, size=9.8)
    t2 = 464.0
    panel(it, 50, t2, 590, 660, 'Veinte años antes · Ghaemi, Ko y Goodwin, 2002 (P223)', accent=PURPLE)
    bars(it, 68, t2 + 66, [('TB I: de la primera consulta al diagnóstico', 7, MAN, '≈ 7 años'),
                           ('TB II o no especificado', 12, MAN, '≈ 12 años')], 14, 504, 250, pitch=36, h=16, suffix='')
    para(it, 68, t2 + 156, 'El 57 % había recibido antes el diagnóstico de TDM. Texto completo; muestra clínica de un centro.', 504, size=10.4, lead=14.4)
    card_row(it, [
        dict(title='Cifras de época, no de tendencia', pill='I', body=[
            'Las dos fuentes usan intervalos distintos (primera consulta frente a inicio de síntomas). No permiten afirmar que la demora haya '
            'disminuido entre 2002 y 2022.']),
        dict(title='Dónde se pierde el tiempo', pill='E · P222', body=[
            'El intervalo más largo es el diagnóstico (6,7 años), no la búsqueda de ayuda (3,5): el paciente consulta, pero recibe otro '
            'diagnóstico, casi siempre depresión (p. 38).'])],
        t2, [(601, 870), (881, 1141)], where='latency', bsize=11.2, lead=15.8)
    return it


# ================================================================== B1 · IV · bipolar II frente a límite
def bpd(n, part):
    it = new_page('Bipolar II frente a trastorno límite: qué discrimina', 'PARTE %s  ·  DIFERENCIAL · LÍMITE' % part,
                  tag_ok('E · P247 (2019) | E · P262 (2013), L03 (2019, apéndice II), L05 (jun. 2017) | I · proceso frente a cuadro | relación con p. 40'), n)
    subtitle(it, 'Discriminan la historia familiar, el curso y la fenomenología del ánimo; no lo hacen la impulsividad, el sexo ni la respuesta al tratamiento.')
    t0, t1 = 128.0, 540.0
    panel(it, 50, t0, 590, t1, 'Bayes, Parker y Paris, 2019 (P247)', accent=BLUE)
    it.append(text(68, t0 + 60, 'DISCRIMINAN', 'Roboto-Bold', 9.8, TEAL))
    it.append(text(330, t0 + 60, 'DISCRIMINAN POCO', 'Roboto-Bold', 9.8, RED))
    a = ['Antecedente familiar', 'Antecedentes del desarrollo', 'Curso de la enfermedad', 'Fenomenología de los estados de ánimo',
         'Estilo de personalidad', 'Factores relacionales']
    b = ['Impulsividad', 'Perfil neuropsicológico', 'Distribución por sexo', 'Comorbilidad', 'Respuesta al tratamiento']
    for k, s in enumerate(a):
        dot(it, 74, t0 + 92 + 32 * k, 4, TEAL)
        it.append(text(86, t0 + 96 + 32 * k, s, 'Roboto-Regular', 10.8, INK))
    for k, s in enumerate(b):
        dot(it, 336, t0 + 92 + 32 * k, 4, RED)
        it.append(text(348, t0 + 96 + 32 * k, s, 'Roboto-Regular', 10.8, INK))
    para(it, 68, t0 + 318, 'Genética, epigenética, ritmos diurnos y neuroimagen muestran diferencias indicativas, todavía insuficientes para '
         'guiar el diagnóstico.', 504, size=10.4, lead=14.4)
    panel(it, 601, t0, 1141, t1, 'La tesis de Ghaemi: enfermedad frente a cuadro clínico', accent=PURPLE)
    para(it, 619, t0 + 60, 'El espectro bipolar sería un proceso de enfermedad, con base genética y curso propio; el límite, un cuadro clínico '
         'definido por rasgos (P262, 2013).', 504, size=10.8, lead=15)
    rows = [('A favor de TB', 'antecedente familiar de TB · curso episódico', MAN),
            ('A favor de TLP', 'abuso sexual infantil · autolesión repetida', DEP)]
    for k, (h, s, c) in enumerate(rows):
        yb = t0 + 160 + 56 * k
        chip(it, 619, yb, h, c)
        it.append(text(745, yb, s, 'Roboto-Medium', 10.8, INK))
    para(it, 619, t0 + 300, 'Reitera la distinción en su boletín (L05, jun. 2017) y en el manual de 2019 (L03, apéndice II). Juicio de experto '
         'que coincide en lo esencial con la revisión de 2019.', 504, size=10.4, lead=14.4, color=GRAY)
    card_row(it, [
        dict(title='Por qué importa', pill='I', body=[
            'La impulsividad y la labilidad aparecen en ambos; por eso preguntar por ellas no separa los cuadros. La familia y el curso sí.']),
        dict(title='Comorbilidad posible', pill='E · P247', body=[
            'Ambos pueden coexistir; la revisión pide estudios que comparen directamente el TB II con el TLP, no el TB en general.']),
        dict(title='Relación con el atlas', pill='G', body=[
            'Amplía el diferencial de la p. 40 sin cambiar su diseño: misma pregunta, con los factores ordenados por poder discriminante.'])],
        556, X3, where='bpd', bsize=11.6, lead=16.4)
    return it


# ================================================================== N5 · IV · psicosis en la depresión
def psychdep(n, part):
    it = new_page('Psicosis en la depresión: frecuencia, polaridad y pronóstico', 'PARTE %s  ·  DIFERENCIAL · PSICOSIS AFECTIVA' % part,
                  tag_ok('E · P233 (2005), P234 (2007), P235 (2026), P217, P218 | I · señal de polaridad | relación con pp. 42–43'), n)
    subtitle(it, 'En Berlín, las alucinaciones fueron raras en la depresión unipolar; la depresión psicótica se asocia al bipolar I y anuncia peor curso.')
    t0, t1 = 128.0, 540.0
    panel(it, 50, t0, 590, t1, 'Alucinaciones al ingreso · Berlín, 1981–2001 (P233)', accent=PURPLE)
    bars(it, 68, t0 + 70, [('Esquizofrenia', 61.1, PURPLE), ('TB · episodio mixto', 22.9, MAN), ('TB · episodio maníaco', 11.2, MAN),
                           ('TB · episodio depresivo', 10.5, MAN), ('Depresión unipolar', 5.9, DEP)], 70, 504, 180, pitch=40, h=16)
    para(it, 68, t0 + 290, '4.972 ingresados. En el TB, las alucinaciones fueron más a menudo visuales y menos auditivas que en la esquizofrenia.',
         504, size=10.4, lead=14.4)
    panel(it, 601, t0, 1141, t1, 'Depresión psicótica y polaridad · 4.724 sujetos (P234)', accent=MAN)
    logdots(it, 619, 1110, t0 + 84, [('TB I frente a TDM recurrente', 4.61, MAN, 'OR 4,61'), ('TB II frente a TDM recurrente', 1.05, GRAY, 'OR 1,05'),
                                    ('Familiar con TB I', 1.20, GRAY, 'OR 1,20')], 0.5, 8, [0.5, 1, 2, 4, 8], 200, pitch=44)
    para(it, 619, t0 + 262, 'Tres estudios familiares. La psicosis señala el TB I, no el TB II ni la carga familiar de TB I.', 504, size=10.4, lead=14.4)
    para(it, 619, t0 + 312, 'Revisión sistemática de 41 estudios (P235, 2026): la depresión psicótica tiene más gravedad, ingresos más largos, más '
         'recaídas, menos remisión mantenida, más suicidio y peor función. Heterogeneidad sustancial.', 504, size=10.4, lead=14.4)
    card_row(it, [
        dict(title='Predictor de conversión', pill='E · P217, P218', body=[
            'Los síntomas psicóticos predicen el paso de depresión a TB: OR 4,76 en el metaanálisis de 2017 y razón de riesgo 1,73 en el registro '
            'danés de 2018 (lámina de conversión, parte V).']),
        dict(title='Épocas distintas', pill='I', body=[
            'Los datos de Berlín abarcan ingresos de 1981–2001 con criterios de su época; la revisión de 2026 reúne estudios heterogéneos. '
            'Las cifras no se suman.']),
        dict(title='Orienta, no diagnostica', pill='H · P63', body=[
            'La psicosis en la depresión figura entre los rasgos que orientan a bipolar, sin ser patognomónica (P63; '
            'pp. 42–43).'])],
        556, X3, where='psychdep', bsize=11.6, lead=16.4)
    return it


# ================================================================== N1 · V · conversión depresión → bipolar
def conversion(n, part):
    it = new_page('Conversión de depresión a bipolar: tasas y predictores, 2017–2025', 'PARTE %s  ·  CURSO · CONVERSIÓN' % part,
                  tag_ok('E · P217 (2017), P218 (2018), P219 (2025), P220 (2025) | I · P221 (2020); ámbitos no comparables | relación con p. 53'), n)
    subtitle(it, 'Las flechas de la p. 53 tienen ya cifras: entre el 3 % y el 23 % de las depresiones se convierten, según el ámbito y el seguimiento.')
    t0, t1 = 128.0, 540.0
    panel(it, 50, t0, 590, t1, 'Tasa de conversión a TB por estudio (%)', accent=MAN)
    rows = [('2017 · metaanálisis, 56 estudios, 12–18 años', 22.5, MAN, '22,5 %'),
            ('2018 · registro danés · mujeres', 8.7, MAN, '8,7 %'), ('2018 · registro danés · varones', 7.7, MAN, '7,7 %'),
            ('2025 · historia electrónica, Colombia, 15 años', 11.8, OCHRE, '11,8 %'),
            ('2025 · ingresados, China, 2009–2020', 2.82, GRAY, '2,82 %')]
    bars(it, 68, t0 + 74, rows, 25, 504, 262, pitch=40, h=16)
    para(it, 68, t0 + 290, 'P217: IC 95 % 15,8–31,1; en los dos primeros años, 4,0 casos por 100 personas-año (texto completo). P218: 91.587 '
         'personas, 3.910 conversiones, incidencia acumulada. P219: 13.607 pacientes. P220: 12.182 ingresados; el 0,53 % pasó a esquizofrenia.',
         504, size=9.8, lead=13.6)
    panel(it, 601, t0, 1141, t1, 'Predictores de conversión (escala logarítmica)', accent=PURPLE)
    logdots(it, 619, 1110, t0 + 72, [('Síntomas psicóticos · OR (P217)', 4.76, PURPLE, '4,76'),
                                    ('TB familiar · OR (P217)', 2.89, PURPLE, '2,89'),
                                    ('TB parental · HR (P218)', 2.60, OCHRE, '2,60'),
                                    ('Ingreso en el episodio · HR (P218)', 1.76, OCHRE, '1,76'),
                                    ('Depresión psicótica · HR (P218)', 1.73, OCHRE, '1,73'),
                                    ('Psicosis no afectiva previa · HR (P218)', 1.73, OCHRE, '1,73')], 1, 6, [1, 2, 4, 6], 228, pitch=36)
    para(it, 619, t1 - 40, 'Inicio depresivo más precoz: g −0,33 (P217). Razones de riesgo ajustadas en P218.', 504, size=9.8)
    card_row(it, [
        dict(title='Por qué las tasas no se comparan', pill='I', body=[
            'Cohorte prospectiva, registro nacional, historia electrónica o solo ingresados: cada ámbito selecciona gravedad y seguimiento '
            'distintos. La lámina las alinea por año, no las promedia.']),
        dict(title='Predicción individual', pill='E · P219, P220', body=[
            'El modelo colombiano a cinco años tuvo sensibilidad del 72 % y precisión del 38 %. En China, el AUC para TB cae de 0,771 al '
            'año a 0,733 a los siete años.']),
        dict(title='¿Estadio temprano?', pill='I · P221', body=[
            'O’Donovan y Alda (2020) proponen leer la depresión que precede al TB como estadio temprano de la enfermedad, en línea con el '
            'estadiaje de la parte VI.'])],
        556, X3, where='conversion', bsize=11.4, lead=16)
    return it


# ================================================================== N6 · V · polaridad a lo largo de la vida
def polaritylife(n, part):
    it = new_page('Polaridad de inicio y predominante a lo largo de la vida', 'PARTE %s  ·  CURSO · POLARIDAD IV' % part,
                  tag_ok('E · P236 (553 TB I, 2009), P238 (101 mayores de 50 años, 2025) | I · P237 (2025) | relación con p. 56'), n)
    subtitle(it, 'Dos de cada tres TB I debutan con depresión; pasados los 50 años, la mayoría no tiene una polaridad predominante.')
    t0, t1 = 128.0, 520.0
    panel(it, 50, t0, 1141, t1, 'Dos muestras, dos edades', accent=BLUE)
    it.append(text(68, t0 + 64, 'Polaridad del primer episodio · 553 TB I, Reino Unido, 2009 (P236; texto completo)', 'Roboto-Medium', 11, INK))
    from pages38 import split_bar
    split_bar(it, 68, 1123, t0 + 86, [(62, DEP, 'inicio depresivo'), (38, SOFT, 'inicio no depresivo')], h=26)
    it.append(text(68, t0 + 220, 'Polaridad predominante · 101 eutímicos de más de 50 años, Barcelona, 2025 (P238)', 'Roboto-Medium', 11, INK))
    split_bar(it, 68, 1123, t0 + 236, [(59.4, SOFT, 'indeterminada'), (27.7, DEP, 'depresiva'), (12.9, MAN, 'maníaca')], h=26)
    card_row(it, [
        dict(title='Inicio depresivo', pill='E · P236', body=[
            'Se asoció a edad de inicio más temprana, polaridad predominante depresiva, depresiones más frecuentes y graves, y menos psicosis.']),
        dict(title='Sin polaridad predominante', pill='I · P237', body=[
            'La revisión de Barcelona (2025) señala a quienes no tienen polaridad predominante como el subgrupo más difícil de tratar.']),
        dict(title='En la edad avanzada', pill='E · P238', body=[
            'La polaridad indeterminada tuvo más episodios, más ideación suicida y más estacionalidad. Muestra pequeña y transversal.'])],
        536, X3, where='pollife', bsize=12, lead=17)
    return it


# ================================================================== G1 · VII · duración del ensayo
def trialdur(n, part):
    it = new_page('Duración del ensayo y depresión bipolar: 6 frente a 8 semanas', 'PARTE %s  ·  MODULADORES · DISEÑO DE ENSAYOS' % part,
                  tag_ok('E · P250 (2008), P251–P254 | E (experto) · L01 (2007), L05 (feb. 2015), L03 (2019) | I · el diseño puede ocultar el efecto'), n)
    subtitle(it, 'Si el ensayo dura más que el episodio natural, la remisión espontánea alcanza al fármaco: el aripiprazol fue positivo hasta la semana 6 y no en la 8.')
    t0, t1 = 128.0, 476.0
    panel(it, 50, t0, 520, t1, 'Episodio natural y ensayo habitual (L03, cap. 19)', accent=BLUE)
    xa, xb = 190.0, 500.0

    def X(m):
        return xa + (xb - xa) * m / 12.0
    for m in (0, 2, 4, 6, 8, 10, 12):
        it.append(line_top(X(m), t0 + 54, X(m), t0 + 196, stroke=LINE, lw=0.6))
        ctext(it, X(m), t0 + 210, '%d m' % m, 'Roboto-Regular', 9, GRAY)
    rows = [('Manía', 2, 4, MAN, '3 semanas'), ('Depresión bipolar', 2, 6, PURPLE, '6 semanas'), ('TDM', 6, 12, DEP, '8 semanas')]
    for k, (lab, a, z, col, tr) in enumerate(rows):
        yb = t0 + 82 + 44 * k
        it.append(text(68, yb + 4, lab, 'Roboto-Medium', 10.8, INK))
        it.append(rect_top(X(a), yb - 7, X(z), yb + 7, 4, fill=col))
        it.append(text(68, yb + 19, 'ensayo: ' + tr, 'Roboto-Regular', 9.4, GRAY))
    para(it, 68, t0 + 238, '«So six weeks is more scientifically valid than eight weeks» (L03, 2019). Ghaemi da 2–6 meses para la depresión '
         'bipolar en un apartado y 3–6 en otro del mismo capítulo; menos aún con ciclación rápida. Duraciones de experto, no de un estudio '
         'de historia natural citado.', 434, size=10.2, lead=14)
    panel(it, 531, t0, 1141, t1, 'Qué mostraron los ensayos', accent=PURPLE)
    it.append(text(549, t0 + 58, 'Aripiprazol · dos ECA idénticos de 8 semanas (P250, 2008)', 'Roboto-Medium', 11, INK))
    for w in range(1, 9):
        x = 560 + (w - 1) * 64
        if w == 7:
            ctext(it, x + 26, t0 + 92, '·', 'Roboto-Bold', 14, GRAY)
            continue
        ok = w <= 6
        it.append(rect_top(x, t0 + 74, x + 52, t0 + 100, 5, fill=PURPLE if ok else WHITE, stroke=PURPLE, lw=1.2))
        ctext(it, x + 26, t0 + 91, ('sem %d' % w), 'Roboto-Medium', 9.6, WHITE if ok else PURPLE)
    para(it, 549, t0 + 122, '186 y 187 pacientes con aripiprazol frente a 188 y 188 con placebo. Diferencia significativa en MADRS de la semana 1 a '
         'la 6; ninguna en la semana 8, objetivo primario. En análisis secundarios, 5–10 mg/d superó al placebo y más de 10 mg/d no (L03).',
         574, size=10.2, lead=14)
    rows = [('Lurasidona · 6 sem (P251)', 'positivo: MADRS −15,4 frente a −10,7 con placebo; tamaño del efecto 0,51', TEAL),
            ('Ziprasidona · 6 sem (P253)', 'dos ECA negativos en depresión bipolar I', RED),
            ('Ziprasidona adjunta · 6 sem (P252)', 'negativo: −13,2 frente a −12,9 (p = 0,79)', RED),
            ('Ziprasidona · 6 sem (P254)', 'positivo en depresión mixta (n = 73; p = 0,0038)', TEAL)]
    for k, (lab, s, col) in enumerate(rows):
        yb = t0 + 210 + 27 * k
        dot(it, 555, yb - 4, 4.5, col)
        it.append(text(567, yb, lab, 'Roboto-Medium', 10.2, INK))
        it.append(text(780, yb, s, 'Roboto-Regular', 10.2, GRAY))
    para(it, 549, t1 - 26, 'Ziprasidona: también negativa a 6 semanas; la duración no lo explica todo.', 574, size=9.8)
    card_row(it, [
        dict(title='Cronología del argumento', pill='E · L01, L05, L03', body=[
            '2007: «it is my clinical experience that it seems to help some patients with acute bipolar depression» (L01, pág. 210). 2015: '
            'explicita la duración del ensayo (L05, feb.). 2019: lo recoge en el manual (L03, fig. 19.10).']),
        dict(title='Defensa de la ziprasidona', pill='E · L03, L05', body=[
            'No descansa en los ensayos de depresión bipolar, que Ghaemi da por negativos («there just wasn’t benefit»), sino en el mecanismo '
            'IRS/IRN, la experiencia clínica y el ECA de depresión mixta, de tamaño similar al brazo de OFC (n = 86).']),
        dict(title='Lo que no se deduce', pill='I', body=[
            'El objetivo primario de los ensayos de aripiprazol fue negativo y carece de indicación en depresión bipolar. La lámina muestra un '
            'argumento metodológico de experto, no una recomendación.'])],
        490, X3, where='trialdur', bsize=11.2, lead=15.8)
    return it


# ================================================================== G2 · VII · antidepresivos, cifras fechadas
def adghaemi(n, part):
    it = new_page('Antidepresivos en el trastorno bipolar: cifras fechadas, 2001–2024', 'PARTE %s  ·  MODULADORES · ANTIDEPRESIVOS' % part,
                  tag_ok('E · P256 (2007), P1337 (2007), P257 (2011), P258 (2008), P1338 (2022), P1339 (2024), P212 | E (experto) · L04 (2001), L03 (2019), P244 (2003) | H · P245 (2020) | relación con p. 67'), n)
    subtitle(it, 'La prescripción de antidepresivos en el TB ha superado siempre a la de litio; desde 2007, ensayos y metaanálisis hallan, como mucho, un beneficio añadido pequeño.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 690, t1, 'Cronología', accent=RED)
    top = t0 + 46
    rows = [('2001', GRAY, 'Pittsburgh, 457 TB I: el 18 % sin estabilizador, más de dos tercios con antidepresivos y más de un tercio con neurolépticos. '
                         'Hasta 1998 la fluoxetina fue el fármaco más prescrito en el TB; el litio, quinto.', 'L04, cap. 2'),
            ('2004', OCHRE, 'Metaanálisis favorable a los antidepresivos, con viraje similar al placebo (3,8 frente a 4,7 %).', 'P212'),
            ('2007', RED, 'STEP-BD, 26 semanas: recuperación duradera 23,5 % con antidepresivo añadido frente a 27,3 % con placebo (p = 0,40); '
                        'viraje similar.', 'P256'),
            ('2007', RED, 'STEP-BD, 335 depresiones con dos o más síntomas maníacos: el antidepresivo añadido no acortó la recuperación y se '
                        'asoció a más síntomas maníacos a los 3 meses (cohorte).', 'P1337'),
            ('2008', RED, 'Mantenimiento (7 ECA, 350 pacientes): frente a estabilizador solo, RR de nueva depresión 0,84 y de manía 1,37, ambos sin '
                        'significación.', 'P258'),
            ('2011', RED, 'Metaanálisis de 15 estudios (2.373 pacientes): antidepresivos no superiores al placebo ni al tratamiento estándar; viraje '
                        'no aumentado.', 'P257'),
            ('2019', GRAY, 'Uso en EE. UU.: antidepresivos en torno al 50 % de los pacientes con TB; litio en torno al 10 %.', 'L03, cap. 19'),
            ('2022', RED, '19 ECA, antidepresivo añadido frente a estabilizador o antipsicótico solo: respuesta RR 1,10 (0,98–1,23); DME −0,13 '
                        '(−0,24 a −0,02), sin relevancia clínica; viraje RR 0,97 (0,68–1,39).', 'P1338'),
            ('2024', OCHRE, 'Metaanálisis actualizado: respuesta RR 1,12 (1,01–1,25; I² 55 %) y DME −0,20; efecto pequeño, con '
                          'heterogeneidad y sesgos posibles según los propios autores.', 'P1339')]
    for yr, col, body, ref in rows:
        top = trow(it, 68, 672, top, yr, col, body, ref, size=9.8, lead=12.6) + 2
    assert top < 560, ('adghaemi', top)
    panel(it, 701, t0, 1141, t1, 'Hipomanía asociada a antidepresivos (P245)', accent=OCHRE)
    para(it, 719, t0 + 54, 'Cinco modelos explicativos (Gill, Bayes y Parker, 2020):', 404, size=10.6, lead=14.6, color=INK)
    for k, s in enumerate(['evento iatrogénico transitorio', '«bipolar III» específico', 'conversión a TB', 'aceleración de un TB',
                           'coincidencia sin relación con el fármaco']):
        chip(it, 719, t0 + 92 + 26 * k, '%d' % (k + 1), OCHRE, size=9)
        it.append(text(745, t0 + 92 + 26 * k, s, 'Roboto-Regular', 10.6, INK))
    para(it, 719, t0 + 236, 'Más frecuente en mujeres, jóvenes y con TB familiar (P245).', 404, size=10.2, lead=14)
    para(it, 719, t0 + 300, 'Posición de Ghaemi y cols. (2003, P244): reservar el antidepresivo para depresiones graves, retirarlo tras la '
         'recuperación y mantenerlo solo en quienes recaen al retirarlo, «only about 15–20 %» de los deprimidos bipolares.', 404, size=10.2, lead=14)
    card_row(it, [
        dict(title='Argumento bayesiano', pill='E · Ghaemi, 2010', body=[
            'En Psychiatric Times (dic. 2010) Ghaemi estima que, con una probabilidad previa del 25 %, un metaanálisis de pocos estudios '
            'heterogéneos la eleva solo a un 41 %.']),
        dict(title='Balance de 2019', pill='E · L03', body=[
            '«Ineffective at best and harmful at worst»: sin eficacia aguda ni preventiva, con viraje y aceleración de ciclos en torno a un '
            'cuarto de los pacientes, según su lectura.']),
        dict(title='Fuera del alcance', pill='I', body=[
            'La lámina fecha cifras y juicios. Las guías mantienen indicaciones restringidas (pp. 89–90).'])],
        574, X3, where='adghaemi', bsize=11.6, lead=16.4)
    return it


# ================================================================== G5 · X · qué es un estabilizador
def moodstab(n, part):
    it = new_page('Qué es un estabilizador: el criterio de Ghaemi, 2001–2022', 'PARTE %s  ·  TRATAMIENTO · CONCEPTO' % part,
                  tag_ok('E (experto) · L04, L01, L05, L03, P246 | E · P279 (2002) | I · P248 (2024) | relación con pp. 87–90'), n)
    subtitle(it, 'Para Ghaemi un estabilizador es lo que previene episodios; su lista se ha estrechado y su juicio sobre la lamotrigina ha cambiado.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 1141, t1, 'Evolución fechada del criterio', accent=TEAL)
    top = t0 + 46
    rows = [('2001', GRAY, 'Propone invertir la polifarmacia habitual: mucho estabilizador, antipsicótico atípico frecuente y poco antidepresivo.', 'L04, cap. 2'),
            ('2002', BLUE, 'Kahn y Chaplan: dos familias de «estabilizadores», por segundos mensajeros (litio, anticonvulsivos) o por monoaminas '
                         '(antipsicóticos atípicos); ninguna terapia ideal única.', 'P279'),
            ('2008', TEAL, 'Definición por la profilaxis: «agente con eficacia profiláctica» (pág. 70). Cuatro estabilizadores primarios: litio, valproato, '
                         'carbamazepina y lamotrigina (pág. 158). Olanzapina y aripiprazol no lo son pese a su indicación (pág. 208). Su algoritmo '
                         'prefiere lamotrigina para prevenir depresión (pág. 241).', 'L01'),
            ('2017', OCHRE, '«Estabilizar desde abajo» es una expresión comercial que confunde.', 'L05, ene. 2017'),
            ('2019', PURPLE, 'Retira la preferencia por lamotrigina: no supera al litio en profilaxis depresiva en diseños no sesgados y es igual al '
                           'placebo en ciclación rápida (dos ECA); litio con valproato supera a la monoterapia (BALANCE). Los mantenimientos '
                           '«enriquecidos» de antipsicóticos no prueban estabilización.', 'L03, cap. 19'),
            ('2022', RED, 'Distingue efecto sintomático de efecto modificador de la enfermedad; los ensayos de retirada aleatorizada darían '
                        'falsos positivos de mantenimiento.', 'P246')]
    for yr, col, body, ref in rows:
        top = trow(it, 68, 1123, top, yr, col, body, ref, size=11.4, lead=15.8) + 18
    card_row(it, [
        dict(title='Por qué difieren las guías', pill='I · P248', body=[
            'Park y cols. (2024) comparan guías posteriores a 2014: consenso frente a metaanálisis, fecha del análisis, selección de estudios, '
            'enzimas metabólicas por ascendencia y política sanitaria.']),
        dict(title='Lo que es opinión', pill='E', body=[
            'Las filas de 2001, 2007, 2017, 2019 y 2022 son juicios de Ghaemi, fechados. La de 2002 es una revisión narrativa.']),
        dict(title='Relación con el atlas', pill='G', body=[
            'La capa no prescriptiva de la parte X y las jerarquías de guías (pp. 89–90) se leen junto a esta definición, no en su lugar.'])],
        574, X3, where='moodstab', bsize=11.6, lead=16.4)
    return it


# ================================================================== T1 · IX · transdiagnóstico y biomarcadores candidatos
def transdx(n, part):
    it = new_page('Marco transdiagnóstico y biomarcadores candidatos, 2019–2026', 'PARTE %s  ·  BIOLOGÍA · TRANSDIAGNÓSTICO' % part,
                  tag_ok('E · P283 (2025), P284 (2026), P285 (2019), P286 (2019) | H · P249 (2026) | I · calidad baja del campo | relación con p. 85'), n)
    subtitle(it, 'Redes de síntomas y conectividad compartidas entre diagnósticos; el término «transdiagnóstico» aún se usa sin definición común.')
    specs = [
        ('Red de ansiedad en TB y TDM', 'E · P283', BLUE,
         '815 pacientes con BAI > 8 (TDM 332, TB 483). Nodos centrales comunes: perder el control, ahogo, respiración, inestabilidad y temblor. '
         'Misma estructura; fuerza global algo mayor en el TDM. Corea, 2025.'),
        ('Conectividad en TDAH y TB', 'E · P284', PURPLE,
         '40 TDAH, 49 TB y 49 controles (OpenfMRI). Común: menor conectividad precúneo–fusiforme. La conexión occipital inferior–lingual se '
         'asocia a inquietud en el TDAH y a la YMRS en el TB. Afecta a percepción emocional e interocepción.'),
        ('Continuo expandido esquizofrenia–TB', 'E · P285', MAN,
         '46 esquizofrenia, 46 TB y 66 controles; morfometría basada en fuentes. Núcleo psicótico común; núcleo cognitivo más alterado en la '
         'esquizofrenia y afectivo algo más en el TB (2019).'),
        ('Psiquiatría transdiagnóstica', 'E · P286', GRAY,
         '111 estudios con «transdiagnostic» en el título hasta mayo de 2018; muestras de 15 a 91.199 (mediana 148). Calidad generalmente baja '
         'y definiciones inconsistentes (Fusar-Poli y cols., 2019).')]
    t0 = 128.0
    hs = []
    for k, (ttl, pill, acc, body) in enumerate(specs):
        x0, x1 = X2[k % 2]
        tt = t0 + (k // 2) * 200
        card(it, x0, tt, x1, title=ttl, body=[body], t1=tt + 188, accent=acc, pill=pill, bsize=12.4, lead=18, where='transdx')
    note(it, 50, 540, 1141, 'Microbiota, viroma y metaboloma · H · P249 (2026)',
         ['Estudio transversal: 90 pacientes sin tratamiento con depresión bipolar y 30 controles. 249 especies bacterianas y 7 víricas '
          'difieren tras corrección; 261 metabolitos séricos. Un modelo que integra las tres capas discrimina con AUC 0,986. Panel candidato '
          'sin validación externa, no prueba diagnóstica; amplía la lámina de microbiota de la parte IX.'], kind='info', where='transdx2')
    return it


# ================================================================== G6 · XII · antipsicóticos en depresión bipolar
def apdep(n, part):
    it = new_page('Antipsicóticos en depresión bipolar: NNT y juicio de experto', 'PARTE %s  ·  FARMACOLOGÍA · DEPRESIÓN BIPOLAR' % part,
                  tag_ok('E · P255 (2003), P251, P265 (2019), P266 (2021), P243 (2025) | material docente NEI 2024 | E (experto) · L03 (2019)'), n)
    subtitle(it, 'Los NNT ordenan los fármacos con indicación; Ghaemi añade lo que el diseño de cada ensayo deja fuera.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 590, t1, 'NNT de respuesta y remisión frente a placebo', accent=TEAL)
    it.append(text(260, t0 + 58, 'respuesta', 'Roboto-Bold', 9.6, TEAL))
    it.append(text(420, t0 + 58, 'remisión', 'Roboto-Bold', 9.6, BLUE))
    rows = [('Olanzapina-fluoxetina', 4, 5), ('Quetiapina', 6, 6), ('Lurasidona', 5, 7), ('Cariprazina', 10, 11), ('Lumateperona', 7, 16)]
    for k, (lab, a, b) in enumerate(rows):
        yb = t0 + 88 + 30 * k
        it.append(text(68, yb + 3, lab, 'Roboto-Regular', 10.8, INK))
        it.append(rect_top(260, yb - 7, 260 + a * 8, yb + 5, 2, fill=TEAL))
        it.append(text(266 + a * 8, yb + 3, str(a), 'Roboto-Medium', 9.8, INK))
        it.append(rect_top(420, yb - 7, 420 + b * 8, yb + 5, 2, fill=BLUE))
        it.append(text(426 + b * 8, yb + 3, str(b), 'Roboto-Medium', 9.8, INK))
    para(it, 68, t0 + 254, 'Tabla de una presentación docente (Singh, NEI, 2024) que cita a Citrome (P265) y el ensayo de lumateperona (P266). '
         'Indicación en TB II: quetiapina y lumateperona. Datos de mantenimiento: solo quetiapina.', 504, size=10, lead=13.8)
    panel(it, 601, t0, 1141, t1, 'Lo que Ghaemi lee en los ensayos (L03, 2019)', accent=PURPLE)
    para(it, 619, t0 + 56, 'Olanzapina-fluoxetina: el ensayo se diseñó para la olanzapina (unos 370 pacientes frente a 377 con placebo; OFC, 86). '
         'Para Ghaemi la olanzapina sola aporta unos 2 puntos MADRS, por sueño y apetito.', 504, size=10.4, lead=14.4)
    para(it, 619, t0 + 132, 'Resumen indexado (P255, 2003): MADRS −11,9 con placebo, −15,0 con olanzapina y −18,5 con OFC a 8 semanas; remisión '
         '24,5 %, 32,8 % y 48,8 %. La diferencia de la olanzapina es de 3,1 puntos.', 504, size=10.4, lead=14.4, color=GRAY)
    para(it, 619, t0 + 208, 'Quetiapina: dos ensayos de 8 semanas positivos, pero la sedación pudo romper el ciego y sobrestimar el efecto. '
         'Lurasidona: ensayos de 6 semanas, diseño válido (P251).', 504, size=10.4, lead=14.4)
    para(it, 619, t0 + 270, 'Recomienda lurasidona, aripiprazol o ziprasidona por el riesgo metabólico de quetiapina y OFC; los demás sin '
         'indicación en depresión bipolar (lámina de duración del ensayo, parte VII).', 504, size=10.4, lead=14.4)
    card_row(it, [
        dict(title='Pramipexol · PAX-BD (2025)', pill='E · P243', body=[
            '39 pacientes con depresión bipolar resistente. A las 12 semanas, d −0,72 sin significación (p = 0,087); a las 36, ventaja en QIDS-SR y '
            'función. Al salir: respuesta 46 % frente a 6 % y remisión 31 % frente a 0 %. Más hipomanía a las 12 semanas.']),
        dict(title='NNT y cifras de experto', pill='I', body=[
            'Los NNT proceden de ensayos de 6–8 semanas con poblaciones y objetivos distintos; no ordenan la eficacia en mantenimiento. Las '
            'cifras de Ghaemi son redondeos de experto y se citan como tales.']),
        dict(title='Hipótesis antimixta', pill='H · L03', body=[
            'Ghaemi propone que el efecto «antidepresivo» de los antipsicóticos sería sobre todo antimixto, porque la mayoría de las '
            'depresiones bipolares serían mixtas. No hay ensayo que lo contraste.'])],
        484, X3, where='apdep', bsize=11.4, lead=16)
    return it


# ================================================================== G4 · XIV · litio y suicidio 1990–2025
def lithiumsuicide(n, part):
    it = new_page('Litio y suicidio: cifras fechadas, 1990–2025', 'PARTE %s  ·  SUICIDIO · LITIO' % part,
                  tag_ok('E · P260 (2000) [δ], P100 (2013), P267 (2020), P272 (2025) | E (experto) · L05 (2015, 2016) | relación con p. 126'), n)
    subtitle(it, 'Cada década repite la señal con un diseño distinto: series clínicas, metaanálisis de ECA y revisiones; el litio sigue siendo el único fármaco con ella.')
    t0, t1 = 128.0, 560.0
    panel(it, 50, t0, 1141, t1, 'Cronología', accent=RED)
    top = t0 + 50
    rows = [('1990', GRAY, 'Prevalencia media ponderada de suicidio del 18,9 % en 31 estudios con 9.389 pacientes (Goodwin y Jamison, citados en P260).', 'P260 [δ]'),
            ('2000', RED, 'Intentos y suicidios: 3,2 por 100 pacientes-año sin litio frente a 0,37 con litio, 8,6 veces menos. Cohorte del NIMH: 954 '
                        'pacientes, 32 suicidios, el 41 % en el primer año. Solo dos estudios con anticonvulsivos, incompletos.', 'P260 [δ]'),
            ('2013', RED, 'Metaanálisis de 48 ECA en trastornos del ánimo: frente a placebo, OR de suicidio 0,13 (0 frente a 6 suicidios).', 'P100'),
            ('2015', OCHRE, 'Ghaemi compara: el litio sería unas 90 veces más potente que los antidepresivos frente al suicidio (cálculo del autor).', 'L05, abr. 2015'),
            ('2016', OCHRE, 'Litio en el agua de bebida: unos 25 mg/d de carbonato podrían prevenir el suicidio, según estudios ecológicos.', 'L05, abr. 2016'),
            ('2020', RED, 'Suicidio en el TB unas 20–30 veces el de la población general; el litio, único fármaco asociado a menos suicidios en el TB.', 'P267'),
            ('2025', TEAL, 'Optimizar el litio: mantenerlo en el nivel terapéutico más bajo de cada paciente, con vigilancia de niveles y efectos '
                         'adversos.', 'P272')]
    for yr, col, body, ref in rows:
        top = trow(it, 68, 1123, top, yr, col, body, ref, size=11.6, lead=16) + 22
    card_row(it, [
        dict(title='Diseños distintos', pill='I', body=[
            'Las cifras de 1990 y 2000 proceden de series clínicas y comparaciones no aleatorizadas; la de 2013, de ECA con pocos eventos. No '
            'son estimaciones del mismo parámetro.']),
        dict(title='Fuente no indexada', pill='δ', body=[
            'Goodwin y Ghaemi (2000) es un suplemento de CNS Spectrums sin registro en PubMed; se cita por su DOI de Cambridge.']),
        dict(title='Relación con el atlas', pill='G', body=[
            'Completa la parte XIV (p. 126) con la dimensión temporal; los ECA recientes discrepantes siguen en esa página.'])],
        574, X3, where='lisuic', bsize=11.6, lead=16.4)
    return it


# ================================================================== L · XV · lecturas recomendadas y material docente
READ1 = [
    ('P279', '2002', 'Kahn y Chaplan · CNS Spectr', 'El estabilizador «suficiente»: dos familias por mecanismo; ninguna terapia ideal única.'),
    ('P261', '2003', 'Holtzheimer y Neumaier · CNS Spectr', 'Tratamiento de la manía aguda: revisión docente de su época.'),
    ('P281', '2007', 'Tamminga y Davis · Schizophr Bull', 'Neurofarmacología de la psicosis.'),
    ('P264', '2008', 'Ghaemi y cols. (ISBD) · Bipolar Disord', 'Guías diagnósticas de la ISBD para el espectro bipolar.'),
    ('P262', '2013', 'Ghaemi · Psychiatry Investig', 'Espectro bipolar: revisión del concepto y propuesta de futuro.'),
    ('P280', '2013', 'Phillips y Kupfer · Lancet', 'Diagnóstico del TB: retos y direcciones futuras.'),
    ('P269', '2014', 'Singh, Ketter y Chang · Curr Psychiatry Rep', 'TB en la infancia frente a otros trastornos psiquiátricos.'),
    ('P268', '2015', 'Goes · Curr Psychiatry Rep', 'Importancia de los estados de ansiedad en el TB.'),
    ('P270', '2015', 'Murru y cols. · Curr Psychiatry Rep', 'Manejo de los efectos adversos de los estabilizadores.'),
    ('P282', '2018', 'Parker y cols. (AREDOC) · Aust N Z J Psychiatry', 'Propuesta de revisión de los criterios DSM-5 del TB.'),
    ('P276', '2019', 'Corponi y cols. · Eur Neuropsychopharmacol', 'Perfil de lurasidona, brexpiprazol, cariprazina y lumateperona.'),
    ('P273', '2019', 'Sit y Haigh · Curr Psychiatry Rep', 'Luz brillante en la depresión bipolar.'),
    ('P267', '2020', 'Miller y Black · Curr Psychiatry Rep', 'Suicidio en el TB: factores de riesgo y papel del litio.'),
    ('P275', '2020', 'Wang y cols. · J Affect Disord', 'Lurasidona añadida a estabilizador en depresión bipolar I: metaanálisis.'),
    ('P277', '2021', 'Chen y cols. · Clin Epidemiol', 'Fármacos y neuroestimulación sobre dominios cognitivos en el TB: metaanálisis.'),
    ('P274', '2021', 'Keramatian y cols. · Curr Psychiatry Rep', 'Antipsicóticos atípicos en ECA recientes: revisión sistemática.'),
    ('P278', '2024', 'Martínez-Raga y cols. · Eur Rev Med Pharmacol Sci', 'Cariprazina en patología dual: experiencia de expertos.'),
    ('P271', '2025', 'Yocum y Singh · Curr Psychiatry Rep', 'Tendencias globales de la farmacoterapia del TB.'),
    ('P272', '2025', 'Strawbridge y cols. · Curr Psychiatry Rep', 'Litio: optimizar dosis, titulación y vigilancia.'),
]
READ2 = [
    ('L01', '2008', 'Ghaemi · Mood Disorders, 2.ª ed. · LWW', 'Manual práctico; caps. 7, 13 y 19 sobre estabilizadores y depresión bipolar.'),
    ('L04', '2001', 'Ghaemi (ed.) · Polypharmacy in Psychiatry · Dekker', 'Cap. 2 (Ghaemi y Ko): polifarmacia en el TB.'),
    ('L05', '2015–18', 'Ghaemi · The Psychiatry Letter, vols. 1–4', 'Boletín mensual; origen fechado de las tesis de L03.'),
    ('L03', '2019', 'Ghaemi · Clinical Psychopharmacology · OUP', 'Cap. 19 (enfermedades afectivas), cap. 14 y apéndices I–IV.'),
    ('L06', '2022', 'Carlson y Birkett · Physiology of Behavior, 13.ª ed. · Pearson', 'Cap. 17, págs. 566–579: bases biológicas de los trastornos del ánimo.'),
]
NEI = [
    ('2022', 'Citrome L.', '«Keep it steady: maintenance treatment for bipolar disorders». NEI Congress.'),
    ('2023', 'McIntyre RS, Singh MK.', '«BPI and BPII: diagnosing and treating across the spectrum». NEI Congress.'),
    ('2023', 'McIntyre RS.', '«The “mania” event: distinguishing between and treating BPI and BPII». NEI Synapse.'),
    ('2024', 'Meyer JM.', '«Atypical antipsychotics for depressive episodes: clinical considerations and strategies in BD vs MDD». NEI Congress.'),
    ('2024', 'Singh MK.', '«“Anti-mood-chotic-abilizers”: utilization of “antipsychotics” in the treatment of bipolar disorder». NEI.'),
]


def _readrow(it, top, ref, yr, who, what):
    it.append(text(68, top, ref, 'Roboto-Bold', 10.4, NAVY))
    it.append(text(112, top, yr, 'Roboto-Medium', 10.4, TEAL))
    it.append(text(172, top, who, 'Roboto-Medium', 10.4, INK))
    it.append(text(560, top, what, 'Roboto-Regular', 10.4, GRAY))
    assert sw(who, 'Roboto-Medium', 10.4) < 380, who
    assert 560 + sw(what, 'Roboto-Regular', 10.4) < 1125, what
    it.append(line_top(68, top + 8, 1123, top + 8, stroke=LINE, lw=0.5))


def reading1(n, part):
    it = new_page('Lecturas recomendadas · artículos, 2002–2025', 'PARTE %s  ·  REFERENCIA · LECTURAS' % part,
                  tag_ok('Lecturas recomendadas, verificadas en PubMed el 28-nov-2026 | no aportan cifras nuevas a las láminas salvo donde se citan'), n)
    subtitle(it, 'Revisiones y ensayos útiles para estudiar el espectro bipolar, ordenados por año. Una línea describe qué es cada uno, no lo que concluye.')
    panel(it, 50, 128, 1141, 690, 'Artículos', accent=TEAL)
    top = 176.0
    for r in READ1:
        _readrow(it, top, *r)
        top += 26.4
    para(it, 68, 712, 'Las fichas completas, con DOI y enlace a PubMed, están en la bibliografía. Varias se citan también como fuente en las láminas '
         'de esta edición (P262, P264, P267, P272, P279).', 1060, size=10, lead=14)
    return it


def reading2(n, part):
    it = new_page('Lecturas recomendadas · libros y material docente', 'PARTE %s  ·  REFERENCIA · LECTURAS II' % part,
                  tag_ok('Libros L01, L03–L06 | presentaciones NEI 2022–2024, sin revisión por pares | E (experto) cuando se citan en láminas'), n)
    subtitle(it, 'Los libros de Ghaemi se citan como opinión de experto fechada; las presentaciones NEI, como material docente.')
    panel(it, 50, 128, 1141, 330, 'Libros', accent=PURPLE)
    top = 176.0
    for r in READ2:
        _readrow(it, top, *r)
        top += 28
    panel(it, 50, 344, 1141, 560, 'Material docente · presentaciones del NEI (Neuroscience Education Institute)', accent=OCHRE)
    top = 392.0
    for yr, who, what in NEI:
        it.append(text(68, top, yr, 'Roboto-Medium', 10.4, TEAL))
        it.append(text(112, top, who, 'Roboto-Medium', 10.4, INK))
        it.append(text(282, top, what, 'Roboto-Regular', 10.2, GRAY))
        assert 282 + sw(what, 'Roboto-Regular', 10.2) < 1125, what
        it.append(line_top(68, top + 8, 1123, top + 8, stroke=LINE, lw=0.5))
        top += 30
    card_row(it, [
        dict(title='Cómo se citan', pill='I', body=[
            'Las presentaciones NEI no tienen revisión por pares ni registro bibliográfico; se citan por autor, título y año, y sus cifras '
            'remiten a la fuente primaria que muestran (p. ej., P265 y P266 en la lámina de antipsicóticos).']),
        dict(title='Por qué se incluyen', pill='I', body=[
            'Resumen con claridad el estado de la cuestión de 2022–2024 y su autoría es identificable. No sustituyen a las guías ni a los '
            'ensayos citados en el atlas.'])],
        574, X2, where='reading2', bsize=11.6, lead=16.4)
    return it


# ------------------------------------------------------------------ inserción (numeración de la v3.11)
_AFTER_FN = {P42.P41.adcycling: [trialdur], P42.switchrates: [adghaemi], P42.P41.firstep: [polaritylife],
             P42.P41.underdx: [latency], P42.P41.safetygrid: [apdep], P42.P41.gutbrain: [transdx], P42.P41.reconcile: [moodstab]}
_AFTER_OLD = {15: [models], 32: [mixprev], 33: [mixtx, ghaemimixed], 40: [bpd], 43: [psychdep], 53: [conversion],
              126: [lithiumsuicide], 131: [reading1, reading2]}
INSERT = []
for a, f in P42.INSERT:
    INSERT.append((a, f))
    for g in _AFTER_FN.get(f, []):
        INSERT.append((a, g))
for a, fs in _AFTER_OLD.items():
    INSERT.extend((a, f) for f in fs)
INSERT.sort(key=lambda t: t[0])          # orden estable: dentro de cada página antigua se conserva el orden de inserción
NEW43 = [models, mixprev, mixtx, ghaemimixed, latency, bpd, psychdep, conversion, polaritylife, trialdur, adghaemi, transdx,
         moodstab, apdep, lithiumsuicide, reading1, reading2]
assert len(INSERT) == len(P42.INSERT) + len(NEW43)
