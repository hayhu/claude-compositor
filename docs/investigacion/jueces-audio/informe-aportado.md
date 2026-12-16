# Informe aportado por el usuario (15-12-2026): modelos de IA que escuchan y evalúan música

> Este informe lo trajo el usuario, generado por otro asistente, para que analicemos si conviene incorporar algo al
> sistema. Es una fuente que hay que contrastar: sus citas no están verificadas aquí. El análisis está en
> `../jueces-audio.md`.

## Resumen fiel de lo que propone

1. **Conclusión.**
   - Hay modelos que escuchan audio y opinan sobre música (Gemini, GPT con audio nativo, Qwen Omni, Audio Flamingo).
   - No son fiables como jueces artísticos autónomos.
   - Propone un juez híbrido:
     - Gemini como primer juez de audio;
     - GPT como segundo;
     - los analizadores simbólicos (LilyPond, MusicXML) para lo objetivo.
2. **Hallazgo central.** Cita el estudio «LLMs can read music, but struggle to hear it» (enero de 2026; Gemini 2.5 Pro y Flash, Qwen2.5-Omni).
   - Con MIDI, rinden mucho.
   - Con audio, caen en síncopas, transposiciones y tipos de acorde.
   - Por eso un juez de MP3 no sustituye al que lee la partitura.
3. **Tecnologías:**
   - Gemini Pro: percepción y comparación.
   - GPT, «GPT-6.3 Astra»: audio en la Responses API, grabaciones de hasta 20 min.
   - Qwen Omni: abierto; Qwen3.5-Omni con cifras del fabricante en RUL-MuChoMusic y SongFormBench.
   - Audio Flamingo.
   - **Meta Audiobox Aesthetics** (febrero de 2025): estética y calidad del audio, contrastada con puntuaciones humanas; código y pesos publicados, con licencias que hay que revisar.
   - **CLAP / CLAP2** (LAION, noviembre de 2026): audio frente a descripciones de texto.
   - Distingue tres cosas: entender qué pasa en el audio, valorar su calidad sonora y juzgar su valor compositivo.
4. **Estudios de fiabilidad que cita:**
   - **MusicListenBench** (noviembre de 2026; Roy, Mehrish y Herremans; arXiv 2611.29375). ¿Distinguen los modelos un cambio musical real (FLIP) de uno solo acústico (STAY)?
     - Gemini 2.5 Pro acierta el 74,2 %; los humanos, el 87 %.
     - 7 de 8 modelos abiertos quedan a ≤ 4 puntos del azar.
     - Los dos GPT-Audio evaluados, cerca del azar.
   - **MUSE Benchmark** (ICASSP 2026; Carone, Roman y Ripollés; arXiv 2510.19055): 10 tareas de percepción frente a 200 oyentes. La brecha persiste; Gemini Pro es mejor que Qwen2.5-Omni y Audio Flamingo 3.
   - **MuChoMusic** (ISMIR 2024; Weck y otros): 1.187 preguntas sobre 644 grabaciones. Los modelos abiertos, por debajo del 50 %, con respuestas sesgadas por el lenguaje.
   - **SongBench** (Interspeech 2026): 11.717 muestras con anotación profesional y 7 dimensiones (voz, instrumento, melodía, estructura, arreglo, mezcla, musicalidad). Sirve como método de rúbrica, no para juzgar música instrumental.
5. **Arquitectura propuesta.**
   - Cadena: compositor → LilyPond, MIDI y MP3 → jueces simbólicos y perceptivos → agregador (analiza los acuerdos y los desacuerdos, sin promediar) → selección y memoria.
   - Tres tipos de evaluación:

     | Tipo | Entrada | Qué juzga |
     |---|---|---|
     | Técnica | partitura | corrección |
     | Compositiva | partitura y estructura | desarrollo |
     | Perceptiva | solo el audio | expresión, contraste, clímax |

   - El juez perceptivo no ve el plan.
6. **Pruebas FLIP/STAY con el Vals v3.**

   | Versión | Cambio |
   |---|---|
   | A | original |
   | B | otro instrumento virtual y otra reverberación (debe juzgarse igual) |
   | C | sin las variaciones del tema |
   | D | con menos contraste dinámico y menos clímax |

   - Comparar en los dos órdenes.
   - Validar antes con oyentes que C y D son peores.
   - Repetirlo con otras obras.
   - Métricas:
     - exactitud perceptiva;
     - invariancia acústica;
     - acuerdo humano;
     - consistencia;
     - discriminación;
     - correlación entre jueces, que no prueba que acierten.
7. **Prompt de juez de audio.** Seis dimensiones de 1 a 5:
   - memorabilidad;
   - coherencia formal;
   - contraste;
   - clímax;
   - expresividad;
   - interés sostenido.

   Cada una lleva su evidencia temporal, su confianza y la opción «no evaluable». Separa composición de producción y devuelve JSON. Se juzga mejor por pares A/B que en absoluto.
8. **Orden que recomienda:**
   1. Gemini;
   2. GPT Astra;
   3. pruebas FLIP/STAY;
   4. mantener los jueces simbólicos;
   5. comparar con las preferencias humanas;
   6. Audiobox y CLAP2.
9. **Idea de fondo.** Como el sistema parte de partituras, puede crear un banco de pruebas con respuestas verificables: manipular la partitura de forma controlada. Ese banco podría valer más que el propio compositor, como prueba de si los modelos multimodales entienden la composición.
