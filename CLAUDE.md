# Biblioteca de juegos

Web estática (GitHub Pages) con los juegos que he jugado. Sin build: `index.html` lee `games.json` y las portadas de `covers/`.

## Añadir o editar un juego
1. Portada oficial en `covers/<id>.jpg` (máx. ~900 px de alto, JPEG). Fuentes que funcionan: GameTDB (`art.gametdb.com/<plat>/coverHQ/<ES|EN|US>/<ID>.jpg`, IDs en `gametdb.com/switchtdb.txt`), Steam (`library_600x900_2x.jpg`), Wikipedia como último recurso.
2. Añadir un objeto a `games.json`: `id` (slug), `title`, `saga`, `platform`, `genre`, `studio`, `released`, `played` (año en que lo jugué o null), `rating` (0-10 o null), `hours`, `medal` ("" | "terminado" | "100" | "platino"), `note`, `cover` (nombre del archivo en covers/), `ar` (ancho/alto de la portada, 4 decimales: el marco toma esa forma).
3. Commit y push a `main`: GitHub Pages se actualiza en ~1 minuto.

Preferencias: portadas oficiales (nunca fotos propias), nada de etiquetas físico/digital, títulos en español.

## Fondo
`bg/bg-1080.mp4` y `bg/bg-720.mp4` (sin audio, bucle) + `bg/poster.jpg`. Origen: «Fantasy Knight Ruined Blade», MoeWalls (crédito en el pie de la página). Se comprimió con ffmpeg (libx264, crf 27-28, 30 fps).
