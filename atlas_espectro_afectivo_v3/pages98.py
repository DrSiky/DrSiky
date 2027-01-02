"""Atlas v4.1 · lote 79 · cuatro láminas: ritmos sociales en la práctica, la polémica NICE y el metaanálisis en red de psicoterapias,
viraje con antidepresivos (2026) y dextrometorfano en el espectro bipolar (P897–P908, N77).

Ficha común de pages48. Datos de los textos completos, con metadatos verificados en PubMed el 3-dic-2026, y de la ficha de Auvelity en
Drugs@FDA consultada el mismo día. El estado lo asigna el atlas (I). No prescriptivo.

  cap. 11 · srtpract  Ritmos sociales en la práctica (P897–P900)
  cap. 11 · nicepsy   La polémica NICE y el metaanálisis en red (P901–P903)
  cap. 8  · switch26  Viraje con antidepresivos: revisión de 2026 y jóvenes (P904, P905, P1491)
  cap. 14 · dxmbd     Dextrometorfano en el espectro bipolar (P906–P908, N77)
"""
from pages48 import _lamina, ESTADO, pg_old, pg_new  # noqa: F401
import pages48 as _P48
import layout31 as L
from pages48 import (new_page, tag_ok, subtitle, panel, card_row, para, _ficha, _tabla, text, line_top, sw, X3,
                     BLUE, PURPLE, TEAL, OCHRE, NAVY, INK, GRAY, LINE)
from pages33 import dot

PG = None
POS = {}


def _sync():
    _P48.PG, _P48.POS = PG, POS


# ------------------------------------------------------------------ cap. 11 · ritmos sociales
def srtpract(n, part):
    _sync()
    return _lamina(
        n, part, 'Ritmos sociales en la práctica: de Pittsburgh a Tanta (1997–2024)', 'TRATAMIENTO · PSICOSOCIAL · RITMOS',
        'E3 · P897 (1997), P899 (2020) | E4 · P900 (2024, muestreo de conveniencia) | E6 · P898 (revisión narrativa, 2016) | '
        'I · estado asignado por el atlas | relación con pp. %d y %d' % (pg_new('psytrials2'), pg_new('rhythms')),
        'La IPSRT regulariza la rutina diaria aunque los síntomas cambien igual; dos ensayos pequeños y recientes añaden mejoría sintomática a corto plazo.',
        'Ficha de la intervención (P897, P898)',
        [('Origen', 'Ellen Frank la desarrolló en Pittsburgh para el bipolar I, dentro del protocolo MTBD (Maintenance Therapies in Bipolar '
                    'Disorder), a partir de la hipótesis de los ritmos sociales de Ehlers (1988, 1993).'),
         ('Mecanismo', 'Estabilizar los horarios de sueño, comidas, actividad y contacto social para proteger el reloj circadiano de las '
                       'rupturas de rutina. Se combina con la terapia interpersonal: duelo, disputas, transición de rol y déficits.'),
         ('Medida', 'Social Rhythm Metric (SRM; Monk 1990): diario de la hora a la que ocurren las actividades cotidianas.'),
         ('Diferencia', 'A diferencia de la activación conductual, no pide aumentar la actividad ni buscar placer o dominio: pide regularidad (P898).'),
         ('Formatos', 'Grupo, formato mixto de dos semanas, aplicaciones por internet, unidades de agudos y adolescentes en riesgo; casi todos '
                      'en estudios piloto sin grupo control (P898).'),
         ('Estado', 'Parcial: regulariza la rutina; frente a un control con la misma atención clínica no superó al apoyo especializado (P898).',
          ESTADO['Parcial'])],
        'Cuatro comparaciones (P897–P900)',
        [('Estudio', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Frank 1997, Pittsburgh (P897)',
          'IPSRT (n = 18) frente a clínica de medicación (n = 20), hasta 52 semanas. Síntomas: cambios comparables. SRM: la rutina se '
          'regularizó con IPSRT (p = 0,047) y no cambió en el control.',
          'Parcial · rutina, no síntomas'],
         ['Steardo 2020, Nápoles (P899)',
          '44 pacientes con TB I o II y eutimizante estable, asignados al azar a 12 sesiones semanales de IPSRT o a tratamiento habitual; '
          'evaluación a 3 y 6 meses. Mejores HAM-A, MRS, IDS-SR, GAF, escala de Alda e índice de morbilidad afectiva (η² 0,22–0,39); '
          'MADRS, p = 0,057.',
          'Parcial · muestra pequeña'],
         ['Darwish 2024, Tanta (P900)',
          '60 pacientes con TB I de 18 a 45 años: 30 con terapia de ritmos sociales más fármacos y 30 solo con fármacos, durante 3 meses. '
          'Mejoría con la terapia: MDQ 65,8 %, HDRS 55,9 % y SOFAS 52,5 %.',
          'Parcial · preliminar'],
         ['Controles activos (según P898)',
          'Frente a apoyo especializado con el mismo tiempo de terapia (Inder y colaboradores), sin diferencias al año. Frente a quetiapina '
          'en el bipolar II deprimido sin medicación (n = 25), respuesta similar.',
          'Sin diferencias']],
        [dict(title='Antes la rutina que el síntoma', pill='E3 · P897', body=[
            'En el ensayo fundacional, los síntomas cambiaron igual en ambos grupos; lo que separó a la IPSRT fue la regularidad de la vida '
            'diaria. Los autores la proponen como posible protección frente a episodios futuros, que el MTBD evaluó después (p. %d).'
            % pg_new('psytrials2')]),
         dict(title='Lo que no controlan', pill='I', body=[
            'Nápoles y Tanta comparan con el tratamiento habitual, de modo que la terapia añade tiempo y atención. En Nápoles los grupos '
            'diferían de partida en diagnóstico y curso; en Tanta, el MDQ, un cuestionario de cribado, se usa como medida de cambio.']),
         dict(title='Respuesta al eutimizante', pill='E3 · P899', body=[
            'El ensayo napolitano midió también la respuesta al eutimizante con la escala de Alda y la carga de síntomas con el índice de '
            'morbilidad afectiva: ambas mejoraron con IPSRT, con un 100 % de retención. Es el único de los cuatro que mide la respuesta al fármaco.'])],
        'srtpract')


