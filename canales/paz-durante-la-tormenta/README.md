# Mongrid

Guiones y material de **Mongrid**, el canal de YouTube de nico: un refugio *faceless* con tono místico para cualquier persona que esté pasando un momento difícil (las personas que cuidan a un familiar enfermo siguen siendo un grupo clave). Vídeos emocionales, ligeros y para ver varias veces. Para el mercado de EEUU: el contenido va en inglés americano; los documentos de trabajo, en español. La carpeta conserva el nombre del proyecto original (*Paz Durante la Tormenta*) para no romper rutas.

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
| `08-distribucion/` | Shorts, TikTok, Reels, Pinterest, podcast, playlists y calendario de publicación |
| `09-metricas/` | Métricas a 7 y 30 días, ranking por vídeo, línea y modelo |
| `_referencias/` | Workflow, modelos de guion, guía de voz e imagen y plantillas |

## Líneas de contenido

| Código | Línea | En Mongrid |
|---|---|---|
| L01 | Sabiduría antigua | Estoicos y sabios antiguos, con imágenes de noche y estrellas |
| L02 | Consuelo | Filosofía del consuelo para cuando todo pesa |
| L03 | Cartas para ti | "A letter for when...": cartas breves para un momento concreto |
| L04 | Rituales y audios guiados | Respiración, calma y sueño; los más largos y repetibles |
| L05 | Parábolas e historias | Cuentos y parábolas (declarados como tales) o historias reales con permiso |
| L06 | Pequeñas prácticas | Psicología práctica en forma de gestos sencillos |

## Identificador de cada vídeo

`AAAA-MM-DD-Lnn-titulo-corto` (fecha de publicación, línea y título corto). Se repite en todas las etapas: `02-guion/output/<id>.md`, `03-escenas/output/<id>.escenas.md`, `04-voz/output/<id>/E01.mp3`...

Los audios, imágenes y vídeos no se suben a git (ver `.gitignore`); se guardan en local con la misma estructura.
