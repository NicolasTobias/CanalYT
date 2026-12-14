"""Lee la hoja de escenas (03-escenas/output/<id>.escenas.md) y la configuración del canal.

Lo usan generar_voz.py (etapa 04) y montar.py (etapa 06).
"""
import json
import re
from dataclasses import dataclass
from pathlib import Path

CANAL = Path(__file__).resolve().parent.parent

FILA = re.compile(
    r"^\|\s*(?P<num>[EP]\d+[a-z]?)\s*\|\s*(?P<parte>[^|]*)\|\s*(?P<inicio>[^|]*)\|\s*(?P<dur>[^|]*)\|"
    r"\s*(?P<texto>.*?)\s*\|\s*`(?P<prompt>[^`]*)`\s*\|\s*(?P<mov>[^|]*)\|\s*$"
)


@dataclass
class Escena:
    num: str          # E01, E07a, P01...
    parte: str
    duracion: float   # segundos previstos en la hoja
    texto: str        # texto de voz ("" en las pausas)
    prompt: str       # prompt visual
    movimiento: str

    @property
    def es_pausa(self) -> bool:
        return self.num.startswith("P") or not self.texto

    @property
    def pendiente(self) -> bool:
        """Tiene un hueco [PERSONAL DETAIL] (o [DETALLE PROPIO]) sin rellenar."""
        return "[PERSONAL DETAIL" in self.texto or "[DETALLE PROPIO" in self.texto


def config() -> dict:
    return json.loads((CANAL / "config.json").read_text(encoding="utf-8"))


def leer(video_id: str) -> list[Escena]:
    hoja = CANAL / "03-escenas" / "output" / f"{video_id}.escenas.md"
    escenas = []
    for linea in hoja.read_text(encoding="utf-8").splitlines():
        m = FILA.match(linea)
        if not m:
            continue
        texto = m["texto"].strip()
        if texto.startswith("—") or texto.startswith("-"):
            texto = ""
        dur = re.search(r"[\d,.]+", m["dur"])
        escenas.append(Escena(
            num=m["num"],
            parte=m["parte"].strip(),
            duracion=float(dur.group().replace(",", ".")) if dur else 5.0,
            texto=texto,
            prompt=m["prompt"].strip(),
            movimiento=m["mov"].strip(),
        ))
    if not escenas:
        raise SystemExit(f"No he encontrado escenas en {hoja}")
    return escenas


def filtrar(escenas: list[Escena], rango: str | None) -> list[Escena]:
    """rango: "E01-E05", "E01,E07,P01" o None (todas)."""
    if not rango:
        return escenas
    nums = [e.num for e in escenas]
    elegidas: set[str] = set()
    for trozo in rango.split(","):
        trozo = trozo.strip().upper()
        if "-" in trozo:
            a, b = trozo.split("-")
            i, j = nums.index(a), nums.index(b)
            elegidas.update(nums[i:j + 1])
        elif trozo:
            elegidas.add(trozo)
    return [e for e in escenas if e.num.upper() in elegidas]


def voz_de(video_id: str) -> dict:
    """Voz de la línea del vídeo (L01...L06 en el id) con los ajustes comunes."""
    cfg = config()["voz"]
    m = re.search(r"-(L\d\d)-", video_id)
    if not m:
        raise SystemExit(f"El id {video_id} no lleva la línea (Lnn)")
    linea = cfg["por_linea"].get(m.group(1)) or {}
    if not linea.get("voice_id"):
        raise SystemExit(f"Falta voice_id para {m.group(1)} en config.json (voz.por_linea)")
    return {**cfg, **linea}
