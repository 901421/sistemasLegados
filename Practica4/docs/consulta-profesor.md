# Consulta al profesor: recuperación de programas

Sin enviar por correo. El método completo está en `docs/memoria-recuperacion.md`.

**Respuesta del profesor (2026-12-02, según Imad):** se puede hacer lo necesario para recuperar los bloques, incluido cambiar algún bit, siempre que sea razonable, se pueda demostrar y quede documentado; no vale inventar un bloque entero. Responde a la pregunta 4 y a A4 (`docs/requisitos.md`). Sigue pendiente la 5 (A7, devolución de la cinta).

## Qué se ha hecho

Los conversores de la web no sacan los bloques grandes de algunos programas. Se han decodificado con programas propios en Python, que deshacen la deformación de la onda y buscan los bits más probables. En los tramos con muy poca señal se comparan secuencias de bits candidatas con la onda grabada. Con esos bits se genera un wav limpio, y ese wav es el que se convierte a tzx con `audio2tape`. Al tzx se le añaden pausas y marcas de «parar la cinta» entre programas, sin cambiar los datos.

Hay tres casos distintos:

- **Lectura directa** (Cobra): no se ha cambiado ningún bit.
- **Reconstrucción por la onda** (tres zonas de Rambo): los bits los elige el programa.
- **Corrección manual** (una zona de Rambo): 3 bytes de un gráfico, deducidos de las filas vecinas.

No se rellenan los huecos en los que la onda no permite decidir (Goonies).

## Dudas sobre el guion

| Duda | Guion | Si la respuesta es «no» |
|---|---|---|
| Wav intermedio | «crear un fichero tzx a partir de un fichero wav» | Habría que usar solo lo que saquen los conversores de la grabación original |
| Reconstrucción y corrección manual | «crear y procesar un wav de mejor calidad» | Rambo pasaría a no recuperado y quedaría como reintento documentado |
| Juntar tomas (A4) | «un fichero tzx por cada cara» | **Respondida (2026-12-02): sí, documentando de qué toma sale cada bloque** |
| Combinar tomas dentro de un bloque | «un fichero tzx por cada cara» | **Respondida (2026-12-02): sí, si es razonable, demostrable y queda documentado** |
| Devolución de la cinta (A7) | — | — |

## Correo

**Asunto:** Sistemas Legados, práctica 4: dudas sobre la recuperación de programas

Buenas tardes:

Soy Imad, NIP 901421, y estoy haciendo la práctica 4 de forma individual. Ya he digitalizado las dos caras de la cinta, salvo el principio de la cara A, y tengo cuatro programas que cargan en FUSE. Antes de entregar quería consultarle unas dudas:

1. Los conversores de la web no sacan algunos bloques de mi grabación, así que los decodifico con programas en Python. Con los bits obtenidos genero un wav limpio, lo paso a tzx con audio2tape y añado marcas de parada entre programas. ¿Es válido, o el tzx tiene que salir directamente del wav grabado?
2. En un programa (Rambo) hay tres zonas con muy poca señal. Los bits los elige el programa comparando las secuencias posibles con la onda grabada. ¿Puedo entregarlo como recuperado si explico en la memoria que esas zonas están reconstruidas?
3. En ese mismo programa corregí además a mano 3 bytes de un gráfico, deducidos de las filas vecinas, cuando ya sabía que el checksum fallaba. Con ellos el checksum es correcto y el juego carga. ¿Lo acepta si lo indico, o prefiere que conste como no recuperado?
4. ¿Puede el tzx de una cara juntar bloques de varias grabaciones de esa cara, indicando de cuál sale cada uno? ¿Y combinar dos grabaciones dentro de un mismo bloque, tomando en cada zona la lectura más clara y comprobando después el checksum y la carga en FUSE?
5. ¿Hay que devolver la cinta? Si es así, ¿cuándo y dónde?

Si le resulta útil, le puedo enviar los programas y los wav.

Un saludo,
Imad
