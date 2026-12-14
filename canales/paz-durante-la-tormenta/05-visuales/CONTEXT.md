# 05 · Visuales

## Entradas
- `../03-escenas/output/<id>.escenas.md` (prompt de cada escena).
- `../_referencias/voz-e-imagen.md` §Imagen (estilo, licencias).

## Proceso
1. Generar la imagen de cada escena con su prompt más el bloque de estilo del canal. Hoy se hace con el **conector de ElevenLabs desde Claude** (modelo `gpt-image-2.5-sunburst`, 16:9, unos 95 créditos por imagen; sale a 1280x720 y el montaje la amplía). Midjourney con `--sref` sigue valiendo si se quiere más control.
2. Guardarla como `output/<id>/E01.jpg` (JPG calidad alta, unos 200 KB), con el mismo número que su escena.
3. Clips animados: de momento el montaje automático aplica un zoom lento también a las escenas marcadas como "animated clip". Si se genera un clip de verdad (imagen a vídeo), guardarlo como `E01.mp4` y montarlo a mano.
4. Si se usa material de stock (Pexels), guardarlo igual y apuntar el enlace en la hoja de escenas.
5. Generar las miniaturas (sin texto; el texto se pone en el editor).

## Salidas
- `output/<id>/E01.jpg`... (se suben a git para que el montaje automático las encuentre).
- `miniatura-A.png`, `miniatura-B.png` en local.
- En el guion, `status: visuales`.

## Revisión antes de pasar a 06
- [ ] Todas las imágenes tienen el mismo estilo.
- [ ] Ninguna parece una foto real de una persona, un paciente o un hecho real.
- [ ] Nada de manos o caras deformes, ni texto basura dentro de la imagen.
