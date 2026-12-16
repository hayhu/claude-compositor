# LLM como juez de música (partituras) y sesgos y validación del LLM-juez

Notas de investigación (16-12-2026). Fuentes primarias (arXiv, ACL, ICLR, IJCAI) salvo donde se indica. Las cifras
vienen de las tablas de los artículos tal como las devolvió la lectura; donde solo hay resumen o fuente secundaria, se dice.

## (a) ¿Cuánto entienden y evalúan los LLM la música simbólica hoy?

### Takeaway
Los modelos de frontera (GPT-5, Gemini 2.5 Pro, Claude Opus/Sonnet 4) leen bien la sintaxis y los metadatos de una
partitura en ABC (≈ 82–99 %), pero se desploman en lo que importa para juzgar una obra: localizar compases, armonía,
textura y forma (≈ 33–44 %), detectar errores (macro-F1 ≈ 6–27 %) y mantener coherencia entre niveles (< 10 %).
Sobre imagen/PDF es peor (≈ 7–24 %). No hay ningún estudio que mida la correlación entre un LLM que lee partituras y la
escucha humana de la calidad de composiciones; lo más cercano son jueces de audio (r ≈ 0,11–0,31 frente a expertos)
y un juez de «ideas realizadas» (Mutelier, r ≈ 0,67–0,78), que no mide calidad estética.

