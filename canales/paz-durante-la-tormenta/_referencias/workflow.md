# Workflow de producción

Cómo pasamos de una idea a un vídeo publicado en **Mongrid**, el canal de nico: tono místico de ayuda, para cualquier persona en un momento difícil, mercado de EEUU, contenido en inglés americano. Sirve para las 6 líneas de contenido y para el plan de pruebas (3 vídeos por semana; 3-6 minutos la mayoría, audios guiados de 8-15).

Está inspirado en un post de Reddit sobre canales *faceless* hechos con IA, pero adaptado a este canal. Las cifras de aquel post (ingresos, RPM) no están verificadas y no las usamos para nada.

## 1. Principios

Lo que tomamos del post y lo que cambiamos:

| El post dice | Aquí hacemos |
|---|---|
| Elegir nicho por RPM | El nicho ya está elegido por a quién ayuda. El dinero es consecuencia, no criterio. |
| Abrir con conflicto, dato impactante o giro | Abrir con **reconocimiento**: que quien escucha sienta en 5 segundos "esto va de mí". Nunca miedo, alarma ni clickbait. |
| Un *curiosity loop* cada 45 segundos | **Hilos de acompañamiento**: anunciar con calma lo que viene y cumplirlo. El ritmo es sereno, no ansioso. |
| 10 guiones de Claude el día 1 | Claude hace el **borrador**. Cada guion se reescribe a mano hasta que suena a nosotros. |
| Obsesión por el CTR | El CTR importa, pero la métrica principal es **espectadores recurrentes**. Un título que engaña sube el CTR y hunde la confianza. |
| Stack: una herramienta por tarea | Igual, con reglas de uso honesto de la IA (sección 6). |

Por qué importa: desde julio de 2025 YouTube llama "contenido inauténtico" al contenido repetitivo o producido en masa y no lo monetiza, se haga como se haga. Lo que nos protege es que cada vídeo tenga voz, criterio y detalles propios, no plantillas rellenadas.

## 2. Ciclo de producción por lotes (cada 2 semanas = 6 vídeos)

El trabajo está organizado como un espacio ICM (*Interpretable Context Methodology*): cada etapa es una carpeta numerada con su propio `CONTEXT.md`, que dice qué lee, qué hace y qué deja en su `output/`. La salida de una etapa es la entrada de la siguiente, y entre etapas hay una revisión humana. El mapa está en [../CONTEXT.md](../CONTEXT.md).

| Día | Etapas | Resultado |
|---|---|---|
| **1** | `01-ideas` | 6 fichas de tema, cada una con línea, modelo y fuentes |
| **2** | `02-guion` | 6 guiones reescritos a mano (`estado: revisado`) |
| **3** | `03-escenas` | Cada guion dividido en escenas, con texto de voz y prompt visual por escena |
| **4** | `04-voz` + `05-visuales` | Un clip de voz y una imagen por escena, con el mismo número |
| **5** | `06-montaje` + `07-publicacion` | 6 vídeos montados y programados (martes, jueves, domingo) |
| **Cada día de las 2 semanas** | `08-distribucion` | Shorts, clips para TikTok y Reels, pines, podcast y comunidad, según el calendario |
| **+7 y +30 días** | `09-metricas` | Ficha de cada vídeo y comparativa por línea y por modelo |

Durante las dos semanas: responder comentarios cada día (sección 7) y apuntar las preguntas nuevas en `01-ideas` para el siguiente lote.

## 3. Estructura fija: gancho, campana, ritual

### Formato corto y repetible

Los vídeos de Mongrid están pensados para **volver a ellos**: ligeros, emocionales, que se puedan escuchar otra vez la próxima noche difícil.

| Formato | Duración | Palabras (inglés) | Para qué |
|---|---|---|---|
| Vídeo corto | 3-6 min | 450-850 | La mayoría: cartas, consuelo, sabiduría antigua, parábolas, prácticas |
| Audio guiado | 8-15 min | 700-1.200 + silencios | Rituales para dormir o calmarse; los más repetibles |
| Short | 30-60 s | 70-140 | La frase para recordar de cada vídeo, con su pregunta de gancho; enlaza al vídeo completo |

Qué los hace repetibles:

