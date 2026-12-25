# El espectro depresivo mayor

Obra complementaria del atlas clínico-geométrico del espectro afectivo, dedicada a las depresiones no maniacodepresivas.

- `fuentes_lista.txt`: etiquetas y PMID. `fuentes.py` los descarga de PubMed, comprueba autor y año y escribe `fuentes.json`.
- `lienzo.py`: página, tipografía y piezas gráficas. Cualquier desbordamiento de texto detiene la compilación.
- `laminas_categoria.py` y `laminas_criterio.py`: láminas de la parte I (capítulos 1 a 3).
- `laminas_sintesis.py`: guía de lectura y síntesis de capítulo. Los manuales sin registro en PubMed (N##) están en `lienzo.NORMAS`.
- El orden de las láminas se fija en `construir.LAMINAS`; las remisiones internas usan `lienzo.PAG`.
- `construir.py`: `python3 construir.py salida.pdf`. Requiere `reportlab` y las fuentes Roboto (`fonts-roboto-unhinted`).