# ------------------------------------------------------------------ cap. 11 · polémica NICE y metaanálisis en red
# P1493, tablas 1 y 3 (terapias individuales frente al tratamiento habitual) y P1492, figura 2.
# DME con el signo cambiado: más de 0 favorece a la psicoterapia.
OUD = [
    ('Síntomas, en conjunto', 'P1492', 0.18, 0.03, 0.34, '8 ECA, 683', '—', True),
    ('Depresión, al terminar', 'P1493', 0.23, 0.05, 0.41, '8 ECA, 683', 'baja', True),
    ('Manía, al terminar', 'P1493', 0.05, -0.25, 0.35, '3 ECA, 171', 'muy baja', False),
    ('Depresión, seguimiento', 'P1493', 0.21, -0.01, 0.43, '5 ECA, 534', 'baja', False),
    ('Manía, seguimiento', 'P1493', 0.38, 0.04, 0.71, '4 ECA, 164', 'muy baja', True),
]


def _oud(it):
    """Metaanálisis convencional de 2016 (P1493) y su lectura en la revisión de 2022 (P1492), bajo la tabla de la red."""
    it.append(text(524, 414, 'Metaanálisis de 2016 (P1493) y su lectura de 2022 (P1492): psicoterapia y medicación frente al tratamiento habitual',
                   'Roboto-Bold', 10.4, NAVY))
    xa, xb, lo, hi = 690.0, 880.0, -0.3, 0.75
    pos = lambda v: xa + (v - lo) / (hi - lo) * (xb - xa)  # noqa: E731
    es = lambda v: ('−' if v < 0 else '') + ('%.2f' % abs(v)).replace('.', ',')  # noqa: E731
    for x, s in ((524, 'Desenlace'), (898, 'DME (IC 95 %)'), (1006, 'ECA y pacientes'), (1086, 'GRADE')):
        it.append(text(x, 429, s, 'Roboto-Bold', 9.2, NAVY))
    y0, dy = 442.0, 14.6
    yf = y0 + dy * (len(OUD) - 1) + 8
    for t in (-0.25, 0, 0.25, 0.5, 0.75):
        it.append(line_top(pos(t), 433, pos(t), yf, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.6))
        s = '0' if t == 0 else es(t)
        it.append(text(pos(t) - sw(s, 'Roboto-Regular', 8.6) / 2, yf + 10, s, 'Roboto-Regular', 8.6, GRAY))
    for k, (lab, ref, e, a, z, n, g, ok) in enumerate(OUD):
        yc = y0 + k * dy
        c = TEAL if ok else GRAY
        it.append(text(524, yc + 3.2, '%s (%s)' % (lab, ref), 'Roboto-Medium', 9.4, INK))
        it.append(line_top(pos(a), yc, pos(z), yc, stroke=c, lw=1.8))
        dot(it, pos(e), yc, 3.0, c)
        for x, s in ((898, '%s (%s a %s)' % (es(e), es(a), es(z))), (1006, n), (1086, g)):
            it.append(text(x, yc + 3.2, s, 'Roboto-Regular', 9.4, INK))
    y = para(it, 524, yf + 23, 'Más de 0 favorece a la psicoterapia. Recaídas con terapia individual (P1493): RR 0,66 (0,48–0,92; 6 ECA, 365) al terminar y 0,74 (0,63–0,87; 8 ECA, 532) '
             'en el seguimiento, con certeza moderada. P1492 los da invertidos: 1,52 y 1,35.', 600, size=9.2, lead=11.8)
    if y > 562:
        L.WARN.append('nicepsy: metaanálisis de 2016 hasta %.0f' % y)