- **Apertura ritual** siempre igual (después del gancho y la campana): una invitación a respirar. Ejemplo: *"Take a slow breath with me. You're safe here, just for these few minutes."*
- **Una sola idea por vídeo**, sin datos que caduquen ni referencias a fechas.
- **Una frase para recordar**, dicha dos veces: a mitad y al final.
- **Cierre ritual** siempre igual. Ejemplo: *"Keep this with you tonight: [frase]. And whenever the storm comes back, come back here. Mongrid will be waiting."*
- Música suave continua y un final que puede enlazar con el principio (bucle).

### Gancho (primeros 5 segundos)

Nada de "bienvenidos de nuevo al canal". El gancho no impacta, **acoge**.

**Regla fija: la primera frase, antes de los 5 segundos, es una pregunta** que se hace quien está pasando un mal momento, en sus propias palabras. Después, una imagen breve en la que se reconozca.

Tipos de gancho (el contenido va en inglés de EEUU):

- **Escena concreta**: "It's three in the morning, and your mind won't stop. Sound familiar?"
- **Lo que no se dice**: "Why is there a kind of tired nobody talks about?"
- **La pregunta íntima**: "Is it okay to feel relieved and guilty at the same time?"
- **Permiso**: "What if you didn't have to hold it all together tonight?"

Prohibido en el gancho: datos alarmantes, promesas ("this will change your life"), urgencia artificial, culpa, predicciones ("the universe is sending you a sign right now").

### Suscripción y campana (hacia el segundo 15)

**Regla fija de nico: en todos los vídeos, hacia el segundo 15, se pide suscribirse y activar la campana.** Con el tono del canal: una invitación, no una petición de favor. Una sola frase, y se sigue. Ejemplos:

- *"If you need a quiet place to come back to, subscribe and tap the bell, so Mongrid is here the next time the storm comes."*
- *"Subscribe and turn on the bell, and a little calm will find you on the nights you need it."*
- En los audios guiados, más bajito: *"If this helps, subscribe and tap the bell, so you can find your way back here."*

Variar la frase entre vídeos para que no suene a plantilla. En el guion va en su propia sección `## Campana (0:12-0:20)`.

### Promesa

Después de la campana, en una frase: qué se va a llevar quien escucha ("in the next few minutes, I want to leave you with one thing to hold on to tonight").

## 4. Prompt de guion

Copiar en Claude, elegir formato, rellenar los corchetes, pegar la ficha de tema de `01-ideas` y añadir al final el bloque "Para el prompt" del [modelo](modelos/README.md) elegido. El prompt está en inglés porque el guion se escribe directamente en inglés de EEUU (no se traduce del español: traducido suena a traducción). Es un punto de partida: el guion final siempre pasa por la sección 5.

```text
You are the scriptwriter for "Mongrid", a faceless YouTube channel in the United
States: a quiet, gently mystical refuge for anyone going through a hard time
(loss, a loved one's illness, caregiving, anxiety, loneliness, heartbreak,
exhaustion). The viewer often watches at night, alone, and comes back to the
same video more than once.

Write a [SHORT VIDEO of about 650-800 words, 4-5 minutes | GUIDED AUDIO of about
900-1,200 words plus silences, 8-15 minutes] script, read slowly, about:
[TOPIC]
Content line: [ancient wisdom | consolation | a letter for you | guided ritual |
parable or story | small practice]
The real question this comes from: [QUESTION OR COMMENT]
Sources you may use: [SOURCES]. Do not invent quotes, data or stories. Only
quote an author if you are certain of the quote (many quotes attributed to
Rumi, Buddha or Lao Tzu online are fake), and say who said it. A parable can
be invented, but present it as a tale ("There's an old story...").

Structure, always in this order:
1. Hook (0:00-0:05): the very first sentence is a question the viewer asks
   themselves. No greetings, no alarming facts, no promises, no clickbait.
2. A brief image they recognize themselves in (until ~0:12).
3. Subscribe + bell (~0:12-0:20): one gentle sentence in the channel's voice,
   e.g. "If you need a quiet place to come back to, subscribe and tap the bell,
   so Mongrid is here the next time the storm comes." Vary the wording.
4. Opening ritual, exactly: "Take a slow breath with me. You're safe here, just
   for these few minutes."
5. A simple promise: one sentence on what they'll take away.
6. A body in 2-3 short parts, one single idea for the whole video. Each part
   flows gently into the next. Include one line to remember and say it twice:
   once halfway through, once at the end.
7. A short breathing pause halfway through.
8. Closing ritual, exactly: "Keep this with you tonight: [line to remember].
   And whenever the storm comes back, come back here. Mongrid will be waiting."

Tone and style:
- Natural American English, second person ("you"), warm, short sentences, like
  someone speaking softly by candlelight. Light, not heavy: comforting images,
  room to breathe.
- Mystical as metaphor only: the night sky, the moon, stars, candles, the sea,
  old sages, the universe as a poetic image. Never predictions, signs, fate,
  astrology or tarot presented as truth, and no religious preaching.
- Timeless: no dates, news or numbers that will age, so it can be rewatched.
- Validate before advising. Never "you should", "you have to" or "stay
  positive". Never compare suffering.
- No medical advice: no treatments, medication, prognosis or symptoms.
- No promises of healing or of things getting better by a certain time.
- Avoid AI clichés ("in today's world", "let's dive in", "journey",
  "navigate", "it's not just X, it's Y"), bullet lists, and too many adjectives.
- Leave 1-2 gaps marked [PERSONAL DETAIL] for a real observation or memory.
- Write numbers in words so the voice reads them naturally.

At the end, outside the script, add:
- 3 titles (max 60 characters), honest and gentle. No shouting caps, no promises.
- 2 thumbnail ideas (image + text of max 4 words).
- Chapters with approximate timestamps.
- A Short (30-60 seconds): the hook question, the line to remember and a
  one-line invitation to the full video.
- Any claim in the script that should be fact-checked.
```

