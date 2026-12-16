# Fuentes de verdad sin pruebas humanas propias y validación de jueces automáticos: qué hacen otros ámbitos y qué se traslada a la música

Notas de investigación (16-12-2026). Contexto: evaluador automático de piezas breves de cuerda y piano (partitura), compuestas por un LLM, sin oyente en el bucle. Verdades actuales del proyecto: maestro frente a menor, originales frente a «revisiones» de Claude, popularidad en Spotify y 18 pares de versiones tempranas y finales de Bach; validación de jueces con un banco de perturbaciones (FLIP/STAY).

Marcas: **[establecido]** = publicado, revisado o muy citado, con cifras comprobadas en la fuente; **[preprint]** = arXiv 2025–2026 sin revisión comprobada; **[memoria]** = conocimiento previo no verificado en esta sesión (comprobar antes de citar); **[especulativo]** = inferencia propia.

---

## 1. Revisiones del autor como verdad de referencia (crítica genética, borradores, versiones de arXiv, Wikipedia)

### Takeaway
«La versión posterior es mejor» es una verdad **ruidosa y direccional, no fiable par a par**: en texto, los humanos prefieren la revisión en promedio (puntuación media +0,58 en [−1, 1] en revisiones únicas), pero el efecto se diluye con la profundidad de revisión (0,43 → 0,14 en la 3.ª ronda), depende del tipo de cambio (el estilo sale negativo) y en artículos científicos «una versión posterior no es necesariamente mejor» y los revisores apenas coinciden en la dirección del cambio. La crítica genética, por su parte, casi no tiene estudios cuantitativos de calidad entre borradores.

