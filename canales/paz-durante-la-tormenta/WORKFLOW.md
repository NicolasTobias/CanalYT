# Workflow de producción

Cómo pasamos de una idea a un vídeo publicado en *Paz Durante la Tormenta*. Sirve para las 6 líneas de contenido y para el plan de pruebas (3 vídeos por semana, 8-12 minutos).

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

Trabajar por lotes, como dice el post, pero con un día de revisión que el post no tiene.

| Día | Tarea | Resultado |
|---|---|---|
| **1. Ideas e investigación** | Elegir 6 temas siguiendo la rotación del plan de pruebas. Sacar cada tema de una pregunta real de cuidadores (comentarios del canal, foros, asociaciones, autocompletado de YouTube). Apuntar 1-2 fuentes fiables por tema. Asignar a cada tema un [modelo de guion](plantillas/modelos/README.md). | 6 fichas de tema con modelo |
| **2. Guiones** | Borrador con el prompt de la sección 4. Reescritura humana con la checklist de la sección 5. Leer cada guion en voz alta. | 6 guiones en `estado: revisado` |
| **3. Revisión, títulos y miniaturas** | Pasar la checklist de seguridad (sección 7). Escribir 3 títulos y 2 conceptos de miniatura por vídeo (sección 8). | Guiones aprobados, títulos y miniaturas |
| **4. Voz y visuales** | Grabar o generar la narración. Preparar imágenes, B-roll y música. | Audio + carpeta de recursos por vídeo |
| **5. Edición y programación** | Montaje, subtítulos revisados, capítulos, descripción con aviso y teléfonos. Programar los 6 vídeos (lunes, miércoles, viernes). | 6 vídeos en `estado: publicado` (programados) |

Durante las dos semanas: responder comentarios cada día (sección 7) y apuntar las preguntas nuevas para el siguiente lote.

## 3. Ganchos empáticos (primeros 5-30 segundos)

El post tiene razón en una cosa: nada de "bienvenidos de nuevo al canal". Pero aquí el gancho no impacta, **acoge**.

**Regla fija: la primera frase, antes de los 5 segundos, es una pregunta** que se hace quien cuida, en sus propias palabras. Después, antes de los 30 segundos, una escena en la que se reconozca.

Tipos de gancho que funcionan en este nicho:

- **Escena concreta**: "Son las tres de la mañana. Por fin se ha dormido. Y tú, en vez de descansar, te quedas mirando el techo."
- **Lo que no se dice**: "Hay un cansancio que no se cuenta, porque parece que no tienes derecho a él."
- **La pregunta que se hace quien cuida**: "¿Es normal sentir alivio cuando por fin te vas a casa del hospital?"
- **Permiso**: "Si hoy no has podido con todo, este vídeo es para ti."

Prohibido en el gancho: datos alarmantes sobre la enfermedad, promesas ("esto lo cambiará todo"), urgencia artificial, culpa.

Después del gancho, en una frase: qué se va a llevar quien escucha ("en los próximos minutos te dejo tres cosas que a mí me sirven en las noches malas").

## 4. Prompt de guion

Copiar en Claude, rellenar los corchetes, pegar la ficha de tema del día 1 y añadir al final el bloque "Para el prompt" del [modelo](plantillas/modelos/README.md) elegido. Es un punto de partida: el guion final siempre pasa por la sección 5.

```text
Eres guionista de "Paz Durante la Tormenta", un canal de YouTube de apoyo emocional
para personas que acompañan a un familiar con una enfermedad grave (cuidadores).
Quien escucha suele estar agotado, con miedo, con culpa o muy solo. A menudo ve el
vídeo de noche, en una sala de espera o en el coche.

Escribe un guion de unas [1.300-1.700] palabras (8-12 minutos narrado con calma) sobre:
[TEMA]
Línea de contenido: [estoicismo | filosofía del consuelo | carta al cuidador |
audio guiado | historia real | psicología práctica]
Pregunta real de la que sale el tema: [PREGUNTA O COMENTARIO]
Fuentes que puedes usar: [FUENTES]. No inventes citas, datos ni historias. Si
citas a un autor, que sea una cita que conozcas con seguridad y di de quién es.

Estructura:
1. Gancho (máx. 30 s): la primera frase, en menos de 5 segundos, es una pregunta
   que se hace quien cuida. Después, una escena concreta o algo que sienta y no
   diga. Nada de saludos, datos alarmantes, promesas ni clickbait. El objetivo es
   que piense "esto va de mí".
2. Promesa sencilla: una frase que diga qué se va a llevar.
3. Desarrollo en 3-4 partes. Cada parte se abre con una frase que conecta con la
   anterior y anuncia con calma lo que viene (un "hilo de acompañamiento", no
   suspense). Cada parte incluye algo concreto que se pueda hacer o pensar hoy.
4. Una pausa explícita a mitad del vídeo: invita a respirar o a parar un momento.
5. Cierre: un mensaje de consuelo que no minimice lo que vive, una frase para
   recordar y una invitación suave a volver ("si te ha acompañado, aquí estaré
   el miércoles"). Sin pedir likes de forma insistente.

Tono y estilo:
- Segunda persona (tú), cercano, frases cortas, como alguien que habla bajito
  a un amigo. Español de [España / neutro].
- Valida antes de aconsejar. Nunca "deberías", "tienes que" ni "piensa en
  positivo". No compares sufrimientos.
- Nada de consejo médico: no hables de tratamientos, medicación, pronósticos ni
  síntomas. Si el tema roza lo médico, remite al equipo sanitario.
- Nada de promesas espirituales o de curación.
- Evita frases hechas de IA ("en el mundo de hoy", "sumerjámonos", "en
  conclusión", "no es solo X, es Y"), listas con viñetas y exceso de adjetivos.
- Deja 2-3 huecos marcados como [DETALLE PROPIO] donde yo añadiré una observación,
  recuerdo o ejemplo personal.

Al final, fuera del guion, añade:
- 3 títulos (máx. 60 caracteres), honestos, que respondan a lo que la persona
  buscaría o sentiría. Sin mayúsculas gritonas ni promesas.
- 2 ideas de miniatura (imagen + texto de máx. 4 palabras).
- 3-5 capítulos con marca de tiempo aproximada.
- Cualquier afirmación del guion que convenga verificar.
```