## 5. Reescritura humana (el paso que nos hace "auténticos")

Antes de pasar un guion a `revisado`:

- [ ] Rellenar los huecos `[PERSONAL DETAIL]` (o `[DETALLE PROPIO]` en guiones antiguos) con algo verdadero: una observación, una experiencia, algo leído en un comentario (anonimizado).
- [ ] Leerlo en voz alta entero. Cambiar todo lo que no diríamos así.
- [ ] Quitar frases hechas, listas y repeticiones de otros vídeos del canal.
- [ ] Comprobar que el gancho y la frase de la campana no se parecen a los de los 5 vídeos anteriores.
- [ ] Comprobar que lo místico es metáfora: nada de predicciones, señales ni promesas.
- [ ] Verificar cada cita, dato e historia contra su fuente. Si no se puede verificar, fuera.
- [ ] Historias reales (línea 05): solo con fuente pública o con permiso explícito. Si es un caso compuesto o ficticio, se dice en el vídeo.

## 6. Herramientas

| Tarea | Herramienta | Regla de uso |
|---|---|---|
| Investigación y borrador | Claude | Borrador, nunca versión final. |
| Voz | ElevenLabs (plan de pago) | Voces de librería en inglés de EEUU, una fija por línea de contenido. Nunca imitar a una persona real. Detalles en [voz-e-imagen.md](voz-e-imagen.md). |
| Imágenes y miniaturas | Midjourney (plan de pago) + stock (Pexels) | Estilo ilustrado fijo del canal, una imagen por escena, sincronizada con la narración. Nada de pacientes realistas generados por IA. Ver [voz-e-imagen.md](voz-e-imagen.md). |
| Movimiento | Runway / Pika, o zoom lento en CapCut | Poco y lento. Este canal se escucha más que se mira. |
| Edición | CapCut Pro / DaVinci Resolve | Subtítulos revisados a mano, capítulos, música suave sin letra. |
| Seguimiento | Este repo | Un `.md` por vídeo en cada etapa, con el mismo identificador (`AAAA-MM-DD-Lnn-titulo-corto`). |

Si un vídeo usa imágenes o voz realistas que alguien podría confundir con personas o hechos reales, se activa la etiqueta de contenido alterado o sintético al subirlo.

## 7. Seguridad y cuidado

Este canal lo ve gente en momentos muy frágiles. No es opcional.

- **Sin consejo médico.** Ni tratamientos, ni medicación, ni pronósticos.
- **Aviso fijo** en la descripción y, en los vídeos sensibles, también dicho en voz al final:
  > This channel offers emotional support and is not a substitute for medical or mental health care. If you're going through a very hard time or having thoughts of harming yourself, call or text 988 (Suicide & Crisis Lifeline, free, 24/7). In an emergency, call 911.
