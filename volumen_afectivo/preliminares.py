"""Portada, guía, índice, índice en miniatura, lámina comparativa, fuentes y contraportada de las cartas vitales."""
import json
from motor import *
import motor as M
import fuentes_afectivo as F
from reportlab.pdfbase.pdfmetrics import stringWidth as SW

ANYO = '29 de diciembre de 2026'
MODO = 52


def fondo(g, acc=NAVY):
    g.c.setFillColor(BG); g.c.rect(0, 0, W, H, stroke=0, fill=1)
    g.rect(0, 0, W, 7, acc)


def pie(g, n):
    g.line(48, 812, 1143, 812, LINE, 0.6)
    g.text(48, 828, 'Fernando José Segovia Vera · Cartas vitales de curso', R, 9.4, GRAY)
    g.text(1143, 829, str(n), M_, 11, NAVY, 'r')


M_ = M.M


def tit(g, t, s):
    g.text(48, 52, t, M_, 26, INK)
    return g.par(48, 62, 1143, s, 13, 17, GRAY)


def mini(g, x0, t0, x1, t1, d, paso=None, eje=True):
    """Trayectoria en pequeño: eje, umbrales y semanas."""
    w = d['weeks']
    ups = [LEV[a[1]] for a in w if a[1] and a[0] in ('ele', 'elex', 'mix')] + [LEV['sub'] for a in w if a[0] == 'depx' and a[1]]
    dns = [a for a in w if a[1] and a[0] in ('dep', 'depx', 'mix')]
    h = t1 - t0
    fu = 0 if not ups else 1 if not dns else 0.45
    up, dn = h * fu, h * (1 - fu)
    e = t0 + up
    st = paso or (x1 - x0) / len(w)
    if len(w) * st > x1 - x0 + 0.5:
        w = w[:int(round((x1 - x0) / st))]
    fin = x0 + len(w) * st
    g.rect(x0, t0, fin, t1, (1, 1, 1))
    barras(g, x0, st, e, up, dn, w)
    if dn:
        g.line(x0, e + LEV['men'] * dn, fin, e + LEV['men'] * dn, DEPC, 0.5, [3, 2])
    if up:
        g.line(x0, e - LEV['sub'] * up, fin, e - LEV['sub'] * up, ELEC, 0.5, [3, 2])
    g.line(x0, e, fin, e, INK, 0.8)
    return e, fin


def emblema(g, L, oscuro=False):
    """Seis cursos apilados: la imagen de portada es la propia materia de la obra."""
    sel = ['Depresión recurrente', 'Doce años, semana a semana: el síntoma entre episodios', 'Diez años de distimia y doble depresión',
           'Ciclotimia sin fases mixtas', 'Bipolar II con fases mixtas', 'Bipolar I con fases mixtas']
    t = 128
    for n in sel:
        d = next(x for x in L if x['nombre'] == n)
        w = d['weeks']
        x0, x1 = 610, 1143
        st = (x1 - x0) / len(w)
        e = t + 36
        if oscuro:
            g.c.saveState()
        barras(g, x0, st, e, 34, 50, w)
        g.line(x0, e, x1, e, (1, 1, 1) if oscuro else INK, 0.8)
        t += 98


def portada(g, L):
    fondo(g)
    g.rect(48, 190, 53, 420, HexColor('#B5893F'))
    g.text(72, 236, 'Cartas vitales', M.LT, 50, TEAL)
    g.text(72, 292, 'de curso', B, 50, NAVY)
    g.par(72, 318, 560, 'Depresión unipolar, ciclotimia y trastorno bipolar, semana a semana', 18, 25, INK)
    g.par(72, 380, 540, 'Cincuenta y cinco cartas a partir del <i>Atlas clínico-geométrico del espectro afectivo</i> y de <i>El espectro '
          'depresivo mayor</i>'.replace('<i>', '').replace('</i>', ''), 13, 18.5, GRAY)
    emblema(g, L)
    g.line(72, 716, 540, 716, LINE, 0.8)
    g.text(72, 742, 'Fernando José Segovia Vera', M_, 17, NAVY)
    g.text(72, 762, ANYO, R, 11.5, GRAY)


