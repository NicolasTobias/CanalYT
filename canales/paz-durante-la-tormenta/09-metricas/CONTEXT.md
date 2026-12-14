# 09 · Métricas

Para saber cómo responde cada vídeo, cada línea y cada modelo.

## Entradas
- YouTube Studio → Estadísticas de cada vídeo (pestañas Alcance, Interacción y Audiencia).
- Comentarios del vídeo.

## Proceso
1. **A los 7 días**: añadir en `output/metricas.csv` una fila del vídeo con `dia=7`. Es una señal temprana, no se puntúa.
2. **A los 30 días**: añadir otra fila con `dia=30`.
   - `recurrentes_pct`: % de espectadores recurrentes del vídeo (Audiencia → espectadores nuevos y recurrentes).
   - `visto_pct`: porcentaje medio visualizado.
   - `ctr_pct`: CTR de impresiones.
   - `comentarios_ayuda`: número de comentarios que dicen que el vídeo les ha ayudado o acompañado (contarlos a mano).
   - `subs_ganados`, `vistas`.
3. Ejecutar `python3 puntuar.py` desde esta carpeta. Calcula las tasas por 1.000 vistas y la puntuación ponderada, y escribe `output/resumen.md` con el ranking por vídeo, por línea y por modelo.
4. Escribir 2-3 conclusiones al final de `output/resumen.md` y llevarlas a `01-ideas` del siguiente lote.

## Pesos (plan de pruebas)

| Métrica | Peso |
|---|---|
| Espectadores recurrentes | 30 % |
| % medio visto | 20 % |
| Comentarios de ayuda por 1.000 vistas | 20 % |
| CTR | 15 % |
| Suscriptores por 1.000 vistas | 15 % |

La puntuación es por puesto: en cada métrica, el mejor vídeo saca la nota más alta y el peor la más baja. Así se pueden comparar métricas con escalas distintas. Puntuación final de 0 a 100.

## Salidas
- `output/metricas.csv`: una fila por vídeo y medición.
- `output/resumen.md`: ranking y conclusiones (lo genera `puntuar.py`; las conclusiones se añaden a mano debajo de la marca).

## Revisión
- [ ] Al final de las 6 semanas del plan: elegir las 2 líneas núcleo del canal.

## Nota sobre "espectadores recurrentes"

Desde julio de 2025 YouTube Studio ya no muestra "espectadores nuevos y recurrentes": los sustituyó por espectadores **ocasionales** (ven el canal 1-5 de los últimos 12 meses) y **habituales** (6 o más). Mientras el canal sea nuevo, usar en `recurrentes_pct` el % de espectadores del vídeo que no son nuevos (ocasionales + habituales), y anotar la fuente en `resumen.md`.
