# Mapa de etapas

<!-- ICM capa 1: enrutador. Qué etapa hace qué, en qué orden, y qué recursos compartidos hay. -->

## Etapas

| Etapa | Qué hace | Lee | Escribe en `output/` | Revisión humana antes de pasar |
|---|---|---|---|---|
| [01-ideas](01-ideas/CONTEXT.md) | Elegir temas a partir de preguntas reales y asignar línea y modelo | Comentarios, `09-metricas/output/resumen.md` | `lote-NN.md` con 6 fichas de tema | ¿Cada tema sale de una pregunta real? |
| [02-guion](02-guion/CONTEXT.md) | Escribir el guion con el modelo elegido y reescribirlo a mano | Ficha de `01`, modelo, workflow §3-5 | `<id>.md` | Detalles propios, fuentes, seguridad |
| [03-escenas](03-escenas/CONTEXT.md) | Dividir el guion en escenas con texto de voz y prompt visual | Guion de `02` | `<id>.escenas.md` | Cada escena = una idea y una imagen |
| [04-voz](04-voz/CONTEXT.md) | Generar un clip de voz por escena en ElevenLabs | Escenas de `03` | `<id>/E01.mp3`... (no se suben a git) | Escuchar entero: ritmo, pronunciación |
| [05-visuales](05-visuales/CONTEXT.md) | Generar una imagen por escena con el estilo del canal | Escenas de `03` | `<id>/E01.png`... (no se suben a git) | Coherencia de estilo, nada realista engañoso |
| [06-montaje](06-montaje/CONTEXT.md) | Montar cada imagen sobre su clip, música, subtítulos | `04` + `05` | `<id>.montaje.md` + vídeo final (local) | Ver el vídeo entero una vez |
| [07-publicacion](07-publicacion/CONTEXT.md) | Título, miniatura, descripción, comentario fijado, programación | Guion, plantilla de descripción | `lote-NN.md` | Aviso, teléfonos, Ko-fi, capítulos |
| [08-distribucion](08-distribucion/CONTEXT.md) | Llevar cada vídeo a Shorts, TikTok, Reels, Pinterest, podcast y playlists, en su día y hora | Vídeo final de `06`, ficha de `07` | `lote-NN.md` con lo publicado y dónde | ¿Cada clip enlaza al vídeo completo? ¿Sin marcas de agua? |
| [09-metricas](09-metricas/CONTEXT.md) | Medir a 7 y 30 días y comparar por vídeo, línea y modelo | YouTube Studio | `metricas.csv`, `resumen.md` | ¿Qué cambiamos en el siguiente lote? |

## Qué etapa para cada tarea

- "Ideas para el próximo lote" → `01-ideas`
- "Escribe / mejora un guion" → `02-guion`
- "Prepara las imágenes / prompts" → `03-escenas` y luego `05-visuales`
- "Genera la voz" → `04-voz`
- "Descripción, títulos, miniaturas" → `07-publicacion`
- "Shorts, TikTok, Reels, Pinterest, podcast, playlists, horarios" → `08-distribucion`
- "¿Cómo va el canal?" → `09-metricas`

## Recursos compartidos (`_referencias/`)

| Archivo | Para qué |
|---|---|
| [workflow.md](_referencias/workflow.md) | Principios, ganchos, prompt de guion, seguridad, CTR, distribución, apoyo directo |
| [modelos/](_referencias/modelos/README.md) | 8 modelos de guion inspirados en Storyteller Tactics |
| [voz-e-imagen.md](_referencias/voz-e-imagen.md) | Voz de ElevenLabs, estilo visual y cómo sincronizar escena a escena |
| [plantillas/](_referencias/plantillas/) | Guion, escenas, descripción y ficha de métricas |

## Estado de cada vídeo

El campo `estado` del guion avanza con las etapas: `borrador → revisado → escenas → voz → visuales → montado → programado → publicado`.
