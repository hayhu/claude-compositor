# Teorías matemáticas de la belleza musical y descubrimiento automático de leyes

Notas de investigación (16-12-2026). Niveles de evidencia: **[probado]** resultado demostrado o replicado; **[apoyado]** resultado publicado con datos, sin replicación amplia; **[especulativo]** propuesta o inferencia nuestra. Las referencias marcadas «(no reabierta en esta sesión)» son obras canónicas citadas por su DOI o URL estable, sin volver a leerlas aquí.

---

## 1. Teorías formales del valor estético: ¿cuáles se han probado en música y con qué resultado?

### Takeaway
La única familia formal con apoyo empírico sólido **en música** es la de la expectativa probabilística (sorpresa × incertidumbre, medidas con IDyOM o modelos análogos): predice el placer de acordes y melodías con un óptimo intermedio, pero el efecto **no aparece con fragmentos de música real** en al menos una réplica. Birkhoff (O/C) apenas tiene validación con oyentes en música; Brielmann & Dayan (2022) y la fluidez son marcos generales cuya prueba musical directa no encontré.

### Cited Findings
- **Birkhoff (M = O/C).** Eysenck probó experimentalmente el modelo de Birkhoff y propuso que la medida estética debería crecer con la complejidad, no ser inversa a ella: un desafío empírico clásico a la forma O/C — [Gilden et al., Music Perception, «Quantifying aesthetic preference and perceived complexity for fractal melodies»](https://labs.la.utexas.edu/gilden/files/2016/04/fractalmusic.pdf).
- El mejor test con oyentes que encontré es con melodías fractales 1/f^β (cromáticas e isócronas): la pendiente espectral β sirve como medida objetiva de la complejidad percibida; las melodías fuera de un rango intermedio de β no se perciben como musicales; la complejidad percibida depende de la distribución de intervalos — [Gilden et al.](https://labs.la.utexas.edu/gilden/files/2016/04/fractalmusic.pdf). El resumen del buscador sitúa el pico de preferencia hacia β ≈ 1,5 (no verificado en el texto completo).
- Los trabajos recientes que aplican O/C a partituras (homofonía) reconocen que, «por falta de conjuntos con etiquetas subjetivas», validan solo con medidas estéticas objetivas tradicionales: no hay validación con oyentes — [Order-Complexity Model for Symbolic Homophony Scores, arXiv 2301.05908](https://arxiv.org/pdf/2301.05908); [variante para recomendación, arXiv 2402.08300](https://arxiv.org/pdf/2402.08300); [interpretación, arXiv 2304.11521](https://arxiv.org/pdf/2304.11521).
- **Expectativa (Berlyne formalizado).** Gold, Pearce, Mas-Herrero, Dagher & Zatorre (J. Neurosci. 2019, 39(47):9397–9409): IDyOM entrenado con 903 melodías mide la sorpresa (contenido de información, IC) y la incertidumbre (entropía); en 43 participantes y una réplica con 27, el agrado es máximo en niveles intermedios, con interacción IC × entropía (más preferencia por lo predecible en contextos inciertos), que los autores ligan a la recompensa intrínseca del aprendizaje — [PMC6867811](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811).
- Cheung, Harrison, Meyer, Pearce, Haynes & Koelsch (Current Biology 2019, 29(23):4084–4092): con ~80 000 acordes de canciones del Billboard, el placer es alto cuando hay mucha sorpresa en contexto seguro (baja incertidumbre) o poca sorpresa en contexto incierto; la interacción aparece en amígdala, hipocampo y corteza auditiva, y el núcleo accumbens solo sigue la incertidumbre — [PubMed 31708393](https://pubmed.ncbi.nlm.nih.gov/31708393/); [nota del MPI](https://www.mpg.de/14119325/the-science-of-a-billboard-hit-song).
- **Límite importante:** Gold et al. (Frontiers in Neuroscience, 2023) replican los resultados con secuencias de acordes, pero **los efectos no aparecieron con fragmentos de música real** — [Frontiers 10.3389/fnins.2023.1209398](https://frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2023.1209398/pdf) (según el resumen del buscador).
- **U invertida y familiaridad.** La U invertida complejidad–agrado aparece con acordes aislados (pico más bajo en no músicos) — [PMC9894397](https://pmc.ncbi.nlm.nih.gov/articles/PMC9894397); pero con piezas nuevas escuchadas varias veces el agrado sube con la escucha en todos los niveles de complejidad y sin forma de U: la familiaridad con el estilo explica el agrado mejor que la complejidad — [Madison & Schiölde, Frontiers in Neuroscience 2017](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2017.00147/full).
- No encontré ningún estudio que correlacione la compresibilidad Lempel–Ziv de piezas clásicas con valoraciones de agrado; la LZ sí se ha probado como medida perceptiva de la complejidad rítmica — [Goldsmiths, Cognitive Science](https://eprints-gro.gold.ac.uk/22426/6/Cognitive%20Science%20pdf.pdf).
- **Brielmann & Dayan (Psychological Review, 2022), «A computational model of aesthetic value».** El valor estético = recompensa sensorial inmediata + cambio en la recompensa futura esperada (el «estado del sistema» que aprende); las simulaciones reproducen efectos de exposición, complejidad y simetría; la música es el ejemplo motivador, no el banco de prueba — [PMC10725758](https://pmc.ncbi.nlm.nih.gov/articles/PMC10725758); [repositorio Tübingen](https://tobias-lib.ub.uni-tuebingen.de/xmlui/handle/10900/141335). Un trabajo posterior (Brielmann, Berentelg & Dayan) ajusta y valida el modelo para predecir juicios individuales a lo largo del tiempo con datos nuevos (según el resumen; no comprobé si los estímulos eran musicales) — [MPI](https://is.mpg.de/publications/item_3317754).
- **Iigaya et al. (Nature Human Behaviour, 2021).** La preferencia por pinturas (más de 1500 evaluadores en Mechanical Turk; impresionismo, cubismo, abstracto, color field) se predice como **suma lineal ponderada** de rasgos de bajo nivel (estadísticas de imagen) y de alto nivel (p. ej., dinámico frente a quieto), con pesos propios por persona; los evaluadores se agrupan en tres tipos; los rasgos predictivos emergen jerárquicamente en una CNN entrenada solo para reconocer objetos — [Nature HB s41562-021-01124-6](https://www.nature.com/articles/s41562-021-01124-6); [PMC8494016](https://pmc.ncbi.nlm.nih.gov/articles/PMC8494016); seguimiento con fMRI en Nature Communications 2023 — [PMC9873760](https://pmc.ncbi.nlm.nih.gov/articles/PMC9873760).
- **Fluidez de procesamiento** (Reber, Schwarz & Winkielman, Personality and Social Psychology Review, 2004): el placer estético depende de la facilidad de procesamiento del perceptor — [doi 10.1207/s15327957pspr0804_3](https://doi.org/10.1207/s15327957pspr0804_3) (no reabierta en esta sesión).
- **Belleza como compresión** (Schmidhuber): la belleza es la compresibilidad subjetiva; el interés es la **primera derivada**, el progreso de compresión del observador que aprende — [arXiv 0812.4360, «Driven by compression progress»](https://arxiv.org/abs/0812.4360) (no reabierta en esta sesión).
- **Teorías predictivas del arte** (Van de Cruys & Wagemans, i-Perception 2011, «Putting reward in art»): la recompensa viene de reducir el error de predicción tras una perturbación — [doi 10.1068/i0441aap](https://doi.org/10.1068/i0441aap) (no reabierta en esta sesión).

### Inferences
- **[apoyado]** Las tres teorías «modernas» (Schmidhuber, Van de Cruys, Brielmann & Dayan) convergen en una misma forma: valor = f(predicción ahora) + g(aprendizaje/cambio de modelo). La de Gold et al. es su versión musical medida, y la que tiene datos.
- **[apoyado]** El fallo con música real (Gold 2023) y el efecto de familiaridad (Madison & Schiölde) sugieren que la sorpresa local promediada sobre una pieza **no** es una ley de calidad: es un efecto momento a momento en estímulos controlados.
- **[especulativo]** Para nuestro corpus, la variable prometedora no es la entropía media sino su **perfil temporal**: si el progreso de aprendizaje (caída de la sorpresa de un modelo que aprende *dentro* de la pieza, tipo «IDyOM de corto plazo») es mayor en maestros que en el compositor menor (que repite: aprende rápido y deja de aprender) y que en el pastiche de LLM (que lo varía todo: nunca deja aprender). Esto encaja con la «banda» ya observada por `evaluador.py` (superficie quieta, estructura activa) y es una predicción falsable directa del modelo de Schmidhuber/Brielmann–Dayan.
- **[especulativo]** El modelo de Iigaya (suma lineal de rasgos con pesos por persona) es la plantilla mínima razonable para la música: pocos rasgos interpretables + pesos por juez. Es lo que ya hace de hecho el evaluador del proyecto; lo nuevo sería ajustar pesos por juez (G1, J2, el usuario) y comprobar si hay «tipos» de juez.

### Gaps
- No encontré una prueba directa del modelo de Brielmann & Dayan con estímulos musicales ni el texto completo del seguimiento para saber qué estímulos usó.
- No encontré pruebas de la teoría de la fluidez con piezas musicales enteras ni un modelo formal de fluidez aplicado a partituras.
- No hallé estudios que midan la compresibilidad (LZ, gzip, longitud de descripción) de obras clásicas frente a valoraciones de agrado o de calidad.
- El tamaño del efecto en Gold 2019 y el detalle del fracaso con música real en Gold 2023 no se verificaron en el texto completo.

---

## 2. La belleza matemática como analogía (Zeki, Rota)

### Takeaway
Es una analogía sugerente pero de poco valor operativo: muestra que la experiencia de belleza ante objetos formales activa la misma región que la belleza sensorial, no qué propiedades formales la causan.

### Cited Findings
- Zeki, Romaya, Benincasa & Atiyah (Frontiers in Human Neuroscience, 2014): matemáticos que juzgan ecuaciones como bellas activan la corteza orbitofrontal medial (campo A1), la misma que en la belleza visual y musical — [doi 10.3389/fnhum.2014.00068](https://doi.org/10.3389/fnhum.2014.00068) (no reabierta en esta sesión).
- Rota («The phenomenology of mathematical beauty», 1997) sostiene que lo que llamamos belleza matemática es en realidad *iluminación*: la sensación de que se entiende por qué algo es verdad (no reabierta en esta sesión; no encontré una URL estable fiable).

### Inferences
- **[especulativo]** La tesis de Rota se traduce en música como «la belleza es la sensación de entender por qué la pieza va adonde va», es decir, otra vez **aprendizaje/explicación** (cercano a Schmidhuber y a la «promesa» y la idea germinal de `composicion-global.md`). Una métrica candidata: cuánto del material tardío se *explica* (comprime) con el material temprano, frente a cuánto es nuevo.

### Gaps
- No verifiqué en esta sesión los artículos de Zeki ni de Rota; se citan como referencias canónicas.

---

## 3. Descubrimiento científico y matemático por IA (2023–2026) y su uso para leyes de preferencia

### Takeaway
Las herramientas existen y funcionan cuando hay **un evaluador automático barato y fiable**: búsqueda evolutiva de programas guiada por LLM (FunSearch, AlphaEvolve) en matemáticas, y su traslado a la ciencia cognitiva (CogFunSearch, GeCCo) para descubrir modelos interpretables del comportamiento humano. Nadie, que yo haya encontrado, las ha usado para descubrir una ley de preferencia estética, ni visual ni musical: es un hueco abierto.

### Cited Findings
- **AlphaEvolve** (DeepMind, 14-05-2025): conjunto de modelos Gemini + código evaluador, orquestados por un algoritmo genético que optimiza un programa; aplicado a más de 50 problemas abiertos; mejoró la cota inferior del número de besos en 11 dimensiones de 592 a 593 y un algoritmo de multiplicación de matrices; un 32,5 % de aceleración en un núcleo de FlashAttention — [blog de DeepMind](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/); [IEEE Spectrum](https://spectrum.ieee.org/deepmind-alphaevolve).
- Georgiev, Gómez-Serrano, Tao & Wagner, «Mathematical exploration and discovery at scale» (arXiv 2511.02864, v3 de diciembre de 2025): 67 problemas; en la mayoría redescubre la mejor solución conocida y en varios la mejora; a veces generaliza resultados de unos pocos valores a una fórmula válida para todos; los autores advierten que **solo sirve para problemas que se pueden comprobar con código** y que parte de las mejoras se habrían logrado con métodos tradicionales — [arXiv 2511.02864](https://arxiv.org/pdf/2511.02864).
- **Problemas de Erdős:** el agente Aletheia (Gemini Deep Think) resolvió de forma autónoma 2 de ~700 problemas abiertos (Erdős-652 y 1051) en diciembre de 2025; los autores atribuyen el estado «abierto» de esos problemas a su oscuridad más que a su dificultad — [arXiv 2601.22401](https://arxiv.org/abs/2601.22401). Un trabajo de DeepMind (mayo de 2026) informa de 9 de 353 resueltos con verificación en Lean — [arXiv 2605.22763](https://arxiv.org/pdf/2605.22763). Según Quanta (agosto de 2026), un modelo interno de OpenAI dio un contraejemplo a la conjetura de distancias unitarias de Erdős (1946) y luego un modelo no publicado («Astra») resolvió tres problemas más de Erdős — [Quanta](https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/). Scientific American contaba unos 100 problemas de Erdős pasados a «resueltos» con ayuda de IA desde octubre (a febrero de 2026) — [copia en Harvard](https://people.math.harvard.edu/~williams/scientificamerican2.pdf). (Son cifras de prensa; no las crucé con la wiki de Tao.)
- **CogFunSearch** (Castro et al., ICML 2025, PMLR 267:6849–6890): FunSearch adaptado para descubrir programas simbólicos del comportamiento en una tarea de aprendizaje por recompensa en tres especies; los programas superan a los mejores modelos cognitivos existentes, **pero una red neuronal sin restricciones los supera a ellos** — [PMLR](https://proceedings.mlr.press/v267/castro25a.html); [bioRxiv](https://www.biorxiv.org/content/10.1101/2025.02.05.636732.full.pdf).
- **GeCCo** (Rmus et al., arXiv 2502.00879, NeurIPS 2025; no es de 2024): un LLM propone modelos a partir de las instrucciones de la tarea, los datos y una función plantilla; se ajustan a datos retenidos y se refinan con la retroalimentación de su capacidad predictiva; en cuatro dominios (decisión, aprendizaje, planificación, memoria) igualan o superan a los mejores modelos de la literatura; usa LLM abiertos (Llama 3.1 70B, Qwen 72B, R1 70B); código en github.com/MilenaCCNlab/gecco — [arXiv 2502.00879](https://arxiv.org/abs/2502.00879v3).
- **Centaur** (Binz, Schulz et al., Nature 644:1002–1009, 2025): Llama 3.1 70B ajustado con QLoRA sobre Psych-101 (160 experimentos, 60 092 participantes, 10,7 millones de elecciones); predice a participantes retenidos mejor que los modelos cognitivos clásicos y generaliza a nuevas historias, modificaciones de la tarea y dominios nuevos; incluye un caso en que Centaur guía el desarrollo de un modelo **interpretable** de decisión — [PubMed 40604288](https://pubmed.ncbi.nlm.nih.gov/40604288/); [PDF](https://cocosci.princeton.edu/jpeterson/papers/binz-peterson-2025-centaur.pdf).
- **Regresión simbólica con LLM** (LLM-SR, LaSR, L2G-SR…): se evalúan sobre todo recuperando fórmulas físicas conocidas (AI Feynman, SRBench), no con juicios humanos — [L2G-SR, arXiv 2610.20685](https://arxiv.org/pdf/2610.20685); [«Can LLMs discover scientific laws in real and parallel worlds?», arXiv 2609.01552](https://arxiv.org/pdf/2609.01552).
- **Estética visual con IA explicable:** Soydaner et al. (British Journal of Psychology, 2026) predicen la preferencia por imágenes a partir de atributos con bosques aleatorios, XGBoost, SVR y MLP + SHAP; no es regresión simbólica — [BJP](https://bpspsychub.onlinelibrary.wiley.com/doi/full/10.1111/bjop.12707). Otro trabajo de 2026 usa entrevistas guiadas por un LLM para captar la preferencia individual y predice las valoraciones de imágenes mejor que predictores humanos (modelo predictivo, no fórmula) — [arXiv 2605.14761](https://arxiv.org/pdf/2605.14761).

### Inferences
- **[apoyado]** La lección de AlphaEvolve y de CogFunSearch es la misma: el método vale lo que vale el evaluador. En matemáticas el evaluador es exacto; en estética el «evaluador» son jueces ruidosos y escasos, que el proyecto ya ha visto circulares (J2 comparte nuestro gusto; Opus aislado en el azar frente al usuario). Una búsqueda evolutiva de fórmulas contra un juez sesgado **sobreajustará el sesgo del juez** (ley de Goodhart).
- **[apoyado]** CogFunSearch muestra el precio de la interpretabilidad: la red libre predice mejor. Hay que esperar lo mismo en música: una fórmula legible rendirá por debajo de un sonda sobre embeddings, y eso es aceptable si generaliza fuera de distribución.
- **[especulativo, el más audaz]** El análogo musical de AlphaEvolve viable hoy: evolucionar **programas cortos** (Python sobre la partitura en texto/eventos) cuya puntuación (a) separe maestros de menores y de pastiche de LLM en compositores retenidos, (b) sea invariante a cambios neutros y sensible a cambios dañinos del banco FLIP/STAY, (c) prediga juicios externos, con penalización por longitud del programa (MDL). El evaluador es el banco de pruebas, no un juez de gusto.

### Gaps
- No encontré ningún trabajo que aplique FunSearch/AlphaEvolve, GeCCo o regresión simbólica a juicios estéticos (visuales o musicales). Puede existir en preprints que el buscador no indexó.
- No encontré críticas o réplicas independientes de Centaur (hay debate público, pero no lo revisé).
- No verifiqué si existe trabajo de «AI Scientist» (Sakana u otros) en estética.

---

## 4. Los grandes modelos como teorías implícitas: ¿hay una «dirección de calidad»?

### Takeaway
En audio, sí hay una predicción de estética útil con **sondas sobre embeddings congelados** (MuQ, MERT) en canciones generadas (SongEval, reto ICASSP 2026). En visión, sondas lineales sobre capas de modelos visión-lenguaje recuperan atributos estéticos. No encontré ningún trabajo que busque una dirección de calidad en modelos simbólicos (MusicBERT, CLaMP 3) ni en un LLM leyendo partituras.

### Cited Findings
- **SongEval** (arXiv 2505.10793): 2399 canciones anotadas en cinco dimensiones (coherencia, musicalidad, memorabilidad, claridad, naturalidad) — [arXiv 2505.10793](https://arxiv.org/pdf/2505.10793). En el reto ICASSP 2026 (pista 1, musicalidad global; pista 2, las cinco), la línea base es un modelo tipo UTMOS y el equipo ganador fusiona embeddings de MuQ y WavLM — [arXiv 2601.07237](https://arxiv.org/html/2601.07237v1).
- **MuQ-Eval**: con rasgos MuQ-310M congelados, un modelo sencillo da SRCC a nivel de sistema de 0,957; con MERT-95M, 0,946: la elección del codificador es la decisión de diseño más influyente; el trabajo dice además que hacen falta pocas anotaciones (no verificado en detalle) — [alphaXiv 2603.22677](https://www.alphaxiv.org/abs/2603.22677.md).
- APEX entrena cabezas de predicción sobre MERT congelado para cinco dimensiones estéticas y señales de popularidad — [arXiv 2605.03395](https://arxiv.org/pdf/2605.03395v2); otros usan MuQ + MusicFM a varias escalas — [arXiv 2601.12222](https://arxiv.org/html/2601.12222v1), o C-Mixup con objetivo de regresión + ranking — [arXiv 2511.18869](https://arxiv.org/html/2511.18869v1). (Preprints y retos, no comparaciones revisadas.)
- **Visión:** las capas ocultas de modelos visión-lenguaje codifican varios atributos estéticos (no una sola puntuación), que se proyectan linealmente sobre valoraciones personalizadas sin ajuste fino — [arXiv 2604.11374](https://arxiv.org/html/2604.11374); se descodifican valoraciones humanas de belleza a partir de rasgos de redes de visión, lenguaje y multimodales con regresión lineal — [OpenReview](https://openreview.net/pdf/7de561985c3638b49a2fc93c31dbd0c41c8f87cb.pdf).
- **Cautela metodológica:** que una sonda funcione no prueba que el modelo use ese rasgo; hace falta intervenir a lo largo de la dirección (como en Othello-GPT, donde la intervención cambia las jugadas legales) y comparar con controles emparejados — [Neel Nanda, Othello-GPT](https://www.neelnanda.io/mechanistic-interpretability/othello); [Ken Ashe, sondas morales](https://kenashe.ai/blog/2026-08-28-what-a-moral-probe-finds-inside-an-llm-structure-not-a-single-switch/).
- Audiobox Aesthetics, ya en el proyecto, mide calidad de producción, no composición (ver `docs/investigacion/audiobox.md` del propio repositorio).

### Inferences
- **[apoyado]** SongEval y similares miden sobre todo calidad de **canción generada en audio** (claridad, naturalidad): mezclan defectos de síntesis con composición. Una dirección «de calidad» aprendida ahí detectará artefactos, no maestría, igual que le pasó a Audiobox en el proyecto.
- **[especulativo]** Experimento barato y audaz: sonda lineal sobre embeddings simbólicos (CLaMP 3 o MusicBERT sobre MIDI/ABC) entrenada **solo** con la etiqueta «maestro frente a menor» en unos compositores, evaluada en compositores retenidos y luego en nuestras obras. Si la misma dirección también ordena el banco FLIP/STAY y los juicios externos, es un candidato a «dirección de calidad»; después, regresión simbólica *sobre la sonda* (destilarla en una fórmula de rasgos legibles) para convertir la teoría implícita en explícita. Riesgo principal: que la dirección codifique estilo/época/compositor (procedencia), justo el fallo que el proyecto ya encontró en el juez Claude («separa procedencia, no calidad»).

### Gaps
- No encontré sondas de calidad estética en MusicBERT, CLaMP 3 ni en LLM de texto leyendo partituras.
- No encontré un «predictor estético LAION» para música simbólica.

---

## 5. Diseño para descubrir y falsar una ley de calidad musical con pocas etiquetas

### Takeaway
Con ~300 obras reales, las propias obras generadas y jueces escasos, lo creíble no es «encontrar la ley», sino montar un **torneo de falsación**: muchas fórmulas candidatas (de teorías y de búsqueda automática) que deben pasar a la vez varias pruebas independientes y retenidas. Además, hay que corregir una premisa: el conjunto osf.io/p6vkg **no** son 110 fragmentos clásicos con agrado, sino bandas sonoras de cine con valoraciones de emoción.

### Cited Findings
- **Corrección de datos:** el nodo OSF p6vkg se titula «Music and emotion stimulus sets consisting of film soundtracks» (creado el 18-10-2018): música y valoraciones de emociones (discretas y dimensionales: valencia, activación) de fragmentos de bandas sonoras, de Eerola & Vuoskoski (2011) — [API de OSF, nodo p6vkg](https://api.osf.io/v2/nodes/p6vkg/). El número 110 coincide con el conjunto principal de ese estudio (dato de memoria, no verificado aquí). Por tanto **no es música clásica de concierto ni, en principio, valoraciones de calidad**.
- Conjuntos de agrado más cercanos encontrados: la base EMMA, con 105 fragmentos clásicos (87 instrumentales, 18 vocales) y agrado en escala de 1 a 5, según un trabajo de clase de CMU (fuente secundaria débil) — [CMU](https://stat.cmu.edu/~brian/valerie/617-2022/report%20project/project%2003/copies%20for%20convenience/Han-Melody-Proj3.pdf); la prueba clásica de Cattell con 120 fragmentos clásicos y de jazz — [PMC4016970](https://pmc.ncbi.nlm.nih.gov/articles/PMC4016970).
- La familiaridad domina el agrado en piezas nuevas — [Madison & Schiölde 2017](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2017.00147/full): cualquier ley de calidad debe controlar la familiaridad, o predecirá exposición, no calidad.
- Los efectos de sorpresa/incertidumbre que funcionan con estímulos controlados no aparecieron con música real — [Gold et al. 2023](https://frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2023.1209398/pdf): las pruebas deben hacerse sobre obras reales, no sobre fragmentos de laboratorio.
- AlphaEvolve solo funciona con evaluadores comprobables por código — [arXiv 2511.02864](https://arxiv.org/pdf/2511.02864); CogFunSearch y GeCCo validan siempre con **datos retenidos** — [PMLR](https://proceedings.mlr.press/v267/castro25a.html); [arXiv 2502.00879](https://arxiv.org/abs/2502.00879v3).
- Iigaya: los pesos por persona y los «tipos» de evaluador son parte del modelo, no ruido — [Nature HB](https://www.nature.com/articles/s41562-021-01124-6).

### Inferences — programa experimental propuesto (todo **[especulativo]**, diseñado para el proyecto)
1. **Familia de candidatos (las hipótesis, escritas antes de mirar los datos de prueba).**
   - T1 Birkhoff generalizado: orden/complejidad con varios órdenes (repetición, simetría, tonalidad) y complejidades (entropía de intervalos, de ritmos, LZ).
   - T2 Expectativa: IC y entropía de un IDyOM (o n-gramas) entrenado con el corpus, con su interacción (Gold, Cheung), **resumidas por pieza** de varias formas (media, varianza, perfil por sección).
   - T3 Progreso de compresión (Schmidhuber / Brielmann–Dayan): curva de sorpresa de un modelo que aprende *dentro* de la pieza; ley candidata: el área bajo la curva de aprendizaje, ni nula (menor) ni ausente (pastiche).
   - T4 Lineal de rasgos (Iigaya): los rasgos de banda ya existentes (`evaluador.py`, bajo como línea, superficie) con pesos por juez.
   - T5 Descubiertas: programas evolucionados por un LLM (estilo FunSearch/GeCCo, se puede reutilizar el código abierto de GeCCo) sobre la partitura en texto, con penalización de longitud.
   - T6 Implícita: sonda lineal sobre embeddings simbólicos, luego destilada en fórmula.
2. **Pruebas (todas a la vez; una ley vale si pasa las cinco).**
   - P1 Separación retenida por compositor: entrenar con unos compositores y evaluar con otros (validación cruzada dejando un compositor fuera), maestros frente a menores del mismo carácter.
   - P2 Frente a pastiche: maestros frente al LLM y frente a las obras propias; registrar el sentido (la superficie se invierte frente al menor, como ya se vio).
   - P3 Banco de perturbaciones FLIP/STAY: la puntuación debe bajar con daños conocidos (barajar compases, romper el bajo, transponer secciones al azar) y no moverse con cambios neutros (transposición global, cambio de tempo).
   - P4 Juicios externos: predecir la escala Bradley–Terry de los jueces no-Claude (G1) y las escuchas del usuario, con su intervalo; nunca ajustar con esos mismos juicios.
   - P5 Control de procedencia y familiaridad: la ley no debe poder predecir el compositor ni la época mejor que la calidad (si un clasificador de compositor sobre la misma puntuación acierta mucho, la ley mide procedencia).
3. **Presupuesto de etiquetas.** Las etiquetas «maestro/menor/LLM» y el banco de perturbaciones son gratis y abundantes; las humanas, escasas: reservarlas solo para P4 como prueba final retenida, una sola vez por candidato (preregistrar).
4. **Criterio de parada.** Si ningún candidato pasa P1–P5, es un resultado: la calidad no es una función de rasgos locales de la partitura con estos datos. Si pasa uno de T5/T6 pero no los teóricos, destilar y publicar la fórmula como hipótesis, no como ley.
5. **Riesgo de Goodhart.** No usar la ley ganadora como objetivo de composición hasta que pase el examen fijo (`examen/`) con jueces independientes; si se optimiza contra ella, la ley deja de medir.

### Gaps
- No pude abrir la página de OSF ni el artículo de Eerola & Vuoskoski para confirmar si el conjunto de 110 incluye valoraciones de belleza o agrado además de las emociones.
- No encontré ningún conjunto público grande de valoraciones de **calidad** (no de agrado) de obras clásicas completas en formato simbólico.
- No hay datos publicados sobre cuántos juicios humanos harían falta para distinguir entre leyes candidatas con potencia suficiente; habría que estimarlo con el ruido de jueces ya medido en `docs/investigacion/escala-y-ruido.md`.
