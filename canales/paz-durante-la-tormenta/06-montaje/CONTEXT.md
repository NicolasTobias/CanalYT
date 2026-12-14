# 06 · Montaje

## Entradas
- `../04-voz/output/<id>/` (clips de voz).
- `../05-visuales/output/<id>/` (imágenes y clips).
- `../03-escenas/output/<id>.escenas.md` (orden, movimientos, pausas).
- `../_referencias/voz-e-imagen.md` §Sincronización.

## Proceso
1. En CapCut (o DaVinci), poner los clips de voz `E01`... en orden en la pista de audio.
2. Poner cada imagen en la pista de vídeo, ajustada al inicio y al final de su clip de voz.
3. Aplicar el movimiento indicado (zoom lento del 3-5 %, paneo) y fundidos de 0,5-1 s entre escenas.
4. Insertar las pausas (imagen + música, sin voz) con la duración de la hoja.
5. Música de fondo suave, sin letra, por debajo de la voz (unos -20 a -25 dB respecto a la voz).
6. Subtítulos automáticos, revisados a mano.
7. Exportar en 1080p o 4K.

## Salidas
- `output/<id>.montaje.md`: duración final, música usada (con licencia) y notas.
- El vídeo final en local.
- En el guion, `estado: montado`.

## Revisión antes de pasar a 07
- [ ] Ver el vídeo entero una vez, con auriculares.
- [ ] Cada imagen cambia cuando cambia la idea, no antes ni después.
- [ ] Subtítulos sin errores.
