# v4.0 · esqueleto de capítulos (fase 1, paso 1) · 29-nov-2026

Construcción: `python3 -I build_v40.py ATLAS_..._v3_11.pdf ATLAS_..._v4_0_esqueleto.pdf` (466 pp.). Parte de `build_v3151.py`; la única diferencia de contenido es el orden.

## Qué cambia
- Las 169 láminas de contenido de la v3.15.1 se reordenan en 16 capítulos y un apéndice según la sección 3 del plan, sin fusionar ninguna (sección 0).
- Capítulo 1 = antiguas pp. 4–7 + 18–28; capítulos 2 y 3 = antigua parte I dividida (pp. 8–12 y 13–17); los pliegos de asenapina (pp. 126–127) forman el capítulo 14 de monografías (ahora pp. 147–148).
- Reordenaciones internas del plan: p. 32 junto a p. 30 (definiciones y genealogía), p. 25 tras p. 27 (fenomenología seguida), p. 111 junto a p. 108 (neuroimagen).
- Cabeceras: «PARTE n ·» pasa a «CAP. n ·» o «APÉNDICE ·». Las menciones en el texto («de la parte IX») pasan a capítulos con su artículo («del cap. 10»).
- Índice (p. 2), marcadores del PDF, guía de lectura (p. 3) y pie de remisión de la p. 113 rehechos con los rangos de capítulo.

## Comprobación
- Todas las remisiones «p./pp.» de las 169 láminas se compararon con las de la v3.15.1 a través de la permutación: 0 diferencias. También se actualizaron las listas de páginas de la bibliografía (p. 242), del catálogo (p. 245) y de las portadas de los dosieres («Citado como D11 en las pp. … 147–148»).

## Paso 2 · capítulo 4 (30-nov-2026)
- Portada (p. 29): pregunta clínica, mapa de las 13 láminas en cuatro bloques (definir, medir, tratar, formas graves) y tres ideas con su lámina y su fuente (P35, P213, P142, P227, P230–P232).
- Síntesis (p. 43): establecido, propuesta y abierto, cada afirmación con su nivel de la escala de seis (N1 guía … N6 experto) y su clave; nota «Qué prevalece» sobre antidepresivos y prevalencia. No añade datos: resume lo que ya citan las láminas del capítulo.
- Código: pages46.py (las láminas nuevas no pasan por fix_page; sus remisiones salen ya en numeración final). La corrección heredada de la antigua p. 77 se recalcula con la numeración nueva. El atlas pasa a 468 pp.; remisiones recomprobadas (0 diferencias en las 169 láminas).

## Paso 3 · capítulo 6 (30-nov-2026)
- Portada (p. 58) y síntesis (p. 85) del capítulo 6, curso, polaridad y residuo. La portada lleva un mapa a dos columnas porque el capítulo tiene 26 láminas; las nueve viñetas de curso 01–09 ocupan una sola fila.
- Tres ideas: curso subsindrómico y depresivo (P01, P13, 2003), riesgo de recaída temprano y ligado a la polaridad (P180, 2017) y polaridad predominante dependiente de la regla (P291, 2021).
- Síntesis: establecido (P01, P180, P52, P57, P58), propuesta (P203, P204, P53, P185, P294) y abierto (P287–P289, P288, P238, P217–P220, P295), con su nivel N1–N6. «Qué prevalece»: los metaanálisis en recaída y residuo; en polaridad predominante, ninguna cohorte prevalece.
- Código: pages46.py gana utilidades comunes (_question, _ideas, _map2, _synth) para los capítulos siguientes. El atlas pasa a 470 pp.; remisiones recomprobadas (solo las diferencias esperadas: páginas del CDDR en pp. 5 y 54, y menciones de partes convertidas a capítulos).

## Paso 4 · capítulos 5, 7 y 8 (30-nov-2026)
- Portadas y síntesis de los capítulos 5 (evaluación y diagnóstico diferencial; pp. 44 y 59), 7 (riesgo y estadificación; pp. 88 y 92) y 8 (moduladores; pp. 93 y 108). Mismo patrón que los capítulos 4 y 6: pregunta clínica, tres ideas con su lámina, mapa del capítulo y síntesis en tres columnas con nivel N1–N6 y «qué prevalece».
- Fuentes nuevas en las síntesis: ninguna; todas las claves están ya en las láminas del capítulo. Se comprobó en PubMed el resumen de P217 (Ratheesh 2017; DOI 10.1111/acps.12686): antecedente familiar OR 2,89 y síntomas psicóticos OR 4,76, como en la lámina de conversión.
- Errata heredada corregida: la cita «CDDR: sección 6A21, pp. 170–176» (lámina de psicosis, catatonía y periparto, ahora p. 55) se renumeraba como si fueran páginas del atlas desde la v3.12 (185–188 y 192–194; 211–214 y 243–245 en la v3.15.1). build_v40.py la restituye (fix_cddr).
- El atlas pasa a 476 pp.; remisiones recomprobadas (solo las diferencias esperadas).

## Paso 5 · capítulos 9, 10 y 11 (30-nov-2026)
- Portadas y síntesis de los capítulos 9 (poblaciones especiales; pp. 109 y 116), 10 (biología y marcadores; pp. 117 y 126) y 11 (leer la evidencia y las guías; pp. 127 y 140).
- Sin fuentes nuevas: todas las claves proceden de las láminas de cada capítulo. «Qué prevalece»: ensayos propios de cada población sobre la extrapolación (cap. 9); grandes estudios genéticos sobre estudios pequeños sin validación externa (cap. 10); la guía más reciente con grados explícitos, leída por fase y población, sin promediar discrepancias (cap. 11).
- El atlas pasa a 482 pp.; remisiones recomprobadas (solo las diferencias esperadas).

## Paso 6 · capítulos 12, 13 y 14 (30-nov-2026)
- Portadas y síntesis de los capítulos 12 (eficacia por fase; pp. 141 y 151), 13 (exposición y seguridad; pp. 152 y 166) y 14 (monografías farmacológicas; pp. 167 y 170).
- Sin fuentes nuevas: todas las claves proceden de las láminas de cada capítulo. «Qué prevalece»: metaanálisis en red por fase (P83, P84) y de mantenimiento (P87, P88) sobre el ensayo aislado y los diseños enriquecidos, con el índice de polaridad como propuesta no validada (P89, P90) (cap. 12); ficha vigente y decisiones de agencia sobre las cifras de ensayo, y P85 solo para el peso a corto plazo (cap. 13); ensayos y ficha FDA sobre el discurso de los manuales (cap. 14).
- Los datos preclínicos del agonismo 5-HT1A de la asenapina (P324–P327) llevan la etiqueta N5 a falta de un nivel preclínico en la escala N1–N6; conviene decidir si se añade uno.
- El atlas pasa a 488 pp.; remisiones recomprobadas (solo las diferencias esperadas en pp. 5, 17, 52, 113 y 124 de la v3.15.1).

## Paso 7 · capítulos 15 y 16 y apéndice (30-nov-2026)
- Portadas y síntesis de los capítulos 15 (cursos farmacológicos; pp. 171 y 181) y 16 (resistencia y suicidio; pp. 182 y 192), y del apéndice (lecturas, glosario y método; pp. 193 y 200). Las utilidades de portada y síntesis rotulan «Apéndice» en lugar de «Capítulo Ap.».
- Sin fuentes nuevas. «Qué prevalece»: los cursos ilustran un ensayo y no comparan fármacos (prevalecen los metaanálisis del cap. 12 y la ficha y NICE CG185 del cap. 13) (cap. 15); el consenso de 2019 en la resistencia y los metaanálisis de ECA y el registro intraindividual sobre las series antiguas en el litio frente al suicidio, con Li+plus como límite a su uso en crisis (cap. 16); el criterio de inclusión sobre el documento de origen (apéndice).
- P260 conserva su marca [δ] en la síntesis del cap. 16.
- El atlas pasa a 494 pp.; remisiones recomprobadas (solo las diferencias esperadas). Faltan los capítulos 1–3.

## Paso 8 · capítulos 1, 2 y 3 (30-nov-2026)
- Portadas y síntesis de los capítulos 1 (gramática, historia y fenomenología; pp. 4 y 20), 2 (espectro bipolar; pp. 21 y 27) y 3 (modelos de la enfermedad; pp. 28 y 34). Con ello, los dieciséis capítulos y el apéndice tienen portada y síntesis.
- Sin fuentes nuevas. «Qué prevalece»: los criterios formales vigentes leídos sistema por sistema (cap. 1); las cohortes con entrevista estructurada sobre las propuestas de tipos (cap. 2); ningún modelo, con el factor p como única propuesta apoyada en una cohorte longitudinal (cap. 3).
- Corregida en la portada del apéndice la clave del DSM-5-TR para el bipolar I: N1 (no N2, que es la ficha de la depresión persistente).
- El atlas pasa a 500 pp.; la guía de lectura (p. 3) y el índice se remapean solos; remisiones recomprobadas (solo las diferencias esperadas).

## Pendiente (fase 1, pasos siguientes)
- Revisión del usuario de las 34 láminas de portada y síntesis.
- Decidir si la escala N1–N6 incorpora un nivel para lo preclínico (hoy, N5).
- Agrupar la polaridad predominante (pp. 69–73) con la brújula preventiva y reordenar el cap. 8 alrededor del modelo de Fountoulakis, cuando se redacte su lámina.

## Actualización del 1-dic-2026 (v3.16 integrada, ocho láminas de L13)
El esqueleto se reconstruye sobre la v3.16 e incorpora ocho láminas de Goodwin y Jamison (L13): edad de inicio (p. 80) y resultado a largo plazo (p. 93) en el capítulo 6; comorbilidad (p. 114) en el capítulo 8; manía aguda frente a placebo (p. 153), depresión bipolar frente a placebo y litio (p. 155) y profilaxis (p. 160) en el capítulo 12; suicidio bipolar (p. 200) y genética del suicidio (p. 201) en el capítulo 16. 509 páginas (500 + 8 láminas + 1 pliego de bibliografía): contenido pp. 3–214, método p. 215, catálogo pp. 286–288, anexo pp. 289–509. `build_v40.py` importa `pages47` y convierte su tabla de capítulos (escrita con la numeración de la v3.15.1) a la secuencia actual; las remisiones de `pages46` siguen en numeración v3.15.1 y se resuelven con `PG151`. Desde esta versión, las series 3.15.x/3.16 y 4.0 se construyen en la misma rama con los mismos módulos, de modo que una lámina nueva entra en las dos.

## Lote 3 (1-dic-2026): solo serie 4.0; capítulo 3 con cuatro hipótesis y una matriz

Por decisión del usuario, la serie 3.x queda detenida en la v3.16 (475 pp.) y el trabajo sigue solo en la v4.0. Se añaden cinco láminas nativas de la v4.0 en el capítulo 3, módulo `pages48.py` (funciones marcadas `nofix`, que no pasan por la reasignación «p. N» de la v3.11), todas con fuente primaria L13 (Goodwin y Jamison, 2.ª ed., 2007) y con cada afirmación fechada y paginada ("pág. N"):

- **Kindling y sensibilización** (pp. 34; L13 págs. 128–131): cuatro predicciones de Post con sus pruebas (Angst y Selloro 2000, Cusin 2000, Kessing 2004, Kessing y Andersen 1999, Kendler y Karkowski-Shuman 1997, Baldessarini 1999, Gitlin 1995) y la falacia de Slater. Estado: Parcial.
- **Primacía de la manía** (p. 35; L13 pág. 15): hipótesis de Koukopoulos (2006) y datos que el libro cita junto a ella. Estado: Sin probar.
- **Ritmos sociales y circadianos** (p. 36; L13 págs. 671–672, 693, 901–902): IPSRT, Frank 1999/2000 y 2005. Estado: Parcial.
- **Activación conductual y recompensa** (p. 37; L13 págs. 331–333). Estado: Parcial.
- **Matriz de modelos** (p. 38): nueve modelos con tipo, pruebas, implicación terapéutica en la fuente y estado.

Los estados (Apoyada, Parcial, Sin probar, No apoyada, Sin diferencias, Marco, Propuesta) los asigna el atlas a partir de lo que cada fuente dice y se declaran con la pastilla I.

La portada del capítulo 3 (p. 28) pasa de cinco a diez láminas y su mapa gana el grupo «Hipótesis con pruebas parciales»; la síntesis (p. 39) incorpora dos hallazgos (registro danés, ensayo IPSRT), tres propuestas y una cuestión abierta. Las remisiones a páginas de `pages48` se resuelven por nombre (`POS`) y por `PG151`.

Resultado: **514 páginas**; contenido pp. 3–219, método p. 220, catálogo pp. 291–293, anexo pp. 294–514. Capítulos: 1 (4–20), 2 (21–27), 3 (28–39), 4 (40–54), 5 (55–70), 6 (71–100), 7 (101–105), 8 (106–122), 9 (123–130), 10 (131–140), 11 (141–154), 12 (155–168), 13 (169–183), 14 (184–187), 15 (188–198), 16 (199–211), Ap. (212–219). Las páginas citadas en el lote anterior (edad de inicio, resultado a largo plazo, etc.) se han desplazado cinco páginas desde el capítulo 3 en adelante.

## Lote 4 (1-dic-2026): mapa de evidencia por fase según Fountoulakis (2014)

Cuatro láminas nativas de la v4.0 (módulo `pages49.py`) transcriben celda a celda las tablas 16.1–16.9 del capítulo 16 de Fountoulakis KN, *Bipolar Disorder: An Evidence-Based Guide to Manic Depression* (Springer, 2015; búsqueda hasta agosto de 2014), referencia nueva **L14** (`refs49.py`). El autor gradúa por eficacia con un método PORT modificado (A, B, Eq, C, D, Neg) y una clasificación binaria por dominio (sí/no). El atlas traduce, ordena alfabéticamente y, en las tablas de combinación, omite las filas sin datos (se enumeran al pie). Los grados se fechan en 2014 y se rotulan como fuente única; no son recomendaciones.

- **Manía aguda** (p. 160, cap. 12; tablas 16.1–16.3, págs. 471–472): 27 fármacos o modalidades en monoterapia, con día de inicio y dominios; combinaciones.
- **Depresión bipolar aguda** (p. 163, cap. 12; tablas 16.4, 16.5 y 16.9, págs. 473, 474 y 478): monoterapia por subtipo, ansiedad comórbida, ciclación rápida y riesgo de viraje; combinaciones.
- **Mantenimiento** (p. 169, cap. 12; tablas 16.6–16.7, págs. 475–476): episodio índice, muestra enriquecida, polaridad prevenida, viraje, combinaciones y ciclación rápida.
- **Episodios mixtos y ciclación rápida** (p. 52, cap. 4; tablas 16.8–16.9, págs. 477–478), con la advertencia de que el episodio mixto del DSM-IV no equivale al especificador del DSM-5.

Otros cambios: las portadas de los caps. 4 y 12 incluyen las láminas nuevas (el mapa del cap. 12 incorpora también las tres láminas de Goodwin y Jamison, que antes no figuraban); las síntesis de los caps. 4 y 12 añaden la graduación de 2014 y el riesgo de viraje; `build_v40.py` admite como ancla de `PLACE` una lámina de `pages47` por su nombre y resuelve esas láminas por nombre en los mapas; corregida la tilde de «Manía aguda» en el título de la lámina de Goodwin y Jamison; la nota de verificación de la bibliografía pasa a L01–L14.

Resultado: **518 páginas**; contenido pp. 3–223, método p. 224, catálogo pp. 295–297, anexo pp. 298–518. Capítulos: 1 (4–20), 2 (21–27), 3 (28–39), 4 (40–55), 5 (56–71), 6 (72–101), 7 (102–106), 8 (107–123), 9 (124–131), 10 (132–141), 11 (142–155), 12 (156–172), 13 (173–187), 14 (188–191), 15 (192–202), 16 (203–215), Ap. (216–223).

## Lote 5 · modelo de dianas antidepresivas de Fountoulakis (520 pp.)

- Nuevo módulo `pages50.py`, con dos láminas en el capítulo 12, tras los grados de la depresión bipolar:
  - **p. 164 · Depresión bipolar: el modelo de círculos de Fountoulakis.** Redibuja la fig. 1 de P328 (2015) sobre las medidas del original: tres círculos (niveles), tres óvalos (puentes ACh/DA, NA/ACh y NA/5-HT) y el eje antimaníaco/antidepresivo. La ficha recoge el tipo (H inductiva), el método (P322, 2012), los tres niveles, los tratamientos de partida, el estado y la implicación.
  - **p. 165 · Perfil de receptores de los tratamientos con y sin eficacia.** Transcribe la tabla 1 de P328: 28 dianas por 10 tratamientos, con los porcentajes y la diferencia. Señala dos discrepancias de la fuente: el orden por diferencia (α1, D1 y H1 primero) frente a la relectura de 2015, que pone en el centro la recaptación de NA y el 5-HT1A; y el bloqueo muscarínico de la lurasidona, que figura en la tabla pero que el texto llama despreciable. Anota que el 5-HT7 queda fuera del modelo.
- Bibliografía: se añade P328 (Eur Neuropsychopharmacol 2015;25:335-42; PMID 25596883).
- Capítulo 12: la portada pasa a diecisiete láminas, con el grupo «Mecanismo antidepresivo», y la síntesis suma el modelo a la columna de propuestas (N2, hipótesis derivada de una revisión sistemática).
- Capítulos: 12 (156–174), 13 (175–189)… Ap. (218–225); 520 pp.

## Lote 6 · el libro de Fountoulakis (2015) en los capítulos 2, 6 y 8 (526 pp.)

Se repasó el libro capítulo a capítulo frente al atlas. Sus 20 capítulos ya tenían reflejo en el atlas salvo cuatro huecos con datos tabulados: la ciclación rápida, la cognición por fase, la relación entre temperamento y forma clínica, y las tasas agrupadas de comorbilidad. Nuevo módulo `pages51.py`, con seis láminas (fuente única L14, con páginas impresas):

- **p. 27 · Temperamento y rasgo clínico** (cap. 2). Matriz de la tabla 5.3 (pág. 172): 20 rasgos por 6 temperamentos. Recoge los datos opuestos sobre la hipertimia en familiares.
- **p. 93 · Ciclación rápida: prevalencia, curso, sexo y tiroides** (cap. 6). Tabla 3.2 (pág. 93): 18,1 % actual (8.230 pacientes) y 31,5 % de por vida (934). Curso según Koukopoulos, 72 % de mujeres, y una relación con el tiroides que no confirma el metaanálisis (págs. 87–94).
- **p. 100 · Cognición por dominio y fase** (cap. 6). Tabla 4.2 (pág. 115): 17 dominios por 5 columnas, coloreados por el punto medio del intervalo de d, más la comparación con la esquizofrenia y con la psicosis (págs. 126–128).
- **p. 101 · Cognición y tratamiento** (cap. 6). Efecto del litio (d global 0,30; psicomotor 0,62), antipsicóticos, topiramato, benzodiacepinas, y el déficit que ya existe sin fármacos (págs. 123–125).
- **p. 125 · Comorbilidad psiquiátrica agrupada** (cap. 8). Tasas actuales y de por vida de 7 trastornos de ansiedad, más el TDAH y los trastornos de la conducta alimentaria (págs. 227–257). Señala la incoherencia entre el pánico (15,4 %) y «cualquier ansiedad» (13,9 %).
- **p. 126 · Comorbilidad médica agrupada** (cap. 8). 22 afecciones con su relación con la población general (págs. 261–306).

Otros cambios:
- `build_v40.py`: las láminas nuevas de las versiones 3.x (pages41–44) se resuelven por nombre, como anclas y en `POS48`.
- Portadas: cap. 2, seis láminas; cap. 6, veintinueve; cap. 8, diecisiete, con el grupo «Comorbilidad».
- Síntesis: un elemento en PROP2, en EST6, en OPEN6, en EST8 y en OPEN8.
- Capítulos: 1 (4–20), 2 (21–28), 6 (73–105), 8 (111–129), 12 (162–180)… Ap. (224–231); 526 pp.

## Lote 7 · estadificación según Fountoulakis (2015) en el capítulo 7 (528 pp.)

- Nuevo módulo `pages52.py`, con dos láminas en el cap. 7, que tenía solo tres:
  - **p. 110 · Cinco modelos alineados por fase.** Transcribe la tabla 15.2 (págs. 447–448): Berk 2007, Kapczinski 2009, Cosci y Fava 2013, Post 2010/2012 y Frank 2014 frente a seis fases. Anota los huecos de cada modelo y que la tabla no recoge el estadio 3a de Berk.
  - **p. 111 · Qué cambia en cada fase y qué la sostiene.** Recoge los hallazgos clínicos, neurobiológicos (H), terapéuticos y de discapacidad por fase, más los datos de tratamiento (EMBLEM; olanzapina agrupada; psicoeducación de cuidadores; rehabilitación funcional) y los marcadores (número de episodios; ansiedad en adolescentes de riesgo) (págs. 440–451).
- Portada del cap. 7: cinco láminas. Síntesis: un elemento en EST7 y otro en OPEN7.
- Capítulos: 7 (106–112), 8 (113–131), 12 (164–182)… Ap. (226–233); 528 pp.

## Lote 8 · Goodwin y Jamison (2007) en los capítulos 1, 2, 4, 5, 10 y 13 (539 pp.)

Se cotejó el libro de Goodwin y Jamison (L13, 2.ª ed., 2007) con el atlas ya compilado, buscando tablas con datos que no estuvieran en ninguna lámina. Se eligieron las que llenan capítulos delgados. Nuevo módulo `pages53.py`, con once láminas; todas citan L13 con su tabla y su página impresa.

Capítulo 1 (fenomenología clásica, tras «Fenomenología más allá de los criterios»):
- **p. 16 · Manía: síntomas afectivos y cognitivos.** Tablas 2–1 y 2–3 (págs. 41 y 44): medias ponderadas de 16 y 13 series (1.121 y 968 pacientes). Irritabilidad 71 %, euforia 63 %, ánimo depresivo 46 %; fuga de ideas 76 %, grandiosidad 73 %, confusión 29 %.
- **p. 17 · Manía: actividad, conducta y psicosis.** Tablas 2–9 y 2–7 (págs. 54–62): hiperactividad 90 %, catatonía 24 %; psicosis presente o en la historia 61 %, delirios 53 %, síntomas de primer rango 18 %.
- **p. 18 · Las tres fases de la manía (Carlson y Goodwin, 1973).** Tabla 2–2 y fig. 2–2 (págs. 42–43): rejilla de ánimo, cognición y conducta por fase, más el caso de los días 93 a 115.
- **p. 19 · Depresión bipolar: síntomas somáticos y psicosis.** Tabla 2–12 (pág. 73) y tabla 2–8 (pág. 59), con delirios y alucinaciones por polo en los mismos pacientes.

Capítulo 2:
- **p. 29 · Bipolar I en la población: siete países, 1980–2005.** Tablas 5–3, 5–7 y 5–8 (págs. 166 y 170): prevalencia vital del 0,3 % (Taiwán) al 1,7 % (NCS), razón entre sexos, edad de inicio e intentos de suicidio con y sin bipolar I (OR 5,5 a 25,7).

Capítulo 4:
- **p. 50 · Las seis formas mixtas de Kraepelin.** Tabla 2–13 (págs. 75–76): polo del ánimo, la actividad y el pensamiento en cada forma, tras la genealogía de las definiciones.
- **p. 52 · Estados mixtos: frecuencia y síntomas, 1969–2003.** Tabla 2–14 (18 estudios; media ponderada del 28 % en 2.497 pacientes; 26 % sin Perugi) y tabla 2–15 (Winokur 1969). Abre el grupo «Medir».

