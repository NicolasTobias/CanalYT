# 04 · Voz

## Entradas
- `../03-escenas/output/<id>.escenas.md`.
- `../_referencias/voz-e-imagen.md` §Voz (ajustes) y la tabla de voces por línea de `../CLAUDE.md`.

## Proceso
1. En ElevenLabs, con la voz asignada a la línea del vídeo y los ajustes fijos, generar **un clip por escena** con el texto de voz de la hoja.
2. Guardar cada clip como `output/<id>/E01.mp3`, `E02.mp3`... con el mismo número que su escena.
3. Las escenas de pausa no llevan clip: el silencio se pone en el montaje.
4. Escuchar todo seguido. Regenerar las escenas con mala entonación o pronunciación.

## Salidas
- `output/<id>/E01.mp3`... (se quedan en local, no se suben a git).
- En la hoja de escenas, apuntar la duración real de cada clip si cambia mucho.
- En el guion, `estado: voz`.

## Revisión antes de pasar a 06
- [ ] Mismo número de clips que escenas con voz.
- [ ] Ritmo pausado, sin cortes raros entre clips.
- [ ] Nombres propios y cifras bien pronunciados.
