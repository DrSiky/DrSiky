"""Láminas nuevas del Atlas v3.12, insertadas en las partes de la estructura progresiva.

Fuentes: P91 (CANMAT/ISBD 2018, texto completo: tablas 10, 14, 17, 19–24 y figuras 1–8), P142 (CANMAT/ISBD 2021, presentaciones
mixtas), P201 (Keramatian 2023, actualización), P202 y P210 (Ghaemi 2000), P203 (Bartoli 2024), P204 (Cavaleri 2025),
P205 (Li 2022), P206 (Fountoulakis 2008), P207 (Wehr 1988), P208 (Isometsä 1994), P209 (Høyer 2004), P211 (Post 2006),
P212 (Gijsman 2004), P213 (Benazzi y Akiskal 2001), P18 (Angst 2005) y L02 (El-Mallakh y Ghaemi 2006, libro).
Verificación en PubMed el 28-nov-2026. Las remisiones «p. N» usan la numeración de la v3.11 y se recalculan al construir.
Convención F/E/I/H/G. No prescriptivo."""
import math

from layout31 import (new_page, card, card_row, note, sw, text, rect_top, line_top, path, rrect_ops, Y, wrap,
                      PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED, PILLFILL, NOTEFILL, INFOFILL)
from pages32 import panel, subtitle
from pages33 import arrow, dot, ctext, lines_block
from pages38 import num, key2, split_bar
from pages39 import pairs

GREEN = (0.20, 0.55, 0.30)
PALE = (0.97, 0.96, 0.93)
SOFT = (0.93, 0.92, 0.89)
DEP = (0.25, 0.45, 0.68)
MAN = (0.76, 0.36, 0.28)
DEPL = (0.78, 0.85, 0.92)
MANL = (0.95, 0.83, 0.79)


def chip(it, x, base, s, col, size=9.6, fg=WHITE, pad=7):
    w = sw(s, 'Roboto-Medium', size) + 2 * pad
    it.append(rect_top(x, base - size - 3, x + w, base + 4, 7, fill=col))
    it.append(text(x + pad, base, s, 'Roboto-Medium', size, fg))
    return x + w + 5


def para(it, x, base, s, width, size=10.5, color=GRAY, lead=14.5, font='Roboto-Regular'):
    lines = wrap(s, font, size, width)
    for k, ln in enumerate(lines):
        it.append(text(x, base + k * lead, ln, font, size, color))
    return base + len(lines) * lead


def pie(it, cx, ct, r, frac, col, neg=False):
    """Icono de nivel de evidencia: fracción rellena (1 = nivel 1 … 0,25 = nivel 4); rojo si negativa."""
    c = RED if neg else col
    dot(it, cx, ct, r, WHITE, stroke=c, lw=1.1)
    if frac >= 0.999:
        dot(it, cx, ct, r, c)
        return
    ops = [('m', cx, Y(ct)), ('l', cx, Y(ct - r))]
    nseg = max(4, int(24 * frac))
    for k in range(1, nseg + 1):
        a = 2 * math.pi * frac * k / nseg
        ops.append(('l', cx + r * math.sin(a), Y(ct - r * math.cos(a))))
    ops.append(('h',))
    it.append(path(ops, fill=c))


LEV = {1: 1.0, 2: 0.75, 3: 0.5, 4: 0.25}


def ev(it, cx, ct, v, col=TEAL):
    """v: 1–4, -1…-4 (negativa), None (sin datos), '?' (lectura dudosa)."""
    if v is None:
        it.append(line_top(cx - 4, ct, cx + 4, ct, stroke=GRAY, lw=1.2))
    elif v == '?':
        ctext(it, cx, ct + 4, '?', 'Roboto-Bold', 10, GRAY)
    else:
        pie(it, cx, ct, 6.0, LEV[abs(v)], col, neg=v < 0)


def imp(it, cx, ct, s):
    col = {'–': GRAY, '+': INK, '++': OCHRE, '+++': RED}[s]
    ctext(it, cx, ct + 4, s, 'Roboto-Bold' if s != '–' else 'Roboto-Regular', 10.5, col)


# ------------------------------------------------------------------ I · escalera 0–VI
LADDER = [('0', 'Esquizofrenia', PURPLE),
          ('½', 'Trastorno esquizobipolar (esquizoafectivo)', PURPLE),
          ('I', 'Trastorno bipolar «clásico»', NAVY),
          ('I½', 'Depresión con hipomanía prolongada', NAVY),
          ('II', 'Hipomanía y depresión mayor', NAVY),
          ('II½', 'Depresión sobre temperamento ciclotímico', OCHRE),
          ('III', 'Depresión recurrente con hipomanía solo asociada a antidepresivos u otra terapia somática', RED),
          ('III½', 'Oscilaciones que persisten más allá del abuso de estimulantes o alcohol', RED),
          ('IV', 'Depresión sobre temperamento hipertímico', OCHRE),
          ('V', 'Depresiones recurrentes sin hipomanía discreta, con hipomanía mixta (irritabilidad, agitación, pensamiento acelerado) durante la depresión', NAVY),
          ('VI', 'Bipolaridad en el marco de una demencia', GRAY)]

PT = [('Enfoque', 'psicosocial (Millon)', 'biomédico, de Hipócrates a Kraepelin, Kretschmer y Akiskal'),
      ('Ámbito', 'funcionamiento social e interpersonal; conducta', 'toda la conducta y la experiencia interna'),
      ('Aparición', 'se configura al inicio de la vida adulta', 'evidente desde la infancia'),
      ('Especie', 'rasgo exclusivamente humano', 'aspectos observables en primates'),
      ('Biografía', 'partes selectivas de la historia personal', 'toda la historia personal'),
      ('Familia', 'desatiende los antecedentes familiares', 'incluye los antecedentes familiares'),
      ('Ánimo y afecto', 'los desatiende o excluye', 'los incluye'),
      ('Sexo', 'lo desatiende', 'lo incluye'),
      ('Otros trastornos', '«independiente» de ellos', 'relacionado con ellos'),
      ('Cambio', 'en general no cambia', 'cambia con el desarrollo y por agresión'),
      ('Medicación', 'sin relación', 'incluye respuesta y reacción a fármacos')]


def ladder(n, part):
    it = new_page('Tipos bipolares de 0 a VI; temperamento y personalidad', 'PARTE %s  ·  ESPECTRO · TIPOS' % part,
                  'H · P206 (tablas 3 y 4; derivadas de Akiskal) | I · propuesta de autor, sin datos | relación con pp. 9, 11, 24 y 25', n)
    subtitle(it, 'Una propuesta ampliada del espectro ordena once tipos según su anclaje: psicosis, episodio, temperamento, sustancia o fármaco, cerebro.')
    t0, t1 = 128.0, 640.0
    panel(it, 50, t0, 585, t1, 'Escalera bipolar de 0 a VI (P206, tabla 3)', accent=PURPLE)
    base = t0 + 60
    for code, lab, col in LADDER:
        it.append(rect_top(66, base - 14, 120, base + 6, 6, fill=col))
        ctext(it, 93, base, code, 'Roboto-Bold', 11, WHITE)
        lines = wrap(lab, 'Roboto-Regular', 11, 440)
        for k, ln in enumerate(lines):
            it.append(text(132, base + k * 14, ln, 'Roboto-Regular', 11, INK))
        base += 22 + 14 * (len(lines) - 1) + 12
    x = 66
    for lab, col in (('psicosis', PURPLE), ('episodio', NAVY), ('temperamento', OCHRE), ('fármaco o sustancia', RED), ('cerebro', GRAY)):
        x = chip(it, x, t1 - 22, lab, col, size=9.2)
    panel(it, 600, t0, 1141, t1, 'Personalidad frente a temperamento (P206, tabla 4)', accent=OCHRE)
    it.append(text(726, t0 + 56, 'Personalidad', 'Roboto-Bold', 11, NAVY))
    it.append(text(936, t0 + 56, 'Temperamento', 'Roboto-Bold', 11, OCHRE))
    base = t0 + 84
    for lab, a, c in PT:
        la = wrap(a, 'Roboto-Regular', 10.5, 196)
        lc = wrap(c, 'Roboto-Regular', 10.5, 190)
        h = max(len(la), len(lc))
        it.append(text(616, base, lab, 'Roboto-Medium', 10.5, GRAY))
        for k, ln in enumerate(la):
            it.append(text(726, base + 13.5 * k, ln, 'Roboto-Regular', 10.5, INK))
        for k, ln in enumerate(lc):
            it.append(text(936, base + 13.5 * k, ln, 'Roboto-Regular', 10.5, INK))
        it.append(line_top(616, base + 13.5 * (h - 1) + 9, 1126, base + 13.5 * (h - 1) + 9, stroke=LINE, lw=0.6))
        base += 13.5 * (h - 1) + 26
    it.append(text(616, t1 - 18, 'Ambos incluyen cognición y emoción (filas comunes omitidas).', 'Roboto-Regular', 9.6, GRAY))
    card_row(it, [
        dict(title='Qué aporta', pill='H', body=[
            'Hace visible que la «bipolaridad» puede anclarse en un temperamento, en una exposición o en una enfermedad cerebral, y no '
            'solo en episodios espontáneos. Bipolar 0 (esquizofrenia) es una extensión del propio autor; el esquema de Akiskal suele empezar en ½.']),
        dict(title='Advertencias del atlas', pill='I', body=[
            'Ningún tipo de la escalera es categoría oficial ni tiene criterios validados. La tabla 4 es un contraste conceptual sin datos. '
            'El autor llama «diagnóstico por contratransferencia» al uso del trastorno de personalidad como cajón de casos refractarios o mixtos: es opinión.'])],
        654, [(50, 590), (601, 1141)], where='ladder', bsize=11, lead=15.5)
    return it