def nicepsy(n, part):
    _sync()
    it = _lamina(
        n, part, 'Psicoterapias a examen: la polémica NICE (2016) y la red de 2017', 'TRATAMIENTO · PSICOSOCIAL · EVIDENCIA',
        'E6 · P901 (Personal View, 2016), P902 (respuesta del grupo de la guía, 2016) | E2 · P903 (metaanálisis en red, 2017), P1492 (revisión de metaanálisis, 2022), P1493 (metaanálisis, 2016) | '
        'I · estado asignado por el atlas | relación con pp. %d, %d y %d' % (pg_new('psytrials1'), pg_new('psytrials2'), pg_new('srtpract')),
        'La crítica halló una evidencia escasa y de calidad baja; la guía respondió que recomendar no exige certeza; la red de 2017 y el metaanálisis de 2016 discrepan.',
        'Los argumentos (P901, P902)',
        [('Crítica', 'Jauhar, McKenna y Laws revisaron unos 170 metaanálisis de la guía NICE de 2014: el mayor tenía seis ensayos y más de '
                     'la mitad, uno; sin corrección por comparaciones múltiples.'),
         ('TCC', 'Frente al tratamiento habitual, DME −0,31 (−0,53 a −0,08) en la depresión al acabar la terapia (6 ensayos) y −0,19, no '
                 'significativa, a los 12 meses. Con el ensayo de Scott 2006, el RR de recaída pasa de 0,67 a 0,79 (0,59–1,07).'),
         ('Psicoeducación', 'Individual, RR de recaída 0,81 (0,64–1,02); a cuidadores, 0,61 (0,44–0,86), con dos ensayos.'),
         ('Respuesta', 'El grupo de la guía (Kendall): Bonferroni no procede con desenlaces relacionados; Scott 2006 mezclaba eutímicos y '
                       'deprimidos; un resultado no significativo no prueba la ausencia de efecto, y con solo evidencia de calidad alta '
                       'apenas habría recomendaciones (P902).'),
         ('Estado', 'Parcial: ambas partes admiten una evidencia escasa y de calidad baja; discrepan en si basta para recomendar.',
          ESTADO['Parcial'])],
        'Metaanálisis en red (P903): 41 ECA, 3119 adultos, frente al tratamiento habitual',
        [('Desenlace', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Recaída maníaca o depresiva',
          'Intervenciones para cuidadores, RR 0,61 (IC 95 % 0,44–0,86; 2 ensayos, 70 pacientes). Psicoeducación 0,83 (0,65–1,06), TCC 0,89 '
          '(0,68–1,17) y terapia focalizada en la familia, no significativas.',
          'Parcial · solo cuidadores'],
         ['Síntomas depresivos',
          'Ninguna intervención los redujo de forma significativa.',
          'No apoyada'],
         ['Síntomas maníacos',
          'Psicoeducación más TCC, DME −0,95 (−1,47 a −0,43), superior también al resto de las intervenciones.',
          'Parcial · ensayos desde 2008'],
         ['Falta de adherencia',
          'Psicoeducación más TCC, RR 0,14 (0,02–0,85); psicoeducación sola, 0,27 (0,14–0,53), igual que el control de atención.',
          'Parcial · red limitada'],
         ['Funcionamiento (GAF)',
          'Psicoeducación más TCC, DME 2,55 (1,69–3,40).',
          'Parcial']],
        [dict(title='La IPSRT, fuera de la red', pill='E2 · P903', body=[
            'De tres ensayos de IPSRT, solo uno aportaba datos utilizables y se excluyó por no ser adyuvante: era de bipolar II sin medicación. '
            'La red no informa sobre los ritmos sociales (p. %d).' % pg_new('srtpract')]),
         dict(title='La depresión, sin respuesta', pill='E2 · P903', body=[
            'Ni la TCC, ni la psicoeducación, ni la terapia familiar redujeron los síntomas depresivos. Los autores lo señalan como la mayor '
            'necesidad sin cubrir del trastorno, tanto con fármacos como con psicoterapia.']),
         dict(title='Los cuidadores, primero', pill='I', body=[
            'Las dos lecturas convergen en un dato: la psicoeducación dirigida a la familia reduce las recaídas en el análisis de la guía y en '
            'la red, con la misma cifra (RR 0,61). En ambos casos procede de solo dos ensayos.'])],
        'nicepsy')
    _oud(it)
    return it