- **Teléfonos**: EEUU, 988 (llamada o SMS) y 911. Si en los comentarios escribe alguien de otro país, responder con la línea de ayuda de su país (buscarla antes de contestar).
- **Comentarios**: revisar a diario. Si alguien expresa ideas de hacerse daño, responder con calidez (en inglés) y con el 988, o la línea de su país si no está en EEUU, sin diagnosticar ni prometer. Fijar un comentario con los teléfonos en cada vídeo.
- **Privacidad**: nada de datos que identifiquen a quien escribe, aunque lo haya contado en público.

## 8. Títulos, miniaturas y CTR

- 3 títulos por vídeo. Elegir el que diría quien cuida, no el más llamativo.
- Usar "Probar y comparar" de YouTube Studio con 2 miniaturas (o títulos) en los vídeos en que dudemos.
- Estética de miniatura constante: noche índigo, luz dorada, mucho espacio, máximo 4 palabras.
- Un título que promete algo que el vídeo no da está prohibido, aunque suba el CTR.

## 9. Distribución orgánica

Adaptado del comentario de r/AppBuilding sobre canales de distribución sin publicidad:

| Canal | Cómo lo usamos aquí |
|---|---|
| **SEO** | Títulos y descripciones en inglés que responden a búsquedas reales en EEUU ("can't sleep anxiety", "feeling overwhelmed", "caregiver burnout", "comfort for hard times"). Descripción de 150-300 palabras con capítulos. |
| **AEO** (que los asistentes de IA nos citen) | Transcripción revisada y descripción que responde la pregunta en las 2 primeras frases. |
| **UGC** (contenido de la audiencia) | Cartas y preguntas de espectadores, con permiso y anonimizadas, como base de "Cartas al cuidador". |
| **Building in public** | Opcional: un post mensual en Comunidad contando qué hemos aprendido de los comentarios. Nunca cifras de ingresos. |
| **Contacto con quien lo necesita** | Ofrecer los vídeos como recurso gratuito a organizaciones de cuidadores y de pacientes de EEUU (por ejemplo, grupos locales de apoyo o trabajadores sociales de hospitales). Nunca mensajes en frío a personas concretas ni en grupos de duelo. |
| **Newsletter** | Más adelante: "A Letter from Mongrid", semanal, un texto corto y el vídeo de la semana. |
| **Lead magnet** | Más adelante: un audio guiado descargable para las noches difíciles. |

Empezar solo con SEO, AEO y UGC. El resto, cuando haya 20-30 vídeos.

El reparto por plataformas (Shorts, TikTok, Reels, Pinterest, podcast en Spotify y Reddit), los horarios y las playlists están en la etapa [`08-distribucion`](../08-distribucion/CONTEXT.md).

## 10. Apoyo directo

El canal se sostiene sobre todo con el apoyo voluntario de quien quiera y pueda, no con presión.

- **Desde el primer vídeo:** enlace a Ko-fi en la descripción (plantilla en [plantillas/descripcion.md](plantillas/descripcion.md)).
- **Al entrar en el Programa de Socios de YouTube** (hoy: 500 suscriptores, 3 vídeos públicos en 90 días y 3.000 horas de visualización en 12 meses; comprobar en YouTube Studio): activar Super Thanks y membresías. Los anuncios llegan más tarde (1.000 suscriptores y 4.000 horas).
- **Cómo se menciona en voz:** una frase al final, como mucho en 1 de cada 3 vídeos, después del mensaje de consuelo. Ejemplo: *"If you ever want to, and you're able to, support this channel, there's a link in the description. And if not, just being here means a lot."*
- **Nunca:** en los audios guiados, en el gancho, en vídeos sobre los momentos más duros, ni al responder a alguien que está mal. Nada de culpa ("without your help this channel will disappear").
- Las membresías, cuando lleguen, ofrecen extras sin dejar a nadie sin el contenido de ayuda: por ejemplo, audios guiados largos o la carta semanal antes.

## 11. Revisión

Se hace en la etapa [`09-metricas`](../09-metricas/CONTEXT.md):

- **A los 7 días**: primera lectura de cada vídeo (señal temprana, no se puntúa).
- **A los 30 días**: puntuación según el plan de pruebas (recurrentes 30 %, % medio visto 20 %, comentarios de ayuda por 1.000 vistas 20 %, CTR 15 %, suscriptores por 1.000 vistas 15 %).
- **Al final de las 6 semanas**: las 2 líneas mejor puntuadas pasan a ser el núcleo del canal, y los modelos que mejor funcionan se usan más. Este workflow se ajusta a ellas.
