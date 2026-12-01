# Biblioteca de juegos

Web estática (GitHub Pages) con los juegos que he jugado. Sin build: `index.html` lee `games.json` y las portadas de `covers/`.

## Añadir o editar un juego
1. Portada oficial en `covers/<id>.jpg` (máx. ~900 px de alto, JPEG). Fuentes que funcionan: GameTDB (`art.gametdb.com/<plat>/coverHQ/<ES|EN|US>/<ID>.jpg`, IDs en `gametdb.com/switchtdb.txt`), Steam (`library_600x900_2x.jpg`), Wikipedia como último recurso.
2. Añadir un objeto a `games.json`: `id` (slug), `title`, `saga`, `platform`, `genre`, `studio`, `released`, `played` (año en que lo jugué o null), `rating` (0-10 o null), `hours`, `medal` ("" | "terminado" | "100" | "platino"), `note`, `cover` (portada completa en covers/, se ve en la ficha), `ar` (ancho/alto de esa portada, 4 decimales), `thumb` (lo rellena el script).
3. Ejecutar `python3 tools/thumbs.py .`: recorta todas las portadas a 3:4 (600x800) en `covers/c/` para la colección (todas del mismo tamaño). Si un recorte corta el logo o deja franjas de plataforma, ajustar ese juego en `tools/crop.json` (`trim` = [arriba, derecha, abajo, izquierda] en fracción; `fx`/`fy` = posición del recorte 0..1) y revisar `tools/_hoja.jpg`.
4. Commit y push a `main`: GitHub Pages se actualiza en ~1 minuto.

Preferencias: portadas oficiales (nunca fotos propias), nada de etiquetas físico/digital, títulos en español.

## Fondo
Vídeos en bucle de MoeWalls en `bg/<id>-1080.mp4`, `bg/<id>-720.mp4` y `bg/<id>-poster.jpg`. El activo se elige en la constante `BG` de index.html (y el `<link rel=preload>` del head). Disponibles: `irithyll` (Irithyll of the Boreal Valley, Dark Souls III; activo) y `knight` (Fantasy Knight Ruined Blade). Comprimidos con ffmpeg (libx264, crf 27-29, 30 fps, sin audio).
