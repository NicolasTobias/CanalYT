# 04 · Voz

## Entradas
- `../03-escenas/output/<id>.escenas.md`.
- La voz de la línea del vídeo y los ajustes, en `../config.json` (y en legible en `../CLAUDE.md`).

## Proceso (automático)
1. En GitHub: **Actions → "Generar voz y montar vídeo" → Run workflow**, con el id del vídeo. Para probar, pon unas pocas escenas (`E01-E05`).
   - Desde un ordenador: `ELEVENLABS_API_KEY=... python3 _herramientas/generar_voz.py <id> [--escenas E01-E05]`.
2. El script genera **un clip por escena** con la voz de la línea (`L01`... en el id) y guarda `output/<id>/E01.mp3` y `E01.json` (tiempos de cada letra, para los subtítulos).
3. No rehace un clip que ya existe (cada clip gasta créditos). Para rehacer uno, bórralo y vuelve a lanzar, o usa `--rehacer` con `--escenas`.
4. Se salta las pausas y las escenas con `[PERSONAL DETAIL]` sin rellenar.
5. Escuchar todo seguido. Regenerar las escenas con mala entonación o pronunciación.

Hace falta el secreto `ELEVENLABS_API_KEY` en el repositorio (Settings → Secrets and variables → Actions). Un vídeo de 7 minutos gasta unos 5.000 créditos. `--simular` cuenta los caracteres sin gastar nada.

## Salidas
- `output/<id>/E01.mp3` + `E01.json`... (se suben a git, unos 7 MB por vídeo).
- En el guion, `status: voz`.

## Revisión antes de pasar a 06
- [ ] Mismo número de clips que escenas con voz.
- [ ] Ritmo pausado, sin cortes raros entre clips.
- [ ] Nombres propios y cifras bien pronunciados.
