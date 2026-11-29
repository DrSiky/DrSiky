# Cambios v3.13 (28 nov 2026)

Pasa de 194 a 415 páginas: el contenido (pp. 3–146), el método, la bibliografía y el catálogo de dosieres (pp. 147–194) son los de la v3.12. Las pp. 195–415 son un anexo nuevo con los trece dosieres del Atlas Glífico como fichas técnicas independientes. Se genera con `python3 -I build_v313.py ATLAS_..._v3_11.pdf ATLAS_..._v3_13.pdf` (requiere el paquete `fonts-roboto-unhinted`).

## 1. Lámina de viraje (p. 75): cifras fechadas
Por decisión del autor, las cifras de viraje por fármaco (venlafaxina 15,1 %, sertralina 6,7 %, bupropión 5,4 %) se conservan. Ahora llevan la fecha («cifra preliminar · L02, 2006»), y la lámina añade la cronología del ensayo del Bipolar Collaborative Network, verificada en PubMed el 28-11-2026:

| Año | Fuente | Qué publica |
|---|---|---|
| 2001 | P214 (Post et al., *Bipolar Disord*) | Análisis intermedio antes de levantar el ciego. 64 pacientes y 95 fases agudas; 14 % de viraje con los tres fármacos agrupados. |
| 2003 | P215 (Post et al., *Bipolar Disord*) | 175 ensayos agudos; 9,1 % de viraje a hipomanía o manía, agrupado. |
| 2006 | L02 (El-Mallakh y Ghaemi, libro) | Cifras por fármaco, presentadas como preliminares de un ensayo aún inédito. |
| 2006 | P216 (Leverich et al., *Am J Psychiatry*) | No da la tasa por fármaco. Da la razón entre viraje completo e hipomanía breve en fase aguda: venlafaxina 3,60, sertralina 1,67, bupropión 0,85. |
| 2006 | P211 (Post et al., *Br J Psychiatry*) | 174 adultos. No da la tasa por fármaco; solo indica más viraje con venlafaxina. |

Así queda constancia de que las cifras por fármaco solo constan en una fuente secundaria de 2006 y de que ninguna publicación posterior da un comparador numérico por fármaco.

## 2. Bibliografía
- Nuevas: **P214**, **P215** y **P216**.
- P214 no tiene DOI en PubMed; su ficha muestra «PMID 11912569 | sin DOI en PubMed».
- El método pasa a 216 artículos verificados, y el pie y la nota de cierre a P19–P216.

## 3. Anexo · Fichas técnicas (pp. 195–415)

### Estructura
- **Portada general del anexo (p. 195)**, con la estética de la portada del atlas: índice D01–D13 con páginas enlazadas y nota de procedencia.
- **Una portada por ficha**, también con la estética del atlas. Cada una lleva:
  - el fármaco y el subtítulo del dosier;
  - la versión y la fecha que figuran en sus láminas;
  - el índice de sus láminas, con número de página y enlace;
  - las páginas del atlas que la citan como D##;
  - la advertencia de que sus fuentes primarias no se han verificado de nuevo.
- **Láminas:** se reproducen con su maquetación original. Son A4 apaisado ampliado a A3 por el factor √2, sin recorte ni retoque. Solo se añade el folio del atlas, en gris, en el hueco libre del pie.

### Orden
Las fichas siguen el orden D01–D13 del catálogo (litio, valproato, carbamazepina, lamotrigina, quetiapina, lurasidona, olanzapina ± fluoxetina, risperidona y paliperidona, aripiprazol, cariprazina, asenapina, ziprasidona y haloperidol). En el PDF que unió el autor iban en orden alfabético.

### Fuente de las láminas
- Las láminas se toman de los 13 PDF originales de la carpeta «Atlas Glífico - Dosieres bipolares» (10–18 nov 2026). Por página, contienen exactamente las mismas palabras que el PDF unido por el autor.
- Al unir los archivos, Vista Previa había redirigido a la p. 1 los 120 enlaces internos de los dosieres: el índice «Entradas al dosier» y los «Ver… →».
- En el anexo esos 120 enlaces apuntan a su lámina, y los 855 enlaces externos de los dosieres (CIMA, FDA, PubMed…) se conservan.
- `anexo_dosieres_v1.pdf` y `anexo_dosieres_v1.json` (fármaco, rótulo, título, fecha y versión por lámina) se guardan en el repositorio.

## 4. Navegación
- **Índice (p. 2):** «Estructura progresiva en quince partes y un anexo», con la fila «Anexo · Fichas técnicas» (pp. 195–415).
- **Catálogo (pp. 192–194):** cada tarjeta indica las páginas de su ficha y enlaza con su portada. La nota de cierre explica el anexo.
- **Citas D##:** las 300 citas D## del cuerpo enlazan con la portada de su ficha.
- **Marcadores PDF:** portada, índice, guía, las quince partes, método, catálogo, anexo y las trece fichas. El PDF se abre con el panel de marcadores visible.

## 5. Comprobado
- Texto de las pp. 1–194 comparado con la v3.12: solo cambian las pp. 1, 2, 75, 147, 148–191 (pie bibliográfico y fichas nuevas) y 192–194.
- 223 enlaces externos del cuerpo; 300 citas D## y 220 enlaces de portadas y catálogo, todos con destino válido.
- Los 120 enlaces internos de los dosieres apuntan a la lámina correcta, y sus rectángulos coinciden con los del original escalado.
- Revisión visual de las pp. 2, 75, 191, 192, 194, 195, 196, 197, 310 y 373.
