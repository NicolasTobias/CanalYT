# 06 · Montaje

## Entradas
- `../04-voz/output/<id>/` (clips de voz y sus tiempos).
- `../05-visuales/output/<id>/` (una imagen por escena, `E01.jpg`...).
- `../03-escenas/output/<id>.escenas.md` (orden, movimientos, pausas).
- `../config.json` §montaje (fundido, zoom, música).

## Proceso (automático)
1. En GitHub: **Actions → "Generar voz y montar vídeo" → Run workflow**. Marca "borrador" para una versión rápida en 720p.
   - Desde un ordenador con ffmpeg: `python3 _herramientas/montar.py <id> [--escenas E01-E05] [--musica pista.mp3] [--borrador]`.
2. El script pone cada imagen exactamente lo que dura su frase (más 0,6 s de respiro), con zoom lento del 5 % o paneo según la hoja, fundidos de 0,8 s, las pausas con su duración, la música por debajo (-22 dB) si hay una en `config.json` o `--musica`, y subtítulos con los tiempos reales de la voz.
3. Si falta la imagen de una escena, sale un fondo liso con su número, para poder revisar el ritmo antes de tener todas.
4. Al terminar, el vídeo y los subtítulos se descargan desde la ejecución de Actions (apartado *Artifacts*, 14 días).

## Salidas
- `output/<id>/<id>.mp4` (no se sube a git: se descarga de Actions).
- `output/<id>/<id>.srt`: súbelo a YouTube como subtítulos además de los quemados, o en su lugar con `--sin-subtitulos`.
- `output/<id>.montaje.md`: duración final, música usada (con licencia) y notas.
- En el guion, `status: montado`.

## Revisión antes de pasar a 07
- [ ] Ver el vídeo entero una vez, con auriculares.
- [ ] Cada imagen cambia cuando cambia la idea, no antes ni después.
- [ ] Subtítulos sin errores.
