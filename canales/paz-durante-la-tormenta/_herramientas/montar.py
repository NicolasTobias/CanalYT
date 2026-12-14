#!/usr/bin/env python3
"""Etapa 06 · Monta el vídeo: cada imagen sobre su clip de voz, con zoom lento, fundidos,
música de fondo opcional y subtítulos.

    python3 _herramientas/montar.py <id> [--escenas E01-E05] [--musica pista.mp3] [--sin-subtitulos] [--borrador]

Lee:
- 03-escenas/output/<id>.escenas.md  (orden, movimiento, duración de las pausas)
- 04-voz/output/<id>/E01.mp3 (+ E01.json con los tiempos, si existe)
- 05-visuales/output/<id>/E01.png | .jpg | .webp
Escribe:
- 06-montaje/output/<id>/<id>.mp4  (no se sube a git)
- 06-montaje/output/<id>/<id>.srt  (para subirlo a YouTube como subtítulos)

Si falta la imagen de una escena, pone un fondo liso con su número, para poder probar el montaje
antes de tener todas las imágenes. Las escenas con voz pero sin clip se saltan con un aviso.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import escenas as hoja

ANCHO, ALTO, FPS = 1920, 1080, 30


def ffprobe_dur(f: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def ff(args: list[str]) -> None:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args])
    if r.returncode:
        sys.exit(f"ffmpeg falló: {' '.join(args)[:300]}")


def buscar_imagen(carpeta: Path, num: str) -> Path | None:
    for ext in ("png", "jpg", "jpeg", "webp"):
        f = carpeta / f"{num}.{ext}"
        if f.exists():
            return f
    return None


def filtro_movimiento(mov: str, frames: int, zoom: float) -> str:
    """zoompan sobre una imagen ampliada a 4K para que el movimiento no tiemble."""
    m = mov.lower()
    paso = f"{zoom - 1:.4f}*on/{frames}"
    if "still" in m or "fijo" in m:
        z = "1"
        x, y = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif "out" in m or "fuera" in m:
        z = f"{zoom:.4f}-{paso}"
        x, y = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif "pan" in m:
        z = f"{zoom:.4f}"
        x, y = f"(iw-iw/zoom)*on/{frames}", "ih/2-(ih/zoom/2)"
    else:  # zoom lento hacia dentro, y por defecto
        z = f"1+{paso}"
        x, y = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    return (f"scale={ANCHO * 2}:{ALTO * 2}:force_original_aspect_ratio=increase,crop={ANCHO * 2}:{ALTO * 2},"
            f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={ANCHO}x{ALTO}:fps={FPS},format=yuv420p")


# ---------- subtítulos ----------

def trocear(texto: str, maximo: int = 84) -> list[str]:
    """Parte el texto en frases cortas (como mucho dos líneas de ~42 caracteres)."""
    piezas = re.split(r"(?<=[.!?:…])\s+", texto)
    out: list[str] = []
    for p in piezas:
        while len(p) > maximo:
            corte = max(p.rfind(", ", 0, maximo), p.rfind(" ", 0, maximo))
            corte = corte if corte > 20 else maximo
            out.append(p[:corte + 1].strip())
            p = p[corte + 1:].strip()
        if p:
            out.append(p)
    return out


def tiempos_trozos(texto: str, trozos: list[str], dur: float, align: dict | None) -> list[tuple[float, float]]:
    """Inicio y fin de cada trozo dentro del clip: con los tiempos de ElevenLabs si los hay,
    si no, en proporción a los caracteres."""
    res, pos = [], 0
    for t in trozos:
        i = texto.find(t, pos)
        i = pos if i < 0 else i
        j = i + len(t)
        pos = j
        if align and align.get("character_start_times_seconds"):
            ini = align["character_start_times_seconds"]
            fin = align["character_end_times_seconds"]
            a = ini[min(i, len(ini) - 1)]
            b = fin[min(j - 1, len(fin) - 1)]
        else:
            a, b = dur * i / len(texto), dur * j / len(texto)
        res.append((a, b))
    return res


def srt_tiempo(s: float) -> str:
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s_, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s_:02},{ms:03}"


def partir_lineas(t: str, ancho: int = 42) -> str:
    if len(t) <= ancho:
        return t
    medio = len(t) // 2
    corte = min((i for i, c in enumerate(t) if c == " "), key=lambda i: abs(i - medio), default=-1)
    return t if corte < 0 else t[:corte] + "\n" + t[corte + 1:]


# ---------- montaje ----------

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("id")
    p.add_argument("--escenas", help='p. ej. "E01-E05"')
    p.add_argument("--musica", help="pista de música (si no, la de config.json, si existe)")
    p.add_argument("--sin-subtitulos", action="store_true", help="no quema los subtítulos en la imagen")
    p.add_argument("--borrador", action="store_true", help="720p y más rápido, para revisar")
    a = p.parse_args()

    global ANCHO, ALTO
    if a.borrador:
        ANCHO, ALTO = 1280, 720

    cfg = hoja.config().get("montaje", {})
    fundido = float(cfg.get("fundido_s", 0.8))
    cola = float(cfg.get("silencio_tras_frase_s", 0.6))
    zoom = float(cfg.get("zoom", 1.05))

    voz_dir = hoja.CANAL / "04-voz" / "output" / a.id
    img_dir = hoja.CANAL / "05-visuales" / "output" / a.id
    salida = hoja.CANAL / "06-montaje" / "output" / a.id
    salida.mkdir(parents=True, exist_ok=True)

    # 1. Qué escenas entran y cuánto dura cada una
    plan = []
    for e in hoja.filtrar(hoja.leer(a.id), a.escenas):
        mp3 = None if e.es_pausa else voz_dir / f"{e.num}.mp3"
        if mp3 is not None and not mp3.exists():
            print(f"Aviso: {e.num} no tiene clip de voz, la salto.")
            continue
        voz = ffprobe_dur(mp3) if mp3 else 0.0
        dur = (voz + cola) if mp3 else e.duracion
        al = voz_dir / f"{e.num}.json"
        align = json.loads(al.read_text(encoding="utf-8")).get("alignment") if al.exists() else None
        plan.append(dict(e=e, mp3=mp3, voz=voz, dur=dur + fundido, img=buscar_imagen(img_dir, e.num), align=align))
    if not plan:
        sys.exit("No hay ninguna escena que montar.")
    faltan = [x["e"].num for x in plan if x["img"] is None]
    if faltan:
        print(f"Aviso: sin imagen (uso un fondo liso): {', '.join(faltan)}")

    # Cada escena empieza cuando acaba la anterior menos el fundido.
    t = 0.0
    for x in plan:
        x["inicio"] = t
        t += x["dur"] - fundido
    total = t + fundido

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # 2. Un clip de vídeo mudo por escena
        for k, x in enumerate(plan):
            frames = int(round(x["dur"] * FPS))
            seg = tmp / f"{k:03}.mp4"
            if x["img"]:
                ff(["-loop", "1", "-i", str(x["img"]), "-vf", filtro_movimiento(x["e"].movimiento, frames, zoom),
                    "-frames:v", str(frames), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(seg)])
            else:
                ff(["-f", "lavfi", "-i", f"color=c=0x2f3a46:s={ANCHO}x{ALTO}:r={FPS}",
                    "-vf", f"drawtext=text='{x['e'].num}':fontcolor=0xf2c27b:fontsize={ALTO // 8}:"
                           f"x=(w-text_w)/2:y=(h-text_h)/2,format=yuv420p",
                    "-frames:v", str(frames), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(seg)])
            print(f"  vídeo {x['e'].num} ({x['dur']:.1f} s)", flush=True)

        # 3. Unir con fundidos encadenados (xfade)
        ins, graf, prev = [], [], "0:v"
        for k in range(len(plan)):
            ins += ["-i", str(tmp / f"{k:03}.mp4")]
        for k in range(1, len(plan)):
            sal = f"v{k}"
            graf.append(f"[{prev}][{k}:v]xfade=transition=fade:duration={fundido}:offset={plan[k]['inicio']:.3f}[{sal}]")
            prev = sal
        graf.append(f"[{prev}]fade=t=in:st=0:d=1,fade=t=out:st={max(total - 1.5, 0):.3f}:d=1.5[vout]")
        mudo = tmp / "mudo.mp4"
        ff([*ins, "-filter_complex", ";".join(graf), "-map", "[vout]",
            "-c:v", "libx264", "-preset", "medium" if not a.borrador else "veryfast", "-crf", "20", str(mudo)])

        # 4. Pista de voz: cada clip en su sitio (empieza al terminar el fundido de entrada)
        ains, amix = [], []
        voces = [x for x in plan if x["mp3"]]
        for k, x in enumerate(voces):
            ains += ["-i", str(x["mp3"])]
            ms = int(round((x["inicio"] + (fundido if x is not plan[0] else 0.3)) * 1000))
            x["voz_inicio"] = ms / 1000
            amix.append(f"[{k}:a]aresample=48000,adelay={ms}|{ms}[a{k}]")
        n = len(voces)
        musica = a.musica or cfg.get("musica")
        musica = (hoja.CANAL / musica) if musica and not Path(musica).is_absolute() else (Path(musica) if musica else None)
        mezcla = "".join(f"[a{k}]" for k in range(n))
        if musica and musica.exists():
            ains += ["-stream_loop", "-1", "-i", str(musica)]
            db = float(cfg.get("musica_db", -22))
            amix.append(f"[{n}:a]aresample=48000,volume={db}dB,atrim=0:{total:.3f},"
                        f"afade=t=in:d=2,afade=t=out:st={max(total - 3, 0):.3f}:d=3[mus]")
            mezcla += "[mus]"
            n += 1
        elif musica:
            print(f"Aviso: no encuentro la música {musica}; sigo sin música.")
        amix.append(f"{mezcla}amix=inputs={n}:normalize=0:duration=longest,apad,atrim=0:{total:.3f}[aout]")
        audio = tmp / "audio.m4a"
        ff([*ains, "-filter_complex", ";".join(amix), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(audio)])

        # 5. Subtítulos (.srt) con los tiempos reales de la voz
        srt = salida / f"{a.id}.srt"
        lineas, i = [], 1
        for x in voces:
            e = x["e"]
            trozos = trocear(e.texto)
            for (ini, fin), tx in zip(tiempos_trozos(e.texto, trozos, x["voz"], x["align"]), trozos):
                lineas.append(f"{i}\n{srt_tiempo(x['voz_inicio'] + ini)} --> "
                              f"{srt_tiempo(x['voz_inicio'] + max(fin, ini + 0.8))}\n{partir_lineas(tx)}\n")
                i += 1
        srt.write_text("\n".join(lineas), encoding="utf-8")

        # 6. Juntar imagen, audio y (opcional) subtítulos quemados
        mp4 = salida / f"{a.id}.mp4"
        vf = []
        if not a.sin_subtitulos:
            copia = tmp / "subs.srt"
            shutil.copy(srt, copia)
            estilo = ("FontName=DejaVu Sans,FontSize=15,PrimaryColour=&H00F5F5F5,OutlineColour=&H80000000,"
                      "BorderStyle=1,Outline=1.2,Shadow=0,MarginV=40")
            vf = ["-vf", f"subtitles={copia}:force_style='{estilo}'"]
        ff(["-i", str(mudo), "-i", str(audio), *vf, "-map", "0:v", "-map", "1:a",
            "-c:v", "libx264", "-preset", "medium" if not a.borrador else "veryfast", "-crf", "20",
            "-c:a", "copy", "-movflags", "+faststart", "-shortest", str(mp4)])

    m, s = divmod(int(total), 60)
    print(f"\nListo: {mp4.relative_to(hoja.CANAL)} ({m}:{s:02}, {len(plan)} escenas)")
    print(f"Subtítulos: {srt.relative_to(hoja.CANAL)}")


if __name__ == "__main__":
    main()