def contraportada(g, L):
    g.c.setFillColor(NAVY); g.c.rect(0, 0, W, H, stroke=0, fill=1)
    emblema(g, L, True)
    cl = HexColor('#E9ECEF')
    g.rect(48, 190, 53, 420, HexColor('#B5893F'))
    g.text(72, 228, 'Cartas vitales de curso', M_, 32, (1, 1, 1))
    t = 252
    for s in ('Una carta vital dibuja el curso de un trastorno afectivo a lo largo del tiempo: hacia arriba la elevación, hacia abajo la depresión, y '
              'entre ambas los intervalos sin síntomas, que en la consulta se preguntan pocas veces.',
              'Estas cartas reúnen el curso de la depresión unipolar, la ciclotimia y el trastorno bipolar, con su tratamiento, y separan en cada '
              'una lo que procede de datos publicados y lo que es ilustración.'):
        t = g.par(72, t, 545, s, 14, 21, cl) + 12
    g.text(72, 742, 'Fernando José Segovia Vera', M_, 15, (1, 1, 1))
    g.text(72, 762, ANYO, R, 11, cl)


SIGLAS = [('AEMPS, EMA, FDA', 'agencias reguladoras de España, la Unión Europea y Estados Unidos'), ('BAP, CANMAT, ISBD, NICE', 'sociedades y organismos que publican las guías citadas'),
          ('DE, DME, g, TE', 'desviación estándar, diferencia de medias estandarizada, g de Hedges y tamaño del efecto'), ('ECA', 'ensayo controlado aleatorizado'),
          ('FAST', 'prueba breve de evaluación del funcionamiento'), ('HCL-32, MDQ', 'cuestionarios de cribado de hipomanía y de trastorno del ánimo'),
          ('HR, OR, RR, SHR', 'cociente de riesgos instantáneos, razón de probabilidades, riesgo relativo y cociente de subdistribución'), ('IC 95 %', 'intervalo de confianza del 95 %'),
          ('ISRS, IMAO', 'inhibidores de la recaptación de serotonina y de la monoaminooxidasa'), ('MADRS, YMRS', 'escalas de depresión de Montgomery-Åsberg y de manía de Young'),
          ('TB, TB I, TB II', 'trastorno bipolar, tipo I y tipo II'), ('TDM, TEC', 'trastorno depresivo mayor y terapia electroconvulsiva')]


