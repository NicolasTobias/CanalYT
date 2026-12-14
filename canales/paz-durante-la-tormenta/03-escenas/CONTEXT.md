# 03 · Escenas

Aquí el guion se convierte en la hoja de producción: lo que se dice y lo que se ve, escena a escena.

## Entradas
- `../02-guion/output/<id>.md` en `estado: revisado`.
- `../_referencias/voz-e-imagen.md` (estilo visual y reglas de escena).
- `../_referencias/plantillas/escenas.md`.

## Proceso
1. Dividir la narración en escenas: una idea = una escena = una imagen. Entre 5 y 15 segundos cada una (unas 12-38 palabras en inglés).
2. Para cada escena escribir: número (`E01`...), texto exacto de voz, prompt visual con el estilo del canal y movimiento (zoom, paneo o clip animado).
3. Las pausas del guion son escenas sin voz: se indica la duración y la imagen.
3b. Marcar con `[SHORT]` las escenas que forman el Short de 30-60 s (pregunta, frase para recordar, cierre), para sacarlo del mismo material en vertical 9:16.
4. Calcular la duración estimada (palabras ÷ 2,5 segundos). La duración real la da después el clip de voz.

## Salidas
- `output/<id>.escenas.md`.
- En el guion, `estado: escenas`.

## Revisión antes de pasar a 04 y 05
- [ ] El texto de voz de todas las escenas, junto, es exactamente el guion.
- [ ] Ninguna escena supera los 15 segundos con una sola imagen.
- [ ] Ningún prompt pide caras realistas, pacientes, hospitales con detalle médico ni texto dentro de la imagen.
