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

Tipos de gancho que funcionan en este nicho:

- **Escena concreta**: "Son las tres de la mañana. Por fin se ha dormido. Y tú, en vez de descansar, te quedas mirando el techo."
- **Lo que no se dice**: "Hay un cansancio que no se cuenta, porque parece que no tienes derecho a él."
- **La pregunta que se hace quien cuida**: "¿Es normal sentir alivio cuando por fin te vas a casa del hospital?"
- **Permiso**: "Si hoy no has podido con todo, este vídeo es para ti."

Prohibido en el gancho: datos alarmantes sobre la enfermedad, promesas ("esto lo cambiará todo"), urgencia artificial, culpa.

Después del gancho, en una frase: qué se va a llevar quien escucha ("en los próximos minutos te dejo tres cosas que a mí me sirven en las noches malas").

## 4. Prompt de guion

Copiar en Claude, rellenar los corchetes, pegar la ficha de tema del día 1 y añadir al final el bloque "Para el prompt" del [modelo](modelos/README.md) elegido. Es un punto de partida: el guion final siempre pasa por la sección 5.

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
| Voz | ElevenLabs (plan de pago) | Una sola voz de librería para todo el canal, siempre la misma. Nunca imitar a una persona real. Detalles en [voz-e-imagen.md](voz-e-imagen.md). |
| Imágenes y miniaturas | Midjourney (plan de pago) + stock (Pexels) | Estilo ilustrado fijo del canal, una imagen por escena, sincronizada con la narración. Nada de pacientes realistas generados por IA. Ver [voz-e-imagen.md](voz-e-imagen.md). |
| Movimiento | Runway / Pika, o zoom lento en CapCut | Poco y lento. Este canal se escucha más que se mira. |
| Edición | CapCut Pro / DaVinci Resolve | Subtítulos revisados a mano, capítulos, música suave sin letra. |
| Seguimiento | Este repo | Un `.md` por vídeo en cada etapa, con el mismo identificador (`AAAA-MM-DD-Lnn-titulo-corto`). |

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

## 10. Apoyo directo

El canal se sostiene sobre todo con el apoyo voluntario de quien quiera y pueda, no con presión.

- **Desde el primer vídeo:** enlace a Ko-fi en la descripción (plantilla en [plantillas/descripcion.md](plantillas/descripcion.md)).
- **Al entrar en el Programa de Socios de YouTube** (hoy: 500 suscriptores, 3 vídeos públicos en 90 días y 3.000 horas de visualización en 12 meses; comprobar en YouTube Studio): activar Super Thanks y membresías. Los anuncios llegan más tarde (1.000 suscriptores y 4.000 horas).
- **Cómo se menciona en voz:** una frase al final, como mucho en 1 de cada 3 vídeos, después del mensaje de consuelo. Ejemplo: *"Si alguna vez quieres y puedes apoyar este canal, tienes un enlace en la descripción. Y si no, que estés aquí ya es mucho."*
- **Nunca:** en los audios guiados, en el gancho, en vídeos sobre los momentos más duros, ni al responder a alguien que está mal. Nada de culpa ("sin tu ayuda este canal desaparecerá").
- Las membresías, cuando lleguen, ofrecen extras sin dejar a nadie sin el contenido de ayuda: por ejemplo, audios guiados largos o la carta semanal antes.

## 11. Revisión

Se hace en la etapa [`08-metricas`](../08-metricas/CONTEXT.md):

- **A los 7 días**: primera lectura de cada vídeo (señal temprana, no se puntúa).
- **A los 30 días**: puntuación según el plan de pruebas (recurrentes 30 %, % medio visto 20 %, comentarios de ayuda por 1.000 vistas 20 %, CTR 15 %, suscriptores por 1.000 vistas 15 %).
- **Al final de las 6 semanas**: las 2 líneas mejor puntuadas pasan a ser el núcleo del canal, y los modelos que mejor funcionan se usan más. Este workflow se ajusta a ellas.