# ------------------------------------------------------------------ cap. 8 · viraje
# P1491, tablas 2 y 3: diferencia de riesgo (IC 95 %) por unidad de exposición acumulada a ISRS
# (ventana, doblemente robusto, mínimos cuadrados en dos etapas con variable instrumental)
GALES = [
    ('1 mes', (0.006, -0.005, 0.017), (-0.049, -0.158, 0.061)),
    ('2 meses', (0.012, -0.001, 0.025), (-0.028, -0.161, 0.105)),
    ('3 meses', (0.014, -0.000, 0.028), (-0.032, -0.181, 0.117)),
    ('4 meses', (0.014, -0.001, 0.028), (-0.023, -0.187, 0.140)),
    ('5 meses', (0.013, -0.002, 0.028), (-0.013, -0.168, 0.143)),
    ('6 meses', (0.012, -0.002, 0.027), (-0.012, -0.182, 0.159)),
    ('1 año', (0.014, 0.001, 0.027), (-0.041, -0.202, 0.120)),
    ('2 años', (0.016, 0.005, 0.027), (-0.032, -0.186, 0.123)),
    ('3 años', (0.019, 0.008, 0.030), (-0.031, -0.181, 0.118)),
    ('4 años', (0.019, 0.009, 0.029), (-0.011, -0.162, 0.140)),
]