# ------------------------------------------------------------------ II · bipolos de síntomas
BIP = [('Ánimo', [('Ánimo deprimido', 'Elevación del ánimo, irritabilidad'), ('=Labilidad del ánimo', ''),
                  ('Anhedonia', 'Implicación excesiva en actividades placenteras'), ('Desesperanza, indefensión', 'Ira')]),
       ('Pensamiento', [('Baja autoestima', 'Autoestima inflada o grandiosidad'), ('Contenido depresivo', 'Contenido maníaco'),
                        ('Culpa', 'Actitud expansiva, impulsividad')]),
       ('Cognición', [('Habla disminuida', 'Más locuaz, presión del habla'), ('—', 'Fuga de ideas, pensamiento acelerado'),
                      ('—', 'Pensamiento agudizado o inusualmente creativo'), ('Dificultad de concentración', 'Distraibilidad'),
                      ('Indecisión', 'Impulsividad')]),
       ('Somático', [('Insomnio o hipersomnia', 'Menor necesidad de sueño'), ('Pérdida de libido', 'Más actividad sexual'),
                     ('Cansancio, fatiga, parálisis plúmbea', 'Actividad motora excesiva, energía alta'),
                     ('Cambios de peso o de apetito', 'Pérdida de peso por hiperactividad')]),
       ('Activación', [('Menos actividad dirigida a objetivos', 'Más actividad dirigida a objetivos'),
                       ('Enlentecimiento o agitación', 'Agitación psicomotora'), ('Conducta pasiva', 'Agresividad verbal o física')]),
       ('Socialidad', [('Retraimiento psicosocial', 'Sociabilidad aumentada, desinhibición, conducta impulsiva')]),
       ('Otros', [('Pensamientos o intentos suicidas', 'Pensamientos de omnipotencia'), ('=Ansiedad', '')])]


def bipoles(n, part):
    it = new_page('Bipolos de síntomas: depresión y manía en espejo', 'PARTE %s  ·  FENOMENOLOGÍA · BIPOLOS' % part,
                  'I · P206 (tabla 2, a partir de Akiskal) | G · espejo editorial sin escala | relación con pp. 16–18, 22 y 26–32', n)
    subtitle(it, 'Cada síntoma depresivo tiene un opuesto maníaco; dos aparecen en ambos polos. La lista no mide gravedad ni frecuencia.')
    t0, t1 = 128.0, 680.0
    panel(it, 50, t0, 1141, t1, 'Síntomas y signos por dominio (P206, tabla 2)', accent=PURPLE)
    cx = 640.0
    it.append(text(cx - 24 - sw('POLO DEPRESIVO', 'Roboto-Bold', 10.5), t0 + 58, 'POLO DEPRESIVO', 'Roboto-Bold', 10.5, DEP))
    it.append(text(cx + 24, t0 + 58, 'POLO MANÍACO', 'Roboto-Bold', 10.5, MAN))
    base = t0 + 80
    it.append(line_top(cx, t0 + 66, cx, t1 - 34, stroke=LINE, lw=1.4))
    for dom, rows in BIP:
        it.append(text(70, base, dom.upper(), 'Roboto-Bold', 9.8, GRAY))
        for a, c in rows:
            if a.startswith('='):
                s = a[1:]
                w = sw(s, 'Roboto-Medium', 10.5) + 22
                it.append(rect_top(cx - w / 2, base - 12, cx + w / 2, base + 5, 8, fill=PURPLE))
                ctext(it, cx, base, s, 'Roboto-Medium', 10.5, WHITE)
            else:
                if a != '—':
                    it.append(rect_top(cx - 18 - sw(a, 'Roboto-Regular', 10.5) - 12, base - 12, cx - 12, base + 5, 6, fill=DEPL))
                    it.append(text(cx - 24 - sw(a, 'Roboto-Regular', 10.5), base, a, 'Roboto-Regular', 10.5, INK))
                else:
                    it.append(text(cx - 30, base, '—', 'Roboto-Regular', 10.5, GRAY))
                it.append(rect_top(cx + 12, base - 12, cx + 18 + sw(c, 'Roboto-Regular', 10.5) + 12, base + 5, 6, fill=MANL))
                it.append(text(cx + 24, base, c, 'Roboto-Regular', 10.5, INK))
            base += 17.6
        base += 6
    assert base < t1 - 20, base
    it.append(text(70, t1 - 16, '«Casi cualquier combinación es posible en la práctica clínica, sobre todo en los episodios mixtos no especificados» (P206, nota de la tabla 2).',
                   'Roboto-Regular', 9.8, GRAY))
    card_row(it, [
        dict(title='Lectura', pill='I', body=[
            'Un bipolo no es un continuo de gravedad: un síntoma y su opuesto pueden coexistir, que es lo que define la mixticidad (pp. 26–32). '
            'La agitación aparece en ambas columnas y la ansiedad en ambos polos: por sí solas no orientan la polaridad.']),
        dict(title='Alcance', pill='I', body=[
            'Tabla conceptual de una revisión selectiva (2008, DSM-IV-TR) con conflictos de interés declarados. Se usa como vocabulario para la '
            'matriz fenomenológica (pp. 16–18), no como instrumento.'])],
        692, [(50, 590), (601, 1141)], where='bipoles', bsize=11, lead=15.5)
    return it


