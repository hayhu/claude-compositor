# Evaluadores de estética visual, modelos de recompensa y juicio experto (vino, atribución de arte, psicometría): lecciones para un evaluador musical

Notas de investigación (16-12-2026). Cada dato lleva su fuente; lo que no se pudo comprobar en esta sesión va en «Lagunas». «Establecido» = medido en un artículo revisado o en varios estudios; «especulativo» = inferencia nuestra o afirmación sin validación independiente.

## 1. Estética de imagen: conjuntos de datos y modelos (AVA, AADB, NIMA, TAD66K, LAION, estética personalizada)

### Conclusión (Takeaway)
Con cientos de votos por imagen y modelos muy grandes, la correlación de rango con la media humana se queda en SRCC ≈ 0,61–0,76 en AVA y ≈ 0,39–0,51 en TAD66K (más difícil, con criterios por tema): la estética «media» se predice solo a medias, y entender el **tema/género** de la imagen es lo que más sube la correlación. El predictor de estética de LAION, muy usado, está **al nivel del azar** cuando se trata de elegir entre dos imágenes del mismo prompt.

### Hallazgos citados
- AVA (Murray et al., 2012): ~250 000 fotos de dpchallenge.com con varias valoraciones de 1 a 10 por imagen (establecido) — [LAION, blog LAION-Aesthetics](https://laion.ai/blog/laion-aesthetics/); [descripción en la búsqueda sobre el predictor](https://huggingface.co/camenduru/improved-aesthetic-predictor).
- Desequilibrio de AVA: la franja 5–6 tiene **2700 veces** más ejemplos que la 9–10; los modelos entrenados así se sesgan hacia lo medio — [Yang et al., IJCAI 2022 (TAD66K/TANet)](https://www.ijcai.org/proceedings/2022/0132.pdf).
- TAD66K: ~66 000 imágenes en 47 temas, cada una con **~1200 opiniones** de media (tras limpieza manual), escala 1–10, **criterios de evaluación distintos por tema**, **imágenes ancla** para cada nivel de la escala y anotación por lotes de 50 (el anotador ve el ancla y las 50 antes de puntuar) porque «los anotadores a menudo no tienen referencia» y las primeras respuestas son poco fiables; muestras pre-equilibradas en bueno/normal/malo — [Yang et al., IJCAI 2022](https://www.ijcai.org/proceedings/2022/0132.pdf).
- Tabla 3 de ese artículo (SRCC en AVA): RAPID 0,447; AADB 0,558; NIMA 0,612; MLSP 0,756; MUSIQ 0,726; TANet 0,758 (PLCC 0,765). En TAD66K: NIMA 0,390; AADB 0,379; MLSP 0,490; TANet 0,513 (PLCC 0,531) — [IJCAI 2022](https://www.ijcai.org/proceedings/2022/0132.pdf).
- Ablación: el módulo que aprende el **tema** sube la SRCC un 9,8 % y la LCC un 12,3 % en TAD66K — [IJCAI 2022](https://www.ijcai.org/proceedings/2022/0132.pdf).
- Estética personalizada (FLICKR-AES, adaptación con pocas imágenes del usuario): TANet llega a SRCC 0,717 con 100 imágenes (0,609 con 10), +7,2 % sobre el segundo — [IJCAI 2022, tabla 4](https://www.ijcai.org/proceedings/2022/0132.pdf).
- NIMA predice la **distribución** de votos (no solo la media) y deriva la puntuación de ella (pérdida EMD) — [IJCAI 2022](https://www.ijcai.org/proceedings/2022/0132.pdf); [repositorio NIMA](https://github.com/yunxiaoshi/neural-image-assessment).
- Predictor de estética de LAION: V1, modelo lineal sobre incrustaciones CLIP ViT-L/14 entrenado con 5000 pares imagen–valoración de SAC; V2 entrenado con SAC + LAION-Logos + AVA. Se eligió la cabeza **lineal** porque daba las ordenaciones «visualmente más atractivas» aunque MLP con ReLU daban algo menos de MSE — [LAION blog](https://laion.ai/blog/laion-aesthetics/); [model card](https://huggingface.co/camenduru/improved-aesthetic-predictor).
- En Pick-a-Pic (elegir entre dos imágenes del mismo prompt), ese predictor acierta el **56,8 %**, igual que el azar con empates (56,8 %); CLIP-H, 60,8 % — [Kirstain et al., Pick-a-Pic, 2023](https://arxiv.org/pdf/2305.01569).
- Frente a imágenes con artefactos (deformaciones, objetos duplicados), el Aesthetic Score acierta el 0,42 de los pares y MANIQA (calidad técnica) el 0,39: **peor que el azar**; es decir, la «estética» premia imágenes defectuosas pero vistosas — [Hong et al., «Understanding Reward Hacking in T2I RL», 2026](https://arxiv.org/html/2601.03468v1).

### Inferencias
- (Establecido) Un predictor de «calidad media» entrenado con muchas valoraciones absolutas ordena bien un conjunto heterogéneo pero **no discrimina entre dos versiones de la misma cosa**. Es exactamente nuestro caso «elegir entre versiones»: la banda/superficie puede separar maestro de pastiche y fallar entre v3 y v4.
- (Establecido) Calidad técnica ≠ estética ≠ preferencia: son ejes distintos y un modelo de uno puede ir *en contra* del otro (0,39–0,42 frente a artefactos). En música: Audiobox PQ (sonido) no mide composición; nuestros avisos de oficio (errores) no miden atractivo.
- (Especulativo, transferible) Las lecciones de TAD66K para un panel de jueces musicales: criterios **por carácter** (como ya hacemos en lento/rápido/vals), **anclas** de cada nivel de la escala mostradas antes de juzgar (obras reales de referencia en el prompt del juez), y conjuntos equilibrados (no casi todo «mediano»).
- (Especulativo) Predecir la distribución (NIMA) en vez de la media permite distinguir «divisiva» de «mediocre», útil para obras de carácter fuerte.

### Lagunas
- No se pudo comprobar en esta sesión la SRCC/PLCC de los modelos multimodales más recientes (Q-Align, modelos 2024–2026 basados en LLM de visión) en AVA; tampoco el acuerdo entre anotadores de AVA (fiabilidad split-half).
- AADB (Kong et al., 2016) aparece solo como fila de la tabla (SRCC 0,558 en AVA); no se verificaron sus atributos ni su diseño de anotadores.

## 2. Modelos de recompensa de preferencia en texto-a-imagen (ImageReward, HPS v2/v3, PickScore, MPS, VisionReward)

### Conclusión (Takeaway)
Los mejores modelos de preferencia aciertan **lo mismo o un poco más que un anotador humano suelto** (≈ 65 % en el test de ImageReward; 78–83 % en HPD v2; 70,5 % frente a 68,0 % de expertos en Pick-a-Pic): el techo lo pone el ruido humano. Las recompensas **descompuestas en muchas preguntas binarias** (VisionReward) son interpretables, se calibran con pocos miles de pares y, usadas solo en pares donde una versión domina en todas las dimensiones, reducen la optimización sesgada.

### Hallazgos citados
- Pick-a-Pic: >500 000 ejemplos (luego >1 millón) registrados de **usuarios reales** de una aplicación que generaban sus propios prompts; formato elegido tras probar tres: **2 imágenes con opción de empate** (más compromiso y más acuerdo entre anotadores que 4 imágenes o sin empate) — [Kirstain et al., 2023](https://arxiv.org/pdf/2305.01569).
- PickScore: 70,5 % de acierto frente a 68,0 % de expertos humanos (a los que les falta el contexto del usuario), azar 56,8 %; HPS 66,7 %, ImageReward 61,1 %. Métrica con empates: 1 punto si coincide, 0,5 si uno de los dos es empate; el umbral de empate se ajusta por modelo en validación — [Kirstain et al., 2023](https://arxiv.org/pdf/2305.01569).
- A nivel de **sistemas** (ordenar modelos), PickScore correlaciona 0,917 con la ordenación humana; FID, −0,900 — [Kirstain et al., 2023](https://arxiv.org/pdf/2305.01569).
- Los autores: el rendimiento humano modesto (68,0 frente a 56,8 de azar) muestra que predecir la preferencia es difícil incluso para humanos; abogan por usar **usuarios reales** como verdad de referencia y no anotadores expertos — [Kirstain et al., 2023](https://arxiv.org/pdf/2305.01569).
- Tabla de HPS v2 (acierto por pares): test de ImageReward — un anotador humano 65,3 %; ImageReward 65,1; PickScore 62,9; HPS 61,2; HPS v2 65,7; Aesthetic Score 57,4. Test HPD v2 — humano 78,1 %; ImageReward 74,0; PickScore 79,8; HPS v2 83,3; Aesthetic 76,8. HPD v2: ~798 000 comparaciones por pares, >430 000 imágenes — [repositorio HPS v2](https://github.com/tgxs002/hpsv2); [artículo HPS v2](https://ar5iv.labs.arxiv.org/html/2306.09341).
- HPSv3: cada imagen puntuada por 9–19 expertos con un umbral de acuerdo de 0,9 para aceptar la etiqueta — [material suplementario HPSv3, ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/supplemental/Ma_HPSv3_Towards_Wide-Spectrum_ICCV_2025_supplemental.pdf); [arXiv 2508.03789](https://arxiv.org/html/2508.03789v2).
- VisionReward: la preferencia se descompone en preguntas **binarias** (imagen: 5 dimensiones, 18 subdimensiones, 61 preguntas; vídeo: 9 dimensiones, 20 subdimensiones, 64 preguntas), ~5,0 M respuestas binarias sobre 48 000 imágenes y 33 000 vídeos; la recompensa es una **suma lineal ponderada** de las respuestas (los pesos negativos por preguntas correlacionadas se anulan con un enmascarado iterativo). Consistencia entre anotadores en las preguntas binarias: 89,3 % — [Xu et al., VisionReward, arXiv 2412.21059](https://arxiv.org/html/2412.21059v3).
- Pocos datos para los pesos: el acierto en HPDv2-test pasa de 77,6 % con 200 pares a 81,3 % con 4000 y **se estanca** (81,3 % con 8000) — [VisionReward](https://arxiv.org/html/2412.21059v3).
- No gana en todo: en HPDv2, HPSv2 83,3 frente a VisionReward 81,7; en su conjunto de vídeo, VisionReward 72,1 frente a VideoScore 54,9 (+17,2), HPSv2 62,5, PickScore 61,6, MPS 58,9, ImageReward 58,4 — [VisionReward](https://arxiv.org/html/2412.21059v3).
- MPO (optimización multidimensional): solo se usan pares en los que una muestra es preferida **en todas las dimensiones**; con DPO pasa de 3814 pares dominantes + 1456 no dominantes a 5028 dominantes + 0, y la recompensa mejora un 27,4 % más. Optimizar con VideoScore degradaba varias métricas de VBench; con VisionReward, mejoraban — [VisionReward](https://arxiv.org/html/2412.21059v3).
- MPS (Zhang et al., 2024): conjunto multidimensional de 608 000 muestras y 4 dimensiones — citado como referencia en [VisionReward](https://arxiv.org/html/2412.21059v3).
- **Reward hacking** (primer estudio sistemático en RL texto-a-imagen): entrenar con HPS da fondos vivos y colores sobresaturados y pierde fidelidad al prompt; las métricas de HPS «colapsan» poco después del paso ~1200 de ~3000; con cualquier recompensa aparecen deformaciones geométricas, objetos duplicados o fundidos. El modelo sube en su propia recompensa sin subir de forma consistente en otras (PickScore, VQAScore, UnifiedReward). **Ensamblar** recompensas (HPS + GDino) solo lo mitiga en parte. Solución: una recompensa complementaria de artefactos (ArtifactReward, VLM con ~200 imágenes etiquetadas, 0,80 de acierto frente a 0,68 de ImageReward y 0,53 de HPS) como regularizador — [Hong et al., 2026](https://arxiv.org/html/2601.03468v1).
- Optimizar el Aesthetic Score lleva al **colapso** en imágenes muy parecidas de alta recompensa; las altas puntuaciones ImageReward de ReFL probablemente vienen de ese sobreajuste — [Zhang et al., Large-scale RL for Diffusion Models, 2024](https://arxiv.org/pdf/2401.12244). Con el predictor de LAION como recompensa, el modelo explota la recompensa ignorando el alineamiento texto–imagen; la regularización KL lo evita — [PRDP, 2024](https://arxiv.org/pdf/2402.08714). GARDO (2025): la sobreoptimización sale del soporte de confianza del modelo de recompensa — [arXiv 2512.24138](https://arxiv.org/pdf/2512.24138v1).

### Inferencias
- (Establecido) El techo de acierto de un juez automático lo marca el acuerdo humano: en pares difíciles, ≈ 65 %. Un juez nuestro que acierte 65–70 % en pares cercanos está **al nivel humano**, no «mal»; pedir 90 % en pares cercanos no es realista. Conviene medir el acuerdo humano (o entre jueces independientes) en *nuestros* pares para tener el techo.
- (Establecido) La opción de **empate** mejora el acuerdo y la métrica debe puntuarla (0,5). Encaja con `escala_bt frente --estricto` («mejor» solo si el IC excluye el 0): el empate es una respuesta válida.
- (Establecido) La ordenación de **sistemas** es mucho más fiable (0,917) que la de pares sueltos (70 %): promediar muchas comparaciones por obra (escala Bradley–Terry) es más sólido que un veredicto par a par.
- (Establecido, transferible directamente) Toda recompensa optimizada se explota: si el compositor itera contra `evaluador.py` o contra J2, cabe esperar el equivalente musical de la sobresaturación (p. ej., subir la métrica de «bajo como línea» con un bajo inquieto). Defensas probadas: (1) juez independiente no optimizado (como G1/Gemini y el examen fijo); (2) una recompensa de **defectos** aparte (nuestros avisos de oficio son el análogo de ArtifactReward); (3) aceptar cambios solo si **dominan en todas las dimensiones** (MPO), no si suben la suma.
- (Especulativo) La receta VisionReward es muy transferible: un juez LLM que responde **decenas de preguntas binarias** sobre la partitura (¿regresa el tema con un cambio?, ¿el clímax está reservado?, ¿el bajo tiene contorno propio?…), con pesos lineales ajustados con unos cientos/miles de pares de preferencia (maestro frente a menor, versiones con respuesta conocida del banco FLIP/STAY). Interpretabilidad: se ve qué pregunta decide.

### Lagunas
- No se leyó el artículo de ImageReward completo (tamaño de su conjunto de expertos y acuerdo interno); solo el 65,1 % vía la tabla de HPS v2.
- No se verificó el diseño concreto de MPS (dimensiones: estética, semántica, detalle, global) ni su acierto propio.
- VideoScore: solo se obtuvo la comparación con VisionReward; no sus correlaciones propias con humanos.

## 3. Vídeo y audio/música: lecciones de diseño (VideoScore, MusicRL, SongEval y otros)

### Conclusión (Takeaway)
En música, la preferencia de usuarios reales a gran escala (300 000 pares en MusicRL) **no se explica** con calidad de audio y fidelidad al texto: hace falta un modelo de la preferencia propia. Los conjuntos de estética musical recientes usan pocas decenas de anotadores expertos con 5 dimensiones correlacionadas y logran acuerdos moderados (α de Krippendorff ≈ 0,58–0,69 en otro banco).

### Hallazgos citados
- MusicRL (Google DeepMind, ICML 2024): MusicLM afinado con RL; 300 000 preferencias por pares de usuarios desplegados. MusicRL-U (recompensa de preferencias de usuarios) gana al modelo base el 74 % de las veces; MusicRL-RU (calidad + texto y luego preferencias) gana a todas las alternativas >62 %. Las ablaciones indican que fidelidad al texto y calidad **explican solo una parte** de la preferencia humana — [Cideron et al., arXiv 2402.04229](https://arxiv.org/abs/2402.04229); [PMLR](https://proceedings.mlr.press/v235/cideron24a.html); [página del proyecto](https://google-research.github.io/seanet/musiclm/rlhf).
- MusicRL-R frente a MusicLM: 65,0 % gana, 22,1 % empate, 12,9 % pierde — [arXiv 2402.04229](https://arxiv.org/pdf/2402.04229).
- SongEval: ~2399 canciones completas (>140 h), 16 anotadores con formación musical, 5 dimensiones (coherencia global, memorabilidad, naturalidad de la respiración/fraseo vocal, claridad de la estructura, musicalidad global); los autores reconocen que coherencia y estructura, o musicalidad y memorabilidad, están muy entrelazadas en la percepción — [SongEval, arXiv 2505.10793](https://arxiv.org/html/2505.10793v1).
- GroovaScore (2026): α de Krippendorff entre 0,584 y 0,686 en sus dimensiones — [arXiv 2612.11348](https://arxiv.org/pdf/2612.11348).
- Revisión de alineamiento musical con preferencias humanas (métodos y retos) — [arXiv 2511.15038](https://arxiv.org/pdf/2511.15038).
- VisionReward supera a VideoScore en predicción de preferencias de vídeo en 17,2 puntos — [VisionReward](https://arxiv.org/html/2412.21059v3).

### Inferencias
- (Establecido) Ejes de calidad tipo Audiobox (PQ/PC/CE/CU) o de «fidelidad» no bastan para la preferencia musical; MusicRL lo confirma en audio. Para partituras, la dimensión que falta es estructural (forma, regresos, clímax), que es donde nuestras herramientas ya invierten.
- (Especulativo) Las dimensiones de SongEval «memorabilidad» y «claridad de estructura» son las análogas a nuestros ejes de tema y forma; su fuerte correlación sugiere no pedir al juez dimensiones finas que no separa, sino preguntas binarias concretas (lección VisionReward).

### Lagunas
- No se encontró un modelo de recompensa entrenado sobre **partituras** (simbólico) con validación frente a humanos comparable a PickScore; MuseCritic y SongBench (2026) aparecieron en la búsqueda pero no se leyeron — [MuseCritic](https://arxiv.org/pdf/2608.11755); [SongBench](https://arxiv.org/pdf/2604.25937).
- Acuerdo entre anotadores de SongEval: no encontrado.

## 4. Vino: fiabilidad de los jueces (Hodgson) y la «verdad de referencia»

### Conclusión (Takeaway)
Los jueces de vino expertos, catando a ciegas el **mismo vino tres veces**, rara vez repiten su medalla (~10 % dentro de un mismo grupo de medalla), y las medallas de oro de distintos concursos son estadísticamente **independientes**: sin réplicas ocultas, la experiencia del juez no garantiza fiabilidad. Son más consistentes con lo que no les gusta que con lo que les gusta.

### Hallazgos citados
- Hodgson (2008), Concurso de Vinos de la Feria del Estado de California, 2005–2008: paneles de 4 jueces, 30 vinos por panel con **triplicados** del mismo vino servidos a ciegas. Solo ~10 % de los jueces replicaron su puntuación dentro de un grupo de medalla; otros dieron bronce y oro al mismo vino; más consistentes con vinos que no les gustan; un ANOVA indica que solo ~la mitad de los paneles concedían premios basándose solo en la calidad del vino — [Hodgson, JWE 3(2), 2008](https://econpapers.repec.org/RePEc:cup:jwecon:v:3:y:2008:i:02:p:105-113_00); [Cambridge](https://resolve.cambridge.org/core/journals/journal-of-wine-economics/article/abs/an-examination-of-judge-reliability-at-a-major-us-wine-competition/15EF999FBAC63C5FB6DCF1C2F4BB6655).
- Hodgson (2009a), 13 concursos de EE. UU., >4000 vinos: la probabilidad de oro en un concurso es estocásticamente independiente de la de oro en otro; de 2440 vinos presentados a más de tres concursos, el 47 % ganó algún oro, pero el 84 % de esos mismos vinos **no recibió ningún premio** en otro concurso — [Hodgson, JWE 4(1), 2009](https://ideas.repec.org/a/cup/jwecon/v4y2009i01p1-9_00.html); [Vinography](https://www.vinography.com/2009/09/gold_medals_do_not_mean_good_w). Matiz: un comentarista señala que una distribución binomial del número de oros es lo esperado bajo la hipótesis nula, de modo que el «puro azar» es una lectura fuerte — [Organizations and Markets](https://organizationsandmarkets.com/2009/09/03/not-even-the-slightest-soupcon-of-correlation/).
- Hodgson (2009b) propone un kappa de Cohen ponderado ≥ 0,7 en réplicas para considerar «experto» a un juez: menos del 30 % de los jueces de los estudios anteriores lo cumplirían — [JWE 4(2), 2009](https://econpapers.repec.org/RePEc:cup:jwecon:v:4:y:2009:i:02:p:233-241_00).
- Hodgson y Cao (2014): aplicando la prueba de acreditación a un gran concurso, pocos jueces pasan, y muchos de los que fallan tienen gran experiencia profesional — [JWE, «Criteria for accrediting expert wine judges»](https://resolve.cambridge.org/core/journals/journal-of-wine-economics/article/criteria-for-accrediting-expert-wine-judges/EB1FE425E08BFDD0CB57F764158D5114).
- Bodington (2021), «Rate the raters»: 54 jueces, 2811 vinos; las puntuaciones de ~10 % de los jueces son indistinguibles de asignaciones aleatorias — [JWE](https://cambridge.org/core/services/aop-cambridge-core/content/view/56FF800573AAB7D9B2BC3CB4E5856018/S1931436120000309a.pdf/rate-the-raters-a-note-on-wine-judge-consistency.pdf).
- Existe además un estudio que cuantifica «aleatoriedad frente a consenso» en las valoraciones de calidad del vino — [JWE, Quantifying randomness versus consensus](https://www.cambridge.org/core/journals/journal-of-wine-economics/article/quantifying-randomness-versus-consensus-in-wine-quality-ratings/AE40F2004D96A69E3C549C21504902EE) (no se leyeron sus cifras).

### Inferencias
- (Establecido) La técnica decisiva de Hodgson es la **réplica oculta**: servir lo mismo varias veces sin que el juez lo sepa. Es la prueba más barata de fiabilidad sin verdad de referencia. Nuestro `ruido_jueces.py` y el banco FLIP/STAY van en esa línea; conviene que **toda** tanda de juicios lleve réplicas ocultas (mismo par, orden invertido, días distintos) y que un juez que no llegue a un umbral (tipo κ ≥ 0,7) no vote.
- (Establecido) Asimetría: los jueces coinciden más en lo malo que en lo bueno. Transferencia: los detectores de **defectos** (analizador, avisos de oficio) serán más fiables que los de **excelencia**; para distinguir entre dos versiones buenas el ruido es máximo.
- (Especulativo) Un «oro» aislado de un juez no prueba calidad; solo la acumulación de juicios independientes con intervalos (Bradley–Terry con IC) da una señal. Es la misma conclusión que la ordenación de sistemas de PickScore.

### Lagunas
- No se leyó el texto completo de 2008/2009 (pruebas estadísticas exactas); las cifras salen de resúmenes y reseñas.
- No se buscaron los estudios de catas a ciegas con consumidores (precio y etiqueta, Goldstein et al. 2008) ni la paradoja de la percepción del color (Morrot et al. 2001).

## 5. Atribución y conocimiento experto en arte: estilometría computacional

### Conclusión (Takeaway)
Los métodos computacionales de autenticación (pinceladas de van Gogh, fractales de Pollock, CNN sobre Rafael) se presentan con aciertos altos sobre conjuntos pequeños, pero fallan en controles adversariales sencillos (un dibujo infantil pasó los criterios de «Pollock auténtico»), dependen de muy pocas obras de referencia y sus propios autores advierten que no bastan para decidir. Sirven como **una prueba más**, no como veredicto.

### Hallazgos citados
- Van Gogh (Johnson et al., IEEE Signal Processing Magazine 25(4), 2008): los museos Van Gogh y Kröller-Müller dieron 101 escaneos de alta resolución en escala de grises; 23 obras aceptadas como auténticas sirvieron de referencia; **tres equipos** universitarios aplicaron métodos distintos a los mismos datos (un desafío común). Uno dividía la pintura en secciones y comparaba cada pincelada (longitud, firmeza) con un modelo de las 23 auténticas; el software estimaba una probabilidad, no un veredicto — [Johnson et al., 2008 (PDF)](https://people.ece.cornell.edu/johnson/SPM-7-08.pdf); [CMU](https://ri.cmu.edu/?p=10028); [NBC News](https://www.nbcnews.com/id/wbna26156167); [IEEE Spectrum, Art Fraud Forensics](https://spectrum.ieee.org/art-fraud-forensics).
- Pollock y los fractales: el análisis de Richard Taylor se usó para juzgar seis pinturas discutidas (ninguna «fractal», luego no auténticas). Jones-Smith y Mathur (Nature, 2006) aplicaron los criterios a tres Pollock conocidos y **dos de tres no los cumplían**; los criterios completos no se habían publicado; un dibujo infantil de estrellas de Jones-Smith **pasaba** los criterios — [Scientific American](https://www.scientificamerican.com/article/can-fractals-spot-genuine/); [Science News](https://www.sciencenews.org/article/never-mind-pollock-fractals); [Plus Magazine](https://plus.maths.org/content/rollicking-pollock-debate).
- Jones-Smith, Mathur y Krauss (2007): en siete pinturas de goteo, los criterios fractales no sirven para autenticar; Taylor y colaboradores respondieron que su análisis de conteo de cajas producía dimensiones imposibles (D > 2) — [arXiv 0710.4917](https://arxiv.org/pdf/0710.4917); [comentario de Micolich et al., arXiv 0712.1652](https://arxiv.org/pdf/0712.1652); [réplica, arXiv 0803.0530](https://arxiv.org/pdf/0803.0530). Mathur: el análisis fractal «no permite tener una posición» sobre la autenticidad — [Science News](https://www.sciencenews.org/article/never-mind-pollock-fractals). Sin consenso claro posterior.
- Rafael, *Madonna della Rosa* (Ugail et al., Heritage Science, 2023): una red profunda con características de textura atribuye la obra a Rafael salvo la cara de san José. El análisis de la pintura entera fue **inconcluso**; solo por secciones salió el resultado. El desarrollador declara un 98 % de acierto identificando Rafaeles auténticos (cifra propia, sin validación independiente). El coautor David Stork advierte que el resultado no basta para una decisión de autenticación y que la IA no puede ser la única herramienta — [Tech Xplore](https://techxplore.com/news/2023-12-ai-raphael-master.pdf); [Irish News](https://www.irishnews.com/news/uk/raphael-artwork-features-a-face-he-did-not-paint-YSPXWX7FBFONJP2QIXOJ25YNI4/); [Euronews](https://www.euronews.com/2024/01/05/ai-study-suggests-famous-raphael-painting-was-not-entirely-his-own-work).

### Inferencias
- (Establecido) Patrón de fallo repetido: una característica única (dimensión fractal) elegida porque parece «la esencia» del autor, validada con pocas obras y sin controles negativos adversariales. Es el mismo riesgo de nuestras «leyes» aprendidas de una sola obra; la defensa es la del caso Pollock: probar el criterio en **obras auténticas conocidas** (¿cuántas lo cumplen?) y en **falsificaciones baratas deliberadas** (¿pasa un pastiche trivial?). Nuestro falsificador y el banco FLIP/STAY son esto.
- (Establecido) El enfoque de van Gogh — mismo conjunto de datos, varios equipos independientes, comparar resultados — es la versión arte del panel de jueces con jueces no-Claude.
- (Especulativo) Analizar por **secciones** (Rafael) revela lo que el todo oculta: un evaluador musical debería dar un perfil por sección/compás además de la nota global (el análogo de «la cara de José»: el pasaje que no es «del maestro»).
- (Especulativo) Con referencias pequeñas (23 van Gogh, decenas de Rafael), un 98 % de acierto es sospechoso de sobreajuste; en nuestro corpus (19–168 obras por carácter) cabe la misma cautela con aciertos altos de `evaluador.py` (20/20 frente al LLM).

### Lagunas
- No se verificaron otros trabajos citables: Hughes, Graham y Rockmore sobre Bruegel con codificación dispersa (PNAS 2010), el análisis de 80 000 trazos de Elgammal et al. (2017) ni las controversias de las atribuciones de Art Recognition (p. ej., *Sansón y Dalila* de Rubens). La búsqueda no los devolvió con fuente primaria.

## 6. Psicometría para jueces: IRT, Rasch de muchas facetas y calibración sin etiquetas de oro

### Conclusión (Takeaway)
El modelo de Rasch de muchas facetas (MFRM) estima a la vez la calidad del objeto, la **severidad** de cada juez y la dificultad de cada criterio en una misma escala, sin necesidad de etiquetas de oro, y ya se aplica a evaluaciones humanas de salidas de LLM. Los modelos de anotador tipo Dawid–Skene modelan sensibilidad/especificidad por juez, pero ajustan mal si los ítems son heterogéneos en dificultad.

### Hallazgos citados
- MFRM extiende Rasch con facetas (jueces, criterios): modela a la vez la dificultad del ítem y la severidad del juez — [arXiv 2610.14199 (MFRM dinámico generalizado)](https://arxiv.org/pdf/2610.14199); introducción estándar orientada a severidad y fiabilidad entre jueces: Eckes (2009), Consejo de Europa — [Eckes, suplemento del manual del MCER](https://rm.coe.int/1680667a23).
- MFRM aplicado a la evaluación humana de resúmenes de LLM (conjunto de resúmenes de OpenAI): corregir la severidad de cada evaluador cambia las estimaciones de calidad y da diagnóstico de cada evaluador — [arXiv 2602.22585](https://arxiv.org/html/2602.22585v1).
- Dawid–Skene modela sensibilidad y especificidad del anotador pero no la heterogeneidad de los ítems; un modelo bayesiano que añade la dificultad del ítem no es rechazado por las pruebas de ajuste, mientras que Dawid–Skene sí — [Han, Adıgüzel y Carpenter, arXiv 2405.19521](https://arxiv.org/html/2405.19521v2).

### Inferencias
- (Establecido) Para nuestro panel (J2, G1/Gemini, juez de audio, crítico): ajustar un modelo con facetas *obra × juez × criterio* (o Bradley–Terry con un término de sesgo por juez y por posición) separa «la obra es mejor» de «este juez es más blando» o «este juez prefiere la primera que oye». Es la extensión natural de `escala_bt.py` y `ruido_jueces.py`.
- (Establecido) Sin etiquetas de oro, la fiabilidad se estima con: (1) **réplicas ocultas** (Hodgson); (2) ajuste de cada juez al modelo (estadísticos *infit/outfit* de Rasch: un juez que no ajusta es ruidoso o mide otra cosa); (3) **ítems con respuesta conocida** sembrados (nuestro banco FLIP/STAY, análogo a las anclas de TAD66K); (4) acuerdo entre jueces de familias distintas (no-Claude), porque jueces que comparten sesgo acuerdan sin acertar (nuestro «juez circular»).
- (Especulativo) La dificultad del ítem importa: pares muy cercanos (v3 frente a v4) son ítems «difíciles» donde todos los jueces rozan el azar; un modelo que lo ignore (Dawid–Skene, o contar victorias) castigará injustamente a los jueces en esos pares. Conviene estratificar el acierto de cada juez por dificultad del par.

### Lagunas
- No se encontró un trabajo que compare directamente MFRM y Dawid–Skene sin oro en el mismo conjunto; tampoco aplicaciones de MFRM a jurados de concursos musicales (habría que buscar literatura de evaluación de interpretación musical, p. ej., Wesolowski y colaboradores, no verificada aquí).

