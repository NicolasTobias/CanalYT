# Paz Durante la Tormenta

Guiones y material del canal de YouTube *faceless* de apoyo emocional para personas que acompañan a un familiar con una enfermedad grave. Para el mercado de EEUU: el contenido (guiones, títulos, descripciones) va en inglés americano; los documentos de trabajo, en español. Nombre provisional en inglés: *Peace in the Storm*.

## Cómo está organizado

La carpeta sigue el método **ICM** (*Interpretable Context Methodology*): cada etapa de la producción es una carpeta numerada con su `CONTEXT.md` (qué lee, qué hace, qué escribe) y su `output/`. La salida de una etapa es la entrada de la siguiente.

| Archivo o carpeta | Qué es |
|---|---|
| [CLAUDE.md](CLAUDE.md) | Identidad del canal, reglas fijas y configuración (voz, estilo, Ko-fi) |
| [CONTEXT.md](CONTEXT.md) | Mapa de etapas: empieza por aquí |
| `01-ideas/` | Fichas de tema por lote |
| `02-guion/` | Guiones |
| `03-escenas/` | Guion dividido en escenas, con texto de voz y prompt visual |
| `04-voz/` | Clips de voz de ElevenLabs, uno por escena (en local) |
| `05-visuales/` | Imágenes, una por escena (en local) |
| `06-montaje/` | Notas de montaje de cada vídeo |
| `07-publicacion/` | Títulos, descripciones, miniaturas y comentario fijado |
| `08-metricas/` | Métricas a 7 y 30 días, ranking por vídeo, línea y modelo |
| `_referencias/` | Workflow, modelos de guion, guía de voz e imagen y plantillas |

## Líneas de contenido

| Código | Línea |
|---|---|
| L01 | Estoicismo aplicado al cuidado |
| L02 | Filosofía del consuelo |
| L03 | Cartas al cuidador |
| L04 | Audios guiados (respiración, calma, descanso) |
| L05 | Historias (reales con permiso, o casos compuestos declarados) |
| L06 | Psicología práctica |

## Identificador de cada vídeo

`AAAA-MM-DD-Lnn-titulo-corto` (fecha de publicación, línea y título corto). Se repite en todas las etapas: `02-guion/output/<id>.md`, `03-escenas/output/<id>.escenas.md`, `04-voz/output/<id>/E01.mp3`...

Los audios, imágenes y vídeos no se suben a git (ver `.gitignore`); se guardan en local con la misma estructura.
