"""Atlas v3.16: dos láminas nuevas sobre la v3.15.1, del capítulo 4 («Course and Outcome») de Goodwin y Jamison (L13, 2007).

Fuente: Goodwin FK, Jamison KR, *Manic-Depressive Illness*, 2.ª ed., Oxford University Press, 2007 (L13). Las cifras son las que
recoge el libro de estudios originales (1979–2005); se citan con el año del estudio y la página impresa del libro («pág.»).
Las remisiones «p. N» usan la numeración de la v3.11 y se recalculan al construir. Clave F/E/I/H/G. No prescriptivo."""
import pages45 as P45
from pages43 import tag_ok, bars, X2, X3  # noqa: F401
from pages41 import panel, num, ctext, card_row, subtitle, chip, para, GREEN, DEP, MAN, DEPL, MANL, SOFT  # noqa: F401
from layout31 import new_page, text, rect_top, line_top, sw, wrap
from layout31 import PURPLE, OCHRE, WHITE, NAVY, INK, GRAY, LINE, TEAL, BLUE, RED
from pages38 import split_bar


# ================================================================== V · edad de inicio
def ageonset(n, part):
    it = new_page('Edad de inicio: de 28 a 22 años de media, con tres modas', 'PARTE %s  ·  CURSO · EDAD DE INICIO' % part,
                  tag_ok('E · L13 (2007; 37 estudios desde 1907) | E · opinión de expertos, 2007 | I · el descenso mezcla cohorte y definición | relación con pp. 55 y 56'), n)
    subtitle(it, 'Los estudios posteriores a 1990 sitúan el inicio seis años antes que los anteriores; la causa no está resuelta.')
    t0, t1 = 128.0, 470.0
    panel(it, 50, t0, 700, t1, 'Edad media de inicio por estudio (años) · tabla 4–1, L13 pág. 122–123', accent=BLUE)
    bars(it, 68, t0 + 62, [
        ('Kupfer 2002 · 2.308 (registro Stanley)', 19.8, TEAL),
        ('Fogarty 1994 · 22 (hogares, manía)', 20.3, TEAL),
        ('Judd 2002, 2003 · 232 (NIMH, CDS)', 22.2, TEAL),
        ('Suppes 2001 · 261 (Stanley Network)', 22.9, TEAL),
        ('Bellivier 2001 · 211 (solo TB I)', 25.9, TEAL),
        ('Stephens y McHugh 1991 · 235 (1913–1940)', 26.7, OCHRE),
        ('Johnson 2000 · 190 (cuestionario)', 31.4, OCHRE),
    ], 35, 626, 330, pitch=36, h=18, suffix='')
    para(it, 68, t1 - 30, 'Barras turquesa: muestras reclutadas después de 1990; ocre: Stephens y McHugh (notas clínicas de 1913–1940) y Johnson (cuestionario retrospectivo, rango 14–78).', 620, size=9.6)
    panel(it, 712, t0, 1141, t1, 'Medias ponderadas del libro (pág. 123)', accent=PURPLE)
    it.append(text(736, t0 + 88, '22,2', 'Roboto-Bold', 38, TEAL))
    it.append(text(824, t0 + 80, 'años · 15 estudios desde 1990 (N = 4.494)', 'Roboto-Medium', 10.6, INK))
    it.append(text(736, t0 + 168, '28,1', 'Roboto-Bold', 38, OCHRE))
    it.append(text(824, t0 + 160, 'años · 22 estudios anteriores (N = 4.210)', 'Roboto-Medium', 10.6, INK))
    it.append(text(736, t0 + 248, '25,1', 'Roboto-Bold', 38, GRAY))
    it.append(text(824, t0 + 240, 'años · todos los estudios desde 1907 (N = 8.704)', 'Roboto-Medium', 10.6, INK))
    para(it, 736, t0 + 290, 'Los propios autores advierten que las medias se inflan con pocos inicios tardíos; las medianas, cuando se dan, rondan los 20 años (pág. 121).', 380, size=10.6, lead=14.6)
    card_row(it, [
        dict(title='Tres modas', pill='E · L13', body=[
            'Bellivier (2001; 211 TB I) ajustó un modelo mixto con tres grupos de inicio, medias de 16,9, 26,9 y 46,2 años. Se replicó en 368 pacientes '
            '(Bellivier 2003), y los hermanos tendían a caer en el mismo grupo (p = 0,0001). En siete estudios agrupados (2.968 pacientes), el pico '
            'está en 15–19 años, seguido de 20–24 y 10–14 (pág. 124).']),
        dict(title='Qué acompaña al inicio precoz', pill='E · L13', body=[
            'Ciclación rápida, ansiedad comorbida, conducta suicida, psicosis y resistencia al tratamiento (pág. 125). Carlson (2002; 123 pacientes) halló '
            'peor evolución con inicio antes de los 19 años. En cambio, la edad de inicio no distinguió manía mixta de pura ni TB I de TB II (Benazzi 1999).']),
        dict(title='Por qué hay que leerlo con cautela', pill='I', body=[
            'La edad de los primeros síntomas, la del primer episodio con criterios y la del primer contacto clínico son tres cosas distintas; el libro '
            'recomienda el primer episodio con criterios CIE-10 o DSM-IV (pág. 121). Además, el texto (pág. 121) y la tabla 4–1 (pág. 123) describen de forma '
            'no coincidente la cohorte de Kupfer 2002: aquí se sigue el texto (cohorte de 1900–1939, 3,5 años mayor al inicio).'])],
        488, X3, where='ageonset', bsize=11.4, lead=16.2)
    return it


