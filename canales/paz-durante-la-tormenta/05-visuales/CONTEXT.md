# 05 · Visuales

## Entradas
- `../03-escenas/output/<id>.escenas.md` (prompt de cada escena).
- `../_referencias/voz-e-imagen.md` §Imagen (estilo, imagen ancla, licencias).

## Proceso
1. Generar en Midjourney la imagen de cada escena con su prompt (16:9, con `--sref` de la imagen ancla del canal).
2. Elegir la mejor de las 4 variantes y guardarla como `output/<id>/E01.png`, con el mismo número que su escena.
3. Para las escenas marcadas como "clip animado", generar 5 segundos de movimiento a partir de la imagen (Runway u otra herramienta de imagen a vídeo) y guardarlo como `E01.mp4`.
4. Si se usa material de stock (Pexels), guardarlo igual y apuntar el enlace en la hoja de escenas.
5. Generar las miniaturas (sin texto; el texto se pone en el editor).

## Salidas
- `output/<id>/E01.png`... y `miniatura-A.png`, `miniatura-B.png` (en local, no se suben a git).
- En el guion, `estado: visuales`.

## Revisión antes de pasar a 06
- [ ] Todas las imágenes tienen el mismo estilo.
- [ ] Ninguna parece una foto real de una persona, un paciente o un hecho real.
- [ ] Nada de manos o caras deformes, ni texto basura dentro de la imagen.
