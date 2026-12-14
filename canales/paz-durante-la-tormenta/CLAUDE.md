# Paz Durante la Tormenta · Identidad del espacio de trabajo

<!-- ICM capa 0: quién somos y reglas que no cambian nunca. Se carga siempre. -->

## Qué es

Canal de YouTube *faceless* de apoyo emocional para personas que acompañan a un familiar con una enfermedad grave (*family caregivers*). **Mercado: Estados Unidos. Todo lo que ve o escucha el público va en inglés americano.** Los documentos de trabajo del repo siguen en español. Vídeos de 8-12 minutos, 3 por semana (lunes, miércoles, viernes). Métrica principal: espectadores recurrentes.

## Reglas que nunca se rompen

1. **Sin consejo médico.** Ni tratamientos, ni medicación, ni pronósticos. Se remite al equipo sanitario.
2. **Aviso y teléfonos** en cada descripción y comentario fijado: **988** (Suicide & Crisis Lifeline, llamada o SMS, 24 h) y **911** en emergencias.
3. **Ganchos empáticos**: la primera frase, antes de los 5 segundos, es una pregunta que se hace quien cuida. Nunca miedo, alarma ni clickbait.
4. **Final esperanzador y honesto**. Nada de promesas de curación ni positividad tóxica.
5. **Autenticidad**: la IA hace borradores; cada guion se reescribe a mano con detalles propios. Nada de historias inventadas presentadas como reales.
6. **Voces fijas**: varias voces de ElevenLabs en inglés de EEUU, una por línea de contenido, siempre la misma para cada línea. **Un solo estilo visual** para todo el canal (ver `_referencias/voz-e-imagen.md`).
7. **Apoyo económico, solo con suavidad**: Ko-fi en la descripción y una mención breve, como mucho en 1 de cada 3 vídeos. Nunca en audios guiados ni a quien está mal.

## Cómo moverse

- El mapa de etapas está en [CONTEXT.md](CONTEXT.md). Empieza siempre por ahí.
- Cada etapa (`01-ideas` ... `08-metricas`) tiene su `CONTEXT.md` con lo que lee, lo que hace y lo que escribe en su `output/`.
- Lo que sirve para todas las etapas está en `_referencias/`.
- Cada vídeo tiene un identificador que se repite en todas las etapas: `AAAA-MM-DD-Lnn-titulo-corto` (fecha de publicación, línea 01-06, título corto).

## Configuración del canal

| Ajuste | Valor |
|---|---|
| Nombre del canal | *provisional: "Peace in the Storm" (comprobar disponibilidad en YouTube)* |
| Idioma del contenido | Inglés de EEUU |
| Horario de publicación | Lunes, miércoles y viernes, 7 p. m. hora del Este (punto de partida, ajustar con los datos) |
| Voz L01 Estoicismo | *propuesta:* Ted (`HRZ6pqnQAMQQtVJ5Hm1E`) |
| Voz L02 Filosofía del consuelo | *propuesta:* James (`fmw7mkozgSaRNelICZS5`) |
| Voz L03 Cartas al cuidador | *propuesta:* Janine (`nBOeY06yTDJ9DWjmVNCw`) |
| Voz L04 Audios guiados | *propuesta:* Daniel (`OXPdlAN5VVnIIFF93wAw`) |
| Voz L05 Historias | *propuesta:* Emily E (`shxiT2u2pmW8clQB3bvD`) |
| Voz L06 Psicología práctica | *propuesta:* Simone (`UrHwYe995WqRWGlA4spv`) |
| Config. para los scripts | [config.json](config.json) (voces, modelo, ajustes de montaje). Si cambias una voz aquí, cámbiala también allí. |
| Imagen ancla de estilo (Midjourney `--sref`) | *pendiente: URL de la imagen ancla* |
| Enlace Ko-fi | *pendiente* |