def _gales(it):
    """Registro de Gales (P1491): cohorte a la izquierda y los dos análisis, juntos, a la derecha."""
    panel(it, 50, 498, 492, 664, 'ISRS en adolescentes: registro de Gales (P1491)', accent=TEAL)
    y = 545
    for s in ('6.615 personas nacidas en 1991–1998, atendidas en psiquiatría infantojuvenil y con depresión unipolar entre los 13 y los '
              '18 años, seguidas como máximo hasta los 32. Manía, hipomanía o TB: 6,38 % con ISRS y 3,15 % sin ellos, sin ajustar.',
              'Instrumento: la propensión a prescribir ISRS en cada zona (F de la primera etapa, de 10,62 a 25,27).',
              'Conclusión de los autores: sin pruebas de relación causal; la asociación puede deberse a confusión no medida, como la '
              'gravedad de la depresión. Es un efecto local y puede no valer para todos los adolescentes.'):
        y = para(it, 68, y, s, 408, size=10.2, lead=13.2) + 4
    if y > 668:
        L.WARN.append('switch26: registro de Gales hasta %.0f' % y)
    panel(it, 506, 402, 1141, 664, 'ISRS y manía, hipomanía o TB: dos análisis de los mismos datos (P1491)', accent=TEAL)
    xa, xb, lo, hi = 590.0, 850.0, -0.22, 0.22
    pos = lambda v: xa + (v - lo) / (hi - lo) * (xb - xa)  # noqa: E731
    es = lambda v: ('%.3f' % abs(v)).replace('.', ',') if v >= 0 else '−' + ('%.3f' % -v).replace('.', ',')  # noqa: E731
    it.append(text(524, 450, 'Exposición', 'Roboto-Bold', 9.6, NAVY))
    it.append(text(862, 450, 'Doblemente robusto (IC 95 %)', 'Roboto-Bold', 9.2, OCHRE))
    it.append(text(1003, 450, 'Variable instrumental', 'Roboto-Bold', 9.2, BLUE))
    y0, dy = 468.0, 16.4
    yf = y0 + dy * (len(GALES) - 1) + 9
    for t in (-0.2, -0.1, 0, 0.1, 0.2):
        it.append(line_top(pos(t), 456, pos(t), yf, stroke=INK if t == 0 else LINE, lw=1.0 if t == 0 else 0.6))
        s = '0' if t == 0 else ('%.1f' % abs(t)).replace('.', ',')
        s = '−' + s if t < 0 else s
        it.append(text(pos(t) - sw(s, 'Roboto-Regular', 9) / 2, yf + 11, s, 'Roboto-Regular', 9, GRAY))
    for k, (lab, dr, iv) in enumerate(GALES):
        yc = y0 + k * dy
        it.append(text(524, yc + 3.4, lab, 'Roboto-Medium', 9.8, INK))
        for (e, a, z), c, d, xt in ((dr, OCHRE, -3.2, 862), (iv, BLUE, 3.2, 1003)):
            it.append(line_top(pos(a), yc + d, pos(z), yc + d, stroke=c, lw=1.6))
            dot(it, pos(e), yc + d, 2.7, c)
            sa = '−0,000' if (a == 0) else es(a)
            it.append(text(xt, yc + 3.4, '%s (%s a %s)' % (es(e), sa, es(z)), 'Roboto-Regular', 9.6, INK))
    para(it, 524, yf + 24, 'Diferencia de riesgo por unidad de exposición acumulada a ISRS (1 = dosis diaria definida en toda la ventana), '
         'no entre tratados y no tratados.', 602, size=9.0, lead=11.5)


