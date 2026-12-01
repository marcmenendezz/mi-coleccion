# Biblioteca de juegos

Web estática (GitHub Pages) con los juegos que he jugado. Sin build: `index.html` lee `games.json` y las portadas de `covers/`.

## Añadir o editar un juego
1. Portada oficial en `covers/<id>.jpg` (máx. ~900 px de alto, JPEG). Fuentes que funcionan: GameTDB (`art.gametdb.com/<plat>/coverHQ/<ES|EN|US>/<ID>.jpg`, IDs en `gametdb.com/switchtdb.txt`), Steam (`library_600x900_2x.jpg`), Wikipedia como último recurso.
2. Añadir un objeto a `games.json`: `id` (slug), `title`, `saga`, `platform`, `genre`, `studio`, `released`, `played` (año en que lo jugué o null), `rating` (0-10 o null), `hours`, `medal` ("" | "terminado" | "100" | "platino"), `note`, `cover` (portada completa en covers/, se ve en la ficha), `ar` (ancho/alto de esa portada, 4 decimales), `thumb` (portada vertical 2:3, ver paso 3).
3. Portada vertical 2:3 (600x900) en `covers/g/<id>.jpg` y `thumb: "g/<id>.jpg"`: es la que se ve en la colección (todas iguales, sin recortes). Fuente: SteamGridDB (API v2, `/grids/game/<id>?dimensions=600x900&types=static`; pedir la clave al usuario, nunca guardarla en el repo) o la cápsula oficial de Steam `library_600x900_2x.jpg`. El registro de cuál se eligió está en `tools/portadas.json`.
4. Página del juego (`#juego-<id>`): banner `hero: "h/<id>.jpg"` (1920x620, SteamGridDB heroes o `library_hero` de Steam), logo `logo: "l/<id>.png"` (SteamGridDB logos, preferir idioma `es`; recortado y ≤640 px de ancho) y `accent` (#rrggbb, color vivo dominante de la portada con luminosidad 0.58-0.70). `box: false` oculta la "Caja original" cuando `cover` no es una caja física (arte de Steam).
5. Commit y push a `main`: GitHub Pages se actualiza en ~1 minuto.

Preferencias: portadas oficiales (nunca fotos propias), nada de etiquetas físico/digital, títulos en español.

## Fondo
Vídeos en bucle de MoeWalls en `bg/<id>-1080.mp4`, `bg/<id>-720.mp4` y `bg/<id>-poster.jpg`. El activo se elige en la constante `BG` de index.html (y el `<link rel=preload>` del head). Disponibles: `irithyll` (Irithyll of the Boreal Valley, Dark Souls III; activo) y `knight` (Fantasy Knight Ruined Blade). Comprimidos con ffmpeg (libx264, crf 27-29, 30 fps, sin audio).

## Información de la ficha
- Automática (la relleno yo): `synopsis` (2 frases en español, datos comprobados), `mc` + `mc_platform` (Metacritic de la plataforma en que jugó, sacado de la ficha de Wikipedia), `hltb` `{main, full}` en horas (HowLongToBeat; no en deportivos ni battle royale), `credits` `{dev, pub, dir, music}` (infobox de Wikipedia, máx. 3 nombres).
- Del usuario, todos opcionales y ocultos si están vacíos: `played` (año; alimenta el filtro por año), `started`/`finished` ("AAAA-MM"), `rating`, `medal`, `hours`, `note`, `favorite`, `team` ([{name, dex}] para Pokémon: sprites oficiales de PokeAPI por nº de Pokédex), `club` (modo Carrera), `moment`, `trophies` {got, total}.
