# Voz, imagen y sincronización

Cómo suena y cómo se ve el canal, y cómo se junta todo escena a escena. Lo usan las etapas 03, 04, 05 y 06.

## La regla de oro: una escena = una idea = un clip de voz = una imagen

Cada escena tiene un número (`E01`, `E02`...). Ese número se repite en el texto de la hoja de escenas, en el clip de voz (`E01.mp3`) y en la imagen (`E01.png`). Así, en el montaje, cada imagen dura exactamente lo que dura su frase y cambia cuando cambia la idea. Lo que se ve siempre va con lo que se dice.

- Duración de una escena: 5-15 segundos (unas 12-38 palabras en inglés).
- Si una idea necesita más de 15 segundos, se parte en dos escenas (`E07a`, `E07b`) con dos imágenes.
- Las pausas del guion son escenas sin voz, solo imagen y música.

## Voz (ElevenLabs)

### Plan

- Hace falta un plan de pago: el gratuito no permite uso comercial.
- Cálculo de uso (en inglés, unas 150 palabras por minuto): con vídeos de 3-6 min, unos audios guiados más largos y los Shorts, ≈ **60-80 minutos de voz al mes**, más repeticiones. El plan más barato (Starter, unos 30 minutos al mes) se queda corto; hay que mirar el siguiente nivel en la página de precios de ElevenLabs antes de pagar, porque los precios cambian.

### Elegir las voces del canal (una sola vez)

El canal usa varias voces, **una fija por línea de contenido**, para que cada línea tenga su propia personalidad y quien escucha la reconozca. Una misma línea nunca cambia de voz.

1. En la biblioteca de voces, filtrar por inglés y acento americano (*American*).
2. Buscar voces cálidas, adultas y tranquilas, de ambos sexos, que no suenen a anuncio ni a locutor de radio.
3. Probar varias voces con el mismo párrafo (por ejemplo, el gancho del vídeo 1 en inglés) y escucharlas con auriculares, de noche, como las escuchará quien cuida.
4. Asignar una voz a cada línea y apuntar nombre e ID en la tabla de configuración de `../CLAUDE.md`. Sugerencia de partida:
   - L01 Estoicismo y L02 Filosofía del consuelo: voz madura y reflexiva.
   - L03 Cartas al cuidador y L04 Audios guiados: voz muy suave e íntima (la más tranquila de todas para L04).
   - L05 Historias: voz de narrador cálido.
   - L06 Psicología práctica: voz clara y cercana.
5. Nunca usar una voz que imite a una persona real ni clonar la voz de nadie sin su permiso.

### Ajustes de partida (afinar con las primeras pruebas)

| Ajuste | Valor | Por qué |
|---|---|---|
| Modelo | Multilingual v2 | Estable y natural en textos largos. Probar también el modelo más reciente y quedarse con el que suene mejor. |
| Estabilidad | 60-70 % | Voz constante entre clips, sin altibajos. |
| Similitud | ~75 % | |
| Estilo | 0-10 % | Más estilo exagera la emoción. |
| Velocidad | 0,9 | Ritmo pausado. |

Una vez elegidos, los ajustes se apuntan aquí y no se tocan entre clips: si cambian, la voz suena distinta de una escena a otra.

### Trucos para que suene natural

- Escribir los números con letras ("two thousand years", "three in the morning").
- Puntos y comas para respirar. Los puntos suspensivos alargan la pausa.
- Las pausas largas (5 segundos o más) no se generan con la voz: se ponen en el montaje.
- Generar cada escena con la frase anterior como contexto si la herramienta lo permite, para que la entonación encaje.
- Si una palabra suena mal, reescribirla como se pronuncia o cambiarla por un sinónimo.

### ¿Hay que marcar el vídeo como contenido sintético?