def guia(g, n):
    fondo(g)
    tit(g, 'Cómo se lee una carta', 'Cada carta tiene una figura, dos series de datos y un comentario que distingue lo calibrado de lo ilustrativo.')
    def bloque(x0, x1, t, titulo, filas, z=14.4):
        g.rect(x0, t, x1, t + 2.2, NAVY)
        g.text(x0, t + 21, titulo, B, 14, NAVY)
        t += 32
        for a, b in filas:
            t = g.par(x0, t, x1, ('<font name="%s">%s.</font> ' % (B, esc(a)) if a else '') + esc(b), z, z * 1.34) + 7
        return t
    t = bloque(48, 396, 104, 'La figura', [
        ('Eje', 'La línea horizontal es la eutimia. Hacia arriba se dibuja la elevación (subsindrómica, hipomanía y manía) y hacia abajo la depresión (subsindrómica, menor y mayor). Las cartas sin elevación emplean toda la altura para la depresión.'),
        ('Barras', 'Cada barra es una semana, un mes o un día, según indica el título de la figura. Su altura es el nivel de gravedad, no la puntuación de una escala.'),
        ('Color', 'El azul señala la depresión, el terracota la elevación y el violeta los estados mixtos. El tono claro corresponde a los síntomas por debajo del umbral.'),
        ('Línea discontinua', 'Las líneas horizontales marcan los umbrales. El contorno discontinuo dibuja una trayectoria alternativa, que se nombra en la leyenda.'),
        ('Carriles', 'Debajo del curso, y en la misma escala de tiempo, se representan el tratamiento, la exposición, el sueño o el funcionamiento.'),
        ('Tiempo dibujado', 'La banda inferior suma las barras de la figura. Solo equivale a una proporción publicada cuando «Lo calibrado» lo dice.')])
    t = bloque(422, 770, 104, 'El texto', [
        ('Lo calibrado', 'Enumera las duraciones, las proporciones y las reglas tomadas de una fuente.'),
        ('Lo esquemático', 'Enumera lo que es ilustración: el orden, la forma y la duración de los episodios de un curso posible. Ninguna carta predice la evolución de un paciente concreto.'),
        ('Para la consulta', 'Recoge lo que las guías, los manuales y los estudios citados indican para la práctica, con su clave.'),
        ('Procedencia', 'En la esquina superior figura la lámina del atlas de la que procede cada carta. Las páginas citadas en el texto son las de ese mismo atlas. Las cartas 1 a 3 pertenecen al atlas bipolar, aunque describan cursos unipolares.')])
    bloque(422, 770, t + 16, 'Niveles de evidencia', [
        ('E1', 'guía de práctica clínica o ficha reguladora'), ('E2', 'metaanálisis o revisión sistemática'), ('E3', 'ensayo clínico'), ('E4', 'cohorte, estudio transversal o análisis post hoc'),
        ('E5', 'serie de casos o estudio abierto'), ('E6', 'opinión de experto o consenso'), ('E7', 'estudio preclínico')], 13.2)
    t = bloque(796, 1143, 104, 'Claves de las fuentes', [
        ('P, L y D', 'En el atlas bipolar, P es un artículo; L, un libro, y D, un dosier farmacológico del anexo. «D04 · E3» es la referencia E3 de ese dosier.'),
        ('U', 'En el atlas depresivo, U es un artículo.'),
        ('N', 'Fuente normativa: manuales diagnósticos, guías y fichas de medicamentos. Cada atlas tiene su propia numeración, de modo que N1 no es la misma fuente en los dos.'),
        ('Fichas', 'Las claves se resuelven al final, en dos listas separadas, una por atlas.')])
    bloque(796, 1143, t + 16, 'Siglas', SIGLAS, 12.2)
    pie(g, n)


def indice(g, n, L, pag):
    fondo(g)
    tit(g, 'Índice de cartas', 'Las cartas se agrupan por diagnóstico, etapa de la vida y tratamiento.')
    partes = []
    for d in L:
        if not partes or partes[-1][0] != d['parte']:
            partes.append((d['parte'], []))
        partes[-1][1].append(d)
    X = [(48, 578), (613, 1143)]
    total = sum(30 + 20.5 * len(p[1]) for p in partes)
    c, t = 0, 104
    for nom, ds in partes:
        if c == 0 and nom.startswith('Ciclotimia'):
            c, t = 1, 104
        x0, x1 = X[c]
        g.rect(x0, t, x1, t + 2, ds[0]['acc'])
        g.text(x0, t + 19, nom, B, 13, ds[0]['acc'])
        t += 26
        z, h = (13, 24) if c == 0 else (11.4, 15.4)
        for d in ds:
            g.text(x0 + 20, t + z, str(d['num']), M_, z, d['acc'], 'r')
            g.text(x0 + 30, t + z, d['nombre'], R, z, INK)
            assert SW(d['nombre'], R, z) < x1 - x0 - 60, d['nombre']
            g.text(x1, t + z, str(pag[d['num']]), M_, z, GRAY, 'r')
            g.c.linkRect('', 'carta%d' % d['num'], (x0, H - t - h, x1, H - t), relative=0, thickness=0)
            t += h
        t += 13
    g.text(48, 780, 'La comparación de siete cursos en una misma escala está en la p. %d; las fuentes, desde la p. %d.' % (pag['comp'], pag['fuentes']), R, 11.5, GRAY)
    pie(g, n)