Capítulo 5:
- **p. 69 · Depresión bipolar frente a unipolar.** Tabla 1–3 (págs. 16–17) como gráfico divergente: número de estudios que apoyan cada rasgo, con los estudios en contra.
- **p. 70 · Bipolar I frente a bipolar II.** Tabla 1–4 (pág. 19) y págs. 17–19: herencia del subtipo y umbral de la hipomanía.

Capítulo 10:
- **p. 151 · Gemelos y adopción.** Tablas 13–3 y 13–4 (págs. 420–422): concordancias MZ/DZ, heredabilidad de Holzinger y tasas en padres biológicos y adoptivos.

Capítulo 13:
- **p. 203 · Adherencia al litio.** Tabla 21–2 (pág. 856; 25 estudios, mediana del 42 % según Perlick 2004) y tabla 21–4 (Jamison 1979, motivos de pacientes y clínicos).

Discrepancias de fuente señaladas en las láminas:
- Gemelos: el texto (pág. 420) da para «tres estudios» de trastorno bipolar MZ 63 %, DZ 13 % y h² 0,78, que no coinciden con las medias de la tabla 13–3 (79 %, 17 %, 0,74).
- Psicosis en la depresión: L13 cita Goes (en prensa en 2007) con OR 5,13; el artículo publicado (P234, 2007) da OR 4,61. La lámina da las dos.
- Estados mixtos: Perugi (1997) usó criterios europeos ampliados; el libro asume el mínimo del 50 % y la media sin él baja al 26 %.

Otros cambios:
- Portadas: cap. 1, diecinueve láminas, con el grupo «Clínica clásica (Goodwin y Jamison)»; cap. 2, siete; cap. 4, dieciséis (Kraepelin en «Definir», frecuencias al frente de «Medir»; el mapa se compacta para no invadir el pie); cap. 5, dieciséis; cap. 10, nueve; cap. 13, catorce, con la adherencia en «Vigilar».
- Síntesis: un elemento nuevo en EST1, EST2, EST5, EST10 y EST13. El de EST4 se retiró porque desbordaba la columna.
- Corrección: en las portadas, el número de la síntesis se toma ahora de la propia lámina de síntesis. Antes se calculaba como «última lámina de la v3.15.1 más uno» y salía mal cuando el capítulo terminaba en una lámina nativa (cap. 2 decía 32 en vez de 33; cap. 7, 119 en vez de 121).
- Resultado: **539 páginas**; contenido pp. 3–244, método p. 245, catálogo pp. 316–318, anexo pp. 319–539. Capítulos: 1 (4–24), 2 (25–33), 3 (34–45), 4 (46–63), 5 (64–81), 6 (82–114), 7 (115–121), 8 (122–140), 9 (141–148), 10 (149–159), 11 (160–173), 12 (174–192), 13 (193–208), 14 (209–212), 15 (213–223), 16 (224–236), Ap. (237–244).

Pendiente tras el lote 8:
- Capítulos de Goodwin y Jamison aún sin aprovechar por tablas: niños y adolescentes (caps. 6 y 23 del libro), neuropsicología (cap. 9), personalidad (cap. 10), creatividad (cap. 12), neurobiología (cap. 14), neuroanatomía y neuroimagen (cap. 15), sueño y ritmos circadianos (cap. 16) y psicoterapia (cap. 22).
- Fountoulakis (L14): guías (cap. 18), CIE-10 frente a DSM-5 (tabla 11.3), creatividad (cap. 20) y escalas (tablas 14.1–14.2).
- Capítulo 14 (monografías): sigue con la asenapina como único fármaco.
- Revisión de las portadas por el autor.

## Lote 9 · Goodwin y Jamison (L13, 2007): infancia, personalidad, creatividad, estacionalidad, neuroimagen, psicoterapia y cronoterapia (1 dic. 2026)

Trece láminas nativas nuevas (`pages54.py`), todas con la tabla y la página del libro en la cabecera. Las páginas son las de esta compilación.

Capítulo 2:
- **p. 33 · Creatividad: escritores y artistas.** Tabla 12–3 (Ludwig 1992, pág. 389) por grupo creativo y tabla 12–4 (Andreasen 1987, pág. 391), con las series biográficas (Jamison 1989 y 1993; Czeizel 2001).
- **p. 34 · Creatividad: familiares y adoptados.** Tabla 12–5 (pág. 395) y tabla 12–6 (McNeil 1971, pág. 396). Nuevo grupo «Creatividad» en la portada.

Capítulo 6:
- **p. 105 · Patrón estacional.** Tabla 16–2 (Rosenthal 1984 frente a DSM-IV, pág. 683) y franjas aproximadas del esquema anual de Zis y Goodwin (1979, pág. 681).

Capítulo 8:
- **p. 142 · Trastornos de la personalidad en el bipolar I.** Tabla 10–1 (pág. 335): doce filas de once estudios (1990–2003), del 22 al 62 %, frente a la banda poblacional del 10–23 %.
- **p. 144 · Apoyo social y emoción expresada.** Tabla 10–2 (págs. 342–343), once estudios de 1985 a 2004, con el polo afectado.

Capítulo 9:
- **p. 149 · Manía en la infancia.** Tabla 6–1 (Geller 2002, pág. 189) y tasas de paso de la depresión infantil al trastorno bipolar (pág. 191).
- **p. 150 · Comorbilidad pediátrica.** Tablas 6–2, 6–3 y 6–4 (págs. 192, 202 y 203) como rejilla de siete muestras.
- **p. 151 · Fármacos en la manía pediátrica, 2007.** Tabla 23–2 (pág. 918) y tabla 23–4 (pág. 922).

Capítulo 10:
- **p. 163 · Ventrículos y surcos.** Tabla 15–2 (Elkis 1995, pág. 615) y McDonald (2004) (págs. 614–616).

Capítulo 11:
- **pp. 172–173 · Psicoterapias (1) y (2).** Tablas 22–1 a 22–4 (págs. 890–897): 23 ensayos con casillas de recaída y adherencia asignadas por el atlas a partir del texto de la tabla, y un recuento por modalidad.
- **p. 174 · Cronoterapia.** Tabla 16–1 (Wirz-Justice 2005, pág. 674) como diagrama ordinal de latencia y duración, con las cifras de la ISAD (2004), Wu y Bunney (1990), Wiegand y Colombo (1999).

Capítulo 13:
- **p. 216 · Litio, productividad y creatividad.** Tabla 12–9 (Marshall 1970; Schou 1979; pág. 405) y otros estudios de las págs. 403–404.

Discrepancias de fuente señaladas en las láminas:
- Geller (1998), tabla 23–4: el texto da 21 pacientes que completaron el estudio, pero los brazos suman 22 (10 + 12), y 1 de 12 es un 8,3 %, no el 9,3 % impreso.
- McNeil/Andreasen, tabla 12–5: la tabla imprime n = 121 para los hermanos de los controles, la misma cifra que para todos sus familiares.
- TDAH en la manía pediátrica: el texto da un 98 % para la muestra de Geller (2000) y la tabla un 87 % para Tillman (2003), de 93 niños; el libro no aclara si las muestras se solapan.

Otros cambios:
- Portadas: cap. 2, nueve láminas (grupo «Creatividad»); cap. 6, treinta; cap. 8, diecinueve; cap. 9, nueve; cap. 10, diez; cap. 11, quince (subtítulo ampliado a psicoterapia y cronoterapia); cap. 13, quince.
- Síntesis: un elemento nuevo en EST9, EST10 y EST11. Los redactados para EST2, EST6, EST8 y EST13 se retiraron porque desbordaban la columna.
- Corrección interna: la referencia cruzada a los ritmos sociales apuntaba a la p. 40 (mapa de modelos); ahora apunta a la lámina de ritmos (p. 44).
- Resultado: **552 páginas**; contenido pp. 3–257, método p. 258, catálogo pp. 329–331, anexo pp. 332–552. Capítulos: 1 (4–24), 2 (25–35), 3 (36–47), 4 (48–65), 5 (66–83), 6 (84–117), 7 (118–124), 8 (125–145), 9 (146–156), 10 (157–168), 11 (169–185), 12 (186–204), 13 (205–221), 14 (222–225), 15 (226–236), 16 (237–249), Ap. (250–257).

Pendiente tras el lote 9:
- Goodwin y Jamison: neuropsicología (cap. 9), neurobiología (cap. 14), hijos de alto riesgo (tabla 6–5) y escalas.
- Fountoulakis (L14): guías (cap. 18), CIE-10 frente a DSM-5 (tabla 11.3), creatividad (cap. 20) y escalas (tablas 14.1–14.2).
- Capítulo 14 (monografías): sigue con la asenapina como único fármaco.

## Lote 10 · Fountoulakis (L14, 2015): clasificación, escalas, creatividad, guías e historia de los fármacos (1 dic. 2026)

Ocho láminas nativas nuevas (`pages55.py`), todas con la tabla o la sección y la página impresa de L14 en la cabecera. El texto se ha leído de nuevo del PDF de la carpeta Libros.

- **p. 7 (cap. 1) · CIE-10 frente a DSM-5: la clasificación en 2015.** Tabla 11.3 (pág. 347) y las dos definiciones de lo mixto (págs. 346–347). Remite a las pp. 5–6 para el DSM-5-TR y la CIE-11.
- **p. 36 (cap. 2) · Creatividad: los estudios de 2005 a 2014.** Simeonova 2005, Tremblay 2010, MacCabe 2010, Kyaga 2011 y 2013, Rybakowski y Soeiro-de-Souza 2011 y McCraw 2013 (págs. 693–696), con las hipótesis de selección y de reserva génica marcadas H.
- **p. 72 (cap. 5) · Escalas psicométricas por dominio.** Tabla 14.1 (págs. 423–424): 46 instrumentos en diez dominios, y cinco escalas comentadas (HAM-D, MADRS, YMRS, HCL-32 y TEMPS-A).
- **p. 117 (cap. 6) · Pruebas neuropsicológicas por dominio.** Tabla 14.2 (pág. 433), doce dominios.
- **p. 183 (cap. 11) · Guías de 1994 a 2014.** Tabla 18.1 (pág. 645) como diagrama de ediciones por organismo, con la adherencia a la guía de la APA de 1994 (Lim 2001) y las ideas propias de APA, TMAP y BAP.
- **p. 184 (cap. 11) · NICE, CANMAT/ISBD y WFSBP en 2014.** Rejilla de línea por fármaco y fase (manía, depresión y mantenimiento) a partir de las págs. 646–653; las casillas las asigna el atlas a partir del texto.
- **p. 231 (cap. 14) · Litio: del urato a la profilaxis, 1800–1976.** Cronología de §16.1.1 (págs. 461–466) y datos prácticos (litemia, interacciones, SILENT).
- **p. 232 (cap. 14) · Los demás fármacos del trastorno bipolar: orígenes.** Valproato, carbamazepina, lamotrigina, clorpromazina, isoniazida e iproniazida, el primer tricíclico y la fluoxetina (págs. 466–470).

Discrepancias de fuente señaladas en las láminas:
- Tabla 11.3 frente a tabla 11.1: la primera dice que la CIE-10 no tiene especificadores de remisión; la segunda recoge el código F31.7 («actualmente en remisión»).
- Andreasen (1987): L14 da un 30 % de bipolar I o II en los escritores; la tabla 12–4 de Goodwin y Jamison da un 43 % (13 % I y 30 % II).
- Guías: el resumen de L14 (pág. 651) pone olanzapina, quetiapina, litio, valproato y risperidona en primera línea de la manía en las tres guías, y la TEC en tercera línea en la WFSBP. La sección de la WFSBP (pág. 649) da olanzapina, quetiapina y litio como segunda elección y la TEC en la cuarta. La rejilla sigue las secciones.
- APA: el texto sitúa un borrador en 2008 y una tercera versión en 2010, ninguno publicado; la tabla 18.1 dice «interrumpida en 2008».

Otros cambios:
- Portadas: cap. 1, veinte láminas (CIE-10 frente a DSM-5 en «Criterios formales»); cap. 2, diez; cap. 5, diecisiete; cap. 6, treinta y una (el grupo «Residuo y función» se ordena por página); cap. 11, diecisiete; cap. 14, cuatro, con los grupos «Litio» y «Orígenes» y el subtítulo nuevo.
- Síntesis: un elemento nuevo en EST14 (Schou 1954, Baastrup 1964, autorización preventiva en 1974). El redactado para EST11 desbordaba la columna y se retiró.
- Resultado: **560 páginas**; contenido pp. 3–265, método p. 266, catálogo pp. 337–339, anexo pp. 340–560. Capítulos: 1 (4–25), 2 (26–37), 3 (38–49), 4 (50–67), 5 (68–86), 6 (87–121), 7 (122–128), 8 (129–149), 9 (150–160), 10 (161–172), 11 (173–191), 12 (192–210), 13 (211–227), 14 (228–233), 15 (234–244), 16 (245–257), Ap. (258–265).

Pendiente tras el lote 10:
- Capítulo 14: monografías con el patrón de la asenapina (banda temporal de evidencia, autorizaciones y discurso, y receptorama de la ficha FDA) para el litio, la lamotrigina, la quetiapina y los demás fármacos del plan. Cada una exige fichas técnicas y fuentes primarias verificadas.
- Goodwin y Jamison: neuropsicología (cap. 9), neurobiología (cap. 14) e hijos de alto riesgo (tabla 6–5).
- Las síntesis de los caps. 2, 6, 8, 11 y 13 están llenas: un elemento más desborda la columna.

## Lote 11 · Monografía del litio (cap. 14) (1 dic. 2026)

Tres láminas nativas nuevas (`pages56.py`) y quince referencias nuevas (`refs56.py`). P329–P340 se verificaron en PubMed el 1-dic-2026; N11 es la ficha técnica de Plenur en CIMA (texto de julio de 2024); N12, la ficha de la FDA del carbonato y del citrato de litio (revisión 10/2022); N13, la guía NICE CG185 (2014, actualizada el 2-sep-2025).

- **p. 232 · Litio I: la evidencia, de Cade a los ensayos pragmáticos.** Un solo carril con los ensayos, metaanálisis y redes por año de publicación: Cade 1949, Baastrup 1970, VA-NIMH 1973, Bowden 1994 y 2000, Geddes 2004, BALANCE y EMBOLDEN I 2010, red de antimaníacos 2011, McKnight 2012, LiTMUS 2013, Cipriani 2013, Severus 2014, Findling 2015, Bipolar CHOICE 2016 y el ensayo VA de suicidio 2022.
- **p. 233 · Litio II: autorizaciones, guías y discurso (1970–2025).** Dos carriles separados: fichas y guías (Plenur y FDA 1970, NICE 2014, BAP 2016, CANMAT 2018, FDA 2022, AEMPS 2024 y NICE 2025) y discurso fechado de manuales y consensos (L13 2007, L14 2015, P302 2023, P303 y P272 2025).
- **p. 234 · Litio III: la ficha, la litemia y tres discrepancias.** Tabla de la ficha FDA, gráfico de la litemia objetivo según la fuente, comparación de las dos fichas y tres tarjetas: depresión aguda, suicidio y prevención de la depresión.

Discrepancias de fuente señaladas en las láminas:
- Litemia: FDA 0,8–1,2 mmol/L en la manía y 0,8–1,0 en el mantenimiento; AEMPS 0,5–1,2 (con 0,5–0,8 como mínimo eficaz); NICE 0,6–0,8 al empezar y 0,8–1,0 tras una recaída; L14 0,4–1,2; protocolo BALANCE 0,4–1,0; medias alcanzadas en el ensayo VA de 0,46 a 0,54. Solo la FDA en el mantenimiento y NICE tras una recaída coinciden.
- Fecha de autorización de Plenur: 10-mar-1970 en la ficha técnica y 28-feb-1970 en la ficha de registro de CIMA.
- Edad: la FDA autoriza desde los 7 años (tras Findling 2015); la ficha española dice que «no hay experiencia en niños».
- Indicaciones: solo la ficha española recoge la potenciación en la depresión mayor resistente. El código ATC (N05AN01) lo sitúa entre los antipsicóticos.
- Depresión bipolar aguda: EMBOLDEN I no separó el litio del placebo; Goodwin y Jamison (2007) lo llamaban «strong choice»; Fountoulakis (2015) dice que «no hay datos»; CANMAT (2018) lo mantiene en primera línea.
- Suicidio: OR 0,13 en el metaanálisis de 48 ECA (Cipriani 2013) frente a HR 1,10 en el único ECA diseñado para ello, detenido por futilidad (2022).
- Prevención de la depresión: RR 0,72 (0,49–1,07) en Geddes 2004; 0,78 con efectos aleatorios y 0,73 con fijos en Severus 2014. El resultado depende del modelo.

Otros cambios:
- `lane()` admite desplazamientos hacia la izquierda (`back=True`) para que los eventos tardíos no desborden el carril; solo se usa en Litio II.
- Portada del cap. 14: siete láminas, con el grupo «Litio» de cuatro.
- Síntesis del cap. 14: un elemento establecido (Geddes 2004), uno propuesto (L13 y los consensos italianos) y dos abiertos (depresión aguda y suicidio); «Qué prevalece» reescrito para incluir el litio.
- Resultado: **566 páginas**; contenido pp. 3–268, método p. 269, catálogo pp. 343–345, anexo pp. 346–566. Capítulos: 1 (4–25), 2 (26–37), 3 (38–49), 4 (50–67), 5 (68–86), 6 (87–121), 7 (122–128), 8 (129–149), 9 (150–160), 10 (161–172), 11 (173–191), 12 (192–210), 13 (211–227), 14 (228–236), 15 (237–247), 16 (248–260), Ap. (261–268).

Pendiente tras el lote 11:
- Capítulo 14: lamotrigina y quetiapina con el mismo patrón, y después los demás fármacos del plan.
- La síntesis del cap. 14 está llena: un elemento más desborda la columna.

## Lote 12 · Monografía de la lamotrigina (cap. 14) (1 dic. 2026)

Tres láminas nativas nuevas (`pages57.py`) y quince referencias nuevas (`refs57.py`). P341–P352 se verificaron en PubMed el 1-dic-2026. N14 es la ficha técnica de Lamictal en CIMA (reg. 61568, texto de junio de 2025); N15, la ficha de Lamictal en DailyMed (recuadro revisado en 10/2025); N16, la revisión clínica de la FDA del suplemento S017 (2003). Goodwin y Jamison (L13) y Fountoulakis (L14) se leyeron de nuevo en las págs. 753, 764, 811 y 834, y 468, 533 y 559.

- **p. 235 · Lamotrigina I: la evidencia, de 1999 a CEQUEL.** Escala lineal 1993–2026 y un solo carril: Calabrese 1999 y 2000, Bowden 2003, Calabrese 2003, análisis conjunto de 2004, STEP-BD y olanzapina-fluoxetina 2006, los cinco ECA de depresión (2008), Geddes 2009, LamLit 2009, Findling 2015 y CEQUEL 2016.
- **p. 236 · Lamotrigina II: autorizaciones, guías y discurso (1994–2025).** FDA 1994 y 2003, España 1998, NICE 2014 (rec. 1.6.3), CANMAT 2018, FDA 4/2025 y 10/2025, AEMPS 6/2025; y el discurso de L13 (2007) y L14 (2015).
- **p. 237 · Lamotrigina III: la ficha, el exantema y tres discrepancias.** Ficha de la FDA, exantema grave según la fuente en escala logarítmica, las dos fichas frente a frente y tres tarjetas.

Discrepancias de fuente señaladas en las láminas:
- Depresión aguda: el resumen de Calabrese 1999 da la lamotrigina por superior en la HAM-D; la publicación conjunta de los cinco ensayos (Calabrese 2008) dice que ninguno separó en la variable primaria, tampoco ese. L13 (2007) los lee como «quite suggestive»; L14 (2015), como negativos con posible señal débil.
- Indicación: la FDA autoriza el mantenimiento del TB-I para retrasar cualquier episodio, incluida la manía; la AEMPS solo la prevención de episodios depresivos en el TB-I con predominio depresivo. La tabla 7 de la ficha española no da significación en la prevención de la manía (p = 0,339 y 0,280).
- Prevención de la manía: el análisis conjunto sin ajustar (Goodwin 2004) favorece a la lamotrigina, y L13 lo cita así; ajustado por la polaridad índice, solo el litio supera al placebo.
- Retirada en el TB: la FDA pide reducirla en al menos 2 semanas (2 crisis tras retirada brusca); la AEMPS permite suspenderla sin reducción gradual.
- Menores: la AEMPS no la recomienda por el estudio de retirada (conducta suicida en 4 pacientes, 5 %, frente a 0); el artículo (Findling 2015) da un 7 % de efectos relacionados con suicidalidad.
- Exantema grave: FDA 0,08–0,3 % en adultos y 0,3–0,8 % de 2 a 17 años; FDA 2003, 0,08 % en monoterapia y 0,13 % añadida; AEMPS, 1/1000 en ensayos de TB, 1/500 en epilepsia y 1/300–1/100 de ingreso en niños; registro alemán, en torno a 1/5000 (L13). Cifras con denominadores distintos.
- Meningitis aséptica: L14 (pág. 468) la sitúa en un recuadro de la FDA desde 2010; en la ficha vigente es el aviso 5.7 y el recuadro trata solo del exantema.

Otros cambios:
- Portada del cap. 14: diez láminas, con el grupo «Lamotrigina».
- La síntesis del cap. 14 no cambia, porque está llena.
- Resultado: **572 páginas**; contenido pp. 3–271, método p. 272, catálogo pp. 349–351, anexo pp. 352–572. Capítulos: 1 (4–25), 2 (26–37), 3 (38–49), 4 (50–67), 5 (68–86), 6 (87–121), 7 (122–128), 8 (129–149), 9 (150–160), 10 (161–172), 11 (173–191), 12 (192–210), 13 (211–227), 14 (228–239), 15 (240–250), 16 (251–263), Ap. (264–271).

Pendiente tras el lote 12: quetiapina y los demás fármacos del plan; la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 13 · Monografía de la quetiapina (cap. 14) (1 dic. 2026)

Tres láminas nativas nuevas (`pages58.py`) y diecisiete referencias nuevas (`refs58.py`). P353–P364 se verificaron en PubMed el 1-dic-2026. N17 y N18 son las fichas técnicas de Seroquel (reg. 63055) y Seroquel Prolong (reg. 69647) en CIMA, ambas con texto de julio de 2024; N19 y N20, las fichas de la FDA de Seroquel (NDA 020639) y Seroquel XR (NDA 022047) en DailyMed, con el cambio mayor de 4/2025 en el aviso 5.15 (hiperprolactinemia); N21, el historial de suplementos de eficacia en Drugs@FDA. Goodwin y Jamison (L13) se releyeron en las págs. 740, 752 y 782, y Fountoulakis (L14) en las págs. 492, 536–537, 563 y 572.

- **p. 238 · Quetiapina I: la evidencia, de la manía al ensayo 144.** Un solo carril: Sachs 2004 (adyuvante en manía), Bowden 2005 y McIntyre 2005 (monoterapia en manía), BOLDER I (2005) y II (2006), ensayos 126 (2008) y 127 (2009) de mantenimiento adyuvante, EMBOLDEN I y II (2010), Suppes 2010 (forma XR en depresión), ensayo 144 (2011), Findling 2014 (XR en jóvenes, negativo) y los metaanálisis ya citados (P340, P352).
- **p. 239 · Quetiapina II: autorizaciones, guías y discurso (1997–2025).** FDA 1997, 2004, 2006, 2008, 2009 y 4/2025; España 2000 y 2008; y el discurso de L13 (2007) y L14 (2015).
- **p. 240 · Quetiapina III: la ficha, el receptorama y tres discrepancias.** Ficha de la FDA; receptorama en escala logarítmica con las Ki de quetiapina y norquetiapina de la ficha de la FDA (la Ki del transportador de noradrenalina, 12 nM, procede de Jensen 2008 y no de la ficha); las dos fichas frente a frente y tres tarjetas.