YouTube pide la etiqueta de contenido alterado o sintético cuando algo realista puede confundirse con una persona o un hecho real (por ejemplo, clonar la voz de alguien). Una voz de biblioteca que no imita a nadie, con ilustraciones claramente dibujadas, en principio no la necesita. Si en algún vídeo hay dudas, se marca: no penaliza. [Ayuda de YouTube](https://support.google.com/youtube/answer/14328491).

## Imagen (Midjourney + stock)

### Estilo del canal

Ilustración mística y cálida, no fotografía. Es más coherente, más amable, encaja con el tono de Mongrid y evita imágenes que parezcan personas reales.

- **Técnica:** acuarela y gouache, textura de papel.
- **Luz:** noche índigo profunda con luz dorada de velas, lámparas y estrellas; luna creciente; bruma suave.
- **Personas:** de espaldas, de lejos o solo manos. Nunca caras detalladas. Nunca pacientes en la cama ni material médico en primer plano.
- **Composición:** sencilla, mucho espacio vacío, un solo foco de atención.
- **Motivo recurrente:** una pequeña luz encendida en la tormenta (un farol, una vela, una ventana) bajo un cielo de estrellas. Es la imagen del canal.
- **Símbolos místicos permitidos:** luna, estrellas, constelaciones, velas, el mar de noche, faros, bosques con niebla. Nada de cartas de tarot, signos del zodiaco ni símbolos religiosos concretos.
- **Sin texto** dentro de la imagen.

### Imagen ancla (una sola vez)

1. Generar la imagen de la escena E01 del vídeo 1 con el bloque de estilo, en varias tandas, hasta tener una que represente el canal.
2. Guardar su URL y apuntarla en `../CLAUDE.md`.
3. A partir de ahí, todos los prompts llevan `--sref <URL de la imagen ancla>` para que todas las imágenes compartan estilo.

### Bloque de estilo (se añade al final de cada prompt)

```text
soft watercolor and gouache illustration, deep indigo night with warm gold candlelight and faint starlight, a thin crescent moon, gentle mist, textured paper, quiet mystical and tender mood, simple composition with generous negative space, people seen from behind or only hands, no detailed faces, no text --ar 16:9 --sref [IMAGEN ANCLA]
```

Los prompts van en inglés porque Midjourney los entiende mejor.

### Movimiento

- **Por defecto:** zoom lento (3-5 % a lo largo de la escena) o paneo suave en el editor. Es barato y encaja con el tono. Partículas de luz o estrellas muy sutiles como capa encima, si el editor lo permite.
- **Clip animado:** solo en 2-3 escenas clave por vídeo (gancho, pausa, final): 5 segundos de movimiento sutil (lluvia, luz que parpadea, cortina) generados a partir de la imagen con Runway u otra herramienta de imagen a vídeo.

### Stock

- Pexels sirve para planos reales sin personas reconocibles (lluvia en un cristal, una taza humeante, un pasillo vacío). Su licencia permite uso gratuito sin atribución; apuntar igualmente el enlace en la hoja de escenas.
- Mezclar como mucho un 20 % de stock con la ilustración, para no romper el estilo.

### Licencias

- Midjourney: plan de pago (los planes de pago permiten uso comercial; revisar sus condiciones actuales al suscribirse).
- Música: biblioteca de audio de YouTube o una biblioteca con licencia para YouTube. Apuntar la pista en `06-montaje/output/<id>.montaje.md`.

## Sincronización en el montaje (CapCut)

1. Importar todos los `E??.mp3` de `04-voz/output/<id>/` y ponerlos en orden en la pista de audio, uno tras otro.
2. Importar todos los `E??.png` de `05-visuales/output/<id>/` en el mismo orden en la pista de vídeo.
3. Ajustar el borde de cada imagen al inicio y al final de su clip de voz (activar el ajuste magnético).
4. En las escenas de pausa, dejar la imagen sola con la duración de la hoja de escenas.
5. Fundido de 0,5-1 s entre imágenes. Aplicar el movimiento de cada escena.
6. Música por debajo de la voz y subtítulos automáticos revisados.
