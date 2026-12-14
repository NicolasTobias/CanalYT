# Workflow de producción

Cómo pasamos de una idea a un vídeo publicado en *Paz Durante la Tormenta* (en inglés, *Peace in the Storm*, para el mercado de EEUU). Sirve para las 6 líneas de contenido y para el plan de pruebas (3 vídeos por semana, 8-12 minutos).

Está inspirado en un post de Reddit sobre canales *faceless* hechos con IA, pero adaptado a este canal. Las cifras de aquel post (ingresos, RPM) no están verificadas y no las usamos para nada.

## 1. Principios

Lo que tomamos del post y lo que cambiamos:

| El post dice | Aquí hacemos |
|---|---|
| Elegir nicho por RPM | El nicho ya está elegido por a quién ayuda. El dinero es consecuencia, no criterio. |
| Abrir con conflicto, dato impactante o giro | Abrir con **reconocimiento**: que quien cuida sienta en 5 segundos "esto va de mí". Nunca miedo, alarma ni clickbait. |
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
| **5** | `06-montaje` + `07-publicacion` | 6 vídeos montados y programados (lunes, miércoles, viernes) |
| **+7 y +30 días** | `08-metricas` | Ficha de cada vídeo y comparativa por línea y por modelo |

Durante las dos semanas: responder comentarios cada día (sección 7) y apuntar las preguntas nuevas en `01-ideas` para el siguiente lote.

## 3. Ganchos empáticos (primeros 5-30 segundos)

El post tiene razón en una cosa: nada de "bienvenidos de nuevo al canal". Pero aquí el gancho no impacta, **acoge**.

**Regla fija: la primera frase, antes de los 5 segundos, es una pregunta** que se hace quien cuida, en sus propias palabras. Después, antes de los 30 segundos, una escena en la que se reconozca.

Tipos de gancho que funcionan en este nicho (el contenido va en inglés de EEUU):

- **Escena concreta**: "It's three in the morning. She's finally asleep. And instead of resting, you're lying there staring at the ceiling."
- **Lo que no se dice**: "There's a kind of tired nobody talks about, because it feels like you're not allowed to have it."
- **La pregunta que se hace quien cuida**: "Is it normal to feel relieved when you finally leave the hospital?"
- **Permiso**: "If you couldn't hold it all together today, this video is for you."

Prohibido en el gancho: datos alarmantes sobre la enfermedad, promesas ("this will change everything"), urgencia artificial, culpa.

Después del gancho, en una frase: qué se va a llevar quien escucha ("in the next few minutes, I want to share three things that help me on the hard nights").

## 4. Prompt de guion

Copiar en Claude, rellenar los corchetes, pegar la ficha de tema de `01-ideas` y añadir al final el bloque "Para el prompt" del [modelo](modelos/README.md) elegido. El prompt está en inglés porque el guion se escribe directamente en inglés de EEUU (no se traduce del español: traducido suena a traducción). Es un punto de partida: el guion final siempre pasa por la sección 5.

```text
You are the scriptwriter for "Peace in the Storm", a YouTube channel offering
emotional support to family caregivers in the United States: people caring for
a parent, spouse, child or other loved one with a serious illness. The viewer is
often exhausted, scared, guilty or very alone. They often watch at night, in a
hospital waiting room, or in the car in a parking lot.

Write a script of about [1,250-1,600] words (8-12 minutes, read slowly) about:
[TOPIC]
Content line: [stoicism | philosophy of consolation | letter to the caregiver |
guided audio | story | practical psychology]
The real question this comes from: [QUESTION OR COMMENT]
Sources you may use: [SOURCES]. Do not invent quotes, data or stories. Only
quote an author if you are certain of the quote, and say who said it.

Structure:
1. Hook (max 30 s): the very first sentence, under 5 seconds, is a question the
   caregiver asks themselves. Then a concrete scene, or something they feel and
   don't say out loud. No greetings, no alarming facts, no promises, no
   clickbait. The goal is for them to think "this is about me."
2. A simple promise: one sentence on what they will take away.
3. A body in 3-4 parts. Each part opens with a line that connects to the last
   one and calmly says what comes next (a "thread of companionship", not
   suspense). Each part includes something concrete they can do or think today.
4. An explicit pause halfway through: invite them to breathe or stop for a moment.
5. Closing: a message of comfort that doesn't minimize what they're living, one
   line to remember, and a gentle invitation to come back ("if this kept you
   company, I'll be here on Wednesday"). No pushy requests for likes.

Tone and style:
- Natural American English, second person ("you"), warm, short sentences, like
  someone speaking softly to a friend. Use US settings and vocabulary (ER,
  hospice, insurance calls, the pharmacy, the parking garage, a casserole from a
  neighbor). Avoid British spellings and idioms.
- Validate before advising. Never "you should", "you have to" or "stay
  positive". Never compare suffering.
- No medical advice: no treatments, medication, prognosis or symptoms. If the
  topic gets close to medical, point to their care team.
- No spiritual promises or promises of healing.
- Avoid AI clichés ("in today's world", "let's dive in", "in conclusion",
  "it's not just X, it's Y", "journey", "navigate"), bullet lists, and too many
  adjectives.
- Leave 2-3 gaps marked [PERSONAL DETAIL] where I will add a real observation,
  memory or example.
- Write numbers in words so the voice reads them naturally.

At the end, outside the script, add:
- 3 titles (max 60 characters), honest, matching what the person would search
  or feel. No shouting caps, no promises.
- 2 thumbnail ideas (image + text of max 4 words).
- 3-5 chapters with approximate timestamps.
- Any claim in the script that should be fact-checked.
```