Discrepancias de fuente señaladas en las láminas:
- Dosis en la depresión bipolar: la FDA fija 300 mg/día como dosis recomendada; la AEMPS también, pero admite 600 mg en algunos pacientes.
- Mantenimiento: la FDA solo autoriza el uso adyuvante al litio o al valproato y declara que la monoterapia «no se ha evaluado sistemáticamente»; la AEMPS autoriza la prevención de recaídas en pacientes que respondieron a la quetiapina y cita el ensayo 144 (recaída del 22,5 % con quetiapina, 51,5 % con placebo y 26,1 % con litio).
- El ensayo 144 está enriquecido con respondedores a la quetiapina: no puede leerse como una comparación neutral con el litio.
- Menores: la FDA autoriza la manía de 10 a 17 años y la esquizofrenia de 13 a 17 (2009); la AEMPS no la recomienda en menores de 18 años. El ensayo de la forma XR en la depresión bipolar juvenil fue negativo (Findling 2014).
- Mecanismo: la ficha de la FDA atribuye la eficacia solo a D2 y 5-HT2; la AEMPS añade que la inhibición del transportador de noradrenalina y el agonismo parcial 5-HT1A de la norquetiapina «pueden contribuir». La Ki 5-HT1A de la norquetiapina es 191 nM en la ficha de la FDA y del orden de 10–100 nM en Jensen 2008.
- Semivida: unas 6 h según la FDA y unas 7 h según la AEMPS.
- Fecha de autorización en España: el registro de CIMA da el 12-abr-2000; el apartado 9 de la ficha dice «marzo de 2000».
- L13 (pág. 782) habla de «dos ensayos» con 506 pacientes, pero las cifras que da son las de BOLDER I (542 aleatorizados).
- L14 (pág. 537) da −16,9, −16 y −11,9 para EMBOLDEN II; el artículo da −16,19 (300 mg), −16,31 (600 mg), −13,76 (paroxetina) y −12,60 (placebo).

Otros cambios:
- Portada del cap. 14: trece láminas, con el grupo «Quetiapina».
- La síntesis del cap. 14 no cambia, porque está llena.
- Corrección interna: en las lecturas de L13 y L14 se fijó el desfase entre página del texto extraído y página impresa (L13 = índice − 26; L14 = índice − 13); las páginas citadas en este lote ya usan el valor corregido.
- Resultado: **578 páginas**; contenido pp. 3–274, método p. 275, catálogo pp. 355–357, anexo pp. 358–578. Capítulo 14: pp. 228–242.

Pendiente tras el lote 13: los demás fármacos del plan (oxcarbazepina, ziprasidona, clozapina, brexpiprazol, ISRS por separado, bupropión…); la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 14 · Monografía de la oxcarbazepina (cap. 14) (1 dic. 2026)

Tres láminas nativas nuevas (`pages59.py`) y quince referencias nuevas (`refs59.py`). P365–P377 se verificaron en PubMed el 1-dic-2026. N22 es la ficha técnica de Trileptal en CIMA (reg. 63093; primera autorización 22-may-2000, renovación 12-jul-2017, texto de octubre de 2025); N23, la ficha de Trileptal en DailyMed (NDA 021014 y 021285; aprobación inicial 2000; cambio mayor 2.8 en 9/2025; versión 40, 28-oct-2026). NICE CG185 (N13) se revisó en las recomendaciones 1.5–1.7. Goodwin y Jamison (L13) se leyeron en las págs. 734–735, 763, 810–811, 831, 918 y 927, y Fountoulakis (L14) en las págs. 471–476, 509–510, 522, 528, 546, 551, 574 y 579.

- **p. 241 · Oxcarbazepina I: la evidencia, de Múnich a los metaanálisis.** Escala propia 1980–2026, porque los primeros datos son de 1983: Emrich 1983 y 1985, Hummel 2002, Wagner 2006, Suppes 2007, Cochrane 2008, Vieta 2008, Juruena 2009, Kakkar 2009, Rosa 2011, Cochrane 2011, índice de polaridad 2012, Talaei 2022 y el metaanálisis en red pediátrico de 2025.
- **p. 242 · Oxcarbazepina II: autorizaciones, guías y discurso (1983–2025).** FDA 2000 y 9/2025, España 2000, 2017 y 10/2025, NICE 2014 (sin la oxcarbazepina en manía, depresión ni largo plazo); y el discurso de L13 (2007) y L14 (2015), con los grados de Fountoulakis.
- **p. 243 · Oxcarbazepina III: la ficha, la seguridad y tres discrepancias.** Ficha de la FDA; cifras de seguridad según la fuente (hiponatremia, abandonos, hipersensibilidad cruzada, pequeño para la edad gestacional); las dos fichas frente a frente y tres tarjetas. No hay receptorama: las dos fichas declaran que no hay interacción significativa con receptores.

Discrepancias de fuente señaladas en las láminas:
- Ninguna agencia ha autorizado la oxcarbazepina en el trastorno bipolar; el único ensayo con placebo en la manía (juvenil, Wagner 2006) fue negativo, y no hay ninguno en adultos (Cochrane 2011).
- Kakkar 2009: Fountoulakis da el divalproato por superior a la oxcarbazepina (pág. 509) y llama «fallido» al mismo ensayo (pág. 510); el artículo describe eficacia comparable (remisión 80 frente a 90 %, sin diferencia).
- Wagner 2006: Goodwin y Jamison sitúan la variable principal en 6 semanas (pág. 927); el artículo, en 7. Su tabla 23–2 (pág. 918) dice «case reports» para la manía juvenil, aunque el texto de la pág. 927 describe el ensayo aleatorizado.
- Goodwin y Jamison (pág. 831, 2007): «no ha habido ensayos controlados de profilaxis»; el ensayo de Vieta se publicó en 2008 y fue negativo salvo en la impulsividad.
- Fountoulakis (págs. 546 y 551) considera «apropiado» añadir oxcarbazepina en la depresión con litio a partir de un ensayo de 52 pacientes sin placebo, comparado con carbamazepina (Juruena 2009).
- Hiponatremia (sodio < 125 mmol/L): FDA, 2,5 % (38/1524) en 14 ensayos de epilepsia; AEMPS, «hasta» 2,7 %. La AEMPS fija un calendario de control; la FDA, no.
- HLA: la FDA trata solo B*1502; la AEMPS añade A*3101, con datos insuficientes para pedirlo de rutina.
- Embarazo: las dos fichas citan datos nórdicos con desenlaces distintos (malformaciones, RR ajustado 1,09 frente a lamotrigina, en la FDA; pequeño para la edad gestacional, 15,2 frente a 10,9 %, en la AEMPS).

Otros cambios:
- Portada del cap. 14: dieciséis láminas, con el grupo «Oxcarbazepina».
- La síntesis del cap. 14 no cambia, porque está llena.
- Resultado: **584 páginas**; contenido pp. 3–277, método p. 278, catálogo pp. 361–363, anexo pp. 364–584. Capítulo 14: pp. 228–245.

Pendiente tras el lote 14: ziprasidona, clozapina, brexpiprazol, ISRS por separado, bupropión y el resto del plan; la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 15 · Monografía de la ziprasidona (cap. 14) (1 dic. 2026)

Tres láminas nativas nuevas (`pages60.py`) y quince referencias nuevas (`refs60.py`). P378–P389 se verificaron en PubMed el 1-dic-2026. N24 es la ficha técnica de Zeldox en CIMA (reg. 64851–64854; primera autorización 19 y 24-jun-2002; renovación 1-ago-2010; texto de oct. 2022); N25, la ficha de la FDA de Geodon en DailyMed (versión 50, 13-ene-2025); N26, los suplementos de Drugs@FDA (S-021, S-034, S-053, S-065). Las recomendaciones de CANMAT/ISBD 2018 (P91) se comprobaron en el texto completo de PMC.

- **p. 244 · Ziprasidona I: la evidencia, de la manía a la réplica juvenil.** Keck 2003, Potkin 2005, extensión de 52 semanas (2009), Bowden 2010 (mantenimiento añadido), Vieta 2010 (12 semanas, con haloperidol) y 2011 (por países), ZODIAC 2011, Cipriani 2011, Sachs 2011 y 2012, Kemp 2012, Lombardo 2012, Patkar 2012, Gao 2013, Findling 2013 y 2022.
- **p. 245 · Ziprasidona II: autorizaciones, guías y discurso (2001–2025).** FDA 2001, 2007 (S-021), 20-nov-2009 (S-034), 2014 (DRESS) y 1/2025 (síndrome serotoninérgico e IMAO); España 2002, 2010 y 10/2022; CANMAT 2013 (según Fountoulakis) y 2018; NICE (no comercializada en el Reino Unido); y el discurso de Goodwin y Jamison (2007) y de Fountoulakis (2015).
- **p. 246 · Ziprasidona III: la ficha, el receptorama y tres discrepancias.** Ficha de la FDA; receptorama con las Ki de la misma ficha (5-HT2A 0,4 nM a H1 47 nM); las dos fichas frente a frente y tres tarjetas (manía eficaz y relegada; depresión y prevención; errores de fuente).

Discrepancias de fuente señaladas en las láminas:
- Manía de 10 a 17 años: la AEMPS la autoriza con dos ensayos positivos (2013 y 2022); la FDA la da por no establecida y menciona solo el primero.
- Mantenimiento: la FDA lo autoriza añadido a litio o valproato desde 2009 (Bowden 2010); la AEMPS dice que la prevención no está establecida y que no hay ensayos a largo plazo en adultos.
- Síndrome serotoninérgico: contraindicación con IMAO en la ficha FDA desde 1/2025; la AEMPS (texto de 2022) solo menciona casos aislados.
- QTc > 500 ms: FDA, 2/2988 (0,06 %) frente a 1/440; AEMPS, 3/3266 (0,1 %) frente a 1/538. Semivida de 7 h y Vd 1,5 L/kg (FDA) frente a 6,6 h y 1,1 L/kg (AEMPS). ZODIAC: 18 239 pacientes en la AEMPS y 18 154 en el artículo.
- Goodwin y Jamison (págs. 740–741) atribuyen el primer ensayo a la YMRS; usó la escala de manía del SADS-C. Su afirmación de que 40 mg/día fue ineficaz y 160 mg/día mejor no casa con unos ensayos de dosis flexible de 80–160 mg/día [∆]. Citan un ensayo añadido al litio (Weisler 2004, 99 frente a 99) que Fountoulakis da como 101 frente a 103 y negativo (págs. 519–520) [∆].
- Fountoulakis invierte las tasas de respuesta del ensayo de 12 semanas en la pág. 497 (correctas en las págs. 487 y 513), llama «no publicados» a los ensayos de Lombardo (pág. 539), publicados en 2012, y en la pág. 520 concluye que todas las combinaciones con litio, ziprasidona incluida, fueron superiores, tras describir en la pág. 519 un ensayo negativo.
- El ensayo de 12 semanas (Vieta 2010): el haloperidol superó a la ziprasidona; en la red de Cipriani 2011 la ziprasidona es la última de los antimaníacos eficaces.

Otros cambios:
- Portada del cap. 14: diecinueve láminas; los dos pliegos de la asenapina pasan a un solo grupo, «Orígenes» sube a la primera columna y se añade el grupo «Ziprasidona».
- La síntesis del cap. 14 no cambia, porque está llena.
- Resultado: **590 páginas**; contenido pp. 3–280, método p. 281, catálogo pp. 367–369, anexo pp. 370–590. Capítulo 14: pp. 228–248.

Pendiente tras el lote 15: clozapina, brexpiprazol, ISRS por separado, bupropión y el resto del plan; la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 16 · Monografía de la clozapina (cap. 14) (1 dic. 2026)

Tres láminas nativas nuevas (`pages61.py`) y trece referencias nuevas (`refs61.py`). P390–P400 se verificaron en PubMed el 1-dic-2026; la revisión de Li 2015 ya era P99. N27 es la ficha técnica de Leponex en CIMA (reg. 59547, 59548 y 90232; primera autorización 8-jul-1993; renovación 16-jul-2014; texto de feb. 2026); N28, la ficha de la FDA de Clozaril en DailyMed (versión 21, en vigor el 6-jun-2025; aprobación inicial 1989). Ninguna agencia ha autorizado la clozapina en el trastorno bipolar.

- **p. 247 · Clozapina I: la evidencia, de la esquizofrenia resistente a los registros.** Escala 1980–2026. Kane 1988, Calabrese 1996, Barbini 1997, Suppes 1999, Green 2000, InterSePT (Meltzer 2003), Chang 2006, Nielsen 2012, Li 2015 (P99), Delgado 2020, Forte 2021 y Lähteenvuo 2023.
- **p. 248 · Clozapina II: autorizaciones, guías y discurso (1989–2026).** FDA 1989 y 6/2025; España 1993, 2014 y 2/2026; WFSBP 2009 y CANMAT 2013 (según Fountoulakis); CANMAT 2018 (nivel 4, tercera línea); discurso de Goodwin y Jamison (2007) y de Fountoulakis (2015).
- **p. 249 · Clozapina III: la ficha, el receptorama y tres discrepancias.** Ficha de la FDA; receptorama con trece Ki de la misma ficha (H1 1,1 nM a D3 555 nM, escala 1–1000); las dos fichas frente a frente (indicaciones, vigilancia de neutrófilos, agranulocitosis, dosis y cinética) y tres tarjetas (eficacia solo abierta; suicidio fuera del TB; errores de fuente).

Discrepancias de fuente señaladas en las láminas:
- Indicaciones: la FDA reconoce la reducción de la conducta suicida recurrente en la esquizofrenia o el trastorno esquizoafectivo (InterSePT); la AEMPS no, y en cambio autoriza la psicosis en la enfermedad de Parkinson.
- Vigilancia de neutrófilos: FDA, semanal 6 meses, quincenal hasta el mes 12 y mensual; AEMPS, semanal 18 semanas, mensual hasta la 52, cada 12 semanas y anual tras 24 meses sin neutropenia. El recuadro de la FDA de 6/2025 ya no menciona el programa REMS (constatado en el texto de la ficha).
- InterSePT: 980 aleatorizados en el artículo; 956 tratados en la ficha FDA. Solo el 26,8 % era resistente; los criterios no incluían el trastorno bipolar.
- Cinética: unión a proteínas del 97 % y semivida de 4 a 66 h (FDA) frente al 95 % y de 6 a 26 h (AEMPS).
- Goodwin y Jamison (pág. 736) dan a la clorpromazina del ensayo de Barbini una dosis media de «3,10 mg/día» (310 mg/día en el artículo) y dicen que los grupos se igualaron «a las 4 semanas», en un ensayo de 3. En la pág. 727 describen un inicio de 25–50 mg cada 6 h hasta 1000 mg/día, frente a 12,5 mg/día y 300–800 mg/día en la pág. 813; ambas fichas fijan el máximo en 900 mg/día.
- Calabrese 1996: Goodwin y Jamison precisan 10 bipolares y 15 esquizoafectivos, como el resumen; la mejoría marcada en la YMRS (72 %) no se acompaña de la misma en la BPRS (32 %).

Otros cambios:
- Portada del cap. 14: veintidós láminas. Para que quepa el grupo «Clozapina» y los próximos, el mapa agrupa cada monografía de tres láminas en una sola línea con el intervalo de páginas (p. ej., 247–249); el litio conserva su lámina histórica aparte.
- La síntesis del cap. 14 no cambia, porque está llena.
- Resultado: **596 páginas**; contenido pp. 3–283, método p. 284, catálogo pp. 373–375, anexo pp. 376–596. Capítulo 14: pp. 228–251.

Pendiente tras el lote 16: brexpiprazol, ISRS por separado, bupropión y el resto del plan; la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 17 · Monografía del brexpiprazol (cap. 14) (1 dic. 2026)

Tres láminas nativas nuevas (`pages62.py`) y catorce referencias nuevas (`refs62.py`). P401–P409 se verificaron en PubMed el 1-dic-2026; Corponi 2019 ya era P276. N29 es la ficha técnica de Rxulti en CIMA (procedimiento centralizado; 26-jul-2018, renovación 26-may-2023); N30, la ficha de la FDA de Rexulti en DailyMed (NDA 205422; aprobación inicial 2015; revisión 4/2026, versión 26); N31, la carta de aprobación del suplemento S-009 (2023, agitación en el Alzheimer); N32 y N33, los resultados de los dos ensayos de fase 3 en la manía en ClinicalTrials.gov (NCT03257865 y NCT03259555). Goodwin y Jamison (2007) y Fountoulakis (2015) no mencionan el fármaco (búsqueda en el texto completo de ambos).

- **p. 250 · Brexpiprazol I: la evidencia, de la depresión mayor a la manía negativa.** Maeda 2014 (preclínico), BEACON y VECTOR (2015), los dos ensayos de Thase en la depresión mayor (2015), el modelo murino de manía (2017), Romeo 2018, los dos ensayos de fase 3 en la manía (cerrados en enero de 2019), el piloto abierto en la depresión bipolar (Brown 2019) y el ensayo en la agitación del Alzheimer (Lee 2023).
- **p. 251 · Brexpiprazol II: autorizaciones y discurso (2015–2026).** FDA 2015, 2023 (S-009) y 4/2026; EMA y AEMPS 2018 y 2023; discurso de revisiones fechadas (Maeda 2014, Romeo 2018, Corponi 2019) y la ausencia del fármaco en L13 y L14.
- **p. 252 · Brexpiprazol III: la ficha, el receptorama y tres lecturas.** Ficha de la FDA; receptorama con once Ki de la misma ficha (5-HT1A 0,12 nM a H1 19 nM); las dos fichas frente a frente y tres tarjetas (manía: dos ensayos negativos; depresión: solo un piloto; lecturas de fuente).

Discrepancias y hallazgos señalados en las láminas:
- Manía: los dos ensayos de fase 3 fueron negativos (YMRS −12,3 frente a −10,7, p = 0,10; −10,6 frente a −10,8, p = 0,88) con más acatisia (8,0 y 5,1 % frente a 2,4 y 1,2 %). No se localiza artículo en PubMed; la ficha FDA cita la manía bipolar solo como parte de la base de seguridad y la AEMPS no la menciona.
- Ninguna ficha advierte del viraje maníaco; en la FDA la palabra «mania» solo aparece en la base de seguridad y en la guía del paciente.
- Indicaciones: la FDA concede depresión mayor añadida, esquizofrenia desde los 13 años y agitación en el Alzheimer; la EMA, solo esquizofrenia. Corponi y cols. (2019) agrupan la indicación en la depresión mayor bajo «EMA y/o FDA».
- Depresión mayor (ficha FDA): diferencia en la MADRS de −3,2 con 2 mg y −2,0 con 3 mg; 1 mg no separó del placebo. La acatisia sube con la dosis (4, 7 y 14 % frente a 2 %).
- Ki: la FDA da valores; la AEMPS, intervalos (0,1–0,5 nM; 0,2–0,6 nM). M1: 67 % de inhibición a 10 µM (FDA); Ki > 1000 nM en el estudio preclínico.

Otros cambios:
- Portada del cap. 14: veinticinco láminas, con el grupo «Brexpiprazol» en una línea.
- Resultado: **602 páginas**; contenido pp. 3–286, método p. 287, catálogo pp. 379–381, anexo pp. 382–602. Capítulo 14: pp. 228–254.

Pendiente tras el lote 17: ISRS por separado, bupropión, clonidina, tamoxifeno/endoxifeno, pramipexol, levotiroxina/T3 y combinaciones frecuentes; la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 18 · Los ISRS por separado (cap. 14; pages63.py, refs63.py)

Tres láminas tras el brexpiprazol, con el patrón de las monografías anteriores:
- **ISRS I · evidencia** (p. 253): un carril 1980–2026 con catorce eventos, cada uno encabezado por el fármaco: Cohn 1989 (vía L13), Peet 1994, Amsterdam 1998 y 2010, Nemeroff 2001, Vieta 2002, olanzapina-fluoxetina 2003, Post 2006, Parker 2006, Schaffer 2006, STEP-BD 2007, EMBOLDEN II 2010, Viktorin 2014 y McGirr 2016.
- **ISRS II · autorizaciones y discurso** (p. 254): primeras aprobaciones de la FDA y de la AEMPS de los seis ISRS y de la combinación olanzapina-fluoxetina (FDA 2003; sin registro en CIMA); discurso de Gijsman 2004, Goodwin y Jamison 2007, Tondo 2010, Sidor 2011, ISBD 2013, NICE 2014, Fountoulakis 2015 y CANMAT/ISBD 2018.
- **ISRS III · fichas y viraje** (p. 255): las seis fichas frente a frente (tasa de manía o hipomanía de la FDA y frecuencia de la AEMPS), un gráfico de viraje por brazo en cinco ensayos aleatorizados y tres lecturas.

Referencias nuevas: P410–P418 (PubMed, 1-dic-2026), N34–N39 (fichas FDA de fluoxetina, paroxetina, sertralina, citalopram, escitalopram y fluvoxamina en DailyMed), N40 (olanzapina-fluoxetina, DailyMed) y N41 (las seis fichas españolas de CIMA).

Discrepancias y hallazgos señalados en las láminas:
- Las tasas de manía de las fichas FDA proceden de ensayos en la depresión unipolar y otros trastornos, con el TB excluido: fluoxetina 0,1 % (igual que el placebo), paroxetina ~1 % (placebo 0,3 %), sertralina 0,4 %, citalopram 0,1 %, escitalopram 1/715, fluvoxamina ~1 % (4 % en un ensayo pediátrico de TOC).
- Las seis fichas de la FDA piden cribar el TB antes de empezar; ninguna ficha española usa la palabra «bipolar» (la del citalopram habla de «enfermedad maníaco-depresiva»).
- El informe ISBD (2013) atribuye las cifras de viraje de 9 % (sertralina), 10 % (bupropión) y 29 % (venlafaxina) a un ensayo de 12 meses; Fountoulakis (L14, p. 549) y Post 2006 las sitúan en la fase aguda de 10 semanas.
- El informe ISBD cuenta 197 pacientes con placebo en STEP-BD; el artículo, 187.
- Goodwin y Jamison (tabla 19-8A, p. 775) llaman abierto al ensayo de Vieta 2002; el artículo lo describe como simple ciego.
- En L14, la tabla 16.4 da a la fluoxetina en monoterapia la nota A, mientras el texto (p. 540) llama no concluyentes los datos de fluoxetina y escitalopram.

Otros cambios:
- Portada del cap. 14: veintiocho láminas, con el grupo «ISRS» en una línea.
- Resultado: **608 páginas**; contenido pp. 3–289, método p. 290, catálogo pp. 385–387, anexo pp. 388–608. Capítulo 14: pp. 228–257.

Pendiente tras el lote 18: bupropión, clonidina, tamoxifeno/endoxifeno, pramipexol, levotiroxina/T3 y combinaciones frecuentes; la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 19 · Monografía del bupropión (cap. 14; pages64.py, refs64.py)