# ================================================================== V · resultado a largo plazo
def longoutcome(n, part):
    it = new_page('Resultado a largo plazo: pocas remisiones completas', 'PARTE %s  ·  CURSO · RESULTADO' % part,
                  tag_ok('E · L13 (2007; cohortes de 1979 a 2005) | E · opinión de expertos, 2007 | I · cohortes no comparables entre sí | relación con pp. 61 y 62'), n)
    subtitle(it, 'En las cohortes prospectivas posteriores a 1990, la recuperación completa es la excepción y la sintomática precede a la funcional.')
    t0, t1 = 128.0, 450.0
    panel(it, 50, t0, 1141, t1, 'Cohortes prospectivas, agrupadas por centro de reclutamiento · tabla 4–5, L13 pág. 142', accent=BLUE)
    cols = [('Cohorte (primer autor, año)', 68), ('N', 330), ('Seguimiento', 392), ('Hallazgo que recoge el libro', 520)]
    rows = [
        ['Chicago (Harrow 1990; Goldberg 1995)', '139', 'hasta 4 años', 'Subgrupo bipolar: 41 % buen resultado global, 22 % mal resultado.'],
        ['McLean-Harvard I (Tohen 1990)', '75', 'hasta 4 años', 'Multiepisodio: 28 % mal resultado funcional; 28 % sin episodios.'],
        ['UCLA (Gitlin 1995)', '82', 'hasta 5 años', 'Solo el 17 % «constantemente eutímico».'],
        ['Cincinnati I (Keck 1998)', '134', 'hasta 1 año', 'Recuperación sindrómica 48 %, sintomática 28 %, funcional 24 %.'],
        ['McLean-Harvard II (Tohen 2000, 2003)', '173', 'hasta 4 años', 'Primer episodio: 98 % sindrómica, 72 % sintomática, 43 % funcional.'],
        ['Stanley Foundation Network (Post 2001)', '648', 'hasta 1 año', '33 % sustancialmente bien; 63 % con ciclación rápida; deprimidos el 33 % del tiempo, maníacos el 11 %.'],
        ['Zúrich (Angst y Preisig 1995)', '406', 'hasta 40 años', 'Solo el 16 % recuperado del todo; 16 % con evolución crónica.'],
    ]
    y = t0 + 52
    for ttl, x in cols:
        it.append(text(x, y, ttl, 'Roboto-Bold', 11, NAVY))
    it.append(line_top(68, y + 8, 1123, y + 8, stroke=LINE, lw=0.8))
    y += 27
    for r in rows:
        hmax = 1
        for k, cell in enumerate(r):
            xs = [c[1] for c in cols] + [None]
            w = (xs[k + 1] - xs[k] - 12) if xs[k + 1] else 1123 - xs[k]
            fnt = 'Roboto-Medium' if k == 0 else 'Roboto-Regular'
            lines = wrap(cell, fnt, 11.4, w)
            for j, ln in enumerate(lines):
                it.append(text(xs[k], y + j * 15.4, ln, fnt, 11.4, INK if k == 0 else GRAY))
            hmax = max(hmax, len(lines))
        y += hmax * 15.4 + 13
        it.append(line_top(68, y - 12, 1123, y - 12, stroke=LINE, lw=0.4))
    card_row(it, [
        dict(title='Cuánto tiempo enfermos', pill='E · L13', body=[
            'En la cohorte NIMH (CDS), 146 pacientes con TB I y hasta 20 años de seguimiento (media 12,8) estuvieron sintomáticos el 47 % del tiempo: '
            'el 32 % del total en depresión, el 9 % en manía o hipomanía y el 6 % en estados mixtos. La depresión subsindrómica fue casi tres veces más '
            'frecuente que la mayor (pág. 145, tras Judd 2002).']),
        dict(title='Mortalidad', pill='E · L13', body=[
            'La razón de mortalidad estandarizada media de los estudios recientes ronda 2,3, frente a cifras de hasta 6 en los antiguos, que no separaban '
            'bipolares de unipolares (pág. 146). En un estudio observacional, sin control estadístico de confusores, la razón de mortalidad por suicidio fue 6,4 en tratados '
            'y 29,2 en no tratados. Los autores atribuyen la normalización de la mortalidad con litio, en parte, a su efecto antisuicida.']),
        dict(title='Lectura y límites', pill='I', body=[
            'Los propios autores señalan sesgo de selección, efecto del tratamiento sobre el «curso natural» y publicaciones repetidas de un mismo '
            'conjunto de datos. Las cohortes representan pacientes distintos: McLean-Harvard II se parece a los casos kraepelinianos, la CDS a '
            'una enfermedad «moderna» con depresión y comorbilidad (pág. 143).'])],
        466, X3, where='longoutcome', bsize=11.2, lead=16.0)
    return it


NEW47 = [ageonset, longoutcome]
INSERT = sorted(P45.INSERT + [(55, ageonset), (62, longoutcome)], key=lambda t: t[0])
assert len(INSERT) == len(P45.INSERT) + len(NEW47)