def miniaturas(g, n, L, parte):
    fondo(g)
    tit(g, 'Índice en miniatura%s' % (' (continuación)' if parte else ''), 'La figura de cada carta en pequeño, cada una con su propia escala de tiempo.')
    for i, d in enumerate(L):
        f, c = divmod(i, 7)
        x0, t0 = 48 + c * 157.6, 96 + f * 177
        x1 = x0 + 149
        g.rect(x0 - 3, t0, x1 + 3, t0 + 98, (1, 1, 1), LINE, 0.6, 3)
        mini(g, x0 + 2, t0 + 6, x1 - 2, t0 + 92, d)
        if not any(a[1] for a in d['weeks']):
            g.par(x0 + 14, t0 + 36, x1 - 14, 'Ánimo eutímico durante toda la carta: lo que cambia es la litemia.', 9, 11.5, GRAY)
        g.text(x0, t0 + 114, 'Carta %d' % d['num'], B, 10, d['acc'])
        tb = g.par(x0, t0 + 117, x1 + 2, esc(d['nombre']), 10, 12.2)
        if tb > t0 + 174:
            AVISOS.append(('miniatura', d['nombre']))
        g.c.linkRect('', 'carta%d' % d['num'], (x0, H - t0 - 172, x1, H - t0), relative=0, thickness=0)
    pie(g, n)


COMP = [('Depresión recurrente', 'Depresión recurrente', None),
        ('Diez años de distimia y doble depresión', 'Distimia y doble depresión', None),
        ('Doce años, semana a semana: el síntoma entre episodios', 'Depresión mayor en seguimiento', ('U047', 41, 59, 0, 0, 'De cada 100 semanas: 17 con síntomas subumbrales, 27 con depresión menor o distimia y 15 con depresión mayor.')),
        ('Ciclotimia sin fases mixtas', 'Ciclotimia', None),
        ('Bipolar II con fases mixtas', 'Bipolar II', ('P01', 44.2, 51.9, 1.3, 2.5, 'De cada 100 semanas: 16,2 subsindrómicas, 26,9 con depresión menor o hipomanía y 12,7 con el nivel mayor.')),
        ('Bipolar I con fases mixtas', 'Bipolar I', ('P01', 53.5, 30.6, 9.8, 6.2, 'De cada 100 semanas: 14,0 subsindrómicas, 20,2 con depresión menor o hipomanía y 12,3 con el nivel mayor.')),
        ('Ciclación rápida', 'Ciclación rápida', None)]


def comparativa(g, n, L):
    fondo(g)
    tit(g, 'Un mismo tiempo, varios cursos', 'Siete cursos en la misma escala, una barra por semana. En los tres que tienen un registro semanal publicado se añade el reparto del tiempo.')
    x0, x1 = 200, 760
    paso = (x1 - x0) / 520.
    t = 118
    g.text(x0, 104, 'Trayectoria (misma escala temporal)', B, 11.5, NAVY)
    g.text(800, 104, 'Reparto publicado de las semanas', B, 11.5, NAVY)
    for nom, rot, rep in COMP:
        d = next(x for x in L if x['nombre'] == nom)
        hay = any(a[0] != 'dep' and a[1] for a in d['weeks'])
        h = 72
        g.text(188, t + 30, rot, B, 12.4 if SW(rot, B, 12.4) < 138 else 9.6, d['acc'], 'r')
        g.text(188, t + 45, 'carta %d' % d['num'], R, 10.4, GRAY, 'r')
        e, fin = mini(g, x0, t, x1, t + h, d, paso)
        if fin < x1 - 2:
            g.line(fin, e, x1, e, LINE, 0.6, [1, 3])
        g.c.linkRect('', 'carta%d' % d['num'], (48, H - t - h, x1, H - t), relative=0, thickness=0)
        if rep:
            k, *v, s = rep
            x = 800
            tot = sum(v)
            for q, (_, nm, co) in zip(v, POLOS):
                w = 343 * q / tot
                if w <= 0:
                    continue
                g.rect(x, t + 6, x + w, t + 34, co)
                lab = '%s %s %%' % (nm, dec(q))
                fg = INK if co == EUTC else (1, 1, 1)
                if SW(lab, M_, 10.6) < w - 8:
                    g.text(x + 5, t + 24, lab, M_, 10.6, fg)
                elif SW(dec(q), M_, 10) < w - 2:
                    g.text(x + w / 2, t + 24, dec(q), M_, 10, fg, 'c')
                x += w
            g.par(800, t + 38, 1143, esc(s + ' (%s)' % k), 10.8, 14, GRAY)
        else:
            g.text(800, t + 26, 'Sin reparto semanal publicado en las fuentes de la carta', R, 10.8, GRAY)
        t += h + 12.5
    for a in range(11):
        x = x0 + a * 52 * paso
        g.line(x, t - 7, x, t - 2, GRAY, 0.6)
        g.text(x, t + 9, '%d' % a if a else '0', R, 9.6, GRAY, 'c')
    g.text(x1 + 14, t + 9, 'años', R, 9.6, GRAY)
    y = t + 20
    g.rect(48, y, 1147, y + 74, NAVY, r=4, alpha=0.07)
    g.par(62, y + 8, 1133, '<font name="%s">Lo que muestran los tres seguimientos.</font> ' % B + esc(
        'En los tres seguimientos semanales, la mayor parte del tiempo con síntomas transcurre por debajo del umbral de episodio mayor. El bipolar II '
        'pasa más tiempo deprimido que el bipolar I (51,9 % frente a 30,6 %) y muy poco en elevación (1,3 %), de modo que en una valoración transversal puede confundirse con una '
        'depresión unipolar. Lo que distingue estos cursos se reconoce en la historia longitudinal: cuántos episodios ha habido, de qué polaridad y qué quedó entre ellos. '
        'Las proporciones de la depresión mayor (U047, 1998) y las del trastorno bipolar (P01, 2003) proceden de muestras distintas, de modo que la comparación entre unas y otras es indirecta.'), 12, 15.6)
    pie(g, n)