Tres láminas tras los ISRS:
- **Bupropión I · evidencia** (p. 256): trece eventos 1983–2023: Shopsin 1983, Haykal y Akiskal 1990, Fogelson 1992, Sachs 1994, Grossman 1999, McIntyre 2002, Erfurth 2002, Post 2006 y Leverich 2006, STEP-BD 2007, Sepede 2014, Li 2016 (metaanálisis) y Fakhri 2023.
- **Bupropión II · autorizaciones y discurso** (p. 257): FDA 1985; AEMPS Zyntabac 2000 (tabaquismo) y Elontril 2007 (depresión mayor); fichas vigentes; discurso de Haykal y Akiskal, Fogelson, Goodwin y Jamison, ISBD, Fountoulakis, Li y CANMAT/ISBD.
- **Bupropión III · fichas y viraje** (p. 258): FDA (Wellbutrin XL) frente a AEMPS (Elontril, Zyntabac); viraje en series y ensayos (0 a 54,5 %) y tres lecturas. No hay receptorama: ninguna ficha da afinidades.

Referencias nuevas: P419–P428 (PubMed, 1-dic-2026), N42 (Wellbutrin XL, DailyMed) y N43 (Elontril y Zyntabac, CIMA).

Discrepancias y hallazgos señalados:
- Solo la ficha española afirma que datos limitados con eutimizantes «sugieren una menor frecuencia de viraje a manía»; la de la FDA dice que no está aprobado en la depresión bipolar.
- La ficha de Wellbutrin XL fija el máximo en 300 mg en el apartado 5.3 y habla de limitar la dosis a 450 mg en los destacados.
- Goodwin y Jamison describen el ensayo de Sachs (1994) con 15 pacientes (p. 768); el artículo aleatorizó 19, cifra que ellos mismos recogen en la tabla 19-8A (p. 775).
- La supuesta ventaja en el viraje descansa en un piloto de 19 pacientes y en la comparación con la venlafaxina; frente a sertralina o placebo no vira menos, y el metaanálisis de Li (2016) no halla diferencia con otros antidepresivos.

Otros cambios:
- Portada del cap. 14: treinta y una láminas; grupo «Bupropión» en la primera columna y descripciones del mapa acortadas para que quepan.
- Resultado: **614 páginas**; contenido pp. 3–292, método p. 293, catálogo pp. 391–393, anexo pp. 394–614. Capítulo 14: pp. 228–260.

Pendiente tras el lote 19: clonidina, tamoxifeno/endoxifeno, pramipexol, levotiroxina/T3 y combinaciones frecuentes; la síntesis del cap. 14 necesitará una segunda página o reescribirse.

## Lote 20 · Monografía de la clonidina (1-dic-2026)

- pages65.py (clontime, clonguides, clonfile) y refs65.py (P429–P446, N44–N47), tras el bupropión en el cap. 14.
- Evidencia: series abiertas de 1980–1991, dos ensayos negativos frente a placebo (1989), dos cruzados perdidos frente a verapamilo y litio, un ensayo positivo añadido al litio (2022), dexmedetomidina sublingual en la agitación (2022) y la revisión de Singal (2023).
- Fichas: FDA clonidina LI (hipertensión) y LP (TDAH), Igalmi (agitación aguda; NDA 215390, PDUFA 5-abr-2022) y AEMPS Catapresan (1972; texto de 07/2013). Ninguna menciona la manía.
- Discrepancias señaladas: el resumen de Singal dice «valproato» donde el texto y el ensayo citado dicen verapamilo; Singal fecha en 1999 el estudio rumano de 1991; G&J (Box 14-3, p. 484) citan solo casos y abiertos como prueba de eficacia. CANMAT/ISBD 2018 no evalúa la clonidina.
- MAP14: nueva línea en la columna 2 y descripciones de la columna 2 acortadas a dos líneas. Portada: treinta y cuatro láminas.
- Resultado: 621 pp.; contenido 3–295, método 296, catálogo 398–400, anexo 401–621. Cap. 14: clonidina 259–261, orígenes 262, síntesis 263.

## Lote 21 · Trastorno límite, identidad y TOC (1-dic-2026)

Primer bloque de la integración del lote de 66 PDF que el autor añadió el 1-dic-2026 a «Bipolaridad y otras güías» (revisión en `/mnt/project-files/atlas/bipolaridad/revision_lote_2026-12-01.md`, propuesta §3.1–3.3).

- pages66.py y refs66.py (P447–P466, verificadas en PubMed el 1-dic-2026). Tres láminas nuevas en el cap. 5, tras «Bipolar II frente a trastorno límite» (p. 81):
  - **Límite frente a bipolar: los criterios DSM uno por uno** (p. 82): tablas 2 y 3 del texto completo de Bayes y Parker (2020): prevalencia de cada criterio en 53 pacientes con límite y 83 con bipolar, sensibilidad, especificidad, VPP, VPN y exactitud; plano sensibilidad–especificidad.
  - **Bipolar y límite: solapamiento, orden de aparición y coste** (p. 83): BRIDGE 2013 (9,3 % de límite; bipolaridad 72,6 % frente a 44,5 % con el especificador), rasgos frente a categoría (86,2 % y ≈20 %), edad de inicio (OR 0,91 por año), efecto de estado (H), escalera de clasificación de Bayes 2016 (81–84 → 88 → 92–95 %), DSM frente a juicio clínico (2017), desempleo (MIDAS 2012), revisión de 2024 y marco de Leichsenring (2024).
  - **TOC y trastorno bipolar: comorbilidad o síntoma del ánimo** (p. 84): prevalencias de 1947 a 2014 (revisión de Amerio y Ghaemi; Turín; NIMH; Boston pediátrico; Gotemburgo como contrapunto fechado) y validadores (curso episódico 75 % frente a 3 %, viraje con antidepresivo 39 % frente a 9 %, 8,9 frente a 4,1 episodios depresivos).
- Cap. 1, «Fenomenología diferencial y frontera con el trastorno límite» (p. 22, lámina replayada de la v3.15.1 p. 27): el tercio inferior vacío se llena con un panel sobre identidad y autoconcepto (Wright 2022), la hipótesis de MacKinnon y Pies (2006, H), la definición de 2024 y el límite como nodo histeriforme (Scotti-Muzzi 2026). La línea de fuentes de la lámina añade P456, P458, P459 y P457. `build_v40.py` admite añadidos a láminas replayadas (`P66.ADD_OLD`, por título; comprobado con un `assert`).
- Las tres láminas nuevas llevan `nofix`: sus remisiones ya salen en numeración v4.0.
- Portada del cap. 5: veinte láminas; tres líneas nuevas en «Diagnóstico diferencial».

Discrepancias y hallazgos señalados:
- En la tabla 3 de Bayes y Parker (2020), el VPP de la impulsividad (0,79) y el del vacío crónico (0,78) no cuadran con su sensibilidad, especificidad y prevalencias (cálculo del atlas: ≈0,57 y ≈0,73). Se reproducen las cifras impresas con [δ] y la comprobación en una tarjeta.
- Años: Wiley fecha los PDF por la publicación en línea; se citan con el año impreso (Bayes 2016, 2017 y 2020; Saunders 2021; Wright 2022, no 2021).
- BRIDGE: con los criterios DSM-IV-TR sin modificar, la diferencia de bipolaridad entre deprimidos con y sin límite no fue significativa (18,9 % frente a 15,8 %).

- Resultado: **628 páginas**; contenido pp. 3–298, método p. 299, catálogo pp. 405–407, anexo pp. 408–628. Capítulo 5: pp. 68–89.

Pendiente del mismo lote (propuesta §3.4–3.12): genealogía de la depresión mixta (cap. 4), curso del bipolar II y funcionamiento (cap. 6), historia familiar en la depresión unipolar (cap. 2), ciclación rápida, y alta en `indice_archivos_bipolaridad.tsv`.

## Lote 22 · Artículos del 2-dic-2026 (pages67.py, refs67.py)

Segundo lote de «Bipolaridad y otras güías» (2-dic-2026). Se integran todos los artículos de bipolaridad nuevos; los ya citados se reutilizan con su clave (Judd 2003 IJNP = P01, Akiskal 2000 = P06, Bauer 2008 = P11).

- refs67.py: P467–P500 (34 referencias verificadas en PubMed el 2-dic-2026; año impreso).
- Ocho láminas nuevas (`nofix`):
  - **Conversión e incidencia: registros, comunidad y juventud** (cap. 6, p. 106): registro finlandés 1996–2011 (P469), EDSP de Múnich (P470), COBY (P471), registro danés de predictores farmacológicos (P472) y Joyce (P512).
  - **Bipolar I frente a II: tiempo en cada polo, 2001–2025** (cap. 6, p. 108): autorregistro diario de la Stanley Foundation (P467), Jorvi Bipolar Study (P511), cronología de cortes y sustrato de recompensa (P541).
  - **Ciclación rápida y estación** (cap. 6, p. 118): concepto (P523, P11), venlafaxina frente a litio (P473), debate del litio (P149, P474, P524), estacionalidad en 1.702 pacientes (P475), adversidad infantil (P525) y desencadenantes (P537).
  - **Impulsividad rasgo** (cap. 8, p. 157): BIS-11 (P476, P477, P531, P532), agresión y sustancias (P479), mecanismos compartidos (P478, H).
  - **Sustancias en el bipolar** (cap. 8, p. 158): cifras basales 2000–2001 (P529, P530), sobrediagnóstico (P480), quetiapina en dependencia de cocaína (P481), sexo (P482). Cifras históricas, señaladas como tales.
  - **Lamotrigina y anticonvulsivos** (cap. 12, p. 225): metaanálisis de Haenen 2024 (P483), tres definiciones de eutimizante (P486, P487, P488), anticonvulsivos en 2005 (P484) y 1999 (P485), quetiapina combinada (P489), cariprazina (P544), Frye 2004 (P522).
  - **Litio: mortalidad, suicidio, prevención y riñón** (cap. 16, p. 301): Taiwán 2000–2016 (P490), diseño espejo de Roma (P491), revisiones de 2018 y 2000 (P492, P493), Maj 2003 y Rihmer 2002 (P494, P495), GLP-1 y riñón (P496, 2026).
  - **Personalidad y límite: desarrollo, eje II y fármacos** (cap. 5, p. 88): metarrevisión de 2022 (P497), brexpiprazol (P498, P499), Parker 2004 (P500), eje II en remisión (P526, P527), endofenotipo (P528, H).

## Lote 23 · Pendientes del lote 21 y del catálogo (pages68.py, refs68.py)

Todos los pendientes de la propuesta §3.4–3.12 del 1-dic y los artículos que solo estaban catalogados. Reutilizados: P63, P118, P120, P149 (Walden), P455.

- refs68.py: P501–P546 (46 referencias verificadas en PubMed el 2-dic-2026). Cassidy 2001b y Feldman-Naim 1998 no tienen DOI.
- Seis láminas nuevas (`nofix`):
  - **Lo mixto: definiciones de Kraepelin a 2008 y su curso** (cap. 4, p. 59): cronología de definiciones (P505, P501, P539, P510, P504, P502), episodios mixtos a lo largo del curso en el registro danés (P503; la línea de varones es esquemática, [δ]), personalidad y sexo (P506, P482) y editorial de Goodwin y Ghaemi (P540, opinión).
  - **Espectro y bipolaridad subumbral: historia familiar y propuestas** (cap. 2, p. 30): historia familiar e intentos (P518, P120), propuestas y objeciones 2005–2011 (P515, P519, P516, P517), prevalencia del espectro (P508).
  - **Depresión bipolar o unipolar: gradiente de gravedad y cribado** (cap. 5, p. 76): NESARC (P520, P521), entrevista para la hipomanía (P513), HIGH-SAD (P514), enfoque probabilístico (P63) y Frye (P522).
  - **Edad de inicio, edad avanzada y sexo** (cap. 9, p. 170): registro danés (P533), inicio precoz (P534), sexo (P482), curso mixto (P503), sustancias en mayores (P529); el capítulo 68 de Blazer en Principles and Practice of Geriatric Psychiatry (Wiley, 2002) se cita completo tras cotejar el PDF.
  - **Carga social: empleo, estudios e ingresos** (cap. 6, p. 131): cohorte danesa 1955–1990 (P536), MIDAS (P535, P455), BipolaR (P509).
  - **Biología del curso: poligenicidad, inflamación y sistemas dinámicos** (cap. 10, p. 185): Feng 2026 (P546), Halaris 2023 (P545), Scheffer 2024 (P543, H), recompensa en el bipolar II (P541).
- Mapas y portadas: caps. 2, 4, 5, 6, 8, 9, 10, 12 y 16 actualizados (once, diecisiete, veintidós, treinta y cinco, veintiuna, diez, once, dieciocho y diez láminas). En el cap. 8, el grupo «Sustancias» pasa a la columna izquierda del mapa. `_map2` compacta el espaciado cuando el mapa no cabe.
- Comprobación: sin solapamientos de texto ni desbordes en las 14 láminas nuevas (extracción de palabras con pdfplumber y revisión de las imágenes).
- Resultado: **658 páginas**; contenido pp. 3–312, método p. 313, catálogo pp. 435–437, anexo pp. 438–658.

## Lote 24 (2-dic-2026): guías, metaanálisis y task forces de la carpeta iCloud …/PDFs/Bipolar/

Seis láminas nuevas (pages69.py) y 26 referencias (refs69.py, P547–P572), verificadas en PubMed el 2-dic-2026:

- cap. 6 · `convmark`: conversión (Kessing 2017), cribado (Carvalho 2015), suicidio BP-II frente a BP-I (Dev 2024) y cognición en eutimia (Bora 2009).
- cap. 7 · `isbdtf`: consensos ISBD de nomenclatura del curso (Tohen 2009), estados mixtos (Swann 2013) y precursores (Faedda 2019).
- cap. 11 · `guide69`: serie WFSBP 2002–2018 y CINP-BD-2017 (cuatro partes) y CINP 2020; revisión psicosocial de guías (Ventriglio 2025).
- cap. 12 · `nma69`: metaanálisis en red de la manía (Kishi 2022) y de la depresión bipolar con antipsicóticos (Li 2024).
- cap. 14 · `lidose`: dosis-respuesta de la litemia por polaridad (Hsu 2022).
- cap. 16 · `trbd69`: definición CINP de la resistencia (2020), psicoestimulantes (Tsapakis 2021), fármacos reutilizados (Bartoli 2021) y pramipexol (Tundo 2023).

Mapas y portadas de los capítulos 6, 7, 11, 12, 14 y 16 actualizados. Resultado: 669 pp.

## Lote 24b (2-dic-2026): libro WPA de 2002

Referencia L15: Maj, Akiskal, López-Ibor y Sartorius (eds.), *Bipolar Disorder*, WPA Series vol. 5, Wiley, 2002. Dos láminas (pages70.py), con capítulo y página impresa en cada afirmación:

- cap. 2 · `wpa1`: límites del espectro (Akiskal, cap. 1, págs. 37–39, opinión de experto) y pronóstico (Marneros y Brieger, cap. 2, págs. 135–136).
- cap. 11 · `wpa2`: fármacos (Bowden, cap. 3, págs. 212–213), psicoterapias (Bauer, cap. 4, págs. 303–304), sexo y edad (Shulman y cols., cap. 5, págs. 386–387) y costes (Goldberg y Ernst, cap. 6, pág. 443).

`Bipolar spectrum atlas.pdf` (32 láminas en imagen) y `Espectro_M-D_WKL_v2_completisimo.html` son modelos propios del autor (23 subtipos, escala 0,25–7, ocho dimensiones sin datos); el autor decidió no incluirlos (2-dic-2026). Resultado: 671 pp.

## Lote 25 (2-dic-2026): lo que quedaba de iCloud

Cinco láminas nuevas (pages71.py) y 15 referencias (refs70.py, P573–P587), verificadas en PubMed el 2-dic-2026:

- cap. 6 · `cogbp`: bipolar I frente a II (Dittmann 2008; Simonsen 2008) y cognición y función (Depp 2012; Baune y Malhi 2015).
- cap. 9 · `isbd9`: grupo pediátrico de la ISBD (Goldstein 2017) con la revisión de validez de Youngstrom 2008, y grupo vascular (Goldstein 2020).
- cap. 13 · `metab4`: peso y metabolismo de asenapina, iloperidona, lurasidona y paliperidona (De Hert 2012).
- cap. 14 · `lithcirc`: cronotipo y ritmo (Melo 2017), respuesta al litio (McCarthy 2019) y metaanálisis de Xu 2021.
- cap. 14 · `cari`: cariprazina, ensayos de manía (Durgam 2015; Sachs 2015), metaanálisis (Pinto 2020) y mantenimiento negativo (McIntyre 2024).

Mapas y portadas de los capítulos 6, 9, 13 y 14 actualizados. Resultado: 679 pp.

## Lote 26 (2-dic-2026): monografía del tamoxifeno y del endoxifeno

Tres láminas nuevas en el cap. 14 tras la clonidina (pages72.py) y 21 referencias (refs72.py, P588–P606, N48–N49), verificadas el 2-dic-2026 en PubMed, PMC (tabla 13 de CANMAT 2018), DailyMed y CIMA:

- `tamtime` (p. 290): carril de la evidencia, del estudio preliminar del NIMH (Bebchuk 2000) a los cinco ensayos frente a placebo (Zarate 2007, Yildiz 2008, Amrollahi 2011, Kulkarni 2014, Fallah 2016), la espectroscopia de 2016, los metaanálisis (Talaei 2016, Palacios 2019), el endoxifeno frente a divalproato (Ahmad 2016 y 2021), la revisión de Carmassi 2021 y dos casos clínicos.
- `tamguides` (p. 291): fichas (AEMPS 2001 y 2026, FDA 11/2026, autorización india del endoxifeno según Gupta y Singh 2023) y discurso (Goodwin y Jamison, WFSBP 2009, CANMAT 2009, 2013 y 2018, Fountoulakis, Bartoli 2021, Joseph 2024).
- `tamfile` (p. 292): las dos fichas frente a frente, respuesta por brazo en tres ensayos y tres lecturas. Discrepancias señaladas: Fountoulakis (L14, p. 501) da como cambio total lo que el artículo de Yildiz da por semana; la ficha de la FDA da 0,17 frente a 0,4 en el sarcoma uterino, quizá errata de 0,04 [∆]. La ficha española pide evitar inhibidores potentes del CYP2D6 (paroxetina, fluoxetina, bupropión); la de la FDA no los nombra.

Mapa y subtítulo de la portada del cap. 14 actualizados (cuarenta láminas). Resultado: 687 pp. (tres láminas y cinco páginas de bibliografía).

## Lote 27 (2-dic-2026): monografía del pramipexol

Tres láminas nuevas en el cap. 14 tras el tamoxifeno (pages73.py) y 19 referencias (refs73.py, P607–P623, N50–N51), verificadas el 2-dic-2026 en PubMed, PMC (CANMAT 2018), DailyMed y CIMA:

