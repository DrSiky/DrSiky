"""Atlas v3.13: lámina de viraje (p. 75) con las cifras preliminares de L02 fechadas y la cronología del ensayo
del Bipolar Collaborative Network (P211, P214–P216). El resto de láminas nuevas de la v3.12 se reutiliza de pages41."""
import pages41 as P41
from pages41 import *  # noqa: F401,F403
from pages41 import panel, dot, num, ctext, card_row, subtitle  # noqa: F401


def switchrates(n, part):
    it = new_page('Viraje con antidepresivos: lo que miden ensayos y observación', 'PARTE %s  ·  MODULADORES · VIRAJE' % part,
                  'E · P212, P211, P214–P216, P39, P206, L02 | I · definiciones y seguimientos distintos | relación con pp. 60 y 67', n)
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
            ('Venlafaxina · cifra preliminar · L02, 2006', (15.1, 15.1, OCHRE)), ('Sertralina · cifra preliminar · L02, 2006', (6.7, 6.7, OCHRE)),
            ('Bupropión · cifra preliminar · L02, 2006', (5.4, 5.4, OCHRE)), ('Antidepresivo + antimaníaco · revisión (P206)', (14, 14, OCHRE)),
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
    it.append(text(66, t1 - 24, 'Cronología del ensayo: 2001, análisis intermedio con el ciego, 14 % de viraje con los tres fármacos agrupados (P214); 2003, 9,1 % agrupado (P215); '
                   '2006, cifras por fármaco solo en L02, como preliminares.', 'Roboto-Regular', 9.6, GRAY))
    l2 = ('Publicados en 2006, P211 (174 adultos; respuesta 49–53 %, remisión 34–41 %) y P216 no dan la tasa por fármaco; P216 da la razón '
          'viraje completo/hipomanía breve: venlafaxina 3,60, sertralina 1,67, bupropión 0,85.')
    assert sw(l2, 'Roboto-Regular', 9.6) < 1050, sw(l2, 'Roboto-Regular', 9.6)
    it.append(text(66, t1 - 11, l2, 'Roboto-Regular', 9.6, GRAY))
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


INSERT = [(a, switchrates if f is P41.switchrates else f) for a, f in P41.INSERT]
assert sum(f is switchrates for _, f in INSERT) == 1