def bibliografia(c, n, listas, dibuja=True):
    """listas = [(título, [(clave, ficha, id)])]; tres columnas. Devuelve el número de páginas."""
    g = Pag(c)
    X = [(48, 400), (419.5, 771.5), (791, 1143)]
    z, ld = 9.2, 11.4
    pagina, col_, t = 0, 0, 104

    def abre():
        fondo(g)
        tit(g, 'Fuentes citadas' + (' (continuación)' if pagina else ''), 'Las claves de cada atlas se resuelven por separado. La ficha completa, con DOI y enlace, está en la bibliografía del atlas correspondiente.')
    if dibuja:
        abre()
    for titulo, acc, filas in listas:
        items = [(None, titulo, '')] + filas
        for k, s, idn in items:
            x0, x1 = X[col_]
            txt = '' if k is None else esc(s) + (' <font color="#4F5563">%s</font>' % esc(idn) if idn else '')
            h = 30 if k is None else g.par(x0 + 34, 0, x1, txt, z, ld, draw=False) + 3.2
            if t + h + (40 if k is None else 0) > 800:
                col_ += 1; t = 104
                if col_ == 3:
                    if dibuja:
                        pie(g, n + pagina); c.showPage()
                    pagina += 1; col_ = 0
                    if dibuja:
                        abre()
                x0, x1 = X[col_]
            if dibuja:
                if k is None:
                    g.rect(x0, t + 4, x1, t + 6, acc); g.text(x0, t + 22, s, B, 12, acc)
                else:
                    g.text(x0, t + z - 0.4, k, B, 9, acc); g.par(x0 + 34, t, x1, txt, z, ld)
            t += h
    if dibuja:
        pie(g, n + pagina); c.showPage()
    return pagina + 1


def listas(L, datos, atlas_pdf, dir_dep):
    tx = lambda a: ' '.join(json.dumps([d['left'], d['right_tab'], d['cards'], d['sub'], d['fuentes'], d.get('lanes'), d.get('phases'), d.get('gnote')], ensure_ascii=False, default=str) for d in L if d['atlas'] == a)
    fb, fd = F.bipolar(datos, atlas_pdf), F.depresivo(dir_dep)
    kb, kd = F.claves(tx('B'), 'PNLD'), F.claves(tx('D'), 'UN')
    kb = {k for k in kb if (k[0] != 'D' or k in F.DOSIER) and not (k[0] == 'L' and len(k) < 3)}
    falta = sorted(k for k in kb if k not in fb) + sorted(k for k in kd if k not in fd)
    assert not falta, falta
    f = lambda ks, q: [(k,) + q[k] for k in sorted(ks, key=F.orden)]
    return [('Atlas clínico-geométrico del espectro afectivo', TEAL, f(kb, fb)), ('El espectro depresivo mayor', CIRUELA, f(kd, fd))]