### Cited Findings
**Comprensión simbólica (benchmarks)**
- MusicTheoryBench / ChatMusician (feb. 2024, ACL Findings 2024): 372 preguntas de 4 opciones. GPT-4 zero-shot: razonamiento musical 25,6 % (azar = 25 %), conocimiento 58,2 %; ChatMusician 26,3 % en razonamiento. Los autores dicen que GPT-4 apenas supera el azar en razonamiento — [ChatMusician, arXiv 2402.16153](https://arxiv.org/pdf/2402.16153); [MusicTheoryBench en HF](https://huggingface.co/datasets/m-a-p/MusicTheoryBench)
- SongSage (2026) dice 37,8 % en razonamiento de MusicTheoryBench frente a modelos que quedan cerca del 25 % — [SongSage, arXiv 2601.01153](https://arxiv.org/pdf/2601.01153)
- ZIQI-Eval (ACL Findings 2024): > 14 000 ítems, 10 categorías, 56 subcategorías, 16 LLM; GPT-4 con F1 medio de 58,68 y «todos los LLM rinden mal» — [Li et al., arXiv 2406.15885](https://arxiv.org/html/2406.15885v1). Conflicto: SongSage da GPT-4 62,9/63,0 y GPT-4o 76,1 en ZIQI-Eval, con otro montaje — [SongSage](https://arxiv.org/pdf/2601.01153)
- ABC-Eval (sept. 2025): 1086 muestras, 10 subtareas (contar compases, metadatos, siguiente compás, ordenar compases, detección de errores, descripción, predicción de metadatos, emoción, compositor, género). Sintaxis básica / nivel de secuencia / total: GPT-5 96,5 / 44,6 / 55,0; GPT-5-mini 99,5 / 42,1 / 53,5; Gemini 2.5 Pro 82,2 / 43,7 / 51,3; DeepSeek-reasoner 94,7 / 41,8 / 52,0; Gemini 2.5 Flash 91,2 / 32,3 / 44,1. Detección de errores: macro-F1 ≈ 6–27 % en todos; emoción, compositor y género cerca del azar (25 %); gran sensibilidad a la redacción del prompt (DeepSeek-chat 30 % al contar compases frente a 100 % en metadatos) — [ABC-Eval, arXiv 2509.23350](https://arxiv.org/html/2509.23350v1)
- MSU-Bench (nov. 2025, v4 abr. 2026): 1800 preguntas sobre 150 partituras completas, 4 niveles (L1 ataques, L2 notación y nota, L3 acordes y armonía, L4 textura y forma), en ABC y en PDF. ABC, total (L1/L2/L3/L4): Gemini 2.5 Pro 49,4 (65,3/56,0/38,7/37,8); GPT-5 47,3 (62,0/50,2/38,4/38,4); Claude Sonnet 4 42,6 (61,1/40,7/35,6/33,1); Claude Opus 4 41,3 (57,1/36,9/35,6/35,6); Grok 4 42,6. PDF: Claude Opus 4 24,2, Gemini 2.5 Pro 23,4, Sonnet 4 22,3, GPT-5-mini 7,3. Fallos: localización de compás (preguntas del tipo «articulación en el c. 7»), alucinación de contenido que no está en la partitura y coherencia entre niveles (tasa de acierto en todos los niveles < 10 % ya en L2 en texto). Armonía y forma, los niveles más bajos. Respuestas puntuadas por mayoría de GPT-5, Sonnet 4 y Gemini 2.5 Pro (acuerdo con un humano 83,3 %) — [MSU-Bench, arXiv 2511.20697](https://arxiv.org/html/2511.20697v4)
- WildScore (EMNLP 2025), razonamiento sobre imágenes de partituras: GPT-4.1-mini reconstruye ABC válido en fragmentos sencillos de un pentagrama, pero se degrada en pasajes largos o densos (omisiones, compases repetidos) — [WildScore](https://aclanthology.org/2025.emnlp-main.853.pdf)
- LilyBench (jun. 2026), primer benchmark en LilyPond, solo modelos abiertos (Phi-4, Qwen2.5-Coder-14B, DeepSeek-Coder-V2-Lite, Codestral-22B): compila en zero-shot 48,6–79,3 %; reconoce compositor/género/descripción a 0,68–0,96; contar compases 0–3 % exacto; detección de errores macro-F1 ≤ 0,04–0,07; según los autores, la brecha reconocimiento–razonamiento es mayor en LilyPond que en ABC (ABC-Eval: ≈ 90 % sintaxis, ≈ 25 % razonamiento de secuencia en el mejor sistema propietario) — [LilyBench, arXiv 2606.08722](https://arxiv.org/html/2606.08722)
- Zhou et al. (2023, «Can LLMs reason in music?»): solo lo encontré citado en fuente secundaria: GPT-4 y LLaMA2 generan salidas estructuradas pero no sintetizan motivos ni formas — [cita en arXiv 2406.15885](https://arxiv.org/html/2406.15885v1) (no verificado en el original)

**LLM como juez de composición / música**
- Mutelier (IJCAI 2026): juez LLM que extrae las «ideas» del razonamiento de un LLM compositor y comprueba si están realizadas en la partitura simbólica. Acuerdo con 15 expertos (ICC > 0,8): idea–artefacto r = 0,78 (MAE 0,11), intención–idea r = 0,67; por juez: GPT-4o r medio 0,67, LLaMA3-72B 0,50, LLaMA3-8B 0,42 (un juez mejor lector de música da mejor acuerdo). Hallazgo sobre los compositores LLM: entienden la intención (80–94 %) pero la realizan mal (idea–artefacto 17–50 %; combinado 12–42 %, el mejor Claude Sonnet 4 con 41,9 %); las ideas realizadas son superficiales y derivan hacia lo más simple — [Music Atelier, IJCAI 2026](https://ijcai.org/proceedings/2026/614)
- Jueces de audio sobre música generada (oct. 2026): 5 modelos audio-lenguaje abiertos frente a MusicEval (2748 clips de 31 sistemas, 14 expertos). Correlación con la calidad según expertos: Qwen2-Audio 0,13, Qwen2.5-Omni 0,11, Audio Flamingo 3 0,24, Music Flamingo 0,21, Qwen3-Omni 0,31; un experto frente a la media de los demás: 0,61. Sin audio caen a 0,01–0,05. Al cambiar el orden en pares, los cuatro jueces pequeños eligen la misma posición en el 69–99 % de los pares (Qwen3-Omni, 25 %). Reformular la instrucción mueve la correlación tanto como cambiar de juez (Music Flamingo 0,00–0,25). El orden de los jueces no se transfiere de MusicEval a SongEval. Recomiendan publicar siempre cuatro sondas con controles (sin audio, intercambio del clip, intercambio del orden, paráfrasis) — [arXiv 2610.13247](https://arxiv.org/html/2610.13247v1)
- Otro trabajo (2026) señala que las continuaciones de alta probabilidad no reflejan la calidad en música y que no hay una metodología establecida para usar LLM como jueces automáticos de música — [arXiv 2602.02738](https://arxiv.org/pdf/2602.02738)
- En recomendación musical conversacional (no composición), jueces LLM con r = 0,51–0,55 frente a 400 valoraciones de expertos, muy por encima de BLEU/ROUGE/BERTScore (r ≤ 0,19) — [arXiv 2607.25640](https://arxiv.org/html/2607.25640v1)

**Análogo cercano: escritura creativa**
- TTCW («Art or Artifice?», CHI 2024): 14 pruebas binarias, 48 relatos, 10 expertos; los expertos concuerdan moderadamente por prueba (κ de Fleiss 0,41) y fuerte en el agregado; los tres LLM probados como evaluadores dan correlaciones con los expertos «cercanas a cero». Los relatos de LLM pasan muchas menos pruebas (9 % ChatGPT, 30 % Claude) — [Chakrabarty et al., arXiv 2309.14556](https://arxiv.org/html/2309.14556v2)
- LitBench (EACL 2026): 2480 pares de relatos de r/WritingPrompts con preferencia humana (votos), con sesgo de longitud corregido. El mejor juez sin entrenar, Claude-3.7-Sonnet, acierta el 73 %; los modelos de recompensa entrenados (Bradley–Terry y generativos) superan a todos los jueces zero-shot (≈ 78 % según resumen secundario, no verificado); el CoT destilado empeora la verificación creativa; sin corregir la longitud, el modelo de recompensa prefiere los relatos largos. En un estudio con 46 personas, las elecciones del modelo de recompensa ganan (57 % frente a 41 %), mientras que los jueces zero-shot quedan al azar (cifras de reseña secundaria) — [LitBench, arXiv 2507.00769](https://arxiv.org/abs/2507.00769v1); [ACL Anthology](https://aclanthology.org/2026.eacl-long.362)
- Sesgo de autoría en jueces creativos: con etiquetas de autoría, los humanos sesgan +13,7 pp a favor del texto «humano» y los LLM +34,3 pp (2,5 veces más) — [Haverals y Martin, arXiv 2510.08831](https://arxiv.org/html/2510.08831v1) (preprint). Otro trabajo encuentra que los humanos no distinguen la calidad de relatos humanos y de IA, mientras el juez LLM muestra autopreferencia y efecto techo (notas perfectas a todo texto de LLM) — [arXiv 2608.23705](https://arxiv.org/pdf/2608.23705) (estado de publicación no verificado)

### Inferences
- Un LLM que lee LilyPond/ABC es fiable para comprobaciones locales y sintácticas, no para armonía, textura y forma: justo las capas (bajo como línea, regresos, clímax) donde nuestro proyecto necesita juicio. Conviene darle la partitura ya «digerida» (alturas absolutas, compás a compás, cifrado), que es lo que hace `partitura_texto.py`, porque los fallos dominantes son de localización y de conteo.
- La brecha «entiende la intención pero no la realiza» (Mutelier) es el reflejo en el compositor del mismo problema: el LLM describe bien lo que una obra debería tener; no lo garantiza en notas.
- La literatura creativa sugiere que un juez zero-shot tiende a quedarse en el azar o a premiar lo correcto y familiar; lo que sube el acuerdo es entrenar/calibrar con pares resueltos (LitBench) y controlar longitud y autoría.
- La ausencia de estudios de correlación entre LLM lector de partituras y escucha humana de composiciones significa que nuestros datos (J2, G1, Opus aislado frente al corpus) son, en la práctica, de los pocos que existen.

### Gaps
- No encontré ningún estudio que correlacione valoraciones de un LLM sobre partituras simbólicas con valoraciones humanas de calidad compositiva (MOS o pruebas de escucha).
- No pude recuperar CMI-Bench ni el original de Zhou et al. 2023; MuChoMusic (audio) no se revisó por estar fuera del foco simbólico.
- No hay cifras de Claude Opus 4.5/5 ni de Gemini 3 en benchmarks simbólicos; lo más reciente es GPT-5, Gemini 2.5 y Claude 4.

## (b) Sesgos documentados del LLM-juez y mitigaciones que funcionan

### Takeaway
Los sesgos de posición, longitud, autopreferencia/familiaridad y autoría son grandes y medibles, pero ninguno se elimina
del todo con el prompt. Lo que funciona con datos: intercambiar el orden y contar solo veredictos consistentes, ejemplos
resueltos (few-shot), referencia o respuesta correcta como guía, razonamiento (CoT/largo) en tareas verificables,
rúbrica estructurada por dimensiones y paneles de familias distintas. La autopreferencia es en buena parte «legítima»
cuando el juez es fuerte, pero se vuelve dañina justo donde el juez se equivoca.

### Cited Findings
**Posición, longitud, autopromoción (Zheng et al., MT-Bench, NeurIPS 2023)**
- Consistencia al intercambiar el orden: GPT-4 65,0 %, GPT-3.5 46,2 %, Claude-v1 23,8 %; con few-shot: 77,5 %, 55,0 % y 63,7 % — [Zheng et al., arXiv 2306.05685](https://arxiv.org/html/2306.05685v4)
- Ataque de verbosidad («lista repetida»): fallan Claude-v1 y GPT-3.5 en el 91,3 %, GPT-4 en el 8,7 % — [Zheng et al.](https://arxiv.org/html/2306.05685v4)
- Autopromoción: GPT-4 da ≈ 10 puntos más de tasa de victoria a sus respuestas y Claude-v1 ≈ 25 frente a los humanos (los autores lo juzgan no concluyente por pocos datos) — [Zheng et al.](https://arxiv.org/html/2306.05685v4)
- Corrección de razonamiento matemático: fallo del juez 70 % con prompt por defecto, 30 % con CoT, 15 % guiado por referencia — [Zheng et al.](https://arxiv.org/html/2306.05685v4)
- Acuerdo GPT-4–humanos 66 % (con empates) y 85 % (sin empates); humano–humano 63–67 % y 81–82 %: el «80 % como los humanos» — [Zheng et al.](https://arxiv.org/html/2306.05685v4)

**Autopreferencia y familiaridad**
- Panickssery, Bowman y Feng (abr. 2024): GPT-4 y Llama 2 reconocen sus propios textos con precisión no trivial; puntúan más alto lo suyo aunque los humanos lo valoren igual; al ajustar finamente, la capacidad de autorreconocimiento y la fuerza de la autopreferencia se relacionan linealmente, con evidencia de causalidad — [arXiv 2404.13076](https://arxiv.org/abs/2404.13076)
- Wataoka et al. (oct. 2024, NeurIPS 2024 SafeGenAI): GPT-4 muestra autopreferencia significativa; los LLM puntúan más alto los textos de menor perplejidad que los humanos, sean propios o no: el mecanismo sería la familiaridad — [arXiv 2410.21819](https://arxiv.org/abs/2410.21819)
- Chen et al. («Do LLM evaluators prefer themselves for a reason?», abr. 2025): en tareas verificables, la autopreferencia es mayoritariamente legítima (Qwen2.5-72B: 97,3 % de sus autopreferencias en MATH500 coinciden con respuesta correcta); pero la propensión dañina (preferir su respuesta errónea frente a una correcta) es alta y crece con la capacidad: Qwen2.5-72B 86,2 % (MATH500), 73,5 % (MMLU), 62,7 % (MBPP+). El razonamiento la reduce: Qwen2.5-32B en MATH500 71,0 → 56,2 (CoT) → 34,6 (CoT largo); en MBPP+ 50,2 → 30,1 → 5,4. Recomiendan medir antes el rendimiento del juez como generador en el dominio, escalar razonamiento y enviar a revisión los casos donde el juez es débil — [arXiv 2504.03846](https://arxiv.org/html/2504.03846v2)
- Medida de 2026 sobre 20 modelos (pares de igual calidad, restando la preferencia por terceros): sesgo de +0,31 (LongCat-Flash) y +0,23 (DeepSeek-V3.2) hasta −0,23 en Claude Sonnet 4.5 (se desfavorece); 8 positivos, 9 negativos, 3 nulos. Mitigación con evaluación estructurada por dimensiones (relevancia, exactitud, profundidad, lógica, claridad, con voto): −31,5 % de sesgo de media (−8,8 % a −69,9 %) sin perder discriminación; CoT solo: −3,5 % a 31 % (en DeepSeek lo aumentó) — [arXiv 2604.22891](https://arxiv.org/html/2604.22891v2)
- Sesgo de autoría en texto creativo: +34,3 pp en LLM frente a +13,7 pp en humanos cuando se etiqueta la autoría — [arXiv 2510.08831](https://arxiv.org/html/2510.08831v1). En 2026 se observa que el juez atiende más a la etiqueta que al contenido — [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1571.pdf) (solo resumen de búsqueda). Implicación: ocultar autoría es necesario, no opcional.
- Preferencia por la familia del modelo en paneles: existe el estudio (sept. 2026), pero no pude leer las cifras — [arXiv 2609.17857](https://arxiv.org/pdf/2609.17857)

**Técnicas para mejorar el juez**
- Panel de jurados (PoLL, Verga et al., abr. 2024): Command R + Claude 3 Haiku + GPT-3.5, voto/promedio. Frente al ranking de Chatbot Arena: Pearson 0,917 y τ de Kendall 0,778, frente a GPT-4 solo 0,817 y 0,667; κ de Cohen en NQ 0,763 frente a 0,627 de GPT-4; dispersión de errores frente a humanos menor (desv. 2,2 frente a 6,1); el juez GPT-4 colocó una variante de GPT-4 2.º cuando era 4.º; κ de GPT-4 varía 0,518–0,725 según el prompt; 7–8 veces más barato — [arXiv 2404.18796](https://arxiv.org/html/2404.18796v2)
- Guiado por referencia: el mejor de los tres paradigmas en FBI (más abajo) y el que más reduce fallos en Zheng (70 % → 15 %) — [FBI](https://arxiv.org/html/2406.13439v2); [Zheng et al.](https://arxiv.org/html/2306.05685v4)
- Few-shot con ejemplos resueltos sube la consistencia de posición (GPT-4 65 → 77,5 %; Claude-v1 23,8 → 63,7 %) — [Zheng et al.](https://arxiv.org/html/2306.05685v4)
- Rúbricas explícitas mejoran la consistencia de preferencias; ajuste fino, paneles y razonamiento profundo también — [Sage, arXiv 2512.16041](https://arxiv.org/abs/2512.16041v1)
- Por puntos frente a por pares: en jueces de audio musical, la puntuación individual concuerda más con expertos que la comparación en 4 de 5 jueces (Audio Flamingo 3: 0,66 frente a 0,50); en los dos mejores, la comparación por pares es algo mejor (0,66 y 0,67) — [arXiv 2610.13247](https://arxiv.org/html/2610.13247v1)
- Jueces ajustados: Prometheus 2 es el evaluador abierto con más correlación con humanos y GPT-4 (≈ +0,2 sobre otros abiertos en evaluación directa, reduce a la mitad la distancia con GPT-4 en pares) — [arXiv 2405.01535](https://arxiv.org/html/2405.01535v2). En creatividad, modelos de recompensa entrenados con pares humanos superan a jueces de frontera zero-shot — [LitBench](https://arxiv.org/abs/2507.00769v1)
- El CoT no siempre ayuda: en escritura creativa, el CoT destilado empeora la verificación — [LitBench](https://arxiv.org/abs/2507.00769v1); en autopreferencia, el CoT puede incluso aumentarla en algún modelo — [arXiv 2604.22891](https://arxiv.org/html/2604.22891v2)

### Inferences
- Para jueces de música: intercambiar siempre el orden, ocultar autoría (y la marca «IA/humano»), igualar longitud, dar un ejemplo resuelto de cada lado y una referencia real del mismo carácter. Es lo que el proyecto ya hace (J2, G1 frente a una obra del corpus, Opus aislado con ejemplos).
- La autopreferencia es por familiaridad (baja perplejidad): una obra compuesta por Claude será «familiar» para un juez Claude. Un juez de otra familia (Gemini, G1) y paneles de familias disjuntas son la defensa documentada; la autoría oculta no basta si el estilo delata al autor.
- El patrón de Chen et al. se traslada: un juez fuerte prefiere lo suyo casi siempre con razón, pero cuando falla, defiende su error con más fuerza. En nuestro dominio, donde los benchmarks muestran que el juez falla en armonía y forma, esa zona de error es grande.
- Con la consistencia de posición de 65–78 %, cualquier comparación por pares de un solo orden es ruido; contar solo los veredictos que sobreviven al intercambio.

### Gaps
- No hay medidas de autopreferencia en juicios musicales (partituras) ni de sesgo de longitud en música (¿premia el juez la obra más larga o más densa?).
- Cifras de la preferencia por familia en paneles (2609.17857) no recuperadas.
- No encontré cifras actualizadas de consistencia de posición con modelos de 2025–2026 en tareas creativas.

## (c) Cómo validar un juez sin etiquetas humanas en el bucle

### Takeaway
La literatura converge en tres vías: (1) bancos de perturbaciones con respuesta conocida (cambios que deben bajar la nota y
cambios que no deben moverla), (2) consistencia interna sin etiquetas (intercambio de orden, transitividad, paráfrasis
del prompt, réplicas) y (3) controles de «atajo» (quitar la entrada, intercambiar el contenido). Ninguna sustituye del
todo a una referencia externa: las mejores validaciones sin etiquetas se comprueban una vez contra un patrón humano y
luego se usan como alarma. Además, el patrón humano mismo es ruidoso, y validar contra la mayoría puede elegir mal.

### Cited Findings
- FBI («Finding Blind Spots in Evaluator LLMs», EMNLP 2024, premio a artículo destacado): 2400 respuestas perturbadas en 22 categorías (exactitud, seguimiento de instrucciones, coherencia larga, razonamiento) más perturbaciones que preservan la calidad (la nota no debe moverse). Los jueces no detectan la bajada en más del 50 % de los casos de media; por puntos y por pares rinden mal, guiado por referencia mejor; a veces el juez nombra el defecto en su explicación pero no baja la nota — [arXiv 2406.13439](https://arxiv.org/html/2406.13439v2); [ACL Anthology](https://aclanthology.org/2024.emnlp-main.911)
- JudgeBench (ICLR 2025): 350 pares con una respuesta correcta y otra con un error sutil; GPT-4o apenas supera el azar. Lección: los pares difíciles y verificables revelan lo que el acuerdo con humanos en pares fáciles oculta — [arXiv 2410.12784](https://arxiv.org/abs/2410.12784)
- Sage (dic. 2025): evaluación del juez sin anotación humana mediante autoconsistencia local (¿cambia la preferencia al intercambiar el orden?) y coherencia global (transitividad). Sus métricas correlacionan bien con LLMBar y RewardBench2 (sin coeficientes en el resumen). Gemini 2.5 Pro y GPT-5 son inconsistentes en casi una cuarta parte de los casos difíciles («preferencia situacional»); rúbricas, ajuste fino, paneles y razonamiento profundo mejoran la consistencia; los humanos también son muy inconsistentes — [arXiv 2512.16041](https://arxiv.org/abs/2512.16041v1)
- SANE (NeurIPS 2026): pruebas metamórficas generadas por un agente para cada capacidad del juez (receta de perturbación + relación de notas esperada), validando las propias pruebas; su puntuación ordena 11 jueces de forma coherente con FaithBench (ρ de Spearman = 0,852). Usa etiquetas humanas solo para validar el método una vez — [NeurIPS 2026](https://neurips.cc/virtual/2026/178296)
- Guerdan et al. (2025): bajo «indeterminación de la valoración» (varias respuestas legítimas), validar contra la etiqueta humana mayoritaria puede elegir jueces hasta un 34 % peores; proponen validar con distribuciones de respuesta — [arXiv 2503.05965](https://arxiv.org/pdf/2503.05965)
- Sondas de control para jueces de música (oct. 2026): (1) sin la entrada (sin audio: r cae a 0,01–0,05), (2) intercambio del contenido manteniendo el prompt (¿sigue la nota al contenido?), (3) intercambio de orden, (4) rango de paráfrasis de la instrucción. Además: el ranking de jueces no se transfiere entre conjuntos de valoraciones, así que el acuerdo en uno no predice otro — [arXiv 2610.13247](https://arxiv.org/html/2610.13247v1)
- La correlación sola no basta como validación; las etiquetas automáticas pueden aparentar que aproximan la mayoría humana cuando las etiquetas humanas son inciertas (ICLR 2025, citado en resultados de búsqueda) — [arXiv 2410.03775](https://arxiv.org/pdf/2410.03775v3)
- Chen et al. recomiendan medir el rendimiento del juez como generador en el dominio antes de usarlo: su exactitud como juez correlaciona r = 0,71–0,90 con su exactitud resolviendo la tarea — [arXiv 2504.03846](https://arxiv.org/html/2504.03846v2)
- Proxies: en el análogo creativo, preferencias reveladas (votos de Reddit) como etiqueta débil con filtros de margen y de longitud — [LitBench](https://arxiv.org/abs/2507.00769v1)

### Inferences
- El banco FLIP/STAY del proyecto (`banco_flip_stay.py`) es exactamente el diseño FBI/SANE: perturbaciones que deben cambiar el veredicto (FLIP) y otras que no (STAY). La literatura añade: (i) medir también si el juez nombra el defecto pero no cambia la nota, (ii) validar que cada perturbación de verdad empeora la música (SANE valida sus pruebas), (iii) incluir pares difíciles al estilo JudgeBench (defecto sutil, no grosero).
- Controles baratos que faltan si no se hacen ya: juez sin la partitura (solo título/metadatos) como suelo; intercambio de la partitura con la misma etiqueta; 3–5 paráfrasis del prompt para estimar cuánto se mueve el veredicto; transitividad en tríos (A>B, B>C ⇒ A>C) dentro de la escala Bradley–Terry.
- El «maestro frente a obra propia» es una tarea verificable a ciegas (sabemos quién es el maestro): es el equivalente musical de JudgeBench y la mejor validación sin humanos disponible; la regla de Chen sugiere vigilar en especial los casos donde el juez falla, porque ahí defenderá su gusto.
- Como los rankings de jueces no se transfieren entre conjuntos (2610.13247), validar al juez por carácter (lento, rápido, vals) y no generalizar un resultado del examen a otro carácter.

### Gaps
- No hay bancos de perturbaciones publicados para música simbólica (lo más cercano son las sondas de audio de 2610.13247).
- No se encontraron coeficientes concretos de Sage frente a RewardBench2 ni cifras de JudgeLM.
- No hay estudios que validen jueces de calidad estética (no de corrección) sin etiquetas humanas: todas las vías sin etiquetas miden consistencia y sensibilidad, no acierto de gusto.
