# Cambios v3.15 (29 nov 2026)

Pasa de 447 a 459 páginas. Incorpora los artículos añadidos a la carpeta «Bipolaridad y otras güías» después de construir la v3.14 (archivos modificados entre el 28-11-2026, 22:05, y el 29-11-2026, 06:16): 7 láminas nuevas y 22 referencias nuevas (P287–P308). Se genera con `python3 -I build_v315.py ATLAS_..._v3_11.pdf ATLAS_..._v3_15.pdf` (requiere `fonts-roboto-unhinted`). Código nuevo: `pages44.py` (láminas), `refs44.py` (bibliografía).

Estructura: contenido pp. 3–170, método p. 171, bibliografía pp. 172–235, catálogo de dosieres pp. 236–238, anexo pp. 239–459.

## 1. Láminas nuevas

| Pág. | Lámina | Parte | Fuentes |
|---|---|---|---|
| 41 | Estados mixtos graves: seis subtipos fenomenológicos (2014) | III | P293 |
| 73 | Polaridad predominante: cohortes, definiciones y contradicciones | V | P287–P292 |
| 79 | Funcionamiento, cognición y síntomas residuales en la eutimia | V | P294–P296 |
| 96 | Patología dual: psicosis, ánimo y consumo de sustancias | VII | P304–P308 |
| 111 | Marcadores en investigación: autorregistro diario y neuroimagen | IX | P297–P299 |
| 122 | Guía de la British Association for Psychopharmacology, 2016 | X | P300, P301 |
| 163 | Litio: siete afirmaciones contra los mitos y un Delphi, 2023–2025 | XIV | P302, P303 |

Como en la v3.14, no se ha retocado ninguna lámina anterior; las nuevas se intercalan junto a la lámina con la que dialogan.

## 2. Qué aporta cada lámina
- **Polaridad V.** Con la misma muestra india (P291, 773 pacientes, 2021), la polaridad indeterminada pasa del 33,6 % (regla de Barcelona) al 12,3 % (índice de Harvard). Tres cohortes discrepan sobre el suicidio: más intentos en la depresiva (Rosa 2008), en la maníaca (Belizario 2018) o menos en la maníaca (Pallaskorpi 2019). Se muestran las tres, sin conciliar.
- **Mixtos graves.** Perugi 2014: en 202 TB I ingresados y candidatos a TEC, el 61,9 % no era predominantemente maníaco ni depresivo. Se advierte el sesgo de muestra.
- **Funcionamiento.** Grover 2021: en remisión clínica, el 79,8 % conserva algún síntoma residual (umbral de 1 punto, muy sensible). Gitlin y Miklowitz 2017: depresión subumbral y déficit cognitivo son los correlatos más fuertes del mal funcionamiento.
- **Patología dual.** La revisión de alcance de Ricci 2025 solo halla ECA en psicosis por cannabis y metanfetamina; ninguno en cocaína ni alucinógenos. La quetiapina en patología dual (Mosca 2026) es un estudio abierto de 28 pacientes sin grupo control: evidencia preliminar. Solmi 2017 resume el perfil de seguridad de 18 antipsicóticos.
- **Marcadores.** Mood Zoom (Tsanas 2016) distingue TB de TLP por la variabilidad diaria; la conectividad de la red de recompensa (Xi 2021) clasifica con una precisión del 68,75 %. Se presentan como hipótesis, no como pruebas diagnósticas.
- **BAP 2016.** Tabla comparativa con NICE CG185 tomada de las tablas 6 y 7 de la guía. Se recuerda la fecha: las indicaciones autorizadas han cambiado desde entonces.
- **Litio II.** Fiorillo 2023 y el Delphi de Sampogna 2025 (100 psiquiatras italianos) se citan como opinión de experto. Ambos llevan beca sin restricciones de Angelini Pharma, y así consta en la lámina y en la nota de cierre de la bibliografía.

## 3. Archivos de la carpeta que no generan referencia nueva
- `1-s2.0-S0924977X11002616-main.pdf` (Popovic 2012, índice de polaridad): ya era P89.
- Duplicados: `1-s2.0-S0165032718304701-main (1).pdf` y `1-s2.0-S0165178121002924-main (1).pdf`.

## 4. Bibliografía
- Nuevas: **P287–P308**, verificadas en PubMed el 29-11-2026 (PMID comprobado por DOI o por cita).
- El método pasa a 307 artículos; el pie de bibliografía y la nota de cierre, a P19–P308.
- La nota de cierre deja constancia de que P302 y P303 son documentos de consenso financiados por un fabricante.

## 5. Detalles de edición
- El último pliego de la bibliografía admite como máximo 3 fichas, para que la nota de cierre no tape el pie (con 4 fichas se solapaban).
- Rótulos de versión: portada, anexo (`annex313.VERSION = 'v3.15'`), pie y metadatos del PDF a 29-11-2026.

## 6. Revisión del 29-11-2026 (segunda pasada)
- **p. 96 (patología dual):** la segunda fila de fichas (Solmi P308 y «Por qué aquí») se montaba sobre la primera porque partía de una altura fija; ahora se coloca debajo de la fila anterior.
- **Remisiones internas:** se cotejaron las 377 remisiones «p./pp.» de las pp. 3–171 con el título de la página de destino. Solo una apuntaba mal: en la p. 77, «curso inducido (p. 90 y 31)» pasa a «(pp. 85 y 90)». El segundo número estaba en otra línea y no se remapeaba desde la v3.9; la cabecera de la lámina ya decía «pp. 75–76, 85, 90 y 112». Se corrige con `STALE`/`fix_stale` en `build_v315.py`.
- **Números de página del CDDR de la OMS** (p. 5: «N3, p. 240» y «CDDR (p. 235)»; p. 52; p. 171): son páginas del documento externo, no del atlas, y ya figuraban así en la v3.11. Se dejan como están.
- Los rangos de las partes citados en las pp. 3, 42 y 113 coinciden con las cabeceras reales (I 4–17 … XV 165–170).