# ------------------------------------------------------------------ III · umbral de la depresión mixta
def mixthreshold(n, part):
    it = new_page('Depresión mixta: el umbral cambia el diagnóstico', 'PARTE %s  ·  MIXTICIDAD · UMBRAL' % part,
                  'E · P213 (161 pacientes), P142 (199 pacientes) | I · el recuento de síntomas define el conjunto | relación con pp. 26, 27 y 31', n)
    subtitle(it, 'Con dos síntomas hipomaníacos casi la mitad de las depresiones unipolares serían «mixtas»; con tres, menos de una de cada diez.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 610, t1, 'Ravenna-San Diego: hipomanía dentro del episodio depresivo (P213)', accent=PURPLE)
    pairs(it, 66, t0 + 92, 64, [('≥ 2 síntomas hipomaníacos', 73.1, 42.1), ('≥ 3 síntomas hipomaníacos', 46.3, 7.8)],
          3.6, 190, MAN, DEP, lsize=11)
    key2(it, 256, t0 + 58, 'bipolar II', MAN, 'depresión unipolar', DEP)
    para(it, 66, t0 + 238, '161 pacientes ambulatorios sin psicofármacos ni sustancias, entrevistados con la SCID durante el episodio. Con ≥ 3 '
         'síntomas, sensibilidad 46,3 % y especificidad 92,1 % para bipolar II; con ≥ 2, alta sensibilidad y baja especificidad. Los más '
         'frecuentes: irritabilidad, distraibilidad y pensamiento acelerado; la irritabilidad tuvo el mejor equilibrio.', 520, size=11, lead=15.5)
    para(it, 66, t1 - 26, 'Limitaciones (autores): un solo entrevistador, diseño transversal y entrevistador no ciego al diagnóstico.', 520, size=9.8)
    panel(it, 626, t0, 1141, t1, 'Misma muestra, dos reglas de recuento (P142)', accent=BLUE)
    for k, (lab, v, col, s) in enumerate([('DSM-5 estricto (sin síntomas solapados)', 14.3, PURPLE, '31 de 199'),
                                          ('Permitiendo síntomas solapados', 61.8, OCHRE, '123 de 199')]):
        yb = t0 + 92 + 60 * k
        it.append(text(642, yb, lab, 'Roboto-Regular', 11, INK))
        it.append(rect_top(642, yb + 10, 642 + v * 6.2, yb + 26, 3, fill=col))
        it.append(text(642 + v * 6.2 + 8, yb + 22, '%s %%  ·  %s' % (num(v), s), 'Roboto-Medium', 10.5, INK))
    para(it, 642, t0 + 244, 'Depresión bipolar con rasgos mixtos en 199 participantes: el porcentaje se multiplica por cuatro cuando se aceptan la '
         'irritabilidad, la distraibilidad o la agitación, que el DSM-5 excluye por solaparse con la depresión.', 480, size=11, lead=15.5)
    para(it, 642, t1 - 40, 'La guía estima que en torno al 35 % de los episodios maníacos o depresivos del trastorno bipolar presentan rasgos mixtos '
         'DSM-5 (P142).', 480, size=9.8)
    card_row(it, [
        dict(title='Qué cambia con el umbral', pill='E · I', body=[
            'Los mismos pacientes forman conjuntos distintos según cuántos síntomas se exijan y si se admiten los solapados. Bajar el umbral '
            'gana sensibilidad para bipolar II a costa de clasificar como mixtas muchas depresiones unipolares (pp. 26–27).']),
        dict(title='Cifras discrepantes en un libro de referencia', pill='I · L02', body=[
            'L02 cita el mismo estudio con 71,8 % (cap. 1) y 78,1 % (cap. 2) frente a 41,5 %, y 46,6 % frente a 7,6 %. El atlas usa las '
            'cifras del resumen indexado (73,1 / 42,1 y 46,3 / 7,8 %).'])],
        484, [(50, 590), (601, 1141)], where='mixthr', bsize=11, lead=15.5)
    return it


# ------------------------------------------------------------------ IV · infradiagnóstico 1994–2000
def underdx(n, part):
    it = new_page('Infradiagnóstico: las cifras de 1994–2000 y su alcance', 'PARTE %s  ·  EVALUACIÓN · HISTORIA' % part,
                  'E · P202, P210, P18 | I · cifras de época, en parte de resúmenes de congreso | relación con pp. 4, 35, 37 y 38', n)
    subtitle(it, 'A finales del siglo XX el trastorno bipolar se estudiaba poco, se preguntaba mal por la manía y se diagnosticaba tarde.')
    t0, t1 = 128.0, 420.0
    panel(it, 50, t0, 590, t1, 'Personas en ensayos controlados, 1987–1998 (P202, fig. 1)', accent=GRAY)
    rows = [('Antipsicóticos atípicos · esquizofrenia', 12000, GRAY, '> 12.000'), ('ISRS · depresión unipolar', 4661, GRAY, '4.661'),
            ('Trastorno bipolar · total', 1149, NAVY, '1.149'), ('   prevención', 369, BLUE, '369'), ('   manía', 363, BLUE, '363'),
            ('   depresión · antidepresivos', 225, BLUE, '225'), ('   depresión · estabilizadores', 192, BLUE, '192')]
    for k, (lab, v, col, s) in enumerate(rows):
        yb = t0 + 58 + 28 * k
        it.append(text(66, yb + 4, lab, 'Roboto-Regular', 10.5, INK))
        it.append(rect_top(286, yb - 7, 286 + v * 0.022, yb + 5, 2, fill=col))
        it.append(text(286 + v * 0.022 + 6, yb + 4, s, 'Roboto-Medium', 10, INK))
    para(it, 66, t1 - 30, 'Ocho estudios bipolares: según los autores, un cuarto de las personas de los ensayos de ISRS y un doceavo de las de antipsicóticos en esquizofrenia.', 510, size=9.8)
    panel(it, 606, t0, 1141, t1, 'Cuánto tardaba el diagnóstico', accent=NAVY)
    items = [('40 %', '(19 de 48) de ingresados bipolares sin diagnóstico previo; todos habían recibido el de depresión unipolar (Ghaemi 1999, en P202)'),
             ('7,5 años', 'hasta el diagnóstico bipolar, frente a 0,9 en los ya diagnosticados (misma muestra)'),
             ('37 %', 'mal diagnosticados de unipolar tras el primer episodio maníaco o hipomaníaco, en 85 pacientes ambulatorios (P210)'),
             ('48 %', 'necesitaron tres o más profesionales antes del diagnóstico, unos 8 años después (Lish 1994, encuesta de asociados, en P202)')]
    base = t0 + 62
    for big, s in items:
        it.append(text(622, base + 4, big, 'Roboto-Bold', 17, NAVY))
        base = max(para(it, 716, base, s, 410, size=10.5, color=INK, lead=14) + 12, base + 34)
    t2, t3 = 432.0, 640.0
    panel(it, 50, t2, 590, t3, 'Por qué se escapaba la manía (P202)', accent=OCHRE)
    base = t2 + 56
    for big, s in [('κ 0,05', 'concordancia del diagnóstico de manía entre entrevista lega (ECA) y psiquiatra en Baltimore'),
                   ('47 % / 22 %', 'síntomas maníacos referidos por familiares frente a pacientes (Keitner 1996)'),
                   ('3 de 7', 'criterios maníacos cardinales recordados por la mitad de 20 clínicos, frente a 7 de 8 depresivos (Sprock 1988)')]:
        it.append(text(66, base + 4, big, 'Roboto-Bold', 15, OCHRE))
        base = max(para(it, 186, base, s, 390, size=10.5, color=INK, lead=14) + 14, base + 34)
    panel(it, 606, t2, 1141, t3, 'Orden de exclusión propuesto en 2000 (P202, fig. 3)', accent=PURPLE)
    bx = [(640, 'Depresión'), (775, '1 · secundaria'), (910, '2 · bipolar'), (1035, '3 · unipolar')]
    for k, (x, lab) in enumerate(bx):
        w = sw(lab, 'Roboto-Medium', 10.5) + 18
        it.append(rect_top(x, t2 + 70, x + w, t2 + 96, 8, fill=PURPLE if k else NAVY))
        it.append(text(x + 9, t2 + 87, lab, 'Roboto-Medium', 10.5, WHITE))
        if k < 3:
            arrow(it, x + w + 3, t2 + 83, bx[k + 1][0] - 3, t2 + 83, color=GRAY)
    para(it, 622, t2 + 124, 'Se descarta primero la causa médica o psiquiátrica clara, después la bipolaridad (cualquier hipomanía ≥ 4 días o manía ≥ 1 '
         'semana en la vida) y solo entonces se acepta la depresión unipolar, «diagnóstico de exclusión». Los autores exigían además el relato '
         'de un familiar: es una posición de 2000, anterior a STEP-BD.', 500, size=10.5, lead=14.5)
    card_row(it, [
        dict(title='«Más de la mitad acabará siendo bipolar»: qué dice la fuente', pill='E · P206 · P18', body=[
            'P206 lo atribuye a Angst 2005 (P18). En esa cohorte de ingresados de 1959–1963, la conversión fue de en torno al 1 % anual a bipolar I '
            'y al 0,5 % a bipolar II; «más de la mitad» se refiere a casos graves hospitalarios, no a la depresión en general (p. 37).']),
        dict(title='Cómo leer estas cifras hoy', pill='I', body=[
            'Varias proceden de resúmenes de congreso, muestras terciarias o encuestas de asociados motivados. Sostienen que el retraso existía; '
            'no permiten estimar su magnitud actual (pp. 35 y 38).'])],
        652, [(50, 590), (601, 1141)], where='underdx', bsize=11, lead=15.5)
    return it


# ------------------------------------------------------------------ V · continuo de polaridad (Bartoli)
def polarity5(n, part):
    it = new_page('Polaridad predominante: reglas y continuo de cinco fenotipos', 'PARTE %s  ·  CURSO · POLARIDAD II' % part,
                  'H · P203 (propuesta conceptual) | E · repartos citados en P203 y P204 | I · estimaciones poblacionales de los autores | relación con pp. 56 y 97', n)
    subtitle(it, 'Si se cuenta la proporción de episodios de cada polo a lo largo de la vida, unipolares y bipolares caben en un mismo eje.')
    t0, t1 = 128.0, 520.0
    panel(it, 50, t0, 610, t1, 'Cinco fenotipos según la regla de 2/3 (P203, figs. 1 y 3)', accent=PURPLE)
    cols = [('Depresión\nunipolar', 100, '≈ 4,5 %'), ('Predominio\ndepresivo', 75, '≈ 0,6 %'), ('Indeterminada\n(nuclear)', 50, '≈ 1,2 %'),
            ('Predominio\nmaníaco', 25, '≈ 0,6 %'), ('Manía\nunipolar', 0, '≈ 0,1 %')]
    bt, bb = t0 + 64, t0 + 254
    x0, w, gap = 120, 76, 20
    for v in (33.3, 66.7):
        y = bb - (bb - bt) * v / 100
        it.append(line_top(x0 - 8, y, x0 + 5 * (w + gap) - gap + 8, y, stroke=GRAY, lw=0.8, dash=([3, 3], 0)))
        it.append(text(x0 - 46, y + 4, num(v) + ' %', 'Roboto-Regular', 9.2, GRAY))
    for k, (lab, dep, pop) in enumerate(cols):
        xa = x0 + k * (w + gap)
        hd = (bb - bt) * dep / 100
        if dep < 100:
            it.append(rect_top(xa, bt, xa + w, bb - hd, 3, fill=MAN))
        if dep > 0:
            it.append(rect_top(xa, bb - hd, xa + w, bb, 3, fill=DEP))
        for m, ln in enumerate(lab.split('\n')):
            ctext(it, xa + w / 2, bb + 18 + 13 * m, ln, 'Roboto-Regular', 10, INK)
        it.append(rect_top(xa + 6, bb + 48, xa + w - 6, bb + 68, 8, fill=PILLFILL))
        ctext(it, xa + w / 2, bb + 62, pop, 'Roboto-Medium', 10, TEAL)
    it.append(line_top(x0 + w + gap / 2, bt - 10, x0 + w + gap / 2, bt - 4, stroke=GRAY, lw=1))
    ctext(it, x0 + 2.5 * (w + gap) - gap / 2, bt - 14, 'curso bipolar', 'Roboto-Medium', 10, GRAY)
    it.append(line_top(x0 + w + gap / 2, bt - 4, x0 + 4 * (w + gap) - gap / 2, bt - 4, stroke=GRAY, lw=1))
    key2(it, 72, t1 - 44, 'episodios depresivos en la vida', DEP, 'episodios maníacos o hipomaníacos', MAN)
    para(it, 72, t1 - 20, 'Píldoras: prevalencia en población general estimada por los autores a partir de otras fuentes (P203, fig. 3); no es un estudio epidemiológico.', 520, size=9.6)
    panel(it, 626, t0, 1141, t1, 'Repartos publicados: predominio maníaco y depresivo', accent=BLUE)
    pairs(it, 642, t0 + 74, 34, [('Metaanálisis · 28 estudios', 30.0, 28.5), ('Vieta 2009 · n = 788', 12, 34),
                                 ('India BiD-CoIN · n = 773', 50, 20), ('NIMHANS · bipolar I', 79, 13), ('Cavaleri 2025 · n = 128 (P204)', 49.2, 28.9)],
          3.4, 196, MAN, DEP, lsize=10.5)
    it.append(text(642, t0 + 74 + 34 * 5 + 4, 'Europa (regla de Barcelona): maníaco 9–14 %; depresivo 35–50 %', 'Roboto-Regular', 10.5, INK))
    key2(it, 642, t0 + 288, 'maníaco (%)', MAN, 'depresivo (%)', DEP)
    para(it, 642, t0 + 318, 'Cifras citadas en P203 (India: «casi el 50 %» y «≈ 20 %»). El reparto depende del ámbito: muestras hospitalarias y de '
         'bipolar I inclinan hacia la manía; las europeas, hacia la depresión.', 480, size=10.2, lead=14)
    card_row(it, [
        dict(title='Dos reglas de definición', pill='F', body=[
            'Barcelona (2/3): predominio si al menos dos tercios de los episodios son de un polo; si no, indeterminada. Harvard: cociente '
            'maníaco/depresivo > 1 o < 1; deja menos indeterminados, pero más cambios de categoría. Ninguna cuenta los episodios mixtos.']),
        dict(title='Índice de polaridad según otra fuente', pill='E · P203', body=[
            'Citando un metaanálisis de 2022: global 1,38; litio 2,29; antipsicóticos de segunda generación 1,57; anticonvulsivos 0,38. Los '
            'valores difieren de los de la p. 97 según la fuente.']),
        dict(title='Lo que es propuesta', pill='H · I', body=[
            'El continuo de cinco fenotipos y el mapa de fármacos por predominio son posición de los autores, no recomendación. Proponen '
            'un cuarto fenotipo «mixto», aún sin definición operativa.'])],
        534, [(50, 410), (421, 781), (792, 1141)], where='pol5', bsize=10.8, lead=15)
    return it


# ------------------------------------------------------------------ V · primer episodio y polaridad (Cavaleri)
def firstep(n, part):
    it = new_page('El primer episodio anticipa la polaridad predominante', 'PARTE %s  ·  CURSO · POLARIDAD III' % part,
                  'E · P204 (128 ingresados, Milán, 2020–2024) | H · marcador precoz | I · retrospectivo, sin validación externa | relación con pp. 56 y 64', n)
    subtitle(it, 'En una muestra hospitalaria, nueve de cada diez pacientes con predominio de un polo habían empezado por ese mismo polo.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 590, t1, 'Del primer episodio a la polaridad predominante (P204, tabla 1)', accent=PURPLE)
    src = [('Inicio maníaco', 67, MAN, t0 + 125), ('Inicio depresivo', 40, DEP, t0 + 255)]
    dst = [('Predominio maníaco', MAN, t0 + 80), ('Indeterminada', GRAY, t0 + 180), ('Predominio depresivo', DEP, t0 + 280)]
    flows = [(0, 0, 50), (0, 1, 15), (0, 2, 2), (1, 0, 3), (1, 1, 9), (1, 2, 28)]
    for s_, d, v in flows:
        ys, yd = src[s_][3], dst[d][2]
        yd2 = yd - 6 if s_ == 0 else yd + 6
        it.append(path([('m', 208, Y(ys)), ('c', 290, Y(ys), 320, Y(yd2), 400, Y(yd2))], stroke=src[s_][2], lw=max(1.2, v * 0.4)))
    for d, (lab, col, y) in enumerate(dst):
        it.append(rect_top(400, y - 18, 574, y + 18, 8, fill=col))
        ctext(it, 487, y - 1, lab, 'Roboto-Medium', 11, WHITE)
        vm = [f[2] for f in flows if f[0] == 0 and f[1] == d][0]
        vd = [f[2] for f in flows if f[0] == 1 and f[1] == d][0]
        ctext(it, 487, y + 13, '%d desde inicio maníaco · %d depresivo' % (vm, vd), 'Roboto-Regular', 9.2, WHITE)
    for lab, v, col, y in src:
        it.append(rect_top(66, y - 18, 208, y + 18, 8, fill=col))
        ctext(it, 137, y - 1, lab, 'Roboto-Medium', 11, WHITE)
        ctext(it, 137, y + 13, 'n = %d' % v, 'Roboto-Regular', 10, WHITE)
    para(it, 66, t1 - 26, '107 pacientes con polaridad del primer episodio conocida. Barcelona: predominio = al menos el doble de episodios de un polo.', 510, size=9.6)
    panel(it, 606, t0, 1141, t1, 'Análisis de rutas (P204, fig. 1)', accent=NAVY)
    boxes = {'edad': (622, t0 + 70, 'Edad de inicio'), 'man': (792, t0 + 70, 'Inicio maníaco'), 'cann': (622, t0 + 230, 'Trastorno por cannabis'),
             'ndep': (792, t0 + 230, 'Nº de episodios depresivos'), 'mpp': (1010, t0 + 70, 'Predominio maníaco'),
             'dpp': (1010, t0 + 170, 'Predominio depresivo')}
    for k, (x, y, lab) in boxes.items():
        w = sw(lab, 'Roboto-Medium', 10) + 16
        it.append(rect_top(x, y - 14, x + w, y + 10, 7, fill=SOFT, stroke=LINE, lw=0.8))
        it.append(text(x + 8, y + 2, lab, 'Roboto-Medium', 10, INK))
        boxes[k] = (x, y, lab, w)
    def link(a, b_, val, col, dy=0):
        xa, ya, _, wa = boxes[a]
        xb, yb, _, wb = boxes[b_]
        x1 = xa + wa + 3 if xb > xa + wa else xa + wa / 2
        y1 = ya - 2 if xb > xa + wa else ya + 12
        x2 = xb - 3 if xb > xa + wa else xb + wb / 2
        y2 = yb - 2 if xb > xa + wa else yb - 16
        arrow(it, x1, y1, x2, y2, color=col, lw=1.4)
        ctext(it, (x1 + x2) / 2, (y1 + y2) / 2 - 6 + dy, val, 'Roboto-Bold', 10, col)
    link('edad', 'man', '−1,39 *', GRAY)
    link('man', 'mpp', '3,46 ***', MAN)
    link('man', 'dpp', '−3,71 ***', DEP, dy=-4)
    link('man', 'ndep', '−1,36 ***', DEP)
    link('cann', 'ndep', '−0,57 *', GRAY)
    para(it, 622, t0 + 280, 'Coeficientes con * p < 0,05 y *** p < 0,001. El efecto del inicio sobre el predominio es directo: el número de episodios '
         'apenas media (de episodios maníacos a predominio maníaco, 0,14 *; de depresivos a predominio depresivo, no significativo). La edad actúa antes, a través del primer episodio.', 505, size=10.2, lead=14)
    t2, t3 = 484.0, 680.0
    panel(it, 50, t2, 590, t3, 'Rasgos asociados, predominio maníaco frente a depresivo (%)', accent=BLUE)
    pairs(it, 66, t2 + 66, 30, [('Bipolar I', 90.5, 48.6), ('Intentos de suicidio', 14.3, 40.5), ('Antidepresivo al alta', 3.2, 59.5),
                                ('Trastorno por cannabis', 41.9, 16.2)], 3.0, 170, MAN, DEP, lsize=10.5)
    it.append(text(66, t3 - 12, 'Edad de inicio media: 26,5 frente a 34,2 años.', 'Roboto-Regular', 9.8, GRAY))
    note(it, 606, t2, 1141, 'I · Límites que impone el diseño', [
        'Muestra de ingresados con predominio maníaco (49,2 %) y bipolar I (78,1 %). Retrospectivo: los episodios mixtos no se pudieron '
        'clasificar. 36 de 169 pacientes se excluyeron por polaridad indeterminable. No se informan índices de ajuste del modelo. Los β '
        'son log-odds con intervalos amplios: en un curso corto el primer episodio pesa mucho en el recuento.'], t1=t3, where='firstep')
    return it


# ------------------------------------------------------------------ VII · antidepresivos y ciclación rápida
def adcycling(n, part):
    it = new_page('Antidepresivos y ciclación rápida: de la sospecha a la medida', 'PARTE %s  ·  MODULADORES · CICLACIÓN' % part,
                  'E · P207, P210, P202, L02 (Kukopulos, ACID) | I · muestras terciarias y diseños no controlados | relación con pp. 50, 67 y 128', n)
    subtitle(it, 'La asociación entre antidepresivos y ciclación rápida se encoge cuanto más estricta es la prueba de causalidad.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 590, t1, '51 cicladores rápidos del NIMH (P207; desglose en L02)', accent=RED)
    rows = [('tomaban antidepresivo al iniciar la ciclación', 73, 'P207'), ('continuación asociada al antidepresivo', 51, 'P207'),
            ('tras sustitución ciega', 33, 'L02 · 17 de 51'), ('tras retirada y reintroducción repetidas', 19.6, 'L02 · 10 de 51')]
    for k, (lab, v, src) in enumerate(rows):
        yb = t0 + 70 + 56 * k
        it.append(text(66, yb, lab, 'Roboto-Regular', 11, INK))
        it.append(rect_top(66, yb + 9, 66 + v * 5.6, yb + 27, 3, fill=RED if k < 2 else OCHRE))
        it.append(text(66 + v * 5.6 + 8, yb + 23, '%s %%  ·  %s' % (num(v), src), 'Roboto-Medium', 10.2, INK))
    para(it, 66, t1 - 48, 'Bipolares el 100 % y mujeres el 92 %; derivados por refractarios. El 37 % alcanzó una remisión casi completa, sobre todo con litio o IMAO (P207).', 510, size=10, lead=13.5)
    panel(it, 606, t0, 1141, t1, 'Más episodios, ¿más enfermedad?', accent=OCHRE)
    base = t0 + 62
    for big, s in [('0,8 a 6,5', 'episodios al año en 80 de 109 cicladores cuya ciclación empezó con el tratamiento antidepresivo (Kukopulos 1983, en L02)'),
                   ('23 %', 'curso de ciclación rápida nuevo o empeorado atribuible a antidepresivos en una muestra no seleccionada de 85 pacientes (P210)'),
                   ('3,9 a 9,8', 'episodios al año con antidepresivo, mientras el tiempo enfermo bajó del 60 al 45 % (submuestras pequeñas; en L02)'),
                   ('26–35 %', 'de casos de ciclación rápida atribuidos con probabilidad a antidepresivos en tres series de los años noventa (P202)')]:
        it.append(text(622, base + 4, big, 'Roboto-Bold', 16, OCHRE))
        base = max(para(it, 742, base, s, 384, size=10.5, color=INK, lead=14) + 14, base + 34)
    card_row(it, [
        dict(title='ACID: disforia irritable crónica asociada a antidepresivos', pill='H · L02', body=[
            'Descrita tras años de antidepresivo en bipolar I y II: disforia, insomnio de mitad de la noche e irritabilidad, con deterioro '
            'sociolaboral y mejoría a los 6–8 meses de retirarlo. Constructo propuesto por un grupo, sin validación independiente.']),
        dict(title='Lectura del atlas', pill='I', body=[
            'Las cifras proceden de centros de referencia, diseños abiertos o retrospectivos y series anteriores a los grandes ensayos. Muestran '
            'que la asociación es real en algunos pacientes, no su frecuencia ni su causalidad. Los metaanálisis y registros recientes están en la p. 67.'])],
        484, [(50, 590), (601, 1141)], where='adcyc', bsize=11, lead=15.5)
    return it


# ------------------------------------------------------------------ VII · viraje: ensayos frente a observación
def switchrates(n, part):
    it = new_page('Viraje con antidepresivos: lo que miden ensayos y observación', 'PARTE %s  ·  MODULADORES · VIRAJE' % part,
                  'E · P212, P211, P39, P206, L02 | I · definiciones y seguimientos distintos | relación con pp. 60 y 67', n)
    subtitle(it, 'La tasa de viraje depende del diseño: en ensayos breves apenas difiere del placebo; en la observación clínica es mucho mayor.')
    t0, t1 = 128.0, 580.0
    panel(it, 50, t0, 1141, t1, 'Viraje a manía o hipomanía según la fuente (%)', accent=RED)
    x0, x1 = 420.0, 1050.0
    def X(v):
        return x0 + (x1 - x0) * v / 60.0
    for t in (0, 10, 20, 30, 40, 50, 60):
        it.append(line_top(X(t), t0 + 52, X(t), t1 - 52, stroke=LINE, lw=0.6))
        ctext(it, X(t), t1 - 38, str(t), 'Roboto-Regular', 9.5, GRAY)
    rows = [('ENSAYOS ALEATORIZADOS', None),
            ('Antidepresivo · metaanálisis (P212)', (3.8, 3.8, RED)), ('Placebo · metaanálisis (P212)', (4.7, 4.7, GRAY)),
            ('Tricíclicos · comparaciones (P212)', (10, 10, RED)), ('Otros antidepresivos · comparaciones (P212)', (3.2, 3.2, RED)),
            ('ADICIÓN A UN ANTIMANÍACO', None),
            ('Venlafaxina · cifra preliminar (L02)', (15.1, 15.1, OCHRE)), ('Sertralina · cifra preliminar (L02)', (6.7, 6.7, OCHRE)),
            ('Bupropión · cifra preliminar (L02)', (5.4, 5.4, OCHRE)), ('Antidepresivo + antimaníaco · revisión (P206)', (14, 14, OCHRE)),
            ('OBSERVACIÓN Y SÍNTESIS AMPLIAS', None),
            ('Sin antimaníaco · revisión (P206)', (25, 25, PURPLE)), ('ISRS · estudios observacionales (L02)', (20, 25, PURPLE)),
            ('Tricíclicos · estudios observacionales (L02)', (30, 60, PURPLE)), ('Manía con frente a sin antidepresivo (P39, p. 67)', (12.5, 7.5, NAVY))]
    base = t0 + 60
    for lab, v in rows:
        if v is None:
            it.append(text(66, base + 4, lab, 'Roboto-Bold', 9.8, GRAY))
            base += 22
            continue
        it.append(text(66, base + 4, lab, 'Roboto-Regular', 10.5, INK))
        a, z, col = v
        if lab.startswith('Manía con'):
            dot(it, X(a), base, 5.5, col)
            dot(it, X(z), base, 5.5, WHITE, stroke=col, lw=1.6)
            it.append(text(X(a) + 10, base + 4, '12,5 % frente a 7,5 %', 'Roboto-Medium', 9.8, INK))
        elif a == z:
            dot(it, X(a), base, 5.5, col)
            it.append(text(X(a) + 10, base + 4, num(a) + ' %', 'Roboto-Medium', 9.8, INK))
        else:
            it.append(rect_top(X(a), base - 5, X(z), base + 5, 5, fill=col))
            it.append(text(X(z) + 8, base + 4, '%s–%s %%' % (num(a), num(z)), 'Roboto-Medium', 9.8, INK))
        base += 22
    it.append(text(66, t1 - 18, 'Las cifras preliminares de L02 proceden de un ensayo de 174 adultos aún inédito entonces (P211): respuesta 49–53 %, remisión 34–41 %, '
                   'más viraje con venlafaxina.', 'Roboto-Regular', 9.6, GRAY))
    card_row(it, [
        dict(title='Por qué difieren', pill='I', body=[
            'Los ensayos son breves, excluyen ciclación rápida y estados mixtos, y casi todos combinan el antidepresivo con un antimaníaco. '
            'La observación sigue más tiempo, mezcla definiciones de viraje y recluta casos refractarios.']),
        dict(title='Lo que sí coincide', pill='E', body=[
            'Los tricíclicos viran más que el resto de antidepresivos (P212) y que los ISRS (P39); la venlafaxina, más que bupropión o '
            'sertralina en el único ensayo que los comparó (P211).']),
        dict(title='Fuera del alcance', pill='I', body=[
            'No se deduce una pauta: la decisión clínica se apoya en guías y en la historia de cada paciente (pp. 87 y 90). L02 estima que '
            'detectar diferencias pequeñas exigiría miles de pacientes.'])],
        594, [(50, 410), (421, 781), (792, 1141)], where='switch', bsize=10.8, lead=15)
    return it


# ------------------------------------------------------------------ IX · eje microbiota-intestino-cerebro
def gutbrain(n, part):
    it = new_page('Eje microbiota-intestino-cerebro en la depresión bipolar', 'PARTE %s  ·  BIOLOGÍA · MICROBIOTA' % part,
                  'E · P205 (109 pacientes y 40 controles, transversal) | H · rutas neuroactivas | I · asociación, no causalidad | relación con pp. 84–86', n)
    subtitle(it, 'Especies intestinales, metabolitos neuroactivos del suero y conectividad cerebral cambian juntos en pacientes deprimidos sin medicación.')
    t0, t1 = 128.0, 520.0
    panel(it, 50, t0, 1141, t1, 'Tres capas y sus acoplamientos (P205, figs. 4 y 6)', accent=TEAL)
    cols = [(66, 'INTESTINO · especies', TEAL,
             [('↓', 'Akkermansia muciniphila'), ('↓', 'Citrobacter freundii, C. werkmanii'), ('↓', 'Enterobacter cloacae, E. kobei'),
              ('↓', 'Yersinia frederiksenii, Y. aleksiciae'), ('↓', 'Phascolarctobacterium, Flavobacterium'),
              ('↑', 'Streptococcaceae, Fusobacteriaceae'), ('↑', 'Actinomycetaceae')]),
            (430, 'SUERO · metabolitos neuroactivos', OCHRE,
             [('↓', 'Ácido fólico (B9), riboflavina (B2)'), ('↓', 'Ácido pantoténico (B5)'), ('↑', 'Piridoxina (B6)'),
              ('↓', 'Ácido kinurénico y kinurenina'), ('↓', 'GABA'), ('·', 'Derivados de ácidos grasos de cadena corta')]),
            (794, 'CEREBRO · conectividad en reposo', PURPLE,
             [('↓', 'Sistema límbico: hipocampo y amígdala'), ('↓', 'Temporal medio (red por defecto)'), ('↓', 'Temporal inferior, frontal inferior'),
              ('↑', 'Tálamo y estriado (subcortical)'), ('↑', 'Auditiva y temporal superior'), ('↑', 'Sensoriomotora')])]
    for x, head, col, rows in cols:
        it.append(rect_top(x, t0 + 50, x + 330, t0 + 76, 8, fill=col))
        it.append(text(x + 12, t0 + 68, head, 'Roboto-Bold', 10.5, WHITE))
        base = t0 + 102
        for arr, s in rows:
            ac = DEP if arr == '↓' else (MAN if arr == '↑' else GRAY)
            it.append(text(x + 10, base, arr, 'DejaVuSans-Bold', 11, ac))
            it.append(text(x + 28, base, s, 'Roboto-Regular', 10.8, INK))
            base += 22
    for xa, xb, s, col in [(398, 428, 'RV 0,265 · p < 0,05', TEAL), (762, 792, 'RV 0,395 · p = 0,039', OCHRE)]:
        arrow(it, xa, t0 + 63, xb, t0 + 63, color=INK, lw=1.4)
    ctext(it, 413, t0 + 284, 'microbiota–metabolitos', 'Roboto-Regular', 9.6, GRAY)
    ctext(it, 413, t0 + 298, 'RV 0,265 · p < 0,05', 'Roboto-Bold', 10, TEAL)
    ctext(it, 777, t0 + 284, 'suero–conectividad (n = 61)', 'Roboto-Regular', 9.6, GRAY)
    ctext(it, 777, t0 + 298, 'RV 0,395 · p = 0,039', 'Roboto-Bold', 10, OCHRE)
    it.append(path([('m', 230, Y(t0 + 320)), ('c', 420, Y(t0 + 362), 780, Y(t0 + 362), 960, Y(t0 + 320))], stroke=GRAY, lw=1.2, dash=([4, 3], 0)))
    ctext(it, 595, t0 + 362, 'intestino–conectividad (n = 81): RV 0,368 · p = 0,073 (no significativo)', 'Roboto-Medium', 10, GRAY)
    it.append(text(66, t1 - 14, 'Flechas: cambio en pacientes frente a controles. RV: coeficiente de coinercia (el texto del artículo lo llama r de Pearson).',
                   'Roboto-Regular', 9.6, GRAY))
    t2, t3 = 534.0, 775.0
    panel(it, 50, t2, 590, t3, 'Magnitudes y muestras', accent=NAVY)
    base = t2 + 56
    for big, s in [('109 / 40', 'pacientes con depresión bipolar sin medicación ≥ 3 meses / controles; suero 80/38, RMf 44/37'),
                   ('73,54 %', 'de 12.127 rasgos séricos alterados; 138 de 265 metabolitos anotados'),
                   ('600', 'especies diferentes: 136 aumentadas y 464 reducidas en los pacientes'),
                   ('AUC 0,81', 'clasificador por especies frente a controles sanos, solo validación interna')]:
        it.append(text(66, base + 4, big, 'Roboto-Bold', 14.5, NAVY))
        base = max(para(it, 170, base, s, 405, size=10.5, color=INK, lead=14) + 12, base + 34)
    note(it, 606, t2, 1141, 'I · Por qué no es un biomarcador', [
        'Diseño transversal de una sola región; sin grupo de depresión unipolar, así que no distingue bipolaridad de depresión. Más del 90 % '
        'de los metabolitos no se identificó; se excluyeron fumadores, consumo e ideación suicida. Hay discrepancias entre texto y figuras. '
        'Los autores advierten de que no puede establecerse causalidad.'], t1=t3, where='gut')
    return it


# ------------------------------------------------------------------ X · intervenciones psicosociales
PSY = [('Psicoeducación', (1, 2), None), ('Terapia cognitivo-conductual', (2, 2), (2, 2)), ('Terapia centrada en la familia', (2, 2), (2, 2)),
       ('Terapia interpersonal y de ritmos sociales', (3, 2), (3, 2)), ('Apoyo entre pares', (3, 2), None),
       ('Remediación cognitiva y funcional', None, None), ('Terapia dialéctico-conductual', None, None),
       ('Intervenciones con familia o cuidadores', None, None), ('Terapia cognitiva basada en mindfulness', None, None),
       ('Intervenciones en línea', None, None)]
LCOL = {1: TEAL, 2: BLUE, 3: OCHRE}


def psychosocial(n, part):
    it = new_page('Intervenciones psicosociales: línea y nivel de evidencia', 'PARTE %s  ·  TRATAMIENTO · PSICOSOCIAL' % part,
                  'F · P91 (tabla 10 y texto) | E · ensayos citados por la guía | I · adyuvantes, no sustitutos | relación con pp. 87 y 128', n)
    subtitle(it, 'La guía canadiense gradúa las psicoterapias como adyuvantes; ninguna tiene evidencia específica en la manía aguda.')
    t0, t1 = 128.0, 512.0
    panel(it, 50, t0, 680, t1, 'Recomendación por fase (P91, tabla 10)', accent=TEAL)
    it.append(text(390, t0 + 56, 'Mantenimiento', 'Roboto-Bold', 10.5, NAVY))
    it.append(text(536, t0 + 56, 'Depresión aguda', 'Roboto-Bold', 10.5, NAVY))
    base = t0 + 84
    for lab, m, d in PSY:
        it.append(text(66, base, lab, 'Roboto-Regular', 10.8, INK))
        for x, v in ((390, m), (536, d)):
            if v is None:
                it.append(text(x, base, 'evidencia insuficiente', 'Roboto-Regular', 9.6, GRAY))
            else:
                chip(it, x, base, '%d.ª línea · nivel %d' % v, LCOL[v[0]], size=9.4)
        it.append(line_top(66, base + 9, 664, base + 9, stroke=LINE, lw=0.5))
        base += 28
    it.append(text(66, t1 - 16, 'Niveles 1–4 de P91: 1 = metaanálisis con IC estrecho o ECA replicados; 4 = no controlado u opinión de expertos.', 'Roboto-Regular', 9.6, GRAY))
    panel(it, 696, t0, 1141, t1, 'Cuánto duran los programas evaluados', accent=BLUE)
    rows = [('Psicoeducación grupal (Barcelona)', 21, '21 sesiones · 6 meses'), ('Life Goals, fase I', 6, '6 semanales'),
            ('Terapia cognitivo-conductual', 20, '≈ 20 sesiones · 6 meses'), ('Terapia centrada en la familia', 21, '21 sesiones · 9 meses'),
            ('Ritmos sociales e interpersonal', 24, '24 sesiones · 9 meses'), ('Apoyo entre pares', 21, '21 encuentros semanales')]
    for k, (lab, v, s) in enumerate(rows):
        yb = t0 + 70 + 52 * k
        it.append(text(712, yb, lab, 'Roboto-Regular', 10.8, INK))
        it.append(rect_top(712, yb + 8, 712 + v * 9, yb + 22, 3, fill=BLUE))
        it.append(text(712 + v * 9 + 8, yb + 19, s, 'Roboto-Medium', 9.8, INK))
    card_row(it, [
        dict(title='Lo que añade la guía', pill='E · P91', body=[
            'Las intervenciones adyuvantes reducen las recurrencias en torno a un 15 %. La terapia familiar redujo la recurrencia depresiva, '
            'no la maníaca. La TCC de mantenimiento se reserva a quienes tienen menos episodios y formas menos graves.']),
        dict(title='Incoherencias de la propia fuente', pill='I', body=[
            'La psicoeducación es nivel 2 en la tabla y nivel 1 en el texto; la terapia de ritmos sociales en depresión, nivel 2 en la tabla '
            'y 3 en el texto. El atlas reproduce la tabla.']),
        dict(title='Otra lectura', pill='I · P206', body=[
            'Una revisión de 2008 sostiene que estas terapias solo funcionan en muestras seleccionadas de curso más benigno. Es una '
            'opinión de autor, sin datos propios.'])],
        526, [(50, 410), (421, 781), (792, 1141)], where='psy', bsize=10.8, lead=15)
    return it


# ------------------------------------------------------------------ X · reconciliar datos discrepantes
REC = [('Litio · depresión bipolar I', '1.ª línea · nivel 2', TEAL,
        'El único ensayo grande controlado con placebo fue negativo, con litemia media de 0,61 mEq/L. Con litemias ≥ 0,8 fue tan eficaz como litio más paroxetina; los cruzados pequeños fueron positivos.'),
       ('Lamotrigina · depresión bipolar I', '1.ª línea · nivel 2', TEAL,
        'Cuatro ensayos negativos en el objetivo primario. Un metaanálisis de respuesta fue positivo. Ensayos de 8 semanas, 6 de ellas de titulación, y dosis final baja; añadida a litio superó al placebo.'),
       ('Valproato · mantenimiento bipolar I', '1.ª línea · nivel 1', TEAL,
        'El único ensayo grande no separó del placebo, pero el litio tampoco: ensayo «fallido, no negativo». Un subgrupo enriquecido y dos metaanálisis fueron positivos.'),
       ('Litio · depresión bipolar II', '2.ª línea · nivel 2', BLUE,
        'El único ensayo moderno de grupos paralelos fue negativo (litemia < 0,61); los cruzados de los sesenta y setenta, con 0,8–1,3, dieron respuesta del 65 %.'),
       ('Lamotrigina · depresión bipolar II', '2.ª línea · nivel 2', BLUE,
        'Dos ensayos en monoterapia negativos y un metaanálisis sin superioridad en bipolar II; un ensayo simple ciego de 98 pacientes la igualó al litio; previene recaídas depresivas.'),
       ('Quetiapina · depresión juvenil', '3.ª línea', OCHRE,
        'Dos ensayos negativos con respuesta al placebo del 67 % y del 55 %: la guía los considera fallidos, no negativos, y no la retira.')]


def reconcile(n, part):
    it = new_page('Cuando los ensayos discrepan: cómo razona una guía', 'PARTE %s  ·  TRATAMIENTO · EVIDENCIA' % part,
                  'F · P91 (figs. 2, 4, 5, 7 y 8, «Reconciling conflicting data») | I · juicio del panel sobre datos | relación con pp. 88, 90 y 115', n)
    subtitle(it, 'La línea de un fármaco no es un recuento de ensayos positivos: el panel pondera litemias, duración, titulación y ensayos fallidos.')
    t0 = 128.0
    xs = [(50, 410), (421, 781), (792, 1141)]
    for row in range(2):
        specs = []
        for k in range(3):
            lab, line, col, body = REC[row * 3 + k]
            specs.append(dict(title=lab, pill=line, accent=col, body=[body]))
        t0 = card_row(it, specs, t0, xs, where='rec', bsize=11, lead=15.5) + 12
    card_row(it, [
        dict(title='Fallido frente a negativo', pill='F · P91', body=[
            'Un ensayo es fallido cuando tampoco separa el comparador activo o el placebo responde de forma extraordinaria; negativo, cuando un '
            'diseño sensible no encuentra efecto. «No recomendado» exige evidencia negativa de nivel 1, o de nivel 2 más opinión experta.']),
        dict(title='Qué pesa además de la eficacia', pill='F · P91', body=[
            'La jerarquía integra eficacia en todas las fases, seguridad y tolerabilidad agudas y de mantenimiento, y riesgo de viraje. Lo de '
            'arriba se prueba primero salvo razones del paciente (fig. 1).']),
        dict(title='Lectura del atlas', pill='I', body=[
            'Estas justificaciones combinan datos y opinión experta. Se muestran para leer las líneas de la p. 90 con sus razones, no '
            'para sustituir la decisión individual.'])],
        t0, xs, where='rec2', bsize=11, lead=15.5)
    return it


# ------------------------------------------------------------------ X · jerarquía CANMAT 2018
DEPH = [('1.ª', None), ('Quetiapina', (1, 1, 1, 1, 1, '+', '++', '++', '++', '–')), ('Lurasidona + Li/VPA', (1, 3, 3, 4, None, '+', '++', '++', '++', '–')),
        ('Litio', (2, 1, 1, 1, 1, '+', '+', '++', '++', '–')), ('Lamotrigina', (2, 1, 1, 2, -1, '++', '–', '–', '–', '–')),
        ('Lurasidona', (2, 4, 4, 4, None, '–', '+', '–', '+', '–')), ('Lamotrigina (adición)', (2, 4, 4, 4, -4, '++', '+', '++', '++', '–')),
        ('2.ª', None), ('Valproato', (2, 1, 2, 3, 1, '–', '+', '++', '+', '–')), ('ISRS/bupropión (adición)', (1, None, '?', None, None, '–', '+', '–', '+', '+')),
        ('TEC', (4, 4, 4, 4, 3, '+', '++', '+', '++', '–')), ('Cariprazina', (1, None, None, None, 1, '–', '+', '–', '–', '–')),
        ('Olanzapina-fluoxetina', (2, None, None, None, None, '+', '++', '+++', '+', '+'))]
MANTH = [('1.ª', None), ('Litio', (1, 1, 1, 2, 1, '+', '+', '++', '++')), ('Quetiapina', (1, 1, 1, 1, 1, '+', '++', '++', '++')),
         ('Valproato', (1, 2, 3, 2, 1, '–', '+', '++', '+')), ('Lamotrigina', (1, 1, 2, 1, -1, '++', '–', '–', '–')),
         ('Asenapina', (2, 2, 2, None, 1, '–', '+', '–', '+')), ('Quetiapina + Li/VPA', (1, 1, 1, 4, 1, '+', '++', '+++', '++')),
         ('Aripiprazol + Li/VPA', (2, None, 2, 4, 2, '+', '+', '++', '++')), ('Aripiprazol', (2, None, 2, -1, 1, '–', '+', '–', '+')),
         ('Aripiprazol mensual', (2, None, 2, None, None, '–', '+', '–', '+')),
         ('2.ª', None), ('Olanzapina', (1, 1, 1, 1, 1, '+', '++', '+++', '++')), ('Risperidona inyectable', (1, None, 1, None, None, '–', '+', '+', '++')),
         ('Risperidona iny. (adición)', (2, '?', 2, None, None, '+', '++', '+++', '++')), ('Carbamazepina', (2, 2, 2, 3, 1, '++', '++', '+', '++')),
         ('Paliperidona (> 6 mg)', (2, None, 2, None, 1, '–', '+', '+', '++')), ('Lurasidona + Li/VPA', (3, 3, 4, 2, None, '+', '++', '++', '++')),
         ('Ziprasidona + Li/VPA', (2, None, 2, -3, -2, '++', '++', '++', '+'))]


def matrix(it, x0, t0, rows, heads, label_w=150, pitch=21.0, colw=34.0, nev=5):
    for k, h in enumerate(heads):
        cx = x0 + label_w + colw * k + colw / 2
        for m, ln in enumerate(h.split('\n')):
            ctext(it, cx, t0 + 12 * m, ln, 'Roboto-Medium', 8.6, GRAY)
    xs = x0 + label_w + colw * nev - 2
    it.append(line_top(xs, t0 - 10, xs, t0 + 26 + pitch * len(rows), stroke=LINE, lw=0.8))
    base = t0 + 40
    for lab, vals in rows:
        if vals is None:
            it.append(text(x0, base + 3, lab + ' línea', 'Roboto-Bold', 9.8, TEAL if lab == '1.ª' else BLUE))
            it.append(line_top(x0 + 60, base, x0 + label_w + colw * len(heads), base, stroke=LINE, lw=0.6))
            base += pitch
            continue
        it.append(text(x0, base + 3.5, lab, 'Roboto-Regular', 10, INK))
        for k, v in enumerate(vals):
            cx = x0 + label_w + colw * k + colw / 2
            if k < nev:
                ev(it, cx, base, v)
            else:
                imp(it, cx, base, v)
        base += pitch
    return base


def hierarchy(n, part):
    it = new_page('Jerarquía CANMAT/ISBD 2018: depresión bipolar I y mantenimiento', 'PARTE %s  ·  GUÍAS · JERARQUÍA' % part,
                  'F · P91 (tablas 14 y 17, iconos leídos de la imagen a 400 ppp) | I · orden, no algoritmo | relación con pp. 90, 95 y 96', n)
    subtitle(it, 'La guía ordena las opciones de cada línea según su eficacia en todas las fases, su seguridad, su tolerabilidad y el riesgo de viraje.')
    t0, t1 = 128.0, 618.0
    panel(it, 50, t0, 595, t1, 'Depresión bipolar I aguda (tabla 14)', accent=DEP)
    heads = ['Dep.\naguda', 'Mant.\nglobal', 'Mant.\ndepr.', 'Mant.\nmanía', 'Manía\naguda', 'Seg.\naguda', 'Tol.\naguda', 'Seg.\nmant.', 'Tol.\nmant.', 'Viraje']
    matrix(it, 66, t0 + 54, DEPH, heads, label_w=158, colw=36.5, nev=5)
    panel(it, 606, t0, 1141, t1, 'Mantenimiento del bipolar I (tabla 17)', accent=TEAL)
    heads2 = ['Mant.\nglobal', 'Mant.\ndepr.', 'Mant.\nmanía', 'Dep.\naguda', 'Manía\naguda', 'Seg.\naguda', 'Tol.\naguda', 'Seg.\nmant.', 'Tol.\nmant.']
    matrix(it, 622, t0 + 54, MANTH, heads2, label_w=164, colw=38.5, nev=5)
    yl = t1 - 44
    x = 66
    for v, lab in ((1, 'nivel 1'), (2, 'nivel 2'), (3, 'nivel 3'), (4, 'nivel 4'), (-1, 'negativa')):
        ev(it, x + 6, yl - 4, v)
        it.append(text(x + 16, yl, lab, 'Roboto-Regular', 9.6, INK))
        x += 30 + sw(lab, 'Roboto-Regular', 9.6)
    it.append(line_top(x + 2, yl - 4, x + 10, yl - 4, stroke=GRAY, lw=1.2))
    it.append(text(x + 16, yl, 'sin datos', 'Roboto-Regular', 9.6, INK))
    it.append(text(66, yl + 20, 'Seguridad, tolerabilidad y viraje: impacto en la elección, de – (escaso) a +++ (importante).', 'Roboto-Regular', 9.6, INK))
    card_row(it, [
        dict(title='Cómo se construye el orden', pill='F · P91', body=[
            'Entre opciones de eficacia aguda similar sube la que también previene o se tolera mejor. Se prueba primero lo más alto, salvo '
            'preferencia, respuesta previa o rasgos clínicos que favorezcan otra opción.']),
        dict(title='Lo que cambió en 2023', pill='E · P201', body=[
            'Una actualización de autores (no una edición oficial) sube la cariprazina a primera línea en depresión bipolar I y añade la '
            'lumateperona en segunda línea, en bipolar I y II; los autores declaran vínculos con ambos fabricantes.']),
        dict(title='Discrepancias de la fuente', pill='I', body=[
            'Lamotrigina en depresión aguda es nivel 2 en la tabla 14 y 1 en la 17; lurasidona + Li/VPA, 1 y 2. Las cajas de 2023 contradicen su texto en '
            'el orden de la depresión. El atlas copia cada tabla tal cual.'])],
        630, [(50, 410), (421, 781), (792, 1141)], where='hier', bsize=10.6, lead=14.6)
    return it


# ------------------------------------------------------------------ X · primera línea según población
POP = [('Adulto · bipolar I', 'litio, quetiapina, valproato, asenapina, aripiprazol, paliperidona, risperidona, cariprazina; combinaciones con Li/VPA',
        'quetiapina, lurasidona + Li/VPA, litio, lamotrigina, lurasidona, lamotrigina añadida; cariprazina desde 2023',
        'litio, quetiapina, valproato, lamotrigina, asenapina, quetiapina + Li/VPA, aripiprazol (solo o con Li/VPA)', 'P91 · P201'),
       ('Adulto · bipolar II', 'hipomanía: sin primera línea; solo ensayos de nivel 4', 'quetiapina (única)', 'quetiapina, litio, lamotrigina', 'P91'),
       ('Rasgos mixtos (2021)', 'manía con rasgos mixtos: ninguna; episodio mixto DSM-IV: aripiprazol, asenapina', 'depresión con rasgos mixtos: ninguna',
        'tras episodio mixto DSM-IV: quetiapina, sola o con Li/VPA', 'P142'),
       ('Infancia y adolescencia', 'litio, risperidona, aripiprazol, asenapina, quetiapina', 'lurasidona (única)',
        'aripiprazol, litio, valproato; lamotrigina añadida desde los 13 años', 'P91'),
       ('Mayores de 60 años', 'litio, valproato', 'quetiapina, lurasidona (datos pos hoc); la guía admite probar antes litio o lamotrigina (nivel 4)',
        'litio, lamotrigina, valproato (con datos geriátricos)', 'P91')]


def populations(n, part):
    it = new_page('Primera línea según la población: lo que cambia y lo que no', 'PARTE %s  ·  GUÍAS · POBLACIONES' % part,
                  'F · P91, P142, P201 | I · resumen literal de listas; el orden dentro de cada celda es el de la guía | relación con pp. 33, 76, 78 y 90', n)
    subtitle(it, 'Una misma guía da listas distintas según el subtipo, la presencia de rasgos mixtos y la edad; trasladarlas entre grupos es un error frecuente.')
    t0, t1 = 128.0, 556.0
    panel(it, 50, t0, 1141, t1, 'Primera línea por población y fase (CANMAT/ISBD 2018, presentaciones mixtas 2021 y actualización 2023)', accent=NAVY)
    xc = [66, 236, 536, 836]
    for x, h in zip(xc[1:], ['Manía', 'Depresión', 'Mantenimiento']):
        it.append(text(x, t0 + 58, h, 'Roboto-Bold', 11, NAVY))
    base = t0 + 84
    for lab, a, d, m, src in POP:
        la = [wrap(s, 'Roboto-Regular', 10.5, 280) for s in (a, d, m)]
        h = max(len(x) for x in la)
        it.append(text(66, base, lab, 'Roboto-Medium', 11, INK))
        chip(it, 66, base + 20, src, PILLFILL, size=9, fg=TEAL)
        for x, lines in zip(xc[1:], la):
            for k, ln in enumerate(lines):
                it.append(text(x, base + 14 * k, ln, 'Roboto-Regular', 10.5, INK))
        rowh = max(14 * h, 34) + 18
        it.append(line_top(66, base + rowh - 12, 1126, base + rowh - 12, stroke=LINE, lw=0.6))
        base += rowh
    assert base < t1, base
    it.append(text(66, t1 - 16, 'Li/VPA: litio o valproato. Valproato y carbamazepina, con precaución en mujeres en edad fértil (P91).', 'Roboto-Regular', 9.6, GRAY))
    card_row(it, [
        dict(title='Lo que no se traslada', pill='I', body=[
            'La lurasidona, de primera línea en depresión bipolar I, no figura en bipolar II; litio y lamotrigina bajan a segunda. En depresión con '
            'rasgos mixtos ningún fármaco alcanza la primera línea (p. 33).']),
        dict(title='2023: cambios y novedades', pill='E · P201', body=[
            'Solo cambia la depresión aguda (cariprazina, de 2.ª a 1.ª; lumateperona, nueva en 2.ª). Dos metaanálisis apoyan la combinación en manía y el '
            'mantenimiento combinado hasta 12 meses, sin cambiar las cajas.']),
        dict(title='Límites del resumen', pill='I', body=[
            'Las celdas omiten segundas líneas, niveles y matices de cada fármaco; la p. 90 da las líneas por fase. Ninguna lista sustituye la '
            'historia del paciente ni la ficha técnica.'])],
        568, [(50, 410), (421, 781), (792, 1141)], where='pop', bsize=10.8, lead=15)
    return it


# ------------------------------------------------------------------ XII · seguridad y viraje por fármaco
SAFE = [('Litio', '+', '++', '+', '++', '–', '–'), ('Carbamazepina', '++', '++', '+', '++', '–', '–'), ('Valproato', '–', '++', '+', '+', '–', '–'),
        ('Gabapentina', '–', '–', '+', '+', '–', '–'), ('Oxcarbazepina', '+', '+', '+', '+', '–', '–'), ('Lamotrigina', '++', '–', '–', '–', '–', '–'),
        ('Aripiprazol', '–', '–', '+', '+', '–', '–'), ('Asenapina', '–', '–', '+', '+', '–', '–'), ('Cariprazina', '–', '–', '+', '–', '–', '–'),
        ('Clozapina', '++', '+++', '++', '+++', '–', '–'), ('Lurasidona', '–', '–', '+', '+', '–', '–'), ('Olanzapina', '+', '+++', '++', '++', '–', '–'),
        ('Paliperidona', '–', '+', '+', '++', '–', '–'), ('Quetiapina', '+', '++', '++', '++', '–', '–'),
        ('Risperidona', '–', '+', '+', '++', '–', '–'), ('Ziprasidona', '++', '++', '++', '+', '–', '–'), ('Haloperidol', '+', '+++', '++', '++', '–', '++'),
        ('Loxapina', '+', '+', '+', '+', '–', 'nk'), ('Agomelatina (adición)', '+', '–', '–', '–', '+', '–'), ('Bupropión (adición)', '+', '–', '+', '–', '+', '–'),
        ('Ketamina i.v. (adición)', '++', 'nk', '++', 'nk', 'nk', 'nk'), ('IMAO (adición)', '++', '++', '+', '++', '++', '–'),
        ('IRSN (adición)', '–', '+', '+', '–', '++', '–'), ('ISRS (adición)', '–', '–', '+', '+', '+', '–'), ('Tricíclicos (adición)', '++', '++', '++', '++', '+++', '–'),
        ('Anfetaminas', '–', '++', '+', '–', '+++', '–'), ('Modafinilo', '–', '–', '–', '–', '++', 'nk'), ('Pramipexol', '–', '+', '–', '–', '++', 'nk')]
SC = {'–': 0, '+': 1, '++': 2, '+++': 3}


def safetygrid(n, part):
    it = new_page('Seguridad, tolerabilidad y viraje por fármaco', 'PARTE %s  ·  FARMACOLOGÍA · VIRAJE' % part,
                  'F · P91 (tabla 24 y sección 8.3) | I · impacto en la elección, no frecuencia de efectos | relación con pp. 106–109', n)
    subtitle(it, 'El riesgo de viraje se concentra en antidepresivos y estimulantes; la carga de seguridad, en clozapina, olanzapina y haloperidol.')
    t0, t1 = 128.0, 590.0
    panel(it, 50, t0, 1141, t1, 'Impacto en la elección del tratamiento (P91, tabla 24)', accent=RED)
    heads = ['Seguridad\naguda', 'Seguridad\nmant.', 'Tolerab.\naguda', 'Tolerab.\nmant.', 'Viraje a\nmanía', 'Viraje a\ndepresión']
    teal = [(0.92, 0.95, 0.94), (0.70, 0.84, 0.81), (0.40, 0.66, 0.62), (0.16, 0.45, 0.42)]
    red = [(0.97, 0.93, 0.92), (0.93, 0.74, 0.70), (0.84, 0.48, 0.42), (0.66, 0.22, 0.18)]
    for half in range(2):
        x0 = 66 + half * 540
        rows = SAFE[half * 14:(half + 1) * 14]
        for k, h in enumerate(heads):
            cx = x0 + 168 + 56 * k + 26
            for m, ln in enumerate(h.split('\n')):
                ctext(it, cx, t0 + 54 + 11 * m, ln, 'Roboto-Medium', 8.8, GRAY)
        for r, row in enumerate(rows):
            yb = t0 + 92 + 24.5 * r
            it.append(text(x0, yb + 4, row[0], 'Roboto-Regular', 10.5, INK))
            for k, v in enumerate(row[1:]):
                xa = x0 + 168 + 56 * k
                if v == 'nk':
                    it.append(rect_top(xa, yb - 9, xa + 52, yb + 9, 3, fill=SOFT))
                    ctext(it, xa + 26, yb + 4, 'nc', 'Roboto-Regular', 9.4, GRAY)
                    continue
                pal = red if k >= 4 else teal
                it.append(rect_top(xa, yb - 9, xa + 52, yb + 9, 3, fill=pal[SC[v]]))
                ctext(it, xa + 26, yb + 4, v, 'Roboto-Bold' if SC[v] >= 2 else 'Roboto-Medium', 10, WHITE if SC[v] >= 2 else INK)
    it.append(text(66, t1 - 16, '– escaso · + menor · ++ moderado · +++ importante · nc: no conocido. Antidepresivos en monoterapia: no recomendados en bipolar I.',
                   'Roboto-Regular', 9.6, GRAY))
    card_row(it, [
        dict(title='Piel y riñón', pill='E · P91', body=[
            'Lamotrigina: erupción no grave en torno al 10 %, grave en 0,3–1 % y en torno al 0,02 % con titulación lenta. Litio: poliuria hasta '
            'en el 70 % del uso crónico y diabetes insípida nefrogénica en el 20–40 %.']),
        dict(title='Sedación y peso', pill='E · P91', body=[
            'Sedación en el 30–50 % con antipsicóticos atípicos frente al 8–13 % con placebo. El aumento de peso explica hasta el 60 % del '
            'abandono relacionado con el tratamiento; clozapina y olanzapina encabezan el riesgo metabólico.']),
        dict(title='Edad y corazón', pill='E · P91', body=[
            'El 37 % de los mayores de 70 años tiene un filtrado glomerular < 60. Casi el 60 % de los mayores en mantenimiento con litio '
            'presenta alteraciones del ECG. Monitorización detallada en la p. 106.'])],
        602, [(50, 410), (421, 781), (792, 1141)], where='safe', bsize=10.8, lead=15)
    return it


# ------------------------------------------------------------------ XIV · suicidio: fase, momento y letalidad
def suicidephase(n, part):
    it = new_page('Suicidio en el trastorno bipolar: fase, momento y letalidad', 'PARTE %s  ·  SUICIDIO · III' % part,
                  'E · P208, P209, P91, P142, P206 | G · cronología esquemática | I · ningún dato permite predecir el caso individual | relación con pp. 125–127', n)
    subtitle(it, 'El suicidio bipolar se concentra en la fase depresiva o mixta, alrededor del ingreso y del alta, y con fármacos de alta letalidad a mano.')
    t0, t1 = 128.0, 400.0
    panel(it, 50, t0, 590, t1, '31 suicidios con bipolar I en Finlandia, un año (P208)', accent=RED)
    x = 66.0
    for v, col in ((79, DEP), (11, PURPLE), (11, MAN)):
        w = 508.0 * v / 101
        it.append(rect_top(x, t0 + 54, x + w - 2, t0 + 80, 3, fill=col))
        ctext(it, x + w / 2, t0 + 72, '%d %%' % v, 'Roboto-Medium', 10.5, WHITE)
        x += w
    x = 66
    for lab, col in (('episodio depresivo', DEP), ('estado mixto', PURPLE), ('durante o justo tras remitir una manía psicótica', MAN)):
        it.append(rect_top(x, t0 + 92, x + 11, t0 + 103, 2, fill=col))
        it.append(text(x + 16, t0 + 102, lab, 'Roboto-Regular', 10, INK))
        x += 30 + sw(lab, 'Roboto-Regular', 10)
    base = t0 + 150
    for big, s in [('74 %', 'en atención psiquiátrica al morir; el 39 % había comunicado su intención en los tres meses previos'),
                   ('11 %', 'de los deprimidos con dosis adecuadas de antidepresivo; ninguno con TEC; litio prescrito al 32 %')]:
        it.append(text(66, base + 4, big, 'Roboto-Bold', 16, RED))
        base = max(para(it, 140, base, s, 435, size=10.5, color=INK, lead=14) + 14, base + 34)
    para(it, 66, t1 - 18, 'Autopsia psicológica de todos los suicidios del país (1.397). Porcentajes redondeados del resumen.', 510, size=9.6)
    panel(it, 606, t0, 1141, t1, 'Dosis letales presentes en 34 muertes por autointoxicación (P91)', accent=OCHRE)
    rows = [('Antipsicóticos', 32), ('Opioides', 29), ('Benzodiacepinas', 27), ('Carbamazepina', 21), ('Difenhidramina', 15), ('Litio', 3)]
    for k, (lab, v) in enumerate(rows):
        yb = t0 + 66 + 30 * k
        it.append(text(622, yb + 4, lab, 'Roboto-Regular', 10.8, INK))
        it.append(rect_top(760, yb - 7, 760 + v * 9, yb + 6, 2, fill=OCHRE if lab != 'Litio' else TEAL))
        it.append(text(760 + v * 9 + 6, yb + 4, '%d %%' % v, 'Roboto-Medium', 10, INK))
    para(it, 622, t1 - 32, 'Serie canadiense citada por la guía; categorías no excluyentes. Un fármaco de letalidad reconocida, el litio, apareció en dosis letal con menos frecuencia.', 505, size=9.6, lead=13)
    t2, t3 = 412.0, 640.0
    panel(it, 50, t2, 700, t3, 'Alrededor del ingreso (P209, P91)', accent=NAVY)
    xa, xb = 90.0, 680.0
    yb = t2 + 150
    it.append(line_top(xa, yb, xb, yb, stroke=GRAY, lw=1.2))
    for x, lab in ((140, 'ingreso'), (420, 'alta'), (600, '6 semanas')):
        it.append(line_top(x, yb - 4, x, yb + 4, stroke=INK, lw=1.2))
        ctext(it, x, yb + 18, lab, 'Roboto-Medium', 10, INK)
    pts = [(xa, 0), (130, 2), (142, 70), (160, 20), (300, 12), (405, 14), (422, 64), (445, 30), (600, 12), (xb, 6)]
    it.append(path([('m', pts[0][0], Y(yb - pts[0][1]))] + [('l', x, Y(yb - h)) for x, h in pts[1:]], stroke=RED, lw=2.0))
    it.append(rect_top(140, t2 + 44, 420, t2 + 66, 6, fill=SOFT))
    ctext(it, 280, t2 + 59, '14 % de los suicidios durante el ingreso (P91)', 'Roboto-Medium', 9.8, INK)
    it.append(rect_top(420, t2 + 44, 600, t2 + 66, 6, fill=MANL))
    ctext(it, 510, t2 + 59, '26 % en las 6 semanas tras el alta', 'Roboto-Medium', 9.8, INK)
    para(it, 66, yb + 40, 'Dinamarca 1973–1993: 53.466 primeros ingresos por trastorno afectivo, 3.141 suicidios (6 %); riesgo máximo justo tras el '
         'ingreso y justo tras el alta (P209). Curva esquemática, sin escala (G).', 620, size=10.2, lead=14)
    panel(it, 716, t2, 1141, t3, 'Magnitudes de referencia', accent=PURPLE)
    base = t2 + 56
    for big, s in [('6–7 %', 'de los pacientes identificados muere por suicidio (P91)'), ('> 70 %', 'de muertes e intentos, en fase depresiva (P91)'),
                   ('× 65', 'probabilidad de intento asociada a rasgos mixtos (P142)'), ('3 : 1', 'intentos por muerte, frente a 30 : 1 en población general (P206)')]:
        it.append(text(732, base + 4, big, 'Roboto-Bold', 15, PURPLE))
        base = max(para(it, 808, base, s, 318, size=10.4, color=INK, lead=13.5) + 13, base + 34)
    note(it, 50, 652, 1141, 'I · Qué hace y qué no hace esta lámina', [
        'Señala cuándo y con qué medios se concentra el riesgo para orientar la vigilancia, no para estratificar: las escalas de riesgo no son lo '
        'bastante precisas para predecir el suicidio individual (P91). Los factores asociados y el plan de seguridad están en las pp. 125 y 127.'],
        where='suic')
    return it


# ------------------------------------------------------------------ inserciones (página v3.11 tras la que va cada lámina)
INSERT = [(11, ladder), (22, bipoles), (31, mixthreshold), (38, underdx), (56, polarity5), (56, firstep),
          (67, adcycling), (67, switchrates), (85, gutbrain), (87, psychosocial), (88, reconcile), (90, hierarchy), (90, populations),
          (107, safetygrid), (125, suicidephase)]
