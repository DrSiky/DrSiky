# Cambios v3.16 (30 nov 2026)

Pasa de 466 a 475 páginas (9 más que la v3.15.1: ocho láminas y un pliego de bibliografía que no cabía en el anterior; contenido pp. 3–180, método p. 181, catálogo de dosieres pp. 252–254, anexo pp. 255–475). Las ocho láminas salen de Goodwin y Jamison (L13, 2.ª ed., 2007): edad de inicio (p. 69), resultado a largo plazo (p. 82), comorbilidad (p. 99), manía aguda frente a placebo (p. 132), depresión bipolar frente a placebo y litio (p. 134), profilaxis (p. 139), suicidio bipolar (p. 169) y genética del suicidio (p. 170). Se genera con `python3 -I build_v316.py ATLAS_..._v3_11.pdf ATLAS_..._v3_16.pdf` (requiere `fonts-roboto-unhinted`). Código nuevo: `pages47.py` (láminas), `refs47.py` (L13), `build_v316.py` (copia de `build_v3151.py` con los cambios mínimos).

## Origen
Relación de la literatura sobre bipolaridad de la carpeta «Bipolaridad y otras güías» y de los libros (`/mnt/project-files/atlas/bipolaridad/relacion_bipolaridad_articulos_y_libros.md`). Se cotejaron por DOI los 49 DOI de la relación con las referencias del atlas: **48 ya figuraban** en P01–P327. Solo faltaba Durdurak et al., *Psychol Med* 2022 (10.1017/S0033291722003002), que no se ha incorporado porque no se leyó su contenido. Lo que faltaba de verdad era el tratado de Goodwin y Jamison.

## Láminas nuevas (ambas en la parte V)
| Pág. | Lámina | Fuente |
|---|---|---|
| 69 | Edad de inicio: de 28 a 22 años de media, con tres modas | L13 cap. 4, págs. 121–125 |
| 82 | Resultado a largo plazo: pocas remisiones completas | L13 cap. 4, págs. 141–146 |

No se ha retocado ninguna lámina anterior. Las cifras son las de estudios originales (1979–2005) tal como las recoge el libro de 2007, con el año de cada estudio. Los juicios de los autores se etiquetan como opinión de expertos de 2007.

## Bibliografía
- Nueva: **L13**, Goodwin FK, Jamison KR (con Ghaemi y otros), *Manic-Depressive Illness: Bipolar Disorders and Recurrent Depression*, 2.ª ed., Oxford University Press, 2007. ISBN 978-0-19-513579-4. Paginación impresa = página del PDF − 27.
- El pie de bibliografía y la nota de cierre pasan a L01–L13.

## Discrepancia señalada en la lámina de la p. 69
El texto de la pág. 121 del libro y la tabla 4–1 (pág. 123) describen de forma no coincidente la cohorte de Kupfer 2002. La lámina sigue el texto (cohorte de 1900–1939, 3,5 años mayor al inicio).

## Detalles de edición
- La tabla de correcciones de remisiones partidas (`STALE`) cambia de la p. 77 a la p. 78 y sus números se actualizan (el texto cita las pp. 87 y 92).
- Pendiente: la relación señala otros capítulos del libro (suicidio, tratamiento de mantenimiento, comorbilidad) que podrían dar láminas; se dejan para la siguiente versión.


### Observación sobre la fuente (lote 2)
En la tabla 18–1 de L13 (pág. 730) las filas suman 22 estudios y 3.335 pacientes, mientras que el total impreso es 20 y 2.137; la lámina de la p. 132 muestra las filas y señala la diferencia. Las respuestas de la figura 18–4 se leen del gráfico (±2 puntos) y se rotulan «≈».