### Cited Findings
- **IteraTeR (Du et al., ACL 2022) [establecido]**: corpus de revisiones iterativas en ArXiv, Wikipedia y Wikinews; IteraTeR-full = 11 443 / 10 674 / 9 514 revisiones de documento (79 468 / 67 719 / 49 800 ediciones) y un subconjunto anotado a mano de 178 / 179 / 202 documentos — [Understanding Iterative Revision from Human-Written Text](https://arxiv.org/html/2203.03802v2)
- En IteraTeR, la calidad global juzgada por humanos (escala −1 a 1) de 50 revisiones únicas es **+0,58**; en 21 revisiones iterativas (7 documentos), **+0,43 en profundidad 1, +0,43 en profundidad 2, +0,14 en profundidad 3** — rendimientos decrecientes — [IteraTeR](https://arxiv.org/html/2203.03802v2)
- Por intención de edición (120 ediciones de frase): fluidez +0,37, claridad +0,28, coherencia +0,15, **estilo −0,04** (las ediciones de estilo no mejoran según los jueces) — [IteraTeR](https://arxiv.org/html/2203.03802v2)
- Revisión humana frente a revisión de modelo (30 casos): la humana gana el **83,3 %**, empate 10 %, modelo 6,7 % — [IteraTeR](https://arxiv.org/html/2203.03802v2)
- Acuerdo entre anotadores (κ de Fleiss) solo moderado incluso para la *intención* de la edición: 0,36 (ronda 1) → 0,50 (ronda 2) en conjunto; ArXiv 0,34 → 0,50, Wikipedia 0,36 → 0,43, Wikinews 0,39 → 0,56. El artículo no publica el acuerdo de los juicios de calidad — [IteraTeR](https://arxiv.org/html/2203.03802v2)
- **PaperTrajectory (2026) [preprint]**: 6 959 trayectorias de versiones de arXiv de artículos aceptados en cinco congresos de IA, con cambios anotados en 14 dimensiones. Conclusiones: las revisiones posteriores se vuelven más enfocadas, pero **una versión posterior no es necesariamente mejor**; el acuerdo de los revisores sobre la dirección del cambio de puntuación es «débil»; los 8 revisores de IA probados **dejan la puntuación sin cambios en la mayoría de las mejoras importantes**, y las dimensiones de revisión tienen «poca discriminación predictiva» — [Can AI Reviewers See Your Efforts to Improve Your Paper?](https://arxiv.org/abs/2611.02244)
- Wikipedia: un estudio longitudinal de la calidad de las referencias muestra que la calidad de las referencias sube con el tiempo y con la experiencia de los editores. Mide referencias, no la calidad global juzgada por humanos — [Longitudinal Assessment of Reference Quality on Wikipedia](https://arxiv.org/pdf/2303.05227)
- Crítica genética computacional: casi no hay medición cuantitativa entre borradores. Un preprint sobre borradores nativos digitales de relatos prueba distancias semánticas frente a la lectura atenta y las propone como «puntos de entrada» al dosier genético, no como juicio de calidad — [Distinguishing drafts: measuring semantic…](https://assets-eu.researchsquare.com/files/rs-7750385/v1/e1fddecb-725b-4c92-929e-0dc14b6fd91f.pdf?c=1760978446); la edición genética digital (Beckett Digital Manuscript Project) señala que el macroanálisis en humanidades digitales usa una sola versión de cada texto y falta el «macroanálisis entre versiones» — [RIDE: Beckett Digital Manuscript Project](https://ride.i-d-e.de/issues/issue-5/beckettarchive/)
- El registro de pulsaciones (*keystroke logging*) se ha cruzado con la crítica genética (la «matriz de revisión» de Leijten y Van Waes, 2013), centrada en el proceso, no en el valor — [Tesis UvA](https://pure.uva.nl/ws/files/139150661/Thesis.pdf)
- La crítica genética tradicional sufre falta de datos; el material digital, en cambio, trae «casi demasiada información» — [Oxford Research Encyclopedia, Modern Manuscripts](https://ora.ox.ac.uk/objects/uuid:eb2a2926-0433-4d20-b47e-c340f7210763/files/m7793f18d0a69f12da75b15cb11d1aba5)

### Inferences
- **[especulativo]** Los 18 pares de Bach (temprana frente a final) son una verdad del tipo IteraTeR: válida en **promedio de grupo**, no par a par. Hay que esperar que un buen juez gane, por ejemplo, el 65–80 % de los pares, no el 100 %, y algunos pares serán «distintos, no mejores» (equivalentes a las ediciones de estilo, con −0,04). Conviene etiquetar cada par por **tipo de cambio** (corrección de conducción de voces, ampliación formal, reescritura de figuración, cambio de instrumentación) y medir la precisión por tipo, igual que IteraTeR separa por intención.
- **[especulativo]** El rendimiento decreciente con la profundidad (0,43 → 0,14) sugiere que las revisiones *tardías* de un maestro son más sutiles y más difíciles de juzgar. Es la parte del banco donde más se esperan fallos sin que el juez sea malo.
- **[especulativo]** PaperTrajectory es una advertencia directa: los jueces LLM son **inertes ante mejoras reales** (no mueven la puntuación). En el proyecto, es el modo de fallo «STAY donde debería ser FLIP». Hay que medir la *sensibilidad* a mejoras auténticas por separado de la *especificidad*.
- **[especulativo]** El resultado «revisión humana 83 % frente a modelo 7 %» de IteraTeR es el análogo de la verdad del proyecto «original frente a revisión de Claude», y respalda usarla, con la salvedad de que allí el modelo era débil (2022).
- Otras fuentes de versiones de autor en música, para ampliar el banco **[especulativo]**: versiones revisadas publicadas por el propio compositor (Brahms, op. 8 de 1854 frente a 1889; Schumann, *Davidsbündlertänze* 1837 frente a 1850; los *Estudios trascendentales* de Liszt, 1826/1837/1852; Chopin, variantes de las ediciones francesa y alemana; las revisiones de Bach del *Clave bien temperado* y de las *Invenciones* en el *Clavier-Büchlein* de W. F. Bach). Ojo: en las revisiones tardías (Schumann 1850) la opinión crítica a menudo prefiere la versión *temprana*, así que «posterior = mejor» no es ley universal.

### Gaps
- No se encontró un estudio que mida **cuantitativamente** si los lectores prefieren el borrador final de un poeta o novelista al anterior (crítica genética con juicios humanos). La literatura es casi toda cualitativa o de proceso.
- Wikipedia «artículo destacado frente a versión anterior»: no se comprobó en esta sesión ningún estudio con juicios humanos ciegos. Lo conocido [memoria] es el uso de las clases de calidad (FA/GA/B…) y de ORES/LiftWing como etiquetas, que son juicios de la comunidad, no pruebas ciegas.
- Las versiones de arXiv provocadas por la revisión por pares (OpenReview: versión enviada frente a *camera-ready*) no se examinaron con cifras más allá de PaperTrajectory.

---

## 2. Datos públicos de preferencia (OpenReview, Goodreads/IMDb, Arena, conjuntos de juicios musicales)

### Takeaway
Fuera de la música hay grandes depósitos de preferencias públicas (Chatbot Arena, OpenReview), pero son ruidosos: en NeurIPS 2021 los comités discrepan en el 23 % de los artículos y la mitad de los aceptados por uno lo rechaza el otro. En música, **todos los conjuntos con juicios humanos publicados son de audio generado por texto** (MusicEval, SongEval, Music Arena, PAM, MusicPref, AIME). No se encontró **ningún conjunto público de juicios humanos sobre música simbólica clásica**: los trabajos simbólicos hacen pruebas pequeñas (6–20 oyentes) y no publican las puntuaciones.

### Cited Findings
- **Revisión por pares como verdad (NeurIPS 2021) [establecido]**: el 10 % de los artículos se duplicó y pasó por dos comités; los resultados fueron incoherentes en **203 de 882 (23,0 %)**, frente al 35,1 % esperado al azar con una tasa de aceptación del 22,7 %; el **50,6 %** de los aceptados por un comité fue rechazado por el otro (49,5 % en 2014); sin los casos «que pueden bajar», la incoherencia baja al 16 %; más de la mitad de los *spotlights* de un comité fueron rechazados por el otro (13/25 y 13/23) — [NeurIPS 2021 Consistency Experiment](https://blog.neurips.cc/2021/12/08/the-neurips-2021-consistency-experiment); análisis completo: hacer el congreso más selectivo aumentaría la arbitrariedad — [arXiv 2306.03262](https://arxiv.org/abs/2306.03262v1)
- **Chatbot Arena [establecido]**: más de 240 000 votos de unos 90 000 usuarios en más de 100 idiomas (enero de 2024); acuerdo de la multitud con los expertos del **72,8–83,1 %**; acuerdo **entre expertos del 79,4–89,8 %**; el juez GPT-4 coincide con la multitud en el 75,6 % y con los expertos en el 76,3–81,0 % — [Chatbot Arena, Chiang et al. 2024](https://arxiv.org/html/2403.04132v1)
- **Conjuntos musicales con juicios humanos (todos de audio)**:
  - MusicEval: 2 748 clips de 31 modelos de texto a música, 13 740 juicios de 14 expertos de conservatorio, 5 por clip, sobre la impresión musical global y el ajuste al *prompt*; CC BY-NC 4.0 — [MusicEval](https://arxiv.org/pdf/2501.10811);
  - SongEval: 2 399 canciones generadas, en 5 dimensiones estéticas, CC BY-NC-SA 4.0;
  - Music Arena: votos por pares de oyentes, con la opción «ambos malos»;
  - CMI-RewardBench los usa como prueba: PAM aporta 500 juicios escalares, la partición de prueba de MusicEval 413, y Music Arena 1 340 preferencias por pares filtradas — [CMI-RewardBench](https://arxiv.org/pdf/2603.00610) / [versión ICML 2026](https://webspace.eecs.qmul.ac.uk/s.e.dixon/pub/2026/MaEtAl-ICML2026.pdf);
  - un artículo enumera MusicEval, SongEval, MusicPref, AIME y Music Arena como los principales conjuntos de evaluación humana — [Do Music Generative Models Understand Musical Qualities?](https://arxiv.org/html/2609.37710)
- **Música simbólica: pruebas pequeñas y sin datos publicados [establecido como práctica]**:
  - MuSpike: 810 piezas (750 generadas y 60 humanas); la música humana obtiene una media más alta en todas las métricas;
  - Text2midi: 11 participantes;
  - Amadeus (ACL 2026): 20 participantes, Likert 1–5;
  - SymPAC: 12 participantes, 10 muestras por modelo;
  - SAGE-Music: 6 músicos aficionados y 400 continuaciones.

  No consta que se publiquen las puntuaciones — [MuSpike](https://arxiv.org/pdf/2508.19251), [Text2midi](https://arxiv.org/html/2412.16526), [Amadeus, ACL 2026](https://aclanthology.org/2026.acl-long.1898.pdf), [SymPAC](https://arxiv.org/pdf/2409.03055), [SAGE-Music](https://arxiv.org/pdf/2510.00395)

### Inferences
- **[especulativo]** El techo de acuerdo humano es la vara de medir de un juez: los expertos coinciden en un 79–90 % por pares en Arena, y los comités de NeurIPS en torno al 77 % por artículo. Un juez musical que llegue al **~75–80 %** de acuerdo con una verdad ruidosa puede estar ya en el techo. El proyecto debería **estimar ese techo** en cada verdad (por ejemplo, ¿coinciden entre sí dos medidas independientes de «maestro»?) antes de exigir más.
- **[especulativo]** Fuentes públicas de preferencia **simbólica y clásica** que pueden servir de verdad «de plata» sin pruebas propias (no verificadas en esta sesión):
  1. el número de grabaciones o interpretaciones por obra (IMSLP, Discogs, MusicBrainz) como proxy de canonicidad;
  2. las puntuaciones y descargas de partituras en IMSLP y MuseScore.com;
  3. la inclusión en programas de examen o repertorio graduado (ABRSM, RCM), que funciona como el «artículo destacado» de la pedagogía;
  4. las tasas de programación en conciertos (bases de datos de orquestas);
  5. la popularidad en Spotify, ya en uso.

  Todas miden fama o uso, no calidad pura: conviene comparar *dentro* de un mismo compositor o género para quitar el efecto del nombre, como ya hace el proyecto con Spotify.
- **[especulativo]** Los conjuntos de audio (MusicEval, SongEval) no sirven directamente para partituras clásicas: son clips generados por texto, de géneros populares, y mezclan la calidad del sonido. Sí sirven para **validar el juez de audio** (Antigravity) frente a juicios expertos.

### Gaps
- No se comprobaron Goodreads ni IMDb como verdad de calidad, ni su ruido (se sabe [memoria] que tienen sesgos de selección y de efecto de manada).
- No se encontró ningún conjunto público de juicios humanos sobre MIDI o partitura de música clásica; habría que buscar en ISMIR (por ejemplo, la prueba de Turing de Bach de DeepBach o las pruebas de «Music Transformer») por si alguno publicó los datos crudos.
- Tampoco se encontró un estudio que cruce la popularidad (Spotify, IMSLP) con juicios ciegos de calidad musical.

---

## 3. Validación por perturbaciones (CheckList, pruebas metamórficas, conjuntos de contraste, DEMETR/ACES, jueces LLM)

### Takeaway
El campo ha convergido en **pares mínimos con respuesta conocida**, agrupados por fenómeno y graduados por gravedad (DEMETR: menor, mayor, crítico). Lo que revelan siempre es lo mismo: precisión global alta con fallos sistemáticos por categoría, y jueces **insensibles a cambios importantes** y **sensibles a lo irrelevante** (orden, redacción del *prompt*, estilo). En música ya existe un estudio con cuatro sondas de control sobre jueces de audio: las correlaciones con los expertos son bajas (0,11–0,31) y el juez llega a elegir la misma posición en el 69–99 % de los pares.

### Cited Findings
- **CheckList (Ribeiro et al., ACL 2020, mejor artículo) [establecido]**: pruebas de comportamiento de caja negra con tres tipos de prueba: capacidad mínima (MFT), invariancia (INV) y expectativa direccional (DIR). Con CheckList, los profesionales escribieron el doble de pruebas y encontraron casi el triple de errores — [ACL Anthology 2020.acl-main.442](https://aclanthology.org/2020.acl-main.442); [arXiv 2005.04118](https://arxiv.org/abs/2005.04118v1)
- **Conjuntos de contraste (Gardner et al., Findings EMNLP 2020) [establecido]**: los expertos perturban a mano ejemplos de prueba para cruzar la frontera de decisión; el rendimiento es «significativamente menor… hasta un 25 % en algunos casos» (es un máximo, no un caso típico) — [ACL Anthology 2020.findings-emnlp.117](https://aclanthology.org/2020.findings-emnlp.117)
- **DEMETR (Karpinska et al., EMNLP 2022) [establecido]**: unos 31 000 pares mínimos en inglés, traducidos de 10 lenguas, con 35 perturbaciones semánticas, sintácticas y morfológicas, graduadas como menores, mayores o críticas y verificadas por humanos — resumen en [BLEU meets COMET](https://arxiv.org/pdf/2305.19144) y [ACES WMT 2023](https://arxiv.org/pdf/2311.01153)
- **ACES (Amrhein et al., WMT 2022 y 2023) [establecido]**: 68 fenómenos en 146 pares de lenguas, desde perturbaciones de palabra o carácter hasta errores de discurso y de conocimiento del mundo. Aplicar DEMETR a las métricas de referencia da un patrón parecido al de ACES — [ACES 2210.15615](https://arxiv.org/abs/2210.15615); [ACES at WMT 2023](https://arxiv.org/pdf/2311.01153). En ACES, el rendimiento y la mejor métrica **cambian mucho según la categoría de error** — [BLEU meets COMET (EAMT 2023)](https://aclanthology.org/2023.eamt-1.6.pdf)
- **Sondas para jueces de música (2026) [preprint]**, con MusicEval y SongEval:
  1. **sin audio**, la correlación de calidad cae a 0,01–0,05, por debajo del suelo de 0,08 que se obtiene solo con el *prompt*;
  2. **con audio**, la correlación con los expertos va de 0,11 (Qwen2.5-Omni) a 0,31 (Qwen3-Omni);
  3. en el **intercambio por otro clip del mismo *prompt***, solo 2 de 5 jueces siguen en calidad al clip que oyen, y la puntuación de Qwen3-Omni sigue más al *ajuste* que a la *calidad* según los expertos;
  4. en el **cambio de orden**, los cuatro jueces pequeños eligen la misma posición en el 69–99 % de los pares (Music Flamingo, el segundo clip el 99 % de las veces); Qwen3-Omni, en el 25 %, con un 67 % de acuerdo con los expertos;
  5. **reformular la instrucción** mueve la correlación tanto como cambiar de juez (Music Flamingo: 0,00–0,25).

  Recomiendan publicar las cuatro sondas con cualquier juez musical — [What Do Audio-Language Judges of Generated Music Listen For?](https://arxiv.org/html/2610.13247)
- **Sesgos de los jueces LLM [establecido el origen; magnitudes en preprints]**: MT-Bench (Zheng et al., 2023) identificó los sesgos de posición, verbosidad y autopromoción, y propuso evaluar también con el orden intercambiado. Estudios de 2026: el sesgo de posición puede ser ≤ 0,04 en pares controlados, pero el **sesgo de estilo es de 0,76–0,92**; intercambiar el orden reduce el de estilo (−0,12) y aumenta el de verbosidad (+0,07); una fiabilidad test-retest > 0,95 convive con un sesgo de posición > 0,10 en dos jueces en producción; el sesgo de verbosidad depende del juez (+0,24 a +0,44 en unos, −0,12 en Claude); el puesto de un juez cambia hasta 14 posiciones según el banco de pruebas — [Judging the Judges (2604.23178)](https://arxiv.org/html/2604.23178v2); [Reliability without Validity (2606.19544)](https://arxiv.org/html/2606.19544v1); [LLMs-as-Judges survey](https://arxiv.org/pdf/2412.05579)

### Inferences
- **[especulativo]** El banco FLIP/STAY del proyecto es CheckList con DIR (FLIP) e INV (STAY). Lo que le falta, según la práctica de DEMETR y ACES:
  1. **graduar la gravedad** (menor, mayor o crítica: por ejemplo, una nota falsa aislada, quintas paralelas en la cadencia o el bajo desplazado un tiempo en toda la pieza) y exigir que el juez **ordene** las gravedades, no solo que detecte;
  2. informar **por categoría** (armonía, conducción de voces, forma, ritmo, registro), porque el agregado oculta los fallos;
  3. **MFT**, casos mínimos de capacidad (una escala frente al tema de Bach);
  4. **pares mínimos verificados**: cada perturbación cambia una sola cosa.
- **[especulativo]** Las sondas de control del estudio musical se trasladan directamente a jueces de partitura:
  1. «sin partitura» (¿qué puntúa el juez solo con los metadatos: título, compositor, carácter?);
  2. «intercambio dentro del mismo encargo»;
  3. «orden A/B y B/A»;
  4. «varias redacciones del *prompt*».

  El hallazgo de que **la redacción importa tanto como el juez** sugiere promediar varias redacciones y presentar su varianza como ruido del juez.
- **[especulativo]** El sesgo de estilo (0,76–0,92) es el riesgo principal para el proyecto: un juez LLM puede premiar el «aire de maestro» (texturas romántico-académicas) por encima de la calidad. Es coherente con el hallazgo del proyecto de que la superficie se invierte frente al compositor menor. Hay que añadir **perturbaciones de estilo que conservan la calidad** (transportar, cambiar la indicación de tempo, renombrar el título o el compositor) como STAY, y **perturbaciones de calidad que conservan el estilo** (sustituir el bajo por uno más clavado, con la misma superficie) como FLIP.
- **[especulativo]** Pruebas metamórficas para música: relaciones que deben cumplirse sin conocer la respuesta, como que el transporte no cambie el veredicto, que la inversión del orden A/B lo invierta, que la composición de dos degradaciones puntúe ≤ cada una sola, o que la monotonía se cumpla (más errores sembrados, puntuación menor).

### Gaps
- No se recuperaron las cifras de DEMETR por perturbación (qué métricas fallaron en los errores críticos). [memoria]: las métricas de cadenas, como BLEU, fallan más en los errores semánticos críticos, y las métricas aprendidas (COMET, BLEURT) son las más sensibles; está sin verificar.
- No se encontró ningún banco de perturbaciones **publicado** para música simbólica (el equivalente de ACES para partituras).

---

## 4. Metaevaluación de métricas (WMT: precisión por pares, SPA, calibración de empates; significancia; tamaño de muestra; Bradley–Terry con IC)

### Takeaway
WMT ha pasado de las correlaciones a la **precisión por pares** (a nivel de sistema) y a la **precisión por pares con calibración de empates** (a nivel de segmento), y en 2024 a la **precisión por pares blanda (SPA)**, que pondera cada par según la significancia de los humanos y de la métrica y produce comparaciones más estables y más significativas. Los estudios de potencia muestran que la mayoría de las evaluaciones humanas tienen **muy pocos ítems**; Arena necesita miles de votos para unos IC estrechos.

### Cited Findings
- **Ties Matter (Deutsch et al., EMNLP 2023) [establecido]**: la τ de Kendall trata mal los empates; proponen una precisión por pares que da crédito por predecir empates, más una **calibración de empates** (buscar el umbral ε bajo el cual la métrica declara empate) para comparar con justicia métricas que empatan y métricas que no. A nivel de segmento, el estándar pasa a ser la precisión por pares agrupada por ítem con calibración de empates; a nivel de sistema los empates se ignoran porque son improbables — [ACL Anthology 2023.emnlp-main.798](https://aclanthology.org/2023.emnlp-main.798/); [arXiv 2305.14324](https://arxiv.org/pdf/2305.14324)
- **Soft Pairwise Accuracy (Thompson et al., WMT 2024) [establecido]**: versión «blanda», no binarizada, de la precisión por pares, que incorpora la significancia estadística tanto de los juicios humanos como de las puntuaciones de la métrica; es más estable y da más comparaciones de métricas estadísticamente significativas — [ACL Anthology 2024.wmt-1.118](https://aclanthology.org/2024.wmt-1.118.pdf); [arXiv 2409.09598](https://arxiv.org/pdf/2409.09598v1). La fórmula, tal como la recuerdo [memoria; el PDF obtenido no se pudo leer]: para cada par de sistemas, SPA = media de (1 − |p_humano − p_métrica|), donde p es el valor p de «A > B» obtenido por permutación.
- Un preprint de 2026 publica a la vez la precisión con calibración de empates y la SPA sobre WMT25 — [Dynamic Meta-Metrics](https://arxiv.org/html/2605.09098)
- **Potencia (Card et al., EMNLP 2020) [establecido]**:
  - en MT, un conjunto de prueba de 2 000 frases da solo **≈ 75 % de potencia** para detectar 1 punto de BLEU;
  - en varias tareas de GLUE, la mayoría de las comparaciones con el estado del arte carece de potencia suficiente;
  - en evaluación humana, «la mayoría de los diseños tienen muy pocos ítems y/o evaluadores»;
  - umbral convencional: potencia ≥ 80 % (Cohen 1962);
  - publican cuadernos de análisis de potencia — [arXiv 2010.06595](https://arxiv.org/pdf/2010.06595); [código](https://www.github.com/dallascard/NLP-power-analysis)
- **Bradley–Terry con IC en Arena [establecido]**: compara el *bootstrap* de pivote con errores estándar «sándwich» (Huber/White) y elige el sándwich por dar intervalos más pequeños con muestras grandes; para los *rankings*, un conjunto de confianza simultáneo con χ²; muestreo activo según la reducción esperada del IC. Al reproducir 213 576 votos, estimar la matriz de victorias con precisión 0,2 exige **6 800 muestras al azar frente a 4 400 adaptativas** (+54 %); para una precisión de puntuación de 0,3, **17 200 frente a 16 400** — [Chatbot Arena](https://arxiv.org/html/2403.04132v1)

### Inferences
- **[especulativo]** Correspondencia con el proyecto:
  1. «¿gana la obra A a la B?» = precisión por pares a **nivel de sistema** (obras como sistemas, pasajes o juicios como segmentos);
  2. el `escala_bt frente --estricto` del proyecto (mejor solo si el IC 95 % excluye el 0) es la versión binaria. **SPA es la mejora natural**: en lugar de acertar o fallar, comparar el valor p del juez con el de la verdad, y así un juez que dice «empate dudoso» donde la verdad también es dudosa no se penaliza;
  3. la **calibración de empates** sirve para el evaluador de banda: elegir el umbral ε por debajo del cual dos versiones se declaran «iguales» maximizando la precisión con empates, en vez de fijarlo a mano.
- **[especulativo]** Tamaño de muestra: con 18 pares de Bach, una precisión observada de 13/18 (72 %) tiene un IC 95 % de Wilson de ~[49 %, 88 %], que no excluye el azar con holgura. Para distinguir un juez del 75 % de uno del 60 % con una potencia del 80 % hacen falta del orden de **~80–90 pares** (aproximación normal de una proporción unilateral). Conclusión: los 18 pares bastan para descartar jueces malos, no para ordenar jueces buenos. Hay que ampliar con otras revisiones de autor (sección 1) o usar diseños emparejados (el mismo par para todos los jueces, con la prueba de McNemar).
- **[especulativo]** Las cifras de Arena (miles de votos para ±0,2) indican que ordenar con BT **muchas obras** con jueces ruidosos de solo 2–5 juicios por par no dará IC estrechos; conviene muestreo activo (pares cuyo resultado más reduciría el IC) y comparar sobre todo contra unos pocos **anclajes fijos** (obras reales del mismo carácter).

### Gaps
- No se verificaron las cifras numéricas de SPA (cuántas comparaciones significativas más que la precisión por pares).
- No se recuperó la guía específica de WMT sobre el número mínimo de sistemas o segmentos para la metaevaluación.

---

## 5. Teoría de la fiabilidad (acuerdo entre evaluadores, IRT/Rasch para jueces, etiquetas de plata por consenso, aprender del desacuerdo)

### Takeaway
La psicometría ofrece la herramienta adecuada para jueces heterogéneos: el **modelo de Rasch multifaceta (MFRM)** separa la calidad latente del ítem, la severidad del juez, la dificultad de la dimensión y los umbrales de la escala, y ya se aplica a jueces LLM en 2026. Hallazgo clave: el acuerdo moderado con los humanos en la calidad latente **no implica** acuerdo en qué ítems son difíciles. La fiabilidad (consistencia) no garantiza la validez.

### Cited Findings
- **MFRM para jueces LLM [preprint 2026]**: ajuste separado a juicios humanos y de LLM, descomponiendo en calidad latente del resumen, severidad del evaluador, severidad de la dimensión y umbrales de la escala; un acuerdo moderado en la calidad latente no implica acuerdo en la dificultad residual — [Evaluating LLM-as-a-Judge Beyond Score Alignment](https://arxiv.org/html/2610.02877v1). «Rating the Raters» sitúa a los evaluadores LLM en una escala calibrada con humanos — [Rasch Measurement Theory for LLM Evaluation](https://arxiv.org/html/2608.27463v2)
- **IRT graduado para la fiabilidad del juez [preprint]**: define la fiabilidad como consistencia intrínseca entre *prompts* más acuerdo con la calidad humana — referido en los resultados anteriores ([2610.02877](https://arxiv.org/pdf/2610.02877))
- **Auditoría preregistrada de jueces LLM como evaluadores de ensayos [preprint]**: estudia severidad, efecto halo, fiabilidad e **inestabilidad entre versiones del modelo** — [LLM Judges as Raters](https://arxiv.org/pdf/2608.29517)
- **Severidad que deriva en el tiempo**: un MFRM bayesiano con cadena de Markov modela la deriva de la severidad del evaluador — [PMC10615980](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10615980/)
- **Fiabilidad sin validez**: test-retest > 0,95 junto a un sesgo de posición > 0,10 — [Reliability without Validity](https://arxiv.org/html/2606.19544v1)
- **IRT para la redundancia de bancos de pruebas**: Rasch gana por BIC y el modelo factorial logístico por AIC en seis bancos de pruebas, lo que indica estructura multidimensional — [How Many Items Do You Really Need?](https://web.stanford.edu/class/cs321m/cs321m-projects/Ramprasath2026.pdf) (proyecto de curso; evidencia débil)

### Inferences
- **[memoria, verificar]** Referencias clásicas no recuperadas en esta sesión:
  - Dawid y Skene (1979), que estima a la vez la verdad latente y la matriz de confusión de cada evaluador y es la base de las etiquetas «de plata» por consenso de jueces diversos;
  - Uma et al. (2021, JAIR), «Learning from Disagreement: A Survey»: tratar el desacuerdo como señal (etiquetas blandas) en vez de ruido;
  - el α de Krippendorff, para acuerdos con datos ordinales e incompletos;
  - la teoría de la generalizabilidad (estudios G), para repartir la varianza entre la obra, el juez, el *prompt* y su interacción;
  - Lalor et al. (2016–2019), con IRT para la dificultad de los ítems de prueba en NLP.
- **[especulativo]** Aplicación directa al proyecto: el registro `juicios.jsonl` (varios jueces, kits, obras) es exactamente la entrada de un MFRM o de un modelo Dawid–Skene/BT con severidad por juez:
  1. estimar la **calidad latente de cada obra**, la **severidad y discriminación de cada juez** (J2, G1/G3, el crítico, el juez de audio) y la **dificultad de cada par** (pares de Bach difíciles frente a fáciles);
  2. señalar los jueces con mal ajuste (residuos *infit/outfit*) como sospechosos;
  3. la «verdad de plata» sería el consenso ponderado de jueces **diversos** (no Claude y Claude), con la diversidad como requisito, porque jueces correlacionados (la memoria del proyecto: «J2, el crítico y Sonnet comparten nuestro gusto») inflan el consenso sin añadir información.
- **[especulativo]** Que el acuerdo en calidad no implique acuerdo en dificultad tiene una consecuencia práctica: no basta con que un juez coincida con la verdad en promedio; hay que mirar **en qué pares falla** y si coinciden con los pares donde la verdad es dudosa (desacuerdo útil) o con los pares fáciles (fallo de validez).
- **[especulativo]** Aprender del desacuerdo: en los pares donde las fuentes de verdad discrepan (por ejemplo, Spotify dice A y el corpus maestro/menor dice B), se debería exigir al juez **incertidumbre** (empate o baja confianza), no un acierto; eso encaja con la SPA de la sección 4.

### Gaps
- No se encontró ninguna aplicación publicada de IRT o Rasch a **jueces de música** (humanos o automáticos) en esta sesión.
- No se verificaron las cifras de los estudios MFRM de 2026 (severidades y fiabilidades de separación).
- La literatura de «aprender del desacuerdo» (Uma et al., Plank 2022) no se recuperó; se cita de memoria.