## 5. Reescritura humana (el paso que nos hace "auténticos")

Antes de pasar un guion a `revisado`:

- [ ] Rellenar los huecos `[DETALLE PROPIO]` con algo verdadero: una observación, una experiencia, algo leído en un comentario (anonimizado).
- [ ] Leerlo en voz alta entero. Cambiar todo lo que no diríamos así.
- [ ] Quitar frases hechas, listas y repeticiones de otros vídeos del canal.
- [ ] Comprobar que el gancho no se parece a los de los 5 vídeos anteriores.
- [ ] Verificar cada cita, dato e historia contra su fuente. Si no se puede verificar, fuera.
- [ ] Historias reales (línea 05): solo con fuente pública o con permiso explícito. Si es un caso compuesto o ficticio, se dice en el vídeo.

## 6. Herramientas

| Tarea | Herramienta | Regla de uso |
|---|---|---|
| Investigación y borrador | Claude | Borrador, nunca versión final. |
| Voz | Voz propia o ElevenLabs | Nuestra voz grabada es el mejor diferenciador. Si se usa IA: voz de librería o la nuestra clonada, nunca imitar a una persona real. Clonar la voz de otra persona obliga a marcar el vídeo como contenido alterado o sintético. |
| Imágenes y miniaturas | Midjourney / Flux + stock (Pexels, Unsplash) | Imágenes evocadoras (manos, ventanas, luz, naturaleza). Nada de pacientes realistas generados por IA presentados como reales. |
| Movimiento | Runway / Pika, o zoom lento en CapCut | Poco y lento. Este canal se escucha más que se mira. |
| Edición | CapCut Pro / DaVinci Resolve | Subtítulos revisados a mano, capítulos, música suave sin letra. |
| Seguimiento | Este repo | Un `.md` por guion con la cabecera de `plantillas/guion.md`. |

Si un vídeo usa imágenes o voz realistas que alguien podría confundir con personas o hechos reales, se activa la etiqueta de contenido alterado o sintético al subirlo.

## 7. Seguridad y cuidado

Este canal lo ve gente en momentos muy frágiles. No es opcional.

- **Sin consejo médico.** Ni tratamientos, ni medicación, ni pronósticos.
- **Aviso fijo** en la descripción y, en los vídeos sensibles, también dicho en voz al final:
  > Este canal ofrece acompañamiento emocional y no sustituye la ayuda de profesionales sanitarios ni de salud mental. Si estás pasando por un momento muy difícil o tienes pensamientos de hacerte daño, llama al 024 (línea de atención a la conducta suicida, gratuita y 24 h) o al 112 en caso de emergencia.
- **Teléfonos por país**: de momento solo España (024, 112). Cuando se decida idioma y público, añadir los del resto de países aquí.
- **Comentarios**: revisar a diario. Si alguien expresa ideas de hacerse daño, responder con calidez y con el teléfono de ayuda de su país, sin diagnosticar ni prometer. Fijar un comentario con los teléfonos en cada vídeo.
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
| **SEO** | Títulos y descripciones que responden a búsquedas reales ("cómo cuidar sin agotarse", "culpa del cuidador"). Descripción de 150-300 palabras con capítulos. |
| **AEO** (que los asistentes de IA nos citen) | Transcripción revisada y descripción que responde la pregunta en las 2 primeras frases. |
| **UGC** (contenido de la audiencia) | Cartas y preguntas de espectadores, con permiso y anonimizadas, como base de "Cartas al cuidador". |
| **Building in public** | Opcional: un post mensual en Comunidad contando qué hemos aprendido de los comentarios. Nunca cifras de ingresos. |
| **Contacto con quien lo necesita** | Ofrecer los vídeos como recurso gratuito a asociaciones de pacientes y cuidadores. Nunca mensajes en frío a personas concretas ni en grupos de duelo. |
| **Newsletter** | Más adelante: "Carta semanal al cuidador", un texto corto y el vídeo de la semana. |
| **Lead magnet** | Más adelante: un audio guiado descargable para las noches difíciles. |

Empezar solo con SEO, AEO y UGC. El resto, cuando haya 20-30 vídeos.

## 10. Revisión

- **Cada lote**: anotar en cada guion las vistas, % visto y comentarios a los 7 días.
- **A los 30 días de cada vídeo**: puntuarlo según el plan de pruebas (recurrentes 30 %, % medio visto 20 %, comentarios de ayuda por 1.000 vistas 20 %, CTR 15 %, suscriptores por 1.000 vistas 15 %).
- **Al final de las 6 semanas**: las 2 líneas mejor puntuadas pasan a ser el núcleo del canal y este workflow se ajusta a ellas.
