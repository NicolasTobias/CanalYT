#!/usr/bin/env python3
"""Etapa 04 · Genera un clip de voz por escena con la API de ElevenLabs.

    ELEVENLABS_API_KEY=... python3 _herramientas/generar_voz.py <id> [--escenas E01-E05] [--rehacer]

- Lee la voz de la línea del vídeo (el "Lnn" del id) y los ajustes de config.json (sección "voz").
- Escribe 04-voz/output/<id>/E01.mp3 y E01.json (tiempos de cada carácter, para los subtítulos).
- No regenera un clip que ya existe (cada clip gasta créditos), salvo con --rehacer.
- Se salta las pausas y las escenas con [PERSONAL DETAIL] sin rellenar.
"""
import argparse
import base64
import json
import os
import sys
import urllib.request

import escenas as hoja

API = "https://api.elevenlabs.io/v1/text-to-speech/{voz}/with-timestamps?output_format=mp3_44100_128"
# Los modelos v3/v4 no aceptan previous_text/next_text.
MODELOS_CON_CONTEXTO = {"eleven_multilingual_v2", "eleven_turbo_v2_5", "eleven_flash_v2_5"}


def pedir(clave: str, voz: dict, texto: str, antes: str, despues: str) -> dict:
    cuerpo = {
        "text": texto,
        "model_id": voz["modelo"],
        "voice_settings": voz["ajustes"],
        "language_code": voz.get("idioma", "es"),
    }
    if voz["modelo"] in MODELOS_CON_CONTEXTO:
        cuerpo["previous_text"] = antes
        cuerpo["next_text"] = despues
    req = urllib.request.Request(
        API.format(voz=voz["voice_id"]),
        data=json.dumps(cuerpo).encode(),
        headers={"xi-api-key": clave, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("id")
    p.add_argument("--escenas", help='p. ej. "E01-E05" o "E01,E07"')
    p.add_argument("--rehacer", action="store_true", help="regenera aunque el clip exista (gasta créditos)")
    p.add_argument("--simular", action="store_true", help="solo cuenta caracteres, no llama a la API")
    a = p.parse_args()

    voz = hoja.voz_de(a.id)
    clave = os.environ.get("ELEVENLABS_API_KEY")
    if not clave and not a.simular:
        sys.exit("Falta la variable ELEVENLABS_API_KEY")

    todas = hoja.leer(a.id)
    elegidas = hoja.filtrar(todas, a.escenas)
    salida = hoja.CANAL / "04-voz" / "output" / a.id
    salida.mkdir(parents=True, exist_ok=True)

    con_voz = [e for e in todas if not e.es_pausa]
    hechas, caracteres, saltadas = 0, 0, []
    for e in elegidas:
        if e.es_pausa:
            continue
        if e.pendiente:
            saltadas.append(e.num)
            continue
        mp3 = salida / f"{e.num}.mp3"
        if mp3.exists() and not a.rehacer:
            continue
        caracteres += len(e.texto)
        if a.simular:
            continue
        i = con_voz.index(e)
        antes = " ".join(x.texto for x in con_voz[max(0, i - 2):i] if not x.pendiente)
        despues = con_voz[i + 1].texto if i + 1 < len(con_voz) and not con_voz[i + 1].pendiente else ""
        print(f"{e.num}: {e.texto[:60]}...", flush=True)
        r = pedir(clave, voz, e.texto, antes, despues)
        mp3.write_bytes(base64.b64decode(r["audio_base64"]))
        (salida / f"{e.num}.json").write_text(
            json.dumps({"texto": e.texto, "alignment": r.get("alignment")}, ensure_ascii=False), encoding="utf-8")
        hechas += 1

    print(f"\nClips nuevos: {hechas} · caracteres: {caracteres}")
    if saltadas:
        print(f"Saltadas por [PERSONAL DETAIL] sin rellenar: {', '.join(saltadas)}")


if __name__ == "__main__":
    main()