## 5. Reescritura humana (el paso que nos hace "auténticos")

Antes de pasar un guion a `revisado`:

- [ ] Rellenar los huecos `[PERSONAL DETAIL]` (o `[DETALLE PROPIO]` en guiones antiguos) con algo verdadero: una observación, una experiencia, algo leído en un comentario (anonimizado).
- [ ] Leerlo en voz alta entero. Cambiar todo lo que no diríamos así.
- [ ] Quitar frases hechas, listas y repeticiones de otros vídeos del canal.
- [ ] Comprobar que el gancho no se parece a los de los 5 vídeos anteriores.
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
- Estética de miniatura constante: luz cálida, mucho espacio, máximo 4 palabras.
- Un título que promete algo que el vídeo no da está prohibido, aunque suba el CTR.

## 9. Distribución orgánica

Adaptado del comentario de r/AppBuilding sobre canales de distribución sin publicidad:

| Canal | Cómo lo usamos aquí |
|---|---|
| **SEO** | Títulos y descripciones en inglés que responden a búsquedas reales en EEUU ("caregiver burnout", "caregiver guilt", "how to cope when a parent has cancer"). Descripción de 150-300 palabras con capítulos. |
| **AEO** (que los asistentes de IA nos citen) | Transcripción revisada y descripción que responde la pregunta en las 2 primeras frases. |
| **UGC** (contenido de la audiencia) | Cartas y preguntas de espectadores, con permiso y anonimizadas, como base de "Cartas al cuidador". |
| **Building in public** | Opcional: un post mensual en Comunidad contando qué hemos aprendido de los comentarios. Nunca cifras de ingresos. |
| **Contacto con quien lo necesita** | Ofrecer los vídeos como recurso gratuito a organizaciones de cuidadores y de pacientes de EEUU (por ejemplo, grupos locales de apoyo o trabajadores sociales de hospitales). Nunca mensajes en frío a personas concretas ni en grupos de duelo. |
| **Newsletter** | Más adelante: "A Weekly Letter to the Caregiver", un texto corto y el vídeo de la semana. |
| **Lead magnet** | Más adelante: un audio guiado descargable para las noches difíciles. |

Empezar solo con SEO, AEO y UGC. El resto, cuando haya 20-30 vídeos.

## 10. Apoyo directo

El canal se sostiene sobre todo con el apoyo voluntario de quien quiera y pueda, no con presión.

- **Desde el primer vídeo:** enlace a Ko-fi en la descripción (plantilla en [plantillas/descripcion.md](plantillas/descripcion.md)).
- **Al entrar en el Programa de Socios de YouTube** (hoy: 500 suscriptores, 3 vídeos públicos en 90 días y 3.000 horas de visualización en 12 meses; comprobar en YouTube Studio): activar Super Thanks y membresías. Los anuncios llegan más tarde (1.000 suscriptores y 4.000 horas).
- **Cómo se menciona en voz:** una frase al final, como mucho en 1 de cada 3 vídeos, después del mensaje de consuelo. Ejemplo: *"If you ever want to, and you're able to, support this channel, there's a link in the description. And if not, just being here means a lot."*
- **Nunca:** en los audios guiados, en el gancho, en vídeos sobre los momentos más duros, ni al responder a alguien que está mal. Nada de culpa ("without your help this channel will disappear").
- Las membresías, cuando lleguen, ofrecen extras sin dejar a nadie sin el contenido de ayuda: por ejemplo, audios guiados largos o la carta semanal antes.

## 11. Revisión

Se hace en la etapa [`08-metricas`](../08-metricas/CONTEXT.md):

- **A los 7 días**: primera lectura de cada vídeo (señal temprana, no se puntúa).
- **A los 30 días**: puntuación según el plan de pruebas (recurrentes 30 %, % medio visto 20 %, comentarios de ayuda por 1.000 vistas 20 %, CTR 15 %, suscriptores por 1.000 vistas 15 %).
- **Al final de las 6 semanas**: las 2 líneas mejor puntuadas pasan a ser el núcleo del canal, y los modelos que mejor funcionan se usan más. Este workflow se ajusta a ellas.
