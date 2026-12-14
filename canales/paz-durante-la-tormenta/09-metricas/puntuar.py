#!/usr/bin/env python3
"""Puntúa los vídeos a 30 días según el plan de pruebas y escribe output/resumen.md.

Uso: python3 puntuar.py  (desde la carpeta 09-metricas)
Solo usa la biblioteca estándar.
"""
import csv
import os
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(AQUI, "output", "metricas.csv")
RESUMEN = os.path.join(AQUI, "output", "resumen.md")
MARCA = "<!-- conclusiones: escribe debajo de esta línea; no se borra al regenerar -->"

PESOS = {
    "recurrentes_pct": 0.30,
    "visto_pct": 0.20,
    "ayuda_por_mil": 0.20,
    "ctr_pct": 0.15,
    "subs_por_mil": 0.15,
}


def num(v):
    try:
        return float(str(v).replace(",", "."))
    except ValueError:
        return 0.0


def leer():
    with open(CSV, newline="", encoding="utf-8") as f:
        filas = [r for r in csv.DictReader(f) if r.get("id")]
    videos = []
    for r in filas:
        if r["dia"].strip() != "30":
            continue
        vistas = num(r["vistas"]) or 1
        videos.append({
            "id": r["id"],
            "linea": r["linea"],
            "modelo": r["modelo"],
            "vistas": int(num(r["vistas"])),
            "recurrentes_pct": num(r["recurrentes_pct"]),
            "visto_pct": num(r["visto_pct"]),
            "ctr_pct": num(r["ctr_pct"]),
            "ayuda_por_mil": num(r["comentarios_ayuda"]) * 1000 / vistas,
            "subs_por_mil": num(r["subs_ganados"]) * 1000 / vistas,
        })
    return videos


def puntuar(videos):
    n = len(videos)
    for v in videos:
        v["puntos"] = 0.0
    for metrica, peso in PESOS.items():
        orden = sorted(videos, key=lambda v: v[metrica])
        for puesto, v in enumerate(orden):
            nota = 1.0 if n == 1 else puesto / (n - 1)
            v["puntos"] += nota * peso * 100
    return sorted(videos, key=lambda v: v["puntos"], reverse=True)


def agrupar(videos, clave):
    grupos = defaultdict(list)
    for v in videos:
        grupos[v[clave]].append(v["puntos"])
    return sorted(((k, sum(p) / len(p), len(p)) for k, p in grupos.items()),
                  key=lambda x: x[1], reverse=True)


def main():
    videos = puntuar(leer())
    conclusiones = ""
    if os.path.exists(RESUMEN):
        texto = open(RESUMEN, encoding="utf-8").read()
        if MARCA in texto:
            conclusiones = texto.split(MARCA, 1)[1]
    out = ["# Resumen de métricas (a 30 días)", "",
           "Generado por `puntuar.py`. Puntuación de 0 a 100 por puesto ponderado.", ""]
    if not videos:
        out += ["Todavía no hay vídeos con medición a 30 días.", ""]
    else:
        out += ["## Por vídeo", "",
                "| # | Vídeo | Línea | Modelo | Puntos | Recurrentes % | Visto % | Ayuda/1.000 | CTR % | Subs/1.000 | Vistas |",
                "|---|---|---|---|---|---|---|---|---|---|---|"]
        for i, v in enumerate(videos, 1):
            out.append(f"| {i} | {v['id']} | {v['linea']} | {v['modelo']} | {v['puntos']:.0f} | "
                       f"{v['recurrentes_pct']:.1f} | {v['visto_pct']:.1f} | {v['ayuda_por_mil']:.2f} | "
                       f"{v['ctr_pct']:.1f} | {v['subs_por_mil']:.2f} | {v['vistas']} |")
        for titulo, clave in (("Por línea", "linea"), ("Por modelo", "modelo")):
            out += ["", f"## {titulo}", "", "| Puesto | " + titulo[4:].capitalize() + " | Puntos medios | Vídeos |",
                    "|---|---|---|---|"]
            for i, (k, media, cuantos) in enumerate(agrupar(videos, clave), 1):
                out.append(f"| {i} | {k} | {media:.0f} | {cuantos} |")
        out.append("")
    out += ["## Conclusiones", "", MARCA]
    with open(RESUMEN, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + (conclusiones if conclusiones else "\n"))
    print(f"{len(videos)} vídeos puntuados → {RESUMEN}")


if __name__ == "__main__":
    main()