def switch26(n, part):
    _sync()
    it = new_page(
        'Viraje con antidepresivos: revisión de 2026 y jóvenes en riesgo', 'PARTE %s  ·  MODULADORES · VIRAJE · REVISIÓN' % part, tag_ok(
        'E2 · P904 (revisión sistemática sin metaanálisis, 2026) | E6 · P905 (revisión narrativa en jóvenes, 2020) | E4 · P1491 (registro de Gales, 2025) | '
        'I · estado asignado por el atlas | relación con pp. %d y %d' % (pg_new('switchrates'), pg_new('adcycling'))), n)
    subtitle(it, 'Veintinueve estudios con definiciones dispares: el viraje es más frecuente en el TB que en el TDM y se asocia a tricíclicos, venlafaxina y antidepresivo en monoterapia.')
    panel(it, 50, 128, 492, 486, 'Ficha de la revisión (P904)', accent=BLUE)
    _ficha(it, 68, 476, 180, [
         ('Diseño', 'Revisión sistemática (PubMed/MEDLINE, Embase y Cochrane Library; marco PICOS) del viraje maníaco o hipomaníaco en '
                    'adultos con depresión unipolar o bipolar tratados con antidepresivos.'),
         ('Estudios', '29 incluidos: ensayos, cohortes prospectivas y retrospectivas, registros y revisiones de historias. Sin metaanálisis.'),
         ('Definiciones', 'Desde la hipomanía sindrómica del DSM-IV hasta umbrales de la YMRS (8, 12 o 13), la CGI-BP o registros diarios; '
                          'ventanas de 2 semanas a 1 año.'),
         ('Factores clínicos', 'Hipomanías y hospitalizaciones previas, bipolar I, ciclación rápida y curso más grave.'),
         ('Factores farmacológicos', 'Tricíclicos, venlafaxina y antidepresivo en monoterapia.'),
         ('Estado', 'Apoyada la dirección del riesgo; las cifras no son comparables entre estudios.', ESTADO['Apoyada'])])
    panel(it, 506, 128, 1141, 390, 'Cifras seleccionadas (P904)', accent=PURPLE)
    _tabla(it, 524, 1123, 180, [('Comparación', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Bipolar I frente a II (Altshuler)',
          'Antidepresivo de segunda generación añadido, 10 semanas: YMRS > 13 en el 12 % del bipolar I y el 2 % del bipolar II; CGI-BP ≥ 3, '
          '22 % frente a 8 %.',
          'Apoyada · I > II'],
         ['Monoterapia frente a eutimizante (Viktorin, registro sueco)',
          'Antidepresivo en monoterapia: HR de manía 2,83 (IC 95 % 1,12–7,19) a 0–3 meses. Con eutimizante: 0,79 (0,54–1,15) a 0–3 meses y '
          '0,63 (0,42–0,93) a 3–9 meses.',
          'Apoyada · registro'],
         ['Por clase, pacientes ingresados (Bottlender)',
          'Tricíclicos 33,7 %, ISRS 12,0 %, IMAO 8,3 % y otros 13,6 %. Tricíclico sin eutimizante, 56,5 %; con él, 26,1 %.',
          'Parcial · retrospectivo'],
         ['Depresión unipolar',
          'Duloxetina en ensayos de TDM: manía 0 %, hipomanía 0,2 % (Dunner). Hipomanía confirmada en el 3,72 % (15 de 403; Navarro). '
          'Bipolar II frente a unipolar: 17,3 % frente a 5,8 % (Benazzi).',
          'Apoyada · riesgo bajo']], fs=10.6)
    _gales(it)
    yb = card_row(it, [
         dict(title='Una dispersión que no es farmacológica', pill='E2 · P904', body=[
            'En pacientes bipolares, las tasas van del 4,8 % en cuatro semanas (Gorwood) al 63,8 % con antidepresivo en monoterapia (Berkol). '
            'La dispersión refleja definiciones, ventanas y muestras distintas más que fármacos distintos.']),
         dict(title='Jóvenes de alto riesgo', pill='E6 · P905', body=[
            'En una cohorte de hijos de padres bipolares (Strawn), el 57 % de los expuestos a antidepresivos tuvo efectos de activación que '
            'obligaron a retirarlos. Kapur y colaboradores proponen empezar por psicoterapia y omega-3, con dosis bajas y titulación lenta.']),
         dict(title='Si aparece la hipomanía', pill='E6 · P905', body=[
            'Reducir o retirar el antidepresivo y, si los síntomas persisten, considerar un antipsicótico atípico o un eutimizante como el '
            'litio o la lamotrigina. Lurasidona y olanzapina-fluoxetina tienen ensayos en la depresión bipolar juvenil.'])],
        674, X3, where='switch26', bsize=10.8, lead=14.6)
    if yb > 792:
        L.WARN.append('switch26: tarjetas hasta %.0f' % yb)
    return it


