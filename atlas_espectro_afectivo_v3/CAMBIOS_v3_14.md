# Cambios v3.14 (28 nov 2026)

Pasa de 415 a 447 páginas. Incorpora la propuesta aprobada el 28-11-2026 (Claude Doc «Propuesta v3.14»): 17 láminas nuevas, 70 referencias nuevas (P217–P286) y 4 libros o boletines (L03–L06). Se genera con `python3 -I build_v314.py ATLAS_..._v3_11.pdf ATLAS_..._v3_14.pdf` (requiere `fonts-roboto-unhinted`). Código nuevo: `pages43.py` (láminas e inserciones), `refs43.py` (bibliografía).

Estructura: contenido pp. 3–163, método p. 164, bibliografía pp. 165–223, catálogo de dosieres pp. 224–226, anexo pp. 227–447.

## 1. Láminas nuevas

| Pág. | Clave | Lámina | Parte |
|---|---|---|---|
| 17 | N7 + A7 | Modelos del espectro (categorial, dimensional, transdiagnóstico) | I |
| 37 | N3 | Prevalencia de rasgos mixtos | III |
| 39 | N4 | Tratamiento de la depresión con rasgos mixtos | III |
| 40 | G3 | Estados mixtos según Ghaemi | III |
| 47 | N2 | Latencia diagnóstica | IV |
| 50 | B1 (A3 + A8) | Bipolaridad y trastorno límite | IV |
| 54 | N5 | Depresión psicótica | IV |
| 65 | N1 | Conversión de depresión unipolar a bipolar | V |
| 71 | N6 | Polaridad a lo largo de la vida | V |
| 84 | G1 | Duración de los ensayos: 6 frente a 8 semanas | VII |
| 86 | G2 + A2 | Antidepresivos en la depresión bipolar según Ghaemi | VII |
| 106 | T1 (A9 + A4) | Red transdiagnóstica (Kwon 2025, Zhuang 2026, Sorella 2019, Fusar-Poli 2019) | IX |
| 112 | G5 + A5 + A6 | Eutimizantes: definición estricta y evidencia | X |
| 135 | G6 + A1 | Antipsicóticos en la depresión bipolar | XII |
| 156 | G4 | Litio y suicidio | XIV |
| 162 | — | Lecturas I (material docente) | XV |
| 163 | — | Lecturas II (lecturas accesorias) | XV |

Las ampliaciones A1–A9 de la propuesta no se dibujan sobre láminas existentes. Van como tarjetas dentro de una lámina nueva o como lámina compañera, para no alterar los diseños previos.

## 2. Ghaemi como opinión de experto
Los juicios de Ghaemi (L01, L03–L05) llevan la clave epistémica **E (experto)** con su fecha y, cuando existe, el ensayo primario al lado. Ejemplo: en la lámina G1 la lectura de aripiprazol (positivo a 6 semanas, negativo a 8) se marca como E y se acompaña de los datos publicados. Cuando la cifra de Ghaemi y el resumen del ensayo difieren, se muestran las dos (p. ej., Tohen 2003: «≈2 puntos» según Ghaemi frente a 3,1 en el resumen).

## 3. Bibliografía
- Nuevas: **P217–P286** (verificadas en PubMed el 28-11-2026) y **L03–L06**:
  - L03 Ghaemi, *Clinical Psychopharmacology* (2019), ISBN 978-0-19-999548-6.
  - L04 Ghaemi (ed.), *Polypharmacy in Psychiatry* (2001), ISBN 0-8247-0776-1.
  - L05 Ghaemi, *The Psychiatry Letter* (2015–2018), edición recopilada del autor.
  - L06 Carlson, *Physiology of Behavior* (2022), ISBN 978-1-292-43028-7.
- P260 (Goodwin y Ghaemi 2000, *CNS Spectrums*) no está indexado en PubMed: se cita por DOI y se marca [δ].
- El método pasa a 285 artículos; el pie de bibliografía y la nota de cierre a P19–P286 y L01–L06.

## 4. Detalles de edición
- Las páginas de libro se escriben «pág.»/«págs.» para que el reasignador de páginas del atlas no las confunda con páginas internas.
- Las referencias a láminas nuevas se hacen por nombre («lámina de …»), no por número.
- `annex313.py` recibe una variable `VERSION`: las portadas del anexo muestran la versión del atlas que las construye (v3.14 aquí); la v3.13 se sigue pudiendo reconstruir igual.
- Índice: la parte I añade «modelos» y la XV «lecturas».