- `pramtime` (p. 293): series (Goldberg 1999, Sporn 2000, Lattanzi 2002, El-Mallakh 2010), los dos ensayos de 2004 (Goldberg; Zarate, TB II), la PET de Mah 2011, los dos ensayos negativos en cognición (Burdick 2012; Van Meter 2021), los metaanálisis (Szmulewicz 2017; Tundo 2019 y 2023), PAX-BD 2025 con su evaluación económica y el registro sueco de 2026.
- `pramguides` (p. 294): fichas (EMA 1998 y 2008; FDA 07/2021 y 10/2025) y discurso (Goodwin y Jamison, pp. 752, 760 y 784; Dell'Osso y Ketter 2013; Fountoulakis; CANMAT 2018, tercera línea, nivel 3, en la depresión del TB I y del TB II; Bartoli 2021; PAX-BD).
- `pramfile` (p. 295): las dos fichas frente a frente, respuesta por brazo en tres ensayos y tres lecturas. Discrepancias señaladas: Goodwin y Jamison resumen el ensayo de Goldberg como añadido al litio (p. 760), pero se añadió a varios eutimizantes; el resumen de Van Meter dice que la MCCB «no mejoró más» con pramipexol y da p = 0,049 a favor del placebo [∆]. La ficha europea pide evitar los antipsicóticos concomitantes, mientras que en PAX-BD la hipomanía parecía menor con antipsicótico.

Mapa y subtítulo de la portada del cap. 14 actualizados (cuarenta y tres láminas). Resultado: 693 pp.

## Lote 28 (2-dic-2026): monografía de la hormona tiroidea

Tres láminas nuevas en el cap. 14 tras el pramipexol (pages74.py) y 19 referencias (refs74.py, P624–P638, N52–N55), verificadas el 2-dic-2026 en PubMed, PMC, DailyMed y CIMA:

- `thytime` (p. 296): de Stancer 1982 y Bauer y Whybrow 1990 (dosis suprafisiológicas en ciclación rápida) a Frye 1999, Bauer 2002, las PET de 2005 y 2016, la serie de T3 de Kelly 2009, el ECA de Stamm 2014, Parmentier 2018, Walshaw 2018 (T3 frente a placebo, negativo), Pilhatsch 2019 y las revisiones de 2022 (George, Seshadri, Roosen).
- `thyguides` (p. 297): fichas (Synthroid 02/2024, Cytomel 05/2026, Eutirox 07/2024; Triyodotironina Leo, no comercializada) y discurso (Goodwin y Jamison; guías).
- `thyfile` (p. 298): las fichas frente a frente, lo que mide cada estudio (Stamm 2014 en total y en mujeres; Kelly 2009) y tres lecturas. Discrepancias señaladas: Seshadri atribuye a Walshaw un beneficio solo en mujeres, pero el artículo declara que no pudo analizar por sexo; Goodwin y Jamison apoyan la T3 en la depresión aguda con ensayos de unipolares (L13, p. 786), mientras que el único ECA de T3 en el TB fue negativo.

Mapa y subtítulo de la portada del cap. 14 actualizados (cuarenta y seis láminas; descripciones acortadas y un nivel más de compactación en `_map2`). Resultado: 700 pp.

## Lote 29 (2-dic-2026): monografía de las combinaciones frecuentes

Tres láminas nuevas en el cap. 14 tras la hormona tiroidea (pages75.py) y 22 referencias (refs75.py, P639–P656, N56–N59), verificadas el 2-dic-2026 en PubMed, PMC (CANMAT 2018) y DailyMed; se reutilizan P91, P255, P256, P335, P352, P358, P359, P382, N7, N21, N26, N40, L13 y L14:

- `combtime` (p. 299): ensayos añadidos en la manía (Müller-Oerlinghausen 2000; Tohen 2002; Sachs 2002; Yatham 2003), olanzapina con fluoxetina (2003), mantenimiento (Tohen 2004; ensayos 126 y 127; Bowden 2010; Marcus 2011), BALANCE, STEP-BD, lurasidona añadida, CEQUEL y los metaanálisis de Smith 2007 y Ogawa 2014.
- `combguides` (p. 300): fichas de la FDA que nombran la combinación (olanzapina con fluoxetina, quetiapina 2004 y 2008, ziprasidona 2009, aripiprazol, asenapina, lurasidona, olanzapina y risperidona), práctica real (Weinstock 2014, Golden 2017, Lähteenvuo 2018, Wingård 2019, Fung 2019) y discurso (Lin 2006; Goodwin y Jamison, pp. 723, 839 y 844; Geoffroy 2012; Buoli 2014; Fountoulakis, p. 573; CANMAT 2018; consenso de la ASCP de 2026).
- `combfile` (p. 301): seis combinaciones frente a frente (ensayos, ficha FDA y CANMAT, lectura), episodios en mantenimiento por brazo en cinco ensayos y tres lecturas. Discrepancias señaladas: la ficha de la olanzapina dice que su uso añadido prolongado no se ha evaluado en ensayos controlados, pero hay un ECA de 18 meses positivo solo en la recaída sintomática; CANMAT pone litio con divalproato en segunda línea (nivel 3) y Goodwin y Jamison, con Freeman y Stoll, le atribuyen quizá el mejor perfil.

Mapa y subtítulo de la portada del cap. 14 actualizados (cuarenta y nueve láminas; trece monografías de tres láminas). Resultado: 708 pp. Con este lote quedan hechas las cuatro monografías pendientes del cap. 14.

## Lote 30 (2-dic-2026): errata del índice y primeras láminas de hueco grande

Se vuelven a medir los huecos sobre el PDF de 708 pp. (criterio del inventario: elemento más bajo del cuerpo, texto o gráfico): 14 láminas con hueco grande y 52 con hueco medio. Este lote rellena tres de las grandes con paneles en prosa completa (pages76.py, sin referencias nuevas; las añadidas se aplican por título, tanto a láminas replayadas como a láminas de función nueva):

- p. 29, «Espectro: epidemiología y carga depresiva»: cuánto mide el espectro según cómo se defina (Zúrich 1998, ampliado; MDQ; NCS-R en las lecturas de Kessler 2006 y Merikangas 2007), con el intervalo de 3,0–8,3 % y la advertencia sobre la fiabilidad de Goodwin y Jamison (L13, pp. 174–175). Discrepancia señalada: la misma muestra de la NCS-R da 1,4 % de subumbral en una lectura y 2,4 % en la otra.
- p. 126, «Funcionamiento, cognición y síntomas residuales en la eutimia»: lo que cuantifica la revisión de Gitlin y Miklowitz (P294, texto completo): recuperación sindrómica frente a funcional en la cohorte de Tohen 2000, varianza explicada por la depresión y la cognición, deterioro cognitivo en la eutimia, coste indirecto y efecto de las psicoterapias. Discrepancia señalada con las cifras que Goodwin y Jamison dan para la misma cohorte (L13, p. 142).
- p. 200, «Cuando los ensayos discrepan: cómo razona una guía»: tablas 1 y 2 de CANMAT/ISBD 2018 (P91) traducidas, con lo que la edición de 2018 añade (tamaños muestrales, datos administrativos, valoración separada de seguridad, tolerabilidad y viraje).

Errata corregida: el índice de la p. 2 ya no dice que el resto de monografías del cap. 14 esté en preparación; enumera las hechas. Resultado: 708 pp.

## Lote 31 (2-dic-2026): comorbilidad con fecha actualizada

p. 157, «Comorbilidad bipolar: alcohol y ansiedad, con su fecha»: panel nuevo con tres metaanálisis de 2015–2016 (refs76.py, P657–P659, verificados en PubMed el 2-dic-2026): trastornos por sustancias en encuestas de población (Hunt 2016, 9 encuestas) y en pacientes (Hunt 2016, 78 estudios) y ansiedad a lo largo de la vida (Pavlova 2015, 40 estudios), con las razones frente a la población general y lo que cambia respecto a las cifras de 2007 (L13). Discrepancia señalada: Mantere 2006 halla más ansiedad en el TB II, y el metaanálisis no encuentra diferencia entre subtipos. Resultado: 708 pp.

## Lote 32 (2-dic-2026): periparto y redes de metaanálisis

- p. 153, «Periparto: ventana, riesgo y vigilancia»: panel con tres estudios que fechan el riesgo (refs76.py, P660–P662, verificados en PubMed el 2-dic-2026): riesgo por embarazo y posparto en bipolar I, bipolar II y depresión recurrente (Di Florio 2013), recaída en la gestación al retirar o mantener el eutimizante (Viguera 2007) y días de más riesgo de ingreso tras el parto (Munk-Olsen 2006). Se aclara que el 66/23 % de P41 (posparto) y el 71 % de Viguera (gestación) son ventanas distintas.
- p. 222, «Metaanálisis en red: manía (2022) y depresión bipolar (2024)»: tabla de cinco redes por orden de publicación (P83, P86, P559, P84, P560; claves existentes) con lo que concluía la de 2011 y las discrepancias entre ellas (divalproato, lurasidona, antidepresivos como clase).

La bibliografía crece una página: 709 pp. (catálogo 486–488, anexo 489–709).

## Lote 33 (2-dic-2026): respuesta al litio y suicidio

Seis referencias nuevas (refs76.py, P663–P668, verificadas en PubMed el 2-dic-2026):

- p. 191, «Respuesta al litio y biomarcadores digitales»: agrupación familiar de la respuesta (Grof 2002: 67 % en familiares de respondedores frente a 35 %), perfil clínico del respondedor (Grof 2010) y carga poligénica de esquizofrenia en 2586 pacientes de ConLiGen (Amare 2018).
- p. 322, «Suicidio bipolar: mortalidad estandarizada y riesgo vital»: riesgo absoluto en el registro danés (Nordentoft 2011), razones de mortalidad por causa en 31 estudios (Hayes 2015) y tentativa a lo largo de la vida en 79 estudios (Dong 2019). Discrepancia señalada: el riesgo vital del 19 % de las series antiguas baja al 4,8–7,8 % en el registro, y la razón metaanalítica (14,4) queda por debajo del intervalo clásico de 15–22.

La bibliografía crece otra página: 710 pp. (catálogo 487–489, anexo 490–710).

## Lote 34 (2-dic-2026): genética del suicidio y carga metabólica

Cuatro referencias nuevas (refs76.py, P669–P672, verificadas en PubMed el 2-dic-2026):

- p. 323, «Genética del suicidio: gemelos y adopción»: agregación familiar del suicidio en la población sueca (Tidemalm 2011; hermanos OR 3,1, hijos 2,0, medio hermanos maternos 1,7) y primer GWAS grande de la tentativa en el PGC (Mullins 2019; tres loci sin replicar; la carga de depresión mayor explica un 0,24 % en el bipolar).
- p. 244, «Carga metabólica y endocrina comparada»: síndrome metabólico en 6983 pacientes bipolares (Vancampfort 2013; 37,3 %; 45,3 % con antipsicótico frente a 32,4 % sin él) y diabetes tipo 2 (Vancampfort 2015; 9,4 %, RR 1,98), con la advertencia de que el diseño transversal no permite atribuirlo solo al fármaco.

Resultado: 711 pp. (catálogo 488–490, anexo 491–711).

## Lote 35 (2-dic-2026): últimos huecos grandes

Siete referencias nuevas (refs76.py, P673–P679, verificadas en PubMed el 2-dic-2026):

- p. 31: ciclación rápida. Metaanálisis de 20 estudios clínicos de 1974–2002 (Kupka 2003) y revisión sistemática (Carvalho y colaboradores, con Fountoulakis, 2014), que la presentan como una fase del curso del trastorno y no como un subtipo estable.
- p. 55: estados mixtos. Implicaciones de la manía o hipomanía disfórica o mixta (McElroy 1992) y prevalencia de los rasgos mixtos DSM-5 en 17 estudios y 20 muestras de 2013–2020 (Na 2021).
- p. 241: efectos extrapiramidales de los antipsicóticos en el trastorno bipolar frente a la esquizofrenia, con números necesarios para dañar frente al placebo (Gao 2008).
- p. 251: hoja de seguimiento. Fiabilidad y validez del método prospectivo del gráfico vital (NIMH-LCM-p): 30 pacientes en 1997 (Denicoff) y 270 pacientes de cinco centros de la Stanley Foundation Bipolar Network en 2000.

Con este lote quedan rellenas las catorce láminas con hueco grande. Resultado: 712 pp. (catálogo 489–491, anexo 492–712).

## Lote 36 (2-dic-2026): primeros huecos medios, cap. 1

Seis referencias nuevas (refs76.py, P680–P685, verificadas en PubMed el 2-dic-2026):

- p. 16, «Fenomenología más allá de los criterios»: prevalencia de la catatonia en 74 estudios de 1935–2017 (Solmi 2018: 9,0 %; 23,9 % en TEC o con CPK alta; 20,7 % en muestras de menos de 100 pacientes frente a 2,3 % en las de más de 1000), para leer con cautela el 31 % de la manía, que procede de 61 ingresados.
- p. 17, «Manía: síntomas afectivos y cognitivos»: la serie de Duke de 316 ingresados, con manía pura frente a mixta (Cassidy 1998, P681), y el análisis factorial de 237 pacientes, con cinco factores independientes, un factor de disforia bimodal y ningún factor general de gravedad (P682).
- p. 20, «Depresión bipolar: síntomas somáticos y psicosis»: rasgos que inclinan hacia un curso bipolar según Forty 2008 (443 frente a 593) y Mitchell 2011 (246 frente a 120 familiares). Discrepancia señalada: hipersomnia en una muestra y despertar precoz en la otra.
- p. 21, «Vivencia y tiempo vivido en la depresión»: metaanálisis de 16 estudios (Thönes y Oberfeld 2015). El flujo subjetivo del tiempo es más lento (g = 0,66), pero los juicios de duración no difieren.

Cambio técnico: build_v40 aplica los añadidos solo cuando el título coincide en la cabecera de la página (y < 90), porque el índice de la p. 4 repetía el título de la p. 16.

Resultado: 713 pp. (catálogo 490–492, anexo 493–713).

## Lote 37 (2-dic-2026): huecos medios de los caps. 1, 2 y 4

Tres referencias nuevas (refs76.py, P686–P688, verificadas en PubMed el 2-dic-2026), más dos que ya estaban (P35, P196):

- p. 24, «Temperamentos afectivos»: metaanálisis de 26 estudios con el TEMPS (Solmi 2016, P687). Los temperamentos ciclotímico e irritable siguen el orden sanos < unipolar < bipolar, el hipertímico es mayor en los sanos, y el TDAH no difiere del trastorno bipolar.
- p. 32, «Bipolar I en la población»: metaanálisis de 25 estudios con 276 221 participantes (Clemente 2015, P688; bipolar I 1,06 %, bipolar II 1,57 %) frente a la encuesta de la OMS (P196; 0,6 % y 0,4 %). Discrepancia señalada en el tipo II.
- p. 33, «El espectro bipolar según Ghaemi»: el criterio C2 a la luz de la revisión de Baldessarini 2013 (P686). El viraje con antidepresivo afecta al 8,18 % en unos 2,4 años (3,42 % al año; 5,62 % en jóvenes frente a 1,26 % en adultos), con un riesgo 2,6 veces mayor que sin antidepresivo.
- p. 54, «Tres maneras de definir lo mixto»: frecuencia de cada síntoma maníaco en los 2811 episodios depresivos de BRIDGE-II-MIX (P35). Tres de los cuatro más frecuentes son los que el DSM-5 excluye por solapamiento.

Resultado: 714 pp. (catálogo 491–493, anexo 494–714).

## Lote 38 (2-dic-2026): huecos medios del cap. 4 (estados mixtos)

Cuatro referencias nuevas (refs76.py, P689–P692, verificadas en PubMed el 2-dic-2026):

- p. 59, «Estados mixtos: correlatos clínicos»: depresión mixta en 100 tentativas no violentas (Balázs 2006, P690). La sufrían el 63 % del total, el 90 % de las tentativas bipolares y el 62 % de las no bipolares. La irritabilidad y la agitación fueron los predictores más fuertes.
- p. 61, «Síntomas maníacos subumbrales en la depresión bipolar»: STEP-BD, 1380 pacientes (Goldberg 2009, P689). Dos tercios tenían síntomas maníacos concomitantes. Discrepancia con la serie pequeña sobre el síntoma más frecuente: distraibilidad frente a irritabilidad.
- p. 62, «Depresión mixta: el umbral cambia el diagnóstico»: 958 ingresados en Múnich con un umbral de dos síntomas (Sato 2003, P691).
- p. 65, «Estados mixtos: tratamiento»: ensayo de lurasidona en depresión unipolar con rasgos mixtos (Suppes 2016, P692): MADRS −20,5 frente a −13,0, con un tamaño del efecto de 0,80. Se señala que la mayoría de los autores trabajaban para el fabricante.

Resultado: 715 pp. (catálogo 492–494, anexo 495–715).

## Lote 39 (2-dic-2026): huecos medios de los caps. 4 y 5

Cuatro referencias nuevas (refs76.py, P693–P696, verificadas en PubMed el 2-dic-2026):

- p. 68, «Estados mixtos según Ghaemi»: revisión sistemática de 17 estudios con 19 198 pacientes (Vázquez 2018, P693). Con tres o más síntomas opuestos de cualquier tipo, el 35,2 % de las depresiones bipolares y el 23,8 % de las unipolares tenían rasgos mixtos. Discrepancia señalada con el 50–60 % que estima Ghaemi.
- p. 69, «Estados mixtos graves»: TEC en 197 mixtos graves y resistentes de Pisa (Medda 2015, P694), con remisión del 30,5 %, respuesta del 41,6 % y ausencia de respuesta del 27,9 %. Se advierte de un probable solapamiento con la muestra de P293.
- p. 80, «Predictores de bipolaridad, marcadores y bienestar»: proteína C reactiva en 27 estudios (Fernandes 2016, P695). Está elevada en la manía (g 0,87), en la depresión (0,67) y en la eutimia (0,65); no sirve para distinguir la depresión bipolar.
- p. 92, «Trastorno esquizoafectivo»: metaanálisis de 24 estudios con 3714 pacientes frente a la depresión unipolar y la esquizofrenia (Rink 2016, P696).

Resultado: 716 pp. (catálogo 493–495, anexo 496–716).

## Lote 40 (2-dic-2026): huecos medios del cap. 6 (curso)

Cuatro referencias nuevas (refs76.py, P697–P700, verificadas en PubMed el 2-dic-2026):

- p. 108, «Conversión, cribado, suicidio y cognición»: déficit cognitivo en el primer episodio, en 22 estudios (Bora y Pantelis 2015, P698). Frente a los sanos, d 0,26–0,80; la esquizofrenia de primer episodio rinde peor que el trastorno bipolar.
- p. 109, «Curso semanal a veinte años»: cohorte canadiense de 138 pacientes con gráfico vital durante tres años (Joffe 2004, P699). Discrepancia señalada con el NIMH: aquí los dos subtipos no difieren en el tiempo con síntomas depresivos.
- p. 111, «Episodios a diez años»: tentativas de suicidio en el bipolar I frente al II (Novick 2010, P700): 36,3 % frente a 32,4 %, OR 1,21, sin diferencia significativa. Concuerda con que el tipo II no es la forma leve.
- p. 121, «Riesgo de un nuevo episodio»: recurrencias a dos años en el STEP-BD (Perlis 2006, P697): 48,5 % en total, 34,7 % depresivas, y los síntomas residuales como predictor.

Resultado: 716 pp. (catálogo 493–495, anexo 496–716).

## Lote 41 (2-dic-2026): huecos medios de los caps. 6 y 7

Tres referencias nuevas (refs76.py, P701–P703, verificadas en PubMed el 2-dic-2026), más dos ya existentes (P666, P667):

- p. 124, «Viraje entre estados»: viraje tras la privación de sueño terapéutica en 206 depresiones bipolares (Colombo 1999, P701): 4,85 % a manía y 5,83 % a hipomanía. Discrepancia señalada con el «hasta 30 %» de la revisión.
- p. 132, «Resultado a largo plazo»: mortalidad de la cohorte de Zúrich a los 34–38 años (Angst 2002, P702). Los unipolares tuvieron más suicidios que los bipolares, y el tratamiento prolongado se asoció con menos suicidios.
- p. 133, «Carga social»: cotejo de las cifras discordantes de riesgo de suicidio con Hayes 2015 (14,4) y Nordentoft 2011 (7,77 % y 4,78 %). Se reescribe la frase de la tarjeta que decía que no se habían cotejado. El 30–60 de P136 no se sostiene.
- p. 137, «Descendencia de alto riesgo»: metaanálisis de 33 estudios de familias de alto riesgo (Rasic 2014, P703). El 32 % de los hijos desarrolla un trastorno grave al pasar de los 20 años, y los hijos de padres bipolares tienen más esquizofrenia (RR 6,42).

Resultado: 717 pp. (catálogo 494–496, anexo 497–717).

## Lote 42 (718 pp.)

Huecos medios de las pp. 138, 145, 146 y 147, con cuatro referencias nuevas (P704–P707, verificadas en PubMed el 2-dic-2026).

- p. 138 · «Pródromo dimensional en descendencia de riesgo»: panel con el metaanálisis de Van Meter y colaboradores (2016; P704). Pródromo de 27,1 ± 23,1 meses antes del primer episodio (11 estudios, n = 1078) frente a 1,0 ± 0,9 meses antes de una recurrencia (10 estudios, n = 1000). Concordancia con BIOS (P181).
- p. 145 · «Antidepresivos, activación y reclasificación»: registro del sur de Londres de Patel y colaboradores (2015; P706). Incidencia de manía o trastorno bipolar de 10,9 por 1000 personas-año en 21.012 adultos con depresión unipolar; ISRS HR 1,34 y venlafaxina HR 1,35. Límites del diseño.
- p. 146 · «Antidepresivos y ciclación rápida»: ensayo de retirada de STEP-BD (Ghaemi y colaboradores, 2010; P705). Con continuación, 1,29 frente a 0,42 episodios depresivos al año con y sin ciclación rápida. Se señala que el intervalo publicado de la diferencia no contiene la estimación puntual.
- p. 147 · «Duración del ensayo y depresión bipolar»: predictores de respuesta al placebo de Nierenberg y colaboradores (2015; P707). Respuesta del 55,1 % frente al 39,2 %, RR 1,29. La duración se asocia con la respuesta al placebo y con la separación fármaco-placebo; el resumen no da el sentido.

## Lote 43 (719 pp.)

Huecos medios de las pp. 160, 164, 168 y 173, con cuatro referencias nuevas (P708–P711, verificadas en PubMed el 2-dic-2026).

- p. 160 · «Rasgos límite elevados y trayectorias de consumo»: metaanálisis de Fornaro y colaboradores (2016; P708). Trastorno límite en el 21,6 % de los bipolares (37,7 % en el tipo II) y bipolaridad en el 18,5 % de los límites. Contraste entre diagnóstico y punto de corte de cuestionario (P188).
- p. 164 · «Estrés de minorías»: cohorte ABCD de Nagata y colaboradores (2025; P709). La discriminación percibida por orientación sexual precede a más síntomas maníacos (IRR 1,36). Son síntomas, no diagnósticos.
- p. 168 · «Infancia y adolescencia»: metaanálisis actualizado de Van Meter y colaboradores (2019; P710). Espectro bipolar 3,9 % frente al 1,8 % de 2011 (P93), bipolar I 0,6 %, sin aumento temporal; predictores de cifras altas.
- p. 173 · «Edad avanzada»: revisión del grupo de trabajo de la ISBD (Nunes y colaboradores, 2026; P711). Discrepancia fechada entre la diana de GERI-BD (0,80–0,99, 2017) y el intervalo de 0,82–1,00 mmol/L asociado con más efectos adversos en mayores.

## Lote 44 (719 pp.)

Huecos medios de las pp. 176, 177, 181 y 182, con cuatro referencias nuevas (P712–P715, verificadas en PubMed el 2-dic-2026).

- p. 176 · «Embarazo y lactancia»: cohorte de Medicaid de Patorno y colaboradores (2017; P712). Malformaciones cardiacas con RR 1,65 [1,02–2,68] tras litio en el primer trimestre y gradiente por dosis (más de 900 mg/d: 3,22). Discrepancia con P95, que no halló diferencia cardiaca significativa.
- p. 177 · «Comorbilidad médica y carga metabólica»: metaanálisis cardiovascular de Correll y colaboradores (2017; P713) en 3,2 millones de pacientes con trastorno mental grave. Se precisa qué parte del resumen corresponde específicamente al trastorno bipolar (muerte cardiovascular).
- p. 181 · «Heredabilidad y arquitectura genética»: heredabilidad del 60,4 % con gemelos suecos (Johansson y colaboradores, 2019; P714). Concuerda con el 58 % familiar de P104.
- p. 182 · «Gemelos y adopción»: gemelos finlandeses de Kieseppä y colaboradores (2004; P715). Concordancia por probando de 0,43 frente a 0,06 y heredabilidad de 0,93, comparadas con las medias de la tabla 13–3 de L13.

## Lote 45 (720 pp.)

Huecos medios de las pp. 185, 187, 189 y 199, con cuatro referencias nuevas (P716–P719, verificadas en PubMed el 2-dic-2026).

- p. 185 · «Genética compartida y neuroimagen»: volúmenes subcorticales en ENIGMA (Hibar y colaboradores, 2016; P716), con 1710 bipolares y 2594 controles. Ventrículos mayores (|d| 0,26), hipocampo (0,23) y tálamo (0,15) menores; sin diferencias entre el tipo II y los controles. Se señala la incoherencia del signo de d en el resumen.
- p. 187 · «Marcadores en investigación»: datos de móvil de Faurholt-Jepsen y colaboradores (2025; P717). La inestabilidad del ánimo no separó el trastorno bipolar de la depresión unipolar; el nivel de actividad, sí. Contraste con Mood Zoom (P297).
- p. 189 · «Marco transdiagnóstico»: metaanálisis de citocinas de Goldsmith y colaboradores (2016; P718). IL-6, TNF-α, sIL-2R e IL-1RA elevadas en fase aguda en los tres diagnósticos.
- p. 199 · «Cómo leer la evidencia farmacológica»: factores que modifican la respuesta al placebo en 38 ECA de manía (Yildiz y colaboradores, 2011; P719).

## Lote 46 (721 pp.)

Huecos medios de las pp. 205, 206, 217 y 220, con cuatro referencias nuevas (P720–P723, verificadas en PubMed el 2-dic-2026).

- p. 205 · «Guías WFSBP y CINP»: valoración AGREE II de 14 guías de 2003–2014 (Castellani y colaboradores, 2015; P720). Seis recomendadas, dos con modificaciones y seis no recomendadas; rigor medio del 46,8 %.
- p. 206 · «WPA 2002»: coste del trastorno bipolar I en EE. UU. en 2015 (Cloutier y colaboradores, 2018; P721). Total de 202.100 millones de dólares y exceso de 119.800 millones (cuidado 36 %, asistencia directa 21 %, desempleo 20 %). Se compara con el 17/83 % citado en 2002.
- p. 217 · «Manía aguda: ensayos frente a placebo»: respuesta al placebo del 31,2 % en 21 ensayos de 1991–2005 (Sysko y Walsh, 2007; P722), frente al ≈ 25 % de la figura de L13.
- p. 220 · «Depresión bipolar: ensayos frente a placebo y litio»: metaanálisis de tratamientos múltiples de Taylor y colaboradores (2014; P723), con 29 ECA. Discrepancia fechada sobre la lamotrigina respecto a la tabla 19–1 de L13.

## Lote 47 (722 pp.)

Huecos medios de las pp. 228, 229, 243 y 250, con cuatro referencias nuevas (P724–P727, verificadas en PubMed el 2-dic-2026).

- p. 228 · «Mantenimiento: tiempo hasta la recaída y NNT»: metaanálisis de antipsicóticos de segunda generación en mantenimiento (Lindström y colaboradores, 2017; P724). RR de recaída con quetiapina 0,38, ziprasidona 0,62 y aripiprazol 0,65 añadidos. Diseño enriquecido en 13 de los 15 ECA.
- p. 229 · «Profilaxis: ensayos frente a placebo»: cohorte británica de Hayes y colaboradores (2016; P725). El litio fue la monoterapia más duradera (75 % de fracasos a los 2,05 años, frente a 0,76–1,13 con los demás). Concordancia con la tabla de 2007.
- p. 243 · «Antipsicóticos en depresión bipolar»: red bayesiana de la lurasidona (Ostacher y colaboradores, 2018; P726). Se indican las afiliaciones de los autores según PubMed.
- p. 250 · «Fichas sintéticas · 2»: revisión Cochrane del aripiprazol en la manía (Brown y colaboradores, 2013; P727). Diferencia modesta a 3 semanas, que no se mantiene a 6; más anticolinérgicos y más acatisia.

## Lote 48 (723 pp.)

Últimos huecos medios, en las pp. 257, 326, 327 y 331, con cuatro referencias nuevas (P728–P731, verificadas en PubMed el 2-dic-2026). Con este lote se completan los huecos medios.

- p. 257 · «Litemia y prevención: depresión frente a manía (2022)»: tabla de litemias de mantenimiento del grupo de trabajo ISBD/IGSLI (Nolen y colaboradores, 2019; P728). Estándar de 0,60–0,80 mmol/L, con ajustes por respuesta, tolerancia y edad. Los tramos para mayores de 80 años no alcanzaron consenso. Concordancia con el metaanálisis de Hsu (P561).
- p. 326 · «Litio: mortalidad, suicidio, prevención y riñón»: registro danés de 1995–1999 (Kessing y colaboradores, 2005; P729). Razón de tasas de suicidio de 0,44 con dos o más compras frente a una sola. Se compara con la cohorte taiwanesa (0,39) y se remite al ECA de 2022 (P101, p. 324).
- p. 327 · «Litio: siete afirmaciones contra los mitos y un Delphi»: tendencias de prescripción en visitas por trastorno bipolar en EE. UU., 1997–2016 (Rhee y colaboradores, 2020; P730). Estabilizadores del 62,3 al 26,4 %, antipsicóticos del 12,4 al 51,4 %.
- p. 331 · «Adherencia, ciclación rápida histórica e instrumentos»: metaanálisis de 35 estudios observacionales sobre la no adherencia (Semahegn y colaboradores, 2020; P731). Trastorno bipolar 44 %, depresión mayor 50 %, esquizofrenia 56 %.

## Lote 49 (723 pp.)

Nuevo nivel de evidencia N7 (preclínico), decidido por el autor el 2-dic-2026.

- Escala de niveles de las síntesis de capítulo: N1 guía · N2 metaanálisis o RS · N3 ensayo · N4 cohorte, transversal o post hoc · N5 serie o abierto · N6 experto o consenso · N7 preclínico (en animales, in vitro o en tejido humano fuera del paciente).
- p. 303 (síntesis del cap. 14): el agonismo 5-HT1A de la asenapina (P324–P327: electrofisiología de rata, natación forzada y membranas de cerebro humano) pasa de N5 a N7. No había otros datos preclínicos etiquetados con nivel; el modelo animal del viraje (p. 70) es una hipótesis de autor y sigue en N6.
- Cabecera de las 18 síntesis de capítulo: «nivel de evidencia (plan, sección 6)» pasa a «nivel de evidencia (N1–N7, véase la p. 338)».
- p. 338 (método): leyenda de la escala N1–N7, con la aclaración de que las claves de nivel no son las claves N## de fuente normativa.

## Lote 50 (724 pp.)

- **Cap. 8 reordenado** en torno a la regla de Fountoulakis (2008): nueva lámina de apertura de antidepresivos (p. 145) con las cuatro afirmaciones de P206, los datos fechados que las contrastan y el remite a cada lámina; el resto del bloque sigue el orden viraje → activación → cursos → ciclación → cifras fechadas → duración del ensayo.
- **Polaridad predominante:** en el cap. 12, la lámina de Fountoulakis 2014 sobre mantenimiento pasa junto a la brújula preventiva; brújula (cap. 12) y polaridad predominante (cap. 6) se remiten mutuamente.
- **Niveles de evidencia E1–E7** (antes N1–N7), para no confundirlos con las claves normativas N1–N60. Leyenda y regla en la p. 339: una cifra tomada de un manual lleva el nivel del estudio primario; el juicio del propio manual, E6.
- **Revisión de portadas y síntesis** (REVISION_portadas_y_sintesis_v4_0.md, puntos 2–22 y 25–28): lamotrigina a «Propuesta» con la discrepancia; litio y suicidio (P100 como E2, con población e IC; nota del cap. 14 y portada del cap. 16); comorbilidad del cap. 8 con P657–P659 y P671; P39 con confusión por indicación y P84 en «Abierto»; lumateperona/lurasidona (P232, P692); razón 39:1 de síntomas [∆]; P01 frente a P699; Kupka (P675) E2; malformaciones cardiacas (P712); P710 y P711; P334 E2 y Schou/Baastrup E5; modelo de dianas y P185 E7; Perlick E6; P689, P184 y P117 recolocados; redes P559/P84 y lectura de P90; P674 y P693; P703/P704 y P688; Hayes 2015 (P666) y Nordentoft 2011 (P667); definición de estabilizador de L01 (2008, cap. 7: la simple, profiláctica) cotejada en el libro; recomendación de Ghaemi cotejada en L03 (cap. 19: depresión bipolar aguda), con los ensayos negativos.
- Pendientes: punto 23 (reorientar la portada y la síntesis del cap. 14 a sus monografías) y punto 24 (rótulos del apéndice y del cap. 3).

## Lote 51 (727 pp.)

- **Dos libros nuevos en la bibliografía:** L16, Maj y Sartorius (eds.), *Depressive Disorders*, 2.ª ed., WPA 2002 (cap. 1 y comentarios de Angst, Coryell, Akiskal y Zisook); L17, Phelps, *A Spectrum Approach to Mood Disorders*, Norton 2016 (opinión de experto, citado por capítulo).
- **Tres láminas nuevas:** p. 32 (cap. 2), «WPA 2002: depresión, dimensiones y bipolaridad blanda»; p. 77 (cap. 5), «Phelps (2016): la cuña de la hipomanía y el índice de bipolaridad»; p. 205 (cap. 11), «Tratar el espectro medio según Phelps (2016)». Aiken 2015 (validación del índice) y Bschor 2003 (litio añadido) se citan a través de L17, sin cotejo con el original.
- **Punto 23:** portada y síntesis del cap. 14 reorientadas a sus monografías (asenapina; la quetiapina como único fármaco con ensayos positivos en las tres fases; «usar no es haber probado»: oxcarbazepina, clozapina, tamoxifeno, pramipexol, tiroides).
- **Punto 24:** los rótulos de columna de la síntesis del apéndice pasan a «Cotejado / Contexto y criterios / Retirado o corregido»; la del cap. 3 advierte que su «Establecido» incluye hechos documentales.
- L01 (Ghaemi, *Mood Disorders*) fechado en 2008 en la tabla de estabilizadores.

## Lote 52 (728 pp.)

- **Dos artículos sobre el litio** que el usuario añadió el 2-dic-2026, leídos en el texto completo de PMC: P732, Tondo et al. (IGSLi), «Clinical use of lithium salts», Int J Bipolar Disord 2019;7:16 (consenso de expertos, E6); P733, Kessing, «Why is lithium [not] the drug of choice…», Int J Bipolar Disord 2024;12:3 (revisión narrativa, E6). El tercero (Sampogna 2025, Delphi) ya era P303.
- **Lámina nueva p. 265** (cap. 14, monografía del litio): «El litio en la práctica: IGSLi (2019) y Kessing (2024)». Dosificación por litemia, analíticas, retirada lenta, caída del uso y su recuperación con atención especializada, y lectura del atlas (dianas discrepantes: 0,5–1,0 frente a 0,6–0,8; ensayos de quetiapina enriquecidos). Los datos de Tondo 1998, Tondo 2017 y Lauterbach 2008 se citan a través de P732. Precisión: de los «dos modelos» de Kessing, uno es neerlandés (encuesta, 70,6 %) y otro danés (ensayo de Copenhague, 59,9 % frente a 32,4 %; FACT-Bipolar, 35 % → 70 %, datos preliminares).
- Portada del cap. 14: cincuenta láminas, litio siete; el mapa agrupa 262–265.

## Lote 53 (729 pp.)

- **Los dos trabajos de Ghaemi que aportó el usuario ya tenían clave:** P202 (Ghaemi, Sachs y Goodwin, World J Biol Psychiatry 2000) y P264 (Ghaemi et al., guía diagnóstica de la ISBD, Bipolar Disord 2008). P202 ya se usaba en las pp. 84 y en el cap. 8; P264 solo figuraba en la p. 46 y en las lecturas.
- **Lámina nueva p. 82** (cap. 5): «La guía diagnóstica de la ISBD (2008)». Tabla 1 completa (validadores por subtipo, consenso y disenso), propuestas de definición (hipomanía de 2 días e hipomanía mixta, polaridad predominante, ciclación rápida, supresión del esquizoafectivo, bipolar no especificado con signos), rasgos de bipolaridad en la depresión y DIGFAST (P202), con el contraste con el DSM-5.
- SHIFT_AT = [32, 76, 80, 145, 202]. Portada del cap. 5: veinticuatro láminas.

## Lote 54 (736 pp.)

- **Monografía del valproato** (cap. 14, pp. 268–270), primera de las siete monografías clásicas del plan. Once artículos nuevos (P734–P744: Pope 1991, Bowden 2006 ER, Tohen 2002 y 2008, Wagner 2009, Bond 2010, Cipriani Cochrane 2013, NEAD 2013, Christensen 2013, EURAP 2018, Hirschfeld 2010), con metadatos verificados en PubMed y usados por su resumen; cinco documentos regulatorios (N60–N64: ficha de Depakote en DailyMed, versión de 31-mar-2026; EMA 2014, 2018 y 2024; Drugs@FDA 2003 y 2009).
- p. 268, «De Pope (1991) a EURAP (2018)»: carril de ensayos y revisiones (eje 1990–2026) y carril de cohortes (NEAD, Dinamarca, Suecia, Reino Unido, EURAP).
- p. 269, «Autorizaciones, guías y discurso (2003–2026)»: FDA, EMA, AEMPS (vía D02) y CANMAT, separados del discurso de Goodwin y Jamison (2007) y Fountoulakis (2015), con su página.
- p. 270, «La ficha, los niveles y tres discrepancias»: tabla de la ficha de la FDA, bandas de niveles con los umbrales de trombocitopenia (110/135 µg/mL) y la fracción libre, las dos fichas frente a frente (FDA y AEMPS según D02) y tres tarjetas: antimaníaco con ensayos fallidos, prevención sin objetivo principal y cifras de Pope que no casan entre manuales.
- No consta con fuente primaria el año exacto de la aprobación de Depakote en la manía; se usa la revisión de la FDA de 2003 (N64).
- Portada del cap. 14: cincuenta y tres láminas, catorce monografías. El mapa de doble columna admite un último grado de compactación (pages46).
- `lane` (pages57) acepta un desplazamiento fijado a mano por evento, para evitar guías que crucen otras cajas.

## Lote 55 · monografía de la carbamazepina (2-dic-2026)

- Tres láminas nuevas en el capítulo 14, tras el valproato (pp. 271–273): CARBAMAZEPINA I (evidencia 1973–2026, dos carriles),
  II (autorizaciones y guías 2004–2026, columnas fijas; discurso de G&J y Fountoulakis) y III (ficha FDA de Equetro,
  autoinducción y niveles, fichas FDA/AEMPS frente a frente, tres discrepancias).
- refs78: P745–P759 (verificadas en PubMed) y N65 (Equetro, NDA 21-710, ficha S-018) y N66 (Tegretol, CIMA).
- Post 1987 y Denicoff 1997 figuran «citados en L13/L14»; posiciones de NICE, VA/DoD e IPS, «según D03».
- Portada del cap. 14: entrada nueva en el mapa, recuento a cincuenta y seis láminas y quince monografías; títulos de la
  segunda columna acortados a una línea.
- 742 pp.; contenido 3–349.

## Lote 56 · monografía de la olanzapina y la OFC (3-dic-2026)

- Tres láminas nuevas en el capítulo 14, tras la carbamazepina (pp. 274–276): OLANZAPINA I (evidencia 1999–2026; carriles
  de manía y de prevención, depresión y OFC, con columnas fijas), II (autorizaciones y guías 1996–2026; discurso de G&J
  en dos columnas y de Fountoulakis) y III (ficha FDA de Zyprexa, peso en la ficha y en los ensayos, la OFC en EE. UU. y
  en España, tres discrepancias: retirada frente a prevención, una semana o tres en Tohen 1999, financiador y dosis).
- refs79: P760–P775 (verificadas en PubMed) y N67 (historial de Zyprexa, NDA 20-592) y N68 (Symbyax, NDA 21-520).
  Reutiliza P255, P347, P640, P643, P736, P744, P84, P91, N40, N56 y D07.
- Vieta 2012 (P772): las cifras de la rama de olanzapina proceden de Fountoulakis (L14, pág. 562); el resumen solo da la
  risperidona inyectable.
- Portada del cap. 14: entrada nueva en la segunda columna; brexpiprazol y cariprazina comparten grupo para que quepa la
  síntesis; recuento a cincuenta y nueve láminas y dieciséis monografías.
- 749 pp.; contenido 3–352.

## Lote 57 · Dörr Zegers 2011, fenomenología de la intersubjetividad (3-dic-2026)

- refs80: P776, Dörr Zegers O. Salud Mental 2011;34(6):507-15 (SciELO México; no indexado en PubMed). Leído en el PDF.
- p. 21 (Vivencia y tiempo vivido): la tarjeta «Depresión y empatía» añade la lectura husserliana de la depresión
  psicótica: en el autorreproche el futuro invade el pasado y en la idea delirante lo posible se vive como ya ocurrido.
- p. 16 (Fenomenología más allá de los criterios): la tarjeta «Manía delirante y catatónica» añade la pérdida de la
  distancia social como fallo de la «apresentación», con el ejemplo de Binswanger de la paciente y el organista.
- Etiquetas de cabecera de ambas láminas actualizadas. 749 pp.; contenido 3–352.

## Lote 58 · monográfico J Affect Disord 2005;84(2–3) de Akiskal (3-dic-2026)

- refs81: P777–P790, catorce artículos del monográfico no citados hasta ahora (verificados en PubMed; leídos en la copia
  del número completo). Akiskal 2005, «The dark side of bipolarity» (107–115), sigue sin clave propia: las menciones
  «Akiskal 2005» del atlas no remiten a él por PMID.
- Lámina nueva jaddx (cap. 5, p. 83, tras la guía de la ISBD): cuántos «unipolares» resultan bipolares según el criterio
  (Rybakowski, Smith, Dilsaver, Sharma), signos que orientan al tipo II (Hantouche, labilidad de Benazzi, migraña de
  Oedegaard, «regla de tres» y «signo rojo» de Akiskal) y depresión mixta (Sato, Biondi, irritable-hostil, adolescentes de
  Dilsaver). La lectura del atlas descarta la conducta homosexual como indicio, que el propio Akiskal no da por probada.
- Lámina nueva jadtrd (cap. 16, p. 335, tras la definición CINP): Sharma (diátesis bipolar en la resistencia), EPIDEP
  (eutimizante añadido; discrepancia entre el resumen y la tabla 2 sobre el perfil «activado»), lamotrigina en
  temperamento ciclotímico-distímico y ACID.
- Portadas: entradas nuevas en los mapas de los caps. 5 y 16; recuentos a veinticinco y catorce láminas; título de la
  idea 3 del cap. 16 acortado (se montaba sobre su pastilla). SHIFT_AT suma un segundo 80 por la lámina del cap. 5.
- 754 pp.; contenido 3–354.

## Lote 59 · monografía de la lurasidona (3-dic-2026)

- refs82: P791–P803 (verificados en PubMed el 3-dic-2026) y N69 (Drugs@FDA, NDA 200603: aprobación de 2010, suplementos
  S-010/S-011 de 2013 con sus requisitos pediátricos y revisiones del S-029 pediátrico, fecha objetivo 5-mar-2018).
- luratime (p. 278): depresión aguda (PREVAIL 2, los dos ensayos añadidos, Kato 2020, post hoc de mixtos, mayores,
  recuperación y ciclación rápida, redes y dosis-respuesta) y largo plazo (mantenimiento de Calabrese 2017, pediatría a 6
  semanas y a 2 años, mayores, Japón, síndrome metabólico, depresión unipolar mixta). Lectura fechada en tres tarjetas:
  2013–2014, 2015–2021 y 2023–2026.
- luraguides (p. 279): FDA, NICE, CANMAT 2018/2021/2023, VA/DoD 2023, IPS 2025, KMAP-BP 2026 y AEMPS; revisión FDA de 2013 y
  metaanálisis; tabla de cada guía por fase.
- lurafile (p. 280): ficha FDA de fuente única (N59), ventaja frente a placebo en MADRS por ensayo y subgrupo, Latuda en EE.
  UU. y en España (sal frente a base; uso fuera de ficha en el TB) y tres discrepancias: los dos ensayos añadidos, más dosis
  no es más eficacia y un mantenimiento no demostrado.
- Portada del cap. 14: el mapa se reorganiza por familias (antiepilépticos, otros mecanismos, antipsicóticos,
  antidepresivos) para que quepan esta y las próximas monografías; recuento a sesenta y dos láminas y diecisiete
  monografías.
- 759 pp.; contenido 3–357.

## Lote 60 (3-dic-2026) · monografía del aripiprazol

- pages82.py: tres láminas tras la lurasidona (pp. 281–283). ARIPIPRAZOL I, carriles «Manía aguda» (Keck 2003, Vieta 2005, Sachs 2006, Vieta 2008, Young 2009, Keck 2009, Findling 2009, El Mallakh 2010, Cochrane 2013, Meduri 2016) y «Prevención y depresión» (Keck 2006 y 2007, Thase 2008, Marcus 2011, Tsai 2011, Carlson 2012, EMA 2014, Calabrese 2017, red de 2021). ARIPIPRAZOL II, autorizaciones (FDA 2002–2017, EMA, AEMPS) y guías (NICE, CANMAT 2023, VA/DoD 2023, IPS 2025), lectura de Goodwin y Jamison (pp. 709, 741, 838) y Fountoulakis (pp. 494–495, 538, 562), y tabla por fase. ARIPIPRAZOL III, ficha FDA/AEMPS, recaídas en los cuatro ensayos de retirada, Abilify a uno y otro lado del Atlántico y tres discrepancias.
- refs83.py: P804–P818 (PubMed, 3-dic-2026) y N70 (Drugs@FDA, NDA 21-436 y 202971).
- Portada del cap. 14: «Aripiprazol: manía, no depresión» en Antipsicóticos; «Sesenta y cinco láminas … dieciocho monografías». 766 pp.; contenido 3–360.

## Lote 61 (3-dic-2026) · monografía de la risperidona

- pages83.py: tres láminas tras el aripiprazol (pp. 284–286). RISPERIDONA I, carriles «Manía aguda» (Segal 1998, Sachs 2002, Yatham 2003, Hirschfeld 2004, Smulevich 2005, Khanna 2005 y Gopal 2005, Cochrane 2006, Haas 2009, Cipriani 2011, TEAM 2012) y «Prevención y depresión» (Bowden 2004, Shelton y Stahl 2004, Cochrane de largo plazo 2006, Macfadden 2009, Quiroz 2010, Vieta 2012, Fornaro 2026). RISPERIDONA II, autorizaciones (cartas FDA de 2003 y 2009, etiquetado de 2007, Uzedy 2025, AEMPS) y guías, lectura de Goodwin y Jamison (pp. 740, 836) y Fountoulakis (pp. 495–496, 548, 564) y tabla por fase. RISPERIDONA III, ficha, descenso de la YMRS por ensayo, Risperdal a uno y otro lado del Atlántico y tres discrepancias (el placebo en la India; el mantenimiento prometido en 2003; previene la manía, no la depresión).
- refs84.py: P819–P830 (PubMed, 3-dic-2026) y N71 (Drugs@FDA: cartas del 4-dic-2003 y del 15-may-2009).
- Portada del cap. 14: «Risperidona: manía y depósito»; «Sesenta y ocho láminas … diecinueve monografías». 771 pp.; contenido 3–363.

## Lote 62 (3-dic-2026) · monografía de la venlafaxina

- pages84.py: tres láminas tras la risperidona (pp. 287–289). VENLAFAXINA I, carriles «Depresión del TB II en monoterapia» (Amsterdam 1998 y 2000, ensayo abierto frente a litio de 2008 y sus análisis de 2009 y 2010, continuación de 2015, ensayo doble ciego de 2016 y sus análisis de 2016–2018, Fakhri 2023) y «Viraje: uso añadido y práctica» (Vieta 2002, Post y Leverich 2006, Tak y Stevens 2013, Patel 2015, Bohlken 2021). VENLAFAXINA II, fichas (FDA 1999 y 2023, AEMPS 1999 y 2024) y guías (ISBD 2013, CANMAT/ISBD 2018), lectura de Goodwin y Jamison (pp. 756, 768, 769) y Fountoulakis (pp. 404, 591, 646, 651) y tabla por fase. VENLAFAXINA III, ficha, viraje por brazo, la venlafaxina a uno y otro lado del Atlántico y tres discrepancias (un solo grupo para el TB II; vira añadida, no sola en el TB II; mejor HAM-D, misma calidad de vida).
- refs85.py: P831–P842 (PubMed, 3-dic-2026), N72 (Effexor XR, Drugs@FDA y DailyMed) y N73 (Vandral retard, CIMA).
- Portada del cap. 14: «Venlafaxina: TB II y viraje» en Antidepresivos; «Combinaciones» pasa a la columna izquierda del mapa; «Setenta y una láminas … veinte monografías». 777 pp.; contenido 3–366.

## Lote 63 (3-dic-2026) · capítulo 3: neuroprogresión e hipótesis dopaminérgica

- 780 pp.; contenido 3–368. Dos láminas nuevas (pages85, refs86: P843–P845) entre la activación conductual y la matriz:
  - p. 51 «Neuroprogresión y estadios»: linaje de los modelos de estadios según Salagre 2018 (P843: Fava y Kellner, McGorry, Berk,
    Kapczinski P82, Duffy) y envejecimiento acelerado (P844, Rizzo 2014); biomarcadores por estadio; límites (diseños transversales).
  - p. 52 «Hipótesis dopaminérgica»: revisión sistemática de Ashok 2017 (P845): farmacología e imagen en la manía, depresión bipolar
    inconsistente, paradoja del pramipexol y los antidopaminérgicos, modelo homeostático D2/3–DAT (especulativo), DME de antimaníacos.
- Matriz (p. 53): once modelos; portada (p. 41) «Doce láminas … seis hipótesis»; MAP3 y síntesis (p. 54: dos puntos abiertos nuevos).
- pages76: SHIFT_AT con dos 50 para los literales de página posteriores al cap. 3.

## Lote 64 (3-dic-2026) · capítulo 11: mapa de metro de las guías, 2002–2026

- 781 pp.; contenido 3–369. Lámina nueva p. 220 (pages86, tras la RANZCP 2020): siete líneas (CANMAT/ISBD, NICE, BAP, WFSBP,
  CINP, RANZCP, APA), una estación por edición y quince estaciones numeradas con lo que sube o baja de línea por fase, solo
  donde la fuente lo documenta (P91, P323, P142, P201, N13, P300, P552–P558, P547–P551, P135, P136, L14). La línea discontinua
  indica que no hay edición posterior en las fuentes del atlas; no afirma vigencia. Sin referencias nuevas.
- Portada del cap. 11: «Veintiuna láminas»; MAP11 con la nueva estación. pages76: SHIFT_AT añade 212.

## Lote 65 (3-dic-2026) · capítulo 11: el termómetro de discrepancia

- 782 pp.; contenido 3–370. Lámina nueva p. 208 (pages87, tras «Cuando los ensayos discrepan»): reglas del plan (sección 6)
  y tres termómetros de ejemplo con la escala E1–E7 y el «mercurio» hasta la posición que prevalece: litio en la depresión
  aguda (P91, P300, P86), lamotrigina en la depresión TB I (P91, P348, P349, L13, L14) y asenapina en 5-HT1A (N7, L03,
  P324–P327). Qué prevalece es lectura del atlas (I). La función `thermo()` queda disponible para los márgenes de otras láminas.
- Portada del cap. 11: «Veintidós láminas»; MAP11 con la lámina nueva. pages76: SHIFT_AT añade 201. Sin referencias nuevas.

## Lote 66 (3-dic-2026) · capítulo 15: tiras de lectura en los cursos 19–26

- 782 pp. (sin páginas nuevas). Franja inferior «Lectura clínica (I)» de 40–60 palabras en las ocho láminas de curso del cap. 15
  (pp. 338–345), con los datos ya impresos en cada lámina, la remisión a su monografía y, donde procede, a la discrepancia
  (p. 208) y a P91, P201 y P300. La etiqueta «TIEMPO RELATIVO →» sube a la altura de las marcas de dosis (pages88, hooks
  añadidos a pages76.ADD_OLD por título). Sin referencias nuevas.

## Lote 67 · tiras de lectura en los cursos 01–18 y 27 (782 pp.)

- `pages89.py`: franja «Lectura clínica (I)» de 40–60 palabras en las diecinueve láminas de curso restantes (capítulos 6, 8, 9, 12 y 16),
  con el mecanismo de `pages88`. Textos redactados con los datos de cada lámina, los criterios DSM-5-TR del atlas (N4, N6) y claves ya
  citadas: P38 (Viktorin 2014, HR 2,83 / 0,79), P41 (Wesseloo 2016: 35 %; 66 % sin profilaxis frente a 23 %), P53, P55 (Perry 1999:
  −30 % de recaídas maníacas, sin efecto depresivo), P88, P92, P94, P98, P99. Resúmenes revisados en PubMed el 3-dic-2026.
- Remisiones por función (no literales): ciclación rápida, estados mixtos y monografías del litio, la lamotrigina y la clozapina.
- Curso 07 (doce meses): la fila de notas se retira y su contenido pasa a la franja. Curso 11 (cronología de atribución): la lectura va
  dentro del recuadro «F / I · Separar síndrome y causa».

## Lote 68 · capítulo 2: debate del bipolar II y CRDC-BP (784 pp.)

- `pages90.py` + `refs87.py` (P846–P849, verificadas en PubMed el 3-dic-2026): `bp2debate` (p. 37), con Tondo 2022 (P848, 1.377
  pacientes; tabla de diferencias por dominio) frente a Malhi 2019 y Malhi y Bell 2022 (P846, P847; argumento de circularidad y
  propuesta dimensional), y `crdcbp` (p. 38), los criterios de investigación de Ghaemi y cols. 2022 (P849) frente al DSM-5.
- MAP2: grupo nuevo «Debate nosológico»; portada «Quince láminas». SHIFT_AT añade dos 36.

## Lote 69 · capítulo 5: RMS y «regla de tres» (786 pp.)

- `pages91.py` + `refs88.py` (P850 McIntyre 2021, P851 Lara 2015; resúmenes verificados en PubMed el 3-dic-2026): `rmslara` (p. 82),
  ficha del Rapid Mood Screener (6 ítems; ≥4: sensibilidad 0,88, especificidad 0,80; n = 139) y tabla de marcadores de conducta del
  estudio BRAINSTEP (71.247 autoinformes; 11 marcadores confirmados en el multivariante), con lectura (I) de sus sesgos culturales.
- MAP5: entrada nueva en «Caracterizar y cribar»; portada «Veintiséis láminas». SHIFT_AT añade un segundo 76.

## Lote 70 · PGC 2018, cronoterapia de la ISBD y litio 2022 (790 pp.)

- `pages92.py` + `refs89.py` (P852–P855, verificadas en PubMed el 3-dic-2026):
  - `pgc18` (cap. 10, p. 194): genómica conjunta TB–esquizofrenia del PGC (P852, texto completo): 114 loci compartidos, loci
    diferenciales, puntuaciones poligénicas por subfenotipo (psicosis del TB con carga de esquizofrenia, también en el TB I).
  - `chronoisbd` (cap. 11, p. 210): revisión sistemática del grupo de cronoterapia de la ISBD (P853), evidencia por técnica.
  - `lithrev22` (cap. 14, p. 273): revisión sistemática de Fountoulakis, Tohen y Zarate (P854) y opinión de expertos de Sampogna y
    cols. (P855), con su discrepancia sobre la prevención depresiva.
- MAP10, MAP11 y MAP14 actualizados (en el cap. 14, `lidose` y `lithrev22` comparten entrada para no desbordar el mapa); portadas
  «Doce», «Veintitrés» y «Setenta y dos láminas … litio (ocho)». SHIFT_AT añade 184, 199 y 258.
- Kato 2022 (PMID 35397446) no se incorpora: es un comentario de tres páginas sin resumen ni texto completo accesible.

## Lote 71 · capítulo 13: mecanismos según Kato 2022 (791 pp.)

- `pages93.py` + `refs90.py` (P856, Kato 2022, PMID 35397446; texto completo del PDF de la carpeta Bipolar): `kato22` (p. 252), modelo
  del autor (calcio intracelular → hiperexcitabilidad → circuitos emocionales con el tálamo paraventricular y el 5-HT7) y el mecanismo
  propuesto por familia (litio-IMPasa, antiepilépticos-canales iónicos, antipsicóticos-D2 y 5-HT2/5-HT7, TCC). E6/H.
- MAP13 y portada «Diecisiete láminas». SHIFT_AT añade 237.

## Lote 72 · addendum del inventario bipolar (3-dic-2026): trece fuentes, ocho láminas (801 pp.)

Referencias P857–P869 (refs91.py), verificadas en PubMed el 3-dic-2026; P861 (Carvalho, Firth y Vieta, NEJM 2020) sin resumen, citada solo como lectura de conjunto. Módulo pages94.py:

- Cap. 4, p. 70 · `dmx25`: depresión mixta, Benazzi frente al DSM-5 (Takeshima e Inoue 2025, P859).
- Cap. 6, p. 131 · `rctreat`: tratamiento de la ciclación rápida (Strawbridge 2022, P857; STEP-BD, El-Mallakh 2015, P858). En el mapa, unida a `rcseason`.
- Cap. 7, p. 150 · `barrisk`: criterios BAR (Bechdolf 2010, P866) y cohorte de Nottingham a 30 años (Tyrer 2025, P867).
- Cap. 7, p. 154 · `berk17`: estadiaje de Berk 2017 (P865).
- Cap. 9, p. 192 · `mort23`: mortalidad total y por causa (Biazus 2023, P860), con P861 como lectura.
- Cap. 14, p. 285 · `liearly`: inicio precoz del litio (Kessing 2014, P863) y riñón a largo plazo (Parsaik 2025, P864). En el mapa, unida a `lithcirc`.
- Cap. 16, p. 365 · `ketabd`: ketamina en la depresión bipolar (Fancy 2023, P868; vía oral, Meshkat 2023, P869).
- Cap. 16, p. 373 · `lisuic17`: litio y suicidio, metarrevisión 1980–2017 (Smith y Cipriani 2017, P862).

Portadas: caps. 4 (dieciocho), 6 (treinta y ocho), 7 (ocho), 9 (doce), 14 (setenta y tres; litio, nueve) y 16 (dieciséis). SHIFT_AT: 65, 121, 139, 142, 178, 263, 342, 349.
Corrección general (pages48 `_tabla`): la columna Estado se colorea por prefijo, de modo que «No apoyada», «Sin probar» y «Sin diferencias» reciben ya su color en todas las láminas.

## Lote 73 · v4.1: síntesis ampliadas, síntesis al día, glosario y portada clara (825 pp. + portada clara)

La edición pasa a **v4.1** y deja de llamarse «esqueleto» (portada, metadatos, pie y nombres de archivo).

- **Síntesis ampliada lámina a lámina** (`pages95.py`): tras la síntesis de cada capítulo, una o varias páginas con cada lámina en una
  entrada (página, título, entradilla y claves de su línea de pastillas). 23 páginas; base para un breviario. No añaden datos.
- **Síntesis de capítulo al día** (`pages46.py`): entran con su nivel E las fuentes de los lotes 69–72 (P847–P869) en los caps. 2, 4,
  5, 6, 7, 8, 9, 10, 11, 13, 14 y 16. Columnas de ancho adaptable al texto y un solo cuerpo de letra por página; la nota «Qué
  prevalece» crece si hace falta.
- **Contradicciones resueltas por evidencia**: suicidio en el TB, P860 (E2, 2023: RR 11,69) prevalece sobre P666 (2015: 14,4);
  litio antisuicida, P862 (E2) se suma a P100 y P102, y Li+plus (P101, E3) solo lo descarta como intervención de crisis; prevención
  depresiva del litio, P854 (E2: no aclarada) prevalece sobre P855 (E6); ciclación rápida, el STEP-BD (P858, E3) prevalece sobre las
  series al desaconsejar el antidepresivo de mantenimiento (caps. 6 y 8); TB II, P848 (E4) como dato frente a P847 (E6) como tesis,
  sin que ninguno decida; mortalidad, P860 como cifra vigente (cap. 9).
- **Escala E1–E7**: se mantiene (decisión del autor). Nota al pie en letra pequeña en las páginas cuya leyenda define la pastilla E
  (hallazgo empírico), y aviso en la leyenda de cada mapa de capítulo.
- **Glosario y guía de lectura** (`pages96.py`, p. 4, antes del cap. 1): anatomía de una lámina, cómo se referencia, pastillas de tipo,
  niveles E1–E7, columna «Estado», claves P/N/L/D, marcas [Ø]/[∆] e (I), y siglas frecuentes. El cap. 1 pasa a las pp. 5–27.
- **Portada clara** (prueba para tinta electrónica): delante de la original, con el mismo texto, fondo de papel, franja superior como
  las láminas y elipses con contorno. No cuenta en la numeración (etiqueta de página «Portada clara»).
- Cap. 16: la metarrevisión del litio (`lisuic17`) pasa tras «qué dicen ensayos y registros».

## Lote 74 · 3-dic-2026 · TEC, esketamina, cariprazina y lumateperona

- **Cuatro láminas nuevas** (`pages97.py`) con 22 fuentes verificadas en PubMed (P870–P891, `refs92.py`) y tres registros de Drugs@FDA
  (N74 Vraylar S-006, 24-may-2019; N75 Caplyta S-005/S-006, 17-dic-2021, y ficha de 2023; N76 Spravato, ficha de 2025):
  - cap. 16 · `tecbd` (p. 390): TEC en la depresión bipolar resistente (ECA noruego P870–P872, E3), metaanálisis TB frente a TDM (P873, E2)
    y su crítica (P874), manía (P875, P876) y viraje con TEC (P877).
  - cap. 16 · `eskbd` (p. 391): esketamina sin ECA en el TB; REAL-ESK (P878, P879), serie de Yale (P880), cohorte TriNetX (P881) y la carta
    que la discute (P882); ideación suicida (P883). Spravato solo tiene indicaciones en el TDM (N76).
  - cap. 14 · `caribd` (p. 343): cuatro ensayos de cariprazina en la depresión (P884–P887; uno fallido con TB I y II) y post hoc con síntomas
    maníacos (P888); aprobación FDA (N74).
  - cap. 14 · `lumabd` (p. 344): monoterapia (P266), adición a litio o valproato (P889), rasgos mixtos (P890, P891); aprobación FDA (N75).
- Mapas y portadas de los caps. 14 y 16 al día (75 y 18 láminas). Síntesis: cariprazina y lumateperona en el Establecido del cap. 14;
  TEC en el Establecido y esketamina en el Abierto del cap. 16. Varias entradas se condensaron para que todo quepa a ≥ 9,4 pt.

## Lote 75 · auditoría de marcas y refuerzo de láminas débiles (3-dic-2026)

- Auditoría [Ø]/[∆]: todas las claves citadas están definidas. Resueltas tres marcas: la razón 39 a 1 del bipolar II (portada del cap. 2 y pages67) cita ahora la fuente primaria P892 (Judd, 2003); la lámina del pramipexol reescribe el dato de la MCCB de Van Meter (P618). Se mantienen, justificadas, las de la p. 70 (línea esquemática), P260 (cifras de segunda mano), p. 102 (valores calculados por el atlas) y p. 357 (posible errata de la ficha del tamoxifeno, N48).
- Estadiaje de Berk (cap. 7): ficha con la validación 2012–2023 (P893, RS 2024: 71 publicaciones, 20 sobre TB; validez escasa) y dos filas nuevas en la tabla (instrumentos predictivos, P894, RS 2015; validez global, P893).
- Mortalidad (cap. 9): esperanza de vida y años de vida perdidos (P895, metaanálisis 2022: 66,9 años; 12,9 años perdidos) y enfermedad renal crónica (P896, RS 2026: 15 % en estudios de TB), con remisión a la lámina del litio.
- Fuentes nuevas: P892–P896, verificadas en PubMed el 3-dic-2026.

## Lote 76 · anexo delante de la bibliografía (3-dic-2026)

- Nuevo orden final: método y fuentes normativas (p. 414), catálogo de dosieres (pp. 415–417), anexo de fichas técnicas D01–D13 (pp. 418–638) y bibliografía verificada al final (pp. 639–835, completa, sin recortes).
- Índice de la p. 2 con una fila propia para la bibliografía; marcadores del PDF, remisiones del método, del catálogo, de la portada del anexo y de la nota de cierre de la bibliografía recalculados. Los 120 enlaces internos de los dosieres siguen apuntando a sus láminas.
- Glosario (p. 4): la clave P### remite a la bibliografía «al final del libro».

## Lote 77 · portadas claras, contraportada y texto publicable (3-dic-2026)

- La portada clara es ahora la p. 1. La portada original oscura pasa al final como contraportada, sin folio, reescrita: contenido del libro, estructura de las láminas, anexo y bibliografía, y el aviso sobre la geometría conceptual.
- Portadas claras, del mismo estilo, para el anexo (p. 418), cada una de las trece fichas D01–D13 y la bibliografía (p. 639, nueva: claves P/N/L con su número de fichas y sus páginas). Ya no queda ninguna portada oscura dentro del libro.
- Índice, marcadores (incluida la contraportada) y etiquetas de página al día; la bibliografía ocupa las pp. 639–836.
- Texto publicable: retiradas las referencias al proceso de trabajo (base de un breviario, carpeta del autor, cambio de N1–N7 a E1–E7, «v3.10», «lote», nombres de archivo y «el hilo» en el apéndice). La p. 407 pasa a «Convenciones gráficas del atlas» y la p. 408 a «Cotejo de las cifras con PubMed», con las «afirmaciones de partida» en lugar del «documento de origen». Las portadas del anexo indican v4.1 y 3 de diciembre de 2026.

## Lote 78 · páginas vacías fuera y breviario (3-dic-2026)

- Atlas: retiradas las dos páginas vacías de síntesis ampliada (la segunda del cap. 5, antigua p. 111, y la segunda del cap. 11, antigua p. 248), cuyas entradas cabían en una sola página. El atlas pasa a 834 páginas más la contraportada; índice, marcadores y remisiones recalculados.
- Breviario del espectro afectivo v1.0 (PDF aparte, A5 vertical, colores claros para tinta electrónica, 111 pp.): cómo se usa, niveles E1–E7 y claves; por capítulo (1–16), la pregunta clínica, una figura representativa recortada de su lámina, tres ideas clave, lo establecido, lo propuesto y lo abierto con su nivel E, qué prevalece y una entrada por lámina con su página del atlas; al final, las fuentes citadas (claves P, N y L con autores, título, cita y PMID). Generado por breviario.py a partir de breviario_datos.json (BREVDUMP en build_v40.py) y de breviario_figuras.txt (recortes).

## Breviario v1.1 (3-dic-2026)

- Recortes revisados uno a uno: cada figura se ciñe a su recuadro y excluye los recuadros ajenos; en las láminas de curso se conserva debajo la «Lectura clínica», que explica la figura.
- De 16 a 42 figuras (de una a cuatro por capítulo), repartidas a lo largo del capítulo: tras la pregunta clínica, tras las tres ideas clave y tras la síntesis.
- Edición de texto (`--texto`): cada figura se sustituye por un recuadro «Lo que muestra la lámina», con sus hallazgos en prosa o en tabla, con fuentes y fechas (`breviario_figtexto.json`).
- Salidas: `BREVIARIO_ESPECTRO_AFECTIVO_v1_1.pdf` (ilustrada, 122 pp.) y `BREVIARIO_ESPECTRO_AFECTIVO_v1_1_texto.pdf` (124 pp.). El atlas no cambia.

## Volumen fusionado: breviario de texto + atlas (3-dic-2026)

- `breviario.py --fusion`: edición de texto sin la sección «Fuentes citadas» (41 pp. menos; 81 pp.), claves de «Lámina a lámina» en cuerpo menor y nota en «Cómo se usa» que remite a la bibliografía, al anexo y a la página de método del atlas.
- `fusion.py`: une breviario y atlas en `BREVIARIO_Y_ATLAS_ESPECTRO_AFECTIVO_v4_1.pdf` (916 pp.). Enlaza en el breviario 1.734 claves con su ficha (bibliografía o anexo) y 459 números de página con la lámina del atlas; conserva los enlaces internos del atlas. Marcadores en dos ramas; numeración B1–B81 y, a continuación, la del atlas (1–834 y contraportada).

## Lote 79 · novedades bibliográficas: cuatro láminas nuevas (3-dic-2026)

- Revisadas las novedades de la carpeta de bibliografía y cinco PDF añadidos aparte. Incorporadas 12 fuentes (P897–P908) y la ficha de Auvelity de la FDA (N77), con metadatos verificados en PubMed y Drugs@FDA; P900, P904 y P905 no están indexados en PubMed y se citan por DOI; P908 (material docente sin editorial consignada) lleva [∆].
- Cap. 8, p. 169 · «Viraje con antidepresivos: revisión de 2026 y jóvenes en riesgo» (Sardinha y Novais 2026; Kapur et al. 2020).
- Cap. 11, p. 228 · «Ritmos sociales en la práctica: de Pittsburgh a Tanta (1997–2024)» (Frank 1997; Haynes 2016; Steardo 2020; Darwish 2024).
- Cap. 11, p. 229 · «Psicoterapias a examen: la polémica NICE (2016) y la red de 2017» (Jauhar 2016; Kendall 2016; Chatterton 2017).
- Cap. 14, p. 347 · «Dextrometorfano en el TB: memantina (2020) y Auvelity (2022–2026)» (Lee 2020; Bostwick 1996; ficha de la FDA 2026; Malleza 2026).
- No incorporados: CANMAT/ISBD 2018 (ya citada como P91), un duplicado, una compilación propia, tres trabajos sobre parejas y depresión no bipolar y un estudio retrospectivo de adherencia en la India de relevancia baja (Dhakchinamoorthi 2025).
- El atlas pasa a 842 páginas más la contraportada (bibliografía, pp. 642–842). Breviario v1.1 (ilustrado y de texto) y volumen fusionado (924 pp.) rehechos con la nueva paginación; recortes y remisiones del breviario recalculados.

## v4.2 · el mundo vivido del espectro: ocho láminas de fenomenología (5-dic-2026)

- Integrada, con correcciones, la propuesta de ampliación fenomenológica (pp. 26a–26i): en lugar de páginas con letra, ocho láminas numeradas en el cap. 1, tras los temperamentos (pp. 26–33), con la ficha común del atlas y una sola bibliografía general.
- p. 26 · Minkowski y sus tres hipótesis; p. 27 · los dos modelos de Binswanger; p. 28 · entrevistas en manía aguda y cronometría (Bschor 2004, Mahlberg 2008, Thönes y Oberfeld 2015); p. 29 · cuerpo, temple y mundo (Fuchs 2013 y 2019); p. 30 · el otro, el yo y el delirio (Fuchs 2001 y 2019, Inder 2008, Nordgaard y Henriksen 2026, Doerr-Zegers 2019); p. 31 · typus melancholicus (Tellenbach, Kraus, Stanghellini 2006 y 2007, Furukawa 1997); p. 32 · estados mixtos y transiciones (Binswanger 1960, Fuchs 2019, Fernandez 2014, Henry 2007); p. 33 · matriz de estatuto.
- Correcciones respecto de la propuesta: las hipótesis 2 y 3 de Minkowski y el modelo de 1933 de Binswanger se presentan como no apoyados o reinterpretados por las entrevistas de Martin, Gergel y Owen (2019), según el propio artículo; pastillas con nivel de evidencia (E2–E6) en lugar de una «E» genérica; los estudios cronométricos se citan como fuente primaria; se retiran las lagunas [Ø] que el Oxford Handbook of Phenomenological Psychopathology (2019) permite llenar (cuerpo vivido y mixtos en Fuchs; typus melancholicus en Raballo y Pelizza y en Doerr-Zegers) y las frases sobre el proceso de trabajo.
- Fuentes nuevas: P909–P922 (metadatos verificados en PubMed) y L18–L25. El glosario define L## como libro, capítulo o artículo sin registro en PubMed.
- Portada, síntesis y síntesis ampliada del cap. 1 al día (28 láminas). El atlas pasa a 855 páginas más la contraportada (bibliografía, pp. 651–855). Breviario v1.2 (ilustrado y de texto) y volumen fusionado v4.2 (938 pp.) rehechos; recortes y remisiones recalculados.

## v4.3 · cartas vitales de curso rediseñadas en todo el atlas (5-dic-2026)

- Las 27 láminas de curso antiguas (viñetas de cinco paneles sobre tiempo relativo) se sustituyen en su sitio por cartas vitales: diez años o el tramo que corresponda, una barra por semana (arriba elevación, abajo depresión), umbrales de episodio, carriles alineados (episodios, tratamiento, exposición, litemia o funcionamiento, según la lámina) y recuadros con las cifras de las fuentes, con clave y año. Cada lámina separa lo calibrado (E), lo esquemático (G) y la lectura clínica (I).
- Ciclotimia, bipolar II y bipolar I se desdoblan en variante sin y con fases mixtas (Curso 04a/04b, 05a/05b, 06a/06b; pp. 124–129), calibradas con P01 (tablas 3 y 4, 2003; la variante sin mixtas, reescalada sin las semanas cicladas o mixtas), P178, P61, P62 y P179. Las cartas 01–03 y 07–27 se redibujan con el motor nuevo (pages101.py) y con datos ya citados en otras láminas del atlas; el índice de la p. 388 pasa a miniaturas de las cartas 17–26.
- Mecánica: pages101.SWAP sustituye las láminas replayadas por título (hook en P76.ADD_OLD) y PLACE inserta las tres variantes «b»; SHIFT_AT 100, 101 y 102. El atlas pasa a 858 páginas más la contraportada (bibliografía, pp. 654–858).
- Breviario v1.3 (ilustrado y de texto) y volumen fusionado v4.3 (942 pp.) rehechos; recortes de las cartas y remisiones recalculados, y textos nuevos para las cartas en breviario_figtexto.json.
- Volumen aparte `CARTAS_VITALES_CURSO_v4_3.pdf` (compendio_cursos.py, 33 pp.): portada clara con índice, glosario, las 30 cartas en el orden del libro con su folio del atlas y el índice en miniatura.

## v4.4 · siete cartas vitales nuevas (5-dic-2026)

- Cap. 15, tras el Curso 26 (pp. 397–401): Curso 28 · cariprazina en la manía aguda, sin prevención demostrada (P580–P583); Curso 29 · quetiapina en la manía aguda y mantenimiento tras responder (P353–P355, P358, P359, P362); Curso 30 · valproato y litio en la manía aguda, en escala diaria (P734, P332, P735, P744, P736, P722, P639, P94, P92, P333, P335); Curso 31 · lurasidona en la depresión bipolar aguda, prevención no demostrada (P251, P648, P791, P796, P792, P801–P803); Curso 32 · lumateperona en la depresión bipolar I y II (P266, P889–P891, N75).
- Cap. 16, tras el Curso 27 (pp. 413–414): Curso 33 · TEC en la depresión bipolar resistente (P870–P877, P98); Curso 34 · ketamina intravenosa añadida, en escala diaria (P868, P869).
- Todas las cifras proceden de láminas ya presentes en el atlas, con clave y año; lo esquemático va rotulado como tal. Portadas de los caps. 15 y 16, síntesis del cap. 15 y síntesis ampliadas al día. pages101: `_native` + PLACE con anclas encadenadas; SHIFT_AT cinco 358 y dos 369.
- El atlas pasa a 865 páginas más la contraportada (bibliografía, pp. 661–865). Breviario v1.4 (ilustrado, 126 pp.; de texto, 128 pp.), con una figura nueva del Curso 29 en el cap. 15; volumen fusionado v4.4 (950 pp.); compendio de las 37 cartas (40 pp.).

## v4.5 · revisión del capítulo 1 (7-dic-2026)
Construcción: `python3 -I build_v40.py ATLAS_..._v3_11.pdf ATLAS_v4_5.pdf` (866 pp. + contraportada). Portada, pie, metadatos, portada del anexo y de la bibliografía con `AX.VERSION`/`AX.FECHA` (v4.5 · 7 diciembre 2026).

- **pages102.py (nuevo):** correcciones sobre el texto compuesto, con número de apariciones exigido (SUB), reescritura de párrafos replayados (PARA) y regeneración de una franja de lámina desde su función nativa (REGEN; p. 9, línea histórica, desde `pages31.p40`). Las láminas de los módulos pages31–pages44 llegan replayadas desde la v3.11: editar esos módulos no basta; la corrección va en pages102.
- **Línea histórica (p. 9):** hito «1992–1994» (CIE-10 y DSM-IV; episodio mixto del DSM-IV) y espectro blando de Akiskal fechado en 1987 (P923, Akiskal y Mallya, PMID 3602332).
- **Precisión:** p. 6 (depresión mayor: nunca manía ni hipomanía); p. 7 (páginas de las CDDR como «pág.», pie de fuentes, tres reglas de dos meses); p. 8 (F31.8, F20.2 y F06.1; tarjeta del bipolar II); p. 17 (ansiedad en la manía con su clave); p. 21 (Goes 2007: 4.724 sujetos, OR 4,61; bipolar II, OR 1,05); p. 23 (EAWE y EASE sin aludir a resúmenes; nota al pie); p. 25 (clave P28; remisión a la matriz).
- **Terminología:** especificador «con ansiedad» (anxious distress) unificado en la matriz (fila 09), la p. 7, la p. 108 y el glosario bilingüe.
- **Remisiones:** p. 22 (relación con la p. 114 redactada como desarrollo) y p. 23 (p. 110, no 152).
- **Síntesis del capítulo (p. 34):** Establecido añade P72, la estimación corregida de P73 (14 %, sin taxones en el ánimo), la catatonía (P680), la psicosis depresiva (P234, P683, P684), los temperamentos (P687) y el tiempo vivido (P685); la ciclotimia pasa de «Abierto» a «Establecido»; se retira el elemento de la EAWE. `_synth_geom` elige, si nada cabe, el reparto de columnas que menos se desborda.
- **Síntesis ampliada (pp. 35–36):** leads95.py redacta la idea principal de las 28 láminas (conclusión, cifra, año y clave) en lugar del subtítulo.

## v4.6 · revisión del capítulo 2 (7-dic-2026)
Construcción: `python3 -I build_v40.py ATLAS_..._v3_11.pdf ATLAS_v4_6.pdf`. Informe: REVISION_cap02_v4_5.md.

- **Precisión (pages102, SUBC/SUB):** p. 40, la razón 39 : 1 son semanas, no episodios (P892, 2003; Judd 2003, PMID 12622659); portada (pages46, IDEAS2) distingue 39 : 1 (86 BP-II, P892) de 37 : 1 (otra muestra frente al BP-I, P01). Idea 2: «lo subumbral es lo más frecuente si se define con amplitud». Remisiones: p. 44 → p. 162 (P196); p. 47 → pp. 25 y 46; p. 41 «Es una posición teórica (véase la p. 60)».
- **Fechas:** años en P06–P10, P04, P12–P13, P77, P78, P144, P147, P155–P157, P162–P163, P118, P217–P220, P21, P206; «L13, págs.»; rangos P09–P10; miles con punto (85.000, 276.221, 61.392, 95.786).
- **Prosa (PARA/SUB):** cuatro tarjetas de la p. 38 en frases completas; viñetas «asimétricas a propósito»; recuadro E de Judd/Henry; p. 39 nota de ciclotimia; p. 52 sin la frase sobre lo que falta.
- **Síntesis (pages46):** EST2 con NCS-R + P688, Zúrich, Múnich, semanas del BP-II, historia familiar (P518), viraje (P686), ciclación rápida (P675), Weissman y Kyaga 2013; hipomanía de Angst pasa a Propuesta; Abierto con preguntas.
- **Síntesis ampliada (leads95):** 15 entradas del cap. 2.
- **Pendiente:** P13 y P892 son el mismo artículo (Judd 2003, Arch Gen Psychiatry 60:261); se unificarán en la revisión de la bibliografía.

## v4.7 · revisión del capítulo 3 (7-dic-2026)
Construcción: `python3 -I build_v40.py ATLAS_..._v3_11.pdf ATLAS_v4_7.pdf`. Informe: REVISION_cap03_v4_6.md.

- **Pastillas:** Koukopoulos como H (pp. 62 y 67); P264 como H; «H · I» en la fila «Una, dos o un sistema».
- **Fechas:** cabeceras de pp. 56–58 y 60, etiquetas del mapa de la p. 59, Berk 2007 y Duffy 2014 (p. 65, verificados en PubMed: PMID 17988356 y 25702367), Cipriani 2011 en la p. 66 (PMID 21851976; con quetiapina y aripiprazol).
- **Nombres:** Angst y Sellaro 2000; Zúrich.
- **Autorreferencias retiradas:** «los resúmenes no sitúan…» (p. 56) y «PubMed fecha el artículo…» (p. 60). La frase sin fuente de la p. 60 se reformula sobre P239–P241.
- **Remisiones:** cabecera de la p. 59 limitada a las páginas que cita el cuerpo.
- **Portada:** «seis hipótesis, con pruebas parciales o sin prueba directa».
- **Síntesis (pages46):** Establecido con los datos longitudinales (Kessing 2004, Kessing y Andersen 1999, Kendler 1997, Baldessarini 1999, Slater, Jones 2005/Nurnberger 2000, Frank 2005, Cipriani 2011); P79 y P82 pasan a Propuesta; Abierto en forma de preguntas; «Qué prevalece» incluye la IPSRT.
- **Síntesis ampliada (leads95):** 12 entradas del cap. 3.
- **SUBP (nuevo en pages102):** sustitución exacta en una página concreta cuando el mismo texto aparece en otras.
- El año de la monografía de Weygandt no se añade: P74 no lo da en su resumen.

## v4.8 · revisión del capítulo 4 (7-dic-2026)
Construcción: `python3 -I build_v40.py ATLAS_..._v3_11.pdf ATLAS_v4_8.pdf`. Informe: REVISION_cap04_v4_7.md.

- **Atribución:** modelo ACE a P75 (2018), no a P05 (p. 74); el 21,9 % con el DSM-5 es de P224 (2018), no de N3 (p. 87).
- **Remisiones:** p. 72 → p. 71; p. 82 → pp. 80 y 87; p. 75 «carta del curso 13 (p. 185)»; «pág. 258» de la guía RANZCP; mapa de la portada con «E · I» en la entrada 77.
- **Fechas:** cabeceras de pp. 71, 73, 75, 77, 79, 80, 81, 84 y 85; P482 (2004) en la cabecera de la p. 78; miles con punto (2.811, 4.107, 1.380, 19.198).
- **Autorreferencias retiradas:** «sin resumen en PubMed» (p. 73), «publicados en el resumen» (p. 78), «resumen indexado» (p. 80), «tomadas del texto completo» (p. 82), «no figura en el resumen» (p. 84), «el texto completo cita» (p. 74).
- **Pastillas:** P859 como «E» (p. 83); opiniones de Ghaemi como H (pp. 82 y 87).
- **Términos en todo el libro:** «distraibilidad» y «agitación psicomotora» (forma mayoritaria del libro); «ansiedad» por «angustia ansiosa»; González-Pinto; Rávena-San Diego; cita de L01 en español.
- **Síntesis (pages46):** Establecido con los metaanálisis de prevalencia (P674, P693), P224, P689, P503, P293, el ECA de la lurasidona (P692), CANMAT/ISBD (P142) y las revisiones (P227, P230, P231); Abierto en preguntas.
- **Síntesis ampliada (leads95):** 18 entradas del cap. 4.

## v4.9 · revisión del capítulo 5 (7-dic-2026)
Construcción: `python3 -I build_v40.py ATLAS_..._v3_11.pdf ATLAS_v4_9.pdf`. Informe: REVISION_cap05_v4_8.md.

- **Remisiones:** p. 99 (tabla ISBD → p. 102); pp. 105–106 (latencias en p. 106, infradiagnóstico en p. 105); p. 104 (frecuencia de mixtos → p. 76); p. 117 (conversión → p. 134); p. 108 (fila 09: pp. 7 y 11–13); p. 113 (añade p. 199); p. 114 (marco fenomenológico en pp. 26–33, sin «esta edición»; pie recolocado sin solaparse con la nota).
- **Pastillas:** sin niveles de evidencia como pastilla (pp. 97, 102, 103); H para opiniones de experto (pp. 95, 96, 102, 103, 109, 112). La tarjeta «Un error frecuente» (p. 95) conserva «E · L14» porque comparte texto con la tarjeta contigua.
- **Fechas:** cabeceras de pp. 92–94, 98, 104–108, 112, 115–117; P787 en el rango de la p. 103; P206 y P45–P51 en sus cabeceras; Judd 2003 con su clave (P13).
- **Autorreferencias retiradas:** «texto completo» (pp. 104, 106, 110), «el registro indexa» (p. 107), «la comparación del resumen» (p. 115), «no se ha cotejado» y «no se transcriben aquí» (p. 96), «conflictos impresa» (p. 92).
- **Nueva clave P924:** Aiken, Weisler y Sachs 2015, índice de bipolaridad (PMID 25745836), refs95.py.
- **Precisión:** p. 104, pie de P189 (87 unipolares y 87 bipolares, 2022–2024; PMID 42867166); p. 99, «Análisis de respuesta al ítem»; miles (1.000, 2.161, 81.932, 3.714); «págs.» de las CDDR; comillas latinas; «%» unido a su cifra (pp. 95 y 101).
- **Síntesis (pages46):** Establecido con P222, P34, P19, P14, P520/P521, P217/P234, P447/P450, P460, P695 y P125–P127; Propuesta añade la ISBD 2008 y el índice de bipolaridad; RMS pasa a Abierto; Abierto en preguntas (cribados, demora, marcadores, límite, TOC, esquizoafectivo).
- **Síntesis ampliada (leads95):** 26 entradas del cap. 5.

## v4.10 (7 dic 2026) · revisión del capítulo 6

- Portada: 43 láminas; mapa con las pp. 140 y 161 y síntesis en la p. 164; idea 1 separa 37 a 1 (P01) y 39 a 1 (P13); idea 3 con su muestra.
- Remisiones corregidas: pp. 137 y 139 (p. 138), 136 (p. 93), 156 (p. 157), 157 (p. 158), 162 (p. 417); «lámina 10/12» → «curso».
- Pastillas: opiniones con H (pp. 135, 140, 148, 157, 158, 161); p. 149 sin niveles E2/E3 como pastilla.
- Años en las cabeceras de las pp. 133, 137, 139, 141, 150, 152–154, 160 y 162; «pág.» en libros y guías.
- Sin alusiones al proceso («texto completo», «resumen del artículo», «cotejo»); la guía RANZCP (P136) nombrada.
- Síntesis: Establecido con P697, P578, P666 y P536; Abierto con el viraje por privación de sueño (P185 frente a P701).
- Síntesis ampliada: 30 entradas redactadas en leads95 (pp. 133–163).

## v4.11 (7 dic 2026) · revisión del capítulo 7

- Pastillas: sin niveles E2/E4/E6 como pastilla (pp. 170, 174); consensos con H (p. 175).
- Años en las cabeceras de las pp. 168, 169 y 171; comorbilidad remitida a las pp. 193–195 (p. 171).
- Sin alusiones al proceso (P154 «sin resumen», «manuscrito»); millares; «y colaboradores».
- Síntesis: Establecido con los metaanálisis P703 y P704; síntesis ampliada con ocho entradas redactadas.

## v4.12 (7 dic 2026) · revisión del capítulo 8 (moduladores)

- Portada: «Veintitrés láminas»; la p. 181 (viraje, revisión de 2026) entra en el mapa.
- Pastillas: la opinión de experto pasa de E a H (pp. 179, 187, 188, 193); p. 181 sin niveles E2/E6 como pastilla.
- Años en las cabeceras de las pp. 179, 180, 182, 186–189, 191, 196 y 200; P188 fechado en 2027 (número de enero; en línea en octubre de 2026).
- Remisiones: p. 184 (N4; p. 183), p. 195 (pp. 194 y 192); «curso 13/14» en lugar de «lámina 13/14».
- Texto publicable en las pp. 186, 188 y 200; millares y cifras con espacio indivisible; «y colaboradores».
- Síntesis: P212 en el Establecido, P41 con sus cifras, entrada STEP-BD (P705, P858) y subtítulo nuevo.
- Síntesis ampliada: 23 entradas redactadas (leads95); pages95 reparte las entradas entre las páginas reservadas cuando sobra una entera.

## v4.13 (7 dic 2026) · revisión del capítulo 9 (poblaciones especiales)

- Remisiones de mortalidad de la p. 215 corregidas a la p. 216; «Curso 15/16» en lugar de «Lámina».
- Pastillas: P860 y P861 sin niveles E2/E6; Blazer y los documentos de la ISBD con H.
- Años en las cabeceras de las pp. 206, 211, 214 y 215; millares; «y colaboradores»; «k = 3» sin partir.
- Texto publicable en las pp. 215 (P713) y 216 (P861).
- Síntesis: P96 y P713 en el Establecido (nueve entradas, más breves); subtítulo nuevo. Síntesis ampliada redactada (12 entradas).

## v4.14 (7-dic-2026) · revisión del capítulo 10

- Flechas «→/←» que Roboto no imprime sustituidas en las pp. 113, 231 y 282.
- Remisiones con página (pp. 228 y 230); E4 retirado como pastilla en la p. 224; años en las cabeceras de las pp. 221, 223, 225, 226, 229 y 232.
- Sin alusiones al proceso en la p. 226; separador de millares; «y colaboradores» en las pp. 230–231.
- Síntesis: heredabilidad del 58 % (P104) y del 60,4 % (P714); P183 con 298 loci, 9,0 % de varianza y AUC 0,70. Síntesis ampliada redactada lámina a lámina.

## v4.15 (7-dic-2026) · revisión del capítulo 11

- Portada: «Veinticinco láminas»; el mapa incorpora las pp. 240 y 241.
- Fuera las alusiones al proceso (pp. 243, 246, 251, 252, 255, 256 y 258); E2–E6 retirados como pastilla (pp. 240, 241 y 243); opinión de experto con H (pp. 247, 248, 250 y 257); años en las cabeceras.
- Remisiones: Curso 17 (pp. 260 y 302), p. 255 (pp. 257 y 258), caps. 11–14 (p. 260); 2008 en la p. 247.
- Millares, «y colaboradores» y «%» con espacio indivisible (pp. 243, 244 y 253).
- Síntesis: P903 en el Establecido, Phelps en la Propuesta, Ghaemi nombrado; subtítulo ampliado. Síntesis ampliada redactada lámina a lámina (cinco entradas abreviadas para caber en una página).

## v4.16 (7-dic-2026) · revisión del capítulo 12 (eficacia por fase)
- Remisión de la p. 279 corregida (pp. 274 y 278); nota de la p. 277 sin redundancia; «manía» con tilde (p. 266); alusión al proceso retirada (p. 273).
- Opinión de experto con pastilla H (pp. 279 y 282); años en las cabeceras de las pp. 264, 265, 268, 274, 275 y 276; «Popovic y colaboradores».
- Separador de millares (8.331, 6.142, 5.089), «mEq/L» y «y colaboradores» (p. 271).
- Síntesis: tres ítems E2 en el Establecido (P559, P84, P88); síntesis ampliada con 19 entradas.

## v4.17 (7-dic-2026) · revisión del capítulo 13 (exposición y seguridad)
- Pastilla H en lugar de E6 (p. 287) y de «E (experto)» (p. 294); años en las cabeceras de las pp. 293–295; remisión a la p. 188.
- Alusiones al proceso retiradas («resumen indexado», «afiliaciones en PubMed»).
- Etiquetas de rangos de la p. 288 sin restos de flechas; NND en lugar de NNH (p. 296); DME en lugar de SMD (p. 301 y fichas); «post hoc» en todo el libro; separador de millares (también 6.221 y 3.340 en el cap. 14); espacios indivisibles ante «%».
- Síntesis: P85 y P677 en el Establecido; subtítulo; síntesis ampliada con 17 entradas.

## v4.18 (7 dic 2026) · revisión del cap. 14, primera mitad (pp. 305–343)
- Portada: «Setenta y seis láminas», con el dextrometorfano; MAP14 incluye dxmbd (p. 359) tras la venlafaxina.
- Pastillas: fuera los niveles E1–E7 de las pp. 310, 314 y 316; P728 con H; opinión de experto con H en las calles de discurso (pp. 306, 312, 318, 321, 324, 339, 342 y, por coherencia, 345–354) y en las cabeceras de manuales; «E · L · I» → «E · H · I».
- Texto publicable: «cada artículo», «resumen publicado», «publicación sin resumen».
- Remisiones de la p. 314 (pp. 419 y 422; p. 382). «y colaboradores», «Goodwin y Jamison» en tarjetas, separador de millares, «p» minúscula, DME.
- Síntesis ampliada: 38 entradas nuevas (leads95) para pp. 306–343.

## v4.19 (7 dic 2026) · revisión del cap. 14, segunda mitad (pp. 344–386)
- Tiroides (p. 375 y síntesis): el ensayo de 2018 en ciclación rápida favoreció a la levotiroxina y no a la T3 (P634).
- Pastillas de las pp. 357–359 sin niveles E1–E7; N74 y N75 con F; P908 con H.
- Brexpiprazol «sin publicar»; «resumen publicado» (Singal, Ahmad); síntesis remite a las pp. 419–423.
- 23 «y colaboradores»; separador de millares; «L13/L14, pág.» en todo el libro (se retiran dos SUB ya innecesarios de pages102).
- Síntesis ampliada: 38 entradas nuevas para pp. 344–381.

## v4.20 (7 dic 2026) · revisión del cap. 15 (pp. 387–403)
- Índice en miniatura (p. 388): quince cursos (17–26 y 28–32) en tres filas; los nuevos usan página definitiva (valor negativo en MINI).
- p. 401 sin niveles E1–E7; Fountoulakis con H (p. 397); P809 (2008) y P772 (2012).
- «p» minúscula, separador de millares e intervalos entre paréntesis (pp. 390, 391, 398, 400).
- Síntesis: lurasidona en el Establecido; «Qué prevalece» remite a pp. 263–284 y 285–304; dos entradas nuevas de síntesis ampliada.

## v4.21 (7-dic-2026) · revisión del capítulo 16 (pp. 404–426)
- Pastillas: niveles E1–E7 sustituidos por E/H/F en las cabeceras y tarjetas de las pp. 408–411, 413, 414 y 420; N76 con F; opinión de experto con H (pp. 417, 421, 423).
- Años en las cabeceras de las pp. 406, 415, 416, 419 y 424.
- Remisiones a página (pp. 408, 418, 421, 423); «resumen publicado» (pp. 409, 416, 423).
- «y colaboradores» (pp. 408, 415, 423); NND (p. 407); millares (pp. 411, 418); «Koukopoulos» en todo el libro.
- Portada: idea 3 sobre Li+plus aclarada. Nota de la p. 415 que desbordaba la caja, acortada.
- Síntesis ampliada: siete entradas con cifras (405, 406, 407, 412, 415, 416, 424).

## v4.22 (7-dic-2026) · revisión del apéndice (pp. 427–436) y barrido final
- p. 430 reconvertida en «Cifras que circulan y lo que dicen las fuentes» (pages38.p112 regenerada con REGEN de pages102, que ahora admite «módulo.función»); sin filas ni recuadros de proceso.
- Portada y síntesis del apéndice sin lenguaje de «partida»; síntesis ampliada con entradas propias.
- Glosario: remisiones del periparto (p. 114) y del viraje (pp. 180–182); fila 13 de la matriz; «≥ 4».
- Método: corte 7-dic-2026, 919 artículos, NICE sin el error 403, CDDR citado y enlazado en la OMS.
- p. 428 años en la cabecera; p. 433 H; p. 432 «metaanálisis» y «y colaboradores».
- Barrido global: niveles E como pastillas retirados en pp. 26–32 y 48–49; «y cols.»/«et al.» sustituidos en el cuerpo del libro; p. 43 H · L16; p. 136 «1.417».

## v4.23 (7-dic-2026) · revisión de la bibliografía
- Siete pares de claves duplicadas (mismo PMID) unificados en la clave más antigua: P262 → P07 (Ghaemi 2013), P549 → P15 (CINP-BD-2017, parte 3), P676 → P16 (Carvalho 2014), P892 → P13 (Judd 2003), P602 → P563 (Bartoli 2021), P619 → P564, P620 → P243. Se retiran las fichas repetidas (pages102.KEYMAP corrige las láminas replayadas; las nativas, en su fuente).
- L01 (Ghaemi, Mood Disorders, 2.ª ed.) fechado 2008 en todo el libro; títulos «según Fountoulakis, 2014» → «según Fountoulakis (2015)», en línea con L14 (2015; datos hasta agosto de 2014).
- «CANMAT/ISBD 2023» explicado como resumen y actualización de la evidencia de 2023 (P201) de la guía de 2018 (P91): glosario (p. 4), mapa de la p. 254 y fichas de fármacos; «CANMAT 2023» → «CANMAT/ISBD 2023».
- «mg/día» → «mg/d» (forma mayoritaria y símbolo SI) en todas las láminas del atlas. El anexo de dosieres se reproduce tal como lo maquetó el autor y conserva su grafía («et al.», «mg/día», «G1 CANMAT 2023»).
- Atlas 864 pp. + contraportada (la bibliografía pierde dos pliegos).
