# Prototipo v4.0 · lámina monográfica de asenapina (29-nov-2026)

Primer entregable del plan de consolidación (Claude Doc del plan, sección 4). No modifica la v3.15: se construye aparte.

    python3 -I proto_v40_asenapina.py PROTOTIPO_v4_0_asenapina.pdf

## Contenido

- **Pliego A · banda temporal local (1990–2026)**, escala rota en 2008, con tres carriles:
  evidencia (ensayos, post hoc, red de Cipriani, registros de ClinicalTrials.gov); autorizaciones y guías
  (FDA, EMA, AEMPS, CANMAT 2013, 2018 y 2021); discurso de los manuales (Stahl 2008, 2010, 2013, 2021;
  Prescriber's Guide 2021; Ghaemi 2008 y 2019; Schatzberg 2024), todo fechado y marcado E.
- **Pliego B**: origen en la mianserina (Org 5222, Organon, 1990); receptorama en pKi con una sola fuente
  (ficha de la FDA, rev. 1/2025), coloreado según la hipótesis antidepresiva de los manuales y los predictores
  de Fountoulakis, Kelsoe y Akiskal 2012; discrepancia sobre 5-HT1A (ficha frente a Ghaemi 2019 y estudios
  preclínicos discordantes); estado de la evidencia en depresión; tarjeta «Qué prevalece».
- **Fichas bibliográficas** P309–P327, N7–N10 y L07–L12 (refs45.py), metadatos verificados el 29-nov-2026.

## Hallazgos que matizan la hipótesis de partida

- La Prescriber's Guide de 2021 conserva la «perla» antidepresiva; solo la 5.ª edición del tratado de Stahl
  retira el párrafo del perfil antidepresivo teórico.
- El agonismo parcial 5-HT1A que cita Ghaemi (2019) tiene apoyo en electrofisiología de rata (2009, 2015),
  pero la ficha de la FDA y otros estudios (2017, 2023) describen antagonismo o agonismo despreciable.
- El HR de recurrencia depresiva de Szegedi 2018 (post hoc) es 0,35 (0,12–1,02) en el dosier D11, mientras
  el resumen de los autores lo da como significativo; la lámina muestra las dos cosas.
- El único ensayo en depresión bipolar (NCT01807741) se interrumpió en 2017 sin resultados.

## Pendiente para integrar en la v4.0

Numeración definitiva, parte del libro y remisiones cruzadas (p. 58 y D11); revisar si conviene añadir la
BAP 2016 (P300) al carril de guías tras cotejar su texto sobre la asenapina.

## Integración en la v3.15.1 (29-nov-2026)

A petición del autor, los dos pliegos se integran también en el atlas vigente mientras se construye la v4.0:

    python3 -I build_v3151.py ATLAS_..._v3_11.pdf ATLAS_..._v3_15_1.pdf

466 pp. Los pliegos quedan en las pp. 126–127 (parte XI), justo después de «Manía aguda: magnitud comparada»
(p. 125); las 27 fichas nuevas cierran la bibliografía (pp. 238–242). En la versión integrada, la cita de página de
Ghaemi se escribe «pág. 125» para que el remapeo de remisiones internas no la confunda con una página del atlas.