# ------------------------------------------------------------------ cap. 14 · dextrometorfano
def dxmbd(n, part):
    _sync()
    return _lamina(
        n, part, 'Dextrometorfano en el TB: memantina (2020) y Auvelity (2022–2026)', 'FARMACOLOGÍA · ANTAGONISTAS NMDA',
        'E · P906 (ECA, 2020) | E · P907 (caso, 1996) | F · N77 (ficha de la FDA, 2026) | H · P908 (material docente, 2026) [∆] | '
        'I · estado asignado por el atlas | relación con pp. %d y %d' % (pg_new('ketabd'), pg_new('switch26')),
        'El único ECA en el espectro bipolar usó dosis bajas de dextrometorfano con memantina sobre valproato; Auvelity está indicado en el TDM y su ficha obliga a cribar el TB.',
        'Ficha regulatoria y farmacológica (N77, P908)',
        [('Composición', 'Auvelity: dextrometorfano 45 mg y bupropión 105 mg, en comprimidos de liberación prolongada. Aprobación inicial en '
                         'EE. UU. en 2022.'),
         ('Indicaciones', 'Trastorno depresivo mayor del adulto y, desde abril de 2026, agitación asociada a la demencia de la enfermedad de '
                          'Alzheimer. Ninguna en el TB.'),
         ('Mecanismo', 'Dextrometorfano: antagonista no competitivo del receptor NMDA y agonista σ-1. El bupropión inhibe el CYP2D6, eleva la '
                       'exposición al dextrometorfano y alarga su semivida unas tres veces (P908).'),
         ('Advertencia 5.4', 'Activación de manía o hipomanía: cribar antecedentes personales o familiares de TB, manía o hipomanía antes de '
                             'empezar (N77).'),
         ('Otras', 'Convulsiones (contraindicado con epilepsia o trastorno de la conducta alimentaria), síndrome serotoninérgico, glaucoma de '
                   'ángulo cerrado e hiponatremia (N77, P908).'),
         ('Estado', 'Sin probar en el TB: el riesgo de viraje se extrapola del de los antidepresivos.', ESTADO['Sin probar'])],
        'ECA de Lee y colaboradores (P906): Tainan, 2013–2016, 12 semanas',
        [('Aspecto', 524), ('Resultado', 676), ('Estado', 1050)],
        [['Diseño',
          'Doble ciego; 270 pacientes con bipolar II (DSM-IV) en valproato y HDRS ≥ 18 o YMRS ≥ 14: dextrometorfano 30 mg más memantina 5 mg '
          '(n = 66), dextrometorfano solo (n = 69), memantina sola (n = 66) o placebo (n = 69).',
          'Registro retrospectivo'],
         ['Depresión',
          'HDRS más baja con la combinación que con placebo (p = 0,03); ni el dextrometorfano ni la memantina solos separaron. Sin diferencias '
          'en las tasas de respuesta ni de remisión.',
          'Parcial · un ensayo'],
         ['BDNF y citocinas',
          'BDNF plasmático más alto con la combinación (p = 0,04); los cambios de citocinas y BDNF se correlacionaron con parámetros metabólicos.',
          'Parcial · biomarcador'],
         ['Abandonos',
          'Completó la fase doble ciego el 50,4 % (136 de 270).',
          'Parcial · pérdidas altas']],
        [dict(title='Dosis lejos de Auvelity', pill='I', body=[
            'El ensayo usó 30 mg/d de dextrometorfano sin inhibidor del CYP2D6; Auvelity da 45 mg, una vez al día y luego dos, potenciados por '
            'el bupropión. Los resultados de uno no se trasladan al otro.']),
         dict(title='Un caso de 1996', pill='E · P907', body=[
            'Bostwick publicó el caso de una paciente bipolar en tratamiento con litio que presentó síntomas maníacos con dextrometorfano, '
            'tomado como antitusígeno durante una infección respiratoria.']),
         dict(title='Interacciones', pill='F · N77', body=[
            'El bupropión inhibe con fuerza el CYP2D6 y sube las concentraciones de sus sustratos. Con inhibidores potentes, como paroxetina o '
            'fluoxetina, o en metabolizadores lentos, la dosis máxima es un comprimido de 45/105 mg al día.'])],
        'dxmbd')


for _f in (srtpract, nicepsy, switch26, dxmbd):
    _f.nofix = True

PLACE = [('11', 'psytrials2', srtpract),
         ('11', 'srtpract', nicepsy),
         ('8', 'switchrates', switch26),
         ('14', 'lumabd', dxmbd)]
